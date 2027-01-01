# The storyboard and the movie in the interface, beside lib/gradio.py that is the one of the audiobook: what only ebook2videobook has
# goes here, not in gradio.py, so the changes of ebook2audiobook merge in it without conflicts (tools/sync_e2a.py).
# build_interface() makes one StoryInterface, calls its build_*() where its components go, then connect().

import html, urllib.parse

from lib.core import *
from lib.conf_ebook import default_ebook_type
from lib.conf_llm import story_outline_auto
from lib.conf_story import chapter_options, chapter_auto, chapter_volumes
from lib.core_story import create_story, has_drafts, has_movie, movie_shot, change_motion, story_pictures, story_sounds, story_script, story_kept_chapters, story_chapter_titles, story_steps_of, story_voices
from lib.classes.story import Story, sound_fields
from lib.classes.dialogue import Dialogue
from lib.classes.scenes import Scenes
from lib.classes.outline import Outline
from lib.classes.script import Script
from lib.classes.voices import Voices
from lib.classes.pictures import Pictures
from lib.classes.sounds import Sounds
from lib.classes.summaries import Summaries
from lib.classes.movie import Movie

# what the sheets of the storyboard send, in this order: StoryInterface.sheets has the component of each
story_fields = ['name', 'aliases', 'role', 'gender', 'age', 'appearance', 'personality', 'voice', 'narrator', 'keep']
sheet_fields = {
    "movie": ['length', 'narrate', 'narrate_speeches', 'music_style', *(f'{kind}_volume' for kind in sound_fields)],
    "chapter": chapter_options,
    "voice": ['file'],
    "scene": ['title', 'summary', 'weight', 'place', 'look', 'time', 'mood', 'characters', 'staging'],
    "shot": ['keep', 'all', 'kind', 'seconds', 'speaker', 'framing', 'spoken', 'characters', 'action'],
    "character": story_fields,
    "pictures": ['character', 'place', 'shot', 'light', 'motion', 'motion_text'],
    "sounds": [f'{kind}_{field}' for kind in sound_fields for field in ('on', 'text')]
}
# the elem_id of what a chapter has of its own
chapter_option_ids = [f'gr_chapter_{option}' for option in chapter_options]
# the first ones in the lists of the styles
story_styles_first = ['cinematic', '3d', 'cartoon']

# the browser, before and after an event that shows another sheet or this one as the server has it: nothing of the page can be used
# meanwhile (header.js story_wait())
story_wait_js = '(...values)=>{window.story_wait(true); return values;}'
story_ready_js = '()=>{window.story_wait(false);}'
# gradio also sends the box of the speaker when it is left as it was, on the way to another shot: nothing to wait for. The values are
# the session, what the page shows (Panel.page), the box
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

def motion_model_options()->list:
    return [(legends['gr_llm_model'].format(model=motion_models[model]['label'], size=motion_models[model]['size_gb']), name) for name, model in motion_movers.items()]

def movie_sound_options()->list:
    return [(legends[f'gr_movie_sound_{sound}'], sound) for sound in movie_sounds]

def motion_mode_options()->list:
    return [(legends[f'motion_{mode}'], mode) for mode in motion_modes]

def image_style_options()->list:
    names = [*story_styles_first, *(name for name in image_styles if name not in story_styles_first)]
    return [(legends['gr_image_style_auto'], image_style_auto)] + [(legends['gr_image_style'].format(style=legends[f'image_style_{name}']), name) for name in names]

def music_style_options()->list:
    return [(legends[f'music_style_{name}'], style) for name, style in music_styles.items()]

def movie_music_options()->list:
    # automatic: the LLM picks the one that suits the book
    return [(legends['motion_auto'], chapter_auto), *music_style_options()]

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
            formats = [name for name in video_formats if name in output_formats]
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

def _update_gr_motion_model(session_id:str)->dict:
    session = context.get_session(session_id)
    if session and session.get('id', False):
        if session.get('motion_model') not in motion_movers:
            session['motion_model'] = default_motion_model
        # the characters who speak have one model only
        return gr.update(choices=motion_model_options(), value=session['motion_model'], interactive=True, visible=has_movie(session) and session['movie_motion'] == 'all')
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
    return gr.update(visible=model != image_model_none), gr.update(visible=model != image_model_none), _update_gr_movie_motion(session_id), _update_gr_motion_model(session_id), _update_gr_movie_sound(session_id)

def _change_gr_movie_size(session_id:str, size:str)->tuple:
    _change_option(session_id, 'movie_size', size if size in [movie_size_none, *movie_sizes] else default_movie_size)
    return _update_gr_movie_motion(session_id), _update_gr_motion_model(session_id), _update_gr_movie_sound(session_id)

def _change_gr_movie_motion(session_id:str, motion:str)->dict:
    _change_option(session_id, 'movie_motion', motion if motion in movie_motions else default_movie_motion)
    return _update_gr_motion_model(session_id)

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

######## the storyboard: one page, its steps fill it one after the other

def _next_step(session:dict, story:Story)->str:
    # what 🡆 does next, with the steps before it: the script and the voices, the looks, then the pictures and the sounds of a scene as a sample.
    # None left: the audiobook
    steps = story_steps_of(session, story)
    done = story_steps.index(session['story_done'])
    return next((step for step in ('voices', 'looks', steps[-1]) if step in steps and story_steps.index(step) > done), '')

def _steps_to_do(session_id:str)->list:
    # story_step and what goes with it, for create_story(). Anything can be corrected at any time: the steps done before may have something to do
    session = context.get_session(session_id)
    steps, step = story_steps_of(session), session['story_step']
    is_done = lambda name: story_steps.index(name) <= story_steps.index(session['story_done'])
    if session['story_again'] and step in (*story_image_steps, story_sound_step):
        # ⇄ of one of them
        return [step]
    if step in story_first_steps or session['story_again']:
        # read again: other scenes have no shots yet, somebody new has no voice
        found = [step] if step in ('outline', 'scenes') else [step, 'outline']
        return found + [name for name in ('scenes', 'voices') if name not in found and is_done(name)]
    last = step or steps[-1]
    found = ['outline'] if has_drafts(session_id, 'outline') else []
    if found or not is_done('scenes') or has_drafts(session_id, 'scenes'):
        found.append('scenes')
    # the shots are drawn with the looks they need
    return found + [name for name in steps[steps.index('voices'):steps.index(last) + 1] if name != 'looks' or last == 'looks']

def _create_story(session_id:str, steps:list)->tuple:
    # these steps, then edit_story() shows the storyboard (status EDIT)
    session = context.get_session(session_id)
    error = create_story(session_id, steps)
    if error is None:
        return gr.update(value=''), True
    if session and session.get('id', False) and session['status'] != status_tags['DISCONNECTED']:
        session['status'] = status_tags['END']
    show_alert(session_id, {'type': 'warning', 'msg': error})
    return gr.update(value=error), False

def _change_gr_story_event(session_id:str)->tuple:
    # the storyboard was left for a step, or after the last one for the audiobook. The task holds the session, see _change_gr_blocks_event()
    context_tracker.begin_task(session_id)
    try:
        session = context.get_session(session_id)
        if session and session.get('id', False):
            # without a step: the pictures and the sounds nobody asked for yet, the storyboard is not shown again
            progress, is_done = _create_story(session_id, _steps_to_do(session_id))
            if session['story_step'] or not is_done:
                return progress, is_done
            session['story_page'] = session['story_done'] = ''
        return finalize_audiobook(session_id)
    finally:
        context_tracker.end_task(session_id)

def _load_story(session_id:str)->Story|None:
    # the story of the page, None when it is not shown (another tab, session gone)
    session = context.get_session(session_id)
    if not (session and session.get('id', False) and session['status'] == status_tags['EDIT'] and session['story_page']):
        return None
    story = Story(session['story_json'], '')
    story.load()
    return story

def _sheets(values:tuple)->dict:
    # {name of a sheet: {field: its value}} of what the browser sends
    values = iter(values)
    return {name: {field: next(values) for field in fields} for name, fields in sheet_fields.items()}

def _plain(text:str|None)->str:
    return ' '.join((text or '').split())

def _style_value(style:str)->str:
    # its value in the lists of the styles: its name, or the words of the user
    return next((name for name, words in image_styles.items() if words == style), style or image_style_auto)

def _show_chapter_options(session:dict, story:Story, chapter:int)->list:
    # what a chapter has of its own, the first choice of each list is what the movie has: on the main page, or for the music and the volumes
    # above the chapters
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
    for option in chapter_options:
        choices, value, is_used, text = settings[option]
        own = story.option(chapter, option)
        own = chapter_auto if own == '' else _style_value(own) if option == 'image_style' else own
        name_of = lambda value: next((label for label, name in choices if name == value), legends['gr_story_music_auto'] if value == chapter_auto else text.format(value=value, style=value))
        if option.endswith('_volume') and own not in (chapter_auto, *chapter_volumes):
            choices = sorted([*choices, (name_of(own), own)], key=lambda choice: choice[1])
        updates.append(gr.update(
            choices=[(legends['gr_story_auto'].format(value=name_of(value)), chapter_auto), *(choice for choice in choices if choice[1] != chapter_auto)],
            value=own, visible=is_used
        ))
    return updates

def _scene_numbers(scenes:list, chapters:list)->dict:
    # {id: "2.3"}, the third scene of the second chapter of the movie. scenes: all the ones of these chapters, also left out
    numbers, found = Counter(), {}
    for scene in scenes:
        numbers[scene['chapter']] += 1
        found[scene['id']] = f"{chapters.index(scene['chapter']) + 1}.{numbers[scene['chapter']]}"
    return found

def _shot_script(story:Story, shot:dict)->str:
    # a shot as the script has it: what we see, then a line for each voice we hear
    silence = story.silence(shot)
    seconds = silence if silence is not None else Scenes.seconds(' '.join(shot['sentences']))
    lines = [': '.join(value for value in (f"{'🎬 ' if silence is not None else ''}{Script.framing(shot)}, {max(1, round(seconds))} s", Script.seen(shot)) if value)]
    for speaker, words in Script.voices(shot):
        name = Script.name(speaker)
        lines.append((f'({name})' if shot['kind'] == 'thought' and speaker else f'{name}:') + f' {words if len(words) <= 160 else words[:160] + "…"}')
    return '\n'.join(lines)

class Panel:
    # The storyboard as the page shows it: the whole movie on top, the list of its chapters, and the panel of one of them, with all it has.
    # Its characters, its scenes and the shots of one, a list of each and the sheet of the selected one. What a step not done yet makes is
    # not there. page: what is selected, {"chapter", "character" (its id, or voice:<name> for who speaks without a sheet), "scene", "shot",
    # "name", "place", "speaker"}: every event sends it with the sheets, what they say never goes to other ones. The last three are what the
    # sheets had when they were shown
    voice_of = 'voice:'

    def __init__(self, session_id:str, story:Story, page:dict)->None:
        self.session_id = session_id
        self.session = context.get_session(session_id)
        self.story = story
        self.page = dict(page)
        # the minutes typed, not used yet
        self.length = None
        self.chapters = story_kept_chapters(session_id)
        self.chapter = page.get('chapter') if page.get('chapter') in self.chapters else self.chapters[0] if self.chapters else 0
        # not again for each part of the page
        self.steps = story_steps_of(self.session, story)

    def is_done(self, step:str)->bool:
        return step in self.steps and story_steps.index(step) <= story_steps.index(self.session['story_done'])

    ######## what is selected

    def outline(self)->Outline:
        return Outline(self.story, self.chapters)

    def scenes(self)->list:
        return [scene for scene in self.story.data['scenes'] if scene['chapter'] == self.chapter]

    def scene(self)->dict|None:
        # the first one by default
        scenes = self.scenes()
        return next((scene for scene in scenes if scene['id'] == self.page.get('scene')), scenes[0] if scenes else None)

    def shot(self)->dict|None:
        # the first one of the movie by default
        scene = self.scene()
        if scene is None:
            return None
        return next((shot for shot in scene['shots'] if shot['id'] == self.page.get('shot')), next(iter(Story.shown(scene)), scene['shots'][0]))

    def place(self, name:str)->dict|None:
        return next((place for place in self.story.data['places'] if place['name'] == name), None)

    def characters(self)->list:
        # who speaks or is seen in this chapter, and who is in none of them, somebody just added for example
        there = {number: {line['speaker'] for line in self.story.data['dialogue'] if line['chapter'] == number} for number in self.chapters}
        for scene in self.story.data['scenes']:
            if scene['chapter'] in there:
                there[scene['chapter']].update(scene['characters'], *([shot['speaker'], *shot['characters']] for shot in scene['shots']))
        somewhere = set().union(*there.values())
        return [c for c in self.story.data['characters'] if c['name'] in there.get(self.chapter, ()) or c['name'] not in somewhere]

    def voices(self)->Voices|None:
        return story_voices(self.session_id, self.story) if self.is_done('voices') else None

    def voice(self, voices:Voices|None)->dict|None:
        # the voice of who is selected, None when he or she has none. The character telling the story is the off voice
        who = self.page.get('character') or ''
        if voices is None:
            return None
        if who.startswith(self.voice_of):
            return voices.entry(who.removeprefix(self.voice_of))
        character = next((c for c in self.story.data['characters'] if c['id'] == who), None)
        return voices.entry('' if character is voices.teller else character['name']) if character is not None else None

    def drawn(self, pictures:Pictures, kind:str)->tuple:
        # (the character, the place or the shot shown, the same as this chapter draws it). None: there is none, or the movie does not draw it
        if kind == 'shot':
            shot = self.shot()
            return shot, shot if shot is not None and shot['id'] in pictures.scene_of else None
        item = self.place(self.page.get('place')) if kind == 'place' else next((c for c in self.story.data['characters'] if c['id'] == self.page.get('character')), None)
        sheet = (pictures.places if kind == 'place' else pictures.characters).get(item['name']) if item is not None else None
        return item, pictures.in_style(kind, sheet, self.story.option(self.chapter, 'image_style') or pictures.style) if sheet is not None else None

    ######## what the page says, into the story

    def collect(self, action:str, sheets:dict)->None:
        # Raises ValueError when a sheet cannot be saved (no name, a name twice, words nobody says): then nothing of the page is
        data = self.story.data
        movie = sheets['movie']
        self.length = movie['length']
        if self.is_done('voices'):
            data.update({"narrate": bool(movie['narrate']), "narrate_speeches": bool(movie['narrate_speeches'])})
        if self.is_done(story_sound_step):
            data['music_style'] = Story.music_style(movie['music_style']) if _plain(movie['music_style']) else data['music_style']
            for kind in sound_fields:
                if movie[f'{kind}_volume'] is not None:
                    data[f'{kind}_volume'] = min(max(round(movie[f'{kind}_volume']), 0), sound_volume_max)
        for option, value in sheets['chapter'].items() if self.chapter else ():
            if option.endswith('_volume'):
                # picked or typed
                digits = re.search(r'\d+', str(value))
                value = min(int(digits[0]), sound_volume_max) if digits else chapter_auto
            self.story.set_option(self.chapter, option, value)
        self._collect_voice(sheets['voice']['file'])
        # the scene before the character: its sheet has the names from before
        self._collect_scene(action, sheets['scene'], sheets['shot'])
        if action != 'remove':
            # one that cannot be saved can go too
            self._collect_character(sheets['character'])
        # last, a corrected text is the one of the sheet as it is now: the LLM writes it again when the sheet changes, or when it is emptied
        self._collect_pictures(sheets['pictures'])
        self._collect_sounds(sheets['sounds'])

    def _collect_voice(self, file:str|None)->None:
        voices = self.voices()
        entry = self.voice(voices)
        file = file or ''
        if entry is not None and file != entry['file'] and (not file or voices.path(file) is not None):
            # picked by hand
            entry.update({"file": file, "locked": True})

    def _collect_character(self, sheet:dict)->None:
        characters = [dict(c) for c in self.story.data['characters']]
        idx = next((i for i, c in enumerate(characters) if c['id'] == self.page.get('character')), None)
        if idx is None:
            return
        old = characters[idx]
        new = Story.character({**old, **sheet})
        if any(new[field] != old[field] for field in story_fields if field != 'keep'):
            # corrected by hand: the LLM must not write it again
            new['locked'] = True
        if new == old:
            return
        characters[idx] = new
        if new['narrator'] and not old['narrator']:
            # one narrator only, the last one ticked
            for i, character in enumerate(characters):
                character['narrator'] = i == idx
        Story.check(characters)
        self.story.data['characters'] = characters
        if new['name'] != old['name']:
            self.story.rename({old['name']: new['name']})

    def _speaker(self, name:str|None)->str:
        # picked, or typed: the name of a new character too
        name = _plain(name)
        name = {'—': '', legends['story_somebody']: story_somebody}.get(name, name)
        if name in ('', story_somebody):
            return name
        character = Story._find(name, self.story.data['characters'])
        if character is None:
            character = Story.character({'name': name, 'locked': True})
            self.story.data['characters'].append(character)
        return character['name']

    def _collect_scene(self, action:str, sheet:dict, shot_sheet:dict)->None:
        # action speaker: it was just picked, so it tells whether somebody speaks, else the kind does. The other list still has its old
        # value: gradio sends this event twice, the second one before the page shows the answer of the first. It also sends the box of the
        # speaker when it is left as it was
        data = self.story.data
        idx = next((i for i, scene in enumerate(data['scenes']) if scene['id'] == self.page.get('scene')), None)
        if idx is None:
            return
        old, sheet, fields = data['scenes'][idx], dict(sheet), dict(shot_sheet)
        look = _plain(sheet.pop('look'))
        # the character of the page may have another name since: the second one of an event sent twice
        named = next((c['name'] for c in data['characters'] if c['id'] == self.page.get('character')), None)
        names_of = lambda names: [named if named and name == self.page.get('name') else name for name in names or []]
        for values in (sheet, fields):
            values['characters'] = names_of(values['characters'])
        shot_id = self.page.get('shot')
        old_shot = next((shot for shot in old['shots'] if shot['id'] == shot_id), None)
        is_kept, is_all = bool(fields.pop('keep')), bool(fields.pop('all'))
        speaker = self._speaker(*names_of([fields['speaker'] or ''])) if old_shot is not None else ''
        action = 'save' if action == 'speaker' and speaker == (self.page.get('speaker') or '') else action
        # the same person found under two names: all the lines
        line_id = Dialogue(self.story).line_of(shot_id) if action == 'speaker' and is_all and old_shot is not None and old_shot['speaker'] not in ('', story_somebody, speaker) else None
        fields['speaker'] = speaker if line_id is None else old_shot['speaker']
        new = Story.scene({**old, **sheet, "weight": sheet['weight'] or old['weight']}, data['characters'])
        plain = lambda shot: {field: value for field, value in shot.items() if field != 'keep'}
        if old_shot is not None:
            if action == 'speaker':
                fields['kind'] = 'narration' if not fields['speaker'] else 'speech' if fields['kind'] in ('narration', 'prompt') else fields['kind']
            if old_shot['kind'] != 'prompt':
                # just made one: as long as its text asks for
                fields['seconds'] = None
            if fields['action']:
                # the user told what it shows
                fields['draft'] = False
            new['shots'] = [Story.shot({**shot, **fields}, data['characters']) if shot['id'] == shot_id else shot for shot in new['shots']]
            if action == 'keep' and is_kept != Story.is_shown(old, old_shot):
                shown = [shot['id'] for shot in Story.shown(old) if shot['id'] != shot_id] + ([shot_id] if is_kept else [])
                if not shown:
                    error = legends['error_scenes_last_shot']
                    raise ValueError(error)
                Outline.pick(new, shown)
        places = {Story.key(place['name']): place for place in data['places']}
        place = places.get(Story.key(new['place']))
        place_key = Story.key(self.page.get('place') or '')
        if place is not None:
            new['place'] = place['name']
        # a shot left out does not lock the sheet of its scene, "outline_locked" keeps this choice
        changed = any(new[field] != old[field] for field in new if field not in ('locked', 'outline', 'outline_locked', 'shots')) or [plain(shot) for shot in new['shots']] != [plain(shot) for shot in old['shots']]
        if place is not None and Story.key(place['name']) == place_key and look != place['look']:
            # the look of the place, the same for every scene there. With another place picked, the look on the page is not the one of that place
            place.update({"look": look, "locked": True})
            changed = True
        elif place is None and new['place']:
            # a new place: the look typed with it, not the one of the place before
            typed = look if place_key not in places or look != places[place_key]['look'] else ''
            data['places'].append(Story.place({"name": new['place'], "look": typed, "locked": bool(typed)}))
        if changed:
            new['locked'] = True
        data['scenes'][idx] = new
        speech = lambda shots: next(((shot['speaker'], shot['spoken']) for shot in shots if shot['id'] == shot_id), ('', ''))
        if line_id is not None:
            Dialogue(self.story).set_speaker(line_id, speaker, True)
        elif speech(new['shots']) != speech(old['shots']):
            # who speaks in this shot is what the dialogue says too: another reading of the shots starts from there
            Dialogue(self.story).follow_shots(data['scenes'], shot_id)

    def _collect_pictures(self, sheet:dict)->None:
        if not self.is_done('looks'):
            return
        pictures = story_pictures(self.session_id, self.story)
        for kind in ('character', 'place', 'shot'):
            item, text = self.drawn(pictures, kind)[1], _plain(sheet[kind])
            if item is not None and (kind != 'shot' or self.is_done('images')) and text != pictures.written(item):
                pictures.correct(kind, item, text)
        shot = self.drawn(pictures, 'shot')[1]
        if shot is None or not self.is_done('images'):
            return
        scene = pictures.scene_of[shot['id']]
        light, motion, motion_text = _plain(sheet['light']), sheet['motion'], _plain(sheet['motion_text'])
        if light != scene.get('light', {}).get('text', ''):
            pictures.correct('light', scene, light)
        field = shot.get('motion') or Story.motion({})
        if pictures.motion_of(scene) != motion_none and motion in motion_modes and (motion, motion_text) != (field['mode'], field['text']):
            shot['motion'] = {**field, "mode": motion}
            if motion_text != field['text']:
                pictures.correct('motion', shot, motion_text)

    def _collect_sounds(self, sheet:dict)->None:
        scene = self.scene()
        if scene is None or not self.is_done(story_sound_step):
            return
        sounds = story_sounds(self.session_id, self.story)
        for kind in sounds.kinds_of(scene) if any(x is scene for x in sounds.scenes) else ():
            sound, is_on, text = scene.get(kind) or Story.sound({}), bool(sheet[f'{kind}_on']), _plain(sheet[f'{kind}_text'])
            if is_on != sound['on']:
                sounds.sound(kind, scene)['on'] = is_on
            if text != sound['text']:
                sounds.correct(kind, scene, text)

    ######## what the user does there

    def change(self, action:str, value:Any)->None:
        # an event of the page, value: of its own field. Raises ValueError when it cannot be
        data, scenes = self.story.data, self.story.data['scenes']
        action, _, kind = action.partition('_')
        if action == 'chapter':
            self.chapter = value if value in self.chapters else self.chapter
            self.page = {}
        elif action in ('character', 'shot'):
            self.page[action] = value
        elif action == 'scene':
            self.page.update(scene=value, shot=None)
        elif action == 'picture':
            # its number in the gallery
            shown = Story.shown(self.scene())
            self.page['shot'] = shown[value]['id'] if value < len(shown) else None
        elif action == 'outline':
            # what the user picks there stays when the length changes, but auto: the length tells it
            scene = self.scene()
            if scene is not None and value == story_outline_auto:
                self.outline().let_go(scene)
            elif scene is not None and value in story_outlines:
                scene.update({"outline": value, "outline_locked": True})
        elif action == 'add':
            names = {Story.key(c['name']) for c in data['characters']}
            name = next(n for n in (legends['story_new_character'] + (f' {i}' if i > 1 else '') for i in range(1, len(names) + 2)) if Story.key(n) not in names)
            character = Story.character({'name': name, 'locked': True})
            data['characters'].append(character)
            self.page['character'] = character['id']
        elif action == 'remove':
            # the next one of this chapter
            ids = [c['id'] for c in self.characters()]
            if self.page.get('character') in ids:
                idx = ids.index(self.page['character'])
                self.story.remove(self.page['character'])
                self.page['character'] = next(iter(ids[idx + 1:] + ids[:idx][::-1]), None)
        elif action == 'voice':
            # another one, the one picked by hand too
            voices = self.voices()
            entry = self.voice(voices)
            if entry is not None:
                voices.cast(entry['name'])
        elif action == 'cut' and kind == 'shot':
            self.page['shot'] = Scenes.cut_shot(scenes, self.page.get('shot'), int(value or 0))
        elif action == 'join' and kind == 'shot':
            speaker_of = lambda shot_id: next((shot['speaker'] for scene in scenes for shot in scene['shots'] if shot['id'] == shot_id), '')
            speaker = speaker_of(self.page.get('shot'))
            self.page['shot'] = Scenes.join_shot(scenes, self.page.get('shot'))
            if speaker and speaker_of(self.page['shot']) != speaker:
                # the narrator reads the words of the second one
                Dialogue(self.story).follow_shots(scenes, self.page['shot'])
        elif action == 'cut':
            self.page['scene'] = Scenes.cut_scene(scenes, self.page.get('shot'))
        elif action == 'join':
            self.page['scene'] = Scenes.join_scene(scenes, self.page.get('scene'))
        elif action == 'prompt':
            Scenes.prompt_scene(scenes, self.page.get('scene'))
        elif action in ('own', 'clear') and kind in sound_fields:
            self._change_own_sound(action, kind, value)
        elif action in ('own', 'clear'):
            self._change_own_picture(action, kind, value)

    def _change_own_picture(self, action:str, kind:str, file:str|None)->None:
        # the picture the user drops on a character, on a place or on a shot (own), or takes off (clear: gradio still sends it)
        pictures = story_pictures(self.session_id, self.story)
        item, drawn = self.drawn(pictures, kind)
        if item is None:
            if file and kind == 'place':
                error = legends['msg_scene_no_place']
                raise ValueError(error)
            return
        if action == 'own' and file:
            # in every style
            pictures.own(item, file)
            if kind != 'shot':
                # the user's from now on: another reading keeps it
                item['locked'] = True
        elif action == 'clear' and (drawn or item).get('picture'):
            # drawn again with the missing ones, another one: with the same seed its file, still in the folder, would come back
            picture = Pictures.picture(drawn or item)
            if picture['file'] and not Pictures.is_own(picture):
                picture['seed'] += 1
            picture.update({"file": '', "model": '', "locked": False})

    def _change_own_sound(self, action:str, kind:str, file:str|None)->None:
        scene = self.scene()
        if scene is None:
            return
        sounds = story_sounds(self.session_id, self.story)
        if action == 'own' and file:
            sounds.own(kind, scene, file)
        elif action == 'clear':
            # like a picture
            sound = sounds.sound(kind, scene)
            if sound['file'] and not Sounds.is_own(sound):
                sound['seed'] += 1
            sound.update({"file": '', "model": '', "locked": False})

    def again(self, action:str)->tuple:
        # (the step, story_again, story_scope) of a ⇄
        if action in ('characters', 'scenes', 'shots'):
            return {'characters': ('characters', True, ''), 'scenes': ('outline', self.chapter, ''), 'shots': ('scenes', self.page.get('scene') or True, '')}[action]
        if action in sound_fields:
            return story_sound_step, True, Sounds.id_of(action, self.scene())
        _, drawn = self.drawn(story_pictures(self.session_id, self.story), action)
        return 'images' if action == 'shot' else 'looks', True, Pictures.id_of(action, drawn)

    def sample(self)->list:
        # the scene 🡆 draws first: the one shown, else the first one of the movie from this chapter on
        scenes = [scene for scene in self.outline().scenes if Story.shown(scene)]
        shown = self.scene()
        after = [scene for scene in scenes if scene is shown] + [scene for scene in scenes if scene['chapter'] >= self.chapter]
        return [scene['id'] for scene in (after or scenes)[:1]]

    ######## what the page shows

    def show(self, is_opened:bool=False)->dict:
        # {elem_id: its update}. is_opened: the page was just opened, with what does not change there
        scene, shot = self.scene(), self.shot()
        people = self._people()
        who = self.page.get('character')
        who = who if who in [value for _, value in people] else next((value for _, value in people if not value.startswith(self.voice_of)), people[0][1] if people else None)
        self.page = {
            "chapter": self.chapter, "character": who, "scene": scene['id'] if scene is not None else None, "shot": shot['id'] if shot is not None else None,
            "name": next((c['name'] for c in self.story.data['characters'] if c['id'] == who), ''), "place": scene['place'] if scene is not None else '', "speaker": shot['speaker'] if shot is not None else ''
        }
        pictures = story_pictures(self.session_id, self.story)
        return {'gr_story_page': json.dumps(self.page), **self._show_movie(pictures), **self._show_character(people, pictures, is_opened), **self._show_scene(pictures), **self._show_shot(pictures)}

    def _show_movie(self, pictures:Pictures)->dict:
        # the whole movie, the list of its chapters, and what the one shown has of its own
        data, outline = self.story.data, self.outline()
        titles = story_chapter_titles(self.session_id)
        told, summary = Summaries.told(self.story, 0), Summaries.told(self.story, self.chapter)
        kinds = story_sounds(self.session_id, self.story).kinds if self.is_done(story_sound_step) else []
        chapters = [(self._labeled(f'{i + 1}. {titles[number]}', [scene for scene in outline.scenes if scene['chapter'] == number]), number) for i, number in enumerate(self.chapters)]
        total = legends['gr_story_movie_total'].format(total=Outline.duration(outline.total()), whole=Outline.duration(outline.total(True)), count=sum(1 for scene in outline.scenes if scene['outline'] != 'leave_out'), scenes=len(outline.scenes))
        step = _next_step(self.session, self.story)
        return {
            'gr_story_summary': gr.update(value=told, visible=bool(told)),
            'gr_outline_length': gr.update(value=data['movie_length'] if self.length is None else self.length, info=legends['gr_outline_length_info'].format(whole=Outline.duration(outline.total(True)))),
            'gr_accordion_movie': gr.update(label=f"{legends['gr_story_movie']}: {total}"),
            'gr_row_voices_narrate': gr.update(visible=self.is_done('voices')), 'gr_voices_narrate': gr.update(value=data['narrate']), 'gr_voices_asides': gr.update(value=data['narrate_speeches'], interactive=data['narrate']),
            'gr_row_sounds_movie': gr.update(visible=bool(kinds)), 'gr_sounds_style': gr.update(value=data['music_style'] or chapter_auto, visible='music' in kinds),
            **{f'gr_sounds_{kind}_volume': gr.update(value=data[f'{kind}_volume'], visible=kind in kinds) for kind in sound_fields},
            'gr_story_chapter': gr.update(choices=chapters, value=self.chapter or None),
            'gr_story_script_btn': gr.update(visible=self.is_done('scenes')),
            'gr_chapter_summary': gr.update(value=summary, visible=bool(summary)),
            'gr_chapter_make_btn': gr.update(visible=self.is_done('images')),
            **dict(zip(chapter_option_ids, _show_chapter_options(self.session, self.story, self.chapter))),
            'gr_story_next': gr.update(value=legends[f"gr_story_next_{step or ('movie' if has_movie(self.session) else 'audiobook')}"])
        }

    def _labeled(self, name:str, scenes:list)->str:
        # with how long these scenes are in the movie, and how many of their pictures are drawn
        shown = [shot for scene in scenes for shot in Story.shown(scene)]
        outline = Outline(self.story, [])
        length = legends['outline_leave_out'] if scenes and not shown else Outline.duration(sum(outline.seconds(scene) for scene in scenes))
        drawn = f", 🖼 {sum(1 for shot in shown if (shot.get('picture') or {}).get('file'))}/{len(shown)}" if shown and self.is_done('images') else ''
        return f'{name} ({length}{drawn})'

    def _people(self)->list:
        # the list of the characters, the off voice and somebody without a name when they speak
        people = [(('' if c['keep'] else '✖ ') + ('🔒 ' if c['locked'] else '') + c['name'] + (f" ({c['mentions']})" if c['mentions'] else ''), c['id']) for c in self.characters()]
        voices = self.voices()
        if voices is not None:
            names = [speaker['name'] for speaker in voices.speakers([self.chapter]) if voices.entry(speaker['name']) is not None]
            people = ([(legends['story_off_voice'], self.voice_of)] if '' in names and voices.teller is None else []) + people
            people += [(legends['story_somebody'], f'{self.voice_of}{story_somebody}')] if story_somebody in names else []
        return people

    def _show_picture(self, pictures:Pictures, kind:str, elem_id:str, own:str)->dict:
        # the picture of the character, of the place or of the shot, what the image model reads of it and its ⇄. own: its label while the movie
        # has only the ones of the user
        item, drawn = self.drawn(pictures, kind)
        is_done = drawn is not None and self.is_done('images' if kind == 'shot' else 'looks')
        picture = (drawn or item or {}).get('picture') or Story.picture({})
        mark = '🔒 ' if picture['file'] and picture['locked'] else '⇄ ' if is_done and not pictures.is_done(kind, drawn) else ''
        return {
            elem_id: gr.update(value=pictures.path(picture['file']) if picture['file'] else None, label=mark + (legends['gr_images_picture'] if is_done else own)),
            f'gr_row{elem_id[2:]}_text': gr.update(visible=is_done),
            f'{elem_id}_text': gr.update(value=pictures.written(drawn) if is_done else '')
        }

    def _show_character(self, people:list, pictures:Pictures, is_opened:bool)->dict:
        character = next((c for c in self.story.data['characters'] if c['id'] == self.page['character']), None)
        voices = self.voices()
        entry = self.voice(voices)
        lines = []
        if entry is not None:
            # in this chapter first
            lines = next((speaker['lines'] for chapters in ([self.chapter], self.chapters) for speaker in voices.speakers(chapters) if speaker['name'] == entry['name'] and speaker['lines']), [])
        shown = {
            'gr_story_list': gr.update(choices=people, value=self.page['character']),
            'gr_column_story_sheet': gr.update(visible=character is not None),
            'gr_story_del_btn': gr.update(interactive=character is not None),
            **self._show_picture(pictures, 'character', 'gr_story_picture', legends['gr_story_picture']),
            'gr_column_voices_sheet': gr.update(visible=entry is not None),
            'gr_voices_file': gr.update(value=entry['file'] if entry is not None else None, label=('🔒 ' if entry is not None and entry['locked'] else '') + legends['gr_voices_file']),
            'gr_voices_player': gr.update(value=voices.path(entry['file']) if entry is not None and entry['file'] else None),
            'gr_voices_lines': gr.update(value='\n'.join(lines[:8]))
        }
        if is_opened and voices is not None:
            # thousands of them: sent once
            shown['gr_voices_file']['choices'] = [('—', '')] + voices.choices()
        for field in story_fields if character is not None else ():
            shown[f'gr_story_{field}'] = gr.update(value=', '.join(character[field]) if field == 'aliases' else character[field])
        return shown

    def _show_scene(self, pictures:Pictures)->dict:
        scenes, scene, outline = self.scenes(), self.scene(), self.outline()
        shown = {'gr_column_scene_sheet': gr.update(visible=scene is not None), 'gr_accordion_shots': gr.update(visible=scene is not None), **self._show_picture(pictures, 'place', 'gr_scene_picture', legends['gr_scene_picture'])}
        if scene is None:
            return {**shown, 'gr_scene_list': gr.update(choices=[], value=None)}
        numbers = _scene_numbers(outline.scenes, self.chapters)
        marks = {'keep': '✔', 'shorten': '✂', 'leave_out': '✖'}
        # 🔒: what its ⇄ keeps
        choices = [(self._labeled(f"{marks[x['outline']]} {'🔒 ' if x['outline_locked'] or x['locked'] else ''}{numbers[x['id']]} {x['title'] or x['place']}", [x]), x['id']) for x in scenes]
        choice = lambda value: legends[f'outline_{value}']
        place = self.place(scene['place'])
        there = [numbers[x['id']] for x in outline.scenes if x['place'] == scene['place']]
        look = gr.update(value='', info='') if place is None else gr.update(value=place['look'], info=legends['gr_scene_look_info'].format(count=len(there), scenes=', '.join(there[:12]) + (', …' if len(there) > 12 else '')))
        shown.update({
            'gr_scene_list': gr.update(choices=choices, value=scene['id']),
            'gr_outline_choice': gr.update(choices=[(legends['gr_story_auto'].format(value=choice(outline.auto(scene))), story_outline_auto), *((choice(value), value) for value in story_outlines)], value=scene['outline'] if scene['outline_locked'] else story_outline_auto),
            'gr_scene_place': gr.update(choices=[place['name'] for place in self.story.data['places']], value=scene['place']), 'gr_scene_look': look,
            'gr_scene_characters': gr.update(choices=self._names(), value=scene['characters']), 'gr_scene_weight': gr.update(value=scene['weight'] or None),
            **{f'gr_scene_{field}': gr.update(value=scene[field]) for field in ('title', 'summary', 'time', 'mood', 'staging')},
            'gr_scene_light': gr.update(value=scene.get('light', {}).get('text', ''), visible=self.is_done('images')),
            'gr_scene_again_btn': gr.update(visible=self.is_done('scenes'))
        })
        sounds = story_sounds(self.session_id, self.story) if self.is_done(story_sound_step) else None
        kinds = sounds.kinds_of(scene) if sounds is not None and Story.shown(scene) else []
        for kind in sound_fields:
            sound = scene.get(kind) or Story.sound({})
            mark = '🔒 ' if sound['file'] and sound['locked'] else '⇄ ' if kind in kinds and sounds.todo(Sounds.id_of(kind, scene)) else ''
            shown.update({
                f'gr_column_sounds_{kind}': gr.update(visible=kind in kinds), f'gr_sounds_{kind}_on': gr.update(value=sound['on']), f'gr_sounds_{kind}_text': gr.update(value=sound['text']),
                f'gr_sounds_{kind}_player': gr.update(value=sounds.path(sound['file']) if kind in kinds and sound['file'] else None, label=mark + legends['gr_sounds_player'])
            })
        return shown

    def _names(self)->list:
        return [(('' if c['keep'] else '✖ ') + c['name'], c['name']) for c in self.story.data['characters']]

    def _show_shot(self, pictures:Pictures)->dict:
        scene, shot = self.scene(), self.shot()
        if shot is None:
            return {'gr_shot_list': gr.update(choices=[], value=None)}
        order = {x['id']: i + 1 for i, x in enumerate(Story.shown(scene))}
        gallery = [(pictures.thumbnail(x), ('🔒 ' if (x.get('picture') or {}).get('locked') else '' if pictures.is_done('shot', x) else '⇄ ') + f"{order[x['id']]}. {' '.join(x['sentences'])[:40]}") for x in Story.shown(scene)] if self.is_done('images') else []
        is_named = shot['speaker'] not in ('', story_somebody)
        motion = shot.get('motion') or Story.motion({})
        is_moving = self.is_done('images') and shot['id'] in order and pictures.motion_of(scene) != motion_none
        return {
            'gr_shot_gallery': gr.update(value=gallery, selected_index=order[shot['id']] - 1 if gallery and shot['id'] in order else None, visible=bool(gallery)),
            'gr_shot_list': gr.update(choices=[((f"{order[x['id']]}. " if x['id'] in order else '✖ ') + _shot_script(self.story, x), x['id']) for x in scene['shots']], value=shot['id']),
            'gr_shot_sentences': gr.update(choices=[(text, i) for i, text in enumerate(shot['sentences'])], value=None),
            **self._show_picture(pictures, 'shot', 'gr_shot_picture', legends['gr_images_picture']), 'gr_column_shot_picture': gr.update(visible=self.is_done('images')),
            'gr_shot_keep': gr.update(value=shot['id'] in order, info=legends['gr_shot_keep_info'] if shot.get('draft') else ''),
            'gr_shot_kind': gr.update(value=shot['kind']), 'gr_shot_seconds': gr.update(value=shot.get('seconds'), visible=shot['kind'] == 'prompt'), 'gr_shot_framing': gr.update(value=shot['framing']),
            'gr_shot_speaker': gr.update(choices=[('—', '')] + self._names() + [(legends['story_somebody'], story_somebody)], value=shot['speaker']),
            'gr_shot_all': gr.update(value=False, visible=is_named, label=legends['gr_shot_all'].format(name=shot['speaker'])),
            # the text of a prompt is what we see
            'gr_shot_action': gr.update(value=shot['action'], visible=shot['kind'] != 'prompt'), 'gr_shot_spoken': gr.update(value=shot['spoken'], visible=bool(shot['speaker'])),
            'gr_shot_characters': gr.update(choices=self._names(), value=shot['characters']),
            'gr_shot_motion': gr.update(value=motion['mode'], visible=is_moving), 'gr_shot_motion_text': gr.update(value=motion['text'], visible=is_moving and pictures.movement(shot) != 'still')
        }

######## the interface

class StoryInterface:
    # the elem_id of its buttons, a legend tooltip_<elem_id> each
    tooltips_buttons = [
        'gr_movie_edit_save_btn',
        'gr_outline_fit_btn', 'gr_story_upload_btn', 'gr_story_download_btn', 'gr_story_script_btn', 'gr_chapter_make_btn',
        'gr_story_add_btn', 'gr_story_del_btn', 'gr_story_again_btn', 'gr_story_picture_again_btn', 'gr_voice_again_btn',
        'gr_scenes_again_btn', 'gr_scene_cut_btn', 'gr_scene_join_btn', 'gr_scene_prompt_btn', 'gr_scene_again_btn', 'gr_scene_picture_again_btn', *(f'gr_sounds_{kind}_again_btn' for kind in sound_fields),
        'gr_shot_cut_btn', 'gr_shot_join_btn', 'gr_shot_picture_again_btn',
        'gr_story_cancel_btn', 'gr_story_confirm_btn'
    ]
    # what goes back to what it was when the page cannot be saved: the rest of it stays as it is typed
    story_lists = ['gr_story_chapter', 'gr_story_list', 'gr_scene_list', 'gr_outline_choice', 'gr_shot_gallery', 'gr_shot_list', 'gr_shot_keep']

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
            self.gr_motion_model = gr.Dropdown(show_label=False, elem_id='gr_motion_model', choices=motion_model_options(), type='value', value=default_motion_model, visible=default_movie_motion == 'all', interactive=True, scale=1, min_width=130)
            self.gr_movie_sound = gr.Dropdown(show_label=False, elem_id='gr_movie_sound', choices=movie_sound_options(), type='value', value=default_movie_sound, interactive=True, scale=1, min_width=130)
        self.options = [self.gr_story_enabled, self.gr_ebook_type, self.gr_llm_model, self.gr_image_model, self.gr_image_style, self.gr_movie_size, self.gr_movie_motion, self.gr_motion_model, self.gr_movie_sound]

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
        # the storyboard, in the place of the main page: the whole movie on top, then the list of its chapters and the panel of the selected
        # one, with all it has. The steps of core_story.create_story() fill it one after the other, see Panel
        with gr.Group(visible=False, elem_id='gr_group_story', elem_classes='gr-group-main') as self.gr_group_story:
            self.gr_story_markdown = gr.Markdown(elem_id='gr_story_markdown', elem_classes=['gr-markdown'], value='')
            self.gr_story_page = gr.Textbox(elem_id='gr_story_page', visible=False)
            self._build_movie()
            with gr.Row(elem_id='gr_row_story_page'):
                with gr.Column(elem_id='gr_column_story_chapters', elem_classes=['gr-col'], scale=1, min_width=240):
                    self.gr_story_chapter = gr.Radio(label=legends['gr_story_chapter'], elem_id='gr_story_chapter', choices=[], type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_story_files', elem_classes=['gr-story-tools']):
                        self.gr_story_upload_btn = gr.UploadButton('🡅', elem_id='gr_story_upload_btn', elem_classes=['small-btn-blue'], variant='secondary', file_types=['.json', '.zip'], scale=0, min_width=60)
                        self.gr_story_download_btn = self._button('↧', 'gr_story_download_btn', 'blue')
                        self.gr_story_script_btn = self._button('📜', 'gr_story_script_btn', 'blue', visible=False)
                with gr.Column(elem_id='gr_column_story_panel', elem_classes=['gr-col'], scale=4, min_width=300):
                    self._build_chapter()
                    with gr.Accordion(legends['gr_story_list'], open=True, elem_id='gr_accordion_characters', elem_classes=['gr-story-part']) as self.gr_accordion_characters:
                        self._build_characters()
                    with gr.Accordion(legends['gr_scene_list'], open=True, elem_id='gr_accordion_scenes', elem_classes=['gr-story-part']) as self.gr_accordion_scenes:
                        self._build_scenes()
                    with gr.Accordion(legends['gr_shot_list'], open=True, elem_id='gr_accordion_shots', elem_classes=['gr-story-part']) as self.gr_accordion_shots:
                        self._build_shots()
            self.gr_story_next = gr.Markdown(elem_id='gr_story_next', value='')
            with gr.Row(elem_id='gr_row_story_buttons'):
                self.gr_story_cancel_btn = gr.Button('🡄', elem_id='gr_story_cancel_btn', elem_classes=['gr-blocks-buttons'], variant='stop', scale=0, size='md')
                self.gr_story_confirm_btn = gr.Button('🡆', elem_id='gr_story_confirm_btn', elem_classes=['gr-blocks-buttons'], variant='primary', scale=0, size='md')
            # the question before a character is deleted, its ✖ and ✔ click these two
            self.gr_story_modal = gr.HTML(elem_id='gr_story_modal', visible=False)
            self.gr_story_del_cancel_btn = gr.Button(elem_id='gr_story_del_cancel_btn', elem_classes=['hide-elem'], value='🡄', variant='secondary', visible=True, scale=0, size='sm', min_width=0)
            self.gr_story_del_confirm_btn = gr.Button(elem_id='gr_story_del_confirm_btn', elem_classes=['hide-elem'], value='🡆', variant='primary', visible=True, scale=0, size='sm', min_width=0)
        self.gr_story_event = gr.Number(value=0, visible=False, precision=0)
        self.gr_story_file = gr.JSON(elem_id='gr_story_file', visible='hidden')
        self.gr_story_zip = gr.File(elem_id='gr_story_zip', visible='hidden')
        # {name of a sheet: {field: its component}}, see sheet_fields. Not the lists of the chapters, the characters, the scenes and the shots,
        # nor the choice of a scene, only their own event has them: a list of gradio sends its event twice for one pick, and the server refuses
        # the shots of the scene before once the page has the next one
        self.sheets = {
            "movie": {
                "length": self.gr_outline_length, "narrate": self.gr_voices_narrate, "narrate_speeches": self.gr_voices_asides, "music_style": self.gr_sounds_style,
                **{f'{kind}_volume': volume for kind, volume in self.gr_sounds_volumes.items()}
            },
            "chapter": self.gr_chapter_options,
            "voice": {"file": self.gr_voices_file},
            "scene": {
                "title": self.gr_scene_title, "summary": self.gr_scene_summary, "weight": self.gr_scene_weight, "place": self.gr_scene_place, "look": self.gr_scene_look,
                "time": self.gr_scene_time, "mood": self.gr_scene_mood, "characters": self.gr_scene_characters, "staging": self.gr_scene_staging
            },
            "shot": {
                "keep": self.gr_shot_keep, "all": self.gr_shot_all, "kind": self.gr_shot_kind, "seconds": self.gr_shot_seconds, "speaker": self.gr_shot_speaker,
                "framing": self.gr_shot_framing, "spoken": self.gr_shot_spoken, "characters": self.gr_shot_characters, "action": self.gr_shot_action
            },
            "character": {
                "name": self.gr_story_name, "aliases": self.gr_story_aliases, "role": self.gr_story_role, "gender": self.gr_story_gender, "age": self.gr_story_age,
                "appearance": self.gr_story_appearance, "personality": self.gr_story_personality, "voice": self.gr_story_voice, "narrator": self.gr_story_narrator, "keep": self.gr_story_keep
            },
            "pictures": {
                "character": self.gr_pictures['character']['text'], "place": self.gr_pictures['place']['text'], "shot": self.gr_pictures['shot']['text'],
                "light": self.gr_scene_light, "motion": self.gr_shot_motion, "motion_text": self.gr_shot_motion_text
            },
            "sounds": {f'{kind}_{field}': sound[field] for kind, sound in self.gr_sounds.items() for field in ('on', 'text')}
        }

    def _button(self, value:str, elem_id:str, color:str, **options)->gr.Button:
        return gr.Button(value, elem_id=elem_id, elem_classes=[f'small-btn-{color}'], variant='secondary', scale=0, min_width=60, **options)

    def _build_movie(self)->None:
        # what happens in the ebook, then what is for the whole movie
        self.gr_story_summary = gr.Textbox(label=legends['gr_story_summary'], elem_id='gr_story_summary', lines=2, max_lines=10, interactive=False, visible=False)
        with gr.Accordion(legends['gr_story_movie'], open=False, elem_id='gr_accordion_movie', elem_classes=['gr-story-part']) as self.gr_accordion_movie:
            with gr.Row(elem_id='gr_row_outline_length', elem_classes=['gr-story-text']):
                self.gr_outline_length = gr.Number(label=legends['gr_outline_length'], elem_id='gr_outline_length', precision=0, minimum=0, maximum=story_length_max, interactive=True, min_width=200)
                self.gr_outline_fit_btn = self._button('✂', 'gr_outline_fit_btn', 'green')
            with gr.Row(elem_id='gr_row_voices_narrate', visible=False) as self.gr_row_voices_narrate:
                self.gr_voices_narrate = gr.Checkbox(label=legends['gr_voices_narrate'], info=legends['gr_voices_narrate_info'], elem_id='gr_voices_narrate', interactive=True, min_width=260)
                self.gr_voices_asides = gr.Checkbox(label=legends['gr_voices_asides'], info=legends['gr_voices_asides_info'], elem_id='gr_voices_asides', interactive=True, min_width=260)
            with gr.Row(elem_id='gr_row_sounds_movie', visible=False) as self.gr_row_sounds_movie:
                self.gr_sounds_style = gr.Dropdown(label=legends['gr_sounds_style'], info=legends['gr_sounds_style_info'], elem_id='gr_sounds_style', choices=movie_music_options(), allow_custom_value=True, type='value', interactive=True, min_width=240)
                self.gr_sounds_volumes = {kind: gr.Slider(label=legends[f'gr_sounds_{kind}_volume'], elem_id=f'gr_sounds_{kind}_volume', minimum=0, maximum=sound_volume_max, step=5, value=default_sound_volume, interactive=True, min_width=200) for kind in sound_fields}

    def _build_chapter(self)->None:
        # what happens in the chapter, and what it has of its own of the options of the main page
        with gr.Row(elem_id='gr_row_chapter_summary'):
            self.gr_chapter_summary = gr.Textbox(label=legends['gr_chapter_summary'], elem_id='gr_chapter_summary', lines=2, max_lines=8, interactive=False, visible=False)
            self.gr_chapter_make_btn = self._button('🖼', 'gr_chapter_make_btn', 'purple', visible=False)
        with gr.Row(elem_id='gr_row_chapter_options'):
            self.gr_chapter_options = {
                option: gr.Dropdown(show_label=False, elem_id=elem_id, choices=[], allow_custom_value=option not in ('movie_motion', 'movie_sound'), type='value', visible=False, interactive=True, scale=1, min_width=200)
                for option, elem_id in zip(chapter_options, chapter_option_ids)
            }
        # kind -> the picture of the character, of the place and of the shot, and what the image model reads of it
        self.gr_pictures = {}

    def _build_picture(self, kind:str, elem_id:str)->gr.Image:
        image = gr.Image(label=legends['gr_images_picture'], elem_id=elem_id, type='filepath', sources=['upload'], buttons=['download', 'fullscreen'], interactive=True, height=240 if kind == 'shot' else 200, scale=1, min_width=160)
        self.gr_pictures[kind] = {"image": image}
        return image

    def _build_picture_text(self, kind:str)->None:
        elem_id = self.gr_pictures[kind]['image'].elem_id
        with gr.Row(elem_id=f'gr_row{elem_id[2:]}_text', elem_classes=['gr-story-text'], visible=False) as row:
            text = gr.Textbox(label=legends['gr_images_text'], info=legends['gr_images_text_info'], elem_id=f'{elem_id}_text', lines=2, max_lines=6, interactive=True)
            again_btn = self._button('⇄', f'{elem_id}_again_btn', 'purple')
        self.gr_pictures[kind].update({"row": row, "text": text, "again_btn": again_btn})

    def _build_characters(self)->None:
        # who is in this chapter: their list, the sheet of the selected one with his or her picture and voice
        with gr.Row(elem_id='gr_row_story_characters'):
            with gr.Column(elem_id='gr_column_story_list', elem_classes=['gr-col'], scale=1, min_width=240):
                self.gr_story_list = gr.Radio(show_label=False, elem_id='gr_story_list', choices=[], type='value', interactive=True)
                with gr.Row(elem_id='gr_row_story_tools', elem_classes=['gr-story-tools']):
                    self.gr_story_add_btn = self._button('✚', 'gr_story_add_btn', 'green')
                    self.gr_story_del_btn = self._button('🗑', 'gr_story_del_btn', 'red', interactive=False)
                    self.gr_story_again_btn = self._button('⇄', 'gr_story_again_btn', 'purple')
            with gr.Column(elem_id='gr_column_character_sheet', elem_classes=['gr-col'], scale=2, min_width=300):
                with gr.Column(elem_id='gr_column_story_sheet', elem_classes=['gr-col'], min_width=300, visible=False) as self.gr_column_story_sheet:
                    with gr.Row(elem_id='gr_row_story_names'):
                        self.gr_story_name = gr.Textbox(label=legends['gr_story_name'], elem_id='gr_story_name', max_lines=1, interactive=True)
                        self.gr_story_aliases = gr.Textbox(label=legends['gr_story_aliases'], elem_id='gr_story_aliases', max_lines=1, interactive=True)
                    with gr.Row(elem_id='gr_row_story_type'):
                        self.gr_story_role = gr.Dropdown(label=legends['gr_story_role'], elem_id='gr_story_role', choices=self._values('story', story_roles), type='value', interactive=True, min_width=130)
                        self.gr_story_gender = gr.Dropdown(label=legends['gr_story_gender'], elem_id='gr_story_gender', choices=self._values('story', story_genders), type='value', interactive=True, min_width=130)
                        self.gr_story_age = gr.Dropdown(label=legends['gr_story_age'], elem_id='gr_story_age', choices=self._values('story', story_ages), type='value', interactive=True, min_width=130)
                    with gr.Row(elem_id='gr_row_story_look', equal_height=True):
                        self.gr_story_appearance = gr.Textbox(label=legends['gr_story_appearance'], info=legends['gr_story_appearance_info'], elem_id='gr_story_appearance', lines=5, interactive=True, scale=2, min_width=200)
                        self.gr_story_picture = self._build_picture('character', 'gr_story_picture')
                    self._build_picture_text('character')
                    with gr.Row(elem_id='gr_row_story_ways'):
                        self.gr_story_personality = gr.Textbox(label=legends['gr_story_personality'], elem_id='gr_story_personality', lines=2, interactive=True, min_width=200)
                        self.gr_story_voice = gr.Textbox(label=legends['gr_story_voice'], elem_id='gr_story_voice', lines=2, interactive=True, min_width=200)
                    with gr.Row(elem_id='gr_row_story_flags'):
                        self.gr_story_narrator = gr.Checkbox(label=legends['gr_story_narrator'], info=legends['gr_story_narrator_info'], elem_id='gr_story_narrator', interactive=True, min_width=130)
                        self.gr_story_keep = gr.Checkbox(label=legends['gr_story_keep'], info=legends['gr_story_keep_info'], elem_id='gr_story_keep', interactive=True, min_width=130)
                with gr.Column(elem_id='gr_column_voices_sheet', elem_classes=['gr-col'], min_width=300, visible=False) as self.gr_column_voices_sheet:
                    with gr.Row(elem_id='gr_row_voices_file', elem_classes=['gr-story-text']):
                        self.gr_voices_file = gr.Dropdown(label=legends['gr_voices_file'], info=legends['gr_voices_file_info'], elem_id='gr_voices_file', choices=[], type='value', interactive=True)
                        self.gr_voice_again_btn = self._button('⇄', 'gr_voice_again_btn', 'purple')
                    self.gr_voices_player = gr.Audio(label=legends['gr_voices_player'], elem_id='gr_voices_player', type='filepath', interactive=False, buttons=[], waveform_options=gr.WaveformOptions(show_recording_waveform=False))
                    self.gr_voices_lines = gr.Textbox(label=legends['gr_voices_lines'], elem_id='gr_voices_lines', lines=2, max_lines=8, interactive=False)

    def _build_scenes(self)->None:
        # the scenes of this chapter: their list, the sheet of the selected one with its place and its sounds
        with gr.Row(elem_id='gr_row_scenes'):
            with gr.Column(elem_id='gr_column_scene_list', elem_classes=['gr-col'], scale=1, min_width=240):
                self.gr_scene_list = gr.Radio(show_label=False, elem_id='gr_scene_list', choices=[], type='value', interactive=True)
                with gr.Row(elem_id='gr_row_scenes_tools', elem_classes=['gr-story-tools']):
                    self.gr_scenes_again_btn = self._button('⇄', 'gr_scenes_again_btn', 'purple')
            with gr.Column(elem_id='gr_column_scene_sheet', elem_classes=['gr-col'], scale=2, min_width=300, visible=False) as self.gr_column_scene_sheet:
                self.gr_scene_title = gr.Textbox(label=legends['gr_scene_title'], elem_id='gr_scene_title', max_lines=1, interactive=True)
                self.gr_scene_summary = gr.Textbox(label=legends['gr_scene_summary'], elem_id='gr_scene_summary', lines=2, interactive=True)
                self.gr_outline_choice = gr.Radio(label=legends['gr_outline_choice'], info=legends['gr_outline_choice_info'], elem_id='gr_outline_choice', choices=[], type='value', interactive=True)
                self.gr_scene_weight = gr.Dropdown(label=legends['gr_outline_weight'], info=legends['gr_outline_weight_info'], elem_id='gr_scene_weight', choices=self._values('outline', story_weights), type='value', interactive=True)
                # a sheet of its own: all the scenes that happen there have the same one
                with gr.Column(elem_id='gr_column_scene_place', elem_classes=['gr-col'], min_width=200):
                    self.gr_scene_place = gr.Dropdown(label=legends['gr_scene_place'], info=legends['gr_scene_place_info'], elem_id='gr_scene_place', choices=[], allow_custom_value=True, type='value', interactive=True)
                    with gr.Row(elem_id='gr_row_scene_look', equal_height=True):
                        self.gr_scene_look = gr.Textbox(label=legends['gr_scene_look'], elem_id='gr_scene_look', lines=5, interactive=True, scale=2, min_width=200)
                        self.gr_scene_picture = self._build_picture('place', 'gr_scene_picture')
                    self._build_picture_text('place')
                with gr.Row(elem_id='gr_row_scene_time'):
                    self.gr_scene_time = gr.Textbox(label=legends['gr_scene_time'], elem_id='gr_scene_time', max_lines=1, interactive=True)
                    self.gr_scene_mood = gr.Textbox(label=legends['gr_scene_mood'], elem_id='gr_scene_mood', max_lines=1, interactive=True)
                    self.gr_scene_light = gr.Textbox(label=legends['gr_images_light'], elem_id='gr_scene_light', max_lines=1, interactive=True, visible=False)
                # allow_custom_value: the server refuses a name that changed since the page was shown, Panel knows it
                self.gr_scene_characters = gr.Dropdown(label=legends['gr_scene_characters'], elem_id='gr_scene_characters', choices=[], multiselect=True, allow_custom_value=True, type='value', interactive=True)
                self.gr_scene_staging = gr.Textbox(label=legends['gr_scene_staging'], info=legends['gr_scene_staging_info'], elem_id='gr_scene_staging', lines=3, interactive=True)
                with gr.Row(elem_id='gr_row_scene_sounds'):
                    # kind -> its part of the sheet
                    self.gr_sounds = {kind: self._build_sound(kind) for kind in sound_fields}
                with gr.Row(elem_id='gr_row_scene_tools', elem_classes=['gr-story-tools']):
                    self.gr_scene_cut_btn = self._button('✂', 'gr_scene_cut_btn', 'green')
                    self.gr_scene_join_btn = self._button('⤒', 'gr_scene_join_btn', 'orange')
                    self.gr_scene_prompt_btn = self._button('🎬', 'gr_scene_prompt_btn', 'blue')
                    self.gr_scene_again_btn = self._button('⇄', 'gr_scene_again_btn', 'purple', visible=False)

    def _build_sound(self, kind:str)->dict:
        with gr.Column(elem_id=f'gr_column_sounds_{kind}', elem_classes=['gr-col'], min_width=260, visible=False) as group:
            is_on = gr.Checkbox(label=legends[f'gr_sounds_{kind}'], info=legends['gr_sounds_on_info'], elem_id=f'gr_sounds_{kind}_on', value=True, interactive=True)
            with gr.Row(elem_id=f'gr_row_sounds_{kind}', elem_classes=['gr-story-text']):
                text = gr.Textbox(label=legends['gr_sounds_text'], info=legends[f'gr_sounds_{kind}_text_info'], elem_id=f'gr_sounds_{kind}_text', lines=2, interactive=True)
                again_btn = self._button('⇄', f'gr_sounds_{kind}_again_btn', 'purple')
            player = gr.Audio(label=legends['gr_sounds_player'], elem_id=f'gr_sounds_{kind}_player', type='filepath', sources=['upload'], interactive=True, editable=False, buttons=[], waveform_options=gr.WaveformOptions(show_recording_waveform=False))
        return {"group": group, "on": is_on, "text": text, "again_btn": again_btn, "player": player}

    def _build_shots(self)->None:
        # the script of the selected scene, each shot of it opens its sheet: its text, who says it, its picture
        self.gr_shot_gallery = gr.Gallery(show_label=False, elem_id='gr_shot_gallery', columns=6, height='auto', allow_preview=False, object_fit='cover', buttons=[], interactive=False, visible=False)
        with gr.Row(elem_id='gr_row_shots'):
            with gr.Column(elem_id='gr_column_shot_list', elem_classes=['gr-col'], scale=1, min_width=260):
                self.gr_shot_list = gr.Radio(show_label=False, elem_id='gr_shot_list', choices=[], type='value', interactive=True)
            with gr.Column(elem_id='gr_column_shot_sheet', elem_classes=['gr-col'], scale=1, min_width=300):
                # the text of the shot, the selected line is the one ✂ cuts at
                self.gr_shot_sentences = gr.Radio(label=legends['gr_shot_sentences'], elem_id='gr_shot_sentences', choices=[], type='value', interactive=True)
                with gr.Row(elem_id='gr_row_shot_tools', elem_classes=['gr-story-tools']):
                    self.gr_shot_cut_btn = self._button('✂', 'gr_shot_cut_btn', 'green')
                    self.gr_shot_join_btn = self._button('⤒', 'gr_shot_join_btn', 'orange')
                    self.gr_shot_keep = gr.Checkbox(label=legends['gr_shot_keep'], elem_id='gr_shot_keep', interactive=True, min_width=130)
                self.gr_shot_speaker = gr.Dropdown(label=legends['gr_shot_speaker'], info=legends['gr_shot_speaker_info'], elem_id='gr_shot_speaker', choices=[], allow_custom_value=True, type='value', interactive=True)
                self.gr_shot_all = gr.Checkbox(label=legends['gr_shot_all'].format(name=''), info=legends['gr_shot_all_info'], elem_id='gr_shot_all', visible=False, interactive=True)
                with gr.Row(elem_id='gr_row_shot_type'):
                    self.gr_shot_kind = gr.Dropdown(label=legends['gr_shot_kind'], elem_id='gr_shot_kind', choices=self._values('story', story_kinds), type='value', interactive=True, min_width=130)
                    self.gr_shot_seconds = gr.Number(label=legends['gr_shot_seconds'], elem_id='gr_shot_seconds', step=0.5, visible=False, interactive=True, min_width=130)
                    self.gr_shot_framing = gr.Dropdown(label=legends['gr_shot_framing'], elem_id='gr_shot_framing', choices=self._values('story', story_framings), type='value', interactive=True, min_width=130)
                self.gr_shot_spoken = gr.Textbox(label=legends['gr_shot_spoken'], elem_id='gr_shot_spoken', max_lines=1, interactive=True)
                self.gr_shot_characters = gr.Dropdown(label=legends['gr_shot_characters'], elem_id='gr_shot_characters', choices=[], multiselect=True, allow_custom_value=True, type='value', interactive=True)
                self.gr_shot_action = gr.Textbox(label=legends['gr_shot_action'], elem_id='gr_shot_action', lines=2, interactive=True)
                with gr.Column(elem_id='gr_column_shot_picture', elem_classes=['gr-col'], min_width=300, visible=False) as self.gr_column_shot_picture:
                    self.gr_shot_picture = self._build_picture('shot', 'gr_shot_picture')
                    self._build_picture_text('shot')
                    self.gr_shot_motion = gr.Dropdown(label=legends['gr_images_motion'], elem_id='gr_shot_motion', choices=motion_mode_options(), type='value', value=motion_modes[0], interactive=True)
                    self.gr_shot_motion_text = gr.Textbox(label=legends['gr_images_motion_text'], info=legends['gr_images_motion_text_info'], elem_id='gr_shot_motion_text', lines=2, interactive=True)

    @staticmethod
    def _values(prefix:str, values:list)->list:
        return [(legends[f'{prefix}_{value}'], value) for value in values]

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
            self.gr_motion_model: _update_gr_motion_model(session_id),
            self.gr_movie_sound: _update_gr_movie_sound(session_id)
        }

    def update_output_format(self, session_id:str)->dict:
        # the list of the output formats is one of gradio.py: with the storyboard, only the ones that carry video
        return _update_gr_output_format_list(session_id)

    def _labels(self)->list:
        # [(component, its update)] in the language of the user
        text = lambda name: gr.update(label=legends[name])
        told = lambda name, **options: gr.update(label=legends[name], info=legends[f'{name}_info'], **options)
        return [
            (self.gr_story_summary, text('gr_story_summary')), (self.gr_accordion_movie, text('gr_story_movie')), (self.gr_outline_length, text('gr_outline_length')),
            (self.gr_voices_narrate, told('gr_voices_narrate')), (self.gr_voices_asides, told('gr_voices_asides')),
            (self.gr_sounds_style, told('gr_sounds_style', choices=movie_music_options())), *((volume, text(f'gr_sounds_{kind}_volume')) for kind, volume in self.gr_sounds_volumes.items()),
            (self.gr_story_chapter, text('gr_story_chapter')), (self.gr_chapter_summary, text('gr_chapter_summary')),
            (self.gr_accordion_characters, text('gr_story_list')), (self.gr_accordion_scenes, text('gr_scene_list')), (self.gr_accordion_shots, text('gr_shot_list')),
            (self.gr_story_name, text('gr_story_name')), (self.gr_story_aliases, text('gr_story_aliases')),
            *((component, gr.update(label=legends[component.elem_id], choices=self._values('story', values))) for component, values in ((self.gr_story_role, story_roles), (self.gr_story_gender, story_genders), (self.gr_story_age, story_ages), (self.gr_shot_kind, story_kinds), (self.gr_shot_framing, story_framings))),
            (self.gr_story_appearance, told('gr_story_appearance')), (self.gr_story_personality, text('gr_story_personality')), (self.gr_story_voice, text('gr_story_voice')),
            (self.gr_story_narrator, told('gr_story_narrator')), (self.gr_story_keep, told('gr_story_keep')),
            (self.gr_voices_file, told('gr_voices_file')), (self.gr_voices_player, text('gr_voices_player')), (self.gr_voices_lines, text('gr_voices_lines')),
            (self.gr_scene_title, text('gr_scene_title')), (self.gr_scene_summary, text('gr_scene_summary')), (self.gr_outline_choice, told('gr_outline_choice')),
            (self.gr_scene_weight, told('gr_outline_weight', choices=self._values('outline', story_weights))), (self.gr_scene_place, told('gr_scene_place')), (self.gr_scene_look, text('gr_scene_look')),
            (self.gr_scene_time, text('gr_scene_time')), (self.gr_scene_mood, text('gr_scene_mood')), (self.gr_scene_characters, text('gr_scene_characters')),
            (self.gr_scene_staging, told('gr_scene_staging')), (self.gr_scene_light, text('gr_images_light')),
            *((sound['on'], gr.update(label=legends[f'gr_sounds_{kind}'], info=legends['gr_sounds_on_info'])) for kind, sound in self.gr_sounds.items()),
            *((sound['text'], gr.update(label=legends['gr_sounds_text'], info=legends[f'gr_sounds_{kind}_text_info'])) for kind, sound in self.gr_sounds.items()),
            *((sound['player'], text('gr_sounds_player')) for sound in self.gr_sounds.values()),
            *((picture['image'], text('gr_images_picture')) for picture in self.gr_pictures.values()), *((picture['text'], told('gr_images_text')) for picture in self.gr_pictures.values()),
            (self.gr_shot_sentences, text('gr_shot_sentences')), (self.gr_shot_keep, text('gr_shot_keep')), (self.gr_shot_speaker, told('gr_shot_speaker')), (self.gr_shot_all, gr.update(info=legends['gr_shot_all_info'])),
            (self.gr_shot_seconds, text('gr_shot_seconds')), (self.gr_shot_spoken, text('gr_shot_spoken')), (self.gr_shot_characters, text('gr_shot_characters')), (self.gr_shot_action, text('gr_shot_action')),
            (self.gr_shot_motion, gr.update(label=legends['gr_images_motion'], choices=motion_mode_options())), (self.gr_shot_motion_text, told('gr_images_motion_text'))
        ]

    @property
    def labeled(self)->list:
        # the components of update_labels()
        return [component for component, _ in self._labels()]

    def update_labels(self)->list:
        return [update for _, update in self._labels()]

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

    def _updates(self, shown:dict, names:list|None=None)->tuple:
        # outputs_story_page of what Panel.show() tells, or only these ones of it
        return tuple(shown[component.elem_id] if component.elem_id in shown and (names is None or component.elem_id in names) else gr.update() for component in self.outputs_story_page)

    def edit_story(self, session_id:str, page:str='')->tuple:
        # the storyboard, after each step and after the conversion of the main page. page: what it showed before, see Panel
        try:
            session = context.get_session(session_id)
            if session and session.get('id', False) and not session['cancellation_requested']:
                story = _load_story(session_id)
                if story is not None:
                    title = legends['gr_story_markdown'].format(title=session['metadata']['title'] or Path(session['ebook']).stem, type=legends[f"ebook_type_{story.data['ebook_type'] or default_ebook_type}"])
                    shown = Panel(session_id, story, json.loads(page or '{}')).show(True)
                    return gr.update(visible=False), gr.update(visible=True), gr.update(value=title), gr.update(interactive=True), gr.update(interactive=True), *self._updates(shown)
        except Exception as e:
            error = f'edit_story(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_edit_story)))

    def _change_story_page(self, session_id:str, action:str, page:str, value:Any, *sheets)->tuple:
        # an event of the page, value: of its own field. All it says is saved first, whatever was clicked. When something of it cannot be (a
        # character without a name, words nobody says in the shot) nothing is, and it stays as it is typed
        try:
            story = _load_story(session_id)
            if story is not None:
                panel = Panel(session_id, story, json.loads(page or '{}'))
                try:
                    if action == 'upload':
                        self._upload_story(session_id, story, value)
                        panel = Panel(session_id, story, {})
                    else:
                        panel.collect(action, _sheets(sheets))
                        panel.change(action, value)
                except ValueError as e:
                    show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                    shown = Panel(session_id, _load_story(session_id), json.loads(page or '{}')).show()
                    # what was just dropped goes too
                    kind = action.removeprefix('own_')
                    dropped = [self.gr_pictures[kind]['image'].elem_id] if kind in self.gr_pictures else [self.gr_sounds[kind]['player'].elem_id] if kind in self.gr_sounds else []
                    return self._updates(shown, [*self.story_lists, *dropped])
                story.save()
                return self._updates(panel.show(action == 'upload'))
        except Exception as e:
            error = f'_change_story_page(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_story_page)))

    def _select_gr_shot_gallery(self, evt:gr.SelectData, session_id:str, page:str, *sheets)->tuple:
        return self._change_story_page(session_id, 'picture', page, evt.index, *sheets)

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
            story = _load_story(session_id)
            character = next((c for c in story.data['characters'] if c['id'] == json.loads(page or '{}').get('character')), None) if story is not None else None
            if character is not None:
                msg = legends['msg_confirm_delete'].format(name=html.escape(_plain(name) or character['name']))
                # its buttons are the ones of the page, not the ones that delete a voice, a model or an audiobook
                modal = self._show_gr_modal(status_tags['DELETION'], msg).replace(f"#gr_{status_tags['DELETION']}_", '#gr_story_del_')
                return gr.update(value=modal, visible=True)
        except Exception as e:
            error = f'_click_gr_story_del_btn(): {e}'
            exception_alert(session_id, error)
        return gr.update()

    def _click_gr_story_download_btn(self, session_id:str, is_script:bool, page:str, *sheets)->tuple:
        # the project as it is on the page now: its file, written by the browser (header.js download_text()), or a zip once it has pictures or
        # sounds (download_file()). is_script: the script of all the chapters in the movie
        shown = self._change_story_page(session_id, 'save', page, None, *sheets)
        file, path = None, None
        try:
            story = _load_story(session_id)
            if story is not None:
                session = context.get_session(session_id)
                pictures = story_pictures(session_id, story)
                if is_script:
                    file = {'name': f"{session['filename_noext']}.fountain", 'text': story_script(session_id, story)}
                elif pictures.has_files():
                    path = os.path.join(session['process_dir'], f"{session['filename_noext']}.story.zip")
                    pictures.pack(path, session['filename_noext'], story_sounds(session_id, story))
                else:
                    file = {'name': f"{session['filename_noext']}.story.json", 'text': json.dumps(story.data, ensure_ascii=False, indent=2)}
        except Exception as e:
            error = f'_click_gr_story_download_btn(): {e}'
            exception_alert(session_id, error)
            file, path = None, None
        return file, gr.update(value=path), *shown

    def _leave_story(self, session_id:str, action:str, event:int, page:str, *sheets)->tuple:
        # 🡄 back to the main page. Anything else is a step, the storyboard comes back after it: 🡆 the next one, ✂ the outline for this length,
        # ⇄ the characters, the scenes of this chapter, the shots of this one, this picture or this sound again, 🖼 what this chapter misses.
        # With another length than the one of the outline 🡆 is ✂: the user sees first what is left out. What cannot be saved keeps the page
        try:
            story = _load_story(session_id)
            if story is not None:
                session = context.get_session(session_id)
                panel = Panel(session_id, story, json.loads(page or '{}'))
                try:
                    panel.collect('save', _sheets(sheets))
                    minutes = Story.movie_length(panel.length or 0)
                    action = 'fit' if action == 'confirm' and minutes != story.data['movie_length'] else action
                    if action == 'confirm' and not panel.outline().total():
                        error = legends['error_outline_empty']
                        raise ValueError(error)
                except ValueError as e:
                    show_alert(session_id, {'type': 'warning', 'msg': str(e)})
                    return tuple(gr.update() for _ in range(len(self.outputs_leave_story)))
                step, again, scope = '', False, ''
                if action == 'confirm':
                    # as the user leaves them, whatever the length is now
                    panel.outline().accept()
                    story.fix_characters()
                    step = _next_step(session, story)
                    if step and step == story_steps_of(session, story)[-1] and step != 'voices':
                        scope = panel.sample()
                elif action == 'fit':
                    story.data['movie_length'] = minutes
                    panel.outline().forget()
                    step = 'outline'
                elif action == 'make':
                    step, scope = story_steps_of(session, story)[-1], [scene['id'] for scene in panel.scenes()]
                elif action != 'cancel':
                    step, again, scope = panel.again(action)
                story.save()
                session.update({"story_page": '', "story_step": step, "story_again": again, "story_scope": scope})
                if action == 'cancel':
                    session['status'] = status_tags['READY']
                return (
                    gr.update(visible=True), gr.update(visible=False), gr.update(interactive=False), gr.update(interactive=False),
                    # nothing plays behind the main page
                    *[gr.update(value=None) for _ in self.story_players], self._update_gr_audiobook_list(session_id), event if action == 'cancel' else event + 1
                )
        except Exception as e:
            error = f'_leave_story(): {e}'
            exception_alert(session_id, error)
        return tuple(gr.update() for _ in range(len(self.outputs_leave_story)))

    def is_enabled(self, session_id:str)->bool:
        session = context.get_session(session_id)
        return bool(session and session.get('id', False) and session['story_enabled'])

    def start(self, session_id:str)->tuple:
        # after the chapters preview: the storyboard with its first steps. Returns what finalize_audiobook() does
        session = context.get_session(session_id)
        session['story_step'], session['story_done'] = story_first_steps[-1], ''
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
        self.story_players = [self.gr_voices_player, *(sound['player'] for sound in self.gr_sounds.values())]
        self.story_sheets = [self.sheets[name][field] for name, fields in sheet_fields.items() for field in fields]
        self.outputs_story_page = [
            self.gr_story_page, *self.story_sheets, *self.story_players, *(sound['group'] for sound in self.gr_sounds.values()), *(picture[part] for picture in self.gr_pictures.values() for part in ('image', 'row')),
            self.gr_story_summary, self.gr_accordion_movie, self.gr_row_voices_narrate, self.gr_row_sounds_movie, self.gr_story_chapter, self.gr_story_script_btn, self.gr_chapter_summary, self.gr_chapter_make_btn,
            self.gr_story_list, self.gr_story_del_btn, self.gr_column_story_sheet, self.gr_column_voices_sheet, self.gr_voices_lines,
            self.gr_scene_list, self.gr_column_scene_sheet, self.gr_outline_choice, self.gr_scene_again_btn,
            self.gr_accordion_shots, self.gr_shot_gallery, self.gr_shot_list, self.gr_shot_sentences, self.gr_column_shot_picture, self.gr_story_next
        ]
        self.outputs_edit_story = [gr_group_main, self.gr_group_story, self.gr_story_markdown, self.gr_story_cancel_btn, self.gr_story_confirm_btn, *self.outputs_story_page]
        self.outputs_leave_story = [gr_group_main, self.gr_group_story, self.gr_story_cancel_btn, self.gr_story_confirm_btn, *self.story_players, gr_audiobook_list, self.gr_story_event]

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
            outputs=[self.gr_image_style, self.gr_movie_size, self.gr_movie_motion, self.gr_motion_model, self.gr_movie_sound]
        )
        self.gr_image_style.change(
            fn=lambda session_id, val: _change_option(session_id, 'image_style', _style_value(Story.style(val))),
            inputs=[gr_session, self.gr_image_style],
            outputs=None
        )
        self.gr_movie_size.change(
            fn=_change_gr_movie_size,
            inputs=[gr_session, self.gr_movie_size],
            outputs=[self.gr_movie_motion, self.gr_motion_model, self.gr_movie_sound]
        )
        self.gr_movie_motion.change(
            fn=_change_gr_movie_motion,
            inputs=[gr_session, self.gr_movie_motion],
            outputs=[self.gr_motion_model]
        )
        self.gr_motion_model.change(
            fn=lambda session_id, val: _change_option(session_id, 'motion_model', val if val in motion_movers else default_motion_model),
            inputs=[gr_session, self.gr_motion_model],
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
        ########### Storyboard
        fields = self.sheets
        saved = [
            self.gr_voices_narrate, self.gr_voices_asides, self.gr_sounds_style, *self.gr_chapter_options.values(), self.gr_voices_file, self.gr_scene_place, self.gr_scene_weight,
            self.gr_shot_kind, self.gr_shot_motion, *(sound['on'] for sound in self.gr_sounds.values())
        ]
        dropped = {**{kind: picture['image'] for kind, picture in self.gr_pictures.items()}, **{kind: sound['player'] for kind, sound in self.gr_sounds.items()}}
        for action, event, value in (
            ('chapter', self.gr_story_chapter.input, self.gr_story_chapter), ('character', self.gr_story_list.input, self.gr_story_list), ('scene', self.gr_scene_list.input, self.gr_scene_list), ('shot', self.gr_shot_list.input, self.gr_shot_list),
            ('outline', self.gr_outline_choice.input, self.gr_outline_choice), ('speaker', self.gr_shot_speaker.input, self.gr_shot_speaker), ('keep', self.gr_shot_keep.input, self.gr_shot_keep),
            *(('save', component.input, component) for component in saved), *(('save', volume.release, volume) for volume in self.gr_sounds_volumes.values()),
            ('upload', self.gr_story_upload_btn.upload, self.gr_story_upload_btn), ('add', self.gr_story_add_btn.click, self.gr_story_list), ('voice', self.gr_voice_again_btn.click, self.gr_voices_file),
            ('cut_scene', self.gr_scene_cut_btn.click, self.gr_scene_title), ('join_scene', self.gr_scene_join_btn.click, self.gr_scene_title), ('prompt_scene', self.gr_scene_prompt_btn.click, self.gr_scene_title),
            ('cut_shot', self.gr_shot_cut_btn.click, self.gr_shot_sentences), ('join_shot', self.gr_shot_join_btn.click, self.gr_shot_sentences),
            *((f'{action}_{kind}', getattr(component, event), component) for kind, component in dropped.items() for action, event in (('own', 'upload'), ('clear', 'clear')))
        ):
            on_page(
                event,
                fn=lambda session_id, *values, action=action: self._change_story_page(session_id, action, *values),
                inputs=[gr_session, self.gr_story_page, value, *self.story_sheets],
                outputs=self.outputs_story_page,
                picture=value if action.startswith('own') else None,
                js=story_wait_speaker_js if action == 'speaker' else story_wait_js
            )
        on_page(
            self.gr_shot_gallery.select,
            fn=self._select_gr_shot_gallery,
            inputs=[gr_session, self.gr_story_page, *self.story_sheets],
            outputs=self.outputs_story_page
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
            inputs=[gr_session, self.gr_story_page, self.gr_story_list, *self.story_sheets],
            outputs=[self.gr_story_modal, *self.outputs_story_page]
        )
        for is_script, button in ((False, self.gr_story_download_btn), (True, self.gr_story_script_btn)):
            button.click(
                fn=lambda session_id, *values, is_script=is_script: self._click_gr_story_download_btn(session_id, is_script, *values),
                inputs=[gr_session, self.gr_story_page, *self.story_sheets],
                outputs=[self.gr_story_file, self.gr_story_zip, *self.outputs_story_page],
                show_progress='hidden'
            ).then(
                fn=None,
                inputs=[self.gr_story_file, self.gr_story_zip],
                outputs=None,
                js='(file, zip)=>{window.download_text(file); window.download_file(zip);}'
            )
        _chain_enable(
            self.gr_story_cancel_btn.click(
                fn=lambda session_id, *values: self._leave_story(session_id, 'cancel', *values),
                inputs=[gr_session, self.gr_story_event, self.gr_story_page, *self.story_sheets],
                outputs=self.outputs_leave_story,
                show_progress_on=[gr_progress]
            ),
            always=True
        )
        for action, button in (
            ('confirm', self.gr_story_confirm_btn), ('fit', self.gr_outline_fit_btn), ('make', self.gr_chapter_make_btn),
            ('characters', self.gr_story_again_btn), ('scenes', self.gr_scenes_again_btn), ('shots', self.gr_scene_again_btn),
            *((kind, part['again_btn']) for kind, part in (*self.gr_pictures.items(), *self.gr_sounds.items()))
        ):
            button.click(
                fn=lambda session_id, *values, action=action: self._leave_story(session_id, action, *values),
                inputs=[gr_session, self.gr_story_event, self.gr_story_page, *self.story_sheets],
                outputs=self.outputs_leave_story,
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
                        # the chapter shown before, and what was selected in it
                        fn=self.edit_story,
                        inputs=[gr_session, self.gr_story_page],
                        outputs=self.outputs_edit_story,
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
