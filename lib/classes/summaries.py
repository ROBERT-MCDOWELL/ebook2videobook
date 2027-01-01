import hashlib
import regex as re

from typing import Any, Callable, Optional
from lib.classes.llm_engine import LLMEngine, LLMTruncated
from lib.classes.story import Story, AnswerCache
from lib.conf_lang import language_mapping
from lib.conf_llm import (
    story_cast_max, story_summary_sentences, story_summary_notes, story_summary_book_sentences, story_summary_least, story_summary_temperatures,
    story_summary_system_prompt, story_summary_text, story_summary_notes_prompt, story_summary_prompt, story_summary_book_prompt, story_summary_schema
)
from lib.lang import legends, legends_langs, ui_language

# scripts of language_mapping that Unicode has under other names
unicode_scripts = {"chinese": ['Han'], "japanese": ['Han', 'Hiragana', 'Katakana']}

class Summaries:
    # What happens in each chapter of a Story, then in the whole ebook, told in the language of the listener: the one of the interface unless
    # another one is given. The ones of the chapters are always read in the text of the ebook itself, in its own language, never in a
    # translation of it, the one of the ebook in the ones of its chapters. They are in the project file, "summaries": [{"chapter" (0: the
    # whole ebook), "language" (ISO 639-3), "source" (the text it was made from, None in a file written by hand), "locked", "sentences"}],
    # one for each chapter and language. The user may correct them there: one is written again only when the ebook has another text, never
    # when it is locked
    def __init__(self, story:Story, chapters:list, ebook_language:str, cache_path:str='', language:str='', count:int=story_summary_sentences)->None:
        # chapters: [{"keep", "text", "source", "is_translated"}], all the ones of the ebook in order, as story_pages() gives them.
        # ebook_language: the one the ebook is written in, session['language'], never session['translate']. count: the sentences of a chapter at
        # most. Raises ValueError
        self.story = story
        self.cache_path = cache_path
        self.ebook_language = ebook_language
        self.language = language or ui_language.get()
        self.count = count
        for field, value in (('ebook_language', self.ebook_language), ('language', self.language)):
            if value not in language_mapping:
                error = legends['error_story_value'].format(field=field, value=value, values='eng, fra, zho...')
                raise ValueError(error)
        # lost: the chapters of a translated ebook whose own text was not kept, they have no summary rather than one of the translation
        self.texts, self.lost = {}, []
        for idx, chapter in enumerate(chapters):
            if not chapter['keep']:
                continue
            if chapter['source'] is None and chapter['is_translated']:
                self.lost.append(idx + 1)
                continue
            # as the ebook prints it, else as e2v prepared it for the TTS engine, in the same language
            self.texts[idx + 1] = ' '.join(Story.text([{"text": chapter['text'] if chapter['source'] is None else chapter['source']}]))
        # the characters are the ones of the translation then
        self.is_translated = any(chapter['is_translated'] for chapter in chapters)
        items = story.data.get('summaries') or []
        if not isinstance(items, list):
            error = legends['error_story_file'].format(file=story.path, error='{"summaries": [...]}')
            raise ValueError(error)
        summaries = []
        for idx, item in enumerate(items):
            try:
                summaries.append(Summaries.summary(item))
            except ValueError as e:
                error = legends['error_story_file'].format(file=story.path, error=f'summaries[{idx}]: {e}')
                raise ValueError(error) from e
        story.data['summaries'] = summaries

    @staticmethod
    def summary(item:Any)->dict:
        # a summary with every field: missing ones by default, a wrong one raises ValueError
        sentences = item.get('sentences') if isinstance(item, dict) else None
        sentences = [sentences] if isinstance(sentences, str) else sentences
        if not isinstance(sentences, list) or type(item.get('chapter')) is not int or item['chapter'] < 0 or item.get('language') not in language_mapping:
            error = legends['error_story_summary']
            raise ValueError(error)
        if not isinstance(item.get('locked', False), bool):
            error = legends['error_story_value'].format(field='locked', value=item['locked'], values='true, false')
            raise ValueError(error)
        source = item.get('source')
        return {
            "chapter": item['chapter'], "language": item['language'], "source": source if isinstance(source, str) else None, "locked": item.get('locked', False),
            "sentences": [text for text in (' '.join(str(sentence).split()) for sentence in sentences) if text]
        }

    def _entry(self, number:int)->Optional[dict]:
        return next((entry for entry in self.story.data['summaries'] if entry['chapter'] == number and entry['language'] == self.language), None)

    def get(self, number:int)->list:
        # the sentences of the summary of a chapter, none when it has no summary
        entry = self._entry(number)
        return list(entry['sentences']) if entry is not None else []

    @staticmethod
    def told(story:Story, number:int)->str:
        # the summary of a chapter, 0 the whole ebook, in the language of the interface, else in the one it has. Empty when it has none
        entries = [entry for entry in story.data.get('summaries') or [] if entry['chapter'] == number]
        return ' '.join(next((entry for entry in entries if entry['language'] == ui_language.get()), entries[0] if entries else {"sentences": []})['sentences'])

    def _is_done(self, number:int, text:str)->bool:
        entry = self._entry(number)
        return entry is not None and (entry['locked'] or (bool(entry['sentences']) and entry['source'] in (None, Story.text_hash([text]))))

    def todo(self)->list:
        # the numbers of the chapters to read
        return [number for number, text in self.texts.items() if not self._is_done(number, text) and len(text.encode('utf-8')) >= story_summary_least]

    def _book(self)->tuple:
        # (what the summary of the whole ebook is read in, its language, how the LLM is told what it is): the ones of its chapters, or its
        # text when all of them are too short to have one
        found = [' '.join(self.get(number)) for number in self.texts]
        if any(found):
            return '\n'.join(text for text in found if text), self.language, 'What happens in its chapters'
        return '\n'.join(self.texts.values()), self.ebook_language, 'The book'

    def todo_book(self)->bool:
        # once the ones of the chapters are written
        text, _, _ = self._book()
        return not self._is_done(0, text) and len(text.encode('utf-8')) >= (story_summary_least if not any(self.get(number) for number in self.texts) else 1)

    def again(self)->None:
        # the ones in this language are written again, not with the same answers. The locked ones stay
        self.story.data['summaries'] = [entry for entry in self.story.data['summaries'] if entry['locked'] or entry['language'] != self.language]
        AnswerCache(self.cache_path).forget()

    def read(self, llm:LLMEngine, title:str, language:str, on_step:Callable[[float, str], None], warn:Callable[[str], None])->None:
        # language: the one of the audiobook, that create_story() gives to every reader. Not used, it may be the one of a translation. A
        # chapter the LLM has no usable answer for has no summary: the movie does not need it
        cache = AnswerCache(self.cache_path)
        todo = self.todo()
        failed = []
        # a long chapter takes longer
        sizes = [len(self.texts[number].encode('utf-8')) for number in todo]
        for idx, number in enumerate(todo):
            desc = legends['msg_summaries_reading'].format(idx=idx + 1, total=len(todo))
            start, share = sum(sizes[:idx]) / sum(sizes), sizes[idx] / sum(sizes)
            on_step(start, desc)
            sentences = self._tell(llm, cache, title, self.texts[number], lambda fraction: on_step(start + share * fraction, desc))
            if sentences is None:
                failed.append(number)
                continue
            self._put(number, self.texts[number], sentences)
        if failed:
            warn(legends['msg_summaries_skipped'].format(count=len(failed), total=len(todo), chapters=', '.join(str(number) for number in failed)))

    def _put(self, number:int, text:str, sentences:list)->None:
        entry = {"chapter": number, "language": self.language, "source": Story.text_hash([text]), "locked": False, "sentences": sentences}
        others = [other for other in self.story.data['summaries'] if (other['chapter'], other['language']) != (number, self.language)]
        self.story.data['summaries'] = sorted([*others, entry], key=lambda item: (item['chapter'], item['language']))

    def read_book(self, llm:LLMEngine, title:str, language:str, on_step:Callable[[float, str], None], warn:Callable[[str], None])->None:
        # the whole ebook, after read(). Without a usable answer it has none, like a chapter
        text, written, what = self._book()
        told = [sentences for sentences in map(self.get, self.texts) if sentences]
        if len(told) == 1:
            # one chapter only: it is the ebook
            self._put(0, text, told[0])
            return
        desc = legends['msg_summaries_book']
        on_step(0.0, desc)
        sentences = self._tell(llm, AnswerCache(self.cache_path), title, text, lambda share: on_step(share, desc), written, what)
        if sentences is None:
            warn(legends['msg_summaries_book_skipped'])
        else:
            self._put(0, text, sentences)

    def _tell(self, llm:LLMEngine, cache:AnswerCache, title:str, text:str, on_progress:Callable[[float], None], language:str='', book:str='')->Optional[list]:
        # one chapter, or the whole ebook when book tells what text is of it. language: the one text is in, the one of the ebook by default.
        # Longer than one passage: notes on each of them in this language, then on these notes when there are still too many, and its summary
        # from the last ones: only this one is in another language. None when a part of it has no usable answer: a summary with a hole tells
        # another story
        written = Summaries.name(language or self.ebook_language)
        cast = self._cast(text)
        passages = Story.passages([text])
        requests, done = len(passages) + (len(passages) > 1), 0
        what = book or 'The chapter'
        count, asked = (story_summary_book_sentences, story_summary_book_prompt) if book else (self.count, story_summary_prompt)

        def step(fraction:float)->None:
            on_progress(min(1.0, (done + 0.5 * fraction) / requests))

        while len(passages) > 1:
            notes = []
            # enough of them for a long summary
            kept = max(story_summary_notes, -(-count // len(passages)))
            for idx, passage in enumerate(passages):
                step(0)
                prompt = story_summary_text.format(title=title, cast=cast, what=f'{what}, part {idx + 1} of {len(passages)}', written=written, passage=passage)
                prompt += story_summary_notes_prompt.format(count=kept, language=written)
                # nobody sees them: a rare language the LLM writes badly is no reason to have no summary
                found = self._ask(llm, cache, prompt, kept, None, step)
                if found is None:
                    return None
                notes.append(' '.join(found))
                done += 1
            length = sum(len(passage.encode('utf-8')) for passage in passages)
            passages = Story.passages(['\n'.join(notes)])
            if sum(len(passage.encode('utf-8')) for passage in passages) > 0.8 * length:
                # an external server that keeps to no length: it would never end
                print('Summaries: notes as long as the text')
                return None
            what = 'Notes on the book' if book else 'Notes on the chapter'
        step(0)
        prompt = story_summary_text.format(title=title, cast=cast, what=what, written=written, passage=passages[0])
        prompt += asked.format(count=count, language=Summaries.name(self.language))
        return self._ask(llm, cache, prompt, count, self.language, step)

    def _ask(self, llm:LLMEngine, cache:AnswerCache, prompt:str, count:int, language:Optional[str], on_progress:Callable[[float], None])->Optional[list]:
        # the sentences of the answer, None when it is not usable. language: the one it must be in, None for any
        key = hashlib.md5(f'{llm.label}\n{prompt}'.encode('utf-8')).hexdigest()
        answer = cache.get(key)
        if answer is not None:
            return Summaries._sentences(answer, count)
        for temperature in story_summary_temperatures:
            try:
                answer = llm.ask(story_summary_system_prompt, prompt, story_summary_schema(count), on_progress, temperature=temperature)
            except (ValueError, LLMTruncated) as e:
                print(f'Summaries: {type(e).__name__} {e}')
                return None
            sentences = Summaries._sentences(answer, count)
            if sentences and (language is None or Summaries.is_written_in(language, ' '.join(sentences))):
                cache.put(key, answer)
                return sentences
            print(f"Summaries: no answer in {language_mapping[language or self.ebook_language]['name']}: {' '.join(sentences)[:200]!r}")
        return None

    @staticmethod
    def _sentences(answer:dict, count:int)->list:
        # each one once: a small model repeats itself until its list is full
        items = answer.get('sentences') if isinstance(answer.get('sentences'), list) else []
        return [text for text in dict.fromkeys(' '.join(str(item).split()) for item in items) if text][:count]

    def _cast(self, text:str)->str:
        # the characters this chapter names and who tells it, so nobody changes name nor gender on the way. In a translated ebook only the
        # ones its own text has under the same name
        lines = []
        for character in self.story.data['characters']:
            if not character['keep'] or not (Story.mentions(character, text) or (character['narrator'] and not self.is_translated)):
                continue
            about = [character['gender']] if character['gender'] != 'unknown' else []
            about += ['tells the story as "I"'] if character['narrator'] else []
            lines.append(f"- {character['name']}" + (f" (also: {', '.join(character['aliases'][:5])})" if character['aliases'] else '') + (f": {', '.join(about)}" if about else ''))
        return '\n'.join(lines[:story_cast_max]) or '- (none)'

    @staticmethod
    def name(language:str)->str:
        # a language as create_story() names it to the LLM
        return f"{language_mapping[language]['name']} ({language_mapping[language]['native_name']})"

    @staticmethod
    def is_written_in(language:str, text:str)->bool:
        # is most of the text in the script of this language: a small model may answer in English, or in the language of the ebook. Only
        # for the languages of the interface, others are written in two scripts (Serbian). The same script tells nothing
        if language not in legends_langs:
            return True
        script = language_mapping[language]['script']
        scripts = ''.join(rf'\p{{Script={name}}}' for name in unicode_scripts.get(script, [script]))
        return 2 * len(re.findall(rf'(?=\p{{L}})[{scripts}]', text)) >= len(re.findall(r'\p{L}', text))
