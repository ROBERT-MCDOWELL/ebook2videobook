import gc

from typing import Any, Callable, Optional
from lib.classes.image_engine import ImageEngine, ImageCancelled
from lib.conf_sound import sound_models, default_sound_model, soundtrack_rate
from lib.lang import legends

class SoundEngine(ImageEngine):
    # The model that makes the ambiences, in its worker (tts_engines/workers/sound_worker.py). Its files, its packages, its errors and
    # its cancellation are the ones of ImageEngine
    worker_script = 'sound_worker.py'
    error_legend = 'error_sound'

    def __init__(self, device:str, progress_bar:Optional[Callable]=None, is_cancelled:Optional[Callable[[], bool]]=None)->None:
        super().__init__(device, default_sound_model, '', progress_bar, is_cancelled)

    @property
    def cfg(self)->dict:
        return sound_models[self.model]

    def is_dead(self)->bool:
        # nothing more to expect of it
        return self.worker is None or self.worker.process.poll() is not None

    def make(self, prompt:str, file:str, seed:int, seconds:float, desc:str, on_progress:Callable[[float], None])->None:
        # a sound into file (WAV), raises like draw()
        if self.worker is None:
            self.start()
        self._send({"op": "make", "prompt": prompt, "file": file, "seed": seed, "seconds": seconds}, on_progress)

class MusicEngine:
    # The music of the scenes, by the models of the interludes: its own bars, its own way out when the memory is short. Same methods
    # as SoundEngine

    def __init__(self, device:str, model:str, script_mode:str, session_id:str, progress_bar:Optional[Callable]=None, is_cancelled:Optional[Callable[[], bool]]=None)->None:
        from lib.classes.interlude_generator import InterludeGenerator
        self.is_cancelled = is_cancelled if is_cancelled is not None else lambda: False
        # stereo whatever the audiobook is: it leaves the middle to the voices
        self.generator = InterludeGenerator(device, 2, progress_bar, script_mode, model, session_id)

    @property
    def model(self)->str:
        # MusicGen takes over from Magenta where it cannot run
        return self.generator.music_model

    def is_dead(self)->bool:
        return self.generator is None

    def make(self, prompt:str, file:str, seed:int, seconds:float, desc:str, on_progress:Callable[[float], None])->None:
        import torch
        torch.manual_seed(seed)
        made = self.generator.generate_interlude(prompt, file, duration=int(seconds), samplerate=soundtrack_rate, desc=desc, is_cancelled=self.is_cancelled)
        if self.is_cancelled():
            raise ImageCancelled()
        if made is None:
            # told by the generator already
            error = legends['error_music']
            raise ValueError(error)

    def unload(self)->None:
        if self.generator is not None:
            self.generator.unload()
            self.generator = None
            MusicEngine._free()

    @staticmethod
    def _free()->None:
        import torch
        gc.collect()
        for device in ('cuda', 'xpu', 'mps'):
            module: Any = getattr(torch, device, None)
            if module is not None and (torch.backends.mps.is_available() if device == 'mps' else module.is_available()):
                module.empty_cache()
