# The 25 translations of README.md, and tools/readme_i18n/update_translations.py on a made-up README: what is new or changed
# is translated, the rest stays, and what the quota leaves undone is in English until the next runs translate it.
# A line in English is no failure, code that is not the one of English is one
import contextlib, io, json, re, sys

from pathlib import Path
from check import finish, ok, root_dir, work_dir

sys.path.insert(0, f'{root_dir}/tools/readme_i18n')

import update_translations as sync

baseline = sync.BASELINE.read_text(encoding='utf-8')
boxes = re.compile(r'^> *\[![A-Z]+\]', re.M)
ok('a file for each language', sorted(path.stem for path in sync.I18N_DIR.glob('*.md')) == sorted(f'README_{iso3}' for iso3 in sync.LANGS))
for iso3 in sync.LANGS:
    text = (sync.I18N_DIR / f'README_{iso3}.md').read_text(encoding='utf-8')
    problems = sync.verify(text, baseline)
    ok(f'{iso3}: same code and same parts as English', not problems and not sync.STRAY.search(text), problems)
    ok(f'{iso3}: same boxes', boxes.findall(text) == boxes.findall(baseline), boxes.findall(text))

# a made-up README, and a translator that puts the language before the text
folder = Path(work_dir)
readme = '''# Movies
> [!NOTE]
**Read this first.**

Drop an ebook here.
It keeps `{name}` and [the docs](docs.md).

1. Install it:
```bash
./install.sh --all
```

The end.
'''
sync.ROOT, sync.README, sync.BASELINE = folder, folder / 'README.md', folder / 'baseline.md'
sync.CACHE_FILE, sync.I18N_DIR = folder / 'cache.json', folder / 'readme'
sync.LANGS = {"fra": 'fr', "deu": 'de'}
sync.THROTTLE = 0
asked = []
quota = 100
broken = ''
is_down = False

def mymemory(text:str, lang:str)->str:
    if is_down:
        raise RuntimeError(f'MyMemory failed for lang={lang}')
    if len(asked) >= quota:
        raise sync.QuotaExceeded('MyMemory daily quota reached')
    asked.append((text, lang))
    # a translator that loses the code of this line
    return 'lost' if broken and broken in text else f'{lang} {text}'

service = sync.mymemory
sync.mymemory = mymemory

def run(text:str='')->tuple:
    # exit code, output, texts the translator got
    asked.clear()
    sync.REVIEW.clear()
    sync.SERVICE.update({"stop": '', "fails": 0, "failed": 0})
    if text:
        sync.README.write_text(text, encoding='utf-8')
    output = io.StringIO()
    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(output):
        code = sync.main()
    return code, output.getvalue(), list(asked)

def read(iso3:str)->str:
    return (sync.I18N_DIR / f'README_{iso3}.md').read_text(encoding='utf-8')

def waiting()->list:
    return [key for key, value in json.loads(sync.CACHE_FILE.read_text(encoding='utf-8')).items() if value is None]

sync.BASELINE.write_text(readme, encoding='utf-8')
code, output, texts = run(readme)
ok('no file yet: the whole README is translated', code == 0 and len(texts) == 12 and 'fr Drop an ebook here.' in read('fra') and 'de The end.' in read('deu'), output)
ok('code, names, links and boxes stay', '\n> [!NOTE]\nfr **Read' in read('fra') and './install.sh --all' in read('fra') and '`{name}`' in read('fra') and '[the docs](docs.md)' in read('fra') and not sync.STRAY.search(read('fra')), read('fra'))
code, output, texts = run()
ok('nothing new: nothing is asked', code == 0 and not texts and not waiting(), output)

# a translation corrected by hand, then a new section and a changed line, more than the quota of a day
(sync.I18N_DIR / 'README_fra.md').write_text(read('fra').replace('fr The end.', 'Fin.'), encoding='utf-8')
section = ''.join(f'Sentence {number} of the new section.\n' for number in 'ABCDEF')
longer = readme.replace('The end.', f'{section}\nThe end.').replace('Drop an ebook', 'Drop a file')
quota = 4
code, output, texts = run(longer)
ok('quota reached: no failure, what is done is kept', code == 0 and len(texts) == quota and 'fr Drop a file here.' in read('fra') and 'fr Sentence C' in read('fra') and 'wait in English' in output, output)
ok('the rest is there in English, in every language', '\nSentence F of the new section.' in read('fra') and '\nDrop a file here.' in read('deu') and '\nSentence A of' in read('deu'), read('deu'))
ok('it is known as waiting', len(waiting()) == 3 + 7, waiting())
ok('a correction by hand stays', 'Fin.' in read('fra') and 'The end.' not in read('fra'))
(sync.I18N_DIR / 'README_deu.md').write_text(read('deu').replace('\nSentence A of the new section.', '\nSatz A.'), encoding='utf-8')
days = 0
while waiting() and days < 9:
    days += 1
    code, output, texts = run()
    ok(f'day {days} goes on with what waits', code == 0 and 0 < len(texts) <= quota and all(text.startswith(('Sentence', 'Drop')) for text, _ in texts), texts)
ok('all of it is translated at the end', days == 3 and 'fr Sentence F' in read('fra') and 'de Sentence F' in read('deu') and 'de Drop a file' in read('deu'), days, read('deu'))
ok('a waiting line translated by hand stays', '\nSatz A.' in read('deu') and 'Sentence A' not in read('deu'))
quota = 100
ok('then nothing is asked', run()[2] == [])

# the translator loses the code of a line: English is kept, told once, never asked again
broken = 'with'
code, output, texts = run(longer.replace('The end.', 'Start it with `run.sh`.\n\nThe end.'))
ok('a line it cannot translate stays in English', code == 0 and '\nStart it with `run.sh`.' in read('fra') and 'translate them by hand' in output, output)
code, output, texts = run()
ok('it does not use the quota again', code == 0 and not texts and not waiting(), texts)
broken = ''

# the service does not answer: the run stops soon, says so, and nothing is lost
is_down = True
longest = sync.README.read_text(encoding='utf-8').replace('The end.', section.replace('new', 'last') + '\nThe end.')
code, output, texts = run(longest)
ok('no service: a failure, after a few lines', code == 2 and sync.SERVICE['failed'] == sync.MAX_FAILS and len(waiting()) == 12, code, sync.SERVICE, waiting())
is_down = False
code, output, texts = run()
ok('the next run does it', code == 0 and len(texts) == 12 and 'de Sentence F of the last section.' in read('deu') and not waiting(), output)

# what MyMemory answers when the quota is reached
class Answer(io.BytesIO):
    pass

def answers(status:object, text:str, finished:bool=False)->None:
    data = {"responseStatus": status, "responseData": {"translatedText": text}, "quotaFinished": finished}
    sync.urllib.request.urlopen = lambda url, timeout: Answer(json.dumps(data).encode('utf-8'))

def is_quota()->bool:
    try:
        service('A text', 'fr')
        return False
    except sync.QuotaExceeded:
        return True

answers(200, 'Un texte')
ok('an answer', service('A text', 'fr') == 'Un texte')
answers('429', 'MYMEMORY WARNING: YOU USED ALL AVAILABLE FREE TRANSLATIONS FOR TODAY')
ok('its warning is never taken for a translation', is_quota())
answers(200, 'Un texte', True)
ok('quotaFinished', is_quota())
finish()
