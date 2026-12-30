"""Review-first wiki translation: export context, validate, and import locally."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys

WIKI = Path("wiki")
ROOT = "https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki"
PAGES = """Home Installation Settings-menu Features Subtitle-browser Appearance
Translation-services Settings-reference Tuning-and-debugging Troubleshooting Privacy-and-security""".split()
LANGS = dict(zip(
    "en be bg cs da de el es et fi fr hi hu id it ja kk ko lt lv nl pl pt pt-pt ro ru sv th tr uk vi zh zh-tw".split(),
    "English|Беларуская|Български|Čeština|Dansk|Deutsch|Ελληνικά|Español|Eesti|Suomi|Français|हिन्दी|Magyar|Bahasa Indonesia|Italiano|日本語|Қазақша|한국어|Lietuvių|Latviešu|Nederlands|Polski|Português (Brasil)|Português (Portugal)|Română|Русский|Svenska|ไทย|Türkçe|Українська|Tiếng Việt|简体中文|繁體中文".split("|"),
    strict=True))
LANGS = dict(sorted({**LANGS, **{'ar': 'العربية', 'bn': 'বাংলা', 'fa': 'فارسی', 'fil': 'Filipino', 'ms': 'Bahasa Melayu', 'ta': 'தமிழ்', 'ur': 'اردو'}, **{'nb': 'Norsk bokmål', 'sk': 'Slovenčina', 'hr': 'Hrvatski', 'sr': 'Српски', 'sl': 'Slovenščina', 'uz': 'Oʻzbekcha', 'hy': 'Հայերեն', 'ka': 'ქართული'}}.items(), key=lambda item: (item[0] != "en", item[0])))
MARK = "<!-- esh-languages -->"
HEADER = re.compile(r"<!-- esh-mt (\w+) (\w+) -->\n")
REVIEW = re.compile(r"<!-- esh-reviewed (\{[^\n]*\}) -->\n")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})(.*)$")
HEADING = re.compile(r"^(#{1,6}) (.+)$")
ANCHOR = re.compile(r'<a name="([^"]+)"></a>')
LINK = re.compile(r"\]\(([^)\n]+)\)")
CODE = re.compile(r"(?<!`)`[^`\n]+`(?!`)")
KEYS = re.compile(r"\b(?:(?:Alt|Ctrl|Shift|Meta)\+)+[\w-]+")
CONFIG = re.compile(r"\b[a-z][a-z0-9]*(?:_[a-z0-9]+)+\b|\{[a-z_]+\}")
URL = re.compile(r'''https?://[^\s<>)\]"`]+''')
TREE = re.compile(r"^([│ ├└─]*[├└]─\s+)(.*)$")

def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()

def filename(page, lang):
    return page + ("" if lang == "en" else "-" + lang) + ".md"

def source(page):
    return strip_wrapper((WIKI / filename(page, "en")).read_text())

def strip_wrapper(text):
    text = REVIEW.sub("", text, count=1) if text.startswith("<!-- esh-reviewed") else HEADER.sub("", text, count=1)
    if text.startswith(MARK):
        text = text.split(MARK, 2)[2].lstrip()
    if text.startswith("🌐 "):
        text = text.split("\n\n", 1)[1]
    return text.strip() + "\n"

def selector(page, lang):
    links = " · ".join("**" + name + "**" if code == lang else
        f"[{name}]({ROOT}/{filename(page, code)[:-3]})" for code, name in LANGS.items())
    return f"{MARK}\n<details>\n<summary>🌐 {LANGS[lang]} · Languages</summary>\n\n{links}\n\n</details>\n{MARK}\n\n"

def rewrite(url, lang):
    dest, sep, frag = url.partition("#")
    if dest == ROOT or dest.startswith(ROOT + "/"):
        page = dest[len(ROOT):].strip("/") or "Home"
        if page in PAGES:
            return ROOT + "/" + filename(page, lang)[:-3] + sep + frag
    return url

def anchor(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")

def blocks(text):
    """Split fenced blocks from prose; retain both verbatim."""
    prose, fence, buf, result = [], None, [], []
    for line in text.splitlines(keepends=True):
        m = FENCE.match(line)
        if fence:
            buf.append(line)
            if m and m[1][0] == fence[0] and len(m[1]) >= len(fence) and not m[2].strip():
                result.append(("fence", "".join(buf)))
                fence, buf = None, []
        elif m:
            result.append(("prose", "".join(prose)))
            prose, fence, buf = [], m[1], [line]
        else:
            prose.append(line)
    if fence:
        raise ValueError("Unclosed code fence")
    result.append(("prose", "".join(prose)))
    return result

def headings(text):
    return [m.groups() for kind, body in blocks(text) if kind == "prose"
            for line in body.splitlines() if (m := HEADING.match(line))]

def heading_anchors(src):
    counts = {}
    for _, title in headings(src):
        stem = anchor(title)
        count = counts.get(stem, 0)
        counts[stem] = count + 1
        yield stem + (f"-{count}" if count else "")

def section_hashes(text):
    """Stable English section identity; duplicate headings get suffixes."""
    sections, counts, name, buf = {}, {}, "(preamble)", []
    for kind, body in blocks(text):
        for line in body.splitlines(keepends=True):
            m = (HEADING.match(line) or re.fullmatch(r"(\*\*)(.+)\*\*\s*", line)) if kind == "prose" else None
            if m:
                if buf:
                    sections[name] = digest("".join(buf))
                stem = anchor(m[2])
                count = counts.get(stem, 0)
                counts[stem] = count + 1
                name = stem + (f"-{count}" if count else "")
                buf = []
            buf.append(line)
    if buf:
        sections[name] = digest("".join(buf))
    return sections

def with_anchors(text, src):
    """Derive anchor names from English, not model output."""
    names = iter(heading_anchors(src))
    out = []
    for kind, body in blocks(text):
        if kind == "fence":
            out.append(body)
            continue
        for line in body.splitlines(keepends=True):
            if ANCHOR.fullmatch(line.strip()):
                continue
            if HEADING.match(line):
                out.append(f'<a name="{next(names)}"></a>\n\n')
            out.append(line)
    return "".join(out)

def ui_labels(lang):
    path = Path(__file__).resolve().parents[1] / "scripts" / "esh" / "intl" / f"{lang}.json"
    return {k:v for k,v in json.loads(path.read_text(encoding="utf-8-sig")).items()
            if isinstance(v,str) and v}

def menu_tree(fence):
    lines = fence.splitlines()
    return len(lines) > 3 and lines[0].strip() == "```" and lines[1] == "Translation settings" and all(TREE.match(x) for x in lines[2:-1])

def tree_labels(fence, labels):
    lines = fence.splitlines()
    yield labels.get(lines[1], lines[1])
    for line in lines[2:-1]:
        raw = TREE.match(line)[2]
        name = raw.split(" (")[0].rstrip()
        yield labels.get(name, name)

def translator_tree(fence):
    # Recognize the one documented Translator diagram, never arbitrary code.
    lines = fence.splitlines()
    return (len(lines) == 12 and lines[0].strip() == "```"
            and lines[1] == "Translator" and lines[2] == "├─ ‹ Back"
            and lines[3].startswith("├─ MyMemory ")
            and lines[4].startswith("│    · MyMemory email ")
            and lines[5] == "└─ Advanced ›"
            and all(TREE.match(line) for line in lines[6:-1]))


def validate_translator_tree(src, translated, labels):
    a,b = src.splitlines(), translated.splitlines()
    if len(a) != len(b) or a[0] != b[0] or a[-1] != b[-1]:
        raise ValueError("Translator diagram dimensions changed")
    if b[1] != labels.get(a[1], a[1]):
        raise ValueError("Translator diagram root label mismatch")
    # Match the exact branch or child bullet prefix, then compare all
    # dot-separated UI labels. Parentheses are explanatory prose.
    prefix = re.compile(r"^([│ ]*(?:[├└]─|·) +)")
    def parts(line):
        m = prefix.match(line)
        if not m:
            raise ValueError("Translator diagram branch changed")
        text = line[m.end():].strip()
        annotation = re.search(r" +\(([^()]+)\)$", text)
        if annotation:
            text = text[:annotation.start()]
        return m[1], re.split(r" +· +", text), bool(annotation)
    def local(label):
        suffix = " ›" if label.endswith(" ›") else ""
        name = label.removesuffix(suffix) if suffix else label
        return labels.get(name, name) + suffix
    for old,new in zip(a[2:-1], b[2:-1]):
        pre, names, old_note = parts(old)
        new_pre, new_names, new_note = parts(new)
        if pre != new_pre or old_note != new_note or [local(x) for x in names] != new_names:
            raise ValueError("Translator diagram branch, label or annotation changed: " + old)


def validate(src, translated, lang):
    if not translated.strip() or translated.strip() == src.strip():
        raise ValueError("Empty or unchanged translation")
    if "<!-- esh-" in translated or translated.startswith("🌐"):
        raise ValueError("Import the body only, without Wiki navigation/metadata")
    translated = re.sub(r'(?m)^<a name="[^"]+"></a>\n(?:\n)?', "", translated)
    if len(section_hashes(src)) != len(section_hashes(translated)):
        raise ValueError("Section count changed")
    if [h[0] for h in headings(src)] != [h[0] for h in headings(translated)]:
        raise ValueError("Heading count or levels changed")
    sb, tb = blocks(src), blocks(translated)
    sf = [x for t,x in sb if t == "fence"]
    tf = [x for t,x in tb if t == "fence"]
    if len(sf) != len(tf):
        raise ValueError("Code fence count changed")
    for a,b in zip(sf,tf):
        if translator_tree(a):
            validate_translator_tree(a,b,ui_labels(lang))
            continue
        if not menu_tree(a):
            if a != b:
                raise ValueError("Code fence changed")
            continue
        # The menu diagram is prose, not executable code. Allow localization
        # while enforcing exact tree shape, fence syntax and actual UI labels.
        al, bl = a.splitlines(), b.splitlines()
        if len(al) != len(bl) or al[0] != bl[0] or al[-1] != bl[-1]:
            raise ValueError("Menu tree dimensions changed")
        labels = list(tree_labels(a, ui_labels(lang)))
        if bl[1].strip() != labels[0]:
            raise ValueError("Menu tree root label mismatch")
        for old,new,label in zip(al[2:-1], bl[2:-1], labels[1:]):
            om,nm = TREE.match(old), TREE.match(new)
            if not nm or om[1] != nm[1] or not nm[2].startswith(label) or nm[2][len(label):].strip() and not nm[2][len(label):].lstrip().startswith("("):
                raise ValueError(f"Menu tree label or branch changed: {old}")
    sp = "".join(x for t,x in sb if t == "prose")
    tp = "".join(x for t,x in tb if t == "prose")
    # These are display descriptions, not actual keybindings. Keep the
    # exception list narrow and explicit; unknown changes still fail closed.
    display_examples = {
        "ru": {"`c (Cyrillic)`": "`c (кириллица)`",
               "Shift+letter": "Shift+буква", "Ctrl+wheel": "Ctrl+колёсико"}
    }
    reverse = {v:k for k,v in display_examples.get(lang, {}).items()}
    for pattern in [CODE, KEYS, CONFIG]:
        if Counter(pattern.findall(sp)) != Counter(reverse.get(x,x) for x in pattern.findall(tp)):
            raise ValueError("Protected literal changed: " + pattern.pattern)
    if Counter(rewrite(x,lang) for x in LINK.findall(sp)) != Counter(LINK.findall(tp)):
        raise ValueError("Link destination mismatch; use the localized Wiki links")
    if Counter(rewrite(x,lang) for x in URL.findall(sp)) != Counter(URL.findall(tp)):
        raise ValueError("URL mismatch")
    tables = lambda s: [len(re.findall(r"(?<!\\)\|", l)) for l in s.splitlines() if l.startswith("|")]
    if tables(sp) != tables(tp):
        raise ValueError("Table shape changed")

def page_state(page, lang):
    path = WIKI / filename(page, lang)
    if not path.exists():
        return "missing", []
    text = path.read_text()
    m = REVIEW.match(text)
    if not m:
        return ("legacy MT / needs review" if HEADER.match(text) else "untracked manual"), []
    meta = json.loads(m[1])
    if meta["body"] != digest(text[m.end():]):
        return "manually changed / needs review", []
    current = section_hashes(source(page))
    changed = [x for x in current if current[x] != meta["sections"].get(x)]
    changed.extend(x for x in meta["sections"] if x not in current)
    if meta["glossary"] != digest(json.dumps(ui_labels(lang), sort_keys=True, ensure_ascii=False)):
        changed.append("(UI glossary changed)")
    return ("stale", changed) if changed else ("reviewed", [])

def report(lang=None):
    rows = []
    for code in [lang] if lang else list(LANGS)[1:]:
        for page in PAGES:
            state, changes = page_state(page, code)
            if state != "reviewed":
                rows.append(f"| {code} | {page} | {state} | {'; '.join(changes)} |")
    return "## Wiki translation review queue\n\n| Language | Page | Status | Changed English sections |\n|---|---|---|---|\n" + ("\n".join(rows) if rows else "| — | — | All reviewed | — |") + "\n"

def bundle(page, lang):
    src = source(page)
    path = WIKI / filename(page,lang)
    existing = path.read_text() if path.exists() else ""
    state, changes = page_state(page,lang)
    return {"page":page, "language":lang, "source_sha":digest(src), "target_sha":digest(existing),
            "glossary_sha":digest(json.dumps(ui_labels(lang),sort_keys=True,ensure_ascii=False)),
            "status":state, "changed_sections":changes,
            "instructions":"Translate the entire Markdown document in context. Keep all headings and table shapes, commands, inline literals, config keys, shortcuts, URLs and screenshots; translate link labels and use the exact supplied UI glossary. Internal Wiki page links are already localized. Translate the settings-menu and Translator diagrams using exact UI labels, preserving tree indentation, branch order and dot-separated child labels; translate explanatory parentheses. Copy other fenced blocks verbatim. Return only translated Markdown body, not the wrapper or JSON.",
            "source":"".join(LINK.sub(lambda m: "](" + rewrite(m[1],lang) + ")", x)
                        if t == "prose" else x for t,x in blocks(src)),
            "glossary":ui_labels(lang), "existing_translation":strip_wrapper(existing) if existing else ""}

def import_reviewed(page, lang, exported, body):
    current = bundle(page,lang)
    for k in ("page","language","source_sha","target_sha","glossary_sha"):
        if exported.get(k) != current[k]:
            raise ValueError(f"Export no longer matches current {k}; export again")
    src = source(page)
    body = body.strip() + "\n"
    validate(src,body,lang)
    body = with_anchors(body,src)
    titles = json.loads(Path(__file__).with_name("wiki_labels.json").read_text())
    nav = f"🌐 [{titles[lang][0]}]({ROOT}/Home-{lang}) · [English]({ROOT}/{page})\n\n"
    result = selector(page,lang) + nav + body
    metadata = {"body":digest(result),"sections":section_hashes(src),"glossary":current["glossary_sha"]}
    path = WIKI / filename(page,lang)
    path.write_text("<!-- esh-reviewed " + json.dumps(metadata,sort_keys=True,separators=(",",":")) + " -->\n" + result)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    s = sub.add_parser("status", help="Report review queue without modifying Wiki")
    s.add_argument("--lang", choices=list(LANGS)[1:])
    for name in ("export","import"):
        p = sub.add_parser(name)
        p.add_argument("lang",choices=list(LANGS)[1:])
        p.add_argument("page",choices=PAGES)
        if name == "import":
            p.add_argument("--bundle", type=Path,required=True)
            p.add_argument("--translation",type=Path,required=True)
            p.add_argument("--approve",action="store_true",required=True,
                           help="Attest that a person has reviewed the translation against the source")
    args = parser.parse_args()
    if args.command == "status":
        print(report(args.lang),end="")
    elif args.command == "export":
        print(json.dumps(bundle(args.page,args.lang),ensure_ascii=False,indent=2))
    else:
        import_reviewed(args.page,args.lang,json.loads(args.bundle.read_text()),args.translation.read_text())
        print("Updated local Wiki only. Inspect the diff before committing and pushing.")

if __name__ == "__main__":
    main()
