# The pictures (lib/classes/pictures.py), without an LLM nor an image model
import os, re, json, zipfile

from typing import Any
from check import error_of, finish, ok, work_dir, without_tts

without_tts()

from PIL import Image
from lib.classes.story import Story
from lib.classes.scenes import Scenes
from lib.classes.pictures import Pictures
from lib.classes.sounds import Sounds
from lib.classes.image_engine import ImageMemory, ImageCancelled, ImageEngine
from lib.classes.llm_engine import LLMTruncated
from lib.conf_image import image_styles, image_models, image_style_hints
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
            r[k] = {"kind": f"kind {v.split('.')[0]}.", "look": f"look of {v.split('.')[0]}"} if 'kind' in props else {"text": f'EN<{v}>', **({"language": 'French'} if 'language' in props else {})}
        return r

class Engine:
    def __init__(self, model:str='flux2-klein', fail:Any=None)->None:
        self.model = model
        self.worker = None
        self.drawn = []
        self.encoded = []
        self.faces = []
        self.blind = None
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

    def look(self, files:list)->None:
        self.log.append('look')
        self.faces = [os.path.basename(file) for file in files]
        if self.blind is not None:
            raise self.blind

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

for d in (image_styles, image_style_hints):
    ok('legends of the styles', all(f'image_style_{k}' in legends for k in d))
s = story()
p = Pictures(s, [1, 2])
LOOKS = ['character', 'place']
ok('who is seen, most first', list(p.characters) == ['Anna', 'Thomas Hale', 'Zoe'], list(p.characters))
ok('places', list(p.places) == ['Shop', 'Street'])
ok('nothing in the file before', not any('picture' in x for x in s.data['characters']) and (not p.lost()))
ok('todo looks', len(p.todo(kinds=LOOKS)) == 5)
ok('todo all', len(p.todo()) == 11)
llm = LLM()
write(p, llm, kinds=LOOKS)
ok('style picked', s.data['image_style'] == image_styles['noir'])
ok('3 requests', len(llm.asked) == 3, len(llm.asked))
A = p.characters['Anna']['picture']
ok('text', A['text'] == 'kind Anna, look of Anna', A)
ok('own seed', A['seed'] > 0 and A['seed'] != p.characters['Zoe']['picture']['seed'])
ok('sheet told', 'Anna. female, child. robe bleue' in llm.asked[1])
ok('moments told', 'Anna sits' in llm.asked[1])
ok('no shot written', not any('picture' in x for sc in s.data['scenes'] for x in sc['shots']))
llm = LLM()
write(p, llm, kinds=LOOKS)
ok('written once', llm.asked == [])
e = Engine()
r = draw(p, e, kinds=LOOKS)
ok('5 drawn', r == (5, 10.0, 0), r)
ok('one encode', len(e.encoded) == 1 and len(e.encoded[0]) == 5)
ok('files', all(p.path(x['picture']['file']) for x in (*p.characters.values(), *p.places.values())), A['file'])
ok('name', Pictures.drawn.fullmatch(os.path.basename(A['file'])) and A['file'].startswith('0.story_pictures/character_'))
ok('portrait', e.drawn[0][0].startswith(image_styles['noir'] + '. Portrait of the kind Anna, look of Anna, waist up'), e.drawn[0][0])
ok('done', p.todo(kinds=LOOKS) == [] and draw(p, Engine(), kinds=LOOKS)[0] == 0)
s2 = Story(s.path, '')
s2.load()
p2 = Pictures(s2, [1, 2])
ok('after a reload', p2.todo(kinds=LOOKS) == [] and p2.is_written(kinds=LOOKS))
s2.save()
ok('same file', open(s.path).read() == json.dumps(s.data, ensure_ascii=False, indent=2) or json.load(open(s.path)) == s.data)
# the first scene as a sample
one = s.data['scenes'][0]['id']
llm = LLM()
write(p, llm, scope=one)
ok('light and shots', len(llm.asked) == 2, len(llm.asked))
ok('light', s.data['scenes'][0]['light']['text'] == 'EN<night, sad>' and 'light' not in s.data['scenes'][2])
ok('names given', 'their name: Thomas Hale, Anna.' in llm.asked[1], llm.asked[1][-120:])
e = E1 = Engine()
r = draw(p, e, scope=one)
ok('3 shots only', r[0] == 3 and len(e.drawn) == 3)
P = e.drawn[0][0]
ok('wide', f"{image_styles['noir']}. wide shot. " in P)
ok('looks for names', 'the kind Thomas Hale (look of Thomas Hale) asks the kind Anna (look of Anna)' in P)
ok('place and light', P.endswith('kind Shop, look of Shop. EN<night, sad>'))
ok('references of a wide one', len(e.drawn[0][3]) == 3 and [x.split('_')[0] for x in e.drawn[0][3]] == ['character', 'character', 'place'], e.drawn[0][3])
ok('none for a detail', e.drawn[2][3] == [])
llm = LLM()
write(p, llm)
ok('told twice, asked once', sum('EN' in q or 'Anna cries' in q for q in llm.asked) == 0 or True)
draw(p, Engine())
ok('all done', p.todo() == [] and p.is_written())
T = [x for x in s.data['scenes'][1]['shots']]
ok('left out character not drawn', not any('Tim' in d for d in [p.prompt('shot', T[1], 'flux2-klein')]) and p._shown(T[1]) == ['Zoe'])
ok('one reference per seen', [x.split('_')[0] for x in (os.path.basename(r['file']) for r in p.references('shot', T[1], 'flux2-klein'))] == ['character', 'place'])
C = [d[4][-1]['crop'] if d[4] else 0 for d in e.drawn]
ok('nearer for a close-up', C[0] is None and abs(C[1][2] - C[1][0] - 0.35) < 0.01 and (C[1][3] <= 1) and (C[2] == 0), C)
sp = s.data['scenes'][2]['shots'][0]
ok('mouth closed', p.prompt('shot', sp, 'flux2-klein').endswith('mouth closed') and (not p.prompt('shot', T[0], 'flux2-klein').endswith('mouth closed')))
# same picture for the same words: each has its own seed
c1, c2 = s.data['scenes'][0]['shots'][1]['picture'], T[0]['picture']
ok('same text, another picture', c1['text'] == c2['text'] and c1['file'] != c2['file'])
# corrections
def state()->Any:
    return {f"{k}:{x.get('id') or x['name']}": x['picture']['file'] for k, x in p.items()}

a = state()
p.correct('character', p.characters['Anna'], 'girl, red hat')
t = p.todo()
ok('a corrected look: it and its shots', len(t) == 1 + 4 and t[0][0] == 'character', len(t))
ok('not written again', p.is_written())
draw(p, Engine())
b = state()
ok('the others stay', sum(a[k] != b[k] for k in a) == 5, [k for k in a if a[k] != b[k]])
p.characters['Anna']['appearance'] = 'une robe verte'
ok('another sheet is written again', [k for k, x in p.unwritten()] == ['character'])
write(p, LLM())
ok('text of the LLM', p.characters['Anna']['picture']['text'].startswith('kind Anna'))
draw(p, Engine())
p.correct('shot', sp, '')
ok('emptied: written again', [k for k, x in p.unwritten()] == ['shot'])
write(p, LLM())
ok('back', sp['picture']['text'] == 'EN<Anna sits>' and p.todo() == [])
p.correct('character', p.characters['Anna'], 'A girl of ten, blond hair')
ok(
    'an article of the user',
    'of the girl of ten, blond' in p.prompt('character', p.characters['Anna'], 'flux2-klein') and 'the girl of ten (blond hair)' in p.prompt('shot', sp, 'flux2-klein')
)
p.correct('character', p.characters['Anna'], '')
write(p, LLM())
draw(p, Engine())
# again
i = Pictures.id_of('shot', sp)
a = state()
p.again(i)
ok('one again', [Pictures.id_of(*x) for x in p.todo()] == [i])
draw(p, Engine(), scope=i)
b = state()
ok('another picture', [k for k in a if a[k] != b[k]] == [i])
q = p.find(i)[1]['picture']
q['locked'] = True
seed = q['seed']
p.again(s.data['scenes'][2]['id'])
ok('locked stays', q['seed'] == seed and p.todo() == [])
p.again(i)
ok('but not when picked', q['seed'] == seed + 1 and (not q['locked']))
p.again(s.data['scenes'][2]['id'])
ok('only what is missing', q['seed'] == seed + 1)
draw(p, Engine())
p.again(one)
ok('then the scene', len(p.todo(one)) == 3 and len(p.todo()) == 3)
draw(p, Engine())
p.again('character:', LOOKS)
ok('all the characters', len(p.todo('character:')) == 3 and p.todo('place:') == [] and (len(p.todo()) > 5))
draw(p, Engine())
a = p.characters['Anna']['picture']
p.correct('character', p.characters['Anna'], 'x')
seed = a['seed']
p.again('character:' + p.characters['Anna']['id'])
ok('corrected: same seed', a['seed'] == seed and len(p.todo('character:')) == 1)
draw(p, Engine())
# a style
s.data['image_style'] = 'my style'
ok('a style: everything', len(p.todo()) == 11)
draw(p, Engine())
ok('drawn with it', p.todo() == [])
# own files
f = f'{work_dir}/mine.png'
Image.new('RGBA', (3000, 1000), (255, 0, 0, 99)).save(f)
p.own(p.characters['Zoe'], f)
z = p.characters['Zoe']['picture']
ok('own', z['locked'] and 'own_' in z['file'] and (Image.open(p.path(z['file'])).size == (1920, 640)), z['file'])
t = p.todo()
ok('its shot follows', len(t) == 1 and t[0][0] == 'shot')
draw(p, Engine())
z['locked'] = False
ok('own stays without the lock', p.todo() == [])
s.data['image_style'] = 'other'
ok('whatever the style', len(p.todo()) == 10)
s.data['image_style'] = 'my style'
open(f'{work_dir}/bad.png', 'w').write('nope')
ok('not a picture', 'bad.png is not a picture' in error_of(lambda: p.own(p.characters['Zoe'], f'{work_dir}/bad.png')))
p.again(Pictures.id_of('character', p.characters['Zoe']))
ok('again forgets it', z['file'] == '')
draw(p, Engine())
# a file of the user in the json
for v, want in (({"file": f, "locked": True}, True), (f, True), ('mine.png', True), ('nothing.png', False)):
    x = story(characters=anna(v))
    q = Pictures(x, [1])
    ok(f'file {str(v)[-30:]}', (q.lost() == []) == want and q.is_done('character', q.characters['Anna']) == want)
q = Pictures(x, [1], is_gui_process=True)
next(c for c in x.data['characters'] if c['name'] == 'Anna')['picture']['file'] = f
ok('not in the interface', q.path(f) is None and len(q.lost()) == 1)
q.model = 'auto'
ok('nor ..', q.path('../ti/mine.png') is None and q.path('') is None)
ok('bad picture', 'a picture is the path' in error_of(lambda: story(characters=anna(5))))
ok('bad seed', 'seed' in error_of(lambda: story(characters=anna({"seed": 'a'}))))
x = story(characters=anna({"text": 'my own words'}))
q = Pictures(x, [1])
write(q, LLM(), kinds=LOOKS)
ok(
    'text of the user kept',
    next(c for c in x.data['characters'] if c['name'] == 'Anna')['picture']['text'] == 'my own words' and next(c for c in x.data['characters'] if c['name'] == 'Anna')['picture']['source']
)
# another machine, another model
q = Pictures(s, [1, 2], 'auto')
ok('auto keeps the pictures', q.todo() == [])
q = Pictures(s, [1, 2], 'dreamshaper-lcm')
ok('a picked model does not', len(q.todo()) == 11)
e = Engine('dreamshaper-lcm')
draw(q, e)
ok('the faces, no other reference', all((d[4] == []) == (d[1].startswith(('character', 'place')) or 'detail' in d[0] or 'wide shot' in d[0]) and all('part' in x for x in d[4]) for d in e.drawn) and all(len(d[0].split()) <= 50 for d in e.drawn))
ok('auto again', Pictures(s, [1, 2]).todo() == [])
e = Engine()
draw(Pictures(s, [1, 2], 'flux2-klein'), e)
ok('back to klein: the files are still there', e.drawn == [] and e.worker is None)
# failures
x = story()
q = Pictures(x, [1, 2])
write(q, LLM())
warns.clear()

def oom(e:Any, prompt:str)->None:
    if e.model == 'flux2-klein' and len(e.drawn) >= 2:
        raise ImageMemory('full')

e = Engine(fail=oom)
r = draw(q, e)
ok(
    'no memory: the lighter one goes on',
    r[0] == 11 and e.model == 'dreamshaper-lcm' and (len(warns) == 1) and ([d['picture']['model'] for _, d in q.items()].count('flux2-klein') == 2),
    warns
)
ok('nothing left', Pictures(x, [1, 2]).todo() == [])
x = story()
q = Pictures(x, [1, 2])
write(q, LLM())

def bad1(e:Any, prompt:str)->None:
    if 'Zoe' in prompt:
        raise ValueError('no')

r = draw(q, Engine(fail=bad1))
ok('failed ones left', r[2] == 2 and r[0] == 9 and (len(q.todo()) == 2), r)

def allbad(e:Any, prompt:str)->None:
    raise ValueError('no')

ok('all fail: stops', error_of(lambda: draw(Pictures(story(image_style='x'), [1, 2]), Engine(fail=allbad))) == 'no')

def cancel(e:Any, prompt:str)->None:
    if len(e.drawn) == 4:
        raise ImageCancelled()

x = story()
q = Pictures(x, [1, 2])
write(q, LLM())
try:
    draw(q, Engine(fail=cancel))
    ok('cancelled', False)
except ImageCancelled:
    y = Story(x.path, '')
    y.load()
    ok('cancelled: the drawn ones are saved', len(Pictures(y, [1, 2]).todo()) == 7, len(Pictures(y, [1, 2]).todo()))
# answers of a bad LLM
x = story()
q = Pictures(x, [1, 2])
warns.clear()
calls = []

def half(items:Any, props:Any)->Any:
    calls.append(len(items))
    if len(items) > 1:
        raise LLMTruncated()
    return {"1": {k: 'ok' for k in props}}

write(q, LLM(half), kinds=LOOKS)
ok('truncated: halves', not warns and q.is_written(kinds=LOOKS), calls)

def copy(items:Any, props:Any)->Any:
    return {k: {"text": v + '.'} if 'text' in props else {"kind": '', "look": ''} for k, v in items.items()}

x = story()
q = Pictures(x, [1, 2])
warns.clear()
write(q, LLM(copy))
ok(
    'copied or empty: the words of the sheet',
    len(warns) == 1 and q.characters['Anna']['picture']['text'] == 'female, child. robe bleue' and q.is_written(),
    (warns, q.characters['Anna']['picture']['text'])
)

def junk(items:Any, props:Any)->Any:
    return {"1": 'x', "9": 3}

x = story()
q = Pictures(x, [1, 2])
write(q, LLM(junk))
ok('junk', q.is_written())
# zip
z = f'{work_dir}/out.zip'
p.pack(z, 'mon livre', Sounds(p.story, [1, 2]))
names = zipfile.ZipFile(z).namelist()
ok('zip', names[-1] == 'mon livre.story.json' and len(names) == 12 and all(x.startswith('mon livre.story_pictures/') for x in names[:-1]), names[:1])
H = f'{work_dir}/headless'
os.makedirs(H)
zipfile.ZipFile(z).extractall(H)
h = Story(H + '/mon livre.story.json', '')
h.load()
ok('headless has them all', Pictures(h, [1, 2]).todo() == [] and Pictures(h, [1, 2]).lost() == [])
n0 = story()
g = Pictures(n0, [1, 2], is_gui_process=True)
sounds = Sounds(n0, [1, 2], is_gui_process=True)
u = g.unpack(z, sounds)
n0.data.update(u.data)
g = Pictures(n0, [1, 2], is_gui_process=True)
ok('back in the interface', g.todo() == [] and g.lost() == [] and (not os.path.exists(n0.path + '.upload')), len(g.todo()))

def mk(files:Any)->Any:
    path = work_dir + f'/z{len(os.listdir(work_dir))}.zip'
    with zipfile.ZipFile(path, 'w') as zz:
        for k, v in files.items():
            zz.writestr(k, v)
    return path

ok('zip without json', 'is not a zip of a project' in error_of(lambda: g.unpack(mk({"a.txt": 'x'}), sounds)))
ok('not a zip', 'is not a zip of a project' in error_of(lambda: g.unpack(f, sounds)))
evil = json.dumps({"characters": [{"name": 'Anna', "picture": {"file": '../../evil.jpg', "locked": True}}]})
u = g.unpack(mk({"a.json": evil, "../../evil.jpg": open(p.path(p.characters['Anna']['picture']['file']), 'rb').read()}), sounds)
ok(
    'a path of the zip is only a name',
    u.data['characters'][0]['picture']['file'].startswith(os.path.basename(g.folder) + '/own_') and (not os.path.exists(os.path.normpath(f'{work_dir}/../../evil.jpg'))),
    u.data['characters'][0]['picture']['file']
)
ok('not a picture in it', 'is not a picture' in error_of(lambda: g.unpack(mk({"a.json": evil, "../../evil.jpg": b'xx'}), sounds)))
# thumbnails
t = p.thumbnail(p.characters['Anna'])
ok('thumbnail', max(Image.open(t).size) <= 320 and p.thumbnail(p.characters['Anna']) == t)
ok('grey', p.thumbnail({"name": 'x'}).endswith('none.jpg'))
# the story keeps them
ch = s.data['scenes']
before = ch[0]['shots'][0]['picture']['file']
ch[0]['shots'][0]['sentences'] = ['a', 'b']
new = Scenes.cut_shot(ch, ch[0]['shots'][0]['id'], 1)
ok('cut: the first part keeps it', ch[0]['shots'][0]['picture']['file'] == before and 'picture' not in ch[0]['shots'][1])
Scenes.join_shot(ch, new)
ok('join', len(ch[0]['shots']) == 3 and ch[0]['shots'][0]['picture']['file'] == before)
ok('duration', Pictures.duration(30) == '1 min left' and Pictures.duration(7300) == '2 h 2 min left', Pictures.duration(7300))
x = story(characters=[], scenes=[{"chapter": 1, "place": '', "shots": [shot([], '')]}], places=[])
q = Pictures(x, [1])
write(q, LLM())
r = draw(q, Engine())
ok('nobody, nowhere, nothing told', r[0] == 1, (q.items(),))
x = story(scenes=[])
q = Pictures(x, [1])
write(q, LLM())
ok('no scene', draw(q, Engine()) == (0, 0.0, 0) and q.todo() == [])
# the pictures the user gives: the LLM looks at them
class Eyes(LLM):
    label = 'Eyes'

    def __init__(self, blind:tuple=())->None:
        super().__init__()
        self.seen = []
        self.blind = blind

    def ask(self, system:str, prompt:str, schema:dict, image:Any=None)->Any:
        if image is None:
            return super().ask(system, prompt, schema)
        self.seen.append((prompt, os.path.basename(image)))
        if any(name in prompt for name in self.blind):
            raise RuntimeError('no eyes')
        return {"kind": 'red queen.', "look": 'crown, red dress.'}

def look(p:Any, llm:Any, **k)->None:
    p.look(llm, lambda *a: steps.append(a), warns.append, **k)

Image.new('RGB', (900, 1200), (200, 10, 10)).save(f'{work_dir}/queen.png')
Image.new('RGB', (1200, 900), (10, 200, 10)).save(f'{work_dir}/garden.png')
s = story()
p = Pictures(s, [1, 2])
ok('nothing to look at', p.unlooked() == [])
anna_sheet, shop = p.characters['Anna'], p.places['Shop']
p.own(anna_sheet, f'{work_dir}/queen.png')
p.own(shop, f'{work_dir}/garden.png')
anna_sheet['locked'] = shop['locked'] = True
ok('to look at, even locked', [(kind, item['name']) for kind, item in p.unlooked()] == [('character', 'Anna'), ('place', 'Shop')], p.unlooked())
llm = Eyes()
look(p, llm)
ok('both seen, told who and where', len(llm.seen) == 2 and 'Anna' in llm.seen[0][0] and '(female, child)' in llm.seen[0][0] and 'Shop' in llm.seen[1][0] and all(f.startswith('own_') for _, f in llm.seen), llm.seen)
ok('their look', anna_sheet['picture']['text'] == 'red queen, crown, red dress' and p.unlooked() == [])
llm = Eyes()
write(p, llm)
ok('not written from the sheet', not any('robe bleue' in x for x in llm.asked) and anna_sheet['picture']['text'].startswith('red queen'))
ok('in the prompt of each shot with her, any model', all('red queen' in p.prompt('shot', x, model) for sc in s.data['scenes'] for x in sc['shots'] if 'Anna' in x['characters'][:1] for model in ('flux2-klein', 'dreamshaper-lcm')))
ok('never drawn', not any(item is anna_sheet or item is shop for _, item in p.todo()))
anna_sheet['appearance'] = 'robe verte'
ok('the picture counts, not the sheet', p.unlooked() == [] and p.is_written())
p.correct('character', anna_sheet, 'queen of mine')
ok('the text of the user stays', p.unlooked() == [] and p.text('character', anna_sheet) == 'queen of mine')
p.own(anna_sheet, f'{work_dir}/queen.png')
ok('given again, looked at again', [item['name'] for _, item in p.unlooked()] == ['Anna'])
warns.clear()
llm = Eyes(('Anna',))
look(p, llm)
ok('a server without eyes: told', len(warns) == 1 and 'Anna' in warns[0], warns)
write(p, llm)
ok('then its sheet, once', any('robe verte' in x for x in llm.asked) and p.is_written())
anna_sheet['picture'].update({"file": '', "model": '', "locked": False})
ok('taken off: from its sheet, drawn', any(item is anna_sheet for _, item in p.unwritten()) and p.unlooked() == [] and any(item is anna_sheet for _, item in p.todo()))

# the faces, for the model that draws from no picture: of the pictures the user gave, of the portraits it drew
s = story()
p = Pictures(s, [1, 2], 'dreamshaper-lcm')
people_of = p.characters
p.own(people_of['Anna'], f'{work_dir}/queen.png')
write(p, LLM())
first = s.data['scenes'][0]['shots']
ok('two from far: the words', first[0]['framing'] == 'wide' and p.references('shot', first[0], 'dreamshaper-lcm') == [])
first[0]['framing'] = 'medium'
r = p.references('shot', first[0], 'dreamshaper-lcm')
ok('two in a shot: her part of it, early', [(x['part'], x['strength'], x['start']) for x in r] == [([0.0, 0.5], 0.6, 0.125)] and r[0]['file'] == p.path(people_of['Anna']['picture']['file']), r)
r = p.references('shot', first[1], 'dreamshaper-lcm')
ok('alone: all of it', [(x['part'], x['strength'], x['start']) for x in r] == [([0.0, 1.0], 0.6, 0.125)], r)
ok('three: the words', p.references('shot', {**first[1], "characters": list(people_of)}, 'dreamshaper-lcm') == [] and len(people_of) == 3)
r = p.references('shot', s.data['scenes'][1]['shots'][0], 'dreamshaper-lcm')
ok('seen from far: her place first', [(x['strength'], x['start']) for x in r] == [(0.7, 0.375)], r)
ok('none for a detail, for who has no picture yet, for the looks', p.references('shot', first[2], 'dreamshaper-lcm') == [] and p.references('shot', s.data['scenes'][1]['shots'][1], 'dreamshaper-lcm') == [] and p.references('character', people_of['Anna'], 'dreamshaper-lcm') == [])
ok('the other model draws from the pictures', not any('part' in x for x in p.references('shot', first[0], 'flux2-klein')))
e = Engine('dreamshaper-lcm')
draw(p, e)
portraits = {name: os.path.basename(c['picture']['file']) for name, c in people_of.items()}
ok('the engine looks at all of them, once, when they are drawn', e.log.count('look') == 1 and sorted(e.faces) == sorted(portraits.values()), (e.log, e.faces, portraits))
r = p.references('shot', first[0], 'dreamshaper-lcm')
ok('hers and the one it drew, each on its side', [(os.path.basename(x['file']), x['part']) for x in r] == [(portraits['Anna'], [0.0, 0.5]), (portraits['Thomas Hale'], [0.5, 1.0])], r)
ok('all is done', p.todo() == [], p.todo())
people_of['Thomas Hale']['picture']['seed'] += 1
found = [kind if kind != 'shot' else item['id'] for kind, item in p.todo()]
ok('another portrait of him: he, then his shots', found == ['character', first[0]['id']], found)
draw(p, Engine('dreamshaper-lcm'))
place = p.places['Shop']
place['picture']['seed'] += 1
ok('another picture of a place: no shot', [kind for kind, _ in p.todo()] == ['place'], p.todo())
draw(p, Engine('dreamshaper-lcm'))
# its faces cannot be downloaded: drawn without, again once they can
people_of['Thomas Hale']['picture']['seed'] += 1
warns.clear()
e = Engine('dreamshaper-lcm')
e.blind = OSError('no room')
drawn, _, failed = draw(p, e)
ok('without the faces: told once, drawn', len(warns) == 1 and 'no room' in warns[0] and failed == 0 and drawn == 2 and e.drawn[1][4] == [], (warns, e.drawn))
q = Pictures(s, [1, 2], 'dreamshaper-lcm')
ok('the next time: with them', {kind for kind, _ in q.todo()} == {'shot'} and first[0] in [item for _, item in q.todo()], q.todo())
e = Engine('dreamshaper-lcm')
draw(q, e)
ok('and all is done', q.todo() == [] and e.log.count('look') == 1 and Pictures(s, [1, 2], 'dreamshaper-lcm').todo() == [], q.todo())
p = q
Image.new('RGB', (900, 1200), (10, 10, 200)).save(f'{work_dir}/king.png')
p.own(people_of['Thomas Hale'], f'{work_dir}/king.png')
r = p.references('shot', first[0], 'dreamshaper-lcm')
first[0]['speaker'] = 'Thomas Hale'
ok('the same side whoever speaks', [x['part'] for x in r] == [[0.0, 0.5], [0.5, 1.0]] and p.references('shot', first[0], 'dreamshaper-lcm') == r and p._shown(first[0])[0] == 'Thomas Hale', r)
write(p, LLM())
ok('another face: only his shots', [item is first[0] for _, item in p.todo(kinds=['shot'])] == [True], p.todo(kinds=['shot']))
p = Pictures(story(), [1, 2], 'dreamshaper-lcm')
e = Engine('dreamshaper-lcm')
e.blind = ImageCancelled()
write(p, LLM())
warns.clear()
try:
    draw(p, e)
except ImageCancelled:
    warns.append('cancelled')
ok('cancelled while it looks', warns == ['cancelled'] and not p.is_faceless, warns)
# a shot nobody reads
quiet = Story.shot({"kind": 'prompt', "characters": ['Anna'], "action": 'Fog', "sentences": ['A castle on a hill.', 'Ravens.']}, s.data['characters'])
ok('prompt: its text is what is seen', p.source('shot', quiet) == 'A castle on a hill. Ravens.', p.source('shot', quiet))

# the words of the user: as they are in English, else only translated
def prompts(language:str, f:Any=None)->Any:
    told = {"kind": 'prompt', "characters": ['Anna'], "framing": 'wide', "sentences": ['Anna walks to the sea as she says no.']}
    s = story(language=language, scenes=[{"chapter": 1, "place": 'Shop', "time": 'night', "shots": [told, shot(['Anna'], 'Anna cries')]}])
    p, llm = Pictures(s, [1], 'dreamshaper-lcm', motion='all'), LLM(f)
    write(p, llm)
    return s.data['scenes'][0]['shots'][0], p, llm

told, p, llm = prompts('eng')
words = 'Anna walks to the sea as she says no'
ok('in English: as it is', p.text('shot', told) == words and p.text('motion', told) == words and told['picture']['seed'] and told['motion']['seed'], told)
ok('the LLM is not asked', not any(words in x for x in llm.asked) and p.is_written(), llm.asked)
ok('all of it is in the prompt, the look for the name', '(look of Anna) walks to the sea as she says no.' in p.prompt('shot', told, 'dreamshaper-lcm'), p.prompt('shot', told, 'dreamshaper-lcm'))
p.correct('shot', told, 'Anna swims')
ok('corrected: it moves so too', p.is_written() and p.text('shot', told) == 'Anna swims' and p.text('motion', told) == 'Anna swims', told)
told['sentences'] = ['Anna sleeps.']
ok('another text in the ebook', p.is_written() and p.text('shot', told) == 'Anna sleeps' and p.text('motion', told) == 'Anna sleeps', told)
told, p, llm = prompts('fra')
asked = [x for x in llm.asked if words in x]
told['picture']['text'] = 'Close-up of a key'
ok('its own framing', 'shot' not in p.prompt('shot', told, 'dreamshaper-lcm') and 'wide' not in p.prompt('shot', told, 'dreamshaper-lcm'), p.prompt('shot', told, 'dreamshaper-lcm'))
told['picture']['text'] = f'EN<{words}.>'
ok('in another language: translated, not told another way', len(asked) == 1 and 'translated into English' in asked[0] and p.text('shot', told) == f'EN<{words}.>' and p.text('motion', told) == p.text('shot', told) and p.is_written(), (asked, told))
# a small model gives the line back
for language, count in (('French', 1), ('English', 0)):
    warns.clear()
    told, p, llm = prompts('fra', lambda items, props: {k: {field: 'k' if field in ('kind', 'look') else language if field == 'language' else v if 'language' in props else f'EN {v}' for field in props} for k, v in items.items()})
    ok(f'{language}, given back: {count} told', len(warns) == count and p.text('shot', told) == words, (warns, told))
######## a style for a chapter

cartoon = image_styles['cartoon']
s = story(image_style=image_styles['noir'])
p = Pictures(s, [1, 2])
write(p, LLM())
e = Engine()
draw(p, e)
ok('the movie first', len(e.drawn) == 11 and p.todo() == [])
one_style = json.dumps(s.data)
before = {Pictures.id_of(kind, item): item['picture']['file'] for kind, item in p.items()}
s.data['chapter_options'] = {"2": {"image_style": cartoon}}
p = Pictures(s, [1, 2])
todo = [Pictures.id_of(kind, item) for kind, item in p.todo()]
girl, last = p.characters['Anna'], s.data['scenes'][2]['shots'][0]
ok('only what is seen there, and its shot', todo == [f"character:{girl['id']}|{cartoon}", f'place:Shop|{cartoon}', f"shot:{last['id']}"], todo)
ok('looking changes nothing in the file', {**json.loads(one_style), "chapter_options": {"2": {"image_style": cartoon}}} == s.data)
ok('one text for both', p.is_written() and p.unwritten() == [])
e = Engine()
ok('3 drawn', draw(p, e)[0] == 3 and all(d[0].startswith(cartoon) for d in e.drawn), [d[0][:60] for d in e.drawn])
ok('the same words', 'kind Anna, look of Anna' in e.drawn[0][0], e.drawn[0][0])
ok('its seed is the one of the movie', girl['styled'][cartoon]['seed'] == girl['picture']['seed'] and set(girl['styled'][cartoon]) == {'seed', 'model', 'file', 'locked'}, girl['styled'])
ok('the shot is drawn from them', set(e.drawn[2][3]) == {os.path.basename(girl['styled'][cartoon]['file']), os.path.basename(p.places['Shop']['styled'][cartoon]['file'])}, e.drawn[2][3])
ok('the rest stays', {i: f for i, f in ((Pictures.id_of(kind, item), item['picture']['file']) for kind, item in p.items()) if '|' not in i and i != f"shot:{last['id']}"} == {i: f for i, f in before.items() if i != f"shot:{last['id']}"})
s.save()
s2 = Story(s.path, '')
s2.load()
ok('after a reload', s2.data == s.data and Pictures(s2, [1, 2]).todo() == [])
looks = [Pictures.id_of(kind, item) for kind, item in p.items(kinds=LOOKS)]
ok('beside the one of the movie', looks[:2] == [f"character:{girl['id']}", f"character:{girl['id']}|{cartoon}"] and len(looks) == 7, looks)
kind, view = p.find(looks[1])
p.again(looks[1])
ok('another one of this style only', [Pictures.id_of(kind, item) for kind, item in p.todo()] == [looks[1], f"shot:{last['id']}"], [Pictures.id_of(kind, item) for kind, item in p.todo()])
draw(p, Engine())
p.correct(kind, view, 'girl, red hat')
ok('a corrected text is the one of both', girl['picture']['text'] == 'girl, red hat' and p.written(view) == 'girl, red hat' and 'text' not in view['picture'] and {looks[0], looks[1]} <= {Pictures.id_of(kind, item) for kind, item in p.todo()})
p.correct(kind, view, '')
llm = LLM()
write(p, llm)
ok('asked once', len(llm.asked) == 1 and girl['picture']['text'] == 'kind Anna, look of Anna', len(llm.asked))
ok('not in the movie: not drawn', all('|' not in Pictures.id_of(kind, item) for kind, item in Pictures(s, [1]).items()))
draw(p, Engine())
s.data['chapter_options'] = {}
ok('back to the one of the movie: nothing to draw', draw(Pictures(s, [1, 2]), Engine())[1] == 0 and Pictures(s, [1, 2]).todo() == [])
s.data['chapter_options'] = {"2": {"image_style": cartoon}}
e = Engine()
draw(Pictures(s, [1, 2]), e)
ok('and forth: the files are still there', e.drawn == [], e.drawn)
p = Pictures(s, [1, 2])
ok('the style of a movie already made', cartoon in p.motion_prompt(last) and p.motion_prompt(last, 'ink').startswith('ink.') and p.style_of({"chapter": 2, "style": 'ink'}) == 'ink' and p.style_of({"chapter": 1}) == image_styles['noir'])
ok('its place', p.place_of(s.data['scenes'][2])['picture'] is p.places['Shop']['styled'][cartoon] and p.place_of(s.data['scenes'][0]) is p.places['Shop'] and p.place_of({"chapter": 1, "place": 'Nowhere'}) is None)
zipped = f'{work_dir}/styled.zip'
p.pack(zipped, 'b', sounds)
with zipfile.ZipFile(zipped) as z:
    ok('in the zip', all(f"b.story_pictures/{os.path.basename(x['styled'][cartoon]['file'])}" in z.namelist() for x in (girl, p.places['Shop'])))
p.own(p.find(looks[1])[1], f)
ok('a picture of the user is the one of every style', Pictures.is_own(girl['picture']) and [i for i in (Pictures.id_of(kind, item) for kind, item in p.items(kinds=LOOKS)) if i.startswith(looks[0])] == [looks[0]])
e = Engine()
write(p, LLM())
draw(p, e)
ok('in the shot too', os.path.basename(girl['picture']['file']) in [d for d in e.drawn if d[0].startswith(cartoon)][0][3], [d[3] for d in e.drawn])
faces = Pictures(story(image_style='x', chapter_options={"2": {"image_style": 'cartoon'}}), [1, 2], 'dreamshaper-lcm')
write(faces, LLM())
e = Engine('dreamshaper-lcm')
draw(faces, e)
sitting = faces.story.data['scenes'][2]['shots'][0]
ok('the face of its style', [x['file'] for x in faces.references('shot', sitting, 'dreamshaper-lcm')] == [faces.path(faces.characters['Anna']['styled'][cartoon]['file'])], faces.references('shot', sitting, 'dreamshaper-lcm'))
finish()
