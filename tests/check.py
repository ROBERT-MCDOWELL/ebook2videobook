# Shared by the tests of the storyboard and of the movie. Import it first, before anything of lib: e2v works from its own folder.
# The tests need neither a GPU, a model nor a TTS engine: what they would answer is made up. python tests/run.py runs them all.
import atexit, importlib.util, os, shutil, sys, tempfile, types

from typing import Any, Callable

tests_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(tests_dir)
# what tells run.py that nothing was tested
exit_skipped = 77

os.chdir(root_dir)
sys.path.insert(0, root_dir)
# a folder for the files of this test, gone with it
work_dir = tempfile.mkdtemp(prefix='e2v_test_')
atexit.register(shutil.rmtree, work_dir, ignore_errors=True)
counts = {"ok": 0, "failed": 0}

def ok(name:str, cond:Any, *info)->None:
    # info: what was found instead, shown when it fails
    counts['ok' if cond else 'failed'] += 1
    print('ok  ', name) if cond else print('FAIL', name, *info)

def error_of(work:Callable[[], Any])->str:
    # the message of the ValueError work() raises, empty without one
    try:
        work()
        return ''
    except ValueError as e:
        return str(e)

def finish()->None:
    # the last line of a test
    print(f"{counts['ok']} ok, {counts['failed']} failed")
    sys.exit(1 if counts['failed'] else 0)

def without_tts()->None:
    # lib.classes.tts_engines loads every TTS engine, with torch and coqui-tts: nothing the storyboard needs
    package = types.ModuleType('lib.classes.tts_engines')
    package.__path__ = [os.path.join(root_dir, 'lib', 'classes', 'tts_engines')]
    sys.modules['lib.classes.tts_engines'] = package

def needs(*modules:str)->None:
    # stops the test, told as skipped, where these packages are not installed
    missing = [module for module in modules if importlib.util.find_spec(module) is None]
    if missing:
        print(f"skipped, not installed here: {', '.join(missing)}")
        sys.exit(exit_skipped)
