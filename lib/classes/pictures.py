import os, json, time, zipfile, hashlib
import regex as re

from collections import Counter
from typing import Any, Callable, Optional
from lib.classes.image_engine import ImageCancelled, ImageEngine, ImageMemory
from lib.classes.llm_engine import LLMEngine, LLMTruncated
from lib.classes.story import Story, StoryFiles, sound_fields
from lib.conf_image import (
    image_models, image_model_auto, image_batch, image_styles, image_style_hints, default_image_style, image_framings, image_place_crops, image_face_strengths, image_characters_max, image_llm_batch,
    image_style_prompt, image_characters_prompt, image_places_prompt, image_lights_prompt, image_prompts_prompt, image_style_schema,
    image_look_character_prompt, image_look_place_prompt, image_look_schema
)
from lib.conf_motion import motion_none, motion_prompt, motion_speech_framings
from lib.lang import legends

class Pictures(StoryFiles):
    # The pictures of a Story: a reference of each character and place seen in the movie, then one of each shot, drawn from
    # them. Each one is the "picture" of its character, place or shot: "text" what the image model reads of it, in English,
    # written by the LLM from "source", "seed", "model" and "file". They are drawn in the folder <story file>_pictures and named
    # after all that made them: what is corrected is drawn again, with everything drawn from it, the rest stays. A locked one
    # stays as it is, and so does a file of the user.
    # A chapter may have a style of its own: a character and a place seen there have another picture in it, see in_style()
    # the name of a drawn one, any other name is a file of the user
    drawn = re.compile(r'(?:character|place|shot)_[0-9a-f]{16}\.jpg')

    def __init__(self, story:Story, chapters:list, model:str=image_model_auto, is_gui_process:bool=False, motion:Optional[str]=None)->None:
        # model: the one of ImageEngine, or image_model_auto when nothing is drawn. motion: which shots move, one of movie_motions, None
        # without a movie: see motion_of()
        super().__init__(story, 'pictures', chapters, is_gui_process)
        self.is_auto = model == image_model_auto
        self.model = model
        self.motion = motion
        self.scene_of = {shot['id']: scene for scene in self.scenes for shot in Story.shown(scene)}
        kept = {c['name']: c for c in story.data['characters'] if c['keep']}
        # who and where, the most seen first
        seen = Counter(name for scene in self.scenes for shot in Story.shown(scene) for name in shot['characters'] if name in kept)
        places_seen = Counter()
        for scene in self.scenes:
            places_seen[scene['place']] += len(Story.shown(scene))
        self.characters = {name: kept[name] for name, _ in seen.most_common()}
        places = {place['name']: place for place in story.data['places']}
        self.places = {name: places[name] for name, _ in places_seen.most_common() if name in places}
        self.names = self._patterns(kept)
        self.styled = {}
        # what gives the characters their faces cannot be used on this machine: drawn from their looks, and again once it can
        self.is_faceless = False

    # ---------------------------------------------------------------------
    # styles
    # ---------------------------------------------------------------------
    @property
    def style(self)->str:
        # the one of the movie
        return self.story.data['image_style'] or image_styles[default_image_style]

    def style_of(self, scene:dict)->str:
        # the one of its chapter. A scene of a movie already made has the one it was made with
        return scene.get('style') or self.story.option(scene['chapter'], 'image_style') or self.style

    def in_style(self, kind:str, item:dict, style:str)->dict:
        # a character or a place as this style draws it: itself in the style of the movie, else a copy of its sheet with the picture it has
        # in "styled". "of": itself, what the image model reads of it is there. The one the user gave a picture of is the same in all of them
        if style == self.style or Pictures.is_own(item.get('picture') or {"file": ''}):
            return item
        key = (kind, item['name'], style)
        if key not in self.styled:
            picture = item.get('styled', {}).get(style)
            self.styled[key] = {**{field: value for field, value in item.items() if field not in ('picture', 'styled')}, "of": item, "style": style, **({"picture": picture} if picture else {})}
        return self.styled[key]

    def place_of(self, scene:dict)->Optional[dict]:
        place = self.places.get(scene['place'])
        return self.in_style('place', place, self.style_of(scene)) if place is not None else None

    # ---------------------------------------------------------------------
    # files
    # ---------------------------------------------------------------------
    @staticmethod
    def is_own(picture:dict)->bool:
        # a file of the user, never drawn again unless asked for this one
        return bool(picture['file']) and not Pictures.drawn.fullmatch(os.path.basename(picture['file'].replace('\\', '/')))

    def lost(self)->list:
        # [(kind, item)] whose file was chosen by the user and cannot be used
        return [(kind, item) for kind, item in self.items() if (picture := item.get('picture')) and picture['file'] and (picture['locked'] or Pictures.is_own(picture)) and self.path(picture['file']) is None]

    def own(self, item:dict, path:str)->None:
        # a picture of the user, from the interface: in every style
        item = item.get('of', item)
        self.picture(item).update({"file": self.relative(self.imported(path)), "model": '', "locked": True})
        if 'sentences' not in item:
            # a character or a place: the LLM looks at it, again when it is the same one
            item['picture']['source'] = ''

    def imported(self, file:Any, name:str='')->str:
        # a picture from outside into the folder, written again: nothing else than its pixels comes in. Returns its name.
        # Raises ValueError when it is not one
        from PIL import Image, ImageOps
        try:
            with Image.open(file) as image:
                image = ImageOps.exif_transpose(image).convert('RGB')
        except Exception as e:
            error = legends['error_image_file'].format(file=name or os.path.basename(str(file)), error=e)
            raise ValueError(error) from e
        image.thumbnail((1920, 1920))
        os.makedirs(self.folder, exist_ok=True)
        if not Pictures.drawn.fullmatch(name):
            name = f'own_{hashlib.sha256(image.tobytes()).hexdigest()[:16]}.jpg'
        image.save(os.path.join(self.folder, name), format='JPEG', quality=95, subsampling=0)
        return name

    def thumbnail(self, item:dict)->str:
        # a small copy for the interface, a scene has many pictures. A grey one while there is none
        from PIL import Image
        picture = item.get('picture')
        path = self.path(picture['file']) if picture else None
        folder = os.path.join(self.folder, 'thumbnails')
        thumbnail = os.path.join(folder, os.path.basename(path) if path else 'none.jpg')
        if not os.path.isfile(thumbnail):
            os.makedirs(folder, exist_ok=True)
            image = Image.new('RGB', (320, 180), (128, 128, 128))
            if path is not None:
                try:
                    with Image.open(path) as opened:
                        image = opened.convert('RGB')
                except Exception as e:
                    print(f'Pictures.thumbnail(): {path}: {e}')
                image.thumbnail((320, 320))
            image.save(thumbnail, format='JPEG', quality=80)
        return thumbnail

    def pack(self, path:str, name:str, sounds:StoryFiles)->None:
        # the story file, its pictures and its sounds in a zip, as the headless mode has them: <name>.story.json and its folders
        data = json.loads(json.dumps(self.story.data))
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_STORED) as z:
            packed = set()
            for files, folder, items in ((self, 'pictures', self._pictures_of(data)), (sounds, 'sounds', self._sounds_of(data))):
                for item in items:
                    file = files.path(item['file'])
                    if file is None:
                        continue
                    item['file'] = f'{name}.story_{folder}/{os.path.basename(file)}'
                    if item['file'] not in packed:
                        packed.add(item['file'])
                        z.write(file, item['file'])
            z.writestr(f'{name}.story.json', json.dumps(data, ensure_ascii=False, indent=2))

    def has_files(self)->bool:
        # does pack() have more than the story file
        return any(item['file'] for item in (*Pictures._pictures_of(self.story.data), *Pictures._sounds_of(self.story.data)))

    @staticmethod
    def _pictures_of(data:dict)->list:
        items = (*data['characters'], *data['places'], *(shot for scene in data['scenes'] for shot in scene['shots']))
        return [picture for item in items for picture in (item.get('picture'), *item.get('styled', {}).values()) if picture]

    @staticmethod
    def _sounds_of(data:dict)->list:
        return [scene[field] for scene in data['scenes'] for field in sound_fields if scene.get(field)]

    def unpack(self, path:str, sounds:StoryFiles)->Story:
        # the story of a zip of pack(), its pictures and its sounds in the folders of this one: only the ones it names. Raises
        # ValueError
        story = Story(f'{self.story.path}.upload', '')
        try:
            with zipfile.ZipFile(path) as z:
                files = {info.filename: info for info in z.infolist() if not info.is_dir()}
                name = next((name for name in files if name.lower().endswith('.json')), None)
                if name is None or files[name].file_size > 200 * 1024 ** 2:
                    error = legends['error_story_zip'].format(file=os.path.basename(path))
                    raise ValueError(error)
                try:
                    with open(story.path, 'wb') as f:
                        f.write(z.read(name))
                    story.load()
                finally:
                    os.unlink(story.path)
                for folder, items in ((self, self._pictures_of(story.data)), (sounds, self._sounds_of(story.data))):
                    for item in items:
                        info = files.get(item['file'].replace('\\', '/'))
                        if info is not None and info.file_size <= 50 * 1024 ** 2:
                            with z.open(info) as f:
                                item['file'] = folder.relative(folder.imported(f, os.path.basename(info.filename)))
        except (OSError, zipfile.BadZipFile, RuntimeError) as e:
            error = legends['error_story_zip'].format(file=os.path.basename(path))
            raise ValueError(error) from e
        return story

    # ---------------------------------------------------------------------
    # what is drawn
    # ---------------------------------------------------------------------
    def items(self, scope:str|list='', kinds:Optional[list]=None)->list:
        # [(kind, item)] in the order they are drawn: the shots need the pictures of the others. scope: everything, the shots
        # of one scene id with who and where they show, or one id_of(), a shot with the same. 'character:' and 'place:': all
        # of them. A list of scene ids and of id_of() of shots too. A character or a place is there once for each style it is seen in
        wanted = scope if isinstance(scope, list) else [scope]
        if wanted[:1] and wanted[0].startswith(('character:', 'place:')):
            return [(kind, item) for kind, item in self.items() if scope in (f'{kind}:', Pictures.id_of(kind, item))]
        shots = [shot for scene in self.scenes for shot in Story.shown(scene) if not scope or scene['id'] in wanted or f"shot:{shot['id']}" in wanted]
        seen = {(kind, name, self.style_of(scene)) for shot in shots for scene in [self.scene_of[shot['id']]] for kind, name in (('place', scene['place']), *(('character', name) for name in shot['characters']))}
        # the one of the movie first
        styles = sorted({style for _, _, style in seen}, key=lambda style: (style != self.style, style))
        found = {}
        for kind, sheets in (('character', self.characters), ('place', self.places)):
            for name, item in sheets.items():
                for style in (style for style in styles if (kind, name, style) in seen):
                    found.setdefault(Pictures.id_of(kind, self.in_style(kind, item, style)), (kind, self.in_style(kind, item, style)))
        return [(kind, item) for kind, item in (*found.values(), *(('shot', shot) for shot in shots)) if kinds is None or kind in kinds]

    def find(self, item_id:str)->tuple:
        # (kind, item) of an id_of()
        return next(((kind, item) for kind, item in self.items(item_id) if Pictures.id_of(kind, item) == item_id), (None, None)) if item_id else (None, None)

    def correct(self, kind:str, item:dict, text:str)->None:
        # the text of the user: of the sheet as it is now, the LLM writes it again when the sheet changes, or when it is empty
        Pictures._field(kind, item).update({"text": text, "source": Pictures._digest(self._origin(kind, item)) if text else ''})

    @staticmethod
    def id_of(kind:str, item:dict)->str:
        return f"{kind}:{item['name'] if kind == 'place' else item['id']}" + (f"|{item['style']}" if 'of' in item else '')

    @staticmethod
    def picture(item:dict)->dict:
        if 'of' in item and 'picture' not in item:
            item['picture'] = item['of'].setdefault('styled', {}).setdefault(item['style'], Story.styled({}))
        return item.setdefault('picture', Story.picture({}))

    @staticmethod
    def written(item:dict)->str:
        # what the image model reads of it, empty before the LLM or the user writes it
        return (item.get('of', item).get('picture') or {"text": ''})['text']

    @staticmethod
    def seed(item:dict)->int:
        # in another style, the first one is drawn from the same seed: about the same pose
        picture = Pictures.picture(item)
        if 'of' in item and not picture['seed']:
            picture['seed'] = Pictures.picture(item['of'])['seed']
        return picture['seed']

    @staticmethod
    def _field(kind:str, item:dict)->dict:
        # where its text is, the same in every style
        item = item.get('of', item)
        if kind == 'light':
            return item.setdefault('light', {"text": '', "source": ''})
        return item.setdefault('motion', Story.motion({})) if kind == 'motion' else Pictures.picture(item)

    def source(self, kind:str, item:dict)->str:
        # what the LLM writes the text from, in the language of the ebook
        item = item.get('of', item)
        if kind == 'character':
            return f"{item['name']}. {item['gender']}, {item['age']}. {item['appearance']}".strip()
        if kind == 'place':
            return f"{item['name']}. {item['look']}".strip()
        if kind == 'light':
            return ', '.join(value for value in (item['time'], item['mood']) if value)
        if kind == 'motion':
            # it starts from what the picture shows
            return self.text('shot', item)
        if item['kind'] == 'prompt':
            # its text is what the user wants to see
            return ' '.join(item['sentences'])[:600]
        return item['action'] or ' '.join(item['sentences'])[:200]

    def is_looked(self, kind:str, item:dict)->bool:
        # a character or a place the user gave a picture of: its look is the one of the picture, whatever its sheet says
        item = item.get('of', item)
        return kind in ('character', 'place') and Pictures.is_own(item.get('picture') or {"file": ''}) and self.path(item['picture']['file']) is not None

    def _origin(self, kind:str, item:dict)->str:
        # what tells that a text is not the one of its item anymore: its sheet, or the file of the user
        if self.is_looked(kind, item):
            path = self.path(item['picture']['file'])
            return f'{os.path.basename(path)} {os.path.getsize(path)}'
        return self.source(kind, item)

    def text(self, kind:str, item:dict)->str:
        # what is written already, else what the storyboard says in its own language
        field = item.get('of', item).get(kind if kind in ('light', 'motion') else 'picture')
        return (field['text'] if field and field['text'] else self.source(kind, item)).strip(' .')

    def _patterns(self, kept:dict)->list:
        # [(name, words it may be called by, the pattern of all of them)]: written "Thomas" for Thomas Hale as well, but not
        # "Bennet" when Mr. and Mrs. Bennet are both in the book
        words_of = {name: set(re.findall(r'\w{3,}', name)) for name in kept}
        owners = Counter(word for words in words_of.values() for word in words)
        found = []
        for name, character in kept.items():
            called = {name, *character['aliases'], *(word for word in words_of[name] if owners[word] == 1)}
            # "monsieur Armand" also starts a sentence
            called = sorted(called | {word[:1].upper() + word[1:] for word in called}, key=len, reverse=True)
            found.append((character, called, re.compile(rf"(?<!\w)(?:(?:the|a|an)\s+)?(?:{'|'.join(map(re.escape, called))})(?!\w)")))
        return found

    def _shown(self, shot:dict)->list:
        # who is drawn in it, the speaker first: nobody left out of the movie
        return sorted((name for name in shot['characters'] if name in self.characters), key=lambda name: name != shot['speaker'])[:image_characters_max]

    def prompt(self, kind:str, item:dict, model:str)->str:
        # all the image model reads. The looks are put in here, the same words in each picture: left to the LLM, they change
        # every time. They take the place of the names: the model does not know who Thomas is, and paints his name as a signature
        style = self.style_of(self.scene_of[item['id']]) if kind == 'shot' else item['style'] if 'of' in item else self.style
        if kind == 'character':
            return f"{style}. Portrait of the {self._look(item)}, waist up, facing the viewer, mouth closed, plain neutral background"
        if kind == 'place':
            return f"{style}. Wide shot of an empty place, nobody there: {self.text(kind, item)}"
        scene = self.scene_of[item['id']]
        action = self.text(kind, item)
        if len(item['characters']) < 2 and item['kind'] != 'prompt':
            # nobody to speak to: the image model paints a listener, the double of the character
            action = re.sub(r"""(?ix) (?:^|,?\s+) (?:as|while|when) \s+ (?:(?:(?:mrs?|ms|dr)\.|[\w'’]+)\s+){0,3}?
                (?:speak|talk|say|tell|ask|shout|whisper|call)(?:s|ing)?\b [^,.;]*
                | ,\s* (?:speaking|talking|saying|telling|asking|shouting|whispering|calling)\b [^,.;]*""", '', action).strip(' ,')
        shown = self._shown(item)
        action, rest = self._describe(action, shown, item['framing'])
        place = self.text('place', self.places[scene['place']]) if scene['place'] in self.places else ''
        # the user may have told it
        framing = '' if item['kind'] == 'prompt' and re.search(r'(?i)\b(?:shot|close-?up|view)\b', action) else image_framings[item['framing']]
        parts = [style, framing, action, *rest, place, self.text('light', scene), 'mouth closed' if item['speaker'] and shown else '']
        words = '. '.join(part for part in parts if part).split()
        limit = image_models[model]['prompt_words']
        return ' '.join(words[:limit] if limit else words)

    def _look(self, character:dict)->str:
        # "a girl of ten" too, when the user writes it
        return re.sub(r'(?i)^(?:an?|the)\s+', '', self.text('character', character))

    def _describe(self, action:str, shown:list, framing:str)->tuple:
        # (action with the looks of the characters in the place of their names, ["In the picture: ..."] for the other ones shown)
        rest = []
        for character, called, pattern in self.names:
            is_shown = character['name'] in shown
            if not is_shown and not any(word in action for word in called):
                continue
            look = self._look(character)
            who = f"the {look.split(',')[0].strip()}"
            described = f"{who} ({look.split(',', 1)[1].strip()})" if is_shown and ',' in look else who
            # said twice, once in the action and once after it, a character is drawn twice
            action, count = pattern.subn(lambda m: described, action, count=1)
            if count:
                head, tail = action.split(described, 1)
                action = head + described + pattern.sub(lambda m: who, tail)
            elif is_shown and framing != 'detail':
                rest.append(f'In the picture: {described}')
        return action, rest

    def motion_of(self, scene:dict)->str:
        # which shots of its chapter move, none without a movie
        return motion_none if self.motion is None else self.story.option(scene['chapter'], 'movie_motion') or self.motion

    def movement(self, shot:dict, motion:str='')->str:
        # how a shot moves: "speaks", "moves" or "still". motion: the one its movie was made with, when it is not the one of now
        motion = motion or self.motion_of(self.scene_of[shot['id']])
        mode = shot.get('motion', {}).get('mode', 'auto')
        if motion == motion_none:
            return 'still'
        if mode == 'speaks' and not shot['speaker']:
            return 'moves'
        if mode != 'auto':
            return mode
        if shot['kind'] == 'speech' and shot['speaker'] in self._shown(shot) and shot['framing'] in motion_speech_framings:
            return 'speaks'
        return 'moves' if motion == 'all' else 'still'

    def motion_prompt(self, shot:dict, style:str='', motion:str='')->str:
        # all the video model reads: what happens, not what the picture shows. Told of somebody the image model left out, it
        # brings them in. No name either. style, motion: the ones its movie was made with, when they are not the ones of now
        shown = self._shown(shot)
        action = shot.get('motion', {}).get('text', '').strip(' .') or 'Small natural movements'
        for character, _, pattern in self.names:
            who = f"the {self._look(character).split(',')[0].strip()}"
            action = pattern.sub(lambda m: who, action)
        action = action[:1].upper() + action[1:]
        is_speaking = self.movement(shot, motion) == 'speaks'
        if is_speaking:
            # "the old man", the same words as in the action
            speaker = f"The {self._look(self.characters[shot['speaker']]).split(',')[0].strip()}" if shot['speaker'] in shown else 'The person'
            voice = f'{speaker} talks, the lips open and close with each word, the teeth are seen now and then, the jaw and the head follow the voice. In the silences the mouth is closed'
            if len(shown) > 1:
                voice += '. Nobody else talks: the others listen, mouth closed'
        else:
            voice = 'Nobody talks, mouths closed' if shown else ''
        parts = [
            style or self.style_of(self.scene_of[shot['id']]), image_framings[shot['framing']], action, voice, self.text('light', self.scene_of[shot['id']]),
            'The same people and things from the beginning to the end, nobody else comes in', 'The camera does not move' if is_speaking else 'Slow and natural motion, the camera barely moves'
        ]
        # "The March Hare": the look that takes the place of the name has its own article
        return re.sub(r'\b([Tt]he) the\b', r'\1', '. '.join(part for part in parts if part))

    def references(self, kind:str, item:dict, model:str)->list:
        # [{"file", "crop"}], the pictures given with the prompt of a shot: who is seen, then where, from as near as its framing
        share = image_place_crops[item['framing']] if kind == 'shot' else 0
        if share and image_models[model]['faces']:
            return self._faces(item)
        if not share or not image_models[model]['references']:
            return []
        scene = self.scene_of[item['id']]
        found = [(self.in_style('character', self.characters[name], self.style_of(scene)), None) for name in self._shown(item)]
        place = self.place_of(scene)
        if place is not None:
            # a little on the left or on the right from one shot to the next, and near the ground, where people are
            left, top = (1 - share) * (0.3, 0.5, 0.7)[item['picture']['seed'] % 3], (1 - share) * 0.75
            found.append((place, None if share == 1 else [round(value, 3) for value in (left, top, left + share, top + share)]))
        files = [(self.path(reference['picture']['file']) if reference.get('picture') else None, crop) for reference, crop in found]
        return [{"file": file, "crop": crop} for file, crop in files if file is not None][-image_models[model]['references_max']:]

    def _faces(self, shot:dict)->list:
        # [{"file", "crop", "part", "strength", "start"}], the pictures of who is seen, drawn or given by the user, for a model that takes
        # their faces only: each one in its own part of the picture, from left to right, always in the same order: who speaks does not
        # change sides
        order = list(self.characters)
        shown = sorted(self._shown(shot), key=order.index)
        strength, start = image_face_strengths.get(len(shown), {}).get(shot['framing'], (0, 0))
        if self.is_faceless or not strength:
            return []
        style = self.style_of(self.scene_of[shot['id']])
        files = [self.path(picture['file']) if (picture := self.in_style('character', self.characters[name], style).get('picture')) else None for name in shown]
        return [{
            "file": file, "crop": None, "part": [round(i / len(shown), 3), round((i + 1) / len(shown), 3)], "strength": strength, "start": start
        } for i, file in enumerate(files) if file is not None]

    def name(self, kind:str, item:dict, model:str)->str:
        parts = [model, self.prompt(kind, item, model), Pictures.seed(item)]
        for reference in self.references(kind, item, model):
            name = os.path.basename(reference['file'])
            # a file of the user may change under the same name
            parts += [name, reference['crop'], None if Pictures.drawn.fullmatch(name) else os.path.getsize(reference['file'])]
            parts += [reference[field] for field in ('part', 'strength', 'start') if field in reference]
        return f"{kind}_{Pictures._digest(json.dumps(parts))}.jpg"

    def is_done(self, kind:str, item:dict)->bool:
        # the picture it has is the one to have: with auto, another model may have drawn it, on another machine
        picture = item.get('picture')
        if not picture or self.path(picture['file']) is None:
            return False
        if picture['locked'] or Pictures.is_own(picture):
            return True
        if picture['model'] not in image_models or (not self.is_auto and picture['model'] != self.model):
            return False
        return os.path.basename(picture['file']) == self.name(kind, item, picture['model'])

    def again(self, scope:str='', kinds:Optional[list]=None)->None:
        # other pictures of the same: the one of an id_of(), even when it is locked, else the shots of a scene, or all of these
        # kinds, but the locked ones and the files of the user. When some are still to draw, or to draw again after a
        # correction, only these are
        is_one = ':' in scope and not scope.endswith(':')
        if not is_one and self.todo(scope, kinds):
            return
        for kind, item in self.items(scope, ['shot'] if scope and ':' not in scope else kinds):
            picture = item.get('picture')
            if picture is None or (is_one and Pictures.id_of(kind, item) != scope):
                continue
            if is_one:
                picture['locked'] = False
                if Pictures.is_own(picture):
                    picture['file'] = ''
            if self.is_done(kind, item) and not picture['locked'] and not Pictures.is_own(picture):
                picture['seed'] += 1

    # ---------------------------------------------------------------------
    # texts, written by the LLM
    # ---------------------------------------------------------------------
    def unwritten(self, scope:str='', kinds:Optional[list]=None)->list:
        # [(kind, item)] whose text is not written yet, or from another sheet than the one it has now. One text for all the styles
        found = []
        items = list({id(sheet): (kind, sheet) for kind, item in self.items(scope, kinds) for sheet in [item.get('of', item)]}.values())
        if kinds is None or 'shot' in kinds:
            lights = {self.scene_of[item['id']]['id']: self.scene_of[item['id']] for kind, item in items if kind == 'shot'}
            items = [('light', scene) for scene in lights.values()] + items
        for kind, item in items:
            if self._is_unwritten(kind, item):
                found.append((kind, item))
        return found

    def _is_unwritten(self, kind:str, item:dict)->bool:
        source, field = self._origin(kind, item), Pictures._field(kind, item)
        digest = Pictures._digest(source)
        if field['text'] and field['source'] is None:
            if kind == 'motion' and self._is_unwritten('shot', item):
                # its picture is described first
                return False
            # written by hand in the file, from what the sheet says now
            field['source'] = digest
        if source and field['source'] != digest and self._is_own_words(kind, item) and not (field.get('locked') and field['text']):
            field.update({"text": source, "source": digest, "seed": field['seed'] or Pictures._seed(source, item)})
        return bool(source) and field['source'] != digest and (self.is_looked(kind, item) or not (field.get('locked') and (field['text'] or field['file'])))

    def _is_own_words(self, kind:str, item:dict)->bool:
        # a prompt is read as it is by the models when it is in English, else the LLM translates it. How it moves too, once translated
        if item.get('kind') != 'prompt':
            return False
        return self.story.data['language'] == 'eng' if kind == 'shot' else kind == 'motion' and not self._is_unwritten('shot', item)

    @staticmethod
    def _seed(source:str, item:dict)->int:
        # its own one, the same at each run
        return int(Pictures._digest(f"{source}{item.get('id', '')}")[:7], 16) + 1

    def unmoved(self, scope:str='', kinds:Optional[list]=None)->list:
        # [('motion', shot)] that will move, not told how yet. After the texts of the pictures, it is written from them
        if kinds is not None and 'shot' not in kinds:
            return []
        shots = [shot for _, shot in self.items(scope, ['shot']) if self.movement(shot) != 'still']
        return [('motion', shot) for shot in shots if self._is_unwritten('motion', shot)]

    def is_written(self, scope:str='', kinds:Optional[list]=None)->bool:
        return bool(self.story.data['image_style']) and not self.unwritten(scope, kinds) and not self.unmoved(scope, kinds)

    def unlooked(self, scope:str='', kinds:Optional[list]=None)->list:
        # [(kind, item)] whose picture, given by the user, the LLM has not looked at yet
        return [(kind, item) for kind, item in self.unwritten(scope, kinds) if self.is_looked(kind, item)]

    def look(self, llm:LLMEngine, on_step:Callable[[float, str], None], warn:Callable[[str], None], scope:str='', kinds:Optional[list]=None)->None:
        # the look of the characters and of the places the user gave a picture of, as an LLM with eyes sees it: it is in the prompt of
        # all their shots, whatever the image model. The ones it cannot see get their text from their sheet, in write()
        todo = self.unlooked(scope, kinds)
        unseen = []
        for idx, (kind, item) in enumerate(todo):
            on_step(idx / len(todo), legends['msg_image_looking'].format(name=item['name'], idx=idx + 1, total=len(todo)))
            if kind == 'character':
                about = ', '.join(item[field] for field in ('gender', 'age') if item[field] not in ('unknown', 'other'))
                prompt = image_look_character_prompt.format(name=item['name'], about=f' ({about})' if about else '')
            else:
                prompt = image_look_place_prompt.format(name=item['name'])
            try:
                answer = llm.ask(self.story.prompt('image_system'), prompt, image_look_schema(), image=self.path(item['picture']['file']))
            except (ValueError, LLMTruncated, RuntimeError) as e:
                # RuntimeError: a server whose model has no eyes
                print(f"Pictures.look(): {item['name']}: {e}")
                answer = {}
            text = ', '.join(value for value in (' '.join(str(answer.get(field) or '').split()).strip(' .,') for field in ('kind', 'look')) if value)
            if not text:
                unseen.append(item['name'])
                continue
            item['picture'].update({"text": text, "source": Pictures._digest(self._origin(kind, item))})
            self.story.save()
        if unseen:
            warn(legends['msg_image_unseen'].format(names=', '.join(unseen), model=llm.label))

    def write(self, llm:LLMEngine, title:str, on_step:Callable[[float, str], None], warn:Callable[[str], None], scope:str='', kinds:Optional[list]=None)->None:
        # each text from what the storyboard says, a few per request. Saved after each answer: cancelled, it goes on from there
        moments = self._moments()
        if not self.story.data['image_style']:
            on_step(0.0, legends['msg_image_style'])
            styles = '\n'.join(f'- {name}: {hint}' for name, hint in image_style_hints.items())
            try:
                style = llm.ask(self.story.prompt('image_system'), image_style_prompt.format(title=self.story.about(title), moments=moments, styles=styles), image_style_schema()).get('style')
            except (ValueError, LLMTruncated):
                style = default_image_style
            self.story.data['image_style'] = image_styles.get(style, image_styles[default_image_style])
        todo = self.unwritten(scope, kinds)
        failed = 0
        done = 0
        # their motions are asked again with the texts they come from
        texts = {item['id'] for kind, item in todo if kind == 'shot'}
        moved = [] if kinds is not None and 'shot' not in kinds else [item for _, item in self.items(scope, ['shot']) if self.movement(item) != 'still']
        total = len(todo) + sum(1 for item in moved if item['kind'] != 'prompt' and (item['id'] in texts or self._is_unwritten('motion', item)))
        for step, fields in (('character', {"kind": 40, "look": 200}), ('place', {"kind": 40, "look": 200}), ('light', {"text": 90}), ('shot', {"text": 260}), ('prompt', {"language": 20, "text": 600}), ('motion', {"seen": 90, "text": 320})):
            kind = 'shot' if step == 'prompt' else step
            if kind == 'motion':
                todo += self.unmoved(scope, kinds)
            # what is told twice is asked once
            sources = {}
            for item in (item for item_kind, item in todo if item_kind == kind and (kind != 'shot' or (item['kind'] == 'prompt') == (step == 'prompt'))):
                sources.setdefault(self.source(kind, item), []).append(item)
            for start in range(0, len(sources), image_llm_batch):
                keys = list(sources)[start:start + image_llm_batch]
                on_step(done / total, legends['msg_image_texts'].format(idx=done + 1, total=total))
                if kind == 'character':
                    prompt = lambda items: image_characters_prompt.format(title=title, moments=moments, items=items)
                elif kind == 'place':
                    prompt = lambda items: image_places_prompt.format(title=title, items=items)
                elif kind == 'light':
                    prompt = lambda items: image_lights_prompt.format(items=items)
                else:
                    text = ' '.join(keys)
                    names = dict.fromkeys(name for key in keys for item in sources[key] for name in item['characters'])
                    names.update(dict.fromkeys(character['name'] for character, called, _ in self.names if any(word in text for word in called)))
                    asked = {'motion': motion_prompt, 'prompt': image_prompts_prompt}.get(step, self.story.prompt('image_shots'))
                    prompt = lambda items, names=', '.join(names) or '(nobody)', asked=asked: asked.format(names=names, items=items)

                def is_usable(key:str, answer:dict, kind:str=step, sources:dict=sources)->bool:
                    # a small model copies the moments instead of telling what is seen, or tells the motion of another line
                    if kind == 'prompt':
                        return answer['text'].strip(' .') not in ('', '' if answer['language'].strip().lower() == 'english' else key.strip(' .'))
                    if kind not in ('shot', 'motion'):
                        return True
                    if answer['text'].strip(' .') in ('', key.strip(' .')):
                        return False
                    there = {name for item in sources[key] for name in self._shown(item)} if kind == 'motion' else set()
                    return kind == 'shot' or all(character['name'] in there or any(word in key for word in called) for character, called, _ in self.names if any(word in answer['text'] for word in called))

                answers = self._ask(llm, self.story.prompt('image_system'), prompt, fields, keys, is_usable)
                for key in keys:
                    answer = answers.get(key)
                    if answer is None:
                        # what the storyboard says, in its own language: worse than English, better than nothing
                        failed += len(sources[key])
                        # what the picture shows is told to the video model anyway
                        text = '' if kind == 'motion' else key.split('. ', 1)[-1] if kind in ('character', 'place') else key
                    else:
                        text = ', '.join(value for value in (answer[field].strip(' .,') for field in fields if field not in ('seen', 'language')) if value)
                    for item in sources[key]:
                        field = Pictures._field(kind, item)
                        field.update({"text": text, "source": Pictures._digest(self._origin(kind, item))})
                        if kind != 'light' and not field['seed']:
                            field['seed'] = Pictures._seed(key, item)
                    done += len(sources[key])
                self.story.save()
        if failed:
            warn(legends['msg_image_texts_failed'].format(count=failed, total=total))

    # ---------------------------------------------------------------------
    # drawing
    # ---------------------------------------------------------------------
    def todo(self, scope:str='', kinds:Optional[list]=None)->list:
        # [(kind, item)] to draw. A shot follows the pictures it is drawn from, so it is also one when they are drawn again
        items = [(kind, item, self.is_done(kind, item)) for kind, item in self.items(scope, kinds)]
        changed = {Pictures.id_of(kind, item) for kind, item, is_done in items if kind != 'shot' and not is_done}

        def is_changed(shot:dict)->bool:
            picture, cfg = shot['picture'], image_models.get(shot['picture']['model'])
            if picture['locked'] or Pictures.is_own(picture) or cfg is None:
                return False
            scene = self.scene_of[shot['id']]
            shown = [('character', self.in_style('character', self.characters[name], self.style_of(scene))) for name in self._shown(shot)] if cfg['references'] or cfg['faces'] else []
            # a model that takes the faces only does not see the place
            place = self.place_of(scene) if cfg['references'] else None
            return any(Pictures.id_of(kind, item) in changed for kind, item in (*shown, *([('place', place)] if place is not None else [])))

        return [(kind, item) for kind, item, is_done in items if not is_done or (kind == 'shot' and changed and is_changed(item))]

    def draw(self, engine:ImageEngine, on_step:Callable[[float, str], None], warn:Callable[[str], None], scope:str='', kinds:Optional[list]=None)->tuple:
        # draws what is missing, returns (pictures drawn, their seconds, the ones that could not be)
        todo = self.todo(scope, kinds)
        os.makedirs(self.folder, exist_ok=True)
        drawn, seconds, failed = 0, 0.0, 0
        saved = time.monotonic()
        idx = 0
        encoded = 0
        looked = False
        try:
            while idx < len(todo):
                kind, item = todo[idx]
                if self.is_done(kind, item):
                    idx += 1
                    continue
                picture = Pictures.picture(item)
                left = f" ({Pictures.duration(seconds / drawn * (len(todo) - idx))})" if drawn else ''
                desc = legends['msg_image_drawing'].format(idx=idx + 1, total=len(todo)) + left
                on_step(idx / len(todo), desc)
                name = self.name(kind, item, engine.model)
                path = os.path.join(self.folder, name)
                try:
                    if not os.path.isfile(path):
                        if engine.worker is None:
                            engine.start()
                        if kind == 'shot' and not looked and image_models[engine.model]['faces']:
                            # once the portraits are drawn, for all the shots: what looks at them takes the place of the model that draws
                            looked = True
                            faces = sorted({reference['file'] for k, x in todo[idx:] for reference in self.references(k, x, engine.model)})
                            try:
                                if faces:
                                    engine.look(faces)
                            except ImageCancelled:
                                raise
                            except Exception as e:
                                # not downloaded, no room: the looks of the characters are in the prompt all the same
                                warn(legends['msg_image_faceless'].format(error=e))
                                self.is_faceless = True
                                engine.unload()
                                continue
                        if idx >= encoded:
                            batch = todo[idx:idx + image_batch]
                            engine.encode([self.prompt(k, x, engine.model) for k, x in batch])
                            encoded = idx + len(batch)
                        seconds += engine.draw(self.prompt(kind, item, engine.model), path, Pictures.seed(item), self.references(kind, item, engine.model), lambda share: on_step((idx + share) / len(todo), desc))
                        drawn += 1
                    picture.update({"file": self.relative(name), "model": engine.model})
                except ImageMemory as e:
                    model = engine.next_model()
                    if model is None:
                        raise
                    # this machine has less room than its GPU promised: the lighter one draws the rest
                    warn(legends['msg_image_lighter'].format(error=e, next=image_models[model]['label']))
                    engine.unload()
                    engine.model = model
                    encoded = idx
                    looked = False
                    continue
                except ValueError as e:
                    # another seed at the next run
                    picture['seed'] += 1
                    failed += 1
                    print(f'Pictures.draw(): {Pictures.id_of(kind, item)}: {e}')
                    if failed > 2 and not drawn:
                        raise
                idx += 1
                if time.monotonic() - saved > 10:
                    self.story.save()
                    saved = time.monotonic()
        finally:
            self.story.save()
        return drawn, seconds, failed

    @staticmethod
    def duration(seconds:float)->str:
        minutes = max(1, round(seconds / 60))
        return legends['image_left_hours'].format(hours=minutes // 60, minutes=minutes % 60) if minutes >= 60 else legends['image_left_minutes'].format(minutes=minutes)
