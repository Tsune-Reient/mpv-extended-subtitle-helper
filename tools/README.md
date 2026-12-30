# Landing page localization

The landing page is a static GitHub Pages site. English stays at the root and all 33 other locale variants have their own directory. Every page includes the same native language picker and locale-aware Wiki links; English (UK) uses the English Wiki. The selector works without JavaScript, and each variant has its own canonical URL, reciprocal hreflang metadata and sitemap entry.

- `page-template.html` is the shared HTML template.
- `../locales/english.json` contains the English copy.
- `../locales/page-copy.tsv` contains the page-specific copy for the 32 translated locales.
- `../locales/translations.json` contains the complete reviewed locale copy, combining the page-specific text with existing ESH README wording and the actual Wiki page headings. English (UK) is generated from English.
- `generate.py` generates `index.html`, the locale pages and the sitemap with the Python standard library. The generated files are committed so GitHub Pages can serve them without a build step.

After changing a template or translation, run:
```sh
python tools/generate.py
python tools/generate.py --check
python tools/check_pages.py
```

When the aligned README or Wiki changes, refresh the shared translated feature descriptions and documentation links from clean checkouts of their current versions, then regenerate:
```sh
python tools/prepare_locales.py /path/to/esh-main /path/to/esh-wiki
python tools/generate.py
python tools/check_pages.py
```

For browser checks with Playwright and an installed Chromium/Chrome:
```sh
python tools/check_pages.py --browser
# CHROMIUM_PATH=/path/to/chromium python tools/check_pages.py --browser
```
The browser check covers phone and desktop sizing, every locale's assets and menu, keyboard-based locale switching, clipboard buttons and manual fallback. The installer commands and URLs are checked byte-for-byte; never translate the commands themselves.
