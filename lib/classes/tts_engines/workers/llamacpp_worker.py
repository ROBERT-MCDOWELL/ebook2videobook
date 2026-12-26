# Runs on e2v's own python but imports nothing from e2v, worker_helpers.py beside it aside (stdlib only).
# Driven by SubprocessPipe(keep_alive=True) in lib/classes/llm_engine.py.
# Starts llama.cpp's native llama-server on a free 127.0.0.1 port and stops it on EOF, which frees its memory. The requests
# do not go through here: LLMEngine speaks HTTP to the server itself, as it does with an external one. This process only
# guards the server: on Linux the kernel kills a child when the thread that started it ends, and e2v's threads come and go.
#
# protocol (one JSON object per line):
#   stdout <- {"ready": true, "port": n, "backend": "..."} once /health answers: the model is loaded
#             {"ready": false, "error": "..."} then exit 1 if it could not start
#   stdin  -> {"op": "status"}: why a request lost its connection
#   stdout <- {"ok": true} running, {"ok": false, "error": "...", "oom": bool} when the server died
#   EOF on stdin -> the server is stopped, exit 0
#
# the API key comes in the environment (LLAMA_API_KEY, llama-server's own variable): on the command line every user of the
# machine could read it
import os, sys, json, time, signal, socket, argparse, threading, subprocess, urllib.request
from worker_helpers import exit_on_sigint, stdout_to_stderr

# how --list-devices names the devices of each backend, lowercase
device_prefixes = {'cuda': ('cuda',), 'vulkan': ('vulkan',), 'metal': ('mtl', 'metal')}
oom_marks = ('out of memory', 'outofmemory', 'outofdevicememory', 'out_of_device_memory', 'insufficient memory', 'failed to allocate', 'unable to allocate')

def exit_label(code:int|None)->str:
    # a POSIX signal by name (-9 SIGKILL: the kernel's OOM killer), a Windows NTSTATUS in hex
    if code is not None and code < 0:
        try:
            return f'{code} {signal.Signals(-code).name}'
        except ValueError:
            pass
    return f'{code:#010x}' if code is not None and code >= 0xC0000000 else str(code)

def kill_with_parent()->tuple[dict, object, object]:
    # Popen options that end the server with this worker however it dies, no orphan holding the memory: Linux by the
    # parent-death signal, Windows by a Job Object closed with the worker (job, kernel32: the server is put in it once
    # started). macOS has neither: main() stops a server left behind at the next start (pid file)
    popen_kw = {}
    job = kernel32 = None
    if sys.platform.startswith('linux'):
        def pdeathsig()->None:
            import ctypes
            ctypes.CDLL('libc.so.6', use_errno=True).prctl(1, signal.SIGKILL)   # PR_SET_PDEATHSIG
        popen_kw['preexec_fn'] = pdeathsig
    elif sys.platform == 'win32':
        popen_kw['creationflags'] = 0x08000000   # CREATE_NO_WINDOW
        try:
            import ctypes
            from ctypes import wintypes
            kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
            kernel32.CreateJobObjectW.restype = wintypes.HANDLE
            kernel32.CreateJobObjectW.argtypes = [ctypes.c_void_p, wintypes.LPCWSTR]
            kernel32.SetInformationJobObject.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
            kernel32.AssignProcessToJobObject.argtypes = [wintypes.HANDLE, wintypes.HANDLE]
            class BASIC(ctypes.Structure):
                _fields_ = [('PerProcessUserTimeLimit', ctypes.c_int64), ('PerJobUserTimeLimit', ctypes.c_int64), ('LimitFlags', wintypes.DWORD), ('MinimumWorkingSetSize', ctypes.c_size_t), ('MaximumWorkingSetSize', ctypes.c_size_t), ('ActiveProcessLimit', wintypes.DWORD), ('Affinity', ctypes.c_size_t), ('PriorityClass', wintypes.DWORD), ('SchedulingClass', wintypes.DWORD)]
            class IO(ctypes.Structure):
                _fields_ = [(name, ctypes.c_uint64) for name in ('ReadOperationCount', 'WriteOperationCount', 'OtherOperationCount', 'ReadTransferCount', 'WriteTransferCount', 'OtherTransferCount')]
            class EXTENDED(ctypes.Structure):
                _fields_ = [('BasicLimitInformation', BASIC), ('IoInfo', IO), ('ProcessMemoryLimit', ctypes.c_size_t), ('JobMemoryLimit', ctypes.c_size_t), ('PeakProcessMemoryUsed', ctypes.c_size_t), ('PeakJobMemoryUsed', ctypes.c_size_t)]
            info = EXTENDED()
            info.BasicLimitInformation.LimitFlags = 0x2000   # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
            job = kernel32.CreateJobObjectW(None, None)
            if job:
                kernel32.SetInformationJobObject(job, 9, ctypes.byref(info), ctypes.sizeof(info))   # JobObjectExtendedLimitInformation
        except Exception as e:
            job = None
            sys.stderr.write(f'llamacpp worker: no job object guard ({e})\n')
    return popen_kw, job, kernel32

def backend_error(server_bin:str, server_dir:str, backend:str)->str|None:
    # a GPU backend that finds no device or cannot load (driver too old, no driver) is no error for llama-server: it runs on
    # the CPU without a word. The devices it sees are asked first, so e2v can try its next package
    if backend not in device_prefixes:
        return None
    try:
        run = subprocess.run([server_bin, '--list-devices'], cwd=server_dir, stdin=subprocess.DEVNULL, capture_output=True, text=True, errors='replace', timeout=120)
    except Exception as e:
        return f'llama-server --list-devices: {type(e).__name__}: {e}'
    lines = [line.strip() for line in (run.stdout + '\n' + run.stderr).splitlines() if line.strip()]
    if run.returncode != 0:
        return f"llama-server exited ({exit_label(run.returncode)}): {' | '.join(lines[-3:])}"
    if not any(line.lower().startswith(device_prefixes[backend]) for line in lines):
        return f"no {backend} device found by llama-server: {' | '.join(lines[-3:])}"
    return None

def main()->int:
    exit_on_sigint()
    proto = stdout_to_stderr()
    parser = argparse.ArgumentParser()
    parser.add_argument('--server', required=True)
    parser.add_argument('--model', required=True)
    parser.add_argument('--backend', choices=['cpu', 'cuda', 'vulkan', 'metal'], default='cpu')
    parser.add_argument('--context', type=int, default=16384)
    parser.add_argument('--eyes', default='', help='the mmproj file of the model, to look at pictures')
    args = parser.parse_args()
    server_bin = os.path.abspath(args.server)
    server_dir = os.path.dirname(server_bin)
    pid_file = os.path.join(server_dir, '.e2v_server.pid')
    error = backend_error(server_bin, server_dir, args.backend)
    if error is not None:
        proto.write(json.dumps({'ready': False, 'error': error}) + '\n')
        return 1
    popen_kw, job, kernel32 = kill_with_parent()
    if sys.platform == 'darwin' and os.path.exists(pid_file):
        try:
            with open(pid_file, 'r') as f:
                old_pid = int(f.read().strip())
            if subprocess.run(['ps', '-p', str(old_pid), '-o', 'comm='], capture_output=True, text=True, errors='replace').stdout.strip().endswith('llama-server'):
                os.kill(old_pid, signal.SIGKILL)
        except Exception:
            pass
    state = {'tail': [], 'oom': False}

    def drain(stream:object)->None:
        # on to e2v's log, read to the end or a full pipe blocks the server
        for raw in iter(stream.readline, b''):
            line = raw.decode('utf-8', errors='replace').rstrip()
            sys.stderr.write(line + '\n')
            if line:
                state['tail'] = (state['tail'] + [line])[-6:]
            if any(mark in line.lower() for mark in oom_marks):
                state['oom'] = True

    # never through a proxy: HTTP_PROXY would catch 127.0.0.1
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    server = None

    def stop_server()->None:
        if server is not None and server.poll() is None:
            server.terminate()
            try:
                server.wait(timeout=5)
            except subprocess.TimeoutExpired:
                server.kill()
                server.wait(timeout=5)
        if sys.platform == 'darwin' and os.path.exists(pid_file):
            try:
                os.unlink(pid_file)
            except OSError:
                pass

    # SubprocessPipe ends with terminate() only if EOF did not work: still stop the server on the way out
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(0))
    try:
        for attempt in range(3):
            # a free port, one taken in between fails the bind: then another
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
                probe.bind(('127.0.0.1', 0))
                port = probe.getsockname()[1]
            state.update(tail=[], oom=False)
            # -np 1: one request at a time, the whole context for it. --cache-ram 0: no copy of past prompts, up to 8 GB of
            # RAM by default. --reasoning off: the answers are JSON, no thinking aloud before them. The GPU layers are left to
            # llama-server, which fits them to the free memory
            cmd = [server_bin, '--model', os.path.abspath(args.model), '--host', '127.0.0.1', '--port', str(port), '--ctx-size', str(args.context), '--parallel', '1', '--cache-ram', '0', '--reasoning', 'off', '--no-ui', '--no-slots', '--offline', '--log-verbosity', '2']
            if args.backend == 'cpu':
                cmd += ['--device', 'none']
            if args.eyes:
                cmd += ['--mmproj', os.path.abspath(args.eyes)] + (['--no-mmproj-offload'] if args.backend == 'cpu' else [])
            try:
                server = subprocess.Popen(cmd, cwd=server_dir, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, **popen_kw)
            except Exception as e:
                proto.write(json.dumps({'ready': False, 'error': f'cannot start llama-server: {type(e).__name__}: {e}'}) + '\n')
                return 1
            if job:
                from ctypes import wintypes
                kernel32.AssignProcessToJobObject(job, wintypes.HANDLE(int(server._handle)))
            elif sys.platform == 'darwin':
                try:
                    with open(pid_file, 'w') as f:
                        f.write(str(server.pid))
                except OSError:
                    pass
            reader = threading.Thread(target=drain, args=(server.stdout,), daemon=True)
            reader.start()
            while server.poll() is None:
                try:
                    # 503 (an exception here) while the model loads
                    with opener.open(f'http://127.0.0.1:{port}/health', timeout=2) as r:
                        if r.status == 200:
                            break
                except Exception:
                    pass
                time.sleep(0.25)
            if server.poll() is None:
                break
            reader.join(timeout=2)
            if not any("couldn't bind" in line or 'address already in use' in line.lower() for line in state['tail']):
                break
        if server.poll() is not None:
            proto.write(json.dumps({'ready': False, 'error': f"llama-server exited ({exit_label(server.poll())}): {' | '.join(state['tail'])}"}) + '\n')
            return 1
        state['tail'] = []
        proto.write(json.dumps({'ready': True, 'port': port, 'backend': args.backend}) + '\n')
        for line in sys.stdin:
            if not line.strip():
                continue
            if server.poll() is None:
                # a connection lost while it dies: its exit code comes a moment later
                try:
                    server.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    pass
            if server.poll() is None:
                proto.write(json.dumps({'ok': True}) + '\n')
            else:
                reader.join(timeout=2)
                proto.write(json.dumps({'ok': False, 'error': f"llama-server exited ({exit_label(server.poll())}): {' | '.join(state['tail'])}", 'oom': state['oom'] or server.poll() == -9}) + '\n')
        return 0
    finally:
        stop_server()

if __name__ == '__main__':
    sys.exit(main())
