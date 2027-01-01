<a id="ebook2videobook"></a>
# 📚 ebook2videobook (E2V)
> [!NOTE]
**Rani razvoj: ebook2videobook pretvara e-knjigu u film, pogledajte [Storyboard of the movie](#storyboard).**<br>
Polazi od [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, čiji su autori Drew Thomasson i suradnici (Apache 2.0),<br>
i dalje radi sve što radi ebook2audiobook: od e-knjige audioknjigu. Većina onoga što slijedi opisuje upravo to.<br>
Još nije na PyPI-ju ni na Docker Hubu: instalirajte ga iz ovog repozitorija i izgradite Docker sliku lokalno.

CPU/GPU pretvarač iz e-knjige u audioknjigu s poglavljima i metapodacima<br/>
uz napredne TTS pogone i još mnogo toga.<br/>
Podržava kloniranje glasa i 1696 jezika!
> [!IMPORTANT]
**Ovaj alat namijenjen je isključivo za upotrebu s e-knjigama bez DRM-a, legalno nabavljenima.** <br>
Autori nisu odgovorni ni za kakvu zlouporabu ovog softvera niti za eventualne pravne posljedice. <br>
Koristite ovaj alat odgovorno i u skladu sa svim primjenjivim zakonima.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Zahvaljujući podršci za programere ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Pokreni lokalno
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)Upute
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Pokretanje na daljinu
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Grafičko sučelje (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Kliknite za prikaz slika web GUI-ja</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demoi

**Demo novog zadanog glasa**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Više demoa</summary>

**ASMR glas** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Glas kišnog dana**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett glas**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Glas Davida Attenborougha** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Primjer**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Sadržaj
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
## Značajke
- 🔧 **Podržani TTS motori**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Pretvaranje više formata datoteka**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Tekstno polje** za izravno pretvaranje kratkog teksta u zvuk
- 🔍 **OCR skeniranje** za datoteke s tekstualnim stranicama u obliku slika
- 🔊 **Visokokvalitetno pretvaranje teksta u govor**, od gotovo stvarnog vremena do gotovo stvarnog glasa
- 🗣️ **Neobavezno kloniranje glasa** pomoću vlastite glasovne datoteke
- 🌐 **Podržava 1696 jezika** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Prikladno za ograničene resurse** — radi na **2 GB RAM-a / 1 GB VRAM-a (minimum)**
- 🎵 **Izlazni formati audioknjige**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Film e-knjige** (`mp4`), izrađen zajedno s audioknjigom: slike kadrova u sporom pokretu, ili pokrenute videomodelom s usnama prema glasu (GPU), glasovi, poglavlja i titlovi ([see below](#storyboard))
- 🧠 **Podržane SML oznake** — precizna kontrola prekida, pauza, promjene glasa i više ([see below](#sml-tags-available))
- 🧩 **Neobavezni prilagođeni model** pomoću vašeg vlastitog istreniranog modela (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Fino podešeni unaprijed postavljeni modeli** istrenirani od strane E2V tima<br/>
     <i>(Kontaktirajte nas ako trebate dodatne fino podešene modele ili ako želite podijeliti svoje na službenom popisu unaprijed postavljenih)</i>


<a id="hardware-requirements"></a>
##  Hardverski zahtjevi
- 2 GB RAM-a min., 8 GB preporučeno.
- 1 GB VRAM-a min., 4 GB preporučeno.
- Omogućena virtualizacija pri pokretanju na Windowsima (samo Docker).
- CPU, XPU (intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Moderni TTS pogoni vrlo su spori na CPU-u, pa koristite TTS niže kvalitete poput YourTTS, Tacotron2 itd.</i>

<a id="supported-languages"></a>
## Podržani jezici
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Podržani formati e-knjiga
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Najbolji rezultati**: `.epub` ili `.mobi` za automatsko otkrivanje poglavlja

<a id="output-and-process-formats"></a>
## Formati izlaza i obrade
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Format obrade može se promijeniti u lib/conf.py

## Dostupne SML oznake
- `[break]` — tišina (nasumični raspon **0.3–0.6 sec.**)
- `[pause]` — tišina (nasumični raspon **1.0–1.6 sec.**)
- `[pause:N]` — fiksna pauza (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — prebacuje sa zadanog glasa ili glasa odabranog u GUI/CLI. `[voice:none]...[/voice]` — ugrađeni glas modela, ako ga ima
- `[prompt]...[/prompt]` — tekst se ne čita, to je prompt slike filma i njezina pokreta. `[prompt:N]...[/prompt]` — isto, na zaslonu **N s**
- `[emotion:sadness]...[/emotion]` — Samo Zonos2 i Zonos3: emocija za odlomak (sreća, tuga, gađenje, strah, iznenađenje, ljutnja, drugo, neutralno; Zonos3 također mirno, zbunjeno) ili kombinacija poput `[emotion:sadness=0.7,neutral=0.3]`; ostali mehanizmi to zanemaruju

**Pogledajte naš drugi repozitorij posvećen automatskom dodavanju SML-a u vašu e-knjigu -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Prije nego što prijavite problem s instalacijom ili pogrešku, pažljivo pretražite karticu otvorenih i zatvorenih problema<br>
kako biste bili sigurni da vaš problem već ne postoji.**

>[!NOTE]
**Format EPUB nema nikakvu standardnu strukturu koja definira što je poglavlje, odlomak, predgovor itd.<br>
Stoga biste prvo trebali ručno ukloniti sav tekst koji ne želite pretvoriti u zvuk.**


<a id="instructions"></a>
### Upute
1. **Klonirajte repozitorij**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Instalirajte / Pokrenite ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Napomena za korisnike MacOS-a: homebrew se instalira radi instalacije programa koji nedostaju.</i>
     
   - **Pokretač za Mac**  
     Dvaput kliknite na `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     ili
     Dvaput kliknite `ebook2videobook.cmd`

     <i>Napomena za korisnike Windowsa: scoop se instalira radi instalacije programa koji nedostaju bez administratorskih ovlasti.</i>
   
1. **Otvorite web aplikaciju**: Kliknite na URL naveden u terminalu za pristup web aplikaciji i pretvaranje e-knjiga. `http://localhost:7860/`
2. **Za javnu poveznicu**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (svi operativni sustavi, samo nakon instalacije i s Pythonom iz mape python_env)

> [!IMPORTANT]
**Ako se skripta zaustavi i ponovno pokrene, morate osvježiti svoje Gradio GUI sučelje<br>
kako bi se web stranica ponovno povezala s novim utičnicom veze.**

<a id="pip-install"></a>
### Instalacija pomoću alata pip / pipx
Drugi način instalacije i pokretanja programa ebook2videobook, bez kloniranja repozitorija: pip instalira naredbu `ebook2videobook`<br>
(svi operativni sustavi, bilo koja verzija Pythona 3.8 ili novija). Klonirani repozitorij s gore navedenim skriptama za pokretanje i dalje funkcionira na isti način.

1. **Instalirajte naredbu** iz ovog repozitorija (još nije na PyPI-ju)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   ili s UV zrakama
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   ili sa sjemenkom
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Instalirajte / pokrenite ebook2videobook**, s istim opcijama kao i skripte za pokretanje:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Ako se naredba ne pronađe (mapa sa skriptama za pip nije u vašem PATHU): `python -m ebook2videobook`

- Prvim se pokretanjem aplikacija ebook2videobook kopira na `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` na sustavu Windows) i tamo se instalira<br>
  sa svojom skriptom za pokretanje, baš kao što bi to učinili `./ebook2videobook.command` ili `ebook2videobook.cmd`.
- Ako želite upotrebljavati drugu mapu, postavite `E2V_HOME` prije prvog pokretanja i zadržite tu postavku za sljedeća pokretanja<br>
  (tj. `export E2V_HOME=/data/ebook2videobook` na sustavu Linux/MacOS, `setx E2V_HOME D:\ebook2videobook`, a zatim novi terminal na sustavu Windows).<br>
  Neka putanja bude kratka: najviše 98 znakova na sustavima Linux/MacOS, 179 na sustavu Windows, pogledajte [Common Issues](#common-issues).
- Ta je mapa uobičajena mapa aplikacije ebook2videobook: `./ebook2videobook.command` (`./e2v.sh`) i `ebook2videobook.cmd` (`e2v.cmd`) također funkcioniraju u njoj.
- Ako se u toj mapi već nalazi klonirana ili preuzeta knjiga u formatu ebook2videobook, pokreće se u postojećem obliku i pip je nikada ne mijenja.
- Relativne putanje dodijeljene stavkama `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` i `--output_dir`<br>
  čitaju se iz mape u koju unesete naredbu.
- Nema potrebe za deaktiviranjem vašeg venv ili conda env okruženja: ebook2videobook uvijek se pokreće u vlastitom `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (po želji s `--docker_mode compose` ili `--docker_mode podman`)<br>
  izrađuje sliku iz te mape. Pokrenite naredbe `docker run` / `docker compose` koje ispisuje i iz te mape:<br>
  njihovi `./ebooks`, `./audiobooks`... montiranja i datoteke za sastavljanje odnose se na to. Slika ima iste opcije,<br>
  s putanjama unutar spremnika (`/app/...`), pogledajte [Docker](#docker).
- **Novost**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` ili `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Prilikom sljedećeg pokretanja ažurirat će se datoteke aplikacije i zadržat će se `python_env`, modeli, glasovi, audio knjige i sve što ste dodali u mapu.
- **Deinstalacija**: `pip uninstall`, `pipx uninstall` ili `uv tool uninstall` sami uklanjaju samo naredbu:<br>
  Mapa i njezini gigabajti modela ostaju. Prvo deinstalirajte ebook2videobook samom naredbom:
  1. Premjestite svoje audio knjige iz podmape `audiobooks` mape: sve u mapi bit će izbrisano.
  2. `ebook2videobook --uninstall`<br>
     Pokreće deinstalacijski program mape, koji od vas traži da potvrdite, a zatim uklanja prečace i programe koje je instalirao<br>
     (navedeno u `.installed`) i sadržaj mape, a zatim briše mapu.
  3. Pokrenite naredbu koju je posljednju ispisao kako biste uklonili sam program `ebook2videobook`, a to ovisi o tome kako ste ga instalirali:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` ili `pip uninstall ebook2videobook`.
  4. Ako ste izradili Dockerove slike: `docker rmi ebook2videobook:<tag>` i `docker volume rm e2v_venvs`<br>
     (s Podmanom: `podman rmi localhost/ebook2videobook:<tag>` i `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Osnovna upotreba
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (svi operativni sustavi)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Putanja do vaše datoteke e-knjige
  - **[--voice]**: Putanja datoteke za kloniranje glasa (neobavezno)
  - **[--language]**: Kod jezika u ISO-639-3 (npr.: ita za talijanski, eng za engleski, deu za njemački...).<br>
    Zadani jezik je eng, a --language je neobavezan za zadani jezik postavljen u ./lib/lang.py.<br>
    Podržani su i dvoslovni ISO-639-1 kodovi.


<a id="example-of-custom-model-zip-upload"></a>
###  Primjer prijenosa prilagođenog modela u zipu
  (mora biti .zip datoteka koja sadrži obavezne datoteke modela. Primjer za XTTSv2: config.json, model.pth, vocab.json i ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Napomena: ref.wav vašeg prilagođenog modela uvijek je glas odabran za pretvorbu</i>
     
- **<custom_model_path>**: Putanja do datoteke `model_name.zip`,
      koja mora sadržavati (ovisno o TTS pogonu) sve obavezne datoteke<br>
      (vidi ./lib/models.py).

<a id="storyboard"></a>
### Storyboard filma
Od e-knjige do filma: LLM čita cijelu e-knjigu i piše
   1. **njezine dijaloge**: tko izgovara svaku repliku i koje točno riječi. Replike su tamo gdje e-knjiga ima navodnike ili crtice, na bilo kojem jeziku, pa i u prijevodu; čitač iz [E2A-SML](https://github.com/DrewThomasson/E2A-SML) pronalazi tko ih izgovara.
      Sve ostalo je pripovijedanje (glas izvan kadra).
      LLM ne čita sve jezike jednako dobro: dobit ćete obavijest kad za trećinu replika ili više ne pronađe nikoga. Ne može prepoznati kad je ime pogrešno, pogledajte nekoliko njih.
   2. **njezine likove**, svaki na svojem listu: imena, uloga, spol, dob, izgled, osobnost, glas i koji od njih priča priču, ako neki to čini.
      Počinje od onih koji govore. Tko nikad ne govori, na popisu je kad ga knjiga često imenuje ili prikazuje više od jednom. Imena ostalih navode se kad je popis gotov: slika ih i dalje može prikazati, bez lista i bez portreta.
      Dob je ona koju knjiga navodi, inače najvjerojatnija prema onome što govori: dječak u školi, majka odraslih kćeri. Glas i portret biraju se prema njoj: ispravite je na listu kad je pogrešna.
   3. **njezin nacrt**: scene, svaku s onim što se u njoj događa, njezinim mjestom i kako izgleda, vremenom, ugođajem, tko je ondje i kako se igra:
      gdje je tko, što radi. Dug razgovor na jednom mjestu dijeli se na scene od oko 4 minute, film prelazi iz jedne u drugu bez prekida.
      Recite koliko minuta film traje: ono što priča najmanje treba izostavlja se, druge se scene skraćuju, kao što producent čini s romanom.
      Ono što ostaje riječi su e-knjige, ništa se ne piše iznova. Prema zadanim postavkama ostaje cijela e-knjiga.
   4. **njezin scenarij**: kadrove svake scene koja ostaje: tko se vidi, izrez i što vidimo dok se čuju riječi. Kadar traje oko 6 sekundi, do 10 osim ako je jedna rečenica dulja.
      Tekst se reže ondje gdje završava glas, rečenica ili odlomak, nikad ga ne reže LLM. Tko govori dolazi iz dijaloga: svaki kadar ima najviše jednog govornika i vlastiti zvuk.

**Vrsta e-knjige** govori kako se čita: popis pokraj **Storyboard** ili `--ebook_type`. Priručnik nema likova, roman nema koraka koje treba slijediti.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Esej i tehnička e-knjiga nemaju govornih replika, ni kad nekoga citiraju. Lik i dalje možete dodati pomoću ✚. Njihove slike ne prikazuju ništa za čitanje: model slika ne napiše ispravno nijednu riječ, broj ni formulu.
Vrsta vrijedi za cijelu e-knjigu, a ne za poglavlje: njezini likovi i mjesta svugdje su isti. Popis pamti vaš odabir za sljedeću e-knjigu. S drugom vrstom e-knjiga se čita ponovno, ostaje samo ono što je zaključano; u eseju ili tehničkoj e-knjizi prijašnji se likovi izostavljaju iz filma, a vraćaju se s vrstom koja ih ima.
Projekt nastao prije nego što su postojale vrste jest roman, ne čita se ponovno.

Zatim, bez LLM-a, svaki lik koji govori dobiva **glas** iz `voices/` svoje dobi i spola, samo za vlastite riječi: `said Alice` ostaje glasu izvan kadra, koji ima glas audioknjige.
Lik koji priča priču i glas izvan kadra ista su osoba: dobiva glas svoje dobi i spola ako niste zadali nijedan.
Rade svi TTS pogoni, a najbolji rezultat daju oni koji kloniraju glas.

Zatim model slika crta **njezine slike**, na ovom računalu: jednu za svaki lik i mjesto, a iz njih jednu za svaki kadar, tako da lice, odjeća i soba ostanu isti od kadra do kadra, viđeni onoliko izbliza koliko kaže izrez.
LLM na engleskom piše ono što čita model slika.

Naposljetku se zajedno s audioknjigom izrađuje **film**, `<audiobook name>.movie.mp4` pokraj nje: slika svakog kadra dok se čitaju njegove riječi, sa sporim zumom ili panoramom, zvuk, poglavlja i titlovi, koji su i u `<audiobook name>.movie.vtt`.
Ne treba mu GPU.

S GPU-om od 12 GB ili više videomodel može **pokrenuti kadrove**, svaki iz njegove slike: lik kojeg se vidi kako govori izgovara svoje riječi, s usnama prema svojem glasu, miran dok pripovjedač nastavlja (`said Alice`), a ostali se kadrovi miču onako kako je LLM napisao: gesta, lišće, svjetlo.

Kako se koristi:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     Dok je **Storyboard** označen, možete odabrati samo izlazni format s videom: `mp4`, `mov` ili `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Stil je igrani film, 3D animacija, crtani film, bilo koji drugi s popisa, ili vaše vlastite riječi na engleskom. Automatski: LLM bira onaj koji odgovara knjizi.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, model slika i veličina isti su za sva: LLM čita cijelu e-knjigu, lik crta jedan model, a film ima jednu veličinu.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Duljina je procjena, 13 slova u sekundi i sekunda tišine između dvaju kadrova: spor glas daje dulji film.
     Ispadaju cijele rečenice, nikad njihov dio, i ništa se ne piše na njihovo mjesto: pročitajte što je ostalo od važne scene, mali LLM može izostaviti nešto o čemu govori kasnija rečenica.
     Ono što je izostavljeno ne čita se, ne crta i nije u audioknjizi, ali ostaje u datoteci projekta: vratite ga kad god želite, 🡆 tada radi samo ono što nedostaje.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ dodaje lik, a 🗑 ga briše. Drugo ga čitanje može ponovno pronaći: umjesto toga uklonite oznaku **In the movie** da ga izostavite zauvijek.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     I dalje ih možete ispravljati. Da se neki pročita ponovno, 🗑 pa ⇄.
     Ispustite **svoju sliku lika** na njegov list i imat će taj izgled u cijelom filmu: pogledajte **Vaše slike** u nastavku.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **Mjesto** scene jest ono gdje se događa, poput filmske scenografije. Sve scene s istim mjestom dijele njegov izgled i njegovu sliku: ispravak, ili vaša vlastita slika mjesta, mijenja ih sve.
     Odaberite drugo mjesto ili upišite novo da premjestite samo ovu scenu.
     **How it is played** ono je što tražite od glumaca: napišite to na svoj način, zatim ⇄ uz scenu iz toga ponovno izrađuje njezine kadrove.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Tekst e-knjige može biti **prompt** umjesto replike: odaberite 🎬 **Prompt** kao glas njegova kadra. Njegov je tekst tada ono što slika prikazuje i kako se miče, onoliko sekundi koliko odaberete, i nitko ga ne čita.
     U samoj e-knjizi, ili u njezinim poglavljima u sučelju, `[prompt]...[/prompt]` oko teksta čini isto, pa i oko teksta koji dodate: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM ga samo prevodi na engleski.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Audioknjiga ima iste tišine, a titlovi ondje nemaju ništa.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Lik ili mjesto ima po jednu sliku za svaki stil u kojem se vidi, s istim izgledom i istim riječima. Vaše vlastite slike ostaju kakve jesu u svakom stilu.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Kad je film gotov, ✎ ima oboje za kadar te rečenice: ✔ ih zadržava, ⇄ ponovno izrađuje taj kadar.
     ✔ bez promjene daje novi pokušaj.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Sve je kao što je bilo za cijelo poglavlje: njegovi glasovi, postavke TTS pogona u trenutku pretvorbe, što god glavna stranica sada imala, i njegov stil.
     Slika se ne crta ponovno.
   - **Način bez sučelja**: isti su listovi u datoteci projekta, `<ebook name>.story.json`
     Opcija `--story` treba `--output_format` s videom: `mp4` (zadano), `mov` ili `webm`.
     1. Napišite tko izgovara svaku repliku i ondje stanite:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        U `"dialogue"` ispravite `"speaker"` replike: lik, novo ime, `"?"` za nekoga bez imena, ili prazno za pripovjedača. Dodajte `"locked": true` da ostane kad se e-knjiga ponovno čita.
        Ostavite njezin `"chapter"` i njezine `"spans"`, koji govore gdje je u tekstu. Kad već postoje scene, govornik ispravljen u kadru mijenja i svoju repliku, i obrnuto.
        Zatim napišite likove:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Uredite datoteku: `"locked": true` zadržava lik kakav jest, `"keep": false` ga izostavlja, `"narrator": true` je onaj koji priča priču (nijedan: glas izvan kadra).
        Obavezan je samo `"name"`, pa datoteku možete i sami napisati prije prvog pokretanja.
     3. Napišite scene i ono što film od njih ima, i ondje stanite. `--movie_length` je koliko minuta otprilike traje, `0` ili ništa cijela e-knjiga:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Svaka scena ima svoj `"outline"`: `keep`, `shorten` ili `leave_out`, i svoj `"weight"`, ono što priča bez nje gubi: `main`, `useful` ili `extra`.
        Druga duljina ponovno izrađuje nacrt, ista ga ostavlja kako ste ga ispravili.
        `"outline_locked": true` zadržava vaš odabir kolika god bila duljina. U sceni koju treba skratiti `"keep": false` izostavlja kadar. Ako nema nijednog, bira ih LLM.
        `"movie_length"` u datoteci isto je što i opcija.
     4. Napišite kadrove i ondje stanite. Već pročitani tekst ne čita se ponovno. Scenarij se zapisuje i za čitanje, pokraj datoteke projekta: `<ebook name>.fountain`.
        Ispravak ide u datoteku projekta, ne ondje:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Uredite scene: `"locked": true` zadržava scenu kakva jest. Tekst kadra je u njegovim `"sentences"`, jedna po retku: premjestite redak u kadar prije ili poslije da promijenite gdje počinje, kopirajte kadar i raspodijelite njegove retke da ga podijelite na dva.
        `"kind"` je `narration`, `speech`, `thought` ili `prompt`, `"speaker"` lik ili `"?"` za nekog drugog, `"spoken"` samo riječi koje taj lik izgovara, bez `said Alice` pripovjedača (prazno: cijeli tekst).
        `prompt` nitko ne čita, njegov je tekst ono što slika prikazuje, tijekom njegovih `"seconds"` (1 do 60, bez njih 4 do 8 prema duljini teksta).
     6. Odaberite glasove i ondje stanite:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Uredite `"voices"`: `"file"` je glas iz `voices/` (`eng/child/female/DaisyStudious.wav`), zvučna datoteka pokraj datoteke projekta ili putanja do bilo koje druge, očišćena kao ona iz `--voice`.
        Prazno: čita glas izvan kadra, stavka s imenom `""`. `"locked": true` ga zadržava kad se promijeni dob ili spol lika.
        `"narrate_speeches": false` izostavlja ono što glas izvan kadra govori unutar replike (`said Alice`): ondje se čuju samo riječi likova.
        `"narrate": false` izostavlja cijelo pripovijedanje.
     8. Nacrtajte likove i mjesta (`--story_step looks`), zatim kadrove (`--story_step images`). `--image_style` bira stil:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` nekim poglavljima daje nešto drugo: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Brojevi su `"chapter"` scena, a vrijednosti one od `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` i `--ambience_volume`.
        Čega ondje nema, kao u filmu je.
        Lik ili mjesto ima svoju sliku u tim stilovima u svojem `"styled"`.
     9. Slike su pokraj datoteke projekta, u `<ebook name>.story_pictures/`. Svaki lik, mjesto i kadar ima svoj `"picture"`:
        `"text"` je ono što model slika od njega čita (kadru se dodaju stil, izgledi, mjesto i `"light"` scene), `"seed"` drugi broj za drugu sliku, `"file"` može biti vaša vlastita slika, `"locked": true` zadržava onu koju ima.
        Ponovno se crta samo ono što ispravak mijenja: novi izgled Alice i kadrovi u kojima se vidi.
        Da svoju sliku lika ili mjesta zadate prije toga, dovoljna je putanja: `"picture": "alice.jpg"`, pokraj datoteke projekta.
     10. Pokrenite ponovno bez `--story_step` za audioknjigu i njezin film, ili za sve korake odjednom. `--movie_size` je `480p`, `720p`, `1080p` ili `none` samo za audioknjigu, `--image_model none` izostavlja slike, a time i film:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` pokreće kadrove u kojima se vidi lik koji govori, `all` i ostale. Svaki kadar ima svoj `"motion"`:
         `"mode"` je `auto`, `speaks`, `moves` ili `still`, `"text"` što se miče, na engleskom (prazno: piše LLM), `"seed"` drugi broj za novi pokušaj.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Navedite je i uz `--story_step images`, da pročitate i ispravite te tekstove prije filma. Ponovno se izrađuje samo ono što se promijenilo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` stavlja glazbu ispod glasova, `ambience` zvukove mjesta, `all` oboje. Navedite je uz `--story_step sounds` da se napišu i izrade, pa se ondje stane.
         Svaka scena ima svoju `"music"` i svoj `"ambience"`: `"text"` je ono što čita model zvuka, na engleskom, `"seed"` drugi broj za drugu verziju, `"file"` može biti vaša vlastita datoteka, `"on": false`, ili samo `"music": false`, izostavlja je.
         `"music_style"`, `"music_volume"` i `"ambience_volume"` (u postocima) vrijede za cijeli film, kao i `--music_style`, `--music_volume` i `--ambience_volume`, `"chapter_options"` poglavlju daje druge: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: preuzima se pri prvoj uporabi (2,7 GB za najmanji), a pokreće ga llama.cpp na vašem GPU-u, ili sporo na CPU-u. `--llm_model` bira drugi, pa i bilo koju `.gguf` datoteku.
     Na Macu s Intelovim CPU-om llama.cpp nema paket: prvi se put prevodi, 5 do 30 minuta, pomoću `cmake` koji instalira e2v i prevoditelja sustava macOS (`xcode-select --install`).
     LLM je na tim računalima spor, osobito s 8 GB RAM-a: poslužitelj mu može biti drugo računalo, pogledajte u nastavku.
   - **Vaše slike** likova i mjesta, JPEG, PNG ili WebP: LLM pogleda svaku i napiše što vidi, i te su riječi, a ne one s lista, u promptu svakog kadra s tim likom ili tim mjestom.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` preuzima lice i kosu s vaše slike lika, a za odjeću i mjesta ima samo riječi.
     Najbolje radi jedno lice koje gleda u kameru, ne predaleko. Da bi vidio, LLM treba još jednu datoteku, koja se preuzima prvi put (0,7 GB za najmanji). Vaša vlastita `.gguf` datoteka treba pokraj sebe svoju `mmproj` datoteku, a vaš vlastiti poslužitelj model koji čita slike: bez toga se koriste riječi s lista i dobit ćete obavijest.
   - **Vaš vlastiti LLM poslužitelj** (Ollama, LM Studio, vLLM, API u oblaku...): `--llm_url`, i za web-sučelje. Tekst e-knjige i vaše slike likova i mjesta šalju se tom poslužitelju.
     Koristi se njegov prvi model, `--llm_model` bira drugi. API ključ ide samo u okolinu, nikad u naredbeni redak ni u sučelje: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Model slika**: `--image_model`, preuzima se pri prvoj uporabi. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) za GPU od 12 GB ili više zadržava lica, odjeću i mjesta.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) za manji GPU ili CPU jednostavniji je.
     Zadržava lice i kosu svakog lika, s portreta koji je nacrtao ili s vaše slike, pomoću [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (dodatnih 2,6 GB): crtajte portret ponovno dok vam se ne svidi, svi ga kadrovi slijede.
     Odjeća i mjesta slijede samo opisani izgled, a tako i dvije osobe viđene izdaleka te tri ili više njih u kadru: lica bi im se pomiješala.
     Smijeh ili krik blaži je uz zadržano lice. Na CPU-u s 4 jezgre slika s njim traje oko 30 sekundi, a 1,5 do 4 minute s `flux2-klein`: za cijeli roman koristite GPU.
   - **Film**: `--movie_size`, zadano 720p. Na CPU-u s 4 jezgre izrađuje se oko 6 puta brže nego što traje, `1080p` upola sporije. Sat ima oko 0,5 GB, i još toliko u mapi pretvorbe, da se rečenica ispravi bez ponovne izrade svega.
     Jednobojni rub oko slikarskog djela odsijeca se. Slike su široke oko 1024 piksela: `1080p` je film glađi, a ne oštriji. Kadrovi scene kraći od 2 sekunde dijele sliku.
   - **Pokret**: `--movie_motion`, zadano nikakav. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB za preuzimanje) za likove koji govore, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) za ostale kadrove, na GPU-u od 12 GB ili više, i 32 GB RAM-a: glasove i tekstove čitaju modelom od 18 GB, koji odlazi na disk kad ponestane memorije.
     Na CPU-u radi, ali traje oko sat vremena po sekundi filma.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Replika za model traje najmanje 4,7 sekundi, čak i jedna jedina riječ. Kadar koji se ne može izraditi zadržava spori zum, film se zbog toga nikad ne zaustavlja.
     Najbolje govori s jednom osobom na slici: s dvije i druga može micati usnama, za takav kadar odaberite `still` ili `moves`.
   - **Zvuk**: `--movie_sound`, zadano nikakav. Glazba dolazi iz modela međuigara (`--interlude_model`), prema ugođaju scene: scene poglavlja s istim ugođajem dijele jednu.
     Ambijent dolazi iz [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB za preuzimanje), prema mjestu i vremenu. Oboje se stiša prije nego što netko progovori i poslije se vraća, te ustupa mjesto međuigri.
     U dugoj sceni glazba se povremeno odmara. Na CPU-u s 4 jezgre računajte oko 2 minute za svaku od njih, ista se izrađuje samo jednom.
     Ima ih samo film, audioknjiga ostaje kakva jest. Nalaze se u `<ebook name>.story_sounds/`. Zvuk koji se ne može izraditi izostavlja se, film se zbog toga nikad ne zaustavlja.

### Detaljan vodič s popisom svih dostupnih parametara
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (svi operativni sustavi)
     ```bash
     ebook2videobook --help
     ```
   - **Ili za sve OS-ove**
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

NAPOMENA: u gradio/gui načinu rada, za otkazivanje pretvaranja u tijeku jednostavno kliknite na [X] na komponenti za učitavanje e-knjige.
SAVJET: ako je potrebna malo dulja pauza, dodajte '[pause:3]' za 3 sek. itd.

<a id="docker"></a>
### Docker
1. **Klonirajte repozitorij**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Izgradite kontejner**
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
4. **Pokrenite kontejner:**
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
- NAPOMENA: MPS nije dostupan u Dockeru pa se mora koristiti CPU
- NAPOMENA: navedena jedinica `e2v_venvs` zadržava mehanizme za pretvaranje teksta u govor instalirane u vlastitom virtualnom okruženju (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS itd.)
  između pokretanja kontejnera, pa se ne instaliraju iznova svaki put. Za njihovo resetiranje: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Alati
Samostalni alati koji se pokreću vlastitim Pythonom e2v (`python_env`, stvoren pri prvom pokretanju e2v).

<a id="preload-models"></a>
### Prethodno preuzimanje modela za izvanmrežne instalacije: `tools/preload_models.py`
Preuzima svaki model koji e2v koristi (TTS pogone i njihove fino podešene verzije, pretvorbu glasa, stanza, pyannote, demucs,
izolator glasa, glazbene međuigre, LLM, model slika i videomodele storyboarda, argos-translate pakete, tesseract podatke, jieba i glasove) u jednu mapu uređenu
točno kao `./models`, npr. na USB stick. Na izvanmrežnom računalu kopirajte tu mapu u `./models` od e2v,
a mapu `voices` zapisanu pokraj nje u `./voices` od e2v.
Svaki dovršeni posao bilježi se u `<models_dir>/.e2a_downloads.json`: ponovno pokretanje preskače dovršeno i iznova pokreće
prekinuto (ctrl-c, rušenje, isključen stick) nakon uklanjanja njegovih djelomičnih datoteka.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` ispisuje poslove i njihovo stanje (dovršeno, prekinuto, na čekanju) bez preuzimanja ičega.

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
### Prevođenje e-knjiga izvan e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Prevodi EPUB/AZW3 datoteke, cijelu mapu (`-r` za njezine podmape) ili popis putanja (`@list.txt`)
u prevedene e-knjige, izvanmrežno, pomoću calibre dodatka Argos Translate isporučenog u
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Neovisno o pretvorbi u audioknjigu: zapisuje samo e-knjige.
Zahtijeva calibre (koji e2v već traži) i radi na `python_env` i argos-translate paketima iz e2v:
jezični par koji e2v već koristi ne preuzima se ponovno, onaj koji nedostaje preuzima se pri prvoj upotrebi.
Dodatak se pri prvoj upotrebi instalira u vlastiti calibre profil e2v (`./run`), vaš calibre ostaje netaknut.
`--to fra,ara,spa` prevodi na više jezika odjednom, jedna e-knjiga po jeziku, a `--to all` na svaki
jezik dostupan iz izvora (`--from`, inače vlastiti jezik svake knjige; uz `--no_download` samo instalirani jezični parovi).
`--list --from eng` ispisuje jezike na koje se prevodi s engleskog (instalirane, dostupne za preuzimanje ili preko engleskog za
drugi izvorni jezik).
Ostali formati koje čita calibreov `ebook-convert` (PDF, DOCX, MOBI, TXT, ...) jednom se pretvaraju u EPUB, prije
prvog jezika, i prevode kao EPUB: `--from` je potreban kada ne navode jezik, što je kod PDF-a i TXT-a često.
Bez `-o` ili `--output_dir` svaki se prijevod sprema pokraj svoje knjige kao `<name>.<lang>.<ext>`,
a knjiga čiji prijevod već postoji preskače se (`--overwrite` za ponovno prevođenje).
Pokretači u mapi `tools/` pokreću `tools/translate_ebook/translate_ebook.py` s `python_env`, ništa ne treba aktivirati,
iz bilo koje mape (relativne putanje uzimaju se od mjesta pokretanja):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Ili izravno s Pythonom iz `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Ako se pokrene bilo kojim drugim Pythonom,
     skripta se sama ponovno pokreće s onim iz `python_env`.
   - **Docker**: pokrenite ga unutar e2v kontejnera, npr. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     s putanjama kako ih vidi kontejner.
   - **Brzina**: argostranslate radi na vlastitim zadanim postavkama (CTranslate2 bira niti i najbrži tip izračuna,
     int8 na CPU-u), a ne na jednoj niti e2v u float32. Postavite `ARGOS_INTRA_THREADS` ili `ARGOS_COMPUTE_TYPE` da ih nadjačate.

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
### Provjerite ima li u audio knjizi halucinacija: `tools/check_audiobook_hallucinations.py`
Navodi rečenice dovršene e2v audioknjige koje ne izgovaraju svoj tekst: brbljanje, riječ ili fraza izgovorena dvaput
ili preskočene, mrmlja prije ili poslije teksta, rečenica je preduga ili prekratka za tekst (XTTS i ostali
autoregresivni mehanizmi to rade s vremena na vrijeme). Samo izvješće: audio knjiga se ne mijenja, vi odlučujete što ćete ponoviti.
Čita `.vtt` e2v zapisa pored svake audio knjige (jedna oznaka po rečenici), transkribira svaku rečenicu s
`facebook/mms-1b-all` (1162 jezika, oko 4 GB, preuzima se u `./models/tts` prilikom prve uporabe) i uspoređuje
slova oba teksta, romanizirana, tako da funkcionira bilo koje pismo. Ograničenja proizlaze iz same knjige (medijani svih njezinih
rečenice), imena ili težak tekst povećavaju ih za cijelu knjigu, dok se halucinacija ističe.
Rečenice kraće od 10 slova i one koje još uvijek sadrže znamenke prolaze samo provjeru duljine, kao i one na jezicima koje MMS ne prepoznaje.
Prepoznata je riječ koja nedostaje, a sastoji se od 5 ili više slova (svih 19 u rečenicama XTTS-a pročitanim s izostavljenom riječi), jednom u kratkom vremenskom razdoblju
zvuka oko njega potvrđuje da ga nema: prepoznavač izostavlja riječ na početku ili na kraju duže rečenice
koju čuje samostalno. Riječ od 3 ili 4 slova koja nedostaje uglavnom nije: program za prepoznavanje izostavlja kratke riječi čak i u kvalitetnom audiosnimku.
Svaka označena rečenica ispisuje se čim se pronađe, a sve se one ponovno navode u tablici na kraju, prema svom bloku i
brojevi rečenica kako ih e2v numerira (od 0). Svaka rečenica sa svojim problemom, svojim tekstom, onim što je umjesto toga čuto i
njegove mjere spremaju se u `<audiobook>.hallucinations.json`. Dok se izvodi, rečenica se ocjenjuje na temelju prethodnih rečenica
to, tablica za cijelu knjigu: rečenica koja je otisnuta ranije može se izbrisati na kraju, tako kaže redak ispod tablice. Brojevi dolaze iz `.vtt` (e2v imenuje svaki znak `block <n> sentence <n>`); u audioknjizi izrađenoj ranije,
blokovi se broje prema poglavljima, pri čemu se ne računa blok koji je izostavljen iz konverzije.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Mapa provjerava svaku audio knjigu u njoj koja ima svoj `.vtt` (sve dijelove podijeljene audio knjige).
   - `--language` je potreban za prevedenu knjigu: njezina jezična oznaka označava jezik e-knjige.
   - **Uređaj**: `--device` preuzima nazive e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` ili `jetson` (pola preciznosti na
     grafičke procesore, ali MPS). Prema zadanim postavkama to je ona za koju je instaliran e2v, a CPU kada se ona ne može upotrebljavati.
   - **Brzina**: Za 7,6 minuta audiozapisa trebalo je 2,3 – 5,4 minute na 4 jezgre procesora, a za cijelu knjigu potreban je grafički procesor.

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
### Pretvaranje poglavlja storyboarda u video: `tools/chapter2video/chapter2video.py` (prototip)
Izrađuje film jednog poglavlja: [storyboard](#storyboard), bez pretvaranja cijele e-knjige, da na njemu isprobate glasove i slike: jedan glas po liku, jedna slika po kadru sa sporim zumom ili panoramom, titlovi koji se mogu isključiti.
Čita `<ebook name>.story.json`, ispravljen ili ne: odande dolazi tko govori, kadrovi i što prikazuju.
Modeli i paketi preuzimaju se pri prvoj uporabi.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Slaže se kao film cijele e-knjige, svaka se slika mijenja kad počne njezin kadar.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - Odjednom: ako umjesto storyboarda dobije e-knjigu, najprije daje e2v-u da napiše storyboard (čita se cijela e-knjiga).
   - Da ispravite govornika, kadar ili izgled, uredite storyboard u web-sučelju ili ručno, pa i ono što čita model slika (`"picture"`).
     Glasovi su u `voices.json`, u radnoj mapi (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` zapisuje oboje i staje. Pokrenite istu naredbu ponovno i iznova se radi samo ono što slijedi iz ispravka.
   - Ispravljena slika ponovno se crta sama. Zbog ispravljenog glasa, govornika ili rečenice cijelo se poglavlje ponovno izgovara.
   - Glas ili engleski tekst koji ste ispravili ostaje dok se u storyboardu ne promijeni list ili kadar iz kojeg potječe.
   - Lik s `"keep": false` ne crta se i ne dobiva glas. Nekoga koga storyboard ne imenuje (`?`) čita pripovjedač.
   - Kadrovi kraći od `--min_shot` s dijele sliku sa susjednim kadrovima u sceni.
   - **Brzina**: na 4 jezgre CPU-a poglavlje od 110 riječi (video od 1 minute) trajalo je 8 minuta za storyboard, 2 do 3 za engleske tekstove, 5 za glasove (XTTS) i 20 do 30 sekundi po slici s `dreamshaper-lcm`; `flux2-klein` treba 1,5 do 4 minute za svaku.
     Za pravo poglavlje pravi je put GPU.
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
## Klonirani glasovi
Možete prenijeti bilo koji glasovni zvuk u bilo kojem od podržanih audio formata, idealno trajanje je oko 1 do 5 milijuna.
Nije važno ima li snimka bučnu pozadinu ili se nad njom reproducira glazba — E2V će očistiti glas za vas.
Pozadinu prema zadanim postavkama uklanja demucs (htdemucs) ili [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
na audio.cpp s `default_voice_separation_engine = 'voice_isolator'` u `lib/conf.py` (demucs preuzima ako se ne može pokrenuti).

Ugrađeni popis kloniranih glasova uglavnom je na engleskom jeziku. Ako želite da glasovi na drugim jezicima budu službeno
dodano na popis, obratite nam se i dodat ćemo ih nakon pregleda.

<a id="fine-tuned-tts-models"></a>
## Fino podešeni (fine-tuned) TTS modeli
<a id="fine-tune-your-own-tts-model"></a>
#### Fino ugađanje vlastitog TTS modela

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Uklanjanje šuma iz podataka za treniranje

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Zbirka fino podešenih TTS modela

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Za prilagođeni XTTSv2 model obavezan je referentni audioisječak glasa:

## Vaša vlastita prilagodba Ebook2Videobook
Slobodni ste mijenjati libs/conf.py kako biste dodali ili uklonili željene postavke. Ako to planirate, jednostavno napravite
kopiju izvornog conf.py kako biste pri svakom ažuriranju ebook2videobook mogli sigurnosno pohraniti svoj izmijenjeni conf.py i vratiti
izvorni. Isti postupak morate planirati i za models.py. Ako želite od svog vlastitog prilagođenog modela
napraviti službeni fino podešeni ebook2videobook model, kontaktirajte nas i dodat ćemo ga na popis unaprijed postavljenih.

<a id="reverting-to-older-versions"></a>
## Vraćanje na starije verzije
Izdanja se mogu pronaći -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Česti problemi:
- Moj NVIDIA/ROCm/XPU/MPS GPU nije otkriven?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU je spor (bolje na serverskom SMP CPU-u) dok GPU može imati gotovo pretvaranje u stvarnom vremenu.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Međutim, nema zero-shot kloniranje glasa, a glasovi su Siri kvalitete, ali je puno brži na CPU-u).
- „Imam problema s ovisnostima“ - Jednostavno koristite Docker, potpuno je samostalan i ima headless način,
   dodajte parametar `--help` na kraj naredbe docker run za više informacija.
- „Imam problem s odrezanim zvukom!“ - MOLIMO OTVORITE ISSUE O TOME,
   ne govorimo svaki jezik i trebamo savjete korisnika kako bismo fino podesili logiku dijeljenja rečenica.😊
- „Put ove mape ebook2videobook predugačak je” ili se Piper zaustavlja s porukom `Error processing file '.../phontab'`?
   Piper čita svoje podatke za espeak-ng iz `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` u sustavu Windows) i ne može se otvoriti nakon 159 bajtova (229 u sustavu Windows),<br>
   stoga sam put do mape mora imati najviše 98 znakova na sustavima Linux/MacOS, odnosno 179 na sustavu Windows (znak koji nije ASCII računa se kao 2 – 4 znaka).<br>
   Skripte za pokretanje provjeravaju ga pri svakom pokretanju, prije instalacije bilo čega, i zaustavljaju se u dužoj mapi, a također i u instaliranoj mapi.<br>
   Premjestite mapu na kraću putanju, a njezini `python_env` i modeli premjestit će se zajedno s njom (pip / pipx / Nix: zatim postavite `E2V_HOME` na njezinu novu putanju).

## ***** PLAN RAZVOJA *****
- Sve značajke otvorene za javne doprinose ⭐
- Bilo kakva pomoć od ljudi koji govore neki od podržanih jezika kako bi nam pomogli poboljšati modele ⭐
- [x] Pregled blokova/poglavlja prije početka pretvaranja
- [x] Uređivanje po pretvorenoj rečenici za kiruršku izmjenu teksta
- [x] Generiranje glazbenih uvoda, interludija i završetaka; uređivanje interludija i završetaka
- [x] Integracija SML oznaka za glas, pauzu, prekid i druge promjene
- [x] Informacije o parametrima -h -help na različitim jezicima
- [x] OCR skeniranje za PDF / JPG / BMP / PNG / TIFF
- [x] Mapa bilježnica [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Učiniti da dijeljenje kineskog teksta ne razdvaja riječi i poboljšati vremensko usklađivanje pauza [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Datoteka Docker
- [x] Docker Compose
- [x] Podman Compose
- [x] Kaggle bilježnica
- [x] Google Colab bilježnica
- [x] Integracija s Audiobookshelf
- [x] Opcija prijevoda e-knjige
- [x] Izbori izlaznog formata
- [x] Pretvaranje s višeprocesnom obradom
- [x] Skupno pretvaranje mape e-knjiga
- [x] Otkrivanje GPU uređaja
- [x] Denoizirati bilo koji pozadinski referentni zvuk za prijenos glasovnog kloniranja
- [x] Prijenos prilagođenog precizno podešenog modela

#### Korisnički zahtjevi
- [ ] Dodati jezični model europskog portugalskog barem za xttsv2, fairseq, vits, piper (pomoć dobrodošla)
- [ ] Dodati jezični model sindhi barem za xttsv2, fairseq, vits, piper (pomoć dobrodošla)

#### TTS motori
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Govor riba / Zvuk riba (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), težine CC BY-NC 4.0 (samo za nekomercijalnu upotrebu)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Brbljavac (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Indeks-tts / Indeks TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Konfucije4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Točke TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS lokalno / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradiumov fonon (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertonik (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Kornjača (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zona 3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kora (https://github.com/suno-ai/bark)[cite: 1]
- [x] Vaš TTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orfej-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini na audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Prijevod datoteke Readme
- [x] Arapski (ara)
- [x] Kineski (zho)
- [x] English (eng)
- [x] Španjolski (spa)
- [x] Francuski (fra)
- [x] Njemački (deu)
- [x] Talijanski (ita)
- [x] Portugalski (por)
- [x] Poljski (pol)
- [x] Turski (tur)
- [x] Ruski (rus)
- [x] Nizozemski (nld)
- [x] Češki (ces)
- [x] Japanski (jpn)
- [x] Hindski (hin)
- [x] Bengalski (ben)
- [x] Mađarski (hun)
- [x] Korejski (kor)
- [x] Vijetnamski (vie)
- [x] Švedski (swe)
- [x] Perzijski (fas)
- [x] Yoruba (yor)
- [x] Svahili (sva)
- [x] Indonezijski (ind)
- [x] Slovački (slk)
- [x] Croatian (hrv)

#### Kompatibilnost s 💻 operativnim sustavima
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (nije podržano)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Apple Silicon Mac
- [x] 🐧 Linux x86
- [x] 🐧 ARM LINUX

**********

<a id="contributing"></a>
## Doprinos
Prije otvaranja izdanja ili zahtjeva za povlačenje, pročitajte [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Pravila normalizacije Python koda,
tijek rada zahtjeva za grananje i povlačenje, legende grafičkog sučelja i prijevodi README, dodavanje TTS motora, testiranje.

## Tražimo donaciju hardvera za beta testiranje
Prihvaćamo bilo koju vrstu hardvera za testiranje našeg razvoja, kao što su:
- Nvidia s podrškom za CUDA >= 11.8
- XPU kartice Intel
- ROCm AMD kartice koje podržavaju ROCm >=5.7
- Prijenosno računalo HP Fury G10/G11 ili Dell 7780 I7 ili I9

## Credits
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Alat za duboko učenje za pretvaranje teksta u govor, testiran u istraživanju i proizvodnji.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Brzi lokalni neuronski mehanizam za pretvaranje teksta u govor.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml zaključni kod za Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- ggml kod za inferenciju za Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Višenamjenski, čisti C++ mehanizam za zaključivanje za audio modele, koji pokreće ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Glazbeni model Googlea Magenta, koji se upotrebljava za intermezze uz MusicGen (ponderi CC BY 4.0).

<a id="special-thanks"></a>
## Posebna zahvala
Svim financijskim i kodnim suradnicima, svaki doprinos i prijedlog pomaže u poboljšanju kvalitete E2V.