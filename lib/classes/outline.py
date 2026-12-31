import hashlib
import regex as re

from typing import Callable, Optional
from lib.classes.llm_engine import LLMEngine, LLMTruncated
from lib.classes.scenes import Scenes
from lib.classes.story import Story, AnswerCache
from lib.conf_llm import (
    story_weights, story_shot_silence, story_outline_batch, story_outline_steps, story_outline_share, story_outline_least, story_outline_half,
    story_passage_longest, story_passage_unmarked, story_cut_least, story_somebody, story_somebody_name, story_words_schema, story_grades
)
from lib.lang import legends

class Outline:
    # What the movie has of a Story whose scenes are found: "movie_length" minutes of it. A producer does not film all of a novel: the LLM
    # tells what the story loses without each scene (weigh()), the scenes that weigh least go first, others are shortened (fit()), and the LLM
    # tells which of their passages can go (shorten()). The words stay the ones of the ebook, and all of them stay in the file: the user
    # keeps, shortens or leaves out any scene, "outline_locked" tells it is not to be changed
    def __init__(self, story:Story, chapters:list, cache_path:str='')->None:
        # chapters: the ones in the movie
        self.story = story
        self.cache_path = cache_path
        self.scenes = [scene for scene in story.data['scenes'] if scene['chapter'] in chapters]

    # ---------------------------------------------------------------------
    # how long
    # ---------------------------------------------------------------------
    def _length(self, shot:dict)->float:
        silence = self.story.silence(shot)
        return Scenes.seconds(' '.join(shot['sentences'])) + story_shot_silence if silence is None else silence

    def seconds(self, scene:dict, is_whole:bool=False)->float:
        # how long a scene is in the movie, about, or all of it
        whole = sum(self._length(shot) for shot in scene['shots'])
        if is_whole:
            return whole
        # nobody chose yet what goes
        return whole * story_outline_half if Outline._is_uncut(scene) else sum(self._length(shot) for shot in Story.shown(scene))

    def total(self, is_whole:bool=False)->float:
        return sum(self.seconds(scene, is_whole) for scene in self.scenes)

    @staticmethod
    def duration(seconds:float)->str:
        # an estimate: no seconds in a long one
        seconds = round(seconds)
        minutes = round(seconds / 60)
        if seconds < 60:
            return legends['outline_seconds'].format(seconds=seconds)
        if seconds < 600:
            return legends['outline_minutes_seconds'].format(minutes=seconds // 60, seconds=seconds % 60)
        return legends['outline_hours'].format(hours=minutes // 60, minutes=minutes % 60) if minutes >= 60 else legends['outline_minutes'].format(minutes=minutes)

    # ---------------------------------------------------------------------
    # what stays
    # ---------------------------------------------------------------------
    @staticmethod
    def _is_uncut(scene:dict)->bool:
        # to shorten, and all of its shots are there
        return scene['outline'] == 'shorten' and all(shot.get('keep', True) for shot in scene['shots'])

    @staticmethod
    def pick(scene:dict, ids:list)->None:
        # the shots the user wants of a scene
        Story.pick(scene, ids)
        scene['outline_locked'] = True

    def accept(self)->None:
        # as it is now, until the movie has another length
        for scene in self.scenes:
            scene['fitted'] = self.story.data['movie_length']

    def forget(self)->None:
        # the next fit() starts again from what the scenes weigh now
        for scene in self.scenes:
            scene.pop('fitted', None)

    def fit(self)->None:
        # the scenes the user did not choose, for the length of the movie. They stay when they were made for this length, whatever the user
        # corrected since
        if all(scene.get('fitted') == self.story.data['movie_length'] for scene in self.scenes):
            return
        for scene_id, share in self._shares().items():
            scene = next(scene for scene in self.scenes if scene['id'] == scene_id)
            Outline._share(scene, share)
        self.accept()

    @staticmethod
    def _share(scene:dict, share:float)->None:
        Story.pick(scene, [shot['id'] for shot in scene['shots']])
        scene['outline'] = Outline._choice(share)

    @staticmethod
    def _choice(share:float)->str:
        return 'keep' if share == 1 else 'shorten' if share else 'leave_out'

    def auto(self, scene:dict)->str:
        # what a scene is, or would be, when the user does not choose: one of story_outlines
        return Outline._choice(self._shares(scene)[scene['id']]) if scene['outline_locked'] else scene['outline']

    def let_go(self, scene:dict)->None:
        # the user does not choose for this scene anymore: it is what the length of the movie gives it, the other ones stay as they are
        if scene['outline_locked']:
            share = self._shares(scene)[scene['id']]
            scene['outline_locked'] = False
            Outline._share(scene, share)

    def _shares(self, let_go:Optional[dict]=None)->dict:
        # {id of a scene the user did not choose, or of let_go: the share of it that stays}. Steps, from what the movie misses least to what
        # it misses most, until it is short enough
        free = [scene for scene in self.scenes if not scene['outline_locked'] or scene is let_go]
        shares = {scene['id']: 1.0 for scene in free}
        wanted = self.story.data['movie_length'] * 60
        if not wanted:
            return shares
        lengths = {scene['id']: self.seconds(scene, True) for scene in self.scenes}
        excess = sum(lengths[scene['id']] if scene['id'] in shares else self.seconds(scene) for scene in self.scenes) - wanted
        roles = {character['name']: character['role'] for character in self.story.data['characters']}
        # without the main characters first, then the short ones
        some = sorted(free, key=lambda scene: (sum(roles.get(name) == 'main' for name in scene['characters']), lengths[scene['id']]))
        weights = {scene['id']: scene['weight'] or story_weights[1] for scene in free}
        for weight, least in story_outline_steps:
            step = [scene['id'] for scene in some if weights[scene['id']] == weight]
            # a long one is shortened with less harm than two short ones
            for i in step if not least else sorted(step, key=lambda i: -lengths[i]):
                share = shares[i]
                if excess <= 0 or not share or (least and lengths[i] < story_outline_least):
                    continue
                new = max(least, share - excess / lengths[i])
                if new < story_outline_share or lengths[i] * new < story_outline_least / 2:
                    # not enough of it to be understood
                    new = 0.0
                elif new > 0.9:
                    # a few words less are not worth a cut
                    continue
                if new < share:
                    excess -= (share - new) * lengths[i]
                    shares[i] = new
        # a scene that went may be longer than what was needed: the others get it back, what weighs most first
        for i in sorted(shares, key=lambda i: story_weights.index(weights[i])):
            if excess < 0 and 0 < shares[i] < 1:
                new = min(1.0, shares[i] - excess / lengths[i])
                new = 1.0 if new > 0.9 else new
                excess += (new - shares[i]) * lengths[i]
                shares[i] = new
        return shares

    # ---------------------------------------------------------------------
    # what the LLM tells
    # ---------------------------------------------------------------------
    def is_unweighed(self)->bool:
        return any(not scene['weight'] for scene in self.scenes)

    def todo(self)->bool:
        # is there a scene to shorten nobody chose the passages of
        return any(Outline._is_uncut(scene) for scene in self.scenes)

    def _ask(self, llm:LLMEngine, cache:AnswerCache, prompt:str, words:list, count:int, on_progress:Callable[[float], None])->Optional[list]:
        # one of words for each number of the prompt, None when the LLM has no usable answer
        key = hashlib.md5(f"{llm.label}\n{self.story.kind['guide']}{prompt}".encode('utf-8')).hexdigest()
        answer = cache.get(key)
        if answer is None:
            try:
                answer = llm.ask(self.story.prompt('outline_system'), prompt, story_words_schema(words, count), on_progress)
            except (ValueError, LLMTruncated) as e:
                print(f'Outline: {e}')
                return None
            cache.put(key, answer)
        found = [str(answer.get(str(i + 1), '')).strip().lower() for i in range(count)]
        # an external server may not follow the schema
        return [word if word in words else words[1] for word in found]

    def weigh(self, llm:LLMEngine, title:str, language:str, on_step:Callable[[float, str], None], warn:Callable[[str], None])->None:
        # what the story loses without each scene nobody weighed yet
        cache = AnswerCache(self.cache_path)
        # of about the same size, a few scenes alone would all be needed
        count = -(-len(self.scenes) // story_outline_batch)
        size = -(-len(self.scenes) // max(1, count))
        for i, first in enumerate(range(0, len(self.scenes), max(1, size))):
            some = self.scenes[first:first + size]
            if all(scene['weight'] for scene in some):
                continue
            desc = legends['msg_outline_weighing'].format(idx=i + 1, total=count)
            on_step(i / count, desc)
            lines = [f"[{n + 1}] {scene['title'] or scene['place']}: {scene['summary'] or scene['staging'] or ' '.join(scene['shots'][0]['sentences'])[:200]}" for n, scene in enumerate(some)]
            part = f' (part {i + 1} of {count})' if count > 1 else ''
            words = self._ask(llm, cache, self.story.prompt('weights').format(title=f'{title}{part}', scenes='\n'.join(lines)), story_weights, len(some), lambda share: on_step((i + 0.5 * share) / count, desc))
            for scene, word in zip(some, words or [story_weights[1]] * len(some)):
                # no story without its end, a small LLM takes the explanations for something told already
                scene['weight'] = scene['weight'] or (story_weights[0] if scene is self.scenes[-1] and self.story.kind['prompts'] == 'story' else word)

    def shorten(self, llm:LLMEngine, title:str, language:str, on_step:Callable[[float, str], None], warn:Callable[[str], None])->None:
        # the passages that stay of the scenes to shorten
        cache = AnswerCache(self.cache_path)
        shares = self._shares()
        todo = [scene for scene in self.scenes if Outline._is_uncut(scene)]
        total = sum(len(self._passages(scene)) for scene in todo)
        done, graded = 0, []
        for idx, scene in enumerate(todo):
            desc = legends['msg_outline_shortening'].format(idx=idx + 1, total=len(todo), title=scene['title'])
            grades = []
            passages = self._passages(scene)
            for first in range(0, len(passages), story_outline_batch):
                some = passages[first:first + story_outline_batch]
                on_step(done / total, desc)
                lines = [f'[{n + 1}] {Outline._line(shots)}' for n, shots in enumerate(some)]
                prompt = self.story.prompt('passages').format(title=title, scene=', '.join(text for text in (scene['title'], scene['place'], scene['time']) if text), summary=scene['summary'] or '-', count=len(some), passage='\n'.join(lines))
                grades += self._ask(llm, cache, prompt, story_grades, len(some), lambda share: on_step((done + 0.5 * share * len(some)) / total, desc)) or [story_grades[1]] * len(some)
                done += len(some)
            graded.append((scene, passages, grades))
        shares = self._share_out(graded, shares)
        for scene, passages, grades in graded:
            self._choose(scene, passages, grades, shares.get(scene['id'], story_outline_half))

    def _share_out(self, graded:list, shares:dict)->dict:
        # {id: the share that stays} of the scenes _shares() shortens. The ones of one weight are shortened together, as long in all as it
        # tells: the ones full of what is needed keep more. The same share for each would cut what is needed in one and keep what nobody
        # misses in another. graded: [(scene, passages, grades)]
        kept = {}
        for weight in story_weights:
            lengths, left = {}, 0.0
            for scene, passages, grades in graded:
                share = shares.get(scene['id'], 0)
                if (scene['weight'] or story_weights[1]) != weight or not 0 < share < 1:
                    continue
                lengths[scene['id']] = dict.fromkeys(story_grades, 0.0)
                for shots, grade in zip(passages, grades):
                    lengths[scene['id']][grade] += sum(self._length(shot) for shot in shots)
                left += share * sum(lengths[scene['id']].values())
            wholes = {i: sum(length.values()) for i, length in lengths.items()}
            seconds = dict.fromkeys(lengths, 0.0)
            for i, length in lengths.items():
                # some of each first, or it is not understood
                least = story_outline_share * wholes[i]
                for grade in story_grades:
                    part = min(least - seconds[i], length[grade])
                    seconds[i] += part
                    length[grade] -= part
                    left -= part
            for grade in story_grades:
                whole = sum(length[grade] for length in lengths.values())
                part = min(1.0, max(0.0, left) / whole) if whole else 0.0
                for i, length in lengths.items():
                    seconds[i] += part * length[grade]
                left -= part * whole
            kept.update({i: seconds[i] / wholes[i] for i in lengths})
        return kept

    def _passages(self, scene:dict)->list:
        # the shots of a scene that go or stay together, the ones of one sentence: [[shot]]
        passages, before = [], ''
        has_ends = any(Scenes.sentence_end.search(' '.join(shot['sentences']).strip()) for shot in scene['shots'])
        longest = story_passage_longest if has_ends else story_passage_unmarked
        for shot in scene['shots']:
            text = ' '.join(shot['sentences']).strip()
            is_inside = before and (not Scenes.sentence_end.search(before) or re.match(r'\P{L}*\p{Ll}', text))
            if is_inside and 'prompt' not in (shot['kind'], passages[-1][-1]['kind']) and sum(self._length(other) for other in [*passages[-1], shot]) <= longest:
                passages[-1].append(shot)
            else:
                passages.append([shot])
            before = text
        return passages

    @staticmethod
    def _line(shots:list)->str:
        # a passage as the LLM reads it: (Alice) Come in! said Alice.
        texts, speaker = [], ''
        for shot in shots:
            texts.append(f"{'(' + shot['speaker'].replace(story_somebody, story_somebody_name) + ') ' if shot['speaker'] not in ('', speaker) else ''}{' '.join(shot['sentences'])}")
            speaker = shot['speaker']
        return ' '.join(texts)

    def _choose(self, scene:dict, passages:list, grades:list, share:float)->None:
        # the passages that go, the ones the scene misses least first, until this share of it stays. Beside one that goes already rather
        # than alone: a few cuts are followed better than many, but not one so long that the scene loses its thread
        lengths = [sum(self._length(shot) for shot in shots) for shots in passages]
        whole = sum(lengths)
        excess = whole * (1 - share)
        gone = set()

        def hole(i:int)->float:
            first, last = i, i + 1
            while first - 1 in gone:
                first -= 1
            while last in gone:
                last += 1
            return sum(lengths[first:last])

        for grade in reversed(story_grades):
            some = {i for i, word in enumerate(grades) if word == grade}
            # a few seconds are not worth what the scene needs more
            while some and excess > (0 if grade == story_grades[-1] else 0.05 * whole):
                short = {i for i in some if hole(i) <= max(story_outline_least, whole / 4)}
                i = max(short or some, key=lambda i: ((i - 1 in gone) + (i + 1 in gone), lengths[i], i))
                some.discard(i)
                # rather a bit too long than a bit too short
                if lengths[i] > 2 * excess or len(gone) == len(passages) - 1:
                    continue
                gone.add(i)
                excess -= lengths[i]
        gone = {i for i in gone if hole(i) >= story_cut_least}
        if gone:
            Story.pick(scene, [shot['id'] for i, shots in enumerate(passages) if i not in gone for shot in shots])
        else:
            # one sentence, or nothing in it can go
            scene['outline'] = 'keep'
