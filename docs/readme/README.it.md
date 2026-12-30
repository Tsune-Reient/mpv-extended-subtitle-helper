<div align="center">

# Extended Subtitle Helper (ESH) per mpv

**ESH** è un plugin per tradurre i sottotitoli in [mpv](https://mpv.io) su **Windows, Linux e macOS**. Usalo per imparare le lingue mentre guardi film, serie TV e anime.

Soffermati con il puntatore su una parola per vederne la traduzione, oppure attiva i sottotitoli bilingui per leggere insieme l'originale e la traduzione. Cerca una battuta nel browser dei sottotitoli, riproducila di nuovo e crea una scheda Anki con audio e screenshot. ESH supporta servizi di traduzione online, traduzione con IA e modelli linguistici locali.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · **Italiano** · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>Tradotto da un’IA; fa fede il README in inglese.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Traduzione al passaggio del puntatore" width="720">

</div>

---

## ✨ Funzioni

| | |
|---|---|
| 🖱️ **Traduzione al passaggio del puntatore** | Ferma il puntatore su una parola e un popup ne mostra la traduzione. Il video può andare in pausa mentre leggi. |
| 📖 **Modalità dettagliata** | Un popup facoltativo più ricco: fonetica, voci di dizionario, definizioni, esempi. Ascolta la parola. |
| 💾 **Salvataggio delle parole** | Un clic aggiunge una parola, le traduzioni e la riga del sottotitolo a un elenco TSV e, se vuoi, una scheda con audio e schermata in Anki. |
| 🔤 **Click-a-Word** | Clicca una parola per aprirla in un traduttore o dizionario (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge e altri). |
| ✂️ **Selezione di parole** | Tieni premuto Ctrl e trascina su più parole per tradurre una frase al volo; rilascia per aprirla nel browser. |
| 🌐 **Cerca nel browser** | Un tasto invia il sottotitolo corrente a un sito di traduzione e mette in pausa il video mentre leggi. |
| 🔁 **Traduzione automatica** | Ogni sottotitolo viene tradotto durante la riproduzione e mostrato accanto all’originale. |
| 🤖 **Traduzione con IA** | Usa ChatGPT, Claude, Gemini, DeepSeek e altri, o un modello sul tuo computer (Ollama, LM Studio). |
| 🎞️ **Scorrimento dei sottotitoli** | I sottotitoli salgono quando appare la barra di riproduzione e scendono quando scompare. Funziona con uosc, l’OSC di mpv, ModernZ e altri. |
| 🗂️ **Browser dei sottotitoli** | Una finestra separata con tutte le righe di una traccia: segue la riproduzione, cerca, raggiunge la battuta con un doppio clic e mostra accanto una seconda lingua. |
| 🎨 **Menu delle impostazioni** | Tutto si configura nel lettore: diversi temi del menu, oltre 30 temi di colore e 49 lingue dell’interfaccia. |

La traduzione al passaggio del puntatore e quella automatica funzionano direttamente nel lettore senza account: il servizio predefinito (MyMemory) è gratuito e senza chiave.

## 📸 Schermate

| | |
|---|---|
| ![Modalità dettagliata](../../assets/screenshots/detailed-mode.png)<br>**Modalità dettagliata** | ![Selezione di parole](../../assets/screenshots/word-selection.png)<br>**Selezione di parole** |
| ![Traduzione automatica](../../assets/screenshots/auto-translation.png)<br>**Traduzione automatica** | ![Scorrimento dei sottotitoli](../../assets/screenshots/subtitle-slide.png)<br>**Scorrimento dei sottotitoli** |
| ![Browser dei sottotitoli](../../assets/screenshots/subtitle-browser.png)<br>**Browser dei sottotitoli** | ![Menu delle impostazioni](../../assets/screenshots/settings-menu.png)<br>**Menu delle impostazioni** |
| ![Ogni opzione nel lettore](../../assets/screenshots/settings-menu-hover.png)<br>**Ogni opzione nel lettore** | ![Finestra di benvenuto](../../assets/screenshots/welcome-window.png)<br>**Finestra di benvenuto** |

## 🚀 Installazione

Installa **mpv 0.41 o successivo**, poi usa l’installer dalla pagina [Releases](../../../../releases):

| Sistema | Download | Esecuzione |
|---|---|---|
| Windows | `install-windows.zip` | doppio clic sul `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Su Linux e macOS puoi anche scaricare ed eseguire il programma di installazione con un solo comando da terminale:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

L’installer trova la cartella di configurazione di mpv (su Windows anche un mpv portatile; se sono più di una, chiede), scarica l’ultimo ESH e lo installa. **Eseguilo di nuovo per aggiornare**; il programma di installazione aggiorna esh.conf mantenendo i valori delle tue impostazioni. Prima di ricostruire il file propone una copia di sicurezza, perché i commenti personalizzati e le impostazioni obsolete vengono rimossi. È disponibile nella lingua del sistema (tutte quelle del menu) e indica i programmi facoltativi mancanti e come installarli. Puoi aggiornare anche dal lettore: **Alt+m, Aggiornamento**. Con `--check` (Windows: `-Check`) cerca solo aggiornamenti. Altro in [Installazione](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-it).

<details>
<summary><b>Installazione manuale</b></summary>

<br>

Copia le cartelle `scripts` e `script-opts` di questo repository nella cartella di configurazione di mpv:

| Sistema | Cartella di configurazione |
|---|---|
| Windows | `%APPDATA%\mpv\` (o `portable_config` accanto a `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

La cartella `scripts/esh/` e `script-opts/esh.conf` devono mantenere questi nomi.

</details>

ESH usa `curl` per raggiungere i servizi di traduzione (incluso in Windows 10/11 e macOS; su Linux installalo con il gestore pacchetti).

<details>
<summary><b>Extra facoltativi</b></summary>

<br>

| Per | Serve |
|---|---|
| Finestra del browser dei sottotitoli | Python 3 e `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Caratteri incorporati nel video, unione di frasi spezzate, tracce non Matroska nel browser dei sottotitoli | `ffmpeg` e `ffprobe` |
| Leggere una parola ad alta voce | `mpv` o `ffplay` nel `PATH` |

Tutti i dettagli per ogni sistema sono in [Installazione](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-it).

</details>

## ⚡ Avvio rapido

1. Avvia mpv. Una piccola **finestra di benvenuto** chiede la **lingua di origine** (quella dei sottotitoli, o `auto`) e la **lingua di destinazione**; poi premi **Fine**.
2. Riproduci un video con sottotitoli e ferma il puntatore su una parola.
3. Premi `Alt+m` in qualsiasi momento per aprire il menu delle impostazioni.

### Tasti predefiniti

| Azione | Tasto |
|---|---|
| Apri il sottotitolo in un sito | `c` |
| Traduzione automatica sì / no | `Alt+t` |
| Traduzione al passaggio del puntatore sì / no | `Alt+h` |
| Modalità dettagliata sì / no | `Alt+d` |
| Menu delle impostazioni | `Alt+m` |
| Browser dei sottotitoli | `Alt+b` |
| Copia il sottotitolo | `Ctrl+Alt+c` |
| Copia traduzione | `Ctrl+Shift+c` |
| Apri una parola in un sito | clic sinistro sulla parola |
| Traduci e apri una frase | `Ctrl` + trascina sulle parole |
| Salva la parola | clic centrale sulla parola |
| Modalità dettagliata: leggi ad alta voce | clic destro sulla parola |

Ogni tasto si può cambiare o disattivare dal menu, in **Scorciatoie**.

## 🔒 Privacy

Il testo dei sottotitoli e le parole indicate vengono inviati al servizio scelto (o restano sul computer con un modello di IA locale). Le chiavi API sono salvate in chiaro in `esh.conf`: non condividere quel file. Dettagli: [Privacy e sicurezza](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-it).

## 📚 Documentazione

Consulta la [wiki di ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-it) per il [riferimento delle impostazioni](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-it), i [servizi di traduzione e la configurazione dell'IA](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-it) e la [risoluzione dei problemi](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-it).

## 🤖 Dichiarazione sull’IA

Questo progetto è stato **scritto interamente da IA** e **testato da persone**. Lo sviluppo è affidato a **Claude**, mentre **ChatGPT** viene usato per correzioni e miglioramenti. Potresti riscontrare qualche imperfezione: se trovi un problema, apri una segnalazione.

## 🙏 Ringraziamenti

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): l’ispirazione per la modalità dettagliata (popup scorrevole multi-dizionario, pronuncia, dizionari offline e parole salvate).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): flashcard e il componente aggiuntivo con cui ESH invia le parole salvate.
- [**PotPlayer**](https://potplayer.tv/): l’ispirazione per lo scorrimento e il browser dei sottotitoli.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): aspetto e scorrimento dei menu sono modellati su di esso.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): idee, pareri e test.

## 📄 Licenza

ESH è software libero con licenza [GNU General Public License v3.0](../../LICENSE).
