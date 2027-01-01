# The storyboard in the interface: the whole movie on top, the list of its chapters, what a chapter has of its own, its characters and its
# scenes, and the step each button starts. test_panel.py has the voices, the shots, the pictures and the sounds
import json

from check import needs, finish, ok, work_dir

needs('torch', 'gradio', 'stanza', 'trainer')

import gradio as gr

from PIL import Image
from storyboard import Page, alerts, app, change, data, fresh, path, shot, ui
from lib import core, gradio_story, output_formats
from lib.classes.pictures import Pictures
from lib.conf_ebook import ebook_types
from lib.conf_image import image_styles
from lib.conf_motion import default_motion_model, motion_movers, movie_motions
from lib.conf_sound import music_styles
from lib.conf_llm import story_first_steps
from lib.lang import legends, ui_language

names = lambda components: [component.elem_id for component in components]

######## what it shows

s = fresh()
ok('a tooltip for each of its buttons', all(f'tooltip_{name}' in legends for name in ui.tooltips_buttons) and set(ui.tooltips_buttons) <= {getattr(block, 'elem_id', None) for block in app.blocks.values()})
buttons = {block.elem_id for block in app.blocks.values() if isinstance(block, (gr.Button, gr.UploadButton)) and 'hide-elem' not in (block.elem_classes or [])}
ok('and each of its buttons has one', buttons == set(ui.tooltips_buttons), buttons ^ set(ui.tooltips_buttons))
labels = ui.update_labels()
ok('labels in their order', len(labels) == len(ui.labeled) and not [component.elem_id for component, update in zip(ui.labeled, labels) if update.get('label') and update['label'] != component.label])
# in the language of the user from the start and after another one is picked
kept = {component.elem_id for component in ui.labeled}
told = {block.elem_id for block in app.blocks.values() if getattr(block, 'label', None) and getattr(block, 'show_label', True) and block.elem_id and block.elem_id.startswith('gr_') and block not in ui.options and not isinstance(block, gr.UploadButton)}
ok('every label is translated', not told - kept - {'gr_movie_edit_mode', 'gr_movie_edit_text', 'gr_story_zip'}, told - kept)
ok('its sheets', {name: list(fields) for name, fields in ui.sheets.items()} == gradio_story.sheet_fields and len(ui.story_sheets) == len({*names(ui.story_sheets)}))
ok('each one once', len(set(names(ui.outputs_story_page))) == len(ui.outputs_story_page), names(ui.outputs_story_page))
# a list sends its event twice for one pick: what the server has already changed must not be refused the second time (Radio.preprocess())
ok('nothing it sends has other choices in another chapter', not {ui.gr_story_chapter, ui.gr_story_list, ui.gr_scene_list, ui.gr_shot_list, ui.gr_shot_sentences, ui.gr_outline_choice} & set(ui.story_sheets))
boxes = [block.elem_id for block in app.blocks.values() if 'locked' in str(getattr(block, 'elem_id', ''))]
ok('no box to lock anything', not boxes, boxes)
p = Page()
ok('the first chapter', p.page == {"chapter": 1, "character": 'a', "scene": 's1', "shot": 'h1', "name": 'Ann', "place": 'House', "speaker": ''} and p['gr_story_chapter'] == 1, p.page)
ok('the chapters in the movie', p.choices('gr_story_chapter') == ['1. The door (5 s)', '2. It rains on the harbour and Bea waits for the boat… (3 s)'], p.choices('gr_story_chapter'))
ok('who is there, and who is nowhere', p.choices('gr_story_list') == ['Ann', 'Bea', 'Cy'], p.choices('gr_story_list'))
ok('its scenes', p.choices('gr_scene_list') == ['✔ 1.1 Door (3 s)', '✔ 1.2 No (1 s)'], p.choices('gr_scene_list'))
ok('its place', p['gr_scene_place'] == 'House' and p['gr_scene_look'] == 'a red house' and '3 (1.1, 1.2, 2.2)' in p.shown['gr_scene_look']['info'], p.shown['gr_scene_look'])
ok('the shots of its first scene', len(p.choices('gr_shot_list')) == 2 and p.choices('gr_shot_list')[1].endswith('Ann: Come in!'), p.choices('gr_shot_list'))
styles = p.shown['gr_chapter_image_style']['choices']
ok('auto, then cinematic, 3D and cartoon', [label for label, _ in styles[:4]] == ['Auto (Style: automatic)', 'Style: Cinematic', 'Style: 3D animation', 'Style: Cartoon'] and len(styles) == len(image_styles) + 1, styles)
options = ('gr_chapter_image_style', 'gr_chapter_movie_motion', 'gr_chapter_movie_sound')
sound_options = ('gr_chapter_music_style', 'gr_chapter_music_volume', 'gr_chapter_ambience_volume')
ok('auto for all of them, what it is told', all(p[i] == 'auto' and p.is_visible(i) for i in (*options, *sound_options)) and [p.choices(i)[0] for i in options[1:]] == ['Auto (Motion: every shot)', 'Auto (Sound: music and ambience)'], [p.choices(i)[0] for i in options])
movie = lambda: p.shown['gr_accordion_movie']['label']
ok('how long the movie is', movie() == 'The whole movie: 8 s of 8 s, 4 of 4 scenes', movie())
p.do('chapter', 3)
ok('the last one', p.page['chapter'] == 3 and p.page['character'] == 'b' and p.page['scene'] == 's3' and p.page['shot'] == 'h4' and p.choices('gr_story_list') == ['Bea', 'Cy'] and p.choices('gr_scene_list')[0].startswith('✔ 2.1 Rain'), p.page)
ok('nothing changed by looking', not any(item['locked'] for field in ('characters', 'places', 'scenes') for item in data()[field]) and not data()['chapter_options'])
p = Page(json.dumps({"chapter": 3, "character": 'zz', "scene": 's4'}))
ok('back on what was shown before', (p.page['chapter'], p.page['character'], p.page['scene'], p.page['shot']) == (3, 'b', 's4', 'h5'), p.page)
ok('not on one that is gone', Page(json.dumps({"chapter": 2})).page['chapter'] == 1)
s['story_page'] = ''
ok('it is not shown', all(update == gr.update() for update in ui.edit_story('x')))

######## the summaries

s = fresh()
ok('no summary: no empty box', not Page().is_visible('gr_story_summary') and not Page().is_visible('gr_chapter_summary'))
entry = lambda chapter, language, *sentences: {"chapter": chapter, "language": language, "source": None, "locked": False, "sentences": list(sentences)}
change(summaries=[entry(0, 'eng', 'A door,', 'then a boat.'), entry(0, 'fra', 'Une porte.'), entry(1, 'eng', 'Ann opens it.')])
p = Page()
ok('the ebook on top, the chapter in its panel', p['gr_story_summary'] == 'A door, then a boat.' and p['gr_chapter_summary'] == 'Ann opens it.' and p.is_visible('gr_story_summary') and p.is_visible('gr_chapter_summary'), p.shown['gr_story_summary'])
p.do('chapter', 3)
ok('one that has none', p['gr_story_summary'] == 'A door, then a boat.' and not p.is_visible('gr_chapter_summary') and p['gr_chapter_summary'] == '')
token = ui_language.set('fra')
p.do('chapter', 1)
ok('in the language of the interface, else in the one there is', p['gr_story_summary'] == 'Une porte.' and p['gr_chapter_summary'] == 'Ann opens it.', p['gr_story_summary'])
ui_language.reset(token)
ok('they stay in the project', len(data()['summaries']) == 3)

######## what a step has not made yet is not there

parts = ('gr_story_script_btn', 'gr_scene_again_btn', 'gr_column_voices_sheet', 'gr_row_voices_narrate', 'gr_row_story_picture_text', 'gr_row_scene_picture_text', 'gr_column_shot_picture', 'gr_chapter_make_btn', 'gr_row_sounds_movie', 'gr_column_sounds_music')
for done, count, follow in (('outline', 0, 'voices'), ('scenes', 2, 'voices'), ('voices', 4, 'looks'), ('looks', 6, 'sounds'), ('images', 8, 'sounds'), ('sounds', 10, 'movie')):
    fresh(done)
    p = Page()
    shown = [i for i in parts if p.is_visible(i)]
    ok(f'after {done}', shown == list(parts[:count]) and p['gr_story_next'] == legends[f'gr_story_next_{follow}'], (shown, p['gr_story_next']))
for options_of, follows in (({"image_model": 'none', "movie_size": 'none'}, ['voices', 'audiobook']), ({"movie_size": 'none'}, ['voices', 'looks', 'images', 'audiobook']), ({"movie_sound": 'none'}, ['voices', 'looks', 'images', 'movie'])):
    found = []
    for done in ('outline', 'voices', 'looks', 'images'):
        fresh(done, **options_of)
        found.append(Page()['gr_story_next'])
    ok(f'what comes next with {options_of}', list(dict.fromkeys(found)) == [legends[f'gr_story_next_{follow}'] for follow in follows], found)

######## what is corrected there

s = fresh(movie_motion='none', movie_sound='none')
p = Page()
p.do('save', gr_chapter_image_style='cartoon', gr_chapter_movie_motion='all')
ok('its own style and motion', data()['chapter_options'] == {"1": {"image_style": image_styles['cartoon'], "movie_motion": 'all'}} and data()['image_style'] == '' and [p[i] for i in options] == ['cartoon', 'all', 'auto'], data()['chapter_options'])
p.twice('chapter', 3, gr_chapter_image_style='3D', gr_chapter_movie_sound='music')
ok('a name typed, and nothing for the next chapter', data()['chapter_options'] == {"1": {"image_style": image_styles['3d'], "movie_motion": 'all', "movie_sound": 'music'}} and all(p[i] == 'auto' for i in options), data()['chapter_options'])
s.update(movie_motion='speech', movie_sound='all')
p.do('save', gr_chapter_image_style='paper cut-out, warm light')
ok('the main page changes: the others follow it', p.choices('gr_chapter_movie_motion')[0] == 'Auto (Motion: who speaks)' and p.choices('gr_chapter_movie_sound')[0] == 'Auto (Sound: music and ambience)' and p['gr_chapter_image_style'] == 'paper cut-out, warm light')
p.do('chapter', 1)
ok('the first one keeps its own', [p[i] for i in options] == ['3d', 'all', 'music'])
shown = lambda: [p.is_visible(i) for i in sound_options]
ok('the music of a chapter that has some, on auto', shown() == [True, True, False] and all(p[i] == 'auto' for i in sound_options) and [p.choices(i)[0] for i in sound_options] == ['Auto (Music: automatic)', 'Auto (Music volume: 100 %)', 'Auto (Ambience volume: 100 %)'], [p.choices(i)[0] for i in sound_options])
p.do('save', gr_chapter_music_style=music_styles['gothic'], gr_chapter_music_volume='37 %')
ok('picked, and typed', data()['chapter_options']['1']['music_style'] == music_styles['gothic'] and data()['chapter_options']['1']['music_volume'] == 37 and p['gr_chapter_music_volume'] == 37 and 'Music volume: 37 %' in p.choices('gr_chapter_music_volume'), data()['chapter_options'])
p.do('chapter', 3, gr_chapter_music_volume=0)
ok('0 is a volume, not auto', data()['chapter_options']['1']['music_volume'] == 0 and p['gr_chapter_music_volume'] == p['gr_chapter_music_style'] == 'auto' and shown() == [True, True, True], data()['chapter_options'])
p.do('chapter', 1, gr_chapter_movie_sound='none')
p.do('chapter', 3)
ok('none is heard: none of them', shown() == [False, False, False])
p.do('chapter', 1, gr_chapter_movie_sound='auto')
ok('it still has its own', p['gr_chapter_music_style'] == music_styles['gothic'] and p['gr_chapter_music_volume'] == 0)
p.do('save', gr_chapter_music_style='', gr_chapter_music_volume='nothing')
ok('auto again, not by its number', not {'music_style', 'music_volume'} & set(data()['chapter_options']['1']), data()['chapter_options'])
p.do('save', gr_chapter_image_style='', gr_chapter_movie_motion='auto', gr_chapter_movie_sound='auto')
ok('as the movie again', set(data()['chapter_options']) == {'3'} and p['gr_chapter_image_style'] == 'auto', data()['chapter_options'])

######## its characters and its scenes

s = fresh()
p = Page()
p.do('scene', 's2', gr_scene_look='a blue house', gr_story_appearance='Ann is small', gr_scene_summary='She lets him in', gr_shot_action='a hand on the door')
d = data()
ok('all the sheets at once', d['places'][0]['look'] == 'a blue house' and d['places'][0]['locked'] and d['characters'][0]['appearance'] == 'Ann is small' and d['characters'][0]['locked'] and d['scenes'][0]['summary'] == 'She lets him in' and d['scenes'][0]['shots'][0]['action'] == 'a hand on the door', d['places'])
locked = lambda: [scene['locked'] for scene in data()['scenes']]
ok('what is corrected stays by itself, what is looked at does not', locked() == [True, False, False, False] and p.choices('gr_scene_list')[0].startswith('✔ 🔒 1.1') and p.choices('gr_story_list')[0] == '🔒 Ann' and [c['locked'] for c in d['characters']] == [True, False, False], p.choices('gr_scene_list'))
p.do('chapter', 3)
p.do('scene', 's4')
ok('the same place in another chapter', p['gr_scene_look'] == 'a blue house')
p.do('scene', 's3', gr_scene_place='Cellar', gr_scene_look='a blue house')
ok('a new place, not with the look of the one before', data()['scenes'][3]['place'] == 'Cellar' and [x['look'] for x in data()['places'] if x['name'] == 'Cellar'] == [''] and data()['places'][0]['look'] == 'a blue house', data()['places'])
p.do('scene', 's4')
p.do('outline', 'leave_out')
ok('a scene left out', data()['scenes'][3]['outline'] == 'leave_out' and data()['scenes'][3]['outline_locked'] and '3 of 4 scenes' in movie() and p.choices('gr_scene_list')[1].startswith('✖ 🔒'), movie())
s = fresh()
p = Page()
own = lambda i: (data()['scenes'][i]['outline'], bool(data()['scenes'][i].get('outline_locked')))
marks = lambda: p.choices('gr_scene_list')[0].split(' ')[:2]
p.do('keep', False, gr_shot_keep=False)
ok('one of its shots goes: it is shortened', own(0) == ('shorten', True) and [x.get('keep', True) for x in data()['scenes'][0]['shots']] == [False, True] and p.choices('gr_shot_list')[0].startswith('✖ ') and p['gr_outline_choice'] == 'shorten' and not locked()[0], (own(0), p.choices('gr_shot_list')))
p.do('shot', 'h2')
p.do('keep', False, gr_shot_keep=False)
ok('not the last one: told, its box is back', alerts == [legends['error_scenes_last_shot']] and p['gr_shot_keep'] is True and data()['scenes'][0]['shots'][1].get('keep', True), alerts)
ok('the choice of the user is marked', marks() == ['✂', '🔒'] and p.choices('gr_outline_choice') == ['Auto (All of it)', 'All of it', 'Shortened', 'Left out'], (marks(), p.choices('gr_outline_choice')))
p.twice('outline', 'auto')
ok('auto: what the length of the movie gives it, all of its shots', own(0) == ('keep', False) and p['gr_outline_choice'] == 'auto' and marks() == ['✔', '1.1'] and all(x.get('keep', True) for x in data()['scenes'][0]['shots']), (own(0), marks()))
p.do('outline', 'keep')
ok('the same as auto, but chosen', own(0) == ('keep', True) and p['gr_outline_choice'] == 'keep' and marks() == ['✔', '🔒'], (own(0), marks()))
p.do('scene', 's1')
ok('only its own event changes it', own(0) == ('keep', True))

p.do('chapter', 3)
alerts.clear()
before = data()
p.do('chapter', 1, gr_story_name='', gr_scene_title='Another')
ok('a name is missing: told, its chapter stays and nothing is saved', p.page['chapter'] == 3 and p['gr_story_chapter'] == 3 and alerts == [legends['error_story_name']] and p['gr_story_name'] == '' and p['gr_scene_title'] == 'Another' and data() == before, (p.page, alerts))
p.do('remove')
ok('but it can go', [c['name'] for c in data()['characters']] == ['Ann', 'Cy'] and p['gr_story_name'] == 'Cy' and data()['scenes'][2]['characters'] == [] and data()['scenes'][2]['title'] == 'Another', p.page)
p.do('add')
ok('a new one is shown in every chapter', p['gr_story_name'] == legends['story_new_character'] and data()['characters'][-1]['locked'], p.page)
p.do('chapter', 1)
ok('also there', legends['story_new_character'] in ' '.join(p.choices('gr_story_list')), p.choices('gr_story_list'))
alerts.clear()
p.do('character', 'a')
p.twice('scene', 's2', gr_story_name='Anna')
ok('another name: everywhere, and nothing is refused the second time', not alerts and p.page['scene'] == 's2' and data()['scenes'][0]['characters'] == ['Anna'] and data()['scenes'][0]['shots'][1]['speaker'] == 'Anna' and data()['voices'][1]['name'] == 'Anna' and data()['dialogue'][0]['speaker'] == 'Anna', (alerts, data()['scenes'][0]))
p.do('save', gr_story_name='Cy')
ok('not the one of somebody else', len(alerts) == 1 and data()['characters'][0]['name'] == 'Anna', alerts)

photo = f'{work_dir}/photo.png'
Image.new('RGB', (40, 40), 'red').save(photo)
s = fresh()
p = Page()
p.do('own_place', photo)
place = data()['places'][0]
ok('a picture of the place', Pictures.is_own(place['picture']) and place['locked'] and p['gr_scene_picture'] and p['gr_story_picture'] is None, place)
p.do('clear_place', photo)
ok('taken off', data()['places'][0]['picture']['file'] == '' and p['gr_scene_picture'] is None)
p.do('own_character', photo)
ok('and of a character', p['gr_story_picture'] and data()['characters'][0]['picture']['locked'])
with open(f'{work_dir}/not.png', 'w') as file:
    file.write('nothing')
p.shown['gr_scene_picture']['value'] = f'{work_dir}/not.png'
p.do('own_place', f'{work_dir}/not.png', gr_scene_mood='angry')
ok('not a picture: told, it goes, what is typed stays', len(alerts) == 1 and p['gr_scene_picture'] is None and p['gr_scene_mood'] == 'angry' and data()['scenes'][0]['mood'] == 'calm', alerts)

######## its files

given = lambda is_script=False: ui._click_gr_story_download_btn('x', is_script, p['gr_story_page'], *p.sheets())
s = fresh()
p = Page()
file, pack = given()[:2]
ok('the project file', file['name'] == 'book.story.json' and json.loads(file['text']) == data() and pack['value'] is None, file and file['name'])
file, pack = given(True)[:2]
ok('its script', file['name'] == 'book.fountain' and 'Come in!' in file['text'] and pack['value'] is None, file)
p.do('own_character', photo)
file, pack = given()[:2]
ok('a zip once it has a picture', file is None and pack['value'].endswith('book.story.zip'), pack)
other = f'{work_dir}/other.json'
s['ebook_type'] = 'technical'
json.dump({"characters": [{"id": 'z', "name": 'Zoe'}], "chapter_options": {"3": {"image_style": 'cartoon'}}, "image_style": 'ink', "scenes": [{"chapter": 1, "title": 'New', "shots": [shot('n1', 'Ann opens it.')]}]}, open(other, 'w'))
p.do('upload', other)
ok('a project file given back', [c['name'] for c in data()['characters']] == ['Zoe'] and data()['chapter_options'] == {"3": {"image_style": image_styles['cartoon']}} and p.page['chapter'] == 1 and p['gr_story_name'] == 'Zoe' and p['gr_scene_title'] == 'New', p.page)
ok('its type and its style on the main page: not read again', (s['ebook_type'], s['image_style'], data()['ebook_type'], data()['image_style']) == ('novel', 'ink', 'novel', 'ink') and p.choices('gr_chapter_image_style')[0] == 'Auto (Style: ink)', (s['ebook_type'], s['image_style']))
alerts.clear()
json.dump({"characters": [{"name": ''}]}, open(other, 'w'))
p.do('upload', other)
ok('not a good one', len(alerts) == 1 and [c['name'] for c in data()['characters']] == ['Zoe'] and p['gr_story_name'] == 'Zoe', alerts)
fresh(image_model='none', movie_size='none')
ok('without pictures: none of them', not any(Page().is_visible(i) for i in options))
fresh(movie_size='none')
ok('without a movie: the style only', [Page().is_visible(i) for i in options] == [True, False, False])

######## the options of the main page

s = fresh(movie_motion='all', movie_sound='music', image_style='Cartoon')
updates = {component.elem_id: update for component, update in ui.update_options('x').items()}
ok('its components in their order', list(updates) == names(ui.options) and names(ui.options)[:5] == ['gr_story_enabled', 'gr_ebook_type', 'gr_llm_model', 'gr_image_model', 'gr_image_style'], list(updates))
ok('the types', [label for label, _ in updates['gr_ebook_type']['choices']][:2] == ['Ebook type: automatic', 'Ebook type: Novel'] and len(updates['gr_ebook_type']['choices']) == len(ebook_types) + 1 and updates['gr_ebook_type']['value'] == 'auto', updates['gr_ebook_type'])
ok('the styles', [label for label, _ in updates['gr_image_style']['choices']][:4] == ['Style: automatic', 'Style: Cinematic', 'Style: 3D animation', 'Style: Cartoon'] and updates['gr_image_style']['value'] == 'cartoon' and updates['gr_image_style']['visible'], updates['gr_image_style'])
ok('a legend for each', all(f'image_style_{name}' in legends for name in image_styles) and all(f'ebook_type_{name}' in legends for name in ebook_types))
ok('a wrong type is automatic', fresh(ebook_type='nothing') and ui.update_options('x')[ui.gr_ebook_type]['value'] == 'auto')
ok('no pictures: no style', all(update.get('visible') is False for update in gradio_story._change_gr_image_model('x', 'none')) and ui.update_options('x')[ui.gr_image_style]['visible'] is False)
s = fresh()
ok('the video model: only when every shot moves', [gradio_story._change_gr_movie_motion('x', motion)['visible'] for motion in movie_motions] == [False, False, True] and s['movie_motion'] == 'all')
s['motion_model'] = 'gone'
update = ui.update_options('x')[ui.gr_motion_model]
ok('its list, and its default for one that is gone', [value for _, value in update['choices']] == list(motion_movers) and update['value'] == s['motion_model'] == default_motion_model and 'LTX-2.5 (70 GB)' in dict((value, label) for label, value in update['choices'])['ltx'], update)

pick = lambda enabled: (gradio_story._change_gr_story_enabled('x', enabled), s['output_format'])
s = fresh(story_enabled=False, output_format='mp3')
ok('without the storyboard: every output format', ui.update_output_format('x') == gr.update(choices=output_formats, value='mp3'))
ok('with it: the ones that carry video', pick(True) == (gr.update(choices=['mp4', 'mov', 'webm'], value='mp4'), 'mp4'), s['output_format'])
ok('the same when the page is opened again', ui.update_output_format('x') == gr.update(choices=['mp4', 'mov', 'webm'], value='mp4'))
ok('without it again: the one that was hidden', pick(False) == (gr.update(choices=output_formats, value='mp3'), 'mp3') and s['audio_format'] == '', s['output_format'])
s = fresh(story_enabled=False, output_format='webm')
ok('one with video stays, both ways', pick(True)[1] == 'webm' and pick(False)[1] == 'webm', s['output_format'])

######## the step each button starts

asked = []

class Tracker:
    # what a task holds, see _change_gr_story_event()
    begin_task = end_task = lambda self, session_id: None

def create_story(session_id:str, steps:list)->None:
    # as the one of core_story.py leaves the session
    session = core.context.get_session(session_id)
    asked.append((steps, session['story_again'], session['story_scope']))
    session.update(story_page=steps[-1], story_done=max(session['story_done'] or steps[-1], steps[-1], key=gradio_story.story_steps.index), story_again=False, story_scope='', status=core.status_tags['EDIT'])

gradio_story.create_story = create_story
gradio_story.context_tracker = Tracker()
gradio_story.finalize_audiobook = lambda session_id: asked.append('audiobook') or ('', True)

def go(button:str, done:str, chapter:int=1, options_of:dict|None=None, **typed)->list:
    # what a click does, then the storyboard is shown again
    asked.clear()
    session = fresh(done, **(options_of or {}))
    page = Page(json.dumps({"chapter": chapter}))
    event = page.leave(button, **typed)
    assert event == 6 and session['story_page'] == '', (event, session['story_page'])
    gradio_story._change_gr_story_event('x')
    return list(asked)

s = fresh('')
ui.start('x')
ok('it opens with its first steps, the summaries too', asked == [(story_first_steps, False, '')] and 'summaries' in story_first_steps and s['story_step'] == 'outline', asked)
sample, chapter = ['s1'], ['s1', 's2']
for button, done, expected in (
    ('confirm', 'outline', (['scenes', 'voices'], False, '')), ('confirm', 'voices', (['voices', 'looks'], False, '')),
    ('confirm', 'looks', (['voices', 'images', 'sounds'], False, sample)), ('fit', 'outline', (['outline'], False, '')), ('fit', 'sounds', (['outline', 'scenes', 'voices'], False, '')),
    ('characters', 'outline', (['characters', 'outline'], True, '')), ('characters', 'looks', (['characters', 'outline', 'scenes', 'voices'], True, '')),
    ('scenes', 'outline', (['outline'], 1, '')), ('scenes', 'voices', (['outline', 'scenes', 'voices'], 1, '')), ('shots', 'voices', (['scenes', 'voices'], 's1', '')),
    ('character', 'looks', (['looks'], True, 'character:a')), ('place', 'images', (['looks'], True, 'place:House')), ('shot', 'sounds', (['images'], True, 'shot:h1')),
    ('music', 'sounds', (['sounds'], True, 'music:s1')), ('ambience', 'sounds', (['sounds'], True, 'ambience:s1')), ('make', 'sounds', (['voices', 'images', 'sounds'], False, chapter))
):
    found = go(button, done)
    s = core.context.get_session('x')
    ok(f'{button} after {done}: {expected[0]}, and back', found == [expected] and s['story_page'] and s['status'] == core.status_tags['EDIT'] and s['story_done'] == max(done, expected[0][-1], key=gradio_story.story_steps.index), found)
    ok(f'{button} after {done}: the characters are fixed when it goes on', all(c['locked'] for c in data()['characters']) == (button == 'confirm'))
ok('the last one: the audiobook, and not shown again', go('confirm', 'sounds') == [(['voices', 'images', 'sounds'], False, ''), 'audiobook'] and core.context.get_session('x')['story_page'] == '', asked)
ok('without pictures: after the voices', go('confirm', 'voices', options_of={"image_model": 'none', "movie_size": 'none'}) == [(['voices'], False, ''), 'audiobook'], asked)
ok('the sample is from the chapter shown', go('confirm', 'looks', 3) == [(['voices', 'images', 'sounds'], False, ['s3'])], asked)
ok('another length: seen first', go('confirm', 'outline', gr_outline_length=1) == [(['outline'], False, '')] and data()['movie_length'] == 1, asked)
s = fresh('looks')
p = Page()
s['story_step'] = 'sounds'
change(scenes=[{**scene, "shots": [{**x, "draft": True} for x in scene['shots']]} if scene['id'] == 's1' else scene for scene in data()['scenes']])
ok('a shot put back in the movie: told first', gradio_story._steps_to_do('x') == ['scenes', 'voices', 'images', 'sounds'], gradio_story._steps_to_do('x'))
s = fresh()
event = Page().leave('cancel', gr_chapter_image_style=image_styles['3d'])
ok('back to the main page, saved', event == 5 and s['status'] == core.status_tags['READY'] and data()['chapter_options'] == {"1": {"image_style": image_styles['3d']}}, (event, s['status']))
s = fresh()
p = Page()
ok('what cannot be saved keeps the page', p.leave('confirm', gr_story_name='') == gr.update() and alerts == [legends['error_story_name']] and s['story_page'] == 'outline', alerts)
p = Page()
for number, scenes in ((1, ('s1', 's2')), (3, ('s3', 's4'))):
    p.do('chapter', number)
    for scene in scenes:
        p.do('scene', scene)
        p.do('outline', 'leave_out')
alerts.clear()
ok('nothing left: it stays', p.leave('confirm') == gr.update() and alerts == [legends['error_outline_empty']] and s['story_page'] == 'outline', alerts)
finish()
