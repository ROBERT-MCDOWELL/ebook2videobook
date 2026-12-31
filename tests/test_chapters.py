# The page of the chapters in the interface: its chapter, its style, its characters and its scenes, and where its buttons go. No browser:
# what its events answer
import json, os

from typing import Any
from check import needs, finish, ok, work_dir

needs('torch', 'gradio', 'stanza', 'trainer')

import gradio as gr

from PIL import Image
from lib import core, core_story, gradio_story, output_formats
from lib.classes.pictures import Pictures
from lib.classes.story import Story
from lib.conf_ebook import ebook_types
from lib.conf_image import image_styles
from lib.conf_sound import music_styles
from lib.conf_llm import story_first_steps
from lib.lang import legends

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

def shot(i:str, text:str, speaker:str='', characters:tuple=(), **k)->dict:
    return {"id": i, "kind": 'speech' if speaker else 'narration', "speaker": speaker, "characters": list(characters), "sentences": [text], **k}

def fresh(**k)->Any:
    # three chapters, the second one is not in the movie: Ann in the first one, Bea in the last one, Cy in none
    session = Session(
        id='x', status=core.status_tags['EDIT'], story_page='outline', story_json=path, story_step='', story_again=False, story_scope='', process_dir=work_dir, filename_noext='book',
        cancellation_requested=False, is_gui_process=True, image_model='auto', movie_size='720p', movie_motion='none', movie_sound='none', ebook_type='auto', image_style='auto', metadata={"title": 'Book'}, ebook='book.epub',
        blocks_current={"blocks": [
            {"id": 'a', "keep": True, "title": 'The door', "text": 'Ann opens it. “Come in!”'}, {"id": 'n', "keep": False, "text": 'Not this one.'}, {"id": 'e', "keep": True, "text": ' '},
            {"id": 'b', "keep": True, "text": '[pause]It rains on the harbour and Bea waits for the boat that never comes back.'}
        ]}
    )
    session.update(k)
    core.context.sessions['x'] = session
    json.dump({
        "characters": [{"id": x[0].lower(), "name": x, "gender": 'female', "age": 'adult', "appearance": f'{x} is tall'} for x in ('Ann', 'Bea', 'Cy')],
        "dialogue": [{"id": 'l', "chapter": 1, "speaker": 'Ann', "text": 'Come in!', "spans": [[10, 16]]}],
        "places": [{"name": 'House', "look": 'a red house'}, {"name": 'Harbour', "look": 'grey water'}],
        "scenes": [
            {"id": 's1', "chapter": 1, "title": 'Door', "place": 'House', "weight": 'main', "characters": ['Ann'], "shots": [shot('h1', 'Ann opens it.', characters=['Ann']), shot('h2', 'Come in!', 'Ann', ['Ann'])]},
            {"id": 's2', "chapter": 3, "title": 'Rain', "place": 'Harbour', "weight": 'useful', "characters": ['Bea'], "shots": [shot('h3', 'It rains.', characters=['Bea'])]},
            {"id": 's3', "chapter": 3, "title": 'Boat', "place": 'House', "weight": 'extra', "characters": [], "shots": [shot('h4', 'No boat.')]}
        ]
    }, open(path, 'w'))
    return session

data = lambda: json.load(open(path))
names = lambda components: [component.elem_id for component in components]

class Page:
    # what the browser has: the values of the components, changed by each answer
    def __init__(self)->None:
        self.shown = {}
        self.take(ui.outputs_edit_story, ui.edit_story('x'))

    def take(self, outputs:list, answer:tuple)->None:
        assert len(outputs) == len(answer), (len(outputs), len(answer))
        for component, update in zip(outputs, answer):
            self.shown.setdefault(component.elem_id, {}).update(update if isinstance(update, dict) else {"value": update})

    def __getitem__(self, elem_id:str)->Any:
        return self.shown[elem_id].get('value')

    @property
    def page(self)->dict:
        return json.loads(self['gr_story_page'])

    def choices(self, elem_id:str)->list:
        return [label for label, _ in self.shown[elem_id]['choices']]

    def sheet(self)->list:
        return [self.shown[component.elem_id].get('value') for component in ui.chapter_sheet]

    def do(self, action:str, value:Any=None, **typed)->None:
        for elem_id, text in typed.items():
            self.shown[elem_id]['value'] = text
        self.take(ui.outputs_story_page, ui._change_story_page('x', action, self['gr_story_page'], value, *self.sheet()))

    def leave(self, action:str, **typed)->Any:
        for elem_id, text in typed.items():
            self.shown[elem_id]['value'] = text
        return ui._leave_story('x', action, 5, self['gr_story_page'], *self.sheet())[-1]

######## what it shows

s = fresh()
ok('a tooltip for each of its buttons', all(f'tooltip_{name}' in legends for name in ui.tooltips_buttons) and set(ui.tooltips_buttons) <= {getattr(block, 'elem_id', None) for block in app.blocks.values()})
labels = ui.update_labels()
ok('labels in their order', len(labels) == len(ui.labeled) and not [component.elem_id for component, update in zip(ui.labeled, labels) if update.get('label') and update['label'] != component.label])
ok('its sheets', len(ui.chapter_sheet) == len(gradio_story.chapter_fields) + len(gradio_story.story_fields) + len(gradio_story.outline_fields) - 1)
# a list sends its event twice for one pick: what the server has already changed must not be refused the second time (CheckboxGroup.preprocess())
ok('nothing it sends has other choices in another chapter', not {ui.gr_outline_shots, ui.gr_story_list, ui.gr_outline_list} & set(ui.chapter_sheet))
p = Page()
ok('the first chapter', p.page == {"chapter": 1, "character": 'a', "scene": 's1'} and p['gr_story_chapter'] == 1, p.page)
ok('the chapters in the movie', p.choices('gr_story_chapter') == ['The whole movie (2)', '1. The door', '2. It rains on the harbour and Bea waits for the boat…'], p.choices('gr_story_chapter'))
ok('who is there, and who is nowhere', p.choices('gr_story_list') == ['Ann', 'Cy'], p.choices('gr_story_list'))
ok('its scenes', len(p.choices('gr_outline_list')) == 1 and '1.1 Door' in p.choices('gr_outline_list')[0], p.choices('gr_outline_list'))
ok('its place', p['gr_outline_look'] == 'a red house' and p.shown['gr_outline_look']['label'] == 'Place: House' and '2 (1.1, 2.2)' in p.shown['gr_outline_look']['info'], p.shown['gr_outline_look'])
styles = p.shown['gr_story_style']['choices']
ok('auto, then cinematic, 3D and cartoon', [label for label, _ in styles[:4]] == ['Auto (Style: automatic)', 'Style: Cinematic', 'Style: 3D animation', 'Style: Cartoon'] and len(styles) == len(image_styles) + 1, styles)
options = ('gr_story_style', 'gr_story_motion', 'gr_story_sound')
sound_options = ('gr_story_music_style', 'gr_story_music_volume', 'gr_story_ambience_volume')
ok('auto for all of them, what it is told', all(p[i] == 'auto' and p.shown[i]['visible'] for i in options) and [p.choices(i)[0] for i in options[1:]] == ['Auto (Motion: slow zoom)', 'Auto (Sound: voices only)'], [p.choices(i)[0] for i in options])
ok('how long both are', len(p['gr_outline_total'].split('\n')) == 2 and '1 of 1 scenes' in p['gr_outline_total'] and '3 of 3 scenes' in p['gr_outline_total'], p['gr_outline_total'])
p.do('chapter', 3)
ok('the last one', p.page == {"chapter": 3, "character": 'b', "scene": 's2'} and p.choices('gr_story_list') == ['Bea', 'Cy'] and len(p.choices('gr_outline_list')) == 2, p.page)
p.do('chapter', 0)
ok('the whole movie', p.choices('gr_story_list') == ['Ann', 'Bea', 'Cy'] and len(p.choices('gr_outline_list')) == 3 and p.page['character'] == 'b' and len(p['gr_outline_total'].split('\n')) == 1, p.page)
ok('its options are on the main page', not any(p.shown[i]['visible'] for i in options))
ok('nothing changed by looking', data()['characters'][0].get('locked') is None and 'chapter_options' not in data())
p = Page()
p.take(ui.outputs_edit_story, ui.edit_story('x', json.dumps({"chapter": 3, "character": 'zz', "scene": 's3'})))
ok('back on the chapter shown before', p.page == {"chapter": 3, "character": 'b', "scene": 's3'}, p.page)
ok('not on one that is gone', json.loads(ui.edit_story('x', json.dumps({"chapter": 2}))[5])['chapter'] == 1)
s['story_page'] = 'scenes'
ok('another page is shown', all(update == gr.update() for update in ui.edit_story('x')))

######## what is corrected there

s = fresh()
p = Page()
p.do('save', gr_story_style='cartoon', gr_story_motion='all')
ok('its own style and motion', data()['chapter_options'] == {"1": {"image_style": image_styles['cartoon'], "movie_motion": 'all'}} and data()['image_style'] == '' and (p['gr_story_style'], p['gr_story_motion'], p['gr_story_sound']) == ('cartoon', 'all', 'auto'), data()['chapter_options'])
p.do('chapter', 3, gr_story_style='3D', gr_story_sound='music')
ok('a name typed, and nothing for the next chapter', data()['chapter_options'] == {"1": {"image_style": image_styles['3d'], "movie_motion": 'all', "movie_sound": 'music'}} and all(p[i] == 'auto' for i in options), data()['chapter_options'])
s.update(movie_motion='speech', movie_sound='all')
p.do('save', gr_story_style='paper cut-out, warm light')
ok('the main page changes: the others follow it', p.choices('gr_story_motion')[0] == 'Auto (Motion: who speaks)' and p.choices('gr_story_sound')[0] == 'Auto (Sound: music and ambience)' and p['gr_story_style'] == 'paper cut-out, warm light')
p.do('chapter', 1)
ok('the first one keeps its own', (p['gr_story_style'], p['gr_story_motion'], p['gr_story_sound']) == ('3d', 'all', 'music'))
p.do('chapter', 0)
p.do('chapter', 1, gr_story_style='noir')
ok('the whole movie changes nothing', set(data()['chapter_options']) == {'1', '3'} and data()['image_style'] == '' and p['gr_story_style'] == '3d', data()['chapter_options'])
shown = lambda: [p.shown[i]['visible'] for i in sound_options]
ok('the music of a chapter that has some, on auto', shown() == [True, True, False] and all(p[i] == 'auto' for i in sound_options) and [p.choices(i)[0] for i in sound_options] == ['Auto (Music: automatic)', 'Auto (Music volume: 100 %)', 'Auto (Ambience volume: 100 %)'], [p.choices(i)[0] for i in sound_options])
p.do('save', gr_story_music_style=music_styles['gothic'], gr_story_music_volume='37 %')
ok('picked, and typed', data()['chapter_options']['1']['music_style'] == music_styles['gothic'] and data()['chapter_options']['1']['music_volume'] == 37 and p['gr_story_music_volume'] == 37 and 'Music volume: 37 %' in p.choices('gr_story_music_volume'), data()['chapter_options'])
p.do('chapter', 3, gr_story_music_volume=0)
ok('0 is a volume, not auto', data()['chapter_options']['1']['music_volume'] == 0 and p['gr_story_music_volume'] == p['gr_story_music_style'] == 'auto' and shown() == [True, True, True], data()['chapter_options'])
p.do('chapter', 1, gr_story_sound='none')
p.do('chapter', 3)
ok('none is heard: none of them', shown() == [False, False, False])
p.do('chapter', 1, gr_story_sound='auto')
ok('it still has its own', p['gr_story_music_style'] == music_styles['gothic'] and p['gr_story_music_volume'] == 0)
p.do('save', gr_story_music_style='', gr_story_music_volume='nothing')
ok('auto again, not by its number', not {'music_style', 'music_volume'} & set(data()['chapter_options']['1']), data()['chapter_options'])
p.do('save', gr_story_style='', gr_story_motion='auto', gr_story_sound='auto')
ok('as the movie again', set(data()['chapter_options']) == {'3'} and p['gr_story_style'] == 'auto', data()['chapter_options'])
p.do('scene', 's1', gr_outline_look='a blue house', gr_story_appearance='Ann is small', gr_outline_summary='She lets him in')
d = data()
ok('all the sheets at once', d['places'][0]['look'] == 'a blue house' and d['places'][0]['locked'] and d['characters'][0]['appearance'] == 'Ann is small' and d['characters'][0]['locked'] and d['scenes'][0]['summary'] == 'She lets him in', d['places'])
p.do('chapter', 3)
p.do('scene', 's3')
ok('the same place in another chapter', p['gr_outline_look'] == 'a blue house')
p.do('outline', gr_outline_choice='leave_out')
ok('a scene left out', data()['scenes'][2]['outline'] == 'leave_out' and data()['scenes'][2]['outline_locked'] and '1 of 2 scenes' in p['gr_outline_total'], p['gr_outline_total'])
p.do('chapter', 1)
p.do('outline', gr_outline_choice='shorten')
ok('its shots', p.shown['gr_outline_shots']['visible'] and p['gr_outline_shots'] == ['h1', 'h2'] and len(p.shown['gr_outline_shots']['choices']) == 2, p.shown['gr_outline_shots'])
p.do('shots', ['h2'])
ok('one is not read', [x.get('keep', True) for x in data()['scenes'][0]['shots']] == [False, True] and p['gr_outline_shots'] == ['h2'])
p.do('save')
ok('it stays with another event', p['gr_outline_shots'] == ['h2'])
marks = lambda: [label.split(' ')[:2] for label in p.choices('gr_outline_list')]
own = lambda i: (data()['scenes'][i]['outline'], bool(data()['scenes'][i].get('outline_locked')))
ok('the choice of the user is marked', p['gr_outline_choice'] == 'shorten' and marks() == [['✂', '🔒']] and p.choices('gr_outline_choice') == ['Auto (All of it)', 'All of it', 'Shortened', 'Left out'], (marks(), p.choices('gr_outline_choice')))
for _ in range(2):
    # gradio may send it twice
    p.do('outline', gr_outline_choice='auto')
    ok('auto: what the length of the movie gives it, all of its shots', own(0) == ('keep', False) and p['gr_outline_choice'] == 'auto' and marks() == [['✔', '1.1']] and all(x.get('keep', True) for x in data()['scenes'][0]['shots']), (own(0), marks()))
p.do('outline', gr_outline_choice='keep')
ok('the same as auto, but chosen', own(0) == ('keep', True) and p['gr_outline_choice'] == 'keep' and marks() == [['✔', '🔒']], (own(0), marks()))
p.do('scene', 's1')
ok('only its own event changes it', own(0) == ('keep', True))
d = data()
d['scenes'][0].update(outline_locked=False, locked=True)
json.dump(d, open(path, 'w'))
p.do('save')
ok('one corrected on the page of the script is marked too: ⇄ keeps it', marks() == [['✔', '🔒']] and p['gr_outline_choice'] == 'auto', marks())
p.do('chapter', 3)
p.do('scene', 's3')
alerts.clear()
p.do('chapter', 1, gr_story_name='')
ok('a name is missing: told, its chapter stays', p.page['chapter'] == 3 and alerts == [legends['error_story_name']] and 'value' in p.shown['gr_story_name'] and p['gr_story_name'] == '' and data()['characters'][1]['name'] == 'Bea', (p.page, alerts))
p.do('scene', 's2')
ok('its scenes can be looked at', p.page['scene'] == 's2' and p['gr_story_name'] == '')
p.do('remove')
ok('and it can go', [c['name'] for c in data()['characters']] == ['Ann', 'Cy'] and p['gr_story_name'] == 'Cy' and data()['scenes'][1]['characters'] == [], p.page)
p.do('add')
ok('a new one is shown in every chapter', p['gr_story_name'] == legends['story_new_character'] and data()['characters'][-1]['locked'], p.page)
p.do('chapter', 1)
ok('also there', legends['story_new_character'] in ' '.join(p.choices('gr_story_list')), p.choices('gr_story_list'))
photo = f'{work_dir}/photo.png'
Image.new('RGB', (40, 40), 'red').save(photo)
p.do('own_place', photo)
place = data()['places'][0]
ok('a picture of the place', Pictures.is_own({"file": place['picture']['file']}) and p['gr_outline_picture'] and p['gr_story_picture'] is None, place)
p.do('clear_place', photo)
ok('taken off', data()['places'][0]['picture']['file'] == '' and p['gr_outline_picture'] is None)
p.do('character', 'a')
p.do('own', photo)
ok('and of a character', p['gr_story_picture'] and data()['characters'][0]['picture']['locked'])
other = f'{work_dir}/other.json'
s['ebook_type'] = 'technical'
json.dump({"characters": [{"id": 'z', "name": 'Zoe'}], "chapter_options": {"3": {"image_style": 'cartoon'}}, "image_style": 'ink', "scenes": [{"chapter": 1, "title": 'New', "shots": [shot('n1', 'Ann opens it.')]}]}, open(other, 'w'))
p.do('upload', other)
ok('a project file', [c['name'] for c in data()['characters']] == ['Zoe'] and data()['chapter_options'] == {"3": {"image_style": image_styles['cartoon']}} and p.page['chapter'] == 1 and p['gr_story_name'] == 'Zoe', p.page)
ok('its type and its style on the main page: not read again', (s['ebook_type'], s['image_style'], data()['ebook_type'], data()['image_style']) == ('novel', 'ink', 'novel', 'ink') and p.choices('gr_story_style')[0] == 'Auto (Style: ink)', (s['ebook_type'], s['image_style']))
alerts.clear()
json.dump({"characters": [{"name": ''}]}, open(other, 'w'))
p.do('upload', other)
ok('not a good one', len(alerts) == 1 and [c['name'] for c in data()['characters']] == ['Zoe'], alerts)
ok('without pictures: none of them', fresh(image_model='none') and not any(Page().shown[i]['visible'] for i in options))
ok('without a movie: the style only', fresh(movie_size='none') and [Page().shown[i]['visible'] for i in options] == [True, False, False])

######## the options of the main page

s = fresh(movie_motion='all', movie_sound='music', image_style='Cartoon')
updates = {component.elem_id: update for component, update in ui.update_options('x').items()}
ok('its components in their order', list(updates) == names(ui.options) and names(ui.options)[:5] == ['gr_story_enabled', 'gr_ebook_type', 'gr_llm_model', 'gr_image_model', 'gr_image_style'], list(updates))
ok('the types', [label for label, _ in updates['gr_ebook_type']['choices']][:2] == ['Ebook type: automatic', 'Ebook type: Novel'] and len(updates['gr_ebook_type']['choices']) == len(ebook_types) + 1 and updates['gr_ebook_type']['value'] == 'auto', updates['gr_ebook_type'])
ok('the styles', [label for label, _ in updates['gr_image_style']['choices']][:4] == ['Style: automatic', 'Style: Cinematic', 'Style: 3D animation', 'Style: Cartoon'] and updates['gr_image_style']['value'] == 'cartoon' and updates['gr_image_style']['visible'], updates['gr_image_style'])
ok('a legend for each', all(f'image_style_{name}' in legends for name in image_styles) and all(f'ebook_type_{name}' in legends for name in ebook_types))
ok('a wrong type is automatic', fresh(ebook_type='nothing') and ui.update_options('x')[ui.gr_ebook_type]['value'] == 'auto')
ok('no pictures: no style', all(update.get('visible') is False for update in gradio_story._change_gr_image_model('x', 'none')) and ui.update_options('x')[ui.gr_image_style]['visible'] is False)

pick = lambda enabled: (gradio_story._change_gr_story_enabled('x', enabled), s['output_format'])
s = fresh(story_enabled=False, output_format='mp3')
ok('without the storyboard: every output format', ui.update_output_format('x') == gr.update(choices=output_formats, value='mp3'))
ok('with it: the ones that carry video', pick(True) == (gr.update(choices=['mp4', 'mov', 'webm'], value='mp4'), 'mp4'), s['output_format'])
ok('the same when the page is opened again', ui.update_output_format('x') == gr.update(choices=['mp4', 'mov', 'webm'], value='mp4'))
ok('without it again: the one that was hidden', pick(False) == (gr.update(choices=output_formats, value='mp3'), 'mp3') and s['audio_format'] == '', s['output_format'])
s = fresh(story_enabled=False, output_format='webm')
ok('one with video stays, both ways', pick(True)[1] == 'webm' and pick(False)[1] == 'webm', s['output_format'])

######## the page of the sounds has them too

def heard(action:str, value:Any=None, **typed)->dict:
    # an event of this page, then what it shows
    for elem_id, text in typed.items():
        on_sounds[elem_id] = {**on_sounds[elem_id], "value": text}
    answer = ui._change_sounds_page('x', action, on_sounds['gr_sounds_id']['value'], value, *[on_sounds[component.elem_id].get('value') for component in ui.sounds_sheet])
    for component, update in zip(ui.outputs_sounds_page, answer):
        on_sounds[component.elem_id or f'part{id(component)}'] = {**on_sounds.get(component.elem_id, {}), **(update if isinstance(update, dict) else {"value": update})}
    return on_sounds

s = fresh(story_page='sounds', movie_sound='all')
d = data()
d.update(chapter_options={"3": {"music_volume": 50}}, music_style=music_styles['war'])
json.dump(d, open(path, 'w'))
on_sounds = {component.elem_id: {"value": None} for component in ui.sounds_sheet}
on_sounds['gr_sounds_id'] = {"value": ''}
own = ('gr_sounds_own_music_style', 'gr_sounds_own_music_volume', 'gr_sounds_own_ambience_volume')
answer = ui._edit_sounds('x', '')
for component, update in zip(ui.outputs_edit_sounds, answer):
    on_sounds[component.elem_id] = update if isinstance(update, dict) else {"value": update}
ok('its first scene, on auto', [on_sounds[i]['value'] for i in own] == ['auto'] * 3 and [on_sounds[i]['label'] for i in own] == ['Only chapter 1'] * 3 and on_sounds[own[0]]['choices'][0][0] == 'Auto (Music: War)', [on_sounds[i] for i in own][0])
heard('select', 's2', gr_sounds_own_music_style='solo cello')
ok('kept for the chapter of the scene that was shown', data()['chapter_options'] == {"1": {"music_style": 'solo cello'}, "3": {"music_volume": 50}}, data()['chapter_options'])
ok('the other one has its own', [on_sounds[i]['value'] for i in own] == ['auto', 50, 'auto'] and on_sounds[own[0]]['label'] == 'Only chapter 2', [on_sounds[i]['value'] for i in own])
heard('save', gr_sounds_music_volume=80, gr_sounds_own_ambience_volume=125)
ok('the movie and the chapter apart', data()['music_volume'] == 80 and data()['ambience_volume'] == 100 and data()['chapter_options']['3'] == {"music_volume": 50, "ambience_volume": 125}, data()['chapter_options'])
heard('select', 's1')
ok('the auto of the others follows the movie', on_sounds[own[1]]['choices'][0][0] == 'Auto (Music volume: 80 %)' and on_sounds[own[0]]['value'] == 'solo cello', on_sounds[own[1]]['choices'][0])

######## where it goes

asked = []
gradio_story.create_story = lambda session_id, steps: asked.append(steps)
s = fresh()
ui.start('x')
ok('its first page: the three steps', asked == [story_first_steps] and s['story_step'] == 'outline', asked)

def next_steps()->list:
    asked.clear()
    gradio_story._create_story('x')
    return asked[0]

for action, step, again, steps in (
    ('dialogue', 'dialogue', False, ['dialogue']), ('again', 'characters', True, ['characters', 'outline']), ('again_scenes', 'outline', True, ['outline']), ('fit', 'outline', False, ['outline']), ('confirm', 'scenes', False, ['scenes'])
):
    s = fresh()
    event = Page().leave(action)
    ok(f'{action}: the next step', (s['story_step'], s['story_again'], s['story_page'], event) == (step, again, '', 6) and next_steps() == steps, (s['story_step'], s['story_again'], event, asked))
    ok(f'{action}: the characters are fixed when it goes on', all(c['locked'] for c in data()['characters']) == (action == 'confirm'))
s = fresh()
event = Page().leave('cancel', gr_story_style=image_styles['3d'])
ok('back to the main page, saved', event == 5 and s['status'] == core.status_tags['READY'] and data()['chapter_options'] == {"1": {"image_style": image_styles['3d']}}, (event, s['status']))
s = fresh()
Page().leave('confirm', gr_outline_length=1)
ok('another length: seen first', s['story_step'] == 'outline' and data()['movie_length'] == 1)
s = fresh()
p = Page()
for scene in ('s1', 's2', 's3'):
    p.do('chapter', 0)
    p.do('scene', scene)
    p.do('outline', gr_outline_choice='leave_out')
alerts.clear()
ok('nothing left: it stays', p.leave('confirm') == gr.update() and alerts == [legends['error_outline_empty']] and s['story_page'] == 'outline', alerts)
s = fresh(story_page='dialogue')
ok('the dialogue goes back to the chapters', ui._leave_dialogue('x', 'cancel', 2)[-1] == 3 and s['story_step'] == 'outline' and next_steps() == ['outline'])
s = fresh(story_page='dialogue')
ok('or is read again and shown', ui._leave_dialogue('x', 'again', 2)[-1] == 3 and s['story_again'] and next_steps() == ['dialogue'])
finish()
