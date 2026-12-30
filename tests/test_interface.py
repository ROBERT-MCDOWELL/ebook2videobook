# The interface itself (lib/gradio.py), built but not opened: what the end of a conversion answers
from typing import Any
from check import finish, needs, ok, work_dir

needs('torch', 'gradio', 'stanza', 'trainer')

from lib import core

class Context:
    sessions = {}

    def get_session(self, i:Any)->Any:
        return self.sessions.get(i, {})

core.context = Context()

from lib import gradio as interface
from lib.core import ebook_modes, status_tags
from lib.lang import legends

alerts = []
interface.show_alert = lambda i, s: alerts.append(s['msg'])
app = interface.build_interface({"script_mode": 'native', "is_gui_process": True, "share": False, "ebook_mode": ebook_modes['SINGLE'], "ebook_list": None})
events = [event for event in app.fns.values() if getattr(event.fn, '__name__', '').endswith('_check_override_ebook')]
clicks = [event for event in events if event.fn.__name__ == '_click_check_override_ebook']
ends = [event for event in events if event not in clicks]

######## the next ebook, after a conversion

def session(**k)->dict:
    s = {
        "id": 'x', "status": status_tags['READY'], "cancellation_requested": False, "ebook_mode": ebook_modes['SINGLE'], "ebook_src": None, "ebook_list": None, "story_enabled": False, "language": 'eng', "output_format": 'm4b',
        "output_split": False, "session_dir": work_dir, "audiobooks_dir": work_dir, "voice": None, **k
    }
    core.context.sessions['x'] = s
    alerts.clear()
    return s

def answer(event:Any, mode:str, data:Any=None)->int:
    # the number of the event that starts a conversion, 5 before: it changes when one starts
    return event.fn('x', mode, data, '', False, 5, False, None)[1]

ok('one click, and the end of the conversions of the three pages', len(clicks) == 1 and len(ends) == 3 and {event.fn.__name__ for event in ends} == {'_next_check_override_ebook'}, [event.fn.__name__ for event in events])
end, click = ends[0], clicks[0]
for mode in ebook_modes.values():
    # READY: the event of the emptied ebook came first
    for status in (status_tags['END'], status_tags['READY']):
        s = session(status=status, ebook_mode=mode)
        ok(f'{mode}, {status}: nothing to say', answer(end, mode) == 5 and alerts == [] and s['status'] == status, alerts)
s = session(status=status_tags['READY'], ebook_src='/books/a.epub')
ok('nor to start again after an error', answer(end, ebook_modes['SINGLE'], '/books/a.epub') == 5 and s['status'] == status_tags['READY'], s['status'])
s = session(status=status_tags['CONVERTING'], ebook_mode=ebook_modes['DIRECTORY'], ebook_list=['/books/b.epub', '/books/c.epub'])
ok('the next ebook of a directory', answer(end, ebook_modes['DIRECTORY'], ['/books/b.epub', '/books/c.epub']) == 6 and s['ebook_src'] == '/books/b.epub' and s['status'] == status_tags['SKIP'], (s['ebook_src'], s['status']))
s = session()
ok('a click without an ebook is still told', answer(click, ebook_modes['SINGLE']) == 5 and alerts == [legends['error_ebook_required']], alerts)
s = session()
ok('a click with one starts', answer(click, ebook_modes['SINGLE'], '/books/a.epub') == 6 and s['status'] == status_tags['SKIP'] and alerts == [], (s['status'], alerts))
finish()
