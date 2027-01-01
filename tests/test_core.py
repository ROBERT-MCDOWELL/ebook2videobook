# What lib/core_story.py does of a session: the voices of the shots, their sentences and subtitles, the sounds of the scenes, without any
# model
import atexit, os, json, shutil, tempfile

from typing import Any
from check import needs, finish, ok, work_dir

needs('torch', 'gradio', 'stanza', 'trainer')

import numpy as np, soundfile as sf, torch

from types import SimpleNamespace as NS
from lib import conf
from lib.conf_models import default_engine_settings

# a library of its own, voices/ is empty before the first conversion. In e2v's folder and not in work_dir: the tags have the path
# of a voice from there, windows has none to another drive
voices_dir = conf.voices_dir = tempfile.mkdtemp(prefix='e2v_test_', dir=conf.tmp_dir)
atexit.register(shutil.rmtree, voices_dir, ignore_errors=True)
for file in ('adult/male/KumarDahl', 'adult/male/AaronDreschner', 'adult/female/ClaribelDervla', 'child/female/DaisyStudious'):
    os.makedirs(os.path.dirname(f'{voices_dir}/eng/{file}'), exist_ok=True)
    with open(f'{voices_dir}/eng/{file}.wav', 'wb') as f:
        f.write(b'RIFF')
# the voice of the engine is one of it
default_engine_settings['xtts']['voice'] = f'{voices_dir}/eng/adult/male/KumarDahl.wav'

from lib import core, core_story
from lib.classes.motion import Motion
from lib.classes.tts_engines.common.utils import TTSUtils, build_vtt_file
from lib.conf_motion import motion_audio_rate

# core.py around the voices, no TTS engine: a session made by hand. python t_core.py

class Session(dict):
    pass

class Context:
    sessions = {}

    def get_session(self, i:Any)->Any:
        return self.sessions[i]

core.context = Context()
alerts = []
core.show_alert = lambda i, s: alerts.append(s['msg'])
KD = voices_dir + '/eng/adult/male/KumarDahl.wav'
other = voices_dir + '/eng/adult/male/AaronDreschner.wav'
text = 'It was cold. No, said Alice, I wont go. Come here! said Bob.'

def session(voice:Any=KD, engine:str='xtts', gui:bool=False, narrator:bool=False, **k)->Any:
    s = Session(
        id='x',
        is_gui_process=gui,
        status='',
        language='eng',
        language_iso1='en',
        translate_enabled=False,
        translate=None,
        voice=voice,
        tts_engine=engine,
        fine_tuned='internal',
        custom_model=None,
        voice_dir=f'{work_dir}/v',
        device='cpu',
        cancellation_requested=False,
        story_again=False,
        story_enabled=True,
        ebook_type='auto',
        image_style='auto',
        story_page='',
        process_dir=work_dir,
        filename_noext='b',
        story_json=f'{work_dir}/b.story.json',
        metadata={"title": 'T'},
        blocks_current={
            "voice": voice,
            "blocks": [
                {"id": 'a', "keep": True, "text": text, "voice": voice, "sentences": ['It was cold.', 'No, said Alice, I wont go.', 'Come here! said Bob.']},
                {"id": 'b', "keep": True, "text": 'The end.', "voice": other, "sentences": ['The end.']}
            ]
        }
    )
    s.update(k)
    core.context.sessions['x'] = s
    sh = lambda sp, t, w='': {"kind": 'speech' if sp else 'narration', "speaker": sp, "spoken": w, "sentences": [t]}
    json.dump(
        {
            "characters": [{"name": 'Alice', "gender": 'female', "age": 'child', "narrator": narrator}, {"name": 'Bob', "gender": 'male', "age": 'adult'}],
            "scenes": [
                {
                    "chapter": 1,
                    "shots": [sh('', 'It was cold.'), sh('Alice', 'No, said Alice, I wont go.', 'No I wont go'), sh('Bob', 'Come here! said Bob.', 'Come here!')]
                },
                {"chapter": 2, "shots": [sh('', 'The end.')]}
            ]
        },
        open(s['story_json'], 'w')
    )
    return s

def data()->Any:
    return json.load(open(f'{work_dir}/b.story.json'))

def change(**k)->None:
    d = data()
    for name, file in k.items():
        next(v for v in d['voices'] if v['name'] == name.replace('off', ''))['file'] = file
    json.dump(d, open(f'{work_dir}/b.story.json', 'w'))

s = session()
e = core_story.create_story('x', ['voices'])
f = {v['name']: v['file'] for v in data()['voices']}
ok('voices step', e is None and f[''] == '' and f['Alice'].startswith('eng/child/female') and f['Bob'].startswith('eng/adult/male'), (e, f))
e = core_story.split_story_sentences('x')
b = s['blocks_current']
first = json.dumps(b)
folder = os.path.relpath(voices_dir).replace(os.sep, '/')
ok(
    'tagged',
    e is None and b['blocks'][0]['sentences'] == [
        'It was cold.',
        f"[voice:./{folder}/{f['Alice']}]No,[/voice] said Alice, [voice:./{folder}/{f['Alice']}]I wont go.[/voice]",
        f"[voice:./{folder}/{f['Bob']}]Come here![/voice] said Bob."
    ],
    (e, b['blocks'][0]['sentences'])
)
ok('blocks keep their voice', b['voice'] == KD and b['blocks'][0]['voice'] == KD and (b['blocks'][1]['voice'] == other))
core_story.split_story_sentences('x')
ok('twice: the same, the audio is used again', json.dumps(s['blocks_current']) == first)
core.sync_globals_to_blocks('x')
change(off='eng/adult/female/ClaribelDervla.wav')
core_story.split_story_sentences('x')
b = s['blocks_current']
CD = voices_dir + '/eng/adult/female/ClaribelDervla.wav'
ok('off voice of its own, not for the block with one', b['voice'] == CD and b['blocks'][0]['voice'] == CD and (b['blocks'][1]['voice'] == other) and (s['voice'] == KD))
core.sync_globals_to_blocks('x')
change(off='')
core_story.split_story_sentences('x')
ok('and back', json.dumps(s['blocks_current']) == first)
core_story.drop_story_voices('x')
ok('without the storyboard: one voice', s['blocks_current']['blocks'][0]['sentences'] == ['It was cold.', 'No, said Alice, I wont go.', 'Come here! said Bob.'])
change(Bob='nowhere/x.wav')
e = core_story.split_story_sentences('x')
ok('gone file told', e and 'Bob' in e and ('x.wav' in e), e)
d = data()
[v.update(locked=True) for v in d['voices'] if v['name'] == 'Bob']
json.dump(d, open(f'{work_dir}/b.story.json', 'w'))
e = core_story.create_story('x', ['voices'])
ok('headless: a locked one stops', e and 'Bob' in e, e)
s['is_gui_process'] = True
e = core_story.create_story('x', ['voices'])
ok(
    'interface: replaced and told',
    e is None and data()['voices'][2]['file'].startswith('eng/adult/male') and any('Another voice' in a for a in alerts) and (s['story_page'] == 'voices'),
    (e, data()['voices'])
)
s = session(narrator=True)
core_story.create_story('x', ['voices'])
f = {v['name']: v['file'] for v in data()['voices']}
core_story.split_story_sentences('x')
b = s['blocks_current']
ok(
    'teller: her voice reads it all',
    f[''].startswith('eng/child/female') and 'Alice' not in f and b['blocks'][0]['voice'].endswith(f['']) and (b['blocks'][0]['sentences'][1] == 'No, said Alice, I wont go.'),
    (f, b)
)
s = session(narrator=True, voice=other)
core_story.create_story('x', ['voices'])
ok('teller, voice given: that one', data()['voices'][0]['file'] == '')
s = session(narrator=True, voice=None, engine='piper')
core_story.create_story('x', ['voices'])
ok('teller, engine with its own speaker: that one', data()['voices'][0]['file'] == '')
s = session()
s['cancellation_requested'] = True
core_story.create_story('x', ['voices'])
ok('cancelled', core_story.split_story_sentences('x') == core.legends['msg_conversion_cancelled'])
s = session()
s['blocks_current']['blocks'][0]['keep'] = False
core_story.create_story('x', ['voices'])
called = []
t = core.translate_voice
core.translate_voice = lambda i, v, k=False: (called.append(v), (v, None))[1]
core_story.split_story_sentences('x')
ok('only the voices of the kept chapters', called == [], called)
core.translate_voice = t
s = session()
s['sentences_dir'] = f'{work_dir}/se'
s['final_name'] = 'b.m4b'
b = s['blocks_current']['blocks']
del b[1]
b[0]['title'] = ''
b[0]['sentences'] = [
    '[voice:./a.wav]No,[/voice] [prompt]said Alice.[/prompt]',
    '[prompt]She sat down.[/prompt][pause]',
    '…',
    '[voice:./a.wav]Yes![/voice] she said.'
]
os.makedirs(f'{work_dir}/se/a')
[open(f'{work_dir}/se/a/{i}.flac', 'w').close() for i in (0, 1, 3)]
r = build_vtt_file(s, f'{work_dir}/b.vtt', durations={os.path.realpath(f'{work_dir}/se/a/{i}.flac'): 1.0 for i in (0, 1, 3)})
v = open(f'{work_dir}/b.vtt').read()
ok(
    'subtitles: nothing of what is not read, every cue there',
    'No,\n' in v and 'said Alice' not in v and ('block 0 sentence 1\n00:00:01.000 --> 00:00:02.000\n…\n' in v) and ('Yes! she said.' in v),
    (r, v)
)

# a text nobody reads, in the engines
R = motion_audio_rate
sp = lambda x: TTSUtils._split_sentence_on_sml(__import__('types').SimpleNamespace(), x)
ok(
    'engine: a prompt in the middle',
    sp('[voice:./a.wav]“No,”[/voice] [prompt]said Alice,[/prompt] [voice:./a.wav]“I”[/voice]') == [
        '[voice:./a.wav]',
        '“No,”',
        '[/voice]',
        '   ',
        '[voice:./a.wav]',
        '“I”',
        '[/voice]'
    ],
    sp('[voice:./a.wav]“No,”[/voice] [prompt]said Alice,[/prompt] [voice:./a.wav]“I”[/voice]')
)
ok('engine: nothing left', sp('[prompt]said Alice.[/prompt] …') == ['[break]'], sp('[prompt]said Alice.[/prompt] …'))
ok('engine: a silence in its place', sp('Yes. [prompt:5.00]A castle.[/prompt] No.') == ['Yes. ', '[pause:5]', ' No.'], sp('Yes. [prompt:5.00]A castle.[/prompt] No.'))
ok('engine: only a silence', sp('[prompt:2.5]A castle.[/prompt] [prompt:0.00]Fog.[/prompt]') == ['[pause:2.5]'], sp('[prompt:2.5]A castle.[/prompt] [prompt:0.00]Fog.[/prompt]'))
ok('engine: a silence of nothing known', sp('A [prompt:long]castle[/prompt] b') == ['A   b'], sp('A [prompt:long]castle[/prompt] b'))
ok('engine: seconds as people write them', sp('[prompt:2,5 sec]A castle.[/prompt]') == ['[pause:2.5]'] and sp('[prompt:5s]A castle.[/prompt]') == ['[pause:5]'], sp('[prompt:5s]A castle.[/prompt]'))
ok('engine: the seconds of the storyboard count', sp('[prompt:5;8.00]A castle.[/prompt] [prompt:;0.00]Fog.[/prompt]') == ['[pause:8]'], sp('[prompt:5;8.00]A castle.[/prompt] [prompt:;0.00]Fog.[/prompt]'))
r = core.normalize_sml_tags('[ prompt ]a[/prompt] [prompt: 5 ]b[ / prompt]')
ok('prompt with and without seconds', r == (True, '[prompt]a[/prompt] [prompt:5]b[/prompt]'), r)
# a long one is cut into sentences: none is read
session()
long = 'He left. [prompt:6]A castle in the fog, on a hill above the sea. ' + 'Ravens fly around its broken tower, one after the other, in the rain. ' * 4 + 'A light in a window.[/prompt] She came back.'
r = core.get_sentences('x', long)
heard = [' '.join(x for x in sp(y) if not x.startswith('[')).split() for y in r]
ok('a prompt over many sentences', len(r) > 3 and sum(heard, []) == 'He left. She came back.'.split(), r)
ok('its seconds once', sum(float(x[7:-1]) for y in r for x in sp(y) if x.startswith('[pause:')) == 6, r)
r = core_story.close_prompts(['He left. [prompt:3]', 'A castle.', '[/prompt] She came.', 'End. [prompt]'])
ok('opened at the end of a sentence, closed at the start of one', r == ['He left.', '[prompt:3]A castle.[/prompt]', 'She came.', 'End.'], r)
ok('closed once', core_story.close_prompts(r) == r)
ok('voice needs a value', core.normalize_sml_tags('[voice]a[/voice]')[0] is False)

# [voice:none] is the voice the model has of its own
class Speaker(TTSUtils):
    def __init__(self, builtin:Any)->None:
        self.session = {"fine_tuned": 'internal', "custom_model": None, "custom_model_dir": '/nowhere', "tts_engine": 'xtts'}
        self.models = {"internal": {"voice": builtin}}
        self.params = {"block_voice": f'{work_dir}/block.wav', "current_voice": f'{work_dir}/block.wav', "samplerate": R}
        self.audio_segments, self.voice_marks = [], []
        self.language, self.converted_voices = 'eng', None

    def _check_xtts_builtin_speakers(self, path:str, speaker:str)->str:
        return path

for name in ('block', 'builtin', 'other'):
    open(f'{work_dir}/{name}.wav', 'w').close()
for builtin in (f'{work_dir}/builtin.wav', None):
    speaker = Speaker(builtin)
    is_done = speaker._convert_sml('[voice:none]')
    ok(f'voice:none: {"the voice" if builtin else "no file"} of the model', is_done == (True, None) and speaker.params['current_voice'] == builtin, is_done, speaker.params)
    ok('in the next sentence too', speaker._set_voice(speaker.params['block_voice']) == (builtin, None), speaker._set_voice(speaker.params['block_voice']))
    speaker._convert_sml('[/voice]')
    ok('closed: the voice of the block', speaker.params['current_voice'] == f'{work_dir}/block.wav' and speaker._set_voice(speaker.params['block_voice'])[0] == f'{work_dir}/block.wav', speaker.params)
    speaker._convert_sml('[voice:none]')
    speaker._convert_sml(f'[voice:{work_dir}/other.wav]')
    ok('another one after it', speaker.params['current_voice'] == f'{work_dir}/other.wav' and not speaker.params['inline_none'], speaker.params)
ok('engine: others as before', sp('a [break] b') == ['a ', '[break]', ' b'])
# the marks of the voices in the audio of a sentence, as the engines write it

def tone(sec:float)->Any:
    return (np.sin(np.arange(round(sec * R)) / 8) * 9000).astype('<i2')

def save(path:str, sound:Any, marks:Any)->Any:
    fake = NS(voice_marks=marks)
    try:
        TTSUtils.audio_save(fake, path, torch.from_numpy(sound.astype('float32') / 32768).unsqueeze(0), R)
    except Exception as e:
        return repr(e)

r = save(f'{work_dir}/a.flac', tone(1), [0, 8000])
ok('marks in the file', Motion._marks(f'{work_dir}/a.flac') == [0, 0.5], r, Motion._marks(f'{work_dir}/a.flac'))
r = save(f'{work_dir}/b.flac', tone(1), [])
ok('no marks', Motion._marks(f'{work_dir}/b.flac') == [], r)
ok('same sound', np.array_equal(sf.read(f'{work_dir}/a.flac')[0], sf.read(f'{work_dir}/b.flac')[0]))

# the sounds of the movie: from the storyboard to what the movie is made of
class Maker:
    # in the place of both engines
    model = 'audiocraft'
    fail = None

    def is_dead(self)->bool:
        return self.fail is not None

    def make(self, prompt:str, file:str, seed:int, seconds:float, desc:str, on_progress:Any)->None:
        if self.fail is not None:
            raise self.fail
        made.append((self.model, prompt))
        sf.write(file, np.sin(np.arange(R * 2) / 8) * 0.1, R)

    def unload(self)->None:
        made.append('unloaded')

class Writer:
    def __init__(self, *_)->None:
        pass

    def start(self)->None:
        pass

    def ask(self, system:str, prompt:str, schema:dict)->dict:
        return {"style": 'horror'} if 'style' in schema['properties'] else {number: {"text": f'text {number}'} for number in schema['required']}

    def unload(self)->None:
        made.append('LLM unloaded')

def engine(session_id:str, kind:str)->Maker:
    maker = Maker()
    maker.model = 'audiocraft' if kind == 'music' else 'audioldm2'
    maker.fail = failing.get(kind)
    return maker

core_story.LLMEngine, core_story.sound_engine = Writer, engine
core.cleanup_models_cache = lambda *_: None
made, failing = [], {}
options = {"image_model": 'auto', "movie_size": '480p', "movie_motion": 'none', "motion_model": 'kandinsky', "movie_sound": 'all', "image_style": 'auto', "music_style": '', "music_volume": None, "ambience_volume": None, "story_scope": '', "llm_model": 'auto', "script_mode": 'native', "interlude_model": 'audiocraft'}
s = session(**options)
ok('steps of the options', core_story.story_steps_of(s)[-1] == 'sounds' and core_story.story_steps_of({**s, "movie_sound": 'none'})[-1] == 'images' and core_story.story_steps_of({**s, "movie_size": 'none'})[-1] == 'images' and core_story.story_steps_of({**s, "image_model": 'none'})[-1] == 'voices')
alerts.clear()
e = core_story.create_story('x', ['sounds'])
scenes = data()['scenes']
ok('sounds step', e is None and all(scene[kind]['file'] for scene in scenes for kind in ('music', 'ambience')) and data()['music_style'] == core.music_styles['horror'], (e, scenes, alerts))
ok('the LLM leaves the memory before the first sound', made[0] == 'LLM unloaded' and made.count('unloaded') == 2, made)
story = core_story.Story(s['story_json'], '')
story.load()
owners = core_story.story_owners('x', story)
ok('what the movie takes of them', owners[(0, 0)]['scene']['sounds'] == {kind: {"file": scenes[0][kind]['file'], "volume": 100} for kind in ('music', 'ambience')}, owners)
s.update(movie_sound='music', music_volume=40, music_style='western')
e = core_story.create_story('x', ['sounds'])
story.load()
ok('volume and style of the command line', e is None and data()['music_volume'] == 40 and data()['music_style'] == core.music_styles['western'] and core_story.story_owners('x', story)[(0, 0)]['scene']['sounds'] == {"music": {"file": data()['scenes'][0]['music']['file'], "volume": 40}}, e)
s.update(movie_sound='all', music_style='romance')
failing['music'] = RuntimeError('no network')
alerts.clear()
e = core_story.create_story('x', ['sounds'])
ok('a model that cannot run: told, the rest goes on', e is None and any('no network' in alert for alert in alerts), (e, alerts))
failing.clear()
d = data()
d['scenes'][0]['ambience'] = 'nowhere/rain.mp3'
json.dump(d, open(f'{work_dir}/b.story.json', 'w'))
e = core_story.create_story('x', ['sounds'])
ok('headless: a file that is gone stops', e and 'nowhere/rain.mp3' in e, e)
s['is_gui_process'] = True
alerts.clear()
core_story.story_bar = lambda session_id, work: work(lambda share, desc: None)
e = core_story.create_story('x', ['sounds'])
ok('interface: made again, and its page', e is None and data()['scenes'][0]['ambience']['file'] != 'nowhere/rain.mp3' and s['story_page'] == 'sounds' and any('rain.mp3' in alert for alert in alerts), (e, alerts))
######## the video model of the shots that move

s.update(is_gui_process=False, movie_motion='all', motion_model='ltx')
story = core_story.Story(s['story_json'], '')
story.load()
owners = core_story.story_owners('x', story)
ok('the one picked', {owner['shot']['motion']['model'] for owner in owners.values()} == {'ltx'}, owners)
os.makedirs(f"{s['process_dir']}/movie", exist_ok=True)
shots_json = f"{s['process_dir']}/movie/shots.json"
json.dump(list(owners.values()), open(shots_json, 'w'))
# the editor of a sentence is in the interface, where the project file is the one of its session
story.path = core_story.story_file(s)
story.save()
s['motion_model'] = 'kandinsky'
block, sentence = next(iter(owners))
ok('corrected later: the one its movie was made with', core_story.change_motion('x', block, sentence, 'moves', 'The door opens') and (motion := json.load(open(shots_json))[0]['shot']['motion'])['model'] == 'ltx' and motion['mode'] == 'moves' and 'The door opens' in motion['prompt'], json.load(open(shots_json))[0]['shot'])

######## what the outline leaves out

def outlined(shots:list, **k)->Any:
    # shots: the numbers of the ones of the first chapter that go
    s = session(movie_size='720p', image_model='none', movie_motion='zoom', motion_model='kandinsky', movie_sound='none', final_name='b.m4b', **k)
    core_story.create_story('x', ['voices'])
    d = data()
    d['scenes'][0].update(outline='shorten', outline_locked=True)
    for i in shots:
        d['scenes'][0]['shots'][i]['keep'] = False
    json.dump(d, open(s['story_json'], 'w'))
    return s

core.save_db_blocks = lambda session_id: None
core.get_sentences = lambda session_id, text: {"The end.": ['The end.']}.get(text, ['It was cold.', 'No, said Alice, I wont go.', 'Come here! said Bob.'])
whole = ['It was cold.', 'No, said Alice, I wont go.', 'Come here! said Bob.']
plain = lambda s, i=0: [core_story.Voices.untag(sentence, s['blocks_current']['blocks'][i]['text']) for sentence in s['blocks_current']['blocks'][i]['sentences']]
s = outlined([1])
e = core_story.split_story_sentences('x')
ok('no audio of what is left out', e is None and plain(s) == [whole[0], whole[2]] and s['blocks_current']['blocks'][0]['text'] == text, (e, plain(s)))
chapters = core_story.story_chapters('x')
ok('its text is still there', chapters[0]['sentences'] == whole and chapters[0]['in_audio'] == [True, False, True], chapters[0])
st = core_story.Story(s['story_json'], '')
st.load()
owners = core_story.story_owners('x', st)
ids = [shot['id'] for shot in st.data['scenes'][0]['shots']]
ok('the shots of the audio by its numbers', {key: owner['shot']['id'] for key, owner in owners.items() if key[0] == 0} == {(0, 0): ids[0], (0, 1): ids[2]}, owners.keys())
first = json.dumps(s['blocks_current'])
core_story.split_story_sentences('x')
ok('twice: the same', json.dumps(s['blocks_current']) == first)
d = data()
d['scenes'][0]['shots'][1].pop('keep')
json.dump(d, open(s['story_json'], 'w'))
core_story.split_story_sentences('x')
ok('and back', plain(s) == whole and not os.path.exists(core_story.story_cache(s, 'left_out')), plain(s))
s = outlined([1])
core_story.split_story_sentences('x')
core_story.drop_story_voices('x')
ok('without the storyboard: all the text', s['blocks_current']['blocks'][0]['sentences'] == whole and not os.path.exists(core_story.story_cache(s, 'left_out')), s['blocks_current']['blocks'][0]['sentences'])
s = outlined([0, 1, 2])
e = core_story.split_story_sentences('x')
ok('a chapter with nothing left has no audio', e is None and [block['keep'] for block in s['blocks_current']['blocks']] == [False, True], (e, s['blocks_current']))
core_story.restore_chapters('x')
ok('the next conversion has it', [block['keep'] for block in s['blocks_current']['blocks']] == [True, True] and core_story.story_chapters('x')[0]['sentences'] == whole)
s = outlined([0, 1, 2])
d = data()
d['scenes'][1].update(outline='leave_out', outline_locked=True)
json.dump(d, open(s['story_json'], 'w'))
ok('nothing left at all is told', core_story.split_story_sentences('x') == core.legends['error_outline_empty'] and all(block['keep'] for block in s['blocks_current']['blocks']))
######## the text of the ebook for the dialogue

printed = ['It was cold. “No,” said Alice, “I won’t go.” “Come here!” said Bob.', 'The end.']
s = session(epub_path='b.epub')
s['blocks_orig'] = {"blocks": [{"id": block['id'], "text": block['text']} for block in s['blocks_current']['blocks']] + [{"id": 'c', "text": ''}]}
for i, text in enumerate(printed):
    core_story.keep_source('x', i, text)
pages = core_story.story_pages('x')
ok('as the ebook prints it', [page['source'] for page in pages] == printed and pages[0]['made'] == s['blocks_orig']['blocks'][0]['text'] and not pages[0]['is_translated'], pages)
os.unlink(core_story.story_cache(s, 'source'))
opened = []
core_story.epub = NS(read_epub=lambda path, options: opened.append(path))
core.get_blocks = lambda session_id, book: [core_story.keep_source(session_id, i, text) for i, text in enumerate(printed)]
ok('a session without it: the ebook is read again', [page['source'] for page in core_story.story_pages('x')] == printed and opened == ['b.epub'], opened)
core.get_blocks = lambda session_id, book: None
core_story.keep_source('x', 0, 'only one')
ok('not the same chapters: the text of the audiobook', [page['source'] for page in core_story.story_pages('x')] == [None, None])
s.update(translate_enabled=True, translate='fra')
ok('a translation', all(page['is_translated'] for page in core_story.story_pages('x')))
######## the settings of a chapter for the editor of a sentence

s = session(xtts_speed=1.2, xtts_top_k=50, bark_text_temp=0.5, zonos_speaking_rate=15)
a, b = s['blocks_current']['blocks']
core_story.keep_settings('x', a)
s.update(xtts_speed=0.8, bark_text_temp=0.9, voice='other.wav')
before = core_story.use_settings('x', a)
ok('the ones it was read with', (s['xtts_speed'], s['voice'], s['bark_text_temp']) == (1.2, KD, 0.9), s)
s.update(before)
kept = json.load(open(core_story.story_cache(s, 'settings')))
json.dump({**kept, a['id']: {**kept[a['id']], "voice": 'gone.wav'}}, open(core_story.story_cache(s, 'settings'), 'w'))
ok('a voice deleted since: the one of the page', 'voice' not in core_story.use_settings('x', a) and s['voice'] == 'other.wav' and s['xtts_speed'] == 1.2)
s.update(before)
ok('put back after', (s['xtts_speed'], s['voice'], s['bark_text_temp']) == (0.8, 'other.wav', 0.9), before)
ok('a chapter not read yet: the ones of the page', core_story.use_settings('x', b) == {} and s['xtts_speed'] == 0.8)
core_story.keep_settings('x', {**b, "tts_engine": 'zonos3'})
s['zonos_speaking_rate'] = 9
before = core_story.use_settings('x', {**b, "tts_engine": 'zonos3'})
ok('of its own engine', before == {"zonos_speaking_rate": 9} and s['zonos_speaking_rate'] == 15, before)
core_story.drop_story_voices('x')
ok('an audiobook without the storyboard has none', core_story.use_settings('x', a) == {} and not os.path.exists(core_story.story_cache(s, 'settings')))
s['story_enabled'] = False
core_story.keep_settings('x', a)
ok('nor keeps any', not os.path.exists(core_story.story_cache(s, 'settings')))

######## the type of the ebook

class Reader(Writer):
    # tells the type, then a part for each passage
    label = 'fake'
    type = 'technical'

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None, **k)->dict:
        fields = schema['properties']
        kinds.append('type' if 'clue' in fields else 'summary' if 'sentences' in fields else 'scenes' if 'scenes' in fields else 'scene' if 'staging' in fields else 'people' if 'characters' in fields else 'weights')
        if cancel and kinds[-1] in cancel:
            raise core_story.LLMCancelled()
        if kinds[-1] == 'type':
            return {"clue": 'x', "type": Reader.type}
        if kinds[-1] == 'summary':
            return {"sentences": ['The whole book.' if 'this whole book' in prompt else f"Part {kinds.count('summary')}."]}
        if kinds[-1] == 'scenes':
            return {"goes_on": False, "scenes": [{"first": 1, "begins": '', "place": 'Workshop', "time": ''}]}
        if kinds[-1] == 'scene':
            return {"title": 'Part', "summary": 's', "place": 'Workshop', "look": 'a bench', "time": '', "mood": '', "characters": [], "staging": 'hands'}
        return {"characters": []} if kinds[-1] == 'people' else {number: 'main' for number in schema['required']}

    def unload(self)->None:
        pass

def typed(steps:list=core_story.story_first_steps, **k)->Any:
    kinds.clear()
    alerts.clear()
    s.update(status='', story_again=False, story_step='outline', story_page='', **k)
    return core_story.create_story('x', steps)

kinds, cancel = [], []
core_story.LLMEngine = Reader
s = session(gui=True, story_step='outline', movie_length=None, **{**options, "image_model": 'none', "movie_size": 'none'})
os.unlink(s['story_json'])
e = typed()
d = data()
ok('automatic: asked first, once', e is None and kinds[0] == 'type' and kinds.count('type') == 1 and d['ebook_type'] == d['ebook_type_auto'] == 'technical', (e, kinds, alerts))
ok('nobody is looked for', 'people' not in kinds and d['characters'] == [] and d['dialogue'] == [] and len(d['scenes']) == 2, (kinds, d['characters']))
ok('the user is told', any(core.legends['ebook_type_technical'] in alert for alert in alerts), alerts)
e = typed()
ok('read already: nothing is asked', e is None and kinds == [] and data()['scenes'] == d['scenes'], kinds)
d['scenes'][1].update(locked=True, title='Mine')
json.dump(d, open(s['story_json'], 'w'))
cancel.append('scene')
e = typed(ebook_type='novel')
ok('another type, cancelled', e == core.legends['msg_conversion_cancelled'] and 'people' in kinds and data()['ebook_type'] == 'novel', (e, kinds))
cancel.clear()
e = typed()
ok('it goes on where it was, what is locked stays', e is None and [scene['title'] for scene in data()['scenes']] == ['Part', 'Mine'] and 'type' not in kinds, (e, kinds, data()['scenes']))
e = typed(ebook_type='auto')
ok('automatic again: the type told before', e is None and 'type' not in kinds and data()['ebook_type'] == 'technical' and any('technical' in alert.lower() for alert in alerts), (e, kinds))
e = typed(['outline'], ebook_type='novel')
ok('a page goes on with the type it has', e is None and kinds == [] and data()['ebook_type'] == 'technical', (e, kinds))
s['is_gui_process'] = False
e = typed(ebook_type='auto')
ok('the command line without --ebook_type', e is None and kinds == [] and data()['ebook_type'] == 'technical', (e, kinds))
d = {key: value for key, value in data().items() if key not in ('ebook_type', 'ebook_type_auto')}
json.dump(d, open(s['story_json'], 'w'))
s['is_gui_process'] = True
e = typed(['outline'], ebook_type='auto')
ok('a project made before there were types: as it was', e is None and kinds == [] and data()['ebook_type'] == 'novel' and data()['scenes'] == d['scenes'], (e, kinds))
json.dump({"scenes": 3}, open(s['story_json'], 'w'))
ok('a file that is wrong is told, not raised', isinstance(core_story.story_steps_of({**s, "image_model": 'auto', "movie_size": '480p'}), list) and 'b.story.json' in str(typed()))

######## the summaries, for the page of the interface

os.unlink(s['story_json'])
for i, block in enumerate(s['blocks_current']['blocks']):
    block.update(text=f'The bench {i} stands by the door and nobody sits there. ' * 20, sentences=[f'The bench {i} stands by the door and nobody sits there.'] * 20)
Reader.type = 'novel'
e = typed(ebook_type='novel')
told = lambda: [(entry['chapter'], entry['sentences']) for entry in data()['summaries']]
ok('each chapter, then the whole ebook, before the scenes', e is None and told() == [(0, ['The whole book.']), (1, ['Part 1.']), (2, ['Part 2.'])] and kinds.count('summary') == 3 and kinds.index('people') < kinds.index('summary') < kinds.index('scenes'), (e, kinds, told()))
e = typed()
ok('read already', e is None and 'summary' not in kinds and len(told()) == 3, kinds)
os.unlink(s['story_json'])
s['is_gui_process'] = False
s.update(story_step='', story_again=False)
kinds.clear()
e = core_story.convert_story('x', {"story_step": 'outline'})
ok('the command line has none: the movie does not need it', e[1] is True and 'summary' not in kinds and not data().get('summaries') and data()['scenes'], (e, kinds))
s['is_gui_process'] = True

######## how far the storyboard is

s.update(story_page='', story_step='', story_done='')
kinds.clear()
e = core_story.create_story('x', ['voices'])
ok('the furthest step', e is None and s['story_page'] == s['story_done'] == 'voices', (e, s['story_page'], s['story_done']))
e = core_story.create_story('x', ['outline'])
ok('one done again takes nothing off it', e is None and (s['story_page'], s['story_done']) == ('outline', 'voices'), (e, s['story_page'], s['story_done']))
core_story.LLMEngine = Writer

######## the first page of the interface

s = session(gui=True, story_step='outline', movie_length=None, image_model='none', movie_size='none', **{key: options[key] for key in ('image_style', 'music_style', 'llm_model', 'script_mode')})
d = data()
for scene in d['scenes']:
    scene.update(outline='leave_out', outline_locked=True, weight='main')
json.dump(d, open(s['story_json'], 'w'))
alerts.clear()
e = core_story.create_story('x', ['outline'])
ok('nothing left in the movie: told, its page opens', e is None and core.legends['error_outline_empty'] in alerts and s['story_page'] == 'outline' and s['status'] == core.status_tags['EDIT'], (e, alerts))
s['is_gui_process'] = False
ok('headless: it stops', core_story.create_story('x', ['outline']) == core.legends['error_outline_empty'])
finish()
