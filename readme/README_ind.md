<a id="ebook2videobook"></a>
# 📚 ebook2videobook (E2V)
> [!NOTE]
**Early development: ebook2videobook turns an ebook into a movie, see [Storyboard of the movie](#storyboard).**<br>
It starts from [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, by Drew Thomasson and its contributors (Apache 2.0),<br>
and still does all that ebook2audiobook does: ebook to audiobook. Most of what is below describes that.<br>
Not on PyPI nor Docker Hub yet: install it from this repo and build the Docker image locally.

Konverter CPU/GPU dari E-Book ke buku audio dengan bab dan metadata<br/>
menggunakan mesin TTS canggih dan banyak lagi.<br/>
Mendukung kloning suara dan 1696 bahasa!
> [!IMPORTANT] 
**Alat ini ditujukan hanya untuk digunakan dengan eBook tanpa DRM yang diperoleh secara legal.** <br>
Penulis tidak bertanggung jawab atas penyalahgunaan perangkat lunak ini atau konsekuensi hukum yang timbul. <br>
Gunakan alat ini secara bertanggung jawab dan sesuai dengan semua hukum yang berlaku.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Terima kasih untuk mendukung pengembang ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Jalankan secara lokal
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge) ](# instructions)
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Jalankan dari jarak jauh
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Antarmuka GUI
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Klik untuk melihat gambar GUI Web</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demo

**Demo Suara Default Baru**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Demo lainnya</summary>

**Suara ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Suara Hari Hujan**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Suara Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Suara David Attenborough** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Contoh**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Daftar Isi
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
## Fitur
- 🔧 **Mesin TTS yang didukung**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Mengonversi berbagai format file**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Area Teks** untuk langsung mengonversi teks pendek menjadi audio
- 🔍 **Pemindaian OCR** untuk file dengan halaman teks berupa gambar
- 🔊 **Text-to-speech berkualitas tinggi**, dari hampir waktu nyata hingga suara hampir nyata
- 🗣️ **Kloning suara opsional** menggunakan file suara Anda sendiri
- 🌐 **Mendukung 1696 bahasa** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Ramah sumber daya rendah** — berjalan pada **2 GB RAM / 1 GB VRAM (minimum)**
- 🎵 **Format keluaran buku audio**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct and lock before the movie ([see below](#storyboard))
- 🎬 **Movie of the ebook** (`mp4`), made with the audiobook: the pictures of the shots in slow motion, or set in motion by a video model with the lips on the voice (GPU), the voices, the chapters and the subtitles ([see below](#storyboard))
- 🧠 **Tag SML didukung** — kontrol terperinci atas jeda, hentian, peralihan suara, dan lainnya ([see below](#sml-tags-available))
- 🧩 **Model kustom opsional** menggunakan model latih Anda sendiri (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Model preset yang disetel halus** yang dilatih oleh Tim E2V<br/>
     <i>(Hubungi kami jika Anda memerlukan model yang disetel halus tambahan, atau jika Anda ingin membagikan milik Anda ke daftar preset resmi)</i>


<a id="hardware-requirements"></a>
##  Persyaratan Perangkat Keras
- RAM 2GB min, 8GB direkomendasikan.
- VRAM 1GB min, 4GB direkomendasikan.
- Virtualisasi diaktifkan jika berjalan di windows (hanya Docker).
- CPU, XPU (intel, AMD, ARM )*.
- Cuda, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Mesin TTS modern sangat lambat di CPU, jadi gunakan TTS berkualitas lebih rendah seperti YourTTS, Tacotron2 dll.</i>

<a id="supported-languages"></a>
## Bahasa yang Didukung
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Format eBook yang Didukung
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Hasil terbaik**: `.epub` atau `.mobi` untuk deteksi bab otomatis

<a id="output-and-process-formats"></a>
## Format Keluaran dan proses
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Format proses dapat diubah di lib/conf.py

## Tag SML yang tersedia
- `[break]` — hening (rentang acak **0.3–0.6 sec.**)
- `[pause]` — hening (rentang acak **1.0–1.6 sec.**)
- `[pause:N]` — jeda tetap (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — switch voice from default or selected voice from GUI/CLI. `[voice:none]...[/voice]` — the built-in voice of the model, if any
- `[prompt]...[/prompt]` — the text is not read, it is the prompt of a picture of the movie, and of its motion. `[prompt:N]...[/prompt]` — the same, on screen for **N sec.**
- `[emotion:sadness]...[/emotion]` — Hanya Zonos2 dan Zonos3: emosi untuk suatu bagian (bahagia, sedih, jijik, takut, terkejut, marah, lainnya, netral; Zonos3 juga tenang, bingung) atau campuran seperti `[emotion:sadness=0.7,neutral=0.3]`; mesin lain mengabaikannya

**Lihat repo kami yang lain yang didedikasikan untuk menambahkan SML secara otomatis di eBook Anda -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT] 
**Sebelum memposting masalah pemasangan atau bug, cari dengan cermat di TAB masalah yang terbuka dan tertutup<br>
untuk memastikan masalah Anda belum ada.**

>[!NOTE]
**Format EPUB tidak memiliki struktur standar apa pun seperti apa itu bab, paragraf, kata pengantar, dll.<br>
Jadi Anda harus terlebih dahulu menghapus secara manual teks apa pun yang tidak ingin Anda konversi menjadi audio.**


<a id="instructions"></a>
### Petunjuk
1. **Kloning repositori**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Pasang / Jalankan ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Catatan untuk pengguna MacOS: homebrew dipasang untuk memasang program yang belum ada.</i>
     
   - **Peluncur Mac**  
     Klik dua kali `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     atau
     Klik dua kali `ebook2videobook.cmd`

     <i>Catatan untuk pengguna Windows: scoop dipasang untuk memasang program yang hilang tanpa hak istimewa administrator.</i>
   
1. **Buka Aplikasi Web**: Klik URL yang disediakan di terminal untuk mengakses aplikasi web dan mengonversi eBook. `http://localhost:7860/`
2. **Untuk Tautan Publik**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (semua OS, hanya sekali diinstal dan dengan python dari folder python_env-nya)

> [!IMPORTANT] 
**Jika skrip dihentikan dan dijalankan lagi, Anda perlu menyegarkan antarmuka GUI gradio Anda<br>
agar halaman web dapat terhubung kembali ke soket koneksi yang baru.**

<a id="pip-install"></a>
### Instal dengan pip / pipx
Cara lain untuk menginstal dan meluncurkan ebook2videobook, tanpa mengkloning repo: pip menginstal perintah `ebook2videobook`<br>
(semua OS, Python 3.8+ apa pun). Repo yang dikloning dengan skrip peluncurannya di atas terus berfungsi dengan cara yang sama.

1. **Install the command** from this repo (not on PyPI yet)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   atau dengan uv
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   atau dengan pip
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Instal/Jalankan ebook2videobook**, dengan opsi yang sama dengan skrip peluncuran:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Jika perintah tidak ditemukan (folder skrip pip tidak ada di PATH Anda): `python -m ebook2videobook`

- Saat pertama kali dijalankan, ebook2videobook akan disalin ke `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` di Windows) dan diinstal di sana<br>
  dengan skrip peluncurannya, persis seperti yang akan dilakukan `./ebook2videobook.command` atau `ebook2videobook.cmd`.
- Untuk menggunakan folder lain, atur `E2V_HOME` sebelum memulai pertama kali dan pertahankan pengaturan tersebut untuk memulai berikutnya<br>
  (yaitu `export E2V_HOME=/data/ebook2videobook` di Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` lalu terminal baru di Windows).<br>
  Pastikan jalurnya pendek: maksimal 98 karakter di Linux/MacOS, 179 karakter di Windows, lihat [Common Issues](#common-issues).
- Folder itu adalah folder ebook2videobook biasa: `./ebook2videobook.command` (`./e2v.sh`) dan `ebook2videobook.cmd` (`e2v.cmd`) juga berfungsi di dalamnya.
- Jika folder tersebut sudah berisi ebook2videobook yang dikloning atau diunduh, folder tersebut akan dijalankan apa adanya dan pip tidak akan pernah mengubahnya.
- Jalur relatif yang diberikan ke `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model`, dan `--output_dir`<br>
  dibaca dari folder tempat Anda mengetikkan perintah.
- Tidak perlu menonaktifkan venv atau conda env Anda: ebook2videobook selalu berjalan di `python_env`-nya sendiri.
- **Docker**: `ebook2videobook --script_mode build_docker` (opsional dengan `--docker_mode compose` atau `--docker_mode podman`)<br>
  membuat image dari folder tersebut. Jalankan perintah `docker run` / `docker compose` yang dicetaknya dari folder tersebut juga:<br>
  `./ebooks`, `./audiobooks`... mount mereka dan file compose terkait dengannya. Image menggunakan opsi yang sama,<br>
  dengan jalur di dalam kontainer (`/app/...`), lihat [Docker](#docker).
- **Info Terbaru**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook`, atau `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Saat berikutnya aplikasi dijalankan, file aplikasi akan diperbarui dan `python_env`, model, suara, buku audio, dan apa pun yang Anda tambahkan ke folder akan disimpan.
- **Hapus instalasi**: `pip uninstall`, `pipx uninstall`, atau `uv tool uninstall` hanya menghapus perintah:<br>
  folder dan gigabyte modelnya tetap ada. Hapus instalasi ebook2videobook dengan perintah itu sendiri terlebih dahulu:
  1. Pindahkan buku audio Anda dari subfolder `audiobooks` folder: semua yang ada di folder akan dihapus.
  2. `ebook2videobook --uninstall`<br>
     Ini menjalankan uninstaller folder, yang meminta Anda untuk mengonfirmasi, lalu menghapus pintasan, program yang diinstal<br>
     (tercantum di `.installed`) dan konten folder, lalu menghapus folder tersebut.
  3. Jalankan perintah yang terakhir dicetak untuk menghapus `ebook2videobook` itu sendiri, yang bergantung pada cara Anda menginstalnya:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook`, atau `pip uninstall ebook2videobook`.
  4. Jika Anda membuat image Docker: `docker rmi ebook2videobook:<tag>` dan `docker volume rm e2v_venvs`<br>
     (dengan Podman: `podman rmi localhost/ebook2videobook:<tag>` dan `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Penggunaan Dasar
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (semua OS)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Jalur ke file eBook Anda
  - **[--voice]**: Jalur file kloning suara (opsional)
  - **[--language]**: Kode bahasa dalam ISO-639-3 (yaitu: ita untuk Italia, eng untuk Inggris, deu untuk Jerman...).<br>
    Bahasa default adalah eng dan --language bersifat opsional untuk bahasa default yang diatur di ./lib/lang.py.<br>
    Kode ISO-639-1 2 huruf juga didukung.


<a id="example-of-custom-model-zip-upload"></a>
###  Contoh Unggah Model Kustom dalam Zip
  (harus berupa file .zip yang berisi file model wajib. Contoh untuk XTTSv2: config.json, model.pth, vocab.json, dan ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Catatan: ref.wav dari model kustom Anda selalu menjadi suara yang dipilih untuk konversi</i>
     
- **<custom_model_path>**: Jalur ke file `model_name.zip`,
      yang harus berisi (sesuai mesin tts) semua file wajib<br>
      (lihat ./lib/models.py).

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

### Panduan Lengkap dengan Daftar Semua Parameter yang Dapat Digunakan
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (semua OS)
     ```bash
     ebook2videobook --help
     ```
   - **Atau untuk semua OS**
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

CATATAN: dalam mode gradio/gui, untuk membatalkan konversi yang sedang berjalan, cukup klik [X] dari komponen unggah eBook.
TIPS: jika perlu jeda lebih lama, tambahkan '[pause:3]' untuk 3 dtk. dll.

<a id="docker"></a>
### Docker
1. **Kloning repositori**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Bangun kontainer**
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
4. **Jalankan kontainer:**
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
- CATATAN: MPS tidak tersedia di Docker sehingga CPU harus digunakan
- CATATAN: volume bernama `e2v_venvs` menyimpan mesin TTS yang diinstal di venv-nya sendiri (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS, dll.)
  di antara setiap kali kontainer dijalankan, sehingga tidak dipasang ulang setiap kali. Untuk meresetnya: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Alat
Alat mandiri yang dijalankan dengan Python milik e2v sendiri (`python_env`, dibuat saat e2v pertama kali dijalankan).

<a id="preload-models"></a>
### Pramuat model untuk instalasi offline: `tools/preload_models.py`
Mengunduh semua model yang digunakan e2v (mesin TTS dan hasil fine-tune-nya, konversi suara, stanza, pyannote, demucs,
voice isolator, music interludes, the LLM, the image model and the video models of the storyboard, argos-translate packages, tesseract data, jieba, and the voices) into one folder laid out
persis seperti `./models`, misalnya flashdisk USB. Di mesin offline, salin folder tersebut ke `./models` milik e2v
dan folder `voices` yang ditulis di sebelahnya ke `./voices` milik e2v.
Setiap tugas yang selesai dicatat di `<models_dir>/.e2a_downloads.json`: menjalankan ulang akan melewati yang sudah selesai dan memulai
ulang yang terputus (ctrl-c, crash, flashdisk dicabut) setelah menghapus file parsialnya.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` menampilkan daftar tugas dan statusnya (selesai, terputus, tertunda) tanpa mengunduh apa pun.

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
### Terjemahkan ebook di luar e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Menerjemahkan file EPUB/AZW3, seluruh folder (`-r` untuk subfoldernya) atau daftar path (`@list.txt`)
menjadi ebook terjemahan, secara offline, dengan plugin calibre Argos Translate yang disertakan di
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Terpisah dari konversi audiobook: alat ini hanya menulis ebook.
Alat ini memerlukan calibre (sudah diwajibkan oleh e2v) dan berjalan di `python_env` serta paket argos-translate milik e2v:
pasangan bahasa yang sudah digunakan e2v tidak diunduh lagi, pasangan yang belum ada diunduh saat pertama kali digunakan.
Plugin dipasang saat pertama kali digunakan ke profil calibre milik e2v sendiri (`./run`), calibre Anda tidak diubah.
`--to fra,ara,spa` menerjemahkan ke beberapa bahasa sekaligus, satu ebook per bahasa, dan `--to all` ke setiap
bahasa yang dapat dicapai dari sumber (`--from`, jika tidak, bahasa masing-masing buku; dengan `--no_download` hanya pasangan bahasa yang terpasang).
`--list --from eng` menampilkan bahasa-bahasa tujuan terjemahan dari bahasa Inggris (terpasang, dapat diunduh, atau melalui bahasa Inggris untuk
sumber lain).
Format lain yang dibaca `ebook-convert` milik calibre (PDF, DOCX, MOBI, TXT, ...) dikonversi ke EPUB sekali, sebelum
bahasa pertama, lalu diterjemahkan sebagai EPUB: `--from` diperlukan jika file tidak menyertakan bahasa, seperti yang sering terjadi pada PDF dan TXT.
Tanpa `-o` atau `--output_dir`, setiap terjemahan disimpan di sebelah bukunya sebagai `<name>.<lang>.<ext>`,
dan buku yang terjemahannya sudah ada akan dilewati (`--overwrite` untuk menerjemahkannya lagi).
Peluncur di folder `tools/` menjalankan `tools/translate_ebook/translate_ebook.py` dengan `python_env`, tidak ada yang perlu diaktifkan,
dari folder mana pun (path relatif dihitung dari lokasi peluncuran):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Atau langsung dengan Python dari `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Jika dijalankan dengan Python lain,
     skrip akan menjalankan ulang dirinya dengan Python dari `python_env`.
   - **Docker**: jalankan di dalam kontainer e2v, misalnya `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     dengan path sebagaimana terlihat dari kontainer.
   - **Kecepatan**: argostranslate berjalan dengan pengaturan bawaannya sendiri (CTranslate2 memilih jumlah thread dan jenis komputasi tercepat,
     int8 di CPU), bukan dengan 1 thread float32 milik e2v. Atur `ARGOS_INTRA_THREADS` atau `ARGOS_COMPUTE_TYPE` untuk menimpanya.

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
### Periksa apakah ada halusinasi dalam buku audio: `tools/check_audiobook_hallucinations.py`
Mencantumkan kalimat-kalimat dari buku audio e2v yang sudah selesai yang tidak mengucapkan teksnya: gumaman, kata atau frasa yang diucapkan dua kali
atau terlewatkan, bergumam sebelum atau sesudah teks, kalimat yang terlalu panjang atau terlalu pendek untuk teksnya (XTTS dan
mesin autoregresif melakukannya sesekali). Hanya laporan: buku audio tidak diubah, Anda memutuskan apa yang harus dikerjakan ulang.
Perangkat ini membaca `.vtt` e2v yang tertulis di samping setiap buku audio (satu isyarat per kalimat), mentranskripsikan setiap kalimat dengan
`facebook/mms-1b-all` (1162 bahasa, sekitar 4 GB, diunduh ke `./models/tts` saat pertama kali digunakan) dan membandingkan
huruf dari kedua teks, diromankan, sehingga semua jenis tulisan dapat digunakan. Batasnya berasal dari buku itu sendiri (median dari semua
kalimat), nama, atau teks yang sulit akan meningkatkan tingkatnya untuk seluruh buku, sedangkan halusinasi akan menonjol.
Kalimat yang kurang dari 10 huruf dan yang masih berisi angka hanya diperiksa panjangnya, begitu juga dengan bahasa yang tidak diketahui MMS.
Kata yang terlewat sebanyak 5 huruf atau lebih terdeteksi (semua 19 kalimat XTTS dibaca dengan satu kata terlewat), sekali dalam rentang waktu singkat
dari audio di sekitarnya mengonfirmasi bahwa kata tersebut tidak ada: pengenal melewatkan kata di awal atau di akhir kalimat panjang
yang didengarnya sendiri. Kata yang hilang berisi 3 atau 4 huruf biasanya bukan: pengenal suara juga melewatkan kata-kata pendek dalam audio yang bagus.
Setiap kalimat yang ditandai dicetak segera setelah ditemukan, semuanya dicetak lagi dalam tabel di bagian akhir, menurut blok dan
nomor kalimat seperti yang dinomori oleh e2v (dari 0). Setiap kalimat dengan masalahnya, teksnya, apa yang terdengar sebagai gantinya, dan
ukurannya disimpan di `<audiobook>.hallucinations.json`. Saat berjalan, sebuah kalimat dinilai berdasarkan kalimat-kalimat sebelumnya
Ini, tabel pada seluruh buku: kalimat yang dicetak lebih awal dapat dihapus di bagian akhir, baris di bawah tabel menyatakan demikian. Angka-angka berasal dari `.vtt` (e2v menamai setiap isyarat `block <n> sentence <n>`); dalam buku audio yang dibuat sebelumnya,
blok-blok dihitung dari bab-babnya, setelah blok dihilangkan dari konversi.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Folder memeriksa setiap buku audio di dalamnya yang memiliki `.vtt` (semua bagian dari buku audio yang terpisah).
   - `--language` diperlukan untuk buku yang diterjemahkan: tag bahasanya menyimpan bahasa ebook.
   - **Perangkat**: `--device` mengambil nama e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps`, atau `jetson` (presisi setengah pada
     GPU tetapi MPS). Secara default, ini adalah perangkat yang digunakan untuk menginstal e2v, dan cpu ketika perangkat tersebut tidak dapat digunakan.
   - **Kecepatan**: Audio berdurasi 7,6 menit membutuhkan waktu 2,3 hingga 5,4 menit pada 4 core CPU, GPU adalah solusi untuk seluruh buku.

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
## Suara Kloning
Anda dapat mengunggah audio suara apa pun dalam format audio yang didukung, durasi ideal adalah sekitar 1 hingga 5 mn.
Tidak masalah jika rekaman memiliki latar belakang berisik atau musik yang diputar di atasnya — E2V akan membersihkan suara untuk Anda.
Latar belakang dihapus oleh demucs (htdemucs) secara default, atau oleh [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
pada audio.cpp dengan `default_voice_separation_engine = 'voice_isolator'` di `lib/conf.py` (demucs mengambil alih jika tidak dapat dijalankan).

Daftar suara kloning bawaan terutama dalam bahasa Inggris. Jika Anda membutuhkan suara dalam bahasa lain untuk secara resmi
ditambahkan ke daftar, silakan hubungi kami dan kami akan menambahkannya setelah ditinjau.

<a id="fine-tuned-tts-models"></a>
## Model TTS yang Disetel Halus (fine-tuned)
<a id="fine-tune-your-own-tts-model"></a>
#### Selaraskan model tts Anda sendiri

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Menghilangkan derau dari data pelatihan

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Koleksi Model TTS yang Disetel Halus

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Untuk model kustom XTTSv2, klip audio referensi dari suara referensi wajib ada:

## Kustomisasi Ebook2Videobook Anda sendiri
Anda bebas memodifikasi libs/conf.py untuk menambah atau menghapus pengaturan yang Anda inginkan. Jika Anda berencana melakukannya, cukup buat
salinan conf.py asli sehingga pada setiap pembaruan ebook2videobook Anda akan mencadangkan conf.py yang dimodifikasi dan mengembalikan
yang asli. Anda harus merencanakan proses yang sama untuk models.py. Jika Anda ingin menjadikan model kustom Anda sendiri
sebagai model ebook2videobook resmi yang disetel halus, silakan hubungi kami dan kami akan menambahkannya ke daftar preset.

<a id="reverting-to-older-versions"></a>
## Kembali ke Versi Lama
Rilis dapat ditemukan -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Masalah Umum:
- GPU NVIDIA/ROCm/XPU/MPS saya tidak terdeteksi?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU lambat (lebih baik di CPU smp server) sementara GPU dapat melakukan konversi hampir waktu nyata.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Namun ia tidak memiliki kloning suara zero-shot, dan merupakan suara berkualitas Siri, tetapi jauh lebih cepat di cpu).
- "Saya mengalami masalah dependensi" - Cukup gunakan docker, sepenuhnya mandiri dan memiliki mode headless,
   tambahkan parameter `--help` di akhir perintah docker run untuk informasi lebih lanjut.
- "Saya mendapat masalah audio terpotong!" - HARAP BUAT ISSUE TENTANG INI,
   kami tidak berbicara setiap bahasa dan memerlukan saran dari pengguna untuk menyetel halus logika pemisahan kalimat.😊
- "Jalur folder ebook2videobook ini terlalu panjang", atau piper berhenti dengan `Error processing file '.../phontab'`?
   Piper membaca data espeak-ng-nya dari `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` di Windows) dan tidak dapat membukanya melebihi 159 byte (229 di Windows),<br>
   jadi jalur folder itu sendiri harus berisi paling banyak 98 karakter di Linux/MacOS, 179 karakter di Windows (karakter non-ASCII dihitung 2 hingga 4).<br>
   Skrip peluncuran memeriksanya setiap kali memulai, sebelum menginstal apa pun, dan berhenti di folder yang lebih panjang, juga folder yang sudah diinstal.<br>
   Pindahkan folder ke jalur yang lebih pendek, `python_env` dan modelnya akan ikut berpindah (pip / pipx / Nix: lalu atur `E2V_HOME` ke jalur barunya).

## ***** PETA JALAN *****
- Semua Fitur terbuka untuk Kontribusi publik ⭐
- Bantuan apa pun dari orang yang berbicara salah satu bahasa yang didukung untuk membantu kami meningkatkan model ⭐
- [x] Pratinjau Blok/Bab sebelum memulai konversi
- [x] Edit per kalimat yang dikonversi untuk perubahan teks yang presisi
- [x] Hasilkan intro, selingan, dan akhiran musik; edit selingan dan akhiran
- [x] Integrasi tag SML untuk suara, jeda, hentian, dan lebih banyak perubahan
- [x] Info parameter -h -help dalam berbagai bahasa
- [x] Pemindaian OCR untuk PDF / JPG / BMP / PNG / TIFF
- [x] Folder Notebook [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Membuat pemisahan teks Tiongkok tidak memisahkan kata dan meningkatkan pengaturan waktu jeda [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker menyusun
- [x] Komposisi podman
- [x] Notebook Kaggle
- [x] Notebook Google Colab
- [x] Integrasi Audiobookshelf
- [x] Opsi Terjemahan eBook
- [x] Pilihan format keluaran
- [x] Konversi multiproses
- [x] Konversi folder eBook batch
- [x] Deteksi Perangkat GPU
- [x] Denoise audio referensi latar belakang apa pun untuk unggahan kloning suara
- [x] Unggahan model fine - tuned kustom

#### Permintaan Pengguna
- [ ] Menambahkan model bahasa Portugis Eropa setidaknya untuk xttsv2, fairseq, vits, piper (bantuan dipersilakan)
- [ ] Menambahkan model bahasa Sindhi setidaknya untuk xttsv2, fairseq, vits, piper (bantuan dipersilakan)

#### Mesin tts
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Suara Ikan/Audio Ikan (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Higgs Audio tts (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5 - tts (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3 - tts (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), bobot CC BY-NC 4.0 (hanya untuk penggunaan nonkomersial)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral tts (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Banyak Bicara (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Indeks - tts/ Indeks tts2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Angin tts (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confucius4 tts (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Dots tts (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT - SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro - tts (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie tts (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss tts Lokal / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS/NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Tts Saku (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Fonon Gradium (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertonik (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori tts (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Kura - kura (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kulit kayu (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus - tts (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark - tts (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini di audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Terjemahan Readme
- [x] Arab (ara)
- [x] Bahasa Mandarin (zho)
- [x] Bahasa Inggris (Eng)
- [x] Spanyol (spa)
- [x] Prancis (fra)
- [x] Jerman (deu)
- [x] Italia (ita)
- [x] Portugis (por)
- [x] Polandia (pol)
- [x] Turki (tur)
- [x] Rusia (rus)
- [x] Belanda (nld)
- [x] Ceko (ces)
- [x] Jepang (jpn)
- [x] Hindi (hin)
- [x] Benggali (ben)
- [x] Hungaria (hun)
- [x] Korea (kor)
- [x] Vietnam (vie)
- [x] Swedia (swe)
- [x] Persia (fas)
- [x] Yoruba (tahun)
- [x] Swahili (swa)
- [x] Bahasa Indonesia (ind)
- [x] Slowakia (slk)
- [x] Kroasia (hrv)

#### Kompatibilitas 💻 OS
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (Tidak didukung)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Kontribusi
Sebelum membuka masalah atau pull request, baca [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Aturan normalisasi kode Python,
cabang dan tarik alur kerja permintaan, legenda GUI dan terjemahan Readme, menambahkan mesin tts, pengujian.

## Donasi perangkat keras untuk uji beta dicari
Kami menerima segala jenis perangkat keras untuk menguji pengembangan kami seperti:
- Nvidia penunjang cuda >= 11,8
- Kartu intel XPU
- Kartu AMD ROCm mendukung ROCm >=5,7
- Laptop HP Fury G10/G11 atau Dell 7780 I7 atau I9

## Kredit
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Toolkit pembelajaran mendalam untuk Teks-ke-Ucapan, yang telah teruji dalam penelitian dan produksi.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Mesin teks-ke-ucapan neural yang cepat dan lokal.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- kode inferensi ggml untuk Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- kode inferensi ggml untuk Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Mesin inferensi C++ murni all - in - one untuk model audio, didukung oleh ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Model musik Google Magenta, digunakan untuk interlude selain MusicGen (bobot CC BY 4.0).

<a id="special-thanks"></a>
## Terima Kasih Khusus
Kepada semua kontributor keuangan dan kode, setiap kontribusi dan saran membantu meningkatkan kualitas E2V.