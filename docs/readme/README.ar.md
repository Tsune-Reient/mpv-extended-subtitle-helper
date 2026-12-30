<div align="center">

# Extended Subtitle Helper (ESH) لـ mpv

**ESH** إضافة لترجمة النصوص المصاحبة للفيديو في مشغّل [mpv](https://mpv.io) على **Windows وLinux وmacOS**. تعلّم اللغات أثناء مشاهدة الأفلام والمسلسلات والأنمي.

ضع المؤشر فوق كلمة لرؤية ترجمتها، أو فعّل الترجمة النصية ثنائية اللغة لقراءة النص الأصلي وترجمته معًا. ابحث عن سطر في متصفح الترجمة النصية وأعد تشغيله وأنشئ بطاقة Anki تعليمية بالصوت ولقطة شاشة. يدعم ESH خدمات الترجمة عبر الإنترنت والترجمة بالذكاء الاصطناعي والنماذج اللغوية المحلية.

[English](../../README.md) · **العربية** · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="الترجمة عند التحويم في mpv" width="720">

</div>

---

## ✨ الميزات

| | |
|---|---|
| 🖱️ **الترجمة عند التحويم** | ضع المؤشر فوق كلمة لعرض ترجمتها في نافذة منبثقة، مع إمكانية إيقاف الفيديو مؤقتًا أثناء القراءة. |
| 📖 **الوضع المفصل** | نافذة اختيارية أكثر ثراءً تعرض الكتابة الصوتية ومدخلات القواميس والتعريفات والأمثلة، مع إمكانية سماع نطق الكلمة. |
| 💾 **حفظ الكلمات** | بنقرة واحدة تُضاف الكلمة وترجماتها وسطر الترجمة النصية إلى قائمة TSV، ويمكن أيضًا إنشاء بطاقة في Anki بالصوت ولقطة شاشة. |
| 🔤 **النقر على كلمة** | انقر على كلمة لفتحها في مترجم أو قاموس (Google وDeepL وLinguee وWiktionary وOxford وCambridge وغيرها). |
| ✂️ **تحديد الكلمات** | اضغط باستمرار على Ctrl واسحب فوق عدة كلمات لترجمة العبارة فورًا، ثم أفلت لفتحها في المتصفح. |
| 🌐 **البحث في المتصفح** | بضغطة مفتاح يُرسل سطر الترجمة النصية الحالي إلى موقع ترجمة ويتوقف الفيديو مؤقتًا أثناء القراءة. |
| 🔁 **الترجمة التلقائية** | تُترجم كل جملة نصية أثناء التشغيل وتُعرض إلى جانب النص الأصلي. |
| 🤖 **الترجمة بالذكاء الاصطناعي** | استخدم ChatGPT أو Claude أو Gemini أو DeepSeek وغيرها، أو نموذجًا على حاسوبك (Ollama أو LM Studio). |
| 🎞️ **انزلاق الترجمة النصية** | ترتفع الترجمة النصية عند ظهور شريط التشغيل وتنخفض عند اختفائه. تعمل الميزة مع uosc وواجهة OSC الخاصة بـ mpv وModernZ وغيرها. |
| 🗂️ **متصفح الترجمة النصية** | نافذة منفصلة تعرض كل أسطر المسار: تتابع التشغيل وتتيح البحث والانتقال إلى التوقيت بالنقر المزدوج وعرض لغة ثانية إلى جانب الأولى. |
| 🎨 **قائمة الإعدادات** | يمكن ضبط كل شيء داخل المشغّل: عدة سمات للقائمة وأكثر من 30 سمة ألوان و49 لغة للواجهة. |

تعمل الترجمة عند التحويم والترجمة التلقائية داخل المشغّل ولا تتطلبان حسابًا؛ خدمة MyMemory الافتراضية مجانية ولا تتطلب مفتاحًا.

## 📸 لقطات الشاشة

| | |
|---|---|
| ![الوضع المفصل](../../assets/screenshots/detailed-mode.png)<br>**الوضع المفصل** | ![تحديد الكلمات](../../assets/screenshots/word-selection.png)<br>**تحديد الكلمات** |
| ![الترجمة التلقائية](../../assets/screenshots/auto-translation.png)<br>**الترجمة التلقائية** | ![انزلاق الترجمة النصية](../../assets/screenshots/subtitle-slide.png)<br>**انزلاق الترجمة النصية** |
| ![متصفح الترجمة النصية](../../assets/screenshots/subtitle-browser.png)<br>**متصفح الترجمة النصية** | ![قائمة الإعدادات](../../assets/screenshots/settings-menu.png)<br>**قائمة الإعدادات** |
| ![قائمة إعدادات فرعية](../../assets/screenshots/settings-menu-hover.png)<br>**كل الخيارات داخل المشغّل** | ![نافذة الترحيب](../../assets/screenshots/welcome-window.png)<br>**نافذة الترحيب** |

## 🚀 التثبيت

ثبّت **mpv 0.41 أو أحدث**، ثم استخدم المثبّت من صفحة [Releases](../../../../releases):

| النظام | التنزيل | التشغيل |
|---|---|---|
| Windows | `install-windows.zip` | انقر نقرًا مزدوجًا على ملف `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

على Linux وmacOS يمكنك أيضًا تنزيل المثبّت وتشغيله بأمر واحد في الطرفية:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

يعثر المثبّت على مجلد إعدادات mpv (وعلى Windows يعثر أيضًا على النسخة المحمولة ويسألك إذا وُجدت عدة نسخ)، ثم ينزّل أحدث إصدار من ESH ويثبّته. **شغّله مرة أخرى في أي وقت للتحديث**؛ يحدّث المثبّت بنية esh.conf مع الاحتفاظ بقيم إعداداتك الحالية. ويعرض حفظ نسخة احتياطية قبل إعادة بناء الملف، إذ تُزال التعليقات المخصصة والإعدادات القديمة. يستخدم لغة نظامك (كل لغات القائمة مدعومة)، ويخبرك بالبرامج الاختيارية المفقودة وطريقة تثبيتها. يمكنك أيضًا التحديث من المشغّل: **Alt+m، تحديث**. أضف `--check` (على Windows: `-Check`) إلى المثبّت للتحقق من التحديثات فقط. راجع [التثبيت](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ar) لمزيد من التفاصيل.

<details>
<summary><b>التثبيت اليدوي</b></summary>

<br>

انسخ المجلدين `scripts` و`script-opts` من هذا المستودع إلى مجلد إعدادات mpv:

| النظام | مجلد الإعدادات |
|---|---|
| Windows | `%APPDATA%\mpv\` (أو `portable_config` بجوار `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

يجب إبقاء اسم المجلد `scripts/esh/` واسم الملف `script-opts/esh.conf` كما هما.

</details>

يستخدم ESH أمر `curl` للوصول إلى خدمات الترجمة (وهو مدمج في Windows 10/11 وmacOS؛ ثبّته على Linux باستخدام مدير الحزم).

<details>
<summary><b>إضافات اختيارية</b></summary>

<br>

| الميزة | المتطلبات |
|---|---|
| نافذة متصفح الترجمة النصية | Python 3 و`pywebview` (`pip install pywebview`؛ Arch: `python-pywebview`؛ Debian/Ubuntu: `python3-webview`) |
| الخطوط المضمنة في الفيديو ودمج الجمل المجزأة وعرض المسارات من حاويات غير Matroska في متصفح الترجمة النصية | `ffmpeg` و`ffprobe` |
| نطق الكلمة بصوت عالٍ | `mpv` أو `ffplay` في `PATH` |

تجد التفاصيل الكاملة لكل نظام في [التثبيت](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ar).

</details>

## ⚡ البدء السريع

1. شغّل mpv. تسألك **نافذة ترحيب** صغيرة عن **اللغة المصدر** (لغة الترجمة النصية أو `auto`) و**اللغة الهدف**، ثم اضغط **تم**.
2. شغّل فيديو يحتوي على ترجمة نصية وضع المؤشر فوق كلمة.
3. اضغط `Alt+m` في أي وقت لفتح قائمة الإعدادات.

### المفاتيح الافتراضية

| الإجراء | المفتاح |
|---|---|
| فتح الترجمة النصية في موقع | `c` |
| تشغيل/إيقاف الترجمة التلقائية | `Alt+t` |
| تشغيل/إيقاف الترجمة عند التحويم | `Alt+h` |
| تشغيل/إيقاف الوضع المفصل | `Alt+d` |
| قائمة الإعدادات | `Alt+m` |
| متصفح الترجمة النصية | `Alt+b` |
| نسخ الترجمة النصية | `Ctrl+Alt+c` |
| نسخ الترجمة | `Ctrl+Shift+c` |
| فتح كلمة في موقع | النقر الأيسر على الكلمة |
| ترجمة عبارة وفتحها | `Ctrl` + السحب فوق الكلمات |
| حفظ الكلمة | النقر الأوسط على الكلمة |
| الوضع المفصل: النطق بصوت عالٍ | النقر الأيمن على الكلمة |

يمكن تغيير كل مفتاح أو تعطيله في قسم **اختصارات المفاتيح** من القائمة.

## 🔒 الخصوصية

يُرسل نص الترجمة النصية والكلمات التي تحوم فوقها إلى خدمة الترجمة التي تختارها (أو تبقى على حاسوبك عند استخدام نموذج ذكاء اصطناعي محلي). تُخزَّن مفاتيح API في `esh.conf` كنص عادي، فلا تشارك ذلك الملف. التفاصيل: [الخصوصية والأمان](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-ar).

## 📚 التوثيق

تفضل بزيارة [ويكي ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-ar) للاطلاع على [مرجع الإعدادات](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-ar) و[خدمات الترجمة وإعداد الذكاء الاصطناعي](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-ar) و[استكشاف الأخطاء وإصلاحها](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-ar).

## 🤖 الإفصاح عن الذكاء الاصطناعي

كُتب هذا المشروع **بالكامل بواسطة الذكاء الاصطناعي**؛ تولّى **Claude** التطوير، واستُخدم **ChatGPT** للتصحيح والتحسين. وقد **اختبره أشخاص**. قد تصادف بعض العيوب من حين لآخر؛ يُرجى الإبلاغ عنها بفتح مشكلة (Issue) على GitHub.

## 🙏 الشكر

- [**interSubs**](https://github.com/oltodosel/interSubs) من oltodosel: مصدر إلهام للوضع المفصل (النافذة المنبثقة القابلة للتمرير التي تجمع عدة قواميس والنطق والقواميس دون اتصال والكلمات المحفوظة).
- [**Anki**](https://apps.ankiweb.net/) و[**AnkiConnect**](https://github.com/FooSoft/anki-connect): البطاقات التعليمية والإضافة التي يرسل ESH عبرها الكلمات المحفوظة.
- [**PotPlayer**](https://potplayer.tv/): مصدر إلهام لانزلاق الترجمة النصية ومتصفح الترجمة النصية.
- [**uosc**](https://github.com/tomasklaen/uosc) من tomasklaen: استُلهم منهما مظهر القوائم وانزلاقها.
- [**rootBrz**](https://github.com/rootBrz) و[**mdawec**](https://github.com/mdawec): الأفكار والملاحظات والاختبار.

## 📄 الترخيص

ESH برنامج حر، نُشر بموجب [GNU General Public License v3.0](../../LICENSE).
