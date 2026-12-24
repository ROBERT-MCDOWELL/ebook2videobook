import os, re, sys, glob, json, uuid, shutil, hashlib, argparse, subprocess, urllib.request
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
(mp4, soft subtitles). Each character gets a voice of its age and gender for the words it says, e2v speaks the chapter,
a local image model draws the shots and ffmpeg puts them together with a slow zoom or pan.
With an ebook in place of the storyboard, e2v writes the storyboard first: it reads the whole ebook.
Correct the storyboard, or voices.json and pictures.json in the work folder, start the same command again and only what
follows is redone.
Options this tool does not know (--speed, --temperature...) are given to e2v for the audio.'''
# image models: licenses that allow e2v's users to publish the result. references: the characters' portraits are given
# to the model with each prompt, so a face stays the same; without it only the written look does
image_models = {
    "flux2-klein": dict(repo='black-forest-labs/FLUX.2-klein-4B', pipeline='Flux2KleinPipeline', scheduler='', steps=4, guidance=1.0, width=1024, height=576, references=True, prompt_words=0),
    "dreamshaper-lcm": dict(repo='Lykon/dreamshaper-8-lcm', pipeline='StableDiffusionPipeline', scheduler='LCMScheduler', steps=8, guidance=2.0, width=768, height=432, references=False, prompt_words=50),
}
settings = dict(
    llm_batch=8, llm_context=1500, max_characters=3, fps=25, zoom=0.12, supersample=3,
    diffusers='diffusers==0.43.0', accelerate='accelerate==1.16.0',
)
# the off voice in voices.json, no name of a character
narrator = '(narrator)'
# ages of the storyboard -> folders of voices/, the closest first
voice_ages = {"child": ['child', 'teen'], "teenager": ['teen', 'adult'], "young adult": ['adult', 'teen'], "adult": ['adult', 'elder'], "elderly": ['elder', 'adult'], "unknown": ['adult', 'elder']}
framing_words = {"wide": 'wide shot', "full": 'full body shot', "medium": 'medium shot', "close-up": 'close-up', "detail": 'close-up of a detail'}
parser = argparse.ArgumentParser(prog='chapter2video.py', formatter_class=argparse.RawDescriptionHelpFormatter, epilog=examples, description=description, allow_abbrev=False)
parser.add_argument('story', help='Storyboard (<ebook name>.story.json), or an ebook to make it from')
parser.add_argument('-c', '--chapter', type=int, default=0, help='Chapter number, as numbered by --list_chapters (default: the first one with shots)')
parser.add_argument('--list_chapters', action='store_true', help='Print the chapters of the storyboard and stop')
parser.add_argument('--prepare', action='store_true', help='Write voices.json and pictures.json (looks and actions in English) and stop, to correct them')
parser.add_argument('-l', '--language', default='', help="Language of the ebook, e2v ISO-639-3 code (default: the storyboard's, eng for an ebook)")
parser.add_argument('--voice', default='', help="Voice file of the narrator (default: the TTS engine's own, or one for the character telling the story)")
parser.add_argument('--tts_engine', default='', help="e2v TTS engine (default: e2v's own)")
parser.add_argument('--device', default='', help='Device of the models, named as in e2v (default: the one e2v was installed for)')
parser.add_argument('--llm_model', default='', help="LLM writing the pictures in English, as e2v's --llm_model (default: e2v's own)")
parser.add_argument('--llm_url', default='', help="OpenAI compatible server to use instead, as e2v's --llm_url, i.e. http://localhost:11434/v1 for Ollama")
parser.add_argument('--image_model', choices=['auto', *image_models], default='auto', help='Image model (default: auto, flux2-klein on a CUDA or ROCm GPU with 12 GB or more, else dreamshaper-lcm)')
parser.add_argument('--style', default='cinematic storybook illustration, soft natural light', help='Style of every picture, in English')
parser.add_argument('--min_shot', type=float, default=3.0, help='Shortest time a picture stays, in seconds: shorter shots of a scene share one, 0 draws them all (default: 3)')
parser.add_argument('--video_size', default='1280x720', help='Video size (default: 1280x720)')
parser.add_argument('--seed', type=int, default=1, help='Seed of the pictures (default: 1)')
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

def load_story(path:str)->dict:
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
    return story.data

def read_shots(scenes:list[dict], characters:list[dict])->list[dict]:
    # the shots of the chapter in order, with what they take from their scene. A character left out of the movie
    # ("keep": false) is neither drawn nor given a voice
    names = {character['name'] for character in characters}
    shots = []
    for number, scene in enumerate(scenes):
        for shot in scene['shots']:
            text = ' '.join(shot['sentences'])
            if not any(c.isalnum() for c in text):
                continue
            seen = [name for name in shot['characters'] if name in names]
            speaker = shot['speaker'] if shot['speaker'] in names else ''
            # the speaker first: only the first ones are drawn
            seen.sort(key=lambda name: name != speaker)
            shots.append(dict(scene=number, place=scene['place'], light=', '.join(part for part in (scene['time'], scene['mood']) if part),
                text=text, kind=shot['kind'], speaker=speaker, spoken=shot['spoken'], characters=seen[:settings['max_characters']], framing=shot['framing'], action=shot['action'] or text[:200]))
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

def parse_time(stamp:str)->float:
    seconds = 0.0
    for part in stamp.strip().replace(',', '.').split(':'):
        seconds = seconds * 60 + float(part)
    return seconds

def read_cues(path:str)->list[dict]:
    # e2v's sentences only: its "chapter N" cues mark the start of a block and repeat a text
    cues = []
    with open(path, encoding='utf-8-sig') as f:
        blocks = f.read().replace('\r\n', '\n').split('\n\n')
    for block in blocks:
        m = re.search(r'^block (\d+) sentence \d+\n(\S+) --> (\S+)[^\n]*\n(.+)', block.strip(), flags=re.DOTALL | re.MULTILINE)
        if m:
            # e2v takes its tags out of the subtitles, and the space with them: "dark.[break][voice:…]Who" -> "dark.Who"
            text = re.sub(r'(?<=[^\W\d_]{2}[.!?…,])(?=[^\W\d_])', ' ', ' '.join(m.group(4).split()))
            cues.append(dict(block=int(m.group(1)), start=parse_time(m.group(2)), end=parse_time(m.group(3)), text=text))
    return cues

def media_duration(path:str)->float:
    result = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path], capture_output=True, text=True)
    return float(result.stdout.strip() or 0)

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

def time_shots(shots:list[dict], cues:list[dict], total:float)->list[dict]:
    # each shot from its first sentence to the one of the next shot, the first from 0 and the last to the end
    owners = match_blocks(shots, cues)
    starts = {}
    for cue in cues:
        if cue['block'] in owners:
            starts.setdefault(owners[cue['block']], cue['start'])
    timed = [dict(shots[number], start=starts[number]) for number in sorted(starts)]
    timed[0]['start'] = 0.0
    for shot, following in zip(timed, [*timed[1:], dict(start=total)]):
        shot['end'] = following['start']
    return timed

def choose_pictures(shots:list[dict])->list[dict]:
    # a picture per shot, but a flash of a second is no picture: too short, a shot shares the one of its neighbours in the
    # scene, the longest of them is drawn
    groups = []
    for shot in shots:
        same_scene = groups and groups[-1][0]['scene'] == shot['scene']
        if same_scene and shot['start'] - groups[-1][0]['start'] < args.min_shot:
            groups[-1].append(shot)
        else:
            groups.append([shot])
    pictures = []
    for group in groups:
        if pictures and group[-1]['end'] - group[0]['start'] < args.min_shot and pictures[-1][0]['scene'] == group[0]['scene']:
            pictures[-1] += group
        else:
            pictures.append(group)
    return [dict(max(group, key=lambda shot: shot['end'] - shot['start']), number=number, start=group[0]['start'], end=group[-1]['end']) for number, group in enumerate(pictures)]

def device_name()->str:
    if args.device:
        return args.device.lower()
    try:
        with open(os.path.join(root_dir, '.device_info.json'), encoding='utf-8') as f:
            return str(json.load(f).get('name') or 'cpu')
    except (OSError, ValueError):
        return 'cpu'

def start_llm()->Any:
    # e2v's own LLM (llama.cpp, or the server of --llm_url), the one that wrote the storyboard
    from lib.classes.llm_engine import LLMEngine
    from lib.conf import NATIVE
    llm = LLMEngine(device_name(), args.llm_model or 'auto', NATIVE)
    try:
        llm.start()
    except (RuntimeError, ValueError, OSError) as e:
        stop(str(e))
    return llm

def stop_llm(llm:Any)->None:
    # the TTS and the image model need its memory next. Ollama keeps a model loaded for 5 minutes on its own
    llm.unload()
    if llm.external is None or not llm.external['url'].startswith('http://'):
        return
    request = urllib.request.Request(f"{re.sub(r'/v1$', '', llm.external['url'])}/api/generate", data=json.dumps({"model": llm.external['model'], "keep_alive": 0}).encode('utf-8'), headers={'Content-Type': 'application/json'})
    try:
        urllib.request.build_opener(urllib.request.ProxyHandler({})).open(request, timeout=10).close()
    except (OSError, ValueError):
        # another server than Ollama
        pass

def ask_english(llm:Any, label:str, question:str, fields:dict, sources:dict)->dict:
    # {key: source} -> {key: {field: English}}. The answer is held to numbers and fields by a JSON schema. What is missing, all
    # of an unusable answer or the moments a small model copied instead of painting them, is asked again in two halves, down
    # to a single one, then left out
    from lib.classes.llm_engine import LLMTruncated
    keys = list(sources)
    schema = {"type": "object", "additionalProperties": False, "required": [str(i + 1) for i in range(len(keys))], "properties": {
        str(i + 1): {"type": "object", "additionalProperties": False, "required": list(fields), "properties": {field: {"type": "string", "maxLength": size} for field, size in fields.items()}}
        for i in range(len(keys))}}
    lines = '\n'.join(f'[{i + 1}] {sources[key]}' for i, key in enumerate(keys))
    found = {}
    try:
        answer = llm.ask('You prepare the pictures of an illustrated book. You write in English only. Answer in JSON only.', f'{question}\n\n{lines}', schema)
        for i, key in enumerate(keys):
            item = {field: ' '.join(str(answer[str(i + 1)][field]).split()) for field in fields}
            if any(item.values()) and not (label == 'actions' and item['text'].strip(' .') == key.strip(' .')):
                found[key] = item
    except (LLMTruncated, ValueError, KeyError, TypeError) as e:
        print(f'  {label}: {type(e).__name__}')
    except RuntimeError as e:
        stop(str(e))
    missing = [key for key in keys if key not in found]
    if missing and len(keys) > 1:
        print(f'  {label}: {len(missing)} asked again')
        half = (len(missing) + 1) // 2
        for part in filter(None, (missing[:half], missing[half:])):
            found.update(ask_english(llm, label, question, fields, {key: sources[key] for key in part}))
    return found

def describe(story:dict, characters:list[dict], shots:list[dict])->dict:
    # what the image model reads, in English whatever the language of the ebook, and only what can be painted: the storyboard
    # also tells who speaks of what and where the camera goes. pictures.json keeps each text beside the one
    # of the storyboard it was made from: only what changed there is written again, corrections of "kind", "look" and
    # "text" stay. Not kept by the id of a shot: one written by hand without an id gets another at each reading
    path = os.path.join(work_dir, 'pictures.json')
    saved = read_json(path) if os.path.isfile(path) else {}
    seen = {name for shot in shots for name in shot['characters']}
    names = ', '.join(character['name'] for character in characters)
    # a sheet alone does not tell a market seller from a painter. Not for the places: people would stand in them
    chapter = ' '.join(dict.fromkeys(shot['action'] for shot in shots))[:settings['llm_context']]
    parts = {
        "characters": ({c['name']: f"{c['name']}. {c['gender']}, {c['age']}. {c['appearance']}" for c in characters if c['name'] in seen}, {"kind": 30, "look": 160},
            f'''This happens in the chapter, for the period, the country and the trades only: {chapter}

Each numbered line is a character: name, gender, age, appearance. Describe the person alone, as in a portrait.
kind: two to four words, the gender and the age given: "old man", "young woman", "girl of ten", "black cat".
look: at most 15 words, only hair, build and clothes, of the trade and the period. Keep the appearance given, invent the rest. No name, no object in the hands, no gesture, no place.'''),
        "places": ({p['name']: f"{p['name']}. {p['look']}" for p in story['places'] if any(shot['place'] == p['name'] for shot in shots)}, {"kind": 30, "look": 160},
            '''Each numbered line is a place: name, description. Describe it empty, as a stage before the play.
kind: two or three words: "castle kitchen".
look: at most 15 words: period, main objects, colors. Keep the description given, invent the rest. No people, no weather, no time of the day.'''),
        "moods": ({shot['light']: shot['light'] for shot in shots if shot['light']}, {"text": 80},
            'Each numbered line is the time and the mood of a scene. text: the same in English, at most 8 words, what is seen of it: light, weather.'),
        "actions": ({shot['action']: shot['action'] for shot in shots}, {"text": 240},
            f'''Each numbered line is a moment of a story. A painter paints it and knows nothing of the words that are said: tell only what is seen.
text: in English, one sentence of 8 to 25 words: who is there, what the body does, the hands, the face, the objects around.
Speech becomes a gesture and a face: "Tom asks Anna if the shop is closed" -> "Tom leans over the counter, eyebrows raised, one hand open". A thought or a memory becomes a face: "Tom misses his brother" -> "Tom stares at the floor, shoulders low, lips tight".
Never copy the line. Never: say, ask, answer, explain, know, camera, scene. Call these characters by their name: {names}.'''),
    }
    english = {}
    llm = None
    try:
        for part, (sources, fields, question) in parts.items():
            known = {key: item for key, item in saved.get(part, {}).items() if key in sources and item.get('source', key) == sources[key]}
            todo = [key for key in sources if key not in known]
            for first in range(0, len(todo), settings['llm_batch']):
                if llm is None:
                    llm = start_llm()
                keys = todo[first:first + settings['llm_batch']]
                print(f'  {part} {first + 1}-{first + len(keys)} of {len(todo)}')
                found = ask_english(llm, part, question, fields, {key: sources[key] for key in keys})
                for key in keys:
                    if key not in found:
                        fallbacks.append(f'{part}: {key}')
                        found[key] = {"text": key} if 'text' in fields else {"kind": 'person' if part == 'characters' else 'place', "look": sources[key]}
                    known[key] = found[key] if sources[key] == key else {"source": sources[key], **found[key]}
                # after each answer: stopped, it goes on from there
                write_json(path, {**saved, **english, part: known})
            english[part] = {key: known[key] for key in sources}
    finally:
        if llm is not None:
            stop_llm(llm)
    write_json(path, english)
    return english

def look_of(item:dict)->str:
    return ', '.join(part for part in (item['kind'].strip(' .'), item['look'].strip(' .')) if part)

def picture_prompt(shot:dict, characters:list[dict], english:dict, model:dict)->str:
    # the looks are written in by this script, the same words in each picture: left to the LLM, they change every time.
    # They take the place of the names: an image model does not know who Thomas is, and paints the name as a signature
    words_of = {c['name']: set(re.findall(r'\w{3,}', c['name'])) for c in characters}
    action = english['actions'][shot['action']]['text'].strip(' .')
    if len(shot['characters']) < 2:
        # nobody to speak to: the image model paints a listener, the double of the character
        action = re.sub(r"""(?ix) (?:^|,?\s+) (?:as|while|when) \s+ (?:(?:(?:mrs?|ms|dr)\.|[\w'’]+)\s+){0,3}?
            (?:speak|talk|say|tell|ask|shout|whisper|call)(?:s|ing)?\b [^,.;]*
            | ,\s* (?:speaking|talking|saying|telling|asking|shouting|whispering|calling)\b [^,.;]*""", '', action).strip(' ,')
    rest = []
    for character in characters:
        name = character['name']
        if name not in english['characters']:
            continue
        kind, look = (english['characters'][name][field].strip(' .') for field in ('kind', 'look'))
        # written "Thomas" for Thomas Hale as well, but not "Bennet" when Mr. and Mrs. Bennet are both in the book. Said
        # twice, once in the action and once after it, a character is drawn twice
        own_words = words_of[name] - set().union(*(words for other, words in words_of.items() if other != name))
        called = {name, *character['aliases'], *own_words}
        # "monsieur Armand" also starts a sentence
        called = sorted(called | {word[:1].upper() + word[1:] for word in called}, key=len, reverse=True)
        described = f'the {kind} ({look})' if name in shot['characters'] else f'the {kind}'
        pattern = rf"(?<!\w)(?:(?:the|a|an)\s+)?(?:{'|'.join(map(re.escape, called))})(?!\w)"
        action, found = re.subn(pattern, lambda m: described, action, count=1)
        if found:
            head, tail = action.split(described, 1)
            action = head + described + re.sub(pattern, lambda m: f'the {kind}', tail)
        elif name in shot['characters'] and shot['framing'] != 'detail':
            rest.append(f'In the picture: {described}')
    place = look_of(english['places'][shot['place']]) if shot['place'] in english['places'] else ''
    light = english['moods'].get(shot['light'], {}).get('text', '').strip(' .')
    parts = [args.style, framing_words[shot['framing']], action, *rest, place, light, 'mouth closed' if shot['kind'] != 'narration' and shot['characters'] else '']
    words = '. '.join(part for part in parts if part).split()
    return ' '.join(words[:model['prompt_words']] if model['prompt_words'] else words)

def install_diffusers()->str:
    # in a folder of its own beside python_env's packages, without their dependencies: torch, transformers and the rest
    # are python_env's, already the right ones for this device, and none of them may change for the TTS engines
    packages_dir = os.path.join(python_env_dir, 'videobook')
    marker = os.path.join(packages_dir, '.installed')
    wanted = f"{settings['diffusers']} {settings['accelerate']}"
    if os.path.isfile(marker):
        with open(marker, encoding='utf-8') as f:
            if f.read() == wanted:
                return packages_dir
    uv = shutil.which('uv') or os.path.join(os.path.expanduser('~'), '.local', 'bin', 'uv')
    shutil.rmtree(packages_dir, ignore_errors=True)
    if subprocess.run([uv, 'pip', 'install', '--quiet', '--python', sys.executable, '--target', packages_dir, '--no-deps', *wanted.split()]).returncode != 0:
        stop(f'cannot install {wanted}')
    with open(marker, 'w', encoding='utf-8') as f:
        f.write(wanted)
    return packages_dir

def draw(jobs:list[dict], model:dict)->None:
    jobs_file = os.path.join(work_dir, 'image_jobs.json')
    write_json(jobs_file, {"model": model, "device": args.device, "cache_dir": os.path.join(root_dir, 'models', 'image'), "jobs": jobs})
    env = {**start_env, 'PYTHONPATH': install_diffusers(), 'PYTHONUTF8': '1'}
    if subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'image_worker.py'), jobs_file], env=env).returncode != 0:
        print('  the image model stopped before its end')

def choose_image_model()->str:
    if args.image_model != 'auto':
        return args.image_model
    import torch
    enough = args.device.lower() != 'cpu' and torch.cuda.is_available() and torch.cuda.get_device_properties(0).total_memory >= 12 * 1000 ** 3
    return 'flux2-klein' if enough else 'dreamshaper-lcm'

def make_pictures(shots:list[dict], characters:list[dict], english:dict)->list[str]:
    # each file is named after all that made it, never after its place in the chapter: a shot corrected or cut in two gets a
    # new picture, the others stay
    name = choose_image_model()
    model = image_models[name]
    images_dir = os.path.join(work_dir, 'images')
    os.makedirs(images_dir, exist_ok=True)
    jobs = []
    portraits = {}
    if model['references']:
        for character, item in english['characters'].items():
            if any(character in shot['characters'] and shot['framing'] != 'detail' for shot in shots):
                prompt = f"{args.style}. Portrait of the {look_of(item)}, waist up, facing the viewer, mouth closed, plain neutral background"
                portraits[character] = os.path.join(images_dir, f'portrait_{digest([name, prompt, args.seed])}.png')
                jobs.append(dict(file=portraits[character], prompt=prompt, seed=args.seed, references=[]))
    files = []
    for shot in shots:
        prompt = picture_prompt(shot, characters, english, model)
        # a hand or an object: given a face, the model paints the face
        references = [portraits[character] for character in shot['characters'] if character in portraits and shot['framing'] != 'detail']
        seed = args.seed + int(digest(shot['action'])[:6], 16)
        files.append(os.path.join(images_dir, f"shot_{digest([name, prompt, seed, [os.path.basename(path) for path in references]])}.png"))
        jobs.append(dict(file=files[-1], prompt=prompt, seed=seed, references=references))
    missing = [job for job in jobs if not os.path.isfile(job['file'])]
    print(f"[pictures] {len(jobs) - len(missing)} of {len(jobs)} already done, {name}")
    if missing:
        draw(missing, model)
    done = [file for file in files if os.path.isfile(file)]
    if not done:
        stop('no picture was made')
    # a picture that failed leaves the one before on screen (the first one that exists at the very start)
    shown = []
    for shot, file in zip(shots, files):
        if not os.path.isfile(file):
            fallbacks.append(f"picture {shot['number'] + 1}")
            file = shown[-1] if shown else done[0]
        shown.append(file)
    return shown

def write_srt(cues:list[dict], path:str)->None:
    def _stamp(seconds:float)->str:
        ms = round(seconds * 1000)
        return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}'

    with open(path, 'w', encoding='utf-8') as f:
        for i, cue in enumerate(cues):
            f.write(f"{i + 1}\n{_stamp(cue['start'])} --> {_stamp(cue['end'])}\n{cue['text']}\n\n")

def make_video(shots:list[dict], images:list[str], cues:list[dict], audio:str)->str:
    width, height = map(int, args.video_size.lower().split('x'))
    fps = settings['fps']
    clips_dir = os.path.join(work_dir, 'clips')
    os.makedirs(clips_dir, exist_ok=True)
    clips = []
    for shot, image in zip(shots, images):
        # frames from the shot's place in the chapter, not from its length: rounding never adds up to a delay
        frames = max(1, round(shot['end'] * fps) - round(shot['start'] * fps))
        zoom = settings['zoom']
        progress = f'on/{frames}'
        center = dict(x='(iw-iw/zoom)/2', y='(ih-ih/zoom)/2')
        motion = [
            dict(center, z=f'1+{zoom}*{progress}'),
            dict(center, z=f'1+{zoom}', x=f'(iw-iw/zoom)*{progress}'),
            dict(center, z=f'1+{zoom}*(1-{progress})'),
            dict(center, z=f'1+{zoom}', x=f'(iw-iw/zoom)*(1-{progress})'),
        ][shot['number'] % 4]
        clip = os.path.join(clips_dir, f"{shot['number']:04d}_{digest([os.path.basename(image), frames, motion, width, height, fps, settings['supersample']])}.mp4")
        clips.append(clip)
        if os.path.isfile(clip):
            continue
        # zoompan moves by whole pixels of its input: enlarged first, the slow motion does not shake
        w, h = width * settings['supersample'], height * settings['supersample']
        video_filter = f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,crop={w}:{h},zoompan=z='{motion['z']}':x='{motion['x']}':y='{motion['y']}':d={frames}:s={width}x{height}:fps={fps},format=yuv420p"
        command = ['ffmpeg', '-loglevel', 'error', '-nostdin', '-y', '-i', image, '-vf', video_filter, '-frames:v', str(frames), '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', f'{clip}.tmp.mp4']
        if subprocess.run(command).returncode != 0:
            stop(f"ffmpeg cannot make the clip of shot {shot['number']}")
        os.replace(f'{clip}.tmp.mp4', clip)
        print(f"  clip {shot['number'] + 1}/{len(shots)}")
    clips_file = os.path.join(clips_dir, 'clips.txt')
    with open(clips_file, 'w', encoding='utf-8') as f:
        f.write(''.join(f"file '{os.path.basename(clip)}'\n" for clip in clips))
    subtitles = os.path.join(work_dir, 'subtitles.srt')
    write_srt(cues, subtitles)
    video = os.path.join(work_dir, f'{video_name}.mp4')
    command = ['ffmpeg', '-loglevel', 'error', '-nostdin', '-y', '-f', 'concat', '-safe', '0', '-i', clips_file, '-i', audio, '-i', subtitles,
        '-map', '0:v', '-map', '1:a:0', '-map', '2:s', '-map_chapters', '-1', '-c:v', 'copy', '-c:a', 'copy', '-c:s', 'mov_text',
        '-metadata:s:a:0', f'language={language}', '-metadata:s:s:0', f'language={language}', '-movflags', '+faststart', video]
    if subprocess.run(command).returncode != 0:
        stop('ffmpeg cannot put the video together')
    return video

def main()->None:
    characters = [character for character in story['characters'] if character['keep']]
    shots = read_shots(chapters[args.chapter], characters)
    if not shots:
        stop(f'no text in the shots of chapter {args.chapter}')
    print('[voices] …')
    voices = pick_voices(characters, shots, story['voices'])
    for name, item in voices.items():
        print(f"  {name}: {item['voice'] or 'default voice'}")
    print('[prompts] …')
    english = describe(story, characters, shots)
    if fallbacks:
        print(f"  not written by the model, worth a look in pictures.json: {'; '.join(fallbacks)}")
        fallbacks.clear()
    if args.prepare:
        print(f'Correct voices.json and pictures.json in {work_dir}, then start again without --prepare')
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
    total = max(media_duration(audio), cues[-1]['end'])
    timed = time_shots(shots, cues, total)
    pictures = choose_pictures(timed)
    print(f'  {len(timed)} shots, {len(pictures)} pictures, {total:.0f} seconds')
    images = make_pictures(pictures, characters, english)
    print('[video] …')
    video = make_video(pictures, images, cues, audio)
    if fallbacks:
        print(f"Not drawn, the one before stays: {', '.join(fallbacks)}")
    print(f'Video: {video}')

os.chdir(root_dir)
sys.path.insert(0, root_dir)
source = to_abs(args.story)
if not os.path.isfile(source):
    stop(f'{source} not found')
if not re.fullmatch(r'\d+x\d+', args.video_size.lower()) or any(int(n) % 2 for n in args.video_size.lower().split('x')):
    stop('--video_size must be two even numbers, i.e. 1280x720')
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
    story = load_story(source)
    language = args.language or story['language'] or 'eng'
    chapters:dict[int, list[dict]] = {}
    for scene in story['scenes']:
        chapters.setdefault(scene['chapter'], []).append(scene)
    if args.list_chapters:
        for number, scenes in sorted(chapters.items()):
            words = sum(len(sentence.split()) for scene in scenes for shot in scene['shots'] for sentence in shot['sentences'])
            print(f"{number:4d}  {words:6d} words  {sum(len(scene['shots']) for scene in scenes):4d} shots  {scenes[0]['title']}")
        sys.exit(0)
    args.chapter = args.chapter or min(chapters)
    if args.chapter not in chapters:
        stop(f'chapter {args.chapter} has no scene in the storyboard: see --list_chapters')
    video_name = f'{safe_name}_chapter{args.chapter}'
    work_dir = to_abs(args.output_dir) if args.output_dir else os.path.join(videos_dir, video_name)
    os.makedirs(work_dir, exist_ok=True)
    main()
except KeyboardInterrupt:
    print('Stopped, the same command goes on from here')
    sys.exit(130)
