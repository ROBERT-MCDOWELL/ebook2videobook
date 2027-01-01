<a id="ebook2videobook"></a>
# 📚 ই-বুক থেকে অডিওবুক (E2V)
> [!NOTE]
**প্রাথমিক উন্নয়ন পর্যায়: ebook2videobook একটি ই-বুককে চলচ্চিত্রে রূপ দেয়, [Storyboard of the movie](#storyboard) দেখুন।**<br>
এর ভিত্তি [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, যা Drew Thomasson ও অবদানকারীদের তৈরি (Apache 2.0),<br>
এবং ebook2audiobook যা যা করে এটি এখনও তার সবই করে: ই-বুক থেকে অডিওবুক। নিচের বেশির ভাগ অংশে সেটিরই বর্ণনা আছে।<br>
এটি এখনও PyPI বা Docker Hub-এ নেই: এই রিপোজিটরি থেকে ইনস্টল করুন এবং Docker ইমেজ নিজের মেশিনে তৈরি করুন।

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
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **ই-বুকের চলচ্চিত্র** (`mp4`), অডিওবুকের সঙ্গে তৈরি: ধীর গতিতে শটের ছবি, অথবা কণ্ঠের সঙ্গে ঠোঁট মিলিয়ে ভিডিও মডেলের সচল করা ছবি (GPU), কণ্ঠ, অধ্যায় ও সাবটাইটেল ([see below](#storyboard))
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
- `[voice:/path/to/voice/file]...[/voice]` — ডিফল্ট কণ্ঠ বা GUI/CLI-তে বাছা কণ্ঠ থেকে অন্য কণ্ঠে যায়। `[voice:none]...[/voice]` — মডেলের নিজস্ব কণ্ঠ, যদি থাকে
- `[prompt]...[/prompt]` — লেখাটি পড়া হয় না, এটি চলচ্চিত্রের একটি ছবি ও তার গতির প্রম্পট। `[prompt:N]...[/prompt]` — একই, পর্দায় **N সেকেন্ড** ধরে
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

1. এই রিপোজিটরি থেকে **কমান্ডটি ইনস্টল করুন** (এখনও PyPI-তে নেই)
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
### চলচ্চিত্রের স্টোরিবোর্ড
ই-বুক থেকে চলচ্চিত্র: একটি LLM পুরো ই-বুক পড়ে এবং লেখে
   1. **এর সংলাপ**: কোন সংলাপ কে বলে, আর ঠিক কোন কোন শব্দ। যেখানে ই-বুকে উদ্ধৃতিচিহ্ন বা ড্যাশ আছে সেখানেই সংলাপ, যেকোনো ভাষায়, অনুবাদ করা হলেও; কে সেগুলো বলে তা [E2A-SML](https://github.com/DrewThomasson/E2A-SML)-এর রিডার খুঁজে বের করে।
      বাকি সবটাই বর্ণনা (নেপথ্য কণ্ঠ)।
      LLM সব ভাষা সমান ভালো পড়ে না: এক-তৃতীয়াংশ বা তার বেশি সংলাপের জন্য কাউকে না পেলে আপনাকে জানানো হয়। কোনো নাম ভুল হলে এটি তা বুঝতে পারে না, কয়েকটি নিজে দেখে নিন।
   2. **এর চরিত্ররা**, প্রত্যেকের একটি করে শিট: নাম, ভূমিকা, লিঙ্গ, বয়স, চেহারা, স্বভাব, কণ্ঠ, এবং গল্পটি কে বলছে, যদি কেউ থাকে।
      যারা কথা বলে তাদের দিয়েই শুরু হয়। যে কখনও কথা বলে না, সে থাকে যখন বইটি তার নাম বারবার নেয় বা তাকে একাধিকবার দেখায়। তালিকা তৈরি হলে বাকিদের নাম জানানো হয়: কোনো ছবিতে তবু তাদের দেখা যেতে পারে, তবে শিট বা প্রতিকৃতি ছাড়া।
      বয়স হলো বইটি যা বলে, নইলে বইয়ের কথা থেকে সবচেয়ে সম্ভাব্য বয়স: স্কুলপড়ুয়া ছেলে, প্রাপ্তবয়স্ক মেয়েদের মা। কণ্ঠ ও প্রতিকৃতি সেই অনুযায়ী বাছা হয়: ভুল হলে শিটে সংশোধন করুন।
   3. **এর রূপরেখা**: দৃশ্যগুলো, প্রতিটির সঙ্গে সেখানে কী ঘটে, স্থান ও তা দেখতে কেমন, সময়, আবহ, সেখানে কে আছে এবং কীভাবে অভিনীত হয়:
      কে কোথায় আছে, কী করছে। এক জায়গার লম্বা কথোপকথন প্রায় 4 মিনিটের দৃশ্যে ভাগ করা হয়, চলচ্চিত্র বিরতি ছাড়াই একটি থেকে পরেরটিতে যায়।
      চলচ্চিত্রটি কত মিনিটের হবে বলুন: গল্পের যা সবচেয়ে কম দরকার তা বাদ যায়, অন্য দৃশ্য ছোট করা হয়, যেমনটা একজন প্রযোজক উপন্যাস নিয়ে করেন।
      যা থাকে তা ই-বুকের নিজের ভাষাতেই থাকে, কিছুই নতুন করে লেখা হয় না। ডিফল্টভাবে পুরো ই-বুক থাকে।
   4. **এর চিত্রনাট্য**: যেসব দৃশ্য থাকে তার প্রতিটির শট: কাকে দেখা যায়, ফ্রেমিং এবং কথাগুলো শোনার সময় আমরা কী দেখি। একটি শট প্রায় 6 সেকেন্ডের, সর্বোচ্চ 10, যদি না একটি বাক্যই তার চেয়ে লম্বা হয়।
      যেখানে একটি কণ্ঠ, বাক্য বা অনুচ্ছেদ শেষ হয় সেখানেই লেখা কাটা হয়, LLM কখনও কাটে না। কে কথা বলে তা সংলাপ থেকে আসে: প্রতিটি শটে বড়জোর একজন বক্তা থাকে, আর থাকে তার নিজস্ব অডিও।

**ই-বুকের ধরন** বলে দেয় কীভাবে এটি পড়তে হবে: **স্টোরিবোর্ড**-এর পাশের তালিকা, অথবা `--ebook_type`। নির্দেশিকায় চরিত্র থাকে না, উপন্যাসে অনুসরণ করার ধাপ থাকে না।

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

প্রবন্ধ ও কারিগরি ই-বুকে সংলাপ নেই, কাউকে উদ্ধৃত করলেও না। তবু ✚ দিয়ে আপনি একটি চরিত্র যোগ করতে পারেন। এগুলোর ছবিতে পড়ার মতো কিছু থাকে না: ইমেজ মডেল কোনো শব্দ, সংখ্যা বা সূত্র ঠিকমতো লেখে না।
ধরনটি পুরো ই-বুকের জন্য, কোনো অধ্যায়ের জন্য নয়: এর চরিত্র ও স্থান সর্বত্র একই। তালিকাটি পরের ই-বুকের জন্য আপনার পছন্দ মনে রাখে। অন্য ধরন বাছলে ই-বুক আবার পড়া হয়, শুধু লক করা জিনিস থাকে; প্রবন্ধ বা কারিগরি ই-বুকে আগের চরিত্ররা চলচ্চিত্র থেকে বাদ থাকে, চরিত্র আছে এমন ধরন বাছলে তারা ফিরে আসে।
ধরন চালু হওয়ার আগে তৈরি প্রকল্প উপন্যাস হিসেবে গণ্য, সেটি আবার পড়া হয় না।

তারপর, LLM ছাড়াই, কথা বলা প্রতিটি চরিত্র `voices/` থেকে তার বয়স ও লিঙ্গ অনুযায়ী **একটি কণ্ঠ** পায়, শুধু তার নিজের কথার জন্য: `said Alice` থাকে নেপথ্য কণ্ঠের কাছে, যা অডিওবুকের কণ্ঠ।
যে চরিত্র গল্প বলে আর নেপথ্য কণ্ঠ একই ব্যক্তি: আপনি কোনো কণ্ঠ না দিলে সে তার বয়স ও লিঙ্গ অনুযায়ী একটি পায়।
সব TTS ইঞ্জিনই কাজ করে, যেগুলো কণ্ঠ ক্লোন করে সেগুলোর ফল সবচেয়ে ভালো।

এরপর একটি ইমেজ মডেল এই মেশিনেই **এর ছবি** আঁকে: প্রতিটি চরিত্র ও স্থানের একটি করে, আর তা থেকে প্রতিটি শটের একটি করে, তাই মুখ, পোশাক ও ঘর এক শট থেকে পরেরটিতে একই থাকে, ফ্রেমিং যতটা বলে ততটা কাছ থেকে দেখা যায়।
ইমেজ মডেল যা পড়ে, LLM তা ইংরেজিতে লেখে।

সবশেষে অডিওবুকের সঙ্গে **চলচ্চিত্রটি** তৈরি হয়, তার পাশে `<audiobook name>.movie.mp4`: কথাগুলো পড়ার সময় প্রতিটি শটের ছবি, ধীর জুম বা প্যানসহ, অডিও, অধ্যায় ও সাবটাইটেল, যা `<audiobook name>.movie.vtt`-তেও থাকে।
এর জন্য GPU লাগে না।

12 GB বা তার বেশি GPU থাকলে একটি ভিডিও মডেল **শটগুলোকে সচল** করতে পারে, প্রতিটিকে তার ছবি থেকে: যে চরিত্রকে কথা বলতে দেখা যায় সে নিজের কথা বলে, ঠোঁট কণ্ঠের সঙ্গে মেলে, কথক বলে চলার সময় সে স্থির থাকে (`said Alice`), আর অন্য শটগুলো LLM যেমন লিখেছে তেমন নড়ে: কোনো ভঙ্গি, পাতা, আলো।

কীভাবে ব্যবহার করবেন:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     **স্টোরিবোর্ড**-এ টিক থাকা অবস্থায় আপনি শুধু ভিডিওসহ আউটপুট ফরম্যাট বাছতে পারেন: `mp4`, `mov` বা `webm`।
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     শৈলী হতে পারে সিনেমাটিক, 3D অ্যানিমেশন, কার্টুন, তালিকার অন্য যেকোনোটি, অথবা ইংরেজিতে আপনার নিজের ভাষা। স্বয়ংক্রিয়: বইয়ের সঙ্গে মানানসইটি LLM বেছে নেয়।
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, ইমেজ মডেল ও আকার সবগুলোর জন্য একই: LLM পুরো ই-বুক পড়ে, একটি চরিত্র একটিই মডেল আঁকে, আর একটি চলচ্চিত্রের একটিই আকার।
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     দৈর্ঘ্যটি একটি অনুমান, সেকেন্ডে 13 অক্ষর আর দুটি শটের মাঝে এক সেকেন্ড নীরবতা: ধীর কণ্ঠে চলচ্চিত্র আরও লম্বা হয়।
     পুরো বাক্য বাদ যায়, কখনও তার অংশ নয়, আর সেগুলোর জায়গায় কিছু লেখা হয় না: গুরুত্বপূর্ণ দৃশ্যের যা বাকি আছে তা পড়ে নিন, ছোট LLM এমন কিছু বাদ দিতে পারে যার কথা পরের কোনো বাক্যে আছে।
     যা বাদ গেছে তা পড়া হয় না, আঁকা হয় না, অডিওবুকেও থাকে না, তবে প্রকল্প ফাইলে থেকে যায়: যখন ইচ্ছা ফিরিয়ে আনুন, তখন 🡆 শুধু যা নেই তা তৈরি করে।
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ একটি চরিত্র যোগ করে আর 🗑 একটি মুছে দেয়। আবার পড়লে সেটি ফের পাওয়া যেতে পারে: চিরতরে বাদ দিতে চাইলে বরং **চলচ্চিত্রে আছে** থেকে টিক তুলে দিন।
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     তবু আপনি তাদের সংশোধন করতে পারেন। কাউকে আবার পড়াতে 🗑 তারপর ⇄।
     **একটি চরিত্রের আপনার নিজের ছবি** তার শিটের ওপর ছেড়ে দিন, পুরো চলচ্চিত্রে তার চেহারা তেমনই হবে: নিচে **আপনার ছবি** দেখুন।
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     দৃশ্যের **স্থান** হলো যেখানে তা ঘটে, চলচ্চিত্রের সেটের মতো। একই স্থানের সব দৃশ্য তার চেহারা ও ছবি ভাগ করে নেয়: একটি সংশোধন, বা সেই স্থানের আপনার নিজের ছবি, সবগুলোকে বদলে দেয়।
     শুধু এই দৃশ্যটি সরাতে অন্য স্থান বাছুন, বা নতুন একটি টাইপ করুন।
     **কীভাবে অভিনীত হয়** হলো অভিনেতাদের কাছে আপনার চাওয়া: নিজের মতো করে লিখুন, তারপর দৃশ্যের ⇄ তা থেকে শটগুলো আবার তৈরি করে।
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     ই-বুকের কোনো লেখা সংলাপের বদলে **প্রম্পট** হতে পারে: তার শটের কণ্ঠ হিসেবে 🎬 **প্রম্পট** বাছুন। তখন লেখাটি হলো ছবিতে কী দেখা যায়, আর তা কীভাবে নড়ে, আপনার বাছা সেকেন্ড ধরে, এবং কেউ তা পড়ে না।
     ই-বুকেই, বা ইন্টারফেসে তার অধ্যায়গুলোতে, কোনো লেখার চারপাশে `[prompt]...[/prompt]` একই কাজ করে, আপনার যোগ করা লেখার চারপাশেও: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`।
     LLM শুধু সেটি ইংরেজিতে অনুবাদ করে।
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     অডিওবুকেও একই নীরবতা থাকে, সাবটাইটেলে সেখানে কিছু থাকে না।
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     একটি চরিত্র বা স্থানকে যে যে শৈলীতে দেখা যায়, তার প্রতিটির জন্য একটি ছবি থাকে, একই চেহারা ও একই কথায়। আপনার নিজের ছবি সব শৈলীতে যেমন আছে তেমনই থাকে।
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     চলচ্চিত্র তৈরি হলে ✎-এ সেই বাক্যের শটের জন্য দুটিই থাকে: ✔ সেগুলো রেখে দেয়, ⇄ এই শটটি আবার তৈরি করে।
     কোনো বদল ছাড়া ✔ মানে আরেকটি টেক।
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     সবকিছু পুরো অধ্যায়ের জন্য যেমন ছিল তেমনই: তার কণ্ঠ, রূপান্তরের সময় TTS ইঞ্জিনের সেটিং, মূল পাতায় এখন যা-ই থাকুক, এবং তার শৈলী।
     ছবিটি আবার আঁকা হয় না।
   - **ইন্টারফেসবিহীন মোড**: একই শিটগুলো একটি প্রকল্প ফাইলে থাকে, `<ebook name>.story.json`
     `--story` অপশনের জন্য ভিডিওসহ `--output_format` দরকার: `mp4` (ডিফল্ট), `mov` বা `webm`।
     1. কোন সংলাপ কে বলে তা লিখে সেখানেই থামা:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        `"dialogue"`-এ একটি সংলাপের `"speaker"` সংশোধন করুন: একটি চরিত্র, নতুন নাম, নামহীন কারও জন্য `"?"`, বা কথকের জন্য খালি। ই-বুক আবার পড়া হলেও তা রাখতে `"locked": true` যোগ করুন।
        এর `"chapter"` ও `"spans"` যেমন আছে তেমন রাখুন, এগুলো বলে লেখার কোথায় সেটি আছে। দৃশ্য তৈরি হওয়ার পর কোনো শটে সংশোধন করা বক্তা তার সংলাপেও বদলে যায়, উল্টোটাও হয়।
        তারপর চরিত্রগুলো লেখা:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. ফাইলটি সম্পাদনা করুন: `"locked": true` একটি চরিত্রকে যেমন আছে তেমন রাখে, `"keep": false` তাকে বাদ দেয়, `"narrator": true` হলো যে গল্পটি বলে (কেউ না: নেপথ্য কণ্ঠ)।
        শুধু `"name"` আবশ্যক, তাই প্রথমবার চালানোর আগে ফাইলটি আপনি নিজেও লিখতে পারেন।
     3. দৃশ্যগুলো এবং চলচ্চিত্র সেগুলোর কী নেয় তা লিখে সেখানেই থামা। `--movie_length` হলো এটি প্রায় কত মিনিটের, `0` বা কিছু না দিলে পুরো ই-বুক:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        প্রতিটি দৃশ্যের `"outline"` আছে: `keep`, `shorten` বা `leave_out`, আর `"weight"`, অর্থাৎ সেটি ছাড়া গল্প কী হারায়: `main`, `useful` বা `extra`।
        অন্য দৈর্ঘ্যে রূপরেখা আবার তৈরি হয়, একই দৈর্ঘ্যে আপনি যেমন সংশোধন করেছেন তেমনই থাকে।
        দৈর্ঘ্য যা-ই হোক, `"outline_locked": true` আপনার পছন্দ রেখে দেয়। ছোট করার দৃশ্যে `"keep": false` একটি শট বাদ দেয়। এমন কোনোটি না থাকলে LLM সেগুলো বেছে নেয়।
        ফাইলের `"movie_length"` আর অপশনটি একই।
     4. শটগুলো লিখে সেখানেই থামা। আগে পড়া লেখা আবার পড়া হয় না। পড়ার জন্য চিত্রনাট্যটি প্রকল্প ফাইলের পাশেও লেখা হয়: `<ebook name>.fountain`।
        সংশোধন প্রকল্প ফাইলে করতে হয়, সেখানে নয়:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. দৃশ্যগুলো সম্পাদনা করুন: `"locked": true` একটি দৃশ্যকে যেমন আছে তেমন রাখে। একটি শটের লেখা থাকে তার `"sentences"`-এ, প্রতি লাইনে একটি: কোথায় শুরু হবে তা বদলাতে একটি লাইন আগের বা পরের শটে সরান, দুই ভাগ করতে একটি শট কপি করে তার লাইনগুলো ভাগ করে দিন।
        `"kind"` হলো `narration`, `speech`, `thought` বা `prompt`, `"speaker"` একটি চরিত্র বা অন্য কারও জন্য `"?"`, `"spoken"` শুধু এই চরিত্রের বলা কথা, কথকের `said Alice` ছাড়া (খালি: পুরো লেখা)।
        `prompt` কেউ পড়ে না, তার লেখা হলো ছবিতে যা দেখা যায়, তার `"seconds"` ধরে (1 থেকে 60, না দিলে লেখার দৈর্ঘ্য অনুযায়ী 4 থেকে 8)।
     6. কণ্ঠ বেছে সেখানেই থামা:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. `"voices"` সম্পাদনা করুন: `"file"` হলো `voices/`-এর একটি কণ্ঠ (`eng/child/female/DaisyStudious.wav`), প্রকল্প ফাইলের পাশের একটি অডিও ফাইল বা অন্য যেকোনোটির পথ, যা `--voice`-এর ফাইলের মতোই পরিষ্কার করা হয়।
        খালি: নেপথ্য কণ্ঠ পড়ে, অর্থাৎ `""` নামের ভুক্তিটি। চরিত্রের বয়স বা লিঙ্গ বদলালেও `"locked": true` কণ্ঠটি রেখে দেয়।
        সংলাপের ভেতরে নেপথ্য কণ্ঠ যা বলে (`said Alice`) তা `"narrate_speeches": false` বাদ দেয়: সেখানে শুধু চরিত্রদের কথা শোনা যায়।
        `"narrate": false` সব বর্ণনা বাদ দেয়।
     8. চরিত্র ও স্থান (`--story_step looks`), তারপর শট (`--story_step images`) আঁকা। `--image_style` শৈলী বাছে:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` কিছু অধ্যায়কে অন্য কিছু দেয়: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`।
        সংখ্যাগুলো দৃশ্যের `"chapter"`, মানগুলো `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` ও `--ambience_volume`-এর মানের মতোই।
        সেখানে যা নেই তা চলচ্চিত্রের মতো।
        এই শৈলীগুলোতে একটি চরিত্র বা স্থানের ছবি তার `"styled"`-এ থাকে।
     9. ছবিগুলো প্রকল্প ফাইলের পাশে, `<ebook name>.story_pictures/`-এ থাকে। প্রতিটি চরিত্র, স্থান ও শটের `"picture"` আছে:
        `"text"` হলো ইমেজ মডেল এর যা পড়ে (শটে যোগ হয় শৈলী, চেহারা, স্থান ও দৃশ্যের `"light"`), `"seed"` অন্য ছবির জন্য অন্য সংখ্যা, `"file"` হতে পারে আপনার নিজের ছবি, `"locked": true` যেটি আছে সেটিই রাখে।
        সংশোধনে যা বদলায় শুধু তা-ই আবার আঁকা হয়: Alice-এর নতুন চেহারা, আর যেসব শটে তাকে দেখা যায়।
        তার আগেই কোনো চরিত্র বা স্থানের নিজের ছবি দিতে একটি পথই যথেষ্ট: `"picture": "alice.jpg"`, প্রকল্প ফাইলের পাশে।
     10. অডিওবুক ও তার চলচ্চিত্রের জন্য, বা সব ধাপ একবারে করতে, `--story_step` ছাড়া আবার চালান। `--movie_size` হলো `480p`, `720p`, `1080p`, বা শুধু অডিওবুকের জন্য `none`, `--image_model none` ছবি বাদ দেয়, তাই চলচ্চিত্রও:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. যেসব শটে কোনো চরিত্রকে কথা বলতে দেখা যায় `--movie_motion speech` সেগুলো সচল করে, `all` বাকিগুলোও। প্রতিটি শটের `"motion"` আছে:
         `"mode"` হলো `auto`, `speaks`, `moves` বা `still`, `"text"` কী নড়ে, ইংরেজিতে (খালি: LLM লেখে), `"seed"` অন্য টেকের জন্য অন্য সংখ্যা।
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         চলচ্চিত্রের আগে এই লেখাগুলো পড়তে ও সংশোধন করতে `--story_step images`-এর সঙ্গেও এটি দিন। শুধু যা বদলেছে তা আবার তৈরি হয়:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` কণ্ঠের নিচে সঙ্গীত দেয়, `ambience` স্থানের শব্দ, `all` দুটিই। এগুলো লিখে ও তৈরি করে সেখানেই থামতে `--story_step sounds`-এর সঙ্গে এটি দিন।
         প্রতিটি দৃশ্যের `"music"` ও `"ambience"` আছে: `"text"` হলো শব্দ মডেল যা পড়ে, ইংরেজিতে, `"seed"` অন্য একটির জন্য অন্য সংখ্যা, `"file"` হতে পারে আপনার নিজের ফাইল, `"on": false`, বা শুধু `"music": false`, এটি বাদ দেয়।
         `"music_style"`, `"music_volume"` ও `"ambience_volume"` (শতাংশ) পুরো চলচ্চিত্রের জন্য, `--music_style`, `--music_volume` ও `--ambience_volume`-এর মতো, `"chapter_options"` একটি অধ্যায়কে অন্য মান দেয়: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: প্রথম ব্যবহারে ডাউনলোড হয় (সবচেয়ে ছোটটি 2.7 GB) এবং llama.cpp তা আপনার GPU-তে, বা ধীরে CPU-তে চালায়। `--llm_model` অন্য একটি বাছে, যেকোনো `.gguf` ফাইলও।
     Intel CPU-র Mac-এর জন্য llama.cpp-এর কোনো প্যাকেজ নেই: প্রথমবার এটি কম্পাইল করা হয়, 5 থেকে 30 মিনিটে, e2v-এর ইনস্টল করা `cmake` আর macOS-এর কম্পাইলার (`xcode-select --install`) দিয়ে।
     এসব মেশিনে LLM ধীর, বিশেষ করে 8 GB RAM থাকলে: অন্য একটি কম্পিউটার তার সার্ভার হতে পারে, নিচে দেখুন।
   - চরিত্র ও স্থানের **আপনার ছবি**, JPEG, PNG বা WebP: LLM প্রতিটি দেখে এবং যা দেখে তা লেখে, আর এই চরিত্র বা স্থানের প্রতিটি শটের প্রম্পটে শিটের কথা নয়, এই কথাগুলোই থাকে।
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` চরিত্রের আপনার ছবি থেকে মুখ ও চুল নেয়, পোশাক ও স্থানের জন্য তার কাছে শুধু কথাগুলোই থাকে।
     ক্যামেরার দিকে তাকানো একটি মুখ, খুব দূরে নয়, সবচেয়ে ভালো কাজ করে। দেখার জন্য LLM-এর আরও একটি ফাইল লাগে, যা প্রথমবার ডাউনলোড হয় (সবচেয়ে ছোটটির জন্য 0.7 GB)। আপনার নিজের `.gguf` ফাইলের পাশে তার `mmproj` ফাইল দরকার, আপনার নিজের সার্ভারে ছবি পড়তে পারে এমন মডেল: এগুলো ছাড়া শিটের কথা ব্যবহার হয় এবং আপনাকে জানানো হয়।
   - **আপনার নিজের LLM সার্ভার** (Ollama, LM Studio, vLLM, কোনো ক্লাউড API...): `--llm_url`, ওয়েব ইন্টারফেসের জন্যও। ই-বুকের লেখা, আর চরিত্র ও স্থানের আপনার ছবি, সেই সার্ভারে পাঠানো হয়।
     তার প্রথম মডেলটি ব্যবহার হয়, `--llm_model` অন্য একটি বাছে। API কী শুধু এনভায়রনমেন্ট ভেরিয়েবলে থাকে, কখনও কমান্ড লাইনে বা ইন্টারফেসে নয়: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **ইমেজ মডেল**: `--image_model`, প্রথম ব্যবহারে ডাউনলোড হয়। 12 GB বা তার বেশি GPU-র জন্য `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) মুখ, পোশাক ও স্থান ধরে রাখে।
     ছোট GPU বা CPU-র জন্য `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5.5 GB) আরও সাদামাটা।
     এটি প্রতিটি চরিত্রের মুখ ও চুল ধরে রাখে, নিজের আঁকা প্রতিকৃতি বা আপনার ছবি থেকে, [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (আরও 2.6 GB) দিয়ে: পছন্দ না হওয়া পর্যন্ত প্রতিকৃতি আবার আঁকুন, সব শট সেটিই অনুসরণ করে।
     পোশাক ও স্থান শুধু লেখা চেহারা অনুসরণ করে, দূর থেকে দেখা দুজন এবং একটি শটে তিন বা তার বেশি মানুষও তাই: নইলে তাদের মুখ মিশে যেত।
     মুখ ধরে রাখলে হাসি বা চিৎকার একটু মৃদু হয়। 4-কোর CPU-তে এটি দিয়ে একটি ছবিতে প্রায় 30 সেকেন্ড লাগে আর `flux2-klein` দিয়ে 1.5 থেকে 4 মিনিট: পুরো উপন্যাসের জন্য GPU ব্যবহার করুন।
   - **চলচ্চিত্র**: `--movie_size`, ডিফল্ট 720p। 4-কোর CPU-তে এটি তার দৈর্ঘ্যের চেয়ে প্রায় 6 গুণ দ্রুত তৈরি হয়, `1080p` তার অর্ধেক গতিতে। এক ঘণ্টা প্রায় 0.5 GB, আর রূপান্তরের ফোল্ডারেও ততটাই, যাতে সব আবার তৈরি না করে একটি বাক্য সংশোধন করা যায়।
     আঁকা ছবির চারপাশে থেকে যাওয়া একরঙা কিনারা কেটে ফেলা হয়। ছবিগুলো প্রায় 1024 পিক্সেল চওড়া: `1080p` চলচ্চিত্রকে আরও মসৃণ করে, আরও স্পষ্ট নয়। একটি দৃশ্যের 2 সেকেন্ডের ছোট শটগুলো একটি ছবি ভাগ করে নেয়।
   - **গতি**: `--movie_motion`, ডিফল্টভাবে নেই। কথা বলা চরিত্রদের জন্য [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB ডাউনলোড), অন্য শটের জন্য [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB), 12 GB বা তার বেশি GPU ও 32 GB RAM-এ: এগুলো 18 GB-র একটি মডেল দিয়ে কণ্ঠ ও লেখা পড়ে, মেমরি কম পড়লে যা ডিস্কে চলে যায়।
     CPU-তে এটি কাজ করে তবে চলচ্চিত্রের প্রতি সেকেন্ডে প্রায় এক ঘণ্টা লাগে।
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     মডেলের জন্য একটি সংলাপ অন্তত 4.7 সেকেন্ডের, একটিমাত্র শব্দ হলেও। যে শট তৈরি করা যায় না সেটি তার ধীর জুম রাখে, চলচ্চিত্র তার জন্য কখনও থামে না।
     ছবিতে একজন থাকলে এটি সবচেয়ে ভালো কথা বলে: দুজন থাকলে অন্যজনও ঠোঁট নাড়তে পারে, এই শটের জন্য `still` বা `moves` বাছুন।
   - **শব্দ**: `--movie_sound`, ডিফল্টভাবে নেই। সঙ্গীত আসে অন্তর্বর্তী সঙ্গীতের মডেল (`--interlude_model`) থেকে, দৃশ্যের আবহ অনুযায়ী: একটি অধ্যায়ের একই আবহের দৃশ্যগুলো একটিই ভাগ করে নেয়।
     পরিবেশের শব্দ আসে [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4.5 GB ডাউনলোড) থেকে, দৃশ্যের স্থান ও সময় অনুযায়ী। কেউ কথা বলার আগে দুটিই কমে যায় ও পরে ফিরে আসে, আর অন্তর্বর্তী সঙ্গীতকে জায়গা ছেড়ে দেয়।
     লম্বা দৃশ্যে সঙ্গীত মাঝে মাঝে বিরতি নেয়। 4-কোর CPU-তে প্রতিটির জন্য প্রায় 2 মিনিট ধরুন, একই জিনিস একবারই তৈরি হয়।
     এগুলো শুধু চলচ্চিত্রেই থাকে, অডিওবুক যেমন আছে তেমনই থাকে। এগুলো `<ebook name>.story_sounds/`-এ আছে। যে শব্দ তৈরি করা যায় না তা বাদ যায়, চলচ্চিত্র তার জন্য কখনও থামে না।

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
কণ্ঠ পৃথককারী, অন্তর্বর্তী সঙ্গীত, LLM, স্টোরিবোর্ডের ইমেজ মডেল ও ভিডিও মডেল, argos-translate প্যাকেজ, tesseract ডেটা, jieba এবং কণ্ঠগুলো) একটি ফোল্ডারে ডাউনলোড করে, যার বিন্যাস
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
### স্টোরিবোর্ডের একটি অধ্যায়কে ভিডিওতে রূপ দিন: `tools/chapter2video/chapter2video.py` (প্রোটোটাইপ)
পুরো ই-বুক রূপান্তর না করে [storyboard](#storyboard)-এর একটি অধ্যায়ের চলচ্চিত্র তৈরি করে, যাতে কণ্ঠ ও ছবি পরখ করা যায়: প্রতি চরিত্রে একটি কণ্ঠ, প্রতি শটে ধীর জুম বা প্যানসহ একটি ছবি, বন্ধ করা যায় এমন সাবটাইটেল।
এটি `<ebook name>.story.json` পড়ে, সংশোধিত হোক বা না হোক: কে কথা বলে, শটগুলো ও সেগুলোতে কী দেখা যায় সব সেখান থেকেই আসে।
মডেল ও প্যাকেজ প্রথম ব্যবহারে ডাউনলোড হয়।
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. পুরো ই-বুকের চলচ্চিত্রের মতোই এটি জোড়া হয়, শট শুরু হলে তার ছবি বদলায়।

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - একবারেই: স্টোরিবোর্ডের বদলে ই-বুক দিলে এটি আগে e2v-কে দিয়ে স্টোরিবোর্ড লেখায় (পুরো ই-বুক পড়া হয়)।
   - বক্তা, শট বা চেহারা সংশোধন করতে ওয়েব ইন্টারফেসে বা হাতে স্টোরিবোর্ড সম্পাদনা করুন, ইমেজ মডেল যা পড়ে তাও (`"picture"`)।
     কণ্ঠগুলো থাকে `voices.json`-এ, কাজের ফোল্ডারে (`audiobooks/videobooks/<ebook>_chapter<number>/`)।
     `--prepare` দুটিই লেখে ও থামে। একই কমান্ড আবার চালান, শুধু সংশোধনের পরের অংশটুকু আবার করা হয়।
   - সংশোধিত ছবি একাই আবার আঁকা হয়। কণ্ঠ, বক্তা বা বাক্য সংশোধন করলে পুরো অধ্যায় আবার বলা হয়।
   - আপনার সংশোধিত কণ্ঠ বা ইংরেজি লেখা থেকে যায়, যতক্ষণ না যে শিট বা শট থেকে তা এসেছে সেটি স্টোরিবোর্ডে বদলায়।
   - `"keep": false` থাকা চরিত্রকে আঁকা হয় না, কণ্ঠও দেওয়া হয় না। স্টোরিবোর্ড যার নাম বলে না (`?`), তাকে কথক পড়ে।
   - `--min_shot` সেকেন্ডের ছোট শটগুলো দৃশ্যে তাদের পাশের শটের ছবি ভাগ করে নেয়।
   - **গতি**: 4টি CPU কোরে 110 শব্দের একটি অধ্যায়ে (1 মিনিটের ভিডিও) স্টোরিবোর্ডের জন্য 8 মিনিট, ইংরেজি লেখার জন্য 2 থেকে 3, কণ্ঠের জন্য 5 (XTTS) এবং `dreamshaper-lcm` দিয়ে প্রতি ছবিতে 20 থেকে 30 সেকেন্ড লেগেছে; `flux2-klein`-এর প্রতিটির জন্য 1.5 থেকে 4 মিনিট লাগে।
     সত্যিকারের অধ্যায়ের জন্য GPU-ই সঠিক পথ।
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