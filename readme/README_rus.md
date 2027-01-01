<a id="ebook2videobook"></a>
# 📚 Из электронной книги в аудиокнигу (E2V)
> [!NOTE]
**Ранняя разработка: ebook2videobook превращает электронную книгу в фильм, см. [Storyboard of the movie](#storyboard).**<br>
Он основан на [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, авторы — Drew Thomasson и другие участники (Apache 2.0),<br>
и по-прежнему делает всё то же, что ebook2audiobook: из электронной книги аудиокнигу. Большая часть написанного ниже описывает именно это.<br>
Пока нет ни на PyPI, ни на Docker Hub: установите из этого репозитория и соберите образ Docker локально.

CPU/GPU конвертер из электронной книги в аудиокнигу с главами и метаданными<br/>
с использованием передовых движков TTS и многого другого.<br/>
Поддерживает голосовое клонирование и 1696 языков!
> [!IMPORTANT]
**Этот инструмент предназначен для использования только с электронными книгами без DRM, приобретёнными законным путём.** <br>
Авторы не несут ответственности за любое неправомерное использование этого программного обеспечения или за вытекающие из этого правовые последствия. <br>
Используйте этот инструмент ответственно и в соответствии со всеми применимыми законами.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Спасибо за поддержку разработчиков ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Запуск локально
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)](#instructions)
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Запуск удалённо
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Графический интерфейс (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Нажмите, чтобы увидеть изображения веб-интерфейса</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Демо

**Демо нового голоса по умолчанию**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Больше демо</summary>

**Голос ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Голос дождливого дня**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Голос Скарлетт**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Голос Дэвида Аттенборо** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Пример**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Содержание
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
## Возможности
- 🔧 **Поддерживаемые движки TTS**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Преобразование нескольких форматов файлов**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Текстовое поле** для прямого преобразования короткого текста в аудио
- 🔍 **Сканирование OCR** для файлов с текстовыми страницами в виде изображений
- 🔊 **Высококачественное преобразование текста в речь**, от почти реального времени до почти настоящего голоса
- 🗣️ **Необязательное клонирование голоса** с использованием вашего собственного голосового файла
- 🌐 **Поддерживает 1696 языков** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Дружелюбен к слабым ресурсам** — работает на **2 ГБ ОЗУ / 1 ГБ VRAM (минимум)**
- 🎵 **Форматы вывода аудиокниги**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Фильм по книге** (`mp4`), создаётся вместе с аудиокнигой: картинки планов в медленном движении или оживлённые видеомоделью, с губами в такт голосу (GPU), голоса, главы и субтитры ([see below](#storyboard))
- 🧠 **Поддержка тегов SML** — точный контроль над прерываниями, паузами, сменой голоса и многим другим ([see below](#sml-tags-available))
- 🧩 **Необязательная пользовательская модель** с использованием вашей собственной обученной модели (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Дообученные предустановленные модели**, обученные командой E2V<br/>
     <i>(Свяжитесь с нами, если вам нужны дополнительные дообученные модели, или если вы хотите поделиться своими в официальном списке предустановок)</i>


<a id="hardware-requirements"></a>
##  Требования к оборудованию
- 2 ГБ ОЗУ мин., 8 ГБ рекомендуется.
- 1 ГБ VRAM мин., 4 ГБ рекомендуется.
- Виртуализация включена при запуске в Windows (только Docker).
- ЦП, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Современные движки TTS очень медленны на CPU, поэтому используйте TTS более низкого качества, такие как YourTTS, Tacotron2 и т. д.</i>

<a id="supported-languages"></a>
## Поддерживаемые языки
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Поддерживаемые форматы электронных книг
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Лучшие результаты**: `.epub` или `.mobi` для автоматического определения глав

<a id="output-and-process-formats"></a>
## Форматы вывода и обработки
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Формат обработки можно изменить в lib/conf.py

## Доступные теги SML
- `[break]` — тишина (случайный диапазон **0.3–0.6 sec.**)
- `[pause]` — тишина (случайный диапазон **1.0–1.6 sec.**)
- `[pause:N]` — фиксированная пауза (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — сменить голос по умолчанию или голос, выбранный в GUI/CLI. `[voice:none]...[/voice]` — встроенный голос модели, если он есть
- `[prompt]...[/prompt]` — текст не читается, это промпт для картинки фильма и её движения. `[prompt:N]...[/prompt]` — то же самое, на экране **N сек.**
- `[emotion:sadness]...[/emotion]` — только Zonos2 и Zonos3: эмоция для отрывка (радость, грусть, отвращение, страх, удивление, гнев, другое, нейтрально; Zonos3 также спокойствие, замешательство) или сочетание, например `[emotion:sadness=0.7,neutral=0.3]`; другие движки игнорируют это

**Проверьте наш другой репозиторий, предназначенный для автоматического добавления SML в вашу электронную книгу -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Прежде чем сообщать о проблеме с установкой или ошибке, внимательно поищите во вкладке открытых и закрытых задач<br>
чтобы убедиться, что вашей проблемы ещё не существует.**

>[!NOTE]
**Формат EPUB не имеет какой-либо стандартной структуры, определяющей, что такое глава, абзац, предисловие и т. д.<br>
Поэтому сначала вам следует вручную удалить весь текст, который вы не хотите преобразовывать в аудио.**


<a id="instructions"></a>
### Инструкции
1. **Клонировать репозиторий**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Установите / Запустите ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Примечание для пользователей MacOS: для установки отсутствующих программ устанавливается homebrew.</i>
     
   - **Лаунчер для Mac**  
     Дважды щёлкните `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     или
     Дважды щёлкните `ebook2videobook.cmd`

     <i>Примечание для пользователей Windows: устанавливается scoop для установки отсутствующих программ без прав администратора.</i>
   
1. **Откройте веб-приложение**: Нажмите на URL, указанный в терминале, чтобы получить доступ к веб-приложению и преобразовывать электронные книги. `http://localhost:7860/`
2. **Для публичной ссылки**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (все ОС, только после установки и с Python из папки python_env)

> [!IMPORTANT]
**Если скрипт остановлен и запущен снова, вам нужно обновить ваш интерфейс Gradio GUI<br>
чтобы веб-страница смогла повторно подключиться к новому сокету соединения.**

<a id="pip-install"></a>
### Установка с помощью pip / pipx
Другой способ установки и запуска ebook2videobook без клонирования репозитория: pip устанавливает команду `ebook2videobook`<br>
(все ОС, любая версия Python 3.8+). Клонированный репозиторий с указанными выше скриптами запуска продолжает работать так же.

1. **Установите команду** из этого репозитория (на PyPI её пока нет)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   или с УФ-излучением
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   или с косточкой
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Установите/запустите ebook2videobook** с теми же параметрами, что и в скриптах запуска:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Если команда не найдена (папка со скриптами pip не указана в переменной PATH): `python -m ebook2videobook`

- При первом запуске ebook2videobook копируется в `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` в Windows) и устанавливается там<br>
  с помощью своего скрипта запуска, точно так же, как это сделали бы `./ebook2videobook.command` или `ebook2videobook.cmd`.
- Чтобы использовать другую папку, установите `E2V_HOME` перед первым запуском и сохраните эту настройку для последующих запусков<br>
  (т. е. `export E2V_HOME=/data/ebook2videobook` в Linux/MacOS, `setx E2V_HOME D:\ebook2videobook`, затем новый терминал в Windows).<br>
  Путь должен быть коротким: не более 98 символов в Linux/MacOS и 179 символов в Windows (см. [Common Issues](#common-issues)).
- Эта папка является обычной папкой ebook2videobook: `./ebook2videobook.command` (`./e2v.sh`) и `ebook2videobook.cmd` (`e2v.cmd`) также работают в ней.
- Если в этой папке уже есть клонированная или загруженная книга ebook2videobook, она запускается как есть, и pip никогда не изменяет ее.
- Относительные пути, указанные для `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` и `--output_dir`<br>
  считываются из папки, в которой вы вводите команду.
- Нет необходимости деактивировать venv или conda env: ebook2videobook всегда работает в собственном `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (опционально с `--docker_mode compose` или `--docker_mode podman`)<br>
  создает образ из этой папки. Также выполните команды `docker run` / `docker compose`, которые он выводит из этой папки:<br>
  их `./ebooks`, `./audiobooks`... точки монтирования и файлы compose относятся к ней. Образ принимает те же параметры,<br>
  с путями внутри контейнера (`/app/...`), см. [Docker](#docker).
- **Обновление**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` или `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  При следующем запуске файлы приложения будут обновлены, а `python_env`, модели, голоса, аудиокниги и всё, что вы добавили в папку, будут сохранены.
- **Удалить**: `pip uninstall`, `pipx uninstall` или `uv tool uninstall` удаляют только команду:<br>
  папка и ее гигабайты моделей остаются. Сначала удалите ebook2videobook с помощью самой команды:
  1. Переместите аудиокниги из вложенной папки `audiobooks`: всё содержимое папки будет удалено.
  2. `ebook2videobook --uninstall`<br>
     Запускается программа удаления папки, которая запрашивает подтверждение, а затем удаляет ярлыки и установленные программы<br>
     (указано в `.installed`) и содержимое папки, а затем удаляет папку.
  3. Выполните команду, которая выводится последней, чтобы удалить сам `ebook2videobook`. Команда зависит от того, как вы установили программу:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` или `pip uninstall ebook2videobook`.
  4. Если вы создали образы Docker: `docker rmi ebook2videobook:<tag>` и `docker volume rm e2v_venvs`<br>
     (с Podman: `podman rmi localhost/ebook2videobook:<tag>` и `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Базовое использование
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (все ОС)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Путь к файлу вашей электронной книги
  - **[--voice]**: Путь к файлу для клонирования голоса (необязательно)
  - **[--language]**: Код языка в ISO-639-3 (т. е.: ita для итальянского, eng для английского, deu для немецкого...).<br>
    Язык по умолчанию — eng, и --language является необязательным для языка по умолчанию, заданного в ./lib/lang.py.<br>
    Также поддерживаются двухбуквенные коды ISO-639-1.


<a id="example-of-custom-model-zip-upload"></a>
###  Пример загрузки пользовательской модели в zip
  (должен быть .zip-файл с обязательными файлами модели. Пример для XTTSv2: config.json, model.pth, vocab.json и ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Примечание: ref.wav вашей пользовательской модели всегда является голосом, выбранным для конвертации</i>
     
- **<custom_model_path>**: Путь к файлу `model_name.zip`,
      который должен содержать (в зависимости от движка tts) все обязательные файлы<br>
      (см. ./lib/models.py).

<a id="storyboard"></a>
### Раскадровка фильма
От книги к фильму: LLM читает всю книгу и пишет
   1. **её диалоги**: кто произносит каждую реплику и какие именно слова. Реплики находятся там, где в книге стоят кавычки или тире, на любом языке, в том числе в переводе; кто их произносит, определяет модуль чтения [E2A-SML](https://github.com/DrewThomasson/E2A-SML).
      Всё остальное — повествование (закадровый голос).
      LLM читает не все языки одинаково хорошо: вы получите сообщение, если для трети реплик или больше никто не найден. Она не может понять, что имя неверно, проверьте несколько из них.
   2. **её персонажей**, у каждого своя карточка: имена, роль, пол, возраст, внешность, характер, голос и кто из них рассказывает историю, если такой есть.
      За основу берутся те, кто говорит. Тот, кто никогда не говорит, попадает в список, если книга часто его называет или показывает больше одного раза. Имена остальных сообщаются, когда список готов: картинка всё равно может их показать, но без карточки и без портрета.
      Возраст берётся из книги, а если его там нет, то самый вероятный по её тексту: мальчик-школьник, мать взрослых дочерей. По нему выбираются голос и портрет: исправьте его в карточке, если он неверен.
   3. **её план**: сцены, и для каждой — что в ней происходит, место и как оно выглядит, время, настроение, кто там находится и как её играют:
      где кто находится, что делает. Долгий разговор в одном месте делится на сцены примерно по 4 минуты, фильм переходит от одной к другой без перерыва.
      Укажите, сколько минут длится фильм: то, что истории нужно меньше всего, убирается, другие сцены сокращаются, как это делает продюсер с романом.
      То, что остаётся, сказано словами самой книги, ничего не переписывается. По умолчанию остаётся вся книга.
   4. **её сценарий**: планы каждой оставшейся сцены: кто виден, крупность и что мы видим, пока звучат слова. План длится около 6 секунд, до 10, если только одно предложение не длиннее.
      Текст режется там, где заканчивается голос, предложение или абзац, и никогда — моделью LLM. Кто говорит, берётся из диалогов: в каждом плане не больше одного говорящего и свой звук.

**Тип книги** определяет, как её читать: список рядом с **Раскадровка** или `--ebook_type`. В руководстве нет персонажей, в романе нет шагов, которые нужно выполнять.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

В эссе и технической книге нет реплик, даже когда они кого-то цитируют. Персонажа всё равно можно добавить кнопкой ✚. На их картинках нет ничего, что нужно читать: модель изображений не напишет правильно ни слова, ни числа, ни формулы.
Тип относится ко всей книге, а не к главе: её персонажи и места везде одни и те же. Список запоминает ваш выбор для следующей книги. С другим типом книга читается заново, остаётся только закреплённое; в эссе или технической книге прежние персонажи не попадают в фильм, они вернутся с типом, в котором персонажи есть.
Проект, созданный до появления типов, считается романом, заново он не читается.

Затем, уже без LLM, каждый говорящий персонаж получает **голос** из `voices/` по своему возрасту и полу, только для собственных слов: `said Alice` остаётся за закадровым голосом, а это голос аудиокниги.
Персонаж, рассказывающий историю, и закадровый голос — одно лицо: если вы не задали голос, он получит голос по своему возрасту и полу.
Подходят все движки TTS, лучший результат дают те, что клонируют голос.

Затем модель изображений рисует **картинки** на этом компьютере: по одной для каждого персонажа и места, а по ним — по одной для каждого плана, поэтому лицо, одежда и комната остаются одинаковыми от плана к плану, а видны они настолько близко, насколько задаёт крупность.
То, что читает модель изображений, LLM пишет по-английски.

Наконец, вместе с аудиокнигой создаётся **фильм**, `<audiobook name>.movie.mp4` рядом с ней: картинка каждого плана, пока читаются его слова, с медленным наездом или панорамой, звук, главы и субтитры, которые есть и в `<audiobook name>.movie.vtt`.
GPU для этого не нужен.

С GPU от 12 ГБ видеомодель может **привести планы в движение**, каждый по его картинке: персонаж, которого видно говорящим, произносит свои слова, губы следуют его голосу, и он неподвижен, пока продолжает рассказчик (`said Alice`), а остальные планы движутся так, как написала LLM: жест, листья, свет.

Как этим пользоваться:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     Пока отмечена **Раскадровка**, можно выбрать только выходной формат с видео: `mp4`, `mov` или `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Стиль — кино, 3D-анимация, мультфильм, любой другой из списка или ваши собственные слова по-английски. Автоматически: LLM выбирает тот, что подходит книге.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, модель изображений и размер для всех одни и те же: LLM читает всю книгу, персонажа рисует одна модель, а у фильма один размер.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Длина приблизительная: 13 букв в секунду и секунда тишины между двумя планами; с медленным голосом фильм будет длиннее.
     Убираются целые предложения, а не их части, и взамен ничего не пишется: прочитайте, что осталось от важной сцены, маленькая LLM может убрать то, о чём говорится в одном из следующих предложений.
     То, что убрано, не читается, не рисуется и не попадает в аудиокнигу, но остаётся в файле проекта: верните это, когда захотите, и 🡆 сделает только недостающее.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ добавляет персонажа, 🗑 удаляет. Повторное чтение может найти его снова: чтобы убрать его насовсем, лучше снимите флажок **В фильме**.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Их по-прежнему можно исправлять. Чтобы персонаж был прочитан заново, 🗑, затем ⇄.
     Перетащите **свою картинку персонажа** на его карточку, и он будет выглядеть так во всём фильме: см. **Ваши картинки** ниже.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **Место** сцены — это где она происходит, как декорация в кино. У всех сцен с одним и тем же местом общие его вид и картинка: исправление или ваша собственная картинка места меняет их все.
     Выберите другое место или введите новое, чтобы перенести только эту сцену.
     **Как её играют** — то, о чём вы просите актёров: напишите по-своему, а затем ⇄ этой сцены сделает по этому тексту её планы заново.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Текст книги может быть **промптом**, а не репликой: выберите 🎬 **Промпт** как голос его плана. Тогда его текст — это то, что показывает картинка и как она движется, столько секунд, сколько вы выберете, и никто его не читает.
     В самой книге или в её главах в интерфейсе `[prompt]...[/prompt]` вокруг текста делает то же самое, в том числе вокруг добавленного вами: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM только переводит его на английский.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     В аудиокниге те же паузы, в субтитрах там ничего нет.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     У персонажа или места по одной картинке на каждый стиль, в котором они видны, с той же внешностью и теми же словами. Ваши собственные картинки в любом стиле остаются как есть.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Когда фильм готов, в ✎ есть и то, и другое для плана этого предложения: ✔ сохраняет их, ⇄ делает этот план заново.
     ✔ без изменений — это ещё один дубль.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Всё остаётся таким, каким было для всей главы: её голоса, настройки движка TTS на момент преобразования, что бы ни стояло сейчас на главной странице, и её стиль.
     Картинка заново не рисуется.
   - **Режим без интерфейса**: те же карточки находятся в файле проекта, `<ebook name>.story.json`
     Для параметра `--story` нужен `--output_format` с видео: `mp4` (по умолчанию), `mov` или `webm`.
     1. Записать, кто произносит каждую реплику, и остановиться на этом:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        В `"dialogue"` исправьте `"speaker"` реплики: персонаж, новое имя, `"?"` для кого-то без имени или пусто для рассказчика. Добавьте `"locked": true`, чтобы сохранить её, когда книга читается заново.
        Не трогайте её `"chapter"` и её `"spans"`, они говорят, где она находится в тексте. Когда сцены уже есть, говорящий, исправленный в плане, меняет и свою реплику, и наоборот.
        Затем записать персонажей:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Отредактируйте файл: `"locked": true` сохраняет персонажа как есть, `"keep": false` убирает его, `"narrator": true` — тот, кто рассказывает историю (никто: закадровый голос).
        Обязательно только `"name"`, поэтому можно и самому написать файл до первого запуска.
     3. Записать сцены и то, что из них берёт фильм, и остановиться на этом. `--movie_length` — сколько примерно минут он длится, `0` или ничего — вся книга:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        У каждой сцены есть `"outline"`: `keep`, `shorten` или `leave_out`, и `"weight"`, то есть что без неё теряет история: `main`, `useful` или `extra`.
        С другой длиной план составляется заново, с той же остаётся таким, каким вы его исправили.
        `"outline_locked": true` сохраняет ваш выбор при любой длине. В сокращаемой сцене `"keep": false` убирает план. Если таких нет, их выбирает LLM.
        `"movie_length"` в файле — то же, что и параметр.
     4. Записать планы и остановиться на этом. Уже прочитанный текст заново не читается. Сценарий записывается и для чтения, рядом с файлом проекта: `<ebook name>.fountain`.
        Исправления вносятся в файл проекта, а не туда:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Отредактируйте сцены: `"locked": true` сохраняет сцену как есть. Текст плана находится в его `"sentences"`, по одному в строке: перенесите строку в предыдущий или следующий план, чтобы изменить, где он начинается, скопируйте план и распределите его строки, чтобы разделить его надвое.
        `"kind"` — это `narration`, `speech`, `thought` или `prompt`, `"speaker"` — персонаж или `"?"` для кого-то другого, `"spoken"` — только слова, которые произносит этот персонаж, без `said Alice` рассказчика (пусто: весь текст).
        `prompt` никто не читает, его текст — это то, что показывает картинка, в течение его `"seconds"` (от 1 до 60, без них от 4 до 8 по длине текста).
     6. Выбрать голоса и остановиться на этом:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Отредактируйте `"voices"`: `"file"` — это голос из `voices/` (`eng/child/female/DaisyStudious.wav`), аудиофайл рядом с файлом проекта или путь к любому другому, очищенный так же, как файл из `--voice`.
        Пусто: читает закадровый голос, запись с именем `""`. `"locked": true` сохраняет его, когда меняется возраст или пол персонажа.
        `"narrate_speeches": false` убирает то, что закадровый голос говорит внутри реплики (`said Alice`): там слышны только слова персонажей.
        `"narrate": false` убирает всё повествование.
     8. Нарисовать персонажей и места (`--story_step looks`), затем планы (`--story_step images`). `--image_style` выбирает стиль:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` задаёт для некоторых глав что-то другое: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Числа — это `"chapter"` сцен, значения — те же, что у `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` и `--ambience_volume`.
        Чего там нет, то как у фильма.
        Картинка персонажа или места в этих стилях находится в его `"styled"`.
     9. Картинки лежат рядом с файлом проекта, в `<ebook name>.story_pictures/`. У каждого персонажа, места и плана есть свой `"picture"`:
        `"text"` — то, что читает из него модель изображений (к плану добавляются стиль, внешний вид, место и `"light"` сцены), `"seed"` — другое число для другой картинки, `"file"` может быть вашей собственной картинкой, `"locked": true` сохраняет ту, что есть.
        Перерисовывается только то, что меняет исправление: новая внешность Алисы и планы, где её видно.
        Чтобы задать свою картинку персонажа или места заранее, достаточно пути: `"picture": "alice.jpg"`, рядом с файлом проекта.
     10. Запустите ещё раз без `--story_step`, чтобы получить аудиокнигу и фильм по ней или пройти все шаги сразу. `--movie_size` — это `480p`, `720p`, `1080p` или `none` только для аудиокниги, `--image_model none` убирает картинки, а значит, и фильм:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` приводит в движение планы, где видно говорящего персонажа, `all` — и остальные тоже. У каждого плана есть свой `"motion"`:
         `"mode"` — это `auto`, `speaks`, `moves` или `still`, `"text"` — что движется, по-английски (пусто: это пишет LLM), `"seed"` — другое число для другого дубля.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Укажите его и вместе с `--story_step images`, чтобы прочитать и исправить эти тексты до фильма. Заново делается только то, что изменилось:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` добавляет музыку под голоса, `ambience` — звуки места, `all` — и то, и другое. Укажите его вместе с `--story_step sounds`, чтобы написать и создать их, а затем остановиться на этом.
         У каждой сцены есть `"music"` и `"ambience"`: `"text"` — то, что читает звуковая модель, по-английски, `"seed"` — другое число для другого варианта, `"file"` может быть вашим собственным файлом, `"on": false` или просто `"music": false` убирает его.
         `"music_style"`, `"music_volume"` и `"ambience_volume"` (в процентах) относятся ко всему фильму, как и `--music_style`, `--music_volume` и `--ambience_volume`, `"chapter_options"` задаёт для главы другие: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: скачивается при первом использовании (2,7 ГБ для самой маленькой) и запускается через llama.cpp на вашем GPU или медленно на CPU. `--llm_model` выбирает другую, в том числе любой файл `.gguf`.
     Для Mac с процессором Intel у llama.cpp нет пакета: в первый раз он компилируется, от 5 до 30 минут, с помощью `cmake`, который устанавливает e2v, и компилятора macOS (`xcode-select --install`).
     На таких компьютерах LLM работает медленно, особенно с 8 ГБ ОЗУ: её сервером может быть другой компьютер, см. ниже.
   - **Ваши картинки** персонажей и мест, JPEG, PNG или WebP: LLM смотрит на каждую и пишет, что видит, и именно эти слова, а не слова карточки, попадают в промпт каждого плана с этим персонажем или местом.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` берёт лицо и волосы с вашей картинки персонажа, а для одежды и мест у него есть только слова.
     Лучше всего подходит одно лицо, смотрящее в камеру, не слишком далеко. Чтобы видеть, LLM нужен ещё один файл, он скачивается в первый раз (0,7 ГБ для самой маленькой). Вашему собственному файлу `.gguf` нужен рядом его файл `mmproj`, а вашему серверу — модель, которая читает картинки: без этого используются слова карточки, и вы получите сообщение.
   - **Ваш собственный сервер LLM** (Ollama, LM Studio, vLLM, облачный API...): `--llm_url`, в том числе для веб-интерфейса. Текст книги и ваши картинки персонажей и мест отправляются на этот сервер.
     Используется первая его модель, `--llm_model` выбирает другую. Ключ API задаётся только в переменной окружения, никогда в командной строке или в интерфейсе: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Модель изображений**: `--image_model`, скачивается при первом использовании. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 ГБ) для GPU от 12 ГБ сохраняет лица, одежду и места.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 ГБ) для GPU поменьше или CPU попроще.
     Она сохраняет лицо и волосы каждого персонажа по нарисованному ею портрету или по вашей картинке с помощью [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (ещё 2,6 ГБ): перерисовывайте портрет, пока он вам не понравится, все планы следуют ему.
     Одежда и места следуют только описанию, как и два человека, которых видно издалека, и трое или больше в одном плане: их лица перепутались бы.
     Смех или крик с сохранённым лицом выходит мягче. На 4-ядерном CPU картинка с ним занимает около 30 секунд, а с `flux2-klein` — от 1,5 до 4 минут: для целого романа используйте GPU.
   - **Фильм**: `--movie_size`, по умолчанию 720p. На 4-ядерном CPU он создаётся примерно в 6 раз быстрее, чем длится, `1080p` — вдвое медленнее. Час занимает около 0,5 ГБ и ещё столько же в папке преобразования, чтобы исправить предложение, не создавая всё заново.
     Однотонная рамка вокруг картины обрезается. Ширина картинок около 1024 пикселей: `1080p` — это более плавный фильм, а не более чёткий. У планов одной сцены короче 2 секунд общая картинка.
   - **Движение**: `--movie_motion`, по умолчанию нет. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (скачать 24 ГБ) для говорящих персонажей, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 ГБ) для остальных планов, на GPU от 12 ГБ и с 32 ГБ ОЗУ: голоса и тексты они читают моделью на 18 ГБ, которая уходит на диск, когда памяти не хватает.
     На CPU это работает, но занимает около часа на секунду фильма.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Реплика для модели длится не меньше 4,7 секунды, даже одно слово. План, который не удаётся сделать, остаётся с медленным наездом, фильм из-за этого никогда не останавливается.
     Лучше всего она говорит, когда на картинке один человек: если их двое, губами может шевелить и второй, выберите для этого плана `still` или `moves`.
   - **Звук**: `--movie_sound`, по умолчанию нет. Музыку создаёт модель интерлюдий (`--interlude_model`) по настроению сцены: у сцен одной главы с одинаковым настроением она общая.
     Звуки места создаёт [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (скачать 4,5 ГБ) по месту и времени. И то, и другое стихает перед тем, как кто-то заговорит, затем возвращается и уступает место интерлюдии.
     В длинной сцене музыка время от времени делает паузу. На 4-ядерном CPU рассчитывайте примерно на 2 минуты для каждого из них, одинаковые создаются один раз.
     Они есть только в фильме, аудиокнига остаётся как есть. Они лежат в `<ebook name>.story_sounds/`. Звук, который не удаётся создать, пропускается, фильм из-за этого никогда не останавливается.

### Подробное руководство со списком всех доступных параметров
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (все ОС)
     ```bash
     ebook2videobook --help
     ```
   - **Или для всех ОС**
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

ПРИМЕЧАНИЕ: в режиме gradio/gui, чтобы отменить выполняющееся преобразование, просто нажмите [X] компонента загрузки электронной книги.
СОВЕТ: если нужна чуть большая пауза, добавьте '[pause:3]' для 3 сек. и т. д.

<a id="docker"></a>
### Docker
1. **Клонировать репозиторий**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Собрать контейнер**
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
4. **Запустить контейнер:**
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
- ПРИМЕЧАНИЕ: MPS недоступен в Docker, поэтому необходимо использовать CPU
- ПРИМЕЧАНИЕ. Указанный том `e2v_venvs` содержит движки TTS, установленные в их собственных виртуальных средах (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS и т. д.).
  между запусками контейнера, поэтому они не переустанавливаются каждый раз. Чтобы сбросить их: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Инструменты
Автономные инструменты, запускаемые собственным Python e2v (`python_env`, создаётся при первом запуске e2v).

<a id="preload-models"></a>
### Предзагрузка моделей для офлайн-установки: `tools/preload_models.py`
Скачивает все модели, которые использует e2v (TTS-движки и их дообученные версии, преобразование голоса, stanza, pyannote, demucs,
изолятор голоса, музыкальные интерлюдии, LLM, модель изображений и видеомодели раскадровки, пакеты argos-translate, данные tesseract, jieba и голоса) в одну папку со структурой
точно как у `./models`, например на USB-накопитель. На офлайн-машине скопируйте эту папку в `./models` e2v,
а записанную рядом с ней папку `voices` — в `./voices` e2v.
Каждая завершённая задача записывается в `<models_dir>/.e2a_downloads.json`: повторный запуск пропускает выполненное и заново запускает
прерванное (ctrl-c, сбой, извлечённый накопитель), предварительно удалив частично скачанные файлы.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` выводит список задач и их состояние (выполнена, прервана, ожидает) без загрузки чего-либо.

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
### Перевод электронных книг вне e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Переводит файлы EPUB/AZW3, целую папку (`-r` для её подпапок) или список путей (`@list.txt`)
в переведённые электронные книги, офлайн, с помощью плагина calibre Argos Translate, поставляемого в
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Не зависит от конвертации в аудиокнигу: он только создаёт электронные книги.
Требуется calibre (уже необходимый для e2v); работает на `python_env` и пакетах argos-translate из e2v:
языковая пара, которую e2v уже использует, повторно не скачивается, отсутствующая скачивается при первом использовании.
Плагин устанавливается при первом использовании в собственный профиль calibre e2v (`./run`), ваш calibre остаётся нетронутым.
`--to fra,ara,spa` переводит сразу на несколько языков, по одной книге на язык, а `--to all` — на все
языки, достижимые из исходного (`--from`, иначе собственный язык каждой книги; с `--no_download` — только установленные языковые пары).
`--list --from eng` выводит языки, на которые переводится английский (установленные, доступные для загрузки или через английский для
другого исходного языка).
Другие форматы, которые читает `ebook-convert` из calibre (PDF, DOCX, MOBI, TXT, ...), один раз конвертируются в EPUB перед
первым языком и переводятся как EPUB: `--from` нужен, если в них не указан язык, что часто бывает с PDF и TXT.
Без `-o` или `--output_dir` каждый перевод сохраняется рядом со своей книгой как `<name>.<lang>.<ext>`,
а книга, перевод которой уже существует, пропускается (`--overwrite`, чтобы перевести её заново).
Лаунчеры в папке `tools/` запускают `tools/translate_ebook/translate_ebook.py` через `python_env`, ничего активировать не нужно,
из любой папки (относительные пути отсчитываются от места запуска):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Или напрямую через Python из `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). При запуске любым другим Python
     скрипт перезапускает себя с Python из `python_env`.
   - **Docker**: запускайте его внутри контейнера e2v, например `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     с путями, видимыми из контейнера.
   - **Скорость**: argostranslate работает со своими настройками по умолчанию (CTranslate2 выбирает число потоков и самый быстрый тип вычислений,
     int8 на CPU), а не с одним потоком в float32, как e2v. Задайте `ARGOS_INTRA_THREADS` или `ARGOS_COMPUTE_TYPE`, чтобы переопределить их.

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
### Проверьте аудиокнигу на наличие галлюцинаций: `tools/check_audiobook_hallucinations.py`
Перечисляет предложения завершенной аудиокниги e2v, в которых не произносится текст: бессвязная речь, слово или фраза, произнесенные дважды
или пропущен, бормотание до или после текста, предложение слишком длинное или слишком короткое для текста (XTTS и другие
авторегрессивные движки делают это время от времени). Только отчет: аудиокнига не изменена, вы решаете, что нужно переделать.
Оно считывает `.vtt` e2v, записанные рядом с каждой аудиокнигой (один сигнал на предложение), транскрибирует каждое предложение с помощью
`facebook/mms-1b-all` (1162 языка, около 4 ГБ, загружается в `./models/tts` при первом использовании) и сравнивает
буквы обоих текстов, транслитерированные латиницей, поэтому подходит любой алфавит. Ограничения обусловлены самой книгой (медианы всех ее
предложения), имена или сложный текст повышают их для всей книги, а галлюцинация выделяется.
Для предложений, состоящих менее чем из 10 букв, и предложений, в которых остались цифры, выполняется только проверка длины, как и для языка, который MMS не распознает.
Пропущенное слово из 5 и более букв распознается (все 19 предложений XTTS, прочитанных с пропущенным словом), один раз за короткий промежуток времени
аудио вокруг него подтверждает, что его там нет: система распознавания пропускает слово в начале или в конце длинного предложения
которые он слышит сам по себе. Пропущенное слово из 3 или 4 букв, как правило, не является таковым: система распознавания пропускает короткие слова даже при хорошем качестве звука.
Каждое отмеченное предложение выводится на печать, как только оно будет найдено, и все они снова выводятся в таблице в конце, по их блокам и
номера предложений, как их нумерует e2v (начиная с 0). Каждое предложение со своей проблемой, своим текстом, тем, что было услышано вместо него, и
его показатели сохраняются в `<audiobook>.hallucinations.json`. Во время работы предложение оценивается на основе предыдущих предложений
Это таблица для всей книги: предложение, напечатанное ранее, может быть удалено в конце, об этом говорится в строке под таблицей. Цифры взяты из `.vtt` (e2v присваивает имя каждому звуковому сигналу `block <n> sentence <n>`); в ранее созданном аудиокниге
блоки считаются по главам, после блока, исключенного из преобразования.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Папка проверяет каждую содержащуюся в ней аудиокнигу, у которой есть `.vtt` (все части разделенной аудиокниги).
   - `--language` необходим для переведенной книги: его языковой тег сохраняет язык электронной книги.
   - **Устройство**: `--device` принимает имена e2v: `cpu`, `cuda`, `rocm`, `xpu`, `mps` или `jetson` (половинная точность на
     графические процессоры, но MPS). По умолчанию используется тот, для которого был установлен e2v, а когда его нельзя использовать — ЦП.
   - **Скорость**: для обработки 7,6 минуты аудио на 4 ядрах ЦП потребовалось от 2,3 до 5,4 минуты. Для целой книги лучше использовать графический процессор.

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
### Превратить главу раскадровки в видео: `tools/chapter2video/chapter2video.py` (прототип)
Создаёт фильм из одной главы по файлу [storyboard](#storyboard) без преобразования всей книги, чтобы попробовать на ней голоса и картинки: один голос на персонажа, одна картинка на план с медленным наездом или панорамой, отключаемые субтитры.
Он читает `<ebook name>.story.json`, исправленный или нет: оттуда берётся, кто говорит, планы и что они показывают.
Модели и пакеты скачиваются при первом использовании.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Он собирается так же, как фильм по целой книге: каждая картинка сменяется, когда начинается её план.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - За один раз: если дать ему книгу вместо раскадровки, он сначала поручает e2v написать раскадровку (читается вся книга).
   - Чтобы исправить говорящего, план или внешность, отредактируйте раскадровку в веб-интерфейсе или вручную, в том числе то, что читает модель изображений (`"picture"`).
     Голоса находятся в `voices.json`, в рабочей папке (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` записывает и то, и другое и останавливается. Запустите ту же команду ещё раз, и заново будет сделано только то, что следует из исправления.
   - Исправленная картинка перерисовывается одна. Если исправлен голос, говорящий или предложение, заново озвучивается вся глава.
   - Исправленный вами голос или английский текст сохраняется, пока в раскадровке не изменится карточка или план, откуда он взят.
   - Персонаж с `"keep": false` не рисуется и не получает голоса. Того, кого раскадровка не называет (`?`), читает рассказчик.
   - У планов короче `--min_shot` секунд общая картинка с соседними планами сцены.
   - **Скорость**: на 4 ядрах CPU глава из 110 слов (видео на 1 минуту) заняла 8 минут на раскадровку, от 2 до 3 на английские тексты, 5 на голоса (XTTS) и от 20 до 30 секунд на картинку с `dreamshaper-lcm`; `flux2-klein` нужно от 1,5 до 4 минут на каждую.
     Для настоящей главы нужен GPU.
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
## Клонированные голоса
Вы можете загрузить любой голосовой звук в любом из поддерживаемых аудиоформатов, идеальная продолжительность составляет от 1 до 5 мин.
Неважно, имеет ли запись шумный фон или над ней играет музыка — E2V очистит голос для вас.
Фоновый шум по умолчанию удаляется с помощью demucs (htdemucs) или [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
в audio.cpp с `default_voice_separation_engine = 'voice_isolator'` в `lib/conf.py` (demucs берет на себя управление, если он не может работать).

Встроенный список клонированных голосов в основном на английском языке. Если вам нужны голоса на других языках, чтобы быть официально
добавлены в список, свяжитесь с нами, и мы добавим их после проверки.

<a id="fine-tuned-tts-models"></a>
## Дообученные (fine-tuned) модели TTS
<a id="fine-tune-your-own-tts-model"></a>
#### Тонкая настройка собственной модели TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Шумоподавление обучающих данных

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Коллекция дообученных моделей TTS

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Для пользовательской модели XTTSv2 обязателен референсный аудиоклип голоса:

## Ваша собственная настройка Ebook2Videobook
Вы можете свободно изменять libs/conf.py, чтобы добавлять или удалять нужные вам настройки. Если вы планируете это сделать, просто сделайте
копию оригинального conf.py, чтобы при каждом обновлении ebook2videobook вы могли создать резервную копию вашего изменённого conf.py и вернуть
оригинал. Вы должны спланировать тот же процесс для models.py. Если вы хотите сделать свою собственную модель
официальной дообученной моделью ebook2videobook, пожалуйста, свяжитесь с нами, и мы добавим её в список предустановок.

<a id="reverting-to-older-versions"></a>
## Возврат к старым версиям
Релизы можно найти -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Распространённые проблемы:
- Мой графический процессор NVIDIA/ROCm/XPU/MPS не обнаружен?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU медленный (лучше на серверном SMP CPU), тогда как GPU может обеспечить почти преобразование в реальном времени.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Однако у него нет клонирования голоса zero-shot, и это голоса качества Siri, но он намного быстрее на cpu).
- «У меня проблемы с зависимостями» - Просто используйте docker, он полностью автономен и имеет режим headless,
   добавьте параметр  в конец команды docker run для получения дополнительной информации. `--help`
- «У меня проблема с обрезанным звуком!» - ПОЖАЛУЙСТА, СОЗДАЙТЕ ОБ ЭТОМ ISSUE,
   мы не говорим на каждом языке и нуждаемся в советах пользователей, чтобы доработать логику разбиения предложений.😊
- «Путь к папке ebook2videobook слишком длинный» или piper останавливается с сообщением `Error processing file '.../phontab'`?
   Piper считывает данные espeak-ng из `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` в Windows) и не может открыть его после 159 байт (229 байт в Windows),<br>
   поэтому сам путь к папке должен содержать не более 98 символов в Linux/MacOS и 179 символов в Windows (символ, не относящийся к ASCII, считается за 2–4 символа).<br>
   Скрипты запуска проверяют его при каждом запуске, прежде чем что-либо устанавливать, и останавливаются в более длинной папке, а также в установленной папке.<br>
   Переместите папку в каталог с более коротким путем, и ее `python_env` и модели переместятся вместе с ней (pip / pipx / Nix: затем укажите `E2V_HOME` новый путь).

## ДК
- Все функции открыты для публичных вкладов ⭐
- Любая помощь от людей, говорящих на любом из поддерживаемых языков, чтобы помочь нам улучшить модели ⭐
- [x] Предварительный просмотр блоков/глав перед началом преобразования
- [x] Редактировать по предложению, преобразованному для изменения хирургического текста
- [x] Создание музыкальных интро, интерлюдий и окончаний; редактирование интерлюдий и окончаний
- [x] Интеграция тегов SML для голоса, паузы, перерыва и других изменений
- [x] -h -help информация о параметрах на разных языках
- [x] Сканирование OCR для PDF / JPG / BMP / PNG / tiff
- [x] Папка записных книжек [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Сделать так, чтобы разделение текста на китайском языке не разделяло слова, и улучшить время паузы [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker Compose;
- [x] Подман сочиняет
- [x] Ноутбук Kaggle
- [x] Записная книжка Google Colab
- [x] Интеграция с аудиокнижной полкой
- [x] Вариант перевода электронной книги
- [x] Выбор формата вывода
- [x] Многопроцессорное преобразование
- [x] Пакетное преобразование папок электронных книг
- [x] Обнаружение устройства
- [x] Удалите шум из любого фонового эталонного аудио для загрузки голосового клонирования
- [x] Загрузка индивидуально настроенной модели

#### Запрос предложений
- [ ] Добавить языковую модель европейского португальского хотя бы для xttsv2, fairseq, vits, piper (помощь приветствуется)
- [ ] Добавить языковую модель синдхи хотя бы для xttsv2, fairseq, vits, piper (помощь приветствуется)

#### Двигатели TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] Голос рыбы / Звук рыбы (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] TTS Higgs Audio (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Майя1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS для Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), весов CC BY-NC 4.0 (только для некоммерческого использования)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Болтун (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Индекс-tts / Индекс TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Конфуций4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Точки TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS локальный / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Карманный TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Фонон градиума (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Супертоника (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Волынщик (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Черепаха (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Зоны2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Зона 3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Кора (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini на audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Перевод Readme
- [x] Арабский (ara)
- [x] Китайский (zho)
- [x] Английский (ENG)
- [x] Испанский (спа)
- [x] Французский (фра)
- [x] Немецкий (DEU)
- [x] Итальянский (ита)
- [x] Португальский (por)
- [x] Польский (pol)
- [x] Турецкий (tur)
- [x] Русский (rus)
- [x] Голландский (nld)
- [x] Чешский (ces)
- [x] Японский (jpn)
- [x] Хинди
- [x] Бенгальский (ben)
- [x] Hungarian (HUN)
- [x] Корейский (кор)
- [x] Вьетнамский (VIE)
- [x] Шведский (Swe)
- [x] Персидский (фас)
- [x] Йоруба (йор)
- [x] Суахили (сва)
- [x] Индонезийский (инд.)
- [x] Словацкий (slk)
- [x] Хорватский (грн)

#### Совместимость с ОС:
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (не поддерживается)
- [x] 🍎 Mac Intel x86
- [x] Apple silicon
- [x] Linux (rpm-based) x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Участие в разработке
Перед открытием задачи или пул-запроса прочитайте [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Правила нормализации кода Python,
рабочий процесс запроса ветвления и тяги, легенды графического интерфейса и переводы README, добавление движка TTS, тестирование.

## Требуется пожертвование оборудования для бета-тестов
Мы принимаем любое оборудование для тестирования нашей разработки, например:
- Nvidia поддерживает cuda >= 11,8
- Карты XPU Intel
- Карты ROCm AMD, поддерживающие ROCm >=5,7
- Ноутбук HP Fury G10/G11 или Dell 7780 I7 или I9

## З.е.
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Инструментарий глубокого обучения для преобразования текста в речь, проверенный в бою в исследованиях и производстве.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Быстрый и локальный нейронный движок преобразования текста в речь.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml код вывода для Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- код вывода ggml для Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Универсальный, чистый механизм вывода на C++ для аудиомоделей, работающий на ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Музыкальная модель Google Magenta, используемая для вставок помимо MusicGen (веса CC BY 4.0).

<a id="special-thanks"></a>
## Особая благодарность
Для всех финансовых и кодовых вкладчиков каждый вклад и предложение помогают улучшить качество E2V.