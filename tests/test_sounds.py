# The music and the ambience of the scenes (lib/classes/sounds.py) and the sound of the movie (lib/classes/soundtrack.py), without an
# LLM nor a sound model
import json, os, subprocess, zipfile

from typing import Any
from check import error_of, finish, ok, work_dir, without_tts

without_tts()

import numpy as np, soundfile as sf

from PIL import Image
from lib.classes.image_engine import ImageCancelled, ImageMemory
from lib.classes.llm_engine import LLMTruncated
from lib.classes.movie import Movie, MovieCancelled
from lib.classes.pictures import Pictures
from lib.classes.sounds import Sounds
from lib.classes.soundtrack import Soundtrack
from lib.classes.story import Story
from lib.conf_sound import *
from lib.lang import legends

R = 16000

def shot(text:str, action:str='')->dict:
    return {"kind": 'narration', "action": action, "sentences": [text]}

places = [{"name": 'Inn', "look": 'a low room, a big fire'}, {"name": 'Moor', "look": ''}]
scenes = [
    {"id": 's1', "chapter": 1, "place": 'Inn', "time": 'evening', "mood": 'merry', "title": 'One', "shots": [shot('a', 'Tom drinks'), shot('b')]},
    {"id": 's2', "chapter": 1, "place": 'Moor', "time": 'night', "mood": 'tense', "title": 'Two', "shots": [shot('c')]},
    {"id": 's3', "chapter": 1, "place": 'Inn', "time": 'evening', "mood": 'merry', "title": 'Three', "shots": [shot('d')]},
    {"id": 's4', "chapter": 2, "place": 'Moor', "time": 'night', "mood": 'tense', "title": 'Four', "shots": [shot('e')]},
    {"id": 's5', "chapter": 3, "place": '', "title": '', "shots": [shot('f f f')]}
]

def story(change:Any=None, **fields)->Story:
    path = f'{work_dir}/{len(os.listdir(work_dir))}.story.json'
    data = json.loads(json.dumps({"title": 'T', "characters": [], "places": places, "scenes": scenes, **fields}))
    if change is not None:
        change(data['scenes'])
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f)
    s = Story(path, '')
    s.load()
    return s

class LLM:
    # answers a text of its own to each line. answer: another one
    def __init__(self, answer:Any=None)->None:
        self.asked = []
        self.answer = answer

    def ask(self, system:str, prompt:str, schema:dict)->dict:
        self.asked.append(prompt)
        if self.answer is not None:
            return self.answer(prompt, schema)
        if 'style' in schema['properties']:
            return {"style": 'gothic'}
        lines = [line for line in prompt.split('\n') if line.startswith('[')]
        return {number: {"text": f"{'Slow' if 'composer' in prompt else 'Wind'} {lines[int(number) - 1][4:].split('.')[0]}."} for number in schema['required']}

class Engine:
    # makes a tone. fail(prompt): the error it raises instead
    def __init__(self, model:str, fail:Any=None)->None:
        self.model = model
        self.fail = fail
        self.made = []

    def is_dead(self)->bool:
        return False

    def make(self, prompt:str, file:str, seed:int, seconds:float, desc:str, on_progress:Any)->None:
        error = self.fail(prompt) if self.fail is not None else None
        if error is not None:
            raise error
        self.made.append((prompt, seed, seconds, desc))
        on_progress(0.5)
        sf.write(file, np.sin(np.arange(R * 2) * (0.1 + seed % 7 / 50)) * 0.02, R)

def write(sounds:Sounds, llm:LLM)->list:
    told = []
    sounds.write(llm, 'T', lambda share, desc: None, told.append)
    return told

def make(sounds:Sounds, kind:str, engine:Any=None, scope:str='')->tuple:
    engine = engine or Engine('audiocraft' if kind == 'music' else 'audioldm2')
    return sounds.make(kind, engine, lambda share, desc: None, scope), engine

# the story file
s = story()
ok('nothing told: the default volumes', s.data['music_volume'] == 100 and s.data['ambience_volume'] == 100 and s.data['music_style'] == '' and 'music' not in s.data['scenes'][0])

def told(scenes:list)->None:
    scenes[0].update(music=False, ambience='rain on the roof')
    scenes[1].update(music='songs/mine.OGG', ambience={"text": 'wind', "on": False})

s = story(told, music_volume=50, ambience_volume=0, music_style=' solo  cello ')
a, b = s.data['scenes'][:2]
ok('false, a text, a file or all of it', a['music']['on'] is False and a['ambience']['text'] == 'rain on the roof' and a['ambience']['on'] and b['music']['file'] == 'songs/mine.OGG' and b['ambience'] == {**Story.sound('wind'), "on": False}, a, b)
ok('volumes and style', (s.data['music_volume'], s.data['ambience_volume'], s.data['music_style']) == (50, 0, 'solo cello'))
s.save()
again = Story(s.path, '')
again.load()
ok('the same once saved', again.data == s.data)
for volume in ('loud', 201, -1, True, [3], float('nan')):
    ok(f'a wrong volume is told: {volume}', 'music_volume' in error_of(lambda: story(music_volume=volume)), error_of(lambda: story(music_volume=volume)))
ok('a wrong sound is told with its place', 'scenes[0]: music: ' in error_of(lambda: story(lambda scenes: scenes[0].update(music=[1]))), error_of(lambda: story(lambda scenes: scenes[0].update(music=[1]))))

# the texts
s = story()
sounds = Sounds(s, [1, 2, 3], 'all')
llm = LLM()
ok('nothing written yet', not sounds.is_written() and len(sounds.unwritten()) == 10)
warned = write(sounds, llm)
data = {scene['id']: scene for scene in s.data['scenes']}
ok('style of the book', s.data['music_style'] == music_styles['gothic'] and 'gothic: ' in llm.asked[0] and 'Tom drinks' in llm.asked[0])
ok('one request for each kind, the same scene asked once', len(llm.asked) == 3 and llm.asked[1].count('merry') == 1 + music_prompt.count('merry') and llm.asked[2].count('Inn. a low room, a big fire. evening. merry') == 1, llm.asked[1:])
ok('a scene without mood nor place: what happens', '[3] f f f' in llm.asked[1] and '[3] f f f' in llm.asked[2])
ok('texts', data['s1']['music']['text'] == 'Slow merry' and data['s3']['ambience']['text'] == 'Wind Inn' and not warned, data['s1'], warned)
ok('same mood in a chapter: the same music, not in another one', sounds.name('music', data['s1'], 'audiocraft') == sounds.name('music', data['s3'], 'audiocraft') and sounds.name('music', data['s2'], 'audiocraft') != sounds.name('music', data['s4'], 'audiocraft'))
ok('same place and time: the same ambience everywhere', sounds.name('ambience', data['s2'], 'audioldm2') == sounds.name('ambience', data['s4'], 'audioldm2'))
ok('all written', sounds.is_written())
old = {key: data['s2'][key] for key in ('place', 'time', 'mood')}
data['s2'].update(place=data['s1']['place'], time='', mood='fear')
ok('the story stays in a place: its ambience goes on, the music follows the mood', data['s1']['chapter'] == data['s2']['chapter'] and sounds.source('ambience', data['s2']) == sounds.source('ambience', data['s1']) and sounds.source('music', data['s2']) == 'fear')
data['s2'].update(old)
data['s2']['mood'] = 'calm'
ok('another mood: written again', [Sounds.id_of(*item) for item in sounds.unwritten()] == ['music:s2', 'ambience:s2'])
sounds.correct('music', data['s2'], 'my words')
ok('not over the words of the user', [Sounds.id_of(*item) for item in sounds.unwritten()] == ['ambience:s2'])
sounds.correct('music', data['s2'], '')
ok('emptied: written by the LLM', len(sounds.unwritten()) == 2)
s2 = story(lambda scenes: scenes[0].update(ambience='rain on the roof'), music_style='banjo')
sounds2 = Sounds(s2, [1], 'ambience')
llm = LLM()
write(sounds2, llm)
ok('written by hand in the file, and no music asked for', s2.data['scenes'][0]['ambience']['text'] == 'rain on the roof' and s2.data['music_style'] == 'banjo' and len(llm.asked) == 1 and 'music' not in s2.data['scenes'][0], llm.asked)
s2 = story()
sounds2 = Sounds(s2, [1], 'all')

def cut(prompt:str, schema:dict)->dict:
    raise LLMTruncated()

warned = write(sounds2, LLM(cut))
ok('an LLM that fails: the words of the storyboard, told', s2.data['scenes'][0]['music']['text'] == 'merry' and s2.data['music_style'] == music_styles[default_music_style] and len(warned) == 1 and '6 of 6' in warned[0], warned)

# which ones
ok('no option: nothing', Sounds(s, [1, 2, 3]).items() == [] and Sounds(s, [1, 2, 3]).is_written())
ok('kept chapters only', {scene['id'] for _, scene in Sounds(s, [2], 'all').items()} == {'s4'})
some = lambda scope, kinds=None: [(kind, scene['id']) for kind, scene in sounds.items(scope, kinds)]
ok('of one scene, of one kind of it, or of some scenes', some('s1') == [('music', 's1'), ('ambience', 's1')] and some('music:s1') == [('music', 's1')] and some(['s1', 's4'], ['music']) == [('music', 's1'), ('music', 's4')] and some(['s1', 'ambience:s4']) == [('music', 's1'), ('ambience', 's1'), ('ambience', 's4')] and len(some([])) == len(some('')), (some('s1'), some(['s1', 's4'], ['music'])))
s.data['music_volume'] = 0
ok('volume 0: none is made', {kind for kind, _ in sounds.items()} == {'ambience'})
s.data['music_volume'] = 100
data['s1']['music']['on'] = False
ok('nor the ones that are off', len(sounds.items()) == 9 and ('music', data['s1']) not in sounds.items())
data['s1']['music']['on'] = True
write(sounds, LLM())

# making
(count, failed), engine = make(sounds, 'music', scope='s1')
ok('one scene', count == 1 and not failed and engine.made[0][0].startswith(f"Slow merry, {music_styles['gothic']}, ") and engine.made[0][2] == 30 and sounds.is_done('music', data['s1']), engine.made)
ok('its file', data['s1']['music']['file'].startswith(os.path.basename(sounds.folder)) and Sounds.made.fullmatch(os.path.basename(data['s1']['music']['file'])) and abs(Sounds.loudness(sounds.path(data['s1']['music']['file'])) - sound_loudness) < 1, data['s1']['music'])
(count, failed), engine = make(sounds, 'music')
ok('the others, the shared one is there', count == 3 and len(engine.made) == 3 and data['s3']['music']['file'] == data['s1']['music']['file'] and not sounds.todo(kinds=['music']), engine.made)
make(sounds, 'ambience')
ok('all done', not sounds.todo() and sounds.used(data['s1']) == {kind: {"file": data['s1'][kind]['file'], "volume": 100} for kind in ('music', 'ambience')})
ok('nothing else left in the folder', all(Sounds.made.fullmatch(name) for name in os.listdir(sounds.folder)), os.listdir(sounds.folder))
sounds.again('music:s1')
ok('this one again: only here', [Sounds.id_of(*item) for item in sounds.todo()] == ['music:s1'])
sounds.again()
ok('something to make: nothing more', [Sounds.id_of(*item) for item in sounds.todo()] == ['music:s1'])
make(sounds, 'music')
data['s2']['music']['locked'] = True
sounds.again()
ok('all again but the locked one', len(sounds.todo()) == 9 and ('music', data['s2']) not in sounds.todo())
make(sounds, 'music')
make(sounds, 'ambience')
s.data['music_style'] = 'banjo'
ok('another style: all the music again but the locked one', [Sounds.id_of(*item) for item in sounds.todo()] == ['music:s1', 'music:s3', 'music:s4', 'music:s5'])
s.data['music_style'] = music_styles['gothic']
ok('and back: nothing', not sounds.todo())

class Changing(Engine):
    # Magenta that gives way to MusicGen at its second music
    def make(self, *args)->None:
        if self.made:
            self.model = 'audiocraft'
        super().make(*args)

s3 = story(music_style='banjo')
sounds3 = Sounds(s3, [1, 2, 3], 'music')
write(sounds3, LLM())
(count, failed), engine = make(sounds3, 'music', Changing('magenta'))
models = [scene['music']['model'] for scene in s3.data['scenes']]
ok('a model that takes over: its name in what it made', not failed and models == ['magenta', 'audiocraft', 'audiocraft', 'audiocraft', 'audiocraft'] and not sounds3.todo(), models, count)
s3 = story(music_style='banjo')
sounds3 = Sounds(s3, [1, 2, 3], 'music')
write(sounds3, LLM())
seeds = [scene['music']['seed'] for scene in s3.data['scenes']]
(count, failed), engine = make(sounds3, 'music', Engine('audiocraft', lambda prompt: ValueError('no') if 'merry' in prompt else None))
ok('one that fails: tried once, another seed the next time', count == 3 and failed == 1 and len(sounds3.todo()) == 2 and s3.data['scenes'][0]['music']['seed'] == seeds[0] + 1 == s3.data['scenes'][2]['music']['seed'], count, failed)
s3 = story(music_style='banjo')
sounds3 = Sounds(s3, [1, 2, 3], 'music')
write(sounds3, LLM())
for name, raised, error in (('all fail: stops', RuntimeError, ValueError('no')), ('no memory', ImageMemory, ImageMemory('no')), ('cancelled', ImageCancelled, ImageCancelled())):
    try:
        make(sounds3, 'music', Engine('audiocraft', lambda prompt: error))
        ok(name, False)
    except raised:
        ok(name, len(sounds3.todo()) == 5)

# files of the user
sf.write(f'{work_dir}/mine.wav', np.sin(np.arange(R * 3) / 9)[:, None] * [0.5, 0.2, 0.1], R)
sounds.own('music', data['s1'], f'{work_dir}/mine.wav')
mine = data['s1']['music']
ok('a file of the user', mine['locked'] and Sounds.is_own(mine) and sounds.is_done('music', data['s1']) and os.path.isfile(f'{work_dir}/mine.wav') and abs(Sounds.loudness(sounds.path(mine['file'])) - sound_loudness) < 1, mine)
with open(f'{work_dir}/list.m3u8', 'w') as f:
    f.write(f'#EXTM3U\n#EXT-X-TARGETDURATION:3\n#EXTINF:3,\nfile://{work_dir}/mine.wav\n#EXT-X-ENDLIST\n')
with open(f'{work_dir}/concat.wav', 'w') as f:
    f.write(f"ffconcat version 1.0\nfile '{work_dir}/mine.wav'\n")
for name in ('list.m3u8', 'concat.wav'):
    ok(f'a list of other files is not one: {name}', 'is not a sound' in error_of(lambda: sounds.own('music', data['s2'], f'{work_dir}/{name}')))
sf.write(f'{work_dir}/silent.wav', np.zeros(R * 2), R)
ok('nor a silence', legends['error_sound_silent'] in error_of(lambda: sounds.own('music', data['s2'], f'{work_dir}/silent.wav')))
ok('nothing of them left', not [name for name in os.listdir(sounds.folder) if not name.endswith('.mp3') or 'part' in name], os.listdir(sounds.folder))
sounds.again()
make(sounds, 'music')
make(sounds, 'ambience')
ok('again keeps it', data['s1']['music']['file'] == mine['file'])
os.rename(sounds.path(mine['file']), f'{work_dir}/away.mp3')
ok('lost', [Sounds.id_of(*item) for item in sounds.lost()] == ['music:s1'])
os.rename(f'{work_dir}/away.mp3', os.path.join(sounds.folder, os.path.basename(mine['file'])))
gui = Sounds(s, [1], 'all', is_gui_process=True)
ok('the interface reads its folder only', gui.path(mine['file']) and gui.path(f'{work_dir}/mine.wav') is None and sounds.path(f'{work_dir}/mine.wav'))

# the zip
pictures = Pictures(s, [1, 2, 3])
pictures.pack(f'{work_dir}/a.zip', 'livre', sounds)
with zipfile.ZipFile(f'{work_dir}/a.zip') as z:
    names = z.namelist()
ok('sounds in the zip, once', len([name for name in names if name.startswith('livre.story_sounds/')]) == len({scene[kind]['file'] for scene in s.data['scenes'] for kind in ('music', 'ambience')}), names)
other = story()
target = Sounds(other, [1, 2, 3], 'all', is_gui_process=True)
got = Pictures(other, [1, 2, 3], is_gui_process=True).unpack(f'{work_dir}/a.zip', target)
other.data = got.data
target = Sounds(other, [1, 2, 3], 'all', is_gui_process=True)
ok('and out of it, nothing to make again', target.todo() == [] and target.path(other.data['scenes'][0]['music']['file']), target.todo())
with zipfile.ZipFile(f'{work_dir}/b.zip', 'w') as z:
    z.writestr('x.json', json.dumps({"characters": [], "scenes": [{**scenes[0], "music": {"file": 'a/x.mp3'}}]}))
    z.writestr('a/x.mp3', b'xx')
ok('not a sound in it', 'is not a sound' in error_of(lambda: Pictures(other, [1]).unpack(f'{work_dir}/b.zip', target)))

# when they play
T = Soundtrack
with open(f'{work_dir}/i.vtt', 'w') as f:
    f.write('WEBVTT\n\ninterlude 0\n00:00.000 --> 00:20.500\nx\n\nblock 0 sentence 0\n00:20.500 --> 00:22.000\nHi\n\ninterlude 1\n01:00:05.000 --> 01:00:10.000\nx\n')
ok('interludes', T.interludes(f'{work_dir}/i.vtt') == [(0, 20.5), (3605, 3610)], T.interludes(f'{work_dir}/i.vtt'))
cue = lambda start, end, text='x': {"start": start, "end": end, "text": text}
ok('voices: a short silence is one of them', T.speeches([cue(1, 2), cue(3, 4), cue(9, 10, '…'), cue(12, 13)]) == [[1, 4], [12, 13]], T.speeches([cue(1, 2), cue(3, 4), cue(9, 10, '…'), cue(12, 13)]))
ok('ambience all the time', T.turns('ambience', 500, 18) == [(0, 500)])
ok('music: a short scene all along', T.turns('music', 100, 27) == [(0, 100)], T.turns('music', 100, 27))
ok('then a rest', T.turns('music', 200, 27) == [(0, 81), (126, 200)] and T.turns('music', 135, 27) == [(0, 81)], T.turns('music', 200, 27), T.turns('music', 135, 27))
long = T.turns('music', 3000, 27)
ok('a long one: turns that never touch', all(b - a >= 27 / 2 for a, b in long) and all(y[0] - x[1] >= 44 for x, y in zip(long, long[1:])) and long[-1][1] <= 3000 and len(long) > 20, long)
ok('a long file of the user plays to its end', T.turns('music', 900, 300)[0] == (0, 300))
track = Soundtrack(lambda file: file if file != 'gone' else None, f'{work_dir}/track')
clip = lambda start, end, scene, **files: {"start": start, "end": end, "scene": {"id": scene, "sounds": {kind: {"file": file, "volume": 100} for kind, file in files.items()}}}
clips = [clip(0, 10, 'a', music='m'), clip(10, 30, 'a', music='m'), clip(30, 40, 'b', music='m'), clip(40, 50, 'c', music='n'), clip(50, 60, 'd', music='gone'), clip(60, 70, 'e')]
found = [(span['file'], span['start'], span['end']) for span in track.spans(clips, 'music', [])]
ok('the same one goes on from a scene to the next', found == [('m', 0, 40), ('n', 40, 50)], found)
found = [(span['file'], span['start'], span['end']) for span in track.spans(clips, 'music', [(5, 12), (39, 49)])]
ok('silent in the interludes', found == [('m', 0, 5), ('m', 12, 39)], found)
gains = track.gains('music', 0, 60, 100, -20.0, [[20, 40]])
db = lambda second: 20 * np.log10(max(1e-9, float(gains[round(second * T.steps)])))
alone, under = sound_levels['music']
ok('lower under the voices, faded at both ends', abs(db(10) - alone - 4) < 0.1 and abs(db(20) - under - 4) < 0.1 and abs(db(40) - under - 4) < 0.1 and abs(db(45) - alone - 4) < 0.1 and gains[0] == 0 and gains[-1] < 0.01, db(10), db(20), db(45), gains[-1])
ok('and half the volume', abs(float(track.gains('music', 0, 60, 50, -20.0, [[20, 40]])[500]) * 2 - float(gains[500])) < 1e-6)

# the mix
tone = lambda seconds, hz, amp: np.sin(np.arange(round(seconds * R)) * 2 * np.pi * hz / R) * amp
voice = np.zeros(R * 40)
voice[R * 10:R * 20] = tone(10, 300, 0.2)
sf.write(f'{work_dir}/book.flac', voice, R)
with open(f'{work_dir}/book.vtt', 'w') as f:
    f.write('WEBVTT\n\nblock 0 sentence 0\n00:10.000 --> 00:20.000\nHi there\n\ninterlude 1\n00:30.000 --> 00:36.000\nx\n')
sf.write(f'{work_dir}/m.wav', tone(50, 2000, 0.05), R)
sf.write(f'{work_dir}/short.wav', tone(9, 2000, 0.05), R)
steps = []
clips = [clip(0, 25, 'a', music=f'{work_dir}/m.wav'), clip(25, 40, 'b', music=f'{work_dir}/m.wav')]
cues = Movie.cues(f'{work_dir}/book.vtt')
mixed = track.make(f'{work_dir}/book.flac', clips, cues, steps.append)

def heard(file:str, hz:int, start:float, end:float)->float:
    # the level of one tone on the left, in dB
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', file, '-map', '0:a:0', '-af', 'pan=mono|c0=c0', '-ar', str(R), '-f', 'f32le', '-'], capture_output=True).stdout
    part = np.frombuffer(raw, dtype='<f4')[round(start * R):round(end * R)]
    return 20 * np.log10(max(1e-7, 2 * abs(np.mean(part * np.exp(-2j * np.pi * hz * np.arange(len(part)) / R)))))

levels = {name: heard(mixed, 2000, *times) for name, times in (('alone', (4, 6)), ('voice', (12, 14)), ('after', (23, 24)), ('interlude', (31, 35)))}
ok('music between the voices, lower under them, none in an interlude', 7 < levels['alone'] - levels['voice'] < 9 and abs(levels['after'] - levels['alone']) < 1 and levels['interlude'] < -70, levels)
ok('the voices as they were', abs(heard(mixed, 300, 12, 18) - heard(f'{work_dir}/book.flac', 300, 12, 18)) < 0.3, heard(mixed, 300, 12, 18), heard(f'{work_dir}/book.flac', 300, 12, 18))
ok('stereo, as long as the audiobook', Movie._probe(mixed, 'stream=channels', 'a:0') == '2' and abs(Movie.seconds(mixed) - 40) < 0.1 and steps[-1] == 1.0 and steps == sorted(steps), Movie.seconds(mixed), steps)
samples, again_part = track.take(f'{work_dir}/short.wav', 'music')
bed = track.mix([{"kind": 'music', "file": f'{work_dir}/short.wav', "start": 0, "end": 20 * soundtrack_rate, "gains": np.ones(20 * T.steps + 1, dtype='float32')}], 0, 20 * soundtrack_rate)
loop = len(samples) - len(again_part)
ok('it goes round without a click', np.abs(np.diff(bed[:, 0])).max() < 2 * np.abs(np.diff(samples[:, 0] / 32768)).max() and np.allclose(bed[:loop], samples[:loop] / 32768, atol=1e-4), np.abs(np.diff(bed[:, 0])).max())
parts = np.concatenate([track.mix([{"kind": 'music', "file": f'{work_dir}/short.wav', "start": 0, "end": 20 * soundtrack_rate, "gains": np.ones(20 * T.steps + 1, dtype='float32')}], start, 48000) for start in range(0, 20 * soundtrack_rate, 48000)])
ok('the same in parts', np.array_equal(parts, bed))
ok('a movie without any: the audiobook', track.make(f'{work_dir}/book.flac', [clip(0, 40, 'a')], cues, steps.append) is None)
stopped = Soundtrack(lambda file: file, f'{work_dir}/track2', lambda: True)
try:
    stopped.make(f'{work_dir}/book.flac', clips, cues, steps.append)
    ok('cancelled', False)
except MovieCancelled:
    ok('cancelled, nothing left', os.listdir(f'{work_dir}/track2') == [], os.listdir(f'{work_dir}/track2'))

# a sound for a chapter
s = story(chapter_options={"2": {"movie_sound": 'none'}, "3": {"movie_sound": 'ambience'}})
some = Sounds(s, [1, 2, 3], 'music')
ok('each chapter its own', [some.kinds_of(scene) for scene in s.data['scenes'][2:]] == [['music'], [], ['ambience']] and some.kinds == ['music', 'ambience'], some.kinds)
ok('what is made', [(kind, scene['id']) for kind, scene in some.items()] == [('music', 's1'), ('music', 's2'), ('music', 's3'), ('ambience', 's5')], [(kind, scene['id']) for kind, scene in some.items()])
llm = LLM()
write(some, llm)
ok('what is asked', all(('music' in scene and bool(scene['music']['text'])) == (scene['chapter'] == 1) and ('ambience' in scene and bool(scene['ambience']['text'])) == (scene['chapter'] == 3) for scene in s.data['scenes']), s.data['scenes'])
one = Sounds(s, [1, 2, 3], 'none')
ok('the only one with a sound', one.kinds == ['ambience'] and [(kind, scene['id']) for kind, scene in one.items()] == [('ambience', 's5')], one.kinds)
ok('not when it is left out', Sounds(s, [1, 2], 'none').kinds == [])
# a music and volumes for a chapter
s = story(chapter_options={"1": {"music_style": 'horror', "music_volume": 0}, "2": {"music_style": 'solo cello', "music_volume": 40, "ambience_volume": 150}}, music_style='banjo')
own = Sounds(s, [1, 2, 3], 'all')
llm = LLM()
write(own, llm)
first, second, last = (next(scene for scene in s.data['scenes'] if scene['chapter'] == chapter) for chapter in (1, 2, 3))
ok('a volume of 0 for one chapter: no music there only', [scene['id'] for _, scene in own.items(kinds=['music'])] == ['s4', 's5'] and [scene['id'] for _, scene in own.items(kinds=['ambience'])] == ['s1', 's2', 's3', 's4', 's5'], own.items())
ok('its style in the prompt, the others the one of the movie', 'solo cello' in own.prompt('music', second, 'audiocraft') and 'banjo' not in own.prompt('music', second, 'audiocraft') and 'banjo' in own.prompt('music', last, 'audiocraft'), own.prompt('music', second, 'audiocraft'))
make(own, 'music')
make(own, 'ambience')
volumes = {scene['id']: {kind: sound['volume'] for kind, sound in own.used(scene).items()} for scene in (first, second, last)}
ok('its volumes in the movie', volumes == {'s1': {"ambience": 100}, 's4': {"music": 40, "ambience": 150}, 's5': {"music": 100, "ambience": 100}}, volumes)
s.data['music_volume'], s.data['ambience_volume'] = 20, 0
ok('another volume for the movie: not for this chapter', own.used(second)['music']['volume'] == 40 and own.used(last) == {"music": {**own.used(last)['music'], "volume": 20}} and own.used(second)['ambience']['volume'] == 150, own.used(last))
ok('volumes make nothing again', own.todo() == [])
s.set_option(2, 'music_style', 'western')
ok('another style: only the music of this chapter', [(kind, scene['id']) for kind, scene in own.todo()] == [('music', 's4')], own.todo())
s = story(chapter_options={str(chapter): {"music_style": 'horror'} for chapter in (1, 2, 3)})
llm = LLM()
write(Sounds(s, [1, 2, 3], 'music'), llm)
ok('each chapter has one: the LLM picks none', s.data['music_style'] == '' and not any('gothic: ' in prompt for prompt in llm.asked))
s.set_option(3, 'music_style', 'auto')
ok('until one is on auto', not Sounds(s, [1, 2, 3], 'music').is_written() and Sounds(s, [1, 2], 'music').is_written())
write(Sounds(s, [1, 2, 3], 'music'), llm)
ok('then it does', s.data['music_style'] == music_styles['gothic'])
s = story()
ok('none without a movie', Sounds(s, [1, 2, 3]).kinds == [] and Sounds(s, [1, 2, 3]).items() == [])

# in the movie
class Pics:
    folder = work_dir
    place_of = staticmethod(lambda scene: None)
    path = staticmethod(lambda file: file if os.path.isfile(file) else None)

Image.new('RGB', (320, 180), 'green').save(f'{work_dir}/p.jpg')
movie = Movie(Pics(), f'{work_dir}/movie', '480p')
shots = [{"shot": {"id": 'x', "framing": 'medium', "picture": {"file": f'{work_dir}/p.jpg'}}, "scene": {"id": 'a', "chapter": 1, "place": '', "sounds": clips[0]['scene']['sounds']}, "start": 10, "end": 20}]
track = Soundtrack(lambda file: file, f'{work_dir}/movie')
steps = []
movie.make(f'{work_dir}/book.flac', shots, cues, f'{work_dir}/book.movie.mp4', lambda share, desc: steps.append((share, desc)), sound=lambda clips, on_step: track.make(f'{work_dir}/book.flac', clips, cues, on_step))
ok('the movie has it, the audiobook does not', heard(f'{work_dir}/book.movie.mp4', 2000, 4, 6) > -50 and heard(f'{work_dir}/book.flac', 2000, 4, 6) < -100 and Movie.of(f'{work_dir}/book.flac') == f'{work_dir}/book.movie.mp4', heard(f'{work_dir}/book.movie.mp4', 2000, 4, 6))
ok('its steps, and no file left', [share for share, _ in steps] == sorted(share for share, _ in steps) and any(desc == legends['msg_movie_sound'] for _, desc in steps) and not [name for name in os.listdir(f'{work_dir}/movie') if 'soundtrack' in name], os.listdir(f'{work_dir}/movie'))
finish()
