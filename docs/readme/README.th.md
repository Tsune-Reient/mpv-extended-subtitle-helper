<div align="center">

# Extended Subtitle Helper (ESH) สำหรับ mpv

**ESH** คือปลั๊กอินแปลซับไตเติลสำหรับ [mpv](https://mpv.io) บน **Windows, Linux และ macOS** ช่วยให้คุณเรียนรู้ภาษาขณะชมภาพยนตร์ ซีรีส์ และอนิเมะ

วางตัวชี้เมาส์บนคำเพื่อดูคำแปล หรือเปิดซับไตเติลสองภาษาเพื่ออ่านต้นฉบับและคำแปลพร้อมกัน ค้นหาบทสนทนาในตัวเรียกดูซับไตเติล เล่นบรรทัดนั้นซ้ำ และสร้างการ์ด Anki สำหรับทบทวนคำศัพท์พร้อมเสียงและภาพหน้าจอ ESH รองรับบริการแปลภาษาออนไลน์ การแปลด้วย AI และโมเดลภาษาในเครื่อง

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · **ไทย** · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="แปลเมื่อชี้" width="720">

</div>

---

## ✨ คุณสมบัติ

| | |
|---|---|
| 🖱️ **แปลเมื่อชี้** | วางตัวชี้บนคำเพื่อให้ป๊อปอัปแสดงคำแปล สามารถหยุดวิดีโอชั่วคราวขณะอ่านได้ |
| 📖 **โหมดละเอียด** | ป๊อปอัปแบบละเอียดที่เลือกเปิดได้ แสดงการถอดเสียง รายการพจนานุกรม คำนิยาม และตัวอย่าง พร้อมฟังเสียงอ่านคำ |
| 💾 **การบันทึกคำ** | คลิกครั้งเดียวเพื่อบันทึกคำ คำแปล และบรรทัดซับไตเติลลงไฟล์ TSV รวมถึงสร้างการ์ดพร้อมเสียงและภาพหน้าจอใน Anki ได้หากต้องการ |
| 🔤 **Click-a-Word** | คลิกที่คำเพื่อเปิดในเครื่องมือแปลหรือพจนานุกรม (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge และอื่น ๆ) |
| ✂️ **การเลือกคำ** | กด Ctrl ค้างแล้วลากผ่านหลายคำเพื่อแปลวลีทันที ปล่อยเพื่อเปิดในเบราว์เซอร์ |
| 🌐 **ค้นหาในเบราว์เซอร์** | กดปุ่มเดียวเพื่อส่งซับไตเติลปัจจุบันไปยังเว็บไซต์แปลภาษา และหยุดวิดีโอชั่วคราวระหว่างอ่าน |
| 🔁 **การแปลอัตโนมัติ** | ซับไตเติลทุกบรรทัดถูกแปลขณะเล่นและแสดงข้างต้นฉบับ |
| 🤖 **การแปลด้วย AI** | ใช้ ChatGPT, Claude, Gemini, DeepSeek และโมเดลอื่น ๆ หรือโมเดลบนคอมพิวเตอร์ของคุณเอง (Ollama, LM Studio) |
| 🎞️ **การเลื่อนซับไตเติล** | ซับไตเติลเลื่อนขึ้นเมื่อแถบเล่นปรากฏ และเลื่อนลงเมื่อแถบซ่อน ใช้ได้กับ uosc, OSC ของ mpv, ModernZ และอื่น ๆ |
| 🗂️ **ตัวเรียกดูซับไตเติล** | หน้าต่างแยกที่แสดงซับไตเติลทุกบรรทัดในแทร็ก ติดตามตำแหน่งการเล่น ค้นหา ข้ามไปยังบรรทัดด้วยดับเบิลคลิก และแสดงซับไตเติลอีกภาษาควบคู่กัน |
| 🎨 **เมนูการตั้งค่า** | ตั้งค่าทุกอย่างในเครื่องเล่น: ธีมเมนูหลายแบบ ธีมสีกว่า 30 แบบ และภาษาส่วนติดต่อ 49 ภาษา |

การแปลเมื่อชี้และการแปลอัตโนมัติทำงานในเครื่องเล่นโดยไม่ต้องมีบัญชี บริการเริ่มต้น (MyMemory) ใช้ได้ฟรีและไม่ต้องใช้คีย์ API

## 📸 ภาพหน้าจอ

| | |
|---|---|
| ![โหมดละเอียด](../../assets/screenshots/detailed-mode.png)<br>**โหมดละเอียด** | ![การเลือกคำ](../../assets/screenshots/word-selection.png)<br>**การเลือกคำ** |
| ![การแปลอัตโนมัติ](../../assets/screenshots/auto-translation.png)<br>**การแปลอัตโนมัติ** | ![การเลื่อนซับไตเติล](../../assets/screenshots/subtitle-slide.png)<br>**การเลื่อนซับไตเติล** |
| ![ตัวเรียกดูซับไตเติล](../../assets/screenshots/subtitle-browser.png)<br>**ตัวเรียกดูซับไตเติล** | ![เมนูการตั้งค่า](../../assets/screenshots/settings-menu.png)<br>**เมนูการตั้งค่า** |
| ![ทุกตัวเลือกในเครื่องเล่น](../../assets/screenshots/settings-menu-hover.png)<br>**ทุกตัวเลือกในเครื่องเล่น** | ![หน้าต่างต้อนรับ](../../assets/screenshots/welcome-window.png)<br>**หน้าต่างต้อนรับ** |

## 🚀 การติดตั้ง

ติดตั้ง **mpv 0.41 ขึ้นไป** แล้วใช้ตัวติดตั้งจากหน้า [Releases](../../../../releases):

| ระบบ | ดาวน์โหลด | เรียกใช้ |
|---|---|---|
| Windows | `install-windows.zip` | ดับเบิลคลิกไฟล์ `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

บน Linux และ macOS คุณยังสามารถดาวน์โหลดและเรียกใช้ตัวติดตั้งด้วยคำสั่งเดียวในเทอร์มินัลได้:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

ตัวติดตั้งจะค้นหาโฟลเดอร์การตั้งค่า mpv (บน Windows รวมถึง mpv แบบพกพา และหากพบหลายโฟลเดอร์จะให้คุณเลือก) แล้วดาวน์โหลดและติดตั้ง ESH รุ่นล่าสุด **เรียกใช้ตัวติดตั้งอีกครั้งได้ทุกเมื่อต้องการอัปเดต** ตัวติดตั้งจะปรับ esh.conf ให้ตรงกับรุ่นล่าสุดโดยคงค่าการตั้งค่าเดิมของคุณไว้ และเสนอให้สำรองไฟล์ก่อนสร้างไฟล์ใหม่ เนื่องจากหมายเหตุที่คุณเขียนเองและการตั้งค่าที่เลิกใช้แล้วจะถูกลบ ตัวติดตั้งใช้ภาษาระบบของคุณ (รองรับทุกภาษาในเมนู ESH) และแจ้งว่าโปรแกรมเสริมใดยังขาด พร้อมวิธีติดตั้ง อัปเดตจากเครื่องเล่นได้ด้วย: **Alt+m, อัปเดต** เติม `--check` (Windows: `-Check`) เพื่อตรวจหาอัปเดตอย่างเดียว อ่านเพิ่มที่ [การติดตั้ง](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-th)

<details>
<summary><b>ติดตั้งเอง</b></summary>

<br>

คัดลอกโฟลเดอร์ `scripts` และ `script-opts` จากคลังนี้ไปยังโฟลเดอร์การตั้งค่า mpv:

| ระบบ | โฟลเดอร์การตั้งค่า |
|---|---|
| Windows | `%APPDATA%\mpv\` (หรือ `portable_config` ข้าง `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

โฟลเดอร์ `scripts/esh/` และไฟล์ `script-opts/esh.conf` ต้องใช้ชื่อนี้

</details>

ESH เรียก `curl` เพื่อติดต่อบริการแปล (มีมาใน Windows 10/11 และ macOS ส่วน Linux ให้ติดตั้งด้วยตัวจัดการแพ็กเกจ)

<details>
<summary><b>โปรแกรมเสริม</b></summary>

<br>

| สำหรับ | สิ่งที่ต้องมี |
|---|---|
| หน้าต่างตัวเรียกดูซับไตเติล | Python 3 และ `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| ฟอนต์ที่ฝังในวิดีโอ การรวมประโยคที่ถูกแยก และแทร็กที่ไม่ใช่ Matroska ในตัวเรียกดูซับไตเติล | `ffmpeg` และ `ffprobe` |
| อ่านออกเสียงคำ | `mpv` หรือ `ffplay` ใน `PATH` |

รายละเอียดของแต่ละระบบอยู่ใน [การติดตั้ง](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-th)

</details>

## ⚡ เริ่มต้นอย่างรวดเร็ว

1. เปิด mpv **หน้าต่างต้อนรับ** ขนาดเล็กจะให้เลือก **ภาษาต้นทาง** (ภาษาของซับไตเติล หรือ `auto`) และ **ภาษาปลายทาง** จากนั้นกด **เสร็จสิ้น**
2. เล่นวิดีโอที่มีซับไตเติลแล้ววางตัวชี้บนคำ
3. กด `Alt+m` ได้ทุกเมื่อเพื่อเปิดเมนูการตั้งค่า

### ปุ่มเริ่มต้น

| การทำงาน | ปุ่ม |
|---|---|
| เปิดซับไตเติลในเว็บไซต์ | `c` |
| เปิด/ปิดการแปลอัตโนมัติ | `Alt+t` |
| เปิด/ปิดการแปลเมื่อชี้ | `Alt+h` |
| เปิด/ปิดโหมดละเอียด | `Alt+d` |
| เมนูการตั้งค่า | `Alt+m` |
| ตัวเรียกดูซับไตเติล | `Alt+b` |
| คัดลอกซับไตเติล | `Ctrl+Alt+c` |
| คัดลอกคำแปล | `Ctrl+Shift+c` |
| เปิดคำในเว็บไซต์ | คลิกซ้ายที่คำ |
| แปลและเปิดวลี | `Ctrl` + ลากผ่านคำ |
| บันทึกคำ | คลิกปุ่มเมาส์กลางที่คำ |
| โหมดละเอียด: อ่านออกเสียง | คลิกขวาที่คำ |

ปุ่มลัดทุกปุ่มสามารถเปลี่ยนหรือปิดใช้งานได้ในเมนู **คีย์ลัด**

## 🔒 ความเป็นส่วนตัว

ข้อความซับไตเติลและคำที่ชี้จะถูกส่งไปยังบริการแปลที่คุณเลือก (หรืออยู่ในเครื่องหากใช้โมเดล AI ในเครื่อง) คีย์ API เก็บเป็นข้อความธรรมดาใน `esh.conf` จึงอย่าแชร์ไฟล์นี้ รายละเอียด: [ความเป็นส่วนตัวและความปลอดภัย](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-th)

## 📚 เอกสาร

ไปที่ [ESH Wiki](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-th) เพื่ออ่าน[ข้อมูลอ้างอิงการตั้งค่า](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-th), [บริการแปลภาษาและการตั้งค่า AI](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-th) และ[การแก้ไขปัญหา](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-th)

## 🤖 การเปิดเผยเรื่อง AI

โครงการนี้ **เขียนโดย AI ทั้งหมด** และ **ทดสอบโดยมนุษย์** พัฒนาโดยใช้ **Claude** ส่วน **ChatGPT** ใช้สำหรับแก้ไขและปรับปรุง อาจมีข้อบกพร่องบ้าง หากพบโปรดเปิด issue บน GitHub

## 🙏 ขอขอบคุณ

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): แรงบันดาลใจของโหมดละเอียด (ป๊อปอัปแบบเลื่อนที่แสดงข้อมูลจากหลายพจนานุกรม การออกเสียง พจนานุกรมออฟไลน์ และคำที่บันทึก)
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): การ์ดทบทวนคำศัพท์ และส่วนเสริมที่ ESH ใช้ส่งคำที่บันทึก
- [**PotPlayer**](https://potplayer.tv/): แรงบันดาลใจของการเลื่อนซับไตเติลและตัวเรียกดูซับไตเติล
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): ต้นแบบหน้าตาและการเลื่อนของเมนู
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): ความคิด ข้อเสนอแนะ และการทดสอบ

## 📄 สัญญาอนุญาต

ESH เป็นซอฟต์แวร์เสรีภายใต้ [GNU General Public License v3.0](../../LICENSE)
