# The scenes and their shots (lib/classes/scenes.py), without an LLM
import os, re, json

from typing import Any
from check import error_of, finish, ok, root_dir, work_dir, without_tts

without_tts()

from lib.classes.story import Story
from lib.classes.dialogue import Dialogue
from lib.classes.scenes import Scenes
from lib.classes.llm_engine import LLMTruncated
from lib.conf_llm import story_shots_schema
from lib.lang import legends

# the scenes without any LLM: python t_scenes.py
_Scenes = Scenes
_n = [0]

class Scenes(_Scenes):
    def __init__(self, story:Any, chapters:list, cache_path:str='')->None:
        _n[0] += 1
        path = f'{work_dir}/tsc_{_n[0]}.cache'
        if os.path.exists(path):
            os.unlink(path)
        super().__init__(story, chapters, path)

people = [{"name": 'Alice', "aliases": ['Al'], "mentions": 9}, {"name": 'Bob', "mentions": 5}, {"name": 'Tim', "keep": False}]

def story(scenes:tuple|list=(), places:tuple|list=())->Any:
    st = Story(f'{work_dir}/ts.json', '')
    st.data.update({"characters": [Story.character(c) for c in people], "places": [Story.place(p) for p in places]})
    st.data['scenes'] = [Story.scene(x, st.data['characters']) for x in scenes]
    st.tidy_scenes()
    return st

class Fake:
    # scenes every `every` pieces, a shot per piece; short: stops after 3 shots; cut: truncated above 10 pieces
    label = 'fake'

    def __init__(self, every:int=10, mode:str='')->None:
        self.every, self.mode, self.calls, self.prompts = every, mode, 0, []

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None)->Any:
        self.calls += 1
        self.prompts.append(prompt)
        n = len(re.findall(r'\[\d+\] ', prompt.split('"""')[1]))
        if 'into scenes' in prompt:
            if self.mode == 'noscene':
                raise ValueError('no')
            return {
                "goes_on": '(none' not in prompt.split('just before')[1][:60],
                "scenes": [{
                    "first": i,
                    "begins": '',
                    "title": f'T{i}',
                    "place": f'P{i % 2}',
                    "look": 'l' * (i % 5),
                    "time": str(i),
                    "mood": 'm',
                    "characters": ['Alice', 'Tim', 'Zed']
                } for i in range(1, n + 1, self.every)]
            }
        if self.mode == 'fail':
            raise ValueError('no')
        if self.mode == 'cut' and n > 10:
            raise LLMTruncated()
        if self.mode == 'lazy' and n > 7:
            return {"shots": [{"first": 1}]}
        last = min(n, 3) if self.mode == 'short' else n
        return {
            "shots": [{
                "first": i,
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

def read(chapters:list, st:Any=None, **k)->Any:
    if st is None:
        st = story()
        say(st, chapters)
    sc = Scenes(st, chapters, f'{work_dir}/ts.cache')
    if os.path.exists(f'{work_dir}/ts.cache'):
        os.unlink(f'{work_dir}/ts.cache')
    llm = Fake(**k)
    w = []
    sc.read(llm, 't', 'English', lambda s, d: None, w.append)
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
shown = next(prompt for prompt in llm.prompts if 'into shots' in prompt).split('"""')[1]
ok('the LLM is told who speaks', '[1] (Alice) “Chapter 0 sentence 0,” said Alice.' in shown and '[2] Chapter 0 sentence 1, said Alice.' in shown, shown[:300])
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
c2[0]['sentences'].insert(9, 'A few new words.')
sc4 = Scenes(again, [{"keep": True, "sentences": ['Entirely new words here.', 'And more of them.']}] + c2)
ok('only the new chapter is read', [(c, p['start'], p['end']) for c, ps in enumerate(sc4.parts) for p in ps if p['scene'] is None] == [(0, 0, 2)])
sc4.read(Fake(), 't', 'English', lambda s, d: None, print)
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
sc6.again()
sc6.read(Fake(every=4), 't', 'English', lambda s, d: None, print)
ok('locked untouched', keep in [json.dumps(s) for s in again.data['scenes']] and covered(sc6) and (len(again.data['scenes']) > len(st.data['scenes'])))
again.load()
target = again.data['scenes'][1]
target['title'] = 'Mine'
sc7 = Scenes(again, ch(40, 30))
sc7.again(target['id'])
f = Fake()
sc7.read(f, 't', 'English', lambda s, d: None, print)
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
n = len(S0)
nid = Scenes.cut_scene(S0, S0[0]['shots'][4]['id'])
ok('cut scene', len(S0) == n + 1 and S0[1]['id'] == nid and (len(S0[0]['shots']) == 4) and S0[0]['locked'] and S0[1]['locked'])
ok('join scene', Scenes.join_scene(S0, nid) == S0[0]['id'] and len(S0) == n and (len(S0[0]['shots']) == 10))
bid = Scenes.join_shot(S0, S0[0]['shots'][1]['id'])
ok('join shot', len(S0[0]['shots']) == 9 and len(S0[0]['shots'][0]['sentences']) == 2)
cid = Scenes.cut_shot(S0, bid, 1)
ok('cut shot', len(S0[0]['shots']) == 10 and S0[0]['shots'][1]['id'] == cid and ([len(h['sentences']) for h in S0[0]['shots'][:2]] == [1, 1]))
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
sc.read(fake, 'T', 'English', lambda share, desc: None, print)
shots = [x for scene in st.data['scenes'] for x in scene['shots']]
found = [x for x in shots if x['kind'] == 'prompt']
ok('read without the LLM', [(x['seconds'], x['tag'], x['framing'], x['characters'], x['sentences']) for x in found] == [(6.0, 6.0, 'wide', ['Alice'], ['Wide shot of Alice at the sea. Ravens.']), (4, 0.0, 'wide', [], ['a red door'])], found)
ok('it is not asked for the shots of them', not any('Ravens' in x for x in fake.prompts if 'into scenes' not in x) and all(''.join(x['sentences']) for x in shots))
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
ok('the LLM never picks one', 'prompt' not in json.dumps(story_shots_schema(['A'])) and 'speaker' not in json.dumps(story_shots_schema(['A'])))
# two characters in one piece, in one shot, and a shot joined to the one before it
class Lazy(Fake):
    # one shot for all of a few pieces
    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None)->Any:
        answer = super().ask(system, prompt, schema)
        return answer if 'into scenes' in prompt else {"shots": answer['shots'][:1]}

st = story()
said = chapter('Alice came in. Yes, said Alice, no, said Bob. He sat down. Maybe, he said.')
st.data['dialogue'] = [Dialogue.line(1, who, words, [[a, a + len(words)]]) for who, words, a in (('Alice', 'Yes', 11), ('Bob', 'no', 23), ('Bob', 'Maybe', 41))]
sc = Scenes(st, said)
ok('cut where another one speaks', sc.texts[0] == ['Alice came in.', 'Yes, said Alice,', 'no, said Bob.', 'He sat down.', 'Maybe, he said.'], sc.texts[0])
sc.read(Lazy(), 't', 'English', lambda s, d: None, print)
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
finish()
