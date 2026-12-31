import math, uuid, hashlib, difflib
import regex as re

from itertools import accumulate
from typing import Callable, Optional
from lib.classes.llm_engine import LLMEngine, LLMTruncated
from lib.classes.dialogue import Dialogue
from lib.classes.story import Story, AnswerCache
from lib.conf_llm import (
    story_scenes_bytes, story_paragraph_bytes, story_scenes_max, story_scene_longest, story_scene_shortest, story_heading_words, story_shots_max, story_shot_seconds, story_shot_letters, story_shot_silence, story_cast_max, story_shot_pieces, story_framings, story_somebody, story_somebody_name, story_prompt_max,
    story_begins_letters, story_scenes_text, story_scenes_schema, story_scene_schema, story_shots_schema
)
from lib.conf_image import image_framings
from lib.conf_models import TTS_SML, SML_TAG_PATTERN, SML_PROMPT_PATTERN
from lib.lang import legends

class Scenes:
    # The scenes of a Story and their shots, found back in the chapters of the ebook, and read by the LLM where there is none
    # yet. The sentences given to a TTS engine are as long as it takes, two characters may speak in one of them. A movie needs
    # one voice at a time: the text is cut in smaller pieces, cut_shots() puts them together into shots, the Dialogue tells who speaks
    # in them, the LLM what we see, and sentences() gives each shot sentences of its own, so its own audio. Two readings: read_scenes()
    # finds the scenes, their shots are drafts then, and once the user knows which ones the movie has, read() tells what they show
    # end of a sentence, of a speech before "she said", of a paragraph. SML tags are one character each there, see pieces()
    piece_end = re.compile(
        r'(?:(?:[!?…‽:]["”»’)]*(?=[\s\x01-\x04]|$)|\.["”»’)]*(?=[\s\x01-\x04]|$)(?!\s+\p{Ll})|[。！？।۔؟：]["」』”’)]*)(?:\s*[\x01-\x03])*'
        r'|(?:\s*[\x01\x03])*\s*\x02(?:\s*[\x01-\x03])*)\s*'
    )
    plain, letters = staticmethod(Story.plain), staticmethod(Story.letters)
    sentence_end = re.compile(r'[.!?…‽。！？।۔؟]["”»’)」』”]*$')
    syllables = re.compile(r'[\p{Han}\p{Hiragana}\p{Katakana}\p{Hangul}]')
    unspaced = re.compile(r'[\p{Han}\p{Hiragana}\p{Katakana}\p{Thai}\p{Lao}\p{Khmer}\p{Myanmar}\u3000-\u303F\uFF00-\uFFEF]')

    def __init__(self, story:Story, chapters:list, cache_path:str='', longest:int=150)->None:
        # chapters: [{"keep", "sentences"}], all the ones of the ebook in order, also the ones left out: their scenes stay.
        # longest: characters of a sentence the TTS engine takes
        self.story = story
        self.dialogue = Dialogue(story)
        self.cache_path = cache_path
        self.keep = [bool(chapter['keep']) for chapter in chapters]
        self.pieces = [Scenes.cut_turns(Scenes.cut(chapter['sentences'], longest), self.dialogue.turns(c + 1)) for c, chapter in enumerate(chapters)]
        self.texts = [[Scenes.plain(piece) for piece in pieces] for pieces in self.pieces]
        # the letters of the chapter before each piece
        self.starts = [[0, *accumulate(len(Scenes.letters(text)) for text in texts)] for texts in self.texts]
        # the seconds of the [prompt] each piece is in, 0 without or when it goes on, None out of them
        self.prompts = [[Scenes.prompt_of(piece) for piece in pieces] for pieces in self.pieces]
        # per chapter [{"scene", "start", "end"}], end excluded, scene None where nothing was read
        self.parts = []
        # locked scenes whose text is not in the ebook anymore
        self.lost = 0
        self._match()

    # ---------------------------------------------------------------------
    # text
    # ---------------------------------------------------------------------
    @staticmethod
    def cut(sentences:list, longest:int=150)->list:
        pieces = []

        def add(piece:str)->None:
            text = Scenes.plain(piece)
            before = Scenes.plain(pieces[-1]) if pieces else ''
            if pieces and not re.search(r'[\p{L}\p{N}]', text):
                # a tag or a punctuation alone
                pieces[-1] = f'{pieces[-1]} {piece}'
            elif Scenes.prompt_of(piece) is None and Scenes.prompt_of((pieces or [''])[-1]) is None and re.search(r'[!?…‽]["”»’)]*$', before) and re.match(r'\p{Ll}', text) and '[pause' not in pieces[-1] and len(before) + 1 + len(text) <= longest:
                # No room! they cried out: who speaks is told with the speech
                pieces[-1] = f'{pieces[-1]} {piece}'
            else:
                pieces.append(piece)

        for sentence in sentences:
            tags = []

            def mark(match:re.Match)->str:
                tags.append(match.group())
                paired = TTS_SML.get(match.group('tag'), {}).get('paired')
                return ('\x03' if match.group('close') else '\x04') if paired else '\x02' if match.group('tag') == 'pause' else '\x01'

            marked = SML_TAG_PATTERN.sub(mark, sentence)
            ends = [m.end() for m in Scenes.piece_end.finditer(marked)] + [len(marked)]
            for tag, m in zip(tags, re.finditer(r'[\x01-\x04]', marked)):
                # a [prompt] is a piece of its own, wherever it is in the sentence
                if SML_TAG_PATTERN.fullmatch(tag).group('tag') == 'prompt':
                    ends.append(m.start() if m.group() == '\x04' else re.compile(r'[^\w\s\x01-\x04]*\s*').match(marked, m.end()).end())
            start, done = 0, 0
            for end in sorted(ends):
                # never inside a [voice:...] ... [/voice]
                if end <= start or marked[:end].count('\x04') > marked[:end].count('\x03'):
                    continue
                part = marked[start:end]
                count = sum(part.count(c) for c in '\x01\x02\x03\x04')
                values = iter(tags[done:done + count])
                piece = re.sub(r'[\x01-\x04]', lambda m: next(values), part).strip()
                start, done = end, done + count
                if piece:
                    add(piece)
            if start < len(marked) and marked[start:].strip():
                # a tag never closed
                values = iter(tags[done:])
                add(re.sub(r'[\x01-\x04]', lambda m: next(values), marked[start:]).strip())
        return pieces

    @staticmethod
    def cut_turns(pieces:list, turns:list)->list:
        # the pieces two characters speak in cut again, turns: see Dialogue.turns()
        cut, position = [], 0
        for piece in pieces:
            end = position + len(Scenes.letters(Scenes.plain(piece)))
            for last, first in turns:
                if position < last and first < end:
                    before, after = Scenes._halves(piece, first - position)
                    if after:
                        cut.append(before)
                        piece, position = after, first
            cut.append(piece)
            position = end
        return cut

    @staticmethod
    def _halves(piece:str, count:int)->tuple:
        # a piece cut before its letter number count, its SML tags aside. All in the first one inside a [voice:...] ... [/voice]
        tags = [(m.start(), m.end()) for m in SML_TAG_PATTERN.finditer(piece)]
        letters = 0
        for i, char in enumerate(piece):
            if any(start <= i < end for start, end in tags):
                continue
            size = len(Scenes.letters(char))
            if size and letters >= count:
                before, after = piece[:i], piece[i:]
                opened = [m for m in SML_TAG_PATTERN.finditer(before) if TTS_SML.get(m.group('tag'), {}).get('paired')]
                if sum(-1 if m.group('close') else 1 for m in opened) > 0:
                    break
                # what opens the second one goes with it
                mark = re.search(r'[¿¡(]*\s*$', before).start()
                return before[:mark].strip(), (before[mark:] + after).strip()
            letters += size
        return piece, ''

    @staticmethod
    def prompt_of(piece:str)->Optional[float]:
        # the seconds of the [prompt] all the words of a piece are in, None when they are not
        match = SML_PROMPT_PATTERN.search(piece)
        if match is None or not Scenes.letters(Scenes.plain(piece)) or Scenes.letters(Scenes.plain(SML_PROMPT_PATTERN.sub(' ', piece))):
            return None
        return float((match.group('seconds') or '0').replace(',', '.'))

    @staticmethod
    def join(a:str, b:str)->str:
        # two pieces in one sentence, no space where the script has none
        last, first = Scenes.plain(a)[-1:], Scenes.plain(b)[:1]
        return a + ('' if Scenes.unspaced.match(last) or Scenes.unspaced.match(first) else ' ') + b

    # ---------------------------------------------------------------------
    # the scenes of the file in the text
    # ---------------------------------------------------------------------
    def _match(self)->None:
        # which shot each piece of the text is in. The text or its cutting may have changed since the scenes were written
        # (another language setting, a chapter corrected, a file edited by hand): what is found again stays
        scenes = self.story.data['scenes']
        old = [(s, h, Scenes.letters(text)) for s, scene in enumerate(scenes) for h, shot in enumerate(scene['shots']) for text in shot['sentences']]
        new = [(c, i, Scenes.letters(text)) for c, texts in enumerate(self.texts) for i, text in enumerate(texts)]
        owners = {}
        if [o[2] for o in old] == [n[2] for n in new]:
            owners = {(c, i): (s, h) for (s, h, _), (c, i, _) in zip(old, new)}
        elif old and new:
            matcher = difflib.SequenceMatcher(None, [o[2] for o in old], [n[2] for n in new], autojunk=False)
            for tag, i1, i2, j1, j2 in matcher.get_opcodes():
                if tag == 'equal':
                    owners.update({new[j1 + k][:2]: old[i1 + k][:2] for k in range(i2 - i1)})
                elif tag == 'replace':
                    self._match_changed(old[i1:i2], new[j1:j2], owners)
        found = set()
        self.parts = []
        for c, texts in enumerate(self.texts):
            holders = [owners.get((c, i)) for i in range(len(texts))]
            self._fill_holes(holders)
            parts, shots = [], []
            for i, owner in enumerate(holders):
                before = holders[i - 1] if i else None
                if not parts or (owner is None) != (before is None) or (owner is not None and owner[0] != before[0]):
                    scene = None
                    if owner is not None:
                        scene = {**scenes[owner[0]], "chapter": c + 1, "shots": []}
                        if owner[0] in found:
                            # one scene over two chapters: a scene each
                            scene['id'] = uuid.uuid4().hex[:8]
                        found.add(owner[0])
                    parts.append({"scene": scene, "start": i, "end": i})
                    before = None
                parts[-1]['end'] = i + 1
                if owner is None:
                    continue
                shots = parts[-1]['scene']['shots']
                if before != owner:
                    shot = scenes[owner[0]]['shots'][owner[1]]
                    shots.append({**shot, "sentences": []})
                shots[-1]['sentences'].append(texts[i])
            for part in parts:
                for shot in part['scene']['shots'] if part['scene'] is not None else []:
                    shot['spoken'] = Story.find_spoken(shot['spoken'], shot['sentences'], 0.0) or ''
                if part['scene'] is not None:
                    part['scene']['shots'] = self._follow_prompts(c, part['start'], part['scene']['shots'])
            self.parts.append(parts)
        self.lost = sum(1 for s, scene in enumerate(scenes) if scene['locked'] and s not in found)

    def _runs(self, c:int, start:int, end:int)->list:
        # the pieces start..end of chapter c as (start, end, seconds): one for each [prompt], None for what is between them
        runs = []
        for i in range(start, end):
            seconds = self.prompts[c][i]
            # [prompt:0] goes on with the one before
            is_new = seconds is not None and (seconds > 0 or '[prompt]' in self.pieces[c][i])
            if runs and not is_new and (runs[-1][2] is None) == (seconds is None):
                runs[-1][1] = i + 1
            else:
                runs.append([i, i + 1, seconds])
        return runs

    def _follow_prompts(self, c:int, start:int, shots:list)->list:
        # the [prompt] tags the user put in the text, or took off it, since these shots were read
        found = []
        for shot in shots:
            runs = self._runs(c, start, start + len(shot['sentences']))
            start = runs[-1][1] if runs else start
            seconds = next((run[2] for run in runs if run[2] is not None), None)
            if shot.get('tag') is not None and seconds is None:
                shot = {**{field: value for field, value in shot.items() if field not in ('tag', 'seconds')}, "kind": 'narration'}
            if shot['kind'] == 'prompt' or seconds is None:
                if shot.get('tag') is not None and shot['tag'] != seconds:
                    shot = {**shot, **self._prompt(shot['sentences'], seconds, ('tag', 'seconds'))}
                found.append(shot)
                continue
            is_first = True
            for first, last, seconds in runs:
                texts = self.texts[c][first:last]
                if seconds is not None:
                    found.append(self._prompt(texts, seconds))
                    continue
                part = {**shot, "sentences": texts, "characters": list(shot['characters']), "spoken": Story.find_spoken(shot['spoken'], texts, 0.0) or ''}
                if not is_first:
                    # it is drawn on its own
                    part = {**{field: value for field, value in part.items() if field not in ('picture', 'motion')}, "id": uuid.uuid4().hex[:8]}
                is_first = False
                found.append(part)
        return found

    def _prompt(self, texts:list, seconds:float, fields:Optional[tuple]=None)->dict:
        # the shot of a [prompt] of the ebook, or these fields of it. No LLM: the words of the user are what is wanted
        text = ' '.join(texts)
        names = [character['name'] for character in self.story.data['characters'] if character['keep'] and Story.mentions(character, text)]
        framing = next((name for name, words in image_framings.items() if words in text.lower()), 'wide')
        length = min(max(seconds, 1), story_prompt_max) if seconds else None
        shot = Story.shot({"kind": 'prompt', "tag": seconds, "seconds": length, "characters": names, "framing": framing, "sentences": texts}, self.story.data['characters'])
        return {field: shot[field] for field in fields} if fields else shot

    @staticmethod
    def _match_changed(old:list, new:list, owners:dict)->None:
        # the same text cut elsewhere, or nearly the same: each new piece to the shot its middle falls in
        before, after = ''.join(o[2] for o in old), ''.join(n[2] for n in new)
        if not before or not after:
            return
        if before != after:
            if max(len(before), len(after)) > 2000:
                # too long to compare letter by letter
                return
            if difflib.SequenceMatcher(None, before, after, autojunk=False).ratio() < 0.6:
                return
        position = 0
        for c, i, letters in new:
            middle = (position + len(letters) / 2) * len(before) / len(after)
            position += len(letters)
            end = 0
            for s, h, text in old:
                end += len(text)
                if middle < end:
                    break
            owners[(c, i)] = (s, h)

    @staticmethod
    def _fill_holes(holders:list)->None:
        # a few words added in the middle of a scene are part of the shot before them
        i = 0
        while i < len(holders):
            if holders[i] is not None:
                i += 1
                continue
            end = next((j for j in range(i, len(holders)) if holders[j] is not None), len(holders))
            if 0 < i and end < len(holders) and end - i < story_shot_pieces and holders[i - 1][0] == holders[end][0]:
                holders[i:end] = [holders[i - 1]] * (end - i)
            i = end

    def _drafts(self)->list:
        # [(chapter, scene, its first piece)] of the movie where nobody told yet what some shots show
        return [(c, part['scene'], part['start']) for c, parts in enumerate(self.parts) if self.keep[c] for part in parts if part['scene'] is not None and any(shot.get('draft') for shot in Story.shown(part['scene']))]

    def todo(self)->bool:
        return bool(self._drafts())

    def todo_scenes(self)->bool:
        return any(part['scene'] is None or not part['scene']['shots'] for c, parts in enumerate(self.parts) if self.keep[c] for part in parts)

    def again(self, scene_id:Optional[str]=None)->None:
        # the shots of one scene cut and read again, else the ones of every scene that is not locked. What is left out stays so
        for c, parts in enumerate(self.parts):
            for part in parts if self.keep[c] else []:
                scene = part['scene']
                if scene is None or (scene['locked'] if scene_id is None else scene['id'] != scene_id):
                    continue
                left_out, piece = set(), part['start']
                for shot in scene['shots']:
                    left_out.update(range(piece, piece + len(shot['sentences'])) if not shot.get('keep', True) else [])
                    piece += len(shot['sentences'])
                scene['shots'] = self._cut(c, part['start'], part['end'], left_out)

    def again_scenes(self, chapter:Optional[int]=None)->None:
        # every scene of this chapter, of all of them by default, is looked for again. Not the locked ones, nor the ones whose place in the
        # movie the user chose
        for c, parts in enumerate(self.parts):
            if not self.keep[c] or chapter not in (None, c + 1):
                continue
            merged = []
            for part in parts:
                if part['scene'] is not None and not part['scene']['locked'] and not part['scene']['outline_locked']:
                    part = {**part, "scene": None}
                if merged and part['scene'] is None and merged[-1]['scene'] is None:
                    merged[-1]['end'] = part['end']
                else:
                    merged.append(part)
            self.parts[c] = merged

    def store(self)->None:
        # into the story, ready to be saved
        self.story.data['scenes'] = [part['scene'] for parts in self.parts for part in parts if part['scene'] is not None and part['scene']['shots']]
        self.story.tidy_scenes()

    def sentences(self, c:int, limit:int, ceiling:int, current:list)->list:
        # the sentences of chapter c for the TTS engine: of at most limit characters, a short last one goes with the one before
        # up to ceiling, and none over two shots. current as it is when none of its sentences is: its audio may exist already
        shots = [len(shot['sentences']) for part in self.parts[c] if part['scene'] is not None for shot in part['scene']['shots']] if all(part['scene'] is not None for part in self.parts[c]) else []
        if not shots:
            return current
        groups, start = [], 0
        for count in shots:
            groups.append(self.pieces[c][start:start + count])
            start += count
        ends, position = set(), 0
        for sentence in current:
            position += len(Scenes.letters(Scenes.plain(sentence)))
            ends.add(position)
        cuts, position = set(), 0
        for group in groups:
            position += sum(len(Scenes.letters(Scenes.plain(piece))) for piece in group)
            cuts.add(position)
        if cuts <= ends:
            return current
        sentences = []
        for group in groups:
            lines = []
            for piece in group:
                if lines and len(Scenes.plain(lines[-1])) + 1 + len(Scenes.plain(piece)) <= limit:
                    lines[-1] = Scenes.join(lines[-1], piece)
                else:
                    lines.append(piece)
            if len(lines) > 1 and len(Scenes.plain(lines[-1])) <= limit // 2 and len(Scenes.plain(lines[-2])) + 1 + len(Scenes.plain(lines[-1])) <= ceiling:
                last = lines.pop()
                lines[-1] = Scenes.join(lines[-1], last)
            sentences += lines
        return sentences

    def speeches(self, c:int)->list:
        # where somebody speaks in chapter c: [{"shot", "start", "end", "spoken"}], start and end counted in letters() from the
        # beginning of the chapter, spoken False for what the narrator says in between. The shots nobody reads too, spoken False
        speeches, position, i = [], 0, 0
        for part in self.parts[c]:
            for shot in (part['scene']['shots'] if part['scene'] is not None else []) or [None]:
                count = len(shot['sentences']) if shot is not None else part['end'] - part['start']
                text = ' '.join(self.texts[c][i:i + count])
                i += count
                if shot is not None and shot['speaker']:
                    done = 0
                    for start, end in Story.spoken_spans(shot['spoken'], text):
                        speeches.append({"shot": shot, "start": position + done, "end": position + len(Scenes.letters(text[:start])), "spoken": False})
                        done = len(Scenes.letters(text[:end]))
                        speeches.append({"shot": shot, "start": speeches[-1]['end'], "end": position + done, "spoken": True})
                    speeches.append({"shot": shot, "start": position + done, "end": position + len(Scenes.letters(text)), "spoken": False})
                elif shot is not None and self.story.silence(shot) is not None:
                    speeches.append({"shot": shot, "start": position, "end": position + len(Scenes.letters(text)), "spoken": False})
                position += len(Scenes.letters(text))
        return [speech for speech in speeches if speech['start'] < speech['end']]

    def owners(self, c:int, sentences:list)->list:
        # (scene, shot) of each of these sentences of chapter c, the one where it begins, None where nothing was read. For the
        # movie: the audio has these sentences
        ends, position, i = [], 0, 0
        for part in self.parts[c]:
            for shot in (part['scene']['shots'] if part['scene'] is not None else []) or [None]:
                count = len(shot['sentences']) if shot is not None else part['end'] - part['start']
                position += len(Scenes.letters(' '.join(self.texts[c][i:i + count])))
                i += count
                ends.append((position, (part['scene'], shot) if shot is not None else None))
        owners, position, k = [], 0, 0
        for sentence in sentences:
            while k + 1 < len(ends) and ends[k][0] <= position:
                k += 1
            owners.append(ends[k][1] if ends else None)
            position += len(Scenes.letters(Scenes.plain(sentence)))
        return owners

    def spoken(self, c:int, sentences:list)->list:
        # the parts of each of these sentences somebody says, the rest is the narrator's: [(from, to)] in shares of its letters
        spans = [(speech['start'], speech['end']) for speech in self.speeches(c) if speech['spoken']]
        found, position = [], 0
        for sentence in sentences:
            count = len(Scenes.letters(Scenes.plain(sentence)))
            parts = [(max(start, position), min(end, position + count)) for start, end in spans]
            found.append([(round((start - position) / count, 4), round((end - position) / count, 4)) for start, end in parts if start < end])
            position += count
        return found

    # ---------------------------------------------------------------------
    # reading
    # ---------------------------------------------------------------------
    def _asker(self, llm:LLMEngine)->Callable:
        cache = AnswerCache(self.cache_path)
        self.failed = 0

        def ask(prompt:str, schema:dict, on_progress:Callable[[float], None])->Optional[dict]:
            # None when the LLM has no usable answer for this part of the text
            key = hashlib.md5(f"{llm.label}\n{self.story.kind['guide']}{prompt}".encode('utf-8')).hexdigest()
            answer = cache.get(key)
            if answer is None:
                try:
                    answer = llm.ask(self.story.prompt('scenes_system'), prompt, schema, on_progress)
                except ValueError as e:
                    print(f'Scenes.read(): {e}')
                    return None
                cache.put(key, answer)
            return answer

        return ask

    def _end(self, llm:LLMEngine, warn:Callable[[str], None])->None:
        if self.failed:
            warn(legends['msg_scenes_skipped'].format(count=self.failed))
        self.story.data['model'] = llm.label
        self.store()

    def read_scenes(self, llm:LLMEngine, title:str, language:str, on_step:Callable[[float, str], None], warn:Callable[[str], None])->None:
        # the scenes wherever the text has none, their text cut into shots
        ask = self._asker(llm)
        gaps = [(c, part) for c, parts in enumerate(self.parts) if self.keep[c] for part in parts if part['scene'] is None]
        requests = [(c, part, start, end) for c, part in gaps for start, end in self._ranges(c, part['start'], part['end'], story_scenes_bytes)]
        for idx, (c, part, start, end) in enumerate(requests):
            count = sum(len(p['scenes']) if 'scenes' in p else 1 for parts in self.parts for p in parts if 'scenes' in p or p['scene'] is not None)
            desc = legends['msg_scenes_reading'].format(idx=idx + 1, total=len(requests), count=count)
            on_step(idx / len(requests), desc)
            self._read_scenes(ask, c, part, start, end, title, language, lambda fraction: on_step((idx + fraction) / len(requests), desc))
        for c, parts in enumerate(self.parts):
            self.parts[c] = [p for part in parts for p in part.get('scenes', [part])]
            for part in self.parts[c] if self.keep[c] else []:
                if not part['scene']['shots']:
                    part['scene']['shots'] = self._cut(c, part['start'], part['end'])
        used = {Story.key(part['scene']['place']) for parts in self.parts for part in parts if part['scene'] is not None}
        self.story.data['places'] = [place for place in self.story.data['places'] if Story.key(place['name']) in used]
        self._end(llm, warn)

    def read(self, llm:LLMEngine, title:str, language:str, on_step:Callable[[float, str], None], warn:Callable[[str], None])->None:
        # what we see in the shots of the movie nobody told yet, scene by scene
        ask = self._asker(llm)
        todo = self._drafts()
        total = sum(1 for c, scene, start in todo for shot in Story.shown(scene) if shot.get('draft'))
        done = 0
        for idx, (c, scene, start) in enumerate(todo):
            desc = legends['msg_shots_reading'].format(idx=idx + 1, total=len(todo), title=scene['title'])
            texts, piece = {}, start
            for shot in scene['shots']:
                texts[shot['id']] = self._spoken_text(c, piece, piece + len(shot['sentences']))
                piece += len(shot['sentences'])
            shots = Story.shown(scene)
            drafts = [i for i, shot in enumerate(shots) if shot.get('draft')]
            i = 0
            while i < len(drafts):
                # one after the other in the scene, a shot told already is between two requests
                count = next((n for n in range(1, story_shots_max) if drafts[i + n:i + n + 1] != [drafts[i] + n]), story_shots_max)
                on_step(done / total, desc)
                self._read_shots(ask, scene, shots, drafts[i], count, texts, title, language, lambda fraction: on_step((done + 0.3 * fraction * count) / total, desc))
                i += count
                done += count
            Scenes._vary(shots, drafts)
            self._gather(scene)
        self._end(llm, warn)

    def _cut(self, c:int, start:int, end:int, left_out:Optional[set]=None)->list:
        # the pieces start..end of chapter c as the shots of a scene, drafts but the [prompt] ones. What is left out has shots of its own
        left_out = left_out or set()
        shots = []
        for first, last, seconds in self._runs(c, start, end):
            if seconds is not None:
                shots.append(self._prompt(self.texts[c][first:last], seconds))
                continue
            while first < last:
                is_kept = first not in left_out
                stop = next((i for i in range(first, last) if (i not in left_out) != is_kept), last)
                for a, b in self.cut_shots(c, first, stop):
                    shots += self._draft(c, a, b, is_kept)
                first = stop
        return shots

    def _ranges(self, c:int, start:int, end:int, size:int)->list:
        # start..end in ranges of at most size utf-8 bytes, cut after a paragraph when one ends in their second half
        ranges = []
        while start < end:
            stop, length = start, 0
            paragraph = None
            while stop < end:
                length += len(self.texts[c][stop].encode('utf-8'))
                if length > size and stop > start:
                    break
                stop += 1
                if length > size // 2 and '[pause' in self.pieces[c][stop - 1]:
                    paragraph = stop
            stop = paragraph if paragraph is not None and stop < end else stop
            ranges.append((start, stop))
            start = stop
        return ranges

    @staticmethod
    def seconds(text:str)->float:
        # how long it takes to read, about. A chinese or japanese character, a korean syllable: several letters
        letters = Scenes.letters(text)
        return (len(letters) + 2 * len(Scenes.syllables.findall(letters))) / story_shot_letters

    def cut_shots(self, c:int, start:int, end:int)->list:
        # the pieces start..end put together into shots: [(first, last)], last excluded. One speaker at most in each, about as long as
        # story_shot_seconds tells, cut rather where a voice or a paragraph ends, and not inside a sentence. By the text only: a small
        # LLM makes a shot of each sentence
        usual, longest = story_shot_seconds
        # the title of the chapter is a shot of its own, or some
        heading = self._heading(c) - start
        voices = [Dialogue.most(self.dialogue.said(c + 1, self.starts[c][i], self.starts[c][i + 1])) for i in range(start, end)]
        lengths = [Scenes.seconds(text) for text in self.texts[c][start:end]]
        # what a cut before each piece costs: a shot more, a sentence in two
        prices = [0.1] + [0.1 if Scenes.sentence_end.search(text) else 0.4 for text in self.texts[c][start:end - 1]]
        # the cheapest way to cut the pieces up to each one: (its cost, the first piece of its last shot)
        best = [(0.0, 0)]
        for last in range(1, len(lengths) + 1):
            length, cost, speaker = 0.0, 0.0, ''
            choices = []
            for first in range(last - 1, -1, -1):
                length += lengths[first]
                if first + 1 < last:
                    cost += (0.3 if voices[first] != voices[first + 1] else 0) + (0.5 if '[pause' in self.pieces[c][start + first] else 0)
                    if length > longest or (speaker and voices[first] and voices[first] != speaker) or first < heading < last:
                        break
                speaker = speaker or voices[first]
                choices.append((best[first][0] + prices[first] + cost + ((length - usual) / usual) ** 2, first))
            best.append(min(choices))
        cuts = []
        while end > start:
            first = start + best[end - start][1]
            cuts.insert(0, (first, end))
            end = first
        return cuts

    def _paragraphs(self, c:int, start:int, end:int)->list:
        # the paragraphs of start..end: [(first, last)], last excluded. A long one is cut, a scene can start in the middle of it
        paragraphs, first, length = [], start, 0
        for piece in range(start, end):
            length += len(self.texts[c][piece].encode('utf-8'))
            if piece + 1 == end or '[pause' in self.pieces[c][piece] or length > story_paragraph_bytes:
                paragraphs.append((first, piece + 1))
                first, length = piece + 1, 0
        return paragraphs

    def _heading(self, c:int)->int:
        # the pieces before the text of the chapter: short paragraphs nobody says. A small LLM takes "The Red Lion" for the place of the first scene
        for first, last in self._paragraphs(c, 0, len(self.texts[c])):
            words = Dialogue.word.findall(' '.join(self.texts[c][first:last]))
            if len(words) > story_heading_words or self.dialogue.said(c + 1, self.starts[c][first], self.starts[c][last]):
                return first
        return 0

    def _spoken_text(self, c:int, start:int, end:int)->str:
        # these pieces as a book prints them: (Tom) “Good morning!” said Tom
        texts, before = [], ''
        for piece in range(start, end):
            text = self.texts[c][piece]
            said = self.dialogue.said(c + 1, self.starts[c][piece], self.starts[c][piece + 1])
            speaker = Dialogue.most(said)
            if speaker:
                places = [i for i, char in enumerate(text) for _ in Scenes.letters(char)]
                for a, b in reversed(said[speaker]):
                    last = places[b - 1] + 1
                    last += len(re.match(r'[,.!?…‽。！？،؟।۔]*', text[last:]).group())
                    first = places[a] - len(re.search(r'[¿¡]*$', text[:places[a]]).group())
                    text = f'{text[:first]}“{text[first:last]}”{text[last:]}'
                if speaker != before:
                    text = f'({story_somebody_name if speaker == story_somebody else speaker}) {text}'
            before = speaker or before
            texts.append(text)
        return ' '.join(texts).replace('” “', ' ')

    def _cast(self, text:str, names:list, only:bool)->tuple:
        # the characters to choose from as (names, lines of the prompt): names, the ones the text has, who tells the story,
        # then, unless only, the most mentioned ones
        characters = [c for c in self.story.data['characters'] if c['keep']]
        cast = [c for c in characters if c['name'] in names or c['narrator'] or Story.mentions(c, text)]
        others = [c for c in characters if not any(c is member for member in cast)]
        if not only or not cast:
            cast += others[:max(0, story_cast_max - len(cast))]
        cast = cast[:story_cast_max]
        lines = []
        for character in cast:
            about = [character[field] for field in ('gender', 'age') if character[field] != 'unknown']
            about += ['tells the story as "I"'] if character['narrator'] else []
            lines.append(f"- {character['name']}" + (f" (also: {', '.join(character['aliases'][:5])})" if character['aliases'] else '') + (f": {', '.join(about)}" if about else ''))
        return [c['name'] for c in cast], '\n'.join(lines) or '- (none)'

    @staticmethod
    def _items(answer:Optional[dict], field:str, texts:list)->list:
        # the scenes or shots of an answer, their "first" growing from 1 to the last of texts. A small model counts badly: the
        # words it copied from the text correct the number. What is out of order is left out
        starts = [Scenes.letters(text) for text in texts]
        items = []
        for item in (answer or {}).get(field) or []:
            try:
                first = int(item['first'])
            except (TypeError, KeyError, ValueError):
                continue
            if not items:
                items.append({**item, "first": 1})
                continue
            begins = Scenes.letters(str(item.get('begins') or ''))
            if begins and not (1 <= first <= len(texts) and starts[first - 1].startswith(begins)):
                same = [i + 1 for i, start in enumerate(starts) if start.startswith(begins) and i + 1 > items[-1]['first']]
                first = min(same, key=lambda i: abs(i - first)) if same else first
            if items[-1]['first'] < first <= len(texts):
                items.append({**item, "first": first})
        return items

    @staticmethod
    def _line(value:object)->str:
        return Story._description(value)

    def _read_scenes(self, ask:Callable, c:int, part:dict, start:int, end:int, title:str, language:str, on_progress:Callable[[float], None])->None:
        # the scenes of start..end added to part['scenes']: first where they start, then each one on its own. Asked for all of it at once,
        # a small LLM makes a scene of each sentence, the same one again and again
        found = part.setdefault('scenes', [])
        parts = self.parts[c]
        position = next(i for i, p in enumerate(parts) if p is part)
        before = found[-1]['scene'] if found else parts[position - 1]['scene'] if position else None
        shown = min(max(start, self._heading(c)), end - 1)
        paragraphs = self._paragraphs(c, shown, end)
        texts = [' '.join(self.texts[c][first:last]) for first, last in paragraphs]
        names, cast = self._cast(' '.join(texts), before['characters'] if before is not None else [], False)
        passage = story_scenes_text.format(title=title, cast=cast, passage='\n'.join(f'[{i + 1}] {text}' for i, text in enumerate(texts)))
        just_before = lambda: ', '.join(before[field] for field in ('title', 'place', 'time', 'staging') if before[field]) if before is not None else '(none, a chapter starts here)'
        prompt = passage + self.story.prompt('scenes').format(language=language, before=just_before())
        answer = Scenes._answer(ask, prompt, story_scenes_schema, lambda fraction: on_progress(0.3 * fraction))
        listed = Scenes._items(answer, 'scenes', texts)
        rest = None
        if not listed:
            self.failed += 1
            listed = [{"first": 1}]
        elif len(answer['scenes']) >= story_scenes_max and listed[-1]['first'] < len(paragraphs):
            # the list was full: what comes after its last paragraph is asked again
            rest, end = end, paragraphs[listed[-1]['first']][0]
        places = []
        for item in listed:
            if not places or not self._goes_on(places[-1], item):
                places.append(item)
            elif not places[-1].get('time'):
                places[-1]['time'] = item.get('time')
        items = []
        for idx, item in enumerate(places):
            stop = places[idx + 1]['first'] - 1 if idx + 1 < len(places) else sum(1 for first, _ in paragraphs if first < end)
            items += [{**item, "first": item['first'] + i, "goes_on": i > 0} for i in self._cut_long(c, paragraphs[item['first'] - 1:stop])]
        for idx, item in enumerate(items):
            first = paragraphs[item['first'] - 1][0]
            last = paragraphs[items[idx + 1]['first'] - 1][0] if idx + 1 < len(items) else end
            prompt = passage + self.story.prompt('scene').format(
                language=language, before=just_before(), first=item['first'], last=sum(1 for start_of, _ in paragraphs if start_of < last), begins=texts[item['first'] - 1][:story_begins_letters].strip(),
                places='\n'.join(f"- {place['name']}" for place in self.story.data['places'][-60:]) or '- (none yet)'
            )
            sheet = Scenes._answer(ask, prompt, story_scene_schema(names), lambda fraction: on_progress(0.3 + 0.7 * (idx + fraction) / len(items)))
            if sheet is None:
                # the place and the time are known, its shots can still be read, the user does the rest
                self.failed += 1
                sheet = item
            present = [name for name in dict.fromkeys(sheet.get('characters') or []) if name in names]
            lines = {field: Scenes._line(sheet.get(field)) for field in ('title', 'summary', 'time', 'mood', 'staging')}
            place, look = Scenes._line(sheet.get('place')), Scenes._line(sheet.get('look'))
            goes_on = bool(found) and (item['goes_on'] or (idx == 0 and answer is not None and answer.get('goes_on') is True))
            if goes_on and before['place']:
                # a small LLM gives another name to the same room
                place, look = before['place'], look if Story.key(place) == Story.key(before['place']) else ''
                lines['time'] = before['time'] or lines['time']
            place = self._place(place, look)
            length = self._seconds(c, first, last)
            before_length = self._seconds(c, found[-1]['start'], found[-1]['end']) if found else 0
            if found and (goes_on or self._goes_on(before, {"chapter": c + 1, "place": place, **lines})) and (before_length + length <= story_scene_longest or min(before_length, length) < story_scene_shortest):
                found[-1]['end'] = last
                if length > before_length:
                    before.update({field: lines[field] or before[field] for field in ('title', 'mood')})
                before['time'] = before['time'] or lines['time']
                before['characters'] = list(dict.fromkeys(before['characters'] + present))
                before.update({field: Scenes._played(before[field], lines[field]) for field in ('summary', 'staging')})
                continue
            before = Story.scene({"chapter": c + 1, "place": place, **lines, "characters": present, "shots": []}, self.story.data['characters'])
            found.append({"scene": before, "start": first if idx else start, "end": last})
        if rest is not None:
            self._read_scenes(ask, c, part, end, rest, title, language, on_progress)

    def _goes_on(self, before:dict, scene:dict)->bool:
        # several subjects are explained in one place
        return self.story.kind['prompts'] == 'story' and Story.goes_on(before, scene)

    def _seconds(self, c:int, start:int, end:int)->float:
        # how long the pieces start..end last, about, with the silence after each of their shots
        return Scenes.seconds(' '.join(self.texts[c][start:end])) * (1 + story_shot_silence / story_shot_seconds[0])

    def _cut_long(self, c:int, paragraphs:list)->list:
        # where the scenes of these paragraphs start, all in one place: [0] when they are short enough for one, else parts of about the same
        # length. Rather where the narrator tells something than between two lines of a talk: somebody comes, leaves, stands up
        times = [0.0]
        for first, last in paragraphs:
            times.append(times[-1] + self._seconds(c, first, last))
        count = math.ceil(times[-1] / story_scene_longest)
        talks = {i for i, (first, _) in enumerate(paragraphs) if self.dialogue.said(c + 1, self.starts[c][first], self.starts[c][first + 1])}
        starts = [0]
        for part in range(1, count):
            after = range(starts[-1] + 1, len(paragraphs))
            if after:
                starts.append(min(after, key=lambda i: abs(times[i] - times[-1] * part / count) + (story_scene_shortest if i in talks else 0)))
        return starts

    @staticmethod
    def _played(before:str, more:str)->str:
        # what happens in a scene that goes on, or its staging. A small LLM often tells the beginning again in other words: then only the longest one
        known, words = (set(Dialogue.word.findall(Story.key(text))) for text in (before, more))
        return max(before, more, key=len) if len(words & known) * 2 >= len(words) else f'{before} {more}'.strip()

    @staticmethod
    def _answer(ask:Callable, prompt:str, schema:dict, on_progress:Callable[[float], None])->Optional[dict]:
        try:
            return ask(prompt, schema, on_progress)
        except LLMTruncated:
            return None

    def _place(self, name:str, look:str)->str:
        # one sheet per place, the longest description of it. The one of the user is never changed
        if not Story.key(name):
            return ''
        place = next((p for p in self.story.data['places'] if Story.key(p['name']) == Story.key(name)), None)
        if place is None:
            place = {"name": name, "look": '', "locked": False}
            self.story.data['places'].append(place)
        if not place['locked'] and len(look) > len(place['look']):
            place['look'] = look
        return place['name']

    def _read_shots(self, ask:Callable, scene:dict, shots:list, first:int, count:int, texts:dict, title:str, language:str, on_progress:Callable[[float], None])->None:
        # what the shots number first and the next ones show, count of them. shots: the ones of the scene in the movie. texts: {id: what is heard}
        done = first
        while done < first + count:
            some = shots[done:first + count]
            names, cast = self._cast(' '.join(sentence for shot in some for sentence in shot['sentences']), scene['characters'], True)
            last = shots[done - 1] if done else None
            before = '(none, the scene starts here)' if last is None else ', '.join(value for value in (', '.join(last['characters']), last['framing'], last['action']) if value)
            prompt = self.story.prompt('shots').format(
                title=title, language=language, cast=cast, before=before, count=len(some), staging=scene['staging'] or '-',
                part=f'{done + 1}-{done + len(some)} of the {len(shots)}',
                passage='\n'.join(f"[{i + 1}] {texts[shot['id']]}" for i, shot in enumerate(some)),
                scene=', '.join(scene[field] for field in ('title', 'place', 'time', 'mood') if scene[field]) or '-'
            )
            try:
                answer = ask(prompt, story_shots_schema(names, len(some)), on_progress)
            except LLMTruncated:
                answer = {}
            # an external server may give less of them: the rest is asked again
            items = [item for item in (answer or {}).get('shots') or [] if isinstance(item, dict)][:len(some)]
            if not items and answer is not None and len(some) > 1:
                # too much at once: its two halves
                half = len(some) // 2
                self._read_shots(ask, scene, shots, done, half, texts, title, language, on_progress)
                done += half
                continue
            if not items:
                # nothing told: their text is what is drawn
                self.failed += 1
                items = [{}] * len(some)
            for item, shot in zip(items, some):
                Scenes._film(item, names, shot)
            done += len(items)

    @staticmethod
    def _vary(shots:list, drafts:list)->None:
        # a scene opens on the whole place, and two shots in a row never show the same people from as near: cut together, they jump. drafts:
        # the numbers of the ones just read, the others stay
        for i in drafts:
            shot, before = shots[i], shots[i - 1] if i else None
            if before is None:
                shot['framing'] = 'wide' if shot['kind'] == 'narration' else shot['framing']
            elif shot['characters'] and shot['framing'] == before['framing'] and set(shot['characters']) == set(before['characters']) and before['kind'] != 'prompt':
                shot['framing'] = {"wide": 'full', "full": 'medium', "medium": 'close-up', "close-up": 'medium', "detail": 'close-up'}[shot['framing']]

    def _draft(self, c:int, start:int, end:int, is_kept:bool)->list:
        # the shot of the pieces start..end of chapter c, one for each character who speaks there: what we see comes later
        flags = {"draft": True} if is_kept else {"keep": False, "draft": True}
        shot = Story.shot({"sentences": self.texts[c][start:end], **flags}, self.story.data['characters'])
        return self.dialogue.cast(shot, c + 1, self.starts[c][start])

    @staticmethod
    def _film(item:dict, names:list, shot:dict)->None:
        # what the LLM tells of a draft
        present = [name for name in dict.fromkeys(item.get('characters') or []) if name in names]
        if present:
            # who speaks may not be seen
            shot['characters'] = present
        shot['framing'] = item.get('framing') if item.get('framing') in story_framings else 'medium'
        shot['action'] = Scenes._line(item.get('action'))
        if item.get('thought') is True and shot['speaker']:
            shot['kind'] = 'thought'
        shot.pop('draft', None)

    @staticmethod
    def _gather(scene:dict)->None:
        # everybody seen or heard in a shot is in the scene
        names = [name for shot in Story.shown(scene) for name in (*shot['characters'], shot['speaker']) if name and name != story_somebody]
        scene['characters'] = list(dict.fromkeys(scene['characters'] + names))

    # ---------------------------------------------------------------------
    # corrections of the user, on the scenes of the project file
    # ---------------------------------------------------------------------
    @staticmethod
    def find(scenes:list, item_id:str)->tuple:
        # (index of the scene, index of the shot or None) of a scene or shot id
        for s, scene in enumerate(scenes):
            if scene['id'] == item_id:
                return s, None
            for h, shot in enumerate(scene['shots']):
                if shot['id'] == item_id:
                    return s, h
        return None, None

    @staticmethod
    def cut_shot(scenes:list, shot_id:str, at:int)->str:
        # a new shot from its piece of text number at, with the same sheet. Returns the id of the shot to show
        s, h = Scenes.find(scenes, shot_id)
        shot = scenes[s]['shots'][h]
        if not 0 < at < len(shot['sentences']):
            error = legends['error_scenes_cut_shot']
            raise ValueError(error)
        new = {**shot, "id": uuid.uuid4().hex[:8], "characters": list(shot['characters']), "sentences": shot['sentences'][at:]}
        # it is drawn on its own
        new.pop('picture', None)
        new.pop('motion', None)
        shot['sentences'] = shot['sentences'][:at]
        for part in (shot, new):
            part['spoken'] = Story.find_spoken(part['spoken'], part['sentences'], 0.0) or ''
            if part['kind'] == 'prompt':
                part['seconds'] = Story.prompt_seconds(part['sentences'])
        if new.get('tag') is not None:
            # it goes on with the same [prompt]
            new['tag'] = 0.0
        scenes[s]['shots'].insert(h + 1, new)
        scenes[s]['locked'] = True
        return new['id']

    @staticmethod
    def join_shot(scenes:list, shot_id:str)->str:
        # a shot into the one before it, whose sheet stays
        s, h = Scenes.find(scenes, shot_id)
        if not h:
            error = legends['error_scenes_join_shot']
            raise ValueError(error)
        if scenes[s]['shots'][h].get('tag') is not None and scenes[s]['shots'][h - 1]['kind'] != 'prompt':
            error = legends['error_scenes_prompt_tag']
            raise ValueError(error)
        if Story.is_shown(scenes[s], scenes[s]['shots'][h]) != Story.is_shown(scenes[s], scenes[s]['shots'][h - 1]):
            error = legends['error_scenes_left_out']
            raise ValueError(error)
        shot = scenes[s]['shots'].pop(h)
        before = scenes[s]['shots'][h - 1]
        if before['speaker'] and (before['spoken'] or shot['spoken'] or shot['speaker'] != before['speaker']):
            # what both say, nothing more when the second one is not the same speaker
            words = [before['spoken'] or ' '.join(before['sentences'])] + ([shot['spoken'] or ' '.join(shot['sentences'])] if shot['speaker'] == before['speaker'] else [])
            before['spoken'] = Story.find_spoken(' '.join(words), before['sentences'] + shot['sentences']) or ''
        elif not before['speaker'] and shot['speaker'] and before['kind'] == 'narration':
            # the narrator, then somebody
            words = shot['spoken'] or ' '.join(shot['sentences'])
            before.update({"kind": shot['kind'], "speaker": shot['speaker'], "spoken": Story.find_spoken(words, before['sentences'] + shot['sentences']) or ''})
        before['sentences'] += shot['sentences']
        if before['kind'] == 'prompt':
            before['seconds'] = min(before['seconds'] + shot.get('seconds', 0), story_prompt_max)
        before['characters'] = list(dict.fromkeys(before['characters'] + shot['characters']))
        scenes[s]['locked'] = True
        return before['id']

    @staticmethod
    def prompt_scene(scenes:list, scene_id:str)->None:
        # the narration of a scene becomes the prompts of its pictures, not read. Read again when all of it is
        scene = scenes[Scenes.find(scenes, scene_id)[0]]
        told = [shot for shot in scene['shots'] if shot['kind'] in ('narration', 'prompt') and shot.get('tag') is None]
        is_prompt = any(shot['kind'] == 'narration' for shot in told)
        for shot in told:
            if is_prompt and shot['kind'] == 'narration':
                shot.update({"kind": 'prompt', "seconds": Story.prompt_seconds(shot['sentences'])})
            elif not is_prompt:
                shot['kind'] = 'narration'
                shot.pop('seconds', None)
        if told:
            scene['locked'] = True

    @staticmethod
    def cut_scene(scenes:list, shot_id:str)->str:
        # a new scene from this shot on, with the same sheet. Returns its id
        s, h = Scenes.find(scenes, shot_id)
        if not h:
            error = legends['error_scenes_cut_scene']
            raise ValueError(error)
        scene = scenes[s]
        new = {**scene, "id": uuid.uuid4().hex[:8], "characters": list(scene['characters']), "shots": scene['shots'][h:], "locked": True}
        shown = [shot['id'] for shot in Story.shown(scene)]
        scene.update({"shots": scene['shots'][:h], "locked": True})
        scenes.insert(s + 1, new)
        for part in (scene, new):
            Story.pick(part, shown)
        return new['id']

    @staticmethod
    def join_scene(scenes:list, scene_id:str)->str:
        # a scene into the one before it, whose sheet stays. A chapter always starts a scene
        s, _ = Scenes.find(scenes, scene_id)
        if not s or scenes[s - 1]['chapter'] != scenes[s]['chapter']:
            error = legends['error_scenes_join_scene']
            raise ValueError(error)
        if not Story.shown(scenes[s - 1]):
            error = legends['error_scenes_left_out']
            raise ValueError(error)
        scene = scenes.pop(s)
        before = scenes[s - 1]
        # what each one has in the movie stays
        shown = [shot['id'] for part in (before, scene) for shot in Story.shown(part)]
        before['shots'] += scene['shots']
        Story.pick(before, shown)
        before['outline_locked'] = before['outline_locked'] or scene['outline_locked']
        before['characters'] = list(dict.fromkeys(before['characters'] + scene['characters']))
        before['locked'] = True
        return before['id']
