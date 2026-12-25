# Runs in e2v's python_env (torch, transformers) with diffusers from its own folder on PYTHONPATH, started by
# lib/classes/image_engine.py with SubprocessPipe(keep_alive=True).
#
# protocol (one JSON object per line):
#   stdout <- {"ready": true, "device": "cuda"} once diffusers is imported, the model is loaded by the first request
#             {"ready": false, "error": "..."} then exit 1
#   stdin  -> {"op": "encode", "prompts": ["...", ...]}, the prompts of the next pictures
#   stdout <- {"ok": true}
#   stdin  -> {"op": "draw", "prompt", "file", "seed", "references": [{"file", "crop": [left, top, right, bottom] or null}]},
#             crop: the part of the picture to look at, in shares of its size
#   stdout <- {"progress": 0..1} at each step, then {"ok": true, "file", "seconds"}
#             {"ok": false, "error": "...", "oom": bool} for both
#   EOF on stdin -> exit 0 (that is how e2v unloads the model)
#
# The text encoder of FLUX.2 is as big as the model that draws. With the memory for one of them only, they take turns:
# e2v sends the prompts of many pictures at once, so the change is rare
import os, gc, sys, json, time, argparse, faulthandler
from typing import Any
from worker_helpers import exit_on_sigint, stdout_to_stderr
from picture_helpers import trim_border

class Painter:
    def __init__(self, model:dict, path:str, device:str)->None:
        import torch
        import diffusers
        import transformers
        # their bars and advices would cut the progress bar of the terminal
        for library in (diffusers, transformers):
            library.utils.logging.set_verbosity_error()
            library.utils.logging.disable_progress_bar()
        self.torch = torch
        self.diffusers = diffusers
        self.model = model
        self.path = path
        self.device = device
        # bfloat16 on CPU too: half the memory, and faster where the CPU has it
        self.dtype = torch.bfloat16 if model['references'] or device == 'cpu' else torch.float16
        self.encoder = None
        self.pipe = None
        # {prompt: its embeddings} of the pictures to come, for a model whose encoder leaves the memory
        self.embeds = {}

    def _free(self)->None:
        gc.collect()
        if self.device != 'cpu':
            getattr(self.torch, self.device).empty_cache()

    def _load(self, **parts:Any)->Any:
        pipe = getattr(self.diffusers, self.model['pipeline']).from_pretrained(self.path, dtype=self.dtype, local_files_only=True, **parts)
        # a model made for few steps, published with a scheduler for many: burnt pictures without its own
        if self.model['scheduler']:
            pipe.scheduler = getattr(self.diffusers, self.model['scheduler']).from_config(pipe.scheduler.config)
        pipe.set_progress_bar_config(disable=True)
        return pipe.to(self.device)

    def _has_room(self)->bool:
        # for the encoder and the model that draws together
        if self.device == 'cuda':
            return self.torch.cuda.mem_get_info()[1] >= self.model['together_gb'] * 1000 ** 3
        return False

    def encode(self, prompts:list)->None:
        if not self.model['references']:
            return
        prompts = [prompt for prompt in dict.fromkeys(prompts) if prompt not in self.embeds]
        if not prompts:
            return
        if self.encoder is None:
            if self.pipe is not None and not self._has_room():
                self.pipe = None
                self._free()
            self.encoder = self._load(transformer=None, vae=None)
        with self.torch.inference_mode():
            for prompt in prompts:
                self.embeds[prompt] = self.encoder.encode_prompt(prompt=prompt, device=self.device)[0].cpu()

    def draw(self, prompt:str, file:str, seed:int, references:list, on_progress:Any)->None:
        from PIL import Image
        options = {'prompt': prompt}
        parts = {}
        if self.model['references']:
            self.encode([prompt])
            options = {'prompt_embeds': self.embeds[prompt].to(self.device)}
            parts = {'text_encoder': None, 'tokenizer': None}
        if self.pipe is None:
            if self.encoder is not None and not self._has_room():
                self.encoder = None
                self._free()
            self.pipe = self._load(**parts)
        images = []
        for reference in references if self.model['references'] else []:
            with Image.open(reference['file']) as image:
                image = image.convert('RGB')
            if reference['crop']:
                left, top, right, bottom = reference['crop']
                image = image.crop((round(left * image.width), round(top * image.height), round(right * image.width), round(bottom * image.height)))
            # the time of a picture grows with the pixels of its references, a face needs few of them. A crop is made as large
            # as the others, else it is taken for a small thing in the picture
            scale = self.model['reference_width'] / max(image.size)
            if scale < 1 or reference['crop']:
                image = image.resize((max(1, round(image.width * scale)), max(1, round(image.height * scale))), Image.Resampling.LANCZOS)
            images.append(image)
        if images:
            options['image'] = images
        if self.model['negative']:
            options['negative_prompt'] = self.model['negative']

        def on_step(pipe:Any, step:int, timestep:Any, values:dict)->dict:
            on_progress((step + 1) / self.model['steps'])
            return values

        # the model's own safety checker blacks a picture out: other seeds
        for attempt in range(3):
            with self.torch.inference_mode():
                result = self.pipe(
                    **options, width=self.model['width'], height=self.model['height'], num_inference_steps=self.model['steps'], guidance_scale=self.model['guidance'],
                    generator=self.torch.Generator('cpu').manual_seed(seed + attempt * 1000), callback_on_step_end=on_step
                )
            if not any(getattr(result, 'nsfw_content_detected', None) or []):
                break
        else:
            raise ValueError('blacked out by the safety checker of the model')
        # never half a picture under its name
        trim_border(result.images[0]).save(f'{file}.tmp', format='JPEG', quality=95, subsampling=0)
        os.replace(f'{file}.tmp', file)

def pick_device(wanted:str)->str:
    # e2v's device names: the ROCm and Jetson builds of torch run through torch.cuda
    import torch
    device = {'rocm': 'cuda', 'jetson': 'cuda'}.get(wanted, wanted)
    found = {'cuda': torch.cuda.is_available, 'xpu': lambda: hasattr(torch, 'xpu') and torch.xpu.is_available(), 'mps': torch.backends.mps.is_available}
    return device if device in found and found[device]() else 'cpu'

def main()->int:
    exit_on_sigint()
    proto = stdout_to_stderr()
    # a native crash (SIGSEGV...) prints the python stack to stderr, which e2v shows in its log
    faulthandler.enable()
    parser = argparse.ArgumentParser()
    parser.add_argument('--model', required=True, help='the settings of the model, JSON')
    parser.add_argument('--path', required=True)
    parser.add_argument('--device', default='cpu')
    args = parser.parse_args()

    def reply(data:dict)->None:
        proto.write(json.dumps(data) + '\n')
        proto.flush()

    try:
        painter = Painter(json.loads(args.model), args.path, pick_device(args.device))
    except Exception as e:
        reply({'ready': False, 'error': f'{type(e).__name__}: {e}'})
        return 1
    reply({'ready': True, 'device': painter.device})
    while True:
        raw = sys.stdin.buffer.readline()
        if not raw:
            break
        try:
            request = json.loads(raw)
            started = time.monotonic()
            if request['op'] == 'encode':
                # the ones left out since the last request
                painter.embeds.clear()
                painter.encode(request['prompts'])
                reply({'ok': True})
            else:
                painter.draw(request['prompt'], request['file'], int(request['seed']), request['references'], lambda share: reply({'progress': share}))
                reply({'ok': True, 'file': request['file'], 'seconds': time.monotonic() - started})
        except Exception as e:
            error = f'{type(e).__name__}: {e}'
            painter._free()
            reply({'ok': False, 'error': error, 'oom': 'out of memory' in error.lower()})
    return 0

if __name__ == '__main__':
    sys.exit(main())
