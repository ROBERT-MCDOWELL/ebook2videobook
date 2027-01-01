<a id="ebook2videobook"></a>
# 📚 ebook2videobook (E2V)
> [!NOTE]
**Pengembangan awal: ebook2videobook mengubah ebook menjadi film, lihat [Storyboard of the movie](#storyboard).**<br>
Berawal dari [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, karya Drew Thomasson dan para kontributornya (Apache 2.0),<br>
dan tetap melakukan semua yang dilakukan ebook2audiobook: dari ebook menjadi buku audio. Sebagian besar isi di bawah menjelaskan hal itu.<br>
Belum ada di PyPI maupun Docker Hub: pasang dari repo ini dan bangun image Docker secara lokal.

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
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Film dari ebook** (`mp4`), dibuat bersama buku audionya: gambar setiap shot dalam gerakan lambat, atau digerakkan oleh model video dengan bibir mengikuti suara (GPU), suara, bab, dan subtitle ([see below](#storyboard))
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
- `[voice:/path/to/voice/file]...[/voice]` — ganti suara dari suara bawaan atau suara yang dipilih di GUI/CLI. `[voice:none]...[/voice]` — suara bawaan model, jika ada
- `[prompt]...[/prompt]` — teksnya tidak dibacakan, melainkan menjadi prompt untuk sebuah gambar film dan gerakannya. `[prompt:N]...[/prompt]` — sama, tampil di layar selama **N dtk.**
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

1. **Pasang perintahnya** dari repo ini (belum ada di PyPI)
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
### Papan cerita film
Dari ebook menjadi film: LLM membaca seluruh ebook dan menulis
   1. **dialognya**: siapa yang mengucapkan setiap dialog, dan persisnya kata-kata yang mana. Dialog ada di tempat ebook memakai tanda kutip atau tanda pisah, dalam bahasa apa pun dan juga bila diterjemahkan; pembaca dari [E2A-SML](https://github.com/DrewThomasson/E2A-SML) menemukan siapa yang mengucapkannya.
      Selebihnya adalah narasi (suara narasi).
      LLM tidak membaca semua bahasa sama baiknya: Anda diberi tahu bila ia tidak menemukan siapa pun untuk sepertiga dialog atau lebih. Ia tidak bisa tahu bila sebuah nama salah, periksalah beberapa di antaranya.
   2. **tokoh-tokohnya**, masing-masing satu lembar: nama, peran, jenis kelamin, usia, penampilan, kepribadian, suara, dan siapa yang menceritakan kisahnya, jika ada.
      Dimulai dari mereka yang berbicara. Yang tidak pernah berbicara tetap ada bila buku sering menyebut namanya atau menampilkannya lebih dari sekali. Nama-nama lainnya diberitahukan setelah daftarnya jadi: sebuah gambar masih bisa menampilkan mereka, tanpa lembar maupun potret.
      Usianya adalah yang disebut buku, atau kalau tidak ada, yang paling mungkin dari isinya: anak laki-laki yang bersekolah, ibu dari putri-putri yang sudah dewasa. Suara dan potret dipilih berdasarkan usia itu: koreksi di lembarnya bila salah.
   3. **kerangkanya**: adegan-adegan, masing-masing dengan apa yang terjadi di dalamnya, tempatnya dan rupanya, waktunya, suasana hatinya, siapa yang ada di sana dan bagaimana dimainkan:
      di mana setiap orang berada, apa yang mereka lakukan. Percakapan panjang di satu tempat dipotong menjadi adegan sekitar 4 menit, filmnya berlanjut dari satu ke yang berikutnya tanpa jeda.
      Tentukan berapa menit lama filmnya: yang paling tidak dibutuhkan cerita dihilangkan, adegan lain dipersingkat, seperti yang dilakukan produser terhadap sebuah novel.
      Yang tersisa memakai kata-kata ebook itu sendiri, tidak ada yang ditulis ulang. Secara bawaan seluruh ebook dipertahankan.
   4. **naskahnya**: shot dari setiap adegan yang dipertahankan: siapa yang terlihat, pembingkaiannya, dan apa yang kita lihat saat kata-katanya terdengar. Satu shot berdurasi sekitar 6 detik, sampai 10 kecuali satu kalimat lebih panjang.
      Teks dipotong di akhir suatu suara, kalimat, atau paragraf, tidak pernah oleh LLM. Siapa yang berbicara berasal dari dialog: setiap shot punya paling banyak satu pembicara, dan audionya sendiri.

**Jenis ebook** menentukan cara membacanya: daftar di sebelah **Papan cerita**, atau `--ebook_type`. Buku panduan tidak punya tokoh, novel tidak punya langkah yang harus diikuti.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Esai dan ebook teknis tidak punya ucapan, juga ketika mengutip seseorang. Anda tetap bisa menambahkan tokoh dengan ✚. Gambarnya tidak menampilkan apa pun untuk dibaca: model gambar tidak bisa menulis kata, angka, atau rumus dengan benar.
Jenisnya berlaku untuk seluruh ebook, bukan untuk satu bab: tokoh dan tempatnya sama di mana-mana. Daftar itu menyimpan pilihan Anda untuk ebook berikutnya. Dengan jenis lain ebook dibaca ulang, hanya yang terkunci yang dipertahankan; pada esai atau ebook teknis tokoh sebelumnya tidak dimasukkan ke film, mereka kembali dengan jenis yang memiliki tokoh.
Proyek yang dibuat sebelum ada jenis dianggap novel, tidak dibaca ulang.

Lalu, tanpa LLM, setiap tokoh yang berbicara mendapat **sebuah suara** dari `voices/` sesuai usia dan jenis kelaminnya, hanya untuk kata-katanya sendiri: `said Alice` tetap pada suara narasi, yang memakai suara buku audionya.
Tokoh yang menceritakan kisah dan suara narasi adalah orang yang sama: ia mendapat suara sesuai usia dan jenis kelaminnya bila Anda tidak memberinya.
Semua mesin TTS bisa dipakai, yang mengkloning suara memberi hasil terbaik.

Lalu model gambar menggambar **gambar-gambarnya**, di mesin ini: satu untuk setiap tokoh dan tempat, dan dari situ satu untuk setiap shot, sehingga wajah, pakaian, dan ruangan tetap sama dari satu shot ke shot berikutnya, terlihat sedekat yang ditentukan pembingkaiannya.
LLM menulis dalam bahasa Inggris apa yang dibaca model gambar.

Terakhir **filmnya** dibuat bersama buku audionya, `<audiobook name>.movie.mp4` di sebelahnya: gambar setiap shot saat kata-katanya dibacakan, dengan zoom atau pan lambat, audionya, bab dan subtitle, yang juga ada di `<audiobook name>.movie.vtt`.
Tidak memerlukan GPU.

Dengan GPU 12 GB atau lebih, model video bisa **menggerakkan shot-shotnya**, masing-masing dari gambarnya: tokoh yang terlihat berbicara mengucapkan kata-katanya, bibirnya mengikuti suaranya, diam saat narator melanjutkan (`said Alice`), dan shot lainnya bergerak seperti yang ditulis LLM: sebuah gerak tangan, dedaunan, cahaya.

Cara memakainya:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     Selama **Papan cerita** dicentang, Anda hanya bisa memilih format keluaran dengan video: `mp4`, `mov`, atau `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Gayanya sinematik, animasi 3D, kartun, yang lain dari daftar, atau kata-kata Anda sendiri dalam bahasa Inggris. Otomatis: LLM memilih yang cocok dengan bukunya.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, model gambar, dan ukurannya sama untuk semuanya: LLM membaca seluruh ebook, seorang tokoh digambar oleh satu model, dan sebuah film punya satu ukuran.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Durasinya perkiraan, 13 huruf per detik dan satu detik hening di antara dua shot: suara yang lambat membuat film lebih panjang.
     Yang dihilangkan selalu kalimat utuh, tidak pernah sebagian, dan tidak ada yang ditulis sebagai gantinya: baca yang tersisa dari adegan yang penting, LLM kecil bisa menghilangkan hal yang dibicarakan kalimat berikutnya.
     Yang dihilangkan tidak dibacakan, tidak digambar, dan tidak ada di buku audio, tetapi tetap ada di file proyek: kembalikan kapan pun Anda mau, 🡆 lalu hanya membuat yang belum ada.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ menambahkan tokoh dan 🗑 menghapusnya. Pembacaan lain bisa menemukannya lagi: sebagai gantinya, hapus centang **Dalam film** untuk mengeluarkannya selamanya.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Anda tetap bisa mengoreksinya. Agar salah satunya dibaca ulang, 🗑 lalu ⇄.
     Jatuhkan **gambar Anda untuk seorang tokoh** ke lembarnya, dan ia berpenampilan seperti itu di seluruh film: lihat **Gambar Anda** di bawah.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **Tempat** sebuah adegan adalah di mana adegan itu berlangsung, seperti set film. Semua adegan dengan tempat yang sama berbagi rupa dan gambarnya: satu koreksi, atau gambar tempat itu dari Anda sendiri, mengubah semuanya.
     Pilih tempat lain, atau ketik yang baru, untuk memindahkan adegan ini saja.
     **Cara dimainkan** adalah apa yang Anda minta dari para aktor: tulis dengan cara Anda, lalu ⇄ milik adegan membuat ulang shot-shotnya dari situ.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Sebuah teks ebook bisa menjadi **prompt** alih-alih ucapan: pilih 🎬 **Prompt** sebagai suara shotnya. Teksnya lalu menjadi apa yang ditampilkan gambar, dan bagaimana ia bergerak, selama detik yang Anda pilih, dan tidak ada yang membacakannya.
     Di dalam ebook itu sendiri, atau di bab-babnya di antarmuka, `[prompt]...[/prompt]` yang mengapit sebuah teks melakukan hal yang sama, juga yang mengapit teks yang Anda tambahkan: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM hanya menerjemahkannya ke bahasa Inggris.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Buku audio punya keheningan yang sama, subtitle tidak punya apa-apa di sana.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Tokoh atau tempat punya satu gambar untuk setiap gaya tempat ia terlihat, dengan penampilan dan kata-kata yang sama. Gambar Anda sendiri tetap apa adanya di setiap gaya.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Setelah film dibuat, ✎ memuat keduanya untuk shot kalimat itu: ✔ mempertahankannya, ⇄ membuat ulang shot ini.
     ✔ tanpa perubahan berarti pengambilan lain.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Semuanya seperti untuk seluruh bab: suaranya, pengaturan mesin TTS saat bab itu dikonversi, apa pun isi halaman utama sekarang, dan gayanya.
     Gambarnya tidak digambar ulang.
   - **Mode tanpa antarmuka**: lembar yang sama ada di file proyek, `<ebook name>.story.json`
     Opsi `--story` memerlukan `--output_format` dengan video: `mp4` (bawaan), `mov`, atau `webm`.
     1. Menulis siapa yang mengucapkan setiap dialog dan berhenti di situ:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Di `"dialogue"`, koreksi `"speaker"` sebuah dialog: seorang tokoh, nama baru, `"?"` untuk orang tanpa nama, atau kosong untuk narator. Tambahkan `"locked": true` agar dipertahankan saat ebook dibaca ulang.
        Biarkan `"chapter"` dan `"spans"`-nya, yang menunjukkan posisinya di dalam teks. Setelah ada adegan, pembicara yang dikoreksi di sebuah shot juga mengubah dialognya, dan sebaliknya.
        Lalu menulis tokoh-tokohnya:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Sunting filenya: `"locked": true` mempertahankan tokoh apa adanya, `"keep": false` mengeluarkannya, `"narrator": true` adalah yang menceritakan kisahnya (tidak ada: suara narasi).
        Hanya `"name"` yang wajib, jadi Anda juga bisa menulis filenya sendiri sebelum dijalankan pertama kali.
     3. Menulis adegan dan apa yang dipakai film darinya, dan berhenti di situ. `--movie_length` adalah kira-kira berapa menit lamanya, `0` atau kosong untuk seluruh ebook:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Setiap adegan punya `"outline"`: `keep`, `shorten`, atau `leave_out`, dan `"weight"`, yaitu apa yang hilang dari cerita tanpanya: `main`, `useful`, atau `extra`.
        Durasi lain membuat ulang kerangkanya, durasi yang sama membiarkannya seperti yang Anda koreksi.
        `"outline_locked": true` mempertahankan pilihan Anda berapa pun durasinya. Dalam adegan yang harus dipersingkat, `"keep": false` mengeluarkan sebuah shot. Jika tidak ada, LLM yang memilihnya.
        `"movie_length"` di dalam file sama dengan opsinya.
     4. Menulis shot-shotnya dan berhenti di situ. Teks yang sudah dibaca tidak dibaca ulang. Naskahnya juga ditulis untuk dibaca, di sebelah file proyek: `<ebook name>.fountain`.
        Koreksi dilakukan di file proyek, bukan di sana:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Sunting adegannya: `"locked": true` mempertahankannya apa adanya. Teks sebuah shot ada di `"sentences"`, satu per baris: pindahkan sebuah baris ke shot sebelum atau sesudahnya untuk mengubah tempat mulainya, salin sebuah shot dan bagi baris-barisnya untuk memotongnya menjadi dua.
        `"kind"` adalah `narration`, `speech`, `thought`, atau `prompt`, `"speaker"` seorang tokoh atau `"?"` untuk orang lain, `"spoken"` hanya kata-kata yang diucapkan tokoh ini, tanpa `said Alice` dari narator (kosong: seluruh teksnya).
        Tidak ada yang membacakan `prompt`, teksnya adalah apa yang ditampilkan gambar, selama `"seconds"`-nya (1 sampai 60, tanpanya 4 sampai 8 sesuai panjang teksnya).
     6. Memilih suara dan berhenti di situ:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Sunting `"voices"`: `"file"` adalah suara dari `voices/` (`eng/child/female/DaisyStudious.wav`), file audio di sebelah file proyek, atau path ke file lain mana pun, dibersihkan seperti yang dari `--voice`.
        Kosong: dibacakan oleh suara narasi, yaitu entri dengan nama `""`. `"locked": true` mempertahankannya bila usia atau jenis kelamin tokoh berubah.
        `"narrate_speeches": false` menghilangkan apa yang dikatakan suara narasi di dalam sebuah ucapan (`said Alice`): di sana hanya kata-kata para tokoh yang terdengar.
        `"narrate": false` menghilangkan semua narasi.
     8. Menggambar tokoh dan tempat (`--story_step looks`), lalu shot-shotnya (`--story_step images`). `--image_style` memilih gayanya:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` memberi sesuatu yang lain untuk beberapa bab: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Angkanya adalah `"chapter"` dari adegan, nilainya sama dengan milik `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume`, dan `--ambience_volume`.
        Yang tidak ada di sana mengikuti filmnya.
        Tokoh atau tempat punya gambarnya dalam gaya-gaya ini di `"styled"`-nya.
     9. Gambar-gambarnya ada di sebelah file proyek, di `<ebook name>.story_pictures/`. Setiap tokoh, tempat, dan shot punya `"picture"`:
        `"text"` adalah apa yang dibaca model gambar darinya (gaya, penampilan, tempat, dan `"light"` dari adegan ditambahkan ke sebuah shot), `"seed"` angka lain untuk gambar lain, `"file"` bisa berupa gambar Anda sendiri, `"locked": true` mempertahankan yang sudah ada.
        Hanya yang diubah oleh koreksi yang digambar ulang: penampilan baru Alice, dan shot-shot tempat ia terlihat.
        Untuk memberikan gambar Anda bagi tokoh atau tempat sebelum itu, sebuah path sudah cukup: `"picture": "alice.jpg"`, di sebelah file proyek.
     10. Jalankan lagi tanpa `--story_step` untuk buku audio dan filmnya, atau untuk semua langkah sekaligus. `--movie_size` adalah `480p`, `720p`, `1080p`, atau `none` untuk buku audionya saja, `--image_model none` mengeluarkan gambarnya, dan dengan begitu juga filmnya:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` menggerakkan shot tempat seorang tokoh terlihat berbicara, `all` juga yang lainnya. Setiap shot punya `"motion"`:
         `"mode"` adalah `auto`, `speaks`, `moves`, atau `still`, `"text"` apa yang bergerak, dalam bahasa Inggris (kosong: LLM yang menulisnya), `"seed"` angka lain untuk pengambilan lain.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Berikan juga bersama `--story_step images`, untuk membaca dan mengoreksi teks-teks ini sebelum filmnya. Hanya yang berubah yang dibuat ulang:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` menaruh musik di bawah suara, `ambience` bunyi-bunyi tempatnya, `all` keduanya. Berikan bersama `--story_step sounds` untuk menulis dan membuatnya, lalu berhenti di situ.
         Setiap adegan punya `"music"` dan `"ambience"`: `"text"` adalah apa yang dibaca model suara, dalam bahasa Inggris, `"seed"` angka lain untuk versi lain, `"file"` bisa berupa file Anda sendiri, `"on": false`, atau cukup `"music": false`, mengeluarkannya.
         `"music_style"`, `"music_volume"`, dan `"ambience_volume"` (persen) berlaku untuk seluruh film, begitu juga `--music_style`, `--music_volume`, dan `--ambience_volume`, `"chapter_options"` memberi yang lain untuk sebuah bab: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: diunduh saat pertama kali dipakai (2,7 GB untuk yang terkecil) dan dijalankan oleh llama.cpp di GPU Anda, atau dengan lambat di CPU. `--llm_model` memilih yang lain, juga file `.gguf` mana pun.
     Di Mac dengan CPU Intel, llama.cpp tidak punya paket: ia dikompilasi saat pertama kali, 5 sampai 30 menit, dengan `cmake` yang dipasang e2v dan kompiler macOS (`xcode-select --install`).
     LLM lambat di mesin-mesin ini, terutama dengan RAM 8 GB: komputer lain bisa menjadi servernya, lihat di bawah.
   - **Gambar Anda** untuk tokoh dan tempat, JPEG, PNG, atau WebP: LLM melihat masing-masing dan menulis apa yang dilihatnya, dan kata-kata inilah, bukan kata-kata di lembarnya, yang masuk ke prompt setiap shot dengan tokoh atau tempat ini.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` mengambil wajah dan rambut dari gambar Anda untuk seorang tokoh, dan hanya punya kata-kata untuk pakaian dan tempat.
     Satu wajah yang menatap kamera, tidak terlalu jauh, memberi hasil terbaik. Untuk bisa melihat, LLM memerlukan satu file lagi, diunduh saat pertama kali (0,7 GB untuk yang terkecil). File `.gguf` milik Anda memerlukan file `mmproj`-nya di sebelahnya, server Anda sendiri memerlukan model yang membaca gambar: tanpanya, kata-kata di lembar dipakai dan Anda diberi tahu.
   - **Server LLM Anda sendiri** (Ollama, LM Studio, vLLM, API cloud...): `--llm_url`, juga untuk antarmuka web. Teks ebook, serta gambar tokoh dan tempat Anda, dikirim ke server itu.
     Model pertamanya yang dipakai, `--llm_model` memilih yang lain. Kunci API hanya ditaruh di variabel lingkungan, jangan pernah di baris perintah atau di antarmuka: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Model gambar**: `--image_model`, diunduh saat pertama kali dipakai. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) untuk GPU 12 GB atau lebih mempertahankan wajah, pakaian, dan tempat.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) untuk GPU yang lebih kecil atau CPU lebih sederhana.
     Model ini mempertahankan wajah dan rambut setiap tokoh, dari potret yang digambarnya atau dari gambar Anda, dengan [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (tambahan 2,6 GB): gambar ulang potretnya sampai Anda suka, semua shot mengikutinya.
     Pakaian dan tempat hanya mengikuti penampilan yang tertulis, begitu juga dua orang yang terlihat dari jauh, dan tiga orang atau lebih dalam satu shot: wajah mereka akan tercampur.
     Tawa atau teriakan lebih lembut dengan wajah yang dipertahankan. Di CPU 4 inti sebuah gambar memakan waktu sekitar 30 detik dengannya dan 1,5 sampai 4 menit dengan `flux2-klein`: pakai GPU untuk satu novel penuh.
   - **Film**: `--movie_size`, bawaannya 720p. Di CPU 4 inti film dibuat sekitar 6 kali lebih cepat daripada durasinya, `1080p` setengah kecepatannya. Satu jam sekitar 0,5 GB, dan sebanyak itu pula di folder konversi, untuk mengoreksi sebuah kalimat tanpa membuat ulang semuanya.
     Tepi polos yang tersisa di sekeliling lukisan dipotong. Lebar gambar sekitar 1024 piksel: `1080p` adalah film yang lebih mulus, bukan lebih tajam. Shot dari satu adegan yang lebih pendek dari 2 detik berbagi satu gambar.
   - **Gerakan**: `--movie_motion`, bawaannya tidak ada. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (unduhan 24 GB) untuk tokoh yang berbicara, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) untuk shot lainnya, di GPU 12 GB atau lebih, dan RAM 32 GB: keduanya membaca suara dan teks dengan model 18 GB, yang dipindah ke disk bila memori kurang.
     Di CPU bisa berjalan tetapi memakan waktu sekitar satu jam per detik film.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Sebuah ucapan berdurasi minimal 4,7 detik bagi modelnya, bahkan satu kata saja. Shot yang tidak bisa dibuat tetap memakai zoom lambatnya, film tidak pernah berhenti karenanya.
     Hasil bicaranya terbaik dengan satu orang di gambar: dengan dua orang, yang lain mungkin ikut menggerakkan bibirnya, pilih `still` atau `moves` untuk shot ini.
   - **Suara**: `--movie_sound`, bawaannya tidak ada. Musiknya berasal dari model selingan (`--interlude_model`), dari suasana hati adegan: adegan-adegan dalam satu bab dengan suasana hati yang sama berbagi satu musik.
     Suasananya berasal dari [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (unduhan 4,5 GB), dari tempat dan waktunya. Keduanya mengecil sebelum seseorang berbicara lalu kembali sesudahnya, dan memberi tempat untuk selingan.
     Dalam adegan yang panjang musiknya sesekali beristirahat. Di CPU 4 inti perkirakan sekitar 2 menit untuk masing-masing, yang sama dibuat sekali saja.
     Hanya film yang memilikinya, buku audio tetap apa adanya. Semuanya ada di `<ebook name>.story_sounds/`. Suara yang tidak bisa dibuat dilewatkan, film tidak pernah berhenti karenanya.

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
pemisah suara, musik selingan, LLM, model gambar dan model video papan cerita, paket argos-translate, data tesseract, jieba, dan suara-suara) ke dalam satu folder yang disusun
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
### Mengubah satu bab papan cerita menjadi video: `tools/chapter2video/chapter2video.py` (prototipe)
Membuat film dari satu bab [storyboard](#storyboard) tanpa mengonversi seluruh ebook, untuk mencoba suara dan gambar dengannya: satu suara per tokoh, satu gambar per shot dengan zoom atau pan lambat, subtitle yang bisa dimatikan.
Ia membaca `<ebook name>.story.json`, sudah dikoreksi atau belum: siapa yang berbicara, shot-shotnya, dan apa yang ditampilkan berasal dari sana.
Model dan paket diunduh saat pertama kali dipakai.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Film disusun seperti film seluruh ebook, setiap gambar berganti saat shotnya dimulai.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - Sekali jalan: bila diberi ebook dan bukan papan cerita, ia meminta e2v menulis papan ceritanya dahulu (seluruh ebook dibaca).
   - Untuk mengoreksi pembicara, shot, atau penampilan, sunting papan cerita di antarmuka web atau dengan tangan, juga apa yang dibaca model gambar (`"picture"`).
     Suaranya ada di `voices.json`, di folder kerja (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` menulis keduanya lalu berhenti. Jalankan perintah yang sama lagi dan hanya yang mengikuti sebuah koreksi yang dikerjakan ulang.
   - Gambar yang dikoreksi digambar ulang sendiri. Suara, pembicara, atau kalimat yang dikoreksi membuat seluruh bab diucapkan ulang.
   - Suara atau teks bahasa Inggris yang Anda koreksi tetap ada sampai lembar atau shot asalnya berubah di papan cerita.
   - Tokoh dengan `"keep": false` tidak digambar dan tidak diberi suara. Orang yang tidak dinamai papan cerita (`?`) dibacakan oleh narator.
   - Shot yang lebih pendek dari `--min_shot` detik berbagi gambar dengan tetangganya di adegan itu.
   - **Kecepatan**: di 4 inti CPU, bab berisi 110 kata (video 1 menit) memakan 8 menit untuk papan cerita, 2 sampai 3 untuk teks bahasa Inggris, 5 untuk suara (XTTS), dan 20 sampai 30 detik per gambar dengan `dreamshaper-lcm`; `flux2-klein` memerlukan 1,5 sampai 4 menit untuk masing-masing.
     GPU adalah jalan yang tepat untuk bab sungguhan.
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