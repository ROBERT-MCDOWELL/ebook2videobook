# What the workers of the pictures, of the clips and of the ambiences (workers/image_worker.py, motion_worker.py, sound_worker.py) give
# their model and what they save, with a made-up model
import sys

from unittest.mock import MagicMock
from check import finish, ok, root_dir, work_dir

for module in ('torch', 'diffusers', 'diffusers.image_processor', 'diffusers.pipelines', 'diffusers.pipelines.ltx2', 'diffusers.pipelines.ltx2.utils', 'transformers'):
    sys.modules[module] = MagicMock()
sys.path.insert(0, f'{root_dir}/lib/classes/tts_engines/workers')

import numpy as np, soundfile as sf

from types import SimpleNamespace
from PIL import Image, ImageChops, ImageOps
from picture_helpers import crop_face, find_border
from image_worker import Painter
from motion_worker import Animator, animators
from sound_worker import SoundMaker
from lib.conf_image import image_models
from lib.conf_motion import motion_models, motion_movers
from lib.conf_sound import default_sound_model, sound_models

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
# a face: the options of the model that draws
painter = Painter(dict(image_models['dreamshaper-lcm']), '', 'cpu')
strengths = []

class Pipe:
    unet = SimpleNamespace(encoder_hid_proj=None)

    def load_ip_adapter(self, folder:str, **options)->None:
        self.unet.encoder_hid_proj = (folder, options['weight_name'])

    def set_ip_adapter_scale(self, scale:float|list)->None:
        strengths.append(scale)

    def __call__(self, **options)->SimpleNamespace:
        for step in range(options['num_inference_steps']):
            strengths.append(step)
            options['callback_on_step_end'](self, step, None, {})
        return draw(**options)

painter.pipe = Pipe()
face = {"file": 'a.jpg', "crop": None, "part": [0.0, 1.0], "strength": 0.7, "start": 0.25}
painter.draw('a table', file, 1, [], lambda *progress: None)
ok('no face: the model alone', 'ip_adapter_image_embeds' not in given[-1] and painter.pipe.unet.encoder_hid_proj is None)
painter.faces, painter.adapter = {"a.jpg": MagicMock(), "b.jpg": MagicMock()}, '/x/faces.safetensors'
strengths.clear()
painter.draw('a table', file, 1, [face], lambda *progress: None)
ok('a face after the first steps', painter.pipe.unet.encoder_hid_proj == ('/x', 'faces.safetensors') and [x for x in strengths if x != 0.0 or type(x) is float] == [0.0, 0.0, 1, 0.7, 2, 3, 4, 5, 6, 7], strengths)
ok('everywhere in the picture', 'ip_adapter_image_embeds' in given[-1] and 'cross_attention_kwargs' not in given[-1])
strengths.clear()
painter.draw('a table', file, 1, [{**face, "part": [0.0, 0.5], "start": 0}, {**face, "file": 'b.jpg', "part": [0.5, 1.0], "start": 0}], lambda *progress: None)
ok('two faces from the first one, each on its side', [[0.7, 0.7]] in strengths and strengths.index([[0.7, 0.7]]) < strengths.index(1) and 'ip_adapter_masks' in given[-1]['cross_attention_kwargs'], strengths)
pipe = painter.pipe
painter.look(['a.jpg', 'b.jpg'], painter.adapter, 'finder')
ok('looked at already: the model that draws stays', painter.pipe is pipe)
strengths.clear()
painter.draw('a table', file, 1, [], lambda *progress: None)
ok('then nobody: none is painted', set(x for x in strengths if type(x) is float) == {0.0} and 'ip_adapter_image_embeds' in given[-1], strengths)

class Finder:
    # YuNet: one face in the cell 5, 3 of 32 pixels
    def __init__(self, *args, **options)->None:
        pass

    def get_inputs(self)->list:
        return [SimpleNamespace(name='input')]

    def get_outputs(self)->list:
        return [SimpleNamespace(name=f'{kind}_{step}') for kind in ('cls', 'obj', 'bbox') for step in (8, 16, 32)]

    def run(self, names:None, values:dict)->list:
        found = {output.name: np.zeros((1, (640 // int(output.name.split('_')[1])) ** 2, 4 if 'bbox' in output.name else 1)) for output in self.get_outputs()}
        if found_faces:
            found['cls_32'][0, 3 * 20 + 5] = found['obj_32'][0, 3 * 20 + 5] = 0.9
            found['bbox_32'][0, 3 * 20 + 5] = (0.5, 0.5, np.log(3), np.log(4))
        return list(found.values())

sys.modules['onnxruntime'] = SimpleNamespace(InferenceSession=Finder)
ruler = Image.fromarray(np.stack([np.tile(np.arange(1280) // 5, (720, 1)), np.tile(np.arange(720)[:, None] // 3, (1, 1280)), np.zeros((720, 1280))], axis=2).astype('uint8'))
found_faces = True
# the face is 192 x 256 around 352, 224, half a pixel of the finder is one of the picture
cropped = np.asarray(crop_face(ruler, 'x'))
ok('the square around a face', abs(cropped.shape[0] - 256 * 1.8) <= 1 and cropped.shape[0] == cropped.shape[1] and abs(cropped[:, :, 0].mean() * 5 - 352) < 5 and abs(cropped[:, :, 1].mean() * 3 - 249.6) < 5, cropped.shape, cropped.mean(axis=(0, 1)))
found_faces = False
cropped = np.asarray(crop_face(ruler, 'x'))
ok('no face: the middle', cropped.shape[:2] == (720, 720) and abs(cropped[:, :, 0].mean() * 5 - 640) < 5, cropped.shape)
animator = Animator.__new__(Animator)
animator.model = {"width": 864, "height": 480}
fitted = animator._fit(framed.copy())
ok('a clip starts without the border', fitted.size == (864, 480) and find_border(fitted) is None, fitted.size)
fitted = animator._fit(plain.copy())
ok('a picture without a border is only resized', ImageChops.difference(fitted, ImageOps.fit(plain, (864, 480), Image.Resampling.LANCZOS, centering=(0.5, 0.3))).getbbox() is None)
ok('each model of the clips has its class', {model['pipeline'] for model in motion_models.values()} == set(animators))
for name in motion_movers.values():
    model = motion_models[name]
    mover = animators[model['pipeline']](dict(model), '/x', 'cuda')
    for frames in (1, 13, 97, model['frames'], model['frames'] + 12, model['parts_max'] * (model['frames'] - 1) + 1):
        parts = mover.parts(frames)
        ok(f'{name}: {frames} frames in parts it can make', len(parts) <= model['parts_max'] and sum(parts) - len(parts) + 1 >= frames and all(model['frames_min'] <= count <= model['frames'] and count % model['frames_step'] == 1 for count in parts), parts)
# LTX-2.5, the last one: its memory, its options
kind = mover.diffusers.LTX2VideoTransformer3DModel
kind.__name__ = 'LTX2VideoTransformer3DModel'
for free, weights in ((25e9, 18e9), (5e9, 1e9)):
    mover.torch.cuda.mem_get_info.return_value = (free, 30e9)
    mover._load()
    spread = kind.from_pretrained.call_args.kwargs
    ok(f'{free / 1e9:.0f} GB free: room for its work, the other layers wait in the RAM', spread['device_map'] == 'auto' and spread['max_memory'] == {0: weights, "cpu": 10 ** 15}, spread)
mover._compressed = lambda picture: picture
options = mover._options('a picture', 'words', 'words for the sound', 'mask')
ok('one pass for each step', (options['stg_scale'], options['modality_scale'], options['audio_guidance_scale'], options['audio_stg_scale'], options['audio_modality_scale']) == (0.0, 1.0, 1.0, 0.0, 1.0) and options['frame_rate'] == 25.0, options)
ok('what was read before', mover.pipe.connectors('anything', padding_side='left') == ('words', 'words for the sound', 'mask') and (options['prompt_embeds'], options['prompt_attention_mask']) == ('words', 'mask'))
del mover._compressed
pressed = mover._compressed(plain)
difference = np.asarray(pressed).astype(int) - np.asarray(plain)
ok('a picture compressed as a video: nearly the same', pressed.size == plain.size and 0 < np.abs(difference).mean() < 4 and np.abs(difference.mean(axis=(0, 1))).max() < 2, np.abs(difference).mean(), difference.mean(axis=(0, 1)))
mover.model['crf'] = 'x'
ok('not possible here: as it is', mover._compressed(plain) is plain)
cfg = sound_models[default_sound_model]
for device, takes in (('cpu', 1), ('cuda', cfg['takes'])):
    maker = SoundMaker(dict(cfg), '', device)

    def play(prompt:str, **options)->SimpleNamespace:
        given[:] = [prompt, options]
        options['callback'](0, None, None)
        options['callback'](cfg['steps'] - 1, None, None)
        return SimpleNamespace(audios=np.array([np.full(cfg['samplerate'] * 2, value, dtype='float32') for value in (0.1, -0.2)]))

    maker.pipe = play
    shares = []
    maker.make('rain', f'{work_dir}/rain.wav', 5, 2, shares.append)
    sound, rate = sf.read(f'{work_dir}/rain.wav')
    ok(f'{device}: {takes} take(s), the first one is saved', given[1]['num_waveforms_per_prompt'] == takes and rate == cfg['samplerate'] and len(sound) == rate * 2 and abs(sound[0] - 0.9) < 0.01, given, sound[:2])
    ok(f'{device}: its options and its steps', given[0] == 'rain' and given[1]['negative_prompt'] == cfg['negative'] and given[1]['audio_length_in_s'] == 2.0 and shares == [1 / cfg['steps'], 1.0], given, shares)
finish()
