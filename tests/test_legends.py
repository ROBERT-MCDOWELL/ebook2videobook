# The texts of the interface in every language, and tools/legends_i18n/update_legends.py on made-up legends: what is new or
# changed in English is translated, the other translations stay, and what the quota leaves undone comes with the next run.
# A key without translation is no failure: it shows in English until the workflow Legends-i18n.yml translates it
import contextlib, io, os, sys

from pathlib import Path
from check import finish, ok, root_dir, work_dir

sys.path.insert(0, f'{root_dir}/tools/legends_i18n')

import update_legends as sync

eng = sync.load_assign(sync.ENG_FILE, 'legends')
baseline = sync.load_assign(sync.BASELINE, 'legends')
languages = [iso3 for iso3 in sync.load_assign(sync.INIT_FILE, 'legends_iso1').values() if iso3 != 'eng']
ok('a file for each language', sorted(path.stem for path in sync.LANG_DIR.glob('legends_*.py')) == sorted(f'legends_{iso3}' for iso3 in ['eng', *languages]))
for iso3 in languages:
    # load_assign refuses a key written twice
    legends = sync.load_assign(sync.LANG_DIR / f'legends_{iso3}.py', 'legends')
    # a text changed in English is translated again by the workflow: only the others are compared
    same = {key: text for key, text in legends.items() if key in eng and baseline.get(key) == eng[key]}
    wrong = [f'{key}: {sync.broken_reason(eng[key], text)}' for key, text in same.items() if sync.broken_reason(eng[key], text)]
    wrong += [f'{key}: other placeholders' for key, text in same.items() if sync.format_fields(text) != sync.format_fields(eng[key])]
    ok(f'{iso3}: options, names and placeholders are the ones of English', same and not wrong, wrong)

# made-up legends, and a translator that puts the language before the text
folder = Path(work_dir)
sync.LANG_DIR, sync.ENG_FILE, sync.INIT_FILE, sync.BASELINE = folder, folder / 'legends_eng.py', folder / '__init__.py', folder / 'baseline.py'
sync.THROTTLE = 0
asked = []
quota = 100

def mymemory(text:str, code:str)->str:
    if len(asked) >= quota:
        raise sync.QuotaExceeded('MyMemory daily quota reached')
    asked.append((text, code))
    return f'{code} {text}'

sync.mymemory = mymemory

def run(*args:str)->tuple:
    # exit code, output, texts the translator got
    asked.clear()
    sys.argv = ['update_legends.py', *args]
    output = io.StringIO()
    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
        code = sync.main()
    return code, output.getvalue(), list(asked)

def read(iso3:str)->dict:
    return sync.load_assign(folder / f'legends_{iso3}.py', 'legends')

start = {"title": 'A title', "files": '{count} files for --share', "gone": 'Old'}
sync.INIT_FILE.write_text("legends_iso1 = {'en': 'eng', 'fr': 'fra', 'de': 'deu'}\n", encoding='utf-8')
sync.write_legends(sync.ENG_FILE, start)
sync.write_legends(sync.BASELINE, start)
sync.write_legends(folder / 'legends_fra.py', {"title": 'Un titre', "files": '{count} fichiers pour --share', "gone": 'Vieux'})
sync.write_legends(folder / 'legends_deu.py', {"title": 'Ein Titel', "files": '{count} Dateien für --share', "gone": 'Alt'})
code, output, texts = run()
ok('nothing new: nothing is asked', code == 0 and not texts, output)

sync.write_legends(sync.ENG_FILE, {"new": 'A shot', "title": 'Another title', "files": start['files'], "sound": 'Sound of {name}'})
before = read('fra')
code, output, texts = run('--check')
ok('--check tells it and writes nothing', code == 1 and not texts and read('fra') == before, output)
quota = 4
code, output, texts = run()
ok('quota reached: what is done is kept', code == 1 and list(read('fra')) == ['new', 'title', 'files', 'sound'] and len(texts) == quota, output)
ok('a changed text never keeps its old translation', read('deu').get('title') != 'Ein Titel' and 'sound' not in read('deu'), read('deu'))
quota = 100
code, output, texts = run()
ok('the next run does only the rest', code == 0 and {language for _, language in texts} == {'de'} and len(texts) == 2, output, texts)
ok('new, changed, in the order of English', read('fra')['new'] == 'fr A shot' and read('fra')['title'] == 'fr Another title' and list(read('deu')) == list(read('eng')), read('fra'), read('deu'))
ok('a translation that was right stays', read('fra')['files'] == before['files'] and read('deu')['files'] == '{count} Dateien für --share')
ok('placeholders stay', '{name}' in read('fra')['sound'] and '{name}' in read('deu')['sound'], read('fra'))
code, output, texts = run()
ok('all in sync: nothing is asked', code == 0 and not texts and run('--check')[0] == 0, output)
finish()
