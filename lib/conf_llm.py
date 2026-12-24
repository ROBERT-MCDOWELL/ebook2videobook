import os

# The story step: an LLM reads the ebook and writes the movie's project file (lib/classes/llm_engine.py, lib/classes/story.py,
# core.create_story()). For now its characters, the screenplay and the storyboard come next. Its prompts stay English, the
# descriptions the LLM writes are in the language of the ebook, the one the user corrects them in.

# ---------------------------------------------------------------------
# where the LLM runs: llama.cpp's llama-server on this machine, or any OpenAI compatible server
# ---------------------------------------------------------------------
# an external server (Ollama, LM Studio, vLLM, a cloud API...): its url up to /v1, --llm_url in headless mode. Never a field
# of the interface nor a session value: whoever opens a shared interface would choose where the server sends the key and the
# text of the ebook
llm_url_env = 'E2V_LLM_URL'
llm_api_key_env = 'E2V_LLM_API_KEY'
# the model of the external server, the first one it lists when not set
llm_model_env = 'E2V_LLM_MODEL'

# llama.cpp (ggml-org/llama.cpp), pinned: a release comes out several times a day. Its archives hold every CPU variant, no
# cpu_flags needed here. No package for macOS x86_64 nor for the glibc of a Jetson before JetPack 7: an external server there
llamacpp_version = 'b13679'
llamacpp_release = f'https://github.com/ggml-org/llama.cpp/releases/download/{llamacpp_version}'
# same keys as audiocpp_packages (lib/conf_models.py): gpu, backend, sm_min (oldest NVIDIA GPU the CUDA build has kernels for),
# glibc_min, macos_min. system, machines: where it runs. Best first for each machine
llamacpp_packages = {
    "linux-x64-cuda13": {"system": "linux", "machines": ["x86_64", "amd64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-ubuntu-cuda-13.5-x64.tar.gz", f"{llamacpp_release}/cudart-llama-{llamacpp_version}-bin-ubuntu-cuda-13.5-x64.tar.gz"], "gpu": True, "backend": "cuda", "sm_min": 75, "glibc_min": "2.39"},
    "linux-x64-cuda12": {"system": "linux", "machines": ["x86_64", "amd64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-ubuntu-cuda-12.8-x64.tar.gz", f"{llamacpp_release}/cudart-llama-{llamacpp_version}-bin-ubuntu-cuda-12.8-x64.tar.gz"], "gpu": True, "backend": "cuda", "glibc_min": "2.39"},
    "linux-x64-vulkan": {"system": "linux", "machines": ["x86_64", "amd64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-ubuntu-vulkan-x64.tar.gz"], "gpu": True, "backend": "vulkan", "glibc_min": "2.35"},
    "linux-x64-cpu": {"system": "linux", "machines": ["x86_64", "amd64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-ubuntu-x64.tar.gz"], "gpu": False, "backend": "cpu", "glibc_min": "2.35"},
    "linux-arm64-cuda13": {"system": "linux", "machines": ["aarch64", "arm64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-ubuntu-cuda-13.5-arm64.tar.gz", f"{llamacpp_release}/cudart-llama-{llamacpp_version}-bin-ubuntu-cuda-13.5-arm64.tar.gz"], "gpu": True, "backend": "cuda", "sm_min": 75, "glibc_min": "2.39"},
    "linux-arm64-vulkan": {"system": "linux", "machines": ["aarch64", "arm64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-ubuntu-vulkan-arm64.tar.gz"], "gpu": True, "backend": "vulkan", "glibc_min": "2.39"},
    "linux-arm64-cpu": {"system": "linux", "machines": ["aarch64", "arm64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-ubuntu-arm64.tar.gz"], "gpu": False, "backend": "cpu", "glibc_min": "2.39"},
    "windows-x64-cuda13": {"system": "win32", "machines": ["amd64", "x86_64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-win-cuda-13.5-x64.zip", f"{llamacpp_release}/cudart-llama-bin-win-cuda-13.5-x64.zip"], "gpu": True, "backend": "cuda", "sm_min": 75},
    "windows-x64-cuda12": {"system": "win32", "machines": ["amd64", "x86_64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-win-cuda-12.4-x64.zip", f"{llamacpp_release}/cudart-llama-bin-win-cuda-12.4-x64.zip"], "gpu": True, "backend": "cuda"},
    "windows-x64-vulkan": {"system": "win32", "machines": ["amd64", "x86_64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-win-vulkan-x64.zip"], "gpu": True, "backend": "vulkan"},
    "windows-x64-cpu": {"system": "win32", "machines": ["amd64", "x86_64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-win-cpu-x64.zip"], "gpu": False, "backend": "cpu"},
    "windows-arm64-cpu": {"system": "win32", "machines": ["arm64", "aarch64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-win-cpu-arm64.zip"], "gpu": False, "backend": "cpu"},
    "macos-arm64": {"system": "darwin", "machines": ["arm64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-macos-arm64.tar.gz"], "gpu": True, "backend": "metal", "macos_min": "13.3"},
    "macos-arm64-cpu": {"system": "darwin", "machines": ["arm64"], "urls": [f"{llamacpp_release}/llama-{llamacpp_version}-bin-macos-arm64.tar.gz"], "gpu": False, "backend": "cpu", "macos_min": "13.3"},
}

# the models to choose from (the list beside Characters, --llm_model), smallest first: option value -> name shown, GGUF files
# (a split one: its parts in order) at a pinned commit, size_gb of the download, memory_gb it needs with its context. With less
# free GPU memory llama-server keeps the layers that do not fit in RAM: slower, not a failure
llm_models = {
    "qwen3.5-4b": {"label": "Qwen3.5 4B", "repo": "unsloth/Qwen3.5-4B-GGUF", "revision": "e87f176479d0855a907a41277aca2f8ee7a09523", "files": ["Qwen3.5-4B-Q4_K_M.gguf"], "size_gb": 2.7, "memory_gb": 5},
    "qwen3.5-9b": {"label": "Qwen3.5 9B", "repo": "unsloth/Qwen3.5-9B-GGUF", "revision": "3885219b6810b007914f3a7950a8d1b469d598a5", "files": ["Qwen3.5-9B-Q4_K_M.gguf"], "size_gb": 5.7, "memory_gb": 8},
    "gemma-4-26b": {"label": "Gemma 4 26B-A4B", "repo": "unsloth/gemma-4-26B-A4B-it-GGUF", "revision": "c099eb48e663fd284577b04978a94ffccb261841", "files": ["gemma-4-26B-A4B-it-UD-Q4_K_M.gguf"], "size_gb": 17, "memory_gb": 20},
    "qwen3.8-27b": {"label": "Qwen3.8 27B", "repo": "unsloth/Qwen3.8-27B-GGUF", "revision": "4af51b3542f775b0a8e4b310bfb3f17e01c306c9", "files": ["Qwen3.8-27B-UD-Q4_K_M.gguf"], "size_gb": 16.6, "memory_gb": 21},
    "qwen4-35b": {"label": "Qwen4 35B-A3B", "repo": "unsloth/Qwen4-35B-A3B-GGUF", "revision": "3260a77d6f04ad2a5b227b1915b6a1d148140fad", "files": ["UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf", "UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00002-of-00002.gguf"], "size_gb": 35.2, "memory_gb": 40},
}
# auto: the last model of this list whose memory_gb is free on the device, the first one when none is. On a CPU device always
# the first one, the others take hours there
llm_model_auto = 'auto'
llm_auto_order = ['qwen3.5-4b', 'qwen3.5-9b', 'qwen3.8-27b', 'qwen4-35b']
default_llm_model = llm_model_auto

# tokens of context: the prompt, the characters known so far, one passage and the answer
llm_context = 16384
# answers must not vary much, 0 makes small models repeat themselves
llm_temperature = 0.2
# tokens of the answer: a passage listing more characters than that is read again in two halves
llm_max_tokens = 4096
# seconds without a single byte from the server before giving up: a CPU takes minutes to read a passage, llama-server tells how
# far it is meanwhile, an external one may not
llm_timeout = 900

# ---------------------------------------------------------------------
# the characters of the story
# ---------------------------------------------------------------------
# utf-8 bytes of one passage, cut between sentences: about 3 bytes per token whatever the script, so 4000 tokens at most.
# Longer passages are faster but small models forget characters
story_passage_bytes = 12000
# characters already found that are given with each passage, the most mentioned ones: the LLM gives the same person the same name
story_known_max = 60
# characters whose notes are put together in one request
story_sheets_batch = 5
# mentions of a character against the most mentioned one: main from main, secondary from secondary, else minor
story_role_share = {"main": 0.25, "secondary": 0.04}

# the steps --story_step can stop after
story_steps = ['characters']
story_roles = ['main', 'secondary', 'minor']
story_genders = ['female', 'male', 'other', 'unknown']
# what a model writes in a field it was asked to leave empty
story_empty = ['unknown', 'none', 'n a', 'not mentioned', 'not described', 'not specified', 'not stated', 'empty', 'inconnu', 'inconnue', 'non précisé', 'non mentionné', 'unbekannt', 'nicht erwähnt', 'desconocido', 'desconocida', 'no mencionado', 'sconosciuto', 'sconosciuta', 'desconhecido', 'desconhecida', 'неизвестно', '未知', '不明']
story_ages = ['child', 'teenager', 'young adult', 'adult', 'elderly', 'unknown']

story_system_prompt = '''You are the casting director of a movie made from a book. You list the characters of the book for the actors, the costume designer and the voice director.
Rules:
- A character is a person, or an animal or creature that speaks or acts like one. Places, peoples, families, groups, gods only prayed to, authors and historical figures only quoted are not characters.
- Use only what the text says. Never invent. Leave a field empty when the text says nothing about it.
- Answer in JSON only.'''

# {language}, {title}, {known}, {passage}
story_passage_prompt = '''Book: {title}

Characters already known:
{known}

Passage of the book:
"""
{passage}
"""

List every character who takes part in this passage.
- "name": the fullest name the book gives, written exactly as in the text, or the way the text calls this person when no name is given (e.g. "the old fisherman"). When this person is already known, use the known name.
- "aliases": the other names, nicknames and titles this passage calls this person by. Never pronouns, never descriptions ("a sailor", "my uncle", "the beautiful girl").
- "gender", "age": as told or as understood from the text (he, she, Mr., Mrs., his daughter...), else "unknown".
- "appearance": what the text says about the face, hair, body, clothes. At most 15 words, in {language}.
- "personality": temper and manners shown in the passage. At most 10 words, in {language}.
- "voice": how this person sounds: tone, accent, pace. At most 10 words, in {language}.
- When the passage says nothing about the appearance, the personality or the voice, answer an empty text "" for it.
- "narrator": the name of the character who tells the story as "I" outside the dialogues, empty when nobody does.
Write "appearance", "personality" and "voice" in {language}, never in another language.'''

# {names}
story_same_prompt = '''These characters were listed passage after passage, so the same person may be there twice under two names.

{names}

Group the names that are certainly the same person (a first name and the full name, a nickname, a title). Two members of one family are two persons. When in doubt, leave them apart. Give only the groups of two names or more, an empty list when there is none.'''

# {language}, {title}, {notes}
story_sheets_prompt = '''Book: {title}

Notes taken about its characters while reading the book, in order:

{notes}

Write the final sheet of each of these characters from its notes.
- "appearance": one or two sentences a painter could work from: age, build, face, hair, clothes. The usual look, not the one of a single scene. In {language}.
- "personality": one sentence, in {language}.
- "voice": one sentence for the voice director: tone, accent, pace. In {language}.
- Keep to the notes. Leave a field empty when they say nothing about it.
Write "appearance", "personality" and "voice" in {language}, never in another language.'''

# maxLength and maxItems: a small model can repeat one sentence until the end of the answer, they stop it. For llama-server
# only, other servers may refuse them (lib/classes/llm_engine.py)
story_passage_schema = {
    "type": "object",
    "properties": {
        "characters": {
            "type": "array",
            "maxItems": 25,
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "maxLength": 80},
                    "aliases": {"type": "array", "maxItems": 8, "items": {"type": "string", "maxLength": 80}},
                    "gender": {"type": "string", "enum": story_genders},
                    "age": {"type": "string", "enum": story_ages},
                    "appearance": {"type": "string", "maxLength": 160},
                    "personality": {"type": "string", "maxLength": 160},
                    "voice": {"type": "string", "maxLength": 160}
                },
                "required": ["name", "aliases", "gender", "age", "appearance", "personality", "voice"],
                "additionalProperties": False
            }
        },
        "narrator": {"type": "string", "maxLength": 80}
    },
    "required": ["characters", "narrator"],
    "additionalProperties": False
}
story_same_schema = {
    "type": "object",
    "properties": {
        "groups": {"type": "array", "maxItems": 40, "items": {"type": "array", "maxItems": 6, "items": {"type": "string", "maxLength": 80}}}
    },
    "required": ["groups"],
    "additionalProperties": False
}
story_sheets_schema = {
    "type": "object",
    "properties": {
        "characters": {
            "type": "array",
            "maxItems": 5,
            "items": {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "maxLength": 80},
                    "gender": {"type": "string", "enum": story_genders},
                    "age": {"type": "string", "enum": story_ages},
                    "appearance": {"type": "string", "maxLength": 400},
                    "personality": {"type": "string", "maxLength": 400},
                    "voice": {"type": "string", "maxLength": 400}
                },
                "required": ["name", "gender", "age", "appearance", "personality", "voice"],
                "additionalProperties": False
            }
        }
    },
    "required": ["characters"],
    "additionalProperties": False
}

def llm_external()->dict|None:
    # the external server set for this process, read at each use: app.py puts --llm_url and --llm_model there
    url = os.environ.get(llm_url_env, '').strip().rstrip('/')
    if not url:
        return None
    return {"url": url, "model": os.environ.get(llm_model_env, '').strip(), "api_key": os.environ.get(llm_api_key_env, '').strip()}
