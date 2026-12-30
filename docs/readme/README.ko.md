<div align="center">

# mpv용 Extended Subtitle Helper (ESH)

**ESH**는 **Windows, Linux 및 macOS**에서 사용할 수 있는 [mpv](https://mpv.io)용 자막 번역 플러그인입니다. 영화, 드라마, 애니메이션을 보면서 외국어를 공부해 보세요.

단어 위에 마우스 포인터를 올려 번역문을 확인하거나, 이중 자막을 켜 원문과 번역문을 함께 읽을 수 있습니다. 자막 브라우저에서 원하는 자막을 검색해 다시 재생하고, 오디오와 스크린샷이 포함된 Anki 암기 카드를 만들 수도 있습니다. 온라인 번역 서비스, AI 번역 및 로컬 언어 모델을 지원합니다.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · **한국어** · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)


<sub>AI가 번역했습니다. 영어 README가 원문입니다.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="마우스 오버 번역" width="720">

</div>

---

## ✨ 기능

| | |
|---|---|
| 🖱️ **마우스 오버 번역** | 단어 위에 포인터를 올려 두면 팝업에 번역이 나타납니다. 번역문을 읽는 동안 영상을 일시 정지할 수 있습니다. |
| 📖 **상세 모드** | 발음 기호, 사전 항목, 정의 및 예문을 보여 주는 상세 팝업입니다. 단어 발음도 재생할 수 있습니다. |
| 💾 **단어 저장** | 한 번 클릭하면 단어, 번역문, 해당 자막 줄을 TSV 목록에 저장하고, 원하는 경우 오디오와 스크린샷이 포함된 Anki 카드도 추가할 수 있습니다. |
| 🔤 **Click-a-Word** | 단어를 클릭해 번역기나 사전에서 엽니다(Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge 등). |
| ✂️ **단어 선택** | Ctrl을 누른 채 여러 단어를 드래그하면 구절이 실시간으로 번역되고, 마우스 버튼을 놓으면 브라우저에서 열립니다. |
| 🌐 **브라우저에서 검색** | 단축키 하나로 현재 자막을 번역 웹사이트에 보내고, 번역문을 읽는 동안 영상을 일시 정지합니다. |
| 🔁 **자동 번역** | 재생되는 모든 자막을 번역해 원문 옆에 표시합니다. |
| 🤖 **AI 번역** | ChatGPT, Claude, Gemini, DeepSeek 등이나 컴퓨터에서 직접 실행하는 로컬 모델(Ollama, LM Studio)을 사용합니다. |
| 🎞️ **자막 슬라이드** | 재생 바가 나타나면 자막이 올라가고 사라지면 내려옵니다. uosc, mpv 기본 OSC, ModernZ 등과 작동합니다. |
| 🗂️ **자막 브라우저** | 별도 창에 자막 트랙의 모든 줄을 표시합니다. 재생 위치 따라가기, 검색, 더블 클릭으로 해당 시점 이동, 다른 언어의 자막 나란히 보기를 지원합니다. |
| 🎨 **설정 메뉴** | 플레이어에서 모든 기능을 설정할 수 있습니다. 다양한 메뉴 테마, 30개 이상의 색상 테마, 49개 UI 언어를 지원합니다. |

마우스 오버 번역과 자동 번역은 플레이어 안에서 작동하며 계정이 필요 없습니다. 기본 서비스(MyMemory)는 무료이며 키가 필요 없습니다.

## 📸 스크린샷

| | |
|---|---|
| ![상세 모드](../../assets/screenshots/detailed-mode.png)<br>**상세 모드** | ![단어 선택](../../assets/screenshots/word-selection.png)<br>**단어 선택** |
| ![자동 번역](../../assets/screenshots/auto-translation.png)<br>**자동 번역** | ![자막 슬라이드](../../assets/screenshots/subtitle-slide.png)<br>**자막 슬라이드** |
| ![자막 브라우저](../../assets/screenshots/subtitle-browser.png)<br>**자막 브라우저** | ![설정 메뉴](../../assets/screenshots/settings-menu.png)<br>**설정 메뉴** |
| ![모든 옵션을 플레이어에서](../../assets/screenshots/settings-menu-hover.png)<br>**모든 옵션을 플레이어에서** | ![시작 설정 창](../../assets/screenshots/welcome-window.png)<br>**시작 설정 창** |

## 🚀 설치

**mpv 0.41 이상**을 설치한 뒤 [Releases](../../../../releases) 페이지의 설치 프로그램을 사용하세요:

| 시스템 | 다운로드 | 실행 |
|---|---|---|
| Windows | `install-windows.zip` | `.bat` 두 번 클릭 |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Linux와 macOS에서는 터미널 명령 하나로 설치 프로그램을 다운로드하고 실행할 수도 있습니다:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

설치 프로그램은 mpv 설정 폴더(Windows에서는 포터블 mpv도 포함)를 찾아 최신 ESH를 다운로드하고 설치합니다. 설정 폴더가 여러 개면 선택할 수 있습니다. **업데이트할 때는 언제든 설치 프로그램을 다시 실행하세요.** 설치 프로그램은 기존 설정값을 유지하면서 esh.conf의 구성을 최신 상태로 갱신합니다. 사용자가 추가한 주석과 더 이상 사용하지 않는 설정은 제거되므로 파일을 재구성하기 전에 백업할지 묻습니다. 시스템의 언어로 안내하고(메뉴에서 지원되는 모든 언어), 설치되지 않은 선택 프로그램과 그 설치 방법을 알려 줍니다. 플레이어에서도 업데이트할 수 있습니다: **Alt+m, 업데이트**. `--check`(Windows: `-Check`)를 붙이면 업데이트 확인만 합니다. 자세한 내용은 [설치](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ko).

<details>
<summary><b>직접 설치</b></summary>

<br>

이 저장소의 `scripts`와 `script-opts` 폴더를 mpv 설정 폴더에 복사하세요:

| 시스템 | 설정 폴더 |
|---|---|
| Windows | `%APPDATA%\mpv\` (또는 `mpv.exe` 옆의 `portable_config`) |
| Linux / macOS | `~/.config/mpv/` |

`scripts/esh/` 폴더와 `script-opts/esh.conf`는 이 이름을 유지해야 합니다.

</details>

ESH는 번역 서비스에 `curl`로 접속합니다(Windows 10/11과 macOS에 내장, Linux에서는 패키지 관리자로 설치).

<details>
<summary><b>선택 추가 프로그램</b></summary>

<br>

| 용도 | 필요한 것 |
|---|---|
| 자막 브라우저 창 | Python 3과 `pywebview`(`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| 영상에 포함된 글꼴, 나뉜 문장 합치기, 자막 브라우저의 비 Matroska 트랙 | `ffmpeg`와 `ffprobe` |
| 단어 소리 내어 읽기 | `PATH`의 `mpv` 또는 `ffplay` |

시스템별 자세한 내용은 [설치](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ko)에 있습니다.

</details>

## ⚡ 빠른 시작

1. mpv를 실행하세요. 작은 **시작 설정 창**이 **원문 언어**(자막 언어 또는 `auto`)와 **번역 대상 언어**를 묻습니다. 그런 다음 **완료**를 누르세요.
2. 자막이 있는 영상을 재생하고 단어 위에 포인터를 올려 두세요.
3. 언제든 `Alt+m`을 눌러 설정 메뉴를 여세요.

### 기본 키

| 동작 | 키 |
|---|---|
| 자막을 웹사이트에서 열기 | `c` |
| 자동 번역 켜기 / 끄기 | `Alt+t` |
| 마우스 오버 번역 켜기 / 끄기 | `Alt+h` |
| 상세 모드 켜기 / 끄기 | `Alt+d` |
| 설정 메뉴 | `Alt+m` |
| 자막 브라우저 | `Alt+b` |
| 자막 복사 | `Ctrl+Alt+c` |
| 번역문 복사 | `Ctrl+Shift+c` |
| 단어를 웹사이트에서 열기 | 단어 왼쪽 클릭 |
| 구절 번역 후 브라우저에서 열기 | `Ctrl` + 단어 위로 드래그 |
| 단어 저장 | 단어 가운데 클릭 |
| 상세 모드: 발음 재생 | 단어 오른쪽 클릭 |

모든 키는 메뉴의 **단축키**에서 바꾸거나 끌 수 있습니다.

## 🔒 개인정보

자막 텍스트와 가리킨 단어는 선택한 번역 서비스로 전송됩니다(로컬 AI 모델이면 컴퓨터에 남습니다). API 키는 `esh.conf`에 평문으로 저장되므로 이 파일을 공유하지 마세요. 자세히: [개인정보 보호 및 보안](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-ko).

## 📚 문서

[ESH 위키](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-ko)에서 [설정 참조](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-ko), [번역 서비스 및 AI 설정](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-ko), [문제 해결](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-ko)을 확인하세요.

## 🤖 AI 사용 고지

이 프로젝트는 **전부 AI가 작성**했고 **사람이 테스트**했습니다. 개발은 **Claude**가 맡고, 수정과 개선에는 **ChatGPT**를 사용합니다. 아직 다듬어지지 않은 부분이 있을 수 있습니다. 문제가 있다면 이슈를 등록해 주세요.

## 🙏 감사의 말

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): 상세 모드의 영감(여러 사전이 있는 스크롤 팝업, 발음, 오프라인 사전, 저장한 단어).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): 암기 카드와, ESH가 저장한 단어를 보내는 부가 기능.
- [**PotPlayer**](https://potplayer.tv/): 자막 슬라이드와 자막 브라우저의 영감.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): 메뉴의 디자인과 슬라이드 전환 효과를 참고했습니다.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): 아이디어, 의견, 테스트.

## 📄 라이선스

ESH는 [GNU General Public License v3.0](../../LICENSE)으로 배포되는 자유 소프트웨어입니다.
