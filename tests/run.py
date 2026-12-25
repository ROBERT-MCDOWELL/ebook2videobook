# python tests/run.py [name...]: every test_<name>.py, or these ones, each in its own process. Exit code 1 when one fails.
# With python_env/bin/python all of them run. Elsewhere "pip install -r tests/requirements.txt" and ffmpeg are enough, but for
# the ones that need all of e2v: they are told as skipped.
import glob, os, subprocess, sys, time

from concurrent.futures import ThreadPoolExecutor

tests_dir = os.path.dirname(os.path.abspath(__file__))
# seconds, a test takes less than one minute
timeout = 600
exit_skipped = 77

def run(path:str)->tuple:
    # (path, exit code, output, seconds)
    start = time.monotonic()
    try:
        done = subprocess.run([sys.executable, path], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8', errors='replace', timeout=timeout, env={**os.environ, "PYTHONIOENCODING": 'utf-8'})
        return path, done.returncode, done.stdout, time.monotonic() - start
    except subprocess.TimeoutExpired as e:
        output = e.stdout or ''
        return path, 1, (output if isinstance(output, str) else output.decode('utf-8', 'replace')) + f'\nFAIL not done after {timeout}s', time.monotonic() - start

def main()->int:
    names = sys.argv[1:]
    paths = [os.path.join(tests_dir, f'test_{name}.py') for name in names] or sorted(glob.glob(os.path.join(tests_dir, 'test_*.py')))
    failed = skipped = 0
    with ThreadPoolExecutor(max_workers=max(1, min(4, os.cpu_count() or 1))) as pool:
        for path, code, output, seconds in pool.map(run, paths):
            lines = output.strip().split('\n')
            name = os.path.basename(path)[len('test_'):-len('.py')]
            print(f"{'SKIPPED' if code == exit_skipped else 'FAILED' if code else 'ok'}\t{name}: {lines[-1]} ({seconds:.0f}s)", flush=True)
            if code == exit_skipped:
                skipped += 1
            elif code:
                failed += 1
                # what failed, or how it stopped
                print('\n'.join(f'\t{line}' for line in [line for line in lines if line.startswith('FAIL')] or lines[-25:]), flush=True)
    print(f'{len(paths) - failed - skipped} passed, {failed} failed, {skipped} skipped')
    return 1 if failed else 0

if __name__ == '__main__':
    sys.exit(main())
