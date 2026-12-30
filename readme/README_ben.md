<a id="ebook2videobook"></a>
# 📚 ই-বুক থেকে অডিওবুক (E2V)
> [!NOTE]
**Early development: ebook2videobook turns an ebook into a movie, see [Storyboard of the movie](#storyboard).**<br>
It starts from [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, by Drew Thomasson and its contributors (Apache 2.0),<br>
and still does all that ebook2audiobook does: ebook to audiobook. Most of what is below describes that.<br>
Not on PyPI nor Docker Hub yet: install it from this repo and build the Docker image locally.

অধ্যায় ও মেটাডেটা সহ ই-বুক থেকে অডিওবুকে রূপান্তরকারী CPU/GPU কনভার্টার<br/>
উন্নত TTS ইঞ্জিন ইত্যাদি ব্যবহার করে।<br/>
ভয়েস ক্লোনিং এবং 1696 টি ভাষা সমর্থন করে!
> [!IMPORTANT]
**এই টুলটি কেবল DRM-মুক্ত, বৈধভাবে অর্জিত ই-বুকের সাথে ব্যবহারের জন্য তৈরি করা হয়েছে।** <br>
লেখকগণ এই সফটওয়্যারের কোনো অপব্যবহার বা তা থেকে উদ্ভূত কোনো আইনি পরিণতির জন্য দায়ী নন। <br>
এই টুলটি দায়িত্বের সাথে এবং সমস্ত প্রযোজ্য আইন মেনে ব্যবহার করুন।

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Ebook2videobook ডেভেলপারদের সমর্থন করার জন্য ধন্যবাদ!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### স্থানীয়ভাবে চালান
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)নির্দেশাবলী
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### দূরবর্তীভাবে চালান
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### গ্রাফিকাল ইন্টারফেস (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>ওয়েব GUI-এর ছবি দেখতে ক্লিক করুন</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## ডেমো

**নতুন ডিফল্ট ভয়েসের ডেমো**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>আরও ডেমো</summary>

**ASMR ভয়েস** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**বৃষ্টির দিনের ভয়েস**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**স্কারলেট ভয়েস**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**ডেভিড অ্যাটেনবরো ভয়েস** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**উদাহরণ**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## সূচিপত্র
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
## বৈশিষ্ট্য
- 🔧 **TTS ইঞ্জিন সমর্থিত**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **একাধিক ফাইল ফরম্যাট রূপান্তর করুন**: , , , , , , , , , , , , , , , , , , , , , , `.epub` `.mobi` `.azw3` `.fb2` `.lrf` `.rb` `.snb` `.tcr` `.pdf` `.txt` `.rtf` `.doc` `.docx` `.html` `.odt` `.azw` `.tiff` `.tif` `.png` `.jpg` `.jpeg` `.bmp` `.zip`
- 💻 সংক্ষিপ্ত টেক্সট সরাসরি অডিওতে রূপান্তর করার জন্য **টেক্সট এরিয়া**
- 🔍 ছবি হিসেবে টেক্সট পৃষ্ঠা সহ ফাইলের জন্য **OCR স্ক্যানিং**
- 🔊 **উচ্চমানের টেক্সট-টু-স্পিচ**, প্রায় রিয়েল-টাইম থেকে প্রায় বাস্তব ভয়েস পর্যন্ত
- 🗣️ আপনার নিজের ভয়েস ফাইল ব্যবহার করে **ঐচ্ছিক ভয়েস ক্লোনিং**
- 🌐 **1696 টি ভাষা সমর্থন করে** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **কম সম্পদ-বান্ধব** — **2 GB RAM / 1 GB VRAM (ন্যূনতম)**-এ চলে
- 🎵 **অডিওবুক আউটপুট ফরম্যাট**: mono or stereo , , , , , , , , , `aac` `flac` `mp3` `m4b` `m4a` `mp4` `mov` `ogg` `wav` `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct and lock before the movie ([see below](#storyboard))
- 🎬 **Movie of the ebook** (`mp4`), made with the audiobook: the pictures of the shots in slow motion, or set in motion by a video model with the lips on the voice (GPU), the voices, the chapters and the subtitles ([see below](#storyboard))
- 🧠 **SML ট্যাগ সমর্থিত** — বিরতি, থামা, ভয়েস পরিবর্তন ইত্যাদির সূক্ষ্ম নিয়ন্ত্রণ () [see below](#sml-tags-available)
- 🧩 আপনার নিজের প্রশিক্ষিত মডেল ব্যবহার করে **ঐচ্ছিক কাস্টম মডেল** (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ E2V টিম দ্বারা প্রশিক্ষিত **ফাইন-টিউন করা প্রিসেট মডেল** <br/>
     (আপনার অতিরিক্ত ফাইন-টিউন করা মডেলের প্রয়োজন হলে, অথবা অফিসিয়াল প্রিসেট তালিকায় আপনার মডেল শেয়ার করতে চাইলে আমাদের সাথে যোগাযোগ করুন) <i> </i>


<a id="hardware-requirements"></a>
##  হার্ডওয়্যার প্রয়োজনীয়তা
- RAM ন্যূনতম 2GB, 8GB প্রস্তাবিত।
- VRAM ন্যূনতম 1GB, 4GB প্রস্তাবিত।
- windows-এ চালানোর সময় ভার্চুয়ালাইজেশন সক্ষম (শুধুমাত্র Docker)।
- CPU, XPU (intel, AMD, ARM)*।
- CUDA, ROCM, JETSON
- এমপিএস (অ্যাপল সিলিকন সিপিইউ)

*<i> আধুনিক TTS ইঞ্জিন CPU-তে খুব ধীর, তাই YourTTS, Tacotron2 ইত্যাদির মতো নিম্নমানের TTS ব্যবহার করুন।</i>

<a id="supported-languages"></a>
## সমর্থিত ভাষা
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## সমর্থিত ই-বুক ফরম্যাট
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **সেরা ফলাফল**: স্বয়ংক্রিয় অধ্যায় শনাক্তকরণের জন্য `.epub` বা `.mobi`

<a id="output-and-process-formats"></a>
## আউটপুট ও প্রক্রিয়াকরণ ফরম্যাট
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- প্রক্রিয়াকরণ ফরম্যাট lib/conf.py-তে পরিবর্তন করা যায়

## উপলব্ধ SML ট্যাগ
- `[break]` — নীরবতা (এলোমেলো পরিসর **0.3–0.6 sec.**)
- `[pause]` — নীরবতা (এলোমেলো পরিসর **1.0–1.6 sec.**)
- `[pause:N]` — নির্দিষ্ট বিরতি (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — switch voice from default or selected voice from GUI/CLI. `[voice:none]...[/voice]` — the built-in voice of the model, if any
- `[prompt]...[/prompt]` — the text is not read, it is the prompt of a picture of the movie, and of its motion. `[prompt:N]...[/prompt]` — the same, on screen for **N sec.**
- `[emotion:sadness]...[/emotion]` — শুধুমাত্র Zonos2 এবং Zonos3-এর জন্য: একটি অনুচ্ছেদের আবেগ (আনন্দ, দুঃখ, ঘৃণা, ভয়, বিস্ময়, রাগ, অন্যান্য, নিরপেক্ষ; Zonos3-এর ক্ষেত্রে শান্ত, বিভ্রান্তও); `[emotion:sadness=0.7,neutral=0.3]`-এর মতো একটি মিশ্রণ; অন্যান্য ইঞ্জিন এটি উপেক্ষা করে

**আপনার ই-বুকে স্বয়ংক্রিয়ভাবে SML যোগ করার জন্য নিবেদিত আমাদের অন্য রেপোটি দেখুন -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**ইনস্টলেশন বা বাগ সমস্যা পোস্ট করার আগে, খোলা ও বন্ধ সমস্যার ট্যাবে সাবধানে অনুসন্ধান করুন<br>
এটা নিশ্চিত করতে যে আপনার সমস্যাটি ইতিমধ্যে নেই।**

>[!NOTE]
**EPUB ফরম্যাটে অধ্যায়, অনুচ্ছেদ, ভূমিকা ইত্যাদি কী তা সংজ্ঞায়িত করার কোনো মানক কাঠামো নেই।<br>
তাই আপনাকে প্রথমে ম্যানুয়ালি সেই সমস্ত টেক্সট সরিয়ে ফেলতে হবে যা আপনি অডিওতে রূপান্তর করতে চান না।**


<a id="instructions"></a>
### নির্দেশাবলী
1. **রিপোজিটরি ক্লোন করুন**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **ebook2videobook ইনস্টল / চালান**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>MacOS ব্যবহারকারীদের জন্য নোট: অনুপস্থিত প্রোগ্রাম ইনস্টল করতে homebrew ইনস্টল করা হয়।</i>
     
   - **Mac লঞ্চার**  
     `Mac Ebook2Videobook Launcher.command`-এ ডাবল ক্লিক করুন


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     অথবা
     `ebook2videobook.cmd`-এ ডাবল ক্লিক করুন

     <i>Windows ব্যবহারকারীদের জন্য নোট: প্রশাসক অনুমতি ছাড়াই অনুপস্থিত প্রোগ্রাম ইনস্টল করতে scoop ইনস্টল করা হয়।</i>
   
1. **ওয়েব অ্যাপ খুলুন**: ওয়েব অ্যাপে প্রবেশ করতে এবং ই-বুক রূপান্তর করতে টার্মিনালে প্রদত্ত URL-এ ক্লিক করুন। `http://localhost:7860/`
2. **পাবলিক লিঙ্কের জন্য**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (সমস্ত OS, শুধুমাত্র একবার ইনস্টল করা হয়েছে এবং এর python_env ফোল্ডারের পাইথন সহ)

> [!IMPORTANT]
**যদি স্ক্রিপ্ট বন্ধ করে আবার চালানো হয়, তাহলে আপনাকে আপনার Gradio GUI ইন্টারফেস রিফ্রেশ করতে হবে<br>
যাতে ওয়েব পৃষ্ঠাটি নতুন কানেকশন সকেটে পুনরায় সংযুক্ত হতে পারে।**

<a id="pip-install"></a>
### pip / pipx দিয়ে ইনস্টল করুন
রিপো ক্লোন না করে, ebook2videobook ইনস্টল এবং চালু করার আরেকটি উপায়: pip `ebook2videobook` কমান্ড ইনস্টল করে<br>
(সমস্ত অপারেটিং সিস্টেম, যে কোনও python 3.8+)। উপরের লঞ্চ স্ক্রিপ্ট সহ ক্লোন করা রিপো একইভাবে কাজ করে চলেছে।

1. **Install the command** from this repo (not on PyPI yet)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   অথবা UV সহ
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   অথবা পিপ দিয়ে
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **ebook2videobook ইনস্টল করুন / চালান**, লঞ্চ স্ক্রিপ্টের মতো একই বিকল্পগুলি সহ:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   যদি কমান্ডটি না পাওয়া যায় (pip-এর স্ক্রিপ্ট ফোল্ডারটি আপনার PATH-এ না থাকে): `python -m ebook2videobook`

- প্রথমবার চালু করার সময় ebook2videobook-কে `~/ebook2videobook`-এ (Windows-এ `%USERPROFILE%\ebook2videobook`-এ) কপি করা হয় এবং সেখানেই এটি ইনস্টল করা হয়<br>
  তার লঞ্চ স্ক্রিপ্ট সহ, ঠিক যেমনটা `./ebook2videobook.command` বা `ebook2videobook.cmd` করবে।
- অন্য কোনও ফোল্ডার ব্যবহার করতে, প্রথমবার চালু করার আগে `E2V_HOME` সেট করুন এবং পরবর্তী বারগুলির জন্য এটি সেট করা রাখুন<br>
  (অর্থাৎ Linux/MacOS-এ `export E2V_HOME=/data/ebook2videobook`, তারপর Windows-এ একটি নতুন টার্মিনাল `setx E2V_HOME D:\ebook2videobook`)।<br>
  এর পাথ ছোট রাখুন: Linux/MacOS-এ সর্বোচ্চ 98টি অক্ষর, Windows-এ 179টি, দেখুন [Common Issues](#common-issues)।
- এই ফোল্ডারটি একটি সাধারণ ebook2videobook ফোল্ডার: `./ebook2videobook.command` (`./e2v.sh`) এবং `ebook2videobook.cmd` (`e2v.cmd`) এটিতেও কাজ করে।
- যদি সেই ফোল্ডারে ইতিমধ্যেই একটি ক্লোন করা বা ডাউনলোড করা ebook2videobook থাকে, তাহলে এটি যেমন আছে তেমনই চালু করা হয় এবং pip এটি কখনও পরিবর্তন করে না।
- `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` এবং `--output_dir`<br>-কে দেওয়া আপেক্ষিক পাথগুলি
  যে ফোল্ডারে আপনি কমান্ডটি টাইপ করেন সেখান থেকে পড়া হয়।
- আপনাকে আপনার venv বা conda env নিষ্ক্রিয় করতে হবে না: ebook2videobook সবসময় তার নিজস্ব `python_env`-এ চলে।
- **ডকার**: `ebook2videobook --script_mode build_docker` (ঐচ্ছিকভাবে `--docker_mode compose` বা `--docker_mode podman` সহ)<br>
  সেই ফোল্ডার থেকে ইমেজ তৈরি করে। এটি সেই ফোল্ডার থেকেও প্রিন্ট করে এমন `docker run` / `docker compose` কমান্ডগুলি চালান:<br>
  তাদের `./ebooks`, `./audiobooks`... মাউন্ট এবং কম্পোজ ফাইলগুলি এটির সাপেক্ষে। ইমেজ একই বিকল্পগুলি গ্রহণ করে,<br>
  কন্টেনারের (`/app/...`) ভেতরের পাথ সহ, [Docker](#docker) দেখুন।
- **আপডেট**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` বা `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  পরবর্তী শুরুতে অ্যাপ ফাইলগুলি আপডেট করা হয় এবং `python_env`, মডেল, ভয়েস, অডিওবুক এবং আপনি ফোল্ডারে যোগ করা যে কোনও কিছু সংরক্ষিত থাকে।
- **আনইনস্টল করুন**: শুধুমাত্র `pip uninstall`, `pipx uninstall` বা `uv tool uninstall` কমান্ডটি সরিয়ে দেয়:<br>
  ফোল্ডারটি এবং এর গিগাবাইট মডেলগুলি রয়ে যায়। প্রথমে কমান্ডটি ব্যবহার করে ebook2videobook আনইনস্টল করুন:
  1. আপনার অডিওবুকগুলিকে ফোল্ডারের `audiobooks` সাবফোল্ডার থেকে সরিয়ে আনুন: ফোল্ডারের সমস্ত কিছু মুছে ফেলা হবে।
  2. `ebook2videobook --uninstall`<br>
     এটি ফোল্ডারের আনইনস্টলার চালায়, যা আপনাকে নিশ্চিত করতে বলে এবং তারপর শর্টকাটগুলি, এর দ্বারা ইনস্টল করা প্রোগ্রামগুলি সরিয়ে দেয়<br>
     (`.installed`-এ তালিকাভুক্ত) এবং ফোল্ডারের বিষয়বস্তু, তারপর এটি ফোল্ডারটি মুছে ফেলে।
  3. `ebook2videobook` নিজেই সরানোর জন্য এটি যে কমান্ডটি সর্বশেষ প্রিন্ট করে সেটি চালান, যা আপনি কীভাবে এটি ইনস্টল করেছেন তার উপর নির্ভর করে:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` বা `pip uninstall ebook2videobook`।
  4. আপনি যদি Docker ইমেজ তৈরি করে থাকেন: `docker rmi ebook2videobook:<tag>` এবং `docker volume rm e2v_venvs`<br>
     (Podman-এর সাথে: `podman rmi localhost/ebook2videobook:<tag>` এবং `podman volume rm e2v_venvs`)।

<a id="basic-usage"></a>
### প্রাথমিক ব্যবহার
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx ইনস্টল করুন** (সব অপারেটিং সিস্টেম)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: আপনার ই-বুক ফাইলের পথ
  - **[--voice]**: ভয়েস ক্লোনিং ফাইল পথ (ঐচ্ছিক)
  - **[--language]**: ISO-639-3-তে ভাষা কোড (অর্থাৎ: ইতালীয়র জন্য ita, ইংরেজির জন্য eng, জার্মানের জন্য deu...)।<br>
    ডিফল্ট ভাষা হল eng এবং ./lib/lang.py-তে সেট করা ডিফল্ট ভাষার জন্য --language ঐচ্ছিক।<br>
    ২ অক্ষরের ISO-639-1 কোডও সমর্থিত।


<a id="example-of-custom-model-zip-upload"></a>
###  কাস্টম মডেল Zip আপলোডের উদাহরণ
  (প্রয়োজনীয় মডেল ফাইলসহ একটি .zip ফাইল হতে হবে। XTTSv2-এর উদাহরণ: config.json, model.pth, vocab.json এবং ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>নোট: আপনার কাস্টম মডেলের ref.wav সবসময় রূপান্তরের জন্য নির্বাচিত ভয়েস</i>
     
- **<custom_model_path>**: `model_name.zip` ফাইলের পথ,
      যাতে (tts ইঞ্জিন অনুযায়ী) সমস্ত বাধ্যতামূলক ফাইল থাকতে হবে<br>
      (দেখুন ./lib/models.py)।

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

### ব্যবহারযোগ্য সব প্যারামিটারের তালিকাসহ বিস্তারিত নির্দেশিকা
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx ইনস্টল করুন** (সব অপারেটিং সিস্টেম)
     ```bash
     ebook2videobook --help
     ```
   - **অথবা সব OS-এর জন্য**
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

নোট: gradio/gui মোডে, চলমান রূপান্তর বাতিল করতে, কেবল ই-বুক আপলোড উপাদানের [X]-এ ক্লিক করুন।
টিপ: যদি একটু বেশি বিরতির প্রয়োজন হয়, তাহলে ৩ সেকেন্ডের জন্য '[pause:3]' যোগ করুন ইত্যাদি।

<a id="docker"></a>
### Docker
1. **রিপোজিটরি ক্লোন করুন**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **কন্টেইনার বিল্ড করুন**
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
4. **কন্টেইনার চালান:**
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
- নোট: Docker-এ MPS উন্মুক্ত নয়, তাই CPU ব্যবহার করতে হবে
- দ্রষ্টব্য: নামযুক্ত ভলিউম `e2v_venvs` TTS ইঞ্জিনগুলিকে তাদের নিজস্ব venv-এ ইনস্টল করা রাখে (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS ইত্যাদি)
  কন্টেইনারের প্রতিটি রানের মধ্যে সংরক্ষণ করে, তাই প্রতিবার আবার ইনস্টল করতে হয় না। সেগুলো রিসেট করতে: `docker volume rm e2v_venvs`

<a id="tools"></a>
## টুলস
স্বতন্ত্র টুল, যা e2v-এর নিজস্ব Python (`python_env`, e2v প্রথমবার চালু করার সময় তৈরি হয়) দিয়ে চলে।

<a id="preload-models"></a>
### অফলাইন ইনস্টলের জন্য মডেল আগেভাগে ডাউনলোড: `tools/preload_models.py`
e2v যে সব মডেল ব্যবহার করে (TTS ইঞ্জিন ও তাদের ফাইন-টিউন, ভয়েস রূপান্তর, stanza, pyannote, demucs,
voice isolator, music interludes, the LLM, the image model and the video models of the storyboard, argos-translate packages, tesseract data, jieba, and the voices) into one folder laid out
হুবহু `./models`-এর মতো, যেমন একটি USB ড্রাইভ। অফলাইন মেশিনে সেই ফোল্ডারটি e2v-এর `./models`-এ কপি করুন
এবং তার পাশে লেখা `voices` ফোল্ডারটি e2v-এর `./voices`-এ।
প্রতিটি সম্পন্ন কাজ `<models_dir>/.e2a_downloads.json`-এ লিপিবদ্ধ হয়: আবার চালালে সম্পন্ন কাজগুলো বাদ দেওয়া হয় এবং
বাধাপ্রাপ্ত কাজগুলো (ctrl-c, ক্র্যাশ, খুলে ফেলা ড্রাইভ) তাদের আংশিক ফাইল মুছে আবার শুরু করা হয়।
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` কিছু ডাউনলোড না করেই কাজগুলো ও তাদের অবস্থা (সম্পন্ন, বাধাপ্রাপ্ত, অপেক্ষমাণ) তালিকাভুক্ত করে।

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
### e2v-এর বাইরে ইবুক অনুবাদ: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
EPUB/AZW3 ফাইল, একটি পুরো ফোল্ডার (এর সাবফোল্ডারের জন্য `-r`) বা পাথের একটি তালিকা (`@list.txt`)
অফলাইনে অনূদিত ইবুকে রূপান্তর করে, এই ফাইলে থাকা Argos Translate calibre প্লাগইন দিয়ে:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`। অডিওবুক রূপান্তর থেকে স্বাধীন: এটি শুধু ইবুক লেখে।
এর জন্য calibre প্রয়োজন (যা e2v-এর জন্য আগে থেকেই দরকার) এবং এটি e2v-এর `python_env` ও argos-translate প্যাকেজে চলে:
e2v ইতিমধ্যে যে ভাষা-জোড়া ব্যবহার করে তা আবার ডাউনলোড হয় না, অনুপস্থিত জোড়া প্রথম ব্যবহারে ডাউনলোড হয়।
প্লাগইনটি প্রথম ব্যবহারে e2v-এর নিজস্ব calibre প্রোফাইলে (`./run`) ইনস্টল হয়, আপনার calibre অপরিবর্তিত থাকে।
`--to fra,ara,spa` একসাথে কয়েকটি ভাষায় অনুবাদ করে, প্রতি ভাষায় একটি ইবুক, আর `--to all` উৎস যে সব
ভাষায় পৌঁছায় তার প্রতিটিতে (`--from`, নইলে প্রতিটি বইয়ের নিজস্ব ভাষা; `--no_download` দিলে কেবল ইনস্টল করা ভাষা-জোড়া)।
`--list --from eng` সেই ভাষাগুলোর তালিকা দেখায় যেগুলোতে ইংরেজি থেকে অনুবাদ হয় (ইনস্টল করা, ডাউনলোডযোগ্য, অথবা অন্য উৎস ভাষার জন্য
ইংরেজির মাধ্যমে)।
calibre-এর `ebook-convert` যে অন্যান্য ফরম্যাট পড়ে (PDF, DOCX, MOBI, TXT, ...) সেগুলো প্রথম ভাষার আগে
একবার EPUB-এ রূপান্তরিত হয় এবং EPUB হিসেবে অনূদিত হয়: যখন তাতে কোনো ভাষা উল্লেখ থাকে না, যেমন PDF ও TXT-এ প্রায়ই হয়, তখন `--from` প্রয়োজন।
`-o` বা `--output_dir` ছাড়া প্রতিটি অনুবাদ তার বইয়ের পাশে `<name>.<lang>.<ext>` নামে সংরক্ষিত হয়,
এবং যে বইয়ের অনুবাদ আগে থেকেই আছে তা বাদ দেওয়া হয় (আবার অনুবাদ করতে `--overwrite`)।
`tools/` ফোল্ডারের লঞ্চারগুলো `python_env` দিয়ে `tools/translate_ebook/translate_ebook.py` চালায়, কিছু সক্রিয় করতে হয় না,
যেকোনো ফোল্ডার থেকে (আপেক্ষিক পাথ যেখান থেকে চালু করা হয় সেখান থেকে ধরা হয়):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - অথবা সরাসরি `python_env`-এর Python দিয়ে: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`)। অন্য কোনো Python দিয়ে চালু করলে,
     স্ক্রিপ্টটি নিজেকে `python_env`-এর Python দিয়ে আবার চালু করে।
   - **Docker**: এটি e2v কন্টেইনারের ভেতরে চালান, যেমন `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     কন্টেইনার থেকে দেখা পাথসহ।
   - **গতি**: argostranslate নিজস্ব ডিফল্ট সেটিংসে চলে (CTranslate2 থ্রেড ও দ্রুততম কম্পিউট টাইপ বেছে নেয়,
     CPU-তে int8), e2v-এর float32-এ 1 থ্রেডে নয়। এগুলো বদলাতে `ARGOS_INTRA_THREADS` বা `ARGOS_COMPUTE_TYPE` সেট করুন।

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
### ভুল-ত্রুটি আছে কিনা তা দেখতে একটি অডিওবুক পরীক্ষা করুন: `tools/check_audiobook_hallucinations.py`
একটি সম্পূর্ণ হওয়া e2v অডিওবুকের সেইসব বাক্য তালিকাভুক্ত করে যা তাদের টেক্সট বলে না: অস্পষ্ট শব্দ, একটি শব্দ বা একটি বাক্যাংশ দুবার বলা হয়েছে
অথবা বাদ দেওয়া হয়েছে, টেক্সটের আগে বা পরে অস্পষ্টভাবে বলা হয়েছে, একটি বাক্য তার টেক্সটের জন্য অত্যন্ত দীর্ঘ বা অত্যন্ত ছোট (XTTS এবং অন্যান্য
অটোরেগ্রসিভ ইঞ্জিনগুলি মাঝে মাঝে এটি করে)। শুধুমাত্র রিপোর্ট করুন: অডিওবুকটি পরিবর্তন করা হয়নি, আপনি ঠিক করবেন কোনটা আবার করতে হবে।
এটি প্রতিটি অডিওবুকের পাশে থাকা `.vtt` e2v লেখাটি পড়ে (প্রতিটি বাক্যের জন্য একটি করে কিউ), প্রতিটি বাক্যকে
`facebook/mms-1b-all` (1162টি ভাষা, প্রায় 4 GB, প্রথম ব্যবহারের সময় `./models/tts`-এ ডাউনলোড করা হয়) এবং
উভয় পাঠ্যের অক্ষর, রোমানাইজ করা, তাই যে কোনও লিপি কাজ করে। সীমাগুলি বইটির কাছ থেকেই আসে (এর সমস্ত
বাক্য), নাম বা একটি কঠিন পাঠ্য সেগুলি পুরো বইয়ের জন্য উত্থাপন করে যখন একটি বিভ্রম বিশেষভাবে লক্ষণীয় হয়।
১০টি অক্ষরের কম বাক্য এবং যেগুলিতে এখনও সংখ্যা রয়েছে সেগুলি শুধুমাত্র দৈর্ঘ্যের পরীক্ষা করা হয়, যেমনটি MMS-এর অজানা ভাষার ক্ষেত্রেও করা হয়।
5টি বা তার বেশি অক্ষরের একটি অনুপস্থিত শব্দ ধরা পড়ে (XTTS বাক্যে 19টি শব্দই পড়া হয় যেখানে একটি শব্দ বাদ দেওয়া হয়েছে), একবার একটি সংক্ষিপ্ত উইন্ডোতে
এর চারপাশের অডিও থেকে বোঝা যায় যে এটি সেখানে নেই: শনাক্তকারী একটি দীর্ঘ বাক্যের শুরুতে বা শেষে একটি শব্দ বাদ দেয়
যা এটি নিজে থেকেই শোনে। 3 বা 4 অক্ষরের একটি অনুপস্থিত শব্দ বেশিরভাগ ক্ষেত্রেই হয় না: ভালো অডিওতেও শনাক্তকারী ছোট শব্দ বাদ দেয়।
প্রতিটি চিহ্নিত বাক্য খুঁজে পাওয়ার সাথে সাথে প্রিন্ট করা হয়, সেগুলি সব আবার শেষে একটি টেবিলে, তাদের ব্লক এবং
বাক্য সংখ্যাগুলি যেমন e2v সেগুলি সংখ্যায় প্রকাশ করে (0 থেকে)। প্রতিটি বাক্যের সাথে তার সমস্যা, তার টেক্সট, তার বদলে যা শোনা গিয়েছিল এবং
এর পরিমাপ `<audiobook>.hallucinations.json`-এ সেভ করা হয়। এটি চলার সময়, একটি বাক্যের বিচার করা হয় তার আগের বাক্যগুলির উপর ভিত্তি করে
এটি, পুরো বইয়ের সারণী: আগে মুদ্রিত একটি বাক্য শেষে মুছে ফেলা যেতে পারে, সারণীর নিচের লাইনটি তাই বলে। সংখ্যাগুলি `.vtt` থেকে আসে (e2v প্রতিটি কিউকে `block <n> sentence <n>` নামে চিহ্নিত করে); এর আগে তৈরি একটি অডিওবুকে,
ব্লকগুলি এর অধ্যায়গুলি থেকে গণনা করা হয়, রূপান্তরের বাইরে থাকা একটি ব্লকের পরে।
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - একটি ফোল্ডার এতে থাকা প্রতিটি অডিওবুক পরীক্ষা করে যার `.vtt` আছে (একটি বিভক্ত অডিওবুকের সমস্ত অংশ)।
   - একটি অনুবাদিত বইয়ের জন্য `--language` প্রয়োজন: এর ভাষা ট্যাগটি ইবুকের ভাষা বজায় রাখে।
   - **ডিভাইস**: `--device` e2v-এর নামগুলি নেয়, `cpu`, `cuda`, `rocm`, `xpu`, `mps` বা `jetson` (অর্ধ-নির্ভুলতা
     GPU-গুলি কিন্তু MPS)। ডিফল্টরূপে এটি সেইটি যার জন্য e2v ইনস্টল করা হয়েছিল, এবং যখন সেটি ব্যবহার করা যায় না তখন cpu।
   - **গতি**: ৭.৬ মিনিটের অডিওতে ৪টি CPU কোরে ২.৩ থেকে ৫.৪ মিনিট সময় লেগেছে, একটি সম্পূর্ণ বইয়ের জন্য GPU-ই একমাত্র উপায়।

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
## ক্লোনড ভয়েসেস
আপনি সমর্থিত যে কোনও অডিও ফর্ম্যাটে যে কোনও ভয়েস অডিও আপলোড করতে পারেন, আদর্শ সময়কাল প্রায় 1 থেকে 5 মিলিয়ন ।
রেকর্ডিংয়ে শোরগোলের পটভূমি বা মিউজিক বাজছে কিনা তা বিবেচ্য নয় — E2V আপনার জন্য ভয়েস পরিষ্কার করবে ।
ব্যাকগ্রাউন্ডটি ডিফল্টরূপে demucs (htdemucs) দ্বারা বা [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator) দ্বারা সরানো হয়
`lib/conf.py`-এ `default_voice_separation_engine = 'voice_isolator'` সহ audio.cpp-তে (যদি এটি চলতে না পারে তাহলে demucs নিয়ন্ত্রণ নেয়)।

বিল্ট-ইন ক্লোনড ভয়েস লিস্ট মূলত ইংরেজিতে । আপনার যদি অন্য ভাষায় কণ্ঠের প্রয়োজন হয় তবে আনুষ্ঠানিকভাবে
তালিকায় যোগ করা হয়েছে, অনুগ্রহ করে আমাদের সাথে যোগাযোগ করুন এবং পর্যালোচনার পরে আমরা সেগুলি যোগ করব ।

<a id="fine-tuned-tts-models"></a>
## ফাইন-টিউন করা (fine-tuned) TTS মডেল
<a id="fine-tune-your-own-tts-model"></a>
#### আপনার নিজস্ব টিটিএস মডেলটি সুর করুন

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### প্রশিক্ষণ ডেটার শব্দ অপসারণ

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### ফাইন-টিউন করা TTS মডেলের সংগ্রহ

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

কাস্টম XTTSv2 মডেলের জন্য, ভয়েসের একটি রেফারেন্স অডিও ক্লিপ বাধ্যতামূলক:

## আপনার নিজের Ebook2Videobook কাস্টমাইজেশন
আপনি যে সেটিংস চান তা যোগ বা অপসারণ করতে libs/conf.py অবাধে পরিবর্তন করতে পারেন। আপনি যদি এটি করার পরিকল্পনা করেন, তাহলে কেবল
মূল conf.py-এর একটি কপি তৈরি করুন যাতে প্রতিটি ebook2videobook আপডেটে আপনি আপনার পরিবর্তিত conf.py ব্যাকআপ করতে এবং মূলটি
ফিরিয়ে রাখতে পারেন। আপনাকে models.py-এর জন্যও একই প্রক্রিয়া পরিকল্পনা করতে হবে। আপনি যদি আপনার নিজের কাস্টম মডেলকে
একটি অফিসিয়াল ফাইন-টিউন করা ebook2videobook মডেল বানাতে চান, তাহলে অনুগ্রহ করে আমাদের সাথে যোগাযোগ করুন এবং আমরা এটি প্রিসেট তালিকায় যোগ করব।

<a id="reverting-to-older-versions"></a>
## পুরোনো সংস্করণে ফিরে যাওয়া
রিলিজগুলো পাওয়া যাবে -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## সাধারণ সমস্যা:
- আমার NVIDIA/ROCm/XPU/MPS GPU শনাক্ত হচ্ছে না?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU ধীর (সার্ভার smp CPU-তে ভালো) যখন GPU প্রায় রিয়েল-টাইম রূপান্তর করতে পারে।
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (তবে এতে zero-shot ভয়েস ক্লোনিং নেই, এবং এগুলি Siri মানের ভয়েস, কিন্তু cpu-তে অনেক দ্রুত)।
- "আমার নির্ভরতা সংক্রান্ত সমস্যা হচ্ছে" - কেবল docker ব্যবহার করুন, এটি সম্পূর্ণ স্বয়ংসম্পূর্ণ এবং এর headless মোড আছে,
   আরও তথ্যের জন্য docker run কমান্ডের শেষে `--help` প্যারামিটার যোগ করুন।
- "আমার কাটা অডিওর সমস্যা হচ্ছে!" - অনুগ্রহ করে এই বিষয়ে একটি ISSUE তৈরি করুন,
   আমরা প্রতিটি ভাষা বলি না এবং বাক্য বিভাজন যুক্তি ফাইন-টিউন করতে ব্যবহারকারীদের পরামর্শ প্রয়োজন।😊
- "এই ebook2videobook ফোল্ডারের পাথটি অত্যন্ত দীর্ঘ", অথবা piper কি `Error processing file '.../phontab'`-এর সঙ্গে থেমে যায়?
   পাইপার তার espeak-ng ডেটা `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br> থেকে পড়ে
   (Windows-এ `python_env\Lib\site-packages\piper\espeak-ng-data`) এবং এটি ১৫৯ বাইটের (Windows-এ ২২৯) বেশি খুলতে পারে না,<br>
   তাই ফোল্ডারের পাথটি নিজেই Linux/MacOS-এ সর্বোচ্চ 98টি অক্ষর, Windows-এ 179টি অক্ষর হতে হবে (একটি নন-ASCII অক্ষর 2 থেকে 4টি অক্ষর হিসেবে গণনা করা হয়)।<br>
   লঞ্চ স্ক্রিপ্টগুলি প্রতিটি শুরুতে, কিছু ইনস্টল করার আগে, এটি পরীক্ষা করে এবং একটি দীর্ঘ ফোল্ডারে, একটি ইনস্টল করা ফোল্ডারেও থেমে যায়।<br>
   ফোল্ডারটিকে একটি ছোট পথে সরান, এর `python_env` এবং মডেলগুলিও এর সাথে সরে যাবে (pip / pipx / Nix: তারপর `E2V_HOME`-কে এর নতুন পথে সেট করুন)।

## ***** রোডম্যাপ *****
- সমস্ত বৈশিষ্ট্য সর্বজনীন অবদানের জন্য উন্মুক্ত ⭐
- মডেল উন্নত করতে আমাদের সাহায্য করার জন্য যেকোনো সমর্থিত ভাষায় কথা বলা লোকদের কাছ থেকে যেকোনো সাহায্য ⭐
- [x] রূপান্তর শুরু করার আগে ব্লক/অধ্যায় প্রিভিউ
- [x] সূক্ষ্ম টেক্সট পরিবর্তনের জন্য রূপান্তরিত বাক্য অনুযায়ী সম্পাদনা
- [x] মিউজিক ইন্ট্রো, ইন্টারলুড এবং এন্ডিং জেনারেট করুন; ইন্টারলুড এবং এন্ডিং এডিট করুন
- [x] ভয়েস, বিরতি, থামা এবং আরও পরিবর্তনের জন্য SML ট্যাগ ইন্টিগ্রেশন
- [x] বিভিন্ন ভাষায় -h -help প্যারামিটার তথ্য
- [x] PDF / JPG / BMP / PNG / TIFF-এর জন্য OCR স্ক্যানিং
- [x] Notebooks ফোল্ডার [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] চীনা টেক্সট বিভাজন যাতে শব্দ ভাগ না করে তা নিশ্চিত করা এবং বিরতির সময় উন্নত করা [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] ডকার রচনা
- [x] পডম্যান রচনা
- [x] Kaggle নোটবুক
- [x] Google Colab নোটবুক
- [x] Audiobookshelf ইন্টিগ্রেশন
- [x] ই-বুক অনুবাদ বিকল্প
- [x] আউটপুট ফরম্যাট পছন্দ
- [x] মাল্টিপ্রসেসিং রূপান্তর
- [x] ব্যাচ ই-বুক ফোল্ডার রূপান্তর
- [x] GPU ডিভাইস শনাক্তকরণ
- [x] ভয়েস ক্লোনিং আপলোডের জন্য কোনও ব্যাকগ্রাউন্ড রেফারেন্স অডিওকে অস্বীকার করুন
- [x] কাস্টম সূক্ষ্ম সুরযুক্ত মডেল আপলোড

#### ব্যবহারকারীর অনুরোধ
- [ ] অন্তত xttsv2, fairseq, vits, piper-এর জন্য ইউরোপীয় পর্তুগিজ ভাষা মডেল যোগ করা (সাহায্য স্বাগত)
- [ ] অন্তত xttsv2, fairseq, vits, piper-এর জন্য সিন্ধি ভাষা মডেল যোগ করা (সাহায্য স্বাগত)

#### TTS ইঞ্জিন
- [x] ড্রামা বক্স (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed অডিও / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] ফিশ-স্পিচ / ফিশ অডিও (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] হিগস অডিও টিটিএস (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] মায়া 1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] ওমনিভয়েস (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] টাইনি ভোকা (https://huggingface.co/n4ze3m/tiny-voca)
- [x] কেল TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), ওজন CC BY-NC 4.0 (শুধুমাত্র অ-বাণিজ্যিক ব্যবহার)
- [x] ছোটু-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] লংক্যাট-অডিওডিআইটি2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] ইরোডরি TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] ভক্সট্রাল টিটিএস (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] চ্যাটারবক্স (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] ইন্ডেক্স-TTS / ইন্ডেক্স TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] কনফুসিয়াস 4 টিটিএস (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] বিন্দু TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] কোকোরো-টিটিএস (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] কুゲルঅডিও (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] ম্যাগপাই TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] মস টিটিএস স্থানীয় / ন্যানো (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] নিউটিটিএস / নিউটিএস (https://github.com/neuphonic/neutts)[cite: 1]
- [x] পকেট টিটিএস (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] গ্র্যাডিয়াম ফোনন (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] সুপারটনিক (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] ইরোডরি TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] পাইপার (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] ফেয়ারসিক (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] ট্যাকোট্রন2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] কচ্ছপ (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] বার্ক (https://github.com/suno-ai/bark)[cite: 1]
- [x] আপনারTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] অর্ফিয়াস-টিটিএস (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] স্পার্ক-টিটিএস (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] কিটেন TTS (KittenTTS 2) / কিটেন TTS2 (audio.cpp-তে KittenTTS Mini) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Readme অনুবাদ
- [x] আরবি (ara)
- [x] চীনা (zho)
- [x] ইংরেজি (eng)
- [x] স্প্যানিশ (SPA)
- [x] ফ্রেঞ্চ (FRA)
- [x] জার্মান (deu)
- [x] ইতালীয় (ita)
- [x] পর্তুগীজ (por)
- [x] পোলিশ (পোল)
- [x] তুর্কি (tur)
- [x] রাশিয়ান (rus)
- [x] ডাচ (এনএলডি)
- [x] চেক (সিইএস)
- [x] জাপানি (jpn)
- [x] হিন্দি (hin)
- [x] বাংলা (ben)
- [x] হাঙ্গেরিয়ান (হান)
- [x] কোরিয়ান (কোর)
- [x] ভিয়েতনামী (vie)
- [x] সুইডিশ (SWE)
- [x] ফার্সি (FAS)
- [x] ইওরুবা (ইওরু)
- [x] সোয়াহিলি (সোয়া)
- [x] ইন্দোনেশীয় (ind)
- [x] স্লোভাক (slk)
- [x] ক্রোয়েশীয় (hrv)

#### 💻 ওএস কম্প্যাটিবিলিটি
- [x] 🪟 উইন্ডোজ x86
- [ ] 🪟 ARM উইন্ডোজ (সমর্থিত নয়)
- [x] 🍎 ম্যাক ইন্টেল x86
- [x] 🍎 অ্যাপল সিলিকন ম্যাক
- [x] 🐧 লিনাক্স x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## অবদান
কোনও সমস্যা বা টানার অনুরোধ খোলার আগে, [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md) পড়ুন: পাইথন কোড স্বাভাবিকীকরণের নিয়ম,
শাখা এবং টান অনুরোধ কর্মপ্রবাহ, GUI কিংবদন্তী এবং README অনুবাদ, একটি TTS ইঞ্জিন, টেস্টিং যোগ করুন ।

## বিটা পরীক্ষার জন্য হার্ডওয়্যার দান খোঁজা হচ্ছে
আমরা আমাদের উন্নয়ন পরীক্ষা করার জন্য যেকোনো ধরনের হার্ডওয়্যার গ্রহণ করি যেমন:
- Nvidia সাপোর্টিং কুদা >= 11.8
- XPU ইন্টেল কার্ড
- ROCm AMD কার্ড সমর্থন করে ROCm >=5.7
- ল্যাপটপ HP Fury G10/G11 বা Dell 7780 I7 বা I9

## ক্রেডিট
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- টেক্সট-টু-স্পিচের জন্য একটি ডিপ লার্নিং টুলকিট, গবেষণা ও প্রোডাকশনে পরীক্ষিত।
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- দ্রুত ও লোকাল নিউরাল টেক্সট-টু-স্পিচ ইঞ্জিন।
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2-এর জন্য ggml ইনফারেন্স কোড।
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Mini-এর জন্য ggml ইনফারেন্স কোড।
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- ggml-চালিত অডিও মডেলের জন্য একটি অল-ইন-ওয়ান, বিশুদ্ধ C++ ইনফারেন্স ইঞ্জিন।
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Google Magenta-এর মিউজিক মডেল, MusicGen-এর পাশাপাশি ইন্টারল্যুডগুলির জন্য ব্যবহার করা হয় (ওজন CC BY 4.0)।

<a id="special-thanks"></a>
## বিশেষ ধন্যবাদ
সমস্ত আর্থিক এবং কোড অবদানকারীদের জন্য, প্রতিটি অবদান এবং পরামর্শ E2V এর গুণমান উন্নত করতে সহায়তা করে ।