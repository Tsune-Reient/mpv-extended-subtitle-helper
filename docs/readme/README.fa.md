<div align="center">

# Extended Subtitle Helper (ESH) برای mpv

**ESH** افزونهٔ ترجمهٔ زیرنویس برای [mpv](https://mpv.io) در **Windows، Linux و macOS** است. هنگام تماشای فیلم، سریال و انیمه زبان بیاموزید.

نشانگر را روی واژه‌ای قرار دهید تا ترجمهٔ آن را ببینید، یا زیرنویس دوزبانه را روشن کنید تا متن اصلی و ترجمه را هم‌زمان بخوانید. سطر دلخواه را در مرورگر زیرنویس پیدا کنید، دوباره پخش کنید و کارت Anki همراه با صدا و تصویر صفحه بسازید. ESH از سرویس‌های ترجمهٔ آنلاین، ترجمه با هوش مصنوعی و مدل‌های زبانی محلی پشتیبانی می‌کند.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · **فارسی** · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="ترجمه با قرار دادن نشانگر در mpv" width="720">

</div>

---

## ✨ قابلیت‌ها

| | |
|---|---|
| 🖱️ **ترجمه با قرار دادن نشانگر** | نشانگر را روی واژه‌ای قرار دهید تا ترجمهٔ آن در پنجرهٔ بازشو نمایش داده شود. ویدیو می‌تواند هنگام خواندن متوقف شود. |
| 📖 **حالت مفصل** | پنجرهٔ بازشوی مفصل‌تر و اختیاری شامل آوانویسی، مدخل‌های فرهنگ لغت، تعریف‌ها و مثال‌ها. تلفظ واژه را بشنوید. |
| 💾 **ذخیرهٔ واژه‌ها** | با یک کلیک، واژه، ترجمه‌های آن و سطر زیرنویس به فهرست TSV افزوده می‌شوند؛ در صورت تمایل، کارتی همراه با صدا و تصویر صفحه در Anki نیز ساخته می‌شود. |
| 🔤 **کلیک روی واژه** | روی واژه کلیک کنید تا در مترجم یا فرهنگ لغت باز شود (Google، DeepL، Linguee، Wiktionary، Oxford، Cambridge و غیره). |
| ✂️ **انتخاب واژه‌ها** | Ctrl را نگه دارید و با دکمهٔ ماوس روی چند واژه بکشید تا عبارت هم‌زمان ترجمه شود؛ با رها کردن دکمه، در مرورگر باز می‌شود. |
| 🌐 **جستجو در مرورگر** | یک کلید، زیرنویس فعلی را به وب‌سایت ترجمه می‌فرستد و هنگام خواندن، ویدیو را متوقف می‌کند. |
| 🔁 **ترجمهٔ خودکار** | هر زیرنویس هنگام پخش ترجمه و کنار متن اصلی نمایش داده می‌شود. |
| 🤖 **ترجمه با هوش مصنوعی** | از ChatGPT، Claude، Gemini، DeepSeek و سایر مدل‌ها یا از مدل روی رایانهٔ خود (Ollama، LM Studio) استفاده کنید. |
| 🎞️ **بالا رفتن زیرنویس‌ها** | زیرنویس‌ها هنگام ظاهر شدن نوار پخش بالا می‌روند و هنگام پنهان شدن آن پایین می‌آیند. با uosc، OSC خود mpv، ModernZ و غیره کار می‌کند. |
| 🗂️ **مرورگر زیرنویس** | پنجره‌ای جداگانه با همهٔ سطرهای یک ترک؛ پخش را دنبال می‌کند، امکان جستجو و رفتن به سطر با دوبار کلیک دارد و زبان دوم را در کنار زبان اول نمایش می‌دهد. |
| 🎨 **منوی تنظیمات** | هر چیزی در خود پخش‌کننده تنظیم می‌شود: چند پوستهٔ منو، بیش از 30 پوستهٔ رنگی و 49 زبان رابط. |

ترجمه با نشانگر و ترجمهٔ خودکار درون پخش‌کننده و بدون نیاز به حساب کاربری انجام می‌شوند؛ سرویس پیش‌فرض (MyMemory) رایگان است و کلید لازم ندارد.

## 📸 تصاویر صفحه

| | |
|---|---|
| ![حالت مفصل](../../assets/screenshots/detailed-mode.png)<br>**حالت مفصل** | ![انتخاب واژه‌ها](../../assets/screenshots/word-selection.png)<br>**انتخاب واژه‌ها** |
| ![ترجمهٔ خودکار](../../assets/screenshots/auto-translation.png)<br>**ترجمهٔ خودکار** | ![بالا رفتن زیرنویس‌ها](../../assets/screenshots/subtitle-slide.png)<br>**بالا رفتن زیرنویس‌ها** |
| ![مرورگر زیرنویس](../../assets/screenshots/subtitle-browser.png)<br>**مرورگر زیرنویس** | ![منوی تنظیمات](../../assets/screenshots/settings-menu.png)<br>**منوی تنظیمات** |
| ![زیرمنوی تنظیمات](../../assets/screenshots/settings-menu-hover.png)<br>**همهٔ تنظیمات در پخش‌کننده** | ![پنجرهٔ خوشامدگویی](../../assets/screenshots/welcome-window.png)<br>**پنجرهٔ خوشامدگویی** |

## 🚀 نصب

**mpv 0.41 یا جدیدتر** را نصب کنید، سپس از نصب‌کنندهٔ صفحهٔ [نسخه‌ها](../../../../releases) استفاده کنید:

| سیستم | بارگیری | اجرا |
|---|---|---|
| Windows | `install-windows.zip` | روی فایل `.bat` دوبار کلیک کنید |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

در Linux و macOS، می‌توانید نصب‌کننده را با یک دستور در پایانه بارگیری و اجرا کنید:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

نصب‌کننده پوشهٔ تنظیمات mpv شما را پیدا می‌کند (در Windows نسخهٔ قابل‌حمل mpv را نیز پیدا می‌کند و اگر چند پوشه باشد، از شما می‌پرسد)، جدیدترین ESH را بارگیری و نصب می‌کند. **هر زمان خواستید به‌روزرسانی کنید، دوباره آن را اجرا کنید**؛ نصب‌کننده esh.conf را به‌روز می‌کند و مقادیر موجود تنظیمات شما را حفظ می‌کند. پیش از بازسازی فایل، پیشنهاد تهیهٔ نسخهٔ پشتیبان می‌دهد، زیرا توضیحات شخصی و تنظیمات منسوخ حذف می‌شوند. از زبان سیستم شما استفاده می‌کند (همهٔ زبان‌های منو) و می‌گوید چه برنامه‌های اختیاری نصب نیستند و چگونه آن‌ها را نصب کنید. از داخل پخش‌کننده هم می‌توانید به‌روزرسانی کنید: **Alt+m، به‌روزرسانی**. برای بررسی صرفِ به‌روزرسانی، گزینهٔ `--check` (در Windows: گزینهٔ `-Check`) را به نصب‌کننده اضافه کنید. جزئیات بیشتر در [نصب](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-fa).

<details>
<summary><b>نصب دستی</b></summary>

<br>

پوشه‌های `scripts` و `script-opts` این مخزن را در پوشهٔ تنظیمات mpv کپی کنید:

| سیستم | پوشهٔ تنظیمات |
|---|---|
| Windows | `%APPDATA%\\mpv\\` (یا `portable_config` کنار `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

نام‌های پوشهٔ `scripts/esh/` و فایل `script-opts/esh.conf` را تغییر ندهید.

</details>

ESH برای ارتباط با سرویس‌های ترجمه از `curl` استفاده می‌کند (در Windows 10/11 و macOS وجود دارد؛ در Linux آن را با مدیر بسته نصب کنید).

<details>
<summary><b>برنامه‌های اختیاری</b></summary>

<br>

| برای | نیاز است |
|---|---|
| پنجرهٔ مرورگر زیرنویس | Python 3 و `pywebview` (`pip install pywebview`؛ Arch: `python-pywebview`؛ Debian/Ubuntu: `python3-webview`) |
| قلم‌های تعبیه‌شده در ویدیو، ادغام جمله‌های شکسته، ترک‌های غیر Matroska در مرورگر زیرنویس | `ffmpeg` و `ffprobe` |
| خواندن واژه با صدای بلند | `mpv` یا `ffplay` در `PATH` |

جزئیات کامل برای هر سیستم در [نصب](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-fa) آمده است.

</details>

## ⚡ شروع سریع

1. mpv را اجرا کنید. **پنجرهٔ خوشامدگویی** کوچکی **زبان مبدأ** (زبان زیرنویس یا `auto`) و **زبان مقصد** را می‌پرسد؛ سپس **انجام شد** را فشار دهید.
2. ویدیویی با زیرنویس پخش کنید و نشانگر را روی واژه‌ای قرار دهید.
3. هر زمان با `Alt+m` منوی تنظیمات را باز کنید.

### کلیدهای پیش‌فرض

| عمل | کلید |
|---|---|
| باز کردن زیرنویس در وب‌سایت | `c` |
| روشن/خاموش کردن ترجمهٔ خودکار | `Alt+t` |
| روشن/خاموش کردن ترجمه با نشانگر | `Alt+h` |
| روشن/خاموش کردن حالت مفصل | `Alt+d` |
| منوی تنظیمات | `Alt+m` |
| مرورگر زیرنویس | `Alt+b` |
| کپی زیرنویس | `Ctrl+Alt+c` |
| کپی ترجمه | `Ctrl+Shift+c` |
| باز کردن واژه در وب‌سایت | کلیک چپ روی واژه |
| ترجمه و باز کردن عبارت | `Ctrl` + کشیدن روی واژه‌ها |
| ذخیرهٔ واژه | کلیک وسط روی واژه |
| حالت مفصل: خواندن با صدای بلند | کلیک راست روی واژه |

همهٔ کلیدها را می‌توان از بخش **میانبرهای کلیدی** منو تغییر داد یا غیرفعال کرد.

## 🔒 حریم خصوصی

متن زیرنویس و واژه‌های زیر نشانگر به سرویس ترجمهٔ انتخابی شما فرستاده می‌شوند (یا در صورت استفاده از مدل هوش مصنوعی محلی، روی رایانهٔ خودتان می‌مانند). کلیدهای API به‌صورت متن ساده در `esh.conf` ذخیره می‌شوند؛ بنابراین این فایل را با دیگران به اشتراک نگذارید. جزئیات: [حریم خصوصی و امنیت](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-fa).

## 📚 مستندات

در [ویکی ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-fa) می‌توانید [مرجع تنظیمات](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-fa)، [سرویس‌های ترجمه و تنظیم هوش مصنوعی](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-fa) و [رفع مشکلات](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-fa) را بخوانید.

## 🤖 توضیح استفاده از هوش مصنوعی

این پروژه **به‌طور کامل با هوش مصنوعی نوشته شده است**؛ توسعه با **Claude** انجام شده و از **ChatGPT** برای اصلاح و بهبود استفاده شده است. این پروژه **توسط انسان‌ها آزمایش شده است**. ممکن است گاهی با کاستی‌هایی روبه‌رو شوید؛ در صورت مشاهدهٔ آن‌ها، لطفاً در GitHub یک Issue باز کنید.

## 🙏 سپاسگزاری

- [**interSubs**](https://github.com/oltodosel/interSubs) اثر oltodosel: الهام‌بخش حالت مفصل (پنجرهٔ بازشوی قابل پیمایش با چند فرهنگ لغت، تلفظ، فرهنگ لغت آفلاین و واژه‌های ذخیره‌شده).
- [**Anki**](https://apps.ankiweb.net/) و [**AnkiConnect**](https://github.com/FooSoft/anki-connect): کارت‌های یادگیری و افزونه‌ای که ESH واژه‌های ذخیره‌شده را از طریق آن ارسال می‌کند.
- [**PotPlayer**](https://potplayer.tv/): الهام‌بخش بالا رفتن زیرنویس‌ها و مرورگر زیرنویس.
- [**uosc**](https://github.com/tomasklaen/uosc) اثر tomasklaen: ظاهر و حرکت منوها بر اساس آن طراحی شده است.
- [**rootBrz**](https://github.com/rootBrz) و [**mdawec**](https://github.com/mdawec): ایده‌ها، بازخوردها و آزمایش.

## 📄 مجوز

ESH نرم‌افزار آزاد است و تحت مجوز [GNU General Public License v3.0](../../LICENSE) منتشر می‌شود.
