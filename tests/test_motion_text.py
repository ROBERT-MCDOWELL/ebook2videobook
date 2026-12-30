# What the video model is told of a shot (lib/classes/pictures.py), without an LLM nor a model
import os, re, json

from typing import Any
from check import error_of, finish, ok, work_dir, without_tts

without_tts()

from PIL import Image
from lib.classes.story import Story
from lib.classes.scenes import Scenes
from lib.classes.pictures import Pictures
from lib.classes.image_engine import ImageMemory, ImageCancelled, ImageEngine
from lib.classes.llm_engine import LLMTruncated
from lib.lang import legends

# the pictures without any LLM nor image model: python t_images.py

people = [
    {"name": 'Thomas Hale', "aliases": ['Tom'], "gender": 'male', "age": 'elderly', "appearance": 'cheveux gris', "mentions": 9},
    {"name": 'Anna', "gender": 'female', "age": 'child', "appearance": 'robe bleue'},
    {"name": 'Zoe', "gender": 'female'},
    {"name": 'Tim', "keep": False},
    {"name": 'Ghost'}
]

def shot(chars:Any, action:Any, framing:str='medium', kind:str='narration', text:str='x')->Any:
    return {"kind": kind, "speaker": chars[0] if kind != 'narration' else '', "characters": chars, "framing": framing, "action": action, "sentences": [text]}

places = [{"name": 'Shop', "look": 'a dark shop'}, {"name": 'Street', "look": ''}, {"name": 'Unused', "look": 'x'}]
scenes = [
    {
        "chapter": 1,
        "place": 'Shop',
        "title": 'One',
        "time": 'night',
        "mood": 'sad',
        "shots": [shot(['Thomas Hale', 'Anna'], 'Tom asks Anna', 'wide'), shot(['Anna'], 'Anna cries', 'close-up'), shot([], 'A hand', 'detail')]
    },
    {"chapter": 1, "place": 'Street', "title": 'Two', "time": '', "mood": '', "shots": [shot(['Anna'], 'Anna cries', 'full'), shot(['Tim', 'Zoe'], 'Zoe runs', 'medium')]},
    {"chapter": 2, "place": 'Shop', "title": 'Three', "time": 'night', "mood": 'sad', "shots": [shot(['Anna'], 'Anna sits', 'medium', 'speech')]}
]

def story(**k)->Any:
    path = f'{work_dir}/{len(os.listdir(work_dir))}.story.json'
    json.dump({"title": 'T', "characters": people, "places": places, "scenes": scenes, **k}, open(path, 'w'))
    s = Story(path, '')
    s.load()
    return s

def anna(v:Any)->Any:
    return [{**c, "picture": v} if c['name'] == 'Anna' else c for c in people]

class LLM:
    def __init__(self, f:Any=None)->None:
        self.asked = []
        self.f = f

    def ask(self, system:str, prompt:str, schema:dict)->Any:
        self.asked.append(prompt)
        if 'style' in schema['properties']:
            return {"style": 'noir'}
        items = dict(re.findall(r'^\[(\d+)\] (.*)$', prompt, re.M))
        props = next(iter(schema['properties'].values()))['properties']
        assert set(items) == set(schema['properties'])
        if self.f:
            return self.f(items, props)
        r = {}
        for k, v in items.items():
            r[k] = {"kind": f"kind {v.split('.')[0]}.", "look": f"look of {v.split('.')[0]}"} if 'kind' in props else {"text": f'EN<{v}>'}
        return r

class Engine:
    def __init__(self, model:str='flux2-klein', fail:Any=None)->None:
        self.model = model
        self.worker = None
        self.drawn = []
        self.encoded = []
        self.fail = fail or (lambda *a: None)
        self.log = []

    def start(self)->None:
        self.worker = 1
        self.log.append('start ' + self.model)

    def unload(self)->None:
        self.worker = None

    def next_model(self)->Any:
        return 'dreamshaper-lcm' if self.model == 'flux2-klein' else None

    def encode(self, p:Any)->None:
        self.encoded.append(p)

    def draw(self, prompt:str, file:str, seed:Any, references:Any, on_progress:Any=None)->Any:
        self.fail(self, prompt)
        assert any(prompt in e for e in self.encoded)
        Image.new('RGB', (64, 36), (seed % 255, len(self.drawn) * 9 % 255, 9)).save(file, format='JPEG')
        self.drawn.append((prompt, os.path.basename(file), seed, [os.path.basename(r['file']) for r in references], references))
        on_progress(0.5)
        return 2.0

steps = []
warns = []

def write(p:Any, llm:Any, **k)->None:
    p.write(llm, 'T', lambda *a: steps.append(a), warns.append, **k)

def draw(p:Any, e:Any, **k)->Any:
    return p.draw(e, lambda *a: steps.append(a), warns.append, **k)

SH = lambda s, i, j: s.data['scenes'][i]['shots'][j]
# the project file
ok('mode alone', Story.motion('still') == {"mode": 'still', "text": '', "source": '', "seed": 0}, Story.motion('still'))
ok('mode alone, capitals', Story.motion(' Speaks ')['mode'] == 'speaks')
ok('text alone', Story.motion('He waves')['text'] == 'He waves' and Story.motion('He waves')['mode'] == 'auto')
ok('empty', Story.motion({})['mode'] == 'auto')
ok('unknown mode', 'speaks' in error_of(lambda: Story.motion({"mode": 'fly'})), error_of(lambda: Story.motion({"mode": 'fly'})))
ok('not a motion', 'mode' in error_of(lambda: Story.motion(['x'])), error_of(lambda: Story.motion(['x'])))

def withm(*ms, **k)->Any:
    sc = json.loads(json.dumps(scenes))
    for (i, j), m in ms:
        sc[i]['shots'][j]['motion'] = m
    return story(scenes=sc, **k)

s = withm(((0, 0), 'still'), ((2, 0), {"mode": 'speaks', "text": 'She nods', "seed": 4}))
ok('read', SH(s, 0, 0)['motion']['mode'] == 'still' and SH(s, 2, 0)['motion'] == {"mode": 'speaks', "text": 'She nods', "source": None, "seed": 4}, SH(s, 2, 0)['motion'])
ok('none by default', 'motion' not in SH(s, 0, 1))
s.save()
t = Story(s.path, '')
t.load()
ok('saved', SH(t, 2, 0)['motion'] == SH(s, 2, 0)['motion'])
r = error_of(lambda: withm(((0, 0), {"mode": 'x'})))
# how a shot moves
def mv(option:Any, shot:Any, m:Any=None, **k)->Any:
    s = withm(*([((0, 0), m)] if m else []), scenes_=0) if False else None
    sc = json.loads(json.dumps(scenes))
    sc[0]['shots'][0] = {**shot, **({"motion": m} if m else {})}
    s = story(scenes=sc)
    return Pictures(s, [1, 2], motion=option).movement(SH(s, 0, 0))

sp = lambda f: shot(['Anna'], 'Anna cries', f, 'speech')
na = shot(['Anna'], 'Anna cries')
th = shot(['Anna'], 'x', 'close-up', 'thought')
ok('none: nothing moves', [mv('none', x, m) for x in (sp('medium'), na) for m in (None, 'speaks', 'moves')] == ['still'] * 6)
ok(
    'speech',
    [mv('speech', x) for x in (sp('close-up'), sp('medium'), sp('full'), sp('wide'), sp('detail'), na, th)] == [
        'speaks',
        'speaks',
        'speaks',
        'still',
        'still',
        'still',
        'still'
    ],
    [mv('speech', x) for x in (sp('close-up'), sp('medium'), sp('full'), sp('wide'), sp('detail'), na, th)]
)
ok('all', [mv('all', x) for x in (sp('medium'), sp('wide'), na, th)] == ['speaks', 'moves', 'moves', 'moves'])
ok(
    'chosen',
    [mv('speech', na, 'moves'), mv('speech', sp('medium'), 'still'), mv('speech', sp('medium'), 'moves'), mv('speech', sp('wide'), 'speaks'), mv('speech', na, 'speaks')] == [
        'moves',
        'still',
        'moves',
        'speaks',
        'moves'
    ]
)
off = {**sp('medium'), "characters": ['Thomas Hale']}
ok('speaks off screen', [mv('speech', off), mv('all', off)] == ['still', 'moves'], [mv('speech', off), mv('all', off)])
gone = {**sp('medium'), "speaker": '?'}
ok('somebody else', mv('speech', gone) == 'still', mv('speech', gone))
# what the LLM writes
s = withm(((1, 0), {"text": 'My own words'}), ((0, 2), 'still'))
p = Pictures(s, [1, 2], motion='all')
llm = LLM()
write(p, llm)
last = [x for x in llm.asked if 'comes to life' in x]
ok('motion asked last, after the pictures', last == llm.asked[-len(last):] and len(last) == 1, [x[:60] for x in llm.asked])
L = last[0]
ok('starts from the picture', re.search(r'^\[\d+\] EN<', L, re.M) is not None, L[-400:])
ok('names told', 'Anna' in L)
W = SH(s, 0, 0)
ok('written', W['motion']['text'].startswith('EN<EN<') and W['motion']['source'] and (W['motion']['seed'] > 0), W['motion'])
ok('own words kept', SH(s, 1, 0)['motion']['text'] == 'My own words', SH(s, 1, 0)['motion'])
ok('still one not asked', not SH(s, 0, 2)['motion']['text'], SH(s, 0, 2)['motion'])
n0 = len(llm.asked)
write(p, llm)
ok('nothing to write again', len(llm.asked) == n0, llm.asked[n0:])
write(Pictures(s, [1, 2], motion='none'), llm)
ok('no motion, no question', len(llm.asked) == n0)
s2 = story()
q = Pictures(s2, [1, 2], motion='speech')
l2 = LLM()
write(q, l2)
ok(
    'speech: only the ones that speak',
    [bool((x.get('motion') or {}).get('text')) for sc in s2.data['scenes'] for x in sc['shots']] == [False] * 5 + [True],
    [x.get('motion') for sc in s2.data['scenes'] for x in sc['shots']]
)
p.correct('shot', W, 'Another picture')
u = [x['id'] for _, x in p.unmoved()]
ok('the picture changed: its motion is written again', u == [W['id']] and (not p.is_written()), u)
write(p, llm)
ok('it is', 'Another picture' in W['motion']['text'], W['motion'])
p.correct('motion', W, 'He bows')
p.correct('shot', W, 'Yet another')
write(p, llm)
ok('of another picture: written again, as the picture of another sheet', W['motion']['text'] == 'EN<Yet another>', W['motion'])
p.correct('motion', W, '')
write(p, llm)
ok('emptied: written again', W['motion']['text'].startswith('EN<'), W['motion'])
# what the model reads
SH(s, 2, 0)['motion'] = Story.motion('Anna nods')
X = p.motion_prompt(SH(s, 2, 0))
ok('speaker by its look', 'The kind Anna talks' in X and 'The kind Anna nods' in X and ('Anna sits' not in X) and ('mouth is closed' in X), X)
Y = p.motion_prompt(SH(s, 0, 0))
ok('narration: mouths closed', 'Nobody talks' in Y and Y.startswith(s.data['image_style']), Y)
Z = p.motion_prompt(SH(s, 0, 2))
ok('nobody seen', 'talk' not in Z, Z)
two = {**sp('medium'), "characters": ['Anna', 'Thomas Hale']}
sc = json.loads(json.dumps(scenes))
sc[0]['shots'][0] = two
s3 = story(scenes=sc)
p3 = Pictures(s3, [1, 2], motion='speech')
ok('two of them: the other listens', 'others listen' in p3.motion_prompt(SH(s3, 0, 0)), p3.motion_prompt(SH(s3, 0, 0)))
ok('nothing written: still a prompt', 'Small natural movements' in p3.motion_prompt(SH(s3, 0, 0)))
# a small model that tells the motion of the next line
people2 = [{"name": n, "gender": 'female'} for n in ('Alice', 'Bob', 'Carol')]
sc = [
    {
        "chapter": 1,
        "place": 'Shop',
        "title": '',
        "time": '',
        "mood": '',
        "shots": [{**shot([w], f'{w} sits', text=w), "picture": {"text": f'{w} sits still', "source": None, "seed": 1}} for w in ('Alice', 'Bob', 'Carol')]
    }
]

def shifted(items:Any, props:Any)->Any:
    if 'seen' not in props:
        return {k: {"kind": 'a girl', "look": 'blue'} if 'kind' in props else {"text": v + ' here'} for k, v in items.items()}
    v = list(items.values())
    return {k: {"seen": v[i], "text": v[(i + 1) % len(v)].split()[0] + ' nods'} for i, k in enumerate(items)}

s4 = story(scenes=sc, characters=people2)
p4 = Pictures(s4, [1], motion='all')
l4 = LLM(shifted)
write(p4, l4)
got = [SH(s4, 0, i)['motion']['text'] for i in range(3)]
ok('the motion of another line is asked again, alone at last', got == ['Alice nods', 'Bob nods', 'Carol nods'], got)
ok('seen is only for the LLM', not any('sits' in x for x in got))
ok('requests', 4 <= len([x for x in l4.asked if 'comes to life' in x]) <= 6, len(l4.asked))
l5 = LLM(lambda items, props: {k: {"seen": '', "text": 'Carol runs'} if 'seen' in props else {"text": v + ' here'} for k, v in items.items()})
s5 = story(scenes=sc, characters=people2)
p5 = Pictures(s5, [1], motion='all')
warns.clear()
write(p5, LLM(shifted), kinds=['character', 'place'])
write(p5, l5)
got = [SH(s5, 0, i)['motion']['text'] for i in range(3)]
ok('never right: left out, said', got[:2] == ['', ''] and got[2] == 'Carol runs' and warns, (got, warns))
k = len(l5.asked)
write(p5, l5)
ok('not asked for ever', len(l5.asked) == k, l5.asked[k:])
s6 = story(
    scenes=[
        {
            "chapter": 1,
            "place": 'Shop',
            "title": '',
            "time": '',
            "mood": '',
            "shots": [
                {
                    **shot(['March Hare'], 'x'),
                    "motion": 'The March Hare waves, the March Hare nods',
                    "picture": {"text": 'The March Hare sits', "source": None, "seed": 1}
                }
            ]
        }
    ],
    characters=[{"name": 'March Hare', "gender": 'male'}]
)
p6 = Pictures(s6, [1], motion='all')
write(p6, LLM())
x = p6.motion_prompt(SH(s6, 0, 0))
ok('one article', not re.search('the the', x, re.I) and 'The kind' in x, x)
######## a motion for a chapter

s7 = story(chapter_options={"2": {"movie_motion": 'none'}})
first, last = SH(s7, 0, 0), SH(s7, 2, 0)
moving = Pictures(s7, [1, 2], motion='all')
ok('one chapter still, the other one as the movie', moving.motion_of(s7.data['scenes'][0]) == 'all' and moving.movement(first) == 'moves' and moving.motion_of(s7.data['scenes'][2]) == 'none' and moving.movement(last) == 'still')
s7.set_option(2, 'movie_motion', 'speech')
still = Pictures(s7, [1, 2], motion='none')
ok('or the only one that moves', still.movement(first) == 'still' and still.motion_of(s7.data['scenes'][2]) == 'speech' and still.movement(last) == 'speaks', still.movement(last))
ok('nothing moves without a movie', Pictures(s7, [1, 2]).motion_of(s7.data['scenes'][2]) == 'none' and Pictures(s7, [1, 2]).movement(last) == 'still')
ok('the motion of a movie already made', still.movement(first, 'all') == 'moves' and still.movement(last, 'none') == 'still')
llm = LLM()
write(still, llm)
ok('only its text is asked', 'motion' not in first and last.get('motion', {}).get('text'), (first.get('motion'), last.get('motion')))
finish()
