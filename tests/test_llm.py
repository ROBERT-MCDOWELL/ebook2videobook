# An answer of the LLM going round in circles (lib/classes/llm_engine.py), with a made-up server, and the server compiled where
# llama.cpp has no package, with a made-up source
import os, io, json, time, base64, shutil, hashlib, tarfile, platform, threading, subprocess, http.server

from typing import Any
from check import finish, ok, without_tts, work_dir

without_tts()

from PIL import Image
from lib.classes import llm_engine
from lib.classes.llm_engine import LLMCancelled, LLMEngine as L
from lib.conf_llm import llamacpp_packages, llm_models

a = '{"first": 1, "names": ["A"]}'
b = '{"first": 2, "names": ["A"]}'
ok('loop closed', json.loads(L.unloop('{"goes_on": false, "scenes": [' + a + ', ' + b + ', ' + b)) == {"goes_on": False, "scenes": [json.loads(a), json.loads(b)]})
ok('different kept', L.unloop('{"scenes": [' + a + ', ' + b) is None)
ok('one kept', L.unloop('{"scenes": [' + a) is None)
ok('not in a row', L.unloop('{"s": [' + a + ',' + b + ',' + a) is None)
ok('a part with the next brace', json.loads(L.unloop('{"s": [' + a + ', ' + a + ', {')) == {"s": [json.loads(a)]})
ok('finished answer', L.unloop('{"s": [' + a + ',' + a + ']}') is None)
t = time.time()
big = '{"s": [' + ', '.join('{"first": %d, "action": "%s"}' % (i, 'x' * 200) for i in range(400))
L.unloop(big)
ok('fast', time.time() - t < 0.5, f'{time.time() - t:.4f}s for {len(big)} characters')
sent = [0]
gone = [False]

class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *x)->None:
        pass

    def do_GET(self)->None:
        self.send_response(200)
        self.send_header('Content-Type', 'application/json')
        self.end_headers()
        self.wfile.write(b'{"data":[{"id":"loopy"}]}')

    def do_POST(self)->None:
        self.rfile.read(int(self.headers['Content-Length']))
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.end_headers()
        try:
            for i in range(200):
                c = '{"goes_on": false, "scenes": [' if i == 0 else a + ', '
                self.wfile.write(('data: ' + json.dumps({"choices": [{"delta": {"content": c}}]}) + '\n\n').encode())
                self.wfile.flush()
                sent[0] += 1
                time.sleep(0.05)
        except OSError:
            gone[0] = True

srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
threading.Thread(target=srv.serve_forever, daemon=True).start()
os.environ['E2V_LLM_URL'] = f'http://127.0.0.1:{srv.server_address[1]}/v1'
llm = L('cpu', 'auto', 'native')
llm.start()
t = time.time()
r = llm.ask('s', 'p', {"type": 'object'})
time.sleep(1.2)
n = sent[0]
ok('answer cut at the loop', r == {"goes_on": False, "scenes": [json.loads(a)]}, r)
ok('the server is told to stop', gone[0] and n < 40, f'{n} parts sent of 200')
llm.unload()

# which package, on a made-up machine
real = (llm_engine.sys, platform.machine, platform.mac_ver)

class System:
    # sys of an Intel Mac, for this module only
    platform = 'darwin'

    def __getattr__(self, name:str)->Any:
        return getattr(real[0], name)

llm_engine.sys = System()
platform.mac_ver = lambda: ('15.8.4', ('', '', ''), '')
platform.machine = lambda: 'x86_64'
found = [L.packages(device) for device in ('cpu', 'mps', 'vulkan')]
ok('an Intel Mac compiles it, on every device', found == [['macos-x64-source']] * 3, found)
platform.machine = lambda: 'arm64'
ok('Apple Silicon does not', L.packages('mps') == ['macos-arm64', 'macos-arm64-cpu'] and L.packages('cpu') == ['macos-arm64-cpu'], L.packages('mps'))
llm_engine.sys, platform.machine, platform.mac_ver = real

# compiling: a source with nothing of llama.cpp but its layout
def archive(code:str)->dict:
    data = io.BytesIO()
    files = {
        "p-1/vendor/llama.cpp/CMakeLists.txt": 'cmake_minimum_required(VERSION 3.14)\nproject(p CXX)\nset(CMAKE_RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/bin)\nadd_executable(llama-server a.cpp)\nadd_executable(other nothere.cpp)\nset_target_properties(other PROPERTIES EXCLUDE_FROM_ALL ON)\n',
        "p-1/vendor/llama.cpp/a.cpp": code, "p-1/vendor/llama.cpp/nothere.cpp": '#error not this one\n', "p-1/vendor/llama.cpp/docs/big.md": 'x', "p-1/setup.py": 'x'
    }
    with tarfile.open(fileobj=data, mode='w:gz') as t:
        for name, text in files.items():
            member = tarfile.TarInfo(name)
            member.size = len(text)
            t.addfile(member, io.BytesIO(text.encode()))
    folder = f'{work_dir}/tts/llamacpp/packages/made-up'
    os.makedirs(folder, exist_ok=True)
    with open(f'{folder}/p-1.tar.gz', 'wb') as f:
        f.write(data.getvalue())
    return {"urls": ['https://none.invalid/p-1.tar.gz'], "sha256": hashlib.sha256(data.getvalue()).hexdigest(), "source": 'p-1/vendor/llama.cpp', "version": '1', "gpu": False, "backend": 'cpu'}

def install(**options)->str:
    try:
        return L.install('made-up', **options)
    except RuntimeError as e:
        return f'error: {e}'

if shutil.which('cmake') and shutil.which('c++'):
    llm_engine.tts_dir = f'{work_dir}/tts'
    folder = os.path.join(os.path.dirname(os.path.abspath(llm_engine.__file__)), 'tts_engines', 'venvs', 'llamacpp', 'made-up')
    try:
        llamacpp_packages['made-up'] = archive('#include <iostream>\nint main() { std::cout << "it runs"; }\n')
        shares = []
        server = install(progress_bar=lambda share, desc: shares.append(share))
        ok('compiled, it runs', not server.startswith('error') and subprocess.run([server], capture_output=True, text=True).stdout == 'it runs', server)
        ok('nothing left but the server', sorted(os.listdir(folder)) == ['.e2v_installed.json', 'llama-server'], os.listdir(folder))
        ok('its progress', shares and shares[-1] == 1.0 and shares == sorted(shares), shares)
        before = os.stat(server).st_mtime_ns
        ok('once', install() == server and os.stat(server).st_mtime_ns == before)
        shutil.rmtree(folder)
        llamacpp_packages['made-up']['sha256'] = '0' * 64
        error = install()
        ok('another archive is refused', 'sha256' in error and not os.path.exists(folder), error)
        llamacpp_packages['made-up'] = archive('int main() { return nothing; }\n')
        error = install()
        ok('what the compiler says', 'nothing' in error and 'error' in error[8:] and not os.path.exists(folder), error)
        # a compiler that would take a minute
        llamacpp_packages['made-up'] = archive('constexpr long f(long n) { return n < 2 ? 1 : f(n - 1) + f(n - 2); }\nint main() { return f(34) > 0 ? 0 : 1; }\n')
        temporary = set(os.listdir(os.environ['TMPDIR']))
        t = time.time()
        try:
            L.install('made-up', is_cancelled=lambda: time.time() - t > 0.3)
            ok('cancelled', False)
        except LLMCancelled:
            ok('cancelled, at once and nothing left', time.time() - t < 5 and not os.path.exists(folder), f'{time.time() - t:.1f}s')
        left = [name for name in set(os.listdir(os.environ['TMPDIR'])) - temporary if name.startswith('cc')]
        ok('no temporary file of the compiler either', not left, left)
        real_which = shutil.which
        llm_engine.shutil.which = lambda name, *args, **options: None if name == 'cmake' else real_which(name, *args, **options)
        ok('without cmake: how to have it', 'brew install cmake' in install())
        llm_engine.shutil.which = real_which
    finally:
        shutil.rmtree(folder, ignore_errors=True)
# a picture for a model with eyes
asked = []

class Seer(H):
    def do_POST(self)->None:
        body = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        asked.append(body)
        is_blind = body['model'] == 'blind'
        self.send_response(500 if is_blind else 200)
        self.send_header('Content-Type', 'application/json' if is_blind else 'text/event-stream')
        self.end_headers()
        self.wfile.write(b'{"error": "image input is not supported"}' if is_blind else b'data: {"choices": [{"delta": {"content": "{}"}, "finish_reason": "stop"}]}\n\ndata: [DONE]\n\n')

seer = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Seer)
threading.Thread(target=seer.serve_forever, daemon=True).start()
os.environ['E2V_LLM_URL'] = f'http://127.0.0.1:{seer.server_address[1]}/v1'
Image.new('RGB', (1600, 1200), (200, 10, 10)).save(f'{work_dir}/red.png')
llm = L('cpu', 'auto', 'native', has_eyes=True)
llm.start()
ok('with a picture', llm.ask('s', 'p', {"type": 'object'}, image=f'{work_dir}/red.png') == {})
content = asked[-1]['messages'][1]['content']
sent_picture = Image.open(io.BytesIO(base64.b64decode(content[0]['image_url']['url'].split('base64,')[1])))
ok('small, before the question', sent_picture.size == (640, 480) and content[1]['text'].startswith('p'), sent_picture.size, content[1])
llm.ask('s', 'p', {"type": 'object'})
ok('without one: a text', isinstance(asked[-1]['messages'][1]['content'], str))
llm.ask('s', 'p', {"type": 'object'}, temperature=0)
ok('its most likely answer', [body['temperature'] for body in asked[-2:]] == [0.2, 0], [body['temperature'] for body in asked])
llm.unload()
asked.clear()
os.environ['E2V_LLM_MODEL'] = 'blind'
llm = L('cpu', 'auto', 'native', has_eyes=True)
llm.start()
t = time.time()
try:
    llm.ask('s', 'p', {"type": 'object'}, image=f'{work_dir}/red.png')
    ok('no eyes', False)
except RuntimeError as e:
    ok('no eyes: told, soon', 'not supported' in str(e) and len(asked) == 2 and time.time() - t < 10, e, len(asked))
llm.unload()
seer.shutdown()
del os.environ['E2V_LLM_URL'], os.environ['E2V_LLM_MODEL']
for model, cfg in llm_models.items():
    ok(f'{model} has eyes', cfg['eyes'].startswith('mmproj') and 0 < cfg['eyes_gb'] < 2)
os.makedirs(f'{work_dir}/mine')
open(f'{work_dir}/mine/my.gguf', 'w').close()
llm = L('cpu', f'{work_dir}/mine/my.gguf', 'native', has_eyes=True)
try:
    llm._eyes_path()
    ok('a file of the user without its eyes', False)
except RuntimeError as e:
    ok('a file of the user without its eyes', 'my.gguf' in str(e) and 'mmproj' in str(e), e)
open(f'{work_dir}/mine/my-mmproj-F16.gguf', 'w').close()
ok('with them', llm._eyes_path() == f'{work_dir}/mine/my-mmproj-F16.gguf', llm._eyes_path())
finish()
