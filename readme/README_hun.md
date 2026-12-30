<a id="ebook2videobook"></a>
# 📚 E-könyvből hangoskönyv (E2V)
> [!NOTE]
**Early development: ebook2videobook turns an ebook into a movie, see [Storyboard of the movie](#storyboard).**<br>
It starts from [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, by Drew Thomasson and its contributors (Apache 2.0),<br>
and still does all that ebook2audiobook does: ebook to audiobook. Most of what is below describes that.<br>
Not on PyPI nor Docker Hub yet: install it from this repo and build the Docker image locally.

CPU/GPU átalakító e-könyvből hangoskönyvvé fejezetekkel és metaadatokkal<br/>
fejlett TTS-motorok használatával és még sok mással.<br/>
Támogatja a hangklónozást és az 1696 nyelvet!
> [!IMPORTANT]
**Ez az eszköz kizárólag DRM-mentes, legálisan beszerzett e-könyvekhez használható.** <br>
A szerzők nem felelősek a szoftver bárminemű visszaéléséért, sem az ebből eredő jogi következményekért. <br>
Használd ezt az eszközt felelősségteljesen, az összes vonatkozó törvénnyel összhangban.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Köszönjük, hogy támogatja az ebook2videobook fejlesztőket!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Futtatás helyileg
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)UTASÍTÁSOK
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Futtatás távolról
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Grafikus felület (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Kattints a webes GUI képeinek megtekintéséhez</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demók

**Az új alapértelmezett hang demója**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>További demók</summary>

**ASMR hang** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Esős napi hang**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett hang**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough hang** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Példa**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Tartalomjegyzék
- [ebook2videobook](#ebook2videobook)
- [Features](#features)
- [GUI Interface](#gui-interface)
- [Demos](#demos)
- [Supported Languages](#supported-languages)
- [Minimum Requirements](#hardware-requirements)
- [Usage](#instructions)
  - [Run Locally](#instructions)
    - [Launching Gradio Web Interface](#instructions)
    - [Install with pip / pipx](#pip-install)
    - [Basic Headless Usage](#basic-usage)
    - [Headless Custom XTTS Model Usage](#example-of-custom-model-zip-upload)
    - [Storyboard of the movie](#storyboard)
    - [Help command output](#help-command-output)
  - [Run Remotely](#run-remotely)
  - [Docker](#docker)
    - [Steps to Run](#docker)
- [Tools](#tools)
  - [Preload models for offline installs](#preload-models)
  - [Translate ebooks out of e2v](#translate-ebooks)
  - [Check an audiobook for hallucinations](#check-audiobook-hallucinations)
  - [Turn a chapter of the storyboard into a video](#chapter2video)
  
- [Cloned Voices](#cloned-voices)
- [Fine Tuned TTS models](#fine-tuned-tts-models) 
  - [Collection of Fine-Tuned TTS Models](#fine-tuned-tts-collection)
  - [Train TTS Model](#fine-tune-your-own-tts-model)
- [Supported eBook Formats](#supported-ebook-formats)
- [Output Formats](#output-and-process-formats)
- [Revert to older Version](#reverting-to-older-versions)
- [Common Issues](#common-issues)
- [Contributing](#contributing)
- [Special Thanks](#special-thanks)
- [Table of Contents](#table-of-contents)


<a id="features"></a>
## Funkciók
- 🔧 **Támogatott szövegfelolvasó motorok**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Több fájlformátum átalakítása**: , , , , , , , , , , , , , , , , , , , , , , `.epub` `.mobi` `.azw3` `.fb2` `.lrf` `.rb` `.snb` `.tcr` `.pdf` `.txt` `.rtf` `.doc` `.docx` `.html` `.odt` `.azw` `.tiff` `.tif` `.png` `.jpg` `.jpeg` `.bmp` `.zip`
- 💻 **Szövegmező** rövid szöveg közvetlen hanggá alakításához
- 🔍 **OCR-beolvasás** képként megjelenő szöveges oldalakat tartalmazó fájlokhoz
- 🔊 **Kiváló minőségű szövegfelolvasás**, a közel valós időtől a szinte valós hangig
- 🗣️ **Opcionális hangklónozás** a saját hangfájlod használatával
- 🌐 **1696 nyelvet támogat** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Erőforrás-barát** — fut **2 GB RAM / 1 GB VRAM (minimum)** mellett
- 🎵 **Hangoskönyv kimeneti formátumok**: mono or stereo , , , , , , , , , `aac` `flac` `mp3` `m4b` `m4a` `mp4` `mov` `ogg` `wav` `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct and lock before the movie ([see below](#storyboard))
- 🎬 **Movie of the ebook** (`mp4`), made with the audiobook: the pictures of the shots in slow motion, or set in motion by a video model with the lips on the voice (GPU), the voices, the chapters and the subtitles ([see below](#storyboard))
- 🧠 **SML címkék támogatása** — szünetek, megállások, hangváltás és egyebek finom vezérlése () [see below](#sml-tags-available)
- 🧩 **Opcionális egyéni modell** a saját betanított modelled használatával (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Finomhangolt előbeállított modellek**, amelyeket az E2V csapata tanított be <br/>
     (Lépj kapcsolatba velünk, ha további finomhangolt modellekre van szükséged, vagy ha meg szeretnéd osztani a sajátjaidat a hivatalos előbeállítások listáján) <i> </i>


<a id="hardware-requirements"></a>
##  Hardverkövetelmények
- 2 GB RAM min., 8 GB ajánlott.
- 1 GB VRAM min., 4 GB ajánlott.
- Engedélyezett virtualizáció, ha Windowson fut (csak Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- Cuda, ROCm, JETSON
- MPS (Apple Silicon CPU)

*<i> A modern TTS-motorok nagyon lassúak CPU-n, ezért használj alacsonyabb minőségű TTS-t, mint a YourTTS, Tacotron2 stb.</i>

<a id="supported-languages"></a>
## Támogatott nyelvek
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Támogatott e-könyv formátumok
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Legjobb eredmények**: `.epub` vagy `.mobi` az automatikus fejezetfelismeréshez

<a id="output-and-process-formats"></a>
## Kimeneti és feldolgozási formátumok
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- A feldolgozási formátum a lib/conf.py fájlban módosítható

## Elérhető SML címkék
- `[break]` — csend (véletlenszerű tartomány **0.3–0.6 sec.**)
- `[pause]` — csend (véletlenszerű tartomány **1.0–1.6 sec.**)
- `[pause:N]` — fix szünet (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — switch voice from default or selected voice from GUI/CLI. `[voice:none]...[/voice]` — the built-in voice of the model, if any
- `[prompt]...[/prompt]` — the text is not read, it is the prompt of a picture of the movie, and of its motion. `[prompt:N]...[/prompt]` — the same, on screen for **N sec.**
- `[emotion:sadness]...[/emotion]` – Csak a Zonos2 és a Zonos3 esetében: egy szövegrész érzelmi töltete (öröm, szomorúság, undor, félelem, meglepetés, harag, egyéb, semleges; a Zonos3 esetében nyugalom, zavarodottság is) vagy egy keverék, például `[emotion:sadness=0.7,neutral=0.3]`; a többi motor figyelmen kívül hagyja ezt

**Nézd meg másik repónkat, amely az SML automatikus hozzáadásának szentelt az e-könyvedhez -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Mielőtt telepítési vagy hibajegyet nyitnál, gondosan keress rá a nyitott és lezárt jegyek fülön<br>
hogy biztos legyél benne, hogy a problémád még nem létezik.**

>[!NOTE]
**Az EPUB formátum nem rendelkezik semmilyen szabványos struktúrával arra nézve, hogy mi a fejezet, bekezdés, előszó stb.<br>
Ezért először manuálisan el kell távolítanod minden olyan szöveget, amelyet nem szeretnél hanggá alakítani.**


<a id="instructions"></a>
### Útmutató
1. **A tároló klónozása**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Telepítsd / Futtasd az ebook2videobookot**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Megjegyzés MacOS-felhasználóknak: a hiányzó programok telepítéséhez a homebrew települ.</i>
     
   - **Mac indító**  
     Kattints duplán a `Mac Ebook2Videobook Launcher.command` fájlra


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     vagy
     Kattintson duplán az `ebook2videobook.cmd` fájlra

     <i>Megjegyzés Windows-felhasználóknak: a scoop telepítésre kerül a hiányzó programok rendszergazdai jogosultságok nélküli telepítéséhez.</i>
   
1. **Nyisd meg a webalkalmazást**: Kattints a terminálban megadott URL-re a webalkalmazás eléréséhez és az e-könyvek átalakításához. `http://localhost:7860/`
2. **Nyilvános linkhez**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (minden operációs rendszer, csak egyszer telepítve és a python_env mappájában található Pythonnal)

> [!IMPORTANT]
**Ha a szkriptet leállítják és újra futtatják, frissítened kell a Gradio GUI felületedet<br>
hogy a weboldal újra tudjon csatlakozni az új kapcsolati sockethez.**

<a id="pip-install"></a>
### Telepítés pip / pipx segítségével
Az ebook2videobook telepítésének és indításának másik módja az adattár klónozása nélkül: a pip telepíti a `ebook2videobook` parancsot<br>
(minden operációs rendszer, bármilyen Python 3.8 vagy újabb verzió). A klónozott adattár a fenti indítási szkriptekkel továbbra is ugyanúgy működik.

1. **Install the command** from this repo (not on PyPI yet)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   vagy UV-vel
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   vagy maggal
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Telepítse/futtassa az ebook2videobook eszközt** az indítóparancsfájlokkal megegyező beállításokkal:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Ha a parancs nem található (a pip parancsfájlok mappája nincs a PATH változóban): `python -m ebook2videobook`

- Az első indításkor az ebook2videobook alkalmazást a rendszer a(z) `~/ebook2videobook` mappába másolja (Windows rendszeren a(z) `%USERPROFILE%\ebook2videobook` mappába), és ott telepíti<br>
  az indítási parancsfájljával, pontosan úgy, ahogy a(z) `./ebook2videobook.command` vagy a(z) `ebook2videobook.cmd` tenné.
- Másik mappa használatához állítsa be a(z) `E2V_HOME` értéket az első indítás előtt, és hagyja beállítva a következő indításokhoz<br>
  (azaz `export E2V_HOME=/data/ebook2videobook` Linuxon/MacOS-on, `setx E2V_HOME D:\ebook2videobook`, majd egy új terminál Windowson).<br>
  Legyen rövid az elérési útja: legfeljebb 98 karakter Linux/MacOS rendszeren, 179 karakter Windows rendszeren, lásd: [Common Issues](#common-issues).
- Ez egy szokásos ebook2videobook mappa: a(z) `./ebook2videobook.command` (`./e2v.sh`) és a(z) `ebook2videobook.cmd` (`e2v.cmd`) is működik benne.
- Ha ebben a mappában már van egy klónozott vagy letöltött ebook2videobook, akkor az változatlanul elindul, és a pip soha nem módosítja.
- A(z) `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` és `--output_dir`<br> számára megadott relatív elérési utak
  abból a mappából kerülnek beolvasásra, ahová a parancsot beírja.
- Nem kell kikapcsolnia a venv-et vagy a conda env-et: az ebook2videobook mindig a saját `python_env`-jában fut.
- **Docker**: `ebook2videobook --script_mode build_docker` (opcionálisan `--docker_mode compose` vagy `--docker_mode podman`)<br>
  létrehozza a lemezképet ebből a mappából. Futtassa az `docker run` / `docker compose` parancsokat, amelyeket szintén ebből a mappából ír ki:<br>
  a `./ebooks`, `./audiobooks`... csatolásaik és a compose-fájlok ehhez viszonyítva értendők. A kép ugyanazokat az opciókat veszi fel,<br>
  a konténeren belüli útvonalakkal (`/app/...`), lásd: [Docker](#docker).
- **Frissítés**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` vagy `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  A következő indításkor frissülnek az alkalmazásfájlok, és megmaradnak a következők: `python_env`, modellek, hangok, hangoskönyvek és minden, amit a mappához adott.
- **Eltávolítás**: A(z) `pip uninstall`, `pipx uninstall` vagy `uv tool uninstall` önmagában csak a parancsot távolítja el:<br>
  a mappa és a benne lévő gigabájtnyi modell megmarad. Először távolítsa el az ebook2videobook programot magával a paranccsal:
  1. Helyezze át a hangoskönyveket a mappa `audiobooks` almappájából: a mappa teljes tartalma törlődik.
  2. `ebook2videobook --uninstall`<br>
     Elindítja a mappa eltávolítóját, amely kéri a megerősítést, majd eltávolítja a parancsikonokat és az általa telepített programokat<br>
     (a(z) `.installed` alatt felsorolva) és a mappa tartalmát, majd törli a mappát.
  3. Futtassa azt a parancsot, amelyet utoljára ír ki, hogy eltávolítsa magát a(z) `ebook2videobook` programot. Ez attól függ, hogyan telepítette:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` vagy `pip uninstall ebook2videobook`.
  4. Ha Docker-képeket hozott létre: `docker rmi ebook2videobook:<tag>` és `docker volume rm e2v_venvs`<br>
     (Podman használatával: `podman rmi localhost/ebook2videobook:<tag>` és `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Alapvető használat
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx telepítése** (minden operációs rendszer)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Az e-könyv fájlod elérési útja
  - **[--voice]**: A hangklónozó fájl elérési útja (opcionális)
  - **[--language]**: Nyelvkód ISO-639-3 formátumban (pl.: ita olaszhoz, eng angolhoz, deu némethez...).<br>
    Az alapértelmezett nyelv az eng, és a --language opcionális a ./lib/lang.py fájlban beállított alapértelmezett nyelvhez.<br>
    A kétbetűs ISO-639-1 kódok is támogatottak.


<a id="example-of-custom-model-zip-upload"></a>
###  Példa egyéni modell zip-feltöltésére
  (a kötelező modellfájlokat tartalmazó .zip fájlnak kell lennie. Példa XTTSv2-höz: config.json, model.pth, vocab.json és ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Megjegyzés: az egyéni modell ref.wav fájlja mindig az átalakításhoz kiválasztott hang</i>
     
- **<custom_model_path>**: A `model_name.zip` fájl elérési útja,
      amelynek (a TTS-motortól függően) tartalmaznia kell az összes kötelező fájlt<br>
      (lásd ./lib/models.py).

<a id="storyboard"></a>
### Storyboard of the movie
From an ebook to a movie: an LLM reads the whole ebook and writes
   1. **its dialogue**: who says each line, and which words exactly. The lines are where the ebook has quotation marks or dashes, in any language and also when it is translated; the reader of [E2A-SML](https://github.com/DrewThomasson/E2A-SML) finds who says them.
      All the rest is narration (off voice).
      The LLM does not read every language as well: you are told when it finds nobody for a third of the lines or more. It cannot tell when a name is wrong, look at some of them.
   2. **its characters**, one sheet each: names, role, gender, age, appearance, personality, voice, and which one tells the story, if any.
      It starts from the ones who speak. Who never speaks is there when the book often names him or her or shows him or her more than once. The names of the others are told when the list is made: a picture can still show them, without a sheet nor a portrait.
      The age is the one the book tells, else the most likely one from what it says: a boy at school, the mother of grown-up daughters. The voice and the portrait are chosen with it: correct it on the sheet when it is wrong.
   3. **its outline**: the scenes, each one with what happens in it, its place and what it looks like, the time, the mood, who is there and how it is played:
      where each one is, what they do. A long conversation in one place is cut into scenes of about 4 minutes, the movie goes from one to the next without a break.
      Say how many minutes the movie lasts: what the story needs least is left out, other scenes are shortened, as a producer does with a novel.
      What stays is in the words of the ebook, nothing is rewritten. By default the whole ebook stays.
   4. **its script**: the shots of each scene that stays: who is seen, the framing and what we see while the words are heard. A shot lasts about 6 seconds, up to 10 unless one sentence is longer.
      The text is cut where a voice, a sentence or a paragraph ends, never by the LLM. Who speaks comes from the dialogue: each shot has one speaker at most, and its own audio.

**The type of the ebook** says how it is read: the list beside **Storyboard**, or `--ebook_type`. A manual has no characters, a novel has no steps to follow.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the chapters page has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

An essay and a technical ebook have no speeches, also when they quote somebody. You can still add a character with ✚. Their pictures show nothing to read: an image model writes no right word, number or formula.
The type is for the whole ebook, not for a chapter: its characters and its places are the same everywhere. The list keeps your choice for the next ebook. With another type the ebook is read again, only what is locked stays; in an essay or a technical ebook the characters of before are left out of the movie, they come back with a type that has some.
A project made before there were types is a novel, it is not read again.

Then, without the LLM, each character who speaks gets **a voice** of `voices/` of its age and gender, for its own words only: `said Alice` stays with the off voice, which has the voice of the audiobook.
The character telling the story and the off voice are the same person: it gets one of its age and gender when you gave none.
All TTS engines work, the ones that clone a voice give the best result.

Then an image model draws **its pictures**, on this machine: one of each character and place, and from them one of each shot, so a face, clothes and a room stay the same from one shot to the next, seen from as near as the framing says.
The LLM writes in English what the image model reads.

At last **the movie** is made with the audiobook, `<audiobook name>.movie.mp4` beside it: the picture of each shot while its words are read, with a slow zoom or pan, the audio, the chapters and the subtitles, which are also in `<audiobook name>.movie.vtt`.
It needs no GPU.

With a GPU of 12 GB or more, a video model can **set the shots in motion**, each one from its picture: the character seen speaking says its words, its lips on its voice, still while the narrator goes on (`said Alice`), and the other shots move as the LLM wrote it: a gesture, leaves, light.

How to use it:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters and the scenes: this takes a while.
     Then the chapters are shown, the script, the voices, the pictures and the sounds, before any speech. Only the chapters you kept are read. Correct what you want, 🡆 goes on, 🡄 goes back.
     What you corrected is **locked** (🔒), the box is ticked by itself: reading the ebook again (⇄) keeps it and replaces only the rest. Untick it to let ⇄ replace it too.
     The **chapters** page shows one chapter at a time, picked in its list, or the whole movie: the characters who are there, its scenes and their places. 🡆 goes on with all the chapters.
     While **Storyboard** is ticked, the list of the output formats only has the ones that carry video: `mp4`, `mov` and `webm`.
     The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the pictures and their **style**, the size of the movie, its motion and its sound.
     The style is cinematic, 3D animation, cartoon, any other one of the list, or your own words in English. Automatic: the LLM picks the one that suits the book.
     On the chapters page, each chapter has its own style, motion and sound, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as the page of the sounds says for the whole movie. Pick or type them.
     The LLM, the image model and the size are the same for all of them: the LLM reads the whole ebook, a character is drawn by one model, and a movie has one size.
     A character or a place has one picture for each style it is seen in, with the same look and the same words. Your own pictures stay as they are in every style.
     A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ adds a character and 🗑 deletes one. Another reading can find it again: untick **In the movie** instead to leave it out for good.
     There is no box to lock a character: it is the same one for the whole ebook. ⇄ keeps the ones you corrected, and 🡆 locks them all (🔒): from then on, another reading or other chapters only add new ones.
     You can still correct them. To have one read again, 🗑 then ⇄.
     Drop **your picture of a character** on its sheet, and it has this look in the whole movie: see **Your pictures** below.
     Type the **length of the movie**, the whole of it, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene, and tick what is read of one that is shortened. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes.
     The length is an estimate, 13 letters a second and a second of silence between two shots: a slow voice makes a longer movie.
     Whole sentences go, never a part of one, and nothing is written in their place: read what is left of a scene that matters, a small LLM can leave out what a later sentence speaks of.
     What is left out is neither read, drawn nor in the audiobook, but it stays in the project file: put it back whenever you want, 🡆 then makes only what is missing.
     💬 opens the **dialogue**, to check who says each line: pick a chapter, then a line, and the text beside it shows where it is said. Choose who says it, or type a new name, which adds this character; tick the box under it to give the new name to all the lines of the old one.
     **Narrator** takes the line out of the dialogue. The list of the speakers shows only the lines of one of them.
     A line corrected here, or on the script page, is corrected in both. 🡄 goes back to the chapters.
     On the **script** page the sheet of a scene is on top, and below it its script, shot by shot: click a shot to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **How it is played** is what you ask of the actors: write it your way, then the ⇄ of the scene makes its shots again from it.
     📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     The **place** of a scene is where it happens, like the set of a movie. All the scenes with the same place share its look and its picture: a correction, or your own picture of it, changes them all.
     Pick another place, or type a new one, to move only this scene.
     A text of the ebook can be a **prompt** instead of a speech: pick 🎬 **Prompt** as the voice of its shot. Its text is then what the picture shows, and how it moves, for the seconds you choose, and nobody reads it.
     In the ebook itself, or in its chapters in the interface, `[prompt]...[/prompt]` around a text does the same, also around one you add: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     The LLM only translates it into English.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** on the voices page leaves it out of the whole movie: only the characters are heard.
     The audiobook has the same silences, the subtitles have nothing there.
     On the voices page you hear a sample of each voice, ⇄ picks another one, and the list also has the voices you uploaded on the main page.
     The pictures have two pages. **Looks**: the characters and the places in the style of the movie, once more for each other style a chapter has. **Pictures**: the shots, scene by scene; only the first scene is drawn when it opens, as a sample.
     Correct the English text or the light, ⇄ beside the text draws this one again, ⇄ under the list what is missing in the scene, or all of it another way.
     Drop a picture of your own on the one shown to replace it. 🡆 draws all the missing ones, then makes the audiobook and its movie.
     The lists of **Storyboard** pick the image model, or no pictures at all, and the size of the movie, or no movie.
     It is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Everything is as it was for the whole chapter: its voices, the settings of the TTS engine when it was converted, whatever the main page has now, and its style.
     The picture is not drawn again.
     The next list, once there is a movie, is its **motion**: slow zoom, who speaks, or every shot. The page of the pictures then has the motion of each shot: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Once the movie is made, ✎ has both for the shot of the sentence: ✔ keeps them, ⇄ makes this shot again.
     ✔ without a change is another take.
     The list beside it is its **sound**: voices only, music, ambience, or both. The page after the pictures then has, scene by scene, the text of each one and a player: untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     The style of the music and the volumes on top are for the whole movie, the ones beside the list only for the chapter of this scene, as on the chapters page.
     ⇄ under the list makes what is missing in all the scenes, to hear them before 🡆 does.
   - **Headless mode**: the same sheets are in a project file, `<ebook name>.story.json`
     With `--story`, `--output_format` is `mp4` (default), `mov` or `webm`.
     1. Write who says each line and stop there:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        In `"dialogue"`, correct the `"speaker"` of a line: a character, a new name, `"?"` for somebody without a name, or empty for the narrator. Add `"locked": true` to keep it when the ebook is read again.
        Leave its `"chapter"` and its `"spans"`, which say where it is in the text. Once there are scenes, a speaker corrected in a shot changes its line too, and the other way round.
        Then write the characters:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Edit the file: `"locked": true` keeps a character as it is, `"keep": false` leaves it out, `"narrator": true` is the one telling the story (none: an off voice).
        Only `"name"` is required, so you can also write the file yourself before the first run.
     3. Write the scenes and what the movie has of them, and stop there. `--movie_length` is how many minutes it lasts, about, `0` or nothing the whole ebook:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Each scene has its `"outline"`: `keep`, `shorten` or `leave_out`, and its `"weight"`, what the story loses without it: `main`, `useful` or `extra`.
        Another length makes the outline again, the same one leaves it as you corrected it.
        `"outline_locked": true` keeps your choice whatever the length is. In a scene to shorten, `"keep": false` leaves a shot out. Without any, the LLM picks them.
        `"movie_length"` in the file is the same as the option.
     4. Write the shots and stop there. A text already read is not read again. The script is also written to read it, beside the project file: `<ebook name>.fountain`.
        A correction goes in the project file, not there:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Edit the scenes: `"locked": true` keeps one as it is. The text of a shot is in its `"sentences"`, one per line: move a line to the shot before or after to change where it starts, copy a shot and share out its lines to cut it in two.
        `"kind"` is `narration`, `speech`, `thought` or `prompt`, `"speaker"` a character or `"?"` for somebody else, `"spoken"` only the words this character says, without the `said Alice` of the narrator (empty: all the text).
        Nobody reads a `prompt`, its text is what the picture shows, for its `"seconds"` (1 to 60, without them 4 to 8 from the length of its text).
     6. Pick the voices and stop there:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Edit the `"voices"`: `"file"` is a voice of `voices/` (`eng/child/female/DaisyStudious.wav`), an audio file beside the project file or the path of any other one, cleaned like the one of `--voice`.
        Empty: read by the off voice, the entry with the name `""`. `"locked": true` keeps it when the age or the gender of the character changes.
        `"narrate_speeches": false` leaves out what the off voice says inside a speech (`said Alice`): only the words of the characters are heard there.
        `"narrate": false` leaves out all the narration.
     8. Draw the characters and the places (`--story_step looks`), then the shots (`--story_step images`). `--image_style` picks the style:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` gives something else to some chapters: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        The numbers are the `"chapter"` of the scenes, the values the ones of `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` and `--ambience_volume`.
        What is not there is as the movie.
        A character or a place has its picture in these styles in its `"styled"`.
     9. The pictures are beside the project file, in `<ebook name>.story_pictures/`. Each character, place and shot has its `"picture"`:
        `"text"` is what the image model reads of it (the style, the looks, the place and the `"light"` of the scene are added to a shot), `"seed"` another number for another picture, `"file"` can be a picture of your own, `"locked": true` keeps the one it has.
        Only what a correction changes is drawn again: a new look of Alice, and the shots where she is seen.
        To give your picture of a character or of a place before that, a path is enough: `"picture": "alice.jpg"`, beside the project file.
     10. Run it again without `--story_step` for the audiobook and its movie, or for all the steps at once. `--movie_size` is `480p`, `720p`, `1080p` or `none` for the audiobook alone, `--image_model none` leaves the pictures out, and so the movie:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` sets in motion the shots where a character is seen speaking, `all` the other ones too. Each shot has its `"motion"`:
         `"mode"` is `auto`, `speaks`, `moves` or `still`, `"text"` what moves, in English (empty: the LLM writes it), `"seed"` another number for another take.
         Give it to `--story_step images` too, to read and correct these texts before the movie. Only what changed is made again:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` puts music under the voices, `ambience` the sounds of the place, `all` both. Give it to `--story_step sounds` to write and make them, then stop there.
         Each scene has its `"music"` and its `"ambience"`: `"text"` is what the sound model reads, in English, `"seed"` another number for another one, `"file"` can be a file of your own, `"on": false`, or just `"music": false`, leaves it out.
         `"music_style"`, `"music_volume"` and `"ambience_volume"` (percent) are for the whole movie, as `--music_style`, `--music_volume` and `--ambience_volume`, `"chapter_options"` gives other ones to a chapter: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ on the chapters page), or a zip of it with its pictures and sounds (↧ on their pages).
   - **LLM**: downloaded on first use (2.7 GB for the smallest one) and run by llama.cpp on your GPU, or slowly on the CPU. `--llm_model` picks another one, also any `.gguf` file.
     On a Mac with an Intel CPU llama.cpp has no package: it is compiled the first time, 5 to 30 minutes, with the `cmake` that e2v installs and the compiler of macOS (`xcode-select --install`).
     An LLM is slow on these machines, with 8 GB of RAM above all: another computer can be its server, see below.
   - **Your pictures** of characters and places, JPEG, PNG or WebP: the LLM looks at each one and writes what it sees, and these words, not the ones of the sheet, are in the prompt of every shot with this character or this place.
     You can correct them on the page of the looks. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` takes the face and the hair of your picture of a character, and has only the words for the clothes and the places.
     One face looking at the camera, not too far, works best. To see, the LLM needs one more file, downloaded the first time (0.7 GB for the smallest one). A `.gguf` file of yours needs its `mmproj` file beside it, your own server a model that reads pictures: without, the words of the sheet are used and you are told.
   - **Your own LLM server** (Ollama, LM Studio, vLLM, a cloud API...): `--llm_url`, for the web interface too. The text of the ebook, and your pictures of characters and places, are sent to that server.
     Its first model is used, `--llm_model` picks another one. An API key goes in the environment only, never on the command line nor in the interface: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Image model**: `--image_model`, downloaded on first use. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) for a GPU of 12 GB or more keeps the faces, the clothes and the places.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5.5 GB) for a smaller GPU or a CPU is plainer.
     It keeps the face and the hair of each character, from the portrait it drew or from your picture, with [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2.6 GB more): draw a portrait again until you like it, all the shots follow it.
     The clothes and the places only follow the written looks, and so do two people seen from far, and three or more in a shot: their faces would be mixed up.
     A laugh or a cry is softer with a kept face. On a 4-core CPU a picture takes about 30 seconds with it and 1.5 to 4 minutes with `flux2-klein`: use a GPU for a whole novel.
   - **Movie**: `--movie_size`, 720p by default. On a 4-core CPU it is made about 6 times faster than it lasts, `1080p` half as fast. An hour is about 0.5 GB, and as much in the folder of the conversion, to correct a sentence without making it all again.
     A plain border left around a painting is cut off. The pictures are about 1024 pixels wide: `1080p` is a smoother movie, not a sharper one. Shots of a scene shorter than 2 seconds share a picture.
   - **Motion**: `--movie_motion`, none by default. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB to download) for the characters who speak, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) for the other shots, on a GPU of 12 GB or more, and 32 GB of RAM: they read the voices and the texts with a model of 18 GB, which goes to the disk when the memory is short.
     On a CPU it works but takes about an hour per second of movie.
     Their clips are 864x480, made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     A speech lasts at least 4.7 seconds for the model, even a single word. A shot that cannot be made keeps its slow zoom, the movie never stops for it.
     It speaks best with one person in the picture: with two, the other one may move its lips too, choose `still` or `moves` for this shot.
   - **Sound**: `--movie_sound`, none by default. The music comes from the model of the interludes (`--interlude_model`), from the mood of the scene: the scenes of a chapter with the same mood share one.
     The ambience comes from [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4.5 GB to download), from its place and its time. Both go down before somebody speaks and come back after, and leave the place to an interlude.
     In a long scene the music rests now and then. On a 4-core CPU count about 2 minutes for each of them, the same one is made once.
     Only the movie has them, the audiobook stays as it is. They are in `<ebook name>.story_sounds/`. A sound that cannot be made is left out, the movie never stops for it.

### Részletes útmutató az összes használható paraméter listájával
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx telepítése** (minden operációs rendszer)
     ```bash
     ebook2videobook --help
     ```
   - **Vagy minden operációs rendszeren**
    ```python
     app.py --help
    ```

<a id="help-command-output"></a>
```bash
usage: app.py [-h] [--session SESSION] [--share] [--headless] [--ebook EBOOK] [--ebooks_dir EBOOKS_DIR]
              [--language LANGUAGE] [--voice VOICE] [--voice_map VOICE_MAP] [--device {CPU,CUDA,MPS,ROCM,XPU,JETSON}]
              [--tts_engine {XTTS,BARK,VITS,FAIRSEQ,TACOTRON,YOURTTS,xtts,bark,vits,fairseq,tacotron,yourtts}]
              [--custom_model CUSTOM_MODEL] [--fine_tuned FINE_TUNED] [--output_format OUTPUT_FORMAT]
              [--output_channel OUTPUT_CHANNEL] [--temperature TEMPERATURE] [--length_penalty LENGTH_PENALTY]
              [--num_beams NUM_BEAMS] [--repetition_penalty REPETITION_PENALTY] [--top_k TOP_K] [--top_p TOP_P]
              [--speed SPEED] [--enable_text_splitting] [--text_temp TEXT_TEMP] [--waveform_temp WAVEFORM_TEMP]
              [--output_dir OUTPUT_DIR] [--story [FILE]] [--story_step {dialogue,characters,outline,scenes,voices,looks,images,sounds}]
              [--ebook_type {auto,novel,children,narrative,essay,technical,poetry}]
              [--llm_model LLM_MODEL] [--llm_url LLM_URL] [--image_model {auto,flux2-klein,dreamshaper-lcm,none}]
              [--image_style STYLE] [--movie_size {480p,720p,1080p,none}]
              [--movie_motion {none,speech,all}] [--movie_sound {none,music,ambience,all}]
              [--music_style STYLE] [--music_volume 0-200] [--ambience_volume 0-200]
              [--movie_length MINUTES] [--version]

Convert eBooks to Audiobooks using a Text-to-Speech model. You can either launch the Gradio interface or run the script in headless mode for direct conversion.

options:
  -h, --help            show this help message and exit
  --session SESSION     Session to resume the conversion in case of interruption, crash,
                            or reuse of custom models and custom cloning voices.

**** The following option is for gradio/gui mode only:
  --share               (Optional) Enable a public shareable Gradio link.

**** The following options are for --headless mode only:
  --headless            Run the script in headless mode
  --ebook EBOOK         Path to the ebook file for conversion. Cannot be used when --ebooks_dir is present.
  --ebooks_dir EBOOKS_DIR
                        Relative or absolute path of the directory containing the files to convert.
                            Cannot be used when --ebook is present.
  --text TEXT           Raw text for conversion. Cannot be used when --ebook or --ebooks_dir is present.
  --language LANGUAGE   Language of the e-book. Default language is set
                            in ./lib/lang.py sed as default if not present. All compatible language codes are in ./lib/lang.py

optional parameters:
  --translate ISO3      (Optional) Translate ebook to a target language (ISO 639-3 code, e.g. eng, fra, deu) before TTS synthesis.
                            Uses argostranslate. The target language becomes the effective TTS language for the run.
                            A copy of the source ebook is made with the _<iso3> suffix so translated and non-translated
                            outputs stay isolated (independent process folder, audio chunks, and final file).
  --voice VOICE         (Optional) Path to the voice cloning file for TTS engine.
                            Uses the default voice if not present.
  --voice_map VOICE_MAP
                        (Optional, --ebooks_dir only) Path to a JSON file mapping ebook path -> voice path.
                            Each entry overrides --voice for that specific ebook. Missing/null entries fall back to --voice.
                            Keys may be absolute paths or basenames. Example:
                            {"book1.epub": "/voices/eng/adult/female/alice.wav", "/abs/path/book2.epub": null}
  --device {CPU,CUDA,MPS,ROCM,XPU,JETSON}
                        (Optional) Processor unit type for the conversion.
                            Default is set in ./lib/conf.py if not present. Fall back to CPU if CUDA or MPS is not available.
  --tts_engine {XTTS,BARK,VITS,FAIRSEQ,TACOTRON,YOURTTS,xtts,bark,vits,fairseq,tacotron,yourtts}
                        (Optional) Preferred TTS engine (available are: ['XTTS', 'BARK', 'VITS', 'FAIRSEQ', 'TACOTRON', 'YOURTTS', 'xtts', 'bark', 'vits', 'fairseq', 'tacotron', 'yourtts'].
                            Default depends on the selected language. The tts engine should be compatible with the chosen language
  --custom_model CUSTOM_MODEL
                        (Optional) Path to the custom model zip file cntaining mandatory model files.
                            Please refer to ./lib/models.py
  --fine_tuned FINE_TUNED
                        (Optional) Fine tuned model path. Default is builtin model.
  --output_format OUTPUT_FORMAT
                        (Optional) Output audio format. Default is m4b set in ./lib/conf.py
  --output_channel OUTPUT_CHANNEL
                        (Optional) Output audio channel. Default is mono set in ./lib/conf.py
  --temperature TEMPERATURE
                        (xtts only, optional) Temperature for the model.
                            Default to config.json model. Higher temperatures lead to more creative outputs.
  --length_penalty LENGTH_PENALTY
                        (xtts only, optional) A length penalty applied to the autoregressive decoder.
                            Default to config.json model. Not applied to custom models.
  --num_beams NUM_BEAMS
                        (xtts only, optional) Controls how many alternative sequences the model explores. Must be equal or greater than length penalty.
                            Default to config.json model.
  --repetition_penalty REPETITION_PENALTY
                        (xtts only, optional) A penalty that prevents the autoregressive decoder from repeating itself.
                            Default to config.json model.
  --top_k TOP_K         (xtts only, optional) Top-k sampling.
                            Lower values mean more likely outputs and increased audio generation speed.
                            Default to config.json model.
  --top_p TOP_P         (xtts only, optional) Top-p sampling.
                            Lower values mean more likely outputs and increased audio generation speed. Default to config.json model.
  --speed SPEED         (xtts only, optional) Speed factor for the speech generation.
                            Default to config.json model.
  --enable_text_splitting
                        (xtts only, optional) Enable TTS text splitting. This option is known to not be very efficient.
                            Default to config.json model.
  --text_temp TEXT_TEMP
                        (bark only, optional) Text Temperature for the model.
                            Default to config.json model.
  --waveform_temp WAVEFORM_TEMP
                        (bark only, optional) Waveform Temperature for the model.
                            Default to config.json model.
  --output_dir OUTPUT_DIR
                        (Optional) Path to the output directory. Default is set in ./lib/conf.py
  --abs_url ABS_URL     Audiobookshelf server URL (e.g. http://localhost:13378).
  --abs_api_token ABS_API_TOKEN
                        Audiobookshelf API token.
  --abs_library ABS_LIBRARY
                        Audiobookshelf library ID.
  --enable_interlude    Add music before the first chapter, between chapters, and at the end of the audiobook. Settings are in ./lib/conf_interlude.py
  --interlude_model {audiocraft,magenta}
                        (with --enable_interlude, optional) Music model of the interludes: audiocraft (MusicGen) or magenta (Magenta RealTime 3).
                            Default is audiocraft, the only one used on CPU. When magenta cannot run on this machine, a warning says why and audiocraft takes over.
  --story [FILE]        Read the ebook with an LLM and write who says each line, its characters, its scenes and their shots in the project file of the movie, a json to edit by hand. Then pick a voice for each character, draw a picture of each character, place and shot beside that file, and make the movie with the audiobook.
                        FILE is that file, or an existing folder (required with --ebooks_dir) for one <ebook name>.story.json per ebook.
                        Alone: <ebook name>.story.json in the output directory. When the file exists, the characters and scenes with "locked": true
                        are never changed, and a text already read is not read again.
                        With it --output_format is one that carries video: mp4, mov, webm. Default is then mp4.
  --story_step {dialogue,characters,outline,scenes,voices,looks,images,sounds}
                        (with --story, optional) Stop after this step, before any speech, to edit the project file.
                        Then run the same command without this option.
  --ebook_type {auto,novel,children,narrative,essay,technical,poetry}
                        (with --story, optional) Type of the ebook, how the LLM reads it: novel, children, narrative, poetry with who speaks and its characters,
                        essay, technical for what they explain, the narrator reads all of them. Default is auto: told by the LLM the first time.
  --llm_model LLM_MODEL
                        (with --story, optional) LLM reading the ebook: auto, qwen3.5-4b, qwen3.5-9b, gemma-4-26b, qwen3.8-27b, qwen4-35b,
                        or the path of a .gguf file. Default is auto, the best one for the free memory. With --llm_url: a model name of that server,
                        its first one by default (GUI mode too).
  --llm_url LLM_URL     Use this OpenAI compatible server (Ollama, LM Studio, vLLM, a cloud API...) instead of the LLM of e2v, GUI mode too.
                        Its url up to /v1, e.g. http://localhost:11434/v1. The text of the ebook is sent to it. Same as E2V_LLM_URL in the
                        environment, its API key only there: E2V_LLM_API_KEY.
  --image_model {auto,flux2-klein,dreamshaper-lcm,none}
                        (with --story, optional) Model drawing the pictures. Default is auto: flux2-klein on a GPU of 12 GB or more,
                        else the lighter one. none: no pictures, only the storyboard and the audiobook.
  --image_style STYLE   (with --story, optional) Style of the pictures: cinematic, noir, storybook, watercolor, oil, engraving, comic, manga, cartoon, 3d, fantasy, scifi, documentary, technical,
                        or your own words in English. By default (auto) the LLM picks the one that suits the book. "chapter_options" in the project file: the one of a chapter.
  --movie_size {480p,720p,1080p,none}
                        (with --story, optional) Size of the movie made with the audiobook, beside it: the pictures of the shots,
                        the audio, the chapters and the subtitles (default: 720p). none: only the audiobook.
  --movie_motion {none,speech,all}
                        (with --story, optional) Shots a video model sets in motion, on a GPU of 12 GB or more: speech, the characters
                        seen speaking, their lips on their voice (24 GB to download), or all, the other shots too (25 GB more).
                        Default is none: a slow zoom or pan on each picture. "motion" in the project file: how one shot moves.
  --movie_sound {none,music,ambience,all}
                        (with --story, optional) What is heard under the voices of the movie: music, made from the mood of each scene by the model of --interlude_model,
                        ambience, the sounds of its place (4.5 GB to download), or all. Both are lower while somebody speaks, the audiobook has none of them.
                        Default is none. "music" and "ambience" of a scene in the project file: their text, a file of your own, or false for none.
  --music_style STYLE   (with --movie_sound, optional) Style of all the music: fantasy, science_fiction, cyberpunk_and_dystopian, horror, gothic, thriller, mystery_and_detective, crime_and_noir, romance, historical_fiction, war, western, adventure, mythology_and_fairy_tales, childrens, young_adult, literary_fiction, comedy_and_humor, drama, biography_and_memoir, history, religion_and_spirituality, philosophy, science_and_nature, self_help_and_business, poetry,
                        or your own instruments in English. By default the LLM picks the one that suits the book. "chapter_options" in the project file: the one of a chapter, also for both volumes.
  --music_volume 0-200  (with --movie_sound, optional) Volume of the music in percent, 100 by default, 0: none.
  --ambience_volume 0-200
                        (with --movie_sound, optional) Volume of the ambience in percent, 100 by default, 0: none.
  --movie_length MINUTES
                        (with --story, optional) Length of the movie, about, and of its audiobook: what the story needs least is left out, other scenes are shortened,
                        in the words of the ebook. Default is 0, the whole ebook. "outline" of a scene in the project file: keep, shorten or leave_out, your own choice with "outline_locked": true.
  --version             Show the version of the script and exit

Example usage:
Windows:
    Gradio/GUI:
    ebook2videobook.cmd
    Headless mode:
    ebook2videobook.cmd --headless --ebook '/path/to/file' --language eng
Linux/Mac:
    Gradio/GUI:
    ./ebook2videobook.command
    Headless mode:
    ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng
pip/pipx install (all OS, python 3.8+, no clone needed):
    pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
    (or: uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git, or: pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git)
    Gradio/GUI:
    ebook2videobook
    Headless mode:
    ebook2videobook --headless --ebook '/path/to/file' --language eng
    Docker build image:
    ebook2videobook --script_mode build_docker [--docker_mode compose|podman]
    The first start installs e2v in ~/ebook2videobook, or in the folder set in E2V_HOME,
    where ./ebook2videobook.command (e2v.sh) or ebook2videobook.cmd (e2v.cmd) also work.
    Run the docker commands printed after a build from that folder.
    Uninstall: ebook2videobook --uninstall (it deletes the audiobooks folder too), then the command it prints.

SML tags available:
	[break] — silence (random range **0.3–0.6 sec.**)
	[pause] — silence (random range **1.0–1.6 sec.**)
	[pause:N] — fixed pause (**N sec.**)
	[voice:/path/to/voice/file]...[/voice] — switch voice from default or selected voice from GUI/CLI. [voice:none]...[/voice] — the built-in voice of the model, if any
	[prompt]...[/prompt] — the text is not read, it is the prompt of a picture of the movie. [prompt:N]...[/prompt] — the same, on screen for N sec.
	[emotion:sadness]...[/emotion] — Zonos2 and Zonos3 only: emotion for a passage (happiness, sadness, disgust, fear, surprise, anger, other, neutral; Zonos3 also calm, confused) or a mix like [emotion:sadness=0.7,neutral=0.3]; other engines ignore it

```

MEGJEGYZÉS: gradio/gui módban a folyamatban lévő átalakítás megszakításához egyszerűen kattints az e-könyv feltöltési komponens [X] gombjára.
TIPP: ha kicsit több szünet szükséges, adj hozzá '[pause:3]'-at 3 mp-hez stb.

<a id="docker"></a>
### Docker
1. **A tároló klónozása**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **A konténer felépítése**
```bash
    Windows:
        Docker:
            ebook2videobook.cmd --script_mode build_docker
        Docker Compose:
            ebook2videobook.cmd --script_mode build_docker --docker_mode compose
        Podman Compose:
            ebook2videobook.cmd --script_mode build_docker --docker_mode podman
    Linux/Mac
        Docker:
            ./ebook2videobook.command --script_mode build_docker
        Docker Compose
            ./ebook2videobook.command --script_mode build_docker --docker_mode compose
        Podman Compose:
            ./ebook2videobook.command --script_mode build_docker --docker_mode podman
```
4. **A konténer futtatása:**
```bash
Docker run image:
    Gradio/GUI:
        CPU:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" --rm -it -p 7860:7860 ebook2videobook:cpu
        CUDA:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" --gpus all --rm -it -p 7860:7860 ebook2videobook:cu[118/122/124/126 etc..]
        ROCM:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" --device=/dev/kfd --device=/dev/dri --rm -it -p 7860:7860 ebook2videobook:rocm[6.0/6.1/6.4 etc..]
        XPU:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" --device=/dev/dri --rm -it -p 7860:7860 ebook2videobook:xpu
        JETSON:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" --runtime nvidia --rm -it -p 7860:7860 ebook2videobook:jetson[5/6/7 etc...]
    Headless mode:
        CPU:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --rm -it -p 7860:7860 ebook2videobook:cpu --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
        CUDA:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --gpus all --rm -it -p 7860:7860 ebook2videobook:cu[118/122/124/126 etc..] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
        ROCM:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --device=/dev/kfd --device=/dev/dri --rm -it -p 7860:7860 ebook2videobook:rocm[6.0/6.1/6.4 etc.] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
        XPU:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --device=/dev/dri --rm -it -p 7860:7860 ebook2videobook:xpu --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
        JETSON:
          docker run --security-opt label=disable -v "./ebooks:/app/ebooks" -v "./audiobooks:/app/audiobooks" -v "./models:/app/models" -v "./voices:/app/voices" -v "./tmp:/app/tmp" -v "e2v_venvs:/app/lib/classes/tts_engines/venvs" -v "/my/real/ebooks/folder/absolute/path:/app/another_ebook_folder" --runtime nvidia --rm -it -p 7860:7860 ebook2videobook:jetson[5/6/7 etc.] --headless --ebook "/app/another_ebook_folder/myfile.pdf" [--voice /app/my/voicepath/voice.mp3 etc..]
Docker Compose (i.e. cuda 12.8:
        Run Gradio GUI:
               DEVICE_TAG=cu128 docker compose --profile cuda up --no-log-prefix
        Run Headless mode:
               DEVICE_TAG=cu128 docker compose --profile cuda run --rm ebook2videobook-cuda --headless --ebook "/app/ebooks/myfile.pdf" --voice /app/voices/eng/adult/female/some_voice.wav etc..
Podman Compose (i.e. cuda 12.8:
        Run Gradio GUI:
               DEVICE_TAG=cu128 podman-compose -f podman-compose.yml --profile cuda up
        Run Headless mode:
               DEVICE_TAG=cu128 podman-compose -f podman-compose.yml --profile cuda run --rm ebook2videobook-cuda --headless --ebook "/app/ebooks/myfile.pdf" --voice /app/voices/eng/adult/female/some_voice.wav etc..
```
- MEGJEGYZÉS: az MPS nem érhető el a Dockerben, ezért CPU-t kell használni
- MEGJEGYZÉS: A(z) `e2v_venvs` nevű kötet a TTS-motorokat a saját virtuális környezetükben tartja (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS stb.)
  a konténer futtatásai között, így nem kell minden alkalommal újratelepíteni őket. Visszaállításukhoz: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Eszközök
Önálló eszközök, amelyek az e2v saját Pythonjával futnak (`python_env`, az e2v első indításakor jön létre).

<a id="preload-models"></a>
### Modellek előzetes letöltése offline telepítéshez: `tools/preload_models.py`
Letölti az e2v által használt összes modellt (TTS-motorok és finomhangolt változataik, hangkonverzió, stanza, pyannote, demucs,
voice isolator, music interludes, the LLM, the image model and the video models of the storyboard, argos-translate packages, tesseract data, jieba, and the voices) into one folder laid out
pontosan olyan, mint a `./models` mappáé, pl. egy USB-kulcson. Az offline gépen másolja ezt a mappát az e2v `./models` mappájába,
a mellé írt `voices` mappát pedig az e2v `./voices` mappájába.
Minden befejezett feladat rögzítésre kerül a `<models_dir>/.e2a_downloads.json` fájlban: az újrafuttatás kihagyja a kész feladatokat, és újraindítja
a megszakítottakat (ctrl-c, összeomlás, kihúzott kulcs), miután törölte azok részleges fájljait.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - A `--dry_run` letöltés nélkül listázza a feladatokat és állapotukat (kész, megszakítva, függőben).

```bash
usage: preload_models.py [-h] [--only ONLY] [--skip SKIP] [--languages LANGUAGES]
                         [--audiocpp_packages AUDIOCPP_PACKAGES] [--llm_models LLM_MODELS]
                         [--image_models IMAGE_MODELS] [--motion_models MOTION_MODELS] [--refresh]
                         [--dry_run]
                         models_dir

Download every model e2v uses into one folder laid out exactly like ./models (i.e. a USB key for offline
installs).

positional arguments:
  models_dir            Target folder, i.e. /media/user/KEY/models or E:\models

options:
  -h, --help            show this help message and exit
  --only ONLY           Comma list of categories: common,xtts,bark,tortoise,vits,fairseq,glowtts,tacotron,yo
                        urtts,piper,zonos2,zonos3,audiocpp,audiocpp_server,gptsovits,f5tts,zipvoice,omnivoic
                        e,orpheus,sparktts,chattts,csm,kitten_tts,openvoice,melotts,phonon,stanza,pyannote,d
                        emucs,voice_isolator,interlude,story,images,motion,sound,argos,tessdata,jieba,voices
  --skip SKIP           Comma list of categories to leave out
  --languages LANGUAGES
                        Comma list of e2v ISO-639-3 codes (eng,fra,ita...): single-language models and fine-
                        tunes for these only, multilingual models only for engines speaking one of them
  --audiocpp_packages AUDIOCPP_PACKAGES
                        audiocpp_server category: auto (the packages this machine runs, GPU and CPU), all
                        (every platform, for a key used elsewhere), or a comma list of audiocpp_packages
                        keys from lib/conf_models.py
  --llm_models LLM_MODELS
                        story category (the LLM reading the characters of the ebook, and its server): comma
                        list of llm_models keys from lib/conf_llm.py, or all. Default is the smallest one;
                        select the same one in e2v, its automatic choice follows the free memory
  --image_models IMAGE_MODELS
                        images category (the pictures of the storyboard): comma list of image_models keys
                        from lib/conf_image.py, or all. Default is the lightest one; select the same one in
                        e2v
  --motion_models MOTION_MODELS
                        motion category (the shots of the movie a video model sets in motion): comma list of
                        motion_models keys from lib/conf_motion.py, or all. Default is speaks (24 GB), what
                        --movie_motion speech needs
  --refresh             Run every job again, even those already marked done (files already there are still
                        not downloaded twice)
  --dry_run             List every download job with its state (done, interrupted, todo) and exit
```

<a id="translate-ebooks"></a>
### E-könyvek fordítása az e2v-n kívül: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Lefordítja az EPUB/AZW3 fájlokat, egy teljes mappát (`-r` az almappáihoz) vagy egy útvonallistát (`@list.txt`)
lefordított e-könyvekké, offline, a következő helyen mellékelt Argos Translate calibre bővítménnyel:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Független a hangoskönyv-átalakítástól: csak e-könyveket ír.
calibre szükséges hozzá (amit az e2v már igényel), és az e2v `python_env` környezetén és argos-translate csomagjain fut:
az e2v által már használt nyelvpár nem töltődik le újra, a hiányzó az első használatkor töltődik le.
A bővítmény az első használatkor az e2v saját calibre profiljába (`./run`) települ, az Ön calibre-je érintetlen marad.
A `--to fra,ara,spa` egyszerre több nyelvre fordít, nyelvenként egy e-könyvet, a `--to all` pedig minden olyan
nyelvre, amelyet a forrás elér (`--from`, különben minden könyv saját nyelve; `--no_download` esetén csak a telepített nyelvpárok).
A `--list --from eng` kilistázza azokat a nyelveket, amelyekre az angol lefordítható (telepített, letölthető, vagy más forrásnyelv esetén
az angolon keresztül).
A calibre `ebook-convert` eszköze által olvasott egyéb formátumok (PDF, DOCX, MOBI, TXT, ...) egyszer EPUB-ba konvertálódnak az
első nyelv előtt, és EPUB-ként fordítódnak: a `--from` akkor szükséges, ha nincs megadva nyelvük, ami PDF és TXT esetén gyakori.
`-o` vagy `--output_dir` nélkül minden fordítás a könyve mellé kerül `<name>.<lang>.<ext>` néven,
és az a könyv, amelynek fordítása már létezik, kimarad (`--overwrite` az újrafordításhoz).
A `tools/` mappában lévő indítók a `python_env` segítségével futtatják a `tools/translate_ebook/translate_ebook.py` fájlt, semmit sem kell aktiválni,
bármelyik mappából (a relatív útvonalak az indítás helyétől számítanak):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Vagy közvetlenül a `python_env` Pythonjával: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Ha más Pythonnal indítják,
     a szkript újraindítja magát a `python_env` Pythonjával.
   - **Docker**: futtassa az e2v konténeren belül, pl. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     a konténerből látható útvonalakkal.
   - **Sebesség**: az argostranslate a saját alapértelmezéseivel fut (a CTranslate2 választja ki a szálakat és a leggyorsabb számítási típust,
     CPU-n int8), nem az e2v egyszálas float32 beállításával. Felülírásukhoz állítsa be az `ARGOS_INTRA_THREADS` vagy `ARGOS_COMPUTE_TYPE` változót.

```bash
usage: translate_ebook.py [-h] [-t LANG[,LANG...]] [-f LANG] [-r] [-o OUTPUT] [--output_dir OUTPUT_DIR]
                          [--overwrite] [-m {replace,bilingual}] [--device {cpu,cuda,auto}]
                          [--batch_size BATCH_SIZE] [--no_cache] [--no_download] [--allow_changes] [--list]
                          [books ...]

Translate ebooks offline, out of e2v, with the Argos Translate calibre plugin
(tools/translate_ebook/argostranslate-calibre-plugin.zip). EPUB/AZW3 are translated as they are, the other formats
calibre's ebook-convert reads (PDF, DOCX, MOBI, ...) are converted to EPUB once, before the first
language, and their translations saved as EPUB. It runs on e2v's python_env and argos-translate packages
(models/argos-translate): a language pair e2v already uses is not downloaded again, a missing one is
downloaded on first use (direct or through English). The plugin is installed into e2v's own calibre
profile (run/) on first use, your calibre setup is left untouched.
Translated paths are printed on stdout, progress and logs on stderr.

positional arguments:
  books                 Ebook files (EPUB, AZW3, or PDF, DOCX, MOBI... converted to EPUB first) or folders
                        to translate; @list.txt reads paths from a file, one per line

options:
  -h, --help            show this help message and exit
  -t, --to LANG[,LANG...]
                        Target language(s), ISO-639-1 or ISO-639-3 codes, comma separated for several (fr,
                        fra or fra,ara,spa): one translated ebook per language. all: every language the
                        source reaches (see --list --from), installed ones only with --no_download
  -f, --from LANG       Source language, ISO-639-1 or ISO-639-3 code (default: read from each book)
  -r, --recursive       Also look for books in the subfolders of the given folders
  -o, --output OUTPUT   Output file, single input only, same extension as the input, .epub for a converted
                        one (default: <name>.<lang>.<ext> next to the input)
  --output_dir OUTPUT_DIR
                        Write the translations into this folder (subfolders are mirrored with -r) instead of
                        next to each book
  --overwrite           Translate again even if the output file already exists (skipped otherwise)
  -m, --mode {replace,bilingual}
                        replace: the translation replaces the text. bilingual: each paragraph is followed by
                        its translation, saved as <name>.<lang>.bilingual.<ext> (default: replace)
  --device {cpu,cuda,auto}
                        Device argostranslate runs on (default: cpu)
  --batch_size BATCH_SIZE
                        Segments sent to the translation worker per request (default: 16)
  --no_cache            Neither read nor write the translation cache (run/argos_translate/cache.sqlite), the
                        one that makes a second run of the same book near instant
  --no_download         Never download a missing argos-translate package, fail instead
  --allow_changes       Only when argostranslate is missing from python_env: install it even if packages
                        already there would change version
  --list                List the installed and the downloadable language pairs, then exit. With --from
                        and/or --to: only their pairs, plus the targets a source reaches through English

examples:
  translate_ebook.py book.epub --to fr
  translate_ebook.py book.epub --to fra,ara,spa
  translate_ebook.py book.azw3 --from en --to deu -o /path/to/book_deu.azw3
  translate_ebook.py /path/to/books -r --to es,it --output_dir /path/to/books_translated
  translate_ebook.py book.epub --from eng --to all
  translate_ebook.py @books.txt --to ita --mode bilingual
  translate_ebook.py --list
  translate_ebook.py --list --from eng
```

<a id="check-audiobook-hallucinations"></a>
### Ellenőrizze, hogy az hangoskönyvben vannak-e hallucinációk: `tools/check_audiobook_hallucinations.py`
Felsorolja egy elkészült e2v-hangoskönyv azon mondatait, amelyek nem mondják ki a szövegüket: gügyögés, kétszer kimondott szó vagy kifejezés
vagy kihagyja, motyog a szöveg előtt vagy után, a mondat túl hosszú vagy túl rövid a szöveghez képest (XTTS és a többi
az autoregresszív motorok ezt időnként megteszik). Csak jelentés: a hangoskönyv nem változik, Ön dönt arról, hogy mit kell újra csinálni.
Elolvassa az egyes hangoskönyvek mellett található `.vtt` e2v-feliratokat (mondatonként egy jel), és minden mondatot leír
`facebook/mms-1b-all` (1162 nyelv, kb. 4 GB, az első használatkor letöltve ide: `./models/tts`), és összehasonlítja a
mindkét szöveg betűit, átírva latin betűkkel, így bármilyen írásmód működik. A korlátokat maga a könyv szabja meg (az összes betűjének mediánja
mondatok), nevek vagy nehéz szöveg az egész könyvben növeli ezek számát, míg a hallucinációk kiemelkednek.
A 10 betűnél rövidebb mondatok és a számjegyeket tartalmazó mondatok esetében csak a hosszúság ellenőrzésére kerül sor, akárcsak az MMS által nem ismert nyelvek esetében.
Egy 5 vagy több betűből álló hiányzó szót észlel a rendszer (mind a 19 XTTS-mondatban, amelyet egy kihagyott szóval olvas fel), egyszer egy rövid időablakban
a körülötte lévő hanganyag megerősíti, hogy nincs ott: a felismerő kihagy egy szót egy hosszú mondat elején vagy végén
amit önállóan hall. A legtöbbször nem hiányzik egy 3 vagy 4 betűs szó: a felismerőprogram a jó minőségű hangfelvételen is kihagyja a rövid szavakat.
Minden megjelölt mondat ki lesz nyomtatva, amint megtaláljuk, majd mindegyikük újra megjelenik egy táblázatban a végén, a blokkjuk és
a mondatok számozása az e2v számozása szerint (0-tól kezdve). Minden mondat a saját problémájával, a saját szövegével, azzal, amit ehelyett hallottak, és
a mértékei a(z) `<audiobook>.hallucinations.json`-ba vannak mentve. Működése közben egy mondatot az előtte lévő mondatok alapján ítél meg.
azaz a teljes könyvre vonatkozó táblázat: egy korábban kinyomtatott mondat a végén törölhető, ezt jelzi a táblázat alatti sor. A számok a `.vtt`-ból származnak (az e2v minden jelzést `block <n> sentence <n>`-nek nevez el); egy korábban készült hangoskönyvben
a blokkokat a fejezeteiből számoljuk, miután egy blokkot kihagytunk az átalakításból.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - A mappa minden olyan benne lévő hangoskönyvet ellenőriz, amelynek megvan a `.vtt`-ja (a felosztott hangoskönyv összes része).
   - A(z) `--language` szükséges a lefordított könyvhöz: a nyelvcímkéje megőrzi az e-könyv nyelvét.
   - **Eszköz**: A(z) `--device` az e2v neveit veszi fel: `cpu`, `cuda`, `rocm`, `xpu`, `mps` vagy `jetson` (félpontosság
     a GPU-k, de az MPS). Alapértelmezés szerint az az eszköz, amelyre az e2v-t telepítették, és a CPU, ha az nem használható.
   - **Sebesség**: 7,6 percnyi hanganyag feldolgozása 2,3–5,4 percet vett igénybe 4 CPU-maggal, egy egész könyvhöz pedig GPU-ra van szükség.

```bash
usage: check_audiobook_hallucinations.py [-h] [-l LANGUAGE] [--vtt VTT] [-o OUTPUT]
                                         [--device {auto,cpu,cuda,rocm,xpu,mps,jetson}]
                                         audiobooks [audiobooks ...]

Report the sentences of an e2v audiobook that do not say their text: babble, a word or a phrase
said twice or skipped, mumble before or after the text, a sentence too long or too short for its text.
Report only: the audiobook is not changed.
It reads the .vtt e2v writes beside each audiobook (one cue per sentence), transcribes each sentence with
facebook/mms-1b-all (1162 languages, downloaded into models/tts on first use) and compares the letters of
both texts, romanized (uroman, pykakasi for Japanese). The limits come from the book itself, from the
medians of all its sentences: names or a hard text raise them for the whole book, a hallucination stands out.
Each flagged sentence is printed as soon as it is found, all of them in a table at the end, by their block and
sentence numbers as in e2v (from 0). Every sentence with its problem, its text, what was heard and its measures
is saved in <audiobook>.hallucinations.json.

positional arguments:
  audiobooks            Audiobook files (m4b, mp3, flac...) with their .vtt beside them, or folders holding
                        them

options:
  -h, --help            show this help message and exit
  -l LANGUAGE, --language LANGUAGE
                        Language spoken, e2v ISO-639-3 code (default: the audiobook's language tag; set it
                        for a translated book, its tag keeps the ebook's language)
  --vtt VTT             Subtitles of the audiobook, single audiobook only (default: <audiobook>.vtt)
  -o OUTPUT, --output OUTPUT
                        JSON report, single audiobook only (default: <audiobook>.hallucinations.json beside
                        it)
  --device {auto,cpu,cuda,rocm,xpu,mps,jetson}
                        Device the speech recognizer runs on, named as in e2v (default: the one e2v was
                        installed for, cpu when it cannot be used)

examples:
  check_audiobook_hallucinations.py audiobooks/cli/book.m4b
  check_audiobook_hallucinations.py audiobooks/cli/book.m4b --language fra --device cuda
  check_audiobook_hallucinations.py audiobooks/cli
```

<a id="chapter2video"></a>
### Turn a chapter of the storyboard into a video: `tools/chapter2video/chapter2video.py` (prototype)
Makes the movie of one chapter of the [storyboard](#storyboard) without converting the whole ebook, to try voices and pictures on it: one voice per character, one picture per shot with a slow zoom or pan, soft subtitles.
It reads `<ebook name>.story.json`, corrected or not: who speaks, the shots and what they show come from there.
Models and packages are downloaded on first use.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the voices page), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the pictures page). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. It is put together as the movie of a whole ebook is, each picture changing when its shot starts.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - In one go: given an ebook instead of the storyboard, it has e2v write the storyboard first (the whole ebook is read).
   - To correct a speaker, a shot or a look, edit the storyboard in the web interface or by hand, also what the image model reads (`"picture"`).
     The voices are in `voices.json`, in the work folder (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` writes both and stops. Start the same command again and only what follows a correction is redone.
   - A corrected picture is drawn again alone. A corrected voice, speaker or sentence has the whole chapter spoken again.
   - A voice or an English text you corrected stays until the sheet or the shot it comes from changes in the storyboard.
   - A character with `"keep": false` is neither drawn nor given a voice. Somebody the storyboard does not name (`?`) is read by the narrator.
   - Shots shorter than `--min_shot` seconds share the picture of their neighbours in the scene.
   - **Speed**: on 4 CPU cores, a chapter of 110 words (a video of 1 minute) took 8 minutes for the storyboard, 2 to 3 for the English texts, 5 for the voices (XTTS) and 20 to 30 seconds per picture with `dreamshaper-lcm`; `flux2-klein` needs 1.5 to 4 minutes for each.
     A GPU is the way for a real chapter.
```bash
usage: chapter2video.py [-h] [-c CHAPTER] [--list_chapters] [--prepare] [-l LANGUAGE] [--voice VOICE]
                        [--tts_engine TTS_ENGINE] [--device DEVICE] [--llm_model LLM_MODEL]
                        [--llm_url LLM_URL] [--image_model IMAGE_MODEL] [--style STYLE] [--min_shot MIN_SHOT]
                        [--movie_size MOVIE_SIZE] [-o OUTPUT_DIR]
                        story

Prototype: turn one chapter of a storyboard (<ebook name>.story.json, written by e2v with --story) into a video
(mp4, soft subtitles). Each character gets a voice of its age and gender for the words it says, e2v speaks the chapter and
draws the pictures of its shots, those of the storyboard are taken as they are, and ffmpeg puts them together with a slow
zoom or pan.
With an ebook in place of the storyboard, e2v writes the storyboard first: it reads the whole ebook.
Correct the storyboard ("picture": what the image model reads of a character, a place or a shot), or voices.json in the work
folder, start the same command again and only what follows is redone.
Options this tool does not know (--speed, --temperature...) are given to e2v for the audio.

positional arguments:
  story                 Storyboard (<ebook name>.story.json), or an ebook to make it from

options:
  -h, --help            show this help message and exit
  -c CHAPTER, --chapter CHAPTER
                        Chapter number, as numbered by --list_chapters (default: the first one with shots)
  --list_chapters       Print the chapters of the storyboard and stop
  --prepare             Write voices.json, and in the storyboard what the image model reads of each picture,
                        in English, and stop, to correct them
  -l LANGUAGE, --language LANGUAGE
                        Language of the ebook, e2v ISO-639-3 code (default: the storyboard's, eng for an
                        ebook)
  --voice VOICE         Voice file of the narrator (default: the TTS engine's own, or one for the character
                        telling the story)
  --tts_engine TTS_ENGINE
                        e2v TTS engine (default: e2v's own)
  --device DEVICE       Device of the models, named as in e2v (default: the one e2v was installed for)
  --llm_model LLM_MODEL
                        LLM writing the pictures in English, as e2v's --llm_model (default: e2v's own)
  --llm_url LLM_URL     OpenAI compatible server to use instead, as e2v's --llm_url, i.e.
                        http://localhost:11434/v1 for Ollama
  --image_model IMAGE_MODEL
                        Image model, as e2v's --image_model (default: auto)
  --style STYLE         Style of every picture, as e2v's --image_style: one of its names or your own words in
                        English (default: the storyboard's, else the LLM picks one)
  --min_shot MIN_SHOT   Shortest time a picture stays, in seconds: shorter shots of a scene share one, 0 draws
                        them all (default: 3)
  --movie_size MOVIE_SIZE
                        Size of the video, as e2v's --movie_size: 480p, 720p or 1080p (default: 720p)
  -o OUTPUT_DIR, --output_dir OUTPUT_DIR
                        Work folder, the video is written in it (default:
                        audiobooks/videobooks/<ebook>_chapter<number>)

examples:
  chapter2video.py book.story.json --list_chapters
  chapter2video.py book.story.json --chapter 3
  chapter2video.py book.story.json --chapter 3 --prepare
  chapter2video.py ebooks/livre.epub --language fra --chapter 2 --llm_url http://localhost:11434/v1
```

<a id="cloned-voices"></a>
## Klónozott hangok
Bármilyen hangfelvételt feltölthet bármelyik támogatott hangformátumban, az ideális időtartam 1-5 mn.
Nem számít, hogy a felvétel zajos háttérrel vagy zenével rendelkezik — az E2V megtisztítja a hangot az Ön számára.
A háttér eltávolítását alapértelmezés szerint a demucs (htdemucs) végzi, vagy a(z) [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
az audio.cpp fájlon a(z) `default_voice_separation_engine = 'voice_isolator'` használatával a(z) `lib/conf.py` fájlban (a demucs veszi át, ha nem futtatható).

A beépített klónozott hangok listája főként angol nyelven érhető el. Ha más nyelvű hangokra van szüksége ahhoz, hogy hivatalosan
hozzáadva a listához. Vedd fel velünk a kapcsolatot, és az ellenőrzés után hozzáadjuk őket.

<a id="fine-tuned-tts-models"></a>
## Finomhangolt (fine-tuned) TTS modellek
<a id="fine-tune-your-own-tts-model"></a>
#### Finomhangolja saját TTS-modelljét

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Tanítóadatok zajszűrése

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Finomhangolt TTS modellek gyűjteménye

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Egyéni XTTSv2 modellhez kötelező egy referencia hangklip a hangról:

## A saját Ebook2Videobook testreszabásod
Szabadon módosíthatod a libs/conf.py fájlt a kívánt beállítások hozzáadásához vagy eltávolításához. Ha ezt tervezed, egyszerűen készíts
egy másolatot az eredeti conf.py fájlról, hogy minden ebook2videobook frissítésnél elmenthesd a módosított conf.py fájlodat, és visszatehesd
az eredetit. Ugyanezt a folyamatot kell megtervezned a models.py esetében is. Ha szeretnéd a saját egyéni modelledet
hivatalos finomhangolt ebook2videobook modellé tenni, lépj kapcsolatba velünk, és hozzáadjuk az előbeállítások listájához.

<a id="reverting-to-older-versions"></a>
## Visszatérés régebbi verziókhoz
A kiadások itt találhatók -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Gyakori problémák:
- Az NVIDIA/ROCm/XPU/MPS GPU-mat nem érzékeli?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  A CPU lassú (jobb szerver SMP CPU-n), míg a GPU szinte valós idejű átalakítást tud nyújtani.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Nincs azonban zero-shot hangklónozása, és a hangok Siri minőségűek, de CPU-n sokkal gyorsabb).
- „Függőségi problémáim vannak” - Egyszerűen használd a Dockert, teljesen önálló, és van headless módja,
   adj hozzá  paramétert a docker run parancs végéhez további információkért. `--help`
- „Levágott hang problémám van!” - KÉRJÜK, NYISS ERRŐL EGY ISSUE-T,
   nem beszélünk minden nyelvet, és szükségünk van a felhasználók tanácsaira a mondatfelosztási logika finomhangolásához.😊
- „Az ebook2videobook mappa elérési útja túl hosszú”, vagy a Piper `Error processing file '.../phontab'`-val áll le?
   A Piper az espeak-ng adatait innen olvassa be: `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` Windows rendszeren), és nem lehet megnyitni 159 bájt (Windows rendszeren 229 bájt) felett,<br>
   így magának a mappaútvonalnak legfeljebb 98 karakterből kell állnia Linux/MacOS rendszeren, 179 karakterből pedig Windows rendszeren (egy nem ASCII-karakter 2–4 karakternek számít).<br>
   Az indítóparancsfájlok minden indításkor ellenőrzik ezt, mielőtt bármit telepítenének, és megállnak egy hosszabb mappánál, amely egyben telepített mappa is.<br>
   Helyezze át a mappát egy rövidebb elérési útra, a `python_env` és a modellek vele együtt átkerülnek (pip / pipx / Nix: ezután állítsa a(z) `E2V_HOME` értékét az új elérési útra).

## ***** ÜTEMTERV *****
- Minden funkció nyitva a nyilvános hozzájárulások előtt ⭐
- Bármilyen segítség a támogatott nyelvek valamelyikét beszélő emberektől, hogy segítsenek javítani a modelleket ⭐
- [x] Blokkok/fejezetek előnézete az átalakítás megkezdése előtt
- [x] Szerkesztés átalakított mondatonként a sebészi pontosságú szövegmódosításhoz
- [x] Zenei intrók, közjátékok és befejezések létrehozása; közjátékok és befejezések szerkesztése
- [x] SML címkék integrációja hanghoz, szünethez, megszakításhoz és további módosításokhoz
- [x] A -h -help paraméterek információi különböző nyelveken
- [x] OCR-beolvasás PDF / JPG / BMP / PNG / TIFF formátumokhoz
- [x] Notebookok mappa [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] A kínai szövegfelosztás úgy alakítása, hogy ne vágjon szét szavakat, és a szünetek időzítésének javítása [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dokkolófájl
- [x] Docker Compose
- [x] Podman zeneszerző
- [x] Kaggle notebook
- [x] Google Colab notebook
- [x] Audiobookshelf integráció
- [x] E-könyv fordítási opció
- [x] Kimeneti formátum választása
- [x] Átalakítás többszálú feldolgozással
- [x] E-könyv mappa kötegelt átalakítása
- [x] GPU-eszköz észlelése
- [x] Bármilyen háttér-referenciahang denoise a hangklónozás feltöltéséhez
- [x] Egyedi, finomhangolt modellfeltöltés

#### Felhasználói igények
- [ ] Európai portugál nyelvi modell hozzáadása legalább xttsv2, fairseq, vits, piper számára (segítség szívesen látott)
- [ ] Szindhi nyelvi modell hozzáadása legalább xttsv2, fairseq, vits, piper számára (segítség szívesen látott)

#### TTS motorok
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Fish-speech / Fish Audio (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1)
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1)
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), súlyok CC BY-NC 4.0 (csak nem kereskedelmi célú felhasználás)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtrális TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Beszélőcske (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Konfuciusz4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Pontok TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Szarka TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS helyi / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] ÚjTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradium Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Szupertonikus (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1)
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1)
- [x] Teknősbéka (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zóna2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zóna3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kéreg (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini az audio.cpp-n) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### A Readme fordítása
- [x] Arab (ara)
- [x] Kínai (zho)
- [x] Angol (eng)
- [x] Spanyol (Spa)
- [x] Francia (fra)
- [x] Német (deu)
- [x] Olasz (ita)
- [x] Portugál (por)
- [x] Lengyel (pol)
- [x] Török (tur)
- [x] Orosz (orosz)
- [x] Holland (nld)
- [x] Cseh (ces)
- [x] Japán (jpn)
- [x] hindi (hin)
- [x] Bengáli (ben)
- [x] magyar (hun)
- [x] Koreai (kor)
- [x] Vietnami (vie)
- [x] Svéd (swe)
- [x] Perzsa (fas)
- [x] joruba (yor)
- [x] Szuahéli (swa)
- [x] Indonéz (ind)
- [x] Szlovák (slk)
- [x] Horvát (hrv)

#### Operációs rendszer kompatibilitás
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (nem támogatott)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Apple Silicon Mac
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Hozzájárulás
Egy probléma vagy lekérési kérés megnyitása előtt olvassa el a [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Python-kód normalizálási szabályait,
branch and pull request workflow, GUI legendák és README fordítások, TTS motor hozzáadása, tesztelés.

## Hardveradományt keresünk béta tesztekhez
Bármilyen típusú hardvert elfogadunk a fejlesztésünk teszteléséhez, például:
- Nvidia cuda tartó >= 11,8
- XPU intel kártyák
- ROCm AMD kártyák ROCm >=5,7 támogatással
- HP Fury G10/G11 vagy Dell 7780 I7 vagy I9 laptop

## kreditek
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- A Text-to-Speech mélyreható tanulási eszköztára, amelyet a kutatásban és a termelésben teszteltek.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Gyors és helyi neurális szövegfelolvasó motor.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml következtetési kód a Zonos2 számára.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- ggml-inferenciakód a Zonos3-Mini számára.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Egy all-in-one, tiszta C++ következtetési motor hangmodellekhez, ggml meghajtással.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- A Google Magenta zenei modellje, amelyet a MusicGen mellett az intermezzókhoz használnak (súlyozások: CC BY 4.0).

<a id="special-thanks"></a>
## Külön köszönet
Minden pénzügyi és kód közreműködő számára minden hozzájárulás és javaslat hozzájárul az E2V minőségének javításához.