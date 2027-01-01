<a id="ebook2videobook"></a>
# 📚 Z e-knihy na audioknihu (E2V)
> [!NOTE]
**Skorý vývoj: ebook2videobook robí z e-knihy film, pozri [Storyboard of the movie](#storyboard).**<br>
Vychádza z [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, ktorého autorom je Drew Thomasson a prispievatelia (Apache 2.0),<br>
a stále robí všetko to, čo ebook2audiobook: z e-knihy audioknihu. Väčšina toho, čo nasleduje, opisuje práve to.<br>
Zatiaľ nie je na PyPI ani na Docker Hube: nainštalujte ho z tohto repozitára a Docker image zostavte lokálne.

CPU/GPU prevodník z e-knihy na audioknihu s kapitolami a metadátami<br/>
s využitím pokročilých TTS enginov a mnohého ďalšieho.<br/>
Podporuje klonovanie hlasu a 1696 jazykov!
> [!IMPORTANT]
**Tento nástroj je určený len na použitie s e-knihami bez DRM, získanými legálne.** <br>
Autori nenesú zodpovednosť za akékoľvek zneužitie tohto softvéru ani za prípadné právne následky. <br>
Používajte tento nástroj zodpovedne a v súlade so všetkými platnými zákonmi.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Vďaka podpore vývojárov ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Spustiť lokálne
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)pokyny).
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Spustenie vzdialene
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Grafické rozhranie (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Kliknite pre zobrazenie obrázkov webového GUI</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Ukážky

**Ukážka nového predvoleného hlasu**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Viac ukážok</summary>

**Hlas ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Hlas daždivého dňa**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Hlas Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Hlas Davida Attenborougha** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Príklad**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Obsah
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
## Funkcie
- 🔧 **Podporované nástroje TTS**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Prevod viacerých formátov súborov**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Textové pole** na priamy prevod krátkeho textu na zvuk
- 🔍 **OCR skenovanie** pre súbory s textovými stránkami vo forme obrázkov
- 🔊 **Vysokokvalitný prevod textu na reč**, od takmer reálneho času po takmer skutočný hlas
- 🗣️ **Voliteľné klonovanie hlasu** pomocou vlastného hlasového súboru
- 🌐 **Podporuje 1 696 jazykov** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Vhodné pre obmedzené zdroje** — beží na **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Výstupné formáty audioknihy**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Film z e-knihy** (`mp4`), vytvorený spolu s audioknihou: obrázky záberov v pomalom pohybe, alebo rozhýbané video modelom s perami podľa hlasu (GPU), hlasy, kapitoly a titulky ([see below](#storyboard))
- 🧠 **Podpora SML tagov** — jemné ovládanie prerušení, páuz, prepínania hlasu a ďalšieho ([see below](#sml-tags-available))
- 🧩 **Voliteľný vlastný model** pomocou vášho vlastného natrénovaného modelu (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Doladené prednastavené modely** natrénované tímom E2V<br/>
     <i>(Kontaktujte nás, ak potrebujete ďalšie doladené modely, alebo ak chcete zdieľať tie svoje v oficiálnom zozname predvolieb)</i>


<a id="hardware-requirements"></a>
##  Hardvérové požiadavky
- 2 GB RAM min., 8 GB odporúčané.
- 1 GB VRAM min., 4 GB odporúčané.
- Povolená virtualizácia pri spustení vo Windows (iba Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Moderné TTS enginy sú na CPU veľmi pomalé, používajte teda TTS nižšej kvality ako YourTTS, Tacotron2 atď.</i>

<a id="supported-languages"></a>
## Podporované jazyky
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Podporované formáty e-kníh
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Najlepšie výsledky**: `.epub` alebo `.mobi` pre automatickú detekciu kapitol

<a id="output-and-process-formats"></a>
## Formáty výstupu a spracovania
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Formát spracovania je možné zmeniť v lib/conf.py

## Dostupné SML tagy
- `[break]` — ticho (náhodný rozsah **0.3–0.6 sec.**)
- `[pause]` — ticho (náhodný rozsah **1.0–1.6 sec.**)
- `[pause:N]` — pevná pauza (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — prepne z predvoleného hlasu alebo z hlasu vybraného v GUI/CLI. `[voice:none]...[/voice]` — vstavaný hlas modelu, ak nejaký má
- `[prompt]...[/prompt]` — text sa nečíta, je to prompt pre obrázok filmu a pre jeho pohyb. `[prompt:N]...[/prompt]` — to isté, na obrazovke počas **N s**
- `[emotion:sadness]...[/emotion]` – len Zonos2 a Zonos3: emócia pre pasáž (radosť, smútok, znechutenie, strach, prekvapenie, hnev, iné, neutrálne; Zonos3 tiež pokoj, zmätenosť) alebo kombinácia ako `[emotion:sadness=0.7,neutral=0.3]`; ostatné nástroje ju ignorujú

**Pozrite si náš ďalší repozitár venovaný automatickému pridávaniu SML do vašej e-knihy -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Skôr než nahlásite problém s inštaláciou alebo chybu, dôkladne prehľadajte záložku otvorených a uzavretých issues<br>
aby ste sa uistili, že váš problém ešte neexistuje.**

>[!NOTE]
**Formát EPUB postráda akúkoľvek štandardnú štruktúru definujúcu, čo je kapitola, odsek, predslov atď.<br>
Preto by ste mali najprv ručne odstrániť všetok text, ktorý nechcete prevádzať na zvuk.**


<a id="instructions"></a>
### Pokyny
1. **Naklonujte repozitár**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Nainštalujte / Spustite ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Poznámka pre používateľov MacOS: na inštaláciu chýbajúcich programov sa inštaluje homebrew.</i>
     
   - **Spúšťač pre Mac**  
     Dvakrát kliknite na `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     alebo
     Dvakrát kliknite na `ebook2videobook.cmd`

     <i>Poznámka pre používateľov Windows: na inštaláciu chýbajúcich programov bez administrátorských oprávnení sa inštaluje scoop.</i>
   
1. **Otvorte webovú aplikáciu**: Kliknite na adresu URL uvedenú v termináli pre prístup k webovej aplikácii a prevod e-kníh. `http://localhost:7860/`
2. **Pre verejný odkaz**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (všetky OS, iba raz nainštalované a s pythonom v priečinku python_env)

> [!IMPORTANT]
**Ak je skript zastavený a znovu spustený, musíte obnoviť svoje grafické rozhranie Gradio<br>
aby sa webová stránka mohla znovu pripojiť k novému pripojovaciemu socketu.**

<a id="pip-install"></a>
### Inštalácia pomocou nástroja pip/pipx
Ďalší spôsob inštalácie a spustenia nástroja ebook2videobook bez klonovania repozitára: pip nainštaluje príkaz `ebook2videobook`<br>
(všetky operačné systémy, akákoľvek verzia Pythonu 3.8 a novšia). Klonovaný repozitár s vyššie uvedenými spúšťacími skriptmi naďalej funguje rovnakým spôsobom.

1. **Nainštalujte príkaz** z tohto repozitára (zatiaľ nie je na PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   alebo s UV žiarením
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   alebo s semenom
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Nainštalujte/spustite nástroj ebook2videobook** s rovnakými možnosťami ako spustiteľné skripty:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Ak sa príkaz nenašiel (priečinok so skriptmi nástroja pip nie je vo vašej premennej PATH): `python -m ebook2videobook`

- Pri prvom spustení sa ebook2videobook skopíruje do priečinka `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` v systéme Windows) a nainštaluje sa tam<br>
  so svojím spúšťacím skriptom, presne tak, ako by to urobili `./ebook2videobook.command` alebo `ebook2videobook.cmd`.
- Ak chcete použiť iný priečinok, nastavte `E2V_HOME` pred prvým spustením a ponechajte ho nastavený aj pre ďalšie spustenia.<br>
  (t. j. `export E2V_HOME=/data/ebook2videobook` v systéme Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` a potom nový terminál v systéme Windows).<br>
  Zabezpečte, aby bola jeho cesta krátka: maximálne 98 znakov v systéme Linux/MacOS, 179 znakov v systéme Windows, pozri [Common Issues](#common-issues).
- Tento priečinok je bežný priečinok ebook2videobook: `./ebook2videobook.command` (`./e2v.sh`) a `ebook2videobook.cmd` (`e2v.cmd`) v ňom tiež fungujú.
- Ak sa v tomto priečinku už nachádza klonovaná alebo stiahnutá kniha ebook2videobook, spustí sa tak, ako je, a nástroj pip ju nikdy nezmení.
- Relatívne cesty zadané pre `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` a `--output_dir`<br>
  sa načítajú z priečinka, v ktorom zadáte príkaz.
- Nie je potrebné deaktivovať vaše prostredie venv alebo conda env: ebook2videobook vždy beží vo svojom vlastnom prostredí `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (voliteľne s `--docker_mode compose` alebo `--docker_mode podman`)<br>
  vytvorí obraz z tohto priečinka. Spustite príkazy `docker run` / `docker compose`, ktoré sa zobrazia aj z tohto priečinka:<br>
  ich `./ebooks`, `./audiobooks`... pripojenia a súbory Compose sú k nim relatívne. Obrázok používa rovnaké možnosti,<br>
  s cestami vo vnútri kontajnera (`/app/...`), pozri [Docker](#docker).
- **Aktualizácia**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` alebo `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Pri ďalšom spustení sa aktualizujú súbory aplikácie a zachovajú sa `python_env`, modely, hlasy, audioknihy a všetko, čo ste pridali do priečinka.
- **Odinštalovať**: `pip uninstall`, `pipx uninstall` alebo `uv tool uninstall` odstráni iba príkaz:<br>
  Priečinok a jeho gigabajty modelov zostávajú. Najskôr odinštalujte nástroj ebook2videobook pomocou samotného príkazu:
  1. Presuňte svoje audioknihy z podsložky `audiobooks` tejto zložky: všetko v tejto zložke sa odstráni.
  2. `ebook2videobook --uninstall`<br>
     Spustí sa odinštalátor priečinka, ktorý vás požiada o potvrdenie a potom odstráni skratky a programy, ktoré nainštaloval<br>.
     (uvedené v `.installed`) a obsah priečinka, potom priečinok odstráni.
  3. Spustite príkaz, ktorý sa zobrazí ako posledný, aby ste odstránili samotný nástroj `ebook2videobook`. Spôsob odstránenia závisí od toho, ako ste ho nainštalovali:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` alebo `pip uninstall ebook2videobook`.
  4. Ak ste vytvorili obrazy Docker: `docker rmi ebook2videobook:<tag>` a `docker volume rm e2v_venvs`<br>
     (s Podmanom: `podman rmi localhost/ebook2videobook:<tag>` a `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Základné použitie
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (všetky OS)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Cesta k súboru vašej e-knihy
  - **[--voice]**: Cesta k súboru pre klonovanie hlasu (voliteľné)
  - **[--language]**: Kód jazyka v ISO-639-3 (napr.: ita pre taliančinu, eng pre angličtinu, deu pre nemčinu...).<br>
    Predvolený jazyk je eng a --language je voliteľný pre predvolený jazyk nastavený v ./lib/lang.py.<br>
    Podporované sú aj dvojpísmenové kódy ISO-639-1.


<a id="example-of-custom-model-zip-upload"></a>
###  Príklad nahratia vlastného modelu v zipe
  (musí ísť o súbor .zip obsahujúci povinné súbory modelu. Príklad pre XTTSv2: config.json, model.pth, vocab.json a ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Poznámka: ref.wav vášho vlastného modelu je vždy hlas zvolený na prevod</i>
     
- **<custom_model_path>**: Cesta k súboru `model_name.zip`,
      ktorý musí obsahovať (podľa TTS enginu) všetky povinné súbory<br>
      (pozri ./lib/models.py).

<a id="storyboard"></a>
### Storyboard filmu
Od e-knihy k filmu: LLM prečíta celú e-knihu a napíše
   1. **jej dialógy**: kto hovorí každú repliku a ktoré slová presne. Repliky sú tam, kde má e-kniha úvodzovky alebo pomlčky, v akomkoľvek jazyku a aj v preklade; čítačka z [E2A-SML](https://github.com/DrewThomasson/E2A-SML) zistí, kto ich hovorí.
      Všetko ostatné je rozprávanie (hlas mimo obrazu).
      LLM nečíta všetky jazyky rovnako dobre: dozviete sa, keď pri tretine replík alebo viac nikoho nenájde. Nevie rozpoznať, kedy je meno nesprávne, na niekoľko sa pozrite.
   2. **jej postavy**, každá na svojom liste: mená, rola, pohlavie, vek, vzhľad, povaha, hlas a ktorá rozpráva príbeh, ak niektorá.
      Začína tými, ktorí hovoria. Kto nikdy nehovorí, je v zozname, keď ho kniha často menuje alebo ukazuje viac ako raz. Mená ostatných sa oznámia, keď je zoznam hotový: obrázok ich stále môže ukázať, bez listu aj bez portrétu.
      Vek je ten, ktorý kniha uvádza, inak najpravdepodobnejší podľa toho, čo hovorí: chlapec v škole, matka dospelých dcér. Hlas a portrét sa vyberajú podľa neho: opravte ho na liste, keď je nesprávny.
   3. **jej osnovu**: scény, každú s tým, čo sa v nej deje, jej miesto a ako vyzerá, čas, náladu, kto tam je a ako sa hrá:
      kde kto je, čo robí. Dlhý rozhovor na jednom mieste sa delí na scény po približne 4 minútach, film prechádza z jednej do druhej bez prerušenia.
      Povedzte, koľko minút film trvá: čo príbeh potrebuje najmenej, sa vynechá, iné scény sa skrátia, ako to robí producent s románom.
      Čo zostane, je slovami e-knihy, nič sa neprepisuje. Predvolene zostáva celá e-kniha.
   4. **jej scenár**: zábery každej scény, ktorá zostane: koho vidno, rámovanie a čo vidíme, keď znejú slová. Záber trvá asi 6 sekúnd, až 10, ak len jedna veta nie je dlhšia.
      Text sa strihá tam, kde sa končí hlas, veta alebo odsek, nikdy ho nestrihá LLM. Kto hovorí, vychádza z dialógov: každý záber má najviac jedného hovoriaceho a vlastný zvuk.

**Druh e-knihy** hovorí, ako sa číta: zoznam vedľa **Storyboard** alebo `--ebook_type`. Príručka nemá postavy, román nemá kroky, podľa ktorých sa postupuje.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Esej a technická e-kniha nemajú prehovory, ani keď niekoho citujú. Postavu môžete napriek tomu pridať pomocou ✚. Ich obrázky neukazujú nič na čítanie: obrazový model nenapíše správne žiadne slovo, číslo ani vzorec.
Druh platí pre celú e-knihu, nie pre kapitolu: jej postavy a miesta sú všade rovnaké. Zoznam si vašu voľbu pamätá pre ďalšiu e-knihu. S iným druhom sa e-kniha číta znova, zostane len to, čo je uzamknuté; v eseji alebo technickej e-knihe sa predošlé postavy z filmu vynechajú, vrátia sa s druhom, ktorý postavy má.
Projekt vytvorený skôr, než druhy existovali, je román, znova sa nečíta.

Potom, bez LLM, dostane každá hovoriaca postava **hlas** z `voices/` podľa svojho veku a pohlavia, len pre vlastné slová: `said Alice` zostáva hlasu mimo obrazu, ktorý má hlas audioknihy.
Postava, ktorá rozpráva príbeh, a hlas mimo obrazu sú tá istá osoba: dostane hlas podľa svojho veku a pohlavia, keď ste žiadny nezadali.
Fungujú všetky TTS enginy, najlepší výsledok dávajú tie, ktoré hlas klonujú.

Potom obrazový model nakreslí **jej obrázky**, na tomto počítači: jeden pre každú postavu a miesto a z nich jeden pre každý záber, takže tvár, oblečenie a izba zostávajú od záberu k záberu rovnaké, videné tak zblízka, ako hovorí rámovanie.
LLM píše po anglicky to, čo číta obrazový model.

Nakoniec sa spolu s audioknihou vytvorí **film**, `<audiobook name>.movie.mp4` vedľa nej: obrázok každého záberu, kým sa čítajú jeho slová, s pomalým zoomom alebo panorámou, zvuk, kapitoly a titulky, ktoré sú aj v `<audiobook name>.movie.vtt`.
Nepotrebuje GPU.

S GPU s 12 GB alebo viac môže video model **uviesť zábery do pohybu**, každý z jeho obrázka: postava, ktorú vidno hovoriť, hovorí svoje slová, s perami podľa svojho hlasu, nehybná, keď pokračuje rozprávač (`said Alice`), a ostatné zábery sa hýbu tak, ako to napísal LLM: gesto, lístie, svetlo.

Ako sa to používa:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     Keď je **Storyboard** zaškrtnutý, môžete vybrať len výstupný formát s videom: `mp4`, `mov` alebo `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Štýl je hraný film, 3D animácia, kreslený film, ktorýkoľvek iný zo zoznamu, alebo vaše vlastné slová v angličtine. Automaticky: LLM vyberie ten, ktorý sa ku knihe hodí.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, obrazový model a veľkosť sú pre všetky rovnaké: LLM číta celú e-knihu, postavu kreslí jeden model a film má jednu veľkosť.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Dĺžka je odhad, 13 písmen za sekundu a sekunda ticha medzi dvoma zábermi: pomalý hlas robí film dlhším.
     Vypadávajú celé vety, nikdy ich časť, a na ich miesto sa nič nepíše: prečítajte si, čo zostalo z dôležitej scény, malý LLM môže vynechať niečo, o čom hovorí neskoršia veta.
     Čo je vynechané, sa nečíta, nekreslí ani nie je v audioknihe, ale zostáva v súbore projektu: vráťte to, kedykoľvek chcete, 🡆 potom urobí len to, čo chýba.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ pridá postavu a 🗑 ju zmaže. Ďalšie čítanie ju môže znova nájsť: radšej zrušte zaškrtnutie **In the movie**, aby ste ju vynechali nadobro.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Stále ich môžete opravovať. Aby sa niektorá prečítala znova, 🗑 a potom ⇄.
     Presuňte **svoj obrázok postavy** na jej list a bude tak vyzerať v celom filme: pozri **Vaše obrázky** nižšie.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **Miesto** scény je tam, kde sa odohráva, ako filmová kulisa. Všetky scény s rovnakým miestom zdieľajú jeho vzhľad a jeho obrázok: oprava alebo váš vlastný obrázok miesta ich zmení všetky.
     Vyberte iné miesto alebo napíšte nové, aby ste presunuli len túto scénu.
     **How it is played** je to, čo chcete od hercov: napíšte to po svojom a ⇄ pri scéne z toho jej zábery urobí znova.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Text e-knihy môže byť **prompt** namiesto prehovoru: ako hlas jeho záberu vyberte 🎬 **Prompt**. Jeho text je potom to, čo obrázok ukazuje a ako sa hýbe, toľko sekúnd, koľko zvolíte, a nikto ho nečíta.
     V samotnej e-knihe alebo v jej kapitolách v rozhraní robí `[prompt]...[/prompt]` okolo textu to isté, aj okolo textu, ktorý pridáte: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM ho len preloží do angličtiny.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Audiokniha má rovnaké ticho, titulky tam nemajú nič.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Postava alebo miesto má jeden obrázok pre každý štýl, v ktorom ho vidno, s rovnakým vzhľadom a rovnakými slovami. Vaše vlastné obrázky zostávajú v každom štýle také, aké sú.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Keď je film hotový, má ✎ oboje pre záber danej vety: ✔ to ponechá, ⇄ urobí tento záber znova.
     ✔ bez zmeny dá ďalší pokus.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Všetko je tak, ako to bolo pre celú kapitolu: jej hlasy, nastavenia TTS enginu v čase konverzie, nech má hlavná stránka teraz čokoľvek, a jej štýl.
     Obrázok sa znova nekreslí.
   - **Režim bez rozhrania**: rovnaké listy sú v súbore projektu, `<ebook name>.story.json`
     Voľba `--story` potrebuje `--output_format` s videom: `mp4` (predvolený), `mov` alebo `webm`.
     1. Napíšte, kto hovorí každú repliku, a tam skončite:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        V `"dialogue"` opravte `"speaker"` repliky: postava, nové meno, `"?"` pre niekoho bez mena, alebo prázdne pre rozprávača. Pridajte `"locked": true`, aby zostala, keď sa e-kniha číta znova.
        Nechajte jej `"chapter"` a jej `"spans"`, ktoré hovoria, kde v texte je. Keď už existujú scény, hovoriaci opravený v zábere zmení aj svoju repliku a naopak.
        Potom napíšte postavy:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Upravte súbor: `"locked": true` ponechá postavu, aká je, `"keep": false` ju vynechá, `"narrator": true` je tá, ktorá rozpráva príbeh (žiadna: hlas mimo obrazu).
        Povinné je len `"name"`, takže súbor môžete pred prvým spustením napísať aj sami.
     3. Napíšte scény a čo z nich film má, a tam skončite. `--movie_length` je, koľko minút približne trvá, `0` alebo nič celá e-kniha:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Každá scéna má svoje `"outline"`: `keep`, `shorten` alebo `leave_out`, a svoje `"weight"`, teda čo príbeh bez nej stratí: `main`, `useful` alebo `extra`.
        Iná dĺžka urobí osnovu znova, rovnaká ju nechá tak, ako ste ju opravili.
        `"outline_locked": true` ponechá vašu voľbu pri akejkoľvek dĺžke. V scéne, ktorá sa má skrátiť, `"keep": false` vynechá záber. Bez takých ich vyberie LLM.
        `"movie_length"` v súbore je to isté ako voľba.
     4. Napíšte zábery a tam skončite. Text, ktorý už bol prečítaný, sa znova nečíta. Scenár sa zapíše aj na čítanie, vedľa súboru projektu: `<ebook name>.fountain`.
        Oprava patrí do súboru projektu, nie tam:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Upravte scény: `"locked": true` ponechá scénu, aká je. Text záberu je v jeho `"sentences"`, jedna na riadok: presuňte riadok do záberu pred ním alebo za ním, aby ste zmenili, kde sa začína, skopírujte záber a rozdeľte jeho riadky, aby ste ho rozdelili na dva.
        `"kind"` je `narration`, `speech`, `thought` alebo `prompt`, `"speaker"` postava alebo `"?"` pre niekoho iného, `"spoken"` len slová, ktoré táto postava hovorí, bez `said Alice` rozprávača (prázdne: celý text).
        `prompt` nikto nečíta, jeho text je to, čo obrázok ukazuje, počas jeho `"seconds"` (1 až 60, bez nich 4 až 8 podľa dĺžky textu).
     6. Vyberte hlasy a tam skončite:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Upravte `"voices"`: `"file"` je hlas z `voices/` (`eng/child/female/DaisyStudious.wav`), zvukový súbor vedľa súboru projektu alebo cesta k akémukoľvek inému, vyčistený ako ten z `--voice`.
        Prázdne: číta hlas mimo obrazu, teda položka s menom `""`. `"locked": true` ho ponechá, keď sa zmení vek alebo pohlavie postavy.
        `"narrate_speeches": false` vynechá, čo hlas mimo obrazu hovorí vnútri prehovoru (`said Alice`): tam počuť len slová postáv.
        `"narrate": false` vynechá celé rozprávanie.
     8. Nakreslite postavy a miesta (`--story_step looks`), potom zábery (`--story_step images`). `--image_style` vyberá štýl:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` dá niektorým kapitolám niečo iné: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Čísla sú `"chapter"` scén, hodnoty sú tie z `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` a `--ambience_volume`.
        Čo tam nie je, je ako pri filme.
        Postava alebo miesto má svoj obrázok v týchto štýloch vo svojom `"styled"`.
     9. Obrázky sú vedľa súboru projektu, v `<ebook name>.story_pictures/`. Každá postava, miesto a záber má svoj `"picture"`:
        `"text"` je to, čo z neho číta obrazový model (k záberu sa pridá štýl, vzhľad, miesto a `"light"` scény), `"seed"` iné číslo pre iný obrázok, `"file"` môže byť váš vlastný obrázok, `"locked": true` ponechá ten, ktorý má.
        Znova sa kreslí len to, čo oprava mení: nový vzhľad Alice a zábery, v ktorých ju vidno.
        Ak chcete svoj obrázok postavy alebo miesta zadať už predtým, stačí cesta: `"picture": "alice.jpg"`, vedľa súboru projektu.
     10. Spustite to znova bez `--story_step` pre audioknihu a jej film, alebo pre všetky kroky naraz. `--movie_size` je `480p`, `720p`, `1080p` alebo `none` len pre audioknihu, `--image_model none` vynechá obrázky, a teda aj film:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` uvedie do pohybu zábery, v ktorých vidno hovoriacu postavu, `all` aj tie ostatné. Každý záber má svoj `"motion"`:
         `"mode"` je `auto`, `speaks`, `moves` alebo `still`, `"text"` čo sa hýbe, po anglicky (prázdne: napíše to LLM), `"seed"` iné číslo pre iný pokus.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Zadajte ju aj s `--story_step images`, aby ste si tieto texty pred filmom prečítali a opravili. Znova sa robí len to, čo sa zmenilo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` dá pod hlasy hudbu, `ambience` zvuky miesta, `all` oboje. Zadajte ju s `--story_step sounds`, aby sa napísali a vytvorili a tam sa skončilo.
         Každá scéna má svoju `"music"` a svoje `"ambience"`: `"text"` je to, čo číta zvukový model, po anglicky, `"seed"` iné číslo pre inú verziu, `"file"` môže byť váš vlastný súbor, `"on": false`, alebo len `"music": false`, ju vynechá.
         `"music_style"`, `"music_volume"` a `"ambience_volume"` (v percentách) platia pre celý film, rovnako ako `--music_style`, `--music_volume` a `--ambience_volume`, `"chapter_options"` dá kapitole iné: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: stiahne sa pri prvom použití (2,7 GB pri najmenšom) a spúšťa ho llama.cpp na vašom GPU, alebo pomaly na CPU. `--llm_model` vyberie iný, aj akýkoľvek súbor `.gguf`.
     Na Macu s procesorom Intel nemá llama.cpp balík: prvý raz sa skompiluje, 5 až 30 minút, pomocou `cmake`, ktorý nainštaluje e2v, a kompilátora macOS (`xcode-select --install`).
     LLM je na týchto počítačoch pomalý, najmä s 8 GB RAM: jeho serverom môže byť iný počítač, pozri nižšie.
   - **Vaše obrázky** postáv a miest, JPEG, PNG alebo WebP: LLM si každý pozrie a napíše, čo vidí, a tieto slová, nie tie z listu, sú v prompte každého záberu s touto postavou alebo týmto miestom.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` prevezme z vášho obrázka postavy tvár a vlasy a pre oblečenie a miesta má len slová.
     Najlepšie funguje jedna tvár, ktorá sa pozerá do objektívu, nie príliš ďaleko. Aby LLM videl, potrebuje ešte jeden súbor, ktorý sa prvý raz stiahne (0,7 GB pri najmenšom). Váš vlastný súbor `.gguf` potrebuje vedľa seba svoj súbor `mmproj`, váš vlastný server model, ktorý číta obrázky: bez toho sa použijú slová z listu a dozviete sa to.
   - **Váš vlastný LLM server** (Ollama, LM Studio, vLLM, cloudové API...): `--llm_url`, aj pre webové rozhranie. Text e-knihy a vaše obrázky postáv a miest sa posielajú na tento server.
     Použije sa jeho prvý model, `--llm_model` vyberie iný. Kľúč API patrí len do prostredia, nikdy na príkazový riadok ani do rozhrania: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Obrazový model**: `--image_model`, stiahne sa pri prvom použití. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) pre GPU s 12 GB alebo viac zachováva tváre, oblečenie a miesta.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) pre menšie GPU alebo CPU je jednoduchší.
     Zachováva tvár a vlasy každej postavy, z portrétu, ktorý nakreslil, alebo z vášho obrázka, pomocou [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (o 2,6 GB viac): kreslite portrét znova, kým sa vám nebude páčiť, všetky zábery sa ním riadia.
     Oblečenie a miesta sa riadia len opísaným vzhľadom, rovnako ako dvaja ľudia videní zďaleka a traja alebo viacerí v zábere: ich tváre by sa zmiešali.
     Smiech alebo krik je so zachovanou tvárou miernejší. Na 4-jadrovom CPU trvá obrázok s ním asi 30 sekúnd a 1,5 až 4 minúty s `flux2-klein`: na celý román použite GPU.
   - **Film**: `--movie_size`, predvolene 720p. Na 4-jadrovom CPU vzniká asi 6-krát rýchlejšie, než trvá, `1080p` polovičnou rýchlosťou. Hodina má asi 0,5 GB a rovnako toľko v priečinku konverzie, aby sa dala opraviť veta bez toho, aby sa všetko robilo znova.
     Jednofarebný okraj okolo maľby sa oreže. Obrázky sú široké asi 1024 pixelov: `1080p` je film plynulejší, nie ostrejší. Zábery scény kratšie ako 2 sekundy zdieľajú obrázok.
   - **Pohyb**: `--movie_motion`, predvolene žiadny. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB na stiahnutie) pre hovoriace postavy, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) pre ostatné zábery, na GPU s 12 GB alebo viac a s 32 GB RAM: hlasy a texty čítajú modelom s 18 GB, ktorý ide na disk, keď pamäť nestačí.
     Na CPU to funguje, ale trvá to asi hodinu na sekundu filmu.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Prehovor trvá pri modeli najmenej 4,7 sekundy, aj jediné slovo. Záber, ktorý sa nedá urobiť, si ponechá pomalý zoom, film sa kvôli tomu nikdy nezastaví.
     Najlepšie hovorí s jednou osobou na obrázku: s dvoma môže hýbať perami aj tá druhá, pre taký záber zvoľte `still` alebo `moves`.
   - **Zvuk**: `--movie_sound`, predvolene žiadny. Hudba pochádza z modelu medzihier (`--interlude_model`), podľa nálady scény: scény kapitoly s rovnakou náladou zdieľajú jednu.
     Ruchy pochádzajú z [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB na stiahnutie), podľa miesta a času. Oboje sa stíši, skôr než niekto prehovorí, a potom sa vráti, a ustúpi medzihre.
     V dlhej scéne si hudba občas oddýchne. Na 4-jadrovom CPU rátajte asi 2 minúty na každú z nich, rovnaká sa robí len raz.
     Má ich len film, audiokniha zostáva, aká je. Sú v `<ebook name>.story_sounds/`. Zvuk, ktorý sa nedá urobiť, sa vynechá, film sa kvôli tomu nikdy nezastaví.

### Podrobný návod so zoznamom všetkých dostupných parametrov
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (všetky OS)
     ```bash
     ebook2videobook --help
     ```
   - **Alebo pre všetky OS**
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

POZNÁMKA: v režime gradio/gui zrušíte prebiehajúci prevod jednoducho kliknutím na [X] v komponente na nahranie e-knihy.
TIP: ak je potrebná o niečo dlhšia pauza, pridajte '[pause:3]' pre 3 s atď.

<a id="docker"></a>
### Docker
1. **Naklonujte repozitár**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Zostavte kontajner**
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
4. **Spustite kontajner:**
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
- POZNÁMKA: MPS nie je v Dockeri sprístupnené, preto je nutné použiť CPU
- POZNÁMKA: pomenovaný zväzok `e2v_venvs` uchováva moduly TTS nainštalované vo vlastnom virtuálnom prostredí (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS atď.)
  medzi spusteniami kontajnera, takže sa zakaždým znova neinštalujú. Na ich resetovanie: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Nástroje
Samostatné nástroje spúšťané vlastným Pythonom e2v (`python_env`, vytvorený pri prvom spustení e2v).

<a id="preload-models"></a>
### Predbežné stiahnutie modelov pre offline inštalácie: `tools/preload_models.py`
Stiahne všetky modely, ktoré e2v používa (TTS enginy a ich doladené verzie, prevod hlasu, stanza, pyannote, demucs,
izolátor hlasu, hudobné medzihry, LLM, obrazový model a video modely storyboardu, balíky argos-translate, dáta tesseract, jieba a hlasy) do jedného priečinka usporiadaného
presne ako `./models`, napr. na USB kľúč. Na offline počítači skopírujte tento priečinok do `./models` v e2v
a priečinok `voices` zapísaný vedľa neho do `./voices` v e2v.
Každá dokončená úloha sa zaznamená do `<models_dir>/.e2a_downloads.json`: opätovné spustenie preskočí hotové a znova spustí
prerušené (ctrl-c, pád, odpojený kľúč) po odstránení jeho čiastočných súborov.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` vypíše úlohy a ich stav (hotovo, prerušené, čaká) bez sťahovania čohokoľvek.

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
### Preklad e-kníh mimo e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Preloží súbory EPUB/AZW3, celý priečinok (`-r` pre jeho podpriečinky) alebo zoznam ciest (`@list.txt`)
do preložených e-kníh, offline, pomocou pluginu calibre Argos Translate dodávaného v
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Nezávislé od prevodu na audioknihu: zapisuje iba e-knihy.
Vyžaduje calibre (ktoré e2v už potrebuje) a beží na `python_env` a balíkoch argos-translate z e2v:
jazykový pár, ktorý e2v už používa, sa znova nesťahuje, chýbajúci sa stiahne pri prvom použití.
Plugin sa pri prvom použití nainštaluje do vlastného profilu calibre e2v (`./run`), vaše calibre zostane nedotknuté.
`--to fra,ara,spa` prekladá do viacerých jazykov naraz, jedna e-kniha na jazyk, a `--to all` do všetkých
jazykov dosiahnuteľných zo zdroja (`--from`, inak vlastný jazyk každej knihy; s `--no_download` iba nainštalované jazykové páry).
`--list --from eng` vypíše jazyky, do ktorých sa prekladá z angličtiny (nainštalované, na stiahnutie alebo cez angličtinu pre
iný zdrojový jazyk).
Ostatné formáty, ktoré číta `ebook-convert` z calibre (PDF, DOCX, MOBI, TXT, ...), sa raz prevedú do EPUB, pred
prvým jazykom, a preložia sa ako EPUB: `--from` je potrebný, keď neuvádzajú žiadny jazyk, čo sa pri PDF a TXT často stáva.
Bez `-o` alebo `--output_dir` sa každý preklad uloží vedľa svojej knihy ako `<name>.<lang>.<ext>`,
a kniha, ktorej preklad už existuje, sa preskočí (`--overwrite` na nový preklad).
Spúšťače v priečinku `tools/` spúšťajú `tools/translate_ebook/translate_ebook.py` s `python_env`, netreba nič aktivovať,
z ľubovoľného priečinka (relatívne cesty sa berú od miesta spustenia):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Alebo priamo s Pythonom z `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Ak sa spustí iným Pythonom,
     skript sa sám znova spustí s tým z `python_env`.
   - **Docker**: spustite ho vnútri kontajnera e2v, napr. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     s cestami, ako ich vidí kontajner.
   - **Rýchlosť**: argostranslate beží na vlastných predvolených nastaveniach (CTranslate2 volí vlákna a najrýchlejší typ výpočtu,
     int8 na CPU), nie na jednom vlákne e2v vo float32. Na prepísanie nastavte `ARGOS_INTRA_THREADS` alebo `ARGOS_COMPUTE_TYPE`.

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
### Skontrolujte audioknihu z hľadiska halucinácií: `tools/check_audiobook_hallucinations.py`
Uvádza vety dokončenej audioknihy e2v, ktoré neobsahujú svoj text: nezrozumiteľné zvuky, slovo alebo fráza vyslovené dvakrát
alebo vynechaný, mumlanie pred textom alebo po ňom, veta, ktorá je na daný text príliš dlhá alebo príliš krátka (XTTS a ostatné
autoregresívne nástroje to robia občas). Iba hlásenie: Audiokniha sa nemení, vy rozhodnete, čo chcete prepracovať.
Prečíta `.vtt` e2v, ktoré sú napísané vedľa každej audioknihy (jedna značka na vetu), prepíše každú vetu s
`facebook/mms-1b-all` (1 162 jazykov, približne 4 GB, pri prvom použití sa stiahne do `./models/tts`) a porovnáva
písmen oboch textov, romanizovaných, takže funguje akékoľvek písmo. Obmedzenia vyplývajú zo samotnej knihy (mediány všetkých jej
vety), mená alebo náročný text ich zvyšujú pre celú knihu, zatiaľ čo halucinácia vyniká.
Vety kratšie ako 10 písmen a tie, ktoré stále obsahujú číslice, prechádzajú len kontrolou dĺžky, rovnako ako jazyk, ktorý MMS nepozná.
Chýbajúce slovo s 5 alebo viacerými písmenami je zachytené (všetkých 19 viet vytvorených pomocou technológie XTTS, ktoré boli prečítané s vynechaným slovom), raz počas krátkeho časového úseku
zvuku okolo neho potvrdzuje, že tam nie je: rozpoznávač vynechá slovo na začiatku alebo na konci dlhej vety
ktoré počuje samo od seba. Chýbajúce slovo s 3 alebo 4 písmenami väčšinou nie je: rozpoznávač vynecháva krátke slová aj v prípade kvalitného zvuku.
Každá označená veta sa vytlačí hneď, ako sa nájde, a všetky sa opäť uvedú v tabuľke na konci podľa ich bloku a
čísla viet podľa ich očíslovania v systéme e2v (od 0). Každá veta so svojím problémom, svojím textom, tým, čo bolo namiesto toho počuté, a
jeho miery sú uložené v `<audiobook>.hallucinations.json`. Počas jeho prebiehania sa veta posudzuje na základe predchádzajúcich viet
to, tabuľka v celej knihe: veta vytlačená skôr môže byť na konci vymazaná, ako to uvádza riadok pod tabuľkou. Čísla pochádzajú z `.vtt` (e2v pomenúva každý signál `block <n> sentence <n>`); v audioknihe vytvorenej predtým,
Bloky sa počítajú z jeho kapitol, pričom sa po jednom bloku vynechá konverzia.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Priečinok označuje každý audioknihu v ňom, ktorá má svoj `.vtt` (všetky časti rozdelenej audioknihy).
   - `--language` je potrebné pre preloženú knihu: jej jazykový štítok zachováva jazyk elektronickej knihy.
   - **Zariadenie**: `--device` preberá názvy e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` alebo `jetson` (polovičná presnosť na
     grafické procesory, ale MPS). V predvolenom nastavení je to ten, pre ktorý bol e2v nainštalovaný, a CPU, keď ho nie je možné použiť.
   - **Rýchlosť**: Spracovanie 7,6 minúty zvuku trvalo 2,3 až 5,4 minúty na 4 jadrovom procesore CPU. Pri celej knihe je vhodnejšie použiť grafický procesor GPU.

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
### Prevod kapitoly storyboardu na video: `tools/chapter2video/chapter2video.py` (prototyp)
Vytvorí film z jednej kapitoly: [storyboard](#storyboard), bez konverzie celej e-knihy, aby ste na nej vyskúšali hlasy a obrázky: jeden hlas na postavu, jeden obrázok na záber s pomalým zoomom alebo panorámou, vypínateľné titulky.
Číta `<ebook name>.story.json`, opravený alebo nie: odtiaľ pochádza, kto hovorí, zábery a čo ukazujú.
Modely a balíky sa sťahujú pri prvom použití.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Skladá sa ako film z celej e-knihy, každý obrázok sa zmení, keď sa začne jeho záber.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - Naraz: ak dostane namiesto storyboardu e-knihu, dá najprv e2v napísať storyboard (číta sa celá e-kniha).
   - Ak chcete opraviť hovoriaceho, záber alebo vzhľad, upravte storyboard vo webovom rozhraní alebo ručne, aj to, čo číta obrazový model (`"picture"`).
     Hlasy sú v `voices.json`, v pracovnom priečinku (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` zapíše oboje a skončí. Spustite rovnaký príkaz znova a prerobí sa len to, čo vyplýva z opravy.
   - Opravený obrázok sa prekreslí sám. Opravený hlas, hovoriaci alebo veta znamená, že sa celá kapitola nahovorí znova.
   - Hlas alebo anglický text, ktorý ste opravili, zostáva, kým sa v storyboarde nezmení list alebo záber, z ktorého pochádza.
   - Postava s `"keep": false` sa nekreslí ani nedostane hlas. Niekoho, koho storyboard nemenuje (`?`), číta rozprávač.
   - Zábery kratšie ako `--min_shot` s zdieľajú obrázok so susednými zábermi v scéne.
   - **Rýchlosť**: na 4 jadrách CPU trvala kapitola so 110 slovami (video s dĺžkou 1 minúty) 8 minút pre storyboard, 2 až 3 pre anglické texty, 5 pre hlasy (XTTS) a 20 až 30 sekúnd na obrázok s `dreamshaper-lcm`; `flux2-klein` potrebuje na každý 1,5 až 4 minúty.
     Pre skutočnú kapitolu je správna cesta GPU.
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
## Klonované hlasy
Môžete nahrať akýkoľvek hlasový zvuk v ktoromkoľvek z podporovaných zvukových formátov, ideálne trvanie je približne 1 až 5 miliónov.
Nezáleží na tom, či má nahrávka hlučné pozadie alebo cez ňu hrá hudba — E2V hlas vyčistí za vás.
Pozadie sa predvolene odstráni pomocou nástroja demucs (htdemucs) alebo pomocou nástroja [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
v súbore audio.cpp s `default_voice_separation_engine = 'voice_isolator'` v `lib/conf.py` (ak ho nie je možné spustiť, prevezme ho demucs).

Vstavaný zoznam klonovaných hlasov je prevažne v angličtine. Ak potrebujete, aby hlasy v iných jazykoch boli oficiálne
pridané do zoznamu, kontaktujte nás a po kontrole ich pridáme.

<a id="fine-tuned-tts-models"></a>
## Doladené (fine-tuned) TTS modely
<a id="fine-tune-your-own-tts-model"></a>
#### Dolaďte svoj vlastný model TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Odšumenie tréningových dát

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Kolekcia doladených TTS modelov

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Pre vlastný model XTTSv2 je povinný referenčný zvukový klip hlasu:

## Vaša vlastná úprava Ebook2Videobook
Môžete ľubovoľne upravovať libs/conf.py a pridávať či odstraňovať nastavenia, ktoré chcete. Ak to plánujete, jednoducho si urobte
kópiu pôvodného conf.py, aby ste pri každej aktualizácii ebook2videobook mohli zálohovať svoj upravený conf.py a vrátiť
pôvodný. Rovnaký postup musíte naplánovať aj pre models.py. Ak chcete zo svojho vlastného modelu
urobiť oficiálny doladený model ebook2videobook, kontaktujte nás a my ho pridáme do zoznamu predvolieb.

<a id="reverting-to-older-versions"></a>
## Návrat k starším verziám
Vydania nájdete -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Časté problémy:
- Moje GPU NVIDIA/ROCm/XPU/MPS nie je detekované?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU je pomalé (lepšie na serverovom SMP CPU), zatiaľ čo GPU môže mať takmer prevod v reálnom čase.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Nemá však klonovanie hlasu zero-shot a hlasy sú kvality Siri, ale na CPU je oveľa rýchlejšie).
- „Mám problémy so závislosťami“ - Použite jednoducho Docker, je úplne samostatný a má režim headless,
   pre viac informácií pridajte na koniec príkazu docker run parameter . `--help`
- „Mám problém s oREZaným zvukom!“ - PROSÍM, NAHLÁSTE TO AKO ISSUE,
   nehovoríme každým jazykom a potrebujeme rady používateľov, aby sme doladili logiku delenia viet.😊
- „Cesta k tomuto priečinku ebook2videobook je príliš dlhá“ alebo sa Piper zastaví pri `Error processing file '.../phontab'`?
   Piper číta svoje údaje espeak-ng z `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` v systéme Windows) a nemôžete ho otvoriť po 159 bajtov (229 v systéme Windows),<br>
   Preto musí mať samotná cesta k priečinku najviac 98 znakov v systéme Linux/MacOS a 179 znakov v systéme Windows (znak, ktorý nie je znakom ASCII, sa počíta ako 2 až 4 znaky).<br>
   Spúšťacie skripty ju kontrolujú pri každom spustení, pred inštaláciou čohokoľvek, a zastavia sa v dlhšom priečinku, aj v nainštalovanom.<br>
   Presuňte priečinok na kratšiu cestu. Jeho `python_env` a modely sa presunú spolu s ním (pip / pipx / Nix: potom nastavte `E2V_HOME` na jeho novú cestu).

## ***** PLÁN ROZVOJA *****
- Všetky funkcie otvorené verejným príspevkom ⭐
- Akákoľvek pomoc od ľudí hovoriacich niektorým z podporovaných jazykov, aby nám pomohli vylepšiť modely ⭐
- [x] Náhľad blokov/kapitol pred začatím prevodu
- [x] Úprava po prevedenej vete pre chirurgickú zmenu textu
- [x] Generovanie hudobných úvodov, medzihier a koncov; úprava medzihier a koncov
- [x] Integrácia SML tagov pre hlas, pauzu, prerušenie a ďalšie zmeny
- [x] Informácie o parametroch -h -help v rôznych jazykoch
- [x] OCR skenovanie pre PDF / JPG / BMP / PNG / TIFF
- [x] Priečinok notebookov [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Zabezpečiť, aby delenie čínskeho textu nerozdeľovalo slová, a zlepšiť načasovanie páuz [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker zložiť
- [x] Podman zložiť
- [x] Notebook Kaggle
- [x] Notebook Google Colab
- [x] Integrácia s Audiobookshelf
- [x] Možnosť prekladu e-knihy
- [x] Možnosti výstupného formátu
- [x] Prevod s multiprocessingom
- [x] Dávkový prevod priečinka e-kníh
- [x] Detekcia zariadenia GPU
- [x] Znížiť šum akéhokoľvek referenčného zvuku na pozadí pre nahrávanie hlasového klonovania
- [x] Vlastné doladené nahrávanie modelu

#### Žiadosti používateľov
- [ ] Pridať jazykový model európskej portugalčiny aspoň pre xttsv2, fairseq, vits, piper (pomoc vítaná)
- [ ] Pridať jazykový model sindhčiny aspoň pre xttsv2, fairseq, vits, piper (pomoc vítaná)

#### Motory TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Fish-speech / Fish Audio (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1)
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1)
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1)
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1)
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), váhy CC BY-NC 4.0 (iba na nekomerčné použitie)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Chatterbox (https://github.com/resemble-ai/chatterbox)[cite: 1)
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1)
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1)
- [x] Konfucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1)
- [x] Bodky TTS (https://github.com/dot-audio/dots-tts)[cite: 1)
- [x] GPT-SOVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1)
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1)
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1)
- [x] Moss TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Vreckový TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1)
- [x] Gradium Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Supertonic (https://github.com/supertone-inc/supertonic)[cite: 1)
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1)
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1)
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1)
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1)
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Korytnačka (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zóna 3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kôra (https://github.com/suno-ai/bark)[cite: 1)
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1)
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini na audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Preklad súboru Readme
- [x] Arabčina (ara)
- [x] Čínština (zho)
- [x] Angličtina (ENG)
- [x] Španielčina (kúpele)
- [x] Francúzština (fra)
- [x] Nemčina (deu)
- [x] Taliančina (ita)
- [x] Portugalčina (por)
- [x] Poľština (pol)
- [x] Turečtina (tur)
- [x] Ruština (rus)
- [x] Holandčina (nld)
- [x] Čeština (ces)
- [x] Japončina (jpn)
- [x] Hindčina (hin)
- [x] Bengálčina (BEN)
- [x] Maďarčina (HUN)
- [x] Kórejčina (kor)
- [x] Vietnamčina (vie)
- [x] Švédčina (swe)
- [x] Perzština (fas)
- [x] Jorubčina (yor)
- [x] Svahilčina (swa)
- [x] Indonézština (ind)
- [x] Slovenčina (slk)
- [x] Chorvátčina (hrv)

#### Kompatibilita 💻 OS
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (nie je podporované)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac s čipom Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Prispievanie
Pred otvorením problému alebo žiadosti o vytiahnutie si prečítajte [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Pravidlá normalizácie kódu Pythonu,
workflow branch and pull request, GUI legendy a README preklady, pridanie TTS motora, testovanie.

## Hľadáme darovanie hardvéru na beta testy
Prijímame akýkoľvek druh hardvéru na testovanie nášho vývoja, ako napríklad:
- Nvidia podporujúca cuda >= 11,8
- XPU Intel karty
- Karty ROCm AMD podporujúce ROCm >=5,7
- Notebook HP Fury G10/G11 alebo Dell 7780 I7 alebo I9

## Poďakovanie
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Sada nástrojov na hlboké učenie pre Text-to-Speech, testovaná v boji vo výskume a výrobe.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Rýchly a lokálny neurónový prevod textu na reč.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml inferenčný kód pre Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- kód inferencie ggml pre Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- All-in-one, čistý C++ inferenčný engine pre audio modely, poháňaný ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Hudobný model od spoločnosti Google Magenta, ktorý sa používa na medzihry okrem modelu MusicGen (váhy CC BY 4.0).

<a id="special-thanks"></a>
## Osobitné poďakovanie
Všetkým finančným a kódovým prispievateľom každý príspevok a návrh pomáha zlepšiť kvalitu E2V.