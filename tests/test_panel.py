# The panel of a chapter in the storyboard, once its steps are done: its dialogue, its shots, its voices, its pictures and its sounds. What
# the user corrects there stays by itself, and what lets go of it. test_chapters.py has the rest of the page
from check import needs, finish, ok, work_dir

needs('torch', 'gradio', 'stanza', 'trainer')

import numpy as np, soundfile as sf

from PIL import Image
from storyboard import Page, alerts, change, data, fresh, ui
from lib.classes.sounds import Sounds
from lib.conf_sound import music_styles
from lib.lang import legends

scene_of = lambda i: data()['scenes'][i]
shot_of = lambda i, j: data()['scenes'][i]['shots'][j]

######## who says it

s = fresh('scenes')
p = Page()
p.do('shot', 'h2')
ok('the sheet of a shot', (p['gr_shot_speaker'], p['gr_shot_kind'], p['gr_shot_action'], p['gr_shot_keep']) == ('Ann', 'speech', 'a door', True) and p.shown['gr_shot_all']['label'].endswith('Ann') and p.is_visible('gr_shot_all'), p.shown['gr_shot_all'])
p.twice('speaker', 'Bea', gr_shot_speaker='Bea')
speakers = lambda: [line['speaker'] for line in data()['dialogue']]
ok('somebody else: the dialogue too', shot_of(0, 1)['speaker'] == 'Bea' and speakers() == ['Bea', 'Bea'] and data()['dialogue'][0]['locked'] and scene_of(0)['locked'], (shot_of(0, 1), data()['dialogue']))
p.do('speaker', '', gr_shot_speaker='')
ok('nobody: it is told', (shot_of(0, 1)['kind'], shot_of(0, 1)['speaker'], p['gr_shot_kind']) == ('narration', '', 'narration') and not p.is_visible('gr_shot_all') and not p.is_visible('gr_shot_spoken'), shot_of(0, 1))
p.twice('speaker', 'Dan', gr_shot_speaker='Dan')
ok('somebody new', shot_of(0, 1)['speaker'] == 'Dan' and shot_of(0, 1)['kind'] == 'speech' and [c['name'] for c in data()['characters']] == ['Ann', 'Bea', 'Cy', 'Dan'] and any('Dan' in label for label in p.choices('gr_story_list')), p.choices('gr_story_list'))
p.do('save', gr_shot_kind='prompt')
p.do('speaker', '', gr_shot_speaker='')
ok('its box only left: a prompt stays one', shot_of(0, 1)['kind'] == 'prompt' and p.is_visible('gr_shot_seconds') and not p.is_visible('gr_shot_action'), shot_of(0, 1))
s = fresh('scenes')
p = Page()
p.do('chapter', 1)
p.do('shot', 'h2')
p.twice('speaker', 'Bea', gr_shot_speaker='Bea', gr_shot_all=True)
ok('one character found under two names', not alerts and [c['name'] for c in data()['characters']] == ['Bea', 'Cy'] and 'Ann' in data()['characters'][0]['aliases'] and speakers() == ['Bea', 'Bea'] and shot_of(0, 1)['speaker'] == 'Bea' and p['gr_shot_all'] is False, (alerts, data()['characters']))
ok('its scenes have the name that is left', scene_of(0)['characters'] == ['Bea'] and [v['name'] for v in data()['voices']] == ['', 'Bea'], scene_of(0)['characters'])

######## the shots

s = fresh('scenes')
p = Page()
p.do('save', gr_scene_mood='angry')
ok('a corrected scene stays', scene_of(0)['mood'] == 'angry' and scene_of(0)['locked'] and not scene_of(1)['locked'])
p.do('cut_scene')
ok('not cut at its first shot: told', alerts == [legends['error_scenes_cut_scene']] and len(data()['scenes']) == 4, alerts)
p.do('shot', 'h2')
p.do('cut_scene')
ok('cut in two, the second one is shown', len(data()['scenes']) == 5 and p.page['scene'] == scene_of(1)['id'] and len(p.choices('gr_scene_list')) == 3 and p.page['shot'] == 'h2', p.page)
p.do('join_scene')
ok('and joined again', len(data()['scenes']) == 4 and p.page['scene'] == 's1' and len(scene_of(0)['shots']) == 2, p.page)
p.do('shot', 'h2')
p.do('join_shot')
ok('two shots in one', [x['id'] for x in scene_of(0)['shots']] == ['h1'] and p.page['shot'] == 'h1' and len(p.choices('gr_shot_sentences')) == 2, scene_of(0)['shots'])
p.do('cut_shot', 1)
ok('cut at a line of its text', len(scene_of(0)['shots']) == 2 and p['gr_shot_sentences'] is None and p.choices('gr_shot_sentences') == ['Come in!'], p.choices('gr_shot_sentences'))
p.do('save', gr_shot_speaker='Ann', gr_shot_kind='speech', gr_shot_spoken='Nobody says this')
ok('words that are not in it: told, still typed', p['gr_shot_spoken'] == 'Nobody says this' and shot_of(0, 1)['spoken'] == '' and 'Nobody says this' in alerts[-1], alerts)
s = fresh('scenes')
p = Page()
p.do('prompt_scene')
ok('its narration only makes the pictures', shot_of(0, 0)['kind'] == 'prompt', [x['kind'] for x in scene_of(0)['shots']])

######## the voices

s = fresh('voices')
p = Page()
files = lambda: {entry['name']: entry['file'].split('/')[-1] for entry in data()['voices']}
ok('the voice of a character, in his or her sheet', p.choices('gr_story_list') == ['Off voice', 'Ann', 'Bea', 'Cy'] and p['gr_story_name'] == 'Ann' and p['gr_voices_file'].endswith('AdaOne.wav') and p['gr_voices_lines'] == 'Come in!' and p['gr_voices_player'], p.choices('gr_story_list'))
ok('the voices to pick are sent once', len(p.shown['gr_voices_file']['choices']) == 5)
p.do('save', gr_voices_file='eng/adult/female/CyThree.wav')
ok('a picked one is kept', files()['Ann'] == 'CyThree.wav' and p.shown['gr_voices_file']['label'].startswith('🔒 ') and 'CyThree' in p['gr_voices_player'], p.shown['gr_voices_file'].get('label'))
p.do('voice')
ok('its ⇄ lets go of it', files()['Ann'] != 'CyThree.wav' and not data()['voices'][1]['locked'] and not p.shown['gr_voices_file']['label'].startswith('🔒'), files())
p.do('character', 'c')
ok('somebody who says nothing has none', p['gr_story_name'] == 'Cy' and not p.is_visible('gr_column_voices_sheet'))
p.do('character', 'voice:')
ok('the off voice has only a voice', p.page['character'] == 'voice:' and not p.is_visible('gr_column_story_sheet') and p.is_visible('gr_column_voices_sheet') and p['gr_voices_lines'] == 'Ann opens it.' and p.shown['gr_story_del_btn']['interactive'] is False, p.page)
p.do('save', gr_voices_file='eng/adult/female/DiFour.wav')
ok('it is picked like the others', files()[''] == 'DiFour.wav')
p.do('save', gr_voices_narrate=False)
ok('it reads the narration, or not', data()['narrate'] is False and data()['narrate_speeches'] is True and p.shown['gr_voices_asides']['interactive'] is False)

######## the pictures

photo = f'{work_dir}/mine.png'
Image.new('RGB', (64, 64), 'red').save(photo)
s = fresh('looks')
p = Page()
label = lambda elem_id: p.shown[elem_id]['label'].split(' ')[0]
ok('not drawn yet', label('gr_story_picture') == '⇄' and label('gr_scene_picture') == '⇄' and p['gr_story_picture'] is None, label('gr_story_picture'))
p.do('own_character', photo)
ok('a picture of the user is kept', label('gr_story_picture') == '🔒' and p['gr_story_picture'] and data()['characters'][0]['picture']['locked'])
p.do('character', 'b', gr_story_picture_text='a tall woman in a red coat')
ok('the text goes to the picture shown', data()['characters'][0]['picture']['text'] == 'a tall woman in a red coat' and p['gr_story_picture_text'] == '' and not (data()['characters'][1].get('picture') or {}).get('text'), data()['characters'][0]['picture'])
p.do('character', 'a')
p.do('clear_character', photo)
ok('taken off, drawn again', label('gr_story_picture') == '⇄' and p['gr_story_picture'] is None and not data()['characters'][0]['picture']['locked'] and p['gr_story_picture_text'] == 'a tall woman in a red coat')
p.do('save', gr_scene_picture_text='an old red house')
ok('the one of a place', data()['places'][0]['picture']['text'] == 'an old red house')
change(chapter_options={"3": {"image_style": 'ink'}})
p.do('chapter', 3)
p.do('scene', 's4')
p.do('own_place', photo)
p.do('chapter', 1)
ok('a picture of the user is the one of every style', p['gr_scene_place'] == 'House' and p['gr_scene_picture'], p['gr_scene_picture'])
s = fresh('images')
p = Page()
ok('the pictures of a scene', [caption for _, caption in p['gr_shot_gallery']] == ['⇄ 1. Ann opens it.', '⇄ 2. Come in!'] and p.shown['gr_shot_gallery']['selected_index'] == 0, p['gr_shot_gallery'])
p.do('picture', 1, gr_scene_light='low sun', gr_shot_motion='moves', gr_shot_motion_text='the door opens')
ok('the light and the motion of a shot', scene_of(0)['light']['text'] == 'low sun' and (shot_of(0, 0)['motion']['mode'], shot_of(0, 0)['motion']['text']) == ('moves', 'the door opens') and p.page['shot'] == 'h2' and p['gr_shot_motion_text'] == '' and p['gr_scene_light'] == 'low sun', scene_of(0))
p.do('own_shot', photo)
ok('a picture of the user in a shot', shot_of(0, 1)['picture']['locked'] and p['gr_shot_gallery'][1][1].startswith('🔒 ') and '🖼 1/2' in p.choices('gr_scene_list')[0] and '🖼 1/3' in p.choices('gr_story_chapter')[0], p.choices('gr_scene_list'))
p.do('scene', 's2')
p.do('outline', 'leave_out')
ok('what is left out is not drawn', not p.is_visible('gr_shot_gallery') and not p.is_visible('gr_row_shot_picture_text'))

######## the sounds

sf.write(f'{work_dir}/rain.wav', np.random.default_rng(0).normal(0, 0.1, 48000 * 3).astype('float32'), 48000)
s = fresh('sounds')
p = Page()
p.do('save', gr_sounds_music_on=False, gr_sounds_ambience_text='rain on the roof')
first = scene_of(0)
ok('each kind has its own fields', (first['music']['on'], first['ambience'].get('on', True), first['music']['text'], first['ambience']['text']) == (False, True, '', 'rain on the roof'), first)
p.do('own_ambience', f'{work_dir}/rain.wav')
first = scene_of(0)
ok('a file of the user is kept', first['ambience']['locked'] and Sounds.is_own(first['ambience']) and not first['music'].get('locked') and p['gr_sounds_ambience_player'] and p.shown['gr_sounds_ambience_player']['label'].startswith('🔒'), first)
p.do('scene', 's2')
ok('the next scene has none of it', p['gr_sounds_ambience_text'] == '' and p['gr_sounds_music_on'] is True and p['gr_sounds_ambience_player'] is None)
p.do('scene', 's1')
p.do('clear_ambience')
ok('taken off', not scene_of(0)['ambience']['locked'] and p['gr_sounds_ambience_player'] is None)
ok('no style of the music yet: automatic', p['gr_sounds_style'] == 'auto' and data()['music_style'] == '', (p['gr_sounds_style'], data()['music_style']))
p.do('save', gr_sounds_style=music_styles['war'], gr_sounds_music_volume=80, gr_chapter_ambience_volume=125)
ok('the movie and the chapter apart', data()['music_style'] == music_styles['war'] and data()['music_volume'] == 80 and data()['ambience_volume'] == 100 and data()['chapter_options'] == {"1": {"ambience_volume": 125}}, data()['chapter_options'])
ok('the auto of the chapters follows the movie', p.choices('gr_chapter_music_volume')[0] == 'Auto (Music volume: 80 %)' and p.choices('gr_chapter_music_style')[0] == 'Auto (Music: War)', p.choices('gr_chapter_music_style')[0])
p.do('save', gr_chapter_movie_sound='ambience')
ok('a chapter without music', not p.is_visible('gr_column_sounds_music') and p.is_visible('gr_column_sounds_ambience') and not p.is_visible('gr_chapter_music_style'))
alerts.clear()
with open(f'{work_dir}/not.wav', 'w') as file:
    file.write('nothing')
p.shown['gr_sounds_ambience_player']['value'] = f'{work_dir}/not.wav'
p.do('own_ambience', f'{work_dir}/not.wav')
ok('not a sound: told, it goes', len(alerts) == 1 and p['gr_sounds_ambience_player'] is None, alerts)
finish()
