<div align="center">

# Extended Subtitle Helper (ESH) для mpv

**ESH** — плагін перекладу субтитрів для [mpv](https://mpv.io) у **Windows, Linux та macOS**. Вивчайте мови під час перегляду фільмів, серіалів та аніме.

Наведіть вказівник на слово, щоб побачити його переклад, або ввімкніть двомовні субтитри, щоб читати оригінал і переклад одночасно. Знайдіть репліку в переглядачі субтитрів, відтворіть її знову та створіть картку Anki з аудіо й знімком екрана. ESH підтримує онлайн-сервіси перекладу, переклад за допомогою ШІ та локальні мовні моделі.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · **Українська** · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>Перекладено за допомогою ШІ; основною є англійська версія README.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Переклад при наведенні" width="720">

</div>

---

## ✨ Можливості

| | |
|---|---|
| 🖱️ **Переклад при наведенні** | Затримайте вказівник на слові, і у спливному вікні з’явиться переклад. Відео може ставати на паузу, поки ви читаєте. |
| 📖 **Режим «Докладно»** | Необов’язкове розширене вікно: транскрипція, словникові статті, визначення, приклади. Слово можна прослухати. |
| 💾 **Збереження слів** | Одне клацання додає слово, його переклади та рядок субтитрів до TSV-списку, а за бажанням і картку з аудіо та знімком екрана в Anki. |
| 🔤 **Click-a-Word** | Клацніть слово, щоб відкрити його в перекладачі чи словнику (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge та інших). |
| ✂️ **Виділення слів** | Утримуйте Ctrl і проведіть по кількох словах: фраза перекладається наживо, а після відпускання відкривається в браузері. |
| 🌐 **Пошук у браузері** | Одна клавіша надсилає поточний субтитр на сайт перекладу й ставить відео на паузу, поки ви читаєте. |
| 🔁 **Автопереклад** | Кожен субтитр перекладається під час відтворення й показується поруч з оригіналом. |
| 🤖 **Переклад за допомогою ШІ** | ChatGPT, Claude, Gemini, DeepSeek та інші або модель на вашому комп’ютері (Ollama, LM Studio). |
| 🎞️ **Ковзання субтитрів** | Субтитри піднімаються, коли з’являється панель відтворення, і опускаються, коли вона ховається. Працює з uosc, вбудованим OSC mpv, ModernZ та іншими. |
| 🗂️ **Переглядач субтитрів** | Окреме вікно з усіма репліками доріжки: стежить за відтворенням, дає змогу шукати репліки, переходити до них подвійним клацанням і показувати другу мову поруч. |
| 🎨 **Меню налаштувань** | Усе налаштовується прямо в плеєрі: кілька тем меню, понад 30 колірних тем і 49 мов інтерфейсу. |

Переклад при наведенні та автопереклад працюють у плеєрі без облікового запису: типовий сервіс (MyMemory) безкоштовний й не потребує ключа.

## 📸 Знімки екрана

| | |
|---|---|
| ![Режим «Докладно»](../../assets/screenshots/detailed-mode.png)<br>**Режим «Докладно»** | ![Виділення слів](../../assets/screenshots/word-selection.png)<br>**Виділення слів** |
| ![Автопереклад](../../assets/screenshots/auto-translation.png)<br>**Автопереклад** | ![Ковзання субтитрів](../../assets/screenshots/subtitle-slide.png)<br>**Ковзання субтитрів** |
| ![Переглядач субтитрів](../../assets/screenshots/subtitle-browser.png)<br>**Переглядач субтитрів** | ![Меню налаштувань](../../assets/screenshots/settings-menu.png)<br>**Меню налаштувань** |
| ![Усі параметри в плеєрі](../../assets/screenshots/settings-menu-hover.png)<br>**Усі параметри в плеєрі** | ![Вікно привітання](../../assets/screenshots/welcome-window.png)<br>**Вікно привітання** |

## 🚀 Встановлення

Установіть **mpv 0.41 або новіший**, а потім скористайтеся інсталятором зі сторінки [Releases](../../../../releases):

| Система | Завантажити | Запуск |
|---|---|---|
| Windows | `install-windows.zip` | двічі клацніть `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

У Linux і macOS можна також завантажити й запустити інсталятор однією командою в терміналі:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

Інсталятор знаходить теку налаштувань mpv (у Windows також портативний mpv; якщо їх кілька, запитує), завантажує найновішу версію ESH і встановлює її. **Запустіть його знову, щоб оновити**: інсталятор оновлює структуру esh.conf, зберігаючи поточні значення параметрів. Перед перебудовою файлу він пропонує створити резервну копію, оскільки власні коментарі та застарілі параметри видаляються. Він використовує мову вашої системи (підтримуються всі мови меню), повідомляє, яких необов’язкових програм бракує, і пояснює, як їх установити. Оновитися можна й із плеєра: **Alt+m, Оновлення**. З ключем `--check` (Windows: `-Check`) інсталятор лише перевірить оновлення. Докладніше в розділі [Встановлення](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-uk).

<details>
<summary><b>Встановлення вручну</b></summary>

<br>

Скопіюйте теки `scripts` і `script-opts` із цього репозиторію в теку налаштувань mpv:

| Система | Тека налаштувань |
|---|---|
| Windows | `%APPDATA%\mpv\` (або `portable_config` поруч із `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Тека `scripts/esh/` і файл `script-opts/esh.conf` мають зберегти ці назви.

</details>

ESH звертається до сервісів перекладу через `curl` (він є у Windows 10/11 та macOS; у Linux установіть його менеджером пакунків).

<details>
<summary><b>Додаткові програми</b></summary>

<br>

| Для чого | Що потрібно |
|---|---|
| Вікно переглядача субтитрів | Python 3 і `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Вбудовані у відео шрифти, об’єднання розділених речень, доріжки не у форматі Matroska в переглядачі субтитрів | `ffmpeg` і `ffprobe` |
| Читання слова вголос | `mpv` або `ffplay` у `PATH` |

Подробиці для кожної системи — у розділі [Встановлення](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-uk).

</details>

## ⚡ Швидкий старт

1. Запустіть mpv. Невелике **вікно привітання** запитає **мову оригіналу** (мову субтитрів або `auto`) та **мову перекладу**; потім натисніть **Готово**.
2. Увімкніть відео із субтитрами й затримайте вказівник на слові.
3. Натисніть `Alt+m` будь-коли, щоб відкрити меню налаштувань.

### Типові клавіші

| Дія | Клавіша |
|---|---|
| Відкрити субтитр на сайті | `c` |
| Автопереклад увімк. / вимк. | `Alt+t` |
| Переклад при наведенні увімк. / вимк. | `Alt+h` |
| Режим «Докладно» увімк. / вимк. | `Alt+d` |
| Меню налаштувань | `Alt+m` |
| Переглядач субтитрів | `Alt+b` |
| Копіювати субтитр | `Ctrl+Alt+c` |
| Копіювати переклад | `Ctrl+Shift+c` |
| Відкрити слово на сайті | клацання слова лівою кнопкою миші |
| Перекласти й відкрити фразу | `Ctrl` + провести по словах |
| Зберегти слово | клацання слова середньою кнопкою миші |
| Режим «Докладно»: прослухати | клацання слова правою кнопкою миші |

Кожну клавішу можна змінити або вимкнути в меню в розділі **Прив'язки клавіш**.

## 🔒 Конфіденційність

Текст субтитрів і слова під вказівником надсилаються до вибраного сервісу перекладу (або лишаються на комп’ютері з локальною моделлю ШІ). Ключі API зберігаються в `esh.conf` відкритим текстом, тож не діліться цим файлом. Докладніше: [Конфіденційність і безпека](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-uk).

## 📚 Документація

Відвідайте [вікі ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-uk), де є [довідник налаштувань](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-uk), [сервіси перекладу та налаштування ШІ](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-uk) й [усунення несправностей](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-uk).

## 🤖 Про участь ШІ

Цей проєкт **повністю написаний ШІ** та **перевірений людьми**. Розробка ведеться за допомогою **Claude**, а **ChatGPT** використовується для виправлень і вдосконалення. Можливі недоліки; якщо знайдете їх, повідомте про проблему в GitHub Issues.

## 🙏 Подяки

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): надихнув режим «Докладно» (прокручуване вікно з кількома словниками, вимова, офлайн-словники та збережені слова).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): картки для запам’ятовування та додаток, через який ESH надсилає збережені слова.
- [**PotPlayer**](https://potplayer.tv/): надихнув ковзання субтитрів і переглядач субтитрів.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): за його зразком зроблено вигляд і анімацію меню.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): ідеї, відгуки та тестування.

## 📄 Ліцензія

ESH — вільна програма за ліцензією [GNU General Public License v3.0](../../LICENSE).
