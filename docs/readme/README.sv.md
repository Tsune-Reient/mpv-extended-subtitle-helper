<div align="center">

# Extended Subtitle Helper (ESH) för mpv

**ESH** är ett tillägg för översättning av undertexter i [mpv](https://mpv.io) på **Windows, Linux och macOS**. Lär dig språk medan du tittar på filmer, tv-serier och anime.

Peka på ett ord för att se översättningen, eller aktivera tvåspråkiga undertexter för att läsa originalet och översättningen samtidigt. Sök efter en rad i undertextbläddraren, spela upp den igen och skapa ett Anki-kort med ljud och skärmbild. ESH stöder översättningstjänster på nätet, AI-översättning och lokala språkmodeller.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · **Svenska** · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)


<sub>Översatt av AI; den engelska README-filen gäller.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Översättning vid pekning" width="720">

</div>

---

## ✨ Funktioner

| | |
|---|---|
| 🖱️ **Översättning vid pekning** | Håll pekaren över ett ord så visar en ruta översättningen. Videon kan pausas medan du läser. |
| 📖 **Detaljläge** | En valfri, fylligare ruta: ljudskrift, ordboksartiklar, definitioner, exempel. Få ordet uppläst. |
| 💾 **Spara ord** | Med ett klick sparar du ett ord, dess översättningar och undertextraden i en TSV-lista och skapar, om du vill, ett Anki-kort med ljud och skärmbild. |
| 🔤 **Click-a-Word** | Klicka på ett ord för att öppna det i en översättare eller ordbok (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge med flera). |
| ✂️ **Ordmarkering** | Håll ned Ctrl och dra över flera ord för att översätta en fras direkt; släpp för att öppna den i webbläsaren. |
| 🌐 **Sök i webbläsare** | En tangent skickar aktuell undertext till en översättningssajt och pausar videon medan du läser. |
| 🔁 **Automatisk översättning** | Varje undertext översätts under uppspelningen och visas bredvid originalet. |
| 🤖 **AI-översättning** | ChatGPT, Claude, Gemini, DeepSeek med flera, eller en modell på din egen dator (Ollama, LM Studio). |
| 🎞️ **Undertextglidning** | Undertexterna höjs när uppspelningsraden visas och sänks när den döljs. Fungerar med uosc, mpv:s egen OSC, ModernZ med flera. |
| 🗂️ **Undertextbläddrare** | Ett separat fönster med alla rader i ett undertextspår: följer uppspelningen, låter dig söka och hoppa till en rad med dubbelklick och visar ett andra språk bredvid. |
| 🎨 **Inställningsmeny** | Allt ställs in i spelaren: flera menyteman, över 30 färgteman och 49 gränssnittsspråk. |

Översättning vid pekning och automatisk översättning fungerar i spelaren utan konto: standardtjänsten (MyMemory) är gratis och kräver ingen nyckel.

## 📸 Skärmbilder

| | |
|---|---|
| ![Detaljläge](../../assets/screenshots/detailed-mode.png)<br>**Detaljläge** | ![Ordmarkering](../../assets/screenshots/word-selection.png)<br>**Ordmarkering** |
| ![Automatisk översättning](../../assets/screenshots/auto-translation.png)<br>**Automatisk översättning** | ![Undertextglidning](../../assets/screenshots/subtitle-slide.png)<br>**Undertextglidning** |
| ![Undertextbläddrare](../../assets/screenshots/subtitle-browser.png)<br>**Undertextbläddrare** | ![Inställningsmeny](../../assets/screenshots/settings-menu.png)<br>**Inställningsmeny** |
| ![Alla val i spelaren](../../assets/screenshots/settings-menu-hover.png)<br>**Alla val i spelaren** | ![Välkomstfönster](../../assets/screenshots/welcome-window.png)<br>**Välkomstfönster** |

## 🚀 Installation

Installera **mpv 0.41 eller senare** och använd sedan installationsprogrammet från sidan [Releases](../../../../releases):

| System | Hämta | Kör |
|---|---|---|
| Windows | `install-windows.zip` | dubbelklicka på `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

På Linux och macOS kan du också ladda ner och köra installationsprogrammet med ett enda terminalkommando:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

Installationsprogrammet hittar din mpv-konfigurationsmapp (på Windows även en portabel mpv; om flera hittas får du välja), hämtar den senaste versionen av ESH och installerar den. **Kör det igen för att uppdatera**; installationsprogrammet uppdaterar esh.conf och bevarar dina befintliga inställningsvärden. Det erbjuder en säkerhetskopia innan filen byggs om, eftersom egna kommentarer och föråldrade inställningar tas bort. Installationsprogrammet använder systemets språk (alla språk i menyn stöds) och talar om vilka valfria program som saknas och hur de installeras. Du kan även uppdatera från spelaren: **Alt+m, Uppdatering**. Med `--check` (Windows: `-Check`) söker det bara efter uppdateringar. Mer i [Installation](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-sv).

<details>
<summary><b>Installera för hand</b></summary>

<br>

Kopiera mapparna `scripts` och `script-opts` från det här arkivet till din mpv-konfigurationsmapp:

| System | Konfigurationsmapp |
|---|---|
| Windows | `%APPDATA%\mpv\` (eller `portable_config` bredvid `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Mappen `scripts/esh/` och filen `script-opts/esh.conf` måste behålla dessa namn.

</details>

ESH anropar `curl` för att nå översättningstjänster (ingår i Windows 10/11 och macOS; installera via pakethanteraren på Linux).

<details>
<summary><b>Valfria tillägg</b></summary>

<br>

| Till | Du behöver |
|---|---|
| Undertextbläddrarens fönster | Python 3 och `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Inbäddade teckensnitt i videon, sammanfogning av delade meningar, spår i andra behållarformat än Matroska i undertextbläddraren | `ffmpeg` och `ffprobe` |
| Uppläsning av ett ord | `mpv` eller `ffplay` i `PATH` |

Alla detaljer för varje system finns i [Installation](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-sv).

</details>

## ⚡ Snabbstart

1. Starta mpv. Ett litet **välkomstfönster** frågar efter **Källspråk** (undertexternas språk, eller `auto`) och **Målspråk**; tryck sedan på **Klart**.
2. Spela en video med undertexter och håll pekaren över ett ord.
3. Tryck `Alt+m` när som helst för att öppna inställningsmenyn.

### Standardtangenter

| Åtgärd | Tangent |
|---|---|
| Öppna undertexten på en webbplats | `c` |
| Automatisk översättning på/av | `Alt+t` |
| Översättning vid pekning på/av | `Alt+h` |
| Detaljläge på/av | `Alt+d` |
| Inställningsmeny | `Alt+m` |
| Undertextbläddrare | `Alt+b` |
| Kopiera undertext | `Ctrl+Alt+c` |
| Kopiera översättningen | `Ctrl+Shift+c` |
| Öppna ett ord på en webbplats | vänsterklick på ordet |
| Översätt och öppna en fras | `Ctrl` + dra över orden |
| Spara ordet | mittenklick på ordet |
| Detaljläge: läs upp | högerklick på ordet |

Alla tangenter kan ändras eller stängas av i menyn under **Kortkommandon**.

## 🔒 Integritet

Undertexter och ord som du pekar på skickas till den valda översättningstjänsten (eller stannar på datorn med en lokal modell). API-nycklar sparas som klartext i `esh.conf`, så dela inte den filen. Detaljer: [Integritet och säkerhet](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-sv).

## 📚 Dokumentation

Besök [ESH-wikin](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-sv) för [inställningsreferensen](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-sv), [översättningstjänster och AI-konfiguration](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-sv) och [felsökning](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-sv).

## 🤖 Om AI

Projektet är **helt skrivet av AI** och **testat av människor**. Utvecklingen sköts med **Claude**, medan **ChatGPT** används för rättelser och förbättringar. Räkna med en och annan skavank och öppna gärna en issue om du hittar någon.

## 🙏 Tack till

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): inspirationen till detaljläget (den rullbara rutan med flera ordböcker, uttal, offlineordböcker och sparade ord).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): gloskort och tillägget som ESH skickar sparade ord genom.
- [**PotPlayer**](https://potplayer.tv/): inspirationen till undertextglidningen och undertextbläddraren.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): menyernas utseende och glidning har den som förebild.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): idéer, återkoppling och testning.

## 📄 Licens

ESH är fri programvara under [GNU General Public License v3.0](../../LICENSE).
