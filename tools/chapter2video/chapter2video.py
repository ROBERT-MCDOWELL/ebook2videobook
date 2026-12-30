import os, re, sys, glob, json, uuid, hashlib, argparse, subprocess
from difflib import SequenceMatcher
from html import escape
from pathlib import Path
from typing import Any
root_dir = str(Path(__file__).resolve().parents[2])
python_env_dir = os.path.join(root_dir, 'python_env')
python_env_exec = os.path.join(python_env_dir, 'Scripts', 'python.exe') if sys.platform == 'win32' else os.path.join(python_env_dir, 'bin', 'python')
# runs on e2v's python_env (torch, transformers, ebooklib): started by another interpreter, it starts again with python_env's
if os.path.isfile(python_env_exec) and os.path.normcase(os.path.realpath(sys.prefix)) != os.path.normcase(os.path.realpath(python_env_dir)) and not os.environ.get('E2V_CHAPTER2VIDEO'):
    try:
        sys.exit(subprocess.run([python_env_exec, os.path.abspath(__file__), *sys.argv[1:]], env={**os.environ, 'E2V_CHAPTER2VIDEO': '1'}).returncode)
    except KeyboardInterrupt:
        sys.exit(130)
examples = '''examples:
  chapter2video.py book.story.json --list_chapters
  chapter2video.py book.story.json --chapter 3
  chapter2video.py book.story.json --chapter 3 --prepare
  chapter2video.py ebooks/livre.epub --language fra --chapter 2 --llm_url http://localhost:11434/v1'''
description = '''Prototype: turn one chapter of a storyboard (<ebook name>.story.json, written by e2v with --story) into a video
(mp4, soft subtitles). Each character gets a voice of its age and gender for the words it says, e2v speaks the chapter and
draws the pictures of its shots, those of the storyboard are taken as they are, and ffmpeg puts them together with a slow
zoom or pan.
With an ebook in place of the storyboard, e2v writes the storyboard first: it reads the whole ebook.
Correct the storyboard ("picture": what the image model reads of a character, a place or a shot), or voices.json in the work
folder, start the same command again and only what follows is redone.
Options this tool does not know (--speed, --temperature...) are given to e2v for the audio.'''
# the off voice in voices.json, no name of a character
narrator = '(narrator)'
# ages of the storyboard -> folders of voices/, the closest first
voice_ages = {"child": ['child', 'teen'], "teenager": ['teen', 'adult'], "young adult": ['adult', 'teen'], "adult": ['adult', 'elder'], "elderly": ['elder', 'adult'], "unknown": ['adult', 'elder']}
parser = argparse.ArgumentParser(prog='chapter2video.py', formatter_class=argparse.RawDescriptionHelpFormatter, epilog=examples, description=description, allow_abbrev=False)
parser.add_argument('story', help='Storyboard (<ebook name>.story.json), or an ebook to make it from')
parser.add_argument('-c', '--chapter', type=int, default=0, help='Chapter number, as numbered by --list_chapters (default: the first one with shots)')
parser.add_argument('--list_chapters', action='store_true', help='Print the chapters of the storyboard and stop')
parser.add_argument('--prepare', action='store_true', help='Write voices.json, and in the storyboard what the image model reads of each picture, in English, and stop, to correct them')
parser.add_argument('-l', '--language', default='', help="Language of the ebook, e2v ISO-639-3 code (default: the storyboard's, eng for an ebook)")
parser.add_argument('--voice', default='', help="Voice file of the narrator (default: the TTS engine's own, or one for the character telling the story)")
parser.add_argument('--tts_engine', default='', help="e2v TTS engine (default: e2v's own)")
parser.add_argument('--device', default='', help='Device of the models, named as in e2v (default: the one e2v was installed for)')
parser.add_argument('--llm_model', default='', help="LLM writing the pictures in English, as e2v's --llm_model (default: e2v's own)")
parser.add_argument('--llm_url', default='', help="OpenAI compatible server to use instead, as e2v's --llm_url, i.e. http://localhost:11434/v1 for Ollama")
parser.add_argument('--image_model', default='auto', help="Image model, as e2v's --image_model (default: auto)")
parser.add_argument('--style', default='', help="Style of every picture, as e2v's --image_style: one of its names or your own words in English (default: the storyboard's, else the LLM picks one)")
parser.add_argument('--min_shot', type=float, default=3.0, help='Shortest time a picture stays, in seconds: shorter shots of a scene share one, 0 draws them all (default: 3)')
parser.add_argument('--movie_size', default='720p', help="Size of the video, as e2v's --movie_size: 480p, 720p or 1080p (default: 720p)")
parser.add_argument('-o', '--output_dir', default='', help='Work folder, the video is written in it (default: audiobooks/videobooks/<ebook>_chapter<number>)')
args, e2v_args = parser.parse_known_args()
start_dir = os.getcwd()
# for the programs started from here: importing lib sets variables made for e2v's own process (one CPU thread for torch...)
start_env = {name: value for name, value in os.environ.items() if name not in ('VIRTUAL_ENV', 'E2V_CHAPTER2VIDEO')}
fallbacks:list[str] = []
# names of any language on any console, and in order with what e2v and the image model print
sys.stdout.reconfigure(encoding='utf-8', errors='replace', line_buffering=True)

def to_abs(path:str)->str:
    # from where the script was started, also once it runs from e2v's root
    return os.path.abspath(os.path.join(start_dir, os.path.expanduser(path)))

def stop(message:str)->None:
    print(f'Error: {message}')
    sys.exit(1)

def digest(data:Any)->str:
    return hashlib.sha256(json.dumps(data, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:16]

def read_json(path:str)->Any:
    try:
        with open(path, encoding='utf-8-sig') as f:
            return json.load(f)
    except ValueError as e:
        stop(f'{path} is not valid JSON ({e}): correct it, or delete it to have it made again')

def write_json(path:str, data:Any)->None:
    # written apart then renamed: a crash while writing never leaves half a file for the next start
    with open(f'{path}.tmp', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(f'{path}.tmp', path)

def run_e2v(key:Any, options:list[str])->int:
    # a session named after what is asked: interrupted, it goes on where it stopped, another text or voice starts its own.
    # e2v takes a --session only when its folder exists, and asks what to do with the audio found in it: resume
    session_id = str(uuid.uuid5(uuid.NAMESPACE_URL, digest(key)))
    os.makedirs(os.path.join(root_dir, 'tmp', f'proc-{session_id}'), exist_ok=True)
    launcher = os.path.join(root_dir, 'ebook2videobook.cmd' if sys.platform == 'win32' else 'ebook2videobook.command')
    command = [launcher, '--headless', '--session', session_id, '--language', language, *options]
    if args.device:
        command += ['--device', args.device]
    return subprocess.run(command, cwd=root_dir, env=start_env, input='r\n', text=True).returncode

def make_story(ebook:str)->str:
    # e2v's own storyboard step, also when the file is there: it goes on with one that was interrupted, reads again only a
    # text that changed and keeps the corrections
    path = os.path.join(videos_dir, f'{safe_name}.story.json')
    print('[storyboard] …')
    options = ['--ebook', ebook, '--story', path, '--story_step', 'scenes']
    for option, value in (('--llm_model', args.llm_model), ('--llm_url', args.llm_url)):
        if value:
            options += [option, value]
    if run_e2v(['story', ebook, language], options) != 0 or not os.path.isfile(path):
        stop(f'e2v made no storyboard of {ebook}')
    return path

def load_story(path:str)->Any:
    # through e2v's own reader: its checks, its messages, and every field there even in a file written by hand
    from lib.classes.story import Story
    story = Story(path, '')
    try:
        if not story.load():
            stop(f'{path} not found')
    except ValueError as e:
        stop(str(e))
    if not story.data['scenes']:
        stop(f'no scene in {path}: run e2v with --story --story_step scenes first')
    # the files of its voices as from voices/, whoever wrote them
    from lib.classes.voices import Voices
    Voices(story, args.language or story.data['language'] or 'eng')
    return story

def read_shots(scenes:list[dict], characters:list[dict])->list[dict]:
    # the shots of the chapter in order, item: as the storyboard has them. A character left out of the movie ("keep": false)
    # is not given a voice
    names = {character['name'] for character in characters}
    shots = []
    for number, scene in enumerate(scenes):
        for shot in scene['shots']:
            text = ' '.join(shot['sentences'])
            if not any(c.isalnum() for c in text):
                continue
            speaker = shot['speaker'] if shot['speaker'] in names else ''
            shots.append(dict(item=shot, scene=number, text=text, speaker=speaker, spoken=shot['spoken'], silence=story.silence(shot)))
    return shots

def pick_voices(characters:list[dict], shots:list[dict], cast:list[dict])->dict:
    # the off voice and one of e2v's voices per speaking character, those who speak most first, of their age and gender in the
    # ebook's language, then English (cloned in the ebook's language by the TTS engine). The ones the storyboard has already
    # (cast, its Voices step) are taken as they are. voices.json keeps each one beside the sheet it was picked for: only a new
    # character or another sheet gets another voice, corrections of "voice" stay
    def _sheet(character:dict)->str:
        return ', '.join((character['gender'], character['age'], language))

    path = os.path.join(work_dir, 'voices.json')
    saved = read_json(path) if os.path.isfile(path) else {}
    # the character telling the story as "I" and the off voice are one person: a single entry
    teller = next((character for character in characters if character['narrator']), None)
    lines = {character['name']: sum(len(shot['spoken'] or shot['text']) for shot in shots if shot['speaker'] == character['name']) for character in characters}
    speaking = sorted((character for character in characters if lines[character['name']] and character is not teller), key=lambda c: -lines[c['name']])
    sources = {narrator: to_abs(args.voice) if args.voice else _sheet(teller) if teller else 'default', **{character['name']: _sheet(character) for character in speaking}}
    # a character without a file there is read by the off voice, the off voice without one is picked here
    files = {entry['name'] or narrator: os.path.join('voices', entry['file']) if entry['file'] else '' for entry in cast if entry['name'] or (entry['file'] and not args.voice)}
    sources.update({name: f"storyboard: {files[name]}" for name in sources if name in files})
    voices = {name: saved[name] for name, source in sources.items() if saved.get(name, {}).get('source') == source}
    # not the engines' default voice either: without --voice the narrator speaks with it
    from lib.conf_models import default_speaker
    used = {os.path.realpath(default_speaker), *(os.path.realpath(os.path.join(root_dir, voice)) for voice in (*files.values(), *(item['voice'] for item in voices.values())) if voice)}
    for name, character in ((narrator, teller), *((character['name'], character) for character in speaking)):
        if name in voices:
            continue
        voice = to_abs(args.voice) if args.voice and name == narrator else files.get(name, '')
        if not voice and character and name not in files:
            ages = [*voice_ages[character['age']], *(age for age in ('adult', 'elder', 'teen', 'child') if age not in voice_ages[character['age']])]
            genders = [character['gender']] if character['gender'] in ('female', 'male') else ['female', 'male']
            found = [file for code in dict.fromkeys((language, 'eng')) for age in ages for gender in genders
                for file in sorted(glob.glob(os.path.join('voices', code, age, gender, '*.wav')))]
            voice = next((file for file in found if os.path.realpath(file) not in used), '')
            if not voice:
                print(f"  no voice left for {name}: the narrator's")
        if voice:
            used.add(os.path.realpath(os.path.join(root_dir, voice)))
        voices[name] = dict(source=sources[name], voice=voice)
    write_json(path, voices)
    return voices

def voice_path(voices:dict, name:str)->str:
    voice = voices[name]['voice'] if name in voices else ''
    path = os.path.join(root_dir, voice) if voice else ''
    if path and not os.path.isfile(path):
        stop(f'voice of {name} not found: {path}')
    return path

def tag_shot(shot:dict, voice:str)->str:
    # html of the shot, the words of the speaker in its voice, "said Anna" in the narrator's
    text = shot['text']
    if shot['silence'] is not None:
        # nobody reads it, its picture is shown
        return f"[prompt:{shot['silence']:g}]{escape(text, quote=False)}[/prompt]"
    if not voice:
        return escape(text, quote=False)
    spoken = shot['spoken'] or text
    # " … " between two parts the narrator interrupts (lib/classes/story.py find_spoken())
    parts = [spoken] if spoken in text else spoken.split(' … ')
    html = ''
    position = 0
    for part in parts:
        start = text.find(part, position)
        if start < 0:
            continue
        end = start + len(part)
        # the comma after it too, no part of the narrator starts with one
        end += len(re.match(r'[^\w\s]*', text[end:]).group())
        html += f"{escape(text[position:start], quote=False)}[voice:{escape(voice, quote=False)}]{escape(text[start:end], quote=False)}[/voice]"
        position = end
    return html + escape(text[position:], quote=False)

def write_epub(path:str, pages:list[str])->None:
    from ebooklib import epub
    book = epub.EpubBook()
    book.set_identifier(digest(pages))
    book.set_title(video_name)
    book.set_language(language)
    for number, page in enumerate(pages):
        item = epub.EpubHtml(title=f'{number + 1}', file_name=f'shot_{number:05d}.xhtml')
        item.content = f'<html><body><p>{page}</p></body></html>'
        book.add_item(item)
        book.spine.append(item)
    book.add_item(epub.EpubNcx())
    epub.write_epub(f'{path}.tmp', book)
    os.replace(f'{path}.tmp', path)

def make_audio(pages:list[str], voice:str)->dict:
    # one document per shot: e2v never puts two documents in one sentence, so each shot starts with a sentence of its own.
    # A folder per text and voice: nothing of another conversion in it, nothing to delete
    key = [pages, voice, args.tts_engine, e2v_args]
    audio_dir = os.path.join(work_dir, 'audio', digest(key)[:8])
    done_file = os.path.join(audio_dir, 'done.json')
    if os.path.isfile(done_file):
        done = {name: os.path.join(audio_dir, file) for name, file in read_json(done_file).items()}
        if all(map(os.path.isfile, done.values())):
            print(f'[audio] already done, read from {audio_dir}')
            return done
    print('[audio] …')
    os.makedirs(audio_dir, exist_ok=True)
    source = os.path.join(audio_dir, f'{video_name}.epub')
    if not os.path.isfile(source):
        # not written again: e2v starts over when the file changed, and an epub holds its date
        write_epub(source, pages)
    options = ['--ebook', source, '--output_format', 'm4b', '--output_dir', audio_dir]
    for option, value in (('--voice', voice), ('--tts_engine', args.tts_engine)):
        if value:
            options += [option, value]
    code = run_e2v([key, work_dir], [*options, *e2v_args])
    audio = sorted(glob.glob(os.path.join(glob.escape(audio_dir), '**', '*.m4b'), recursive=True))
    if code != 0 or not audio or not os.path.isfile(os.path.splitext(audio[0])[0] + '.vtt'):
        stop(f'e2v made no audiobook with its subtitles in {audio_dir}')
    done = dict(audio=audio[0], vtt=os.path.splitext(audio[0])[0] + '.vtt')
    write_json(done_file, {name: os.path.relpath(file, audio_dir) for name, file in done.items()})
    return done

def read_cues(path:str)->list[dict]:
    # e2v takes its tags out of the subtitles, and the space with them: "dark.[break][voice:…]Who" -> "dark.Who"
    from lib.classes.movie import Movie
    return [dict(cue, text=re.sub(r'(?<=[^\W\d_]{2}[.!?…,])(?=[^\W\d_])', ' ', cue['text'])) for cue in Movie.cues(path)]

def match_blocks(shots:list[dict], cues:list[dict])->dict[int, int]:
    # block of e2v -> shot. One each, in order, unless e2v left out a document with nothing to say: the numbers after it
    # are then off, and the words of both texts tell
    blocks = list(dict.fromkeys(cue['block'] for cue in cues))
    if len(blocks) == len(shots):
        return dict(zip(blocks, range(len(shots))))
    word_pattern = re.compile(r'[\u3040-\u30ff\u3400-\u9fff]|[^\W_]+')
    source = [(word, number) for number, shot in enumerate(shots) for word in word_pattern.findall(shot['text'].lower())]
    spoken = [(word, cue['block']) for cue in cues for word in word_pattern.findall(cue['text'].lower())]
    votes = {block: {} for block in blocks}
    for match in SequenceMatcher(None, [word for word, _ in source], [word for word, _ in spoken], autojunk=False).get_matching_blocks():
        for k in range(match.size):
            count = votes[spoken[match.b + k][1]]
            number = source[match.a + k][1]
            count[number] = count.get(number, 0) + 1
    return {block: max(count, key=count.get) for block, count in votes.items() if count}

def time_shots(shots:list[dict], cues:list[dict])->list[dict]:
    # each shot from its first word to its last one, as Movie takes them
    owners = match_blocks(shots, cues)
    timed = {}
    for cue in cues:
        if cue['block'] in owners:
            number = owners[cue['block']]
            timed.setdefault(number, dict(shot=shots[number]['item'], scene=scenes[shots[number]['scene']], start=cue['start']))['end'] = cue['end']
    return [timed[number] for number in sorted(timed)]

def device_name()->str:
    if args.device:
        return args.device.lower()
    try:
        with open(os.path.join(root_dir, '.device_info.json'), encoding='utf-8') as f:
            return str(json.load(f).get('name') or 'cpu')
    except (OSError, ValueError):
        return 'cpu'

def on_step(share:float, desc:str)->None:
    # a line per step, the same one is told again while a picture is drawn, with the time left
    step = desc.split(' (')[0]
    if step != on_step.last:
        on_step.last = step
        print(f'  {desc}')

on_step.last = ''

def write_texts(pictures:Any)->None:
    # what the image model reads of each character, place and shot, in English: e2v's Pictures step, with the LLM that wrote
    # the storyboard. Kept there, it is written again only when what it was made from changes
    from lib.classes.llm_engine import LLMEngine
    from lib.conf import NATIVE
    if pictures.is_written():
        return
    llm = LLMEngine(device_name(), args.llm_model or 'auto', NATIVE)
    try:
        llm.start()
        pictures.write(llm, story.data['title'], on_step, print)
    except (RuntimeError, ValueError, OSError) as e:
        stop(str(e))
    finally:
        # the TTS and the image model need its memory next
        llm.unload()

def make_pictures(pictures:Any, shots:list[dict])->None:
    # only the shots shown long enough, with the characters and the places they are drawn from
    from lib.classes.image_engine import ImageEngine
    from lib.conf import NATIVE
    wanted = [pictures.id_of('shot', shot) for shot in shots]
    missing = len(pictures.todo(wanted))
    print(f"[pictures] {len(pictures.items(wanted)) - missing} of {len(pictures.items(wanted))} already done")
    if missing:
        engine = ImageEngine(device_name(), args.image_model, NATIVE)
        try:
            pictures.draw(engine, on_step, print, wanted)
        except (RuntimeError, ValueError, OSError) as e:
            print(f'  {e}')
        finally:
            engine.unload()
    # Movie shows another picture of the scene in place of a missing one
    fallbacks.extend(f'picture {number}' for number, shot in enumerate(shots, 1) if not pictures.path(shot['picture']['file']))

def main()->None:
    from lib.classes.movie import Movie
    from lib.classes.pictures import Pictures
    from lib.conf_image import image_styles
    characters = [character for character in story.data['characters'] if character['keep']]
    shots = read_shots(scenes, characters)
    if not shots:
        stop(f'no text in the shots of chapter {args.chapter}')
    print('[voices] …')
    voices = pick_voices(characters, shots, story.data['voices'])
    for name, item in voices.items():
        print(f"  {name}: {item['voice'] or 'default voice'}")
    print('[prompts] …')
    if args.style:
        story.data['image_style'] = image_styles.get(args.style, args.style)
        # the project file may have another one for this chapter
        story.data['chapter_styles'].pop(str(args.chapter), None)
    pictures = Pictures(story, [args.chapter], args.image_model)
    for kind, item in pictures.lost():
        stop(f"picture of {item.get('name') or pictures.id_of(kind, item)} not found: {item['picture']['file']}")
    write_texts(pictures)
    story.save()
    if args.prepare:
        print(f'Correct voices.json in {work_dir} and the "picture" fields of {story.path}, then start again without --prepare')
        return
    paths = {name: voice_path(voices, name) for name in voices}
    voice = paths[narrator]
    pages = []
    for shot, following in zip(shots, [*shots[1:], None]):
        own_voice = paths.get(shot['speaker'], '')
        # e2v puts a [break] after each paragraph, a scene ends with a longer silence
        pause = '' if following and following['scene'] == shot['scene'] else ' [pause]'
        pages.append(tag_shot(shot, own_voice if own_voice != voice else '') + pause)
    sound = make_audio(pages, voice)
    audio = sound['audio']
    cues = read_cues(sound['vtt'])
    if not cues:
        stop('no sentence in the subtitles of the audiobook')
    timed = time_shots(shots, cues)
    movie = Movie(pictures, os.path.join(work_dir, 'clips'), args.movie_size)
    total = max(Movie.seconds(audio), timed[-1]['end'])
    shown = [clip['shot'] for clip in movie.choose(timed, total, args.min_shot) if clip['shot'] is not None]
    print(f'  {len(timed)} shots, {len(shown)} pictures, {total:.0f} seconds')
    make_pictures(pictures, shown)
    print('[video] …')
    video = os.path.join(work_dir, f'{video_name}.mp4')
    try:
        movie.make(audio, timed, cues, video, on_step, language=language, shortest=args.min_shot)
    except (RuntimeError, ValueError, OSError) as e:
        stop(str(e))
    movie.clean()
    if fallbacks:
        print(f"Not drawn, another one is shown: {', '.join(fallbacks)}")
    print(f'Video: {video}')

os.chdir(root_dir)
sys.path.insert(0, root_dir)
source = to_abs(args.story)
if not os.path.isfile(source):
    stop(f'{source} not found')
# read there by LLMEngine
if args.llm_url:
    os.environ['E2V_LLM_URL'] = args.llm_url
if args.llm_model:
    os.environ['E2V_LLM_MODEL'] = args.llm_model
is_story = source.lower().endswith('.json')
safe_name = re.sub(r'[^\w-]+', '_', re.sub(r'\.story$', '', Path(source).stem)).strip('_')
videos_dir = os.path.join(root_dir, 'audiobooks', 'videobooks')
language = args.language or 'eng'
try:
    if not is_story:
        os.makedirs(videos_dir, exist_ok=True)
        source = make_story(source)
    from lib.conf_image import image_models, image_model_auto
    if args.image_model not in (image_model_auto, *image_models):
        stop(f"--image_model is one of {', '.join((image_model_auto, *image_models))}")
    from lib.conf_movie import movie_sizes
    if args.movie_size not in movie_sizes:
        stop(f"--movie_size is one of {', '.join(movie_sizes)}")
    story = load_story(source)
    language = args.language or story.data['language'] or 'eng'
    chapters:dict[int, list[dict]] = {}
    for scene in story.data['scenes']:
        chapters.setdefault(scene['chapter'], []).append(scene)
    if args.list_chapters:
        for number, scenes in sorted(chapters.items()):
            words = sum(len(sentence.split()) for scene in scenes for shot in scene['shots'] for sentence in shot['sentences'])
            print(f"{number:4d}  {words:6d} words  {sum(len(scene['shots']) for scene in scenes):4d} shots  {scenes[0]['title']}")
        sys.exit(0)
    args.chapter = args.chapter or min(chapters)
    if args.chapter not in chapters:
        stop(f'chapter {args.chapter} has no scene in the storyboard: see --list_chapters')
    scenes = chapters[args.chapter]
    video_name = f'{safe_name}_chapter{args.chapter}'
    work_dir = to_abs(args.output_dir) if args.output_dir else os.path.join(videos_dir, video_name)
    os.makedirs(work_dir, exist_ok=True)
    main()
except KeyboardInterrupt:
    print('Stopped, the same command goes on from here')
    sys.exit(130)
