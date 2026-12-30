<div align="center">

# Extended Subtitle Helper (ESH) для mpv

**ESH** — плагин для перевода субтитров в [mpv](https://mpv.io) на **Windows, Linux и macOS**. Изучайте языки во время просмотра фильмов, сериалов и аниме.

Наведите курсор на слово, чтобы увидеть его перевод, или включите двуязычные субтитры, чтобы читать оригинал и перевод одновременно. Найдите реплику в браузере субтитров, воспроизведите её снова и создайте карточку Anki со звуком и скриншотом. ESH поддерживает онлайн-сервисы перевода, перевод с помощью ИИ и локальные языковые модели.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · **Русский** · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Перевод при наведении" width="720">

</div>

---

## ✨ Возможности

| | |
|---|---|
| 🖱️ **Перевод при наведении** | Наведите курсор на слово, чтобы увидеть перевод во всплывающей подсказке. Видео может приостанавливаться, пока вы читаете. |
| 📖 **Подробный режим** | Расширенная подсказка по желанию: транскрипция, словарные статьи, определения и примеры. Слово можно прослушать. |
| 💾 **Сохранение слов** | Один щелчок добавляет слово, его переводы и строку субтитров в список в формате TSV, а при желании создаёт и карточку с аудио и скриншотом в Anki. |
| 🔤 **Клик по слову** | Щёлкните по слову, чтобы открыть его в переводчике или словаре (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge и других). |
| ✂️ **Выделение слов** | Удерживайте Ctrl и левую кнопку мыши, проводя курсором по нескольким словам: фраза переводится сразу, а при отпускании кнопки открывается в браузере. |
| 🌐 **Поиск в браузере** | Одна клавиша отправляет текущий субтитр на сайт перевода и ставит видео на паузу, пока вы читаете. |
| 🔁 **Автоперевод** | Каждая строка субтитров переводится по ходу воспроизведения и показывается рядом с оригиналом. |
| 🤖 **Перевод с помощью ИИ** | ChatGPT, Claude, Gemini, DeepSeek и другие, либо модель на вашем компьютере (Ollama, LM Studio). |
| 🎞️ **Подъём субтитров** | Субтитры поднимаются, когда появляется панель воспроизведения, и опускаются, когда она скрывается. Работает с uosc, встроенным OSC mpv, ModernZ и другими. |
| 🗂️ **Браузер субтитров** | Отдельное окно со всеми строками дорожки: следит за воспроизведением, поддерживает поиск, переход к строке двойным щелчком и отображение второго языка рядом. |
| 🎨 **Меню настроек** | Всё настраивается прямо в плеере: несколько тем меню, более 30 цветовых тем и 49 языков интерфейса. |

Перевод при наведении и автоперевод работают внутри плеера без регистрации: сервис по умолчанию (MyMemory) бесплатен и не требует ключа.

## 📸 Скриншоты

| | |
|---|---|
| ![Подробный режим](../../assets/screenshots/detailed-mode.png)<br>**Подробный режим** | ![Выделение слов](../../assets/screenshots/word-selection.png)<br>**Выделение слов** |
| ![Автоперевод](../../assets/screenshots/auto-translation.png)<br>**Автоперевод** | ![Подъём субтитров](../../assets/screenshots/subtitle-slide.png)<br>**Подъём субтитров** |
| ![Браузер субтитров](../../assets/screenshots/subtitle-browser.png)<br>**Браузер субтитров** | ![Меню настроек](../../assets/screenshots/settings-menu.png)<br>**Меню настроек** |
| ![Все настройки в плеере](../../assets/screenshots/settings-menu-hover.png)<br>**Все настройки в плеере** | ![Окно приветствия](../../assets/screenshots/welcome-window.png)<br>**Окно приветствия** |

## 🚀 Установка

Установите **mpv 0.41 или новее**, затем запустите установщик со страницы [выпусков](../../../../releases):

| Система | Скачать | Запуск |
|---|---|---|
| Windows | `install-windows.zip` | дважды щёлкните по `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

В Linux и macOS можно также скачать и запустить установщик одной командой в терминале:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

Установщик находит папку настроек mpv (в Windows также портативный mpv; если их несколько, спрашивает), скачивает новейшую версию ESH и устанавливает её. **Запустите его снова, чтобы обновить**: установщик приводит esh.conf в соответствие с новой версией, сохраняя значения ваших настроек. Перед пересозданием файла он предлагает сделать резервную копию: ваши комментарии и устаревшие настройки удаляются. Установщик использует язык вашей системы (поддерживаются все языки меню) и сообщает, каких дополнительных программ не хватает и как их установить. Обновиться можно и из плеера: **Alt+m, Обновление**. С ключом `--check` (Windows: `-Check`) установщик только проверит обновления. Подробнее в разделе [Установка](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ru).

<details>
<summary><b>Установка вручную</b></summary>

<br>

Скопируйте папки `scripts` и `script-opts` из этого репозитория в папку настроек mpv:

| Система | Папка настроек |
|---|---|
| Windows | `%APPDATA%\mpv\` (или `portable_config` рядом с `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Папка `scripts/esh/` и файл `script-opts/esh.conf` должны сохранить эти имена.

</details>

ESH обращается к сервисам перевода через `curl` (он встроен в Windows 10/11 и macOS; в Linux установите его менеджером пакетов).

<details>
<summary><b>Дополнительные программы</b></summary>

<br>

| Для чего | Что нужно |
|---|---|
| Окно браузера субтитров | Python 3 и `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Встроенные в видео шрифты, объединение разорванных предложений, дорожки из контейнеров, отличных от Matroska, в браузере субтитров | `ffmpeg` и `ffprobe` |
| Озвучивание слов | `mpv` или `ffplay` в `PATH` |

Подробности для каждой системы — в разделе [Установка](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ru).

</details>

## ⚡ Быстрый старт

1. Запустите mpv. Небольшое **окно приветствия** спросит **исходный язык** (язык субтитров или `auto`) и **язык перевода**; затем нажмите **Готово**.
2. Включите видео с субтитрами и задержите указатель на слове.
3. Нажмите `Alt+m` в любой момент, чтобы открыть меню настроек.

### Клавиши по умолчанию

| Действие | Клавиша |
|---|---|
| Открыть субтитр на сайте | `c` |
| Автоперевод вкл. / выкл. | `Alt+t` |
| Перевод при наведении вкл. / выкл. | `Alt+h` |
| Подробный режим вкл. / выкл. | `Alt+d` |
| Меню настроек | `Alt+m` |
| Браузер субтитров | `Alt+b` |
| Копировать субтитр | `Ctrl+Alt+c` |
| Копировать перевод | `Ctrl+Shift+c` |
| Открыть слово на сайте | щелчок левой кнопкой мыши по слову |
| Перевести и открыть фразу | `Ctrl` + выделить слова перетаскиванием |
| Сохранить слово | щелчок средней кнопкой мыши по слову |
| Подробный режим: прослушать | щелчок правой кнопкой мыши по слову |

Любую клавишу можно изменить или отключить в меню в разделе **Клавиши**.

## 🔒 Конфиденциальность

Текст субтитров и слова под указателем отправляются в выбранный вами сервис перевода (или остаются на компьютере при локальной модели ИИ). Ключи API хранятся в `esh.conf` открытым текстом, поэтому не передавайте этот файл. Подробнее: [Конфиденциальность и безопасность](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-ru).

## 📚 Документация

В [документации ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-ru) вы найдёте [справочник настроек](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-ru), [описание сервисов перевода и настройку ИИ](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-ru), а также [устранение неполадок](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-ru).

## 🤖 О роли ИИ

Этот проект **полностью написан ИИ** и **проверен людьми**. За разработку отвечает **Claude**, а **ChatGPT** используется для исправлений и доработок. Возможны отдельные недочёты. Если заметите их, сообщите о проблеме в разделе Issues.

## 🙏 Благодарности

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): послужил источником вдохновения для подробного режима (прокручиваемое окно с несколькими словарями, произношение, офлайн-словари и сохранённые слова).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): карточки для запоминания и дополнение, через которое ESH отправляет сохранённые слова.
- [**PotPlayer**](https://potplayer.tv/): послужил источником вдохновения для подъёма субтитров и браузера субтитров.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): по его образцу созданы оформление и анимация меню.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): идеи, отзывы и тестирование.

## 📄 Лицензия

ESH — свободная программа под лицензией [GNU General Public License v3.0](../../LICENSE).
