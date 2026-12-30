# The pictures of the storyboard (lib/classes/pictures.py, lib/classes/image_engine.py, core_story.create_story()): a reference picture
# of each character and place, then one per shot. The LLM writes in English what the image model reads: these models follow
# English best, and are not told who speaks of what. Its prompts stay English like the ones of lib/conf_llm.py

# the models to choose from (the list beside Storyboard, --image_model), run by diffusers in its own worker
# (workers/image_worker.py): option value -> name shown, repo at a pinned commit and its files, size_gb of the download,
# memory_gb: the smallest GPU (or Apple unified memory) auto picks it on.
# references: the pictures of the characters and of the place are given with each prompt, a face and a room stay the same.
# Without it only their written look does. reference_width: they are made that small for it, the time of a picture grows
# with them. references_max: characters and place together. together_gb: free GPU memory for its text encoder and the model
# that draws at once, they take turns with less. prompt_words: what follows is not read by the model, 0 for no limit.
# negative: what it must not paint, only read with a guidance above 1. Few words: "white margins, paper edges" darken the whole
# picture. A border that comes all the same is cut off (workers/picture_helpers.py). faces: for a model without references, what
# gives a character the face of its portrait, or of the picture the user has of it, downloaded before the first shot with one
image_faces = {
    "label": "IP-Adapter Plus Face", "repo": "h94/IP-Adapter", "revision": "018e402774aeeddd60609b4ecdb7e298259dc729", "size_gb": 2.6,
    # what looks at the picture, then what tells the model of it
    "files": ["models/image_encoder/config.json", "models/image_encoder/model.safetensors", "models/ip-adapter-plus-face_sd15.safetensors"],
    # where the face is in the picture, 0.2 MB
    "finder": {"repo": "opencv/face_detection_yunet", "revision": "3cc26e7f1014a5ee5d74a42acee58bafc9d0a310", "file": "face_detection_yunet_2023mar.onnx"}
}
image_models = {
    "flux2-klein": {
        "label": "FLUX.2 klein 4B", "repo": "black-forest-labs/FLUX.2-klein-4B", "revision": "e7b7dc27f91deacad38e78976d1f2b499d76a294", "size_gb": 16, "memory_gb": 12,
        "pipeline": "Flux2KleinPipeline", "scheduler": "", "steps": 4, "guidance": 1.0, "width": 1024, "height": 576,
        "references": True, "references_max": 4, "reference_width": 768, "together_gb": 22, "prompt_words": 0, "negative": "", "faces": None,
        "files": [
            "model_index.json", "scheduler/scheduler_config.json", "text_encoder/config.json", "text_encoder/generation_config.json", "text_encoder/model-00001-of-00002.safetensors",
            "text_encoder/model-00002-of-00002.safetensors", "text_encoder/model.safetensors.index.json", "tokenizer/added_tokens.json", "tokenizer/chat_template.jinja", "tokenizer/merges.txt",
            "tokenizer/special_tokens_map.json", "tokenizer/tokenizer.json", "tokenizer/tokenizer_config.json", "tokenizer/vocab.json", "transformer/config.json",
            "transformer/diffusion_pytorch_model.safetensors", "vae/config.json", "vae/diffusion_pytorch_model.safetensors"
        ]
    },
    "dreamshaper-lcm": {
        "label": "DreamShaper 8 LCM", "repo": "Lykon/dreamshaper-8-lcm", "revision": "4645d8bc6a8e6b106d21606d63e8460cdad4f1a6", "size_gb": 5.5, "memory_gb": 4,
        "pipeline": "StableDiffusionPipeline", "scheduler": "LCMScheduler", "steps": 8, "guidance": 2.0, "width": 768, "height": 432,
        "references": False, "references_max": 0, "reference_width": 0, "together_gb": 0, "prompt_words": 50,
        "negative": "frame, border, ornaments", "faces": image_faces,
        "files": [
            "model_index.json", "feature_extractor/preprocessor_config.json", "safety_checker/config.json", "safety_checker/model.safetensors", "scheduler/scheduler_config.json",
            "text_encoder/config.json", "text_encoder/model.safetensors", "tokenizer/merges.txt", "tokenizer/special_tokens_map.json", "tokenizer/tokenizer_config.json",
            "tokenizer/vocab.json", "unet/config.json", "unet/diffusion_pytorch_model.safetensors", "vae/config.json", "vae/diffusion_pytorch_model.safetensors"
        ]
    }
}
# auto: the first one whose memory_gb the GPU has, the last one on a CPU device. none: no picture, the storyboard ends with the
# voices
image_model_auto = 'auto'
image_model_none = 'none'
image_auto_order = ['flux2-klein', 'dreamshaper-lcm']
default_image_model = image_model_auto
# in a folder of their own (venvs/diffusers), without their dependencies: torch, transformers and the rest are the ones of
# python_env, right for this device, and none of them may change for the TTS engines
image_packages = ['diffusers==0.43.0', 'accelerate==1.16.0']
# prompts given to the text encoder at once: the pictures drawn before it takes its turn again, 8 MB of memory each
image_batch = 64

# the style of all the pictures: a name -> what is written in each prompt. The LLM picks the one that suits the book, the user
# another one or words of their own
image_styles = {
    "cinematic": 'cinematic film still, natural light, 35mm film',
    "noir": 'black and white film noir still, hard light, deep shadows',
    "storybook": 'storybook illustration, soft natural light, gouache',
    "watercolor": 'watercolor painting, light washes, visible paper',
    "oil": 'oil painting, rich colors, visible brush strokes',
    "engraving": 'antique book engraving, fine black ink lines, cross-hatching',
    "comic": 'comic book art, clean ink lines, flat colors',
    "manga": 'anime film still, hand-painted background, soft light',
    "cartoon": '2D cartoon film still, clean outlines, bright flat colors',
    "3d": 'animated 3D family film still, soft global light',
    "fantasy": 'epic fantasy concept art, dramatic light, painterly',
    "scifi": 'science fiction film still, cool light, detailed sets',
    "documentary": 'documentary photograph, natural light, sharp detail',
    "technical": 'clean technical illustration, precise lines, soft colors, plain light background'
}
default_image_style = 'cinematic'
# picked by the LLM
image_style_auto = 'auto'
# what the LLM is told of them
image_style_hints = {
    "cinematic": 'novels of any period for adults, romance, adventure, history',
    "noir": 'crime, detectives, spies',
    "storybook": 'fairy tales and stories for young children',
    "watercolor": 'poetry, childhood memories, gentle stories of nature',
    "oil": 'classics of the 18th and 19th century',
    "engraving": 'gothic tales, old travels and voyages',
    "comic": 'action, superheroes, humour',
    "manga": 'light novels, japanese stories, teenagers',
    "cartoon": 'comedy and light adventures for children',
    "3d": 'funny stories with talking animals',
    "fantasy": 'magic, dragons, other worlds',
    "scifi": 'space, robots, the future',
    "documentary": 'true stories, history, nature, ideas, crafts, cooking',
    "technical": 'manuals, machines, science, computing'
}

# what the image model reads of a framing
image_framings = {"wide": 'wide shot', "full": 'full body shot', "medium": 'medium shot', "close-up": 'close-up', "detail": 'close-up of a detail'}
# the part of the picture of the place given with a shot, by its framing: all of it, and the shot is as wide, whatever its
# framing says. 0: none, for a hand or an object. No character either then, given a face the model paints the face
image_place_crops = {"wide": 1, "full": 0.8, "medium": 0.55, "close-up": 0.35, "detail": 0}
# how much of the face of the portrait is painted, and after which share of the steps, by framing, for one character in the shot
# then for two. The first steps set who is where and what they do: with the face from the very first one nobody laughs, and it fills
# a shot seen from far. Much later is no better near: alone, a character is painted twice, and of two, the beard goes to the girl.
# Two from far, or three, are mixed up whatever the strength: none there, the words tell them apart
image_face_strengths = {
    1: {"wide": (0.7, 0.375), "full": (0.7, 0.375), "medium": (0.6, 0.125), "close-up": (0.6, 0.125)},
    2: {"medium": (0.6, 0.125), "close-up": (0.6, 0.125)}
}
# characters drawn in one shot: with more of them their looks are mixed up
image_characters_max = 3
# characters, places, or shots written in one request
image_llm_batch = 8

image_system_prompt = 'You prepare the pictures of a movie made from a book, for a painter who has not read it. You write in English only. Answer in JSON only.'

# {title}, {moments}, {styles}
image_style_prompt = '''Book: {title}

Some moments of it:
{moments}

Which style of picture suits this book best?
{styles}'''

# {title}, {moments}, {items}
image_characters_prompt = '''Book: {title}

This happens in it, for the period, the country and the trades only: {moments}

Each numbered line is a character: name, gender, age, appearance. Describe the person alone, as in a portrait.
kind: two to four words, the gender and the age given: "old man", "young woman", "girl of ten", "black cat".
look: at most 15 words, only hair, build and clothes, of the trade and the period. Keep the appearance given, invent the rest. No name, no object in the hands, no gesture, no place.

{items}'''

# {name}, {about}. The picture is given with it. Never what is missing: "no beard" makes an image model paint one
image_look_character_prompt = '''This picture shows {name}, a character of a book{about}. Describe who is there, for a painter who has not seen the picture.
kind: two to four words, the gender and the age, or the animal: "old man", "young woman", "girl of ten", "black cat".
look: at most 20 words, only what is seen, never what is missing: skin, hair and its color, beard, build, clothes and their colors. No name, no gesture, no background, not the style of the picture.'''

# {name}. The picture is given with it. No example: a small model answers with it
image_look_place_prompt = '''This picture shows a place of a book, "{name}". Describe it for a painter who has not seen the picture, empty, as a stage before the play.
kind: two or three words, what this place is.
look: at most 20 words, only what is seen: period, main objects, materials, colors. No people, no weather, no time of the day, not the style of the picture.'''

# {title}, {items}. Nobody there: people would stand in every shot of the place
image_places_prompt = '''Book: {title}

Each numbered line is a place: name, description. Describe it empty, as a stage before the play.
kind: two or three words: "castle kitchen".
look: at most 15 words: period, main objects, colors. Keep the description given, invent the rest. No people, no weather, no time of the day.

{items}'''

# {items}
image_lights_prompt = '''Each numbered line is the time and the mood of a scene. text: the same in English, at most 8 words, what is seen of it: light, weather.

{items}'''

# {names}, {items}
image_shots_prompt = '''Each numbered line is a moment of a story. A painter paints it and knows nothing of the words that are said: tell only what is seen.
text: in English, one sentence of 8 to 25 words: who is there, what the body does, the hands, the face, the objects around.
Speech becomes a gesture and a face: "Tom asks Anna if the shop is closed" -> "Tom leans over the counter, eyebrows raised, one hand open". A thought or a memory becomes a face: "Tom misses his brother" -> "Tom stares at the floor, shoulders low, lips tight".
Never copy the line. Never: say, ask, answer, explain, know, camera, scene. Call these characters by their name: {names}.

{items}'''

# {names}, {items}. The words of the user: nothing is invented there. Without the language first, a small model copies the line
image_prompts_prompt = '''Each numbered line is a picture as the director of a movie wants it. The painter reads English only: translate it.
language: the language the line is written in: "French", "German", "English".
text: the line translated into English, every detail of it, nothing added, nothing explained. These names stay as they are: {names}.

{items}'''

def image_texts_schema(count:int, fields:dict)->dict:
    # one object per numbered line, its fields with their longest length: an answer cannot skip a line
    item = {"type": "object", "properties": {field: {"type": "string", "maxLength": size} for field, size in fields.items()}, "required": list(fields), "additionalProperties": False}
    numbers = [str(i + 1) for i in range(count)]
    return {"type": "object", "properties": {number: item for number in numbers}, "required": numbers, "additionalProperties": False}

def image_look_schema()->dict:
    return {"type": "object", "properties": {"kind": {"type": "string", "maxLength": 40}, "look": {"type": "string", "maxLength": 200}}, "required": ["kind", "look"], "additionalProperties": False}

def image_style_schema()->dict:
    return {"type": "object", "properties": {"style": {"type": "string", "enum": list(image_styles)}}, "required": ["style"], "additionalProperties": False}
