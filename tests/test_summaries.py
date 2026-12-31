# What happens in each chapter, in the language of the listener (lib/classes/summaries.py), without an LLM
import http.server, json, os, threading

from typing import Any
from check import error_of, finish, ok, work_dir, without_tts

without_tts()

from lib.classes.llm_engine import LLMEngine, LLMCancelled, LLMTruncated
from lib.classes.story import Story
from lib.classes.summaries import Summaries
from lib.conf_llm import story_passage_bytes, story_summary_book_sentences, story_summary_least, story_summary_letters, story_summary_notes, story_summary_sentences
from lib.lang import ui_language

french = ['Alice suit le lapin.', 'Elle tombe dans le terrier.']
english = 'English (English)'
short = 'Alice saw the Rabbit run. She followed him down the hole. ' * 12
long = 'Alice saw the Rabbit run. She followed him down the hole. ' * (story_passage_bytes // 58 * 5 // 2)

class Fake:
    label = 'fake'

    def __init__(self, answer:Any=None)->None:
        # answer(prompt, number of the call) -> the sentences, or what is raised
        self.answer, self.prompts, self.temperatures = answer or (lambda prompt, n: french), [], []

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None, image:Any=None, temperature:float=0.2)->dict:
        self.prompts.append(prompt)
        self.temperatures.append(temperature)
        on_progress(1.0)
        found = self.answer(prompt, len(self.prompts))
        if isinstance(found, Exception):
            raise found
        return {"sentences": found}

def story(name:str='s', characters:tuple|list=())->Story:
    st = Story(f'{work_dir}/{name}.json', '')
    st.data['characters'] = [Story.character(item) for item in characters]
    return st

def chapters(*texts, keep:bool=True, made:str='Made for the TTS engine.', is_translated:bool=False)->list:
    # texts: what the ebook prints
    return [{"keep": keep, "text": made, "made": made, "source": text, "is_translated": is_translated} for text in texts]

def read(summaries:Summaries, llm:Any)->tuple:
    # the language create_story() gives is the one of the audiobook
    steps, warnings = [], []
    summaries.read(llm, 'Alice', 'Language of the audiobook', lambda share, desc: steps.append(share), warnings.append)
    return steps, warnings

######## one chapter

st = story(characters=[{"name": 'Alice', "gender": 'female', "aliases": ['Miss Alice']}, {"name": 'Dinah'}, {"name": 'Lewis', "narrator": True}, {"name": 'Rabbit', "keep": False}])
s = Summaries(st, chapters('Chapter 1', short), 'eng', f'{work_dir}/a.cache', 'fra')
ok('a title has no summary', s.todo() == [2], s.todo())
llm = Fake()
steps, warnings = read(s, llm)
ok('its sentences', s.get(2) == french and s.get(1) == [] and not warnings and not s.todo(), st.data['summaries'])
ok('one request, in the language of the listener', len(llm.prompts) == 1 and 'Write in French (Français)' in llm.prompts[0] and f'written in {english}' in llm.prompts[0] and short.strip() in llm.prompts[0], llm.prompts)
ok('who is in it', '- Alice (also: Miss Alice): female' in llm.prompts[0] and '- Lewis: tells the story as "I"' in llm.prompts[0] and 'Dinah' not in llm.prompts[0] and '- Rabbit' not in llm.prompts[0], llm.prompts[0][:300])
ok('not asked twice', read(s, llm) == ([], []) and len(llm.prompts) == 1)

######## the project file

st.save()
again = Story(st.path, '')
again.load()
s = Summaries(again, chapters('Chapter 1', short), 'eng', f'{work_dir}/a.cache', 'fra')
ok('kept in the project file', s.get(2) == french and not s.todo())
ok('another text is read again', Summaries(again, chapters('Chapter 1', f'{short}The end.'), 'eng', '', 'fra').todo() == [2])
again.data['summaries'][0]['locked'] = True
s = Summaries(again, chapters('Chapter 1', f'{short}The end.'), 'eng', f'{work_dir}/a.cache', 'fra')
ok('not a locked one', not s.todo())
s.again()
ok('nor when all of them are', s.get(2) == french)
s = Summaries(again, chapters('Chapter 1', short), 'eng', f'{work_dir}/a.cache', 'zho')
ok('another listener', s.todo() == [2] and s.get(2) == [])
read(s, Fake(lambda prompt, n: ['爱丽丝跟着兔子 White Rabbit 跳进了洞里，然后不停地往下掉。']))
ok('both languages stay', [entry['language'] for entry in again.data['summaries']] == ['fra', 'zho'] and Summaries(again, chapters('', short), 'eng', '', 'fra').get(2) == french)
s.again()
ok('only this language is written again', [entry['language'] for entry in again.data['summaries']] == ['fra'])
again.data['summaries'] = [{"chapter": 1, "language": 'fra', "sentences": 'Un résumé.'}]
s = Summaries(again, chapters(short), 'eng', '', 'fra')
ok('one written by hand stays', s.get(1) == ['Un résumé.'] and not s.todo())
for name, item in (('no chapter', {"language": 'fra', "sentences": []}), ('no such language', {"chapter": 1, "language": 'xx', "sentences": []}), ('no sentences', {"chapter": 1, "language": 'fra'}), ('no summary', 3), ('locked', {"chapter": 1, "language": 'fra', "sentences": [], "locked": 'yes'})):
    again.data['summaries'] = [item]
    ok(f'told what to correct: {name}', 'summaries[0]' in error_of(lambda: Summaries(again, chapters(short), 'eng', '', 'fra')))
ok('a language that does not exist', 'xx' in error_of(lambda: Summaries(story(), chapters(short), 'eng', '', 'xx')))

######## which chapters, which language

token = ui_language.set('deu')
ok('the language of the interface by default', Summaries(story(), chapters(short), 'eng').language == 'deu')
ui_language.reset(token)
s = Summaries(story(), [*chapters(short), *chapters(short, keep=False), *chapters(short)], 'eng', '', 'fra')
ok('not a chapter left out, the numbers stay', s.todo() == [1, 3], s.todo())
ok('a short one has none', Summaries(story(), chapters('a' * (story_summary_least - 1), 'a' * story_summary_least), 'eng', '', 'fra').todo() == [2])
ok('no SML tag', '[pause' not in Summaries(story(), chapters(f'[pause:3] {short}'), 'eng', '', 'fra').texts[1])

######## always from the ebook itself

translated = 'Alice vit le lapin courir. Elle le suivit dans le terrier. ' * 12
people = [{"name": 'Alice'}, {"name": 'Lapin'}, {"name": 'Le conteur', "narrator": True}]
llm = Fake()
s = Summaries(story(characters=people), chapters(short, made=translated, is_translated=True), 'eng', f'{work_dir}/m.cache', 'fra')
read(s, llm)
ok('not from the translation', s.get(1) == french and short.strip() in llm.prompts[0] and 'terrier' not in llm.prompts[0] and f'written in {english}' in llm.prompts[0] and 'audiobook' not in llm.prompts[0], llm.prompts)
ok('only the names its own text has', '- Alice' in llm.prompts[0] and 'Lapin' not in llm.prompts[0] and 'conteur' not in llm.prompts[0])
ok('another translation is no other text', not Summaries(s.story, chapters(short, made='Otra.', is_translated=True), 'eng', '', 'fra').todo())
llm = Fake()
s = Summaries(story(), [*chapters(None, made=translated, is_translated=True), *chapters(short, made=translated, is_translated=True), *chapters(None, made=translated, keep=False, is_translated=True)], 'eng', f'{work_dir}/n.cache', 'fra')
read(s, llm)
ok('its own text was not kept: none, never from the translation', s.lost == [1] and s.get(1) == [] and s.get(2) == french and len(llm.prompts) == 1 and not s.todo(), (s.lost, len(llm.prompts)))
s = Summaries(story(), chapters(None, made=short), 'eng', '', 'fra')
ok('without a translation the text of the audiobook will do', s.todo() == [1] and not s.lost and s.texts[1] == short.strip())
ok('an ebook in no known language', 'ebook_language' in error_of(lambda: Summaries(story(), chapters(short), 'xx', '', 'fra')))

######## a long chapter

def by_part(prompt:str, n:int)->list:
    return [f'Note {n}.'] if 'Write notes' in prompt else french

llm = Fake(by_part)
s = Summaries(story(), chapters(long), 'eng', f'{work_dir}/b.cache', 'fra')
steps, warnings = read(s, llm)
parts = len(Story.passages([s.texts[1]]))
ok('notes on each part, then the summary', parts == 3 and len(llm.prompts) == parts + 1 and s.get(1) == french, (parts, len(llm.prompts)))
ok('the notes in the language of the ebook', all(f'Write in {english}' in prompt and 'French' not in prompt for prompt in llm.prompts[:-1]) and 'Write in French' in llm.prompts[-1])
ok('the summary from the notes alone, in order', 'Notes on the chapter, written in English' in llm.prompts[-1] and 'Note 1. Note 2. Note 3.' in ' '.join(llm.prompts[-1].split()) and 'followed him' not in llm.prompts[-1])
ok('its progress', steps == sorted(steps) and steps[0] == 0 and steps[-1] <= 1, steps)
llm = Fake(by_part)
read(Summaries(story(), chapters(long), 'tha', f'{work_dir}/c.cache', 'fra'), llm)
ok('no English on the way', all('English' not in prompt and 'written in Thai' in prompt for prompt in llm.prompts) and all('Write in Thai' in prompt for prompt in llm.prompts[:-1]))
s = Summaries(story(), chapters(long), 'tha', f'{work_dir}/c2.cache', 'zho')
steps, warnings = read(s, Fake(lambda prompt, n: ['Notes in another language.'] if 'Write notes' in prompt else ['爱丽丝跟着兔子跳进了洞里。']))
ok('notes the LLM wrote in another language are used', s.get(1) == ['爱丽丝跟着兔子跳进了洞里。'] and not warnings)
llm = Fake(lambda prompt, n: [f'{n} {i} ' + 'x' * (story_summary_letters - 10) for i in range(story_summary_notes)] if 'Write notes' in prompt else french)
s = Summaries(story(), chapters(long * 5), 'eng', f'{work_dir}/d.cache', 'fra')
read(s, llm)
ok('too many notes: notes on them', s.get(1) == french and any('Notes on the chapter, part 1' in prompt for prompt in llm.prompts), len(llm.prompts))
llm = Fake(lambda prompt, n: ['x. ' * story_passage_bytes])
s = Summaries(story(), chapters(long), 'eng', f'{work_dir}/e.cache', 'fra')
steps, warnings = read(s, llm)
ok('notes that get no shorter do not go on forever', s.get(1) == [] and len(llm.prompts) == 3 and len(warnings) == 1, len(llm.prompts))

######## an LLM that does not answer well

def wrong(prompt:str, n:int)->list:
    return french if n == 1 else ['爱丽丝跟着兔子跳进了洞里。']

llm = Fake(wrong)
s = Summaries(story(), chapters(short), 'eng', f'{work_dir}/f.cache', 'zho')
steps, warnings = read(s, llm)
ok('another script: asked once more', s.get(1) == ['爱丽丝跟着兔子跳进了洞里。'] and llm.temperatures[1] > llm.temperatures[0] and not warnings, llm.temperatures)
s = Summaries(story(), chapters(short, f'{short}Two.'), 'eng', f'{work_dir}/g.cache', 'zho')
steps, warnings = read(s, Fake(lambda prompt, n: ['爱丽丝跟着兔子跳进了洞里。'] if 'Two.' in prompt else french))
ok('always another script: none, the others stay', s.get(1) == [] and s.get(2) and s.todo() == [1] and len(warnings) == 1 and warnings[0].endswith('1'), warnings)
for error in (ValueError('no JSON'), LLMTruncated()):
    s = Summaries(story(), chapters(short), 'eng', f'{work_dir}/h.cache', 'fra')
    steps, warnings = read(s, Fake(lambda prompt, n: error))
    ok(f'{type(error).__name__}: told, it goes on', s.get(1) == [] and len(warnings) == 1, warnings)
s = Summaries(story(), chapters(long), 'eng', f'{work_dir}/i.cache', 'fra')
steps, warnings = read(s, Fake(lambda prompt, n: ValueError('no JSON') if n == 2 else ['Note.']))
ok('no summary with a hole', s.get(1) == [] and len(warnings) == 1)
llm = Fake(by_part)
read(s, llm)
ok('the parts already read are not read again', s.get(1) == french and len(llm.prompts) == 3, len(llm.prompts))
try:
    read(Summaries(story(), chapters(short), 'eng', f'{work_dir}/j.cache', 'fra'), Fake(lambda prompt, n: LLMCancelled()))
    ok('cancelled', False)
except LLMCancelled:
    ok('cancelled', True)
s = Summaries(story(), chapters(short), 'eng', f'{work_dir}/k.cache', 'fra')
read(s, Fake(lambda prompt, n: ['Encore.', ' Encore. ', '', *(f'Phrase {i}.' for i in range(20))]))
ok('each sentence once, not too many', len(s.get(1)) == story_summary_sentences and s.get(1)[:2] == ['Encore.', 'Phrase 0.'], s.get(1))
ok('the script of each one', all(Summaries.is_written_in(language, text) for language, text in (('jpn', 'アリスは兎を追う。'), ('kor', '앨리스는 토끼를 따라간다.'), ('rus', 'Алиса бежит.'), ('ara', 'تتبع أليس الأرنب.'), ('hin', 'ऐलिस खरगोश का पीछा करती है।'), ('srp', 'Alisa trči.'), ('fra', 'Élise.'))))
ok('and not of another', not any(Summaries.is_written_in(language, 'Alice runs.') for language in ('jpn', 'kor', 'rus', 'ara', 'fas', 'hin', 'ben', 'tam', 'tel', 'zho')) and not Summaries.is_written_in('fra', 'アリスは兎を追う。'))

######## the whole ebook

def read_book(summaries:Summaries, llm:Any)->tuple:
    steps, warnings = [], []
    summaries.read_book(llm, 'Alice', 'Language of the audiobook', lambda share, desc: steps.append(share), warnings.append)
    return steps, warnings

by_chapter = lambda prompt, n: ['Tout le livre.'] if 'this whole book' in prompt else ['Le terrier.'] if 'Two.' in prompt else french
st = story()
s = Summaries(st, chapters('Title', short, f'{short}Two.'), 'eng', f'{work_dir}/book_m.cache', 'fra')
llm = Fake(by_chapter)
read(s, llm)
ok('not before the ones of its chapters are written', s.todo_book() and Summaries.told(st, 0) == '')
steps, warnings = read_book(s, llm)
ok('read in the ones of its chapters', s.get(0) == ['Tout le livre.'] and not s.todo_book() and not warnings and len(llm.prompts) == 3 and 'What happens in its chapters, in French (Français)' in llm.prompts[2].replace(', written in', ', in') and '\n'.join([' '.join(french), 'Le terrier.']) in llm.prompts[2] and short.strip() not in llm.prompts[2], llm.prompts[2])
ok('how far it is', steps[0] == 0.0 and steps == sorted(steps), steps)
ok('the chapters keep theirs', [entry['chapter'] for entry in st.data['summaries']] == [0, 2, 3] and s.get(2) == french, st.data['summaries'])
again = Summaries(st, chapters('Title', short, f'{short}Two.'), 'eng', f'{work_dir}/book_m.cache', 'fra')
ok('not read again', not again.todo() and not again.todo_book())
changed = Summaries(st, chapters('Title', f'{short}Three.', f'{short}Two.'), 'eng', f'{work_dir}/book_m.cache', 'fra')
read(changed, Fake(lambda prompt, n: ['Autre chose.']))
ok('a chapter tells something else: it does too', changed.todo_book())
next(entry for entry in st.data['summaries'] if entry['chapter'] == 0)['locked'] = True
ok('not when it is locked', not changed.todo_book())
ok('told in the language of the interface, else in the one there is', Summaries.told(st, 0) == 'Tout le livre.' and Summaries.told(st, 1) == '' and Summaries.told(st, 9) == '')
st.data['summaries'].append({"chapter": 0, "language": ui_language.get(), "source": None, "locked": False, "sentences": ['The whole', 'book.']})
ok('its sentences as one text', Summaries.told(st, 0) == 'The whole book.')

st = story()
s = Summaries(st, chapters('Title', short), 'eng', f'{work_dir}/book_n.cache', 'fra')
llm = Fake()
read(s, llm)
read_book(s, llm)
ok('one chapter: the same, nothing is asked', s.get(0) == french and len(llm.prompts) == 1 and not s.todo_book(), len(llm.prompts))
st = story()
tales = chapters(*(f'Tale {i}. Alice saw the Rabbit run.' for i in range(40)))
s = Summaries(st, tales, 'eng', f'{work_dir}/book_o.cache', 'fra')
llm = Fake(by_chapter)
ok('chapters too short for one of their own: the ebook has one', not s.todo() and s.todo_book())
read_book(s, llm)
ok('read in its text', s.get(0) == ['Tout le livre.'] and 'Tale 0.' in llm.prompts[0] and 'Tale 39.' in llm.prompts[0] and f'written in {english}' in llm.prompts[0], llm.prompts[0][:300])
ok('an ebook with nothing to tell', not Summaries(story(), chapters('Title', 'The end.'), 'eng', '', 'fra').todo_book() and not Summaries(story(), [], 'eng', '', 'fra').todo_book())
s = Summaries(story(), tales, 'eng', f'{work_dir}/book_p.cache', 'fra')
steps, warnings = read_book(s, Fake(lambda prompt, n: ValueError('no JSON')))
ok('no usable answer: told, it has none', s.get(0) == [] and len(warnings) == 1 and s.todo_book(), warnings)
s = Summaries(story(), chapters(*[f'{short}Two.'] * 2), 'eng', f'{work_dir}/book_q.cache', 'fra')
read(s, Fake(lambda prompt, n: ['Une phrase. ' * 5]))
read_book(s, Fake(lambda prompt, n: [f'Phrase {i}.' for i in range(30)]))
ok('longer than the one of a chapter, not too long', len(s.get(0)) == story_summary_book_sentences > story_summary_sentences, len(s.get(0)))

######## with the requests of LLMEngine

bodies = []

class H(http.server.BaseHTTPRequestHandler):
    def log_message(self, *args)->None:
        pass

    def do_GET(self)->None:
        data = json.dumps({"data": [{"id": 'm'}]}).encode()
        self.send_response(200 if self.path.endswith('/models') else 404)
        self.send_header('Content-Length', str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self)->None:
        bodies.append(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.end_headers()
        for data in (json.dumps({"choices": [{"delta": {"content": json.dumps({"sentences": french})}}]}), '[DONE]'):
            self.wfile.write(f'data: {data}\n\n'.encode())

server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
threading.Thread(target=server.serve_forever, daemon=True).start()
os.environ['E2V_LLM_URL'] = f'http://127.0.0.1:{server.server_address[1]}/v1'
llm = LLMEngine('cpu', 'auto', 'native')
llm.start()
s = Summaries(story(), chapters(short), 'eng', f'{work_dir}/l.cache', 'fra')
steps, warnings = read(s, llm)
llm.unload()
ok('through LLMEngine', s.get(1) == french and len(bodies) == 1 and bodies[0]['response_format']['json_schema']['schema']['required'] == ['sentences'], (warnings, len(bodies)))

finish()
