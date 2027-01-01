<a id="ebook2videobook"></a>
# 📚 E-Book zu Hörbuch (E2V)
> [!NOTE]
**In früher Entwicklung: ebook2videobook macht aus einem E-Book einen Film, siehe [Storyboard of the movie](#storyboard).**<br>
Es geht aus [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24 hervor, von Drew Thomasson und den Mitwirkenden (Apache 2.0),<br>
und kann weiterhin alles, was ebook2audiobook kann: vom E-Book zum Hörbuch. Das meiste, was folgt, beschreibt das.<br>
Noch nicht auf PyPI oder Docker Hub: Installieren Sie es aus diesem Repository und bauen Sie das Docker-Image lokal.

CPU/GPU-Konverter von E-Book zu Hörbuch mit Kapiteln und Metadaten<br/>
unter Verwendung fortschrittlicher TTS-Engines und vielem mehr.<br/>
Unterstützt Sprachklonen und 1696 Sprachen!
> [!IMPORTANT]
**Dieses Tool ist ausschließlich für die Verwendung mit DRM-freien, legal erworbenen E-Books bestimmt.** <br>
Die Autoren übernehmen keine Verantwortung für jeglichen Missbrauch dieser Software oder daraus resultierende rechtliche Folgen. <br>
Verwenden Sie dieses Tool verantwortungsvoll und in Übereinstimmung mit allen geltenden Gesetzen.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Danke, dass Sie die Entwickler von ebook2videobook unterstützen!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Lokal ausführen
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)](#Anleitung)
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Remote ausführen
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### GUI-Oberfläche
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Zum Anzeigen von Bildern der Web-GUI klicken</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demos

**Demo der neuen Standardstimme**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Weitere Demos</summary>

**ASMR-Stimme** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Regentag-Stimme**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett-Stimme**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David-Attenborough-Stimme** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Beispiel**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Inhaltsverzeichnis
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
## Funktionen
- 🔧 **Unterstützte TTS-Engines**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Mehrere Dateiformate konvertieren**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Textbereich** zum direkten Umwandeln eines kurzen Texts in Audio
- 🔍 **OCR-Erkennung** für Dateien mit Textseiten als Bilder
- 🔊 **Hochwertige Sprachausgabe**, von nahezu Echtzeit bis zu nahezu echter Stimme
- 🗣️ **Optionales Stimmenklonen** mit Ihrer eigenen Sprachdatei
- 🌐 **Unterstützt 1.696 Sprachen** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Ressourcenschonend** — läuft mit **2 GB RAM / 1 GB VRAM (Minimum)**
- 🎵 **Hörbuch-Ausgabeformate**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard des E-Books**, erstellt von einem LLM auf diesem Computer oder auf Ihrem eigenen Server: Wer sagt welche Zeile, Charaktere, Szenen und Einstellungen, dann eine Stimme pro Charakter, ein Bild pro Einstellung sowie die Musik und die Atmosphäre jeder Szene, die vor dem Film zu korrigieren sind ([see below](#storyboard))
- 🎬 **Film des E-Books** (`mp4`), zusammen mit dem Hörbuch erstellt: die Bilder der Einstellungen in langsamer Bewegung, oder von einem Videomodell bewegt, mit den Lippen passend zur Stimme (GPU), die Stimmen, die Kapitel und die Untertitel ([see below](#storyboard))
- 🧠 **SML-Tags unterstützt** — feingranulare Steuerung von Unterbrechungen, Pausen, Stimmwechsel und mehr ([see below](#sml-tags-available))
- 🧩 **Optionales benutzerdefiniertes Modell** mit Ihrem eigenen trainierten Modell (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Feinabgestimmte Preset-Modelle**, trainiert vom E2V-Team<br/>
     <i>(Kontaktieren Sie uns, wenn Sie zusätzliche feinabgestimmte Modelle benötigen oder Ihre eigenen zur offiziellen Preset-Liste beitragen möchten)</i>


<a id="hardware-requirements"></a>
##  Hardware-Anforderungen
- 2 GB RAM min., 8 GB empfohlen.
- 1 GB VRAM min., 4 GB empfohlen.
- Virtualisierung aktiviert, falls unter Windows ausgeführt (nur Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (Apple-Silicon-CPU)

*<i> Moderne TTS-Engines sind auf der CPU sehr langsam, verwenden Sie daher TTS geringerer Qualität wie YourTTS, Tacotron2 usw.</i>

<a id="supported-languages"></a>
## Unterstützte Sprachen
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Unterstützte E-Book-Formate
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Beste Ergebnisse**: `.epub` oder `.mobi` für die automatische Kapitelerkennung

<a id="output-and-process-formats"></a>
## Ausgabe- und Verarbeitungsformate
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Das Verarbeitungsformat kann in lib/conf.py geändert werden

## Verfügbare SML-Tags
- `[break]` — Stille (zufälliger Bereich **0.3–0.6 sec.**)
- `[pause]` — Stille (zufälliger Bereich **1.0–1.6 sec.**)
- `[pause:N]` — feste Pause (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — wechselt von der Standardstimme oder der in GUI/CLI gewählten Stimme zu dieser. `[voice:none]...[/voice]` — die eingebaute Stimme des Modells, falls es eine hat
- `[prompt]...[/prompt]` — der Text wird nicht vorgelesen, er ist der Prompt für ein Bild des Films und für seine Bewegung. `[prompt:N]...[/prompt]` — dasselbe, **N Sek.** lang auf dem Bildschirm
- `[emotion:sadness]...[/emotion]` – nur Zonos2 und Zonos3: Emotion für eine Passage (Freude, Traurigkeit, Ekel, Angst, Überraschung, Wut, Sonstiges, neutral; Zonos3 auch ruhig, verwirrt) oder eine Mischung wie `[emotion:sadness=0.7,neutral=0.3]`; andere Engines ignorieren dies

**Sehen Sie sich unser anderes Repo an, das dem automatischen Hinzufügen von SML in Ihrem E-Book gewidmet ist -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Bevor Sie ein Installations- oder Fehlerproblem melden, durchsuchen Sie sorgfältig den Tab mit offenen und geschlossenen Issues<br>
um sicherzustellen, dass Ihr Problem nicht bereits existiert.**

>[!NOTE]
**Dem EPUB-Format fehlt jegliche Standardstruktur, die festlegt, was ein Kapitel, ein Absatz, ein Vorwort usw. ist.<br>
Daher sollten Sie zunächst manuell jeglichen Text entfernen, den Sie nicht in Audio umwandeln möchten.**


<a id="instructions"></a>
### Anleitung
1. **Repo klonen**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **ebook2videobook installieren / ausführen**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Hinweis für MacOS-Benutzer: homebrew ist installiert, um fehlende Programme zu installieren.</i>
     
   - **Mac-Launcher**  
     Doppelklicken Sie auf `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     oder
     Doppelklick auf `ebook2videobook.cmd`

     <i>Hinweis für Windows-Nutzer: scoop wird installiert, um fehlende Programme ohne Administratorrechte zu installieren.</i>
   
1. **Web-App öffnen**: Klicken Sie auf die im Terminal angegebene URL, um auf die Web-App zuzugreifen und E-Books zu konvertieren. `http://localhost:7860/`
2. **Für einen öffentlichen Link**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (alle Betriebssysteme, nur einmal installiert und mit dem Python des Ordners python_env)

> [!IMPORTANT]
**Wenn das Skript gestoppt und erneut ausgeführt wird, müssen Sie Ihre Gradio-GUI-Oberfläche aktualisieren<br>
damit sich die Webseite mit dem neuen Verbindungs-Socket verbinden kann.**

<a id="pip-install"></a>
### Mit pip/pipx installieren
Eine andere Möglichkeit, ebook2videobook zu installieren und zu starten, ohne das Repository zu klonen: pip installiert den Befehl `ebook2videobook`<br>
(alle Betriebssysteme, jede Python-Version 3.8 oder höher). Das geklonte Repository mit den oben genannten Startskripten funktioniert weiterhin auf die gleiche Weise.

1. **Installieren Sie den Befehl** aus diesem Repository (noch nicht auf PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   oder mit UV
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   oder mit Kern
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Installieren/Ausführen von ebook2videobook**, mit denselben Optionen wie die Startskripte:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Wenn der Befehl nicht gefunden wird (der Skriptordner von pip befindet sich nicht in Ihrem PATH): `python -m ebook2videobook`

- Beim ersten Start wird ebook2videobook nach `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` unter Windows) kopiert und dort installiert<br>
  mit seinem Startskript, genau wie `./ebook2videobook.command` oder `ebook2videobook.cmd` es tun würden.
- Um einen anderen Ordner zu verwenden, legen Sie `E2V_HOME` vor dem ersten Start fest und behalten Sie diese Einstellung für die nächsten Starts bei<br>
  (d. h. `export E2V_HOME=/data/ebook2videobook` unter Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` und dann ein neues Terminal unter Windows).<br>
  Halten Sie den Pfad kurz: maximal 98 Zeichen unter Linux/MacOS, 179 Zeichen unter Windows, siehe [Common Issues](#common-issues).
- Bei diesem Ordner handelt es sich um einen normalen ebook2videobook-Ordner: `./ebook2videobook.command` (`./e2v.sh`) und `ebook2videobook.cmd` (`e2v.cmd`) funktionieren ebenfalls darin.
- Wenn sich in diesem Ordner bereits ein geklontes oder heruntergeladenes Ebook2Videobook befindet, wird es so gestartet, wie es ist, und pip ändert es niemals.
- Relative Pfade für `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` und `--output_dir`<br>
  werden aus dem Ordner gelesen, in dem Sie den Befehl eingeben.
- Du musst deine venv- oder conda-Umgebung nicht deaktivieren: ebook2videobook wird immer in seiner eigenen `python_env` ausgeführt.
- **Docker**: `ebook2videobook --script_mode build_docker` (optional mit `--docker_mode compose` oder `--docker_mode podman`)<br>
  erstellt das Image aus diesem Ordner. Führen Sie auch die Befehle `docker run` / `docker compose` aus, die es aus diesem Ordner ausgibt:<br>
  ihre `./ebooks`, `./audiobooks` … Mounts und die Compose-Dateien beziehen sich darauf. Das Image verwendet die gleichen Optionen,<br>
  mit Pfaden innerhalb des Containers (`/app/...`), siehe [Docker](#docker).
- **Update**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` oder `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Beim nächsten Start werden die App-Dateien aktualisiert und `python_env`, Modelle, Stimmen, Hörbücher und alles, was Sie dem Ordner hinzugefügt haben, beibehalten.
- **Deinstallieren**: `pip uninstall`, `pipx uninstall` oder `uv tool uninstall` entfernen allein nur den Befehl:<br>
  Der Ordner und seine Gigabytes an Modellen bleiben erhalten. Deinstallieren Sie zunächst ebook2videobook mit dem Befehl selbst:
  1. Verschiebe deine Hörbücher aus dem Unterordner `audiobooks` des Ordners: Alles im Ordner wird gelöscht.
  2. `ebook2videobook --uninstall`<br>
     Es führt das Deinstallationsprogramm des Ordners aus, das Sie um Bestätigung bittet und dann die Verknüpfungen und die von ihm installierten Programme entfernt<br>
     (aufgeführt in `.installed`) und den Ordnerinhalt und löscht dann den Ordner.
  3. Führen Sie den zuletzt ausgegebenen Befehl aus, um `ebook2videobook` selbst zu entfernen. Dies hängt davon ab, wie Sie es installiert haben:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` oder `pip uninstall ebook2videobook`.
  4. Wenn Sie Docker-Images erstellt haben: `docker rmi ebook2videobook:<tag>` und `docker volume rm e2v_venvs`<br>
     (mit Podman: `podman rmi localhost/ebook2videobook:<tag>` und `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Grundlagen
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (alle Betriebssysteme)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Pfad zu Ihrer E-Book-Datei
  - **[--voice]**: Pfad zur Datei für das Stimmenklonen (optional)
  - **[--language]**: Sprachcode in ISO-639-3 (d. h.: ita für Italienisch, eng für Englisch, deu für Deutsch...).<br>
    Die Standardsprache ist eng und --language ist optional für die in ./lib/lang.py festgelegte Standardsprache.<br>
    Die zweistelligen ISO-639-1-Codes werden ebenfalls unterstützt.


<a id="example-of-custom-model-zip-upload"></a>
###  Beispiel: Upload eines benutzerdefinierten Modells als Zip
  (muss eine .zip-Datei sein, die die obligatorischen Modelldateien enthält. Beispiel für XTTSv2: config.json, model.pth, vocab.json und ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Hinweis: Die ref.wav Ihres benutzerdefinierten Modells ist immer die für die Konvertierung ausgewählte Stimme</i>
     
- **<custom_model_path>**: Pfad zur Datei `model_name.zip`,
      die (je nach TTS-Engine) alle erforderlichen Dateien enthalten muss<br>
      (siehe ./lib/models.py).

<a id="storyboard"></a>
### Storyboard des Films
Vom E-Book zum Film: Ein LLM liest das ganze E-Book und schreibt
   1. **seine Dialoge**: wer jede Zeile spricht, und welche Wörter genau. Die Zeilen stehen dort, wo das E-Book Anführungszeichen oder Gedankenstriche hat, in jeder Sprache und auch in Übersetzungen; das Leseprogramm von [E2A-SML](https://github.com/DrewThomasson/E2A-SML) findet heraus, wer sie spricht.
      Alles andere ist Erzählung (Off-Stimme).
      Das LLM liest nicht jede Sprache gleich gut: Sie werden benachrichtigt, wenn es bei einem Drittel der Zeilen oder mehr niemanden findet. Es kann nicht erkennen, wann ein Name falsch ist, sehen Sie sich einige an.
   2. **seine Figuren**, je ein Blatt: Namen, Rolle, Geschlecht, Alter, Aussehen, Charakter, Stimme, und wer die Geschichte erzählt, falls es jemand tut.
      Es beginnt mit denen, die sprechen. Wer nie spricht, ist dabei, wenn das E-Book die Figur oft nennt oder mehr als einmal zeigt. Die Namen der anderen werden genannt, wenn die Liste fertig ist: Ein Bild kann sie trotzdem zeigen, ohne Blatt und ohne Porträt.
      Das Alter ist das, was das Buch nennt, sonst das wahrscheinlichste nach dem, was es erzählt: ein Junge in der Schule, die Mutter erwachsener Töchter. Stimme und Porträt werden danach gewählt: Korrigieren Sie es auf dem Blatt, wenn es falsch ist.
   3. **seinen Ablauf**: die Szenen, jede mit dem, was darin geschieht, ihrem Ort und wie er aussieht, der Zeit, der Stimmung, wer da ist und wie sie gespielt wird:
      wo jeder ist, was er tut. Ein langes Gespräch an einem Ort wird in Szenen von etwa 4 Minuten geteilt, der Film geht ohne Unterbrechung von einer zur nächsten.
      Sagen Sie, wie viele Minuten der Film dauert: Was die Geschichte am wenigsten braucht, wird weggelassen, andere Szenen werden gekürzt, wie es ein Produzent mit einem Roman macht.
      Was bleibt, steht in den Worten des E-Books, nichts wird umgeschrieben. Standardmäßig bleibt das ganze E-Book.
   4. **sein Drehbuch**: die Einstellungen jeder Szene, die bleibt: wer zu sehen ist, der Bildausschnitt und was wir sehen, während die Worte zu hören sind. Eine Einstellung dauert etwa 6 Sekunden, bis zu 10, außer ein Satz ist länger.
      Der Text wird dort geschnitten, wo eine Stimme, ein Satz oder ein Absatz endet, nie vom LLM. Wer spricht, kommt aus den Dialogen: Jede Einstellung hat höchstens eine sprechende Person und ihren eigenen Ton.

**Die Art des E-Books** sagt, wie es gelesen wird: die Liste neben **Storyboard** oder `--ebook_type`. Ein Handbuch hat keine Figuren, ein Roman hat keine Schritte zum Befolgen.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Ein Essay und ein technisches E-Book haben keine Dialoge, auch wenn sie jemanden zitieren. Sie können trotzdem mit ✚ eine Figur hinzufügen. Ihre Bilder zeigen nichts zum Lesen: Ein Bildmodell schreibt kein Wort, keine Zahl und keine Formel richtig.
Die Art gilt für das ganze E-Book, nicht für ein Kapitel: Seine Figuren und seine Orte sind überall dieselben. Die Liste behält Ihre Wahl für das nächste E-Book. Mit einer anderen Art wird das E-Book neu gelesen, nur was gesperrt ist, bleibt; in einem Essay oder einem technischen E-Book bleiben die früheren Figuren aus dem Film heraus, sie kommen mit einer Art zurück, die welche hat.
Ein Projekt aus der Zeit vor den Arten ist ein Roman, es wird nicht neu gelesen.

Dann bekommt, ohne das LLM, jede sprechende Figur **eine Stimme** aus `voices/` in ihrem Alter und Geschlecht, nur für ihre eigenen Worte: `said Alice` bleibt bei der Off-Stimme, die die Stimme des Hörbuchs hat.
Die Figur, die die Geschichte erzählt, und die Off-Stimme sind dieselbe Person: Sie bekommt eine in ihrem Alter und Geschlecht, wenn Sie keine angegeben haben.
Alle TTS-Engines funktionieren, die besten Ergebnisse liefern die, die eine Stimme klonen.

Dann zeichnet ein Bildmodell **seine Bilder**, auf diesem Rechner: eines von jeder Figur und jedem Ort, und daraus eines von jeder Einstellung, damit ein Gesicht, Kleidung und ein Raum von einer Einstellung zur nächsten gleich bleiben, so nah gesehen, wie es der Bildausschnitt sagt.
Das LLM schreibt auf Englisch, was das Bildmodell liest.

Zuletzt wird **der Film** zusammen mit dem Hörbuch erstellt, `<audiobook name>.movie.mp4` daneben: das Bild jeder Einstellung, während ihre Worte gelesen werden, mit langsamem Zoom oder Schwenk, der Ton, die Kapitel und die Untertitel, die auch in `<audiobook name>.movie.vtt` stehen.
Er braucht keine GPU.

Mit einer GPU ab 12 GB kann ein Videomodell **die Einstellungen in Bewegung setzen**, jede aus ihrem Bild: Die Figur, die man sprechen sieht, sagt ihre Worte, die Lippen passend zu ihrer Stimme, und ist still, während der Erzähler weiterspricht (`said Alice`), und die anderen Einstellungen bewegen sich so, wie es das LLM geschrieben hat: eine Geste, Blätter, Licht.

So wird es benutzt:
   - **Weboberfläche**: **Storyboard** ankreuzen und konvertieren. Nach der Vorschau der Kapitel liest das LLM – sofern aktiviert – den Dialog, die Charaktere, die Handlung und die Szenen vor: Dies dauert eine Weile. Es werden nur die Kapitel gelesen, die Sie behalten haben.
     Dann wird das Storyboard angezeigt, eine Seite für alles. **Oben** wird dargestellt, was im gesamten E-Book passiert. **Darunter** die Liste der Kapitel und daneben das Panel des ausgewählten Kapitels: seine Zusammenfassung, seine Optionen, seine Figuren, seine Szenen und deren Einstellungen.
     🡆 führt den nächsten Schritt aus und kehrt zum selben Panel zurück, das nun mehr enthält: die Einstellungen jeder Szene und die Stimmen, ein Bild von jeder Figur und jedem Ort, dann die Bilder und die Geräusche einer Szene als Beispiel. Der Text über 🡆 gibt an, welcher als Nächstes kommt.
     Das letzte 🡆 vervollständigt alles, was noch fehlt, dann das Hörbuch und den Film dazu. 🡄 führt zurück zur Startseite, deine Änderungen werden gespeichert.
     Sie können jederzeit alles korrigieren, 🡆 dann wird nur das erneut erstellt, was sich durch Ihre Korrektur ändert. Klicken Sie auf einen Titel im Bedienfeld, um den entsprechenden Abschnitt einzuklappen.
     Was Sie korrigiert haben, bleibt erhalten. Es gibt nichts anzukreuzen: Was in einer Liste mit 🔒 gekennzeichnet ist, bleibt erhalten. Das ⇄ unter dieser Liste ersetzt nur den Rest.
     Um eine Stimme, ein Bild oder ein Geräusch loszulassen, erzeugt das ⇄ daneben ein anderes. Eine Szene bleibt so, wie Sie sie korrigiert haben, bis Sie sie erneut korrigieren.
     Der englische Text eines Bildes oder eines Tons bleibt ebenfalls bestehen, bis sich die Person, der Ort oder die Szene, von der er handelt, ändert.
     Die Zusammenfassungen werden in der Sprache der Benutzeroberfläche dargestellt. Ein sehr kurzes Kapitel hat keine. Sie sind nur dazu da, Ihnen zu helfen: Der Film verwendet sie nicht, und die Befehlszeile erstellt sie nicht.
     Solange **Storyboard** angehakt ist, können Sie nur ein Ausgabeformat mit Video wählen: `mp4`, `mov` oder `webm`.
     - **Die Optionen des Films**. Die Listen neben **Storyboard** auf der Hauptseite gelten für den gesamten Film: die Art des E-Books, das LLM, das Bildmodell oder gar keine Bilder, der **Stil** der Bilder, die Größe des Films oder gar kein Film, seine Bewegung und sein Ton.
     Der Stil ist Kino, 3D-Animation, Zeichentrick, ein beliebiger anderer aus der Liste oder Ihre eigenen Worte auf Englisch. Automatisch: Das LLM wählt den, der zum Buch passt.
     Jedes Kapitel hat seinen eigenen Stil, seine eigene Bewegung und seinen eigenen Sound über seinem Panel, alles auf **Auto**: wie auf der Hauptseite angegeben, auch wenn Sie es später dort ändern. Wählen Sie einen anderen Stil aus, und nur dieses Kapitel wird ihn haben.
     Ein Kapitel mit Musik oder Hintergrundgeräuschen hat auch seinen eigenen Musikstil und seine eigenen Lautstärken, auch bei **Auto**: wie bei **Der ganze Film**. Wählen Sie sie aus oder geben Sie sie ein.
     Das LLM, das Bildmodell und die Größe sind für alle gleich: Das LLM liest das ganze E-Book, eine Figur wird von einem Modell gezeichnet, und ein Film hat eine Größe.
     - **Der ganze Film**, unter der Zusammenfassung: Klicken Sie darauf, um ihn zu öffnen. Geben Sie die **Länge des Films** ein und dann ✂: Jede Szene wird beibehalten (✔), gekürzt (✂) oder weggelassen (✖). Je nachdem, was die Geschichte ohne sie verliert, zählt immer die letzte Option.
     Dies ist ein Vorschlag: Ändern Sie ihn für jede beliebige Szene. Ihre Auswahl bleibt (🔒) bei einer anderen Länge erhalten, ✂ gleicht sie mit den anderen Szenen aus. **Auto** nimmt Ihre Auswahl zurück: Die Szene ist so lang, wie es die Länge des Films vorgibt.
     Die Länge ist eine Schätzung, 13 Buchstaben pro Sekunde und eine Sekunde Stille zwischen zwei Einstellungen: Eine langsame Stimme macht einen längeren Film.
     Es fallen ganze Sätze weg, nie ein Teil davon, und nichts wird an ihrer Stelle geschrieben: Lesen Sie, was von einer wichtigen Szene bleibt, ein kleines LLM kann etwas weglassen, wovon ein späterer Satz spricht.
     Was weggelassen wird, wird weder gelesen noch gezeichnet und ist nicht im Hörbuch, aber es bleibt in der Projektdatei: Nehmen Sie es wieder auf, wann Sie wollen, 🡆 macht dann nur, was fehlt.
     Um die Geschichte stattdessen mit anderen, weniger Worten zu erzählen, zuerst [summarize the ebook](#summarize-ebook) und dann die Zusammenfassung konvertieren.
     Es gibt auch die Erzählung, die vom Off-Sprecher gelesen wird oder nicht, und sobald es Sounds gibt, den Stil der Musik (**Automatisch**: Das LLM wählt den Stil aus, der zum Buch passt) und die Lautstärken.
     - **Figuren**: die Figuren, die in diesem Kapitel vorkommen. Eine Figur ist in jedem Kapitel dieselbe, und ein Ort ebenfalls: Eine Korrektur ändert sie überall.
     ✚ fügt eine Figur hinzu und 🗑 löscht eine. Ein erneutes Lesen kann sie wieder finden: Entfernen Sie stattdessen den Haken bei **Im Film**, um sie endgültig wegzulassen.
     ⇄ sucht erneut nach den Zeichen im gesamten E-Book. Es behält die von Ihnen korrigierten Zeichen bei, und sobald Sie mit 🡆 fortfahren, behält es sie alle (🔒): Von da an fügt ein erneutes Lesen oder das Lesen anderer Kapitel nur noch neue Zeichen hinzu.
     Sie können sie weiterhin korrigieren. Um eine neu lesen zu lassen, 🗑 und dann ⇄.
     Ziehen Sie **Ihr Bild einer Figur** auf ihr Blatt, und sie sieht im ganzen Film so aus: siehe **Ihre Bilder** weiter unten.
     Das Blatt enthält auch die Stimme: Hören Sie sich eine Hörprobe an, wählen Sie eine andere Stimme aus oder überlassen Sie es ⇄. In der Liste sind auch die Stimmen enthalten, die Sie auf der Hauptseite hochgeladen haben. Die Off-Stimme befindet sich über den Charakteren.
     - **Szenen**: die in diesem Kapitel. ⇄ Suchen Sie sie unter der Liste erneut.
     Der **Ort** einer Szene ist, wo sie spielt, wie die Kulisse eines Films. Alle Szenen mit demselben Ort teilen sein Aussehen und sein Bild: Eine Korrektur oder Ihr eigenes Bild davon ändert sie alle.
     Wählen Sie einen anderen Ort oder tippen Sie einen neuen ein, um nur diese Szene zu verlegen.
     **Wie sie gespielt wird** ist das, was Sie von den Schauspielern verlangen: Schreiben Sie es auf Ihre Weise, dann macht das ⇄ der Szene ihre Einstellungen daraus neu.
     Die Szene hat auch ihre eigene Musik und ihr eigenes Ambiente: den Text von jedem und einen Player. Deaktivieren Sie das Häkchen, um eine Szene ohne Musik und Ambiente zu erstellen, korrigieren Sie den Text und klicken Sie dann auf ⇄ oder ziehen Sie eine eigene Datei darauf.
     - **Das Drehbuch der Szene**, Einstellung für Einstellung: Klicken Sie auf eine Einstellung oder ihr Bild, um sie zu korrigieren. ✂ schneidet eine Szene oder eine Einstellung in zwei Teile, ⤒ fügt sie an die vorherige an, **Im Film** lässt eine Einstellung aus oder fügt sie wieder ein.
     Unter **Wer sagt es** überprüfen Sie den Dialog: Wählen Sie eine Person aus oder geben Sie einen neuen Namen ein, wodurch dieser Charakter hinzugefügt wird. Markieren Sie zuerst das Kästchen darunter, um allen Zeilen des alten Namens den neuen Namen zuzuweisen. **—** ist niemand: Die Off-Stimme spricht ihn.
     Ein Text des E-Books kann ein **Prompt** statt einer gesprochenen Zeile sein: Wählen Sie 🎬 **Prompt** als Stimme seiner Einstellung. Sein Text ist dann das, was das Bild zeigt, und wie es sich bewegt, so viele Sekunden, wie Sie wählen, und niemand liest ihn vor.
     Im E-Book selbst oder in seinen Kapiteln in der Oberfläche bewirkt `[prompt]...[/prompt]` um einen Text dasselbe, auch um einen, den Sie hinzufügen: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     Das LLM übersetzt ihn nur ins Englische.
     Die Schaltfläche 🎬 einer Szene wendet dies auf die gesamte Erzählung an, und wenn Sie **Die Off-Stimme liest die Erzählung vor** in **Der gesamte Film** deaktivieren, wird sie in der gesamten Erzählung ausgelassen: Es sind nur die Charaktere zu hören.
     Das Hörbuch hat dieselben Pausen, die Untertitel haben dort nichts.
     - **Die Bilder** sind dort, wo sie hingehören: auf dem Blatt der Figur, des Ortes oder der Einstellung. Die Charaktere und die Orte werden für jeden Stil, den ein Kapitel hat, erneut gezeichnet.
     Eine Figur oder ein Ort hat ein Bild für jeden Stil, in dem man sie sieht, mit demselben Aussehen und denselben Worten. Ihre eigenen Bilder bleiben in jedem Stil, wie sie sind.
     Korrigieren Sie den englischen Text oder das Licht der Szene, und ⇄ neben dem Text zeichnet dieses Bild erneut. 🖼 oben auf dem Panel erzeugt alle Bilder und Geräusche, die in diesem Kapitel fehlen.
     Legen Sie ein eigenes Bild auf das angezeigte Bild, um es zu ersetzen. Um eine gezeichnete Karte zu behalten, egal was Sie später korrigieren, laden Sie sie herunter und legen Sie sie wieder ab: Dann gehört sie Ihnen.
     - **Die Bewegung** des Films ist langsames Zoomen, wer spricht oder jede Einstellung. Jede Einstellung hat dann ihre eigene: **automatisch** (eine Rede von jemandem, der aus einer ausreichend nahen Perspektive gesehen wird, spricht, der Rest bewegt sich oder nicht, wie in der Liste angegeben), spricht, bewegt sich oder nur langsames Zoomen, und was sich bewegt, auf Englisch.
     Wenn der Film fertig ist, hat ✎ beides für die Einstellung des Satzes: ✔ behält es, ⇄ macht diese Einstellung neu.
     ✔ ohne Änderung ergibt eine andere Aufnahme.
     - **Dateien**: Unter der Liste der Kapitel lädt ↧ das Projekt herunter, 🡅 führt einen Schritt zurück aus und 📜 lädt das Skript des gesamten Films herunter, um es zu lesen oder auszudrucken, in [Fountain](https://fountain.io), dem Textformat der Programme für Skripte.
     - **Der Film** wird über dem Hörbuch abgespielt, ↧ gibt beides wieder. Um einen Satz zu korrigieren, stoppen Sie den Film an dieser Stelle, ✎ und dann ⇄: Das Hörbuch und der Film werden erneut erstellt, nur das Bild dieses Satzes wird erneut animiert.
     Alles ist so, wie es für das ganze Kapitel war: seine Stimmen, die Einstellungen der TTS-Engine bei seiner Konvertierung, was auch immer die Hauptseite jetzt hat, und sein Stil.
     Das Bild wird nicht neu gezeichnet.
   - **Modus ohne Oberfläche**: Dieselben Blätter stehen in einer Projektdatei, `<ebook name>.story.json`
     Die Option `--story` braucht ein `--output_format` mit Video: `mp4` (Standard), `mov` oder `webm`.
     1. Schreiben, wer jede Zeile spricht, und dort anhalten:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Korrigieren Sie in `"dialogue"` den `"speaker"` einer Zeile: eine Figur, ein neuer Name, `"?"` für jemanden ohne Namen, oder leer für den Erzähler. Fügen Sie `"locked": true` hinzu, damit sie bleibt, wenn das E-Book neu gelesen wird.
        Lassen Sie ihr `"chapter"` und ihre `"spans"` stehen, sie sagen, wo sie im Text ist. Sobald es Szenen gibt, ändert eine in einer Einstellung korrigierte Person auch die Zeile, und umgekehrt.
        Dann die Figuren schreiben:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Bearbeiten Sie die Datei: `"locked": true` behält eine Figur, wie sie ist, `"keep": false` lässt sie weg, `"narrator": true` ist die, die die Geschichte erzählt (keine: eine Off-Stimme).
        Nur `"name"` ist erforderlich, Sie können die Datei also auch vor dem ersten Lauf selbst schreiben.
     3. Die Szenen schreiben und was der Film von ihnen hat, und dort anhalten. `--movie_length` ist, wie viele Minuten er etwa dauert, `0` oder nichts das ganze E-Book:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Jede Szene hat ihre `"outline"`: `keep`, `shorten` oder `leave_out`, und ihr `"weight"`, was die Geschichte ohne sie verliert: `main`, `useful` oder `extra`.
        Eine andere Länge macht den Ablauf neu, dieselbe lässt ihn so, wie Sie ihn korrigiert haben.
        `"outline_locked": true` behält Ihre Wahl, egal wie lang der Film ist. In einer zu kürzenden Szene lässt `"keep": false` eine Einstellung weg. Ohne eine solche wählt das LLM sie aus.
        `"movie_length"` in der Datei ist dasselbe wie die Option.
     4. Die Einstellungen schreiben und dort anhalten. Ein schon gelesener Text wird nicht neu gelesen. Das Drehbuch wird auch zum Lesen geschrieben, neben die Projektdatei: `<ebook name>.fountain`.
        Eine Korrektur gehört in die Projektdatei, nicht dorthin:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Bearbeiten Sie die Szenen: `"locked": true` behält eine, wie sie ist. Der Text einer Einstellung steht in ihren `"sentences"`, einer pro Zeile: Verschieben Sie eine Zeile in die Einstellung davor oder danach, um zu ändern, wo sie beginnt, kopieren Sie eine Einstellung und teilen Sie ihre Zeilen auf, um sie in zwei zu schneiden.
        `"kind"` ist `narration`, `speech`, `thought` oder `prompt`, `"speaker"` eine Figur oder `"?"` für jemand anderen, `"spoken"` nur die Worte, die diese Figur sagt, ohne das `said Alice` des Erzählers (leer: der ganze Text).
        Niemand liest einen `prompt` vor, sein Text ist das, was das Bild zeigt, für seine `"seconds"` (1 bis 60, ohne sie 4 bis 8 je nach Länge des Textes).
     6. Die Stimmen wählen und dort anhalten:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Bearbeiten Sie die `"voices"`: `"file"` ist eine Stimme aus `voices/` (`eng/child/female/DaisyStudious.wav`), eine Audiodatei neben der Projektdatei oder der Pfad einer beliebigen anderen, bereinigt wie die von `--voice`.
        Leer: gelesen von der Off-Stimme, dem Eintrag mit dem Namen `""`. `"locked": true` behält sie, wenn sich Alter oder Geschlecht der Figur ändert.
        `"narrate_speeches": false` lässt weg, was die Off-Stimme innerhalb einer Rede sagt (`said Alice`): Dort sind nur die Worte der Figuren zu hören.
        `"narrate": false` lässt die ganze Erzählung weg.
     8. Die Figuren und die Orte zeichnen (`--story_step looks`), dann die Einstellungen (`--story_step images`). `--image_style` wählt den Stil:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` gibt einigen Kapiteln etwas anderes: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Die Nummern sind die `"chapter"` der Szenen, die Werte die von `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` und `--ambience_volume`.
        Was dort nicht steht, ist wie beim Film.
        Eine Figur oder ein Ort hat ihr Bild in diesen Stilen in ihrem `"styled"`.
     9. Die Bilder liegen neben der Projektdatei, in `<ebook name>.story_pictures/`. Jede Figur, jeder Ort und jede Einstellung hat ihr `"picture"`:
        `"text"` ist, was das Bildmodell davon liest (der Stil, das Aussehen, der Ort und das `"light"` der Szene kommen bei einer Einstellung dazu), `"seed"` eine andere Zahl für ein anderes Bild, `"file"` kann ein eigenes Bild sein, `"locked": true` behält das vorhandene.
        Nur was eine Korrektur ändert, wird neu gezeichnet: ein neues Aussehen von Alice und die Einstellungen, in denen man sie sieht.
        Um Ihr Bild einer Figur oder eines Ortes schon vorher anzugeben, reicht ein Pfad: `"picture": "alice.jpg"`, neben der Projektdatei.
     10. Starten Sie es ohne `--story_step` noch einmal, für das Hörbuch und seinen Film, oder für alle Schritte auf einmal. `--movie_size` ist `480p`, `720p`, `1080p` oder `none` für das Hörbuch allein, `--image_model none` lässt die Bilder weg und damit auch den Film:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` setzt die Einstellungen in Bewegung, in denen man eine Figur sprechen sieht, `all` auch die anderen. Jede Einstellung hat ihre `"motion"`:
         `"mode"` ist `auto`, `speaks`, `moves` oder `still`, `"text"` was sich bewegt, auf Englisch (leer: das LLM schreibt es), `"seed"` eine andere Zahl für eine andere Aufnahme.
         Mit `all` liefert `--motion_model ltx` die Aufnahmen, in denen niemand mit einem größeren Modell spricht, siehe **Bewegung** unten.
         Geben Sie sie auch `--story_step images` mit, um diese Texte vor dem Film zu lesen und zu korrigieren. Nur was sich geändert hat, wird neu gemacht:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` legt Musik unter die Stimmen, `ambience` die Geräusche des Ortes, `all` beides. Geben Sie sie `--story_step sounds` mit, um sie zu schreiben und zu erstellen, und dort anzuhalten.
         Jede Szene hat ihre `"music"` und ihre `"ambience"`: `"text"` ist, was das Klangmodell liest, auf Englisch, `"seed"` eine andere Zahl für eine andere Fassung, `"file"` kann eine eigene Datei sein, `"on": false` oder einfach `"music": false` lässt sie weg.
         `"music_style"`, `"music_volume"` und `"ambience_volume"` (Prozent) gelten für den ganzen Film, wie `--music_style`, `--music_volume` und `--ambience_volume`, `"chapter_options"` gibt einem Kapitel andere: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     Die Benutzeroberfläche verwendet dieselbe Datei (🡅 und ↧ unter der Liste der Kapitel) oder eine ZIP-Datei davon mit ihren Bildern und Sounds, die ↧ bereitstellt, sobald sie welche enthält.
   - **LLM**: wird bei der ersten Benutzung heruntergeladen (2,7 GB für das kleinste) und von llama.cpp auf Ihrer GPU ausgeführt, oder langsam auf der CPU. `--llm_model` wählt ein anderes, auch jede `.gguf`-Datei.
     Auf einem Mac mit Intel-CPU gibt es für llama.cpp kein Paket: Es wird beim ersten Mal kompiliert, 5 bis 30 Minuten, mit dem `cmake`, das e2v installiert, und dem Compiler von macOS (`xcode-select --install`).
     Ein LLM ist auf diesen Rechnern langsam, vor allem mit 8 GB RAM: Ein anderer Computer kann als Server dienen, siehe unten.
   - **Ihre Bilder** von Figuren und Orten, JPEG, PNG oder WebP: Das LLM sieht sich jedes an und schreibt, was es sieht, und diese Worte, nicht die des Blattes, stehen im Prompt jeder Einstellung mit dieser Figur oder diesem Ort.
     Sie können sie im Blatt der Person oder des Ortes korrigieren. `flux2-klein` greift auch auf das Bild selbst zurück: gleiches Gesicht, gleiche Kleidung.
     `dreamshaper-lcm` übernimmt das Gesicht und die Haare aus Ihrem Bild einer Figur und hat für die Kleidung und die Orte nur die Worte.
     Am besten funktioniert ein einzelnes Gesicht, das in die Kamera schaut, nicht zu weit weg. Zum Sehen braucht das LLM eine weitere Datei, die beim ersten Mal heruntergeladen wird (0,7 GB für das kleinste). Eine eigene `.gguf`-Datei braucht ihre `mmproj`-Datei daneben, Ihr eigener Server ein Modell, das Bilder liest: Ohne das werden die Worte des Blattes benutzt, und Sie werden benachrichtigt.
   - **Ihr eigener LLM-Server** (Ollama, LM Studio, vLLM, eine Cloud-API...): `--llm_url`, auch für die Weboberfläche. Der Text des E-Books und Ihre Bilder von Figuren und Orten werden an diesen Server geschickt.
     Benutzt wird sein erstes Modell, `--llm_model` wählt ein anderes. Ein API-Schlüssel gehört nur in die Umgebung, nie auf die Befehlszeile oder in die Oberfläche: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Bildmodell**: `--image_model`, bei der ersten Benutzung heruntergeladen. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) für eine GPU ab 12 GB behält die Gesichter, die Kleidung und die Orte bei.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) für eine kleinere GPU oder eine CPU ist einfacher.
     Es behält das Gesicht und die Haare jeder Figur bei, aus dem Porträt, das es gezeichnet hat, oder aus Ihrem Bild, mit [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2,6 GB zusätzlich): Zeichnen Sie ein Porträt neu, bis es Ihnen gefällt, alle Einstellungen richten sich danach.
     Die Kleidung und die Orte folgen nur dem beschriebenen Aussehen, ebenso zwei Personen aus der Ferne und drei oder mehr in einer Einstellung: Ihre Gesichter würden vermischt.
     Ein Lachen oder ein Schrei ist mit einem beibehaltenen Gesicht schwächer. Auf einer CPU mit 4 Kernen dauert ein Bild damit etwa 30 Sekunden und mit `flux2-klein` 1,5 bis 4 Minuten: Nehmen Sie für einen ganzen Roman eine GPU.
   - **Film**: `--movie_size`, standardmäßig 720p. Auf einer CPU mit 4 Kernen ist er etwa 6-mal so schnell erstellt, wie er dauert, `1080p` halb so schnell. Eine Stunde hat etwa 0,5 GB, und noch einmal so viel im Ordner der Konvertierung, um einen Satz zu korrigieren, ohne alles neu zu machen.
     Ein einfarbiger Rand um ein Gemälde wird abgeschnitten. Die Bilder sind etwa 1024 Pixel breit: `1080p` ergibt einen flüssigeren Film, keinen schärferen. Einstellungen einer Szene, die kürzer als 2 Sekunden sind, teilen sich ein Bild.
   - **Bewegung**: `--movie_motion`, standardmäßig keine. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB Download) für die sprechenden Figuren, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) für die anderen Einstellungen, auf einer GPU ab 12 GB und mit 32 GB RAM: Sie lesen die Stimmen und die Texte mit einem Modell von 18 GB, das auf die Festplatte ausweicht, wenn der Speicher knapp ist.
     Auf einer CPU funktioniert es, braucht aber etwa eine Stunde pro Sekunde Film.
     `--motion_model ltx` übergibt diese anderen Aufnahmen an [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), ein viel größeres Modell, für eine GPU mit 16 GB oder mehr: Was nicht darauf passt, wartet im RAM, bis zu 32 GB davon, und wird bei weniger Speicher erneut von der Festplatte gelesen.
     Akzeptieren Sie zunächst die Bedingungen auf der entsprechenden Seite mit Ihrem Hugging-Face-Konto und weisen Sie `HF_TOKEN` ein Token dieses Kontos zu. Die Lizenz ist bei einem Jahresumsatz von unter 10 Millionen US-Dollar kostenlos.
     Die Clips haben eine Auflösung von 1024 x 576, die Größe der Bilder, und eine Länge von bis zu 19 Sekunden. Die sprechenden Figuren bleiben bei Kandinsky S2V Lite, dem einzigen, der seine Lippen zu seiner Stimme bewegt.
     Die Clips von Kandinsky haben eine Auflösung von 864 x 480. Alle werden für `720p` und `1080p` vergrößert und bleiben in `<ebook name>.story_pictures/`: Eine unterbrochene Konvertierung wird von dort aus fortgesetzt. Die ZIP-Datei der Benutzeroberfläche lässt sie aus.
     Eine gesprochene Zeile dauert für das Modell mindestens 4,7 Sekunden, selbst ein einzelnes Wort. Eine Einstellung, die nicht gemacht werden kann, behält ihren langsamen Zoom, der Film hält dafür nie an.
     Es spricht am besten mit einer Person im Bild: Bei zweien kann auch die andere die Lippen bewegen, wählen Sie `still` oder `moves` für diese Einstellung.
   - **Ton**: `--movie_sound`, standardmäßig keiner. Die Musik kommt vom Modell der Zwischenspiele (`--interlude_model`), nach der Stimmung der Szene: Die Szenen eines Kapitels mit derselben Stimmung teilen sich eine.
     Die Atmosphäre kommt von [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB Download), nach ihrem Ort und ihrer Zeit. Beide werden leiser, bevor jemand spricht, und danach wieder lauter, und machen einem Zwischenspiel Platz.
     In einer langen Szene pausiert die Musik ab und zu. Rechnen Sie auf einer CPU mit 4 Kernen mit etwa 2 Minuten für jede, dieselbe wird nur einmal gemacht.
     Nur der Film hat sie, das Hörbuch bleibt, wie es ist. Sie liegen in `<ebook name>.story_sounds/`. Ein Ton, der nicht gemacht werden kann, wird weggelassen, der Film hält dafür nie an.

### Für eine detaillierte Anleitung mit einer Liste aller zu verwendenden Parameter
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (alle Betriebssysteme)
     ```bash
     ebook2videobook --help
     ```
   - **Oder für alle Betriebssysteme**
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

HINWEIS: Um im gradio/gui-Modus eine laufende Konvertierung abzubrechen, klicken Sie einfach auf das [X] der E-Book-Upload-Komponente.
TIPP: Wenn etwas mehr Pause nötig ist, fügen Sie '[pause:3]' für 3 Sek. usw. hinzu.

<a id="docker"></a>
### Docker
1. **Das Repository klonen**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Baue den Container**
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
4. **Führen Sie den Container aus:**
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
- HINWEIS: MPS wird in Docker nicht bereitgestellt, daher muss die CPU verwendet werden
- HINWEIS: Das genannte Volume `e2v_venvs` bewahrt die TTS-Engines in ihrer eigenen virtuellen Umgebung auf (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS usw.)
  über Containerläufe hinweg, so dass sie nicht jedes Mal neu installiert werden. So setzen Sie sie zurück: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Werkzeuge
Eigenständige Tools, die mit e2as eigenem Python ausgeführt werden (`python_env`, erstellt durch den ersten Start von e2v).

<a id="preload-models"></a>
### Vorlademodelle für Offline-Installationen: `tools/preload_models.py`
Lädt jedes Modell herunter, das e2v verwendet (TTS-Engines und ihre Feinabstimmungen, Stimmkonvertierung, stanza, pyannote, demucs,
Stimmisolierung, Musik-Zwischenspiele, das LLM, das Bildmodell und die Videomodelle des Storyboards, argos-translate-Pakete, tesseract-Daten, jieba und die Stimmen) in einen Ordner, der
genau wie `./models` aufgebaut ist, z. B. auf einem USB-Stick. Kopieren Sie diesen Ordner auf dem Offline-Rechner in `./models` von e2v
und den daneben geschriebenen Ordner `voices` in `./voices` von e2v.
Jeder abgeschlossene Job wird in `<models_dir>/.e2a_downloads.json` erfasst: Ein erneuter Lauf überspringt Erledigtes und startet
Abgebrochenes (Strg-C, Absturz, abgezogener Stick) nach dem Entfernen seiner Teildateien neu.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` listet die Jobs und ihren Status (erledigt, unterbrochen, offen) auf, ohne etwas herunterzuladen.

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
### E-Books aus e2v übersetzen: `tools/translate_ebook.sh`/`tools/translate_ebook.cmd`
Übersetzt EPUB/AZW3-Dateien, einen ganzen Ordner (`-r` für seine Unterordner) oder eine Liste von Pfaden (`@list.txt`)
in übersetzte E-Books, offline, mit dem calibre-Plugin Argos Translate aus
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Unabhängig von der Hörbuchkonvertierung: Es schreibt nur E-Books.
Es benötigt calibre (von e2v bereits benötigt) und läuft mit dem `python_env` und den argos-translate-Paketen von e2v:
ein Sprachpaar, das e2v bereits verwendet, wird nicht erneut heruntergeladen, ein fehlendes wird bei der ersten Verwendung heruntergeladen.
Das Plugin wird bei der ersten Verwendung in das e2v-eigene calibre-Profil (`./run`) installiert, Ihr calibre bleibt unberührt.
`--to fra,ara,spa` übersetzt in mehrere Sprachen gleichzeitig, ein E-Book pro Sprache und `--to all` in jede
Sprache, die von der Quelle aus erreichbar ist (`--from`, sonst die eigene Sprache jedes Buches; nur installierte mit `--no_download`).
`--list --from eng` listet die Sprachen auf, in die aus dem Englischen übersetzt wird (installiert, herunterladbar oder über Englisch für
eine andere Quelle).
Andere Formate, die `ebook-convert` von calibre liest (PDF, DOCX, MOBI, TXT, ...), werden einmal in EPUB konvertiert, vor der
ersten Sprache, und als EPUB übersetzt: `--from` ist nötig, wenn sie keine Sprache angeben, wie es bei PDF und TXT oft der Fall ist.
Ohne `-o` oder `--output_dir` wird jede Übersetzung neben ihrem Buch als `<name>.<lang>.<ext>` gespeichert,
und ein Buch, dessen Übersetzung bereits vorhanden ist, wird übersprungen (`--overwrite`, um es erneut zu übersetzen).
Die Startskripte im Ordner `tools/` führen `tools/translate_ebook/translate_ebook.py` mit `python_env` aus, nichts zu aktivieren,
aus einem beliebigen Ordner (relative Pfade werden vom Startort übernommen):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Oder direkt mit dem Python aus `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Mit einem anderen Python gestartet,
     startet sich das Skript mit dem von `python_env` neu.
   - **Docker**: innerhalb des e2v-Containers ausführen, z.B. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     mit Pfaden vom Container aus gesehen.
   - **Geschwindigkeit**: argostranslate läuft auf eigenen Standardeinstellungen (CTranslate2 wählt die Threads und den schnellsten Berechnungstyp aus,
     int8 auf der CPU), nicht mit dem einen Thread in float32 von e2v. Setzen Sie `ARGOS_INTRA_THREADS` oder `ARGOS_COMPUTE_TYPE`, um sie zu überschreiben.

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
### Fasse ein E-Book aus e2v zusammen: `tools/summarize_ebook/summarize_ebook.py`
Verfasst ein kurzes E-Book aus einem langen: Was im gesamten Buch und dann in jedem seiner Kapitel passiert, in wenigen Sätzen zusammengefasst.
Gib dieses kurze E-Book an e2v weiter, damit es vorgelesen wird oder um daraus mit dem [storyboard](#storyboard) einen kurzen Film zu machen.
Es liest jedes Format, das e2v liest, und das LLM ist das des Storyboards: Es wird bei der ersten Verwendung auf diesem Computer oder auf Ihrem eigenen Server mit `--llm_url` heruntergeladen.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/summarize_ebook/summarize_ebook.py '/path/to/book.epub'
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\summarize_ebook\summarize_ebook.py "C:\path\to\book.epub"
     ```
   - Die Zusammenfassung ist `<ebook name>.summary.epub`, neben dem E-Book. `-o` gibt einen anderen Namen an, `.txt` für einen einfachen Text.
   - `--sentences` ist die Länge: Standardmäßig höchstens 6 Sätze pro Kapitel, bis zu 30.
   - `--to fra` erzählt es in einer anderen Sprache als der des E-Books. Die Titel der Kapitel bleiben unverändert.
   - `--language` wird für eine PDF-, TXT-, DOCX-Datei usw. benötigt, in der die Sprache nicht angegeben ist.
   - `--list_chapters` druckt die Kapitel, `--chapters 3-14` druckt nur diese: ohne Vorwort oder Inhaltsverzeichnis.
   - Kapitel mit weniger als 600 Buchstaben, Titelseiten oder Widmungen werden ausgelassen, ebenso wie die Lizenz von Project Gutenberg.
   - Unterbrochen: Der gleiche Befehl wird an der Stelle fortgesetzt, an der er unterbrochen wurde.
   - **Geschwindigkeit**: Auf 4 CPU-Kernen mit dem kleinsten LLM dauerte ein Roman mit 26.000 Wörtern (12 Kapiteln) 20 Minuten. Eine GPU ist viel schneller, und ein größeres LLM macht weniger Fehler: Das kleinste verwechselt manchmal, wer was tut.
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
### Überprüfen Sie ein Hörbuch auf Halluzinationen: `tools/check_audiobook_hallucinations.py`
Listet die Sätze eines fertigen e2v-Hörbuchs auf, die ihren Text nicht wiedergeben: Gebrabbel, ein Wort oder eine Phrase, die zweimal gesprochen werden
oder übersprungen wird, vor oder nach dem Text murmelt, ein Satz viel zu lang oder zu kurz für seinen Text ist (XTTS und die anderen
Autoregressive Engines tun dies ab und zu). Nur Bericht: Das Hörbuch wird nicht geändert. Sie entscheiden, was Sie erneut durchführen möchten.
Es liest die `.vtt` e2v-Schreibvorgänge neben jedem Hörbuch (ein Cue pro Satz) und transkribiert jeden Satz mit
`facebook/mms-1b-all` (1.162 Sprachen, ca. 4 GB, bei der ersten Verwendung in `./models/tts` heruntergeladen) und vergleicht die
Buchstaben beider Texte, romanisiert, sodass jede Schrift funktioniert. Die Grenzen ergeben sich aus dem Buch selbst (den Medianwerten aller seiner
Sätzen), Namen oder ein schwieriger Text erhöhen sie für das gesamte Buch, während eine Halluzination auffällt.
Sätze mit weniger als 10 Buchstaben und solche, die noch Ziffern enthalten, werden nur auf ihre Länge überprüft, ebenso wie eine Sprache, die MMS nicht kennt.
Ein fehlendes Wort mit 5 Buchstaben oder mehr wird erkannt (alle 19 XTTS-Sätze, die mit einem ausgelassenen Wort vorgelesen werden), einmal innerhalb eines kurzen Zeitfensters
des Audiosignals um es herum bestätigt, dass es nicht vorhanden ist: Der Erkennungsdienst lässt ein Wort am Anfang oder am Ende eines langen Satzes aus.
die es selbst hört. Ein fehlendes Wort mit 3 oder 4 Buchstaben ist meistens nicht der Fall: Der Erkennungsdienst lässt auch bei guter Audioqualität kurze Wörter aus.
Jeder markierte Satz wird sofort nach seiner Entdeckung ausgegeben, und alle Sätze werden am Ende noch einmal in einer Tabelle nach ihrem Block und
Satznummern, wie sie von e2v nummeriert werden (ab 0). Jeder Satz mit seinem Problem, seinem Text, dem, was stattdessen gehört wurde, und
Seine Maße werden in `<audiobook>.hallucinations.json` gespeichert. Während der Ausführung wird ein Satz anhand der vorhergehenden Sätze beurteilt.
Es, die Tabelle für das gesamte Buch: Ein früh gedruckter Satz kann am Ende gelöscht werden, das steht in der Zeile unter der Tabelle. Die Zahlen stammen aus dem `.vtt` (e2v benennt jedes Cue `block <n> sentence <n>`); in einem zuvor erstellten Hörbuch
Die Blöcke werden von ihren Kapiteln aus gezählt, nachdem ein Block von der Umwandlung ausgenommen wurde.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Ein Ordner überprüft jedes Hörbuch darin, das sein `.vtt` hat (alle Teile eines geteilten Hörbuchs).
   - `--language` wird für ein übersetztes Buch benötigt: Sein Sprach-Tag gibt die Sprache des E-Books an.
   - **Gerät**: `--device` nimmt die Namen von e2v an, `cpu`, `cuda`, `rocm`, `xpu`, `mps` oder `jetson` (Halbgenauigkeit auf
     die GPUs, aber MPS). Standardmäßig ist es das Gerät, für das e2v installiert wurde, und die CPU, wenn dieses Gerät nicht verwendet werden kann.
   - **Geschwindigkeit**: 7,6 Minuten Audio dauerten 2,3 bis 5,4 Minuten auf 4 CPU-Kernen. Für ein ganzes Buch ist eine GPU die beste Lösung.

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
### Ein Kapitel des Storyboards in ein Video verwandeln: `tools/chapter2video/chapter2video.py` (Prototyp)
Macht den Film eines Kapitels des [storyboard](#storyboard), ohne das ganze E-Book zu konvertieren, um Stimmen und Bilder daran auszuprobieren: eine Stimme pro Figur, ein Bild pro Einstellung mit langsamem Zoom oder Schwenk, abschaltbare Untertitel.
Es liest `<ebook name>.story.json`, korrigiert oder nicht: Wer spricht, die Einstellungen und was sie zeigen, kommt von dort.
Modelle und Pakete werden bei der ersten Benutzung heruntergeladen.
   1. Jede Figur, die spricht, hat die Stimme, die im Storyboard (`--story_step voices` oder in der Benutzeroberfläche) für sie ausgewählt wurde. Andernfalls erhält sie eine von `voices/`, die ihrem Alter und Geschlecht entspricht. Für die gesprochenen Wörter gilt nur: „sagte Anna“ bleibt in der Stimme des Erzählers. e2v spricht das Kapitel mit der Engine von `--tts_engine` (nur mit XTTS getestet). Die Optionen, die dieses Tool nicht kennt (`--speed`, `--temperature` ...), werden ihm mitgeteilt.
   2. Die Aufnahmen enthalten die Bilder des Storyboards (`--story_step images` oder der Benutzeroberfläche). Die fehlenden Bilder werden auf die gleiche Weise neben dem Storyboard mit dem LLM (`--llm_model`, `--llm_url`) und dem Bildmodell (`--image_model`) von e2v gezeichnet.
   3. Es wird so zusammengesetzt wie der Film eines ganzen E-Books, jedes Bild wechselt, wenn seine Einstellung beginnt.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - In einem Zug: Bekommt es ein E-Book statt des Storyboards, lässt es e2v zuerst das Storyboard schreiben (das ganze E-Book wird gelesen).
   - Um eine sprechende Person, eine Einstellung oder ein Aussehen zu korrigieren, bearbeiten Sie das Storyboard in der Weboberfläche oder von Hand, auch das, was das Bildmodell liest (`"picture"`).
     Die Stimmen stehen in `voices.json`, im Arbeitsordner (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` schreibt beides und hält an. Starten Sie denselben Befehl noch einmal, und nur was auf eine Korrektur folgt, wird neu gemacht.
   - Ein korrigiertes Bild wird allein neu gezeichnet. Bei einer korrigierten Stimme, sprechenden Person oder einem korrigierten Satz wird das ganze Kapitel neu gesprochen.
   - Eine Stimme oder ein englischer Text, den Sie korrigiert haben, bleibt, bis sich das Blatt oder die Einstellung, aus der er stammt, im Storyboard ändert.
   - Eine Figur mit `"keep": false` wird weder gezeichnet noch bekommt sie eine Stimme. Jemand, den das Storyboard nicht benennt (`?`), wird vom Erzähler gelesen.
   - Einstellungen, die kürzer als `--min_shot` Sekunden sind, teilen das Bild ihrer Nachbarn in der Szene.
   - **Geschwindigkeit**: Auf 4 CPU-Kernen brauchte ein Kapitel mit 110 Wörtern (ein Video von 1 Minute) 8 Minuten für das Storyboard, 2 bis 3 für die englischen Texte, 5 für die Stimmen (XTTS) und 20 bis 30 Sekunden pro Bild mit `dreamshaper-lcm`; `flux2-klein` braucht 1,5 bis 4 Minuten für jedes.
     Für ein echtes Kapitel ist eine GPU der richtige Weg.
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
## Geklonte Stimmen
Sie können jedes Sprachaudio in jedem der unterstützten Audioformate hochladen. Die ideale Dauer beträgt etwa 1 bis 5 Minuten.
Es spielt keine Rolle, ob die Aufnahme einen lauten Hintergrund hat oder Musik darüber abgespielt wird — E2V wird die Stimme für Sie aufräumen.
Der Hintergrund wird standardmäßig von demucs (htdemucs) oder vom [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator) entfernt.
auf audio.cpp mit `default_voice_separation_engine = 'voice_isolator'` in `lib/conf.py` (demucs übernimmt, wenn es nicht ausgeführt werden kann).

Die eingebaute Liste der geklonten Stimmen ist hauptsächlich auf Englisch. Wenn Sie Stimmen in anderen Sprachen benötigen, um offiziell
der Liste hinzugefügt, kontaktieren Sie uns bitte und wir werden sie nach der Überprüfung hinzufügen.

<a id="fine-tuned-tts-models"></a>
## Feinabgestimmte (fine-tuned) TTS-Modelle
<a id="fine-tune-your-own-tts-model"></a>
#### Feinabstimmung Ihres eigenen TTS-Modells

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Trainingsdaten entrauschen

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Sammlung feinabgestimmter TTS-Modelle

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Für ein benutzerdefiniertes XTTSv2-Modell ist ein Referenz-Audioclip der Stimme zwingend erforderlich:

## Ihre eigene Ebook2Videobook-Anpassung
Es steht Ihnen frei, libs/conf.py zu ändern, um die gewünschten Einstellungen hinzuzufügen oder zu entfernen. Falls Sie dies vorhaben, erstellen Sie einfach
eine Kopie der ursprünglichen conf.py, damit Sie bei jedem ebook2videobook-Update Ihre geänderte conf.py sichern und
die Originaldatei wiederherstellen können. Sie müssen denselben Vorgang für models.py einplanen. Wenn Sie Ihr eigenes benutzerdefiniertes Modell
zu einem offiziellen, feinabgestimmten ebook2videobook-Modell machen möchten, kontaktieren Sie uns bitte, und wir fügen es der Preset-Liste hinzu.

<a id="reverting-to-older-versions"></a>
## Zurücksetzen auf ältere Versionen
Releases sind zu finden -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Häufige Probleme:
- Meine NVIDIA-/ROCm-/XPU-/MPS-GPU wird nicht erkannt?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  Die CPU ist langsam (besser auf einer Server-SMP-CPU), während die GPU eine nahezu Echtzeit-Konvertierung erreichen kann.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Es hat allerdings kein Zero-Shot-Stimmenklonen und bietet Stimmen in Siri-Qualität, ist aber auf der CPU deutlich schneller).
- „Ich habe Abhängigkeitsprobleme“ - Verwenden Sie einfach Docker, es ist vollständig eigenständig und hat einen Headless-Modus,
   fügen Sie für weitere Informationen den Parameter  am Ende des docker-run-Befehls hinzu. `--help`
- „Ich habe ein Problem mit abgeschnittenem Audio!“ - BITTE ERSTELLEN SIE DAZU EIN ISSUE,
   wir sprechen nicht jede Sprache und benötigen den Rat der Nutzer, um die Logik der Satztrennung zu verfeinern.😊
- „Der Pfad dieses ebook2videobook-Ordners ist zu lang“ oder Piper stoppt mit `Error processing file '.../phontab'`?
   Piper liest seine espeak-ng-Daten von `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` unter Windows) und kann sie nicht über 159 Bytes (229 unter Windows) hinaus öffnen,<br>
   Daher darf der Ordnerpfad selbst unter Linux/MacOS höchstens 98 Zeichen und unter Windows höchstens 179 Zeichen lang sein (ein Nicht-ASCII-Zeichen zählt als 2 bis 4 Zeichen).<br>
   Die Startskripte überprüfen dies bei jedem Start, bevor sie etwas installieren, und stoppen in einem längeren Ordner, auch in einem installierten.<br>
   Verschieben Sie den Ordner an einen Pfad mit weniger Zeichen. Seine `python_env` und die Modelle werden mit verschoben (pip/pipx/Nix: Stellen Sie anschließend `E2V_HOME` auf den neuen Pfad ein).

## Fahrplan
- Alle Funktionen offen für öffentliche Beiträge ⭐
- Jede Hilfe von Personen, die eine der unterstützten Sprachen sprechen, um uns bei der Verbesserung der Modelle zu helfen ⭐
- [x] Blöcke/Kapitel vor dem Start der Konvertierung in der Vorschau anzeigen
- [x] Bearbeitung nach konvertiertem Satz für chirurgisch genaue Textänderungen
- [x] Musik-Intros, -Zwischenspiele und -Enden generieren; Zwischenspiele und -Enden bearbeiten
- [x] SML-Tag-Integration für Stimme, Pause, Unterbrechung und weitere Änderungen
- [x] Informationen zu den Parametern -h -help in verschiedenen Sprachen
- [x] OCR-Erkennung für PDF / JPG / BMP / PNG / TIFF
- [x] Notebooks-Ordner [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Die chinesische Textaufteilung so gestalten, dass keine Wörter getrennt werden, und das Pausen-Timing verbessern [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker komponieren
- [x] Podman komponieren
- [x] Kaggle-Notebook
- [x] Google-Colab-Notebook
- [x] Audiobookshelf-Integration
- [x] Option zur E-Book-Übersetzung
- [x] Auswahl des Ausgabeformats
- [x] Konvertierung mit Multiprocessing
- [x] Stapelkonvertierung eines E-Book-Ordners
- [x] GPU-Geräteerkennung
- [x] Hintergrundreferenzaudio für das Hochladen von Sprachklonen entrauschen
- [x] Benutzerdefinierter, fein abgestimmter Modell-Upload

#### Benutzeranfragen
- [ ] Ein europäisch-portugiesisches Sprachmodell für mindestens xttsv2, fairseq, vits, piper hinzufügen (Hilfe willkommen)
- [ ] Ein Sindhi-Sprachmodell für mindestens xttsv2, fairseq, vits, piper hinzufügen (Hilfe willkommen)

#### TTS-Motoren
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Fisch-Sprache / Fisch-Audio (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Higgs-Audio-TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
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
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), Gewichte CC BY-NC 4.0 (nur für nichtkommerzielle Nutzung)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Geschwätziger (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice/CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Index-TTS / Index-TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Konfuzius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Punkte TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Elster TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS Lokal / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS/NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradium-Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Überleitender Ton (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Pfeifer (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Schildkröte (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonen2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Rinde (https://github.com/suno-ai/bark)[cite: 1]
- [x] IhrTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini auf audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Readme-Übersetzung
- [x] Arabisch (ara)
- [x] Chinesisch (zho)
- [x]            Englisch (eng)
- [x] Spanisch (Spa)
- [x] Französisch (fra)
- [x] Deutsch (deu)
- [x] Italienisch (ita)
- [x] Portugiesisch (por)
- [x] Polnisch (pol)
- [x] Türkisch (tur)
- [x] Russisch (rus)
- [x] Niederländisch (nld)
- [x] Tschechisch (ces)
- [x] Japanisch (jpn)
- [x] Hindi (hin)
- [x] Bengalisch (ben)
- [x] Ungarisch (hun)
- [x] Koreanisch (kor)
- [x] Vietnamesisch (Vie)
- [x] Schwedisch (swe)
- [x] Persisch (fas)
- [x] Yoruba (yor)
- [x] Swahili (swa)
- [x] Indonesisch (ind)
- [x] Slowakisch (slk)
- [x] Kroatisch (hrv)

#### Betriebssystem Kompatibilität
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (Nicht unterstützt)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac mit Apple-Silicon-Prozessor
- [x] Linux on IA-32 (for Intel x86)
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Mitwirken
Bevor Sie ein Problem oder eine Pull-Anforderung öffnen, lesen Sie [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Python-Code-Normalisierungsregeln,
branch- und Pull-Request-Workflow, GUI-Legenden und README-Übersetzungen, Hinzufügen einer TTS-Engine, Testen.

## Hardware-Spende für Beta-Tests gesucht
Wir nehmen jede Art von Hardware an, um unsere Entwicklung zu testen, wie zum Beispiel:
- Nvidia unterstützt Cuda >= 11,8
- XPU-Intel-Karten
- ROCm AMD-Karten, die ROCm >=5,7 unterstützen
- Laptop HP Fury G10/G11 oder Dell 7780 I7 oder I9

## Credits
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Ein Deep-Learning-Toolkit für Text-to-Speech, kampferprobt in Forschung und Produktion.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Schnelle und lokale neuronale Text-zu-Sprache-Engine.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml-Inferenzcode für Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) – ggml-Inferenzcode für Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Eine All-in-One, reine C++ Inferenz-Engine für Audiomodelle, angetrieben von ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) – Das Musikmodell von Google Magenta, das neben MusicGen für die Zwischenspiele verwendet wird (Gewichte CC BY 4.0).

<a id="special-thanks"></a>
## Besonderer Dank
Für alle Finanz- und Code-Mitwirkenden trägt jeder Beitrag und Vorschlag dazu bei, die Qualität von E2V zu verbessern.