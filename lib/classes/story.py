import os, json, uuid, hashlib, difflib
import regex as re

from collections import Counter
from typing import Any, Callable, Optional
from lib.classes.llm_engine import LLMEngine, LLMTruncated
from lib.conf_llm import (
    story_passage_bytes, story_known_max, story_sheets_batch, story_role_share, story_roles, story_genders, story_ages, story_empty,
    story_kinds, story_framings, story_somebody, story_prompt_letters, story_prompt_seconds, story_prompt_max, story_weights, story_outlines, story_length_max,
    story_line_letters, story_age_years, story_ages_batch, story_ages_bytes, story_extracts, story_extract_bytes, story_ages_prompt, story_ages_schema, story_parts, story_acts_min, story_mentions_min, story_mentions_often, story_passages_few, story_alias_words, story_first_person_of, story_passage_prompt, story_same_prompt, story_sheets_prompt, story_passage_schema, story_same_schema, story_sheets_schema
)
from lib.conf_ebook import ebook_types, ebook_type_auto, default_ebook_type, ebook_prompts, ebook_type_extract, ebook_type_places, ebook_type_system_prompt, ebook_type_prompt, ebook_type_schema
from lib.conf_image import image_styles, image_style_auto, image_texts_schema
from lib.conf_lang import abbreviations_mapping
from lib.conf_models import SML_TAG_PATTERN
from lib.conf_motion import motion_modes, movie_motions
from lib.conf_sound import movie_sounds, music_styles, sound_extensions, sound_volume_max, default_sound_volume
from lib.conf_story import chapter_options, chapter_auto
from lib.lang import legends

# text fields of a character sheet, written by the LLM in the language of the ebook
sheet_fields = ['appearance', 'personality', 'voice']
# what is heard under the voices of a scene
sound_fields = ['music', 'ambience']

class AnswerCache:
    # answers of the LLM already given, one per line: a reading cancelled or crashed goes on from there
    def __init__(self, path:str)->None:
        self.path = path
        self.answers = {}
        try:
            with open(path, 'r', encoding='utf-8') as f:
                for line in f:
                    try:
                        item = json.loads(line)
                        self.answers[item['key']] = item['answer']
                    except (ValueError, KeyError, TypeError):
                        # the line being written when e2v was stopped
                        continue
        except OSError:
            pass

    def get(self, key:str)->Optional[dict]:
        return self.answers.get(key)

    def put(self, key:str, answer:dict)->None:
        self.answers[key] = answer
        with open(self.path, 'a', encoding='utf-8') as f:
            f.write(json.dumps({'key': key, 'answer': answer}, ensure_ascii=False) + '\n')

    def forget(self)->None:
        # a new reading must not give the same answers again
        self.answers = {}
        try:
            os.unlink(self.path)
        except FileNotFoundError:
            pass

class StoryFiles:
    # A folder of a story beside its file, the one of its pictures or of its sounds. In the interface no other file than the
    # ones of the folder is read: an uploaded story file could name any file of the server
    def __init__(self, story:'Story', name:str, chapters:list, is_gui_process:bool)->None:
        # chapters: the ones in the movie
        self.story = story
        self.is_gui_process = is_gui_process
        self.folder = f'{os.path.splitext(os.path.abspath(story.path))[0]}_{name}'
        self.scenes = [scene for scene in story.data['scenes'] if scene['chapter'] in chapters and Story.shown(scene)]

    def path(self, file:str)->Optional[str]:
        # None when it cannot be used: gone, or not in the folder in the interface
        path = os.path.normpath(os.path.join(os.path.dirname(self.folder), file.replace('\\', '/') if not os.path.isfile(file) else file))
        if self.is_gui_process and os.path.dirname(os.path.realpath(path)) != os.path.realpath(self.folder):
            return None
        return path if file and os.path.isfile(path) else None

    def relative(self, name:str)->str:
        # as the story file has it: both can be moved together
        return f'{os.path.basename(self.folder)}/{name}'

    @staticmethod
    def _digest(text:str)->str:
        return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]

    def _moments(self)->str:
        # what happens, some moments from the first to the last one
        actions = list(dict.fromkeys(shot['action'] for scene in self.scenes for shot in Story.shown(scene) if shot['action']))
        step = max(1, len(actions) // 15)
        return ' '.join(actions[::step][:15])[:1500]

    @staticmethod
    def _ask(llm:LLMEngine, system:str, prompt:Callable[[str], str], fields:dict, keys:list, is_usable:Callable[[str, dict], bool])->dict:
        # {key: {field: English}}. What is missing or not usable is asked again in two halves, down to a single one, then left out
        found = {}
        try:
            answer = llm.ask(system, prompt('\n'.join(f'[{i + 1}] {key}' for i, key in enumerate(keys))), image_texts_schema(len(keys), fields))
            for i, key in enumerate(keys):
                item = answer.get(str(i + 1))
                if not isinstance(item, dict):
                    continue
                item = {field: ' '.join(str(item.get(field) or '').split()) for field in fields}
                if any(item.values()) and is_usable(key, item):
                    found[key] = item
        except (ValueError, LLMTruncated) as e:
            print(f'StoryFiles._ask(): {type(e).__name__} {e}')
        missing = [key for key in keys if key not in found]
        if missing and len(keys) > 1:
            half = (len(missing) + 1) // 2
            for part in (missing[:half], missing[half:]):
                if part:
                    found.update(StoryFiles._ask(llm, system, prompt, fields, part, is_usable))
        return found

class Story:
    # The movie's project file of one ebook, the same one for the interface and the headless mode: a JSON the user may edit.
    # {"version", "title", "language" (ISO 639-3), "model", "text_hash" (the text it was made from), "characters": [{"id", "name", "aliases",
    # "role", "gender", "age", "appearance", "personality", "voice", "narrator", "keep", "locked", "mentions"}],
    # "dialogue": [{"id", "chapter", "speaker", "text", "spans", "locked"}], "dialogue_texts": {chapter: digest}, "dialogue_hash",
    # "narrate", "narrate_speeches", "voices": [{"name", "file", "sheet", "locked"}], "image_style",
    # "places": [{"name", "look", "locked"}], "movie_length", "scenes": [{"id", "chapter", "title", "summary", "place", "time", "mood", "staging", "weight",
    # "outline", "outline_locked", "characters", "locked", "shots": [{"id", "kind", "speaker", "spoken", "characters", "framing", "action", "sentences"}]}]}
    # locked: the LLM never changes this character, place or scene. keep false: not in the movie, and not found again by the
    # next reading. narrator: the character telling the story, nobody has it when the narrator is an off voice.
    # dialogue: who says each line of the ebook, read before the characters (lib/classes/dialogue.py): the shots get their speaker there.
    # spans: where its words are, in letters() from the beginning of the chapter. dialogue_texts: the chapters it was read in. dialogue_hash: the lines
    # the shots were last made from.
    # movie_length: the minutes the user wants, 0 the whole ebook, "fitted" the ones the outline of a scene was made for. outline: what the movie has of a scene, one of story_outlines, the user's
    # choice when "outline_locked" is true. weight: what the story loses without it (lib/classes/outline.py). A shot with "keep" false is
    # left out of a scene to shorten. All of them stay in the file, see shown(). "draft" true: nobody told yet what a shot shows.
    # staging: how the scene is played, what its shots are told from.
    # spoken: the words of the speaker in the text of a shot, without "said Alice", all the text when empty.
    # voices: who reads with which file (lib/classes/voices.py). narrate_speeches false: only the words of the speaker are read.
    # A shot of the kind "prompt" is shown for its "seconds" and nobody reads it: its text is what the image model and the video
    # model are told. "tag": the seconds of the [prompt] its text is in, in the ebook, 0 without. narrate false: no narration is read.
    # ebook_type: how it was read, one of ebook_types (lib/conf_ebook.py). "ebook_type_auto": what the LLM told, see type_of(). "left_characters":
    # the ids of the ones a type without characters has left out, see set_type().
    # image_style: the one of the movie. "image_style_auto", when the user gave it: the one it took the place of, see set_style().
    # chapter_options: {"2": {one of chapter_options (lib/conf_story.py): its value}}, what the second chapter has of its own, the rest is as the movie.
    # Once drawn, a character, a place and a shot also have their "picture": {"text", "source", "seed", "model", "file", "locked"}.
    # The one of a character or of a place is in the style of the movie, "styled" has the ones in the style of a chapter: {style: {"seed", "model",
    # "file", "locked"}}, their text is the one of "picture". A scene has its "light": {"text", "source"} (lib/classes/pictures.py). "motion": {"mode", "text", "source", "seed"} is how a
    # shot moves in the movie, and what the video model reads of it (lib/classes/motion.py). "music" and "ambience" are what is heard
    # under the voices of a scene, like a picture, "on" false: nothing. "music_style", "music_volume" and "ambience_volume" (percent)
    # are for the whole movie (lib/classes/sounds.py).
    # The scenes name the characters. No numbers to keep in order: a shot is the pieces of text of its "sentences", moving one
    # to the next shot is moving its line (lib/classes/scenes.py finds them back in the ebook).
    # The LLM never writes the text of the ebook, only what is said about it
    version = 1

    def __init__(self, path:str, cache_path:str)->None:
        self.path = path
        self.cache_path = cache_path
        self.data = {"version": Story.version, "title": "", "language": "", "model": "", "text_hash": "", "narrate": True, "narrate_speeches": True, "characters": [], "dialogue": [], "dialogue_texts": {}, "dialogue_hash": "", "voices": [], "ebook_type": "", "image_style": "", "chapter_options": {}, "music_style": "", "music_volume": default_sound_volume, "ambience_volume": default_sound_volume, "places": [], "movie_length": 0, "scenes": []}

    # ---------------------------------------------------------------------
    # file
    # ---------------------------------------------------------------------
    def load(self)->bool:
        # False when there is no file yet. Raises ValueError, telling what to correct: the user may have written it
        if not os.path.isfile(self.path):
            return False
        try:
            with open(self.path, 'r', encoding='utf-8-sig') as f:
                data = json.load(f)
        except ValueError as e:
            error = legends['error_story_file'].format(file=self.path, error=e)
            raise ValueError(error) from e
        if not isinstance(data, dict) or not isinstance(data.get('characters', []), list):
            error = legends['error_story_file'].format(file=self.path, error='{"characters": [...]}')
            raise ValueError(error)
        characters = []
        for idx, item in enumerate(data.get('characters', [])):
            try:
                characters.append(Story.character(item))
            except ValueError as e:
                error = legends['error_story_file'].format(file=self.path, error=f'characters[{idx}]: {e}')
                raise ValueError(error) from e
        try:
            Story.check(characters)
        except ValueError as e:
            error = legends['error_story_file'].format(file=self.path, error=e)
            raise ValueError(error) from e
        try:
            narrated = {field: Story._flag(data, field, True) for field in ('narrate', 'narrate_speeches')}
            volumes = {f'{field}_volume': Story._volume(data, f'{field}_volume') for field in sound_fields}
            length = Story.movie_length(data.get('movie_length') or 0)
            options = Story.chapter_options(data.get('chapter_options') or {})
            ebook_type = Story.ebook_type(data.get('ebook_type'))
        except ValueError as e:
            error = legends['error_story_file'].format(file=self.path, error=e)
            raise ValueError(error) from e
        scenes, places, voices, dialogue = [], [], [], []
        for field, items, make in (('dialogue', dialogue, lambda item: Story.line(item, characters)), ('voices', voices, lambda item: Story.voice(item, characters)), ('places', places, Story.place), ('scenes', scenes, lambda item: Story.scene(item, characters))):
            values = data.get(field) or []
            if not isinstance(values, list):
                error = legends['error_story_file'].format(file=self.path, error=f'{{"{field}": [...]}}')
                raise ValueError(error)
            for idx, item in enumerate(values):
                try:
                    items.append(make(item))
                except ValueError as e:
                    error = legends['error_story_file'].format(file=self.path, error=f'{field}[{idx}]{"." if str(e).startswith("shots[") else ": "}{e}')
                    raise ValueError(error) from e
        # what a newer version added to the file is kept
        self.data.update({k: v for k, v in data.items() if k not in ('version', *narrated, 'characters', 'dialogue', 'dialogue_texts', 'voices', 'ebook_type', 'image_style', 'chapter_options', 'music_style', 'places', 'movie_length', 'scenes', *volumes)})
        # one voice each, the first one of the file
        voices = list({voice['name']: voice for voice in reversed(voices)}.values())[::-1]
        styles = {"image_style": Story.style(data.get('image_style')), "music_style": Story.music_style(data.get('music_style'))}
        dialogue.sort(key=lambda line: (line['chapter'], line['spans'][0][0]))
        digests = data.get('dialogue_texts') if isinstance(data.get('dialogue_texts'), dict) else {}
        self.data.update({**narrated, "characters": characters, "dialogue": dialogue, "dialogue_texts": digests, "voices": voices, "ebook_type": ebook_type, **styles, "chapter_options": options, **volumes, "places": places, "movie_length": length, "scenes": scenes})
        self.tidy_scenes()
        return True

    def save(self)->None:
        os.makedirs(os.path.dirname(os.path.abspath(self.path)), exist_ok=True)
        # never half a file: the user's corrections are in it
        tmp_path = f'{self.path}.tmp'
        with open(tmp_path, 'w', encoding='utf-8') as f:
            json.dump(self.data, f, ensure_ascii=False, indent=2)
        os.replace(tmp_path, self.path)

    @staticmethod
    def character(item:Any)->dict:
        # a character with every field: missing ones by default, a wrong one raises ValueError
        if not isinstance(item, dict) or not str(item.get('name') or '').strip():
            error = legends['error_story_name']
            raise ValueError(error)
        character = {"id": str(item.get('id') or uuid.uuid4().hex[:8]), "name": ' '.join(str(item['name']).split())}
        aliases = item.get('aliases') or []
        if isinstance(aliases, str):
            aliases = aliases.split(',')
        if not isinstance(aliases, list):
            error = legends['error_story_value'].format(field='aliases', value=aliases, values='["...", "..."]')
            raise ValueError(error)
        character['aliases'] = [a for a in dict.fromkeys(' '.join(str(alias).split()) for alias in aliases) if a and a != character['name']]
        for field, values, default in (('role', story_roles, 'secondary'), ('gender', story_genders, 'unknown'), ('age', story_ages, 'unknown')):
            value = str(item.get(field) or default).strip().lower()
            if value not in values:
                error = legends['error_story_value'].format(field=field, value=item[field], values=', '.join(values))
                raise ValueError(error)
            character[field] = value
        for field in sheet_fields:
            character[field] = ' '.join(str(item.get(field) or '').split())
        for field, default in (('narrator', False), ('keep', True), ('locked', False)):
            character[field] = Story._flag(item, field, default)
        try:
            character['mentions'] = max(0, int(item.get('mentions') or 0))
        except (TypeError, ValueError):
            character['mentions'] = 0
        return {**character, **Story._picture_of(item), **Story._styled_of(item)}

    @staticmethod
    def place(item:Any)->dict:
        if not isinstance(item, dict) or not str(item.get('name') or '').strip():
            error = legends['error_story_place']
            raise ValueError(error)
        return {"name": ' '.join(str(item['name']).split()), "look": ' '.join(str(item.get('look') or '').split()), "locked": Story._flag(item, 'locked', False), **Story._picture_of(item), **Story._styled_of(item)}

    @staticmethod
    def picture(item:Any)->dict:
        # a picture with every field, or only its file. source: the digest of what the text was written from, None in a file
        # written by hand
        item = {"file": item} if isinstance(item, str) else item
        if not isinstance(item, dict):
            error = legends['error_story_picture']
            raise ValueError(error)
        source = item.get('source')
        text = ' '.join(str(item.get('text') or '').split())
        try:
            seed = max(0, int(item.get('seed') or 0))
        except (TypeError, ValueError) as e:
            error = legends['error_story_value'].format(field='seed', value=item['seed'], values='1, 2, 3...')
            raise ValueError(error) from e
        return {
            "text": text, "source": source if isinstance(source, str) else None if text else '', "seed": seed, "model": str(item.get('model') or ''),
            "file": str(item.get('file') or '').strip(), "locked": Story._flag(item, 'locked', False)
        }

    @staticmethod
    def _picture_of(item:dict)->dict:
        # the field of a character, a place or a shot, none before the first picture
        return {"picture": Story.picture(item['picture'])} if item.get('picture') else {}

    @staticmethod
    def styled(item:Any)->dict:
        # the picture of a character or of a place in the style of a chapter: no text, it is the one of its "picture"
        picture = Story.picture(item)
        return {field: picture[field] for field in ('seed', 'model', 'file', 'locked')}

    @staticmethod
    def _styled_of(item:dict)->dict:
        # the field of a character or of a place, none while every chapter has the style of the movie
        styled = item.get('styled') or {}
        if not isinstance(styled, dict):
            error = legends['error_story_value'].format(field='styled', value=styled, values='{"...": {"file": "..."}}')
            raise ValueError(error)
        styled = {Story.style(style): Story.styled(picture) for style, picture in styled.items() if Story.style(style) and picture}
        return {"styled": styled} if styled else {}

    # ---------------------------------------------------------------------
    # the type of the ebook
    # ---------------------------------------------------------------------
    @staticmethod
    def ebook_type(value:Any)->str:
        # empty: not known yet. Raises ValueError
        value = str(value or '').strip().lower()
        if value not in ('', ebook_type_auto, *ebook_types):
            error = legends['error_story_value'].format(field='ebook_type', value=value, values=', '.join((ebook_type_auto, *ebook_types)))
            raise ValueError(error)
        return '' if value == ebook_type_auto else value

    @property
    def kind(self)->dict:
        return ebook_types[self.data['ebook_type'] or default_ebook_type]

    def prompt(self, name:str)->str:
        # what a request asks for this type of ebook, one of ebook_prompts. The rule of the type is before the last one of its system prompt
        prompt, guide = ebook_prompts[self.kind['prompts']][name], self.kind['guide']
        if not guide or not name.endswith('_system'):
            return prompt
        head, answer, tail = prompt.rpartition('- Answer in JSON')
        return f'{head}- {guide}\n{answer}{tail}' if answer else f'{prompt} {guide}'

    def about(self, title:str)->str:
        # the title for the LLM that picks a style, with the type of the ebook
        return f"{title} ({self.kind['hint']})" if self.kind['guide'] else title

    def type_of(self, value:str, is_auto_back:bool)->str:
        # the type to read it as, value: the one of the user. Automatic: what the LLM told, empty when it has to be asked. Without the option
        # (not is_auto_back) the project file has it
        value, known = Story.ebook_type(value), self.data['ebook_type']
        if value or (known and not is_auto_back):
            return value or known
        if 'ebook_type_auto' not in self.data and not known and (self.data['scenes'] or self.data['dialogue'] or self.data['text_hash']):
            # read before there were types
            self.data['ebook_type_auto'] = default_ebook_type
        return Story.ebook_type(self.data.get('ebook_type_auto'))

    def read_type(self, llm:LLMEngine, texts:list, title:str, on_step:Callable[[float, str], None])->None:
        # what the LLM tells of a few extracts
        on_step(0.0, legends['msg_ebook_type_reading'])
        text = ' '.join(texts)
        extracts = [text]
        if len(text) > ebook_type_extract * 5:
            # from a whole word on, where there are spaces
            starts = [round(len(text) * place) for place in ebook_type_places]
            extracts = [text[max(start, text.find(' ', start, start + 40) + 1):start + ebook_type_extract] for start in starts]
        prompt = ebook_type_prompt.format(title=title, extracts='\n\n'.join(f'"""\n{extract}\n"""' for extract in extracts), types='\n'.join(f"- {name}: {cfg['hint']}" for name, cfg in ebook_types.items()))
        try:
            found = llm.ask(ebook_type_system_prompt, prompt, ebook_type_schema()).get('type')
        except (ValueError, LLMTruncated) as e:
            print(f'Story.read_type(): {e}')
            found = None
        self.data['ebook_type_auto'] = found if found in ebook_types else default_ebook_type

    def set_type(self, value:str)->bool:
        # returns whether it was read as another type: its dialogue, its characters and its scenes are read again then, but the ones the user locked
        known, self.data['ebook_type'] = self.data['ebook_type'] or (default_ebook_type if self.data['scenes'] or self.data['dialogue'] or self.data['text_hash'] else value), value
        if known == value:
            return False
        self.data.update({"text_hash": '', "dialogue_texts": {}, "scenes": [scene for scene in self.data['scenes'] if scene['locked'] or scene['outline_locked']]})
        self.tidy_scenes()
        # 🡆 has locked every character: in a type without any they are out of the movie, and back in it with a type that has some
        left = self.data.pop('left_characters', [])
        if self.kind['has_people']:
            for character in self.data['characters']:
                character['keep'] = character['keep'] or character['id'] in left
        else:
            speakers = {line['speaker'] for line in self.data['dialogue'] if line['locked']}
            for character in [c for c in self.data['characters'] if c['locked'] and c['keep'] and c['name'] not in speakers]:
                character['keep'] = False
                left.append(character['id'])
            self.data['left_characters'] = left
        return True

    def leave_people(self, texts:list, title:str)->None:
        # nobody speaks nor plays in this type of ebook: only who the user wants there stays
        self.data['dialogue'] = [line for line in self.data['dialogue'] if line['locked']]
        names = {line['speaker'] for line in self.data['dialogue']} | {c['name'] for c in self.fixed()}
        for character in [c for c in self.data['characters'] if c['name'] not in names]:
            self.remove(character['id'])
        self.data.update({"title": title, "text_hash": Story.text_hash(texts), "dialogue_texts": {}})

    @staticmethod
    def style(value:Any)->str:
        # the words of a style, given by its name or by the user. Empty: automatic
        value = ' '.join(str(value or '').split())
        return '' if value.lower() == image_style_auto else image_styles.get(value.lower(), value)

    @staticmethod
    def music_style(value:Any)->str:
        # the instruments of a style of music, like style()
        value = ' '.join(str(value or '').split())
        return '' if value.lower() == chapter_auto else music_styles.get(value.lower().replace(' ', '_'), value)

    def set_style(self, value:str, is_auto_back:bool)->bool:
        # the style the user gives to the movie. Automatic again (is_auto_back), the one it took the place of comes back: picked by the
        # LLM, or still to pick. Returns whether it changes
        style = Story.style(value)
        if style and style != self.data['image_style']:
            self.data.setdefault('image_style_auto', self.data['image_style'])
            self.data['image_style'] = style
            return True
        if not style and is_auto_back and 'image_style_auto' in self.data:
            self.data['image_style'] = Story.style(self.data.pop('image_style_auto'))
            return True
        return False

    @staticmethod
    def chapter_options(value:Any)->dict:
        # {"2": {option: value}}, only the chapters with something of their own. Raises ValueError
        def check(is_right:bool, field:str, value:Any, values:str)->None:
            if not is_right:
                error = legends['error_story_value'].format(field=field, value=value, values=values)
                raise ValueError(error)

        example = '{"2": {"image_style": "cartoon", "movie_motion": "speech"}}'
        check(isinstance(value, dict), 'chapter_options', value, example)
        found = {}
        for number, options in value.items():
            check(str(number).strip().isdecimal() and int(number) > 0 and isinstance(options or {}, dict), 'chapter_options', {number: options}, example)
            own = {}
            for option, given in (options or {}).items():
                check(option in chapter_options, 'chapter_options', option, ', '.join(chapter_options))
                if given in (None, '', chapter_auto):
                    continue
                if option.endswith('_style'):
                    given = Story.style(given) if option == 'image_style' else Story.music_style(given)
                elif option.endswith('_volume'):
                    given = Story._volume({option: given}, option)
                else:
                    known = movie_motions if option == 'movie_motion' else list(movie_sounds)
                    check(given in known, option, given, ', '.join((chapter_auto, *known)))
                # a volume of 0 is one
                if given != '':
                    own[option] = given
            if own:
                found[str(int(number))] = own
        return {number: found[number] for number in sorted(found, key=int)}

    def option(self, chapter:int, option:str)->str|int:
        # what a chapter has of its own, one of chapter_options, '': as the movie
        return self.data['chapter_options'].get(str(chapter), {}).get(option, '')

    def set_option(self, chapter:int, option:str, value:str|int|None)->None:
        # chapter_auto or empty: as the movie again. Raises ValueError
        options = self.data['chapter_options']
        self.data['chapter_options'] = Story.chapter_options({**options, str(chapter): {**options.get(str(chapter), {}), option: value}})

    @staticmethod
    def motion(item:Any)->dict:
        # how a shot moves with every field, or only its mode, or only its text
        if isinstance(item, str):
            item = {"mode": item} if item.strip().lower() in motion_modes else {"text": item}
        if not isinstance(item, dict):
            error = legends['error_story_motion'].format(modes=', '.join(motion_modes))
            raise ValueError(error)
        mode = str(item.get('mode') or motion_modes[0]).strip().lower()
        if mode not in motion_modes:
            error = legends['error_story_value'].format(field='mode', value=item['mode'], values=', '.join(motion_modes))
            raise ValueError(error)
        field = Story.picture({key: item.get(key) for key in ('text', 'source', 'seed')})
        return {"mode": mode, "text": field['text'], "source": field['source'], "seed": field['seed']}

    @staticmethod
    def sound(item:Any)->dict:
        # what is heard under a scene with every field, or only its file, its text, or false for none
        if isinstance(item, bool):
            item = {"on": item}
        elif isinstance(item, str) and not item.strip().lower().endswith(sound_extensions):
            item = {"text": item}
        if not isinstance(item, (dict, str)):
            error = legends['error_story_sound']
            raise ValueError(error)
        return {**Story.picture(item), "on": Story._flag(item, 'on', True) if isinstance(item, dict) else True}

    @staticmethod
    def _volume(item:dict, field:str)->int:
        value = item.get(field)
        try:
            volume = default_sound_volume if value is None else round(float(value))
        except (TypeError, ValueError, OverflowError):
            volume = -1
        if isinstance(value, bool) or not 0 <= volume <= sound_volume_max:
            error = legends['error_story_value'].format(field=field, value=value, values=f'0-{sound_volume_max}')
            raise ValueError(error)
        return volume

    @staticmethod
    def movie_length(value:Any)->int:
        # the minutes of the movie the user wants, 0 for the whole ebook. Raises ValueError
        try:
            minutes = round(float(value))
        except (TypeError, ValueError, OverflowError):
            minutes = -1
        if isinstance(value, bool) or not 0 <= minutes <= story_length_max:
            error = legends['error_story_value'].format(field='movie_length', value=value, values=f'0-{story_length_max}')
            raise ValueError(error)
        return minutes

    @staticmethod
    def voice(item:Any, characters:list)->dict:
        # the voice of a character, of story_somebody, or of the off voice: the one without a name. sheet: what it was picked
        # for, None in a file written by hand
        if not isinstance(item, dict) or not isinstance(item.get('name'), str):
            error = legends['error_story_voice']
            raise ValueError(error)
        name = ' '.join(item['name'].split())
        if name and name != story_somebody:
            name = Story._names([name], characters)[0]
        sheet = item.get('sheet')
        return {"name": name, "file": str(item.get('file') or '').strip(), "sheet": sheet if isinstance(sheet, str) else None, "locked": Story._flag(item, 'locked', False)}

    @staticmethod
    def line(item:Any, characters:list)->dict:
        # a line of the dialogue. speaker: a character, story_somebody, or empty for what the narrator reads
        spans = item.get('spans') if isinstance(item, dict) else None
        if not isinstance(spans, list) or not spans or not all(isinstance(span, list) and len(span) == 2 and all(type(n) is int for n in span) and 0 <= span[0] < span[1] for span in spans):
            error = legends['error_story_line']
            raise ValueError(error)
        speaker = ' '.join(str(item.get('speaker') or '').split())
        if speaker and speaker != story_somebody and not any(c['name'] == speaker for c in characters):
            speaker = Story._names([speaker], characters)[0]
        try:
            chapter = max(1, int(item.get('chapter') or 1))
        except (TypeError, ValueError):
            chapter = 1
        return {"id": str(item.get('id') or uuid.uuid4().hex[:8]), "chapter": chapter, "speaker": speaker, "text": ' '.join(str(item.get('text') or '').split()), "spans": sorted(spans), "locked": Story._flag(item, 'locked', False)}

    @staticmethod
    def scene(item:Any, characters:list)->dict:
        # a scene with every field, its characters by their names. Wrong values raise ValueError, like character()
        if not isinstance(item, dict) or not isinstance(item.get('shots'), list):
            error = legends['error_story_shots']
            raise ValueError(error)
        scene = {"id": str(item.get('id') or uuid.uuid4().hex[:8])}
        try:
            scene['chapter'] = max(1, int(item.get('chapter') or 1))
        except (TypeError, ValueError):
            scene['chapter'] = 1
        for field in ('title', 'summary', 'place', 'time', 'mood', 'staging'):
            scene[field] = ' '.join(str(item.get(field) or '').split())
        for field, values, default in (('weight', ['', *story_weights], ''), ('outline', story_outlines, story_outlines[0])):
            scene[field] = str(item.get(field) or default).strip().lower()
            if scene[field] not in values:
                error = legends['error_story_value'].format(field=field, value=item[field], values=', '.join(value for value in values if value))
                raise ValueError(error)
        scene['outline_locked'] = Story._flag(item, 'outline_locked', False)
        if item.get('fitted') is not None:
            scene['fitted'] = Story.movie_length(item['fitted'])
        scene['characters'] = Story._names(item.get('characters'), characters)
        scene['locked'] = Story._flag(item, 'locked', False)
        if isinstance(item.get('light'), dict):
            light = Story.picture(item['light'])
            scene['light'] = {"text": light['text'], "source": light['source']}
        for field in sound_fields:
            if item.get(field) not in (None, '', {}):
                try:
                    scene[field] = Story.sound(item[field])
                except ValueError as e:
                    error = f'{field}: {e}'
                    raise ValueError(error) from e
        scene['shots'] = []
        for idx, shot in enumerate(item['shots']):
            try:
                scene['shots'].append(Story.shot(shot, characters))
            except ValueError as e:
                error = f'shots[{idx}]: {e}'
                raise ValueError(error) from e
        return scene

    @staticmethod
    def shot(item:Any, characters:list)->dict:
        sentences = item.get('sentences') if isinstance(item, dict) else None
        sentences = [sentences] if isinstance(sentences, str) else sentences
        if not isinstance(sentences, list):
            error = legends['error_story_sentences']
            raise ValueError(error)
        sentences = [text for text in (' '.join(str(s).split()) for s in sentences) if text]
        speaker = ' '.join(str(item.get('speaker') or '').split())
        if speaker and speaker != story_somebody:
            speaker = Story._names([speaker], characters)[0]
        shot = {"id": str(item.get('id') or uuid.uuid4().hex[:8])}
        for field, values, default in (('kind', story_kinds, 'speech' if speaker else 'narration'), ('framing', story_framings, 'medium')):
            shot[field] = str(item.get(field) or default).strip().lower()
            if field == 'kind' and (shot[field] == 'silent' or item.get('tag') is not None):
                # silent: its name in the first version. The [prompt] of the ebook decides for the text in it
                shot[field] = 'prompt'
            if shot[field] not in values:
                error = legends['error_story_value'].format(field=field, value=item[field], values=', '.join(values))
                raise ValueError(error)
        # nobody speaks in a narration, somebody does in a speech and in a thought
        shot['speaker'] = '' if shot['kind'] in ('narration', 'prompt') else speaker or story_somebody
        spoken = ' '.join(str(item.get('spoken') or '').split()) if shot['speaker'] else ''
        shot['spoken'] = Story.find_spoken(spoken, sentences)
        if spoken and shot['spoken'] is None:
            error = legends['error_story_spoken'].format(words=spoken)
            raise ValueError(error)
        shot['characters'] = Story._names(item.get('characters'), characters)
        shot['action'] = ' '.join(str(item.get('action') or '').split())
        shot['sentences'] = sentences
        prompt = {"seconds": Story._seconds(item, sentences)} if shot['kind'] == 'prompt' else {}
        if item.get('tag') is not None:
            prompt['tag'] = float(item['tag']) if isinstance(item['tag'], (int, float)) else 0.0
        # only the ones that are not as most shots
        flags = {field: value for field, value, default in (('keep', Story._flag(item, 'keep', True), True), ('draft', Story._flag(item, 'draft', False), False)) if value != default}
        # in this order in the file
        return {**{field: shot[field] for field in ('id', 'kind')}, **flags, **prompt, **{field: shot[field] for field in ('speaker', 'spoken', 'characters', 'framing', 'action', 'sentences')}, **Story._picture_of(item), **({"motion": Story.motion(item['motion'])} if item.get('motion') else {})}

    @staticmethod
    def goes_on(before:dict, scene:dict)->bool:
        # the same place at the same time, whoever comes and goes. A time that is not told is no other time
        (place, time), (other_place, other_time) = ([Story.key(item.get(field) or '') for field in ('place', 'time')] for item in (before, scene))
        return before.get('chapter') == scene.get('chapter') and bool(place) and place == other_place and (time == other_time or not time or not other_time)

    @staticmethod
    def is_shown(scene:dict, shot:dict)->bool:
        # is this shot in the movie, or did the outline leave it out
        return scene['outline'] == 'keep' or (scene['outline'] == 'shorten' and shot.get('keep', True))

    @staticmethod
    def shown(scene:dict)->list:
        # the shots of a scene the movie has, none of a scene left out
        return [shot for shot in scene['shots'] if Story.is_shown(scene, shot)]

    @staticmethod
    def pick(scene:dict, ids:list)->None:
        # only these shots of a scene are in the movie
        for shot in scene['shots']:
            shot.pop('keep', None)
            if shot['id'] not in ids:
                shot['keep'] = False
        kept = len([shot for shot in scene['shots'] if shot.get('keep', True)])
        scene['outline'] = 'keep' if kept == len(scene['shots']) else 'shorten' if kept else 'leave_out'
        if kept in (0, len(scene['shots'])):
            # told by the scene
            for shot in scene['shots']:
                shot.pop('keep', None)

    @staticmethod
    def _seconds(item:dict, sentences:list)->float:
        value = item.get('seconds')
        if value is None:
            return Story.prompt_seconds(sentences)
        try:
            seconds = round(float(value), 1)
        except (TypeError, ValueError, OverflowError):
            seconds = 0.0
        if isinstance(value, bool) or not 1 <= seconds <= story_prompt_max:
            error = legends['error_story_value'].format(field='seconds', value=value, values=f'1-{story_prompt_max}')
            raise ValueError(error)
        return seconds

    @staticmethod
    def prompt_seconds(sentences:list)->float:
        # how long a text nobody reads is on screen, when nobody told
        shortest, longest = story_prompt_seconds
        return round(min(max(len(''.join(sentences)) / story_prompt_letters, shortest), longest), 1)

    def silence(self, shot:dict)->Optional[float]:
        # the seconds of a shot nobody reads, None when it is read
        if shot['kind'] == 'prompt':
            return shot['seconds']
        return Story.prompt_seconds(shot['sentences']) if shot['kind'] == 'narration' and not self.data['narrate'] else None

    @staticmethod
    def _flag(item:dict, field:str, default:bool)->bool:
        value = item.get(field, default)
        if not isinstance(value, bool):
            error = legends['error_story_value'].format(field=field, value=value, values='true, false')
            raise ValueError(error)
        return value

    @staticmethod
    def _names(names:Any, characters:list)->list:
        # the names of characters as their sheets write them, another name of theirs is one too
        names = names or []
        if isinstance(names, str):
            names = names.split(',')
        if not isinstance(names, list):
            error = legends['error_story_value'].format(field='characters', value=names, values='["...", "..."]')
            raise ValueError(error)
        found = []
        for name in names:
            character = Story._find(str(name), characters)
            if character is None:
                error = legends['error_story_who'].format(name=name)
                raise ValueError(error)
            found.append(character['name'])
        return list(dict.fromkeys(found))

    def tidy_scenes(self)->None:
        # every id once (a shot copied by hand to cut it in two has the one of the first), one sheet per place, no empty scene
        ids = set()
        for scene in self.data['scenes']:
            scene['shots'] = [shot for shot in scene['shots'] if shot['sentences']]
            for item in (scene, *scene['shots']):
                if item['id'] in ids:
                    item['id'] = uuid.uuid4().hex[:8]
                ids.add(item['id'])
        self.data['scenes'] = [scene for scene in self.data['scenes'] if scene['shots']]
        places = {}
        for place in self.data['places']:
            places.setdefault(Story.key(place['name']), place)
        for scene in self.data['scenes']:
            if Story.key(scene['place']):
                scene['place'] = places.setdefault(Story.key(scene['place']), {"name": scene['place'], "look": "", "locked": False})['name']
        self.data['places'] = list(places.values())

    def rename(self, names:dict)->None:
        # characters renamed, old name -> new one, None for one that is gone: the dialogue, the scenes and the voices follow
        for line in self.data['dialogue']:
            if line['speaker'] in names:
                line['speaker'] = names[line['speaker']] or story_somebody
        for scene in self.data['scenes']:
            for item in (scene, *scene['shots']):
                item['characters'] = [n for n in dict.fromkeys(names.get(name, name) for name in item['characters']) if n]
            for shot in scene['shots']:
                if shot['speaker'] in names:
                    shot['speaker'] = names[shot['speaker']] or story_somebody
        voices = {}
        for voice in self.data['voices']:
            name = names.get(voice['name'], voice['name'])
            if name is not None:
                voices.setdefault(name, {**voice, "name": name})
        self.data['voices'] = list(voices.values())

    def remove(self, character_id:str)->str|None:
        # a character taken off, its words are the ones of somebody. Returns the id of the one in its place in the list, None when
        # nobody is left
        characters = self.data['characters']
        idx = next((i for i, c in enumerate(characters) if c['id'] == character_id), None)
        if idx is None:
            return character_id
        self.rename({characters[idx]['name']: None})
        self.data['characters'] = characters = characters[:idx] + characters[idx + 1:]
        return characters[min(idx, len(characters) - 1)]['id'] if characters else None

    def follow(self, characters:list, names:Optional[dict]=None)->None:
        # other characters replace the ones of the story: in its scenes, some may have another name now, or be gone. names: old
        # name -> new one, where it is known
        names = dict(names or {})
        for old in self.data['characters']:
            if old['name'] in names:
                continue
            new = Story._find(old['name'], characters)
            if new is None or new['name'] != old['name']:
                names[old['name']] = new['name'] if new is not None else None
        self.rename(names)

    @staticmethod
    def check(characters:list)->None:
        # names and ids are references, only one character tells the story
        names, ids = Counter(Story.key(c['name']) for c in characters), Counter(c['id'] for c in characters)
        twice = next((c['name'] for c in characters if names[Story.key(c['name'])] > 1 or ids[c['id']] > 1), None)
        if twice is not None:
            error = legends['error_story_twice'].format(name=twice)
            raise ValueError(error)
        if sum(c['narrator'] for c in characters) > 1:
            error = legends['error_story_narrators']
            raise ValueError(error)

    # ---------------------------------------------------------------------
    # text
    # ---------------------------------------------------------------------
    @staticmethod
    def plain(piece:str)->str:
        text = ' '.join(re.sub(r'\p{Co}', '', SML_TAG_PATTERN.sub(' ', piece)).split())
        # the full stop e2v puts after a paragraph that ends with a tag
        return re.sub(r'(?<=[\p{L}\p{N}][.!?…]["”»’)]?) \.(?= |$)', '', text)

    @staticmethod
    def letters(text:str)->str:
        # what stays the same when the text is cut elsewhere
        return re.sub(r'[^\p{L}\p{M}\p{N}]', '', text).casefold()

    @staticmethod
    def key(name:str)->str:
        # two spellings of one name compare equal: case, punctuation, spaces
        return ' '.join(re.sub(r'[^\w\s]', ' ', str(name)).casefold().split())

    @staticmethod
    def text(blocks:list)->list:
        # the chapters as the LLM reads them: no SML tag nor its escaped form (private use characters)
        texts = []
        for block in blocks:
            text = re.sub(r'\p{Co}', '', SML_TAG_PATTERN.sub(' ', block['text']))
            text = ' '.join(text.split())
            if text:
                texts.append(text)
        return texts

    @staticmethod
    def text_hash(texts:list)->str:
        return hashlib.sha256('\n'.join(texts).encode('utf-8')).hexdigest()

    @staticmethod
    def passages(texts:list, size:int=story_passage_bytes)->list:
        # pieces of at most size utf-8 bytes cut after a sentence, short chapters together
        passages = []
        current, length = [], 0
        for text in texts:
            # scripts without spaces too: the punctuation alone ends a sentence there
            sentences = [s for s in re.split(r'(?<=[.!?…]["”»’)\]]?\s)|(?<=[。！？।۔؟][」』”]?)(?![」』”])', text) if s and s.strip()]
            for i, sentence in enumerate(sentences):
                # no sentence end for longer than a passage: cut on a space, else anywhere
                while len(sentence.encode('utf-8')) > size:
                    part = sentence.encode('utf-8')[:size].decode('utf-8', errors='ignore')
                    part = part.rsplit(' ', 1)[0] if ' ' in part.strip() else part
                    if current:
                        passages.append(''.join(current).strip())
                        current, length = [], 0
                    passages.append(part.strip())
                    sentence = sentence[len(part):]
                piece = sentence if i else f'\n\n{sentence}'
                piece_length = len(piece.encode('utf-8'))
                if current and length + piece_length > size:
                    passages.append(''.join(current).strip())
                    current, length = [], 0
                current.append(piece)
                length += piece_length
        if current:
            passages.append(''.join(current).strip())
        return [p for p in passages if p]

    @staticmethod
    def is_in(name:str, text:str)->bool:
        # name, or one word of it, is in text. Its last two letters may differ: many languages decline names
        folded = text.casefold()
        for word in Story.key(name).split():
            stem = word if len(word) < 5 else word[:-2]
            if (len(stem) > 2 or not word.isascii()) and stem in folded:
                return True
        return Story.key(name) in folded

    @staticmethod
    def is_name(text:str)->bool:
        # written like a name, a capital letter after its first word: "The old man" is none. A script without capitals never tells
        words = str(text).split()
        return any(word != word.lower() for word in words[1:] or words)

    @staticmethod
    def is_small(word:str)->bool:
        # without the capital it could have: the letters of Georgian are small ones and have none
        return word.islower() and word.title() != word

    @staticmethod
    def mentions(character:dict, text:str, is_declined:bool=False)->int:
        # how many times the text names the character
        return len(Story._places(character, text, is_declined))

    @staticmethod
    def _places(character:dict, text:str, is_declined:bool=False)->list:
        # where the text names the character, [(start, end)]: longest names first, "Anna Karenina" is one mention, not two. is_declined: "Anna
        # Kareninoj" is one too, else only when there is no other
        names = sorted({character['name'], *character['aliases']}, key=len, reverse=True)
        # "the Hatter" also opens a sentence with its capital
        pattern = '|'.join(f'(?i:{re.escape(name)})' if name[0].islower() else re.escape(name) for name in names if name)
        spaced = not re.search(r'[\p{Han}\p{Hiragana}\p{Katakana}\p{Thai}\p{Lao}\p{Khmer}\p{Myanmar}]', pattern)
        places = [match.span() for match in re.finditer(rf'(?<!\w)(?:{pattern})(?!\w)' if spaced else pattern, text)]
        if (not places or is_declined) and spaced:
            stems = '|'.join(re.escape(name if len(name) < 5 else name[:-1]) for name in names if name)
            places = max(places, [match.span() for match in re.finditer(rf'(?<!\w)(?:{stems})\w{{0,3}}(?!\w)', text)], key=len)
        return places

    @staticmethod
    def age(years:int|float)->str:
        return next((age for age, last in story_age_years.items() if years < last + 1), 'elderly')

    @staticmethod
    def _spoken_parts(spoken:str, text:str)->tuple:
        # the words of spoken found in text, as (parts [[first word, last word excluded]], words of text [(start, end)], share
        # of spoken that was found)
        word = r'[\p{Han}\p{Hiragana}\p{Katakana}\p{Thai}\p{Lao}\p{Khmer}\p{Myanmar}]|[\p{L}\p{M}\p{N}]+'
        words = [w.casefold() for w in re.findall(word, spoken)]
        places = [(m.start(), m.end(), m.group().casefold()) for m in re.finditer(word, text)]
        blocks = [(b, size) for _, b, size in difflib.SequenceMatcher(None, words, [p[2] for p in places], autojunk=False).get_matching_blocks() if size]
        parts = []
        for start, size in blocks:
            if parts and parts[-1][1] == start:
                parts[-1][1] = start + size
            else:
                parts.append([start, start + size])
        return parts, [p[:2] for p in places], sum(size for _, size in blocks) / len(words) if words else 1.0

    @staticmethod
    def find_spoken(spoken:str, sentences:list, least:float=0.8)->Optional[str]:
        # the words of spoken as the text writes them, " … " between two parts the narrator interrupts. Empty when they are all
        # the text, None when less than their share least is there
        text = ' '.join(sentences)
        parts, places, share = Story._spoken_parts(spoken, text)
        if not re.search(r'[\p{L}\p{M}\p{N}]', spoken):
            return ''
        if not parts or share < least:
            return None
        if parts == [[0, len(places)]]:
            return ''
        # with the punctuation ending each part, a comma aside
        return ' … '.join(re.match(r'.*?[!?.…。！？」』”»]*', text[places[a][0]:places[b - 1][1]] + re.match(r'[^\w\s]*', text[places[b - 1][1]:]).group(), flags=re.DOTALL | re.POSIX).group().rstrip(',;:') for a, b in parts)

    @staticmethod
    def spoken_spans(spoken:str, text:str)->list:
        # the words of the speaker in text, as [(start, end)]: all of it when spoken is empty or is not there
        parts, places, _ = Story._spoken_parts(spoken, text)
        return [(places[a][0], places[b - 1][1]) for a, b in parts] or [(0, len(text))]

    # ---------------------------------------------------------------------
    # characters
    # ---------------------------------------------------------------------
    def fixed(self)->list:
        # what a new reading must not touch
        return [c for c in self.data['characters'] if c['locked'] or not c['keep']]

    def fix_characters(self)->None:
        # the user goes on with them: the same ones for the whole ebook from now on, also when other chapters are read
        for character in self.data['characters']:
            character['locked'] = True

    def read_characters(self, llm:LLMEngine, texts:list, title:str, language:str, on_step:Callable[[float, str], None], warn:Callable[[str], None], code:str='', printed:str='')->list:
        # the whole text passage by passage, each one with its characters known so far, then the same persons put together and one
        # sheet written from the notes of each. The ones who speak in the dialogue are known from the start. on_step: progress
        # (0..1) and what is being done. code: ISO 639-3 of language, printed: the text as the ebook prints it, "Mrs. Hudson" where
        # texts has "Missus Hudson". Returns the names left out: they never speak and are hardly seen
        passages = Story.passages(texts)
        text = '\n'.join(texts)
        titles = [(short, word['spoken']) for short, word in abbreviations_mapping.get(code, {}).items() if isinstance(word, dict) and word.get('name') and word.get('spoken')]
        found = [{**c, 'fixed': True, 'notes': [], 'seen': 0, 'acts': 0} for c in self.fixed()]
        lines = Counter(line['speaker'] for line in self.data['dialogue'])
        for character in self.data['characters']:
            if lines[character['name']] and character['keep'] and not character['locked']:
                note = {**dict.fromkeys(sheet_fields, ''), "gender": character['gender'], "age": '' if character['age'] == 'unknown' else character['age']}
                found.append({
                    **{field: character[field] for field in ('name', 'gender', 'age', 'narrator')}, 'aliases': list(character['aliases']), 'fixed': False,
                    'notes': [note], 'seen': lines[character['name']], 'acts': 0, 'was': [character['name']]
                })
                for short, spoken in titles:
                    # Dr. Watson, as texts has it
                    for name in (character['name'], *character['aliases']):
                        if name.startswith(f'{short} ') and f'{spoken}{name[len(short):]}' in text:
                            found[-1]['aliases'].append(f'{spoken}{name[len(short):]}')
        # a line can end between Mrs. and Hudson, with a [break]
        printed = ' '.join(Story.text([{"text": printed}]))

        def as_printed(name:str)->str:
            names = (f'{short}{name[len(word):]}' for short, word in titles if name.startswith(f'{word} '))
            return next((other for other in names if other in printed), name)

        spoken = {}
        for line in self.data['dialogue']:
            words = Story.key(line['text'].split(' … ')[0])
            if len(words) >= story_line_letters:
                spoken.setdefault(line['speaker'], []).append(words)
        # "I" is no other name: the text has it on every page
        pronouns = [Story.key(word) for word in ('I', *story_first_person_of(code))]
        narrators = Counter()
        cache = AnswerCache(self.cache_path)
        skipped = 0
        for idx, passage in enumerate(passages):
            desc = legends['msg_story_reading'].format(idx=idx + 1, total=len(passages), count=len(found))
            share = 0.9 / len(passages)
            on_step(idx * share, desc)
            # another question, another answer
            key = hashlib.md5(f"{llm.label}\n{language}\n{story_passage_prompt}{self.kind['guide']}\n{passage}".encode('utf-8')).hexdigest()
            answer = cache.get(key)
            if answer is None:
                words = Story.key(passage)
                first_words = Counter(name.split()[0] for c in found for name in (c['name'], *c['aliases']) if len(name.split()) > 1)
                # with the others too, a small LLM copies the whole list in each answer. Who tells the story is not always named
                here = [
                    c for c in found if c.get('narrator') or Story.key(c['name']) in narrators or Story._is_here(c, passage, [word for word, count in first_words.items() if count > 1])
                    or any(line in words for name in c.get('was', []) for line in spoken.get(name, []))
                ]
                try:
                    answer = self._read_passage(llm, passage, title, language, here, lambda fraction: on_step((idx + 0.5 * fraction) * share, desc))
                except ValueError as e:
                    # no usable answer for this passage: the others still count
                    skipped += 1
                    print(f'Story.read_characters(): passage {idx + 1}: {e}')
                    continue
                cache.put(key, answer)
            self._add_passage(answer, passage, found, narrators, pronouns)
        if skipped == len(passages) and passages:
            error = legends['error_llm_answer'].format(model=llm.label)
            raise ValueError(error)
        if skipped:
            warn(legends['msg_story_skipped'].format(count=skipped, total=len(passages)))
        on_step(0.9, legends['msg_story_merging'].format(count=len(found)))
        found = self._merge_same(llm, found)
        self._set_narrator(found, narrators, len(passages))
        Story._clean_aliases(found, text)
        found, extras = Story._without_extras(found, text, len(passages))
        for character in found:
            if not character['fixed'] and not Story.is_in(character['name'], text):
                # "Narrator", a name of the LLM, until the text gave the real one: the longest one it uses
                names = [a for a in character['aliases'] if not any(Story.key(c['name']) == Story.key(a) for c in found)]
                if names:
                    character['name'] = max(names, key=len)
                    character['aliases'].remove(character['name'])
            name = as_printed(character['name'])
            if not character['fixed'] and name != character['name']:
                # both: the next steps look for it in texts
                character['aliases'].append(character['name'])
                character['name'] = name
            # the ones without a name of their own ("I", the old fisherman) by the passages they are in
            character['mentions'] = max(Story.mentions(character, text), character['seen'])
        self._find_ages(llm, found, text, title, on_step)
        self._write_sheets(llm, found, title, language, on_step)
        self._set_roles(found)
        # the ids of the previous reading for the names it had already: the next steps refer to them
        ids = {Story.key(c['name']): c['id'] for c in self.data['characters']}
        pictures = {Story.key(c['name']): {field: c[field] for field in ('picture', 'styled') if c.get(field)} for c in self.data['characters']}
        taken = {c['id'] for c in found if c.get('fixed')}
        characters = {}
        for character in sorted(found, key=lambda c: (not c['fixed'], -c['mentions'])):
            key = Story.key(character['name'])
            if key in characters:
                # two characters took one name on the way: the fixed one, else the most named one
                continue
            if not character['fixed'] and ids.get(key) not in taken:
                character['id'] = ids.get(key)
                taken.add(character['id'])
            characters[key] = Story.character({**pictures.get(key, {}), **character})
        characters = sorted(characters.values(), key=lambda c: -c['mentions'])
        # who speaks is never lost, whatever the names became
        self.follow(characters, {old: name for old, name in ((old, c['name']) for c in found for old in c.get('was', [])) if Story._find(name, characters) is not None})
        self.data.update({"title": title, "model": llm.label, "text_hash": Story.text_hash(texts), "characters": characters})
        # "the narrator" is no person of the book, only what the prompt calls him or her
        return [as_printed(name) for name in extras if 'narrator' not in Story.key(name).split()]

    @staticmethod
    def _is_here(character:dict, passage:str, common:list)->bool:
        # does this passage name the character, by the first or the last word of the name too: Dr. Grimesby Roylott, Roylott. common: the
        # first words several names have, Miss
        if Story.mentions(character, passage):
            return True
        words = [word for word in character['name'].split() if word != word.lower() and len(word) > 2 and not word.endswith('.') and word not in common]
        return any(re.search(rf'(?<!\w){re.escape(word if len(word) < 5 else word[:-2])}', passage) for word in {*words[:1], *words[-1:]})

    @staticmethod
    def _has_name(character:dict)->bool:
        # not only described (the landlord), always so in a script without capitals
        return Story.is_name(character['name']) or not any(Story.is_small(word) for word in character['name'].split())

    @staticmethod
    def _without_extras(found:list, text:str, total:int)->tuple:
        # (the characters of the movie, the names of the others): the ones who never speak are described in the picture they are in,
        # they need no sheet nor portrait. total: passages of the text
        def stays(character:dict)->bool:
            has_name = Story._has_name(character)
            if character['fixed'] or character['narrator'] or character.get('was') or has_name and character['acts'] and total <= story_passages_few:
                return True
            # the look a small LLM gives to a dead mother can be the one of her daughter: how often the text has the name is sure
            mentions = Story.mentions(character, text, True)
            if mentions < story_mentions_min:
                return False
            has_look = any(note['appearance'] for note in character['notes'])
            return character['acts'] >= story_acts_min or has_name and has_look or character['acts'] > 0 and mentions >= story_mentions_often

        kept = [(c, stays(c)) for c in found]
        return [c for c, is_kept in kept if is_kept], [c['name'] for c, is_kept in kept if not is_kept]

    @staticmethod
    def _is_common(word:str, text:str)->bool:
        # a word of the language with the capital of its sentence: "She came". Will is a name: "said Will"
        if len(word.split()) > 1 or word == word.lower():
            return False
        return bool(re.search(rf'(?<!\w){re.escape(word.lower())}(?!\w)', text)) and not re.search(rf'(?<=\p{{Ll}} ){re.escape(word)}(?!\w)', text)

    @staticmethod
    def _clean_aliases(found:list, text:str)->None:
        # "my sister Julia" is Julia Stoner, not the sister who says it, a name two characters have is of neither, the name of
        # somebody else is no other name, nor is "She"
        words = {id(c): Story.key(c['name']).split() for c in found}
        given = {id(c): set(words[id(c)][:-1] or words[id(c)]) for c in found}
        owners = Counter(Story.key(alias) for c in found for alias in dict.fromkeys(c['aliases']))
        for character in found:
            if character['fixed']:
                continue
            kept = []
            for alias in character['aliases']:
                last = next((word for word in reversed(alias.split()) if word != word.lower()), '')
                is_other = any(Story.key(last) in given[id(c)] for c in found if c is not character) and Story.key(last) not in words[id(character)]
                is_shared = owners[Story.key(alias)] > 1 and not set(Story.key(alias).split()) & set(words[id(character)])
                is_name_of = any(Story.key(alias) == Story.key(c['name']) for c in found if c is not character)
                if not is_other and not is_shared and not is_name_of and not Story._is_common(alias, text):
                    kept.append(alias)
            character['aliases'] = kept

    def _read_passage(self, llm:LLMEngine, passage:str, title:str, language:str, found:list, on_progress:Callable[[float], None])->dict:
        known = sorted((c for c in found), key=lambda c: (not c['fixed'], -c['seen']))[:story_known_max]
        known_lines = '\n'.join(f"- {c['name']}" + (f" ({', '.join(c['aliases'][:6])})" if c['aliases'] else '') + (f", {c['gender']}" if c['gender'] != 'unknown' else '') for c in known) or '- (none yet)'
        prompt = story_passage_prompt.format(title=title, known=known_lines, passage=passage, language=language)
        try:
            answer = llm.ask(self.prompt('cast_system'), prompt, story_passage_schema, on_progress)
        except LLMTruncated:
            # more characters than an answer holds: its two halves
            size = len(passage.encode('utf-8'))
            if size < 1500:
                error = legends['error_llm_answer'].format(model=llm.label)
                raise ValueError(error)
            answers = [self._read_passage(llm, part, title, language, found, on_progress) for part in Story.passages([passage], size // 2 + 200)]
            return {"characters": [c for a in answers for c in a['characters']], "narrator": next((a['narrator'] for a in answers if a['narrator']), '')}
        characters = [c for c in answer.get('characters') or [] if isinstance(c, dict) and str(c.get('name') or '').strip()]
        return {"characters": characters, "narrator": str(answer.get('narrator') or '').strip()}

    @staticmethod
    def _find(name:str, found:list)->Optional[dict]:
        # the character of this name, else the only one having it among its other names
        key = Story.key(name)
        exact = next((c for c in found if Story.key(c['name']) == key), None)
        if exact is not None:
            return exact
        others = [c for c in found if any(Story.key(a) == key for a in c['aliases'])]
        return others[0] if len(others) == 1 else None

    def _add_passage(self, answer:dict, passage:str, found:list, narrators:Counter, pronouns:list)->None:
        narrator_key = Story.key(answer['narrator'])
        seen = set()
        for item in answer['characters']:
            name = ' '.join(str(item['name']).split())
            if not Story.key(name):
                continue
            character = Story._find(name, found)
            # the dialogue knows who tells the story, "the narrator" of the others is nobody
            if character is None and self.data['dialogue'] and 'narrator' in Story.key(name).split():
                continue
            # a name the passage does not have is made up, the one given to a nameless "I" aside
            if character is None and not Story.is_in(name, passage) and Story.key(name) != narrator_key:
                continue
            aliases = item.get('aliases') if isinstance(item.get('aliases'), list) else []
            part = item.get('part') if item.get('part') in story_parts else 'acts'
            if character is None:
                if part == 'group':
                    continue
                character = {"name": name, "aliases": [], "gender": 'unknown', "age": 'unknown', "narrator": False, "fixed": False, "notes": [], "seen": 0, "acts": 0}
                found.append(character)
            if part == 'acts' and id(character) not in seen:
                seen.add(id(character))
                character['seen'] += 1
                character['acts'] += 1
            if character['fixed']:
                continue
            for alias in [name] + [' '.join(str(a).split()) for a in aliases if Story.key(a) not in pronouns]:
                # ending without a capital it is no name (she, the thief, Tom's mother), where the script has capitals. Nor are two names
                # in a row (Watson, Doctor Watson)
                if not alias or Story.is_small(alias.split()[-1]) or len(alias.split()) > story_alias_words or re.search(r'[,،、，]', alias):
                    continue
                if Story.key(alias) != Story.key(character['name']) and alias not in character['aliases'] and Story.is_in(alias, passage):
                    if not any(c is not character and Story.key(c['name']) == Story.key(alias) for c in found):
                        character['aliases'].append(alias)
            note = {field: Story._description(item.get(field)) for field in sheet_fields}
            note['gender'] = item.get('gender') if item.get('gender') in story_genders else 'unknown'
            note['age'] = Story._description(item.get('age'))
            character['notes'].append(note)
            character['gender'] = Story._vote(character['notes'], 'gender')
        if narrator_key:
            narrator = Story._find(answer['narrator'], found)
            if narrator is not None:
                narrators[Story.key(narrator['name'])] += 1

    @staticmethod
    def _description(value:Any)->str:
        text = ' '.join(str(value or '').split())
        parts = [part.strip() for part in text.split(',')]
        if len(set(parts)) < len(parts):
            # a small model goes round in circles until its answer is full: each thing once, without the last one, cut in the middle
            once = list(dict.fromkeys(parts))
            text = ', '.join(part for part in once if part and not (part == parts[-1] and any(other != part and other.startswith(part) for other in once)))
        return '' if Story.key(text) in story_empty else text

    @staticmethod
    def _vote(notes:list, field:str)->str:
        votes = Counter(n[field] for n in notes if n[field] != 'unknown')
        return votes.most_common(1)[0][0] if votes else 'unknown'

    @staticmethod
    def _may_be_same(a:dict, b:dict)->bool:
        if {a['gender'], b['gender']} == {'female', 'male'}:
            return False
        # Jane Bennet and Elizabeth Bennet: one family name, two first names
        words_a, words_b = Story.key(a['name']).split(), Story.key(b['name']).split()
        if len(words_a) > 1 and len(words_b) > 1 and words_a[-1] == words_b[-1]:
            return words_a[0].startswith(words_b[0]) or words_b[0].startswith(words_a[0])
        return True

    @staticmethod
    def _join(a:dict, b:dict)->None:
        # b into a: a fixed character keeps its sheet, else the fullest name is the name
        if not a['fixed']:
            names = [a['name'], *a['aliases'], b['name'], *b['aliases']]
            if len(b['name'].split()) > len(a['name'].split()):
                a['name'] = b['name']
            a['aliases'] = [n for n in dict.fromkeys(names) if Story.key(n) != Story.key(a['name'])]
            a['notes'] += b['notes']
            a['gender'], a['age'] = Story._vote(a['notes'], 'gender'), b['age'] if a['age'] == 'unknown' else a['age']
            a['narrator'] = bool(a.get('narrator') or b.get('narrator'))
        a['seen'] += b['seen']
        a['acts'] += b['acts']
        a['was'] = a.get('was', []) + b.get('was', [])

    def _answers(self)->set:
        # who answers whom in the dialogue, more than once: two persons
        pairs = Counter(
            frozenset((a['speaker'], b['speaker'])) for a, b in zip(self.data['dialogue'], self.data['dialogue'][1:])
            if a['chapter'] == b['chapter'] and a['speaker'] != b['speaker'] and not {a['speaker'], b['speaker']} & {'', story_somebody}
        )
        return {pair for pair, count in pairs.items() if count > 1}

    def _merge_same(self, llm:LLMEngine, found:list)->list:
        # the same person listed under two names. First what the names tell: "Elizabeth" when only one full name has it. Never two
        # who talk together: a small LLM makes one person of Holmes and Watson
        answers = self._answers()

        def is_apart(a:dict, b:dict)->bool:
            return any(frozenset((one, other)) in answers for one in a.get('was') or [a['name']] for other in b.get('was') or [b['name']])

        for character in list(found):
            words = Story.key(character['name']).split()
            if character['fixed'] or len(words) != 1:
                continue
            full = [c for c in found if c is not character and len(Story.key(c['name']).split()) > 1 and words[0] in Story.key(c['name']).split()]
            if len(full) == 1 and Story._may_be_same(full[0], character) and not is_apart(full[0], character):
                Story._join(full[0], character)
                found = [c for c in found if c is not character]
        # then the LLM, for the nicknames and titles, its groups checked: a character lost is worse than one listed twice
        if len(found) > 1:
            listed = sorted(found, key=lambda c: -c['seen'])[:150]
            names = '\n'.join(f"- {c['name']}" + (f" (also: {', '.join(c['aliases'][:6])})" if c['aliases'] else '') + (f", {c['gender']}" if c['gender'] != 'unknown' else '') for c in listed)
            try:
                groups = llm.ask(self.prompt('cast_system'), story_same_prompt.format(names=names), story_same_schema).get('groups') or []
            except (ValueError, LLMTruncated) as e:
                print(f'Story._merge_same(): {type(e).__name__} {e}')
                groups = []
            for group in groups:
                members = []
                for name in group if isinstance(group, list) else []:
                    character = next((c for c in found if Story.key(c['name']) == Story.key(name)), None)
                    if character is not None and not any(character is m for m in members):
                        members.append(character)
                members.sort(key=lambda c: (not c['fixed'], -c['seen']))
                for other in members[1:]:
                    # the landlord is not the Major-General because a small LLM says so. Of the ones who speak, the dialogue knows the names
                    is_guess = Story._has_name(members[0]) != Story._has_name(other) and not (members[0].get('was') and other.get('was'))
                    if not other['fixed'] and not is_guess and Story._may_be_same(members[0], other) and not is_apart(members[0], other):
                        Story._join(members[0], other)
                        found = [c for c in found if c is not other]
        return found

    @staticmethod
    def _extracts(character:dict, text:str)->list:
        # the text around the name: the first times, where somebody is described, then some spread over the rest. The name is marked, a
        # small LLM takes the little girl beside her aunt for the aunt
        before, after = story_extract_bytes
        # as many letters as these bytes are: a Chinese one is worth three
        share = len(text) / max(1, len(text.encode('utf-8')))
        before, after = int(before * share), int(after * share)
        named = Story._places(character, text)
        places = []
        for place, _ in named:
            if not places or place - places[-1] > before + after:
                places.append(place)
        if len(places) > story_extracts:
            first = story_extracts // 2
            rest, count = places[first:], story_extracts - first
            places = places[:first] + [rest[int((i + 0.5) * len(rest) / count)] for i in range(count)]
        extracts = []
        for place in places:
            start, end = max(0, place - before), min(len(text), place + after)
            # whole words, in a script that has spaces
            start = max(start, text.find(' ', start, place) + 1) if start else 0
            space = text.rfind(' ', place, end)
            end = space if space > 0 and end < len(text) else end
            extract = ''
            for first, last in named:
                if start <= first and last <= end:
                    extract += f'{text[start:first]}**{text[first:last]}**'
                    start = last
            extracts.append(' '.join(f'{extract}{text[start:end]}'.split()))
        return extracts

    def _find_ages(self, llm:LLMEngine, found:list, text:str, title:str, on_step:Callable[[float, str], None])->None:
        # in years, for all of them together: passage after passage a small LLM answers "unknown", and a mother is older than her son
        todo = sorted((c for c in found if not c['fixed']), key=lambda c: -c['mentions'])
        known = [f"{c['name']} ({c['age']})" for c in found if c['fixed'] and c['age'] != 'unknown']
        for start in range(0, len(todo), story_ages_batch):
            batch = todo[start:start + story_ages_batch]
            on_step(0.92 + 0.03 * start / len(todo), legends['msg_story_ages'].format(idx=min(start + story_ages_batch, len(todo)), total=len(todo)))
            people = []
            for idx, character in enumerate(batch, 1):
                about = f" (also: {', '.join(character['aliases'][:5])})" if character['aliases'] else ''
                about += f", {character['gender']}" if character['gender'] != 'unknown' else ''
                lines = [f"[{idx}] {character['name']}{about}"]
                for field in ('age', 'appearance'):
                    told = Story._sample(list(dict.fromkeys(note[field] for note in character['notes'] if note[field])), story_ages_bytes)
                    lines += [f"- {field}: {' / '.join(told)}"] if told else []
                people.append('\n'.join([*lines, *(f'- "…{extract}…"' for extract in Story._extracts(character, text))]))
            prompt = story_ages_prompt.format(title=title, people='\n\n'.join(people), known=f"\n\nAges known already: {', '.join(known[:story_ages_batch * 2])}" if known else '')
            try:
                # its most likely answer: asked at random, "for eight years" is once in a while the age of Sherlock Holmes
                answer = llm.ask(self.prompt('cast_system'), prompt, story_ages_schema([c['name'] for c in batch]), temperature=0)
            except (ValueError, LLMTruncated) as e:
                # what the dialogue told stays
                print(f'Story._find_ages(): {type(e).__name__} {e}')
                continue
            for idx, character in enumerate(batch, 1):
                item = answer.get(str(idx))
                years = item.get('years') if isinstance(item, dict) else None
                if isinstance(years, (int, float)) and years > 0:
                    character['age'] = Story.age(years)
                    known.append(f"{character['name']} ({int(years)})")

    def _write_sheets(self, llm:LLMEngine, found:list, title:str, language:str, on_step:Callable[[float, str], None])->None:
        # one note is a sheet already, several are put together by the LLM
        todo = []
        for character in found:
            if character['fixed']:
                continue
            notes = {field: list(dict.fromkeys(n[field] for n in character['notes'] if n[field])) for field in sheet_fields}
            for field in sheet_fields:
                character[field] = max(notes[field], key=len, default='')
            if any(len(values) > 1 for values in notes.values()):
                todo.append((character, notes))
        for start in range(0, len(todo), story_sheets_batch):
            batch = todo[start:start + story_sheets_batch]
            on_step(0.95 + 0.05 * start / len(todo), legends['msg_story_sheets'].format(idx=min(start + story_sheets_batch, len(todo)), total=len(todo)))
            lines = []
            for character, notes in batch:
                lines.append(f"# {character['name']} (gender: {character['gender']}, age: {character['age']})")
                lines += [f'{field}: ' + ' / '.join(Story._sample(notes[field])) for field in sheet_fields if notes[field]]
            try:
                sheets = llm.ask(self.prompt('cast_system'), story_sheets_prompt.format(title=title, notes='\n'.join(lines), language=language), story_sheets_schema).get('characters') or []
            except (ValueError, LLMTruncated) as e:
                # the longest note of each field stays
                print(f'Story._write_sheets(): {type(e).__name__} {e}')
                continue
            for character, notes in batch:
                sheet = next((s for s in sheets if isinstance(s, dict) and Story.key(s.get('name') or '') == Story.key(character['name'])), None)
                if sheet is None:
                    continue
                for field in sheet_fields:
                    # without any note it is made up: the clothes of somebody nobody describes
                    character[field] = Story._description(sheet.get(field)) if notes[field] else ''
                    character[field] = character[field] or max(notes[field], key=len, default='')
                if character['gender'] == 'unknown' and sheet.get('gender') in story_genders:
                    character['gender'] = sheet['gender']
                if character['age'] == 'unknown' and sheet.get('age') in story_ages:
                    character['age'] = sheet['age']

    @staticmethod
    def _sample(values:list, size:int=1200)->list:
        # the notes of a main character fill pages: the ones spread over the book that fit in size bytes
        total = sum(len(v.encode('utf-8')) for v in values)
        if total <= size:
            return values
        count = max(1, int(len(values) * size / total))
        return [values[int(i * len(values) / count)] for i in range(count)]

    @staticmethod
    def _set_narrator(found:list, narrators:Counter, total:int)->None:
        # told in one passage out of three at least: a letter or a tale inside the story is not the story
        if any(c.get('narrator') for c in found):
            return
        if narrators:
            key, votes = narrators.most_common(1)[0]
            narrator = Story._find(key, found)
            if narrator is not None and not narrator['fixed'] and votes * 3 >= total:
                narrator['narrator'] = True

    @staticmethod
    def _set_roles(found:list)->None:
        top = max((c['mentions'] for c in found), default=0) or 1
        for character in found:
            if character['fixed']:
                continue
            share = character['mentions'] / top
            character['role'] = 'main' if character['narrator'] or share >= story_role_share['main'] else 'secondary' if share >= story_role_share['secondary'] else 'minor'

    def forget(self)->None:
        AnswerCache(self.cache_path).forget()
