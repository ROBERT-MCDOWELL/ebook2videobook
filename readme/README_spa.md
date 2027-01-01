<a id="ebook2videobook"></a>
# 📚 De libro electrónico a audiolibro (E2V)
> [!NOTE]
**En desarrollo: ebook2videobook convierte un ebook en una película, ver [Storyboard of the movie](#storyboard).**<br>
Parte de [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, de Drew Thomasson y sus colaboradores (Apache 2.0),<br>
y sigue haciendo todo lo que hace ebook2audiobook: de ebook a audiolibro. La mayor parte de lo que sigue describe eso.<br>
Todavía no está en PyPI ni en Docker Hub: instálelo desde este repositorio y construya la imagen de Docker localmente.

Convertidor de CPU/GPU de libro electrónico a audiolibro con capítulos y metadatos<br/>
usando motores TTS avanzados y mucho más.<br/>
¡Admite la clonación de voz y 1696 idiomas!
> [!IMPORTANT]
**Esta herramienta está diseñada para su uso con libros electrónicos adquiridos legalmente que no sean de DRM.** <br>
Los autores no son responsables de ningún uso indebido de este software ni de las consecuencias legales resultantes. <br>
Utilice esta herramienta de manera responsable y de acuerdo con todas las leyes aplicables.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### ¡Gracias por apoyar a los desarrolladores de ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Ejecutar localmente
0. Instrucciones [![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Ejecutar de forma remota
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### g id="i1"Interfaz GUI/g
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Haga clic para ver imágenes de Web GUI</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demos

**Nueva demostración de voz predeterminada**

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Más Demos</summary>

**ASMR Voice**

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Voz de día lluvioso**

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Voz de Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Voz de David Attenborough**

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Ejemplo**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Tabla de Contenidos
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
## Rasgos
- 🔧 **Motores de TTS compatibles**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Convertir múltiples formatos de archivo**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **TextArea** para convertir directamente un texto corto en audio
- 🔍 **Escaneo OCR** para archivos con páginas de texto como imágenes
- 🔊 **Texto a voz de alta calidad** de voz casi en tiempo real a voz casi real
- 🗣️ **Clonación de voz opcional** con tu propio archivo de voz
- 🌐 **Admite 1696 idiomas** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Apto para personas con pocos recursos**: funciona con **2 GB de RAM / 1 GB de VRAM (mínimo)**
- 🎵 **Formatos de salida de audiolibros**: mono o estéreo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Guion gráfico del libro electrónico** creado por un LLM, en este equipo o en tu propio servidor: quién dice cada línea, personajes, escenas y planos, luego una voz por personaje, una imagen por plano y la música y el ambiente de cada escena, para corregir antes de la película ([see below](#storyboard))
- 🎬 **Película del ebook** (`mp4`), hecha con el audiolibro: las imágenes de los planos en movimiento lento, o animadas por un modelo de vídeo con los labios sobre la voz (GPU), las voces, los capítulos y los subtítulos ([see below](#storyboard))
- 🧠 **Etiquetas SML compatibles**: control detallado de descansos, pausas, conmutación de voz y más ([see below](#sml-tags-available))
- 🧩 **Modelo personalizado opcional** utilizando su propio modelo capacitado (XTTSv2, VITS, FAIRSEQ, PIPER, otros a pedido)
- 🎛️ **Modelos preestablecidos ajustados** entrenados por el equipo E2V<br/>
     <i>(Póngase en contacto con nosotros si necesita modelos adicionales ajustados o si desea compartir los suyos con la lista preestablecida oficial)</i>


<a id="hardware-requirements"></a>
##  Requisitos de hardware
- 2 GB RAM mín., se recomiendan 8 GB.
- VRAM mínima de 1 GB, se recomiendan 4 GB.
- Virtualización habilitada si se ejecuta en Windows (solo Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Los motores TTS modernos son muy lentos en la CPU, así que use TTS de menor calidad como YourTTS, Tacotron2, etc.</i>

<a id="supported-languages"></a>
## Idiomas admitidos
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Formatos de libros electrónicos compatibles
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Mejores resultados**: `.epub` o `.mobi` para la detección automática de capítulos

<a id="output-and-process-formats"></a>
## Formatos de salida y proceso
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- El formato del proceso se puede cambiar en lib/conf.py

## Etiquetas SML disponibles
- `[break]` — silencio (rango aleatorio **0,3-0,6 seg.**)
- `[pause]` — silencio (rango aleatorio **1.0–1.6 seg.**)
- `[pause:N]` — pausa fija (**N seg.**)
- `[voice:/path/to/voice/file]...[/voice]` — cambia la voz por defecto o la elegida en la interfaz o en la línea de comandos. `[voice:none]...[/voice]` — la voz integrada del modelo, si tiene una
- `[prompt]...[/prompt]` — el texto no se lee, es el prompt de una imagen de la película y de su movimiento. `[prompt:N]...[/prompt]` — lo mismo, en pantalla durante **N s**
- `[emotion:sadness]...[/emotion]` — Solo Zonos2 y Zonos3: emoción para un pasaje (felicidad, tristeza, asco, miedo, sorpresa, ira, otra, neutra; Zonos3 también calma, confusión) o una mezcla como `[emotion:sadness=0.7,neutral=0.3]`; otros motores la ignoran

**Consulta nuestro otro repositorio dedicado a añadir SML automáticamente en tu libro electrónico -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Antes de publicar una instalación o un problema de error, busque cuidadosamente en la PESTAÑA de problemas abiertos y cerrados<br>
para asegurarte de que tu problema no exista ya.**

>[!NOTE]
**El formato EPUB carece de una estructura estándar como lo que es un capítulo, párrafo, prefacio, etc.<br>
Por lo tanto, primero debes eliminar manualmente cualquier texto que no quieras que se convierta en audio.**


<a id="instructions"></a>
### Instrucciones
1. **Clonar el repositorio**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Instalar / ejecutar ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Nota para usuarios de MacOS: se instala homebrew para instalar los programas que faltan.</i>
     
   - **Lanzador de Mac**
     Doble clic `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     o
     Haga doble clic en `ebook2videobook.cmd`

     <i>Nota para usuarios de Windows: se instala scoop para instalar los programas que faltan sin privilegios de administrador.</i>
   
1. **Abra la aplicación web**: haga clic en la URL proporcionada en el terminal para acceder a la aplicación web y convertir libros electrónicos. `http://localhost:7860/`
2. **Para Enlace Público**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (todos los sistemas operativos, solo una vez instalado y con el Python de su carpeta python_env)

> [!IMPORTANT]
**Si el script se detiene y se ejecuta de nuevo, debe actualizar la interfaz GUI de gradio<br>
para permitir que la página web se vuelva a conectar al nuevo socket de conexión.**

<a id="pip-install"></a>
### Instalar con pip / pipx
Otra forma de instalar y ejecutar ebook2videobook, sin clonar el repositorio: pip instala el comando `ebook2videobook`<br>
(todos los sistemas operativos, cualquier versión de Python 3.8 o superior). El repositorio clonado con sus scripts de lanzamiento anteriores sigue funcionando de la misma manera.

1. **Instale el comando** desde este repositorio (todavía no está en PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   o con UV
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   o con pip
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Instalar / Ejecutar ebook2videobook**, con las mismas opciones que los scripts de lanzamiento:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Si no se encuentra el comando (la carpeta de scripts de pip no está en su PATH): `python -m ebook2videobook`

- El primer inicio copia ebook2videobook en `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` en Windows) y lo instala allí<br>
  con su script de lanzamiento, exactamente como lo harían `./ebook2videobook.command` o `ebook2videobook.cmd`.
- Para usar otra carpeta, configúrala `E2V_HOME` antes del primer inicio y mantenla configurada para los siguientes<br>
  (es decir, `export E2V_HOME=/data/ebook2videobook` en Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` y luego un nuevo terminal en Windows).<br>
  Mantén su ruta corta: 98 caracteres como máximo en Linux/macOS, 179 en Windows; consulta [Common Issues](#common-issues).
- Esa carpeta es una carpeta ebook2videobook normal: `./ebook2videobook.command` (`./e2v.sh`) y `ebook2videobook.cmd` (`e2v.cmd`) también funcionan en ella.
- Si esa carpeta ya contiene un ebook2videobook clonado o descargado, se inicia tal cual y pip nunca lo modifica.
- Rutas relativas proporcionadas a `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` y `--output_dir`<br>
  se leen desde la carpeta en la que se escribe el comando.
- No es necesario desactivar tu entorno virtual o tu entorno conda: ebook2videobook siempre se ejecuta en su propio `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (opcionalmente con `--docker_mode compose` o `--docker_mode podman`)<br>
  crea la imagen a partir de esa carpeta. Ejecute también los comandos `docker run` / `docker compose` que imprime desde esa carpeta:<br>
  sus `./ebooks`, `./audiobooks`... montajes y los archivos compose son relativos a él. La imagen admite las mismas opciones,<br>
  con rutas dentro del contenedor (`/app/...`), ver [Docker](#docker).
- **Actualización**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` o `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  El próximo inicio actualizará los archivos de la aplicación y conservará `python_env`, los modelos, las voces, los audiolibros y todo lo que hayas añadido a la carpeta.
- **Desinstalar**: `pip uninstall`, `pipx uninstall` o `uv tool uninstall` por sí solos solo eliminan el comando:<br>
  La carpeta y sus gigabytes de modelos se quedan. Primero, desinstala ebook2videobook con el comando:
  1. Saca tus audiolibros de la subcarpeta `audiobooks` de la carpeta: se eliminará todo lo que haya en la carpeta.
  2. `ebook2videobook --uninstall`<br>
     Ejecuta el desinstalador de la carpeta, que le pide que confirme y luego elimina los accesos directos y los programas que instaló<br>.
     (enumerados en `.installed`) y el contenido de la carpeta, y luego elimina la carpeta.
  3. Ejecute el último comando que se muestre para eliminar `ebook2videobook`, que depende de cómo lo haya instalado:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` o `pip uninstall ebook2videobook`.
  4. Si ha creado imágenes de Docker: `docker rmi ebook2videobook:<tag>` y `docker volume rm e2v_venvs`<br>
     (con Podman: `podman rmi localhost/ebook2videobook:<tag>` y `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Uso básico
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (todos los sistemas operativos)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Ruta a su archivo de libro electrónico
  - **[--voice]**: Ruta del archivo de clonación de voz (opcional)
  - **[--language]**: Código de idioma en ISO-639-3 (es decir: ita para italiano, eng para inglés, deu para alemán...).<br>
    El idioma predeterminado es eng y --language es opcional para el idioma predeterminado establecido en ./lib/lang.py.<br>
    También se admiten los códigos ISO-639-1 de 2 letras.


<a id="example-of-custom-model-zip-upload"></a>
###  Ejemplo de carga de un modelo personalizado en zip
  (debe ser un archivo .zip que contenga los archivos obligatorios del modelo. Ejemplo para XTTSv2: config.json, model.pth, vocab.json y ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Nota: el ref.wav de su modelo personalizado es siempre la voz seleccionada para la conversión</i>
     
- **<custom_model_path>**: ruta al archivo `model_name.zip`,
      que debe contener (según el motor tts) todos los ficheros obligatorios<br>
      (ver ./lib/models.py).

<a id="storyboard"></a>
### Guion gráfico de la película
De un ebook a una película: un LLM lee todo el ebook y escribe
   1. **su diálogo**: quién dice cada línea, y qué palabras exactamente. Las líneas están donde el ebook tiene comillas o rayas, en cualquier idioma y también cuando está traducido; el lector de [E2A-SML](https://github.com/DrewThomasson/E2A-SML) encuentra quién las dice.
      Todo lo demás es narración (voz en off).
      El LLM no lee igual de bien todos los idiomas: se le avisa cuando no encuentra a nadie para un tercio de las líneas o más. No puede saber cuándo un nombre es incorrecto, revise algunos.
   2. **sus personajes**, una ficha para cada uno: nombres, papel, género, edad, aspecto, carácter, voz, y cuál cuenta la historia, si hay uno.
      Empieza por los que hablan. Quien nunca habla está cuando el libro lo nombra a menudo o lo muestra más de una vez. Los nombres de los demás se dicen cuando la lista está hecha: una imagen puede mostrarlos igualmente, sin ficha ni retrato.
      La edad es la que dice el libro, o si no la más probable según lo que cuenta: un niño en la escuela, la madre de hijas adultas. La voz y el retrato se eligen con ella: corríjala en la ficha cuando sea incorrecta.
   3. **su esquema**: las escenas, cada una con lo que pasa en ella, su lugar y cómo es, la hora, el ambiente, quién está y cómo se interpreta:
      dónde está cada uno, qué hace. Una conversación larga en un mismo lugar se corta en escenas de unos 4 minutos, la película pasa de una a otra sin interrupción.
      Diga cuántos minutos dura la película: lo que la historia menos necesita se deja fuera, otras escenas se acortan, como hace un productor con una novela.
      Lo que queda está en las palabras del ebook, nada se reescribe. Por defecto se queda todo el ebook.
   4. **su guion**: los planos de cada escena que se queda: a quién se ve, el encuadre y lo que vemos mientras se oyen las palabras. Un plano dura unos 6 segundos, hasta 10 salvo que una frase sea más larga.
      El texto se corta donde termina una voz, una frase o un párrafo, nunca lo corta el LLM. Quién habla viene del diálogo: cada plano tiene como mucho una persona que habla, y su propio audio.

**El tipo del ebook** dice cómo se lee: la lista junto a **Guion gráfico**, o `--ebook_type`. Un manual no tiene personajes, una novela no tiene pasos que seguir.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Un ensayo y un ebook técnico no tienen parlamentos, tampoco cuando citan a alguien. Aun así puede añadir un personaje con ✚. Sus imágenes no muestran nada que leer: un modelo de imagen no escribe bien ninguna palabra, número ni fórmula.
El tipo es para todo el ebook, no para un capítulo: sus personajes y sus lugares son los mismos en todas partes. La lista conserva su elección para el siguiente ebook. Con otro tipo el ebook se vuelve a leer, solo queda lo que está bloqueado; en un ensayo o un ebook técnico los personajes de antes quedan fuera de la película, y vuelven con un tipo que los tenga.
Un proyecto hecho antes de que hubiera tipos es una novela, no se vuelve a leer.

Luego, sin el LLM, cada personaje que habla recibe **una voz** de `voices/` de su edad y género, solo para sus propias palabras: `said Alice` se queda con la voz en off, que tiene la voz del audiolibro.
El personaje que cuenta la historia y la voz en off son la misma persona: recibe una de su edad y género si usted no ha dado ninguna.
Funcionan todos los motores TTS, los que clonan una voz dan el mejor resultado.

Después un modelo de imagen dibuja **sus imágenes**, en esta máquina: una de cada personaje y lugar, y a partir de ellas una de cada plano, para que una cara, la ropa y una habitación sigan siendo las mismas de un plano a otro, vistas tan de cerca como dice el encuadre.
El LLM escribe en inglés lo que lee el modelo de imagen.

Por último se hace **la película** con el audiolibro, `<audiobook name>.movie.mp4` junto a él: la imagen de cada plano mientras se leen sus palabras, con un zoom o una panorámica lentos, el audio, los capítulos y los subtítulos, que también están en `<audiobook name>.movie.vtt`.
No necesita GPU.

Con una GPU de 12 GB o más, un modelo de vídeo puede **poner los planos en movimiento**, cada uno a partir de su imagen: el personaje al que se ve hablar dice sus palabras, con los labios sobre su voz, quieto mientras el narrador sigue (`said Alice`), y los demás planos se mueven como lo escribió el LLM: un gesto, hojas, luz.

Cómo usarlo:
   - **Interfaz web**: marca **Storyboard** y convierte. Después de la vista previa de los capítulos, si está habilitada, el LLM lee los diálogos, los personajes, lo que sucede y las escenas: esto lleva un tiempo. Solo se leen los capítulos que has conservado.
     A continuación, se muestra el guion gráfico, una página para todo. **En la parte superior**, lo que sucede en todo el libro electrónico. **Debajo**, la lista de los capítulos y, al lado, el panel del capítulo seleccionado: su resumen, sus opciones, sus personajes, sus escenas y sus planos.
     🡆 da el siguiente paso y vuelve al mismo panel, que ahora contiene más elementos: las tomas de cada escena y las voces, una imagen de cada personaje y lugar, y luego las imágenes y los sonidos de una escena, a modo de muestra. El texto situado encima de 🡆 indica cuál es el siguiente.
     El último 🡆 hace que falte todo lo demás, es decir, el audiolibro y la película. 🡄 vuelve a la página principal y se guardan los cambios.
     Puede corregir cualquier cosa en cualquier momento; 🡆 a continuación, solo se vuelve a hacer lo que cambia con su corrección. Haga clic en un título del panel para plegar su parte.
     Lo que has corregido se mantiene, no hay nada que marcar: lo que tiene 🔒 en una lista se mantiene, el ⇄ debajo de esta lista solo sustituye el resto.
     Para deshacerte de una voz, una imagen o un sonido, el símbolo ⇄ que aparece junto a ellos crea otro. Una escena se mantiene tal y como la has corregido hasta que la vuelvas a corregir.
     El texto en inglés de una imagen o de un sonido también permanece hasta que cambia el personaje, el lugar o la escena de la que habla.
     Los resúmenes se presentan en el idioma de la interfaz. Un capítulo muy corto no tiene ninguno. Solo están ahí para ayudarte: la película no los usa y la línea de comandos no los crea.
     Mientras **Guion gráfico** está marcado, solo puede elegir un formato de salida con vídeo: `mp4`, `mov` o `webm`.
     - **Las opciones de la película**. Las listas que aparecen junto a **Storyboard**, en la página principal, se refieren a toda la película: el tipo de libro electrónico, el LLM, el modelo de imagen o la ausencia de imágenes, el **estilo** de las imágenes, el tamaño de la película o la ausencia de película, su movimiento y su sonido.
     El estilo es cine, animación 3D, dibujos animados, cualquier otro de la lista, o sus propias palabras en inglés. Automático: el LLM elige el que le va bien al libro.
     Cada capítulo tiene su propio estilo, movimiento y sonido en la parte superior de su panel, todo en **Automático**: como indica la página principal, también cuando lo cambies allí más tarde. Elige otro y solo este capítulo lo tendrá.
     Un capítulo con música o ambiente también tiene su propio estilo de música y sus propios volúmenes, también en **Automático**: como indica **Toda la película**. Selecciónalos o escríbelos.
     El LLM, el modelo de imagen y el tamaño son los mismos para todos: el LLM lee todo el ebook, un personaje lo dibuja un solo modelo, y una película tiene un solo tamaño.
     - **Toda la película**, debajo del resumen: haz clic para abrirla. Escribe la **duración de la película** y, a continuación, ✂: cada escena se mantiene (✔), se acorta (✂) o se omite (✖). En función de lo que pierda la historia sin ella, siempre cuenta la última.
     Esto es una propuesta: cámbiala por cualquier escena. Tus elecciones se mantienen (🔒) con otra duración; ✂ las compensa con las otras escenas. **Automático** recupera las tuyas: la escena es lo que le proporciona la duración de la película.
     La duración es una estimación, 13 letras por segundo y un segundo de silencio entre dos planos: una voz lenta hace una película más larga.
     Se van frases enteras, nunca una parte de una, y no se escribe nada en su lugar: lea lo que queda de una escena importante, un LLM pequeño puede dejar fuera aquello de lo que habla una frase posterior.
     Lo que se deja fuera no se lee, no se dibuja ni está en el audiolibro, pero se queda en el archivo del proyecto: vuelva a ponerlo cuando quiera, 🡆 entonces solo hace lo que falta.
     En su lugar, contar la historia con otras palabras, menos, [summarize the ebook](#summarize-ebook) primero y convertir su resumen.
     También incluye la narración, leída por la voz en off o no, y, una vez que hay sonidos, el estilo de la música (**Automático**: el LLM elige el que mejor se adapta al libro) y los volúmenes.
     - **Personajes**: los que aparecen en este capítulo. Un personaje es el mismo en todos los capítulos, y lo mismo ocurre con un lugar: una corrección lo cambia en todas partes.
     ✚ añade un personaje y 🗑 elimina uno. Otra lectura puede volver a encontrarlo: desmarque mejor **En la película** para dejarlo fuera definitivamente.
     ⇄ busca de nuevo los caracteres de todo el libro electrónico. Conserva los que has corregido y, una vez que continúas con 🡆, los conserva todos (🔒): a partir de entonces, otra lectura u otros capítulos solo añaden nuevos.
     Todavía puede corregirlos. Para que uno se vuelva a leer, 🗑 y luego ⇄.
     Suelte **su imagen de un personaje** en su ficha, y tiene ese aspecto en toda la película: ver **Sus imágenes** más abajo.
     La hoja también tiene la voz: escucha una muestra, elige otra o deja que ⇄ lo haga. La lista también incluye las voces que has subido a la página principal. La voz en off está por encima de los personajes.
     - **Escenas**: las de este capítulo. ⇄ Búscalas de nuevo debajo de la lista.
     El **lugar** de una escena es donde ocurre, como el decorado de una película. Todas las escenas con el mismo lugar comparten su aspecto y su imagen: una corrección, o su propia imagen de él, las cambia todas.
     Elija otro lugar, o escriba uno nuevo, para mover solo esta escena.
     **Cómo se interpreta** es lo que pide a los actores: escríbalo a su manera, y el ⇄ de la escena rehace sus planos a partir de ello.
     La escena también tiene su música y su ambiente: el texto de cada uno y un reproductor. Desmarca la casilla para crear una escena sin ella, corrige el texto y luego pulsa ⇄, o suelta un archivo tuyo sobre ella.
     - **El guion de la escena**, plano a plano: haz clic en un plano o en su imagen para corregirlo. ✂ corta una escena o un plano en dos, ⤒ lo une al anterior, **En la película** omite un plano o lo vuelve a incluir.
     **Quién lo dice** es donde se comprueba el diálogo: elige a alguien o escribe un nombre nuevo, lo que añade este personaje. Primero, marca la casilla que hay debajo para asignar el nuevo nombre a todas las líneas del anterior. **—** es nadie: lo dice la voz en off.
     Un texto del ebook puede ser un **prompt** en lugar de un parlamento: elija 🎬 **Prompt** como voz de su plano. Su texto es entonces lo que muestra la imagen, y cómo se mueve, durante los segundos que elija, y nadie lo lee.
     En el propio ebook, o en sus capítulos en la interfaz, `[prompt]...[/prompt]` alrededor de un texto hace lo mismo, también alrededor de uno que añada: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     El LLM solo lo traduce al inglés.
     El botón 🎬 de una escena lo hace para toda su narración, y desmarcar **La voz en off lee la narración** en **Toda la película** la deja fuera de todo: solo se oye a los personajes.
     El audiolibro tiene los mismos silencios, los subtítulos no tienen nada ahí.
     - **Las imágenes** están donde deben estar: en la ficha del personaje, del lugar o del plano. Los personajes y los lugares se dibujan una vez más para cada estilo que tenga un capítulo.
     Un personaje o un lugar tiene una imagen para cada estilo en el que se ve, con el mismo aspecto y las mismas palabras. Sus propias imágenes quedan como están en todos los estilos.
     Corrige el texto en inglés o la iluminación de la escena, y ⇄ junto al texto vuelve a dibujar esta. 🖼, en la parte superior del panel, crea todas las imágenes y los sonidos que faltan en este capítulo.
     Suelta una imagen tuya sobre la que se muestra para sustituirla. Para conservar una imagen dibujada, independientemente de lo que corrijas más tarde, descárgala y vuelve a soltarla: entonces será tuya.
     - **El movimiento** de la película es zoom lento, quién habla o cada plano. Cada plano tiene entonces su propio: **automático** (un diálogo de alguien visto lo suficientemente cerca habla, el resto se mueve o no como indica la lista), habla, se mueve o solo zoom lento, y qué se mueve, en inglés.
     Una vez hecha la película, ✎ tiene ambas cosas para el plano de la frase: ✔ las conserva, ⇄ hace de nuevo este plano.
     ✔ sin ningún cambio da otra toma.
     - **Archivos**: debajo de la lista de capítulos, ↧ descarga el proyecto, 🡅 vuelve atrás y 📜 descarga el guion de toda la película para leerlo o imprimirlo, en [Fountain](https://fountain.io), el formato de texto de los programas para guiones.
     - **La película** se reproduce por encima del audiolibro; ↧ ofrece ambos. Para corregir una frase, detén la película en ella, ✎ y luego ⇄: el audiolibro y la película se vuelven a crear, pero solo la imagen de esta frase se vuelve a animar.
     Todo es como fue para el capítulo entero: sus voces, los ajustes del motor TTS cuando se convirtió, diga lo que diga ahora la página principal, y su estilo.
     La imagen no se vuelve a dibujar.
   - **Modo sin interfaz**: las mismas fichas están en un archivo de proyecto, `<ebook name>.story.json`
     La opción `--story` necesita un `--output_format` con vídeo: `mp4` (el predeterminado), `mov` o `webm`.
     1. Escribir quién dice cada línea y parar ahí:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        En `"dialogue"`, corrija el `"speaker"` de una línea: un personaje, un nombre nuevo, `"?"` para alguien sin nombre, o vacío para el narrador. Añada `"locked": true` para conservarla cuando el ebook se vuelva a leer.
        Deje su `"chapter"` y sus `"spans"`, que dicen dónde está en el texto. Cuando ya hay escenas, corregir quién habla en un plano cambia también su línea, y al revés.
        Luego escribir los personajes:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Edite el archivo: `"locked": true` conserva un personaje como está, `"keep": false` lo deja fuera, `"narrator": true` es el que cuenta la historia (ninguno: una voz en off).
        Solo `"name"` es obligatorio, así que también puede escribir el archivo usted mismo antes de la primera ejecución.
     3. Escribir las escenas y lo que la película toma de ellas, y parar ahí. `--movie_length` es cuántos minutos dura, más o menos, `0` o nada, todo el ebook:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Cada escena tiene su `"outline"`: `keep`, `shorten` o `leave_out`, y su `"weight"`, lo que la historia pierde sin ella: `main`, `useful` o `extra`.
        Otra duración hace de nuevo el esquema, la misma lo deja como lo corrigió.
        `"outline_locked": true` conserva su elección sea cual sea la duración. En una escena que se acorta, `"keep": false` deja un plano fuera. Si no hay ninguno, los elige el LLM.
        `"movie_length"` en el archivo es lo mismo que la opción.
     4. Escribir los planos y parar ahí. Un texto ya leído no se vuelve a leer. El guion también se escribe para leerlo, junto al archivo del proyecto: `<ebook name>.fountain`.
        Una corrección va en el archivo del proyecto, no ahí:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Edite las escenas: `"locked": true` conserva una como está. El texto de un plano está en sus `"sentences"`, una por línea: mueva una línea al plano anterior o al siguiente para cambiar dónde empieza, copie un plano y reparta sus líneas para cortarlo en dos.
        `"kind"` es `narration`, `speech`, `thought` o `prompt`, `"speaker"` un personaje o `"?"` para otra persona, `"spoken"` solo las palabras que dice este personaje, sin el `said Alice` del narrador (vacío: todo el texto).
        Nadie lee un `prompt`, su texto es lo que muestra la imagen, durante sus `"seconds"` (de 1 a 60, sin ellos de 4 a 8 según la longitud de su texto).
     6. Elegir las voces y parar ahí:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Edite las `"voices"`: `"file"` es una voz de `voices/` (`eng/child/female/DaisyStudious.wav`), un archivo de audio junto al archivo del proyecto o la ruta de cualquier otro, limpiado como el de `--voice`.
        Vacío: lo lee la voz en off, la entrada con el nombre `""`. `"locked": true` la conserva cuando cambia la edad o el género del personaje.
        `"narrate_speeches": false` deja fuera lo que dice la voz en off dentro de un parlamento (`said Alice`): ahí solo se oyen las palabras de los personajes.
        `"narrate": false` deja fuera toda la narración.
     8. Dibujar los personajes y los lugares (`--story_step looks`), y luego los planos (`--story_step images`). `--image_style` elige el estilo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` da otra cosa a algunos capítulos: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Los números son los `"chapter"` de las escenas, los valores los de `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` y `--ambience_volume`.
        Lo que no está ahí es como en la película.
        Un personaje o un lugar tiene su imagen en estos estilos en su `"styled"`.
     9. Las imágenes están junto al archivo del proyecto, en `<ebook name>.story_pictures/`. Cada personaje, lugar y plano tiene su `"picture"`:
        `"text"` es lo que el modelo de imagen lee de ella (el estilo, los aspectos, el lugar y la `"light"` de la escena se añaden a un plano), `"seed"` otro número para otra imagen, `"file"` puede ser una imagen suya, `"locked": true` conserva la que tiene.
        Solo se vuelve a dibujar lo que cambia una corrección: un nuevo aspecto de Alice, y los planos en los que se la ve.
        Para dar su imagen de un personaje o de un lugar antes de eso, basta una ruta: `"picture": "alice.jpg"`, junto al archivo del proyecto.
     10. Ejecútelo de nuevo sin `--story_step` para el audiolibro y su película, o para todos los pasos de una vez. `--movie_size` es `480p`, `720p`, `1080p` o `none` para el audiolibro solo, `--image_model none` deja fuera las imágenes, y por tanto la película:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` pone en movimiento los planos en los que se ve hablar a un personaje, `all` también los demás. Cada plano tiene su `"motion"`:
         `"mode"` es `auto`, `speaks`, `moves` o `still`, `"text"` lo que se mueve, en inglés (vacío: lo escribe el LLM), `"seed"` otro número para otra toma.
         Con `all`, `--motion_model ltx` ofrece las tomas en las que nadie habla a un modelo más grande; consulte **Movimiento** más abajo.
         Désela también a `--story_step images`, para leer y corregir estos textos antes de la película. Solo se hace de nuevo lo que cambió:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` pone música bajo las voces, `ambience` los sonidos del lugar, `all` ambos. Désela a `--story_step sounds` para escribirlos y hacerlos, y parar ahí.
         Cada escena tiene su `"music"` y su `"ambience"`: `"text"` es lo que lee el modelo de sonido, en inglés, `"seed"` otro número para otra versión, `"file"` puede ser un archivo suyo, `"on": false`, o simplemente `"music": false`, la deja fuera.
         `"music_style"`, `"music_volume"` y `"ambience_volume"` (en porcentaje) son para toda la película, como `--music_style`, `--music_volume` y `--ambience_volume`, `"chapter_options"` da otros a un capítulo: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     La interfaz acepta el mismo archivo (🡅 y ↧ debajo de la lista de capítulos), o un archivo zip del mismo con sus imágenes y sonidos, que ↧ proporciona una vez que los tiene.
   - **LLM**: se descarga en el primer uso (2,7 GB el más pequeño) y lo ejecuta llama.cpp en su GPU, o lentamente en la CPU. `--llm_model` elige otro, también cualquier archivo `.gguf`.
     En un Mac con CPU Intel, llama.cpp no tiene paquete: se compila la primera vez, de 5 a 30 minutos, con el `cmake` que instala e2v y el compilador de macOS (`xcode-select --install`).
     Un LLM es lento en esas máquinas, sobre todo con 8 GB de RAM: otro ordenador puede ser su servidor, ver más abajo.
   - **Sus imágenes** de personajes y lugares, en JPEG, PNG o WebP: el LLM mira cada una y escribe lo que ve, y esas palabras, no las de la ficha, están en el prompt de cada plano con ese personaje o ese lugar.
     Puedes corregirlos en la ficha del personaje o del lugar. `flux2-klein` también se basa en la propia imagen: misma cara, misma ropa.
     `dreamshaper-lcm` toma la cara y el pelo de su imagen de un personaje, y solo tiene las palabras para la ropa y los lugares.
     Lo que mejor funciona es una sola cara mirando a la cámara, no demasiado lejos. Para ver, el LLM necesita un archivo más, que se descarga la primera vez (0,7 GB el más pequeño). Un archivo `.gguf` suyo necesita su archivo `mmproj` al lado, su propio servidor un modelo que lea imágenes: sin eso, se usan las palabras de la ficha y se le avisa.
   - **Su propio servidor LLM** (Ollama, LM Studio, vLLM, una API en la nube...): `--llm_url`, también para la interfaz web. El texto del ebook, y sus imágenes de personajes y lugares, se envían a ese servidor.
     Se usa su primer modelo, `--llm_model` elige otro. Una clave de API va solo en el entorno, nunca en la línea de comandos ni en la interfaz: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Modelo de imagen**: `--image_model`, se descarga en el primer uso. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB), para una GPU de 12 GB o más, conserva las caras, la ropa y los lugares.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB), para una GPU más pequeña o una CPU, es más sencillo.
     Conserva la cara y el pelo de cada personaje, del retrato que dibujó o de su imagen, con [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2,6 GB más): vuelva a dibujar un retrato hasta que le guste, todos los planos lo siguen.
     La ropa y los lugares solo siguen los aspectos escritos, y también dos personas vistas de lejos, y tres o más en un plano: sus caras se mezclarían.
     Una risa o un grito es más suave con una cara conservada. En una CPU de 4 núcleos una imagen tarda unos 30 segundos con él y de 1,5 a 4 minutos con `flux2-klein`: use una GPU para una novela entera.
   - **Película**: `--movie_size`, 720p por defecto. En una CPU de 4 núcleos se hace unas 6 veces más rápido de lo que dura, `1080p` a la mitad de esa velocidad. Una hora ocupa unos 0,5 GB, y otro tanto en la carpeta de la conversión, para corregir una frase sin hacerlo todo de nuevo.
     Un borde liso alrededor de una pintura se recorta. Las imágenes tienen unos 1024 píxeles de ancho: `1080p` da una película más fluida, no más nítida. Los planos de una escena de menos de 2 segundos comparten una imagen.
   - **Movimiento**: `--movie_motion`, ninguno por defecto. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB de descarga) para los personajes que hablan, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) para los demás planos, en una GPU de 12 GB o más, y 32 GB de RAM: leen las voces y los textos con un modelo de 18 GB, que pasa al disco cuando falta memoria.
     En una CPU funciona, pero tarda alrededor de una hora por segundo de película.
     `--motion_model ltx` entrega estas otras imágenes a [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), un modelo mucho más grande, para una GPU de 16 GB o más: lo que no quepa en ella espera en la RAM, hasta 32 GB, y se vuelve a leer del disco con menos.
     Primero, acepte sus condiciones en su página con su cuenta de Hugging Face y asigne a `HF_TOKEN` un token de esta cuenta. Su licencia es gratuita si se obtienen menos de 10 millones de dólares de ingresos al año.
     Sus clips tienen una resolución de 1024 x 576, el tamaño de las imágenes, y una duración de hasta 19 segundos. Los personajes que hablan se quedan con Kandinsky S2V Lite, el único que mueve los labios al hablar.
     Los clips de Kandinsky son de 864 x 480. Todos ellos se agrandan para `720p` y `1080p`, y se mantienen en `<ebook name>.story_pictures/`: una conversión que se detuvo continúa a partir de ahí. El archivo zip de la interfaz los deja fuera.
     Un parlamento dura al menos 4,7 segundos para el modelo, incluso una sola palabra. Un plano que no se puede hacer conserva su zoom lento, la película nunca se para por eso.
     Habla mejor con una sola persona en la imagen: con dos, la otra también puede mover los labios, elija `still` o `moves` para este plano.
   - **Sonido**: `--movie_sound`, ninguno por defecto. La música viene del modelo de los interludios (`--interlude_model`), según el ambiente de la escena: las escenas de un capítulo con el mismo ambiente comparten una.
     El ambiente sonoro viene de [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB de descarga), según su lugar y su hora. Ambos bajan antes de que alguien hable y vuelven después, y dejan sitio a un interludio.
     En una escena larga la música descansa de vez en cuando. En una CPU de 4 núcleos cuente unos 2 minutos para cada uno, el mismo se hace una sola vez.
     Solo los tiene la película, el audiolibro queda como está. Están en `<ebook name>.story_sounds/`. Un sonido que no se puede hacer se deja fuera, la película nunca se para por eso.

### Guía detallada con la lista de todos los parámetros disponibles
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (todos los sistemas operativos)
     ```bash
     ebook2videobook --help
     ```
   - **O para todos los sistemas operativos**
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

NOTA: en el modo gradio/gui, para cancelar una conversión en ejecución, simplemente haga clic en la [X] del componente de carga de libros electrónicos.
CONSEJO: si necesita una pausa más, añada '[pause:3]' durante 3 segundos, etc.

<a id="docker"></a>
### Docker
1. **Clonar el repositorio**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Construir el contenedor**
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
4. **Ejecutar el contenedor:**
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
- NOTA: MPS no está expuesto en Docker, por lo que se debe usar la CPU
- NOTA: El volumen denominado `e2v_venvs` conserva los motores de TTS instalados en su propio entorno virtual (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS, etc.).
  entre ejecuciones del contenedor, para que no se reinstalen cada vez. Para restablecerlos: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Herramientas
Herramientas independientes, ejecutadas con el Python propio de e2v (`python_env`, creado en el primer arranque de e2v).

<a id="preload-models"></a>
### Precargar modelos para instalaciones sin conexión: `tools/preload_models.py`
Descarga todos los modelos que usa e2v (motores TTS y sus fine-tunes, conversión de voz, stanza, pyannote, demucs,
aislador de voz, interludios musicales, el LLM, el modelo de imagen y los modelos de vídeo del guion gráfico, paquetes de argos-translate, datos de tesseract, jieba y las voces) en una sola carpeta organizada
exactamente como `./models`, por ejemplo una memoria USB. En la máquina sin conexión, copie esa carpeta en `./models` de e2v
y la carpeta `voices` escrita a su lado en `./voices` de e2v.
Cada tarea terminada se registra en `<models_dir>/.e2a_downloads.json`: una nueva ejecución omite lo que ya está hecho y vuelve a empezar
lo que se interrumpió (ctrl-c, fallo, memoria desconectada) tras eliminar sus archivos parciales.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` lista las tareas y su estado (hecha, interrumpida, pendiente) sin descargar nada.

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
### Traducir ebooks fuera de e2v: `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Traduce archivos EPUB/AZW3, una carpeta completa (`-r` para sus subcarpetas) o una lista de rutas (`@list.txt`)
a ebooks traducidos, sin conexión, con el plugin de calibre Argos Translate incluido en
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Independiente de la conversión a audiolibro: solo escribe ebooks.
Necesita calibre (ya requerido por e2v) y funciona con el `python_env` y los paquetes argos-translate de e2v:
un par de idiomas que e2v ya usa no se vuelve a descargar, uno que falta se descarga en el primer uso.
El plugin se instala en el primer uso en el perfil de calibre propio de e2v (`./run`), su calibre queda intacto.
`--to fra,ara,spa` traduce a varios idiomas a la vez, un ebook por idioma, y `--to all` a todos los
idiomas que alcanza el origen (`--from`, si no el idioma de cada libro; solo los pares instalados con `--no_download`).
`--list --from eng` lista los idiomas a los que traduce el inglés (instalados, descargables o a través del inglés para
otro origen).
Los demás formatos que lee `ebook-convert` de calibre (PDF, DOCX, MOBI, TXT, ...) se convierten a EPUB una sola vez, antes del
primer idioma, y se traducen como EPUB: `--from` es necesario cuando no indican idioma, como suele pasar con PDF y TXT.
Sin `-o` ni `--output_dir`, cada traducción se guarda junto a su libro como `<name>.<lang>.<ext>`,
y se omite un libro cuya traducción ya existe (`--overwrite` para volver a traducirlo).
Los lanzadores de la carpeta `tools/` ejecutan `tools/translate_ebook/translate_ebook.py` con `python_env`, sin nada que activar,
desde cualquier carpeta (las rutas relativas se toman desde donde se inicia):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - O directamente con el Python de `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Si se inicia con cualquier otro Python,
     el script se vuelve a iniciar con el de `python_env`.
   - **Docker**: ejecútelo dentro del contenedor e2v, p. ej. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     con las rutas vistas desde el contenedor.
   - **Velocidad**: argostranslate usa sus propios valores por defecto (CTranslate2 elige los hilos y el tipo de cálculo más rápido,
     int8 en CPU), no el hilo único en float32 de e2v. Defina `ARGOS_INTRA_THREADS` o `ARGOS_COMPUTE_TYPE` para cambiarlos.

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
### Resume un libro electrónico a partir de e2v: `tools/summarize_ebook/summarize_ebook.py`
Escribe un libro electrónico corto a partir de uno largo: lo que sucede en todo el libro y, luego, en cada uno de sus capítulos, en unas pocas frases.
Dale este breve libro electrónico a e2v para escucharlo o para hacer una pequeña película con el [storyboard](#storyboard).
Lee todos los formatos que lee e2v, y el LLM es el del guion gráfico: se descarga en el primer uso, en este equipo o en su propio servidor con `--llm_url`.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/summarize_ebook/summarize_ebook.py '/path/to/book.epub'
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\summarize_ebook\summarize_ebook.py "C:\path\to\book.epub"
     ```
   - El resumen es `<ebook name>.summary.epub`, junto al libro electrónico. `-o` da otro nombre, `.txt`, para un texto sin formato.
   - `--sentences` es la longitud: 6 frases como máximo para cada capítulo de forma predeterminada, hasta 30.
   - `--to fra` lo cuenta en un idioma distinto al del libro electrónico. Los títulos de los capítulos se mantienen como están.
   - `--language` es necesario para un PDF, TXT, DOCX... que no indica su idioma.
   - `--list_chapters` imprime los capítulos, `--chapters 3-14` solo imprime estos: sin el prefacio ni el índice.
   - Se omiten los capítulos de menos de 600 letras, la portada o la dedicatoria, así como la licencia de Project Gutenberg.
   - Si se interrumpe, el mismo comando continúa donde se detuvo.
   - **Velocidad**: en 4 núcleos de CPU con el LLM más pequeño, una novela de 26 000 palabras (12 capítulos) tardó 20 minutos. Una GPU es mucho más rápida, y un LLM más grande comete menos errores: el más pequeño a veces confunde quién hace qué.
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
### Comprueba si hay alucinaciones en un audiolibro: `tools/check_audiobook_hallucinations.py`
Enumera las frases de un audiolibro e2v terminado que no dicen su texto: balbuceo, una palabra o una frase dicha dos veces.
o se omite, murmura antes o después del texto, una frase demasiado larga o demasiado corta para su texto (XTTS y los demás
Los motores autorregresivos lo hacen de vez en cuando). Solo informe: el audiolibro no se modifica, tú decides qué volver a hacer.
Lee el `.vtt` e2v escribe junto a cada audiolibro (una señal por frase), transcribe cada frase con
`facebook/mms-1b-all` (1162 idiomas, aproximadamente 4 GB, descargados en `./models/tts` al usarse por primera vez) y compara las
letras de ambos textos, romanizadas, por lo que funciona cualquier sistema de escritura. Los límites provienen del propio libro (las medianas de todas sus
oraciones), los nombres o un texto difícil los aumentan para todo el libro, mientras que una alucinación destaca.
Las frases de menos de 10 letras y las que aún contienen dígitos solo se someten a la comprobación de longitud, al igual que las lenguas que MMS no conoce.
Se detecta una palabra omitida de 5 letras o más (las 19 en oraciones XTTS leídas con una palabra omitida), una vez en un breve lapso de tiempo.
del audio que lo rodea confirma que no está ahí: el reconocedor omite una palabra al principio o al final de una oración larga.
que escucha por sí mismo. Por lo general, no se trata de una palabra de 3 o 4 letras que falte: el reconocedor también omite palabras cortas en audios de buena calidad.
Cada frase marcada se imprime en cuanto se encuentra, y todas ellas se vuelven a mostrar en una tabla al final, por bloque y
números de las frases tal y como las numera e2v (a partir de 0). Cada oración con su problema, su texto, lo que se escuchó en su lugar y
sus medidas se guardan en `<audiobook>.hallucinations.json`. Mientras se ejecuta, una oración se evalúa en función de las oraciones anteriores
La tabla del libro completo: una frase impresa al principio puede borrarse al final, como indica la línea debajo de la tabla. Los números proceden del `.vtt` (e2v nombra cada señal `block <n> sentence <n>`); en un audiolibro realizado anteriormente,
Los bloques se cuentan a partir de sus capítulos, después de que un bloque quede fuera de la conversión.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Una carpeta comprueba todos los audiolibros que contiene que tengan su `.vtt` (todas las partes de un audiolibro dividido).
   - `--language` es necesario para un libro traducido: su etiqueta de idioma indica el idioma del libro electrónico.
   - **Dispositivo**: `--device` adopta los nombres de e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` o `jetson` (media precisión en
     las GPU, pero MPS). De forma predeterminada, es aquel para el que se instaló e2v, y la CPU cuando no se puede utilizar ese.
   - **Velocidad**: 7,6 minutos de audio tardaron entre 2,3 y 5,4 minutos en 4 núcleos de CPU; una GPU es la opción ideal para un libro entero.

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
### Convertir un capítulo del guion gráfico en vídeo: `tools/chapter2video/chapter2video.py` (prototipo)
Hace la película de un capítulo del [storyboard](#storyboard) sin convertir todo el ebook, para probar voces e imágenes en él: una voz por personaje, una imagen por plano con un zoom o una panorámica lentos, subtítulos que se pueden desactivar.
Lee `<ebook name>.story.json`, corregido o no: quién habla, los planos y lo que muestran vienen de ahí.
Los modelos y los paquetes se descargan en el primer uso.
   1. Cada personaje que habla tiene la voz elegida para él en el guion gráfico (`--story_step voices` o la interfaz); de lo contrario, se le asigna una de las `voices/` de su edad y género. En cuanto a las palabras que dice, solo «dijo Anna» se mantiene con la voz del narrador. e2v lee el capítulo con el motor de `--tts_engine` (solo se ha probado con XTTS). Se le proporcionan las opciones que esta herramienta no conoce (`--speed`, `--temperature`...).
   2. Las tomas contienen las imágenes del guion gráfico (`--story_step images`) o de la interfaz. Las que faltan se dibujan de la misma manera, junto al guion gráfico, con el LLM (`--llm_model`, `--llm_url`) y el modelo de imagen (`--image_model`) de e2v.
   3. Se monta como la película de un ebook entero, cada imagen cambia cuando empieza su plano.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - De una sola vez: si se le da un ebook en lugar del guion gráfico, primero hace que e2v escriba el guion gráfico (se lee todo el ebook).
   - Para corregir quién habla, un plano o un aspecto, edite el guion gráfico en la interfaz web o a mano, también lo que lee el modelo de imagen (`"picture"`).
     Las voces están en `voices.json`, en la carpeta de trabajo (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` escribe ambos y se para. Lance de nuevo el mismo comando y solo se rehace lo que depende de una corrección.
   - Una imagen corregida se vuelve a dibujar sola. Una voz, una persona que habla o una frase corregida hace que se diga de nuevo todo el capítulo.
   - Una voz o un texto en inglés que ha corregido se queda hasta que la ficha o el plano del que viene cambia en el guion gráfico.
   - Un personaje con `"keep": false` no se dibuja ni recibe voz. A alguien que el guion gráfico no nombra (`?`) lo lee el narrador.
   - Los planos de menos de `--min_shot` segundos comparten la imagen de sus vecinos en la escena.
   - **Velocidad**: en 4 núcleos de CPU, un capítulo de 110 palabras (un vídeo de 1 minuto) tardó 8 minutos para el guion gráfico, de 2 a 3 para los textos en inglés, 5 para las voces (XTTS) y de 20 a 30 segundos por imagen con `dreamshaper-lcm`; `flux2-klein` necesita de 1,5 a 4 minutos para cada una.
     Una GPU es lo indicado para un capítulo de verdad.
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
## Voces clonadas
Puedes subir cualquier audio de voz en cualquiera de los formatos de audio admitidos, la duración ideal es de alrededor de 1 a 5 minutos.
No importa si la grabación tiene un fondo ruidoso o si se reproduce música sobre ella: E2V limpiará la voz por ti.
El fondo se elimina con demucs (htdemucs) de forma predeterminada o con el [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
en audio.cpp con `default_voice_separation_engine = 'voice_isolator'` en `lib/conf.py` (demucs se hace cargo si no puede ejecutarse).

La lista de voces clonadas incorporada está principalmente en inglés. Si necesitas voces en otros idiomas para ser oficialmente
añadidos a la lista, ponte en contacto con nosotros y los añadiremos después de revisarlos.

<a id="fine-tuned-tts-models"></a>
## Modelos TTS afinados
<a id="fine-tune-your-own-tts-model"></a>
#### Ajusta tu propio modelo TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Datos de entrenamiento de ruido

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Colección TTS de ajuste fino

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Para un modelo personalizado XTTSv2, es obligatorio un clip de audio de referencia de la referencia de voz:

## Tu propia personalización de Ebook2Videobook
Puede modificar libs/conf.py para añadir o eliminar la configuración que desee. Si planeas hacerlo, haz
una copia del conf.py original, por lo que en cada actualización de ebook2videobook hará una copia de seguridad de su conf.py modificado y pondrá
volver a la original. Debe planificar el mismo proceso para models.py. Si desea hacer su propio modelo personalizado
como un modelo oficial de ebook2videobook, así que póngase en contacto con nosotros y lo añadiremos a la lista de preajustes.

<a id="reverting-to-older-versions"></a>
## Volver a versiones anteriores
Las versiones publicadas están disponibles -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Probleme frecvente:
- Mi GPU NVIDIA/ROCm/XPU/MPS no se está detectando?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  La CPU es lenta (mejor en la CPU smp del servidor), mientras que la GPU puede tener una conversión casi en tiempo real.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Sin embargo, no tiene clonación de voz de disparo cero, y tiene voces de calidad Siri, pero es mucho más rápido en la CPU).
- "Tengo problemas de dependencias" - Simplemente use Docker, es totalmente autónomo y tiene un modo headless,
   añada el parámetro `--help` al final del comando docker run para obtener más información.
- "¡Tengo un problema de audio truncado!" - POR FAVOR, HAGA UN PROBLEMA con ESTO,
   no hablamos todos los idiomas y necesitamos consejos de los usuarios para afinar la lógica de división de oraciones.😊
- «La ruta de esta carpeta de ebook2videobook es demasiado larga» o Piper se detiene con `Error processing file '.../phontab'`?
   Piper lee sus datos de espeak-ng desde `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` en Windows) y no se puede abrir más allá de 159 bytes (229 en Windows),<br>
   Por lo tanto, la ruta de la carpeta en sí debe tener como máximo 98 caracteres en Linux/macOS y 179 en Windows (un carácter no ASCII cuenta como 2-4).<br>
   Los scripts de inicio lo comprueban en cada arranque, antes de instalar nada, y se detienen en una carpeta más larga, también instalada.<br>
   Mueva la carpeta a una ruta más corta; su `python_env` y sus modelos se moverán con ella (pip / pipx / Nix: a continuación, establezca `E2V_HOME` en su nueva ruta).

## Hoja de ruta
- Todas las funciones están abiertas al público Contribuciones ⭐
- Cualquier ayuda de personas que hablen cualquiera de los idiomas admitidos para ayudarnos a mejorar los modelos ⭐
- [x] Vista previa de bloques/capítulos antes de iniciar la conversión
- [x] Editar por oración convertida para cambio de texto quirúrgico
- [x] Generar introducciones, interludios y finales de música; editar interludios y finales
- [x] Integración de etiquetas SML para voz, pausa, descanso y más cambios
- [x] -h -help información de parámetros en diferentes idiomas
- [x] Escaneo OCR para PDF / JPG / BMP / PNG / TIFF
- [x] Carpeta de blocs de notas [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Hacer que la división del texto chino no divida las palabras y mejorar el tiempo de pausa [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker- Compose
- [x] Podman componer
- [x] Cuaderno Kaggle
- [x] Cuaderno de Google Colab
- [x] Integración de estantes de audiolibros
- [x] Opción de traducción de libros electrónicos
- [x] Opciones de formato de salida
- [x] Conversión multiprocesamiento
- [x] Conversión de carpetas de libros electrónicos por lotes
- [x] Detección del dispositivo
- [x] Denoise cualquier audio de referencia de fondo para la carga de clonación de voz
- [x] Carga de modelo personalizada y ajustada

#### Peticiones de usuario
- [ ] Añade el modelo de idioma portugués europeo para xttsv2, fairseq, vits, piper al menos (ayuda bienvenida)
- [ ] Añadir el modelo de lenguaje sindhi para xttsv2, fairseq, vits, piper al menos (ayuda bienvenida)

#### Motores TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] Audio FireRed / FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Discurso de pez/Audio de pez (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Audio TTS de Higgs (https://github.com/higgs-audio/higgs-audio)[cite: 1]
- [x] Maya1 (https://github.com/maya-ai/maya1)[cite: 1]
- [x] OmniVoice (https://github.com/k2-fsa/OmniVoice)[cite: 1]
- [x] F5-TTS (https://github.com/swivid/f5-tts)[cite: 1]
- [x] ZipVoice/LuxTTS (https://github.com/k2-fsa/ZipVoice)
- [x] Qwen3-TTS (https://huggingface.co/spaces/Qwen/Qwen3-TTS)[cite: 1]
- [x] VibeVoice (https://github.com/vibevoice-community/VibeVoice)[cite: 1]
- [x] VoxCPM2 (https://github.com/voxcpm/voxcpm)[cite: 1]
- [x] VoxMel TTS (https://github.com/VoxDance-Lab/VoxMel)
- [x] M5-TTS (https://github.com/ASLP-lab/M5-TTS)
- [x] Tiny Voca (https://huggingface.co/n4ze3m/tiny-voca)
- [x] TTS de Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), pesos CC BY-NC 4.0 [solo para uso no comercial])
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Habla mucho (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1)
- [x] Índice-TTS / Índice TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confucio4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Puntos TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] TTS de Magpie (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS Local / Nano (https://github.com/OpenBMB/MossTTS)[cite: 1)
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1)
- [x] Bolsillo TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Gradio Fonón (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertónica (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1)
- [x] Tortuga (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonas2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonas3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Corteza (https://github.com/suno-ai/bark)[cite: 1)
- [x] YourTTS (https://github.com/Edresson/YourTTS)[cite: 1)
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini en audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] MCS https://github.com/SesameAILabs/csm)

#### Traducción del archivo Léame
- [x] Árabe (ara)
- [x] Chino (zho)
- [x] English (ENG)
- [x] Español IV (Esp)
- [x] Francés (fra)
- [x] Alemán (deu)
- [x] Italiano I (ita)
- [x] Portugués (por)
- [x] Polaco (pol)
- [x] Turco (tur)
- [x] Ruso (rus)
- [x] Holandés (nld)
- [x] Checo (ces)
- [x] Japonés (jpn)
- [x] Hindi (hin)
- [x] Bengalí (ben)
- [x] Húngaro (HUN)
- [x] Coreano (kor)
- [x] Vietnamita (vie)
- [x] Sueco (SWE)
- [x] Persa (fas)
- [x] Yoruba (yor)
- [x] Suajili (swa)
- [x] Indonesio (ind)
- [x] Eslovaco (slk)
- [x] Croata (hrv)

#### Compatibilidad con sistemas operativos
- [x] 🪟 Windows x86
- [ ] 🪟 Windows ARM (no compatible)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac con chip Apple
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Contribuir 
Antes de abrir un problema o una solicitud de extracción, lea [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Reglas de normalización de código Python,
flujo de trabajo de solicitud de ramificación y extracción, leyendas de GUI y traducciones README, añadiendo un motor TTS, pruebas.

## Se busca donación de hardware para pruebas beta
Aceptamos cualquier tipo de hardware para probar nuestro desarrollo como:
- Nvidia soportando cuda >= 11.8
- Tarjetas XPU Intel
- Tarjetas ROCm AMD compatibles con ROCm >=5,7
- Portátil HP Fury G10/G11 o Dell 7780 I7 o I9

## Créditos
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Un kit de herramientas de aprendizaje profundo para texto a voz, probado en batalla en investigación y producción.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Motor de conversión de texto a voz neuronal rápido y local.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- ggml código de inferencia para Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Código de inferencia ggml para Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Un motor de inferencia todo en uno, puro C++ para modelos de audio, alimentado por ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- El modelo musical de Google Magenta, utilizado para los interludios junto con MusicGen (pesos CC BY 4.0).

<a id="special-thanks"></a>
## Agradecimientos especiales
Para todos los contribuyentes financieros y de código, cada contribución y sugerencia ayuda a mejorar la calidad de E2V.