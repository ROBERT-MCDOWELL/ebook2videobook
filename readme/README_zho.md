<a id="ebook2videobook"></a>
# 📚 电子书转有声书 (E2V)
> [!NOTE]
**早期开发：ebook2videobook 将电子书转换为电影，请参阅[Storyboard of the movie](#storyboard)。**<br>
它始于[ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24，由 Drew Thomasson 及其贡献者开发（Apache 2.0），<br>
并且仍然具备ebook2audiobook的所有功能：将电子书转换为有声书。以下内容大多对此进行了描述。<br>
尚未在PyPI或Docker Hub上发布：请从此代码仓库安装，并在本地构建Docker镜像。

CPU/GPU转换器从电子书转换为带有章节和元数据的有声读物<br/>
使用高级TTS引擎等等。<br/>
支持语音克隆和1696种语言！
> [!IMPORTANT]
**此工具仅适用于非DRM、合法获得的电子书。** <br>
作者对本软件的任何滥用或由此产生的任何法律后果概不负责。<br>
请负责任地使用此工具，并遵守所有适用法律。

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### 感谢支持ebook2videobook开发者！
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### 本地运行
说明 [![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### 远程运行
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### GUI界面
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>单击以查看Web GUI的图像</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## 演示

**新建默认语音演示**

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>更多演示</summary>

**ASMR语音**

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**雨天之声**

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett的声音**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough之声**

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**示例**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## 目录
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
## 特点
- 🔧 **支持的 TTS 引擎**：`XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **转换多种文件格式** ： `.epub`、`.mobi`、`.azw3`、`.fb2`、`.lrf`、`.rb`、`.snb`、`.tcr`、`.pdf`、`.txt`、`.rtf`、`.doc`、`.docx`、`.html`、`.odt`、`.azw`、`.tiff`、`.tif`、`.png`、`.jpg`、`.jpeg`、`.bmp`、 `.zip`
- 💻 **TextArea**直接转换音频中的短文本
- 🔍 **OCR扫描**用于将文本页面作为图像的文件
- 🔊 **高质量的文本转语音**从近乎实时到近乎真实的语音
- 🗣️ **可选语音克隆**使用您自己的语音文件
- 🌐 **支持1696种语言** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **低资源友好** —运行于**2 GB RAM/1 GB VRAM （最低）**
- 🎵 **有声读物输出格式** ：单声道或立体声 `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **电子书分镜**由大语言模型（LLM）在本机或您的服务器上制作：谁说出每一句台词、角色、场景和镜头，然后是每个角色的声音、每个镜头的画面以及每个场景的音乐和氛围，在电影（[see below](#storyboard)）上映前进行修正
- 🎬 **电子书的电影**（`mp4`），由有声读物制作而成：慢动作镜头画面，或由视频模型通过嘴唇发声（GPU）、语音、章节和字幕（[see below](#storyboard)）来呈现动态效果
- 🧠 **支持SML标签** —精细控制中断、暂停、语音切换等([see below](#sml-tags-available))
- 🧩 **可选的自定义模型**使用您自己的训练模型（ XTTSv2、VITS、FAIRSEQ、PIPER等）
- 🎛️ **由 E2V 团队训练的微调预设模型**<br/>
     <i> （如果您需要其他微调模型，或者您想将您的模型分享到官方预设列表，请联系我们）</i>


<a id="hardware-requirements"></a>
##  硬件要求：
- 最少2GB内存，建议8GB。
- 最少1GB VRAM ，建议4GB。
- 如果在Windows上运行，则虚拟化已启用（仅限Docker ）。
- CPU、XPU （英特尔、AMD、ARM ） *。
- CUDA、ROCm、JETSON
- MPS （苹果硅CPU ）

*<i>现代TTS引擎在CPU上非常慢，因此请使用较低质量的TTS ，如YourTTS、Tacotron2等。</i>

<a id="supported-languages"></a>
## 支持的语言
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## 支持的电子书格式
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **最佳结果** ： `.epub` 或者 `.mobi` 用于自动章节检测

<a id="output-and-process-formats"></a>
## 输出和过程格式
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- 过程格式可以在lib/conf.py中更改

## SML标签可用
- `[break]` —静音（随机范围**0.3–0.6秒** ）
- `[pause]` —静音（随机范围**1.0–1.6秒** ）
- `[pause:N]` —固定暂停（ **N秒** ）
- `[voice:/path/to/voice/file]...[/voice]` — 从 GUI/CLI 将语音切换为默认语音或所选语音。`[voice:none]...[/voice]` — 模型的内置语音（如有）
- `[prompt]...[/prompt]` — 不朗读文本，而是提示电影的画面及其动作。`[prompt:N]...[/prompt]` — 同上，在屏幕上显示**N 秒**。
- `[emotion:sadness]...[/emotion]` — 仅限 Zonos2 和 Zonos3：对一段文字的情感（快乐、悲伤、厌恶、恐惧、惊讶、愤怒、其他、中性；Zonos3 还有平静、困惑）或混合情感，如`[emotion:sadness=0.7,neutral=0.3]`；其他引擎会忽略它

**查看我们的另一个专门用于在您的电子书中自动添加SML的存储库- > [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**在发布安装或错误问题之前，请仔细搜索已打开和已关闭的问题选项卡<br>
以确保您的问题不存在。**

>[!NOTE]
**EPUB格式缺少任何标准结构，如章节、段落、前言等。<br>
因此，您应该首先手动删除任何不想在音频中转换的文本。**


<a id="instructions"></a>
### 使用说明
1. **克隆仓库**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **安装/运行ebook2videobook** ：

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>MacOS 用户注意：会安装 homebrew 来安装缺失的程序。</i>
     
   - **Mac启动器**
     双击 `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     或
     双击 `ebook2videobook.cmd`

     <i>Windows 用户注意：会安装 scoop，以便在无需管理员权限的情况下安装缺失的程序。</i>
   
1. **打开Web应用程序** ：单击终端中提供的URL以访问Web应用程序并转换电子书。`http://localhost:7860/`
2. **对于公开链接** ：
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share`（所有操作系统，仅安装一次，并使用其 python_env 文件夹中的 Python）

> [!IMPORTANT]
**如果脚本停止并再次运行，则需要刷新gradio GUI界面<br>
让网页重新连接到新的连接套接字。**

<a id="pip-install"></a>
### 使用 pip/pipx 安装
另一种安装和启动 ebook2videobook 的方法，无需克隆仓库：使用 pip 安装 `ebook2videobook` 命令<br>
（所有操作系统，任何 Python 3.8+）。包含上述启动脚本的克隆仓库仍以相同的方式运行。

1. **安装命令**，来自此代码仓库（尚未在PyPI上发布）
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   或带紫外线
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   或带胡椒
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **安装/运行ebook2videobook**，选项与启动脚本相同：
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   如果找不到该命令（pip 的脚本文件夹不在您的 PATH 中）：`python -m ebook2videobook`

- 首次启动时，ebook2videobook 会被复制到`~/ebook2videobook`（Windows 上为`%USERPROFILE%\ebook2videobook`）并安装在那里<br>
  使用其启动脚本，与`./ebook2videobook.command`或`ebook2videobook.cmd`的操作完全相同。
- 要使用其他文件夹，请在首次启动前设置`E2V_HOME`，并在后续启动时保持该设置<br>
  （即在 Linux/MacOS 上为`export E2V_HOME=/data/ebook2videobook`，在 Windows 上为`setx E2V_HOME D:\ebook2videobook`，然后是新终端）。<br>
  保持路径简短：在 Linux/MacOS 上最多 98 个字符，在 Windows 上最多 179 个字符，请参阅[Common Issues](#common-issues)。
- 该文件夹是一个普通的 ebook2videobook 文件夹：`./ebook2videobook.command`（`./e2v.sh`）和`ebook2videobook.cmd`（`e2v.cmd`）也适用于它。
- 如果该文件夹中已经有克隆或下载的ebook2videobook，则会按原样启动，pip绝不会对其进行更改。
- 提供给`--ebook`、`--ebooks_dir`、`--voice`、`--voice_map`、`--custom_model`和`--output_dir`<br>的相对路径
  从您输入命令的文件夹中读取。
- 无需停用您的 venv 或 conda 环境：ebook2videobook 始终在其自己的`python_env`中运行。
- **Docker**：`ebook2videobook --script_mode build_docker`（可选搭配`--docker_mode compose`或`--docker_mode podman`）<br>
  从该文件夹构建镜像。同样在该文件夹中运行它打印的`docker run` / `docker compose`命令：<br>
  它们的`./ebooks`、`./audiobooks`……挂载和 Compose 文件都与其相关。该镜像采用相同的选项，<br>
  使用容器内的路径（`/app/...`），请参阅[Docker](#docker)。
- **更新**：`pipx upgrade ebook2videobook`、`uv tool upgrade ebook2videobook`或`pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`。<br>
  下次启动时将更新应用文件，并保留`python_env`、模型、语音、有声读物以及您添加到文件夹中的所有内容。
- **卸载**：仅使用`pip uninstall`、`pipx uninstall`或`uv tool uninstall`只会删除命令：<br>
  文件夹及其数 GB 的模型将保留。首先使用命令本身卸载 ebook2videobook：
  1. 将您的有声读物移出该文件夹的`audiobooks`子文件夹：文件夹中的所有内容都将被删除。
  2. `ebook2videobook --uninstall`<br>
     它会运行该文件夹的卸载程序，该程序会要求您确认，然后删除快捷方式以及其安装的程序<br>
     （列于`.installed`）和文件夹内容，然后删除该文件夹。
  3. 运行它最后打印的命令以删除`ebook2videobook`本身，具体取决于您的安装方式：<br>
     `pipx uninstall ebook2videobook`、`uv tool uninstall ebook2videobook`或`pip uninstall ebook2videobook`。
  4. 如果您构建了 Docker 镜像：`docker rmi ebook2videobook:<tag>`和`docker volume rm e2v_venvs`<br>
     （使用 Podman：`podman rmi localhost/ebook2videobook:<tag>` 和 `podman volume rm e2v_venvs`）。

<a id="basic-usage"></a>
### 基本用法
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install**（所有操作系统）
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]** ：电子书文件的路径
  - **[--voice]** ：语音克隆文件路径（可选）
  - **[--language]** ： ISO-639-3中的语言代码（即： ita代表意大利语， eng代表英语， deu代表德语... ）。<br>
    默认语言为eng ，对于./lib/lang.py中设置的默认语言， --language是可选的。<br>
    还支持ISO-639-1 2字母代码。


<a id="example-of-custom-model-zip-upload"></a>
###  自定义模型 Zip 上传示例
  （必须是包含必需模型文件的 .zip 文件。XTTSv2 示例：config.json、model.pth、vocab.json 和 ref.wav）
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>注意：自定义模型中的 ref.wav 始终是转换所使用的声音</i>
     
- **<custom_model_path>**：`model_name.zip` 文件的路径，
      该文件必须包含（取决于 TTS 引擎）所有必需文件<br>
      （参见./lib/models.py ）。

<a id="storyboard"></a>
### 电影分镜脚本
从电子书到电影：LLM 阅读整本电子书并撰写
   1. **其对话**：每句话是谁说的，具体说了哪些话。台词是指电子书中带有引号或破折号的部分，无论是什么语言，翻译后也是如此；[E2A-SML](https://github.com/DrewThomasson/E2A-SML)的读者可以找到是谁说的这些台词。
      其余均为旁白（画外音）。
      LLM 也不能很好地读取每种语言：当它在三分之一或更多的行中找不到任何人时，系统会告知您。它无法判断名字是否错误，请看其中一些例子。
   2. **其角色**，每人一张：姓名、角色、性别、年龄、外貌、性格、声音，以及谁来讲述故事（如有）。
      它始于那些开口说话的人。当书中经常提到某人或不止一次地展示某人时，这个人从未开口说话。在列出名单时会提及其他人的名字：即使没有说明文字或肖像，照片仍然可以展示他们。
      年龄是书中所述的年龄，否则就是根据书中所述最有可能的年龄：一个在校的男孩，几个成年女儿的母亲。声音和肖像也是随之选定的：如果选错了，请在表格上更正。
   3. **其大纲**：各个场景，每个场景中发生的事情、地点和外观、时间、氛围、在场的人物以及如何演绎：
      每个人在哪里，他们在做什么。在一个地方进行的长时间对话被剪辑成大约4分钟的场景，电影从一个场景到下一个场景，中间没有停顿。
      说一下电影的时长：最不必要的情节被舍弃，其他场景被缩短，就像制片人对待小说那样。
      保留的是电子书中的文字，没有任何内容被改写。默认情况下，整本电子书都会保留。
   4. **其脚本**：每个场景的固定镜头：看到谁、构图以及在听到台词时我们看到的内容。一个镜头持续约6秒，最长10秒，除非一句台词更长。
      文本在语音、句子或段落结束处截断，绝不会由 LLM 截断。说话者来自对话：每个镜头最多有一个说话者，并有其对应的音频。

**电子书的类型**说明了其阅读方式：**故事板**旁边的列表，或`--ebook_type`。手册没有角色，小说没有需要遵循的步骤。

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

即使在引用某人的话时，论文和技术电子书也没有发言。您仍然可以使用 ✚ 添加角色。他们的图片中没有任何可读内容：图像模型不会写出正确的单词、数字或公式。
类型适用于整本电子书，而非单个章节：其角色和地点在所有地方都相同。该列表会保留您为下一本电子书所做的选择。使用另一种类型，电子书将被再次阅读，只有被锁定的内容才会保留；在散文或技术类电子书中，之前的角色将从电影中消失，它们将以包含角色的类型回归。
在有字体之前创作的作品是一部小说，不会再被阅读。

然后，如果没有 LLM，每个说话的角色都会获得一个与其年龄和性别相符的`voices/`**声音**，仅用于其自己的话语：`said Alice`保持旁白声音，即有声读物的声音。
讲述故事的角色和画外音是同一个人：当您没有提供年龄和性别时，它会获得其中一个。
所有TTS引擎都有效，其中克隆声音的引擎效果最佳。

然后，图像模型在这台机器上绘制**其图像**：每个角色和场景各一张，并从中绘制每个镜头的图像，因此从一个镜头到下一个镜头，面部、衣着和房间保持不变，从构图所指示的最近距离观看。
LLM 以英语写下图像模型所读到的内容。

最后，**电影**与有声读物一起制作完成，旁边是`<audiobook name>.movie.mp4`：每个镜头的画面，同时朗读其文字，并伴有缓慢的缩放或平移、音频、章节和字幕，这些内容也在`<audiobook name>.movie.vtt`中。
它不需要 GPU。

如果配备 12 GB 或更大的 GPU，视频模型可以**让镜头动起来**，每个镜头都从其图片开始：看到的说话角色会说出其话语，嘴唇与声音同步，而旁白仍在继续（`said Alice`），其他镜头则会按照 LLM 的描述动起来：一个手势、一片树叶、一道光。

使用说明
   - **Web界面**：勾选**Storyboard**并转换。在预览章节后，如果已启用，LLM将朗读对话、角色、情节和场景：这需要一些时间。只会朗读您保留的章节。
     然后显示故事板，一页显示所有内容。**在顶部**，显示整本电子书的内容。**在其下方**，是章节列表，旁边是所选章节的面板：其摘要、选项、角色、场景及其镜头。
     🡆执行下一步，然后返回到同一个面板，其中包含更多内容：每个场景的镜头和声音，每个角色和地点的图片，然后是其中一个场景的图片和声音，作为示例。🡆 上方的文字说明接下来会显示哪一个。
     最后一个🡆代表所有仍缺失的内容，然后是有声读物和电影。🡄返回主页，您的更改已保存。
     您可以随时更正任何内容，🡆然后系统只会再次执行您的更正所涉及的更改。点击面板中的标题即可折叠其部分。
     您已更正的内容将保留，无需勾选：列表中带有🔒的内容将保留，此列表下方的⇄仅替换其余内容。
     要放弃一个声音、一张图片或一段声音，旁边的⇄会生成另一个。场景会保持您修改后的状态，直到您再次修改。
     图片或声音的英文文本也会保留，直到其所描述的人物、地点或场景发生变化。
     摘要以界面语言呈现。非常短的章节没有摘要。它们只是为了帮助您：电影不会使用它们，命令行也不会生成它们。
     勾选**Storyboard**时，您只能选择包含视频的输出格式：`mp4`、`mov`或`webm`。
     - **电影的选项**。主页上**分镜脚本**旁边的列表适用于整部电影：电子书的类型、LLM、图像模型或完全没有图片、图片的**风格**、电影的大小或没有电影、电影的动作和声音。
     风格可以是电影、3D 动画、卡通、列表中的任何其他风格，也可以用您自己的英文描述。自动：LLM 会选择适合该书的风格。
     每个章节在其面板上方都有自己的样式、动作和声音，全部设置为**自动**：正如主页所说，当您稍后在那里更改时也是如此。选择另一个，只有这一章有。
     包含音乐或氛围的章节也有其独特的音乐风格和音量，在**自动**模式下也是如此：正如**整部电影**所说。选择或键入它们。
     LLM、图像模型和尺寸对于所有这些产品都是一样的：LLM 读取整本电子书，一个模型绘制一个角色，一部电影有一个尺寸。
     - **整部电影**，位于剧情简介下方：点击即可打开。输入**电影时长**，然后✂：每个场景可保留 (✔)、缩短 (✂) 或省略 (✖)，根据没有该场景时故事会失去什么来决定，最后一个选项始终有效。
     这是一个建议：可针对任何场景进行更改。您的选择将保持（🔒）另一个时长，✂ 将通过其他场景来弥补。**自动**会撤销您的选择：场景时长由电影时长决定。
     时长为估算值，每秒13个字母，两段镜头之间有一秒的静默：语速较慢，电影时长较长。
     整句话都会消失，绝不会只消失一部分，也不会有任何内容替代它们：阅读一段重要场景的残余内容，一个小型大语言模型可能会省略后面一句所讲的内容。
     被省略的内容既不会被朗读、绘制，也不会出现在有声读物中，但它会保留在项目文件中：您可以随时将其放回，🡆然后仅生成缺失的内容。
     改为用更少的其他词语来讲述这个故事，先处理[summarize the ebook](#summarize-ebook)，然后转换其摘要。
     它还包含旁白，可以选择是否由画外音朗读，一旦有声音，就会有音乐的风格（**自动**：LLM 会选择适合该书的风格）和音量。
     - **角色**：本章中的角色。每个章节中的角色都是同一个角色，地点也是如此：更正会将其在所有地方都更改。
     ✚ 添加一个字符，🗑 删除一个字符。在另一次阅读中可以再次找到它：取消勾选**在电影中**，即可永久将其排除在外。
     ⇄ 再次查找整本电子书中的字符。它会保留您已更正的字符，一旦您继续使用🡆，它就会保留所有字符（🔒）：从那时起，另一次阅读或其他章节只会添加新字符。
     您仍然可以更正它们。要再次朗读，请先点击🗑，然后点击⇄。
     将**您的角色图片**拖放到其工作表上，它在整部电影中都会有这样的外观：请参阅下方的**您的图片**。
     该工作表还包含语音：听一段语音样本，选择另一个语音，或让⇄来完成。该列表中还有您在主页上上传的声音。旁白位于角色上方。
     - **场景**：本章中的场景，⇄在列表中再次查找它们。
     场景的**地点**是场景发生的地方，就像电影的布景一样。所有具有相同地点的场景都具有相同的外观和图片：进行一次更正，或使用您自己的图片，即可更改所有场景。
     选择另一个地点，或输入一个新的地点，仅移动此场景。
     **如何演绎**是您对演员提出的要求：按您的方式来写，然后场景的⇄会从中再次生成镜头。
     场景还有自己的音乐和氛围：每个场景的文本和一个播放器。取消勾选即可获得不含该元素的场景，更正文本后点击⇄，或将您自己的文件拖放到该元素上。
     - **场景的脚本**，逐个镜头：点击镜头或其图片以进行更正。✂ 将场景或镜头剪成两段，⤒ 将其与前一个镜头拼接在一起，**在电影中** 省略镜头或将其放回。
     **说话人**是您检查对话的地方：选择某个人，或输入一个新名字，即可添加此角色。首先勾选其下方的复选框，将新名称赋予旧角色的所有台词。**—**代表无人：由画外音说出。
     电子书的文本可以是**提示**，而不是旁白：选择🎬 **提示**作为镜头的声音。然后，它的文本就是图片所显示的内容，以及它在您所选的秒数内如何移动，没有人会阅读它。
     在电子书本身中，或在界面的章节中，文本周围的`[prompt]...[/prompt]`具有相同的作用，您添加的文本周围也是如此：`[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`。
     LLM 仅将其翻译成英语。
     场景的按钮🎬适用于所有旁白，取消勾选**整个电影**中的**旁白由画外音朗读**会将其全部去掉：只听得到角色的声音。
     有声读物中也有同样的停顿，字幕中却没有。
     - **图片**位于其所属的位置：角色、地点或镜头的表格中。对于章节中的每一种风格，都会重新绘制角色和场景。
     对于一个角色或一个地点，其所出现的每个风格都有一张图片，外观和文字都相同。您自己的图片在每种风格中都保持原样。
     更正英文文本，或场景的光线，文本旁边的⇄符号会再次绘制这一格。面板顶部的🖼符号会显示本章中缺少的所有图片和声音。
     将您自己的图片拖放到显示的图片上以替换它。要保留一张已绘制的图片，无论您稍后对其进行何种修改，请将其下载并拖放回来：这样它就归您所有了。
     - 电影的**运动**是慢速变焦、说话者或每个镜头。然后，每个镜头都有自己的设置：**自动**（从足够近的距离看到某人说话，其余的镜头根据列表的说明移动或不移动）、说话、移动或仅慢速变焦，以及移动的内容（以英文显示）。
     电影制作完成后，✎ 对句子的镜头有以下两种选择：✔ 保留镜头，⇄ 重新拍摄此镜头。
     ✔ 不做更改就是另一个版本。
     - **文件**：在章节列表中，↧ 用于下载项目，🡅 用于返回，📜 用于下载整部电影的脚本以供阅读或打印，在[Fountain](https://fountain.io)中，为脚本的节目文本格式。
     - **影片**在有声读物上方播放，↧可同时播放两者。要更正一个句子，请在该句子处暂停影片，然后点击✎，再点击⇄：有声读物和影片将重新生成，只有该句子的画面会再次播放动画。
     一切都与整章内容保持一致：语音、转换时的TTS引擎设置、主页当前的所有内容及其风格。
     图片不会再次绘制。
   - **无界面模式**：同一个项目文件中有相同的工作表，`<ebook name>.story.json`
     选项`--story`需要一个带有视频的`--output_format`：`mp4`（默认）、`mov`或`webm`。
     1. 写下每句话是谁说的，然后停下来：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        在`"dialogue"`中，更正一行中的`"speaker"`：一个角色、一个新名字、用于无名之人的`"?"`，或用于叙述者的空值。添加`"locked": true`，以便在再次阅读电子书时保留。
        保留其`"chapter"`和`"spans"`，它们表示其在文本中的位置。一旦有场景，镜头中被更正的说话人也会更改其台词，反之亦然。
        然后写下汉字：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. 编辑文件：`"locked": true`保留角色原样，`"keep": false`将其省略，`"narrator": true`是叙述故事的人（无：旁白）。
        仅需要`"name"`，因此您也可以在首次运行前自行编写文件。
     3. 写下场景以及电影中有关这些场景的内容，然后就此打住。`--movie_length`是电影时长（分钟），大约是`0`，或者整本电子书都没有：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        每个场景都有其`"outline"`：`keep`、`shorten`或`leave_out`，以及其`"weight"`，没有它故事会失去什么：`main`、`useful`或`extra`。
        另一个长度会再次生成轮廓，而相同的长度则会保留您已更正的轮廓。
        无论长度如何，`"outline_locked": true`都会保留您的选择。在需要缩短的场景中，`"keep": false`会省略一个镜头。如果没有任何选择，LLM 将自行选择。
        文件中的`"movie_length"`与选项相同。
     4. 写下镜头并停在那里。已经读过的文本不会再读一遍。脚本也是为了朗读而编写的，位于项目文件旁边：`<ebook name>.fountain`。
        更正应在项目文件中进行，而不是在这里：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. 编辑场景：`"locked": true`将一个场景保持原样。镜头的文本位于其`"sentences"`中，每行一条：将某一行移动到前一个或后一个镜头，以更改其起始位置；复制一个镜头并将其行分摊，以将其分割为两个镜头。
        `"kind"`是`narration`、`speech`、`thought`或`prompt`、`"speaker"`一个角色或`"?"`代表其他人、`"spoken"`仅显示该角色所说的话，不显示旁白者的`said Alice`（留空：所有文本）。
        没有人会读`prompt`，它的文本就是图片所显示的内容，因为它的`"seconds"`（1到60，不包括文本长度的4到8）。
     6. 选择语音并停止：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. 编辑`"voices"`：`"file"`是`voices/`（`eng/child/female/DaisyStudious.wav`）的声音，是项目文件旁边的音频文件，或者是任何其他文件的路径，已像`--voice`的文件一样清理。
        空：由旁白朗读，条目名称为`""`。当角色的年龄或性别发生变化时，`"locked": true`会保留。
        `"narrate_speeches": false`省略了旁白在一段台词（`said Alice`）中说的话：其中只能听到角色的台词。
        `"narrate": false`省略了所有旁白。
     8. 先画出角色和场景（`--story_step looks`），然后画出镜头（`--story_step images`）。`--image_style`选择风格：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"`为某些章节提供了其他内容：`{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`。
        数字是场景的`"chapter"`，数值是`--image_style`、`--movie_motion`、`--movie_sound`、`--music_style`、`--music_volume`和`--ambience_volume`的数值。
        没有的东西就像电影一样。
        角色或地点在`"styled"`中有这些风格的图片。
     9. 图片位于项目文件旁边，在`<ebook name>.story_pictures/`中。每个角色、地点和镜头都有其`"picture"`：
        `"text"`是图像模型对它的解读（将场景的风格、外观、地点和`"light"`添加到镜头中），`"seed"`是另一张图片的另一个数字，`"file"`可以是您自己的图片，`"locked": true`保留其拥有的图片。
        只有经过修改的内容才会重新绘制：爱丽丝的新造型以及她出现的镜头。
        为了在此之前提供角色或地点的图片，只需提供路径即可：`"picture": "alice.jpg"`，位于项目文件旁边。
     10. 再次运行，但不使用`--story_step`，用于有声读物及其电影，或一次性用于所有步骤。仅针对有声读物，`--movie_size`为`480p`、`720p`、`1080p`或`none`；`--image_model none`则不包含图片，因此也不包含电影：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech`启动了有角色说话的镜头，`all`其他镜头也是如此。每个镜头都有其`"motion"`：
         `"mode"`是`auto`、`speaks`、`moves`或`still`，`"text"`是动作，用英语（为空：由LLM填写），`"seed"`是用于另一次尝试的另一个数字。
         使用`all`，`--motion_model ltx`会生成没有人与较大模型交谈的镜头，请参阅下文的**动作**。
         也交给`--story_step images`，以便在电影上映前阅读并校正这些文本。仅重新制作有改动的部分：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music`将音乐置于人声之下，`ambience`置于环境音之下，`all`两者兼有。交给`--story_step sounds`来撰写和制作，然后到此为止。
         每个场景都有其`"music"`和`"ambience"`：`"text"`是声音模型读取的内容（英文），`"seed"`是另一个场景的另一个数字，`"file"`可以是您自己的文件，`"on": false`，或者只是`"music": false`，将其省略。
         `"music_style"`、`"music_volume"`和`"ambience_volume"`（百分比）适用于整部电影，而`--music_style`、`--music_volume`和`--ambience_volume`、`"chapter_options"`则适用于某章节：`{"3": {"music_style": "horror", "music_volume": 60}}`：
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     界面接受相同的文件（章节列表下的🡅和↧），或包含其图片和声音的压缩文件，如果文件包含图片和声音，则会显示↧。
   - **LLM**：首次使用时下载（最小的为 2.7 GB），由 llama.cpp 在您的 GPU 上运行，或在 CPU 上缓慢运行。`--llm_model` 选择另一个，也可以是任何 `.gguf` 文件。
     在配备英特尔处理器的 Mac 上，llama.cpp 没有软件包：它会在第一次运行时进行编译，耗时 5 至 30 分钟，使用 e2v 安装的`cmake`和 macOS 的编译器（`xcode-select --install`）。
     LLM 在这些机器上运行缓慢，尤其是配备 8 GB RAM 的机器：另一台计算机可以充当其服务器，请参阅下文。
   - **您的图片**，包括人物和地点，格式为JPEG、PNG或WebP：LLM会查看每张图片并写下它所看到的内容，这些文字（而不是表格中的文字）会出现在每张包含此人物或此地点的图片的提示中。
     您可以在人物或地点的表格中更正它们。`flux2-klein`也会从图片本身提取信息：相同的面孔，相同的衣着。
     `dreamshaper-lcm`会提取您的人物照片中的面部和头发，只保留服装和地点的文字。
     一张面孔看着摄像头，距离不要太远，效果最佳。要进行识别，LLM还需要一个文件，该文件在第一次使用时下载（最小的文件为0.7 GB）。您的`.gguf`文件需要其`mmproj`文件与之相伴，您的服务器需要一个能够读取图片的模型：如果没有，系统将使用表格中的文字并告知您。
   - **您自己的 LLM 服务器**（Ollama、LM Studio、vLLM、云端 API……）：`--llm_url`，也适用于 Web 界面。电子书的文本以及您的人物和地点图片都会被发送到该服务器。
     其第一个模型已被使用，`--llm_model`选择了另一个模型。API 密钥仅在环境中存在，绝不会出现在命令行或界面中：`E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **图像模型**：`--image_model`，首次使用时下载。对于 12 GB 或以上的 GPU，`flux2-klein`（[FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)，16 GB）可保留面部、衣物和地点。
     对于较小的 GPU 或 CPU，`dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm)，5.5 GB) 更为合适。
     它会保留每个角色的面部和头发，无论是从其绘制的肖像还是从您的照片中，使用[IP-Adapter](https://huggingface.co/h94/IP-Adapter)（额外2.6 GB）：反复绘制肖像，直到您满意为止，所有镜头都会遵循此肖像。
     衣服和场景只能按照文字描述来画，从远处看两个人也是如此，如果一幅画里有三个人或更多，他们的面孔就会混淆在一起。
     保持面部表情不变，笑声或哭声会更柔和。在4核CPU上，使用它生成一张图片大约需要30秒，使用`flux2-klein`则需要1.5至4分钟：生成整部小说请使用GPU。
   - **电影**：`--movie_size`，默认为720p。在4核CPU上，其速度比持续时间快约6倍，`1080p`快一倍。一小时大约是 0.5 GB，在转换文件夹中也是这么多，这样就可以在不重新制作整个视频的情况下，只更正一句字幕。
     画作周围留下的普通边框被裁掉。图片宽度约为 1024 像素：`1080p` 是更流畅的视频，而不是更清晰的视频。短于 2 秒的场景镜头共用一张图片。
   - **动作**：`--movie_motion`，默认无。[Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers)（需下载24 GB）用于有台词的角色，[Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers)（25 GB）用于其他镜头，需要12 GB或以上的GPU和32 GB的RAM：它们使用18 GB的模型读取语音和文本，当内存不足时，模型会写入磁盘。
     在 CPU 上可以运行，但每秒电影需要大约一个小时。
     `--motion_model ltx`将这些其他镜头交给[LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers)（70 GB），这是一个大得多的模型，适用于 16 GB 或更大的 GPU：不适合它的内容会在 RAM 中等待，最多 32 GB，并在 RAM 空间不足时再次从磁盘读取。
     请先使用您的 Hugging Face 账户在其页面上接受其条件，并将`HF_TOKEN`设置为此账户的令牌。如果年收入低于 1000 万美元，其许可证是免费的。
     其片段的分辨率为1024x576，即图片的大小，时长最长为19秒。说话的角色使用Kandinsky S2V Lite，这是唯一一款能让角色嘴唇随着声音而动的工具。
     Kandinsky的片段分辨率为864x480。所有这些片段在`720p`和`1080p`中都被放大，并保留在`<ebook name>.story_pictures/`中：一个被停止的转换将从那里继续。界面的压缩文件将它们排除在外。
     对于模型来说，一段台词至少要持续4.7秒，即使只有一个字。无法完成的镜头会保持缓慢的变焦，电影绝不会为此停下来。
     照片中最好只出现一个人：如果有两个人，另一个人也可能会动嘴唇，请为此照片选择`still`或`moves`。
   - **音效**：`--movie_sound`，默认无。音乐来自插曲模型（`--interlude_model`），来自场景的情绪：同一章中具有相同情绪的场景共用同一首音乐。
     氛围来自[AudioLDM 2](https://huggingface.co/cvssp/audioldm2)（4.5 GB可供下载），来自其所在地点和时间。两者都在有人说话之前消失，之后又回来，然后将空间留给一段间奏。
     在长镜头中，音乐时不时地停顿一下。在4核CPU上，每个场景大约需要2分钟，同一个场景只渲染一次。
     只有电影中有这些内容，有声读物保持原样。它们在`<ebook name>.story_sounds/`中。无法发出的声音会被省略，电影绝不会因此而停顿。

### 详细指南及所有可用参数列表
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install**（所有操作系统）
     ```bash
     ebook2videobook --help
     ```
   - **或适用于所有操作系统**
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

注意：在gradio/gui模式下，要取消正在运行的转化，只需单击电子书上传组件中的[X]即可。
提示：如果需要更长的停顿，请添加 '[pause:3]' 表示 3 秒，以此类推。

<a id="docker"></a>
### Docker
1. **克隆仓库**：
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **构建容器**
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
4. **运行容器：**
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
- 注意：MPS 未在 Docker 中开放，因此必须使用 CPU
- 注意：已命名的音量`e2v_venvs`将TTS引擎安装在其自己的虚拟环境中（GPT-SoVITS、Zonos2、Zonos3、OmniVoice、F5-TTS、ZipVoice、Orpheus、Spark-TTS、ChatTTS、OpenVoice、MeloTTS、CSM、Kitten TTS等）。
  在多次运行容器之间保持不变，因此不会每次都重新安装。如需重置：`docker volume rm e2v_venvs`

<a id="tools"></a>
## 工具
独立工具，使用 e2v 自带的 Python 运行（`python_env`，在首次启动 e2v 时创建）。

<a id="preload-models"></a>
### 为离线安装预加载模型：`tools/preload_models.py`
将 e2v 使用的所有模型（TTS 引擎及其微调模型、语音转换、stanza、pyannote、demucs、
语音隔离器、音乐插曲、LLM、图像模型和故事板的视频模型、argos-translate软件包、tesseract数据、jieba和语音）放入一个布局整齐的文件夹中
与 `./models` 完全相同，例如 U 盘。在离线机器上，将该文件夹复制到 e2v 的 `./models`，
并将写在其旁边的 `voices` 文件夹复制到 e2v 的 `./voices`。
每个完成的任务都会记录在 `<models_dir>/.e2a_downloads.json` 中：再次运行时会跳过已完成的任务，
并在删除部分文件后重新开始被中断的任务（ctrl-c、崩溃、U 盘被拔出）。
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` 列出所有任务及其状态（已完成、已中断、待处理），不下载任何内容。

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
### 在 e2v 之外翻译电子书：`tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
将 EPUB/AZW3 文件、整个文件夹（`-r` 包含其子文件夹）或路径列表（`@list.txt`）
离线翻译为电子书，使用的是随附于以下位置的 Argos Translate calibre 插件：
`tools/translate_ebook/argostranslate-calibre-plugin.zip`。独立于有声书转换：它只输出电子书。
它需要 calibre（e2v 本身已需要），并使用 e2v 的 `python_env` 和 argos-translate 语言包运行：
e2v 已使用的语言对不会重复下载，缺失的语言对会在首次使用时下载。
插件会在首次使用时安装到 e2v 自己的 calibre 配置目录（`./run`）中，不会改动你的 calibre。
`--to fra,ara,spa` 一次翻译成多种语言，每种语言一本电子书；`--to all` 则翻译成源语言
可达的所有语言（`--from`，否则为每本书自身的语言；使用 `--no_download` 时仅限已安装的语言对）。
`--list --from eng` 列出英语可以翻译成的语言（已安装、可下载，或对于其他源语言
经由英语中转）。
calibre 的 `ebook-convert` 可读取的其他格式（PDF、DOCX、MOBI、TXT 等）会在翻译第一种语言之前
先转换为 EPUB（仅一次），再按 EPUB 翻译：当文件未标明语言时（PDF 和 TXT 常常如此）需要 `--from`。
未指定 `-o` 或 `--output_dir` 时，每个译本都会以 `<name>.<lang>.<ext>` 保存在原书旁边，
已有译本的书会被跳过（使用 `--overwrite` 重新翻译）。
`tools/` 文件夹中的启动脚本会用 `python_env` 运行 `tools/translate_ebook/translate_ebook.py`，无需激活任何环境，
可在任意文件夹中运行（相对路径以启动位置为准）：
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - 或直接使用 `python_env` 的 Python：`./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     （Windows：`python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`）。如果用其他 Python 启动，
     脚本会自动改用 `python_env` 的 Python 重新启动。
   - **Docker**：在 e2v 容器内运行，例如 `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     路径需使用容器内可见的路径。
   - **速度**：argostranslate 使用其自身的默认设置（由 CTranslate2 选择线程数和最快的计算类型，
     CPU 上为 int8），而不是 e2v 的单线程 float32。可设置 `ARGOS_INTRA_THREADS` 或 `ARGOS_COMPUTE_TYPE` 进行覆盖。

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
### 从 e2v 中总结一本电子书：`tools/summarize_ebook/summarize_ebook.py`
将长篇电子书浓缩为短篇电子书：用几句话概括整本书的内容，然后概括每章的内容。
将这本简短的电子书交给e2v来朗读，或使用[storyboard](#storyboard)制作成一段简短的视频。
它可以读取 e2v 可以读取的每种格式，而 LLM 则是故事板的一部分：首次使用时下载，下载到这台机器或您的自有服务器上，并带有`--llm_url`。
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/summarize_ebook/summarize_ebook.py '/path/to/book.epub'
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\summarize_ebook\summarize_ebook.py "C:\path\to\book.epub"
     ```
   - 摘要为`<ebook name>.summary.epub`，位于电子书旁边。`-o`为纯文本提供了另一个名称`.txt`。
   - `--sentences`是长度：默认情况下，每章最多6句，最多30句。
   - `--to fra`以与电子书不同的语言进行讲述。章节标题保持不变。
   - 对于未注明语言的 PDF、TXT、DOCX……文件，需要`--language`。
   - `--list_chapters`打印章节，`--chapters 3-14`仅打印以下章节：不含前言或索引。
   - 篇幅少于600个字母的章节、扉页或致谢辞均被省略，古腾堡计划的许可声明也未列出。
   - 中断后，同一条命令将从停止处继续执行。
   - **速度**：使用最小的 LLM，在 4 个 CPU 核心上，一本 26,000 字（12 章）的小说需要 20 分钟。GPU 的速度要快得多，较大的 LLM 出错更少：最小的 LLM 有时会搞混谁做了什么。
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
### 检查有声读物中是否存在幻觉：`tools/check_audiobook_hallucinations.py`
列出已完成的 e2v 有声读物中未读出其文本的句子：嘟囔、重复读出某个单词或短语
或被跳过、在文本之前或之后嘟囔、句子对于其文本来说过长或过短（XTTS 和其他
自回归引擎偶尔会这样做）。仅报告：有声读物未更改，由您决定要重做的内容。
它会读取每本有声读物旁边的`.vtt` e2v文字（每个句子一个提示），并使用
`facebook/mms-1b-all`（1162种语言，约4 GB，首次使用时下载到`./models/tts`中），并比较
两种文本的字母都进行了罗马化处理，因此任何文字都可以使用。限制来自书籍本身（其所有字母的中位数），
句子）、名称或晦涩的文本会使整个书籍的这些问题加剧，而幻觉则会显得尤为突出。
对于少于10个字母的句子和仍包含数字的句子，以及MMS无法识别的语言，仅进行长度检查。
发现一个包含 5 个或更多字母的缺失单词（所有 19 个 XTTS 句子在朗读时都缺少一个单词），一次短暂的时间窗口
周围的音频证实它不存在：识别器在长句的开头或结尾漏掉了一个词
它自己听到的内容。3 或 4 个字母的缺失单词大多不是：即使在音频质量良好的情况下，识别器也会漏掉短单词。
每个被标记的句子一经发现即被打印出来，所有句子在文末的表格中按其所在区块和
句子编号与 e2v 的编号方式相同（从 0 开始）。每个句子都包含其问题、其文本、实际听到的内容以及
其度量保存在`<audiobook>.hallucinations.json`中。在运行过程中，一个句子会根据其前面的句子进行判断。
它，整本书的表格：前面打印的句子可以在最后清除，表格下面的行是这么说的。这些数字来自`.vtt`（e2v为每个提示命名为`block <n> sentence <n>`）；在之前制作的一本有声读物中，
区块按其章节计数，转换中遗漏的区块将被剔除。
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - 文件夹会检查其中的每本有`.vtt`（拆分有声读物的所有部分）的有声读物。
   - 翻译书籍需要`--language`：其语言标签保留了电子书的语言。
   - **设备**：`--device`采用 e2v 的名称，`cpu`、`cuda`、`rocm`、`xpu`、`mps` 或 `jetson`（半精度
     GPU，但MPS除外）。默认情况下，它是安装 e2v 所用的设备，当该设备无法使用时，则为 CPU。
   - **速度**：7.6 分钟的音频在 4 个 CPU 核心上需要 2.3 至 5.4 分钟，对于整本书来说，GPU 是更好的选择。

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
### 将故事板的一个章节转为视频：`tools/chapter2video/chapter2video.py`（原型）
将《[storyboard](#storyboard)》的一个章节制作成电影，无需转换整本电子书，即可尝试其中的语音和画面：每个角色一个语音，每个镜头一个画面，带缓慢的缩放或平移，以及柔和的字幕。
它显示`<ebook name>.story.json`，无论是否经过校正：谁在说话，镜头以及镜头所呈现的内容都源自此处。
模型和软件包会在首次使用时下载。
   1. 每个有台词的角色都会使用在分镜（`--story_step voices`或界面）中为其选定的声音，否则将使用与其年龄和性别相符的`voices/`声音之一。对于角色所说的台词，只有“安娜说”会使用旁白的声音。e2v使用`--tts_engine`引擎朗读章节（仅尝试过XTTS），该工具不认识的选项（`--speed`、`--temperature`……）会提供给它。
   2. 镜头中包含故事板（`--story_step images`）或界面的图片。缺失的镜头以相同方式绘制，位于故事板旁边，并带有e2v的LLM（`--llm_model`、`--llm_url`）和图像模型（`--image_model`）。
   3. 它就像一本电子书的电影一样拼凑而成，每张图片都会在其拍摄开始时发生变化。

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - 一次完成：如果给它的是电子书而不是分镜，它会先让 e2v 编写分镜（会阅读整本电子书）。
   - 要更正说话者、镜头或外观，请在网页界面中或手动编辑分镜，图像模型读取的内容（`"picture"`）也是如此。
     语音位于工作文件夹（`audiobooks/videobooks/<ebook>_chapter<number>/`）中的 `voices.json`。
     `--prepare` 会写出这两项然后停止。再次运行同一命令，只会重做更正所影响的部分。
   - 更正过的图片会单独重新绘制。更正语音、说话者或句子后，整章会重新朗读。
   - 您更正过的语音或英文文本会一直保留，直到它所来自的卡片或镜头在分镜中发生变化。
   - 带有 `"keep": false` 的角色既不会被绘制，也不会分配语音。分镜中没有名字的人（`?`）由旁白朗读。
   - 短于 `--min_shot` 秒的镜头与场景中相邻的镜头共用图片。
   - **速度**：在 4 个 CPU 核心上，一个 110 个单词的章节（1 分钟的视频）用了 8 分钟生成分镜、2 到 3 分钟生成英文文本、5 分钟生成语音（XTTS），使用 `dreamshaper-lcm` 时每张图片需要 20 到 30 秒；`flux2-klein` 每张需要 1.5 到 4 分钟。
     要处理真正的章节，应使用 GPU。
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
## 克隆的声音
您可以上传任何支持的音频格式的任何语音音频，理想的持续时间约为1至5分钟。
无论录音的背景是嘈杂的还是播放的音乐， E2V都会为您清理声音。
默认情况下，背景由 demucs (htdemucs) 或[Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)移除
在 audio.cpp 上，使用`default_voice_separation_engine = 'voice_isolator'`，位于`lib/conf.py`（如果无法运行，则由 demucs 接管）。

内置克隆语音列表主要为英文。如果您需要其他语言的声音才能正式
添加到列表中，请联系我们，我们将在审核后添加它们。

<a id="fine-tuned-tts-models"></a>
## 微调TTS型号
<a id="fine-tune-your-own-tts-model"></a>
#### 微调您自己的TTS模型

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### 去噪训练数据

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### 微调TTS系列

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

对于XTTSv2自定义模型，语音参考的REF音频剪辑是必需的：

## 您自己的Ebook2Videobook定制
您可以自由修改libs/conf.py以添加或删除您想要的设置。如果您打算这样做，只需
原始conf.py的副本，因此在每次ebook2videobook更新时，您将备份修改后的conf.py并
回到原来的。您必须为models.py规划相同的流程。如果您想制作自己的自定义模型
作为官方ebook2videobook微调模型，因此请联系我们，我们会将其添加到预设列表中。

<a id="reverting-to-older-versions"></a>
## 回退到旧版本
发布版本可在此找到 -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## 共同问题：
- 未检测到我的NVIDIA/ROCm/XPU/MPS GPU ？ - > [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU速度慢（在服务器smp CPU上更好） ，而GPU几乎可以实现实时转换。
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   （虽然它没有零拍声音克隆，并且是Siri质量的声音，但在CPU上要快得多）。
- "我有依赖问题" -只需使用docker ，它完全自包含并且具有无头模式，
   在docker run命令末尾添加`--help`参数以获取更多信息。
- “我收到了截断的音频问题！" -请提出这个问题，
   我们不会说所有的语言，需要用户的建议来微调句子分割逻辑。😊
- “此 ebook2videobook 文件夹的路径太长”，或者 piper 在`Error processing file '.../phontab'`处停止？
   Piper 从`python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>读取其 espeak-ng 数据
   （Windows 上为`python_env\Lib\site-packages\piper\espeak-ng-data`），且无法打开超过 159 字节（Windows 上为 229 字节）的文件，<br>
   因此，在 Linux/MacOS 上，文件夹路径本身最多只能有 98 个字符，在 Windows 上最多只能有 179 个字符（非 ASCII 字符计为 2 至 4 个字符）。<br>
   启动脚本会在每次启动时、在安装任何内容之前进行检查，并在较长的文件夹（包括已安装的文件夹）中停止。<br>
   将文件夹移至较短的路径，其`python_env`和模型将随之移动（pip/pipx/Nix：然后将其`E2V_HOME`设置为其新路径）。

## 路线图
- 所有功能均向公众开放 ⭐
- 使用任何支持语言的人员提供的任何帮助，以帮助我们改进模型 ⭐
- [x] 在开始转换之前预览模块/章节
- [x] 按为手术文本更改转换的句子编辑
- [x] 生成音乐插曲、插曲和结尾；编辑插曲和结尾
- [x] SML标记语音、暂停、中断和更多更改的集成
- [x] -h -help不同语言的参数信息
- [x] PDF/JPG/BMP/PNG/TIFF的OCR扫描
- [x] 笔记本文件夹[Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] 使中文文本拆分不拆分单词，提高暂停时间[Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker撰写
- [x] Podman撰写
- [x] Kaggle笔记本
- [x] Google Colab笔记本
- [x] 有声书架集成
- [x] 电子书翻译选项
- [x] 输出格式选择
- [x] 多处理转换
- [x] 批量电子书文件夹转换
- [x] 设备检测
- [x] 对语音克隆上传的任何背景参考音频进行降噪
- [x] 自定义微调模型上传

#### 用户请求
- [ ] 至少为xttsv2、fairseq、vits、piper添加欧洲葡萄牙语语言模型（帮助欢迎）
- [ ] 至少为xttsv2、fairseq、vits、piper添加信德语语言模型（欢迎使用）

#### TTS引擎
- [x] DramaBox（https://github.com/dramabox-ai/dramabox)[cite: 1]）
- [x] FireRed Audio/FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] 鱼语/鱼声(https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Higgs Audio TTS（https://github.com/higgs-audio/higgs-audio)[cite: 1]）
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice/LuxTTS（https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice（https://github.com/vibevoice-community/VibeVoice)[cite: 1]）
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS（https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca（https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS（https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS（https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), CC BY-NC 4.0（仅限非商业用途）
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS（https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] 话痨（https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice/CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Index-tts/Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS（https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]）
- [x] 孔子4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] 点TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] 喜鹊TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] MOSS TTS Local/Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS/NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] 声子级(https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] 上主音（https://github.com/supertone-inc/supertonic)[cite: 1]）
- [x] Irodori TTS（https://github.com/irodori-tts/irodori-tts)[cite: 1]）
- [x] Piper（https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] 乌龟(https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] BARK (https://github.com/suno-ai/bark)[cite: 1]
- [x] 您的TTS（https://github.com/Edresson/YourTTS)[cite: 1]）
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice（https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS（https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini，基于 audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM https://github.com/SesameAILabs/csm)

#### 自述文件翻译
- [x] 阿拉伯语(ara)
- [x] 中文（zho）
- [x] 英语 (eng)
- [x] 西班牙语（西班牙）
- [x] 法语 (fra)
- [x] 德语(deu)
- [x] 意大利语 (ita)
- [x] 葡萄牙语 (por)
- [x] 波兰语 (pol)
- [x] 土耳其语(TUR)
- [x] 俄语（rus）
- [x] 荷兰语 (nld)
- [x] 捷克语（ ces ）
- [x] 日语 (jpn)
- [x] 印地语 (hin)
- [x] 孟加拉语 (ben)
- [x] 匈牙利语(HUN)
- [x] 韩语 (kor)
- [x] 越南语（ VIE ）
- [x] 瑞典语 (swe)
- [x] 波斯语(fas)
- [x] 约鲁巴语（ yor ）
- [x] 斯瓦希里语(swa)
- [x] 印尼语（印尼）
- [x] 斯洛伐克语 (slk)
- [x] 克罗地亚语(hrv)

#### 💻 操作系统兼容性
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows（不支持）
- [x] 🍎 Mac英特尔x86
- [x] 🍎 Apple 硅芯片 Mac
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## 贡献
在打开问题或拉取请求之前，请阅读[CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md) ： Python代码规范化规则，
分支和拉取请求工作流程， GUI图例和自述文件翻译，添加TTS引擎，测试。

## 想要为Beta测试捐赠硬件
我们接受任何类型的硬件来测试我们的开发，例如：
- Nvidia支持CUDA > = 11.8
- XPU英特尔卡
- 支持ROCm的ROCm AMD卡> = 5.7
- 笔记本电脑 HP Fury G10/G11 或 Dell 7780 I7 或 I9

## 信用
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) --用于文本转语音的深度学习工具包，在研究和生产中经过实战测试。
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) --快速和本地神经文本转语音引擎。
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2的ggml推理代码。
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Mini 的 ggml 推理代码。
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) --音频模型的一体化、纯C + +推理引擎，由ggml提供支持。
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Google Magenta 的音乐模型，用于 MusicGen 之外的间奏（权重 CC BY 4.0）。

<a id="special-thanks"></a>
## 特别鸣谢
对于所有财务和代码贡献者，每项贡献和建议都有助于提高E2V的质量。