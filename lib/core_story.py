# The storyboard and the movie, beside lib/core.py that makes the audiobook: what only ebook2videobook has goes here, not in core.py,
# so the changes of ebook2audiobook merge in it without conflicts (tools/sync_e2a.py). core.py calls set_story_options(),
# open_story(), keep_source(), restore_chapters(), convert_story(), prepare_sentences(), keep_settings() and finalize_movies(), each in one
# line, and gradio.py use_settings() and remake_movies().

import hashlib, json, os, sys, traceback
import regex as re

from collections import Counter
from multiprocessing.managers import DictProxy
from ebooklib import epub
from pathlib import Path
from typing import Any, Callable
from tqdm import tqdm

# the module, not its names: it imports this one, and SessionContext() is given to core.context by app.py
from lib import core
from lib import *
from lib.conf_story import story_prefix
from lib.lang import legends
from lib.classes.voice_extractor import VoiceExtractor
from lib.classes.llm_engine import LLMEngine, LLMCancelled
from lib.classes.story import Story, AnswerCache
from lib.classes.dialogue import Dialogue, Source
from lib.classes.scenes import Scenes
from lib.classes.outline import Outline
from lib.classes.script import Script
from lib.classes.voices import Voices
from lib.classes.pictures import Pictures
from lib.classes.movie import Movie, MovieCancelled
from lib.classes.motion import Motion
from lib.classes.motion_engine import MotionEngine
from lib.classes.image_engine import ImageEngine, ImageCancelled, ImageMemory
from lib.classes.sounds import Sounds
from lib.classes.sound_engine import SoundEngine, MusicEngine
from lib.classes.soundtrack import Soundtrack

######## called by core.py

def set_story_options(session:DictProxy, args:dict)->None:
    # the options of the storyboard given to convert_ebook(), and its first step to do
    session['story_enabled'] = bool(args.get('story_enabled', False))
    session['ebook_type'] = args.get('ebook_type') if args.get('ebook_type') in ebook_types else ebook_type_auto
    # a .gguf file of the user in headless mode only: the interface would let any browser name a file of this machine
    session['llm_model'] = str(args['llm_model']) if args.get('llm_model') in llm_models or (args.get('llm_model') and not args['is_gui_process']) else default_llm_model
    session['image_model'] = args.get('image_model') if args.get('image_model') in [image_model_auto, image_model_none, *image_models] else default_image_model
    session['image_style'] = ' '.join(str(args.get('image_style') or image_style_auto).split())
    session['movie_size'] = args.get('movie_size') if args.get('movie_size') in [movie_size_none, *movie_sizes] else default_movie_size
    session['movie_motion'] = args.get('movie_motion') if args.get('movie_motion') in movie_motions else default_movie_motion
    session['movie_sound'] = args.get('movie_sound') if args.get('movie_sound') in movie_sounds else default_movie_sound
    session['music_style'] = str(args.get('music_style') or '')
    session['movie_length'] = args.get('movie_length')
    session['music_volume'] = args.get('music_volume')
    session['ambience_volume'] = args.get('ambience_volume')
    session['story_page'] = ''
    session['story_step'] = story_first_steps[-1] if session['story_enabled'] else ''
    session['story_again'] = False
    session['story_scope'] = ''

def open_story(session:DictProxy, args:dict, name:str)->str|None:
    # where the project file of the movie is. name: the ebook and its language, in headless mode. Returns an error, None when done
    if session['is_gui_process']:
        session['story_json'] = story_file(session)
    elif session['story_enabled']:
        story_name = f'{name}.story.json'
        if not isinstance(args.get('story'), str):
            # --story alone: beside the audiobook, the user corrects it and the next run finds it there
            session['story_json'] = os.path.join(session['audiobooks_dir'], story_name)
        else:
            session['story_json'] = os.path.join(args['story'], story_name) if os.path.isdir(args['story']) else args['story']
        try:
            # a mistake in a file edited by hand, told before the ebook is converted
            Story(session['story_json'], '').load()
        except ValueError as e:
            error = str(e)
            return error
    return None

def keep_source(session_id:str, number:int, text:str)->None:
    # a document of the ebook just before its text is prepared for the TTS engine, for the dialogue. Without the storyboard too: the
    # user may enable it later
    Source(story_cache(core.context.get_session(session_id), 'source')).keep(number, text)

def restore_chapters(session_id:str)->None:
    # the chapters the outline left out of the last conversion are kept by the user all the same: the next one starts with them
    session = core.context.get_session(session_id)
    left_out = load_left_out(session)
    if left_out['chapters']:
        blocks_current = session['blocks_current']
        for block in blocks_current['blocks']:
            block['keep'] = block['keep'] or block['id'] in left_out['chapters']
        session['blocks_current'] = blocks_current
        core.save_db_blocks(session_id)
        save_left_out(session, {**left_out, "chapters": []})

def convert_story(session_id:str, args:dict)->tuple:
    # the end of convert_ebook() with a storyboard: in the interface the page of the chapters, its 🡆 goes on with the next step and its
    # page. In headless mode all the steps, then the audiobook and its movie. Returns what convert_ebook() does
    session = core.context.get_session(session_id)
    steps = story_first_steps if session['is_gui_process'] else story_steps[:story_steps.index(args['story_step']) + 1] if args.get('story_step') else story_steps
    error = create_story(session_id, [step for step in steps if step in story_steps_of(session)])
    if error is not None:
        return error, False
    if session['is_gui_process']:
        return '', True
    if args.get('story_step'):
        return legends['msg_story_saved'].format(file=session['story_json']), True
    return core.finalize_audiobook(session_id)

def prepare_sentences(session_id:str)->str|None:
    # before the voices: the sentences of the shots, or the ones of the ebook. Returns an error, None when done
    if core.context.get_session(session_id)['story_enabled']:
        return split_story_sentences(session_id)
    drop_story_voices(session_id)
    return None

def keep_settings(session_id:str, block:dict)->None:
    # a chapter has its voices: the settings of its TTS engine they were made with. ✎ says a sentence of it again with the same ones,
    # whatever the main page has since. An audiobook without a storyboard is the one of ebook2audiobook: ✎ takes the ones of the main page
    session = core.context.get_session(session_id)
    if session['story_enabled']:
        settings = load_settings(session)
        settings[block['id']] = {key: session[key] for key in engine_settings(session, block)}
        with open(story_cache(session, 'settings'), 'w', encoding='utf-8') as f:
            json.dump(settings, f, ensure_ascii=False)

def use_settings(session_id:str, block:dict)->dict:
    # the ones keep_settings() has of this chapter into the session. Returns the ones it had, to put back after
    session = core.context.get_session(session_id)
    kept = load_settings(session).get(block['id'], {})
    if kept.get('voice') and not os.path.isfile(kept['voice']):
        # deleted since: the one of the main page
        del kept['voice']
    before = {key: session[key] for key in engine_settings(session, block) if key in kept}
    session.update({key: kept[key] for key in before})
    return before

def finalize_movies(session_id:str, audiobooks:list)->str|None:
    # once the audiobook is made: its movie. Returns an error that ends the conversion, None when done
    session = core.context.get_session(session_id)
    if session['story_enabled'] and has_movie(session):
        error = make_movies(session_id, audiobooks, session['movie_size'])
        if error is not None:
            # the audiobook is made whatever happens to its movie
            if session['cancellation_requested'] or not session['is_gui_process']:
                return error
            core.show_alert(session_id, {'type': 'warning', 'msg': error})
    return None

######## the storyboard and the movie

def has_movie(session:DictProxy)->bool:
    return session['image_model'] != image_model_none and session['movie_size'] != movie_size_none

def has_sounds(session:DictProxy)->bool:
    # is something heard under the voices of a chapter at least
    if not has_movie(session):
        return False
    story = Story(session['story_json'], '')
    try:
        story.load()
    except ValueError:
        # create_story() tells what is wrong in the file
        return session['movie_sound'] != sound_none
    return any((story.option(chapter, 'movie_sound') or session['movie_sound']) != sound_none for chapter in story_kept_chapters(session['id']))

def story_steps_of(session:DictProxy)->list:
    # the steps with these options
    left_out = [] if session['image_model'] != image_model_none else story_image_steps
    return [step for step in story_steps if step not in left_out and (step != story_sound_step or has_sounds(session))]

def story_file(session:DictProxy)->str:
    # the project file of the movie of a session of the interface
    return os.path.join(session['process_dir'], f"{story_prefix}{session['filename_noext']}.json")

def story_cache(session:DictProxy, name:str)->str:
    # a file of the storyboard the user never sees: the answers of the LLM, the text of the ebook
    return os.path.join(session['process_dir'], f"{story_prefix}{session['filename_noext']}.{name}.jsonl")

def engine_settings(session:DictProxy, block:dict)->list:
    # the keys of the session with the voice and the sliders of the TTS engine of a chapter
    engine = block.get('tts_engine') or session['tts_engine']
    # the two ZONOS have the same sliders
    prefix = 'zonos_' if engine in (TTS_ENGINES['ZONOS2'], TTS_ENGINES['ZONOS3']) else f'{engine}_'
    return [key for key in session.keys() if key == 'voice' or key.startswith(prefix)]

def load_settings(session:DictProxy)->dict:
    # {id of a block: {key of the session: value}}
    try:
        with open(story_cache(session, 'settings'), 'r', encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}

def load_left_out(session:DictProxy)->dict:
    # what the outline left out of the audiobook: {"chapters": [id of a block with nothing left, its "keep" is false meanwhile],
    # "sentences": {id of a block: {"count": sentences in the audio, "holes": [[before which one of them, [sentence]]]}}}
    try:
        with open(story_cache(session, 'left_out'), 'r', encoding='utf-8') as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"chapters": [], "sentences": {}}

def save_left_out(session:DictProxy, left_out:dict)->None:
    path = story_cache(session, 'left_out')
    if any(left_out.values()):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(left_out, f, ensure_ascii=False)
    elif os.path.isfile(path):
        os.remove(path)

def whole_sentences(block:dict, left_out:dict)->tuple:
    # all the sentences of a block, without the voices a former run gave them, and the ones the outline left out in their place.
    # Returns ([sentence], [is it in the audio])
    made = [Voices.untag(sentence, block['text']) for sentence in block.get('sentences') or []]
    entry = left_out['sentences'].get(block['id'])
    if entry is None or entry['count'] != len(made):
        # another text since
        return made, [True] * len(made)
    sentences, kept, done = [], [], 0
    for before, hole in [*entry['holes'], [len(made), []]]:
        sentences += made[done:before] + hole
        kept += [True] * (before - done) + [False] * len(hole)
        done = before
    return sentences, kept

def create_story(session_id:str, steps:list)->str|None:
    # the LLM reads the kept chapters and writes the story file, one step after the other: who says each line, the characters, the
    # scenes and what the movie has of them, then their shots. Then, without it, each speaker gets a voice. The next steps draw a
    # picture of each character and place, then of each shot, the last one makes the music and the ambience of each scene. What is
    # locked stays, what was done already is not done again, whatever the user corrected in the file since. Returns an error, None
    # when done; in GUI mode the page of the last step can be shown then (status EDIT)
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
    llm = None
    engine = None
    error = None

    def alert(msg:str, type:str='warning')->None:
        core.show_alert(session_id, {'type': type, 'msg': msg})

    def read(reader:Callable[..., None])->None:
        # reader(llm, title, language, on_step, warn) with the LLM, started for the first one
        nonlocal llm
        if llm is None:
            # the LLM needs the memory a TTS engine of the previous conversion still holds
            core.cleanup_models_cache(session_id)
            llm = LLMEngine(session['device'], session['llm_model'], session['script_mode'], progress_bar if session['is_gui_process'] else None, alert, lambda: bool(session['cancellation_requested']))
            llm.start()
        # its own name too: a small model writes in it more readily
        language_name = f"{language_mapping[language]['name']} ({language_mapping[language]['native_name']})"
        story_bar(session_id, lambda on_step: reader(llm, str(session['metadata']['title'] or ''), language_name, on_step, alert))
        story.data['language'] = language
        story.save()

    def look_at(reader:Callable[..., None])->None:
        # reader(llm, on_step, warn) with an LLM that sees pictures: another server, with the file of its eyes and less memory for
        # the text. The pictures are drawn without it when it cannot start
        nonlocal llm
        if llm is not None:
            llm.unload()
        core.cleanup_models_cache(session_id)
        llm = LLMEngine(session['device'], session['llm_model'], session['script_mode'], progress_bar if session['is_gui_process'] else None, alert, lambda: bool(session['cancellation_requested']), has_eyes=True)
        try:
            llm.start()
            story_bar(session_id, lambda on_step: reader(llm, on_step, alert))
        except (RuntimeError, OSError) as e:
            alert(legends['msg_image_no_eyes'].format(error=e))
        finally:
            llm.unload()
            llm = None

    try:
        session = core.context.get_session(session_id)
        if not (session and session.get('id', False)):
            error = legends['error_session_expired']
            return error
        session['status'] = core.status_tags['CONVERTING']
        texts = Story.text([block for block in session['blocks_current']['blocks'] if block['keep']])
        if not texts:
            error = legends['error_keep_one_block']
            return error
        story = Story(session['story_json'], story_cache(session, 'cache'))
        story.load()
        before = json.dumps(story.data)
        # the headless mode without --image_style nor --ebook_type keeps the ones of the project file
        story.set_style(session['image_style'], session['is_gui_process'])
        language = session['translate'] if session['translate_enabled'] and session['translate'] else session['language']
        # a page of the interface goes on with the type its ebook was read as, the one of the main page counts when all of it starts
        is_page = session['is_gui_process'] and steps != story_first_steps
        ebook_type = story.type_of(ebook_type_auto if is_page else session['ebook_type'], session['is_gui_process'] and not is_page)
        if not ebook_type:
            read(lambda llm, title, language_name, on_step, warn: story.read_type(llm, texts, title, on_step))
            ebook_type = story.data['ebook_type_auto']
            alert(legends['msg_ebook_type'].format(type=legends[f'ebook_type_{ebook_type}']), 'info')
        if story.set_type(ebook_type):
            alert(legends['msg_ebook_type_changed'].format(type=legends[f'ebook_type_{ebook_type}']), 'info')
        if json.dumps(story.data) != before:
            story.save()
        # ⇄ is for the step of its page, not for the ones done with it
        again_step = session['story_step'] if session.get('story_step') in steps else steps[-1]
        again_of = lambda *names, again=session['story_again']: again if again_step in names else False
        session['story_again'] = False
        has_people = story.kind['has_people']
        if not has_people and ('dialogue' in steps or 'characters' in steps):
            story.leave_people(texts, str(session['metadata']['title'] or ''))
            alert(legends['msg_story_nobody'].format(type=legends[f'ebook_type_{ebook_type}']), 'info')
        if 'dialogue' in steps and has_people:
            again = again_of('dialogue')
            dialogue = Dialogue(story)
            chapters = story_pages(session_id)
            reading = again or dialogue.todo(chapters)
            if again:
                Dialogue.forget(story_cache(session, 'dialogue'))
            if reading:
                read(lambda llm, title, language_name, on_step, warn: dialogue.read(llm, chapters, story_cache(session, 'dialogue'), on_step, warn, language))
            kept = story_kept_chapters(session_id)
            speakers = Counter(line['speaker'] for line in story.data['dialogue'] if line['chapter'] in kept)
            alert(legends['msg_dialogue_created' if reading else 'msg_dialogue_loaded'].format(lines=sum(speakers.values()), count=sum(1 for name in speakers if name not in ('', story_somebody))), 'info')
            for name, count in speakers.most_common():
                print(f"  {legends['story_narrator'] if name == '' else legends['story_somebody'] if name == story_somebody else name} ({count})")
        if 'characters' in steps and has_people:
            again = again_of('characters')
            if again:
                story.forget()
            if again or story.data['text_hash'] != Story.text_hash(texts):
                printed = '\n'.join(chapter['source'] or '' for chapter in story_pages(session_id) if chapter['keep'])
                extras = []
                read(lambda llm, title, language_name, on_step, warn: extras.extend(story.read_characters(llm, texts, title, language_name, on_step, warn, language, printed)))
                msg = legends['msg_story_created'].format(count=len(story.data['characters']))
                if extras:
                    msg += '\n' + legends['msg_story_extras'].format(count=len(extras), names=', '.join(extras[:20]) + (', …' if len(extras) > 20 else ''))
            else:
                msg = legends['msg_story_loaded'].format(count=len(story.data['characters']))
            alert(msg, 'info')
            for character in story.data['characters']:
                print(f"  {character['name']} ({character['role']}, {character['mentions']})")
        if 'outline' in steps:
            again = again_of('outline')
            scenes = Scenes(story, story_chapters(session_id), story_cache(session, 'scenes'), story_lengths(language)[1])
            if scenes.lost:
                alert(legends['msg_scenes_lost'].format(count=scenes.lost))
            if again:
                scenes.again_scenes()
                AnswerCache(scenes.cache_path).forget()
            reading = scenes.todo_scenes()
            if reading:
                read(scenes.read_scenes)
            else:
                scenes.store()
            scenes.dialogue.agree()
            if session['movie_length'] is not None:
                story.data['movie_length'] = Story.movie_length(session['movie_length'])
            outline = Outline(story, story_kept_chapters(session_id), story_cache(session, 'outline'))
            if again:
                AnswerCache(outline.cache_path).forget()
            # the whole ebook needs no choice, the page of the interface shows them all the same
            if outline.is_unweighed() and (story.data['movie_length'] or session['is_gui_process']):
                read(outline.weigh)
            outline.fit()
            if outline.todo():
                read(outline.shorten)
            story.save()
            if not outline.total():
                error = legends['error_outline_empty']
                if not session['is_gui_process']:
                    return error
                # its page is where a scene is put back
                alert(error)
                error = None
            alert(legends['msg_outline_created' if reading else 'msg_outline_loaded'].format(
                scenes=sum(1 for scene in outline.scenes if scene['outline'] != 'leave_out'), total=len(outline.scenes), time=Outline.duration(outline.total()), whole=Outline.duration(outline.total(True))
            ), 'info')
            for scene in outline.scenes:
                print(f"  {legends[f'outline_{scene["outline"]}']}: {scene['title'] or scene['place']} ({Outline.duration(outline.seconds(scene, True))})")
        if 'scenes' in steps:
            again = again_of('scenes')
            scenes = Scenes(story, story_chapters(session_id), story_cache(session, 'scenes'), story_lengths(language)[1])
            if again:
                scenes.again(None if again is True else again)
                AnswerCache(scenes.cache_path).forget()
            reading = scenes.todo()
            if reading:
                read(scenes.read)
            else:
                scenes.store()
            scenes.dialogue.agree()
            story.save()
            shown = [Story.shown(scene) for scene in story.data['scenes'] if scene['chapter'] in story_kept_chapters(session_id)]
            counts = {"scenes": sum(1 for shots in shown if shots), "shots": sum(len(shots) for shots in shown)}
            alert(legends['msg_scenes_created' if reading else 'msg_scenes_loaded'].format(**counts), 'info')
            if not session['is_gui_process']:
                # to read, beside the project file
                path = f"{session['story_json'].removesuffix('.json').removesuffix('.story')}.fountain"
                with open(path, 'w', encoding='utf-8') as file:
                    file.write(story_script(session_id, story))
                print(legends['msg_script_saved'].format(file=path))
        if 'voices' in steps:
            voices = story_voices(session_id, story)
            names = {'': legends['story_off_voice'], story_somebody: legends['story_somebody']}
            for entry in voices.cast(again_of('voices')):
                error = legends['error_story_voice_file'].format(name=names.get(entry['name'], entry['name']), file=entry['file'])
                if not session['is_gui_process'] and (entry['locked'] or entry['sheet'] is None):
                    # the user's choice, not one to replace by another voice for a whole book
                    return error
                alert(f"{error} {legends['msg_voices_replaced']}")
                error = None
            story.save()
            speakers = voices.speakers(story_kept_chapters(session_id))
            files = {speaker['name']: voices.entry(speaker['name'])['file'] for speaker in speakers}
            for name, file in files.items():
                print(f"  {names.get(name, name)}: {file or legends['story_default_voice' if name == '' else 'story_off_voice']}")
            alert(legends['msg_voices_cast'].format(count=sum(1 for file in files.values() if file), speakers=len(files)), 'info')
            core.alert_vc_cpu(session_id, session, next((voices.path(file) for file in files.values() if file), None))
        if any(step in steps for step in story_image_steps):
            # the characters and the places alone, or the shots too
            again = again_of(*story_image_steps)
            kinds = None if 'images' in steps else ['character', 'place']
            scope = session['story_scope']
            session['story_scope'] = ''
            pictures = story_pictures(session_id, story)
            for kind, item in pictures.lost():
                error = legends['error_story_picture_file'].format(name=item.get('name') or Pictures.id_of(kind, item), file=item['picture']['file'])
                if not session['is_gui_process']:
                    return error
                item['picture'].update({"file": '', "locked": False})
                alert(f"{error} {legends['msg_image_redrawn']}")
                error = None
            if again:
                pictures.again(scope, kinds)
            if pictures.unlooked(scope, kinds):
                look_at(lambda llm, on_step, warn: pictures.look(llm, on_step, warn, scope, kinds))
            if not pictures.is_written(scope, kinds):
                read(lambda llm, title, language, on_step, warn: pictures.write(llm, title, on_step, warn, scope, kinds))
            count, seconds, failed = 0, 0.0, 0
            todo = pictures.todo(scope, kinds)
            if todo:
                # the memory of the LLM, or of a TTS engine of the previous conversion
                if llm is not None:
                    llm.unload()
                    llm = None
                core.cleanup_models_cache(session_id)
                engine = ImageEngine(session['device'], session['image_model'], session['script_mode'], progress_bar if session['is_gui_process'] else None, lambda: bool(session['cancellation_requested']))
                if session['device'] == devices['CPU']['proc'] and len(todo) > 1:
                    alert(legends['msg_image_on_cpu'].format(model=image_models[engine.model]['label']))
                count, seconds, failed = story_bar(session_id, lambda on_step: pictures.draw(engine, on_step, alert, scope, kinds))
            story.save()
            total = len(pictures.items(scope, kinds))
            alert(legends['msg_images_drawn'].format(count=count, total=total), 'info')
            if failed:
                alert(legends['msg_images_failed'].format(count=failed))
            left = sum(1 for _, item in pictures.items() if not (item.get('picture') or {}).get('file'))
            if left and count and kinds is None:
                alert(legends['msg_images_left'].format(count=left, time=Pictures.duration(left * seconds / count)), 'info')
        if story_sound_step in steps:
            again = again_of(story_sound_step)
            scope = session['story_scope']
            session['story_scope'] = ''
            if session['music_style']:
                story.data['music_style'] = music_styles.get(session['music_style'], session['music_style'])
            for field in ('music_volume', 'ambience_volume'):
                if session[field] is not None:
                    story.data[field] = session[field]
            sounds = story_sounds(session_id, story)
            for kind, scene in sounds.lost():
                error = legends['error_story_sound_file'].format(kind=legends[f'gr_sounds_{kind}'], name=scene['title'] or scene['place'], file=scene[kind]['file'])
                if not session['is_gui_process']:
                    return error
                scene[kind].update({"file": '', "locked": False})
                alert(f"{error} {legends['msg_sound_remade']}")
                error = None
            if again:
                sounds.again(scope)
            if not sounds.is_written():
                read(lambda llm, title, language, on_step, warn: sounds.write(llm, title, on_step, warn))
            for kind in sounds.kinds:
                todo = sounds.todo(scope, [kind])
                if not todo:
                    continue
                # the memory of the LLM, of the pictures, or of a TTS engine of the previous conversion
                for model in (llm, engine):
                    if model is not None:
                        model.unload()
                llm = engine = None
                core.cleanup_models_cache(session_id)
                if session['device'] == devices['CPU']['proc'] and len(todo) > 1:
                    alert(legends['msg_music_on_cpu' if kind == 'music' else 'msg_sound_on_cpu'].format(model=sound_models[default_sound_model]['label']))
                try:
                    engine = sound_engine(session_id, kind)
                    if kind == 'music':
                        # with bars of its own
                        count, failed = sounds.make(kind, engine, lambda share, desc: None, scope)
                    else:
                        count, failed = story_bar(session_id, lambda on_step: sounds.make(kind, engine, on_step, scope))
                    alert(legends['msg_sounds_made'].format(kind=legends[f'gr_sounds_{kind}'], count=count, total=len(sounds.items(scope, [kind]))), 'info')
                    if failed:
                        alert(legends['msg_sounds_failed'].format(kind=legends[f'gr_sounds_{kind}'], count=failed))
                except (ImageMemory, RuntimeError, OSError) as e:
                    # no memory for it, no network to download it...: the movie is made all the same
                    alert(legends['msg_sounds_lost'].format(kind=legends[f'gr_sounds_{kind}'], error=e))
            story.save()
        print(legends['msg_story_saved'].format(file=session['story_json']))
        if session['is_gui_process'] and session['status'] != core.status_tags['DISCONNECTED']:
            session['status'] = core.status_tags['EDIT']
            session['story_page'] = steps[-1]
        return None
    except (LLMCancelled, ImageCancelled):
        error = legends['msg_conversion_cancelled']
        return error
    except ValueError as e:
        # the story file or an option of the user, told as it is
        error = str(e)
        return error
    except Exception as e:
        error = legends['error_story'].format(error=e)
        print(traceback.format_exc())
        return error
    finally:
        if llm is not None:
            llm.unload()
        if engine is not None:
            engine.unload()

def story_bar(session_id:str, work:Callable[..., Any])->Any:
    # work(on_step), its steps on the bar of the terminal and of the interface
    is_gui_process = core.context.get_session(session_id)['is_gui_process']
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
    bar = tqdm(total=100, desc='', unit='%', file=sys.stdout, dynamic_ncols=True, leave=False)

    def on_step(share:float, desc:str)->None:
        bar.set_description_str(desc, refresh=False)
        bar.update(max(0, round(share * 100) - bar.n))
        if is_gui_process:
            progress_bar(share, desc=desc)

    try:
        return work(on_step)
    finally:
        bar.close()

def make_movies(session_id:str, audiobooks:list, size:str, is_edited:bool=False)->str|None:
    # the movie of each file of the audiobook just made, beside it: the pictures of the shots at the times of their sentences in
    # its subtitles. is_edited: made again after ✎, the shots are the ones each sentence had, whatever it says now. Returns an
    # error, None when done
    try:
        session = core.context.get_session(session_id)
        story = Story(session['story_json'], '')
        if not story.load() or not story.data['scenes']:
            error = legends['error_movie_no_shot']
            return error
        folder = os.path.join(session['process_dir'], 'movie')
        shots_json = os.path.join(folder, 'shots.json')
        if is_edited:
            with open(shots_json, 'r', encoding='utf-8') as f:
                owners = {(owner['block'], owner['sentence']): owner for owner in json.load(f)}
        else:
            owners = story_owners(session_id, story)
            os.makedirs(folder, exist_ok=True)
            with open(shots_json, 'w', encoding='utf-8') as f:
                json.dump(list(owners.values()), f, ensure_ascii=False)
        language = session['translate'] if session['translate_enabled'] and session['translate'] else session['language']
        cover = session['cover'] if isinstance(session['cover'], str) else None
        pictures = story_pictures(session_id, story)
        movie = Movie(pictures, folder, size, lambda: bool(session['cancellation_requested']))
        warn = lambda msg: core.show_alert(session_id, {'type': 'warning', 'msg': msg})
        motion = Motion(pictures, folder, lambda model: motion_engine(session_id, model, warn), movie.is_cancelled, warn)
        soundtrack = Soundtrack(story_sounds(session_id, story).path, folder, movie.is_cancelled) if any(owner['scene'].get('sounds') for owner in owners.values()) else None

        def sound(audiobook:str, clips:list, cues:list, on_step:Callable[[float], None])->str|None:
            try:
                return soundtrack.make(audiobook, clips, cues, on_step)
            except (RuntimeError, OSError) as e:
                # the movie is made all the same
                warn(legends['msg_movie_silent'].format(error=e))
                return None

        blocks = session['blocks_current']['blocks']
        for audiobook in audiobooks:
            cues = Movie.cues(f'{os.path.splitext(audiobook)[0]}.vtt')
            shots, sentences = [], []
            for cue in cues:
                owner = owners.get((cue['block'], cue['sentence']))
                sentences.append({
                    "start": cue['start'], "file": os.path.join(session['sentences_dir'], core.get_sanitized(str(blocks[cue['block']]['id'])), f"{cue['sentence']}.{default_audio_proc_format}"),
                    "text": str(blocks[cue['block']]['sentences'][cue['sentence']]), "shot": owner['shot']['id'] if owner is not None else '', "spoken": owner.get('spoken', []) if owner is not None else []
                })
                if owner is not None and not (shots and shots[-1]['shot']['id'] == owner['shot']['id'] and shots[-1]['scene']['id'] == owner['scene']['id']):
                    shots.append({"shot": owner['shot'], "scene": owner['scene'], "start": cue['start'], "end": cue['end']})
                elif shots:
                    # a sentence of the same shot, or of none: the picture stays
                    shots[-1]['end'] = cue['end']
            part = Path(audiobook).stem.removeprefix(Path(session['final_name']).stem)
            metadata = os.path.join(session['process_dir'], f'metadata{part}.txt')
            file = Movie.file(audiobook)
            animate = lambda clips, files, on_step: motion.clips(clips, files, sentences, on_step)
            mix = (lambda clips, on_step: sound(audiobook, clips, cues, on_step)) if soundtrack is not None else None
            clips = story_bar(session_id, lambda on_step: movie.make(audiobook, shots, cues, file, on_step, metadata, cover, language, animate=animate, sound=mix))
            core.show_alert(session_id, {'type': 'info', 'msg': legends['msg_movie_made'].format(name=os.path.basename(file), count=clips)})
            print(file)
        if motion.made:
            core.show_alert(session_id, {'type': 'info', 'msg': legends['msg_motion_made'].format(count=motion.made)})
        if motion.failed:
            warn(legends['msg_motion_failed'].format(count=motion.failed))
        movie.clean()
        return None
    except MovieCancelled:
        error = legends['msg_conversion_cancelled']
        return error
    except (ValueError, RuntimeError) as e:
        # without any picture, or what ffmpeg says
        error = str(e)
        return error
    except Exception as e:
        error = legends['error_movie'].format(error=e)
        print(traceback.format_exc())
        return error

def remake_movies(session_id:str, target:str, audiobooks:list|None)->str|None:
    # after ✎, once the files of an audiobook are made again: its movie too, as it was. target: the file it was beside. Returns an
    # error, None when done or when it had no movie
    if not audiobooks or not os.path.exists(Movie.file(target)):
        return None
    session = core.context.get_session(session_id)
    session['story_json'] = story_file(session)
    return make_movies(session_id, audiobooks, Movie.size(Movie.file(target)) or session['movie_size'], is_edited=True)

def motion_engine(session_id:str, model:str, warn:Callable[[str], None])->MotionEngine:
    # the video model of the shots that speak, or of the ones that move, not started yet
    session = core.context.get_session(session_id)
    # the memory of the TTS engine, or of the LLM
    core.cleanup_models_cache(session_id)
    cfg = motion_models[model]
    memory_gb = MotionEngine.memory_gb(session['device'], session['script_mode'])
    if session['device'] == devices['CPU']['proc']:
        warn(legends['msg_motion_on_cpu'].format(model=cfg['label']))
    elif memory_gb < cfg['memory_gb'] * 0.95:
        warn(legends['msg_motion_memory'].format(model=cfg['label'], needed=cfg['memory_gb'], found=round(memory_gb)))
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
    return MotionEngine(session['device'], model, progress_bar if session['is_gui_process'] else None, lambda: bool(session['cancellation_requested']))

def sound_engine(session_id:str, kind:str)->SoundEngine|MusicEngine:
    # what makes the music or the ambience of the scenes
    session = core.context.get_session(session_id)
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None) if session['is_gui_process'] else None
    is_cancelled = lambda: bool(session['cancellation_requested'])
    if kind == 'music':
        return MusicEngine(session['device'], session['interlude_model'], session['script_mode'], session_id, progress_bar, is_cancelled)
    return SoundEngine(session['device'], progress_bar, is_cancelled)

def movie_shot(session_id:str, block:int, sentence:int)->tuple:
    # (story, shot, option) of a sentence of the audiobook whose editor is open: how its shot moves can be changed. option: the one
    # its movie was made with. (None, None, '') without a movie, or when nothing moves in it
    session = core.context.get_session(session_id)
    shots_json = os.path.join(session['process_dir'], 'movie', 'shots.json')
    story = Story(story_file(session), '')
    if os.path.isfile(shots_json) and story.load():
        with open(shots_json, 'r', encoding='utf-8') as f:
            owner = next((owner for owner in json.load(f) if (owner['block'], owner['sentence']) == (block, sentence)), None)
        option = (owner['shot'].get('motion') or {}).get('option', motion_none) if owner is not None else motion_none
        shot = next((shot for scene in story.data['scenes'] for shot in scene['shots'] if shot['id'] == owner['shot']['id']), None) if option != motion_none else None
        if shot is not None:
            return story, shot, option
    return None, None, ''

def change_motion(session_id:str, block:int, sentence:int, mode:str, text:str)->bool:
    # how the shot of this sentence moves from now on, in the storyboard and in what ⇄ makes the movie from. The same again:
    # another take. False when it does not move
    session = core.context.get_session(session_id)
    story, shot, option = movie_shot(session_id, block, sentence)
    if shot is None:
        return False
    pictures = story_pictures(session_id, story)
    motion = shot.setdefault('motion', Story.motion({}))
    if (mode, text) == (motion['mode'], motion['text']):
        motion['seed'] += 1
    motion['mode'] = mode
    pictures.correct('motion', shot, text)
    story.save()
    shots_json = os.path.join(session['process_dir'], 'movie', 'shots.json')
    with open(shots_json, 'r', encoding='utf-8') as f:
        owners = json.load(f)
    for owner in owners:
        if owner['shot']['id'] == shot['id']:
            owner['shot']['motion'] = shot_motion(pictures, shot, owner['scene'].get('style', ''), option)
    with open(shots_json, 'w', encoding='utf-8') as f:
        json.dump(owners, f, ensure_ascii=False)
    return True

def shot_motion(pictures:Pictures, shot:dict, style:str='', option:str='')->dict:
    # what Motion needs of a shot. style, option: the ones its movie was made with, else the ones of its chapter
    option = option or pictures.motion_of(pictures.scene_of[shot['id']])
    mode = pictures.movement(shot, option)
    return {"option": option, "mode": mode, "prompt": pictures.motion_prompt(shot, style, option) if mode != 'still' else '', "seed": shot.get('motion', {}).get('seed', 0)}

def story_owners(session_id:str, story:Story)->dict:
    # the shot of each sentence of the audiobook, (block, sentence) as its subtitles number them, with what a movie needs of it
    session = core.context.get_session(session_id)
    language = session['translate'] if session['translate_enabled'] and session['translate'] else session['language']
    chapters = story_chapters(session_id)
    scenes = Scenes(story, chapters, longest=story_lengths(language)[1])
    blocks = [x for x, block in enumerate(session['blocks_current']['blocks']) if block['text'].strip()]
    pictures, sounds = story_pictures(session_id, story), story_sounds(session_id, story)
    owners = {}
    for c, (x, chapter) in enumerate(zip(blocks, chapters)):
        found = zip(scenes.owners(c, chapter['sentences']), scenes.spoken(c, chapter['sentences']), chapter['in_audio']) if chapter['keep'] else []
        for i, (owner, spoken) in enumerate((owner, spoken) for owner, spoken, is_heard in found if is_heard):
            if owner is not None:
                scene, shot = owner
                owners[(x, i)] = {
                    "block": x, "sentence": i, "spoken": spoken, "scene": {**{key: scene[key] for key in ('id', 'chapter', 'place', 'time')}, "style": pictures.style_of(scene), "sounds": sounds.used(scene)},
                    "shot": {"id": shot['id'], "speaker": shot['speaker'], "framing": shot['framing'], "picture": {"file": shot['picture']['file']} if shot.get('picture') else None, "motion": shot_motion(pictures, shot)}
                }
    return owners

def story_pictures(session_id:str, story:Story)->Pictures:
    session = core.context.get_session(session_id)
    return Pictures(story, story_kept_chapters(session_id), session['image_model'], session['is_gui_process'], session['movie_motion'] if has_movie(session) else None)

def story_sounds(session_id:str, story:Story)->Sounds:
    session = core.context.get_session(session_id)
    return Sounds(story, story_kept_chapters(session_id), session['movie_sound'] if has_movie(session) else None, session['is_gui_process'])

def close_prompts(sentences:list)->list:
    # a [prompt] over many sentences in each of them: an audio file has one sentence, and reads it without the next one. Its
    # seconds are in the first one, [prompt:0] goes on with it
    closed, opening = [], ''
    for sentence in sentences:
        sentence = re.sub(r'\[prompt:0\]\s*\[/prompt\]\s*', '', opening + sentence)
        opening = ''
        tags = [m for m in SML_TAG_PATTERN.finditer(sentence) if m.group('tag') == 'prompt']
        if tags and not tags[-1].group('close'):
            if any(c.isalnum() for c in SML_TAG_PATTERN.sub('', sentence[tags[-1].end():])):
                sentence += '[/prompt]'
                opening = '[prompt:0]'
            else:
                # opened at the very end of it
                opening = tags[-1].group()
                sentence = (sentence[:tags[-1].start()].rstrip() + ' ' + sentence[tags[-1].end():].lstrip()).rstrip()
        if sentence:
            closed.append(sentence)
    return closed

def story_chapters(session_id:str)->list:
    # the chapters of the ebook for Scenes, with the sentences of their audio when they have some, else the ones they will be
    # cut in: all their text, "in_audio" tells which ones the outline did not leave out. Raises ValueError when a text cannot be cut
    session = core.context.get_session(session_id)
    left_out = load_left_out(session)
    chapters = []
    for block in session['blocks_current']['blocks']:
        if not block['text'].strip():
            continue
        sentences, in_audio = whole_sentences(block, left_out)
        sentences = sentences or core.get_sentences(session_id, block['text'])
        if sentences is None:
            error = legends['msg_no_sentences_found']
            raise ValueError(error)
        chapters.append({"id": block['id'], "keep": block['keep'], "sentences": sentences, "in_audio": in_audio or [True] * len(sentences)})
    return chapters

def story_script(session_id:str, story:Story)->str:
    # the script of the movie, as a text to read or print
    session = core.context.get_session(session_id)
    return Script.fountain(story, story_kept_chapters(session_id), session['metadata']['title'] or Path(session['ebook']).stem, session['metadata']['creator'] or '')

def story_pages(session_id:str)->list:
    # the chapters of the ebook for Dialogue.read(), with their text as the ebook prints it. Raises ValueError like story_chapters()
    session = core.context.get_session(session_id)
    is_translated = bool(session['translate_enabled'] and session['translate'] and session['translate'] != session['language'])
    made = [block for block in (session.get('blocks_orig') or {}).get('blocks', []) if block['text']]
    source = Source(story_cache(session, 'source'))
    if made and len(source.texts()) != len(made):
        # a session made before the storyboard kept it: the ebook is read again, its blocks stay
        core.get_blocks(session_id, epub.read_epub(session['epub_path'], {'ignore_ncx': True}))
    texts = source.texts() if len(source.texts()) == len(made) else [None] * len(made)
    found = {block['id']: {"made": block['text'], "source": text} for block, text in zip(made, texts)}
    return [
        {"keep": chapter['keep'], "text": ' '.join(chapter['sentences']), "is_translated": is_translated, **found.get(chapter['id'], {"made": '', "source": None})}
        for chapter in story_chapters(session_id)
    ]

def has_drafts(session_id:str, step:str)->bool:
    # what the user kept or shortened on the page of this step, the LLM has something to tell about it
    story = Story(core.context.get_session(session_id)['story_json'], '')
    story.load()
    outline = Outline(story, story_kept_chapters(session_id))
    return outline.todo() if step == 'outline' else any(shot.get('draft') for scene in outline.scenes for shot in Story.shown(scene))

def story_around(session_id:str, line:dict, size:int=350)->str:
    # what the audiobook says around a line of the dialogue, its words between quotation marks
    blocks = [block for block in core.context.get_session(session_id)['blocks_current']['blocks'] if block['text'].strip()]
    if line['chapter'] > len(blocks):
        return line['text']
    paragraphs = Dialogue.pieces(blocks[line['chapter'] - 1]['text'])
    text, done = '\n'.join(paragraph for paragraph, _ in paragraphs if Story.letters(paragraph)), 0
    places = [i for i, char in enumerate(text) for _ in Story.letters(char)]
    spans = [(places[a], places[b - 1] + 1) for a, b in line['spans'] if b <= len(places)]
    if not spans:
        return line['text']
    first, last = max(0, spans[0][0] - size), spans[-1][1] + size
    # from a whole word on
    first = text.find(' ', first, spans[0][0]) + 1 if first else 0
    found, done = '… ' if first else '', first
    for start, end in spans:
        end += len(re.match(r'[!?.…。！？]*', text[end:]).group())
        found += f'{text[done:start]}“{text[start:end]}”'
        done = end
    if last < len(text):
        last = max(done, text.rfind(' ', done, last))
    return found + text[done:last] + (' …' if last < len(text) else '')

def story_kept_chapters(session_id:str)->list:
    # the numbers of the chapters in the movie, as the scenes have them: the empty ones are not counted
    blocks = [block for block in core.context.get_session(session_id)['blocks_current']['blocks'] if block['text'].strip()]
    return [idx + 1 for idx, block in enumerate(blocks) if block['keep']]

def story_chapter_titles(session_id:str)->dict:
    # {number of a chapter in the movie: its title}, how its text begins when the ebook gives none
    blocks = [block for block in core.context.get_session(session_id)['blocks_current']['blocks'] if block['text'].strip()]
    titles = {}
    for number in story_kept_chapters(session_id):
        title = ' '.join((blocks[number - 1].get('title') or SML_TAG_PATTERN.sub(' ', blocks[number - 1]['text'][:400])).split())
        titles[number] = title if len(title) <= 50 else f'{title[:50].rstrip()}…'
    return titles

def story_lengths(language:str)->tuple:
    # the characters of a sentence core.get_sentences() keeps to: the usual limit, and the one a short sentence may be joined up to
    limit = int(language_mapping[language]['max_chars'] / 2)
    return limit, min(limit + limit // 2, core.get_sentence_max_chars(language))

def story_voices(session_id:str, story:Story)->Voices:
    # who reads what in the story. The character telling it gets a voice of its own, unless the user gave the one of the
    # audiobook, or the engine reads with its own speaker: the whole ebook would go through the voice conversion
    session = core.context.get_session(session_id)
    language = session['translate'] if session['translate_enabled'] and session['translate'] else session['language']
    voice, default = session.get('voice'), core.engine_default_voice(session_id)
    is_default = not voice or (bool(default) and Voices.tail(Voices.relative(voice)) == Voices.tail(Voices.relative(default)))
    is_voice_given = not is_default or bool(session.get('custom_model')) or session['tts_engine'] in tts_engines_with_inner_speaker
    return Voices(story, language, voice, is_voice_given, session.get('voice_dir'), session['is_gui_process'])

def story_voice_paths(session_id:str, voices:Voices)->tuple:
    # {name of the speaker: the file its words are read with}: a voice of the library spoken in the XTTS language, one of the
    # user cleaned like the one of --voice. Returns (paths, error)
    session = core.context.get_session(session_id)
    progress_bar = getattr(sys.modules.get('lib.gradio'), 'progress_bar', None)
    entries = [entry for entry in (voices.entry(speaker['name']) for speaker in voices.speakers(story_kept_chapters(session_id))) if entry is not None and entry['file']]
    key = f"{TTS_ENGINES['XTTS']}-internal"
    was_loaded = key in loaded_tts
    paths = {}
    try:
        for idx, entry in enumerate(entries):
            if session['cancellation_requested']:
                return {}, legends['msg_conversion_cancelled']
            name = entry['name'] or legends['story_off_voice']
            if session['is_gui_process']:
                progress_bar(idx / len(entries), desc=legends['msg_voices_preparing'].format(idx=idx + 1, total=len(entries), name=name))
            path = voices.path(entry['file'])
            if path is None:
                return {}, legends['error_story_voice_file'].format(name=name, file=entry['file'])
            if os.path.isabs(entry['file']):
                with open(path, 'rb') as f:
                    # another file under the same name is another voice
                    voice_name = f"{core.get_sanitized(Path(path).stem.replace('&', 'And'))}-{hashlib.sha256(f.read()).hexdigest()[:8]}"
                voice_file = os.path.join(session['voice_dir'], f'{voice_name}.wav')
                if not os.path.exists(voice_file):
                    is_extracted, msg = VoiceExtractor(session, path, voice_name).extract_voice()
                    if not is_extracted:
                        return {}, f'VoiceExtractor.extract_voice() failed! {msg}'
                path = voice_file
            else:
                path, error = core.translate_voice(session_id, path, True)
                if error is not None:
                    return {}, error
            paths[entry['name']] = path
        return paths, None
    finally:
        if not was_loaded and loaded_tts.pop(key, None) is not None:
            core.cleanup_models_cache()

def split_story_sentences(session_id:str)->str|None:
    # each shot of the movie gets sentences of its own, so its own audio files: one of them never holds two shots. The words of
    # each speaker are in the SML tag of its voice. What the outline leaves out has no audio. Returns an error, None when done
    try:
        session = core.context.get_session(session_id)
        story = Story(session['story_json'], '')
        if not story.load() or not story.data['scenes']:
            return None
        language = session['translate'] if session['translate_enabled'] and session['translate'] else session['language']
        limit, ceiling = story_lengths(language)
        chapters = story_chapters(session_id)
        scenes = Scenes(story, chapters, longest=ceiling)
        voices = story_voices(session_id, story)
        paths, error = story_voice_paths(session_id, voices)
        if error is not None:
            return error
        off_voice = paths.pop('', None)
        # from e2v's folder, the ./ telling untag() the tag is not one of the user
        paths = {name: f"./{os.path.relpath(path).replace(os.sep, '/')}" for name, path in paths.items()}
        sentences, left_out = {}, {"chapters": [], "sentences": {}}
        for c, chapter in enumerate(chapters):
            if not chapter['keep']:
                continue
            whole = scenes.sentences(c, limit, ceiling, chapter['sentences'])
            in_audio = [owner is None or Story.is_shown(*owner) for owner in scenes.owners(c, whole)]
            made, holes = [], []
            for sentence, tagged, is_heard in zip(whole, voices.tag(whole, scenes.speeches(c), paths), in_audio):
                if is_heard:
                    made.append(tagged)
                elif holes and holes[-1][0] == len(made):
                    holes[-1][1].append(sentence)
                else:
                    holes.append([len(made), [sentence]])
            if holes and not any(any(char.isalnum() for char in SML_TAG_PATTERN.sub('', sentence)) for sentence in made):
                # its text is cut into sentences again when it is back
                left_out['chapters'].append(chapter['id'])
                made = []
            elif holes:
                left_out['sentences'][chapter['id']] = {"count": len(made), "holes": holes}
            sentences[chapter['id']] = made
        if len(left_out['chapters']) == len(sentences):
            error = legends['error_outline_empty']
            return error
        save_left_out(session, left_out)
        blocks_current = session['blocks_current']
        for block in blocks_current['blocks']:
            if block['id'] in sentences:
                block['sentences'] = sentences[block['id']]
                # core.py makes the audio of every chapter it keeps, see restore_chapters()
                block['keep'] = block['id'] not in left_out['chapters']
            if off_voice is not None and block.get('voice') == blocks_current.get('voice'):
                # not the ones with a voice of their own in the chapters editor
                block['voice'] = off_voice
        if off_voice is not None:
            # sync_globals_to_blocks() gives the voice of the main page back at the next conversion
            blocks_current['voice'] = off_voice
        session['blocks_current'] = blocks_current
        return None
    except ValueError as e:
        # the story file, told as it is
        error = str(e)
        return error

def drop_story_voices(session_id:str)->None:
    # a conversion without the storyboard after one with it: one voice again, and all the text
    session = core.context.get_session(session_id)
    blocks_current = session['blocks_current']
    left_out = load_left_out(session)
    changed = False
    for block in blocks_current['blocks']:
        sentences, _ = whole_sentences(block, left_out)
        if sentences and sentences != block['sentences']:
            block['sentences'] = sentences
            changed = True
    if changed:
        session['blocks_current'] = blocks_current
    save_left_out(session, {"chapters": [], "sentences": {}})
    if os.path.isfile(story_cache(session, 'settings')):
        os.remove(story_cache(session, 'settings'))
