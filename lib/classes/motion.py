import os, json, time, wave, shutil, hashlib, subprocess
import regex as re

from typing import Any, Callable, Optional
from lib.classes.image_engine import ImageCancelled, ImageMemory
from lib.classes.motion_engine import MotionEngine
from lib.classes.movie import Movie, MovieCancelled
from lib.classes.pictures import Pictures
from lib.conf_models import SML_TAG_PATTERN, SML_PROMPT_PATTERN
from lib.conf_motion import motion_models, motion_audio_rate, motion_batch, motion_encoding
from lib.conf_movie import movie_fps
from lib.lang import legends

class Motion:
    # The clips of the shots that move, for Movie.make(): a picture set in motion by a video model, its speaker by its own voice.
    # They take minutes each, so they stay beside the pictures of the storyboard and are named after all that made them: a
    # corrected sentence only makes the clip of its shot again. The ones that cannot be made stay pictures
    def __init__(self, pictures:Pictures, work_dir:str, get_engine:Callable[[str], MotionEngine], is_cancelled:Callable[[], bool], warn:Callable[[str], None])->None:
        # get_engine: the one of a key of motion_models, not started yet. work_dir: for the files of a clip being made
        self.pictures = pictures
        self.work_dir = work_dir
        self.get_engine = get_engine
        self.is_cancelled = is_cancelled
        self.warn = warn
        self.made = 0
        self.failed = 0
        # the models that do not run here
        self.lost = set()

    # ---------------------------------------------------------------------
    # voices
    # ---------------------------------------------------------------------
    @staticmethod
    def _sound(file:str)->Any:
        # as the model listens to it
        import numpy as np
        cmd = Movie._ffmpeg('-i', file, '-vn', '-ac', '1', '-ar', str(motion_audio_rate), '-f', 's16le', '-')
        result = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True)
        if result.returncode != 0:
            raise RuntimeError(result.stderr.decode('utf-8', errors='replace').strip()[-300:])
        return np.frombuffer(result.stdout, dtype='<i2')

    @staticmethod
    def _marks(file:str)->list:
        # the seconds of its voice tags (TTSUtils.audio_save()), [] in the file of a former version
        import soundfile as sf
        try:
            with sf.SoundFile(file) as f:
                return [mark / f.samplerate for mark in json.loads(f.comment or '{}').get('voice_marks', [])]
        except (RuntimeError, ValueError, AttributeError):
            return []

    @staticmethod
    def speaking(sentence:str, spoken:list, marks:list, sound:Any)->list:
        # when the character speaks in the audio of a sentence, [(start, end)] in samples of sound. spoken: its parts of the
        # letters (Scenes.spoken()). "No room!" said Alice: the lips stop where the narrator goes on. That is where the voice
        # changes, else about there, in the longest silence around
        import numpy as np
        if spoken and SML_PROMPT_PATTERN.search(sentence):
            # the narrator is not read: nobody else is heard
            return [(0, len(sound))]
        letters = lambda text: len(re.findall(r'[\p{L}\p{M}\p{N}]', SML_TAG_PATTERN.sub('', text)))
        total = letters(sentence)
        borders = [letters(sentence[:m.start()]) / total for m in SML_TAG_PATTERN.finditer(sentence) if m.group('tag') == 'voice'] if total else []
        length = len(sound)
        found = []
        if borders and len(borders) == len(marks):
            # who says the most of each part says all of it, with its punctuation and its silences
            shares, times = [0.0, *borders, 1.0], [0, *(min(length, round(mark * motion_audio_rate)) for mark in marks), length]
            for i in range(len(times) - 1):
                share = shares[i + 1] - shares[i]
                said = sum(max(0.0, min(end, shares[i + 1]) - max(start, shares[i])) for start, end in spoken)
                if share > 0 and said > share / 2:
                    found.append((times[i], times[i + 1]))
        else:
            step = motion_audio_rate // 50
            loud = np.abs(sound[:length // step * step].astype('int32')).reshape(-1, step).max(axis=1) if length >= step else np.zeros(0)
            is_silent = loud < max(200, loud.max(initial=0) * 0.03)

            def border(share:float)->int:
                # the middle of the longest silence near it
                if share <= 0 or share >= 1:
                    return 0 if share <= 0 else length
                around = len(is_silent) * 0.15
                best, start = (0, round(share * length)), None
                for i in range(len(is_silent) + 1):
                    if i < len(is_silent) and is_silent[i]:
                        start = i if start is None else start
                    elif start is not None:
                        middle = (start + i) / 2
                        if abs(middle - share * len(is_silent)) <= around and i - start > best[0]:
                            best = (i - start, round(middle * step))
                        start = None
                return best[1]

            found = [(border(start), border(end)) for start, end in spoken]
        joined = []
        for start, end in found:
            if joined and start <= joined[-1][1]:
                joined[-1] = (joined[-1][0], max(end, joined[-1][1]))
            elif end > start:
                joined.append((start, end))
        return joined

    def voice(self, clip:dict, sentences:list)->Any:
        # what the character of a clip says in it, silence while anybody else speaks. None when it says nothing
        import numpy as np
        speaker = clip['shot']['speaker']
        shots = {shot['id'] for shot in (clip['shot'], *clip['others']) if shot['speaker'] == speaker}
        heard = [sentence for sentence in sentences if clip['start'] - 0.02 <= sentence['start'] < clip['end'] - 0.02]
        if not any(sentence['spoken'] and sentence['shot'] in shots for sentence in heard):
            return None
        # from the files of the sentences: the audiobook has the music too. Its times are rounded to the millisecond, never the
        # same after a correction elsewhere: only the first one is taken from there, to the frame
        parts = [np.zeros(round(round(max(0.0, heard[0]['start'] - clip['start']) * movie_fps) / movie_fps * motion_audio_rate), dtype='<i2')]
        for sentence in heard:
            sound = Motion._sound(sentence['file'])
            silent = np.zeros_like(sound)
            if sentence['shot'] in shots:
                for start, end in Motion.speaking(sentence['text'], sentence['spoken'], Motion._marks(sentence['file']), sound):
                    silent[start:end] = sound[start:end]
            parts.append(silent)
        voice = np.concatenate(parts)
        return voice if voice.any() else None

    # ---------------------------------------------------------------------
    # clips
    # ---------------------------------------------------------------------
    @staticmethod
    def longest(model:str)->int:
        # frames of a clip, a longer shot stays on its last one
        cfg = motion_models[model]
        return cfg['parts_max'] * (cfg['frames'] - 1) + 1

    def _name(self, model:str, shot:dict, picture:str, voice:Any)->str:
        cfg = motion_models[model]
        name = os.path.basename(picture)
        if not Pictures.drawn.fullmatch(name):
            # a file of the user may change under the same name
            with open(picture, 'rb') as f:
                name = hashlib.sha256(f.read()).hexdigest()
        parts = [cfg['repo'], cfg['revision'], cfg['steps'], cfg['width'], cfg['height'], name, shot['motion']['prompt'], shot['motion']['seed'], hashlib.sha256(voice.tobytes()).hexdigest() if voice is not None else '']
        return f"motion_{hashlib.sha256(json.dumps(parts).encode('utf-8')).hexdigest()[:16]}"

    def _made(self, name:str, frames:int)->Optional[dict]:
        # a former clip with enough frames, a few less are not seen: its last one stays
        files = [(int(match[1]), file) for file in os.listdir(self.pictures.folder) if (match := re.fullmatch(rf'{name}_(\d+)\.mp4', file))]
        long_enough = [item for item in files if item[0] >= frames - movie_fps // 5]
        if not long_enough:
            return None
        count, file = min(long_enough)
        return {"file": os.path.join(self.pictures.folder, file), "frames": count}

    def clips(self, clips:list, files:list, sentences:list, on_step:Callable[[float, str], None])->list:
        # the clip of each one of Movie.choose(), {"file", "frames"}, None for the ones that stay a picture. files: their pictures.
        # sentences: [{"start", "file", "text", "shot", "spoken"}] of the audiobook, shot: its id
        found = [None] * len(clips)
        todo = {}
        for i, (clip, picture) in enumerate(zip(clips, files)):
            shot = clip['shot']
            model = shot['motion']['mode'] if shot is not None and shot.get('motion') else 'still'
            if model == 'moves':
                # none in the shots of a movie made before there was a choice
                model = shot['motion'].get('model', model)
            # the picture of another shot, or of the place, is not what the prompt tells
            if model not in motion_models or model in self.lost or not shot.get('picture') or self.pictures.path(shot['picture']['file']) != picture:
                continue
            voice = self.voice(clip, sentences) if model == 'speaks' else None
            if model == 'speaks' and voice is None:
                continue
            frames = min(Motion.longest(model), max(1, round((clip['end'] - clip['start']) * movie_fps)))
            name = self._name(model, shot, picture, voice)
            found[i] = self._made(name, frames)
            if found[i] is None:
                # up to half a second more: a sentence read again is never as long as before
                todo.setdefault(model, []).append({"idx": i, "name": name, "frames": min(Motion.longest(model), -(-frames // 12) * 12 + 1), "voice": voice, "picture": picture, "prompt": shot['motion']['prompt'], "seed": shot['motion']['seed']})
        total = sum(sum(item['frames'] for item in items) for items in todo.values())
        done, begin = 0, time.monotonic()
        number, count = 0, sum(len(items) for items in todo.values())
        # the frames of each model take their own time: what is left goes by the one at work
        for model, items in todo.items():
            engine = self.get_engine(model)
            work_dir = os.path.join(self.work_dir, 'motion')
            os.makedirs(work_dir, exist_ok=True)
            model_begin, model_done, model_failed = None, 0, 0
            try:
                for i, item in enumerate(items):
                    number += 1
                    desc = legends['msg_motion_clip'].format(idx=number, total=count)
                    on_step(done / total, desc)
                    item['audio'] = ''
                    if engine.worker is None:
                        engine.start()
                    if i % motion_batch == 0:
                        for other in items[i:i + motion_batch]:
                            other['audio'] = self._write_voice(other, work_dir)
                        engine.encode([{"prompt": other['prompt'], "audio": other['audio']} for other in items[i:i + motion_batch]])
                        model_begin = model_begin or time.monotonic()
                    item['audio'] = self._write_voice(item, work_dir)

                    def on_progress(share:float, item:dict=item, desc:str=desc, done:int=done)->None:
                        spent = model_done + share * item['frames']
                        seconds = time.monotonic() - model_begin
                        left = f" ({Pictures.duration(seconds / spent * (total - done - share * item['frames']))})" if spent and seconds > 20 else ''
                        on_step((done + share * item['frames']) / total, desc + left)

                    raw = os.path.join(work_dir, f"{item['name']}.rgb")
                    try:
                        made = engine.animate(item['prompt'], item['audio'], item['picture'], item['frames'], raw, item['seed'], on_progress)
                        found[item['idx']] = self._keep(raw, item['name'], made)
                        self.made += 1
                    except ValueError as e:
                        model_failed += 1
                        print(f"Motion.clips(): {item['name']}: {e}")
                        if model_failed > 2 and all(found[other['idx']] is None for other in items):
                            raise RuntimeError(str(e)) from e
                    done += item['frames']
                    model_done += item['frames']
                self.failed += model_failed
            except ImageCancelled as e:
                raise MovieCancelled() from e
            except (ImageMemory, RuntimeError, ValueError, OSError) as e:
                # no memory for it, no network to download it...: the movie is made all the same
                self.lost.add(model)
                left = sum(1 for item in items if found[item['idx']] is None)
                self.warn(legends['msg_motion_lost'].format(error=e, count=left))
                done += sum(item['frames'] for item in items) - model_done
                number += len(items) - i - 1
            finally:
                engine.unload()
                shutil.rmtree(work_dir, ignore_errors=True)
        return found

    @staticmethod
    def _write_voice(item:dict, folder:str)->str:
        # as long as the clip, with the silence after the last word
        if item['voice'] is None:
            return ''
        path = os.path.join(folder, f"{item['name']}.wav")
        if not os.path.isfile(path):
            length = round(item['frames'] / movie_fps * motion_audio_rate) * 2
            with wave.open(path, 'wb') as f:
                f.setnchannels(1)
                f.setsampwidth(2)
                f.setframerate(motion_audio_rate)
                f.writeframes(item['voice'].tobytes()[:length].ljust(length, b'\0'))
        return path

    def _keep(self, raw:str, name:str, made:dict)->dict:
        # the frames of the worker in a video beside the pictures
        path = os.path.join(self.pictures.folder, f"{name}_{made['frames']}.mp4")
        encoder = Movie.find_encoder()
        cmd = Movie._ffmpeg(
            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f"{made['width']}x{made['height']}", '-r', str(movie_fps), '-i', raw, '-vf', 'scale=out_color_matrix=bt709:out_range=tv',
            '-c:v', encoder, *motion_encoding[encoder], '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-f', 'mp4', f'{path}.tmp'
        )
        try:
            result = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding='utf-8', errors='replace')
            if result.returncode != 0:
                error = legends['error_movie'].format(error=result.stderr.strip()[-300:])
                raise RuntimeError(error)
            os.replace(f'{path}.tmp', path)
        finally:
            for file in (raw, f'{path}.tmp'):
                if os.path.isfile(file):
                    os.remove(file)
        return {"file": path, "frames": made['frames']}
