<div align="center">

# Extended Subtitle Helper (ESH) for mpv

**ESH** is a subtitle translation plugin for [mpv](https://mpv.io) on **Windows, Linux and macOS**. Use it to learn languages while watching movies, TV shows and anime.

Hover over a word to see its translation, or turn on dual subtitles to read the original and translation together. Search the subtitle browser for a line, replay it and create an Anki flashcard with audio and a screenshot. ESH supports online translation services, AI-powered translation and local language models.

**English** · [العربية](docs/readme/README.ar.md) · [Беларуская](docs/readme/README.be.md) · [Български](docs/readme/README.bg.md) · [বাংলা](docs/readme/README.bn.md) · [Čeština](docs/readme/README.cs.md) · [Dansk](docs/readme/README.da.md) · [Deutsch](docs/readme/README.de.md) · [Ελληνικά](docs/readme/README.el.md) · [Español](docs/readme/README.es.md) · [Eesti](docs/readme/README.et.md) · [فارسی](docs/readme/README.fa.md) · [Suomi](docs/readme/README.fi.md) · [Filipino](docs/readme/README.fil.md) · [Français](docs/readme/README.fr.md) · [हिन्दी](docs/readme/README.hi.md) · [Hrvatski](docs/readme/README.hr.md) · [Magyar](docs/readme/README.hu.md) · [Հայերեն](docs/readme/README.hy.md) · [Bahasa Indonesia](docs/readme/README.id.md) · [Italiano](docs/readme/README.it.md) · [日本語](docs/readme/README.ja.md) · [ქართული](docs/readme/README.ka.md) · [Қазақша](docs/readme/README.kk.md) · [한국어](docs/readme/README.ko.md) · [Lietuvių](docs/readme/README.lt.md) · [Latviešu](docs/readme/README.lv.md) · [Bahasa Melayu](docs/readme/README.ms.md) · [Norsk bokmål](docs/readme/README.nb.md) · [Nederlands](docs/readme/README.nl.md) · [Polski](docs/readme/README.pl.md) · [Português (Brasil)](docs/readme/README.pt.md) · [Português (Portugal)](docs/readme/README.pt-pt.md) · [Română](docs/readme/README.ro.md) · [Русский](docs/readme/README.ru.md) · [Slovenčina](docs/readme/README.sk.md) · [Slovenščina](docs/readme/README.sl.md) · [Српски](docs/readme/README.sr.md) · [Svenska](docs/readme/README.sv.md) · [தமிழ்](docs/readme/README.ta.md) · [ไทย](docs/readme/README.th.md) · [Türkçe](docs/readme/README.tr.md) · [Українська](docs/readme/README.uk.md) · [اردو](docs/readme/README.ur.md) · [Oʻzbekcha](docs/readme/README.uz.md) · [Tiếng Việt](docs/readme/README.vi.md) · [简体中文](docs/readme/README.zh.md) · [繁體中文](docs/readme/README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="assets/screenshots/hover.png" alt="Hover translation in mpv" width="720">

</div>

---

## ✨ Features

| | |
|---|---|
| 🖱️ **Hover translation** | Rest the pointer on a word and a popup shows its translation. The video can pause while you read. |
| 📖 **Detailed mode** | An optional richer popup: phonetics, dictionary entries, definitions, examples. Read the word aloud. |
| 💾 **Saving words** | One click adds a word, its translations and its subtitle line to a TSV list, and, if you like, a card with audio and a screenshot to Anki. |
| 🔤 **Click-a-Word** | Click a word to open it in a translator or dictionary (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge and more). |
| ✂️ **Word selection** | Hold Ctrl and drag over several words to translate a phrase live, then let go to open it in a browser. |
| 🌐 **Search in browser** | One key sends the current subtitle to a translation website and pauses the video while you read. |
| 🔁 **Auto-translation** | Every subtitle is translated as it plays and shown next to the original. |
| 🤖 **AI translation** | Use ChatGPT, Claude, Gemini, DeepSeek and others, or a model on your own computer (Ollama, LM Studio). |
| 🎞️ **Subtitle slide** | Subtitles rise when the playback bar appears and sink when it hides. Works with uosc, mpv's own OSC, ModernZ and more. |
| 🗂️ **Subtitle browser** | A separate window listing every line of a track: it follows playback, searches, seeks on double-click, and shows a second language side by side. |
| 🎨 **Settings menu** | Everything is configured inside the player: several menu themes, 30+ color themes, and 49 interface languages. |

Hover and Auto-translation work inside the player and need no account: the default service (MyMemory) is free and needs no key.

## 📸 Screenshots

| | |
|---|---|
| ![Detailed mode](assets/screenshots/detailed-mode.png)<br>**Detailed mode** | ![Word selection](assets/screenshots/word-selection.png)<br>**Word selection** |
| ![Auto-translation](assets/screenshots/auto-translation.png)<br>**Auto-translation** | ![Subtitle slide](assets/screenshots/subtitle-slide.png)<br>**Subtitle slide** |
| ![Subtitle browser](assets/screenshots/subtitle-browser.png)<br>**Subtitle browser** | ![Settings menu](assets/screenshots/settings-menu.png)<br>**Settings menu** |
| ![Settings submenu](assets/screenshots/settings-menu-hover.png)<br>**Every option in the player** | ![Welcome window](assets/screenshots/welcome-window.png)<br>**Welcome window** |

## 🚀 Install

Install **mpv 0.41 or newer**, then use the installer from the [Releases](../../releases) page:

| System | Download | Run |
|---|---|---|
| Windows | `install-windows.zip` | double-click the `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

On Linux and macOS, you can also download and run the installer in a single terminal command:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

The installer finds your mpv config folder (on Windows also a portable mpv, and it asks when there are several), downloads the newest ESH and installs it. **Run it again any time to update**; the installer brings esh.conf up to date while keeping your existing setting values. It offers a backup before rebuilding the file, since custom comments and obsolete settings are removed. It speaks your system's language (all the languages of the menu), and tells you which optional programs are missing and how to install them. You can also update from the player: **Alt+m, Update**. Add `--check` (Windows: `-Check`) to the installer to only look for updates. More in [Installation](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation).

<details>
<summary><b>Install by hand</b></summary>

<br>

Copy the `scripts` and `script-opts` folders from this repository into your mpv config folder:

| System | Config folder |
|---|---|
| Windows | `%APPDATA%\mpv\` (or `portable_config` next to `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

The `scripts/esh/` folder and `script-opts/esh.conf` must keep these names.

</details>

ESH calls `curl` to reach translation services (built into Windows 10/11 and macOS; on Linux install it with your package manager).

<details>
<summary><b>Optional extras</b></summary>

<br>

| For | You need |
|---|---|
| Subtitle browser window | Python 3 and `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Fonts embedded in the video, joining split sentences, non-Matroska tracks in the Subtitle browser | `ffmpeg` and `ffprobe` |
| Reading a word aloud | `mpv` or `ffplay` on your `PATH` |

Full details for every system are in [Installation](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation).

</details>

## ⚡ Quick start

1. Start mpv. A small **welcome window** asks for your **source language** (the subtitles' language, or `auto`) and your **target language**, then you press **Done**.
2. Play a video with subtitles and rest the pointer on a word.
3. Press `Alt+m` any time to open the settings menu.

### Default keys

| Action | Key |
|---|---|
| Open the subtitle in a website | `c` |
| Auto-translation on / off | `Alt+t` |
| Hover translation on / off | `Alt+h` |
| Detailed mode on / off | `Alt+d` |
| Settings menu | `Alt+m` |
| Subtitle browser | `Alt+b` |
| Copy the subtitle | `Ctrl+Alt+c` |
| Copy the translation | `Ctrl+Shift+c` |
| Open a word in a website | left click on the word |
| Translate and open a phrase | `Ctrl` + drag over the words |
| Save the word | middle click on the word |
| Detailed mode: read aloud | right click on the word |

Every key can be changed or turned off in the menu under **Keybindings**.

## 🔒 Privacy

Subtitle text and hovered words are sent to the translation service you choose (or stay on your computer with a local AI model). API keys are stored in `esh.conf` as plain text, so do not share that file. Details: [Privacy and security](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security).

## 📚 Documentation

Visit the [ESH Wiki](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki) for the [settings reference](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference), [translation services and AI setup](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services), and [troubleshooting](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting).

## 🤖 AI disclosure

This project was **written entirely by AI**, with **Claude** handling development and **ChatGPT** used for corrections and refinement. It was **tested by humans**. Expect the occasional rough edge, and please open an issue if you find one.

## 🙏 Credits

- [**interSubs**](https://github.com/oltodosel/interSubs) by oltodosel: the inspiration for Detailed mode (the scrollable multi-dictionary popup, pronunciation, offline dictionaries and saved words).
- [**Anki**](https://apps.ankiweb.net/) and [**AnkiConnect**](https://github.com/FooSoft/anki-connect): flashcards, and the add-on ESH sends saved words through.
- [**PotPlayer**](https://potplayer.tv/): the inspiration for the Subtitle slide and the Subtitle browser.
- [**uosc**](https://github.com/tomasklaen/uosc) by tomasklaen: the look and the sliding of the menus are modeled on it.
- [**rootBrz**](https://github.com/rootBrz) and [**mdawec**](https://github.com/mdawec): ideas, feedback and testing.

## 📄 License

ESH is free software, released under the [GNU General Public License v3.0](LICENSE).
