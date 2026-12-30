# The project file of the movie and its characters (lib/classes/story.py), without an LLM
import json, os, re

from typing import Any
from check import error_of, finish, ok, work_dir, without_tts

without_tts()

from lib.classes.story import Story
from lib.classes.dialogue import Dialogue
from lib.conf_llm import story_ages, story_voice_ages
from lib.conf_image import image_styles
from lib.conf_sound import music_styles
from lib.lang import legends_all

t = 'He said "Stop!" Then he left. ' * 1200
p = Story.passages([t, 'Short one. Second.', 'Third chapter.'])
ok('passage size', all(len(x.encode()) <= 12000 for x in p) and len(p) > 2)
ok('nothing lost', ''.join(''.join(p).split()) == ''.join((t + 'Short one. Second.' + 'Third chapter.').split()))
ok('cut after sentence', all(x.rstrip()[-1] in '.!"' for x in p))
j = '吾輩は猫である。名前はまだ無い。「何だ。」と言った。' * 700
p = Story.passages([j])
ok('japanese', all(len(x.encode()) <= 12000 for x in p) and ''.join(p) == j and all(x[-1] in '。」' for x in p))
n = 'x' * 30000 + ' ' + 'no punctuation here ' * 2000
p = Story.passages([n])
ok('no sentence end', all(len(x.encode()) <= 12000 for x in p) and ''.join(''.join(p).split()) == ''.join(n.split()))
n = '漢' * 30000
p = Story.passages([n])
ok('one long cjk run', all(len(x.encode()) <= 12000 for x in p) and ''.join(p) == n)
ok('sml removed', Story.text([{"text": 'Hello [pause] world [break]. [voice:/a/b.wav]Yes[/voice]'}]) == ['Hello world . Yes'])
ok('is_in declined', Story.is_in('Anna', 'Он увидел Анну') is False and Story.is_in('Анна Каренина', 'Он видел Анну Каренину'))
ok('is_in no', not Story.is_in('Gandalf', 'Frodo walked'))
ok('mentions', Story.mentions({"name": 'Anna Karenina', "aliases": ['Anna']}, 'Anna Karenina met Anna. Annabelle left.') == 2)
ok('mentions article', Story.mentions({"name": 'the Hatter', "aliases": []}, 'The Hatter sat. Then the Hatter ran.') == 2)
ok('mentions cjk', Story.mentions({"name": '太郎', "aliases": []}, '太郎は太郎だ') == 2)
f = f'{work_dir}/s.json'

def load(data:Any)->Any:
    open(f, 'w', encoding='utf-8').write(data if isinstance(data, str) else json.dumps(data))
    s = Story(f, f + '.c')
    try:
        s.load()
        return s.data['characters']
    except ValueError as e:
        return str(e)

refused = [
    '{bad',
    [],
    {"characters": [{"name": 'A'}, {}]},
    {"characters": [{"name": 'A', "gender": 'girl'}]},
    {"characters": [{"name": 'A'}, {"name": 'a.'}]},
    {"characters": [{"name": 'A', "narrator": True}, {"name": 'b', "narrator": True}]},
    {"characters": [{"name": 'A', "locked": 'yes'}]}
]
for data in refused:
    ok(f'refused: {data}', isinstance(load(data), str), load(data))
r = load({"characters": [{"name": 'Ann', "gender": 'Female', "aliases": 'Annie, Nan', "locked": True}], "extra": 1})
ok('hand written', isinstance(r, list) and r[0]['aliases'] == ['Annie', 'Nan'] and r[0]['locked'])

# a character deleted: the scenes and the voices go on without it
load({
    "characters": [{"id": 'a', "name": 'Alice', "narrator": True}, {"id": 'b', "name": 'Bob'}, {"id": 'c', "name": 'Cat'}],
    "voices": [{"name": 'Bob', "file": 'b.wav'}, {"name": 'Cat', "file": 'c.wav'}],
    "scenes": [{"characters": ['Alice', 'Bob'], "shots": [{"sentences": ['No, said Bob.'], "speaker": 'Bob', "spoken": 'No', "characters": ['Bob', 'Cat']}]}]
})
s = Story(f, f + '.c')
s.load()
left = [s.remove('nobody'), s.remove('b')]
scene = s.data['scenes'][0]
ok('deleted, the next one is shown', left == ['nobody', 'c'] and [c['name'] for c in s.data['characters']] == ['Alice', 'Cat'], left)
ok('its scenes, words and voice', scene['characters'] == ['Alice'] and scene['shots'][0]['characters'] == ['Cat'] and (scene['shots'][0]['speaker'], scene['shots'][0]['spoken']) == ('?', 'No') and [v['name'] for v in s.data['voices']] == ['Cat'], scene, s.data['voices'])
s.save()
ok('the file is still right', isinstance(load(json.dumps(s.data)), list))
ok('the last ones', [s.remove('c'), s.remove('a')] == ['a', None] and not s.data['characters'])

# the merge of what each passage gives
# merge rules without any LLM: python t_text.py

class Fake:
    label = 'fake'

    def __init__(self, passages:Any, groups:Any)->None:
        # known: the names given with each passage
        self.p, self.g, self.calls, self.known = passages, groups, 0, []

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None, temperature:float=0.2)->Any:
        if 'Passage of the book' in prompt:
            self.calls += 1
            self.prompt = prompt
            self.known.append(re.findall(r'^- ([^,(\n]+?)(?: \(.*\))?(?:, \w+)?$', prompt[prompt.index('already known:'):prompt.index('Passage of the book')], re.MULTILINE))
            return self.p[min(self.calls, len(self.p)) - 1]
        if 'groups' in schema['properties']:
            return {"groups": self.g}
        return {"characters": []}

def c(name:str, gender:str='unknown', aliases:tuple|list=(), **k)->Any:
    return {"name": name, "aliases": list(aliases), "gender": gender, "age": 'unknown', "appearance": '', "personality": '', "voice": '', **k}

def run(texts:Any, passages:Any, groups:tuple|list=(), fixed:tuple|list=(), name:str='x')->Any:
    for f in (f'{work_dir}/{name}.json', f'{work_dir}/{name}.c'):
        if os.path.exists(f):
            os.unlink(f)
    st = Story(f'{work_dir}/{name}.json', f'{work_dir}/{name}.c')
    st.data['characters'] = [Story.character(x) for x in fixed]
    llm = Fake(passages, list(groups))
    st.read_characters(llm, texts, 't', 'English', lambda s, d: None, print)
    return st, llm

names = lambda st: [(x['name'], x['aliases'], x['gender'], x['mentions'], x['role'], x['narrator']) for x in st.data['characters']]
t = 'Elizabeth Bennet met Mr. Darcy. Jane Bennet smiled. Lizzy laughed. Mr. Bennet and Mrs. Bennet slept. She was happy. ' * 3
st, _ = run(
    [t],
    [
        {
            "characters": [
                c('Elizabeth Bennet', 'female', ['Lizzy', 'she', 'the happy girl']),
                c('Jane Bennet', 'female'),
                c('Mr. Darcy', 'male'),
                c('Mr. Bennet', 'male'),
                c('Mrs. Bennet', 'female')
            ],
            "narrator": ''
        }
    ],
    [['Elizabeth Bennet', 'Jane Bennet'], ['Mr. Bennet', 'Mrs. Bennet']]
)
ok('family kept apart', len(st.data['characters']) == 5)
ok('pronoun no alias', st.data['characters'][0]['aliases'] == ['Lizzy'])
st, _ = run(['Elizabeth walked. Elizabeth Bennet spoke.'], [{"characters": [c('Elizabeth', 'female'), c('Elizabeth Bennet', 'female')], "narrator": ''}])
ok('first name joined', len(st.data['characters']) == 1 and st.data['characters'][0]['name'] == 'Elizabeth Bennet')
st, _ = run(['The Count came. Dracula laughed.'], [{"characters": [c('The Count', 'male'), c('Dracula', 'male')], "narrator": ''}], [['The Count', 'Dracula']])
ok('nickname joined', len(st.data['characters']) == 1)
st, _ = run(['Call me what you like. I sailed with Ahab.'], [{"characters": [c('Ishmael', 'male'), c('Ahab', 'male')], "narrator": 'Ishmael'}])
ok('nameless narrator', any(x['narrator'] and x['name'] == 'Ishmael' for x in st.data['characters']))
fixed = [{"name": 'Bob Stone', "aliases": ['Bobby'], "appearance": 'mine', "locked": True, "narrator": True, "id": 'keepme'}, {"name": 'Tim', "keep": False}]
st, llm = run(
    ['Bobby saw Tim. Ann saw Bob.'],
    [{"characters": [c('Bobby', 'male', appearance='theirs'), c('Bob', 'male'), c('Tim'), c('Ann', 'female')], "narrator": 'Ann'}],
    [['Bob', 'Bob Stone'], ['Ann', 'Tim']],
    fixed
)
b = next(x for x in st.data['characters'] if x['id'] == 'keepme')
ok('locked untouched', b['appearance'] == 'mine' and b['aliases'] == ['Bobby'] and b['narrator'] and b['locked'])
ok(
    'left out stays out, one of each',
    [x['keep'] for x in st.data['characters'] if x['name'] == 'Tim'] == [False] and (not any(x['name'] == 'Bob' for x in st.data['characters']))
)
ok('one narrator', sum(x['narrator'] for x in st.data['characters']) == 1)
ok('known names given', 'Bob Stone (Bobby)' in llm.prompt)
# the user went on with the characters, then kept another chapter: the same ones, and the new one
st, _ = run(['Ann saw Bob. Bob ran.'], [{"characters": [c('Ann', 'female', appearance='tall'), c('Bob', 'male')], "narrator": ''}])
st.data['characters'][0]['keep'] = False
before = [dict(x) for x in st.data['characters']]
st.fix_characters()
ok('gone on with: fixed, nothing else changed', st.data['characters'] == [{**x, "locked": True} for x in before] and st.fixed() == st.data['characters'], st.data['characters'])
st, _ = run(
    ['Ann saw Bob. Bob ran.', 'Annie met Bob. Cat slept. Cat ate.'],
    [{"characters": [c('Ann', 'female', ['Annie'], appearance='short'), c('Bob', 'female', appearance='old'), c('Cat')], "narrator": 'Bob'}],
    fixed=st.data['characters']
)
sheets = {x['id']: {field: value for field, value in x.items() if field != 'mentions'} for x in st.data['characters']}
ok('another chapter: the same characters', all(sheets.get(x['id']) == {field: value for field, value in {**x, "locked": True}.items() if field != 'mentions'} for x in before), sheets)
ok('and the new one', [(x['name'], x['locked']) for x in st.data['characters'] if x['id'] not in {y['id'] for y in before}] == [('Cat', False)], sheets)
st, _ = run(['太郎は走った。花子は笑った。太郎と花子は帰った。'], [{"characters": [c('太郎', 'male'), c('花子', 'female'), c('次郎', 'male')], "narrator": ''}])
ok('japanese, made-up name dropped', [x['name'] for x in st.data['characters']] == ['太郎', '花子'])
st, _ = run(['Nobody is named here at all.'], [{"characters": [], "narrator": ''}])
ok('no character', st.data['characters'] == [])
st, _ = run(
    ["I am called d'Andrézy, said I. Nelly smiled."],
    [{"characters": [c('Narrator', 'male', ["d'Andrézy"]), c('Nelly', 'female', voice='unknown', personality='N/A')], "narrator": 'Narrator'}]
)
ok('named narrator', any(x['narrator'] and x['name'] == "d'Andrézy" and (not x['aliases']) for x in st.data['characters']))
ok('unknown emptied', all(x['voice'] == '' and x['personality'] == '' for x in st.data['characters']))
st, _ = run(['Tom and Sam met Al. Al ran.'], [{"characters": [c('Tom', 'male', ['Al']), c('Sam', 'male', ['Al']), c('Al', 'male')], "narrator": ''}])
ok('no name twice', len({x['name'] for x in st.data['characters']}) == len(st.data['characters']))

# the words a character says in a text
for args, want in (
    ((" There's plenty of room!", ["There's plenty of room! said Alice indignantly, and she sat down."]), "There's plenty of room!"),
    (
        (
            "i didn't know it was your table; it's laid for a great many more than three",
            ["I didn't know it was your table, said Alice; it's laid for a great many more than three."]
        ),
        "I didn't know it was your table … it's laid for a great many more than three."
    ),
    (("I don't see any wine", ["I don't see any wine, she remarked."]), "I don't see any wine"),
    (('', ['Yes.']), ''),
    (('Yes', ['Yes.']), ''),
    (('never said this at all', ['Hello there, she said.']), None),
    (('何だ', ['「何だ。」と言った。']), '何だ。」'),
    (('Où êtes-vous ?', ['Où êtes-vous? demanda-t-il.']), 'Où êtes-vous?'),
    (('Нет', ['Нет, сказал Заяц.']), 'Нет'),
    (('yes … no', ['Yes, he said, no.']), 'Yes … no.'),
    (('Hello', ['']), None)
):
    got = Story.find_spoken(*args)
    ok(f"spoken: {want}", got == want, got)
# shots nobody reads
H = {"sentences": ['A castle in the fog, on a hill.'], "kind": 'prompt'}
x = Story.shot(H, [])
ok('prompt: as long as its text asks for', x['seconds'] == 4 and x['speaker'] == '' and Story.shot({**H, "sentences": ['x' * 120]}, [])['seconds'] == 6 and Story.shot({**H, "sentences": ['x' * 900]}, [])['seconds'] == 8, x)
ok('prompt: the seconds of the user', Story.shot({**H, "seconds": '12.34'}, [])['seconds'] == 12.3)
ok('no seconds elsewhere', 'seconds' not in Story.shot({**H, "kind": 'narration', "seconds": 5}, []))
for value in (0, 61, 'long', True, float('nan')):
    ok(f'seconds {value}', 'seconds' in error_of(lambda: Story.shot({**H, "seconds": value}, [])))
json.dump({"narrate": False, "scenes": [{"shots": [{"sentences": ['It rained.']}, H]}]}, open(f'{work_dir}/quiet.json', 'w'))
st = Story(f'{work_dir}/quiet.json', '')
st.load()
ok('no narration at all', [st.silence(x) for x in st.data['scenes'][0]['shots']] == [4, 4])
st.data['narrate'] = True
st.save()
st = Story(f'{work_dir}/quiet.json', '')
st.load()
ok('narration back', st.data['narrate'] is True and [st.silence(x) for x in st.data['scenes'][0]['shots']] == [None, 4])
json.dump({"narrate": 'maybe'}, open(f'{work_dir}/quiet.json', 'w'))
ok('narrate is a yes or a no', 'narrate' in error_of(lambda: Story(f'{work_dir}/quiet.json', '').load()))
# who is in the list: the ones who speak or act, the others are extras
def cast(pages:list, passages:list, speakers:dict|None=None, groups:list|None=None, **options)->tuple:
    # pages: the text of each passage, filled up to be one of its own. speakers: {name: what this one says}. groups: the same persons
    path = f'{work_dir}/cast'
    if os.path.exists(f'{path}.c'):
        os.unlink(f'{path}.c')
    st = Story(f'{path}.json', f'{path}.c')
    st.data['characters'] = [Story.character({"name": name, **options.pop(name, {})}) for name in speakers or {}]
    st.data['dialogue'] = [Dialogue.line(1, name, text, [[i * 90, i * 90 + 80]]) for i, (name, text) in enumerate((speakers or {}).items())]
    reader = Fake(passages, groups or [])
    texts = [page + ' It rained.' * ((11990 - len(page.encode('utf-8'))) // 11) for page in pages]
    extras = st.read_characters(reader, texts, 't', 'English', lambda s, d: None, print, **options)
    return st.data['characters'], extras, reader

there = lambda *people: {"characters": [c(name, part=part, **k) for name, part, k in people], "narrator": ''}
pages = [
    'Tom Reed came with the butler. Ann Lee wore red. The baboon ran, the gipsies sang. They spoke of Percy, son of Lady Moor.',
    'Tom Reed left. Ann Lee waved. Percy was in India.',
    'Tom Reed slept. The dog Rex barked, Rex ran, Rex jumped, Rex sat and Rex slept. A cook came.'
]
found, extras, reader = cast(pages, [
    there(('Tom Reed', 'acts', {}), ('Ann Lee', 'acts', {"appearance": 'red dress'}), ('the butler', 'acts', {}), ('the baboon', 'group', {}), ('the gipsies', 'group', {}), ('Percy', 'named', {}), ('Lady Moor', 'acts', {"appearance": 'red dress'})),
    there(('Tom Reed', 'acts', {}), ('Percy', 'named', {"personality": 'faithful'}), ('the butler', 'named', {})),
    there(('Tom Reed', 'acts', {}), ('Rex', 'acts', {}), ('A cook', 'acts', {"appearance": 'fat'}))
])
ok('no extras', sorted(x['name'] for x in found) == ['Ann Lee', 'Rex', 'Tom Reed'], [x['name'] for x in found])
ok('told who they are', sorted(extras) == ['A cook', 'Lady Moor', 'Percy', 'the butler'], extras)
ok('only the ones of the passage are given', [sorted(names) for names in reader.known] == [[], ['Ann Lee', 'Percy', 'Tom Reed'], ['Tom Reed']], reader.known)
said = 'I shall wait for you in the garden tonight'
found, extras, reader = cast([pages[0], f'“{said},” said the driver.', 'He drove. Tom Reed slept.'], [there(('Tom Reed', 'acts', {})), there(), there()], {"the driver": said, "I": 'So I told him everything about it'}, I={"narrator": True})
ok('who speaks is never an extra', sorted(x['name'] for x in found) == ['I', 'the driver'] and extras == ['Tom Reed'], [x['name'] for x in found], extras)
ok('known where they speak', [sorted(names) for names in reader.known] == [['I'], ['I', 'the driver'], ['I', 'Tom Reed']], reader.known)
found, extras, _ = cast(['The Hatter had tea with a cook. They spoke of Percy.'], [there(('The Hatter', 'acts', {}), ('a cook', 'acts', {}), ('Percy', 'named', {}))])
ok('a short text', [x['name'] for x in found] == ['The Hatter'] and extras == ['a cook', 'Percy'], [x['name'] for x in found], extras)
found, _, _ = cast(['Oksana came. A hat.', 'He saw Oksanu.', 'Rain.'], [there(('Oksana', 'acts', {"appearance": 'tall'})), there(), there()])
ok('declined names count', [x['name'] for x in found] == ['Oksana'], [x['name'] for x in found])
found, extras, _ = cast(['Major Stoner is dead. The landlord came.', 'Rain.', 'Rain.'], [there(('Major Stoner', 'named', {}), ('The landlord', 'acts', {})), there(), there()], groups=[['Major Stoner', 'The landlord']])
ok('a landlord is not the major', not found and sorted(extras) == ['Major Stoner', 'The landlord'], [x['name'] for x in found], extras)
found, extras, _ = cast(['Major Stoner is dead. Old Bob Stoner came.', 'Rain.', 'Rain.'], [there(('Major Stoner', 'acts', {}), ('Old Bob', 'acts', {})), there(), there()], groups=[['Major Stoner', 'Old Bob']])
ok('two names can be one person', [x['name'] for x in found] + extras == ['Major Stoner'], [x['name'] for x in found], extras)
found, extras, _ = cast(['ანა მოვიდა. ანიკო იცინის.', 'წვიმს.', 'ანა წავიდა.'], [there(('ანა', 'acts', {"appearance": 'მაღალი', "aliases": ['ანიკო']})), there(), there()])
ok('a script without capitals', [(x['name'], x['aliases']) for x in found] == [('ანა', ['ანიკო'])], [(x['name'], x['aliases']) for x in found], extras)
found, extras, _ = cast(['Tom Reed came, says the narrator.'], [there(('Tom Reed', 'acts', {}), ('the narrator', 'acts', {}))], {"Tom Reed": said})
ok('the narrator is nobody', [x['name'] for x in found] == ['Tom Reed'] and not extras, [x['name'] for x in found], extras)
# their other names
found, _, _ = cast(['Helen Stoner wept for Julia Stoner, my sister Julia. I am no Miss Roylott, the last of one of the oldest Saxon families. Kit, Helen\'s aunt, met Kit.'], [there(
    ('Helen Stoner', 'acts', {"aliases": ['my sister Julia', 'Miss Roylott', 'I', 'Kit', 'Helen, Miss Roylott', 'the last of one of the oldest Saxon families']}), ('Julia Stoner', 'acts', {"aliases": ['Kit', 'my sister Julia', "Helen's aunt"]})
)])
ok('names that are theirs', {x['name']: x['aliases'] for x in found} == {"Helen Stoner": ['Miss Roylott'], "Julia Stoner": ['my sister Julia']}, {x['name']: x['aliases'] for x in found})
found, _, _ = cast(['Lady Oak saw Fannie Hill, Lady Hill.'], [there(('Fannie', 'acts', {"aliases": ['Lady Hill']}), ('Lady Oak', 'acts', {"aliases": ['Lady Hill']}), ('Lady Hill', 'acts', {}))], groups=[['Fannie', 'Lady Hill']])
ok('the name of somebody else', {x['name']: x['aliases'] for x in found} == {"Lady Hill": ['Fannie'], "Lady Oak": []}, {x['name']: x['aliases'] for x in found})
found, _, _ = cast(['Julia ran. She fell, and she wept. I saw William, said Will. Will you come?'], [there(('Julia', 'acts', {"aliases": ['She']}), ('William', 'acts', {"aliases": ['Will']}))])
ok('she is no name, Will is one', {x['name']: x['aliases'] for x in found} == {"Julia": [], "William": ['Will']}, {x['name']: x['aliases'] for x in found})
found, _, reader = cast(['Missus Hudson and Doctor Watson came. Mister Reed sat. Missus Hudson saw Mister Reed.'], [there(('Missus Hudson', 'acts', {}), ('Mister Reed', 'acts', {}))], {"Dr. Watson": said}, code='eng', printed='Mrs. Hudson and Dr. Watson came. Mister Reed sat. Mrs. Hudson saw Mister Reed.')
r = sorted((x['name'], x['aliases']) for x in found)
_, extras, _ = cast(['They spoke of Missus Moor, said the narrator.', 'Rain.', 'Rain.'], [there(('Missus Moor', 'named', {}), ('the narrator', 'acts', {})), there(), there()], code='eng', printed='They spoke of Mrs.[break]Moor, said the narrator.')
ok('left out as the ebook prints them too', extras == ['Mrs. Moor'], extras)
ok('as the ebook prints them, and as it is read', r == [('Dr. Watson', ['Doctor Watson']), ('Mister Reed', []), ('Mrs. Hudson', ['Missus Hudson'])] and reader.known == [['Dr. Watson']], r, reader.known)
r = Story._description('calm, quiet, blandly polite, quiet, blandly polite, quiet, blandly pol')
ok('each thing once', r == 'calm, quiet, blandly polite' and Story._description('tall, thin') == 'tall, thin', r)
for name, want in (('Holmes', True), ('the Invisible Man', True), ('The old man', False), ('the driver', False), ("Monsieur d'Artagnan", True), ('大姐', False)):
    ok(f'is {name} a name', Story.is_name(name) == want)

# how old they are: in years, one question for all of them
class Aged(Fake):
    def __init__(self, passages:list, years:dict)->None:
        super().__init__(passages, [])
        self.years, self.asked = years, []

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None, temperature:float=0.2)->Any:
        if 'How old is each' not in prompt:
            answer = super().ask(system, prompt, schema, on_progress)
            # the sheets tell another age
            return answer if 'groups' in answer or 'narrator' in answer else {"characters": [{**c(name), "age": 'elderly'} for name in self.years]}
        self.asked.append(prompt)
        self.temperature = temperature
        if not self.years:
            raise ValueError('no answer')
        names = {idx: item['properties']['name']['enum'][0] for idx, item in schema['properties'].items()}
        return {idx: {"name": name, "clue": '', "years": self.years[name]} if name in self.years else None for idx, name in names.items()}

def aged(years:dict, pages:list, people:list, locked:tuple=())->tuple:
    path = f'{work_dir}/aged'
    if os.path.exists(f'{path}.c'):
        os.unlink(f'{path}.c')
    st = Story(f'{path}.json', f'{path}.c')
    st.data['characters'] = [Story.character({"name": name, "age": age, "locked": True}) for name, age in locked]
    reader = Aged([there(*people)], years)
    st.read_characters(reader, pages, 't', 'English', lambda s, d: None, print)
    ok('its most likely answer', reader.temperature == 0)
    return {x['name']: x['age'] for x in st.data['characters']}, reader.asked

r = [Story.age(years) for years in (1, 12, 13, 19, 20, 34, 35, 44, 45, 59, 60, 100, 200)]
ok('years to ages', r == ['child', 'child', 'teenager', 'teenager', 'young adult', 'young adult', 'adult', 'adult', 'middle-aged', 'middle-aged', 'elderly', 'elderly', 'elderly'], r)
ok('each age has its label and its voices', all(f'story_{age}' in legends_all['eng'] and age in story_voice_ages for age in story_ages))
people = [('Ann Lee', 'acts', {"personality": 'kind'}), ('Tom Lee', 'acts', {"age": 'her son'}), ('Old Bob', 'acts', {"age": 'old, sixty', "appearance": 'white beard'})]
r, asked = aged({"Ann Lee": 47, "Tom Lee": 9}, ['Ann Lee called her son Tom Lee. Tom Lee ran to school. Old Bob slept.'], people, (('Lady Moor', 'elderly'), ('Rex', 'unknown')))
ok('how old they are', r == {"Ann Lee": 'middle-aged', "Tom Lee": 'child', "Old Bob": 'unknown', "Lady Moor": 'elderly', "Rex": 'unknown'}, r)
ok('one question, the locked ones known', len(asked) == 1 and 'known already: Lady Moor (elderly)\n' in asked[0] and '] Lady Moor' not in asked[0] and '- "…**Ann Lee** called her son Tom Lee.' in asked[0], asked)
ok('what the passages told', '] Old Bob\n- age: old, sixty\n- appearance: white beard\n- "…' in asked[0] and asked[0].count('- age: ') == 2, asked)
r, asked = aged({}, ['Ann Lee called her son Tom Lee. Tom Lee ran to school. Old Bob slept.'], people)
ok('no answer, no age', r == {"Ann Lee": 'unknown', "Tom Lee": 'unknown', "Old Bob": 'unknown'}, r)
names = [f'{first} Reed' for first in ('Ada', 'Ben', 'Cleo', 'Dan', 'Eva', 'Fred', 'Gus', 'Hal', 'Ida', 'Jim')]
r, asked = aged({name: 30 + i for i, name in enumerate(names)}, [' '.join(f'{name} came.' for name in names)], [(name, 'acts', {}) for name in names])
ok('a few at a time, the ages before known', len(asked) == 2 and 'known already' not in asked[0] and 'Ada Reed (30), Ben Reed (31)' in asked[1] and set(r.values()) == {'young adult', 'adult'}, r, asked[1:])
text = ' '.join(f'{"Word " * 200}{i} Anna sat.' for i in range(20))
r = Story._extracts({"name": 'Anna', "aliases": []}, text)
ok('the first places, then the rest of the book', [re.search(r'\d+', extract)[0] for extract in r] == ['0', '5', '15'] and all('**Anna** sat.' in extract and len(extract) <= 404 and extract.startswith('Word') for extract in r), r)
r = Story._extracts({"name": '大姐', "aliases": []}, f'{"雨下了很久。" * 100}大姐笑了。{"天黑了。" * 100}')
ok('no spaces', len(r) == 1 and '。**大姐**笑了' in r[0] and 100 < len(r[0]) < 140, r)

class Inventor(Fake):
    # it writes clothes nobody told
    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None, temperature:float=0.2)->Any:
        answer = super().ask(system, prompt, schema, on_progress)
        return answer if 'groups' in answer or 'narrator' in answer else {"characters": [{**c('Tom'), "appearance": 'a green hat', "personality": 'kind and brave'}]}

st = Story(f'{work_dir}/made.json', f'{work_dir}/made.c')
if os.path.exists(st.cache_path):
    os.unlink(st.cache_path)
st.read_characters(Inventor([there(('Tom', 'acts', {"personality": 'kind'})), there(('Tom', 'acts', {"personality": 'brave'}))], []), [f'Tom ran. {"It rained all day. " * 550}'] * 2, 't', 'English', lambda s, d: None, print)
r = [(x['appearance'], x['personality']) for x in st.data['characters']]
ok('nothing made up in a sheet', r == [('', 'kind and brave')], r)

# two who talk together are two persons, whatever the LLM says
def talk(speakers:list)->list:
    st = Story(f'{work_dir}/talk.json', f'{work_dir}/talk.c')
    if os.path.exists(st.cache_path):
        os.unlink(st.cache_path)
    st.data['characters'] = [Story.character({"name": name, "gender": 'male', "narrator": name == 'Watson'}) for name in dict.fromkeys(speakers)]
    st.data['dialogue'] = [Dialogue.line(1, name, 'Yes', [[i * 9, i * 9 + 3]]) for i, name in enumerate(speakers)]
    passage = {"characters": [c('Sherlock Holmes', 'male', ['Watson', 'Holmes'])], "narrator": ''}
    st.read_characters(Fake([passage], [['Sherlock Holmes', 'Watson']]), ['Sherlock Holmes came. Holmes sat. Watson too.'], 't', 'English', lambda s, d: None, print)
    return sorted((x['name'], x['narrator']) for x in st.data['characters']), [line['speaker'] for line in st.data['dialogue']]

r = talk(['Watson', 'Holmes', 'Watson', 'Holmes'])
ok('Holmes and Watson stay two', r == ([('Sherlock Holmes', False), ('Watson', True)], ['Watson', 'Sherlock Holmes'] * 2), r)
r = talk(['Watson', 'Holmes'])
ok('side by side once: the LLM decides', len(r[0]) == 1, r)
######## the styles, and what a chapter has of its own

def styled(**k)->Any:
    path = f'{work_dir}/styled.story.json'
    json.dump({"characters": [{"name": 'Ann', "styled": k.pop('styled', None)}], **k}, open(path, 'w'))
    s = Story(path, '')
    s.load()
    return s.data

d = styled(image_style='Noir', chapter_options={"10": {"image_style": '3D', "movie_sound": 'music'}, "2": {"image_style": ' paper   cut-out ', "movie_motion": 'auto'}, "3": {"image_style": 'auto', "movie_sound": ''}, "4": None}, styled={"cartoon": 'mine.png', "ink": {"file": 'a.jpg', "text": 'x', "seed": 3}})
ok('names or words', d['image_style'] == image_styles['noir'] and list(d['chapter_options'].items()) == [('2', {"image_style": 'paper cut-out'}), ('10', {"image_style": image_styles['3d'], "movie_sound": 'music'})], d['chapter_options'])
ok('the pictures of the styles', d['characters'][0]['styled'] == {image_styles['cartoon']: {"seed": 0, "model": '', "file": 'mine.png', "locked": False}, "ink": {"seed": 3, "model": '', "file": 'a.jpg', "locked": False}}, d['characters'][0]['styled'])
ok('none by default', styled()['chapter_options'] == {} and styled(image_style='Auto')['image_style'] == '' and 'styled' not in styled()['characters'][0])
for wrong, field in (({"one": {}}, 'chapter_options'), ({"0": {}}, 'chapter_options'), ({"2": 'noir'}, 'chapter_options'), (['noir'], 'chapter_options'), ({"2": {"movie_size": '480p'}}, 'chapter_options'), ({"2": {"movie_motion": 'fast'}}, 'movie_motion'), ({"2": {"movie_sound": 3}}, 'movie_sound'), ({"2": {"music_volume": 201}}, 'music_volume'), ({"2": {"ambience_volume": 'loud'}}, 'ambience_volume'), ({"2": {"music_volume": False}}, 'music_volume')):
    ok(f'wrong: {wrong}', f'"{field}"' in error_of(lambda: styled(chapter_options=wrong)), error_of(lambda: styled(chapter_options=wrong)))
ok('wrong pictures', 'styled' in error_of(lambda: styled(styled=['a.jpg'])) and 'picture' in error_of(lambda: styled(styled={"ink": 5})))
s = Story(f'{work_dir}/none.json', '')
s.set_option(2, 'movie_motion', 'all')
s.set_option(2, 'image_style', '3d')
s.set_option(5, 'movie_sound', 'none')
ok('one chapter only', s.data['chapter_options'] == {"2": {"movie_motion": 'all', "image_style": image_styles['3d']}, "5": {"movie_sound": 'none'}} and s.option(2, 'movie_motion') == 'all' and s.option(3, 'movie_motion') == '' and s.option(2, 'movie_sound') == '', s.data['chapter_options'])
s.set_option(2, 'movie_motion', 'auto')
s.set_option(2, 'image_style', '')
ok('as the movie again', s.data['chapter_options'] == {"5": {"movie_sound": 'none'}}, s.data['chapter_options'])
for option, value in (('music_style', 'Science fiction'), ('music_volume', 0), ('ambience_volume', '40')):
    s.set_option(5, option, value)
ok('its music, and a volume of 0 is one', s.data['chapter_options']['5'] == {"movie_sound": 'none', "music_style": music_styles['science_fiction'], "music_volume": 0, "ambience_volume": 40} and s.option(5, 'music_volume') == 0 and s.option(4, 'music_volume') == '', s.data['chapter_options'])
s.set_option(5, 'music_style', ' my  banjo ')
s.set_option(5, 'music_volume', None)
s.set_option(5, 'ambience_volume', 'auto')
ok('own instruments, volumes as the movie', s.data['chapter_options']['5'] == {"movie_sound": 'none', "music_style": 'my banjo'}, s.data['chapter_options'])
ok('the music of the movie by its name', styled(music_style='Gothic')['music_style'] == music_styles['gothic'] and styled(music_style='auto')['music_style'] == '')
s.data['image_style'] = 'picked by the LLM'
ok('a style of the user', s.set_style('cartoon', True) and s.data['image_style'] == image_styles['cartoon'] and not s.set_style('Cartoon', True) and s.set_style('ink on paper', True))
ok('automatic in a command line: the one of the file', not s.set_style('auto', False) and s.data['image_style'] == 'ink on paper')
ok('in the interface: the one of the LLM comes back', s.set_style('auto', True) and s.data['image_style'] == 'picked by the LLM' and not s.set_style('auto', True) and 'image_style_auto' not in s.data, s.data['image_style'])
finish()
