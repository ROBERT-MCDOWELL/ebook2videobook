import os, json, time, shutil, hashlib, subprocess, unicodedata
import regex as re

from collections import deque
from concurrent.futures import ThreadPoolExecutor
from typing import Callable, Optional
from lib.classes.pictures import Pictures
from lib.classes.story import Story
from lib.conf_movie import (
    movie_sizes, movie_fps, movie_suffix, movie_shot_min, movie_motion_speed, movie_motion_range, movie_focus, movie_fades, movie_gap, movie_hold,
    movie_subtitle_line, movie_encoders
)
from lib.lang import legends

class MovieCancelled(Exception):
    pass

class Movie:
    # The pictures of the shots, each one from its first word to the first word of the next one, put together with the audio, the
    # chapters and the subtitles of an audiobook. A picture moves slowly, or a video model set it in motion (lib/classes/motion.py)
    # and its clip is taken. A clip per picture stays in the folder of the conversion: a corrected sentence
    # or picture only makes its own clip again

    # RGB of a picture -> Y, Cb and Cr of an HD video (BT.709, limited range)
    colors = (0.1826, 0.6142, 0.0620, 16, -0.1006, -0.3386, 0.4392, 128, 0.4392, -0.3989, -0.0403, 128)
    encoder = ''

    def __init__(self, pictures:Pictures, folder:str, size:str, is_cancelled:Optional[Callable[[], bool]]=None)->None:
        self.pictures = pictures
        self.folder = folder
        self.width, self.height = movie_sizes[size]
        self.is_cancelled = is_cancelled or (lambda: False)
        # the clips of this movie, or of the ones of all the parts of an audiobook
        self.clips = set()

    # ---------------------------------------------------------------------
    # files
    # ---------------------------------------------------------------------
    @staticmethod
    def file(audiobook:str)->str:
        # the movie of an audiobook, made or not
        return f'{os.path.splitext(audiobook)[0]}{movie_suffix}'

    @staticmethod
    def is_movie(file:str)->bool:
        return file.lower().endswith(movie_suffix)

    @staticmethod
    def subtitles(movie:str)->str:
        return f'{os.path.splitext(movie)[0]}.vtt'

    @staticmethod
    def size(movie:str)->Optional[str]:
        # the option it was made with, None for a file that is not one
        height = Movie._probe(movie, 'stream=height', 'v:0')
        return next((size for size, (_, h) in movie_sizes.items() if str(h) == height), None)

    @staticmethod
    def seconds(audiobook:str)->float:
        # its length, or the one of a movie. ffprobe only guesses the one of a raw aac: the end of its subtitles
        vtt = f'{os.path.splitext(audiobook)[0]}.vtt'
        if audiobook.lower().endswith('.aac') and os.path.isfile(vtt):
            cues = Movie.cues(vtt)
            return cues[-1]['end'] if cues else 0.0
        try:
            return float(Movie._probe(audiobook, 'format=duration'))
        except ValueError:
            return 0.0

    @staticmethod
    def of(audiobook:str)->Optional[str]:
        # its movie, None without one or when it is the one of a former conversion: its words are elsewhere
        movie = Movie.file(audiobook)
        return movie if os.path.isfile(movie) and os.path.isfile(audiobook) and abs(Movie.seconds(movie) - Movie.seconds(audiobook)) < 0.5 else None

    @staticmethod
    def remove(audiobook:str)->None:
        movie = Movie.file(audiobook)
        for file in (movie, Movie.subtitles(movie)):
            if os.path.isfile(file):
                Movie._retry(os.remove, file)

    @staticmethod
    def _retry(work:Callable[..., None], *args:str)->None:
        # Windows refuses it while the page still reads the file
        for left in range(10, -1, -1):
            try:
                return work(*args)
            except PermissionError:
                if not left:
                    raise
                time.sleep(0.5)

    @staticmethod
    def _probe(file:str, entry:str, stream:str='')->str:
        cmd = [shutil.which('ffprobe') or 'ffprobe', '-v', 'error', *(['-select_streams', stream] if stream else []), '-show_entries', entry, '-of', 'default=nokey=1:noprint_wrappers=1', file]
        lines = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace').stdout.split()
        return lines[0] if lines else ''

    # ---------------------------------------------------------------------
    # when
    # ---------------------------------------------------------------------
    @staticmethod
    def cues(vtt:str)->list:
        # the sentences of the subtitles of an audiobook: [{"block", "sentence", "start", "end", "text"}], neither its marks of
        # the chapters nor its interludes
        def seconds(stamp:str)->float:
            total = 0.0
            for part in stamp.replace(',', '.').split(':'):
                total = total * 60 + float(part)
            return total

        cues = []
        with open(vtt, 'r', encoding='utf-8-sig', errors='replace') as f:
            text = f.read().replace('\r\n', '\n')
        for match in re.finditer(r'^block (\d+) sentence (\d+)\n(\S+) --> (\S+)[^\n]*\n(.+?)(?=\n\n|\s*\Z)', text, flags=re.MULTILINE | re.DOTALL):
            cues.append({"block": int(match[1]), "sentence": int(match[2]), "start": seconds(match[3]), "end": seconds(match[4]), "text": ' '.join(match[5].split())})
        return cues

    def choose(self, shots:list, total:float, shortest:float=movie_shot_min)->list:
        # what is on screen, from 0 to total: [{"shot", "scene", "start", "end", "fade_in", "fade_out", "others"}], shot None for the
        # place of the scene, while nobody speaks. shots: [{"shot", "scene", "start", "end"}], from their first word to their
        # last one. A flash of a second is no picture: shots of a scene too short share the one of the longest of them
        groups = []
        for shot in shots:
            before = groups[-1] if groups else None
            is_joined = before is not None and before[-1]['scene']['id'] == shot['scene']['id'] and shot['start'] - before[-1]['end'] <= movie_gap
            if is_joined and shot['start'] - before[0]['start'] < shortest:
                before.append(shot)
            else:
                groups.append([shot])
                groups[-1][0] = {**shot, "is_joined": is_joined}
        # the last one of a scene, too short too, goes with the one before
        i = 1
        while i < len(groups):
            end = groups[i + 1][0]['start'] if i + 1 < len(groups) else total
            if groups[i][0]['is_joined'] and end - groups[i][0]['start'] < shortest:
                groups[i - 1] += groups.pop(i)
            else:
                i += 1
        clips, position = [], 0.0
        for i, group in enumerate(groups):
            start, last = group[0]['start'], group[-1]['end']
            if start - position > movie_gap:
                clips.append({"shot": None, "scene": group[0]['scene'], "start": position, "end": start, "others": []})
                position = start
            following = groups[i + 1][0]['start'] if i + 1 < len(groups) else total
            # not cut on its last word when the music follows
            end = min(last + movie_hold, following) if following - last > movie_gap and i + 1 < len(groups) else following
            by_length = [item['shot'] for item in sorted(group, key=lambda item: item['start'] - item['end'])]
            clips.append({"shot": by_length[0], "scene": group[0]['scene'], "start": position, "end": end, "others": by_length[1:]})
            position = end
        for i, clip in enumerate(clips):
            clip['fade_in'] = self._fade(clips[i - 1]['scene'], clip['scene']) if i else 0.0
            clip['fade_out'] = self._fade(clip['scene'], clips[i + 1]['scene']) if i + 1 < len(clips) else movie_fades['end']
        return clips

    @staticmethod
    def _fade(scene:dict, following:dict)->float:
        if scene['chapter'] != following['chapter']:
            return movie_fades['chapter']
        # black tells that time goes by, or another place
        return 0.0 if scene['id'] == following['id'] or Story.goes_on(scene, following) else movie_fades['scene']

    def files(self, clips:list, cover:Optional[str]=None)->list:
        # the picture of each clip. The one of a shot that could not be drawn is the one before in its scene, or its place. Before
        # the first word, the cover of the ebook. Raises ValueError without any picture
        def of(item:Optional[dict])->Optional[str]:
            return self.pictures.path(item['picture']['file']) if item and item.get('picture') else None

        files = []
        for i, clip in enumerate(clips):
            place = of(self.pictures.places.get(clip['scene']['place']))
            before = files[-1] if files and clips[i - 1]['scene']['id'] == clip['scene']['id'] else None
            if clip['shot'] is None:
                file = (self._cover(cover) if cover and not i else None) or place
            else:
                file = next((path for path in map(of, [clip['shot'], *clip['others']]) if path), None) or before or place
            files.append(file)
        found = [file for file in files if file]
        if not found:
            error = legends['error_movie_no_picture']
            raise ValueError(error)
        # nothing at all for a scene: what was on screen stays
        for i, file in enumerate(files):
            files[i] = file or (files[i - 1] if i else found[0])
        return files

    def _cover(self, cover:str)->Optional[str]:
        # the whole cover, most of them are tall, on itself enlarged and blurred
        from PIL import Image, ImageFilter, ImageOps
        try:
            with Image.open(cover) as image:
                image = ImageOps.exif_transpose(image).convert('RGB')
        except Exception as e:
            print(f'Movie._cover(): {cover}: {e}')
            return None
        size = (self.width, self.height)
        page = ImageOps.fit(image, size).filter(ImageFilter.GaussianBlur(self.height // 24)).point(lambda value: value // 2)
        image = ImageOps.contain(image, (round(self.width * 0.9), round(self.height * 0.9)), Image.Resampling.LANCZOS)
        page.paste(image, ((size[0] - image.width) // 2, (size[1] - image.height) // 2))
        os.makedirs(self.folder, exist_ok=True)
        path = os.path.join(self.folder, f'cover_{hashlib.sha256(page.tobytes()).hexdigest()[:16]}.jpg')
        if not os.path.isfile(path):
            page.save(path, format='JPEG', quality=95)
        return path

    # ---------------------------------------------------------------------
    # clips
    # ---------------------------------------------------------------------
    def _run(self, process:subprocess.Popen)->str:
        # waits for ffmpeg, returns its error, '' when done
        try:
            while True:
                try:
                    _, stderr = process.communicate(timeout=0.3)
                    return '' if process.returncode == 0 else stderr.decode('utf-8', errors='replace').strip()[-600:] or f'ffmpeg: {process.returncode}'
                except subprocess.TimeoutExpired:
                    if self.is_cancelled():
                        raise MovieCancelled()
        finally:
            if process.poll() is None:
                process.kill()
                process.wait()

    @staticmethod
    def _ffmpeg(*args:str)->list:
        return [shutil.which('ffmpeg') or 'ffmpeg', '-hide_banner', '-nostats', '-loglevel', 'error', '-y', *args]

    @staticmethod
    def find_encoder()->str:
        # listed is not enough: the ones of a GPU are, without the GPU
        if not Movie.encoder:
            errors = []
            for name, options in movie_encoders.items():
                cmd = Movie._ffmpeg('-f', 'lavfi', '-i', 'color=s=1280x720:r=25:d=0.2', '-pix_fmt', 'yuv420p', '-c:v', name, *options, '-f', 'null', '-')
                try:
                    result = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding='utf-8', errors='replace')
                except OSError as e:
                    errors.append(str(e))
                    break
                if result.returncode == 0:
                    Movie.encoder = name
                    break
                errors.append(f'{name}: {result.stderr.strip()[-200:]}')
            else:
                name = ''
            if not Movie.encoder:
                error = legends['error_movie_encoder'].format(error='\n'.join(errors))
                raise RuntimeError(error)
        return Movie.encoder

    def _motion(self, width:int, height:int, framing:str, seconds:float, seed:int)->tuple:
        # the part of a picture of this size on screen at the beginning and at the end: (left, top, width, height)
        ratio = self.width / self.height
        w, h = min(width, height * ratio), min(height, width / ratio)
        low, high = movie_motion_range
        amount = min(high, max(low, movie_motion_speed * seconds))

        def box(zoom:float, x:float, y:float)->tuple:
            # x and y: its middle, kept in the picture
            bw, bh = w / zoom, h / zoom
            return min(max(x - bw / 2, 0.0), width - bw), min(max(y - bh / 2, 0.0), height - bh), bw, bh

        x, y = width / 2, height * movie_focus
        if height > h * 1.2:
            # a tall picture of the user: up to the faces
            return box(1.0, x, y + h * amount * 1.5), box(1.0, x, y - h * amount * 0.5)
        if width > w * 1.2 or (framing in ('wide', '') and seed % 2):
            left, right = box(1 + amount, x - w * amount / 2, height / 2), box(1 + amount, x + w * amount / 2, height / 2)
            return (left, right) if seed % 4 < 2 else (right, left)
        near, far = box(1 + amount, x, y), box(1.0, x, y)
        # nearer, a third of the time away. Always nearer to a face or an object
        return (near, far) if framing not in ('close-up', 'detail') and seed % 3 == 0 else (far, near)

    def _clip(self, clip:dict, file:str, video:Optional[dict])->tuple:
        # (name, frames, motion, fades) of a clip. video: the one of a video model, {"file", "frames"}, or None
        from PIL import Image, ImageOps
        if video is not None:
            seconds = clip['end'] - clip['start']
            frames = max(1, round(seconds * movie_fps))
            fades = [min(clip[side], seconds / 3) for side in ('fade_in', 'fade_out')]
            return self._name([os.path.basename(video['file']), frames, None, fades]), frames, video, fades
        with Image.open(file) as image:
            width, height = ImageOps.exif_transpose(image).size
        seconds = clip['end'] - clip['start']
        frames = max(1, round(seconds * movie_fps))
        stat = os.stat(file)
        # a drawn one is named after what it was drawn from, one of the user may change under the same name
        key = os.path.basename(file) if Pictures.drawn.fullmatch(os.path.basename(file)) else [file, stat.st_size, stat.st_mtime_ns]
        seed = int(hashlib.sha256(json.dumps(key).encode('utf-8')).hexdigest()[:8], 16)
        motion = self._motion(width, height, clip['shot']['framing'] if clip['shot'] is not None else '', frames / movie_fps, seed)
        fades = [min(clip[side], seconds / 3) for side in ('fade_in', 'fade_out')]
        return self._name([key, frames, motion, fades]), frames, motion, fades

    def _name(self, parts:list)->str:
        parts = [*parts, self.width, self.height, movie_fps, Movie.find_encoder(), movie_encoders[Movie.find_encoder()]]
        return f"{hashlib.sha256(json.dumps(parts).encode('utf-8')).hexdigest()[:20]}.mp4"

    @staticmethod
    def _output(frames:int, filters:list, fades:list)->list:
        # what ffmpeg is told of every clip after its input: they are joined as they are
        if fades[0]:
            filters = [*filters, f'fade=t=in:st=0:d={fades[0]:.3f}']
        if fades[1]:
            filters = [*filters, f'fade=t=out:st={frames / movie_fps - fades[1]:.3f}:d={fades[1]:.3f}']
        encoder = Movie.find_encoder()
        return [
            *(['-vf', ','.join(filters)] if filters else []), '-c:v', encoder, *movie_encoders[encoder], '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
            '-color_trc', 'bt709', '-color_range', 'tv', '-video_track_timescale', str(movie_fps * 1000), '-f', 'mp4'
        ]

    def _fit(self, path:str, video:dict, frames:int, fades:list)->None:
        # a clip of a video model in the size and with the length of its words: its last frame stays when it is shorter
        filters = [f'scale={self.width}:{self.height}:force_original_aspect_ratio=increase:flags=lanczos', f'crop={self.width}:{self.height}', 'setsar=1', f'tpad=stop_mode=clone:stop={max(0, frames - video["frames"]) + 2}']
        cmd = Movie._ffmpeg('-i', video['file'], '-frames:v', str(frames), '-an', *Movie._output(frames, filters, fades), f'{path}.tmp')
        try:
            error = self._run(subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stderr=subprocess.PIPE))
            if error:
                error = legends['error_movie'].format(error=error)
                raise RuntimeError(error)
            os.replace(f'{path}.tmp', path)
        finally:
            if os.path.isfile(f'{path}.tmp'):
                os.remove(f'{path}.tmp')

    def _draw(self, path:str, file:str, frames:int, motion:tuple, fades:list, on_frame:Callable[[int], None])->None:
        # Pillow moves the picture by parts of a pixel: the zoompan filter of ffmpeg moves it by whole ones, a slow motion shakes
        from PIL import Image, ImageOps
        with Image.open(file) as image:
            planes = ImageOps.exif_transpose(image).convert('RGB').convert('RGB', Movie.colors).split()
        sizes = ((self.width, self.height), *[((self.width + 1) // 2, (self.height + 1) // 2)] * 2)
        first, last = motion

        def frame(i:int)->bytes:
            share = i / max(1, frames - 1)
            left, top, w, h = (a + (b - a) * share for a, b in zip(first, last))
            box = (left, top, min(left + w, planes[0].width), min(top + h, planes[0].height))
            return b''.join(plane.resize(size, Image.Resampling.BICUBIC, box=box).tobytes() for plane, size in zip(planes, sizes))

        cmd = Movie._ffmpeg('-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{self.width}x{self.height}', '-r', str(movie_fps), '-i', '-', *Movie._output(frames, [], fades), f'{path}.tmp')
        process = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        workers = min(8, os.cpu_count() or 1)
        try:
            with ThreadPoolExecutor(workers) as pool:
                waiting, i = deque(), 0
                while i < frames or waiting:
                    while i < frames and len(waiting) < workers * 3:
                        waiting.append(pool.submit(frame, i))
                        i += 1
                    if self.is_cancelled():
                        raise MovieCancelled()
                    process.stdin.write(waiting.popleft().result())
                    on_frame(i - len(waiting))
        except BrokenPipeError:
            # ffmpeg stopped, its message says why
            pass
        except BaseException:
            process.kill()
            process.wait()
            if os.path.isfile(f'{path}.tmp'):
                os.remove(f'{path}.tmp')
            raise
        try:
            error = self._run(process)
            if error:
                error = legends['error_movie'].format(error=error)
                raise RuntimeError(error)
            os.replace(f'{path}.tmp', path)
        finally:
            if os.path.isfile(f'{path}.tmp'):
                os.remove(f'{path}.tmp')

    # ---------------------------------------------------------------------
    # subtitles
    # ---------------------------------------------------------------------
    @staticmethod
    def _width(text:str)->int:
        return sum(2 if unicodedata.east_asian_width(c) in 'WF' else 1 for c in text)

    @staticmethod
    def _cut(text:str, limit:int)->int:
        # where to cut a text over limit: near its middle, at best after a punctuation, else at a space, else anywhere
        total, done, found = Movie._width(text), 0, []
        for i, c in enumerate(text[:-1]):
            done += Movie._width(c)
            if done > limit or total - done < min(8, total // 4):
                break
            is_space = text[i + 1].isspace()
            rank = 0 if is_space and c in '.!?…;:,)»”' or c in '。！？、，；：」』' else 1 if is_space else 2
            # an unspaced script has no better place, a word of the others is not cut
            if rank < 2 or unicodedata.east_asian_width(c) in 'WF' or not any(space.isspace() for space in text):
                # two parts when two are enough
                is_long = total - done > limit and total <= limit * 2
                found.append((is_long, rank * total * 0.2 + abs(total / 2 - done), i + 1))
        return min(found)[2] if found else next((i for i, c in enumerate(text) if c.isspace() and i), len(text))

    @staticmethod
    def lines(cues:list)->list:
        # the subtitles of the movie: a sentence of an audiobook covers the picture, cut in parts of two lines, each one on screen
        # for its share of the letters
        def parts(text:str, limit:int)->list:
            if Movie._width(text) <= limit:
                return [text]
            at = Movie._cut(text, limit)
            before, after = text[:at].strip(), text[at:].strip()
            return [*parts(before, limit), *parts(after, limit)] if before and after else [text]

        lines = []
        for cue in cues:
            if not any(c.isalnum() for c in cue['text']):
                continue
            pieces = parts(cue['text'], movie_subtitle_line * 2 - 4)
            letters = [max(1, Movie._width(piece)) for piece in pieces]
            start = cue['start']
            for piece, count in zip(pieces, letters):
                end = start + (cue['end'] - cue['start']) * count / sum(letters)
                lines.append({"start": start, "end": end, "text": '\n'.join(parts(piece, movie_subtitle_line))})
                start = end
        return lines

    @staticmethod
    def write_vtt(lines:list, path:str)->None:
        def stamp(seconds:float)->str:
            ms = round(seconds * 1000)
            return f'{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d}.{ms % 1000:03d}'

        with open(path, 'w', encoding='utf-8') as f:
            f.write('WEBVTT\n\n')
            # & and < would start an entity or a tag
            f.write('\n'.join(f"{stamp(line['start'])} --> {stamp(line['end'])}\n{line['text'].replace('&', '&amp;').replace('<', '&lt;')}\n" for line in lines))

    # ---------------------------------------------------------------------
    # movie
    # ---------------------------------------------------------------------
    def make(self, audio:str, shots:list, cues:list, file:str, on_step:Callable[[float, str], None], metadata:Optional[str]=None, cover:Optional[str]=None, language:str='und', shortest:float=movie_shot_min, animate:Optional[Callable[[list, list, Callable], list]]=None, sound:Optional[Callable[[list, Callable], Optional[str]]]=None)->int:
        # shots: the ones of choose(), cues: the ones of cues(), metadata: the title and the chapters in ffmpeg's format. animate:
        # Motion.clips(clips, files, on_step), nothing by default. sound: Soundtrack.make(audio, clips, cues, on_step), the audio alone
        # by default. Writes file and its subtitles, returns the number of clips made, the others were there. Raises ValueError
        # without any picture
        total = Movie.seconds(audio)
        if not shots or total <= 0:
            error = legends['error_movie_no_shot']
            raise ValueError(error)
        clips = self.choose(shots, max(total, shots[-1]['end']), shortest)
        files = self.files(clips, cover)
        os.makedirs(self.folder, exist_ok=True)
        # nearly all the time of the movie is there, when there are some to make
        share_of = {"animate": 0.0}
        # where the clips end
        top = 0.97 if sound is None else 0.85

        def on_animate(share:float, desc:str)->None:
            share_of['animate'] = top - 0.02
            on_step(share * share_of['animate'], desc)

        videos = animate(clips, files, on_animate) if animate is not None else [None] * len(clips)
        todo, listed = [], []
        for clip, picture, video in zip(clips, files, videos):
            name, *how = self._clip(clip, picture, video)
            path = os.path.join(self.folder, name)
            listed.append((name, clip['end'] - clip['start']))
            if name not in self.clips and not os.path.isfile(path):
                todo.append((path, picture, *how))
            self.clips.add(name)
        frames = sum(clip[2] for clip in todo)
        done, begin = 0, time.monotonic()
        for number, (path, picture, count, motion, fades) in enumerate(todo, 1):
            def on_frame(i:int, number:int=number, done:int=done)->None:
                if i % movie_fps and i != count:
                    return
                share = (done + i) / frames
                seconds = time.monotonic() - begin
                left = f" ({Pictures.duration(seconds / share - seconds)})" if seconds > 20 else ''
                on_step(share_of['animate'] + share * (top - share_of['animate']), legends['msg_movie_clip'].format(idx=number, total=len(todo)) + left)

            if isinstance(motion, dict):
                self._fit(path, motion, count, fades)
                on_frame(count)
            else:
                self._draw(path, picture, count, motion, fades, on_frame)
            done += count
        mixed = sound(clips, lambda share: on_step(top + share * (0.97 - top), legends['msg_movie_sound'])) if sound is not None else None
        on_step(0.97, legends['msg_movie_joining'])
        try:
            self._join(mixed or audio, listed, Movie.lines(cues), file, metadata, cover, language)
        finally:
            if mixed:
                os.remove(mixed)
        return len(todo)

    def _join(self, audio:str, clips:list, lines:list, file:str, metadata:Optional[str], cover:Optional[str], language:str)->None:
        # the duration of each clip is the one of its words, not the one of its frames: a picture never drifts from the audio
        clips_file = os.path.join(self.folder, 'clips.txt')
        with open(clips_file, 'w', encoding='utf-8') as f:
            f.write('ffconcat version 1.0\n' + ''.join(f'file {name}\nduration {seconds:.6f}\n' for name, seconds in clips))
        subtitles = Movie.subtitles(file)
        Movie.write_vtt(lines, subtitles)
        cmd = Movie._ffmpeg('-f', 'concat', '-safe', '0', '-i', clips_file, '-i', audio, '-i', subtitles)
        # the chapters of metadata, not the ones of the audio
        maps = ['-map', '0:v:0', '-map', '1:a:0', '-map', '2:s:0', *([] if metadata and os.path.isfile(metadata) else ['-map_chapters', '-1'])]
        inputs = 3
        for path, args in ((metadata, ['-f', 'ffmetadata']), (cover, [])):
            if path and os.path.isfile(path):
                cmd += [*args, '-i', path]
                maps += ['-map_metadata', str(inputs), '-map_chapters', str(inputs)] if path == metadata else ['-map', f'{inputs}:v:0', '-c:v:1', 'mjpeg', '-disposition:v:1', 'attached_pic']
                inputs += 1
        # aac as it is, the only one every player reads in an mp4
        codec = ['copy'] if Movie._probe(audio, 'stream=codec_name', 'a:0') == 'aac' else ['aac', '-b:a', '192k']
        cmd += [*maps, '-c:v:0', 'copy', '-c:a', *codec, '-c:s', 'mov_text', '-metadata:s:a:0', f'language={language}', '-metadata:s:s:0', f'language={language}', '-movflags', '+faststart', '-f', 'mp4', f'{file}.tmp']
        try:
            error = self._run(subprocess.Popen(cmd, stdin=subprocess.DEVNULL, stderr=subprocess.PIPE))
            if error:
                error = legends['error_movie'].format(error=error)
                raise RuntimeError(error)
            Movie._retry(os.replace, f'{file}.tmp', file)
        finally:
            if os.path.isfile(f'{file}.tmp'):
                os.remove(f'{file}.tmp')

    def clean(self)->None:
        # the clips of a former version of the movie
        for name in os.listdir(self.folder) if os.path.isdir(self.folder) else []:
            if name.endswith(('.mp4', '.mp4.tmp')) and name not in self.clips:
                os.remove(os.path.join(self.folder, name))
