import os, sys, json, shutil, threading, subprocess

from typing import Any, Callable, Optional
from lib.classes.subprocess_pipe import SubprocessPipe
from lib.classes.device_installer import DeviceInstaller
from lib.classes.tts_engines.common.hf_download import hf_download
from lib.conf import devices, hf_refused, tts_dir
from lib.conf_image import image_models, image_model_auto, image_auto_order, image_packages
from lib.lang import legends

class ImageCancelled(Exception):
    # the user cancelled the conversion while a picture was drawn
    pass

class ImageMemory(Exception):
    # the model does not fit in the memory of the device
    pass

class ImageEngine:
    # The model that draws the pictures of the storyboard, one of lib/conf_image.py image_models, in its own worker
    # (tts_engines/workers/image_worker.py): its memory goes back to the TTS engine with unload(), and a cancelled picture
    # does not have to be finished
    worker_script = 'image_worker.py'
    error_legend = 'error_image_draw'

    def __init__(self, device:str, model:str, script_mode:str, progress_bar:Optional[Callable]=None, is_cancelled:Optional[Callable[[], bool]]=None)->None:
        self.device = device
        self.is_auto = model == image_model_auto
        self.model = ImageEngine.auto_model(device, script_mode) if self.is_auto else model
        # gradio's progress_bar in GUI mode, None in headless mode
        self.progress_bar = progress_bar
        self.is_cancelled = is_cancelled if is_cancelled is not None else lambda: False
        self.worker = None

    @property
    def cfg(self)->dict:
        return image_models[self.model]

    @staticmethod
    def auto_model(device:str, script_mode:str)->str:
        if device == devices['CPU']['proc']:
            return image_auto_order[-1]
        from lib.classes.vram_detector import VRAMDetector
        # all of its memory, not what is free now: a movie is not drawn half with one model, half with another. A GPU sold
        # with 12 GB reports a little less in GiB
        total_gb = VRAMDetector().detect_vram(device, script_mode).get('total_bytes', 0) / 1000 ** 3
        return next((model for model in image_auto_order if image_models[model]['memory_gb'] <= total_gb), image_auto_order[-1])

    def next_model(self)->Optional[str]:
        # the lighter model after this one, when the user left the choice to auto
        idx = image_auto_order.index(self.model) if self.is_auto else len(image_auto_order)
        return image_auto_order[idx + 1] if idx + 1 < len(image_auto_order) else None

    def start(self)->None:
        cfg = self.cfg
        packages_dir = ImageEngine.install(self.progress_bar)
        path = self._download(cfg)
        # the folder of model_index.json, whatever file came last
        for _ in cfg['files'][-1].split('/'):
            path = os.path.dirname(path)
        # conf.py's OMP_NUM_THREADS=1 is for e2v's own torch: this one takes every physical core
        worker_env = {k: v for k, v in os.environ.items() if k not in ('OMP_NUM_THREADS', 'PYTHONHOME', 'PYTHONSTARTUP')}
        # the bars of diffusers would cut the one of the terminal
        worker_env.update(PYTHONPATH=packages_dir, PYTHONUNBUFFERED='1', PYTHONUTF8='1', TQDM_DISABLE='1')
        worker_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tts_engines', 'workers', self.worker_script)
        msg = legends['msg_worker_starting'].format(engine='diffusers', model=cfg['label'], device=self.device)
        print(msg)
        cmd = [sys.executable, '-u', worker_script, '--model', json.dumps({k: v for k, v in cfg.items() if k != 'files'}), '--path', path, '--device', self.device]
        worker = SubprocessPipe(cmd, is_gui_process=self.progress_bar is not None, total_duration=0, msg=msg, keep_alive=True, env=worker_env)
        if not worker.result:
            worker.stop()
            error = legends['error_worker_failed'].format(engine='diffusers', error=worker.ready_info.get('error'))
            raise RuntimeError(error)
        self.worker = worker

    def _download(self, cfg:dict)->str:
        # returns the path of the last one of its files
        path = ''
        msg = legends['msg_image_downloading'].format(model=cfg['label'], size=cfg['size_gb'])
        for file in cfg['files']:
            try:
                path = hf_download(self.progress_bar, msg, repo_id=cfg['repo'], filename=file, revision=cfg['revision'], cache_dir=tts_dir)
            except Exception as e:
                if not hf_refused(e):
                    raise
                error = legends['error_orpheus_gated'].format(repo=cfg['repo'])
                raise RuntimeError(error) from e
        return path

    def unload(self)->None:
        if self.worker is not None:
            self.worker.stop()
            self.worker = None

    @staticmethod
    def install(progress_bar:Optional[Callable]=None)->str:
        # diffusers in a folder of its own beside the engines' ones (the volume the docker images keep). Returns this folder
        packages_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tts_engines', 'venvs', 'diffusers')
        marker_file = os.path.join(packages_dir, '.e2v_installed.json')
        # another python (an update of e2v): the packages of the former one may not run on it
        wanted = {"packages": image_packages, "python": list(sys.version_info[:2])}
        try:
            with open(marker_file, 'r', encoding='utf-8') as f:
                if json.load(f) == wanted:
                    return packages_dir
        except (OSError, ValueError):
            pass
        msg = legends['msg_image_installing'].format(packages=' '.join(image_packages))
        print(msg)
        if progress_bar is not None:
            progress_bar(0.0, desc=msg)
        shutil.rmtree(packages_dir, ignore_errors=True)
        cmd = [DeviceInstaller.find_uv() or 'uv', 'pip', 'install', '--quiet', '--python', sys.executable, '--target', packages_dir, '--no-deps', *image_packages]
        try:
            result = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
            if result.returncode != 0:
                raise RuntimeError(result.stderr.strip()[-600:])
            # as uv writes in the engines' venvs: nothing of it for git
            with open(os.path.join(packages_dir, '.gitignore'), 'w', encoding='utf-8') as f:
                f.write('*\n')
            with open(marker_file, 'w', encoding='utf-8') as f:
                json.dump(wanted, f)
        except (OSError, RuntimeError) as e:
            shutil.rmtree(packages_dir, ignore_errors=True)
            error = legends['error_image_install'].format(packages=' '.join(image_packages), error=e)
            raise RuntimeError(error) from e
        return packages_dir

    # ---------------------------------------------------------------------
    # requests
    # ---------------------------------------------------------------------
    def encode(self, prompts:list)->None:
        # the prompts of the next pictures, read together (image_worker.py)
        self._send({"op": "encode", "prompts": prompts})

    def look(self, files:list)->None:
        # the pictures whose face is in the next ones, for a model with "faces"
        cfg = self.cfg['faces']
        finder = hf_download(self.progress_bar, '', repo_id=cfg['finder']['repo'], filename=cfg['finder']['file'], revision=cfg['finder']['revision'], cache_dir=tts_dir)
        self._send({"op": "look", "files": files, "adapter": self._download(cfg), "finder": finder})

    def draw(self, prompt:str, file:str, seed:int, references:list, on_progress:Optional[Callable[[float], None]]=None)->float:
        # one picture into file, returns its seconds. references: the ones of Pictures.references(). Raises ValueError when this one cannot be drawn, the next ones may
        return self._send({"op": "draw", "prompt": prompt, "file": file, "seed": seed, "references": references}, on_progress).get('seconds', 0.0)

    def _send(self, request:dict, on_progress:Optional[Callable[[float], None]]=None)->dict:
        # a picture takes minutes on a CPU: the cancellation ends the worker, it does not wait for its reply
        done = threading.Event()
        process = self.worker.process

        def watch()->None:
            while not done.wait(0.5):
                if self.is_cancelled():
                    process.kill()
                    return

        threading.Thread(target=watch, daemon=True).start()
        try:
            reply = self.worker.send(request, on_progress if on_progress is not None else lambda share: None)
        finally:
            done.set()
        if self.is_cancelled():
            raise ImageCancelled()
        if reply.get('ok'):
            return reply
        error = legends[self.error_legend].format(model=self.cfg['label'], error=reply.get('error'))
        if reply.get('oom') or process.poll() == -9:
            # -9: Linux ends the process that takes too much memory
            raise ImageMemory(error)
        if process.poll() is not None:
            raise RuntimeError(error)
        raise ValueError(error)
