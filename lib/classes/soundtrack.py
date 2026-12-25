import math, os, subprocess
import regex as re

from typing import Any, Callable, Optional
from lib.classes.movie import Movie, MovieCancelled
from lib.classes.sounds import Sounds
from lib.conf_sound import (
    sound_loudness, sound_levels, sound_ramps, sound_speech_gap, sound_fades, sound_crossfades, music_turns, soundtrack_rate, soundtrack_bitrate
)
from lib.lang import legends

class Soundtrack:
    # The sound of the movie: the audiobook, and under it the music and the ambience of each scene, going round as long as it lasts.
    # They go down before a voice and come back after it, from the times of the sentences: a compressor would follow each word. The
    # audiobook stays as it is, and nothing is added where it has a music of its own (its interludes)
    block = soundtrack_rate * 10
    # the volume is worked out this many times per second
    steps = 50

    def __init__(self, path:Callable[[str], Optional[str]], folder:str, is_cancelled:Optional[Callable[[], bool]]=None)->None:
        # path: Sounds.path()
        self.path = path
        self.folder = folder
        self.is_cancelled = is_cancelled or (lambda: False)
        # {file: its samples}, the last ones used
        self.takes = {}

    # ---------------------------------------------------------------------
    # when
    # ---------------------------------------------------------------------
    @staticmethod
    def interludes(vtt:str)->list:
        # [(start, end)] of the music between the chapters, in the subtitles of an audiobook
        with open(vtt, 'r', encoding='utf-8-sig', errors='replace') as f:
            text = f.read().replace('\r\n', '\n')
        stamp = lambda value: sum(float(part) * 60 ** i for i, part in enumerate(reversed(value.replace(',', '.').split(':'))))
        return [(stamp(match[1]), stamp(match[2])) for match in re.finditer(r'^interlude \d+\n(\S+) --> (\S+)', text, flags=re.MULTILINE)]

    def spans(self, clips:list, kind:str, silent:list)->list:
        # [{"file", "volume", "start", "end"}] of a kind, from the clips of Movie.choose(). Two scenes in a row with the same one: it
        # goes on. silent: [(start, end)] without any
        spans = []
        for clip in clips:
            sound = clip['scene'].get('sounds', {}).get(kind)
            file = self.path(sound['file']) if sound else None
            if file is None or clip['end'] <= clip['start']:
                continue
            last = spans[-1] if spans else None
            if last is not None and (last['file'], last['volume']) == (file, sound['volume']) and clip['start'] - last['end'] < 0.01:
                last['end'] = clip['end']
            else:
                spans.append({"file": file, "volume": sound['volume'], "start": clip['start'], "end": clip['end']})
        for start, end in silent:
            cut = []
            for span in spans:
                parts = [(span['start'], min(span['end'], start)), (max(span['start'], end), span['end'])]
                cut += [{**span, "start": a, "end": b} for a, b in parts if b > a]
            spans = cut
        # nothing is heard of a second of it between two fades
        return [span for span in spans if span['end'] - span['start'] >= sound_fades[kind]]

    @staticmethod
    def turns(kind:str, seconds:float, loop:float)->list:
        # when a sound plays in a span of this length: [(start, end)] from its beginning. A music never stops in the middle of itself
        if kind != 'music':
            return [(0.0, seconds)]
        playing, rest = max(1, math.ceil(music_turns[0] / loop)) * loop, music_turns[1]
        turns, start = [], 0.0
        while start < seconds:
            end = start + playing
            # not a few seconds more after the last rest
            if end + rest + loop / 2 >= seconds:
                end = seconds if end >= seconds or seconds - end <= rest else end
                turns.append((start, end))
                break
            turns.append((start, end))
            start = end + rest
        return turns

    def gains(self, kind:str, start:float, end:float, volume:float, loudness:float, speeches:list)->Any:
        # the volume of a sound from start to end, each 1 / steps second: its fades, and lower under the voices. speeches: merged
        import numpy as np
        times = start + np.arange(math.ceil((end - start) * Soundtrack.steps) + 1) / Soundtrack.steps
        alone, under = sound_levels[kind]
        down, up = sound_ramps
        points, levels = [-1e9], [alone]
        for a, b in speeches:
            if b + up < start or a - down > end:
                continue
            points += [a - down, a, b, b + up]
            levels += [alone, under, under, alone]
        level = np.interp(times, points, levels)
        fade = min(sound_fades[kind], (end - start) / 2)
        edges = np.clip(np.minimum(times - start, end - times) / fade, 0.0, 1.0)
        return (np.sin(edges * math.pi / 2) * 10 ** ((loudness + level - sound_loudness) / 20) * volume / 100).astype('float32')

    @staticmethod
    def speeches(cues:list)->list:
        # [(start, end)] of the voices, a short silence between two sentences counts as one
        speeches = []
        for cue in cues:
            if not any(c.isalnum() for c in cue['text']):
                continue
            if speeches and cue['start'] - speeches[-1][1] < sound_speech_gap:
                speeches[-1][1] = max(speeches[-1][1], cue['end'])
            else:
                speeches.append([cue['start'], cue['end']])
        return speeches

    # ---------------------------------------------------------------------
    # what
    # ---------------------------------------------------------------------
    def take(self, file:str, kind:str)->tuple:
        # (its samples, its beginning when it goes round): the end is on the beginning, one fades out as the other fades in
        import numpy as np
        if file not in self.takes:
            for old in list(self.takes)[:-2]:
                del self.takes[old]
            cmd = Movie._ffmpeg('-i', file, '-map', '0:a:0', '-af', self._stereo(file), '-ar', str(soundtrack_rate), '-f', 's16le', '-')
            result = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True)
            samples = np.frombuffer(result.stdout[:len(result.stdout) // 4 * 4], dtype='<i2').reshape(-1, 2)
            if result.returncode != 0 or not len(samples):
                error = legends['error_sound_file'].format(file=os.path.basename(file), error=result.stderr.decode('utf-8', errors='replace').strip()[-400:])
                raise RuntimeError(error)
            count = min(round(sound_crossfades[kind] * soundtrack_rate), len(samples) // 3)
            share = np.linspace(0, math.pi / 2, count, dtype='float32')[:, None]
            again = np.clip(samples[:count] * np.sin(share) + samples[len(samples) - count:] * np.cos(share), -32768, 32767).astype('<i2')
            self.takes[file] = (samples, again)
        return self.takes[file]

    @staticmethod
    def _stereo(file:str)->str:
        # a mono one as loud on both sides, ffmpeg would make it lower
        return 'pan=stereo|c0=c0|c1=c0' if Movie._probe(file, 'stream=channels', 'a:0') == '1' else 'aformat=channel_layouts=stereo'

    def plan(self, clips:list, cues:list, silent:list, loudness:float)->list:
        # what plays when, in samples: [{"kind", "file", "start", "end", "gains"}]
        speeches = self.speeches(cues)
        plan = []
        for kind in sound_levels:
            for span in self.spans(clips, kind, silent):
                samples, again = self.take(span['file'], kind)
                for start, end in self.turns(kind, span['end'] - span['start'], (len(samples) - len(again)) / soundtrack_rate):
                    start, end = span['start'] + start, span['start'] + end
                    plan.append({
                        "kind": kind, "file": span['file'], "start": round(start * soundtrack_rate), "end": round(end * soundtrack_rate),
                        "gains": self.gains(kind, start, end, span['volume'], loudness, speeches)
                    })
        return sorted(plan, key=lambda item: item['start'])

    def mix(self, playing:list, start:int, count:int)->Any:
        # the sounds of a plan from the sample start, without the voices
        import numpy as np
        bed = np.zeros((count, 2), dtype='float32')
        for item in playing:
            a, b = max(start, item['start']), min(start + count, item['end'])
            if a >= b:
                continue
            samples, again = self.take(item['file'], item['kind'])
            at = np.arange(a - item['start'], b - item['start'])
            loop = len(samples) - len(again)
            places = at % loop
            sound = samples[places]
            is_again = (at >= loop) & (places < len(again))
            sound[is_again] = again[places[is_again]]
            gains = np.interp(at / soundtrack_rate, np.arange(len(item['gains'])) / Soundtrack.steps, item['gains']).astype('float32')
            bed[a - start:b - start] += sound / 32768 * gains[:, None]
        return bed

    def make(self, audio:str, clips:list, cues:list, on_step:Callable[[float], None])->Optional[str]:
        # the file of the sound of the movie, to delete once it is in it. None when no scene has any: the audiobook alone
        vtt = f'{os.path.splitext(audio)[0]}.vtt'
        silent = self.interludes(vtt) if os.path.isfile(vtt) else []
        loudness = Sounds.loudness(audio, cues[0]['start'] if cues else 0.0)
        plan = self.plan(clips, cues, silent, loudness if loudness is not None else sound_loudness)
        if not plan:
            return None
        total = math.ceil(max(clips[-1]['end'], Movie.seconds(audio)) * soundtrack_rate)
        os.makedirs(self.folder, exist_ok=True)
        file = os.path.join(self.folder, 'soundtrack.m4a')
        filters = f'[0:a:0]{self._stereo(audio)},aresample={soundtrack_rate}[voices];[voices][1:a]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=disabled[out]'
        cmd = Movie._ffmpeg(
            '-i', audio, '-f', 'f32le', '-ar', str(soundtrack_rate), '-ac', '2', '-i', '-', '-filter_complex', filters, '-map', '[out]', '-map_metadata', '-1', '-map_chapters', '-1',
            '-c:a', 'aac', '-b:a', soundtrack_bitrate, '-f', 'mp4', f'{file}.tmp'
        )
        process = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
        try:
            playing = []
            for start in range(0, total, Soundtrack.block):
                if self.is_cancelled():
                    raise MovieCancelled()
                count = min(Soundtrack.block, total - start)
                while plan and plan[0]['start'] < start + count:
                    playing.append(plan.pop(0))
                playing = [item for item in playing if item['end'] > start]
                process.stdin.write(self.mix(playing, start, count).astype('<f4').tobytes())
                on_step((start + count) / total)
        except BrokenPipeError:
            # the audiobook ends before, or ffmpeg says why
            pass
        except BaseException:
            process.kill()
            process.wait()
            self.remove(f'{file}.tmp')
            raise
        _, stderr = process.communicate()
        if process.returncode != 0:
            self.remove(f'{file}.tmp')
            error = legends['error_movie'].format(error=stderr.decode('utf-8', errors='replace').strip()[-600:])
            raise RuntimeError(error)
        os.replace(f'{file}.tmp', file)
        self.takes.clear()
        return file

    @staticmethod
    def remove(file:Optional[str])->None:
        if file and os.path.isfile(file):
            os.remove(file)
