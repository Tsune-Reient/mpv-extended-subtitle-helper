<div align="center">

# mpv க்கான Extended Subtitle Helper (ESH)

**ESH** என்பது **Windows, Linux மற்றும் macOS** இல் இயங்கும் [mpv](https://mpv.io) க்கான வசன மொழிபெயர்ப்புச் செருகுநிரல். திரைப்படங்கள், தொலைக்காட்சித் தொடர்கள், அனிமே ஆகியவற்றைப் பார்க்கும்போதே மொழிகளைக் கற்க உதவுகிறது.

சொல்லின் மீது சுட்டியை வைத்தால் அதன் மொழிபெயர்ப்பைக் காணலாம்; இருமொழி வசனங்களை இயக்கி மூல உரையையும் மொழிபெயர்ப்பையும் ஒன்றாகப் படிக்கலாம். வசன உலாவியில் வரியைத் தேடி மீண்டும் இயக்கலாம்; ஒலியும் திரைப்பிடிப்பும் கொண்ட Anki நினைவட்டைகளை உருவாக்கலாம். இணைய மொழிபெயர்ப்புச் சேவைகள், AI மொழிபெயர்ப்பு மற்றும் உங்கள் கணினியிலேயே இயங்கும் உள்ளூர் மொழி மாதிரிகளை ESH ஆதரிக்கிறது.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · **தமிழ்** · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="mpv இல் சுட்டும்போது மொழிபெயர்ப்பு" width="720">

</div>

---

## ✨ அம்சங்கள்

| | |
|---|---|
| 🖱️ **சுட்டும்போது மொழிபெயர்ப்பு** | சொல்லின் மீது சுட்டியை வைத்தால் தோன்றும் பெட்டியில் அதன் மொழிபெயர்ப்பு தெரியும். படிக்கும்போது காணொளியை இடைநிறுத்தலாம். |
| 📖 **விரிவான பயன்முறை** | ஒலிக்குறிப்புகள், அகராதிப் பதிவுகள், பொருள் விளக்கங்கள், எடுத்துக்காட்டுகள் கொண்ட விருப்பமான விரிவான பெட்டி. சொல்லை உரக்க வாசிக்கலாம். |
| 💾 **சொற்களைச் சேமித்தல்** | ஒரே சொடுக்கலில் சொல், அதன் மொழிபெயர்ப்புகள், வசன வரியை TSV பட்டியலில் சேர்க்கலாம்; விரும்பினால் ஒலியும் திரைப்பிடிப்பும் கொண்ட அட்டையை Anki இலும் சேர்க்கலாம். |
| 🔤 **சொல்-சொடுக்கல்** | சொல்லைச் சொடுக்கி மொழிபெயர்ப்பி அல்லது அகராதியில் திறக்கலாம் (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge மேலும் பல). |
| ✂️ **சொல் தேர்வு** | Ctrl ஐ அழுத்திப் பிடித்துப் பல சொற்கள் மீது இழுத்தால் சொற்றொடர் உடனே மொழிபெயர்க்கப்படும்; விடும்போது உலாவியில் திறக்கும். |
| 🌐 **உலாவியில் தேடு** | ஒரு விசை தற்போதைய வசனத்தை மொழிபெயர்ப்பு இணையதளத்துக்கு அனுப்பி படிக்கும்போது காணொளியை இடைநிறுத்தும். |
| 🔁 **தானியங்கு மொழிபெயர்ப்பு** | ஒவ்வொரு வசனமும் இயங்கும்போது மொழிபெயர்க்கப்பட்டு மூல உரைக்கு அருகில் காட்டப்படும். |
| 🤖 **AI மொழிபெயர்ப்பு** | ChatGPT, Claude, Gemini, DeepSeek போன்றவற்றையோ உங்கள் கணினியிலேயே இயங்கும் மாதிரியையோ (Ollama, LM Studio) பயன்படுத்தலாம். |
| 🎞️ **வசன நகர்வு** | இயக்கப் பட்டை தெரிந்தால் வசனங்கள் மேலெழும்; மறைந்தால் கீழிறங்கும். uosc, mpv இன் சொந்த OSC, ModernZ போன்றவற்றுடன் இயங்கும். |
| 🗂️ **வசன உலாவி** | தனிச் சாளரத்தில் ஒரு தடத்தின் ஒவ்வொரு வரியும் தெரியும்: இயக்கத்தைப் பின்தொடரும், தேடலாம், இரட்டைச் சொடுக்கலில் அந்த நேரத்துக்குச் செல்லலாம், இரண்டாம் மொழியையும் அருகில் காட்டலாம். |
| 🎨 **அமைப்புப் பட்டி** | எல்லாவற்றையும் இயக்கியிலேயே அமைக்கலாம்: பல பட்டித் தீம்கள், 30 க்கும் மேற்பட்ட வண்ணத் தீம்கள், 49 இடைமுக மொழிகள். |

சுட்டும்போது மொழிபெயர்ப்பும் தானியங்கு மொழிபெயர்ப்பும் இயக்கியிலேயே இயங்கும்; கணக்கு தேவையில்லை. இயல்புநிலைச் சேவை (MyMemory) இலவசம், API விசையும் தேவையில்லை.

## 📸 திரைப்பிடிப்புகள்

| | |
|---|---|
| ![விரிவான பயன்முறை](../../assets/screenshots/detailed-mode.png)<br>**விரிவான பயன்முறை** | ![சொல் தேர்வு](../../assets/screenshots/word-selection.png)<br>**சொல் தேர்வு** |
| ![தானியங்கு மொழிபெயர்ப்பு](../../assets/screenshots/auto-translation.png)<br>**தானியங்கு மொழிபெயர்ப்பு** | ![வசன நகர்வு](../../assets/screenshots/subtitle-slide.png)<br>**வசன நகர்வு** |
| ![வசன உலாவி](../../assets/screenshots/subtitle-browser.png)<br>**வசன உலாவி** | ![அமைப்புப் பட்டி](../../assets/screenshots/settings-menu.png)<br>**அமைப்புப் பட்டி** |
| ![அமைப்புத் துணைப் பட்டி](../../assets/screenshots/settings-menu-hover.png)<br>**அனைத்து விருப்பங்களும் இயக்கியில்** | ![வரவேற்புச் சாளரம்](../../assets/screenshots/welcome-window.png)<br>**வரவேற்புச் சாளரம்** |

## 🚀 நிறுவல்

**mpv 0.41 அல்லது புதிய பதிப்பை** நிறுவி, [வெளியீடுகள்](../../../../releases) பக்கத்திலுள்ள நிறுவியைப் பயன்படுத்தவும்:

| முறைமை | பதிவிறக்கம் | இயக்கு |
|---|---|---|
| Windows | `install-windows.zip` | `.bat` கோப்பை இருமுறை சொடுக்கவும் |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Linux மற்றும் macOS இல் ஒரே முனையக் கட்டளை மூலம் நிறுவியைப் பதிவிறக்கி இயக்கலாம்:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

நிறுவி உங்கள் mpv அமைவுக் கோப்புறையைக் கண்டறிந்து (Windows இல் கையடக்க mpv ஐயும் தேடும்; பல கோப்புறைகள் இருந்தால் உங்களிடம் கேட்கும்), புதிய ESH பதிப்பைப் பதிவிறக்கி நிறுவும். **புதுப்பிக்க எப்போது வேண்டுமானாலும் அதை மீண்டும் இயக்கவும்**; ஏற்கெனவே உள்ள அமைவு மதிப்புகளைத் தக்கவைத்து esh.conf ஐப் புதுப்பிக்கும். உங்கள் சொந்தக் குறிப்புரைகளும் காலாவதியான அமைப்புகளும் நீக்கப்படுவதால், கோப்பை மீளமைப்பதற்கு முன் காப்பு நகல் எடுக்கும் வாய்ப்பை வழங்கும். உங்கள் முறைமையின் மொழியில் தகவல் தரும் (பட்டியின் அனைத்து மொழிகளும் ஆதரிக்கப்படும்); காணாத விருப்ப நிரல்கள் எவை, அவற்றை எப்படி நிறுவுவது என்பதையும் தெரிவிக்கும். இயக்கியிலிருந்தும் புதுப்பிக்கலாம்: **Alt+m, புதுப்பிப்பு**. புதுப்பிப்பை மட்டும் சரிபார்க்க நிறுவியுடன் `--check` (Windows: `-Check`) சேர்க்கவும். மேலும் [நிறுவல்](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ta) பக்கத்தில்.

<details>
<summary><b>கைமுறையில் நிறுவல்</b></summary>

<br>

இந்தக் களஞ்சியத்தின் `scripts`, `script-opts` கோப்புறைகளை உங்கள் mpv அமைவுக் கோப்புறையில் நகலெடுக்கவும்:

| முறைமை | அமைவுக் கோப்புறை |
|---|---|
| Windows | `%APPDATA%\mpv\` (அல்லது `mpv.exe` அருகிலுள்ள `portable_config`) |
| Linux / macOS | `~/.config/mpv/` |

`scripts/esh/` கோப்புறைக்கும் `script-opts/esh.conf` கோப்புக்கும் இதே பெயர்கள் இருக்க வேண்டும்.

</details>

மொழிபெயர்ப்புச் சேவைகளை அணுக ESH `curl` ஐ இயக்குகிறது (Windows 10/11, macOS ஆகியவற்றில் உள்ளமைந்தது; Linux இல் தொகுப்பு மேலாளர் மூலம் நிறுவவும்).

<details>
<summary><b>விருப்ப நிரல்கள்</b></summary>

<br>

| எதற்காக | என்ன தேவை |
|---|---|
| வசன உலாவிச் சாளரம் | Python 3, `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| காணொளியில் உட்பொதிந்த எழுத்துருக்கள், பிரிந்த வாக்கியங்களை இணைத்தல், வசன உலாவியில் Matroska அல்லாத தடங்கள் | `ffmpeg`, `ffprobe` |
| சொல்லை உரக்க வாசித்தல் | உங்கள் `PATH` இல் `mpv` அல்லது `ffplay` |

ஒவ்வொரு முறைமைக்கான முழு விவரங்களும் [நிறுவல்](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ta) பக்கத்தில் உள்ளன.

</details>

## ⚡ விரைவுத் தொடக்கம்

1. mpv ஐத் தொடங்கவும். சிறிய **வரவேற்புச் சாளரம்** உங்கள் **மூல மொழி** (வசனத்தின் மொழி அல்லது `auto`), **இலக்கு மொழி** ஆகியவற்றைக் கேட்கும்; பின்னர் **முடிந்தது** என்பதை அழுத்தவும்.
2. வசனமுள்ள காணொளியை இயக்கி சொல்லின் மீது சுட்டியை வைக்கவும்.
3. அமைப்புப் பட்டியைத் திறக்க எப்போது வேண்டுமானாலும் `Alt+m` ஐ அழுத்தவும்.

### இயல்புநிலை விசைகள்

| செயல் | விசை |
|---|---|
| வசனத்தை இணையதளத்தில் திற | `c` |
| தானியங்கு மொழிபெயர்ப்பு இயக்கு / அணை | `Alt+t` |
| சுட்டும்போது மொழிபெயர்ப்பு இயக்கு / அணை | `Alt+h` |
| விரிவான பயன்முறை இயக்கு / அணை | `Alt+d` |
| அமைப்புப் பட்டி | `Alt+m` |
| வசன உலாவி | `Alt+b` |
| வசனத்தை நகலெடு | `Ctrl+Alt+c` |
| மொழிபெயர்ப்பை நகலெடு | `Ctrl+Shift+c` |
| சொல்லை இணையதளத்தில் திற | சொல்லில் இடது சொடுக்கல் |
| சொற்றொடரை மொழிபெயர்த்துத் திற | `Ctrl` + சொற்கள் மீது இழுத்தல் |
| சொல்லைச் சேமி | சொல்லில் நடு சொடுக்கல் |
| விரிவான பயன்முறை: உரக்க வாசி | சொல்லில் வலது சொடுக்கல் |

ஒவ்வொரு விசையையும் பட்டியின் **விசை ஒதுக்கீடுகள்** பிரிவில் மாற்றலாம் அல்லது முடக்கலாம்.

## 🔒 தனியுரிமை

வசன உரையும் சுட்டிய சொற்களும் நீங்கள் தேர்ந்தெடுத்த மொழிபெயர்ப்புச் சேவைக்கு அனுப்பப்படும் (உள்ளூர் AI மாதிரியைப் பயன்படுத்தினால் உங்கள் கணினியிலேயே இருக்கும்). API விசைகள் `esh.conf` இல் வெற்று உரையாகச் சேமிக்கப்படுவதால் அந்தக் கோப்பைப் பகிர வேண்டாம். விவரங்கள்: [தனியுரிமையும் பாதுகாப்பும்](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-ta).

## 📚 ஆவணங்கள்

[ESH விக்கியில்](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-ta) [அமைப்புக் கையேடு](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-ta), [மொழிபெயர்ப்புச் சேவைகளும் AI அமைப்பும்](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-ta), [சிக்கல் தீர்வு](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-ta) ஆகியவற்றைப் பார்க்கவும்.

## 🤖 AI குறித்த வெளிப்படுத்தல்

இந்தத் திட்டம் **முழுவதுமாக AI மூலம் எழுதப்பட்டது**. உருவாக்கப் பணிக்கு **Claude** பயன்படுத்தப்பட்டது; திருத்தங்களுக்கும் மேம்பாடுகளுக்கும் **ChatGPT** பயன்படுத்தப்பட்டது. இது **மனிதர்களால் சோதிக்கப்பட்டது**. அவ்வப்போது சில குறைபாடுகள் இருக்கலாம்; ஏதேனும் குறைபாடு கண்டால் GitHub-இல் ஓர் issue உருவாக்கவும்.

## 🙏 நன்றிகள்

- oltodosel இன் [**interSubs**](https://github.com/oltodosel/interSubs): விரிவான பயன்முறைக்கான தூண்டுதல் (சுருட்டக்கூடிய பல அகராதிப் பெட்டி, உச்சரிப்பு, இணையமில்லா அகராதிகள், சேமித்த சொற்கள்).
- [**Anki**](https://apps.ankiweb.net/) மற்றும் [**AnkiConnect**](https://github.com/FooSoft/anki-connect): நினைவட்டைகள், ESH சேமித்த சொற்களை அனுப்பும் துணைநிரல்.
- [**PotPlayer**](https://potplayer.tv/): வசன நகர்வுக்கும் வசன உலாவிக்கும் தூண்டுதல்.
- tomasklaen இன் [**uosc**](https://github.com/tomasklaen/uosc): பட்டிகளின் தோற்றமும் சரியும் இயக்கமும் அதன் அடிப்படையில் வடிவமைக்கப்பட்டுள்ளன.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): கருத்துகள், பின்னூட்டம், சோதனை.

## 📄 உரிமம்

ESH இலவச மென்பொருள்; [GNU General Public License v3.0](../../LICENSE) இன் கீழ் வெளியிடப்படுகிறது.
