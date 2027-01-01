<a id="ebook2videobook"></a>
# 📚 ई-बुक से ऑडियोबुक (E2V)
> [!NOTE]
**शुरुआती विकास: ebook2videobook एक ई-बुक को फ़िल्म में बदलता है, [Storyboard of the movie](#storyboard) देखें।**<br>
इसका आधार [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24 है, जिसे Drew Thomasson और योगदानकर्ताओं ने बनाया है (Apache 2.0),<br>
और यह अब भी वह सब करता है जो ebook2audiobook करता है: ई-बुक से ऑडियोबुक। नीचे का अधिकांश भाग उसी का वर्णन है।<br>
यह अभी PyPI या Docker Hub पर नहीं है: इसे इसी रिपॉज़िटरी से इंस्टॉल करें और Docker इमेज अपनी मशीन पर बनाएँ।

अध्यायों और मेटाडेटा के साथ ई-बुक से ऑडियोबुक में बदलने वाला CPU/GPU कन्वर्टर<br/>
उन्नत TTS इंजनों आदि का उपयोग करते हुए।<br/>
वॉयस क्लोनिंग और 1696 भाषाओं का समर्थन करता है!
> [!IMPORTANT] 
**यह टूल केवल DRM-मुक्त, वैध रूप से प्राप्त ई-बुक्स के साथ उपयोग के लिए है।** <br>
लेखक इस सॉफ़्टवेयर के किसी भी दुरुपयोग या उससे उत्पन्न किसी भी कानूनी परिणाम के लिए ज़िम्मेदार नहीं हैं। <br>
इस टूल का उपयोग ज़िम्मेदारी से और सभी लागू कानूनों के अनुपालन में करें।

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Ebook2videobook डेवलपर्स का समर्थन करने के लिए धन्यवाद!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### स्थानीय रूप से चलाएँ
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge) ](#instructions)
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### दूरस्थ रूप से चलाएं
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### ग्राफ़िकल इंटरफ़ेस (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>वेब GUI की छवियां देखने के लिए क्लिक करें</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## डेमो

**नई डिफ़ॉल्ट आवाज़ का डेमो**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>और डेमो</summary>

**ASMR आवाज़** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**बरसात के दिन की आवाज़**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**स्कारलेट आवाज़**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**डेविड एटनबरो आवाज़** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**उदाहरण**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## विषय-सूची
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
## विशेषताएं
- 🔧 **समर्थित TTS इंजन**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **अनेक फ़ाइल प्रारूप परिवर्तित करें**: , , , , , , , , , , , , , , , , , , , , , , `.epub` `.mobi` `.azw3` `.fb2` `.lrf` `.rb` `.snb` `.tcr` `.pdf` `.txt` `.rtf` `.doc` `.docx` `.html` `.odt` `.azw` `.tiff` `.tif` `.png` `.jpg` `.jpeg` `.bmp` `.zip`
- 💻 छोटे पाठ को सीधे ऑडियो में बदलने के लिए **पाठ क्षेत्र**
- 🔍 छवियों के रूप में पाठ पृष्ठों वाली फ़ाइलों के लिए **OCR स्कैनिंग**
- 🔊 **उच्च गुणवत्ता वाला टेक्स्ट-टू-स्पीच**, लगभग वास्तविक समय से लेकर लगभग वास्तविक आवाज़ तक
- 🗣️ अपनी स्वयं की आवाज़ फ़ाइल का उपयोग करके **वैकल्पिक वॉयस क्लोनिंग**
- 🌐 **1696 भाषाओं को सपोर्ट करता है** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **कम संसाधन अनुकूल** — **2 GB RAM / 1 GB VRAM (न्यूनतम)** पर चलता है
- 🎵 **ऑडियोबुक आउटपुट प्रारूप**: mono or stereo , , , , , , , , , `aac` `flac` `mp3` `m4b` `m4a` `mp4` `mov` `ogg` `wav` `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **ई-बुक की फ़िल्म** (`mp4`), जो ऑडियोबुक के साथ बनती है: धीमी गति में शॉट के चित्र, या आवाज़ के साथ होंठ मिलाकर वीडियो मॉडल से चलाए गए चित्र (GPU), आवाज़ें, अध्याय और सबटाइटल ([see below](#storyboard))
- 🧠 **SML टैग समर्थित** — रुकावटों, विरामों, आवाज़ बदलने आदि पर सूक्ष्म नियंत्रण () [see below](#sml-tags-available)
- 🧩 अपने स्वयं के प्रशिक्षित मॉडल का उपयोग करके **वैकल्पिक कस्टम मॉडल** (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ E2V टीम द्वारा प्रशिक्षित **फ़ाइन-ट्यून किए गए प्रीसेट मॉडल** <br/>
     (यदि आपको अतिरिक्त फ़ाइन-ट्यून किए गए मॉडलों की आवश्यकता है, या यदि आप आधिकारिक प्रीसेट सूची में अपने मॉडल साझा करना चाहते हैं, तो हमसे संपर्क करें) <i> </i>


<a id="hardware-requirements"></a>
##  हार्डवेयर आवश्यकताएं
- RAM 2GB न्यूनतम, 8GB अनुशंसित।
- VRAM 1GB न्यूनतम, 4GB अनुशंसित।
- windows पर चलाने पर वर्चुअलाइज़ेशन सक्षम (केवल Docker)।
- CPU, XPU (intel, AMD, ARM)*।
- CUDA, ROCm, JETSON
- एमपीएस (एप्पल सिलिकॉन सीपीयू)

*<i> आधुनिक TTS इंजन CPU पर बहुत धीमे हैं, इसलिए YourTTS, Tacotron2 आदि जैसे निम्न गुणवत्ता वाले TTS का उपयोग करें।</i>

<a id="supported-languages"></a>
## समर्थित भाषाएं
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## समर्थित ई-बुक प्रारूप
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **सर्वोत्तम परिणाम**: स्वचालित अध्याय पहचान के लिए `.epub` या `.mobi`

<a id="output-and-process-formats"></a>
## आउटपुट और प्रसंस्करण प्रारूप
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- प्रसंस्करण प्रारूप को lib/conf.py में बदला जा सकता है

## उपलब्ध SML टैग
- `[break]` — मौन (यादृच्छिक सीमा **0.3–0.6 sec.**)
- `[pause]` — मौन (यादृच्छिक सीमा **1.0–1.6 sec.**)
- `[pause:N]` — निश्चित विराम (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — डिफ़ॉल्ट आवाज़ या GUI/CLI में चुनी गई आवाज़ से दूसरी आवाज़ पर जाएँ। `[voice:none]...[/voice]` — मॉडल की अपनी आवाज़, अगर हो
- `[prompt]...[/prompt]` — पाठ पढ़ा नहीं जाता, वह फ़िल्म के एक चित्र और उसकी गति का प्रॉम्प्ट है। `[prompt:N]...[/prompt]` — वही, स्क्रीन पर **N सेकंड** तक
- `[emotion:sadness]...[/emotion]` — सिर्फ़ Zonos2 और Zonos3 के लिए: किसी अंश के लिए भावना (खुशी, उदासी, घृणा, डर, हैरानी, गुस्सा, अन्य, तटस्थ; Zonos3 के लिए शांत, उलझन में भी उपलब्ध हैं) या `[emotion:sadness=0.7,neutral=0.3]` जैसा कोई मिश्रण; अन्य इंजन इसे अनदेखा करते हैं

**आपकी ई-बुक में स्वचालित रूप से SML जोड़ने के लिए समर्पित हमारे दूसरे रेपो को देखें -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT] 
**इंस्टॉलेशन या बग समस्या पोस्ट करने से पहले, खुली और बंद समस्याओं वाले टैब में सावधानी से खोजें<br>
यह सुनिश्चित करने के लिए कि आपकी समस्या पहले से मौजूद नहीं है।**

>[!NOTE]
**EPUB प्रारूप में ऐसी कोई मानक संरचना नहीं है जो परिभाषित करे कि अध्याय, अनुच्छेद, प्रस्तावना आदि क्या हैं।<br>
इसलिए आपको पहले उस सभी पाठ को मैन्युअल रूप से हटा देना चाहिए जिसे आप ऑडियो में नहीं बदलना चाहते।**


<a id="instructions"></a>
### निर्देश
1. **रिपॉज़िटरी क्लोन करें**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **ebook2videobook इंस्टॉल / चलाएं**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>MacOS उपयोगकर्ताओं के लिए ध्यान दें: गुम प्रोग्राम इंस्टॉल करने के लिए homebrew इंस्टॉल किया जाता है।</i>
     
   - **Mac लॉन्चर**  
     `Mac Ebook2Videobook Launcher.command` पर डबल क्लिक करें


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     या
     `ebook2videobook.cmd` पर डबल क्लिक करें

     <i>Windows उपयोगकर्ताओं के लिए ध्यान दें: व्यवस्थापक विशेषाधिकारों के बिना गुम प्रोग्रामों को इंस्टॉल करने के लिए scoop इंस्टॉल किया जाता है।</i>
   
1. **वेब ऐप खोलें**: वेब ऐप तक पहुंचने और ई-बुक्स को बदलने के लिए टर्मिनल में दिए गए URL पर क्लिक करें। `http://localhost:7860/`
2. **सार्वजनिक लिंक के लिए**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (सभी ऑपरेटिंग सिस्टम, केवल एक बार इंस्टॉल किया गया और अपने python_env फ़ोल्डर के पायथन के साथ)

> [!IMPORTANT] 
**यदि स्क्रिप्ट को रोककर फिर से चलाया जाता है, तो आपको अपने Gradio GUI इंटरफ़ेस को रिफ़्रेश करना होगा<br>
ताकि वेब पेज नए कनेक्शन सॉकेट से फिर से जुड़ सके।**

<a id="pip-install"></a>
### pip / pipx के साथ इंस्टॉल करें
रिपो को क्लोन किए बिना ebook2videobook को इंस्टॉल करने और लॉन्च करने का एक और तरीका: pip `ebook2videobook` कमांड<br> इंस्टॉल करता है
(सभी OS, कोई भी python 3.8+)। ऊपर दिए गए लॉन्च स्क्रिप्ट वाले क्लोन किए गए रेपो का काम करने का तरीका पहले जैसा ही बना रहता है।

1. इस रिपॉज़िटरी से **कमांड इंस्टॉल करें** (अभी PyPI पर नहीं है)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   या यूवी के साथ
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   या पिप के साथ
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **ebook2videobook इंस्टॉल करें / चलाएँ**, लॉन्च स्क्रिप्ट के समान विकल्पों के साथ:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   अगर कमांड नहीं मिला (pip का स्क्रिप्ट फ़ोल्डर आपके PATH में नहीं है): `python -m ebook2videobook`

- पहला स्टार्ट ebook2videobook को `~/ebook2videobook` (Windows पर `%USERPROFILE%\ebook2videobook`) पर कॉपी करता है और उसे वहीं इंस्टॉल करता है<br>
  अपने लॉन्च स्क्रिप्ट के साथ, बिल्कुल वैसे ही जैसे `./ebook2videobook.command` या `ebook2videobook.cmd` करते।
- कोई दूसरा फ़ोल्डर इस्तेमाल करने के लिए, पहली बार शुरू करने से पहले `E2V_HOME` सेट करें और इसे अगले बार शुरू करने के लिए भी सेट रखें<br>
  (यानी Linux/MacOS पर `export E2V_HOME=/data/ebook2videobook`, फिर Windows पर `setx E2V_HOME D:\ebook2videobook` एक नया टर्मिनल)।<br>
  इसका पथ छोटा रखें: Linux/MacOS पर ज़्यादा-से-ज़्यादा 98 कैरेक्टर, Windows पर 179 कैरेक्टर, [Common Issues](#common-issues) देखें।
- वह फ़ोल्डर एक सामान्य ebook2videobook फ़ोल्डर है: `./ebook2videobook.command` (`./e2v.sh`) और `ebook2videobook.cmd` (`e2v.cmd`) भी उसमें काम करते हैं।
- अगर उस फ़ोल्डर में पहले से ही कोई क्लोन की गई या डाउनलोड की गई ebook2videobook मौजूद है, तो उसे वैसे ही शुरू किया जाता है और pip उसे कभी नहीं बदलता।
- `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` और `--output_dir`<br> को दिए गए रिलेटिव पाथ
  उसी फ़ोल्डर से पढ़े जाते हैं, जहाँ आप कमांड टाइप करते हैं।
- आपको अपने venv या conda env को डिऐक्टिवेट करने की ज़रूरत नहीं है: ebook2videobook हमेशा अपने खुद के `python_env` में चलता है।
- **Docker**: `ebook2videobook --script_mode build_docker` (वैकल्पिक रूप से `--docker_mode compose` या `--docker_mode podman` के साथ)<br>
  उस फ़ोल्डर से इमेज बनाता है। इसके द्वारा उस फ़ोल्डर से प्रिंट किए जाने वाले `docker run` / `docker compose` कमांड भी चलाएँ:<br>
  उनके `./ebooks`, `./audiobooks`... माउंट और कंपोज़ फ़ाइलें इनसे संबंधित हैं। इमेज में वही विकल्प होते हैं,<br>
  कंटेनर के अंदर के पाथ के साथ (`/app/...`), [Docker](#docker) देखें।
- **अपडेट**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` या `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  अगली बार ऐप शुरू होने पर ऐप फ़ाइलें अपडेट हो जाएँगी और `python_env`, मॉडल, आवाज़ें, ऑडियोबुक और फ़ोल्डर में आपके द्वारा जोड़ी गई कोई भी चीज़ बनी रहेगी।
- **अनइंस्टॉल करें**: सिर्फ़ `pip uninstall`, `pipx uninstall` या `uv tool uninstall` से केवल कमांड हट जाती है:<br>
  फ़ोल्डर और उसमें मौजूद मॉडल की कई जीबी फ़ाइलें बनी रहेंगी। पहले कमांड का इस्तेमाल करके ही ebook2videobook को अनइंस्टॉल करें:
  1. अपनी ऑडियोबुक्स को फ़ोल्डर के `audiobooks` सबफ़ोल्डर से बाहर निकालें: फ़ोल्डर में मौजूद हर चीज़ डिलीट कर दी जाएगी।
  2. `ebook2videobook --uninstall`<br>
     यह फ़ोल्डर के अनइंस्टॉलर को चलाता है, जो आपसे पुष्टि करने के लिए कहता है और फिर शॉर्टकट, इसके द्वारा इंस्टॉल किए गए प्रोग्राम हटा देता है<br>
     (`.installed` में लिस्ट किया गया है) और फ़ोल्डर की सामग्री, फिर यह फ़ोल्डर को डिलीट कर देता है।
  3. वह कमांड चलाएँ, जो `ebook2videobook` को हटाने के लिए सबसे आखिर में प्रिंट होती है, यह इस बात पर निर्भर करता है कि आपने इसे कैसे इंस्टॉल किया है:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` या `pip uninstall ebook2videobook`।
  4. अगर आपने Docker इमेज बनाई हैं: `docker rmi ebook2videobook:<tag>` और `docker volume rm e2v_venvs`<br>
     (Podman के साथ: `podman rmi localhost/ebook2videobook:<tag>` और `podman volume rm e2v_venvs`)।

<a id="basic-usage"></a>
### बुनियादी उपयोग
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx इंस्टॉल करें** (सभी ऑपरेटिंग सिस्टम)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: आपकी ई-बुक फ़ाइल का पथ
  - **[--voice]**: वॉयस क्लोनिंग फ़ाइल पथ (वैकल्पिक)
  - **[--language]**: ISO-639-3 में भाषा कोड (अर्थात्: इतालवी के लिए ita, अंग्रेज़ी के लिए eng, जर्मन के लिए deu...)।<br>
    डिफ़ॉल्ट भाषा eng है और ./lib/lang.py में सेट की गई डिफ़ॉल्ट भाषा के लिए --language वैकल्पिक है।<br>
    2 अक्षर वाले ISO-639-1 कोड भी समर्थित हैं।


<a id="example-of-custom-model-zip-upload"></a>
###  कस्टम मॉडल Zip अपलोड का उदाहरण
  (यह अनिवार्य मॉडल फ़ाइलों वाली .zip फ़ाइल होनी चाहिए। XTTSv2 के लिए उदाहरण: config.json, model.pth, vocab.json और ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>ध्यान दें: आपके कस्टम मॉडल की ref.wav हमेशा रूपांतरण के लिए चुनी गई आवाज़ होती है</i>
     
- **<custom_model_path>**: `model_name.zip` फ़ाइल का पथ,
      जिसमें (tts इंजन के अनुसार) सभी अनिवार्य फ़ाइलें होनी चाहिए<br>
      (देखें ./lib/models.py)।

<a id="storyboard"></a>
### फ़िल्म का स्टोरीबोर्ड
ई-बुक से फ़िल्म तक: एक LLM पूरी ई-बुक पढ़ता है और यह लिखता है:
   1. **उसके संवाद**: हर संवाद कौन बोलता है, और ठीक-ठीक कौन से शब्द। संवाद वहाँ होते हैं जहाँ ई-बुक में उद्धरण चिह्न या डैश हों, किसी भी भाषा में और अनुवाद होने पर भी; [E2A-SML](https://github.com/DrewThomasson/E2A-SML) का रीडर पता लगाता है कि उन्हें कौन बोलता है।
      बाकी सब वर्णन है (पार्श्व स्वर)।
      LLM हर भाषा को बराबर अच्छा नहीं पढ़ता: अगर एक-तिहाई या उससे ज़्यादा संवादों के लिए उसे कोई न मिले तो आपको बताया जाता है। नाम कब गलत है, यह वह नहीं बता सकता, कुछ नाम खुद देख लें।
   2. **उसके पात्र**, हर एक की एक शीट: नाम, भूमिका, लिंग, आयु, रूप, स्वभाव, आवाज़, और कहानी कौन सुनाता है, अगर कोई हो।
      यह बोलने वालों से शुरू होता है। जो कभी नहीं बोलता, वह तब शामिल होता है जब किताब उसका नाम बार-बार लेती है या उसे एक से ज़्यादा बार दिखाती है। सूची बनने पर बाकी लोगों के नाम बता दिए जाते हैं: कोई चित्र उन्हें फिर भी दिखा सकता है, पर बिना शीट और बिना पोर्ट्रेट के।
      आयु वही है जो किताब बताती है, नहीं तो उसकी बातों से सबसे संभावित आयु: स्कूल जाने वाला लड़का, सयानी बेटियों की माँ। आवाज़ और पोर्ट्रेट उसी से चुने जाते हैं: गलत हो तो शीट पर सुधारें।
   3. **उसकी रूपरेखा**: दृश्य, और हर एक के साथ यह कि उसमें क्या होता है, जगह और वह कैसी दिखती है, समय, माहौल, वहाँ कौन है और उसका अभिनय कैसे होता है:
      कौन कहाँ है, क्या कर रहा है। एक ही जगह की लंबी बातचीत करीब 4 मिनट के दृश्यों में बाँटी जाती है, फ़िल्म बिना रुके एक से दूसरे पर जाती है।
      बताएँ कि फ़िल्म कितने मिनट की हो: कहानी को जिसकी सबसे कम ज़रूरत है वह छोड़ दिया जाता है, दूसरे दृश्य छोटे कर दिए जाते हैं, जैसे कोई निर्माता उपन्यास के साथ करता है।
      जो बचता है वह ई-बुक के ही शब्दों में रहता है, कुछ भी दोबारा नहीं लिखा जाता। डिफ़ॉल्ट रूप से पूरी ई-बुक रहती है।
   4. **उसकी पटकथा**: बचे हुए हर दृश्य के शॉट: कौन दिखता है, फ़्रेमिंग और शब्द सुनाई देते समय हम क्या देखते हैं। एक शॉट करीब 6 सेकंड का होता है, ज़्यादा से ज़्यादा 10 का, जब तक कि कोई एक वाक्य उससे लंबा न हो।
      पाठ वहीं काटा जाता है जहाँ कोई आवाज़, वाक्य या अनुच्छेद खत्म होता है, LLM उसे कभी नहीं काटता। कौन बोलता है, यह संवादों से आता है: हर शॉट में ज़्यादा से ज़्यादा एक बोलने वाला होता है, और उसका अपना ऑडियो।

**ई-बुक का प्रकार** बताता है कि उसे कैसे पढ़ा जाए: **स्टोरीबोर्ड** के बगल की सूची, या `--ebook_type`। मैनुअल में पात्र नहीं होते, उपन्यास में पालन करने के चरण नहीं होते।

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

निबंध और तकनीकी ई-बुक में संवाद नहीं होते, किसी को उद्धृत करने पर भी नहीं। फिर भी आप ✚ से पात्र जोड़ सकते हैं। उनके चित्रों में पढ़ने के लिए कुछ नहीं होता: इमेज मॉडल कोई शब्द, संख्या या सूत्र सही नहीं लिखता।
प्रकार पूरी ई-बुक के लिए है, किसी अध्याय के लिए नहीं: उसके पात्र और जगहें हर जगह वही रहते हैं। सूची आपकी पसंद अगली ई-बुक के लिए याद रखती है। दूसरे प्रकार के साथ ई-बुक फिर से पढ़ी जाती है, केवल लॉक की गई चीज़ें रहती हैं; निबंध या तकनीकी ई-बुक में पहले के पात्र फ़िल्म से बाहर रहते हैं, और पात्रों वाला प्रकार चुनने पर लौट आते हैं।
प्रकार आने से पहले बना प्रोजेक्ट उपन्यास माना जाता है, उसे फिर से नहीं पढ़ा जाता।

फिर, LLM के बिना, बोलने वाले हर पात्र को `voices/` से उसकी आयु और लिंग की **एक आवाज़** मिलती है, केवल उसके अपने शब्दों के लिए: `said Alice` पार्श्व स्वर के पास ही रहता है, और वह ऑडियोबुक की आवाज़ है।
कहानी सुनाने वाला पात्र और पार्श्व स्वर एक ही व्यक्ति हैं: अगर आपने कोई आवाज़ नहीं दी तो उसे अपनी आयु और लिंग की आवाज़ मिलती है।
सभी TTS इंजन काम करते हैं, आवाज़ की नकल (क्लोन) करने वाले सबसे अच्छा नतीजा देते हैं।

फिर एक इमेज मॉडल इसी मशीन पर **उसके चित्र** बनाता है: हर पात्र और जगह का एक, और उनसे हर शॉट का एक, ताकि चेहरा, कपड़े और कमरा एक शॉट से दूसरे तक वही रहें, और उतने पास से दिखें जितना फ़्रेमिंग कहती है।
इमेज मॉडल जो पढ़ता है, उसे LLM अंग्रेज़ी में लिखता है।

अंत में ऑडियोबुक के साथ **फ़िल्म** बनती है, उसके बगल में `<audiobook name>.movie.mp4`: हर शॉट का चित्र जब उसके शब्द पढ़े जा रहे हों, धीमे ज़ूम या पैन के साथ, ऑडियो, अध्याय और सबटाइटल, जो `<audiobook name>.movie.vtt` में भी होते हैं।
इसके लिए GPU नहीं चाहिए।

12 GB या उससे बड़े GPU के साथ एक वीडियो मॉडल **शॉट में गति ला** सकता है, हर शॉट में उसके चित्र से: जो पात्र बोलता हुआ दिखता है वह अपने शब्द बोलता है, उसके होंठ उसकी आवाज़ से मिलते हैं, कथावाचक के बोलते समय वह स्थिर रहता है (`said Alice`), और बाकी शॉट वैसे चलते हैं जैसा LLM ने लिखा: कोई हाव-भाव, पत्ते, रोशनी।

इस्तेमाल कैसे करें:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     जब तक **स्टोरीबोर्ड** पर टिक है, आप केवल वीडियो वाला आउटपुट फ़ॉर्मैट चुन सकते हैं: `mp4`, `mov` या `webm`।
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     शैली सिनेमाई, 3D एनिमेशन, कार्टून, सूची की कोई और, या अंग्रेज़ी में आपके अपने शब्द हो सकती है। स्वचालित: LLM किताब के अनुकूल शैली चुनता है।
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, इमेज मॉडल और आकार सबके लिए एक ही हैं: LLM पूरी ई-बुक पढ़ता है, एक पात्र को एक ही मॉडल बनाता है, और एक फ़िल्म का एक ही आकार होता है।
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     लंबाई एक अनुमान है, हर सेकंड 13 अक्षर और दो शॉट के बीच एक सेकंड का मौन: धीमी आवाज़ से फ़िल्म लंबी हो जाती है।
     पूरे वाक्य हटते हैं, कभी वाक्य का हिस्सा नहीं, और उनकी जगह कुछ नहीं लिखा जाता: महत्वपूर्ण दृश्य का जो बचा है उसे पढ़ लें, छोटा LLM वह बात छोड़ सकता है जिसका ज़िक्र बाद का कोई वाक्य करता है।
     जो छोड़ा गया है वह न पढ़ा जाता है, न बनाया जाता है, न ऑडियोबुक में होता है, पर प्रोजेक्ट फ़ाइल में रहता है: जब चाहें उसे वापस रखें, तब 🡆 केवल वही बनाता है जो बाकी है।
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ पात्र जोड़ता है और 🗑 हटाता है। दोबारा पढ़ने पर वह फिर मिल सकता है: उसे हमेशा के लिए बाहर रखना हो तो इसके बजाय **फ़िल्म में** से टिक हटाएँ।
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     आप उन्हें तब भी सुधार सकते हैं। किसी एक को फिर से पढ़वाने के लिए 🗑 फिर ⇄।
     **किसी पात्र का अपना चित्र** उसकी शीट पर छोड़ें, और पूरी फ़िल्म में उसका वही रूप होगा: नीचे **आपके चित्र** देखें।
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     दृश्य की **जगह** वह है जहाँ वह घटता है, फ़िल्म के सेट की तरह। एक ही जगह वाले सभी दृश्य उसका रूप और उसका चित्र साझा करते हैं: एक सुधार, या उस जगह का आपका अपना चित्र, उन सबको बदल देता है।
     केवल इसी दृश्य को दूसरी जगह ले जाने के लिए कोई और जगह चुनें, या नई टाइप करें।
     **इसका अभिनय कैसे होता है** वह है जो आप अभिनेताओं से चाहते हैं: इसे अपने ढंग से लिखें, फिर दृश्य का ⇄ उसी से उसके शॉट दोबारा बनाता है।
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     ई-बुक का कोई पाठ संवाद के बजाय **प्रॉम्प्ट** हो सकता है: उसके शॉट की आवाज़ के रूप में 🎬 **प्रॉम्प्ट** चुनें। तब उसका पाठ वही है जो चित्र दिखाता है, और वह कैसे चलता है, आपके चुने हुए सेकंड तक, और उसे कोई नहीं पढ़ता।
     खुद ई-बुक में, या इंटरफ़ेस में उसके अध्यायों में, किसी पाठ के चारों ओर `[prompt]...[/prompt]` यही करता है, आपके जोड़े हुए पाठ के चारों ओर भी: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`।
     LLM केवल उसका अंग्रेज़ी में अनुवाद करता है।
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     ऑडियोबुक में भी वही मौन होते हैं, सबटाइटल में वहाँ कुछ नहीं होता।
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     पात्र या जगह जिस-जिस शैली में दिखती है, उसमें उसका एक चित्र होता है, वही रूप और वही शब्द लिए हुए। आपके अपने चित्र हर शैली में जैसे के तैसे रहते हैं।
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     फ़िल्म बन जाने पर ✎ में उस वाक्य के शॉट के लिए दोनों होते हैं: ✔ उन्हें बनाए रखता है, ⇄ यह शॉट दोबारा बनाता है।
     बिना बदलाव के ✔ एक और टेक है।
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     सब कुछ वैसा ही रहता है जैसा पूरे अध्याय के लिए था: उसकी आवाज़ें, रूपांतरण के समय TTS इंजन की सेटिंग, मुख्य पेज पर अब जो भी हो, और उसकी शैली।
     चित्र दोबारा नहीं बनाया जाता।
   - **बिना इंटरफ़ेस वाला मोड**: वही शीट एक प्रोजेक्ट फ़ाइल में होती हैं, `<ebook name>.story.json`
     विकल्प `--story` को वीडियो वाला `--output_format` चाहिए: `mp4` (डिफ़ॉल्ट), `mov` या `webm`।
     1. लिखें कि हर संवाद कौन बोलता है और वहीं रुकें:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        `"dialogue"` में किसी संवाद का `"speaker"` सुधारें: कोई पात्र, नया नाम, बिना नाम वाले के लिए `"?"`, या कथावाचक के लिए खाली। ई-बुक फिर से पढ़ी जाए तब भी इसे बनाए रखने के लिए `"locked": true` जोड़ें।
        उसके `"chapter"` और `"spans"` को न छेड़ें, वे बताते हैं कि पाठ में वह कहाँ है। दृश्य बन जाने के बाद, किसी शॉट में सुधारा गया बोलने वाला अपने संवाद में भी बदल जाता है, और इसका उल्टा भी।
        फिर पात्र लिखें:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. फ़ाइल संपादित करें: `"locked": true` पात्र को जैसा है वैसा रखता है, `"keep": false` उसे बाहर कर देता है, `"narrator": true` वह है जो कहानी सुनाता है (कोई नहीं: पार्श्व स्वर)।
        केवल `"name"` ज़रूरी है, इसलिए पहली बार चलाने से पहले आप फ़ाइल खुद भी लिख सकते हैं।
     3. दृश्य लिखें और यह कि फ़िल्म में उनका क्या रहेगा, और वहीं रुकें। `--movie_length` बताता है कि फ़िल्म लगभग कितने मिनट की है, `0` या कुछ नहीं यानी पूरी ई-बुक:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        हर दृश्य का अपना `"outline"` होता है: `keep`, `shorten` या `leave_out`, और अपना `"weight"`, यानी उसके बिना कहानी क्या खोती है: `main`, `useful` या `extra`।
        दूसरी लंबाई रूपरेखा दोबारा बनाती है, वही लंबाई उसे वैसा ही छोड़ती है जैसा आपने सुधारा।
        `"outline_locked": true` लंबाई कुछ भी हो आपकी पसंद बनाए रखता है। छोटे किए जाने वाले दृश्य में `"keep": false` किसी शॉट को बाहर करता है। ऐसा कोई न हो तो LLM उन्हें चुनता है।
        फ़ाइल में `"movie_length"` वही है जो यह विकल्प।
     4. शॉट लिखें और वहीं रुकें। पढ़ा जा चुका पाठ फिर से नहीं पढ़ा जाता। पटकथा पढ़ने के लिए प्रोजेक्ट फ़ाइल के बगल में भी लिखी जाती है: `<ebook name>.fountain`।
        सुधार प्रोजेक्ट फ़ाइल में किया जाता है, वहाँ नहीं:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. दृश्य संपादित करें: `"locked": true` दृश्य को जैसा है वैसा रखता है। शॉट का पाठ उसके `"sentences"` में होता है, हर पंक्ति में एक: वह कहाँ शुरू हो, यह बदलने के लिए पंक्ति को पहले या बाद वाले शॉट में ले जाएँ, उसे दो में काटने के लिए शॉट की नकल करें और उसकी पंक्तियाँ बाँट दें।
        `"kind"` है `narration`, `speech`, `thought` या `prompt`, `"speaker"` कोई पात्र या किसी और के लिए `"?"`, `"spoken"` केवल वे शब्द जो यह पात्र बोलता है, कथावाचक के `said Alice` के बिना (खाली: पूरा पाठ)।
        `prompt` को कोई नहीं पढ़ता, उसका पाठ वही है जो चित्र दिखाता है, उसके `"seconds"` तक (1 से 60, इनके बिना पाठ की लंबाई के अनुसार 4 से 8)।
     6. आवाज़ें चुनें और वहीं रुकें:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. `"voices"` संपादित करें: `"file"` है `voices/` की कोई आवाज़ (`eng/child/female/DaisyStudious.wav`), प्रोजेक्ट फ़ाइल के बगल की कोई ऑडियो फ़ाइल या किसी भी दूसरी फ़ाइल का पथ, जिसे `--voice` वाली की तरह साफ़ किया जाता है।
        खाली: पार्श्व स्वर पढ़ता है, यानी `""` नाम वाली प्रविष्टि। `"locked": true` पात्र की आयु या लिंग बदलने पर भी उसे बनाए रखता है।
        `"narrate_speeches": false` वह हटाता है जो पार्श्व स्वर संवाद के बीच में कहता है (`said Alice`): वहाँ केवल पात्रों के शब्द सुनाई देते हैं।
        `"narrate": false` पूरा वर्णन हटा देता है।
     8. पात्र और जगहें (`--story_step looks`), फिर शॉट (`--story_step images`) बनाएँ। `--image_style` शैली चुनता है:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` कुछ अध्यायों को कुछ और देता है: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`।
        संख्याएँ दृश्यों के `"chapter"` हैं, मान वही हैं जो `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` और `--ambience_volume` के हैं।
        जो वहाँ नहीं है, वह फ़िल्म जैसा है।
        इन शैलियों में पात्र या जगह का चित्र उसके `"styled"` में होता है।
     9. चित्र प्रोजेक्ट फ़ाइल के बगल में, `<ebook name>.story_pictures/` में होते हैं। हर पात्र, जगह और शॉट का अपना `"picture"` होता है:
        `"text"` वह है जो इमेज मॉडल उसमें से पढ़ता है (शॉट में शैली, रूप, जगह और दृश्य का `"light"` जोड़ दिए जाते हैं), `"seed"` दूसरे चित्र के लिए दूसरी संख्या, `"file"` आपका अपना चित्र हो सकता है, `"locked": true` मौजूदा चित्र बनाए रखता है।
        केवल वही दोबारा बनाया जाता है जो सुधार से बदलता है: Alice का नया रूप, और वे शॉट जिनमें वह दिखती है।
        उससे पहले किसी पात्र या जगह का अपना चित्र देने के लिए एक पथ काफ़ी है: `"picture": "alice.jpg"`, प्रोजेक्ट फ़ाइल के बगल में।
     10. ऑडियोबुक और उसकी फ़िल्म के लिए, या सभी चरण एक साथ करने के लिए, इसे `--story_step` के बिना फिर चलाएँ। `--movie_size` है `480p`, `720p`, `1080p`, या केवल ऑडियोबुक के लिए `none`, `--image_model none` चित्रों को, और इसलिए फ़िल्म को भी, हटा देता है:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` उन शॉट में गति लाता है जिनमें कोई पात्र बोलता हुआ दिखता है, `all` बाकी में भी। हर शॉट का अपना `"motion"` होता है:
         `"mode"` है `auto`, `speaks`, `moves` या `still`, `"text"` वह जो चलता है, अंग्रेज़ी में (खाली: LLM लिखता है), `"seed"` दूसरे टेक के लिए दूसरी संख्या।
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         इसे `--story_step images` के साथ भी दें, ताकि फ़िल्म से पहले ये पाठ पढ़े और सुधारे जा सकें। केवल वही दोबारा बनता है जो बदला है:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` आवाज़ों के नीचे संगीत रखता है, `ambience` जगह की ध्वनियाँ, `all` दोनों। उन्हें लिखने और बनाने, फिर वहीं रुकने के लिए इसे `--story_step sounds` के साथ दें।
         हर दृश्य का अपना `"music"` और अपना `"ambience"` होता है: `"text"` वह है जो ध्वनि मॉडल पढ़ता है, अंग्रेज़ी में, `"seed"` किसी और के लिए दूसरी संख्या, `"file"` आपकी अपनी फ़ाइल हो सकती है, `"on": false`, या बस `"music": false`, उसे हटा देता है।
         `"music_style"`, `"music_volume"` और `"ambience_volume"` (प्रतिशत) पूरी फ़िल्म के लिए हैं, `--music_style`, `--music_volume` और `--ambience_volume` की तरह, `"chapter_options"` किसी अध्याय को दूसरे मान देता है: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: पहली बार इस्तेमाल पर डाउनलोड होता है (सबसे छोटे के लिए 2.7 GB) और llama.cpp उसे आपके GPU पर, या धीरे-धीरे CPU पर चलाता है। `--llm_model` दूसरा चुनता है, कोई भी `.gguf` फ़ाइल भी।
     Intel CPU वाले Mac के लिए llama.cpp का कोई पैकेज नहीं है: पहली बार उसे 5 से 30 मिनट में कंपाइल किया जाता है, e2v द्वारा इंस्टॉल किए गए `cmake` और macOS के कंपाइलर (`xcode-select --install`) से।
     इन मशीनों पर LLM धीमा होता है, खासकर 8 GB RAM के साथ: कोई दूसरा कंप्यूटर उसका सर्वर हो सकता है, नीचे देखें।
   - पात्रों और जगहों के **आपके चित्र**, JPEG, PNG या WebP: LLM हर एक को देखता है और जो दिखता है उसे लिखता है, और इस पात्र या जगह वाले हर शॉट के प्रॉम्प्ट में शीट के नहीं, यही शब्द होते हैं।
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` पात्र के आपके चित्र से चेहरा और बाल लेता है, कपड़ों और जगहों के लिए उसके पास केवल शब्द होते हैं।
     कैमरे की ओर देखता एक चेहरा, जो बहुत दूर न हो, सबसे अच्छा काम करता है। देखने के लिए LLM को एक और फ़ाइल चाहिए, जो पहली बार डाउनलोड होती है (सबसे छोटे के लिए 0.7 GB)। आपकी अपनी `.gguf` फ़ाइल को अपने बगल में उसकी `mmproj` फ़ाइल चाहिए, आपके अपने सर्वर को चित्र पढ़ने वाला मॉडल: इनके बिना शीट के शब्द इस्तेमाल होते हैं और आपको बताया जाता है।
   - **आपका अपना LLM सर्वर** (Ollama, LM Studio, vLLM, कोई क्लाउड API...): `--llm_url`, वेब इंटरफ़ेस के लिए भी। ई-बुक का पाठ, और पात्रों व जगहों के आपके चित्र, उस सर्वर को भेजे जाते हैं।
     उसका पहला मॉडल इस्तेमाल होता है, `--llm_model` दूसरा चुनता है। API कुंजी केवल एनवायरनमेंट वेरिएबल में रखी जाती है, कमांड लाइन या इंटरफ़ेस में कभी नहीं: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **इमेज मॉडल**: `--image_model`, पहली बार इस्तेमाल पर डाउनलोड होता है। 12 GB या उससे बड़े GPU के लिए `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) चेहरे, कपड़े और जगहें बनाए रखता है।
     छोटे GPU या CPU के लिए `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5.5 GB) ज़्यादा सादा है।
     यह हर पात्र का चेहरा और बाल बनाए रखता है, अपने बनाए पोर्ट्रेट से या आपके चित्र से, [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2.6 GB और) के ज़रिए: पोर्ट्रेट तब तक दोबारा बनाएँ जब तक वह पसंद न आए, सभी शॉट उसी के अनुसार बनते हैं।
     कपड़े और जगहें केवल लिखे हुए रूप के अनुसार बनती हैं, और दूर से दिखने वाले दो लोग, तथा एक शॉट में तीन या उससे ज़्यादा लोग भी: नहीं तो उनके चेहरे आपस में मिल जाते।
     चेहरा बनाए रखने पर हँसी या चीख हल्की दिखती है। 4-कोर CPU पर इसके साथ एक चित्र में करीब 30 सेकंड लगते हैं और `flux2-klein` के साथ 1.5 से 4 मिनट: पूरे उपन्यास के लिए GPU इस्तेमाल करें।
   - **फ़िल्म**: `--movie_size`, डिफ़ॉल्ट 720p। 4-कोर CPU पर यह अपनी अवधि से करीब 6 गुना तेज़ी से बनती है, `1080p` उसकी आधी गति से। एक घंटा करीब 0.5 GB का होता है, और उतना ही रूपांतरण के फ़ोल्डर में, ताकि सब कुछ दोबारा बनाए बिना कोई वाक्य सुधारा जा सके।
     पेंटिंग के चारों ओर बचा सादा किनारा काट दिया जाता है। चित्र करीब 1024 पिक्सेल चौड़े होते हैं: `1080p` से फ़िल्म ज़्यादा सहज होती है, ज़्यादा स्पष्ट नहीं। किसी दृश्य के 2 सेकंड से छोटे शॉट एक ही चित्र साझा करते हैं।
   - **गति**: `--movie_motion`, डिफ़ॉल्ट रूप से कोई नहीं। बोलने वाले पात्रों के लिए [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB डाउनलोड), बाकी शॉट के लिए [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB), 12 GB या उससे बड़े GPU और 32 GB RAM पर: वे आवाज़ें और पाठ 18 GB के एक मॉडल से पढ़ते हैं, जो मेमोरी कम पड़ने पर डिस्क पर चला जाता है।
     CPU पर यह काम करता है पर फ़िल्म के हर सेकंड में करीब एक घंटा लगता है।
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     मॉडल के लिए संवाद कम से कम 4.7 सेकंड का होता है, चाहे एक ही शब्द हो। जो शॉट नहीं बन पाता वह अपना धीमा ज़ूम रखता है, फ़िल्म उसके लिए कभी नहीं रुकती।
     चित्र में एक व्यक्ति हो तो यह सबसे अच्छा बोलता है: दो हों तो दूसरा भी अपने होंठ हिला सकता है, इस शॉट के लिए `still` या `moves` चुनें।
   - **ध्वनि**: `--movie_sound`, डिफ़ॉल्ट रूप से कोई नहीं। संगीत अंतराल-संगीत के मॉडल (`--interlude_model`) से आता है, दृश्य के माहौल के अनुसार: किसी अध्याय के एक जैसे माहौल वाले दृश्य एक ही संगीत साझा करते हैं।
     परिवेश की ध्वनि [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4.5 GB डाउनलोड) से आती है, दृश्य की जगह और समय के अनुसार। किसी के बोलने से पहले दोनों धीमे हो जाते हैं और बाद में लौट आते हैं, और अंतराल-संगीत के लिए जगह छोड़ते हैं।
     लंबे दृश्य में संगीत बीच-बीच में ठहरता है। 4-कोर CPU पर हर एक के लिए करीब 2 मिनट मानें, एक जैसा एक ही बार बनता है।
     ये केवल फ़िल्म में होते हैं, ऑडियोबुक जैसी है वैसी रहती है। ये `<ebook name>.story_sounds/` में होते हैं। जो ध्वनि नहीं बन पाती वह छोड़ दी जाती है, फ़िल्म उसके लिए कभी नहीं रुकती।

### सभी उपयोग योग्य पैरामीटर की सूची के साथ विस्तृत गाइड
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx इंस्टॉल करें** (सभी ऑपरेटिंग सिस्टम)
     ```bash
     ebook2videobook --help
     ```
   - **या सभी OS के लिए**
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

ध्यान दें: gradio/gui मोड में, चल रहे रूपांतरण को रद्द करने के लिए, बस ई-बुक अपलोड घटक के [X] पर क्लिक करें।
सुझाव: यदि थोड़े अधिक विराम की आवश्यकता हो, तो 3 सेकंड के लिए '[pause:3]' जोड़ें आदि।

<a id="docker"></a>
### Docker
1. **रिपॉज़िटरी क्लोन करें**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **कंटेनर बिल्ड करें**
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
4. **कंटेनर चलाएँ:**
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
- ध्यान दें: Docker में MPS उपलब्ध नहीं है, इसलिए CPU का उपयोग करना होगा
- नोट: नाम दिया गया वॉल्यूम `e2v_venvs` TTS इंजन को उनके अपने venv (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS वगैरह) में इंस्टॉल रखता है।
  कंटेनर के अलग-अलग रन के बीच सुरक्षित रखता है, इसलिए उन्हें हर बार दोबारा इंस्टॉल नहीं करना पड़ता। उन्हें रीसेट करने के लिए: `docker volume rm e2v_venvs`

<a id="tools"></a>
## टूल्स
स्टैंडअलोन टूल्स, जो e2v के अपने Python (`python_env`, e2v के पहले लॉन्च पर बनाया जाता है) से चलते हैं।

<a id="preload-models"></a>
### ऑफ़लाइन इंस्टॉल के लिए मॉडल पहले से डाउनलोड करें: `tools/preload_models.py`
e2v द्वारा उपयोग किए जाने वाले हर मॉडल (TTS इंजन और उनके फ़ाइन-ट्यून, वॉइस कन्वर्ज़न, stanza, pyannote, demucs,
आवाज़ अलग करने वाला मॉडल, अंतराल-संगीत, LLM, स्टोरीबोर्ड का इमेज मॉडल और वीडियो मॉडल, argos-translate पैकेज, tesseract डेटा, jieba, और आवाज़ें) एक ही फ़ोल्डर में डाउनलोड करता है, जिसकी बनावट
बिल्कुल `./models` जैसी होती है, जैसे कोई USB ड्राइव। ऑफ़लाइन मशीन पर उस फ़ोल्डर को e2v के `./models` में कॉपी करें
और उसके बगल में लिखे गए `voices` फ़ोल्डर को e2v के `./voices` में।
हर पूरा हुआ काम `<models_dir>/.e2a_downloads.json` में दर्ज होता है: दोबारा चलाने पर पूरे हो चुके काम छोड़ दिए जाते हैं और
बीच में रुके काम (ctrl-c, क्रैश, निकाली गई ड्राइव) उनकी अधूरी फ़ाइलें हटाने के बाद फिर से शुरू किए जाते हैं।
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` कुछ भी डाउनलोड किए बिना कामों और उनकी स्थिति (पूरा, बाधित, लंबित) की सूची दिखाता है।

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
### e2v के बाहर ईबुक का अनुवाद: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
EPUB/AZW3 फ़ाइलों, पूरे फ़ोल्डर (उसके सबफ़ोल्डरों के लिए `-r`) या पथों की सूची (`@list.txt`) का
ऑफ़लाइन अनुवाद करके अनुवादित ईबुक बनाता है, इसके लिए इस फ़ाइल में शामिल Argos Translate calibre प्लगइन का उपयोग होता है:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`। यह ऑडियोबुक रूपांतरण से स्वतंत्र है: यह केवल ईबुक लिखता है।
इसके लिए calibre चाहिए (जो e2v के लिए पहले से आवश्यक है) और यह e2v के `python_env` और argos-translate पैकेजों पर चलता है:
e2v द्वारा पहले से उपयोग की जा रही भाषा जोड़ी दोबारा डाउनलोड नहीं होती, गुम जोड़ी पहली बार उपयोग पर डाउनलोड होती है।
प्लगइन पहली बार उपयोग पर e2v की अपनी calibre प्रोफ़ाइल (`./run`) में इंस्टॉल होता है, आपका calibre अछूता रहता है।
`--to fra,ara,spa` एक साथ कई भाषाओं में अनुवाद करता है, हर भाषा के लिए एक ईबुक, और `--to all` उन सभी
भाषाओं में जिन तक स्रोत पहुँचता है (`--from`, अन्यथा हर पुस्तक की अपनी भाषा; `--no_download` के साथ केवल इंस्टॉल की गई भाषा जोड़ियाँ)।
`--list --from eng` उन भाषाओं की सूची दिखाता है जिनमें अंग्रेज़ी से अनुवाद होता है (इंस्टॉल की गई, डाउनलोड योग्य, या किसी अन्य स्रोत भाषा के लिए
अंग्रेज़ी के माध्यम से)।
calibre का `ebook-convert` जिन अन्य फ़ॉर्मैट (PDF, DOCX, MOBI, TXT, ...) को पढ़ता है, वे पहली भाषा से पहले
एक बार EPUB में बदले जाते हैं और EPUB के रूप में अनुवादित होते हैं: जब उनमें कोई भाषा दर्ज न हो, जैसा PDF और TXT में अक्सर होता है, तब `--from` आवश्यक है।
`-o` या `--output_dir` के बिना, हर अनुवाद उसकी पुस्तक के बगल में `<name>.<lang>.<ext>` नाम से सहेजा जाता है,
और जिस पुस्तक का अनुवाद पहले से मौजूद है उसे छोड़ दिया जाता है (दोबारा अनुवाद के लिए `--overwrite`)।
`tools/` फ़ोल्डर में मौजूद लॉन्चर `tools/translate_ebook/translate_ebook.py` को `python_env` के साथ चलाते हैं, कुछ भी सक्रिय करने की ज़रूरत नहीं,
किसी भी फ़ोल्डर से (सापेक्ष पथ वहीं से लिए जाते हैं जहाँ से इसे शुरू किया गया):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - या सीधे `python_env` के Python से: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`)। किसी अन्य Python से शुरू करने पर,
     स्क्रिप्ट खुद को `python_env` के Python से फिर से शुरू कर लेती है।
   - **Docker**: इसे e2v कंटेनर के अंदर चलाएँ, जैसे `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     कंटेनर से दिखने वाले पथों के साथ।
   - **गति**: argostranslate अपनी डिफ़ॉल्ट सेटिंग्स पर चलता है (CTranslate2 थ्रेड और सबसे तेज़ कंप्यूट टाइप चुनता है,
     CPU पर int8), e2v के float32 वाले 1 थ्रेड पर नहीं। इन्हें बदलने के लिए `ARGOS_INTRA_THREADS` या `ARGOS_COMPUTE_TYPE` सेट करें।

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
### ऑडियोबुक में गड़बड़ी की जाँच करें: `tools/check_audiobook_hallucinations.py`
किसी पूरी हो चुकी e2v ऑडियोबुक के उन वाक्यों की लिस्ट दिखाता है, जिनमें टेक्स्ट नहीं बताया गया है: अस्पष्ट आवाज़, कोई शब्द या वाक्यांश दो बार कहा गया
या स्किप किया गया है, टेक्स्ट से पहले या बाद में अस्पष्ट आवाज़ सुनाई दे रही है, कोई वाक्य अपने टेक्स्ट के लिहाज़ से बहुत लंबा या बहुत छोटा है (XTTS और अन्य
ऑटोरिग्रेसिव इंजन कभी-कभी ऐसा करते हैं)। सिर्फ़ रिपोर्ट करें: ऑडियोबुक में कोई बदलाव नहीं किया गया है, आप तय करें कि क्या फिर से करना है।
यह हर ऑडियोबुक के बगल में मौजूद `.vtt` e2v राइट को पढ़ता है (हर वाक्य के लिए एक क्यू), हर वाक्य को
`facebook/mms-1b-all` (1162 भाषाएँ, लगभग 4 GB, पहले इस्तेमाल के समय `./models/tts` में डाउनलोड की जाती हैं) और इसकी तुलना
दोनों टेक्स्ट के अक्षरों को रोमन लिपि में लिखा गया है, इसलिए कोई भी लिपि काम करेगी। सीमाएँ पुस्तक से ही आती हैं (इसके सभी अक्षरों के माध्य)
वाक्यों), नाम या कठिन टेक्स्ट की वजह से पूरी किताब में ये समस्याएँ पैदा होती हैं, जबकि भटकाव स्पष्ट रूप से नज़र आता है।
10 अक्षरों से कम के वाक्यों और अभी भी अंकों वाले वाक्यों की सिर्फ़ लंबाई की जाँच की जाती है, ठीक वैसे ही जैसे किसी ऐसी भाषा के वाक्यों की की जाती है, जिसे MMS नहीं जानता।
5 या ज़्यादा अक्षरों वाले किसी गायब शब्द को पकड़ा जाता है (XTTS वाक्यों में से 19 सभी वाक्यों में एक शब्द छोड़ा गया है), एक बार एक छोटी सी अवधि के लिए
आसपास के ऑडियो से पता चलता है कि यह वहाँ नहीं है: रिकग्नाइज़र एक लंबे वाक्य के शुरू या अंत में एक शब्द छोड़ देता है
जो वह खुद सुनता है। आमतौर पर 3 या 4 अक्षरों वाला कोई शब्द गायब नहीं होता है: रिकग्नाइज़र अच्छी ऑडियो में भी छोटे शब्दों को छोड़ देता है।
हर फ़्लैग किया गया वाक्य जैसे ही पाया जाता है, उसे प्रिंट किया जाता है और अंत में उन सभी को फिर से एक टेबल में उनके ब्लॉक और
वाक्यों की संख्याएँ, जैसा कि e2v उन्हें संख्या देता है (0 से)। हर वाक्य अपनी समस्या, अपने टेक्स्ट, इसके बजाय जो सुना गया और
इसके माप `<audiobook>.hallucinations.json` में सेव किए जाते हैं। जब यह चलता है, तो किसी वाक्य का आकलन उससे पहले के वाक्यों के आधार पर किया जाता है
यह, पूरी किताब पर मौजूद टेबल: पहले प्रिंट की गई कोई भी पंक्ति अंत में हटाई जा सकती है, टेबल के नीचे दी गई पंक्ति यही बताती है। संख्याएँ `.vtt` से आती हैं (e2v प्रत्येक क्यू को `block <n> sentence <n>` नाम देता है); पहले बनाई गई एक ऑडियोबुक में,
ब्लॉक की गिनती इसके अध्यायों से की जाती है, रूपांतरण से बाहर रखे गए ब्लॉक के बाद।
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - एक फ़ोल्डर उसमें मौजूद हर ऐसी ऑडियोबुक की जाँच करता है, जिसका `.vtt` हो (एक विभाजित ऑडियोबुक के सभी हिस्से)।
   - अनुवादित पुस्तक के लिए `--language` की आवश्यकता होती है: इसका भाषा टैग ई-बुक की भाषा को बनाए रखता है।
   - **डिवाइस**: `--device` e2v के नाम, `cpu`, `cuda`, `rocm`, `xpu`, `mps` या `jetson` लेता है (आधे पर परिशुद्धता
     GPU, लेकिन MPS)। डिफ़ॉल्ट रूप से, यह वही है जिसके लिए e2v इंस्टॉल किया गया था और जब उसका इस्तेमाल नहीं किया जा सकता, तो यह सीपीयू होता है।
   - **गति**: 7.6 मिनट के ऑडियो को 4 CPU कोर पर 2.3 से 5.4 मिनट का समय लगा, पूरी किताब के लिए GPU का इस्तेमाल करना ही सही होगा।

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
### स्टोरीबोर्ड के एक अध्याय को वीडियो में बदलें: `tools/chapter2video/chapter2video.py` (प्रोटोटाइप)
पूरी ई-बुक को रूपांतरित किए बिना [storyboard](#storyboard) के एक अध्याय की फ़िल्म बनाता है, ताकि उस पर आवाज़ें और चित्र आज़माए जा सकें: हर पात्र की एक आवाज़, हर शॉट का धीमे ज़ूम या पैन वाला एक चित्र, बंद किए जा सकने वाले सबटाइटल।
यह `<ebook name>.story.json` पढ़ता है, सुधारा हुआ हो या नहीं: कौन बोलता है, शॉट और वे क्या दिखाते हैं, सब वहीं से आता है।
मॉडल और पैकेज पहली बार इस्तेमाल पर डाउनलोड होते हैं।
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. इसे पूरी ई-बुक की फ़िल्म की तरह ही जोड़ा जाता है, हर चित्र तब बदलता है जब उसका शॉट शुरू होता है।

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - एक ही बार में: स्टोरीबोर्ड की जगह ई-बुक देने पर यह पहले e2v से स्टोरीबोर्ड लिखवाता है (पूरी ई-बुक पढ़ी जाती है)।
   - बोलने वाले, शॉट या रूप को सुधारने के लिए स्टोरीबोर्ड को वेब इंटरफ़ेस में या हाथ से संपादित करें, इमेज मॉडल जो पढ़ता है उसे भी (`"picture"`)।
     आवाज़ें `voices.json` में होती हैं, कार्य फ़ोल्डर (`audiobooks/videobooks/<ebook>_chapter<number>/`) के अंदर।
     `--prepare` दोनों लिखता है और रुक जाता है। वही कमांड फिर चलाएँ और केवल वही दोबारा होता है जो किसी सुधार के बाद आता है।
   - सुधारा गया चित्र अकेला दोबारा बनाया जाता है। आवाज़, बोलने वाला या वाक्य सुधारने पर पूरा अध्याय दोबारा बोला जाता है।
   - आपकी सुधारी हुई आवाज़ या अंग्रेज़ी पाठ तब तक रहता है जब तक स्टोरीबोर्ड में वह शीट या शॉट न बदले जिससे वह आया है।
   - `"keep": false` वाला पात्र न बनाया जाता है, न उसे आवाज़ दी जाती है। जिसका नाम स्टोरीबोर्ड नहीं बताता (`?`), उसे कथावाचक पढ़ता है।
   - `--min_shot` सेकंड से छोटे शॉट दृश्य में अपने पड़ोसी शॉट का चित्र साझा करते हैं।
   - **गति**: 4 CPU कोर पर 110 शब्दों के एक अध्याय (1 मिनट का वीडियो) में स्टोरीबोर्ड के लिए 8 मिनट, अंग्रेज़ी पाठों के लिए 2 से 3, आवाज़ों के लिए 5 (XTTS) और `dreamshaper-lcm` के साथ हर चित्र में 20 से 30 सेकंड लगे; `flux2-klein` को हर एक के लिए 1.5 से 4 मिनट चाहिए।
     असली अध्याय के लिए GPU ही सही रास्ता है।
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
## क्लोन की गई आवाज़ें
आप किसी भी समर्थित ऑडियो प्रारूप में कोई भी ध्वनि ऑडियो अपलोड कर सकते हैं, आदर्श अवधि लगभग 1 से 5 मिलियन है।
इससे कोई फर्क नहीं पड़ता कि रिकॉर्डिंग में शोरगुल वाला बैकग्राउंड है या संगीत बज रहा है — E2V आपकी आवाज़ को साफ़ कर देगा।
बैकग्राउंड को डिफ़ॉल्ट रूप से demucs (htdemucs) द्वारा या [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator) द्वारा हटाया जाता है
`lib/conf.py` में `default_voice_separation_engine = 'voice_isolator'` के साथ audio.cpp पर (अगर यह रन नहीं हो पाता, तो demucs काम संभाल लेता है)।

अंतर्निहित क्लोन की गई आवाज़ों की सूची मुख्य रूप से अंग्रेजी में है। अगर आपको आधिकारिक रूप से अन्य भाषाओं में आवाज़ें चाहिए
सूची में जोड़ा गया, कृपया हमसे संपर्क करें और हम समीक्षा के बाद उन्हें जोड़ देंगे।

<a id="fine-tuned-tts-models"></a>
## फ़ाइन-ट्यून किए गए (fine-tuned) TTS मॉडल
<a id="fine-tune-your-own-tts-model"></a>
#### अपने खुद के टीटीएस मॉडल को ठीक करें

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### प्रशिक्षण डेटा का शोर हटाना

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### फ़ाइन-ट्यून किए गए TTS मॉडल का संग्रह

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

कस्टम XTTSv2 मॉडल के लिए, आवाज़ का एक संदर्भ ऑडियो क्लिप अनिवार्य है:

## आपका स्वयं का Ebook2Videobook अनुकूलन
आप अपनी इच्छित सेटिंग्स जोड़ने या हटाने के लिए libs/conf.py को स्वतंत्र रूप से संशोधित कर सकते हैं। यदि आप ऐसा करने की योजना बना रहे हैं, तो बस
मूल conf.py की एक प्रतिलिपि बना लें ताकि प्रत्येक ebook2videobook अद्यतन पर आप अपने संशोधित conf.py का बैकअप ले सकें और
मूल को वापस रख सकें। आपको models.py के लिए भी वही प्रक्रिया योजना बनानी होगी। यदि आप अपने स्वयं के कस्टम मॉडल को
एक आधिकारिक फ़ाइन-ट्यून किया गया ebook2videobook मॉडल बनाना चाहते हैं, तो कृपया हमसे संपर्क करें और हम इसे प्रीसेट सूची में जोड़ देंगे।

<a id="reverting-to-older-versions"></a>
## पुराने संस्करणों पर लौटना
रिलीज़ यहाँ मिल सकती हैं -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## सामान्य समस्याएं:
- मेरा NVIDIA/ROCm/XPU/MPS GPU नहीं पहचाना जा रहा?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU धीमा है (सर्वर smp CPU पर बेहतर) जबकि GPU लगभग वास्तविक समय का रूपांतरण कर सकता है।
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (हालांकि इसमें zero-shot वॉयस क्लोनिंग नहीं है, और ये Siri गुणवत्ता की आवाज़ें हैं, लेकिन यह cpu पर बहुत तेज़ है)।
- "मुझे निर्भरता संबंधी समस्याएं हो रही हैं" - बस docker का उपयोग करें, यह पूरी तरह से स्वतंत्र है और इसमें headless मोड है,
   अधिक जानकारी के लिए docker run कमांड के अंत में `--help` पैरामीटर जोड़ें।
- "मुझे कटे हुए ऑडियो की समस्या हो रही है!" - कृपया इस बारे में एक ISSUE बनाएं,
   हम हर भाषा नहीं बोलते और वाक्य विभाजन तर्क को बेहतर बनाने के लिए हमें उपयोगकर्ताओं की सलाह की आवश्यकता है।😊
- "इस ebook2videobook फ़ोल्डर का पथ बहुत लंबा है", या piper `Error processing file '.../phontab'` पर रुक जाता है?
   Piper अपना espeak-ng डेटा `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br> से पढ़ता है
   (Windows पर `python_env\Lib\site-packages\piper\espeak-ng-data`) और इसे 159 बाइट्स (Windows पर 229) से आगे नहीं खोला जा सकता,<br>
   इसलिए फ़ोल्डर का पथ खुद ही Linux/MacOS पर ज़्यादा-से-ज़्यादा 98 कैरेक्टर का, Windows पर 179 कैरेक्टर का होना चाहिए (एक नॉन-ASCII कैरेक्टर को 2 से 4 कैरेक्टर के बराबर गिना जाता है)।<br>
   लॉन्च स्क्रिप्ट हर बार स्टार्ट होने पर, कुछ भी इंस्टॉल करने से पहले इसकी जाँच करती हैं और किसी लंबे फ़ोल्डर में रुक जाती हैं, जो इंस्टॉल किया हुआ भी होता है।<br>
   फ़ोल्डर को किसी छोटे पथ पर ले जाएँ, इसके `python_env` और मॉडल भी इसके साथ ही चले जाएँगे (pip / pipx / Nix: फिर `E2V_HOME` को इसके नए पथ पर सेट करें)।

## ***** रोडमैप *****
- सभी विशेषताएं सार्वजनिक योगदान के लिए खुली हैं ⭐
- मॉडलों को बेहतर बनाने में हमारी मदद करने के लिए किसी भी समर्थित भाषा को बोलने वाले लोगों से कोई भी सहायता ⭐
- [x] रूपांतरण शुरू करने से पहले ब्लॉक/अध्यायों का पूर्वावलोकन
- [x] सूक्ष्म पाठ परिवर्तन के लिए रूपांतरित वाक्य के अनुसार संपादन
- [x] म्यूज़िक इंट्रो, इंटरल्यूड और एंडिंग जनरेट करें; इंटरल्यूड और एंडिंग में बदलाव करें
- [x] आवाज़, विराम, रुकावट और अधिक परिवर्तनों के लिए SML टैग एकीकरण
- [x] विभिन्न भाषाओं में -h -help पैरामीटर जानकारी
- [x] PDF / JPG / BMP / PNG / TIFF के लिए OCR स्कैनिंग
- [x] Notebooks फ़ोल्डर [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] चीनी पाठ विभाजन को शब्दों को न तोड़ने योग्य बनाना और विराम की समयबद्धता में सुधार करना [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] डॉकरफ़ाइल
- [x] डॉकर कंपोज़
- [x] पॉडमैन कंपोज़
- [x] कैगल नोटबुक
- [x] Google Colab नोटबुक
- [x] Audiobookshelf एकीकरण
- [x] ई-बुक अनुवाद विकल्प
- [x] आउटपुट प्रारूप विकल्प
- [x] मल्टीप्रोसेसिंग रूपांतरण
- [x] बैच ई-बुक फ़ोल्डर रूपांतरण
- [x] GPU डिवाइस पहचान
- [x] वॉयस क्लोनिंग अपलोड के लिए किसी भी बैकग्राउंड रेफ़रेंस ऑडियो को डीनोइज़ करें
- [x] कस्टम फ़ाइन - ट्यून मॉडल अपलोड

#### यूज़र के अनुरोध
- [ ] कम से कम xttsv2, fairseq, vits, piper के लिए यूरोपीय पुर्तगाली भाषा मॉडल जोड़ें (सहायता का स्वागत है)
- [ ] कम से कम xttsv2, fairseq, vits, piper के लिए सिंधी भाषा मॉडल जोड़ें (सहायता का स्वागत है)

#### टीटीएस इंजन
- [x] ड्रामाबॉक्स (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed ऑडियो / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] फिश - स्पीच/ फिश ऑडियो (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] हिग्स ऑडियो टीटीएस (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] माया1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5 - TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3 - TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] टिनी वोका (https://huggingface.co/n4ze3m/tiny-voca)
- [x] केल TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] लिब्रा-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), वेट CC BY-NC 4.0 (सिर्फ़ गैर-वाणिज्यिक उपयोग के लिए)
- [x] छोटू-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] चैटरबॉक्स (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] इंडेक्स - टीटीएस/ इंडेक्स टीटीएस2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] ब्रीज़ टीटीएस (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] कन्फ्यूशियस4 टीटीएस (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] डॉट्स टीटीएस (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT - SOVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] कोकोरो - टीटीएस (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] कुगेलऑडियो (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] मैग्पी टीटीएस (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] मॉस टीटीएस लोकल / नैनो (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / न्यूTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] पॉकेट टीटीएस (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] ग्रैडियम फोनॉन (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] सुपरटोनिक (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] पाइपर (https://github.com/rhasspy/piper)[cite: 1]
- [x] विट्स (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] फेयरसेक (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] टैकोट्रॉन2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] कछुआ (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] छाल (https://github.com/suno-ai/bark)[cite: 1]
- [x] आपका TTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] ऑर्फ़ियस - टीटीएस (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] स्पार्क - टीटीएस (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (audio.cpp पर KittenTTS Mini) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Readme अनुवाद
- [x] अरबी (आरा)
- [x] चीनी (zho)
- [x] अंग्रेज़ी (ENG)
- [x] स्पेनिश (SPA)
- [x] फ़्रेंच (FRA)
- [x] जर्मन (deu)
- [x] इटैलियन (ITA)
- [x] पुर्तगाली (POR)
- [x] पोलिश (POL)
- [x] तुर्की (TUR)
- [x] रूसी (RUS)
- [x] डच (nld)
- [x] चेक (ces)
- [x] जापानी (jpn)
- [x] हिन्दी (hin)
- [x] बंगाली (बेन)
- [x] हंगेरियन (HUN)
- [x] कोरियाई (कोर)
- [x] वियतनामी (VIE)
- [x] स्वीडिश (SWE)
- [x] फ़ारसी (फास)
- [x] योरुबा (योर)
- [x] स्वाहिली (SWA)
- [x] इंडोनेशियाई (ind)
- [x] स्लोवाक (SLK)
- [x] क्रोएशियाई (hrv)

#### 💻 OS संगतता
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (समर्थित नहीं है)
- [x] 🍎 मैक इंटेल x86
- [x] 🍎 एप्पल सिलिकॉन मैक
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## योगदान
कोई समस्या या पुल अनुरोध खोलने से पहले, [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md) पढ़ें: पायथन कोड सामान्यीकरण नियम,
शाखा और पुल अनुरोध वर्कफ़्लो, जीयूआई लीजेंड्स और रीडमी अनुवाद, एक टीटीएस इंजन जोड़ना, परीक्षण।

## बीटा परीक्षणों के लिए हार्डवेयर दान की तलाश है
हम अपने विकास का परीक्षण करने के लिए किसी भी प्रकार का हार्डवेयर स्वीकार करते हैं जैसे:
- Nvidia सपोर्टिंग cuda >= 11.8
- XPU इंटेल कार्ड
- ROCm AMD कार्ड ROCm को सपोर्ट करते हैं >=5.7
- लैपटॉप HP Fury G10/G11 या Dell 7780 I7 या I9

## क्रेडिट
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- टेक्स्ट-टू-स्पीच के लिए एक डीप लर्निंग टूलकिट, जिसका रिसर्च और प्रोडक्शन में खूब परीक्षण किया गया है।
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- तेज़ और लोकल न्यूरल टेक्स्ट-टू-स्पीच इंजन।
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2 के लिए ggml अनुमान कोड।
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Mini के लिए ggml इंफ़रेंस कोड।
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- ggml द्वारा संचालित, ऑडियो मॉडल के लिए एक ऑल - इन - वन, शुद्ध C++ अनुमान इंजन।
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Google Magenta का म्यूज़िक मॉडल, जिसका इस्तेमाल MusicGen के अलावा इंटरल्यूड्स के लिए किया जाता है (वेट्स CC BY 4.0)।

<a id="special-thanks"></a>
## विशेष धन्यवाद
सभी वित्तीय और कोड योगदानकर्ताओं के लिए, प्रत्येक योगदान और सुझाव E2V की गुणवत्ता में सुधार करने में मदद करता है।