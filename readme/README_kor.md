<a id="ebook2videobook"></a>
# 📚 전자책을 오디오북으로(E2V)
> [!NOTE]
**Early development: ebook2videobook turns an ebook into a movie, see [Storyboard of the movie](#storyboard).**<br>
It starts from [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, by Drew Thomasson and its contributors (Apache 2.0),<br>
and still does all that ebook2audiobook does: ebook to audiobook. Most of what is below describes that.<br>
Not on PyPI nor Docker Hub yet: install it from this repo and build the Docker image locally.

전자책을 챕터 및 메타데이터가 포함된 오디오북으로 변환하는 CPU/GPU 변환기<br/>
고급 TTS 엔진 등을 사용합니다.<br/>
음성 복제 및 1696개 언어 지원!
> [!IMPORTANT]
**이 도구는 DRM이 없고 합법적으로 취득한 전자책에만 사용하도록 만들어졌습니다.** <br>
저작자는 이 소프트웨어의 어떠한 오용이나 그로 인한 법적 결과에 대해 책임지지 않습니다. <br>
이 도구를 책임감 있게, 그리고 적용 가능한 모든 법률을 준수하여 사용하십시오.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Ebook2videobook 개발자를 지원해 주셔서 감사합니다!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### 로컬로 실행
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)복약 안내
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### 원격으로 실행
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### 그래픽 인터페이스(GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>웹 GUI 이미지를 보려면 클릭하세요</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## 데모

**새로운 기본 음성 데모**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>추가 데모</summary>

**ASMR 음성** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**비 오는 날 음성**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**스칼렛 음성**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**데이비드 애튼버러 음성** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**예시**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## 목차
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
## 기능
- 🔧 **지원되는 TTS 엔진**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **여러 파일 형식 변환**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 짧은 텍스트를 직접 오디오로 변환하는 **텍스트 영역**
- 🔍 이미지로 된 텍스트 페이지가 있는 파일을 위한 **OCR 스캔**
- 🔊 **고품질 텍스트 음성 변환**, 거의 실시간부터 거의 실제 음성까지
- 🗣️ 자신의 음성 파일을 사용한 **선택적 음성 복제**
- 🌐 **1,696개 언어 지원** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **저사양 친화적** — **2 GB RAM / 1 GB VRAM**(최소)에서 실행
- 🎵 **오디오북 출력 형식**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct and lock before the movie ([see below](#storyboard))
- 🎬 **Movie of the ebook** (`mp4`), made with the audiobook: the pictures of the shots in slow motion, or set in motion by a video model with the lips on the voice (GPU), the voices, the chapters and the subtitles ([see below](#storyboard))
- 🧠 **SML 태그 지원** — 중단, 멈춤, 음성 전환 등의 세밀한 제어 ([see below](#sml-tags-available))
- 🧩 자신이 학습한 모델을 사용한 **선택적 커스텀 모델** (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ E2V 팀이 학습한 **미세 조정된 프리셋 모델**<br/>
     <i>(추가 미세 조정된 모델이 필요하거나, 공식 프리셋 목록에 자신의 모델을 공유하고 싶으시면 저희에게 연락하세요)</i>


<a id="hardware-requirements"></a>
##  하드웨어 요구 사항
- RAM 2GB 최소, 8GB 권장.
- VRAM 1GB 최소, 4GB 권장.
- Windows에서 실행하는 경우 가상화 활성화(Docker 전용).
- CPU, XPU(intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS(Apple Silicon CPU)

*<i> 최신 TTS 엔진은 CPU에서 매우 느리므로 YourTTS, Tacotron2 등 더 낮은 품질의 TTS를 사용하세요.</i>

<a id="supported-languages"></a>
## 지원 언어
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## 지원되는 전자책 형식
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **최상의 결과**: 자동 챕터 감지에는 `.epub` 또는 `.mobi`

<a id="output-and-process-formats"></a>
## 출력 및 처리 형식
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- 처리 형식은 lib/conf.py에서 변경할 수 있습니다

## 사용 가능한 SML 태그
- `[break]` — 무음(무작위 범위 **0.3–0.6 sec.**)
- `[pause]` — 무음(무작위 범위 **1.0–1.6 sec.**)
- `[pause:N]` — 고정 멈춤(**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — switch voice from default or selected voice from GUI/CLI. `[voice:none]...[/voice]` — the built-in voice of the model, if any
- `[prompt]...[/prompt]` — the text is not read, it is the prompt of a picture of the movie, and of its motion. `[prompt:N]...[/prompt]` — the same, on screen for **N sec.**
- `[emotion:sadness]...[/emotion]` — Zonos2 및 Zonos3 전용: 구절에 대한 감정(기쁨, 슬픔, 혐오, 두려움, 놀람, 분노, 기타, 중립. Zonos3의 경우 차분함, 혼란도 포함) 또는 `[emotion:sadness=0.7,neutral=0.3]`과 같은 혼합 감정. 다른 엔진은 이를 무시합니다.

**전자책에 SML을 자동으로 추가하는 데 전념하는 다른 저장소를 확인하세요 -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**설치 또는 버그 문제를 게시하기 전에, 열린 문제와 닫힌 문제 탭을 주의 깊게 검색하여<br>
귀하의 문제가 아직 존재하지 않는지 확인하십시오.**

>[!NOTE]
**EPUB 형식에는 챕터, 단락, 서문 등이 무엇인지 정의하는 어떠한 표준 구조도 없습니다.<br>
따라서 먼저 오디오로 변환하고 싶지 않은 텍스트를 수동으로 제거해야 합니다.**


<a id="instructions"></a>
### 사용 방법
1. **저장소 복제**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **ebook2videobook 설치 / 실행**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>MacOS 사용자 참고: 누락된 프로그램을 설치하기 위해 homebrew가 설치됩니다.</i>
     
   - **Mac 런처**  
     `Mac Ebook2Videobook Launcher.command`를 더블 클릭하세요


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     또는
     `ebook2videobook.cmd`를 더블 클릭

     <i>Windows 사용자 참고: 관리자 권한 없이 누락된 프로그램을 설치하기 위해 scoop이 설치됩니다.</i>
   
1. **웹 앱 열기**: 터미널에 제공된 URL을 클릭하여 웹 앱에 접속하고 전자책을 변환하세요. `http://localhost:7860/`
2. **공개 링크의 경우**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (모든 OS, 한 번만 설치하고 python_env 폴더의 Python 사용)

> [!IMPORTANT]
**스크립트를 중지하고 다시 실행하면 Gradio GUI 인터페이스를 새로 고쳐야 합니다<br>
웹 페이지가 새로운 연결 소켓에 다시 연결될 수 있도록 하기 위해서입니다.**

<a id="pip-install"></a>
### pip/pipx로 설치
리포지토리를 복제하지 않고 ebook2videobook을 설치하고 실행하는 또 다른 방법: pip가 `ebook2videobook` 명령을 설치합니다<br>
(모든 OS, Python 3.8 이상). 위의 실행 스크립트가 포함된 복제된 리포지토리는 계속해서 동일한 방식으로 작동합니다.

1. **Install the command** from this repo (not on PyPI yet)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   또는 자외선(UV)
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   또는 pip를 사용하여 설치
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **ebook2videobook 설치/실행** (실행 스크립트와 동일한 옵션 사용):
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   명령어를 찾을 수 없는 경우(pip의 스크립트 폴더가 PATH에 없는 경우): `python -m ebook2videobook`

- 첫 번째 시작 시 ebook2videobook을 `~/ebook2videobook`(Windows의 경우 `%USERPROFILE%\ebook2videobook`)에 복사하고 해당 위치에 설치합니다.<br>
  `./ebook2videobook.command` 또는 `ebook2videobook.cmd`과 정확히 동일한 방식으로 실행 스크립트를 사용하여 실행합니다.
- 다른 폴더를 사용하려면 첫 번째 시작 전에 `E2V_HOME`을(를) 설정하고 다음 시작을 위해 계속 설정된 상태로 유지하세요.<br>
  (즉, Linux/MacOS에서는 `export E2V_HOME=/data/ebook2videobook`, Windows에서는 `setx E2V_HOME D:\ebook2videobook` 다음 새 터미널).<br>
  경로를 짧게 유지하세요. Linux/MacOS에서는 최대 98자, Windows에서는 179자입니다. [Common Issues](#common-issues)을(를) 참조하세요.
- 이 폴더는 일반적인 ebook2videobook 폴더입니다. `./ebook2videobook.command`(`./e2v.sh`) 및 `ebook2videobook.cmd`(`e2v.cmd`)도 이 폴더에서 작동합니다.
- 해당 폴더에 이미 복제되거나 다운로드된 ebook2videobook이 있는 경우, 그대로 시작되며 pip는 이를 변경하지 않습니다.
- `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` 및 `--output_dir`<br>에 지정된 상대 경로
  명령을 입력하는 폴더에서 읽습니다.
- venv 또는 conda env를 비활성화할 필요가 없습니다. ebook2videobook은 항상 자체 `python_env`에서 실행됩니다.
- **Docker**: `ebook2videobook --script_mode build_docker`(선택적으로 `--docker_mode compose` 또는 `--docker_mode podman` 포함)<br>
  해당 폴더에서 이미지를 빌드합니다. 해당 폴더에서 출력되는 `docker run` / `docker compose` 명령어도 실행하세요.<br>
  해당 `./ebooks`, `./audiobooks`... 마운트 및 Compose 파일은 이를 기준으로 합니다. 이미지는 동일한 옵션을 사용합니다.<br>
  컨테이너(`/app/...`) 내부의 경로와 함께, [Docker](#docker)을(를) 참조하세요.
- **업데이트**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` 또는 `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  다음 시작 시 앱 파일이 업데이트되며 `python_env`, 모델, 음성, 오디오북 및 폴더에 추가한 모든 항목이 유지됩니다.
- **제거**: `pip uninstall`, `pipx uninstall` 또는 `uv tool uninstall`만으로는 명령만 제거됩니다.<br>
  폴더와 수 기가바이트의 모델은 그대로 유지됩니다. 먼저 ebook2videobook 자체를 명령어로 제거합니다.
  1. 오디오북을 폴더의 `audiobooks` 하위 폴더에서 다른 곳으로 옮기세요. 폴더에 있는 모든 항목이 삭제됩니다.
  2. `ebook2videobook --uninstall`<br>
     폴더의 제거 프로그램을 실행하며, 제거 프로그램을 통해 확인을 요청한 다음 바로 가기와 설치된 프로그램을 제거합니다.<br>
     (`.installed`에 나열됨) 및 폴더 콘텐츠를 삭제한 다음 폴더를 삭제합니다.
  3. `ebook2videobook` 자체를 제거하기 위해 마지막으로 출력되는 명령을 실행하세요. 이 작업은 을 어떻게 설치했는지에 따라 달라집니다.<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` 또는 `pip uninstall ebook2videobook`.
  4. Docker 이미지를 빌드한 경우: `docker rmi ebook2videobook:<tag>` 및 `docker volume rm e2v_venvs`<br>
     (Podman 사용 시: `podman rmi localhost/ebook2videobook:<tag>` 및 `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### 기본 사용법
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx 설치** (모든 OS)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: 전자책 파일의 경로
  - **[--voice]**: 음성 복제 파일 경로(선택 사항)
  - **[--language]**: ISO-639-3 형식의 언어 코드(예: 이탈리아어는 ita, 영어는 eng, 독일어는 deu...).<br>
    기본 언어는 eng이며, ./lib/lang.py에 설정된 기본 언어의 경우 --language는 선택 사항입니다.<br>
    2글자 ISO-639-1 코드도 지원됩니다.


<a id="example-of-custom-model-zip-upload"></a>
###  사용자 지정 모델 Zip 업로드 예시
  (필수 모델 파일이 포함된 .zip 파일이어야 합니다. XTTSv2 예시: config.json, model.pth, vocab.json 및 ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>참고: 사용자 지정 모델의 ref.wav는 항상 변환에 사용되는 음성입니다</i>
     
- **<custom_model_path>**: `model_name.zip` 파일의 경로,
      이 파일은 (tts 엔진에 따라) 모든 필수 파일을 포함해야 합니다<br>
      (./lib/models.py 참조).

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

### 사용 가능한 모든 매개변수 목록이 포함된 자세한 가이드
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx 설치** (모든 OS)
     ```bash
     ebook2videobook --help
     ```
   - **또는 모든 OS 공통**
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

참고: gradio/gui 모드에서 진행 중인 변환을 취소하려면 전자책 업로드 구성 요소의 [X]를 클릭하기만 하면 됩니다.
팁: 좀 더 긴 멈춤이 필요하면 3초의 경우 '[pause:3]'을 추가하는 등.

<a id="docker"></a>
### Docker
1. **저장소 복제**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **컨테이너 빌드**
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
4. **컨테이너 실행:**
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
- 참고: MPS는 Docker에 노출되지 않으므로 CPU를 사용해야 합니다
- 참고: 지정된 볼륨 `e2v_venvs`은 TTS 엔진을 자체 가상 환경(GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS 등)에 설치된 상태로 유지합니다.
  컨테이너 실행 간에 유지하므로 매번 다시 설치되지 않습니다. 초기화하려면: `docker volume rm e2v_venvs`

<a id="tools"></a>
## 도구
e2v 자체 Python(`python_env`, e2v를 처음 실행할 때 생성됨)으로 실행하는 독립형 도구입니다.

<a id="preload-models"></a>
### 오프라인 설치용 모델 미리 받기: `tools/preload_models.py`
e2v가 사용하는 모든 모델(TTS 엔진과 파인튜닝 모델, 음성 변환, stanza, pyannote, demucs,
voice isolator, music interludes, the LLM, the image model and the video models of the storyboard, argos-translate packages, tesseract data, jieba, and the voices) into one folder laid out
`./models`와 똑같은 구조의 폴더 하나(예: USB 메모리)에 내려받습니다. 오프라인 컴퓨터에서는 그 폴더를 e2v의 `./models`에,
그 옆에 생성된 `voices` 폴더를 e2v의 `./voices`에 복사합니다.
완료된 작업은 모두 `<models_dir>/.e2a_downloads.json`에 기록됩니다. 다시 실행하면 완료된 작업은 건너뛰고,
중단된 작업(ctrl-c, 충돌, USB 분리)은 부분 파일을 삭제한 뒤 처음부터 다시 시작합니다.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run`은 아무것도 내려받지 않고 작업과 그 상태(완료, 중단, 대기)를 나열합니다.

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
### e2v 밖에서 전자책 번역: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
EPUB/AZW3 파일, 폴더 전체(`-r`은 하위 폴더 포함) 또는 경로 목록(`@list.txt`)을
오프라인으로 번역된 전자책으로 만듭니다. 다음 위치에 포함된 Argos Translate calibre 플러그인을 사용합니다:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. 오디오북 변환과는 별개이며, 전자책만 생성합니다.
calibre(e2v에 이미 필요함)가 필요하며 e2v의 `python_env`와 argos-translate 패키지로 실행됩니다.
e2v가 이미 사용하는 언어 쌍은 다시 내려받지 않고, 없는 언어 쌍은 처음 사용할 때 내려받습니다.
플러그인은 처음 사용할 때 e2v 전용 calibre 프로필(`./run`)에 설치되며, 사용자의 calibre는 그대로 유지됩니다.
`--to fra,ara,spa`는 여러 언어로 한 번에 번역하고(언어당 전자책 한 권), `--to all`은 원본 언어에서
도달할 수 있는 모든 언어로 번역합니다(`--from`, 없으면 각 책의 언어. `--no_download`를 쓰면 설치된 언어 쌍만).
`--list --from eng`는 영어에서 번역할 수 있는 언어를 나열합니다(설치됨, 다운로드 가능, 또는
다른 원본 언어의 경우 영어를 거쳐서).
calibre의 `ebook-convert`가 읽을 수 있는 다른 형식(PDF, DOCX, MOBI, TXT 등)은 첫 번째 언어를 번역하기 전에
한 번만 EPUB으로 변환된 뒤 EPUB으로 번역됩니다. 언어 정보가 없는 경우(PDF와 TXT에서 흔함) `--from`이 필요합니다.
`-o` 또는 `--output_dir`이 없으면 각 번역본은 원본 책 옆에 `<name>.<lang>.<ext>`로 저장되고,
번역본이 이미 있는 책은 건너뜁니다(다시 번역하려면 `--overwrite`).
`tools/` 폴더의 실행기는 `python_env`로 `tools/translate_ebook/translate_ebook.py`를 실행하므로 따로 활성화할 필요가 없으며,
어느 폴더에서든 실행할 수 있습니다(상대 경로는 실행한 위치 기준):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - 또는 `python_env`의 Python으로 직접 실행: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). 다른 Python으로 실행하면
     스크립트가 `python_env`의 Python으로 스스로 다시 시작합니다.
   - **Docker**: e2v 컨테이너 안에서 실행합니다. 예: `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     경로는 컨테이너 기준으로 지정합니다.
   - **속도**: argostranslate는 자체 기본값으로 실행됩니다(CTranslate2가 스레드 수와 가장 빠른 연산 유형을 선택하며,
     CPU에서는 int8). e2v의 단일 스레드 float32가 아닙니다. 재정의하려면 `ARGOS_INTRA_THREADS` 또는 `ARGOS_COMPUTE_TYPE`을 설정하세요.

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
### 오디오북에서 환각 현상이 있는지 확인: `tools/check_audiobook_hallucinations.py`
텍스트가 음성으로 재생되지 않는 완료된 e2v 오디오북의 문장을 나열합니다. 예: 더듬는 소리, 단어나 구가 두 번 반복되는 경우
또는 생략되거나, 텍스트 전후에 중얼거림이 있거나, 텍스트에 비해 문장이 너무 길거나 너무 짧은 경우(XTTS 및 기타
자동회귀 엔진은 가끔 그렇게 합니다). 보고만: 오디오북은 변경되지 않으며, 다시 작업할 부분을 사용자가 결정합니다.
이 기능은 각 오디오북 옆에 있는 `.vtt` e2v를 읽고(문장당 하나의 큐), 모든 문장을
`facebook/mms-1b-all`(1,162개 언어, 약 4GB, 최초 사용 시 `./models/tts`에 다운로드)을 다운로드하고
두 텍스트의 문자가 로마자 표기되어 있으므로 모든 스크립트가 작동합니다. 제한은 책 자체(모든 단어의 중간값)에서 비롯됩니다.
문장), 이름 또는 어려운 텍스트는 전체 책에서 이러한 문제를 야기하지만, 환각은 눈에 띕니다.
10자 미만의 문장과 여전히 숫자를 포함하는 문장은 MMS가 인식하지 못하는 언어와 마찬가지로 길이만 확인됩니다.
5자 이상의 누락된 단어가 한 번의 짧은 시간 동안 포착됩니다(단어가 누락된 채로 읽힌 XTTS 문장 19개 모두).
주변의 오디오가 존재하지 않음을 확인합니다. 인식기는 긴 문장의 시작 또는 끝에서 단어를 생략합니다.
스스로 듣는 단어. 3~4글자의 단어가 누락되는 경우는 대부분 그렇지 않습니다. 인식기는 음질이 좋은 오디오에서도 짧은 단어를 누락합니다.
각 플래그가 지정된 문장은 발견되는 즉시 인쇄되며, 모든 문장은 끝부분의 표에 블록 및
e2v가 문장을 번호 매기는 방식(0부터 시작)으로 문장 번호 매기기. 각 문장에는 문제, 텍스트, 대신 들은 내용, 그리고
측정값은 `<audiobook>.hallucinations.json`에 저장됩니다. 실행되는 동안 문장은 이전 문장을 기준으로 평가됩니다.
전체 책에 대한 표: 이전에 인쇄된 문장은 마지막에 지울 수 있습니다. 표 아래의 줄에 그렇게 나와 있습니다. 숫자는 `.vtt`에서 가져옵니다(e2v는 각 큐를 `block <n> sentence <n>`이라고 명명함). 이전에 제작된 오디오북에서는
블록은 챕터에서 계산되며, 변환에서 제외된 블록 이후부터 계산됩니다.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - 폴더는 `.vtt`(분할된 오디오북의 모든 부분)이 있는 모든 오디오북을 확인합니다.
   - 번역된 책에는 `--language`이(가) 필요합니다. 이 언어 태그는 전자책의 언어를 유지합니다.
   - **디바이스**: `--device`이(가) e2v의 이름인 `cpu`, `cuda`, `rocm`, `xpu`, `mps` 또는 `jetson`을(를) 취합니다(반정밀도
     GPU이지만 MPS). 기본적으로 e2v가 설치된 장치이며, 해당 장치를 사용할 수 없는 경우 CPU입니다.
   - **속도**: 7.6분의 오디오를 생성하는 데 CPU 코어 4개에서 2.3~5.4분이 소요되었습니다. 책 전체를 생성하려면 GPU를 사용해야 합니다.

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
## 복제된 음성
지원되는 오디오 형식으로 모든 음성 오디오를 업로드할 수 있으며, 이상적인 지속 시간은 약 1 ~ 5분입니다.
녹음에 시끄러운 배경이 있거나 음악이 재생되는지 여부는 중요하지 않습니다. E2V가 음성을 정리합니다.
배경은 기본적으로 demucs(htdemucs)에 의해 제거되거나 [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)에 의해 제거됩니다.
audio.cpp에서 `lib/conf.py`의 `default_voice_separation_engine = 'voice_isolator'`(실행할 수 없는 경우 demucs가 대신 실행).

내장된 복제된 음성 목록은 주로 영어로 되어 있습니다. 공식적으로 사용하려면 다른 언어로 된 목소리가 필요한 경우
목록에 추가되었습니다. 문의해 주시면 검토 후 추가해 드리겠습니다.

<a id="fine-tuned-tts-models"></a>
## 미세 조정된(fine-tuned) TTS 모델
<a id="fine-tune-your-own-tts-model"></a>
#### 나만의 TTS 모델 미세 조정

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### 학습 데이터의 노이즈 제거

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### 미세 조정된 TTS 모델 모음

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

커스텀 XTTSv2 모델의 경우 음성의 참조 오디오 클립이 필수입니다:

## 자신만의 Ebook2Videobook 사용자 정의
원하는 설정을 추가하거나 제거하기 위해 libs/conf.py를 자유롭게 수정할 수 있습니다. 이를 계획하고 있다면, 단순히
원본 conf.py의 복사본을 만들어 두면 ebook2videobook을 업데이트할 때마다 수정된 conf.py를 백업하고 원본을
다시 되돌릴 수 있습니다. models.py에 대해서도 동일한 과정을 계획해야 합니다. 자신만의 커스텀 모델을
공식 미세 조정된 ebook2videobook 모델로 만들고 싶다면, 저희에게 연락해 주시면 프리셋 목록에 추가하겠습니다.

<a id="reverting-to-older-versions"></a>
## 이전 버전으로 되돌리기
릴리스는 여기에서 찾을 수 있습니다 -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## 일반적인 문제:
- 내 NVIDIA/ROCm/XPU/MPS GPU가 감지되지 않나요?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU는 느립니다(서버 SMP CPU에서 더 좋음) 반면 GPU는 거의 실시간 변환이 가능합니다.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (하지만 zero-shot 음성 복제는 없으며 Siri 품질의 음성이지만 cpu에서 훨씬 빠릅니다).
- "종속성 문제가 있습니다" - 그냥 docker를 사용하세요, 완전히 독립적이며 headless 모드가 있습니다,
   자세한 정보는 docker run 명령 끝에 `--help` 매개변수를 추가하세요.
- "오디오가 잘리는 문제가 있습니다!" - 이에 대해 ISSUE를 작성해 주세요,
   저희는 모든 언어를 구사하지 못하며 문장 분할 로직을 미세 조정하기 위해 사용자의 조언이 필요합니다.😊
- '이 ebook2videobook 폴더의 경로가 너무 깁니다' 또는 piper가 `Error processing file '.../phontab'`에서 중지되나요?
   Piper는 `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>에서 espeak-ng 데이터를 읽습니다.
   (Windows에서는 `python_env\Lib\site-packages\piper\espeak-ng-data`)이며 159바이트(Windows에서는 229바이트)를 초과하여 열 수 없습니다.<br>
   따라서 폴더 경로 자체는 Linux/MacOS에서는 최대 98자, Windows에서는 179자여야 합니다(ASCII가 아닌 문자는 2~4자로 계산).<br>
   시작 스크립트는 무엇이든 설치하기 전에 매번 시작 시 이를 확인하고, 더 긴 폴더와 설치된 폴더에서도 중지합니다.<br>
   폴더를 더 짧은 경로로 이동하면 `python_env` 및 모델이 함께 이동합니다(pip / pipx / Nix: 그런 다음 `E2V_HOME`을 새 경로로 설정).

## ***** 로드맵 *****
- 모든 기능이 공개 기여에 열려 있습니다 ⭐
- 모델 개선을 돕기 위해 지원 언어 중 하나를 구사하는 사람들의 모든 도움 ⭐
- [x] 변환을 시작하기 전에 블록/챕터 미리 보기
- [x] 정밀한 텍스트 변경을 위해 변환된 문장 단위로 편집
- [x] 음악 인트로, 인터루드 및 엔딩 생성, 인터루드 및 엔딩 편집
- [x] 음성, 멈춤, 중단 및 추가 변경을 위한 SML 태그 통합
- [x] 다양한 언어로 된 -h -help 매개변수 정보
- [x] PDF / JPG / BMP / PNG / TIFF용 OCR 스캔
- [x] 노트북 폴더 [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] 중국어 텍스트 분할이 단어를 분리하지 않도록 하고 멈춤 타이밍 개선 [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker 작성
- [x] Podman compose
- [x] Kaggle 노트북
- [x] Google Colab 노트북
- [x] Audiobookshelf 통합
- [x] 전자책 번역 옵션
- [x] 출력 형식 선택
- [x] 멀티프로세싱 변환
- [x] 일괄 전자책 폴더 변환
- [x] GPU 장치 감지
- [x] 음성 복제 업로드를 위한 모든 배경 참조 오디오 잡음 제거
- [x] 맞춤형 미세 조정 모델 업로드

#### 사용자 요청
- [ ] 최소한 xttsv2, fairseq, vits, piper용 유럽 포르투갈어 언어 모델 추가(도움 환영)
- [ ] 최소한 xttsv2, fairseq, vits, piper용 신디어 언어 모델 추가(도움 환영)

#### TTS 엔진
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1)
- [x] FireRed Audio/FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] 피쉬 스피치/피쉬 오디오 (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] 힉스 오디오 TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice(https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1)
- [x] ZipVoice / LuxTTS(https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS(https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice(https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS(https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca(https://huggingface.co/n4ze3m/tiny-voca)
- [x] 케일 TTS(https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS(https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS(https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS(https://huggingface.co/software-mansion/Reverb-TTS), 가중치 CC BY-NC 4.0(비상업적 용도로만 사용 가능))
- [x] Chotu-TTS(https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2(https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS(https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Chatterbox (https://github.com/resemble-ai/chatterbox)[cite: 1)
- [x] CosyVoice/CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts/Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2(https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] 브리즈 TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] 공자4 TTS(https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] 점 TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1)
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1)
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] MOSS TTS 로컬/나노 (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS/NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] 포켓 TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] 그라디움 포논 (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] 초음파 (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] 이로도리 TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] 파이퍼 (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1)
- [x] Fairseq(https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2(https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] 거북이 (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] 껍질 (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1)
- [x] Orpheus-TTS(https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice(https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS(https://github.com/2noise/ChatTTS)
- [x] Spark-TTS(https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS(https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS(KittenTTS 2) / Kitten TTS2(audio.cpp 기반 KittenTTS Mini) (https://github.com/KittenML/KittenTTS)
- [x] CSM(https://github.com/SesameAILabs/csm)

#### Readme 번역
- [x] 아랍어 (ara)
- [x] 중국어 (zho)
- [x] 영어(eng)
- [x] 스페인어 (스파)
- [x] 프랑스어(fra)
- [x] 독일어 (deu)
- [x] 이탈리아어 (ita)
- [x] 포르투갈어 (por)
- [x] 폴란드어 (pol)
- [x] 터키어 (tur)
- [x] 러시아어 (rus)
- [x] 네덜란드어 (nld)
- [x] 체코어 (ces)
- [x] 일본어 (jpn)
- [x] 힌디어 (HIN)
- [x] 벵골어 (ben)
- [x] 헝가리어 (훈)
- [x] 한국어 (kor)
- [x] 베트남어 (VIE)
- [x] 스웨덴어 (swe)
- [x] 페르시아어 (fas)
- [x] 요루바어 (yor)
- [x] 스와힐리어 (swa)
- [x] 인도네시아어 (인도)
- [x] 슬로바키아어 (slk)
- [x] 크로아티아어 (HRV)

#### 💻 OS 호환성
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows(지원되지 않음)
- [x] 🍎 Mac Intel x86
- [x] 🍎 애플 실리콘 맥
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## 기여
문제 또는 끌어오기 요청을 열기 전에 [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Python 코드 정규화 규칙을 읽고,
분기 및 풀 요청 워크플로, GUI 범례 및 README 번역, TTS 엔진 추가, 테스트.

## 베타 테스트를 위한 하드웨어 기부를 찾습니다
다음과 같이 개발 테스트를 위한 모든 종류의 하드웨어를 받습니다:
- Nvidia supporting cuda > = 11.8
- XPU INTEL CARDS
- ROCm > = 5.7을 지원하는 ROCm AMD 카드
- 노트북 HP Fury G10/G11 또는 Dell 7780 I7 또는 I9

## 크레디트
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- 연구 및 실제 제작 과정에서 검증된 TTS(텍스트-음성 변환)용 딥러닝 툴킷.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- 빠르고 로컬 기반의 신경망 TTS(텍스트-음성 변환) 엔진.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2용 ggml 추론 코드.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Mini용 ggml 추론 코드.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- ggml 기반의 오디오 모델용 올인원 순수 C++ 추론 엔진.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- MusicGen 외에 인터루드에 사용되는 Google Magenta의 음악 모델(가중치 CC BY 4.0).

<a id="special-thanks"></a>
## 특별히 감사드립니다
모든 재정 및 코드 기여자에게 각 기여와 제안은 E2V의 품질을 개선하는 데 도움이 됩니다.