# python tools/sync_sml.py [commit] [owner/repository]: the reader of E2A-SML that finds who speaks (lib/classes/e2a_sml/), as it is at this
# commit, by default the last one of main. Its files are never changed here: a fix goes in E2A-SML, then comes back with this script.
import hashlib, json, os, sys, urllib.request

sml_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib', 'classes', 'e2a_sml')
# without its llama.cpp part: LLMEngine is the one of e2v
sml_files = ['llm_config.py', 'llm_reader.py']

def fetch(url:str)->bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": 'sync_sml'}), timeout=60) as response:
        return response.read()

def main()->None:
    with open(os.path.join(sml_dir, 'source.json'), 'r', encoding='utf-8') as f:
        source = json.load(f)
    repo = sys.argv[2] if len(sys.argv) > 2 else source['repo']
    commit = json.loads(fetch(f"https://api.github.com/repos/{repo}/commits/{sys.argv[1] if len(sys.argv) > 1 else 'main'}"))['sha']
    files = {name: fetch(f'https://raw.githubusercontent.com/{repo}/{commit}/sml_extractor/{name}') for name in sml_files}
    for name, content in files.items():
        with open(os.path.join(sml_dir, name), 'wb') as f:
            f.write(content)
    source = {"repo": repo, "commit": commit, "files": {name: hashlib.sha256(content).hexdigest() for name, content in files.items()}}
    with open(os.path.join(sml_dir, 'source.json'), 'w', encoding='utf-8') as f:
        f.write(json.dumps(source, indent=2) + '\n')
    print(f'E2A-SML {repo} {commit[:9]}: {", ".join(files)}. Now python tests/run.py')

if __name__ == '__main__':
    main()
