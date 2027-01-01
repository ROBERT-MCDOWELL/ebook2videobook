<a id="ebook2videobook"></a>
# 📚 تحويل الكتاب الإلكتروني إلى كتاب مسموع (E2V)
> [!NOTE]
**المرحلة المبكرة من التطوير: يحول ebook2videobook الكتاب الإلكتروني إلى فيلم، انظر [Storyboard of the movie](#storyboard).**<br>
يبدأ من [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24، بواسطة درو توماسون والمساهمين معه (Apache 2.0)،<br>
ولا يزال يقوم بكل ما يقوم به ebook2audiobook: تحويل الكتاب الإلكتروني إلى كتاب صوتي. تصف معظم المعلومات الواردة أدناه ذلك.<br>
ليس على PyPI ولا على Docker Hub حتى الآن: قم بتثبيته من هذا المستودع وقم بإنشاء صورة Docker محليًا.

محول وحدة المعالجة المركزية/وحدة معالجة الرسومات من الكتاب الإلكتروني إلى الكتاب الصوتي مع الفصول والبيانات الوصفية<br/>
باستخدام محركات TTS المتقدمة وأكثر من ذلك بكثير.<br/>
يدعم استنساخ الصوت و 1696 لغة!
> [!IMPORTANT]
**هذه الأداة مخصصة للاستخدام مع الكتب الإلكترونية المكتسبة بشكل قانوني فقط.** <br>
المؤلفون ليسوا مسؤولين عن أي سوء استخدام لهذا البرنامج أو أي عواقب قانونية ناتجة عنه. <br>
استخدم هذه الأداة بمسؤولية ووفقًا لجميع القوانين المعمول بها.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### بفضل دعم مطوري ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### التشغيل محليًا
التعليمات [![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### تشغيل عن بعد
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### واجهة المستخدم الرسومية
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>انقر لمشاهدة صور واجهة المستخدم الرسومية للويب</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## تجريبي

**عرض تجريبي صوتي افتراضي جديد**

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>المزيد من العروض التوضيحية</summary>

**ASMR Voice**

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**صوت يوم ممطر**

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**صوت سكارليت**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**ديفيد أتينبورو فويس**

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**مثال**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## جدول المحتويات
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
## السمات
- 🔧 **محركات تحويل النص إلى كلام (TTS) المدعومة**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **تحويل صيغ ملفات متعددة**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **TextArea** لتحويل نص قصير في الصوت مباشرة
- 🔍 **مسح التعرف الضوئي على الحروف** للملفات التي تحتوي على صفحات نصية كصور
- 🔊 **تحويل النص إلى كلام عالي الجودة** من الصوت القريب من الصوت الحقيقي إلى الصوت القريب من الصوت الحقيقي
- 🗣️ **استنساخ صوتي اختياري** باستخدام ملفك الصوتي الخاص
- 🌐 **يدعم 1696 لغة** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **صديقة للموارد المنخفضة** — تعمل على **ذاكرة وصول عشوائي بسعة 2 جيجابايت/ذاكرة وصول عشوائي بسعة 1 جيجابايت (الحد الأدنى )**
- 🎵 **تنسيقات إخراج الكتاب الصوتي**: أحادي أو ستيريو `aac`، `flac`، `mp3`، `m4b`، `m4a`، `mp4`، `mov`، `ogg`، `wav`، `webm`
- 🎭 **لوحة القصة المصورة للكتاب الإلكتروني** التي أنشأها نموذج لغوي كبير، على هذا الجهاز أو على خادمك الخاص: من يقول كل سطر، والشخصيات، والمشاهد، واللقطات، ثم صوت واحد لكل شخصية، وصورة واحدة لكل لقطة، والموسيقى والأجواء لكل مشهد، لتصحيحها قبل الفيلم ([see below](#storyboard))
- 🎬 **فيلم الكتاب الإلكتروني** (`mp4`)، تم إنتاجه باستخدام الكتاب الصوتي: صور اللقطات بالحركة البطيئة، أو تم تحريكها بواسطة نموذج فيديو مع حركة الشفاه على الصوت (GPU)، والأصوات، والفصول، والترجمات ([see below](#storyboard))
- 🧠 **علامات SML مدعومة** — تحكم دقيق في الفواصل والإيقاف المؤقت والتبديل الصوتي والمزيد ([see below](#sml-tags-available))
- 🧩 **نموذج مخصص اختياري** باستخدام النموذج المدرّب الخاص بك (XTTSv2، VITS، FAIRSEQ، PIPER، آخرون عند الطلب)
- 🎛️ **نماذج مسبقة الضبط دقيقة** تم تدريبها من قبل فريق E2V<br/>
     <i>(اتصل بنا إذا كنت بحاجة إلى طرز إضافية مضبوطة، أو إذا كنت ترغب في مشاركة طرزك في قائمة الإعداد المسبق الرسمية)</i>


<a id="hardware-requirements"></a>
##  متطلبات الأجهزة
- ذاكرة وصول عشوائي 2 جيجابايت كحد أدنى، 8 جيجابايت موصى بها.
- 1 جيجابايت VRAM كحد أدنى، موصى به 4 جيجابايت.
- تم تمكين المحاكاة الافتراضية إذا كانت تعمل على النوافذ (عامل الرصيف فقط).
- CPU، XPU (INTEL، AMD، ARM )*.
- CUDA، ROCm، JETSON
- MPS (وحدة المعالجة المركزية Apple Silicon)

*<i> محركات TTS الحديثة بطيئة جدًا في وحدة المعالجة المركزية، لذلك استخدم TTS أقل جودة مثل YourTTS و Tacotron2 وما إلى ذلك.</i>

<a id="supported-languages"></a>
## اللغات المدعومة
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## تنسيقات الكتب الإلكترونية المدعومة
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **أفضل النتائج**: `.epub` أو `.mobi` للكشف التلقائي عن الفصول

<a id="output-and-process-formats"></a>
## تنسيقات المخرجات والعمليات
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- يمكن تغيير تنسيق العملية في lib/conf.py

## تتوفر علامات SML
- `[break]` — صمت (نطاق عشوائي **0.3–0.6 ثانية**)
- `[pause]` — صمت (نطاق عشوائي **1.0–1.6 ثانية**)
- `[pause:N]` — وقفة ثابتة (**N ثانية**)
- `[voice:/path/to/voice/file]...[/voice]` — تبديل الصوت من الصوت الافتراضي أو الصوت المحدد من واجهة المستخدم الرسومية/واجهة سطر الأوامر. `[voice:none]...[/voice]` — الصوت المدمج للنموذج، إن وجد
- `[prompt]...[/prompt]` — النص غير مقروء، وهو عبارة عن مطالبة بصورة للفيلم، وحركته. `[prompt:N]...[/prompt]` — الشيء نفسه، على الشاشة لمدة **N ثانية.**
- `[emotion:sadness]...[/emotion]` — Zonos2 وZonos3 فقط: العاطفة الخاصة بمقطع (السعادة، الحزن، الاشمئزاز، الخوف، الدهشة، الغضب، غير ذلك، محايد؛ Zonos3 أيضًا الهدوء، الارتباك) أو مزيج مثل `[emotion:sadness=0.7,neutral=0.3]`؛ تتجاهلها المحركات الأخرى

**تحقق من اتفاقية إعادة الشراء الأخرى المخصصة لإضافة SML تلقائيًا في كتابك الإلكتروني -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**قبل نشر بحث عن مشكلة في التثبيت أو الخطأ بعناية في علامة التبويب المشكلات المفتوحة والمغلقة<br>
للتأكد من أن مشكلتك غير موجودة بالفعل.**

>[!NOTE]
**يفتقر تنسيق EPUB إلى أي بنية قياسية مثل ما هو فصل أو فقرة أو مقدمة وما إلى ذلك.<br>
لذلك يجب عليك أولاً إزالة أي نص لا تريد تحويله إلى صوت يدويًا.**


<a id="instructions"></a>
### التعليمات
1. **استنساخ المستودع**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **تثبيت / تشغيلebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>ملاحظة لمستخدمي MacOS: يتم تثبيت homebrew لتثبيت البرامج المفقودة.</i>
     
   - **Mac Launcher**
     النقر المضاعف, النقر على زر الفأرة مرتين `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     أو
     انقر نقرًا مزدوجًا على `ebook2videobook.cmd`

     <i>ملاحظة لمستخدمي Windows: يتم تثبيت scoop لتثبيت البرامج المفقودة دون صلاحيات المسؤول.</i>
   
1. **افتح تطبيق الويب**: انقر فوق عنوان URL المقدم في الوحدة الطرفية للوصول إلى تطبيق الويب وتحويل الكتب الإلكترونية. `http://localhost:7860/`
2. **للرابط العام**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (جميع أنظمة التشغيل، مرة واحدة فقط عند التثبيت ومع بايثون من مجلد python_env الخاص به)

> [!IMPORTANT]
**إذا تم إيقاف البرنامج النصي وتشغيله مرة أخرى، فستحتاج إلى تحديث واجهة Gradio GUI الخاصة بك<br>
للسماح لصفحة الويب بإعادة الاتصال بمقبس الاتصال الجديد.**

<a id="pip-install"></a>
### التثبيت باستخدام pip / pipx
هناك طريقة أخرى لتثبيت وتشغيل ebook2videobook، دون استنساخ المستودع: يقوم pip بتثبيت الأمر `ebook2videobook`<br>
(جميع أنظمة التشغيل، أي إصدار من Python 3.8 أو أحدث). يستمر المستودع المستنسخ مع نصوص التشغيل الخاصة به أعلاه في العمل بنفس الطريقة.

1. **ثبّت الأمر** من هذا المستودع (ليس على PyPI بعد)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   أو بالأشعة فوق البنفسجية
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   أو مع بذور
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **تثبيت / تشغيل ebook2videobook**، بنفس خيارات نصوص التشغيل:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   إذا لم يتم العثور على الأمر (مجلد البرامج النصية لـ pip غير موجود في PATH الخاص بك): `python -m ebook2videobook`

- المرة الأولى التي يتم فيها تشغيل التطبيق، يتم نسخ ebook2videobook إلى `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` على نظام التشغيل Windows) وتثبيته هناك<br>
  باستخدام برنامج التشغيل النصي الخاص به، تمامًا كما يفعل `./ebook2videobook.command` أو `ebook2videobook.cmd`.
- لاستخدام مجلد آخر، عيّن `E2V_HOME` قبل التشغيل الأول واتركه معّينًا للتشغيلات التالية<br>
  (أي `export E2V_HOME=/data/ebook2videobook` على نظام التشغيل Linux/MacOS، `setx E2V_HOME D:\ebook2videobook` ثم نافذة طرفية جديدة على نظام التشغيل Windows).<br>
  اجعل مساره قصيرًا: 98 حرفًا كحد أقصى على Linux/MacOS، و179 حرفًا على Windows، انظر [Common Issues](#common-issues).
- هذا المجلد هو مجلد ebook2videobook عادي: `./ebook2videobook.command` (`./e2v.sh`) و`ebook2videobook.cmd` (`e2v.cmd`) يعملان فيه أيضًا.
- إذا كان هذا المجلد يحتوي بالفعل على كتاب إلكتروني تم استنساخه أو تنزيله إلى كتاب مسموع، فسيتم تشغيله كما هو ولن يغيره pip أبدًا.
- المسارات النسبية المعطاة إلى `--ebook` و`--ebooks_dir` و`--voice` و`--voice_map` و`--custom_model` و`--output_dir`<br>
  من المجلد الذي تكتب فيه الأمر.
- لا حاجة إلى إلغاء تنشيط بيئة venv أو بيئة conda: يعمل ebook2videobook دائمًا في `python_env` الخاص به.
- **Docker**: `ebook2videobook --script_mode build_docker` (اختياريًا مع `--docker_mode compose` أو `--docker_mode podman`)<br>
  ينشئ الصورة من هذا المجلد. نفّذ الأوامر `docker run` / `docker compose` التي تطبعها من هذا المجلد أيضًا:<br>
  `./ebooks`، `./audiobooks`... الخاصة بها، وترتبط بها وحدات التخزين وملفات Compose. تأخذ الصورة الخيارات نفسها،<br>
  مع المسارات داخل الحاوية (`/app/...`)، انظر [Docker](#docker).
- **تحديث**: `pipx upgrade ebook2videobook` أو `uv tool upgrade ebook2videobook` أو `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  سيؤدي التشغيل التالي إلى تحديث ملفات التطبيق والاحتفاظ بـ `python_env` والنماذج والأصوات والكتب الصوتية وأي شيء أضفته إلى المجلد.
- **إلغاء التثبيت**: `pip uninstall` أو `pipx uninstall` أو `uv tool uninstall` وحدها تزيل الأمر فقط:<br>
  يبقى المجلد وجيجابايت النماذج الخاصة به. قم بإلغاء تثبيت ebook2videobook باستخدام الأمر نفسه أولاً:
  1. انقل كتبك الصوتية من المجلد الفرعي `audiobooks` للمجلد: سيتم حذف كل شيء في المجلد.
  2. `ebook2videobook --uninstall`<br>
     يقوم بتشغيل أداة إلغاء تثبيت المجلد، والتي تطلب منك التأكيد ثم تزيل الاختصارات والبرامج التي تم تثبيتها<br>
     (المدرجة في `.installed`) ومحتوى المجلد، ثم يحذف المجلد.
  3. نفّذ الأمر الذي يطبع الأخير لإزالة `ebook2videobook` نفسه، والذي يعتمد على كيفية تثبيته:<br>
     `pipx uninstall ebook2videobook` أو `uv tool uninstall ebook2videobook` أو `pip uninstall ebook2videobook`.
  4. إذا قمت بإنشاء صور Docker: `docker rmi ebook2videobook:<tag>` و`docker volume rm e2v_venvs`<br>
     (مع Podman: `podman rmi localhost/ebook2videobook:<tag>` و`podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### الاستخدام الأساسي
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (جميع أنظمة التشغيل)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[-- الكتاب الإلكتروني ]**: المسار إلى ملف الكتاب الإلكتروني الخاص بك
  - **[-- voice ]**: مسار ملف استنساخ الصوت (اختياري)
  - **[-- اللغة ]**: رمز اللغة في ISO -639-3 (أي: ita للإيطالية، eng للإنجليزية، deu للألمانية...).<br>
    اللغة الافتراضية هي eng و-- اللغة اختيارية للغة الافتراضية المحددة في ./lib/lang.py.<br>
    كما يتم دعم رموز ISO -639-1 المكونة من حرفين.


<a id="example-of-custom-model-zip-upload"></a>
###  مثال على رفع نموذج مخصص بصيغة zip
  (يجب أن يكون ملف .zip يحتوي على ملفات النموذج الإلزامية. مثال لـ XTTSv2: config.json وmodel.pth وvocab.json وref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>ملاحظة: ملف ref.wav الخاص بنموذجك المخصص هو دائمًا الصوت المختار للتحويل</i>
     
- **<custom_model_path>**: مسار ملف `model_name.zip`،
      والذي يجب أن يحتوي (حسب محرك TTS) على جميع الملفات الإلزامية<br>
      (انظر ./lib/models.py).

<a id="storyboard"></a>
### لوحة القصة الخاصة بالفيلم
من كتاب إلكتروني إلى فيلم: يقرأ النموذج اللغوي الكبير الكتاب الإلكتروني بأكمله ويكتب
   1. **حواره**: من يقول كل سطر، وما هي الكلمات بالضبط. السطور هي الأماكن التي يحتوي فيها الكتاب الإلكتروني على علامات اقتباس أو شرطات، بأي لغة وأيضًا عند ترجمته؛ ويكتشف قارئ [E2A-SML](https://github.com/DrewThomasson/E2A-SML) من يقولها.
      كل ما تبقى هو السرد (صوت خارجي).
      لا يقرأ النموذج اللغوي الكبير كل لغة بشكل جيد أيضًا: يتم إبلاغك عندما لا يجد أي شخص لثلث السطور أو أكثر. لا يمكنه معرفة متى يكون الاسم خاطئًا، انظر إلى بعضها.
   2. **شخصياته**، ورقة واحدة لكل منها: الأسماء والدور والجنس والعمر والمظهر والشخصية والصوت وأيها تروي القصة، إن وجدت.
      يبدأ من أولئك الذين يتحدثون. الشخص الذي لا يتكلم أبدًا يكون موجودًا عندما يذكره الكتاب كثيرًا بالاسم أو يعرضه أكثر من مرة. تُذكر أسماء الآخرين عند وضع القائمة: لا تزال الصورة قادرة على إظهارهم، دون ورقة أو صورة شخصية.
      العمر هو العمر المذكور في الكتاب، وإلا فهو العمر الأكثر احتمالًا مما يقوله الكتاب: صبي في المدرسة، أم لبنات بالغات. يتم اختيار الصوت والصورة معه: صححها على الورقة عندما تكون خاطئة.
   3. **مخططها**: المشاهد، وكل منها بما يحدث فيها، ومكانها وشكلها، والوقت، والمزاج، ومن يوجد فيها وكيف يتم تمثيلها:
      أين يوجد كل منهم، وماذا يفعل. تُقسَّم محادثة طويلة في مكان واحد إلى مشاهد مدة كل منها حوالي 4 دقائق، وينتقل الفيلم من مشهد إلى آخر دون انقطاع.
      اذكر كم دقيقة تستغرق الفيلم: يتم حذف ما تحتاجه القصة بأقل قدر ممكن، ويتم اختصار مشاهد أخرى، كما يفعل المنتج مع الرواية.
      ما يبقى هو ما ورد في كلمات الكتاب الإلكتروني، ولا تتم إعادة كتابة أي شيء. بشكل افتراضي، يبقى الكتاب الإلكتروني بأكمله.
   4. **نصها**: لقطات كل مشهد تبقى: من يظهر، والإطار وما نراه أثناء سماع الكلمات. تستمر اللقطة حوالي 6 ثوانٍ، وقد تصل إلى 10 ثوانٍ ما لم تكن إحدى الجمل أطول.
      يتم قطع النص عند انتهاء صوت أو جملة أو فقرة، وليس أبدًا بواسطة النموذج اللغوي الكبير (LLM). يُستمد المتحدث من الحوار: تحتوي كل لقطة على متحدث واحد كحد أقصى، وصوتها الخاص.

**نوع الكتاب الإلكتروني** يوضح كيفية قراءته: القائمة بجانب **لوحة القصة**، أو `--ebook_type`. لا يحتوي الدليل على شخصيات، ولا تحتوي الرواية على خطوات يجب اتباعها.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

لا يحتوي المقال والكتاب الإلكتروني التقني على أي أقوال، حتى عندما يقتبسان من شخص ما. لا يزال بإمكانك إضافة شخصية باستخدام ✚. لا تُظهر صورهم أي شيء يمكن قراءته: لا يكتب نموذج الصورة أي كلمة أو رقم أو صيغة صحيحة.
النوع مخصص للكتاب الإلكتروني بأكمله، وليس لفصل واحد: شخصياته وأماكنه هي نفسها في كل مكان. تحتفظ القائمة باختيارك للكتاب الإلكتروني التالي. مع نوع آخر، تتم قراءة الكتاب الإلكتروني مرة أخرى، ولا يبقى سوى ما هو مقفل؛ في مقال أو كتاب إلكتروني تقني، يتم استبعاد الشخصيات السابقة من الفيلم، وتعود مع نوع يحتوي على بعضها.
المشروع الذي أُنجز قبل وجود الأنواع هو رواية، ولا يُقرأ مرة أخرى.

بعد ذلك، من دون نموذج اللغة الكبير، يحصل كل شخصية تتحدث على **صوت** من `voices/` من عمرها وجنسها، لكلماتها فقط: `said Alice` تظل مع الصوت الخارجي، الذي يتمتع بصوت الكتاب الصوتي.
الشخصية التي تروي القصة والصوت الخارجي هما نفس الشخص: يحصل على أحد أعمارها وأجناسها عندما لم تحدد أيًا منها.
تعمل جميع محركات تحويل النص إلى كلام، وتُعطي المحركات التي تستنسخ الصوت أفضل نتيجة.

ثم يرسم نموذج الصورة **صورها**، على هذا الجهاز: صورة واحدة لكل شخصية ومكان، ومنها صورة واحدة لكل لقطة، بحيث يظل الوجه والملابس والغرفة كما هي من لقطة إلى أخرى، تُرى من أقرب مسافة كما يحدد الإطار.
يكتب نموذج اللغة الكبير باللغة الإنجليزية ما يقرأه نموذج الصورة.

أخيرًا، يتم إنتاج **الفيلم** مع الكتاب المسموع، `<audiobook name>.movie.mp4` بجانبه: صورة كل لقطة أثناء قراءة كلماتها، مع تكبير بطيء أو حركة بانورامية، والصوت، والفصول، والترجمات، والتي تكون أيضًا باللغة `<audiobook name>.movie.vtt`.
لا تحتاج إلى وحدة معالجة رسومات.

باستخدام وحدة معالجة رسومات بسعة 12 غيغابايت أو أكثر، يمكن للنموذج المرئي **تحريك اللقطات**، كل لقطة من صورتها: الشخصية التي تظهر وهي تتحدث تقول كلماتها، وشفتيها تتحركان مع صوتها، بينما يستمر الراوي (`said Alice`)، وتتحرك اللقطات الأخرى كما كتبها النموذج اللغوي الكبير: إيماءة، أوراق شجر، ضوء.

طريقة إستخدامه
   - **واجهة الويب**: ضع علامة على **لوحة القصة المصورة** وقم بالتحويل. بعد معاينة الفصول، إذا كانت المعاينة مُمكّنة، يقرأ النموذج اللغوي الكبير الحوار والشخصيات وما يحدث والمشاهد: يستغرق هذا بعض الوقت. يتم قراءة الفصول التي احتفظت بها فقط.
     ثم يتم عرض لوحة القصة المصورة، صفحة واحدة لكل شيء. **في الأعلى**، ما يحدث في الكتاب الإلكتروني بأكمله. **تحته**، قائمة الفصول، وبجانبها لوحة الفصل المحدد: ملخصه وخياراته وشخصياته ومشاهده ولिंगات هذه المشاهد.
     🡆 ينفذ الخطوة التالية ويعود إلى اللوحة نفسها، مع المزيد فيها: لقطات من كل مشهد والأصوات، وصورة لكل شخصية ومكان، ثم صور وأصوات مشهد واحد، كعينة. يشير النص الموجود أعلى 🡆 إلى المشهد التالي.
     الرمز الأخير 🡆 يجعل كل ما هو مفقود لا يزال مفقودًا، ثم الكتاب الصوتي وفيلمه. 🡄 يعود إلى الصفحة الرئيسية، ويتم حفظ تغييراتك.
     يمكنك تصحيح أي شيء في أي وقت، 🡆 ثم يعيد فقط ما يغيره تصحيحك. انقر على عنوان في اللوحة لطَيّ قسمه.
     ستبقى ما قمت بتصحيحه، ولا يوجد شيء لتحديده: ما يحتوي على 🔒 في قائمة يتم الاحتفاظ به، ويستبدل ⇄ الموجود أسفل هذه القائمة الباقي فقط.
     للتخلي عن صوت أو صورة أو نغمة، فإن رمز ⇄ الموجود بجانبها ينشئ صوتًا أو صورة أو نغمة أخرى. يبقى المشهد كما صححته، حتى تصححه مرة أخرى.
     يبقى النص الإنجليزي للصورة أو الصوت أيضًا، حتى تتغير الشخصية أو المكان أو المشهد الذي يتحدث عنه.
     تُقدَّم الملخصات بلغة الواجهة. لا يتضمن الفصل القصير جدًا أي ملخصات. وهي موجودة فقط لمساعدتك: لا يستخدمها الفيلم، ولا ينشئها سطر الأوامر.
     بينما تكون خانة **لوحة القصة المصورة** معلمة، يمكنك فقط اختيار تنسيق إخراج مع الفيديو: `mp4` أو `mov` أو `webm`.
     - **خيارات الفيلم**. القوائم الموجودة بجانب **لوحة القصة**، في الصفحة الرئيسية، مخصصة للفيلم بأكمله: نوع الكتاب الإلكتروني، والنموذج اللغوي الكبير (LLM)، ونموذج الصورة أو عدم وجود صور على الإطلاق، و**أسلوب** الصور، وحجم الفيلم أو عدم وجود فيلم، وحركته وصوته.
     الأسلوب سينمائي، أو رسوم متحركة ثلاثية الأبعاد، أو كرتون، أو أي أسلوب آخر من القائمة، أو كلماتك الخاصة باللغة الإنجليزية. تلقائي: يختار النموذج اللغوي الكبير (LLM) الأسلوب الذي يناسب الكتاب.
     يتميز كل فصل بأسلوبه وحركته وصوته الخاصين في الجزء العلوي من لوحته، وكل ذلك في الوضع **تلقائي**: كما هو موضح في الصفحة الرئيسية، وكذلك عند تغييره هناك لاحقًا. اختر نمطًا آخر، ولن يكون موجودًا إلا في هذا الفصل فقط.
     يحتوي الفصل الذي يحتوي على موسيقى أو أجواء أيضًا على أسلوبه الخاص في الموسيقى ومستويات الصوت الخاصة به، في الوضع **تلقائي** أيضًا: كما يقول **الفيلم بأكمله**. اخترها أو اكتبها.
     النموذج اللغوي الكبير (LLM)، ونموذج الصورة والحجم هي نفسها بالنسبة للجميع: يقرأ النموذج اللغوي الكبير (LLM) الكتاب الإلكتروني بأكمله، ويتم رسم شخصية بواسطة نموذج واحد، ويحتوي الفيلم على حجم واحد.
     - **الفيلم بأكمله**، تحت الملخص: انقر عليه لفتحه. اكتب **مدة الفيلم**، ثم ✂: يتم الاحتفاظ بكل مشهد (✔) أو تقصيره (✂) أو حذفه (✖)، ومن حيث ما تفقده القصة بدونه، يكون المشهد الأخير هو الأهم دائمًا.
     هذا اقتراح: قم بتغييره لأي مشهد. تظل اختياراتك (🔒) بطول آخر، و✂ يعوض عنها بالمشاهد الأخرى. **التلقائي** يعيد اختيارك: المشهد هو ما يحدده طول الفيلم.
     المدة تقديرية، 13 حرفًا في الثانية وثانية من الصمت بين لقطتين: الصوت البطيء يجعل الفيلم أطول.
     تختفي الجمل بأكملها، ولا يختفي جزء من جملة أبدًا، ولا يُكتب أي شيء مكانها: اقرأ ما تبقى من مشهد مهم، ويمكن للنموذج اللغوي الكبير الصغير أن يحذف ما تتحدث عنه جملة لاحقة.
     ما يتم حذفه لا يتم قراءته أو رسمه أو تضمينه في الكتاب الصوتي، ولكنه يبقى في ملف المشروع: أعده متى شئت، 🡆 ثم أنشئ فقط ما هو مفقود.
     للسرد بدلاً من ذلك بكلمات أخرى أقل، [summarize the ebook](#summarize-ebook) أولاً وتحويل ملخصه.
     كما يحتوي على السرد، سواء كان يُقرأ بصوت خارجي أم لا، وبمجرد وجود أصوات، يتم تحديد نمط الموسيقى (**تلقائيًا**: يختار النموذج اللغوي الكبير النمط الذي يناسب الكتاب) ومستويات الصوت.
     - **الشخصيات**: الشخصيات الموجودة في هذا الفصل. الشخصية هي نفسها في كل فصل، وكذلك المكان: أي تصحيح يغيرها في كل مكان.
     ✚ يضيف حرفًا و🗑 يحذف حرفًا. قد تعثر عليه قراءة أخرى مرة أخرى: ألغِ تحديد **في الفيلم** بدلاً من ذلك لاستبعاده نهائيًا.
     ⇄ يبحث عن أحرف الكتاب الإلكتروني بأكمله مرة أخرى. يحتفظ بالحروف التي صححتها، وبمجرد المتابعة باستخدام 🡆 يحتفظ بها جميعًا (🔒): ومنذ ذلك الحين، لا تضيف قراءة أخرى أو فصول أخرى سوى حروف جديدة.
     لا يزال بإمكانك تصحيحها. لقراءة واحدة مرة أخرى، 🗑 ثم ⇄.
     ضع **صورتك لشخصية** على ورقتها، وستظهر بهذا الشكل في الفيلم بأكمله: انظر **صورك** أدناه.
     تحتوي الورقة أيضًا على الصوت: استمع إلى عينة منه، أو اختر صوتًا آخر، أو دع ⇄ يفعل ذلك. تحتوي القائمة أيضًا على الأصوات التي حمّلتها على الصفحة الرئيسية. يقع الصوت الخارجي فوق الشخصيات.
     - **المشاهد**: مشاهد هذا الفصل، ⇄ ابحث عنها مرة أخرى ضمن القائمة.
     **مكان** المشهد هو المكان الذي يحدث فيه، مثل موقع تصوير فيلم. تتشارك جميع المشاهد التي تتم في المكان نفسه مظهره وصورته: أي تصحيح، أو صورتك الخاصة له، يغيرها جميعًا.
     اختر مكانًا آخر، أو اكتب مكانًا جديدًا، لنقل هذا المشهد فقط.
     **كيفية الأداء** هي ما تطلبه من الممثلين: اكتبها بطريقتك، ثم يقوم ⇄ المشهد بإعادة لقطاته منها.
     يحتوي المشهد أيضًا على موسيقاه وأجوائه: نص كل منهما ومشغّل. ألغِ تحديدها للحصول على مشهد بدونها، أو صحّح النص ثم ⇄، أو أفلِت ملفًا خاصًا بك عليها.
     - **سيناريو المشهد**، لقطة بلقطة: انقر على لقطة أو صورتها لتصحيحها. ✂ قص مشهد أو لقطة إلى قسمين، ⤒ ضمها إلى اللقطة التي قبلها، **في الفيلم** حذف لقطة أو إعادتها.
     **من يقوله** هو المكان الذي تتحقق فيه من الحوار: اختر شخصًا، أو اكتب اسمًا جديدًا، مما يضيف هذه الشخصية. ضع علامة في المربع الموجود تحته أولاً لإعطاء الاسم الجديد لجميع سطور الاسم القديم. **—** يعني لا أحد: الصوت الخارجي هو من يقوله.
     يمكن أن يكون نص الكتاب الإلكتروني **مطالبة** بدلًا من كلام: اختر 🎬 **مطالبة** كصوت للقطة الخاصة به. ويكون نصها بعد ذلك ما تُظهره الصورة، وكيف تتحرك، للثواني التي تختارها، ولا يقرأها أحد.
     في الكتاب الإلكتروني نفسه، أو في فصوله في الواجهة، فإن الرمز `[prompt]...[/prompt]` حول النص يقوم بنفس الشيء، وكذلك حول النص الذي تضيفه: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     يقوم نموذج اللغة الكبير بترجمته إلى اللغة الإنجليزية فقط.
     يقوم الزر 🎬 الخاص بمشهد ما بذلك لكل سرده، وإلغاء تحديد **الصوت الخارجي يقرأ السرد** في **الفيلم بأكمله** يستبعده من كل ذلك: يتم سماع الشخصيات فقط.
     يحتوي الكتاب الصوتي على نفس الفترات الصامتة، ولا تحتوي الترجمات على أي شيء هناك.
     - **الصور** في مكانها المناسب: في ورقة الشخصية أو المكان أو اللقطة. يتم رسم الشخصيات والأماكن مرة أخرى لكل نمط من أنماط الفصل.
     تحتوي الشخصية أو المكان على صورة واحدة لكل نمط يظهر فيه، بنفس الشكل وبنفس الكلمات. تظل صورك كما هي في كل نمط.
     صحح النص الإنجليزي، أو ضوء المشهد، و⇄ بجانب النص يرسم هذا مرة أخرى. 🖼، أعلى اللوحة، يجعل جميع الصور والأصوات التي يفقدها هذا الفصل.
     أفلِت صورة من صورك على الصورة المعروضة لاستبدالها. للاحتفاظ بصورة مرسومة مهما قمت بتصحيحها لاحقًا، قم بتنزيلها وإفلاتها مرة أخرى: ستكون ملكك بعد ذلك.
     - **الحركة** في الفيلم هي تكبير بطيء، أو من يتحدث، أو كل لقطة. بعد ذلك، يكون لكل لقطة ما يلي: **تلقائي** (حديث شخص يُرى من مسافة قريبة بما يكفي يتحدث، والبقية تتحرك أو لا تتحرك كما تقول القائمة)، يتحدث، يتحرك أو تكبير بطيء فقط، وما الذي يتحرك، باللغة الإنجليزية.
     بمجرد إنشاء الفيلم، ✎ لديه كلاهما للقطة من الجملة: ✔ يحتفظ بهما، ⇄ يعيد هذه اللقطة مرة أخرى.
     ✔ بدون تغيير هي لقطة أخرى.
     - **الملفات**: ضمن قائمة الفصول، ↧ تنزيل المشروع، 🡅 الرجوع إلى الوراء، و📜 تنزيل نص الفيلم بأكمله لقراءته أو طباعته، في [Fountain](https://fountain.io)، تنسيق النص للبرامج الخاصة بالنصوص.
     - يتم تشغيل **الفيديو** فوق الكتاب المسموع، ↧ يعطي كليهما. لتصحيح جملة، أوقف الفيلم عندها، ✎ ثم ⇄: يتم إنشاء الكتاب الصوتي والفيلم مرة أخرى، ويتم تحريك صورة هذه الجملة فقط مرة أخرى.
     كل شيء كما كان طوال الفصل: أصواته، وإعدادات محرك تحويل النص إلى كلام عند تحويله، وأي شيء موجود الآن في الصفحة الرئيسية، وأسلوبه.
     لم يتم رسم الصورة مرة أخرى.
   - **الوضع بدون واجهة**: توجد الأوراق نفسها في ملف المشروع، `<ebook name>.story.json`
     يحتاج الخيار `--story` إلى `--output_format` مع الفيديو: `mp4` (الافتراضي)، أو `mov` أو `webm`.
     1. اكتب من يقول كل سطر وتوقف عند هذا الحد:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        في `"dialogue"`، صحّح `"speaker"` سطر: شخصية أو اسم جديد أو `"?"` لشخص بدون اسم أو فارغ للراوي. أضف `"locked": true` للاحتفاظ به عند قراءة الكتاب الإلكتروني مرة أخرى.
        اترك `"chapter"` و`"spans"`، اللذين يوضحان مكانها في النص. بمجرد وجود مشاهد، يقوم المتحدث الذي تم تصحيحه في لقطة بتغيير سطره أيضًا، والعكس صحيح.
        ثم اكتب الأحرف:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. تعديل الملف: `"locked": true` يحتفظ بشخصية كما هي، `"keep": false` يحذفها، `"narrator": true` هو الشخص الذي يروي القصة (لا شيء: صوت من الخلفية).
        المطلوب فقط هو `"name"`، لذلك يمكنك أيضًا كتابة الملف بنفسك قبل التشغيل الأول.
     3. اكتب المشاهد وما يحتويه الفيلم منها، وتوقف عند هذا الحد. `--movie_length` هو عدد الدقائق التي يستمر خلالها، تقريبًا، `0` أو لا شيء في الكتاب الإلكتروني بأكمله:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        لكل مشهد `"outline"`: `keep` أو `shorten` أو `leave_out`، و`"weight"`، وما تخسره القصة بدونه: `main` أو `useful` أو `extra`.
        يؤدي طول آخر إلى إنشاء الخط الخارجي مرة أخرى، بينما يتركه الطول نفسه كما صححته.
        يحافظ `"outline_locked": true` على اختيارك مهما كان الطول. في مشهد يجب تقصيره، `"keep": false` يحذف لقطة. بدون أي منها، يختارها النموذج اللغوي الكبير.
        `"movie_length"` في الملف هو نفسه الخيار.
     4. اكتب اللقطات وتوقف عند هذا الحد. لن تتم قراءة نص تمت قراءته بالفعل مرة أخرى. تمت كتابة النص أيضًا لقراءته، بجانب ملف المشروع: `<ebook name>.fountain`.
        يتم إدخال التصحيح في ملف المشروع، وليس هناك:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. تحرير المشاهد: `"locked": true` يحتفظ بواحد كما هو. يوجد نص اللقطة في `"sentences"`، سطر واحد لكل لقطة: حرك سطرًا إلى اللقطة التي تسبقها أو التي تليها لتغيير مكان بدايتها، وانسخ لقطة وقسم سطورها لتقسيمها إلى قسمين.
        `"kind"` هو `narration` أو `speech` أو `thought` أو `prompt` أو `"speaker"` شخصية أو `"?"` لشخص آخر، `"spoken"` فقط الكلمات التي تقولها هذه الشخصية، بدون `said Alice` الراوي (فارغ: النص الكامل).
        لا أحد يقرأ `prompt`، فنصها هو ما تُظهره الصورة، نظرًا لـ `"seconds"` (من 1 إلى 60، وبدونها من 4 إلى 8 من طول نصها).
     6. اختر الأصوات وتوقف عند هذا الحد:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. تحرير `"voices"`: `"file"` هو صوت `voices/` (`eng/child/female/DaisyStudious.wav`)، وهو ملف صوتي بجانب ملف المشروع أو مسار أي ملف آخر، تم تنظيفه مثل ملف `--voice`.
        فارغ: تقرأه الصوت الخارجي، الإدخال الذي يحمل الاسم `""`. `"locked": true` يحتفظ به عندما يتغير عمر الشخصية أو جنسها.
        يستبعد `"narrate_speeches": false` ما يقوله الصوت الخارجي داخل الكلام (`said Alice`): لا يُسمع هناك سوى كلمات الشخصيات.
        `"narrate": false` يحذف كل السرد.
     8. ارسم الشخصيات والأماكن (`--story_step looks`)، ثم اللقطات (`--story_step images`). يختار `--image_style` الأسلوب:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` يمنح شيئًا آخر لبعض الفصول: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        الأرقام هي `"chapter"` المشاهد، والقيم هي قيم `--image_style` و`--movie_motion` و`--movie_sound` و`--music_style` و`--music_volume` و`--ambience_volume`.
        ما ليس موجودًا هو الفيلم.
        توجد صورة لشخصية أو مكان بهذه الأنماط في `"styled"`.
     9. توجد الصور بجانب ملف المشروع، في `<ebook name>.story_pictures/`. لكل شخصية ومكان ولقطة `"picture"` خاص بها:
        `"text"` هو ما يقرأه نموذج الصورة منها (يتم إضافة الأسلوب والمظهر والمكان و`"light"` المشهد إلى اللقطة)، `"seed"` رقم آخر لصورة أخرى، `"file"` قد تكون صورة من اختيارك، `"locked": true` يحتفظ بالصورة الموجودة لديه.
        يتم رسم ما تغير بسبب التصحيح فقط مرة أخرى: مظهر جديد لأليس، والمشاهد التي تظهر فيها.
        لإعطاء صورتك لشخصية أو لمكان قبل ذلك، يكفي المسار: `"picture": "alice.jpg"`، بجانب ملف المشروع.
     10. قم بتشغيله مرة أخرى بدون `--story_step` للكتاب الصوتي والفلم الخاص به، أو لجميع الخطوات دفعة واحدة. `--movie_size` هو `480p` أو `720p` أو `1080p` أو `none` للكتاب الصوتي وحده، `--image_model none` يستبعد الصور، وبالتالي الفلم:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` يبدأ تشغيل اللقطات التي يظهر فيها أحد الشخصيات وهو يتحدث، `all` واللقطات الأخرى أيضًا. لكل لقطة `"motion"` خاص بها:
         `"mode"` هو `auto` أو `speaks` أو `moves` أو `still`، `"text"` ما يتحرك، باللغة الإنجليزية (فارغ: يكتبه النموذج اللغوي الكبير)، `"seed"` رقم آخر لمحاولة أخرى.
         مع `all`، يعطي `--motion_model ltx` اللقطات التي لا يتحدث فيها أحد إلى نموذج أكبر، انظر **الحركة** أدناه.
         أعطه إلى `--story_step images` أيضًا، لقراءة هذه النصوص وتصحيحها قبل الفيلم. يتم إعادة إنشاء ما تغير فقط:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` يضع الموسيقى تحت الأصوات، `ambience` أصوات المكان، `all` كلاهما. أعطه إلى `--story_step sounds` لكتابتها وصنعها، ثم توقف عند هذا الحد.
         يحتوي كل مشهد على `"music"` و`"ambience"`: `"text"` هو ما يقرأه نموذج الصوت، باللغة الإنجليزية، `"seed"` رقم آخر لرقم آخر، `"file"` يمكن أن يكون ملفًا خاصًا بك، `"on": false`، أو فقط `"music": false`، يتركه خارجًا.
         `"music_style"` و`"music_volume"` و`"ambience_volume"` (بالنسبة المئوية) هي للفيلم بأكمله، حيث إن `--music_style` و`--music_volume` و`--ambience_volume` و`"chapter_options"` تعطي قيمًا أخرى لفصل: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     تأخذ الواجهة نفس الملف (🡅 و↧ تحت قائمة الفصول)، أو ملف مضغوط منه مع صوره وأصواته، والذي ↧ يعطيه بمجرد أن يكون لديه بعضها.
   - **النموذج اللغوي الكبير**: يتم تنزيله عند الاستخدام لأول مرة (2.7 غيغابايت لأصغر نموذج) ويتم تشغيله بواسطة llama.cpp على وحدة معالجة الرسومات (GPU) لديك، أو ببطء على وحدة المعالجة المركزية (CPU). يختار `--llm_model` نموذجًا آخر، وأيضًا أي ملف `.gguf`.
     على جهاز Mac مزود بوحدة معالجة مركزية من Intel، لا يحتوي llama.cpp على حزمة: يتم تجميعه لأول مرة، من 5 إلى 30 دقيقة، باستخدام `cmake` الذي تثبته e2v ومجمّع macOS (`xcode-select --install`).
     يعمل النموذج اللغوي الكبير ببطء على هذه الأجهزة، مع 8 غيغابايت من ذاكرة الوصول العشوائي قبل كل شيء: يمكن أن يكون جهاز كمبيوتر آخر خادمًا له، انظر أدناه.
   - **صورك** للشخصيات والأماكن، بصيغة JPEG أو PNG أو WebP: ينظر النموذج اللغوي الكبير إلى كل منها ويكتب ما يراه، وهذه الكلمات، وليس كلمات الورقة، هي الموجودة في موجه كل لقطة مع هذه الشخصية أو هذا المكان.
     ويمكنك تصحيحها في ورقة الشخصية أو المكان. يستمد `flux2-klein` أيضًا من الصورة نفسها: الوجه نفسه، والملابس نفسها.
     يأخذ `dreamshaper-lcm` وجه وشعر الصورة الخاصة بك لشخصية، ولا يحتوي إلا على الكلمات الخاصة بالملابس والأماكن.
     من الأفضل أن يكون هناك وجه واحد ينظر إلى الكاميرا، وليس بعيدًا جدًا. للرؤية، يحتاج النموذج اللغوي الكبير إلى ملف آخر، يتم تنزيله في المرة الأولى (0.7 غيغابايت لأصغر ملف). يحتاج ملف `.gguf` الخاص بك إلى ملف `mmproj` بجانبه، وخادمك الخاص إلى نموذج يقرأ الصور: وبدونه، تُستخدم كلمات الورقة ويتم إخبارك بها.
   - **خادم LLM الخاص بك** (Ollama أو LM Studio أو vLLM أو واجهة برمجة تطبيقات سحابية...): `--llm_url`، لواجهة الويب أيضًا. يتم إرسال نص الكتاب الإلكتروني وصورك للشخصيات والأماكن إلى هذا الخادم.
     يتم استخدام نموذجها الأول، ويختار `--llm_model` نموذجًا آخر. يتم إدخال مفتاح واجهة برمجة التطبيقات (API) في البيئة فقط، ولا يتم إدخاله أبدًا في سطر الأوامر أو في الواجهة: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **نموذج الصورة**: `--image_model`، يتم تنزيله عند الاستخدام لأول مرة. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)، 16 غيغابايت) لوحدة معالجة رسومات (GPU) بسعة 12 غيغابايت أو أكثر يحتفظ بالوجوه والملابس والأماكن.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm)، 5.5 جيجابايت) لوحدة معالجة رسومات أصغر أو وحدة معالجة مركزية أكثر بساطة.
     يحافظ على وجه وشعر كل شخصية، من الصورة التي رسمها أو من صورتك، مع [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2.6 غيغابايت إضافية): ارسم صورة مرة أخرى حتى تعجبك، وستتبعها جميع اللقطات.
     لا تتبع الملابس والأماكن سوى المظهر المكتوب، وكذلك شخصان يُنظر إليهما من بعيد، وثلاثة أشخاص أو أكثر في لقطة واحدة: فستختلط وجوههم.
     تكون الضحكة أو البكاء ألطف مع وجه ثابت. على وحدة معالجة مركزية رباعية النوى، تستغرق الصورة حوالي 30 ثانية معها ومن 1.5 إلى 4 دقائق مع `flux2-klein`: استخدم وحدة معالجة رسومات لرواية كاملة.
   - **الفيديو**: `--movie_size`، 720 بكسل افتراضيًا. على وحدة معالجة مركزية رباعية النوى، تتم العملية بسرعة أكبر بنحو 6 مرات من مدتها، `1080p` وبسرعة أقل بمقدار النصف. تبلغ مساحة ساعة واحدة حوالي 0.5 جيجابايت، وبالمثل في مجلد التحويل، لتصحيح جملة دون إعادة إنشاء كل شيء مرة أخرى.
     يتم قص الإطار البسيط المتبقي حول اللوحة. يبلغ عرض الصور حوالي 1024 بكسل: `1080p` هو فيلم أكثر سلاسة، وليس أكثر وضوحًا. تشارك اللقطات من مشهد أقصر من ثانيتين صورة واحدة.
   - **الحركة**: `--movie_motion`، لا شيء بشكل افتراضي. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 غيغابايت للتنزيل) للشخصيات التي تتحدث، [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 غيغابايت) للقطات الأخرى، على وحدة معالجة رسومات بسعة 12 غيغابايت أو أكثر، وذاكرة وصول عشوائي بسعة 32 غيغابايت: تقرأ الأصوات والنصوص باستخدام نموذج بسعة 18 غيغابايت، والذي ينتقل إلى القرص عندما تكون الذاكرة غير كافية.
     تعمل العملية على وحدة المعالجة المركزية، ولكنها تستغرق حوالي ساعة لكل ثانية من الفيلم.
     `--motion_model ltx` يعطي هذه اللقطات الأخرى إلى [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 غيغابايت)، وهو نموذج أكبر بكثير، لوحدة معالجة رسومات سعة 16 غيغابايت أو أكثر: ما لا يتناسب معها ينتظر في ذاكرة الوصول العشوائي، حتى 32 غيغابايت منها، ويتم قراءته من القرص مرة أخرى بسعة أقل.
     اقبل شروطه على صفحته باستخدام حسابك على Hugging Face أولاً، واضبط `HF_TOKEN` على رمز مميز لهذا الحساب. ترخيصه مجاني إذا كان الدخل أقل من 10 ملايين دولار سنويًا.
     تبلغ دقة مقاطع الفيديو 1024×576، وهو حجم الصور، ويصل طولها إلى 19 ثانية. تبقى الشخصيات التي تتحدث مع Kandinsky S2V Lite، وهو الوحيد الذي يحرك شفتيه مع صوته.
     مقاطع فيديو كاندينسكي بدقة 864 × 480. يتم تكبيرها جميعًا من أجل `720p` و`1080p`، وتبقى في `<ebook name>.story_pictures/`: يستمر التحويل الذي تم إيقافه من هناك. يستبعدها ملف مضغوط للواجهة.
     يستغرق الكلام 4.7 ثانية على الأقل بالنسبة للنموذج، حتى لو كانت كلمة واحدة. تحافظ اللقطة التي لا يمكن التقاطها على تكبيرها البطيء، ولا يتوقف الفيلم أبدًا من أجلها.
     من الأفضل أن يكون هناك شخص واحد في الصورة: ففي حال وجود شخصين، قد يحرك الشخص الآخر شفتيه أيضًا، اختر `still` أو `moves` لهذه اللقطة.
   - **الصوت**: `--movie_sound`، لا يوجد أي صوت بشكل افتراضي. تأتي الموسيقى من نموذج الفواصل (`--interlude_model`)، من أجواء المشهد: تشترك مشاهد الفصل التي لها نفس الأجواء في موسيقى واحدة.
     تأتي الأجواء من [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4.5 جيجابايت للتنزيل)، من مكانها وزمانها. كلاهما يتوقف قبل أن يتكلم أحد ويعود بعد ذلك، ويترك المكان لفترة فاصلة.
     في مشهد طويل، تتوقف الموسيقى بين الحين والآخر. على وحدة معالجة مركزية رباعية النوى، استغرق الأمر حوالي دقيقتين لكل منها، وتم إنشاء نفس الصورة مرة واحدة.
     يحتوي الفيلم فقط عليها، ويظل الكتاب الصوتي كما هو. إنها في `<ebook name>.story_sounds/`. يتم حذف الصوت الذي لا يمكن إنتاجه، ولا يتوقف الفيلم أبدًا من أجله.

### دليل مفصل مع قائمة بجميع المعاملات المتاحة
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (جميع أنظمة التشغيل)
     ```bash
     ebook2videobook --help
     ```
   - **أو لجميع أنظمة التشغيل**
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

ملاحظة: في وضع gradio/gui، لإلغاء تحويل قيد التشغيل، ما عليك سوى النقر على [X] من مكون تحميل الكتاب الإلكتروني.
نصيحة: إذا كان يحتاج إلى مزيد من التوقف، أضف "[pause:3]" لمدة 3 ثوانٍ وما إلى ذلك.

<a id="docker"></a>
### Docker
1. **استنساخ المستودع**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **بناء الحاوية**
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
4. **تشغيل الحاوية:**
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
- ملاحظة: MPS غير متاح داخل Docker لذا يجب استخدام CPU
- ملاحظة: يحتفظ المجلد `e2v_venvs` المسمى بمحركات تحويل النص إلى كلام (TTS) المثبتة في بيئتها الافتراضية الخاصة (GPT-SoVITS وZonos2 وZonos3 وOmniVoice وF5-TTS وZipVoice وOrpheus وSpark-TTS وChatTTS وOpenVoice وMeloTTS وCSM وKitten TTS وما إلى ذلك)
  عبر مرات تشغيل الحاوية، فلا يُعاد تثبيتها في كل مرة. لإعادة تعيينها: `docker volume rm e2v_venvs`

<a id="tools"></a>
## الأدوات
أدوات مستقلة تعمل بـ Python الخاص بـ e2v (`python_env`، الذي يُنشأ عند أول تشغيل لـ e2v).

<a id="preload-models"></a>
### التحميل المسبق للنماذج للتثبيت دون اتصال: `tools/preload_models.py`
ينزّل كل النماذج التي يستخدمها e2v (محركات TTS ونسخها المضبوطة، تحويل الصوت، stanza، pyannote، demucs،
عازل الصوت، والمقاطع الموسيقية، والنموذج اللغوي الكبير (LLM)، ونموذج الصورة ونماذج الفيديو للوحة القصة المصورة، وحزم Argos-Translate، وبيانات Tesseract، وJieba، والأصوات) في مجلد واحد مرتب
تمامًا مثل `./models`، أي مفتاح USB. على الجهاز غير المتصل، انسخ هذا المجلد إلى `./models` في e2v
والمجلد `voices` المكتوب بجانبه إلى `./voices` في e2v.
تُسجَّل كل مهمة مكتملة في `<models_dir>/.e2a_downloads.json`: إعادة التشغيل تتخطى ما اكتمل وتعيد بدء
ما انقطع (ctrl-c، تعطل، فصل المفتاح) بعد حذف ملفاته الجزئية.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` يعرض المهام وحالتها (مكتملة، منقطعة، معلّقة) دون تنزيل أي شيء.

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
### ترجمة الكتب الإلكترونية خارج e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
يترجم ملفات EPUB/AZW3، أو مجلدًا كاملًا (`-r` لمجلداته الفرعية) أو قائمة مسارات (`@list.txt`)
إلى كتب إلكترونية مترجمة، دون اتصال، باستخدام إضافة calibre المسماة Argos Translate والمرفقة في
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. مستقل عن تحويل الكتاب الصوتي: فهو يكتب الكتب الإلكترونية فقط.
يحتاج إلى calibre (المطلوب أصلًا من e2v) ويعمل على `python_env` وحزم argos-translate الخاصة بـ e2v:
زوج اللغات الذي يستخدمه e2v بالفعل لا يُنزَّل مرة أخرى، والزوج المفقود يُنزَّل عند أول استخدام.
تُثبَّت الإضافة عند أول استخدام في ملف تعريف calibre الخاص بـ e2v (`./run`)، ويبقى calibre الخاص بك دون تغيير.
`--to fra,ara,spa` يترجم إلى عدة لغات دفعة واحدة، كتاب إلكتروني لكل لغة، و`--to all` إلى كل
لغة يصل إليها المصدر (`--from`، وإلا فلغة كل كتاب؛ أزواج اللغات المثبتة فقط مع `--no_download`).
`--list --from eng` يعرض اللغات التي تُترجَم إليها الإنجليزية (المثبتة، القابلة للتنزيل، أو عبر الإنجليزية
لمصدر آخر).
الصيغ الأخرى التي يقرأها `ebook-convert` في calibre (PDF، DOCX، MOBI، TXT، ...) تُحوَّل إلى EPUB مرة واحدة، قبل
اللغة الأولى، وتُترجَم بصيغة EPUB: يلزم `--from` عندما لا تحمل أي لغة، كما هو الحال غالبًا مع PDF وTXT.
بدون `-o` أو `--output_dir`، تُحفظ كل ترجمة بجانب كتابها باسم `<name>.<lang>.<ext>`،
ويُتخطّى الكتاب الذي توجد ترجمته مسبقًا (`--overwrite` لترجمته مرة أخرى).
المشغّلات في المجلد `tools/` تشغّل `tools/translate_ebook/translate_ebook.py` باستخدام `python_env`، دون أي تفعيل،
من أي مجلد (تُحسب المسارات النسبية من مكان التشغيل):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - أو مباشرة باستخدام Python الخاص بـ `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). إذا شُغّل بأي Python آخر،
     يعيد السكربت تشغيل نفسه باستخدام Python الخاص بـ `python_env`.
   - **Docker**: شغّله داخل حاوية e2v، مثلًا `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     مع المسارات كما تُرى من داخل الحاوية.
   - **السرعة**: يعمل argostranslate بإعداداته الافتراضية (يختار CTranslate2 عدد الخيوط وأسرع نوع حساب،
     int8 على CPU)، وليس بخيط واحد بدقة float32 كما في e2v. اضبط `ARGOS_INTRA_THREADS` أو `ARGOS_COMPUTE_TYPE` لتغييرها.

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
### تلخيص كتاب إلكتروني من e2v: `tools/summarize_ebook/summarize_ebook.py`
يكتب كتابًا إلكترونيًا قصيرًا من كتاب طويل: ما يحدث في الكتاب بأكمله، ثم في كل فصل من فصوله، في بضع جمل.
أعطِ هذا الكتاب الإلكتروني القصير إلى e2v لسماعه، أو لصنع فيلم قصير عنه باستخدام [storyboard](#storyboard).
وهو يقرأ كل تنسيق يقرأه e2v، والنموذج اللغوي الكبير هو نموذج لوحة القصة: يتم تنزيله عند الاستخدام الأول، على هذا الجهاز، أو على خادمك الخاص باستخدام `--llm_url`.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/summarize_ebook/summarize_ebook.py '/path/to/book.epub'
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\summarize_ebook\summarize_ebook.py "C:\path\to\book.epub"
     ```
   - الملخص هو `<ebook name>.summary.epub`، بجانب الكتاب الإلكتروني. `-o` يعطي اسمًا آخر، `.txt` لنص عادي.
   - `--sentences` هو الطول: 6 جمل كحد أقصى لكل فصل بشكل افتراضي، بحد أقصى 30 جملة.
   - يروي `--to fra` القصة بلغة أخرى غير لغة الكتاب الإلكتروني. تظل عناوين الفصول كما هي.
   - `--language` مطلوب لملف PDF أو TXT أو DOCX... لا يذكر لغته.
   - `--list_chapters` تطبع الفصول، `--chapters 3-14` تأخذ هذه فقط: بدون المقدمة أو الفهرس.
   - يتم استبعاد الفصول التي تقل عن 600 حرف، أو صفحة العنوان أو الإهداء، وكذلك ترخيص مشروع غوتنبرغ.
   - في حالة المقاطعة، يستمر الأمر نفسه من حيث توقف.
   - **السرعة**: على 4 أنوية معالج مع أصغر نموذج لغوي كبير (LLM)، استغرقت رواية من 26000 كلمة (12 فصلًا) 20 دقيقة. تكون وحدة معالجة الرسومات (GPU) أسرع بكثير، ويرتكب النموذج اللغوي الكبير (LLM) الأكبر عددًا أقل من الأخطاء: ففي بعض الأحيان يخلط النموذج الأصغر بين من يفعل ماذا.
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
### التحقق من وجود هلوسات في كتاب صوتي: `tools/check_audiobook_hallucinations.py`
يسرد جمل كتاب صوتي e2v مكتمل لا تنطق نصها: ثرثرة أو كلمة أو عبارة تُنطق مرتين
أو تم تخطيها، أو تمتمة قبل النص أو بعده، أو جملة طويلة جدًا أو قصيرة جدًا بالنسبة لنصها (XTTS والنماذج
تقوم المحركات ذاتية الانحدار بذلك بين الحين والآخر). الإبلاغ فقط: لم يتم تغيير الكتاب الصوتي، وأنت من يقرر ما يجب إعادة فعله.
يقوم بقراءة `.vtt` e2v ويكتب بجانب كل كتاب صوتي (إشارة واحدة لكل جملة)، وينسخ كل جملة مع
`facebook/mms-1b-all` (1162 لغة، حوالي 4 غيغابايت، يتم تنزيلها في `./models/tts` عند الاستخدام لأول مرة) ويقارن
حروف كلا النصين، منقولة إلى الحروف اللاتينية، بحيث يمكن استخدام أي نظام كتابة. تأتي الحدود من الكتاب نفسه (المتوسطات لكل
الجمل)، أو الأسماء أو النص الصعب ترفعها للكتاب بأكمله بينما يبرز الهلوسة.
تخضع الجمل التي تقل عن 10 أحرف وتلك التي لا تزال تحتوي على أرقام لفحص الطول فقط، وكذلك الأمر بالنسبة للغة لا يعرفها نظام إدارة الذاكرة (MMS).
تم اكتشاف كلمة مفقودة مكونة من 5 أحرف أو أكثر (جميع الجمل الـ 19 في XTTS التي تمت قراءتها مع حذف كلمة واحدة)، مرة واحدة في فترة زمنية قصيرة
الصوت المحيط به يؤكد أنه غير موجود: يتجاهل التعرف كلمة في بداية جملة طويلة أو نهايتها
التي يسمعها من تلقاء نفسه. غالبًا ما تكون الكلمة المفقودة المكونة من 3 أو 4 أحرف غير موجودة: يتجاهل نظام التعرف الكلمات القصيرة حتى في الصوت الجيد.
تُطبع كل جملة مُعلَّمة بمجرد العثور عليها، وتُطبع جميعها مرة أخرى في جدول في النهاية، حسب مجموعتها
أرقام الجمل كما يرقمها e2v (بدءًا من 0). كل جملة مع مشكلتها ونصها وما سُمع بدلًا من ذلك و
يتم حفظ قياساتها في `<audiobook>.hallucinations.json`. أثناء تشغيله، يتم الحكم على الجملة بناءً على الجمل السابقة
هو، الجدول في الكتاب بأكمله: يمكن حذف جملة طُبعت في وقت مبكر في النهاية، وهذا ما يشير إليه السطر الموجود أسفل الجدول. تأتي الأرقام من `.vtt` (يُسمّي e2v كل إشارة `block <n> sentence <n>`)؛ في كتاب صوتي تم إنتاجه من قبل،
يتم حساب الكتل من فصولها، بعد استبعاد كتلة من التحويل.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - يتحقق المجلد من كل كتاب صوتي فيه يحتوي على `.vtt` (جميع أجزاء الكتاب الصوتي المقسم).
   - `--language` مطلوب للكتاب المترجم: يحتفظ وسم اللغة الخاصة به بلغة الكتاب الإلكتروني.
   - **الجهاز**: يأخذ `--device` أسماء e2v، `cpu` أو `cuda` أو `rocm` أو `xpu` أو `mps` أو `jetson` (دقة نصفية على
     وحدات معالجة الرسومات (GPUs) ولكن MPS). بشكل افتراضي، تكون هي التي تم تثبيت e2v من أجلها، ووحدة المعالجة المركزية عندما لا يمكن استخدامها.
   - **السرعة**: استغرقت 7.6 دقيقة من الصوت من 2.3 إلى 5.4 دقيقة على 4 أنوية وحدة معالجة مركزية، ووحدة معالجة الرسومات هي الطريقة المناسبة لكتاب كامل.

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
### حوّل فصلًا من لوحة القصة إلى فيديو: `tools/chapter2video/chapter2video.py` (نموذج أولي)
يُنشئ فيلمًا لفصل واحد من [storyboard](#storyboard) دون تحويل الكتاب الإلكتروني بأكمله، لتجربة الأصوات والصور فيه: صوت واحد لكل شخصية، وصورة واحدة لكل لقطة مع تكبير/تصغير بطيء أو حركة بانورامية، وترجمات ناعمة.
يقرأ `<ebook name>.story.json`، سواء كان مصححًا أم لا: من يتحدث، واللقطات وما تُظهره تأتي من هناك.
يتم تنزيل النماذج والحزم عند الاستخدام لأول مرة.
   1. لكل شخصية تتحدث الصوت الذي تم اختياره لها في لوحة القصة (`--story_step voices` أو الواجهة)، وإلا فسيتم تخصيص أحد الأصوات `voices/` لها حسب عمرها وجنسها، وبالنسبة للكلمات التي تقولها فقط: "قالت آنا" تظل بصوت الراوي. يقرأ e2v الفصل باستخدام محرك `--tts_engine` (تمت التجربة باستخدام XTTS فقط)، ويتم تزويده بالخيارات التي لا يعرفها هذه الأداة (`--speed`، `--temperature`...).
   2. تحتوي اللقطات على صور لوحة القصة المصورة (`--story_step images` أو الواجهة). يتم رسم الصور المفقودة بنفس الطريقة، بجانب لوحة القصة المصورة، باستخدام نموذج اللغة الكبير (`--llm_model`، `--llm_url`) ونموذج الصورة (`--image_model`) من e2v.
   3. يتم تجميعها مثل فيلم كتاب إلكتروني كامل، حيث تتغير كل صورة عند بدء التقاطها.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - في خطوة واحدة: عند إعطائه كتابًا إلكترونيًا بدلاً من لوحة القصة المصورة، فإنه يجعل e2v يكتب لوحة القصة المصورة أولاً (يتم قراءة الكتاب الإلكتروني بأكمله).
   - لتصحيح المتحدث أو اللقطة أو النظرة، قم بتعديل لوحة القصة في واجهة الويب أو يدويًا، وكذلك ما يقرأه نموذج الصورة (`"picture"`).
     الأصوات موجودة في `voices.json`، في مجلد العمل (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     يكتب `--prepare` كليهما ويتوقف. ابدأ الأمر نفسه مرة أخرى وسيتم إعادة تنفيذ ما يلي التصحيح فقط.
   - يتم رسم الصورة المصححة مرة أخرى بمفردها. يتم نطق الفصل بأكمله مرة أخرى في حالة تصحيح صوت أو متحدث أو جملة.
   - يبقى الصوت أو النص الإنجليزي الذي قمت بتصحيحه حتى يتغير الورقة أو اللقطة التي جاء منها في لوحة القصة.
   - الشخصية التي تحمل `"keep": false` غير مرسومة ولا تُعطى صوتًا. يقرأ الراوي شخصًا لا يذكر اسمه في لوحة القصة (`?`).
   - تشارك اللقطات التي تقل مدتها عن `--min_shot` ثوانٍ صورة جيرانها في المشهد.
   - **السرعة**: على 4 أنوية معالج، استغرق فصل من 110 كلمة (فيديو مدته دقيقة واحدة) 8 دقائق للوحة القصة المصورة، ومن دقيقتين إلى 3 دقائق للنصوص الإنجليزية، و5 دقائق للأصوات (XTTS) ومن 20 إلى 30 ثانية لكل صورة مع `dreamshaper-lcm`؛ ويحتاج `flux2-klein` من 1.5 إلى 4 دقائق لكل منها.
     وحدة معالجة الرسومات هي السبيل إلى فصل حقيقي.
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
## أصوات مستنسخة
يمكنك تحميل أي صوت بأي من تنسيقات الصوت المدعومة، والمدة المثالية حوالي 1 إلى 5 دقائق.
لا يهم ما إذا كان التسجيل يحتوي على خلفية صاخبة أو موسيقى تعزف عليه — ستقوم E2V بتنظيف الصوت نيابة عنك.
تتم إزالة الخلفية بواسطة demucs (htdemucs) افتراضيًا، أو بواسطة [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
على audio.cpp مع `default_voice_separation_engine = 'voice_isolator'` في `lib/conf.py` (يتولى demucs الأمر إذا تعذّر تشغيله).

قائمة الأصوات المستنسخة المدمجة باللغة الإنجليزية بشكل أساسي. إذا كنت بحاجة إلى أصوات بلغات أخرى لتكون رسمية
تمت إضافته إلى القائمة، يرجى الاتصال بنا وسنضيفه بعد المراجعة.

<a id="fine-tuned-tts-models"></a>
## نماذج TTS مضبوطة بدقة
<a id="fine-tune-your-own-tts-model"></a>
#### اضبط طراز TTS الخاص بك

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### بيانات التدريب على إزالة الضوضاء

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### مجموعة TTS المضبوطة بدقة

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

بالنسبة للنموذج المخصص XTTSv2، يكون المقطع الصوتي للمرجع الصوتي إلزاميًا:

## تخصيص Ebook2Videobook الخاص بك
أنت حر في تعديل libs/conf.py لإضافة أو إزالة الإعدادات التي تريدها. إذا كنت تخطط للقيام بذلك، فما عليك سوى
نسخة من Conf.py الأصلي لذلك في كل تحديث ebook2videobook، ستقوم بعمل نسخة احتياطية من Conf.py المعدل الخاص بك ووضعه
ارجع إلى الأصل. يجب أن تخطط لنفس العملية لـ models.py. إذا كنت ترغب في صنع نموذج مخصص خاص بك
كنموذج ebook2videobook رسمي مضبوط بدقة، لذا يرجى الاتصال بنا وسنضيفه إلى قائمة الإعدادات المسبقة.

<a id="reverting-to-older-versions"></a>
## الرجوع إلى إصدارات أقدم
يمكن العثور على الإصدارات -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## المشاكل الشائعة في VMB
- لم يتم اكتشاف NVIDIA/ROCM/XPU/MPS GPU الخاص بي ؟ -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  وحدة المعالجة المركزية بطيئة (أفضل في وحدة المعالجة المركزية للخادم smp) بينما يمكن أن يكون لوحدة معالجة الرسومات تحويل في الوقت الفعلي تقريبًا.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (لا يحتوي على استنساخ صوتي بدون لقطة على الرغم من ذلك، وهو صوت سيري عالي الجودة، لكنه أسرع بكثير على وحدة المعالجة المركزية).
- "أواجه مشكلات في التبعيات" - استخدم Docker فقط، فهو مكتفٍ ذاتيًا بالكامل ويحتوي على وضع headless،
   أضف المعامل `--help` في نهاية أمر docker run لمزيد من المعلومات.
- "أواجه مشكلة صوتية مبتورة! "- يرجى إصدار عدد من هذا،
   نحن لا نتحدث كل لغة ونحتاج إلى نصيحة من المستخدمين لضبط منطق تقسيم الجملة.😊
- "مسار مجلد ebook2videobook هذا طويل جدًا"، أو يتوقف برنامج Piper عند `Error processing file '.../phontab'`؟
   يقرأ Piper بيانات espeak-ng الخاصة به من `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` على نظام التشغيل Windows) ولا يمكن فتحه بعد 159 بايت (229 على نظام التشغيل Windows)،<br>
   لذلك يجب أن يكون مسار المجلد نفسه 98 حرفًا كحد أقصى على نظامي التشغيل Linux/MacOS، و179 حرفًا على نظام التشغيل Windows (يُحتسب الحرف غير ASCII من 2 إلى 4 أحرف).<br>
   تتحقق نصوص التشغيل من ذلك في كل عملية بدء، قبل تثبيت أي شيء، وتتوقف في مجلد أطول، ومجلد مثبت أيضًا.<br>
   انقل المجلد إلى مسار أقصر، وسينتقل `python_env` والنماذج معه (pip / pipx / Nix: ثم اضبط `E2V_HOME` على مساره الجديد).

## خريطة الطريق
- جميع الميزات مفتوحة للمساهمات العامة ⭐
- أي مساعدة من الأشخاص الذين يتحدثون أيًا من اللغات المدعومة لمساعدتنا في تحسين النماذج ⭐
- [x] معاينة الكتل/الفصول قبل بدء التحويل
- [x] تعديل حسب الجملة المحولة لتغيير النص الجراحي
- [x] إنشاء مقدمات الموسيقى والفواصل والنهايات ؛ تحرير الفواصل والنهايات
- [x] تكامل علامات SML للصوت والإيقاف المؤقت والكسر والمزيد من التغييرات
- [x] - h - معلومات معلمة المساعدة بلغات مختلفة
- [x] مسح OCR لـ PDF / JPG / BMP / PNG / TIFF
- [x] مجلد دفاتر الملاحظات [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] جعل النص الصيني مقسمًا وليس مقسمًا للكلمات وتحسين توقيت الإيقاف المؤقت [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] تركيب عامل الرصيف
- [x] تأليف بودمان
- [x] دفتر ملاحظات Kaggle
- [x] دفتر ملاحظات Google Colab
- [x] تكامل رف الكتب الصوتية
- [x] خيار ترجمة الكتب الإلكترونية
- [x] خيارات تنسيق الإخراج
- [x] تحويل متعدد المعالجات
- [x] تحويل مجلد الكتب الإلكترونية دفعة واحدة
- [x] اكتشاف جهاز وحدة معالجة الرسومات
- [x] قم بإزالة الضوضاء من أي صوت مرجعي للخلفية لتحميل الاستنساخ الصوتي
- [x] تحميل نموذج مضبوط بدقة مخصص

#### طلبات المستخدم
- [ ] إضافة نموذج اللغة البرتغالية الأوروبية لـ xttsv2، fairseq، vits، piper على الأقل (مساعدة الترحيب)
- [ ] إضافة نموذج اللغة السندية لـ xttsv2، fairseq، vits، piper على الأقل (مساعدة الترحيب)

#### محركات TTS
- [x] صندوق الدراما (https://github.com/dramabox-ai/dramabox)[cite: 1)
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] كلام سمكي/صوت سمكي (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Audio TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1)
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1)
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5 - TTS (https://github.com/swivid/f5-tts)[cite: 1)
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3 - TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1)
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1)
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] تايني فوكا (https://huggingface.co/n4ze3m/tiny-voca)
- [x] كالي TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), أوزان CC BY-NC 4.0 (للاستخدام غير التجاري فقط)
- [x] تشوتو-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS الإصدار 5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1)
- [x] صندوق الدردشة (https://github.com/resemble-ai/chatterbox)[cite: 1)
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Index - tts/ Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1)
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1)
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1)
- [x] Confucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1)
- [x] النقاط TTS (https://github.com/dot-audio/dots-tts)[cite: 1)
- [x] GPT - SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1)
- [x] Kokoro - TTS (https://github.com/hexgrad/kokoro)[cite: 1)
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1)
- [x] MOSS TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] جيب TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1)
- [x] فونون غراديوم (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] سوبرتونيك (https://github.com/supertone-inc/supertonic)[cite: 1)
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1)
- [x] بايبر (https://github.com/rhasspy/piper)[cite: 1)
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1)
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1)
- [x] تاكوترون 2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] السلحفاة (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] النباح (https://github.com/suno-ai/bark)[cite: 1)
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1)
- [x] Orpheus - TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark - TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini على audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] شركة كونسولوم https://github.com/SesameAILabs/csm)

#### ترجمة ملف Readme
- [x] العربية (ARA)
- [x] الصينية (zho)
- [x] الإنجليزية (eng)
- [x] الإسبانية (SPA)
- [x] الفرنسية (فرنك فرنسي)
- [x] الألمانية (deu)
- [x] الإيطالية (ita)
- [x] Portuguese (POR)
- [x] البولندية (pol)
- [x] التركية (tur)
- [x] الروسية (rus)
- [x] الهولندية (nld)
- [x] التشيكية
- [x] اليابانية (jpn)
- [x] الهندية (hin)
- [x] البنغالية (بن)
- [x] الهنغارية (HUN)
- [x] الكورية (kor)
- [x] الفيتنامية (VIE)
- [x] السويدية (swe)
- [x] الفارسية (فاس)
- [x] اليوروبية (yor)
- [x] السواحلية (SWA)
- [x] الإندونيسية (الهند)
- [x] السلوفاكية (slk)
- [x] الكرواتية (hrv)

#### نظام التشغيل التوافقي:
- [x] 🪟 ويندوز x86
- [ ] 🪟 ARM Windows (غير مدعوم)
- [x] 🍎 ماك إنتل إكس 86
- [x] 🍎 ماك برقاقة Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## المساهمة
قبل فتح مشكلة أو طلب سحب، اقرأ [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): قواعد تطبيع كود بايثون،
سير عمل طلب الفرع والسحب، وأساطير واجهة المستخدم الرسومية وترجمات README، وإضافة محرك TTS، والاختبار.

## مطلوب التبرع بالأجهزة للاختبارات التجريبية
نحن نقبل أي نوع من الأجهزة لاختبار تطورنا مثل:
- نفيديا دعم كودا >= 11.8
- بطاقات إنتل XPU
- بطاقات ROCm AMD التي تدعم ROCm >=5.7
- كمبيوتر محمول HP Fury G10/G11 أو Dell 7780 I7 أو I9

## الساعات المعتمدة
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- مجموعة أدوات للتعلم العميق لتحويل النص إلى كلام، تم اختبارها في البحث والإنتاج.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- محرك تحويل النص إلى كلام عصبي سريع ومحلي.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml رمز الاستدلال لـ Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- رمز استنتاج ggml لـ Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- محرك استدلال C++ نقي متعدد الإمكانات لنماذج الصوت، مدعوم بـ ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- نموذج الموسيقى من Google Magenta، المستخدم للفواصل الموسيقية بجانب MusicGen (الأوزان CC BY 4.0).

<a id="special-thanks"></a>
## شكر خاص
إلى جميع المساهمين الماليين والرمزيين، تساعد كل مساهمة واقتراح على تحسين جودة E2V.