<a id="ebook2videobook"></a>
# 📚 کتاب الکترونیکی به کتاب صوتی (E2V)
> [!NOTE]
**در مراحل اولیهٔ توسعه: ebook2videobook یک کتاب الکترونیکی را به فیلم تبدیل می‌کند، [Storyboard of the movie](#storyboard) را ببینید.**<br>
این پروژه بر پایهٔ [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24 ساخته شده، اثر Drew Thomasson و مشارکت‌کنندگانش (Apache 2.0)،<br>
و همچنان هر کاری را که ebook2audiobook می‌کند انجام می‌دهد: از کتاب الکترونیکی به کتاب صوتی. بیشتر آنچه در ادامه آمده همین را توضیح می‌دهد.<br>
هنوز در PyPI و Docker Hub نیست: آن را از همین مخزن نصب کنید و ایمیج Docker را روی دستگاه خود بسازید.

مبدل CPU/GPU از کتاب الکترونیکی به کتاب صوتی همراه با فصل‌ها و فراداده<br/>
با استفاده از موتورهای پیشرفته TTS و موارد دیگر.<br/>
پشتیبانی از شبیه‌سازی صدا و ۱۶۹۶ زبان!
> [!IMPORTANT]
**این ابزار تنها برای استفاده با کتاب‌های الکترونیکی فاقد DRM که به‌صورت قانونی به دست آمده‌اند، در نظر گرفته شده است.** <br>
نویسندگان مسئول هیچ‌گونه سوءاستفاده از این نرم‌افزار یا هرگونه پیامد قانونی ناشی از آن نیستند. <br>
از این ابزار مسئولانه و در چارچوب تمام قوانین قابل اجرا استفاده کنید.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### با تشکر از حمایت توسعه‌دهندگان کتاب‌های صوتی الکترونیکی!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### اجرا به صورت محلی
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)Instructions
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### اجرای از راه دور
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### رابط گرافیکی (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>برای دیدن تصاویر رابط گرافیکی وب کلیک کنید</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## نمونه‌ها

**نمونه صدای پیش‌فرض جدید**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>نمونه‌های بیشتر</summary>

**صدای ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**صدای روز بارانی**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**صدای اسکارلت**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**صدای دیوید اتنبرو** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**نمونه**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## فهرست مطالب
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
## ویژگی‌ها
- 🔧 **موتورهای TTS پشتیبانی‌شده**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **تبدیل چندین قالب فایل**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **ناحیه متن** برای تبدیل مستقیم یک متن کوتاه به صدا
- 🔍 **اسکن OCR** برای فایل‌هایی با صفحات متنی به‌صورت تصویر
- 🔊 **تبدیل متن به گفتار باکیفیت**، از تقریباً بلادرنگ تا صدایی تقریباً واقعی
- 🗣️ **شبیه‌سازی صدای اختیاری** با استفاده از فایل صوتی خودتان
- 🌐 **از 1696 زبان پشتیبانی می‌کند** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **سازگار با منابع کم** — روی **2 GB RAM / 1 GB VRAM (حداقل)** اجرا می‌شود
- 🎵 **قالب‌های خروجی کتاب صوتی**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **فیلم کتاب** (`mp4`)، که همراه کتاب صوتی ساخته می‌شود: تصویر نماها با حرکت آرام، یا به حرکت درآمده با یک مدل ویدیویی که لب‌ها را با صدا هماهنگ می‌کند (GPU)، صداها، فصل‌ها و زیرنویس‌ها ([see below](#storyboard))
- 🧠 **برچسب‌های SML پشتیبانی می‌شوند** — کنترل دقیق وقفه‌ها، مکث‌ها، تعویض صدا و موارد بیشتر ([see below](#sml-tags-available))
- 🧩 **مدل سفارشی اختیاری** با استفاده از مدل آموزش‌دیده خودتان (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **مدل‌های پیش‌تنظیم تنظیم‌دقیق‌شده** که توسط تیم E2V آموزش دیده‌اند<br/>
     <i>(اگر به مدل‌های تنظیم‌دقیق‌شده بیشتری نیاز دارید، یا اگر می‌خواهید مدل‌های خود را در فهرست پیش‌تنظیم رسمی به اشتراک بگذارید، با ما تماس بگیرید)</i>


<a id="hardware-requirements"></a>
##  نیازمندی‌های سخت‌افزاری
- ۲ گیگابایت RAM حداقل، ۸ گیگابایت توصیه‌شده.
- ۱ گیگابایت VRAM حداقل، ۴ گیگابایت توصیه‌شده.
- مجازی‌سازی هنگام اجرا روی windows فعال باشد (فقط Docker).
- CPU، XPU (intel، AMD، ARM)*.
- CUDA، ROCm، JETSON
- MPS (پردازنده Apple Silicon)

*<i> موتورهای مدرن TTS روی CPU بسیار کند هستند، بنابراین از TTS با کیفیت پایین‌تر مانند YourTTS، Tacotron2 و غیره استفاده کنید.</i>

<a id="supported-languages"></a>
## زبان‌های پشتیبانی‌شده
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## قالب‌های کتاب الکترونیکی پشتیبانی‌شده
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **بهترین نتایج**: `.epub` یا `.mobi` برای تشخیص خودکار فصل‌ها

<a id="output-and-process-formats"></a>
## قالب‌های خروجی و پردازش
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- قالب پردازش را می‌توان در lib/conf.py تغییر داد

## برچسب‌های SML موجود
- `[break]` — سکوت (بازه تصادفی **0.3–0.6 sec.**)
- `[pause]` — سکوت (بازه تصادفی **1.0–1.6 sec.**)
- `[pause:N]` — مکث ثابت (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — صدا را از صدای پیش‌فرض یا صدای انتخاب‌شده در GUI/CLI تغییر می‌دهد. `[voice:none]...[/voice]` — صدای داخلی مدل، اگر داشته باشد
- `[prompt]...[/prompt]` — متن خوانده نمی‌شود، بلکه پرامپت یک تصویر فیلم و حرکت آن است. `[prompt:N]...[/prompt]` — همان، به مدت **N ثانیه** روی صفحه
- `[emotion:sadness]...[/emotion]` — فقط Zonos2 و Zonos3: احساسات مربوط به یک متن (خوشحالی، غم، انزجار، ترس، تعجب، عصبانیت، سایر، بی‌طرف؛ Zonos3 همچنین آرامش، سردرگمی) یا ترکیبی مانند `[emotion:sadness=0.7,neutral=0.3]`؛ موتورهای دیگر آن را نادیده می‌گیرند

**مخزن دیگر ما را که به افزودن خودکار SML در کتاب الکترونیکی شما اختصاص دارد، بررسی کنید -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**پیش از ارسال مشکل نصب یا باگ، با دقت در زبانه مسائل باز و بسته جستجو کنید<br>
تا مطمئن شوید مشکل شما از قبل وجود ندارد.**

>[!NOTE]
**قالب EPUB فاقد هرگونه ساختار استاندارد برای تعریف اینکه فصل، پاراگراف، مقدمه و غیره چیست، می‌باشد.<br>
بنابراین ابتدا باید هر متنی را که نمی‌خواهید به صدا تبدیل شود، به‌صورت دستی حذف کنید.**


<a id="instructions"></a>
### دستورالعمل‌ها
1. **کلون کردن مخزن**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **ebook2videobook را نصب / اجرا کنید**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>توجه برای کاربران MacOS: برای نصب برنامه‌های ناموجود، homebrew نصب می‌شود.</i>
     
   - **راه‌انداز Mac**  
     روی `Mac Ebook2Videobook Launcher.command` دوبار کلیک کنید


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     یا
     روی `ebook2videobook.cmd` دوبار کلیک کنید

     <i>توجه برای کاربران Windows: scoop برای نصب برنامه‌های ناموجود بدون امتیازات مدیر نصب می‌شود.</i>
   
1. **برنامه وب را باز کنید**: برای دسترسی به برنامه وب و تبدیل کتاب‌های الکترونیکی، روی URL ارائه‌شده در ترمینال کلیک کنید. `http://localhost:7860/`
2. **برای پیوند عمومی**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (همه سیستم‌عامل‌ها، فقط یک بار نصب شده و با پایتون موجود در پوشه python_env آن)

> [!IMPORTANT]
**اگر اسکریپت متوقف و دوباره اجرا شود، باید رابط گرافیکی Gradio خود را تازه‌سازی کنید<br>
تا صفحه وب بتواند دوباره به سوکت اتصال جدید متصل شود.**

<a id="pip-install"></a>
### نصب با pip / pipx
روش دیگری برای نصب و راه‌اندازی ebook2videobook، بدون کپی‌برداری از مخزن: pip دستور `ebook2videobook` را نصب می‌کند<br>
(همه سیستم‌عامل‌ها، هر نسخه از پایتون 3.8 به بالا). مخزن کپی‌شده با اسکریپت‌های راه‌اندازی‌اش که در بالا ذکر شد، همچنان به همان روش کار می‌کند.

1. **دستور را نصب کنید**، از همین مخزن (هنوز در PyPI نیست)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   یا با اشعه ماوراء بنفش
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   یا با پیپ
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **ebook2videobook را نصب / اجرا کنید**، با همان گزینه‌های اسکریپت‌های راه‌اندازی:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   اگر دستور یافت نشد (پوشه اسکریپت‌های pip در PATH شما نیست): `python -m ebook2videobook`

- در اولین راه‌اندازی، ebook2videobook در `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` در ویندوز) کپی می‌شود و در آنجا نصب می‌گردد<br>
  با اسکریپت راه‌اندازی‌اش، دقیقاً همانطور که `./ebook2videobook.command` یا `ebook2videobook.cmd` انجام می‌دهند.
- برای استفاده از پوشه دیگری، قبل از اولین راه‌اندازی، `E2V_HOME` را تنظیم کنید و آن را برای راه‌اندازی‌های بعدی نیز تنظیم نگه دارید<br>
  (یعنی `export E2V_HOME=/data/ebook2videobook` در Linux/MacOS، `setx E2V_HOME D:\ebook2videobook` سپس یک ترمینال جدید در Windows).<br>
  مسیر آن را کوتاه نگه دارید: حداکثر 98 کاراکتر در Linux/MacOS، 179 کاراکتر در Windows، به [Common Issues](#common-issues) مراجعه کنید.
- این پوشه یک پوشه معمولی ebook2videobook است: `./ebook2videobook.command` (`./e2v.sh`) و `ebook2videobook.cmd` (`e2v.cmd`) نیز در آن کار می‌کنند.
- اگر آن پوشه از قبل حاوی یک کتاب الکترونیکی تبدیل‌شده به کتاب صوتی کلون‌شده یا دانلود‌شده باشد، همان‌طور که هست راه‌اندازی می‌شود و pip هرگز آن را تغییر نمی‌دهد.
- مسیرهای نسبی داده شده به `--ebook`، `--ebooks_dir`، `--voice`، `--voice_map`، `--custom_model` و `--output_dir`<br>
  از پوشه‌ای که در آن دستور را تایپ می‌کنید، خوانده می‌شوند.
- نیازی به غیرفعال کردن venv یا conda env خود ندارید: ebook2videobook همیشه در `python_env` خود اجرا می‌شود.
- **Docker**: `ebook2videobook --script_mode build_docker` (در صورت تمایل با `--docker_mode compose` یا `--docker_mode podman`)<br>
  ایمیج را از آن پوشه ایجاد می‌کند. فرمان‌های `docker run` / `docker compose` را که از آن پوشه نیز چاپ می‌کند، اجرا کنید:<br>
  `./ebooks`، `./audiobooks`... مانت‌های آنها و فایل‌های compose نسبت به آن هستند. ایمیج از همان گزینه‌ها استفاده می‌کند،<br>
  با مسیرهای داخل ظرف (`/app/...`)، به [Docker](#docker) مراجعه کنید.
- **به‌روزرسانی**: `pipx upgrade ebook2videobook`، `uv tool upgrade ebook2videobook` یا `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  در اجرای بعدی، فایل‌های برنامه به‌روزرسانی می‌شوند و `python_env`، مدل‌ها، صداها، کتاب‌های صوتی و هر چیزی که به پوشه اضافه کرده‌اید حفظ می‌شوند.
- **حذف نصب**: `pip uninstall`، `pipx uninstall` یا `uv tool uninstall` به تنهایی فقط دستور را حذف می‌کنند:<br>
  پوشه و گیگابایت‌های مدل‌های آن باقی می‌مانند. ابتدا ebook2videobook را با خود دستور حذف‌ نصب کنید:
  1. کتاب‌های صوتی خود را از زیرپوشه `audiobooks` پوشه خارج کنید: همه موارد موجود در پوشه حذف می‌شوند.
  2. `ebook2videobook --uninstall`<br>
     این برنامه، برنامه حذف نصب پوشه را اجرا می‌کند که از شما می‌خواهد تأیید کنید و سپس میانبرها و برنامه‌هایی را که نصب کرده است حذف می‌کند<br>
     (فهرست شده در `.installed`) و محتوای پوشه را حذف می‌کند، سپس پوشه را حذف می‌کند.
  3. دستوری را که در آخر چاپ می‌کند اجرا کنید تا خود `ebook2videobook` حذف شود، که به نحوه نصب آن بستگی دارد:<br>
     `pipx uninstall ebook2videobook`، `uv tool uninstall ebook2videobook` یا `pip uninstall ebook2videobook`.
  4. اگر تصاویر Docker را ایجاد کرده‌اید: `docker rmi ebook2videobook:<tag>` و `docker volume rm e2v_venvs`<br>
     (با Podman: `podman rmi localhost/ebook2videobook:<tag>` و `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### استفاده پایه
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (همه سیستم‌عامل‌ها)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: مسیر فایل کتاب الکترونیکی شما
  - **[--voice]**: مسیر فایل شبیه‌سازی صدا (اختیاری)
  - **[--language]**: کد زبان به‌صورت ISO-639-3 (یعنی: ita برای ایتالیایی، eng برای انگلیسی، deu برای آلمانی...).<br>
    زبان پیش‌فرض eng است و --language برای زبان پیش‌فرض تنظیم‌شده در ./lib/lang.py اختیاری است.<br>
    کدهای دوحرفی ISO-639-1 نیز پشتیبانی می‌شوند.


<a id="example-of-custom-model-zip-upload"></a>
###  نمونه بارگذاری مدل سفارشی به صورت Zip
  (باید یک فایل .zip شامل فایل‌های الزامی مدل باشد. نمونه برای XTTSv2: config.json، model.pth، vocab.json و ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>توجه: ref.wav مدل سفارشی شما همیشه صدایی است که برای تبدیل انتخاب می‌شود</i>
     
- **<custom_model_path>**: مسیر فایل `model_name.zip`،
      که باید (بسته به موتور tts) شامل تمام فایل‌های اجباری باشد<br>
      (به ./lib/models.py مراجعه کنید).

<a id="storyboard"></a>
### استوری‌بورد فیلم
از کتاب الکترونیکی تا فیلم: یک LLM کل کتاب را می‌خواند و این‌ها را می‌نویسد:
   1. **دیالوگ‌ها**: هر دیالوگ را چه کسی می‌گوید و دقیقاً کدام کلمات. دیالوگ‌ها همان جاهایی هستند که کتاب گیومه یا خط تیره دارد، به هر زبانی و حتی وقتی ترجمه شده باشد؛ خوانندهٔ [E2A-SML](https://github.com/DrewThomasson/E2A-SML) پیدا می‌کند چه کسی آن‌ها را می‌گوید.
      بقیه همه روایت است (صدای خارج از صحنه).
      LLM همهٔ زبان‌ها را به یک اندازه خوب نمی‌خواند: اگر برای یک‌سوم دیالوگ‌ها یا بیشتر کسی را پیدا نکند، به شما گفته می‌شود. نمی‌تواند تشخیص دهد چه وقت نامی اشتباه است، چند تا از آن‌ها را نگاه کنید.
   2. **شخصیت‌ها**، هرکدام یک برگه: نام‌ها، نقش، جنسیت، سن، ظاهر، خلق‌وخو، صدا، و اینکه کدام‌یک داستان را تعریف می‌کند، اگر کسی باشد.
      از کسانی شروع می‌کند که حرف می‌زنند. کسی که هرگز حرف نمی‌زند وقتی در فهرست است که کتاب بارها نامش را ببرد یا بیش از یک بار نشانش دهد. نام بقیه هنگام آماده شدن فهرست گفته می‌شود: یک تصویر باز هم می‌تواند آن‌ها را نشان دهد، بدون برگه و بدون چهره‌نگاره.
      سن همان است که کتاب می‌گوید، وگرنه محتمل‌ترین سن بر اساس آنچه می‌گوید: پسری که به مدرسه می‌رود، مادر دخترانی بزرگ‌سال. صدا و چهره‌نگاره بر اساس آن انتخاب می‌شوند: اگر اشتباه است در برگه اصلاحش کنید.
   3. **طرح کلی**: صحنه‌ها، هرکدام با آنچه در آن رخ می‌دهد، مکان و ظاهر آن، زمان، حال‌وهوا، اینکه چه کسی آنجاست و چگونه اجرا می‌شود:
      هرکس کجاست و چه می‌کند. یک گفت‌وگوی طولانی در یک مکان به صحنه‌هایی حدوداً 4 دقیقه‌ای تقسیم می‌شود و فیلم بدون وقفه از یکی به بعدی می‌رود.
      بگویید فیلم چند دقیقه باشد: آنچه داستان کمتر از همه لازم دارد کنار گذاشته می‌شود و صحنه‌های دیگر کوتاه می‌شوند، همان کاری که یک تهیه‌کننده با رمان می‌کند.
      آنچه می‌ماند با کلمات خود کتاب است و چیزی بازنویسی نمی‌شود. به‌طور پیش‌فرض کل کتاب می‌ماند.
   4. **فیلم‌نامه**: نماهای هر صحنه‌ای که می‌ماند: چه کسی دیده می‌شود، قاب‌بندی و آنچه هنگام شنیدن کلمات می‌بینیم. هر نما حدود 6 ثانیه است، حداکثر 10 ثانیه مگر آنکه یک جمله طولانی‌تر باشد.
      متن جایی بریده می‌شود که یک صدا، جمله یا پاراگراف تمام می‌شود، و هرگز LLM آن را نمی‌بُرد. اینکه چه کسی حرف می‌زند از دیالوگ‌ها می‌آید: هر نما حداکثر یک گوینده دارد و صدای خودش را.

**نوع کتاب** می‌گوید چگونه خوانده شود: فهرست کنار **استوری‌بورد**، یا `--ebook_type`. یک کتاب راهنما شخصیت ندارد و یک رمان مرحله‌ای برای دنبال کردن ندارد.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

مقاله و کتاب فنی دیالوگ ندارند، حتی وقتی از کسی نقل قول می‌کنند. باز هم می‌توانید با ✚ شخصیتی اضافه کنید. تصویرهایشان چیزی برای خواندن نشان نمی‌دهند: مدل تصویر هیچ کلمه، عدد یا فرمولی را درست نمی‌نویسد.
نوع برای کل کتاب است، نه برای یک فصل: شخصیت‌ها و مکان‌ها همه‌جا یکی هستند. فهرست انتخاب شما را برای کتاب بعدی نگه می‌دارد. با نوعی دیگر کتاب دوباره خوانده می‌شود و فقط آنچه قفل است می‌ماند؛ در مقاله یا کتاب فنی شخصیت‌های قبلی از فیلم کنار گذاشته می‌شوند و با نوعی که شخصیت دارد برمی‌گردند.
پروژه‌ای که پیش از وجود نوع‌ها ساخته شده رمان به حساب می‌آید و دوباره خوانده نمی‌شود.

سپس، بدون LLM، هر شخصیتی که حرف می‌زند **یک صدا** از `voices/` متناسب با سن و جنسیتش می‌گیرد، فقط برای کلمات خودش: `said Alice` با صدای خارج از صحنه می‌ماند که همان صدای کتاب صوتی است.
شخصیتی که داستان را تعریف می‌کند و صدای خارج از صحنه یک نفرند: اگر صدایی نداده باشید، صدایی متناسب با سن و جنسیتش می‌گیرد.
همهٔ موتورهای TTS کار می‌کنند، آن‌هایی که صدا را شبیه‌سازی می‌کنند بهترین نتیجه را می‌دهند.

سپس یک مدل تصویر روی همین دستگاه **تصویرها** را می‌کشد: یکی برای هر شخصیت و مکان، و از روی آن‌ها یکی برای هر نما، تا چهره، لباس و اتاق از نمایی به نمای دیگر همان بمانند، از همان فاصله‌ای که قاب‌بندی می‌گوید.
LLM آنچه را مدل تصویر می‌خواند به انگلیسی می‌نویسد.

در پایان **فیلم** همراه کتاب صوتی ساخته می‌شود، `<audiobook name>.movie.mp4` در کنار آن: تصویر هر نما هنگام خوانده شدن کلماتش، با زوم یا حرکت افقی آرام، صدا، فصل‌ها و زیرنویس‌ها، که در `<audiobook name>.movie.vtt` هم هستند.
به GPU نیازی ندارد.

با یک GPU با حافظهٔ 12 GB یا بیشتر، یک مدل ویدیویی می‌تواند **نماها را به حرکت درآورد**، هرکدام را از روی تصویر خودش: شخصیتی که در حال حرف زدن دیده می‌شود کلمات خودش را می‌گوید، لب‌هایش با صدایش هماهنگ است و تا وقتی راوی ادامه می‌دهد بی‌حرکت می‌ماند (`said Alice`)، و نماهای دیگر همان‌طور که LLM نوشته حرکت می‌کنند: یک حرکت دست، برگ‌ها، نور.

روش استفاده:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     تا وقتی **استوری‌بورد** تیک دارد، فقط می‌توانید قالب خروجی دارای ویدیو را انتخاب کنید: `mp4`، `mov` یا `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     سبک می‌تواند سینمایی، انیمیشن 3D، کارتون، هر مورد دیگر فهرست، یا کلمات خودتان به انگلیسی باشد. خودکار: LLM سبکی را که به کتاب می‌آید انتخاب می‌کند.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM، مدل تصویر و اندازه برای همه یکی است: LLM کل کتاب را می‌خواند، هر شخصیت را یک مدل می‌کشد، و فیلم یک اندازه دارد.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     طول فیلم تخمینی است، 13 حرف در ثانیه و یک ثانیه سکوت میان دو نما: صدای کند فیلم را طولانی‌تر می‌کند.
     جمله‌ها کامل حذف می‌شوند، هرگز بخشی از یک جمله، و چیزی به‌جایشان نوشته نمی‌شود: آنچه از یک صحنهٔ مهم مانده بخوانید، یک LLM کوچک ممکن است چیزی را حذف کند که جمله‌ای بعدتر از آن حرف می‌زند.
     آنچه کنار گذاشته شده نه خوانده می‌شود، نه کشیده می‌شود و نه در کتاب صوتی هست، اما در فایل پروژه می‌ماند: هر وقت خواستید برش گردانید، آن‌گاه 🡆 فقط آنچه را کم است می‌سازد.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ یک شخصیت اضافه می‌کند و 🗑 یکی را حذف می‌کند. خواندن دوباره ممکن است باز پیدایش کند: برای کنار گذاشتن همیشگی، به‌جای آن تیک **در فیلم** را بردارید.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     باز هم می‌توانید آن‌ها را اصلاح کنید. برای اینکه یکی دوباره خوانده شود، 🗑 و سپس ⇄.
     **تصویر خودتان از یک شخصیت** را روی برگه‌اش رها کنید تا در کل فیلم همان ظاهر را داشته باشد: **تصویرهای شما** را در پایین ببینید.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **مکان** یک صحنه جایی است که در آن رخ می‌دهد، مثل دکور یک فیلم. همهٔ صحنه‌هایی که یک مکان دارند ظاهر و تصویر آن را شریک‌اند: یک اصلاح، یا تصویر خودتان از آن مکان، همه را تغییر می‌دهد.
     برای جابه‌جا کردن فقط همین صحنه، مکان دیگری انتخاب کنید یا مکان تازه‌ای تایپ کنید.
     **چگونه اجرا می‌شود** چیزی است که از بازیگران می‌خواهید: به شیوهٔ خودتان بنویسید، سپس ⇄ صحنه نماهایش را از روی آن دوباره می‌سازد.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     یک متن کتاب می‌تواند به‌جای دیالوگ **پرامپت** باشد: به‌عنوان صدای نمای آن 🎬 **پرامپت** را انتخاب کنید. آن‌گاه متنش همان چیزی است که تصویر نشان می‌دهد و چگونگی حرکت آن، به مدت ثانیه‌هایی که شما انتخاب می‌کنید، و کسی آن را نمی‌خواند.
     در خود کتاب، یا در فصل‌هایش در رابط کاربری، `[prompt]...[/prompt]` دور یک متن همین کار را می‌کند، حتی دور متنی که خودتان اضافه می‌کنید: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM فقط آن را به انگلیسی ترجمه می‌کند.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     کتاب صوتی همان سکوت‌ها را دارد و زیرنویس‌ها آنجا چیزی ندارند.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     هر شخصیت یا مکان برای هر سبکی که در آن دیده می‌شود یک تصویر دارد، با همان ظاهر و همان کلمات. تصویرهای خودتان در هر سبکی همان‌طور که هستند می‌مانند.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     پس از ساخته شدن فیلم، ✎ هر دو را برای نمای آن جمله دارد: ✔ نگهشان می‌دارد، ⇄ این نما را دوباره می‌سازد.
     ✔ بدون تغییر یعنی یک برداشت دیگر.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     همه‌چیز همان است که برای کل فصل بود: صداهایش، تنظیمات موتور TTS هنگام تبدیل، هرچه هم اکنون در صفحهٔ اصلی باشد، و سبکش.
     تصویر دوباره کشیده نمی‌شود.
   - **حالت بدون رابط**: همان برگه‌ها در یک فایل پروژه هستند، `<ebook name>.story.json`
     گزینهٔ `--story` به `--output_format` دارای ویدیو نیاز دارد: `mp4` (پیش‌فرض)، `mov` یا `webm`.
     1. نوشتن اینکه هر دیالوگ را چه کسی می‌گوید و توقف در همان‌جا:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        در `"dialogue"`، مقدار `"speaker"` یک دیالوگ را اصلاح کنید: یک شخصیت، یک نام تازه، `"?"` برای کسی که نام ندارد، یا خالی برای راوی. `"locked": true` را اضافه کنید تا وقتی کتاب دوباره خوانده می‌شود بماند.
        به `"chapter"` و `"spans"` آن دست نزنید، می‌گویند کجای متن است. وقتی صحنه‌ها ساخته شدند، گوینده‌ای که در یک نما اصلاح شود دیالوگش را هم تغییر می‌دهد، و برعکس.
        سپس نوشتن شخصیت‌ها:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. فایل را ویرایش کنید: `"locked": true` شخصیت را همان‌طور که هست نگه می‌دارد، `"keep": false` او را کنار می‌گذارد، `"narrator": true` کسی است که داستان را تعریف می‌کند (هیچ‌کس: صدای خارج از صحنه).
        فقط `"name"` الزامی است، پس می‌توانید پیش از اجرای اول فایل را خودتان هم بنویسید.
     3. نوشتن صحنه‌ها و آنچه فیلم از آن‌ها دارد، و توقف در همان‌جا. `--movie_length` تعداد تقریبی دقیقه‌های فیلم است، `0` یا هیچ‌چیز یعنی کل کتاب:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        هر صحنه `"outline"` خودش را دارد: `keep`، `shorten` یا `leave_out`، و `"weight"` خودش را، یعنی آنچه داستان بدون آن از دست می‌دهد: `main`، `useful` یا `extra`.
        طول دیگر طرح کلی را دوباره می‌سازد، همان طول آن را همان‌طور که اصلاح کرده‌اید می‌گذارد.
        `"outline_locked": true` انتخاب شما را با هر طولی نگه می‌دارد. در صحنه‌ای که باید کوتاه شود، `"keep": false` یک نما را کنار می‌گذارد. اگر هیچ‌کدام نباشد، LLM آن‌ها را انتخاب می‌کند.
        `"movie_length"` در فایل همان گزینه است.
     4. نوشتن نماها و توقف در همان‌جا. متنی که قبلاً خوانده شده دوباره خوانده نمی‌شود. فیلم‌نامه برای خواندن هم کنار فایل پروژه نوشته می‌شود: `<ebook name>.fountain`.
        اصلاح در فایل پروژه انجام می‌شود، نه آنجا:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. صحنه‌ها را ویرایش کنید: `"locked": true` صحنه را همان‌طور که هست نگه می‌دارد. متن یک نما در `"sentences"` آن است، یکی در هر سطر: برای تغییر جای شروع، سطری را به نمای قبل یا بعد ببرید، و برای دو تکه کردن، نما را کپی کنید و سطرهایش را تقسیم کنید.
        `"kind"` یکی از `narration`، `speech`، `thought` یا `prompt` است، `"speaker"` یک شخصیت یا برای کس دیگر `"?"`، `"spoken"` فقط کلماتی که این شخصیت می‌گوید، بدون `said Alice` راوی (خالی: همهٔ متن).
        هیچ‌کس `prompt` را نمی‌خواند، متن آن همان چیزی است که تصویر نشان می‌دهد، به مدت `"seconds"` آن (1 تا 60، بدون آن 4 تا 8 بر اساس طول متن).
     6. انتخاب صداها و توقف در همان‌جا:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. `"voices"` را ویرایش کنید: `"file"` صدایی از `voices/` است (`eng/child/female/DaisyStudious.wav`)، یک فایل صوتی کنار فایل پروژه یا مسیر هر فایل دیگر، که مثل فایل `--voice` تمیز می‌شود.
        خالی: صدای خارج از صحنه می‌خواند، یعنی مدخلی با نام `""`. `"locked": true` وقتی سن یا جنسیت شخصیت تغییر می‌کند آن را نگه می‌دارد.
        `"narrate_speeches": false` آنچه را صدای خارج از صحنه در میان یک دیالوگ می‌گوید (`said Alice`) کنار می‌گذارد: آنجا فقط کلمات شخصیت‌ها شنیده می‌شود.
        `"narrate": false` همهٔ روایت را کنار می‌گذارد.
     8. کشیدن شخصیت‌ها و مکان‌ها (`--story_step looks`)، سپس نماها (`--story_step images`). `--image_style` سبک را انتخاب می‌کند:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` به بعضی فصل‌ها چیز دیگری می‌دهد: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        عددها `"chapter"` صحنه‌ها هستند و مقدارها همان مقدارهای `--image_style`، `--movie_motion`، `--movie_sound`، `--music_style`، `--music_volume` و `--ambience_volume`.
        آنچه آنجا نیست مثل فیلم است.
        تصویر یک شخصیت یا مکان در این سبک‌ها در `"styled"` آن است.
     9. تصویرها کنار فایل پروژه، در `<ebook name>.story_pictures/` هستند. هر شخصیت، مکان و نما `"picture"` خودش را دارد:
        `"text"` چیزی است که مدل تصویر از آن می‌خواند (سبک، ظاهرها، مکان و `"light"` صحنه به هر نما اضافه می‌شوند)، `"seed"` عددی دیگر برای تصویری دیگر، `"file"` می‌تواند تصویر خودتان باشد، `"locked": true` تصویر موجود را نگه می‌دارد.
        فقط آنچه یک اصلاح تغییر می‌دهد دوباره کشیده می‌شود: ظاهر تازهٔ آلیس و نماهایی که او در آن‌ها دیده می‌شود.
        برای دادن تصویر خودتان از یک شخصیت یا مکان پیش از آن، یک مسیر کافی است: `"picture": "alice.jpg"`، کنار فایل پروژه.
     10. برای کتاب صوتی و فیلمش، یا برای همهٔ مراحل یک‌جا، آن را بدون `--story_step` دوباره اجرا کنید. `--movie_size` یکی از `480p`، `720p`، `1080p` است یا `none` فقط برای کتاب صوتی، `--image_model none` تصویرها و در نتیجه فیلم را کنار می‌گذارد:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` نماهایی را به حرکت درمی‌آورد که در آن‌ها شخصیتی در حال حرف زدن دیده می‌شود، `all` بقیه را هم. هر نما `"motion"` خودش را دارد:
         `"mode"` یکی از `auto`، `speaks`، `moves` یا `still` است، `"text"` آنچه حرکت می‌کند، به انگلیسی (خالی: LLM آن را می‌نویسد)، `"seed"` عددی دیگر برای برداشتی دیگر.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         آن را همراه `--story_step images` هم بدهید تا این متن‌ها را پیش از فیلم بخوانید و اصلاح کنید. فقط آنچه تغییر کرده دوباره ساخته می‌شود:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` زیر صداها موسیقی می‌گذارد، `ambience` آواهای مکان را، `all` هر دو را. آن را همراه `--story_step sounds` بدهید تا نوشته و ساخته شوند و همان‌جا متوقف شود.
         هر صحنه `"music"` و `"ambience"` خودش را دارد: `"text"` چیزی است که مدل صدا می‌خواند، به انگلیسی، `"seed"` عددی دیگر برای نمونه‌ای دیگر، `"file"` می‌تواند فایل خودتان باشد، `"on": false`، یا فقط `"music": false`، آن را کنار می‌گذارد.
         `"music_style"`، `"music_volume"` و `"ambience_volume"` (درصد) برای کل فیلم هستند، مانند `--music_style`، `--music_volume` و `--ambience_volume`، `"chapter_options"` به یک فصل مقدارهای دیگری می‌دهد: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: هنگام اولین استفاده دانلود می‌شود (2.7 GB برای کوچک‌ترین) و llama.cpp آن را روی GPU شما، یا به‌کندی روی CPU اجرا می‌کند. `--llm_model` یکی دیگر را انتخاب می‌کند، حتی هر فایل `.gguf` را.
     برای مک با CPU اینتل، llama.cpp بسته‌ای ندارد: بار اول کامپایل می‌شود، 5 تا 30 دقیقه، با `cmake` که e2v نصب می‌کند و کامپایلر macOS (`xcode-select --install`).
     LLM روی این دستگاه‌ها کند است، به‌ویژه با 8 GB رم: رایانهٔ دیگری می‌تواند سرور آن باشد، پایین را ببینید.
   - **تصویرهای شما** از شخصیت‌ها و مکان‌ها، JPEG، PNG یا WebP: LLM به هرکدام نگاه می‌کند و آنچه می‌بیند می‌نویسد، و همین کلمات، نه کلمات برگه، در پرامپت هر نمایی هستند که این شخصیت یا این مکان را دارد.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` چهره و موی شخصیت را از تصویر شما می‌گیرد و برای لباس و مکان‌ها فقط کلمات را دارد.
     یک چهرهٔ تنها که به دوربین نگاه می‌کند و خیلی دور نیست بهترین نتیجه را می‌دهد. برای دیدن، LLM به یک فایل دیگر نیاز دارد که بار اول دانلود می‌شود (0.7 GB برای کوچک‌ترین). فایل `.gguf` خودتان باید فایل `mmproj` خود را کنارش داشته باشد و سرور خودتان مدلی که تصویر می‌خواند: بدون آن، کلمات برگه به کار می‌روند و به شما گفته می‌شود.
   - **سرور LLM خودتان** (Ollama، LM Studio، vLLM، یک API ابری...): `--llm_url`، برای رابط وب هم. متن کتاب، و تصویرهای شما از شخصیت‌ها و مکان‌ها، به آن سرور فرستاده می‌شوند.
     اولین مدل آن استفاده می‌شود، `--llm_model` یکی دیگر را انتخاب می‌کند. کلید API فقط در متغیر محیطی گذاشته می‌شود، هرگز نه در خط فرمان و نه در رابط کاربری: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **مدل تصویر**: `--image_model`، هنگام اولین استفاده دانلود می‌شود. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)، 16 GB) برای GPU با 12 GB یا بیشتر، چهره‌ها، لباس‌ها و مکان‌ها را حفظ می‌کند.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm)، 5.5 GB) برای GPU کوچک‌تر یا CPU ساده‌تر است.
     این مدل چهره و موی هر شخصیت را، از چهره‌نگاره‌ای که کشیده یا از تصویر شما، با [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2.6 GB بیشتر) حفظ می‌کند: چهره‌نگاره را آن‌قدر دوباره بکشید تا بپسندید، همهٔ نماها از آن پیروی می‌کنند.
     لباس‌ها و مکان‌ها فقط از ظاهر نوشته‌شده پیروی می‌کنند، و همین‌طور دو نفر که از دور دیده می‌شوند، و سه نفر یا بیشتر در یک نما: وگرنه چهره‌هایشان با هم قاطی می‌شد.
     خنده یا فریاد با چهرهٔ حفظ‌شده ملایم‌تر است. روی CPU با 4 هسته، هر تصویر با آن حدود 30 ثانیه و با `flux2-klein` بین 1.5 تا 4 دقیقه طول می‌کشد: برای یک رمان کامل از GPU استفاده کنید.
   - **فیلم**: `--movie_size`، به‌طور پیش‌فرض 720p. روی CPU با 4 هسته حدود 6 برابر سریع‌تر از مدت خودش ساخته می‌شود، `1080p` با نصف آن سرعت. یک ساعت حدود 0.5 GB است، و همین اندازه هم در پوشهٔ تبدیل، تا بتوان جمله‌ای را بدون ساختن دوبارهٔ همه‌چیز اصلاح کرد.
     حاشیهٔ یک‌دستی که دور یک نقاشی مانده بریده می‌شود. تصویرها حدود 1024 پیکسل عرض دارند: `1080p` فیلم را روان‌تر می‌کند، نه واضح‌تر. نماهای کوتاه‌تر از 2 ثانیه در یک صحنه یک تصویر مشترک دارند.
   - **حرکت**: `--movie_motion`، به‌طور پیش‌فرض هیچ. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB برای دانلود) برای شخصیت‌هایی که حرف می‌زنند، [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) برای نماهای دیگر، روی GPU با 12 GB یا بیشتر و 32 GB رم: صداها و متن‌ها را با مدلی 18 GB می‌خوانند که هنگام کمبود حافظه به دیسک می‌رود.
     روی CPU کار می‌کند اما هر ثانیهٔ فیلم حدود یک ساعت طول می‌کشد.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     هر دیالوگ برای مدل دست‌کم 4.7 ثانیه است، حتی یک کلمه. نمایی که نتوان ساخت زوم آرامش را نگه می‌دارد، فیلم هرگز برای آن متوقف نمی‌شود.
     وقتی یک نفر در تصویر باشد بهتر از همیشه حرف می‌زند: با دو نفر، دیگری هم ممکن است لب‌هایش را تکان دهد، برای این نما `still` یا `moves` را انتخاب کنید.
   - **صدا**: `--movie_sound`، به‌طور پیش‌فرض هیچ. موسیقی از مدل میان‌پرده‌ها (`--interlude_model`) می‌آید، بر اساس حال‌وهوای صحنه: صحنه‌های یک فصل با حال‌وهوای یکسان یک موسیقی مشترک دارند.
     صدای محیط از [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4.5 GB برای دانلود) می‌آید، بر اساس مکان و زمان آن. هر دو پیش از حرف زدن کسی آرام می‌شوند و بعد برمی‌گردند، و جایشان را به میان‌پرده می‌دهند.
     در یک صحنهٔ طولانی موسیقی گاهی استراحت می‌کند. روی CPU با 4 هسته برای هرکدام حدود 2 دقیقه حساب کنید، نمونهٔ یکسان فقط یک بار ساخته می‌شود.
     فقط فیلم آن‌ها را دارد، کتاب صوتی همان‌طور که هست می‌ماند. در `<ebook name>.story_sounds/` هستند. صدایی که نتوان ساخت کنار گذاشته می‌شود، فیلم هرگز برای آن متوقف نمی‌شود.

### راهنمای کامل با فهرست همه پارامترهای قابل استفاده
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (همه سیستم‌عامل‌ها)
     ```bash
     ebook2videobook --help
     ```
   - **یا برای همه سیستم‌عامل‌ها**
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

توجه: در حالت gradio/gui، برای لغو یک تبدیل در حال اجرا، کافی است روی [X] مؤلفه بارگذاری کتاب الکترونیکی کلیک کنید.
نکته: اگر به مکث کمی بیشتر نیاز است، برای ۳ ثانیه '[pause:3]' و غیره را اضافه کنید.

<a id="docker"></a>
### Docker
1. **کلون کردن مخزن**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **ساخت کانتینر**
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
4. **اجرای کانتینر:**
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
- توجه: MPS در Docker در دسترس نیست، بنابراین باید از CPU استفاده شود
- توجه: حجم نام‌گذاری‌شده `e2v_venvs` موتورهای TTS را در محیط مجازی خودشان (GPT-SoVITS، Zonos2، Zonos3، OmniVoice، F5-TTS، ZipVoice، Orpheus، Spark-TTS، ChatTTS، OpenVoice، MeloTTS، CSM، Kitten TTS و غیره) نگه می‌دارد.
  بین اجراهای کانتینر حفظ می‌کند، بنابراین هر بار دوباره نصب نمی‌شوند. برای بازنشانی آن‌ها: `docker volume rm e2v_venvs`

<a id="tools"></a>
## ابزارها
ابزارهای مستقلی که با پایتون خود e2v اجرا می‌شوند (`python_env`، که در اولین اجرای e2v ساخته می‌شود).

<a id="preload-models"></a>
### پیش‌بارگیری مدل‌ها برای نصب آفلاین: `tools/preload_models.py`
همه مدل‌هایی را که e2v استفاده می‌کند (موتورهای TTS و نسخه‌های fine-tune آن‌ها، تبدیل صدا، stanza، pyannote، demucs،
جداکنندهٔ صدا، میان‌پرده‌های موسیقی، LLM، مدل تصویر و مدل‌های ویدیویی استوری‌بورد، بسته‌های argos-translate، داده‌های tesseract، jieba و صداها) در یک پوشه دانلود می‌کند که چیدمان آن
دقیقاً مانند `./models` است، مثلاً یک فلش USB. در دستگاه آفلاین، آن پوشه را در `./models` مربوط به e2v کپی کنید
و پوشه `voices` را که کنار آن نوشته شده در `./voices` مربوط به e2v.
هر کار تمام‌شده در `<models_dir>/.e2a_downloads.json` ثبت می‌شود: اجرای دوباره کارهای انجام‌شده را رد می‌کند و
کارهای قطع‌شده (ctrl-c، خرابی، جدا شدن فلش) را پس از حذف فایل‌های ناقص‌شان از نو شروع می‌کند.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` کارها و وضعیت آن‌ها (انجام‌شده، قطع‌شده، در انتظار) را بدون دانلود چیزی فهرست می‌کند.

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
### ترجمه کتاب‌های الکترونیکی خارج از e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
فایل‌های EPUB/AZW3، یک پوشه کامل (`-r` برای زیرپوشه‌هایش) یا فهرستی از مسیرها (`@list.txt`) را
به صورت آفلاین به کتاب‌های الکترونیکی ترجمه‌شده تبدیل می‌کند، با افزونه calibre به نام Argos Translate که در این فایل همراه است:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. مستقل از تبدیل کتاب صوتی است: فقط کتاب الکترونیکی می‌نویسد.
به calibre نیاز دارد (که e2v از قبل لازم دارد) و روی `python_env` و بسته‌های argos-translate خود e2v اجرا می‌شود:
جفت زبانی که e2v از قبل استفاده می‌کند دوباره دانلود نمی‌شود، جفت ناموجود در اولین استفاده دانلود می‌شود.
افزونه در اولین استفاده در پروفایل calibre مخصوص e2v (`./run`) نصب می‌شود و calibre شما دست‌نخورده می‌ماند.
`--to fra,ara,spa` همزمان به چند زبان ترجمه می‌کند، برای هر زبان یک کتاب، و `--to all` به همه
زبان‌هایی که از زبان مبدأ قابل دسترسی‌اند (`--from`، وگرنه زبان خود هر کتاب؛ با `--no_download` فقط جفت‌زبان‌های نصب‌شده).
`--list --from eng` زبان‌هایی را که انگلیسی به آن‌ها ترجمه می‌شود فهرست می‌کند (نصب‌شده، قابل دانلود، یا از طریق انگلیسی برای
یک زبان مبدأ دیگر).
سایر قالب‌هایی که `ebook-convert` در calibre می‌خواند (PDF، DOCX، MOBI، TXT، ...) یک بار پیش از
نخستین زبان به EPUB تبدیل و به صورت EPUB ترجمه می‌شوند: وقتی زبانی مشخص نکرده باشند، که در PDF و TXT رایج است، `--from` لازم است.
بدون `-o` یا `--output_dir`، هر ترجمه کنار کتاب خود با نام `<name>.<lang>.<ext>` ذخیره می‌شود،
و کتابی که ترجمه‌اش از قبل وجود دارد رد می‌شود (`--overwrite` برای ترجمه دوباره).
اجراکننده‌های پوشه `tools/` فایل `tools/translate_ebook/translate_ebook.py` را با `python_env` اجرا می‌کنند، بدون نیاز به فعال‌سازی،
از هر پوشه‌ای (مسیرهای نسبی از محل اجرا محاسبه می‌شوند):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - یا مستقیماً با پایتون `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). اگر با پایتون دیگری اجرا شود،
     اسکریپت خودش را دوباره با پایتون `python_env` اجرا می‌کند.
   - **Docker**: آن را داخل کانتینر e2v اجرا کنید، مثلاً `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     با مسیرهایی که از داخل کانتینر دیده می‌شوند.
   - **سرعت**: argostranslate با پیش‌فرض‌های خودش اجرا می‌شود (CTranslate2 تعداد رشته‌ها و سریع‌ترین نوع محاسبه را انتخاب می‌کند،
     int8 روی CPU)، نه با یک رشته float32 مانند e2v. برای تغییر آن‌ها `ARGOS_INTRA_THREADS` یا `ARGOS_COMPUTE_TYPE` را تنظیم کنید.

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
### یک کتاب صوتی را از نظر توهم بررسی کنید: `tools/check_audiobook_hallucinations.py`
جملات یک کتاب صوتی e2v تکمیل‌شده را که متن آنها خوانده نمی‌شود، فهرست می‌کند: گفتار نامفهوم، یک کلمه یا عبارت که دو بار گفته می‌شود
یا حذف شده باشد، قبل یا بعد از متن زمزمه کند، جمله برای متن خود خیلی طولانی یا خیلی کوتاه باشد (XTTS و سایر
موتورهای خودرگرسیو هر چند وقت یکبار این کار را انجام می‌دهند). فقط گزارش: کتاب صوتی تغییر نمی‌کند، شما تصمیم می‌گیرید که چه چیزی را دوباره انجام دهید.
این برنامه `.vtt` e2v را که در کنار هر کتاب صوتی نوشته شده است، می‌خواند (یک نشانه برای هر جمله)، هر جمله را با
`facebook/mms-1b-all` (1162 زبان، حدود 4 گیگابایت، در اولین استفاده در `./models/tts` دانلود می‌شود) و
حروف هر دو متن، رومی‌نویسی شده‌اند، بنابراین هر نوع خطی قابل استفاده است. محدودیت‌ها از خود کتاب ناشی می‌شوند (میانه‌های تمام
جملات)، نام‌ها یا یک متن دشوار، این مشکلات را برای کل کتاب ایجاد می‌کنند، در حالی که توهم برجسته می‌شود.
جملاتی که کمتر از 10 حرف دارند و جملاتی که هنوز حاوی اعداد هستند، فقط مورد بررسی طول قرار می‌گیرند، همچنین جملاتی که به زبانی هستند که MMS آن را نمی‌شناسد.
یک کلمهٔ 5 حرفی یا بیشتر که حذف شده است، تشخیص داده می‌شود (همهٔ 19 جملهٔ XTTS که با حذف یک کلمه خوانده می‌شوند)، یک بار در یک بازهٔ زمانی کوتاه
صدای اطراف آن تأیید می‌کند که این کلمه وجود ندارد: تشخیص‌دهنده یک کلمه را در ابتدای یا انتهای یک جمله طولانی حذف می‌کند
که خودش می‌شنود. یک کلمه 3 یا 4 حرفی که حذف شده است، معمولاً این‌طور نیست: تشخیص‌دهنده کلمات کوتاه را حتی در صدای با کیفیت خوب نیز حذف می‌کند.
هر جمله علامت‌گذاری‌شده به محض یافتن چاپ می‌شود و همه آنها دوباره در یک جدول در پایان، بر اساس بلوک و
شماره جملات همانطور که e2v آنها را شماره‌گذاری می‌کند (از 0). هر جمله با مشکل خود، متن خود، آنچه به جای آن شنیده شد و
مقادیر آن در `<audiobook>.hallucinations.json` ذخیره می‌شود. در حین اجرا، یک جمله بر اساس جملات قبل از آن ارزیابی می‌شود
این، جدول مربوط به کل کتاب: جمله‌ای که زودتر چاپ شده است را می‌توان در پایان پاک کرد، خط زیر جدول این را می‌گوید. اعداد از `.vtt` می‌آیند (e2v هر نشانه را `block <n> sentence <n>` نام‌گذاری می‌کند)؛ در کتاب صوتی که قبلاً ساخته شده است،
بلوک‌ها از فصل‌های آن شمارش می‌شوند، پس از اینکه یک بلوک از تبدیل حذف شود.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - یک پوشه هر کتاب صوتی موجود در آن را که دارای `.vtt` است (همه بخش‌های یک کتاب صوتی تقسیم‌شده) بررسی می‌کند.
   - `--language` برای کتاب ترجمه‌شده مورد نیاز است: برچسب زبان آن، زبان کتاب الکترونیکی را حفظ می‌کند.
   - **دستگاه**: `--device` نام‌های e2v، `cpu`، `cuda`، `rocm`، `xpu`، `mps` یا `jetson` را می‌گیرد (دقت نیم‌میزان در
     GPUها اما MPS). به‌طور پیش‌فرض، این همان دستگاهی است که e2v برای آن نصب شده است، و وقتی آن دستگاه قابل استفاده نباشد، از پردازنده استفاده می‌شود.
   - **سرعت**: تبدیل 7.6 دقیقه صوت با استفاده از 4 هسته CPU، 2.3 تا 5.4 دقیقه طول کشید؛ برای یک کتاب کامل، استفاده از GPU بهترین گزینه است.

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
### تبدیل یک فصل از استوری‌بورد به ویدیو: `tools/chapter2video/chapter2video.py` (نمونهٔ اولیه)
فیلم یک فصل از [storyboard](#storyboard) را بدون تبدیل کل کتاب می‌سازد تا صداها و تصویرها را روی آن امتحان کنید: یک صدا برای هر شخصیت، یک تصویر برای هر نما با زوم یا حرکت افقی آرام، زیرنویس‌هایی که می‌توان خاموش کرد.
`<ebook name>.story.json` را می‌خواند، اصلاح‌شده یا نه: اینکه چه کسی حرف می‌زند، نماها و آنچه نشان می‌دهند از آنجا می‌آید.
مدل‌ها و بسته‌ها هنگام اولین استفاده دانلود می‌شوند.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. مثل فیلم یک کتاب کامل سرهم می‌شود، هر تصویر وقتی نمایش شروع می‌شود عوض می‌شود.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - یک‌باره: اگر به‌جای استوری‌بورد یک کتاب به آن بدهید، اول از e2v می‌خواهد استوری‌بورد را بنویسد (کل کتاب خوانده می‌شود).
   - برای اصلاح یک گوینده، یک نما یا یک ظاهر، استوری‌بورد را در رابط وب یا دستی ویرایش کنید، حتی آنچه را مدل تصویر می‌خواند (`"picture"`).
     صداها در `voices.json` هستند، در پوشهٔ کار (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` هر دو را می‌نویسد و متوقف می‌شود. همان دستور را دوباره اجرا کنید تا فقط آنچه پس از یک اصلاح می‌آید دوباره انجام شود.
   - تصویر اصلاح‌شده به‌تنهایی دوباره کشیده می‌شود. با اصلاح یک صدا، گوینده یا جمله، کل فصل دوباره گفته می‌شود.
   - صدا یا متن انگلیسی‌ای که اصلاح کرده‌اید می‌ماند تا وقتی برگه یا نمایی که از آن آمده در استوری‌بورد تغییر کند.
   - شخصیتی که `"keep": false` دارد نه کشیده می‌شود و نه صدا می‌گیرد. کسی را که استوری‌بورد نامش را نمی‌گوید (`?`) راوی می‌خواند.
   - نماهای کوتاه‌تر از `--min_shot` ثانیه تصویر همسایه‌هایشان در صحنه را شریک‌اند.
   - **سرعت**: روی 4 هستهٔ CPU، فصلی 110 کلمه‌ای (ویدیویی 1 دقیقه‌ای) 8 دقیقه برای استوری‌بورد، 2 تا 3 دقیقه برای متن‌های انگلیسی، 5 دقیقه برای صداها (XTTS) و 20 تا 30 ثانیه برای هر تصویر با `dreamshaper-lcm` زمان برد؛ `flux2-klein` برای هرکدام 1.5 تا 4 دقیقه لازم دارد.
     برای یک فصل واقعی، راه درست GPU است.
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
## صداهای کلون‌شده
شما می‌توانید هر فایل صوتی را با هر یک از فرمت‌های صوتی پشتیبانی‌شده آپلود کنید، مدت زمان ایده‌آل حدود ۱ تا ۵ دقیقه است.
فرقی نمی‌کند که صدای ضبط شده نویز پس‌زمینه داشته باشد یا موسیقی در حال پخش باشد - E2V صدا را برای شما واضح‌تر می‌کند.
پس‌زمینه به طور پیش‌فرض توسط demucs (htdemucs) یا توسط [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator) حذف می‌شود
در audio.cpp با `default_voice_separation_engine = 'voice_isolator'` در `lib/conf.py` (اگر نتواند اجرا شود، demucs کنترل را به دست می‌گیرد).

لیست صداهای کلون شده داخلی عمدتاً به زبان انگلیسی است. اگر به صداهایی به زبان‌های دیگر نیاز دارید تا رسماً ...
به لیست اضافه شد، لطفا با ما تماس بگیرید تا پس از بررسی، آنها را اضافه کنیم.

<a id="fine-tuned-tts-models"></a>
## مدل‌های TTS تنظیم‌دقیق‌شده (fine-tuned)
<a id="fine-tune-your-own-tts-model"></a>
#### مدل TTS خودتان را به طور دقیق تنظیم کنید

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### حذف نویز از داده‌های آموزشی

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### مجموعه مدل‌های TTS تنظیم‌دقیق‌شده

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

برای مدل سفارشی XTTSv2، یک کلیپ صوتی مرجع از صدا اجباری است:

## سفارشی‌سازی شخصی شما برای Ebook2Videobook
شما آزادید libs/conf.py را برای افزودن یا حذف تنظیمات دلخواه خود تغییر دهید. اگر قصد این کار را دارید، کافی است یک
نسخه از conf.py اصلی تهیه کنید تا در هر به‌روزرسانی ebook2videobook بتوانید از conf.py تغییریافته خود نسخه پشتیبان بگیرید و
نسخه اصلی را بازگردانید. باید همین روند را برای models.py نیز برنامه‌ریزی کنید. اگر می‌خواهید مدل سفارشی خود را
به یک مدل رسمی تنظیم‌دقیق‌شده ebook2videobook تبدیل کنید، لطفاً با ما تماس بگیرید تا آن را به فهرست پیش‌تنظیم‌ها اضافه کنیم.

<a id="reverting-to-older-versions"></a>
## بازگشت به نسخه‌های قدیمی‌تر
نسخه‌ها را می‌توانید اینجا پیدا کنید -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## مشکلات رایج:
- پردازنده گرافیکی NVIDIA/ROCm/XPU/MPS من شناسایی نمی‌شود؟؟ -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU کند است (روی CPU سرور SMP بهتر است) در حالی که GPU می‌تواند تبدیل تقریباً بلادرنگ داشته باشد.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (با این حال شبیه‌سازی صدای zero-shot ندارد، و صداها با کیفیت Siri هستند، اما روی cpu بسیار سریع‌تر است).
- «مشکلاتی با وابستگی‌ها دارم» - کافی است از docker استفاده کنید، کاملاً مستقل است و حالت بدون رابط دارد،
   برای اطلاعات بیشتر پارامتر  را به انتهای دستور docker run اضافه کنید. `--help`
- «مشکل قطع شدن صدا دارم!» - لطفاً یک ISSUE در این مورد ایجاد کنید،
   ما به همه زبان‌ها صحبت نمی‌کنیم و برای تنظیم دقیق منطق تقسیم جمله به توصیه کاربران نیاز داریم.😊
- «مسیر این پوشه ebook2videobook خیلی طولانی است»، یا اینکه Piper با `Error processing file '.../phontab'` متوقف می‌شود؟
   Piper داده‌های espeak-ng خود را از `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br> می‌خواند
   (`python_env\Lib\site-packages\piper\espeak-ng-data` در ویندوز) و نمی‌توان آن را بیش از 159 بایت (229 در ویندوز) باز کرد،<br>
   بنابراین خود مسیر پوشه باید حداکثر 98 کاراکتر در Linux/MacOS و 179 کاراکتر در Windows باشد (یک کاراکتر غیر ASCII معادل 2 تا 4 کاراکتر حساب می‌شود).<br>
   اسکریپت‌های راه‌اندازی آن را در هر بار شروع، قبل از نصب هر چیزی، بررسی می‌کنند و در یک پوشه طولانی‌تر، که یک پوشه نصب‌شده نیز هست، متوقف می‌شوند.<br>
   پوشه را به یک مسیر کوتاه‌تر منتقل کنید، `python_env` و مدل‌های آن همراه با آن منتقل می‌شوند (pip / pipx / Nix: سپس `E2V_HOME` را روی مسیر جدید آن تنظیم کنید).

## ***** نقشه راه *****
- تمام ویژگی‌ها برای مشارکت‌های عمومی باز هستند ⭐
- هرگونه کمک از افرادی که به یکی از زبان‌های پشتیبانی‌شده صحبت می‌کنند تا به ما در بهبود مدل‌ها کمک کنند ⭐
- [x] پیش‌نمایش بلوک‌ها/فصل‌ها پیش از شروع تبدیل
- [x] ویرایش به‌ازای هر جمله تبدیل‌شده برای تغییر دقیق متن
- [x] تولید مقدمه، میان‌پرده و پایان موسیقی؛ ویرایش میان‌پرده‌ها و پایان‌ها
- [x] یکپارچه‌سازی برچسب‌های SML برای صدا، مکث، وقفه و تغییرات بیشتر
- [x] اطلاعات پارامتر -h -help به زبان‌های مختلف
- [x] اسکن OCR برای PDF / JPG / BMP / PNG / TIFF
- [x] پوشه Notebooks [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] اطمینان از اینکه تقسیم متن چینی کلمات را تقسیم نکند و بهبود زمان‌بندی مکث‌ها [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] داکرفایل
- [x] آهنگسازی داکر
- [x] پودمن آهنگسازی
- [x] دفترچه Kaggle
- [x] دفترچه Google Colab
- [x] یکپارچه‌سازی Audiobookshelf
- [x] گزینه ترجمه کتاب الکترونیکی
- [x] انتخاب‌های قالب خروجی
- [x] تبدیل چندپردازشی
- [x] تبدیل دسته‌ای پوشه کتاب الکترونیکی
- [x] تشخیص دستگاه GPU
- [x] حذف نویز هرگونه صدای مرجع پس‌زمینه برای آپلود شبیه‌سازی صدا
- [x] آپلود مدل سفارشی و تنظیم‌شده

#### درخواست های کاربر
- [ ] افزودن مدل زبانی پرتغالی اروپایی حداقل برای xttsv2، fairseq، vits، piper (از کمک استقبال می‌شود)
- [ ] افزودن مدل زبانی سندی حداقل برای xttsv2، fairseq، vits، piper (از کمک استقبال می‌شود)

#### موتورهای TTS
- [x] DramaBox ( 1] https://github.com/dramabox-ai/dramabox)[cite:
- [x] FireRed Audio / FireRedTTS3 ( 1] https://github.com/FireRedTeam/FireRedTTS)[cite:
- [x] گفتار ماهی / صدای ماهی ( 1) https://github.com/fishaudio/fish-speech)[cite:
- [x] صدای هیگز TTS ( 1) https://github.com/higgs-audio/higgs-audio)[cite:
- [x] Maya1 ( 1] https://github.com/maya-ai/maya1)[cite:
- [x] OmniVoice ( 1] https://github.com/k2-fsa/OmniVoice)[cite:
- [x] F5-TTS ( 1) https://github.com/swivid/f5-tts)[cite:
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS ( 1) https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite:
- [x] VibeVoice ( 1] https://github.com/vibevoice-community/VibeVoice)[cite:
- [x] VoxCPM2 ( 1) https://github.com/voxcpm/voxcpm)[cite:
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS کلم (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), وزن‌ها CC BY-NC 4.0 (فقط برای استفاده غیرتجاری)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS ( 1] https://github.com/voxtral/voxtral-tts)[cite:
- [x] چت باکس ( 1) https://github.com/resemble-ai/chatterbox)[cite:
- [x] CosyVoice / CosyVoice3 ( 1) https://github.com/FunAudioLLM/CosyVoice)[cite:
- [x] فهرست-tts / فهرست TTS2 ( 1) https://github.com/index-tts/index-tts)[cite:
- [x] XTTSv2 ( 1) https://github.com/coqui-ai/XTTS)[cite:
- [x] صدای نسیم ( 1) https://github.com/FreedomIntelligence/Breeze-TTS)[cite:
- [x] Confucius4 TTS ( 1) https://github.com/confucius-tts/confucius4)[cite:
- [x] نقطه‌ها TTS ( 1) https://github.com/dot-audio/dots-tts)[cite:
- [x] GPT-SoVITS ( 1) https://github.com/RVC-Boss/GPT-SoVITS)[cite:
- [x] Kokoro-TTS ( 1] https://github.com/hexgrad/kokoro)[cite:
- [x] KugelAudio ( 1] https://github.com/kugel-audio/kugelaudio)[cite:
- [x] TTS زاغی ( 1) https://github.com/magpie-tts/magpie-tts)[cite:
- [x] MioTTS ( 1] https://github.com/mio-tts/miotts)[cite:
- [x] Moss TTS محلی / نانو ( 1) https://github.com/OpenBMB/MossTTS)[cite:
- [x] NewTTS / NeuTTS ( 1) https://github.com/neuphonic/neutts)[cite:
- [x] Pocket TTS ( 1] https://github.com/pocket-tts/pocket-tts)[cite:
- [x] گرادیوم فونون ( 1) https://github.com/gradium-ai/xn-ptts)[cite:
- [x] Supertonic ( 1] https://github.com/supertone-inc/supertonic)[cite:
- [x] Irodori TTS ( 1] https://github.com/irodori-tts/irodori-tts)[cite:
- [x] Piper ( 1] https://github.com/rhasspy/piper)[cite:
- [x] VITS ( 1] https://github.com/jaywalnut330/vits)[cite:
- [x] Fairseq ( 1] https://github.com/facebookresearch/fairseq)[cite:
- [x] GlowTTS ( 1) https://github.com/jaywalnut330/glow-tts)[cite:
- [x] Tacotron2 ( 1] https://github.com/NVIDIA/Tacotron2)[cite:
- [x] Tortoise ( 1] https://github.com/neonbjb/tortoise-tts)[cite:
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Bark ( 1] https://github.com/suno-ai/bark)[cite:
- [x] YourTTS ( 1] https://github.com/Edresson/YourTTS)[cite:
- [x] اورفئوس-TTS ( https://github.com/canopyai/Orpheus-TTS)
- [x] اوپن ویس ( https://github.com/myshell-ai/OpenVoice)
- [x] چتTTS ( https://github.com/2noise/ChatTTS)
- [x] جرقه-TTS ( https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS ( https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini در audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM ( https://github.com/SesameAILabs/csm)

#### ترجمه Readme
- [x] عربی (عربی)
- [x] چینی (ژو)
- [x] انگلیسی (eng)
- [x] اسپانیایی (اسپا)
- [x] فرانسوی (fra)
- [x] آلمانی (deu)
- [x] ایتالیایی (ita)
- [x] پرتغالی (por)
- [x] لهستانی (pol)
- [x] ترکی (تور)
- [x] روسی (روسی)
- [x] هلندی (nld)
- [x] چک (ces)
- [x] ژاپنی (ژاپنی)
- [x] هندی (هین)
- [x] بنگالی (بن)
- [x] مجارستانی (هون)
- [x] کره‌ای (کور)
- [x] ویتنامی (vie)
- [x] سوئدی (swe)
- [x] فارسی (fas)
- [x] یوروبا (یور)
- [x] سواحیلی (swa)
- [x] اندونزیایی (indonesia)
- [x] اسلواکی (slk)
- [x] کرواتی (hrv)

#### سازگاری با سیستم عامل
- [x] 🪟 ویندوز x86
- [ ] 🪟 ARM Windows (پشتیبانی نمی‌شود)
- [x] 🍎 مک اینتل x86
- [x] 🍎 مک اپل سیلیکون
- [x] 🐧 لینوکس x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## مشارکت
قبل از باز کردن یک مشکل یا درخواست pull، [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md) را بخوانید: قوانین نرمال‌سازی کد پایتون،
گردش کار درخواست انشعاب و pull، راهنمای رابط کاربری گرافیکی و ترجمه‌های README، اضافه کردن موتور TTS، آزمایش.

## اهدای سخت‌افزار برای آزمایش‌های بتا مورد نیاز است
ما هر نوع سخت‌افزاری را برای آزمایش توسعه خود می‌پذیریم، مانند:
- انویدیا از کودا = 11.8 پشتیبانی می‌کند
- کارت‌های اینتل XPU
- کارت‌های گرافیک ROCm AMD که از ROCm =5.7 پشتیبانی می‌کنند
- لپ‌تاپ HP Fury G10/G11 یا Dell 7780 I7 یا I9

## قیمت
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS)] -- یک جعبه ابزار یادگیری عمیق برای تبدیل متن به گفتار، که در تحقیقات و تولید، آزمایش خود را پس داده است.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl)] -- موتور تبدیل متن به گفتار عصبی سریع و محلی.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- کد استنتاج ggml برای Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- کد استنتاج ggml برای Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp)] -- یک موتور استنتاج کاملاً یکپارچه C++ برای مدل‌های صوتی، با پشتیبانی ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- مدل موسیقی Google Magenta، که برای قطعات بین آهنگ‌ها در کنار MusicGen استفاده می‌شود (وزن‌ها CC BY 4.0).

<a id="special-thanks"></a>
## تشکر ویژه
به اطلاع همه مشارکت‌کنندگان مالی و کدنویسی می‌رساند که هر مشارکت و پیشنهادی به بهبود کیفیت E2V کمک می‌کند.