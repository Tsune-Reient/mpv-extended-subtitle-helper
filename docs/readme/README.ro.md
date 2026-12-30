<div align="center">

# Extended Subtitle Helper (ESH) pentru mpv

**ESH** este un plugin de traducere a subtitrărilor pentru [mpv](https://mpv.io) pe **Windows, Linux și macOS**. Folosește-l pentru a învăța limbi străine în timp ce urmărești filme, seriale și anime.

Ține cursorul deasupra unui cuvânt pentru a-i vedea traducerea sau activează subtitrările bilingve pentru a citi originalul și traducerea în paralel. Caută o replică în browserul de subtitrări, redă din nou fragmentul și creează un card Anki cu sunet și captură de ecran. ESH acceptă servicii de traducere online, traduceri cu IA și modele lingvistice locale.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · **Română** · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>Tradus de IA; README-ul în engleză este cel de referință.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Traducere la trecerea cursorului" width="720">

</div>

---

## ✨ Funcții

| | |
|---|---|
| 🖱️ **Traducere la trecerea cursorului** | Ține cursorul pe un cuvânt și o fereastră arată traducerea. Videoclipul se poate opri cât citești. |
| 📖 **Mod detaliat** | O fereastră opțională mai bogată: fonetică, intrări de dicționar, definiții, exemple. Ascultă cuvântul. |
| 💾 **Salvarea cuvintelor** | Un clic adaugă un cuvânt, traducerile și replica într-o listă TSV și, dacă dorești, un card cu sunet și captură de ecran în Anki. |
| 🔤 **Click-a-Word** | Dă clic pe un cuvânt pentru a-l deschide într-un traducător sau dicționar (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge și altele). |
| ✂️ **Selectarea cuvintelor** | Ține Ctrl și trage peste mai multe cuvinte pentru a traduce expresia pe loc; eliberează pentru a o deschide în browser. |
| 🌐 **Caută în browser** | O tastă trimite subtitrarea curentă la un site de traducere și oprește videoclipul cât citești. |
| 🔁 **Traducere automată** | Fiecare subtitrare este tradusă în timpul redării și afișată lângă original. |
| 🤖 **Traducere cu IA** | Folosește ChatGPT, Claude, Gemini, DeepSeek și altele sau un model pe calculatorul tău (Ollama, LM Studio). |
| 🎞️ **Glisarea subtitrărilor** | Subtitrările urcă atunci când apare bara de redare și coboară când se ascunde. Funcționează cu uosc, OSC-ul mpv, ModernZ și altele. |
| 🗂️ **Browser de subtitrări** | O fereastră separată cu toate replicile unei piste: urmărește redarea, caută, sare la replica aleasă prin dublu clic și arată alături a doua limbă. |
| 🎨 **Meniul de setări** | Totul se configurează în player: mai multe teme de meniu, peste 30 de teme de culori și 49 de limbi de interfață. |

Traducerea la trecerea cursorului și cea automată funcționează direct în player, fără cont: serviciul implicit (MyMemory) este gratuit și nu cere cheie.

## 📸 Capturi de ecran

| | |
|---|---|
| ![Mod detaliat](../../assets/screenshots/detailed-mode.png)<br>**Mod detaliat** | ![Selectarea cuvintelor](../../assets/screenshots/word-selection.png)<br>**Selectarea cuvintelor** |
| ![Traducere automată](../../assets/screenshots/auto-translation.png)<br>**Traducere automată** | ![Glisarea subtitrărilor](../../assets/screenshots/subtitle-slide.png)<br>**Glisarea subtitrărilor** |
| ![Browser de subtitrări](../../assets/screenshots/subtitle-browser.png)<br>**Browser de subtitrări** | ![Meniul de setări](../../assets/screenshots/settings-menu.png)<br>**Meniul de setări** |
| ![Toate opțiunile în player](../../assets/screenshots/settings-menu-hover.png)<br>**Toate opțiunile în player** | ![Fereastra de bun venit](../../assets/screenshots/welcome-window.png)<br>**Fereastra de bun venit** |

## 🚀 Instalare

Instalează **mpv 0.41 sau mai nou**, apoi folosește programul de instalare de pe pagina [Releases](../../../../releases):

| Sistem | Descărcare | Rulare |
|---|---|---|
| Windows | `install-windows.zip` | dublu clic pe `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Pe Linux și macOS, poți descărca și rula programul de instalare și cu o singură comandă în terminal:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

Programul de instalare găsește dosarul de configurare mpv (pe Windows și un mpv portabil; dacă sunt mai multe, întreabă), descarcă cel mai nou ESH și îl instalează. **Rulează-l din nou pentru actualizare**; instalatorul actualizează esh.conf păstrând valorile setărilor tale. Oferă o copie de rezervă înainte de reconstruirea fișierului, deoarece comentariile personalizate și setările depășite sunt eliminate. Folosește limba sistemului (toate limbile disponibile în meniu) și indică ce programe opționale lipsesc și cum se instalează. Poți actualiza și din player: **Alt+m, Actualizare**. Cu `--check` (Windows: `-Check`) doar caută actualizări. Detalii în [Instalare](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ro).

<details>
<summary><b>Instalare manuală</b></summary>

<br>

Copiază dosarele `scripts` și `script-opts` din acest depozit în dosarul de configurare mpv:

| Sistem | Dosar de configurare |
|---|---|
| Windows | `%APPDATA%\mpv\` (sau `portable_config` lângă `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Dosarul `scripts/esh/` și fișierul `script-opts/esh.conf` trebuie să păstreze aceste nume.

</details>

ESH apelează `curl` pentru serviciile de traducere (inclus în Windows 10/11 și macOS; pe Linux instalează-l cu managerul de pachete).

<details>
<summary><b>Suplimente opționale</b></summary>

<br>

| Pentru | Ai nevoie de |
|---|---|
| Fereastra browserului de subtitrări | Python 3 și `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Fonturi incluse în video, unirea propozițiilor rupte, piste non-Matroska în browserul de subtitrări | `ffmpeg` și `ffprobe` |
| Citirea cu voce tare a unui cuvânt | `mpv` sau `ffplay` în `PATH` |

Toate detaliile pentru fiecare sistem sunt în [Instalare](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ro).

</details>

## ⚡ Început rapid

1. Pornește mpv. O mică **fereastră de bun venit** cere **limba sursă** (a subtitrărilor sau `auto`) și **limba țintă**; apoi apasă **Gata**.
2. Redă un videoclip cu subtitrări și ține cursorul pe un cuvânt.
3. Apasă `Alt+m` oricând pentru a deschide meniul de setări.

### Taste implicite

| Acțiune | Tastă |
|---|---|
| Deschide subtitrarea pe un site | `c` |
| Traducere automată pornită / oprită | `Alt+t` |
| Traducere la trecerea cursorului pornită / oprită | `Alt+h` |
| Mod detaliat pornit / oprit | `Alt+d` |
| Meniul de setări | `Alt+m` |
| Browser de subtitrări | `Alt+b` |
| Copiază subtitrarea | `Ctrl+Alt+c` |
| Copiază traducerea | `Ctrl+Shift+c` |
| Deschide un cuvânt pe un site | clic stânga pe cuvânt |
| Traduce și deschide o expresie | `Ctrl` + tragere peste cuvinte |
| Salvează cuvântul | clic pe mijloc pe cuvânt |
| Mod detaliat: citește cu voce tare | clic dreapta pe cuvânt |

Orice tastă poate fi schimbată sau dezactivată din meniu, la **Comenzi rapide**.

## 🔒 Confidențialitate

Textul subtitrărilor și cuvintele indicate sunt trimise serviciului ales (sau rămân pe calculator cu un model IA local). Cheile API sunt păstrate ca text simplu în `esh.conf`, deci nu distribui acel fișier. Detalii: [Confidențialitate și securitate](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-ro).

## 📚 Documentație

Consultă [wiki-ul ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-ro) pentru [referința setărilor](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-ro), [serviciile de traducere și configurarea IA](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-ro) și [remedierea problemelor](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-ro).

## 🤖 Declarație privind IA

Acest proiect a fost **scris integral de IA** și **testat de oameni**. Dezvoltarea este realizată cu **Claude**, iar **ChatGPT** este folosit pentru corecturi și îmbunătățiri. Pot apărea unele imperfecțiuni; dacă întâlnești o problemă, deschide un issue.

## 🙏 Mulțumiri

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): inspirația pentru modul detaliat (fereastra derulabilă cu mai multe dicționare, pronunție, dicționare offline și cuvinte salvate).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): cartonașe de învățare și extensia prin care ESH trimite cuvintele salvate.
- [**PotPlayer**](https://potplayer.tv/): inspirația pentru glisarea subtitrărilor și browserul de subtitrări.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): aspectul și glisarea meniurilor îl au ca model.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): idei, păreri și testare.

## 📄 Licență

ESH este software liber sub [GNU General Public License v3.0](../../LICENSE).
