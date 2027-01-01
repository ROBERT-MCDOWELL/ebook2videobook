<a id="ebook2videobook"></a>
# ebook 📚 2 audiobook (E 2 A)
> [!NOTE]
**開発初期段階です: ebook2videobookは電子書籍を映画にします。[Storyboard of the movie](#storyboard) を参照してください。**<br>
Drew Thomasson氏とコントリビューターによる [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24（Apache 2.0）を土台とし、<br>
ebook2audiobookの機能もすべてそのまま使えます（電子書籍からオーディオブックへ）。以下の大部分はその説明です。<br>
PyPIにもDocker Hubにもまだありません。このリポジトリからインストールし、Dockerイメージはローカルでビルドしてください。

電子書籍から章とメタデータ付きのオーディオブックへのCPU/GPUコンバーター<br/>
高度なTTSエンジンなどを使用。<br/>
音声クローニングと1696言語をサポート！
> [!IMPORTANT]
**このツールは、DRMフリーで合法的に取得された電子書籍でのみ使用することを目的としています。** <br>
作者は、このソフトウェアのいかなる誤用、またはそれに起因する法的結果について責任を負いません。 <br>
このツールは責任を持って、適用されるすべての法律に従って使用してください。

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Ebook 2 audiobook開発者をサポートしていただきありがとうございます！
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### ローカルで実行
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)手順
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### リモートで実行
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### グラフィカルインターフェース（GUI）
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>WebのGUI画像を見るにはクリック</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## デモ

**新しいデフォルト音声のデモ**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>その他のデモ</summary>

**ASMR音声** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**雨の日の音声**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**スカーレットの音声**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**デイヴィッド・アッテンボローの音声** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**例**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## 目次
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
## 機能
- 🔧 **対応しているTTSエンジン**：`XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **複数のファイル形式を変換**: , , , , , , , , , , , , , , , , , , , , , , `.epub` `.mobi` `.azw3` `.fb2` `.lrf` `.rb` `.snb` `.tcr` `.pdf` `.txt` `.rtf` `.doc` `.docx` `.html` `.odt` `.azw` `.tiff` `.tif` `.png` `.jpg` `.jpeg` `.bmp` `.zip`
- 💻 短いテキストを直接音声に変換する**テキストエリア**
- 🔍 画像としてのテキストページを含むファイル向けの**OCRスキャン**
- 🔊 **高品質なテキスト読み上げ**、ほぼリアルタイムからほぼ本物の音声まで
- 🗣️ 独自の音声ファイルを使用した**任意の音声クローン**
- 🌐 **1696言語をサポート** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **低リソースに優しい** — **2 GB RAM / 1 GB VRAM**（最小）で動作
- 🎵 **オーディオブックの出力形式**: mono or stereo , , , , , , , , , `aac` `flac` `mp3` `m4b` `m4a` `mp4` `mov` `ogg` `wav` `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **電子書籍の映画** (`mp4`)。オーディオブックと一緒に作られます: ゆっくり動くショットの画像、または動画モデルが声に唇を合わせて動かす映像（GPU）、声、章、字幕 ([see below](#storyboard))
- 🧠 **SMLタグ対応** — 中断、一時停止、音声切り替えなどのきめ細かな制御 () [see below](#sml-tags-available)
- 🧩 独自の学習済みモデルを使用した**任意のカスタムモデル** (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ E2Vチームによって学習された**ファインチューニング済みプリセットモデル** <br/>
     （追加のファインチューニング済みモデルが必要な場合、または公式プリセットリストにご自身のものを共有したい場合はご連絡ください） <i> </i>


<a id="hardware-requirements"></a>
##  ハードウェア要件
- RAM 2GB以上、8GB推奨。
- VRAM 1GB以上、4GB推奨。
- Windowsで実行する場合は仮想化を有効化（Dockerのみ）。
- CPU、XPU（intel、AMD、ARM）*。
- CUDA、ROCm、JETSON
- MPS（Apple Silicon CPU）

*<i> 最新のTTSエンジンはCPUで非常に遅いため、YourTTS、Tacotron2などの低品質のTTSを使用してください。</i>

<a id="supported-languages"></a>
## 対応言語
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## 対応する電子書籍形式
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **最良の結果**: 自動章検出には`.epub`または`.mobi`

<a id="output-and-process-formats"></a>
## 出力および処理形式
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- 処理形式はlib/conf.pyで変更できます

## 利用可能なSMLタグ
- `[break]` — 無音（ランダム範囲 **0.3–0.6 sec.**）
- `[pause]` — 無音（ランダム範囲 **1.0–1.6 sec.**）
- `[pause:N]` — 固定の一時停止（**N sec.**）
- `[voice:/path/to/voice/file]...[/voice]` — デフォルトの声、またはGUI/CLIで選んだ声から切り替えます。`[voice:none]...[/voice]` — モデルに声が内蔵されていれば、その声を使います
- `[prompt]...[/prompt]` — テキストは読み上げられず、映画の画像とその動きのプロンプトになります。`[prompt:N]...[/prompt]` — 同じ働きで、画面に**N秒**表示します
- `[emotion:sadness]...[/emotion]` — Zonos2およびZonos3のみ：文章の感情（喜び、悲しみ、嫌悪、恐怖、驚き、怒り、その他、中立；Zonos3では落ち着き、混乱も含む）または`[emotion:sadness=0.7,neutral=0.3]`のような感情の組み合わせ。他のエンジンでは無視されます。

**電子書籍にSMLを自動的に追加することに特化した別のリポジトリをご覧ください -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**インストールやバグの問題を投稿する前に、未解決および解決済みの課題タブを注意深く検索してください<br>
あなたの問題がまだ存在しないことを確認するためです。**

>[!NOTE]
**EPUB形式には、章、段落、序文などが何であるかを定義する標準的な構造がありません。<br>
そのため、まず音声に変換したくないテキストを手動で削除する必要があります。**


<a id="instructions"></a>
### 手順
1. **リポジトリをクローン**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **ebook2videobookをインストール／実行**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>MacOSユーザーへの注意: 不足しているプログラムをインストールするためにhomebrewがインストールされます。</i>
     
   - **Macランチャー**  
     `Mac Ebook2Videobook Launcher.command`をダブルクリック


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     または
     `ebook2videobook.cmd` をダブルクリック

     <i>Windowsユーザーへの注意: 管理者権限なしで不足しているプログラムをインストールするためにscoopがインストールされます。</i>
   
1. **Webアプリを開く**: ターミナルに表示されるURLをクリックして、Webアプリにアクセスし電子書籍を変換します。 `http://localhost:7860/`
2. **公開リンクの場合**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share`（すべてのOS、インストール後1回のみ、python_envフォルダーのPythonを使用）

> [!IMPORTANT]
**スクリプトを停止して再実行した場合、Gradio GUIインターフェースを更新する必要があります<br>
Webページが新しい接続ソケットに再接続できるようにするためです。**

<a id="pip-install"></a>
### pip / pipxでインストール
リポジトリをクローンせずに、ebook2videobookをインストールして起動する別の方法：pipが`ebook2videobook`コマンド<br>をインストールします
（すべてのOS、Python 3.8以降）。上記の起動スクリプトを含むクローンされたリポジトリは、引き続き同じように動作します。

1. このリポジトリから**コマンドをインストール**します（PyPIにはまだありません）
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   またはUVで
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   またはpipで
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **ebook2videobookをインストール/実行**します。起動スクリプトと同じオプションを使用します。
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   コマンドが見つからない場合（pipのスクリプトフォルダがPATHにない場合）：`python -m ebook2videobook`

- 初回起動時に、ebook2videobookが`~/ebook2videobook`（Windowsでは`%USERPROFILE%\ebook2videobook`）にコピーされ、そこにインストールされます<br>
  `./ebook2videobook.command`や`ebook2videobook.cmd`と同じように、起動スクリプトで起動します。
- 別のフォルダを使用するには、最初の起動前に`E2V_HOME`を設定し、次回以降もその設定を維持してください<br>
  （つまり、Linux/MacOSでは`export E2V_HOME=/data/ebook2videobook`、Windowsでは`setx E2V_HOME D:\ebook2videobook`の後に新しいターミナル）。<br>
  パスを短く保ってください。Linux/MacOSでは最大98文字、Windowsでは179文字です。[Common Issues](#common-issues)を参照してください。
- このフォルダは通常のebook2videobookフォルダです。`./ebook2videobook.command`（`./e2v.sh`）と`ebook2videobook.cmd`（`e2v.cmd`）もこのフォルダで動作します。
- そのフォルダにすでにクローンまたはダウンロードされたebook2videobookが存在する場合、そのまま起動され、pipはその内容を変更しません。
- `--ebook`、`--ebooks_dir`、`--voice`、`--voice_map`、`--custom_model`、および`--output_dir`<br>に指定された相対パス
  コマンドを入力したフォルダから読み取られます。
- venvやconda envを無効化する必要はありません。ebook2videobookは常に独自の`python_env`で実行されます。
- **Docker**：`ebook2videobook --script_mode build_docker`（オプションで`--docker_mode compose`または`--docker_mode podman`）<br>
  そのフォルダーからイメージをビルドします。そのフォルダーから出力される`docker run` / `docker compose`コマンドも実行します。<br>
  それらの`./ebooks`、`./audiobooks`...のマウントとcomposeファイルは、それに関連しています。イメージは同じオプションを使用します。<br>
  コンテナ内のパス（`/app/...`）については、[Docker](#docker)を参照してください。
- **更新**: `pipx upgrade ebook2videobook`、`uv tool upgrade ebook2videobook`、または`pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`。<br>
  次回起動時にアプリファイルが更新され、`python_env`、モデル、音声、オーディオブック、およびフォルダに追加したものがすべて保持されます。
- **アンインストール**: `pip uninstall`、`pipx uninstall`、または`uv tool uninstall`のみでは、コマンドのみが削除されます:<br>
  フォルダとその数ギガバイトのモデルは残ります。まず、コマンド自体でebook2videobookをアンインストールします。
  1. オーディオブックをフォルダの`audiobooks`サブフォルダから移動してください。フォルダ内のすべてが削除されます。
  2. `ebook2videobook --uninstall`<br>
     フォルダのアンインストーラが実行され、確認を求められた後、ショートカットとインストールされたプログラムが削除されます<br>
     （`.installed`に記載）とフォルダーの内容を削除してから、フォルダーを削除します。
  3. `ebook2videobook`自体を削除するために、最後に表示されるコマンドを実行します。これは、インストール方法によって異なります。<br>
     `pipx uninstall ebook2videobook`、`uv tool uninstall ebook2videobook`、または`pip uninstall ebook2videobook`。
  4. Dockerイメージをビルドした場合：`docker rmi ebook2videobook:<tag>`および`docker volume rm e2v_venvs`<br>
     （Podmanの場合：`podman rmi localhost/ebook2videobook:<tag>`および`podman volume rm e2v_venvs`）。

<a id="basic-usage"></a>
### 基本的な使い方
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install**（すべてのOS）
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: 電子書籍ファイルへのパス
  - **[--voice]**: 音声クローンファイルのパス（任意）
  - **[--language]**: ISO-639-3形式の言語コード（例: イタリア語はita、英語はeng、ドイツ語はdeu...）。<br>
    デフォルト言語はengで、--languageは./lib/lang.pyで設定されたデフォルト言語の場合は任意です。<br>
    2文字のISO-639-1コードも対応しています。


<a id="example-of-custom-model-zip-upload"></a>
###  カスタムモデルZipアップロードの例
  （必須のモデルファイルを含む.zipファイルである必要があります。XTTSv2の例: config.json、model.pth、vocab.json、ref.wav）
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>注意: カスタムモデルのref.wavは、常に変換に使用される音声になります</i>
     
- **<custom_model_path>**: `model_name.zip`ファイルへのパス、
      これは（ttsエンジンに応じて）すべての必須ファイルを含む必要があります<br>
      （./lib/models.pyを参照）。

<a id="storyboard"></a>
### 映画の絵コンテ
電子書籍から映画へ: LLMが電子書籍全体を読み、次のものを書きます。
   1. **セリフ**: 各セリフを誰が言うか、正確にはどの言葉か。セリフは、どの言語でも、翻訳した場合でも、電子書籍に引用符やダッシュがある箇所です。誰が言うかは [E2A-SML](https://github.com/DrewThomasson/E2A-SML) のリーダーが見つけます。
      それ以外はすべて語り（ナレーションの声）です。
      LLMはどの言語も同じように読めるわけではありません。セリフの3分の1以上で話し手が見つからないときは通知されます。名前の間違いはLLMには分からないので、いくつか確認してください。
   2. **登場人物**（1人につき1枚のシート）: 名前、役割、性別、年齢、外見、性格、声、そして語り手がいる場合は誰が物語を語るか。
      まず話す人物から始めます。一度も話さない人物は、本の中で何度も名前が出るか、2回以上登場する場合に含まれます。それ以外の人物の名前は、一覧ができたときに通知されます。画像に描かれることはありますが、シートも肖像もありません。
      年齢は本に書かれているもの、なければ本の内容から最もありそうなものです（学校に通う少年、成人した娘たちの母親など）。声と肖像は年齢に合わせて選ばれます。間違っているときはシートで修正してください。
   3. **構成**: 各シーンについて、そこで起こること、場所とその様子、時間、雰囲気、誰がいてどう演じるか。
      つまり、誰がどこにいて何をしているかです。1か所での長い会話は約4分のシーンに分けられ、映画は途切れずに次へ進みます。
      映画の長さを分で指定してください。プロデューサーが小説を扱うときのように、物語にとって最も必要のない部分は省かれ、ほかのシーンは短くなります。
      残る部分は電子書籍の言葉のままで、何も書き換えられません。デフォルトでは電子書籍全体が残ります。
   4. **脚本**: 残した各シーンのショット。誰が映るか、構図、言葉が聞こえている間に何が見えるか。1ショットは約6秒で、1つの文がそれより長い場合を除き、最長10秒です。
      テキストは声、文、段落の終わりで区切られ、LLMが区切ることはありません。誰が話すかはセリフから決まります。1ショットの話し手は多くても1人で、ショットごとに独自の音声があります。

**電子書籍の種類**によって読み方が決まります。**絵コンテ** の横の一覧、または `--ebook_type` で選びます。マニュアルに登場人物はなく、小説にたどるべき手順はありません。

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

エッセイと技術書には、誰かの言葉を引用していてもセリフがありません。それでも ✚ で登場人物を追加できます。これらの画像には読ませる文字を入れません。画像モデルは単語も数字も数式も正しく書けないためです。
種類は章ごとではなく電子書籍全体のものです。登場人物と場所はどこでも同じです。一覧は次の電子書籍のために選択を覚えています。種類を変えると電子書籍は読み直され、ロックしたものだけが残ります。エッセイや技術書ではそれまでの登場人物は映画から外れ、登場人物のある種類に戻すと復活します。
種類ができる前に作られたプロジェクトは小説として扱われ、読み直しは行われません。

次に、LLMを使わずに、話す登場人物それぞれに、年齢と性別に合った `voices/` の**声**が、本人の言葉だけに割り当てられます。`said Alice` はナレーションの声のままで、これはオーディオブックの声です。
物語を語る登場人物とナレーションの声は同一人物です。声を指定していない場合は、年齢と性別に合った声が割り当てられます。
どのTTSエンジンでも動作しますが、声をクローンするエンジンが最もよい結果になります。

続いて画像モデルが、このマシンで**画像**を描きます。まず登場人物と場所を1枚ずつ、それをもとにショットを1枚ずつ描くので、顔、服、部屋はショットが変わっても同じままで、構図が指定する近さで映ります。
画像モデルが読む文は、LLMが英語で書きます。

最後に、オーディオブックと一緒に**映画**（`<audiobook name>.movie.mp4`）がその横に作られます。言葉が読まれている間の各ショットの画像（ゆっくりしたズームまたはパン）、音声、章、字幕が入り、字幕は `<audiobook name>.movie.vtt` にもあります。
GPUは必要ありません。

12 GB以上のGPUがあれば、動画モデルで各ショットをその画像から**動かす**ことができます。話している姿が映る登場人物は、唇を声に合わせて自分の言葉を話し、語り手が続ける間は静止します (`said Alice`)。ほかのショットはLLMが書いたとおりに動きます（しぐさ、木の葉、光など）。

使い方:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     **絵コンテ** にチェックが入っている間は、動画を含む出力形式だけを選べます: `mp4`、`mov`、`webm`。
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     スタイルは、映画風、3Dアニメーション、カートゥーン、一覧のほかのもの、または英語で書いた自分の言葉です。自動: LLMが本に合うものを選びます。
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM、画像モデル、サイズはすべての章で同じです。LLMは電子書籍全体を読み、登場人物は1つのモデルが描き、映画のサイズは1つだからです。
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     長さは見積もりで、1秒に13文字、ショットの間に1秒の無音として計算します。ゆっくりした声なら映画は長くなります。
     省かれるのは文全体で、文の一部だけが省かれることはなく、代わりに何かが書かれることもありません。大事なシーンは残った内容を読んでください。小さなLLMは、後の文が触れることを省いてしまう場合があります。
     省かれたものは読まれず、描かれず、オーディオブックにも入りませんが、プロジェクトファイルには残ります。いつでも戻せます。その場合 🡆 は足りないものだけを作ります。
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ で登場人物を追加し、🗑 で削除します。読み直すとまた見つかることがあるので、完全に外すには代わりに **映画に入れる** のチェックを外してください。
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     それでも修正はできます。1人を読み直させるには、🗑 の後に ⇄ を押します。
     **登場人物の自分の画像**をシートにドロップすると、映画全体でその外見になります。下の**自分の画像**を参照してください。
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     シーンの**場所**は、映画のセットのように、そのシーンが起こるところです。同じ場所のシーンは、その様子と画像を共有します。修正や、その場所の自分の画像は、すべてのシーンを変えます。
     このシーンだけを移すには、別の場所を選ぶか、新しい場所を入力します。
     **演出** は、俳優に求めることです。自分の言葉で書いてからシーンの ⇄ を押すと、それをもとにショットが作り直されます。
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     電子書籍のテキストは、セリフの代わりに**プロンプト**にもできます。そのショットの声として 🎬 **プロンプト** を選んでください。するとそのテキストは、選んだ秒数の間、画像に何が映り、どう動くかを表すものになり、誰にも読まれません。
     電子書籍そのもの、またはインターフェースの章の中でも、テキストを `[prompt]...[/prompt]` で囲めば同じことができます。自分で追加したテキストを囲むこともできます: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`。
     LLMはそれを英語に翻訳するだけです。
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     オーディオブックにも同じ無音が入り、字幕はその部分には何もありません。
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     登場人物や場所には、登場するスタイルごとに1枚の画像があり、外見も言葉も同じです。自分で用意した画像は、どのスタイルでもそのままです。
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     映画ができると、✎ にはその文のショットの両方があります。✔ はそれを保ち、⇄ はこのショットを作り直します。
     変更せずに ✔ を押すと、別テイクになります。
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     すべては章全体を作ったときのままです。声、変換時のTTSエンジンの設定（メインページの現在の設定には関係ありません）、スタイルも同じです。
     画像は描き直されません。
   - **ヘッドレスモード**: 同じシートがプロジェクトファイル `<ebook name>.story.json` にあります
     オプション `--story` には、動画を含む `--output_format` が必要です: `mp4`（デフォルト）、`mov`、`webm`。
     1. 各セリフを誰が言うかを書き、そこで止める:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        `"dialogue"` で、セリフの `"speaker"` を修正します: 登場人物、新しい名前、名前のない人物なら `"?"`、語り手なら空にします。電子書籍を読み直しても残すには `"locked": true` を加えます。
        `"chapter"` と `"spans"` は、テキスト中の位置を示すので変更しないでください。シーンができた後は、ショットで修正した話し手がセリフにも反映され、その逆も同じです。
        次に登場人物を書く:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. ファイルを編集します: `"locked": true` は登場人物をそのまま保ち、`"keep": false` は外し、`"narrator": true` は物語を語る人物です（いなければナレーションの声）。
        必須なのは `"name"` だけなので、最初の実行の前に自分でファイルを書くこともできます。
     3. シーンと、映画がそこから何を使うかを書き、そこで止める。`--movie_length` はおよそ何分にするかで、`0` または指定なしなら電子書籍全体です:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        各シーンには `"outline"`（`keep`、`shorten`、`leave_out`）と `"weight"`（それがないと物語が何を失うか: `main`、`useful`、`extra`）があります。
        長さを変えると構成が作り直され、同じ長さなら修正したままになります。
        `"outline_locked": true` は、長さに関係なく選択を保ちます。短くするシーンでは、`"keep": false` がショットを外します。1つもなければLLMが選びます。
        ファイル内の `"movie_length"` はオプションと同じです。
     4. ショットを書き、そこで止める。すでに読んだテキストは読み直しません。脚本は、読めるようにプロジェクトファイルの横にも書き出されます: `<ebook name>.fountain`。
        修正はそこではなく、プロジェクトファイルで行います:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. シーンを編集します: `"locked": true` はシーンをそのまま保ちます。ショットのテキストは `"sentences"` にあり、1行に1つです。始まる位置を変えるには行を前後のショットへ移し、2つに分けるにはショットをコピーして行を分け合います。
        `"kind"` は `narration`、`speech`、`thought`、`prompt` のいずれか、`"speaker"` は登場人物、ほかの誰かなら `"?"`、`"spoken"` はこの登場人物が言う言葉だけで、語り手の `said Alice` は含みません（空ならテキスト全体）。
        `prompt` は誰にも読まれません。そのテキストは、`"seconds"` の間（1から60、指定がなければテキストの長さに応じて4から8）画像に映るものです。
     6. 声を選び、そこで止める:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. `"voices"` を編集します: `"file"` は `voices/` の声 (`eng/child/female/DaisyStudious.wav`)、プロジェクトファイルの横の音声ファイル、またはほかのファイルのパスで、`--voice` のものと同じようにクリーニングされます。
        空の場合: ナレーションの声、つまり名前が `""` の項目が読みます。`"locked": true` は、登場人物の年齢や性別が変わっても声を保ちます。
        `"narrate_speeches": false` は、セリフの途中でナレーションの声が言う部分 (`said Alice`) を省きます。そこでは登場人物の言葉だけが聞こえます。
        `"narrate": false` は語りをすべて省きます。
     8. 登場人物と場所 (`--story_step looks`)、次にショット (`--story_step images`) を描く。`--image_style` でスタイルを選びます:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` は、一部の章に別の設定をします: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`。
        番号はシーンの `"chapter"`、値は `--image_style`、`--movie_motion`、`--movie_sound`、`--music_style`、`--music_volume`、`--ambience_volume` と同じものです。
        そこにないものは映画全体と同じです。
        これらのスタイルでの登場人物や場所の画像は、その `"styled"` にあります。
     9. 画像はプロジェクトファイルの横の `<ebook name>.story_pictures/` にあります。登場人物、場所、ショットにはそれぞれ `"picture"` があります:
        `"text"` は画像モデルが読む内容（ショットにはスタイル、外見、場所、シーンの `"light"` が加わります）、`"seed"` は別の画像にするための別の数字、`"file"` には自分の画像を指定でき、`"locked": true` は今ある画像を保ちます。
        描き直されるのは、修正で変わるものだけです。たとえばアリスの新しい外見と、アリスが映るショットです。
        登場人物や場所の自分の画像をその前に指定するには、パスだけで十分です: `"picture": "alice.jpg"`（プロジェクトファイルの横）。
     10. オーディオブックとその映画のために、またはすべての手順を一度に行うために、`--story_step` なしでもう一度実行します。`--movie_size` は `480p`、`720p`、`1080p`、オーディオブックだけなら `none` で、`--image_model none` は画像を、したがって映画も省きます:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` は登場人物が話している姿が映るショットを動かし、`all` はほかのショットも動かします。各ショットには `"motion"` があります:
         `"mode"` は `auto`、`speaks`、`moves`、`still` のいずれか、`"text"` は何が動くかを英語で書いたもの（空ならLLMが書きます）、`"seed"` は別テイクにするための別の数字です。
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         `--story_step images` にも付けると、映画の前にこれらのテキストを読んで修正できます。作り直されるのは変わったものだけです:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` は声の下に音楽を、`ambience` は場所の音を、`all` は両方を入れます。`--story_step sounds` に付けると、それらを書いて作り、そこで止まります。
         各シーンには `"music"` と `"ambience"` があります: `"text"` は音のモデルが読む英語の文、`"seed"` は別のものにするための別の数字、`"file"` には自分のファイルを指定でき、`"on": false` または単に `"music": false` なら省かれます。
         `"music_style"`、`"music_volume"`、`"ambience_volume"`（パーセント）は映画全体のもので、`--music_style`、`--music_volume`、`--ambience_volume` も同様です。`"chapter_options"` は章に別の値を与えます: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: 初回使用時にダウンロードされ（最小のもので2.7 GB）、llama.cppによってGPUで、またはCPUで低速に実行されます。`--llm_model` で別のLLMを、任意の `.gguf` ファイルも含めて選べます。
     Intel CPUのMacにはllama.cppのパッケージがないため、初回に、e2vがインストールする `cmake` とmacOSのコンパイラ (`xcode-select --install`) を使って5から30分かけてコンパイルされます。
     こうしたマシンではLLMは遅く、特にRAMが8 GBの場合は顕著です。別のコンピューターをサーバーにできます。下を参照してください。
   - 登場人物と場所の**自分の画像**（JPEG、PNG、WebP）: LLMがそれぞれを見て、見えるものを書きます。この登場人物や場所が出るすべてのショットのプロンプトには、シートの言葉ではなく、この言葉が入ります。
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` は登場人物の画像から顔と髪を取り込み、服と場所には言葉だけを使います。
     カメラを見ている、遠すぎない1つの顔が最もよい結果になります。画像を見るには、LLMにもう1つのファイルが必要で、初回にダウンロードされます（最小のもので0.7 GB）。自分の `.gguf` ファイルにはその横に `mmproj` ファイルが、自分のサーバーには画像を読めるモデルが必要です。ない場合はシートの言葉が使われ、その旨が通知されます。
   - **自分のLLMサーバー**（Ollama、LM Studio、vLLM、クラウドAPIなど）: `--llm_url`。Webインターフェースでも使えます。電子書籍のテキストと、登場人物や場所の画像は、そのサーバーに送信されます。
     サーバーの最初のモデルが使われ、`--llm_model` で別のモデルを選べます。APIキーは環境変数だけに入れ、コマンドラインやインターフェースには決して入れないでください: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **画像モデル**: `--image_model`。初回使用時にダウンロードされます。`flux2-klein`（[FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)、16 GB）は12 GB以上のGPU向けで、顔、服、場所を保ちます。
     `dreamshaper-lcm`（[DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm)、5.5 GB）は、より小さなGPUやCPU向けの簡素なものです。
     [IP-Adapter](https://huggingface.co/h94/IP-Adapter)（さらに2.6 GB）を使い、自分が描いた肖像または用意した画像から、各登場人物の顔と髪を保ちます。気に入るまで肖像を描き直してください。すべてのショットがそれに従います。
     服と場所は書かれた外見だけに従います。遠くに映る2人や、1つのショットに3人以上いる場合も同じです。そうしないと顔が混ざってしまいます。
     顔を保つと、笑いや叫びは控えめになります。4コアのCPUでは、1枚の画像にこれを使うと約30秒、`flux2-klein` では1.5から4分かかります。小説全体にはGPUを使ってください。
   - **映画**: `--movie_size`、デフォルトは720p。4コアのCPUでは再生時間の約6倍の速さで作られ、`1080p` はその半分の速さです。1時間で約0.5 GB、さらに変換フォルダーにも同じだけ必要です。これは、全部を作り直さずに文を修正するためです。
     絵の周りに残った無地の縁は切り取られます。画像の幅は約1024ピクセルなので、`1080p` にすると映画はより滑らかになりますが、より鮮明にはなりません。シーン内の2秒より短いショットは画像を共有します。
   - **動き**: `--movie_motion`、デフォルトはなし。話す登場人物には [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers)（ダウンロード24 GB）、ほかのショットには [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers)（25 GB）。12 GB以上のGPUと32 GBのRAMが必要です。声とテキストは18 GBのモデルで読み、メモリが足りないときはディスクに移ります。
     CPUでも動作しますが、映画1秒につき約1時間かかります。
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     モデルにとってセリフは、たとえ1語でも最短4.7秒です。作れないショットはゆっくりしたズームのままになり、そのために映画が止まることはありません。
     画像に1人だけのときに最もよく話します。2人いるともう1人の唇も動くことがあるので、そのショットには `still` か `moves` を選んでください。
   - **音**: `--movie_sound`、デフォルトはなし。音楽は間奏のモデル (`--interlude_model`) が、シーンの雰囲気から作ります。同じ章で雰囲気が同じシーンは、1曲を共有します。
     環境音は [AudioLDM 2](https://huggingface.co/cvssp/audioldm2)（ダウンロード4.5 GB）が、場所と時間から作ります。どちらも誰かが話す前に小さくなり、その後で戻り、間奏には場所を譲ります。
     長いシーンでは、音楽はときどき休みます。4コアのCPUではそれぞれ約2分を見込んでください。同じものは1度だけ作られます。
     これらが入るのは映画だけで、オーディオブックはそのままです。`<ebook name>.story_sounds/` にあります。作れない音は省かれ、そのために映画が止まることはありません。

### 使用可能な全パラメータ一覧付きの詳細ガイド
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install**（すべてのOS）
     ```bash
     ebook2videobook --help
     ```
   - **またはすべてのOS共通**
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

注意: gradio/guiモードでは、実行中の変換をキャンセルするには、電子書籍アップロードコンポーネントの[X]をクリックするだけです。
ヒント: もう少し長い間を入れたい場合は、3秒の場合'[pause:3]'を追加するなど。

<a id="docker"></a>
### Docker
1. **リポジトリをクローン**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **コンテナをビルド**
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
4. **コンテナを実行:**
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
- 注意: MPSはDocker内に公開されないため、CPUを使用する必要があります
- 注：指定されたボリューム`e2v_venvs`は、TTSエンジンを独自のvenv（GPT-SoVITS、Zonos2、Zonos3、OmniVoice、F5-TTS、ZipVoice、Orpheus、Spark-TTS、ChatTTS、OpenVoice、MeloTTS、CSM、Kitten TTSなど）にインストールしたままにします。
  コンテナの実行をまたいで保持するため、毎回再インストールされることはありません。リセットするには: `docker volume rm e2v_venvs`

<a id="tools"></a>
## ツール
e2v自身のPython（`python_env`、e2vの初回起動時に作成）で実行するスタンドアロンツールです。

<a id="preload-models"></a>
### オフラインインストール用にモデルを事前ダウンロード: `tools/preload_models.py`
e2vが使用するすべてのモデル（TTSエンジンとそのファインチューン、音声変換、stanza、pyannote、demucs、
音声分離、間奏の音楽、LLM、絵コンテの画像モデルと動画モデル、argos-translateのパッケージ、tesseractのデータ、jieba、そして各種の声）を、
`./models` とまったく同じ構成の1つのフォルダ（例: USBメモリ）にダウンロードします。オフラインのマシンでは、そのフォルダをe2vの `./models` に、
その横に書き出された `voices` フォルダをe2vの `./voices` にコピーします。
完了した各ジョブは `<models_dir>/.e2a_downloads.json` に記録されます。再実行すると完了済みのものはスキップされ、
中断されたもの（ctrl-c、クラッシュ、USBメモリの抜去）は部分ファイルを削除したうえで最初からやり直されます。
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` は何もダウンロードせずに、ジョブとその状態（完了、中断、未実行）を一覧表示します。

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
### e2vの外で電子書籍を翻訳: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
EPUB/AZW3ファイル、フォルダ全体（`-r` でサブフォルダも対象）、またはパスのリスト（`@list.txt`）を、
オフラインで翻訳済みの電子書籍にします。使用するのは次の場所に同梱されたArgos Translate calibreプラグインです:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`。オーディオブック変換とは独立しており、電子書籍を書き出すだけです。
calibre（e2vですでに必要）が必要で、e2vの `python_env` とargos-translateパッケージで動作します。
e2vがすでに使用している言語ペアは再ダウンロードされず、不足しているものは初回使用時にダウンロードされます。
プラグインは初回使用時にe2v専用のcalibreプロファイル（`./run`）にインストールされ、お使いのcalibreには影響しません。
`--to fra,ara,spa` は複数の言語へ一度に翻訳し（言語ごとに1冊）、`--to all` はソース言語から
到達可能なすべての言語へ翻訳します（`--from`、指定がなければ各書籍自身の言語。`--no_download` ではインストール済みの言語ペアのみ）。
`--list --from eng` は英語から翻訳できる言語を一覧表示します（インストール済み、ダウンロード可能、または
ほかのソース言語の場合は英語経由）。
calibreの `ebook-convert` が読み込めるその他の形式（PDF、DOCX、MOBI、TXT など）は、最初の言語の前に
一度だけEPUBに変換され、EPUBとして翻訳されます。言語情報を持たない場合（PDFやTXTによくあります）は `--from` が必要です。
`-o` または `--output_dir` を指定しない場合、各翻訳は元の書籍の横に `<name>.<lang>.<ext>` として保存され、
翻訳がすでに存在する書籍はスキップされます（再翻訳するには `--overwrite`）。
`tools/` フォルダ内のランチャーは `python_env` で `tools/translate_ebook/translate_ebook.py` を実行するため、有効化は不要で、
どのフォルダからでも実行できます（相対パスは起動した場所が基準になります）:
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - または `python_env` のPythonで直接実行: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     （Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`）。ほかのPythonで起動した場合、
     スクリプトは `python_env` のPythonで自身を再起動します。
   - **Docker**: e2vコンテナ内で実行します。例: `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     パスはコンテナから見たものを指定します。
   - **速度**: argostranslateは独自のデフォルト設定で動作します（CTranslate2がスレッド数と最速の計算タイプを選択し、
     CPUではint8）。e2vの1スレッド・float32ではありません。上書きするには `ARGOS_INTRA_THREADS` または `ARGOS_COMPUTE_TYPE` を設定します。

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
### オーディオブックにハルシネーションがないか確認する：`tools/check_audiobook_hallucinations.py`
テキストが読み上げられない、完了したe2vオーディオブックの文章を一覧表示します：早口言葉、2回読み上げられる単語またはフレーズ
またはスキップされたり、テキストの前後に不明瞭な発話があったり、テキストに対して文章が長すぎたり短すぎたりする（XTTSおよびその他の
自己回帰エンジンは時折これを行います）。レポートのみ：オーディオブックは変更されません。やり直す箇所をあなたが決定します。
各オーディオブックの横に記載されている`.vtt` e2vを読み取り（文ごとに1つのキュー）、すべての文を
`facebook/mms-1b-all`（1162言語、約4 GB、初回使用時に`./models/tts`にダウンロード）をインストールし、
両方のテキストの文字がローマ字表記されているため、どの文字表記でも機能します。制限は書籍自体に由来します（すべての文字の
文章）、名前、または難しい文章は、幻覚が目立つ一方で、本全体でそれらを提起します。
10文字未満の文章や数字を含む文章は、MMSが認識できない言語と同様に、長さのチェックのみが行われます。
5文字以上の単語が1つ抜けている場合（XTTSの文章19件すべてで1単語が抜けている状態で読み上げられた場合）、短いウィンドウで1回検出されます。
周囲の音声から、その単語が存在しないことが確認できます。認識エンジンは、長い文の最初または最後に単語を落とします。
自力で聞き取った単語です。3文字または4文字の単語が欠落している場合、ほとんどの場合、それは該当しません。認識エンジンは、音声が良好な場合でも短い単語を落とすことがあります。
フラグが立てられた各文は、検出されるとすぐに印刷され、すべてが最後に表にまとめられ、ブロックと
e2vが文に付番した番号（0から）。各文には、問題、テキスト、代わりに聞こえた内容、そして
その測定値は`<audiobook>.hallucinations.json`に保存されます。実行中は、文がその前の文に基づいて評価されます。
それは、書籍全体の表です。最初に印刷された文は、最後に消去することができます。表の下の行にそのように記載されています。数字は`.vtt`から来ています（e2vは各キューに`block <n> sentence <n>`という名前を付けます）。以前に作成されたオーディオブックでは、
ブロックは章からカウントされ、変換から除外されたブロックの後はカウントされません。
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - フォルダは、`.vtt`（分割されたオーディオブックのすべてのパート）を持つすべてのオーディオブックをチェックします。
   - 翻訳された書籍には`--language`が必要です。その言語タグが電子書籍の言語を保持します。
   - **デバイス**：`--device`はe2vの名前、`cpu`、`cuda`、`rocm`、`xpu`、`mps`、または`jetson`（半精度
     GPUですが、MPS）。デフォルトでは、e2vがインストールされたもの、およびそれが使用できない場合はCPUが使用されます。
   - **速度**：7.6分の音声に、4つのCPUコアで2.3〜5.4分かかりました。書籍全体を処理するにはGPUが必要です。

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
### 絵コンテの章を動画にする: `tools/chapter2video/chapter2video.py`（試作版）
電子書籍全体を変換せずに、[storyboard](#storyboard) の1つの章の映画を作り、声と画像を試せます: 登場人物ごとに1つの声、ショットごとにゆっくりしたズームまたはパンの画像1枚、オンオフできる字幕。
修正済みかどうかにかかわらず `<ebook name>.story.json` を読みます。誰が話すか、ショット、そこに映るものはそこから取られます。
モデルとパッケージは初回使用時にダウンロードされます。
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. 電子書籍全体の映画と同じように組み立てられ、各画像はそのショットが始まるときに切り替わります。

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - 一度に行う場合: 絵コンテの代わりに電子書籍を渡すと、まずe2vに絵コンテを書かせます（電子書籍全体が読まれます）。
   - 話し手、ショット、外見を修正するには、Webインターフェースまたは手作業で絵コンテを編集します。画像モデルが読む内容 (`"picture"`) も同じです。
     声は作業フォルダー (`audiobooks/videobooks/<ebook>_chapter<number>/`) の `voices.json` にあります。
     `--prepare` は両方を書いて止まります。同じコマンドをもう一度実行すると、修正の影響を受けるものだけがやり直されます。
   - 修正した画像は、それだけが描き直されます。声、話し手、文を修正すると、章全体が読み上げ直されます。
   - 修正した声や英語のテキストは、その元になったシートやショットが絵コンテで変わるまで残ります。
   - `"keep": false` の登場人物は描かれず、声も割り当てられません。絵コンテに名前のない人物 (`?`) は、語り手が読みます。
   - `--min_shot` 秒より短いショットは、シーン内の隣のショットと画像を共有します。
   - **速度**: 4つのCPUコアで、110語の章（1分の動画）に、絵コンテで8分、英語のテキストで2から3分、声で5分（XTTS）、画像1枚につき `dreamshaper-lcm` で20から30秒かかりました。`flux2-klein` では1枚につき1.5から4分必要です。
     実際の章にはGPUをお勧めします。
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
## クローン音声
サポートされているオーディオフォーマットのいずれかで任意のボイスオーディオをアップロードできます。理想的な長さは約1〜5分です。
録音にノイズの多い背景や音楽が再生されているかどうかは関係ありません。E 2 Aが音声をクリーンアップします。
バックグラウンドは、デフォルトではdemucs（htdemucs）によって、または[Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)によって削除されます。
audio.cppで`default_voice_separation_engine = 'voice_isolator'`を`lib/conf.py`に（実行できない場合はdemucsが引き継ぎます）。

内蔵されているクローン音声リストは、主に英語です。他の言語での音声が正式に必要な場合
リストに追加されました。お問い合わせください。審査後に追加させていただきます。

<a id="fine-tuned-tts-models"></a>
## ファインチューニング済み（fine-tuned）TTSモデル
<a id="fine-tune-your-own-tts-model"></a>
#### 独自のTTSモデルを微調整する

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### 学習データのノイズ除去

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### ファインチューニング済みTTSモデルのコレクション

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

カスタムXTTSv2モデルには、音声の参照オーディオクリップが必須です:

## 独自のEbook2Videobookカスタマイズ
libs/conf.pyを自由に変更して、必要な設定を追加または削除できます。これを計画している場合は、単に
オリジナルのconf.pyのコピーを作成しておけば、ebook2videobookを更新するたびに変更したconf.pyをバックアップし、
オリジナルを元に戻すことができます。models.pyについても同じ手順を計画する必要があります。独自のカスタムモデルを
公式のファインチューニング済みebook2videobookモデルにしたい場合は、ご連絡いただければプリセットリストに追加します。

<a id="reverting-to-older-versions"></a>
## 旧バージョンに戻す
リリースはこちら -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## よくある問題:
- NVIDIA/ROCm/XPU/MPS GPUが検出されない？？ -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPUは遅い（サーバーのSMP CPUの方が良い）一方、GPUはほぼリアルタイムの変換が可能です。
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   （ただし、zero-shotの音声クローンはなく、Siri品質の音声ですが、cpuでははるかに高速です）。
- 「依存関係の問題があります」 - 単にdockerを使ってください、完全に自己完結型でheadlessモードがあります、
   詳細についてはdocker runコマンドの末尾に`--help`パラメータを追加してください。
- 「音声が途切れる問題があります！」 - これについてISSUEを作成してください、
   私たちはすべての言語を話せるわけではなく、文の分割ロジックを微調整するためにユーザーのアドバイスが必要です。😊
- 「このebook2videobookフォルダのパスが長すぎます」またはPiperが`Error processing file '.../phontab'`で停止しますか？
   Piperは、`python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>からespeak-ngデータを読み取ります
   （Windowsでは`python_env\Lib\site-packages\piper\espeak-ng-data`）で、159バイト（Windowsでは229バイト）を超えて開くことができません。<br>
   したがって、フォルダパス自体は、Linux/MacOSでは最大98文字、Windowsでは179文字でなければなりません（非ASCII文字は2～4文字とカウントされます）。<br>
   起動スクリプトは、何かをインストールする前に、毎回起動時にこれをチェックし、より長いフォルダ、つまりインストール済みのフォルダで停止します。<br>
   フォルダーをより短いパスに移動すると、その`python_env`とモデルも一緒に移動します（pip / pipx / Nix：その後、`E2V_HOME`を新しいパスに設定します）。

## ***** ロードマップ *****
- すべての機能が公開された貢献に開かれています ⭐
- モデルの改善に役立つよう、対応言語のいずれかを話す人々からのあらゆる支援 ⭐
- [x] 変換を開始する前にブロック／章をプレビュー
- [x] 外科的なテキスト変更のために変換された文ごとに編集
- [x] 音楽のイントロ、インタールーデス、エンディングを生成し、インタールーデスとエンディングを編集
- [x] 音声、一時停止、中断、その他の変更のためのSMLタグ統合
- [x] さまざまな言語での-h -helpパラメータ情報
- [x] PDF / JPG / BMP / PNG / TIFF向けのOCRスキャン
- [x] ノートブックフォルダ [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] 中国語のテキスト分割が単語を分割しないようにし、一時停止のタイミングを改善する [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker作成
- [x] ポッドマン作曲
- [x] Kaggleノートブック
- [x] Google Colabノートブック
- [x] Audiobookshelf統合
- [x] 電子書籍翻訳オプション
- [x] 出力形式の選択
- [x] マルチプロセス変換
- [x] バッチ電子書籍フォルダ変換
- [x] GPUデバイス検出
- [x] 音声クローンアップロードのバックグラウンドリファレンス音声をノイズ除去する
- [x] カスタム微調整されたモデルのアップロード

#### ユーザーリクエスト
- [ ] 少なくともxttsv2、fairseq、vits、piper向けにヨーロッパポルトガル語の言語モデルを追加（支援歓迎）
- [ ] 少なくともxttsv2、fairseq、vits、piper向けにシンド語の言語モデルを追加（支援歓迎）

#### TTSエンジン
- [x] ドラマボックス（https://github.com/dramabox-ai/dramabox)[cite: 1]）
- [x] FireRed Audio/FireRedTTS 3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] 魚の会話/魚の音声（https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] HiggsオーディオTTS（https://github.com/higgs-audio/higgs-audio)[cite: 1]）
- [x] Maya 1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice（https://github.com/k2-fsa/OmniVoice)[cite: 1]）
- [x] F 5 - TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice/LuxTTS（https://github.com/k2-fsa/ZipVoice)
- [x] Qwen 3 - TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice（https://github.com/vibevoice-community/VibeVoice)[cite: 1]）
- [x] VoxCPM 2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS（https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS（https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca（https://huggingface.co/n4ze3m/tiny-voca)
- [x] ケールTTS（https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS（https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS（https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS（https://huggingface.co/software-mansion/Reverb-TTS), BY-NC 4.0（非商用利用のみ）
- [x] Chotu-TTS（https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2（https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5（https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS（https://github.com/voxtral/voxtral-tts)[cite: 1]）
- [x] おしゃべり（https://github.com/resemble-ai/chatterbox)[cite: 1]）
- [x] CosyVoice/CosyVoice 3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Index - tts/Index TTS 2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv 2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS（https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]）
- [x] 孔子4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] ドットTTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT - SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro - TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio（https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS（https://github.com/magpie-tts/magpie-tts)[cite: 1]）
- [x] MioTTS（https://github.com/mio-tts/miotts)[cite: 1]）
- [x] Moss TTSローカル/ナノ（https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS/NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] ポケットTTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] グラディウム・フォノン（https://github.com/gradium-ai/xn-ptts)[cite: 1]）
- [x] 上音（https://github.com/supertone-inc/supertonic)[cite: 1]）
- [x] いろどりTTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] パイパー（https://github.com/rhasspy/piper)[cite: 1]）
- [x] VITS（https://github.com/jaywalnut330/vits)[cite: 1]）
- [x] Fairseq（https://github.com/facebookresearch/fairseq)[cite: 1]）
- [x] GlowTTS（https://github.com/jaywalnut330/glow-tts)[cite: 1]）
- [x] Tacotron 2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] カメ(https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2（https://github.com/Zyphra/zonos2.cpp)[cite: 1]）
- [x] Zonos3（https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]）
- [x] BARK (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS（https://github.com/Edresson/YourTTS)[cite: 1]）
- [x] Orpheus - TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice（https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS（https://github.com/2noise/ChatTTS)
- [x] Spark - TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS（https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS（KittenTTS 2）/ Kitten TTS2（audio.cpp上のKittenTTS Mini）（https://github.com/KittenML/KittenTTS)
- [x] CSM（https://github.com/SesameAILabs/csm)

#### Readmeの翻訳
- [x] アラビア語(ara)
- [x] 中国語(zho)
- [x] 英語（ ENGLISH ）
- [x] スペイン語（スパ）
- [x] フランス語(fra)
- [x] ドイツ語(DEU)
- [x] イタリア語(ita)
- [x] ポルトガル語（ポーランド）
- [x] ポーランド語(pol)
- [x] トルコ語(TUR)
- [x] ロシア語(rus)
- [x] オランダ語(nld)
- [x] チェコ語(ces)
- [x] 日本語(jpn)
- [x] ヒンディー語(HIN)
- [x] ベンガル語（ベン）
- [x] ハンガリー語(HUN)
- [x] 韓国語(kor)
- [x] ベトナム語(VIE)
- [x] スウェーデン語(スウェーデン)
- [x] ペルシャ語(fas)
- [x] ヨルバ語(yor)
- [x] スワヒリ語(swa)
- [x] インドネシア語（インド）
- [x] スロバキア語(SLK)
- [x] クロアチア語(hrv)

#### 💻 OSの互換性
- [x] 🪟 Windows x 86
- [ ] 🪟 ARM Windows（非対応）
- [x] 🍎 Mac Intel x 86
- [x] 🍎 Appleシリコン搭載Mac
- [x] Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## 貢献
イシューやプルリクエストを開く前に、[CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Pythonコード正規化ルールを読んでください。
ブランチおよびプルリクエストワークフロー、GUI凡例およびREADME翻訳、TTSエンジンの追加、テスト。

## ベータテスト用のハードウェア寄付を募集
開発のテストのために、以下のようなあらゆる種類のハードウェアを受け付けています:
- CUDAをサポートするNVIDIA >= 11.8
- XPUインテルカード
- ROCmをサポートするROCm AMDカード>= 5.7
- ノートパソコンHP Fury G10/G11またはDell 7780 I7またはI9

## クレジット
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- テキスト読み上げ用の深層学習ツールキット。研究および実稼働環境で実績あり。
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- 高速でローカルなニューラルテキスト読み上げエンジン。
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2用のggml推論コード。
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Miniのggml推論コード。
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- ggmlを搭載した、オーディオモデル用のオールインワンの純粋なC++推論エンジン。
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Google Magentaの音楽モデル。MusicGen以外の間奏に使用（重み付けCC BY 4.0）。

<a id="special-thanks"></a>
## 特別な感謝
すべての財務およびコード貢献者にとって、それぞれの貢献と提案はE 2 Aの品質を向上させるのに役立ちます。