<div align="center">

# mpv 向け Extended Subtitle Helper (ESH)

**ESH** は **Windows、Linux、macOS** 用の [mpv](https://mpv.io) で利用できる字幕翻訳プラグインです。映画やドラマ、アニメなどを見ながら語学学習ができます。

単語にマウスポインターを合わせると翻訳が表示されます。二言語字幕を有効にして、原文と訳文を同時に読むこともできます。字幕ブラウザでセリフを検索してもう一度再生し、音声やスクリーンショット付きの Anki 学習カードを作成できます。ESH はオンラインの翻訳サービス、AI 翻訳、ローカルの言語モデルに対応しています。

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · **日本語** · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="ホバー翻訳" width="720">

</div>

---

## ✨ 機能

| | |
|---|---|
| 🖱️ **ホバー翻訳** | 単語にマウスポインターを合わせると、ポップアップに訳文が表示されます。読んでいる間、動画を一時停止できます。 |
| 📖 **詳細モード** | 発音記号、辞書の項目、語義、例文を表示する詳細なポップアップに切り替えられます。単語の読み上げにも対応しています。 |
| 💾 **単語の保存** | ワンクリックで単語、訳語、字幕の行を TSV ファイルに保存できます。必要に応じて、音声とスクリーンショット付きのカードを Anki に追加することもできます。 |
| 🔤 **Click-a-Word** | 単語をクリックすると翻訳サイトや辞書で開きます（Google、DeepL、Linguee、Wiktionary、Oxford、Cambridge など）。 |
| ✂️ **単語選択** | Ctrl を押しながら複数の単語をドラッグすると、語句の翻訳がリアルタイムで表示されます。マウスボタンを離すとブラウザで開きます。 |
| 🌐 **ブラウザで検索** | キーを1つ押すだけで現在の字幕を翻訳サイトに送信し、読んでいる間は動画を一時停止します。 |
| 🔁 **自動翻訳** | 再生に合わせてすべての字幕を翻訳し、原文の横に表示します。 |
| 🤖 **AI 翻訳** | ChatGPT、Claude、Gemini、DeepSeek などのモデルや、ローカル環境のモデル（Ollama、LM Studio）を使えます。 |
| 🎞️ **字幕スライド** | 再生バーが出ると字幕が上がり、隠れると下がります。uosc、mpv 標準の OSC、ModernZ などで動作します。 |
| 🗂️ **字幕ブラウザ** | 字幕トラックのすべての行を独立したウィンドウに表示します。再生位置に追従し、検索やダブルクリックでのシーク、別の言語の字幕を並べて表示できます。 |
| 🎨 **設定メニュー** | プレーヤー内ですべて設定できます。複数のメニューテーマ、30 種類以上のカラーテーマ、49 種類の表示言語に対応しています。 |

ホバー翻訳と自動翻訳はアカウントなしでプレーヤー内で動きます。既定のサービスである MyMemory は無料で、API キーも不要です。

## 📸 スクリーンショット

| | |
|---|---|
| ![詳細モード](../../assets/screenshots/detailed-mode.png)<br>**詳細モード** | ![単語選択](../../assets/screenshots/word-selection.png)<br>**単語選択** |
| ![自動翻訳](../../assets/screenshots/auto-translation.png)<br>**自動翻訳** | ![字幕スライド](../../assets/screenshots/subtitle-slide.png)<br>**字幕スライド** |
| ![字幕ブラウザ](../../assets/screenshots/subtitle-browser.png)<br>**字幕ブラウザ** | ![設定メニュー](../../assets/screenshots/settings-menu.png)<br>**設定メニュー** |
| ![すべての設定がプレーヤー内に](../../assets/screenshots/settings-menu-hover.png)<br>**すべての設定がプレーヤー内に** | ![ようこそ画面](../../assets/screenshots/welcome-window.png)<br>**ようこそ画面** |

## 🚀 インストール

**mpv 0.41 以降**をインストールしてから、[Releases](../../../../releases) ページのインストーラーを使います：

| システム | ダウンロード | 実行 |
|---|---|---|
| Windows | `install-windows.zip` | `.bat` をダブルクリック |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Linux と macOS では、ターミナルで次のコマンドを実行するだけで、インストーラーのダウンロードと起動ができます。

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

インストーラーは mpv の設定フォルダーを検索し（Windows ではポータブル版も検索し、複数見つかれば選択を求めます）、最新の ESH をダウンロードしてインストールします。**更新するにはもう一度実行してください**。インストーラーは現在の設定値を維持したまま esh.conf の構成を最新版に更新します。自分で追加したコメントや廃止された設定項目は削除されるため、ファイルを再構成する前にバックアップするか尋ねます。インストーラーはシステムの言語で表示され（メニューに対応するすべての言語をサポート）、不足している任意の追加プログラムとそのインストール方法を案内します。プレーヤーからも更新できます：**Alt+m、更新**。`--check`（Windows は `-Check`）を付けると更新の確認だけを行います。詳しくは [インストール](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ja)。

<details>
<summary><b>手動インストール</b></summary>

<br>

このリポジトリの `scripts` と `script-opts` フォルダーを mpv の設定フォルダーにコピーします：

| システム | 設定フォルダー |
|---|---|
| Windows | `%APPDATA%\mpv\` （または `mpv.exe` の隣の `portable_config`） |
| Linux / macOS | `~/.config/mpv/` |

`scripts/esh/` フォルダーと `script-opts/esh.conf` はこの名前のままにしてください。

</details>

ESH は翻訳サービスへの接続に `curl` を使います（Windows 10/11 と macOS には同梱。Linux ではパッケージマネージャーで導入してください）。

<details>
<summary><b>任意の追加プログラム</b></summary>

<br>

| 用途 | 必要なもの |
|---|---|
| 字幕ブラウザのウィンドウ | Python 3 と `pywebview`（`pip install pywebview`。Arch: `python-pywebview`、Debian/Ubuntu: `python3-webview`） |
| 動画に埋め込まれたフォント、分割された文の結合、字幕ブラウザでの Matroska 以外のトラック | `ffmpeg` と `ffprobe` |
| 単語の読み上げ | `PATH` 上の `mpv` または `ffplay` |

各システムの詳細は [インストール](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-ja) にあります。

</details>

## ⚡ クイックスタート

1. mpv を起動します。小さな**ようこそ画面**で**翻訳元の言語**（字幕の言語、または `auto`）と **翻訳先の言語**を選び、**完了** を押します。
2. 字幕付きの動画を再生し、単語にポインターを置きます。
3. `Alt+m` でいつでも設定メニューを開けます。

### 既定のキー

| 操作 | キー |
|---|---|
| 字幕をウェブサイトで開く | `c` |
| 自動翻訳のオン / オフ | `Alt+t` |
| ホバー翻訳のオン / オフ | `Alt+h` |
| 詳細モードのオン / オフ | `Alt+d` |
| 設定メニュー | `Alt+m` |
| 字幕ブラウザ | `Alt+b` |
| 字幕をコピー | `Ctrl+Alt+c` |
| 翻訳をコピー | `Ctrl+Shift+c` |
| 単語をウェブサイトで開く | 単語を左クリック |
| フレーズを訳して開く | `Ctrl` + 単語をドラッグ |
| 単語を保存 | 単語を中クリック |
| 詳細モード：読み上げ | 単語を右クリック |

どのキーもメニューの **キー割り当て** で変更・無効化できます。

## 🔒 プライバシー

字幕のテキストとポインターを合わせた単語は、選択した翻訳サービスに送信されます（ローカル AI モデルならパソコン内に留まります）。API キーは `esh.conf` に平文で保存されるため、このファイルは共有しないでください。詳細：[プライバシーとセキュリティ](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-ja)。

## 📚 ドキュメント

[ESH Wiki](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-ja) では、[設定リファレンス](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-ja)、[翻訳サービスと AI の設定](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-ja)、[トラブルシューティング](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-ja) をご覧いただけます。

## 🤖 AI の利用について

このプロジェクトのコードは **すべて AI が記述** し、**人間がテスト** しています。開発には **Claude** を、修正や改善には **ChatGPT** を使用しています。不完全な点が残っている可能性があります。問題を見つけたら、Issue を作成してください。

## 🙏 謝辞

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): 詳細モードの着想元（複数の辞書を利用できるスクロール式のポップアップ、発音、オフライン辞書、単語の保存）。
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): 暗記カードと、ESH が保存した単語を送るアドオン。
- [**PotPlayer**](https://potplayer.tv/): 字幕スライドと字幕ブラウザの着想元。
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): メニューの外観とスライドの手本。
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): アイデア、意見、テスト。

## 📄 ライセンス

ESH は [GNU General Public License v3.0](../../LICENSE) で公開されるフリーソフトウェアです。
