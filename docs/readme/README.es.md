<div align="center">

# Extended Subtitle Helper (ESH) para mpv

**ESH** es un complemento de traducción de subtítulos para [mpv](https://mpv.io) en **Windows, Linux y macOS**. Aprende idiomas mientras ves películas, series y anime.

Deja el puntero sobre una palabra para ver su traducción, o activa los subtítulos dobles para leer el original y la traducción a la vez. Busca una línea en el explorador de subtítulos, reprodúcela de nuevo y crea una tarjeta de Anki con audio y una captura de pantalla. ESH admite servicios de traducción en línea, traducción con IA y modelos de lenguaje locales.

[English](../../README.md) · [العربية](README.ar.md) · [Беларуская](README.be.md) · [Български](README.bg.md) · [বাংলা](README.bn.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · **Español** · [Eesti](README.et.md) · [فارسی](README.fa.md) · [Suomi](README.fi.md) · [Filipino](README.fil.md) · [Français](README.fr.md) · [हिन्दी](README.hi.md) · [Hrvatski](README.hr.md) · [Magyar](README.hu.md) · [Հայերեն](README.hy.md) · [Bahasa Indonesia](README.id.md) · [Italiano](README.it.md) · [日本語](README.ja.md) · [ქართული](README.ka.md) · [Қазақша](README.kk.md) · [한국어](README.ko.md) · [Lietuvių](README.lt.md) · [Latviešu](README.lv.md) · [Bahasa Melayu](README.ms.md) · [Norsk bokmål](README.nb.md) · [Nederlands](README.nl.md) · [Polski](README.pl.md) · [Português (Brasil)](README.pt.md) · [Português (Portugal)](README.pt-pt.md) · [Română](README.ro.md) · [Русский](README.ru.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Српски](README.sr.md) · [Svenska](README.sv.md) · [தமிழ்](README.ta.md) · [ไทย](README.th.md) · [Türkçe](README.tr.md) · [Українська](README.uk.md) · [اردو](README.ur.md) · [Oʻzbekcha](README.uz.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.zh.md) · [繁體中文](README.zh-tw.md)

<sub>Traducido por IA; la referencia es el README en inglés.</sub>

[![version](https://img.shields.io/github/v/release/Tsune-Reient/mpv-extended-subtitle-helper?label=version&color=blue)](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)
![mpv](https://img.shields.io/badge/mpv-0.41%2B-8a2be2)
![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20macOS-lightgrey)
![license](https://img.shields.io/badge/license-GPL--3.0-green)

<br>

<img src="../../assets/screenshots/hover.png" alt="Traducción al pasar el puntero" width="720">

</div>

---

## ✨ Funciones

| | |
|---|---|
| 🖱️ **Traducción al pasar el puntero** | Deja el puntero sobre una palabra y una ventana emergente muestra su traducción. El vídeo puede pausarse mientras lees. |
| 📖 **Modo detallado** | Una ventana opcional más completa: fonética, entradas de diccionario, definiciones y ejemplos. Escucha la palabra en voz alta. |
| 💾 **Guardar palabras** | Un clic añade una palabra, sus traducciones y su línea de subtítulo a una lista TSV y, si quieres, una tarjeta con audio y captura de pantalla a Anki. |
| 🔤 **Click-a-Word** | Haz clic en una palabra para abrirla en un traductor o diccionario (Google, DeepL, Linguee, Wiktionary, Oxford, Cambridge y más). |
| ✂️ **Selección de palabras** | Mantén Ctrl y arrastra sobre varias palabras para traducir una frase al momento; suelta para abrirla en el navegador. |
| 🌐 **Buscar en el navegador** | Una tecla envía el subtítulo actual a una web de traducción y pausa el vídeo mientras lees. |
| 🔁 **Traducción automática** | Cada subtítulo se traduce durante la reproducción y se muestra junto al original. |
| 🤖 **Traducción con IA** | Usa ChatGPT, Claude, Gemini, DeepSeek y otros, o un modelo en tu ordenador (Ollama, LM Studio). |
| 🎞️ **Deslizamiento de subtítulos** | Los subtítulos suben cuando aparece la barra de reproducción y bajan cuando se oculta. Funciona con uosc, el OSC de mpv, ModernZ y más. |
| 🗂️ **Explorador de subtítulos** | Una ventana aparte con todas las líneas de una pista: sigue la reproducción, busca, va a la línea con doble clic y muestra un segundo idioma al lado. |
| 🎨 **Menú de ajustes** | Todo se configura dentro del reproductor: varios temas de menú, más de 30 temas de color y 49 idiomas de interfaz. |

La traducción al pasar el puntero y la traducción automática funcionan dentro del reproductor y sin cuenta: el servicio por defecto (MyMemory) es gratuito y no pide clave.

## 📸 Capturas

| | |
|---|---|
| ![Modo detallado](../../assets/screenshots/detailed-mode.png)<br>**Modo detallado** | ![Selección de palabras](../../assets/screenshots/word-selection.png)<br>**Selección de palabras** |
| ![Traducción automática](../../assets/screenshots/auto-translation.png)<br>**Traducción automática** | ![Deslizamiento de subtítulos](../../assets/screenshots/subtitle-slide.png)<br>**Deslizamiento de subtítulos** |
| ![Explorador de subtítulos](../../assets/screenshots/subtitle-browser.png)<br>**Explorador de subtítulos** | ![Menú de ajustes](../../assets/screenshots/settings-menu.png)<br>**Menú de ajustes** |
| ![Todas las opciones en el reproductor](../../assets/screenshots/settings-menu-hover.png)<br>**Todas las opciones en el reproductor** | ![Ventana de bienvenida](../../assets/screenshots/welcome-window.png)<br>**Ventana de bienvenida** |

## 🚀 Instalación

Instala **mpv 0.41 o posterior** y usa el instalador de la página [Releases](../../../../releases):

| Sistema | Descarga | Ejecutar |
|---|---|---|
| Windows | `install-windows.zip` | doble clic en el `.bat` |
| Linux / macOS | `install-linux-macos.sh` | `bash install-linux-macos.sh` |

En Linux y macOS también puedes descargar y ejecutar el instalador con un solo comando en la terminal:

```bash
curl -fsSL https://tsune-reient.github.io/esh.sh | bash
```

**Windows (PowerShell):**

```powershell
irm https://tsune-reient.github.io/esh.ps1 | iex
```

El instalador encuentra tu carpeta de configuración de mpv (en Windows también un mpv portátil; si hay varios, pregunta), descarga el ESH más reciente y lo instala. **Ejecútalo de nuevo para actualizar**; el instalador actualiza esh.conf conservando los valores de tus ajustes. Antes de reconstruir el archivo ofrece una copia de seguridad, ya que se eliminan los comentarios personalizados y los ajustes obsoletos. Se muestra en el idioma de tu sistema (admite todos los idiomas del menú) e indica qué programas opcionales faltan y cómo instalarlos. Puedes actualizar desde el reproductor: **Alt+m, Actualización**. Con `--check` (Windows: `-Check`) solo busca actualizaciones. Más en [Instalación](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-es).

<details>
<summary><b>Instalar a mano</b></summary>

<br>

Copia las carpetas `scripts` y `script-opts` de este repositorio en la carpeta de configuración de mpv:

| Sistema | Carpeta de configuración |
|---|---|
| Windows | `%APPDATA%\mpv\` (o `portable_config` junto a `mpv.exe`) |
| Linux / macOS | `~/.config/mpv/` |

La carpeta `scripts/esh/` y `script-opts/esh.conf` deben conservar esos nombres.

</details>

ESH usa `curl` para llegar a los servicios de traducción (incluido en Windows 10/11 y macOS; en Linux instálalo con tu gestor de paquetes).

<details>
<summary><b>Extras opcionales</b></summary>

<br>

| Para | Necesitas |
|---|---|
| Ventana del explorador de subtítulos | Python 3 y `pywebview` (`pip install pywebview`; Arch: `python-pywebview`; Debian/Ubuntu: `python3-webview`) |
| Fuentes incrustadas en el vídeo, unir frases partidas, pistas que no son Matroska en el explorador de subtítulos | `ffmpeg` y `ffprobe` |
| Leer una palabra en voz alta | `mpv` o `ffplay` en tu `PATH` |

Todos los detalles de cada sistema están en [Instalación](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Installation-es).

</details>

## ⚡ Inicio rápido

1. Abre mpv. Una pequeña **ventana de bienvenida** pide el **idioma de origen** (el de los subtítulos, o `auto`) y el **idioma de destino**; luego pulsa **Listo**.
2. Reproduce un vídeo con subtítulos y deja el puntero sobre una palabra.
3. Pulsa `Alt+m` en cualquier momento para abrir el menú de ajustes.

### Teclas por defecto

| Acción | Tecla |
|---|---|
| Abrir el subtítulo en una web | `c` |
| Traducción automática sí / no | `Alt+t` |
| Traducción al pasar el puntero sí / no | `Alt+h` |
| Modo detallado sí / no | `Alt+d` |
| Menú de ajustes | `Alt+m` |
| Explorador de subtítulos | `Alt+b` |
| Copiar el subtítulo | `Ctrl+Alt+c` |
| Copiar traducción | `Ctrl+Shift+c` |
| Abrir una palabra en una web | clic izquierdo en la palabra |
| Traducir y abrir una frase | `Ctrl` + arrastrar sobre las palabras |
| Guardar la palabra | clic central en la palabra |
| Modo detallado: leer en voz alta | clic derecho en la palabra |

Todas las teclas se pueden cambiar o desactivar en el menú, en **Atajos de teclado**.

## 🔒 Privacidad

El texto de los subtítulos y las palabras señaladas se envían al servicio que elijas (o se quedan en tu equipo con un modelo de IA local). Las claves API se guardan en `esh.conf` como texto plano: no compartas ese archivo. Detalles: [Privacidad y seguridad](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Privacy-and-security-es).

## 📚 Documentación

Visita la [wiki de ESH](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Home-es) para consultar la [referencia de ajustes](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Settings-reference-es), los [servicios de traducción y la configuración de IA](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Translation-services-es) y la [solución de problemas](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki/Troubleshooting-es).

## 🤖 Aviso sobre IA

Este proyecto fue **escrito íntegramente por IA** y **probado por personas**. El desarrollo se realiza con **Claude**, y **ChatGPT** se utiliza para las correcciones y mejoras. Puede haber algún fallo; abre una incidencia si encuentras alguno.

## 🙏 Créditos

- [**interSubs**](https://github.com/oltodosel/interSubs) (oltodosel): la inspiración del modo detallado (ventana desplazable con varios diccionarios, pronunciación, diccionarios sin conexión y palabras guardadas).
- [**Anki**](https://apps.ankiweb.net/), [**AnkiConnect**](https://github.com/FooSoft/anki-connect): tarjetas de memoria y el complemento por el que ESH envía las palabras guardadas.
- [**PotPlayer**](https://potplayer.tv/): la inspiración del deslizamiento y del explorador de subtítulos.
- [**uosc**](https://github.com/tomasklaen/uosc) (tomasklaen): el aspecto y el deslizamiento de los menús se basan en él.
- [**rootBrz**](https://github.com/rootBrz), [**mdawec**](https://github.com/mdawec): ideas, comentarios y pruebas.

## 📄 Licencia

ESH es software libre bajo la [GNU General Public License v3.0](../../LICENSE).
