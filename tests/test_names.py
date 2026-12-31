# After a merge of ebook2audiobook: no conflict left, and every name used in the files that go together is still there. Nothing to
# install.
# core_story.py and gradio_story.py use functions of core.py and gradio.py, which e2a may have renamed or removed, and these two
# call ours. Python only says so when the line runs.
import ast, builtins, os, re, subprocess, symtable

from check import finish, ok, root_dir

def read(name:str)->str:
    with open(os.path.join(root_dir, name), 'r', encoding='utf-8') as f:
        return f.read()

def names_of(source:str)->tuple:
    # (the names a file takes from elsewhere, the ones it defines)
    used = set()

    def walk(table:symtable.SymbolTable, is_top:bool)->None:
        for symbol in table.get_symbols():
            if symbol.is_global() or (is_top and symbol.is_referenced()):
                used.add(symbol.get_name())
        for child in table.get_children():
            walk(child, False)

    table = symtable.symtable(source, 'x', 'exec')
    walk(table, True)
    defined = {symbol.get_name() for symbol in table.get_symbols() if symbol.is_assigned() or symbol.is_imported() or symbol.is_namespace()}
    # a name only given its value inside a function
    defined |= {name for node in ast.walk(ast.parse(source)) if isinstance(node, ast.Global) for name in node.names}
    return used - defined - set(dir(builtins)) - {'__file__', '__name__'}, defined

def exported(name:str)->set:
    # what "from lib import *" gives
    return {node.value for tree in ast.walk(ast.parse(read(name))) if isinstance(tree, ast.Assign) and tree.targets[0].id == '__all__' for node in tree.value.elts}

lib_names = exported('lib/__init__.py')
core_used, core_names = names_of(read('lib/core.py'))
story_used, story_names = names_of(read('lib/core_story.py'))
gradio_used, gradio_names = names_of(read('lib/gradio.py'))
pages_used, pages_names = names_of(read('lib/gradio_story.py'))
_, init_names = names_of(read('lib/__init__.py'))
ok('lib gives what it lists', lib_names <= init_names, sorted(lib_names - init_names))
ok('core.py', not core_used - lib_names, sorted(core_used - lib_names))
ok('core_story.py', not story_used - lib_names, sorted(story_used - lib_names))
for name, used in (('gradio.py', gradio_used), ('gradio_story.py', pages_used)):
    # "from lib.core import *"
    ok(name, not used - lib_names - core_names, sorted(used - lib_names - core_names))
for name, module, known in (
    ('core_story.py', 'core', core_names | lib_names), ('core.py', 'core_story', story_names | lib_names), ('gradio.py', 'core_story', story_names | lib_names), ('gradio_story.py', 'core_story', story_names | lib_names)
):
    found = set(re.findall(rf'(?<![\w.]){module}\.([A-Za-z_]\w*)', re.sub(r'#.*', '', read(f'lib/{name}')))) - {'py'}
    ok(f'{name}: what it takes of {module}', found <= known, sorted(found - known))
pages = {node.name: node for node in ast.parse(read('lib/gradio_story.py')).body if isinstance(node, ast.ClassDef)}
for name, instance, of in (('gradio.py', 'story_ui', 'StoryInterface'), *(('gradio_story.py', 'self', of) for of in pages)):
    page = pages[of]
    members = {node.name for node in page.body if isinstance(node, ast.FunctionDef)} | {target.id for node in page.body if isinstance(node, ast.Assign) for target in node.targets}
    members |= {node.attr for node in ast.walk(page) if isinstance(node, ast.Attribute) and isinstance(node.ctx, ast.Store) and isinstance(node.value, ast.Name) and node.value.id == 'self'}
    source = read(f'lib/{name}')
    found = set(re.findall(rf'(?<![\w.]){instance}\.([A-Za-z_]\w*)', ast.get_source_segment(source, page) if instance == 'self' else source))
    ok(f'{name}: what it takes of {of}', found and found <= members, sorted(found - members))
# a conflict committed with its markers, a file no supported python can read
listed = subprocess.run(['git', 'ls-files', '-z'], capture_output=True, text=True, encoding='utf-8')
files = [name for name in listed.stdout.split('\0') if name and os.path.isfile(name)] if listed.returncode == 0 else []
conflicts, broken = [], []
for name in files:
    with open(name, 'rb') as f:
        data = f.read()
    if re.search(rb'^(?:<{7}|>{7}) ', data, re.MULTILINE):
        conflicts.append(name)
    elif name.endswith('.py'):
        try:
            ast.parse(data, name, feature_version=(3, 10))
        except (SyntaxError, ValueError) as e:
            broken.append(f'{name}: {e}')
ok('no conflict left', not conflicts, conflicts)
ok('python 3.10 reads every file', not broken, broken)
finish()
