import contextlib, io, os, posixpath, re, shutil, subprocess, sys, tempfile, uuid
import argparse
from html import escape
from pathlib import Path
from typing import Any
root_dir = str(Path(__file__).resolve().parents[2])
python_env_dir = os.path.join(root_dir, 'python_env')
python_env_exec = os.path.join(python_env_dir, 'Scripts', 'python.exe') if sys.platform == 'win32' else os.path.join(python_env_dir, 'bin', 'python')
# runs on e2v's python_env (ebooklib, torch): started by another interpreter, it starts again with python_env's
if __name__ == '__main__' and os.path.isfile(python_env_exec) and os.path.normcase(os.path.realpath(sys.prefix)) != os.path.normcase(os.path.realpath(python_env_dir)) and not os.environ.get('E2V_SUMMARIZE_EBOOK'):
    try:
        sys.exit(subprocess.run([python_env_exec, os.path.abspath(__file__), *sys.argv[1:]], env={**os.environ, 'E2V_SUMMARIZE_EBOOK': '1'}).returncode)
    except KeyboardInterrupt:
        sys.exit(130)
examples = '''examples:
  summarize_ebook.py book.epub
  summarize_ebook.py book.epub --to fra --sentences 12
  summarize_ebook.py book.txt --language eng -o /path/to/short.txt
  summarize_ebook.py book.epub --list_chapters
  summarize_ebook.py book.epub --chapters 3-14,16 --llm_url http://localhost:11434/v1'''
description = '''Summarize an entire ebook, out of e2v, with the LLM of its storyboard, on this machine or on your own server.
It writes a short ebook: what happens in the whole book, then in each of its chapters. Give it to e2v to
hear it, or to make a short movie of it.
It reads every format e2v reads. Interrupted, the same command goes on where it stopped.'''
# the formats that say their language, calibre makes one up for the others
formats_with_language = ('.epub', '.azw3', '.azw', '.mobi', '.fb2')
output_formats = ('.epub', '.txt')
# an answer of the LLM has no room for more
sentences_max = 30
# what ends a line: the words of two of them are not one word
block_tags = ['p', 'div', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'tr', 'td', 'th', 'blockquote', 'section', 'pre', 'dt', 'dd', 'figure', 'figcaption']
# letters of the title of a chapter in a text file, at most
title_letters = 80
# Project Gutenberg puts its licence around its ebooks, between these two lines
gutenberg_re = re.compile(r'\*\*\*\s*(START|END) OF TH(?:E|IS) PROJECT GUTENBERG EBOOK.*?\*\*\*', re.IGNORECASE)

def get_args(argv:list[str])->argparse.Namespace:
    parser = argparse.ArgumentParser(prog='summarize_ebook.py', formatter_class=argparse.RawDescriptionHelpFormatter, epilog=examples, description=description, allow_abbrev=False)
    parser.add_argument('ebook', help='Ebook to summarize, in any format e2v reads')
    parser.add_argument('-o', '--output', default='', help='Summary to write, .epub or .txt (default: <ebook name>.summary.epub beside the ebook)')
    parser.add_argument('-l', '--language', default='', help='Language of the ebook, ISO-639-1 or ISO-639-3 code (default: the one the ebook says. PDF, TXT, DOCX... do not say it)')
    parser.add_argument('--to', default='', metavar='LANGUAGE', help='Language of the summary (default: the one of the ebook)')
    parser.add_argument('--sentences', type=int, default=6, help=f'Sentences for each chapter at most, 1 to {sentences_max} (default: 6)')
    parser.add_argument('--chapters', default='', help='Chapters to summarize, as numbered by --list_chapters, i.e. 3-14,16 (default: all of them)')
    parser.add_argument('--list_chapters', action='store_true', help='Print the chapters of the ebook and stop')
    parser.add_argument('--overwrite', action='store_true', help='Write the summary again even if it exists')
    parser.add_argument('--no_cache', action='store_true', help='Ask the LLM again: without it, what was already summarized the same way is taken as it is')
    parser.add_argument('--device', default='', help='Device of the LLM, named as in e2v (default: the one e2v was installed for)')
    parser.add_argument('--llm_model', default='', help="LLM, as e2v's --llm_model (default: e2v's own)")
    parser.add_argument('--llm_url', default='', help="OpenAI compatible server to use instead, as e2v's --llm_url, i.e. http://localhost:11434/v1 for Ollama. The text of the ebook is sent to it")
    args = parser.parse_args(argv)
    if not 1 <= args.sentences <= sentences_max:
        parser.error(f'--sentences is 1 to {sentences_max}')
    if args.chapters and not re.fullmatch(r'\d+(-\d+)?(,\d+(-\d+)?)*', args.chapters.replace(' ', '')):
        parser.error('--chapters is a list of numbers, i.e. 3-14,16')
    if args.output and os.path.splitext(args.output)[1].lower() not in output_formats:
        parser.error(f"--output is a file {' or '.join(output_formats)}")
    return args

def to_iso3(code:str)->str:
    # en, eng, en-US: as e2v names the languages. Empty when it does not have this one
    from iso639 import Lang
    from lib.conf_lang import language_mapping
    if code in language_mapping:
        return code
    try:
        found = Lang(re.split(r'[-_]', code.strip().lower())[0]).pt3
    except Exception:
        return ''
    return found if found in language_mapping else ''

def device_name(device:str)->str:
    import json
    if device:
        return device.lower()
    try:
        with open(os.path.join(root_dir, '.device_info.json'), encoding='utf-8') as f:
            return str(json.load(f).get('name') or 'cpu')
    except (OSError, ValueError):
        return 'cpu'

def text_to_html(path:str, language:str)->str:
    # a text file with its chapters: a short paragraph that starts with the label of one (Chapter 2, CHAPITRE II. Le départ) is its title.
    # e2v reads such a file as one chapter. Returns the .html written beside it
    from iso639 import Lang
    from lib import core
    try:
        iso1 = Lang(language).pt1
    except Exception:
        iso1 = ''
    iso1 = core.get_num2words_lang(language, iso1)
    labels = core.get_chapter_labels(language, iso1, core.get_num2words_compat(iso1), ())
    html = []
    for paragraph in re.split(r'\n\s*\n', core.read_text_file(path, language).replace('\r\n', '\n').replace('\r', '\n')):
        lines = [' '.join(line.split()) for line in paragraph.split('\n') if line.strip()]
        if not lines:
            continue
        # its label and its name, each on its line
        title = ' '.join([lines[0] if len(lines) == 1 or not lines[0][-1].isalnum() else f'{lines[0]}.', *lines[1:]])
        is_title = len(title) <= title_letters and core.get_chapter_number(core.roman2number(title, language), labels) is not None
        html.append(f'<h2>{escape(title, quote=False)}</h2>' if is_title else f"<p>{escape(' '.join(lines), quote=False)}</p>")
    found = f'{os.path.splitext(path)[0]}.html'
    with open(found, 'w', encoding='utf-8') as f:
        f.write(f"<html><head><meta charset=\"utf-8\"/><title>{escape(Path(path).stem)}</title></head><body>{''.join(html)}</body></html>")
    return found

def convert(path:str, language:str, work_dir:str)->str:
    # the ebook as an EPUB, as e2v makes it. path: a copy, e2v may write in it. Raises RuntimeError
    from lib import core
    if core.context is None:
        core.context = core.SessionContext()
    session_id = str(uuid.uuid4())
    session = core.context.set_session(session_id)
    session['ebook'] = path
    session['language'] = language
    session['process_dir'] = work_dir
    session['epub_path'] = os.path.join(work_dir, '__ebook.epub')
    # all that calibre tells
    log = io.StringIO()
    with contextlib.redirect_stdout(log):
        is_done = core.convert2epub(session_id)
    if not is_done:
        error = f'the ebook cannot be read:\n{log.getvalue().strip()[-2000:]}'
        raise RuntimeError(error)
    return session['epub_path']

def drop_licence(pages:list[dict])->list[dict]:
    # without what Project Gutenberg writes before and after the ebook
    found = []
    for page in pages:
        for mark in gutenberg_re.finditer(page['text']):
            if mark[1].upper() == 'START':
                found = []
                page = {**page, "text": page['text'][mark.end():].strip()}
            else:
                return [*found, {**page, "text": gutenberg_re.split(page['text'])[0].strip()}]
        found.append(page)
    return found

def read_chapters(book:Any)->list[dict]:
    # [{"title", "text"}] in the order of the book. A document without a title goes on with the chapter before it: calibre cuts one at each
    # of its subtitles. The titles are the ones of the table of contents, else the ones on top of the text
    import ebooklib
    from bs4 import BeautifulSoup
    from lib import core
    order = {item[0]: idx for idx, item in enumerate(book.spine)}
    docs = sorted((doc for doc in book.get_items_of_type(ebooklib.ITEM_DOCUMENT) if doc.id in order), key=lambda doc: order[doc.id])
    titles = core.get_toc_titles(book, {posixpath.normpath(doc.get_name()) for doc in docs})
    notes = core.get_note_targets(docs)
    pages = []
    for doc in docs:
        name = posixpath.normpath(doc.get_name())
        soup = BeautifulSoup(doc.get_body_content(), 'html.parser')
        for tag in soup(['script', 'style']):
            tag.decompose()
        core.remove_footnotes(soup, notes.get(name))
        core.remove_nav_lists(soup)
        for tag in soup.find_all('br'):
            tag.replace_with('\n')
        for tag in soup.find_all(block_tags):
            tag.append('\n')
        heading = soup.find(['h1', 'h2'])
        pages.append({"title": titles.get(name) or ' '.join(heading.get_text().split() if heading else []), "text": ' '.join(soup.get_text().split()), "is_listed": name in titles})
    chapters = []
    has_titles = any(page['title'] for page in pages)
    for page in drop_licence(pages):
        if not page['text']:
            continue
        previous = chapters[-1] if chapters else None
        # "Part one" or "Chapter 1" alone on its page
        is_title_page = previous is not None and bool(previous['title']) and len(previous['text']) <= len(previous['title']) + 2
        if previous is not None and has_titles and (not page['title'] or (is_title_page and not page['is_listed'])):
            previous['text'] += f" {page['text']}"
            if page['title'] and is_title_page:
                previous['title'] += f": {page['title']}"
            continue
        chapters.append({"title": page['title'], "text": page['text']})
    return chapters

def get_numbers(asked:str, count:int)->list[int]:
    # the chapters of 3-14,16. All of them when nothing is asked. Raises ValueError
    if not asked:
        return list(range(1, count + 1))
    numbers = set()
    for part in asked.replace(' ', '').split(','):
        first, _, last = part.partition('-')
        numbers |= set(range(int(first), int(last or first) + 1))
    wrong = sorted(number for number in numbers if not 1 <= number <= count)
    if wrong or not numbers:
        error = f'--chapters {asked}: the ebook has chapters 1 to {count}, see --list_chapters'
        raise ValueError(error)
    return sorted(numbers)

def on_step(share:float, desc:str)->None:
    # a line per step, and every 5 % of a long one
    step = desc, int(share * 20)
    if step != on_step.last:
        on_step.last = step
        print(f'  {share:4.0%}  {desc}')

on_step.last = ()

def summarize(title:str, chapters:list[dict], numbers:list[int], language:str, target:str, cache_path:str, args:argparse.Namespace)->tuple[str, dict[int, str]]:
    # (the summary of the whole ebook, {number of a chapter: its own}). Empty, or not there: the LLM gave no usable answer, which is told.
    # Raises RuntimeError, ValueError, OSError
    from lib.classes.llm_engine import LLMEngine
    from lib.classes.story import Story
    from lib.classes.summaries import Summaries
    from lib.conf import NATIVE
    from lib.conf_llm import story_summary_least
    story = Story('', '')
    pages = [{"keep": idx + 1 in numbers, "text": chapter['text'], "source": None, "is_translated": False} for idx, chapter in enumerate(chapters)]
    summaries = Summaries(story, pages, language, cache_path, target, args.sentences)
    if not summaries.todo() and not summaries.todo_book():
        error = f'nothing to summarize, the text has less than {story_summary_least} letters'
        raise ValueError(error)
    short = [str(number) for number in numbers if number not in summaries.todo()]
    if short and summaries.todo():
        print(f"Too short for a summary, left out: {', '.join(short)}")
    if args.no_cache:
        summaries.again()
    llm = LLMEngine(device_name(args.device), args.llm_model or 'auto', NATIVE)
    try:
        llm.start()
        summaries.read(llm, title, '', on_step, print)
        if summaries.todo_book():
            summaries.read_book(llm, title, '', on_step, print)
    finally:
        llm.unload()
    return ' '.join(summaries.get(0)), {number: ' '.join(summaries.get(number)) for number in numbers if summaries.get(number)}

def write_epub(path:str, pages:list[tuple[str, str]], title:str, creator:str, language:str)->None:
    from ebooklib import epub
    from iso639 import Lang
    try:
        code = Lang(language).pt1 or language
    except Exception:
        code = language
    book = epub.EpubBook()
    book.set_identifier(str(uuid.uuid5(uuid.NAMESPACE_URL, repr(pages))))
    book.set_title(f'{title} (summary)')
    book.set_language(code)
    if creator:
        book.add_author(creator)
    for idx, (name, text) in enumerate(pages):
        item = epub.EpubHtml(title=name, file_name=f'page_{idx:04d}.xhtml', lang=code)
        item.content = f'<html><body><h1 dir="auto">{escape(name, quote=False)}</h1><p dir="auto">{escape(text, quote=False)}</p></body></html>'
        book.add_item(item)
        book.spine.append(item)
        book.toc.append(item)
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    epub.write_epub(path, book)

def write(path:str, pages:list[tuple[str, str]], title:str, creator:str, language:str)->None:
    # written apart then renamed: half a file is never taken for a summary
    os.makedirs(os.path.dirname(path), exist_ok=True)
    part = f'{path}.tmp'
    if path.lower().endswith('.txt'):
        with open(part, 'w', encoding='utf-8') as f:
            f.write('\n\n'.join(f'{name}\n\n{text}' for name, text in pages) + '\n')
    else:
        write_epub(part, pages, title, creator, language)
    os.replace(part, path)

def run(args:argparse.Namespace, source:str, output:str, work_dir:str)->None:
    # Raises RuntimeError, ValueError, OSError
    from ebooklib import epub
    from lib.conf import ebook_formats, run_dir
    from lib.conf_lang import language_mapping
    extension = os.path.splitext(source)[1].lower()
    if extension not in ebook_formats:
        error = f"{extension or 'no extension'} is not an ebook e2v reads: {', '.join(ebook_formats)}"
        raise ValueError(error)
    for option, code in (('--language', args.language), ('--to', args.to)):
        if code and not to_iso3(code):
            error = f'{option} {code}: not a language of e2v, see SUPPORTED_LANGUAGES.md'
            raise ValueError(error)
    language = to_iso3(args.language) if args.language else ''
    if not language and extension not in formats_with_language:
        error = f'a {extension} file does not say its language, give it: --language eng'
        raise ValueError(error)
    print(f'[ebook] {source}')
    copy = os.path.join(work_dir, f'ebook{extension}')
    shutil.copyfile(source, copy)
    if extension == '.txt' and os.path.getsize(copy):
        copy = text_to_html(copy, language)
    book = epub.read_epub(convert(copy, language or 'eng', work_dir), {'ignore_ncx': True})
    about = {name: next((str(value).strip() for value, _ in book.get_metadata('DC', name) if value), '') for name in ('title', 'creator', 'language')}
    if not language:
        language = to_iso3(about['language'])
        if not language:
            error = f"the ebook does not say its language ({about['language'] or 'none'}), give it: --language eng"
            raise ValueError(error)
    target = to_iso3(args.to) if args.to else language
    # the name of the copy is no title
    title = about['title'] if extension in formats_with_language and about['title'] not in ('', 'Unknown') else Path(source).stem.replace('_', ' ')
    creator = '' if about['creator'] == 'Unknown' else about['creator']
    chapters = read_chapters(book)
    if not chapters:
        raise ValueError('no text in the ebook')
    print(f"  {title}, {language_mapping[language]['name']}, {len(chapters)} chapters")
    if args.list_chapters:
        for number, chapter in enumerate(chapters, 1):
            print(f"{number:4d}  {len(chapter['text']):8d} letters  {chapter['title'] or '(no title)'}")
        return
    numbers = get_numbers(args.chapters, len(chapters))
    print(f"[summary] in {language_mapping[target]['name']}")
    cache_dir = os.path.join(run_dir, 'summarize_ebook')
    os.makedirs(cache_dir, exist_ok=True)
    cache_name = re.sub(r'[^\w-]+', '_', Path(source).stem)
    told, by_chapter = summarize(title, chapters, numbers, language, target, os.path.join(cache_dir, f'{cache_name}.cache'), args)
    # one chapter only: it is the ebook, told once
    pages = [(title, told)] if told else []
    if len(by_chapter) > 1 or not told:
        pages += [(chapters[number - 1]['title'] or str(number), text) for number, text in by_chapter.items()]
    if not pages:
        raise RuntimeError('the LLM gave no usable answer, nothing is written')
    write(output, pages, title, creator, target)
    print(f'\n{told}\n' if told else '')
    print(f'Summary: {output}')

def main(argv:list[str])->int:
    args = get_args(argv)
    # from where the script was started: e2v works from its own folder
    start_dir = os.getcwd()
    source = os.path.abspath(os.path.join(start_dir, os.path.expanduser(args.ebook)))
    output = os.path.abspath(os.path.join(start_dir, os.path.expanduser(args.output))) if args.output else f'{os.path.splitext(source)[0]}.summary.epub'
    if not os.path.isfile(source):
        print(f'Error: {source} not found')
        return 1
    if os.path.exists(output) and not args.overwrite and not args.list_chapters:
        print(f'{output} exists already (--overwrite to write it again)')
        return 0
    if os.path.normcase(os.path.realpath(output)) == os.path.normcase(os.path.realpath(source)):
        print('Error: --output is the ebook itself')
        return 1
    os.chdir(root_dir)
    if root_dir not in sys.path:
        sys.path.insert(0, root_dir)
    # read there by LLMEngine
    if args.llm_url:
        os.environ['E2V_LLM_URL'] = args.llm_url
    if args.llm_model:
        os.environ['E2V_LLM_MODEL'] = args.llm_model
    from lib.conf import tmp_dir
    work_dir = tempfile.mkdtemp(prefix='summarize_', dir=tmp_dir)
    try:
        run(args, source, output, work_dir)
        return 0
    except KeyboardInterrupt:
        print('Stopped, the same command goes on from here')
        return 130
    except (RuntimeError, ValueError, OSError) as e:
        print(f'Error: {e}')
        return 1
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)

if __name__ == '__main__':
    # names of any language on any console, each line when it is printed
    sys.stdout.reconfigure(encoding='utf-8', errors='replace', line_buffering=True)
    sys.exit(main(sys.argv[1:]))
