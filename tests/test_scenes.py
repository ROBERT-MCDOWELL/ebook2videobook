# The scenes and their shots (lib/classes/scenes.py), without an LLM
import os, re, json

from typing import Any
from check import error_of, finish, ok, root_dir, work_dir, without_tts

without_tts()

from lib.classes.story import Story
from lib.classes.dialogue import Dialogue
from lib.classes.scenes import Scenes
from lib.classes.script import Script
from lib.classes.llm_engine import LLMTruncated
from lib.conf_llm import story_shots_schema
from lib.lang import legends

_Scenes = Scenes
_n = [0]

class Scenes(_Scenes):
    def __init__(self, story:Any, chapters:list, cache_path:str='')->None:
        _n[0] += 1
        path = f'{work_dir}/tsc_{_n[0]}.cache'
        if os.path.exists(path):
            os.unlink(path)
        super().__init__(story, chapters, path)

    def cut_shots(self, c:int, start:int, end:int)->list:
        # one for each piece of text, how they are really cut is tried on its own
        return [(i, i + 1) for i in range(start, end)]

people = [{"name": 'Alice', "aliases": ['Al'], "mentions": 9}, {"name": 'Bob', "mentions": 5}, {"name": 'Tim', "keep": False}]

def story(scenes:tuple|list=(), places:tuple|list=())->Any:
    st = Story(f'{work_dir}/ts.json', '')
    st.data.update({"characters": [Story.character(c) for c in people], "places": [Story.place(p) for p in places]})
    st.data['scenes'] = [Story.scene(x, st.data['characters']) for x in scenes]
    st.tidy_scenes()
    return st

class Fake:
    # scenes every `every` paragraphs; short: stops after 3 shots; cut: truncated above 4 shots; lazy: no shot when there are several
    label = 'fake'

    def __init__(self, every:int=3, mode:str='')->None:
        self.every, self.mode, self.calls, self.scenes, self.prompts = every, mode, 0, 0, []

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None)->Any:
        self.calls += 1
        self.prompts.append(prompt)
        n = len(re.findall(r'\[\d+\] ', prompt.split('"""')[1]))
        if 'into scenes' in prompt:
            if self.mode == 'noscene':
                raise ValueError('no')
            return {
                "goes_on": '(none' not in prompt.split('just before')[1][:60],
                "scenes": [{"first": i, "begins": '', "place": f'P{i % 2}', "time": str(i)} for i in range(1, n + 1, self.every)]
            }
        if 'are one scene' in prompt:
            if self.mode == 'noscene':
                raise ValueError('no')
            self.scenes += 1
            i = self.scenes
            return {
                "title": f'T{i}', "summary": f'E{i}', "place": f'P{i % 2}', "look": 'l' * (i % 5), "time": str(i), "mood": 'm', "characters": ['Alice', 'Tim', 'Zed'], "staging": f'S{i}'
            }
        if self.mode == 'fail':
            raise ValueError('no')
        if self.mode == 'cut' and n > 4:
            raise LLMTruncated()
        if self.mode == 'lazy' and n > 1:
            return {"shots": []}
        last = min(n, 3) if self.mode == 'short' else n
        return {
            "shots": [{
                "shot": i,
                "thought": i == 3,
                "characters": ['Bob', 'Zed'],
                "framing": 'wide',
                "action": 'a'
            } for i in range(1, last + 1)]
        }

text = lambda c, n: [f'Chapter {c} sentence {i}, said Alice.' + (' [pause]' if i % 4 == 0 else '') for i in range(n)]

def say(st:Any, chapters:list)->None:
    # Alice says the first words of one sentence out of two
    for c, chapter in enumerate(chapters):
        position = 0
        for i, sentence in enumerate(chapter['sentences']):
            words = sentence.split(',')[0]
            if i % 2 == 0:
                st.data['dialogue'].append(Dialogue.line(c + 1, 'Alice', words, [[position, position + len(Story.letters(words))]]))
            position += len(Story.letters(Story.plain(sentence)))

def covered(sc:Any)->Any:
    return all([t for p in parts for h in (p['scene'] or {"shots": []})['shots'] for t in h['sentences']] == sc.texts[c] for c, parts in enumerate(sc.parts) if sc.keep[c])

def read_all(sc:Any, llm:Any, warn:Any=print)->None:
    # the scenes, then their shots: two steps for the user
    sc.read_scenes(llm, 't', 'English', lambda s, d: None, warn)
    sc.read(llm, 't', 'English', lambda s, d: None, warn)

def read(chapters:list, st:Any=None, **k)->Any:
    if st is None:
        st = story()
        say(st, chapters)
    sc = Scenes(st, chapters, f'{work_dir}/ts.cache')
    if os.path.exists(f'{work_dir}/ts.cache'):
        os.unlink(f'{work_dir}/ts.cache')
    llm = Fake(**k)
    w = []
    read_all(sc, llm, w.append)
    return st, sc, llm, w

ch = lambda *n: [{"keep": True, "sentences": text(c, x)} for c, x in enumerate(n)]
for mode in ('', 'short', 'cut', 'lazy', 'fail', 'noscene'):
    st, sc, llm, w = read(ch(40, 300, 3), mode=mode)
    ok(
        f"all the text in order, {mode or 'good'} LLM",
        covered(sc) and (not sc.todo()),
        (len(st.data['scenes']), sum(len(x['shots']) for x in st.data['scenes']), llm.calls, w)
    )
st, sc, llm, w = read(ch(40, 30))
x = st.data['scenes'][0]
ok('names checked', x['characters'] == ['Alice'] and x['shots'][0]['characters'] == ['Alice'], (x['characters'], x['shots'][0]['characters']))
ok('who speaks is in the dialogue', [(h['kind'], h['speaker'], h['spoken']) for h in x['shots'][:4]] == [
    ('speech', 'Alice', 'Chapter 0 sentence 0'), ('narration', '', ''), ('thought', 'Alice', 'Chapter 0 sentence 2'), ('narration', '', '')
], [(h['kind'], h['speaker'], h['spoken']) for h in x['shots'][:4]])
asked = next(prompt for prompt in llm.prompts if 'already cut' in prompt)
shown = asked.split('"""')[1]
ok('the LLM is told who speaks', '[1] (Alice) “Chapter 0 sentence 0,” said Alice.' in shown and '[2] Chapter 0 sentence 1, said Alice.' in shown, shown[:300])
for mode, want in (('', ['1-12 of the 40', '13-24 of the 40', '25-36 of the 40', '37-40 of the 40']), ('short', [f'{i}-{min(i + 11 - (i - 1) % 12, 40)} of the 40' for i in range(1, 41, 3)]), ('lazy', None)):
    parts = [re.search(r'The shots (.*?) of the scene', prompt).group(1) for prompt in read(ch(40), every=99, mode=mode)[2].prompts if 'already cut' in prompt]
    ok(f"which part of the scene, {mode or 'good'} LLM", parts == want if want else [part for part in parts if len(set(part.split(' ')[0].split('-'))) == 1] == [f'{i}-{i} of the 40' for i in range(1, 41)], parts)
ok('and how the scene is played', 'How it is played: S1' in asked and x['staging'] == 'S1', asked[:300])
ok(
    'chapters',
    {s['chapter'] for s in st.data['scenes']} == {1, 2} and len({s['id'] for s in st.data['scenes']} | {h['id'] for s in st.data['scenes'] for h in s['shots']}) == len(st.data['scenes']) + sum(len(s['shots']) for s in st.data['scenes'])
)
ok('longest look kept', max(len(p['look']) for p in st.data['places']) >= 1)
st.save()
again = Story(f'{work_dir}/ts.json', '')
again.load()
ok('file as it was', again.data == st.data)
sc2 = Scenes(again, ch(40, 30))
sc2.store()
ok('nothing to read again, same scenes', not sc2.todo() and again.data['scenes'] == st.data['scenes'])
# other cutting of the same text
other = [{"keep": True, "sentences": [' '.join(text(c, n)[i:i + 3]) for i in range(0, n, 3)]} for c, n in enumerate((40, 30))]
sc3 = Scenes(again, other)
ok('text joined otherwise', not sc3.todo() and covered(sc3))
comma = [{"keep": True, "sentences": [p for s in text(c, n) for p in re.split('(?<=,) ', s)]} for c, n in enumerate((40, 30))]
sc3 = Scenes(again, comma)
sc3.store()
ok('text cut finer', not sc3.todo() and covered(sc3) and (len(again.data['scenes']) == len(st.data['scenes'])))
# a corrected sentence, a new chapter in front, a chapter left out
again.load()
c2 = ch(40, 30)
c2[0]['sentences'][5] = 'Chapter 0 sentence five, said Alice.'
c2[0]['sentences'].insert(7, 'A few new words.')
sc4 = Scenes(again, [{"keep": True, "sentences": ['Entirely new words here.', 'And more of them.']}] + c2)
ok('only the new chapter is read', [(c, p['start'], p['end']) for c, ps in enumerate(sc4.parts) for p in ps if p['scene'] is None] == [(0, 0, 2)])
read_all(sc4, Fake())
ok(
    'chapter numbers follow',
    covered(sc4) and [s['chapter'] for s in again.data['scenes']] == sorted(s['chapter'] for s in again.data['scenes']) and (again.data['scenes'][-1]['chapter'] == 3)
)
again.load()
c3 = ch(40, 30)
c3[0]['keep'] = False
sc5 = Scenes(again, c3)
sc5.store()
ok('left out chapter keeps its scenes', not sc5.todo() and len(again.data['scenes']) == len(st.data['scenes']))
# locked scenes, all read again, one read again
again.load()
again.data['scenes'][1]['locked'] = True
keep = json.dumps(again.data['scenes'][1])
sc6 = Scenes(again, ch(40, 30))
sc6.again_scenes()
read_all(sc6, Fake(every=2))
ok('locked untouched', keep in [json.dumps(s) for s in again.data['scenes']] and covered(sc6) and (len(again.data['scenes']) > len(st.data['scenes'])))
again.load()
target = again.data['scenes'][1]
target['title'] = 'Mine'
sc7 = Scenes(again, ch(40, 30))
sc7.again(target['id'])
f = Fake()
read_all(sc7, f)
ok(
    'one scene again',
    f.calls == 1 and 'Scene: Mine' in f.prompts[0] and covered(sc7) and ([s['id'] for s in again.data['scenes']] == [s['id'] for s in st.data['scenes']])
)
again.load()
again.data['scenes'][0]['locked'] = True
sc8 = Scenes(again, [{"keep": True, "sentences": ['Another book.']}])
ok('lost locked scenes told', sc8.lost == 1)
# audio sentences
sc = Scenes(st, ch(40, 30))
a = sc.sentences(0, 125, 166, ch(40, 30)[0]['sentences'])
ok('audio already per shot: untouched', a == ch(40, 30)[0]['sentences'])
big = other[0]['sentences']
sc = Scenes(st, other)
a = sc.sentences(0, 125, 166, big)
ok('one audio per shot', len(a) == 40 and ''.join(a).count('[pause]') == 10)
b = sc.sentences(0, 125, 166, a)
ok('stable', a == b)
s1 = st.data['scenes'][0]
Scenes.join_shot(st.data['scenes'], s1['shots'][1]['id'])
sc = Scenes(st, ch(40, 30))
a = sc.sentences(0, 125, 166, big)
ok('joined shot: one audio', len(a) == 39 and max(map(len, a)) <= 166)
# corrections
st, sc, _, _ = read(ch(40))
S0 = st.data['scenes']
n, size = len(S0), len(S0[0]['shots'])
nid = Scenes.cut_scene(S0, S0[0]['shots'][4]['id'])
ok('cut scene', len(S0) == n + 1 and S0[1]['id'] == nid and (len(S0[0]['shots']) == 4) and S0[0]['locked'] and S0[1]['locked'])
ok('join scene', Scenes.join_scene(S0, nid) == S0[0]['id'] and n > 2 and len(S0) == n and len(S0[0]['shots']) == size)
bid = Scenes.join_shot(S0, S0[0]['shots'][1]['id'])
ok('join shot', len(S0[0]['shots']) == size - 1 and len(S0[0]['shots'][0]['sentences']) == 2)
cid = Scenes.cut_shot(S0, bid, 1)
ok('cut shot', len(S0[0]['shots']) == size and S0[0]['shots'][1]['id'] == cid and ([len(h['sentences']) for h in S0[0]['shots'][:2]] == [1, 1]))
ok(
    'refused',
    all(error_of(f) for f in (
        lambda: Scenes.cut_shot(S0, cid, 0),
        lambda: Scenes.join_shot(S0, bid),
        lambda: Scenes.cut_scene(S0, bid),
        lambda: Scenes.join_scene(S0, S0[0]['id'])
    ))
)
st2, _, _, _ = read(ch(5, 5))
ok('no join over chapters', error_of(lambda: Scenes.join_scene(st2.data['scenes'], st2.data['scenes'][1]['id'])))
r = story(
    [{"characters": ['Alice', 'Bob'], "shots": [{"sentences": ['a b'], "speaker": 'Bob', "characters": ['Bob', 'Alice']}, {"sentences": ['c'], "speaker": 'Alice'}]}]
)
r.rename({"Alice": 'Alicia', "Bob": None})
R = r.data['scenes'][0]
ok('renamed, gone', R['characters'] == ['Alicia'] and [h['speaker'] for h in R['shots']] == ['?', 'Alicia'] and (R['shots'][0]['characters'] == ['Alicia']))
# a file edited by hand
C = [Story.character(c) for c in people]
H = {"sentences": ['No, said Alice.']}
ok('alias resolved, default kind', Story.shot({**H, "speaker": 'al'}, C)['speaker'] == 'Alice' and Story.shot({**H, "speaker": 'al'}, C)['kind'] == 'speech')
for name, f in (
    ('unknown name', lambda: Story.shot({**H, "speaker": 'Zed'}, C)),
    ('bad kind', lambda: Story.shot({**H, "kind": 'song'}, C)),
    ('spoken not there', lambda: Story.shot({**H, "speaker": 'Alice', "spoken": 'Yes indeed'}, C)),
    ('no sentences', lambda: Story.shot({}, C)),
    ('no shots', lambda: Story.scene({"title": 'x'}, C)),
    ('deep', lambda: Story.scene({"shots": [H, {**H, "framing": 'x'}]}, C)),
    ('place', lambda: Story.place({}))
):
    e = error_of(f)
    ok(name, e, e)
json.dump({"characters": people, "scenes": [{"title": 'ok', "shots": [H, {**H, "characters": ['Zed']}]}]}, open(f'{work_dir}/ts.json', 'w'))
ok('a shot of nobody known', 'Zed' in error_of(lambda: Story(f'{work_dir}/ts.json', '').load()))
json.dump(
    {
        "characters": people,
        "scenes": [
            {"id": 'a', "place": 'the garden', "shots": [{**H, "id": 'b'}, {**H, "id": 'b'}]},
            {"place": 'The Garden', "shots": [H]},
            {"shots": [{"sentences": []}]}
        ]
    },
    open(f'{work_dir}/ts.json', 'w')
)
t = Story(f'{work_dir}/ts.json', '')
t.load()
ok(
    'copied shot gets its own id, one place, empty scene gone',
    len({h['id'] for h in t.data['scenes'][0]['shots']}) == 2 and len(t.data['places']) == 1 and (t.data['scenes'][1]['place'] == 'the garden') and (len(t.data['scenes']) == 2)
)
# random cuts of a real text: nothing lost, tags kept
b = json.load(open(f'{root_dir}/tests/alice.json', encoding='utf-8'))['blocks'][0]['sentences']
ok('real text whole', re.sub(r'\s', '', ''.join(Scenes.cut(b))) == re.sub(r'\s', '', ''.join(b)))
jp = ['吾輩は猫である。名前はまだ無い。「何だ。」と言った。', '次。']
st, sc, _, _ = read([{"keep": True, "sentences": jp}], every=99)
Scenes.join_shot(st.data['scenes'], st.data['scenes'][0]['shots'][1]['id'])
ok('japanese joined without spaces', Scenes(st, [{"keep": True, "sentences": jp}]).sentences(0, 50, 70, ['x'])[0] == '吾輩は猫である。名前はまだ無い。')
items = Scenes._items(
    {"shots": [{"first": 3, "begins": 'x'}, {"first": 2, "begins": 'Three little'}, {"first": 4, "begins": 'nothing'}, {"first": 4}, {"first": 99}]},
    'shots',
    ['One a', 'Two b', 'Three little pigs', 'Four', 'Five']
)
ok('numbers corrected by the words', [i['first'] for i in items] == [1, 3, 4], [i['first'] for i in items])
s = story(
    [
        {
            "shots": [
                {"sentences": ['No, said Alice.', 'Yes, she said, of course.'], "speaker": 'Alice', "spoken": 'No … Yes … of course'},
                {"sentences": ['Go away! he cried.'], "speaker": 'Alice', "spoken": 'Go away!'}
            ]
        }
    ]
).data['scenes']
n = Scenes.cut_shot(s, s[0]['shots'][0]['id'], 1)
ok('spoken follows a cut', [h['spoken'] for h in s[0]['shots']] == ['No', 'Yes … of course.', 'Go away!'], [h['spoken'] for h in s[0]['shots']])
Scenes.join_shot(s, n)
ok('and a join', s[0]['shots'][0]['spoken'] == 'No … Yes … of course.', s[0]['shots'][0]['spoken'])
Scenes.join_shot(s, s[0]['shots'][1]['id'])
ok('and another', s[0]['shots'][0]['spoken'] == 'No … Yes … of course. Go away!', s[0]['shots'][0]['spoken'])
# shots nobody reads
s = story([{"shots": [{"sentences": ['One.', 'Two.']}, {"sentences": ['Yes.'], "speaker": 'Alice', "kind": 'speech'}, {"kind": 'prompt', "seconds": 9, "sentences": ['x' * 100, 'y' * 100]}]}]).data['scenes']
n = Scenes.cut_shot(s, s[0]['shots'][2]['id'], 1)
ok('prompt cut: seconds of each part', [x['seconds'] for x in s[0]['shots'][2:]] == [5.0, 5.0], s[0]['shots'][2:])
Scenes.join_shot(s, n)
ok('prompt joined: both', s[0]['shots'][2]['seconds'] == 10.0)
Scenes.prompt_scene(s, s[0]['id'])
ok('scene silenced, not its speeches', [x['kind'] for x in s[0]['shots']] == ['prompt', 'speech', 'prompt'] and s[0]['shots'][0]['seconds'] == 4 and s[0]['shots'][2]['seconds'] == 10.0 and s[0]['locked'])
Scenes.prompt_scene(s, s[0]['id'])
ok('and read again', [x['kind'] for x in s[0]['shots']] == ['narration', 'speech', 'narration'] and not any('seconds' in x for x in s[0]['shots']))
# the [prompt] tags of the ebook
chapter = lambda text: [{"keep": True, "sentences": [text]}]
tagged = 'One is here. Alice left. [prompt:6]Wide shot of Alice at the sea. Ravens.[/prompt] Two came [prompt]a red door[/prompt] and left.'
ok('pieces of their own', Scenes.cut([tagged]) == ['One is here.', 'Alice left.', '[prompt:6]Wide shot of Alice at the sea. Ravens.[/prompt]', 'Two came', '[prompt]a red door[/prompt]', 'and left.'], Scenes.cut([tagged]))
ok('with the comma after it', Scenes.cut(['He saw [prompt]fog[/prompt], then rain.']) == ['He saw', '[prompt]fog[/prompt],', 'then rain.'], Scenes.cut(['He saw [prompt]fog[/prompt], then rain.']))
ok('no full stop after its own', Scenes.plain('[prompt]Ravens.[/prompt] .') == 'Ravens.' and Scenes.plain('He left . . .') == 'He left . . .', Scenes.plain('[prompt]Ravens.[/prompt] .'))
ok('none in a voice', Scenes.cut(['[voice:/a.wav]He saw [prompt]fog[/prompt] there.[/voice]']) == ['[voice:/a.wav]He saw [prompt]fog[/prompt] there.[/voice]'])
st, fake = story(), Fake()
sc = Scenes(st, chapter(tagged))
read_all(sc, fake)
shots = [x for scene in st.data['scenes'] for x in scene['shots']]
found = [x for x in shots if x['kind'] == 'prompt']
ok('read without the LLM', [(x['seconds'], x['tag'], x['framing'], x['characters'], x['sentences']) for x in found] == [(6.0, 6.0, 'wide', ['Alice'], ['Wide shot of Alice at the sea. Ravens.']), (4, 0.0, 'wide', [], ['a red door'])], found)
ok('it is not asked for the shots of them', not any('Ravens' in x for x in fake.prompts if 'already cut' in x) and all(''.join(x['sentences']) for x in shots))
st.save()
again = Story(st.path, '')
again.load()
ok('in the file', [x.get('tag') for scene in again.data['scenes'] for x in scene['shots'] if x['kind'] == 'prompt'] == [6.0, 0.0])
# put in, changed and taken off once the shots are read
st = story([{"shots": [{"sentences": ['One.', 'Two.', 'Three.', 'Four.'], "characters": ['Bob'], "action": 'Bob walks', "picture": {"file": 'x.jpg'}}]}])
kinds = lambda text: (Scenes(st, chapter(text)).store(), [(x['kind'], x.get('seconds'), ' '.join(x['sentences'])) for x in st.data['scenes'][0]['shots']])[1]
r = kinds('One. [prompt:5]Two.[/prompt] Three. Four.')
ok('put in: a shot of its own', r == [('narration', None, 'One.'), ('prompt', 5.0, 'Two.'), ('narration', None, 'Three. Four.')], r)
shots = st.data['scenes'][0]['shots']
ok('around it: the sheet of the shot, drawn on their own', shots[2]['action'] == 'Bob walks' and shots[0]['picture']['file'] == 'x.jpg' and 'picture' not in shots[2] and len({x['id'] for x in shots}) == 3)
shots[1]['seconds'] = 9.0
ok('the seconds of the user stay', kinds('One. [prompt:5]Two.[/prompt] Three. Four.')[1][1] == 9.0)
ok('the ones of the ebook changed: they count', kinds('One. [prompt:7]Two.[/prompt] Three. Four.')[1][1] == 7.0)
ok('longer than a shot can be', kinds('One. [prompt:900]Two.[/prompt] Three. Four.')[1][1] == 60.0)
ok('not joined to what is read', legends['error_scenes_prompt_tag'] in error_of(lambda: Scenes.join_shot(st.data['scenes'], shots[1]['id'])) and len(st.data['scenes'][0]['shots']) == 3)
ok('the user cannot have it read there', Story.shot({**shots[1], "kind": 'narration'}, st.data['characters'])['kind'] == 'prompt')
Scenes.prompt_scene(st.data['scenes'], st.data['scenes'][0]['id'])
Scenes.prompt_scene(st.data['scenes'], st.data['scenes'][0]['id'])
ok('nor with the button of the scene', [x['kind'] for x in st.data['scenes'][0]['shots']] == ['narration', 'prompt', 'narration'])
r = kinds('One. Two. Three. Four.')
ok('taken off: read again', [x[0] for x in r] == ['narration'] * 3 and not any('tag' in x or 'seconds' in x for x in st.data['scenes'][0]['shots']), r)
s = story([{"shots": [{"kind": 'prompt', "tag": 12, "seconds": 12, "sentences": ['One.', 'Two.']}]}]).data['scenes']
Scenes.cut_shot(s, s[0]['shots'][0]['id'], 1)
st = story(s)
r = kinds('[prompt:12]One.[/prompt] [prompt:0]Two.[/prompt]')
ok('cut in two: two prompts', r == [('prompt', 4, 'One.'), ('prompt', 4, 'Two.')], r)
ok('its first name', Story.shot({"kind": 'silent', "sentences": ['Fog.']}, [])['kind'] == 'prompt')
ok('the LLM never picks one', 'prompt' not in json.dumps(story_shots_schema(['A'], 3)) and 'speaker' not in json.dumps(story_shots_schema(['A'], 3)))
# two characters in one piece, in one shot, and a shot joined to the one before it
st = story()
said = chapter('Alice came in. Yes, said Alice, no, said Bob. He sat down. Maybe, he said.')
st.data['dialogue'] = [Dialogue.line(1, who, words, [[a, a + len(words)]]) for who, words, a in (('Alice', 'Yes', 11), ('Bob', 'no', 23), ('Bob', 'Maybe', 41))]
sc = _Scenes(st, said, f'{work_dir}/tsaid.cache')
ok('cut where another one speaks', sc.texts[0] == ['Alice came in.', 'Yes, said Alice,', 'no, said Bob.', 'He sat down.', 'Maybe, he said.'], sc.texts[0])
read_all(sc, Fake())
shots = st.data['scenes'][0]['shots']
r = [(x['speaker'], x['spoken'], ' '.join(x['sentences'])) for x in shots]
ok('a shot has one speaker', r == [('Alice', 'Yes', 'Alice came in. Yes, said Alice,'), ('Bob', 'no … Maybe', 'no, said Bob. He sat down. Maybe, he said.')], r)
ok('stable', (Scenes(st, said).store(), [x['id'] for x in st.data['scenes'][0]['shots']])[1] == [x['id'] for x in shots])
s = story([{"shots": [{"sentences": ['He came.']}, {"sentences": ['Yes, he said.'], "speaker": 'Bob', "spoken": 'Yes'}, {"sentences": ['It rained.']}]}]).data['scenes']
Scenes.join_shot(s, s[0]['shots'][1]['id'])
ok('the narrator, then somebody', (s[0]['shots'][0]['kind'], s[0]['shots'][0]['speaker'], s[0]['shots'][0]['spoken']) == ('speech', 'Bob', 'Yes'), s[0]['shots'][0])
s = story([{"shots": [{"sentences": ['Yes.'], "speaker": 'Bob'}, {"sentences": ['It rained.']}]}]).data['scenes']
Scenes.join_shot(s, s[0]['shots'][1]['id'])
ok('the narrator after a speech does not speak for them', s[0]['shots'][0]['spoken'] == 'Yes.', s[0]['shots'][0])
# the shots cut by the text: about 6 seconds each, 13 letters a second
def cuts(sentences:list, lines:tuple|list=())->list:
    # lines: [(who, words)] of the dialogue. The number of each sentence, by shot
    st = story()
    text = Story.letters(' '.join(Story.plain(sentence) for sentence in sentences))
    for who, words in lines:
        start = text.index(Story.letters(words))
        st.data['dialogue'].append(Dialogue.line(1, who, words, [[start, start + len(Story.letters(words))]]))
    sc = _Scenes(st, [{"keep": True, "sentences": sentences}], f'{work_dir}/tcut.cache')
    ok('one piece a sentence', len(sc.texts[0]) == len(sentences), sc.texts[0])
    found = sc.cut_shots(0, 0, len(sentences))
    ok('no piece lost', [i for first, last in found for i in range(first, last)] == list(range(len(sentences))), found)
    return [list(range(first, last)) for first, last in found]

line = lambda name, seconds: f"{name}{'a' * (round(seconds * 13) - len(name))}."
ok('seconds', (round(Scenes.seconds(line('A', 4))), round(Scenes.seconds('何' * 13)), Scenes.seconds('')) == (4, 3, 0))
r = cuts([line(name, 2) for name in 'ABCDEF'])
ok('short sentences together', r == [[0, 1, 2], [3, 4, 5]], r)
r = cuts([line('A', 30), line('B', 1), line('C', 6)])
ok('a long sentence is a long shot', r[0] == [0], r)
r = cuts([line('A', 2) + ' [pause]', line('B', 2), line('C', 2), line('D', 2) + ' [pause]', line('E', 5)])
ok('rather where a paragraph ends', r == [[0], [1, 2, 3], [4]] or r == [[0, 1, 2, 3], [4]], r)
r = cuts([line('A', 1), line('B', 1), line('C', 1)], [('Alice', line('A', 1)), ('Bob', line('B', 1)), ('Alice', line('C', 1))])
ok('never two speakers', r == [[0], [1], [2]], r)
r = cuts([line('A', 3), line('B', 2) + ' [pause]', line('C', 5)], [('Alice', line('A', 3))])
ok('a gesture goes with the words', r == [[0, 1], [2]], r)
r = cuts([line('A', 6)[:-1] + ',', line('B', 2), line('C', 4)], [('Alice', line('C', 4))])
ok('not inside a sentence', r == [[0, 1], [2]], r)
r = cuts([line(name, 3) for name in 'ABCDEFGH'], [('Alice', line(name, 3)) for name in 'ABCDEFGH'])
ok('a long speech in several shots', r == [[0, 1], [2, 3], [4, 5], [6, 7]], r)
# how near they are seen
shots = lambda *framings: [{"kind": 'narration', "framing": framing, "characters": list(names)} for framing, names in framings]
r = shots(('close-up', 'A'), ('close-up', 'A'), ('close-up', 'A'), ('close-up', 'B'), ('wide', ''), ('wide', ''))
_Scenes._vary(r, range(6))
ok('opens wide, no jump', [x['framing'] for x in r] == ['wide', 'close-up', 'medium', 'close-up', 'wide', 'wide'], [x['framing'] for x in r])
# the script
s = story([
    {"title": 'Tea', "place": 'The garden', "time": 'morning', "staging": 'ALICE sits.', "shots": [
        {"sentences": ['No, said Alice, never!'], "speaker": 'Alice', "spoken": 'No … never!', "framing": 'close-up', "action": 'Alice frowns *hard*'},
        {"sentences": ['Hm.'], "speaker": 'Bob', "kind": 'thought'}, {"sentences": ['It rained.']}, {"sentences": ['a red_door'], "kind": 'prompt', "framing": 'detail'}
    ]},
    {"chapter": 2, "shots": [{"sentences": ['Left out.']}]}, {"chapter": 3, "shots": [{"sentences": ['Go!'], "speaker": '?'}]}
])
r = Script.fountain(s, [1, 3], 'T', 'W')
ok('the script', r == """Title: T
Source: W

# 1

.The garden - morning

= Tea

!ALICE sits.

!1. Close-up: Alice frowns \\*hard\\*

@Alice
No,

@Narrator (V.O.)
said Alice,

@Alice
never!

!2. Medium

@Bob (V.O.)
Hm.

!3. Medium

@Narrator (V.O.)
It rained.

!4. Detail: a red\\_door

# 2

.-

!1. Medium

@Somebody else
Go!
""", r)
# where the scenes start, then each one on its own
class Director(Fake):
    # cuts: the scenes of each request, sheet: what it tells about each one
    def __init__(self, cuts:list, sheet:Any)->None:
        super().__init__()
        self.cuts, self.sheet = cuts, sheet

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None)->Any:
        if 'into scenes' in prompt:
            self.prompts.append(prompt)
            goes_on, places = self.cuts.pop(0)
            return {"goes_on": goes_on, "scenes": [{"first": i + 1, "begins": '', "place": place, "time": time} for i, (place, time) in enumerate(places)]}
        if 'are one scene' in prompt:
            self.prompts.append(prompt)
            self.scenes += 1
            if self.sheet is None:
                raise ValueError('no')
            return {**dict.fromkeys(('title', 'look', 'time', 'mood'), ''), "characters": ['Alice'], "place": 'Inn', "staging": f'S{self.scenes}', **self.sheet(self.scenes)}
        return super().ask(system, prompt, schema, on_progress)

def direct(sentences:list, cuts:list, sheet:Any)->Any:
    st = story()
    sc = Scenes(st, [{"keep": True, "sentences": sentences}])
    llm, warned = Director(cuts, sheet), []
    read_all(sc, llm, warned.append)
    return st.data['scenes'], llm, sc, warned

told = ['The Red Lion. [pause]'] + [f'Alice went to see all her friends of the village, number {i}. [pause]' for i in range(12)]
s, llm, sc, _ = direct(told, [(False, [('Inn', 'day' if i % 2 else '') for i in range(12)])], lambda i: {})
ok('the same scene again and again is one', len(s) == 1 and len(s[0]['shots']) == 13 and llm.scenes == 1, [len(x['shots']) for x in s])
ok('without the title of the chapter', not any('Red Lion' in x for x in llm.prompts if 'already cut' not in x) and s[0]['shots'][0]['sentences'] == ['The Red Lion.'], llm.prompts[0][:300])
ok('the text is asked about twice, the same words first', llm.prompts[0].split('The scene just before')[0] == llm.prompts[1].split('The scene just before')[0] and 'paragraphs [1] to [12] are' in llm.prompts[1], llm.prompts[1][-1500:])
s, llm, sc, _ = direct(told, [(False, [('Inn', ''), ('Sea', ''), ('Inn', '')])], lambda i: {"place": ('Inn', 'Sea', 'Inn')[i - 1]})
ok('each one with its own text', [(x['place'], x['staging'], len(x['shots'])) for x in s] == [('Inn', 'S1', 2), ('Sea', 'S2', 1), ('Inn', 'S3', 10)], [(x['place'], x['staging'], len(x['shots'])) for x in s])
s, llm, sc, _ = direct(told, [(False, [('Inn', ''), ('Bar', '')])], lambda i: {})
ok('which paragraphs', [re.search(r'paragraphs (.*) are', x).group(1) for x in llm.prompts if 'are one scene' in x] == ['[1] to [1]', '[2] to [12]'])
ok('one place after all', len(s) == 1 and s[0]['staging'] == 'S1 S2', s[0]['staging'])
s, llm, sc, warned = direct(told, [(False, [('Inn', 'night'), ('Sea', '')])], None)
ok('no sheet: the place and the time stay', [(x['place'], x['time'], bool(x['shots'])) for x in s] == [('Inn', 'night', True), ('Sea', '', True)] and len(warned) == 1, warned)
long = [f'{w} [pause]' for w in ['Alice walked along the river and she did not see the time. ' * 100] * 2]
minutes = lambda sc: [round(sc._seconds(0, part['start'], part['end']) / 60, 1) for part in sc.parts[0]]
s, llm, sc, _ = direct(long, [(False, [('River', 'day')]), (True, [('Bank', '')])], lambda i: {"place": 'River' if i % 2 else 'The bank', "look": 'water' if i % 2 else 'grass', "title": f'T{i}', "mood": f'M{i}'})
ok('a long scene is cut, each part has its own sheet', len(s) == llm.scenes > 2 and [x['title'] for x in s] == [f'T{i + 1}' for i in range(len(s))] and covered(sc), [x['title'] for x in s])
ok('about as long as each other, and not too long', max(minutes(sc)) <= 5 and min(minutes(sc)) > 1.5, minutes(sc))
ok('it stays in the same place, whatever the LLM calls it', {(x['place'], x['time']) for x in s} == {('River', 'day')} or {x['place'] for x in s} == {'River'}, [(x['place'], x['time']) for x in s])
ok('which has one sheet', [(x['name'], x['look']) for x in sc.story.data['places']] == [('River', 'water')], sc.story.data['places'])
ok('a long paragraph is several', '[4] ' in llm.prompts[0].split('"""')[1], len(llm.prompts[0]))
s, llm, sc, _ = direct(['Alice sat down and drank her tea near the big window. [pause]'] + long[:1], [(False, [('Inn', ''), ('River', '')])], lambda i: {"place": 'River', "title": f'T{i}', "mood": f'M{i}'})
ok('a few seconds are no scene, the longest one gives its title', s[0]['title'] == 'T2' and s[0]['mood'] == 'M2' and s[0]['staging'] == 'S1 S2' and len(s) == llm.scenes - 1 and covered(sc), [(x['title'], x['staging']) for x in s])
st = story()
talk = [f'{"I will never go there again, said Alice, and neither will you." * 6} [pause]' if i % 3 else f'{"Alice stood up and went to the window of the room. " * 6} [pause]' for i in range(24)]
sc = _Scenes(st, [{"keep": True, "sentences": talk}], '')
sc.dialogue.said = lambda chapter, start, end: {} if 'stood up' in sc.texts[0][sc.starts[0].index(start)] else {"Alice": [[start, end]]}
cuts = sc._cut_long(0, sc._paragraphs(0, 0, len(sc.texts[0])))
ok('rather cut where the narrator tells something', len(cuts) > 2 and cuts[0] == 0 and all(i % 3 == 0 for i in cuts), (cuts, round(sc._seconds(0, 0, len(sc.texts[0])))))
many = [f'Alice went to see all her friends of the village, number {i}. [pause]' for i in range(30)]
s, llm, sc, _ = direct(many, [(False, [('Inn', '')] * 20), (False, [('Inn', '')] * 4 + [('Sea', '')] * 6)], lambda i: {"place": ('Inn', 'Inn', 'Sea')[i - 1]})
ok('a full list: the rest is asked again', [(x['place'], len(x['shots'])) for x in s] == [('Inn', 24), ('Sea', 6)] and covered(sc), [(x['place'], len(x['shots'])) for x in s])
s, llm, sc, _ = direct(told, [(False, [('Inn', ''), ('Inn', 'day'), ('Inn', ''), ('Inn', 'night')])], lambda i: {"time": ('day', 'night')[i - 1]})
ok('a time that is not told is the one before', [(x['time'], len(x['shots'])) for x in s] == [('day', 4), ('night', 9)], [(x['time'], len(x['shots'])) for x in s])
s, llm, sc, _ = direct(told, [(False, [('Inn', ''), ('Bar', '')])], lambda i: {"staging": 'They sit.'})
ok('told once', s[0]['staging'] == 'They sit.', s[0]['staging'])
s, llm, sc, _ = direct(['Come in! [pause]', 'He came.'], [(False, [('Inn', '')])], lambda i: {})
ok('a text of short words has no title', '[2] ' in llm.prompts[0].split('"""')[1] or 'He came.' in llm.prompts[0])
st = story()
opening = ['CHAPTER one. [pause]', 'The Inn. [pause]', 'Come in! said Alice. [pause]', 'He came.']
st.data['dialogue'] = [Dialogue.line(1, 'Alice', 'Come in', [[17, 23]])]
sc = _Scenes(st, [{"keep": True, "sentences": opening}], '')
ok('the title of a chapter is a shot of its own', sc.cut_shots(0, 0, 4) == [(0, 2), (2, 4)] and sc._heading(0) == 2, (sc._heading(0), sc.cut_shots(0, 0, 4)))
told = "Claire entre, Julien pose la lettre sur la table en tremblant, Grand-père entre trempé et s'appuie sur sa canne."
again = 'Claire se tient près de la cheminée, Julien pose la lettre sur la table, Grand-père entre trempé.'
ok('a staging told again', Scenes._played(told, again) == told and Scenes._played(again, told) == told and Scenes._played('', told) == told and Scenes._played(told, '') == told)
ok('a staging that goes on', Scenes._played(told, 'Ils sortent tous dans le jardin sous la pluie.') == f'{told} Ils sortent tous dans le jardin sous la pluie.')

######## what the outline leaves out

st = story()
say(st, ch(40))
sc = Scenes(st, ch(40))
f = Fake()
sc.read_scenes(f, 't', 'English', lambda s, d: None, print)
s = st.data['scenes']
count = len(s[1]['shots'])
first = len(s[0]['shots'])
ok('the scenes first, all their shots are drafts', len(s) == 4 and all(shot.get('draft') and not shot['action'] for scene in s for shot in scene['shots']) and sc.todo() and not sc.todo_scenes() and s[0]['summary'] == 'E1')
s[0]['outline'] = 'leave_out'
Story.pick(s[1], [shot['id'] for i, shot in enumerate(s[1]['shots']) if i not in (3, 4)])
f = Fake()
steps = []
sc.read(f, 't', 'English', lambda share, desc: steps.append(share), print)
ok('only what the movie has is told', not sc.todo() and all(shot.get('draft') for shot in s[0]['shots']) and [i for i, shot in enumerate(s[1]['shots']) if shot.get('draft')] == [3, 4], [i for i, shot in enumerate(s[1]['shots']) if shot.get('draft')])
ok('the text left out is not in the question', len(f.prompts) == 3 and f'sentence {first + 3},' not in f.prompts[0] and f'sentence {first + 5},' in f.prompts[0] and f'The shots 1-{count - 2} of the {count - 2}' in f.prompts[0], f.prompts[0][:300])
ok('how far it is', steps == sorted(steps) and 0 <= steps[0] and steps[-1] <= 1, steps)
ok('all the text is in the file', covered(sc))
sc = Scenes(st, ch(40))
sc.store()
ok('and found again', not sc.todo() and len(Story.shown(st.data['scenes'][1])) == count - 2)
s = st.data['scenes']
Story.pick(s[1], [shot['id'] for i, shot in enumerate(s[1]['shots']) if i != 4])
f = Fake()
sc.read(f, 't', 'English', lambda share, desc: None, print)
ok('a shot back in the movie is asked alone', len(f.prompts) == 1 and f'The shots 4-4 of the {count - 1}' in f.prompts[0] and not sc.todo(), f.prompts[0][:300] if f.prompts else '')
sc.again()
s = st.data['scenes']
ok('the shots again: what is left out stays so', [i for i, shot in enumerate(s[1]['shots']) if not shot.get('keep', True)] == [4] and s[0]['outline'] == 'leave_out' and sc.todo() and covered(sc))
error = error_of(lambda: Scenes.join_shot(s, s[1]['shots'][4]['id']))
ok('not joined over what is left out', error == legends['error_scenes_left_out'] and error_of(lambda: Scenes.join_scene(s, s[1]['id'])) == error and len(s[1]['shots']) == count, error)
new = Scenes.cut_scene(s, s[1]['shots'][5]['id'])
ok('a scene cut in two: each part has its own', [scene['outline'] for scene in s] == ['leave_out', 'shorten', 'keep', 'keep', 'keep'] and len(Story.shown(s[1])) == 4, [scene['outline'] for scene in s])
Scenes.join_scene(s, new)
ok('and joined again', len(s) == 4 and s[1]['outline'] == 'shorten' and len(Story.shown(s[1])) == count - 1 and covered(Scenes(st, ch(40))), [scene['outline'] for scene in s])
for scene in s:
    scene['locked'] = False
s[3]['outline_locked'] = True
ids = [scene['id'] for scene in s]
sc = Scenes(st, ch(40))
sc.again_scenes()
read_all(sc, Fake())
ok('all looked for again, not the ones the user chose', [scene['id'] in ids for scene in st.data['scenes']][-1] and sum(scene['id'] in ids for scene in st.data['scenes']) == 1 and covered(sc), [scene['id'] in ids for scene in st.data['scenes']])
# one chapter only
two = Story(f'{work_dir}/two.json', '')
two.data['characters'] = st.data['characters']
read_all(Scenes(two, ch(40, 30)), Fake(every=2))
ids = {number: [scene['id'] for scene in two.data['scenes'] if scene['chapter'] == number] for number in (1, 2)}
sc = Scenes(two, ch(40, 30))
sc.again_scenes(2)
ok('the scenes of one chapter are looked for again', sc.todo_scenes())
read_all(sc, Fake())
found = {number: [scene['id'] for scene in two.data['scenes'] if scene['chapter'] == number] for number in (1, 2)}
ok('the other chapter keeps its own', found[1] == ids[1] and found[2] and not set(found[2]) & set(ids[2]) and covered(sc), (ids, found))
finish()
