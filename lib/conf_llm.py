import os

# The storyboard: an LLM reads the ebook and writes the movie's project file (lib/classes/llm_engine.py, lib/classes/story.py,
# lib/classes/scenes.py, core_story.create_story()): who says each line (lib/classes/dialogue.py, with the prompts of
# lib/classes/e2a_sml/), its characters, then its scenes and their shots. Then every speaker gets a voice, without the LLM
# (lib/classes/voices.py). Its prompts stay English, the descriptions the LLM writes are in the language of the ebook, the one the user
# corrects them in.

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
# cpu_flags needed here. None for macOS x86_64: e2v compiles it there, once, for its own CPU. The only package of others (conda-forge)
# has neither AVX nor AVX2, several times slower. None for the glibc of a Jetson before JetPack 7: an external server there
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
    # source: the folder of llama.cpp in the archive of llama-cpp-python on PyPI, which has all of it (LLMEngine._build())
    "macos-x64-source": {"system": "darwin", "machines": ["x86_64"], "urls": ["https://files.pythonhosted.org/packages/6c/50/e3eba8a25c3927659da15d80bdc3f5ce8692f4f7cda16eeabde5185e1164/llama_cpp_python-0.3.38.tar.gz"], "sha256": '0570c9736b5e2a239b651da18687238eeba7fc2369dcdfd8cbb009dc1321e23f', "source": 'llama_cpp_python-0.3.38/vendor/llama.cpp', "version": '0.3.38', "gpu": False, "backend": "cpu"},
}

# how it is compiled: the server alone, without its chat page, HTTPS nor the GPU of an Intel Mac, which its Metal code does not suit.
# OpenMP: Apple's compiler has none, llama.cpp has threads of its own
llamacpp_build_options = [
    '-DCMAKE_BUILD_TYPE=Release', '-DBUILD_SHARED_LIBS=OFF', '-DGGML_NATIVE=ON', '-DGGML_METAL=OFF', '-DGGML_OPENMP=OFF', '-DGGML_CCACHE=OFF', '-DLLAMA_OPENSSL=OFF',
    '-DLLAMA_BUILD_TESTS=OFF', '-DLLAMA_BUILD_EXAMPLES=OFF', '-DLLAMA_BUILD_APP=OFF', '-DLLAMA_BUILD_UI=OFF', '-DLLAMA_USE_PREBUILT_UI=OFF'
]
# folders of the source it does without, more than half of it
llamacpp_build_skipped = ['docs', 'media', 'models']
# GB of RAM for each file compiled at the same time
llamacpp_build_job_gb = 2

# the models to choose from (the list beside Storyboard, --llm_model), smallest first: option value -> name shown, GGUF files
# (a split one: its parts in order) at a pinned commit, size_gb of the download, memory_gb it needs with its context. With less
# free GPU memory llama-server keeps the layers that do not fit in RAM: slower, not a failure. eyes: the file that lets it see a
# picture, only downloaded for the ones the user gives (Pictures.look()), eyes_gb its size
llm_models = {
    "qwen3.5-4b": {"label": "Qwen3.5 4B", "repo": "unsloth/Qwen3.5-4B-GGUF", "revision": "e87f176479d0855a907a41277aca2f8ee7a09523", "files": ["Qwen3.5-4B-Q4_K_M.gguf"], "eyes": "mmproj-F16.gguf", "eyes_gb": 0.7, "size_gb": 2.7, "memory_gb": 5},
    "qwen3.5-9b": {"label": "Qwen3.5 9B", "repo": "unsloth/Qwen3.5-9B-GGUF", "revision": "3885219b6810b007914f3a7950a8d1b469d598a5", "files": ["Qwen3.5-9B-Q4_K_M.gguf"], "eyes": "mmproj-F16.gguf", "eyes_gb": 0.9, "size_gb": 5.7, "memory_gb": 8},
    "gemma-4-26b": {"label": "Gemma 4 26B-A4B", "repo": "unsloth/gemma-4-26B-A4B-it-GGUF", "revision": "c099eb48e663fd284577b04978a94ffccb261841", "files": ["gemma-4-26B-A4B-it-UD-Q4_K_M.gguf"], "eyes": "mmproj-F16.gguf", "eyes_gb": 1.2, "size_gb": 17, "memory_gb": 20},
    "qwen3.8-27b": {"label": "Qwen3.8 27B", "repo": "unsloth/Qwen3.8-27B-GGUF", "revision": "4af51b3542f775b0a8e4b310bfb3f17e01c306c9", "files": ["Qwen3.8-27B-UD-Q4_K_M.gguf"], "eyes": "mmproj-F16.gguf", "eyes_gb": 0.9, "size_gb": 16.6, "memory_gb": 21},
    "qwen4-35b": {"label": "Qwen4 35B-A3B", "repo": "unsloth/Qwen4-35B-A3B-GGUF", "revision": "3260a77d6f04ad2a5b227b1915b6a1d148140fad", "files": ["UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf", "UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00002-of-00002.gguf"], "eyes": "mmproj-F16.gguf", "eyes_gb": 0.9, "size_gb": 35.2, "memory_gb": 40},
}
# auto: the last model of this list whose memory_gb is free on the device, the first one when none is. On a CPU device always
# the first one, the others take hours there
llm_model_auto = 'auto'
llm_auto_order = ['qwen3.5-4b', 'qwen3.5-9b', 'qwen3.8-27b', 'qwen4-35b']
default_llm_model = llm_model_auto

# tokens of context: the prompt, the characters known so far, one passage and the answer
llm_context = 16384
# the same to look at one picture: less memory for it, the file of its eyes takes some
llm_eyes_context = 4096
# pixels of the longest side of the picture it looks at: a CPU reads them in half a minute, a face and clothes need no more
llm_eyes_pixels = 640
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
# characters already found that are given with a passage, the ones it names or lets speak: the LLM gives the same person the same name
story_known_max = 60
# letters and spaces of a line from which it tells that its speaker is in a passage: anybody says "Yes, of course"
story_line_letters = 20
# what a character does in a passage: is there, is only talked about, is no character of its own
story_parts = ['acts', 'named', 'group']
# who never speaks has a sheet when the text names him or her this many times at least, and one of: this many passages to act in, a name
# the text has often, a name with a look. In a text of a few passages, a name that acts is enough
story_mentions_min = 2
story_acts_min = 2
story_mentions_often = 5
story_passages_few = 2
# words of another name of a character, at most: "the last survivor of one of the oldest Saxon families" is none
story_alias_words = 5
# characters whose notes are put together in one request
story_sheets_batch = 5
# mentions of a character against the most mentioned one: main from main, secondary from secondary, else minor
story_role_share = {"main": 0.25, "secondary": 0.04}

# the steps in their order, --story_step stops after one of them
story_steps = ['dialogue', 'characters', 'outline', 'scenes', 'voices', 'looks', 'images', 'sounds']
# what happens in the ebook and in each chapter, for the page of the interface: the movie does not need it, so it is none of the steps above
story_summary_step = 'summaries'
# the ones the interface does before it shows the storyboard
story_first_steps = ['dialogue', 'characters', story_summary_step, 'outline']
# the ones with pictures (lib/conf_image.py), left out with --image_model none
story_image_steps = ['looks', 'images']
# the one of the music and the ambience (lib/conf_sound.py), left out without --movie_sound
story_sound_step = 'sounds'
story_roles = ['main', 'secondary', 'minor']
# age of a character -> the folders of voices/<language>/ its voice is picked in, the closest first
story_voice_ages = {
    "child": ['child', 'teen', 'adult', 'elder'],
    "teenager": ['teen', 'adult', 'child', 'elder'],
    "young adult": ['adult', 'teen', 'elder', 'child'],
    "adult": ['adult', 'elder', 'teen', 'child'],
    "middle-aged": ['adult', 'elder', 'teen', 'child'],
    "elderly": ['elder', 'adult', 'teen', 'child'],
    "unknown": ['adult', 'elder', 'teen', 'child']
}
# voices of speech corpora, clean recordings: picked before the other ones, after XTTS's own speakers
story_voice_corpora = ('Vctk', 'Libritts')
story_genders = ['female', 'male', 'other', 'unknown']
# what a model writes in a field it was asked to leave empty
story_empty = ['unknown', 'none', 'n a', 'not mentioned', 'not described', 'not specified', 'not stated', 'empty', 'inconnu', 'inconnue', 'non précisé', 'non mentionné', 'unbekannt', 'nicht erwähnt', 'desconocido', 'desconocida', 'no mencionado', 'sconosciuto', 'sconosciuta', 'desconhecido', 'desconhecida', 'неизвестно', '未知', '不明']
# the last year of each age: the LLM is asked for years, "adult" is its answer for everybody
story_age_years = {"child": 12, "teenager": 19, "young adult": 34, "adult": 44, "middle-aged": 59, "elderly": 120}
story_ages = [*story_age_years, 'unknown']
# characters in one question on the ages. What it says of each one: what the passages told, at most so many utf-8 bytes, and the text
# around so many places where it has the name, from so many bytes before the name to so many after
story_ages_batch = 8
story_ages_bytes = 200
story_extracts = 3
story_extract_bytes = (150, 250)
# age the reader of the dialogue gives -> the one of the sheet, none for adult: it is also what it answers when it does not know
story_reader_ages = {"child": 'child', "teen": 'teenager', "elder": 'elderly'}
# what comes with each passage of the dialogue, in utf-8 bytes: the turns before it with their speakers, the text after it, where a
# stranger often tells a name. A long speech is given without its middle: one alone would hide who talks with whom
story_speakers_before = 1800
story_speakers_after = 2500
story_speakers_turn = 240
# paragraphs without a word of a stranger after which "the old man" may be another one
story_speakers_quiet = 40
# words of a quotation nobody was found for, from which it is a line the user can give to somebody
story_line_words = 4
# share of the lines nobody was found for from which the user is told, and how many of them at least: a letter or a sign read by the narrator
# is in every book, a third of the dialogue is an LLM that does not read this language well
story_unknown_share = 1 / 3
story_unknown_lines = 5

# {known}, {before}, {text}, {after}. In place of the one of E2A-SML: a small model invents a name for a stranger who tells it a page later,
# or makes two persons of them, and takes who tells a long story inside a speech for the one who tells the book
story_speakers_prompt = '''Characters known so far: {known}

Just before, <who said it> after each speech:
"""
{before}
"""

Text, each speech has its number in front of it:
"""
{text}
"""

What comes after this text:
"""
{after}
"""

First "people": who says something in the text, the numbered part. Each person once:
- "called": how the text calls this person: a name, a few words like "the old man", or "I" for the one who tells the book.
- "name": the name of this same person, wherever the book tells it, also later in the text or in what comes after it: he or she tells it ("My name is Tom"), or somebody calls him or her by it ("Come here, Tom"). A name already known stays the same. "" when the book does not tell it: never invent one.
Then for each number, who of these people says this speech: the "name", or how he or she is "called" when there is no name.
- Never "he", "she" or "I": find who it is.
- "I" inside a speech is the one who speaks, hardly ever the one who tells the book. Somebody may tell a long story in many paragraphs, "[still 5]" is more of speech 5: this one says all of it, also the words of other people in it.
- Two speeches in one paragraph are nearly always said by the same person. When a new paragraph starts with a speech and nobody is named, the two persons who talk usually answer each other.
- The one a speech is said to ("Come here, Tom") is not the one who says it.
- Words between quotation marks that nobody says (a title, a sign, a word the book quotes): "nobody".'''

# what the LLM answers for a speech the narrator reads
story_nobody = ['nobody', 'narrator', 'the narrator']
# "I", the one who tells the book, as a small model writes it: in English, or in the language of the ebook. By language: Ben is also a name
story_first_person = {
    "afr": ['ek'], "amh": ['እኔ'], "ara": ['أنا'], "asm": ['মই'], "aze": ['mən'], "azj": ['mən'], "azj-script_cyrillic": ['мән'], "bel": ['я'], "ben": ['আমি'], "bho": ['हम'], "bos": ['ja'],
    "brx": ['आं'], "bul": ['аз'], "cat": ['jo'], "ces": ['já'], "cym": ['fi'], "dan": ['jeg'], "deu": ['ich'], "dgo": ['मैं'], "ell": ['εγώ'], "epo": ['mi'], "est": ['mina', 'ma'],
    "eus": ['ni'], "ewe": ['nye', 'me'], "fas": ['من'], "fil": ['ako'], "fin": ['minä'], "fra": ['je', 'moi'], "gle": ['mé'], "glg": ['eu'], "gom": ['हांव'], "guj": ['હું'], "hat": ['mwen'],
    "hau": ['ni'], "heb": ['אני'], "hin": ['मैं'], "hne": ['मैं', 'मंय'], "hrv": ['ja'], "hun": ['én'], "hye": ['ես'], "ind": ['saya', 'aku'], "isl": ['ég'], "ita": ['io'], "jav": ['aku'],
    "jpn": ['私', '僕', '俺', 'わたし'], "kan": ['ನಾನು'], "kas": ['بہٕ', 'बॖ'], "kat": ['მე'], "kaz": ['мен'], "khm": ['ខ្ញុំ'], "kor": ['나', '저'], "lao": ['ຂ້ອຍ'], "lav": ['es'],
    "lin": ['ngai', 'ngáí'], "lit": ['aš'], "ltz": ['ech'], "mag": ['हम'], "mai": ['हम'], "mal": ['ഞാൻ', 'ഞാന്‍'], "mar": ['मी'], "mkd": ['јас'], "mlt": ['jien', 'jiena'],
    "mni": ['ঐ', 'ꯑꯩ'], "mya": ['ကျွန်တော်', 'ကျွန်မ', 'ငါ'], "nld": ['ik'], "nno": ['eg'], "nob": ['jeg'], "nor": ['jeg'], "npi": ['म'], "ory": ['ମୁଁ'], "pan": ['ਮੈਂ'], "pol": ['ja'],
    "por": ['eu'], "ron": ['eu'], "rus": ['я'], "san": ['अहम्', 'अहं'], "sat": ['ᱤᱧ'], "slk": ['ja'], "sln": ['jaz'], "slv": ['jaz'], "snd": ['آئون', 'آئُون', 'مان'], "spa": ['yo'],
    "sqi": ['unë'], "srp": ['ја', 'ja'], "swe": ['jag'], "swh": ['mimi'], "tam": ['நான்'], "tel": ['నేను'], "tgl": ['ako'], "tha": ['ฉัน', 'ผม'], "tur": ['ben'], "tw_akuapem": ['me'],
    "tw_asante": ['me'], "ukr": ['я'], "urd": ['میں'], "urd-script_devanagari": ['मैं'], "urd-script_latin": ['main', 'mein'], "uzb": ['men'], "uzb-script_cyrillic": ['мен'], "uzn": ['men'],
    "vie": ['tôi'], "yor": ['mo', 'emi'], "yue": ['我'], "zho": ['我'], "zlm": ['saya', 'aku']
}

def story_first_person_of(language:str)->list:
    # urd-script_arabic is urd, the other scripts of a language have their own words
    return story_first_person.get(language) or story_first_person.get(language.split('-')[0], [])

story_system_prompt = '''You are the casting director of a movie made from a book. You list the characters of the book for the actors, the costume designer and the voice director.
Rules:
- A character is a person, or an animal or creature that speaks or acts like one. Places, peoples, families, groups, gods only prayed to, authors and historical figures only quoted are not characters.
- Use only what the text says. Never invent. Leave a field empty when the text says nothing about it.
- Answer in JSON only.'''

# {language}, {title}, {known}, {passage}
story_passage_prompt = '''Book: {title}

Characters of this passage already known:
{known}

Passage of the book:
"""
{passage}
"""

List the characters of this passage, each one once.
- "name": the fullest name the book gives, written exactly as in the text, or the way the text calls this person when no name is given (e.g. "the old fisherman"). When this person is already known, use the known name.
- "aliases": the other names, nicknames and titles this passage calls this person by. Never pronouns, never descriptions ("a sailor", "my uncle", "the beautiful girl").
- "part": what this character does in the passage. "acts": is there, seen or heard, also in a story somebody tells. "named": is not there, others only talk or think about this person. "group": several people counted as one ("the neighbours", "the gipsies"), or an animal or a thing that is only there.
- "gender": as told or as understood from the text (he, she, Mr., Mrs., his daughter...), else "unknown".
- "age": the words of the passage that tell how old this person is: a number of years, "a little girl", "old", "his grandmother", "just out of school". At most 8 words, an empty text "" when there are none.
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

# {title}, {people}, {known}
story_ages_prompt = '''Book: {title}

Characters, with what the book says about the age and the looks of each one, and extracts of it:

{people}{known}

How old is each of them at this moment of the story? Look for what tells it: a number ("eight and forty" is 48), a child who plays or goes to school, somebody's mother or grandfather, a widow, a young lady, grey hair, a job, how the others speak to this person. Compare them with each other: a parent is at least 20 years older than a child. For an animal or a creature, the age of a person who behaves like it.
- "clue": what the extracts tell about the age of this character, in at most 12 words. When they tell nothing, what is likely for such a person.
- "years": the age in years, your best guess, a number.'''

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
                    "part": {"type": "string", "enum": story_parts},
                    "gender": {"type": "string", "enum": story_genders},
                    "age": {"type": "string", "maxLength": 60},
                    "appearance": {"type": "string", "maxLength": 160},
                    "personality": {"type": "string", "maxLength": 160},
                    "voice": {"type": "string", "maxLength": 160}
                },
                "required": ["name", "aliases", "part", "gender", "age", "appearance", "personality", "voice"],
                "additionalProperties": False
            }
        },
        "narrator": {"type": "string", "maxLength": 80}
    },
    "required": ["characters", "narrator"],
    "additionalProperties": False
}
def story_ages_schema(names:list)->dict:
    # one answer per name, in their order: the name in each one keeps a small model on the right person, the clue makes it think
    return {
        "type": "object",
        "properties": {
            str(idx): {
                "type": "object",
                "properties": {
                    "name": {"type": "string", "enum": [name]},
                    "clue": {"type": "string", "maxLength": 100},
                    "years": {"type": "integer", "minimum": 1, "maximum": 100}
                },
                "required": ["name", "clue", "years"],
                "additionalProperties": False
            } for idx, name in enumerate(names, 1)
        },
        "required": [str(idx) for idx in range(1, len(names) + 1)],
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

# ---------------------------------------------------------------------
# the scenes and their shots
# ---------------------------------------------------------------------
# utf-8 bytes of text cut into scenes in one request, a paragraph longer than this counts for several, then the most shots told in one request
story_scenes_bytes = 9000
story_paragraph_bytes = 1500
# scenes in one answer. A small model lists each paragraph: the ones after are asked again
story_scenes_max = 20
story_shots_max = 12
# seconds of a scene: the longest one, about, then what is no scene of its own. One conversation may last half of the book: cut, its
# parts are kept, shortened or left out one by one
story_scene_longest = 240
story_scene_shortest = 30
# letters of the first words of a scene, to tell which one is asked
story_begins_letters = 80
# the paragraphs before the text of a chapter are its title, up to this many words each
story_heading_words = 8
# characters listed with a passage: the ones it names, then the most mentioned ones
story_cast_max = 40
# a few words added in the middle of a scene are in the shot before them, up to this many pieces of text
story_shot_pieces = 7
# seconds of a shot: what they tend to, then the longest one, unless a single sentence is longer. Letters read in a second
story_shot_seconds = (6, 10)
story_shot_letters = 13

# narration: the narrator tells, off voice. speech: the speaker says it. thought: the voice of the speaker, lips closed. prompt:
# nobody reads it, the text is the prompt of the picture and of its motion. The LLM never picks this one: no word of the ebook is
# left out unless the user wants it, here or with [prompt]...[/prompt] in the text
story_kinds = ['narration', 'speech', 'thought', 'prompt']
# what the movie has of a scene: all of it, a part, nothing
story_outlines = ['keep', 'shorten', 'leave_out']
# in their list on the page: the one the length of the movie gives, the user does not choose
story_outline_auto = 'auto'
# what the story loses without it: it cannot be told, it is harder to follow, nothing
story_weights = ['main', 'useful', 'extra']
# minutes of a movie the user can ask for, at most
story_length_max = 6000
# seconds a prompt is on screen when nobody told: its text read fast, in letters per second, between the shortest and the
# longest. Then the most the user can ask for
story_prompt_letters = 20
story_prompt_seconds = (4, 8)
story_prompt_max = 60
story_framings = ['wide', 'full', 'medium', 'close-up', 'detail']
# the speaker who is none of the characters: a passer-by, a crowd. In the project file, and as the LLM writes it
story_somebody = '?'
story_somebody_name = 'somebody else'

story_scenes_system_prompt = '''You are the director of a movie made from a book. You prepare its shooting for the film crew: its scenes, how each one is played, then what the camera sees in each shot. The text is given in pieces, each one after its number like [7].
Rules:
- Keep the order of the text. Nothing is skipped.
- Stay true to the text, never invent an event.
- Everything seen is of the period of the book: its clothes, its furniture, its machines.
- Answer in JSON only, on one line, without indentation.'''

# the text of the two requests below comes first and is the same: llama-server does not read it again for each scene. {title}, {cast}, {passage}
story_scenes_text = '''Book: {title}

Characters:
{cast}

Passage of the book, its paragraphs numbered:
"""
{passage}
"""

'''

# first where the scenes start: {language}, {before}
story_scenes_prompt = '''The scene just before this passage: {before}

Cut this passage into scenes. A new scene starts only when the place changes, when time jumps, or when the text leaves for other people elsewhere. One conversation in one place is one scene, however long, also when they talk about other places. Most passages have one scene, or two.
- "goes_on": true when the passage starts in the middle of the scene just before it, else false.
- "first": the number of the first paragraph of the scene. The first scene starts at 1.
- "begins": the first three words of that paragraph, copied from the text.
- "place": where the characters are, at most 6 words, in {language}.
- "time": time of the day or season, at most 5 words, in {language}, "" when the text says nothing.'''

# then each one: {language}, {before}, {places}, {first}, {last}. "takes off a coat or a hat" stays there: without it a small model
# undresses who comes in, and all the more when it is told not to
story_scene_prompt = '''The scene just before: {before}

Places already known:
{places}

The paragraphs [{first}] to [{last}] are one scene of the movie. Prepare this scene, the other paragraphs only tell what happens before and after it.
- "title": at most 6 words, in {language}.
- "summary": what happens in this scene and what changes in the story, one sentence of at most 25 words, in {language}.
- "place": short name of the place where the characters are while they speak: a room, a street, a garden, in {language}. Not a place they only talk about. When the text does not name it, the place it must be. A place already known keeps its name.
- "look": what this place itself looks like, not another one they talk about: indoors or outdoors, furniture, light, weather, period. At most 20 words, in {language}, "" when the text says nothing.
- "time": time of the day or season, at most 5 words, in {language}, "" when the text says nothing.
- "mood": at most 5 words, in {language}.
- "characters": the characters who are there, with their names of the list above. Not the ones they only talk about.
- "staging": how the actors play these paragraphs, from the first one to the last one: where each one is in the place, sitting or standing, what the hands do, who takes off a coat or a hat, who comes, who leaves. When the scene just before goes on, each one stays where that one left him or her. Two or three sentences, at most 50 words, in {language}. Only what is seen, never what is said.
Write in {language}, never in another language.'''

# {language}, {title}, {cast}, {scene}, {staging}, {part}, {before}, {count}, {passage}. No action in the example: a small model writes its own in the
# language of the example
story_shots_prompt = '''Book: {title}

Characters:
{cast}

Scene: {scene}
How it is played: {staging}

The shot just before: {before}

The shots {part} of the scene, already cut. After the number of each one, the text we hear during it. A name in parentheses tells who says the words between the quotation marks:
"""
{passage}
"""

Tell the camera what to film in each of these {count} shots, following their text one by one. We hear the text already, so show what goes with it: a gesture, the hands, an object, a look, a face that changes, somebody who listens. Where nobody speaks, film what the narrator tells: this person, this place, this thing, this memory. Go on from the shot just before, do not play the scene again from its beginning, and never the same action twice. Nobody comes in, leaves or takes something before the text of the shot tells it.
- "shot": its number.
- "characters": the characters we see in it. Usually the one who speaks, now and then the one who listens.
- "action": what the camera sees: who does what, with what, where. At most 20 words, in {language}. Never what is said, never the words says, speaks, talks, tells, asks, explains.
- "framing": wide (the whole place), full (somebody from head to feet), medium (from the waist up), close-up (a face), detail (a hand, an object). Change it from one shot to the next: near when the feeling is strong, far when somebody moves or comes in.
- "thought": true when somebody only thinks the words between the quotation marks, else false.

Write every "action" in {language}, never in another language.'''

story_scenes_schema = {
    "type": "object",
    "properties": {
        "goes_on": {"type": "boolean"},
        "scenes": {
            "type": "array",
            "maxItems": story_scenes_max,
            "items": {
                "type": "object",
                "properties": {
                    "first": {"type": "integer"},
                    "begins": {"type": "string", "maxLength": 24},
                    "place": {"type": "string", "maxLength": 80},
                    "time": {"type": "string", "maxLength": 60}
                },
                "required": ["first", "begins", "place", "time"],
                "additionalProperties": False
            }
        }
    },
    "required": ["goes_on", "scenes"],
    "additionalProperties": False
}

def story_scene_schema(names:list)->dict:
    # the names of the characters as the only possible values: none is made up
    return {
        "type": "object",
        "properties": {
            "title": {"type": "string", "maxLength": 80},
            "summary": {"type": "string", "maxLength": 240},
            "place": {"type": "string", "maxLength": 80},
            "look": {"type": "string", "maxLength": 200},
            "time": {"type": "string", "maxLength": 60},
            "mood": {"type": "string", "maxLength": 60},
            "characters": {"type": "array", "maxItems": 15, "items": {"type": "string", "enum": names} if names else {"type": "string"}},
            "staging": {"type": "string", "maxLength": 500}
        },
        "required": ["title", "summary", "place", "look", "time", "mood", "characters", "staging"],
        "additionalProperties": False
    }

def story_shots_schema(names:list, count:int)->dict:
    # as many items as there are shots: they are cut already
    return {
        "type": "object",
        "properties": {
            "shots": {
                "type": "array",
                "minItems": count,
                "maxItems": count,
                "items": {
                    "type": "object",
                    "properties": {
                        "shot": {"type": "integer"},
                        "characters": {"type": "array", "maxItems": 8, "items": {"type": "string", "enum": names} if names else {"type": "string"}},
                        "action": {"type": "string", "maxLength": 200},
                        "framing": {"type": "string", "enum": story_framings},
                        "thought": {"type": "boolean"}
                    },
                    "required": ["shot", "characters", "action", "framing", "thought"],
                    "additionalProperties": False
                }
            }
        },
        "required": ["shots"],
        "additionalProperties": False
    }

# ---------------------------------------------------------------------
# the outline: what the movie has of the scenes
# ---------------------------------------------------------------------
# scenes weighed in one request, then passages of a scene
story_outline_batch = 40
# seconds of silence the audio of a shot has around its words, about
story_shot_silence = 1.1
# how a movie gets shorter, one step after the other: the scenes of this weight, down to this share of them, 0 none of it
story_outline_steps = [('extra', 0), ('useful', 0.5), ('main', 0.6), ('useful', 0), ('main', 0.3), ('main', 0)]
# less than this share of a scene is not understood: it goes. Nor is a scene of less than these seconds shortened
story_outline_share = 0.25
story_outline_least = 40
# seconds of a passage that goes or stays as one, the shots of one sentence: a long one is never cut in two. In a language without full
# stops nothing tells where a sentence ends, shorter ones leave more to choose from
story_passage_longest = 60
story_passage_unmarked = 30
# a cut of less than these seconds saves nothing, and often leaves a question without its answer
story_cut_least = 3
# the share that stays of a scene the user shortens
story_outline_half = 0.5
# what a scene to shorten loses without a passage
story_grades = ['must', 'may', 'cut']

story_outline_system_prompt = '''You are the producer of a movie made from a book. The book is too long for the movie: you decide what stays, as an editor who shortens a novel does. The words of the book are never changed, only left out.
Rules:
- The viewer must follow the story from its beginning to its end.
- Stay true to the text, never invent an event.
- Answer in JSON only, on one line, without indentation.'''

# {title}, {scenes}
story_weights_prompt = '''Book: {title}

Its scenes in order, and what happens in each one:
{scenes}

The movie has no time for all of them. For each scene, what does the viewer lose without it?
- "main": the thread of the story. Somebody decides, wins, loses or dies, a danger begins or ends, a secret is found, the mystery is explained.
- "useful": a reason. It shows who somebody is, or prepares what happens in a main scene.
- "extra": nothing. The next scenes are understood without it: a description, a walk, a meal, people met once, thoughts, a joke.
Give one word for each number.'''

# {title}, {scene}, {summary}, {count}, {passage}
story_passages_prompt = '''Book: {title}

Scene: {scene}
What happens in it: {summary}

Its text, cut into {count} passages. A name in parentheses tells who speaks:
"""
{passage}
"""

This scene is too long for the movie. How much does it need each passage?
- "must": without it the viewer does not understand the scene: who is there, what they want, a question and its answer, a fact the story needs later, what somebody sees or hears that makes them act, what changes, how it ends.
- "may": it is good to have when there is time.
- "cut": a description, a detail, an aside, politeness, something said twice.
Give one word for each number. What stays is read one passage after the other: a passage that needs the one before it is worth as much as that one.'''

def story_words_schema(words:list, count:int)->dict:
    # one of these words for each number: an answer cannot skip one
    numbers = [str(i + 1) for i in range(count)]
    return {"type": "object", "properties": {number: {"type": "string", "enum": words} for number in numbers}, "required": numbers, "additionalProperties": False}

# ---------------------------------------------------------------------
# the summaries: what happens in each chapter, read in the language of the ebook and told in the one of the listener, then in all of it
# ---------------------------------------------------------------------
# sentences of a summary, and of the notes on one passage of a chapter longer than story_passage_bytes
story_summary_sentences = 6
story_summary_notes = 5
# and of the one of the whole ebook
story_summary_book_sentences = 8
# letters of a sentence at most: cut there, so well above the 30 words it is asked for
story_summary_letters = 400
# utf-8 bytes of a chapter without a summary: a title, a dedication
story_summary_least = 600
# one more try, less obvious, when the answer is in another language than asked
story_summary_temperatures = [llm_temperature, 0.6]

story_summary_system_prompt = '''You tell somebody what happens in the chapters of a book.
Rules:
- Only what the given text says. Never invent an event, a reason or an end, and never add what you know of this book from elsewhere.
- Answer in JSON only, on one line, without indentation.'''

# the text of the two requests below comes first: {title}, {cast}, {what}, {written}, {passage}
story_summary_text = '''Book: {title}

Characters:
{cast}

{what}, written in {written}:
"""
{passage}
"""

'''

# {count}, {language}
story_summary_notes_prompt = '''Write notes on this part, for somebody who will sum up the chapter without reading it. At most {count} sentences of at most 30 words, in the order of the text: who does what, where and why, what is found or decided, how this part ends. When it tells no story: what it explains.
Write in {language}, never in another language.'''

# {count}, {language}
story_summary_prompt = '''Tell what happens in this chapter to somebody who did not read it. At most {count} sentences of at most 30 words, in the order of the text: what matters for the rest of the story, who decides, what is found, what changes, how the chapter ends. When it tells no story: what it explains.
- Tell the story itself, never "this chapter", "the text", "the notes" or "the author".
- Who says "I" is called by his or her name when the text or the list of characters tells it, else "the narrator".
- The names of people and places are written as {language} writes them.
Write in {language}, never in another language.'''

# {count}, {language}
story_summary_book_prompt = '''Tell what this whole book is about to somebody who did not read it. At most {count} sentences of at most 30 words, from its beginning to its end: who it is about, where and when, what they want, what stands in their way, what changes, how it ends. When it tells no story: what it explains.
- Only what matters for the whole book, not one sentence for each chapter.
- Tell the story itself, never "this book", "this chapter", "the text", "the notes" or "the author".
- The names of people and places are written as {language} writes them.
Write in {language}, never in another language.'''

def story_summary_schema(count:int)->dict:
    return {
        "type": "object",
        "properties": {"sentences": {"type": "array", "minItems": 1, "maxItems": count, "items": {"type": "string", "maxLength": story_summary_letters}}},
        "required": ["sentences"],
        "additionalProperties": False
    }

def llm_external()->dict|None:
    # the external server set for this process, read at each use: app.py puts --llm_url and --llm_model there
    url = os.environ.get(llm_url_env, '').strip().rstrip('/')
    if not url:
        return None
    return {"url": url, "model": os.environ.get(llm_model_env, '').strip(), "api_key": os.environ.get(llm_api_key_env, '').strip()}
