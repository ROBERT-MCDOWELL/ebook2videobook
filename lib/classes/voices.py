import os, hashlib
import regex as re

from collections import Counter
from pathlib import Path
from typing import Any, Optional
from lib.classes.scenes import Scenes
from lib.classes.story import Story
from lib.conf import voices_dir
from lib.conf_llm import story_voice_ages, story_voice_corpora, story_somebody
from lib.conf_models import TTS_ENGINES, SML_TAG_PATTERN, default_engine_settings, default_speaker
from lib.lang import legends

class Voices:
    # Who reads what in a Story: a file for the off voice, the entry without a name of its "voices", and one for each character
    # who speaks. The character telling the story and the off voice are one person, so one entry. No LLM here: a voice is one
    # of the library, voices/<language>/<age>/<gender>/, of the age and gender on the sheet of the character, or the file the
    # user gave. tag() puts them in the sentences of the TTS engine as SML tags
    genders = ['female', 'male']
    # a tag of tag(), not one written by the user: its path starts with ./, its seconds have two decimals, the last one 0. The none and
    # the mute of the former versions were a prompt
    own = re.compile(r'\./|\d+\.\d0$|none$')
    former = re.compile(r'\[mute:\d+\.\d0\]|\[/mute\]')

    def __init__(self, story:Story, language:str, voice:Optional[str]=None, is_voice_given:bool=False, voice_dir:Optional[str]=None, is_gui_process:bool=False)->None:
        # voice: what the audiobook is read with, is_voice_given when the user picked it: then it is the off voice, whoever tells
        # the story. voice_dir: the voices the user uploaded. In the interface nothing else than them and the library is read:
        # an uploaded story file could name any file of the server
        self.story = story
        self.language = language
        self.is_voice_given = is_voice_given
        self.voice_dir = voice_dir
        self.is_gui_process = is_gui_process
        self.teller = next((c for c in story.data['characters'] if c['narrator'] and c['keep']), None)
        self.library = Voices.read_library(language)
        # the same voice in another language, spoken there by XTTS for a former ebook (core.py translate_voice())
        self.tails = {Voices.tail(file): file for file in self.library}
        self.taken = {Voices.tail(Voices.relative(path)) for path in (voice, default_speaker) if path}
        for entry in story.data['voices']:
            if entry['file']:
                entry['file'] = self.normal(entry['file'])

    # ---------------------------------------------------------------------
    # files
    # ---------------------------------------------------------------------
    @staticmethod
    def read_library(language:str)->dict:
        # {file, relative to voices/: {"name", "native", "age", "gender"}}, the ones of the language and the english ones
        # native: recorded in it. A voice of the english library too is one XTTS spoke in it
        def read(code:str)->dict:
            folder = 'con-' if code == 'con' else code  # CON is a reserved name on windows
            found = {}
            for path, folders, files in os.walk(os.path.join(voices_dir, folder)):
                folders[:] = sorted(name for name in folders if not name.startswith('.'))
                parts = path[len(os.path.join(voices_dir, folder)) + 1:].split(os.sep)
                for name in sorted(files):
                    if name.endswith('.wav') and not name.startswith('.'):
                        age, gender = parts if len(parts) == 2 else ('', '')
                        found['/'.join(part for part in (*parts, name) if part)] = {"file": '/'.join(part for part in (folder, *parts, name) if part), "name": name[:-4], "age": age, "gender": gender}
            return found

        english = read('eng')
        library = {}
        for tail, item in {**english, **(read(language) if language != 'eng' else {})}.items():
            library[item.pop('file')] = {**item, "native": language == 'eng' or tail not in english}
        return library

    @staticmethod
    def tail(file:str)->str:
        # adult/male/KumarDahl.wav, whatever the language
        return file.split('/', 1)[-1] if not os.path.isabs(file) else file

    @staticmethod
    def relative(path:str)->str:
        # as the story file has it: from voices/, with the / of every system
        path = os.path.normpath(path)
        folder = os.path.join(voices_dir, '')
        return path[len(folder):].replace(os.sep, '/') if os.path.normcase(path).startswith(os.path.normcase(folder)) else path

    def normal(self, file:str)->str:
        # one way to write a file, whoever wrote it: from voices/, else beside the story file, or a path anywhere
        folders = (voices_dir, os.path.dirname(os.path.abspath(self.story.path)))
        paths = [os.path.join(folder, name) for name in (file.replace('\\', '/'), file) for folder in folders]
        file = Voices.relative(next((path for path in paths if os.path.isfile(path)), paths[0]))
        # the library of another language had it
        return file if file in self.library else self.tails.get(Voices.tail(file), file)

    def path(self, file:str)->Optional[str]:
        # None when it cannot be used: gone, or not a voice of this session
        path = os.path.normpath(os.path.join(voices_dir, file))
        if file not in self.library:
            is_uploaded = bool(self.voice_dir) and os.path.dirname(path) == os.path.normpath(self.voice_dir) and path.endswith('.wav')
            if self.is_gui_process and not is_uploaded:
                return None
        return path if os.path.isfile(path) else None

    def choices(self)->list:
        # [(label, file)] of the interface, the ones of the user first
        uploaded = sorted(Path(self.voice_dir).glob('*.wav')) if self.voice_dir and os.path.isdir(self.voice_dir) else []
        choices = [(path.stem, Voices.relative(str(path))) for path in uploaded if not path.name.startswith('.')]
        ages = {"child": 'child', "teen": 'teenager', "adult": 'adult', "elder": 'elderly'}
        for file, item in sorted(self.library.items(), key=lambda x: x[1]['name'].lower()):
            sheet = [legends[f'story_{value}'].lower() for value in (item['gender'] if item['gender'] in Voices.genders else '', ages.get(item['age'], '')) if value]
            choices.append((item['name'] + (f" ({', '.join(sheet)})" if sheet else ''), file))
        return choices

    # ---------------------------------------------------------------------
    # who speaks
    # ---------------------------------------------------------------------
    def reader(self, shot:dict)->str:
        # the name of the entry reading the words of this speaker, '' the off voice
        if not shot['speaker'] or shot['speaker'] == story_somebody:
            return shot['speaker']
        character = next((c for c in self.story.data['characters'] if c['name'] == shot['speaker']), None)
        return '' if character is None or not character['keep'] or character is self.teller else character['name']

    def speakers(self, chapters:Optional[list]=None)->list:
        # who reads these chapters, all by default: [{"name", "shots", "letters", "lines"}], the off voice first, then the ones
        # who speak most
        found = {'': {"name": '', "shots": 0, "letters": 0, "lines": []}}
        for scene in self.story.data['scenes']:
            if chapters is not None and scene['chapter'] not in chapters:
                continue
            for shot in Story.shown(scene):
                if self.story.silence(shot) is not None:
                    continue
                name = self.reader(shot)
                speaker = found.setdefault(name, {"name": name, "shots": 0, "letters": 0, "lines": []})
                text = shot['spoken'] or ' '.join(shot['sentences'])
                speaker['shots'] += 1
                speaker['letters'] += len(Scenes.letters(text))
                speaker['lines'].append(text)
        # nobody in particular after the characters
        return sorted(found.values(), key=lambda s: (s['name'] != '', s['name'] == story_somebody, -s['letters']))

    def character(self, name:str)->Optional[dict]:
        return self.teller if name == '' else next((c for c in self.story.data['characters'] if c['name'] == name), None)

    def entry(self, name:str)->Optional[dict]:
        return next((entry for entry in self.story.data['voices'] if entry['name'] == name), None)

    # ---------------------------------------------------------------------
    # casting
    # ---------------------------------------------------------------------
    def _sheet(self, name:str)->str:
        # what the voice of name is picked for. Empty when it is not picked: somebody else, an off voice telling the story or
        # the one the user gave
        character = self.character(name)
        if character is None or (name == '' and (self.is_voice_given or character['gender'] not in Voices.genders)):
            return ''
        return f"{character['gender']}, {character['age']}"

    def cast(self, again:Any=False)->list:
        # a voice for each speaker without one. The others keep theirs, unless the sheet it was picked for changed or its file is
        # gone. again: other ones than now, True for everybody not locked, or the name of one, which is not locked anymore. Returns
        # the entries whose file could not be used, as they were
        # todo: {name: the file to replace by the next one, None for the first one}
        lost, todo = [], {}
        entries = {entry['name']: entry for entry in self.story.data['voices']}
        for speaker in self.speakers():
            name = speaker['name']
            sheet = self._sheet(name)
            entry = entries.get(name)
            if entry is None:
                entry = entries[name] = {"name": name, "file": '', "sheet": sheet, "locked": False}
                if sheet:
                    todo[name] = None
                continue
            is_again = again == name if isinstance(again, str) else again and not entry['locked'] and sheet
            if entry['file'] and self.path(entry['file']) is None:
                lost.append({**entry})
                entry.update({"file": '', "locked": False})
                if sheet:
                    todo[name] = None
            elif is_again:
                todo[name] = entry['file']
                entry['locked'] = False
            elif not entry['locked'] and entry['sheet'] not in (None, sheet) and not self._fits(name, entry['file']):
                if sheet:
                    todo[name] = None
                else:
                    entry['file'] = ''
            entry['sheet'] = sheet
        uses = Counter(Voices.tail(entry['file']) for name, entry in entries.items() if entry['file'] and name not in todo)
        for name, current in todo.items():
            file = self._pick(name, uses, current)
            entries[name]['file'] = file
            if file:
                uses[Voices.tail(file)] += 1
        self.story.data['voices'] = list(entries.values())
        return lost

    def _fits(self, name:str, file:str)->bool:
        # a voice of the library still right for the character after its sheet changed
        character, item = self.character(name), self.library.get(file)
        return bool(self._sheet(name)) and item is not None and item['age'] == story_voice_ages[character['age']][0] and (item['gender'] == character['gender'] or character['gender'] not in Voices.genders)

    def _pick(self, name:str, uses:Counter, current:Optional[str])->str:
        # a voice nobody has, of the gender of the character, then of the nearest age: the next one of the list after current.
        # The one of the audiobook is never taken, one voice twice only when there is no other left
        character = self.character(name) or {"gender": 'unknown', "age": 'unknown'}
        genders = [character['gender']] if character['gender'] in Voices.genders else Voices.genders
        ages = story_voice_ages[character['age']]
        xtts = default_engine_settings[TTS_ENGINES['XTTS']]
        # XTTS gives an english voice the accent of its languages, elsewhere a native voice comes first
        is_translated = self.language in xtts['languages']

        def order(file:str)->tuple:
            item = self.library[file]
            rank = 0 if item['native'] and self.language != 'eng' else 1 if item['name'] in xtts['voices'] else 2 if item['name'].startswith(story_voice_corpora) else 3
            # not the same few voices for every ebook
            digest = hashlib.md5(f"{self.story.data['title']}\n{name}\n{Voices.tail(file)}".encode('utf-8')).hexdigest()
            return not is_translated and not item['native'], ages.index(item['age']), rank, digest

        files = sorted((f for f, item in self.library.items() if item['gender'] in genders and item['age'] in ages and Voices.tail(f) not in self.taken), key=order)
        if current in files:
            start = files.index(current)
            files = files[start + 1:] + files[:start]
        return min(files, key=lambda f: uses[Voices.tail(f)], default=current or '')

    # ---------------------------------------------------------------------
    # sentences
    # ---------------------------------------------------------------------
    def tag(self, sentences:list, speeches:list, paths:dict)->list:
        # the sentences of a chapter with the voice of each speaker around its words, speeches as Scenes.speeches() has them.
        # paths: {name: file read with}, no entry for the ones the off voice reads. What nobody reads is a [prompt], with
        # the seconds of its shot in the first sentence. The ones of the ebook get them after their own value: [prompt:5;8.00]. A tag is
        # closed in the sentence it is opened in, no space is added: untag() gives the sentence back
        # a narrator who is not heard elsewhere does not say "said Alice" either
        is_narrated = self.story.data['narrate'] and self.story.data['narrate_speeches']
        # [first letter, letter after the last one, path or None, seconds or None]
        spans = []
        for speech in speeches:
            path = paths.get(self.reader(speech['shot'])) if speech['spoken'] else None
            silence = self.story.silence(speech['shot'])
            if silence is None and not speech['spoken'] and not is_narrated:
                silence = 0
            if path or silence is not None:
                spans.append([speech['start'], speech['end'], path, silence])
        tagged, position, is_open = [], 0, False
        for sentence in sentences:
            # the voice tags of the ebook are \1 there, its prompts \2, the others \0
            marked = SML_TAG_PATTERN.sub(lambda m: {'voice': '\1', 'prompt': '\2'}.get(m.group('tag'), '\0'), sentence)
            places = []
            for i, char in enumerate(marked):
                count = len(Scenes.letters(char))
                if count:
                    places.append((i, position))
                    position += count
            voice_tags = [m for m in SML_TAG_PATTERN.finditer(sentence) if m.group('tag') == 'voice']
            is_voiced = is_open or bool(voice_tags)
            is_open = not voice_tags[-1].group('close') if voice_tags else is_open
            tags = [m.group() for m in SML_TAG_PATTERN.finditer(sentence)]
            # {the number of a [prompt] of the ebook in tags: its seconds}
            prompts = {}
            text, done = '', 0
            for span in spans if places else []:
                first, last, path, silence = span
                inside = [i for i, letter in places if first <= letter < last]
                if not inside or (is_voiced and path):
                    # a voice of the ebook's own stays
                    continue
                # with the punctuation around the words, a [pause] after them stays outside
                start, end = inside[0], inside[-1] + 1
                start -= len(re.search(r'(?:[«‹]\s|[^\w\s\0-\2])*$', marked[done:start]).group())
                end += len(re.match(r'(?:\s[!?;:»›]|\0*[^\w\s\0-\2])*', marked[end:]).group())
                text += marked[done:start]
                if path:
                    text += f'[voice:{path}]{marked[start:end]}[/voice]'
                else:
                    # around the voice tags in it, not over them: one may be closed in another sentence
                    for part in re.split('([\1\2])', marked[start:end]):
                        before = marked[:start]
                        start += len(part)
                        if Scenes.letters(part):
                            if before.count('\2') % 2:
                                # in a [prompt] of the ebook already
                                number = len(re.findall('[\0-\2]', before[:before.rindex('\2')]))
                                prompts[number] = prompts.get(number, 0) + span[3]
                            else:
                                part = f'[prompt:{span[3]:.2f}]{part}[/prompt]'
                            span[3] = 0
                        text += part
                done = end
            for number, seconds in prompts.items():
                tags[number] = f"[prompt:{SML_TAG_PATTERN.fullmatch(tags[number]).group('value') or ''};{seconds:.2f}]"
            given = iter(tags)
            tagged.append(re.sub('[\0-\2]', lambda m: next(given), text + marked[done:]))
        return tagged

    @staticmethod
    def untag(sentence:str, text:str)->str:
        # sentence without the tags tag() gave it in a former run, the ones the user wrote in the text of the ebook stay
        written = {(m.group('tag'), (m.group('value') or '').strip()) for m in SML_TAG_PATTERN.finditer(text)}
        sentence = Voices.former.sub('', sentence)
        sentence = re.sub(r'\[prompt:([^\];]*);\d+\.\d0\]', lambda m: f'[prompt:{m[1]}]' if m[1] else '[prompt]', sentence)
        parts, last, closing = [], 0, []
        for match in SML_TAG_PATTERN.finditer(sentence):
            if match.group('tag') not in ('voice', 'prompt'):
                continue
            if match.group('close'):
                is_own = closing.pop() if closing else False
            else:
                value = (match.group('value') or '').strip()
                is_own = bool(Voices.own.match(value)) and (match.group('tag'), value) not in written
                closing.append(is_own)
            if is_own:
                parts.append(sentence[last:match.start()])
                last = match.end()
        return ''.join(parts) + sentence[last:]
