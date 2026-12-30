# tools/sync_e2a.py on two made-up repositories: what comes from ebook2audiobook gets our name, what we changed stays, and a real
# conflict is left to a person
import os, shutil, subprocess, sys

from check import finish, ok, root_dir, work_dir

e2a_dir = f'{work_dir}/e2a'
e2v_dir = f'{work_dir}/e2v'
# nothing of the git settings of this machine
env = {**os.environ, "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": '1'} | {f'GIT_{role}_{field}': value for role in ('AUTHOR', 'COMMITTER') for field, value in (('NAME', 'test'), ('EMAIL', 'test@localhost'))}

def git(folder:str, *args:str)->str:
    return subprocess.run(['git', *args], cwd=folder, env=env, check=True, capture_output=True, text=True, encoding='utf-8').stdout

def write(folder:str, files:dict, message:str)->None:
    for name, text in files.items():
        os.makedirs(os.path.dirname(f'{folder}/{name}') or folder, exist_ok=True)
        with open(f'{folder}/{name}', 'w', encoding='utf-8') as f:
            f.write(text)
    git(folder, 'add', '--all')
    git(folder, 'commit', '--quiet', '-m', message)

def read(name:str)->str:
    with open(f'{e2v_dir}/{name}', 'r', encoding='utf-8') as f:
        return f.read()

def sync(*args:str)->tuple:
    done = subprocess.run([sys.executable, 'tools/sync_e2a.py', '--url', e2a_dir, '--branch', 'main', *args], cwd=e2v_dir, env=env, capture_output=True, text=True, encoding='utf-8')
    return done.returncode, done.stdout + done.stderr

lines = [f'line {i}' for i in range(20)]
code = lambda *changes: '\n'.join([*lines[:5], changes[0], *lines[5:15], changes[1], *lines[15:]]) + '\n'
os.makedirs(e2a_dir)
git(e2a_dir, 'init', '--quiet', '--initial-branch', 'main')
write(e2a_dir, {
    "README.md": '# ebook2audiobook\nStart e2a with ./ebook2audiobook.command\n',
    "ebook2audiobook.command": '#!/bin/bash\necho ebook2audiobook\n',
    "lib/core.py": code("name = 'ebook2audiobook'", 'end = 1'),
    "lib/old.py": '# ebook2audiobook, no longer used\n',
    "build/ours.txt": 'ebook2audiobook 1\n',
    "build/same.txt": 'version 1\n'
}, 'start')
git(work_dir, 'clone', '--quiet', e2a_dir, e2v_dir)
os.makedirs(f'{e2v_dir}/tools')
shutil.copy(f'{root_dir}/tools/sync_e2a.py', f'{e2v_dir}/tools/sync_e2a.py')
git(e2v_dir, 'mv', 'ebook2audiobook.command', 'ebook2videobook.command')
write(e2v_dir, {
    "README.md": '# ebook2videobook\nStart e2v with ./ebook2videobook.command\n',
    "ebook2videobook.command": '#!/bin/bash\necho ebook2videobook\n',
    "lib/core.py": code("name = 'ebook2videobook'", 'end = 1\nmovie = True'),
    "lib/old.py": '# ebook2videobook, no longer used\n',
    "build/ours.txt": 'ebook2videobook 1\n'
}, 'our name, and a movie')
status, output = sync()
ok('nothing new', status == 0 and 'Nothing new' in output, output)
git(e2a_dir, 'rm', '--quiet', 'lib/old.py')
write(e2a_dir, {
    "README.md": '# ebook2audiobook\nStart e2a with ./ebook2audiobook.command\nSee https://github.com/DrewThomasson/ebook2audiobook and its https://github.com/DrewThomasson/ebook2audiobook/wiki\n',
    "ebook2audiobook.command": '#!/bin/bash\necho ebook2audiobook\necho "e2a starts"\n',
    "lib/core.py": code("name = 'ebook2audiobook' # fixed in e2a", 'end = 1'),
    "lib/new.py": "folder = 'ebook2audiobook'\n",
    # a folder with files in git that e2a ignores from now on, one in conflict and one not: git add refuses both without --force
    ".gitignore": 'build/\n',
    "build/ours.txt": 'ebook2audiobook 2\n',
    "build/same.txt": 'version 2 of ebook2audiobook\n'
}, 'a fix [skip ci]')
before = git(e2v_dir, 'rev-parse', 'HEAD')
status, output = sync('--dry_run')
ok('told only', status == 0 and '- a fix' in output and git(e2v_dir, 'rev-parse', 'HEAD') == before, output)
status, output = sync()
ok('merged and committed', status == 0 and not git(e2v_dir, 'status', '--porcelain') and len(git(e2v_dir, 'log', '-1', '--format=%P').split()) == 2, output)
message = git(e2v_dir, 'log', '-1', '--format=%B')
ok('the tests are not skipped', '- a fix (' in message and 'skip ci' not in message, message)
ok('the fix, our name and our code', read('lib/core.py') == code("name = 'ebook2videobook' # fixed in e2a", 'end = 1\nmovie = True'), read('lib/core.py'))
ok('the starter under our name', read('ebook2videobook.command').endswith('echo ebook2videobook\necho "e2v starts"\n') and not os.path.exists(f'{e2v_dir}/ebook2audiobook.command'), read('ebook2videobook.command'))
ok('a link to our repository, the wiki is the one of e2a', 'ROBERT-MCDOWELL/ebook2videobook and' in read('README.md') and 'DrewThomasson/ebook2audiobook/wiki' in read('README.md'), read('README.md'))
ok('a new file with our name', read('lib/new.py') == "folder = 'ebook2videobook'\n", read('lib/new.py'))
ok('files in an ignored folder', read('build/ours.txt') == 'ebook2videobook 2\n' and read('build/same.txt') == 'version 2 of ebook2videobook\n', read('build/ours.txt'), read('build/same.txt'))
ok('what e2a removed is gone', not os.path.exists(f'{e2v_dir}/lib/old.py'))
status, output = sync()
ok('once only', status == 0 and 'Nothing new' in output, output)
write(e2a_dir, {"lib/core.py": code("name = 'ebook2audiobook' # fixed in e2a", 'end = 2')}, 'another end')
write(e2v_dir, {"lib/core.py": code("name = 'ebook2videobook' # fixed in e2a", 'end = 3\nmovie = True')}, 'our end')
status, output = sync()
ok('a real conflict is left', status == 1 and 'lib/core.py: 1' in output and '<<<<<<<' in read('lib/core.py') and 'end = 3' in read('lib/core.py') and 'end = 2' in read('lib/core.py'), output)
status, output = sync()
ok('and nothing starts over it', status == 1 and 'A merge is not finished' in output, output)
finish()
