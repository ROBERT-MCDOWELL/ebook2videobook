import os, json, uuid, hashlib, difflib
import regex as re

from bisect import bisect_right
from collections import Counter
from itertools import accumulate
from typing import Callable, Optional
from lib.classes.e2a_sml.llm_config import narrator_name
from lib.classes.e2a_sml.llm_reader import LLMReader, cut_told
from lib.classes.llm_engine import LLMEngine, LLMTruncated
from lib.classes.story import Story
from lib.conf_llm import story_somebody, story_reader_ages, story_line_words
from lib.conf_models import SML_TAG_PATTERN
from lib.lang import legends

class BookReader(LLMReader):
    # The reader of E2A-SML with the LLM of e2v: one server for all the storyboard, its progress on the bar of e2v

    class Asker:
        # LLMEngine as the reader calls it: None when there is no usable answer
        def __init__(self, llm:LLMEngine)->None:
            self.llm = llm
            self.label = llm.label

        def ask(self, system:str, prompt:str, schema:dict, max_tokens:int=0)->Optional[dict]:
            try:
                return self.llm.ask(system, prompt, schema)
            except (ValueError, LLMTruncated) as e:
                print(f'BookReader.ask(): {type(e).__name__} {e}')
                return None

    def __init__(self, llm:LLMEngine, cache_path:str, on_step:Callable[[float, str], None])->None:
        super().__init__(BookReader.Asker(llm), cache_path)
        self.on_step = on_step
        self.people = {}
        # the character who tells the book as "I"
        self.teller = ''
        self.count, self.done = 0, 0

    def _passages(self)->list:
        passages = super()._passages()
        self.count = len(passages)
        return passages

    def _read_passage(self, passage:list, before:str, known:Counter)->None:
        self.on_step(0.9 * self.done / self.count, legends['msg_dialogue_reading'].format(idx=self.done + 1, total=self.count, count=len(known)))
        self.done += 1
        super()._read_passage(passage, before, known)

    def _read_told(self, passage:list)->None:
        super()._read_told(passage)
        for key in self._keys(passage):
            if self.told.get(key):
                a, b, _ = self.speeches[key[0]][key[1]]
                self.told[key] = [self._clause(self.paragraphs[key[0]][a:b], str(words)) for words in self.told[key]]

    @staticmethod
    def _clause(line:str, words:str)->str:
        # what the book tells inside a speech, from its first word: a small LLM often gives the end alone, "sans se retourner" of
        # "Tu es en retard, dit Julien sans se retourner."
        words = words.strip(' ,.;:')
        at = line.find(words) if words else -1
        start = re.search(r'(?<=[,;:!?…]\s)\p{Ll}[^,;:.!?…]*$', line[:at]) if at > 0 else None
        return start.group() + words if start and len(start.group().split()) <= 3 else words

    def _take_turns(self, passage:list)->None:
        super()._take_turns([part for part in passage if not (part[0] and self._is_aside(part[0] - 1))])

    def _is_aside(self, p:int)->bool:
        # words the narrator quotes in a paragraph of narration, a phone call, a memory: the speech of the next paragraph does not answer them
        speeches, paragraph = self.speeches[p], self.paragraphs[p]
        if not speeches:
            return False
        before, after = (len(Dialogue.word.findall(text)) for text in (paragraph[:speeches[0][0]], paragraph[speeches[-1][1]:]))
        return bool(before and after) and before + after > sum(len(Dialogue.word.findall(paragraph[a:b])) for a, b, _ in speeches)

    def _merge(self, names:list)->dict:
        self.on_step(0.9, legends['msg_story_merging'].format(count=len(names)))
        replaced = super()._merge(names)
        self.teller = replaced.get(self.teller, self.teller)
        return replaced

    def _teller(self, names:list)->Optional[str]:
        # E2A-SML gives the voice of the narrator to the speeches of the teller. The movie shows who speaks, Voices does the rest
        self.teller = super()._teller(names) or ''
        return None

    def _language(self, text:str)->str:
        # e2v knows it
        return ''

class Source:
    # The text of the ebook before e2v prepares it for the TTS engines, which leaves neither its quotation marks nor its dashes:
    # they tell where somebody speaks. One line per document, written while the ebook is extracted
    def __init__(self, path:str)->None:
        self.path = path

    def _lines(self)->list:
        try:
            with open(self.path, 'r', encoding='utf-8') as f:
                return f.readlines()
        except OSError:
            return []

    def keep(self, number:int, text:str)->None:
        # number: of the document. One that is not after the last one starts another extraction
        lines = self._lines()
        is_next = bool(lines) and number > int(lines[-1].split('\t', 1)[0])
        with open(self.path, 'a' if is_next else 'w', encoding='utf-8') as f:
            f.write(f'{number}\t{json.dumps(text, ensure_ascii=False)}\n')

    def texts(self)->list:
        try:
            return [json.loads(line.split('\t', 1)[1]) for line in self._lines()]
        except (ValueError, IndexError):
            # e2v was stopped while it wrote it
            return []

class Dialogue:
    # Who says each line of a Story, read before its characters and its scenes. A line is what somebody says in one paragraph, see
    # Story.line(): more than one span when the narrator interrupts it, no speaker when the narrator reads it (a letter, a word that is
    # quoted, a speech nobody was found for). The shots get their speaker from there, and give it back when the user corrects them
    word = re.compile(r'[\p{Han}\p{Hiragana}\p{Katakana}\p{Thai}\p{Lao}\p{Khmer}\p{Myanmar}]|[\p{L}\p{M}\p{N}]+')
    quotes = '"“”„‟«»「」『』｢｣〝〟＂'
    # what ends a speech or a part of a sentence, never the first character of a paragraph. The marks that also open one in some
    # languages are followed by a space there
    closing = re.compile(r'[,;:!?)\]}،؛؟、。，；：！？」』]|\.(?!\.)|["”“’\'»«](?=[\s,;:.!?…)]|$)')
    opening = re.compile(r'["“”„‟«»「『｢〝＂‘‚\']')
    dash = re.compile(r'[—–―‒─⸺-]+\s*')
    # the full stop e2v puts after each paragraph for the TTS engines, also where there is one: a small LLM gets lost in these
    second_stop = re.compile(r'(?<=(?:[!?…。！？]|[^.]\.|\.{3})\s?["”“»«’\'」』]?)\s?\.$')

    def __init__(self, story:Story)->None:
        self.story = story
        # the spans of each chapter in their order, and the lines they were made from
        self.spans, self.indexed = {}, None

    # ---------------------------------------------------------------------
    # text
    # ---------------------------------------------------------------------
    @staticmethod
    def pieces(text:str)->list:
        # what is between two [break] or [pause], without the other SML tags: [(text, is a [pause] after it)]
        clean = lambda text: Dialogue.second_stop.sub('', Story.plain(text))
        pieces, done = [], 0
        for match in SML_TAG_PATTERN.finditer(text):
            if match.group('tag') in ('break', 'pause'):
                pieces.append((clean(text[done:match.start()]), match.group('tag') == 'pause'))
                done = match.end()
        return [*pieces, (clean(text[done:]), True)]

    @staticmethod
    def join(before:str, after:str)->str:
        # no space where the book has none
        if not before or not after:
            return before or after
        is_open = bool(Dialogue.opening.match(before[-1])) and not re.search(r'[\p{L}\p{N}.!?…,]$', before[:-1])
        return before + ('' if is_open or Dialogue.closing.match(after) else ' ') + after

    @staticmethod
    def _is_open(text:str)->bool:
        # is there a speech nothing closes in text
        marks = Counter(text)
        if marks['„']:
            return marks['„'] > marks['“'] + marks['”']
        first = re.search(r'[«»]', text)
        if first and (marks['«'] > marks['»'] if first.group() == '«' else marks['»'] > marks['«']):
            return True
        return marks['“'] > marks['”'] or marks['"'] % 2 == 1 or marks['「'] > marks['」'] or marks['『'] > marks['』']

    @staticmethod
    def paragraphs(pieces:list)->list:
        # the number of the paragraph of each piece: e2v also puts a [break] after a word in italics, and it cuts the speeches
        numbers, before, number = [], '', 0
        starts = [bool(Dialogue.dash.match(text) or (Dialogue.opening.match(text) and not Dialogue.closing.match(text))) for text, _ in pieces]
        # after what the speeches start. Where it is a [pause] the paragraphs end with one: in a txt file a [break] is the end of a line
        ends = Counter(is_end for (_, is_end), is_start in zip(pieces, starts[1:]) if is_start)
        is_line = ends[True] >= 3 and ends[True] > 3 * ends[False]
        for text, is_end in pieces:
            starts_quote = bool(Dialogue.opening.match(text)) and not Dialogue.closing.match(text)
            goes_on = is_line or not before or not text or bool(re.match(r'(?:[—–―‒─⸺-]+\s*)?\p{Ll}', text)) or (not Dialogue.dash.match(text) and (
                bool(Dialogue.closing.match(text)) or (Dialogue._is_open(before) and not starts_quote) or bool(re.search(r',$' if starts_quote else r'[\p{L}\p{N},(]$', before))
            ))
            if not goes_on:
                number += 1
                before = ''
            numbers.append(number)
            before = Dialogue.join(before, text)
            if is_end and before:
                number += 1
                before = ''
        return numbers

    @staticmethod
    def _words(text:str)->list:
        return [Story.letters(word) for word in Dialogue.word.findall(text)]

    @staticmethod
    def pair(old:list, new:list)->list:
        # which texts of old each one of new comes from, [] for one the user wrote
        found = [[] for _ in new]
        keys = [[Story.letters(text) for text in texts] for texts in (old, new)]
        for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, *keys, autojunk=False).get_opcodes():
            if tag == 'equal':
                for k in range(i2 - i1):
                    found[j1 + k] = [i1 + k]
            elif tag == 'replace':
                # cut elsewhere, or corrected: by their words
                words = [[(k, word) for k in range(first, last) for word in Dialogue._words(texts[k])] for texts, first, last in ((old, i1, i2), (new, j1, j2))]
                sizes = [Counter(k for k, _ in part) for part in words]
                same = Counter()
                for a, b, count in difflib.SequenceMatcher(None, *([word for _, word in part] for part in words), autojunk=False).get_matching_blocks():
                    same.update((words[0][a + k][0], words[1][b + k][0]) for k in range(count))
                for (i, j), count in sorted(same.items()):
                    if count >= 0.4 * min(sizes[0][i], sizes[1][j]):
                        found[j].append(i)
        return found

    @staticmethod
    def moved(source:str, text:str, places:list)->list:
        # these places of source, in letters(), in text: the same words but the ones changed for the TTS engine (12, twelve) or by
        # the user. Always between two words of text
        if Story.letters(source) == Story.letters(text):
            return places
        words, others = Dialogue._words(source), Dialogue._words(text)
        starts, stops = ([0, *accumulate(len(word) for word in found)] for found in (words, others))
        same = {}
        for a, b, count in difflib.SequenceMatcher(None, words, others, autojunk=False).get_matching_blocks():
            same.update({a + k: b + k for k in range(count)})
        found = []
        for place in places:
            i = next((i for i, start in enumerate(starts) if start >= place), len(words))
            if i in same:
                found.append(stops[same[i]])
                continue
            before = next((k for k in range(i - 1, -1, -1) if k in same), -1)
            after = next((k for k in range(i, len(words)) if k in same), len(words))
            first, last = same[before] + 1 if before >= 0 else 0, same.get(after, len(others))
            found.append(stops[first + round((last - first) * (i - before - 1) / max(1, after - before - 1))])
        return found

    @staticmethod
    def marked(source:str, text:str)->str:
        # text, the translation of source, with the quotation marks and the dashes of source: at the same share of its letters, where a
        # punctuation is
        ends = [0, *(m.end() for m in re.finditer(r'[,;:.!?…،؛؟、，；：。！？]+\s*', text) if Story.letters(text[m.end():])), len(text)]
        total, count = len(Story.letters(source)) or 1, len(Story.letters(text))
        shares = {end: len(Story.letters(text[:end])) / (count or 1) for end in ends}
        marks, is_quoted = {}, False
        for match in re.finditer(rf'[{Dialogue.quotes}]|(?:(?<=\s)|^)[—–―‒─⸺-]+(?=\s?\p{{L}})|[—–―‒─⸺]+(?=\s|\p{{L}})', source):
            share = len(Story.letters(source[:match.start()])) / total
            place = min(ends, key=lambda end: abs(shares[end] - share))
            mark = match.group()
            if mark in Dialogue.quotes:
                # the same for every language: the reader knows them all
                is_quoted = not is_quoted
                mark = '“' if is_quoted else '”'
            marks.setdefault(place, []).append(mark)
        found, done = '', 0
        for place in sorted(marks):
            found += text[done:place]
            for mark in marks[place]:
                found = f'{found.rstrip()}{mark} ' if mark == '”' else f"{found.rstrip()} {mark}{'' if mark == '“' else ' '}"
            done = place
        return ' '.join((found + text[done:]).split())

    @staticmethod
    def quote(text:str, spans:list)->str:
        # the words of spans, " … " between two of them, with the punctuation that ends each one
        places = [i for i, char in enumerate(text) for _ in Story.letters(char)]
        parts = []
        for start, end in spans:
            if start < end <= len(places):
                last = places[end - 1] + 1
                parts.append(text[places[start]:last] + re.match(r'[!?.…。！？]*', text[last:]).group())
        return ' … '.join(parts)

    # ---------------------------------------------------------------------
    # reading
    # ---------------------------------------------------------------------
    @staticmethod
    def digest(text:str)->str:
        # of what matters in a chapter: its words and its marks
        return hashlib.sha256(re.sub(rf'[^\p{{L}}\p{{M}}\p{{N}}{Dialogue.quotes}—–―]', '', Story.plain(text)).encode('utf-8')).hexdigest()[:16]

    def todo(self, chapters:list)->bool:
        # is there a kept chapter whose dialogue was not read, or whose text changed since
        read = self.story.data['dialogue_texts']
        return any(chapter['keep'] and read.get(str(c + 1)) != Dialogue.digest(chapter['text']) for c, chapter in enumerate(chapters))

    def read(self, llm:LLMEngine, chapters:list, cache_path:str, on_step:Callable[[float, str], None], warn:Callable[[str], None])->None:
        # chapters: [{"keep", "text", "made", "source", "is_translated"}], all the ones of the ebook. source: its text before e2v prepared
        # it, None without, made: what e2v made of it, text: the same after the corrections of the user. The speakers the user
        # corrected stay
        pages = []
        for c, chapter in enumerate(chapters):
            base = 0
            for text, source in Dialogue._pages(chapter) if chapter['keep'] else []:
                if Story.letters(source):
                    pages.append({"chapter": c + 1, "base": base, "text": text, "source": source})
                base += len(Story.letters(text))
        reader = BookReader(llm, cache_path, on_step)
        reader.read('\n\n'.join(page['source'] for page in pages))
        lines = [line for p, page in enumerate(pages) for line in self._lines(reader, p, page)]
        if reader.failed:
            warn(legends['msg_dialogue_skipped'].format(count=reader.failed))
        if not lines:
            warn(legends['msg_dialogue_none'])
        self._cast(reader, lines)
        self.story.data.update({"dialogue": lines, "dialogue_texts": {str(c + 1): Dialogue.digest(chapter['text']) for c, chapter in enumerate(chapters) if chapter['keep']}, "model": llm.label})
        self.follow_shots([scene for scene in self.story.data['scenes'] if scene['locked']])
        self.to_shots()

    @staticmethod
    def _pages(chapter:dict)->list:
        # the paragraphs of a chapter: (as the audiobook has it, as the ebook prints it)
        texts = Dialogue.pieces(chapter['text'])
        made, sources = texts, texts
        if chapter['source'] is not None:
            made, sources = Dialogue.pieces(chapter['made']), Dialogue.pieces(chapter['source'])
            if len(made) != len(sources):
                # a pause was lost on the way
                pairs = [[]] * len(made) if chapter['is_translated'] else Dialogue.pair([text for text, _ in sources], [text for text, _ in made])
                sources = [(' '.join(sources[i][0] for i in found) or text, is_end) for (text, is_end), found in zip(made, pairs)]
        numbers = Dialogue.paragraphs(sources)
        printed = {}
        for i, number in enumerate(numbers):
            printed[number] = tuple(Dialogue.join(before, after) for before, after in zip(printed.get(number, ('', '')), (made[i][0], sources[i][0])))
        if chapter['source'] is not None and chapter['is_translated']:
            printed = {number: (text, Dialogue.marked(source, text)) for number, (text, source) in printed.items()}
        pages = []
        for (text, _), found in zip(texts, Dialogue.pair([text for text, _ in made], [text for text, _ in texts])):
            group = {numbers[i] for i in found}
            if not Story.letters(text):
                # what is left of a line of stars
                continue
            if pages and group & pages[-1][1]:
                pages[-1] = [Dialogue.join(pages[-1][0], text), pages[-1][1] | group]
            else:
                pages.append([text, group])
        marks = lambda text: sum(text.count(mark) for mark in Dialogue.quotes)
        found = []
        for text, group in pages:
            source = re.sub(r'(?<![^\s—–(])([“‘„])\s+(?=\w)', r'\1', ' '.join(printed[number][1] for number in sorted(group)))
            # as the LLM writes it, to find its words there
            source = re.sub(r'(?<=\p{L})’(?=\p{L})', '\'', source)
            # quotation marks the user wrote are the ones to read
            found.append((text, source if group and marks(source) >= marks(text) else text))
        return found

    @staticmethod
    def _lines(reader:BookReader, p:int, page:dict)->list:
        # the lines of one paragraph
        source, parts = reader.paragraphs[p], []
        for i, (a, b, is_mixed) in enumerate(reader.speeches[p]):
            speaker = reader.speakers.get((p, i), narrator_name)
            speaker = '' if speaker == narrator_name else speaker
            if not speaker and len(Dialogue.word.findall(source[a:b])) < story_line_words and Dialogue.word.search(source[:a] + source[b:]):
                # a title, a word the narrator quotes. Alone in its paragraph somebody says it
                continue
            position = len(Story.letters(source[:a]))
            spans = []
            for is_spoken, text in cut_told(source[a:b], reader.told.get((p, i), [])) if is_mixed and speaker else [(True, source[a:b])]:
                count = len(Story.letters(text))
                if is_spoken and count:
                    spans.append([position, position + count])
                position += count
            if parts and parts[-1][0] == speaker:
                parts[-1][1] += spans
            elif spans:
                parts.append([speaker, spans])
        places = iter(Dialogue.moved(source, page['text'], [place for _, spans in parts for span in spans for place in span]))
        lines = []
        for speaker, spans in parts:
            spans = Dialogue.tidy([[next(places), next(places)] for _ in spans])
            if spans:
                lines.append(Dialogue.line(page['chapter'], speaker, Dialogue.quote(page['text'], spans), [[page['base'] + a, page['base'] + b] for a, b in spans]))
        return lines

    @staticmethod
    def line(chapter:int, speaker:str, text:str, spans:list, locked:bool=False)->dict:
        return {"id": uuid.uuid4().hex[:8], "chapter": chapter, "speaker": speaker, "text": text, "spans": spans, "locked": locked}

    @staticmethod
    def tidy(spans:list)->list:
        # in their order, the ones that touch put together
        found = []
        for start, end in sorted(spans):
            if found and start <= found[-1][1]:
                found[-1][1] = max(end, found[-1][1])
            elif start < end:
                found.append([start, end])
        return found

    def _cast(self, reader:BookReader, lines:list)->None:
        # a character for each name the reader gave: the one of the story that has it, or that had the same lines in the reading before
        # (the user renamed it), else a new one. Then the speakers the user corrected
        story, old = self.story, self.story.data['dialogue']
        votes, corrected = {}, []
        keys = [[Story.letters(line['text']) for line in found] for found in (old, lines)]
        for a, b, count in difflib.SequenceMatcher(None, *keys, autojunk=False).get_matching_blocks():
            for before, line in zip(old[a:a + count], lines[b:b + count]):
                if before['locked']:
                    corrected.append((before, line))
                elif before['speaker'] not in ('', story_somebody) and line['speaker']:
                    votes.setdefault(line['speaker'], Counter())[before['speaker']] += 1
        names = {}
        for name, count in Counter(line['speaker'] for line in lines if line['speaker']).most_common():
            same, voices = votes[name].most_common(1)[0] if name in votes else ('', 0)
            character = Story._find(same if voices * 2 > sum(votes.get(name, Counter()).values()) else name, story.data['characters'])
            if character is None:
                person = reader.people.get(name) or {}
                character = Story.character({
                    "name": name, "gender": person.get('gender'), "age": story_reader_ages.get(person.get('age')), "mentions": count,
                    "narrator": name == reader.teller and not any(c['narrator'] for c in story.data['characters'])
                })
                story.data['characters'].append(character)
                # the characters are read again: they have no sheet of this one
                story.data['text_hash'] = ''
            names[name] = character['name']
        for line in lines:
            line['speaker'] = names.get(line['speaker'], '')
        for before, line in corrected:
            line.update({"speaker": before['speaker'], "locked": True})
        if not story.data['text_hash']:
            # only known from the reading before
            kept = {line['speaker'] for line in lines} | {c['id'] for c in story.fixed()}
            for character in [c for c in story.data['characters'] if c['name'] not in kept and c['id'] not in kept]:
                story.remove(character['id'])

    # ---------------------------------------------------------------------
    # the shots
    # ---------------------------------------------------------------------
    def _index(self, chapter:int)->tuple:
        # (first letter of each span of the chapter, [(first letter, last letter, line)]). A novel has thousands of them
        if self.indexed is not self.story.data['dialogue']:
            self.indexed, self.spans = self.story.data['dialogue'], {}
            for line in self.indexed:
                self.spans.setdefault(line['chapter'], []).extend((*span, line) for span in line['spans'])
            self.spans = {number: ([span[0] for span in spans], spans) for number, spans in ((number, sorted(spans, key=lambda span: span[:2])) for number, spans in self.spans.items())}
        return self.spans.get(chapter, ([], []))

    def said(self, chapter:int, start:int, end:int)->dict:
        # {speaker: its spans} between these letters of the chapter, counted from start. A character left out of the movie is somebody
        left_out = {c['name'] for c in self.story.data['characters'] if not c['keep']}
        found = {}
        starts, spans = self._index(chapter)
        for a, b, line in spans[max(0, bisect_right(starts, start) - 1):]:
            if a >= end:
                break
            if b > start and line['speaker']:
                found.setdefault(story_somebody if line['speaker'] in left_out else line['speaker'], []).append([max(a, start) - start, min(b, end) - start])
        return {speaker: Dialogue.tidy(spans) for speaker, spans in found.items()}

    @staticmethod
    def most(said:dict)->str:
        # who says most of it, '' the narrator
        return max(said, key=lambda name: sum(b - a for a, b in said[name])) if said else ''

    def turns(self, chapter:int)->list:
        # where somebody speaks after somebody else: [(last letter of the one, first letter of the other)]
        spans = [span for span in self._index(chapter)[1] if span[2]['speaker']]
        return [(before[1], after[0]) for before, after in zip(spans, spans[1:]) if before[2]['speaker'] != after[2]['speaker']]

    def cast(self, shot:dict, chapter:int, start:int)->list:
        # the shot with its speaker and the words said, start: its first letter in the chapter. One shot for each speaker
        parts, position = [], start
        for text in shot['sentences']:
            count = len(Story.letters(text))
            speaker = Dialogue.most(self.said(chapter, position, position + count))
            if not parts or (speaker and parts[-1]['speaker'] and speaker != parts[-1]['speaker']):
                parts.append({"speaker": speaker, "start": position, "sentences": []})
            parts[-1]['speaker'] = parts[-1]['speaker'] or speaker
            parts[-1]['sentences'].append(text)
            position += count
        shots = []
        for idx, part in enumerate(parts):
            text, speaker = ' '.join(part['sentences']), part['speaker']
            count = len(Story.letters(text))
            spans = self.said(chapter, part['start'], part['start'] + count).get(speaker, [])
            new = {**shot, "sentences": part['sentences'], "characters": list(shot['characters'])}
            if speaker != shot['speaker'] or idx or len(parts) > 1 or spans != Dialogue._spans(shot):
                # what nobody says anymore is told
                new.update({"kind": 'narration' if not speaker else shot['kind'] if shot['speaker'] else 'speech', "speaker": speaker})
                new['spoken'] = '' if spans in ([], [[0, count]]) else Story.find_spoken(Dialogue.quote(text, spans), part['sentences'], 0.0) or ''
            if speaker not in ('', story_somebody, shot['speaker']) and speaker not in new['characters']:
                new['characters'].append(speaker)
            if idx:
                # it is drawn on its own
                new = {**{field: value for field, value in new.items() if field not in ('picture', 'motion')}, "id": uuid.uuid4().hex[:8]}
            shots.append(new)
        return shots

    @staticmethod
    def _spans(shot:dict)->list:
        # what the speaker says, in letters of the shot
        text = ' '.join(shot['sentences'])
        return Dialogue.tidy([[len(Story.letters(text[:a])), len(Story.letters(text[:b]))] for a, b in Story.spoken_spans(shot['spoken'], text)]) if shot['speaker'] else []

    def _shots(self)->list:
        # [(scene, shot, its first letter in the chapter)]
        shots, positions = [], Counter()
        for scene in self.story.data['scenes']:
            for shot in scene['shots']:
                shots.append((scene, shot, positions[scene['chapter']]))
                positions[scene['chapter']] += len(Story.letters(' '.join(shot['sentences'])))
        return shots

    def to_shots(self, lines:Optional[list]=None)->None:
        # who speaks in the shots of these lines, else in all the ones of the scenes the user did not correct
        read = self.story.data['dialogue_texts']
        shots = {}
        for scene, shot, start in self._shots():
            end = start + len(Story.letters(' '.join(shot['sentences'])))
            if lines is None:
                is_wanted = not scene['locked'] and str(scene['chapter']) in read
            else:
                is_wanted = any(line['chapter'] == scene['chapter'] and any(a < end and b > start for a, b in line['spans']) for line in lines)
            shots.setdefault(scene['id'], []).extend(self.cast(shot, scene['chapter'], start) if is_wanted and shot['kind'] != 'prompt' else [shot])
        for scene in self.story.data['scenes']:
            scene['shots'] = shots[scene['id']]
            speakers = [shot['speaker'] for shot in scene['shots'] if shot['speaker'] not in ('', story_somebody)]
            if any(speaker not in scene['characters'] for speaker in speakers):
                scene['characters'] = list(dict.fromkeys([*scene['characters'], *speakers]))

    def follow_shots(self, scenes:list, shot_id:Optional[str]=None)->None:
        # the user corrected these scenes, or this shot of them: who speaks there is what the lines say from now on
        for scene, shot, start in self._shots():
            if not any(scene is s for s in scenes) or shot_id not in (None, shot['id']) or shot['kind'] == 'prompt':
                continue
            text = ' '.join(shot['sentences'])
            end, spans = start + len(Story.letters(text)), Dialogue._spans(shot)
            if self.said(scene['chapter'], start, end) == ({shot['speaker']: spans} if spans else {}):
                continue
            lines = []
            for line in self.story.data['dialogue']:
                inside = [[max(a, start), min(b, end)] for a, b in line['spans'] if a < end and b > start]
                if line['chapter'] != scene['chapter'] or not inside:
                    lines.append(line)
                    continue
                outside = Dialogue.tidy([part for a, b in line['spans'] for part in ([a, min(b, start)], [max(a, end), b]) if part[0] < part[1]])
                if outside:
                    lines.append({**line, "spans": outside, "text": Dialogue._part(line, outside)})
                if not spans:
                    # nobody says it: the narrator does
                    lines.append({**Dialogue.line(line['chapter'], '', Dialogue._part(line, inside), inside, True), **({} if outside else {"id": line['id']})})
            if spans:
                lines.append(Dialogue.line(scene['chapter'], shot['speaker'], Dialogue.quote(text, spans), [[start + a, start + b] for a, b in spans], True))
            self.story.data['dialogue'] = sorted(lines, key=lambda line: (line['chapter'], line['spans'][0][0]))

    def _hash(self)->str:
        # of what the shots take from the lines. A character left out of the movie is somebody there
        lines = [[line['chapter'], line['speaker'], line['spans']] for line in self.story.data['dialogue']]
        left_out = sorted(c['name'] for c in self.story.data['characters'] if not c['keep'])
        return hashlib.sha256(json.dumps([lines, left_out], ensure_ascii=False).encode('utf-8')).hexdigest()[:16]

    def agree(self)->None:
        # the lines and the shots of the project file say the same: the side the user corrected there since the last time gives it to the
        # other one, the lines when both were. The pages of the interface did it already
        if self.story.data['dialogue_hash'] == self._hash():
            for scene, shot, start in self._shots():
                if str(scene['chapter']) in self.story.data['dialogue_texts'] and shot['kind'] != 'prompt' and self.cast(shot, scene['chapter'], start) != [shot]:
                    self.follow_shots([scene], shot['id'])
        self.to_shots()
        self.story.data['dialogue_hash'] = self._hash()

    @staticmethod
    def _part(line:dict, spans:list)->str:
        # the words of line in these spans, which are parts of its own
        found, done = [], 0
        for a, b in line['spans']:
            found += [[done + max(a, c) - a, done + min(b, d) - a] for c, d in spans if c < b and d > a]
            done += b - a
        return Dialogue.quote(line['text'], found)

    # ---------------------------------------------------------------------
    # corrections of the user
    # ---------------------------------------------------------------------
    def set_speaker(self, line_id:str, name:str, is_all:bool=False)->None:
        # the speaker of a line: a character, story_somebody, '' the narrator, or the name of a new character. is_all: of all the lines
        # of its speaker, the same person found under two names
        data = self.story.data
        line = next((line for line in data['dialogue'] if line['id'] == line_id), None)
        name = ' '.join(str(name or '').split())
        if line is None or name == line['speaker']:
            return
        if name and name != story_somebody:
            character = Story._find(name, data['characters'])
            if character is None:
                character = Story.character({"name": name, "locked": True})
                data['characters'].append(character)
            name = character['name']
        old = line['speaker']
        before = next((c for c in data['characters'] if c['name'] == old), None)
        lines = [other for other in data['dialogue'] if other['speaker'] == old] if is_all and before is not None else [line]
        for other in lines:
            other['speaker'] = name
        # the next reading knows the other ones by this one, see _cast()
        line['locked'] = True
        if is_all and before is not None and name and name != story_somebody:
            character = next(c for c in data['characters'] if c['name'] == name)
            character['aliases'] = [alias for alias in dict.fromkeys([*character['aliases'], old, *before['aliases']]) if Story.key(alias) != Story.key(name)]
            character['mentions'] += before['mentions']
            character['narrator'] = character['narrator'] or before['narrator']
            self.story.rename({old: name})
            data['characters'] = [c for c in data['characters'] if c is not before]
        self.to_shots(lines)

    @staticmethod
    def forget(cache_path:str)->None:
        if os.path.isfile(cache_path):
            os.unlink(cache_path)
