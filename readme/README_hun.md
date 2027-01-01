<a id="ebook2videobook"></a>
# 📚 E-könyvből hangoskönyv (E2V)
> [!NOTE]
**Korai fejlesztés: az ebook2videobook filmet készít az e-könyvből, lásd: [Storyboard of the movie](#storyboard).**<br>
Kiindulópontja a [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, Drew Thomasson és a közreműködők munkája (Apache 2.0),<br>
és továbbra is tud mindent, amit az ebook2audiobook: e-könyvből hangoskönyvet készít. Az alábbiak nagy része ezt írja le.<br>
Egyelőre nincs fent sem a PyPI-n, sem a Docker Hubon: telepítse ebből a tárolóból, és a Docker-képet helyben építse meg.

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
  - [Summarize an ebook out of e2v](#summarize-ebook)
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
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Az e-könyv filmje** (`mp4`), a hangoskönyvvel együtt készül: a beállítások képei lassú mozgásban, vagy egy videómodell által megmozgatva, a hanghoz igazított ajkakkal (GPU), a hangok, a fejezetek és a feliratok ([see below](#storyboard))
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
- `[voice:/path/to/voice/file]...[/voice]` — átvált az alapértelmezett vagy a GUI/CLI-ben kiválasztott hangról. `[voice:none]...[/voice]` — a modell beépített hangja, ha van
- `[prompt]...[/prompt]` — a szöveget nem olvassa fel senki, ez a film egy képének és mozgásának promptja. `[prompt:N]...[/prompt]` — ugyanez, **N mp**-ig a képernyőn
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

1. **Telepítse a parancsot** ebből a tárolóból (a PyPI-n még nincs fent)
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
### A film képes forgatókönyve
E-könyvből film: egy LLM elolvassa a teljes e-könyvet, és megírja
   1. **a párbeszédeit**: ki mondja az egyes mondatokat, és pontosan mely szavakat. Ezek ott vannak, ahol az e-könyvben idézőjel vagy gondolatjel áll, bármilyen nyelven és fordításban is; hogy ki mondja őket, azt a [E2A-SML](https://github.com/DrewThomasson/E2A-SML) olvasója találja meg.
      Minden más elbeszélés (külső hang).
      Az LLM nem olvas minden nyelvet egyformán jól: üzenetet kap, ha a mondatok legalább harmadánál senkit sem talál. Azt nem tudja megmondani, ha egy név hibás, nézzen meg néhányat.
   2. **a szereplőit**, mindegyiket külön lapon: nevek, szerep, nem, kor, külső, személyiség, hang, és hogy melyikük meséli el a történetet, ha van ilyen.
      Azokból indul ki, akik beszélnek. Aki sosem beszél, akkor szerepel, ha a könyv gyakran megnevezi vagy egynél többször mutatja. A többiek nevét közli, amikor a lista elkészül: egy kép attól még mutathatja őket, lap és portré nélkül.
      A kor az, amit a könyv megad, ennek híján a legvalószínűbb abból, amit mond: egy iskolás fiú, felnőtt lányok anyja. A hang és a portré ehhez igazodik: javítsa a lapon, ha hibás.
   3. **a vázlatát**: a jeleneteket, mindegyiknél azzal, hogy mi történik benne, hol játszódik és milyen az a hely, mikor, milyen hangulatban, kik vannak ott és hogyan játsszák:
      ki hol van, mit csinál. Az egy helyen zajló hosszú beszélgetést körülbelül 4 perces jelenetekre vágja, a film megszakítás nélkül megy át egyikből a másikba.
      Mondja meg, hány perces legyen a film: ami a történetnek a legkevésbé kell, kimarad, más jelenetek rövidebbek lesznek, ahogy egy producer bánik egy regénnyel.
      Ami marad, az az e-könyv saját szavaival szól, semmit sem ír át. Alapértelmezés szerint a teljes e-könyv megmarad.
   4. **a forgatókönyvét**: minden megmaradó jelenet beállításait: ki látszik, a képkivágást, és hogy mit látunk, miközben a szavak hallatszanak. Egy beállítás körülbelül 6 másodperces, legfeljebb 10, hacsak egyetlen mondat nem hosszabb.
      A szöveget ott vágja, ahol egy hang, egy mondat vagy egy bekezdés véget ér, és sohasem az LLM vágja. Hogy ki beszél, az a párbeszédekből jön: minden beállításban legfeljebb egy beszélő van, és saját hangja van.

**Az e-könyv típusa** mondja meg, hogyan kell olvasni: a **Képes forgatókönyv** melletti lista, vagy `--ebook_type`. Egy kézikönyvnek nincsenek szereplői, egy regénynek nincsenek követendő lépései.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Az esszében és a műszaki e-könyvben nincsenek megszólalások, akkor sem, ha idéznek valakit. Szereplőt ettől még felvehet a ✚ gombbal. Képeiken nincs olvasnivaló: egy képmodell egyetlen szót, számot vagy képletet sem ír le helyesen.
A típus a teljes e-könyvre vonatkozik, nem egy fejezetre: a szereplői és a helyei mindenhol ugyanazok. A lista a következő e-könyvhöz megőrzi a választását. Más típussal az e-könyvet újra elolvassa, csak az marad, ami rögzítve van; esszében vagy műszaki e-könyvben a korábbi szereplők kimaradnak a filmből, és olyan típussal térnek vissza, amelyben vannak szereplők.
A típusok bevezetése előtt készült projekt regénynek számít, nem olvassa el újra.

Ezután, már az LLM nélkül, minden beszélő szereplő kap **egy hangot** innen: `voices/`, a kora és a neme szerint, csak a saját szavaihoz: `said Alice` a külső hangé marad, amely a hangoskönyv hangja.
A történetet elmesélő szereplő és a külső hang ugyanaz a személy: ha nem adott meg hangot, a korának és a nemének megfelelőt kap.
Minden TTS-motor működik, a legjobb eredményt azok adják, amelyek klónozzák a hangot.

Ezután egy képmodell megrajzolja **a képeit** ezen a gépen: egyet minden szereplőről és helyről, ezekből pedig egyet minden beállításhoz, így egy arc, a ruhák és egy szoba beállításról beállításra ugyanaz marad, olyan közelről látva, ahogy a képkivágás mondja.
Amit a képmodell olvas, azt az LLM angolul írja.

Végül a hangoskönyvvel együtt elkészül **a film**, mellette `<audiobook name>.movie.mp4`: minden beállítás képe, amíg a szavait olvassák, lassú ráközelítéssel vagy pásztázással, a hang, a fejezetek és a feliratok, amelyek itt is megvannak: `<audiobook name>.movie.vtt`.
Nem kell hozzá GPU.

Legalább 12 GB-os GPU-val egy videómodell **mozgásba hozhatja a beállításokat**, mindegyiket a saját képéből: a szereplő, akit beszélni látunk, kimondja a szavait, ajka a hangját követi, és mozdulatlan, amíg a narrátor folytatja (`said Alice`), a többi beállítás pedig úgy mozog, ahogy az LLM megírta: egy mozdulat, levelek, fény.

Így használja:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     Amíg a **Képes forgatókönyv** be van jelölve, csak videós kimeneti formátumot választhat: `mp4`, `mov` vagy `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     A stílus lehet mozifilm, 3D-animáció, rajzfilm, a lista bármely más eleme, vagy a saját szavai angolul. Automatikus: az LLM kiválasztja a könyvhöz illőt.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     Az LLM, a képmodell és a méret mindegyiknél ugyanaz: az LLM a teljes e-könyvet olvassa, egy szereplőt egy modell rajzol, és egy filmnek egy mérete van.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     A hossz becslés, másodpercenként 13 betű és két beállítás között egy másodperc csend: lassú hanggal hosszabb lesz a film.
     Egész mondatok maradnak ki, sohasem egy részük, és a helyükre nem kerül semmi: olvassa el, mi maradt egy fontos jelenetből, egy kis LLM kihagyhat olyasmit, amiről egy későbbi mondat beszél.
     Ami kimarad, azt nem olvassák fel, nem rajzolják meg, és a hangoskönyvben sincs benne, de a projektfájlban megmarad: bármikor visszateheti, a 🡆 ekkor csak azt készíti el, ami hiányzik.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     A ✚ felvesz egy szereplőt, a 🗑 töröl egyet. Egy újabb olvasás ismét megtalálhatja: ha végleg ki akarja hagyni, inkább **A filmben** jelölését vegye ki.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Ettől még javíthatja őket. Ha valamelyiket újra szeretné olvastatni: 🗑, majd ⇄.
     Húzza **egy szereplőről készült saját képét** a lapjára, és az egész filmben így fog kinézni: lásd lent: **Saját képek**.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     Egy jelenet **helye** az, ahol játszódik, mint egy film díszlete. Az azonos helyű jelenetek közös külsőt és képet kapnak: egy javítás vagy a helyről készült saját képe mindegyiket megváltoztatja.
     Válasszon másik helyet, vagy írjon be egy újat, ha csak ezt a jelenetet szeretné áthelyezni.
     A **Hogyan játsszák** az, amit a színészektől kér: írja meg a maga módján, majd a jelenet ⇄ gombja ebből újra elkészíti a beállításait.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Az e-könyv egy szövege megszólalás helyett **prompt** is lehet: a beállítás hangjának válassza ezt: 🎬 **Prompt**. A szövege ekkor az, amit a kép mutat, és ahogyan mozog, az Ön által választott ideig, és senki sem olvassa fel.
     Magában az e-könyvben vagy a felületen a fejezeteiben egy szöveg köré írt `[prompt]...[/prompt]` ugyanezt teszi, az Ön által hozzáadott szöveg körül is: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     Az LLM csak angolra fordítja.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     A hangoskönyvben ugyanezek a csendek vannak, a feliratokban ott nincs semmi.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Egy szereplőnek vagy helynek minden stílusban, amelyben látszik, egy képe van, ugyanazzal a külsővel és ugyanazokkal a szavakkal. A saját képei minden stílusban úgy maradnak, ahogy vannak.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Ha a film elkészült, a ✎ alatt a mondat beállításához mindkettő megvan: a ✔ megtartja őket, a ⇄ újra elkészíti ezt a beállítást.
     A ✔ változtatás nélkül egy újabb felvételt jelent.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Minden úgy van, ahogy az egész fejezetnél volt: a hangjai, a TTS-motor átalakításkori beállításai, bármi áll is most a főoldalon, és a stílusa.
     A képet nem rajzolja újra.
   - **Felület nélküli mód**: ugyanezek a lapok egy projektfájlban vannak, `<ebook name>.story.json`
     A `--story` kapcsolóhoz videós `--output_format` kell: `mp4` (az alapértelmezett), `mov` vagy `webm`.
     1. Leírni, ki mondja az egyes mondatokat, és ott megállni:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Itt: `"dialogue"` javítsa a mondat `"speaker"` értékét: egy szereplő, egy új név, `"?"` annak, akinek nincs neve, vagy üres a narrátornak. Tegye hozzá: `"locked": true`, hogy az e-könyv újraolvasásakor is megmaradjon.
        Ne bántsa a `"chapter"` és a `"spans"` értékét, ezek mondják meg, hol van a szövegben. Ha már vannak jelenetek, a beállításban kijavított beszélő a mondatát is megváltoztatja, és fordítva.
        Ezután leírni a szereplőket:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Szerkessze a fájlt: `"locked": true` úgy tartja meg a szereplőt, ahogy van, `"keep": false` kihagyja, `"narrator": true` az, aki a történetet meséli (senki: külső hang).
        Csak a `"name"` kötelező, így a fájlt az első futtatás előtt maga is megírhatja.
     3. Leírni a jeleneteket és hogy mi kerül belőlük a filmbe, és ott megállni. `--movie_length` a film hossza percben, körülbelül, `0` vagy semmi a teljes e-könyv:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Minden jelenetnek van `"outline"` értéke: `keep`, `shorten` vagy `leave_out`, és `"weight"` értéke, vagyis hogy mit veszít nélküle a történet: `main`, `useful` vagy `extra`.
        Más hosszal a vázlat újra elkészül, ugyanazzal úgy marad, ahogy kijavította.
        `"outline_locked": true` bármilyen hossznál megtartja a választását. Egy rövidítendő jelenetben `"keep": false` kihagy egy beállítást. Ha nincs ilyen, az LLM választja ki őket.
        `"movie_length"` a fájlban ugyanaz, mint a kapcsoló.
     4. Leírni a beállításokat, és ott megállni. A már elolvasott szöveget nem olvassa el újra. A forgatókönyvet olvasásra is kiírja, a projektfájl mellé: `<ebook name>.fountain`.
        A javítás a projektfájlba kerül, nem oda:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Szerkessze a jeleneteket: `"locked": true` úgy tartja meg, ahogy van. Egy beállítás szövege itt van: `"sentences"`, soronként egy: vigyen át egy sort az előző vagy a következő beállításba, ha máshol kezdődjön, másoljon le egy beállítást, és ossza szét a sorait, ha ketté akarja vágni.
        `"kind"` értéke `narration`, `speech`, `thought` vagy `prompt`, `"speaker"` egy szereplő, vagy `"?"` valaki másnak, `"spoken"` csak azok a szavak, amelyeket ez a szereplő mond, a narrátor `said Alice` szavai nélkül (üres: a teljes szöveg).
        A `prompt` szövegét senki sem olvassa fel, az a szöveg, amit a kép mutat, ennyi ideig: `"seconds"` (1 és 60 között, nélküle 4 és 8 között a szöveg hossza szerint).
     6. Kiválasztani a hangokat, és ott megállni:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Szerkessze ezt: `"voices"`: `"file"` egy hang innen: `voices/` (`eng/child/female/DaisyStudious.wav`), egy hangfájl a projektfájl mellett, vagy bármely másik elérési útja, megtisztítva, mint a `--voice` hangja.
        Üres: a külső hang olvassa, vagyis a `""` nevű bejegyzés. `"locked": true` megtartja, ha a szereplő kora vagy neme megváltozik.
        `"narrate_speeches": false` kihagyja, amit a külső hang egy megszólaláson belül mond (`said Alice`): ott csak a szereplők szavai hallatszanak.
        `"narrate": false` az egész elbeszélést kihagyja.
     8. Megrajzolni a szereplőket és a helyeket (`--story_step looks`), majd a beállításokat (`--story_step images`). `--image_style` választja ki a stílust:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` egyes fejezeteknek mást ad: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        A számok a jelenetek `"chapter"` értékei, az értékek ugyanazok, mint ezeknél: `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` és `--ambience_volume`.
        Ami nincs ott, az olyan, mint a filmnél.
        Egy szereplőnek vagy helynek az ezekben a stílusokban készült képe itt van: `"styled"`.
     9. A képek a projektfájl mellett vannak, itt: `<ebook name>.story_pictures/`. Minden szereplőnek, helynek és beállításnak van `"picture"` része:
        `"text"` az, amit a képmodell olvas belőle (a beállításhoz hozzáadódik a stílus, a külső, a hely és a jelenet `"light"` értéke), `"seed"` egy másik szám egy másik képhez, `"file"` lehet a saját képe, `"locked": true` megtartja a meglévőt.
        Csak azt rajzolja újra, amit egy javítás megváltoztat: Alice új külsejét és azokat a beállításokat, ahol látható.
        Ha egy szereplőről vagy helyről már ez előtt meg szeretné adni a saját képét, elég egy elérési út: `"picture": "alice.jpg"`, a projektfájl mellett.
     10. Futtassa újra `--story_step` nélkül a hangoskönyvhöz és a filmjéhez, vagy az összes lépéshez egyszerre. `--movie_size` értéke `480p`, `720p`, `1080p`, vagy `none` csak a hangoskönyvhöz, `--image_model none` kihagyja a képeket, és így a filmet is:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` azokat a beállításokat hozza mozgásba, ahol egy szereplő látható beszéd közben, `all` a többit is. Minden beállításnak van `"motion"` része:
         `"mode"` értéke `auto`, `speaks`, `moves` vagy `still`, `"text"` az, ami mozog, angolul (üres: az LLM írja meg), `"seed"` egy másik szám egy másik felvételhez.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Adja meg ezzel együtt is: `--story_step images`, hogy a film előtt elolvassa és kijavítsa ezeket a szövegeket. Csak az készül el újra, ami megváltozott:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` zenét tesz a hangok alá, `ambience` a hely hangjait, `all` mindkettőt. Adja meg ezzel együtt: `--story_step sounds`, hogy megírja és elkészítse őket, majd ott megálljon.
         Minden jelenetnek van `"music"` és `"ambience"` része: `"text"` az, amit a hangmodell olvas, angolul, `"seed"` egy másik szám egy másikhoz, `"file"` lehet a saját fájlja, `"on": false`, vagy egyszerűen `"music": false`, kihagyja.
         `"music_style"`, `"music_volume"` és `"ambience_volume"` (százalék) az egész filmre vonatkozik, ahogy `--music_style`, `--music_volume` és `--ambience_volume` is, `"chapter_options"` egy fejezetnek másikat ad: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: első használatkor letöltődik (a legkisebb 2,7 GB), és a llama.cpp futtatja a GPU-n, vagy lassan a CPU-n. `--llm_model` másikat választ, akár bármely `.gguf` fájlt.
     Intel CPU-s Macre nincs llama.cpp csomag: első alkalommal lefordítja, 5–30 perc alatt, az e2v által telepített `cmake` és a macOS fordítója (`xcode-select --install`) segítségével.
     Az LLM ezeken a gépeken lassú, főleg 8 GB RAM-mal: egy másik számítógép lehet a szervere, lásd lent.
   - **Saját képek** szereplőkről és helyekről, JPEG, PNG vagy WebP: az LLM mindegyiket megnézi, és leírja, mit lát, és ezek a szavak, nem a lap szavai kerülnek minden olyan beállítás promptjába, ahol ez a szereplő vagy ez a hely látható.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` a szereplőről készült saját képéről az arcot és a hajat veszi át, a ruhákhoz és a helyekhez csak a szavak állnak rendelkezésére.
     Egyetlen, a kamerába néző, nem túl távoli arc működik a legjobban. Ahhoz, hogy lásson, az LLM-nek még egy fájl kell, amely első alkalommal letöltődik (a legkisebbhez 0,7 GB). A saját `.gguf` fájlja mellé kell a hozzá tartozó `mmproj` fájl, a saját szerverén pedig egy képeket olvasó modell: enélkül a lap szavait használja, és erről üzenetet kap.
   - **Saját LLM-szerver** (Ollama, LM Studio, vLLM, felhős API...): `--llm_url`, a webes felülethez is. Az e-könyv szövege, valamint a szereplőkről és helyekről készült képei arra a szerverre kerülnek.
     Az első modelljét használja, `--llm_model` másikat választ. Az API-kulcs csak a környezeti változóba való, soha nem a parancssorba vagy a felületre: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Képmodell**: `--image_model`, első használatkor letöltődik. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) legalább 12 GB-os GPU-hoz megőrzi az arcokat, a ruhákat és a helyeket.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) kisebb GPU-hoz vagy CPU-hoz egyszerűbb.
     Megőrzi minden szereplő arcát és haját, az általa rajzolt portréról vagy az Ön képéről, ezzel: [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (további 2,6 GB): rajzoltassa újra a portrét, amíg meg nem tetszik, minden beállítás azt követi.
     A ruhák és a helyek csak a leírt külsőt követik, és így van ez két távolról látott embernél, valamint egy beállításban három vagy több embernél is: az arcuk összekeveredne.
     A nevetés vagy a kiáltás megőrzött arccal visszafogottabb. 4 magos CPU-n egy kép ezzel körülbelül 30 másodperc, ezzel pedig: `flux2-klein` 1,5–4 perc: egy egész regényhez használjon GPU-t.
   - **Film**: `--movie_size`, alapértelmezés szerint 720p. 4 magos CPU-n nagyjából 6-szor gyorsabban készül el, mint amilyen hosszú, `1080p` feleolyan gyorsan. Egy óra körülbelül 0,5 GB, és ugyanennyi az átalakítás mappájában, hogy egy mondatot mindent újrakészíteni nélkül lehessen javítani.
     A festmény körül maradt egyszínű szegélyt levágja. A képek körülbelül 1024 képpont szélesek: `1080p` simább filmet ad, nem élesebbet. Egy jelenet 2 másodpercnél rövidebb beállításai közös képet kapnak.
   - **Mozgás**: `--movie_motion`, alapértelmezés szerint nincs. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB letöltés) a beszélő szereplőkhöz, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) a többi beállításhoz, legalább 12 GB-os GPU-n és 32 GB RAM-mal: a hangokat és a szövegeket egy 18 GB-os modellel olvassák, amely a lemezre kerül, ha kevés a memória.
     CPU-n is működik, de a film minden másodperce körülbelül egy óra.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Egy megszólalás a modellnek legalább 4,7 másodperc, egyetlen szó is. Az a beállítás, amelyet nem lehet elkészíteni, megtartja a lassú ráközelítést, a film emiatt sohasem áll le.
     Akkor beszél a legjobban, ha egy ember van a képen: kettőnél a másik is mozgathatja az ajkát, ehhez a beállításhoz válassza ezt: `still` vagy `moves`.
   - **Hang**: `--movie_sound`, alapértelmezés szerint nincs. A zenét a közjátékok modellje (`--interlude_model`) készíti a jelenet hangulata szerint: egy fejezet azonos hangulatú jelenetei közösen kapnak egyet.
     A háttérhang forrása [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB letöltés), a jelenet helye és ideje szerint. Mindkettő lehalkul, mielőtt valaki megszólal, utána visszatér, és átadja a helyét a közjátéknak.
     Hosszú jelenetben a zene időnként megpihen. 4 magos CPU-n mindegyikre körülbelül 2 percet számítson, ugyanaz csak egyszer készül el.
     Csak a filmben vannak benne, a hangoskönyv marad, ahogy van. Itt találhatók: `<ebook name>.story_sounds/`. Az a hang, amelyet nem lehet elkészíteni, kimarad, a film emiatt sohasem áll le.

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
              [--movie_motion {none,speech,all}] [--motion_model {kandinsky,ltx}]
              [--movie_sound {none,music,ambience,all}]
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
                        It needs an --output_format with video: mp4, mov, webm. The default is then mp4.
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
  --motion_model {kandinsky,ltx}
                        (with --movie_motion all, optional) Video model of the shots where nobody speaks: kandinsky (Kandinsky 6 Lite, 25 GB to download, a GPU of 12 GB or more), ltx (LTX-2.5, 70 GB to download, a GPU of 16 GB or more).
                        Default is kandinsky. ltx: accept its conditions at https://huggingface.co/Lightricks/LTX-2.5-Diffusers first, then set HF_TOKEN to a token of your account.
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
hangleválasztó, zenei közjátékok, az LLM, a képes forgatókönyv képmodellje és videómodelljei, argos-translate csomagok, tesseract adatok, jieba és a hangok) egyetlen mappába, amelynek felépítése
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

<a id="summarize-ebook"></a>
### Summarize an ebook out of e2v: `tools/summarize_ebook/summarize_ebook.py`
Writes a short ebook from a long one: what happens in the whole book, then in each of its chapters, in a few sentences.
Give this short ebook to e2v to hear it, or to make a short movie of it with the [storyboard](#storyboard).
It reads every format e2v reads, and the LLM is the one of the storyboard: downloaded on first use, on this machine, or your own server with `--llm_url`.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/summarize_ebook/summarize_ebook.py '/path/to/book.epub'
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\summarize_ebook\summarize_ebook.py "C:\path\to\book.epub"
     ```
   - The summary is `<ebook name>.summary.epub`, beside the ebook. `-o` gives another name, `.txt` for a plain text.
   - `--sentences` is the length: 6 sentences at most for each chapter by default, up to 30.
   - `--to fra` tells it in another language than the one of the ebook. The titles of the chapters stay as they are.
   - `--language` is needed for a PDF, TXT, DOCX... which does not say its language.
   - `--list_chapters` prints the chapters, `--chapters 3-14` takes only these ones: without the preface or the index.
   - Chapters of less than 600 letters, a title page or a dedication, are left out, and the licence of Project Gutenberg too.
   - Interrupted, the same command goes on where it stopped.
   - **Speed**: on 4 CPU cores with the smallest LLM, a novel of 26,000 words (12 chapters) took 20 minutes. A GPU is much faster, and a larger LLM makes fewer mistakes: the smallest one sometimes mixes up who does what.
```bash
usage: summarize_ebook.py [-h] [-o OUTPUT] [-l LANGUAGE] [--to LANGUAGE] [--sentences SENTENCES]
                          [--chapters CHAPTERS] [--list_chapters] [--overwrite] [--no_cache]
                          [--device DEVICE] [--llm_model LLM_MODEL] [--llm_url LLM_URL]
                          ebook

Summarize an entire ebook, out of e2v, with the LLM of its storyboard, on this machine or on your own server.
It writes a short ebook: what happens in the whole book, then in each of its chapters. Give it to e2v to
hear it, or to make a short movie of it.
It reads every format e2v reads. Interrupted, the same command goes on where it stopped.

positional arguments:
  ebook                 Ebook to summarize, in any format e2v reads

options:
  -h, --help            show this help message and exit
  -o OUTPUT, --output OUTPUT
                        Summary to write, .epub or .txt (default: <ebook name>.summary.epub beside the
                        ebook)
  -l LANGUAGE, --language LANGUAGE
                        Language of the ebook, ISO-639-1 or ISO-639-3 code (default: the one the ebook says.
                        PDF, TXT, DOCX... do not say it)
  --to LANGUAGE         Language of the summary (default: the one of the ebook)
  --sentences SENTENCES
                        Sentences for each chapter at most, 1 to 30 (default: 6)
  --chapters CHAPTERS   Chapters to summarize, as numbered by --list_chapters, i.e. 3-14,16 (default: all of
                        them)
  --list_chapters       Print the chapters of the ebook and stop
  --overwrite           Write the summary again even if it exists
  --no_cache            Ask the LLM again: without it, what was already summarized the same way is taken as
                        it is
  --device DEVICE       Device of the LLM, named as in e2v (default: the one e2v was installed for)
  --llm_model LLM_MODEL
                        LLM, as e2v's --llm_model (default: e2v's own)
  --llm_url LLM_URL     OpenAI compatible server to use instead, as e2v's --llm_url, i.e.
                        http://localhost:11434/v1 for Ollama. The text of the ebook is sent to it

examples:
  summarize_ebook.py book.epub
  summarize_ebook.py book.epub --to fra --sentences 12
  summarize_ebook.py book.txt --language eng -o /path/to/short.txt
  summarize_ebook.py book.epub --list_chapters
  summarize_ebook.py book.epub --chapters 3-14,16 --llm_url http://localhost:11434/v1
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
### A képes forgatókönyv egy fejezetének videóvá alakítása: `tools/chapter2video/chapter2video.py` (prototípus)
Elkészíti egy fejezet filmjét ebből: [storyboard](#storyboard), a teljes e-könyv átalakítása nélkül, hogy hangokat és képeket próbáljon ki rajta: szereplőnként egy hang, beállításonként egy kép lassú ráközelítéssel vagy pásztázással, kikapcsolható feliratok.
Ezt olvassa: `<ebook name>.story.json`, akár javítva, akár nem: onnan jön, hogy ki beszél, a beállítások, és hogy mit mutatnak.
A modellek és a csomagok első használatkor töltődnek le.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Úgy áll össze, mint egy teljes e-könyv filmje, minden kép akkor vált, amikor a beállítása kezdődik.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - Egy menetben: ha képes forgatókönyv helyett e-könyvet kap, előbb megíratja az e2v-vel a képes forgatókönyvet (a teljes e-könyvet elolvassa).
   - Egy beszélő, egy beállítás vagy egy külső javításához szerkessze a képes forgatókönyvet a webes felületen vagy kézzel, azt is, amit a képmodell olvas (`"picture"`).
     A hangok itt vannak: `voices.json`, a munkamappában (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` mindkettőt megírja, és megáll. Indítsa el újra ugyanazt a parancsot, és csak az készül el újra, ami egy javításból következik.
   - A kijavított képet egymagában rajzolja újra. Kijavított hang, beszélő vagy mondat esetén az egész fejezetet újra felmondja.
   - Az Ön által kijavított hang vagy angol szöveg addig marad, amíg a képes forgatókönyvben meg nem változik az a lap vagy beállítás, amelyből származik.
   - Az a szereplő, amelynél `"keep": false` áll, nem kap sem rajzot, sem hangot. Akit a képes forgatókönyv nem nevez meg (`?`), azt a narrátor olvassa.
   - A `--min_shot` másodpercnél rövidebb beállítások a jelenetbeli szomszédaikkal közös képet kapnak.
   - **Sebesség**: 4 CPU-magon egy 110 szavas fejezet (egy 1 perces videó) 8 percet vett igénybe a képes forgatókönyvhöz, 2–3 percet az angol szövegekhez, 5 percet a hangokhoz (XTTS) és képenként 20–30 másodpercet ezzel: `dreamshaper-lcm`; `flux2-klein` mindegyikhez 1,5–4 percet igényel.
     Egy valódi fejezethez a GPU a jó megoldás.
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