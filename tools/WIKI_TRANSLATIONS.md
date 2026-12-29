# Wiki translation review workflow

The GitHub Wiki remains the source of the guides. The translation workflow no
longer downloads a model, translates fragments, or pushes to the Wiki. It
creates a read-only review queue in the Actions run summary. Old
`esh-mt` pages are **unreviewed**, not proof of quality; untouched manual pages
are **untracked** until explicitly reviewed. Neither is overwritten.

From the main repository's root, clone the public Wiki into a gitignored/local
directory named `wiki`. Do not add that clone or translation drafts to the
main repository.

```sh
git clone https://github.com/Tsune-Reient/mpv-extended-subtitle-helper.wiki.git wiki
python3 tools/wiki_translate.py status --lang ru
python3 tools/wiki_translate.py export ru Settings-menu > settings-ru.json
```

The exported JSON contains the entire English document, the existing
translation for reference, localized Wiki links, the target UI glossary from
`scripts/esh/intl/ru.json`, and the English sections changed since review.
Use the export's instructions with a capable translator of your choice (a
local model, an AI chat, or a fluent human). No service or API key is required.
Keep the source **in context**, rather than translating independent fragments.
Save only the translated Markdown body to `settings-ru.md` and proofread it
against the English document and the actual UI. Where the source uses UI
labels, use the matching target-language wording.

Commands and configuration keys in backticks, links and images, heading
levels, table shapes, and executable code fences must survive unchanged.
The settings-menu and Translator diagrams are special: translate the labels using the actual
UI glossary without changing their tree branch structure or dot-separated labels, and translate
the explanatory annotations. English heading anchors are generated on import. The Russian display-only
examples `c (Cyrillic)`, `Shift+letter` and `Ctrl+wheel` have narrowly
allowlisted localized equivalents; executable syntax remains exact.

Only after linguistic and functional review:

```sh
python3 tools/wiki_translate.py import ru Settings-menu --bundle settings-ru.json --translation settings-ru.md --approve
git -C wiki diff -- Settings-menu-ru.md
```

Import refuses stale exports (source, target or glossary edits), missing or
changed protected content, changed diagram structure or labels, and missing
approval. It writes only the selected local Wiki file. Inspect the diff, then
commit and push the Wiki yourself when satisfied. No automatic publication
takes place. Markdown checks are safeguards, not proof of translation quality.

Reviewed pages have an invisible source-section and glossary hash header.
When the English source or UI glossary changes, the read-only queue reports
which English headings (including standalone bold sections) changed. If a
reviewed page is edited manually, the queue flags it for review instead of
overwriting it. Re-export, review and import to record a new baseline. A
fresh export always binds to the current source, target and glossary;
never reuse an export after a conflicting edit.

Run the structural unit tests with:

```sh
python3 -m unittest discover -s tests -p test_wiki_translate.py
```
