# The storyboard and the movie in the interface, beside lib/gradio.py that is the one of the audiobook: what only ebook2videobook has
# goes here, not in gradio.py, so the changes of ebook2audiobook merge in it without conflicts (tools/sync_e2a.py).
# build_interface() makes one StoryInterface, calls its build_*() where its components go, then connect().

import html, urllib.parse

from lib.core import *
from lib.conf_ebook import default_ebook_type
from lib.conf_story import chapter_options, chapter_sound_options, chapter_auto, chapter_volumes
from lib.core_story import create_story, has_drafts, has_movie, movie_shot, change_motion, story_pictures, story_sounds, story_script, story_kept_chapters, story_chapter_titles, story_around, story_steps_of, story_voices
from lib.classes.story import Story, StoryFiles, sound_fields
from lib.classes.dialogue import Dialogue
from lib.classes.scenes import Scenes
from lib.classes.outline import Outline
from lib.classes.script import Script
from lib.classes.voices import Voices
from lib.classes.pictures import Pictures
from lib.classes.sounds import Sounds
from lib.classes.movie import Movie

# what the sheets of the pages show, in the order of StoryInterface.chapter_sheet, story_sheet, outline_sheet, scene_sheet and shot_sheet
chapter_fields = [*chapter_options, 'length', 'look']
story_fields = ['name', 'aliases', 'role', 'gender', 'age', 'appearance', 'personality', 'voice', 'narrator', 'keep']
outline_fields = ['summary', 'weight', 'outline', 'outline_locked', 'shots']
scene_fields = ['title', 'place', 'look', 'look_of', 'time', 'mood', 'characters', 'staging', 'locked']
shot_fields = ['keep', 'kind', 'seconds', 'speaker', 'framing', 'spoken', 'characters', 'action']
# the first ones in the lists of the styles
story_styles_first = ['cinematic', '3d', 'cartoon']
# in the list of the speakers of the dialogue
story_everybody = '*'

# the browser, before and after an event that shows another sheet or this one as the server has it: nothing of the page can be used
# meanwhile (header.js story_wait())
story_wait_js = '(...values)=>{window.story_wait(true); return values;}'
story_ready_js = '()=>{window.story_wait(false);}'
# gradio also sends the box of the speaker when it is left as it was, on the way to another line: nothing to wait for. The values are
# the session, what the page shows (_show_dialogue()), the box
story_wait_speaker_js = '(...values)=>{if(values[2] !== JSON.parse(values[1] || "{}").speaker){window.story_wait(true);} return values;}'

def ebook_type_options()->list:
    return [(legends['gr_ebook_type_auto'], ebook_type_auto)] + [(legends['gr_ebook_type'].format(type=legends[f'ebook_type_{name}']), name) for name in ebook_types]

def llm_model_options()->list:
    # an external server (--llm_url) decides its model, not the interface
    external = llm_external()
    if external is not None:
        return [(external['model'] or urllib.parse.urlsplit(external['url']).hostname, default_llm_model)]
    return [(legends['gr_llm_model_auto'], llm_model_auto)] + [(legends['gr_llm_model'].format(model=cfg['label'], size=cfg['size_gb']), model) for model, cfg in llm_models.items()]

def image_model_options()->list:
    return [(legends['gr_image_model_auto'], image_model_auto)] + [(legends['gr_llm_model'].format(model=cfg['label'], size=round(cfg['size_gb'] + (cfg['faces'] or {"size_gb": 0})['size_gb'], 1)), model) for model, cfg in image_models.items()] + [(legends['gr_image_model_none'], image_model_none)]

def movie_size_options()->list:
    return [(legends['gr_movie_size'].format(size=size), size) for size in movie_sizes] + [(legends['gr_movie_size_none'], movie_size_none)]

def movie_motion_options()->list:
    return [(legends[f'gr_movie_motion_{motion}'], motion) for motion in movie_motions]

def movie_sound_options()->list:
    return [(legends[f'gr_movie_sound_{sound}'], sound) for sound in movie_sounds]

def motion_mode_options()->list:
    return [(legends[f'motion_{mode}'], mode) for mode in motion_modes]

def image_style_options()->list:
    names = [*story_styles_first, *(name for name in image_styles if name not in story_styles_first)]
    return [(legends['gr_image_style_auto'], image_style_auto)] + [(legends['gr_image_style'].format(style=legends[f'image_style_{name}']), name) for name in names]

def music_style_options()->list:
    return [(legends[f'music_style_{name}'], style) for name, style in music_styles.items()]

######## the options, beside the ones of the conversion

def _change_option(session_id:str, key:str, val:Any)->None:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        session[key] = val

def _update_gr_story_enabled(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        return gr.update(label=legends['gr_story_enabled'], value=bool(session.get('story_enabled', False)), interactive=True)
    return gr.update()

def _update_gr_output_format_list(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        formats = output_formats
        if session.get('story_enabled', False):
            formats = [name for name in output_formats if name in video_formats]
            if session['output_format'] not in formats:
                session['audio_format'] = session['output_format']
                session['output_format'] = formats[0]
        elif session.get('audio_format'):
            session['output_format'] = session['audio_format']
            session['audio_format'] = ''
        return gr.update(choices=formats, value=session['output_format'])
    return gr.update()

def _change_gr_story_enabled(session_id:str, enabled:bool)->dict:
    _change_option(session_id, 'story_enabled', bool(enabled))
    return _update_gr_output_format_list(session_id)

def _update_gr_ebook_type(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        if session.get('ebook_type') not in ebook_types:
            session['ebook_type'] = ebook_type_auto
        return gr.update(choices=ebook_type_options(), value=session['ebook_type'], interactive=True)
    return gr.update()

def _update_gr_llm_model(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        if session.get('llm_model') not in llm_models:
            session['llm_model'] = default_llm_model
        return gr.update(choices=llm_model_options(), value=session['llm_model'], interactive=llm_external() is None)
    return gr.update()

def _update_gr_image_model(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        if session.get('image_model') not in [image_model_auto, image_model_none, *image_models]:
            session['image_model'] = default_image_model
        return gr.update(choices=image_model_options(), value=session['image_model'], interactive=True)
    return gr.update()

def _update_gr_image_style(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        # its name, or the words of the user
        session['image_style'] = _style_value(Story.style(session.get('image_style')))
        return gr.update(choices=image_style_options(), value=session['image_style'], interactive=True, visible=session['image_model'] != image_model_none)
    return gr.update()

def _update_gr_movie_size(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        if session.get('movie_size') not in [movie_size_none, *movie_sizes]:
            session['movie_size'] = default_movie_size
        # no movie without pictures
        return gr.update(choices=movie_size_options(), value=session['movie_size'], interactive=True, visible=session['image_model'] != image_model_none)
    return gr.update()

def _update_gr_movie_motion(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        if session.get('movie_motion') not in movie_motions:
            session['movie_motion'] = default_movie_motion
        # nothing moves without a movie
        return gr.update(choices=movie_motion_options(), value=session['movie_motion'], interactive=True, visible=has_movie(session))
    return gr.update()

def _update_gr_movie_sound(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        if session.get('movie_sound') not in movie_sounds:
            session['movie_sound'] = default_movie_sound
        return gr.update(choices=movie_sound_options(), value=session['movie_sound'], interactive=True, visible=has_movie(session))
    return gr.update()

def _change_gr_image_model(session_id:str, model:str)->tuple:
    _change_option(session_id, 'image_model', model if model in [image_model_none, *image_models] else default_image_model)
    return gr.update(visible=model != image_model_none), gr.update(visible=model != image_model_none), _update_gr_movie_motion(session_id), _update_gr_movie_sound(session_id)

def _change_gr_movie_size(session_id:str, size:str)->tuple:
    _change_option(session_id, 'movie_size', size if size in [movie_size_none, *movie_sizes] else default_movie_size)
    return _update_gr_movie_motion(session_id), _update_gr_movie_sound(session_id)

######## the movie of the audiobook

def movie_files(audiobook:str)->list:
    # the movie of an audiobook and its subtitles, none when it has no movie. Served from where they are: gradio would read and
    # copy a movie of some GB first
    movie = Movie.of(audiobook)
    if movie is None:
        return []
    files = [movie, Movie.subtitles(movie)]
    gr.set_static_paths(files)
    return files

def _close_gr_movie_player()->dict:
    # not visible=False: a component put in the page with its value does not show it
    return gr.update(visible='hidden', value=None)

def _update_gr_movie_player(session_id:str)->dict:
    session = context.get_session(session_id)
    audiobook = session.get('audiobook') if session else None
    movie = Movie.of(audiobook) if isinstance(audiobook, str) and os.path.exists(audiobook) else None
    if movie is None:
        return _close_gr_movie_player()
    # the subtitles are put in the page by header.js: once given to gr.Video, gradio wants their file at each update, deleted
    # or not
    movie_files(audiobook)
    return gr.update(visible=True, value=movie)

def _movie_sentence(session_id:str)->tuple:
    # (block, sentence) of the editor as the movie numbers them, (None, None) when it is closed or on an interlude
    session = context.get_session(session_id)
    if session and session.get('id', False) and session.get('audiobook_edit_block_id') is not None and session.get('audiobook_edit_sentence_idx') is not None:
        blocks = (session.get('blocks_saved') or {}).get('blocks', [])
        return next((x for x, block in enumerate(blocks) if get_sanitized(str(block['id'])) == session['audiobook_edit_block_id']), None), session['audiobook_edit_sentence_idx']
    return None, None

def _update_gr_row_movie_edit(session_id:str)->tuple:
    try:
        block, sentence = _movie_sentence(session_id)
        shot = movie_shot(session_id, block, sentence)[1] if block is not None else None
        if shot is not None:
            motion = shot.get('motion') or Story.motion({})
            return (
                gr.update(visible=True), gr.update(value=motion['mode'], label=legends['gr_images_motion'], choices=motion_mode_options()),
                gr.update(value=motion['text'], label=legends['gr_images_motion_text'], info=legends['gr_movie_edit_text_info'])
            )
    except Exception as e:
        error = f'_update_gr_row_movie_edit(): {e}'
        exception_alert(session_id, error)
    return gr.update(visible=False), gr.update(), gr.update()

######## the storyboard: from one page to the next

def _create_story(session_id:str, steps:list|None=None)->tuple:
    # the step to do next, or these ones, then edit_story(), _edit_dialogue(), _edit_scenes(), _edit_voices(), _edit_images() or
    # _edit_sounds() shows its page (status EDIT). What the user changed on the page before may leave something of its step to do
    session = context.get_session(session_id)
    step = session['story_step']
    before = {'scenes': 'outline', 'voices': 'scenes'}.get(step)
    if steps is None:
        # the characters are on the page of the chapters, with the scenes
        steps = [step, story_first_steps[-1]] if step == 'characters' else ([before] if before is not None and has_drafts(session_id, before) else []) + [step]
    error = create_story(session_id, steps)
    if error is None:
        return gr.update(value=''), True
    if session and session.get('id', False) and session['status'] != status_tags['DISCONNECTED']:
        session['status'] = status_tags['END']
    show_alert(session_id, {'type': 'warning', 'msg': error})
    return gr.update(value=error), False

def _change_gr_story_event(session_id:str)->tuple:
    # a page of the storyboard was left for a step, or after the last one for the audiobook. The task holds the
    # session, see _change_gr_blocks_event()
    context_tracker.begin_task(session_id)
    try:
        session = context.get_session(session_id)
        if session and session.get('id', False):
            if session['story_step']:
                return _create_story(session_id)
            for step in (step for step in ('images', story_sound_step) if step in story_steps_of(session)):
                # the pictures and the sounds nobody asked for yet, their pages are not shown again
                session['story_step'] = step
                progress, is_done = _create_story(session_id)
                session['story_step'] = session['story_page'] = ''
                if not is_done:
                    return progress, is_done
        return finalize_audiobook(session_id)
    finally:
        context_tracker.end_task(session_id)

def _load_story(session_id:str, page:str)->Story|None:
    # the story shown on the page of this step, None when it is not shown (another tab, session gone)
    session = context.get_session(session_id)
    if not (session and session.get('id', False) and session['status'] == status_tags['EDIT'] and session['story_page'] == page):
        return None
    story = Story(session['story_json'], '')
    story.load()
    return story

def _update_own_picture(story:Story, item:dict|None)->dict:
    # the picture the user gave of a character or of a place, none when it is a drawn one: the Looks page has it
    picture = (item or {}).get('picture')
    return gr.update(value=StoryFiles(story, 'pictures', [], True).path(picture['file']) if picture and Pictures.is_own(picture) else None)

def _place_of(story:Story, scene_id:str)->dict|None:
    name = next((scene['place'] for scene in story.data['scenes'] if scene['id'] == scene_id), '')
    return next((place for place in story.data['places'] if place['name'] == name), None)

def _change_own_picture(session_id:str, story:Story, item:dict|None, action:str, file:str|None)->None:
    # the picture the user drops on a character or on a place (own), or takes off (clear: gradio still sends it). The item is the
    # user's from now on: another reading keeps it
    if item is None or (action == 'own' and not file):
        return
    if action == 'own':
        try:
            story_pictures(session_id, story).own(item, file)
        except ValueError as e:
            # not a picture
            show_alert(session_id, {'type': 'warning', 'msg': str(e)})
            return
        item['locked'] = True
    elif item.get('picture'):
        # drawn from its sheet again
        item['picture'].update({"file": '', "model": '', "locked": False})
    story.save()

######## Dialogue page

def _speaker_name(name:str)->str:
    return {'': legends['story_narrator'], story_somebody: legends['story_somebody']}.get(name, name)

def _dialogue_parts(session_id:str, story:Story, who:str|None)->list:
    # the lists of the page: the lines of who in a chapter, everybody by default, story_page_lines at most.
    # [(name, "chapter:first line", lines)]
    parts = []
    for idx, chapter in enumerate(story_kept_chapters(session_id)):
        lines = [line for line in story.data['dialogue'] if line['chapter'] == chapter and who in (None, story_everybody, line['speaker'])]
        for start in range(0, len(lines), story_page_lines):
            part = lines[start:start + story_page_lines]
            parts.append((f'{idx + 1}' + (f' ({start + 1}-{start + len(part)} / {len(lines)})' if len(lines) > story_page_lines else f' ({len(lines)})'), f'{chapter}:{start}', part))
    return parts

def _show_dialogue(session_id:str, story:Story, line_id:str|None, who:str|None, part_id:str|None)->tuple:
    # outputs_dialogue_page: what the page shows, for the next event, the lines of the chosen speaker in the chosen chapter, and the sheet of line_id, the first ones by default
    kept = story_kept_chapters(session_id)
    counts = Counter(line['speaker'] for line in story.data['dialogue'] if line['chapter'] in kept)
    if who not in counts:
        # everybody, or somebody who has no line anymore
        who = story_everybody
    parts = _dialogue_parts(session_id, story, who)
    whos = [(legends['gr_dialogue_who_all'].format(count=sum(counts.values())), story_everybody)] + [(f'{_speaker_name(name)} ({count})', name) for name, count in counts.most_common()]
    part = next((x for x in parts if any(line['id'] == line_id for line in x[2])), None) if part_id is None else None
    part = part or next((x for x in parts if x[1] == part_id), parts[0] if parts else ('', '', []))
    line = next((x for x in part[2] if x['id'] == line_id), part[2][0] if part[2] else None)
    updates = [gr.update(choices=whos, value=who), gr.update(choices=[x[:2] for x in parts], value=part[1] or None)]
    if line is None:
        return json.dumps({"line": None, "speaker": None, "who": who, "part": None}), *updates, gr.update(choices=[], value=None), gr.update(value=''), gr.update(value=None, choices=[]), gr.update(value=False, visible=False), gr.update(value=False)
    choices = [(('🔒 ' if x['locked'] else '') + f"{_speaker_name(x['speaker'])}: " + (x['text'] if len(x['text']) <= 90 else f"{x['text'][:90]}…"), x['id']) for x in part[2]]
    speakers = [(('' if c['keep'] else '✖ ') + c['name'], c['name']) for c in story.data['characters']]
    is_named = line['speaker'] not in ('', story_somebody)
    return (
        json.dumps({"line": line['id'], "speaker": line['speaker'], "who": who, "part": part[1]}), *updates, gr.update(choices=choices, value=line['id']), gr.update(value=story_around(session_id, line)),
        gr.update(choices=[(_speaker_name(''), '')] + speakers + [(_speaker_name(story_somebody), story_somebody)], value=line['speaker']),
        gr.update(label=legends['gr_dialogue_all'].format(name=line['speaker']), value=False, visible=is_named), gr.update(value=line['locked'])
    )

######## Chapters page

def _style_name(style:str)->str:
    # its name, or how the words of the user begin
    return next((legends[f'image_style_{name}'] for name, words in image_styles.items() if words == style), style if len(style) <= 30 else f'{style[:30].rstrip()}…')

def _style_value(style:str)->str:
    # its value in the lists of the styles: its name, or the words of the user
    return next((name for name, words in image_styles.items() if words == style), style or image_style_auto)

def _show_chapter_options(session:dict, story:Story, chapter:int, shown:list=chapter_options)->list:
    # what a chapter has of its own, the first choice of each list is what the movie has: on the main page, or for the music and the volumes on the
    # page of the sounds. Nothing for the chapter 0, the whole movie. shown: these ones of chapter_options
    kinds = movie_sounds[story.option(chapter, 'movie_sound') or session['movie_sound']] if has_movie(session) else []
    data = story.data
    settings = {
        # its choices, the one of the movie, whether it does something in this chapter, the text of any other choice
        "image_style": (image_style_options(), _style_value(data['image_style']), session['image_model'] != image_model_none, legends['gr_image_style']),
        "movie_motion": (movie_motion_options(), session['movie_motion'], has_movie(session), '{value}'),
        "movie_sound": (movie_sound_options(), session['movie_sound'], has_movie(session), '{value}'),
        "music_style": ([(legends['gr_story_music_style'].format(style=label), style) for label, style in music_style_options()], data['music_style'] or chapter_auto, 'music' in kinds, legends['gr_story_music_style']),
        **{f'{kind}_volume': ([(legends[f'gr_story_{kind}_volume'].format(value=volume), volume) for volume in chapter_volumes], data[f'{kind}_volume'], kind in kinds, legends[f'gr_story_{kind}_volume']) for kind in sound_fields}
    }
    updates = []
    for option in shown:
        choices, value, is_used, text = settings[option]
        own = story.option(chapter, option)
        own = chapter_auto if own == '' else _style_value(own) if option == 'image_style' else own
        name_of = lambda value: next((label for label, name in choices if name == value), legends['gr_story_music_auto'] if value == chapter_auto else text.format(value=value, style=value))
        if option.endswith('_volume') and own not in (chapter_auto, *chapter_volumes):
            choices = sorted([*choices, (name_of(own), own)], key=lambda choice: choice[1])
        updates.append(gr.update(
            choices=[(legends['gr_story_auto'].format(value=name_of(value)), chapter_auto), *(choice for choice in choices if choice[1] != chapter_auto)],
            value=own, visible=bool(chapter) and is_used
        ))
    return updates

def _collect_chapter_options(story:Story, chapter:int, values:dict)->None:
    # {one of chapter_options: what its list has}, picked or typed
    for option, value in values.items():
        if option.endswith('_volume'):
            digits = re.search(r'\d+', str(value))
            value = min(int(digits[0]), sound_volume_max) if digits else chapter_auto
        story.set_option(chapter, option, value)

def _chapter_characters(story:Story, chapter:int, chapters:list)->list:
    # who speaks or is seen in a chapter, and who is in none of them, somebody just added for example. 0: everybody
    there = {number: {line['speaker'] for line in story.data['dialogue'] if line['chapter'] == number} for number in chapters}
    for scene in story.data['scenes']:
        if scene['chapter'] in there:
            there[scene['chapter']].update(scene['characters'], *([shot['speaker'], *shot['characters']] for shot in scene['shots']))
    somewhere = set().union(*there.values())
    return [c for c in story.data['characters'] if not chapter or c['name'] in there[chapter] or c['name'] not in somewhere]

def _show_story(story:Story, characters:list, story_id:str|None)->tuple:
    # (character, updates): the list of these characters and the sheet of story_id, the first one by default
    character = next((c for c in characters if c['id'] == story_id), characters[0] if characters else None)
    choices = [(('' if c['keep'] else '✖ ') + ('🔒 ' if c['locked'] else '') + c['name'] + (f" ({c['mentions']})" if c['mentions'] else ''), c['id']) for c in characters]
    if character is None:
        return None, [gr.update(choices=[], value=None), gr.update(visible=False), gr.update(interactive=False), gr.update(value=None), *[gr.update() for _ in story_fields]]
    values = [', '.join(character[field]) if field == 'aliases' else character[field] for field in story_fields]
    return character, [gr.update(choices=choices, value=character['id']), gr.update(visible=True), gr.update(interactive=True), _update_own_picture(story, character), *[gr.update(value=value) for value in values]]

def _show_chapters(session_id:str, story:Story, page:dict, length:float|None=None, is_typed:bool=False)->tuple:
    # outputs_story_page: a chapter, its options, its characters and its scenes, with the sheet of one of each, the first ones by default. The
    # chapter 0 is the whole movie. length: the one typed, not used yet. is_typed: the sheet of the character stays as it is on the page
    chapters = story_kept_chapters(session_id)
    chapter = page.get('chapter') if page.get('chapter') in (0, *chapters) else chapters[0] if chapters else 0
    outline = _outline(session_id, story)
    numbers = _scene_numbers(outline.scenes, chapters)
    titles = story_chapter_titles(session_id)
    choices = [(legends['gr_story_chapter_all'].format(count=len(chapters)), 0)] + [(f'{i + 1}. {titles[number]}', number) for i, number in enumerate(chapters)]
    character, characters = _show_story(story, _chapter_characters(story, chapter, chapters), page.get('character'))
    if is_typed:
        characters[3:] = [gr.update() for _ in characters[3:]]
    scene, scenes = _show_outline(story, outline, [x for x in outline.scenes if not chapter or x['chapter'] == chapter], numbers, page.get('scene'))
    total = '\n'.join(legends[f'gr_outline_total_{what}'].format(
        total=Outline.duration(part.total()), whole=Outline.duration(part.total(True)), count=sum(1 for x in part.scenes if x['outline'] != 'leave_out'), scenes=len(part.scenes)
    ) for what, part in (*([('chapter', Outline(story, [chapter]))] if chapter else []), ('movie', outline)))
    return (
        json.dumps({"chapter": chapter, "character": character['id'] if character is not None else None, "scene": scene['id'] if scene is not None else None}),
        gr.update(choices=choices, value=chapter), *_show_chapter_options(context.get_session(session_id), story, chapter),
        gr.update(value=story.data['movie_length'] if length is None else length, info=legends['gr_outline_length_info'].format(whole=Outline.duration(outline.total(True)))),
        gr.update(value=total), *characters, *scenes
    )

def _collect_chapters(session_id:str, story:Story, page:dict, action:str, sheet:tuple, value:Any=None)->None:
    # what the page shows of the chapter and of its scene into the story, not the sheet of the character: see _collect_story(). value: the
    # shots ticked, when the action is about them
    values = dict(zip(chapter_fields, sheet))
    old = json.dumps(story.data)
    if page.get('chapter'):
        _collect_chapter_options(story, page['chapter'], {option: values[option] for option in chapter_options})
    place = _place_of(story, page.get('scene'))
    look = ' '.join(str(values['look'] or '').split())
    if place is not None and look != place['look']:
        # the same for every scene there
        place.update({"look": look, "locked": True})
    if json.dumps(story.data) != old:
        story.save()
    _collect_outline(story, page.get('scene'), action, sheet[len(chapter_fields) + len(story_fields):], value)

def _collect_story(story:Story, story_id:str|None, sheet:tuple)->None:
    # the sheet of the page into its character. Raises ValueError when it cannot be (no name, a name twice)
    idx = next((i for i, c in enumerate(story.data['characters']) if c['id'] == story_id), None)
    if idx is None:
        return
    old = story.data['characters'][idx]
    new = Story.character({**old, **dict(zip(story_fields, sheet))})
    if any(new[field] != old[field] for field in story_fields if field != 'keep'):
        # corrected by hand: the LLM must not write it again
        new['locked'] = True
    if new == old:
        return
    characters = [dict(c) for c in story.data['characters']]
    characters[idx] = new
    if new['narrator'] and not old['narrator']:
        # one narrator only, the last one ticked
        for i, character in enumerate(characters):
            character['narrator'] = i == idx
    Story.check(characters)
    story.data['characters'] = characters
    if new['name'] != old['name']:
        story.rename({old['name']: new['name']})
    story.save()

def _outline(session_id:str, story:Story)->Outline:
    return Outline(story, story_kept_chapters(session_id))

def _scene_numbers(scenes:list, chapters:list)->dict:
    # {id: "2.3"}, the third scene of the second chapter of the movie. scenes: all the ones of these chapters, also left out
    numbers, found = Counter(), {}
    for scene in scenes:
        numbers[scene['chapter']] += 1
        found[scene['id']] = f"{chapters.index(scene['chapter']) + 1}.{numbers[scene['chapter']]}"
    return found

def _look_info(scene:dict, scenes:list, numbers:dict)->str:
    # which ones of these scenes happen at the place of this one
    there = [numbers[x['id']] for x in scenes if x['place'] == scene['place']]
    return legends['gr_scene_look_info'].format(count=len(there), scenes=', '.join(there[:12]) + (', …' if len(there) > 12 else ''))

def _show_outline(story:Story, outline:Outline, scenes:list, numbers:dict, scene_id:str|None)->tuple:
    # (scene, updates): the list of these scenes, the sheet of scene_id, the first one by default, and its place
    scene = next((x for x in scenes if x['id'] == scene_id), scenes[0] if scenes else None)
    if scene is None:
        return None, [gr.update(choices=[], value=None), gr.update(visible=False), gr.update(visible=False), gr.update(value='', visible=False), gr.update(value=None), *[gr.update() for _ in outline_fields]]
    choices = []
    for x in scenes:
        seconds = Outline.duration(outline.seconds(x, True))
        if x['outline'] == 'shorten':
            seconds = legends['outline_part'].format(part=Outline.duration(outline.seconds(x)), whole=seconds)
        choices.append((f"{ {'keep': '✔', 'shorten': '✂', 'leave_out': '✖'}[x['outline']]} {'🔒 ' if x['outline_locked'] else ''}{numbers[x['id']]} {x['title'] or x['place']} ({seconds})", x['id']))
    passages = [((f'{Script.name(shot["speaker"])}: ' if shot['speaker'] else '') + ' '.join(shot['sentences']), shot['id']) for shot in scene['shots']]
    values = {**scene, "weight": scene['weight'] or None, "shots": [shot['id'] for shot in scene['shots'] if shot.get('keep', True)]}
    place = _place_of(story, scene['id'])
    look = gr.update(value='', visible=False) if place is None else gr.update(value=place['look'], label=legends['gr_outline_look'].format(name=place['name']), info=_look_info(scene, outline.scenes, numbers), visible=True)
    return scene, [
        gr.update(choices=choices, value=scene['id']), gr.update(visible=True), gr.update(visible=place is not None), look, _update_own_picture(story, place),
        *[gr.update(value=values[field], choices=passages, visible=scene['outline'] == 'shorten') if field == 'shots' else gr.update(value=values[field]) for field in outline_fields]
    ]

def _collect_outline(story:Story, scene_id:str|None, action:str, sheet:tuple, value:Any=None)->None:
    # the sheet of the page into its scene. What the user picks there stays when the length changes
    scene = next((x for x in story.data['scenes'] if x['id'] == scene_id), None)
    if scene is None:
        return
    old = json.dumps(story.data)
    values = dict(zip(outline_fields, sheet))
    scene['summary'] = ' '.join(str(values['summary'] or '').split())
    if values['weight'] in story_weights:
        scene['weight'] = values['weight']
    if action == 'lock':
        scene['outline_locked'] = bool(values['outline_locked'])
    elif action == 'outline' and values['outline'] in story_outlines and values['outline'] != scene['outline']:
        scene.update({"outline": values['outline'], "outline_locked": True})
    elif action == 'shots' and scene['outline'] == 'shorten':
        Outline.pick(scene, value or [])
    if json.dumps(story.data) != old:
        story.save()

######## Scenes page

def _shot_script(story:Story, shot:dict)->str:
    # a shot as the script has it: what we see, then a line for each voice we hear
    silence = story.silence(shot)
    seconds = silence if silence is not None else Scenes.seconds(' '.join(shot['sentences']))
    lines = [': '.join(value for value in (f"{'🎬 ' if silence is not None else ''}{Script.framing(shot)}, {max(1, round(seconds))} s", Script.seen(shot)) if value)]
    for speaker, words in Script.voices(shot):
        name = Script.name(speaker)
        lines.append((f'({name})' if shot['kind'] == 'thought' and speaker else f'{name}:') + f' {words if len(words) <= 160 else words[:160] + "…"}')
    return '\n'.join(lines)

def _show_scenes(session_id:str, story:Story, scene_id:str|None, shot_id:str|None)->tuple:
    # outputs_scenes_page: the scenes and the sheet of scene_id, its shots and the sheet of shot_id, the first ones by default
    # What the outline leaves out of a scene is there, not a scene left out
    chapters = story_kept_chapters(session_id)
    scenes = [scene for scene in story.data['scenes'] if scene['chapter'] in chapters]
    numbers = _scene_numbers(scenes, chapters)
    scenes = [scene for scene in scenes if Story.shown(scene)]
    if not scenes:
        return '', '', gr.update(choices=[], value=None), gr.update(choices=[], value=None), gr.update(choices=[], value=None), gr.update(value=None), *[gr.update() for _ in (*scene_fields, *shot_fields)]
    scene = next((x for x in scenes if x['id'] == scene_id), scenes[0])
    shown = Story.shown(scene)
    shot = next((x for x in scene['shots'] if x['id'] == shot_id), shown[0])
    scene_choices = [(('🔒 ' if x['locked'] else '') + f"{numbers[x['id']]} {x['title'] or x['place']} ({len(Story.shown(x))})", x['id']) for x in scenes]
    order = {x['id']: i + 1 for i, x in enumerate(shown)}
    shot_choices = [((f"{order[x['id']]}. " if x['id'] in order else '✖ ') + _shot_script(story, x), x['id']) for x in scene['shots']]
    names = [(('' if c['keep'] else '✖ ') + c['name'], c['name']) for c in story.data['characters']]
    place = next((place for place in story.data['places'] if place['name'] == scene['place']), None)
    updates = []
    for field in scene_fields:
        if field == 'place':
            updates.append(gr.update(choices=[place['name'] for place in story.data['places']], value=scene['place']))
        elif field == 'characters':
            updates.append(gr.update(choices=names, value=scene['characters']))
        else:
            updates.append(gr.update(value=scene[field]) if field in scene else gr.update(value=scene['place']) if field == 'look_of' else gr.update(
                value=place['look'] if place is not None else '', info=_look_info(scene, scenes, numbers) if place is not None else ''
            ))
    for field in shot_fields:
        if field == 'speaker':
            updates.append(gr.update(choices=[('—', '')] + names + [(legends['story_somebody'], story_somebody)], value=shot['speaker']))
        elif field == 'characters':
            updates.append(gr.update(choices=names, value=shot['characters']))
        elif field == 'keep':
            updates.append(gr.update(value=shot['id'] in order, info=legends['gr_shot_keep_info'] if shot.get('draft') else ''))
        elif field in ('seconds', 'spoken'):
            updates.append(gr.update(value=shot.get(field), visible=shot['kind'] == 'prompt' if field == 'seconds' else bool(shot['speaker'])))
        elif field == 'action':
            # the text of a prompt is what we see
            updates.append(gr.update(value=shot[field], visible=shot['kind'] != 'prompt'))
        else:
            updates.append(gr.update(value=shot[field]))
    sentences = gr.update(choices=[(text, i) for i, text in enumerate(shot['sentences'])], value=None)
    return scene['id'], shot['id'], gr.update(choices=scene_choices, value=scene['id']), gr.update(choices=shot_choices, value=shot['id']), sentences, _update_own_picture(story, place), *updates

def _collect_scene(story:Story, scene_id:str, shot_id:str, sheet:tuple, action:str='')->None:
    # the two sheets of the page into their scene and shot. Raises ValueError when they cannot be. action speaker: the
    # speaker was just picked, so it tells whether somebody speaks, else the kind does. The other list still has its
    # old value: gradio sends this event twice, the second one before the page shows the answer of the first
    idx = next((i for i, scene in enumerate(story.data['scenes']) if scene['id'] == scene_id), None)
    if idx is None:
        return
    old = story.data['scenes'][idx]
    values = dict(zip(scene_fields, sheet))
    look = ' '.join(str(values.pop('look') or '').split())
    look_of = Story.key(values.pop('look_of') or '')
    new = Story.scene({**old, **values}, story.data['characters'])
    old_shot = next((shot for shot in old['shots'] if shot['id'] == shot_id), None)
    plain = lambda shot: {field: value for field, value in shot.items() if field != 'keep'}
    if old_shot is not None:
        fields = dict(zip(shot_fields, sheet[len(scene_fields):]))
        is_kept = bool(fields.pop('keep'))
        if action == 'speaker':
            fields['kind'] = 'narration' if not fields['speaker'] else 'speech' if fields['kind'] in ('narration', 'prompt') else fields['kind']
        if old_shot['kind'] != 'prompt':
            # just made one: as long as its text asks for
            fields['seconds'] = None
        if fields['action']:
            # the user told what it shows
            fields['draft'] = False
        new['shots'] = [Story.shot({**shot, **fields}, story.data['characters']) if shot['id'] == shot_id else shot for shot in new['shots']]
        if action == 'keep' and is_kept != Story.is_shown(old, old_shot):
            shown = [shot['id'] for shot in Story.shown(old) if shot['id'] != shot_id] + ([shot_id] if is_kept else [])
            if not shown:
                error = legends['error_scenes_last_shot']
                raise ValueError(error)
            Outline.pick(new, shown)
    places = {Story.key(place['name']): place for place in story.data['places']}
    place = places.get(Story.key(new['place']))
    if place is not None:
        new['place'] = place['name']
    # a shot left out does not lock the sheet of its scene, "outline_locked" keeps this choice
    changed = any(new[field] != old[field] for field in new if field not in ('locked', 'outline', 'outline_locked', 'shots')) or [plain(shot) for shot in new['shots']] != [plain(shot) for shot in old['shots']]
    if place is not None and Story.key(place['name']) == look_of and look != place['look']:
        # the look of the place, the same for every scene there
        place.update({"look": look, "locked": True})
        changed = True
    elif place is None and new['place']:
        # a new place: the look typed with it, not the one of the place before
        typed = look if look_of not in places or look != places[look_of]['look'] else ''
        story.data['places'].append({"name": new['place'], "look": typed, "locked": bool(typed)})
    if changed and not old['locked']:
        new['locked'] = True
    if changed or new != old:
        story.data['scenes'][idx] = new
        story.save()

def _speech_of(story:Story, shot_id:str)->tuple:
    # who says what in a shot
    return next(((shot['speaker'], shot['spoken']) for scene in story.data['scenes'] for shot in scene['shots'] if shot['id'] == shot_id), ('', ''))

def _follow_shot(story:Story, shot_id:str, old:tuple)->None:
    # who speaks in this shot is what the dialogue says too, when the user changed it: another reading of the shots starts from there.
    # old: its _speech_of() before
    if _speech_of(story, shot_id) != old:
        Dialogue(story).follow_shots(story.data['scenes'], shot_id)
        story.save()

######## Voices page

def _show_voices(session_id:str, voices:Voices, name:str|None)->tuple:
    # outputs_voices_page: who speaks and the voice of name, the off voice by default
    speakers = voices.speakers(story_kept_chapters(session_id))
    names = {'': legends['story_off_voice'], story_somebody: legends['story_somebody']}
    if voices.teller is not None:
        names[''] += f" ({voices.teller['name']})"
    choices = [(('🔒 ' if voices.entry(s['name'])['locked'] else '') + f"{names.get(s['name'], s['name'])} ({s['shots']})", s['name']) for s in speakers]
    speaker = next((s for s in speakers if s['name'] == name), speakers[0])
    name = speaker['name']
    entry = voices.entry(name)
    character = voices.character(name)
    about = ''
    if character is not None:
        about = '\n'.join(line for line in (
            ', '.join(legends[f'story_{value}'] for value in (character['gender'], character['age']) if value != 'unknown'),
            character['voice'] or character['personality']
        ) if line)
    lines = '\n'.join(speaker['lines'][:8])
    return (
        name, gr.update(choices=choices, value=name), gr.update(value=about, visible=bool(about)), gr.update(value=entry['file']), gr.update(value=entry['locked']),
        gr.update(value=voices.story.data['narrate']),
        gr.update(value=voices.story.data['narrate_speeches'], interactive=voices.story.data['narrate']), gr.update(value=voices.path(entry['file']) if entry['file'] else None), gr.update(value=lines)
    )

def _collect_voice(session_id:str, action:str, name:str, file:str|None, locked:bool, is_narrated:bool, has_asides:bool)->Voices|None:
    # the page into the story file, None when it is not shown (another tab, session gone). The box of the lock counts
    # when it is the one clicked: gradio sends a picked voice twice, the second time with the box as it was before
    story = _load_story(session_id, 'voices')
    if story is None:
        return None
    voices = story_voices(session_id, story)
    entry = voices.entry(name)
    old = json.dumps(story.data)
    if entry is not None:
        file = file or ''
        if file != entry['file'] and (not file or voices.path(file) is not None):
            # picked by hand: ⇄ must not replace it
            entry.update({"file": file, "locked": True})
        elif action == 'lock':
            entry['locked'] = bool(locked)
    story.data.update({"narrate": bool(is_narrated), "narrate_speeches": bool(has_asides)})
    if json.dumps(story.data) != old:
        story.save()
    return voices

######## Pictures page

def _load_pictures(session_id:str)->Pictures|None:
    # the pictures of the page shown, None when it is not (another tab, session gone)
    session = context.get_session(session_id)
    if not (session and session.get('id', False) and session['story_page'] in story_image_steps):
        return None
    story = _load_story(session_id, session['story_page'])
    return story_pictures(session_id, story) if story is not None else None

def _show_images(session_id:str, pictures:Pictures, group:str|None, item_id:str|None)->tuple:
    # outputs_images_page: the pictures of group (the characters, the places, or a scene) and the sheet of item_id,
    # the first ones by default
    is_looks = context.get_session(session_id)['story_page'] == 'looks'
    if is_looks:
        groups = [(legends['images_characters'].format(count=len(pictures.characters)), 'character:'), (legends['images_places'].format(count=len(pictures.places)), 'place:')]
    else:
        groups = [(f"{i + 1}. {scene['title'] or scene['place']} ({sum(1 for shot in Story.shown(scene) if (shot.get('picture') or {}).get('file'))}/{len(Story.shown(scene))})", scene['id']) for i, scene in enumerate(pictures.scenes)]
    if group not in [value for _, value in groups]:
        # a book without any character begins with its places
        group = next((value for _, value in groups if pictures.items(value)), groups[0][1]) if groups else ''
    items = pictures.items(group, None if is_looks else ['shot']) if groups else []
    ids = [Pictures.id_of(kind, item) for kind, item in items]
    # the one of another style when a picture of the user takes the place of all of them, or leaves it
    idx = ids.index(item_id) if item_id in ids else next((i for i, x in enumerate(ids) if item_id and x.partition('|')[0] == item_id.partition('|')[0]), 0)
    gallery = []
    for i, (kind, item) in enumerate(items):
        picture = item.get('picture')
        # ⇄: not drawn yet, or not as it is now
        caption = ('🔒 ' if picture and picture['locked'] else '' if pictures.is_done(kind, item) else '⇄ ') + (item['name'] + (f" · {_style_name(item['style'])}" if 'of' in item else '') if is_looks else f"{i + 1}. {' '.join(item['sentences'])[:40]}")
        gallery.append((pictures.thumbnail(item), caption))
    if not items:
        return group, '', gr.update(choices=groups, value=group or None), gr.update(value=[]), gr.update(value=None), gr.update(value=''), gr.update(value=''), gr.update(visible=False), gr.update(visible=False), gr.update(visible=False), gr.update(value=False)
    kind, item = items[idx]
    picture = item.get('picture') or Story.picture({})
    if kind == 'shot':
        about = '\n'.join(text for text in (' '.join(item['sentences']), item['action'] and f"({item['action']})") if text)
    else:
        about = pictures.source(kind, item)
    light = pictures.scene_of[item['id']].get('light', {}).get('text', '') if kind == 'shot' else ''
    motion = item.get('motion') or Story.motion({})
    is_moving = kind == 'shot' and pictures.motion_of(pictures.scene_of[item['id']]) != motion_none
    return (
        group, Pictures.id_of(kind, item), gr.update(choices=groups, value=group), gr.update(value=gallery, selected_index=idx),
        gr.update(value=pictures.path(picture['file']) if picture['file'] else None), gr.update(value=about),
        gr.update(value=pictures.written(item)), gr.update(value=light, visible=not is_looks),
        gr.update(value=motion['mode'], visible=is_moving), gr.update(value=motion['text'], visible=is_moving and pictures.movement(item) != 'still'), gr.update(value=picture['locked'])
    )

def _collect_image(session_id:str, action:str, item_id:str, text:str, light:str, motion:str, motion_text:str, locked:bool)->Pictures|None:
    # the page into the story file, None when it is not shown. A corrected text is of the sheet as it is now: the LLM
    # writes it again only when the sheet changes, or when it is emptied
    pictures = _load_pictures(session_id)
    if pictures is None:
        return None
    data = pictures.story.data
    old = json.dumps(data)
    text, light, motion_text = (' '.join((value or '').split()) for value in (text, light, motion_text))
    kind, item = pictures.find(item_id)
    if item is not None:
        picture = Pictures.picture(item)
        if text != pictures.written(item):
            pictures.correct(kind, item, text)
        if action == 'lock':
            picture['locked'] = bool(locked and picture['file'])
        if kind == 'shot':
            scene = pictures.scene_of[item['id']]
            if light != scene.get('light', {}).get('text', ''):
                pictures.correct('light', scene, light)
            field = item.get('motion') or Story.motion({})
            if pictures.motion_of(scene) != motion_none and (motion, motion_text) != (field['mode'], field['text']) and motion in motion_modes:
                is_told = motion_text != field['text']
                item['motion'] = {**field, "mode": motion}
                if is_told:
                    pictures.correct('motion', item, motion_text)
    if json.dumps(data) != old:
        pictures.story.save()
    return pictures

######## Sounds page

def _load_sounds(session_id:str)->Sounds|None:
    # the sounds of the page shown, None when it is not (another tab, session gone)
    story = _load_story(session_id, story_sound_step)
    return story_sounds(session_id, story) if story is not None else None

def _show_sounds(session_id:str, sounds:Sounds, scene_id:str|None)->tuple:
    # outputs_sounds_page: the scenes and what is heard in scene_id, the first one by default
    data = sounds.story.data
    choices = []
    scenes = [scene for scene in sounds.scenes if sounds.kinds_of(scene)]
    for i, scene in enumerate(sounds.scenes):
        if scene not in scenes:
            # its chapter has the voices only
            continue
        # ⇄: not made yet, or not as it is now
        mark = '⇄ ' if sounds.todo(scene['id']) else '🔒 ' if any((scene.get(kind) or {}).get('locked') for kind in sounds.kinds) else ''
        choices.append((f"{mark}{i + 1}. {scene['title'] or scene['place']}", scene['id']))
    scene = next((scene for scene in scenes if scene['id'] == scene_id), scenes[0] if scenes else None)
    about = '\n'.join(text for text in (', '.join(value for value in (scene['place'], scene['time'], scene['mood']) if value), ' '.join(shot['action'] for shot in Story.shown(scene)[:3])) if text) if scene is not None else ''
    chapter = scene['chapter'] if scene is not None else 0
    label = legends['gr_sounds_chapter'].format(chapter=story_kept_chapters(session_id).index(chapter) + 1 if chapter else '')
    own = [{**update, "label": label} for update in _show_chapter_options(context.get_session(session_id), sounds.story, chapter, chapter_sound_options)]
    updates, players = [], []
    for kind in sound_fields:
        sound = (scene.get(kind) if scene is not None else None) or Story.sound({})
        updates += [gr.update(value=sound['on']), gr.update(value=sound['text']), gr.update(value=sound['locked'])]
        players += [gr.update(visible=scene is not None and kind in sounds.kinds_of(scene)), gr.update(value=sounds.path(sound['file']) if sound['file'] else None)]
    return (
        scene['id'] if scene is not None else '', gr.update(choices=choices, value=scene['id'] if scene is not None else None), gr.update(value=about), *players,
        gr.update(value=data['music_style'], visible='music' in sounds.kinds), *[gr.update(value=data[f'{kind}_volume'], visible=kind in sounds.kinds) for kind in sound_fields], *updates, *own
    )

def _collect_sounds(session_id:str, action:str, scene_id:str, style:str|None, music_volume:float|None, ambience_volume:float|None, *sheet)->Sounds|None:
    # the page into the story file, None when it is not shown. The box of a lock counts when it is the one clicked, like a voice
    sounds = _load_sounds(session_id)
    if sounds is None:
        return None
    data = sounds.story.data
    old = json.dumps(data)
    scene = next((scene for scene in sounds.scenes if scene['id'] == scene_id), None)
    style = ' '.join((style or '').split())
    if style and 'music' in sounds.kinds:
        data['music_style'] = style
    if scene is not None:
        _collect_chapter_options(sounds.story, scene['chapter'], dict(zip(chapter_sound_options, sheet[-len(chapter_sound_options):])))
    for i, (kind, volume) in enumerate(zip(sound_fields, (music_volume, ambience_volume))):
        if kind not in sounds.kinds:
            continue
        is_on, text, locked = sheet[i * 3:i * 3 + 3]
        if volume is not None:
            data[f'{kind}_volume'] = min(max(round(volume), 0), sound_volume_max)
        if scene is not None and kind in sounds.kinds_of(scene):
            sound = sounds.sound(kind, scene)
            sound['on'] = bool(is_on)
            text = ' '.join((text or '').split())
            if text != sound['text']:
                sounds.correct(kind, scene, text)
            if action == f'lock_{kind}':
                sound['locked'] = bool(locked and sound['file'])
    if json.dumps(data) != old:
        sounds.story.save()
    return sounds

class StoryInterface:
    # the elem_id of its buttons, a legend tooltip_<elem_id> each
    tooltips_buttons = [
        'gr_movie_edit_save_btn',
        'gr_dialogue_download_btn', 'gr_dialogue_again_btn', 'gr_dialogue_cancel_btn',
        'gr_story_dialogue_btn', 'gr_story_add_btn', 'gr_story_del_btn', 'gr_story_upload_btn', 'gr_story_download_btn', 'gr_story_again_btn', 'gr_story_cancel_btn', 'gr_story_confirm_btn',
        'gr_outline_fit_btn', 'gr_outline_again_btn',
        'gr_scenes_download_btn', 'gr_scenes_script_btn', 'gr_scenes_again_btn', 'gr_scene_cut_btn', 'gr_scene_join_btn', 'gr_scene_prompt_btn', 'gr_scene_again_btn', 'gr_shot_cut_btn', 'gr_shot_join_btn', 'gr_scenes_cancel_btn', 'gr_scenes_confirm_btn',
        'gr_voices_download_btn', 'gr_voices_again_btn', 'gr_voice_again_btn', 'gr_voices_cancel_btn', 'gr_voices_confirm_btn',
        'gr_images_download_btn', 'gr_images_again_btn', 'gr_image_again_btn', 'gr_images_cancel_btn', 'gr_images_confirm_btn',
        'gr_sounds_download_btn', 'gr_sounds_again_btn', 'gr_sounds_music_again_btn', 'gr_sounds_ambience_again_btn', 'gr_sounds_cancel_btn', 'gr_sounds_confirm_btn'
    ]

    ######## its components

    def build_options(self)->None:
        # beside the options of the conversion
        with gr.Row(elem_id='gr_row_story'):
            self.gr_story_enabled = gr.Checkbox(label=legends['gr_story_enabled'], elem_id='gr_story_enabled', value=False, interactive=True, scale=1)
            self.gr_ebook_type = gr.Dropdown(show_label=False, elem_id='gr_ebook_type', choices=ebook_type_options(), type='value', value=ebook_type_auto, interactive=True, scale=1, min_width=130)
            self.gr_llm_model = gr.Dropdown(show_label=False, elem_id='gr_llm_model', choices=llm_model_options(), type='value', value=default_llm_model, interactive=llm_external() is None, scale=1, min_width=130)
            self.gr_image_model = gr.Dropdown(show_label=False, elem_id='gr_image_model', choices=image_model_options(), type='value', value=default_image_model, interactive=True, scale=1, min_width=130)
            self.gr_image_style = gr.Dropdown(show_label=False, elem_id='gr_image_style', choices=image_style_options(), allow_custom_value=True, type='value', value=image_style_auto, interactive=True, scale=1, min_width=130)
            self.gr_movie_size = gr.Dropdown(show_label=False, elem_id='gr_movie_size', choices=movie_size_options(), type='value', value=default_movie_size, interactive=True, scale=1, min_width=130)
            self.gr_movie_motion = gr.Dropdown(show_label=False, elem_id='gr_movie_motion', choices=movie_motion_options(), type='value', value=default_movie_motion, interactive=True, scale=1, min_width=130)
            self.gr_movie_sound = gr.Dropdown(show_label=False, elem_id='gr_movie_sound', choices=movie_sound_options(), type='value', value=default_movie_sound, interactive=True, scale=1, min_width=130)
        self.options = [self.gr_story_enabled, self.gr_ebook_type, self.gr_llm_model, self.gr_image_model, self.gr_image_style, self.gr_movie_size, self.gr_movie_motion, self.gr_movie_sound]

    def build_movie_player(self)->None:
        # above the player of the audiobook
        self.gr_movie_player = gr.Video(elem_id='gr_movie_player', show_label=False, interactive=False, visible='hidden', autoplay=False, buttons=[])

    def build_movie_edit(self)->None:
        # in the editor of a sentence of the audiobook
        # how the shot of the sentence moves in the movie, when a video model made it
        with gr.Row(elem_id='gr_row_movie_edit', visible=False) as self.gr_row_movie_edit:
            self.gr_movie_edit_mode = gr.Dropdown(label=legends['gr_images_motion'], elem_id='gr_movie_edit_mode', choices=motion_mode_options(), type='value', value=motion_modes[0], interactive=True, scale=1, min_width=160)
            self.gr_movie_edit_text = gr.Textbox(label=legends['gr_images_motion_text'], info=legends['gr_movie_edit_text_info'], elem_id='gr_movie_edit_text', lines=2, max_lines=4, interactive=True, scale=3, min_width=200)
            self.gr_movie_edit_save_btn = gr.Button(elem_id='gr_movie_edit_save_btn', value='✔', elem_classes=['small-btn-green'], variant='secondary', interactive=True, scale=0, min_width=60)
        self.gr_movie_edit = [self.gr_row_movie_edit, self.gr_movie_edit_mode, self.gr_movie_edit_text]

    def build_pages(self)->None:
        # one page after each step of core_story.create_story(), in the place of the main one
        self._build_chapters()
        self._build_dialogue()
        self._build_scenes()
        self._build_voices()
        self._build_images()
        self._build_sounds()
        self.gr_story_event = gr.Number(value=0, visible=False, precision=0)
        self.gr_story_file = gr.JSON(elem_id='gr_story_file', visible='hidden')
        self.gr_images_zip = gr.File(elem_id='gr_images_zip', visible='hidden')

    def _build_dialogue(self)->None:
        # who says each line: a chapter on the left, all of them or the ones of a speaker, the selected line on the right
        with gr.Group(visible=False, elem_id='gr_group_dialogue', elem_classes='gr-group-main') as self.gr_group_dialogue:
            self.gr_dialogue_markdown = gr.Markdown(elem_id='gr_dialogue_markdown', elem_classes=['gr-markdown'], value='')
            self.gr_dialogue_page = gr.Textbox(elem_id='gr_dialogue_page', visible=False)
            with gr.Row(elem_id='gr_row_dialogue_page'):
                with gr.Column(elem_id='gr_column_dialogue_list', elem_classes=['gr-col'], scale=1, min_width=300):
                    with gr.Row(elem_id='gr_row_dialogue_filter'):
                        self.gr_dialogue_part = gr.Dropdown(label=legends['gr_dialogue_part'], elem_id='gr_dialogue_part', choices=[], type='value', interactive=True, min_width=120)
                        self.gr_dialogue_who = gr.Dropdown(label=legends['gr_dialogue_who'], elem_id='gr_dialogue_who', choices=[], type='value', interactive=True, min_width=120)
                    self.gr_dialogue_list = gr.Radio(label=legends['gr_dialogue_list'], elem_id='gr_dialogue_list', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_dialogue_tools'):
                        self.gr_dialogue_download_btn = gr.Button('↧', elem_id='gr_dialogue_download_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
                        self.gr_dialogue_again_btn = gr.Button('⇄', elem_id='gr_dialogue_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                with gr.Column(elem_id='gr_column_dialogue_sheet', elem_classes=['gr-col'], scale=1, min_width=300):
                    self.gr_dialogue_speaker = gr.Dropdown(label=legends['gr_dialogue_speaker'], info=legends['gr_dialogue_speaker_info'], elem_id='gr_dialogue_speaker', choices=[], allow_custom_value=True, type='value', interactive=True)
                    self.gr_dialogue_all = gr.Checkbox(label=legends['gr_dialogue_all'].format(name=''), info=legends['gr_dialogue_all_info'], elem_id='gr_dialogue_all', visible=False, interactive=True)
                    self.gr_dialogue_text = gr.Textbox(label=legends['gr_dialogue_text'], elem_id='gr_dialogue_text', lines=8, max_lines=14, interactive=False)
                    self.gr_dialogue_locked = gr.Checkbox(label=legends['gr_story_locked'], info=legends['gr_dialogue_locked_info'], elem_id='gr_dialogue_locked', interactive=True)
            with gr.Row(elem_id='gr_row_dialogue_buttons'):
                # back to the chapters: every change is saved already
                self.gr_dialogue_cancel_btn = gr.Button('🡄', elem_id='gr_dialogue_cancel_btn', elem_classes=['gr-blocks-buttons'], variant='primary', scale=0, size='md')
        self.dialogue_sheet = [self.gr_dialogue_speaker, self.gr_dialogue_all, self.gr_dialogue_locked]

    def _build_chapters(self)->None:
        # one chapter at a time: its style, its characters then its scenes, their list on the left and the sheet of the selected one on the right
        with gr.Group(visible=False, elem_id='gr_group_story', elem_classes='gr-group-main') as self.gr_group_story:
            self.gr_story_markdown = gr.Markdown(elem_id='gr_story_markdown', elem_classes=['gr-markdown'], value='')
            # the chapter, the character and the scene it shows, sent with their sheets by every event: what they say never goes to other ones
            self.gr_story_page = gr.Textbox(elem_id='gr_story_page', visible=False)
            with gr.Row(elem_id='gr_row_story_chapter', equal_height=True):
                self.gr_story_chapter = gr.Dropdown(label=legends['gr_story_chapter'], elem_id='gr_story_chapter', choices=[], type='value', interactive=True, scale=2, min_width=200)
                self.gr_story_dialogue_btn = gr.Button('💬', elem_id='gr_story_dialogue_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
            # what this chapter has of its own of the options of the main page
            with gr.Row(elem_id='gr_row_story_options'):
                self.gr_story_style = gr.Dropdown(show_label=False, elem_id='gr_story_style', choices=[], allow_custom_value=True, type='value', visible=False, interactive=True, scale=1, min_width=200)
                self.gr_story_motion = gr.Dropdown(show_label=False, elem_id='gr_story_motion', choices=[], type='value', visible=False, interactive=True, scale=1, min_width=200)
                self.gr_story_sound = gr.Dropdown(show_label=False, elem_id='gr_story_sound', choices=[], type='value', visible=False, interactive=True, scale=1, min_width=200)
                self.gr_story_sounds = [gr.Dropdown(show_label=False, elem_id=f'gr_story_{option}', choices=[], allow_custom_value=True, type='value', visible=False, interactive=True, scale=1, min_width=200) for option in chapter_sound_options]
            with gr.Row(elem_id='gr_row_story_page'):
                with gr.Column(elem_id='gr_column_story_list', elem_classes=['gr-col'], scale=1, min_width=260):
                    self.gr_story_list = gr.Radio(label=legends['gr_story_list'], elem_id='gr_story_list', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_story_tools'):
                        self.gr_story_add_btn = gr.Button('✚', elem_id='gr_story_add_btn', elem_classes=['small-btn-green'], variant='secondary', scale=0, min_width=60)
                        self.gr_story_del_btn = gr.Button('🗑', elem_id='gr_story_del_btn', elem_classes=['small-btn-red'], variant='secondary', interactive=False, scale=0, min_width=60)
                        self.gr_story_upload_btn = gr.UploadButton('🡅', elem_id='gr_story_upload_btn', elem_classes=['small-btn-blue'], variant='secondary', file_types=['.json', '.zip'], scale=0, min_width=60)
                        self.gr_story_download_btn = gr.Button('↧', elem_id='gr_story_download_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
                        self.gr_story_again_btn = gr.Button('⇄', elem_id='gr_story_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                with gr.Column(elem_id='gr_column_story_sheet', elem_classes=['gr-col'], scale=2, min_width=300, visible=False) as self.gr_column_story_sheet:
                    with gr.Row(elem_id='gr_row_story_names'):
                        self.gr_story_name = gr.Textbox(label=legends['gr_story_name'], elem_id='gr_story_name', max_lines=1, interactive=True)
                        self.gr_story_aliases = gr.Textbox(label=legends['gr_story_aliases'], elem_id='gr_story_aliases', max_lines=1, interactive=True)
                    with gr.Row(elem_id='gr_row_story_type'):
                        self.gr_story_role = gr.Dropdown(label=legends['gr_story_role'], elem_id='gr_story_role', choices=[(legends[f'story_{v}'], v) for v in story_roles], type='value', interactive=True, min_width=130)
                        self.gr_story_gender = gr.Dropdown(label=legends['gr_story_gender'], elem_id='gr_story_gender', choices=[(legends[f'story_{v}'], v) for v in story_genders], type='value', interactive=True, min_width=130)
                        self.gr_story_age = gr.Dropdown(label=legends['gr_story_age'], elem_id='gr_story_age', choices=[(legends[f'story_{v}'], v) for v in story_ages], type='value', interactive=True, min_width=130)
                    with gr.Row(elem_id='gr_row_story_look', equal_height=True):
                        self.gr_story_appearance = gr.Textbox(label=legends['gr_story_appearance'], info=legends['gr_story_appearance_info'], elem_id='gr_story_appearance', lines=5, interactive=True, scale=2, min_width=200)
                        self.gr_story_picture = gr.Image(label=legends['gr_story_picture'], elem_id='gr_story_picture', type='filepath', sources=['upload'], buttons=[], interactive=True, height=200, scale=1, min_width=160)
                    self.gr_story_personality = gr.Textbox(label=legends['gr_story_personality'], elem_id='gr_story_personality', lines=2, interactive=True)
                    self.gr_story_voice = gr.Textbox(label=legends['gr_story_voice'], elem_id='gr_story_voice', lines=2, interactive=True)
                    with gr.Row(elem_id='gr_row_story_flags'):
                        self.gr_story_narrator = gr.Checkbox(label=legends['gr_story_narrator'], info=legends['gr_story_narrator_info'], elem_id='gr_story_narrator', interactive=True, min_width=130)
                        self.gr_story_keep = gr.Checkbox(label=legends['gr_story_keep'], info=legends['gr_story_keep_info'], elem_id='gr_story_keep', interactive=True, min_width=130)
            with gr.Row(elem_id='gr_row_outline_length', equal_height=True):
                # of the whole movie
                self.gr_outline_length = gr.Number(label=legends['gr_outline_length'], elem_id='gr_outline_length', precision=0, minimum=0, maximum=story_length_max, interactive=True, scale=1, min_width=200)
                self.gr_outline_fit_btn = gr.Button('✂', elem_id='gr_outline_fit_btn', elem_classes=['small-btn-green'], variant='secondary', scale=0, min_width=60)
                self.gr_outline_total = gr.Textbox(label=legends['gr_outline_total'], elem_id='gr_outline_total', lines=2, interactive=False, scale=2, min_width=240)
            with gr.Row(elem_id='gr_row_outline_page'):
                with gr.Column(elem_id='gr_column_outline_list', elem_classes=['gr-col'], scale=1, min_width=300):
                    self.gr_outline_list = gr.Radio(label=legends['gr_scene_list'], elem_id='gr_outline_list', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_outline_tools'):
                        self.gr_outline_again_btn = gr.Button('⇄', elem_id='gr_outline_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                with gr.Column(elem_id='gr_column_outline_sheet', elem_classes=['gr-col'], scale=1, min_width=300, visible=False) as self.gr_column_outline_sheet:
                    self.gr_outline_summary = gr.Textbox(label=legends['gr_outline_summary'], elem_id='gr_outline_summary', lines=3, interactive=True)
                    # where it happens, a sheet all the scenes there share
                    with gr.Row(elem_id='gr_row_outline_place', equal_height=True, visible=False) as self.gr_row_outline_place:
                        self.gr_outline_look = gr.Textbox(label=legends['gr_scene_look'], elem_id='gr_outline_look', lines=5, interactive=True, scale=2, min_width=200)
                        self.gr_outline_picture = gr.Image(label=legends['gr_scene_picture'], elem_id='gr_outline_picture', type='filepath', sources=['upload'], buttons=[], interactive=True, height=200, scale=1, min_width=160)
                    self.gr_outline_weight = gr.Dropdown(label=legends['gr_outline_weight'], info=legends['gr_outline_weight_info'], elem_id='gr_outline_weight', choices=[(legends[f'outline_{v}'], v) for v in story_weights], type='value', interactive=True)
                    self.gr_outline_choice = gr.Radio(label=legends['gr_outline_choice'], elem_id='gr_outline_choice', choices=[(legends[f'outline_{v}'], v) for v in story_outlines], type='value', interactive=True)
                    self.gr_outline_shots = gr.CheckboxGroup(label=legends['gr_outline_shots'], info=legends['gr_outline_shots_info'], elem_id='gr_outline_shots', choices=[], type='value', visible=False, interactive=True)
                    self.gr_outline_locked = gr.Checkbox(label=legends['gr_story_locked'], info=legends['gr_outline_locked_info'], elem_id='gr_outline_locked', interactive=True)
            with gr.Row(elem_id='gr_row_story_buttons'):
                self.gr_story_cancel_btn = gr.Button('🡄', elem_id='gr_story_cancel_btn', elem_classes=['gr-blocks-buttons'], variant='stop', scale=0, size='md')
                self.gr_story_confirm_btn = gr.Button('🡆', elem_id='gr_story_confirm_btn', elem_classes=['gr-blocks-buttons'], variant='primary', scale=0, size='md')
            # the question before a character is deleted, its ✖ and ✔ click these two
            self.gr_story_modal = gr.HTML(elem_id='gr_story_modal', visible=False)
            self.gr_story_del_cancel_btn = gr.Button(elem_id='gr_story_del_cancel_btn', elem_classes=['hide-elem'], value='🡄', variant='secondary', visible=True, scale=0, size='sm', min_width=0)
            self.gr_story_del_confirm_btn = gr.Button(elem_id='gr_story_del_confirm_btn', elem_classes=['hide-elem'], value='🡆', variant='primary', visible=True, scale=0, size='sm', min_width=0)
        self.story_sheet = [self.gr_story_name, self.gr_story_aliases, self.gr_story_role, self.gr_story_gender, self.gr_story_age, self.gr_story_appearance, self.gr_story_personality, self.gr_story_voice, self.gr_story_narrator, self.gr_story_keep]
        self.outline_sheet = [self.gr_outline_summary, self.gr_outline_weight, self.gr_outline_choice, self.gr_outline_locked, self.gr_outline_shots]
        # what every event of the page sends. Not the shots, only their own event has them: a list of gradio sends its event twice for one pick,
        # and the server refuses the shots of the scene before once the page has the next one
        self.chapter_sheet = [self.gr_story_style, self.gr_story_motion, self.gr_story_sound, *self.gr_story_sounds, self.gr_outline_length, self.gr_outline_look, *self.story_sheet, *self.outline_sheet[:-1]]

    def _build_scenes(self)->None:
        # the scenes found by the LLM: their list and the sheet of the selected one, below them its shots the same way
        with gr.Group(visible=False, elem_id='gr_group_scenes', elem_classes='gr-group-main') as self.gr_group_scenes:
            self.gr_scenes_markdown = gr.Markdown(elem_id='gr_scenes_markdown', elem_classes=['gr-markdown'], value='')
            self.gr_scene_id = gr.Textbox(elem_id='gr_scene_id', visible=False)
            self.gr_shot_id = gr.Textbox(elem_id='gr_shot_id', visible=False)
            # the place whose look the sheet shows: with another place picked, the look is not the one of that place
            self.gr_scene_look_of = gr.Textbox(elem_id='gr_scene_look_of', visible=False)
            with gr.Row(elem_id='gr_row_scenes_page'):
                with gr.Column(elem_id='gr_column_scene_list', elem_classes=['gr-col'], scale=1, min_width=260):
                    self.gr_scene_list = gr.Radio(label=legends['gr_scene_list'], elem_id='gr_scene_list', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_scenes_tools'):
                        self.gr_scenes_download_btn = gr.Button('↧', elem_id='gr_scenes_download_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
                        self.gr_scenes_script_btn = gr.Button('📜', elem_id='gr_scenes_script_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
                        self.gr_scenes_again_btn = gr.Button('⇄', elem_id='gr_scenes_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                with gr.Column(elem_id='gr_column_scene_sheet', elem_classes=['gr-col'], scale=2, min_width=300):
                    self.gr_scene_title = gr.Textbox(label=legends['gr_scene_title'], elem_id='gr_scene_title', max_lines=1, interactive=True)
                    # a sheet of its own: all the scenes that happen there have the same one
                    with gr.Column(elem_id='gr_column_scene_place', elem_classes=['gr-col'], min_width=200):
                        self.gr_scene_place = gr.Dropdown(label=legends['gr_scene_place'], info=legends['gr_scene_place_info'], elem_id='gr_scene_place', choices=[], allow_custom_value=True, type='value', interactive=True)
                        with gr.Row(elem_id='gr_row_scene_look', equal_height=True):
                            self.gr_scene_look = gr.Textbox(label=legends['gr_scene_look'], elem_id='gr_scene_look', lines=5, interactive=True, scale=2, min_width=200)
                            self.gr_scene_picture = gr.Image(label=legends['gr_scene_picture'], elem_id='gr_scene_picture', type='filepath', sources=['upload'], buttons=[], interactive=True, height=200, scale=1, min_width=160)
                    with gr.Row(elem_id='gr_row_scene_time'):
                        self.gr_scene_time = gr.Textbox(label=legends['gr_scene_time'], elem_id='gr_scene_time', max_lines=1, interactive=True)
                        self.gr_scene_mood = gr.Textbox(label=legends['gr_scene_mood'], elem_id='gr_scene_mood', max_lines=1, interactive=True)
                    self.gr_scene_characters = gr.Dropdown(label=legends['gr_scene_characters'], elem_id='gr_scene_characters', choices=[], multiselect=True, type='value', interactive=True)
                    self.gr_scene_staging = gr.Textbox(label=legends['gr_scene_staging'], info=legends['gr_scene_staging_info'], elem_id='gr_scene_staging', lines=3, interactive=True)
                    with gr.Row(elem_id='gr_row_scene_tools'):
                        self.gr_scene_locked = gr.Checkbox(label=legends['gr_story_locked'], info=legends['gr_scene_locked_info'], elem_id='gr_scene_locked', interactive=True, min_width=130)
                        self.gr_scene_cut_btn = gr.Button('✂', elem_id='gr_scene_cut_btn', elem_classes=['small-btn-green'], variant='secondary', scale=0, min_width=60)
                        self.gr_scene_join_btn = gr.Button('⤒', elem_id='gr_scene_join_btn', elem_classes=['small-btn-orange'], variant='secondary', scale=0, min_width=60)
                        self.gr_scene_prompt_btn = gr.Button('🎬', elem_id='gr_scene_prompt_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
                        self.gr_scene_again_btn = gr.Button('⇄', elem_id='gr_scene_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
            with gr.Row(elem_id='gr_row_shots_page'):
                # the script of the scene, each shot of it opens its sheet
                with gr.Column(elem_id='gr_column_shot_list', elem_classes=['gr-col'], scale=1, min_width=260):
                    self.gr_shot_list = gr.Radio(label=legends['gr_shot_list'], elem_id='gr_shot_list', choices=[], type='value', interactive=True)
                with gr.Column(elem_id='gr_column_shot_sheet', elem_classes=['gr-col'], scale=1, min_width=300):
                    # the text of the shot, the selected line is the one ✂ cuts at
                    self.gr_shot_sentences = gr.Radio(label=legends['gr_shot_sentences'], elem_id='gr_shot_sentences', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_shot_tools'):
                        self.gr_shot_cut_btn = gr.Button('✂', elem_id='gr_shot_cut_btn', elem_classes=['small-btn-green'], variant='secondary', scale=0, min_width=60)
                        self.gr_shot_join_btn = gr.Button('⤒', elem_id='gr_shot_join_btn', elem_classes=['small-btn-orange'], variant='secondary', scale=0, min_width=60)
                        self.gr_shot_keep = gr.Checkbox(label=legends['gr_shot_keep'], elem_id='gr_shot_keep', interactive=True, min_width=130)
                    with gr.Row(elem_id='gr_row_shot_type'):
                        self.gr_shot_kind = gr.Dropdown(label=legends['gr_shot_kind'], elem_id='gr_shot_kind', choices=[(legends[f'story_{v}'], v) for v in story_kinds], type='value', interactive=True, min_width=130)
                        self.gr_shot_seconds = gr.Number(label=legends['gr_shot_seconds'], elem_id='gr_shot_seconds', step=0.5, visible=False, interactive=True, min_width=130)
                        self.gr_shot_speaker = gr.Dropdown(label=legends['gr_shot_speaker'], elem_id='gr_shot_speaker', choices=[], type='value', interactive=True, min_width=130)
                        self.gr_shot_framing = gr.Dropdown(label=legends['gr_shot_framing'], elem_id='gr_shot_framing', choices=[(legends[f'story_{v}'], v) for v in story_framings], type='value', interactive=True, min_width=130)
                    self.gr_shot_spoken = gr.Textbox(label=legends['gr_shot_spoken'], elem_id='gr_shot_spoken', max_lines=1, interactive=True)
                    self.gr_shot_characters = gr.Dropdown(label=legends['gr_shot_characters'], elem_id='gr_shot_characters', choices=[], multiselect=True, type='value', interactive=True)
                    self.gr_shot_action = gr.Textbox(label=legends['gr_shot_action'], elem_id='gr_shot_action', lines=2, interactive=True)
            with gr.Row(elem_id='gr_row_scenes_buttons'):
                self.gr_scenes_cancel_btn = gr.Button('🡄', elem_id='gr_scenes_cancel_btn', elem_classes=['gr-blocks-buttons'], variant='stop', scale=0, size='md')
                self.gr_scenes_confirm_btn = gr.Button('🡆', elem_id='gr_scenes_confirm_btn', elem_classes=['gr-blocks-buttons'], variant='primary', scale=0, size='md')
        self.scene_sheet = [self.gr_scene_title, self.gr_scene_place, self.gr_scene_look, self.gr_scene_look_of, self.gr_scene_time, self.gr_scene_mood, self.gr_scene_characters, self.gr_scene_staging, self.gr_scene_locked]
        self.shot_sheet = [self.gr_shot_keep, self.gr_shot_kind, self.gr_shot_seconds, self.gr_shot_speaker, self.gr_shot_framing, self.gr_shot_spoken, self.gr_shot_characters, self.gr_shot_action]

    def _build_voices(self)->None:
        # who reads what: the off voice and the characters who speak, the voice of the selected one on the right
        with gr.Group(visible=False, elem_id='gr_group_voices', elem_classes='gr-group-main') as self.gr_group_voices:
            self.gr_voices_markdown = gr.Markdown(elem_id='gr_voices_markdown', elem_classes=['gr-markdown'], value='')
            self.gr_voices_name = gr.Textbox(elem_id='gr_voices_name', visible=False)
            with gr.Row(elem_id='gr_row_voices_page'):
                with gr.Column(elem_id='gr_column_voices_list', elem_classes=['gr-col'], scale=1, min_width=260):
                    self.gr_voices_list = gr.Radio(label=legends['gr_voices_list'], elem_id='gr_voices_list', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_voices_tools'):
                        self.gr_voices_download_btn = gr.Button('↧', elem_id='gr_voices_download_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
                        self.gr_voices_again_btn = gr.Button('⇄', elem_id='gr_voices_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                with gr.Column(elem_id='gr_column_voices_sheet', elem_classes=['gr-col'], scale=2, min_width=300):
                    self.gr_voices_about = gr.Textbox(label=legends['gr_voices_about'], elem_id='gr_voices_about', lines=2, interactive=False)
                    with gr.Row(elem_id='gr_row_voices_file'):
                        self.gr_voices_file = gr.Dropdown(label=legends['gr_voices_file'], info=legends['gr_voices_file_info'], elem_id='gr_voices_file', choices=[], type='value', interactive=True)
                        self.gr_voice_again_btn = gr.Button('⇄', elem_id='gr_voice_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                    self.gr_voices_player = gr.Audio(label=legends['gr_voices_player'], elem_id='gr_voices_player', type='filepath', interactive=False, buttons=[], waveform_options=gr.WaveformOptions(show_recording_waveform=False))
                    self.gr_voices_lines = gr.Textbox(label=legends['gr_voices_lines'], elem_id='gr_voices_lines', lines=4, max_lines=8, interactive=False)
                    self.gr_voices_locked = gr.Checkbox(label=legends['gr_story_locked'], info=legends['gr_voices_locked_info'], elem_id='gr_voices_locked', interactive=True)
            with gr.Row(elem_id='gr_row_voices_narrate'):
                self.gr_voices_narrate = gr.Checkbox(label=legends['gr_voices_narrate'], info=legends['gr_voices_narrate_info'], elem_id='gr_voices_narrate', interactive=True, min_width=260)
                self.gr_voices_asides = gr.Checkbox(label=legends['gr_voices_asides'], info=legends['gr_voices_asides_info'], elem_id='gr_voices_asides', interactive=True, min_width=260)
            with gr.Row(elem_id='gr_row_voices_buttons'):
                self.gr_voices_cancel_btn = gr.Button('🡄', elem_id='gr_voices_cancel_btn', elem_classes=['gr-blocks-buttons'], variant='stop', scale=0, size='md')
                self.gr_voices_confirm_btn = gr.Button('🡆', elem_id='gr_voices_confirm_btn', elem_classes=['gr-blocks-buttons'], variant='primary', scale=0, size='md')
        self.voices_sheet = [self.gr_voices_file, self.gr_voices_locked, self.gr_voices_narrate, self.gr_voices_asides]

    def _build_images(self)->None:
        # the pictures, two steps on one page: the ones of the characters and the places, then the shots scene by scene
        with gr.Group(visible=False, elem_id='gr_group_images', elem_classes='gr-group-main') as self.gr_group_images:
            self.gr_images_markdown = gr.Markdown(elem_id='gr_images_markdown', elem_classes=['gr-markdown'], value='')
            # the group and the picture (Pictures.id_of()) the sheet shows
            self.gr_images_group_id = gr.Textbox(elem_id='gr_images_group_id', visible=False)
            self.gr_images_id = gr.Textbox(elem_id='gr_images_id', visible=False)
            with gr.Row(elem_id='gr_row_images_page'):
                with gr.Column(elem_id='gr_column_images_list', elem_classes=['gr-col'], scale=1, min_width=260):
                    self.gr_images_group = gr.Radio(label=legends['gr_images_group'], elem_id='gr_images_group', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_images_tools'):
                        self.gr_images_download_btn = gr.Button('↧', elem_id='gr_images_download_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
                        self.gr_images_again_btn = gr.Button('⇄', elem_id='gr_images_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                with gr.Column(elem_id='gr_column_images_sheet', elem_classes=['gr-col'], scale=2, min_width=300):
                    self.gr_images_gallery = gr.Gallery(label=legends['gr_images_gallery'], show_label=False, elem_id='gr_images_gallery', columns=4, height='auto', allow_preview=False, object_fit='cover', buttons=[], interactive=False)
                    self.gr_images_picture = gr.Image(label=legends['gr_images_picture'], elem_id='gr_images_picture', type='filepath', sources=['upload'], buttons=['download', 'fullscreen'], interactive=True)
                    self.gr_images_about = gr.Textbox(label=legends['gr_images_about'], elem_id='gr_images_about', lines=2, max_lines=6, interactive=False)
                    with gr.Row(elem_id='gr_row_images_text'):
                        self.gr_images_text = gr.Textbox(label=legends['gr_images_text'], info=legends['gr_images_text_info'], elem_id='gr_images_text', lines=3, interactive=True)
                        self.gr_image_again_btn = gr.Button('⇄', elem_id='gr_image_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                    self.gr_images_light = gr.Textbox(label=legends['gr_images_light'], elem_id='gr_images_light', max_lines=1, interactive=True)
                    self.gr_images_motion = gr.Dropdown(label=legends['gr_images_motion'], elem_id='gr_images_motion', choices=motion_mode_options(), type='value', value=motion_modes[0], interactive=True)
                    self.gr_images_motion_text = gr.Textbox(label=legends['gr_images_motion_text'], info=legends['gr_images_motion_text_info'], elem_id='gr_images_motion_text', lines=2, interactive=True)
                    self.gr_images_locked = gr.Checkbox(label=legends['gr_story_locked'], info=legends['gr_images_locked_info'], elem_id='gr_images_locked', interactive=True)
            with gr.Row(elem_id='gr_row_images_buttons'):
                self.gr_images_cancel_btn = gr.Button('🡄', elem_id='gr_images_cancel_btn', elem_classes=['gr-blocks-buttons'], variant='stop', scale=0, size='md')
                self.gr_images_confirm_btn = gr.Button('🡆', elem_id='gr_images_confirm_btn', elem_classes=['gr-blocks-buttons'], variant='primary', scale=0, size='md')
        self.images_sheet = [self.gr_images_text, self.gr_images_light, self.gr_images_motion, self.gr_images_motion_text, self.gr_images_locked]

    def _build_sounds(self)->None:
        # the music and the ambience, scene by scene
        with gr.Group(visible=False, elem_id='gr_group_sounds', elem_classes='gr-group-main') as self.gr_group_sounds:
            self.gr_sounds_markdown = gr.Markdown(elem_id='gr_sounds_markdown', elem_classes=['gr-markdown'], value='')
            self.gr_sounds_id = gr.Textbox(elem_id='gr_sounds_id', visible=False)
            self.gr_sounds_style = gr.Dropdown(label=legends['gr_sounds_style'], info=legends['gr_sounds_style_info'], elem_id='gr_sounds_style', choices=music_style_options(), allow_custom_value=True, type='value', interactive=True)
            with gr.Row(elem_id='gr_row_sounds_volumes'):
                self.gr_sounds_volumes = [gr.Slider(label=legends[f'gr_sounds_{kind}_volume'], elem_id=f'gr_sounds_{kind}_volume', minimum=0, maximum=sound_volume_max, step=5, value=default_sound_volume, interactive=True, min_width=200) for kind in sound_fields]
            with gr.Row(elem_id='gr_row_sounds_page'):
                with gr.Column(elem_id='gr_column_sounds_list', elem_classes=['gr-col'], scale=1, min_width=260):
                    self.gr_sounds_list = gr.Radio(label=legends['gr_scene_list'], elem_id='gr_sounds_list', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_sounds_tools'):
                        self.gr_sounds_download_btn = gr.Button('↧', elem_id='gr_sounds_download_btn', elem_classes=['small-btn-blue'], variant='secondary', scale=0, min_width=60)
                        self.gr_sounds_again_btn = gr.Button('⇄', elem_id='gr_sounds_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
                with gr.Column(elem_id='gr_column_sounds_sheet', elem_classes=['gr-col'], scale=2, min_width=300):
                    self.gr_sounds_about = gr.Textbox(label=legends['gr_images_about'], elem_id='gr_sounds_about', lines=2, max_lines=6, interactive=False)
                    # what the chapter of this scene has of its own, as on the page of the chapters
                    with gr.Row(elem_id='gr_row_sounds_options'):
                        self.gr_sounds_options = [gr.Dropdown(label=legends['gr_sounds_chapter'].format(chapter=1), elem_id=f'gr_sounds_own_{option}', choices=[], allow_custom_value=True, type='value', visible=False, interactive=True, scale=1, min_width=200) for option in chapter_sound_options]
                    # kind -> its part of the sheet
                    self.gr_sounds = {kind: self._build_sound(kind) for kind in sound_fields}
            with gr.Row(elem_id='gr_row_sounds_buttons'):
                self.gr_sounds_cancel_btn = gr.Button('🡄', elem_id='gr_sounds_cancel_btn', elem_classes=['gr-blocks-buttons'], variant='stop', scale=0, size='md')
                self.gr_sounds_confirm_btn = gr.Button('🡆', elem_id='gr_sounds_confirm_btn', elem_classes=['gr-blocks-buttons'], variant='primary', scale=0, size='md')
        self.sounds_players = [self.gr_sounds[kind][field] for kind in sound_fields for field in ('group', 'player')]
        self.sounds_sheet = [self.gr_sounds_style, *self.gr_sounds_volumes, *(self.gr_sounds[kind][field] for kind in sound_fields for field in ('on', 'text', 'locked')), *self.gr_sounds_options]

    def _build_sound(self, kind:str)->dict:
        with gr.Column(elem_id=f'gr_column_sounds_{kind}', elem_classes=['gr-col']) as group:
            is_on = gr.Checkbox(label=legends[f'gr_sounds_{kind}'], info=legends['gr_sounds_on_info'], elem_id=f'gr_sounds_{kind}_on', value=True, interactive=True)
            with gr.Row(elem_id=f'gr_row_sounds_{kind}', elem_classes=['gr-sounds-text']):
                text = gr.Textbox(label=legends['gr_sounds_text'], info=legends[f'gr_sounds_{kind}_text_info'], elem_id=f'gr_sounds_{kind}_text', lines=2, interactive=True)
                again_btn = gr.Button('⇄', elem_id=f'gr_sounds_{kind}_again_btn', elem_classes=['small-btn-purple'], variant='secondary', scale=0, min_width=60)
            player = gr.Audio(label=legends['gr_sounds_player'], elem_id=f'gr_sounds_{kind}_player', type='filepath', sources=['upload'], interactive=True, editable=False, buttons=[], waveform_options=gr.WaveformOptions(show_recording_waveform=False))
            locked = gr.Checkbox(label=legends['gr_story_locked'], info=legends['gr_sounds_locked_info'], elem_id=f'gr_sounds_{kind}_locked', interactive=True)
        return {"group": group, "on": is_on, "text": text, "again_btn": again_btn, "player": player, "locked": locked}

    ######## their state, for the functions of gradio.py that update the whole interface

    def update_options(self, session_id:str)->dict:
        # the options as they are in the session, in the language of the user
        return {
            self.gr_story_enabled: _update_gr_story_enabled(session_id),
            self.gr_ebook_type: _update_gr_ebook_type(session_id),
            self.gr_llm_model: _update_gr_llm_model(session_id),
            self.gr_image_model: _update_gr_image_model(session_id),
            self.gr_image_style: _update_gr_image_style(session_id),
            self.gr_movie_size: _update_gr_movie_size(session_id),
            self.gr_movie_motion: _update_gr_movie_motion(session_id),
            self.gr_movie_sound: _update_gr_movie_sound(session_id)
        }

    def update_output_format(self, session_id:str)->dict:
        # the list of the output formats is one of gradio.py: with the storyboard, only the ones that carry video
        return _update_gr_output_format_list(session_id)

    @property
    def labeled(self)->list:
        # the components of update_labels()
        return [
            self.gr_dialogue_part, self.gr_dialogue_who, self.gr_dialogue_list, self.gr_dialogue_text, self.gr_dialogue_speaker, self.gr_dialogue_all, self.gr_dialogue_locked,
            self.gr_story_chapter, self.gr_story_list, *self.story_sheet, self.gr_story_picture, self.gr_outline_length, self.gr_outline_total, self.gr_outline_list, self.gr_outline_picture, *self.outline_sheet, self.gr_scene_list, *self.scene_sheet, self.gr_scene_picture, self.gr_shot_list, self.gr_shot_sentences, *self.shot_sheet,
            self.gr_voices_list, self.gr_voices_about, *self.voices_sheet, self.gr_voices_player, self.gr_voices_lines,
            self.gr_images_group, self.gr_images_gallery, self.gr_images_picture, self.gr_images_about, *self.images_sheet,
            self.gr_sounds_list, self.gr_sounds_about, *(self.gr_sounds[kind]['player'] for kind in sound_fields), *self.sounds_sheet[:-len(self.gr_sounds_options)]
        ]

    def update_labels(self)->list:
        # in the language of the user
        return [
        gr.update(label=legends['gr_dialogue_part']),
        gr.update(label=legends['gr_dialogue_who']),
        gr.update(label=legends['gr_dialogue_list']),
        gr.update(label=legends['gr_dialogue_text']),
        gr.update(label=legends['gr_dialogue_speaker'], info=legends['gr_dialogue_speaker_info']),
        gr.update(info=legends['gr_dialogue_all_info']),
        gr.update(label=legends['gr_story_locked'], info=legends['gr_dialogue_locked_info']),
        gr.update(label=legends['gr_story_chapter']),
        gr.update(label=legends['gr_story_list']),
        gr.update(label=legends['gr_story_name']),
        gr.update(label=legends['gr_story_aliases']),
        gr.update(label=legends['gr_story_role'], choices=[(legends[f'story_{v}'], v) for v in story_roles]),
        gr.update(label=legends['gr_story_gender'], choices=[(legends[f'story_{v}'], v) for v in story_genders]),
        gr.update(label=legends['gr_story_age'], choices=[(legends[f'story_{v}'], v) for v in story_ages]),
        gr.update(label=legends['gr_story_appearance'], info=legends['gr_story_appearance_info']),
        gr.update(label=legends['gr_story_personality']),
        gr.update(label=legends['gr_story_voice']),
        gr.update(label=legends['gr_story_narrator'], info=legends['gr_story_narrator_info']),
        gr.update(label=legends['gr_story_keep'], info=legends['gr_story_keep_info']),
        gr.update(label=legends['gr_story_picture']),
        gr.update(label=legends['gr_outline_length']),
        gr.update(label=legends['gr_outline_total']),
        gr.update(label=legends['gr_scene_list']),
        gr.update(label=legends['gr_scene_picture']),
        gr.update(label=legends['gr_outline_summary']),
        gr.update(label=legends['gr_outline_weight'], info=legends['gr_outline_weight_info'], choices=[(legends[f'outline_{v}'], v) for v in story_weights]),
        gr.update(label=legends['gr_outline_choice'], choices=[(legends[f'outline_{v}'], v) for v in story_outlines]),
        gr.update(label=legends['gr_story_locked'], info=legends['gr_outline_locked_info']),
        gr.update(label=legends['gr_outline_shots'], info=legends['gr_outline_shots_info']),
        gr.update(label=legends['gr_scene_list']),
        gr.update(label=legends['gr_scene_title']),
        gr.update(label=legends['gr_scene_place'], info=legends['gr_scene_place_info']),
        gr.update(label=legends['gr_scene_look']),
        gr.update(),
        gr.update(label=legends['gr_scene_time']),
        gr.update(label=legends['gr_scene_mood']),
        gr.update(label=legends['gr_scene_characters']),
        gr.update(label=legends['gr_scene_staging'], info=legends['gr_scene_staging_info']),
        gr.update(label=legends['gr_story_locked'], info=legends['gr_scene_locked_info']),
        gr.update(label=legends['gr_scene_picture']),
        gr.update(label=legends['gr_shot_list']),
        gr.update(label=legends['gr_shot_sentences']),
        gr.update(label=legends['gr_shot_keep']),
        gr.update(label=legends['gr_shot_kind'], choices=[(legends[f'story_{v}'], v) for v in story_kinds]),
        gr.update(label=legends['gr_shot_seconds']),
        gr.update(label=legends['gr_shot_speaker']),
        gr.update(label=legends['gr_shot_framing'], choices=[(legends[f'story_{v}'], v) for v in story_framings]),
        gr.update(label=legends['gr_shot_spoken']),
        gr.update(label=legends['gr_shot_characters']),
        gr.update(label=legends['gr_shot_action']),
        gr.update(label=legends['gr_voices_list']),
        gr.update(label=legends['gr_voices_about']),
        gr.update(label=legends['gr_voices_file'], info=legends['gr_voices_file_info']),
        gr.update(label=legends['gr_story_locked'], info=legends['gr_voices_locked_info']),
        gr.update(label=legends['gr_voices_narrate'], info=legends['gr_voices_narrate_info']),
        gr.update(label=legends['gr_voices_asides'], info=legends['gr_voices_asides_info']),
        gr.update(label=legends['gr_voices_player']),
        gr.update(label=legends['gr_voices_lines']),
        gr.update(label=legends['gr_images_group']),
        gr.update(label=legends['gr_images_gallery']),
        gr.update(label=legends['gr_images_picture']),
        gr.update(label=legends['gr_images_about']),
        gr.update(label=legends['gr_images_text'], info=legends['gr_images_text_info']),
        gr.update(label=legends['gr_images_light']),
        gr.update(label=legends['gr_images_motion'], choices=motion_mode_options()),
        gr.update(label=legends['gr_images_motion_text'], info=legends['gr_images_motion_text_info']),
        gr.update(label=legends['gr_story_locked'], info=legends['gr_images_locked_info']),
        gr.update(label=legends['gr_scene_list']),
        gr.update(label=legends['gr_images_about']),
        *[gr.update(label=legends['gr_sounds_player']) for _ in sound_fields],
        gr.update(label=legends['gr_sounds_style'], info=legends['gr_sounds_style_info'], choices=music_style_options()),
        *[gr.update(label=legends[f'gr_sounds_{kind}_volume']) for kind in sound_fields],
        *[update for kind in sound_fields for update in (
            gr.update(label=legends[f'gr_sounds_{kind}'], info=legends['gr_sounds_on_info']),
            gr.update(label=legends['gr_sounds_text'], info=legends[f'gr_sounds_{kind}_text_info']),
            gr.update(label=legends['gr_story_locked'], info=legends['gr_sounds_locked_info'])
        )]
        ]

    def update_movie_player(self, session_id:str)->dict:
        return _update_gr_movie_player(session_id)

    def close_movie_player(self)->dict:
        return _close_gr_movie_player()

    def update_movie_edit(self, session_id:str)->tuple:
        # self.gr_movie_edit
        return _update_gr_row_movie_edit(session_id)

    ######## its events

    def _click_gr_movie_edit_save_btn(self, session_id:str, mode:str, text:str|None)->None:
        # the editor stays open, its sentence may be corrected too
        try:
            session = context.get_session(session_id)
            block, sentence = _movie_sentence(session_id)
            if session and session['status'] not in [status_tags['READY'], status_tags['END']]:
                show_alert(session_id, {"type": "warning", "msg": self._lock_error(session_id)})
            elif block is None or mode not in motion_modes or not change_motion(session_id, block, sentence, mode, ' '.join((text or '').split())):
                show_alert(session_id, {"type": "warning", "msg": legends['error_edit_context_lost']})
            else:
                Path(os.path.join(session['process_dir'], f"__edit_pending_{session['final_name']}")).touch()
                session['audiobook_edit_pending'] = True
                show_alert(session_id, {"type": "success", "msg": legends['msg_motion_saved']})
        except Exception as e:
            error = f'_click_gr_movie_edit_save_btn(): {e}'
            exception_alert(session_id, error)

    def edit_story(self, session_id:str, page:str='')->tuple:
        # the first page, after the conversion of the main one too. page: what it showed before, see _show_chapters()
        try:
            session = context.get_session(session_id)
            if session and session.get('id', False) and not session['cancellation_requested']:
                story = _load_story(session_id, 'outline')
                if story is not None:
                    title = legends['gr_story_markdown'].format(title=session['metadata']['title'] or Path(session['ebook']).stem, type=legends[f"ebook_type_{story.data['ebook_type'] or default_ebook_type}"])
                    return gr.update(visible=False), gr.update(visible=True), gr.update(value=title), gr.update(interactive=True), gr.update(interactive=True), *_show_chapters(session_id, story, json.loads(page or '{}'))
        except Exception as e:
            error = f'edit_story(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_edit_story)))

    def _change_story_page(self, session_id:str, action:str, page:str, value:Any, *sheet)->tuple:
        # an event of the page, value: of its own field. Its sheets are saved first, whatever was clicked. The one of a character that cannot
        # be saved (no name, a name twice) stays shown
        try:
            story = _load_story(session_id, 'outline')
            if story is not None:
                page = json.loads(page or '{}')
                _collect_chapters(session_id, story, page, action, sheet, value)
                is_typed = False
                try:
                    if action != 'remove':
                        # one that cannot be saved can go too
                        _collect_story(story, page.get('character'), sheet[len(chapter_fields):len(chapter_fields) + len(story_fields)])
                except ValueError as e:
                    show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                    is_typed = True
                character = next((c for c in story.data['characters'] if c['id'] == page.get('character')), None)
                if action == 'scene':
                    page['scene'] = value
                elif action in ('own_place', 'clear_place'):
                    _change_own_picture(session_id, story, _place_of(story, page.get('scene')), action.removesuffix('_place'), value)
                elif is_typed:
                    # nothing that takes its sheet away
                    pass
                elif action == 'chapter':
                    page['chapter'] = value
                elif action == 'character':
                    page['character'] = value
                elif action == 'remove':
                    # the next one of this chapter
                    chapters = story_kept_chapters(session_id)
                    ids = [c['id'] for c in _chapter_characters(story, page.get('chapter') if page.get('chapter') in chapters else 0, chapters)]
                    if page.get('character') in ids:
                        story.remove(page['character'])
                        story.save()
                        idx = ids.index(page['character'])
                        page['character'] = next(iter(ids[idx + 1:] + ids[:idx][::-1]), None)
                elif action == 'add':
                    names = {Story.key(c['name']) for c in story.data['characters']}
                    name = next(n for n in (legends['story_new_character'] + (f' {i}' if i > 1 else '') for i in range(1, len(names) + 2)) if Story.key(n) not in names)
                    character = Story.character({'name': name, 'locked': True})
                    page['character'] = character['id']
                    story.data['characters'].append(character)
                    story.save()
                elif action in ('own', 'clear'):
                    _change_own_picture(session_id, story, character, action, value)
                elif action == 'upload' and value:
                    try:
                        self._upload_story(session_id, story, value)
                        page = {}
                    except ValueError as e:
                        show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                return _show_chapters(session_id, story, page, sheet[chapter_fields.index('length')] if page else None, is_typed)
        except Exception as e:
            error = f'_change_story_page(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_story_page)))

    def _upload_story(self, session_id:str, story:Story, path:str)->None:
        # the file of a headless run or of another session, checked like a file edited by hand. Raises ValueError
        if path.lower().endswith('.zip'):
            uploaded = story_pictures(session_id, story).unpack(path, story_sounds(session_id, story))
        else:
            uploaded = Story(path, '')
            uploaded.load()
        story.follow(uploaded.data['characters'])
        story.data['characters'] = uploaded.data['characters']
        if uploaded.data['dialogue']:
            story.data.update({field: uploaded.data[field] for field in ('dialogue', 'dialogue_texts')})
        if uploaded.data['scenes']:
            story.data.update({field: uploaded.data[field] for field in ('places', 'movie_length', 'scenes')})
            story.data.update({f'{field}_volume': uploaded.data[f'{field}_volume'] for field in sound_fields})
        for field in ('chapter_options', 'music_style'):
            if uploaded.data[field]:
                story.data[field] = uploaded.data[field]
        # the main page has its type and its style from now on: with another one its scenes would be read again
        if uploaded.data['ebook_type'] or uploaded.data['dialogue'] or uploaded.data['scenes']:
            story.data['ebook_type'] = uploaded.data['ebook_type'] or default_ebook_type
            _change_option(session_id, 'ebook_type', story.data['ebook_type'])
        if uploaded.data['image_style']:
            story.data.update({"image_style": uploaded.data['image_style'], "image_style_auto": uploaded.data.get('image_style_auto', '')})
            _change_option(session_id, 'image_style', _style_value(uploaded.data['image_style']))
        if uploaded.data['voices']:
            story.data.update({field: uploaded.data[field] for field in ('narrate', 'narrate_speeches', 'voices')})
        story.save()

    def _click_gr_story_del_btn(self, session_id:str, page:str, name:str)->dict:
        # the question of e2a's deletions. name: as it is on the page, maybe not saved yet
        try:
            story = _load_story(session_id, 'outline')
            character = next((c for c in story.data['characters'] if c['id'] == json.loads(page or '{}').get('character')), None) if story is not None else None
            if character is not None:
                msg = legends['msg_confirm_delete'].format(name=html.escape(' '.join((name or '').split()) or character['name']))
                # its buttons are the ones of the page, not the ones that delete a voice, a model or an audiobook
                modal = self._show_gr_modal(status_tags['DELETION'], msg).replace(f"#gr_{status_tags['DELETION']}_", '#gr_story_del_')
                return gr.update(value=modal, visible=True)
        except Exception as e:
            error = f'_click_gr_story_del_btn(): {e}'
            exception_alert(session_id, error)
        return gr.update()

    def _click_gr_story_download_btn(self, session_id:str, page:str, *sheet)->tuple:
        # the file as it is on the page now, written by the browser (header.js download_text())
        shown = self._change_story_page(session_id, 'save', page, None, *sheet)
        story = _load_story(session_id, 'outline')
        if story is None:
            return None, *shown
        return {'name': f"{context.get_session(session_id)['filename_noext']}.story.json", 'text': json.dumps(story.data, ensure_ascii=False, indent=2)}, *shown

    def _leave_story(self, session_id:str, action:str, event:int, page:str, *sheet)->tuple:
        # 🡄 back to the main page, 💬 the dialogue, ⇄ the characters or all the scenes again, ✂ the outline for this length, 🡆 the script. With another
        # length than the one of the outline 🡆 is ✂: the user sees first what is left out. The sheets are saved, else the page stays
        try:
            story = _load_story(session_id, 'outline')
            if story is not None:
                page = json.loads(page or '{}')
                _collect_chapters(session_id, story, page, 'save', sheet)
                try:
                    _collect_story(story, page.get('character'), sheet[len(chapter_fields):len(chapter_fields) + len(story_fields)])
                    minutes = Story.movie_length(sheet[chapter_fields.index('length')] or 0)
                except ValueError as e:
                    show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                    return tuple(gr.update() for _ in range(len(self.outputs_leave_story)))
                action = 'fit' if action == 'confirm' and minutes != story.data['movie_length'] else action
                outline = _outline(session_id, story)
                if action == 'confirm' and not outline.total():
                    show_alert(session_id, {'type': 'warning', 'msg': legends['error_outline_empty']})
                    return tuple(gr.update() for _ in range(len(self.outputs_leave_story)))
                if action == 'fit':
                    story.data['movie_length'] = minutes
                    outline.forget()
                elif action == 'confirm':
                    # as the user leaves them, whatever the length is now
                    outline.accept()
                    story.fix_characters()
                story.save()
                session = context.get_session(session_id)
                session['story_page'] = ''
                session['story_step'] = {'dialogue': 'dialogue', 'again': 'characters', 'confirm': 'scenes'}.get(action, 'outline')
                session['story_again'] = action in ('again', 'again_scenes')
                if action == 'cancel':
                    session['status'] = status_tags['READY']
                return gr.update(visible=True), gr.update(visible=False), gr.update(interactive=False), gr.update(interactive=False), self._update_gr_audiobook_list(session_id), event if action == 'cancel' else event + 1
        except Exception as e:
            error = f'_leave_story(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_leave_story)))

    def _edit_dialogue(self, session_id:str)->tuple:
        try:
            session = context.get_session(session_id)
            if session and session.get('id', False) and not session['cancellation_requested']:
                story = _load_story(session_id, 'dialogue')
                if story is not None:
                    title = legends['gr_dialogue_markdown'].format(title=session['metadata']['title'] or Path(session['ebook']).stem)
                    return gr.update(visible=False), gr.update(visible=True), gr.update(value=title), gr.update(interactive=True), *_show_dialogue(session_id, story, None, None, None)
        except Exception as e:
            error = f'_edit_dialogue(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_edit_dialogue)))

    def _change_dialogue_page(self, session_id:str, action:str, page:str, value:Any, is_all:bool)->tuple:
        # an event of the page, value: of its own field. page: what it showed, see _show_dialogue(). gradio sends a picked name twice, the
        # second time from the page before it, whose lists may have other choices now: it would refuse them. A picked speaker is saved at
        # once, the line stays shown
        try:
            page = json.loads(page or '{}')
            line_id, who, part_id = page.get('line'), page.get('who'), page.get('part')
            story = _load_story(session_id, 'dialogue') if action != 'speaker' or value != page.get('speaker') else None
            if story is not None:
                line = next((line for line in story.data['dialogue'] if line['id'] == line_id), None)
                old = json.dumps(story.data)
                if action == 'line':
                    line_id = value
                elif action == 'who':
                    who, part_id = value, None
                elif action == 'part':
                    line_id, part_id = None, value
                elif action == 'speaker' and line is not None:
                    # these two typed, not picked
                    speaker = {legends['story_narrator']: '', legends['story_somebody']: story_somebody}.get(value, value)
                    # the second one finds this one done: not again for all the lines of the new name
                    Dialogue(story).set_speaker(line_id, speaker or '', bool(is_all) and speaker != line['speaker'])
                    if line['speaker'] != who and who != story_everybody:
                        # in the list of a speaker who does not have the line anymore: the next one
                        lines = [x for _, name, lines in _dialogue_parts(session_id, story, who) if name == part_id for x in lines]
                        line_id = next((x['id'] for x in lines if (x['chapter'], x['spans']) > (line['chapter'], line['spans'])), None)
                elif action == 'lock' and line is not None:
                    line['locked'] = bool(value)
                if json.dumps(story.data) != old:
                    story.save()
                return _show_dialogue(session_id, story, line_id, who, part_id)
        except Exception as e:
            error = f'_change_dialogue_page(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_dialogue_page)))

    def _click_gr_dialogue_download_btn(self, session_id:str)->dict|None:
        # nothing of the page to save first: every change was
        session = context.get_session(session_id)
        story = _load_story(session_id, 'dialogue')
        return {'name': f"{session['filename_noext']}.story.json", 'text': json.dumps(story.data, ensure_ascii=False, indent=2)} if story is not None else None

    def _leave_dialogue(self, session_id:str, action:str, event:int)->tuple:
        # 🡄 back to the chapters, ⇄ another reading
        try:
            if _load_story(session_id, 'dialogue') is not None:
                session = context.get_session(session_id)
                session['story_page'] = ''
                session['story_step'] = 'dialogue' if action == 'again' else 'outline'
                session['story_again'] = action == 'again'
                return gr.update(visible=True), gr.update(visible=False), gr.update(interactive=False), self._update_gr_audiobook_list(session_id), event + 1
        except Exception as e:
            error = f'_leave_dialogue(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_leave_dialogue)))

    def _edit_scenes(self, session_id:str, scene_id:str)->tuple:
        try:
            session = context.get_session(session_id)
            if session and session.get('id', False) and not session['cancellation_requested']:
                story = _load_story(session_id, 'scenes')
                if story is not None:
                    title = legends['gr_scenes_markdown'].format(title=session['metadata']['title'] or Path(session['ebook']).stem)
                    return gr.update(visible=False), gr.update(visible=True), gr.update(value=title), gr.update(interactive=True), gr.update(interactive=True), *_show_scenes(session_id, story, scene_id, None)
        except Exception as e:
            error = f'_edit_scenes(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_edit_scenes)))

    def _change_scenes_page(self, session_id:str, action:str, scene_id:str, shot_id:str, scene_value:str, shot_value:str, value:Any, *sheet)->tuple:
        # an event of the page: the sheets are saved first, whatever was clicked. When they cannot be they stay shown. value: the
        # selected line of the text, or the picture
        try:
            story = _load_story(session_id, 'scenes')
            if story is not None:
                try:
                    speech = _speech_of(story, shot_id)
                    _collect_scene(story, scene_id, shot_id, sheet, action)
                    _follow_shot(story, shot_id, speech)
                    scenes = story.data['scenes']
                    s, h = Scenes.find(scenes, shot_id)
                    if h is not None and scenes[s]['shots'][h].get('tag') is not None and action in ('save', 'speaker') and (sheet[len(scene_fields) + shot_fields.index('kind')] != 'prompt' or sheet[len(scene_fields) + shot_fields.index('speaker')]):
                        # it stays a prompt
                        show_alert(session_id, {'type': 'warning', 'msg': legends['error_scenes_prompt_tag']})
                    if action == 'scene':
                        scene_id, shot_id = scene_value, None
                    elif action == 'shot':
                        shot_id = shot_value
                    elif action == 'cut_shot':
                        shot_id = Scenes.cut_shot(scenes, shot_id, int(value or 0))
                    elif action == 'join_shot':
                        speaker = _speech_of(story, shot_id)[0]
                        shot_id = Scenes.join_shot(scenes, shot_id)
                        if speaker and _speech_of(story, shot_id)[0] != speaker:
                            # the narrator reads the words of the second one
                            Dialogue(story).follow_shots(scenes, shot_id)
                    elif action == 'cut_scene':
                        scene_id = Scenes.cut_scene(scenes, shot_id)
                    elif action == 'join_scene':
                        scene_id = Scenes.join_scene(scenes, scene_id)
                    elif action == 'prompt_scene':
                        Scenes.prompt_scene(scenes, scene_id)
                    elif action in ('own', 'clear'):
                        place = _place_of(story, scene_id)
                        if place is None and value:
                            show_alert(session_id, {'type': 'warning', 'msg': legends['msg_scene_no_place']})
                        _change_own_picture(session_id, story, place, action, value)
                    if action.startswith(('cut', 'join', 'prompt')):
                        story.save()
                except ValueError as e:
                    show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                    # not the picture just dropped, it is not saved
                    return scene_id, shot_id, gr.update(value=scene_id), gr.update(value=shot_id), gr.update(), _update_own_picture(story, _place_of(story, scene_id)), *[gr.update() for _ in range(len(self.outputs_scenes_page) - 6)]
                return _show_scenes(session_id, story, scene_id, shot_id)
        except Exception as e:
            error = f'_change_scenes_page(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_scenes_page)))

    def _click_gr_scenes_download_btn(self, session_id:str, is_script:bool, scene_id:str, shot_id:str, *values)->tuple:
        # is_script: the script of all the chapters in the movie, else the project file
        session = context.get_session(session_id)
        page = self._change_scenes_page(session_id, 'save', scene_id, shot_id, *values)
        story = _load_story(session_id, 'scenes')
        if story is None:
            return None, *page
        if is_script:
            return {'name': f"{session['filename_noext']}.fountain", 'text': story_script(session_id, story)}, *page
        return {'name': f"{session['filename_noext']}.story.json", 'text': json.dumps(story.data, ensure_ascii=False, indent=2)}, *page

    def _leave_scenes(self, session_id:str, action:str, event:int, scene_id:str, shot_id:str, *sheet)->tuple:
        # 🡄 back to the chapters, ⇄ the shots of all the scenes or of one again, 🡆 the voices
        try:
            story = _load_story(session_id, 'scenes')
            if story is not None:
                try:
                    speech = _speech_of(story, shot_id)
                    _collect_scene(story, scene_id, shot_id, sheet)
                    _follow_shot(story, shot_id, speech)
                except ValueError as e:
                    show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                    return tuple(gr.update() for _ in range(len(self.outputs_leave_scenes)))
                session = context.get_session(session_id)
                session['story_page'] = ''
                session['story_step'] = {'cancel': 'outline', 'confirm': 'voices'}.get(action, 'scenes')
                session['story_again'] = True if action == 'again' else scene_id if action == 'again_scene' else False
                return gr.update(visible=True), gr.update(visible=False), gr.update(interactive=False), gr.update(interactive=False), self._update_gr_audiobook_list(session_id), event + 1
        except Exception as e:
            error = f'_leave_scenes(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_leave_scenes)))

    def _edit_voices(self, session_id:str, name:str)->tuple:
        try:
            session = context.get_session(session_id)
            if session and session.get('id', False) and not session['cancellation_requested']:
                story = _load_story(session_id, 'voices')
                if story is not None:
                    voices = story_voices(session_id, story)
                    title = legends['gr_voices_markdown'].format(title=session['metadata']['title'] or Path(session['ebook']).stem)
                    page = list(_show_voices(session_id, voices, name))
                    # thousands of them: sent once, when the page opens
                    page[self.outputs_voices_page.index(self.gr_voices_file)]['choices'] = [('—', '')] + voices.choices()
                    return gr.update(visible=False), gr.update(visible=True), gr.update(value=title), gr.update(interactive=True), gr.update(interactive=True), *page
        except Exception as e:
            error = f'_edit_voices(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_edit_voices)))

    def _change_voices_page(self, session_id:str, action:str, name:str, name_value:str, *sheet)->tuple:
        # an event of the page: the voice is saved first, whatever was clicked
        try:
            voices = _collect_voice(session_id, action, name, *sheet)
            if voices is not None:
                if action == 'select':
                    name = name_value
                elif action in ('again', 'again_all'):
                    voices.cast(True if action == 'again_all' else name)
                    voices.story.save()
                return _show_voices(session_id, voices, name)
        except Exception as e:
            error = f'_change_voices_page(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_voices_page)))

    def _click_gr_voices_download_btn(self, session_id:str, name:str, *values)->tuple:
        session = context.get_session(session_id)
        page = self._change_voices_page(session_id, 'save', name, *values)
        story = _load_story(session_id, 'voices')
        if story is None:
            return None, *page
        return {'name': f"{session['filename_noext']}.story.json", 'text': json.dumps(story.data, ensure_ascii=False, indent=2)}, *page

    def _leave_voices(self, session_id:str, action:str, event:int, name:str, *sheet)->tuple:
        # 🡄 back to the scenes, 🡆 the pictures, or the audiobook without them
        try:
            if _collect_voice(session_id, action, name, *sheet) is not None:
                session = context.get_session(session_id)
                session['story_page'] = ''
                session['story_step'] = 'scenes' if action == 'cancel' else '' if session['image_model'] == image_model_none else 'looks'
                return gr.update(visible=True), gr.update(visible=False), gr.update(interactive=False), gr.update(interactive=False), gr.update(value=None), self._update_gr_audiobook_list(session_id), event + 1
        except Exception as e:
            error = f'_leave_voices(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_leave_voices)))

    def _edit_images(self, session_id:str, group:str, item_id:str)->tuple:
        try:
            session = context.get_session(session_id)
            if session and session.get('id', False) and not session['cancellation_requested']:
                pictures = _load_pictures(session_id)
                if pictures is not None:
                    title = legends[f"gr_{session['story_page']}_markdown"].format(title=session['metadata']['title'] or Path(session['ebook']).stem, style=_style_name(pictures.style))
                    return gr.update(visible=False), gr.update(visible=True), gr.update(value=title), gr.update(interactive=True), gr.update(interactive=True), *_show_images(session_id, pictures, group, item_id)
        except Exception as e:
            error = f'_edit_images(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_edit_images)))

    def _change_images_page(self, session_id:str, action:str, group:str, item_id:str, value:Any, *sheet)->tuple:
        # an event of the page: the sheet is saved first, whatever was clicked
        try:
            pictures = _collect_image(session_id, action, item_id, *sheet)
            if pictures is not None:
                kind, item = pictures.find(item_id)
                if action == 'group':
                    group, item_id = value, None
                elif action == 'select':
                    items = pictures.items(group, None if ':' in group else ['shot'])
                    if value < len(items):
                        item_id = Pictures.id_of(*items[value])
                elif action == 'own' and item is not None and value:
                    try:
                        pictures.own(item, value)
                        pictures.story.save()
                        # in every style
                        item_id = Pictures.id_of(kind, item.get('of', item))
                    except ValueError as e:
                        show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                elif action == 'clear' and item is not None:
                    # drawn again with the missing ones. gradio still sends the picture taken off as the value
                    picture = Pictures.picture(item)
                    if picture['file'] and not Pictures.is_own(picture):
                        # another one: with the same seed its file, still in the folder, would come back
                        picture['seed'] += 1
                    picture.update({"file": '', "model": '', "locked": False})
                    pictures.story.save()
                return _show_images(session_id, pictures, group, item_id)
        except Exception as e:
            error = f'_change_images_page(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_images_page)))

    def _select_gr_images_gallery(self, evt:gr.SelectData, session_id:str, group:str, item_id:str, *sheet)->tuple:
        return self._change_images_page(session_id, 'select', group, item_id, evt.index, *sheet)

    def _click_gr_images_download_btn(self, session_id:str, group:str, item_id:str, *sheet)->tuple:
        # the file and its pictures as they are on the page now, given to the browser by header.js download_file()
        page = self._change_images_page(session_id, 'save', group, item_id, None, *sheet)
        try:
            pictures = _load_pictures(session_id)
            if pictures is not None:
                session = context.get_session(session_id)
                path = os.path.join(session['process_dir'], f"{session['filename_noext']}.story.zip")
                pictures.pack(path, session['filename_noext'], story_sounds(session_id, pictures.story))
                return gr.update(value=path), *page
        except Exception as e:
            error = f'_click_gr_images_download_btn(): {e}'
            exception_alert(session_id, error)
        return gr.update(value=None), *page

    def _leave_images(self, session_id:str, action:str, event:int, group:str, item_id:str, *sheet)->tuple:
        # 🡄 back to the voices, or from the shots to the looks. ⇄ these pictures or this one again. 🡆 the shots, then the sounds,
        # of the first scene as a sample, then all the missing ones and the audiobook
        try:
            pictures = _collect_image(session_id, action, item_id, *sheet)
            if pictures is not None:
                session = context.get_session(session_id)
                step = session['story_page']
                session['story_page'] = ''
                session['story_again'] = action in ('again', 'again_one')
                if session['story_again']:
                    session['story_step'] = step
                    session['story_scope'] = group if action == 'again' else item_id
                elif action == 'cancel':
                    session['story_step'] = 'voices' if step == 'looks' else 'looks'
                else:
                    session['story_step'] = 'images' if step == 'looks' else story_sound_step if story_sound_step in story_steps_of(session) else ''
                    scenes = [scene for _, scene in story_sounds(session_id, pictures.story).items()] if session['story_step'] == story_sound_step else pictures.scenes
                    session['story_scope'] = scenes[0]['id'] if session['story_step'] and scenes else ''
                return gr.update(visible=True), gr.update(visible=False), gr.update(interactive=False), gr.update(interactive=False), self._update_gr_audiobook_list(session_id), event + 1
        except Exception as e:
            error = f'_leave_images(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_leave_images)))

    def _edit_sounds(self, session_id:str, scene_id:str)->tuple:
        try:
            session = context.get_session(session_id)
            if session and session.get('id', False) and not session['cancellation_requested']:
                sounds = _load_sounds(session_id)
                if sounds is not None:
                    title = legends['gr_sounds_markdown'].format(title=session['metadata']['title'] or Path(session['ebook']).stem)
                    return gr.update(visible=False), gr.update(visible=True), gr.update(value=title), gr.update(interactive=True), gr.update(interactive=True), *_show_sounds(session_id, sounds, scene_id)
        except Exception as e:
            error = f'_edit_sounds(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_edit_sounds)))

    def _change_sounds_page(self, session_id:str, action:str, scene_id:str, value:Any, *sheet)->tuple:
        # an event of the page: the sheet is saved first, whatever was clicked
        try:
            sounds = _collect_sounds(session_id, action, scene_id, *sheet)
            if sounds is not None:
                scene = next((scene for scene in sounds.scenes if scene['id'] == scene_id), None)
                action, _, kind = action.partition('_')
                if action == 'select':
                    scene_id = value
                elif action == 'own' and scene is not None and value:
                    try:
                        sounds.own(kind, scene, value)
                        sounds.story.save()
                    except ValueError as e:
                        show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                elif action == 'clear' and scene is not None:
                    # made again with the missing ones, another one: with the same seed its file, still in the folder, would come back
                    sound = sounds.sound(kind, scene)
                    if sound['file'] and not Sounds.is_own(sound):
                        sound['seed'] += 1
                    sound.update({"file": '', "model": '', "locked": False})
                    sounds.story.save()
                return _show_sounds(session_id, sounds, scene_id)
        except Exception as e:
            error = f'_change_sounds_page(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_sounds_page)))

    def _click_gr_sounds_download_btn(self, session_id:str, scene_id:str, *sheet)->tuple:
        # the same zip as on the pages of the pictures
        page = self._change_sounds_page(session_id, 'save', scene_id, None, *sheet)
        try:
            sounds = _load_sounds(session_id)
            if sounds is not None:
                session = context.get_session(session_id)
                path = os.path.join(session['process_dir'], f"{session['filename_noext']}.story.zip")
                story_pictures(session_id, sounds.story).pack(path, session['filename_noext'], sounds)
                return gr.update(value=path), *page
        except Exception as e:
            error = f'_click_gr_sounds_download_btn(): {e}'
            exception_alert(session_id, error)
        return gr.update(value=None), *page

    def _leave_sounds(self, session_id:str, action:str, event:int, scene_id:str, *sheet)->tuple:
        # 🡄 back to the pictures. ⇄ what is missing, or this one again. 🡆 all the missing pictures and sounds, and the audiobook
        try:
            sounds = _collect_sounds(session_id, action, scene_id, *sheet)
            if sounds is not None:
                session = context.get_session(session_id)
                session['story_page'] = ''
                session['story_again'] = action.startswith('again')
                session['story_step'] = 'images' if action == 'cancel' else '' if action == 'confirm' else story_sound_step
                session['story_scope'] = f"{action.removeprefix('again_')}:{scene_id}" if action.startswith('again_') else sounds.scenes[0]['id'] if action == 'cancel' and sounds.scenes else ''
                return (
                    gr.update(visible=True), gr.update(visible=False), gr.update(interactive=False), gr.update(interactive=False),
                    *[gr.update(value=None) for _ in sound_fields], self._update_gr_audiobook_list(session_id), event + 1
                )
        except Exception as e:
            error = f'_leave_sounds(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_leave_sounds)))

    def is_enabled(self, session_id:str)->bool:
        session = context.get_session(session_id)
        return bool(session and session.get('id', False) and session['story_enabled'])

    def start(self, session_id:str)->tuple:
        # after the chapters preview: the first page. Returns what finalize_audiobook() does
        context.get_session(session_id)['story_step'] = story_first_steps[-1]
        return _create_story(session_id, story_first_steps)

    def connect(
            self, gr_session:gr.State, gr_progress:gr.Component, gr_group_main:gr.Group, gr_output_format_list:gr.Dropdown, gr_audiobook_list:gr.Dropdown, gr_dummy_bool:gr.State,
            _chain_enable:Callable[..., Any], _chain_check_override:Callable[..., Any], _chain_refresh:Callable[..., Any],
            _update_gr_audiobook_list:Callable[[str], dict], _lock_error:Callable[[str], str], _show_gr_modal:Callable[[str, str], str]
        )->None:
        # the events, with what they need of build_interface(): its components and functions, under the name they have there
        self._update_gr_audiobook_list = _update_gr_audiobook_list
        self._lock_error = _lock_error
        self._show_gr_modal = _show_gr_modal
        self.outputs_dialogue_page = [self.gr_dialogue_page, self.gr_dialogue_who, self.gr_dialogue_part, self.gr_dialogue_list, self.gr_dialogue_text, *self.dialogue_sheet]
        self.outputs_edit_dialogue = [gr_group_main, self.gr_group_dialogue, self.gr_dialogue_markdown, self.gr_dialogue_cancel_btn, *self.outputs_dialogue_page]
        self.outputs_leave_dialogue = [gr_group_main, self.gr_group_dialogue, self.gr_dialogue_cancel_btn, gr_audiobook_list, self.gr_story_event]
        self.outputs_story_page = [
            self.gr_story_page, self.gr_story_chapter, self.gr_story_style, self.gr_story_motion, self.gr_story_sound, *self.gr_story_sounds, self.gr_outline_length, self.gr_outline_total,
            self.gr_story_list, self.gr_column_story_sheet, self.gr_story_del_btn, self.gr_story_picture, *self.story_sheet,
            self.gr_outline_list, self.gr_column_outline_sheet, self.gr_row_outline_place, self.gr_outline_look, self.gr_outline_picture, *self.outline_sheet
        ]
        self.outputs_edit_story = [gr_group_main, self.gr_group_story, self.gr_story_markdown, self.gr_story_cancel_btn, self.gr_story_confirm_btn, *self.outputs_story_page]
        self.outputs_leave_story = [gr_group_main, self.gr_group_story, self.gr_story_cancel_btn, self.gr_story_confirm_btn, gr_audiobook_list, self.gr_story_event]
        self.outputs_scenes_page = [self.gr_scene_id, self.gr_shot_id, self.gr_scene_list, self.gr_shot_list, self.gr_shot_sentences, self.gr_scene_picture, *self.scene_sheet, *self.shot_sheet]
        self.outputs_edit_scenes = [gr_group_main, self.gr_group_scenes, self.gr_scenes_markdown, self.gr_scenes_cancel_btn, self.gr_scenes_confirm_btn, *self.outputs_scenes_page]
        self.outputs_leave_scenes = [gr_group_main, self.gr_group_scenes, self.gr_scenes_cancel_btn, self.gr_scenes_confirm_btn, gr_audiobook_list, self.gr_story_event]
        self.outputs_voices_page = [self.gr_voices_name, self.gr_voices_list, self.gr_voices_about, *self.voices_sheet, self.gr_voices_player, self.gr_voices_lines]
        self.outputs_edit_voices = [gr_group_main, self.gr_group_voices, self.gr_voices_markdown, self.gr_voices_cancel_btn, self.gr_voices_confirm_btn, *self.outputs_voices_page]
        self.outputs_images_page = [self.gr_images_group_id, self.gr_images_id, self.gr_images_group, self.gr_images_gallery, self.gr_images_picture, self.gr_images_about, *self.images_sheet]
        self.outputs_edit_images = [gr_group_main, self.gr_group_images, self.gr_images_markdown, self.gr_images_cancel_btn, self.gr_images_confirm_btn, *self.outputs_images_page]
        self.outputs_leave_images = [gr_group_main, self.gr_group_images, self.gr_images_cancel_btn, self.gr_images_confirm_btn, gr_audiobook_list, self.gr_story_event]
        self.outputs_sounds_page = [self.gr_sounds_id, self.gr_sounds_list, self.gr_sounds_about, *self.sounds_players, *self.sounds_sheet]
        self.outputs_edit_sounds = [gr_group_main, self.gr_group_sounds, self.gr_sounds_markdown, self.gr_sounds_cancel_btn, self.gr_sounds_confirm_btn, *self.outputs_sounds_page]
        self.outputs_leave_sounds = [gr_group_main, self.gr_group_sounds, self.gr_sounds_cancel_btn, self.gr_sounds_confirm_btn, *(self.gr_sounds[kind]['player'] for kind in sound_fields), gr_audiobook_list, self.gr_story_event]
        self.outputs_leave_voices = [gr_group_main, self.gr_group_voices, self.gr_voices_cancel_btn, self.gr_voices_confirm_btn, self.gr_voices_player, gr_audiobook_list, self.gr_story_event]

        def on_page(event:Callable[..., Any], fn:Callable[..., Any], inputs:list, outputs:list, picture:Any=None, js:str=story_wait_js)->None:
            # an event the server answers with the page: its fields wait for the answer, what is typed meanwhile would be lost or go
            # to another sheet. picture: the one among the inputs that was just dropped
            answer = event(fn=fn, inputs=inputs, outputs=outputs, show_progress='hidden', js=js)
            if picture is not None:
                # gradio could not open the file (the HEIC photo of a phone) and did not call fn: told, and the page as it was
                answer.failure(
                    fn=lambda session_id, *values: (show_alert(session_id, {'type': 'warning', 'msg': legends['msg_image_unread']}), fn(session_id, *values))[1],
                    inputs=[gr.State(None) if value is picture else value for value in inputs],
                    outputs=outputs,
                    show_progress='hidden'
                )
            # then() is not called after an error
            for follow in (answer.then, answer.failure):
                follow(fn=None, inputs=None, outputs=None, js=story_ready_js)

        ########### Options and editor of a sentence
        self.gr_story_enabled.select(
            fn=_change_gr_story_enabled,
            inputs=[gr_session, self.gr_story_enabled],
            outputs=[gr_output_format_list]
        )
        self.gr_ebook_type.change(
            fn=lambda session_id, val: _change_option(session_id, 'ebook_type', val if val in ebook_types else ebook_type_auto),
            inputs=[gr_session, self.gr_ebook_type],
            outputs=None
        )
        self.gr_llm_model.change(
            fn=lambda session_id, val: _change_option(session_id, 'llm_model', val if val in llm_models else default_llm_model),
            inputs=[gr_session, self.gr_llm_model],
            outputs=None
        )
        self.gr_image_model.change(
            fn=_change_gr_image_model,
            inputs=[gr_session, self.gr_image_model],
            outputs=[self.gr_image_style, self.gr_movie_size, self.gr_movie_motion, self.gr_movie_sound]
        )
        self.gr_image_style.change(
            fn=lambda session_id, val: _change_option(session_id, 'image_style', _style_value(Story.style(val))),
            inputs=[gr_session, self.gr_image_style],
            outputs=None
        )
        self.gr_movie_size.change(
            fn=_change_gr_movie_size,
            inputs=[gr_session, self.gr_movie_size],
            outputs=[self.gr_movie_motion, self.gr_movie_sound]
        )
        self.gr_movie_motion.change(
            fn=lambda session_id, val: _change_option(session_id, 'movie_motion', val if val in movie_motions else default_movie_motion),
            inputs=[gr_session, self.gr_movie_motion],
            outputs=None
        )
        self.gr_movie_sound.change(
            fn=lambda session_id, val: _change_option(session_id, 'movie_sound', val if val in movie_sounds else default_movie_sound),
            inputs=[gr_session, self.gr_movie_sound],
            outputs=None
        )
        self.gr_movie_edit_save_btn.click(
            fn=self._click_gr_movie_edit_save_btn,
            inputs=[gr_session, self.gr_movie_edit_mode, self.gr_movie_edit_text],
            outputs=None
        )
        ########### Dialogue page
        for action, field in (
            ('line', self.gr_dialogue_list), ('who', self.gr_dialogue_who), ('part', self.gr_dialogue_part), ('speaker', self.gr_dialogue_speaker), ('lock', self.gr_dialogue_locked)
        ):
            on_page(
                field.input,
                fn=lambda session_id, page, value, is_all, action=action: self._change_dialogue_page(session_id, action, page, value, is_all),
                inputs=[gr_session, self.gr_dialogue_page, field, self.gr_dialogue_all],
                outputs=self.outputs_dialogue_page,
                js=story_wait_speaker_js if action == 'speaker' else story_wait_js
            )
        self.gr_dialogue_download_btn.click(
            fn=self._click_gr_dialogue_download_btn,
            inputs=[gr_session],
            outputs=[self.gr_story_file],
            show_progress='hidden'
        ).then(
            fn=None,
            inputs=[self.gr_story_file],
            outputs=None,
            js='(file)=>window.download_text(file)'
        )
        for action, button in (('again', self.gr_dialogue_again_btn), ('cancel', self.gr_dialogue_cancel_btn)):
            button.click(
                fn=lambda session_id, event, action=action: self._leave_dialogue(session_id, action, event),
                inputs=[gr_session, self.gr_story_event],
                outputs=self.outputs_leave_dialogue,
                show_progress_on=[gr_progress]
            )
        ########### Chapters page
        for action, event, value in (
            ('chapter', self.gr_story_chapter.input, self.gr_story_chapter), ('save', self.gr_story_style.input, self.gr_story_style),
            ('save', self.gr_story_motion.input, self.gr_story_motion), ('save', self.gr_story_sound.input, self.gr_story_sound), *[('save', option.input, option) for option in self.gr_story_sounds],
            ('character', self.gr_story_list.input, self.gr_story_list), ('add', self.gr_story_add_btn.click, self.gr_story_list), ('upload', self.gr_story_upload_btn.upload, self.gr_story_upload_btn),
            ('own', self.gr_story_picture.upload, self.gr_story_picture), ('clear', self.gr_story_picture.clear, self.gr_story_picture),
            ('scene', self.gr_outline_list.input, self.gr_outline_list), ('save', self.gr_outline_weight.input, self.gr_outline_weight), ('outline', self.gr_outline_choice.input, self.gr_outline_choice),
            ('shots', self.gr_outline_shots.input, self.gr_outline_shots), ('lock', self.gr_outline_locked.input, self.gr_outline_locked),
            ('own_place', self.gr_outline_picture.upload, self.gr_outline_picture), ('clear_place', self.gr_outline_picture.clear, self.gr_outline_picture)
        ):
            on_page(
                event,
                fn=lambda session_id, *values, action=action: self._change_story_page(session_id, action, *values),
                inputs=[gr_session, self.gr_story_page, value, *self.chapter_sheet],
                outputs=self.outputs_story_page,
                picture=value if action.startswith('own') else None
            )
        self.gr_story_del_btn.click(
            fn=self._click_gr_story_del_btn,
            inputs=[gr_session, self.gr_story_page, self.gr_story_name],
            outputs=[self.gr_story_modal],
            show_progress='hidden'
        )
        self.gr_story_del_cancel_btn.click(
            fn=lambda: gr.update(value='', visible=False),
            inputs=None,
            outputs=[self.gr_story_modal],
            show_progress='hidden'
        )
        on_page(
            self.gr_story_del_confirm_btn.click,
            fn=lambda session_id, *values: (gr.update(value='', visible=False), *self._change_story_page(session_id, 'remove', *values)),
            inputs=[gr_session, self.gr_story_page, self.gr_story_list, *self.chapter_sheet],
            outputs=[self.gr_story_modal, *self.outputs_story_page]
        )
        self.gr_story_download_btn.click(
            fn=self._click_gr_story_download_btn,
            inputs=[gr_session, self.gr_story_page, *self.chapter_sheet],
            outputs=[self.gr_story_file, *self.outputs_story_page],
            show_progress='hidden'
        ).then(
            fn=None,
            inputs=[self.gr_story_file],
            outputs=None,
            js='(file)=>window.download_text(file)'
        )
        _chain_enable(
            self.gr_story_cancel_btn.click(
                fn=lambda session_id, *values: self._leave_story(session_id, 'cancel', *values),
                inputs=[gr_session, self.gr_story_event, self.gr_story_page, *self.chapter_sheet],
                outputs=self.outputs_leave_story,
                show_progress_on=[gr_progress]
            ),
            always=True
        )
        for action, button in (('dialogue', self.gr_story_dialogue_btn), ('again', self.gr_story_again_btn), ('again_scenes', self.gr_outline_again_btn), ('fit', self.gr_outline_fit_btn), ('confirm', self.gr_story_confirm_btn)):
            button.click(
                fn=lambda session_id, *values, action=action: self._leave_story(session_id, action, *values),
                inputs=[gr_session, self.gr_story_event, self.gr_story_page, *self.chapter_sheet],
                outputs=self.outputs_leave_story,
                show_progress_on=[gr_progress]
            )
        ########### Scenes page
        for action, event in (
            ('scene', self.gr_scene_list.input), ('shot', self.gr_shot_list.input), ('save', self.gr_scene_place.input), ('save', self.gr_shot_kind.input), ('speaker', self.gr_shot_speaker.input), ('keep', self.gr_shot_keep.input),
            ('own', self.gr_scene_picture.upload), ('clear', self.gr_scene_picture.clear), ('prompt_scene', self.gr_scene_prompt_btn.click),
            ('cut_scene', self.gr_scene_cut_btn.click), ('join_scene', self.gr_scene_join_btn.click), ('cut_shot', self.gr_shot_cut_btn.click), ('join_shot', self.gr_shot_join_btn.click)
        ):
            on_page(
                event,
                fn=lambda session_id, *values, action=action: self._change_scenes_page(session_id, action, *values),
                inputs=[gr_session, self.gr_scene_id, self.gr_shot_id, self.gr_scene_list, self.gr_shot_list, self.gr_scene_picture if action == 'own' else self.gr_shot_sentences, *self.scene_sheet, *self.shot_sheet],
                outputs=self.outputs_scenes_page,
                picture=self.gr_scene_picture if action == 'own' else None
            )
        for is_script, button in ((False, self.gr_scenes_download_btn), (True, self.gr_scenes_script_btn)):
            button.click(
                fn=lambda session_id, *values, is_script=is_script: self._click_gr_scenes_download_btn(session_id, is_script, *values),
                inputs=[gr_session, self.gr_scene_id, self.gr_shot_id, self.gr_scene_list, self.gr_shot_list, self.gr_shot_sentences, *self.scene_sheet, *self.shot_sheet],
                outputs=[self.gr_story_file, *self.outputs_scenes_page],
                show_progress='hidden'
            ).then(
                fn=None,
                inputs=[self.gr_story_file],
                outputs=None,
                js='(file)=>window.download_text(file)'
            )
        for action, button in (('cancel', self.gr_scenes_cancel_btn), ('again', self.gr_scenes_again_btn), ('again_scene', self.gr_scene_again_btn), ('confirm', self.gr_scenes_confirm_btn)):
            button.click(
                fn=lambda session_id, *values, action=action: self._leave_scenes(session_id, action, *values),
                inputs=[gr_session, self.gr_story_event, self.gr_scene_id, self.gr_shot_id, *self.scene_sheet, *self.shot_sheet],
                outputs=self.outputs_leave_scenes,
                show_progress_on=[gr_progress]
            )
        ########### Voices page
        for action, event in (
            ('select', self.gr_voices_list.input), ('save', self.gr_voices_file.input), ('lock', self.gr_voices_locked.input), ('save', self.gr_voices_narrate.input), ('save', self.gr_voices_asides.input),
            ('again', self.gr_voice_again_btn.click), ('again_all', self.gr_voices_again_btn.click)
        ):
            on_page(
                event,
                fn=lambda session_id, *values, action=action: self._change_voices_page(session_id, action, *values),
                inputs=[gr_session, self.gr_voices_name, self.gr_voices_list, *self.voices_sheet],
                outputs=self.outputs_voices_page
            )
        self.gr_voices_download_btn.click(
            fn=self._click_gr_voices_download_btn,
            inputs=[gr_session, self.gr_voices_name, self.gr_voices_list, *self.voices_sheet],
            outputs=[self.gr_story_file, *self.outputs_voices_page],
            show_progress='hidden'
        ).then(
            fn=None,
            inputs=[self.gr_story_file],
            outputs=None,
            js='(file)=>window.download_text(file)'
        )
        for action, button in (('cancel', self.gr_voices_cancel_btn), ('confirm', self.gr_voices_confirm_btn)):
            button.click(
                fn=lambda session_id, *values, action=action: self._leave_voices(session_id, action, *values),
                inputs=[gr_session, self.gr_story_event, self.gr_voices_name, *self.voices_sheet],
                outputs=self.outputs_leave_voices,
                show_progress_on=[gr_progress]
            )
        ########### Pictures page
        for action, event, value in (
            ('group', self.gr_images_group.input, self.gr_images_group), ('lock', self.gr_images_locked.input, self.gr_images_locked), ('save', self.gr_images_motion.input, self.gr_images_motion),
            ('own', self.gr_images_picture.upload, self.gr_images_picture), ('clear', self.gr_images_picture.clear, self.gr_images_picture)
        ):
            on_page(
                event,
                fn=lambda session_id, *values, action=action: self._change_images_page(session_id, action, *values),
                inputs=[gr_session, self.gr_images_group_id, self.gr_images_id, value, *self.images_sheet],
                outputs=self.outputs_images_page,
                picture=self.gr_images_picture if action == 'own' else None
            )
        on_page(
            self.gr_images_gallery.select,
            fn=self._select_gr_images_gallery,
            inputs=[gr_session, self.gr_images_group_id, self.gr_images_id, *self.images_sheet],
            outputs=self.outputs_images_page
        )
        self.gr_images_download_btn.click(
            fn=self._click_gr_images_download_btn,
            inputs=[gr_session, self.gr_images_group_id, self.gr_images_id, *self.images_sheet],
            outputs=[self.gr_images_zip, *self.outputs_images_page],
            show_progress='hidden'
        ).then(
            fn=None,
            inputs=[self.gr_images_zip],
            outputs=None,
            js='(file)=>window.download_file(file)'
        )
        for action, button in (('cancel', self.gr_images_cancel_btn), ('again', self.gr_images_again_btn), ('again_one', self.gr_image_again_btn), ('confirm', self.gr_images_confirm_btn)):
            button.click(
                fn=lambda session_id, *values, action=action: self._leave_images(session_id, action, *values),
                inputs=[gr_session, self.gr_story_event, self.gr_images_group_id, self.gr_images_id, *self.images_sheet],
                outputs=self.outputs_leave_images,
                show_progress_on=[gr_progress]
            )
        ########### Sounds page
        events = [('select', self.gr_sounds_list.input, self.gr_sounds_list), ('save', self.gr_sounds_style.input, self.gr_sounds_style), *[('save', volume.release, volume) for volume in self.gr_sounds_volumes], *[('save', option.input, option) for option in self.gr_sounds_options]]
        for kind, part in self.gr_sounds.items():
            events += [
                ('save', part['on'].input, part['on']), (f'lock_{kind}', part['locked'].input, part['locked']),
                (f'own_{kind}', part['player'].upload, part['player']), (f'clear_{kind}', part['player'].clear, part['player'])
            ]
        for action, event, value in events:
            on_page(
                event,
                fn=lambda session_id, *values, action=action: self._change_sounds_page(session_id, action, *values),
                inputs=[gr_session, self.gr_sounds_id, value, *self.sounds_sheet],
                outputs=self.outputs_sounds_page
            )
        self.gr_sounds_download_btn.click(
            fn=self._click_gr_sounds_download_btn,
            inputs=[gr_session, self.gr_sounds_id, *self.sounds_sheet],
            outputs=[self.gr_images_zip, *self.outputs_sounds_page],
            show_progress='hidden'
        ).then(
            fn=None,
            inputs=[self.gr_images_zip],
            outputs=None,
            js='(file)=>window.download_file(file)'
        )
        for action, button in (
            ('cancel', self.gr_sounds_cancel_btn), ('again', self.gr_sounds_again_btn), *((f'again_{kind}', part['again_btn']) for kind, part in self.gr_sounds.items()), ('confirm', self.gr_sounds_confirm_btn)
        ):
            button.click(
                fn=lambda session_id, *values, action=action: self._leave_sounds(session_id, action, *values),
                inputs=[gr_session, self.gr_story_event, self.gr_sounds_id, *self.sounds_sheet],
                outputs=self.outputs_leave_sounds,
                show_progress_on=[gr_progress]
            )
        _chain_enable(
            _chain_check_override(
                _chain_refresh(
                    self.gr_story_event.change(
                        fn=_change_gr_story_event,
                        inputs=[gr_session],
                        outputs=[gr_progress, gr_dummy_bool],
                        show_progress_on=[gr_progress]
                    ).then(
                        # the chapter shown before
                        fn=self.edit_story,
                        inputs=[gr_session, self.gr_story_page],
                        outputs=self.outputs_edit_story,
                        show_progress_on=[gr_progress]
                    ).then(
                        fn=self._edit_dialogue,
                        inputs=[gr_session],
                        outputs=self.outputs_edit_dialogue,
                        show_progress_on=[gr_progress]
                    ).then(
                        # the scene shown before its shots were read again
                        fn=self._edit_scenes,
                        inputs=[gr_session, self.gr_scene_id],
                        outputs=self.outputs_edit_scenes,
                        show_progress_on=[gr_progress]
                    ).then(
                        fn=self._edit_voices,
                        inputs=[gr_session, self.gr_voices_name],
                        outputs=self.outputs_edit_voices,
                        show_progress_on=[gr_progress]
                    ).then(
                        fn=self._edit_images,
                        inputs=[gr_session, self.gr_images_group_id, self.gr_images_id],
                        outputs=self.outputs_edit_images,
                        show_progress_on=[gr_progress]
                    ).then(
                        fn=self._edit_sounds,
                        inputs=[gr_session, self.gr_sounds_id],
                        outputs=self.outputs_edit_sounds,
                        show_progress_on=[gr_progress]
                    )
                )
            ),
            always=True
        ).then(
            fn=None,
            inputs=None,
            outputs=None,
            js='()=>{window.load_vtt();}'
        )
