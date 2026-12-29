"""Translate public ESH wiki guides and publish only verified, unedited pages."""
import hashlib
import json
from pathlib import Path
import re
import sys

WIKI = Path("wiki")
OUT = Path("generated")
ROOT = "https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki"
PAGES = """Home Installation Settings-menu Features Subtitle-browser Appearance
Translation-services Settings-reference Tuning-and-debugging Troubleshooting Privacy-and-security""".split()
LANGS = dict(zip(
    "en be bg cs da de el es et fi fr hi hu id it ja kk ko lt lv nl pl pt pt-pt ro ru sv th tr uk vi zh zh-tw".split(),
    "English|Беларуская|Български|Čeština|Dansk|Deutsch|Ελληνικά|Español|Eesti|Suomi|Français|हिन्दी|Magyar|Bahasa Indonesia|Italiano|日本語|Қазақша|한국어|Lietuvių|Latviešu|Nederlands|Polski|Português (Brasil)|Português (Portugal)|Română|Русский|Svenska|ไทย|Türkçe|Українська|Tiếng Việt|简体中文|繁體中文".split("|"),
    strict=True))
VERSION = "1"
MARK = "<!-- esh-languages -->"
HEADER = re.compile(r"<!-- esh-mt (\w+) (\w+) -->\n")
CODE = re.compile(r"`[^`\n]+`")
TOKENS = re.compile(
    r"(`[^`\n]+`|!?\[|\]\([^)\n]*\)|https?://[^\s)]+|<[^>\n]+>|\*\*|\*|\\\||\||"
    r"\b(?:(?:Alt|Ctrl|Shift|Meta)\+)+[\w-]+|\b(?:Esc|Enter|Tab|Space|Backspace|F[1-9]\d?)\b|"
    r"\b(?:ESH|mpv(?:\.exe)?|AnkiConnect|Anki|MyMemory|DeepL|OpenAI|Ollama|ChatGPT|LM Studio|Google Translate|Yandex|Windows|Linux|macOS|Flatpak|Wayland|Niri|uosc|GitHub)\b|"
    r"\{[a-z_]+\}|\b\w+_\w+\b| › )")
PREFIX = re.compile(r"^(\s*(?:#{1,6} |[-*+] |\d+\. |> )?)")
FENCE = re.compile(r"^\s*(?:```|~~~)")
# Keep the original fragment names even when the heading is localized.
def anchor(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")

def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()

def filename(page, lang):
    return page + ("" if lang == "en" else "-" + lang) + ".md"

def source(page):
    s = (WIKI / filename(page, "en")).read_text()
    if s.startswith(MARK):
        s = s.split(MARK, 2)[2]
    return s.strip() + "\n"

def selector(page, lang):
    links = " · ".join("**" + name + "**" if code == lang else
        f"[{name}]({ROOT}/{filename(page, code)[:-3]})" for code, name in LANGS.items())
    return f"{MARK}\n<details>\n<summary>🌐 {LANGS[lang]} · Languages</summary>\n\n{links}\n\n</details>\n{MARK}\n\n"

def status(page, lang):
    key = digest(VERSION + source(page))
    path = WIKI / filename(page, lang)
    if path.exists():
        data = path.read_text()
        match = HEADER.match(data)
        if not match or digest(data[match.end():]) != match[2]:
            print(f"::warning::Keeping manual edits in {path.name}. Review against English.", file=sys.stderr)
            return None
        if key == match[1]:
            return None
    return key

def rewrite(url, lang):
    dest, sep, frag = url.partition("#")
    if dest == ROOT or dest.startswith(ROOT + "/"):
        page = dest[len(ROOT):].strip("/") or "Home"
        if page in PAGES:
            return ROOT + "/" + filename(page, lang)[:-3] + sep + frag
    return url

def render(text, lang, translate):
    def phrase(part):
        m = re.fullmatch(r"([^a-zA-Z]*)(.*?[a-zA-Z])([^a-zA-Z]*)", part)
        if not m:
            return part
        return m[1] + translate(m[2]) + m[3]
    result = []
    fenced = False
    for line in text.splitlines():
        if FENCE.match(line):
            fenced = not fenced
            result.append(line)
            continue
        if fenced or not line.strip():
            result.append(line)
            continue
        prefix = PREFIX.match(line)[0]
        if prefix.strip().startswith("#"):
            result.append(f'<a name="{anchor(line[len(prefix):])}"></a>\n')
        items = TOKENS.split(line[len(prefix):])
        for i, item in enumerate(items):
            if i % 2 == 0:
                items[i] = phrase(item)
            elif item.startswith("]("):
                items[i] = "](" + rewrite(item[2:-1], lang) + ")"
        result.append(prefix + "".join(items))
    return "\n".join(result) + "\n"

def machine(lang, phrases):
    import ctranslate2
    import sentencepiece
    sp = sentencepiece.SentencePieceProcessor(model_file="model/sentencepiece.bpe.model")
    model = ctranslate2.Translator("model", device="cpu", compute_type="int8",
                                   intra_threads=4, inter_threads=1)
    target = lang.split("-")[0]
    convert = str
    if target == "zh":
        from opencc import OpenCC
        convert = OpenCC("s2twp" if lang == "zh-tw" else "t2s").convert
    parts = {}
    for phrase in sorted(phrases):
        # Break lengthy paragraphs at sentence boundaries, never inside code.
        chunks = re.split(r"(?<=[.!?]) +(?=[A-Z])", phrase)
        parts[phrase] = chunks
    segments = {s: ["__en__", *sp.encode(s, out_type=str), "</s>"]
                for chunks in parts.values() for s in chunks}
    order = sorted(segments, key=lambda x: len(segments[x]))
    done = {}
    for n in range(0, len(order), 48):
        keys = order[n:n+48]
        batch = [segments[k] for k in keys]
        if len(batch[-1]) > 510:
            raise ValueError("Sentence exceeds model capacity")
        results = model.translate_batch(batch, target_prefix=[[f"__{target}__"]] * len(keys),
            beam_size=1, max_decoding_length=min(510, 24 + 2 * len(batch[-1])),
            repetition_penalty=1.08, no_repeat_ngram_size=4)
        for key, res in zip(keys, results):
            val = convert(sp.decode(res.hypotheses[0][1:])).strip()
            if lang == "pt-pt":
                for a,b in [("arquivo","ficheiro"),("tela","ecrã"),("usuário","utilizador"),
                            ("tecla de atalho","atalho"),("salvar","guardar"),("mouse","rato")]:
                    val = re.sub(r"\b"+a+r"(?=s?\b)", b, val)
            # Do not let generated punctuation introduce Markdown, links or HTML.
            val = re.sub(r"([\\`*\[\]<>|])", r"\\\1", val)
            done[key] = val.replace("\n"," ") or key
        if n % 480 == 0:
            print(lang, n, "/", len(order), flush=True)
    return {p:" ".join(done[s] for s in chunks) for p,chunks in parts.items()}

def validate(src, body, lang):
    # Compare fenced blocks, inline literals, tables, links and shortcuts.
    for pattern in [r"(?ms)^```.*?^```",r"`[^`\n]+`",r"\b(?:(?:Alt|Ctrl|Shift|Meta)\+)+[\w-]+"]:
        if re.findall(pattern,src) != re.findall(pattern,body):
            raise ValueError("Literal changed: "+pattern)
    links = lambda s: re.findall(r"\]\(([^)\n]+)\)", s)
    if [rewrite(x,lang) for x in links(src)] != links(body):
        raise ValueError("Link mismatch")
    tables = lambda s: [len(re.findall(r"(?<!\\)\|",l)) for l in s.splitlines() if l.startswith("|")]
    if tables(src) != tables(body):
        raise ValueError("Table mismatch")

def build(lang):
    assert lang in LANGS and lang != "en"
    todo = {p:key for p in PAGES if (key:=status(p, lang))}
    if not todo:
        return
    ui = json.loads(Path(f"scripts/esh/intl/{lang}.json").read_text(encoding="utf-8-sig"))
    labels = {s:v for s,v in ui.items() if isinstance(v,str) and v and
              not re.search(r"[\n`|*<>\[\]]",v) and len(s)<80}
    phrases = {"Machine translation", "All guides"}
    for page in todo:
        render(source(page),lang,lambda s: phrases.add(s) or s)
    values = machine(lang, phrases-labels.keys())
    values.update(labels)
    OUT.mkdir(exist_ok=True)
    for page,key in todo.items():
        src = source(page)
        translated = render(src,lang,values.__getitem__)
        validate(src,translated,lang)
        nav = f"🌐 [{values['All guides']}]({ROOT}/Home-{lang}) · [English]({ROOT}/{page}) · {values['Machine translation']}\n\n"
        body = selector(page,lang) + nav + translated
        dest = OUT / filename(page,lang)
        dest.write_text(f"<!-- esh-mt {key} {digest(body)} -->\n" + body)
        print(dest, len(body))

def publish():
    for lang in list(LANGS)[1:]:
        for page in PAGES:
            key = status(page,lang)
            if not key:
                continue
            path = OUT / filename(page,lang)
            s = path.read_text()
            m = HEADER.match(s)
            if not m or key != m[1] or digest(s[m.end():]) != m[2]:
                raise ValueError(f"Stale translation: {path}")
            (WIKI / path.name).write_text(s)
    for page in PAGES:
        (WIKI / filename(page,"en")).write_text(selector(page,"en") + source(page))

if __name__ == "__main__":
    if sys.argv[1] == "plan":
        print(json.dumps([l for l in LANGS if l!="en" and any(status(p,l) for p in PAGES)]))
    elif sys.argv[1] == "publish":
        publish()
    else:
        build(sys.argv[1])
