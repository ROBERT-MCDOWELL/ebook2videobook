# Who reads what (lib/classes/voices.py), without an LLM nor a TTS engine
import os, json, time, shutil

from typing import Any
from check import error_of, finish, ok, work_dir, without_tts

without_tts()

from lib import conf
from lib.conf_models import default_engine_settings

# a library of its own, voices/ is empty before the first conversion: voices XTTS knows and others of each age and gender, two
# recorded in french, one of the english ones spoken in it
conf.voices_dir = f'{work_dir}/voices'
xtts_names = sorted(default_engine_settings['xtts']['voices'])
library = {"eng/adult/male": ['KumarDahl', 'AaronDreschner'], "eng/adult/female": ['ClaribelDervla'], "eng/child/female": ['DaisyStudious'], "fra/adult/female": ['Beatrice', 'GaelleMonfort', 'ClaribelDervla']}
others = [name for name in xtts_names if not any(name in names for names in library.values())]
for i, folder in enumerate(f'eng/{age}/{gender}' for age in ('child', 'teen', 'adult', 'elder') for gender in ('female', 'male')):
    library[folder] = [*library.get(folder, []), *others[i * 5:i * 5 + 5], *(f'Reader{i}{n}' for n in range(5))]
for folder, names in library.items():
    os.makedirs(f'{conf.voices_dir}/{folder}')
    for name in names:
        with open(f'{conf.voices_dir}/{folder}/{name}.wav', 'wb') as f:
            f.write(b'RIFF')
# what the list of an english ebook offers
count = sum(len(names) for folder, names in library.items() if folder.startswith('eng'))

from lib.classes.story import Story
from lib.classes.scenes import Scenes
from lib.classes.voices import Voices

# the voices without any LLM nor TTS engine: python t_voices.py

people = [
    {"name": 'Alice', "aliases": ['Al'], "gender": 'female', "age": 'child', "mentions": 9},
    {"name": 'Bob', "gender": 'male', "age": 'elderly', "mentions": 5},
    {"name": 'Zoe', "gender": 'female', "age": 'young adult'},
    {"name": 'It', "gender": 'other'},
    {"name": 'Tim', "gender": 'male', "keep": False}
]

def shot(speaker:Any, text:str, spoken:str='', kind:str='')->Any:
    return {"kind": kind or ('speech' if speaker else 'narration'), "speaker": speaker, "spoken": spoken, "sentences": text if isinstance(text, list) else [text]}

shots = [
    shot('', 'It was cold.'),
    shot('Alice', ['“No,” said Alice, “I won’t go there, never!”'], 'No I won’t go there, never'),
    shot('Bob', '“Come here now, all of you, and hurry up!”'),
    shot('?', '“Hurrah!” they cried.', 'Hurrah'),
    shot('Zoe', 'Why me?', kind='thought'),
    shot('Tim', '“Hi,” Tim said.', 'Hi'),
    shot('It', '“Hiss.”')
]

def story(chars:Any=people, shots:Any=shots, **k)->Any:
    path = f'{work_dir}/{len(os.listdir(work_dir))}.json'
    json.dump({"title": 'T', "characters": chars, "scenes": [{"chapter": 1, "place": 'P', "shots": shots}], **k}, open(path, 'w'))
    s = Story(path, '')
    s.load()
    return s

def files(v:Any)->Any:
    return {e['name']: e['file'] for e in v.story.data['voices']}

# the voice of the audiobook
KD = f'{conf.voices_dir}/eng/adult/male/KumarDahl.wav'
s = story()
v = Voices(s, 'eng', KD)
lost = v.cast()
f = files(v)
ok('who speaks', [x['name'] for x in v.speakers()] == ['', 'Bob', 'Alice', 'Zoe', 'It', '?'], [x['name'] for x in v.speakers()])
ok('shots counted', {x['name']: x['shots'] for x in v.speakers()} == {"": 2, "Bob": 1, "Alice": 1, "Zoe": 1, "It": 1, "?": 1})
ok(
    'age and gender',
    f['Alice'].startswith('eng/child/female/') and f['Bob'].startswith('eng/elder/male/') and f['Zoe'].startswith('eng/adult/female/') and f['It'].startswith(
        'eng/adult/'
    ),
    f
)
ok('off voice and somebody keep the one of the audiobook', f[''] == '' and f['?'] == '' and (not lost))
ok('no Tim', 'Tim' not in f)
ok('all different', len(set(x for x in f.values() if x)) == 4)
ok('xtts speakers first', f['Bob'].split('/')[-1][:-4] in xtts_names, f['Bob'])
s.save()
a = open(s.path).read()
s2 = Story(s.path, '')
s2.load()
v2 = Voices(s2, 'eng', KD)
v2.cast()
s2.save()
ok('stable', open(s.path).read() == a)
# another sheet
s2.data['characters'][0]['age'] = 'elderly'
v2 = Voices(s2, 'eng', KD)
v2.cast()
g = files(v2)
ok(
    'another age another voice',
    g['Alice'].startswith('eng/elder/female/') and {k: x for k, x in g.items() if k != 'Alice'} == {k: x for k, x in f.items() if k != 'Alice'},
    g['Alice']
)
s2.data['voices'][[e['name'] for e in s2.data['voices']].index('Alice')]['locked'] = True
s2.data['characters'][0]['gender'] = 'male'
v2 = Voices(s2, 'eng', KD)
v2.cast()
ok('locked stays', files(v2)['Alice'] == g['Alice'])
v2.cast(True)
h = files(v2)
ok('again: others, not the locked one', h['Alice'] == g['Alice'] and all(h[k] != g[k] for k in ('Bob', 'Zoe', 'It')) and (h[''] == '') and (h['?'] == ''), h)
seen = []
for _ in range(6):
    v2.cast('Bob')
    seen.append(files(v2)['Bob'])
ok('again for one: a new one each time', len(set(seen)) == 6 and all(x.startswith('eng/elder/male') for x in seen))
v2.cast('Alice')
ok('again for the locked one: another one, not locked anymore', files(v2)['Alice'] != g['Alice'] and not v2.entry('Alice')['locked'], v2.entry('Alice'))
v2.cast('?')
ok('again for somebody else', files(v2)['?'] != '', files(v2)['?'])
v2.cast()
ok('and it stays', files(v2)['?'] != '')
s3 = story()
v3 = Voices(s3, 'eng', KD)
v3.cast()
z = files(v3)['Zoe']
s3.data['characters'][2]['age'] = 'adult'
v3 = Voices(s3, 'eng', KD)
v3.cast()
ok('young adult to adult: the same voice', files(v3)['Zoe'] == z)
# rename, gone
s2.rename({"Bob": 'Robert', "Zoe": None})
ok('the voices follow the names', 'Robert' in files(v2) and 'Zoe' not in files(v2) and ('Bob' not in files(v2)))
# teller
t = [{**c, "narrator": c['name'] == 'Zoe'} for c in people]
v = Voices(story(t), 'eng', KD)
v.cast()
f = files(v)
ok('the teller is the off voice', f[''].startswith('eng/adult/female/') and 'Zoe' not in f, f[''])
v = Voices(story(t), 'eng', KD, True)
v.cast()
ok('unless a voice was given', files(v)[''] == '')
s = story(t, voices=[{"name": '', "file": f[''], "sheet": 'female, young adult'}])
v = Voices(s, 'eng', KD, True)
v.cast()
ok('given later: the picked one goes', files(v)[''] == '')
s = story(t, voices=[{"name": '', "file": f['']}])
v = Voices(s, 'eng', KD, True)
v.cast()
ok('given in the file: it stays', files(v)[''] == f[''])
u = [{**c, "narrator": c['name'] == 'It'} for c in people]
v = Voices(story(u), 'eng', KD)
v.cast()
ok('a teller of no known gender: the audiobook voice', files(v)[''] == '')
# by hand
wav = f'{work_dir}/mine.wav'
shutil.copy(KD, wav)
s = story(
    voices=[
        {"name": 'al', "file": 'mine.wav'},
        {"name": 'Bob', "file": wav, "locked": True},
        {"name": 'Zoe', "file": 'eng\\child\\male\\' + os.listdir(conf.voices_dir + '/eng/child/male')[0]}
    ]
)
v = Voices(s, 'eng', KD)
lost = v.cast()
f = files(v)
ok('by hand: beside the file, a full path, windows slashes', f['Alice'] == wav and f['Bob'] == wav and f['Zoe'].startswith('eng/child/male/') and (not lost), (f, lost))
v = Voices(
    story(
        voices=[
            {"name": 'Bob', "file": wav, "locked": True},
            {"name": 'Zoe', "file": '../../../etc/passwd'},
            {"name": 'Alice', "file": conf.voices_dir + '/__sessions/voice-other/eng/x.wav'}
        ]
    ),
    'eng',
    KD,
    is_gui_process=True
)
lost = v.cast()
ok('interface: no other file of the server', len(lost) == 3 and all(x.startswith('eng/') for k, x in files(v).items() if k in ('Bob', 'Zoe', 'Alice')), (lost, files(v)))
vd = os.path.join(conf.voices_dir, '__sessions', 'voice-tv', 'eng')
os.makedirs(vd, exist_ok=True)
shutil.copy(KD, vd + '/My_voice.wav')
v = Voices(story(voices=[{"name": 'Bob', "file": vd + '/My_voice.wav', "locked": True}]), 'eng', KD, voice_dir=vd, is_gui_process=True)
lost = v.cast()
c = v.choices()
ok(
    'interface: the uploaded voices',
    not lost and files(v)['Bob'] == '__sessions/voice-tv/eng/My_voice.wav' and (c[0] == ('My_voice', '__sessions/voice-tv/eng/My_voice.wav')) and (len(c) == 1 + count),
    c[:2]
)
ok('labels', any(l == 'ClaribelDervla (female, adult)' for l, _ in c))
shutil.rmtree(os.path.dirname(vd))
ok('unknown name told', 'Zorro' in error_of(lambda: story(voices=[{"name": 'Zorro', "file": 'x'}])), error_of(lambda: story(voices=[{"name": 'Zorro', "file": 'x'}])))
ok('no name told', 'voices[0]' in error_of(lambda: story(voices=[{"file": 'x'}])), error_of(lambda: story(voices=[{"file": 'x'}])))
ok('flag told', 'narrate_speeches' in error_of(lambda: story(narrate_speeches='yes')))
ok('twice: the first one', [e['file'] for e in story(voices=[{"name": 'Bob', "file": 'a'}, {"name": 'Bob', "file": 'b'}]).data['voices']] == ['a'])
ok('gone: told and replaced', Voices(story(voices=[{"name": 'Bob', "file": 'eng/elder/male/Nobody.wav', "locked": True}]), 'eng', KD).cast()[0]['locked'] is True)
# french
v = Voices(story(), 'fra', KD)
v.cast()
f = files(v)
ok('french: native ones first for adults', f['Zoe'] in ('fra/adult/female/Beatrice.wav', 'fra/adult/female/GaelleMonfort.wav') and '/child/female/' in f['Alice'], f)
v = Voices(story(voices=[{"name": 'Zoe', "file": 'eng/adult/female/ClaribelDervla.wav'}]), 'fra', KD)
v.cast()
ok('the one XTTS spoke in french already', files(v)['Zoe'] == 'fra/adult/female/ClaribelDervla.wav', files(v)['Zoe'])
v = Voices(story(voices=[{"name": 'Zoe', "file": 'fra/adult/female/ClaribelDervla.wav'}]), 'deu', KD)
v.cast()
ok('and back in another language', files(v)['Zoe'] == 'eng/adult/female/ClaribelDervla.wav', files(v)['Zoe'])
v = Voices(story(), 'swe', KD)
v.cast()
ok('a language without voices: english ones', all(x.startswith('eng/') for k, x in files(v).items() if k not in ('', '?')))
t0 = time.time()
Voices(story(), 'fra', KD)
ok('fast', time.time() - t0 < 0.15, round(time.time() - t0, 3))
lib = Voices.read_library
Voices.read_library = staticmethod(lambda l: {k: x for k, x in lib(l).items() if x['gender'] == 'female' and x['name'] in ('ClaribelDervla', 'DaisyStudious')})
many = [{"name": f'W{i}', "gender": 'female', "age": 'adult'} for i in range(3)] + [{"name": 'Bob', "gender": 'male'}]
v = Voices(story(many, [shot(c['name'], '“Hello there.”') for c in many]), 'eng', KD)
v.cast()
f = files(v)
ok('few voices: twice the same, never another gender', len({f['W0'], f['W1']}) == 2 and f['W2'] in (f['W0'], f['W1']) and (f['Bob'] == ''), f)
Voices.read_library = staticmethod(lib)
# tags
P = {"Alice": './voices/a.wav', "Bob": './voices/b.wav', "Zoe": './voices/z.wav'}

def tagged(shots:Any, sentences:Any=None, paths:Any=P, **k)->Any:
    s = story(shots=shots, **k)
    texts = [t for x in shots for t in x['sentences']]
    sc = Scenes(s, [{"keep": True, "sentences": sentences or texts}])
    v = Voices(s, 'eng', KD)
    r = v.tag(sentences or texts, sc.speeches(0), paths)
    back = [Voices.untag(x, ' '.join(texts)) for x in r]
    ok('  untag gives it back', back == (sentences or texts), (back, sentences or texts)) if back != (sentences or texts) else None
    return r

r = tagged(shots)
ok('speech interrupted', r[1] == '[voice:./voices/a.wav]“No,”[/voice] said Alice, [voice:./voices/a.wav]“I won’t go there, never!”[/voice]', r[1])
ok(
    'all of it, narration, somebody, kept out',
    r[0] == 'It was cold.' and r[2] == '[voice:./voices/b.wav]“Come here now, all of you, and hurry up!”[/voice]' and (r[3] == '“Hurrah!” they cried.') and (r[5] == '“Hi,” Tim said.') and (r[4] == '[voice:./voices/z.wav]Why me?[/voice]') and (r[6] == '“Hiss.”'),
    r
)
r = tagged(shots, narrate_speeches=False)
ok(
    'narrator quiet in speeches',
    r[1] == '[voice:./voices/a.wav]“No,”[/voice] [prompt:0.00]said Alice,[/prompt] [voice:./voices/a.wav]“I won’t go there, never!”[/voice]' and r[3] == '“Hurrah!” [prompt:0.00]they cried.[/prompt]' and (r[0] == 'It was cold.'),
    r
)
one = [' '.join(t for x in shots[:3] for t in x['sentences'])]
r = tagged(shots[:3], one)
ok(
    'one sentence over three shots',
    r[0].startswith('It was cold. [voice:./voices/a.wav]“No,”[/voice] said Alice, [') and r[0].endswith('hurry up!”[/voice]') and (r[0].count('[/voice]') == 3),
    r[0]
)
long = [shot('Alice', ['“One two three.', 'Four five six.', 'Seven eight,” she said.'], 'One two three. Four five six. Seven eight')]
r = tagged(long)
ok('closed in each sentence', all(x.count('[voice:') == x.count('[/voice]') == 1 for x in r) and r[2].endswith('eight,”[/voice] she said.'), r)
r = tagged([shot('Alice', ['« Non », dit Alice. « Jamais ! »'], 'Non Jamais')])
ok('french quotes', r[0] == '[voice:./voices/a.wav]« Non »,[/voice] dit Alice. [voice:./voices/a.wav]« Jamais ! »[/voice]', r[0])
r = tagged([shot('Alice', ['「いや」とアリスは言った。'], 'いや')])
ok('japanese', r[0] == '[voice:./voices/a.wav]「いや」[/voice]とアリスは言った。', r[0])
r = tagged([shot('Alice', ['Straße, sagte sie.'], 'Straße')])
ok('ß', r[0] == '[voice:./voices/a.wav]Straße,[/voice] sagte sie.', r[0])
r = tagged([shot('Alice', ['“Wait”, she said. “Go!”'], 'Wait Go')], ['“Wait”, she said. [pause] “Go![break]”'])
ok('break and pause stay', r[0] == '[voice:./voices/a.wav]“Wait”,[/voice] she said. [pause] [voice:./voices/a.wav]“Go![break]”[/voice]', r[0])
r = tagged([shot('Alice', ['Wait, she said, and sat down.[pause] “Go!”[pause]'], 'Wait Go')], narrate_speeches=False)
ok(
    'a pause is not silenced',
    r[0] == '[voice:./voices/a.wav]Wait,[/voice] [prompt:0.00]she said, and sat down.[/prompt][pause] [voice:./voices/a.wav]“Go!”[/voice][pause]',
    r[0]
)
own = ['[voice:/me/x.wav]“Hi there”', 'and you[/voice] all.', '“Bye.”']
s = story(shots=[shot('Alice', ['“Hi there” and you all.', '“Bye.”'])])
sc = Scenes(s, [{"keep": True, "sentences": own}])
r = Voices(s, 'eng', KD).tag(own, sc.speeches(0), P)
ok('the tags of the ebook stay alone', r[:2] == own[:2] and r[2] == '[voice:./voices/a.wav]“Bye.”[/voice]', r)
ok(
    'untag leaves them',
    Voices.untag(own[0] + own[1], own[0] + own[1]) == own[0] + own[1] and Voices.untag('[voice:./me.wav]a[/voice] b', '[voice:./me.wav]a[/voice] b') == '[voice:./me.wav]a[/voice] b' and (Voices.untag(
        '[voice:/a.wav]a[/voice] b',
        'a b'
    ) == '[voice:/a.wav]a[/voice] b')
)
# what nobody reads
quiet = [{**shot('Alice', '“Go!” she said.', 'Go'), "id": 'a'}, {"id": 'b', "kind": 'prompt', "sentences": ['A castle in the fog.', 'Nobody there.'], "seconds": 6}, shot('', 'It rained.')]
r = tagged(quiet)
ok('prompt shot: its seconds once', r[1:] == ['[prompt:6.00]A castle in the fog.[/prompt]', '[prompt:0.00]Nobody there.[/prompt]', 'It rained.'], r)
r = tagged(quiet, [' '.join(t for x in quiet for t in x['sentences'])])
ok('prompt shot inside a sentence', r[0] == '[voice:./voices/a.wav]“Go!”[/voice] she said. [prompt:6.00]A castle in the fog. Nobody there.[/prompt] It rained.', r[0])
r = tagged(quiet, narrate=False)
ok('only the characters', r[0] == '[voice:./voices/a.wav]“Go!”[/voice] [prompt:0.00]she said.[/prompt]' and r[3] == '[prompt:4.00]It rained.[/prompt]', r)
own = ['A [voice:/me/x.wav]castle', 'in[/voice] the fog.']
s = story(shots=[{"kind": 'prompt', "sentences": ['A castle in the fog.'], "seconds": 5}])
v = Voices(s, 'eng', KD)
r = v.tag(own, Scenes(s, [{"keep": True, "sentences": own}]).speeches(0), P)
ok('prompt, with a voice of the ebook in it', r == ['[prompt:5.00]A [/prompt][voice:/me/x.wav][prompt:0.00]castle[/prompt]', '[prompt:0.00]in[/prompt][/voice][prompt:0.00] the fog.[/prompt]'], r)
ok('untag leaves the voice', [Voices.untag(x, ' '.join(own)) for x in r] == own, [Voices.untag(x, ' '.join(own)) for x in r])
ok('nobody speaks in it', [(x['name'], x['shots']) for x in v.speakers()] == [('', 0)], v.speakers())
ok(
    'the prompt and the built-in voice of the ebook stay, the former ones of e2v go',
    Voices.untag('[prompt:5]a[/prompt] [voice:none]b[/voice]', '[prompt:5]a[/prompt] [voice:none]b[/voice]') == '[prompt:5]a[/prompt] [voice:none]b[/voice]'
    and Voices.untag('Yes, [voice:none]he said.[/voice] [mute:0.00]She left.[/mute]', 'Yes, he said. She left.') == 'Yes, he said. She left.'
)
# the prompts of the ebook
own = ['He left. [prompt:5]A castle in the fog.[/prompt]', '[prompt:0]Nobody there.[/prompt] She came.', '[prompt]“Go!” he said.[/prompt] “Yes,” she said.']
s = story(shots=[{"sentences": ['He left. A castle in the fog. Nobody there. She came. “Go!” he said. “Yes,” she said.']}])
v = Voices(s, 'eng', KD)
sc = Scenes(s, [{"keep": True, "sentences": own}])
sc.store()
shots = s.data['scenes'][0]['shots']
ok('shots of their own', [(x['kind'], x.get('seconds')) for x in shots] == [('narration', None), ('prompt', 5.0), ('narration', None), ('prompt', 4.0), ('narration', None)], shots)
r = v.tag(own, sc.speeches(0), P)
ok('their seconds after the ones of the ebook', r == ['He left. [prompt:5;5.00]A castle in the fog.[/prompt]', '[prompt:0;0.00]Nobody there.[/prompt] She came.', '[prompt:;4.00]“Go!” he said.[/prompt] “Yes,” she said.'], r)
ok('untag gives them back', [Voices.untag(x, ' '.join(own)) for x in r] == own, [Voices.untag(x, ' '.join(own)) for x in r])
shots[1]['seconds'] = 8.0
r = v.tag(own, sc.speeches(0), P)
ok('the seconds of the user', r[0] == 'He left. [prompt:5;8.00]A castle in the fog.[/prompt]', r)
s.data['narrate'] = False
r = v.tag(own, sc.speeches(0), P)
ok('no narration, prompts of the ebook in it', r[:2] == ['[prompt:4.00]He left.[/prompt] [prompt:5;8.00]A castle in the fog.[/prompt]', '[prompt:0;0.00]Nobody there.[/prompt] [prompt:4.00]She came.[/prompt]'] and [Voices.untag(x, ' '.join(own)) for x in r] == own, r)
finish()
