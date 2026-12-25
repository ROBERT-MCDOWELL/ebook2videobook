# Runs in e2v's python_env (torch, transformers) with diffusers from its own folder on PYTHONPATH, started by
# lib/classes/sound_engine.py with SubprocessPipe(keep_alive=True).
#
# protocol (one JSON object per line):
#   stdout <- {"ready": true, "device": "cuda"} once diffusers is imported, the model is loaded by the first request
#             {"ready": false, "error": "..."} then exit 1
#   stdin  -> {"op": "make", "prompt", "file", "seed", "seconds"}
#   stdout <- {"progress": 0..1} at each step, then {"ok": true, "file", "seconds"}, file: a mono WAV
#             {"ok": false, "error": "...", "oom": bool}
#   EOF on stdin -> exit 0 (that is how e2v unloads the model)
import os, gc, sys, json, time, argparse, faulthandler
from typing import Any
from worker_helpers import exit_on_sigint, stdout_to_stderr
from image_worker import pick_device

class SoundMaker:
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
        self.pipe = None

    def free(self)->None:
        gc.collect()
        if self.device != 'cpu':
            getattr(self.torch, self.device).empty_cache()

    def _load(self)->None:
        # half the memory on a GPU, the CPU and Apple have no fast float16 for all of its layers
        dtype = self.torch.float16 if self.device in ('cuda', 'xpu') else self.torch.float32
        pipe = getattr(self.diffusers, self.model['pipeline']).from_pretrained(self.path, dtype=dtype, local_files_only=True)
        # published with a scheduler for 200 steps
        pipe.scheduler = getattr(self.diffusers, self.model['scheduler']).from_config(pipe.scheduler.config)
        pipe.set_progress_bar_config(disable=True)
        pipe.generate_language_model = self._read
        self.pipe = pipe.to(self.device)

    def _read(self, inputs_embeds:Any=None, max_new_tokens:int=8, attention_mask:Any=None, **_:Any)->Any:
        # the one of diffusers calls a function of GPT2Model that transformers 5 has no more. The same without its cache: the model
        # goes on from its own last state, a few times
        count = max_new_tokens or 8
        for _ in range(count):
            state = self.pipe.language_model(inputs_embeds=inputs_embeds, attention_mask=attention_mask, use_cache=False, return_dict=True).last_hidden_state
            inputs_embeds = self.torch.cat([inputs_embeds, state[:, -1:, :]], dim=1)
            if attention_mask is not None:
                attention_mask = self.torch.cat([attention_mask, attention_mask.new_ones((attention_mask.shape[0], 1))], dim=1)
        return inputs_embeds[:, -count:, :]

    def make(self, prompt:str, file:str, seed:int, seconds:float, on_progress:Any)->None:
        import numpy as np
        import soundfile as sf
        if self.pipe is None:
            self._load()
        steps = self.model['steps']
        with self.torch.inference_mode():
            sound = self.pipe(
                prompt, negative_prompt=self.model['negative'], num_inference_steps=steps, audio_length_in_s=float(seconds), guidance_scale=self.model['guidance'],
                # several at once are for a GPU, the pipeline puts the one closest to the text first
                num_waveforms_per_prompt=1 if self.device == 'cpu' else self.model['takes'], generator=self.torch.Generator('cpu').manual_seed(seed),
                callback=lambda step, timestep, latents: on_progress((step + 1) / steps), callback_steps=1
            ).audios[0]
        sound = np.asarray(sound, dtype='float32').reshape(-1)
        if not np.isfinite(sound).all():
            raise ValueError('the model gave no sound')
        peak = float(np.abs(sound).max())
        # never half a sound under its name
        sf.write(f'{file}.tmp', sound * (0.9 / peak) if peak else sound, self.model['samplerate'], format='WAV', subtype='PCM_16')
        os.replace(f'{file}.tmp', file)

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
        maker = SoundMaker(json.loads(args.model), args.path, pick_device(args.device))
    except Exception as e:
        reply({'ready': False, 'error': f'{type(e).__name__}: {e}'})
        return 1
    reply({'ready': True, 'device': maker.device})
    while True:
        raw = sys.stdin.buffer.readline()
        if not raw:
            break
        try:
            request = json.loads(raw)
            started = time.monotonic()
            maker.make(request['prompt'], request['file'], int(request['seed']), request['seconds'], lambda share: reply({'progress': share}))
            reply({'ok': True, 'file': request['file'], 'seconds': time.monotonic() - started})
        except Exception as e:
            error = f'{type(e).__name__}: {e}'
            maker.free()
            reply({'ok': False, 'error': error, 'oom': 'out of memory' in error.lower()})
    return 0

if __name__ == '__main__':
    sys.exit(main())
