{
  lib,
  buildFHSEnv,
  fetchFromGitHub,
  makeDesktopItem,
  nix-update-script,
  python3Packages,
}:

let
  version = "26.12.24";

  src = fetchFromGitHub {
    owner = "ROBERT-MCDOWELL";
    repo = "ebook2videobook";
    tag = "v${version}";
    # no release tag yet: the hash of the first one goes here (flake.nix builds from its checkout, without it)
    hash = lib.fakeHash;
  };

  # The pip package of upstream: a bootstrap on the standard library only (tools/pip_bootstrap) shipping the app
  # files as data. Its ebook2videobook command copies them to ~/ebook2videobook (or $E2V_HOME) and runs the
  # launcher there, which installs python, torch for the detected GPU and the tts engines at first run.
  ebook2videobook-unwrapped = python3Packages.buildPythonApplication {
    pname = "ebook2videobook-unwrapped";
    inherit version src;
    pyproject = true;

    build-system = [ python3Packages.setuptools ];

    # the app files are copied out of the store and run by the launcher with its own python: shipped verbatim
    dontPatchShebangs = true;

    pythonImportsCheck = [ "ebook2videobook.bootstrap" ];

    meta = {
      description = "Bootstrap of ebook2videobook carrying its app files (unwrapped)";
      homepage = "https://github.com/ROBERT-MCDOWELL/ebook2videobook";
      license = lib.licenses.asl20;
      mainProgram = "ebook2videobook";
    };
  };

  desktopItem = makeDesktopItem {
    name = "ebook2videobook";
    desktopName = "ebook2videobook";
    comment = "Convert eBooks to audiobooks with chapters and metadata";
    exec = "ebook2videobook";
    icon = "ebook2videobook";
    terminal = true;
    categories = [
      "AudioVideo"
      "Audio"
      "Utility"
    ];
  };
in
buildFHSEnv {
  pname = "ebook2videobook";
  inherit version;

  targetPkgs =
    pkgs: with pkgs; [
      # HOST_PROGRAMS of the launcher: with all of them found it never calls a package manager
      calibre
      cargo
      cmake
      curl
      espeak-ng
      ffmpeg
      libxcb-cursor
      mediainfo
      nodejs
      pkg-config
      rustc
      sox
      # e2a downloads the traineddata of each language it reads to its own TESSDATA_PREFIX (models/tessdata)
      (tesseract.override { enableLanguages = [ "eng" ]; })
      uv

      # used by the launcher, the device probe and the python packages built from source
      gcc
      git
      gnumake
      netcat-openbsd
      pciutils
      procps
      wget
      xdg-user-dirs
      xdg-utils

      # shared libraries of the PyPI wheels, as in the Dockerfile
      fontconfig
      freetype
      glib
      libGL
      libsndfile
      libx11
      libxcb
      libxext
      libxkbcommon
      libxrender
      nss
      vulkan-loader
      zlib
    ];

  profile = ''
    # this package ships the menu entry: the launcher must not write its own, which would run it outside this env
    export E2V_NO_DESKTOP_ENTRY=1
  '';

  runScript = lib.getExe ebook2videobook-unwrapped;

  extraInstallCommands = ''
    install -Dm644 ${desktopItem}/share/applications/ebook2videobook.desktop -t $out/share/applications
    for size in 16 24 32 48 64 128 256; do
      install -Dm644 ${src}/tools/icons/linux/icon-$size.png \
        $out/share/icons/hicolor/''${size}x''${size}/apps/ebook2videobook.png
    done
    install -Dm644 ${src}/tools/icons/linux/appIcon.svg $out/share/icons/hicolor/scalable/apps/ebook2videobook.svg
  '';

  passthru = {
    inherit ebook2videobook-unwrapped;
    updateScript = nix-update-script { attrPath = "ebook2videobook.ebook2videobook-unwrapped"; };
  };

  meta = {
    description = "Convert eBooks to audiobooks with chapters and metadata";
    longDescription = ''
      Converts eBooks (epub, mobi, azw3, pdf, docx, txt and more) to audiobooks with chapters and metadata,
      with dozens of TTS engines, voice cloning and 1100+ languages, from a web GUI or the command line.

      Runs the upstream launcher in an FHS environment. Like upstream, it manages its own runtime in
      ~/ebook2videobook (or $E2V_HOME): on first run it installs python with uv, the PyTorch wheels
      matching the detected GPU (CUDA, ROCm, XPU, Vulkan or CPU) and the python packages, then downloads
      the TTS models on demand. These runtime components are not part of this package.

      Crash reports are on by default (anonymized, sent to the maintainers): DO_NOT_TRACK=1 turns them off.

      ebook2videobook --uninstall removes that folder.
    '';
    homepage = "https://github.com/ROBERT-MCDOWELL/ebook2videobook";
    changelog = "https://github.com/ROBERT-MCDOWELL/ebook2videobook/releases/tag/v${version}";
    license = lib.licenses.asl20;
    maintainers = with lib.maintainers; [ ];
    platforms = [
      "x86_64-linux"
      "aarch64-linux"
    ];
    mainProgram = "ebook2videobook";
  };
}
