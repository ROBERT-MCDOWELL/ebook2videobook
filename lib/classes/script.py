import regex as re

from lib.classes.story import Story
from lib.conf_llm import story_somebody
from lib.lang import legends

class Script:
    # The scenes of a Story as the script of a movie: where and when each one happens, how it is played, then shot by shot what we
    # see, and under the name of who speaks the words we hear. In Fountain (https://fountain.io/syntax), the plain text the
    # programs of the script writers open
    @staticmethod
    def voices(shot:dict)->list:
        # what is heard in a shot: [(speaker, words)], speaker '' the narrator, also between the words of somebody: “No,” said Alice, “never!”
        if shot['kind'] == 'prompt':
            return []
        text = ' '.join(shot['sentences'])
        if not shot['speaker']:
            return [('', text)]
        parts, done = [], 0
        for start, end in Story.spoken_spans(shot['spoken'], text):
            # the punctuation goes with the words before it
            end += len(re.match(r'[^\w\s]*', text[end:]).group())
            parts += [('', text[done:start]), (shot['speaker'], text[start:end])]
            done = end
        parts.append(('', text[done:]))
        return [(speaker, words.strip()) for speaker, words in parts if re.search(r'\w', words)]

    @staticmethod
    def name(speaker:str)->str:
        return legends['story_somebody'] if speaker == story_somebody else speaker or legends['story_narrator']

    @staticmethod
    def framing(shot:dict)->str:
        return legends['story_' + shot['framing']]

    @staticmethod
    def seen(shot:dict)->str:
        # the text of a prompt is what we see
        return ' '.join(shot['sentences']) if shot['kind'] == 'prompt' else shot['action']

    @staticmethod
    def heading(scene:dict)->str:
        return ' - '.join(value for value in (scene['place'] or scene['title'], scene['time']) if value) or '-'

    @staticmethod
    def fountain(story:Story, chapters:list, title:str, author:str='')->str:
        # the scenes of these chapters the movie has, all in one text
        lines = [f'{name}: {Script._plain(value)}' for name, value in (('Title', title), ('Source', author)) if value]
        chapter = None
        for scene in story.data['scenes']:
            shots = Story.shown(scene)
            if scene['chapter'] not in chapters or not shots:
                continue
            if scene['chapter'] != chapter:
                chapter = scene['chapter']
                lines += ['', f'# {chapters.index(chapter) + 1}']
            # the dot makes a heading of any words, in any language
            lines += ['', f'.{Script._plain(Script.heading(scene))}']
            if scene['title']:
                lines += ['', f"= {Script._plain(scene['title'])}"]
            if scene['staging']:
                # the mark of an action: words in capitals would be a name, INT a heading
                lines += ['', f"!{Script._plain(scene['staging'])}"]
            for idx, shot in enumerate(shots):
                lines += ['', '!' + Script._plain(': '.join(value for value in (f'{idx + 1}. {Script.framing(shot)}', Script.seen(shot)) if value))]
                for speaker, words in Script.voices(shot):
                    # V.O., voice over: the lips do not move
                    over = ' (V.O.)' if not speaker or shot['kind'] == 'thought' else ''
                    lines += ['', f'@{Script._plain(Script.name(speaker))}{over}', Script._plain(words)]
        return '\n'.join(lines).strip() + '\n'

    @staticmethod
    def _plain(text:str)->str:
        # one line, its * and _ are not bold or underlined words
        return re.sub(r'([*_\\])', r'\\\1', ' '.join(text.split()))
