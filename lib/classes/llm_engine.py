import os, io, sys, re, glob, json, time, queue, base64, shutil, signal, hashlib, secrets, platform, tarfile, zipfile, threading, subprocess, urllib.parse, urllib.request
import psutil, requests

from tqdm import tqdm
from typing import Any, Callable, Optional
from lib.classes.subprocess_pipe import SubprocessPipe
from lib.classes.bug_reporter import bug_reporter
from lib.classes.tts_engines.common.hf_download import hf_download
from lib.conf import devices, systems, tts_dir, has_vulkan_gpu, get_cuda_compute_caps
from lib.conf_llm import (
    llamacpp_packages, llamacpp_version, llamacpp_build_options, llamacpp_build_skipped, llamacpp_build_job_gb,
    llm_models, llm_model_auto, llm_auto_order, llm_context, llm_eyes_context, llm_eyes_pixels, llm_temperature, llm_max_tokens, llm_timeout, llm_external
)
from lib.lang import legends

class LLMCancelled(Exception):
    # the user cancelled the conversion while the LLM was working
    pass

class LLMTruncated(Exception):
    # the answer reached llm_max_tokens before its end: ask for less at once
    pass

class LLMEngine:
    # One LLM answering in JSON: llama.cpp's llama-server on this machine (guarded by workers/llamacpp_worker.py), or the
    # external OpenAI compatible server of lib/conf_llm.py llm_external(). Both speak the same HTTP API, ask() is for both.
    # GPU packages first on a GPU device (CUDA then Vulkan, Metal), then the CPU one with an alert: an LLM on CPU is slow,
    # it does not fail. unload() gives the memory back, the TTS engine needs it next

    # one installation at a time: two tabs of the interface would unpack, or compile for minutes, into the same folder
    install_lock = threading.Lock()

    def __init__(self, device:str, model:str, script_mode:str, progress_bar:Optional[Callable]=None, alert:Optional[Callable[[str], None]]=None, is_cancelled:Optional[Callable[[], bool]]=None, has_eyes:bool=False)->None:
        self.device = device
        self.model = model
        # to look at pictures (ask()'s image). An external server has eyes or not, its first answer tells
        self.has_eyes = has_eyes
        self.script_mode = script_mode
        # gradio's progress_bar in GUI mode, None in headless mode
        self.progress_bar = progress_bar
        self.alert = alert if alert is not None else print
        self.is_cancelled = is_cancelled if is_cancelled is not None else lambda: False
        self.external = llm_external()
        self.worker = None
        self.base_url = None
        self.api_key = None
        # the one of llm_models that runs, '' for a file of the user
        self.picked = ''
        # the model as the messages and the story file name it
        self.label = ''
        # request fields the external server refused, not sent again
        self.refused = set()
        self.is_ollama = False
        self.http = requests.Session()

    def start(self)->None:
        if self.external is not None:
            self._start_external()
        else:
            self._start_local()

    def unload(self)->None:
        if self.worker is not None:
            self.worker.stop()
            self.worker = None
        if self.is_ollama and urllib.parse.urlsplit(self.base_url).hostname in ('localhost', '127.0.0.1', '::1'):
            # it keeps the model 5 more minutes in the memory the image model or the TTS engine needs next
            try:
                self.http.post(f"{self.base_url.removesuffix('/v1')}/api/generate", json={"model": self.external['model'], "keep_alive": 0}, timeout=10, auth=self._auth, allow_redirects=False)
            except requests.RequestException:
                pass
        self.http.close()

    # ---------------------------------------------------------------------
    # external server
    # ---------------------------------------------------------------------
    def _start_external(self)->None:
        self.base_url = self.external['url']
        self.api_key = self.external['api_key']
        model = self.external['model']
        if not model:
            try:
                r = self.http.get(f'{self.base_url}/models', timeout=30, auth=self._auth, allow_redirects=False)
                r.raise_for_status()
                model = next((item['id'] for item in r.json().get('data', []) if item.get('id')), '')
            except Exception as e:
                error = legends['error_llm_server'].format(host=self._host(), error=e)
                raise RuntimeError(error) from e
            if not model:
                error = legends['error_llm_server'].format(host=self._host(), error=legends['error_llm_server_no_model'])
                raise RuntimeError(error)
        self.external['model'] = model
        self.label = model
        self.is_ollama = self._find_ollama()
        msg = legends['msg_llm_external'].format(model=model, host=self._host())
        print(msg)

    def _find_ollama(self)->bool:
        # Ollama has an API of its own beside the OpenAI one, the other servers know nothing of this address
        try:
            r = self.http.get(f"{self.base_url.removesuffix('/v1')}/api/version", timeout=10, auth=self._auth, allow_redirects=False)
            data = r.json() if r.ok else None
        except (requests.RequestException, ValueError):
            return False
        return isinstance(data, dict) and 'version' in data

    def _host(self)->str:
        # the server without what its url may hold (user, password, query)
        return urllib.parse.urlsplit(self.base_url or '').hostname or str(self.base_url)

    def _auth(self, request:requests.PreparedRequest)->requests.PreparedRequest:
        # an auth function: requests lets a ~/.netrc entry of the host replace a plain Authorization header
        if self.api_key:
            request.headers['Authorization'] = f'Bearer {self.api_key}'
        return request

    # ---------------------------------------------------------------------
    # llama-server on this machine
    # ---------------------------------------------------------------------
    def _start_local(self)->None:
        attempts = LLMEngine.packages(self.device)
        if self.has_eyes and self.model not in (llm_model_auto, *llm_models):
            # no other package gives it eyes
            self._eyes_path()
        worker_script = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tts_engines', 'workers', 'llamacpp_worker.py')
        self.api_key = secrets.token_urlsafe(24)
        # the worker is stdlib only. conf.py's OMP_NUM_THREADS=1 is for e2v's torch: llama-server sizes its own pool
        worker_env = {k: v for k, v in os.environ.items() if k not in ('PYTHONHOME', 'PYTHONPATH', 'PYTHONSTARTUP', '__PYVENV_LAUNCHER__', 'OMP_NUM_THREADS') and not k.startswith('LLAMA_ARG_')}
        worker_env.update(PYTHONUNBUFFERED='1', LLAMA_API_KEY=self.api_key)
        for attempt, package_name in enumerate(attempts):
            backend = llamacpp_packages[package_name]['backend']
            try:
                server_bin = LLMEngine.install(package_name, self.progress_bar, self.is_cancelled)
                model_path = self._model_path(backend)
                eyes_path = self._eyes_path() if self.has_eyes else None
                if backend == 'cpu' and not self.has_eyes:
                    self.alert(legends['msg_llm_on_cpu'].format(model=self.label))
                msg = legends['msg_worker_starting'].format(engine='llama.cpp', model=self.label, device=f'{package_name}, {backend}')
                print(msg)
                cmd = [sys.executable, '-u', worker_script, '--server', server_bin, '--model', model_path, '--backend', backend, '--context', str(llm_eyes_context if self.has_eyes else llm_context)]
                if eyes_path is not None:
                    cmd += ['--eyes', eyes_path]
                worker = SubprocessPipe(cmd, is_gui_process=self.progress_bar is not None, total_duration=0, msg=msg, keep_alive=True, env=worker_env)
                if not worker.result:
                    error = legends['error_worker_failed'].format(engine='llama.cpp', error=worker.ready_info.get('error'))
                    raise RuntimeError(error)
                self.worker = worker
                self.base_url = f"http://127.0.0.1:{worker.ready_info['port']}/v1"
                # never through a proxy, HTTP_PROXY would catch 127.0.0.1
                self.http.trust_env = False
                return
            except LLMCancelled:
                raise
            except Exception as e:
                if attempt + 1 >= len(attempts):
                    raise
                bug_reporter.event(f'llama.cpp {package_name} failed to start: {e}')
                self.alert(legends['msg_llm_package_failed'].format(package=package_name, error=e, next=attempts[attempt + 1]))

    def _model_path(self, backend:str)->str:
        # the GGUF to load, downloaded on first use: a model of llm_models, or a .gguf file of the user (headless mode)
        if self.model not in llm_models and self.model != llm_model_auto:
            path = os.path.abspath(self.model)
            if not path.lower().endswith('.gguf') or not os.path.isfile(path):
                error = legends['error_llm_model'].format(model=self.model, models=', '.join([llm_model_auto] + list(llm_models)))
                raise ValueError(error)
            self.label = os.path.basename(path)
            return path
        self.picked = self.auto_model(backend) if self.model == llm_model_auto else self.model
        cfg = llm_models[self.picked]
        self.label = cfg['label']
        # llama-server finds the other parts of a split model beside the first one
        return [self._download(cfg, file, cfg['size_gb']) for file in cfg['files']][0]

    def _eyes_path(self)->str:
        # the file that lets the model see: the one of llm_models, or the mmproj beside a .gguf file of the user
        if self.picked:
            cfg = llm_models[self.picked]
            return self._download(cfg, cfg['eyes'], cfg['eyes_gb'])
        path = os.path.abspath(self.model)
        found = sorted(glob.glob(os.path.join(glob.escape(os.path.dirname(path)), '*mmproj*.gguf')))
        if not found:
            error = legends['error_llm_eyes'].format(model=os.path.basename(path))
            raise RuntimeError(error)
        return found[0]

    def _download(self, cfg:dict, file:str, size:float)->str:
        # under models/tts like every model e2v downloads, so the least recently used ones make room there too
        # (lib/classes/models_storage.py)
        local_dir = os.path.join(tts_dir, 'llamacpp', cfg['repo'].replace('/', '--'))
        msg = legends['msg_llm_downloading'].format(model=cfg['label'], size=size)
        if not os.path.isfile(os.path.join(local_dir, *file.split('/'))):
            print(msg)
        return hf_download(self.progress_bar, msg, repo_id=cfg['repo'], filename=file, revision=cfg['revision'], cache_dir=tts_dir, local_dir=local_dir)

    def auto_model(self, backend:str)->str:
        if backend == 'cpu':
            return llm_auto_order[0]
        from lib.classes.vram_detector import VRAMDetector
        # the Vulkan build also serves ROCm and XPU devices, on the GPU the Vulkan driver reports
        memory_device = devices['VULKAN']['proc'] if backend == 'vulkan' else self.device
        free_gb = VRAMDetector().detect_vram(memory_device, self.script_mode).get('free_bytes', 0) / 1024 ** 3
        fitting = [name for name in llm_auto_order if llm_models[name]['memory_gb'] <= free_gb]
        return fitting[-1] if fitting else llm_auto_order[0]

    @staticmethod
    def packages(device:str)->list:
        # the llama-server packages to try on this machine for device, best first
        machine = platform.machine().lower()
        backends = ['cpu']
        if device in (devices['CUDA']['proc'], devices['JETSON']['proc']):
            backends = ['cuda', 'vulkan', 'cpu']
        elif device == devices['MPS']['proc'] or (device == devices['VULKAN']['proc'] and sys.platform == systems['MACOS']):
            backends = ['metal', 'cpu']
        elif device != devices['CPU']['proc']:
            backends = ['vulkan', 'cpu']
        libc, libc_version = platform.libc_ver()
        glibc = tuple(int(x) for x in re.findall(r'\d+', libc_version)[:2]) if libc == 'glibc' else (0, 0)
        macos = tuple(int(x) for x in (platform.mac_ver()[0] or '0').split('.')[:2])
        # a CUDA build below its sm_min aborts at the first kernel. No nvidia-smi answer skips none
        cuda_caps = get_cuda_compute_caps() if 'cuda' in backends else []
        attempts = []
        for name, package in llamacpp_packages.items():
            if package['system'] != sys.platform or machine not in package['machines'] or package['backend'] not in backends:
                continue
            if package.get('glibc_min') and glibc < tuple(int(x) for x in package['glibc_min'].split('.')):
                continue
            if package.get('macos_min') and macos < tuple(int(x) for x in package['macos_min'].split('.')):
                continue
            if package['backend'] == 'cuda' and cuda_caps and max(cuda_caps) < package.get('sm_min', 0):
                continue
            if package['backend'] == 'vulkan' and not has_vulkan_gpu():
                continue
            attempts.append(name)
        attempts.sort(key=lambda name: backends.index(llamacpp_packages[name]['backend']))
        if not attempts:
            machine_desc = f'{sys.platform} {machine}' + (f' glibc {libc_version}' if libc_version else '') + (f' macOS {platform.mac_ver()[0]}' if sys.platform == systems['MACOS'] else '')
            error = legends['error_llm_no_package'].format(machine=machine_desc)
            raise RuntimeError(error)
        return attempts

    @staticmethod
    def install(package_name:str, progress_bar:Optional[Callable]=None, is_cancelled:Optional[Callable[[], bool]]=None)->str:
        # the package under lib/classes/tts_engines/venvs/llamacpp/<package> (the volume the docker images keep), downloaded
        # once, or unpacked from models/tts/llamacpp/packages/<package>/ on an offline machine, then compiled when it is a source.
        # Returns the llama-server path
        with LLMEngine.install_lock:
            return LLMEngine._install(package_name, progress_bar, is_cancelled if is_cancelled is not None else lambda: False)

    @staticmethod
    def _install(package_name:str, progress_bar:Optional[Callable], is_cancelled:Callable[[], bool])->str:
        package = llamacpp_packages[package_name]
        package_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tts_engines', 'venvs', 'llamacpp', package_name)
        marker_file = os.path.join(package_dir, '.e2v_installed.json')
        server_name = 'llama-server.exe' if sys.platform == systems['WINDOWS'] else 'llama-server'
        server_bin = os.path.join(package_dir, server_name)
        try:
            with open(marker_file, 'r', encoding='utf-8') as f:
                if json.load(f).get('urls') == package['urls'] and os.path.isfile(server_bin):
                    return server_bin
        except (OSError, ValueError):
            pass
        offline_dir = os.path.join(tts_dir, 'llamacpp', 'packages', package_name)
        version = package.get('version', llamacpp_version)
        msg = legends['msg_llm_installing'].format(version=version, package=package_name)
        print(msg)
        shutil.rmtree(package_dir, ignore_errors=True)
        unpack_dir = os.path.join(package_dir, 'unpack')
        try:
            if package.get('source'):
                # before the download
                LLMEngine._find_compiler()
            for url in package['urls']:
                os.makedirs(unpack_dir)
                archive = os.path.join(package_dir, os.path.basename(url))
                offline_file = os.path.join(offline_dir, os.path.basename(url))
                if os.path.isfile(offline_file):
                    shutil.copyfile(offline_file, archive)
                else:
                    # urllib: no quarantine flag on macOS, so the unsigned binaries start without a Gatekeeper prompt
                    with urllib.request.urlopen(url, timeout=60) as r, open(archive, 'wb') as f:
                        total = int(r.headers.get('Content-Length') or 0)
                        done = 0
                        while chunk := r.read(1 << 20):
                            f.write(chunk)
                            done += len(chunk)
                            if progress_bar is not None and total:
                                progress_bar(done / total, desc=msg)
                if package.get('source'):
                    LLMEngine._build(package, archive, unpack_dir, server_bin, progress_bar, is_cancelled)
                    os.unlink(archive)
                    shutil.rmtree(unpack_dir)
                    continue
                if archive.endswith('.zip'):
                    with zipfile.ZipFile(archive) as z:
                        z.extractall(unpack_dir)
                else:
                    with tarfile.open(archive, 'r:gz') as t:
                        t.extractall(unpack_dir, **({'filter': 'data'} if hasattr(tarfile, 'data_filter') else {}))
                os.unlink(archive)
                # each archive has a top folder of its own on Linux and macOS: all of them flat in one folder, the server looks
                # for its libraries and the CUDA runtime beside itself
                names = os.listdir(unpack_dir)
                source = os.path.join(unpack_dir, names[0]) if len(names) == 1 and os.path.isdir(os.path.join(unpack_dir, names[0])) else unpack_dir
                for name in os.listdir(source):
                    os.replace(os.path.join(source, name), os.path.join(package_dir, name))
                shutil.rmtree(unpack_dir)
            if not os.path.isfile(server_bin):
                raise FileNotFoundError(server_name)
            if sys.platform != systems['WINDOWS']:
                os.chmod(server_bin, os.stat(server_bin).st_mode | 0o755)
            with open(marker_file, 'w', encoding='utf-8') as f:
                json.dump({'urls': package['urls'], 'version': version}, f, indent=2)
        except LLMCancelled:
            shutil.rmtree(package_dir, ignore_errors=True)
            raise
        except Exception as e:
            shutil.rmtree(package_dir, ignore_errors=True)
            error = legends['error_llm_install'].format(package=package_name, error=e)
            raise RuntimeError(error) from e
        return server_bin

    @staticmethod
    def _find_compiler()->None:
        # raises RuntimeError with what to install. macOS has a cc without the tools too: it opens a window that proposes them
        if shutil.which('cmake') is None:
            error = legends['error_llm_cmake']
            raise RuntimeError(error)
        if sys.platform == systems['MACOS'] and subprocess.run(['xcode-select', '-p'], stdin=subprocess.DEVNULL, capture_output=True).returncode != 0:
            error = legends['error_llm_compiler']
            raise RuntimeError(error)

    @staticmethod
    def _build(package:dict, archive:str, work_dir:str, server_bin:str, progress_bar:Optional[Callable], is_cancelled:Callable[[], bool])->None:
        # compiles llama-server from the source in the archive, for the CPU of this machine. Raises RuntimeError with what the
        # compiler says, LLMCancelled
        with open(archive, 'rb') as f:
            digest = hashlib.sha256()
            while chunk := f.read(1 << 20):
                digest.update(chunk)
        if digest.hexdigest() != package['sha256']:
            error = f'{os.path.basename(archive)}: sha256 {digest.hexdigest()}'
            raise RuntimeError(error)
        source = f"{package['source']}/"
        skipped = tuple(f'{source}{name}/' for name in llamacpp_build_skipped)
        with tarfile.open(archive, 'r:gz') as t:
            members = (member for member in t if member.name.startswith(source) and not member.name.startswith(skipped))
            t.extractall(work_dir, members=members, **({'filter': 'data'} if hasattr(tarfile, 'data_filter') else {}))
        build_dir = os.path.join(work_dir, 'build')
        # the compiler of the system: llvm@15 of Homebrew comes first in the PATH of e2v.sh, without the headers of macOS
        compiler = ['-DCMAKE_C_COMPILER=/usr/bin/cc', '-DCMAKE_CXX_COMPILER=/usr/bin/c++'] if sys.platform == systems['MACOS'] else []
        env = {k: v for k, v in os.environ.items() if k not in ('CC', 'CXX', 'CFLAGS', 'CXXFLAGS', 'CPPFLAGS', 'LDFLAGS', 'CPATH', 'LIBRARY_PATH', 'DESTDIR') and not k.startswith('CMAKE_')}
        # a compiler that is stopped leaves its temporary files: in the folder that goes away, not in the one of e2v
        env['TMPDIR'] = work_dir
        jobs = max(1, min(os.cpu_count() or 1, int(psutil.virtual_memory().total / 1024 ** 3 / llamacpp_build_job_gb)))
        msg = legends['msg_llm_compiling']
        print(msg)
        bar = tqdm(total=100, desc='llama.cpp', unit='%', file=sys.stdout, dynamic_ncols=True, leave=False)

        def on_line(line:str)->None:
            # [ 42%] Building CXX object...
            found = re.match(r'\[\s*(\d+)%\]', line)
            if found:
                share = int(found.group(1))
                bar.update(max(0, share - bar.n))
                if progress_bar is not None:
                    progress_bar(share / 100, desc=msg)

        try:
            LLMEngine._run(['cmake', '-S', os.path.join(work_dir, *package['source'].split('/')), '-B', build_dir, *llamacpp_build_options, *compiler], env, on_line, is_cancelled)
            LLMEngine._run(['cmake', '--build', build_dir, '--config', 'Release', '--target', 'llama-server', '--parallel', str(jobs)], env, on_line, is_cancelled)
        finally:
            bar.close()
        os.replace(os.path.join(build_dir, 'bin', os.path.basename(server_bin)), server_bin)

    @staticmethod
    def _run(cmd:list, env:dict, on_line:Callable[[str], None], is_cancelled:Callable[[], bool])->None:
        # a command of its own group: make and the compilers it starts end with it when the user cancels
        process = subprocess.Popen(cmd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', start_new_session=True)
        done = threading.Event()

        def stop()->None:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):
                pass

        def watch()->None:
            while not done.wait(0.5):
                if is_cancelled():
                    stop()
                    return

        threading.Thread(target=watch, daemon=True).start()
        tail = []
        try:
            for line in process.stdout:
                if line.strip():
                    tail = (tail + [line.strip()])[-200:]
                on_line(line)
            process.wait()
        except BaseException:
            stop()
            raise
        finally:
            done.set()
        if is_cancelled():
            raise LLMCancelled()
        if process.returncode != 0:
            # from the first error on, not the end of what the other files said meanwhile
            first = next((i for i, line in enumerate(tail) if re.search(r'\berror\b', line, re.IGNORECASE) and not line.startswith('[')), -6)
            error = f"{cmd[0]} ({process.returncode}): {' | '.join(tail[first:][:6])[:1200]}"
            raise RuntimeError(error)

    # ---------------------------------------------------------------------
    # requests
    # ---------------------------------------------------------------------
    def ask(self, system:str, prompt:str, schema:dict, on_progress:Optional[Callable[[float], None]]=None, image:Optional[str]=None, temperature:float=llm_temperature)->dict:
        # one question, its answer as a dict following schema. An answer that is no JSON is asked again, twice.
        # on_progress: how much of the prompt was read (0..1), llama-server only. image: the file of a picture to look at, with
        # has_eyes. temperature: 0 for its most likely answer, the same one each time
        picture = LLMEngine.data_url(image) if image is not None else None
        for attempt in range(3):
            text = self._request(system, prompt, schema, temperature + 0.2 * attempt, on_progress, picture)
            data = LLMEngine.parse_json(text)
            if data is not None:
                return data
            print(f'LLMEngine.ask(): not JSON, attempt {attempt + 1}: {text[:200]!r}')
        error = legends['error_llm_answer'].format(model=self.label)
        raise ValueError(error)

    @staticmethod
    def data_url(image:str)->str:
        # a picture as the messages have it, small enough for a CPU
        from PIL import Image
        with Image.open(image) as opened:
            picture = opened.convert('RGB')
        picture.thumbnail((llm_eyes_pixels, llm_eyes_pixels))
        data = io.BytesIO()
        picture.save(data, format='JPEG', quality=90)
        return f"data:image/jpeg;base64,{base64.b64encode(data.getvalue()).decode('ascii')}"

    @staticmethod
    def parse_json(text:str)->Optional[dict]:
        # an external server may ignore the schema: thinking or a code fence around the JSON object
        text = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
        start, end = text.find('{'), text.rfind('}')
        if start < 0 or end < start:
            return None
        try:
            data = json.loads(text[start:end + 1])
        except ValueError:
            return None
        return data if isinstance(data, dict) else None

    @staticmethod
    def unloop(text:str)->Optional[str]:
        # a small model may write the same item of its list again and again, up to the limit: the answer closed before the
        # second one, None when the last two items differ
        loop = re.search(r'(\{[^{}]*\})\s*,\s*\1[^{}]*\{?[^{}]*$', text)
        return f'{text[:loop.end(1)]}]}}' if loop else None

    @staticmethod
    def plain_schema(schema:Any)->Any:
        # without the size limits, the strict mode of some servers refuses them
        if isinstance(schema, dict):
            return {k: LLMEngine.plain_schema(v) for k, v in schema.items() if k not in ('maxLength', 'minItems', 'maxItems')}
        return schema

    def _request(self, system:str, prompt:str, schema:dict, temperature:float, on_progress:Optional[Callable[[float], None]], picture:Optional[str]=None)->str:
        if self.external is not None:
            schema = LLMEngine.plain_schema(schema)
            # the servers that ignore response_format read it here
            prompt = f'{prompt}\n\nAnswer with one JSON object of this JSON schema:\n{json.dumps(schema)}'
        content = [{'type': 'image_url', 'image_url': {'url': picture}}, {'type': 'text', 'text': prompt}] if picture is not None else prompt
        tries = 0
        while True:
            body = {
                'messages': [{'role': 'system', 'content': system}, {'role': 'user', 'content': content}],
                'temperature': temperature,
                'max_tokens': llm_max_tokens,
                'response_format': {'type': 'json_schema', 'json_schema': {'name': 'answer', 'strict': True, 'schema': schema}},
                'stream': True
            }
            if self.external is not None:
                body['model'] = self.external['model']
                if self.is_ollama:
                    # as llama-server's --reasoning off: a thinking model (qwen3.5...) spent llm_max_tokens before its answer.
                    # Not for the other servers: some refuse it, and a cloud model is chosen for its reasoning
                    body['reasoning_effort'] = 'none'
                for field in self.refused:
                    value = body.pop(field, None)
                    if field == 'max_tokens':
                        # the newer name of the same limit
                        body['max_completion_tokens'] = value
            else:
                body['return_progress'] = True
            status, text, retry_after = self._exchange(body, on_progress)
            if status == 200:
                return text
            if self.external is None:
                # llama-server died or refused: the worker knows why
                reply = self.worker.send({'op': 'status'})
                error = legends['error_worker_failed'].format(engine='llama.cpp', error=text if reply.get('ok') else reply.get('error'))
                raise RuntimeError(error)
            if status in (400, 422):
                # an option this server or model does not take: without it. Named in the message, else the reasoning one (an
                # older Ollama says "invalid reasoning value"), then the schema one
                field = next((f for f in ('max_tokens', 'temperature', 'response_format') if f in text and f not in self.refused), None)
                if field is None:
                    field = next((f for f in ('reasoning_effort', 'response_format') if f in body), None)
                if field is not None:
                    self.refused.add(field)
                    continue
            elif status in (0, 408, 409, 429) or status >= 500:
                # connection lost, too many requests, server busy
                tries += 1
                # some servers answer a picture they cannot see as if they were busy
                if tries <= (5 if picture is None else 1):
                    self._wait(min(60.0, retry_after if retry_after is not None else 2.0 ** tries))
                    continue
            error = legends['error_llm_server'].format(host=self._host(), error=f'HTTP {status} {text[:300]}' if status else text[:300])
            raise RuntimeError(error)

    def _wait(self, seconds:float)->None:
        end = time.monotonic() + seconds
        while time.monotonic() < end:
            if self.is_cancelled():
                raise LLMCancelled()
            time.sleep(0.25)

    def _exchange(self, body:dict, on_progress:Optional[Callable[[float], None]])->tuple:
        # one HTTP exchange as (status, text or error, Retry-After). Read in a thread of its own: this one looks at the
        # cancellation twice a second, whatever time the server takes. Closing the connection stops the server's work
        events = queue.Queue()
        response = []

        def read()->None:
            try:
                r = self.http.post(f'{self.base_url}/chat/completions', json=body, stream=True, timeout=(15, llm_timeout), auth=self._auth, allow_redirects=False)
                response.append(r)
                with r:
                    if r.status_code != 200:
                        try:
                            retry_after = float(r.headers.get('Retry-After', ''))
                        except ValueError:
                            retry_after = None
                        events.put(('end', r.status_code, r.text, retry_after))
                        return
                    if 'json' in r.headers.get('Content-Type', ''):
                        # a server that does not stream
                        choice = r.json()['choices'][0]
                        events.put(('text', choice['message'].get('content') or ''))
                        events.put(('finish', choice.get('finish_reason')))
                    else:
                        for raw in r.iter_lines():
                            if not raw.startswith(b'data:'):
                                continue
                            data = raw[5:].strip()
                            if data == b'[DONE]':
                                break
                            event = json.loads(data)
                            if event.get('error'):
                                events.put(('end', 500, json.dumps(event['error']), None))
                                return
                            if event.get('prompt_progress'):
                                events.put(('progress', event['prompt_progress']))
                            for choice in event.get('choices') or []:
                                content = (choice.get('delta') or {}).get('content')
                                if content:
                                    events.put(('text', content))
                                if choice.get('finish_reason'):
                                    events.put(('finish', choice['finish_reason']))
                events.put(('end', 200, '', None))
            except Exception as e:
                events.put(('end', 0, f'{type(e).__name__}: {e}', None))

        threading.Thread(target=read, daemon=True).start()
        text = []
        finish = None

        def close()->None:
            # not from here: close() waits for the thread reading the response
            for r in response:
                threading.Thread(target=r.close, daemon=True).start()

        while True:
            try:
                event = events.get(timeout=0.5)
            except queue.Empty:
                event = None
            if self.is_cancelled():
                # llama-server is stopped by unload() anyway
                close()
                raise LLMCancelled()
            if event is None:
                continue
            if event[0] == 'text':
                text.append(event[1])
                whole = LLMEngine.unloop(''.join(text)) if '}' in event[1] else None
                if whole is not None:
                    close()
                    return 200, whole, None
            elif event[0] == 'finish':
                finish = event[1]
            elif event[0] == 'progress':
                if on_progress is not None and event[1].get('total'):
                    on_progress(event[1].get('processed', 0) / event[1]['total'])
            else:
                _, status, detail, retry_after = event
                if status != 200:
                    return status, detail, retry_after
                if finish == 'length':
                    raise LLMTruncated()
                return 200, ''.join(text), None
