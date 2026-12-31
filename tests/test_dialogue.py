# Who says each line (lib/classes/dialogue.py), without an LLM: what it would answer is made up from the text
import hashlib, json, os, re

from typing import Any
from check import error_of, finish, ok, root_dir, work_dir, without_tts

without_tts()

from lib.classes.dialogue import Dialogue, Source
from lib.classes.scenes import Scenes
from lib.classes.story import Story
from lib.conf_llm import story_first_person_of
from lib.lang import legends

cache = f'{work_dir}/dialogue.jsonl'

class Fake:
    # the speaker of a speech is the one told in names by its first words. people: what the LLM says of a character. called: {words of a
    # passage: [(how the text calls somebody, the name)]}
    label = 'fake'

    def __init__(self, names:dict, people:dict|None=None, teller:str='', told:dict|None=None, is_silent:bool=False, called:dict|None=None)->None:
        self.names, self.people, self.teller, self.told, self.is_silent, self.called = names, people or {}, teller, told or {}, is_silent, called or {}
        # asked: the numbers of the speeches of each passage
        self.calls, self.prompts, self.asked = 0, [], []

    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None, temperature:float=0.2)->Any:
        self.calls += 1
        self.prompts.append(prompt)
        if self.is_silent:
            raise ValueError('no answer')
        fields = schema['properties']
        numbers = [number for number in fields if number.isdigit()]
        if numbers and fields[numbers[0]]['type'] == 'object':
            lines = dict(re.findall(r'^\[(\d+)\] (.*)$', prompt, re.MULTILINE))
            return {number: self.people.get(lines[number], {"gender": 'unknown', "age": 'adult'}) for number in numbers}
        if numbers and fields[numbers[0]]['type'] == 'array':
            return {number: [words for line, words in self.told.items() if f'[{number}] {line}' in prompt] for number in numbers}
        if numbers:
            self.asked.append(numbers)
            passage = prompt[prompt.index('Text, each'):prompt.index('What comes after')]
            answer = {"people": [{"called": called, "name": name} for words, pairs in self.called.items() if words in passage for called, name in pairs]}
            for number in numbers:
                speech = prompt[prompt.rindex(f'[{number}] ') + len(number) + 3:].lstrip('"“«„— ')
                answer[number] = next((name for words, name in self.names.items() if speech.startswith(words)), 'Narrator')
            return answer
        if 'groups' in fields:
            return {"groups": []}
        return {"teller": 'I' if self.teller else 'nobody', "name": self.teller}

def chapter(source:str|None, made:str, text:str|None=None, keep:bool=True, is_translated:bool=False)->dict:
    return {"keep": keep, "text": made if text is None else text, "made": made, "source": source, "is_translated": is_translated}

def read(chapters:list, llm:Fake, story:Story|None=None, is_again:bool=True, language:str='eng')->tuple:
    story = story or Story(f'{work_dir}/d.json', '')
    if is_again and os.path.exists(cache):
        os.unlink(cache)
    warned = []
    Dialogue(story).read(llm, chapters, cache, lambda share, desc: None, warned.append, language)
    return story, warned

def lines(story:Story)->list:
    return [(line['speaker'], line['text']) for line in story.data['dialogue']]

def words(story:Story, texts:list)->list:
    # the letters of each line where its spans say they are
    letters = [Story.letters(Story.plain(text)) for text in texts]
    return [' '.join(letters[line['chapter'] - 1][a:b] for a, b in line['spans']) for line in story.data['dialogue']]

def paragraphs(*texts:str)->dict:
    return chapter('[pause]'.join(texts), '[pause]'.join(re.sub('["“”]', '', text) for text in texts))

######## the text of the ebook

source = Source(f'{work_dir}/source.jsonl')
ok('no file yet', source.texts() == [])
for number, text in ((2, 'one\n"two"'), (5, 'three\ttabs')):
    source.keep(number, text)
ok('every document', source.texts() == ['one\n"two"', 'three\ttabs'], source.texts())
source.keep(0, 'again')
ok('another extraction', source.texts() == ['again'])
for text, count in (
    ('"I am not[break]," he said.[break]"Good," she said.', 2),
    ('"Oh, really?[break]I think so," he said.[break]He left.', 2),
    ('He took the[break]Titanic.[break]It sank.[pause]The end.', 3),
    ('— Oui, dit-il.[break]— Non.[break]— Je sais[break]— dit-il.', 3),
    ('“First.[break]“Second.”[break]Third.', 3),
    ('„Ja“[break]sagte er.[break]»Nein.«[break]»Doch!«', 3),
    ('« Je[break]sais[break]», dit-il.[break]Il part.', 2),
    ('He said,[break]"Hello."[break]Then:[break]"Bye."', 3),
    ('「何だ。」[break]と言った。[break]「はい。」', 3),
    ('CHAPTER I; [pause]"Yes."', 2)
):
    numbers = Dialogue.paragraphs(Dialogue.pieces(text))
    ok(f'paragraphs of {text}', len(set(numbers)) == count, numbers)
stops = [text for text, _ in Dialogue.pieces('Il sourit..[pause]— Où ?.[pause]« Oui. ».[pause]Fin.[break]“No.”.[pause]Well....[pause]Tom.')]
ok('one full stop is enough', stops == ['Il sourit.', '— Où ?', '« Oui. »', 'Fin.', '“No.”', 'Well...', 'Tom.'], stops)
lined = '“One.[break]Two.”[pause]“Three,” he said.[break]He sat down.[break]“Four.”[pause]“Five.”[pause]“Six.”[pause]“Seven.”'
numbers = Dialogue.paragraphs(Dialogue.pieces(lined))
ok('a break is the end of a line there', numbers == [0, 0, 1, 1, 1, 2, 3, 4], numbers)
ok('no space where the book has none', Dialogue.join('"I am not', '," he said.') == '"I am not," he said.' and Dialogue.join('He said "', 'Hello') == 'He said "Hello' and Dialogue.join('"Yes."', 'He') == '"Yes." He')

######## a chapter

names = {"Good": 'Tom', "is it": 'Tom', "And": 'Anna', "are late": 'Anna', "12": 'Anna', "Go": 'the old man'}
printed = 'CHAPTER I; [pause]"Good morning," said Tom, "is it 12 o\'clock?"[break]"And you," said Anna[break], "are late."[break]He took the "red" one.[break]"12," she said.[pause]"Go away!" cried somebody.'
spoken = "CHAPTER one; [pause]Good morning, said Tom, is it twelve o'clock?[break]And you, said Anna[break], are late.[break]He took the red one.[break]Twelve, she said.[pause]Go away! cried somebody."
llm = Fake(names, {"Tom": {"gender": 'male', "age": 'teen'}, "the old man": {"gender": 'male', "age": 'elder'}})
story, warned = read([chapter(printed, spoken)], llm)
r = lines(story)
ok('who says what', r == [('Tom', "Good morning … is it twelve o'clock?"), ('Anna', 'And you … are late.'), ('Anna', 'Twelve'), ('the old man', 'Go away!')], r)
r = words(story, [spoken])
ok('where it is said', r == ['goodmorning isittwelveoclock', 'andyou arelate', 'twelve', 'goaway'], r)
r = [(c['name'], c['gender'], c['age']) for c in story.data['characters']]
ok('a character for each one', r == [('Anna', 'unknown', 'unknown'), ('Tom', 'male', 'teenager'), ('the old man', 'male', 'elderly')], r)
story.save()
again = Story(story.path, '')
again.load()
ok('file as it was', again.data == story.data)
ok('read once', not Dialogue(again).todo([chapter(printed, spoken)]) and Dialogue(again).todo([chapter(printed, spoken, spoken + ' More.')]) and not Dialogue(again).todo([chapter(printed, spoken), chapter(None, 'x', keep=False)]))
# the answers given already
calls = llm.calls
read([chapter(printed, spoken)], llm, is_again=False)
ok('from its cache', llm.calls == calls)
# corrected by the user in the chapters editor
edited = "CHAPTER one; [pause]Well, good morning, said Tom, is it twelve o'clock now?[break]He laughed.[break]And you, said Anna[break], are late. He took the red one.[break]Twelve, she said.[pause]Go away! cried somebody."
story, _ = read([chapter(printed, spoken, edited)], llm)
r = lines(story)
ok('found again in a corrected text', [x[0] for x in r] == ['Tom', 'Anna', 'Anna', 'the old man'] and r[2] == ('Anna', 'Twelve') and 'are late.' in r[1][1] and 'red' not in r[1][1], r)
story, _ = read([chapter(printed, spoken, spoken + '[break]"And so on," she said.')], llm)
ok('a speech of the user', lines(story)[-1] == ('Anna', 'And so on'), lines(story))
# without the text of the ebook, and without any speech
story, warned = read([chapter(None, 'Good morning, said Tom.')], llm)
ok('nobody speaks', story.data['dialogue'] == [] and warned == [legends['msg_dialogue_none']] and story.data['dialogue_texts'], warned)
# a quotation nobody was found for
story, _ = read([chapter('"This is a long letter to nobody." He read "a word" again.', 'This is a long letter to nobody. He read a word again.')], llm)
ok('the narrator reads it', lines(story) == [('', 'This is a long letter to nobody.')], lines(story))
story, warned = read([chapter(printed, spoken)], Fake(names, is_silent=True))
ok('no answer is told', any(legends['msg_dialogue_skipped'].split('{count}')[1] in text for text in warned), warned)
# "I" in the language of the ebook, by the code it has in e2v: no character of its own
r = [story_first_person_of(code) for code in ('sln', 'urd-script_arabic', 'urd-script_latin', 'uzb-script_cyrillic', 'azj-script_latin', 'quz', '')]
ok('"I" by its code', r == [['jaz'], ['میں'], ['main', 'mein'], ['мен'], ['mən'], [], []], r)
for code, word in (('sln', 'Jaz'), ('fil', 'ako'), ('urd-script_arabic', 'میں')):
    story, _ = read([paragraphs('“Where are you from?” said Tom.', '“From far away, I think,” was the answer.')], Fake({"Where": 'Tom', "From": word}), language=code)
    ok(f'"I" is nobody else: {code}', [x[0] for x in lines(story)] == ['Tom', ''] and [c['name'] for c in story.data['characters']] == ['Tom'], lines(story))
# lines nobody was found for: told from a third of them on, and five
for unknown, total, is_told in ((5, 15, True), (5, 16, False), (4, 4, False), (12, 12, True)):
    said = [f'“{"Nobody" if i < unknown else "Somebody"} knows what number {i} is.”' for i in range(total)]
    story, warned = read([paragraphs(*(f'{line} It was late.' for line in said))], Fake({"Somebody": 'Tom'}))
    ok(f'{unknown} of {total} without a speaker', [x[0] for x in lines(story)].count('') == unknown and warned == ([legends['msg_dialogue_unknown'].format(count=unknown, total=total)] if is_told else []), warned, lines(story))
story, warned = read([paragraphs(*(f'“Somebody knows what number {i} is.” It was late.' for i in range(9)))], Fake({"Somebody": 'I'}))
ok('what "I" says is found', [x[0] for x in lines(story)] == [''] * 9 and warned == [], warned)
# chapters left out keep their numbers
story, _ = read([chapter(printed, spoken, keep=False), chapter('"And you?" she said.', 'And you? she said.')], llm)
ok('chapters', [(line['chapter'], line['speaker']) for line in story.data['dialogue']] == [(2, 'Anna')])
# dashes, with what the narrator tells inside them
text = '— Bonjour, dit Paul en entrant. Il fait beau.[break]— Oui.[break]— Entrez donc, mon ami.'
story, _ = read([chapter(text, text.replace('— ', ''))], Fake({"Bonjour": 'Paul', "Oui": 'Marie', "Entrez": 'Paul'}, told={"— Bonjour": 'dit Paul en entrant'}))
ok('dashes', lines(story) == [('Paul', 'Bonjour … Il fait beau.'), ('Marie', 'Oui.'), ('Paul', 'Entrez donc, mon ami.')], lines(story))
answers = {"Tu es": 'Julien', "Vendre": 'Claire'}
told = {"« Tu es en retard": 'sans se retourner', "— Vendre": "s'écria-t-elle"}
story, _ = read([paragraphs('« Tu es en retard, dit Julien sans se retourner. Je t’attends. »', '— Vendre ? s’écria-t-elle. Mais non !', '— Je sais.', '— Oui.', 'Il plut.')], Fake(answers, told=told))
ok('what the book tells in a speech', lines(story)[:2] == [('Julien', 'Tu es en retard … Je t’attends.'), ('Claire', 'Vendre … Mais non')], lines(story))
answers = {"Hello, mother": 'John', "Good morning, John": 'Mary', "Come at once": 'Mary', "Who was it": 'Mary', "Nobody": 'John', "Well": 'John', "Go": 'John'}
talk = ['“Hello, mother.”', '“Good morning, John.”', 'The telephone rang then as it always did, “Come at once,” and he had to run for a taxi.', '“Who was it?”', '“Nobody.”']
story, _ = read([paragraphs(*talk)], Fake(answers))
ok('words quoted by the narrator are no turn', [x[0] for x in lines(story)] == ['John', 'Mary', 'Mary', 'Mary', 'John'], lines(story))
story, _ = read([paragraphs(*talk[:2], '“Well?”', '“Go.”')], Fake(answers))
ok('two paragraphs, two speakers', [x[0] for x in lines(story)] == ['John', 'Mary', 'John', 'Mary'], lines(story))
story, _ = read([paragraphs('“Fire!”', 'He read “The Times” there.', *talk[:2])], Fake(answers))
starred, _ = read([chapter('[pause]'.join([*talk[:2], '* * *.', 'He left.']), 'Hello, mother.[pause]Good morning, John. [pause]. [pause]He left.')], Fake(answers))
ok('a line of stars is nothing', lines(starred) == [('John', 'Hello, mother.'), ('Mary', 'Good morning, John.')], lines(starred))
ok('a speech without a name is there, not a title', lines(story)[0] == ('', 'Fire!') and len(lines(story)) == 3, lines(story))
# who tells the book
told = '\n'.join(f'[break]"Good {i}," I said to them. I went home again that day.' for i in range(8))
story, _ = read([chapter(told, told.replace('"', ''))], Fake({"Good": 'Tom'}, teller='Tom'))
ok('the one who tells the story', [(c['name'], c['narrator']) for c in story.data['characters']] == [('Tom', True)] and len(lines(story)) == 8, story.data['characters'])

######## who speaks: long stories, strangers, "I"

def speakers(texts:list, reader:Fake, language:str='eng')->list:
    story, _ = read([paragraphs(*texts)], reader, language=language)
    return [name for name, _ in lines(story)]

# a paragraph that opens again the speech before is more of it
answers = {"What": 'Holmes', "I was": 'Helen', "He cried": 'Watson', "So": 'Watson', "Thank": 'Holmes'}
fake = Fake(answers)
r = speakers(['“What brings you here?”', '“I was born in a far country.', '“He cried and fell.', '“So I came.”', '“Thank you.”'], fake)
ok('a long story has one voice', r == ['Holmes', 'Helen', 'Helen', 'Helen', 'Holmes'], r)
ok('asked once', fake.asked == [['1', '2', '3']] and '[still 2] “He cried' in fake.prompts[0], fake.asked)
fake = Fake(answers)
r = speakers(['“What brings you here?”', *(f'“{start} {"a long tale " * 150}.' for start in ('I was', *['He cried'] * 7)), '“So I came.”', '“Thank you.”'], fake)
ok('over the end of a passage', r == ['Holmes', *['Helen'] * 9, 'Holmes'], r)
ok('nothing to ask, no question', sum(len(numbers) for numbers in fake.asked) == 3 and any('[still Helen] “He cried' in prompt for prompt in fake.prompts), fake.asked)
# one speaker in a paragraph
answers = {"Come": 'Tom', "Sit": 'Anna', "Never": 'Anna', "Red": 'Narrator'}
r = speakers(['“Come in,” said Tom. “Sit down.”', 'He left.', '“Come in,” said Tom. “Never!” cried Anna.', 'He left.', '“Come in,” said Tom, and “Red” was all he heard.'], Fake(answers))
ok('two speeches of a paragraph', r == ['Tom', 'Tom', 'Anna', 'Tom'], r)
# what is around a passage
fake = Fake({"Line": 'Tom', "Reply": 'Anna'})
speakers([f'“{"Reply" if number % 2 else "Line"} {number}.”' for number in range(30)], fake)
ok('what comes after it', '“Reply 21.”' in fake.prompts[0] and '[21]' not in fake.prompts[0] and '(start of the book)' in fake.prompts[0])
ok('who said what before it', '“Reply 19.” <Anna>' in fake.prompts[1] and '(end of the book)' in fake.prompts[1])
r = speakers(['“Yes,” he said.', '“Exit” was on the door.'], Fake({"Yes": 'Tom', "Exit": 'nobody'}))
ok('nobody is the narrator', r == ['Tom'], r)
# a stranger who tells a name
talk = [f'“{"Then" if number % 2 else "Why"} {number}?”' for number in range(18)]
answers = {"Then": 'the old man', "Why": 'Anna', "My name": 'the old man', "Welcome": 'Anna'}
called = {"“Why 0": [('the old man', ''), ('Anna', 'Anna')], "My name": [('the old man', 'Tom Reed'), ('Anna', 'Anna')]}
r = speakers([*talk, '“Why?”', '“Then I fell.”', '“Why not?”', '“My name is Tom Reed.”', '“Welcome.”'], Fake(answers, called=called))
ok('a stranger gets the name told later', set(r) == {'Anna', 'Tom Reed'} and r.count('Tom Reed') == 11, r)
r = speakers([*talk, *['He walked on.'] * 45, '“Why?”', '“Why not?”', '“My name is Tom Reed.”', '“Welcome.”'], Fake(answers, called=called))
ok('another old man', r.count('the old man') == 9 and r.count('Tom Reed') == 1, r)
r = speakers(['“Then?”', '“Why?”', '“Then.”'], Fake({"Then": 'unknown', "Why": 'Anna'}, called={"Why": [('the detective', 'unknown'), ('Anna', 'Anna')]}))
ok('unknown is no name', r == ['the detective', 'Anna', 'the detective'], r)
r = speakers(['“Then?”', '“Why?”', '“Then.”'], Fake({"Then": 'Unknown', "Why": 'Anna'}))
ok('nor a character', 'Unknown' not in r, r)
answers = {"Then": 'Miss Stoner', "Why": 'Anna', "My name": 'Helen Stoner'}
r = speakers([*talk, '“Why?”', '“Then?”', '“Why?”', '“My name is Helen.”', '“Why?”'], Fake(answers, called={"My name": [('Miss Stoner', 'Helen Stoner')]}))
ok('two names of one person', set(r) == {'Anna', 'Miss Stoner'}, r)
answers = {"Then": 'Helen Stoner', "Why": 'Anna'}
story, _ = read([paragraphs('“Why?”', '“Then?”')], Fake(answers, called={"Why": [('Miss Roylott', 'Helen Stoner'), ('the lady', 'Helen Stoner'), ('Anna', 'Anna'), ('Tom', 'Nobody Speaks')]}))
r = {character['name']: character['aliases'] for character in story.data['characters']}
ok('what the book calls them', r == {"Anna": [], "Helen Stoner": ['Miss Roylott']}, r)
for stranger, want in (('the Invisible Man', {'Anna', 'Griffin'}), ('The old man', {'Anna', 'The old man', 'Griffin'})):
    # known by this name before the passages that tell the other one
    called = {"“Why 0": [(stranger, stranger)], "Griffin 1": [(stranger, 'Griffin')], "Griffin 2": [(stranger, 'Griffin')]}
    answers = {"Then": stranger, "Why": 'Anna', "I am": 'Griffin'}
    told = [f'“{"I am Griffin" if number % 2 else "Why"} {1 + number // 20}?”' for number in range(40)]
    r = speakers([*talk, '“Why?”', '“Then?”', *told], Fake(answers, called=called))
    ok(f'{stranger} has another name', set(r) == want, r)
# the one who tells the book
answers = {"Then": 'I', "Why": 'Anna', "My name": 'I'}
called = {"“Why 0": [('I', 'Tom')], "My name": [('I', 'Tom')], "“Then 41": [('I', '')]}
r = speakers([*talk, '“Why?”', '“Then?”', '“Why?”', '“My name is Tom.”', *(f'“{"Then" if number % 2 else "Why"} {number}?”' for number in range(30, 60))], Fake(answers, called=called))
ok('"I" has a name', set(r) == {'Anna', 'Tom'}, r)
r = speakers(['“Oui.”', '“Non.”'], Fake({"Oui": 'je', "Non": 'Paul'}), 'fra')
ok('"je" is no name', r == ['Paul'] or r == ['', 'Paul'], r)
r = speakers(['“Yes.”', '“No.”'], Fake({"Yes": 'Ben', "No": 'Paul'}))
ok('Ben is one', r == ['Ben', 'Paul'], r)
r = speakers(['“Yes.”', '“No.”'], Fake({"Yes": 'ben', "No": 'Paul'}), 'tur')
ok('not in Turkish', 'ben' not in r, r)

######## a translation

for original, translated, want in (
    ('« Bonjour », dit Paul.', 'Hello, says Paul.', '“Hello,” says Paul.'),
    ('"Guten Morgen", sagte er, "wie geht es?"', 'Good morning, he said, how are you?', '“Good morning,” he said, “how are you?”'),
    ('— Oui, dit-il.', 'Yes, he says.', '— Yes, he says.'),
    ('Il partit.', 'He left.', 'He left.'),
    ('「はい。」と彼は言った。', 'Yes. He said so.', '“Yes.” He said so.')
):
    ok(f'marks of {original}', Dialogue.marked(original, translated) == want, Dialogue.marked(original, translated))
story, _ = read([chapter('« Bonjour », dit Paul.[break]Il sourit.[break]« Et vous ? »', 'Good day, says Paul.[break]He smiles.[break]And you?', is_translated=True)], Fake(names))
ok('its lines', lines(story) == [('Tom', 'Good day'), ('Anna', 'And you?')], lines(story))

######## corrections, and what they become at the next reading

story, _ = read([chapter(printed, spoken)], llm)
dialogue = Dialogue(story)
ids = [line['id'] for line in story.data['dialogue']]
dialogue.set_speaker(ids[2], 'Tom')
dialogue.set_speaker(ids[3], 'Mrs Brown')
ok('a new character', lines(story)[3][0] == 'Mrs Brown' and any(c['name'] == 'Mrs Brown' and c['locked'] for c in story.data['characters']))
story.save()
story.load()
read([chapter(printed, spoken)], llm, story)
ok('corrections stay', [(line['speaker'], line['locked']) for line in story.data['dialogue']] == [('Tom', False), ('Anna', False), ('Tom', True), ('Mrs Brown', True)], story.data['dialogue'])
ok('who speaks no more is gone', sorted(c['name'] for c in story.data['characters']) == ['Anna', 'Mrs Brown', 'Tom'], [c['name'] for c in story.data['characters']])
story, _ = read([chapter(printed, spoken)], llm)
dialogue = Dialogue(story)
dialogue.set_speaker(story.data['dialogue'][3]['id'], 'Tom', True)
tom = next(c for c in story.data['characters'] if c['name'] == 'Tom')
ok('one person under two names', tom['aliases'] == ['the old man'] and len(story.data['characters']) == 2, story.data['characters'])
story.rename({"Tom": 'Thomas'})
tom.update({"name": 'Thomas', "aliases": []})
read([chapter(printed, spoken)], llm, story)
ok('a renamed character is known by its lines, and the one it was', [x[0] for x in lines(story)] == ['Thomas', 'Anna', 'Anna', 'Thomas'], lines(story))
dialogue.set_speaker(story.data['dialogue'][0]['id'], '')
ok('nobody', lines(story)[0][0] == '')

######## the shots

def scenes_of(story:Story, text:str, cuts:list, is_locked:bool=False)->list:
    # one scene, a shot for each number of pieces in cuts
    pieces = Scenes(story, [{"keep": True, "sentences": [text]}]).texts[0]
    shots = []
    for count in cuts:
        shots.append({"id": f's{len(shots)}', "sentences": pieces[:count]})
        pieces = pieces[count:]
    story.data['scenes'] = [Story.scene({"locked": is_locked, "shots": shots}, story.data['characters'])]
    return story.data['scenes']

plain = 'Tom came in. Good morning, he said. Anna looked at him. And you are late! she said. He laughed.'
quoted = 'Tom came in.[break]"Good morning," he said.[break]Anna looked at him.[break]"And you are late!" she said.[break]He laughed.'
made = quoted.replace('"', '')
story, _ = read([chapter(quoted, made)], llm)
scenes = scenes_of(story, made, [2, 1, 2])
Dialogue(story).to_shots()
shots = lambda: [(shot['kind'], shot['speaker'], shot['spoken']) for scene in story.data['scenes'] for shot in scene['shots']]
ok('the shots follow the lines', shots() == [('speech', 'Tom', 'Good morning'), ('narration', '', ''), ('speech', 'Anna', 'And you are late!')], shots())
ok('who speaks is there', scenes[0]['characters'] == ['Tom', 'Anna'] and scenes[0]['shots'][2]['characters'] == ['Anna'])
Dialogue(story).set_speaker(story.data['dialogue'][1]['id'], 'Tom')
ok('and the corrections', shots()[2] == ('speech', 'Tom', 'And you are late!'))
ok('the line said in a shot', [Dialogue(story).line_of(shot['id']) for shot in scenes[0]['shots']] == [story.data['dialogue'][0]['id'], None, story.data['dialogue'][1]['id']] and Dialogue(story).line_of('nothing') is None, [Dialogue(story).line_of(shot['id']) for shot in scenes[0]['shots']])
# the other way round: a corrected shot
scenes[0]['shots'][2].update({"speaker": 'Anna'})
Dialogue(story).follow_shots(scenes, scenes[0]['shots'][2]['id'])
ok('the lines follow a shot', [(line['speaker'], line['text'], line['locked']) for line in story.data['dialogue']] == [('Tom', 'Good morning', False), ('Anna', 'And you are late!', True)], story.data['dialogue'])
before = json.dumps(story.data['dialogue'])
Dialogue(story).follow_shots(scenes)
ok('nothing changed, nothing written', json.dumps(story.data['dialogue']) == before)
scenes[0]['shots'][1].update({"kind": 'speech', "speaker": 'Anna', "spoken": ''})
scenes[0]['shots'][0].update({"kind": 'narration', "speaker": '', "spoken": ''})
Dialogue(story).follow_shots(scenes)
ok('a speech put in, another taken off', lines(story) == [('', 'Good morning'), ('Anna', 'Anna looked at him.'), ('Anna', 'And you are late!')], lines(story))
scenes[0]['shots'][2].update({"spoken": 'And you'})
Dialogue(story).follow_shots(scenes)
ok('part of a line', lines(story)[2] == ('Anna', 'And you'), lines(story))
# a line over two shots, one of them given to somebody else
story, _ = read([chapter('"And one. And two. And three."', 'And one. And two. And three.')], llm)
scenes = scenes_of(story, 'And one. And two. And three.', [1, 1, 1])
Dialogue(story).to_shots()
ok('one line over three shots', shots() == [('speech', 'Anna', '')] * 3, shots())
story.data['characters'].append(Story.character({"name": 'Tom'}))
scenes[0]['shots'][1]['speaker'] = 'Tom'
Dialogue(story).follow_shots(scenes)
ok('cut out of the line', lines(story) == [('Anna', 'And one. … And three.'), ('Tom', 'And two.')], lines(story))
# a shot two characters speak in now
story, _ = read([chapter('"And one," she said. "And two."', 'And one, she said. And two.')], llm)
scenes = scenes_of(story, 'And one, she said. And two.', [2])
Dialogue(story).to_shots()
scenes[0]['shots'][0]['picture'] = Story.picture('a.jpg')
line = story.data['dialogue'][0]
story.data['characters'].append(Story.character({"name": 'Tom'}))
story.data['dialogue'] = [{**line, "spans": line['spans'][:1]}, {**line, "id": 'x', "speaker": 'Tom', "spans": line['spans'][1:]}]
Dialogue(story).to_shots()
ok('a shot for each one', shots() == [('speech', 'Anna', 'And one'), ('speech', 'Tom', '')] and 'picture' in scenes[0]['shots'][0] and 'picture' not in scenes[0]['shots'][1], shots())
# the scenes the user corrected win over another reading
story, _ = read([chapter(quoted, made)], llm)
scenes = scenes_of(story, made, [2, 1, 2], True)
scenes[0]['shots'][0].update({"kind": 'speech', "speaker": 'Anna', "spoken": 'Good morning'})
scenes[0]['shots'][2].update({"kind": 'speech', "speaker": 'Anna', "spoken": 'And you are late!'})
read([chapter(quoted, made)], llm, story)
ok('locked scenes win', shots()[0][1] == 'Anna' and lines(story)[0] == ('Anna', 'Good morning') and story.data['dialogue'][0]['locked'] and not story.data['dialogue'][1]['locked'], (shots(), lines(story)))
# left out of the movie: somebody
next(c for c in story.data['characters'] if c['name'] == 'Anna')['keep'] = False
story.data['scenes'][0]['locked'] = False
Dialogue(story).to_shots()
ok('a character left out is somebody', shots()[2][1] == '?', shots())

# the project file corrected by hand between two runs, no scene locked
next(c for c in story.data['characters'] if c['name'] == 'Anna')['keep'] = True
Dialogue(story).agree()
first = json.dumps(story.data)
Dialogue(story).agree()
ok('nothing corrected, nothing changed', json.dumps(story.data) == first and shots()[2][1] == 'Anna', shots())
story.data['scenes'][0]['shots'][2]['speaker'] = 'Tom'
Dialogue(story).agree()
ok('a shot corrected by hand stays', shots()[2][1] == 'Tom' and lines(story)[-1][0] == 'Tom' and story.data['dialogue'][-1]['locked'], (shots(), lines(story)))
story.data['dialogue'][-1]['speaker'] = 'Anna'
Dialogue(story).agree()
ok('a line corrected by hand goes to its shot', shots()[2][1] == 'Anna' and lines(story)[-1][0] == 'Anna', (shots(), lines(story)))
next(c for c in story.data['characters'] if c['name'] == 'Anna')['keep'] = False
Dialogue(story).agree()
ok('left out by hand: somebody, the lines keep the name', shots()[2][1] == '?' and lines(story)[-1][0] == 'Anna', (shots(), lines(story)))
next(c for c in story.data['characters'] if c['name'] == 'Anna')['keep'] = True
Dialogue(story).agree()
ok('and back', shots()[2][1] == 'Anna' and lines(story)[-1][0] == 'Anna', (shots(), lines(story)))

######## the characters are read with the ones who speak

class Cast(Fake):
    def ask(self, system:str, prompt:str, schema:dict, on_progress:Any=None, temperature:float=0.2)->Any:
        self.prompts.append(prompt)
        fields = schema['properties']
        if 'narrator' in fields:
            person = {"aliases": [], "gender": 'unknown', "age": 'unknown', "personality": '', "voice": ''}
            return {"narrator": '', "characters": [{**person, "name": 'Tom Brown', "aliases": ['Tom'], "appearance": 'tall'}, {**person, "name": 'Rex', "appearance": 'a dog'}]}
        return {"groups": []} if 'groups' in fields else {"characters": []}

story, _ = read([chapter(printed, spoken)], llm)
cast = Cast(names)
story.cache_path = f'{work_dir}/cast.jsonl'
story.read_characters(cast, ['Tom Brown came with Rex. Good morning, said Tom. And you, said Anna. Go away! cried the old man to Rex.'], 't', 'English', lambda share, desc: None, print)
r = {c['name']: (c['gender'], c['age'], c['appearance']) for c in story.data['characters']}
ok('they are known from the start', '- Tom, male' in cast.prompts[0] and 'Anna' in cast.prompts[0], cast.prompts[0][:600])
ok('nobody who speaks is lost', set(r) == {'Tom Brown', 'Anna', 'the old man', 'Rex'} and r['Tom Brown'] == ('male', 'teenager', 'tall'), r)
ok('the lines have the name of the sheet', [x[0] for x in lines(story)] == ['Tom Brown', 'Anna', 'Anna', 'the old man'], lines(story))

######## a file edited by hand

C = [Story.character({"name": 'Alice', "aliases": ['Al']})]
ok('a line', Story.line({"speaker": 'al', "spans": [[5, 9], [0, 3]]}, C)['speaker'] == 'Alice' and Story.line({"spans": [[5, 9], [0, 3]]}, C)['spans'] == [[0, 3], [5, 9]])
for name, item in (('no spans', {"speaker": 'Alice'}), ('wrong spans', {"spans": [[3, 1]]}), ('text spans', {"spans": [['a', 'b']]}), ('nobody known', {"speaker": 'Zed', "spans": [[0, 1]]}), ('no line', 'x')):
    ok(name, error_of(lambda: Story.line(item, C)))
json.dump({"characters": [{"name": 'Alice'}], "scenes": [{"shots": [{"sentences": ['Yes.'], "speaker": 'Alice'}]}]}, open(f'{work_dir}/old.json', 'w'))
old = Story(f'{work_dir}/old.json', '')
ok('a file made before the dialogue', old.load() and old.data['dialogue'] == [] and Dialogue(old).todo([chapter(None, 'Yes.')]))
Scenes(old, [{"keep": True, "sentences": ['Yes.']}]).dialogue.to_shots()
ok('its shots stay as they are until it is read', old.data['scenes'][0]['shots'][0]['speaker'] == 'Alice')

######## the files of E2A-SML

sml_dir = f'{root_dir}/lib/classes/e2a_sml'
with open(f'{sml_dir}/source.json', 'r', encoding='utf-8') as f:
    files = json.load(f)['files']
for name, digest in files.items():
    with open(f'{sml_dir}/{name}', 'rb') as f:
        ok(f'{name} is the one of E2A-SML', hashlib.sha256(f.read().replace(b'\r\n', b'\n')).hexdigest() == digest)
finish()
