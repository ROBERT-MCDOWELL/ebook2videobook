# An answer of the LLM going round in circles (lib/classes/llm_engine.py), with a made-up server
import os, json, time, threading, http.server
from check import finish, ok, without_tts

without_tts()

from lib.classes.llm_engine import LLMEngine as L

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
finish()
