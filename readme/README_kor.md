<a id="ebook2videobook"></a>
# 📚 전자책을 오디오북으로(E2V)
> [!NOTE]
**초기 개발 단계: ebook2videobook은 전자책을 영화로 만듭니다. [Storyboard of the movie](#storyboard)를 참고하세요.**<br>
Drew Thomasson과 기여자들이 만든 [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24(Apache 2.0)에서 출발했으며,<br>
ebook2audiobook이 하는 모든 일, 곧 전자책을 오디오북으로 만드는 일도 그대로 합니다. 아래 내용의 대부분은 그에 대한 설명입니다.<br>
아직 PyPI에도 Docker Hub에도 없습니다. 이 저장소에서 설치하고 Docker 이미지는 로컬에서 빌드하세요.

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
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 오디오북과 함께 만들어지는 **전자책의 영화** (`mp4`): 천천히 움직이는 숏의 그림, 또는 비디오 모델이 목소리에 입술을 맞춰 움직이게 한 그림(GPU), 목소리, 챕터, 자막 ([see below](#storyboard))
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
- `[voice:/path/to/voice/file]...[/voice]` — 기본 목소리나 GUI/CLI에서 고른 목소리를 다른 목소리로 바꿉니다. `[voice:none]...[/voice]` — 모델에 내장된 목소리(있는 경우)
- `[prompt]...[/prompt]` — 텍스트를 읽지 않고, 영화의 그림과 그 움직임을 위한 프롬프트로 씁니다. `[prompt:N]...[/prompt]` — 같은 기능으로, 화면에 **N초** 동안 보입니다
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

1. 이 저장소에서 **명령 설치하기** (아직 PyPI에 없음)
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
### 영화의 스토리보드
전자책에서 영화로: LLM이 전자책 전체를 읽고 다음을 씁니다.
   1. **대사**: 각 대사를 누가 말하는지, 정확히 어떤 말인지. 대사는 어떤 언어든, 번역했을 때도, 전자책에 따옴표나 줄표가 있는 곳입니다. 누가 말하는지는 [E2A-SML](https://github.com/DrewThomasson/E2A-SML)의 리더가 찾아냅니다.
      나머지는 모두 내레이션(내레이션 목소리)입니다.
      LLM이 모든 언어를 똑같이 잘 읽지는 못합니다. 대사의 3분의 1 이상에서 말하는 사람을 찾지 못하면 알려 줍니다. 이름이 틀렸는지는 LLM이 알 수 없으니 몇 군데 확인해 보세요.
   2. **등장인물**, 한 명에 시트 한 장: 이름, 역할, 성별, 나이, 외모, 성격, 목소리, 그리고 이야기를 들려주는 인물이 있다면 그 인물.
      말하는 인물부터 시작합니다. 전혀 말하지 않는 인물은 책에 이름이 자주 나오거나 두 번 이상 모습이 나올 때 포함됩니다. 나머지 인물의 이름은 목록이 만들어질 때 알려 줍니다. 그림에는 나올 수 있지만 시트도 초상화도 없습니다.
      나이는 책에 나온 나이이고, 없으면 책의 내용으로 보아 가장 그럴듯한 나이입니다. 예를 들어 학교에 다니는 소년, 다 큰 딸들의 어머니입니다. 목소리와 초상화는 나이에 맞춰 고르니, 틀렸으면 시트에서 고치세요.
   3. **구성**: 장면마다 무슨 일이 일어나는지, 장소와 그 모습, 시간, 분위기, 누가 있고 어떻게 연기하는지,
      곧 각자 어디에 있고 무엇을 하는지. 한곳에서 길게 이어지는 대화는 약 4분짜리 장면들로 나뉘고, 영화는 끊김 없이 다음 장면으로 넘어갑니다.
      영화가 몇 분인지 정하세요. 프로듀서가 소설을 다룰 때처럼, 이야기에 가장 덜 필요한 부분은 빠지고 다른 장면들은 짧아집니다.
      남는 부분은 전자책의 말 그대로이며, 아무것도 다시 쓰지 않습니다. 기본값은 전자책 전체를 남기는 것입니다.
   4. **대본**: 남는 각 장면의 숏들. 누가 보이는지, 구도, 그리고 말이 들리는 동안 무엇이 보이는지. 숏은 약 6초이고, 한 문장이 더 길지 않으면 최대 10초입니다.
      텍스트는 목소리, 문장, 단락이 끝나는 곳에서 나뉘며, LLM이 나누는 일은 없습니다. 누가 말하는지는 대사에서 옵니다. 숏마다 말하는 사람은 많아야 한 명이고, 각자의 오디오가 있습니다.

**전자책의 유형**이 읽는 방식을 정합니다. **스토리보드** 옆의 목록이나 `--ebook_type`에서 고릅니다. 설명서에는 등장인물이 없고, 소설에는 따라야 할 단계가 없습니다.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

에세이와 기술 전자책에는 누군가를 인용하더라도 대사가 없습니다. 그래도 ✚로 등장인물을 추가할 수 있습니다. 이런 책의 그림에는 읽을 것이 없습니다. 이미지 모델은 단어도 숫자도 수식도 제대로 쓰지 못하기 때문입니다.
유형은 챕터가 아니라 전자책 전체에 적용됩니다. 등장인물과 장소는 어디서나 같습니다. 목록은 다음 전자책을 위해 선택을 기억합니다. 유형을 바꾸면 전자책을 다시 읽고, 잠근 것만 남습니다. 에세이나 기술 전자책에서는 이전 등장인물이 영화에서 빠지고, 등장인물이 있는 유형으로 바꾸면 돌아옵니다.
유형이 생기기 전에 만든 프로젝트는 소설로 취급되며, 다시 읽지 않습니다.

그다음 LLM 없이, 말하는 등장인물마다 나이와 성별에 맞는 `voices/`의 **목소리**를 자기 말에만 받습니다. `said Alice`는 내레이션 목소리의 몫이며, 이것은 오디오북의 목소리입니다.
이야기를 들려주는 등장인물과 내레이션 목소리는 같은 사람입니다. 목소리를 지정하지 않으면 나이와 성별에 맞는 목소리를 받습니다.
모든 TTS 엔진을 쓸 수 있으며, 목소리를 복제하는 엔진이 가장 좋은 결과를 냅니다.

이어서 이미지 모델이 이 컴퓨터에서 **그림**을 그립니다. 등장인물과 장소마다 한 장, 그것을 바탕으로 숏마다 한 장을 그리므로 얼굴, 옷, 방이 숏이 바뀌어도 그대로이고, 구도가 정한 만큼 가까이 보입니다.
이미지 모델이 읽는 글은 LLM이 영어로 씁니다.

마지막으로 오디오북과 함께 **영화**(`<audiobook name>.movie.mp4`)가 그 옆에 만들어집니다. 말이 읽히는 동안 나오는 각 숏의 그림(느린 줌이나 팬), 오디오, 챕터, 자막이 들어가며, 자막은 `<audiobook name>.movie.vtt`에도 있습니다.
GPU가 필요 없습니다.

12 GB 이상의 GPU가 있으면 비디오 모델이 각 숏을 그 그림에서 **움직이게** 할 수 있습니다. 말하는 모습이 보이는 등장인물은 입술을 목소리에 맞춰 자기 말을 하고, 내레이터가 이어 가는 동안에는 가만히 있습니다(`said Alice`). 다른 숏은 LLM이 쓴 대로 움직입니다. 몸짓, 나뭇잎, 빛 같은 것입니다.

사용 방법:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     **스토리보드**가 체크되어 있는 동안에는 비디오가 있는 출력 형식만 고를 수 있습니다: `mp4`, `mov` 또는 `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     스타일은 실사 영화, 3D 애니메이션, 만화, 목록의 다른 것, 또는 영어로 직접 쓴 말입니다. 자동: LLM이 책에 어울리는 것을 고릅니다.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, 이미지 모델, 크기는 모든 챕터에 같습니다. LLM은 전자책 전체를 읽고, 등장인물은 한 모델이 그리며, 영화의 크기는 하나이기 때문입니다.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     길이는 추정치로, 초당 13글자와 숏 사이 1초의 침묵으로 계산합니다. 느린 목소리면 영화가 길어집니다.
     빠지는 것은 문장 전체이며 문장의 일부만 빠지지 않고, 그 자리에 아무것도 쓰지 않습니다. 중요한 장면은 남은 내용을 읽어 보세요. 작은 LLM은 뒤의 문장이 언급하는 내용을 빼 버릴 수 있습니다.
     빠진 것은 읽지도 그리지도 않고 오디오북에도 없지만, 프로젝트 파일에는 남습니다. 원할 때 다시 넣으면 🡆는 없는 것만 만듭니다.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚는 등장인물을 추가하고 🗑는 삭제합니다. 다시 읽으면 또 찾아낼 수 있으니, 완전히 빼려면 대신 **영화에 포함**의 체크를 해제하세요.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     그래도 고칠 수 있습니다. 한 명을 다시 읽게 하려면 🗑를 누른 다음 ⇄를 누르세요.
     **등장인물의 내 그림**을 시트에 끌어다 놓으면 영화 전체에서 그 모습이 됩니다. 아래의 **내 그림**을 참고하세요.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     장면의 **장소**는 영화 세트처럼 그 장면이 벌어지는 곳입니다. 장소가 같은 장면은 모두 그 모습과 그림을 함께 씁니다. 고치거나 그 장소의 내 그림을 넣으면 모두 바뀝니다.
     이 장면만 옮기려면 다른 장소를 고르거나 새 장소를 입력하세요.
     **연출**은 배우들에게 요구하는 것입니다. 원하는 대로 쓴 다음 장면의 ⇄를 누르면 그에 따라 숏을 다시 만듭니다.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     전자책의 텍스트는 대사 대신 **프롬프트**가 될 수 있습니다. 그 숏의 목소리로 🎬 **프롬프트**를 고르세요. 그러면 그 텍스트는 고른 시간(초) 동안 그림에 무엇이 보이고 어떻게 움직이는지를 나타내며, 아무도 읽지 않습니다.
     전자책 자체나 인터페이스의 챕터에서 텍스트를 `[prompt]...[/prompt]`로 감싸도 같은 효과가 있습니다. 직접 추가한 텍스트를 감싸도 됩니다: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM은 그것을 영어로 번역하기만 합니다.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     오디오북에도 같은 침묵이 있고, 자막에는 그 부분에 아무것도 없습니다.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     등장인물이나 장소는 등장하는 스타일마다 그림이 한 장씩 있고, 외모와 설명은 같습니다. 직접 넣은 그림은 모든 스타일에서 그대로입니다.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     영화가 만들어지면 ✎에 그 문장의 숏에 대한 두 가지가 모두 있습니다. ✔는 그대로 유지하고, ⇄는 이 숏을 다시 만듭니다.
     바꾸지 않고 ✔를 누르면 다른 테이크가 됩니다.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     모든 것은 챕터 전체를 만들 때와 같습니다. 목소리, 변환할 때의 TTS 엔진 설정(메인 페이지에 지금 무엇이 있든), 스타일도 그대로입니다.
     그림은 다시 그리지 않습니다.
   - **헤드리스 모드**: 같은 시트가 프로젝트 파일 `<ebook name>.story.json`에 있습니다
     `--story` 옵션에는 비디오가 있는 `--output_format`이 필요합니다: `mp4`(기본값), `mov` 또는 `webm`.
     1. 각 대사를 누가 말하는지 쓰고 거기서 멈추기:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        `"dialogue"`에서 대사의 `"speaker"`를 고치세요: 등장인물, 새 이름, 이름이 없는 사람이면 `"?"`, 내레이터면 비워 둡니다. 전자책을 다시 읽을 때 유지하려면 `"locked": true`를 추가하세요.
        `"chapter"`와 `"spans"`는 텍스트에서의 위치를 나타내므로 그대로 두세요. 장면이 생긴 뒤에는 숏에서 고친 말하는 사람이 대사에도 반영되고, 반대도 마찬가지입니다.
        그다음 등장인물 쓰기:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. 파일을 편집하세요: `"locked": true`는 등장인물을 그대로 유지하고, `"keep": false`는 빼며, `"narrator": true`는 이야기를 들려주는 인물입니다(없으면 내레이션 목소리).
        `"name"`만 필수이므로, 처음 실행하기 전에 직접 파일을 쓸 수도 있습니다.
     3. 장면과 영화가 거기서 쓰는 것을 쓰고 거기서 멈추기. `--movie_length`는 대략 몇 분인지이고, `0`이나 지정하지 않으면 전자책 전체입니다:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        장면마다 `"outline"`(`keep`, `shorten` 또는 `leave_out`)과 `"weight"`, 곧 그 장면이 없으면 이야기가 잃는 것(`main`, `useful` 또는 `extra`)이 있습니다.
        길이를 바꾸면 구성을 다시 만들고, 같은 길이면 고친 그대로 둡니다.
        `"outline_locked": true`는 길이와 상관없이 선택을 유지합니다. 짧게 할 장면에서는 `"keep": false`가 숏을 뺍니다. 하나도 없으면 LLM이 고릅니다.
        파일의 `"movie_length"`는 옵션과 같습니다.
     4. 숏을 쓰고 거기서 멈추기. 이미 읽은 텍스트는 다시 읽지 않습니다. 대본은 읽을 수 있도록 프로젝트 파일 옆에도 저장됩니다: `<ebook name>.fountain`.
        고칠 때는 거기가 아니라 프로젝트 파일에서 고칩니다:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. 장면을 편집하세요: `"locked": true`는 장면을 그대로 유지합니다. 숏의 텍스트는 `"sentences"`에 한 줄에 하나씩 있습니다. 시작 위치를 바꾸려면 줄을 앞이나 뒤의 숏으로 옮기고, 둘로 나누려면 숏을 복사해 줄을 나눠 가지세요.
        `"kind"`는 `narration`, `speech`, `thought` 또는 `prompt`이고, `"speaker"`는 등장인물이거나 다른 사람이면 `"?"`이며, `"spoken"`은 내레이터의 `said Alice` 없이 이 등장인물이 하는 말만입니다(비어 있으면 텍스트 전체).
        `prompt`는 아무도 읽지 않습니다. 그 텍스트는 `"seconds"` 동안(1~60, 없으면 텍스트 길이에 따라 4~8) 그림에 보이는 것입니다.
     6. 목소리를 고르고 거기서 멈추기:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. `"voices"`를 편집하세요: `"file"`은 `voices/`의 목소리(`eng/child/female/DaisyStudious.wav`), 프로젝트 파일 옆의 오디오 파일, 또는 다른 파일의 경로이며, `--voice`의 것처럼 정리됩니다.
        비어 있으면 내레이션 목소리, 곧 이름이 `""`인 항목이 읽습니다. `"locked": true`는 등장인물의 나이나 성별이 바뀌어도 목소리를 유지합니다.
        `"narrate_speeches": false`는 대사 안에서 내레이션 목소리가 하는 말(`said Alice`)을 뺍니다. 거기서는 등장인물의 말만 들립니다.
        `"narrate": false`는 내레이션을 모두 뺍니다.
     8. 등장인물과 장소(`--story_step looks`), 그다음 숏(`--story_step images`) 그리기. `--image_style`로 스타일을 고릅니다:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"`는 일부 챕터에 다른 것을 지정합니다: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        숫자는 장면의 `"chapter"`이고, 값은 `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume`, `--ambience_volume`의 값과 같습니다.
        거기 없는 것은 영화와 같습니다.
        이 스타일로 그린 등장인물이나 장소의 그림은 그 `"styled"`에 있습니다.
     9. 그림은 프로젝트 파일 옆의 `<ebook name>.story_pictures/`에 있습니다. 등장인물, 장소, 숏마다 `"picture"`가 있습니다:
        `"text"`는 이미지 모델이 읽는 것(숏에는 스타일, 모습, 장소, 장면의 `"light"`가 더해짐), `"seed"`는 다른 그림을 위한 다른 숫자, `"file"`은 내 그림일 수 있고, `"locked": true`는 지금 있는 그림을 유지합니다.
        고쳐서 바뀐 것만 다시 그립니다. 예를 들어 앨리스의 새 모습과 앨리스가 보이는 숏입니다.
        그 전에 등장인물이나 장소의 내 그림을 지정하려면 경로만으로 충분합니다: `"picture": "alice.jpg"`, 프로젝트 파일 옆.
     10. 오디오북과 영화를 만들거나 모든 단계를 한 번에 하려면 `--story_step` 없이 다시 실행하세요. `--movie_size`는 `480p`, `720p`, `1080p`, 또는 오디오북만이면 `none`이고, `--image_model none`은 그림을, 따라서 영화도 뺍니다:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech`는 등장인물이 말하는 모습이 보이는 숏을 움직이게 하고, `all`은 다른 숏도 움직이게 합니다. 숏마다 `"motion"`이 있습니다:
         `"mode"`는 `auto`, `speaks`, `moves` 또는 `still`이고, `"text"`는 무엇이 움직이는지를 영어로 쓴 것(비어 있으면 LLM이 씀), `"seed"`는 다른 테이크를 위한 다른 숫자입니다.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         `--story_step images`에도 함께 주면 영화 전에 이 텍스트들을 읽고 고칠 수 있습니다. 바뀐 것만 다시 만듭니다:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music`은 목소리 아래에 음악을, `ambience`는 장소의 소리를, `all`은 둘 다 넣습니다. `--story_step sounds`와 함께 주면 그것을 쓰고 만든 다음 거기서 멈춥니다.
         장면마다 `"music"`과 `"ambience"`가 있습니다: `"text"`는 소리 모델이 읽는 영어 글, `"seed"`는 다른 것을 위한 다른 숫자, `"file"`은 내 파일일 수 있고, `"on": false`나 그냥 `"music": false`면 뺍니다.
         `"music_style"`, `"music_volume"`, `"ambience_volume"`(퍼센트)은 `--music_style`, `--music_volume`, `--ambience_volume`처럼 영화 전체에 적용되고, `"chapter_options"`는 챕터에 다른 값을 줍니다: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: 처음 사용할 때 내려받고(가장 작은 것은 2.7 GB) llama.cpp로 GPU에서, 또는 CPU에서 느리게 실행됩니다. `--llm_model`로 다른 LLM을 고르며, 어떤 `.gguf` 파일이든 됩니다.
     Intel CPU가 있는 Mac에는 llama.cpp 패키지가 없습니다. 처음에 e2v가 설치하는 `cmake`와 macOS 컴파일러(`xcode-select --install`)로 5~30분 동안 컴파일합니다.
     이런 컴퓨터, 특히 RAM이 8 GB이면 LLM이 느립니다. 다른 컴퓨터를 서버로 쓸 수 있습니다. 아래를 참고하세요.
   - 등장인물과 장소의 **내 그림**(JPEG, PNG 또는 WebP): LLM이 각 그림을 보고 보이는 것을 씁니다. 이 등장인물이나 장소가 나오는 모든 숏의 프롬프트에는 시트의 말이 아니라 이 말이 들어갑니다.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm`은 등장인물의 내 그림에서 얼굴과 머리카락을 가져오고, 옷과 장소에는 말만 씁니다.
     카메라를 보고 있고 너무 멀지 않은 얼굴 하나가 가장 좋습니다. LLM이 그림을 보려면 파일이 하나 더 필요하며 처음에 내려받습니다(가장 작은 것은 0.7 GB). 직접 준비한 `.gguf` 파일에는 옆에 `mmproj` 파일이, 직접 운영하는 서버에는 그림을 읽는 모델이 필요합니다. 없으면 시트의 말을 쓰고 알려 줍니다.
   - **내 LLM 서버**(Ollama, LM Studio, vLLM, 클라우드 API 등): `--llm_url`, 웹 인터페이스에서도 됩니다. 전자책의 텍스트와 등장인물 및 장소의 내 그림이 그 서버로 전송됩니다.
     서버의 첫 번째 모델을 쓰며, `--llm_model`로 다른 모델을 고릅니다. API 키는 환경 변수에만 넣고, 명령줄이나 인터페이스에는 절대 넣지 마세요: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **이미지 모델**: `--image_model`, 처음 사용할 때 내려받습니다. 12 GB 이상의 GPU용인 `flux2-klein`([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB)은 얼굴, 옷, 장소를 유지합니다.
     더 작은 GPU나 CPU용인 `dreamshaper-lcm`([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5.5 GB)은 더 단순합니다.
     이 모델은 [IP-Adapter](https://huggingface.co/h94/IP-Adapter)(2.6 GB 추가)를 써서, 직접 그린 초상화나 내 그림에서 각 등장인물의 얼굴과 머리카락을 유지합니다. 마음에 들 때까지 초상화를 다시 그리세요. 모든 숏이 그것을 따릅니다.
     옷과 장소는 글로 쓴 모습만 따르며, 멀리 보이는 두 사람이나 한 숏에 나오는 세 명 이상도 마찬가지입니다. 그렇지 않으면 얼굴이 뒤섞입니다.
     얼굴을 유지하면 웃음이나 외침이 더 부드러워집니다. 4코어 CPU에서 그림 한 장은 이것으로 약 30초, `flux2-klein`으로는 1.5~4분 걸립니다. 소설 전체에는 GPU를 쓰세요.
   - **영화**: `--movie_size`, 기본값은 720p. 4코어 CPU에서는 재생 시간보다 약 6배 빠르게 만들어지고, `1080p`는 그 절반 속도입니다. 한 시간은 약 0.5 GB이고, 모두 다시 만들지 않고 문장을 고칠 수 있도록 변환 폴더에도 그만큼 더 필요합니다.
     그림 둘레에 남은 단색 테두리는 잘라 냅니다. 그림의 너비는 약 1024픽셀이므로 `1080p`는 더 선명한 영화가 아니라 더 부드러운 영화입니다. 한 장면에서 2초보다 짧은 숏들은 그림을 함께 씁니다.
   - **움직임**: `--movie_motion`, 기본값은 없음. 말하는 등장인물에는 [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers)(내려받기 24 GB), 다른 숏에는 [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers)(25 GB)를 쓰며, 12 GB 이상의 GPU와 32 GB RAM이 필요합니다. 목소리와 텍스트를 18 GB 모델로 읽는데, 메모리가 부족하면 디스크로 옮겨집니다.
     CPU에서도 되지만 영화 1초에 약 한 시간이 걸립니다.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     모델에서 대사는 한 단어라도 최소 4.7초입니다. 만들 수 없는 숏은 느린 줌을 유지하며, 그 때문에 영화가 멈추는 일은 없습니다.
     그림에 한 사람만 있을 때 가장 잘 말합니다. 두 사람이면 다른 사람의 입술도 움직일 수 있으니, 그 숏에는 `still`이나 `moves`를 고르세요.
   - **소리**: `--movie_sound`, 기본값은 없음. 음악은 간주곡 모델(`--interlude_model`)이 장면의 분위기에 따라 만듭니다. 한 챕터에서 분위기가 같은 장면은 음악 하나를 함께 씁니다.
     배경음은 [AudioLDM 2](https://huggingface.co/cvssp/audioldm2)(내려받기 4.5 GB)가 장소와 시간에 따라 만듭니다. 둘 다 누군가 말하기 전에 작아졌다가 나중에 돌아오고, 간주곡에는 자리를 내줍니다.
     긴 장면에서는 음악이 이따금 쉽니다. 4코어 CPU에서는 각각 약 2분으로 잡으세요. 같은 것은 한 번만 만듭니다.
     이것은 영화에만 있고 오디오북은 그대로입니다. `<ebook name>.story_sounds/`에 있습니다. 만들 수 없는 소리는 빠지며, 그 때문에 영화가 멈추는 일은 없습니다.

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
음성 분리, 간주 음악, LLM, 스토리보드의 이미지 모델과 비디오 모델, argos-translate 패키지, tesseract 데이터, jieba, 목소리)을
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
### 스토리보드의 챕터를 비디오로 만들기: `tools/chapter2video/chapter2video.py` (시제품)
전자책 전체를 변환하지 않고 [storyboard](#storyboard)의 챕터 하나로 영화를 만들어 목소리와 그림을 시험해 봅니다: 등장인물마다 목소리 하나, 숏마다 느린 줌이나 팬이 있는 그림 한 장, 켜고 끌 수 있는 자막.
고쳤든 고치지 않았든 `<ebook name>.story.json`을 읽습니다. 누가 말하는지, 숏, 숏에 보이는 것이 모두 거기서 옵니다.
모델과 패키지는 처음 사용할 때 내려받습니다.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. 전자책 전체의 영화처럼 조립되며, 그림은 해당 숏이 시작할 때 바뀝니다.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - 한 번에 하기: 스토리보드 대신 전자책을 주면 먼저 e2v가 스토리보드를 쓰게 합니다(전자책 전체를 읽습니다).
   - 말하는 사람, 숏, 모습을 고치려면 웹 인터페이스나 직접 손으로 스토리보드를 편집하세요. 이미지 모델이 읽는 것(`"picture"`)도 마찬가지입니다.
     목소리는 작업 폴더(`audiobooks/videobooks/<ebook>_chapter<number>/`)의 `voices.json`에 있습니다.
     `--prepare`는 둘 다 쓰고 멈춥니다. 같은 명령을 다시 실행하면 고친 것에 따라 달라지는 부분만 다시 합니다.
   - 고친 그림은 그것만 다시 그립니다. 목소리, 말하는 사람, 문장을 고치면 챕터 전체를 다시 읽습니다.
   - 고친 목소리나 영어 텍스트는 그것이 나온 시트나 숏이 스토리보드에서 바뀔 때까지 남습니다.
   - `"keep": false`가 있는 등장인물은 그리지도 않고 목소리도 주지 않습니다. 스토리보드에 이름이 없는 사람(`?`)은 내레이터가 읽습니다.
   - `--min_shot`초보다 짧은 숏은 장면 안에서 이웃한 숏과 그림을 함께 씁니다.
   - **속도**: CPU 코어 4개에서 110단어짜리 챕터(1분짜리 비디오)에 스토리보드 8분, 영어 텍스트 2~3분, 목소리 5분(XTTS), 그림 한 장에 `dreamshaper-lcm`으로 20~30초가 걸렸습니다. `flux2-klein`은 한 장에 1.5~4분이 필요합니다.
     실제 챕터에는 GPU를 쓰는 것이 좋습니다.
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