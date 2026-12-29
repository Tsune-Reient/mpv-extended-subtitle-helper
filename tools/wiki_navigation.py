"""Apply the ESH glossary to automatically generated pages only."""
from pathlib import Path
import json
import re
from wiki_translate import WIKI, PAGES, ROOT, HEADER, LANGS, filename, digest, selector

labels = json.loads(Path(__file__).with_name("wiki_labels.json").read_text())
assert set(labels) == set(LANGS) - {"en"}

def landing(lang, titles):
    readme = Path(f"docs/readme/README.{lang}.md").read_text()
    intro = next(s for s in readme.splitlines() if s.startswith("[English]"))
    summary = readme.split(intro, 1)[1].strip().splitlines()[0]
    def link(p, frag=""):
        return f"[{titles[p]}]({ROOT}/{p}-{lang}{frag})"
    download = ROOT.removesuffix("/wiki") + "/releases/latest"
    text = f"# Extended Subtitle Helper (ESH) · mpv\n\n{summary}\n\n"
    text += f"[Windows · Linux · macOS]({download}) · mpv 0.41+\n\n"
    if lang == "ru":
        text += f"""## С чего начать

1. [Установите ESH]({ROOT}/Installation-ru) и откройте в mpv видео с текстовыми субтитрами.
2. Нажмите `Alt+m`, чтобы открыть [меню настроек]({ROOT}/Settings-menu-ru). Выберите язык субтитров и язык перевода.
3. Наведите указатель на слово, чтобы [узнать его перевод]({ROOT}/Features-ru#hover-translation). Чтобы видеть оригинал и перевод каждой реплики одновременно, включите [автоперевод]({ROOT}/Features-ru#auto-translation).

## Как учить слова

- [Выделите фразу]({ROOT}/Features-ru#word-selection) или откройте [подробный режим]({ROOT}/Features-ru#detailed-mode), чтобы услышать произношение.
- [Сохраните слово в Anki]({ROOT}/Features-ru#saving-words) вместе с репликой, аудио и снимком кадра.
- В [браузере субтитров]({ROOT}/Subtitle-browser-ru) найдите нужную реплику и дважды щёлкните по ней, чтобы вернуться к этому моменту.

"""
    text += "## " + titles["Home"] + "\n\n"
    hints = {"Settings-menu":" · `Alt+m`", "Settings-reference":" · `esh.conf`",
             "Translation-services":" · DeepL, MyMemory, Ollama"}
    for p in PAGES[1:]:
        text += "- " + link(p) + hints.get(p,"") + "\n"
    text += f"\n[Anki]({ROOT}/Features-{lang}#saving-words) · [AI]({ROOT}/Translation-services-{lang}#llm-translation) · [GitHub Issues]({ROOT.removesuffix('/wiki')}/issues)\n"
    return text

def russian_reference(body):
    sections = {
        "general":"Общие", "search-in-browser":"Поиск в браузере",
        "click-a-word":"Клик по слову", "word-selection":"Выделение слов",
        "hover":"Перевод при наведении", "detailed-mode-settings":"Настройки подробного режима",
        "saving-words":"Сохранение слов", "subtitle-slide-settings":"Смещение субтитров",
        "auto-translation":"Автоперевод", "subtitle-browser":"Браузер субтитров",
        "keybindings":"Сочетания клавиш", "advanced":"Дополнительно", "update":"Обновление",
        "menu-appearance":"Оформление меню", "api-keys":"Ключи API", "custom-api":"Собственный API",
        "llm":"Языковые модели (LLM)", "translation-behavior":"Параметры перевода",
        "detailed-mode":"Подробный режим", "font-matching":"Подбор шрифта",
        "debugging":"Отладка", "system-settings":"Системные настройки",
    }
    for slug, title in sections.items():
        body = re.sub(r'(name="' + slug + r'"></a>\n\n#{2,3} )[^\n]+',
                      lambda m: m[1]+title, body)
        body = re.sub(r'\[[^\]\n]+\]\(#' + slug + r'\)', f'[{title}](#{slug})', body)
    lines = body.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if line.startswith("Первая колона") and "`name=value`" in line:
            lines[i] = ("В первом столбце указано имя параметра в `esh.conf`, во втором — его название в меню. "
                        "Чтобы включить параметр, укажите `yes`, чтобы выключить — `no`. "
                        "В файле `.conf` записывайте параметры в формате `name=value`. "
                        "Начинайте комментарии с `#` и размещайте их на отдельных строках. "
                        "После значения комментарий ставить нельзя. Разделы файла `.conf` расположены в том же порядке, что и пункты меню.\n")
        if line.startswith("|") and i+1<len(lines) and lines[i+1].strip()=="|---|---|---|---|":
            lines[i] = "| Параметр | Название в меню | По умолчанию | Описание |\n"
    return "".join(lines)

for lang, row in labels.items():
    titles = dict(zip(PAGES, row[:-1], strict=True))
    for p in PAGES:
        file = WIKI / filename(p,lang)
        data = file.read_text()
        match = HEADER.match(data)
        if not match or digest(data[match.end():]) != match[2]:
            continue
        current = data[match.end():]
        banner = selector(p,lang)
        if not current.startswith(banner):
            continue
        body = current[len(banner):].split("\n\n",1)[1]
        if p == "Home" and "<!-- esh-index -->" not in body:
            body = "<!-- esh-index -->\n" + landing(lang,titles)
        elif p != "Home":
            body = re.sub(r"(?m)^# .*?$", "# "+titles[p], body, count=1)
            body = re.sub(r"\[[^\]\n]+\]\("+re.escape(ROOT+"/Home-"+lang)+r"\)",
                          f"[{titles['Home']}]({ROOT}/Home-{lang})",body)
        if lang == "ru" and p == "Settings-reference":
            body = russian_reference(body)
        nav = f"🌐 [{titles['Home']}]({ROOT}/Home-{lang}) · [English]({ROOT}/{p}) · {row[-1]}\n\n"
        new = banner + nav + body
        if new != current:
            file.write_text(f"<!-- esh-mt {match[1]} {digest(new)} -->\n"+new)
