<a id="ebook2videobook"></a>
# 📚 Z e-knihy na audioknihu (E2V)
> [!NOTE]
**Raný vývoj: ebook2videobook dělá z e-knihy film, viz [Storyboard of the movie](#storyboard).**<br>
Vychází z [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, jehož autorem je Drew Thomasson a přispěvatelé (Apache 2.0),<br>
a stále umí vše, co umí ebook2audiobook: z e-knihy audioknihu. Většina toho, co následuje, popisuje právě to.<br>
Zatím není na PyPI ani na Docker Hubu: nainstalujte ho z tohoto repozitáře a Docker image sestavte lokálně.

CPU/GPU převodník z e-knihy na audioknihu s kapitolami a metadaty<br/>
s využitím pokročilých TTS enginů a mnoha dalšího.<br/>
Podporuje klonování hlasu a 1696 jazyků!
> [!IMPORTANT]
**Tento nástroj je určen pouze pro použití s e-knihami bez DRM, získanými legálně.** <br>
Autoři nenesou odpovědnost za jakékoli zneužití tohoto softwaru ani za případné právní následky. <br>
Používejte tento nástroj zodpovědně a v souladu se všemi platnými zákony.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Díky podpoře vývojářů ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Spustit lokálně
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)INSTRUKCE
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Spuštění vzdáleně
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Grafické rozhraní (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Klikněte pro zobrazení obrázků webového GUI</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Ukázky

**Ukázka nového výchozího hlasu**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Více ukázek</summary>

**Hlas ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Hlas deštivého dne**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Hlas Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Hlas Davida Attenborougha** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Příklad**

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
## Funkce
- 🔧 **Podporované moduly TTS**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Převod více formátů souborů**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Textové pole** pro přímý převod krátkého textu na zvuk
- 🔍 **OCR skenování** pro soubory s textovými stránkami ve formě obrázků
- 🔊 **Vysoce kvalitní převod textu na řeč**, od téměř reálného času po téměř skutečný hlas
- 🗣️ **Volitelné klonování hlasu** pomocí vlastního hlasového souboru
- 🌐 **Podporuje 1 696 jazyků** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Vhodné pro omezené zdroje** — běží na **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Výstupní formáty audioknihy**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Film z e-knihy** (`mp4`), vytvořený spolu s audioknihou: obrázky záběrů v pomalém pohybu, nebo rozpohybované video modelem se rty podle hlasu (GPU), hlasy, kapitoly a titulky ([see below](#storyboard))
- 🧠 **Podpora SML tagů** — jemné ovládání přerušení, pauz, přepínání hlasu a dalšího ([see below](#sml-tags-available))
- 🧩 **Volitelný vlastní model** pomocí vašeho vlastního natrénovaného modelu (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Doladěné přednastavené modely** natrénované týmem E2V<br/>
     <i>(Kontaktujte nás, pokud potřebujete další doladěné modely, nebo pokud chcete sdílet ty své v oficiálním seznamu předvoleb)</i>


<a id="hardware-requirements"></a>
##  Hardwarové požadavky
- 2 GB RAM min., 8 GB doporučeno.
- 1 GB VRAM min., 4 GB doporučeno.
- Povolená virtualizace při spuštění ve Windows (pouze Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Moderní TTS enginy jsou na CPU velmi pomalé, používejte tedy TTS nižší kvality jako YourTTS, Tacotron2 atd.</i>

<a id="supported-languages"></a>
## Podporované jazyky
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Podporované formáty e-knih
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Nejlepší výsledky**: `.epub` nebo `.mobi` pro automatickou detekci kapitol

<a id="output-and-process-formats"></a>
## Formáty výstupu a zpracování
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Formát zpracování lze změnit v lib/conf.py

## Dostupné SML tagy
- `[break]` — ticho (náhodný rozsah **0.3–0.6 sec.**)
- `[pause]` — ticho (náhodný rozsah **1.0–1.6 sec.**)
- `[pause:N]` — pevná pauza (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — přepne z výchozího hlasu nebo z hlasu vybraného v GUI/CLI. `[voice:none]...[/voice]` — vestavěný hlas modelu, pokud nějaký má
- `[prompt]...[/prompt]` — text se nečte, je to prompt pro obrázek filmu a pro jeho pohyb. `[prompt:N]...[/prompt]` — totéž, na obrazovce po dobu **N s**
- `[emotion:sadness]...[/emotion]` – Pouze Zonos2 a Zonos3: emoce pro pasáž (štěstí, smutek, znechucení, strach, překvapení, hněv, jiné, neutrální; Zonos3 také klid, zmatení) nebo kombinace jako `[emotion:sadness=0.7,neutral=0.3]`; ostatní moduly ji ignorují

**Podívejte se na náš další repozitář věnovaný automatickému přidávání SML do vaší e-knihy -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Než nahlásíte problém s instalací nebo chybu, pečlivě prohledejte záložku otevřených a uzavřených issues<br>
abyste se ujistili, že váš problém ještě neexistuje.**

>[!NOTE]
**Formát EPUB postrádá jakoukoli standardní strukturu definující, co je kapitola, odstavec, předmluva atd.<br>
Proto byste měli nejprve ručně odstranit veškerý text, který nechcete převádět na zvuk.**


<a id="instructions"></a>
### Pokyny
1. **Naklonujte repozitář**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Nainstalujte / Spusťte ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Poznámka pro uživatele MacOS: pro instalaci chybějících programů se instaluje homebrew.</i>
     
   - **Spouštěč pro Mac**  
     Dvakrát klikněte na `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     nebo
     Dvakrát klikněte na `ebook2videobook.cmd`

     <i>Poznámka pro uživatele Windows: pro instalaci chybějících programů bez administrátorských oprávnění se instaluje scoop.</i>
   
1. **Otevřete webovou aplikaci**: Klikněte na adresu URL uvedenou v terminálu pro přístup k webové aplikaci a převod e-knih. `http://localhost:7860/`
2. **Pro veřejný odkaz**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (všechny OS, pouze jednou nainstalováno a s pythonem ze složky python_env)

> [!IMPORTANT]
**Pokud je skript zastaven a znovu spuštěn, musíte obnovit své grafické rozhraní Gradio<br>
aby se webová stránka mohla znovu připojit k novému připojovacímu socketu.**

<a id="pip-install"></a>
### Instalace pomocí pip / pipx
Další způsob instalace a spuštění nástroje ebook2videobook bez klonování repozitáře: pip nainstaluje příkaz `ebook2videobook`<br>
(všechny operační systémy, jakákoli verze Pythonu 3.8+). Naklonovaný repozitář s výše uvedenými spouštěcími skripty funguje i nadále stejným způsobem.

1. **Nainstalujte příkaz** z tohoto repozitáře (zatím není na PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   nebo s UV zářením
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   nebo s peckou
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Nainstalujte / spusťte ebook2videobook** se stejnými možnostmi jako spouštěcí skripty:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Pokud příkaz nebyl nalezen (složka se skripty pipu není ve vaší proměnné PATH): `python -m ebook2videobook`

- Při prvním spuštění se ebook2videobook zkopíruje do složky `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` v systému Windows) a zde se nainstaluje<br>
  se svým spouštěcím skriptem, přesně jako by to udělal `./ebook2videobook.command` nebo `ebook2videobook.cmd`.
- Chcete-li použít jinou složku, nastavte `E2V_HOME` před prvním spuštěním a ponechte toto nastavení i pro další spuštění<br>
  (tj. `export E2V_HOME=/data/ebook2videobook` v systému Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` a poté nový terminál v systému Windows).<br>
  Zkraťte cestu: maximálně 98 znaků v systému Linux/MacOS, 179 znaků v systému Windows, viz [Common Issues](#common-issues).
- Tato složka je běžná složka ebook2videobook: `./ebook2videobook.command` (`./e2v.sh`) a `ebook2videobook.cmd` (`e2v.cmd`) v ní také fungují.
- Pokud tato složka již obsahuje naklonovanou nebo staženou knihu ebook2videobook, spustí se tak, jak je, a pip ji nikdy nezmění.
- Relativní cesty zadané pro `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` a `--output_dir`<br>
  se načítají ze složky, do které zadáte příkaz.
- Není třeba deaktivovat prostředí venv nebo conda env: ebook2videobook vždy běží ve vlastním prostředí `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (volitelně s `--docker_mode compose` nebo `--docker_mode podman`)<br>
  vytvoří image z této složky. Spusťte příkazy `docker run` / `docker compose`, které také vytiskne z této složky:<br>
  jejich `./ebooks`, `./audiobooks`… připojení a soubory compose jsou k nim relativní. Obrázek má stejné možnosti,<br>
  s cestami uvnitř kontejneru (`/app/...`), viz [Docker](#docker).
- **Aktualizace**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` nebo `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Při příštím spuštění se aktualizují soubory aplikace a zachovají se `python_env`, modely, hlasy, audioknihy a vše, co jste do složky přidali.
- **Odinstalovat**: `pip uninstall`, `pipx uninstall` nebo `uv tool uninstall` odstraní pouze příkaz:<br>
  Složka a její gigabajty modelů zůstávají. Nejprve odinstalujte ebook2videobook pomocí samotného příkazu:
  1. Přesuňte své audioknihy z podsložky `audiobooks` složky: veškerý obsah složky bude smazán.
  2. `ebook2videobook --uninstall`<br>
     Spustí odinstalační program složky, který vás požádá o potvrzení a poté odstraní zástupce a programy, které nainstaloval<br>
     (uvedeno v `.installed`) a obsah složky, poté složku smaže.
  3. Spusťte příkaz, který se zobrazí jako poslední, abyste odstranili samotný nástroj `ebook2videobook`. Postup závisí na způsobu instalace:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` nebo `pip uninstall ebook2videobook`.
  4. Pokud jste vytvořili obrazy Dockeru: `docker rmi ebook2videobook:<tag>` a `docker volume rm e2v_venvs`<br>
     (s Podmanem: `podman rmi localhost/ebook2videobook:<tag>` a `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Základní použití
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (všechny operační systémy)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Cesta k souboru vaší e-knihy
  - **[--voice]**: Cesta k souboru pro klonování hlasu (volitelné)
  - **[--language]**: Kód jazyka v ISO-639-3 (např.: ita pro italštinu, eng pro angličtinu, deu pro němčinu...).<br>
    Výchozí jazyk je eng a --language je volitelný pro výchozí jazyk nastavený v ./lib/lang.py.<br>
    Podporovány jsou také dvoupísmenné kódy ISO-639-1.


<a id="example-of-custom-model-zip-upload"></a>
###  Příklad nahrání vlastního modelu v zipu
  (musí jít o soubor .zip obsahující povinné soubory modelu. Příklad pro XTTSv2: config.json, model.pth, vocab.json a ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Poznámka: ref.wav vašeho vlastního modelu je vždy hlas zvolený pro převod</i>
     
- **<custom_model_path>**: Cesta k souboru `model_name.zip`,
      který musí obsahovat (podle TTS enginu) všechny povinné soubory<br>
      (viz ./lib/models.py).

<a id="storyboard"></a>
### Storyboard filmu
Od e-knihy k filmu: LLM přečte celou e-knihu a napíše
   1. **její dialogy**: kdo říká každou repliku a která slova přesně. Repliky jsou tam, kde má e-kniha uvozovky nebo pomlčky, v jakémkoli jazyce a i v překladu; čtečka z [E2A-SML](https://github.com/DrewThomasson/E2A-SML) zjistí, kdo je říká.
      Vše ostatní je vyprávění (hlas mimo obraz).
      LLM nečte všechny jazyky stejně dobře: dozvíte se, když u třetiny replik nebo více nikoho nenajde. Nepozná, kdy je jméno špatně, na několik se podívejte.
   2. **její postavy**, každá na svém listu: jména, role, pohlaví, věk, vzhled, povaha, hlas a která vypráví příběh, pokud některá.
      Začíná těmi, kdo mluví. Kdo nikdy nemluví, je na seznamu, když ho kniha často jmenuje nebo ukazuje víc než jednou. Jména ostatních se oznámí, když je seznam hotový: obrázek je stále může ukázat, bez listu i bez portrétu.
      Věk je ten, který kniha uvádí, jinak nejpravděpodobnější podle toho, co říká: chlapec ve škole, matka dospělých dcer. Hlas a portrét se vybírají podle něj: opravte ho na listu, když je špatně.
   3. **její osnovu**: scény, každou s tím, co se v ní děje, její místo a jak vypadá, čas, náladu, kdo tam je a jak se hraje:
      kde kdo je, co dělá. Dlouhý rozhovor na jednom místě se dělí na scény po přibližně 4 minutách, film přechází z jedné do druhé bez přerušení.
      Řekněte, kolik minut film trvá: co příběh potřebuje nejméně, se vynechá, jiné scény se zkrátí, jako to dělá producent s románem.
      Co zůstane, je slovy e-knihy, nic se nepřepisuje. Ve výchozím stavu zůstává celá e-kniha.
   4. **její scénář**: záběry každé scény, která zůstane: kdo je vidět, rámování a co vidíme, když zní slova. Záběr trvá asi 6 sekund, až 10, ledaže je jedna věta delší.
      Text se stříhá tam, kde končí hlas, věta nebo odstavec, nikdy ho nestříhá LLM. Kdo mluví, vychází z dialogů: každý záběr má nejvýše jednoho mluvčího a vlastní zvuk.

**Druh e-knihy** říká, jak se čte: seznam vedle **Storyboard** nebo `--ebook_type`. Příručka nemá postavy, román nemá kroky, podle kterých se postupuje.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Esej a technická e-kniha nemají promluvy, ani když někoho citují. Postavu můžete přesto přidat pomocí ✚. Jejich obrázky neukazují nic ke čtení: obrazový model nenapíše správně žádné slovo, číslo ani vzorec.
Druh platí pro celou e-knihu, ne pro kapitolu: její postavy a místa jsou všude stejné. Seznam si vaši volbu pamatuje pro další e-knihu. S jiným druhem se e-kniha čte znovu, zůstane jen to, co je uzamčené; v eseji nebo technické e-knize se dřívější postavy z filmu vynechají, vrátí se s druhem, který postavy má.
Projekt vytvořený dřív, než druhy existovaly, je román, znovu se nečte.

Potom, bez LLM, dostane každá mluvící postava **hlas** z `voices/` podle svého věku a pohlaví, jen pro vlastní slova: `said Alice` zůstává hlasu mimo obraz, který má hlas audioknihy.
Postava, která vypráví příběh, a hlas mimo obraz jsou tatáž osoba: dostane hlas podle svého věku a pohlaví, když jste žádný nezadali.
Fungují všechny TTS enginy, nejlepší výsledek dávají ty, které hlas klonují.

Potom obrazový model nakreslí **její obrázky**, na tomto počítači: jeden pro každou postavu a místo a z nich jeden pro každý záběr, takže tvář, oblečení a místnost zůstávají od záběru k záběru stejné, viděné tak zblízka, jak říká rámování.
LLM píše anglicky to, co čte obrazový model.

Nakonec se spolu s audioknihou vytvoří **film**, `<audiobook name>.movie.mp4` vedle ní: obrázek každého záběru, zatímco se čtou jeho slova, s pomalým zoomem nebo panorámou, zvuk, kapitoly a titulky, které jsou také v `<audiobook name>.movie.vtt`.
Nepotřebuje GPU.

S GPU o 12 GB nebo více může video model **uvést záběry do pohybu**, každý z jeho obrázku: postava, kterou je vidět mluvit, říká svá slova, se rty podle svého hlasu, nehybná, když pokračuje vypravěč (`said Alice`), a ostatní záběry se hýbou tak, jak to napsal LLM: gesto, listí, světlo.

Jak se to používá:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     Když je **Storyboard** zaškrtnutý, můžete vybrat jen výstupní formát s videem: `mp4`, `mov` nebo `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Styl je hraný film, 3D animace, kreslený film, kterýkoli jiný ze seznamu, nebo vaše vlastní slova v angličtině. Automaticky: LLM vybere ten, který se ke knize hodí.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, obrazový model a velikost jsou pro všechny stejné: LLM čte celou e-knihu, postavu kreslí jeden model a film má jednu velikost.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Délka je odhad, 13 písmen za sekundu a sekunda ticha mezi dvěma záběry: pomalý hlas dělá film delší.
     Vypadávají celé věty, nikdy jejich část, a na jejich místo se nic nepíše: přečtěte si, co zbylo z důležité scény, malý LLM může vynechat něco, o čem mluví pozdější věta.
     Co je vynecháno, se nečte, nekreslí ani není v audioknize, ale zůstává v souboru projektu: vraťte to, kdykoli chcete, 🡆 pak udělá jen to, co chybí.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ přidá postavu a 🗑 ji smaže. Další čtení ji může znovu najít: raději zrušte zaškrtnutí **In the movie**, abyste ji vynechali nadobro.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Stále je můžete opravovat. Aby se některá přečetla znovu, 🗑 a pak ⇄.
     Přetáhněte **svůj obrázek postavy** na její list a bude tak vypadat v celém filmu: viz **Vaše obrázky** níže.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **Místo** scény je tam, kde se odehrává, jako filmová kulisa. Všechny scény se stejným místem sdílejí jeho vzhled a jeho obrázek: oprava nebo váš vlastní obrázek místa je změní všechny.
     Vyberte jiné místo nebo napište nové, abyste přesunuli jen tuto scénu.
     **How it is played** je to, co chcete po hercích: napište to po svém a ⇄ u scény z toho její záběry udělá znovu.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Text e-knihy může být **prompt** místo promluvy: jako hlas jeho záběru vyberte 🎬 **Prompt**. Jeho text je pak to, co obrázek ukazuje a jak se hýbe, po tolik sekund, kolik zvolíte, a nikdo ho nečte.
     V samotné e-knize nebo v jejích kapitolách v rozhraní dělá `[prompt]...[/prompt]` kolem textu totéž, i kolem textu, který přidáte: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM ho jen přeloží do angličtiny.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Audiokniha má stejná ticha, titulky tam nemají nic.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Postava nebo místo má jeden obrázek pro každý styl, ve kterém je vidět, se stejným vzhledem a stejnými slovy. Vaše vlastní obrázky zůstávají v každém stylu takové, jaké jsou.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Když je film hotový, má ✎ obojí pro záběr dané věty: ✔ to ponechá, ⇄ udělá tento záběr znovu.
     ✔ beze změny dá další pokus.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Vše je tak, jak to bylo pro celou kapitolu: její hlasy, nastavení TTS enginu v době převodu, ať má hlavní stránka teď cokoli, a její styl.
     Obrázek se znovu nekreslí.
   - **Režim bez rozhraní**: stejné listy jsou v souboru projektu, `<ebook name>.story.json`
     Volba `--story` potřebuje `--output_format` s videem: `mp4` (výchozí), `mov` nebo `webm`.
     1. Napište, kdo říká každou repliku, a tam skončete:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        V `"dialogue"` opravte `"speaker"` repliky: postava, nové jméno, `"?"` pro někoho beze jména, nebo prázdné pro vypravěče. Přidejte `"locked": true`, aby zůstala, když se e-kniha čte znovu.
        Nechte její `"chapter"` a její `"spans"`, které říkají, kde v textu je. Jakmile existují scény, mluvčí opravený v záběru změní i svou repliku a naopak.
        Potom napište postavy:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Upravte soubor: `"locked": true` ponechá postavu, jaká je, `"keep": false` ji vynechá, `"narrator": true` je ta, která vypráví příběh (žádná: hlas mimo obraz).
        Povinné je jen `"name"`, takže soubor můžete před prvním spuštěním napsat i sami.
     3. Napište scény a co z nich film má, a tam skončete. `--movie_length` je, kolik minut přibližně trvá, `0` nebo nic celá e-kniha:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Každá scéna má své `"outline"`: `keep`, `shorten` nebo `leave_out`, a své `"weight"`, tedy co příběh bez ní ztratí: `main`, `useful` nebo `extra`.
        Jiná délka udělá osnovu znovu, stejná ji nechá tak, jak jste ji opravili.
        `"outline_locked": true` ponechá vaši volbu při jakékoli délce. Ve scéně, která se má zkrátit, `"keep": false` vynechá záběr. Bez takových je vybere LLM.
        `"movie_length"` v souboru je totéž co volba.
     4. Napište záběry a tam skončete. Text, který už byl přečten, se znovu nečte. Scénář se zapíše i ke čtení, vedle souboru projektu: `<ebook name>.fountain`.
        Oprava patří do souboru projektu, ne tam:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Upravte scény: `"locked": true` ponechá scénu, jaká je. Text záběru je v jeho `"sentences"`, jedna na řádek: přesuňte řádek do záběru před ním nebo za ním, abyste změnili, kde začíná, zkopírujte záběr a rozdělte jeho řádky, abyste ho rozdělili na dva.
        `"kind"` je `narration`, `speech`, `thought` nebo `prompt`, `"speaker"` postava nebo `"?"` pro někoho jiného, `"spoken"` jen slova, která tato postava říká, bez `said Alice` vypravěče (prázdné: celý text).
        `prompt` nikdo nečte, jeho text je to, co obrázek ukazuje, po dobu jeho `"seconds"` (1 až 60, bez nich 4 až 8 podle délky textu).
     6. Vyberte hlasy a tam skončete:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Upravte `"voices"`: `"file"` je hlas z `voices/` (`eng/child/female/DaisyStudious.wav`), zvukový soubor vedle souboru projektu nebo cesta k jakémukoli jinému, vyčištěný jako ten z `--voice`.
        Prázdné: čte hlas mimo obraz, tedy položka se jménem `""`. `"locked": true` ho ponechá, když se změní věk nebo pohlaví postavy.
        `"narrate_speeches": false` vynechá, co hlas mimo obraz říká uvnitř promluvy (`said Alice`): tam jsou slyšet jen slova postav.
        `"narrate": false` vynechá celé vyprávění.
     8. Nakreslete postavy a místa (`--story_step looks`), potom záběry (`--story_step images`). `--image_style` vybírá styl:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` dá některým kapitolám něco jiného: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Čísla jsou `"chapter"` scén, hodnoty jsou ty z `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` a `--ambience_volume`.
        Co tam není, je jako u filmu.
        Postava nebo místo má svůj obrázek v těchto stylech ve svém `"styled"`.
     9. Obrázky jsou vedle souboru projektu, v `<ebook name>.story_pictures/`. Každá postava, místo a záběr má svůj `"picture"`:
        `"text"` je to, co z něj čte obrazový model (k záběru se přidá styl, vzhled, místo a `"light"` scény), `"seed"` jiné číslo pro jiný obrázek, `"file"` může být váš vlastní obrázek, `"locked": true` ponechá ten, který má.
        Znovu se kreslí jen to, co oprava mění: nový vzhled Alice a záběry, ve kterých je vidět.
        Chcete-li svůj obrázek postavy nebo místa zadat už předtím, stačí cesta: `"picture": "alice.jpg"`, vedle souboru projektu.
     10. Spusťte to znovu bez `--story_step` pro audioknihu a její film, nebo pro všechny kroky najednou. `--movie_size` je `480p`, `720p`, `1080p` nebo `none` jen pro audioknihu, `--image_model none` vynechá obrázky, a tedy i film:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` uvede do pohybu záběry, ve kterých je vidět mluvící postava, `all` i ty ostatní. Každý záběr má svůj `"motion"`:
         `"mode"` je `auto`, `speaks`, `moves` nebo `still`, `"text"` co se hýbe, anglicky (prázdné: napíše to LLM), `"seed"` jiné číslo pro jiný pokus.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Zadejte ji i s `--story_step images`, abyste si tyto texty před filmem přečetli a opravili. Znovu se dělá jen to, co se změnilo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` dá pod hlasy hudbu, `ambience` zvuky místa, `all` obojí. Zadejte ji s `--story_step sounds`, aby se napsaly a vytvořily a tam se skončilo.
         Každá scéna má svou `"music"` a své `"ambience"`: `"text"` je to, co čte zvukový model, anglicky, `"seed"` jiné číslo pro jinou verzi, `"file"` může být váš vlastní soubor, `"on": false`, nebo jen `"music": false`, ji vynechá.
         `"music_style"`, `"music_volume"` a `"ambience_volume"` (v procentech) platí pro celý film, stejně jako `--music_style`, `--music_volume` a `--ambience_volume`, `"chapter_options"` dá kapitole jiné: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: stáhne se při prvním použití (2,7 GB u nejmenšího) a spouští ho llama.cpp na vašem GPU, nebo pomalu na CPU. `--llm_model` vybere jiný, i jakýkoli soubor `.gguf`.
     Na Macu s procesorem Intel nemá llama.cpp balíček: poprvé se zkompiluje, 5 až 30 minut, pomocí `cmake`, který nainstaluje e2v, a kompilátoru macOS (`xcode-select --install`).
     LLM je na těchto počítačích pomalý, hlavně s 8 GB RAM: jeho serverem může být jiný počítač, viz níže.
   - **Vaše obrázky** postav a míst, JPEG, PNG nebo WebP: LLM si každý prohlédne a napíše, co vidí, a tato slova, ne ta z listu, jsou v promptu každého záběru s touto postavou nebo tímto místem.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` převezme z vašeho obrázku postavy tvář a vlasy a pro oblečení a místa má jen slova.
     Nejlépe funguje jedna tvář, která se dívá do objektivu, ne příliš daleko. Aby LLM viděl, potřebuje ještě jeden soubor, který se poprvé stáhne (0,7 GB u nejmenšího). Váš vlastní soubor `.gguf` potřebuje vedle sebe svůj soubor `mmproj`, váš vlastní server model, který čte obrázky: bez toho se použijí slova z listu a dozvíte se to.
   - **Váš vlastní LLM server** (Ollama, LM Studio, vLLM, cloudové API...): `--llm_url`, i pro webové rozhraní. Text e-knihy a vaše obrázky postav a míst se posílají na tento server.
     Použije se jeho první model, `--llm_model` vybere jiný. Klíč API patří jen do prostředí, nikdy na příkazový řádek ani do rozhraní: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Obrazový model**: `--image_model`, stáhne se při prvním použití. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) pro GPU o 12 GB nebo více zachovává tváře, oblečení a místa.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) pro menší GPU nebo CPU je jednodušší.
     Zachovává tvář a vlasy každé postavy, z portrétu, který nakreslil, nebo z vašeho obrázku, pomocí [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (o 2,6 GB víc): kreslete portrét znovu, dokud se vám nebude líbit, všechny záběry se jím řídí.
     Oblečení a místa se řídí jen popsaným vzhledem, stejně jako dva lidé viděni zdálky a tři nebo více v záběru: jejich tváře by se smíchaly.
     Smích nebo křik je se zachovanou tváří mírnější. Na 4jádrovém CPU trvá obrázek s ním asi 30 sekund a 1,5 až 4 minuty s `flux2-klein`: na celý román použijte GPU.
   - **Film**: `--movie_size`, ve výchozím stavu 720p. Na 4jádrovém CPU vzniká asi 6krát rychleji, než trvá, `1080p` poloviční rychlostí. Hodina má asi 0,5 GB a stejně tolik ve složce převodu, aby šla opravit věta, aniž by se vše dělalo znovu.
     Jednobarevný okraj kolem malby se ořízne. Obrázky jsou široké asi 1024 pixelů: `1080p` je film plynulejší, ne ostřejší. Záběry scény kratší než 2 sekundy sdílejí obrázek.
   - **Pohyb**: `--movie_motion`, ve výchozím stavu žádný. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB ke stažení) pro mluvící postavy, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) pro ostatní záběry, na GPU o 12 GB nebo více a s 32 GB RAM: hlasy a texty čtou modelem o 18 GB, který jde na disk, když paměť nestačí.
     Na CPU to funguje, ale trvá to asi hodinu na sekundu filmu.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Promluva trvá u modelu nejméně 4,7 sekundy, i jediné slovo. Záběr, který nejde udělat, si ponechá pomalý zoom, film se kvůli tomu nikdy nezastaví.
     Nejlépe mluví s jednou osobou na obrázku: se dvěma může hýbat rty i ta druhá, pro takový záběr zvolte `still` nebo `moves`.
   - **Zvuk**: `--movie_sound`, ve výchozím stavu žádný. Hudba pochází z modelu meziher (`--interlude_model`), podle nálady scény: scény kapitoly se stejnou náladou sdílejí jednu.
     Ruchy pocházejí z [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB ke stažení), podle místa a času. Obojí se ztiší, než někdo promluví, a potom se vrátí, a ustoupí mezihře.
     V dlouhé scéně si hudba občas odpočine. Na 4jádrovém CPU počítejte asi 2 minuty na každou z nich, stejná se dělá jen jednou.
     Má je jen film, audiokniha zůstává, jaká je. Jsou v `<ebook name>.story_sounds/`. Zvuk, který nejde udělat, se vynechá, film se kvůli tomu nikdy nezastaví.

### Podrobný návod se seznamem všech dostupných parametrů
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (všechny operační systémy)
     ```bash
     ebook2videobook --help
     ```
   - **Nebo pro všechny OS**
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

POZNÁMKA: v režimu gradio/gui zrušíte probíhající převod jednoduše kliknutím na [X] v komponentě pro nahrání e-knihy.
TIP: pokud je potřeba o něco delší pauza, přidejte '[pause:3]' pro 3 s atd.

<a id="docker"></a>
### Docker
1. **Naklonujte repozitář**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Sestavte kontejner**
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
4. **Spusťte kontejner:**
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
- POZNÁMKA: MPS není v Dockeru zpřístupněno, proto je nutné použít CPU
- POZNÁMKA: Pojmenovaný svazek `e2v_venvs` uchovává moduly TTS nainstalované ve vlastním virtuálním prostředí (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS atd.)
  mezi spuštěními kontejneru, takže se pokaždé znovu neinstalují. Pro jejich resetování: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Nástroje
Samostatné nástroje spouštěné vlastním Pythonem e2v (`python_env`, vytvořený při prvním spuštění e2v).

<a id="preload-models"></a>
### Předběžné stažení modelů pro offline instalace: `tools/preload_models.py`
Stáhne všechny modely, které e2v používá (TTS enginy a jejich doladěné verze, převod hlasu, stanza, pyannote, demucs,
izolátor hlasu, hudební mezihry, LLM, obrazový model a video modely storyboardu, balíčky argos-translate, data tesseract, jieba a hlasy) do jedné složky uspořádané
přesně jako `./models`, např. na USB disk. Na offline počítači zkopírujte tuto složku do `./models` v e2v
a složku `voices` zapsanou vedle ní do `./voices` v e2v.
Každá dokončená úloha se zaznamená do `<models_dir>/.e2a_downloads.json`: opakované spuštění přeskočí hotové a znovu spustí
přerušené (ctrl-c, pád, odpojený disk) po odstranění jeho částečných souborů.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` vypíše úlohy a jejich stav (hotovo, přerušeno, čeká) bez stahování čehokoli.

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
### Překlad e-knih mimo e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Přeloží soubory EPUB/AZW3, celou složku (`-r` pro její podsložky) nebo seznam cest (`@list.txt`)
do přeložených e-knih, offline, pomocí pluginu calibre Argos Translate dodávaného v
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Nezávislé na převodu do audioknihy: zapisuje pouze e-knihy.
Vyžaduje calibre (které e2v už potřebuje) a běží na `python_env` a balíčcích argos-translate z e2v:
jazykový pár, který e2v už používá, se znovu nestahuje, chybějící se stáhne při prvním použití.
Plugin se při prvním použití nainstaluje do vlastního profilu calibre e2v (`./run`), vaše calibre zůstane nedotčené.
`--to fra,ara,spa` překládá do několika jazyků najednou, jedna e-kniha na jazyk, a `--to all` do všech
jazyků dosažitelných ze zdroje (`--from`, jinak vlastní jazyk každé knihy; s `--no_download` jen nainstalované jazykové páry).
`--list --from eng` vypíše jazyky, do kterých se překládá z angličtiny (nainstalované, ke stažení nebo přes angličtinu pro
jiný zdrojový jazyk).
Ostatní formáty, které čte `ebook-convert` z calibre (PDF, DOCX, MOBI, TXT, ...), se jednou převedou do EPUB, před
prvním jazykem, a přeloží se jako EPUB: `--from` je potřeba, když neuvádějí žádný jazyk, což se u PDF a TXT často stává.
Bez `-o` nebo `--output_dir` se každý překlad uloží vedle své knihy jako `<name>.<lang>.<ext>`,
a kniha, jejíž překlad už existuje, se přeskočí (`--overwrite` pro nový překlad).
Spouštěče ve složce `tools/` spouštějí `tools/translate_ebook/translate_ebook.py` s `python_env`, není třeba nic aktivovat,
z libovolné složky (relativní cesty se berou od místa spuštění):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Nebo přímo s Pythonem z `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Pokud se spustí jiným Pythonem,
     skript se sám znovu spustí s tím z `python_env`.
   - **Docker**: spusťte jej uvnitř kontejneru e2v, např. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     s cestami, jak je vidí kontejner.
   - **Rychlost**: argostranslate běží na vlastních výchozích nastaveních (CTranslate2 volí vlákna a nejrychlejší typ výpočtu,
     int8 na CPU), ne na jednom vlákně e2v ve float32. Pro přepsání nastavte `ARGOS_INTRA_THREADS` nebo `ARGOS_COMPUTE_TYPE`.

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
### Zkontrolujte, zda v audioknize nejsou halucinace: `tools/check_audiobook_hallucinations.py`
Uvádí věty dokončené audioknihy e2v, které neobsahují text: nesrozumitelná řeč, slovo nebo fráze vyslovená dvakrát
nebo vynechána, mumlání před nebo po textu, věta příliš dlouhá nebo příliš krátká pro daný text (XTTS a ostatní
autoregresivní modely to občas dělají). Pouze hlášení: Audiokniha se nemění, vy rozhodujete, co je třeba opravit.
Čte `.vtt` e2v zápisy vedle každé audioknihy (jedna značka na větu), přepisuje každou větu s
`facebook/mms-1b-all` (1 162 jazyků, přibližně 4 GB, při prvním použití staženo do `./models/tts`) a porovnává
písmena obou textů, romanizovaná, takže funguje jakékoli písmo. Omezení vyplývají ze samotné knihy (mediány všech jejích
věty), jména nebo obtížný text je zvyšují pro celou knihu, zatímco halucinace vyniká.
U vět s méně než 10 písmeny a vět, které stále obsahují číslice, se provádí pouze kontrola délky, stejně jako u jazyka, který MMS nezná.
Bylo zachyceno chybějící slovo o 5 nebo více písmenech (všech 19 vět XTTS přečtených s vynechaným slovem), jednou v krátkém časovém úseku
zvuku kolem něj potvrzuje, že tam není: rozpoznávač vynechá slovo na začátku nebo na konci dlouhé věty
které slyší samo od sebe. Chybějící slovo o 3 nebo 4 písmenech většinou není: rozpoznávač vynechává krátká slova i v případě kvalitního zvuku.
Každá označená věta je vytištěna, jakmile je nalezena, a všechny věty jsou znovu uvedeny v tabulce na konci podle bloku a
čísla vět podle číslování e2v (od 0). Každá věta se svým problémem, svým textem, tím, co bylo místo toho slyšeno, a
jeho měření jsou uložena v `<audiobook>.hallucinations.json`. Během jeho běhu je věta posuzována podle předchozích vět
to, tabulka pro celou knihu: věta vytištěná dříve může být na konci vymazána, jak uvádí řádek pod tabulkou. Čísla pocházejí z `.vtt` (e2v označuje každou narážku `block <n> sentence <n>`); v dříve vytvořené audioknize
Bloky se počítají z kapitol, přičemž po každém vynechaném bloku se konverze ukončí.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Složka kontroluje každou audioknihu, která v ní obsahuje `.vtt` (všechny části rozdělené audioknihy).
   - `--language` je potřeba pro přeloženou knihu: její jazykový tag určuje jazyk e-knihy.
   - **Zařízení**: `--device` přebírá názvy e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` nebo `jetson` (poloviční přesnost na
     grafické procesory, ale MPS). Ve výchozím nastavení je to ta, pro kterou byl e2v nainstalován, a CPU, pokud tuto nelze použít.
   - **Rychlost**: Generování 7,6 minuty zvuku trvalo 2,3 až 5,4 minuty na 4 jádrech procesoru. Pro celou knihu je vhodnější použít grafický procesor.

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
### Převod kapitoly storyboardu na video: `tools/chapter2video/chapter2video.py` (prototyp)
Vytvoří film z jedné kapitoly: [storyboard](#storyboard), bez převodu celé e-knihy, abyste na ní vyzkoušeli hlasy a obrázky: jeden hlas na postavu, jeden obrázek na záběr s pomalým zoomem nebo panorámou, vypínatelné titulky.
Čte `<ebook name>.story.json`, opravený nebo ne: odtud pochází, kdo mluví, záběry a co ukazují.
Modely a balíčky se stahují při prvním použití.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Skládá se jako film z celé e-knihy, každý obrázek se změní, když začne jeho záběr.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - Najednou: dostane-li místo storyboardu e-knihu, nechá nejdřív e2v napsat storyboard (čte se celá e-kniha).
   - Chcete-li opravit mluvčího, záběr nebo vzhled, upravte storyboard ve webovém rozhraní nebo ručně, i to, co čte obrazový model (`"picture"`).
     Hlasy jsou v `voices.json`, v pracovní složce (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` zapíše obojí a skončí. Spusťte stejný příkaz znovu a předělá se jen to, co vyplývá z opravy.
   - Opravený obrázek se překreslí sám. Opravený hlas, mluvčí nebo věta znamená, že se celá kapitola namluví znovu.
   - Hlas nebo anglický text, který jste opravili, zůstává, dokud se ve storyboardu nezmění list nebo záběr, ze kterého pochází.
   - Postava s `"keep": false` se nekreslí ani nedostane hlas. Někoho, koho storyboard nejmenuje (`?`), čte vypravěč.
   - Záběry kratší než `--min_shot` s sdílejí obrázek se sousedními záběry ve scéně.
   - **Rychlost**: na 4 jádrech CPU trvala kapitola o 110 slovech (video o délce 1 minuty) 8 minut pro storyboard, 2 až 3 pro anglické texty, 5 pro hlasy (XTTS) a 20 až 30 sekund na obrázek s `dreamshaper-lcm`; `flux2-klein` potřebuje na každý 1,5 až 4 minuty.
     Pro skutečnou kapitolu je správná cesta GPU.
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
Můžete nahrát libovolný hlasový zvuk v kterémkoli z podporovaných zvukových formátů, ideální doba trvání je přibližně 1 až 5 milionů.
Nezáleží na tom, jestli má nahrávka hlučné pozadí nebo přehrává hudbu — E2V vám hlas vyčistí.
Pozadí je ve výchozím nastavení odstraněno pomocí demucs (htdemucs) nebo pomocí [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
na audio.cpp s `default_voice_separation_engine = 'voice_isolator'` v `lib/conf.py` (demucs převezme, pokud nemůže běžet).

Vestavěný seznam klonovaných hlasů je převážně v angličtině. Pokud potřebujete, aby hlasy v jiných jazycích byly oficiálně
přidáno do seznamu, kontaktujte nás a po kontrole je přidáme.

<a id="fine-tuned-tts-models"></a>
## Doladěné (fine-tuned) TTS modely
<a id="fine-tune-your-own-tts-model"></a>
#### Vylaďte svůj vlastní model TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Odšumění tréninkových dat

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Kolekce doladěných TTS modelů

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Pro vlastní model XTTSv2 je povinný referenční zvukový klip hlasu:

## Vaše vlastní úprava Ebook2Videobook
Můžete libovolně upravovat libs/conf.py a přidávat či odebírat nastavení, která chcete. Pokud to plánujete, jednoduše si udělejte
kopii původního conf.py, abyste při každé aktualizaci ebook2videobook mohli zazálohovat svůj upravený conf.py a vrátit
původní. Stejný postup musíte naplánovat i pro models.py. Pokud chcete ze svého vlastního modelu
udělat oficiální doladěný model ebook2videobook, kontaktujte nás a my jej přidáme do seznamu předvoleb.

<a id="reverting-to-older-versions"></a>
## Návrat ke starším verzím
Vydání najdete -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Časté problémy:
- Moje GPU NVIDIA/ROCm/XPU/MPS není detekováno?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU je pomalé (lepší na serverovém SMP CPU), zatímco GPU může mít téměř převod v reálném čase.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Nemá však klonování hlasu zero-shot a hlasy jsou kvality Siri, ale na CPU je mnohem rychlejší).
- „Mám problémy se závislostmi“ - Použijte prostě Docker, je zcela samostatný a má režim headless,
   pro více informací přidejte na konec příkazu docker run parametr . `--help`
- „Mám problém s oříznutým zvukem!“ - PROSÍM, NAHLASTE TO JAKO ISSUE,
   nemluvíme každým jazykem a potřebujeme rady uživatelů, abychom doladili logiku dělení vět.😊
- „Cesta k této složce ebook2videobook je příliš dlouhá“ nebo se Piper zastaví u `Error processing file '.../phontab'`?
   Piper načítá svá data espeak-ng z `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` v systému Windows) a nelze jej otevřít po 159 bajtech (229 bajtech v systému Windows),<br>
   Cesta ke složce tedy musí mít nejvýše 98 znaků v systémech Linux/MacOS a 179 znaků v systému Windows (znak, který není v kódování ASCII, se počítá jako 2 až 4 znaky).<br>
   Spouštěcí skripty ji kontrolují při každém spuštění, před instalací čehokoli, a zastaví se v delší složce, také v nainstalované.<br>
   Přesuňte složku na kratší cestu, její `python_env` a modely se přesunou s ní (pip / pipx / Nix: poté nastavte `E2V_HOME` na její novou cestu).

## ***** PLÁN ROZVOJE *****
- Všechny funkce otevřené veřejným příspěvkům ⭐
- Jakákoli pomoc od lidí mluvících některým z podporovaných jazyků, aby nám pomohli vylepšit modely ⭐
- [x] Náhled bloků/kapitol před zahájením převodu
- [x] Úprava po převedené větě pro chirurgickou změnu textu
- [x] Vytvářejte hudební úvody, mezihry a konce; upravujte mezihry a konce
- [x] Integrace SML tagů pro hlas, pauzu, přerušení a další změny
- [x] Informace o parametrech -h -help v různých jazycích
- [x] OCR skenování pro PDF / JPG / BMP / PNG / TIFF
- [x] Složka notebooků [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Zajistit, aby dělení čínského textu nerozdělovalo slova, a zlepšit načasování pauz [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker kompozice
- [x] Podman compose
- [x] Notebook Kaggle
- [x] Notebook Google Colab
- [x] Integrace s Audiobookshelf
- [x] Možnost překladu e-knihy
- [x] Možnosti výstupního formátu
- [x] Převod s multiprocessingem
- [x] Dávkový převod složky e-knih
- [x] Detekce zařízení GPU
- [x] Odšumte jakýkoli referenční zvuk na pozadí pro nahrání hlasového klonování
- [x] Vlastní doladěné nahrávání modelu

#### Žádosti uživatelů
- [ ] Přidat jazykový model evropské portugalštiny alespoň pro xttsv2, fairseq, vits, piper (pomoc vítána)
- [ ] Přidat jazykový model sindhštiny alespoň pro xttsv2, fairseq, vits, piper (pomoc vítána)

#### Motory TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] Fish-speech / Fish Audio (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1)
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1)
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), váhy CC BY-NC 4.0 (pouze pro nekomerční použití)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1)
- [x] Ukecanec (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1)
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1)
- [x] Konfucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1)
- [x] Dots TTS (https://github.com/dot-audio/dots-tts)[cite: 1)
- [x] GPT-SOVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1)
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1)
- [x] Moss TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Kapesní TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1)
- [x] Gradium Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Supertonic (https://github.com/supertone-inc/supertonic)[cite: 1)
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1)
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1)
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Želva (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zóna 3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kůra (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1)
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini na audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Překlad souboru Readme
- [x] Arabština (ara)
- [x] Čínština (zho)
- [x] Angličtina (eng)
- [x] Španělština (Spa)
- [x] Francouzština (fra)
- [x] Němčina (deu)
- [x] Italština (ita)
- [x] Portugalština (por)
- [x] Polština (pol)
- [x] Turečtina (tur)
- [x] Ruština (rus)
- [x] Holandština (nld)
- [x] Čeština (ces)
- [x] Japonština (jpn)
- [x] Hindština (hin)
- [x] Bengálština (ben)
- [x] Maďarština (Hun)
- [x] Korejština (kor)
- [x] Vietnamština (vie)
- [x] Švédština (swe)
- [x] Perština (fas)
- [x] Jorubština (yor)
- [x] Svahilština (swa)
- [x] Indonéština (ind)
- [x] Slovenština (slk)
- [x] Chorvatština (hrv)

#### Kompatibilita s operačními systémy
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (není podporováno)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac s čipem Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Přispívání
Před otevřením problému nebo požadavku na vytažení si přečtěte [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Pravidla normalizace kódu Pythonu,
branch and pull request workflow, GUI legendy a překlady README, přidání TTS enginu, testování.

## Hledáme darování hardwaru pro beta testy
Přijímáme jakýkoli druh hardwaru pro testování našeho vývoje, jako například:
- Nvidia podporující cuda >= 11,8
- Karty XPU intel
- Karty ROCm AMD podporující ROCm >=5,7
- Notebook HP Fury G10/G11 nebo Dell 7780 I7 nebo I9

## Poděkování
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Sada nástrojů pro hluboké učení pro převod textu na řeč, testovaná ve výzkumu a výrobě.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Rychlý a lokální neurální převod textu na řeč.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml inferenční kód pro Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) – kód inference ggml pro Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- All-in-one, čistý C++ inferenční engine pro audio modely, poháněný ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) – Hudební model Google Magenta, používaný pro mezihry vedle MusicGen (váhy CC BY 4.0).

<a id="special-thanks"></a>
## Zvláštní poděkování
Pro všechny finanční a kódové přispěvatele každý příspěvek a návrh pomáhá zlepšit kvalitu E2V.