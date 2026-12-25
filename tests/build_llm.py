# The llama-server that is compiled where llama.cpp has no package (lib/classes/llm_engine.py), with a model of 1 MB: what a Mac with
# an Intel CPU does at its first storyboard. Takes minutes: not one of tests/run.py, Mac-Intel.yml runs it.
# python tests/build_llm.py [package], the ones of this machine by default
import os, sys, time

from check import finish, ok, without_tts, work_dir

without_tts()

from huggingface_hub import hf_hub_download
from lib.classes.llm_engine import LLMEngine

model = hf_hub_download('ggml-org/models-moved', 'tinyllamas/stories260K.gguf', revision='499bc8821c6b12b4e53c5bffcb21ec206f212d81', local_dir=work_dir)
if len(sys.argv) > 1:
    LLMEngine.packages = staticmethod(lambda device: sys.argv[1:2])
print('packages', LLMEngine.packages('cpu'))
start = time.monotonic()
llm = LLMEngine('cpu', model, 'native')
llm.start()
print(f'ready after {time.monotonic() - start:.0f}s')
try:
    schema = {"type": 'object', "properties": {"style": {"type": 'string', "enum": ['gothic', 'western']}}, "required": ['style'], "additionalProperties": False}
    answer = llm.ask('You answer in JSON.', 'Which style?', schema)
    ok('it answers in the asked JSON', answer.get('style') in ('gothic', 'western'), answer)
finally:
    llm.unload()
start = time.monotonic()
again = LLMEngine('cpu', model, 'native')
again.start()
again.unload()
ok('the second time it is there', time.monotonic() - start < 60, f'{time.monotonic() - start:.0f}s')
finish()
