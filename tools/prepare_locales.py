#!/usr/bin/env python3
"""Refresh the shared wording from the aligned ESH README translations.

Run with current main and Wiki checkouts as the first and second arguments. The resulting JSON is
committed so the static site can be regenerated without a second checkout.
"""
import html
import json
import re
import sys
from pathlib import Path

SITE = Path(__file__).resolve().parents[1]
MAIN = Path(sys.argv[1])
WIKI_SRC = Path(sys.argv[2])
WIKI = 'https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki'
KEYS = """language skip navigation home eyebrow download read_wiki features_eyebrow features_title look read save explore choose customize bilingual install_title powershell terminal copy copied selected windows_manual linux_manual download_win download_shell install_step installation_guide docs_title docs_intro open_wiki source report releases gallery1 gallery2""".split()
AUTONYMS = {'en':'English','en-gb':'English (UK)','be':'Беларуская','bg':'Български','cs':'Čeština','da':'Dansk','de':'Deutsch','el':'Ελληνικά','es':'Español','et':'Eesti','fi':'Suomi','fr':'Français','hi':'हिन्दी','hu':'Magyar','id':'Bahasa Indonesia','it':'Italiano','ja':'日本語','kk':'Қазақша','ko':'한국어','lt':'Lietuvių','lv':'Latviešu','nl':'Nederlands','pl':'Polski','pt':'Português (Brasil)','pt-pt':'Português (Portugal)','ro':'Română','ru':'Русский','sv':'Svenska','th':'ไทย','tr':'Türkçe','uk':'Українська','vi':'Tiếng Việt','zh':'简体中文','zh-tw':'繁體中文'}
AUTONYMS.update({'ar': 'العربية', 'bn': 'বাংলা', 'fa': 'فارسی', 'fil': 'Filipino', 'ms': 'Bahasa Melayu', 'ta': 'தமிழ்', 'ur': 'اردو'})
AUTONYMS.update({'nb': 'Norsk bokmål', 'sk': 'Slovenčina', 'hr': 'Hrvatski', 'sr': 'Српски', 'sl': 'Slovenščina', 'uz': 'Oʻzbekcha', 'hy': 'Հայերեն', 'ka': 'ქართული'})
TAGS = {'en-gb':'en-GB','pt':'pt-BR','pt-pt':'pt-PT','zh':'zh-Hans','zh-tw':'zh-Hant'}

def render_md(s):
    """Render the limited inline Markdown used by aligned README copy."""
    s = html.escape(s)
    s = re.sub(r'\[([^\]]+)\]\((https://[^\s)]+)\)',r'<a href="\2">\1</a>',s)
    s = re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    s = re.sub(r'`(.+?)`',r'<code>\1</code>',s)
    return s

def text_md(s):
    return re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',s).replace('**','').replace('`','')

def install_intro(t, loc):
    raw = re.search(r'^## 🚀 [^\n]+\n\n([^\n]+)', t, re.M)[1]
    raw = re.sub(r'\*\*(mpv 0\.41.*?)\*\*',r'[\1](https://mpv.io/installation/)',raw)
    raw = re.sub(r'\[([^\]]+)\]\(\.\./\.\./\.\./\.\./releases\)', lambda m: '['+loc['releases']+'](https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest)',raw)
    return render_md(raw)

def prepare(code, manual):
    t = (MAIN/'docs/readme'/f'README.{code}.md').read_text()
    if code == 'vi': t = t.replace('Dịch khi trỏ vào từ vào từ', 'Dịch khi trỏ vào từ')
    h = re.search(r'^# (.+)$',t,re.M)[1]
    head = t.split('\n\n')
    assert '**ESH**' in head[2], code
    intro = text_md(head[2])
    lead = text_md(head[3])
    rows = re.findall(r'^\| [^*\n]+?\*\*(.*?)\*\* \| (.*?) \|$',t,re.M)
    assert len(rows)==15,code
    headings = {a: b for a,b in re.findall(r'^## (✨|🚀|⚡|📚) (.+)$',t,re.M)}
    assert len(headings)==4,code
    q = re.search(r'^## ⚡ [^\n]+\n\n1\. (.*?)\n2\. (.*?)\n3\. (.*?)\n',t,re.M)
    assert q, code
    # Actual Wiki headings are standalone labels, unlike inflected phrases
    # appearing as links within a README sentence.
    docs = {}
    for page in ('Home','Installation','Settings-reference','Translation-services','Privacy-and-security','Troubleshooting'):
        assert f'{WIKI}/{page}-{code}' in t, (code,page)
        source = (WIKI_SRC/f'{page}-{code}.md').read_text()
        docs[page] = re.search(r'^# (.+)$',source,re.M)[1]
    loc = dict(manual, name=AUTONYMS[code], tag=TAGS.get(code, code), title=h, page_title=h+' — '+manual['eyebrow'], description=intro, lead=lead, brand='mpv', features_nav=headings['✨'], install_nav=headings['🚀'], docs_nav=headings['📚'], quick=headings['⚡'], features_intro=intro, install_intro=install_intro(t, manual), step2=render_md(q[1]),step3=render_md(q[2]+' '+q[3]), docs_labels=docs)
    # Use the same reviewed terms and descriptions as the README/ESH menu.
    loc['card_titles']=[rows[0][0]+' · '+rows[1][0],manual['bilingual'],rows[2][0]+' · Anki',rows[9][0],rows[7][0],rows[10][0]]
    loc['card_body']=[text_md(rows[0][1]+' '+rows[1][1]),text_md(rows[6][1]+' '+rows[4][1]),text_md(rows[2][1])+' (AnkiConnect)',text_md(rows[9][1]),text_md(rows[7][1]),text_md(rows[10][1])]
    loc['hover_alt']=rows[0][0]+' · storm → tormenta'
    loc['hover_caption']=rows[0][0]
    loc['gallery1_alt']=manual['bilingual']+' · '+manual['gallery1']
    loc['gallery2_alt']=rows[9][0]+' · '+manual['gallery2']
    loc['gallery2_title']=rows[9][0]
    loc['schema_description']=intro
    return loc

def main():
    data={}
    for line in (SITE/'locales/page-copy.tsv').read_text().splitlines():
        code,*values=line.split('|')
        assert len(values)==len(KEYS), code
        assert code not in data,code
        data[code]=prepare(code,dict(zip(KEYS,values)))
    expected={f.name[7:-3] for f in (MAIN/'docs/readme').glob('README.*.md')}
    assert expected==set(data)==set(AUTONYMS)-{'en','en-gb'}
    (SITE/'locales/translations.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__': main()
