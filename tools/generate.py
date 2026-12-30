#!/usr/bin/env python3
"""Generate all static landing pages and the sitemap (no third-party dependencies)."""
import argparse
import copy
import html
import json
import re
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://tsune-reient.github.io/mpv-extended-subtitle-helper/'
WIKI = 'https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/wiki'
PAGES = ['Home','Installation','Settings-reference','Translation-services','Privacy-and-security','Troubleshooting']
RAW = {'h1','install_intro','install_step','step2','step3','windows_manual','linux_manual','alternates','language_picker','json_ld'}

def url(code):
    return BASE + ('' if code == 'en' else code+'/')

def path(code):
    return ROOT / ('' if code=='en' else code) / 'index.html'

def locale_wiki(code,page):
    if code in ('en','en-gb'):
        return WIKI + ('' if page=='Home' else '/'+page)
    return WIKI+'/'+page+'-'+code

def add_common(data):
    en = data['en']
    for code,loc in data.items():
        loc['canonical']=url(code)
        loc['direction']='rtl' if code in ('ar','fa','ur') else 'ltr'
        loc['prefix']='' if code=='en' else '../'
        loc['alternates']='\n  '.join('<link rel="alternate" hreflang="'+x['tag']+'" href="'+url(c)+'">' for c,x in data.items())+'\n  <link rel="alternate" hreflang="x-default" href="'+BASE+'">'
        language_links=[]
        for c,x in data.items():
            href=loc['prefix']+('./' if c=='en' and not loc['prefix'] else '' if c=='en' else c+'/')
            if c=='en' and loc['prefix']: href='../'
            active=' aria-current="page"' if c==code else ''
            language_links.append(f'<li><a href="{href}" lang="{x["tag"]}" dir="auto" hreflang="{x["tag"]}"{active}>{html.escape(x["name"])}</a></li>')
        loc['language_picker']='<details class="language-picker"><summary><span aria-hidden="true">🌐</span> '+html.escape(loc['language'])+' · <span lang="'+loc['tag']+'">'+html.escape(loc['name'])+'</span></summary>\n      <ul class="language-menu">\n        '+'\n        '.join(language_links)+'\n      </ul>\n    </details>'
        for page in PAGES:
            loc['wiki_href_'+page]=locale_wiki(code,page)
        for key,arg,snip in [('windows_manual','{zip}','<code>install-windows.zip</code>'),('linux_manual','{sh}','<code>bash install-linux-macos.sh</code>')]:
            assert loc[key].count(arg)==1,(code,key)
            loc[key]=html.escape(loc[key]).replace(arg,snip)
        if code not in ('en','en-gb'):
            loc['h1']=re.sub(r'\bmpv\b','<span style="display:inline">mpv</span>',html.escape(loc['title'].replace(' (ESH)','')),count=1)
            loc['og_description']=loc['description']
            loc['og_image_alt']=loc['hover_alt']
            loc['copy_win_label']=loc['copy']+' (Windows)'
            loc['copy_linux_label']=loc['copy']+' (Linux / macOS)'
            loc['docs_heading']=loc['docs_nav']
            loc['install_step']=html.escape(loc['install_step'])
            for k,v in loc['docs_labels'].items():
                loc['wiki_label_'+k]=v
            for i,(title,body) in enumerate(zip(loc['card_titles'],loc['card_body']),1):
                loc[f'card_title{i}']=title
                loc[f'card_body{i}']=body
        schema=copy.deepcopy(en['ld_schema'])
        schema['url']=loc['canonical']
        schema['inLanguage']=loc['tag']
        if code not in ('en','en-gb'):
            schema['description']=loc['schema_description']
            schema['softwareRequirements']=re.sub(r'<[^>]+>','',re.search(r'<a href="https://mpv.io/installation/">(.+?)</a>',loc['install_intro'])[1])
        loc['json_ld']=json.dumps(schema,indent=2,ensure_ascii=False).replace('<','\\u003c')

def make_pages():
    en=json.loads((ROOT/'locales/english.json').read_text())
    gb=copy.deepcopy(en)
    # Match the British spelling convention used by the ESH en-gb interface.
    for k,v in gb.items():
        if isinstance(v,str):
            gb[k]=v.replace('behavior','behaviour').replace('Customize','Customise')
    gb.update(name='English (UK)',tag='en-GB')
    data={'en':en,'en-gb':gb,**json.loads((ROOT/'locales/translations.json').read_text())}
    assert len(data)==49
    add_common(data)
    template=(ROOT/'tools/page-template.html').read_text()
    out={}
    for code,loc in data.items():
        def replace(m):
            key=m[1]
            assert key in loc,(code,key)
            return loc[key] if key in RAW else html.escape(loc[key])
        out[path(code)]=re.sub(r'@@([^@]+)@@',replace,template)
    root=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
    for code in data:
        ET.SubElement(ET.SubElement(root,'url'),'loc').text=url(code)
    ET.indent(root,space='  ')
    out[ROOT/'sitemap.xml']='<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(root,encoding='unicode')+'\n'
    return out

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true',help='check generated files already match sources')
    args=parser.parse_args()
    outputs=make_pages()
    for target,content in outputs.items():
        if args.check:
            assert target.is_file() and target.read_text()==content,f'{target} is stale'
        else:
            target.parent.mkdir(exist_ok=True)
            target.write_text(content)
    print(f'{"Verified" if args.check else "Generated"} {len(outputs)-1} locale pages and sitemap')

if __name__=='__main__': main()
