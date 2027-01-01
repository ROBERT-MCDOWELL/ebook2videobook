# The shots in motion (lib/classes/motion.py): who speaks when, the clips and their audio, without a video model
import os, json, time, wave, subprocess

from typing import Any
from check import finish, ok, work_dir, without_tts

without_tts()

import numpy as np, soundfile as sf, lib.classes.motion as MM, lib.classes.image_engine as IE

from types import SimpleNamespace as NS
from PIL import Image
from lib.classes.story import Story
from lib.classes.scenes import Scenes
from lib.classes.pictures import Pictures
from lib.classes.movie import Movie, MovieCancelled
from lib.classes.motion import Motion
from lib.classes.motion_engine import MotionEngine
from lib.classes.image_engine import ImageCancelled, ImageMemory
from lib.conf_motion import *
from lib.lang import legends

os.makedirs(f'{work_dir}/pics')

R = motion_audio_rate

def tone(sec:Any, amp:int=9000)->Any:
    return (np.sin(np.arange(round(sec * R)) / 8) * amp).astype('<i2')

def quiet(sec:Any)->Any:
    return np.zeros(round(sec * R), dtype='<i2')

sec = lambda spans: [(round(a / R, 2), round(b / R, 2)) for a, b in spans]
sp = Motion.speaking
# who speaks when
ok('all of it', sec(sp('No room!', [(0, 1)], [], tone(1))) == [(0, 1)])
ok('nothing', sp('He left.', [], [], tone(1)) == [])
# "No room!" | said Alice
snd = np.concatenate([tone(1), quiet(0.3), tone(1.2)])
ok('without marks: the silence nearby', sec(sp('“No room!” said Alice.', [(0, 0.4)], [], snd)) == [(0, 1.15)], sec(sp('“No room!” said Alice.', [(0, 0.4)], [], snd)))
snd2 = np.concatenate([tone(1), quiet(0.1), tone(1.2)])
ok('no silence near: about there', sec(sp('x', [(0, 0.9)], [], np.concatenate([tone(0.2), quiet(0.1), tone(3)]))) == [(0, 2.97)])
t = '[voice:./a.wav]“No room!”[/voice] said Alice.'
ok('marks of the voices', sec(sp(t, [(0, 0.4)], [0.0, 1.15], snd)) == [(0, 1.15)], sec(sp(t, [(0, 0.4)], [0.0, 1.15], snd)))
t = '[voice:./a.wav]“No,”[/voice] said Alice, [voice:./a.wav]“I am not.”[/voice]'
r = sec(sp(t, [(0, 2 / 16), (11 / 16, 1)], [0, 0.5, 1.5, 2.5], np.concatenate([tone(0.5), tone(1), tone(1)])))
ok('twice', r == [(0, 0.5), (1.5, 2.5)], r)
r = sec(sp(t, [(0, 2 / 16), (11 / 16, 1)], [0, 0.5], np.concatenate([tone(0.5), quiet(0.1), tone(1), quiet(0.1), tone(1)])))
ok('marks that do not match are not used', len(r) == 2 and r[0][0] == 0 and (r[1][1] == 2.7), r)
t = '[voice:./a.wav]“No,”[/voice] [prompt:0.00]said Alice,[/prompt] [voice:./a.wav]“I”[/voice]'
ok('narrator not read', sec(sp(t, [(0, 0.2), (0.9, 1)], [], tone(2))) == [(0, 2)])
ok('empty sound', sp('x', [(0, 0.5)], [], tone(0)) == [], sp('x', [(0, 0.5)], [], tone(0)))
# what a file of ours may hold instead of marks
sf.write(f'{work_dir}/c.flac', tone(1), R)
with sf.SoundFile(f'{work_dir}/d.flac', 'w', R, 1) as f:
    f.comment = 'made by hand'
    f.write(tone(1))
ok('comment of somebody else', Motion._marks(f'{work_dir}/c.flac') == [] and Motion._marks(f'{work_dir}/d.flac') == [])
# spoken parts of a storyboard
# clips
class Pics:
    folder = f'{work_dir}/pics'
    motion = 'all'

    def path(self, f:Any)->Any:
        p = f if os.path.isabs(f) else f'{self.folder}/{f}'
        return p if os.path.isfile(p) else None

names = [f'{x:016x}_{x:08x}.jpg' for x in range(4)]

def picture(name:str, color:Any)->None:
    Image.new('RGB', (1024, 576), color).save(f'{work_dir}/pics/{name}')

files = ['one.jpg', 'two.jpg', 'three.jpg', 'four.jpg']
for f, c in zip(files, ('red', 'green', 'blue', 'white')):
    picture(f, c)

def flac(name:str, sound:Any, marks:tuple|list=())->Any:
    # with the marks of the voices, as TTSUtils.audio_save() writes them (test_core.py)
    with sf.SoundFile(f'{work_dir}/{name}', 'w', R, 1) as f:
        if marks:
            f.comment = json.dumps({"voice_marks": list(marks)})
        f.write(sound)
    return f'{work_dir}/{name}'

def shot(i:Any, mode:Any, speaker:str='', pic:int=0, prompt:str='p', seed:int=0)->Any:
    return {
        "id": f's{i}',
        "speaker": speaker,
        "picture": {"file": files[pic]} if pic is not None else None,
        "motion": {"option": 'all', "mode": mode, "prompt": f'{prompt}{i}', "seed": seed}
    }

class Engine:
    log = []
    fail = {}
    width = 64
    height = 36

    def __init__(self, model:Any)->None:
        self.model = model
        self.worker = None
        self.n = 0

    def start(self)->None:
        Engine.log.append(('start', self.model))
        e = self.fail.get('start_' + self.model)
        if e:
            raise e
        self.worker = 1

    def unload(self)->None:
        Engine.log.append(('unload', self.model))
        self.worker = None

    def encode(self, shots:Any)->None:
        Engine.log.append(('encode', self.model, len(shots)))
        for x in shots:
            assert (x['audio'] != '') == (self.model == 'speaks')
            assert not x['audio'] or os.path.isfile(x['audio'])
        e = self.fail.get('encode_' + self.model)
        if e:
            raise e

    def animate(self, prompt:str, audio:Any, picture:Any, frames:Any, file:str, seed:Any, on_progress:Any)->Any:
        Engine.log.append(('animate', self.model, prompt, frames, seed))
        on_progress(0.5)
        if audio:
            with wave.open(audio) as f:
                assert f.getframerate() == R and f.getnchannels() == 1
                self.heard = np.frombuffer(f.readframes(10 ** 9), '<i2')
                assert abs(len(self.heard) / R - frames / 25) < 0.001, (len(self.heard), frames)
                Engine.heard = self.heard
        e = self.fail.get(prompt)
        if e:
            raise e
        rgb = np.zeros((frames, self.height, self.width, 3), 'uint8')
        rgb[:, :, :, 0] = np.linspace(0, 255, frames).astype('uint8')[:, None, None]
        rgb.tofile(file)
        return {"frames": frames, "width": self.width, "height": self.height, "seconds": 1}

warned = []

def run(clips:Any, pics:Any, sentences:Any, cancelled:bool=False)->Any:
    Engine.log = []
    warned.clear()
    steps = []
    m = Motion(Pics(), f'{work_dir}/work', Engine, lambda: cancelled, warned.append)
    r = m.clips(clips, [f'{work_dir}/pics/{files[p]}' if p is not None else f'{work_dir}/none.jpg' for p in pics], sentences, lambda share, desc: steps.append((share, desc)))
    return m, r, steps

count = lambda op: [x for x in Engine.log if x[0] == op]
f1 = flac('s1.flac', np.concatenate([tone(1), quiet(0.5), tone(1)]), (0, int(1.5 * R)))
f2 = flac('s2.flac', tone(3))
f3 = flac('s3.flac', tone(2))
S1 = '[voice:./a.wav]“No room!”[/voice] said Alice.'
sent = [
    {"start": 0.0, "file": f1, "text": S1, "shot": 's0', "spoken": [(0, 0.4)]},
    {"start": 2.5, "file": f2, "text": 'He left.', "shot": 's1', "spoken": []},
    {"start": 5.5, "file": f3, "text": '“Oh!”', "shot": 's2', "spoken": [(0, 1)]},
    {"start": 7.5, "file": f2, "text": 'Rain.', "shot": 's3', "spoken": []}
]
clips = [
    {"shot": shot(0, 'speaks', 'Alice'), "others": [], "start": 0, "end": 2.5},
    {"shot": shot(1, 'moves', pic=1), "others": [], "start": 2.5, "end": 5.5},
    {"shot": shot(2, 'speaks', 'Hatter', pic=2), "others": [], "start": 5.5, "end": 7.5},
    {"shot": shot(3, 'still', pic=3), "others": [], "start": 7.5, "end": 10.5},
    {"shot": None, "others": [], "start": 10.5, "end": 12}
]
m, r, steps = run(clips, [0, 1, 2, 3, None], sent)
ok('three clips, the still one and no shot stay', [bool(x) for x in r] == [1, 1, 1, 0, 0] and m.made == 3 and (not m.failed) and (not warned), r, warned)
ok(
    'each model once',
    [x[:2] for x in Engine.log if x[0] in ('start', 'unload')] == [('start', 'speaks'), ('unload', 'speaks'), ('start', 'moves'), ('unload', 'moves')],
    Engine.log
)
ok('read together', count('encode') == [('encode', 'speaks', 2), ('encode', 'moves', 1)], count('encode'))
ok('frames: up to half a second more', [x[3] for x in count('animate')] == [73, 61, 85], count('animate'))
ok('bar goes up', [s for s, _ in steps] == sorted(s for s, _ in steps) and steps[-1][0] <= 1, steps)
ok('numbered', [d.split('(')[0] for _, d in steps][::2] == [legends['msg_motion_clip'].format(idx=i, total=3) for i in (1, 2, 3)], steps)
ok('nothing left behind', not os.path.exists(f'{work_dir}/work/motion') and all(x.endswith(('.jpg', '.mp4')) for x in os.listdir(f'{work_dir}/pics')), os.listdir(f'{work_dir}/pics'))
probe = json.loads(
    __import__('subprocess').run(['ffprobe', '-v', 'error', '-show_streams', '-count_frames', '-of', 'json', r[0]['file']], capture_output=True, text=True).stdout
)['streams'][0]
ok('a video of 25 fps', probe['r_frame_rate'] == '25/1' and int(probe['nb_read_frames']) == r[0]['frames'] and (probe['color_space'] == 'bt709'), probe)
m2 = Motion(Pics(), f'{work_dir}/work', Engine, lambda: False, warned.append)
v = m2.voice(clips[0], sent)
ok('lips stop where the narrator goes on', v[:int(1 * R)].any() and v[int(1.4 * R)] == 0 and (not v[int(1.5 * R) + 1:].any()) and (len(v) == int(2.5 * R)), len(v) / R)
m, r2, _ = run(clips, [0, 1, 2, 3, None], sent)
ok('kept for the next time', r2 == r and (not Engine.log) and (not m.made), Engine.log)
longer = [clips[0], clips[1], {**clips[2], "end": 7.8}]
m, r3, _ = run(longer, [0, 1, 2], sent[:3])
ok('a few frames more: the same clip', r3 == r[:3], Engine.log)
sent4 = [{**sent[0], "file": flac('s1b.flac', np.concatenate([tone(1.2), quiet(0.5), tone(1)]), (0, int(1.7 * R)))}, *sent[1:]]
m, r4, _ = run(clips, [0, 1, 2, 3, None], sent4)
ok('sentence read again: its clip only', [x[2] for x in count('animate')] == ['p0'] and r4[1:] == r[1:] and (r4[0] != r[0]), Engine.log)
later = [{**c, "start": c['start'] + 0.337, "end": c['end'] + 0.337} for c in clips]
m, r5, _ = run(later, [0, 1, 2, 3, None], [{**x, "start": x['start'] + 0.337} for x in sent])
ok('the same later in the audiobook', r5 == r, Engine.log)
other = [{**clips[0], "shot": shot(0, 'speaks', 'Alice', seed=1)}, *clips[1:]]
m, r6, _ = run(other, [0, 1, 2, 3, None], sent)
ok('another take', [x[2:] for x in count('animate')] == [('p0', 73, 1)], Engine.log)
m, r7, _ = run(clips, [1, 1, 2, 3, None], sent)
ok('shown with the picture of another: still', r7[0] is None and r7[1:] == r[1:])
picture('two.jpg', 'black')
m, r8, _ = run(clips, [0, 1, 2, 3, None], sent)
ok('a user picture changed under its name', [x[2] for x in count('animate')] == ['p1'], Engine.log)
# a clip of several shots of the same speaker, of another
two = [{"shot": shot(0, 'speaks', 'Alice', prompt='q'), "others": [shot(1, 'moves', 'Bob')], "start": 0, "end": 5.5}]
v = m2.voice(two[0], [sent[0], {**sent[1], "spoken": [(0, 1)]}])
ok('somebody else off screen: lips closed', len(v) == int(5.5 * R) and (not v[int(2.5 * R):].any()))
v = m2.voice({**two[0], "others": [shot(1, 'speaks', 'Alice')]}, [sent[0], {**sent[1], "spoken": [(0, 1)]}])
ok('the same one goes on', v[int(3 * R):int(5 * R)].any())
v = m2.voice({**two[0], "start": -1.0}, [sent[0]])
ok('music before the words', not v[:R].any() and v[R:R + 800].any())
ok('says nothing: no clip', m2.voice({**clips[0], "start": 2.5, "end": 5.5}, sent) is None)
# long
long = [{"shot": shot(9, 'moves', prompt='l'), "others": [], "start": 0, "end": 60}]
m, r9, _ = run(long, [0], [])
ok('a minute: the model stops before', count('animate')[0][3] == Motion.longest('moves') and r9[0]['frames'] == 361, Engine.log)
# the other model of the shots that move
def by(model:str)->dict:
    item = {**long[0], "shot": shot(9, 'moves', prompt='l')}
    item['shot']['motion']['model'] = model
    return item

m, r10, _ = run([by('ltx')], [0], [])
ok('the model picked for it', count('start') == [('start', 'ltx')] and count('animate')[0][3] == Motion.longest('ltx') == 481 and r10[0]['file'] != r9[0]['file'], Engine.log)
m, r11, _ = run([by('moves')], [0], [])
ok('the first one again: its clip is still there', r11 == r9 and not Engine.log, Engine.log)
ok('a voice has one model', set(motion_movers.values()) == set(motion_models) - {'speaks'} and default_motion_model in motion_movers)
for name in motion_movers.values():
    cfg = motion_models[name]
    ok(f'{name}: frames its model can make, as many for a second as the movie', all((cfg[key] - 1) % cfg['frames_step'] == 0 for key in ('frames', 'frames_min')) and cfg['fps'] == 25)

class GatedRepoError(OSError):
    # as the one of huggingface_hub, told by its name
    pass

def refuse(*args, **options)->None:
    raise GatedRepoError('403')

download, IE.hf_download = IE.hf_download, refuse
try:
    MotionEngine('cuda', 'ltx')._download(motion_models['ltx'])
    ok('conditions not accepted', False)
except RuntimeError as e:
    ok('conditions not accepted: where to do it', str(e) == legends['error_orpheus_gated'].format(repo=motion_models['ltx']['repo']), e)
IE.hf_download = download
# failures
Engine.fail = {"start_speaks": RuntimeError('no network')}
fresh = lambda k: [{**c, "shot": {**c['shot'], "motion": {**c['shot']['motion'], "seed": k}} if c['shot'] else None} for c in clips]
m, r, steps = run(fresh(50), [0, 1, 2, 3, None], sent)
ok(
    'a model that does not start: the other goes on',
    [bool(x) for x in r] == [0, 1, 0, 0, 0] and warned == [legends['msg_motion_lost'].format(error='no network', count=2)] and (m.failed == 0),
    r,
    warned
)
ok('its bar goes on', steps[-1][1].startswith(legends['msg_motion_clip'].format(idx=3, total=3)) and all(0 <= s <= 1 for s, _ in steps), steps)
for i, e in enumerate((ImageMemory('too big'), ValueError('mmap'), RuntimeError('gone'))):
    Engine.fail = {"encode_speaks": e}
    m, r, _ = run(fresh(60 + i), [0, 1, 2, 3, None], sent)
    ok(f'encoder: {type(e).__name__}', [bool(x) for x in r] == [0, 1, 0, 0, 0] and len(warned) == 1 and (('unload', 'speaks') in Engine.log), r, warned)
Engine.fail = {"p0": ValueError('one')}
m, r, _ = run(fresh(70), [0, 1, 2, 3, None], sent)
ok('one clip fails', [bool(x) for x in r] == [0, 1, 1, 0, 0] and m.failed == 1 and (not warned) and (m.made == 2), r, warned)
Engine.fail = {f'z{i}': ValueError('all') for i in range(9)}
many = [{"shot": shot(i, 'moves', prompt='z'), "others": [], "start": i * 3, "end": i * 3 + 3} for i in range(9)]
m, r, _ = run(many, [0] * 9, [])
ok(
    'all fail: it stops at the third',
    len(count('animate')) == 3 and warned == [legends['msg_motion_lost'].format(error='all', count=9)] and (m.failed == 0),
    warned,
    m.failed
)
Engine.fail = {"p2": ImageMemory('oom')}
m, r, _ = run(fresh(80), [0, 1, 2, 3, None], sent)
ok('no memory in the middle: the first one stays', [bool(x) for x in r] == [1, 1, 0, 0, 0] and 'oom' in warned[0], r)
Engine.fail = {"p2": ImageCancelled()}
try:
    run(fresh(90), [0, 1, 2, 3, None], sent)
    ok('cancelled', False)
except MovieCancelled:
    ok('cancelled', ('unload', 'speaks') in Engine.log and (not os.path.exists(f'{work_dir}/work/motion')))
Engine.fail = {}
m, r, _ = run(fresh(90), [0, 1, 2, 3, None], sent)
ok('goes on after a cancellation', len(count('animate')) == 2, Engine.log)
# encode by batches
MM.motion_batch = 4
m, r, _ = run([{**c, "shot": shot(i, 'moves', prompt='b')} for i, c in enumerate(many)], [0] * 9, [])
ok('read by 4', [x[2] for x in count('encode')] == [4, 4, 1])
# in the movie
mv = Movie(Pics(), f'{work_dir}/work', '480p')
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', 'sine=300:d=12', f'{work_dir}/a.wav'], check=True)
P = Pics()
P.place_of = lambda scene: None
mv = Movie(P, f'{work_dir}/movie', '480p')
base = [{"shot": {**c['shot'], "framing": 'medium'}, "scene": {"id": 's', "chapter": 1, "place": 'x'}, "start": c['start'], "end": c['end']} for c in clips[:4]]
cues = [{"block": 0, "sentence": i, "start": c['start'], "end": c['end'], "text": 'x'} for i, c in enumerate(base)]

def movie(name:str, animate:Any)->Any:
    meta = f'{work_dir}/m.txt'
    open(meta, 'w').write(';FFMETADATA1\ntitle=x\n')
    mv.make(f'{work_dir}/a.wav', base, cues, f'{work_dir}/{name}.mp4', lambda *a: None, meta, None, 'eng', animate=animate)
    return f'{work_dir}/{name}.mp4'

got = []

def animate(cl:Any, fi:Any, on_step:Any)->Any:
    r = Motion(P, f'{work_dir}/work', Engine, lambda: False, warned.append).clips(cl, fi, sent, on_step)
    got[:] = r
    return r

b = time.monotonic()
f = movie('with', animate)
g = movie('without', None)

def red(f:Any, t:Any)->Any:
    raw = subprocess.run(
        ['ffmpeg', '-loglevel', 'error', '-ss', str(t), '-i', f, '-frames:v', '1', '-vf', 'scale=8:8', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
        capture_output=True
    ).stdout
    return raw[0::3][30]

v = [red(f, t) for t in (0.5, 1, 2, 2.4)]
ok('the clip is in the movie', v == sorted(v) and v[-1] - v[0] > 100, v)
d = lambda f: json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-count_frames', '-of', 'json', f], capture_output=True, text=True).stdout)['streams'][0]
x, y = d(f), d(g)
ok('as long as without', x['nb_read_frames'] == y['nb_read_frames'] and x['duration'] == y['duration'], x, y)
ok('size', (x['width'], x['height']) == (y['width'], y['height']), x['width'], x['height'])
finish()
