<div align="center">

# Extended Subtitle Helper (ESH) para mpv

**ESH** é uma extensão de tradução de legendas para o [mpv](https://mpv.io) em **Windows, Linux e macOS**. Aprenda idiomas enquanto vê filmes, séries e anime.

Passe o rato sobre uma palavra para ver a tradução ou ative as legendas bilingues para ler o original e a tradução em simultâneo. Pesquise uma fala no navegador de legendas, volte a reproduzi-la e crie um cartão Anki com áudio e uma captura de ecrã. O ESH suporta serviços de tradução online, tradução por IA e modelos de linguagem locais.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · **Português (Portugal)** · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)


<sub>Traduzido por IA; o README em inglês é a referência.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Tradução ao passar o rato" width="720">

</div>

---

## ✨ Funcionalidades

| | |
|---|---|
| 🖱️ **Tradução ao passar o rato** | Coloque o ponteiro sobre uma palavra e um pop-up mostra a tradução. O vídeo pode ficar em pausa enquanto lê. |
| 📖 **Modo detalhado** | Uma janela opcional mais completa: fonética, entradas de dicionário, definições, exemplos. Ouça a palavra. |
| 💾 **Guardar palavras** | Com um clique, guarde uma palavra, as suas traduções e a respetiva linha de legenda numa lista TSV e, se quiser, crie um cartão Anki com áudio e uma captura de ecrã. |
| 🔤 **Click-a-Word** | Clique numa palavra para a abrir num tradutor ou dicionário (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge e outros). |
| ✂️ **Seleção de palavras** | Mantenha Ctrl premido e arraste sobre várias palavras para traduzir uma expressão em tempo real; largue para a abrir no navegador. |
| 🌐 **Pesquisar no navegador** | Uma tecla envia a legenda atual para um sítio web de tradução e pausa o vídeo enquanto lê. |
| 🔁 **Tradução automática** | Cada legenda é traduzida durante a reprodução e mostrada ao lado do original. |
| 🤖 **Tradução por IA** | ChatGPT, Claude, Gemini, DeepSeek e outros, ou um modelo no seu computador (Ollama, LM Studio). |
| 🎞️ **Deslize das legendas** | As legendas sobem quando aparece a barra de reprodução e descem quando se esconde. Funciona com uosc, o OSC do mpv, ModernZ e outros. |
| 🗂️ **Navegador de legendas** | Uma janela independente com todas as linhas de uma pista: acompanha a reprodução, permite pesquisar e aceder a uma fala com um duplo clique, e mostra um segundo idioma lado a lado. |
| 🎨 **Menu de definições** | Tudo se configura no leitor: vários temas de menu, mais de 30 temas de cores e 49 idiomas da interface. |

A tradução ao passar o rato e a tradução automática funcionam no próprio leitor e não requerem uma conta: o serviço predefinido (MyMemory) é gratuito e não pede chave.

## 📸 Capturas de ecrã

| | |
|---|---|
| ![Modo detalhado](../../assets/screenshots/detailed-mode.png)<br>**Modo detalhado** | ![Seleção de palavras](../../assets/screenshots/word-selection.png)<br>**Seleção de palavras** |
| ![Tradução automática](../../assets/screenshots/auto-translation.png)<br>**Tradução automática** | ![Deslize das legendas](../../assets/screenshots/subtitle-slide.png)<br>**Deslize das legendas** |
| ![Navegador de legendas](../../assets/screenshots/subtitle-browser.png)<br>**Navegador de legendas** | ![Menu de definições](../../assets/screenshots/settings-menu.png)<br>**Menu de definições** |
| ![Todas as opções no leitor](../../assets/screenshots/settings-menu-hover.png)<br>**Todas as opções no leitor** | ![Janela de boas-vindas](../../assets/screenshots/welcome-window.png)<br>**Janela de boas-vindas** |

## 🚀 Instalação

Instale o **mpv 0.41 ou mais recente** e use o instalador da página [Releases](../../../../releases):

| Sistema | Transferir | Executar |
|---|---|---|
| Windows | `install-windows.zip` | duplo clique no `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Em Linux e macOS, também pode transferir e executar o instalador com um único comando no terminal:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

O instalador encontra a pasta de configuração do mpv (no Windows também um mpv portátil; se houver vários, pergunta), transfere o ESH mais recente e instala-o. **Volte a executá-lo para atualizar**; o instalador atualiza o esh.conf, mantendo os valores das suas definições. Oferece uma cópia de segurança antes de reconstruir o ficheiro, uma vez que os comentários personalizados e as definições obsoletas são removidos. Apresenta as mensagens no idioma do seu sistema (todos os idiomas do menu) e indica os programas opcionais em falta e como os instalar. Pode atualizar a partir do leitor: **Alt+m, Atualização**. Com `--check` (Windows: `-Check`) apenas procura atualizações. Mais em [Instalação](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-pt-pt).

<details>
<summary><b>Instalar à mão</b></summary>

<br>

Copie as pastas `scripts` e `script-opts` deste repositório para a pasta de configuração do mpv:

| Sistema | Pasta de configuração |
|---|---|
| Windows | `%APPDATA%\mpv\` (ou `portable_config` junto a `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

A pasta `scripts/esh/` e o ficheiro `script-opts/esh.conf` têm de manter estes nomes.

</details>

O ESH usa o `curl` para chegar aos serviços de tradução (incluído no Windows 10/11 e macOS; no Linux instale-o com o gestor de pacotes).

<details>
<summary><b>Extras opcionais</b></summary>

<br>

| Para | É preciso |
|---|---|
| Janela do navegador de legendas | Python 3 e `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Tipos de letra incorporados no vídeo, união de frases divididas, pistas não Matroska no navegador de legendas | `ffmpeg` e `ffprobe` |
| Ler uma palavra em voz alta | `mpv` ou `ffplay` no `PATH` |

Todos os detalhes por sistema estão em [Instalação](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-pt-pt).

</details>

## ⚡ Início rápido

1. Abra o mpv. Uma pequena **janela de boas-vindas** pede a **Idioma de origem** (a das legendas, ou `auto`) e a **Idioma de destino**; depois prima **Concluir**.
2. Reproduza um vídeo com legendas e pouse o ponteiro numa palavra.
3. Prima `Alt+m` a qualquer momento para abrir o menu de definições.

### Teclas predefinidas

| Ação | Tecla |
|---|---|
| Abrir a legenda num sítio web | `c` |
| Ativar/desativar tradução automática | `Alt+t` |
| Ativar/desativar tradução ao passar o rato | `Alt+h` |
| Ativar/desativar modo detalhado | `Alt+d` |
| Menu de definições | `Alt+m` |
| Navegador de legendas | `Alt+b` |
| Copiar legenda | `Ctrl+Alt+c` |
| Copiar tradução | `Ctrl+Shift+c` |
| Abrir uma palavra num sítio web | clique esquerdo na palavra |
| Traduzir e abrir uma expressão | `Ctrl` + arrastar sobre as palavras |
| Guardar a palavra | clique do meio na palavra |
| Modo detalhado: ler em voz alta | clique direito na palavra |

Todas as teclas podem ser alteradas ou desativadas no menu, em **Atalhos**.

## 🔒 Privacidade

O texto das legendas e as palavras sob o ponteiro do rato são enviados ao serviço escolhido (ou ficam no computador com um modelo local). As chaves de API ficam em texto simples no `esh.conf`; não partilhe esse ficheiro. Detalhes: [Privacidade e segurança](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-pt-pt).

## 📚 Documentação

Consulte a [Wiki do ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-pt-pt) para a [referência das definições](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-pt-pt), os [serviços de tradução e a configuração de IA](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-pt-pt) e a [resolução de problemas](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-pt-pt).

## 🤖 Declaração sobre IA

Este projeto foi **escrito inteiramente por IA** e **testado por pessoas**. O desenvolvimento é feito com o **Claude**, sendo o **ChatGPT** utilizado para correções e aperfeiçoamentos. Podem existir algumas imperfeições; abra uma issue no GitHub se encontrar um problema.

## 🙏 Agradecimentos

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): a inspiração do modo detalhado (pop-up com deslocamento e vários dicionários, pronúncia, dicionários offline e palavras guardadas).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): cartões de memória e a extensão através da qual o ESH envia as palavras guardadas.
- [**PotPlayer**](https://potplayer.tv/): a inspiração para o deslize e o navegador de legendas.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): o aspeto e o deslizar dos menus seguem este modelo.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): ideias, opiniões e testes.

## 📄 Licença

O ESH é software livre sob a [GNU General Public License v3.0](../../LICENSE).
