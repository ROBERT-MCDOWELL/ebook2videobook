# What the workers of the pictures and of the clips (workers/image_worker.py, motion_worker.py) give their model and what they save,
# with a made-up model
import sys

from unittest.mock import MagicMock
from check import finish, ok, root_dir, work_dir

for module in ('torch', 'diffusers', 'transformers'):
    sys.modules[module] = MagicMock()
sys.path.insert(0, f'{root_dir}/lib/classes/tts_engines/workers')

import numpy as np

from types import SimpleNamespace
from PIL import Image, ImageChops, ImageOps
from picture_helpers import find_border
from image_worker import Painter
from motion_worker import Animator
from lib.conf_image import image_models

width, height = 768, 432
noise = np.random.default_rng(3).normal(110, 30, (27, 48, 3)).clip(0, 170).astype('uint8')
plain = Image.fromarray(noise).resize((width, height), Image.Resampling.BICUBIC)
framed = Image.new('RGB', (width, height), (245, 240, 230))
framed.paste(plain.crop((0, 0, width - 60, height - 50)), (30, 25))
file = f'{work_dir}/picture.jpg'
given = []

def draw(**options)->SimpleNamespace:
    # the model: it paints a border around everything
    given.append(options)
    return SimpleNamespace(images=[framed.copy()])

ok('a border to cut', find_border(framed) is not None and find_border(plain) is None)
for name, model in image_models.items():
    ok(f'{name}: a negative prompt only where the model follows it', not model['negative'] or model['guidance'] > 1)
    painter = Painter(dict(model), '', 'cpu')
    painter.pipe = draw
    painter.encode = lambda prompts: None
    painter.embeds = {"a table": MagicMock()}
    given.clear()
    painter.draw('a table', file, 1, [], lambda *progress: None)
    ok(f'{name}: the negative prompt is given', (given[0].get('negative_prompt') or '') == model['negative'], given[0])
    with Image.open(file) as image:
        ok(f'{name}: saved without the border, in its size', find_border(image) is None and image.size == (width, height), find_border(image), image.size)
animator = Animator.__new__(Animator)
animator.model = {"width": 864, "height": 480}
fitted = animator._fit(framed.copy())
ok('a clip starts without the border', fitted.size == (864, 480) and find_border(fitted) is None, fitted.size)
fitted = animator._fit(plain.copy())
ok('a picture without a border is only resized', ImageChops.difference(fitted, ImageOps.fit(plain, (864, 480), Image.Resampling.LANCZOS, centering=(0.5, 0.3))).getbbox() is None)
finish()
