<div align="center">

# Extended Subtitle Helper (ESH) para mpv

O **ESH** é um plugin de tradução de legendas para o [mpv](https://mpv.io) no **Windows, Linux e macOS**. Use-o para aprender idiomas enquanto assiste a filmes, séries e animes.

Passe o ponteiro sobre uma palavra para ver a tradução ou ative as legendas duplas para ler o original e a tradução juntos. Pesquise uma fala no navegador de legendas, reproduza-a novamente e crie um cartão do Anki com áudio e captura de tela. O ESH oferece suporte a serviços de tradução online, tradução por IA e modelos de linguagem locais.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · **Português (Brasil)** · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>Traduzido por IA; o README em inglês é a referência.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Tradução ao passar o ponteiro" width="720">

</div>

---

## ✨ Recursos

| | |
|---|---|
| 🖱️ **Tradução ao passar o ponteiro** | Pare o ponteiro sobre uma palavra e um pop-up mostra a tradução. O vídeo pode pausar enquanto você lê. |
| 📖 **Modo detalhado** | Uma janela opcional mais completa: fonética, verbetes de dicionário, definições, exemplos. Ouça a palavra. |
| 💾 **Salvar palavras** | Um clique adiciona uma palavra, as traduções e a linha da legenda a uma lista TSV e, se quiser, um cartão com áudio e captura de tela ao Anki. |
| 🔤 **Click-a-Word** | Clique em uma palavra para abri-la em um tradutor ou dicionário (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge e outros). |
| ✂️ **Seleção de palavras** | Segure Ctrl e arraste sobre várias palavras para traduzir uma expressão na hora; solte para abri-la no navegador. |
| 🌐 **Pesquisar no navegador** | Uma tecla envia a legenda atual a um site de tradução e pausa o vídeo enquanto você lê. |
| 🔁 **Tradução automática** | Cada legenda é traduzida durante a reprodução e exibida ao lado do original. |
| 🤖 **Tradução por IA** | Use ChatGPT, Claude, Gemini, DeepSeek e outros, ou um modelo no seu computador (Ollama, LM Studio). |
| 🎞️ **Deslocamento das legendas** | As legendas sobem quando a barra de reprodução aparece e descem quando ela some. Funciona com uosc, o OSC do mpv, ModernZ e outros. |
| 🗂️ **Navegador de legendas** | Uma janela separada com todas as linhas de uma faixa: acompanha a reprodução, pesquisa, vai até a fala com um clique duplo e mostra um segundo idioma ao lado. |
| 🎨 **Menu de configurações** | Tudo é configurado no player: vários temas de menu, mais de 30 temas de cores e 49 idiomas de interface. |

A tradução ao passar o ponteiro e a tradução automática funcionam diretamente no player, sem precisar de conta: o serviço padrão (MyMemory) é gratuito e não pede chave.

## 📸 Capturas de tela

| | |
|---|---|
| ![Modo detalhado](../../assets/screenshots/detailed-mode.png)<br>**Modo detalhado** | ![Seleção de palavras](../../assets/screenshots/word-selection.png)<br>**Seleção de palavras** |
| ![Tradução automática](../../assets/screenshots/auto-translation.png)<br>**Tradução automática** | ![Deslocamento das legendas](../../assets/screenshots/subtitle-slide.png)<br>**Deslocamento das legendas** |
| ![Navegador de legendas](../../assets/screenshots/subtitle-browser.png)<br>**Navegador de legendas** | ![Menu de configurações](../../assets/screenshots/settings-menu.png)<br>**Menu de configurações** |
| ![Todas as opções no player](../../assets/screenshots/settings-menu-hover.png)<br>**Todas as opções no player** | ![Janela de boas-vindas](../../assets/screenshots/welcome-window.png)<br>**Janela de boas-vindas** |

## 🚀 Instalação

Instale o **mpv 0.41 ou mais novo** e use o instalador da página [Releases](../../../../releases):

| Sistema | Baixar | Executar |
|---|---|---|
| Windows | `install-windows.zip` | clique duas vezes no `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

No Linux e no macOS, você também pode baixar e executar o instalador com um único comando no terminal:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

O instalador encontra a pasta de configuração do mpv (no Windows também um mpv portátil; se houver vários, ele pergunta), baixa o ESH mais recente e instala. **Execute-o de novo para atualizar**; o instalador atualiza o esh.conf, preservando os valores das suas configurações. Ele oferece um backup antes de reconstruir o arquivo, pois comentários personalizados e configurações obsoletas são removidos. Ele usa o idioma do sistema (todos os idiomas do menu) e avisa quais programas opcionais faltam e como instalá-los. Dá para atualizar pelo player: **Alt+m, Atualização**. Com `--check` (Windows: `-Check`) ele só procura atualizações. Mais em [Instalação](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-pt).

<details>
<summary><b>Instalar manualmente</b></summary>

<br>

Copie as pastas `scripts` e `script-opts` deste repositório para a pasta de configuração do mpv:

| Sistema | Pasta de configuração |
|---|---|
| Windows | `%APPDATA%\mpv\` (ou `portable_config` ao lado de `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

A pasta `scripts/esh/` e o arquivo `script-opts/esh.conf` precisam manter esses nomes.

</details>

O ESH usa o `curl` para acessar os serviços de tradução (já vem no Windows 10/11 e macOS; no Linux instale pelo gerenciador de pacotes).

<details>
<summary><b>Extras opcionais</b></summary>

<br>

| Para | Você precisa de |
|---|---|
| Janela do navegador de legendas | Python 3 e `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Fontes embutidas no vídeo, junção de frases quebradas, faixas não Matroska no navegador de legendas | `ffmpeg` e `ffprobe` |
| Ler uma palavra em voz alta | `mpv` ou `ffplay` no `PATH` |

Todos os detalhes por sistema estão em [Instalação](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-pt).

</details>

## ⚡ Início rápido

1. Abra o mpv. Uma pequena **janela de boas-vindas** pede o **idioma de origem** (o das legendas, ou `auto`) e o **idioma de destino**; depois pressione **Concluir**.
2. Reproduza um vídeo com legendas e pare o ponteiro sobre uma palavra.
3. Pressione `Alt+m` a qualquer momento para abrir o menu de configurações.

### Teclas padrão

| Ação | Tecla |
|---|---|
| Abrir a legenda em um site | `c` |
| Tradução automática ligar / desligar | `Alt+t` |
| Tradução ao passar o ponteiro ligar / desligar | `Alt+h` |
| Modo detalhado ligar / desligar | `Alt+d` |
| Menu de configurações | `Alt+m` |
| Navegador de legendas | `Alt+b` |
| Copiar a legenda | `Ctrl+Alt+c` |
| Copiar tradução | `Ctrl+Shift+c` |
| Abrir uma palavra em um site | clique esquerdo na palavra |
| Traduzir e abrir uma expressão | `Ctrl` + arrastar sobre as palavras |
| Salvar a palavra | clique do meio na palavra |
| Modo detalhado: ler em voz alta | clique direito na palavra |

Todas as teclas podem ser alteradas ou desativadas no menu, em **Atalhos**.

## 🔒 Privacidade

O texto das legendas e as palavras apontadas são enviados ao serviço escolhido (ou ficam no computador com um modelo de IA local). As chaves de API ficam em texto simples (sem criptografia) no `esh.conf`; não compartilhe esse arquivo. Detalhes: [Privacidade e segurança](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-pt).

## 📚 Documentação

Consulte a [wiki do ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-pt) para ver a [referência de configurações](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-pt), os [serviços de tradução e a configuração de IA](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-pt) e a [solução de problemas](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-pt).

## 🤖 Aviso sobre IA

Este projeto foi **escrito inteiramente por IA** e **testado por pessoas**. O desenvolvimento é feito com o **Claude**, e o **ChatGPT** é usado para correções e aprimoramentos. Eventuais falhas podem ocorrer; se encontrar alguma, abra uma issue.

## 🙏 Créditos

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): a inspiração do modo detalhado (janela rolável com vários dicionários, pronúncia, dicionários offline e palavras salvas).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): cartões de memorização e o complemento pelo qual o ESH envia as palavras salvas.
- [**PotPlayer**](https://potplayer.tv/): a inspiração para o deslocamento das legendas e o navegador de legendas.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): a aparência e o deslizar dos menus seguem esse modelo.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): ideias, opiniões e testes.

## 📄 Licença

O ESH é software livre sob a [GNU General Public License v3.0](../../LICENSE).
