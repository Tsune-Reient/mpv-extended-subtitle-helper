<div align="center">

# Extended Subtitle Helper (ESH) til mpv

**ESH** er et tilføjelsesprogram til oversættelse af undertekster i [mpv](https://mpv.io) på **Windows, Linux og macOS**. Lær sprog, mens du ser film, tv-serier og anime.

Peg på et ord for at se oversættelsen, eller slå tosprogede undertekster til for at læse originalen og oversættelsen samtidig. Find en replik i undertekstbrowseren, afspil den igen, og opret et Anki-kort med lyd og skærmbillede. ESH understøtter onlineoversættelsestjenester, AI-oversættelse og lokale sprogmodeller.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · **Dansk** · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)


<sub>Oversat af AI; den engelske README er den gældende.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Oversættelse ved at pege" width="720">

</div>

---

## ✨ Funktioner

| | |
|---|---|
| 🖱️ **Oversættelse ved at pege** | Hold markøren over et ord, og en boble viser oversættelsen. Videoen kan holde pause, mens du læser. |
| 📖 **Detaljetilstand** | Et valgfrit, mere udførligt vindue: lydskrift, ordbogsopslag, definitioner, eksempler. Få ordet læst op. |
| 💾 **Gem ord** | Med ét klik føjer du et ord, dets oversættelser og undertekstlinjen til en TSV-liste, og hvis du vil, opretter du et Anki-kort med lyd og skærmbillede. |
| 🔤 **Click-a-Word** | Klik på et ord for at åbne det i en oversætter eller ordbog (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge m.fl.). |
| ✂️ **Ordmarkering** | Hold Ctrl nede, og træk hen over flere ord for at oversætte en vending løbende; slip for at åbne den i en browser. |
| 🌐 **Søg i browser** | Én tast sender den aktuelle undertekst til et websted til oversættelse og sætter videoen på pause, mens du læser. |
| 🔁 **Automatisk oversættelse** | Hver undertekst oversættes under afspilningen og vises ved siden af originalen. |
| 🤖 **AI-oversættelse** | ChatGPT, Claude, Gemini, DeepSeek m.fl. eller en model på din egen computer (Ollama, LM Studio). |
| 🎞️ **Undertekstglidning** | Underteksterne løftes, når afspilningslinjen vises, og sænkes, når den skjules. Virker med uosc, mpv's egen OSC, ModernZ m.fl. |
| 🗂️ **Undertekstbrowser** | Et separat vindue med alle linjer i et undertekstspor: følger afspilningen, lader dig søge og springe til en linje med dobbeltklik og viser et andet sprog ved siden af. |
| 🎨 **Indstillingsmenu** | Alt indstilles inde i afspilleren: flere menutemaer, over 30 farvetemaer og 49 sprog til brugerfladen. |

Oversættelse ved at pege og automatisk oversættelse virker i afspilleren uden konto: standardtjenesten (MyMemory) er gratis og kræver ingen nøgle.

## 📸 Skærmbilleder

| | |
|---|---|
| ![Detaljetilstand](../../assets/screenshots/detailed-mode.png)<br>**Detaljetilstand** | ![Ordmarkering](../../assets/screenshots/word-selection.png)<br>**Ordmarkering** |
| ![Automatisk oversættelse](../../assets/screenshots/auto-translation.png)<br>**Automatisk oversættelse** | ![Undertekstglidning](../../assets/screenshots/subtitle-slide.png)<br>**Undertekstglidning** |
| ![Undertekstbrowser](../../assets/screenshots/subtitle-browser.png)<br>**Undertekstbrowser** | ![Indstillingsmenu](../../assets/screenshots/settings-menu.png)<br>**Indstillingsmenu** |
| ![Alle indstillinger i afspilleren](../../assets/screenshots/settings-menu-hover.png)<br>**Alle indstillinger i afspilleren** | ![Velkomstvindue](../../assets/screenshots/welcome-window.png)<br>**Velkomstvindue** |

## 🚀 Installation

Installer **mpv 0.41 eller nyere**, og brug derefter installationsprogrammet fra siden [Releases](../../../../releases):

| System | Hent | Kør |
|---|---|---|
| Windows | `install-windows.zip` | dobbeltklik på `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

På Linux og macOS kan du også hente og køre installationsprogrammet med én kommando i terminalen:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

Installationsprogrammet finder din mpv-konfigurationsmappe (på Windows også en portabel udgave af mpv; er der flere, bliver du bedt om at vælge), henter den nyeste version af ESH og installerer den. **Kør det igen for at opdatere**; installationsprogrammet opdaterer esh.conf og bevarer dine eksisterende indstillingsværdier. Det tilbyder en sikkerhedskopi, før filen genopbygges, da egne kommentarer og forældede indstillinger fjernes. Installationsprogrammet bruger systemets sprog (alle menusprog understøttes) og fortæller, hvilke valgfrie programmer der mangler, og hvordan de installeres. Du kan også opdatere fra afspilleren: **Alt+m, Opdatering**. Med `--check` (Windows: `-Check`) søges kun efter opdateringer. Mere i [Installation](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-da).

<details>
<summary><b>Manuel installation</b></summary>

<br>

Kopiér mapperne `scripts` og `script-opts` fra dette repository til din mpv-konfigurationsmappe:

| System | Konfigurationsmappe |
|---|---|
| Windows | `%APPDATA%\mpv\` (eller `portable_config` ved siden af `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Mappen `scripts/esh/` og filen `script-opts/esh.conf` skal beholde disse navne.

</details>

ESH kalder `curl` for at nå oversættelsestjenester (indbygget i Windows 10/11 og macOS; på Linux installeres det med pakkehåndteringen).

<details>
<summary><b>Valgfrie tilføjelser</b></summary>

<br>

| Til | Du skal bruge |
|---|---|
| Undertekstbrowserens vindue | Python 3 og `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Skrifttyper indlejret i videoen, sammenfletning af delte sætninger, spor i andre containerformater end Matroska i undertekstbrowseren | `ffmpeg` og `ffprobe` |
| Oplæsning af et ord | `mpv` eller `ffplay` i din `PATH` |

Alle detaljer for hvert system står i [Installation](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-da).

</details>

## ⚡ Kom hurtigt i gang

1. Start mpv. Et lille **velkomstvindue** spørger om **Kildesprog** (underteksternes sprog, eller `auto`) og **Målsprog**; tryk så på **Færdig**.
2. Afspil en video med undertekster, og hold markøren over et ord.
3. Tryk på `Alt+m` når som helst for at åbne indstillingsmenuen.

### Standardtaster

| Handling | Tast |
|---|---|
| Åbn underteksten på et websted | `c` |
| Automatisk oversættelse til/fra | `Alt+t` |
| Oversættelse ved at pege til/fra | `Alt+h` |
| Detaljetilstand til/fra | `Alt+d` |
| Indstillingsmenu | `Alt+m` |
| Undertekstbrowser | `Alt+b` |
| Kopiér undertekst | `Ctrl+Alt+c` |
| Kopiér oversættelsen | `Ctrl+Shift+c` |
| Åbn et ord på et websted | venstreklik på ordet |
| Oversæt og åbn en vending | `Ctrl` + træk hen over ordene |
| Gem ordet | midterklik på ordet |
| Detaljetilstand: læs op | højreklik på ordet |

Alle taster kan ændres eller slås fra i menuen under **Genvejstaster**.

## 🔒 Privatliv

Tekst fra undertekster og ord, du peger på, sendes til den valgte oversættelsestjeneste (eller bliver på din computer med en lokal AI-model). API-nøgler gemmes som klartekst i `esh.conf`, så del ikke den fil. Detaljer: [Privatliv og sikkerhed](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-da).

## 📚 Dokumentation

Besøg [ESH-wikien](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-da) for [indstillingsoversigten](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-da), [oversættelsestjenester og AI-opsætning](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-da) og [fejlfinding](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-da).

## 🤖 Oplysning om AI

Projektet er **skrevet udelukkende af AI** og **testet af mennesker**. Udviklingen foregår med **Claude**, mens **ChatGPT** bruges til rettelser og forbedringer. Forvent lejlighedsvise skønhedsfejl, og opret gerne en issue, hvis du finder en.

## 🙏 Tak til

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): inspirationen til detaljetilstand (popup-vinduet med rulning med flere ordbøger, udtale, offlineordbøger og gemte ord).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): huskekort og tilføjelsen, som ESH sender gemte ord igennem.
- [**PotPlayer**](https://potplayer.tv/): inspirationen til undertekstglidningen og undertekstbrowseren.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): menuernes udseende og glidning er bygget efter den.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): idéer, feedback og test.

## 📄 Licens

ESH er fri software udgivet under [GNU General Public License v3.0](../../LICENSE).
