<a id="ebook2videobook"></a>
# 📚 Livre numérique vers livre audio (E2V)
> [!NOTE]
**Développement en cours : ebook2videobook transforme un ebook en film, voir [Storyboard of the movie](#storyboard).**<br>
Il part de [ebook2audiobook](https://github.com/DrewThomasson/ebook2audiobook) v26.12.24, de Drew Thomasson et ses contributeurs (Apache 2.0),<br>
et fait toujours tout ce que fait ebook2audiobook : d'un ebook à un livre audio. L'essentiel de ce qui suit décrit cela.<br>
Pas encore sur PyPI ni Docker Hub : installez-le depuis ce dépôt et construisez l'image Docker localement.

Convertisseur CPU/GPU de E-Book en livre audio avec chapitres et métadonnées<br/>
en utilisant des moteurs TTS avancés et bien plus encore.<br/>
Prend en charge le clonage vocal et 1696 langues !
> [!IMPORTANT]
**Cet outil est destiné à être utilisé uniquement avec des livres électroniques non MDR acquis légalement.** <br>
Les auteurs ne sont pas responsables de toute utilisation abusive de ce logiciel ou des conséquences juridiques qui en découlent. <br>
Utilisez cet outil de manière responsable et conformément à toutes les lois applicables.

[![Discord](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fdiscord.com%2Fapi%2Finvites%2F63Tv3F65k6%3Fwith_counts%3Dtrue&query=%24.approximate_member_count&logo=discord&logoColor=white&color=5865F2&label=Discord&suffix=%20members)](https://discord.gg/63Tv3F65k6)

### Merci de soutenir les développeurs d'ebook2videobook !
<p>
  <a href="https://ko-fi.com/athomasson2">
    <img src="https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white" alt="Ko-Fi">
  </a>
  <a href="https://secure.job-currency.com/_spec/short_r.php/0BJCp4">
    <img src="https://img.shields.io/badge/JOB-2E7D32?style=for-the-badge&logo=bitcoin&logoColor=white" alt="JOB">
  </a>
</p>

### Exécuter localement
Instructions [![Quick Start](https://img.shields.io/badge/Quick%20Start-blue?style=for-the-badge)
[![Docker Build](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml/badge.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/actions/workflows/Docker-Build.yml)  [![Download](https://img.shields.io/badge/Download-Now-blue.svg)](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/latest)   

<a href="https://github.com/ROBERT-MCDOWELL/ebook2videobook">
  <img src="https://img.shields.io/badge/Platform-mac%20|%20linux%20|%20windows-lightgrey" alt="Platform">
</a>

<a id="run-remotely"></a>
### exécuter à distance
[![Free Google Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ROBERT-MCDOWELL/ebook2videobook/blob/main/Notebooks/colab_ebook2videobook.ipynb)

<a id="gui-interface"></a>
#### Interface GUI
![demo_web_gui](https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/demo_web_gui.gif)

<details>
  <summary>Cliquez pour voir les images de l'interface graphique Web</summary>
  <img width="1728" alt="GUI Screen 1" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_1.png">
  <img width="1728" alt="GUI Screen 2" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_2.png">
  <img width="1728" alt="GUI Screen 3" src="https://raw.githubusercontent.com/ROBERT-MCDOWELL/ebook2videobook/HEAD/assets/gui_3.png">
</details>

<a id="demos"></a>
## Démos

**Nouvelle démo vocale par défaut**

https://github.com/user-attachments/assets/750035dc-e355-46f1-9286-05c1d9e88cea  

<details>
  <summary>Plus de démos</summary>

**ASMR Voice**

https://github.com/user-attachments/assets/68eee9a1-6f71-4903-aacd-47397e47e422

**Rainy Day Voice**

https://github.com/user-attachments/assets/d25034d9-c77f-43a9-8f14-0d167172b080  

**Voix de Scarlett**

https://github.com/user-attachments/assets/b12009ee-ec0d-45ce-a1ef-b3a52b9f8693

**David Attenborough Voice**

https://github.com/user-attachments/assets/81c4baad-117e-4db5-ac86-efc2b7fea921

**Exemple**

![Example](https://github.com/DrewThomasson/VoxNovel/blob/dc5197dff97252fa44c391dc0596902d71278a88/readme_files/example_in_app.jpeg)
</details>

## Lisezmoi.md

<a id="table-of-contents"></a>
## Table des matières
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
## Caractéristiques
- 🔧 **Moteurs TTS pris en charge** : `XTTSv2, Bark, Fairseq, VITS, Tacotron2, Tortoise, GlowTTS, YourTTS, Piper, Zonos2, Zonos3, GPT-SoVITS, OmniVoice, Breeze TTS, Chatterbox, Chotu-TTS, Confucius4 TTS, CosyVoice3, Dots TTS, DramaBox, FireRed Audio, FireRedTTS3, Fish Audio, GigaEdge TTS, Higgs Audio TTS, Index TTS2, Irodori TTS, Irodori TTS v5, Kale TTS, Kitten TTS2, Kokoro TTS, KugelAudio, Libra-TTS, LongCat-AudioDiT2, M5-TTS, Magpie TTS, Maya1, MioTTS, Moss TTS Local, Moss TTS Nano, NeuTTS, Pocket TTS, Qwen3 TTS, Reverb-TTS, Supertonic, Tiny Voca, VibeVoice, VoxCPM2, VoxMel TTS, Voxtral TTS, F5-TTS, Orpheus-TTS, ChatTTS, Spark-TTS, OpenVoice, MeloTTS, ZipVoice (LuxTTS), Kitten TTS`
- 📚 **Convertir plusieurs formats de fichiers** : `.epub`, `.mobi`, `.azw3`, `.fb2`, `.lrf`, `.rb`, `.snb`, `.tcr`, `.pdf`, `.txt`, `.rtf`, `.doc`, `.docx`, `.html`, `.odt`, `.azw`, `.tiff`, `.tif`, `.png`, `.jpg`, `.jpeg`, `.bmp`, `.zip`
- 💻 **TextArea** pour convertir directement un texte court en audio
- 🔍 **Numérisation OCR** pour les fichiers avec des pages de texte en tant qu'images
- 🔊 **Du texte à la parole de haute qualité** de la voix en temps quasi réel à la voix en temps quasi réel
- 🗣️ **Clonage vocal facultatif** à l'aide de votre propre fichier vocal
- 🌐 **Prend en charge 1696 langues** ([supported languages list](https://dl.fbaipublicfiles.com/mms/tts/all-tts-languages.html))
- 💻 **Adapté aux faibles ressources** — fonctionne sur **2 Go de RAM / 1 Go de VRAM (minimum)**
- 🎵 **Formats de sortie des livres audio** : mono ou stéréo `aac`, `flac`, `mp3`, `m4b`, `m4a`, `mp4`, `mov`, `ogg`, `wav`, `webm`
- 🎭 **Storyboard de l’e-book** réalisé par un LLM, sur cette machine ou sur votre propre serveur : qui dit chaque réplique, les personnages, les scènes et les plans, puis une voix par personnage, une image par plan et la musique et l’ambiance de chaque scène, à corriger avant le film ([see below](#storyboard))
- 🎬 **Film de l'ebook** (`mp4`), fait avec le livre audio : les images des plans en mouvement lent, ou animées par un modèle vidéo avec les lèvres sur la voix (GPU), les voix, les chapitres et les sous-titres ([see below](#storyboard))
- 🧠 **Tags SML pris en charge** — contrôle fin des pauses, des pauses, de la commutation vocale et plus encore ([see below](#sml-tags-available))
- 🧩 **Modèle personnalisé en option** en utilisant votre propre modèle formé (XTTSv2, VITS, FAIRSEQ, PIPER, autres sur demande)
- 🎛️ **Modèles prédéfinis affinés** formés par l'équipe E2V<br/>
     <i>(Contactez-nous si vous avez besoin de modèles affinés supplémentaires ou si vous souhaitez partager le vôtre avec la liste officielle des préréglages)</i>


<a id="hardware-requirements"></a>
##  Exigences Matérielles
- 2 Go de RAM minimum, 8 Go recommandés.
- 1 Go de VRAM minimum, 4 Go recommandés.
- Virtualisation activée si elle est exécutée sur Windows (Docker uniquement).
- CPU, XPU (Intel, AMD, ARM)*.
- CUDA, ROCm, JETSON
- MPS (processeur Apple Silicon)

*<i> Les moteurs TTS modernes sont très lents sur le processeur, alors utilisez des TTS de qualité inférieure comme YourTTS, Tacotron2, etc.</i>

<a id="supported-languages"></a>
## Langues prises en charge
[+1696 languages here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/HEAD/SUPPORTED_LANGUAGES.md)


<a id="supported-ebook-formats"></a>
## Formats de livres électroniques pris en charge
- `.epub`, `.pdf`, `.mobi`, `.txt`, `.html`, `.rtf`, `.chm`, `.lit`,
  `.pdb`, `.fb2`, `.odt`, `.cbr`, `.cbz`, `.prc`, `.lrf`, `.pml`,
  `.snb`, `.cbc`, `.rb`, `.tcr`
- **Meilleurs résultats** : `.epub` ou `.mobi` pour la détection automatique de chapitre

<a id="output-and-process-formats"></a>
## Formats de sortie et de processus
- `.m4b`, `.m4a`, `.mp4`, `.webm`, `.mov`, `.mp3`, `.flac`, `.wav`, `.ogg`, `.aac`
- Le format du processus peut être modifié dans lib/conf.py

## Balises SML disponibles
- `[break]` — silence (plage aléatoire **0,3-0,6 sec.**)
- `[pause]` — silence (plage aléatoire **1,0-1,6 sec.**)
- `[pause:N]` — pause fixe (**N sec.**)
- `[voice:/path/to/voice/file]...[/voice]` — remplace la voix par défaut ou celle choisie dans l'interface ou en ligne de commande. `[voice:none]...[/voice]` — la voix intégrée du modèle, s'il en a une
- `[prompt]...[/prompt]` — le texte n'est pas lu, c'est le prompt d'une image du film et de son mouvement. `[prompt:N]...[/prompt]` — la même chose, à l'écran pendant **N s**
- `[emotion:sadness]...[/emotion]` — Zonos2 et Zonos3 uniquement : émotion pour un passage (joie, tristesse, dégoût, peur, surprise, colère, autre, neutre ; Zonos3 également calme, confus) ou un mélange comme `[emotion:sadness=0.7,neutral=0.3]` ; les autres moteurs l'ignorent

**Consultez notre autre dépôt dédié à l'ajout automatique de SML dans votre ebook -> [E2A-SML](https://github.com/DrewThomasson/E2A-SML)**

> [!IMPORTANT]
**Avant de publier une recherche de problème d'installation ou de bogue avec soin dans l'ONGLET des problèmes ouverts et fermés<br>
pour vous assurer que votre problème n'existe pas déjà.**

>[!NOTE]
**Le format ePub n'a pas de structure standard telle qu'un chapitre, un paragraphe, une préface, etc.<br>
Vous devez donc d'abord supprimer manuellement tout texte que vous ne souhaitez pas convertir en audio.**


<a id="instructions"></a>
### Instructions
1. **Cloner le dépôt**
	```bash
	git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
	cd ebook2videobook
	```

2. **Installer / Exécuter ebook2videobook** :

   - **Linux/MacOS**  
     ```bash
     ./ebook2videobook.command
     ```
     <i>Note pour les utilisateurs de MacOS : homebrew est installé pour installer les programmes manquants.</i>
     
   - **Lanceur Mac**
     Double clic `Mac Ebook2Videobook Launcher.command`


   - **Windows**  
     ```bash
     ebook2videobook.cmd
     ```
     ou
     Double-cliquez sur `ebook2videobook.cmd`

     <i>Remarque pour les utilisateurs de Windows : scoop est installé pour installer les programmes manquants sans privilèges d'administrateur.</i>
   
1. **Ouvrez l'application Web** : cliquez sur l'URL fournie dans le terminal pour accéder à l'application Web et convertir les livres électroniques. `http://localhost:7860/`
2. **Pour le lien public** :
   `./ebook2videobook.command --share` (Linux/MacOS)
   `ebook2videobook.cmd --share` (Windows)
   `python app.py --share` (tous les systèmes d'exploitation, uniquement une fois installé et avec le Python de son dossier python_env)

> [!IMPORTANT]
**Si le script est arrêté et exécuté à nouveau, vous devez actualiser votre interface graphique gradio<br>
pour permettre à la page Web de se reconnecter à la nouvelle prise de connexion.**

<a id="pip-install"></a>
### Installer avec pip/pipx
Une autre façon d'installer et de lancer ebook2videobook, sans cloner le dépôt : pip installe la commande `ebook2videobook`<br>
(tous les systèmes d’exploitation, n’importe quelle version de Python 3.8 ou ultérieure). Le dépôt cloné avec ses scripts de lancement ci-dessus continue de fonctionner de la même manière.

1. **Installez la commande** depuis ce dépôt (pas encore sur PyPI)
   ```bash
   pipx install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   ou avec des UV
   ```bash
   uv tool install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```
   ou avec un pépin
   ```bash
   pip install git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   ```

2. **Installer/Exécuter ebook2videobook**, avec les mêmes options que les scripts de lancement :
   ```bash
   ebook2videobook
   ```
   ```bash
   ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
   ```
   Si la commande est introuvable (le dossier des scripts de pip ne figure pas dans votre PATH) : `python -m ebook2videobook`

- Au premier démarrage, ebook2videobook est copié dans `~/ebook2videobook` (`%USERPROFILE%\ebook2videobook` sous Windows) et installé à cet emplacement<br>
  avec son script de lancement, exactement comme le feraient `./ebook2videobook.command` ou `ebook2videobook.cmd`.
- Pour utiliser un autre dossier, définissez-le `E2V_HOME` avant le premier démarrage et conservez-le pour les suivants<br>
  (c'est-à-dire `export E2V_HOME=/data/ebook2videobook` sur Linux/MacOS, `setx E2V_HOME D:\ebook2videobook` puis un nouveau terminal sur Windows).<br>
  Gardez son chemin d'accès court : 98 caractères au maximum sous Linux/MacOS, 179 sous Windows, voir [Common Issues](#common-issues).
- Ce dossier est un dossier ebook2videobook standard : `./ebook2videobook.command` (`./e2v.sh`) et `ebook2videobook.cmd` (`e2v.cmd`) y fonctionnent également.
- Si ce dossier contient déjà un ebook2videobook cloné ou téléchargé, il est lancé tel quel et pip ne le modifie jamais.
- Chemins relatifs donnés à `--ebook`, `--ebooks_dir`, `--voice`, `--voice_map`, `--custom_model` et `--output_dir`<br>
  sont lus à partir du dossier dans lequel vous saisissez la commande.
- Pas besoin de désactiver votre environnement virtuel ou votre environnement Conda : ebook2videobook fonctionne toujours dans son propre `python_env`.
- **Docker** : `ebook2videobook --script_mode build_docker` (éventuellement avec `--docker_mode compose` ou `--docker_mode podman`)<br>
  compile l'image à partir de ce dossier. Exécutez également les commandes `docker run` / `docker compose` qu’il affiche à partir de ce dossier :<br>
  leurs `./ebooks`, `./audiobooks`... montages et les fichiers compose sont relatifs à celui-ci. L'image prend les mêmes options,<br>
  avec des chemins à l’intérieur du conteneur (`/app/...`), voir [Docker](#docker).
- **Mise à jour** : `pipx upgrade ebook2videobook`, `uv tool upgrade ebook2videobook` ou `pip install -U git+https://github.com/ROBERT-MCDOWELL/ebook2videobook.git`.<br>
  Au prochain démarrage, les fichiers de l'application seront mis à jour et `python_env`, les modèles, les voix, les livres audio et tout ce que vous avez ajouté au dossier seront conservés.
- **Désinstaller** : `pip uninstall`, `pipx uninstall` ou `uv tool uninstall` seuls ne font que supprimer la commande :<br>
  le dossier et ses gigaoctets de modèles restent. Désinstallez d'abord ebook2videobook avec la commande elle-même :
  1. Déplacez vos livres audio hors du sous-dossier `audiobooks` du dossier : tout le contenu du dossier sera supprimé.
  2. `ebook2videobook --uninstall`<br>
     Il exécute le programme de désinstallation du dossier, qui vous demande de confirmer, puis supprime les raccourcis et les programmes qu’il a installés<br>
     (répertorié dans `.installed`) et le contenu du dossier, puis il supprime le dossier.
  3. Exécutez la dernière commande affichée pour supprimer `ebook2videobook` lui-même, ce qui dépend de la manière dont vous l’avez installé :<br>
     `pipx uninstall ebook2videobook`, `uv tool uninstall ebook2videobook` ou `pip uninstall ebook2videobook`.
  4. Si vous avez créé des images Docker : `docker rmi ebook2videobook:<tag>` et `docker volume rm e2v_venvs`<br>
     (avec Podman : `podman rmi localhost/ebook2videobook:<tag>` et `podman volume rm e2v_venvs`).

<a id="basic-usage"></a>
### Utilisation de base
   - **Linux/MacOS**:
     ```bash
     ./ebook2videobook.command --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
   - **pip / pipx install** (tous les systèmes d’exploitation)
     ```bash
     ebook2videobook --headless --ebook <path_to_ebook_file> --voice <path_to_voice_file> --language <language_code>
     ```
     
  - **[--ebook]** : Chemin d'accès à votre fichier eBook
  - **[--voice]** : Chemin du fichier de clonage vocal (facultatif)
  - **[--language]** : Code de langue en ISO-639-3 (i.e. : ita pour l'italien, eng pour l'anglais, deu pour l'allemand...).<br>
    La langue par défaut est eng et --language est facultatif pour la langue par défaut définie dans ./lib/lang.py.<br>
    Les codes ISO-639-1 à 2 lettres sont également pris en charge.


<a id="example-of-custom-model-zip-upload"></a>
###  Exemple d'envoi d'un modèle personnalisé en zip
  (doit être un fichier .zip contenant les fichiers obligatoires du modèle. Exemple pour XTTSv2 : config.json, model.pth, vocab.json et ref.wav)
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --headless --ebook <ebook_file_path> --language <language> --custom_model <custom_model_path>
     ```
     <i>Remarque : le ref.wav de votre modèle personnalisé est toujours la voix sélectionnée pour la conversion</i>
     
- **<custom_model_path>** : chemin du fichier `model_name.zip`,
      qui doit contenir (selon le moteur tts) tous les fichiers obligatoires<br>
      (voir ./lib/models.py).

<a id="storyboard"></a>
### Storyboard du film
D'un ebook à un film : un LLM lit tout l'ebook et écrit
   1. **son dialogue** : qui dit chaque réplique, et quels mots exactement. Les répliques sont là où l'ebook a des guillemets ou des tirets, dans toutes les langues, même traduit ; le lecteur de [E2A-SML](https://github.com/DrewThomasson/E2A-SML) trouve qui les dit.
      Tout le reste est de la narration (voix off).
      Le LLM ne lit pas aussi bien toutes les langues : vous êtes prévenu quand il ne trouve personne pour un tiers des répliques ou plus. Il ne peut pas dire quand un nom est faux, vérifiez-en quelques-uns.
   2. **ses personnages**, une fiche chacun : noms, rôle, genre, âge, apparence, caractère, voix, et lequel raconte l'histoire, s'il y en a un.
      Il commence par ceux qui parlent. Celui qui ne parle jamais y est quand le livre le nomme souvent ou le montre plus d'une fois. Les noms des autres sont donnés quand la liste est faite : une image peut quand même les montrer, sans fiche ni portrait.
      L'âge est celui que donne le livre, sinon le plus probable d'après ce qu'il dit : un garçon à l'école, la mère de filles adultes. La voix et le portrait sont choisis avec lui : corrigez-le sur la fiche quand il est faux.
   3. **son découpage** : les scènes, chacune avec ce qui s'y passe, son lieu et à quoi il ressemble, l'heure, l'atmosphère, qui est là et comment elle est jouée :
      où est chacun, ce qu'il fait. Une longue conversation au même endroit est coupée en scènes d'environ 4 minutes, le film passe de l'une à l'autre sans interruption.
      Dites combien de minutes dure le film : ce dont l'histoire a le moins besoin est laissé de côté, d'autres scènes sont raccourcies, comme un producteur le fait d'un roman.
      Ce qui reste est dans les mots de l'ebook, rien n'est réécrit. Par défaut, tout l'ebook reste.
   4. **son scénario** : les plans de chaque scène qui reste : qui est à l'image, le cadrage et ce qu'on voit pendant qu'on entend les mots. Un plan dure environ 6 secondes, jusqu'à 10 sauf si une phrase est plus longue.
      Le texte est coupé là où finit une voix, une phrase ou un paragraphe, jamais par le LLM. Qui parle vient du dialogue : chaque plan a au plus une personne qui parle, et son propre son.

**Le type de l'ebook** dit comment il est lu : la liste à côté de **Storyboard**, ou `--ebook_type`. Un manuel n'a pas de personnages, un roman n'a pas d'étapes à suivre.

| Type | `--ebook_type` | How it is read |
|---|---|---|
| Automatic | `auto` | The LLM tells the type once, from a few extracts. You are told which one, and the title of the storyboard has it |
| Novel | `novel` | An invented story: who says each line, its characters, its scenes as actors play them |
| Children's story | `children` | The same, with simple actions and big gestures, nothing more frightening than the text |
| Narrative | `narrative` | A true story (biography, memoir, history, travel): the same, its people, places and dates as they were, nothing made more dramatic |
| Essay, advice | `essay` | Ideas: no dialogue nor characters, the narrator reads all of it. An idea is shown by its example, or by ordinary people who do something of every day |
| Technical, science | `technical` | How something works or is done: no dialogue nor characters. A scene is one subject, a shot is the very thing the text speaks of, an object, a tool, the hands that do the step |
| Poetry | `poetry` | One poem is one scene: what its verses speak of, and their feeling |

Un essai et un ebook technique n'ont pas de répliques, même quand ils citent quelqu'un. Vous pouvez toujours ajouter un personnage avec ✚. Leurs images ne montrent rien à lire : un modèle d'image n'écrit correctement ni mot, ni nombre, ni formule.
Le type vaut pour tout l'ebook, pas pour un chapitre : ses personnages et ses lieux sont les mêmes partout. La liste garde votre choix pour l'ebook suivant. Avec un autre type, l'ebook est relu, seul ce qui est verrouillé reste ; dans un essai ou un ebook technique, les personnages d'avant sont laissés hors du film, ils reviennent avec un type qui en a.
Un projet fait avant l'existence des types est un roman, il n'est pas relu.

Ensuite, sans le LLM, chaque personnage qui parle reçoit **une voix** de `voices/` de son âge et de son genre, pour ses propres mots seulement : `said Alice` reste à la voix off, qui a la voix du livre audio.
Le personnage qui raconte l'histoire et la voix off sont la même personne : elle en reçoit une de son âge et de son genre si vous n'en avez donné aucune.
Tous les moteurs TTS fonctionnent, ceux qui clonent une voix donnent le meilleur résultat.

Ensuite un modèle d'image dessine **ses images**, sur cette machine : une de chaque personnage et de chaque lieu, et à partir d'elles une de chaque plan, pour qu'un visage, des vêtements et une pièce restent les mêmes d'un plan à l'autre, vus d'aussi près que le dit le cadrage.
Le LLM écrit en anglais ce que lit le modèle d'image.

Enfin, **le film** est fait avec le livre audio, `<audiobook name>.movie.mp4` à côté de lui : l'image de chaque plan pendant qu'on lit ses mots, avec un zoom ou un panoramique lent, le son, les chapitres et les sous-titres, qui sont aussi dans `<audiobook name>.movie.vtt`.
Il n'a pas besoin de GPU.

Avec un GPU de 12 Go ou plus, un modèle vidéo peut **animer les plans**, chacun à partir de son image : le personnage qu'on voit parler dit ses mots, les lèvres sur sa voix, immobile pendant que le narrateur continue (`said Alice`), et les autres plans bougent comme le LLM l'a écrit : un geste, des feuilles, la lumière.

Comment s'en servir :
   - **Interface Web** : cochez **Storyboard** et convertissez. Après l'aperçu des chapitres, si celui-ci est activé, le LLM lit le dialogue, les personnages, ce qui se passe et les scènes : cela prend un certain temps. Seuls les chapitres que vous avez conservés sont lus.
     Ensuite, le storyboard s'affiche, une seule page pour tout. **En haut**, ce qui se passe dans l'ensemble de l'e-book. **En dessous**, la liste des chapitres, et à côté, le panneau du chapitre sélectionné : son résumé, ses options, ses personnages, ses scènes et leurs plans.
     🡆 passe à l'étape suivante et revient au même panneau, qui contient davantage d'éléments : les plans de chaque scène et les voix, une image de chaque personnage et de chaque lieu, puis les images et les sons d'une scène, à titre d'exemple. Le texte au-dessus de 🡆 indique lequel vient ensuite.
     Le dernier 🡆 permet d'accéder à tout ce qui manque encore, puis au livre audio et à son film. 🡄 permet de revenir à la page principale ; vos modifications sont enregistrées.
     Vous pouvez corriger n’importe quoi à tout moment, 🡆 puis 🡆 ne refait que ce que votre correction modifie. Cliquez sur un titre dans le panneau pour réduire sa partie.
     Ce que vous avez corrigé reste, il n'y a rien à cocher : ce qui a un 🔒 dans une liste est conservé, le ⇄ sous cette liste ne remplace que le reste.
     Pour abandonner une voix, une image ou un son, le ⇄ qui se trouve à côté en crée un autre. Une scène reste telle que vous l'avez corrigée, jusqu'à ce que vous la corrigiez à nouveau.
     Le texte en anglais d'une image ou d'un son reste également affiché jusqu'à ce que le personnage, le lieu ou la scène dont il parle change.
     Les résumés sont rédigés dans la langue de l'interface. Un chapitre très court n'en a pas. Ils ne sont là que pour vous aider : le film ne les utilise pas, et la ligne de commande ne les crée pas.
     Tant que **Storyboard** est coché, vous ne pouvez choisir qu'un format de sortie avec vidéo : `mp4`, `mov` ou `webm`.
     - **Les options du film**. Les listes situées à côté de **Storyboard**, sur la page principale, concernent l'ensemble du film : le type d'e-book, le LLM, le modèle d'image ou l'absence totale d'images, le **style** des images, la taille du film ou l'absence de film, son mouvement et son son.
     Le style est cinéma, animation 3D, dessin animé, un autre de la liste, ou vos propres mots en anglais. Automatique : le LLM choisit celui qui convient au livre.
     Chaque chapitre a son propre style, son propre mouvement et son propre son en haut de sa vignette, le tout sur **Auto** : comme l'indique la page principale, même si vous le modifiez ultérieurement. Choisissez-en un autre, et seul ce chapitre en bénéficiera.
     Un chapitre avec de la musique ou une ambiance a également son propre style de musique et ses propres volumes, également en mode **Auto** : comme l'indique **Tout le film**. Choisissez-les ou saisissez-les.
     Le LLM, le modèle d'image et la taille sont les mêmes pour tous : le LLM lit tout l'ebook, un personnage est dessiné par un seul modèle, et un film a une seule taille.
     - **Le film entier**, sous le résumé : cliquez dessus pour l'ouvrir. Saisissez la **durée du film**, puis ✂ : chaque scène est conservée (✔), raccourcie (✂) ou supprimée (✖). En fonction de ce que l'histoire perd sans elle, c'est toujours la dernière qui compte.
     Ceci est une proposition : modifiez-la pour n'importe quelle scène. Vos choix restent (🔒) avec une autre durée, ✂ les compense avec les autres scènes. **Auto** reprend les vôtres : la scène est ce que la durée du film lui donne.
     La durée est une estimation, 13 lettres par seconde et une seconde de silence entre deux plans : une voix lente fait un film plus long.
     Des phrases entières partent, jamais un bout de phrase, et rien n'est écrit à leur place : lisez ce qui reste d'une scène importante, un petit LLM peut laisser de côté ce dont parle une phrase suivante.
     Ce qui est laissé de côté n'est ni lu, ni dessiné, ni dans le livre audio, mais il reste dans le fichier du projet : remettez-le quand vous voulez, 🡆 ne fait alors que ce qui manque.
     Pour raconter l'histoire avec d'autres mots, en moins de mots, [summarize the ebook](#summarize-ebook) d'abord et convertir son résumé.
     Il y a aussi la narration, lue par une voix off ou non, et une fois qu'il y a des sons, le style de la musique (**Automatique** : le LLM choisit celui qui convient au livre) et les volumes.
     - **Personnages** : ceux qui figurent dans ce chapitre. Un personnage est le même dans tous les chapitres, et un lieu aussi : une correction le modifie partout.
     ✚ ajoute un personnage et 🗑 en supprime un. Une autre lecture peut le retrouver : décochez plutôt **Dans le film** pour le laisser de côté pour de bon.
     ⇄ recherche à nouveau les caractères de l'ensemble de l'e-book. Il conserve ceux que vous avez corrigés, et une fois que vous continuez avec 🡆, il les conserve tous (🔒) : à partir de ce moment-là, une autre lecture ou d'autres chapitres n'ajoutent que de nouveaux caractères.
     Vous pouvez toujours les corriger. Pour qu'un personnage soit relu, 🗑 puis ⇄.
     Déposez **votre image d'un personnage** sur sa fiche, et il a cette apparence dans tout le film : voir **Vos images** plus bas.
     La feuille contient également la voix : écoutez un échantillon, choisissez-en une autre ou laissez ⇄ s'en charger. La liste comprend également les voix que vous avez importées sur la page principale. La voix off se trouve au-dessus des personnages.
     - **Scènes** : celles de ce chapitre, ⇄ sous la liste, cherchez-les à nouveau.
     Le **lieu** d'une scène est l'endroit où elle se passe, comme le décor d'un film. Toutes les scènes du même lieu partagent son apparence et son image : une correction, ou votre propre image de ce lieu, les change toutes.
     Choisissez un autre lieu, ou tapez-en un nouveau, pour ne déplacer que cette scène.
     **Mise en scène** est ce que vous demandez aux acteurs : écrivez-la à votre façon, puis le ⇄ de la scène refait ses plans à partir d'elle.
     La scène a également sa musique et son ambiance : le texte de chacune et un lecteur. Décochez-la pour une scène sans elle, corrigez le texte puis ⇄, ou déposez-y votre propre fichier.
     - **Le script de la scène**, plan par plan : cliquez sur un plan ou sur son image pour le corriger. ✂ coupe une scène ou un plan en deux, ⤒ le joint au plan précédent, **Dans le film** supprime un plan ou le remet en place.
     **Qui le dit** est l'endroit où vous vérifiez le dialogue : choisissez quelqu'un ou saisissez un nouveau nom, ce qui ajoute ce personnage. Cochez d'abord la case située en dessous pour attribuer le nouveau nom à toutes les répliques de l'ancien personnage. **—** signifie personne : c'est la voix off qui parle.
     Un texte de l'ebook peut être un **prompt** au lieu d'une réplique : choisissez 🎬 **Prompt** comme voix de son plan. Son texte est alors ce que l'image montre, et comment elle bouge, pendant les secondes que vous choisissez, et personne ne le lit.
     Dans l'ebook lui-même, ou dans ses chapitres dans l'interface, `[prompt]...[/prompt]` autour d'un texte fait la même chose, aussi autour d'un texte que vous ajoutez : `[prompt:6]A castle in the fog, ravens around the tower.[/prompt]`.
     Le LLM ne fait que le traduire en anglais.
     Le bouton 🎬 d'une scène le fait pour toute sa narration, et le fait de décocher **La voix off lit la narration** dans **Tout le film** l'exclut de l'ensemble : seuls les personnages sont entendus.
     Le livre audio a les mêmes silences, les sous-titres n'ont rien à cet endroit.
     - **Les images** sont à leur place : dans la fiche du personnage, du lieu ou du plan. Les personnages et les lieux sont dessinés une nouvelle fois pour chaque style d'un chapitre.
     Un personnage ou un lieu a une image pour chaque style dans lequel on le voit, avec la même apparence et les mêmes mots. Vos propres images restent telles quelles dans tous les styles.
     Corrigez le texte en anglais, ou la lumière de la scène, et ⇄ à côté du texte dessine à nouveau celui-ci. 🖼, en haut du panneau, crée toutes les images et les sons qui manquent à ce chapitre.
     Déposez votre propre image sur celle qui est affichée pour la remplacer. Pour conserver un dessin, quelles que soient les modifications que vous y apportez ultérieurement, téléchargez-le et déposez-le à nouveau : il vous appartient alors.
     - **Le mouvement** du film est un zoom lent, qui parle, ou chaque plan. Chaque plan a alors son propre : **automatique** (un discours de quelqu'un vu de suffisamment près parle, le reste bouge ou non comme l'indique la liste), parle, bouge ou zoom lent uniquement, et ce qui bouge, en anglais.
     Une fois le film fait, ✎ a les deux pour le plan de la phrase : ✔ les garde, ⇄ refait ce plan.
     ✔ sans changement donne une autre prise.
     - **Fichiers** : sous la liste des chapitres, ↧ permet de télécharger le projet, 🡅 permet de revenir en arrière et 📜 permet de télécharger le script de l'ensemble du film pour le lire ou l'imprimer, dans [Fountain](https://fountain.io), le format texte des programmes pour les scripts.
     - **Le film** est diffusé au-dessus du livre audio, ↧ donne les deux. Pour corriger une phrase, arrêtez le film sur celle-ci, ✎ puis ⇄ : le livre audio et le film sont refaits, seule l'image de cette phrase est à nouveau animée.
     Tout est comme pour le chapitre entier : ses voix, les réglages du moteur TTS au moment de sa conversion, quoi que dise maintenant la page principale, et son style.
     L'image n'est pas redessinée.
   - **Mode sans interface** : les mêmes fiches sont dans un fichier de projet, `<ebook name>.story.json`
     L'option `--story` demande un `--output_format` avec vidéo : `mp4` (par défaut), `mov` ou `webm`.
     1. Écrire qui dit chaque réplique et s'arrêter là :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step dialogue
     ```
        Dans `"dialogue"`, corrigez le `"speaker"` d'une réplique : un personnage, un nouveau nom, `"?"` pour quelqu'un sans nom, ou vide pour le narrateur. Ajoutez `"locked": true` pour la garder quand l'ebook est relu.
        Laissez son `"chapter"` et ses `"spans"`, qui disent où elle est dans le texte. Une fois qu'il y a des scènes, corriger qui parle dans un plan change aussi sa réplique, et inversement.
        Puis écrire les personnages :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step characters
     ```
     2. Modifiez le fichier : `"locked": true` garde un personnage tel quel, `"keep": false` le laisse de côté, `"narrator": true` est celui qui raconte l'histoire (aucun : une voix off).
        Seul `"name"` est obligatoire, vous pouvez donc aussi écrire le fichier vous-même avant la première exécution.
     3. Écrire les scènes et ce que le film en garde, et s'arrêter là. `--movie_length` est le nombre de minutes qu'il dure, environ, `0` ou rien tout l'ebook :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step outline --movie_length 90
     ```
        Chaque scène a son `"outline"` : `keep`, `shorten` ou `leave_out`, et son `"weight"`, ce que l'histoire perd sans elle : `main`, `useful` ou `extra`.
        Une autre durée refait le découpage, la même le laisse comme vous l'avez corrigé.
        `"outline_locked": true` garde votre choix quelle que soit la durée. Dans une scène à raccourcir, `"keep": false` laisse un plan de côté. S'il n'y en a aucun, le LLM les choisit.
        `"movie_length"` dans le fichier est la même chose que l'option.
     4. Écrire les plans et s'arrêter là. Un texte déjà lu n'est pas relu. Le scénario est aussi écrit pour être lu, à côté du fichier du projet : `<ebook name>.fountain`.
        Une correction se fait dans le fichier du projet, pas là :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step scenes
     ```
     5. Modifiez les scènes : `"locked": true` en garde une telle quelle. Le texte d'un plan est dans ses `"sentences"`, une par ligne : déplacez une ligne vers le plan d'avant ou d'après pour changer l'endroit où il commence, copiez un plan et répartissez ses lignes pour le couper en deux.
        `"kind"` est `narration`, `speech`, `thought` ou `prompt`, `"speaker"` un personnage ou `"?"` pour quelqu'un d'autre, `"spoken"` seulement les mots que dit ce personnage, sans le `said Alice` du narrateur (vide : tout le texte).
        Personne ne lit un `prompt`, son texte est ce que montre l'image, pendant ses `"seconds"` (1 à 60, sans elles 4 à 8 selon la longueur du texte).
     6. Choisir les voix et s'arrêter là :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step voices
     ```
     7. Modifiez les `"voices"` : `"file"` est une voix de `voices/` (`eng/child/female/DaisyStudious.wav`), un fichier audio à côté du fichier du projet ou le chemin de n'importe quel autre, nettoyé comme celui de `--voice`.
        Vide : lu par la voix off, l'entrée au nom `""`. `"locked": true` la garde quand l'âge ou le genre du personnage change.
        `"narrate_speeches": false` laisse de côté ce que la voix off dit à l'intérieur d'une réplique (`said Alice`) : on n'y entend que les mots des personnages.
        `"narrate": false` laisse de côté toute la narration.
     8. Dessiner les personnages et les lieux (`--story_step looks`), puis les plans (`--story_step images`). `--image_style` choisit le style :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --story_step looks --image_style watercolor
     ```
        `"chapter_options"` donne autre chose à certains chapitres : `{"2": {"image_style": "cartoon"}, "5": {"image_style": "3d", "movie_motion": "speech", "movie_sound": "music"}}`.
        Les numéros sont les `"chapter"` des scènes, les valeurs celles de `--image_style`, `--movie_motion`, `--movie_sound`, `--music_style`, `--music_volume` et `--ambience_volume`.
        Ce qui n'y est pas est comme pour le film.
        Un personnage ou un lieu a son image dans ces styles dans son `"styled"`.
     9. Les images sont à côté du fichier du projet, dans `<ebook name>.story_pictures/`. Chaque personnage, lieu et plan a sa `"picture"` :
        `"text"` est ce que le modèle d'image en lit (le style, les apparences, le lieu et la `"light"` de la scène sont ajoutés à un plan), `"seed"` un autre nombre pour une autre image, `"file"` peut être une image à vous, `"locked": true` garde celle qu'il a.
        Seul ce qu'une correction change est redessiné : une nouvelle apparence d'Alice, et les plans où on la voit.
        Pour donner votre image d'un personnage ou d'un lieu avant cela, un chemin suffit : `"picture": "alice.jpg"`, à côté du fichier du projet.
     10. Relancez-le sans `--story_step` pour le livre audio et son film, ou pour toutes les étapes d'un coup. `--movie_size` est `480p`, `720p`, `1080p` ou `none` pour le livre audio seul, `--image_model none` se passe des images, et donc du film :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_size 1080p
     ```
     11. `--movie_motion speech` anime les plans où on voit un personnage parler, `all` les autres aussi. Chaque plan a son `"motion"` :
         `"mode"` est `auto`, `speaks`, `moves` ou `still`, `"text"` ce qui bouge, en anglais (vide : le LLM l'écrit), `"seed"` un autre nombre pour une autre prise.
         Avec `all`, `--motion_model ltx` donne les plans où personne ne parle à un modèle plus grand, voir **Mouvement** ci-dessous.
         Donnez-la aussi à `--story_step images`, pour lire et corriger ces textes avant le film. Seul ce qui a changé est refait :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_motion speech
     ```
     12. `--movie_sound music` met de la musique sous les voix, `ambience` les sons du lieu, `all` les deux. Donnez-la à `--story_step sounds` pour les écrire et les faire, puis s'arrêter là.
         Chaque scène a sa `"music"` et son `"ambience"` : `"text"` est ce que lit le modèle de son, en anglais, `"seed"` un autre nombre pour en avoir une autre, `"file"` peut être un fichier à vous, `"on": false`, ou simplement `"music": false`, s'en passe.
         `"music_style"`, `"music_volume"` et `"ambience_volume"` (en pour cent) valent pour tout le film, comme `--music_style`, `--music_volume` et `--ambience_volume`, `"chapter_options"` en donne d'autres à un chapitre : `{"3": {"music_style": "horror", "music_volume": 60}}` :
     ```bash
     ./ebook2videobook.command --headless --ebook '/path/to/file' --language eng --story --movie_sound all --music_volume 80
     ```
     L'interface prend le même fichier (🡅 et ↧ sous la liste des chapitres), ou un fichier zip de celui-ci avec ses images et ses sons, que ↧ donne une fois qu'il en a.
   - **LLM** : téléchargé à la première utilisation (2,7 Go pour le plus petit) et exécuté par llama.cpp sur votre GPU, ou lentement sur le CPU. `--llm_model` en choisit un autre, y compris n'importe quel fichier `.gguf`.
     Sur un Mac avec un CPU Intel, llama.cpp n'a pas de paquet : il est compilé la première fois, 5 à 30 minutes, avec le `cmake` qu'installe e2v et le compilateur de macOS (`xcode-select --install`).
     Un LLM est lent sur ces machines, surtout avec 8 Go de RAM : un autre ordinateur peut lui servir de serveur, voir plus bas.
   - **Vos images** de personnages et de lieux, en JPEG, PNG ou WebP : le LLM regarde chacune et écrit ce qu'il voit, et ces mots, pas ceux de la fiche, sont dans le prompt de chaque plan avec ce personnage ou ce lieu.
     Vous pouvez les corriger dans la fiche du personnage ou du lieu. `flux2-klein` s’appuie également sur l’image elle-même : même visage, mêmes vêtements.
     `dreamshaper-lcm` reprend le visage et les cheveux de votre image d'un personnage, et n'a que les mots pour les vêtements et les lieux.
     Un seul visage qui regarde l'appareil, pas trop loin, marche le mieux. Pour voir, le LLM a besoin d'un fichier de plus, téléchargé la première fois (0,7 Go pour le plus petit). Un fichier `.gguf` à vous a besoin de son fichier `mmproj` à côté, votre propre serveur d'un modèle qui lit les images : sans cela, les mots de la fiche sont utilisés et vous êtes prévenu.
   - **Votre propre serveur LLM** (Ollama, LM Studio, vLLM, une API cloud...) : `--llm_url`, pour l'interface web aussi. Le texte de l'ebook, et vos images de personnages et de lieux, sont envoyés à ce serveur.
     Son premier modèle est utilisé, `--llm_model` en choisit un autre. Une clé d'API se met seulement dans l'environnement, jamais dans la ligne de commande ni dans l'interface : `E2V_LLM_API_KEY`
     ```bash
     ./ebook2videobook.command --llm_url http://localhost:11434/v1
     ```
   - **Modèle d'image** : `--image_model`, téléchargé à la première utilisation. `flux2-klein` ([FLUX.2 klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B), 16 Go), pour un GPU de 12 Go ou plus, garde les visages, les vêtements et les lieux.
     `dreamshaper-lcm` ([DreamShaper 8 LCM](https://huggingface.co/Lykon/dreamshaper-8-lcm), 5,5 Go), pour un GPU plus petit ou un CPU, est plus simple.
     Il garde le visage et les cheveux de chaque personnage, à partir du portrait qu'il a dessiné ou de votre image, avec [IP-Adapter](https://huggingface.co/h94/IP-Adapter) (2,6 Go de plus) : redessinez un portrait jusqu'à ce qu'il vous plaise, tous les plans le suivent.
     Les vêtements et les lieux ne suivent que les apparences écrites, comme deux personnes vues de loin, et trois ou plus dans un plan : leurs visages seraient mélangés.
     Un rire ou un cri est plus doux avec un visage gardé. Sur un CPU à 4 cœurs, une image prend environ 30 secondes avec lui et 1,5 à 4 minutes avec `flux2-klein` : prenez un GPU pour un roman entier.
   - **Film** : `--movie_size`, 720p par défaut. Sur un CPU à 4 cœurs, il est fait environ 6 fois plus vite qu'il ne dure, `1080p` deux fois moins vite. Une heure fait environ 0,5 Go, et autant dans le dossier de la conversion, pour corriger une phrase sans tout refaire.
     Un bord uni laissé autour d'une peinture est coupé. Les images font environ 1024 pixels de large : `1080p` donne un film plus fluide, pas plus net. Les plans d'une scène de moins de 2 secondes partagent une image.
   - **Mouvement** : `--movie_motion`, aucun par défaut. [Kandinsky S2V Lite](https://huggingface.co/kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers) (24 Go à télécharger) pour les personnages qui parlent, [Kandinsky 6 Lite](https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers) (25 Go) pour les autres plans, sur un GPU de 12 Go ou plus, et 32 Go de RAM : ils lisent les voix et les textes avec un modèle de 18 Go, qui passe sur le disque quand la mémoire manque.
     Sur un CPU, cela marche mais prend environ une heure par seconde de film.
     `--motion_model ltx` donne ces autres images à [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5-Diffusers) (70 Go), un modèle beaucoup plus grand, pour un GPU de 16 Go ou plus : ce qui ne rentre pas dessus attend dans la RAM, jusqu'à 32 Go, et est relu sur le disque avec moins.
     Acceptez d'abord ses conditions sur sa page avec votre compte Hugging Face, puis attribuez à `HF_TOKEN` un token de ce compte. Sa licence est gratuite pour un chiffre d'affaires inférieur à 10 millions de dollars par an.
     Ses clips ont une résolution de 1 024 x 576, la taille des images, et durent jusqu'à 19 secondes. Les personnages qui parlent restent avec Kandinsky S2V Lite, le seul qui bouge les lèvres en fonction de sa voix.
     Les clips de Kandinsky sont en 864 x 480. Ils sont tous agrandis pour `720p` et `1080p`, et restent en `<ebook name>.story_pictures/` : une conversion qui a été interrompue reprend à partir de là. Le fichier zip de l'interface ne les inclut pas.
     Une réplique dure au moins 4,7 secondes pour le modèle, même un seul mot. Un plan qui ne peut pas être fait garde son zoom lent, le film ne s'arrête jamais pour cela.
     Il parle le mieux avec une seule personne dans l'image : à deux, l'autre peut aussi bouger les lèvres, choisissez `still` ou `moves` pour ce plan.
   - **Son** : `--movie_sound`, aucun par défaut. La musique vient du modèle des interludes (`--interlude_model`), d'après l'atmosphère de la scène : les scènes d'un chapitre avec la même atmosphère en partagent une.
     L'ambiance vient de [AudioLDM 2](https://huggingface.co/cvssp/audioldm2) (4,5 Go à télécharger), d'après son lieu et son heure. Les deux baissent avant que quelqu'un parle et remontent après, et laissent la place à un interlude.
     Dans une longue scène, la musique se repose de temps en temps. Sur un CPU à 4 cœurs, comptez environ 2 minutes pour chacune, la même n'est faite qu'une fois.
     Seul le film les a, le livre audio reste tel quel. Elles sont dans `<ebook name>.story_sounds/`. Un son qui ne peut pas être fait est laissé de côté, le film ne s'arrête jamais pour cela.

### Guide détaillé avec la liste de tous les paramètres utilisables
   - **Linux/MacOS**
     ```bash
     ./ebook2videobook.command --help
     ```
   - **Windows**
     ```bash
     ebook2videobook.cmd --help
     ```
   - **pip / pipx install** (tous les systèmes d’exploitation)
     ```bash
     ebook2videobook --help
     ```
   - **Ou pour tous les systèmes d'exploitation**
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

REMARQUE : en mode gradio/gui, pour annuler une conversion en cours, cliquez simplement sur le [X] du composant de téléchargement de livre électronique.
ASTUCE : s'il faut une pause plus longue, ajoutez '[pause:3]' pour 3 s, etc.

<a id="docker"></a>
### Docker
1. **Cloner le dépôt** :
```bash
   git clone https://github.com/ROBERT-MCDOWELL/ebook2videobook.git
   cd ebook2videobook
```
2. **Construire le conteneur**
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
4. **Lancer le conteneur :**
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
- REMARQUE : MPS n'est pas exposé dans Docker, le CPU doit donc être utilisé
- REMARQUE : le volume nommé `e2v_venvs` conserve les moteurs TTS installés dans leur propre environnement virtuel (GPT-SoVITS, Zonos2, Zonos3, OmniVoice, F5-TTS, ZipVoice, Orpheus, Spark-TTS, ChatTTS, OpenVoice, MeloTTS, CSM, Kitten TTS, etc.)
  d'une exécution du conteneur à l'autre, ils ne sont donc pas réinstallés à chaque fois. Pour les réinitialiser : `docker volume rm e2v_venvs`

<a id="tools"></a>
## Outils
Outils autonomes, exécutés avec le Python propre à e2v (`python_env`, créé au premier lancement d'e2v).

<a id="preload-models"></a>
### Précharger les modèles pour les installations hors ligne : `tools/preload_models.py`
Télécharge tous les modèles utilisés par e2v (moteurs TTS et leurs fine-tunes, conversion de voix, stanza, pyannote, demucs,
isolateur de voix, interludes musicaux, le LLM, le modèle d'image et les modèles vidéo du storyboard, paquets argos-translate, données tesseract, jieba et les voix) dans un seul dossier organisé
exactement comme `./models`, par exemple sur une clé USB. Sur la machine hors ligne, copiez ce dossier dans `./models` d'e2v
et le dossier `voices` écrit à côté dans `./voices` d'e2v.
Chaque tâche terminée est enregistrée dans `<models_dir>/.e2a_downloads.json` : une nouvelle exécution saute ce qui est fait et relance
ce qui a été interrompu (ctrl-c, plantage, clé débranchée) après avoir supprimé ses fichiers partiels.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/preload_models.py /media/user/KEY/models --languages eng,fra
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\preload_models.py E:\models --languages eng,fra
     ```
   - `--dry_run` liste les tâches et leur état (terminée, interrompue, en attente) sans rien télécharger.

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
### Traduire des ebooks hors d'e2v : `tools/translate_ebook.sh` / `tools/translate_ebook.cmd`
Traduit des fichiers EPUB/AZW3, un dossier entier (`-r` pour ses sous-dossiers) ou une liste de chemins (`@list.txt`)
en ebooks traduits, hors ligne, avec le plugin calibre Argos Translate fourni dans
`tools/translate_ebook/argostranslate-calibre-plugin.zip`. Indépendant de la conversion en livre audio : il n'écrit que des ebooks.
Il nécessite calibre (déjà requis par e2v) et utilise le `python_env` et les paquets argos-translate d'e2v :
une paire de langues déjà utilisée par e2v n'est pas retéléchargée, une paire manquante est téléchargée à la première utilisation.
Le plugin est installé à la première utilisation dans le profil calibre propre à e2v (`./run`), votre calibre reste intact.
`--to fra,ara,spa` traduit en plusieurs langues à la fois, un ebook par langue, et `--to all` dans toutes les
langues atteintes depuis la source (`--from`, sinon la langue de chaque livre ; seulement les paires installées avec `--no_download`).
`--list --from eng` liste les langues vers lesquelles l'anglais traduit (installées, téléchargeables, ou via l'anglais pour
une autre source).
Les autres formats lus par `ebook-convert` de calibre (PDF, DOCX, MOBI, TXT, ...) sont convertis une seule fois en EPUB, avant la
première langue, puis traduits en EPUB : `--from` est nécessaire quand ils n'indiquent aucune langue, comme souvent les PDF et TXT.
Sans `-o` ni `--output_dir`, chaque traduction est enregistrée à côté de son livre sous `<name>.<lang>.<ext>`,
et un livre dont la traduction existe déjà est ignoré (`--overwrite` pour le traduire à nouveau).
Les lanceurs du dossier `tools/` exécutent `tools/translate_ebook/translate_ebook.py` avec `python_env`, rien à activer,
depuis n'importe quel dossier (les chemins relatifs partent de l'endroit où il est lancé) :
   - **Linux/MacOS**
     ```bash
     ./tools/translate_ebook.sh /path/to/books -r --to fra,spa --output_dir /path/to/books_translated
     ```
   - **Windows**
     ```bash
     tools\translate_ebook.cmd C:\books -r --to fra,spa --output_dir C:\books_translated
     ```
   - Ou directement avec le Python de `python_env` : `./python_env/bin/python tools/translate_ebook/translate_ebook.py ...`
     (Windows : `python_env\Scripts\python.exe tools\translate_ebook\translate_ebook.py ...`). Lancé avec un autre Python,
     le script se relance lui-même avec celui de `python_env`.
   - **Docker** : exécutez-le dans le conteneur e2v, par ex. `docker exec -it <container> python3 tools/translate_ebook/translate_ebook.py ...`
     avec les chemins vus depuis le conteneur.
   - **Vitesse** : argostranslate utilise ses propres réglages par défaut (CTranslate2 choisit les threads et le type de calcul le plus rapide,
     int8 sur CPU), et non le thread unique en float32 d'e2v. Définissez `ARGOS_INTRA_THREADS` ou `ARGOS_COMPUTE_TYPE` pour les remplacer.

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
### Résumer un e-book à partir d'e2v : `tools/summarize_ebook/summarize_ebook.py`
Rédige un court e-book à partir d'un long : ce qui se passe dans l'ensemble du livre, puis dans chacun de ses chapitres, en quelques phrases.
Donnez ce court e-book à e2v pour l'écouter ou pour en faire un court métrage avec le [storyboard](#storyboard).
Il lit tous les formats lus par e2v, et le LLM est celui du storyboard : téléchargé lors de la première utilisation, sur cette machine ou sur votre propre serveur avec `--llm_url`.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/summarize_ebook/summarize_ebook.py '/path/to/book.epub'
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\summarize_ebook\summarize_ebook.py "C:\path\to\book.epub"
     ```
   - Le résumé est `<ebook name>.summary.epub`, à côté de l'e-book. `-o` donne un autre nom, `.txt` pour un texte brut.
   - `--sentences` correspond à la longueur : 6 phrases au maximum pour chaque chapitre par défaut, jusqu'à 30.
   - `--to fra` le raconte dans une autre langue que celle de l'e-book. Les titres des chapitres restent tels quels.
   - `--language` est nécessaire pour un PDF, un TXT, un DOCX... qui n'indique pas sa langue.
   - `--list_chapters` imprime les chapitres, `--chapters 3-14` ne prend que ceux-ci : sans la préface ni l'index.
   - Les chapitres de moins de 600 lettres, la page de titre ou la dédicace, ainsi que la licence du projet Gutenberg, sont omis.
   - Interrompue, la même commande reprend là où elle s’est arrêtée.
   - **Vitesse** : sur 4 cœurs de processeur avec le plus petit LLM, un roman de 26 000 mots (12 chapitres) a pris 20 minutes. Un GPU est beaucoup plus rapide, et un LLM plus grand fait moins d'erreurs : le plus petit confond parfois qui fait quoi.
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
### Vérifiez qu'un livre audio ne contient pas d'hallucinations : `tools/check_audiobook_hallucinations.py`
Répertorie les phrases d'un livre audio e2v terminé qui ne prononcent pas leur texte : charabia, un mot ou une expression prononcés deux fois
ou sautée, murmure avant ou après le texte, une phrase bien trop longue ou trop courte pour son texte (XTTS et les autres
les moteurs autorégressifs le font de temps en temps). Rapport uniquement : le livre audio n'est pas modifié, c'est vous qui décidez ce qu'il faut refaire.
Il lit le `.vtt` e2v écrit à côté de chaque livre audio (un repère par phrase), transcrit chaque phrase avec
`facebook/mms-1b-all` (1 162 langues, environ 4 Go, téléchargé dans `./models/tts` lors de la première utilisation) et compare les
lettres des deux textes, romanisées, de sorte que n'importe quelle écriture fonctionne. Les limites proviennent du livre lui-même (les médianes de toutes ses
phrases), des noms ou un texte difficile les font apparaître dans l'ensemble du livre, tandis qu'une hallucination se distingue.
Les phrases de moins de 10 lettres et celles qui contiennent encore des chiffres ne font l’objet que d’un contrôle de la longueur, tout comme les langues que MMS ne connaît pas.
Un mot manquant de 5 lettres ou plus est détecté (les 19 phrases XTTS lues avec un mot manquant), une fois sur une courte période
de l'audio environnant confirme qu'il n'est pas là : le système de reconnaissance omet un mot au début ou à la fin d'une longue phrase
qu'il entend de lui-même. Un mot manquant de 3 ou 4 lettres n'est généralement pas un problème : le système de reconnaissance vocale omet également les mots courts dans les enregistrements audio de bonne qualité.
Chaque phrase signalée est imprimée dès qu'elle est trouvée, puis toutes sont à nouveau répertoriées dans un tableau à la fin, par bloc et
numéros de phrases tels qu'e2v les numérote (à partir de 0). Chaque phrase avec son problème, son texte, ce qui a été entendu à la place et
ses mesures sont enregistrées dans `<audiobook>.hallucinations.json`. Pendant son exécution, une phrase est évaluée par rapport aux phrases précédentes
Le tableau sur l'ensemble du livre : une phrase imprimée plus tôt peut être effacée à la fin, comme l'indique la ligne sous le tableau. Les numéros proviennent du `.vtt` (e2v nomme chaque repère `block <n> sentence <n>`) ; dans un livre audio réalisé précédemment,
Les blocs sont comptés à partir de ses chapitres, après un bloc omis lors de la conversion.
   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/check_audiobook_hallucinations.py audiobooks/cli/book.m4b
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\check_audiobook_hallucinations.py audiobooks\cli\book.m4b
     ```
   - Un dossier vérifie tous les livres audio qu'il contient qui ont leur `.vtt` (toutes les parties d'un livre audio divisé).
   - `--language` est nécessaire pour un livre traduit : sa balise de langue conserve la langue du livre électronique.
   - **Appareil** : `--device` prend les noms d’e2v, `cpu`, `cuda`, `rocm`, `xpu`, `mps` ou `jetson` (demi-précision sur
     les GPU mais MPS). Par défaut, il s’agit de celui pour lequel e2v a été installé, et du processeur lorsque celui-ci ne peut pas être utilisé.
   - **Vitesse** : 7,6 minutes d'audio ont pris entre 2,3 et 5,4 minutes sur 4 cœurs de processeur ; un GPU est la solution pour un livre entier.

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
### Transformer un chapitre du storyboard en vidéo : `tools/chapter2video/chapter2video.py` (prototype)
Fait le film d'un chapitre du [storyboard](#storyboard) sans convertir tout l'ebook, pour y essayer des voix et des images : une voix par personnage, une image par plan avec un zoom ou un panoramique lent, des sous-titres désactivables.
Il lit `<ebook name>.story.json`, corrigé ou non : qui parle, les plans et ce qu'ils montrent viennent de là.
Les modèles et les paquets sont téléchargés à la première utilisation.
   1. Chaque personnage qui parle a la voix choisie pour lui dans le storyboard (`--story_step voices` ou l'interface), sinon il se voit attribuer l'une des `voices/` de son âge et de son sexe. Pour les mots qu'il prononce, seul « dit Anna » reste dans la voix du narrateur. e2v lit le chapitre avec le moteur de `--tts_engine` (testé uniquement avec XTTS), les options que cet outil ne connaît pas (`--speed`, `--temperature`...) lui sont données.
   2. Les plans comportent les images du storyboard (`--story_step images` ou de l'interface). Les plans manquants sont dessinés de la même manière, à côté du storyboard, avec le LLM (`--llm_model`, `--llm_url`) et le modèle d'image (`--image_model`) d'e2v.
   3. Il est monté comme le film d'un ebook entier, chaque image changeant quand son plan commence.

   - **Linux/MacOS**
     ```bash
     ./python_env/bin/python tools/chapter2video/chapter2video.py '/path/to/book.story.json' --chapter 3
     ```
   - **Windows**
     ```bash
     python_env\Scripts\python.exe tools\chapter2video\chapter2video.py "C:\path\to\book.story.json" --chapter 3
     ```
   - D'un seul coup : si on lui donne un ebook au lieu du storyboard, il fait d'abord écrire le storyboard à e2v (tout l'ebook est lu).
   - Pour corriger qui parle, un plan ou une apparence, modifiez le storyboard dans l'interface web ou à la main, y compris ce que lit le modèle d'image (`"picture"`).
     Les voix sont dans `voices.json`, dans le dossier de travail (`audiobooks/videobooks/<ebook>_chapter<number>/`).
     `--prepare` écrit les deux et s'arrête. Relancez la même commande et seul ce qui suit une correction est refait.
   - Une image corrigée est redessinée seule. Une voix, une personne qui parle ou une phrase corrigée fait redire tout le chapitre.
   - Une voix ou un texte anglais que vous avez corrigé reste jusqu'à ce que la fiche ou le plan dont il vient change dans le storyboard.
   - Un personnage avec `"keep": false` n'est pas dessiné et ne reçoit pas de voix. Quelqu'un que le storyboard ne nomme pas (`?`) est lu par le narrateur.
   - Les plans de moins de `--min_shot` secondes partagent l'image de leurs voisins dans la scène.
   - **Vitesse** : sur 4 cœurs de CPU, un chapitre de 110 mots (une vidéo de 1 minute) a pris 8 minutes pour le storyboard, 2 à 3 pour les textes anglais, 5 pour les voix (XTTS) et 20 à 30 secondes par image avec `dreamshaper-lcm` ; `flux2-klein` demande 1,5 à 4 minutes pour chacune.
     Un GPU est ce qu'il faut pour un vrai chapitre.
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
## Voix clonées
Vous pouvez télécharger n'importe quel audio vocal dans n'importe lequel des formats audio pris en charge, la durée idéale est d'environ 1 à 5 min.
Peu importe si l'enregistrement a un fond bruyant ou de la musique qui y joue — E2V nettoiera la voix pour vous.
L’arrière-plan est supprimé par demucs (htdemucs) par défaut, ou par le [Inworld Voice Isolator](https://huggingface.co/inworld/voice-isolator)
sur audio.cpp avec `default_voice_separation_engine = 'voice_isolator'` dans `lib/conf.py` (demucs prend le relais s’il ne peut pas s’exécuter).

La liste des voix clonées intégrée est principalement en anglais. Si vous avez besoin de voix dans d'autres langues pour être officiellement
ajouté à la liste, veuillez nous contacter et nous les ajouterons après vérification.

<a id="fine-tuned-tts-models"></a>
## Modèles TTS affinés
<a id="fine-tune-your-own-tts-model"></a>
#### Affinez votre propre modèle TTS

[Universal_TTS_Finetune](https://github.com/DrewThomasson/Universal_TTS_Finetune)

#### Données d'entraînement au débruitage

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Spaces-yellow?style=flat&logo=huggingface)](https://huggingface.co/spaces/drewThomasson/DeepFilterNet2_no_limit) [![GitHub Repo](https://img.shields.io/badge/DeepFilterNet-181717?logo=github)](https://github.com/Rikorose/DeepFilterNet)


<a id="fine-tuned-tts-collection"></a>
### Collection TTS affinée

[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Models-yellow?style=flat&logo=huggingface)](https://huggingface.co/drewThomasson/fineTunedTTSModels/tree/main)

Pour un modèle personnalisé XTTSv2, un clip audio de référence de la référence vocale est obligatoire :

## Votre propre personnalisation Ebook2Videobook
Vous êtes libre de modifier libs/conf.py pour ajouter ou supprimer les paramètres que vous souhaitez. Si vous prévoyez de le faire, faites simplement
une copie du fichier conf.py original, donc à chaque mise à jour de ebook2videobook, vous sauvegarderez votre fichier conf.py modifié et mettrez
revenir à l'original. Vous devez planifier le même processus pour models.py. Si vous souhaitez créer votre propre modèle personnalisé
en tant que modèle officiel ebook2videobook affiné, veuillez nous contacter et nous l'ajouterons à la liste des préréglages.

<a id="reverting-to-older-versions"></a>
## Revenir à une version antérieure
Les versions publiées sont disponibles -> [here](https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases)
```bash
git checkout tags/VERSION_NUM # Locally/Compose -> Example: git checkout tags/v25.7.7
```

<a id="common-issues"></a>
## Questions courantes :
- Mon GPU NVIDIA/ROCm/XPU/MPS n'est pas détecté ? ? -> [GPU ISSUES Wiki Page](https://github.com/DrewThomasson/ebook2audiobook/wiki/GPU-ISSUES)
-  Le processeur est lent (mieux sur le processeur smp du serveur) tandis que le GPU peut avoir une conversion presque en temps réel.
   [Discussion about this](https://github.com/DrewThomasson/ebook2audiobook/discussions/19#discussioncomment-10879846)
   (Il n'y a pas de clonage de voix à zéro, et il s'agit de voix de qualité Siri, mais c'est beaucoup plus rapide sur le processeur).
- "J'ai des problèmes de dépendances" - Utilisez simplement Docker, il est entièrement autonome et dispose d'un mode headless,
   ajoutez le paramètre `--help` à la fin de la commande docker run pour plus d'informations.
- « Je reçois un problème audio tronqué ! « - S'IL VOUS PLAÎT FAIRE UN PROBLÈME À CE SUJET,
   nous ne parlons pas toutes les langues et avons besoin des conseils des utilisateurs pour affiner la logique de fractionnement des phrases.😊
- « Le chemin de ce dossier ebook2videobook est trop long », ou piper s'arrête avec `Error processing file '.../phontab'` ?
   Piper lit ses données espeak-ng à partir de `python_env/lib/python3.x/site-packages/piper/espeak-ng-data`<br>
   (`python_env\Lib\site-packages\piper\espeak-ng-data` sous Windows) et ne peut pas l'ouvrir au-delà de 159 octets (229 octets sous Windows),<br>
   Le chemin d’accès au dossier lui-même doit donc comporter 98 caractères au maximum sous Linux/MacOS, et 179 caractères sous Windows (un caractère non ASCII compte pour 2 à 4 caractères).<br>
   Les scripts de lancement le vérifient à chaque démarrage, avant d’installer quoi que ce soit, et s’arrêtent dans un dossier plus long, également installé.<br>
   Déplacez le dossier vers un chemin plus court ; son `python_env` et ses modèles seront déplacés avec lui (pip/pipx/Nix : définissez ensuite `E2V_HOME` sur son nouveau chemin).

## Feuille de route
- Toutes les fonctionnalités ouvertes aux contributions publiques ⭐
- Toute aide de personnes parlant l'une des langues prises en charge pour nous aider à améliorer les modèles ⭐
- [x] Prévisualisez les blocs/chapitres avant de commencer la conversion
- [x] Modifier par phrase convertie pour le changement de texte chirurgical
- [x] Générer des intros de musique, des intermèdes et des fins ; éditer les intermèdes et les fins
- [x] Intégration de balises SML pour la voix, la pause, la pause et d'autres modifications
- [x] -h -help informations sur les paramètres dans différentes langues
- [x] Numérisation OCR pour PDF / JPG / BMP / PNG / TIFF
- [x] Dossier des blocs-notes [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/5#issuecomment-2408773254)
- [x] Faire en sorte que le fractionnement du texte chinois ne divise pas les mots et améliore la synchronisation des pauses [Talked about here](https://github.com/DrewThomasson/ebook2audiobookXTTS/issues/18#issuecomment-2401154894)
- [x] Dockerfile
- [x] Docker Compose
- [x] Podman compose
- [x] Carnet Kaggle
- [x] Bloc-notes Google Colab
- [x] Intégration Audiobookshelf
- [x] Option Traduction de livre électronique
- [x] Choix du format de sortie
- [x] Conversion multiprocesseur
- [x] Conversion par lots du dossier ebook
- [x] Détection des dispositifs
- [x] Dénoisez tout son de référence d'arrière-plan pour le téléchargement de clonage vocal
- [x] Téléchargement personnalisé du modèle affiné

#### Demandes utilisateur
- [ ] Ajouter un modèle de langue portugaise européenne pour xttsv2, fairseq, vits, piper au moins (aide bienvenue)
- [ ] Ajouter un modèle en langue sindhi pour xttsv2, fairseq, vits, piper au moins (aide bienvenue)

#### Moteurs TTS
- [x] DramaBox (https://github.com/dramabox-ai/dramabox)[cite: 1]
- [x] Audio FireRed/ FireRedTTS3 (https://github.com/FireRedTeam/FireRedTTS)[cite: 1]
- [x] Voix de poisson/Audio de poisson (https://github.com/fishaudio/fish-speech)[cite: 1]
- [x] Synthèse vocale audio Higgs (https://github.com/higgs-audio/higgs-audio)[cite: 1]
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
- [x] Synthèse vocale Kale (https://huggingface.co/KaleComputer/kale-tts-1-tiny)
- [x] GigaEdge TTS (https://huggingface.co/ai-sage/GigaEdge-Models)
- [x] Libra-TTS (https://huggingface.co/Ekam/Libra-TTS)
- [x] Reverb-TTS (https://huggingface.co/software-mansion/Reverb-TTS), poids CC BY-NC 4.0 (usage non commercial uniquement)
- [x] Chotu-TTS (https://huggingface.co/KingNish/Chotu-TTS-v0.3)
- [x] LongCat-AudioDiT2 (https://github.com/meituan-longcat/LongCat-AudioDiT2)
- [x] Irodori TTS v5 (https://huggingface.co/Aratako/Irodori-TTS-v5-Small)
- [x] Voxtral TTS (https://github.com/voxtral/voxtral-tts)[cite: 1]
- [x] Bavard (https://github.com/resemble-ai/chatterbox)[cite: 1]
- [x] CosyVoice/CosyVoice3 (https://github.com/FunAudioLLM/CosyVoice)[cite: 1]
- [x] Indice-tts / Indice TTS2 (https://github.com/index-tts/index-tts)[cite: 1]
- [x] XTTSv2 (https://github.com/coqui-ai/XTTS)[cite: 1]
- [x] Breeze TTS (https://github.com/FreedomIntelligence/Breeze-TTS)[cite: 1]
- [x] Confucius4 TTS (https://github.com/confucius-tts/confucius4)[cite: 1]
- [x] Points TTS (https://github.com/dot-audio/dots-tts)[cite: 1]
- [x] GPT-SoVITS (https://github.com/RVC-Boss/GPT-SoVITS)[cite: 1]
- [x] Kokoro-TTS (https://github.com/hexgrad/kokoro)[cite: 1]
- [x] KugelAudio (https://github.com/kugel-audio/kugelaudio)[cite: 1]
- [x] Magpie TTS (https://github.com/magpie-tts/magpie-tts)[cite: 1]
- [x] MioTTS (https://github.com/mio-tts/miotts)[cite: 1]
- [x] Moss TTS Local/Nano (https://github.com/OpenBMB/MossTTS)[cite: 1]
- [x] NewTTS / NeuTTS (https://github.com/neuphonic/neutts)[cite: 1]
- [x] Synthèse vocale de poche (https://github.com/pocket-tts/pocket-tts)[cite: 1]
- [x] Phonon de Gradium (https://github.com/gradium-ai/xn-ptts)[cite: 1]
- [x] Supertonique (https://github.com/supertone-inc/supertonic)[cite: 1]
- [x] Irodori TTS (https://github.com/irodori-tts/irodori-tts)[cite: 1]
- [x] Piper (https://github.com/rhasspy/piper)[cite: 1]
- [x] VITS (https://github.com/jaywalnut330/vits)[cite: 1]
- [x] Fairseq (https://github.com/facebookresearch/fairseq)[cite: 1]
- [x] GlowTTS (https://github.com/jaywalnut330/glow-tts)[cite: 1]
- [x] Tacotron2 (https://github.com/NVIDIA/Tacotron2)[cite: 1]
- [x] Tortue (https://github.com/neonbjb/tortoise-tts)[cite: 1]
- [x] Zones2 (https://github.com/Zyphra/zonos2.cpp)[cite: 1]
- [x] Zones3 (https://github.com/Zyphra/ZONOS3-Mini)[cite: 1]
- [x] Écorce (https://github.com/suno-ai/bark)[cite: 1]
- [x] VotreTTS (https://github.com/Edresson/YourTTS)[cite: 1]
- [x] Orpheus-TTS (https://github.com/canopyai/Orpheus-TTS)
- [x] OpenVoice (https://github.com/myshell-ai/OpenVoice)
- [x] ChatTTS (https://github.com/2noise/ChatTTS)
- [x] Spark-TTS (https://github.com/sparkaudio/spark-tts)
- [x] MeloTTS (https://github.com/myshell-ai/MeloTTS)
- [x] Kitten TTS (KittenTTS 2) / Kitten TTS2 (KittenTTS Mini sur audio.cpp) (https://github.com/KittenML/KittenTTS)
- [x] Gestion de la réussite des clients 0 https://github.com/SesameAILabs/csm)

#### Traduction du fichier Readme
- [x] Arabe (ara)
- [x] Chinois (zho)
- [x] FRANCAIS (FR)
- [x] Espagnol (spa)
- [x] Français (FRA)
- [x] Allemand (deu)
- [x] Italien (ita)
- [x] Portugais (por)
- [x] Polonais (POL)
- [x] Turc (tur)
- [x] Russe (rus)
- [x] Néerlandais (nld)
- [x] Tchèque (ces)
- [x] Japonais (JPN)
- [x] Hindi (hin)
- [x] Bengali (ben)
- [x] Hongrois - HUN
- [x] Coréen (kor)
- [x] Vietnamien (vie)
- [x] Suédois (swe)
- [x] Persan (fas)
- [x] Yoruba (yor)
- [x] Swahili (swa)
- [x] Indonésien (ind)
- [x] Slovaque (slovaque)
- [x] Croate (hrv)

#### OS compatibles
- [x] 🪟 Windows x86
- [ ] 🪟 ARM Windows (non pris en charge)
- [x] 🍎 Mac Intel x86
- [x] 🍎 Mac à puce Apple
- [x] 🐧 Linux x86
- [x] 🐧 ARM Linux

**********

<a id="contributing"></a>
## Contribuer
Avant d'ouvrir un ticket ou une demande d'extraction, lisez [CONTRIBUTING.md](https://github.com/ROBERT-MCDOWELL/ebook2videobook/blob/main/CONTRIBUTING.md) : Règles de normalisation du code Python,
flux de travail de demande de branchement et de tirage, légendes de l'interface graphique et traductions README, ajout d'un moteur TTS, test.

## Don de matériel pour les tests bêta recherchés
Nous acceptons tout type de matériel pour tester notre développement comme :
- Nvidia soutenant cuda >= 11,8
- Cartes intel XPU
- Cartes ROCm AMD prenant en charge ROCm >=5,7
- Ordinateur portable HP Fury G10/G11 ou Dell 7780 I7 ou I9

## Crédits
- [Coqui-tts](https://github.com/idiap/coqui-ai-TTS) - Une boîte à outils d'apprentissage en profondeur pour la synthèse vocale, testée au combat dans la recherche et la production.
- [Piper-tts](https://github.com/OHF-Voice/piper1-gpl) -- Moteur de synthèse vocale neuronal rapide et local.
- [Zonos2.cpp](https://github.com/Zyphra/zonos2.cpp) -- code d'inférence ggml pour Zonos2.
- [Zonos3.cpp](https://github.com/Zyphra/ZONOS3-Mini/tree/main/servers/ggml) -- Code d’inférence ggml pour Zonos3-Mini.
- [Audio.cpp](https://github.com/0xShug0/audio.cpp) - Un moteur d'inférence C++ pur tout-en-un pour les modèles audio, alimenté par ggml.
- [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) -- Le modèle musical de Google Magenta, utilisé pour les interludes à côté de MusicGen (poids CC BY 4.0).

<a id="special-thanks"></a>
## Remerciements particuliers
Pour tous les contributeurs financiers et de code, chaque contribution et suggestion contribue à améliorer la qualité d'E2V.