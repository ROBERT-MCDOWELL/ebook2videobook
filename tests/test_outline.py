# What the movie has of the ebook (lib/classes/outline.py), without an LLM
import json, os, re

from typing import Any
from check import error_of, finish, ok, work_dir, without_tts

without_tts()

from lib.classes.story import Story
from lib.classes.outline import Outline
from lib.classes.llm_engine import LLMTruncated
from lib.conf_llm import story_length_max, story_shot_letters, story_shot_silence

# shots of 6 seconds, with their silence
letters = round((6 - story_shot_silence) * story_shot_letters)

def story(*scenes, characters:tuple|list=())->Any:
    # scenes: (weight, shots of 6 seconds, {other fields})
    st = Story(f'{work_dir}/outline.json', '')
    st.data['characters'] = [Story.character({"name": name, "role": role}) for name, role in characters]
    st.data['scenes'] = [Story.scene({
        "id": f's{i}', "chapter": 1, "title": f'T{i}', "weight": weight, "shots": [{"id": f's{i}.{n}', "sentences": [f"A{'a' * (letters - 1)}."]} for n in range(count)], **(fields[0] if fields else {})
    }, st.data['characters']) for i, (weight, count, *fields) in enumerate(scenes)]
    return st

def fit(st:Any, minutes:int)->Outline:
    st.data['movie_length'] = minutes
    outline = Outline(st, [1])
    outline.fit()
    return outline

def told(outline:Outline)->str:
    return ' '.join(scene['outline'] for scene in outline.scenes)

class Fake:
    label = 'fake'

    def __init__(self, answer:Any)->None:
        self.answer, self.prompts = answer, []

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None)->dict:
        self.prompts.append(prompt)
        found = self.answer(int(schema['required'][-1])) if callable(self.answer) else self.answer
        if isinstance(found, Exception):
            raise found
        return {str(i + 1): word for i, word in enumerate(found)}

def run(work:Any, llm:Fake)->list:
    steps = []
    work(llm, 'Book', 'English', lambda share, desc: steps.append(share), print)
    return steps

######## the length

st = story(('main', 10), ('extra', 10), ('useful', 10))
o = fit(st, 0)
ok('the whole ebook by default', told(o) == 'keep keep keep' and o.total() == o.total(True) and abs(o.total() - 180) < 1, o.total())
o = fit(st, 2)
ok('an extra scene goes first', told(o) == 'keep leave_out keep' and round(o.total()) == 120, told(o))
ok('its shots are not shown, but there', Story.shown(o.scenes[1]) == [] and len(o.scenes[1]['shots']) == 10)
o = fit(st, 0)
ok('all of them back', told(o) == 'keep keep keep')
o = fit(st, 5)
ok('longer than the ebook', told(o) == 'keep keep keep')
o = fit(story(('main', 20), ('useful', 20), ('extra', 20)), 3)
ok('then a useful one is shortened', told(o) == 'keep shorten leave_out' and o.todo(), told(o))
ok('about as long as asked', abs(o.total() - 180) <= 1, o.total())
o = fit(story(('main', 50), ('main', 50), ('useful', 10)), 5)
o = fit(story(('main', 14), ('useful', 11), ('extra', 6)), 1)
shares = o._shares()
ok('what went too much is given back', told(o) == 'shorten leave_out leave_out' and round(shares['s0'] * o.seconds(o.scenes[0], True)) == 60, (told(o), shares))
ok('never everything', o.total() > 0 and 'keep' in told(o) or 'shorten' in told(o), told(o))
o = fit(story(('main', 20)), 1)
ok('one scene, half of it', told(o) == 'shorten', told(o))
ok('a small part more is not a cut', told(fit(story(('main', 21)), 2)) == 'keep')
st = story(('extra', 20, {"characters": ['Ann']}), ('extra', 20), ('main', 20), characters=[('Ann', 'main')])
ok('without a main character first', told(fit(st, 4)) == 'keep leave_out keep')
ok('no weight yet: useful', told(fit(story(('', 20), ('extra', 20)), 2)) == 'keep leave_out')

ok('how long, to read', [Outline.duration(seconds) for seconds in (29.6, 65, 599, 1510, 3900)] == ['30 s', '1 min 05', '9 min 59', '25 min', '1 h 05'], [Outline.duration(seconds) for seconds in (29.6, 65, 599, 1510, 3900)])

######## the choice of the user

st = story(('extra', 20, {"outline_locked": True}), ('main', 20), ('useful', 20))
o = fit(st, 4)
ok('a locked scene stays whole', told(o) == 'keep shorten shorten' and abs(o.total() - 240) < 1, (told(o), o.total()))
st = story(('main', 20, {"outline": 'leave_out', "outline_locked": True}), ('main', 20))
o = fit(st, 0)
ok('a locked scene stays out', told(o) == 'leave_out keep')
Outline.pick(o.scenes[1], [f's1.{n}' for n in range(5)])
ok('some shots picked', o.scenes[1]['outline'] == 'shorten' and o.scenes[1]['outline_locked'] and len(Story.shown(o.scenes[1])) == 5 and not o.todo())
fit(st, 1)
ok('they stay with another length', len(Story.shown(st.data['scenes'][1])) == 5)
Outline.pick(o.scenes[1], [])
ok('no shot: left out', o.scenes[1]['outline'] == 'leave_out')
Outline.pick(o.scenes[1], [shot['id'] for shot in o.scenes[1]['shots']])
ok('all of them: kept', o.scenes[1]['outline'] == 'keep' and all('keep' not in shot for shot in o.scenes[1]['shots']))
st = story(('main', 20), ('useful', 20), ('extra', 20))
o = fit(st, 3)
free = told(o)
ok('auto is what it is when nobody chose', [o.auto(scene) for scene in o.scenes] == free.split(' ') == ['keep', 'shorten', 'leave_out'], free)
o.scenes[2].update(outline='keep', outline_locked=True)
ok('auto is told while the user chooses', o.auto(o.scenes[2]) == 'leave_out' and told(o) == 'keep shorten keep', o.auto(o.scenes[2]))
o.let_go(o.scenes[2])
ok('let go: what the length gives it', told(o) == free and not o.scenes[2]['outline_locked'], told(o))
Outline.pick(o.scenes[1], ['s1.0'])
o.scenes[2].update(outline='keep', outline_locked=True)
o.let_go(o.scenes[2])
ok('with what the user chose for the others, they stay', told(o) == 'keep shorten shorten' and o.scenes[1]['outline_locked'] and len(Story.shown(o.scenes[1])) == 1, told(o))
o.scenes[2]['outline'] = 'leave_out'
o.let_go(o.scenes[1])
ok('its shots are picked again', o.scenes[1]['outline'] == 'shorten' and len(Story.shown(o.scenes[1])) == 20 and o.todo() and told(o) == free)
before = json.dumps(st.data)
o.let_go(o.scenes[1])
ok('nothing to let go', json.dumps(st.data) == before)
st = story(('extra', 20), ('main', 20))
o = fit(st, 2)
st.data['scenes'][0]['outline'] = 'keep'
o.accept()
o.fit()
ok('accepted: as the user left it', told(o) == 'keep keep')
o = fit(st, 3)
ok('another length: made again', told(o) != 'keep keep', told(o))

######## the LLM

st = story(('', 10, {"summary": 'She finds the letter.'}), ('extra', 10), ('', 10), ('', 10))
o = Outline(st, [1], f'{work_dir}/o1.cache')
llm = Fake(['main', 'main', 'odd', 'extra'])
steps = run(o.weigh, llm)
ok('weighed, the one with a weight keeps it, the end always counts', [scene['weight'] for scene in st.data['scenes']] == ['main', 'extra', 'useful', 'main'] and not o.is_unweighed(), [scene['weight'] for scene in st.data['scenes']])
ok('by what happens in it', '[1] T0: She finds the letter.' in llm.prompts[0] and len(llm.prompts) == 1)
st = story(*[('', 1)] * 90)
o = Outline(st, [1], f'{work_dir}/o2.cache')
llm = Fake(lambda count: ['extra'] * count)
steps = run(o.weigh, llm)
ok('a long book in parts', len(llm.prompts) == 3 and not o.is_unweighed() and steps == sorted(steps), (len(llm.prompts), steps))
st = story(('', 1), ('', 1))
o = Outline(st, [1], f'{work_dir}/o3.cache')
run(o.weigh, Fake(LLMTruncated()))
ok('no answer: useful, not asked again', st.data['scenes'][0]['weight'] == 'useful')

st = story(('main', 10))
o = fit(st, 0)
st.data['scenes'][0].update({"outline": 'shorten', "outline_locked": True})
o = Outline(st, [1], f'{work_dir}/o4.cache')
ok('to shorten', o.todo() and round(o.total()) == 30, o.total())
llm = Fake(['must', 'cut', 'cut', 'must', 'may', 'cut', 'cut', 'cut', 'may', 'must'])
run(o.shorten, llm)
ok('what it misses least goes', [n for n, shot in enumerate(st.data['scenes'][0]['shots']) if shot.get('keep', True)] == [0, 3, 4, 8, 9] and not o.todo(), [n for n, shot in enumerate(st.data['scenes'][0]['shots']) if shot.get('keep', True)])
run(Outline(st, [1], f'{work_dir}/o4.cache').shorten, Fake(ValueError('not asked')))
for shot in st.data['scenes'][0]['shots']:
    shot.pop('keep', None)
again = Outline(st, [1], f'{work_dir}/o4.cache')
llm = Fake(ValueError('no'))
run(again.shorten, llm)
ok('the same answer is not asked twice', llm.prompts == [] and len(Story.shown(st.data['scenes'][0])) == 5)
for grades in (['must'] * 10, ['cut'] * 10, ['may'] * 10, ValueError('no')):
    st = story(('main', 10, {"outline": 'shorten', "outline_locked": True}))
    o = Outline(st, [1], f'{work_dir}/o5_{len(os.listdir(work_dir))}.cache')
    run(o.shorten, Fake(grades))
    ok(f'half of it whatever the answer {str(grades)[:20]}', round(o.total()) == 30 and not o.todo(), o.total())
st = story(('main', 1, {"outline": 'shorten', "outline_locked": True}))
o = Outline(st, [1], f'{work_dir}/o6.cache')
run(o.shorten, Fake(['cut']))
ok('a single shot stays', o.scenes[0]['outline'] == 'keep' and not o.todo())

st = story(('main', 5, {"outline": 'shorten', "outline_locked": True}))
for shot, text in zip(st.data['scenes'][0]['shots'], ('My fears are so vague,', 'and depend upon small points.', 'He came in! he said.', 'then he sat down.', 'The end.')):
    shot['sentences'] = [text]
o = Outline(st, [1], f'{work_dir}/o7.cache')
llm = Fake(['cut', 'must', 'must'])
run(o.shorten, llm)
kept = [shot['id'] for shot in Story.shown(st.data['scenes'][0])]
ok('a sentence is never cut in two', '[1] My fears are so vague, and depend upon small points.\n[2] He came in! he said. then he sat down.\n[3] The end.' in llm.prompts[0] and kept == ['s0.2', 's0.3', 's0.4'], (llm.prompts[0][:300], kept))
st = story(('main', 10, {"outline": 'shorten', "outline_locked": True}))
st.data['scenes'][0]['shots'][3]['sentences'] = ['Always.']
o = Outline(st, [1], f'{work_dir}/o9.cache')
run(o.shorten, Fake(['must', 'must', 'must', 'cut', 'must', 'cut', 'cut', 'cut', 'cut', 'must']))
kept = [shot['id'] for shot in Story.shown(st.data['scenes'][0])]
ok('a short answer stays with its question', kept == ['s0.0', 's0.1', 's0.2', 's0.3', 's0.4', 's0.9'], kept)
st = story(('main', 40, {"outline": 'shorten', "outline_locked": True}))
o = Outline(st, [1], f'{work_dir}/o10.cache')
run(o.shorten, Fake(ValueError('no')))
gaps = [len(part) for part in ''.join('x' if shot.get('keep', True) else '-' for shot in st.data['scenes'][0]['shots']).split('x')]
ok('no answer: several cuts, not half of the scene at once', max(gaps) <= 10, gaps)
st = story(('main', 12, {"outline": 'shorten', "outline_locked": True}))
for shot in st.data['scenes'][0]['shots'][:7]:
    shot['sentences'] = [f"{'a' * (letters - 1)},"]
o = Outline(st, [1], f'{work_dir}/o12.cache')
llm = Fake(['must', 'cut', 'cut', 'cut', 'cut'])
run(o.shorten, llm)
kept = [shot['id'] for shot in Story.shown(st.data['scenes'][0])]
ok('nor a long one', kept[:8] == [f's0.{i}' for i in range(8)] and len(kept) < 12, kept)
st = story(('main', 20, {"outline": 'shorten', "outline_locked": True}))
for shot in st.data['scenes'][0]['shots']:
    shot['sentences'] = ['ก' * letters]
o = Outline(st, [1], f'{work_dir}/o8.cache')
run(o.shorten, Fake(lambda count: ['cut'] * count))
ok('a language without full stops too', 0 < len(Story.shown(st.data['scenes'][0])) < 16, len(Story.shown(st.data['scenes'][0])))

st = story(('main', 10))
fit(st, 0)
st.data['scenes'][0]['outline'] = 'shorten'
o = Outline(st, [1], f'{work_dir}/o11.cache')
o.fit()
run(o.shorten, Fake(ValueError('no')))
ok('shortened in the file, not locked: half of it', o.scenes[0]['outline'] == 'shorten' and round(o.total()) == 30, (o.scenes[0]['outline'], o.total()))

st = story(('main', 10), ('main', 10), ('main', 10))
o = fit(st, 2)
o = Outline(st, [1], f'{work_dir}/o13.cache')
answers = [['must'] * 10, ['cut'] * 10, ['must'] * 5 + ['cut'] * 5]
llm = Fake(lambda count: answers.pop(0))
run(o.shorten, llm)
counts = [len(Story.shown(scene)) for scene in st.data['scenes']]
ok('a scene full of what is needed keeps more', counts[0] == 10 and st.data['scenes'][0]['outline'] == 'keep' and counts[0] > counts[2] >= 5 > counts[1] >= 2, counts)
ok('as long in all', abs(o.total() - 120) <= 6, o.total())

######## the file

st = story(('main', 3))
st.data['movie_length'] = 45
Outline.pick(st.data['scenes'][0], ['s0.1'])
st.save()
read = Story(st.path, '')
read.load()
ok('kept in the project file', read.data['movie_length'] == 45 and [shot['id'] for shot in Story.shown(read.data['scenes'][0])] == ['s0.1'] and read.data['scenes'][0]['outline_locked'])
for wrong in (-1, story_length_max + 1, 'long', True):
    ok(f'a wrong length: {wrong}', 'movie_length' in error_of(lambda: Story.movie_length(wrong)))
data = json.load(open(st.path, encoding='utf-8'))
data['scenes'][0]['outline'] = 'perhaps'
with open(st.path, 'w', encoding='utf-8') as f:
    json.dump(data, f)
ok('a wrong choice is told', re.search('outline.*perhaps', error_of(Story(st.path, '').load)))
finish()
