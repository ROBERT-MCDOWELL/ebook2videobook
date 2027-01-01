<a id="ebook2videobook"></a>
# 📚 E-book naar audioboek (E2V)
> [!NOTE]
**Vroege ontwikkeling: ebook2videobook maakt van een e-book een film, zie [Storyboard of the movie](#storyboard).**<br>
Het komt voort uit [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, van Drew Thomasson en zijn medewerkers (Apache 2.0),<br>
en doet nog steeds alles wat ebook2audiobook doet: van e-book naar audioboek. Het meeste hieronder beschrijft dat.<br>
Nog niet op PyPI of Docker Hub: installeer het vanuit deze repository en bouw de Docker-image lokaal.

CPU/GPU-converter van e-book naar audioboek met hoofdstukken en metadata<br/>
met geavanceerde TTS-engines en nog veel meer.<br/>
Ondersteunt stemklonen en 1696 talen!
> [!IMPORTANT]
**Deze tool is uitsluitend bedoeld voor gebruik met DRM-vrije, legaal verkregen e-books.** <br>
De auteurs zijn niet verantwoordelijk voor enig misbruik van deze software of voor eventuele juridische gevolgen daarvan. <br>
Gebruik deze tool verantwoord en in overeenstemming met alle toepasselijke wetten.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Bedankt voor het steunen van de ontwikkelaars van ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Lokaal uitvoeren
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)Instructies
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Op afstand uitvoeren
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Grafische interface (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Klik om afbeeldingen van de web-GUI te zien</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demo's

**Demo van de nieuwe standaardstem**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Meer demo's</summary>

**ASMR-stem** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Regenachtige-dag-stem**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett-stem**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough-stem** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Voorbeeld**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Inhoudsopgave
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
## Functies
- 🔧 **Ondersteunde TTS-engines**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Meerdere bestandsformaten converteren**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Tekstvak** om direct een korte tekst naar audio te converteren
- 🔍 **OCR-scanning** voor bestanden met tekstpagina's als afbeeldingen
- 🔊 **Hoogwaardige tekst-naar-spraak**, van bijna realtime tot een bijna echte stem
- 🗣️ **Optioneel stemklonen** met je eigen stembestand
- 🌐 **Ondersteunt 1696 talen** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Geschikt voor beperkte middelen** — draait op **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Uitvoerformaten van het audioboek**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Film van het e-book** (`mp4`), samen met het audioboek gemaakt: de beelden van de shots in trage beweging, of in beweging gezet door een videomodel met de lippen op de stem (GPU), de stemmen, de hoofdstukken en de ondertitels ([see below](#storyboard))
- 🧠 **SML-tags ondersteund** — nauwkeurige controle over onderbrekingen, pauzes, stemwisselingen en meer ([see below](#sml-tags-available))
- 🧩 **Optioneel aangepast model** met je eigen getrainde model (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Fijnafgestelde presetmodellen** getraind door het E2V-team<br/>
     <i>(Neem contact met ons op als je extra fijnafgestelde modellen nodig hebt, of als je die van jou wilt delen op de officiële presetlijst)</i>


<a id="hardware-requirements"></a>
##  Hardwarevereisten
- 2 GB RAM min., 8 GB aanbevolen.
- 1 GB VRAM min., 4 GB aanbevolen.
- Virtualisatie ingeschakeld bij gebruik op Windows (alleen Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (Apple Silicon-CPU)

*<i> Moderne TTS-engines zijn erg traag op de CPU, gebruik dus TTS van lagere kwaliteit zoals YourTTS, Tacotron2 enz.</i>

<a id="supported-languages"></a>
## Ondersteunde talen
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Ondersteunde e-bookformaten
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Beste resultaten**: `.epub` of `.mobi` voor automatische hoofdstukdetectie

<a id="output-and-process-formats"></a>
## Uitvoer- en verwerkingsformaten
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Het verwerkingsformaat kan worden gewijzigd in lib/conf.py

## Beschikbare SML-tags
- `[break]` — stilte (willekeurig bereik **0.3–0.6 sec.**)
- `[pause]` — stilte (willekeurig bereik **1.0–1.6 sec.**)
- `[pause:N]` — vaste pauze (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — wissel van de standaardstem of de in GUI/CLI gekozen stem. `[voice:none]...[/voice]` — de ingebouwde stem van het model, als die er is
- `[prompt]...[/prompt]` — de tekst wordt niet voorgelezen, het is de prompt van een beeld van de film en van zijn beweging. `[prompt:N]...[/prompt]` — hetzelfde, **N sec.** lang in beeld
- `[emotion:sadness]...[/emotion]` — Alleen Zonos2 en Zonos3: emotie voor een passage (blijdschap, verdriet, walging, angst, verbazing, woede, overig, neutraal; Zonos3 ook kalm, verward) of een mix zoals `[emotion:sadness=0.7,neutral=0.3]`; andere engines negeren dit

**Bekijk onze andere repo die gewijd is aan het automatisch toevoegen van SML in je e-book -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Voordat je een installatie- of bugprobleem plaatst, zoek zorgvuldig in het tabblad met open en gesloten issues<br>
om er zeker van te zijn dat je probleem nog niet bestaat.**

>[!NOTE]
**Het EPUB-formaat heeft geen enkele standaardstructuur die aangeeft wat een hoofdstuk, alinea, voorwoord enz. is.<br>
Daarom moet je eerst handmatig alle tekst verwijderen die je niet naar audio wilt converteren.**


<a id="instructions"></a>
### Instructies
1. **Repository klonen**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **ebook2videobook installeren / uitvoeren**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Opmerking voor MacOS-gebruikers: homebrew wordt geïnstalleerd om ontbrekende programma's te installeren.</i>
     
   - **Mac-launcher**  
     Dubbelklik op `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     of
     Dubbelklik op `ebook2videobook.cmd`

     <i>Opmerking voor Windows-gebruikers: scoop wordt geïnstalleerd om ontbrekende programma's te installeren zonder beheerdersrechten.</i>
   
1. **Open de web-app**: Klik op de URL in de terminal om toegang te krijgen tot de web-app en e-books te converteren. `http://localhost:7860/`
2. **Voor een openbare link**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (alle besturingssystemen, slechts eenmaal geïnstalleerd en met de Python van de map python_env)

> [!IMPORTANT]
**Als het script wordt gestopt en opnieuw uitgevoerd, moet je je Gradio-GUI-interface vernieuwen<br>
zodat de webpagina opnieuw verbinding kan maken met de nieuwe verbindings-socket.**

<a id="pip-install"></a>
### Installeren met pip/pipx
Een andere manier om ebook2videobook te installeren en te starten, zonder de repository te klonen: pip installeert het `ebook2videobook`-commando<br>
(alle besturingssystemen, elke versie van Python 3.8+). De gekloonde repository met zijn bovenstaande startscripts blijft op dezelfde manier werken.

1. **Installeer de opdracht** vanuit deze repository (nog niet op PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   of met uv
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   of met pit
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Installeer / Voer ebook2videobook uit**, met dezelfde opties als de startscripts:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Als het commando niet wordt gevonden (de scriptsmap van pip bevindt zich niet in je PATH): `python -m ebook2videobook`

- Bij de eerste start kopieert ebook2videobook naar `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` op Windows) en installeert het daar<br>
  met zijn opstartscript, precies zoals `./ebook2videobook.command` of `ebook2videobook.cmd` zou doen.
- Om een andere map te gebruiken, stel je `E2V_HOME` in vóór de eerste start en laat je deze instelling behouden voor de volgende starts<br>
  (d.w.z. `export E2V_HOME=/data/ebook2videobook` op Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` en vervolgens een nieuwe terminal op Windows).<br>
  Houd het pad kort: maximaal 98 tekens op Linux/MacOS, 179 op Windows, zie [Common Issues](#common-issues).
- Die map is een gewone ebook2videobook-map: `./ebook2videobook.command` (`./e2v.sh`) en `ebook2videobook.cmd` (`e2v.cmd`) werken er ook in.
- Als die map al een gekloond of gedownload ebook2videobook bevat, wordt het gestart zoals het is en verandert pip het nooit.
- Relatieve paden gegeven aan `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` en `--output_dir`<br>
  worden gelezen uit de map waar u het commando typt.
- Je hoeft je venv of conda env niet te deactiveren: ebook2videobook draait altijd in zijn eigen `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (optioneel met `--docker_mode compose` of `--docker_mode podman`)<br>
  bouwt de image vanuit die map. Voer ook de `docker run` / `docker compose`-opdrachten uit die het vanuit die map afdrukt:<br>
  hun `./ebooks`, `./audiobooks`... mounts en de compose-bestanden zijn er relatief aan. De image neemt dezelfde opties,<br>
  met paden in de container (`/app/...`), zie [Docker](#docker).
- **Update**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` of `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Bij de volgende start worden de app-bestanden bijgewerkt en blijven `python_env`, modellen, stemmen, audioboeken en alles wat je aan de map hebt toegevoegd, behouden.
- **Verwijderen**: `pip uninstall`, `pipx uninstall` of `uv tool uninstall` alleen verwijderen alleen de opdracht:<br>
  de map en de gigabytes aan modellen blijven bestaan. Verwijder eerst ebook2videobook met het commando zelf:
  1. Verplaats je audioboeken uit de submap `audiobooks` van de map: alles in de map wordt verwijderd.
  2. `ebook2videobook --uninstall`<br>
     Het voert het verwijderprogramma van de map uit, dat je vraagt om te bevestigen en vervolgens de snelkoppelingen en de geïnstalleerde programma's verwijdert<br>
     (vermeld in `.installed`) en de inhoud van de map, en verwijdert vervolgens de map.
  3. Voer het commando uit dat het laatst afdrukt om `ebook2videobook` zelf te verwijderen, wat afhangt van hoe je het hebt geïnstalleerd:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` of `pip uninstall ebook2videobook`.
  4. Als je Docker-images hebt gebouwd: `docker rmi ebook2videobook:<tag>` en `docker volume rm e2v_venvs`<br>
     (met Podman: `podman rmi localhost/ebook2videobook:<tag>` en `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Basisgebruik
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (alle besturingssystemen)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Pad naar je e-bookbestand
  - **[--voice]**: Bestandspad voor stemklonen (optioneel)
  - **[--language]**: Taalcode in ISO-639-3 (bijv.: ita voor Italiaans, eng voor Engels, deu voor Duits...).<br>
    De standaardtaal is eng en --language is optioneel voor de standaardtaal die is ingesteld in ./lib/lang.py.<br>
    De 2-letterige ISO-639-1-codes worden ook ondersteund.


<a id="example-of-custom-model-zip-upload"></a>
###  Voorbeeld van het uploaden van een aangepast model als zip
  (moet een .zip-bestand zijn met de verplichte modelbestanden. Voorbeeld voor XTTSv2: config.json, model.pth, vocab.json en ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Opmerking: de ref.wav van je aangepaste model is altijd de stem die voor de conversie wordt gekozen</i>
     
- **<custom_model_path>**: Pad naar het `model_name.zip`-bestand,
      dat (afhankelijk van de TTS-engine) alle verplichte bestanden moet bevatten<br>
      (zie ./lib/models.py).

<a id="storyboard"></a>
### Storyboard van de film
Van een e-book naar een film: een LLM leest het hele e-book en schrijft
   1. **de dialoog**: wie elke regel zegt, en welke woorden precies. De regels staan waar het e-book aanhalingstekens of streepjes heeft, in elke taal en ook als het vertaald is; de lezer van [E2A-SML](https://github.com/DrewThomasson/E2A-SML) vindt wie ze zegt.
      Al de rest is vertelling (voice-over).
      Het LLM leest niet elke taal even goed: je krijgt het te horen als het voor een derde van de regels of meer niemand vindt. Het kan niet zien wanneer een naam fout is, bekijk er een paar.
   2. **de personages**, elk een blad: namen, rol, geslacht, leeftijd, uiterlijk, karakter, stem, en wie het verhaal vertelt, als dat er een is.
      Het begint met wie spreekt. Wie nooit spreekt, staat erbij als het boek hem of haar vaak noemt of meer dan eens laat zien. De namen van de anderen worden gemeld als de lijst klaar is: een beeld kan ze nog steeds tonen, zonder blad of portret.
      De leeftijd is die welke het boek noemt, anders de waarschijnlijkste op grond van wat het vertelt: een jongen op school, de moeder van volwassen dochters. De stem en het portret worden daarmee gekozen: corrigeer hem op het blad als hij fout is.
   3. **de opzet**: de scènes, elk met wat er gebeurt, de plaats en hoe die eruitziet, de tijd, de stemming, wie er is en hoe ze gespeeld wordt:
      waar iedereen is, wat ze doen. Een lang gesprek op één plaats wordt in scènes van ongeveer 4 minuten geknipt, de film gaat zonder onderbreking van de ene naar de volgende.
      Zeg hoeveel minuten de film duurt: wat het verhaal het minst nodig heeft, wordt weggelaten, andere scènes worden ingekort, zoals een producent met een roman doet.
      Wat blijft, staat in de woorden van het e-book, niets wordt herschreven. Standaard blijft het hele e-book.
   4. **het script**: de shots van elke scène die blijft: wie te zien is, de kadrering en wat we zien terwijl de woorden klinken. Een shot duurt ongeveer 6 seconden, tot 10 tenzij één zin langer is.
      De tekst wordt geknipt waar een stem, een zin of een alinea eindigt, nooit door het LLM. Wie spreekt, komt uit de dialoog: elk shot heeft hoogstens één spreker, en zijn eigen geluid.

**Het type van het e-book** zegt hoe het gelezen wordt: de lijst naast **Storyboard**, of `--ebook_type`. Een handleiding heeft geen personages, een roman heeft geen stappen om te volgen.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Een essay en een technisch e-book hebben geen gesproken regels, ook niet als ze iemand citeren. Je kunt nog steeds een personage toevoegen met ✚. Hun beelden tonen niets om te lezen: een beeldmodel schrijft geen woord, getal of formule goed.
Het type geldt voor het hele e-book, niet voor een hoofdstuk: de personages en de plaatsen zijn overal dezelfde. De lijst onthoudt je keuze voor het volgende e-book. Met een ander type wordt het e-book opnieuw gelezen, alleen wat vastgezet is blijft; in een essay of een technisch e-book blijven de personages van daarvoor buiten de film, ze komen terug met een type dat er heeft.
Een project van vóór de types is een roman, het wordt niet opnieuw gelezen.

Daarna krijgt, zonder het LLM, elk personage dat spreekt **een stem** uit `voices/` van zijn leeftijd en geslacht, alleen voor zijn eigen woorden: `said Alice` blijft bij de voice-over, die de stem van het audioboek heeft.
Het personage dat het verhaal vertelt en de voice-over zijn dezelfde persoon: die krijgt een stem van zijn leeftijd en geslacht als je er geen hebt gegeven.
Alle TTS-engines werken, die welke een stem klonen geven het beste resultaat.

Dan tekent een beeldmodel **de beelden**, op deze machine: één van elk personage en elke plaats, en daaruit één van elk shot, zodat een gezicht, kleren en een kamer van het ene shot op het andere hetzelfde blijven, gezien van zo dichtbij als de kadrering zegt.
Het LLM schrijft in het Engels wat het beeldmodel leest.

Ten slotte wordt **de film** gemaakt met het audioboek, `<audiobook name>.movie.mp4` ernaast: het beeld van elk shot terwijl de woorden ervan gelezen worden, met een trage zoom of pan, het geluid, de hoofdstukken en de ondertitels, die ook in `<audiobook name>.movie.vtt` staan.
Hij heeft geen GPU nodig.

Met een GPU van 12 GB of meer kan een videomodel **de shots in beweging zetten**, elk vanuit zijn beeld: het personage dat je ziet spreken zegt zijn woorden, met de lippen op zijn stem, stil terwijl de verteller doorgaat (`said Alice`), en de andere shots bewegen zoals het LLM het schreef: een gebaar, bladeren, licht.

Zo gebruik je het:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     Zolang **Storyboard** aangevinkt is, kun je alleen een uitvoerformaat met video kiezen: `mp4`, `mov` of `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     De stijl is bioscoop, 3D-animatie, tekenfilm, een andere uit de lijst, of je eigen woorden in het Engels. Automatisch: het LLM kiest de stijl die bij het boek past.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     Het LLM, het beeldmodel en de grootte zijn voor allemaal hetzelfde: het LLM leest het hele e-book, een personage wordt door één model getekend, en een film heeft één grootte.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     De lengte is een schatting, 13 letters per seconde en een seconde stilte tussen twee shots: een trage stem maakt een langere film.
     Er vallen hele zinnen weg, nooit een deel ervan, en er wordt niets voor in de plaats geschreven: lees wat er overblijft van een scène die ertoe doet, een klein LLM kan weglaten waar een latere zin over gaat.
     Wat weggelaten is, wordt niet gelezen, niet getekend en staat niet in het audioboek, maar het blijft in het projectbestand: zet het terug wanneer je wilt, 🡆 maakt dan alleen wat ontbreekt.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ voegt een personage toe en 🗑 verwijdert er een. Een nieuwe lezing kan het terugvinden: vink liever **In the movie** uit om het voorgoed weg te laten.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Je kunt ze nog steeds corrigeren. Om er een opnieuw te laten lezen, 🗑 en dan ⇄.
     Sleep **je beeld van een personage** op zijn blad, en het ziet er in de hele film zo uit: zie **Je beelden** hieronder.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     De **plaats** van een scène is waar ze zich afspeelt, zoals het decor van een film. Alle scènes met dezelfde plaats delen haar uiterlijk en haar beeld: een correctie, of je eigen beeld ervan, verandert ze allemaal.
     Kies een andere plaats, of typ een nieuwe, om alleen deze scène te verplaatsen.
     **How it is played** is wat je van de acteurs vraagt: schrijf het op jouw manier, dan maakt de ⇄ van de scène haar shots er opnieuw uit.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Een tekst van het e-book kan een **prompt** zijn in plaats van een gesproken regel: kies 🎬 **Prompt** als stem van zijn shot. Zijn tekst is dan wat het beeld toont, en hoe het beweegt, zoveel seconden als je kiest, en niemand leest hem voor.
     In het e-book zelf, of in de hoofdstukken in de interface, doet `[prompt]...[/prompt]` rond een tekst hetzelfde, ook rond een tekst die je toevoegt: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     Het LLM vertaalt hem alleen naar het Engels.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Het audioboek heeft dezelfde stiltes, de ondertitels hebben daar niets.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Een personage of een plaats heeft één beeld voor elke stijl waarin het te zien is, met hetzelfde uiterlijk en dezelfde woorden. Je eigen beelden blijven in elke stijl zoals ze zijn.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Als de film gemaakt is, heeft ✎ beide voor het shot van de zin: ✔ behoudt ze, ⇄ maakt dit shot opnieuw.
     ✔ zonder wijziging geeft een andere opname.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Alles is zoals het voor het hele hoofdstuk was: de stemmen, de instellingen van de TTS-engine toen het geconverteerd werd, wat de hoofdpagina nu ook heeft, en de stijl.
     Het beeld wordt niet opnieuw getekend.
   - **Modus zonder interface**: dezelfde bladen staan in een projectbestand, `<ebook name>.story.json`
     De optie `--story` heeft een `--output_format` met video nodig: `mp4` (de standaard), `mov` of `webm`.
     1. Schrijf wie elke regel zegt en stop daar:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Corrigeer in `"dialogue"` de `"speaker"` van een regel: een personage, een nieuwe naam, `"?"` voor iemand zonder naam, of leeg voor de verteller. Voeg `"locked": true` toe om hem te behouden als het e-book opnieuw gelezen wordt.
        Laat zijn `"chapter"` en zijn `"spans"` staan, die zeggen waar hij in de tekst staat. Zodra er scènes zijn, verandert een spreker die in een shot gecorrigeerd is ook zijn regel, en omgekeerd.
        Schrijf dan de personages:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Bewerk het bestand: `"locked": true` behoudt een personage zoals het is, `"keep": false` laat het weg, `"narrator": true` is wie het verhaal vertelt (niemand: een voice-over).
        Alleen `"name"` is verplicht, je kunt het bestand dus ook zelf schrijven vóór de eerste keer.
     3. Schrijf de scènes en wat de film ervan heeft, en stop daar. `--movie_length` is hoeveel minuten hij ongeveer duurt, `0` of niets het hele e-book:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Elke scène heeft haar `"outline"`: `keep`, `shorten` of `leave_out`, en haar `"weight"`, wat het verhaal zonder haar verliest: `main`, `useful` of `extra`.
        Een andere lengte maakt de opzet opnieuw, dezelfde laat hem zoals je hem gecorrigeerd hebt.
        `"outline_locked": true` behoudt je keuze, wat de lengte ook is. In een in te korten scène laat `"keep": false` een shot weg. Zonder zulke shots kiest het LLM ze.
        `"movie_length"` in het bestand is hetzelfde als de optie.
     4. Schrijf de shots en stop daar. Een al gelezen tekst wordt niet opnieuw gelezen. Het script wordt ook geschreven om het te lezen, naast het projectbestand: `<ebook name>.fountain`.
        Een correctie hoort in het projectbestand, niet daar:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Bewerk de scènes: `"locked": true` behoudt er een zoals ze is. De tekst van een shot staat in zijn `"sentences"`, één per regel: verplaats een regel naar het shot ervoor of erna om te veranderen waar het begint, kopieer een shot en verdeel de regels om het in tweeën te knippen.
        `"kind"` is `narration`, `speech`, `thought` of `prompt`, `"speaker"` een personage of `"?"` voor iemand anders, `"spoken"` alleen de woorden die dit personage zegt, zonder de `said Alice` van de verteller (leeg: de hele tekst).
        Niemand leest een `prompt` voor, zijn tekst is wat het beeld toont, gedurende zijn `"seconds"` (1 tot 60, zonder 4 tot 8 naar de lengte van de tekst).
     6. Kies de stemmen en stop daar:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Bewerk de `"voices"`: `"file"` is een stem uit `voices/` (`eng/child/female/DaisyStudious.wav`), een audiobestand naast het projectbestand of het pad van een ander, opgeschoond zoals dat van `--voice`.
        Leeg: gelezen door de voice-over, het item met de naam `""`. `"locked": true` behoudt de stem als de leeftijd of het geslacht van het personage verandert.
        `"narrate_speeches": false` laat weg wat de voice-over binnen een gesproken regel zegt (`said Alice`): daar zijn alleen de woorden van de personages te horen.
        `"narrate": false` laat alle vertelling weg.
     8. Teken de personages en de plaatsen (`--story_step looks`), dan de shots (`--story_step images`). `--image_style` kiest de stijl:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` geeft sommige hoofdstukken iets anders: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        De nummers zijn de `"chapter"` van de scènes, de waarden die van `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` en `--ambience_volume`.
        Wat er niet staat, is zoals bij de film.
        Een personage of een plaats heeft zijn beeld in deze stijlen in zijn `"styled"`.
     9. De beelden staan naast het projectbestand, in `<ebook name>.story_pictures/`. Elk personage, elke plaats en elk shot heeft zijn `"picture"`:
        `"text"` is wat het beeldmodel ervan leest (de stijl, het uiterlijk, de plaats en de `"light"` van de scène komen er bij een shot bij), `"seed"` een ander getal voor een ander beeld, `"file"` kan een eigen beeld zijn, `"locked": true` behoudt het beeld dat er is.
        Alleen wat een correctie verandert, wordt opnieuw getekend: een nieuw uiterlijk van Alice, en de shots waarin ze te zien is.
        Om je beeld van een personage of een plaats al eerder te geven, volstaat een pad: `"picture": "alice.jpg"`, naast het projectbestand.
     10. Voer het opnieuw uit zonder `--story_step` voor het audioboek en zijn film, of voor alle stappen in één keer. `--movie_size` is `480p`, `720p`, `1080p` of `none` voor alleen het audioboek, `--image_model none` laat de beelden weg, en dus de film:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` zet de shots in beweging waarin je een personage ziet spreken, `all` ook de andere. Elk shot heeft zijn `"motion"`:
         `"mode"` is `auto`, `speaks`, `moves` of `still`, `"text"` wat er beweegt, in het Engels (leeg: het LLM schrijft het), `"seed"` een ander getal voor een andere opname.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Geef hem ook aan `--story_step images`, om deze teksten vóór de film te lezen en te corrigeren. Alleen wat veranderd is, wordt opnieuw gemaakt:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` zet muziek onder de stemmen, `ambience` de geluiden van de plaats, `all` beide. Geef hem aan `--story_step sounds` om ze te schrijven en te maken, en daar te stoppen.
         Elke scène heeft haar `"music"` en haar `"ambience"`: `"text"` is wat het geluidsmodel leest, in het Engels, `"seed"` een ander getal voor een andere, `"file"` kan een eigen bestand zijn, `"on": false`, of gewoon `"music": false`, laat het weg.
         `"music_style"`, `"music_volume"` en `"ambience_volume"` (procent) gelden voor de hele film, zoals `--music_style`, `--music_volume` en `--ambience_volume`, `"chapter_options"` geeft een hoofdstuk andere: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: gedownload bij het eerste gebruik (2,7 GB voor het kleinste) en uitgevoerd door llama.cpp op je GPU, of langzaam op de CPU. `--llm_model` kiest een ander, ook elk `.gguf`-bestand.
     Op een Mac met een Intel-CPU heeft llama.cpp geen pakket: het wordt de eerste keer gecompileerd, 5 tot 30 minuten, met de `cmake` die e2v installeert en de compiler van macOS (`xcode-select --install`).
     Een LLM is traag op deze machines, vooral met 8 GB RAM: een andere computer kan als server dienen, zie hieronder.
   - **Je beelden** van personages en plaatsen, JPEG, PNG of WebP: het LLM bekijkt elk beeld en schrijft wat het ziet, en die woorden, niet die van het blad, staan in de prompt van elk shot met dit personage of deze plaats.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` neemt het gezicht en het haar van je beeld van een personage, en heeft voor de kleren en de plaatsen alleen de woorden.
     Eén gezicht dat in de camera kijkt, niet te ver weg, werkt het best. Om te zien heeft het LLM nog een bestand nodig, dat de eerste keer gedownload wordt (0,7 GB voor het kleinste). Een eigen `.gguf`-bestand heeft zijn `mmproj`-bestand ernaast nodig, je eigen server een model dat beelden leest: zonder worden de woorden van het blad gebruikt en krijg je dat te horen.
   - **Je eigen LLM-server** (Ollama, LM Studio, vLLM, een cloud-API...): `--llm_url`, ook voor de webinterface. De tekst van het e-book, en je beelden van personages en plaatsen, worden naar die server gestuurd.
     Het eerste model ervan wordt gebruikt, `--llm_model` kiest een ander. Een API-sleutel hoort alleen in de omgeving, nooit op de opdrachtregel of in de interface: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Beeldmodel**: `--image_model`, gedownload bij het eerste gebruik. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) voor een GPU van 12 GB of meer behoudt de gezichten, de kleren en de plaatsen.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) voor een kleinere GPU of een CPU is eenvoudiger.
     Het behoudt het gezicht en het haar van elk personage, uit het portret dat het tekende of uit je beeld, met [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2,6 GB extra): teken een portret opnieuw tot het je bevalt, alle shots volgen het.
     De kleren en de plaatsen volgen alleen het beschreven uiterlijk, net als twee mensen van veraf, en drie of meer in een shot: hun gezichten zouden door elkaar lopen.
     Een lach of een schreeuw is zachter met een behouden gezicht. Op een CPU met 4 kernen duurt een beeld er ongeveer 30 seconden mee en 1,5 tot 4 minuten met `flux2-klein`: gebruik een GPU voor een hele roman.
   - **Film**: `--movie_size`, standaard 720p. Op een CPU met 4 kernen wordt hij ongeveer 6 keer sneller gemaakt dan hij duurt, `1080p` half zo snel. Een uur is ongeveer 0,5 GB, en nog eens zoveel in de map van de conversie, om een zin te corrigeren zonder alles opnieuw te maken.
     Een effen rand rond een schilderij wordt weggesneden. De beelden zijn ongeveer 1024 pixels breed: `1080p` geeft een vloeiendere film, geen scherpere. Shots van een scène die korter dan 2 seconden zijn, delen een beeld.
   - **Beweging**: `--movie_motion`, standaard geen. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB te downloaden) voor de personages die spreken, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) voor de andere shots, op een GPU van 12 GB of meer, en 32 GB RAM: ze lezen de stemmen en de teksten met een model van 18 GB, dat naar de schijf gaat als het geheugen krap is.
     Op een CPU werkt het, maar het duurt ongeveer een uur per seconde film.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Een gesproken regel duurt voor het model minstens 4,7 seconden, zelfs één woord. Een shot dat niet gemaakt kan worden, behoudt zijn trage zoom, de film stopt er nooit voor.
     Het spreekt het best met één persoon in beeld: bij twee kan de ander ook de lippen bewegen, kies `still` of `moves` voor dit shot.
   - **Geluid**: `--movie_sound`, standaard geen. De muziek komt van het model van de intermezzo's (`--interlude_model`), naar de stemming van de scène: de scènes van een hoofdstuk met dezelfde stemming delen er een.
     De sfeer komt van [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB te downloaden), naar haar plaats en haar tijd. Beide zakken voordat iemand spreekt en komen daarna terug, en maken plaats voor een intermezzo.
     In een lange scène rust de muziek nu en dan. Reken op een CPU met 4 kernen op ongeveer 2 minuten voor elk ervan, dezelfde wordt maar één keer gemaakt.
     Alleen de film heeft ze, het audioboek blijft zoals het is. Ze staan in `<ebook name>.story_sounds/`. Een geluid dat niet gemaakt kan worden, wordt weggelaten, de film stopt er nooit voor.

### Uitgebreide handleiding met een lijst van alle beschikbare parameters
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (alle besturingssystemen)
     ```bash
     ebook2videobook --help
     ```
   - **Of voor alle besturingssystemen**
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

OPMERKING: in gradio/gui-modus klik je gewoon op de [X] van de e-book-uploadcomponent om een lopende conversie te annuleren.
TIP: als er wat meer pauze nodig is, voeg dan '[pause:3]' toe voor 3 sec. enz.

<a id="docker"></a>
### Docker
1. **De repository klonen**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **De container bouwen**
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
4. **De container starten:**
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
- OPMERKING: MPS is niet beschikbaar in Docker, dus moet de CPU worden gebruikt
- OPMERKING: het genoemde volume `e2v_venvs` houdt de TTS-engines geïnstalleerd in hun eigen venv (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS enz.)
  tussen containerruns, zodat ze niet elke keer opnieuw worden geïnstalleerd. Om ze te resetten: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Hulpmiddelen
Zelfstandige hulpmiddelen, uitgevoerd met de eigen Python van e2v (`python_env`, aangemaakt bij de eerste start van e2v).

<a id="preload-models"></a>
### Modellen vooraf laden voor offline installaties: `tools/preload_models.py`
Downloadt elk model dat e2v gebruikt (TTS-engines en hun fine-tunes, stemconversie, stanza, pyannote, demucs,
stemisolatie, muzikale intermezzo's, het LLM, het beeldmodel en de videomodellen van het storyboard, argos-translate-pakketten, tesseract-gegevens, jieba en de stemmen) in één map, die
precies zo is opgebouwd als `./models`, bijvoorbeeld een USB-stick. Kopieer op de offline machine die map naar `./models` van e2v
en de map `voices` die ernaast is geschreven naar `./voices` van e2v.
Elke voltooide taak wordt vastgelegd in `<models_dir>/.e2a_downloads.json`: een nieuwe run slaat over wat klaar is en start
opnieuw wat werd onderbroken (ctrl-c, crash, losgekoppelde stick) nadat de gedeeltelijke bestanden zijn verwijderd.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` toont de taken en hun status (klaar, onderbroken, nog te doen) zonder iets te downloaden.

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
### Ebooks vertalen buiten e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Vertaalt EPUB/AZW3-bestanden, een hele map (`-r` voor de submappen) of een lijst met paden (`@list.txt`)
naar vertaalde ebooks, offline, met de Argos Translate-plugin voor calibre die wordt meegeleverd in
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Los van de audioboekconversie: het schrijft alleen ebooks.
Het vereist calibre (al nodig voor e2v) en draait op de `python_env` en argos-translate-pakketten van e2v:
een taalpaar dat e2v al gebruikt wordt niet opnieuw gedownload, een ontbrekend paar wordt bij het eerste gebruik gedownload.
De plugin wordt bij het eerste gebruik geïnstalleerd in het eigen calibre-profiel van e2v (`./run`), jouw calibre blijft onaangeroerd.
`--to fra,ara,spa` vertaalt in één keer naar meerdere talen, één ebook per taal, en `--to all` naar elke
taal die de brontaal bereikt (`--from`, anders de eigen taal van elk boek; met `--no_download` alleen geïnstalleerde taalparen).
`--list --from eng` toont de talen waarnaar Engels vertaalt (geïnstalleerd, downloadbaar, of via het Engels voor
een andere brontaal).
Andere formaten die `ebook-convert` van calibre leest (PDF, DOCX, MOBI, TXT, ...) worden één keer naar EPUB omgezet, vóór de
eerste taal, en als EPUB vertaald: `--from` is nodig wanneer ze geen taal vermelden, zoals vaak bij PDF en TXT.
Zonder `-o` of `--output_dir` wordt elke vertaling naast het boek opgeslagen als `<name>.<lang>.<ext>`,
en een boek waarvan de vertaling al bestaat wordt overgeslagen (`--overwrite` om het opnieuw te vertalen).
De launchers in de map `tools/` voeren `tools/translate_ebook/translate_ebook.py` uit met `python_env`, niets te activeren,
vanuit elke map (relatieve paden gelden vanaf de plek waar het wordt gestart):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Of rechtstreeks met de Python van `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Wordt het met een andere Python gestart,
     dan herstart het script zichzelf met die van `python_env`.
   - **Docker**: voer het uit in de e2v-container, bijv. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     met paden zoals de container ze ziet.
   - **Snelheid**: argostranslate draait op zijn eigen standaardinstellingen (CTranslate2 kiest de threads en het snelste rekentype,
     int8 op CPU), niet op de enkele thread in float32 van e2v. Stel `ARGOS_INTRA_THREADS` of `ARGOS_COMPUTE_TYPE` in om ze te overschrijven.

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
### Controleer een audioboek op hallucinaties: `tools/check_audiobook_hallucinations.py`
Geeft een lijst weer van de zinnen van een afgerond e2v-audioboek die hun tekst niet uitspreken: gebabbel, een woord of een zin die twee keer wordt uitgesproken
of overgeslagen, mompelt voor of na de tekst, een zin die veel te lang of te kort is voor de tekst (XTTS en de andere
autoregressieve engines doen het af en toe). Alleen rapporteren: het audioboek wordt niet gewijzigd, u beslist wat u opnieuw wilt doen.
Het leest de `.vtt` e2v-tekst naast elk audioboek (één cue per zin), transcribeert elke zin met
`facebook/mms-1b-all` (1162 talen, ongeveer 4 GB, bij eerste gebruik gedownload naar `./models/tts`) en vergelijkt de
letters van beide teksten, getranslitereerd, dus elk schrift werkt. De limieten komen uit het boek zelf (de medianen van al zijn
zinnen), namen of een moeilijke tekst verhogen ze voor het hele boek, terwijl een hallucinatie opvalt.
Zinnen van minder dan 10 letters en zinnen die nog steeds cijfers bevatten, worden alleen op lengte gecontroleerd, net als een taal die MMS niet kent.
Een ontbrekend woord van 5 letters of meer wordt opgemerkt (alle 19 in XTTS-zinnen worden voorgelezen met een woord weggelaten), eenmaal een kort venster
van de audio eromheen bevestigt dat het er niet is: de herkenner laat een woord weg aan het begin of het einde van een lange zin
dat het zelf hoort. Een ontbrekend woord van 3 of 4 letters is meestal niet het geval: de herkenner laat ook bij goede audio korte woorden weg.
Elke gemarkeerde zin wordt afgedrukt zodra deze wordt gevonden, en ze worden allemaal nogmaals in een tabel aan het einde weergegeven, opgedeeld per blok en
zinnummers zoals e2v ze nummert (vanaf 0). Elke zin met zijn probleem, zijn tekst, wat er in plaats daarvan werd gehoord en
de metingen ervan worden opgeslagen in `<audiobook>.hallucinations.json`. Terwijl het draait, wordt een zin beoordeeld op basis van de zinnen ervoor
het, de tabel over het hele boek: een zin die vroeg is afgedrukt, kan aan het einde worden gewist, de regel onder de tabel zegt dat. De nummers komen uit de `.vtt` (e2v benoemt elke cue `block <n> sentence <n>`); in een eerder gemaakt audioboek,
de blokken worden geteld vanaf de hoofdstukken, nadat een blok uit de conversie is weggelaten.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Een map controleert elk audioboek erin dat zijn `.vtt` heeft (alle delen van een opgesplitst audioboek).
   - `--language` is nodig voor een vertaald boek: de taalcode ervan geeft de taal van het e-book aan.
   - **Apparaat**: `--device` neemt de namen van e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` of `jetson` (halve precisie op
     de GPU's, maar MPS). Standaard is het degene waarvoor e2v is geïnstalleerd, en de cpu wanneer die niet kan worden gebruikt.
   - **Snelheid**: 7,6 minuten audio kostte 2,3 tot 5,4 minuten op 4 CPU-cores. Een GPU is de beste keuze voor een heel boek.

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
### Een hoofdstuk van het storyboard in een video veranderen: `tools/chapter2video/chapter2video.py` (prototype)
Maakt de film van één hoofdstuk van het [storyboard](#storyboard) zonder het hele e-book te converteren, om er stemmen en beelden op uit te proberen: één stem per personage, één beeld per shot met een trage zoom of pan, uitschakelbare ondertitels.
Het leest `<ebook name>.story.json`, gecorrigeerd of niet: wie spreekt, de shots en wat ze tonen, komt daarvandaan.
Modellen en pakketten worden bij het eerste gebruik gedownload.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Hij wordt samengesteld zoals de film van een heel e-book, elk beeld wisselt als zijn shot begint.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - In één keer: krijgt het een e-book in plaats van het storyboard, dan laat het e2v eerst het storyboard schrijven (het hele e-book wordt gelezen).
   - Om een spreker, een shot of een uiterlijk te corrigeren, bewerk je het storyboard in de webinterface of met de hand, ook wat het beeldmodel leest (`"picture"`).
     De stemmen staan in `voices.json`, in de werkmap (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` schrijft beide en stopt. Start dezelfde opdracht opnieuw en alleen wat op een correctie volgt, wordt overgedaan.
   - Een gecorrigeerd beeld wordt alleen opnieuw getekend. Bij een gecorrigeerde stem, spreker of zin wordt het hele hoofdstuk opnieuw ingesproken.
   - Een stem of een Engelse tekst die je gecorrigeerd hebt, blijft tot het blad of het shot waar hij vandaan komt in het storyboard verandert.
   - Een personage met `"keep": false` wordt niet getekend en krijgt geen stem. Iemand die het storyboard niet noemt (`?`), wordt door de verteller gelezen.
   - Shots korter dan `--min_shot` seconden delen het beeld van hun buren in de scène.
   - **Snelheid**: op 4 CPU-kernen kostte een hoofdstuk van 110 woorden (een video van 1 minuut) 8 minuten voor het storyboard, 2 tot 3 voor de Engelse teksten, 5 voor de stemmen (XTTS) en 20 tot 30 seconden per beeld met `dreamshaper-lcm`; `flux2-klein` heeft er 1,5 tot 4 minuten voor elk nodig.
     Voor een echt hoofdstuk is een GPU de juiste keuze.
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
## Gekloonde stemmen
U kunt spraakaudio uploaden in elk van de ondersteunde audioformaten, de ideale duur is ongeveer 1 tot 5 mn.
Het maakt niet uit of de opname een lawaaierige achtergrond heeft of dat er muziek overheen wordt afgespeeld — E2V zal de stem voor u opruimen.
De achtergrond wordt standaard verwijderd door demucs (htdemucs) of door de [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
op audio.cpp met `default_voice_separation_engine = 'voice_isolator'` in `lib/conf.py` (demucs neemt het over als het niet kan draaien).

De ingebouwde lijst met gekloonde stemmen is voornamelijk in het Engels. Als u wilt dat stemmen in andere talen officieel worden
toegevoegd aan de lijst, neem dan contact met ons op en we zullen ze na beoordeling toevoegen.

<a id="fine-tuned-tts-models"></a>
## Fijnafgestelde (fine-tuned) TTS-modellen
<a id="fine-tune-your-own-tts-model"></a>
#### Verfijn je eigen TTS-model

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Ruis verwijderen uit trainingsdata

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Collectie van fijnafgestelde TTS-modellen

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Voor een aangepast XTTSv2-model is een referentie-audiofragment van de stem verplicht:

## Je eigen Ebook2Videobook-aanpassing
Je bent vrij om libs/conf.py aan te passen om de gewenste instellingen toe te voegen of te verwijderen. Als je dit van plan bent, maak dan gewoon
een kopie van de originele conf.py, zodat je bij elke ebook2videobook-update je gewijzigde conf.py kunt back-uppen en de
originele kunt terugzetten. Je moet hetzelfde proces plannen voor models.py. Als je van je eigen aangepaste model
een officieel fijnafgesteld ebook2videobook-model wilt maken, neem dan contact met ons op en we voegen het toe aan de presetlijst.

<a id="reverting-to-older-versions"></a>
## Terugkeren naar oudere versies
Releases zijn te vinden -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Veelvoorkomende problemen:
- Mijn NVIDIA/ROCm/XPU/MPS-GPU wordt niet gedetecteerd?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  De CPU is traag (beter op een server-SMP-CPU), terwijl de GPU een bijna realtime conversie kan bereiken.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Het heeft echter geen zero-shot stemklonen, en de stemmen zijn van Siri-kwaliteit, maar het is veel sneller op de CPU).
- "Ik heb problemen met afhankelijkheden" - Gebruik gewoon Docker, het is volledig zelfstandig en heeft een headless-modus,
   voeg de parameter  toe aan het einde van het docker run-commando voor meer informatie. `--help`
- "Ik heb een probleem met afgekapte audio!" - MAAK HIER ALSJEBLIEFT EEN ISSUE VAN,
   we spreken niet elke taal en hebben advies van gebruikers nodig om de logica voor het splitsen van zinnen te verfijnen.😊
- "Het pad van deze ebook2videobook-map is te lang", of stopt Piper met `Error processing file '.../phontab'`?
   Piper leest zijn espeak-ng-gegevens van `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` op Windows) en kan het niet openen na 159 bytes (229 op Windows),<br>
   dus het mappad zelf mag maximaal 98 tekens zijn op Linux/MacOS, 179 op Windows (een niet-ASCII-teken telt voor 2 tot 4).<br>
   De startscripts controleren het bij elke start, voordat er iets wordt geïnstalleerd, en stoppen in een langere map, ook een geïnstalleerde.<br>
   Verplaats de map naar een korter pad, de `python_env` en modellen worden mee verplaatst (pip / pipx / Nix: stel vervolgens `E2V_HOME` in op het nieuwe pad).

## Wegenkaart
- Alle functies open voor publieke bijdragen ⭐
- Alle hulp van mensen die een van de ondersteunde talen spreken om ons te helpen de modellen te verbeteren ⭐
- [x] Blokken/hoofdstukken bekijken voordat de conversie start
- [x] Bewerken per geconverteerde zin voor chirurgische tekstwijziging
- [x] Genereer muziekintro's, intermezzo's en eindes; bewerk intermezzo's en eindes
- [x] SML-tag-integratie voor stem, pauze, onderbreking en meer wijzigingen
- [x] Info over de parameters -h -help in verschillende talen
- [x] OCR-scanning voor PDF / JPG / BMP / PNG / TIFF
- [x] Notebooks-map [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Ervoor zorgen dat het splitsen van Chinese tekst geen woorden splitst en de timing van pauzes verbeteren [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker opstellen
- [x] Podman componeren
- [x] Kaggle-notebook
- [x] Google Colab-notebook
- [x] Audiobookshelf-integratie
- [x] Optie voor e-bookvertaling
- [x] Keuzes voor uitvoerformaat
- [x] Conversie met multiprocessing
- [x] Batchconversie van een e-bookmap
- [x] GPU-apparaatdetectie
- [x] Denoise elke achtergrondreferentie-audio voor het uploaden van stemklonen
- [x] Aangepaste verfijnde modelupload

#### Verzoeken van gbruikers
- [ ] Een Europees-Portugees taalmodel toevoegen voor ten minste xttsv2, fairseq, vits, piper (hulp welkom)
- [ ] Een Sindhi-taalmodel toevoegen voor ten minste xttsv2, fairseq, vits, piper (hulp welkom)

#### TTS-motoren
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Vis-spraak / Vis-audio (https://github.com/fishaudio/fish-speech)[cite: 1]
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
- [x] Boerenkool TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), gewichten CC BY-NC 4.0 (alleen voor niet-commercieel gebruik)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Kletskous (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Punten TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Mos TTS Lokaal / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NieuweTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradium-fonon (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertonica (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Schildpad (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Schors (https://github.com/suno-ai/bark)[cite: 1]
- [x] JeTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini op audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Readme-vertaling
- [x] Arabisch (ara)
- [x] Chinees (zho)
- [x] Engels (ENG)
- [x] Spaans (spa)
- [x] Frans (fra)
- [x] Duits (deu)
- [x] Italiaans (ita)
- [x] Portugees (por)
- [x] Pools (pol)
- [x] Turks (tur)
- [x] Russisch (rus)
- [x] Nederlands (nld)
- [x] Tsjechisch (ces)
- [x] Japans (jpn)
- [x] Hindi (hin)
- [x] Bengaals (ben)
- [x] Hongaars (hun)
- [x] Koreaans (kor)
- [x] Vietnamees (Vie)
- [x] Zweeds (swe)
- [x] Perzisch (fas)
- [x] Yoruba (yor)
- [x] Swahili (swa)
- [x] Indonesisch (ind)
- [x] Slowaaks (slk)
- [x] Kroatisch (hrv)

#### Compatibiliteit met OS
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (niet ondersteund)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac met Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Bijdragen
Lees [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Python-code-normalisatieregels voordat u een probleem of een pull-verzoek opent,
vertakkings- en pull-aanvraagworkflow, GUI-legenda's en README-vertalingen, het toevoegen van een TTS-engine, testen.

## Hardwaredonatie voor bètatests gezocht
We accepteren elk soort hardware om onze ontwikkeling te testen, zoals:
- Nvidia ondersteunende cuda >= 11,8
- XPU INTEL-kaarten
- ROCm AMD-kaarten die ROCm ondersteunen >=5,7
- Laptop HP Fury G10/G11 of Dell 7780 I7 of I9

## Dankwoord
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Een deep learning-toolkit voor tekst-naar-spraak, beproefd in onderzoek en productie.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Snelle en lokale neurale tekst-naar-spraak-engine.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml inferentiecode voor Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- ggml-inferentiecode voor Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Een alles-in-één, pure C++ inferentie-engine voor audiomodellen, aangedreven door ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Het muziekmodel van Google Magenta, gebruikt voor de intermezzo's naast MusicGen (gewichten CC BY 4.0).

<a id="special-thanks"></a>
## Speciale dank
Aan alle financiële en code-bijdragers helpt elke bijdrage en suggestie om de kwaliteit van E2V te verbeteren.