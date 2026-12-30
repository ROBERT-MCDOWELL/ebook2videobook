from lib.conf_llm import story_system_prompt, story_scenes_system_prompt, story_scenes_prompt, story_scene_prompt, story_shots_prompt, story_outline_system_prompt, story_weights_prompt, story_passages_prompt
from lib.conf_image import image_system_prompt, image_shots_prompt

# The type of the ebook, the list beside Storyboard or --ebook_type: how the LLM reads it for the storyboard

# told by the LLM, from a few extracts
ebook_type_auto = 'auto'
# prompts: which ones of ebook_prompts, a story is played by its characters, a subject is explained. has_people: False, nobody speaks nor
# plays in it: no dialogue nor characters to find, the narrator reads all of it, also what it quotes. hint: what the LLM is told to
# recognize it. guide: one more rule in each request, none for a novel, what the prompts are written for
ebook_types = {
    "novel": {
        "prompts": 'story', "has_people": True, "guide": '',
        "hint": 'an invented story with characters: novel, short stories, tale, crime, fantasy, also when somebody tells it as "I"'
    },
    "children": {
        "prompts": 'story', "has_people": True, "hint": 'an invented story for young children, short and simple',
        "guide": 'This book is for young children. Keep it simple: clear actions, big gestures, faces that are easy to read, nothing more frightening than the text.'
    },
    "narrative": {
        "prompts": 'story', "has_people": True, "hint": 'a true story: biography, memoir, diary, history, war, travel, report',
        "guide": 'This book is a true story: its people, its places and its dates are real. Show them as they were, neither more beautiful nor more dramatic than the text.'
    },
    "essay": {
        "prompts": 'subject', "has_people": False, "hint": 'ideas, opinions or advice: philosophy, religion, politics, psychology, self-help, business',
        "guide": 'This book explains ideas or gives advice. Show an idea by the example of the text, or by ordinary people who do something of every day. Nobody who only thinks, reads or talks to the camera.'
    },
    "technical": {
        "prompts": 'subject', "has_people": False, "hint": 'how something works or is done: manual, science, computing, engineering, medicine, cooking, school book',
        "guide": 'This book is technical, it explains how something is made, works or is done. Be exact: the real object, the real tool, the real gesture, in the order of the text.'
    },
    "poetry": {
        "prompts": 'story', "has_people": True, "hint": 'poems or songs, in verses',
        "guide": 'This book is poetry. One poem is one scene. Show what the verses speak of, a sea, a tree, an empty house, and their feeling. Nobody who writes or reads a poem, unless the text tells it.'
    }
}
# what a storyboard was read as before there were types, and when the LLM has no answer
default_ebook_type = 'novel'

# characters of each extract, and where in the text: not its first pages, a title, a foreword, a table of contents
ebook_type_extract = 1200
ebook_type_places = (0.1, 0.45, 0.8)

ebook_type_system_prompt = 'You are a librarian who sorts books by their type. Answer in JSON only.'

# {title}, {extracts}, {types}
ebook_type_prompt = '''Book: {title}

Extracts of it:

{extracts}

- "clue": what these extracts tell about the type of this book, in at most 15 words.
- "type": the type of the whole book, one of:
{types}'''

def ebook_type_schema()->dict:
    # the clue first makes it think
    return {
        "type": "object", "properties": {"clue": {"type": "string", "maxLength": 140}, "type": {"type": "string", "enum": list(ebook_types)}},
        "required": ["clue", "type"], "additionalProperties": False
    }

# ---------------------------------------------------------------------
# the prompts of a subject, with the fields and the schemas of the ones of a story (lib/conf_llm.py, lib/conf_image.py)
# ---------------------------------------------------------------------
subject_scenes_system_prompt = '''You are the director of a documentary film made from a book. A narrator reads the book aloud, you prepare what the viewer sees meanwhile: the parts of the film, how each one is shown, then what the camera sees in each shot. The text is given in pieces, each one after its number like [7].
Rules:
- Keep the order of the text. Nothing is skipped.
- Show what the text is about. Never invent a fact, a step or a result.
- Everything is shown by things, places and hands, never by something to read: no page, no word, no number, no formula, no chart.
- Answer in JSON only, on one line, without indentation.'''

# {language}, {before}
subject_scenes_prompt = '''The part just before this passage: {before}

Cut this passage into parts. A new part starts only when the text leaves its subject for another one: another object, another step, another idea. The examples, the details and the warnings of a subject stay in its part. Most passages have one part, or two or three.
- "goes_on": true when the passage starts in the middle of the part just before it, else false.
- "first": the number of the first paragraph of the part. The first part starts at 1.
- "begins": the first three words of that paragraph, copied from the text.
- "place": where this subject is seen or used, at most 6 words, in {language}.
- "time": time of the day or season, at most 5 words, in {language}, "" when the text says nothing.'''

# {language}, {before}, {places}, {first}, {last}, {begins}: its first words, a part is short and a small LLM tells the one after it
subject_scene_prompt = '''The part just before: {before}

Places already known:
{places}

Prepare one part of the film: the paragraphs [{first}] to [{last}] only, from the words "{begins}". The other paragraphs have their own part: nothing of them here.
- "title": the subject of these paragraphs, at most 6 words, in {language}.
- "summary": what the viewer understands after it, one sentence of at most 25 words, in {language}.
- "place": short name of the place where this subject is seen or used: a workshop, a laboratory, a kitchen, a field, a street, in {language}. When the text does not name it, the place it is usually in. A place already known keeps its name.
- "look": what this place looks like: indoors or outdoors, furniture, tools, light, period. At most 20 words, in {language}.
- "time": time of the day or season, at most 5 words, in {language}, "" when the text says nothing.
- "mood": the tone of this part, at most 5 words, in {language}.
- "characters": the characters of the list above who are seen there, usually nobody.
- "staging": what is shown from the first paragraph to the last one: which things, whose hands, what they do and in which order. Two or three sentences, at most 50 words, in {language}. Only what is seen, never what is said.
Write in {language}, never in another language.'''

# {language}, {title}, {cast}, {scene}, {staging}, {part}, {before}, {count}, {passage}
subject_shots_prompt = '''Book: {title}

Characters:
{cast}

Part of the film: {scene}
How it is shown: {staging}

The shot just before: {before}

The shots {part} of this part, already cut. After the number of each one, the text the narrator reads during it:
"""
{passage}
"""

Tell the camera what to film in each of these {count} shots, following their text one by one: the very thing the text speaks of at this moment. An object and its parts, a tool, a material seen from near, hands that do the step, a machine at work, a place, a scene of every day that shows the idea. The picture helps to understand the text. The same object looks the same from one shot to the next, and never the same action twice.
- "shot": its number.
- "characters": the characters of the list above we see in it, usually nobody.
- "action": what the camera sees: which thing or whose hands, doing what, with what, where. At most 20 words, in {language}. Nothing to read in it: no page, no word, no number, no formula, no chart. Never the words says, speaks, talks, tells, explains.
- "framing": wide (the whole place), full (a whole person or a whole machine), medium (somebody at work, an object on its table), close-up (one object), detail (a part of it, a hand). Change it from one shot to the next: far to show where, near to show how.
- "thought": always false.

Write every "action" in {language}, never in another language.'''

subject_outline_system_prompt = '''You are the producer of a documentary film made from a book. The book is too long for the film: you decide what stays, as an editor who shortens it does. The words of the book are never changed, only left out.
Rules:
- The viewer must understand the subject from the beginning to the end.
- Stay true to the text, never invent a fact.
- Answer in JSON only, on one line, without indentation.'''

# {title}, {scenes}
subject_weights_prompt = '''Book: {title}

Its parts in order, and what each one explains:
{scenes}

The film has no time for all of them. For each part, what does the viewer lose without it?
- "main": what the book is there for. An idea, a definition, a rule, a step or a result the rest is built on.
- "useful": a reason, an example or a case that makes a main part clearer.
- "extra": nothing. The next parts are understood without it: a foreword, thanks, an aside, something said twice, a list of books.
Give one word for each number.'''

# {title}, {scene}, {summary}, {count}, {passage}
subject_passages_prompt = '''Book: {title}

Part: {scene}
What it explains: {summary}

Its text, cut into {count} passages:
"""
{passage}
"""

This part is too long for the film. How much does it need each passage?
- "must": without it the viewer does not understand the part: what it is about, a definition, a condition, a step, a warning, a result, the end of a reasoning.
- "may": it is good to have when there is time: a reason, an example.
- "cut": a detail, an aside, a reference to another page or book, something said twice.
Give one word for each number. What stays is read one passage after the other: a passage that needs the one before it is worth as much as that one.'''

# {names}, {items}
subject_image_shots_prompt = '''Each numbered line is a shot of a documentary film. A painter paints it and knows nothing of the subject: tell only what is seen.
text: in English, one sentence of 8 to 25 words: the thing itself, its shape, its material and its colors, the hands or the person who uses it, what is around.
A subject becomes something seen: "how the valve lets the steam out" -> "White steam bursts from a small brass valve on top of an iron boiler". An idea becomes something of every day: "to save early" -> "A hand drops a coin into a glass jar half full of coins, on a kitchen table".
Never copy the line. Nothing to read: no page, word, number, formula or chart. Never: say, ask, answer, explain, know, camera, scene. Call these characters by their name: {names}.

{items}'''

# what each reading asks. cast: who the characters are, never asked of a subject
ebook_prompts = {
    "story": {
        "cast_system": story_system_prompt, "scenes_system": story_scenes_system_prompt, "scenes": story_scenes_prompt, "scene": story_scene_prompt, "shots": story_shots_prompt,
        "outline_system": story_outline_system_prompt, "weights": story_weights_prompt, "passages": story_passages_prompt, "image_system": image_system_prompt, "image_shots": image_shots_prompt
    },
    "subject": {
        "cast_system": story_system_prompt, "scenes_system": subject_scenes_system_prompt, "scenes": subject_scenes_prompt, "scene": subject_scene_prompt, "shots": subject_shots_prompt,
        "outline_system": subject_outline_system_prompt, "weights": subject_weights_prompt, "passages": subject_passages_prompt, "image_system": image_system_prompt, "image_shots": subject_image_shots_prompt
    }
}
