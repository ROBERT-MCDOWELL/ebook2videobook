<a id="ebook2videobook"></a>
# 📚 E-book para audiolivro (E2V)
> [!NOTE]
**Em desenvolvimento: ebook2videobook transforma um ebook em filme, veja [Storyboard of the movie](#storyboard).**<br>
Ele parte do [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, de Drew Thomasson e seus colaboradores (Apache 2.0),<br>
e continua fazendo tudo o que o ebook2audiobook faz: de ebook a audiolivro. A maior parte do que segue descreve isso.<br>
Ainda não está no PyPI nem no Docker Hub: instale-o a partir deste repositório e construa a imagem Docker localmente.

Conversor CPU/GPU de e-book para audiolivro com capítulos e metadados<br/>
usando motores TTS avançados e muito mais.<br/>
Suporta clonagem de voz e 1696 idiomas!
> [!IMPORTANT]
**Esta ferramenta destina-se a ser usada apenas com e-books sem DRM e adquiridos legalmente.** <br>
Os autores não se responsabilizam por qualquer uso indevido deste software nem por quaisquer consequências legais decorrentes. <br>
Use esta ferramenta de forma responsável e em conformidade com todas as leis aplicáveis.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Obrigado por apoiar os desenvolvedores do ebook2videobook!
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Executar localmente
[![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)Instruções
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### Executar remotamente
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Interface gráfica (GUI)
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Clique para ver imagens da GUI web</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Demos

**Demo da nova voz padrão**  

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Mais demos</summary>

**Voz ASMR** 

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Voz de dia chuvoso**  

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Voz Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**Voz David Attenborough** 

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Exemplo**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## README.md

<a id="table-of-contents"></a>
## Índice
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
## Recursos
- 🔧 **Mecanismos de TTS compatíveis**: `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Converter múltiplos formatos de ficheiro**: `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **Área de texto** para converter diretamente um texto curto em áudio
- 🔍 **Digitalização OCR** para ficheiros com páginas de texto em forma de imagens
- 🔊 **Conversão de texto em fala de alta qualidade**, de quase tempo real a uma voz quase real
- 🗣️ **Clonagem de voz opcional** usando o seu próprio ficheiro de voz
- 🌐 **Compatível com 1.696 idiomas** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Adequado a recursos limitados** — funciona com **2 GB de RAM / 1 GB de VRAM (mínimo)**
- 🎵 **Formatos de saída do audiolivro**: mono or stereo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard do e-book** feito por um LLM, nesta máquina ou no seu próprio servidor: quem diz cada fala, personagens, cenas e tomadas, depois uma voz por personagem, uma imagem por tomada e a música e o ambiente de cada cena, para corrigir antes do filme ([see below](#storyboard))
- 🎬 **Filme do ebook** (`mp4`), feito com o audiolivro: as imagens dos planos em movimento lento, ou animadas por um modelo de vídeo com os lábios na voz (GPU), as vozes, os capítulos e as legendas ([see below](#storyboard))
- 🧠 **Tags SML suportadas** — controlo granular de quebras, pausas, mudança de voz e muito mais ([see below](#sml-tags-available))
- 🧩 **Modelo personalizado opcional** usando o seu próprio modelo treinado (XTTSv2, VITS, FAIRSEQ, PIPER, others on request)
- 🎛️ **Modelos de predefinição ajustados** treinados pela equipa E2V<br/>
     <i>(Contacte-nos se precisar de modelos ajustados adicionais, ou se quiser partilhar os seus na lista oficial de predefinições)</i>


<a id="hardware-requirements"></a>
##  Requisitos de hardware
- 2 GB de RAM mín., 8 GB recomendado.
- 1 GB de VRAM mín., 4 GB recomendado.
- Virtualização ativada se for executado no Windows (apenas Docker).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (CPU Apple Silicon)

*<i> Os motores TTS modernos são muito lentos na CPU, por isso use TTS de menor qualidade como YourTTS, Tacotron2, etc.</i>

<a id="supported-languages"></a>
## Idiomas suportados
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Formatos de e-book suportados
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Melhores resultados**: `.epub` ou `.mobi` para a deteção automática de capítulos

<a id="output-and-process-formats"></a>
## Formatos de saída e de processamento
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- O formato de processamento pode ser alterado em lib/conf.py

## Tags SML disponíveis
- `[break]` — silêncio (intervalo aleatório **0.3–0.6 sec.**)
- `[pause]` — silêncio (intervalo aleatório **1.0–1.6 sec.**)
- `[pause:N]` — pausa fixa (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — troca a voz padrão ou a escolhida na interface ou na linha de comando. `[voice:none]...[/voice]` — a voz integrada do modelo, se houver
- `[prompt]...[/prompt]` — o texto não é lido, é o prompt de uma imagem do filme e do seu movimento. `[prompt:N]...[/prompt]` — o mesmo, na tela por **N s**
- `[emotion:sadness]...[/emotion]` — Apenas Zonos2 e Zonos3: emoção para um trecho (felicidade, tristeza, nojo, medo, surpresa, raiva, outra, neutra; Zonos3 também calma, confusa) ou uma combinação como `[emotion:sadness=0.7,neutral=0.3]`; outros mecanismos ignoram isso

**Veja o nosso outro repositório dedicado a adicionar SML automaticamente no seu e-book -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Antes de publicar um problema de instalação ou um bug, pesquise cuidadosamente no separador de problemas abertos e fechados<br>
para ter a certeza de que o seu problema ainda não existe.**

>[!NOTE]
**O formato EPUB não tem qualquer estrutura padrão que defina o que é um capítulo, um parágrafo, um prefácio, etc.<br>
Por isso, deve primeiro remover manualmente qualquer texto que não queira converter em áudio.**


<a id="instructions"></a>
### Instruções
1. **Clonar repositório**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Instalar / Executar o ebook2videobook**:

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Observação para usuários do MacOS: o homebrew está instalado para instalar programas ausentes.</i>
     
   - **Launcher para Mac**  
     Faça duplo clique em `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     ou
     Clique duas vezes em `ebook2videobook.cmd`

     <i>Nota para utilizadores de Windows: o scoop é instalado para instalar os programas em falta sem privilégios de administrador.</i>
   
1. **Abrir a aplicação web**: Clique no URL fornecido no terminal para aceder à aplicação web e converter e-books. `http://localhost:7860/`
2. **Para um link público**:
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (todos os sistemas operacionais, apenas uma vez instalado e com o Python da sua pasta python_env)

> [!IMPORTANT]
**Se o script for parado e executado novamente, precisa de atualizar a sua interface gráfica Gradio<br>
para permitir que a página web se volte a ligar ao novo socket de ligação.**

<a id="pip-install"></a>
### Instalar com pip/pipx
Outra forma de instalar e iniciar o ebook2videobook, sem clonar o repositório: o pip instala o comando `ebook2videobook`<br>
(todos os sistemas operacionais, qualquer versão do Python 3.8 ou superior). O repositório clonado com seus scripts de inicialização acima continua funcionando da mesma forma.

1. **Instale o comando** a partir deste repositório (ainda não está no PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   ou com UV
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   ou com pip
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Instale/execute o ebook2videobook**, com as mesmas opções dos scripts de inicialização:
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Se o comando não for encontrado (a pasta de scripts do pip não está no seu PATH): `python -m ebook2videobook`

- A primeira inicialização copia o ebook2videobook para `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` no Windows) e o instala lá<br>
  com seu script de inicialização, exatamente como `./ebook2videobook.command` ou `ebook2videobook.cmd` fariam.
- Para usar outra pasta, defina `E2V_HOME` antes da primeira inicialização e mantenha-a definida para as próximas<br>
  (ou seja, `export E2V_HOME=/data/ebook2videobook` no Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` e, em seguida, um novo terminal no Windows).<br>
  Mantenha o caminho curto: no máximo 98 caracteres no Linux/MacOS e 179 no Windows. Consulte [Common Issues](#common-issues).
- Essa pasta é uma pasta comum do ebook2videobook: `./ebook2videobook.command` (`./e2v.sh`) e `ebook2videobook.cmd` (`e2v.cmd`) também funcionam nela.
- Se essa pasta já tiver um ebook2videobook clonado ou baixado, ele será iniciado como está e o pip nunca o alterará.
- Caminhos relativos fornecidos para `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` e `--output_dir`<br>
  são lidos da pasta em que você digita o comando.
- Não é necessário desativar seu venv ou conda env: o ebook2videobook sempre é executado em seu próprio `python_env`.
- **Docker**: `ebook2videobook --script_mode build_docker` (opcionalmente com `--docker_mode compose` ou `--docker_mode podman`)<br>
  cria a imagem a partir dessa pasta. Execute também os comandos `docker run` / `docker compose` que ele imprime a partir dessa pasta:<br>
  suas montagens `./ebooks`, `./audiobooks`... e os arquivos compose são relativos a ela. A imagem usa as mesmas opções,<br>
  com caminhos dentro do contêiner (`/app/...`), consulte [Docker](#docker).
- **Atualização**: `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` ou `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Na próxima inicialização, os arquivos do aplicativo serão atualizados e `python_env`, modelos, vozes, audiolivros e tudo o que você adicionou à pasta serão mantidos.
- **Desinstalar**: `pip uninstall`, `pipx uninstall` ou `uv tool uninstall` sozinhos removem apenas o comando:<br>
  a pasta e seus gigabytes de modelos permanecem. Desinstale o ebook2videobook com o próprio comando primeiro:
  1. Mova seus audiolivros para fora da subpasta `audiobooks` da pasta: tudo na pasta será excluído.
  2. `ebook2videobook --uninstall`<br>
     Ele executa o desinstalador da pasta, que pede para você confirmar e, em seguida, remove os atalhos e os programas que instalou<br>
     (listados em `.installed`) e o conteúdo da pasta e, em seguida, exclui a pasta.
  3. Execute o último comando exibido para remover o próprio `ebook2videobook`, o que depende de como você o instalou:<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` ou `pip uninstall ebook2videobook`.
  4. Se você criou imagens do Docker: `docker rmi ebook2videobook:<tag>` e `docker volume rm e2v_venvs`<br>
     (com o Podman: `podman rmi localhost/ebook2videobook:<tag>` e `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Utilização Básica
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (todos os sistemas operacionais)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]**: Caminho para o seu ficheiro de e-book
  - **[--voice]**: Caminho do ficheiro de clonagem de voz (opcional)
  - **[--language]**: Código de idioma em ISO-639-3 (ex.: ita para italiano, eng para inglês, deu para alemão...).<br>
    O idioma padrão é eng e --language é opcional para o idioma padrão definido em ./lib/lang.py.<br>
    Os códigos ISO-639-1 de 2 letras também são suportados.


<a id="example-of-custom-model-zip-upload"></a>
###  Exemplo de envio de modelo personalizado em Zip
  (deve ser um ficheiro .zip que contenha os ficheiros de modelo obrigatórios. Exemplo para XTTSv2: config.json, model.pth, vocab.json e ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Nota: o ref.wav do seu modelo personalizado é sempre a voz selecionada para a conversão</i>
     
- **<custom_model_path>**: Caminho para o ficheiro `model_name.zip`,
      que deve conter (consoante o motor TTS) todos os ficheiros obrigatórios<br>
      (ver ./lib/models.py).

<a id="storyboard"></a>
### Storyboard do filme
De um ebook a um filme: um LLM lê o ebook inteiro e escreve
   1. **seus diálogos**: quem diz cada fala, e quais palavras exatamente. As falas estão onde o ebook tem aspas ou travessões, em qualquer idioma e também quando é traduzido; o leitor do [E2A-SML](https://github.com/DrewThomasson/E2A-SML) descobre quem as diz.
      Todo o resto é narração (voz em off).
      O LLM não lê todos os idiomas igualmente bem: você é avisado quando ele não encontra ninguém para um terço das falas ou mais. Ele não sabe dizer quando um nome está errado, confira alguns.
   2. **seus personagens**, uma ficha cada um: nomes, papel, gênero, idade, aparência, personalidade, voz, e qual deles conta a história, se houver.
      Ele começa pelos que falam. Quem nunca fala está lá quando o livro o nomeia muitas vezes ou o mostra mais de uma vez. Os nomes dos outros são informados quando a lista fica pronta: uma imagem ainda pode mostrá-los, sem ficha nem retrato.
      A idade é a que o livro diz, ou então a mais provável pelo que ele conta: um menino na escola, a mãe de filhas adultas. A voz e o retrato são escolhidos com ela: corrija-a na ficha quando estiver errada.
   3. **seu esquema**: as cenas, cada uma com o que acontece nela, o seu lugar e como ele é, a hora, o clima, quem está lá e como é encenada:
      onde cada um está, o que faz. Uma conversa longa em um mesmo lugar é dividida em cenas de cerca de 4 minutos, o filme passa de uma para a outra sem interrupção.
      Diga quantos minutos o filme dura: o que a história menos precisa fica de fora, outras cenas são encurtadas, como um produtor faz com um romance.
      O que fica está nas palavras do ebook, nada é reescrito. Por padrão, o ebook inteiro fica.
   4. **seu roteiro**: os planos de cada cena que fica: quem aparece, o enquadramento e o que vemos enquanto as palavras são ouvidas. Um plano dura cerca de 6 segundos, até 10, a menos que uma frase seja mais longa.
      O texto é cortado onde termina uma voz, uma frase ou um parágrafo, nunca pelo LLM. Quem fala vem dos diálogos: cada plano tem no máximo uma pessoa falando, e o seu próprio áudio.

**O tipo do ebook** diz como ele é lido: a lista ao lado de **Storyboard**, ou `--ebook_type`. Um manual não tem personagens, um romance não tem passos a seguir.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Um ensaio e um ebook técnico não têm falas, mesmo quando citam alguém. Você ainda pode adicionar um personagem com ✚. As imagens deles não mostram nada para ler: um modelo de imagem não escreve corretamente nenhuma palavra, número ou fórmula.
O tipo vale para o ebook inteiro, não para um capítulo: seus personagens e seus lugares são os mesmos em toda parte. A lista mantém a sua escolha para o próximo ebook. Com outro tipo, o ebook é lido de novo, só fica o que está bloqueado; em um ensaio ou um ebook técnico, os personagens de antes ficam fora do filme, e voltam com um tipo que os tenha.
Um projeto feito antes de existirem os tipos é um romance, ele não é lido de novo.

Depois, sem o LLM, cada personagem que fala recebe **uma voz** de `voices/` da sua idade e do seu gênero, só para as suas próprias palavras: `said Alice` fica com a voz em off, que tem a voz do audiolivro.
O personagem que conta a história e a voz em off são a mesma pessoa: ela recebe uma da sua idade e do seu gênero quando você não deu nenhuma.
Todos os motores TTS funcionam, os que clonam uma voz dão o melhor resultado.

Depois um modelo de imagem desenha **suas imagens**, nesta máquina: uma de cada personagem e lugar, e a partir delas uma de cada plano, para que um rosto, as roupas e uma sala continuem os mesmos de um plano a outro, vistos tão de perto quanto diz o enquadramento.
O LLM escreve em inglês o que o modelo de imagem lê.

Por fim, **o filme** é feito com o audiolivro, `<audiobook name>.movie.mp4` ao lado dele: a imagem de cada plano enquanto suas palavras são lidas, com um zoom ou uma panorâmica lentos, o áudio, os capítulos e as legendas, que também estão em `<audiobook name>.movie.vtt`.
Ele não precisa de GPU.

Com uma GPU de 12 GB ou mais, um modelo de vídeo pode **pôr os planos em movimento**, cada um a partir da sua imagem: o personagem que se vê falando diz as suas palavras, com os lábios na sua voz, parado enquanto o narrador continua (`said Alice`), e os outros planos se movem como o LLM escreveu: um gesto, folhas, luz.

Como usar:
   - **Interface web**: marque **Storyboard** e converta. Após a visualização dos capítulos, se estiver ativada, o LLM lê os diálogos, os personagens, o que acontece e as cenas: isso leva um tempo. Apenas os capítulos que você manteve são lidos.
     Em seguida, o storyboard é exibido, com uma página para tudo. **Na parte superior**, o que acontece em todo o e-book. **Abaixo dele**, a lista dos capítulos e, ao lado, o painel do capítulo selecionado: seu resumo, suas opções, seus personagens, suas cenas e suas tomadas.
     🡆 faz a próxima etapa e volta ao mesmo painel, com mais elementos: as tomadas de cada cena e as vozes, uma imagem de cada personagem e local e, em seguida, as imagens e os sons de uma cena, como amostra. O texto acima de 🡆 indica qual é o próximo.
     O último 🡆 faz tudo o que ainda está faltando, depois o audiolivro e seu filme. O 🡄 volta para a página principal, suas alterações são salvas.
     Você pode corrigir qualquer coisa a qualquer momento, 🡆 depois, apenas refaça o que sua correção alterar. Clique em um título no painel para recolher a sua parte.
     O que você corrigiu permanece, não há nada para marcar: o que tem 🔒 em uma lista é mantido, o ⇄ abaixo desta lista substitui apenas o restante.
     Para descartar uma voz, uma imagem ou um som, o ⇄ ao lado cria outro. Uma cena permanece como você a corrigiu até que você a corrija novamente.
     O texto em inglês de uma imagem ou de um som também permanece até que o personagem, o lugar ou a cena sobre a qual ele fala mude.
     Os resumos são apresentados no idioma da interface. Um capítulo muito curto não tem nenhum. Eles estão lá apenas para ajudar você: o filme não os usa, e a linha de comando não os cria.
     Enquanto **Storyboard** estiver marcado, você só pode escolher um formato de saída com vídeo: `mp4`, `mov` ou `webm`.
     - **As opções do filme**. As listas ao lado de **Storyboard**, na página principal, são para todo o filme: o tipo de e-book, o LLM, o modelo de imagem ou nenhuma imagem, o **estilo** das imagens, o tamanho do filme ou nenhum filme, seu movimento e seu som.
     O estilo é cinema, animação 3D, desenho animado, qualquer outro da lista, ou as suas próprias palavras em inglês. Automático: o LLM escolhe o que combina com o livro.
     Cada capítulo tem seu próprio estilo, movimento e som na parte superior do painel, tudo em **Automático**: como diz a página principal, também quando você alterá-lo lá mais tarde. Escolha outro, e apenas este capítulo terá.
     Um capítulo com música ou ambiente também tem seu próprio estilo de música e seus próprios volumes, inclusive no modo **Automático**: como diz **Todo o filme**. Escolha ou digite-os.
     O LLM, o modelo de imagem e o tamanho são os mesmos para todos: o LLM lê o ebook inteiro, um personagem é desenhado por um só modelo, e um filme tem um só tamanho.
     - **O filme inteiro**, abaixo do resumo: clique para abri-lo. Digite a **duração do filme** e, em seguida, ✂: cada cena é mantida (✔), encurtada (✂) ou omitida (✖). Dependendo do que a história perde sem ela, a última opção sempre conta.
     Esta é uma proposta: altere-a para qualquer cena. Suas escolhas permanecem (🔒) com outra duração, o ✂ compensa elas com as outras cenas. **Automático** reverte suas escolhas: a cena tem a duração que a extensão do filme lhe confere.
     A duração é uma estimativa, 13 letras por segundo e um segundo de silêncio entre dois planos: uma voz lenta faz um filme mais longo.
     Saem frases inteiras, nunca uma parte de uma, e nada é escrito no lugar delas: leia o que resta de uma cena importante, um LLM pequeno pode deixar de fora aquilo de que fala uma frase posterior.
     O que fica de fora não é lido, nem desenhado, nem está no audiolivro, mas continua no arquivo do projeto: ponha-o de volta quando quiser, 🡆 então faz só o que falta.
     Em vez disso, contar a história de outra forma, com menos palavras. Primeiro, [summarize the ebook](#summarize-ebook) e, depois, converter o resumo.
     Também tem a narração, lida pela voz em off ou não, e, uma vez que há sons, o estilo da música (**Automático**: o LLM escolhe o que combina com o livro) e os volumes.
     - **Personagens**: os que estão neste capítulo. Um personagem é o mesmo em todos os capítulos, e um lugar também: uma correção altera-o em todos os lugares.
     ✚ adiciona um personagem e 🗑 apaga um. Outra leitura pode encontrá-lo de novo: em vez disso, desmarque **No filme** para deixá-lo de fora de vez.
     ⇄ procura os caracteres de todo o e-book novamente. Ele mantém os que você corrigiu e, quando você avança com 🡆, ele mantém todos eles (🔒): a partir de então, outra leitura ou outros capítulos só adicionam novos.
     Você ainda pode corrigi-los. Para que um seja lido de novo, 🗑 e depois ⇄.
     Solte **a sua imagem de um personagem** na ficha dele, e ele tem essa aparência no filme inteiro: veja **Suas imagens** abaixo.
     A folha também tem a voz: ouça uma amostra dela, escolha outra ou deixe que o ⇄ faça isso. A lista também contém as vozes que você enviou na página principal. A voz off está acima dos personagens.
     - **Cenas**: as deste capítulo. ⇄ Procure-as novamente abaixo da lista.
     O **lugar** de uma cena é onde ela acontece, como o cenário de um filme. Todas as cenas com o mesmo lugar compartilham a aparência e a imagem dele: uma correção, ou a sua própria imagem dele, muda todas.
     Escolha outro lugar, ou digite um novo, para mudar só esta cena.
     **Como é encenada** é o que você pede aos atores: escreva do seu jeito, e o ⇄ da cena refaz os planos dela a partir disso.
     A cena também tem sua música e seu ambiente: o texto de cada um e um reprodutor. Desmarque para ter uma cena sem isso, corrija o texto e depois ⇄, ou arraste e solte um arquivo seu sobre ele.
     - **O roteiro da cena**, tomada por tomada: clique em uma tomada ou na sua imagem para corrigi-la. ✂ corta uma cena ou uma tomada em duas, ⤒ une-a à tomada anterior, **No filme** remove uma tomada ou a recoloca.
     **Quem diz** é onde você verifica o diálogo: escolha alguém ou digite um novo nome, o que adiciona esse personagem. Primeiro, marque a caixa abaixo para atribuir o novo nome a todas as falas do nome antigo. **—** é ninguém: a voz em off fala.
     Um texto do ebook pode ser um **prompt** em vez de uma fala: escolha 🎬 **Prompt** como a voz do seu plano. O texto é então o que a imagem mostra, e como ela se move, pelos segundos que você escolher, e ninguém o lê.
     No próprio ebook, ou nos seus capítulos na interface, `[prompt]...[/prompt]` em volta de um texto faz o mesmo, também em volta de um que você acrescente: `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     O LLM apenas o traduz para o inglês.
     O botão 🎬 de uma cena faz isso para toda a sua narração, e desmarcar **A voz off lê a narração** em **Todo o filme** deixa-a de fora de tudo: apenas os personagens são ouvidos.
     O audiolivro tem os mesmos silêncios, as legendas não têm nada ali.
     - **As imagens** estão onde devem estar: na ficha do personagem, do local ou da cena. Os personagens e os lugares são desenhados mais uma vez para cada estilo que um capítulo tem.
     Um personagem ou um lugar tem uma imagem para cada estilo em que é visto, com a mesma aparência e as mesmas palavras. As suas próprias imagens ficam como estão em todos os estilos.
     Corrija o texto em inglês ou a luz da cena, e o símbolo ⇄ ao lado do texto desenha esta cena novamente. O símbolo 🖼, na parte superior do painel, faz todas as imagens e os sons que faltam neste capítulo.
     Solte uma imagem sua sobre a que está sendo exibida para substituí-la. Para manter uma imagem desenhada, independentemente do que você corrigir depois, baixe-a e arraste-a de volta: ela será sua.
     - **O movimento** do filme é zoom lento, quem fala ou cada cena. Cada plano, então, tem o seu próprio: **automático** (a fala de alguém visto de perto o suficiente fala, o resto se move ou não, conforme a lista indica), fala, se move ou apenas zoom lento, e o que se move, em inglês.
     Com o filme pronto, ✎ tem os dois para o plano da frase: ✔ os mantém, ⇄ faz este plano de novo.
     ✔ sem mudança dá outra tomada.
     - **Arquivos**: abaixo da lista de capítulos, ↧ baixa o projeto, 🡅 leva de volta e 📜 baixa o roteiro de todo o filme para ler ou imprimir, em [Fountain](https://fountain.io), o formato de texto dos programas para roteiros.
     - **O filme** é reproduzido acima do audiolivro, ↧ oferece os dois. Para corrigir uma frase, pare o filme nela, ✎ e depois ⇄: o audiolivro e o filme são reproduzidos novamente, mas apenas a imagem desta frase é animada de novo.
     Tudo é como foi para o capítulo inteiro: suas vozes, os ajustes do motor TTS quando foi convertido, não importa o que a página principal tenha agora, e o seu estilo.
     A imagem não é desenhada de novo.
   - **Modo sem interface**: as mesmas fichas estão em um arquivo de projeto, `<ebook name>.story.json`
     A opção `--story` precisa de um `--output_format` com vídeo: `mp4` (o padrão), `mov` ou `webm`.
     1. Escrever quem diz cada fala e parar aí:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Em `"dialogue"`, corrija o `"speaker"` de uma fala: um personagem, um nome novo, `"?"` para alguém sem nome, ou vazio para o narrador. Acrescente `"locked": true` para mantê-la quando o ebook for lido de novo.
        Deixe o seu `"chapter"` e os seus `"spans"`, que dizem onde ela está no texto. Quando já há cenas, corrigir quem fala em um plano muda também a sua fala, e vice-versa.
        Depois escrever os personagens:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Edite o arquivo: `"locked": true` mantém um personagem como está, `"keep": false` o deixa de fora, `"narrator": true` é o que conta a história (nenhum: uma voz em off).
        Só `"name"` é obrigatório, então você também pode escrever o arquivo por conta própria antes da primeira execução.
     3. Escrever as cenas e o que o filme tem delas, e parar aí. `--movie_length` é quantos minutos ele dura, mais ou menos, `0` ou nada, o ebook inteiro:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Cada cena tem o seu `"outline"`: `keep`, `shorten` ou `leave_out`, e o seu `"weight"`, o que a história perde sem ela: `main`, `useful` ou `extra`.
        Outra duração refaz o esquema, a mesma o deixa como você o corrigiu.
        `"outline_locked": true` mantém a sua escolha, seja qual for a duração. Em uma cena a encurtar, `"keep": false` deixa um plano de fora. Sem nenhum, o LLM os escolhe.
        `"movie_length"` no arquivo é o mesmo que a opção.
     4. Escrever os planos e parar aí. Um texto já lido não é lido de novo. O roteiro também é escrito para ser lido, ao lado do arquivo do projeto: `<ebook name>.fountain`.
        Uma correção vai no arquivo do projeto, não ali:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Edite as cenas: `"locked": true` mantém uma como está. O texto de um plano está nas suas `"sentences"`, uma por linha: mova uma linha para o plano anterior ou o seguinte para mudar onde ele começa, copie um plano e reparta as suas linhas para cortá-lo em dois.
        `"kind"` é `narration`, `speech`, `thought` ou `prompt`, `"speaker"` um personagem ou `"?"` para outra pessoa, `"spoken"` só as palavras que este personagem diz, sem o `said Alice` do narrador (vazio: o texto todo).
        Ninguém lê um `prompt`, o seu texto é o que a imagem mostra, pelos seus `"seconds"` (de 1 a 60, sem eles de 4 a 8 conforme o tamanho do texto).
     6. Escolher as vozes e parar aí:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Edite as `"voices"`: `"file"` é uma voz de `voices/` (`eng/child/female/DaisyStudious.wav`), um arquivo de áudio ao lado do arquivo do projeto ou o caminho de qualquer outro, limpo como o de `--voice`.
        Vazio: lido pela voz em off, a entrada com o nome `""`. `"locked": true` a mantém quando a idade ou o gênero do personagem muda.
        `"narrate_speeches": false` deixa de fora o que a voz em off diz dentro de uma fala (`said Alice`): ali só se ouvem as palavras dos personagens.
        `"narrate": false` deixa de fora toda a narração.
     8. Desenhar os personagens e os lugares (`--story_step looks`), depois os planos (`--story_step images`). `--image_style` escolhe o estilo:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` dá outra coisa a alguns capítulos: `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Os números são os `"chapter"` das cenas, os valores são os de `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` e `--ambience_volume`.
        O que não está ali é como no filme.
        Um personagem ou um lugar tem a sua imagem nesses estilos no seu `"styled"`.
     9. As imagens ficam ao lado do arquivo do projeto, em `<ebook name>.story_pictures/`. Cada personagem, lugar e plano tem a sua `"picture"`:
        `"text"` é o que o modelo de imagem lê dela (o estilo, as aparências, o lugar e a `"light"` da cena são acrescentados a um plano), `"seed"` outro número para outra imagem, `"file"` pode ser uma imagem sua, `"locked": true` mantém a que ela tem.
        Só é desenhado de novo o que uma correção muda: uma nova aparência de Alice, e os planos em que ela aparece.
        Para dar a sua imagem de um personagem ou de um lugar antes disso, basta um caminho: `"picture": "alice.jpg"`, ao lado do arquivo do projeto.
     10. Execute-o de novo sem `--story_step` para o audiolivro e o seu filme, ou para todas as etapas de uma vez. `--movie_size` é `480p`, `720p`, `1080p` ou `none` para o audiolivro sozinho, `--image_model none` deixa as imagens de fora, e portanto o filme:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` põe em movimento os planos em que se vê um personagem falando, `all` também os outros. Cada plano tem o seu `"motion"`:
         `"mode"` é `auto`, `speaks`, `moves` ou `still`, `"text"` o que se move, em inglês (vazio: o LLM escreve), `"seed"` outro número para outra tomada.
         Com `all`, `--motion_model ltx` mostra as cenas em que ninguém fala para um modelo maior, veja **Movimento** abaixo.
         Dê-a também a `--story_step images`, para ler e corrigir esses textos antes do filme. Só é refeito o que mudou:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` põe música sob as vozes, `ambience` os sons do lugar, `all` os dois. Dê-a a `--story_step sounds` para escrevê-los e fazê-los, e parar aí.
         Cada cena tem a sua `"music"` e o seu `"ambience"`: `"text"` é o que o modelo de som lê, em inglês, `"seed"` outro número para ter outra versão, `"file"` pode ser um arquivo seu, `"on": false`, ou só `"music": false`, a deixa de fora.
         `"music_style"`, `"music_volume"` e `"ambience_volume"` (por cento) valem para o filme inteiro, como `--music_style`, `--music_volume` e `--ambience_volume`, `"chapter_options"` dá outros a um capítulo: `{"3": {"music_style": "horror", "music_volume": 60}}`:
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     A interface aceita o mesmo arquivo (🡅 e ↧ abaixo da lista de capítulos) ou um arquivo zip dele com suas imagens e sons, que ↧ fornece quando houver algum.
   - **LLM**: baixado no primeiro uso (2,7 GB para o menor) e executado pelo llama.cpp na sua GPU, ou lentamente na CPU. `--llm_model` escolhe outro, também qualquer arquivo `.gguf`.
     Em um Mac com CPU Intel, o llama.cpp não tem pacote: ele é compilado na primeira vez, de 5 a 30 minutos, com o `cmake` que o e2v instala e o compilador do macOS (`xcode-select --install`).
     Um LLM é lento nessas máquinas, sobretudo com 8 GB de RAM: outro computador pode ser o servidor dele, veja abaixo.
   - **Suas imagens** de personagens e lugares, em JPEG, PNG ou WebP: o LLM olha cada uma e escreve o que vê, e essas palavras, não as da ficha, estão no prompt de cada plano com esse personagem ou esse lugar.
     Você pode corrigi-los na ficha do personagem ou do lugar. O `flux2-klein` também se baseia na própria imagem: mesmo rosto, mesmas roupas.
     `dreamshaper-lcm` pega o rosto e o cabelo da sua imagem de um personagem, e só tem as palavras para as roupas e os lugares.
     Um único rosto olhando para a câmera, não muito longe, funciona melhor. Para ver, o LLM precisa de mais um arquivo, baixado na primeira vez (0,7 GB para o menor). Um arquivo `.gguf` seu precisa do arquivo `mmproj` dele ao lado, o seu próprio servidor de um modelo que leia imagens: sem isso, são usadas as palavras da ficha e você é avisado.
   - **Seu próprio servidor LLM** (Ollama, LM Studio, vLLM, uma API na nuvem...): `--llm_url`, também para a interface web. O texto do ebook, e as suas imagens de personagens e lugares, são enviados a esse servidor.
     É usado o primeiro modelo dele, `--llm_model` escolhe outro. Uma chave de API vai só no ambiente, nunca na linha de comando nem na interface: `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Modelo de imagem**: `--image_model`, baixado no primeiro uso. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 GB), para uma GPU de 12 GB ou mais, mantém os rostos, as roupas e os lugares.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 GB), para uma GPU menor ou uma CPU, é mais simples.
     Ele mantém o rosto e o cabelo de cada personagem, a partir do retrato que desenhou ou da sua imagem, com [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (mais 2,6 GB): desenhe um retrato de novo até gostar dele, todos os planos o seguem.
     As roupas e os lugares seguem só as aparências escritas, e também duas pessoas vistas de longe, e três ou mais em um plano: os rostos delas se misturariam.
     Uma risada ou um grito fica mais suave com um rosto mantido. Em uma CPU de 4 núcleos, uma imagem leva cerca de 30 segundos com ele e de 1,5 a 4 minutos com `flux2-klein`: use uma GPU para um romance inteiro.
   - **Filme**: `--movie_size`, 720p por padrão. Em uma CPU de 4 núcleos ele é feito cerca de 6 vezes mais rápido do que dura, `1080p` na metade dessa velocidade. Uma hora ocupa cerca de 0,5 GB, e outro tanto na pasta da conversão, para corrigir uma frase sem refazer tudo.
     Uma borda lisa deixada em volta de uma pintura é cortada. As imagens têm cerca de 1024 pixels de largura: `1080p` dá um filme mais fluido, não mais nítido. Planos de uma cena com menos de 2 segundos compartilham uma imagem.
   - **Movimento**: `--movie_motion`, nenhum por padrão. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 GB para baixar) para os personagens que falam, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 GB) para os outros planos, em uma GPU de 12 GB ou mais, e 32 GB de RAM: eles leem as vozes e os textos com um modelo de 18 GB, que vai para o disco quando falta memória.
     Em uma CPU funciona, mas leva cerca de uma hora por segundo de filme.
     `--motion_model ltx` passa essas outras imagens para [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 GB), um modelo muito maior, para uma GPU de 16 GB ou mais: o que não couber nela fica aguardando na RAM, até 32 GB, e é lido do disco novamente com menos.
     Primeiro, aceite as condições na página com sua conta do Hugging Face e defina `HF_TOKEN` como um token desta conta. Sua licença é gratuita para empresas com receita anual inferior a US$ 10 milhões.
     Seus clipes têm 1024x576, o tamanho das imagens, e até 19 segundos de duração. Os personagens que falam ficam com o Kandinsky S2V Lite, o único que move os lábios de acordo com a voz.
     Os clipes de Kandinsky têm 864x480. Todos eles são ampliados para `720p` e `1080p`, e permanecem em `<ebook name>.story_pictures/`: uma conversão que foi interrompida continua a partir daí. O zip da interface os deixa de fora.
     Uma fala dura pelo menos 4,7 segundos para o modelo, mesmo uma única palavra. Um plano que não pode ser feito mantém o seu zoom lento, o filme nunca para por isso.
     Ele fala melhor com uma só pessoa na imagem: com duas, a outra também pode mexer os lábios, escolha `still` ou `moves` para este plano.
   - **Som**: `--movie_sound`, nenhum por padrão. A música vem do modelo dos interlúdios (`--interlude_model`), conforme o clima da cena: as cenas de um capítulo com o mesmo clima compartilham uma.
     O ambiente vem do [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 GB para baixar), conforme o seu lugar e a sua hora. Os dois baixam antes que alguém fale e voltam depois, e dão lugar a um interlúdio.
     Em uma cena longa a música descansa de vez em quando. Em uma CPU de 4 núcleos conte cerca de 2 minutos para cada um, o mesmo é feito uma vez só.
     Só o filme os tem, o audiolivro fica como está. Eles estão em `<ebook name>.story_sounds/`. Um som que não pode ser feito fica de fora, o filme nunca para por isso.

### Para Guia Detalhado com lista de todos os Parâmetros a serem usados
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (todos os sistemas operacionais)
     ```bash
     ebook2videobook --help
     ```
   - **Ou para todos os sistemas operacionais**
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

NOTA: no modo gradio/gui, para cancelar uma conversão em curso, basta clicar no [X] do componente de envio do e-book.
DICA: se precisar de mais alguma pausa, adicione '[pause:3]' para 3 seg., etc.

<a id="docker"></a>
### Docker
1. **Clonar o repositório**:
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Construir o contêiner**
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
4. **Executar o contêiner:**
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
- NOTA: O MPS não está exposto no docker, portanto, a CPU deve ser usada
- OBSERVAÇÃO: o volume nomeado `e2v_venvs` mantém os mecanismos de TTS instalados em seu próprio ambiente virtual (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS etc.)
  em execuções de contêineres, para que eles não sejam reinstalados a cada vez. Para redefini-los: `docker volume rm e2v_venvs`

<a id="tools"></a>
## Ferramentas
Ferramentas autônomas, executadas com o próprio Python da e2v (`python_env`, criado pelo primeiro lançamento da e2v).

<a id="preload-models"></a>
### Modelos de pré-carregamento para instalações offline: `tools/preload_models.py`
Faz o download de todos os modelos que o e2v usa (motores TTS e seus ajustes finos, conversão de voz, stanza, pyannote, demucs,
isolador de voz, interlúdios musicais, o LLM, o modelo de imagem e os modelos de vídeo do storyboard, pacotes do argos-translate, dados do tesseract, jieba e as vozes) em uma única pasta organizada
exatamente como `./models`, ou seja, uma chave USB. Na máquina offline, copie essa pasta para `./models` do e2v
e a pasta `voices` gravada ao lado dela para `./voices` do e2v.
Cada trabalho terminado é gravado em `<models_dir>/.e2a_downloads.json`: uma nova execução ignora o que está feito e começa
novamente o que foi interrompido (ctrl-c, falha, chave desconectada) após remover os seus arquivos parciais.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` lista os trabalhos e seu estado (concluído, interrompido, pendente) sem baixar nada.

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
### Traduzir ebooks da e2v: `tools/translate_ebook.sh`/`tools/translate_ebook.cmd`
Traduz arquivos EPUB/AZW3, uma pasta inteira (`-r` para suas subpastas) ou uma lista de caminhos (`@list.txt`)
em ebooks traduzidos, offline, com o plugin Argos Translate para calibre incluído em
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Independente da conversão do audiolivro: ele só escreve ebooks.
Ele precisa do calibre (já exigido pelo e2v) e é executado no `python_env` e nos pacotes argos-translate do e2v:
um par de idiomas que o e2v já usa não é baixado novamente, um que está faltando é baixado no primeiro uso.
O plugin é instalado na primeira utilização no próprio perfil de calibre da e2v (`./run`), o seu calibre é deixado intacto.
`--to fra,ara,spa` traduz para vários idiomas ao mesmo tempo, um e-book por idioma, e `--to all` para todos os
idiomas alcançáveis a partir da origem (`--from`, senão o próprio idioma de cada livro; apenas os instalados com `--no_download`).
`--list --from eng` lista os idiomas para os quais o inglês traduz (instalados, para download ou através do inglês para
outra origem).
Outros formatos lidos pelo `ebook-convert` do calibre (PDF, DOCX, MOBI, TXT, ...) são convertidos para EPUB uma vez, antes do
primeiro idioma, e traduzidos como EPUB: `--from` é necessário quando não indicam idioma, como costuma acontecer com PDF e TXT.
Sem `-o` ou `--output_dir`, cada tradução é salva ao lado do seu livro como `<name>.<lang>.<ext>`,
e um livro cuja tradução já existe é ignorado (`--overwrite` para traduzi-lo novamente).
Os lançadores na pasta `tools/` executam `tools/translate_ebook/translate_ebook.py` com `python_env`, nada para ativar,
de qualquer pasta (os caminhos relativos são retirados de onde é iniciado):
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Ou diretamente com o Python do `python_env`: `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows: `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Iniciado com qualquer outro Python,
     o script se reinicia com o do `python_env`.
   - **Docker**: executá-lo dentro do contêiner do e2v, por exemplo, `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     com caminhos vistos a partir do contentor.
   - **Velocidade**: o argostranslate é executado em seus próprios padrões (o CTranslate2 escolhe os threads e o tipo de computação mais rápido,
     int8 na CPU), não no 1 thread do e2v no float32. Defina `ARGOS_INTRA_THREADS` ou `ARGOS_COMPUTE_TYPE` para substituí-los.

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
### Resuma um e-book a partir do e2v: `tools/summarize_ebook/summarize_ebook.py`
Escreva um e-book curto a partir de um longo: o que acontece no livro inteiro e, depois, em cada um dos seus capítulos, em poucas frases.
Dê este e-book curto para o e2v ouvir ou para fazer um pequeno filme dele com o [storyboard](#storyboard).
Ele lê todos os formatos que o e2v lê, e o LLM é o do storyboard: baixado no primeiro uso, nesta máquina ou no seu próprio servidor com `--llm_url`.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/summarize_ebook/summarize_ebook.py '/path/to/book.epub'
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\summarize_ebook\summarize_ebook.py "C:\path\to\book.epub"
     ```
   - O resumo é `<ebook name>.summary.epub`, ao lado do e-book. `-o` dá outro nome, `.txt`, para um texto simples.
   - `--sentences` é o comprimento: no máximo 6 frases para cada capítulo por padrão, até 30.
   - `--to fra` narra em um idioma diferente do e-book. Os títulos dos capítulos permanecem como estão.
   - `--language` é necessário para um PDF, TXT, DOCX... que não indica seu idioma.
   - `--list_chapters` imprime os capítulos, `--chapters 3-14` imprime apenas estes: sem o prefácio ou o índice.
   - Capítulos com menos de 600 letras, uma folha de rosto ou uma dedicatória são omitidos, assim como a licença do Projeto Gutenberg.
   - Interrompido, o mesmo comando continua de onde parou.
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
### Verifique se há alucinações em um audiolivro: `tools/check_audiobook_hallucinations.py`
Lista as frases de um audiolivro e2v concluído que não dizem seu texto: balbuciar, uma palavra ou uma frase dita duas vezes
ou pulado, murmurar antes ou depois do texto, uma frase muito longa ou muito curta para o texto (XTTS e os outros
os mecanismos autorregressivos fazem isso de vez em quando). Apenas relatório: o audiolivro não é alterado, você decide o que refazer.
Ele lê o `.vtt` e2v grava ao lado de cada audiolivro (uma marcação por frase), transcreve cada frase com
`facebook/mms-1b-all` (1.162 idiomas, cerca de 4 GB, baixados em `./models/tts` no primeiro uso) e compara as
letras de ambos os textos, romanizadas, de modo que qualquer sistema de escrita funcione. Os limites vêm do próprio livro (as medianas de todas as suas
frases), nomes ou um texto difícil os aumentam para todo o livro, enquanto uma alucinação se destaca.
Frases com menos de 10 letras e aquelas que ainda contêm números passam apenas pela verificação de comprimento, assim como as de um idioma que o MMS não conhece.
Uma palavra com 5 letras ou mais que esteja faltando é detectada (todas as 19 frases de XTTS lidas com uma palavra omitida), uma vez em um curto período de tempo
do áudio ao redor confirma que ela não está lá: o reconhecedor omite uma palavra no início ou no final de uma frase longa
que ele ouve por conta própria. Uma palavra ausente de 3 ou 4 letras geralmente não é: o reconhecedor também omite palavras curtas em áudios de boa qualidade.
Cada frase sinalizada é impressa assim que é encontrada, e todas elas são impressas novamente em uma tabela no final, por bloco e
números das frases conforme o e2v as numera (a partir de 0). Cada frase com seu problema, seu texto, o que foi ouvido em vez disso e
suas medidas são salvas em `<audiobook>.hallucinations.json`. Enquanto é executado, uma frase é avaliada com base nas frases anteriores
A tabela do livro inteiro: uma frase impressa no início pode ser apagada no final, como indica a linha abaixo da tabela. Os números vêm do `.vtt` (o e2v nomeia cada marcação `block <n> sentence <n>`); em um audiolivro feito anteriormente,
Os blocos são contados a partir dos seus capítulos, após um bloco ter sido deixado de fora da conversão.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Uma pasta verifica todos os audiolivros nela que têm seu `.vtt` (todas as partes de um audiolivro dividido).
   - `--language` é necessário para um livro traduzido: sua tag de idioma mantém o idioma do e-book.
   - **Dispositivo**: `--device` assume os nomes da e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` ou `jetson` (meia precisão em
     as GPUs, mas MPS). Por padrão, é aquele para o qual o e2v foi instalado e a CPU quando aquele não pode ser usado.
   - **Velocidade**: 7,6 minutos de áudio levaram de 2,3 a 5,4 minutos em 4 núcleos de CPU; uma GPU é a melhor opção para um livro inteiro.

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
### Transformar um capítulo do storyboard em vídeo: `tools/chapter2video/chapter2video.py` (protótipo)
Faz o filme de um capítulo do [storyboard](#storyboard) sem converter o ebook inteiro, para testar vozes e imagens nele: uma voz por personagem, uma imagem por plano com um zoom ou uma panorâmica lentos, legendas que podem ser desligadas.
Ele lê `<ebook name>.story.json`, corrigido ou não: quem fala, os planos e o que eles mostram vêm dali.
Os modelos e os pacotes são baixados no primeiro uso.
   1. Each character who speaks has the voice picked for it in the storyboard (`--story_step voices` or the interface), else it gets one of `voices/` of its age and gender, for the words it says only: "said Anna" stays in the narrator's voice. e2v speaks the chapter with the engine of `--tts_engine` (tried with XTTS only), the options this tool does not know (`--speed`, `--temperature`...) are given to it.
   2. The shots have the pictures of the storyboard (`--story_step images` or the interface). The missing ones are drawn the same way, beside the storyboard, with the LLM (`--llm_model`, `--llm_url`) and the image model (`--image_model`) of e2v.
   3. Ele é montado como o filme de um ebook inteiro, cada imagem mudando quando começa o seu plano.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - De uma vez só: se receber um ebook em vez do storyboard, ele primeiro faz o e2v escrever o storyboard (o ebook inteiro é lido).
   - Para corrigir quem fala, um plano ou uma aparência, edite o storyboard na interface web ou à mão, também o que o modelo de imagem lê (`"picture"`).
     As vozes estão em `voices.json`, na pasta de trabalho (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` escreve os dois e para. Execute o mesmo comando de novo e só é refeito o que depende de uma correção.
   - Uma imagem corrigida é desenhada de novo sozinha. Uma voz, uma pessoa que fala ou uma frase corrigida faz o capítulo inteiro ser falado de novo.
   - Uma voz ou um texto em inglês que você corrigiu fica até que a ficha ou o plano de onde vem mude no storyboard.
   - Um personagem com `"keep": false` não é desenhado nem recebe voz. Alguém que o storyboard não nomeia (`?`) é lido pelo narrador.
   - Planos com menos de `--min_shot` segundos compartilham a imagem dos vizinhos na cena.
   - **Velocidade**: em 4 núcleos de CPU, um capítulo de 110 palavras (um vídeo de 1 minuto) levou 8 minutos para o storyboard, de 2 a 3 para os textos em inglês, 5 para as vozes (XTTS) e de 20 a 30 segundos por imagem com `dreamshaper-lcm`; `flux2-klein` precisa de 1,5 a 4 minutos para cada uma.
     Uma GPU é o caminho para um capítulo de verdade.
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
## Vozes Clonadas
Você pode carregar qualquer áudio de voz em qualquer um dos formatos de áudio suportados, a duração ideal é de cerca de 1 a 5 minutos.
Não importa se a gravação tem um fundo barulhento ou música tocando sobre ela — a E2V limpará a voz para você.
O fundo é removido pelo demucs (htdemucs) por padrão, ou pelo [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
em audio.cpp com `default_voice_separation_engine = 'voice_isolator'` em `lib/conf.py` (o Demucs assume se não puder ser executado).

A lista de vozes clonadas incorporada é principalmente em inglês. Se precisar que vozes em outros idiomas sejam oficialmente
adicionado à lista, entre em contacto connosco e iremos adicioná-los após análise.

<a id="fine-tuned-tts-models"></a>
## Modelos TTS ajustados (fine-tuned)
<a id="fine-tune-your-own-tts-model"></a>
#### Ajuste o seu próprio modelo TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Remover ruído dos dados de treino

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Coleção de modelos TTS ajustados

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Para um modelo personalizado XTTSv2 é obrigatório um clipe de áudio de referência da voz:

## A sua própria personalização do Ebook2Videobook
É livre de modificar o libs/conf.py para adicionar ou remover as definições que desejar. Se planeia fazê-lo, faça apenas
uma cópia do conf.py original para que, em cada atualização do ebook2videobook, possa guardar o seu conf.py modificado e repor
o original. Deve planear o mesmo processo para o models.py. Se desejar tornar o seu próprio modelo personalizado
num modelo ajustado oficial do ebook2videobook, contacte-nos e iremos adicioná-lo à lista de predefinições.

<a id="reverting-to-older-versions"></a>
## Reverter para versões mais antigas
As versões podem ser encontradas -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Problemas comuns:
- A minha GPU NVIDIA/ROCm/XPU/MPS não está a ser detetada?? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  A CPU é lenta (melhor numa CPU SMP de servidor) enquanto a GPU pode ter uma conversão quase em tempo real.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (No entanto, não tem clonagem de voz zero-shot, e as vozes são de qualidade Siri, mas é muito mais rápido na CPU).
- «Estou com problemas de dependências» - Use simplesmente o Docker, é totalmente autónomo e tem um modo headless,
   adicione o parâmetro  no final do comando docker run para mais informações. `--help`
- «Estou com um problema de áudio truncado!» - POR FAVOR, ABRA UM ISSUE SOBRE ISTO,
   não falamos todos os idiomas e precisamos do conselho dos utilizadores para afinar a lógica de divisão de frases.😊
- "O caminho desta pasta ebook2videobook é muito longo", ou o Piper para com `Error processing file '.../phontab'`?
   O Piper lê seus dados do espeak-ng de `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` no Windows) e não é possível abri-lo além de 159 bytes (229 no Windows),<br>
   Portanto, o caminho da pasta em si deve ter no máximo 98 caracteres no Linux/MacOS e 179 no Windows (um caractere não ASCII conta de 2 a 4).<br>
   Os scripts de inicialização verificam isso a cada inicialização, antes de instalar qualquer coisa, e param em uma pasta mais longa, que também é uma pasta instalada.<br>
   Mova a pasta para um caminho mais curto. Seus `python_env` e modelos serão movidos junto com ela (pip/pipx/Nix: em seguida, defina `E2V_HOME` para o novo caminho).

## Roteiro
- Todos os recursos abertos a contribuições públicas ⭐
- Qualquer ajuda de pessoas que falem algum dos idiomas suportados para nos ajudar a melhorar os modelos ⭐
- [x] Pré-visualizar blocos/capítulos antes de iniciar a conversão
- [x] Edição por frase convertida para uma alteração cirúrgica do texto
- [x] Gerar introduções, interlúdios e finais de música; editar interlúdios e finais
- [x] Integração de tags SML para voz, pausa, quebra e mais alterações
- [x] Informação dos parâmetros -h -help em diferentes idiomas
- [x] Digitalização OCR para PDF / JPG / BMP / PNG / TIFF
- [x] Pasta de notebooks [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Fazer com que a divisão de texto em chinês não separe palavras e melhorar a sincronização das pausas [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Composição do Docker
- [x] Podman compõe
- [x] Notebook Kaggle
- [x] Notebook Google Colab
- [x] Integração com o Audiobookshelf
- [x] Opção de tradução do e-book
- [x] Escolhas do formato de saída
- [x] Conversão com multiprocessamento
- [x] Conversão em lote de uma pasta de e-books
- [x] Deteção do dispositivo GPU
- [x] Denoise qualquer áudio de referência de fundo para upload de clonagem de voz
- [x] Upload de modelo personalizado ajustado

#### Solicitações de Usuários
- [ ] Adicionar um modelo de idioma português europeu para xttsv2, fairseq, vits, piper pelo menos (ajuda bem-vinda)
- [ ] Adicionar um modelo de idioma sindi para xttsv2, fairseq, vits, piper pelo menos (ajuda bem-vinda)

#### Motores TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] Áudio FireRed/ FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Fala de peixe/Áudio de peixe (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Áudio Higgs TTS (https://github.com/higgs-audio/higgs-audio)[cite: 1]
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
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), pesos CC BY-NC 4.0 (apenas para uso não comercial)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] TTS da Voxtral (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Tagarela (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice / CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Índice-tts / Índice TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confúcio4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Pontos TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] TTS Moss Local/Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Pocket TTS (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Fônon de gradiente (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertônica (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Tartaruga (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zonas2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zonas3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Casca (https://github.com/suno-ai/bark)[cite: 1]
- [x] Seu TTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini em audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] CSM (https://github.com/SesameAILabs/csm)

#### Tradução do Readme
- [x] Árabe (ara)
- [x] Chinês (zho)
- [x] Inglês (ENG)
- [x] Espanhol (spa)
- [x] Francês (fra)
- [x] Alemão (deu)
- [x] Italiano (ita)
- [x] Português (por)
- [x] Polaco (pol)
- [x] Turco (tur)
- [x] Russo (rus)
- [x] Holandês (nld)
- [x] Checo (ces)
- [x] Japonês (jpn)
- [x] Hindi (hin)
- [x] Bengali (ben)
- [x] Húngaro (hun)
- [x] Coreano (kor)
- [x] Vietnamita (vie)
- [x] Sueco (swe)
- [x] Persa (fas)
- [x] Iorubá (yor)
- [x] суахили (swa)
- [x] Indonésio (ind)
- [x] Eslovaco (slk)
- [x] Croata (hrv)

#### Compatibilidade SO:
- [x] 🪟 Windows x86
- [ ] 🪟 Windows ARM (não compatível)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac com Apple Silicon
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Contribuir
Antes de abrir um problema ou uma solicitação pull, leia [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md): Regras de normalização de código Python,
fluxo de trabalho de solicitação de ramificação e pull, legendas de GUI e traduções de README, adicionando um mecanismo TTS, teste.

## Procura-se doação de hardware para testes beta
Aceitamos qualquer tipo de hardware para testar o nosso desenvolvimento, como:
- Nvidia cuda de suporte >= 11,8
- Cartões XPU Intel
- Placas AMD ROCm que suportam ROCm >=5,7
- Notebook HP Fury G10/G11 ou Dell 7780 I7 ou I9

## Créditos
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) -- Um kit de ferramentas de aprendizado profundo para conversão de texto em fala, testado em pesquisas e na produção.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Mecanismo neural de conversão de texto em fala rápido e local.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- código de inferência ggml para Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- código de inferência ggml para Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) -- Um mecanismo de inferência C++ puro e tudo-em-um para modelos de áudio, alimentado por ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Modelo musical do Google Magenta, usado para os interlúdios ao lado do MusicGen (pesos CC BY 4.0).

<a id="special-thanks"></a>
## Agradecimentos especiais
Para todos os contribuintes financeiros e de código, cada contribuição e sugestão ajuda a melhorar a qualidade do E2V.