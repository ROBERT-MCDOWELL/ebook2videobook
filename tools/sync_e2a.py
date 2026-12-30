#!/usr/bin/env python3
# Brings the new commits of ebook2audiobook (e2a) into this repository, which started from it and shares its git history.
# A plain "git merge" of e2a, then what git cannot know is done here: most conflicts come from the name of the project alone,
# they take the new text of e2a with our name in it. The other ones are left to you, as after any merge.
#
#   python tools/sync_e2a.py              merge what is new and commit, or stop on the conflicts left
#   python tools/sync_e2a.py --dry_run    only tell what is new
#
# Run by .github/workflows/Sync-E2A.yml every day. Standard library only: no python_env needed.
# A bug of the code both projects share is corrected in e2a and comes here with this script, see CONTRIBUTING.md
import os, re, sys, argparse, subprocess

from typing import Optional

e2a_url = 'https://github.com/ROBERT-MCDOWELL/ebook2audiobook'
e2a_branch = 'v26'
# written again by their own workflows or tools: never merged, ours stay
generated = re.compile(r'readme/README_\w+\.md|tools/readme_i18n/(?:cache\.json|baseline_README\.md)')
# where "e2a" alone is read by the users. In the code, the comments that speak of e2a keep it
named = re.compile(r'app\.py|(?:lib/lang|tools/legends_i18n|dockerfiles)/.*|(?!\.github/).*\.(?:md|cmd|command|ya?ml|nix|ipynb)|Dockerfile')
# what stays on ebook2audiobook because it is there: its datasets, its Space, its wiki, issues and discussions, older repos
kept = re.compile(r'''ebook2audiobookXTTS|ebook2audiobook/E2A-|E2A-(?:Voices|SML|Test)|E2ADocker|E2A\ (?:Test|Team|Voices)|drewThomasson/ebook2audiobook
    |DrewThomasson/ebook2audiobook/(?:wiki|issues|discussions|pull)|github\.repository\ ==\ 'DrewThomasson/ebook2audiobook\'''', re.VERBOSE)
# in the title of a commit of e2a it would reach the message of the merge, and stop the tests of the pull request
skip_ci = re.compile(r'(?i) ?\[(?:skip ci|ci skip|no ci|skip actions|actions skip)\]')
names = [
    (re.compile(r'DrewThomasson/ebook2audiobook'), 'ROBERT-MCDOWELL/ebook2videobook'),
    (re.compile(r'drewthomasson/ebook2audiobook'), 'robert-mcdowell/ebook2videobook'),
    (re.compile(r'athomasson2/ebook2audiobook'), 'ebook2videobook'),
    (re.compile(r'ebook2audiobook'), 'ebook2videobook'),
    (re.compile(r'Ebook2Audiobook'), 'Ebook2Videobook'),
    (re.compile(r'Ebook2audiobook'), 'Ebook2videobook'),
    (re.compile(r'\bE2A_(?=[A-Z])'), 'E2V_'),
    (re.compile(r'\be2a(?=\.(?:sh|cmd)\b|_venvs)'), 'e2v')
]
# ascii only: no space around them in chinese or japanese
short_names = [(re.compile(rf'(?<![A-Za-z0-9_./-]){name}(?![A-Za-z0-9_])'), new) for name, new in (('e2a', 'e2v'), ('E2A', 'E2V'))]

def git(*args:str, is_checked:bool=True)->str:
    result = subprocess.run(['git', *args], capture_output=True, text=True, encoding='utf-8', errors='surrogateescape')
    if is_checked and result.returncode != 0:
        sys.exit(f"git {' '.join(args)}\n{result.stderr or result.stdout}")
    return result.stdout

def rename(text:str, path:str)->str:
    # the text of e2a with our name, but in what stays on ebook2audiobook
    parts, end = [], 0
    for m in [*kept.finditer(text), None]:
        part = text[end:m.start() if m else len(text)]
        for pattern, name in names + (short_names if named.fullmatch(path) else []):
            part = pattern.sub(name, part)
        parts.append(part)
        if m:
            parts.append(m.group())
            end = m.end()
    return ''.join(parts)

def nameless(text:str)->str:
    # the same for both projects when only the name differs
    text = re.sub(r'(?i)(?:DrewThomasson|ROBERT-MCDOWELL|athomasson2)/(?=ebook2)', '', text)
    return re.sub(r'(?i)ebook2(?:audio|video)book', 'ebook2book', re.sub(r'(?i)e2[av](?![a-z0-9])', 'e2', text))

def resolve(text:str, path:str)->tuple:
    # (text, conflicts left) of a file merged with the diff3 markers: ours, the common one, theirs
    left = 0

    def choose(m:re.Match)->str:
        nonlocal left
        ours, base, theirs = m.group(1), m.group(2), m.group(3)
        if nameless(ours) == nameless(base):
            return rename(theirs, path)
        if nameless(theirs) in (nameless(base), nameless(ours)):
            return ours
        left += 1
        return m.group()

    text = re.sub(r'^<{7} [^\n]*\n(.*?)^\|{7} [^\n]*\n(.*?)^={7}\n(.*?)^>{7} [^\n]*\n', choose, text, flags=re.DOTALL | re.MULTILINE)
    return text, left

def read(path:str)->str:
    with open(path, encoding='utf-8', errors='surrogateescape', newline='') as f:
        return f.read()

def write(path:str, text:str)->None:
    with open(path, 'w', encoding='utf-8', errors='surrogateescape', newline='') as f:
        f.write(text)

def stage(path:str, number:int)->Optional[str]:
    # a side of a conflict, in a file of its own. 1: the common one, 2: ours, 3: theirs. None when it has no such file
    if f' {number}\t' not in git('ls-files', '--unmerged', '--', path):
        return None
    return git('checkout-index', f'--stage={number}', '--temp', '--', path).split('\t')[0]

def is_only_renamed(path:str)->bool:
    # our file is the common one but for the name
    texts = []
    for file in (stage(path, 1), stage(path, 2)):
        if file:
            texts.append(nameless(read(file)))
            os.remove(file)
    return len(texts) == 2 and texts[0] == texts[1]

def merge_moved(path:str, own:str)->None:
    # e2a changed a file we have under our name, and git did not see that it is the same: merged by hand
    base, theirs = stage(path, 1), stage(path, 3)
    if base and theirs:
        merged = subprocess.run(['git', 'merge-file', '-p', '--diff3', '-L', 'ours', '-L', 'base', '-L', 'e2a', own, base, theirs], capture_output=True)
        with open(own, 'wb') as f:
            f.write(merged.stdout)
    for file in (base, theirs):
        if file:
            os.remove(file)

def settle(path:str)->int:
    # one file in conflict, returns the conflicts left in it. Added with --force: git refuses the files of a folder in .gitignore
    if generated.fullmatch(path):
        git('checkout', '--ours', '--', path)
        git('add', '--force', '--', path)
        return 0
    own = rename(path, path)
    if own != path and os.path.isfile(own):
        merge_moved(path, own)
        git('rm', '--quiet', '--force', '--ignore-unmatch', '--', path)
    elif len(git('ls-files', '--unmerged', '--', path).splitlines()) < 3:
        # deleted on one side, changed on the other: what we removed stays out, what e2a removed goes when we never changed it
        if ' 2\t' in git('ls-files', '--unmerged', '--', path) and not is_only_renamed(path):
            return 1
        git('rm', '--quiet', '--force', '--ignore-unmatch', '--', path)
        return 0
    if '\0' in read(own):
        return 1
    text, left = resolve(read(own), own)
    write(own, text)
    if not left:
        git('add', '--force', '--', own)
    return left

def rename_added(conflicts:dict)->list:
    # the files and the lines e2a brought without a conflict, with our name. Returns the files where some were
    changed = []
    for path in git('diff', '--name-only', '--no-renames', '--diff-filter=A', 'HEAD').splitlines():
        own = rename(path, path)
        if own != path and not os.path.lexists(own):
            os.makedirs(os.path.dirname(own) or '.', exist_ok=True)
            git('mv', '--', path, own)
    for path in git('diff', '--name-only', '--diff-filter=AMR', 'HEAD').splitlines():
        if generated.fullmatch(path) or path in conflicts or path == 'tools/sync_e2a.py' or os.path.islink(path) or not os.path.isfile(path) or '\0' in read(path):
            continue
        lines = read(path).splitlines(keepends=True)
        added = set()
        for m in re.finditer(r'^@@ -\S+ \+(\d+)(?:,(\d+))? @@', git('diff', '--unified=0', 'HEAD', '--', path), re.MULTILINE):
            added.update(range(int(m.group(1)) - 1, int(m.group(1)) - 1 + int(m.group(2) or 1)))
        renamed = [rename(line, path) if i in added else line for i, line in enumerate(lines)]
        if renamed != lines:
            write(path, ''.join(renamed))
            git('add', '--force', '--', path)
            changed.append(path)
    return changed

def main()->int:
    parser = argparse.ArgumentParser(description='Merge the new commits of ebook2audiobook into this repository.')
    parser.add_argument('--url', default=e2a_url, help='Repository of ebook2audiobook, or a git remote. (default: %(default)s)')
    parser.add_argument('--branch', default=e2a_branch, help='Its branch, or a commit it has. (default: %(default)s)')
    parser.add_argument('--dry_run', action='store_true', help='Only tell what is new.')
    args = parser.parse_args()
    os.chdir(git('rev-parse', '--show-toplevel').strip())
    merge_head = git('rev-parse', '--git-path', 'MERGE_HEAD').strip()
    if os.path.isfile(merge_head):
        sys.exit('A merge is not finished. Settle its conflicts then "git commit", or give it up with "git merge --abort".')
    if git('status', '--porcelain', '--untracked-files=no'):
        sys.exit('Commit or put aside your changes first: the merge would mix with them.')
    git('fetch', '--no-tags', args.url, args.branch)
    head = git('rev-parse', 'FETCH_HEAD').strip()
    new = skip_ci.sub('', git('log', '--no-merges', '--format=- %s (%an, %h)', f'HEAD..{head}')).splitlines()
    if not git('rev-list', '--max-count=1', f'HEAD..{head}'):
        print('Nothing new in ebook2audiobook.')
        return 0
    print(f'New commits in ebook2audiobook: {len(new)}', *new, sep='\n')
    if args.dry_run:
        return 0
    git('-c', 'merge.conflictStyle=diff3', '-c', 'merge.renameLimit=5000', 'merge', '--no-commit', '--no-ff', head, is_checked=False)
    if not os.path.isfile(merge_head):
        sys.exit('The merge did not start, try it by hand to see why: git merge ' + head)
    found = dict.fromkeys(line.split('\t', 1)[1] for line in git('ls-files', '--unmerged').splitlines())
    conflicts = {path: left for path in found if (left := settle(path))}
    renamed = rename_added(conflicts)
    if found:
        print(f'\nConflicts settled: {len(found) - len(conflicts)} of {len(found)} files')
    if renamed:
        print('New lines with our name in them:', *renamed, sep='\n  ')
    title = f'Merge ebook2audiobook {head[:9]}, new commits: {len(new)}'
    message = '\n'.join([title, '', *new[:100], *([f'- and {len(new) - 100} more'] if len(new) > 100 else [])])
    if conflicts:
        # kept for the commit that ends the merge
        write(git('rev-parse', '--git-path', 'MERGE_MSG').strip(), message + '\n')
        print('\nTo settle by hand, then "git commit":', *(f'{path}: {left}' for path, left in conflicts.items()), sep='\n  ')
        return 1
    git('commit', '--quiet', '-m', message)
    print('\nMerged. Test it, then push.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
