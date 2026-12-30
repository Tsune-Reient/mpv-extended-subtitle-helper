<div align="center">

# Extended Subtitle Helper (ESH) за mpv

**ESH** је додатак за превођење титлова за [mpv](https://mpv.io) на системима **Windows, Linux и macOS**. Учите језике док гледате филмове, серије и аниме.

Задржите показивач изнад речи да бисте видели њен превод или укључите двојезичне титлове и читајте оригинал и превод заједно. Пронађите ред у прегледачу титлова, поново га репродукујте и направите Anki картицу за учење са звуком и снимком екрана. ESH подржава онлајн сервисе за превођење, превођење помоћу вештачке интелигенције и локалне језичке моделе.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · **Српски** · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>Преведено уз помоћ вештачке интелигенције; меродаван је енглески README.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Превођење при преласку мишем у mpv-у" width="720">

</div>

---

## ✨ Функције

| | |
|---|---|
| 🖱️ **Превођење при преласку мишем** | Задржите показивач изнад речи и искачући прозор ће приказати њен превод. Видео може да се паузира док читате. |
| 📖 **Детаљни режим** | Необавезан, садржајнији искачући прозор: фонетика, речничке одреднице, дефиниције и примери. Послушајте изговор речи. |
| 💾 **Чување речи** | Један клик додаје реч, преводе и ред титла у TSV списак, а по жељи и картицу са звуком и снимком екрана у Anki. |
| 🔤 **Клик на реч** | Кликните на реч да бисте је отворили у преводиоцу или речнику (Google, DeepL, Linguee, Викиречник, Oxford, Cambridge и други). |
| ✂️ **Избор речи** | Држите Ctrl и превуците преко више речи за превод израза током избора, а затим отпустите дугме да бисте га отворили у прегледачу. |
| 🌐 **Претрага у прегледачу** | Један тастер шаље тренутни титл на веб-сајт за превођење и паузира видео док читате. |
| 🔁 **Аутоматско превођење** | Сваки титл се преводи док се репродукује и приказује поред оригинала. |
| 🤖 **AI превођење** | Користите ChatGPT, Claude, Gemini, DeepSeek и друге или модел на свом рачунару (Ollama, LM Studio). |
| 🎞️ **Клизање титлова** | Титлови се подижу када се појави трака репродукције и спуштају када се сакрије. Ради са uosc-ом, уграђеним OSC-ом mpv-а, ModernZ-ом и другим интерфејсима. |
| 🗂️ **Прегледач титлова** | Засебан прозор приказује све редове стазе: прати репродукцију, претражује, прелази на ред двоструким кликом и приказује други језик упоредо. |
| 🎨 **Мени подешавања** | Све се подешава у плејеру: више тема менија, преко 30 тема боја и 49 језик интерфејса. |

Превођење при преласку мишем и аутоматско превођење раде у самом плејеру и не захтевају налог: подразумевани сервис (MyMemory) је бесплатан и не захтева кључ.

## 📸 Снимци екрана

| | |
|---|---|
| ![Детаљни режим](../../assets/screenshots/detailed-mode.png)<br>**Детаљни режим** | ![Избор речи](../../assets/screenshots/word-selection.png)<br>**Избор речи** |
| ![Аутоматско превођење](../../assets/screenshots/auto-translation.png)<br>**Аутоматско превођење** | ![Клизање титлова](../../assets/screenshots/subtitle-slide.png)<br>**Клизање титлова** |
| ![Прегледач титлова](../../assets/screenshots/subtitle-browser.png)<br>**Прегледач титлова** | ![Мени подешавања](../../assets/screenshots/settings-menu.png)<br>**Мени подешавања** |
| ![Подмени подешавања](../../assets/screenshots/settings-menu-hover.png)<br>**Све опције у плејеру** | ![Прозор добродошлице](../../assets/screenshots/welcome-window.png)<br>**Прозор добродошлице** |

## 🚀 Инсталација

Инсталирајте **mpv 0.41 или новији**, а затим користите инсталатер са странице [Издања](../../../../releases):

| Систем | Преузми | Покрени |
|---|---|---|
| Windows | `install-windows.zip` | двапут кликните на `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

На Linux-у и macOS-у можете и преузети и покренути инсталатер једном командом у терминалу:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

Инсталатер проналази фасциклу подешавања mpv-а (на Windows-у и преносиви mpv, а ако их има више, пита вас), преузима најновији ESH и инсталира га. **Поново га покрените кад год желите да ажурирате**; инсталатер освежава esh.conf уз задржавање постојећих вредности подешавања. Нуди резервну копију пре обнове датотеке, јер се прилагођени коментари и застарела подешавања уклањају. Користи језик вашег система (све језике менија) и обавештава вас који необавезни програми недостају и како да их инсталирате. Можете ажурирати и из плејера: **Alt+m, Ажурирање**. Додајте `--check` (Windows: `-Check`) инсталатеру да бисте само проверили ажурирања. Више у [Инсталацији](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-sr).

<details>
<summary><b>Ручна инсталација</b></summary>

<br>

Копирајте фасцикле `scripts` и `script-opts` из овог спремишта у фасциклу подешавања mpv-а:

| Систем | Фасцикла подешавања |
|---|---|
| Windows | `%APPDATA%\mpv\` (или `portable_config` поред `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Фасцикла `scripts/esh/` и датотека `script-opts/esh.conf` морају задржати ове називе.

</details>

ESH позива `curl` за приступ сервисима за превођење (уграђен у Windows 10/11 и macOS; на Linux-у га инсталирајте менаџером пакета).

<details>
<summary><b>Необавезни додаци</b></summary>

<br>

| За | Потребно |
|---|---|
| Прозор прегледача титлова | Python 3 и `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Фонтове уграђене у видео, спајање подељених реченица и стазе ван Matroska формата у прегледачу титлова | `ffmpeg` и `ffprobe` |
| Изговор речи наглас | `mpv` или `ffplay` на вашем `PATH` |

Сви детаљи за сваки систем налазе се у [Инсталацији](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-sr).

</details>

## ⚡ Брзи почетак

1. Покрените mpv. Мали **прозор добродошлице** тражи ваш **изворни језик** (језик титлова или `auto`) и ваш **циљни језик**, а затим притисните **Готово**.
2. Репродукујте видео са титловима и задржите показивач изнад речи.
3. Притисните `Alt+m` у било ком тренутку да отворите мени подешавања.

### Подразумевани тастери

| Радња | Тастер |
|---|---|
| Отвори титл на веб-сајту | `c` |
| Укључи/искључи аутоматско превођење | `Alt+t` |
| Укључи/искључи превођење при преласку мишем | `Alt+h` |
| Укључи/искључи детаљни режим | `Alt+d` |
| Мени подешавања | `Alt+m` |
| Прегледач титлова | `Alt+b` |
| Копирај титл | `Ctrl+Alt+c` |
| Копирај превод | `Ctrl+Shift+c` |
| Отвори реч на веб-сајту | леви клик на реч |
| Преведи и отвори израз | `Ctrl` + превлачење преко речи |
| Сачувај реч | средњи клик на реч |
| Детаљни режим: изговори наглас | десни клик на реч |

Сваки тастер можете променити или искључити у менију под **Пречице**.

## 🔒 Приватност

Текст титлова и речи испод показивача шаљу се изабраном сервису за превођење (или остају на вашем рачунару када користите локални AI модел). API кључеви се чувају у `esh.conf` као обичан текст, па немојте делити ту датотеку. Детаљи: [Приватност и безбедност](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-sr).

## 📚 Документација

Посетите [ESH вики](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-sr) за [преглед подешавања](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-sr), [сервисе за превођење и подешавање AI-ја](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-sr) и [решавање проблема](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-sr).

## 🤖 О употреби вештачке интелигенције

Овај пројекат је **у потпуности написала вештачка интелигенција**: **Claude** је обављао развој, а **ChatGPT** је коришћен за исправке и усавршавање. **Тестирали су га људи**. Очекујте понеку несавршеност и отворите пријаву проблема ако је пронађете.

## 🙏 Захвалнице

- [**interSubs**](https://github.com/oltodosel/interSubs) аутора oltodosel: инспирација за детаљни режим (помични искачући прозор са више речника, изговор, речници ван мреже и сачуване речи).
- [**Anki**](https://apps.ankiweb.net/) и [**AnkiConnect**](https://github.com/FooSoft/anki-connect): картице за учење и додатак преко којег ESH шаље сачуване речи.
- [**PotPlayer**](https://potplayer.tv/): инспирација за клизање титлова и прегледач титлова.
- [**uosc**](https://github.com/tomasklaen/uosc) аутора tomasklaen: изглед и клизање менија направљени су по узору на њега.
- [**rootBrz**](https://github.com/rootBrz) и [**mdawec**](https://github.com/mdawec): идеје, повратне информације и тестирање.

## 📄 Лиценца

ESH је слободан софтвер, објављен под лиценцом [GNU General Public License v3.0](../../LICENSE).
