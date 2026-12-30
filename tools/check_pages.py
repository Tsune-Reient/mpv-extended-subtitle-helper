#!/usr/bin/env python3
"""Check all generated pages; add --browser for local Chromium interaction tests."""
import argparse
from functools import partial
from html.parser import HTMLParser
from html import escape
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
import re
import shutil
from pathlib import Path
import threading
from urllib.parse import urlparse
import xml.etree.ElementTree as ET

from generate import ROOT, BASE, WIKI, path, url, locale_wiki, PAGES

TRANSLATIONS=json.loads((ROOT/'locales/translations.json').read_text())
CODES={'en','en-gb',*TRANSLATIONS}
COMMANDS={'powershell-install':'irm https://tsune-reient.github.io/esh.ps1 | iex','curl-install':'curl -fsSL https://tsune-reient.github.io/esh.sh | bash'}

class Page(HTMLParser):
    def __init__(self,source):
        super().__init__(convert_charrefs=True)
        self.tags=[]
        self.ids={}
        self.text={}
        self.code=None
        self.feed(source)
    def handle_starttag(self,tag,attrs):
        at=dict(attrs); self.tags.append((tag,at))
        if at.get('id'):
            assert at['id'] not in self.ids
            self.ids[at['id']]=at
        if tag=='code' and at.get('id') in COMMANDS:
            self.code=at['id']; self.text[self.code]=''
    def handle_data(self,data):
        if self.code: self.text[self.code]+=data
    def handle_endtag(self,tag):
        if tag=='code': self.code=None
    def by(self,tag):
        return [a for t,a in self.tags if t==tag]

def check():
    for code in CODES:
        f=path(code); text=f.read_text(); p=Page(text)
        assert '@@' not in text and p.text==COMMANDS,code
        assert p.by('html')[0]['lang'] and p.by('html')[0]['dir']==('rtl' if code in ('ar','fa','ur') else 'ltr'),code
        schema=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',text,re.S)[1])
        assert schema['url']==url(code) and schema['inLanguage']==p.by('html')[0]['lang'],code
        assert any(x.get('name')=='description' and x.get('content') for x in p.by('meta')),code
        links=p.by('link')
        assert [x['href'] for x in links if x.get('rel')=='canonical']==[url(code)],code
        alternates=[x for x in links if x.get('rel')=='alternate']
        assert len(alternates)==len(CODES)+1,code
        assert {x['href'] for x in alternates}=={url(x) for x in CODES},code
        assert len([a for a in p.by('a') if a.get('hreflang')])==len(CODES),code
        current=[a for a in p.by('a') if a.get('aria-current')=='page']
        assert len(current)==1, code
        assert current[0]['lang']==p.by('html')[0]['lang'], code
        assert {x['href'] for x in p.by('a') if x['href'].startswith(WIKI)} == {locale_wiki(code,page) for page in PAGES}, code
        for tag in ('a','img','link'):
            for a in p.by(tag):
                h=a.get('href',a.get('src',''))
                if urlparse(h).scheme: continue
                if h.startswith('#'):
                    assert h[1:] in p.ids,(code,h)
                elif h:
                    target=f.parent/h
                    if h.endswith('/'): target/=Path('index.html')
                    assert target.exists(),(code,h)
        assert len(p.by('h1'))==1
        assert len(p.by('article'))==8
        if code in TRANSLATIONS:
            for i,key in enumerate(('look','read','save','explore','choose','customize'),1):
                assert f'<p class="kicker">{i:02} · {escape(TRANSLATIONS[code][key])}</p>' in text,(code,key)
        else:
            assert '<p class="kicker">01 · Look up</p>' in text,code
        assert len([a for a in p.by('button') if a.get('data-command')])==2
        for a in p.by('img'): assert 'alt' in a
        if code not in ('en','en-gb'):
            assert 'Skip to content' not in text and 'Copy command' not in text and 'Find the guide in your language' not in text,code
    root=ET.parse(ROOT/'sitemap.xml').getroot()
    assert {x.text for x in root.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')} == {url(x) for x in CODES}
    print('Static checks passed: 49 pages, all canonical/alternate/selector links, Wiki paths, assets and byte-exact installers.')

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self,*_): pass

def browser_check():
    from playwright.sync_api import expect, sync_playwright
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(QuietHandler,directory=str(ROOT)))
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    base=f'http://127.0.0.1:{server.server_port}/'
    with sync_playwright() as pw:
        executable=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium') or shutil.which('google-chrome')
        browser=pw.chromium.launch(executable_path=executable, args=['--no-sandbox'])
        context=browser.new_context(permissions=['clipboard-read','clipboard-write'])
        page=context.new_page()
        errors=[]
        page.on('pageerror',lambda e: errors.append(str(e)))
        for width in (360,1440):
            page.set_viewport_size({'width':width,'height':900})
            for code in sorted(CODES):
                href=base+('' if code=='en' else code+'/')
                response=page.goto(href)
                assert response.status==200,(code,response.status)
                page.evaluate('document.fonts.ready')
                assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth+1'),(code,width,'horizontal overflow')
                assert page.locator('main h1').is_visible()
                assert page.locator('header .language-picker summary').is_visible()
                page.locator('header .language-picker summary').click()
                assert page.locator('.language-menu a').count()==len(CODES)
                box=page.locator('.language-menu').bounding_box()
                assert box['x']>=-1 and box['x']+box['width']<=width+1,(code,width,box)
                assert page.locator('.language-menu [aria-current=page]').count()==1
                page.locator('header .language-picker summary').click()
                for img in page.locator('img').all():
                    img.scroll_into_view_if_needed()
                    assert img.evaluate('el => el.complete && el.naturalWidth>0'),(code,img.get_attribute('src'))
        page.goto(base)
        page.locator('summary').focus()
        page.keyboard.press('Enter')
        assert page.locator('.language-picker').get_attribute('open') is not None
        page.locator('.language-menu a[lang="ru"]').click()
        assert page.url==base+'ru/' and page.locator('html').get_attribute('lang')=='ru'
        for id,command in COMMANDS.items():
            b=page.locator(f'button[data-command="{id}"]')
            copied=b.get_attribute('data-copied')
            b.click()
            expect(b).to_have_text(copied)
            assert page.evaluate('navigator.clipboard.readText()')==command
        page.evaluate("navigator.clipboard.writeText=async()=>{throw new Error('test denied clipboard')}")
        b=page.locator('button[data-command="powershell-install"]')
        b.click()
        expect(b).to_have_text(b.get_attribute('data-selected'))
        assert page.evaluate('window.getSelection().toString()')==COMMANDS['powershell-install']
        page.locator('summary').click()
        page.locator('.language-menu a[lang="ja"]').click()
        assert page.url==base+'ja/' and page.locator('html').get_attribute('lang')=='ja'
        assert page.locator('main h1').is_visible()
        page.locator('summary').click()
        page.locator('.language-menu a[lang="en"]').click()
        assert page.url==base
        assert not errors,errors
        for code,width in [('ru',390),('ja',1440),('en',1440)]:
            page.set_viewport_size({'width':width,'height':900})
            page.goto(base+('' if code=='en' else code+'/'))
            page.screenshot(path=f'/tmp/esh-{code}-{width}.png', full_page=True)
        context.close(); browser.close()
    server.shutdown()
    print('Browser checks passed: all 49 locales at mobile and desktop sizes, loaded assets, keyboard language switch, English return, both copy buttons, manual clipboard fallback.')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--browser',action='store_true')
    args=parser.parse_args()
    check()
    if args.browser: browser_check()
