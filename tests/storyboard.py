# Shared by the tests of the storyboard in the interface (test_chapters.py, test_panel.py): a project, and what the browser has of the page.
# No browser: what its events answer. Import it after needs()
import atexit, json, os, shutil, tempfile

import gradio as gr

from typing import Any
from check import ok, work_dir
from lib import conf

# a library of its own, see test_core.py
voices_dir = conf.voices_dir = tempfile.mkdtemp(prefix='e2v_test_', dir=conf.tmp_dir)
atexit.register(shutil.rmtree, voices_dir, ignore_errors=True)
for name in ('AdaOne', 'BeaTwo', 'CyThree', 'DiFour'):
    os.makedirs(f'{voices_dir}/eng/adult/female', exist_ok=True)
    with open(f'{voices_dir}/eng/adult/female/{name}.wav', 'wb') as f:
        f.write(b'RIFF')

from lib import core, gradio_story

class Session(dict):
    pass

class Context:
    sessions = {}

    def get_session(self, i:Any)->Any:
        return self.sessions[i]

core.context = gradio_story.context = Context()
alerts = []
core.show_alert = gradio_story.show_alert = lambda i, s: alerts.append(s['msg'])
gradio_story.exception_alert = lambda i, error: ok(f'no exception: {error}', False)
core.engine_default_voice = lambda i: None
path = f'{work_dir}/book.story.json'
ui = gradio_story.StoryInterface()
with gr.Blocks() as app:
    ui.build_options()
    ui.build_movie_player()
    ui.build_movie_edit()
    ui.build_pages()
    chain = lambda event, always=True: event
    ui.connect(
        gr.State('x'), gr.Textbox(), gr.Group(), gr.Dropdown(), gr.Dropdown(), gr.State(), chain, chain, chain, lambda i: gr.update(), lambda i: '', lambda kind, msg: msg
    )

def shot(i:str, text:str, speaker:str='', characters:tuple=(), **k)->dict:
    return {"id": i, "kind": 'speech' if speaker else 'narration', "speaker": speaker, "characters": list(characters), "action": 'a door', "sentences": [text], **k}

def fresh(done:str='outline', **k)->Any:
    # three chapters, the second one is not in the movie: Ann and Bea speak in the first one, Bea is seen in the last one, Cy in none. done:
    # the last step
    session = Session(
        id='x', status=core.status_tags['EDIT'], story_page=done, story_done=done, story_json=path, story_step='', story_again=False, story_scope='', process_dir=work_dir, filename_noext='book',
        cancellation_requested=False, is_gui_process=True, image_model='auto', movie_size='720p', movie_motion='all', motion_model='kandinsky', movie_sound='all', ebook_type='auto', image_style='auto', metadata={"title": 'Book', "creator": ''}, ebook='book.epub',
        language='eng', translate_enabled=False, translate=None, voice=None, custom_model=None, tts_engine='xtts', voice_dir=f'{work_dir}/v',
        blocks_current={"blocks": [
            {"id": 'a', "keep": True, "title": 'The door', "text": 'Ann opens it. “Come in!” “No!”'}, {"id": 'n', "keep": False, "text": 'Not this one.'}, {"id": 'e', "keep": True, "text": ' '},
            {"id": 'b', "keep": True, "text": '[pause]It rains on the harbour and Bea waits for the boat that never comes back.'}
        ]}
    )
    session.update(k)
    core.context.sessions['x'] = session
    alerts.clear()
    with open(path, 'w', encoding='utf-8') as file:
        json.dump({
            "characters": [{"id": x[0].lower(), "name": x, "gender": 'female', "age": 'adult', "appearance": f'{x} is tall'} for x in ('Ann', 'Bea', 'Cy')],
            "dialogue": [{"id": 'l1', "chapter": 1, "speaker": 'Ann', "text": 'Come in!', "spans": [[10, 16]]}, {"id": 'l2', "chapter": 1, "speaker": 'Bea', "text": 'No!', "spans": [[16, 18]]}],
            "places": [{"name": 'House', "look": 'a red house'}, {"name": 'Harbour', "look": 'grey water'}],
            "scenes": [
                {"id": 's1', "chapter": 1, "title": 'Door', "place": 'House', "mood": 'calm', "weight": 'main', "characters": ['Ann'], "shots": [shot('h1', 'Ann opens it.', characters=['Ann']), shot('h2', 'Come in!', 'Ann', ['Ann'])]},
                {"id": 's2', "chapter": 1, "title": 'No', "place": 'House', "weight": 'useful', "characters": ['Bea'], "shots": [shot('h3', 'No!', 'Bea', ['Bea'])]},
                {"id": 's3', "chapter": 3, "title": 'Rain', "place": 'Harbour', "weight": 'useful', "characters": ['Bea'], "shots": [shot('h4', 'It rains.', characters=['Bea'])]},
                {"id": 's4', "chapter": 3, "title": 'Boat', "place": 'House', "weight": 'extra', "characters": [], "shots": [shot('h5', 'No boat.')]}
            ],
            "voices": [{"name": '', "file": '', "sheet": ''}, *({"name": x, "file": f'eng/adult/female/{file}.wav', "sheet": 'female, adult'} for x, file in (('Ann', 'AdaOne'), ('Bea', 'BeaTwo')))]
        }, file)
    return session

def data()->dict:
    with open(path, encoding='utf-8') as file:
        return json.load(file)

def change(**k)->None:
    # the project file, as another program would
    with open(path, encoding='utf-8') as file:
        story = {**json.load(file), **k}
    with open(path, 'w', encoding='utf-8') as file:
        json.dump(story, file)

class Page:
    # the values of the components, changed by each answer
    def __init__(self, page:str='')->None:
        self.shown = {}
        self.take(ui.outputs_edit_story, ui.edit_story('x', page))

    def take(self, outputs:list, answer:tuple)->None:
        assert len(outputs) == len(answer), (len(outputs), len(answer))
        for component, update in zip(outputs, answer):
            self.shown.setdefault(component.elem_id, {}).update(update if isinstance(update, dict) else {"value": update})

    def __getitem__(self, elem_id:str)->Any:
        return self.shown[elem_id].get('value')

    def is_visible(self, elem_id:str)->bool:
        return self.shown[elem_id]['visible']

    @property
    def page(self)->dict:
        return json.loads(self['gr_story_page'])

    def choices(self, elem_id:str)->list:
        return [label for label, _ in self.shown[elem_id]['choices']]

    def sheets(self)->list:
        return [self[component.elem_id] for component in ui.story_sheets]

    def do(self, action:str, value:Any=None, **typed)->None:
        # typed: {elem_id: what the user wrote there before this event}
        for elem_id, text in typed.items():
            self.shown[elem_id]['value'] = text
        self.take(ui.outputs_story_page, ui._change_story_page('x', action, self['gr_story_page'], value, *self.sheets()))

    def twice(self, action:str, value:Any=None, **typed)->None:
        # gradio sends the event of a list a second time, with what the page had before the first answer
        for elem_id, text in typed.items():
            self.shown[elem_id]['value'] = text
        page, sheets = self['gr_story_page'], self.sheets()
        for _ in range(2):
            self.take(ui.outputs_story_page, ui._change_story_page('x', action, page, value, *sheets))

    def leave(self, action:str, **typed)->Any:
        # the number of the event that starts a step, 5 before
        for elem_id, text in typed.items():
            self.shown[elem_id]['value'] = text
        return ui._leave_story('x', action, 5, self['gr_story_page'], *self.sheets())[-1]
