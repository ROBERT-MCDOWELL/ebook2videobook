# The type of the ebook (lib/conf_ebook.py): what the LLM is asked for each one, and what is read again with another one, without an LLM
import json, os, re

from string import Formatter
from typing import Any
from check import error_of, finish, ok, work_dir, without_tts

without_tts()

from lib.classes.dialogue import Dialogue
from lib.classes.llm_engine import LLMTruncated
from lib.classes.outline import Outline
from lib.classes.scenes import Scenes
from lib.classes.story import Story
from lib.conf_ebook import *
from lib.conf_ebook import ebook_prompts
from lib.conf_llm import story_scenes_system_prompt, story_scenes_prompt
from lib.lang import legends

class LLM:
    # a part every two paragraphs, all of them in one place. type: what it tells of the ebook, an error is raised
    label = 'fake'

    def __init__(self, type:Any='technical')->None:
        self.type, self.asked = type, []

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None, **k)->dict:
        self.asked.append((system, prompt))
        if 'clue' in schema['properties']:
            if isinstance(self.type, Exception):
                raise self.type
            return {"clue": 'x', "type": self.type}
        if 'scenes' in schema['properties']:
            count = len(re.findall(r'^\[\d+\] ', prompt.split('"""')[1], re.M))
            return {"goes_on": False, "scenes": [{"first": i, "begins": '', "place": 'Workshop', "time": ''} for i in range(1, count + 1, 2)]}
        if 'shots' in schema['properties']:
            count = len(re.findall(r'^\[\d+\] ', prompt.split('"""')[1], re.M))
            return {"shots": [{"shot": i, "thought": False, "characters": [], "framing": 'detail', "action": f'a hand {i}'} for i in range(1, count + 1)]}
        if 'staging' in schema['properties']:
            return {"title": f'Part {len(self.asked)}', "summary": 's', "place": 'Workshop', "look": 'a bench', "time": '', "mood": 'calm', "characters": [], "staging": 'hands'}
        return {number: 'extra' for number in schema['required']}

def story(**fields)->Story:
    path = f'{work_dir}/{len(os.listdir(work_dir))}.story.json'
    if fields:
        json.dump(fields, open(path, 'w'))
    s = Story(path, f'{path}.cache')
    s.load()
    return s

names_of = lambda prompt: {name for _, name, _, _ in Formatter().parse(prompt) if name}

######## the types

ok('each one is complete', all(set(cfg) == {'prompts', 'has_people', 'guide', 'hint'} and cfg['prompts'] in ebook_prompts for cfg in ebook_types.values()))
ok('a legend for each', all(legends.get(f'ebook_type_{name}') for name in ebook_types))
ok('the same requests for a story and for a subject', len({tuple(prompts) for prompts in ebook_prompts.values()}) == 1)
for name, prompt in ebook_prompts['subject'].items():
    if not name.endswith('_system'):
        # a field nobody fills stops the conversion, one that is not used loses something the LLM needs
        ok(f'{name}: the fields of a story', names_of(prompt) - {'begins'} == names_of(ebook_prompts['story'][name]), names_of(prompt) ^ names_of(ebook_prompts['story'][name]))
s = story()
ok('a novel is asked as before', s.prompt('scenes_system') == story_scenes_system_prompt and s.prompt('scenes') == story_scenes_prompt and s.about('T') == 'T')
for name, cfg in ebook_types.items():
    s.data['ebook_type'] = name
    systems = {key: s.prompt(key) for key in ebook_prompts['story'] if key.endswith('_system')}
    ok(f'{name}: its rule once in each request', all(prompt.count(cfg['guide']) == 1 for prompt in systems.values()) if cfg['guide'] else not cfg['guide'], systems)
    ok(f'{name}: the answer in JSON stays the last rule', all(systems[key].strip().split('\n')[-1].startswith('- Answer in JSON') for key in ('cast_system', 'scenes_system', 'outline_system')), systems)
ok('told to who picks the style', 'cooking' in Story.about(story(ebook_type='technical'), 'Bread') and story(ebook_type='technical').about('Bread').startswith('Bread ('))

######## the one of an ebook

ok('in the project file', story(ebook_type=' Technical ').data['ebook_type'] == 'technical' and story(ebook_type='auto').data['ebook_type'] == '' and story(ebook_type=None).data['ebook_type'] == '')
ok('a wrong one is told', 'ebook_type' in error_of(lambda: story(ebook_type='manual')) and 'technical' in error_of(lambda: story(ebook_type='manual')), error_of(lambda: story(ebook_type='manual')))
s = story()
ok('new and automatic: to ask', s.type_of('auto', True) == '' and s.type_of('auto', False) == '')
ok('told by the user', s.type_of('essay', True) == 'essay' and s.type_of('essay', False) == 'essay')
read = {"characters": [{"name": 'Ann', "locked": True}, {"name": 'Bob'}], "text_hash": 'x'}
ok('read before there were types: a novel, nobody asks', story(**read).type_of('auto', True) == 'novel' and story(**read).type_of('auto', False) == 'novel')
s = story(**read, ebook_type='essay')
ok('the command line keeps the one of the file', s.type_of('auto', False) == 'essay' and s.type_of('poetry', False) == 'poetry')
ok('the interface back to automatic: to ask', s.type_of('auto', True) == '')
s.data['ebook_type_auto'] = 'technical'
ok('asked once', s.type_of('auto', True) == 'technical')

text = ' '.join(f'word{i}' for i in range(4000))
s, llm = story(), LLM()
s.read_type(llm, [text], 'Pumps', lambda *_: None)
asked = llm.asked[0][1]
extracts = asked.split('"""')[1::2]
ok('from extracts, not from its first pages', len(extracts) == 3 and all(len(extract) <= ebook_type_extract + 2 for extract in extracts) and 'word1 ' not in asked and all(re.match(r'word\d+ ', extract.strip()) for extract in extracts), [extract[:30] for extract in extracts])
ok('all the types are told', s.data['ebook_type_auto'] == 'technical' and all(f"- {name}: {cfg['hint']}" in asked for name, cfg in ebook_types.items()) and 'Pumps' in asked)
llm = LLM()
story().read_type(llm, ['A short', 'text.'], 'T', lambda *_: None)
ok('a short one, all of it', 'A short text.' in llm.asked[0][1] and llm.asked[0][1].count('"""') == 2)
for answer in (ValueError('no'), LLMTruncated('long'), 'manual', None):
    s = story()
    s.read_type(LLM(answer), [text], 'T', lambda *_: None)
    ok(f'no answer to use, {answer!r}: a novel', s.data['ebook_type_auto'] == default_ebook_type)

######## another type

def full(**k)->Story:
    shots = lambda t: [{"kind": 'narration', "sentences": [t]}]
    return story(
        characters=[{"id": 'a', "name": 'Ann', "locked": True}, {"id": 'b', "name": 'Bob'}, {"id": 'c', "name": 'Cid'}], text_hash='x', dialogue_texts={"1": 'y'},
        dialogue=[{"chapter": 1, "speaker": 'Ann', "text": 'Hi', "spans": [[0, 2]]}, {"chapter": 1, "speaker": 'Cid', "text": 'Ho', "spans": [[4, 6]], "locked": True}],
        scenes=[{"id": 's1', "chapter": 1, "title": 'One', "shots": shots('a')}, {"id": 's2', "chapter": 1, "title": 'Two', "locked": True, "shots": shots('b')}, {"id": 's3', "chapter": 1, "title": 'Three', "outline": 'leave_out', "outline_locked": True, "shots": shots('c')}], **k
    )

s = full()
before = json.dumps(s.data)
ok('a novel stays a novel', s.set_type('novel') is False and s.data['ebook_type'] == 'novel' and {**json.loads(before), "ebook_type": 'novel'} == s.data)
ok('the same one again', s.set_type('novel') is False and len(s.data['scenes']) == 3)
ok('another one: to read again', s.set_type('technical') is True and s.data['text_hash'] == '' and s.data['dialogue_texts'] == {} and s.data['ebook_type'] == 'technical')
ok('what the user locked stays', [scene['id'] for scene in s.data['scenes']] == ['s2', 's3'], s.data['scenes'])
s.leave_people(['Some text.'], 'T')
ok('nobody in it, but who the user wants', [c['name'] for c in s.data['characters']] == ['Ann', 'Cid'] and [line['speaker'] for line in s.data['dialogue']] == ['Cid'], s.data['characters'])
ok('the ones 🡆 locked are out of the movie', [c['keep'] for c in s.data['characters']] == [False, True] and s.data['left_characters'] == ['a'])
ok('nothing left to read', s.data['text_hash'] == Story.text_hash(['Some text.']))
ok('an essay after it: still out', s.set_type('essay') is True and [c['keep'] for c in s.data['characters']] == [False, True] and s.data['left_characters'] == ['a'])
s.data['characters'][1]['keep'] = False
ok('and back: read again', s.set_type('novel') is True and s.data['text_hash'] == '')
ok('they are in it again, not the one the user left out', [c['keep'] for c in s.data['characters']] == [True, False] and 'left_characters' not in s.data)
s = story()
ok('a new one has nothing to read again', s.set_type('technical') is False and s.data['ebook_type'] == 'technical')

######## how a subject is read

lines = [f'“Turn the valve {i},” the label says, and the pump starts again after some time. [pause]' for i in range(24)]
chapters = lambda: [{"keep": True, "sentences": list(lines)}]
found = {}
for name in ('technical', 'essay', 'narrative'):
    s, llm = story(), LLM()
    s.set_type(name)
    scenes = Scenes(s, chapters(), f'{work_dir}/scenes_{name}.cache')
    scenes.read_scenes(llm, 'Pumps', 'English', lambda *_: None, print)
    scenes.read(llm, 'Pumps', 'English', lambda *_: None, print)
    found[name] = (s, llm)
s, llm = found['technical']
ok('its own rules in each request', all(ebook_types['technical']['guide'] in system and 'documentary' in system for system, _ in llm.asked) and any('Cut this passage into parts' in prompt for _, prompt in llm.asked))
begins = [re.search('from the words "([^"]*)', prompt)[1] for _, prompt in llm.asked if 'Prepare one part' in prompt]
ok('each part from its own words', len(begins) == 12 and all(words.startswith(f'“Turn the valve {i * 2},') for i, words in enumerate(begins)), begins)
ok('a story keeps the ones of a story', all(ebook_types['narrative']['guide'] in system and 'documentary' not in system for system, _ in found['narrative'][1].asked) and any('into scenes' in prompt for _, prompt in found['narrative'][1].asked))
ok('several subjects in one place stay apart', len(s.data['scenes']) > len(found['narrative'][0].data['scenes']) >= 1, (len(s.data['scenes']), len(found['narrative'][0].data['scenes'])))
ok('what it quotes is no speech', all(shot['kind'] == 'narration' and shot['speaker'] == '' for scene in s.data['scenes'] for shot in scene['shots']))
ok('all its text is there', ''.join(Story.key(sentence) for scene in s.data['scenes'] for shot in scene['shots'] for sentence in shot['sentences']) == ''.join(Story.key(line.replace('[pause]', '')) for line in lines))
again, llm = story(), LLM()
again.set_type('essay')
scenes = Scenes(again, chapters(), f'{work_dir}/scenes_technical.cache')
scenes.read_scenes(llm, 'Pumps', 'English', lambda *_: None, print)
ok('the answers of another type are not taken', llm.asked)
again, llm = story(), LLM()
again.set_type('technical')
Scenes(again, chapters(), f'{work_dir}/scenes_technical.cache').read_scenes(llm, 'Pumps', 'English', lambda *_: None, print)
ok('back to the first one: its answers are still there', not llm.asked and len(again.data['scenes']) == len(s.data['scenes']), len(llm.asked))
for name in ('technical', 'narrative'):
    s, llm = found[name][0], LLM()
    s.data['movie_length'] = 1
    Outline(s, [1], f'{work_dir}/outline_{name}.cache').weigh(llm, 'Pumps', 'English', lambda *_: None, print)
    ok(f'{name}: the end counts in a story only', s.data['scenes'][-1]['weight'] == ('extra' if name == 'technical' else 'main') and ebook_types[name]['guide'] in llm.asked[0][0], s.data['scenes'][-1]['weight'])
finish()
