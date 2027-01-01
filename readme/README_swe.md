<a id="ebook2videobook"></a>
# 📚 e-bok till ljudbok (E2V)
> [!NOTE]
**Tidig utveckling: ebook2videobook gör en e-bok till film, se [Storyboard of the movie](#storyboard).**<br>
Den utgår från [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, av Drew Thomasson och dess medarbetare (Apache 2.0),<br>
och gör fortfarande allt som ebook2audiobook gör: från e-bok till ljudbok. Det mesta nedan beskriver det.<br>
Finns inte på PyPI eller Docker Hub än: installera från detta repo och bygg Docker-avbilden lokalt.

CPU/GPU-omvandlare från e-bok till ljudbok med kapitel och metadata<br/>
med avancerade TTS-motorer och mycket mer.<br/>
Stöder röstkloning och 1696 språk!
> [!IMPORTANT]
**Detta verktyg är endast avsett att användas med DRM-fria, lagligt förvärvade e-böcker.** <br>
Författarna ansvarar inte för något missbruk av denna programvara eller för eventuella rättsliga följder. <br>
Använd detta verktyg ansvarsfullt och i enlighet med alla tillämpliga lagar.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Tack vare stöd för ebook2videobook-utvecklare!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Kör lokalt
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)instruktioner.
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Kör på distans
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Grafiskt gränssnitt (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Klicka för att se bilder på webb-GUI:t</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demos

**Demo av den nya standardrösten**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Fler demos</summary>

**ASMR-röst** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Regnig dag-röst**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett-röst**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough-röst** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Exempel**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Innehållsförteckning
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
## Funktioner
- 🔧 **TTS-motorer som stöds**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Konvertera flera filformat**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Textområde** för att direkt konvertera en kort text till ljud
- 🔍 **OCR-skanning** för filer med textsidor som bilder
- 🔊 **Högkvalitativ text-till-tal**, från nära realtid till en nästan verklig röst
- 🗣️ **Valfri röstkloning** med din egen röstfil
- 🌐 **Stöder 1 696 språk** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Resurssnål** — körs på **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Utdataformat för ljudbok**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Film av e-boken** (`mp4`), gjord tillsammans med ljudboken: bilderna av tagningarna i långsam rörelse, eller satta i rörelse av en videomodell med läpparna till rösten (GPU), rösterna, kapitlen och undertexterna ([see below](#storyboard))
- 🧠 **SML-taggar stöds** — finkornig kontroll av avbrott, pauser, röstbyte och mer ([see below](#sml-tags-available))
- 🧩 **Valfri anpassad modell** med din egen tränade modell (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Finjusterade förinställda modeller** tränade av E2V-teamet<br/>
     <i>(Kontakta oss om du behöver ytterligare finjusterade modeller, eller om du vill dela dina egna i den officiella förinställningslistan)</i>


<a id="hardware-requirements"></a>
##  Hårdvarukrav
- 2 GB RAM min., 8 GB rekommenderas.
- 1 GB VRAM min., 4 GB rekommenderas.
- Virtualisering aktiverad vid körning på Windows (endast Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- Cuda, ROCm, JETSON
- MPS (Apple Silicon-CPU)

*<i> Moderna TTS-motorer är mycket långsamma på CPU, så använd TTS av lägre kvalitet som YourTTS, Tacotron2 osv.</i>

<a id="supported-languages"></a>
## Språk som stöds
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## E-boksformat som stöds
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Bästa resultat**: `.epub` eller `.mobi` för automatisk kapiteldetektering

<a id="output-and-process-formats"></a>
## Utdata- och bearbetningsformat
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Bearbetningsformatet kan ändras i lib/conf.py

## Tillgängliga SML-taggar
- `[break]` — tystnad (slumpmässigt intervall **0.3–0.6 sec.**)
- `[pause]` — tystnad (slumpmässigt intervall **1.0–1.6 sec.**)
- `[pause:N]` — fast paus (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — byter från standardrösten eller den röst som valts i GUI/CLI. `[voice:none]...[/voice]` — modellens inbyggda röst, om den har någon
- `[prompt]...[/prompt]` — texten läses inte upp, den är prompten för en bild i filmen och för dess rörelse. `[prompt:N]...[/prompt]` — samma sak, på skärmen i **N s**
- `[emotion:sadness]...[/emotion]` – Endast Zonos2 och Zonos3: känsla för ett avsnitt (glädje, sorg, avsky, rädsla, förvåning, ilska, annat, neutral; Zonos3 även lugn, förvirrad) eller en blandning som `[emotion:sadness=0.7,neutral=0.3]`; andra motorer ignorerar det

**Kolla in vårt andra repo som är dedikerat till att lägga till SML automatiskt i din e-bok -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Innan du rapporterar ett installations- eller buggproblem, sök noggrant i fliken med öppna och stängda ärenden<br>
för att vara säker på att ditt problem inte redan finns.**

>[!NOTE]
**EPUB-formatet saknar all standardstruktur för vad som är ett kapitel, ett stycke, ett förord osv.<br>
Du bör därför först manuellt ta bort all text som du inte vill omvandla till ljud.**


<a id="instructions"></a>
### Instruktioner
1. **Klona repot**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Installera / Kör ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Obs för MacOS-användare: homebrew installeras för att installera saknade program.</i>
     
   - **Mac-startprogram**  
     Dubbelklicka på `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     eller
     Dubbelklicka på `ebook2videobook.cmd`

     <i>Notera för Windows-användare: scoop installeras för att installera saknade program utan administratörsbehörighet.</i>
   
1. **Öppna webbappen**: Klicka på URL:en som anges i terminalen för att komma åt webbappen och konvertera e-böcker. `http://localhost:7860/`
2. **För en offentlig länk**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (alla operativsystem, endast när det har installerats och med Python i mappen python_env)

> [!IMPORTANT]
**Om skriptet stoppas och körs igen måste du uppdatera ditt Gradio-GUI-gränssnitt<br>
så att webbsidan kan återansluta till den nya anslutningssocketen.**

<a id="pip-install"></a>
### Installera med pip/pipx
Ett annat sätt att installera och starta ebook2videobook, utan att klona repot: pip installerar kommandot `ebook2videobook`<br>
(alla operativsystem, vilken version av Python som helst 3.8+). Den klonade databasen med sina startskript ovan fortsätter att fungera på samma sätt.

1. **Installera kommandot** från detta repo (finns inte på PyPI än)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   eller med UV
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   eller med kärna
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Installera/Kör ebook2videobook**, med samma alternativ som startskripten:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Om kommandot inte hittas (pips skriptmapp finns inte i din PATH): `python -m ebook2videobook`

- Vid första starten kopieras ebook2videobook till `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` på Windows) och installeras där<br>
  med dess startskript, precis som `./ebook2videobook.command` eller `ebook2videobook.cmd` skulle göra.
- För att använda en annan mapp ska du ställa in `E2V_HOME` före den första starten och behålla inställningen för de kommande<br>
  (dvs. `export E2V_HOME=/data/ebook2videobook` på Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` och sedan en ny terminal på Windows).<br>
  Håll dess sökväg kort: högst 98 tecken på Linux/MacOS, 179 på Windows, se [Common Issues](#common-issues).
- Den mappen är en vanlig ebook2videobook-mapp: `./ebook2videobook.command` (`./e2v.sh`) och `ebook2videobook.cmd` (`e2v.cmd`) fungerar också i den.
- Om den mappen redan innehåller en klonad eller nedladdad ebook2videobook startas den som den är och pip ändrar den aldrig.
- Relativa sökvägar angivna för `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` och `--output_dir`<br>
  läses från mappen där du skriver kommandot.
- Du behöver inte inaktivera din venv eller conda env: ebook2videobook körs alltid i sin egen `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (eventuellt med `--docker_mode compose` eller `--docker_mode podman`)<br>
  skapar image-filen från den mappen. Kör även kommandona `docker run` / `docker compose` som skrivs ut från den mappen:<br>
  deras `./ebooks`, `./audiobooks` … monteringar och compose-filerna är relativa till den. Image-filen använder samma alternativ,<br>
  med sökvägar inuti containern (`/app/...`), se [Docker](#docker).
- **Uppdatering**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` eller `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Nästa gång du startar uppdateras appfilerna och `python_env`, modeller, röster, ljudböcker och allt du har lagt till i mappen behålls.
- **Avinstallera**: `pip uninstall`, `pipx uninstall` eller `uv tool uninstall` tar endast bort kommandot:<br>
  mappen och dess gigabyte med modeller blir kvar. Avinstallera först ebook2videobook med själva kommandot:
  1. Flytta dina ljudböcker från mappens undermapp `audiobooks`: allt i mappen raderas.
  2. `ebook2videobook --uninstall`<br>
     Den kör avinstallationsprogrammet för mappen, som ber dig att bekräfta och sedan tar bort genvägarna, de program som den installerade<br>
     (listad i `.installed`) och mappinnehållet, och raderar sedan mappen.
  3. Kör kommandot som skrivs ut sist för att ta bort själva `ebook2videobook`, vilket beror på hur du installerade det:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` eller `pip uninstall ebook2videobook`.
  4. Om du byggde Docker-avbildningar: `docker rmi ebook2videobook:<tag>` och `docker volume rm e2v_venvs`<br>
     (med Podman: `podman rmi localhost/ebook2videobook:<tag>` och `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Grundläggande användning
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (alla operativsystem)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Sökväg till din e-boksfil
  - **[--voice]**: Sökväg till fil för röstkloning (valfritt)
  - **[--language]**: Språkkod i ISO-639-3 (dvs.: ita för italienska, eng för engelska, deu för tyska...).<br>
    Standardspråket är eng och --language är valfritt för standardspråket som anges i ./lib/lang.py.<br>
    De tvåbokstaviga ISO-639-1-koderna stöds också.


<a id="example-of-custom-model-zip-upload"></a>
###  Exempel på uppladdning av en anpassad modell som zip
  (måste vara en .zip-fil som innehåller de obligatoriska modellfilerna. Exempel för XTTSv2: config.json, model.pth, vocab.json och ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Obs: ref.wav i din anpassade modell är alltid den röst som väljs för konverteringen</i>
     
- **<custom_model_path>**: Sökväg till filen `model_name.zip`,
      som måste innehålla (beroende på TTS-motorn) alla obligatoriska filer<br>
      (se ./lib/models.py).

<a id="storyboard"></a>
### Filmens bildmanus
Från e-bok till film: en LLM läser hela e-boken och skriver
   1. **dess dialog**: vem som säger varje replik, och exakt vilka ord. Replikerna finns där e-boken har citattecken eller tankstreck, på alla språk och även när den är översatt; läsaren från [E2A-SML](https://github.com/DrewThomasson/E2A-SML) hittar vem som säger dem.
      Allt annat är berättande (berättarröst).
      LLM:en läser inte alla språk lika bra: du får veta när den inte hittar någon för en tredjedel av replikerna eller fler. Den kan inte avgöra när ett namn är fel, titta på några av dem.
   2. **dess figurer**, ett blad var: namn, roll, kön, ålder, utseende, personlighet, röst, och vem som berättar historien, om någon gör det.
      Den börjar med dem som talar. Den som aldrig talar är med när boken ofta nämner honom eller henne eller visar honom eller henne mer än en gång. Namnen på de andra talas om när listan är klar: en bild kan ändå visa dem, utan blad eller porträtt.
      Åldern är den som boken anger, annars den troligaste utifrån vad den berättar: en pojke i skolan, mamman till vuxna döttrar. Rösten och porträttet väljs efter den: rätta den på bladet när den är fel.
   3. **dess disposition**: scenerna, var och en med vad som händer i den, dess plats och hur den ser ut, tiden, stämningen, vem som är där och hur den spelas:
      var alla är, vad de gör. Ett långt samtal på en plats delas i scener på ungefär 4 minuter, filmen går från den ena till den andra utan avbrott.
      Säg hur många minuter filmen är: det som historien behöver minst lämnas ute, andra scener kortas, som en producent gör med en roman.
      Det som blir kvar är med e-bokens egna ord, ingenting skrivs om. Som standard är hela e-boken kvar.
   4. **dess manus**: tagningarna i varje scen som är kvar: vem som syns, bildutsnittet och vad vi ser medan orden hörs. En tagning är ungefär 6 sekunder, upp till 10 om inte en enda mening är längre.
      Texten klipps där en röst, en mening eller ett stycke slutar, aldrig av LLM:en. Vem som talar kommer från dialogen: varje tagning har högst en talare, och sitt eget ljud.

**Typen av e-bok** säger hur den läses: listan bredvid **Bildmanus**, eller `--ebook_type`. En handbok har inga figurer, en roman har inga steg att följa.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

En essä och en teknisk e-bok har inga repliker, inte heller när de citerar någon. Du kan ändå lägga till en figur med ✚. Deras bilder visar ingenting att läsa: en bildmodell skriver inget ord, inget tal och ingen formel rätt.
Typen gäller hela e-boken, inte ett kapitel: dess figurer och platser är desamma överallt. Listan behåller ditt val till nästa e-bok. Med en annan typ läses e-boken om, bara det som är låst blir kvar; i en essä eller en teknisk e-bok lämnas de tidigare figurerna utanför filmen, de kommer tillbaka med en typ som har några.
Ett projekt från tiden före typerna är en roman, det läses inte om.

Sedan får, utan LLM:en, varje figur som talar **en röst** från `voices/` i sin ålder och av sitt kön, bara för sina egna ord: `said Alice` stannar hos berättarrösten, som har ljudbokens röst.
Figuren som berättar historien och berättarrösten är samma person: den får en röst i sin ålder och av sitt kön när du inte har angett någon.
Alla TTS-motorer fungerar, de som klonar en röst ger bäst resultat.

Sedan ritar en bildmodell **dess bilder**, på den här datorn: en av varje figur och plats, och utifrån dem en av varje tagning, så att ett ansikte, kläder och ett rum förblir desamma från en tagning till nästa, sedda så nära som bildutsnittet säger.
LLM:en skriver på engelska det som bildmodellen läser.

Till sist görs **filmen** tillsammans med ljudboken, `<audiobook name>.movie.mp4` bredvid den: bilden av varje tagning medan dess ord läses, med långsam zoom eller panorering, ljudet, kapitlen och undertexterna, som också finns i `<audiobook name>.movie.vtt`.
Den behöver ingen GPU.

Med en GPU på 12 GB eller mer kan en videomodell **sätta tagningarna i rörelse**, var och en utifrån sin bild: figuren som syns tala säger sina ord, med läpparna till sin röst, stilla medan berättaren fortsätter (`said Alice`), och de andra tagningarna rör sig som LLM:en har skrivit: en gest, löv, ljus.

Så här använder du det:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     När **Bildmanus** är ikryssat kan du bara välja ett utdataformat med video: `mp4`, `mov` eller `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Stilen är biofilm, 3D-animation, tecknad film, någon annan i listan, eller dina egna ord på engelska. Automatiskt: LLM:en väljer den som passar boken.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM:en, bildmodellen och storleken är desamma för alla: LLM:en läser hela e-boken, en figur ritas av en och samma modell, och en film har en storlek.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Längden är en uppskattning, 13 bokstäver i sekunden och en sekunds tystnad mellan två tagningar: en långsam röst ger en längre film.
     Hela meningar faller bort, aldrig en del av en, och ingenting skrivs i deras ställe: läs det som är kvar av en scen som är viktig, en liten LLM kan lämna ute det som en senare mening talar om.
     Det som lämnas ute varken läses eller ritas och är inte med i ljudboken, men det finns kvar i projektfilen: ta tillbaka det när du vill, 🡆 gör då bara det som saknas.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ lägger till en figur och 🗑 tar bort en. En ny läsning kan hitta den igen: kryssa i stället ur **I filmen** för att lämna den ute för gott.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Du kan fortfarande rätta dem. För att få en läst igen, 🗑 och sedan ⇄.
     Släpp **din bild av en figur** på dess blad, så har den det utseendet i hela filmen: se **Dina bilder** nedan.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **Platsen** för en scen är där den utspelar sig, som kulissen i en film. Alla scener med samma plats delar dess utseende och dess bild: en rättelse, eller din egen bild av den, ändrar dem alla.
     Välj en annan plats, eller skriv in en ny, för att flytta bara den här scenen.
     **Hur den spelas** är vad du ber skådespelarna om: skriv det på ditt sätt, sedan gör scenens ⇄ om dess tagningar efter det.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     En text i e-boken kan vara en **prompt** i stället för en replik: välj 🎬 **Prompt** som röst för dess tagning. Dess text är då det som bilden visar, och hur den rör sig, under så många sekunder som du väljer, och ingen läser upp den.
     I själva e-boken, eller i dess kapitel i gränssnittet, gör `[prompt]...[/prompt]` runt en text samma sak, också runt en som du lägger till: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM:en översätter den bara till engelska.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Ljudboken har samma tystnader, undertexterna har ingenting där.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     En figur eller en plats har en bild för varje stil den syns i, med samma utseende och samma ord. Dina egna bilder är som de är i alla stilar.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     När filmen är gjord har ✎ båda för meningens tagning: ✔ behåller dem, ⇄ gör om den här tagningen.
     ✔ utan ändring ger en ny omtagning.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Allt är som det var för hela kapitlet: dess röster, TTS-motorns inställningar när det konverterades, vad huvudsidan än har nu, och dess stil.
     Bilden ritas inte om.
   - **Läge utan gränssnitt**: samma blad finns i en projektfil, `<ebook name>.story.json`
     Alternativet `--story` behöver ett `--output_format` med video: `mp4` (standard), `mov` eller `webm`.
     1. Skriv vem som säger varje replik och stanna där:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Rätta `"speaker"` för en replik i `"dialogue"`: en figur, ett nytt namn, `"?"` för någon utan namn, eller tomt för berättaren. Lägg till `"locked": true` för att behålla den när e-boken läses igen.
        Låt dess `"chapter"` och dess `"spans"` vara, de säger var den finns i texten. När det väl finns scener ändrar en talare som rättas i en tagning också sin replik, och tvärtom.
        Skriv sedan figurerna:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Redigera filen: `"locked": true` behåller en figur som den är, `"keep": false` lämnar den ute, `"narrator": true` är den som berättar historien (ingen: en berättarröst).
        Bara `"name"` krävs, så du kan också skriva filen själv före den första körningen.
     3. Skriv scenerna och vad filmen har av dem, och stanna där. `--movie_length` är hur många minuter den är, ungefär, `0` eller ingenting hela e-boken:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Varje scen har sin `"outline"`: `keep`, `shorten` eller `leave_out`, och sin `"weight"`, vad historien förlorar utan den: `main`, `useful` eller `extra`.
        En annan längd gör om dispositionen, samma längd lämnar den som du rättade den.
        `"outline_locked": true` behåller ditt val vilken längden än är. I en scen som ska kortas lämnar `"keep": false` ute en tagning. Utan någon sådan väljer LLM:en dem.
        `"movie_length"` i filen är samma sak som alternativet.
     4. Skriv tagningarna och stanna där. En text som redan är läst läses inte igen. Manuset skrivs också för att läsas, bredvid projektfilen: `<ebook name>.fountain`.
        En rättelse görs i projektfilen, inte där:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Redigera scenerna: `"locked": true` behåller en som den är. En tagnings text finns i dess `"sentences"`, en per rad: flytta en rad till tagningen före eller efter för att ändra var den börjar, kopiera en tagning och fördela dess rader för att dela den i två.
        `"kind"` är `narration`, `speech`, `thought` eller `prompt`, `"speaker"` en figur eller `"?"` för någon annan, `"spoken"` bara de ord som den här figuren säger, utan berättarens `said Alice` (tomt: hela texten).
        Ingen läser upp en `prompt`, dess text är det som bilden visar, under dess `"seconds"` (1 till 60, utan dem 4 till 8 efter textens längd).
     6. Välj rösterna och stanna där:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Redigera `"voices"`: `"file"` är en röst från `voices/` (`eng/child/female/DaisyStudious.wav`), en ljudfil bredvid projektfilen eller sökvägen till vilken annan som helst, rengjord som den för `--voice`.
        Tomt: läst av berättarrösten, posten med namnet `""`. `"locked": true` behåller den när figurens ålder eller kön ändras.
        `"narrate_speeches": false` lämnar ute det som berättarrösten säger inne i en replik (`said Alice`): där hörs bara figurernas ord.
        `"narrate": false` lämnar ute allt berättande.
     8. Rita figurerna och platserna (`--story_step looks`), sedan tagningarna (`--story_step images`). `--image_style` väljer stilen:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` ger något annat till vissa kapitel: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Numren är scenernas `"chapter"`, värdena är de för `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` och `--ambience_volume`.
        Det som inte finns där är som för filmen.
        En figur eller en plats har sin bild i dessa stilar i sin `"styled"`.
     9. Bilderna finns bredvid projektfilen, i `<ebook name>.story_pictures/`. Varje figur, plats och tagning har sin `"picture"`:
        `"text"` är vad bildmodellen läser av den (stilen, utseendena, platsen och scenens `"light"` läggs till för en tagning), `"seed"` ett annat tal för en annan bild, `"file"` kan vara en egen bild, `"locked": true` behåller den som finns.
        Bara det som en rättelse ändrar ritas om: ett nytt utseende för Alice, och de tagningar där hon syns.
        För att ge din bild av en figur eller en plats redan innan räcker en sökväg: `"picture": "alice.jpg"`, bredvid projektfilen.
     10. Kör igen utan `--story_step` för ljudboken och dess film, eller för alla steg på en gång. `--movie_size` är `480p`, `720p`, `1080p` eller `none` för bara ljudboken, `--image_model none` lämnar ute bilderna, och därmed filmen:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` sätter de tagningar i rörelse där en figur syns tala, `all` också de andra. Varje tagning har sin `"motion"`:
         `"mode"` är `auto`, `speaks`, `moves` eller `still`, `"text"` vad som rör sig, på engelska (tomt: LLM:en skriver det), `"seed"` ett annat tal för en annan omtagning.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Ge det till `--story_step images` också, för att läsa och rätta de här texterna före filmen. Bara det som har ändrats görs om:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` lägger musik under rösterna, `ambience` platsens ljud, `all` båda. Ge det till `--story_step sounds` för att skriva och göra dem, och sedan stanna där.
         Varje scen har sin `"music"` och sin `"ambience"`: `"text"` är vad ljudmodellen läser, på engelska, `"seed"` ett annat tal för en annan, `"file"` kan vara en egen fil, `"on": false`, eller bara `"music": false`, lämnar den ute.
         `"music_style"`, `"music_volume"` och `"ambience_volume"` (procent) gäller hela filmen, liksom `--music_style`, `--music_volume` och `--ambience_volume`, `"chapter_options"` ger andra till ett kapitel: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: laddas ner vid första användningen (2,7 GB för den minsta) och körs av llama.cpp på din GPU, eller långsamt på CPU:n. `--llm_model` väljer en annan, också vilken `.gguf`-fil som helst.
     På en Mac med Intel-CPU har llama.cpp inget paket: det kompileras första gången, 5 till 30 minuter, med den `cmake` som e2v installerar och kompilatorn i macOS (`xcode-select --install`).
     En LLM är långsam på de här datorerna, framför allt med 8 GB RAM: en annan dator kan vara dess server, se nedan.
   - **Dina bilder** av figurer och platser, JPEG, PNG eller WebP: LLM:en tittar på var och en och skriver vad den ser, och de orden, inte bladets, finns i prompten för varje tagning med den figuren eller den platsen.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` tar ansiktet och håret från din bild av en figur, och har bara orden för kläderna och platserna.
     Ett enda ansikte som tittar in i kameran, inte för långt bort, fungerar bäst. För att se behöver LLM:en en fil till, som laddas ner första gången (0,7 GB för den minsta). En egen `.gguf`-fil behöver sin `mmproj`-fil bredvid sig, din egen server en modell som läser bilder: utan det används bladets ord och du får veta det.
   - **Din egen LLM-server** (Ollama, LM Studio, vLLM, ett moln-API...): `--llm_url`, också för webbgränssnittet. E-bokens text, och dina bilder av figurer och platser, skickas till den servern.
     Dess första modell används, `--llm_model` väljer en annan. En API-nyckel hör bara hemma i miljön, aldrig på kommandoraden eller i gränssnittet: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Bildmodell**: `--image_model`, laddas ner vid första användningen. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) för en GPU på 12 GB eller mer behåller ansiktena, kläderna och platserna.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) för en mindre GPU eller en CPU är enklare.
     Den behåller varje figurs ansikte och hår, från porträttet som den ritade eller från din bild, med [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2,6 GB till): rita om ett porträtt tills du tycker om det, alla tagningar följer det.
     Kläderna och platserna följer bara de skrivna utseendena, och det gör också två personer på långt håll, och tre eller fler i en tagning: deras ansikten skulle blandas ihop.
     Ett skratt eller ett skrik blir mildare med ett bevarat ansikte. På en CPU med 4 kärnor tar en bild ungefär 30 sekunder med det och 1,5 till 4 minuter med `flux2-klein`: använd en GPU för en hel roman.
   - **Film**: `--movie_size`, 720p som standard. På en CPU med 4 kärnor görs den ungefär 6 gånger snabbare än den varar, `1080p` hälften så snabbt. En timme är ungefär 0,5 GB, och lika mycket i konverteringens mapp, för att kunna rätta en mening utan att göra om allt.
     En enfärgad kant runt en målning skärs bort. Bilderna är ungefär 1024 pixlar breda: `1080p` ger en mjukare film, inte en skarpare. Tagningar i en scen som är kortare än 2 sekunder delar bild.
   - **Rörelse**: `--movie_motion`, ingen som standard. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB att ladda ner) för figurerna som talar, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) för de andra tagningarna, på en GPU på 12 GB eller mer, och 32 GB RAM: de läser rösterna och texterna med en modell på 18 GB, som går till disken när minnet inte räcker.
     På en CPU fungerar det men tar ungefär en timme per sekund film.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     En replik är minst 4,7 sekunder för modellen, även ett enda ord. En tagning som inte kan göras behåller sin långsamma zoom, filmen stannar aldrig för det.
     Den talar bäst med en person i bild: med två kan också den andra röra läpparna, välj `still` eller `moves` för den tagningen.
   - **Ljud**: `--movie_sound`, inget som standard. Musiken kommer från mellanspelens modell (`--interlude_model`), efter scenens stämning: scener i ett kapitel med samma stämning delar på en.
     Atmosfären kommer från [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB att ladda ner), efter dess plats och dess tid. Båda sänks innan någon talar och kommer tillbaka efteråt, och lämnar plats för ett mellanspel.
     I en lång scen vilar musiken då och då. På en CPU med 4 kärnor får du räkna med ungefär 2 minuter för var och en, samma görs bara en gång.
     Bara filmen har dem, ljudboken är som den är. De finns i `<ebook name>.story_sounds/`. Ett ljud som inte kan göras lämnas ute, filmen stannar aldrig för det.

### Detaljerad guide med en lista över alla tillgängliga parametrar
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (alla operativsystem)
     ```bash
     ebook2videobook --help
     ```
   - **Eller för alla operativsystem**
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

NOTERA: i gradio/gui-läget avbryter du en pågående konvertering genom att helt enkelt klicka på [X] i komponenten för e-boksuppladdning.
TIPS: om det behövs lite mer paus, lägg till '[pause:3]' för 3 sek. osv.

<a id="docker"></a>
### Docker
1. **Klona repot**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Bygg containern**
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
4. **Kör containern:**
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
- OBS: MPS exponeras inte i Docker, så CPU måste användas
- OBS! Den namngivna volymen `e2v_venvs` behåller TTS-motorerna installerade i sin egen venv (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS osv.)
  mellan containerkörningar, så att de inte installeras om varje gång. För att återställa dem: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Verktyg
Fristående verktyg som körs med e2v:s egen Python (`python_env`, skapad vid första starten av e2v).

<a id="preload-models"></a>
### Förladda modeller för offlineinstallationer: `tools/preload_models.py`
Laddar ner alla modeller som e2v använder (TTS-motorer och deras finjusteringar, röstkonvertering, stanza, pyannote, demucs,
röstisolering, musikaliska mellanspel, LLM:en, bildmodellen och videomodellerna för bildmanuset, argos-translate-paket, tesseract-data, jieba och rösterna) till en enda mapp som är ordnad
exakt som `./models`, t.ex. ett USB-minne. På den frånkopplade datorn kopierar du mappen till e2v:s `./models`
och mappen `voices` som skrivits bredvid den till e2v:s `./voices`.
Varje avslutat jobb registreras i `<models_dir>/.e2a_downloads.json`: en ny körning hoppar över det som är klart och startar
om det som avbröts (ctrl-c, krasch, urkopplat minne) efter att ha tagit bort dess ofullständiga filer.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` listar jobben och deras status (klart, avbrutet, väntande) utan att ladda ner något.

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
### Översätt e-böcker utanför e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Översätter EPUB/AZW3-filer, en hel mapp (`-r` för dess undermappar) eller en lista med sökvägar (`@list.txt`)
till översatta e-böcker, offline, med calibre-pluginet Argos Translate som levereras i
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Oberoende av ljudbokskonverteringen: det skriver bara e-böcker.
Det kräver calibre (som e2v redan behöver) och körs på e2v:s `python_env` och argos-translate-paket:
ett språkpar som e2v redan använder laddas inte ner igen, ett saknat laddas ner vid första användningen.
Pluginet installeras vid första användningen i e2v:s egen calibre-profil (`./run`), din calibre lämnas orörd.
`--to fra,ara,spa` översätter till flera språk på en gång, en e-bok per språk, och `--to all` till alla
språk som källan når (`--from`, annars varje boks eget språk; med `--no_download` endast installerade språkpar).
`--list --from eng` listar de språk som engelska översätts till (installerade, nedladdningsbara eller via engelska för
ett annat källspråk).
Andra format som calibres `ebook-convert` läser (PDF, DOCX, MOBI, TXT, ...) konverteras en gång till EPUB, före det
första språket, och översätts som EPUB: `--from` behövs när de inte anger något språk, vilket PDF och TXT ofta inte gör.
Utan `-o` eller `--output_dir` sparas varje översättning bredvid sin bok som `<name>.<lang>.<ext>`,
och en bok vars översättning redan finns hoppas över (`--overwrite` för att översätta den igen).
Startskripten i mappen `tools/` kör `tools/translate_ebook/translate_ebook.py` med `python_env`, inget behöver aktiveras,
från valfri mapp (relativa sökvägar utgår från där det startas):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Eller direkt med Python från `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Startas det med någon annan Python,
     startar skriptet om sig självt med den från `python_env`.
   - **Docker**: kör det i e2v-containern, t.ex. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     med sökvägar som containern ser dem.
   - **Hastighet**: argostranslate körs med sina egna standardinställningar (CTranslate2 väljer trådar och den snabbaste beräkningstypen,
     int8 på CPU), inte med e2v:s enda tråd i float32. Ange `ARGOS_INTRA_THREADS` eller `ARGOS_COMPUTE_TYPE` för att åsidosätta dem.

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
### Kontrollera en ljudbok för hallucinationer: `tools/check_audiobook_hallucinations.py`
Visar meningarna i en färdig e2v-ljudbok som inte säger sin text: pladder, ett ord eller en fras som sägs två gånger
eller hoppas över, mumlar före eller efter texten, en mening som är alldeles för lång eller för kort för sin text (XTTS och de andra
autoregressiva motorer gör det då och då). Endast rapport: Ljudboken ändras inte, du bestämmer vad som ska göras om.
Den läser av `.vtt` e2v-skriften bredvid varje ljudbok (ett cue per mening), transkriberar varje mening med
`facebook/mms-1b-all` (1 162 språk, cirka 4 GB, laddas ner till `./models/tts` vid första användningen) och jämför
bokstäver i båda texterna, romaniserade, så att alla skriftsystem fungerar. Begränsningarna kommer från själva boken (medianerna för alla dess
meningar), namn eller en svår text höjer dem för hela boken medan en hallucination sticker ut.
Meningar med färre än 10 bokstäver och de som fortfarande innehåller siffror genomgår endast längdkontrollen, liksom språk som MMS inte känner till.
Ett saknat ord på 5 bokstäver eller fler upptäcks (alla 19 i XTTS-meningar som läses upp med ett ord utelämnat), en gång under en kort period
av ljudet runt omkring bekräftar att det inte finns där: taligenkänningen hoppar över ett ord i början eller slutet av en lång mening
som den hör på egen hand. Ett saknat ord på 3 eller 4 bokstäver är oftast inte det: igenkänningsfunktionen utelämnar korta ord även i bra ljud.
Varje markerad mening skrivs ut så snart den hittas, och alla skrivs ut igen i en tabell i slutet, sorterade efter block och
meningsnummer som e2v numrerar dem (från 0). Varje mening med sitt problem, sin text, vad som hördes istället och
dess mått sparas i `<audiobook>.hallucinations.json`. Medan den körs bedöms en mening utifrån meningarna före
den, tabellen för hela boken: en mening som skrivs ut tidigt kan raderas i slutet, det står så på raden under tabellen. Siffrorna kommer från `.vtt` (e2v namnger varje cue `block <n> sentence <n>`); i en ljudbok som gjorts tidigare,
blocken räknas från dess kapitel, efter att ett block har utelämnats från konverteringen.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - En mapp kontrollerar varje ljudbok i den som har sin `.vtt` (alla delar av en delad ljudbok).
   - `--language` behövs för en översatt bok: dess språktagg anger e-bokens språk.
   - **Enhet**: `--device` tar e2v:s namn, `cpu`, `cuda`, `rocm`, `xpu`, `mps` eller `jetson` (halv precision på
     GPU:erna men MPS). Som standard är det den som e2v installerades för, och cpu när den inte kan användas.
   - **Hastighet**: 7,6 minuter ljud tog 2,3 till 5,4 minuter på 4 CPU-kärnor. En GPU är lösningen för en hel bok.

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
### Göra ett kapitel i bildmanuset till en video: `tools/chapter2video/chapter2video.py` (prototyp)
Gör filmen av ett kapitel i [storyboard](#storyboard) utan att konvertera hela e-boken, för att prova röster och bilder på det: en röst per figur, en bild per tagning med långsam zoom eller panorering, undertexter som kan stängas av.
Det läser `<ebook name>.story.json`, rättad eller inte: vem som talar, tagningarna och vad de visar kommer därifrån.
Modeller och paket laddas ner vid första användningen.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Den sätts ihop som filmen av en hel e-bok, varje bild byts när dess tagning börjar.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - På en gång: får det en e-bok i stället för bildmanuset låter det först e2v skriva bildmanuset (hela e-boken läses).
   - För att rätta en talare, en tagning eller ett utseende, redigera bildmanuset i webbgränssnittet eller för hand, också det som bildmodellen läser (`"picture"`).
     Rösterna finns i `voices.json`, i arbetsmappen (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` skriver båda och stannar. Starta samma kommando igen, så görs bara det om som följer av en rättelse.
   - En rättad bild ritas om ensam. En rättad röst, talare eller mening gör att hela kapitlet läses in igen.
   - En röst eller en engelsk text som du har rättat finns kvar tills bladet eller tagningen den kommer från ändras i bildmanuset.
   - En figur med `"keep": false` varken ritas eller får någon röst. Någon som bildmanuset inte namnger (`?`) läses av berättaren.
   - Tagningar kortare än `--min_shot` sekunder delar bild med sina grannar i scenen.
   - **Hastighet**: på 4 CPU-kärnor tog ett kapitel på 110 ord (en video på 1 minut) 8 minuter för bildmanuset, 2 till 3 för de engelska texterna, 5 för rösterna (XTTS) och 20 till 30 sekunder per bild med `dreamshaper-lcm`; `flux2-klein` behöver 1,5 till 4 minuter för var och en.
     En GPU är rätt väg för ett riktigt kapitel.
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
## Klonade röster
Du kan ladda upp valfritt röstljud i något av de ljudformat som stöds, den ideala varaktigheten är cirka 1 till 5 minuter.
Det spelar ingen roll om inspelningen har en bullrig bakgrund eller musik som spelas över den — E2V kommer att städa upp rösten åt dig.
Bakgrunden tas bort av demucs (htdemucs) som standard, eller av [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
på audio.cpp med `default_voice_separation_engine = 'voice_isolator'` i `lib/conf.py` (demucs tar över om den inte kan köras).

Den inbyggda klonade röstlistan är huvudsakligen på engelska. Om du behöver röster på andra språk för att vara officiellt
tillagd i listan, vänligen kontakta oss så lägger vi till dem efter granskning.

<a id="fine-tuned-tts-models"></a>
## Finjusterade (fine-tuned) TTS-modeller
<a id="fine-tune-your-own-tts-model"></a>
#### Finjustera din egen TTS-modell

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Brusreducera träningsdata

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Samling av finjusterade TTS-modeller

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

För en anpassad XTTSv2-modell är ett referensljudklipp av rösten obligatoriskt:

## Din egen anpassning av Ebook2Videobook
Du är fri att ändra libs/conf.py för att lägga till eller ta bort de inställningar du vill. Om du planerar att göra det, gör helt enkelt
en kopia av den ursprungliga conf.py så att du vid varje ebook2videobook-uppdatering kan säkerhetskopiera din ändrade conf.py och lägga
tillbaka originalet. Du måste planera samma process för models.py. Om du vill göra din egen anpassade modell
till en officiell finjusterad ebook2videobook-modell, kontakta oss så lägger vi till den i förinställningslistan.

<a id="reverting-to-older-versions"></a>
## Återgå till äldre versioner
Utgåvor finns -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Vanliga problem:
- Min NVIDIA/ROCm/XPU/MPS-GPU upptäcks inte?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU:n är långsam (bättre på en server-SMP-CPU) medan GPU:n kan ha nästan realtidskonvertering.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Den har dock inte zero-shot-röstkloning, och rösterna är av Siri-kvalitet, men den är mycket snabbare på CPU).
- "Jag har problem med beroenden" - Använd bara Docker, den är helt fristående och har ett headless-läge,
   lägg till parametern  i slutet av docker run-kommandot för mer information. `--help`
- "Jag har ett problem med avklippt ljud!" - VÄNLIGEN SKAPA ETT ÄRENDE OM DETTA,
   vi talar inte alla språk och behöver råd från användare för att finjustera logiken för meningsdelning.😊
- "Sökvägen till den här ebook2videobook-mappen är för lång", eller stannar piper med `Error processing file '.../phontab'`?
   Piper läser sina espeak-ng-data från `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` på Windows) och kan inte öppna den efter 159 byte (229 på Windows),<br>
   så själva mappvägen får vara högst 98 tecken på Linux/MacOS, 179 på Windows (ett icke-ASCII-tecken räknas som 2 till 4).<br>
   Startskripten kontrollerar det vid varje start, innan de installerar något, och stannar i en längre mapp, även en installerad sådan.<br>
   Flytta mappen till en kortare sökväg, dess `python_env` och modeller flyttas med den (pip / pipx / Nix: ställ sedan in `E2V_HOME` till dess nya sökväg).

## ***** FÄRDPLAN *****
- Alla funktioner öppna för offentliga bidrag ⭐
- All hjälp från personer som talar något av de språk som stöds för att hjälpa oss förbättra modellerna ⭐
- [x] Förhandsgranska block/kapitel innan konverteringen startar
- [x] Redigering per konverterad mening för kirurgisk textändring
- [x] Generera musikintros, mellanspel och slut; redigera mellanspel och slut
- [x] Integrering av SML-taggar för röst, paus, avbrott och fler ändringar
- [x] Info om parametrarna -h -help på olika språk
- [x] OCR-skanning för PDF / JPG / BMP / PNG / TIFF
- [x] Notebooks-mapp [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Få kinesisk textdelning att inte dela ord och förbättra pausernas timing [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfil
- [x] Docker komponera
- [x] Podman komponera
- [x] Kaggle-notebook
- [x] Google Colab-notebook
- [x] Audiobookshelf-integrering
- [x] Alternativ för e-boksöversättning
- [x] Val av utdataformat
- [x] Konvertering med multiprocessing
- [x] Batchkonvertering av en e-boksmapp
- [x] Detektering av GPU-enhet
- [x] Denoise alla bakgrundsreferensljud för uppladdning av röstkloning
- [x] Anpassad finjusterad modelluppladdning

#### Användarförfrågningar
- [ ] Lägg till en europeisk portugisisk språkmodell för åtminstone xttsv2, fairseq, vits, piper (hjälp välkomnas)
- [ ] Lägg till en sindhi-språkmodell för åtminstone xttsv2, fairseq, vits, piper (hjälp välkomnas)

#### TTS-motorer
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1)
- [x] FireRed Audio/FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Fisk-tal / fiskljud (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1)
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice/LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Vågen-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), vikter CC BY-NC 4.0 (endast för icke-kommersiell användning)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1)
- [x] Chatterbox (https://github.com/resemble-ai/chatterbox)[cite: 1)
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1)
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1)
- [x] Konfutse4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Punkter TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Ficka TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradiumfonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Supertonisk (https://github.com/supertone-inc/supertonic)[cite: 1)
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1)
- [x] VITSAR (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlödTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1)
- [x] Sköldpadda (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zon os2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zon os3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Skälla (https://github.com/suno-ai/bark)[cite: 1]
- [x] DinTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini på audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Readme-översättning
- [x] Arabiska (ara)
- [x] Kinesiska (zho)
- [x] Engelska (eng)
- [x] Spanska (spa)
- [x] Franska (från)
- [x] Tyska (DEU)
- [x] Italienska (ita)
- [x] Portugisiska (por)
- [x] Polska (pol)
- [x] Turkiska (tur)
- [x] Ryska (rus)
- [x] Nederländska (nld)
- [x] Tjeckiska (ces)
- [x] Japanska (jpn)
- [x] Hindi (hin)
- [x] Bengali (ben)
- [x] Ungerska (hun)
- [x] Koreanska (kor)
- [x] Vietnamesiska (VIE)
- [x] Svenska (Swe)
- [x] Persiska (fas)
- [x] Yoruba (yor)
- [x] Swahili (swa)
- [x] Indonesiska (ind)
- [x] Slovakiska (slk)
- [x] Kroatiska (hrv)

#### 💻 OS-kompatibilitet
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (stöds inte)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac med Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Att medverka
Innan du öppnar ett problem eller en pull-begäran, läs [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Python-kodens normaliseringsregler,
arbetsflöde för förgrenings- och pull-begäran, GUI-förklaringar och README-översättningar, lägga till en TTS-motor, testa.

## Hårdvarudonation för betatester sökes
Vi tar emot alla typer av hårdvara för att testa vår utveckling, till exempel:
- Nvidia stödjande cuda >= 11,8
- XPU-intelkort
- ROCm AMD-kort som stöder ROCm >=5,7
- Bärbar dator HP Fury G10/G11 eller Dell 7780 I7 eller I9

## Omfang
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) - En djupinlärningsverktygslåda för text-till-tal, stridstestad inom forskning och produktion.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) - Snabb och lokal neural text-till-tal-motor.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml inferenskod för Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) – ggml-inferenskod för Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) - En allt-i-ett, ren C++ inferensmotor för ljudmodeller, som drivs av ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) – Google Magentas musikmodell, som används för intermezzon vid sidan av MusicGen (vikter CC BY 4.0).

<a id="special-thanks"></a>
## Särskilt tack
Till alla ekonomiska och kodbidragsgivare bidrar varje bidrag och förslag till att förbättra kvaliteten på E2V.