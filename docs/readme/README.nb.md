<div align="center">

# Extended Subtitle Helper (ESH) for mpv

**ESH** er et tillegg for oversettelse av undertekster i [mpv](https://mpv.io) på **Windows, Linux og macOS**. Bruk det til å lære språk mens du ser filmer, TV-serier og anime.

Hold musepekeren over et ord for å se oversettelsen, eller slå på doble undertekster for å lese originalen og oversettelsen sammen. Søk etter en linje i undertekstleseren, spill den av på nytt og lag et Anki-kort med lyd og skjermbilde. ESH støtter nettbaserte oversettelsestjenester, KI-basert oversettelse og lokale språkmodeller.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · **Norsk bokmål** · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>Oversatt med KI; den engelske README-filen er referansen.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Oversettelse ved pekeren i mpv" width="720">

</div>

---

## ✨ Funksjoner

| | |
|---|---|
| 🖱️ **Oversettelse ved pekeren** | Hvil musepekeren over et ord, så viser en popup oversettelsen. Videoen kan settes på pause mens du leser. |
| 📖 **Detaljert modus** | En valgfri, mer innholdsrik popup: fonetikk, ordbokoppslag, definisjoner og eksempler. Les ordet høyt. |
| 💾 **Lagring av ord** | Ett klikk legger til et ord, oversettelsene og undertekstlinjen i en TSV-liste, og om ønskelig et kort med lyd og skjermbilde i Anki. |
| 🔤 **Klikk på ord** | Klikk på et ord for å åpne det i en oversetter eller ordbok (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge og flere). |
| ✂️ **Ordmarkering** | Hold Ctrl inne og dra over flere ord for å oversette en frase underveis, og slipp deretter for å åpne den i en nettleser. |
| 🌐 **Søk i nettleser** | Én tast sender den gjeldende underteksten til et oversettelsesnettsted og setter videoen på pause mens du leser. |
| 🔁 **Automatisk oversettelse** | Hver undertekst oversettes under avspilling og vises ved siden av originalen. |
| 🤖 **KI-oversettelse** | Bruk ChatGPT, Claude, Gemini, DeepSeek og andre, eller en modell på egen datamaskin (Ollama, LM Studio). |
| 🎞️ **Undertekstbevegelse** | Undertekstene stiger når avspillingslinjen vises og synker når den skjules. Fungerer med uosc, mpvs egen OSC, ModernZ og flere. |
| 🗂️ **Undertekstleser** | Et eget vindu som viser hver linje i et spor: det følger avspillingen, søker, hopper ved dobbeltklikk og viser et andre språk side om side. |
| 🎨 **Innstillingsmeny** | Alt konfigureres i avspilleren: flere menytemaer, over 30 fargetemaer og 49 språk i brukergrensesnittet. |

Oversettelse ved pekeren og automatisk oversettelse fungerer i avspilleren uten konto: standardtjenesten (MyMemory) er gratis og krever ingen nøkkel.

## 📸 Skjermbilder

| | |
|---|---|
| ![Detaljert modus](../../assets/screenshots/detailed-mode.png)<br>**Detaljert modus** | ![Ordmarkering](../../assets/screenshots/word-selection.png)<br>**Ordmarkering** |
| ![Automatisk oversettelse](../../assets/screenshots/auto-translation.png)<br>**Automatisk oversettelse** | ![Undertekstbevegelse](../../assets/screenshots/subtitle-slide.png)<br>**Undertekstbevegelse** |
| ![Undertekstleser](../../assets/screenshots/subtitle-browser.png)<br>**Undertekstleser** | ![Innstillingsmeny](../../assets/screenshots/settings-menu.png)<br>**Innstillingsmeny** |
| ![Undermeny for innstillinger](../../assets/screenshots/settings-menu-hover.png)<br>**Alle alternativer i avspilleren** | ![Velkomstvindu](../../assets/screenshots/welcome-window.png)<br>**Velkomstvindu** |

## 🚀 Installasjon

Installer **mpv 0.41 eller nyere**, og bruk deretter installasjonsprogrammet fra [Releases-siden](../../../../releases):

| System | Last ned | Kjør |
|---|---|---|
| Windows | `install-windows.zip` | dobbeltklikk på `.bat`-filen |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

På Linux og macOS kan du også laste ned og kjøre installasjonsprogrammet med én terminalkommando:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

Installasjonsprogrammet finner konfigurasjonsmappen for mpv (på Windows også en portabel mpv, og det spør hvis det finnes flere), laster ned nyeste ESH og installerer det. **Kjør det på nytt når du vil oppdatere**; installasjonsprogrammet oppdaterer esh.conf samtidig som de eksisterende innstillingsverdiene dine beholdes. Det tilbyr en sikkerhetskopi før filen bygges opp på nytt, siden egne kommentarer og foreldede innstillinger fjernes. Det bruker systemets språk (alle menyspråkene), og forteller hvilke valgfrie programmer som mangler og hvordan de installeres. Du kan også oppdatere fra avspilleren: **Alt+m, Oppdatering**. Legg til `--check` (Windows: `-Check`) for bare å se etter oppdateringer. Mer i [Installasjon](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-nb).

<details>
<summary><b>Manuell installasjon</b></summary>

<br>

Kopier mappene `scripts` og `script-opts` fra dette repositoriet til konfigurasjonsmappen for mpv:

| System | Konfigurasjonsmappe |
|---|---|
| Windows | `%APPDATA%\mpv\` (eller `portable_config` ved siden av `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Mappen `scripts/esh/` og filen `script-opts/esh.conf` må beholde disse navnene.

</details>

ESH bruker `curl` for å nå oversettelsestjenestene (innebygd i Windows 10/11 og macOS; på Linux installeres det med pakkebehandleren).

<details>
<summary><b>Valgfrie tillegg</b></summary>

<br>

| Til | Du trenger |
|---|---|
| Undertekstleservinduet | Python 3 og `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Skrifttyper innebygd i videoen, sammenslåing av delte setninger, spor i andre beholdere enn Matroska i undertekstleseren | `ffmpeg` og `ffprobe` |
| Opplesing av ord | `mpv` eller `ffplay` på `PATH` |

Fullstendige detaljer for hvert system finnes i [Installasjon](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-nb).

</details>

## ⚡ Hurtigstart

1. Start mpv. Et lite **velkomstvindu** ber om **kildespråk** (undertekstenes språk, eller `auto`) og **målspråk**, og deretter trykker du **Ferdig**.
2. Spill av en video med undertekster og hvil musepekeren over et ord.
3. Trykk `Alt+m` når som helst for å åpne innstillingsmenyen.

### Standardtaster

| Handling | Tast |
|---|---|
| Åpne underteksten på et nettsted | `c` |
| Automatisk oversettelse av / på | `Alt+t` |
| Oversettelse ved pekeren av / på | `Alt+h` |
| Detaljert modus av / på | `Alt+d` |
| Innstillingsmeny | `Alt+m` |
| Undertekstleser | `Alt+b` |
| Kopier underteksten | `Ctrl+Alt+c` |
| Kopier oversettelsen | `Ctrl+Shift+c` |
| Åpne et ord på et nettsted | venstreklikk på ordet |
| Oversett og åpne en frase | `Ctrl` + dra over ordene |
| Lagre ordet | midtklikk på ordet |
| Detaljert modus: les høyt | høyreklikk på ordet |

Hver tast kan endres eller deaktiveres i menyen under **Tastebindinger**.

## 🔒 Personvern

Undertekst og ord ved pekeren sendes til oversettelsestjenesten du velger (eller forblir på datamaskinen med en lokal KI-modell). API-nøkler lagres i `esh.conf` som ren tekst, så ikke del denne filen. Detaljer: [Personvern og sikkerhet](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-nb).

## 📚 Dokumentasjon

Gå til [ESH-wikien](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-nb) for [innstillingsreferansen](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-nb), [oversettelsestjenester og KI-oppsett](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-nb) og [feilsøking](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-nb).

## 🤖 Om bruk av KI

Dette prosjektet ble **skrevet i sin helhet av KI**, med **Claude** ansvarlig for utviklingen og **ChatGPT** brukt til rettelser og forbedringer. Det ble **testet av mennesker**. Enkelte småfeil kan forekomme; opprett gjerne en sak hvis du finner en.

## 🙏 Takk til

- [**interSubs**](https://github.com/oltodosel/interSubs) av oltodosel: inspirasjonen til detaljert modus (den rullbare popupen med flere ordbøker, uttale, frakoblede ordbøker og lagrede ord).
- [**Anki**](https://apps.ankiweb.net/) og [**AnkiConnect**](https://github.com/FooSoft/anki-connect): læringskort og tillegget ESH sender lagrede ord gjennom.
- [**PotPlayer**](https://potplayer.tv/): inspirasjonen til undertekstbevegelse og undertekstleseren.
- [**uosc**](https://github.com/tomasklaen/uosc) av tomasklaen: utseendet og de glidende menyene er basert på det.
- [**rootBrz**](https://github.com/rootBrz) og [**mdawec**](https://github.com/mdawec): ideer, tilbakemeldinger og testing.

## 📄 Lisens

ESH er fri programvare, utgitt under [GNU General Public License v3.0](../../LICENSE).
