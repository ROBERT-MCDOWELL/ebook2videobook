<a id="ebook2videobook"></a>
# 📚 Sách điện tử thành sách nói (E2V)
> [!NOTE]
**Đang ở giai đoạn phát triển ban đầu: ebook2videobook biến một ebook thành phim, xem [Storyboard of the movie](#storyboard).**<br>
Dự án bắt đầu từ [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, của Drew Thomasson và các cộng tác viên (Apache 2.0),<br>
và vẫn làm mọi thứ mà ebook2audiobook làm: từ ebook thành sách nói. Phần lớn nội dung bên dưới mô tả điều đó.<br>
Chưa có trên PyPI lẫn Docker Hub: hãy cài đặt từ kho mã này và dựng image Docker tại máy.

Bộ chuyển đổi CPU/GPU từ sách điện tử sang sách nói với các chương và siêu dữ liệu<br/>
sử dụng các engine TTS tiên tiến và nhiều hơn nữa.<br/>
Hỗ trợ nhân bản giọng nói và 1696 ngôn ngữ!
> [!IMPORTANT]
**Công cụ này chỉ dành để sử dụng với các sách điện tử không có DRM và được mua hợp pháp.** <br>
Các tác giả không chịu trách nhiệm cho bất kỳ việc lạm dụng phần mềm này hay bất kỳ hậu quả pháp lý nào phát sinh. <br>
Hãy sử dụng công cụ này một cách có trách nhiệm và tuân thủ mọi luật hiện hành.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Cảm ơn sự hỗ trợ của các nhà phát triển ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Chạy cục bộ
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)Hướng Dẫn
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Chạy từ xa
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Giao diện đồ họa (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Nhấp để xem hình ảnh của GUI web</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Bản demo

**Bản demo giọng mặc định mới**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Thêm bản demo</summary>

**Giọng ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Giọng ngày mưa**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Giọng Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Giọng David Attenborough** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Ví dụ**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Mục lục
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
## Tính năng
- 🔧 **Công cụ TTS được hỗ trợ**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Chuyển đổi nhiều định dạng tệp**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Vùng văn bản** để chuyển trực tiếp một đoạn văn bản ngắn thành âm thanh
- 🔍 **Quét OCR** cho các tệp có trang văn bản dưới dạng hình ảnh
- 🔊 **Chuyển văn bản thành giọng nói chất lượng cao**, từ gần thời gian thực đến giọng gần như thật
- 🗣️ **Nhân bản giọng nói tùy chọn** bằng tệp giọng nói của riêng bạn
- 🌐 **Hỗ trợ 1.696 ngôn ngữ** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Thân thiện với tài nguyên thấp** — chạy trên **2 GB RAM / 1 GB VRAM (tối thiểu)**
- 🎵 **Định dạng đầu ra sách nói**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Phim từ ebook** (`mp4`), được làm cùng với sách nói: hình của các cú máy chuyển động chậm, hoặc được một mô hình video làm cho chuyển động với môi khớp theo giọng (GPU), các giọng, các chương và phụ đề ([see below](#storyboard))
- 🧠 **Hỗ trợ thẻ SML** — kiểm soát chi tiết các điểm ngắt, khoảng dừng, chuyển giọng và hơn thế nữa ([see below](#sml-tags-available))
- 🧩 **Mô hình tùy chỉnh tùy chọn** bằng mô hình do bạn tự huấn luyện (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Các mô hình thiết lập sẵn đã tinh chỉnh** được huấn luyện bởi Nhóm E2V<br/>
     <i>(Liên hệ với chúng tôi nếu bạn cần thêm các mô hình đã tinh chỉnh, hoặc nếu bạn muốn chia sẻ mô hình của mình vào danh sách thiết lập sẵn chính thức)</i>


<a id="hardware-requirements"></a>
##  Yêu cầu phần cứng
- 2 GB RAM tối thiểu, 8 GB khuyến nghị.
- 1 GB VRAM tối thiểu, 4 GB khuyến nghị.
- Bật ảo hóa nếu chạy trên Windows (chỉ Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Các engine TTS hiện đại rất chậm trên CPU, vì vậy hãy dùng TTS chất lượng thấp hơn như YourTTS, Tacotron2, v.v.</i>

<a id="supported-languages"></a>
## Ngôn ngữ được hỗ trợ
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Định dạng sách điện tử được hỗ trợ
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Kết quả tốt nhất**: `.epub` hoặc `.mobi` để tự động phát hiện chương

<a id="output-and-process-formats"></a>
## Định dạng đầu ra và xử lý
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Định dạng xử lý có thể được thay đổi trong lib/conf.py

## Các thẻ SML có sẵn
- `[break]` — khoảng lặng (phạm vi ngẫu nhiên **0.3–0.6 sec.**)
- `[pause]` — khoảng lặng (phạm vi ngẫu nhiên **1.0–1.6 sec.**)
- `[pause:N]` — khoảng dừng cố định (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — đổi giọng khác với giọng mặc định hoặc giọng đã chọn trong GUI/CLI. `[voice:none]...[/voice]` — giọng có sẵn của mô hình, nếu có
- `[prompt]...[/prompt]` — đoạn văn không được đọc, nó là prompt cho một hình của phim và cho chuyển động của hình đó. `[prompt:N]...[/prompt]` — tương tự, hiện trên màn hình trong **N giây**
- `[emotion:sadness]...[/emotion]` — Chỉ áp dụng cho Zonos2 và Zonos3: cảm xúc đối với một đoạn văn (hạnh phúc, buồn bã, ghê tởm, sợ hãi, ngạc nhiên, tức giận, khác, trung lập; Zonos3 còn có thêm bình tĩnh, bối rối) hoặc một sự pha trộn như `[emotion:sadness=0.7,neutral=0.3]`; các công cụ khác bỏ qua yếu tố này

**Hãy xem repo khác của chúng tôi dành riêng cho việc thêm SML tự động vào sách điện tử của bạn -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Trước khi đăng vấn đề cài đặt hoặc lỗi, hãy tìm kiếm cẩn thận trong tab các vấn đề đang mở và đã đóng<br>
để chắc chắn rằng vấn đề của bạn chưa tồn tại.**

>[!NOTE]
**Định dạng EPUB thiếu bất kỳ cấu trúc chuẩn nào như thế nào là một chương, đoạn văn, lời nói đầu, v.v.<br>
Vì vậy, trước tiên bạn nên xóa thủ công bất kỳ văn bản nào bạn không muốn chuyển thành âm thanh.**


<a id="instructions"></a>
### Hướng dẫn
1. **Clone kho mã nguồn**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Cài đặt / Chạy ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Lưu ý cho người dùng MacOS: homebrew sẽ được cài đặt để cài các chương trình còn thiếu.</i>
     
   - **Trình khởi chạy Mac**  
     Nhấp đúp vào `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     hoặc
     Nhấp đúp vào `ebook2videobook.cmd`

     <i>Lưu ý cho người dùng Windows: scoop được cài đặt để cài các chương trình còn thiếu mà không cần quyền quản trị viên.</i>
   
1. **Mở ứng dụng Web**: Nhấp vào URL được cung cấp trong terminal để truy cập ứng dụng web và chuyển đổi sách điện tử. `http://localhost:7860/`
2. **Để có liên kết công khai**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (tất cả các hệ điều hành, chỉ cài đặt một lần và với python trong thư mục python_env của nó)

> [!IMPORTANT]
**Nếu tập lệnh bị dừng và chạy lại, bạn cần làm mới giao diện GUI Gradio của mình<br>
để trang web kết nối lại với socket kết nối mới.**

<a id="pip-install"></a>
### Cài đặt bằng pip / pipx
Một cách khác để cài đặt và khởi chạy ebook2videobook, mà không cần sao chép kho lưu trữ: pip cài đặt lệnh `ebook2videobook`<br>
(tất cả các hệ điều hành, bất kỳ phiên bản Python 3.8+ nào). Kho lưu trữ được sao chép cùng với các tập lệnh khởi chạy ở trên vẫn hoạt động theo cách tương tự.

1. **Cài đặt lệnh** từ kho mã này (chưa có trên PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   hoặc có tia UV
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   hoặc với pip
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Cài đặt / Chạy ebook2videobook**, với các tùy chọn giống như các tập lệnh khởi chạy:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Nếu không tìm thấy lệnh (thư mục tập lệnh của pip không nằm trong PATH của bạn): `python -m ebook2videobook`

- Lần khởi chạy đầu tiên sẽ sao chép ebook2videobook vào `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` trên Windows) và cài đặt ứng dụng tại đó<br>
  với tập lệnh khởi chạy của nó, giống hệt như `./ebook2videobook.command` hoặc `ebook2videobook.cmd` sẽ làm.
- Để sử dụng một thư mục khác, hãy đặt `E2V_HOME` trước lần khởi chạy đầu tiên và giữ nguyên cài đặt đó cho các lần tiếp theo<br>
  (tức là `export E2V_HOME=/data/ebook2videobook` trên Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` sau đó là một cửa sổ dòng lệnh mới trên Windows).<br>
  Giữ cho đường dẫn ngắn gọn: tối đa 98 ký tự trên Linux/MacOS, 179 ký tự trên Windows, xem [Common Issues](#common-issues).
- Thư mục đó là một thư mục ebook2videobook thông thường: `./ebook2videobook.command` (`./e2v.sh`) và `ebook2videobook.cmd` (`e2v.cmd`) cũng hoạt động trong thư mục đó.
- Nếu thư mục đó đã chứa một ebook2videobook được sao chép hoặc tải xuống, tệp đó sẽ được khởi chạy nguyên trạng và pip sẽ không bao giờ thay đổi tệp đó.
- Đường dẫn tương đối được cung cấp cho `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` và `--output_dir`<br>
  được đọc từ thư mục nơi bạn nhập lệnh.
- Bạn không cần phải hủy kích hoạt venv hoặc conda env: ebook2videobook luôn chạy trong `python_env` riêng của nó.
- **Docker**: `ebook2videobook --script_mode build_docker` (tùy chọn với `--docker_mode compose` hoặc `--docker_mode podman`)<br>
  xây dựng hình ảnh từ thư mục đó. Chạy các lệnh `docker run` / `docker compose` mà nó in ra từ thư mục đó luôn:<br>
  các điểm gắn kết `./ebooks`, `./audiobooks`... của chúng và các tệp compose có liên quan đến điểm gắn kết đó. Hình ảnh sử dụng các tùy chọn tương tự,<br>
  với các đường dẫn bên trong container (`/app/...`), xem [Docker](#docker).
- **Cập nhật**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` hoặc `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Lần khởi chạy tiếp theo sẽ cập nhật các tệp của ứng dụng và giữ lại `python_env`, các mô hình, giọng nói, sách nói và mọi nội dung bạn đã thêm vào thư mục.
- **Gỡ cài đặt**: Chỉ `pip uninstall`, `pipx uninstall` hoặc `uv tool uninstall` mới xóa lệnh:<br>
  thư mục và hàng gigabyte mô hình trong đó vẫn được giữ lại. Trước tiên, hãy gỡ cài đặt ebook2videobook bằng chính lệnh này:
  1. Di chuyển sách nói của bạn ra khỏi thư mục con `audiobooks` của thư mục: mọi nội dung trong thư mục sẽ bị xóa.
  2. `ebook2videobook --uninstall`<br>
     Nó chạy trình gỡ cài đặt của thư mục, yêu cầu bạn xác nhận rồi xóa các lối tắt, các chương trình mà nó đã cài đặt<br>
     (được liệt kê trong `.installed`) và nội dung thư mục, sau đó xóa thư mục.
  3. Chạy lệnh mà nó in ra cuối cùng để gỡ bỏ chính `ebook2videobook`, tùy thuộc vào cách bạn đã cài đặt nó:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` hoặc `pip uninstall ebook2videobook`.
  4. Nếu bạn đã dựng ảnh Docker: `docker rmi ebook2videobook:<tag>` và `docker volume rm e2v_venvs`<br>
     (với Podman: `podman rmi localhost/ebook2videobook:<tag>` và `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Cách dùng cơ bản
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **cài đặt pip / pipx** (tất cả các hệ điều hành)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Đường dẫn đến tệp sách điện tử của bạn
  - **[--voice]**: Đường dẫn tệp nhân bản giọng nói (tùy chọn)
  - **[--language]**: Mã ngôn ngữ ở ISO-639-3 (ví dụ: ita cho tiếng Ý, eng cho tiếng Anh, deu cho tiếng Đức...).<br>
    Ngôn ngữ mặc định là eng và --language là tùy chọn cho ngôn ngữ mặc định được đặt trong ./lib/lang.py.<br>
    Các mã ISO-639-1 gồm 2 chữ cái cũng được hỗ trợ.


<a id="example-of-custom-model-zip-upload"></a>
###  Ví dụ tải lên mô hình tùy chỉnh dạng Zip
  (phải là tệp .zip chứa các tệp mô hình bắt buộc. Ví dụ với XTTSv2: config.json, model.pth, vocab.json và ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Lưu ý: ref.wav của mô hình tùy chỉnh luôn là giọng được chọn cho quá trình chuyển đổi</i>
     
- **<custom_model_path>**: Đường dẫn đến tệp `model_name.zip`,
      tệp này phải chứa (tùy theo engine tts) tất cả các tệp bắt buộc<br>
      (xem ./lib/models.py).

<a id="storyboard"></a>
### Storyboard của phim
Từ ebook đến phim: một LLM đọc toàn bộ ebook và viết ra
   1. **lời thoại**: ai nói từng câu, và chính xác là những từ nào. Câu thoại nằm ở chỗ ebook có dấu ngoặc kép hoặc gạch ngang, trong mọi ngôn ngữ và cả khi đã được dịch; trình đọc của [E2A-SML](https://github.com/DrewThomasson/E2A-SML) tìm ra ai nói chúng.
      Tất cả phần còn lại là lời kể (giọng ngoài hình).
      LLM không đọc mọi ngôn ngữ tốt như nhau: bạn được báo khi nó không tìm thấy ai cho một phần ba số câu thoại trở lên. Nó không thể biết khi nào một cái tên bị sai, hãy xem qua vài câu.
   2. **các nhân vật**, mỗi người một phiếu: tên, vai trò, giới tính, tuổi, ngoại hình, tính cách, giọng nói, và ai là người kể chuyện, nếu có.
      Nó bắt đầu từ những người có lời thoại. Người không bao giờ nói vẫn có mặt nếu sách thường nhắc tên hoặc cho thấy họ hơn một lần. Tên của những người khác được báo khi danh sách đã xong: một hình vẫn có thể vẽ họ, không có phiếu lẫn chân dung.
      Tuổi là tuổi mà sách nêu, nếu không thì là tuổi hợp lý nhất theo những gì sách kể: một cậu bé đi học, mẹ của những cô con gái đã trưởng thành. Giọng và chân dung được chọn theo đó: hãy sửa trên phiếu khi nó sai.
   3. **dàn ý**: các cảnh, mỗi cảnh gồm chuyện gì xảy ra, địa điểm và nó trông ra sao, thời gian, không khí, ai có mặt và diễn như thế nào:
      mỗi người ở đâu, làm gì. Một cuộc trò chuyện dài ở một nơi được cắt thành các cảnh khoảng 4 phút, phim đi từ cảnh này sang cảnh kia không ngắt quãng.
      Hãy cho biết phim dài bao nhiêu phút: những gì câu chuyện ít cần nhất bị bỏ ra, các cảnh khác được rút ngắn, như nhà sản xuất vẫn làm với một tiểu thuyết.
      Những gì giữ lại là nguyên văn của ebook, không có gì bị viết lại. Mặc định toàn bộ ebook được giữ.
   4. **kịch bản**: các cú máy của từng cảnh được giữ: thấy ai, khuôn hình và chúng ta thấy gì trong khi nghe lời. Một cú máy dài khoảng 6 giây, tối đa 10 trừ khi chỉ một câu đã dài hơn.
      Văn bản được cắt ở nơi một giọng, một câu hoặc một đoạn kết thúc, không bao giờ do LLM cắt. Ai nói thì lấy từ lời thoại: mỗi cú máy có nhiều nhất một người nói, và có âm thanh riêng.

**Loại ebook** quyết định cách đọc nó: danh sách bên cạnh **Storyboard**, hoặc `--ebook_type`. Sách hướng dẫn không có nhân vật, tiểu thuyết không có các bước để làm theo.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Tiểu luận và ebook kỹ thuật không có câu thoại, kể cả khi trích lời ai đó. Bạn vẫn có thể thêm nhân vật bằng ✚. Hình của chúng không có gì để đọc: mô hình ảnh không viết đúng được từ, con số hay công thức nào.
Loại áp dụng cho cả ebook, không phải cho một chương: nhân vật và địa điểm ở đâu cũng như nhau. Danh sách ghi nhớ lựa chọn của bạn cho ebook tiếp theo. Với loại khác, ebook được đọc lại, chỉ những gì đã khóa được giữ; trong tiểu luận hoặc ebook kỹ thuật, các nhân vật trước đó bị để ngoài phim, họ trở lại khi chọn một loại có nhân vật.
Một dự án được tạo trước khi có các loại là tiểu thuyết, nó không được đọc lại.

Sau đó, không cần LLM, mỗi nhân vật có lời thoại nhận **một giọng** trong `voices/` đúng tuổi và giới tính, chỉ cho lời của chính họ: `said Alice` vẫn thuộc về giọng ngoài hình, tức là giọng của sách nói.
Nhân vật kể chuyện và giọng ngoài hình là cùng một người: nhân vật đó nhận một giọng đúng tuổi và giới tính nếu bạn chưa chọn giọng nào.
Mọi engine TTS đều dùng được, những engine nhân bản giọng nói cho kết quả tốt nhất.

Rồi một mô hình ảnh vẽ **các hình**, trên máy này: một hình cho mỗi nhân vật và địa điểm, và từ đó một hình cho mỗi cú máy, nên khuôn mặt, quần áo và căn phòng giữ nguyên từ cú máy này sang cú máy khác, nhìn gần đến mức nào là do khuôn hình.
LLM viết bằng tiếng Anh những gì mô hình ảnh đọc.

Cuối cùng **bộ phim** được làm cùng với sách nói, `<audiobook name>.movie.mp4` nằm bên cạnh: hình của mỗi cú máy trong khi lời của nó được đọc, với zoom hoặc lia chậm, âm thanh, các chương và phụ đề, cũng có trong `<audiobook name>.movie.vtt`.
Không cần GPU.

Với GPU 12 GB trở lên, một mô hình video có thể **làm các cú máy chuyển động**, mỗi cú máy từ hình của nó: nhân vật được thấy đang nói sẽ nói lời của mình, môi khớp theo giọng, đứng yên trong khi người kể chuyện nói tiếp (`said Alice`), còn các cú máy khác chuyển động như LLM đã viết: một cử chỉ, lá cây, ánh sáng.

Cách sử dụng:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     Khi **Storyboard** được đánh dấu, bạn chỉ có thể chọn định dạng đầu ra có video: `mp4`, `mov` hoặc `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Phong cách là điện ảnh, hoạt hình 3D, hoạt hình, bất kỳ mục nào khác trong danh sách, hoặc lời của bạn bằng tiếng Anh. Tự động: LLM chọn phong cách hợp với cuốn sách.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, mô hình ảnh và kích thước là như nhau cho tất cả: LLM đọc toàn bộ ebook, một nhân vật do một mô hình vẽ, và một bộ phim có một kích thước.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Độ dài là ước tính, 13 chữ cái mỗi giây và một giây im lặng giữa hai cú máy: giọng chậm làm phim dài hơn.
     Chỉ bỏ trọn câu, không bao giờ bỏ một phần câu, và không viết gì thay vào: hãy đọc những gì còn lại của một cảnh quan trọng, một LLM nhỏ có thể bỏ mất điều mà một câu sau nhắc tới.
     Những gì bị bỏ ra thì không được đọc, không được vẽ và không có trong sách nói, nhưng vẫn nằm trong tệp dự án: đưa trở lại bất cứ khi nào bạn muốn, khi đó 🡆 chỉ làm phần còn thiếu.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ thêm một nhân vật và 🗑 xóa một nhân vật. Lần đọc khác có thể tìm lại nhân vật đó: thay vào đó hãy bỏ đánh dấu **In the movie** để loại hẳn.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Bạn vẫn có thể sửa họ. Để một nhân vật được đọc lại, 🗑 rồi ⇄.
     Thả **hình của bạn cho một nhân vật** lên phiếu của nhân vật đó, và nhân vật có vẻ ngoài ấy trong cả bộ phim: xem **Hình của bạn** bên dưới.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **Địa điểm** của một cảnh là nơi nó diễn ra, như bối cảnh của một bộ phim. Mọi cảnh có cùng địa điểm dùng chung vẻ ngoài và hình của nó: một chỗ sửa, hoặc hình của riêng bạn cho địa điểm đó, sẽ thay đổi tất cả.
     Chọn địa điểm khác, hoặc gõ một địa điểm mới, để chỉ chuyển cảnh này.
     **How it is played** là điều bạn yêu cầu ở diễn viên: hãy viết theo cách của bạn, rồi ⇄ của cảnh sẽ làm lại các cú máy từ đó.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Một đoạn văn của ebook có thể là **prompt** thay vì câu thoại: chọn 🎬 **Prompt** làm giọng của cú máy đó. Khi ấy đoạn văn là những gì hình cho thấy, và hình chuyển động ra sao, trong số giây bạn chọn, và không ai đọc nó.
     Ngay trong ebook, hoặc trong các chương của nó trên giao diện, `[prompt]...[/prompt]` bao quanh một đoạn văn cũng có tác dụng như vậy, kể cả quanh đoạn bạn thêm vào: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM chỉ dịch nó sang tiếng Anh.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Sách nói có cùng những khoảng lặng đó, phụ đề không có gì ở đó.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Một nhân vật hay địa điểm có một hình cho mỗi phong cách mà nó xuất hiện, với cùng vẻ ngoài và cùng lời mô tả. Hình của riêng bạn giữ nguyên trong mọi phong cách.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Khi phim đã làm xong, ✎ có cả hai cho cú máy của câu đó: ✔ giữ chúng, ⇄ làm lại cú máy này.
     ✔ mà không thay đổi gì là một lần quay khác.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Mọi thứ giống như khi làm cả chương: các giọng, các thiết lập của engine TTS lúc chuyển đổi, bất kể trang chính hiện có gì, và phong cách của chương.
     Hình không được vẽ lại.
   - **Chế độ không giao diện**: cùng những phiếu ấy nằm trong một tệp dự án, `<ebook name>.story.json`
     Tùy chọn `--story` cần `--output_format` có video: `mp4` (mặc định), `mov` hoặc `webm`.
     1. Viết ra ai nói từng câu thoại rồi dừng ở đó:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Trong `"dialogue"`, sửa `"speaker"` của một câu thoại: một nhân vật, một tên mới, `"?"` cho người không có tên, hoặc để trống cho người kể chuyện. Thêm `"locked": true` để giữ câu đó khi ebook được đọc lại.
        Để nguyên `"chapter"` và `"spans"` của câu, chúng cho biết vị trí của nó trong văn bản. Khi đã có các cảnh, người nói được sửa trong một cú máy cũng làm thay đổi câu thoại, và ngược lại.
        Rồi viết các nhân vật:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Sửa tệp: `"locked": true` giữ nguyên một nhân vật, `"keep": false` loại nhân vật ra, `"narrator": true` là người kể chuyện (không có ai: giọng ngoài hình).
        Chỉ `"name"` là bắt buộc, nên bạn cũng có thể tự viết tệp này trước lần chạy đầu tiên.
     3. Viết các cảnh và những gì phim lấy từ chúng, rồi dừng ở đó. `--movie_length` là phim dài khoảng bao nhiêu phút, `0` hoặc không ghi gì là toàn bộ ebook:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Mỗi cảnh có `"outline"`: `keep`, `shorten` hoặc `leave_out`, và `"weight"`, tức những gì câu chuyện mất đi khi thiếu nó: `main`, `useful` hoặc `extra`.
        Độ dài khác sẽ làm lại dàn ý, cùng độ dài thì để nguyên như bạn đã sửa.
        `"outline_locked": true` giữ lựa chọn của bạn dù độ dài là bao nhiêu. Trong một cảnh cần rút ngắn, `"keep": false` bỏ một cú máy ra. Nếu không có cú máy nào như vậy, LLM sẽ chọn.
        `"movie_length"` trong tệp có tác dụng như tùy chọn.
     4. Viết các cú máy rồi dừng ở đó. Đoạn văn đã đọc thì không được đọc lại. Kịch bản cũng được ghi ra để đọc, bên cạnh tệp dự án: `<ebook name>.fountain`.
        Việc sửa được thực hiện trong tệp dự án, không phải ở đó:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Sửa các cảnh: `"locked": true` giữ nguyên một cảnh. Văn bản của một cú máy nằm trong `"sentences"`, mỗi dòng một câu: chuyển một dòng sang cú máy trước hoặc sau để đổi chỗ bắt đầu, sao chép một cú máy và chia các dòng của nó để cắt làm đôi.
        `"kind"` là `narration`, `speech`, `thought` hoặc `prompt`, `"speaker"` là một nhân vật hoặc `"?"` cho người khác, `"spoken"` chỉ gồm những lời nhân vật này nói, không có `said Alice` của người kể chuyện (để trống: toàn bộ văn bản).
        Không ai đọc một `prompt`, văn bản của nó là những gì hình cho thấy, trong `"seconds"` của nó (1 đến 60, nếu không có thì 4 đến 8 tùy độ dài văn bản).
     6. Chọn các giọng rồi dừng ở đó:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Sửa `"voices"`: `"file"` là một giọng trong `voices/` (`eng/child/female/DaisyStudious.wav`), một tệp âm thanh bên cạnh tệp dự án hoặc đường dẫn của bất kỳ tệp nào khác, được làm sạch như tệp của `--voice`.
        Để trống: do giọng ngoài hình đọc, tức mục có tên `""`. `"locked": true` giữ giọng khi tuổi hoặc giới tính của nhân vật thay đổi.
        `"narrate_speeches": false` bỏ những gì giọng ngoài hình nói bên trong một câu thoại (`said Alice`): ở đó chỉ nghe thấy lời của các nhân vật.
        `"narrate": false` bỏ toàn bộ lời kể.
     8. Vẽ các nhân vật và địa điểm (`--story_step looks`), rồi các cú máy (`--story_step images`). `--image_style` chọn phong cách:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` cho một số chương thứ khác: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Các con số là `"chapter"` của các cảnh, các giá trị là của `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` và `--ambience_volume`.
        Những gì không có ở đó thì theo phim.
        Hình của một nhân vật hay địa điểm trong các phong cách này nằm trong `"styled"` của nó.
     9. Các hình nằm bên cạnh tệp dự án, trong `<ebook name>.story_pictures/`. Mỗi nhân vật, địa điểm và cú máy có `"picture"`:
        `"text"` là những gì mô hình ảnh đọc từ đó (phong cách, vẻ ngoài, địa điểm và `"light"` của cảnh được thêm vào một cú máy), `"seed"` là một số khác cho một hình khác, `"file"` có thể là hình của riêng bạn, `"locked": true` giữ hình đang có.
        Chỉ những gì một chỗ sửa làm thay đổi mới được vẽ lại: vẻ ngoài mới của Alice, và các cú máy có cô ấy.
        Để đưa hình của bạn cho một nhân vật hoặc địa điểm trước đó, chỉ cần một đường dẫn: `"picture": "alice.jpg"`, bên cạnh tệp dự án.
     10. Chạy lại không có `--story_step` để làm sách nói và phim, hoặc để làm mọi bước cùng lúc. `--movie_size` là `480p`, `720p`, `1080p` hoặc `none` nếu chỉ cần sách nói, `--image_model none` bỏ các hình, và do đó bỏ cả phim:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` làm chuyển động các cú máy có nhân vật được thấy đang nói, `all` làm cả những cú máy khác. Mỗi cú máy có `"motion"`:
         `"mode"` là `auto`, `speaks`, `moves` hoặc `still`, `"text"` là cái gì chuyển động, bằng tiếng Anh (để trống: LLM viết), `"seed"` là một số khác cho một lần quay khác.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Thêm nó cả khi dùng `--story_step images`, để đọc và sửa các đoạn văn này trước khi làm phim. Chỉ những gì đã thay đổi mới được làm lại:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` đặt nhạc dưới các giọng, `ambience` đặt âm thanh của địa điểm, `all` đặt cả hai. Thêm nó khi dùng `--story_step sounds` để viết và tạo chúng, rồi dừng ở đó.
         Mỗi cảnh có `"music"` và `"ambience"`: `"text"` là những gì mô hình âm thanh đọc, bằng tiếng Anh, `"seed"` là một số khác cho một bản khác, `"file"` có thể là tệp của riêng bạn, `"on": false`, hoặc chỉ `"music": false`, thì bỏ nó ra.
         `"music_style"`, `"music_volume"` và `"ambience_volume"` (phần trăm) áp dụng cho cả bộ phim, cũng như `--music_style`, `--music_volume` và `--ambience_volume`, `"chapter_options"` cho một chương những giá trị khác: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: được tải xuống ở lần dùng đầu tiên (2,7 GB với mô hình nhỏ nhất) và chạy bằng llama.cpp trên GPU của bạn, hoặc chạy chậm trên CPU. `--llm_model` chọn mô hình khác, kể cả bất kỳ tệp `.gguf` nào.
     Trên máy Mac dùng CPU Intel, llama.cpp không có gói sẵn: nó được biên dịch ở lần đầu, từ 5 đến 30 phút, bằng `cmake` do e2v cài đặt và trình biên dịch của macOS (`xcode-select --install`).
     LLM chạy chậm trên những máy này, nhất là với 8 GB RAM: một máy tính khác có thể làm máy chủ cho nó, xem bên dưới.
   - **Hình của bạn** cho nhân vật và địa điểm, JPEG, PNG hoặc WebP: LLM xem từng hình và viết ra những gì nó thấy, và chính những lời này, không phải lời trên phiếu, nằm trong prompt của mọi cú máy có nhân vật hoặc địa điểm đó.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` lấy khuôn mặt và mái tóc từ hình của bạn cho nhân vật, còn quần áo và địa điểm thì chỉ dựa vào lời mô tả.
     Một khuôn mặt nhìn vào máy ảnh, không quá xa, cho kết quả tốt nhất. Để nhìn được, LLM cần thêm một tệp, tải xuống ở lần đầu (0,7 GB với mô hình nhỏ nhất). Tệp `.gguf` của riêng bạn cần có tệp `mmproj` bên cạnh, máy chủ của riêng bạn cần một mô hình đọc được hình: nếu không có, lời trên phiếu được dùng và bạn được báo.
   - **Máy chủ LLM của riêng bạn** (Ollama, LM Studio, vLLM, một API đám mây...): `--llm_url`, dùng được cả cho giao diện web. Văn bản của ebook, cùng hình của bạn cho nhân vật và địa điểm, được gửi đến máy chủ đó.
     Mô hình đầu tiên của máy chủ được dùng, `--llm_model` chọn mô hình khác. Khóa API chỉ được đặt trong biến môi trường, không bao giờ trên dòng lệnh hay trong giao diện: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Mô hình ảnh**: `--image_model`, được tải xuống ở lần dùng đầu tiên. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) cho GPU 12 GB trở lên giữ được khuôn mặt, quần áo và địa điểm.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) cho GPU nhỏ hơn hoặc CPU thì đơn giản hơn.
     Nó giữ khuôn mặt và mái tóc của từng nhân vật, từ chân dung nó đã vẽ hoặc từ hình của bạn, nhờ [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (thêm 2,6 GB): vẽ lại chân dung cho đến khi bạn ưng ý, mọi cú máy đều theo đó.
     Quần áo và địa điểm chỉ theo phần mô tả bằng lời, và hai người nhìn từ xa hay ba người trở lên trong một cú máy cũng vậy: khuôn mặt của họ sẽ bị lẫn vào nhau.
     Tiếng cười hay tiếng khóc trông nhẹ hơn khi giữ khuôn mặt. Trên CPU 4 nhân, một hình mất khoảng 30 giây với nó và 1,5 đến 4 phút với `flux2-klein`: hãy dùng GPU cho cả một tiểu thuyết.
   - **Phim**: `--movie_size`, mặc định 720p. Trên CPU 4 nhân, phim được làm nhanh hơn khoảng 6 lần so với độ dài của nó, `1080p` nhanh bằng một nửa. Một giờ chiếm khoảng 0,5 GB, và chừng ấy nữa trong thư mục chuyển đổi, để sửa một câu mà không phải làm lại tất cả.
     Viền trơn còn sót quanh một bức tranh được cắt bỏ. Các hình rộng khoảng 1024 điểm ảnh: `1080p` là phim mượt hơn, không phải nét hơn. Các cú máy của một cảnh ngắn hơn 2 giây dùng chung một hình.
   - **Chuyển động**: `--movie_motion`, mặc định là không. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (tải xuống 24 GB) cho các nhân vật có lời thoại, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) cho các cú máy khác, trên GPU 12 GB trở lên, và 32 GB RAM: chúng đọc giọng và văn bản bằng một mô hình 18 GB, mô hình này được chuyển ra đĩa khi thiếu bộ nhớ.
     Trên CPU vẫn chạy được nhưng mất khoảng một giờ cho mỗi giây phim.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Với mô hình, một câu thoại dài ít nhất 4,7 giây, kể cả chỉ một từ. Cú máy nào không làm được thì giữ zoom chậm, phim không bao giờ dừng vì nó.
     Nó nói tốt nhất khi có một người trong hình: với hai người, người kia cũng có thể mấp máy môi, hãy chọn `still` hoặc `moves` cho cú máy này.
   - **Âm thanh**: `--movie_sound`, mặc định là không. Nhạc do mô hình của các khúc nhạc chuyển (`--interlude_model`) tạo ra, theo không khí của cảnh: các cảnh trong một chương có cùng không khí dùng chung một bản.
     Âm thanh nền do [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) tạo ra (tải xuống 4,5 GB), theo địa điểm và thời gian. Cả hai nhỏ dần trước khi có người nói rồi trở lại sau đó, và nhường chỗ cho khúc nhạc chuyển.
     Trong một cảnh dài, thỉnh thoảng nhạc nghỉ. Trên CPU 4 nhân, tính khoảng 2 phút cho mỗi bản, bản giống nhau chỉ làm một lần.
     Chỉ phim có chúng, sách nói giữ nguyên. Chúng nằm trong `<ebook name>.story_sounds/`. Âm thanh nào không làm được thì bị bỏ qua, phim không bao giờ dừng vì nó.

### Hướng dẫn chi tiết kèm danh sách tất cả tham số có thể dùng
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **cài đặt pip / pipx** (tất cả các hệ điều hành)
     ```bash
     ebook2videobook --help
     ```
   - **Hoặc cho mọi hệ điều hành**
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

LƯU Ý: ở chế độ gradio/gui, để hủy một quá trình chuyển đổi đang chạy, chỉ cần nhấp vào [X] trên thành phần tải lên sách điện tử.
MẸO: nếu cần thêm khoảng dừng, hãy thêm '[pause:3]' cho 3 giây, v.v.

<a id="docker"></a>
### Docker
1. **Clone kho mã nguồn**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Build container**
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
4. **Chạy container:**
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
- LƯU Ý: MPS không được cung cấp trong Docker nên phải dùng CPU
- LƯU Ý: ổ đĩa `e2v_venvs` được nêu tên lưu giữ các công cụ TTS được cài đặt trong môi trường ảo riêng (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS, v.v.)
  giữa các lần chạy container, nên chúng không bị cài lại mỗi lần. Để đặt lại: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Công cụ
Các công cụ độc lập, chạy bằng Python riêng của e2v (`python_env`, được tạo khi khởi chạy e2v lần đầu).

<a id="preload-models"></a>
### Tải trước mô hình cho cài đặt ngoại tuyến: `tools/preload_models.py`
Tải xuống mọi mô hình e2v sử dụng (các engine TTS và bản tinh chỉnh của chúng, chuyển đổi giọng nói, stanza, pyannote, demucs,
bộ tách giọng nói, nhạc chuyển đoạn, LLM, mô hình ảnh và các mô hình video của storyboard, các gói argos-translate, dữ liệu tesseract, jieba và các giọng) vào một thư mục duy nhất được bố trí
giống hệt `./models`, ví dụ một USB. Trên máy ngoại tuyến, sao chép thư mục đó vào `./models` của e2v
và thư mục `voices` được ghi bên cạnh vào `./voices` của e2v.
Mỗi tác vụ hoàn tất được ghi lại trong `<models_dir>/.e2a_downloads.json`: lần chạy lại sẽ bỏ qua những gì đã xong và chạy
lại những gì bị gián đoạn (ctrl-c, sự cố, rút USB) sau khi xóa các tệp dở dang của nó.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` liệt kê các tác vụ và trạng thái của chúng (hoàn tất, bị gián đoạn, đang chờ) mà không tải xuống gì.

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
### Dịch ebook bên ngoài e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Dịch các tệp EPUB/AZW3, cả một thư mục (`-r` cho các thư mục con) hoặc một danh sách đường dẫn (`@list.txt`)
thành ebook đã dịch, ngoại tuyến, bằng plugin calibre Argos Translate đi kèm trong
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Độc lập với việc chuyển đổi sách nói: nó chỉ ghi ra ebook.
Công cụ cần calibre (e2v vốn đã yêu cầu) và chạy trên `python_env` cùng các gói argos-translate của e2v:
cặp ngôn ngữ mà e2v đã dùng sẽ không được tải lại, cặp còn thiếu sẽ được tải ở lần dùng đầu tiên.
Plugin được cài ở lần dùng đầu tiên vào hồ sơ calibre riêng của e2v (`./run`), calibre của bạn được giữ nguyên.
`--to fra,ara,spa` dịch sang nhiều ngôn ngữ cùng lúc, mỗi ngôn ngữ một ebook, và `--to all` sang mọi
ngôn ngữ mà nguồn có thể dịch tới (`--from`, nếu không thì ngôn ngữ riêng của từng cuốn sách; với `--no_download` chỉ các cặp ngôn ngữ đã cài).
`--list --from eng` liệt kê các ngôn ngữ mà tiếng Anh có thể dịch sang (đã cài, có thể tải, hoặc qua tiếng Anh đối với
nguồn khác).
Các định dạng khác mà `ebook-convert` của calibre đọc được (PDF, DOCX, MOBI, TXT, ...) được chuyển sang EPUB một lần, trước
ngôn ngữ đầu tiên, và được dịch dưới dạng EPUB: cần `--from` khi chúng không ghi ngôn ngữ, như PDF và TXT thường gặp.
Nếu không có `-o` hoặc `--output_dir`, mỗi bản dịch được lưu cạnh cuốn sách của nó dưới tên `<name>.<lang>.<ext>`,
và sách đã có bản dịch sẽ bị bỏ qua (`--overwrite` để dịch lại).
Các trình khởi chạy trong thư mục `tools/` chạy `tools/translate_ebook/translate_ebook.py` bằng `python_env`, không cần kích hoạt gì,
từ bất kỳ thư mục nào (đường dẫn tương đối được tính từ nơi khởi chạy):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Hoặc chạy trực tiếp bằng Python của `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Nếu được khởi chạy bằng Python khác,
     script sẽ tự khởi động lại bằng Python của `python_env`.
   - **Docker**: chạy bên trong container e2v, ví dụ `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     với đường dẫn nhìn từ bên trong container.
   - **Tốc độ**: argostranslate chạy với mặc định riêng của nó (CTranslate2 chọn số luồng và kiểu tính toán nhanh nhất,
     int8 trên CPU), không phải 1 luồng float32 của e2v. Đặt `ARGOS_INTRA_THREADS` hoặc `ARGOS_COMPUTE_TYPE` để ghi đè.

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
### Kiểm tra xem sách nói có bị ảo giác không: `tools/check_audiobook_hallucinations.py`
Liệt kê các câu trong một cuốn sách nói e2v đã hoàn thành mà không đọc đúng nội dung: nói lắp bắp, nói một từ hoặc một cụm từ hai lần
hoặc bị bỏ qua, lầm bầm trước hoặc sau đoạn văn, một câu quá dài hoặc quá ngắn so với đoạn văn (XTTS và các
các công cụ tự hồi quy thỉnh thoảng làm như vậy). Chỉ báo cáo: sách nói không bị thay đổi, bạn quyết định phần nào cần làm lại.
Nó đọc các ký hiệu e2v `.vtt` được viết bên cạnh mỗi cuốn sách nói (một dấu hiệu cho mỗi câu), chuyển ngữ mỗi câu bằng
`facebook/mms-1b-all` (1.162 ngôn ngữ, khoảng 4 GB, được tải xuống `./models/tts` khi sử dụng lần đầu) và so sánh
các chữ cái của cả hai văn bản, được Latinh hóa, vì vậy mọi hệ chữ viết đều hoạt động. Các giới hạn đến từ chính cuốn sách (các giá trị trung vị của tất cả
câu), tên hoặc văn bản khó hiểu sẽ làm tăng tỷ lệ này cho toàn bộ cuốn sách, trong khi hiện tượng ảo giác sẽ nổi bật.
Các câu có dưới 10 ký tự và các câu vẫn còn chứa chữ số chỉ được kiểm tra độ dài, cũng như các ngôn ngữ mà MMS không biết.
Một từ bị thiếu có từ 5 chữ cái trở lên được phát hiện (tất cả 19 câu XTTS được đọc với một từ bị thiếu), một lần trong một khoảng thời gian ngắn
của âm thanh xung quanh xác nhận rằng từ đó không có ở đó: công cụ nhận dạng bỏ qua một từ ở đầu hoặc cuối một câu dài
mà nó tự nghe được. Hầu hết các trường hợp thiếu một từ gồm 3 hoặc 4 chữ cái không phải là lỗi: công cụ nhận dạng cũng bỏ qua các từ ngắn ngay cả khi âm thanh tốt.
Mỗi câu được gắn cờ sẽ được in ra ngay khi được tìm thấy, tất cả các câu này sẽ được in lại trong một bảng ở cuối, theo khối và
số thứ tự câu theo cách e2v đánh số (từ 0). Mỗi câu với vấn đề của nó, văn bản của nó, những gì đã được nghe thấy thay vào đó và
các phép đo của nó được lưu trong `<audiobook>.hallucinations.json`. Trong khi chạy, một câu được đánh giá dựa trên các câu trước đó
nó, bảng trên toàn bộ cuốn sách: một câu được in ở đầu có thể được xóa ở cuối, dòng bên dưới bảng cho biết như vậy. Các số đến từ `.vtt` (e2v đặt tên cho mỗi dấu hiệu `block <n> sentence <n>`); trong một cuốn sách nói được thực hiện trước đó,
các khối được tính từ các chương của nó, sau khi một khối bị bỏ qua khỏi quá trình chuyển đổi.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Một thư mục kiểm tra mọi sách nói trong đó có `.vtt` (tất cả các phần của một cuốn sách nói được chia nhỏ).
   - `--language` là bắt buộc đối với sách đã dịch: thẻ ngôn ngữ của nó cho biết ngôn ngữ của sách điện tử.
   - **Thiết bị**: `--device` lấy tên của e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` hoặc `jetson` (độ chính xác nửa trên
     các GPU nhưng MPS). Theo mặc định, đó là thiết bị mà e2v đã được cài đặt cho, và cpu khi không thể sử dụng thiết bị đó.
   - **Tốc độ**: 7,6 phút âm thanh mất 2,3 đến 5,4 phút trên 4 lõi CPU, GPU là lựa chọn phù hợp để xử lý toàn bộ một cuốn sách.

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
### Biến một chương của storyboard thành video: `tools/chapter2video/chapter2video.py` (bản thử nghiệm)
Làm phim cho một chương của [storyboard](#storyboard) mà không chuyển đổi cả ebook, để thử giọng và hình trên đó: mỗi nhân vật một giọng, mỗi cú máy một hình với zoom hoặc lia chậm, phụ đề có thể tắt.
Nó đọc `<ebook name>.story.json`, đã sửa hay chưa: ai nói, các cú máy và những gì chúng cho thấy đều lấy từ đó.
Các mô hình và gói được tải xuống ở lần dùng đầu tiên.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Phim được ghép như phim của cả một ebook, mỗi hình đổi khi cú máy của nó bắt đầu.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - Làm một lượt: nếu được đưa một ebook thay vì storyboard, nó cho e2v viết storyboard trước (toàn bộ ebook được đọc).
   - Để sửa người nói, cú máy hoặc vẻ ngoài, hãy sửa storyboard trong giao diện web hoặc bằng tay, kể cả những gì mô hình ảnh đọc (`"picture"`).
     Các giọng nằm trong `voices.json`, trong thư mục làm việc (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` viết cả hai rồi dừng. Chạy lại đúng lệnh đó và chỉ những gì theo sau một chỗ sửa được làm lại.
   - Hình đã sửa được vẽ lại riêng. Khi sửa một giọng, người nói hoặc câu, cả chương được đọc lại.
   - Giọng hoặc đoạn văn tiếng Anh bạn đã sửa được giữ cho đến khi phiếu hoặc cú máy gốc của nó thay đổi trong storyboard.
   - Nhân vật có `"keep": false` thì không được vẽ cũng không có giọng. Người mà storyboard không nêu tên (`?`) do người kể chuyện đọc.
   - Các cú máy ngắn hơn `--min_shot` giây dùng chung hình với các cú máy bên cạnh trong cảnh.
   - **Tốc độ**: trên 4 nhân CPU, một chương 110 từ (video 1 phút) mất 8 phút cho storyboard, 2 đến 3 phút cho các đoạn văn tiếng Anh, 5 phút cho các giọng (XTTS) và 20 đến 30 giây mỗi hình với `dreamshaper-lcm`; `flux2-klein` cần 1,5 đến 4 phút cho mỗi hình.
     Với một chương thực sự thì nên dùng GPU.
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
## Giọng nói được nhân bản
Bạn có thể tải lên bất kỳ âm thanh giọng nói nào ở bất kỳ định dạng âm thanh nào được hỗ trợ, thời lượng lý tưởng là khoảng 1 đến 5 phút.
Không có vấn đề gì nếu bản ghi âm có nền ồn ào hoặc phát nhạc trên đó — E2V sẽ làm sạch giọng nói cho bạn.
Theo mặc định, âm nền được loại bỏ bằng demucs (htdemucs) hoặc bằng [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
trên audio.cpp với `default_voice_separation_engine = 'voice_isolator'` trong `lib/conf.py` (demucs sẽ tiếp quản nếu không thể chạy).

Danh sách giọng nói nhân bản tích hợp chủ yếu bằng tiếng Anh. Nếu bạn cần giọng nói bằng các ngôn ngữ khác để được chính thức
đã thêm vào danh sách, vui lòng liên hệ với chúng tôi và chúng tôi sẽ thêm chúng sau khi đánh giá.

<a id="fine-tuned-tts-models"></a>
## Các mô hình TTS đã tinh chỉnh (fine-tuned)
<a id="fine-tune-your-own-tts-model"></a>
#### Tinh chỉnh mô hình TTS của riêng bạn

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Khử nhiễu dữ liệu huấn luyện

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Bộ sưu tập các mô hình TTS đã tinh chỉnh

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Đối với mô hình tùy chỉnh XTTSv2, một đoạn âm thanh tham chiếu của giọng nói là bắt buộc:

## Tùy chỉnh Ebook2Videobook của riêng bạn
Bạn được tự do sửa đổi libs/conf.py để thêm hoặc bớt các cài đặt mà bạn muốn. Nếu định làm vậy, chỉ cần tạo
một bản sao của conf.py gốc để mỗi lần cập nhật ebook2videobook bạn sẽ sao lưu conf.py đã sửa đổi của mình và đặt
lại bản gốc. Bạn phải lên kế hoạch cho quy trình tương tự với models.py. Nếu bạn muốn biến mô hình tùy chỉnh của riêng mình
thành một mô hình ebook2videobook đã tinh chỉnh chính thức, vui lòng liên hệ với chúng tôi và chúng tôi sẽ thêm nó vào danh sách thiết lập sẵn.

<a id="reverting-to-older-versions"></a>
## Quay lại phiên bản cũ
Có thể tìm các bản phát hành -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Các vấn đề thường gặp:
- GPU NVIDIA/ROCm/XPU/MPS của tôi không được phát hiện?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU chậm (tốt hơn trên CPU smp máy chủ) trong khi GPU có thể chuyển đổi gần như thời gian thực.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Tuy nhiên nó không có nhân bản giọng nói zero-shot, và là giọng chất lượng Siri, nhưng nhanh hơn nhiều trên cpu).
- "Tôi gặp vấn đề về phụ thuộc" - Chỉ cần dùng docker, nó hoàn toàn độc lập và có chế độ headless,
   thêm tham số  ở cuối lệnh docker run để biết thêm thông tin. `--help`
- "Tôi gặp vấn đề âm thanh bị cắt cụt!" - VUI LÒNG TẠO MỘT ISSUE VỀ VIỆC NÀY,
   chúng tôi không nói được mọi ngôn ngữ và cần lời khuyên từ người dùng để tinh chỉnh logic chia câu.😊
- "Đường dẫn của thư mục ebook2videobook này quá dài" hoặc piper dừng lại với `Error processing file '.../phontab'`?
   Piper đọc dữ liệu espeak-ng của mình từ `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` trên Windows) và không thể mở tệp quá 159 byte (229 trên Windows),<br>
   vì vậy, chính đường dẫn thư mục phải có tối đa 98 ký tự trên Linux/MacOS, 179 ký tự trên Windows (một ký tự không phải ASCII được tính là 2 đến 4 ký tự).<br>
   Các tập lệnh khởi chạy sẽ kiểm tra điều này ở mỗi lần khởi động, trước khi cài đặt bất kỳ thứ gì, và dừng lại ở một thư mục dài hơn, cũng là một thư mục đã được cài đặt.<br>
   Di chuyển thư mục đến một đường dẫn ngắn hơn, `python_env` và các mô hình sẽ di chuyển theo (pip / pipx / Nix: sau đó đặt `E2V_HOME` thành đường dẫn mới của nó).

## ***** LỘ TRÌNH *****
- Tất cả các Tính năng đều mở cho Đóng góp công khai ⭐
- Mọi sự giúp đỡ từ những người nói bất kỳ ngôn ngữ nào được hỗ trợ để giúp chúng tôi cải thiện các mô hình ⭐
- [x] Xem trước các Khối/Chương trước khi bắt đầu chuyển đổi
- [x] Chỉnh sửa theo từng câu đã chuyển đổi để thay đổi văn bản chính xác
- [x] Tạo phần giới thiệu âm nhạc, đoạn ngắt và kết thúc; chỉnh sửa đoạn ngắt và kết thúc
- [x] Tích hợp thẻ SML cho giọng nói, khoảng dừng, điểm ngắt và nhiều thay đổi hơn
- [x] Thông tin tham số -h -help bằng các ngôn ngữ khác nhau
- [x] Quét OCR cho PDF / JPG / BMP / PNG / TIFF
- [x] Thư mục Notebooks [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Làm cho việc chia văn bản tiếng Trung không cắt từ và cải thiện thời gian dừng [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Soạn nhạc Docker
- [x] Podman compose
- [x] Sổ ghi chép Kaggle
- [x] Máy tính xách tay Google Colab
- [x] Tích hợp Audiobookshelf
- [x] Tùy chọn dịch sách điện tử
- [x] Các lựa chọn định dạng đầu ra
- [x] Chuyển đổi đa xử lý
- [x] Chuyển đổi thư mục sách điện tử theo lô
- [x] Phát hiện thiết bị GPU
- [x] Làm nhiễu bất kỳ âm thanh tham chiếu nền nào để tải lên nhân bản giọng nói
- [x] Tải lên mô hình tinh chỉnh tùy chỉnh

#### Yêu cầu người dùng
- [ ] Thêm mô hình ngôn ngữ tiếng Bồ Đào Nha châu Âu cho ít nhất xttsv2, fairseq, vits, piper (hoan nghênh sự giúp đỡ)
- [ ] Thêm mô hình ngôn ngữ tiếng Sindhi cho ít nhất xttsv2, fairseq, vits, piper (hoan nghênh sự giúp đỡ)

#### Động cơ TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] Âm thanh FireRed/ FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Âm thanh Fish-speech/ Fish (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] TTS âm thanh Higgs (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), trọng số CC BY-NC 4.0 (chỉ sử dụng phi thương mại))
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Hộp trò chuyện (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Chỉ mục-tts / Chỉ mục TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] TTS Khổng Tử4 (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Chấm TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS cục bộ / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradi Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1)
- [x] Siêu âm (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Rùa (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Vỏ cây (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini trên audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Dịch Readme
- [x] Tiếng Ả Rập (ara)
- [x] Tiếng Trung (zho)
- [x] English (ENG)
- [x] Tây Ban Nha (spa)
- [x] Tiếng Pháp (fra)
- [x] Tiếng Đức (deu)
- [x] Tiếng Ý (ita)
- [x] Tiếng Bồ Đào Nha (por)
- [x] Tiếng Ba Lan (pol)
- [x] Tiếng Thổ Nhĩ Kỳ (tur)
- [x] Tiếng Nga (rus)
- [x] Tiếng Hà Lan (nld)
- [x] Tiếng Séc (ces)
- [x] Tiếng Nhật (jpn)
- [x] Tiếng Hindi (hin)
- [x] Tiếng Bengali (ben)
- [x] Tiếng Hungary (hun)
- [x] Tiếng Hàn (kor)
- [x] Vietnamese (VIE)
- [x] Tiếng Thụy Điển (swe)
- [x] Tiếng Ba Tư (FAS)
- [x] Tiếng Yoruba (yor)
- [x] Tiếng Swahili (swa)
- [x] Tiếng Indonesia (ind)
- [x] Tiếng Slovak (slk)
- [x] Tiếng Croatia (hrv)

#### Tương thích hệ điều hành
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (Không được hỗ trợ)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Máy Mac dùng chip Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Đóng góp
Trước khi mở một vấn đề hoặc một yêu cầu kéo, hãy đọc [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): các quy tắc chuẩn hóa mã Python,
quy trình làm việc yêu cầu rẽ nhánh và kéo, chú thích GUI và bản dịch README, thêm công cụ TTS, kiểm tra.

## Cần quyên góp phần cứng cho việc thử nghiệm beta
Chúng tôi chấp nhận bất kỳ loại phần cứng nào để thử nghiệm quá trình phát triển của mình, chẳng hạn như:
- Nvidia hỗ trợ cuda >= 11.8
- Thẻ Intel XPU
- Thẻ ROCm AMD hỗ trợ ROCm >=5.7
- Máy tính xách tay HP Fury G10/G11 hoặc Dell 7780 I7 hoặc I9

## Tín dụng
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Bộ công cụ học sâu dành cho công nghệ chuyển văn bản thành giọng nói, đã được kiểm nghiệm thực tế trong nghiên cứu và sản xuất.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Công cụ chuyển văn bản thành giọng nói bằng mạng nơ-ron nhanh và cục bộ.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- mã suy luận ggml cho Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- mã suy luận ggml cho Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Một công cụ suy luận C++ thuần túy, tất cả trong một, dành cho các mô hình âm thanh, được hỗ trợ bởi ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Mô hình âm nhạc của Google Magenta, được sử dụng cho các đoạn nhạc đệm bên cạnh MusicGen (trọng số CC BY 4.0).

<a id="special-thanks"></a>
## Lời cảm ơn đặc biệt
Đối với tất cả những người đóng góp tài chính và mã, mỗi đóng góp và đề xuất giúp cải thiện chất lượng của E2V.