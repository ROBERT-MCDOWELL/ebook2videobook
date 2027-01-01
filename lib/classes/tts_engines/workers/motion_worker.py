# Runs in e2v's python_env (torch, transformers) with diffusers from its own folder on PYTHONPATH, started by
# lib/classes/motion_engine.py with SubprocessPipe(keep_alive=True).
#
# protocol (one JSON object per line):
#   stdout <- {"ready": true, "device": "cuda"} once diffusers is imported, the model is loaded by the first request
#             {"ready": false, "error": "..."} then exit 1
#   stdin  -> {"op": "encode", "shots": [{"prompt", "audio"}]}, the next ones, audio: a 16 kHz mono WAV, '' for a shot where
#             nobody speaks
#   stdout <- {"ok": true}
#   stdin  -> {"op": "animate", "prompt", "audio", "picture", "frames", "file", "seed"}
#   stdout <- {"progress": 0..1} at each step, then {"ok": true, "frames", "width", "height", "seconds"}: file has the frames as
#             they are, 3 bytes per pixel (RGB)
#             {"ok": false, "error": "...", "oom": bool} for both
#   EOF on stdin -> exit 0 (that is how e2v unloads the model)
#
# The model that reads the prompts, and the voices, is as big as the one that draws, or three times bigger: they never are in the
# memory together, and what does not fit on the GPU is read from the RAM or the disk
import os, gc, sys, json, time, shutil, argparse, tempfile, faulthandler, subprocess
from typing import Any, Callable
from worker_helpers import exit_on_sigint, stdout_to_stderr
from picture_helpers import trim_border

class Animator:
    # what the models have in common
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
        self.transformers = transformers
        self.model = model
        self.path = path
        self.device = device
        self.dtype = torch.bfloat16
        self.pipe = None
        # {(prompt, audio): what the model reads of them} of the shots to come
        self.embeds = {}
        self.on_step = lambda: None

    def free(self)->None:
        gc.collect()
        if self.device != 'cpu':
            getattr(self.torch, self.device).empty_cache()

    def _room(self)->dict:
        # {the GPU as accelerate names it: its free bytes}, empty on a CPU
        if self.device == 'cuda':
            return {0: self.torch.cuda.mem_get_info()[0]}
        # these ones do not tell what is free
        if self.device == 'xpu':
            return {0: self.torch.xpu.get_device_properties(0).total_memory * 0.875}
        return {'mps': self.torch.mps.recommended_max_memory() * 0.875} if self.device == 'mps' else {}

    def _load_encoder(self, folder:str)->Any:
        # on the GPU as much as there is room, the rest in the RAM, then on the disk: each layer comes to the GPU for its turn
        import psutil
        memory = {**{gpu: int(room * 0.8) for gpu, room in self._room().items()}, "cpu": int(psutil.virtual_memory().available * 0.6)}
        return getattr(self.transformers, self.model['encoder']).from_pretrained(
            os.path.join(self.path, 'text_encoder'), dtype=self.dtype, local_files_only=True, device_map='auto', max_memory=memory, offload_folder=folder
        )

    def _load_processor(self)->Any:
        # the whole one asks for torchvision, which e2v removes on purpose (see remove_torchvision()), to read videos: only the
        # words and the voices are read here
        path, base = os.path.join(self.path, 'tokenizer'), getattr(self.transformers, self.model['processor'])

        class Processor(base):
            def check_argument_for_proper_class(self, name:str, value:Any)->None:
                pass

        parts = {"tokenizer": self.transformers.AutoTokenizer.from_pretrained(path, local_files_only=True)}
        if 'feature_extractor' in base.get_attributes():
            parts['feature_extractor'] = self.transformers.WhisperFeatureExtractor.from_pretrained(path, local_files_only=True)
        with open(os.path.join(path, 'chat_template.jinja'), encoding='utf-8') as f:
            template = f.read()
        return Processor(**{name: parts.get(name) for name in base.get_attributes()}, chat_template=template)

    def _read(self, shots:list, encoder:Any)->None:
        raise NotImplementedError

    def _finish(self, shots:list)->None:
        # what is left to read of them once the encoder gave its memory back
        pass

    def _load(self)->None:
        raise NotImplementedError

    def _frames(self, prompt:str, audio:str, picture:Any, frames:int, seed:int)->Any:
        # yields the frames in one or several arrays of bytes (frames, height, width, 3)
        raise NotImplementedError

    def encode(self, shots:list)->None:
        shots = [(shot['prompt'], shot['audio']) for shot in shots]
        shots = [shot for shot in dict.fromkeys(shots) if shot not in self.embeds]
        if not shots:
            return
        self.pipe = None
        self.free()
        with tempfile.TemporaryDirectory() as folder, self.torch.inference_mode():
            encoder = self._load_encoder(folder)
            self._read(shots, encoder)
            del encoder
            self.free()
            self._finish(shots)
        self.free()

    def animate(self, prompt:str, audio:str, picture:str, frames:int, file:str, seed:int, on_progress:Callable[[float], None])->dict:
        from PIL import Image
        self.encode([{"prompt": prompt, "audio": audio}])
        if self.pipe is None:
            self._load()
            # one call per step, the pipelines do not all tell theirs
            self.pipe.transformer.register_forward_hook(lambda *args: self.on_step())
            # else the frames are decoded all at once, 30 GB of memory
            self.pipe.vae.enable_tiling()
        steps, done = self.steps(frames), 0

        def on_step()->None:
            nonlocal done
            done += 1
            # the frames are decoded after the last one
            on_progress(min(1.0, done / steps) * 0.95)

        self.on_step = on_step
        with Image.open(picture) as image:
            image = self._fit(image.convert('RGB'))
        count = 0
        try:
            with open(file, 'wb') as f, self.torch.inference_mode():
                for part in self._frames(prompt, audio, image, frames, seed):
                    part = part[:frames - count]
                    f.write(part.tobytes())
                    count += len(part)
        except BaseException:
            os.remove(file)
            raise
        return {"frames": count, "width": self.model['width'], "height": self.model['height']}

    def _fit(self, image:Any)->Any:
        # the picture in the shape of the movie, without the border of one drawn before they were cut off, or of the user. In a
        # tall one the faces are above the middle
        from PIL import Image, ImageOps
        return ImageOps.fit(trim_border(image), (self.model['width'], self.model['height']), Image.Resampling.LANCZOS, centering=(0.5, 0.3))

    @staticmethod
    def _bytes(frames:Any)->Any:
        # (frames, height, width, 3) from 0 to 1 -> 0 to 255
        return (frames * 255).round().clip(0, 255).astype('uint8')

class Mover(Animator):
    # a picture and what happens next. The model makes a few seconds at once: a longer shot goes on from its last frame
    def parts(self, frames:int)->list:
        # the frames of each part, a multiple of frames_step and one, the first of a following one is the last of the one before
        longest, shortest = self.model['frames'], self.model['frames_min']
        parts, left = [], frames
        while left > 0:
            wanted = min(longest, max(shortest, left + (1 if parts else 0)))
            wanted += (1 - wanted) % self.model['frames_step']
            parts.append(min(longest, wanted))
            left -= parts[-1] - (1 if len(parts) > 1 else 0)
        return parts

    def steps(self, frames:int)->int:
        return len(self.parts(frames)) * self.model['steps']

    def _read(self, shots:list, encoder:Any)->None:
        pipe = self._pipeline(text_encoder=encoder, tokenizer=self._load_processor(), transformer=None, vae=None, scheduler=None)
        pipe.text_encoder_2.to(self.device)
        for prompt, audio in shots:
            embeds, pooled, mask, *_ = pipe.encode_prompt(prompt, do_classifier_free_guidance=False, device=self.torch.device(self.device))
            # the pipeline takes no mask with them: the words alone
            embeds = embeds if mask is None else embeds[mask].unsqueeze(0)
            self.embeds[(prompt, audio)] = (embeds.cpu(), pooled.cpu())

    def _pipeline(self, **parts:Any)->Any:
        # it also makes a sound track, nobody would hear it
        pipe = getattr(self.diffusers, self.model['pipeline']).from_pretrained(self.path, dtype=self.dtype, local_files_only=True, audio_vae=None, vocoder=None, **parts)
        pipe.set_progress_bar_config(disable=True)
        return pipe

    def _load(self)->None:
        self.pipe = self._pipeline(text_encoder=None, tokenizer=None, text_encoder_2=None, tokenizer_2=None).to(self.device)

    def _options(self, picture:Any, *read:Any)->dict:
        # what this pipeline alone is given. read: what was kept of the prompt
        embeds, pooled = read
        return {"prompt_embeds": embeds, "pooled_prompt_embeds": pooled, "image": picture, "num_inference_steps": self.model['steps'], "sample_audio": False}

    def _frames(self, prompt:str, audio:str, picture:Any, frames:int, seed:int)->Any:
        from PIL import Image
        read = [value.to(self.device) for value in self.embeds[(prompt, audio)]]
        for i, count in enumerate(self.parts(frames)):
            result = self.pipe(
                **self._options(picture, *read), width=self.model['width'], height=self.model['height'], num_frames=count, guidance_scale=1.0,
                generator=self.torch.Generator('cpu').manual_seed(seed + i), output_type='np'
            )
            part = self._bytes(result.frames[0])
            picture = Image.fromarray(part[-1])
            yield part[1 if i else 0:]

class LTXMover(Mover):
    # the same with LTX-2.5, much bigger. What its encoder says of a prompt goes through its connectors, 6 GB more: they work once
    # the encoder is gone, before the model that draws comes
    def _part(self, name:str, folder:str, **options:Any)->Any:
        # the double precision of its positions is not known by the GPU of a Mac
        if self.device == 'mps' and folder in ('connectors', 'transformer'):
            options['rope_double_precision'] = False
        return getattr(self.diffusers, name).from_pretrained(os.path.join(self.path, folder), dtype=self.dtype, local_files_only=True, **options)

    def _pipeline(self, **parts:Any)->Any:
        # the ones it can do without are not downloaded
        pipe = getattr(self.diffusers, self.model['pipeline']).from_pretrained(
            self.path, local_files_only=True, connectors=None, vocoder=None, processor=None, prompt_enhancer=None, duration_head=None, **parts
        )
        pipe.set_progress_bar_config(disable=True)
        return pipe

    def _read(self, shots:list, encoder:Any)->None:
        tokenizer = self.transformers.AutoTokenizer.from_pretrained(os.path.join(self.path, 'tokenizer'), local_files_only=True)
        pipe = self._pipeline(text_encoder=encoder, tokenizer=tokenizer, transformer=None, vae=None, audio_vae=None, scheduler=None)
        # without its last layer, which guesses the next word: 1 GB of memory
        pipe.text_encoder = encoder.model
        for prompt, audio in shots:
            embeds, mask, *_ = pipe.encode_prompt(prompt, do_classifier_free_guidance=False, device=self.torch.device(self.device))
            # 0.4 MB for a word, the empty places before the first one are not kept
            self.embeds[(prompt, audio)] = (embeds[mask.bool()].cpu(), mask.cpu())

    def _finish(self, shots:list)->None:
        connectors = self._part('LTX2TextConnectors', 'connectors').to(self.device)
        for shot in shots:
            words, mask = (value.to(self.device) for value in self.embeds[shot])
            embeds = words.new_zeros(*mask.shape, words.shape[-1])
            embeds[mask.bool()] = words
            self.embeds[shot] = tuple(value.cpu() for value in connectors(embeds, mask))

    def _load(self)->None:
        parts = {name: self._part(kind, name).to(self.device) for name, kind in (('vae', 'AutoencoderKLLTX2Video'), ('audio_vae', 'AutoencoderKLLTX2Audio'))}
        kind, options = self.diffusers.LTX2VideoTransformer3DModel, {}
        room = self._room()
        if room:
            # as many of its blocks on the GPU as there is room for beside their work, the others come there for their turn. In the RAM
            # they are the files themselves (mmap): the system takes this memory back when it needs it, and reads them again. 1 GB at
            # least: with nothing of it on the GPU, it would work on the CPU
            kind._no_split_modules = kind._repeated_blocks
            options = {"device_map": 'auto', "max_memory": {**{gpu: max(10 ** 9, int(free - self.model['work_gb'] * 1e9)) for gpu, free in room.items()}, "cpu": 10 ** 15}}
        self.pipe = self._pipeline(text_encoder=None, tokenizer=None, transformer=self._part(kind.__name__, 'transformer', **options), **parts)
        # it also makes a sound track, nobody would hear it
        self.pipe.vocoder = lambda sound: None

    def _options(self, picture:Any, *read:Any)->dict:
        from diffusers.pipelines.ltx2.utils import DISTILLED_SIGMA_VALUES
        # already done in _finish()
        self.pipe.connectors = lambda *args, **options: read
        # one pass for each step, as it was distilled: no guidance of any kind
        return {
            "prompt_embeds": read[0], "prompt_attention_mask": read[2], "image": self._compressed(picture), "image_crf": 0, "frame_rate": float(self.model['fps']), "sigmas": DISTILLED_SIGMA_VALUES,
            "stg_scale": 0.0, "modality_scale": 1.0, "audio_guidance_scale": 1.0, "audio_stg_scale": 0.0, "audio_modality_scale": 1.0
        }

    def _compressed(self, picture:Any)->Any:
        # as the first frame of a video, what it learned from. diffusers asks for PyAV to do it, e2v has ffmpeg
        from PIL import Image
        ffmpeg = [shutil.which('ffmpeg') or 'ffmpeg', '-loglevel', 'error']
        raw, soft = ['-f', 'rawvideo', '-pix_fmt', 'rgb24'], ['-sws_flags', 'bilinear']
        x264 = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(self.model['crf']), '-pix_fmt', 'yuv420p', '-f', 'h264']
        try:
            video = subprocess.run([*ffmpeg, *raw, '-s', f'{picture.width}x{picture.height}', '-r', '1', '-i', '-', *soft, *x264, '-'], input=picture.tobytes(), capture_output=True, check=True).stdout
            frame = subprocess.run([*ffmpeg, '-f', 'h264', '-i', '-', *soft, *raw, '-'], input=video, capture_output=True, check=True).stdout
            return Image.frombytes('RGB', picture.size, frame)
        except (OSError, ValueError, subprocess.CalledProcessError) as e:
            # a ffmpeg without x264: the picture as it is
            print(f'LTXMover._compressed(): {e}', file=sys.stderr)
            return picture

class Speaker(Animator):
    # a picture and a voice: who is on it says these words
    def chunks(self, frames:int)->tuple:
        # (chunks, latent frames of each, 4 frames in one but the first): no longer than the words
        count = -(-frames // self.model['frames'])
        return count, -(-(max(self.model['frames_min'], -(-frames // count)) - 1) // 4) + 1

    def steps(self, frames:int)->int:
        return self.chunks(frames)[0] * self.model['steps']

    def _blocks(self, names:list, **parts:Any)->Any:
        # the pipeline is made of blocks, only the ones asked for are loaded
        blocks = getattr(self.diffusers, self.model['pipeline'])()
        for name in list(blocks.sub_blocks):
            if name not in names:
                blocks.sub_blocks.pop(name)
        pipe = blocks.init_pipeline(self.path)
        pipe.update_components(**parts)
        # the ones of this folder, the file names the repository
        pipe.load_components(dtype=self.dtype, pretrained_model_name_or_path=self.path, local_files_only=True)
        pipe.set_progress_bar_config(disable=True)
        missing = [name for name, spec in pipe._component_specs.items() if spec.default_creation_method == 'from_pretrained' and getattr(pipe, name, None) is None]
        if missing:
            # diffusers only logs it
            raise RuntimeError(f"{', '.join(missing)} could not be loaded from {self.path}")
        return pipe

    def _read(self, shots:list, encoder:Any)->None:
        import numpy as np
        import soundfile as sf
        pipe = self._blocks(['text_encoder'], text_encoder=encoder, tokenizer=self._load_processor())
        pipe.text_encoder_2.to(self.device)
        for prompt, audio in shots:
            sound, rate = sf.read(audio, dtype='float32')
            count, latents = self.chunks(round(len(sound) / rate * self.model['fps']))
            state = pipe(prompt=prompt, audio=np.ascontiguousarray(sound), num_latent_frames=latents, fps=self.model['fps'], num_chunks=count)
            self.embeds[(prompt, audio)] = {name: value.cpu() if hasattr(value, 'cpu') else value for name in ('prompt_embeds', 'pooled_prompt_embeds', 'audio_embeds', 'num_chunks', 'track_seconds') if (value := state.get(name)) is not None}

    def _load(self)->None:
        self.pipe = self._blocks(['vae_encoder', 'denoise', 'decode']).to(self.device)

    def _frames(self, prompt:str, audio:str, picture:Any, frames:int, seed:int)->Any:
        embeds = {name: value.to(self.device) if hasattr(value, 'to') else value for name, value in self.embeds[(prompt, audio)].items()}
        videos = self.pipe(
            **embeds, image=picture, width=self.model['width'], height=self.model['height'], num_latent_frames=self.chunks(frames)[1], fps=self.model['fps'],
            num_inference_steps=self.model['steps'], generator=self.torch.Generator('cpu').manual_seed(seed), output='videos', output_type='np'
        )
        yield self._bytes(videos[0])

# by their pipeline
animators = {"KandinskyS2VDistilledAutoBlocks": Speaker, "Kandinsky6TI2VAPipeline": Mover, "LTX2ImageToVideoPipeline": LTXMover}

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
        model = json.loads(args.model)
        animator = animators[model['pipeline']](model, args.path, pick_device(args.device))
    except Exception as e:
        reply({'ready': False, 'error': f'{type(e).__name__}: {e}'})
        return 1
    reply({'ready': True, 'device': animator.device})
    while True:
        raw = sys.stdin.buffer.readline()
        if not raw:
            break
        try:
            request = json.loads(raw)
            started = time.monotonic()
            if request.pop('op') == 'encode':
                # the ones left out since the last request
                animator.embeds.clear()
                animator.encode(request['shots'])
                reply({'ok': True})
            else:
                done = animator.animate(**request, on_progress=lambda share: reply({'progress': share}))
                reply({'ok': True, **done, 'seconds': time.monotonic() - started})
        except Exception as e:
            import traceback
            traceback.print_exc()
            error = f'{type(e).__name__}: {e}'
            animator.free()
            reply({'ok': False, 'error': error, 'oom': any(words in error.lower() for words in ('out of memory', 'cannot allocate memory'))})
    return 0

if __name__ == '__main__':
    sys.exit(main())
