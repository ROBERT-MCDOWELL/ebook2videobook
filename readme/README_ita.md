<a id="ebook2videobook"></a>
# 📚 Da e-book ad audiobook (E2V)
> [!NOTE]
**In fase di sviluppo: ebook2videobook trasforma un ebook in un film, vedi [Storyboard of the movie](#storyboard).**<br>
Parte da [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, di Drew Thomasson e dei suoi collaboratori (Apache 2.0),<br>
e fa ancora tutto quello che fa ebook2audiobook: da ebook ad audiolibro. Gran parte di ciò che segue descrive questo.<br>
Non ancora su PyPI né su Docker Hub: installalo da questo repository e costruisci l'immagine Docker in locale.

Convertitore CPU/GPU da e-book ad audiolibro con capitoli e metadati<br/>
utilizzando motori TTS avanzati e molto altro.<br/>
Supporta la clonazione vocale e 1696 lingue!
> [!IMPORTANT]
**Questo strumento è destinato all'uso esclusivamente con e-book privi di DRM e acquisiti legalmente.** <br>
Gli autori non sono responsabili di alcun uso improprio di questo software né di eventuali conseguenze legali. <br>
Utilizza questo strumento in modo responsabile e nel rispetto di tutte le leggi vigenti.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Grazie per il supporto agli sviluppatori di ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Esecuzione locale
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)ISTRUZIONI
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Esecuzione da remoto
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Interfaccia grafica (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Clicca per vedere le immagini della GUI web</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demo

**Demo della nuova voce predefinita**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Altre demo</summary>

**Voce ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Voce giorno di pioggia**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Voce Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Voce David Attenborough** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Esempio**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Indice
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
## Funzionalità
- 🔧 **Motori TTS supportati**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Convertire più formati di file**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Area di testo** per convertire direttamente un breve testo in audio
- 🔍 **Scansione OCR** per file con pagine di testo sotto forma di immagini
- 🔊 **Sintesi vocale di alta qualità**, dal quasi tempo reale a una voce quasi reale
- 🗣️ **Clonazione vocale opzionale** utilizzando il tuo file vocale
- 🌐 **Supporta 1696 lingue** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Adatto a risorse limitate** — funziona con **2 GB di RAM / 1 GB di VRAM (minimo)**
- 🎵 **Formati di output dell'audiolibro**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard dell'e-book** realizzato da un LLM, su questo computer o sul tuo server: chi pronuncia ogni battuta, personaggi, scene e inquadrature, quindi una voce per personaggio, un'immagine per inquadratura e la musica e l'atmosfera di ogni scena, da correggere prima del film ([see below](#storyboard))
- 🎬 **Film dell'ebook** (`mp4`), fatto con l'audiolibro: le immagini delle inquadrature in lento movimento, o animate da un modello video con le labbra sulla voce (GPU), le voci, i capitoli e i sottotitoli ([see below](#storyboard))
- 🧠 **Tag SML supportati** — controllo granulare di interruzioni, pause, cambio voce e altro ([see below](#sml-tags-available))
- 🧩 **Modello personalizzato opzionale** utilizzando il tuo modello addestrato (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Modelli preset ottimizzati** addestrati dal team E2V<br/>
     <i>(Contattaci se hai bisogno di modelli ottimizzati aggiuntivi, o se desideri condividere i tuoi nell'elenco ufficiale dei preset)</i>


<a id="hardware-requirements"></a>
##  Requisiti hardware
- 2 GB di RAM min., 8 GB consigliati.
- 1 GB di VRAM min., 4 GB consigliati.
- Virtualizzazione abilitata se eseguito su Windows (solo Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> I moderni motori TTS sono molto lenti su CPU, quindi usa TTS di qualità inferiore come YourTTS, Tacotron2 ecc.</i>

<a id="supported-languages"></a>
## Lingue supportate
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Formati di e-book supportati
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Risultati migliori**: `.epub` o `.mobi` per il rilevamento automatico dei capitoli

<a id="output-and-process-formats"></a>
## Formati di output e di elaborazione
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Il formato di elaborazione può essere modificato in lib/conf.py

## Tag SML disponibili
- `[break]` — silenzio (intervallo casuale **0.3–0.6 sec.**)
- `[pause]` — silenzio (intervallo casuale **1.0–1.6 sec.**)
- `[pause:N]` — pausa fissa (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — cambia la voce predefinita o quella scelta nell'interfaccia o da riga di comando. `[voice:none]...[/voice]` — la voce integrata del modello, se ne ha una
- `[prompt]...[/prompt]` — il testo non viene letto, è il prompt di un'immagine del film e del suo movimento. `[prompt:N]...[/prompt]` — lo stesso, sullo schermo per **N s**
- `[emotion:sadness]...[/emotion]` — Solo Zonos2 e Zonos3: emozione per un passaggio (felicità, tristezza, disgusto, paura, sorpresa, rabbia, altro, neutro; Zonos3 anche calma, confusione) o una combinazione come `[emotion:sadness=0.7,neutral=0.3]`; gli altri motori la ignorano

**Dai un'occhiata al nostro altro repo dedicato all'aggiunta automatica di SML nel tuo e-book -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Prima di pubblicare un problema di installazione o un bug, cerca attentamente nella scheda dei problemi aperti e chiusi<br>
per essere sicuro che il tuo problema non esista già.**

>[!NOTE]
**Il formato EPUB è privo di qualsiasi struttura standard che definisca cosa sia un capitolo, un paragrafo, una prefazione, ecc.<br>
Quindi dovresti prima rimuovere manualmente qualsiasi testo che non vuoi convertire in audio.**


<a id="instructions"></a>
### Istruzioni
1. **Clona repo**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Installa / Esegui ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Nota per gli utenti MacOS: homebrew è installato per installare i programmi mancanti.</i>
     
   - **Launcher per Mac**  
     Fai doppio clic su `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     oppure
     Doppio clic su `ebook2videobook.cmd`

     <i>Nota per gli utenti Windows: scoop viene installato per installare i programmi mancanti senza privilegi di amministratore.</i>
   
1. **Apri la Web App**: Clicca sull'URL fornito nel terminale per accedere alla web app e convertire gli e-book. `http://localhost:7860/`
2. **Per un link pubblico**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (tutti i sistemi operativi, solo una volta installato e con il Python della sua cartella python_env)

> [!IMPORTANT]
**Se lo script viene interrotto e rieseguito, devi aggiornare la tua interfaccia grafica Gradio<br>
per consentire alla pagina web di riconnettersi al nuovo socket di connessione.**

<a id="pip-install"></a>
### Installazione con pip / pipx
Un altro modo per installare e avviare ebook2videobook, senza clonare il repository: pip installa il comando `ebook2videobook`<br>
(tutti i sistemi operativi, qualsiasi versione di Python 3.8+). Il repository clonato con i suoi script di avvio sopra continua a funzionare allo stesso modo.

1. **Installa il comando** da questo repository (non ancora su PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   o con raggi UV
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   o con il pip
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Installa / Esegui ebook2videobook**, con le stesse opzioni degli script di avvio:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Se il comando non viene trovato (la cartella degli script di pip non è nel suo PATH): `python -m ebook2videobook`

- Al primo avvio, ebook2videobook viene copiato in `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` su Windows) e installato lì<br>
  con il suo script di avvio, esattamente come farebbero `./ebook2videobook.command` o `ebook2videobook.cmd`.
- Per utilizzare un'altra cartella, imposta `E2V_HOME` prima del primo avvio e mantienila impostata per quelli successivi<br>
  (ovvero `export E2V_HOME=/data/ebook2videobook` su Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` quindi un nuovo terminale su Windows).<br>
  Mantenere il percorso breve: massimo 98 caratteri su Linux/MacOS, 179 su Windows, vedere [Common Issues](#common-issues).
- Questa cartella è una normale cartella ebook2videobook: anche `./ebook2videobook.command` (`./e2v.sh`) e `ebook2videobook.cmd` (`e2v.cmd`) funzionano al suo interno.
- Se quella cartella contiene già un ebook2videobook clonato o scaricato, viene avviato così com'è e pip non lo modifica mai.
- Percorsi relativi forniti a `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` e `--output_dir`<br>
  vengono letti dalla cartella in cui si digita il comando.
- Non è necessario disattivare il proprio ambiente virtuale o conda: ebook2videobook viene sempre eseguito nel proprio `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (facoltativamente con `--docker_mode compose` o `--docker_mode podman`)<br>
  crea l'immagine da quella cartella. Esegui anche i comandi `docker run` / `docker compose` che stampa da quella cartella:<br>
  i loro `./ebooks`, `./audiobooks`... mount e i file compose sono relativi ad esso. L'immagine accetta le stesse opzioni,<br>
  con percorsi all'interno del container (`/app/...`), vedere [Docker](#docker).
- **Aggiornamento**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` o `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Al successivo avvio, verranno aggiornati i file dell'app e verranno mantenuti `python_env`, modelli, voci, audiolibri e tutto ciò che hai aggiunto alla cartella.
- **Disinstalla**: `pip uninstall`, `pipx uninstall` o `uv tool uninstall` da soli rimuovono solo il comando:<br>
  la cartella e i suoi gigabyte di modelli rimangono. Disinstalla prima ebook2videobook con il comando stesso:
  1. Sposta i tuoi audiolibri dalla sottocartella `audiobooks` della cartella: tutto ciò che si trova nella cartella verrà eliminato.
  2. `ebook2videobook --uninstall`<br>
     Esegue il programma di disinstallazione della cartella, che richiede di confermare e quindi rimuove i collegamenti e i programmi che ha installato<br>
     (elencati in `.installed`) e il contenuto della cartella, quindi elimina la cartella.
  3. Esegui l'ultimo comando visualizzato per rimuovere `ebook2videobook` stesso, a seconda di come lo hai installato:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` o `pip uninstall ebook2videobook`.
  4. Se avete creato immagini Docker: `docker rmi ebook2videobook:<tag>` e `docker volume rm e2v_venvs`<br>
     (con Podman: `podman rmi localhost/ebook2videobook:<tag>` e `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Uso di Base
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (tutti i sistemi operativi)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Percorso del tuo file e-book
  - **[--voice]**: Percorso del file per la clonazione vocale (opzionale)
  - **[--language]**: Codice della lingua in ISO-639-3 (es.: ita per italiano, eng per inglese, deu per tedesco...).<br>
    La lingua predefinita è eng e --language è opzionale per la lingua predefinita impostata in ./lib/lang.py.<br>
    Sono supportati anche i codici ISO-639-1 a 2 lettere.


<a id="example-of-custom-model-zip-upload"></a>
###  Esempio di caricamento di un modello personalizzato in zip
  (deve essere un file .zip contenente i file di modello obbligatori. Esempio per XTTSv2: config.json, model.pth, vocab.json e ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Nota: l'ref.wav del tuo modello personalizzato è sempre la voce selezionata per la conversione</i>
     
- **<custom_model_path>**: Percorso del file `model_name.zip`,
      che deve contenere (a seconda del motore TTS) tutti i file obbligatori<br>
      (vedi ./lib/models.py).

<a id="storyboard"></a>
### Storyboard del film
Da un ebook a un film: un LLM legge tutto l'ebook e scrive
   1. **i suoi dialoghi**: chi dice ogni battuta, e quali parole esattamente. Le battute sono dove l'ebook ha virgolette o trattini, in qualsiasi lingua e anche quando è tradotto; il lettore di [E2A-SML](https://github.com/DrewThomasson/E2A-SML) trova chi le dice.
      Tutto il resto è narrazione (voce fuori campo).
      L'LLM non legge tutte le lingue altrettanto bene: vieni avvisato quando non trova nessuno per un terzo delle battute o più. Non può dire quando un nome è sbagliato, controllane alcuni.
   2. **i suoi personaggi**, una scheda ciascuno: nomi, ruolo, genere, età, aspetto, carattere, voce, e quale racconta la storia, se ce n'è uno.
      Comincia da quelli che parlano. Chi non parla mai c'è quando il libro lo nomina spesso o lo mostra più di una volta. I nomi degli altri vengono detti quando l'elenco è fatto: un'immagine può comunque mostrarli, senza scheda né ritratto.
      L'età è quella che dice il libro, altrimenti la più probabile da ciò che racconta: un ragazzo a scuola, la madre di figlie adulte. La voce e il ritratto sono scelti in base ad essa: correggila sulla scheda quando è sbagliata.
   3. **la sua scaletta**: le scene, ognuna con ciò che vi accade, il suo luogo e com'è, l'ora, l'atmosfera, chi c'è e come è recitata:
      dov'è ciascuno, che cosa fa. Una lunga conversazione nello stesso luogo è divisa in scene di circa 4 minuti, il film passa dall'una all'altra senza interruzione.
      Di' quanti minuti dura il film: ciò di cui la storia ha meno bisogno viene escluso, altre scene vengono accorciate, come fa un produttore con un romanzo.
      Ciò che resta è nelle parole dell'ebook, niente viene riscritto. Di norma resta tutto l'ebook.
   4. **la sua sceneggiatura**: le inquadrature di ogni scena che resta: chi si vede, il taglio dell'inquadratura e che cosa vediamo mentre si sentono le parole. Un'inquadratura dura circa 6 secondi, fino a 10 a meno che una frase sia più lunga.
      Il testo è tagliato dove finisce una voce, una frase o un paragrafo, mai dall'LLM. Chi parla viene dai dialoghi: ogni inquadratura ha al massimo una persona che parla, e il proprio audio.

**Il tipo dell'ebook** dice come viene letto: l'elenco accanto a **Storyboard**, o `--ebook_type`. Un manuale non ha personaggi, un romanzo non ha passaggi da seguire.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Un saggio e un ebook tecnico non hanno battute, neanche quando citano qualcuno. Puoi comunque aggiungere un personaggio con ✚. Le loro immagini non mostrano niente da leggere: un modello di immagini non scrive correttamente nessuna parola, numero o formula.
Il tipo vale per tutto l'ebook, non per un capitolo: i suoi personaggi e i suoi luoghi sono gli stessi ovunque. L'elenco conserva la tua scelta per l'ebook successivo. Con un altro tipo l'ebook viene riletto, resta solo ciò che è bloccato; in un saggio o in un ebook tecnico i personaggi di prima restano fuori dal film, e tornano con un tipo che ne ha.
Un progetto fatto prima che ci fossero i tipi è un romanzo, non viene riletto.

Poi, senza l'LLM, ogni personaggio che parla riceve **una voce** di `voices/` della sua età e del suo genere, solo per le proprie parole: `said Alice` resta alla voce fuori campo, che ha la voce dell'audiolibro.
Il personaggio che racconta la storia e la voce fuori campo sono la stessa persona: ne riceve una della sua età e del suo genere se non ne hai data nessuna.
Funzionano tutti i motori TTS, quelli che clonano una voce danno il risultato migliore.

Poi un modello di immagini disegna **le sue immagini**, su questa macchina: una di ogni personaggio e luogo, e da queste una di ogni inquadratura, così che un volto, dei vestiti e una stanza restino gli stessi da un'inquadratura all'altra, visti tanto da vicino quanto dice il taglio.
L'LLM scrive in inglese ciò che legge il modello di immagini.

Infine **il film** è fatto con l'audiolibro, `<audiobook name>.movie.mp4` accanto ad esso: l'immagine di ogni inquadratura mentre si leggono le sue parole, con uno zoom o una panoramica lenti, l'audio, i capitoli e i sottotitoli, che sono anche in `<audiobook name>.movie.vtt`.
Non ha bisogno di GPU.

Con una GPU da 12 GB o più, un modello video può **mettere in movimento le inquadrature**, ognuna a partire dalla sua immagine: il personaggio che si vede parlare dice le sue parole, con le labbra sulla sua voce, fermo mentre il narratore continua (`said Alice`), e le altre inquadrature si muovono come ha scritto l'LLM: un gesto, delle foglie, la luce.

Come usarlo:
   - **Interfaccia web**: seleziona **Storyboard** e converti. Dopo l'anteprima dei capitoli, se è abilitata, l'LLM legge i dialoghi, i personaggi, gli eventi e le scene: questa operazione richiede un po' di tempo. Vengono letti solo i capitoli che hai mantenuto.
     Quindi viene mostrato lo storyboard, una pagina per tutto. **In alto**, cosa accade nell'intero ebook. **Sotto**, l'elenco dei capitoli e, accanto, il pannello di quello selezionato: la sua sintesi, le sue opzioni, i suoi personaggi, le sue scene e le relative inquadrature.
     🡆 esegue il passaggio successivo e torna allo stesso pannello, che ora contiene più elementi: le inquadrature di ogni scena e le voci, un'immagine di ogni personaggio e luogo, quindi le immagini e i suoni di una scena, a titolo di esempio. Il testo sopra 🡆 indica quale viene dopo.
     L'ultimo 🡆 completa tutto ciò che manca ancora, quindi l'audiolibro e il suo film. 🡄 torna alla pagina principale, le tue modifiche vengono salvate.
     Puoi correggere qualsiasi cosa in qualsiasi momento, 🡆 quindi 🡆 esegue nuovamente solo ciò che viene modificato dalla tua correzione. Fai clic su un titolo nel pannello per comprimere la relativa sezione.
     Ciò che hai corretto rimane, non c'è nulla da spuntare: ciò che ha 🔒 in un elenco viene mantenuto, il simbolo ⇄ sotto questo elenco sostituisce solo il resto.
     Per eliminare una voce, un'immagine o un suono, il simbolo ⇄ accanto ad essi ne crea uno nuovo. Una scena rimane come l'hai corretta, finché non la correggi di nuovo.
     Anche il testo in inglese di un'immagine o di un suono rimane invariato finché non cambiano il personaggio, il luogo o la scena di cui parla.
     I riepiloghi sono redatti nella lingua dell'interfaccia. Un capitolo molto breve non ne ha. Sono presenti solo per aiutarti: il filmato non li utilizza e la riga di comando non li crea.
     Finché **Storyboard** è spuntato, puoi scegliere solo un formato di uscita con video: `mp4`, `mov` o `webm`.
     - **Le opzioni del filmato**. Gli elenchi accanto a **Storyboard**, nella pagina principale, riguardano l'intero filmato: il tipo di ebook, l'LLM, il modello di immagine o l'assenza di immagini, lo **stile** delle immagini, le dimensioni del filmato o l'assenza di filmato, il movimento e l'audio.
     Lo stile è cinema, animazione 3D, cartone animato, un altro qualsiasi dell'elenco, o le tue parole in inglese. Automatico: l'LLM sceglie quello che si addice al libro.
     Ogni capitolo ha il proprio stile, animazione e suono sopra il pannello, tutti su **Auto**: come indicato nella pagina principale, anche quando li modifichi successivamente. Scegline un altro e solo questo capitolo lo avrà.
     Anche un capitolo con musica o atmosfera ha il proprio stile musicale e i propri volumi, anche su **Auto**: come indicato in **L'intero film**. Selezionali o scrivili.
     L'LLM, il modello di immagini e le dimensioni sono gli stessi per tutti: l'LLM legge tutto l'ebook, un personaggio è disegnato da un solo modello, e un film ha una sola dimensione.
     - **L'intero film**, sotto la trama: cliccaci sopra per aprirlo. Digita la **durata del film**, quindi ✂: ogni scena viene mantenuta (✔), accorciata (✂) o esclusa (✖); in base a ciò che la storia perde senza di essa, conta sempre l'ultima.
     Questa è una proposta: cambiala per qualsiasi scena. Le tue scelte rimangono (🔒) con un'altra durata, ✂ le compensa con le altre scene. **Auto** ripristina le tue scelte: la scena ha la durata che le viene assegnata dalla lunghezza del film.
     La durata è una stima, 13 lettere al secondo e un secondo di silenzio tra due inquadrature: una voce lenta fa un film più lungo.
     Se ne vanno frasi intere, mai una parte di una, e niente viene scritto al loro posto: leggi ciò che resta di una scena importante, un LLM piccolo può escludere ciò di cui parla una frase successiva.
     Ciò che è escluso non viene letto né disegnato e non è nell'audiolibro, ma resta nel file del progetto: rimettilo quando vuoi, 🡆 allora fa solo ciò che manca.
     Per raccontare la storia in modo diverso, con meno parole, [summarize the ebook](#summarize-ebook) prima e converti il riassunto.
     Comprende anche la narrazione, letta o meno dalla voce fuori campo, e, una volta presenti i suoni, lo stile della musica (**Automatico**: il LLM sceglie quello più adatto al libro) e i volumi.
     - **Personaggi**: quelli che compaiono in questo capitolo. Un personaggio è lo stesso in ogni capitolo, così come un luogo: una correzione lo modifica ovunque.
     ✚ aggiunge un personaggio e 🗑 ne elimina uno. Un'altra lettura può ritrovarlo: togli piuttosto la spunta a **Nel film** per escluderlo definitivamente.
     ⇄ cerca nuovamente i caratteri dell'intero ebook. Mantiene quelli che hai corretto e, una volta che prosegui con 🡆, li mantiene tutti (🔒): da quel momento in poi, un'altra lettura o altri capitoli aggiungono solo quelli nuovi.
     Puoi ancora correggerli. Per farne rileggere uno, 🗑 poi ⇄.
     Trascina **la tua immagine di un personaggio** sulla sua scheda, e ha questo aspetto in tutto il film: vedi **Le tue immagini** più sotto.
     Il foglio contiene anche la voce: ascolta un campione, scegline un'altra o lascia fare a ⇄. L'elenco contiene anche le voci che hai caricato nella pagina principale. La voce fuori campo è sopra i personaggi.
     - **Scene**: quelle di questo capitolo, ⇄ cercale di nuovo sotto l'elenco.
     Il **luogo** di una scena è dove si svolge, come il set di un film. Tutte le scene con lo stesso luogo ne condividono l'aspetto e l'immagine: una correzione, o una tua immagine del luogo, le cambia tutte.
     Scegli un altro luogo, o scrivine uno nuovo, per spostare solo questa scena.
     **Come è recitata** è ciò che chiedi agli attori: scrivilo a modo tuo, poi il ⇄ della scena ne rifà le inquadrature.
     La scena ha anche la sua musica e la sua atmosfera: il testo di ciascuna e un lettore. Deselezionalo per una scena senza, correggi il testo e poi ⇄, oppure trascina un tuo file su di esso.
     - **Il copione della scena**, inquadratura per inquadratura: clicca su un'inquadratura o sulla sua immagine per correggerla. ✂ taglia una scena o un'inquadratura in due, ⤒ la unisce a quella precedente, **Nel film** esclude un'inquadratura o la reinserisce.
     **Chi lo dice** è la sezione in cui controlli il dialogo: scegli qualcuno o digita un nuovo nome, che aggiunge questo personaggio. Per prima cosa, spunta la casella sottostante per assegnare il nuovo nome a tutte le battute del personaggio precedente. **—** indica che non parla nessuno: è la voce fuori campo a pronunciare la battuta.
     Un testo dell'ebook può essere un **prompt** invece di una battuta: scegli 🎬 **Prompt** come voce della sua inquadratura. Il suo testo è allora ciò che mostra l'immagine, e come si muove, per i secondi che scegli, e nessuno lo legge.
     Nell'ebook stesso, o nei suoi capitoli nell'interfaccia, `[prompt]...[/prompt]` attorno a un testo fa lo stesso, anche attorno a uno che aggiungi: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     L'LLM lo traduce soltanto in inglese.
     Il pulsante 🎬 di una scena lo fa per tutta la sua narrazione, mentre deselezionando **La voce fuori campo legge la narrazione** in **L'intero film** la esclude da tutta la narrazione: si sentono solo i personaggi.
     L'audiolibro ha gli stessi silenzi, i sottotitoli lì non hanno niente.
     - **Le immagini** sono dove devono essere: nella scheda del personaggio, del luogo o della scena. I personaggi e i luoghi vengono disegnati ancora una volta per ogni stile presente in un capitolo.
     Un personaggio o un luogo ha un'immagine per ogni stile in cui si vede, con lo stesso aspetto e le stesse parole. Le tue immagini restano come sono in ogni stile.
     Correggi il testo in inglese o la luce della scena e ⇄ accanto al testo disegna di nuovo questa immagine. 🖼, nella parte superiore del pannello, crea tutte le immagini e i suoni che mancano in questo capitolo.
     Trascina un'immagine di tua proprietà su quella mostrata per sostituirla. Per conservare un disegno, indipendentemente dalle modifiche che apporterai in seguito, scaricalo e trascinalo di nuovo: a quel punto sarà tuo.
     - **Il movimento** del film è zoom lento, chi parla o ogni inquadratura. Ogni inquadratura ha quindi la sua specifica: **automatica** (il discorso di qualcuno visto abbastanza da vicino parla, il resto si muove o meno come indicato nell'elenco), parla, si muove o solo zoom lento, e cosa si muove, in inglese.
     Una volta fatto il film, ✎ ha entrambi per l'inquadratura della frase: ✔ li conserva, ⇄ rifà questa inquadratura.
     ✔ senza modifiche dà un'altra ripresa.
     - **File**: sotto l'elenco dei capitoli, ↧ scarica il progetto, 🡅 riporta indietro e 📜 scarica il copione dell'intero film per leggerlo o stamparlo, in [Fountain](https://fountain.io), il formato di testo dei programmi per i copioni.
     - **Il filmato** viene riprodotto sopra l'audiolibro, ↧ fornisce entrambi. Per correggere una frase, ferma il filmato su di essa, ✎ quindi ⇄: l'audiolibro e il filmato vengono riprodotti di nuovo, ma solo l'immagine di questa frase viene animata nuovamente.
     Tutto è come per il capitolo intero: le sue voci, le impostazioni del motore TTS quando è stato convertito, qualunque cosa dica ora la pagina principale, e il suo stile.
     L'immagine non viene ridisegnata.
   - **Modalità senza interfaccia**: le stesse schede sono in un file di progetto, `<ebook name>.story.json`
     L'opzione `--story` richiede un `--output_format` con video: `mp4` (predefinito), `mov` o `webm`.
     1. Scrivere chi dice ogni battuta e fermarsi lì:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        In `"dialogue"`, correggi lo `"speaker"` di una battuta: un personaggio, un nome nuovo, `"?"` per qualcuno senza nome, o vuoto per il narratore. Aggiungi `"locked": true` per conservarla quando l'ebook viene riletto.
        Lascia il suo `"chapter"` e i suoi `"spans"`, che dicono dov'è nel testo. Una volta che ci sono le scene, correggere chi parla in un'inquadratura cambia anche la sua battuta, e viceversa.
        Poi scrivere i personaggi:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Modifica il file: `"locked": true` conserva un personaggio così com'è, `"keep": false` lo esclude, `"narrator": true` è quello che racconta la storia (nessuno: una voce fuori campo).
        Solo `"name"` è obbligatorio, quindi puoi anche scrivere il file tu stesso prima della prima esecuzione.
     3. Scrivere le scene e ciò che il film ne prende, e fermarsi lì. `--movie_length` è quanti minuti dura, all'incirca, `0` o niente per tutto l'ebook:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Ogni scena ha il suo `"outline"`: `keep`, `shorten` o `leave_out`, e il suo `"weight"`, ciò che la storia perde senza di essa: `main`, `useful` o `extra`.
        Un'altra durata rifà la scaletta, la stessa la lascia come l'hai corretta.
        `"outline_locked": true` conserva la tua scelta qualunque sia la durata. In una scena da accorciare, `"keep": false` esclude un'inquadratura. Se non ce n'è nessuna, le sceglie l'LLM.
        `"movie_length"` nel file è la stessa cosa dell'opzione.
     4. Scrivere le inquadrature e fermarsi lì. Un testo già letto non viene riletto. La sceneggiatura è scritta anche per leggerla, accanto al file del progetto: `<ebook name>.fountain`.
        Una correzione va nel file del progetto, non lì:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Modifica le scene: `"locked": true` ne conserva una così com'è. Il testo di un'inquadratura è nelle sue `"sentences"`, una per riga: sposta una riga all'inquadratura prima o dopo per cambiare dove comincia, copia un'inquadratura e dividi le sue righe per tagliarla in due.
        `"kind"` è `narration`, `speech`, `thought` o `prompt`, `"speaker"` un personaggio o `"?"` per qualcun altro, `"spoken"` solo le parole che dice questo personaggio, senza il `said Alice` del narratore (vuoto: tutto il testo).
        Nessuno legge un `prompt`, il suo testo è ciò che mostra l'immagine, per i suoi `"seconds"` (da 1 a 60, senza di essi da 4 a 8 secondo la lunghezza del testo).
     6. Scegliere le voci e fermarsi lì:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Modifica le `"voices"`: `"file"` è una voce di `voices/` (`eng/child/female/DaisyStudious.wav`), un file audio accanto al file del progetto o il percorso di un altro qualsiasi, ripulito come quello di `--voice`.
        Vuoto: letto dalla voce fuori campo, la voce dell'elenco con il nome `""`. `"locked": true` la conserva quando cambia l'età o il genere del personaggio.
        `"narrate_speeches": false` esclude ciò che la voce fuori campo dice dentro una battuta (`said Alice`): lì si sentono solo le parole dei personaggi.
        `"narrate": false` esclude tutta la narrazione.
     8. Disegnare i personaggi e i luoghi (`--story_step looks`), poi le inquadrature (`--story_step images`). `--image_style` sceglie lo stile:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` dà qualcos'altro ad alcuni capitoli: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        I numeri sono i `"chapter"` delle scene, i valori quelli di `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` e `--ambience_volume`.
        Ciò che non c'è è come per il film.
        Un personaggio o un luogo ha la sua immagine in questi stili nel suo `"styled"`.
     9. Le immagini sono accanto al file del progetto, in `<ebook name>.story_pictures/`. Ogni personaggio, luogo e inquadratura ha la sua `"picture"`:
        `"text"` è ciò che il modello di immagini ne legge (lo stile, gli aspetti, il luogo e la `"light"` della scena si aggiungono a un'inquadratura), `"seed"` un altro numero per un'altra immagine, `"file"` può essere una tua immagine, `"locked": true` conserva quella che ha.
        Viene ridisegnato solo ciò che una correzione cambia: un nuovo aspetto di Alice, e le inquadrature in cui la si vede.
        Per dare prima la tua immagine di un personaggio o di un luogo, basta un percorso: `"picture": "alice.jpg"`, accanto al file del progetto.
     10. Avvialo di nuovo senza `--story_step` per l'audiolibro e il suo film, o per tutti i passaggi in una volta. `--movie_size` è `480p`, `720p`, `1080p` o `none` per il solo audiolibro, `--image_model none` esclude le immagini, e quindi il film:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` mette in movimento le inquadrature in cui si vede parlare un personaggio, `all` anche le altre. Ogni inquadratura ha il suo `"motion"`:
         `"mode"` è `auto`, `speaks`, `moves` o `still`, `"text"` che cosa si muove, in inglese (vuoto: lo scrive l'LLM), `"seed"` un altro numero per un'altra ripresa.
         Con `all`, `--motion_model ltx` mostra le inquadrature in cui nessuno parla a un modello più grande, vedere **Movimento** di seguito.
         Dalla anche a `--story_step images`, per leggere e correggere questi testi prima del film. Viene rifatto solo ciò che è cambiato:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` mette la musica sotto le voci, `ambience` i suoni del luogo, `all` entrambi. Dalla a `--story_step sounds` per scriverli e farli, poi fermarsi lì.
         Ogni scena ha la sua `"music"` e il suo `"ambience"`: `"text"` è ciò che legge il modello dei suoni, in inglese, `"seed"` un altro numero per averne un altro, `"file"` può essere un tuo file, `"on": false`, o soltanto `"music": false`, la esclude.
         `"music_style"`, `"music_volume"` e `"ambience_volume"` (in percentuale) valgono per tutto il film, come `--music_style`, `--music_volume` e `--ambience_volume`, `"chapter_options"` ne dà altri a un capitolo: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     L'interfaccia accetta lo stesso file (🡅 e ↧ sotto l'elenco dei capitoli), oppure un file zip contenente il file e le relative immagini e suoni, che ↧ fornisce una volta che ne contiene alcuni.
   - **LLM**: scaricato al primo uso (2,7 GB per il più piccolo) ed eseguito da llama.cpp sulla tua GPU, o lentamente sulla CPU. `--llm_model` ne sceglie un altro, anche qualsiasi file `.gguf`.
     Su un Mac con CPU Intel llama.cpp non ha un pacchetto: viene compilato la prima volta, da 5 a 30 minuti, con il `cmake` che e2v installa e il compilatore di macOS (`xcode-select --install`).
     Un LLM è lento su queste macchine, soprattutto con 8 GB di RAM: un altro computer può fargli da server, vedi più sotto.
   - **Le tue immagini** di personaggi e luoghi, in JPEG, PNG o WebP: l'LLM le guarda una per una e scrive ciò che vede, e queste parole, non quelle della scheda, sono nel prompt di ogni inquadratura con questo personaggio o questo luogo.
     Puoi correggerli nella scheda del personaggio o del luogo. `flux2-klein` attinge anche dall'immagine stessa: stesso viso, stessi vestiti.
     `dreamshaper-lcm` prende il volto e i capelli dalla tua immagine di un personaggio, e ha solo le parole per i vestiti e i luoghi.
     Un solo volto che guarda l'obiettivo, non troppo lontano, funziona meglio. Per vedere, l'LLM ha bisogno di un altro file, scaricato la prima volta (0,7 GB per il più piccolo). Un tuo file `.gguf` ha bisogno del suo file `mmproj` accanto, il tuo server di un modello che legge le immagini: senza, si usano le parole della scheda e vieni avvisato.
   - **Il tuo server LLM** (Ollama, LM Studio, vLLM, un'API nel cloud...): `--llm_url`, anche per l'interfaccia web. Il testo dell'ebook, e le tue immagini di personaggi e luoghi, vengono inviati a quel server.
     Viene usato il suo primo modello, `--llm_model` ne sceglie un altro. Una chiave API va solo nell'ambiente, mai nella riga di comando né nell'interfaccia: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Modello di immagini**: `--image_model`, scaricato al primo uso. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB), per una GPU da 12 GB o più, conserva i volti, i vestiti e i luoghi.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB), per una GPU più piccola o una CPU, è più semplice.
     Conserva il volto e i capelli di ogni personaggio, dal ritratto che ha disegnato o dalla tua immagine, con [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (altri 2,6 GB): ridisegna un ritratto finché non ti piace, tutte le inquadrature lo seguono.
     I vestiti e i luoghi seguono solo gli aspetti scritti, e così due persone viste da lontano, e tre o più in un'inquadratura: i loro volti si mescolerebbero.
     Una risata o un grido è più tenue con un volto conservato. Su una CPU a 4 core un'immagine richiede circa 30 secondi con esso e da 1,5 a 4 minuti con `flux2-klein`: usa una GPU per un romanzo intero.
   - **Film**: `--movie_size`, 720p di norma. Su una CPU a 4 core è fatto circa 6 volte più in fretta di quanto dura, `1080p` a metà di questa velocità. Un'ora occupa circa 0,5 GB, e altrettanto nella cartella della conversione, per correggere una frase senza rifare tutto.
     Un bordo uniforme lasciato attorno a un dipinto viene tagliato. Le immagini sono larghe circa 1024 pixel: `1080p` dà un film più fluido, non più nitido. Le inquadrature di una scena più brevi di 2 secondi condividono un'immagine.
   - **Movimento**: `--movie_motion`, nessuno di norma. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB da scaricare) per i personaggi che parlano, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) per le altre inquadrature, su una GPU da 12 GB o più, e 32 GB di RAM: leggono le voci e i testi con un modello da 18 GB, che passa sul disco quando la memoria manca.
     Su una CPU funziona ma richiede circa un'ora per secondo di film.
     `--motion_model ltx` fornisce queste altre immagini a [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), un modello molto più grande, per una GPU di almeno 16 GB: ciò che non vi trova spazio attende nella RAM, fino a 32 GB, e viene nuovamente letto dal disco con una capacità inferiore.
     Innanzitutto, accetta le sue condizioni sulla relativa pagina con il tuo account Hugging Face e imposta `HF_TOKEN` su un token di questo account. La sua licenza è gratuita per un fatturato inferiore a 10 milioni di dollari all'anno.
     Le sue clip hanno una risoluzione di 1024x576, la stessa delle immagini, e una durata massima di 19 secondi. I personaggi che parlano rimangono con Kandinsky S2V Lite, l'unico che muove le labbra in sincronia con la voce.
     Le clip di Kandinsky sono 864x480. Tutti vengono ingranditi per `720p` e `1080p` e rimangono in `<ebook name>.story_pictures/`: una conversione che è stata interrotta riprende da lì. Il file zip dell'interfaccia li esclude.
     Una battuta dura almeno 4,7 secondi per il modello, anche una sola parola. Un'inquadratura che non si può fare conserva il suo zoom lento, il film non si ferma mai per questo.
     Parla meglio con una sola persona nell'immagine: con due, anche l'altra può muovere le labbra, scegli `still` o `moves` per questa inquadratura.
   - **Suono**: `--movie_sound`, nessuno di norma. La musica viene dal modello degli interludi (`--interlude_model`), secondo l'atmosfera della scena: le scene di un capitolo con la stessa atmosfera ne condividono una.
     L'ambiente viene da [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB da scaricare), secondo il suo luogo e la sua ora. Entrambi si abbassano prima che qualcuno parli e risalgono dopo, e lasciano il posto a un interludio.
     In una scena lunga la musica ogni tanto riposa. Su una CPU a 4 core conta circa 2 minuti per ognuno, lo stesso viene fatto una volta sola.
     Li ha solo il film, l'audiolibro resta com'è. Sono in `<ebook name>.story_sounds/`. Un suono che non si può fare viene escluso, il film non si ferma mai per questo.

### Per Guida Dettagliata con elenco di tutti i Parametri da utilizzare
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (tutti i sistemi operativi)
     ```bash
     ebook2videobook --help
     ```
   - **O per tutti i sistemi operativi**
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

NOTA: in modalità gradio/gui, per annullare una conversione in corso, basta cliccare sulla [X] del componente di caricamento dell'e-book.
SUGGERIMENTO: se serve qualche pausa in più, aggiungi '[pause:3]' per 3 sec., ecc.

<a id="docker"></a>
### Docker
1. **Clona il repository**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Costruisci il container**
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
4. **Eseguire il container:**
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
- NOTA: MPS non è esposto nel docker, quindi è necessario utilizzare la CPU
- NOTA: il volume denominato `e2v_venvs` conserva i motori TTS installati nel proprio ambiente virtuale (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS ecc.)
  tra un'esecuzione e l'altra del container, così non vengono reinstallati ogni volta. Per reimpostarli: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Utensili
Strumenti autonomi, eseguiti con il Python di e2v (`python_env`, creato dal primo lancio di e2v).

<a id="preload-models"></a>
### Modelli di precarico per installazioni offline: `tools/preload_models.py`
Scarica ogni modello utilizzato da e2v (motori TTS e loro perfezionamenti, conversione vocale, stanza, pyannote, demucs,
isolatore vocale, interludi musicali, l'LLM, il modello di immagini e i modelli video dello storyboard, pacchetti argos-translate, dati tesseract, jieba e le voci) in un'unica cartella organizzata
esattamente come `./models`, ad esempio su una chiavetta USB. Sulla macchina offline, copiare quella cartella in `./models` di e2v
e la cartella `voices` scritta accanto ad essa in `./voices` di e2v.
Ogni lavoro completato viene registrato in `<models_dir>/.e2a_downloads.json`: una nuova esecuzione salta ciò che è già fatto e riavvia
ciò che è stato interrotto (ctrl-c, crash, chiavetta scollegata) dopo averne rimosso i file parziali.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` elenca i lavori e il loro stato (fatto, interrotto, da fare) senza scaricare nulla.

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
### Traduci ebook da e2v: `tools/translate_ebook.sh`/`tools/translate_ebook.cmd`
Traduce file EPUB/AZW3, un'intera cartella (`-r` per le sue sottocartelle) o un elenco di percorsi (`@list.txt`)
in ebook tradotti, offline, con il plugin calibre Argos Translate incluso in
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Indipendente dalla conversione dell'audiolibro: scrive solo ebook.
Richiede calibre (già richiesto da e2v) e usa il `python_env` e i pacchetti argos-translate di e2v:
una coppia di lingue già usata da e2v non viene scaricata di nuovo, una mancante viene scaricata al primo utilizzo.
Il plugin viene installato al primo utilizzo nel profilo calibre di e2v (`./run`), il tuo calibre non viene toccato.
`--to fra,ara,spa` traduce in più lingue contemporaneamente, un ebook per lingua, e `--to all` in ogni
lingua raggiungibile dalla sorgente (`--from`, altrimenti la lingua di ogni libro; solo quelle installate con `--no_download`).
`--list --from eng` elenca le lingue in cui si traduce dall'inglese (installate, scaricabili o tramite l'inglese per
un'altra sorgente).
Gli altri formati letti da `ebook-convert` di calibre (PDF, DOCX, MOBI, TXT, ...) vengono convertiti in EPUB una sola volta, prima della
prima lingua, e tradotti come EPUB: `--from` è necessario quando non indicano alcuna lingua, come spesso accade per PDF e TXT.
Senza `-o` o `--output_dir`, ogni traduzione viene salvata accanto al suo libro come `<name>.<lang>.<ext>`,
e un libro la cui traduzione esiste già viene saltato (`--overwrite` per tradurlo di nuovo).
I launcher nella cartella `tools/` eseguono `tools/translate_ebook/translate_ebook.py` con `python_env`, nulla da attivare,
da qualsiasi cartella (i percorsi relativi vengono presi da dove viene avviato):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Oppure direttamente con il Python di `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Avviato con qualsiasi altro Python,
     lo script si riavvia da solo con quello di `python_env`.
   - **Docker**: eseguirlo all'interno del container e2v, ad es. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     con percorsi visti dal container.
   - **Velocità**: argostranslate viene eseguito in base alle proprie impostazioni predefinite (CTranslate2 sceglie i thread e il tipo di calcolo più veloce,
     int8 sulla CPU), non sul thread 1 di e2v in float32. Impostare `ARGOS_INTRA_THREADS` o `ARGOS_COMPUTE_TYPE` per sovrascriverli.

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
### Riassumi un ebook da e2v: `tools/summarize_ebook/summarize_ebook.py`
Scrive un breve e-book a partire da uno lungo: riassume in poche frasi cosa succede nell'intero libro e poi in ciascuno dei suoi capitoli.
Consegna questo breve e-book a e2v per ascoltarlo o per realizzarne un breve filmato con [storyboard](#storyboard).
Legge tutti i formati supportati da e2v e l'LLM è quello dello storyboard: scaricato al primo utilizzo, su questo computer o sul tuo server con `--llm_url`.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/summarize_ebook/summarize_ebook.py '/path/to/book.epub'
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\summarize_ebook\summarize_ebook.py "C:\path\to\book.epub"
     ```
   - Il riassunto è `<ebook name>.summary.epub`, accanto all'e-book. `-o` indica un altro nome, `.txt` per un testo semplice.
   - `--sentences` è la lunghezza: al massimo 6 frasi per ogni capitolo per impostazione predefinita, fino a 30.
   - `--to fra` lo racconta in una lingua diversa da quella dell'e-book. I titoli dei capitoli rimangono invariati.
   - `--language` è necessario per un file PDF, TXT, DOCX... che non indica la sua lingua.
   - `--list_chapters` stampa i capitoli, `--chapters 3-14` prende solo questi: senza la prefazione o l'indice.
   - I capitoli di meno di 600 lettere, la pagina del titolo o la dedica, nonché la licenza del Progetto Gutenberg, vengono omessi.
   - Interrotto, lo stesso comando riprende da dove si è interrotto.
   - **Velocità**: su 4 core della CPU con il LLM più piccolo, un romanzo di 26.000 parole (12 capitoli) ha richiesto 20 minuti. Una GPU è molto più veloce e un LLM più grande commette meno errori: quello più piccolo a volte confonde chi fa cosa.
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
### Controlla un audiolibro per verificare la presenza di allucinazioni: `tools/check_audiobook_hallucinations.py`
Elenca le frasi di un audiolibro e2v completato che non pronunciano il loro testo: balbettio, una parola o una frase pronunciata due volte
o saltato, borbottare prima o dopo il testo, una frase troppo lunga o troppo corta per il testo (XTTS e gli altri
i motori autoregressivi lo fanno di tanto in tanto). Solo segnalazione: l'audiolibro non viene modificato, sei tu a decidere cosa rifare.
Legge le `.vtt` e2v scritte accanto a ogni audiolibro (un cue per frase), trascrive ogni frase con
`facebook/mms-1b-all` (1.162 lingue, circa 4 GB, scaricato in `./models/tts` al primo utilizzo) e confronta le
lettere di entrambi i testi, romanizzate, quindi qualsiasi alfabeto funziona. I limiti derivano dal libro stesso (le mediane di tutte le sue
frasi), nomi o un testo difficile li fanno aumentare per l'intero libro, mentre un'allucinazione si distingue.
Le frasi di meno di 10 lettere e quelle che contengono ancora cifre vengono sottoposte solo al controllo della lunghezza, così come le lingue che MMS non conosce.
Viene rilevata una parola mancante di 5 lettere o più (tutte e 19 nelle frasi XTTS lette con una parola omessa), una volta in un breve intervallo di tempo
dell'audio circostante conferma che non è presente: il sistema di riconoscimento omette una parola all'inizio o alla fine di una frase lunga
che percepisce autonomamente. Nella maggior parte dei casi, una parola mancante di 3 o 4 lettere non è un errore: il sistema di riconoscimento omette le parole brevi anche in presenza di un audio di buona qualità.
Ogni frase contrassegnata viene stampata non appena viene rilevata, e tutte vengono riportate nuovamente in una tabella alla fine, ordinate per blocco e
numeri delle frasi come li numera e2v (a partire da 0). Ogni frase con il suo problema, il suo testo, ciò che è stato percepito invece e
le sue misure sono salvate in `<audiobook>.hallucinations.json`. Durante l'esecuzione, una frase viene valutata in base alle frasi precedenti
Ecco la tabella relativa all'intero libro: una frase stampata all'inizio può essere cancellata alla fine, come indicato dalla riga sotto la tabella. I numeri provengono dal `.vtt` (e2v assegna un nome a ogni cue `block <n> sentence <n>`); in un audiolibro realizzato in precedenza,
i blocchi vengono conteggiati a partire dai suoi capitoli, dopo che un blocco è stato escluso dalla conversione.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Una cartella controlla tutti gli audiolibri in essa contenuti che hanno il loro `.vtt` (tutte le parti di un audiolibro suddiviso).
   - `--language` è necessario per un libro tradotto: il suo tag lingua indica la lingua dell'e-book.
   - **Dispositivo**: `--device` assume i nomi di e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` o `jetson` (metà precisione su
     le GPU ma MPS). Per impostazione predefinita, è quello per cui è stato installato e2v e la CPU quando non è possibile utilizzare quello.
   - **Velocità**: 7,6 minuti di audio hanno richiesto da 2,3 a 5,4 minuti su 4 core della CPU; una GPU è la soluzione ideale per un intero libro.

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
### Trasformare un capitolo dello storyboard in un video: `tools/chapter2video/chapter2video.py` (prototipo)
Fa il film di un capitolo dello [storyboard](#storyboard) senza convertire tutto l'ebook, per provarvi voci e immagini: una voce per personaggio, un'immagine per inquadratura con uno zoom o una panoramica lenti, sottotitoli disattivabili.
Legge `<ebook name>.story.json`, corretto o no: chi parla, le inquadrature e ciò che mostrano vengono da lì.
I modelli e i pacchetti vengono scaricati al primo uso.
   1. A ogni personaggio che parla viene assegnata la voce scelta per lui nello storyboard (`--story_step voices` o nell'interfaccia); in caso contrario, gli viene assegnata una delle `voices/` della sua età e del suo sesso. Per quanto riguarda le parole che pronuncia, solo "disse Anna" rimane con la voce del narratore. e2v legge il capitolo con il motore di `--tts_engine` (provato solo con XTTS); le opzioni che questo strumento non conosce (`--speed`, `--temperature`...) gli vengono fornite.
   2. Le inquadrature mostrano le immagini dello storyboard (`--story_step images` o dell'interfaccia). Quelle mancanti vengono disegnate allo stesso modo, accanto allo storyboard, con l'LLM (`--llm_model`, `--llm_url`) e il modello di immagine (`--image_model`) di e2v.
   3. È montato come il film di un ebook intero, ogni immagine cambia quando comincia la sua inquadratura.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - In un colpo solo: se riceve un ebook invece dello storyboard, fa prima scrivere lo storyboard a e2v (viene letto tutto l'ebook).
   - Per correggere chi parla, un'inquadratura o un aspetto, modifica lo storyboard nell'interfaccia web o a mano, anche ciò che legge il modello di immagini (`"picture"`).
     Le voci sono in `voices.json`, nella cartella di lavoro (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` scrive entrambi e si ferma. Avvia di nuovo lo stesso comando e viene rifatto solo ciò che dipende da una correzione.
   - Un'immagine corretta viene ridisegnata da sola. Una voce, una persona che parla o una frase corretta fa ridire tutto il capitolo.
   - Una voce o un testo inglese che hai corretto resta finché la scheda o l'inquadratura da cui viene non cambia nello storyboard.
   - Un personaggio con `"keep": false` non viene disegnato né riceve una voce. Qualcuno che lo storyboard non nomina (`?`) è letto dal narratore.
   - Le inquadrature più brevi di `--min_shot` secondi condividono l'immagine delle vicine nella scena.
   - **Velocità**: su 4 core di CPU, un capitolo di 110 parole (un video di 1 minuto) ha richiesto 8 minuti per lo storyboard, da 2 a 3 per i testi inglesi, 5 per le voci (XTTS) e da 20 a 30 secondi per immagine con `dreamshaper-lcm`; `flux2-klein` richiede da 1,5 a 4 minuti per ognuna.
     Una GPU è quello che ci vuole per un capitolo vero.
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
## Voci clonate
È possibile caricare qualsiasi audio vocale in uno qualsiasi dei formati audio supportati, la durata ideale è di circa 1-5 minuti.
Non importa se la registrazione ha uno sfondo rumoroso o se la musica viene riprodotta su di essa: E2V ripulirà la voce per te.
Lo sfondo viene rimosso da demucs (htdemucs) per impostazione predefinita o dal [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
su audio.cpp con `default_voice_separation_engine = 'voice_isolator'` in `lib/conf.py` (demucs subentra se non riesce a essere eseguito).

L'elenco delle voci clonate integrate è principalmente in inglese. Se hai bisogno che le voci in altre lingue siano ufficialmente
aggiunto all'elenco, ti preghiamo di contattarci e li aggiungeremo dopo averlo esaminato.

<a id="fine-tuned-tts-models"></a>
## Modelli TTS ottimizzati (fine-tuned)
<a id="fine-tune-your-own-tts-model"></a>
#### Ottimizza il tuo modello TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Rimuovere il rumore dai dati di addestramento

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Collezione di modelli TTS ottimizzati

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Per un modello personalizzato XTTSv2 è obbligatorio un clip audio di riferimento della voce:

## La tua personalizzazione di Ebook2Videobook
Sei libero di modificare libs/conf.py per aggiungere o rimuovere le impostazioni che desideri. Se intendi farlo, crea semplicemente
una copia del conf.py originale così che, a ogni aggiornamento di ebook2videobook, tu possa salvare il tuo conf.py modificato e ripristinare
quello originale. Devi pianificare lo stesso processo per models.py. Se desideri rendere il tuo modello personalizzato
un modello ottimizzato ufficiale di ebook2videobook, contattaci e lo aggiungeremo all'elenco dei preset.

<a id="reverting-to-older-versions"></a>
## Ripristino delle versioni precedenti
Le release sono disponibili -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Problemi comuni:
- La mia GPU NVIDIA/ROCm/XPU/MPS non viene rilevata?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  La CPU è lenta (meglio su una CPU SMP da server) mentre la GPU può ottenere una conversione quasi in tempo reale.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Non ha però la clonazione vocale zero-shot, e le voci sono di qualità Siri, ma è molto più veloce su CPU).
- «Ho problemi di dipendenze» - Usa semplicemente Docker, è completamente autonomo e ha una modalità headless,
   aggiungi il parametro  alla fine del comando docker run per maggiori informazioni. `--help`
- «Ho un problema di audio troncato!» - PER FAVORE APRI UN ISSUE A RIGUARDO,
   non parliamo tutte le lingue e abbiamo bisogno dei consigli degli utenti per perfezionare la logica di divisione delle frasi.😊
- "Il percorso di questa cartella ebook2videobook è troppo lungo" o Piper si interrompe con `Error processing file '.../phontab'`?
   Piper legge i suoi dati espeak-ng da `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` su Windows) e non è possibile aprirlo oltre i 159 byte (229 su Windows),<br>
   quindi il percorso della cartella stessa deve essere al massimo di 98 caratteri su Linux/MacOS e di 179 su Windows (un carattere non ASCII conta da 2 a 4).<br>
   Gli script di avvio lo controllano a ogni avvio, prima di installare qualsiasi cosa, e si fermano in una cartella più lunga, anche se installata.<br>
   Sposta la cartella in un percorso più breve; i suoi `python_env` e i modelli si sposteranno insieme ad essa (pip / pipx / Nix: quindi imposta `E2V_HOME` sul suo nuovo percorso).

## Roadmap
- Tutte le funzionalità aperte ai contributi pubblici ⭐
- Qualsiasi aiuto da parte di persone che parlano una delle lingue supportate per aiutarci a migliorare i modelli ⭐
- [x] Anteprima di blocchi/capitoli prima di avviare la conversione
- [x] Modifica per frase convertita per un cambiamento chirurgico del testo
- [x] Genera intro, interludi e finali musicali; modifica interludi e finali
- [x] Integrazione dei tag SML per voce, pausa, interruzione e altre modifiche
- [x] Informazioni sui parametri -h -help in diverse lingue
- [x] Scansione OCR per PDF / JPG / BMP / PNG / TIFF
- [x] Cartella dei notebook [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Fare in modo che la divisione del testo cinese non spezzi le parole e migliorare la sincronizzazione delle pause [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker Compose
- [x] Podman compone
- [x] Notebook Kaggle
- [x] Notebook Google Colab
- [x] Integrazione con Audiobookshelf
- [x] Opzione di traduzione dell'e-book
- [x] Scelte del formato di output
- [x] Conversione con multiprocessing
- [x] Conversione in batch di una cartella di e-book
- [x] Rilevamento del dispositivo GPU
- [x] Rimuovi il rumore di fondo da qualsiasi traccia audio di riferimento per il caricamento della clonazione vocale
- [x] Caricamento del modello personalizzato perfezionato

#### Richieste degli utenti
- [ ] Aggiungere un modello linguistico portoghese europeo almeno per xttsv2, fairseq, vits, piper (aiuto benvenuto)
- [ ] Aggiungere un modello linguistico sindhi almeno per xttsv2, fairseq, vits, piper (aiuto benvenuto)

#### Motori TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] Parlato dei pesci / Audio dei pesci (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] TTS audio Higgs (https://github.com/higgs-audio/higgs-audio)[cite: 1]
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
- [x] TTS di Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), pesi CC BY-NC 4.0 (solo per uso non commerciale)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Chiacchierone (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Indice-tts / Indice TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confucio 4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Puntini TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS Locale / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Tasca TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Fonone al Gradio (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertonica (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Pifferaio (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotrone2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Tartaruga (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Corteccia (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini su audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Traduzione del Readme
- [x] Arabo (ara)
- [x] Cinese (zho)
- [x] Inglese (ENG)
- [x] Spagnolo (spa)
- [x] Francese (fra)
- [x] Tedesco (deu)
- [x] Italiano (ita)
- [x] Portoghese (POR)
- [x] Polacco (pol)
- [x] Turco (tur)
- [x] Russo (rus)
- [x] Olandese (nld)
- [x] Ceco (ces)
- [x] Giapponese (jpn)
- [x] Hindi (hin)
- [x] Bengalese (ben)
- [x] Ungherese (hun)
- [x] Coreano (kor)
- [x] Vietnamita (vie)
- [x] Svedese (swe)
- [x] Persiano (fas)
- [x] Yoruba (yor)
- [x] Swahili (swa)
- [x] Indonesiano (ind)
- [x] Slovacco (slk)
- [x] Croato (hrv)

#### Compatibilità del sistema operativo
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (non supportato)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac con chip Apple
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Contributi
Prima di aprire un problema o una richiesta pull, leggi [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Regole di normalizzazione del codice Python,
flusso di lavoro di richiesta branch e pull, legende GUI e traduzioni README, aggiunta di un motore TTS, test.

## Cercasi donazione di hardware per i beta test
Accettiamo qualsiasi tipo di hardware per testare il nostro sviluppo, come:
- Nvidia Supporting cuda >= 11,8
- Schede intel XPU
- Schede ROCm AMD che supportano ROCm >=5,7
- Laptop HP Fury G10/G11 o Dell 7780 I7 o I9

## Crediti
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Un toolkit di deep learning per la sintesi vocale, collaudato nella ricerca e nella produzione.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Motore di sintesi vocale neurale veloce e locale.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- codice di inferenza ggml per Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- codice di inferenza ggml per Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) - Un motore di inferenza C++ all-in-one e puro per modelli audio, alimentato da ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Modello musicale di Google Magenta, utilizzato per gli intermezzi insieme a MusicGen (pesi CC BY 4.0).

<a id="special-thanks"></a>
## Ringraziamenti speciali
A tutti i contributori finanziari e di codice, ogni contributo e suggerimento aiuta a migliorare la qualità di E2V.