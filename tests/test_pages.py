# The pages of the storyboard after the chapters (test_chapters.py): the dialogue, the script, the voices, the pictures and the sounds. What
# the user corrects there stays by itself, without a box to tick, and what lets go of it. No browser: what their events answer
import atexit, json, os, shutil, tempfile

from typing import Any, Callable
from check import needs, finish, ok, work_dir

needs('torch', 'gradio', 'stanza', 'trainer')

import gradio as gr, numpy as np, soundfile as sf

from PIL import Image
from lib import conf

# a library of its own, see test_core.py
voices_dir = conf.voices_dir = tempfile.mkdtemp(prefix='e2v_test_', dir=conf.tmp_dir)
atexit.register(shutil.rmtree, voices_dir, ignore_errors=True)
for name in ('AdaOne', 'BeaTwo', 'CyThree', 'DiFour'):
    os.makedirs(f'{voices_dir}/eng/adult/female', exist_ok=True)
    with open(f'{voices_dir}/eng/adult/female/{name}.wav', 'wb') as f:
        f.write(b'RIFF')

from lib import core, gradio_story
from lib.classes.sounds import Sounds

class Session(dict):
    pass

class Context:
    sessions = {}

    def get_session(self, i:Any)->Any:
        return self.sessions[i]

core.context = gradio_story.context = Context()
alerts = []
core.show_alert = gradio_story.show_alert = lambda i, s: alerts.append(s['msg'])
gradio_story.exception_alert = lambda i, error: ok(f'no exception: {error}', False)
core.engine_default_voice = lambda i: None
path = f'{work_dir}/book.story.json'
ui = gradio_story.StoryInterface()
with gr.Blocks() as app:
    ui.build_options()
    ui.build_movie_player()
    ui.build_movie_edit()
    ui.build_pages()
    chain = lambda event, always=True: event
    ui.connect(
        gr.State('x'), gr.Textbox(), gr.Group(), gr.Dropdown(), gr.Dropdown(), gr.State(), chain, chain, chain, lambda i: gr.update(), lambda i: '', lambda kind, msg: msg
    )

def shot(i:str, text:str, speaker:str='')->dict:
    return {"id": i, "kind": 'speech' if speaker else 'narration', "speaker": speaker, "characters": [speaker] if speaker else [], "action": 'a door', "sentences": [text]}

def fresh(page:str)->Any:
    core.context.sessions['x'] = Session(
        id='x', status=core.status_tags['EDIT'], story_page=page, story_json=path, story_step='', story_again=False, story_scope='', process_dir=work_dir, filename_noext='book',
        cancellation_requested=False, is_gui_process=True, image_model='auto', movie_size='720p', movie_motion='all', movie_sound='all', ebook_type='auto', image_style='auto', metadata={"title": 'Book'}, ebook='book.epub',
        language='eng', translate_enabled=False, translate=None, voice=None, custom_model=None, tts_engine='xtts', voice_dir=f'{work_dir}/v',
        blocks_current={"blocks": [{"id": 'a', "keep": True, "title": 'The door', "text": 'Ann opens it. “Come in!” “No!”'}]}
    )
    json.dump({
        "characters": [{"id": x[0].lower(), "name": x, "gender": 'female', "age": 'adult', "appearance": f'{x} is tall'} for x in ('Ann', 'Bea')],
        "dialogue": [{"id": 'l1', "chapter": 1, "speaker": 'Ann', "text": 'Come in!', "spans": [[10, 16]]}, {"id": 'l2', "chapter": 1, "speaker": 'Bea', "text": 'No!', "spans": [[16, 18]]}],
        "places": [{"name": 'House', "look": 'a red house'}],
        "scenes": [
            {"id": 's1', "chapter": 1, "title": 'Door', "place": 'House', "mood": 'calm', "characters": ['Ann'], "shots": [shot('h1', 'Ann opens it.'), shot('h2', 'Come in!', 'Ann')]},
            {"id": 's2', "chapter": 1, "title": 'No', "place": 'House', "characters": ['Bea'], "shots": [shot('h3', 'No!', 'Bea')]}
        ],
        "voices": [{"name": '', "file": '', "sheet": ''}, *({"name": x, "file": f'eng/adult/female/{file}.wav', "sheet": 'female, adult'} for x, file in (('Ann', 'AdaOne'), ('Bea', 'BeaTwo')))]
    }, open(path, 'w'))
    return core.context.sessions['x']

data = lambda: json.load(open(path))

class Page:
    # what the browser has of a page: the values of its components, changed by each answer
    def __init__(self, page:str, opened:tuple, outputs_edit:list, outputs:list, change:Callable[..., tuple], hidden:list, sheet:list)->None:
        # hidden: what its events send before the value of their own field, sheet: after it
        self.shown, self.outputs, self.change, self.hidden, self.sheet = {}, outputs, change, hidden, sheet
        self.session = fresh(page)
        self.take(outputs_edit, opened[0](*opened[1:]))

    def take(self, outputs:list, answer:tuple)->None:
        assert len(outputs) == len(answer), (len(outputs), len(answer))
        for component, update in zip(outputs, answer):
            self.shown.setdefault(component.elem_id, {}).update(update if isinstance(update, dict) else {"value": update})

    def __getitem__(self, elem_id:str)->Any:
        return self.shown[elem_id].get('value')

    def choices(self, elem_id:str)->list:
        return [label for label, _ in self.shown[elem_id]['choices']]

    def values(self, components:list)->list:
        return [self.shown[component.elem_id].get('value') for component in components]

    def do(self, action:str, *value, **typed)->None:
        for elem_id, text in typed.items():
            self.shown[elem_id]['value'] = text
        self.take(self.outputs, self.change('x', action, *self.values(self.hidden), *value, *self.values(self.sheet)))

######## no box

boxes = [block.elem_id for block in app.blocks.values() if 'locked' in str(getattr(block, 'elem_id', ''))]
ok('no box to lock anything', not boxes, boxes)

######## the dialogue

p = Page('dialogue', (ui._edit_dialogue, 'x'), ui.outputs_edit_dialogue, ui.outputs_dialogue_page, ui._change_dialogue_page, [ui.gr_dialogue_page], [ui.gr_dialogue_all])
ok('dialogue: nothing corrected yet', p.choices('gr_dialogue_list') == ['Ann: Come in!', 'Bea: No!'] and p['gr_dialogue_speaker'] == 'Ann', p.choices('gr_dialogue_list'))
p.do('speaker', 'Bea')
ok('dialogue: a corrected line stays', p.choices('gr_dialogue_list') == ['🔒 Bea: Come in!', 'Bea: No!'] and [line['locked'] for line in data()['dialogue']] == [True, False], p.choices('gr_dialogue_list'))
p.do('line', 'l2')
ok('dialogue: not the one that is looked at', p['gr_dialogue_speaker'] == 'Bea' and [line['locked'] for line in data()['dialogue']] == [True, False], data()['dialogue'])

######## the script

p = Page('scenes', (ui._edit_scenes, 'x', ''), ui.outputs_edit_scenes, ui.outputs_scenes_page, ui._change_scenes_page, [ui.gr_scene_id, ui.gr_shot_id], [*ui.scene_sheet, *ui.shot_sheet])
ok('script: its sheets', (p['gr_scene_mood'], p['gr_shot_keep'], p['gr_shot_kind'], p['gr_shot_action']) == ('calm', True, 'narration', 'a door'), p.shown['gr_shot_keep'])
locked = lambda: [bool(scene.get('locked')) for scene in data()['scenes']]
p.do('scene', 's2', 'h1', None)
ok('script: a scene only looked at is not kept', locked() == [False, False] and p.choices('gr_scene_list') == ['1.1 Door (2)', '1.2 No (1)'] and p['gr_scene_id'] == 's2', p.choices('gr_scene_list'))
p.do('save', 's2', 'h3', None, gr_scene_mood='angry')
ok('script: a corrected one is', locked() == [False, True] and data()['scenes'][1]['mood'] == 'angry' and p.choices('gr_scene_list')[1].startswith('🔒 '), p.choices('gr_scene_list'))
p.do('scene', 's1', 'h3', None)
p.do('shot', 's1', 'h2', None, gr_shot_action='a hand on the door')
ok('script: with a corrected shot too', locked() == [True, True] and data()['scenes'][0]['shots'][0]['action'] == 'a hand on the door', data()['scenes'][0]['shots'])
ui._leave_scenes('x', 'again_scene', 0, *p.values([*p.hidden, *p.sheet]))
ok('script: the ⇄ of a scene is for it, corrected or not', p.session['story_again'] == 's1' and locked() == [True, True], p.session['story_again'])

######## the voices

p = Page('voices', (ui._edit_voices, 'x', 'Ann'), ui.outputs_edit_voices, ui.outputs_voices_page, ui._change_voices_page, [ui.gr_voices_name], ui.voices_sheet)
files = lambda: {entry['name']: entry['file'].split('/')[-1] for entry in data()['voices']}
ok('voices: its sheet', p['gr_voices_file'].endswith('AdaOne.wav') and p['gr_voices_narrate'] is True and p['gr_voices_lines'] == 'Come in!', p.shown['gr_voices_narrate'])
picked = 'eng/adult/female/CyThree.wav'
p.do('save', 'Ann', gr_voices_file=picked)
ok('voices: a picked one is kept', files()['Ann'] == 'CyThree.wav' and [x.startswith('🔒 ') for x in p.choices('gr_voices_list')] == [False, True, False], p.choices('gr_voices_list'))
p.do('again_all', 'Ann')
ok('voices: the ⇄ of the list picks the others', files()['Ann'] == 'CyThree.wav' and files()['Bea'] != 'BeaTwo.wav', files())
p.do('again', 'Ann')
ok('voices: its own ⇄ lets go of it', files()['Ann'] != 'CyThree.wav' and not any(entry['locked'] for entry in data()['voices']) and '🔒' not in ''.join(p.choices('gr_voices_list')), data()['voices'])
p.do('save', 'Ann', gr_voices_narrate=False)
ok('voices: the off voice', data()['narrate'] is False and data()['narrate_speeches'] is True and p.shown['gr_voices_asides']['interactive'] is False)

######## the pictures

Image.new('RGB', (64, 64), 'red').save(f'{work_dir}/mine.png')
p = Page('looks', (ui._edit_images, 'x', '', ''), ui.outputs_edit_images, ui.outputs_images_page, ui._change_images_page, [ui.gr_images_group_id, ui.gr_images_id], ui.images_sheet)
captions = lambda: [caption for _, caption in p['gr_images_gallery']]
ok('looks: none drawn yet', captions() == ['⇄ Ann', '⇄ Bea'] and p['gr_images_id'] == 'character:a', captions())
p.do('own', f'{work_dir}/mine.png')
ok('looks: a picture of the user is kept', captions() == ['🔒 Ann', '⇄ Bea'] and data()['characters'][0]['picture']['locked'], captions())
p.do('select', 1, gr_images_text='a tall woman in a red coat')
ok('looks: the text goes to the picture shown', data()['characters'][0]['picture']['text'] == 'a tall woman in a red coat' and p['gr_images_id'] == 'character:b' and p['gr_images_text'] == '', data()['characters'][0]['picture'])
p.do('select', 0)
p.do('clear', None)
ok('looks: taken off, drawn again', captions() == ['⇄ Ann', '⇄ Bea'] and not data()['characters'][0]['picture']['locked'] and p['gr_images_text'] == 'a tall woman in a red coat', captions())
p.do('group', 'place:')
ok('looks: the places', captions() == ['⇄ House'], captions())
p = Page('images', (ui._edit_images, 'x', '', ''), ui.outputs_edit_images, ui.outputs_images_page, ui._change_images_page, [ui.gr_images_group_id, ui.gr_images_id], ui.images_sheet)
p.do('save', None, gr_images_light='low sun', gr_images_motion='moves', gr_images_motion_text='the door opens')
first = data()['scenes'][0]
ok('pictures: the light and the motion of a shot', first['light']['text'] == 'low sun' and (first['shots'][0]['motion']['mode'], first['shots'][0]['motion']['text']) == ('moves', 'the door opens') and p['gr_images_motion_text'] == 'the door opens', first)

######## the sounds

sf.write(f'{work_dir}/rain.wav', np.random.default_rng(0).normal(0, 0.1, 48000 * 3).astype('float32'), 48000)
p = Page('sounds', (ui._edit_sounds, 'x', ''), ui.outputs_edit_sounds, ui.outputs_sounds_page, ui._change_sounds_page, [ui.gr_sounds_id], ui.sounds_sheet)
p.do('save', None, gr_sounds_music_on=False, gr_sounds_ambience_text='rain on the roof')
first = data()['scenes'][0]
ok('sounds: each kind has its own fields', (first['music']['on'], first['ambience']['on'], first['music']['text'], first['ambience']['text']) == (False, True, '', 'rain on the roof'), first)
p.do('own_ambience', f'{work_dir}/rain.wav')
first = data()['scenes'][0]
ok('sounds: a file of the user is kept', first['ambience']['locked'] and Sounds.is_own(first['ambience']) and not first['music'].get('locked') and p['gr_sounds_ambience_player'], first)
p.do('select', 's2')
ok('sounds: the next scene has none of it', p['gr_sounds_id'] == 's2' and p['gr_sounds_ambience_text'] == '' and p['gr_sounds_music_on'] is True and p['gr_sounds_ambience_player'] is None)
ok('nothing went wrong', not alerts, alerts)
finish()
