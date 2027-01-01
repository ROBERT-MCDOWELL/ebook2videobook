<a id="ebook2videobook"></a>
# 📚 e-kitaptan sesli kitaba (E2V)
> [!NOTE]
**Erken geliştirme aşaması: ebook2videobook bir e-kitabı filme dönüştürür, bkz. [Storyboard of the movie](#storyboard).**<br>
Drew Thomasson ve katkıda bulunanların (Apache 2.0) [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24 sürümünden yola çıkar<br>
ve ebook2audiobook'un yaptığı her şeyi yapmayı sürdürür: e-kitaptan sesli kitap. Aşağıdakilerin çoğu bunu anlatır.<br>
Henüz PyPI'de ya da Docker Hub'da yok: bu depodan kurun ve Docker imajını yerel olarak oluşturun.

E-Kitaptan bölümler ve meta verilerle sesli kitaba CPU/GPU dönüştürücü<br/>
gelişmiş TTS motorları ve çok daha fazlasını kullanarak.<br/>
Ses klonlamayı ve 1696 dili destekler!
> [!IMPORTANT]
**Bu araç yalnızca DRM içermeyen, yasal olarak edinilmiş e-kitaplarla kullanılmak üzere tasarlanmıştır.** <br>
Yazarlar, bu yazılımın herhangi bir şekilde kötüye kullanılmasından veya bundan kaynaklanan yasal sonuçlardan sorumlu değildir. <br>
Bu aracı sorumlu bir şekilde ve geçerli tüm yasalara uygun olarak kullanın.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### ebook2videobook geliştiricilerini desteklediğiniz için teşekkürler!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Yerel olarak çalıştırma
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)KULLANMA TALİMATLARI
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Uzaktan çalıştırma
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Grafik Arayüz (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Web GUI görüntülerini görmek için tıklayın</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demolar

**Yeni Varsayılan Ses Demosu**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Daha fazla demo</summary>

**ASMR Sesi** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Yağmurlu Gün Sesi**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Scarlett Sesi**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough Sesi** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Örnek**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## İçindekiler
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
## Özellikler
- 🔧 **Desteklenen TTS motorları**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Birden fazla dosya biçimini dönüştürme**: , , , , , , , , , , , , , , , , , , , , , , `.epub` `.mobi` `.azw3` `.fb2` `.lrf` `.rb` `.snb` `.tcr` `.pdf` `.txt` `.rtf` `.doc` `.docx` `.html` `.odt` `.azw` `.tiff` `.tif` `.png` `.jpg` `.jpeg` `.bmp` `.zip`
- 💻 **Metin Alanı** kısa bir metni doğrudan sese dönüştürmek için
- 🔍 **OCR taraması** metin sayfaları görüntü olan dosyalar için
- 🔊 **Yüksek kaliteli metinden konuşmaya**, neredeyse gerçek zamanlıdan neredeyse gerçek sese kadar
- 🗣️ **İsteğe bağlı ses klonlama** kendi ses dosyanızı kullanarak
- 🌐 **1696 dili destekler** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Düşük kaynak dostu** — **2 GB RAM / 1 GB VRAM (minimum)** ile çalışır
- 🎵 **Sesli kitap çıktı biçimleri**: mono or stereo , , , , , , , , , `aac` `flac` `mp3` `m4b` `m4a` `mp4` `mov` `ogg` `wav` `webm`
- 🎭 **Storyboard of the ebook** made by an LLM, on this machine or on your own server: who says each line, characters, scenes and shots, then one voice per character, one picture per shot and the music and the ambience of each scene, to correct before the movie ([see below](#storyboard))
- 🎬 Sesli kitapla birlikte yapılan **e-kitabın filmi** (`mp4`): yavaş hareket eden ya da bir video modelinin dudakları sese uydurarak canlandırdığı çekim resimleri (GPU), sesler, bölümler ve altyazılar ([see below](#storyboard))
- 🧠 **SML etiketleri desteklenir** — kesintiler, duraklamalar, ses değiştirme ve daha fazlasının ince ayarlı kontrolü () [see below](#sml-tags-available)
- 🧩 **İsteğe bağlı özel model** kendi eğittiğiniz modeli kullanarak (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **E2V Ekibi tarafından eğitilmiş ince ayarlı ön ayar modelleri** <br/>
     (Ek ince ayarlı modellere ihtiyacınız olursa veya kendinizinkileri resmi ön ayar listesinde paylaşmak isterseniz bizimle iletişime geçin) <i> </i>


<a id="hardware-requirements"></a>
##  Donanım Gereksinimleri
- 2 GB RAM min., 8 GB önerilir.
- 1 GB VRAM min., 4 GB önerilir.
- Windows üzerinde çalıştırılıyorsa sanallaştırma etkin (yalnızca Docker).
- CPU, XPU (intel, AMD, ARM )*.
- Cuda, ROCm, JETSON
- MPS (Apple Silicon CPU)

*<i> Modern TTS motorları CPU'da çok yavaştır, bu yüzden YourTTS, Tacotron2 gibi daha düşük kaliteli TTS kullanın.</i>

<a id="supported-languages"></a>
## Desteklenen Diller
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Desteklenen E-Kitap Biçimleri
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **En iyi sonuçlar**: otomatik bölüm algılama için `.epub` veya `.mobi`

<a id="output-and-process-formats"></a>
## Çıktı ve işlem Biçimleri
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- İşlem biçimi lib/conf.py dosyasında değiştirilebilir

## Kullanılabilir SML etiketleri
- `[break]` — sessizlik (rastgele aralık **0.3–0.6 sec.**)
- `[pause]` — sessizlik (rastgele aralık **1.0–1.6 sec.**)
- `[pause:N]` — sabit duraklama (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — varsayılan sesten ya da GUI/CLI'de seçilen sesten başka bir sese geçer. `[voice:none]...[/voice]` — varsa modelin yerleşik sesi
- `[prompt]...[/prompt]` — metin okunmaz, filmdeki bir resmin ve hareketinin istemidir. `[prompt:N]...[/prompt]` — aynısı, ekranda **N sn.** kalır
- `[emotion:sadness]...[/emotion]` — Yalnızca Zonos2 ve Zonos3: Bir pasaj için duygu (mutluluk, üzüntü, tiksinme, korku, şaşırma, öfke, diğer, nötr; Zonos3 ayrıca sakin, şaşkın) veya `[emotion:sadness=0.7,neutral=0.3]` gibi bir karışım; diğer motorlar bunu dikkate almaz

**E-kitabınıza otomatik olarak SML eklemeye adanmış diğer deposumuza göz atın -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Bir kurulum veya hata sorunu göndermeden önce, açık ve kapalı sorunlar sekmesini dikkatlice arayın<br>
sorununuzun zaten var olmadığından emin olmak için.**

>[!NOTE]
**EPUB biçimi, bölüm, paragraf, önsöz vb. şeylerin ne olduğunu tanımlayan herhangi bir standart yapıdan yoksundur.<br>
Bu yüzden önce sese dönüştürmek istemediğiniz her metni manuel olarak kaldırmalısınız.**


<a id="instructions"></a>
### Talimatlar
1. **Depoyu klonlayın**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **ebook2videobook'u kurun / çalıştırın**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>MacOS kullanıcıları için not: eksik programları kurmak için homebrew kurulur.</i>
     
   - **Mac Başlatıcı**  
     `Mac Ebook2Videobook Launcher.command` dosyasına çift tıklayın


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     veya
     `ebook2videobook.cmd` dosyasına çift tıklayın

     <i>Windows kullanıcıları için not: yönetici ayrıcalıkları olmadan eksik programları kurmak için scoop kurulur.</i>
   
1. **Web Uygulamasını açın**: Web uygulamasına erişmek ve e-kitapları dönüştürmek için terminalde verilen URL'ye tıklayın. `http://localhost:7860/`
2. **Genel Bağlantı için**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (tüm işletim sistemleri, yalnızca bir kez kurulmuş ve python_env klasöründeki python ile)

> [!IMPORTANT]
**Komut dosyası durdurulup tekrar çalıştırılırsa, Gradio GUI arayüzünüzü yenilemeniz gerekir<br>
web sayfasının yeni bağlantı soketine yeniden bağlanmasına izin vermek için.**

<a id="pip-install"></a>
### Pip / pipx ile yükleyin
Depoyu klonlamadan ebook2videobook'u yüklemenin ve başlatmanın başka bir yolu: pip, `ebook2videobook` komutunu yükler<br>
(tüm işletim sistemleri, herhangi bir python 3.8+). Yukarıdaki başlatma komut dosyalarıyla birlikte kopyalanan depo aynı şekilde çalışmaya devam eder.

1. **Komutu kurun**, bu depodan (henüz PyPI'de yok)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   veya UV ile
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   veya çekirdekli
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Ebook2videobook'u yükleyin/çalıştırın**, başlatma komut dosyalarıyla aynı seçenekleri kullanın:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Komut bulunamazsa (pip'in komut dosyaları klasörü PATH'inizde değilse): `python -m ebook2videobook`

- İlk başlatma işleminde ebook2videobook uygulaması `~/ebook2videobook` konumuna (Windows'ta `%USERPROFILE%\ebook2videobook` konumuna) kopyalanır ve oraya yüklenir<br>
  tam olarak `./ebook2videobook.command` veya `ebook2videobook.cmd`'in yapacağı gibi başlatma komut dosyasıyla.
- Başka bir klasör kullanmak için ilk başlatmadan önce `E2V_HOME` ayarını yapın ve sonraki başlatmalar için bu ayarı koruyun<br>
  (yani Linux/MacOS'ta `export E2V_HOME=/data/ebook2videobook`, Windows'ta `setx E2V_HOME D:\ebook2videobook` ardından yeni bir terminal).<br>
  Yolunu kısa tutun: Linux/MacOS'ta en fazla 98 karakter, Windows'ta 179 karakter, bkz. [Common Issues](#common-issues).
- Bu klasör normal bir ebook2videobook klasörüdür: `./ebook2videobook.command` (`./e2v.sh`) ve `ebook2videobook.cmd` (`e2v.cmd`) de bu klasörde çalışır.
- Bu klasörde zaten kopyalanmış veya indirilmiş bir ebook2videobook varsa olduğu gibi başlatılır ve pip bunu asla değiştirmez.
- `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` ve `--output_dir`<br> için verilen göreli yollar
  komutu yazdığınız klasörden okunur.
- Venv'inizi veya conda env'inizi devre dışı bırakmanıza gerek yok: ebook2videobook her zaman kendi `python_env`'ında çalışır.
- **Docker**: `ebook2videobook --script_mode build_docker` (isteğe bağlı olarak `--docker_mode compose` veya `--docker_mode podman` ile)<br>
  görüntüyü o klasörden oluşturur. Bu klasörden yazdırdığı `docker run` / `docker compose` komutlarını da çalıştırın:<br>
  `./ebooks`, `./audiobooks`... bağlantı noktaları ve compose dosyaları buna göredir. Görüntü aynı seçenekleri alır,<br>
  konteynerin içindeki yollarla (`/app/...`), bkz. [Docker](#docker).
- **Güncelleme**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` veya `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Bir sonraki başlatmada uygulama dosyaları güncellenir ve `python_env`, modeller, sesler, sesli kitaplar ve klasöre eklediğiniz her şey korunur.
- **Kaldır**: Yalnızca `pip uninstall`, `pipx uninstall` veya `uv tool uninstall` komutunu kaldırır:<br>
  klasör ve içindeki gigabaytlarca model kalır. Önce ebook2videobook'u komutun kendisiyle kaldırın:
  1. Sesli kitaplarınızı klasörün `audiobooks` alt klasöründen çıkarın: Klasördeki her şey silinir.
  2. `ebook2videobook --uninstall`<br>
     Klasörün kaldırma aracını çalıştırır, sizden onaylamanızı ister ve ardından kısayolları, yüklediği programları kaldırır<br>
     (`.installed` içinde listelenmiştir) ve klasör içeriğini siler, ardından klasörü siler.
  3. `ebook2videobook` uygulamasını kaldırmak için en son yazdırdığı komutu çalıştırın. Bu, uygulamayı nasıl yüklediğinize bağlıdır:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` veya `pip uninstall ebook2videobook`.
  4. Docker görüntüleri oluşturduysanız: `docker rmi ebook2videobook:<tag>` ve `docker volume rm e2v_venvs`<br>
     (Podman ile: `podman rmi localhost/ebook2videobook:<tag>` ve `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Temel Kullanım
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (tüm işletim sistemleri)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: E-kitap dosyanızın yolu
  - **[--voice]**: Ses klonlama dosyası yolu (isteğe bağlı)
  - **[--language]**: ISO-639-3 formatında dil kodu (örn.: İtalyanca için ita, İngilizce için eng, Almanca için deu...).<br>
    Varsayılan dil eng'dir ve --language, ./lib/lang.py içinde ayarlanan varsayılan dil için isteğe bağlıdır.<br>
    2 harfli ISO-639-1 kodları da desteklenir.


<a id="example-of-custom-model-zip-upload"></a>
###  Özel Model Zip Yükleme Örneği
  (zorunlu model dosyalarını içeren bir .zip dosyası olmalıdır. XTTSv2 için örnek: config.json, model.pth, vocab.json ve ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Not: özel modelinizin ref.wav dosyası, dönüştürme için her zaman seçilen sestir</i>
     
- **<custom_model_path>**: `model_name.zip` dosyasının yolu,
      bu dosya (TTS motoruna göre) tüm zorunlu dosyaları içermelidir<br>
      (bkz. ./lib/models.py).

<a id="storyboard"></a>
### Filmin resimli senaryosu
E-kitaptan filme: bir LLM tüm e-kitabı okur ve şunları yazar:
   1. **diyalogları**: her repliği kimin söylediği ve tam olarak hangi sözler. Replikler, hangi dilde olursa olsun ve çevrildiğinde de, e-kitabın tırnak işareti ya da konuşma çizgisi koyduğu yerlerdedir; onları kimin söylediğini [E2A-SML](https://github.com/DrewThomasson/E2A-SML) okuyucusu bulur.
      Geri kalan her şey anlatımdır (dış ses).
      LLM her dili aynı ölçüde iyi okumaz: repliklerin üçte biri ya da daha fazlası için kimseyi bulamazsa size bildirilir. Bir adın yanlış olduğunu anlayamaz, birkaçına bakın.
   2. **karakterleri**, her birine bir kart: adları, rolü, cinsiyeti, yaşı, görünüşü, kişiliği, sesi ve varsa hikâyeyi hangisinin anlattığı.
      Konuşanlardan başlar. Hiç konuşmayan biri, kitap onu sık sık anıyorsa ya da birden fazla kez gösteriyorsa listede yer alır. Liste hazır olduğunda ötekilerin adları bildirilir: bir resim onları yine gösterebilir, ama kartları da portreleri de olmaz.
      Yaş, kitabın söylediği yaştır, yoksa anlattıklarına göre en olası olanıdır: okula giden bir oğlan, yetişkin kızları olan bir anne. Ses ve portre ona göre seçilir: yanlışsa kartta düzeltin.
   3. **ana hatları**: sahneler, her biriyle birlikte içinde olanlar, yeri ve nasıl göründüğü, zaman, hava, orada kimin olduğu ve nasıl oynandığı:
      herkesin nerede olduğu, ne yaptığı. Tek bir yerde geçen uzun bir konuşma yaklaşık 4 dakikalık sahnelere bölünür, film birinden ötekine ara vermeden geçer.
      Filmin kaç dakika süreceğini söyleyin: hikâyenin en az gereksindiği bölümler çıkarılır, başka sahneler kısaltılır, tıpkı bir yapımcının bir romana yaptığı gibi.
      Kalan her şey e-kitabın kendi sözleridir, hiçbir şey yeniden yazılmaz. Varsayılan olarak e-kitabın tamamı kalır.
   4. **senaryosu**: kalan her sahnenin çekimleri: kimin göründüğü, çerçeveleme ve sözler duyulurken ne gördüğümüz. Bir çekim yaklaşık 6 saniye sürer, tek bir cümle daha uzun değilse en çok 10.
      Metin bir sesin, bir cümlenin ya da bir paragrafın bittiği yerde kesilir, asla LLM tarafından kesilmez. Kimin konuştuğu diyaloglardan gelir: her çekimin en fazla bir konuşanı ve kendi sesi vardır.

**E-kitabın türü** nasıl okunacağını söyler: **Resimli senaryo** yanındaki liste ya da `--ebook_type`. Bir kılavuzun karakterleri, bir romanın izlenecek adımları yoktur.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Bir denemede ve teknik bir e-kitapta, birinden alıntı yaptıklarında bile replik yoktur. Yine de ✚ ile bir karakter ekleyebilirsiniz. Resimleri okunacak bir şey göstermez: bir görüntü modeli hiçbir sözcüğü, sayıyı ya da formülü doğru yazmaz.
Tür bir bölüm için değil, tüm e-kitap içindir: karakterleri ve yerleri her yerde aynıdır. Liste seçiminizi bir sonraki e-kitap için saklar. Başka bir türle e-kitap yeniden okunur, yalnızca kilitli olanlar kalır; denemede ya da teknik e-kitapta önceki karakterler filme alınmaz, karakteri olan bir türle geri gelirler.
Türler yokken yapılmış bir proje roman sayılır, yeniden okunmaz.

Ardından, LLM olmadan, konuşan her karakter yalnızca kendi sözleri için `voices/` klasöründen yaşına ve cinsiyetine uygun **bir ses** alır: `said Alice` dış seste kalır, onun sesi de sesli kitabın sesidir.
Hikâyeyi anlatan karakter ile dış ses aynı kişidir: siz bir ses vermediyseniz yaşına ve cinsiyetine uygun birini alır.
Tüm TTS motorları çalışır, en iyi sonucu ses klonlayanlar verir.

Sonra bir görüntü modeli bu makinede **resimleri** çizer: her karakter ve yer için bir tane, onlardan da her çekim için bir tane; böylece bir yüz, giysiler ve bir oda çekimden çekime aynı kalır, çerçevelemenin söylediği kadar yakından görünür.
Görüntü modelinin okuduğunu LLM İngilizce yazar.

Son olarak sesli kitapla birlikte **film** yapılır, yanında `<audiobook name>.movie.mp4`: sözleri okunurken her çekimin yavaş yakınlaşan ya da kayan resmi, ses, bölümler ve `<audiobook name>.movie.vtt` içinde de bulunan altyazılar.
GPU gerektirmez.

12 GB ya da daha büyük bir GPU ile bir video modeli **çekimleri hareketlendirebilir**, her birini kendi resminden: konuştuğu görülen karakter sözlerini söyler, dudakları sesine uyar, anlatıcı sürdürürken kıpırdamaz (`said Alice`), öteki çekimler ise LLM'in yazdığı gibi hareket eder: bir el hareketi, yapraklar, ışık.

Nasıl kullanılır:
   - **Web interface**: tick **Storyboard** and convert. After the preview of the chapters, if it is enabled, the LLM reads the dialogue, the characters, what happens and the scenes: this takes a while. Only the chapters you kept are read.
     Then the storyboard is shown, one page for everything. **On top**, what happens in the whole ebook. **Below it**, the list of the chapters, and beside it the panel of the selected one: its summary, its options, its characters, its scenes and their shots.
     🡆 does the next step and comes back to the same panel, with more in it: the shots of each scene and the voices, a picture of each character and place, then the pictures and the sounds of one scene, as a sample. The text above 🡆 says which one comes next.
     The last 🡆 makes all that is still missing, then the audiobook and its movie. 🡄 goes back to the main page, your changes are saved.
     You can correct anything at any time, 🡆 then only makes again what your correction changes. Click a title in the panel to fold its part.
     What you corrected stays, there is nothing to tick: what has 🔒 in a list is kept, the ⇄ under this list replaces only the rest.
     To let go of a voice, a picture or a sound, the ⇄ beside it makes another one. A scene stays as you corrected it, until you correct it again.
     The English text of a picture or of a sound stays too, until the character, the place or the scene it tells about changes.
     The summaries are told in the language of the interface. A very short chapter has none. They are only there to help you: the movie does not use them, and the command line does not make them.
     **Resimli senaryo** işaretliyken yalnızca videolu bir çıktı biçimi seçebilirsiniz: `mp4`, `mov` ya da `webm`.
     - **The options of the movie**. The lists beside **Storyboard**, on the main page, are for the whole movie: the type of the ebook, the LLM, the image model or no pictures at all, the **style** of the pictures, the size of the movie or no movie, its motion and its sound.
     Stil sinema, 3D animasyon, çizgi film, listedeki başka biri ya da İngilizce kendi sözlerinizdir. Otomatik: LLM kitaba uyanı seçer.
     Each chapter has its own style, motion and sound on top of its panel, all on **Auto**: as the main page says, also when you change it there later. Pick another one, and only this chapter has it.
     A chapter with music or ambience also has its own style of the music and its own volumes, on **Auto** too: as **The whole movie** says. Pick or type them.
     LLM, görüntü modeli ve boyut hepsi için aynıdır: LLM tüm e-kitabı okur, bir karakteri tek bir model çizer, bir filmin de tek bir boyutu vardır.
     - **The whole movie**, under the summary: click it to open it. Type the **length of the movie**, then ✂: each scene is kept (✔), shortened (✂) or left out (✖), from what the story loses without it, the last one always counts.
     This is a proposal: change it for any scene. Your choices stay (🔒) with another length, ✂ makes up for them with the other scenes. **Auto** takes yours back: the scene is what the length of the movie gives it.
     Uzunluk bir tahmindir, saniyede 13 harf ve iki çekim arasında bir saniye sessizlik: yavaş bir ses filmi uzatır.
     Bütün cümleler çıkar, asla bir parçası değil, yerlerine de hiçbir şey yazılmaz: önemli bir sahneden geriye kalanı okuyun, küçük bir LLM sonraki bir cümlenin sözünü ettiği bir şeyi çıkarabilir.
     Çıkarılan şey okunmaz, çizilmez, sesli kitapta da yer almaz, ama proje dosyasında kalır: istediğiniz zaman geri koyun, 🡆 o zaman yalnızca eksik olanı yapar.
     To tell the story in other, fewer words instead, [summarize the ebook](#summarize-ebook) first and convert its summary.
     It also has the narration, read by the off voice or not, and once there are sounds the style of the music (**Automatic**: the LLM picks the one that suits the book) and the volumes.
     - **Characters**: the ones who are in this chapter. A character is the same one in every chapter, and a place too: a correction changes it everywhere.
     ✚ bir karakter ekler, 🗑 birini siler. Yeniden okuma onu tekrar bulabilir: tümüyle dışarıda bırakmak için bunun yerine **Filmde** işaretini kaldırın.
     ⇄ looks for the characters of the whole ebook again. It keeps the ones you corrected, and once you go on with 🡆 it keeps them all (🔒): from then on, another reading or other chapters only add new ones.
     Onları yine de düzeltebilirsiniz. Birinin yeniden okunması için önce 🗑, sonra ⇄.
     **Bir karakterin size ait resmini** kartının üzerine bırakın, tüm filmde öyle görünür: aşağıdaki **Resimleriniz** bölümüne bakın.
     The sheet also has the voice: hear a sample of it, pick another one, or let ⇄ do it. The list also has the voices you uploaded on the main page. The off voice is on top of the characters.
     - **Scenes**: the ones of this chapter, ⇄ under the list looks for them again.
     Bir sahnenin **yeri**, bir film seti gibi, geçtiği yerdir. Aynı yerde geçen bütün sahneler onun görünüşünü ve resmini paylaşır: bir düzeltme ya da oranın size ait bir resmi hepsini değiştirir.
     Yalnızca bu sahneyi taşımak için başka bir yer seçin ya da yenisini yazın.
     **Nasıl oynanıyor**, oyunculardan ne istediğinizdir: kendi bildiğiniz gibi yazın, sonra sahnenin ⇄ düğmesi çekimlerini ondan yeniden yapar.
     The scene also has its music and its ambience: the text of each one and a player. Untick it for a scene without it, correct the text then ⇄, or drop a file of your own on it.
     - **The script of the scene**, shot by shot: click a shot or its picture to correct it. ✂ cuts a scene or a shot in two, ⤒ joins it to the one before it, **In the movie** leaves a shot out or puts it back.
     **Who says it** is where you check the dialogue: pick somebody, or type a new name, which adds this character. Tick the box under it first to give the new name to all the lines of the old one. **—** is nobody: the off voice tells it.
     E-kitabın bir metni replik yerine **istem** olabilir: çekiminin sesi olarak 🎬 **İstem** seçin. O zaman metni, resmin ne gösterdiği ve nasıl hareket ettiğidir, seçtiğiniz saniye boyunca sürer ve onu kimse okumaz.
     E-kitabın kendisinde ya da arayüzdeki bölümlerinde bir metni saran `[prompt]...[/prompt]` aynı işi yapar, sizin eklediğiniz bir metni saranlar da: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     LLM onu yalnızca İngilizceye çevirir.
     The button 🎬 of a scene does it for all its narration, and unticking **The off voice reads the narration** in **The whole movie** leaves it out of all of it: only the characters are heard.
     Sesli kitapta da aynı sessizlikler vardır, altyazılarda orada bir şey yoktur.
     - **The pictures** are where they belong: in the sheet of the character, of the place or of the shot. The characters and the places are drawn once more for each other style a chapter has.
     Bir karakterin ya da yerin, göründüğü her stil için aynı görünüşte ve aynı sözlerle bir resmi vardır. Kendi resimleriniz her stilde olduğu gibi kalır.
     Correct the English text, or the light of the scene, and ⇄ beside the text draws this one again. 🖼, on top of the panel, makes all the pictures and the sounds this chapter misses.
     Drop a picture of your own on the one shown to replace it. To keep a drawn one whatever you correct later, download it and drop it back: it is yours then.
     - **The motion** of the movie is slow zoom, who speaks, or every shot. Each shot then has its own: **automatic** (a speech of somebody seen from near enough speaks, the rest moves or not as the list says), speaks, moves or slow zoom only, and what moves, in English.
     Film yapıldığında ✎ cümlenin çekimi için ikisini de içerir: ✔ onları korur, ⇄ bu çekimi yeniden yapar.
     Değişiklik yapmadan ✔ yeni bir deneme demektir.
     - **Files**: under the list of the chapters, ↧ downloads the project, 🡅 takes one back, and 📜 downloads the script of the whole movie to read or print it, in [Fountain](https://fountain.io), the text format of the programs for scripts.
     - **The movie** is played above the audiobook, ↧ gives both. To correct a sentence, stop the movie on it, ✎ then ⇄: the audiobook and the movie are made again, only the picture of this sentence is animated again.
     Her şey tüm bölüm için nasılsa öyledir: sesleri, ana sayfada şimdi ne olursa olsun dönüştürüldüğü andaki TTS motoru ayarları ve stili.
     Resim yeniden çizilmez.
   - **Arayüzsüz mod**: aynı kartlar bir proje dosyasında bulunur, `<ebook name>.story.json`
     `--story` seçeneği videolu bir `--output_format` gerektirir: `mp4` (varsayılan), `mov` ya da `webm`.
     1. Her repliği kimin söylediğini yazıp orada durmak için:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        `"dialogue"` içinde bir repliğin `"speaker"` değerini düzeltin: bir karakter, yeni bir ad, adı olmayan biri için `"?"` ya da anlatıcı için boş. E-kitap yeniden okunduğunda korunması için `"locked": true` ekleyin.
        Metnin neresinde olduğunu söyleyen `"chapter"` ve `"spans"` değerlerine dokunmayın. Sahneler oluştuktan sonra bir çekimde düzeltilen konuşan, repliğini de değiştirir, tersi de geçerlidir.
        Sonra karakterleri yazmak için:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Dosyayı düzenleyin: `"locked": true` bir karakteri olduğu gibi korur, `"keep": false` dışarıda bırakır, `"narrator": true` hikâyeyi anlatandır (hiçbiri: bir dış ses).
        Yalnızca `"name"` zorunludur, bu yüzden dosyayı ilk çalıştırmadan önce kendiniz de yazabilirsiniz.
     3. Sahneleri ve filmin onlardan ne aldığını yazıp orada durmak için. `--movie_length` filmin yaklaşık kaç dakika süreceğidir, `0` ya da hiçbir şey tüm e-kitap demektir:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Her sahnenin bir `"outline"` değeri: `keep`, `shorten` ya da `leave_out`, bir de `"weight"` değeri, yani hikâyenin onsuz ne kaybettiği vardır: `main`, `useful` ya da `extra`.
        Başka bir uzunluk ana hatları yeniden yapar, aynısı ise düzelttiğiniz gibi bırakır.
        `"outline_locked": true` uzunluk ne olursa olsun seçiminizi korur. Kısaltılacak bir sahnede `"keep": false` bir çekimi dışarıda bırakır. Hiç yoksa onları LLM seçer.
        Dosyadaki `"movie_length"` seçenekle aynıdır.
     4. Çekimleri yazıp orada durmak için. Daha önce okunmuş bir metin yeniden okunmaz. Senaryo, okunması için proje dosyasının yanına da yazılır: `<ebook name>.fountain`.
        Düzeltme oraya değil, proje dosyasına yapılır:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Sahneleri düzenleyin: `"locked": true` bir sahneyi olduğu gibi korur. Bir çekimin metni, satır başına bir tane olmak üzere `"sentences"` içindedir: nerede başladığını değiştirmek için bir satırı önceki ya da sonraki çekime taşıyın, ikiye bölmek için bir çekimi kopyalayıp satırlarını paylaştırın.
        `"kind"`; `narration`, `speech`, `thought` ya da `prompt` olur, `"speaker"` bir karakter ya da başka biri için `"?"`, `"spoken"` anlatıcının `said Alice` sözleri olmadan yalnızca bu karakterin söylediği sözlerdir (boş: metnin tamamı).
        Bir `prompt` metnini kimse okumaz, metni resmin gösterdiği şeydir, `"seconds"` değeri kadar sürer (1 ile 60 arası, verilmezse metnin uzunluğuna göre 4 ile 8 arası).
     6. Sesleri seçip orada durmak için:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. `"voices"` bölümünü düzenleyin: `"file"`, `voices/` klasöründen bir ses (`eng/child/female/DaisyStudious.wav`), proje dosyasının yanındaki bir ses dosyası ya da başka birinin yoludur, `--voice` ile verilen gibi temizlenir.
        Boş: dış ses okur, yani `""` adlı girdi. `"locked": true`, karakterin yaşı ya da cinsiyeti değiştiğinde onu korur.
        `"narrate_speeches": false`, dış sesin bir repliğin içinde söylediklerini çıkarır (`said Alice`): orada yalnızca karakterlerin sözleri duyulur.
        `"narrate": false` bütün anlatımı çıkarır.
     8. Karakterleri ve yerleri (`--story_step looks`), sonra çekimleri (`--story_step images`) çizmek için. `--image_style` stili seçer:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` bazı bölümlere başka bir şey verir: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Sayılar sahnelerin `"chapter"` değerleridir, değerler de `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` ve `--ambience_volume` için olanlardır.
        Orada olmayan, filmdeki gibidir.
        Bir karakterin ya da yerin bu stillerdeki resmi kendi `"styled"` bölümündedir.
     9. Resimler proje dosyasının yanında, `<ebook name>.story_pictures/` içindedir. Her karakterin, yerin ve çekimin kendi `"picture"` bölümü vardır:
        `"text"` görüntü modelinin ondan okuduğudur (bir çekime stil, görünüşler, yer ve sahnenin `"light"` değeri eklenir), `"seed"` başka bir resim için başka bir sayıdır, `"file"` kendi resminiz olabilir, `"locked": true` var olanı korur.
        Yalnızca bir düzeltmenin değiştirdiği yeniden çizilir: Alice'in yeni bir görünüşü ve onun göründüğü çekimler.
        Bir karakterin ya da yerin resmini bundan önce vermek için bir yol yeter: `"picture": "alice.jpg"`, proje dosyasının yanında.
     10. Sesli kitap ve filmi için ya da bütün adımları bir kerede yapmak için `--story_step` olmadan yeniden çalıştırın. `--movie_size`; `480p`, `720p`, `1080p` ya da yalnızca sesli kitap için `none` olur, `--image_model none` resimleri, dolayısıyla filmi de çıkarır:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` bir karakterin konuştuğu görülen çekimleri hareketlendirir, `all` ötekileri de. Her çekimin kendi `"motion"` bölümü vardır:
         `"mode"`; `auto`, `speaks`, `moves` ya da `still` olur, `"text"` İngilizce olarak neyin hareket ettiğidir (boş: LLM yazar), `"seed"` başka bir deneme için başka bir sayıdır.
         With `all`, `--motion_model ltx` gives the shots where nobody speaks to a bigger model, see **Motion** below.
         Bu metinleri filmden önce okuyup düzeltmek için onu `--story_step images` ile de verin. Yalnızca değişen yeniden yapılır:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` seslerin altına müzik koyar, `ambience` yerin seslerini, `all` ikisini birden. Bunları yazıp yapmak ve orada durmak için `--story_step sounds` ile verin.
         Her sahnenin bir `"music"` ve bir `"ambience"` bölümü vardır: `"text"` ses modelinin İngilizce olarak okuduğudur, `"seed"` başka bir tane için başka bir sayıdır, `"file"` kendi dosyanız olabilir, `"on": false` ya da yalnızca `"music": false` onu çıkarır.
         `"music_style"`, `"music_volume"` ve `"ambience_volume"` (yüzde) tüm film içindir, `--music_style`, `--music_volume` ve `--ambience_volume` de öyle, `"chapter_options"` bir bölüme başkalarını verir: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     The interface takes the same file (🡅 and ↧ under the list of the chapters), or a zip of it with its pictures and sounds, which ↧ gives once it has some.
   - **LLM**: ilk kullanımda indirilir (en küçüğü 2,7 GB), llama.cpp ile GPU'nuzda ya da yavaşça CPU'da çalıştırılır. `--llm_model` başka birini, herhangi bir `.gguf` dosyasını da seçer.
     Intel CPU'lu bir Mac için llama.cpp'nin paketi yoktur: ilk seferinde, e2v'nin kurduğu `cmake` ve macOS derleyicisi (`xcode-select --install`) ile 5 ile 30 dakika arasında derlenir.
     LLM bu makinelerde, özellikle de 8 GB RAM ile yavaştır: başka bir bilgisayar onun sunucusu olabilir, aşağıya bakın.
   - **Resimleriniz**, yani karakterlerin ve yerlerin size ait resimleri, JPEG, PNG ya da WebP: LLM her birine bakar ve gördüğünü yazar; bu karakterin ya da yerin bulunduğu her çekimin isteminde karttaki sözler değil, bu sözler yer alır.
     You can correct them in the sheet of the character or of the place. `flux2-klein` also draws from the picture itself: same face, same clothes.
     `dreamshaper-lcm` bir karakterin resminden yüzü ve saçı alır, giysiler ve yerler için elinde yalnızca sözler vardır.
     En iyisi, kameraya bakan ve çok uzakta olmayan tek bir yüzdür. LLM'in görebilmesi için ilk seferinde indirilen bir dosya daha gerekir (en küçüğü için 0,7 GB). Kendi `.gguf` dosyanızın yanında `mmproj` dosyası, kendi sunucunuzda da resim okuyan bir model gerekir: yoksa karttaki sözler kullanılır ve size bildirilir.
   - **Kendi LLM sunucunuz** (Ollama, LM Studio, vLLM, bir bulut API'si...): `--llm_url`, web arayüzü için de. E-kitabın metni ile karakter ve yer resimleriniz o sunucuya gönderilir.
     Sunucunun ilk modeli kullanılır, `--llm_model` başka birini seçer. API anahtarı yalnızca ortam değişkenine yazılır, asla komut satırına ya da arayüze değil: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Görüntü modeli**: `--image_model`, ilk kullanımda indirilir. 12 GB ya da daha büyük bir GPU için `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB) yüzleri, giysileri ve yerleri korur.
     Daha küçük bir GPU ya da CPU için `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB) daha sadedir.
     Her karakterin yüzünü ve saçını, çizdiği portreden ya da sizin resminizden, [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2,6 GB daha) ile korur: beğenene kadar portreyi yeniden çizin, bütün çekimler ona uyar.
     Giysiler ve yerler yalnızca yazılı görünüşe uyar, uzaktan görünen iki kişi ve bir çekimdeki üç ya da daha fazla kişi de öyle: yoksa yüzleri birbirine karışırdı.
     Korunan bir yüzle bir gülüş ya da çığlık daha yumuşaktır. 4 çekirdekli bir CPU'da bir resim onunla yaklaşık 30 saniye, `flux2-klein` ile 1,5 ile 4 dakika arası sürer: koca bir roman için GPU kullanın.
   - **Film**: `--movie_size`, varsayılan 720p. 4 çekirdekli bir CPU'da sürdüğünden yaklaşık 6 kat hızlı yapılır, `1080p` bunun yarısı hızda. Bir saati yaklaşık 0,5 GB tutar, her şeyi yeniden yapmadan bir cümleyi düzeltebilmek için dönüştürme klasöründe de bir o kadar yer kaplar.
     Bir tablonun çevresinde kalan düz kenar kesilir. Resimler yaklaşık 1024 piksel genişliğindedir: `1080p` daha keskin değil, daha akıcı bir filmdir. Bir sahnenin 2 saniyeden kısa çekimleri aynı resmi paylaşır.
   - **Hareket**: `--movie_motion`, varsayılan olarak yok. Konuşan karakterler için [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (indirme 24 GB), öteki çekimler için [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB), 12 GB ya da daha büyük bir GPU ve 32 GB RAM ile: sesleri ve metinleri 18 GB'lık bir modelle okurlar, bellek yetmediğinde bu model diske taşınır.
     CPU'da çalışır ama filmin her saniyesi yaklaşık bir saat sürer.
     `--motion_model ltx` gives these other shots to [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), a much bigger model, for a GPU of 16 GB or more: what does not fit on it waits in the RAM, up to 32 GB of it, and is read from the disk again with less.
     Accept its conditions on its page with your Hugging Face account first, and set `HF_TOKEN` to a token of this account. Its license is free under 10 million dollars of revenue a year.
     Its clips are 1024x576, the size of the pictures, up to 19 seconds long. The characters who speak stay with Kandinsky S2V Lite, the only one that moves their lips on their voice.
     The clips of Kandinsky are 864x480. All of them are made larger for `720p` and `1080p`, and stay in `<ebook name>.story_pictures/`: a conversion that was stopped goes on from there. The zip of the interface leaves them out.
     Bir replik model için en az 4,7 saniye sürer, tek bir sözcük bile. Yapılamayan bir çekim yavaş yakınlaşmasını korur, film bunun için asla durmaz.
     En iyi, resimde tek kişi varken konuşur: iki kişi olduğunda öteki de dudaklarını oynatabilir, bu çekim için `still` ya da `moves` seçin.
   - **Ses**: `--movie_sound`, varsayılan olarak yok. Müzik, sahnenin havasına göre ara müziklerin modelinden (`--interlude_model`) gelir: bir bölümün aynı havadaki sahneleri bir müziği paylaşır.
     Ortam sesi, yerine ve zamanına göre [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) ile yapılır (indirme 4,5 GB). İkisi de biri konuşmadan önce kısılır, sonra geri gelir ve ara müziğe yer açar.
     Uzun bir sahnede müzik zaman zaman dinlenir. 4 çekirdekli bir CPU'da her biri için yaklaşık 2 dakika hesaplayın, aynısı bir kez yapılır.
     Bunlar yalnızca filmde bulunur, sesli kitap olduğu gibi kalır. `<ebook name>.story_sounds/` içindedirler. Yapılamayan bir ses dışarıda bırakılır, film bunun için asla durmaz.

### Kullanılabilecek Tüm Parametrelerin Listesiyle Ayrıntılı Kılavuz
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (tüm işletim sistemleri)
     ```bash
     ebook2videobook --help
     ```
   - **Veya tüm işletim sistemleri için**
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

NOT: gradio/gui modunda, çalışan bir dönüştürmeyi iptal etmek için e-kitap yükleme bileşenindeki [X] üzerine tıklamanız yeterlidir.
İPUCU: biraz daha duraklamaya ihtiyaç varsa, 3 sn. için '[pause:3]' ekleyin vb.

<a id="docker"></a>
### Docker
1. **Depoyu klonlayın**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Konteyneri derleyin**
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
4. **Konteyneri çalıştırın:**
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
- NOT: MPS Docker içinde kullanıma açık değildir, bu yüzden CPU kullanılmalıdır
- NOT: Belirtilen `e2v_venvs` birimi, TTS motorlarını kendi sanal ortamlarında (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS vb.) yüklü olarak tutar.
  konteyner çalıştırmaları arasında korur, böylece her seferinde yeniden kurulmazlar. Sıfırlamak için: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Araçlar
e2v'nın kendi Python'u (`python_env`, e2v'nın ilk açılışında oluşturulur) ile çalışan bağımsız araçlar.

<a id="preload-models"></a>
### Çevrimdışı kurulumlar için modelleri önceden indirme: `tools/preload_models.py`
e2v'nın kullandığı tüm modelleri (TTS motorları ve ince ayarlı sürümleri, ses dönüştürme, stanza, pyannote, demucs,
ses ayırıcı, müzikli ara geçişler, LLM, resimli senaryonun görüntü modeli ile video modelleri, argos-translate paketleri, tesseract verileri, jieba ve sesler) tek bir klasöre indirir; bu klasör
tam olarak `./models` gibi düzenlenir, örneğin bir USB bellek. Çevrimdışı makinede bu klasörü e2v'nın `./models` klasörüne,
yanına yazılan `voices` klasörünü de e2v'nın `./voices` klasörüne kopyalayın.
Tamamlanan her iş `<models_dir>/.e2a_downloads.json` dosyasına kaydedilir: yeniden çalıştırma tamamlananları atlar ve
yarıda kesilenleri (ctrl-c, çökme, çıkarılan bellek) kısmi dosyalarını sildikten sonra yeniden başlatır.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` hiçbir şey indirmeden işleri ve durumlarını (tamamlandı, kesildi, bekliyor) listeler.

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
### e2v dışında e-kitap çevirme: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
EPUB/AZW3 dosyalarını, bütün bir klasörü (alt klasörleri için `-r`) veya bir yol listesini (`@list.txt`)
çevrimdışı olarak çevrilmiş e-kitaplara dönüştürür; bunun için şu dosyayla gelen Argos Translate calibre eklentisini kullanır:
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Sesli kitap dönüştürmeden bağımsızdır: yalnızca e-kitap yazar.
calibre gerektirir (e2v için zaten gerekli) ve e2v'nın `python_env` ortamı ile argos-translate paketleri üzerinde çalışır:
e2v'nın zaten kullandığı bir dil çifti yeniden indirilmez, eksik olan ilk kullanımda indirilir.
Eklenti ilk kullanımda e2v'nın kendi calibre profiline (`./run`) kurulur, sizin calibre kurulumunuza dokunulmaz.
`--to fra,ara,spa` aynı anda birkaç dile çevirir, her dil için bir e-kitap; `--to all` ise kaynak dilin
ulaştığı her dile çevirir (`--from`, yoksa her kitabın kendi dili; `--no_download` ile yalnızca kurulu dil çiftleri).
`--list --from eng` İngilizcenin çevrilebildiği dilleri listeler (kurulu, indirilebilir veya başka bir kaynak dil için
İngilizce üzerinden).
calibre'nin `ebook-convert` aracının okuduğu diğer biçimler (PDF, DOCX, MOBI, TXT, ...) ilk dilden önce bir kez
EPUB'a dönüştürülür ve EPUB olarak çevrilir: dil bilgisi taşımadıklarında (PDF ve TXT'de sık görülür) `--from` gerekir.
`-o` veya `--output_dir` olmadan her çeviri kitabının yanına `<name>.<lang>.<ext>` olarak kaydedilir
ve çevirisi zaten bulunan kitap atlanır (yeniden çevirmek için `--overwrite`).
`tools/` klasöründeki başlatıcılar `tools/translate_ebook/translate_ebook.py` dosyasını `python_env` ile çalıştırır, etkinleştirilecek bir şey yoktur,
herhangi bir klasörden çalışır (göreli yollar başlatıldığı yere göre alınır):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Veya doğrudan `python_env` içindeki Python ile: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Başka bir Python ile başlatılırsa
     betik kendini `python_env` içindeki Python ile yeniden başlatır.
   - **Docker**: e2v konteyneri içinde çalıştırın, örneğin `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     yolları konteynerin gördüğü şekilde vererek.
   - **Hız**: argostranslate kendi varsayılanlarıyla çalışır (CTranslate2 iş parçacıklarını ve en hızlı hesaplama türünü seçer,
     CPU'da int8), e2v'nın float32'deki tek iş parçacığıyla değil. Bunları geçersiz kılmak için `ARGOS_INTRA_THREADS` veya `ARGOS_COMPUTE_TYPE` ayarlayın.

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
### Bir sesli kitapta halüsinasyon olup olmadığını kontrol edin: `tools/check_audiobook_hallucinations.py`
Tamamlanmış bir e2v sesli kitabının metnini okumayan cümlelerini listeler: gevezelik, iki kez söylenen bir kelime veya ifade
veya atlanmış, metinden önce veya sonra mırıldanma, metnine göre çok uzun veya çok kısa bir cümle (XTTS ve diğerleri)
otoregresif motorlar bunu ara sıra yapar). Yalnızca rapor: Sesli kitap değiştirilmez, neyi yeniden yapacağınıza siz karar verirsiniz.
Her sesli kitabın yanına yazılan `.vtt` e2v'yı okur (her cümle için bir işaret), her cümleyi
`facebook/mms-1b-all` (1162 dil, yaklaşık 4 GB, ilk kullanımda `./models/tts` içine indirilir) ve
her iki metnin de harfleri Latin harflerine çevrilmiştir, bu nedenle herhangi bir yazı sistemi kullanılabilir. Sınırlar kitabın kendisinden kaynaklanmaktadır (tüm harflerinin medyanları
cümleler), isimler veya zor bir metin bunları tüm kitap için artırırken bir halüsinasyon göze çarpar.
10 harften kısa cümleler ve hâlâ rakam içerenler, tıpkı MMS'in bilmediği bir dil gibi yalnızca uzunluk kontrolünden geçer.
5 harf veya daha uzun bir eksik kelime, kısa bir süre içinde bir kez yakalanır (XTTS cümlelerinin tümünde 19 kelime eksiktir).
etrafındaki sesin analizi, sözcüğün orada olmadığını doğrular: Tanıyıcı, uzun bir cümlenin başında veya sonunda bir sözcüğü atlar
kendi duyduğu kelimeleri. 3 veya 4 harften oluşan bir kelimenin eksik olması genellikle sorun teşkil etmez: Tanıma sistemi, ses kalitesi iyi olsa bile kısa kelimeleri atlayabilir.
İşaretlenen her cümle, bulunur bulunmaz yazdırılır; hepsi yine sonunda, bloklarına ve
cümle numaraları, e2v'nın numaralandırdığı şekildedir (0'dan itibaren). Her cümle kendi sorunu, metni, bunun yerine ne duyulduğu ve
ölçümleri `<audiobook>.hallucinations.json` içinde kaydedilir. Çalışırken, bir cümle önceki cümlelere göre değerlendirilir.
Bu, tüm kitapla ilgili tablodur: Başlarda yazdırılan bir cümle sonunda silinebilir; tablonun altındaki satırda bu belirtilmiştir. Sayılar `.vtt`'dan gelir (e2v her ipucuna bir ad verir `block <n> sentence <n>`); daha önce yapılmış bir sesli kitapta,
bloklar, dönüştürmenin dışında bırakılan bir bloktan sonra, bölümlerinden sayılır.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Bir klasör, içindeki `.vtt` simgesine sahip her sesli kitabı (bölünmüş bir sesli kitabın tüm bölümlerini) kontrol eder.
   - `--language` çevrilmiş bir kitap için gereklidir: Dil etiketi e-kitabın dilini korur.
   - **Cihaz**: `--device`, e2v'nın `cpu`, `cuda`, `rocm`, `xpu`, `mps` veya `jetson` adlarını alır (yarı hassasiyet
     GPU'lar ancak MPS). Varsayılan olarak, e2v'nın yüklendiği cihazdır ve bu cihaz kullanılamadığında cpu kullanılır.
   - **Hız**: 7,6 dakikalık ses kaydının 4 CPU çekirdeğinde işlenmesi 2,3 ila 5,4 dakika sürdü. Bir GPU, tüm bir kitabı işlemek için idealdir.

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
### Resimli senaryonun bir bölümünü videoya dönüştürün: `tools/chapter2video/chapter2video.py` (prototip)
Üzerinde sesleri ve resimleri denemek için, tüm e-kitabı dönüştürmeden [storyboard](#storyboard) içindeki tek bir bölümün filmini yapar: karakter başına bir ses, çekim başına yavaş yakınlaşan ya da kayan bir resim, kapatılabilir altyazılar.
Düzeltilmiş olsun olmasın `<ebook name>.story.json` dosyasını okur: kimin konuştuğu, çekimler ve ne gösterdikleri oradan gelir.
Modeller ve paketler ilk kullanımda indirilir.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Tüm bir e-kitabın filmi gibi birleştirilir, her resim kendi çekimi başladığında değişir.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - Tek seferde: resimli senaryo yerine bir e-kitap verilirse önce e2v'ye resimli senaryoyu yazdırır (tüm e-kitap okunur).
   - Bir konuşanı, bir çekimi ya da bir görünüşü düzeltmek için resimli senaryoyu web arayüzünde ya da elle düzenleyin, görüntü modelinin okuduğunu da (`"picture"`).
     Sesler `voices.json` içinde, çalışma klasöründedir (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` ikisini de yazar ve durur. Aynı komutu yeniden başlatın, yalnızca bir düzeltmenin ardından gelenler yeniden yapılır.
   - Düzeltilen bir resim tek başına yeniden çizilir. Düzeltilen bir ses, konuşan ya da cümle, tüm bölümün yeniden seslendirilmesini gerektirir.
   - Düzelttiğiniz bir ses ya da İngilizce metin, geldiği kart ya da çekim resimli senaryoda değişene kadar kalır.
   - `"keep": false` olan bir karakter çizilmez, ona ses de verilmez. Resimli senaryonun adını vermediği birini (`?`) anlatıcı okur.
   - `--min_shot` saniyeden kısa çekimler, sahnedeki komşularının resmini paylaşır.
   - **Hız**: 4 CPU çekirdeğinde 110 sözcüklük bir bölüm (1 dakikalık bir video) resimli senaryo için 8 dakika, İngilizce metinler için 2 ile 3 dakika, sesler için 5 dakika (XTTS) ve `dreamshaper-lcm` ile resim başına 20 ile 30 saniye sürdü; `flux2-klein` her biri için 1,5 ile 4 dakika ister.
     Gerçek bir bölüm için doğru yol GPU'dur.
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
## Klonlanmış Sesler
Desteklenen ses formatlarından herhangi birinde herhangi bir ses dosyasını yükleyebilirsiniz, ideal süre yaklaşık 1 ila 5 dakikadır.
Kaydın gürültülü bir arka plana sahip olması veya üzerinde müzik çalması önemli değildir — E2V sesi sizin için temizleyecektir.
Arka plan varsayılan olarak demucs (htdemucs) tarafından veya [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator) tarafından kaldırılır
audio.cpp üzerinde `default_voice_separation_engine = 'voice_isolator'` ile `lib/conf.py` içinde (çalışamazsa demucs devralır).

Yerleşik klonlanmış sesler listesi esas olarak İngilizcedir. Resmi olarak başka dillerde seslere ihtiyacınız varsa
listeye eklendi, lütfen bizimle iletişime geçin. İncelemeden sonra bunları ekleyeceğiz.

<a id="fine-tuned-tts-models"></a>
## İnce Ayarlı (fine-tuned) TTS modelleri
<a id="fine-tune-your-own-tts-model"></a>
#### Kendi TTS modelinize ince ayar yapın

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Eğitim verilerinin gürültüsünü giderme

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### İnce Ayarlı TTS Modelleri Koleksiyonu

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Özel bir XTTSv2 modeli için sesin referans ses klibi zorunludur:

## Kendi Ebook2Videobook özelleştirmeniz
İstediğiniz ayarları eklemek veya kaldırmak için libs/conf.py dosyasını değiştirmekte özgürsünüz. Bunu yapmayı planlıyorsanız, sadece
orijinal conf.py dosyasının bir kopyasını alın, böylece her ebook2videobook güncellemesinde değiştirilmiş conf.py dosyanızı yedekleyip
orijinalini geri koyabilirsiniz. Aynı süreci models.py için de planlamalısınız. Kendi özel modelinizi
resmi bir ince ayarlı ebook2videobook modeli yapmak isterseniz, lütfen bizimle iletişime geçin, onu ön ayar listesine ekleyelim.

<a id="reverting-to-older-versions"></a>
## Eski Sürümlere Dönme
Sürümler burada bulunabilir -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Yaygın Sorunlar:
- NVIDIA/ROCm/XPU/MPS GPU'm algılanmıyor mu?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  CPU yavaştır (sunucu smp CPU'sunda daha iyi), GPU ise neredeyse gerçek zamanlı dönüştürme yapabilir.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Ancak zero-shot ses klonlaması yoktur ve sesler Siri kalitesindedir, ama cpu'da çok daha hızlıdır).
- "Bağımlılık sorunları yaşıyorum" - Sadece Docker'ı kullanın, tamamen bağımsızdır ve headless modu vardır,
   daha fazla bilgi için docker run komutunun sonuna `--help` parametresini ekleyin.
- "Kesik ses sorunu yaşıyorum!" - LÜTFEN BUNUNLA İLGİLİ BİR ISSUE AÇIN,
   her dili konuşmuyoruz ve cümle bölme mantığını ince ayarlamak için kullanıcıların tavsiyesine ihtiyacımız var.😊
- "Bu ebook2videobook klasörünün yolu çok uzun" veya piper `Error processing file '.../phontab'` ile mi duruyor?
   Piper, espeak-ng verilerini `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br> konumundan okur
   (Windows'ta `python_env\Lib\site-packages\piper\espeak-ng-data`) ve 159 bayttan (Windows'ta 229) sonra açılamaz,<br>
   Bu nedenle klasör yolunun kendisi Linux/MacOS'ta en fazla 98 karakter, Windows'ta 179 karakter olmalıdır (ASCII olmayan bir karakter 2 ila 4 karakter olarak sayılır).<br>
   Başlatma komut dosyaları, herhangi bir şey yüklemeden önce her başlatmada bunu kontrol eder ve daha uzun bir klasörde, yüklü bir klasörde de durur.<br>
   Klasörü daha kısa bir yola taşıyın, `python_env` ve modeller de onunla birlikte taşınır (pip / pipx / Nix: ardından `E2V_HOME` öğesini yeni yoluna ayarlayın).

## ***** YOL HARİTASI *****
- Tüm Özellikler kamuya açık Katkılara açık ⭐
- Modelleri geliştirmemize yardımcı olmak için desteklenen dillerden herhangi birini konuşan kişilerden gelen her türlü yardım ⭐
- [x] Dönüştürmeyi başlatmadan önce Blokları/Bölümleri önizleme
- [x] Cerrahi metin değişikliği için dönüştürülen cümleye göre düzenleme
- [x] Müzik tanıtımları, aralıkları ve sonları oluşturun; aralıkları ve sonları düzenleyin
- [x] Ses, duraklama, kesinti ve daha fazla değişiklik için SML etiketi entegrasyonu
- [x] Farklı dillerde -h -help parametre bilgisi
- [x] PDF / JPG / BMP / PNG / TIFF için OCR taraması
- [x] Notebooklar Klasörü [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Çince metin bölmenin kelimeleri bölmemesini sağlamak ve duraklama zamanlamasını iyileştirmek [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker oluşturma
- [x] Podman beste
- [x] Kaggle Defter
- [x] Google Colab Not Defteri
- [x] Audiobookshelf entegrasyonu
- [x] E-kitap Çeviri seçeneği
- [x] Çıktı biçimi seçenekleri
- [x] Çoklu işlemeyle dönüştürme
- [x] Toplu e-kitap klasörü dönüştürme
- [x] GPU Aygıt algılama
- [x] Ses klonlama yüklemesi için herhangi bir arka plan referans sesini gürültüden arındırın
- [x] Özel ince ayarlı model yükleme

#### Kullanıcı İstekleri
- [ ] En azından xttsv2, fairseq, vits, piper için Avrupa Portekizcesi dil modeli ekleme (yardım memnuniyetle karşılanır)
- [ ] En azından xttsv2, fairseq, vits, piper için Sindhi dil modeli ekleme (yardım memnuniyetle karşılanır)

#### TTS motorları
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] FireRed Ses / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Balık - konuşma/ Balık Sesi (https://github.com/fishaudio/fish-speech)[cite: 1)
- [x] Higgs Ses TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1)
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice / LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] Kale TTS (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), ağırlık CC BY-NC 4.0 (yalnızca ticari olmayan kullanım)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Geveze (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Dizin - tts/ Dizin TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Konfüçyüs4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Noktalar TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT - SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Saksağan TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Yosun TTS Yerel / nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Cep TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradium Fononu (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Süpertonik (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Kaplumbağa (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonos2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonos3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Kabuk (https://github.com/suno-ai/bark)[cite: 1]
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (audio.cpp üzerinde KittenTTS Mini) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Readme Çevirisi
- [x] Arapça (ara)
- [x] Çince (zho)
- [x] İngilizce (ENG)
- [x] İspanyolca (spa)
- [x] Fransızca (fra)
- [x] Almanca (deu)
- [x] İtalyanca (ita)
- [x] Portekizce (por)
- [x] Lehçe (pol)
- [x] Türkçe (tur)
- [x] Rusça (Rusça)
- [x] Felemenkçe (Nld)
- [x] Çekçe (ces)
- [x] Japonca (jpn)
- [x] Hintçe (hin)
- [x] Bengalce (ben)
- [x] Macarca (Hun)
- [x] Korece (kor)
- [x] Vietnamca (VIe)
- [x] İsveççe (Swe)
- [x] Farsça (fas)
- [x] Yorubaca (yor)
- [x] Svahili dili (swa)
- [x] Endonezce (ind)
- [x] Slovakça (slk)
- [x] Hırvatça (hrv)

#### 💻 İşletim Sistemi Uyumluluğu
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (Desteklenmiyor)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Apple Silicon Mac
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Katkıda Bulunma
Bir sorunu veya çekme isteğini açmadan önce [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Python kodu normalleştirme kurallarını okuyun,
şube ve çekme talebi iş akışı, GUI göstergeleri ve README çevirileri, bir TTS motoru ekleme, test etme.

## Beta testleri için donanım bağışı aranıyor
Geliştirmemizi test etmek için her türlü donanımı kabul ediyoruz, örneğin:
- NVIDIA destek Cuda >= 11.8
- XPU bilgi kartları
- ROCm >=5.7 destekleyen ROCm AMD kartları
- HP Fury G10/G11 veya Dell 7780 I7 veya I9 dizüstü bilgisayar

## Kredi
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Araştırma ve üretimde kendini kanıtlamış, metinden konuşmaya yönelik bir derin öğrenme araç seti.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Hızlı ve yerel sinir ağı tabanlı metinden konuşmaya dönüştürme motoru.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- Zonos2 için ggml çıkarım kodu.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Zonos3-Mini için ggml çıkarım kodu.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Ggml ile çalışan, ses modelleri için hepsi bir arada, saf C++ çıkarım motoru.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- MusicGen'in yanı sıra ara geçişlerde kullanılan Google Magenta'nın müzik modeli (ağırlıklar CC BY 4.0).

<a id="special-thanks"></a>
## Özel Teşekkürler
Tüm mali ve koda katkıda bulunanlara, her katkı ve öneri E2V'nın kalitesini artırmaya yardımcı olur.