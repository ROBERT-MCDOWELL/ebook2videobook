# Runs in e2v's python_env (torch, transformers) with diffusers from its own folder on PYTHONPATH, started by
# lib/classes/image_engine.py with SubprocessPipe(keep_alive=True).
#
# protocol (one JSON object per line):
#   stdout <- {"ready": true, "device": "cuda"} once diffusers is imported, the model is loaded by the first request
#             {"ready": false, "error": "..."} then exit 1
#   stdin  -> {"op": "encode", "prompts": ["...", ...]}, the prompts of the next pictures
#   stdout <- {"ok": true}
#   stdin  -> {"op": "look", "files": ["...", ...], "adapter", "finder"}, the pictures whose face the next ones have, the model that
#             tells the image model of them (its encoder beside it), the one that finds the face
#   stdout <- {"ok": true}
#   stdin  -> {"op": "draw", "prompt", "file", "seed", "references": [{"file", "crop": [left, top, right, bottom] or null}]},
#             crop: the part of the picture to look at, in shares of its size. For a face, also "part": [left, right] of the picture
#             to paint where it is, "strength" and "start", the share of the steps done without it
#   stdout <- {"progress": 0..1} at each step, then {"ok": true, "file", "seconds"}
#             {"ok": false, "error": "...", "oom": bool} for both
#   EOF on stdin -> exit 0 (that is how e2v unloads the model)
#
# The text encoder of FLUX.2 is as big as the model that draws. With the memory for one of them only, they take turns:
# e2v sends the prompts of many pictures at once, so the change is rare
import os, gc, sys, json, time, argparse, faulthandler
from typing import Any
from worker_helpers import exit_on_sigint, stdout_to_stderr
from picture_helpers import crop_face, trim_border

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
        # {file: its face as the image model is told of it}
        self.faces = {}
        self.adapter = None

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

    def look(self, files:list, adapter:str, finder:str)->None:
        self.adapter = adapter
        files = [file for file in files if file not in self.faces]
        if not files:
            return
        from PIL import Image
        from transformers import CLIPImageProcessor, CLIPVisionModelWithProjection
        # as big as the model that draws, which has drawn the portraits: read again after it, it takes seconds
        self.pipe = None
        self._free()
        encoder = CLIPVisionModelWithProjection.from_pretrained(os.path.join(os.path.dirname(adapter), 'image_encoder'), dtype=self.dtype, local_files_only=True).eval().to(self.device)
        processor = CLIPImageProcessor()
        with self.torch.inference_mode():
            for file in files:
                with Image.open(file) as image:
                    face = crop_face(image.convert('RGB'), finder)
                pixels = processor(face, return_tensors='pt').pixel_values.to(self.device, self.dtype)
                # without anybody first: what the guidance goes away from
                self.faces[file] = self.torch.stack([encoder(p, output_hidden_states=True).hidden_states[-2] for p in (self.torch.zeros_like(pixels), pixels)]).cpu()
        del encoder
        self._free()

    def _give_faces(self, references:list)->dict:
        # the options of the pipeline for these faces, none for a picture without any
        faces = [reference for reference in references if reference['file'] in self.faces]
        if faces and self.pipe.unet.encoder_hid_proj is None:
            self.pipe.load_ip_adapter(os.path.dirname(self.adapter), subfolder='', weight_name=os.path.basename(self.adapter), image_encoder_folder=None, local_files_only=True)
        if self.pipe.unet.encoder_hid_proj is None:
            return {}
        self.pipe.set_ip_adapter_scale(0.0)
        if not faces:
            # it asks for one all the same
            return {'ip_adapter_image_embeds': [next(iter(self.faces.values())).to(self.device)]}
        options = {'ip_adapter_image_embeds': [self.torch.cat([self.faces[face['file']] for face in faces], dim=1).to(self.device)]}
        if any(face['part'] != [0, 1] for face in faces):
            from diffusers.image_processor import IPAdapterMaskProcessor
            width, height = self.model['width'], self.model['height']
            masks = self.torch.zeros(len(faces), 1, height, width)
            for mask, face in zip(masks, faces):
                mask[:, :, round(face['part'][0] * width):round(face['part'][1] * width)] = 1
            masks = IPAdapterMaskProcessor().preprocess(masks, height=height, width=width)
            options['cross_attention_kwargs'] = {'ip_adapter_masks': [masks.reshape(1, len(faces), height, width)]}
        return options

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
        faces = [reference for reference in references if 'part' in reference]
        if self.faces:
            options.update(self._give_faces(faces))
        first = round(faces[0]['start'] * self.model['steps']) if faces else -1

        def give_strength()->None:
            strengths = [face['strength'] for face in faces]
            self.pipe.set_ip_adapter_scale([strengths] if 'cross_attention_kwargs' in options else strengths[0])

        def on_step(pipe:Any, step:int, timestep:Any, values:dict)->dict:
            on_progress((step + 1) / self.model['steps'])
            if step + 1 == first:
                give_strength()
            return values

        # the model's own safety checker blacks a picture out: other seeds
        for attempt in range(3):
            if first == 0:
                give_strength()
            elif faces:
                self.pipe.set_ip_adapter_scale(0.0)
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
            if request['op'] == 'look':
                painter.look(request['files'], request['adapter'], request['finder'])
                reply({'ok': True})
            elif request['op'] == 'encode':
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
