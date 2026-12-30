<div align="center">

# Extended Subtitle Helper (ESH) pour mpv

**ESH** est une extension de traduction de sous-titres pour [mpv](https://mpv.io) sous **Windows, Linux et macOS**. Apprenez des langues en regardant des films, des séries et des animes.

Survolez un mot pour voir sa traduction ou activez les sous-titres bilingues pour lire simultanément l’original et sa traduction. Retrouvez une réplique dans le navigateur de sous-titres, réécoutez-la et créez une carte Anki avec du son et une capture d’écran. ESH prend en charge les services de traduction en ligne, la traduction par IA et les modèles de langue locaux.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Español](README.es.md) · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · **Français** · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>Traduit par IA ; le README anglais fait référence.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Traduction au survol" width="720">

</div>

---

## ✨ Fonctionnalités

| | |
|---|---|
| 🖱️ **Traduction au survol** | Laissez le pointeur sur un mot et une infobulle affiche sa traduction. La vidéo peut se mettre en pause pendant la lecture. |
| 📖 **Mode détaillé** | Une fenêtre facultative plus complète : phonétique, entrées de dictionnaire, définitions, exemples. Écoutez le mot à voix haute. |
| 💾 **Enregistrement des mots** | Un clic ajoute un mot, ses traductions et sa ligne de sous-titre à une liste TSV et, si vous voulez, une carte avec du son et une capture d’écran dans Anki. |
| 🔤 **Click-a-Word** | Cliquez sur un mot pour l’ouvrir dans un traducteur ou un dictionnaire (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge, etc.). |
| ✂️ **Sélection de mots** | Maintenez Ctrl et glissez sur plusieurs mots pour traduire une expression en direct ; relâchez pour l’ouvrir dans un navigateur. |
| 🌐 **Rechercher dans le navigateur** | Une touche envoie le sous-titre courant à un site de traduction et met la vidéo en pause pendant que vous lisez. |
| 🔁 **Traduction automatique** | Chaque sous-titre est traduit pendant la lecture et affiché à côté de l’original. |
| 🤖 **Traduction par IA** | ChatGPT, Claude, Gemini, DeepSeek et d’autres, ou un modèle sur votre ordinateur (Ollama, LM Studio). |
| 🎞️ **Glissement des sous-titres** | Les sous-titres montent quand la barre de lecture apparaît et redescendent quand elle disparaît. Compatible avec uosc, l’OSC de mpv, ModernZ, etc. |
| 🗂️ **Navigateur de sous-titres** | Une fenêtre indépendante listant toutes les lignes d’une piste : elle suit la lecture, permet la recherche et l’accès à une réplique par double-clic, et affiche une seconde langue côte à côte. |
| 🎨 **Menu des réglages** | Tout se configure dans le lecteur : plusieurs thèmes de menu, plus de 30 thèmes de couleurs et 49 langues d’interface. |

La traduction au survol et la traduction automatique fonctionnent dans le lecteur et ne nécessitent aucun compte : le service par défaut (MyMemory) est gratuit et sans clé.

## 📸 Captures d’écran

| | |
|---|---|
| ![Mode détaillé](../../assets/screenshots/detailed-mode.png)<br>**Mode détaillé** | ![Sélection de mots](../../assets/screenshots/word-selection.png)<br>**Sélection de mots** |
| ![Traduction automatique](../../assets/screenshots/auto-translation.png)<br>**Traduction automatique** | ![Glissement des sous-titres](../../assets/screenshots/subtitle-slide.png)<br>**Glissement des sous-titres** |
| ![Navigateur de sous-titres](../../assets/screenshots/subtitle-browser.png)<br>**Navigateur de sous-titres** | ![Menu des réglages](../../assets/screenshots/settings-menu.png)<br>**Menu des réglages** |
| ![Toutes les options dans le lecteur](../../assets/screenshots/settings-menu-hover.png)<br>**Toutes les options dans le lecteur** | ![Fenêtre de bienvenue](../../assets/screenshots/welcome-window.png)<br>**Fenêtre de bienvenue** |

## 🚀 Installation

Installez **mpv 0.41 ou plus récent**, puis utilisez l’installateur de la page [Releases](../../../../releases) :

| Système | Télécharger | Lancer |
|---|---|---|
| Windows | `install-windows.zip` | double-clic sur le `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

Sous Linux et macOS, vous pouvez également télécharger et exécuter le programme d’installation en une seule commande dans le terminal :

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

L’installateur trouve votre dossier de configuration mpv (sous Windows aussi un mpv portable ; s’il y en a plusieurs, il demande), télécharge le dernier ESH et l’installe. **Relancez-le pour mettre à jour** ; l’installateur met esh.conf à jour tout en conservant les valeurs de vos réglages. Il propose une sauvegarde avant de reconstruire le fichier, car les commentaires personnalisés et les réglages obsolètes sont supprimés. Il utilise la langue de votre système (toutes les langues du menu) et vous indique quels programmes facultatifs manquent et comment les installer. Mise à jour possible depuis le lecteur : **Alt+m, Mise à jour**. Avec `--check` (Windows : `-Check`), il ne fait que chercher les mises à jour. Voir [Installation](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-fr).

<details>
<summary><b>Installation manuelle</b></summary>

<br>

Copiez les dossiers `scripts` et `script-opts` de ce dépôt dans votre dossier de configuration mpv :

| Système | Dossier de configuration |
|---|---|
| Windows | `%APPDATA%\mpv\` (ou `portable_config` à côté de `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

Le dossier `scripts/esh/` et le fichier `script-opts/esh.conf` doivent garder ces noms.

</details>

ESH appelle `curl` pour joindre les services de traduction (inclus dans Windows 10/11 et macOS ; sous Linux, installez-le avec votre gestionnaire de paquets).

<details>
<summary><b>Suppléments facultatifs</b></summary>

<br>

| Pour | Il faut |
|---|---|
| La fenêtre du navigateur de sous-titres | Python 3 et `pywebview` (`pip install pywebview` ; Arch : `python-pywebview` ; Debian/Ubuntu : `python3-webview`) |
| Polices intégrées à la vidéo, regroupement des phrases scindées, pistes non Matroska dans le navigateur de sous-titres | `ffmpeg` et `ffprobe` |
| Lire un mot à voix haute | `mpv` ou `ffplay` dans le `PATH` |

Tous les détails par système sont dans [Installation](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-fr).

</details>

## ⚡ Démarrage rapide

1. Lancez mpv. Une petite **fenêtre de bienvenue** demande la **langue source** (celle des sous-titres, ou `auto`) et la **langue cible** ; puis appuyez sur **Terminé**.
2. Lisez une vidéo avec sous-titres et laissez le pointeur sur un mot.
3. Appuyez sur `Alt+m` à tout moment pour ouvrir le menu des réglages.

### Touches par défaut

| Action | Touche |
|---|---|
| Ouvrir le sous-titre sur un site | `c` |
| Traduction automatique activée/désactivée | `Alt+t` |
| Traduction au survol activée/désactivée | `Alt+h` |
| Mode détaillé activé/désactivé | `Alt+d` |
| Menu des réglages | `Alt+m` |
| Navigateur de sous-titres | `Alt+b` |
| Copier le sous-titre | `Ctrl+Alt+c` |
| Copier la traduction | `Ctrl+Shift+c` |
| Ouvrir un mot sur un site | clic gauche sur le mot |
| Traduire et ouvrir une expression | `Ctrl` + glisser sur les mots |
| Enregistrer le mot | clic du milieu sur le mot |
| Mode détaillé : lire à voix haute | clic droit sur le mot |

Chaque touche peut être changée ou désactivée dans le menu, sous **Raccourcis clavier**.

## 🔒 Confidentialité

Le texte des sous-titres et les mots pointés sont envoyés au service choisi (ou restent sur votre ordinateur avec un modèle local). Les clés API sont enregistrées en clair dans `esh.conf` : ne partagez pas ce fichier. Détails : [Confidentialité et sécurité](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-fr).

## 📚 Documentation

Consultez le [Wiki d’ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-fr) pour la [référence des réglages](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-fr), les [services de traduction et la configuration de l’IA](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-fr) et le [dépannage](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-fr).

## 🤖 Transparence sur l’IA

Ce projet a été **entièrement écrit par IA** et **testé par des humains**. Le développement est assuré par **Claude**, et **ChatGPT** est utilisé pour les corrections et les améliorations. Il peut rester quelques imperfections ; merci de signaler tout problème.

## 🙏 Remerciements

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): l’inspiration du mode détaillé (fenêtre défilante à plusieurs dictionnaires, prononciation, dictionnaires hors ligne et mots enregistrés).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): les cartes mémoire et l’extension par laquelle ESH envoie les mots enregistrés.
- [**PotPlayer**](https://potplayer.tv/): l’inspiration du glissement et du navigateur de sous-titres.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): l’apparence et le glissement des menus en sont inspirés.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): idées, retours et tests.

## 📄 Licence

ESH est un logiciel libre sous [GNU General Public License v3.0](../../LICENSE).
