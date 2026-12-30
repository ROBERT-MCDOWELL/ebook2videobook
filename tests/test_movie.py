# The movie (lib/classes/movie.py) from made-up pictures and audio, with ffmpeg
import os, itertools, copy, json, time, threading, subprocess

from typing import Any
from check import finish, ok, work_dir, without_tts

without_tts()

import lib.classes.movie as M

from PIL import Image
from lib.classes.story import Story
from lib.classes.scenes import Scenes
from lib.classes.pictures import Pictures
from lib.classes.movie import Movie, MovieCancelled

def scene(i:Any, chapter:int=1, place:str='Garden')->Any:
    return {"id": f's{i}', "chapter": chapter, "place": place, "shots": []}

def shot(sc:Any, i:Any, start:Any, end:Any, **k)->Any:
    x = {"shot": {"id": f'h{i}', "framing": 'medium', **k}, "scene": sc, "start": start, "end": end}
    sc['shots'].append(x['shot'])
    return x

# what Movie takes of Pictures
class P:
    places = {}

    def path(self, f:Any)->Any:
        return f if f and os.path.isfile(f) else None

    def place_of(self, scene:dict)->Any:
        return self.places.get(scene['place'])

m = Movie(P(), f'{work_dir}/clips', '480p')
span = lambda clips: [((c['shot'] or {}).get('id'), round(c['start'], 2), round(c['end'], 2)) for c in clips]
a, b, c = scene(1), scene(2, place='Street'), scene(3, 2)
r = m.choose([shot(a, 1, 0, 5), shot(a, 2, 5, 6), shot(a, 3, 6, 9), shot(b, 4, 9, 15), shot(c, 5, 15, 16)], 20)
ok('short one with the next', span(r) == [('h1', 0, 5), ('h3', 5, 9), ('h4', 9, 15), ('h5', 15, 20)], span(r))
ok('fades', [(x['fade_in'], x['fade_out']) for x in r] == [(0, 0), (0, 0.4), (0.4, 0.8), (0.8, 1.5)], [(x['fade_in'], x['fade_out']) for x in r])
fades = lambda a, b: [x['fade_out'] for x in m.choose([shot(a, 1, 0, 5), shot(b, 2, 5, 10)], 10)][0]
ok('no black in the middle of a conversation cut in two scenes', fades(scene(1), scene(2)) == 0 and fades({**scene(1), "time": 'day'}, scene(2)) == 0)
ok('but when time goes by, and between two chapters', fades({**scene(1), "time": 'day'}, {**scene(2), "time": 'night'}) == 0.4 and fades(scene(1), scene(2, 2)) == 0.8)
a, b = scene(1), scene(2)
r = m.choose([shot(a, 1, 0, 5), shot(a, 2, 5, 6), shot(b, 3, 6, 7), shot(b, 4, 7, 7.5)], 7.6)
ok('last short one of a scene goes back, a short scene stays', span(r) == [('h1', 0, 6), ('h3', 6, 7.6)], span(r))
a, c = scene(1), scene(3, 2)
r = m.choose([shot(a, 1, 12, 20), shot(c, 2, 45, 50)], 70)
ok('music before and between', span(r) == [(None, 0, 12), ('h1', 12, 20.6), (None, 20.6, 45), ('h2', 45, 70)] and r[2]['scene'] is c, span(r))
ok('whole time covered', all(x['end'] == y['start'] for x, y in zip(r, r[1:])) and r[0]['start'] == 0 and (r[-1]['end'] == 70))
a = scene(1)
r = m.choose([shot(a, i, i * 0.5, i * 0.5 + 0.5) for i in range(12)], 6)
ok('a burst of half seconds', span(r) == [('h0', 0, 2), ('h4', 2, 4), ('h8', 4, 6)], span(r))
r = m.choose([shot(scene(1), 1, 0, 1)], 1.2)
ok('one short shot alone', span(r) == [('h1', 0, 1.2)], span(r))
r = m.choose([shot(a, 1, 0, 5), shot(a, 2, 5, 6)], 8, 0)
ok('0 keeps them all', len(r) == 2)
# pictures
def pic(name:str, size:Any, color:Any)->Any:
    f = f'{work_dir}/{name}.jpg'
    im = Image.effect_noise(size, 60).convert('RGB')
    im.paste(color, (0, 0, size[0] // 3, size[1] // 3))
    im.save(f)
    return f

f1, f2, fp, cover = pic('one', (1024, 576), 'red'), pic('two', (600, 1400), 'blue'), pic('place', (1024, 576), 'green'), pic('cover', (600, 900), 'yellow')
P.places = {"Garden": {"name": 'Garden', "picture": {"file": fp}}}
a, c = scene(1), scene(3, 2, 'Nowhere')
shots = [shot(a, 1, 5, 8, picture={"file": f1}), shot(a, 2, 8, 11, picture={"file": 'gone.jpg'}), shot(c, 3, 11, 14), shot(c, 4, 14, 17, picture={"file": f2})]
clips = m.choose(shots, 17.5)
files = m.files(clips, cover)
ok('missing pictures', [os.path.basename(x).split('_')[0].split('.')[0] for x in files] == ['cover', 'one', 'one', 'one', 'two'], [os.path.basename(x) for x in files])
im = Image.open(files[0])
ok('cover page', im.size == (854, 480), im.size)
ok('cover not a picture', Movie(P(), f'{work_dir}/x', '480p')._cover(__file__) is None)
P2 = type('P2', (P,), {"places": {}})
try:
    Movie(P2(), f'{work_dir}/x', '480p').files(m.choose([shot(scene(1), 1, 0, 5)], 5))
    ok('no picture at all', False)
except ValueError as e:
    ok('no picture at all', True, e)
# motion stays in the picture
bad = []
for (w, h), fr, sec, seed in itertools.product(
    [(1024, 576), (600, 1400), (3000, 500), (854, 480), (100, 100)],
    ['wide', 'medium', 'close-up', 'detail', ''],
    [0.5, 5, 60],
    range(6)
):
    for x, y, bw, bh in m._motion(w, h, fr, sec, seed):
        if x < -1e-06 or y < -1e-06 or x + bw > w + 1e-06 or (y + bh > h + 1e-06) or (abs(bw / bh - 854 / 480) > 0.001):
            bad.append((w, h, fr, sec, seed, x, y, bw, bh))
ok('motion in the picture, never stretched', not bad, bad[:2])
z = [m._motion(1024, 576, 'close-up', 5, s) for s in range(9)]
ok('always nearer to a face', all(p[1][2] < p[0][2] for p in z))
# the movie
def audio(f:Any, sec:Any, *o)->Any:
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'lavfi', '-i', f'sine=300:d={sec}', *o, f], check=True)
    return f

meta = f'{work_dir}/meta.txt'
open(meta, 'w').write(
    ';FFMETADATA1\ntitle=A \\= title é\n[CHAPTER]\nTIMEBASE=1/1000\nSTART=0\nEND=11000\ntitle=One\n[CHAPTER]\nTIMEBASE=1/1000\nSTART=11000\nEND=17500\ntitle=Two\n'
)
cues = [{"block": 0, "sentence": i, "start": s['start'], "end": s['end'], "text": t} for i, (s, t) in enumerate(
    zip(shots, ['He said: a < b & c.', '…', '你好，世界。这是一个很长的句子，用来测试字幕的切分，因为中文没有空格，所以必须在标点符号之后切开，否则一行会太长。', 'End.'])
)]

def info(f:Any)->Any:
    d = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-show_chapters', '-of', 'json', f], capture_output=True, text=True).stdout)
    return d

steps = []
for ext, o in (('m4b', []), ('mp4', []), ('mov', []), ('mp3', []), ('flac', []), ('ogg', ['-c:a', 'libopus']), ('wav', []), ('aac', []), ('webm', ['-c:a', 'libopus'])):
    au = audio(f'{work_dir}/my book v1.2.{ext}', 17.5, *o)
    out = Movie.file(au)
    t = time.time()
    n = m.make(au, shots, cues, out, lambda s, d: steps.append((s, d)), meta, cover, 'eng')
    d = info(out)
    st = [x['codec_name'] for x in d['streams']]
    ok(
        f'movie of {ext}',
        st[:3] == ['h264', 'aac', 'mov_text'] and 'mjpeg' in st and ([x['tags']['title'] for x in d['chapters']] == ['One', 'Two']) and (d['format']['tags']['title'] == 'A = title é') and (abs(
            float(d['format']['duration']) - 17.5
        ) < 0.15),
        n,
        'new clips',
        st,
        d['format']['duration'],
        f'{time.time() - t:.1f}s'
    )
ok('name', os.path.basename(out) == 'my book v1.2.movie.mp4' and Movie.is_movie(out) and (not Movie.is_movie('a.mp4')), out)
ok('size read back', Movie.size(out) == '480p' and Movie.size(__file__) is None)
ok('clips made once', m.make(au, shots, cues, out, lambda s, d: None, meta, cover, 'eng') == 0)
shares = [s for s, _ in steps]
k = shares.index(0.97) + 1
ok('bar goes up', k > 5 and shares[:k] == sorted(shares[:k]) and (max(shares) <= 1), steps[0], steps[-1])
v = open(Movie.subtitles(out), encoding='utf-8').read()
ok('subtitles', 'a &lt; b &amp; c' in v and '…' not in v, repr(v[:60]))
ok('two lines at most', all(len(x.split('\n')) <= 3 for x in v.split('\n\n')[1:] if x.strip()), [x.split('\n')[1:] for x in v.split('\n\n')[2:5]])
clips = set(os.listdir(f'{work_dir}/clips'))
m2 = Movie(P(), f'{work_dir}/clips', '480p')
s2 = copy.deepcopy(shots)
s2[0]['end'] = s2[1]['start'] = 8.5
for x in s2:
    x['scene'] = next(y['scene'] for y in shots if y['scene']['id'] == x['scene']['id'])
n = m2.make(au, s2, cues, out, lambda s, d: None, meta, cover, 'eng')
m2.clean()
ok('only the clips of the changed times', n == 2, n, len(clips), '->', len(os.listdir(f'{work_dir}/clips')))
# cancel
stop = [False]
m3 = Movie(P(), f'{work_dir}/clips3', '1080p', lambda: stop[0])
threading.Timer(2.5, lambda: stop.__setitem__(0, True)).start()
t = time.time()
try:
    m3.make(au, shots, cues, f'{work_dir}/no.movie.mp4', lambda s, d: None)
    ok('cancelled', False)
except MovieCancelled:
    ok(
        'cancelled',
        time.time() - t < 4 and (not os.path.exists(f'{work_dir}/no.movie.mp4')) and (not [x for x in os.listdir(f'{work_dir}/clips3') if x.endswith('.tmp')]),
        f'{time.time() - t:.1f}s',
        os.listdir(f'{work_dir}/clips3')
    )
# ffmpeg fails while it is given the frames
Movie.encoder = ''
Movie.find_encoder()
keep = list(M.movie_encoders['libx264'])
M.movie_encoders['libx264'] = ['-crf', 'bad']
m4 = Movie(P(), f'{work_dir}/clips4', '480p')
t = time.time()
try:
    m4.make(au, shots, cues, f'{work_dir}/no.movie.mp4', lambda s, d: None)
    ok('ffmpeg fails', False)
except RuntimeError as e:
    ok('ffmpeg fails', time.time() - t < 5 and os.listdir(f'{work_dir}/clips4') == [], str(e)[:140].replace('\n', ' '))
M.movie_encoders['libx264'] = keep
vtt = f'{work_dir}/i.vtt'
open(vtt, 'w').write(
    'WEBVTT\n\ninterlude 0\n00:00:00.000 --> 00:00:20.000\n♪ calm piano\n\nchapter 0\n00:00:20.000 --> 00:00:20.500\nOne\n\nblock 0 sentence 0\n00:00:20.000 --> 00:00:24.000\nOne\n\nblock 0 sentence 1\n00:00:24.000 --> 01:00:28.250\n…\n\ninterlude 1\n01:00:28.250 --> 01:00:48.000\n♪ calm\n\nblock 2 sentence 0\n01:00:48.000 --> 01:00:50.000\nTwo\n'
)
q = Movie.cues(vtt)
ok(
    'marks of the vtt',
    [(x['block'], x['sentence'], x['start'], x['end'], x['text']) for x in q] == [(0, 0, 20.0, 24.0, 'One'), (0, 1, 24.0, 3628.25, '…'), (2, 0, 3648.0, 3650.0, 'Two')],
    q
)
# encoder fallback
Movie.encoder = ''
old = dict(M.movie_encoders)
M.movie_encoders.clear()
M.movie_encoders.update({"nope": [], "h264_nvenc": old['h264_nvenc'], "mpeg4": old['mpeg4']})
ok('next encoder', Movie.find_encoder() == 'mpeg4')
Movie.encoder = ''
M.movie_encoders.pop('mpeg4')
try:
    Movie.find_encoder()
    ok('no encoder', False)
except RuntimeError as e:
    ok('no encoder', True, str(e)[:120].replace('\n', ' '))
finish()
