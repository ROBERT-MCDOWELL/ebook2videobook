# The plain borders cut off the pictures (workers/picture_helpers.py), on made-up ones
import sys, random

from typing import Any
from check import finish, ok, root_dir

import numpy as np

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, f'{root_dir}/lib/classes/tts_engines/workers')
from picture_helpers import find_border, trim_border

# unit tests of picture_helpers.py on made-up pictures

rnd = np.random.default_rng(3)
width, height = 768, 432

def scene(dark:bool=False)->Any:
    a = rnd.normal(0, 1, (27, 48, 3))
    im = Image.fromarray((a * 30 + (40 if dark else 110)).clip(0, 170).astype('uint8')).resize((width, height), Image.Resampling.BICUBIC)
    return im

def paper(c:tuple|list=(245, 240, 230))->Any:
    return Image.fromarray((np.array(c) + rnd.normal(0, 4, (height, width, 1))).clip(0, 255).astype('uint8'))

def framed(l:Any, t:Any, r:Any, b:Any, c:tuple|list=(245, 240, 230), rag:int=0, noise:bool=True)->Any:
    im = paper(c) if noise else Image.new('RGB', (width, height), c)
    m = Image.new('L', (width, height))
    d = ImageDraw.Draw(m)
    py = random.Random(1)
    for y in range(t, height - b, 12):
        d.rectangle((l + py.randint(0, rag), y, width - 1 - r - py.randint(0, rag), min(y + 11, height - b - 1)), fill=255)
    im.paste(scene(), (0, 0), m)
    return im

def near(box:Any, want:Any, tol:int=8)->Any:
    return box is not None and all(w - 1 <= g <= w + tol for g, w in zip((box[0], box[1], width - box[2], height - box[3]), want))

b = find_border(framed(20, 18, 22, 16))
ok('white on four sides', near(b, (20, 18, 22, 16)), b)
b = find_border(framed(30, 0, 30, 0))
ok('left and right only', near(b, (30, 0, 30, 0)), b)
b = find_border(framed(0, 40, 0, 40))
ok('top and bottom only', near(b, (0, 40, 0, 40)), b)
b = find_border(framed(16, 10, 16, 0))
ok('three sides: the ground covers the last one', near(b, (16, 10, 16, 0)), b)
b = find_border(framed(15, 0, 15, 0, rag=45))
ok('torn edges, to the deepest', b is not None and 50 <= b[0] <= 68 and (50 <= width - b[2] <= 68), b)
for c in ((0, 0, 0), (23, 23, 23), (90, 30, 30)):
    b = find_border(framed(70, 0, 70, 0, c, noise=False))
    ok(f'flat bars {c}', near(b, (70, 0, 70, 0)), b)
b = find_border(framed(0, 50, 0, 50, (0, 0, 0), noise=False))
ok('film bars', near(b, (0, 50, 0, 50)), b)
ok('no border', find_border(scene()) is None)
ok('dark scene', find_border(scene(True)) is None)
im = paper()
ImageDraw.Draw(im).ellipse((250, 40, 520, 520), fill=(90, 60, 40))
ok('portrait on a plain light wall', find_border(im) is None, find_border(im))
im = paper()
im.paste(scene().crop((0, 200, width, height)), (0, 200))
ok('white sky over a landscape', find_border(im) is None, find_border(im))
im = paper()
im.paste(scene().crop((0, 40, width, height)), (0, 40))
ok('a band of sky at the top only', find_border(im) is None, find_border(im))
ok('all white', find_border(paper()) is None)
ok('all black', find_border(Image.new('RGB', (width, height))) is None)
im = framed(110, 0, 110, 0)
ok('too deep for a border', find_border(im) is None or find_border(im)[0] <= 0.14 * width, find_border(im))
im = framed(30, 0, 30, 0)
im.paste((20, 20, 20), (0, 0, 2, height))
box = find_border(im)
ok('paper behind a line along the edge', box is not None and 28 <= box[0] <= 40 and width - 40 <= box[2] <= width - 28, box)
im = framed(160, 0, 160, 0)
ok('a picture in the middle of a wall', find_border(im) is None, find_border(im))
im = scene(True)
d = ImageDraw.Draw(im)
[d.rectangle((x, 0, x + 5, random.Random(x).randint(5, 90)), fill=(4, 4, 6)) for x in range(0, width, 6)]
[d.rectangle((x, height - random.Random(x + 1).randint(5, 90), x + 5, height), fill=(4, 4, 6)) for x in range(0, width, 6)]
ok('night above and below', find_border(im) is None, find_border(im))
im = framed(20, 18, 22, 16)
t = trim_border(im)
a = np.asarray(t).astype(int)
ok('same size', t.size == (width, height))
ok('no paper left', (a.min(2) > 200)[:, [0, 1, 2, -3, -2, -1]].mean() == 0 and (a.min(2) > 200)[[0, 1, -2, -1]].mean() == 0)
im = scene()
ok('untouched without a border', trim_border(im) is im)
t = trim_border(framed(20, 18, 22, 16))
ok('trimmed once', trim_border(t) is t, find_border(t))
# the shape is kept: a circle stays a circle, and more is cut below than above
im = framed(60, 0, 60, 0)
d = ImageDraw.Draw(im)
d.ellipse((334, 166, 434, 266), fill=(255, 0, 0))
a = np.asarray(trim_border(im)).astype(int)
red = (a[..., 0] > 200) & (a[..., 1] < 60)
ys, xs = np.where(red)
ok('a circle stays round', abs((np.ptp(xs) + 1) / (np.ptp(ys) + 1) - 1) < 0.03, (np.ptp(xs), np.ptp(ys)))
ok('cut below more than above', ys.mean() > height / 2 + 2, ys.mean())
for size in ((432, 768), (1024, 576), (64, 64), (16, 9)):
    im = Image.new('RGB', size, (250, 250, 250))
    w, h = size
    im.paste(scene().resize((w - 2 * (w // 16), h - 2 * (h // 16))), (w // 16, h // 16))
    t = trim_border(im)
    ok(f'size {size}', t.size == size and (min(size) < 64 or find_border(im) is not None), find_border(im))
for p in (0.02, 0.05, 0.08, 0.12):
    l, t = round(width * p), round(height * p)
    b = find_border(framed(l, t, l, t))
    ok(f'four sides of {p:.0%}', near(b, (l, t, l, t), 9), b)
ok('gray and alpha', trim_border(framed(20, 18, 22, 16).convert('L')).size == (width, height) and trim_border(framed(20, 18, 22, 16).convert('RGBA')).size == (width, height))
finish()
