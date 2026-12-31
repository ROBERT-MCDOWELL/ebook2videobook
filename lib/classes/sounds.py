import json, math, os, shutil, subprocess, time, uuid
import regex as re

from typing import Any, Callable, Optional
from lib.classes.llm_engine import LLMEngine, LLMTruncated
from lib.classes.pictures import Pictures
from lib.classes.story import Story, StoryFiles, sound_fields
from lib.conf_interlude import interlude_music_models
from lib.conf_sound import (
    movie_sounds, sound_models, sound_seconds, sound_own_seconds, sound_formats, sound_loudness, sound_llm_batch, sound_system_prompt,
    music_styles, music_suffix, default_music_style, music_style_prompt, music_prompt, ambience_prompt, music_style_schema
)
from lib.lang import legends

class Sounds(StoryFiles):
    # What is heard under the voices of a Story: the "music" of each scene, from its mood, and its "ambience", from its place and its
    # time. Like the pictures: "text" what the model reads, in English, written by the LLM from "source", "seed", "model" and "file",
    # "on" false for a scene without it. They are made in the folder <story file>_sounds and named after all that made them. The
    # scenes of a chapter with the same mood have the same music, two scenes at the same place and time the same ambience
    made = re.compile(r'(?:music|ambience)_[0-9a-f]{16}\.mp3')
    models = {"music": interlude_music_models, "ambience": sound_models}

    def __init__(self, story:Story, chapters:list, option:Optional[str]=None, is_gui_process:bool=False)->None:
        # option: which ones the movie has, one of movie_sounds, None without a movie: see kinds_of()
        super().__init__(story, 'sounds', chapters, is_gui_process)
        self.option = option
        # the ones of a chapter at least
        self.kinds = [kind for kind in sound_fields if any(kind in self.kinds_of(scene) for scene in self.scenes)]

    def kinds_of(self, scene:dict)->list:
        # the ones of its chapter
        return movie_sounds[self.story.option(scene['chapter'], 'movie_sound') or self.option] if self.option is not None else []

    def setting(self, scene:dict, option:str)->str|int:
        # one of chapter_sound_options: the one of its chapter, else the one of the movie
        own = self.story.option(scene['chapter'], option)
        return self.story.data[option] if own == '' else own

    # ---------------------------------------------------------------------
    # files
    # ---------------------------------------------------------------------
    @staticmethod
    def is_own(sound:dict)->bool:
        # a file of the user, never made again unless asked for this one
        return bool(sound['file']) and not Sounds.made.fullmatch(os.path.basename(sound['file'].replace('\\', '/')))

    def lost(self)->list:
        # [(kind, scene)] whose file was chosen by the user and cannot be used
        return [(kind, scene) for kind, scene in self.items() if (sound := scene.get(kind)) and sound['file'] and (sound['locked'] or Sounds.is_own(sound)) and self.path(sound['file']) is None]

    def own(self, kind:str, scene:dict, path:str)->None:
        # a sound of the user, from the interface
        self.sound(kind, scene).update({"file": self.relative(self.imported(path)), "model": '', "locked": True, "on": True})

    def imported(self, file:Any, name:str='')->str:
        # a sound from outside into the folder, a path or an open file: nothing else than what is heard comes in. Returns its name.
        # Raises ValueError when it is not one
        os.makedirs(self.folder, exist_ok=True)
        source, target = (os.path.join(self.folder, f'{uuid.uuid4().hex}.{suffix}') for suffix in ('upload', 'part.mp3'))
        try:
            if isinstance(file, str):
                source = file
            else:
                with open(source, 'wb') as f:
                    shutil.copyfileobj(file, f)
            try:
                if Sounds.made.fullmatch(name):
                    # as it was made, encoded once
                    Sounds._ffmpeg('-i', source, '-map', '0:a:0', '-map_metadata', '-1', '-c:a', 'copy', target)
                else:
                    Sounds.encode(source, target, sound_own_seconds)
                    with open(target, 'rb') as f:
                        name = f'own_{Sounds._digest(f.read().hex())}.mp3'
            except (OSError, RuntimeError) as e:
                error = legends['error_sound_file'].format(file=name or os.path.basename(source), error=e)
                raise ValueError(error) from e
            os.replace(target, os.path.join(self.folder, name))
            return name
        finally:
            for path in (target, source if source != file else target):
                if os.path.isfile(path):
                    os.remove(path)

    @staticmethod
    def _ffmpeg(*args:str, level:str='error')->str:
        # returns what it tells, raises RuntimeError with it
        cmd = [shutil.which('ffmpeg') or 'ffmpeg', '-hide_banner', '-nostats', '-loglevel', level, '-y', '-format_whitelist', ','.join(sound_formats), *args]
        result = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding='utf-8', errors='replace')
        if result.returncode != 0:
            raise RuntimeError(result.stderr.strip()[-400:] or f'ffmpeg: {result.returncode}')
        return result.stderr

    @staticmethod
    def loudness(file:str, start:float=0.0, seconds:float=sound_own_seconds)->Optional[float]:
        # in LUFS, None when nothing is heard
        told = Sounds._ffmpeg('-ss', f'{start:.3f}', '-t', f'{seconds:.3f}', '-i', file, '-map', '0:a:0', '-af', 'loudnorm=print_format=json', '-f', 'null', '-', level='info')
        try:
            value = float(json.loads(told[told.rindex('{'):told.rindex('}') + 1])['input_i'])
        except (ValueError, KeyError):
            return None
        return value if math.isfinite(value) and value > -70 else None

    @staticmethod
    def encode(source:str, target:str, seconds:float)->None:
        # each file as loud as the others: the volumes of the movie mean something. Raises RuntimeError
        value = Sounds.loudness(source, seconds=seconds)
        if value is None:
            error = legends['error_sound_silent']
            raise RuntimeError(error)
        filters = f'aformat=channel_layouts=mono|stereo,volume={min(40.0, sound_loudness - value):.2f}dB,alimiter=limit=0.89:level=disabled'
        Sounds._ffmpeg('-t', f'{seconds:.3f}', '-i', source, '-map', '0:a:0', '-map_metadata', '-1', '-af', filters, '-c:a', 'libmp3lame', '-q:a', '2', '-f', 'mp3', target)

    # ---------------------------------------------------------------------
    # what is made
    # ---------------------------------------------------------------------
    def items(self, scope:str|list='', kinds:Optional[list]=None)->list:
        # [(kind, scene)] heard in the movie. scope: everything, one scene id, one id_of(), or a list of them
        wanted = scope if isinstance(scope, list) else [scope]
        return [(kind, scene) for kind in self.kinds if kinds is None or kind in kinds for scene in self.scenes if (not scope or scene['id'] in wanted or Sounds.id_of(kind, scene) in wanted) and self.is_on(kind, scene)]

    @staticmethod
    def id_of(kind:str, scene:dict)->str:
        return f"{kind}:{scene['id']}"

    @staticmethod
    def sound(kind:str, scene:dict)->dict:
        return scene.setdefault(kind, Story.sound({}))

    def is_on(self, kind:str, scene:dict)->bool:
        return kind in self.kinds_of(scene) and self.setting(scene, f'{kind}_volume') > 0 and (scene.get(kind) or {}).get('on', True)

    def used(self, scene:dict)->dict:
        # what the movie needs of a scene: {kind: {"file", "volume"}} (lib/classes/soundtrack.py)
        return {kind: {"file": scene[kind]['file'], "volume": self.setting(scene, f'{kind}_volume')} for kind in self.kinds if self.is_on(kind, scene) and scene.get(kind) and self.path(scene[kind]['file'])}

    def source(self, kind:str, scene:dict)->str:
        # what the LLM writes the text from, in the language of the ebook. The ambience does not change while the story stays in a place:
        # the one of the first of these scenes
        if kind == 'ambience':
            i = next((i for i, other in enumerate(self.scenes) if other['id'] == scene['id']), 0)
            while i and Story.goes_on(self.scenes[i - 1], self.scenes[i]):
                i -= 1
                scene = self.scenes[i]
        shot = Story.shown(scene)[0]
        story = scene['title'] or shot['action'] or ' '.join(shot['sentences'])[:200]
        if kind == 'music':
            return scene['mood'] or story
        look = next((place['look'] for place in self.story.data['places'] if place['name'] == scene['place']), '')
        return '. '.join(value.strip(' .') for value in (scene['place'] or story, look, scene['time'], scene['mood']) if value)

    def text(self, kind:str, scene:dict)->str:
        # what is written already, else what the storyboard says in its own language
        sound = scene.get(kind)
        return (sound['text'] if sound and sound['text'] else self.source(kind, scene)).strip(' .')

    def prompt(self, kind:str, scene:dict, model:str)->str:
        # all the model reads
        if kind == 'music':
            return ', '.join((self.text(kind, scene), self.setting(scene, 'music_style') or music_styles[default_music_style], music_suffix))
        return f"{self.text(kind, scene)}. {sound_models[model]['suffix']}"

    def name(self, kind:str, scene:dict, model:str)->str:
        return f'{kind}_{self._digest(json.dumps([model, self.prompt(kind, scene, model), self.sound(kind, scene)["seed"], sound_seconds[kind]]))}.mp3'

    def correct(self, kind:str, scene:dict, text:str)->None:
        # the text of the user: of the scene as it is now, the LLM writes it again when the scene changes, or when it is empty
        self.sound(kind, scene).update({"text": text, "source": self._digest(self.source(kind, scene)) if text else ''})

    def is_done(self, kind:str, scene:dict)->bool:
        # the sound it has is the one to have, whichever model made it: Magenta does not run everywhere
        sound = scene.get(kind)
        if not sound or self.path(sound['file']) is None:
            return False
        if sound['locked'] or Sounds.is_own(sound):
            return True
        return sound['model'] in Sounds.models[kind] and os.path.basename(sound['file']) == self.name(kind, scene, sound['model'])

    def todo(self, scope:str='', kinds:Optional[list]=None)->list:
        # [(kind, scene)] to make
        return [(kind, scene) for kind, scene in self.items(scope, kinds) if not self.is_done(kind, scene)]

    def again(self, scope:str='')->None:
        # other ones from the same texts: the one of an id_of(), even when it is locked, else all of them but the locked ones and the
        # files of the user. When some are still to make, or to make again after a correction, only these are
        is_one = ':' in scope
        if not is_one and self.todo(scope):
            return
        for kind, scene in self.items(scope):
            sound = self.sound(kind, scene)
            if is_one:
                sound['locked'] = False
                if Sounds.is_own(sound):
                    sound['file'] = ''
            if self.is_done(kind, scene) and not sound['locked'] and not Sounds.is_own(sound):
                sound['seed'] += 1

    # ---------------------------------------------------------------------
    # texts, written by the LLM
    # ---------------------------------------------------------------------
    def unwritten(self)->list:
        # [(kind, scene)] whose text is not written yet, or from another scene than the one it is now
        found = []
        for kind, scene in self.items():
            sound = self.sound(kind, scene)
            digest = self._digest(self.source(kind, scene))
            if sound['text'] and sound['source'] is None:
                # written by hand in the file, from what the scene says now
                sound['source'] = digest
            if sound['source'] != digest and not (sound['locked'] and (sound['text'] or sound['file'])) and not Sounds.is_own(sound):
                found.append((kind, scene))
        return found

    def is_written(self)->bool:
        return not self.needs_style() and not self.unwritten()

    def needs_style(self)->bool:
        # the LLM has to pick the style of the music of the movie: a chapter has no other one
        return any(not self.setting(scene, 'music_style') for _, scene in self.items(kinds=['music']))

    def write(self, llm:LLMEngine, title:str, on_step:Callable[[float, str], None], warn:Callable[[str], None])->None:
        # each text from what the storyboard says, a few per request. Saved after each answer: cancelled, it goes on from there
        if self.needs_style():
            on_step(0.0, legends['msg_music_style'])
            styles = '\n'.join(f'- {name}: {instruments}' for name, instruments in music_styles.items())
            try:
                style = llm.ask(sound_system_prompt, music_style_prompt.format(title=self.story.about(title), moments=self._moments(), styles=styles), music_style_schema()).get('style')
            except (ValueError, LLMTruncated):
                style = default_music_style
            self.story.data['music_style'] = music_styles.get(style, music_styles[default_music_style])
        todo = self.unwritten()
        failed = 0
        done = 0
        for kind, asked in (('music', music_prompt), ('ambience', ambience_prompt)):
            # what is told twice is asked once
            sources = {}
            for scene in (scene for item_kind, scene in todo if item_kind == kind):
                sources.setdefault(self.source(kind, scene), []).append(scene)
            for start in range(0, len(sources), sound_llm_batch):
                keys = list(sources)[start:start + sound_llm_batch]
                on_step(done / len(todo), legends['msg_sound_texts'].format(idx=done + 1, total=len(todo)))
                answers = self._ask(llm, sound_system_prompt, lambda items, asked=asked: asked.format(items=items), {"text": 160}, keys, lambda key, answer: answer['text'].strip(' .') not in ('', key.strip(' .')))
                for key in keys:
                    # else what the storyboard says, in its own language: worse than English, better than nothing
                    text = answers[key]['text'].strip(' .,') if key in answers else key
                    failed += len(sources[key]) if key not in answers else 0
                    for scene in sources[key]:
                        sound = self.sound(kind, scene)
                        sound.update({"text": text, "source": self._digest(key)})
                        if not sound['seed']:
                            # the same at each run. Another chapter, another music of the same mood
                            sound['seed'] = int(self._digest(f"{key}{scene['chapter'] if kind == 'music' else ''}")[:7], 16) + 1
                    done += len(sources[key])
                self.story.save()
        if failed:
            warn(legends['msg_sound_texts_failed'].format(count=failed, total=len(todo)))

    # ---------------------------------------------------------------------
    # making
    # ---------------------------------------------------------------------
    def make(self, kind:str, engine:Any, on_step:Callable[[float, str], None], scope:str='')->tuple:
        # the missing ones of a kind with its engine (lib/classes/sound_engine.py), returns (sounds made, the ones that could not be)
        todo = [scene for _, scene in self.todo(scope, [kind])]
        os.makedirs(self.folder, exist_ok=True)
        is_missing = lambda name: not os.path.isfile(os.path.join(self.folder, name))
        total = len({name for name in (self.name(kind, scene, engine.model) for scene in todo) if is_missing(name)})
        made, seconds, failed = 0, 0.0, set()
        source = os.path.join(self.folder, f'{uuid.uuid4().hex}.wav')
        try:
            for scene in todo:
                sound = self.sound(kind, scene)
                name = self.name(kind, scene, engine.model)
                if name not in failed and is_missing(name):
                    left = f" ({Pictures.duration(seconds / made * (total - made - len(failed)))})" if made else ''
                    share = (made + len(failed)) / max(1, total)
                    desc = legends[f'msg_{kind}_making'].format(idx=min(total, made + len(failed) + 1), total=total) + left
                    on_step(share, desc)
                    started = time.monotonic()
                    try:
                        engine.make(self.prompt(kind, scene, engine.model), source, sound['seed'], sound_seconds[kind], desc, lambda value, share=share, desc=desc: on_step(share + value / max(1, total), desc))
                        # the engine may have changed its model
                        name = self.name(kind, scene, engine.model)
                        Sounds.encode(source, f'{os.path.join(self.folder, name)}.part', sound_seconds[kind])
                        os.replace(f'{os.path.join(self.folder, name)}.part', os.path.join(self.folder, name))
                        made += 1
                        seconds += time.monotonic() - started
                    except (ValueError, RuntimeError) as e:
                        if isinstance(e, RuntimeError) and engine.is_dead():
                            raise
                        failed.add(name)
                        print(f'Sounds.make(): {Sounds.id_of(kind, scene)}: {e}')
                        if len(failed) > 2 and not made:
                            raise RuntimeError(str(e)) from e
                if name in failed:
                    # another seed at the next run
                    sound['seed'] += 1
                else:
                    sound.update({"file": self.relative(name), "model": engine.model})
        finally:
            self.story.save()
            for name in os.listdir(self.folder):
                if name.endswith('.part') or name.startswith(os.path.basename(source)[:32]):
                    os.remove(os.path.join(self.folder, name))
        return made, len(failed)
