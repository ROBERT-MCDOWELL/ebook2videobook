from typing import Callable, Optional
from lib.classes.image_engine import ImageEngine
from lib.conf import devices
from lib.conf_motion import motion_models

class MotionEngine(ImageEngine):
    # The model that sets the pictures in motion, "speaks" or "moves" of lib/conf_motion.py motion_models: one at a time, each in
    # its worker (tts_engines/workers/motion_worker.py). Its files, its packages, its errors and its cancellation are the ones
    # of ImageEngine
    worker_script = 'motion_worker.py'
    error_legend = 'error_motion'

    def __init__(self, device:str, model:str, progress_bar:Optional[Callable]=None, is_cancelled:Optional[Callable[[], bool]]=None)->None:
        super().__init__(device, model, '', progress_bar, is_cancelled)

    @property
    def cfg(self)->dict:
        return motion_models[self.model]

    @staticmethod
    def memory_gb(device:str, script_mode:str)->float:
        # all the memory of the GPU, 0 for a CPU device
        if device == devices['CPU']['proc']:
            return 0.0
        from lib.classes.vram_detector import VRAMDetector
        return VRAMDetector().detect_vram(device, script_mode).get('total_bytes', 0) / 1000 ** 3

    def encode(self, shots:list)->None:
        # [{"prompt", "audio"}] of the next clips, read together
        self._send({"op": "encode", "shots": shots})

    def animate(self, prompt:str, audio:str, picture:str, frames:int, file:str, seed:int, on_progress:Optional[Callable[[float], None]]=None)->dict:
        # the clip of a picture, as raw frames into file: {"frames", "width", "height", "seconds"}. Raises like draw()
        return self._send({"op": "animate", "prompt": prompt, "audio": audio, "picture": picture, "frames": frames, "file": file, "seed": seed}, on_progress)
