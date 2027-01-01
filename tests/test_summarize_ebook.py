# tools/summarize_ebook/summarize_ebook.py: the chapters of an ebook, then the short one it writes. Without calibre, and with a server that
# answers like an LLM
import contextlib, http.server, importlib.util, io, json, os, re, shutil, threading

from typing import Any
from check import error_of, finish, needs, ok, root_dir, work_dir

needs('torch', 'gradio', 'stanza', 'trainer', 'ebooklib')

from ebooklib import epub
from lib import conf
from lib.conf_llm import story_summary_sentences

conf.run_dir, conf.tmp_dir = f'{work_dir}/run', work_dir
spec = importlib.util.spec_from_file_location('summarize_ebook', f'{root_dir}/tools/summarize_ebook/summarize_ebook.py')
tool = importlib.util.module_from_spec(spec)
spec.loader.exec_module(tool)

######## the chapters

def page(name:str, body:str, title:str='')->tuple:
    return name, body, title

def write_book(path:str, pages:list, order:list=None, language:str='en', title:str='The Red House')->str:
    # pages: page()s, the ones with a title are in the table of contents. order: how they are read, as they come by default
    book = epub.EpubBook()
    book.set_identifier('x')
    if title:
        book.set_title(title)
    if language:
        book.set_language(language)
    book.add_author('Ann Writer')
    items = []
    for name, body, label in pages:
        item = epub.EpubHtml(title=label or name, file_name=f'{name}.xhtml')
        item.content = f'<html><body>{body}</body></html>'
        book.add_item(item)
        items.append(item)
        if label:
            book.toc.append(epub.Link(f'{name}.xhtml', label, name))
    book.spine = [items[i] for i in order or range(len(items))]
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    epub.write_epub(path, book)
    return path

def chapters_of(pages:list, **k)->list:
    return tool.read_chapters(epub.read_epub(write_book(f'{work_dir}/chapters.epub', pages, **k), {'ignore_ncx': True}))

titles = lambda chapters: [chapter['title'] for chapter in chapters]
long = 'Ann opens the door of the red house and nobody is there. ' * 20
found = chapters_of([page('b', f'<h1>Two</h1><p>{long}</p>', 'Two'), page('a', f'<h1>One</h1><p>{long}</p>', 'One')], order=[1, 0])
ok('in the order they are read', titles(found) == ['One', 'Two'], titles(found))
found = chapters_of([page('a', '<h1>One</h1><p>It rains.</p>', 'One'), page('b', '<h4>Later</h4><p>It stops.</p>'), page('c', '<h1>Two</h1><p>Sun.</p>', 'Two')])
ok('a part without a title goes on with its chapter', titles(found) == ['One', 'Two'] and found[0]['text'] == 'One It rains. Later It stops.', found)
found = chapters_of([page('a', '<h1>Chapter 1</h1>', 'Chapter 1'), page('b', '<h2>The door</h2><p>It rains.</p>'), page('c', '<h2>The boat</h2><p>Sun.</p>')])
ok('a label alone on its page', titles(found) == ['Chapter 1: The door', 'The boat'], titles(found))
found = chapters_of([page('a', '<h1>Part one</h1>', 'Part one'), page('b', '<h2>The door</h2><p>It rains.</p>', 'The door')])
ok('not two entries of the table of contents', titles(found) == ['Part one', 'The door'], titles(found))
found = chapters_of([page('a', '<p>It rains.</p>'), page('b', '<p>Sun.</p>')])
ok('no title anywhere: one for each document', titles(found) == ['', ''], found)
found = chapters_of([page('a', '<p><span>O</span>nce upon<br/>a time<sup><a href="#n1">1</a></sup></p><p>It rains.</p><script>x</script><p id="n1">1. A note.</p>', 'One')])
ok('the words as they are printed, without the notes', found[0]['text'] == 'Once upon a time It rains.', found)
start, end = '*** START OF THE PROJECT GUTENBERG EBOOK X ***', '*** END OF THE PROJECT GUTENBERG EBOOK X ***'
found = chapters_of([page('a', f'<h1>The Project Gutenberg eBook</h1><p>Terms.</p><p>{start}</p>', 'PG'), page('b', '<p>It rains.</p>', 'One'), page('c', f'<p>Sun.</p><p>{end}</p>', 'Two'), page('d', '<p>Licence.</p>', 'Licence')])
ok('without the licence of Project Gutenberg', [(chapter['title'], chapter['text']) for chapter in found] == [('One', 'It rains.'), ('Two', 'Sun.')], found)
ok('all of it in one document', tool.drop_licence([{"title": '', "text": f'Terms. {start} It rains. {end} Licence.'}]) == [{"title": '', "text": 'It rains.'}])

def html_of(text:str, language:str)->str:
    with open(f'{work_dir}/book.txt', 'w', encoding='utf-8') as f:
        f.write(text)
    with open(tool.text_to_html(f'{work_dir}/book.txt', language), encoding='utf-8') as f:
        return f.read()

labels = lambda text, language: re.findall(r'<h2>(.*?)</h2>', html_of(text, language))
ok('a text file: its titles', labels('Ann & Bea\n\nCHAPTER I.\nThe door\n\nIt rains,\nand rains.\n\nChapter 2\n\nIn chapter 2 the sun is there.', 'eng') == ['CHAPTER I. The door', 'Chapter 2'], html_of('', 'eng'))
ok('on two lines without a dot, in French', labels('CHAPITRE II\nLe départ\n\nIl pleut.\n\nChapitre 3 : la fin\n\nFin.', 'fra') == ['CHAPITRE II. Le départ', 'Chapitre 3 : la fin'], labels('CHAPITRE II\nLe départ\n\nIl pleut.', 'fra'))
ok('in Chinese', labels('第1章\n\n下雨了。\n\n第2章 船\n\n天晴了。', 'zho') == ['第1章', '第2章 船'], labels('第1章\n\n下雨了。', 'zho'))
ok('its text', '<p>Ann &amp; Bea</p>' in html_of('Ann & Bea\n\nIt rains,\nand rains.', 'eng') and '<p>It rains, and rains.</p>' in html_of('It rains,\nand rains.', 'eng'))
ok('a long line is no title', labels('Chapter 1 of this book ' + 'is long ' * 20, 'eng') == [])

######## what is asked

ok('a part of the chapters', tool.get_numbers('3-5, 7,1', 9) == [1, 3, 4, 5, 7] and tool.get_numbers('', 3) == [1, 2, 3])
ok('one that is not there', 'chapters 1 to 3' in error_of(lambda: tool.get_numbers('2-4', 3)) and error_of(lambda: tool.get_numbers('3-2', 3)) != '')
ok('the names of a language', [tool.to_iso3(code) for code in ('en', 'eng', 'fr-FR', 'pt_BR', 'und', '', 'nothing')] == ['eng', 'eng', 'fra', 'por', '', '', ''], [tool.to_iso3(code) for code in ('en', 'eng', 'fr-FR', 'pt_BR', 'und', '', 'nothing')])

def refused(*argv)->bool:
    with contextlib.redirect_stderr(io.StringIO()):
        try:
            tool.get_args(list(argv))
            return False
        except SystemExit as e:
            return e.code == 2

ok('as long as in the storyboard by default', tool.get_args(['b.epub']).sentences == story_summary_sentences)
ok('options that make no sense', refused('b.epub', '--sentences', '0') and refused('b.epub', '--sentences', '31') and refused('b.epub', '--chapters', 'two') and refused('b.epub', '-o', 'b.pdf') and not refused('b.epub', '--chapters', '1-3, 5', '-o', 'b.TXT'))

######## the whole of it

prompts = []
broken = []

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
        prompt = json.loads(self.rfile.read(int(self.headers['Content-Length'])))['messages'][-1]['content']
        prompts.append(prompt)
        number = re.search(r'number (\d)', prompt)
        sentences = ['The whole book.', 'And its end.'] if 'this whole book' in prompt else [f'What happens in {number[1] if number else 0}.', 'A < B.']
        answer = 'nothing' if any(word in prompt for word in broken) else json.dumps({"sentences": sentences})
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.end_headers()
        for data in (json.dumps({"choices": [{"delta": {"content": answer}}]}), '[DONE]'):
            self.wfile.write(f'data: {data}\n\n'.encode())

server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H)
threading.Thread(target=server.serve_forever, daemon=True).start()
url = ['--llm_url', f'http://127.0.0.1:{server.server_address[1]}/v1']
# calibre is not there: the ebook as it is
tool.convert = lambda path, language, folder: shutil.copyfile(path, f'{folder}/__ebook.epub')

def run(*argv)->tuple:
    # (exit code, what it prints, the requests to the LLM)
    prompts.clear()
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        code = tool.main([*argv, *url])
    return code, log.getvalue(), len(prompts)

def read_book(path:str)->tuple:
    book = epub.read_epub(path)
    return book, [(re.search(r'<h1[^>]*>(.*?)</h1>', text)[1], re.search(r'<p[^>]*>(.*?)</p>', text)[1]) for text in (book.get_item_with_id(item[0]).get_content().decode() for item in book.spine)]

body = lambda number: f'<h1>Chapter {number}</h1><p>This is number {number}. {long}</p>'
source = write_book(f'{work_dir}/my_book.epub', [page('t', '<h1>The Red House</h1><p>by Ann Writer</p>', 'The Red House'), *(page(f'c{n}', body(n), f'Chapter {n}') for n in (1, 2, 3))])
code, log, count = run(source, '--list_chapters')
ok('the list of the chapters', code == 0 and count == 0 and '4 chapters' in log and re.search(r'^ +2 +\d+ letters  Chapter 1$', log, re.M) and not os.path.exists(f'{work_dir}/my_book.summary.epub'), log)
code, log, count = run(source)
short = f'{work_dir}/my_book.summary.epub'
ok('beside the ebook, a request for each chapter and for the whole of it', code == 0 and count == 4 and os.path.isfile(short), (code, count, log))
book, pages = read_book(short)
ok('the whole ebook, then its chapters', pages == [('The Red House', 'The whole book. And its end.'), *((f'Chapter {n}', f'What happens in {n}. A &lt; B.') for n in (1, 2, 3))], pages)
ok('about it', book.get_metadata('DC', 'title')[0][0] == 'The Red House (summary)' and book.get_metadata('DC', 'creator')[0][0] == 'Ann Writer' and book.get_metadata('DC', 'language')[0][0] == 'en', book.metadata)
ok('told', 'The whole book. And its end.' in log and short in log and 'left out: 1' in log, log)
ok('nothing is left in the folder of e2v', [name for name in os.listdir(work_dir) if name.startswith('summarize_')] == [] and os.path.isfile(source))
code, log, count = run(source)
ok('not twice', code == 0 and count == 0 and '--overwrite' in log, log)
code, log, count = run(source, '--overwrite')
ok('written again from the same answers', code == 0 and count == 0 and 'Summary:' in log, (count, log))
code, log, count = run(source, '--overwrite', '--no_cache')
ok('or from new ones', code == 0 and count == 4, (count, log))
code, log, count = run(source, '-o', f'{work_dir}/short/fr.txt', '--to', 'fr', '--sentences', '12', '--chapters', '2-3')
with open(f'{work_dir}/short/fr.txt', encoding='utf-8') as f:
    text = f.read()
ok('a part of it, longer, in French, as a text', code == 0 and count == 3 and 'At most 12 sentences' in prompts[0] and 'Write in French' in prompts[0] and 'written in English' in prompts[0], (code, count, log))
ok('the text', text == 'The Red House\n\nThe whole book. And its end.\n\nChapter 1\n\nWhat happens in 1. A < B.\n\nChapter 2\n\nWhat happens in 2. A < B.\n', text)
code, log, count = run(source, '-o', f'{work_dir}/one.epub', '--chapters', '3')
ok('one chapter: told once', code == 0 and count == 0 and [text for _, text in read_book(f'{work_dir}/one.epub')[1]] == ['What happens in 2. A &lt; B.'], (count, log))
broken.append('number 2')
code, log, count = run(source, '-o', f'{work_dir}/hole.epub', '--no_cache')
ok('a chapter without a usable answer: told, the others are there', code == 0 and [name for name, _ in read_book(f'{work_dir}/hole.epub')[1]] == ['The Red House', 'Chapter 1', 'Chapter 3'] and '1 of the 3 chapters' in log, log)
broken.append('Book: ')
code, log, count = run(source, '-o', f'{work_dir}/none.epub', '--no_cache')
ok('no usable answer at all: nothing is written', code == 1 and 'nothing is written' in log and not os.path.exists(f'{work_dir}/none.epub'), log)
broken.clear()

######## what cannot be done

with open(f'{work_dir}/notes.txt', 'w') as f:
    f.write(long)
shutil.copyfile(source, f'{work_dir}/book.xyz')
code, log, count = run(f'{work_dir}/notes.txt')
ok('a text does not say its language', code == 1 and '--language' in log, log)
code, log, count = run(f'{work_dir}/book.xyz')
ok('no ebook', code == 1 and '.xyz' in log, log)
code, log, count = run(f'{work_dir}/gone.epub')
ok('not there', code == 1 and 'not found' in log, log)
code, log, count = run(source, '--to', 'klingonese', '--overwrite')
ok('a language that does not exist', code == 1 and '--to klingonese' in log, log)
code, log, count = run(source, '-o', source, '--overwrite')
ok('never over the ebook', code == 1 and count == 0 and len(read_book(source)[0].spine) == 4, log)
code, log, count = run(write_book(f'{work_dir}/tiny.epub', [page('a', '<p>It rains.</p>', 'One')]))
ok('nothing to summarize', code == 1 and 'nothing to summarize' in log and count == 0, log)
code, log, count = run(write_book(f'{work_dir}/tales.epub', [page(f't{n}', f'<h1>Tale {n}</h1><p>{long[:500]}</p>', f'Tale {n}') for n in range(5)]))
ok('chapters all too short: the whole of it', code == 0 and count == 1 and read_book(f'{work_dir}/tales.summary.epub')[1] == [('The Red House', 'The whole book. And its end.')], (count, log))

finish()
