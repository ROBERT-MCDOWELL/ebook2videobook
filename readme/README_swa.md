<a id="ebook2videobook"></a>
# 📚 Kitabu cha kielektroniki kuwa kitabu cha kusikiliza (E2V)
> [!NOTE]
**Hatua za mwanzo za utengenezaji: ebook2videobook hugeuza kitabu pepe kuwa filamu, tazama [Storyboard of the movie](#storyboard).**<br>
Inaanzia kwenye [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, ya Drew Thomasson na wachangiaji wake (Apache 2.0),<br>
na bado inafanya yote ambayo ebook2audiobook hufanya: kutoka kitabu pepe hadi kitabu cha sauti. Sehemu kubwa ya yaliyo hapa chini inaeleza hilo.<br>
Bado haipo kwenye PyPI wala Docker Hub: isakinishe kutoka hifadhi hii na utengeneze picha ya Docker kwenye kompyuta yako.

Kibadilishaji cha CPU/GPU kutoka E-Kitabu hadi kitabu cha sauti chenye sura na metadata<br/>
kwa kutumia injini za hali ya juu za TTS na mengi zaidi.<br/>
Inasaidia kupiga picha za sauti na lugha 1696!
> [!IMPORTANT]
**Zana hii imekusudiwa kutumika tu na vitabu pepe visivyo na DRM, vilivyopatikana kihalali.** <br>
Waandishi hawawajibikii matumizi mabaya yoyote ya programu hii au matokeo yoyote ya kisheria yanayotokana nayo. <br>
Tumia zana hii kwa uwajibikaji na kwa kufuata sheria zote zinazotumika.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Shukrani kwa watengenezaji wa ebook2videobook wanaosaidia!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Kimbia katika eneo lako
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)Maelekezo
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Endesha kwa Mbali
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Kiolesura cha GUI
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Bofya ili kuona picha za GUI ya Wavuti</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Onyesho

**Onyesho la Sauti Mpya ya Chaguo-msingi**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Maonyesho Zaidi</summary>

**Sauti ya ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Sauti ya Siku ya Mvua**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Sauti ya Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Sauti ya David Attenborough** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Mfano**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Jedwali la Yaliyomo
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
## Vipengele
- 🔧 **Injini za TTS zinazotumika**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Badilisha miundo mingi ya faili**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Eneo la Maandishi** ili kubadilisha moja kwa moja maandishi mafupi kuwa sauti
- 🔍 **Uchanganuzi wa OCR** kwa faili zenye kurasa za maandishi kama picha
- 🔊 **Maandishi-kwa-usemi ya ubora wa juu**, kutoka karibu wakati halisi hadi sauti karibu halisi
- 🗣️ **Unakili wa sauti wa hiari** kwa kutumia faili yako mwenyewe ya sauti
- 🌐 **Inatumia lugha 1696** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Rafiki kwa rasilimali ndogo** — inaendeshwa kwa **2 GB RAM / 1 GB VRAM (kima cha chini)**
- 🎵 **Miundo ya matokeo ya kitabu cha sauti**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 **Filamu ya kitabu pepe** (`mp4`), inayotengenezwa pamoja na kitabu cha sauti: picha za shoti zikisogea polepole, au zikihuishwa na modeli ya video huku midomo ikifuata sauti (GPU), sauti, sura na manukuu ([see below](#storyboard))
- 🧠 **Lebo za SML zinaungwa mkono** — udhibiti wa kina wa mapumziko, vituo, ubadilishaji wa sauti na zaidi ([see below](#sml-tags-available))
- 🧩 **Modeli maalum ya hiari** kwa kutumia modeli yako uliyofunza mwenyewe (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Modeli za mipangilio iliyowekwa awali zilizoboreshwa** zilizofunzwa na Timu ya E2V<br/>
     <i>(Wasiliana nasi ikiwa unahitaji modeli za ziada zilizoboreshwa, au ikiwa ungependa kushiriki zako kwenye orodha rasmi ya mipangilio iliyowekwa awali)</i>


<a id="hardware-requirements"></a>
##  Mahitaji ya Maunzi
- RAM 2GB chini, 8GB inapendekezwa.
- VRAM 1GB chini, 4GB inapendekezwa.
- Uboreshaji umewezeshwa ikiwa unaendeshwa kwenye windows (Docker pekee).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, Rocm, JETSON
- MPS (CPU ya Apple Silicon)

*<i> Injini za kisasa za TTS ni polepole sana kwenye CPU, kwa hivyo tumia TTS za ubora wa chini kama YourTTS, Tacotron2 n.k.</i>

<a id="supported-languages"></a>
## Lugha Zinazoungwa Mkono
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Miundo ya eBook Inayoungwa Mkono
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Matokeo bora**: `.epub` au `.mobi` kwa utambuzi wa sura kiotomatiki

<a id="output-and-process-formats"></a>
## Miundo ya Matokeo na uchakataji
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Muundo wa uchakataji unaweza kubadilishwa katika lib/conf.py

## Lebo za SML zinazopatikana
- `[break]` — ukimya (anuwai nasibu **0.3–0.6 sec.**)
- `[pause]` — ukimya (anuwai nasibu **1.0–1.6 sec.**)
- `[pause:N]` — pumziko maalum (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — badilisha sauti kutoka ile ya chaguo-msingi au iliyochaguliwa kwenye GUI/CLI. `[voice:none]...[/voice]` — sauti ya ndani ya modeli, ikiwa ipo
- `[prompt]...[/prompt]` — maandishi hayasomwi, ni prompt ya picha ya filamu, na ya mwendo wake. `[prompt:N]...[/prompt]` — vivyo hivyo, kwenye skrini kwa **sekunde N**
- `[emotion:sadness]...[/emotion]` — Zonos2 na Zonos3 pekee: hisia kwa ajili ya kifungu (furaha, huzuni, chukizo, hofu, mshangao, hasira, nyingine, isiyo na upendeleo; Zonos3 pia utulivu, mkanganyiko) au mchanganyiko kama vile `[emotion:sadness=0.7,neutral=0.3]`; injini nyingine huipuuza

**Angalia repo yetu nyingine iliyojikita katika kuongeza SML kiotomatiki katika eBook yako -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Kabla ya kutuma tatizo la usakinishaji au hitilafu, tafuta kwa makini katika KICHUPO cha matatizo yaliyofunguliwa na yaliyofungwa<br>
ili kuhakikisha tatizo lako halipo tayari.**

>[!NOTE]
**Muundo wa EPUB hauna muundo wowote wa kawaida kama vile sura ni nini, aya, dibaji n.k.<br>
Kwa hivyo unapaswa kwanza kuondoa kwa mkono maandishi yoyote ambayo hutaki kubadilishwa kuwa sauti.**


<a id="instructions"></a>
### Maelekezo
1. **Nakili (clone) hazina**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Sakinisha / Endesha ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Kumbuka kwa watumiaji wa MacOS: homebrew husakinishwa ili kusakinisha programu zinazokosekana.</i>
     
   - **Kizinduzi cha Mac**  
     Bofya mara mbili `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     au
     Bofya mara mbili `ebook2videobook.cmd`

     <i>Kumbuka kwa watumiaji wa Windows: scoop husakinishwa ili kusakinisha programu zinazokosekana bila ruhusa za msimamizi.</i>
   
1. **Fungua Programu ya Wavuti**: Bofya URL iliyotolewa kwenye terminal ili kufikia programu ya wavuti na kubadilisha eBooks. `http://localhost:7860/`
2. **Kwa Kiungo cha Umma**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (OS zote, mara moja tu baada ya kufungwa na kwa kutumia python ya folda yake ya python_env)

> [!IMPORTANT]
**Ikiwa hati itasimamishwa na kuendeshwa tena, unahitaji kuonyesha upya kiolesura chako cha GUI cha gradio<br>
ili kuruhusu ukurasa wa wavuti uunganishe upya kwa soketi mpya ya muunganisho.**

<a id="pip-install"></a>
### Sakinisha kwa kutumia pip / pipx
Njia nyingine ya kusakinisha na kuzindua ebook2videobook, bila kunakili hifadhi: pip husakinisha amri ya `ebook2videobook`<br>
(OS zote, python yoyote 3.8 na kuendelea). Hifadhi iliyonakiliwa pamoja na hati zake za uzinduzi zilizo hapo juu zinaendelea kufanya kazi kwa njia ileile.

1. **Sakinisha amri** kutoka hifadhi hii (bado haipo kwenye PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   au yenye uv
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   au kwa pip
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Sakinisha / Endesha ebook2videobook**, ukitumia machaguo yale yale kama yale ya hati za uzinduzi:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Ikiwa amri haipatikani (folda ya hati za pip haipo kwenye PATH yako): `python -m ebook2videobook`

- Ufunguzi wa kwanza hunakili ebook2videobook kwenye `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` kwenye Windows) na kuiweka hapo<br>
  kwa kutumia hati yake ya uzinduzi, kama vile `./ebook2videobook.command` au `ebook2videobook.cmd` ingefanya.
- Ili utumie folda nyingine, weka `E2V_HOME` kabla ya ufunguzi wa kwanza na uendelee kuiweka kwa ajili ya ufunguzi unaofuata<br>
  (yaani `export E2V_HOME=/data/ebook2videobook` kwenye Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` kisha terminali mpya kwenye Windows).<br>
  Fanya njia yake iwe fupi: Herufi 98 zaidi kwenye Linux/MacOS, 179 kwenye Windows, angalia [Common Issues](#common-issues).
- Folda hiyo ni folda ya kawaida ya ebook2videobook: `./ebook2videobook.command` (`./e2v.sh`) na `ebook2videobook.cmd` (`e2v.cmd`) pia zinafanya kazi ndani yake.
- Ikiwa folda hiyo tayari ina kitabu cha kielektroniki kilichonakiliwa au kupakuliwa, kinazinduliwa jinsi kilivyo na pip haikibadilishi kamwe.
- Njia za kulinganisha zilizotolewa kwa `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` na `--output_dir`<br>
  husomwa kutoka kwenye folda ambapo unaandika amri.
- Hakuna haja ya kulemaza venv yako au conda env: ebook2videobook daima hufanya kazi katika `python_env` yake mwenyewe.
- **Docker**: `ebook2videobook --script_mode build_docker` (kwa hiari pamoja na `--docker_mode compose` au `--docker_mode podman`)<br>
  hujenga picha kutoka kwenye folda hiyo. Endesha amri za `docker run` / `docker compose` zinazochapishwa kutoka kwenye folda hiyo pia:<br>
  `./ebooks`, `./audiobooks`... zao huwekwa na mafaili ya kuunganisha yanahusiana nayo. Picha inachukua machaguo yaleyale,<br>
  yenye njia ndani ya kontena (`/app/...`), angalia [Docker](#docker).
- **Sasisho**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` au `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Ufunguzi unaofuata unasasisha mafaili ya programu na kuhifadhi `python_env`, miundo, sauti, vitabu vya sauti na kitu chochote ulichoweka kwenye folda.
- **Ondoa**: `pip uninstall`, `pipx uninstall` au `uv tool uninstall` pekee huondoa tu amri:<br>
  folda na gigabaiti zake za modeli hubaki. Ondoa ebook2videobook kwa kutumia amri yenyewe kwanza:
  1. Ondoa vitabu vyako vya sauti kutoka kwenye folda ndogo ya `audiobooks` ya folda: kila kitu kilicho kwenye folda kinafutwa.
  2. `ebook2videobook --uninstall`<br>
     Inatumia programu ya kuondoa ya folda, ambayo inakuomba uthibitishe kisha inaondoa njia za mkato, programu ambazo iliweka<br>
     (imeorodheshwa katika `.installed`) na maudhui ya folda, kisha inafuta folda hiyo.
  3. Tumia amri inayochapisha mwisho ili kuondoa `ebook2videobook` yenyewe, ambayo inategemea jinsi ulivyoifunga:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` au `pip uninstall ebook2videobook`.
  4. Ikiwa ulijenga picha za Docker: `docker rmi ebook2videobook:<tag>` na `docker volume rm e2v_venvs`<br>
     (pamoja na Podman: `podman rmi localhost/ebook2videobook:<tag>` na `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Matumizi ya Msingi
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (mifumo yote ya uendeshaji)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Njia ya faili yako ya eBook
  - **[--voice]**: Njia ya faili ya unakili wa sauti (hiari)
  - **[--language]**: Msimbo wa lugha katika ISO-639-3 (yaani: ita kwa Kiitaliano, eng kwa Kiingereza, deu kwa Kijerumani...).<br>
    Lugha ya chaguo-msingi ni eng na --language ni hiari kwa lugha ya chaguo-msingi iliyowekwa katika ./lib/lang.py.<br>
    Misimbo ya herufi 2 ya ISO-639-1 pia inaungwa mkono.


<a id="example-of-custom-model-zip-upload"></a>
###  Mfano wa Kupakia Modeli Maalum kwa Zip
  (lazima iwe faili ya .zip yenye faili za lazima za modeli. Mfano wa XTTSv2: config.json, model.pth, vocab.json na ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Kumbuka: ref.wav ya modeli yako maalum ndiyo sauti inayochaguliwa kila mara kwa ubadilishaji</i>
     
- **<custom_model_path>**: Njia ya faili ya `model_name.zip`,
      ambayo lazima iwe na (kulingana na injini ya tts) faili zote za lazima<br>
      (angalia ./lib/models.py).

<a id="storyboard"></a>
### Storyboard ya filamu
Kutoka kitabu pepe hadi filamu: LLM husoma kitabu pepe chote na kuandika
   1. **mazungumzo yake**: nani anasema kila mstari, na ni maneno gani hasa. Mistari ipo pale ambapo kitabu pepe kina alama za nukuu au vistari, katika lugha yoyote na pia kinapotafsiriwa; msomaji wa [E2A-SML](https://github.com/DrewThomasson/E2A-SML) hutambua nani anaisema.
      Mengine yote ni masimulizi (sauti ya nje ya picha).
      LLM haisomi kila lugha kwa ubora sawa: unaarifiwa isipompata mtu kwa theluthi moja ya mistari au zaidi. Haiwezi kujua jina linapokuwa si sahihi, angalia baadhi yake.
   2. **wahusika wake**, kila mmoja na karatasi yake: majina, nafasi, jinsia, umri, mwonekano, tabia, sauti, na yupi anasimulia hadithi, ikiwa yupo.
      Huanza na wale wanaozungumza. Asiyezungumza kamwe huwepo ikiwa kitabu kinamtaja mara nyingi au kinamwonyesha zaidi ya mara moja. Majina ya wengine hutajwa orodha inapokamilika: picha bado inaweza kuwaonyesha, bila karatasi wala picha ya uso.
      Umri ni ule kinachosema kitabu, la sivyo ule unaoelekea zaidi kutokana na kinachosimuliwa: mvulana aliye shuleni, mama wa mabinti watu wazima. Sauti na picha ya uso huchaguliwa kwa kuufuata: urekebishe kwenye karatasi usipokuwa sahihi.
   3. **muhtasari wake**: matukio, kila moja na kinachotokea ndani yake, mahali pake na jinsi panavyoonekana, wakati, hali ya hisia, nani yupo na jinsi linavyoigizwa:
      kila mtu yuko wapi, wanafanya nini. Mazungumzo marefu mahali pamoja hukatwa kuwa matukio ya takriban dakika 4, filamu huenda kutoka moja hadi lingine bila kukatika.
      Sema filamu iwe ya dakika ngapi: kile ambacho hadithi inakihitaji kidogo zaidi huachwa, matukio mengine hufupishwa, kama mtayarishaji anavyofanya na riwaya.
      Kinachobaki ni kwa maneno ya kitabu pepe chenyewe, hakuna kinachoandikwa upya. Kwa chaguo-msingi kitabu pepe chote hubaki.
   4. **hati yake ya filamu**: shoti za kila tukio linalobaki: nani anaonekana, fremu na tunachokiona maneno yanaposikika. Shoti huchukua takriban sekunde 6, hadi 10 isipokuwa sentensi moja iwe ndefu zaidi.
      Maandishi hukatwa pale ambapo sauti, sentensi au aya inaishia, kamwe si na LLM. Anayezungumza hutokana na mazungumzo: kila shoti ina mzungumzaji mmoja kwa wingi zaidi, na sauti yake yenyewe.

**Aina ya kitabu pepe** husema jinsi kinavyosomwa: orodha iliyo kando ya **Storyboard**, au `--ebook_type`. Mwongozo hauna wahusika, riwaya haina hatua za kufuata.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Insha na kitabu pepe cha kiufundi hazina mistari ya kuzungumzwa, hata zinapomnukuu mtu. Bado unaweza kuongeza mhusika kwa ✚. Picha zake hazionyeshi chochote cha kusoma: modeli ya picha haiandiki neno, nambari wala fomula kwa usahihi.
Aina ni ya kitabu pepe chote, si ya sura moja: wahusika wake na mahali pake ni vilevile kila sehemu. Orodha huhifadhi chaguo lako kwa kitabu pepe kinachofuata. Kwa aina nyingine kitabu pepe husomwa tena, kilichofungwa tu ndicho hubaki; katika insha au kitabu pepe cha kiufundi wahusika wa awali huachwa nje ya filamu, hurudi kwa aina iliyo na wahusika.
Mradi uliotengenezwa kabla ya kuwepo kwa aina ni riwaya, hausomwi tena.

Kisha, bila LLM, kila mhusika anayezungumza hupata **sauti** kutoka `voices/` ya umri na jinsia yake, kwa maneno yake tu: `said Alice` hubaki kwa sauti ya nje ya picha, ambayo ina sauti ya kitabu cha sauti.
Mhusika anayesimulia hadithi na sauti ya nje ya picha ni mtu yuleyule: hupata sauti ya umri na jinsia yake ikiwa hukumpa yoyote.
Injini zote za TTS zinafanya kazi, zile zinazonakili sauti hutoa matokeo bora zaidi.

Kisha modeli ya picha huchora **picha zake**, kwenye kompyuta hii: moja ya kila mhusika na mahali, na kutokana nazo moja ya kila shoti, ili uso, nguo na chumba vibaki vilevile kutoka shoti moja hadi nyingine, vikionekana kwa ukaribu ambao fremu inasema.
LLM huandika kwa Kiingereza kile ambacho modeli ya picha husoma.

Mwishowe **filamu** hutengenezwa pamoja na kitabu cha sauti, `<audiobook name>.movie.mp4` kando yake: picha ya kila shoti maneno yake yanaposomwa, kwa zoom au pan ya polepole, sauti, sura na manukuu, ambayo pia yamo katika `<audiobook name>.movie.vtt`.
Haihitaji GPU.

Ukiwa na GPU ya GB 12 au zaidi, modeli ya video inaweza **kuzihuisha shoti**, kila moja kutokana na picha yake: mhusika anayeonekana akizungumza husema maneno yake, midomo yake ikifuata sauti yake, akitulia msimulizi anapoendelea (`said Alice`), na shoti nyingine husogea kama LLM ilivyoandika: ishara ya mkono, majani, mwanga.

Jinsi ya kuitumia:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     **Storyboard** ikiwa na tiki, unaweza kuchagua tu umbizo la towe lenye video: `mp4`, `mov` au `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Mtindo ni wa sinema, uhuishaji wa 3D, katuni, mwingine wowote wa orodha, au maneno yako mwenyewe kwa Kiingereza. Kiotomatiki: LLM huchagua unaokifaa kitabu.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, modeli ya picha na ukubwa ni vilevile kwa zote: LLM husoma kitabu pepe chote, mhusika huchorwa na modeli moja, na filamu ina ukubwa mmoja.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Urefu ni makadirio, herufi 13 kwa sekunde na sekunde moja ya ukimya kati ya shoti mbili: sauti ya polepole hufanya filamu iwe ndefu zaidi.
     Sentensi nzima huondolewa, kamwe si sehemu yake, na hakuna kinachoandikwa mahali pake: soma kilichobaki cha tukio lenye umuhimu, LLM ndogo inaweza kuacha kitu ambacho sentensi ya baadaye inakizungumzia.
     Kilichoachwa nje hakisomwi, hakichorwi wala hakimo kwenye kitabu cha sauti, lakini hubaki kwenye faili ya mradi: kirudishe wakati wowote utakapotaka, 🡆 kisha hutengeneza tu kinachokosekana.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ huongeza mhusika na 🗑 humfuta. Usomaji mwingine unaweza kumpata tena: badala yake ondoa tiki kwenye **In the movie** ili kumwacha nje kabisa.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Bado unaweza kuwarekebisha. Ili mmoja asomwe tena, 🗑 kisha ⇄.
     Dondosha **picha yako ya mhusika** kwenye karatasi yake, naye atakuwa na mwonekano huo katika filamu yote: tazama **Picha zako** hapa chini.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     **Mahali** pa tukio ni pale linapotokea, kama seti ya filamu. Matukio yote yenye mahali pamoja hushiriki mwonekano wake na picha yake: rekebisho, au picha yako mwenyewe ya mahali hapo, huyabadilisha yote.
     Chagua mahali pengine, au andika papya, ili kuhamisha tukio hili tu.
     **How it is played** ni unachowaomba waigizaji: iandike kwa njia yako, kisha ⇄ ya tukio hutengeneza shoti zake tena kutokana nayo.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     Maandishi ya kitabu pepe yanaweza kuwa **prompt** badala ya usemi: chagua 🎬 **Prompt** kama sauti ya shoti yake. Maandishi yake basi ndiyo picha inachoonyesha, na jinsi inavyosogea, kwa sekunde utakazochagua, na hakuna anayeyasoma.
     Katika kitabu pepe chenyewe, au katika sura zake kwenye kiolesura, `[prompt]...[/prompt]` kuzunguka maandishi hufanya vivyo hivyo, pia kuzunguka yale unayoongeza: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM huyatafsiri tu kwa Kiingereza.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Kitabu cha sauti kina ukimya uleule, manukuu hayana chochote hapo.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Mhusika au mahali pana picha moja kwa kila mtindo ambamo anaonekana au panaonekana, kwa mwonekano uleule na maneno yaleyale. Picha zako mwenyewe hubaki kama zilivyo katika kila mtindo.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Filamu ikishatengenezwa, ✎ ina vyote viwili kwa shoti ya sentensi hiyo: ✔ huvihifadhi, ⇄ hutengeneza shoti hii tena.
     ✔ bila badiliko ni jaribio jingine.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Kila kitu ni kama kilivyokuwa kwa sura nzima: sauti zake, mipangilio ya injini ya TTS ilipobadilishwa, chochote kilichopo sasa kwenye ukurasa mkuu, na mtindo wake.
     Picha haichorwi tena.
   - **Hali isiyo na kiolesura**: karatasi zilezile zimo kwenye faili ya mradi, `<ebook name>.story.json`
     Chaguo la `--story` linahitaji `--output_format` yenye video: `mp4` (chaguo-msingi), `mov` au `webm`.
     1. Kuandika nani anasema kila mstari na kuishia hapo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Katika `"dialogue"`, rekebisha `"speaker"` ya mstari: mhusika, jina jipya, `"?"` kwa mtu asiye na jina, au tupu kwa msimulizi. Ongeza `"locked": true` ili kuuhifadhi kitabu pepe kinaposomwa tena.
        Acha `"chapter"` yake na `"spans"` yake, zinazosema mstari uko wapi kwenye maandishi. Matukio yakishakuwepo, mzungumzaji aliyerekebishwa kwenye shoti hubadilisha mstari wake pia, na kinyume chake.
        Kisha kuandika wahusika:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Hariri faili: `"locked": true` humhifadhi mhusika kama alivyo, `"keep": false` humwacha nje, `"narrator": true` ndiye anayesimulia hadithi (hakuna: sauti ya nje ya picha).
        `"name"` tu ndiyo inahitajika, hivyo unaweza pia kuandika faili mwenyewe kabla ya kuendesha mara ya kwanza.
     3. Kuandika matukio na kile filamu inachochukua kutoka kwayo, na kuishia hapo. `--movie_length` ni dakika ngapi filamu huchukua, takriban, `0` au bila chochote ni kitabu pepe chote:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Kila tukio lina `"outline"` yake: `keep`, `shorten` au `leave_out`, na `"weight"` yake, yaani kile hadithi inachopoteza bila hilo: `main`, `useful` au `extra`.
        Urefu mwingine hutengeneza muhtasari upya, uleule huuacha kama ulivyourekebisha.
        `"outline_locked": true` huhifadhi chaguo lako urefu uwao wote. Katika tukio la kufupishwa, `"keep": false` huacha shoti nje. Bila yoyote, LLM huzichagua.
        `"movie_length"` kwenye faili ni sawa na chaguo hilo la amri.
     4. Kuandika shoti na kuishia hapo. Maandishi yaliyokwisha kusomwa hayasomwi tena. Hati ya filamu pia huandikwa ili isomwe, kando ya faili ya mradi: `<ebook name>.fountain`.
        Rekebisho hufanywa kwenye faili ya mradi, si hapo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Hariri matukio: `"locked": true` huhifadhi moja kama lilivyo. Maandishi ya shoti yamo katika `"sentences"` yake, moja kwa kila mstari: hamisha mstari hadi shoti iliyotangulia au inayofuata ili kubadilisha inapoanzia, nakili shoti na ugawe mistari yake ili kuikata mara mbili.
        `"kind"` ni `narration`, `speech`, `thought` au `prompt`, `"speaker"` mhusika au `"?"` kwa mtu mwingine, `"spoken"` maneno anayosema mhusika huyu tu, bila `said Alice` ya msimulizi (tupu: maandishi yote).
        Hakuna anayesoma `prompt`, maandishi yake ndiyo picha inachoonyesha, kwa `"seconds"` yake (1 hadi 60, bila hiyo 4 hadi 8 kulingana na urefu wa maandishi yake).
     6. Kuchagua sauti na kuishia hapo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Hariri `"voices"`: `"file"` ni sauti ya `voices/` (`eng/child/female/DaisyStudious.wav`), faili ya sauti iliyo kando ya faili ya mradi au njia ya nyingine yoyote, ikisafishwa kama ile ya `--voice`.
        Tupu: husomwa na sauti ya nje ya picha, yaani ingizo lenye jina `""`. `"locked": true` huihifadhi umri au jinsia ya mhusika inapobadilika.
        `"narrate_speeches": false` huacha nje kile ambacho sauti ya nje ya picha husema ndani ya usemi (`said Alice`): hapo maneno ya wahusika tu ndiyo husikika.
        `"narrate": false` huacha nje masimulizi yote.
     8. Kuchora wahusika na mahali (`--story_step looks`), kisha shoti (`--story_step images`). `--image_style` huchagua mtindo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` huzipa baadhi ya sura kitu kingine: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Nambari ni `"chapter"` za matukio, thamani ni zile za `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` na `--ambience_volume`.
        Kisichokuwepo hapo ni kama filamu.
        Mhusika au mahali pana picha yake katika mitindo hii kwenye `"styled"` yake.
     9. Picha ziko kando ya faili ya mradi, katika `<ebook name>.story_pictures/`. Kila mhusika, mahali na shoti ina `"picture"` yake:
        `"text"` ni kile modeli ya picha inachosoma kutoka kwayo (mtindo, mwonekano, mahali na `"light"` ya tukio huongezwa kwenye shoti), `"seed"` nambari nyingine kwa picha nyingine, `"file"` inaweza kuwa picha yako mwenyewe, `"locked": true` huhifadhi iliyopo.
        Kile tu ambacho rekebisho hubadilisha ndicho huchorwa tena: mwonekano mpya wa Alice, na shoti ambamo anaonekana.
        Ili kutoa picha yako ya mhusika au ya mahali kabla ya hapo, njia ya faili inatosha: `"picture": "alice.jpg"`, kando ya faili ya mradi.
     10. Iendeshe tena bila `--story_step` kwa kitabu cha sauti na filamu yake, au kwa hatua zote kwa pamoja. `--movie_size` ni `480p`, `720p`, `1080p` au `none` kwa kitabu cha sauti peke yake, `--image_model none` huacha picha nje, na hivyo filamu pia:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` huhuisha shoti ambamo mhusika anaonekana akizungumza, `all` nyingine pia. Kila shoti ina `"motion"` yake:
         `"mode"` ni `auto`, `speaks`, `moves` au `still`, `"text"` kinachosogea, kwa Kiingereza (tupu: LLM hukiandika), `"seed"` nambari nyingine kwa jaribio jingine.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Itoe kwa `--story_step images` pia, ili kusoma na kurekebisha maandishi haya kabla ya filamu. Kilichobadilika tu ndicho hutengenezwa tena:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` huweka muziki chini ya sauti, `ambience` milio ya mahali, `all` vyote viwili. Itoe kwa `--story_step sounds` ili kuviandika na kuvitengeneza, kisha kuishia hapo.
         Kila tukio lina `"music"` yake na `"ambience"` yake: `"text"` ni kile modeli ya sauti inachosoma, kwa Kiingereza, `"seed"` nambari nyingine kwa toleo jingine, `"file"` inaweza kuwa faili yako mwenyewe, `"on": false`, au `"music": false` tu, huiacha nje.
         `"music_style"`, `"music_volume"` na `"ambience_volume"` (asilimia) ni za filamu yote, kama `--music_style`, `--music_volume` na `--ambience_volume`, `"chapter_options"` huipa sura nyingine: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: hupakuliwa inapotumika mara ya kwanza (GB 2.7 kwa iliyo ndogo zaidi) na kuendeshwa na llama.cpp kwenye GPU yako, au polepole kwenye CPU. `--llm_model` huchagua nyingine, pia faili yoyote ya `.gguf`.
     Kwenye Mac yenye CPU ya Intel llama.cpp haina kifurushi: hukusanywa mara ya kwanza, dakika 5 hadi 30, kwa `cmake` ambayo e2v husakinisha na kikusanyaji cha macOS (`xcode-select --install`).
     LLM ni ya polepole kwenye kompyuta hizi, hasa zenye RAM ya GB 8: kompyuta nyingine inaweza kuwa seva yake, tazama hapa chini.
   - **Picha zako** za wahusika na mahali, JPEG, PNG au WebP: LLM hutazama kila moja na kuandika inachokiona, na maneno haya, si yale ya karatasi, ndiyo yamo kwenye prompt ya kila shoti yenye mhusika huyu au mahali hapa.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` huchukua uso na nywele kutoka picha yako ya mhusika, na ina maneno tu kwa nguo na mahali.
     Uso mmoja unaotazama kamera, usio mbali sana, hufanya kazi vizuri zaidi. Ili kuona, LLM inahitaji faili moja zaidi, inayopakuliwa mara ya kwanza (GB 0.7 kwa iliyo ndogo zaidi). Faili yako ya `.gguf` inahitaji faili yake ya `mmproj` kando yake, seva yako mwenyewe inahitaji modeli inayosoma picha: bila hivyo, maneno ya karatasi hutumiwa na unaarifiwa.
   - **Seva yako mwenyewe ya LLM** (Ollama, LM Studio, vLLM, API ya wingu...): `--llm_url`, kwa kiolesura cha wavuti pia. Maandishi ya kitabu pepe, na picha zako za wahusika na mahali, hutumwa kwa seva hiyo.
     Modeli yake ya kwanza hutumiwa, `--llm_model` huchagua nyingine. Ufunguo wa API huwekwa kwenye mazingira ya mfumo tu, kamwe si kwenye mstari wa amri wala kwenye kiolesura: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Modeli ya picha**: `--image_model`, hupakuliwa inapotumika mara ya kwanza. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), GB 16) kwa GPU ya GB 12 au zaidi huhifadhi nyuso, nguo na mahali.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), GB 5.5) kwa GPU ndogo zaidi au CPU ni rahisi zaidi.
     Huhifadhi uso na nywele za kila mhusika, kutoka picha ya uso iliyoichora au kutoka picha yako, kwa [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (GB 2.6 zaidi): chora picha ya uso tena hadi uipende, shoti zote huifuata.
     Nguo na mahali hufuata tu mwonekano ulioandikwa, na vivyo hivyo watu wawili wanaoonekana kwa mbali, na watatu au zaidi kwenye shoti: nyuso zao zingechanganyika.
     Kicheko au kilio huwa hafifu zaidi uso unapohifadhiwa. Kwenye CPU ya viini 4 picha huchukua takriban sekunde 30 nayo na dakika 1.5 hadi 4 kwa `flux2-klein`: tumia GPU kwa riwaya nzima.
   - **Filamu**: `--movie_size`, 720p kwa chaguo-msingi. Kwenye CPU ya viini 4 hutengenezwa takriban mara 6 kwa kasi kuliko urefu wake, `1080p` kwa nusu ya kasi hiyo. Saa moja ni takriban GB 0.5, na kiasi hichohicho kwenye folda ya ubadilishaji, ili kurekebisha sentensi bila kutengeneza yote tena.
     Ukingo mtupu uliobaki kuzunguka mchoro hukatwa. Picha zina upana wa takriban pikseli 1024: `1080p` ni filamu laini zaidi, si kali zaidi. Shoti za tukio zilizo fupi kuliko sekunde 2 hushiriki picha.
   - **Mwendo**: `--movie_motion`, hakuna kwa chaguo-msingi. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (GB 24 za kupakua) kwa wahusika wanaozungumza, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (GB 25) kwa shoti nyingine, kwenye GPU ya GB 12 au zaidi, na RAM ya GB 32: husoma sauti na maandishi kwa modeli ya GB 18, ambayo huhamia kwenye diski kumbukumbu inapopungua.
     Kwenye CPU inafanya kazi lakini huchukua takriban saa moja kwa kila sekunde ya filamu.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Usemi huchukua angalau sekunde 4.7 kwa modeli, hata neno moja tu. Shoti isiyoweza kutengenezwa hubaki na zoom yake ya polepole, filamu haisimami kamwe kwa sababu yake.
     Huzungumza vizuri zaidi kukiwa na mtu mmoja kwenye picha: wakiwa wawili, yule mwingine anaweza kusogeza midomo yake pia, chagua `still` au `moves` kwa shoti hii.
   - **Sauti**: `--movie_sound`, hakuna kwa chaguo-msingi. Muziki hutoka kwenye modeli ya vipande vya muziki vya kati (`--interlude_model`), kulingana na hali ya hisia ya tukio: matukio ya sura moja yenye hali ileile hushiriki mmoja.
     Mazingira ya sauti hutoka kwa [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (GB 4.5 za kupakua), kulingana na mahali pake na wakati wake. Vyote viwili hushuka kabla ya mtu kuzungumza na kurudi baadaye, na huacha nafasi kwa kipande cha muziki cha kati.
     Katika tukio refu muziki hupumzika mara kwa mara. Kwenye CPU ya viini 4 hesabu takriban dakika 2 kwa kila kimoja, kilekile hutengenezwa mara moja.
     Filamu tu ndiyo inavyo, kitabu cha sauti hubaki kama kilivyo. Vimo katika `<ebook name>.story_sounds/`. Sauti isiyoweza kutengenezwa huachwa nje, filamu haisimami kamwe kwa sababu yake.

### Mwongozo wa Kina wenye Orodha ya Vigezo Vyote Vinavyoweza Kutumika
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (mifumo yote ya uendeshaji)
     ```bash
     ebook2videobook --help
     ```
   - **Au kwa mifumo yote ya uendeshaji**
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

KUMBUKA: katika hali ya gradio/gui, ili kughairi ubadilishaji unaoendelea, bonyeza tu [X] kutoka kwa kipengele cha upakiaji wa eBook.
KIDOKEZO: ikiwa inahitaji pumziko zaidi, ongeza '[pause:3]' kwa sekunde 3 n.k.

<a id="docker"></a>
### Docker
1. **Nakili (clone) hazina**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Jenga kontena**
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
4. **Endesha kontena:**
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
- KUMBUKA: MPS haipatikani ndani ya Docker kwa hiyo lazima CPU itumike
- KUMBUKA: Kiasi kilichotajwa `e2v_venvs` kinahifadhi injini za TTS zilizosakinishwa katika venv yao wenyewe (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS n.k.)
  kati ya uendeshaji mmoja wa kontena na mwingine, kwa hiyo hazisakinishwi upya kila mara. Ili kuziweka upya: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Zana
Zana zinazojitegemea, zinazoendeshwa kwa Python ya e2v yenyewe (`python_env`, inayoundwa e2v inapozinduliwa mara ya kwanza).

<a id="preload-models"></a>
### Pakua modeli mapema kwa usakinishaji nje ya mtandao: `tools/preload_models.py`
Hupakua kila modeli ambayo e2v hutumia (injini za TTS na matoleo yake yaliyoboreshwa, ubadilishaji wa sauti, stanza, pyannote, demucs,
kitenganishi cha sauti, vipande vya muziki vya kati, LLM, modeli ya picha na modeli za video za storyboard, vifurushi vya argos-translate, data ya tesseract, jieba, na sauti) kwenye folda moja iliyopangwa
sawasawa na `./models`, kwa mfano kifaa cha USB. Kwenye kompyuta isiyo na mtandao, nakili folda hiyo kwenye `./models` ya e2v
na folda ya `voices` iliyoandikwa kando yake kwenye `./voices` ya e2v.
Kila kazi iliyokamilika hurekodiwa katika `<models_dir>/.e2a_downloads.json`: kuendesha tena huruka kilichokamilika na huanza
upya kilichokatizwa (ctrl-c, programu kuanguka, kifaa kuchomolewa) baada ya kufuta faili zake ambazo hazijakamilika.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` huorodhesha kazi na hali zao (imekamilika, imekatizwa, inasubiri) bila kupakua chochote.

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
### Tafsiri vitabu pepe nje ya e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Hutafsiri faili za EPUB/AZW3, folda nzima (`-r` kwa folda zake ndogo) au orodha ya njia (`@list.txt`)
kuwa vitabu pepe vilivyotafsiriwa, nje ya mtandao, kwa programu-jalizi ya calibre ya Argos Translate inayokuja ndani ya
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Inajitegemea kutoka kwa ubadilishaji wa kitabu cha sauti: huandika vitabu pepe tu.
Inahitaji calibre (ambayo e2v tayari inaihitaji) na huendeshwa kwa `python_env` na vifurushi vya argos-translate vya e2v:
jozi ya lugha ambayo e2v tayari inaitumia haipakuliwi tena, inayokosekana hupakuliwa inapotumika mara ya kwanza.
Programu-jalizi husakinishwa inapotumika mara ya kwanza kwenye wasifu wa calibre wa e2v yenyewe (`./run`), calibre yako haiguswi.
`--to fra,ara,spa` hutafsiri katika lugha kadhaa kwa wakati mmoja, kitabu pepe kimoja kwa kila lugha, na `--to all` katika kila
lugha ambayo chanzo kinaifikia (`--from`, la sivyo lugha ya kila kitabu; kwa `--no_download` ni jozi za lugha zilizosakinishwa pekee).
`--list --from eng` huorodhesha lugha ambazo Kiingereza hutafsiriwa kwenda (zilizosakinishwa, zinazoweza kupakuliwa, au kupitia Kiingereza kwa
chanzo kingine).
Miundo mingine ambayo `ebook-convert` ya calibre husoma (PDF, DOCX, MOBI, TXT, ...) hubadilishwa kuwa EPUB mara moja, kabla ya
lugha ya kwanza, na kutafsiriwa kama EPUB: `--from` inahitajika zisipobainisha lugha, kama ilivyo mara nyingi kwa PDF na TXT.
Bila `-o` au `--output_dir`, kila tafsiri huhifadhiwa kando ya kitabu chake kama `<name>.<lang>.<ext>`,
na kitabu ambacho tafsiri yake tayari ipo huachwa (`--overwrite` ili kukitafsiri tena).
Vizinduzi vilivyo kwenye folda ya `tools/` huendesha `tools/translate_ebook/translate_ebook.py` kwa `python_env`, hakuna cha kuamilisha,
kutoka folda yoyote (njia za jamaa huchukuliwa kutoka mahali kilipoanzishwa):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Au moja kwa moja kwa Python ya `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Kikianzishwa kwa Python nyingine yoyote,
     hati hujianzisha upya kwa Python ya `python_env`.
   - **Docker**: iendeshe ndani ya kontena la e2v, kwa mfano `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     kwa njia kama zinavyoonekana kutoka ndani ya kontena.
   - **Kasi**: argostranslate huendeshwa kwa chaguo-msingi zake (CTranslate2 huchagua nyuzi na aina ya hesabu iliyo ya haraka zaidi,
     int8 kwenye CPU), si kwa uzi 1 wa float32 wa e2v. Weka `ARGOS_INTRA_THREADS` au `ARGOS_COMPUTE_TYPE` ili kuzibadilisha.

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
### Kagua kitabu cha sauti ili kuona ikiwa kuna sauti zisizotarajiwa: `tools/check_audiobook_hallucinations.py`
Inaorodhesha sentensi za kitabu cha sauti cha e2v kilichokamilika ambazo hazisomi maandishi yake: maneno yasiyoeleweka, neno au kirai kilichosemwa mara mbili
au kurukwa, kunong'ona kabla au baada ya maandishi, sentensi ndefu sana au fupi sana kwa maandishi yake (XTTS na
injini za kujirejeshia hufanya hivyo mara kwa mara). Ripoti pekee: kitabu cha sauti hakijabadilishwa, unaamua nini cha kufanya upya.
Inasoma `.vtt` e2v inaandika kando ya kila kitabu cha sauti (ishara moja kwa kila sentensi), inanakili kila sentensi kwa
`facebook/mms-1b-all` (lugha 1162, takribani GB 4, zinapakuliwa kwenye `./models/tts` wakati wa matumizi ya kwanza) na hulinganisha
herufi za maandishi yote mawili, zimeandikwa kwa herufi za Kilatini, kwa hivyo maandishi yoyote yanafaa. Mipaka inatokana na kitabu chenyewe (wastani wa
sentensi), majina au maandishi magumu huyaongeza kwa kitabu kizima huku udanganyifu wa akili ukionekana.
Sentensi zenye herufi chini ya 10 na zile ambazo bado zina tarakimu hufanyiwa ukaguzi wa urefu pekee, vivyo hivyo kwa lugha ambayo MMS haijui.
Neno linalokosekana lenye herufi 5 au zaidi linagunduliwa (yote 19 katika sentensi za XTTS zilizosomwa huku neno moja likiachwa), mara moja katika kipindi kifupi
ya sauti inayouzunguka inathibitisha kwamba haupo: kitambuzi kinaacha neno mwanzoni au mwishoni mwa sentensi ndefu
ambayo inasikia yenyewe. Neno linalokosekana lenye herufi 3 au 4 kwa kawaida halipo: kipengele cha kutambua huacha maneno mafupi hata katika sauti nzuri.
Kila sentensi iliyowekewa alama inachapishwa mara tu inavyopatikana, zote tena katika jedwali mwishoni, kulingana na kifungu chake na
nambari za sentensi kama e2v inavyozipatia nambari (kuanzia 0). Kila sentensi na tatizo lake, maandishi yake, kile kilichosikika badala yake na
vipimo vyake huhifadhiwa katika `<audiobook>.hallucinations.json`. Wakati inafanya kazi, sentensi inahukumiwa kulingana na sentensi zilizotangulia
hicho, jedwali kwenye kitabu kizima: sentensi iliyochapishwa mapema inaweza kufutwa mwishoni, mstari ulio chini ya jedwali unasema hivyo. Nambari zinatoka kwenye `.vtt` (e2v inataja kila kidokezi `block <n> sentence <n>`); katika kitabu cha sauti kilichotengenezwa hapo awali,
vitalu vinahesabiwa kutoka kwenye sura zake, baada ya kitengo kuachwa nje ya ubadilishaji.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Folda huangalia kila kitabu cha sauti kilicho ndani yake ambacho kina `.vtt` yake (sehemu zote za kitabu cha sauti kilichogawanywa).
   - `--language` inahitajika kwa ajili ya kitabu kilichotafsiriwa: lebo yake ya lugha inadumisha lugha ya kitabu cha kielektroniki.
   - **Kifaa**: `--device` inachukua majina ya e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` au `jetson` (usahihi wa nusu kwenye
     GPU lakini MPS). Kwa chaguo-msingi, ni ile ambayo e2v iliwekwa kwa ajili yake na cpu wakati ile haiwezi kutumika.
   - **Kasi**: Dakika 7.6 za sauti zilichukua dakika 2.3 hadi 5.4 kwenye kokotoa 4 za CPU, GPU ndiyo njia ya kutumia kwa kitabu kizima.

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
### Geuza sura ya storyboard kuwa video: `tools/chapter2video/chapter2video.py` (mfano wa majaribio)
Hutengeneza filamu ya sura moja ya [storyboard](#storyboard) bila kubadilisha kitabu pepe chote, ili kujaribu sauti na picha juu yake: sauti moja kwa kila mhusika, picha moja kwa kila shoti kwa zoom au pan ya polepole, manukuu yanayoweza kuzimwa.
Husoma `<ebook name>.story.json`, iliyorekebishwa au la: anayezungumza, shoti na zinachoonyesha hutoka hapo.
Modeli na vifurushi hupakuliwa vinapotumika mara ya kwanza.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Huunganishwa kama filamu ya kitabu pepe chote, kila picha ikibadilika shoti yake inapoanza.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - Kwa mkupuo mmoja: ikipewa kitabu pepe badala ya storyboard, huifanya e2v iandike storyboard kwanza (kitabu pepe chote husomwa).
   - Ili kurekebisha mzungumzaji, shoti au mwonekano, hariri storyboard kwenye kiolesura cha wavuti au kwa mkono, pia kile modeli ya picha inachosoma (`"picture"`).
     Sauti zimo katika `voices.json`, kwenye folda ya kazi (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` huandika vyote viwili na kusimama. Anzisha amri ileile tena na kinachofuatia rekebisho tu ndicho hufanywa upya.
   - Picha iliyorekebishwa huchorwa tena peke yake. Sauti, mzungumzaji au sentensi iliyorekebishwa hufanya sura nzima isemwe tena.
   - Sauti au maandishi ya Kiingereza uliyoyarekebisha hubaki hadi karatasi au shoti yalikotoka ibadilike kwenye storyboard.
   - Mhusika mwenye `"keep": false` hachorwi wala hapewi sauti. Mtu ambaye storyboard haimtaji jina (`?`) husomwa na msimulizi.
   - Shoti fupi kuliko sekunde `--min_shot` hushiriki picha ya majirani zake kwenye tukio.
   - **Kasi**: kwenye viini 4 vya CPU, sura ya maneno 110 (video ya dakika 1) ilichukua dakika 8 kwa storyboard, 2 hadi 3 kwa maandishi ya Kiingereza, 5 kwa sauti (XTTS) na sekunde 20 hadi 30 kwa kila picha kwa `dreamshaper-lcm`; `flux2-klein` inahitaji dakika 1.5 hadi 4 kwa kila moja.
     GPU ndiyo njia sahihi kwa sura halisi.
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
## Sauti Zilizopambwa
Unaweza kupakia sauti yoyote ya sauti katika muundo wowote wa sauti unaotumika, muda unaofaa ni karibu 1 hadi 5 mn.
Haijalishi ikiwa rekodi ina mandharinyuma ya kelele au muziki unaocheza juu yake — E2V itakusafishia sauti.
Sauti ya chinichini huondolewa na demucs (htdemucs) kwa chaguomsingi au na [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
kwenye audio.cpp na `default_voice_separation_engine = 'voice_isolator'` katika `lib/conf.py` (demucs inachukua nafasi ikiwa haiwezi kufanya kazi).

Orodha ya sauti zilizojengwa ndani ni hasa kwa Kiingereza. Ikiwa unahitaji sauti katika lugha zingine kuwa rasmi
imeongezwa kwenye orodha, tafadhali wasiliana nasi na tutayaweka baada ya kutathminiwa.

<a id="fine-tuned-tts-models"></a>
## Modeli za TTS Zilizoboreshwa (fine-tuned)
<a id="fine-tune-your-own-tts-model"></a>
#### Fanya vizuri modeli yako ya TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Ondoa kelele kwenye data ya mafunzo

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Mkusanyiko wa Modeli za TTS Zilizoboreshwa

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Kwa modeli maalum ya XTTSv2, klipu ya sauti ya marejeleo ya sauti ni ya lazima:

## Ubinafsishaji wako mwenyewe wa Ebook2Videobook
Uko huru kurekebisha libs/conf.py ili kuongeza au kuondoa mipangilio unayotaka. Ikiwa unapanga kufanya hivyo, fanya tu
nakala ya conf.py asili ili kila sasisho la ebook2videobook utahifadhi conf.py yako iliyorekebishwa na kuweka
tena ile asili. Lazima upange mchakato huo huo kwa models.py. Ikiwa unataka kuifanya modeli yako maalum
kuwa modeli rasmi iliyoboreshwa ya ebook2videobook, tafadhali wasiliana nasi na tutaiongeza kwenye orodha ya mipangilio iliyowekwa awali.

<a id="reverting-to-older-versions"></a>
## Kurudi kwenye Matoleo ya Zamani
Matoleo yanaweza kupatikana -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Matatizo ya Kawaida:
- GPU yangu ya NVIDIA/ROCm/XPU/MPS haitambuliki?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU ni polepole (bora kwenye CPU smp ya seva) huku GPU ikiweza kuwa na ubadilishaji wa karibu wakati halisi.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Hata hivyo haina unakili wa sauti wa zero-shot, na ni sauti za ubora wa Siri, lakini ni haraka zaidi kwenye cpu).
- "Nina matatizo ya utegemezi" - Tumia tu docker, imejitosheleza kabisa na ina hali ya headless,
   ongeza kigezo  mwishoni mwa amri ya docker run kwa maelezo zaidi. `--help`
- "Ninapata tatizo la sauti iliyokatwa!" - TAFADHALI FUNGUA ISSUE KUHUSU HILI,
   hatuzungumzi kila lugha na tunahitaji ushauri kutoka kwa watumiaji ili kuboresha mantiki ya kugawanya sentensi.😊
- "Njia ya folda hii ya ebook2videobook ni ndefu sana", au piper inasimama ikiwa na `Error processing file '.../phontab'`?
   Piper husoma data yake ya espeak-ng kutoka `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` kwenye Windows) na haiwezi kuifungua zaidi ya baiti 159 (229 kwenye Windows),<br>
   kwa hivyo njia ya folda yenyewe lazima iwe na herufi 98 zaidi kwenye Linux/MacOS, 179 kwenye Windows (herufi isiyo ya ASCII huhesabiwa kuwa 2 hadi 4).<br>
   Hati za uzinduzi huzikagua kila zinapoanza, kabla ya kufunga chochote na husimama katika folda ndefu, pamoja na ile iliyofungwa.<br>
   Sogeza folda kwenye njia fupi, `python_env` yake na modeli zitasogea pamoja nayo (pip / pipx / Nix: kisha weka `E2V_HOME` kwenye njia yake mpya).

## ***** RAMANI YA BARABARA *****
- Vipengele vyote vimefunguliwa kwa Michango ya umma ⭐
- Msaada wowote kutoka kwa watu wanaozungumza lugha yoyote inayoungwa mkono ili kutusaidia kuboresha modeli ⭐
- [x] Hakiki Vizuizi/Sura kabla ya kuanza ubadilishaji
- [x] Hariri kwa sentensi iliyobadilishwa kwa mabadiliko ya maandishi ya kina
- [x] Tengeneza intros za muziki, maingiliano, na miisho; hariri miingiliano na miisho
- [x] Ujumuishaji wa lebo za SML kwa sauti, pumziko, mapumziko, na mabadiliko zaidi
- [x] Taarifa za vigezo -h -help katika lugha tofauti
- [x] Uchanganuzi wa OCR kwa PDF / JPG / BMP / PNG / TIFF
- [x] Folda ya Notebooks [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Kufanya ugawanyaji wa maandishi ya Kichina usigawanye maneno na kuboresha muda wa mapumziko [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Mtunzi wa kizingiti
- [x] Mtunzi wa Podman
- [x] Daftari la Kaggle
- [x] Daftari la Google Colab
- [x] Ujumuishaji wa Audiobookshelf
- [x] Chaguo la Tafsiri ya eBook
- [x] Chaguo za muundo wa matokeo
- [x] Ubadilishaji wa uchakataji-nyingi
- [x] Ubadilishaji wa folda ya eBook ya kundi
- [x] Utambuzi wa Kifaa cha GPU
- [x] Zuia sauti yoyote ya kumbukumbu ya mandharinyuma kwa ajili ya upakiaji wa sauti
- [x] Upakiaji wa modeli mahususi iliyotengenezwa vizuri

#### Maombi ya Mtumiaji
- [ ] Ongeza modeli ya lugha ya Kireno cha Ulaya kwa angalau xttsv2, fairseq, vits, piper (msaada unakaribishwa)
- [ ] Ongeza modeli ya lugha ya Kisindhi kwa angalau xttsv2, fairseq, vits, piper (msaada unakaribishwa)

#### Injini za TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Audio / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1)
- [x] Kuzungumza kwa Samaki/Sauti ya Samaki (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Sauti ya Higgs TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1)
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1)
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS ya Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), uzani CC BY-NC 4.0 (matumizi yasiyo ya kibiashara pekee)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] TTS za sauti (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Chatterbox (https://github.com/resemble-ai/chatterbox)[cite: 1)
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Index-tts / Index TTS2 (https://github.com/index-tts/index-tts)[cite: 1)
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1)
- [x] TTS ya Nukta (https://github.com/dot-audio/dots-tts)[cite: 1)
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1)
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1)
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1)
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradium Phonon (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertonic (https://github.com/supertone-inc/supertonic)[cite: 1)
- [x] TTS ya Irodori (https://github.com/irodori-tts/irodori-tts)[cite: 1)
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Kobe (https://github.com/neonbjb/tortoise-tts)[cite: 1)
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Gome (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini kwenye audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Tafsiri ya Readme
- [x] Kiarabu (ara)
- [x] Kichina (zho)
- [x] Kiingereza (Eng)
- [x] Kihispania (spa)
- [x] Kifaransa (fra)
- [x] Kijerumani (deu)
- [x] Kiitaliano (ita)
- [x] Kireno (por)
- [x] Kipolandi (pol)
- [x] Kituruki (tur)
- [x] Kirusi (rus)
- [x] Kiholanzi (nld)
- [x] Kicheki (ces)
- [x] Kijapani (jpn)
- [x] Kihindi (hin)
- [x] Kibengali (ben)
- [x] Kihungaria (hun)
- [x] Kikorea (kor)
- [x] Kivietinamu (vie)
- [x] Kiswidi (swe)
- [x] Kiajemi (fas)
- [x] Kiyoruba (yor)
- [x] Kiswahili (swa)
- [x] Kiindonesia (ind)
- [x] Kislovakia (slk)
- [x] Kikroeshia (hrv)

#### Utangamano wa 💻 OS
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (Haitumiki)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac ya Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Kuchangia
Kabla ya kufungua tatizo au ombi la kuvuta, soma [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Kanuni za kusawazisha msimbo wa Python,
tawi na vuta ombi la mtiririko wa kazi, hadithi za GUI na tafsiri za README, ukiongeza injini ya TTS, jaribio.

## Mchango wa maunzi kwa majaribio ya beta unahitajika
Tunakubali aina yoyote ya maunzi ili kujaribu maendeleo yetu kama vile:
- Nvidia kusaidia cuda >= 11.8
- Kadi za intel za XPU
- Kadi za AMD za Rocm zinazounga mkono Rocm >=5.7
- Kompyuta mpakato ya HP Fury G10/G11 au Dell 7780 I7 au I9

## Credits
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Zana ya kujifunza kwa kina kwa ajili ya Maandishi-kwa-maongezi, iliyojaribiwa katika utafiti na uzalishaji.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Injini ya haraka na ya ndani ya kubadilisha maandishi kuwa usemi kupitia mfumo wa neva.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- msimbo wa makisio ya ggml kwa ajili ya Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- msimbo wa makisio ya ggml kwa ajili ya Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Injini safi ya makadirio ya C++ kwa modeli za sauti, inayoendeshwa na ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Muundo wa muziki wa Google Magenta, unaotumiwa kwa ajili ya vipindi vifupi kati ya nyimbo kando ya MusicGen (uzito CC BY 4.0).

<a id="special-thanks"></a>
## Shukrani za Pekee
Kwa wachangiaji wote wa kifedha na msimbo, kila mchango na pendekezo husaidia kuboresha ubora wa E2V.