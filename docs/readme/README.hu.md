<div align="center">

# Extended Subtitle Helper (ESH) az mpv-hez

Az **ESH** feliratfordító bővítmény az [mpv](https://mpv.io) lejátszóhoz **Windows, Linux és macOS** rendszereken. Használd nyelvtanulásra filmek, sorozatok és animék nézése közben.

Tartsd az egérmutatót egy szón, hogy lásd a fordítását, vagy kapcsold be a kétnyelvű feliratot az eredeti és a fordítás együttes olvasásához. Keress egy feliratsort a feliratböngészőben, játszd le újra, és készíts hozzá Anki-kártyát hanggal és képernyőképpel. Az ESH támogatja az online fordítószolgáltatásokat, az MI-alapú fordítást és a helyi nyelvi modelleket.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · **Magyar** · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>MI fordította; az angol README az irányadó.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Fordítás rámutatáskor" width="720">

</div>

---

## ✨ Funkciók

| | |
|---|---|
| 🖱️ **Fordítás rámutatáskor** | Tartsd a mutatót egy szón, és egy felugró ablak mutatja a fordítását. Olvasás közben a videó megállhat. |
| 📖 **Részletes mód** | Választható, gazdagabb ablak: kiejtés, szótári szócikkek, meghatározások, példák. A szó felolvastatható. |
| 💾 **Szavak mentése** | Egy kattintás a szót, fordításait és a feliratsort TSV listához adja, és ha kéred, hanggal és képernyőképpel ellátott Anki-kártyát is készít. |
| 🔤 **Click-a-Word** | Kattints egy szóra, hogy fordítóban vagy szótárban nyisd meg (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge és mások). |
| ✂️ **Szókijelölés** | Ctrl-t nyomva húzd végig több szón a kifejezés azonnali fordításához; elengedve böngészőben nyílik meg. |
| 🌐 **Keresés a böngészőben** | Egy billentyű fordítóoldalra küldi az aktuális feliratot, és olvasás közben megállítja a videót. |
| 🔁 **Automatikus fordítás** | Minden feliratot lejátszás közben lefordít, és az eredeti mellett mutat. |
| 🤖 **MI-fordítás** | Használd a ChatGPT-t, a Claude-ot, a Geminit, a DeepSeeket vagy más szolgáltatót, illetve a saját gépeden futó modellt (Ollama, LM Studio). |
| 🎞️ **Feliratcsúsztatás** | A felirat felemelkedik, amikor megjelenik a lejátszósáv, és leereszkedik, amikor eltűnik. Működik az uosc, az mpv saját OSC-je, a ModernZ és mások mellett. |
| 🗂️ **Feliratböngésző** | Külön ablak a sáv összes sorával: követi a lejátszást, keres, dupla kattintásra odaugrik, és egy második nyelvet is mutat mellette. |
| 🎨 **Beállítások menü** | Minden a lejátszóban állítható: több menütéma, 30-nál több színtéma és 49 felületnyelv. |

A rámutatásos és az automatikus fordítás közvetlenül a lejátszóban, fiók nélkül működik: az alapértelmezett szolgáltatás (MyMemory) ingyenes, kulcs nem kell.

## 📸 Képernyőképek

| | |
|---|---|
| ![Részletes mód](../../assets/screenshots/detailed-mode.png)<br>**Részletes mód** | ![Szókijelölés](../../assets/screenshots/word-selection.png)<br>**Szókijelölés** |
| ![Automatikus fordítás](../../assets/screenshots/auto-translation.png)<br>**Automatikus fordítás** | ![Feliratcsúsztatás](../../assets/screenshots/subtitle-slide.png)<br>**Feliratcsúsztatás** |
| ![Feliratböngésző](../../assets/screenshots/subtitle-browser.png)<br>**Feliratböngésző** | ![Beállítások menü](../../assets/screenshots/settings-menu.png)<br>**Beállítások menü** |
| ![Minden beállítás a lejátszóban](../../assets/screenshots/settings-menu-hover.png)<br>**Minden beállítás a lejátszóban** | ![Üdvözlőablak](../../assets/screenshots/welcome-window.png)<br>**Üdvözlőablak** |

## 🚀 Telepítés

Telepítsd az **mpv 0.41 vagy újabb** változatát, majd használd a telepítőt a [Releases](../../../../releases) oldalról:

| Rendszer | Letöltés | Futtatás |
|---|---|---|
| Windows | `install-windows.zip` | dupla kattintás a `.bat` fájlra |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Linuxon és macOS-en egyetlen terminálparanccsal is letöltheted és futtathatod a telepítőt:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

A telepítő megkeresi az mpv beállítómappáját (Windowson a hordozható mpv-t is; ha több van, megkérdezi), letölti a legújabb ESH-t és telepíti. **Frissítéshez futtasd újra**; a telepítő a meglévő beállításértékeid megőrzésével naprakésszé teszi az esh.conf fájlt. A fájl újraépítése előtt biztonsági másolatot ajánl fel, mivel a saját megjegyzések és az elavult beállítások törlődnek. A rendszered nyelvén jelenik meg (a menü összes nyelvét támogatja), és jelzi, mely választható programok hiányoznak és hogyan telepíthetők. A lejátszóból is frissíthetsz: **Alt+m, Frissítés**. A `--check` (Windows: `-Check`) kapcsolóval csak frissítést keres. Bővebben: [Telepítés](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-hu).

<details>
<summary><b>Kézi telepítés</b></summary>

<br>

Másold a tároló `scripts` és `script-opts` mappáját az mpv beállítómappájába:

| Rendszer | Beállítómappa |
|---|---|
| Windows | `%APPDATA%\mpv\` (vagy `portable_config` az `mpv.exe` mellett) |
| Linux / macOS | `~/.config/mpv/` |

A `scripts/esh/` mappa és a `script-opts/esh.conf` neve nem változhat.

</details>

Az ESH a `curl` programmal éri el a fordítószolgáltatásokat (Windows 10/11-ben és macOS-ben benne van; Linuxon a csomagkezelővel telepítsd).

<details>
<summary><b>Választható kiegészítők</b></summary>

<br>

| Mihez | Mi kell |
|---|---|
| A feliratböngésző ablaka | Python 3 és `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Videóba ágyazott betűtípusok, szétvágott mondatok összefűzése, nem Matroska sávok a feliratböngészőben | `ffmpeg` és `ffprobe` |
| Szó felolvasása | `mpv` vagy `ffplay` a `PATH`-on |

A rendszerenkénti részletek: [Telepítés](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-hu).

</details>

## ⚡ Gyors kezdés

1. Indítsd el az mpv-t. Egy kis **üdvözlőablak** megkérdezi a **forrásnyelvet** (a felirat nyelve, vagy `auto`) és a **célnyelvet**; aztán nyomd meg: **Kész**.
2. Játssz le egy feliratos videót, és tartsd a mutatót egy szón.
3. A beállítások menüt bármikor megnyithatod: `Alt+m`.

### Alapértelmezett billentyűk

| Művelet | Billentyű |
|---|---|
| Felirat megnyitása weboldalon | `c` |
| Automatikus fordítás be / ki | `Alt+t` |
| Fordítás rámutatáskor be / ki | `Alt+h` |
| Részletes mód be / ki | `Alt+d` |
| Beállítások menü | `Alt+m` |
| Feliratböngésző | `Alt+b` |
| Felirat másolása | `Ctrl+Alt+c` |
| Fordítás másolása | `Ctrl+Shift+c` |
| Szó megnyitása weboldalon | bal kattintás a szón |
| Kifejezés fordítása és megnyitása | `Ctrl` + húzás a szavakon |
| Szó mentése | középső kattintás a szón |
| Részletes mód: felolvasás | jobb kattintás a szón |

Minden billentyű módosítható vagy kikapcsolható a menü **Billentyűparancsok** részében.

## 🔒 Adatvédelem

A feliratszöveg és az egérmutató alatti szavak a választott fordítószolgáltatáshoz kerülnek (helyi MI-modellel a gépeden maradnak). Az API-kulcsok sima szövegként vannak az `esh.conf` fájlban, ezért ne oszd meg. Részletek: [Adatvédelem és biztonság](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-hu).

## 📚 Dokumentáció

Az [ESH wikijében](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-hu) megtalálod a [beállítások leírását](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-hu), a [fordítószolgáltatásokat és az MI beállítását](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-hu), valamint a [hibaelhárítási útmutatót](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-hu).

## 🤖 MI-nyilatkozat

A projektet **teljes egészében MI írta**, és **emberek tesztelték**. A fejlesztést **Claude** végzi, a javításokhoz és finomításhoz pedig **ChatGPT-t** használnak. Előfordulhatnak hibák; ha találsz, nyiss issue-t.

## 🙏 Köszönet

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): a részletes mód ihletője (görgethető, többszótáras ablak, kiejtés, offline szótárak és mentett szavak).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): tanulókártyák és a kiegészítő, amelyen át az ESH a mentett szavakat küldi.
- [**PotPlayer**](https://potplayer.tv/): a feliratcsúsztatás és a feliratböngésző ihletője.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): a menük kinézete és csúszása ennek mintájára készült.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): ötletek, visszajelzés és tesztelés.

## 📄 Licenc

Az ESH szabad szoftver, licence: [GNU General Public License v3.0](../../LICENSE).
