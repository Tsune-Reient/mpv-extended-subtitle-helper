<div align="center">

# Extended Subtitle Helper (ESH) para sa mpv

**ESH** ay plugin sa pagsasalin ng subtitle para sa [mpv](https://mpv.io) sa **Windows, Linux at macOS**. Gamitin ito upang matuto ng mga wika habang nanonood ng pelikula, serye sa TV at anime.

Itutok ang pointer sa isang salita upang makita ang salin nito, o paganahin ang dalawang subtitle upang mabasa nang magkasabay ang orihinal at ang salin. Hanapin ang isang linya sa browser ng subtitle, ulitin ito, at gumawa ng Anki flashcard na may audio at screenshot. Sinusuportahan ng ESH ang mga online na serbisyo ng pagsasalin, pagsasaling gamit ang AI at mga lokal na language model.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · **Filipino** · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Salin kapag itinutok ang pointer sa mpv" width="720">

</div>

---

## ✨ Mga tampok

| | |
|---|---|
| 🖱️ **Salin kapag itinutok ang pointer** | Itutok ang pointer sa salita upang ipakita sa popup ang salin nito. Maaaring ma-pause ang video habang nagbabasa ka. |
| 📖 **Detalyadong mode** | Opsiyonal na mas kumpletong popup: ponetika, mga entry sa diksiyonaryo, kahulugan at halimbawa. Pakinggan ang pagbigkas ng salita. |
| 💾 **Pag-save ng mga salita** | Sa isang click, maidaragdag ang salita, mga salin nito at ang buong linya ng subtitle sa listahang TSV, at kung nais mo, isang card na may audio at screenshot sa Anki. |
| 🔤 **Click-a-Word** | I-click ang salita upang buksan ito sa tagasalin o diksiyonaryo (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge at iba pa). |
| ✂️ **Pagpili ng salita** | Pindutin nang matagal ang Ctrl at hilahin ang pointer sa ilang salita upang isalin ang parirala habang pumipili, pagkatapos ay bitawan upang buksan ito sa browser. |
| 🌐 **Maghanap sa browser** | Isang key ang nagpapadala sa kasalukuyang subtitle sa website ng pagsasalin at nagpa-pause ng video habang nagbabasa ka. |
| 🔁 **Awtomatikong pagsasalin** | Isinasalin ang bawat subtitle habang pinatutugtog at ipinapakita sa tabi ng orihinal. |
| 🤖 **Pagsasaling gamit ang AI** | Gumamit ng ChatGPT, Claude, Gemini, DeepSeek at iba pa, o modelong tumatakbo sa sarili mong computer (Ollama, LM Studio). |
| 🎞️ **Pagdulas ng subtitle** | Tumataas ang mga subtitle paglitaw ng playback bar at bumababa kapag natago ito. Gumagana sa uosc, sariling OSC ng mpv, ModernZ at iba pa. |
| 🗂️ **Browser ng subtitle** | Hiwalay na window na naglilista ng bawat linya sa track: sumusunod sa playback, naghahanap, lumilipat sa posisyon kapag nag-double-click, at nagpapakita ng ikalawang wika sa tabi ng una. |
| 🎨 **Menu ng mga setting** | Lahat ay naitatakda sa loob mismo ng player: ilang tema ng menu, mahigit 30 tema ng kulay at 49 wika ng interface. |

Gumagana ang salin kapag itinutok ang pointer at awtomatikong pagsasalin sa loob ng player nang walang account: libre ang default na serbisyo (MyMemory) at hindi kailangan ng key.

## 📸 Mga screenshot

| | |
|---|---|
| ![Detalyadong mode](../../assets/screenshots/detailed-mode.png)<br>**Detalyadong mode** | ![Pagpili ng salita](../../assets/screenshots/word-selection.png)<br>**Pagpili ng salita** |
| ![Awtomatikong pagsasalin](../../assets/screenshots/auto-translation.png)<br>**Awtomatikong pagsasalin** | ![Pagdulas ng subtitle](../../assets/screenshots/subtitle-slide.png)<br>**Pagdulas ng subtitle** |
| ![Browser ng subtitle](../../assets/screenshots/subtitle-browser.png)<br>**Browser ng subtitle** | ![Menu ng mga setting](../../assets/screenshots/settings-menu.png)<br>**Menu ng mga setting** |
| ![Submenu ng mga setting](../../assets/screenshots/settings-menu-hover.png)<br>**Lahat ng opsiyon sa player** | ![Welcome window](../../assets/screenshots/welcome-window.png)<br>**Welcome window** |

## 🚀 Pag-install

I-install ang **mpv 0.41 o mas bago**, pagkatapos ay gamitin ang installer mula sa pahina ng [mga release](../../../../releases):

| System | I-download | Patakbuhin |
|---|---|---|
| Windows | `install-windows.zip` | i-double-click ang `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Sa Linux at macOS, maaari mo ring i-download at patakbuhin ang installer gamit ang iisang command sa terminal:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

Hinahanap ng installer ang config folder ng mpv (sa Windows, pati ang portable mpv, at nagtatanong kung marami), dina-download ang pinakabagong ESH at ini-install ito. **Patakbuhin muli anumang oras upang mag-update**; ina-update ng installer ang esh.conf habang pinananatili ang kasalukuyan mong mga halaga ng setting. Nag-aalok ito ng backup bago muling buuin ang file, dahil inaalis ang mga custom na komento at lumang setting. Gumagamit ito ng wika ng iyong system (lahat ng wika ng menu), at ipinapaalam kung aling mga opsiyonal na programa ang nawawala at kung paano i-install ang mga ito. Maaari ka ring mag-update mula sa player: **Alt+m, Update**. Idagdag ang `--check` (Windows: `-Check`) sa installer kung nais mo lamang magsuri ng update. Higit pa sa [Pag-install](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-fil).

<details>
<summary><b>Manu-manong pag-install</b></summary>

<br>

Kopyahin ang mga folder na `scripts` at `script-opts` mula sa repository na ito patungo sa config folder ng mpv:

| System | Config folder |
|---|---|
| Windows | `%APPDATA%\mpv\` (o `portable_config` sa tabi ng `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Dapat panatilihin ang mga pangalang `scripts/esh/` at `script-opts/esh.conf`.

</details>

Tumatawag ang ESH sa `curl` upang maabot ang mga serbisyo ng pagsasalin (built-in sa Windows 10/11 at macOS; sa Linux, i-install ito gamit ang package manager mo).

<details>
<summary><b>Mga opsiyonal na karagdagan</b></summary>

<br>

| Para sa | Kailangan mo |
|---|---|
| Window ng Browser ng subtitle | Python 3 at `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Mga font na naka-embed sa video, pagsasama ng mga hating pangungusap, mga track na hindi Matroska sa Browser ng subtitle | `ffmpeg` at `ffprobe` |
| Pagbigkas ng salita | `mpv` o `ffplay` sa iyong `PATH` |

Nasa [Pag-install](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-fil) ang buong detalye para sa bawat system.

</details>

## ⚡ Mabilis na pagsisimula

1. Simulan ang mpv. Itatanong ng maliit na **welcome window** ang iyong **Pinagmumulang wika** (wika ng subtitle, o `auto`) at **Target na wika**, pagkatapos ay pindutin ang **Tapos na**.
2. Magpatugtog ng video na may subtitle at itutok ang pointer sa isang salita.
3. Pindutin ang `Alt+m` anumang oras upang buksan ang menu ng mga setting.

### Mga default na key

| Aksiyon | Key |
|---|---|
| Buksan ang subtitle sa website | `c` |
| I-on/i-off ang awtomatikong pagsasalin | `Alt+t` |
| I-on/i-off ang salin kapag itinutok ang pointer | `Alt+h` |
| I-on/i-off ang detalyadong mode | `Alt+d` |
| Menu ng mga setting | `Alt+m` |
| Browser ng subtitle | `Alt+b` |
| Kopyahin ang subtitle | `Ctrl+Alt+c` |
| Kopyahin ang salin | `Ctrl+Shift+c` |
| Buksan ang salita sa website | kaliwang click sa salita |
| Isalin at buksan ang parirala | `Ctrl` + hilahin ang pointer sa mga salita |
| I-save ang salita | gitnang click sa salita |
| Detalyadong mode: pagbigkas | kanang click sa salita |

Maaaring palitan o i-off ang bawat key sa menu sa ilalim ng **Mga keybinding**.

## 🔒 Privacy

Ipinapadala ang teksto ng subtitle at mga salitang tinutukan sa pinili mong serbisyo ng pagsasalin (o nananatili sa computer mo kung lokal ang modelong AI). Nakaimbak ang mga API key sa `esh.conf` bilang plain text, kaya huwag ibahagi ang file na iyon. Mga detalye: [Privacy at seguridad](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-fil).

## 📚 Dokumentasyon

Bisitahin ang [Wiki ng ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-fil) para sa [sanggunian sa mga setting](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-fil), [mga serbisyo ng pagsasalin at pag-set up ng AI](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-fil), at [pag-troubleshoot](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-fil).

## 🤖 Pagsisiwalat tungkol sa AI

Ang proyektong ito ay **buong isinulat ng AI**. Ang **Claude** ang namahala sa pagbuo, at ginamit ang **ChatGPT** para sa mga pagwawasto at pagpapahusay. **Sinubok ito ng mga tao**. Maaaring may ilang pagkukulang paminsan-minsan; mangyaring magbukas ng issue sa GitHub kung may mapansin ka.

## 🙏 Mga pagkilala

- [**interSubs**](https://github.com/oltodosel/interSubs) ni oltodosel: inspirasyon ng Detalyadong mode (scrollable na popup na may maraming diksiyonaryo, pagbigkas, offline na diksiyonaryo at mga naka-save na salita).
- [**Anki**](https://apps.ankiweb.net/) at [**AnkiConnect**](https://github.com/FooSoft/anki-connect): mga flashcard at ang add-on na dinaraanan ng mga salitang sine-save ng ESH.
- [**PotPlayer**](https://potplayer.tv/): inspirasyon ng Pagdulas ng subtitle at Browser ng subtitle.
- [**uosc**](https://github.com/tomasklaen/uosc) ni tomasklaen: dito hinango ang hitsura at pagdulas ng mga menu.
- [**rootBrz**](https://github.com/rootBrz) at [**mdawec**](https://github.com/mdawec): mga ideya, feedback at pagsubok.

## 📄 Lisensiya

Ang ESH ay libreng software, na inilabas sa ilalim ng [GNU General Public License v3.0](../../LICENSE).
