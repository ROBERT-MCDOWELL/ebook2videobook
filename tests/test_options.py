# The command line of the storyboard (app.py): what is refused before the ebook is converted, and what the conversion gets. No launch
# checks, no install, no conversion
import contextlib, io, sys

from typing import Any
from check import finish, needs, ok, work_dir

needs('torch', 'gradio', 'stanza', 'trainer')

import app

from lib import core
from lib.classes.device_installer import DeviceInstaller
from lib.conf import output_formats
from lib.conf_movie import video_formats
from lib.lang import legends

class Context:
    sessions = {}

    def set_session(self, i:str)->dict:
        self.sessions[i] = {"id": i}
        return self.sessions[i]

class Tracker:
    def start_session(self, i:str)->bool:
        return True

app.check_virtual_env = app.check_python_version = app.check_data_dirs = lambda script_mode: True
app.hf_token_setup = lambda: None
for name, answer in (('__init__', None), ('check_device_info', ''), ('install_device_packages', 0), ('install_python_packages', 0), ('vcredist_missing', []), ('vcredist_outdated', []), ('check_voices', 0)):
    setattr(DeviceInstaller, name, lambda self, *args, answer=answer: answer)
converted = []
core.context, core.context_tracker, core.active_sessions = Context(), Tracker(), set()
core.convert_ebook = lambda args: (converted.append(dict(args)), ('', True))[1]
core.reset_ebook_session = lambda *args, **kwargs: None
ebook = f'{work_dir}/book.txt'
open(ebook, 'w').close()

def run(*options:str)->tuple:
    # (the output format the conversion gets, None without one, what is printed)
    converted.clear()
    sys.argv = ['app.py', '--headless', '--ebook', ebook, '--language', 'eng', *options]
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        try:
            app.main()
        except SystemExit:
            pass
    return converted[0]['output_format'] if converted else None, output.getvalue()

######## --output_format

ok('an audiobook: its default', run()[0] == 'm4b')
ok('and any format', [run('--output_format', name)[0] for name in output_formats] == output_formats)
ok('--story: the default is one with video', run('--story')[0] == video_formats[0] == 'mp4', run('--story'))
ok('the ones with video', [run('--story', '--output_format', name)[0] for name in video_formats] == video_formats)
for name in [name for name in output_formats if name not in video_formats]:
    found, output = run('--story', '--output_format', name)
    ok(f'{name} is refused', found is None and legends['error_story_format'].format(ext=name, formats='mp4, mov, webm') in output, (found, output))
######## --motion_model

ok('its default', run('--story', '--movie_motion', 'all')[0] == 'mp4' and converted[0]['motion_model'] is None)
ok('the one picked', run('--story', '--movie_motion', 'all', '--motion_model', 'ltx')[0] == 'mp4' and converted[0]['motion_model'] == 'ltx')
for options in (('--motion_model', 'ltx'), ('--story', '--motion_model', 'ltx', '--movie_size', 'none'), ('--story', '--motion_model', 'ltx', '--image_model', 'none')):
    found, output = run(*options)
    ok(f"refused without a movie: {' '.join(options)}", found is None and legends['error_motion_option'] in output, (found, output))

######## --story_step

ok('also to stop after a step', run('--story', '--story_step', 'scenes', '--output_format', 'm4b')[0] is None and run('--story', '--story_step', 'scenes')[0] == 'mp4')
finish()
