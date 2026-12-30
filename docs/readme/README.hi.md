<div align="center">

# mpv के लिए Extended Subtitle Helper (ESH)

**ESH**, **Windows, Linux और macOS** पर उपलब्ध [mpv](https://mpv.io) के लिए सबटाइटल अनुवाद प्लगइन है। इसकी मदद से आप फ़िल्में, टीवी शो और ऐनिमे देखते हुए भाषाएँ सीख सकते हैं।

किसी शब्द पर पॉइंटर रखें और उसका अनुवाद देखें, या मूल टेक्स्ट और अनुवाद साथ पढ़ने के लिए द्विभाषी सबटाइटल चालू करें। सबटाइटल ब्राउज़र में किसी पंक्ति को खोजें, उसे दोबारा चलाएँ और ऑडियो व स्क्रीनशॉट सहित Anki फ़्लैशकार्ड बनाएँ। ESH ऑनलाइन अनुवाद सेवाओं, AI आधारित अनुवाद और आपके कंप्यूटर पर चलने वाले स्थानीय भाषा मॉडलों का समर्थन करता है।

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · **हिन्दी** · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="होवर अनुवाद" width="720">

</div>

---

## ✨ विशेषताएँ

| | |
|---|---|
| 🖱️ **होवर अनुवाद** | किसी शब्द पर पॉइंटर रखने से पॉपअप में उसका अनुवाद दिखता है। पढ़ते समय वीडियो को रोका जा सकता है। |
| 📖 **विस्तृत मोड** | वैकल्पिक विस्तृत पॉपअप जिसमें उच्चारण-चिह्न, शब्दकोश प्रविष्टियाँ, परिभाषाएँ और उदाहरण दिखते हैं। शब्द का उच्चारण भी सुन सकते हैं। |
| 💾 **शब्द सहेजना** | एक क्लिक से शब्द, उसके अनुवाद और उसकी सबटाइटल पंक्ति TSV सूची में सहेजें। चाहें तो ऑडियो और स्क्रीनशॉट वाला कार्ड Anki में भी जोड़ें। |
| 🔤 **Click-a-Word** | शब्द पर क्लिक करके उसे अनुवादक या शब्दकोश में खोलें (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge आदि)। |
| ✂️ **शब्द चयन** | Ctrl दबाकर कई शब्दों पर माउस खींचें और उसी समय वाक्यांश का अनुवाद देखें। माउस बटन छोड़ने पर वह ब्राउज़र में खुल जाएगा। |
| 🌐 **ब्राउज़र में खोजें** | एक कुंजी मौजूदा सबटाइटल को अनुवाद वेबसाइट पर भेजती है और पढ़ते समय वीडियो रोक देती है। |
| 🔁 **स्वचालित अनुवाद** | प्लेबैक के दौरान हर सबटाइटल का अनुवाद होता है और वह मूल टेक्स्ट के साथ दिखता है। |
| 🤖 **AI अनुवाद** | ChatGPT, Claude, Gemini, DeepSeek और अन्य मॉडलों का इस्तेमाल करें, या अपने कंप्यूटर पर चलने वाले मॉडल (Ollama, LM Studio) का उपयोग करें। |
| 🎞️ **सबटाइटल स्लाइड** | प्लेबैक पट्टी दिखाई देने पर सबटाइटल ऊपर उठते हैं और पट्टी छिपने पर नीचे आते हैं। यह uosc, mpv के अपने OSC, ModernZ आदि के साथ काम करता है। |
| 🗂️ **सबटाइटल ब्राउज़र** | एक अलग विंडो में ट्रैक की हर पंक्ति देखें। यह प्लेबैक के साथ चलती है, खोज की सुविधा देती है, डबल-क्लिक पर उस पंक्ति पर ले जाती है और साथ में दूसरी भाषा के सबटाइटल दिखाती है। |
| 🎨 **सेटिंग मेनू** | सब कुछ प्लेयर के अंदर कॉन्फ़िगर करें: कई मेनू थीम, 30 से अधिक रंग थीम और 49 इंटरफ़ेस भाषाएँ। |

होवर अनुवाद और स्वचालित अनुवाद किसी खाते के बिना सीधे प्लेयर में काम करते हैं। डिफ़ॉल्ट सेवा (MyMemory) मुफ़्त है और उसके लिए API कुंजी नहीं चाहिए।

## 📸 स्क्रीनशॉट

| | |
|---|---|
| ![विस्तृत मोड](../../assets/screenshots/detailed-mode.png)<br>**विस्तृत मोड** | ![शब्द चयन](../../assets/screenshots/word-selection.png)<br>**शब्द चयन** |
| ![स्वचालित अनुवाद](../../assets/screenshots/auto-translation.png)<br>**स्वचालित अनुवाद** | ![सबटाइटल स्लाइड](../../assets/screenshots/subtitle-slide.png)<br>**सबटाइटल स्लाइड** |
| ![सबटाइटल ब्राउज़र](../../assets/screenshots/subtitle-browser.png)<br>**सबटाइटल ब्राउज़र** | ![सेटिंग मेनू](../../assets/screenshots/settings-menu.png)<br>**सेटिंग मेनू** |
| ![हर विकल्प प्लेयर में](../../assets/screenshots/settings-menu-hover.png)<br>**हर विकल्प प्लेयर में** | ![स्वागत विंडो](../../assets/screenshots/welcome-window.png)<br>**स्वागत विंडो** |

## 🚀 इंस्टॉल

**mpv 0.41 या नया संस्करण** इंस्टॉल करें, फिर [Releases](../../../../releases) पेज से इंस्टॉलर इस्तेमाल करें:

| सिस्टम | डाउनलोड | चलाएँ |
|---|---|---|
| Windows | `install-windows.zip` | `.bat` पर डबल-क्लिक करें |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Linux और macOS पर आप टर्मिनल में एक ही कमांड से इंस्टॉलर डाउनलोड और चला सकते हैं:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

इंस्टॉलर आपके mpv का कॉन्फ़िगरेशन फ़ोल्डर खोजता है (Windows पर पोर्टेबल mpv का फ़ोल्डर भी खोजता है और कई फ़ोल्डर मिलने पर आपसे पूछता है), ESH का नवीनतम संस्करण डाउनलोड करके इंस्टॉल करता है। **अपडेट करने के लिए इसे कभी भी दोबारा चलाएँ**; इंस्टॉलर आपके मौजूदा सेटिंग मान सुरक्षित रखते हुए esh.conf को नवीनतम संस्करण के अनुरूप अपडेट करता है। फ़ाइल को फिर बनाने से पहले बैकअप का विकल्प देता है, क्योंकि आपकी लिखी टिप्पणियाँ और अप्रचलित सेटिंग हटा दी जाती हैं। इंस्टॉलर आपके सिस्टम की भाषा में जानकारी देता है (मेनू में उपलब्ध सभी भाषाएँ समर्थित हैं) और बताता है कि कौन-से वैकल्पिक प्रोग्राम अभी इंस्टॉल नहीं हैं तथा उन्हें कैसे इंस्टॉल करें। प्लेयर से भी अपडेट कर सकते हैं: **Alt+m, अपडेट**। `--check` (Windows: `-Check`) से केवल अपडेट की जाँच होती है। अधिक जानकारी [इंस्टॉलेशन](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-hi) में।

<details>
<summary><b>हाथ से इंस्टॉल करें</b></summary>

<br>

इस रिपॉज़िटरी के `scripts` और `script-opts` फ़ोल्डर अपने mpv कॉन्फ़िगरेशन फ़ोल्डर में कॉपी करें:

| सिस्टम | कॉन्फ़िगरेशन फ़ोल्डर |
|---|---|
| Windows | `%APPDATA%\mpv\` (या `mpv.exe` के पास `portable_config`) |
| Linux / macOS | `~/.config/mpv/` |

`scripts/esh/` फ़ोल्डर और `script-opts/esh.conf` के नाम यही रहने चाहिए।

</details>

ESH अनुवाद सेवाओं तक पहुँचने के लिए `curl` चलाता है (Windows 10/11 और macOS में शामिल; Linux पर पैकेज मैनेजर से इंस्टॉल करें)।

<details>
<summary><b>वैकल्पिक प्रोग्राम</b></summary>

<br>

| किसके लिए | क्या चाहिए |
|---|---|
| सबटाइटल ब्राउज़र विंडो | Python 3 और `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| वीडियो में एम्बेड किए गए फ़ॉन्ट, बँटे हुए वाक्य जोड़ना, सबटाइटल ब्राउज़र में गैर-Matroska ट्रैक | `ffmpeg` और `ffprobe` |
| शब्द ज़ोर से पढ़ना | आपके `PATH` में `mpv` या `ffplay` |

हर सिस्टम का पूरा विवरण [इंस्टॉलेशन](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-hi) में है।

</details>

## ⚡ त्वरित शुरुआत

1. mpv शुरू करें। एक छोटी **स्वागत विंडो** आपकी **स्रोत भाषा** (सबटाइटल की भाषा, या `auto`) और **लक्ष्य भाषा** पूछती है; फिर **पूरा करें** दबाएँ।
2. सबटाइटल वाला वीडियो चलाएँ और किसी शब्द पर पॉइंटर रखें।
3. सेटिंग मेनू खोलने के लिए कभी भी `Alt+m` दबाएँ।

### डिफ़ॉल्ट कुंजियाँ

| क्रिया | कुंजी |
|---|---|
| सबटाइटल को वेबसाइट पर खोलें | `c` |
| स्वचालित अनुवाद चालू / बंद | `Alt+t` |
| होवर अनुवाद चालू / बंद | `Alt+h` |
| विस्तृत मोड चालू / बंद | `Alt+d` |
| सेटिंग मेनू | `Alt+m` |
| सबटाइटल ब्राउज़र | `Alt+b` |
| सबटाइटल कॉपी करें | `Ctrl+Alt+c` |
| अनुवाद कॉपी करें | `Ctrl+Shift+c` |
| शब्द को वेबसाइट पर खोलें | शब्द पर बायाँ क्लिक |
| वाक्यांश का अनुवाद करके खोलें | `Ctrl` + शब्दों पर खींचें |
| शब्द सहेजें | शब्द पर बीच के माउस बटन से क्लिक |
| विस्तृत मोड: ज़ोर से पढ़ें | शब्द पर दायाँ क्लिक |

हर कुंजी को मेनू में **कीबाइंडिंग** के अंतर्गत बदला या बंद किया जा सकता है।

## 🔒 निजता

सबटाइटल टेक्स्ट और पॉइंटर के नीचे वाले शब्द आपके चुने हुए अनुवाद प्रदाता को भेजे जाते हैं (स्थानीय AI मॉडल के साथ कंप्यूटर पर ही रहते हैं)। API कुंजियाँ `esh.conf` में सादे टेक्स्ट के रूप में सहेजी जाती हैं, इसलिए वह फ़ाइल साझा न करें। विवरण: [गोपनीयता और सुरक्षा](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-hi)।

## 📚 दस्तावेज़

[ESH Wiki](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-hi) में [सेटिंग संदर्भ](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-hi), [अनुवाद सेवाओं और AI का सेटअप](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-hi) तथा [समस्या निवारण](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-hi) के बारे में पढ़ें।

## 🤖 AI प्रकटीकरण

यह प्रोजेक्ट **पूरी तरह AI ने लिखा** है और **लोगों ने इसका परीक्षण किया** है। विकास का काम **Claude** से किया जाता है, जबकि सुधार और परिष्करण के लिए **ChatGPT** का उपयोग किया जाता है। कहीं-कहीं खामियाँ हो सकती हैं; मिलें तो GitHub पर issue खोलें।

## 🙏 आभार

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): विस्तृत मोड की प्रेरणा (कई शब्दकोशों वाला स्क्रॉल पॉपअप, उच्चारण, ऑफ़लाइन शब्दकोश और सहेजे गए शब्द)।
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): फ़्लैशकार्ड, और वह ऐड-ऑन जिससे ESH सहेजे शब्द भेजता है।
- [**PotPlayer**](https://potplayer.tv/): सबटाइटल स्लाइड और सबटाइटल ब्राउज़र की प्रेरणा।
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): मेनू का रूप और सरकना इसी पर आधारित है।
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): विचार, प्रतिक्रिया और परीक्षण।

## 📄 लाइसेंस

ESH मुक्त सॉफ़्टवेयर है, [GNU General Public License v3.0](../../LICENSE) के तहत जारी।
