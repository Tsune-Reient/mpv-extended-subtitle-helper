import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("wiki_translate", Path(__file__).resolve().parents[1] / "tools/wiki_translate.py")
wt = importlib.util.module_from_spec(spec)
spec.loader.exec_module(wt)


class WikiReviewTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.wiki = Path(self.temp.name)
        self.patch = patch.object(wt, "WIKI", self.wiki)
        self.patch.start()
        self.addCleanup(self.patch.stop)
        self.src = "# Guide\n\nPress `Alt+m` and **Save**. [Settings](" + wt.ROOT + "/Settings-menu#the-settings-menu)\n\n```bash\nmpv --version\n```\n\n## More\n\n| Key | Action |\n|---|---|\n| `option_name` | Toggle |\n"
        self.tr = self.src.replace("# Guide", "# Руководство").replace("Press", "Нажмите").replace("**Save**", "**Сохранить**").replace("/Settings-menu#", "/Settings-menu-ru#").replace("## More", "## Дополнительно")
        (self.wiki / "Home.md").write_text(self.src)

    def test_import_review_and_stale_sections(self):
        packet = wt.bundle("Home", "ru")
        self.assertEqual(packet["status"], "missing")
        self.assertEqual(packet["glossary"]["Save"], "Сохранить")
        wt.import_reviewed("Home", "ru", packet, self.tr)
        target = self.wiki / "Home-ru.md"
        self.assertIn('<a name="guide"></a>', target.read_text())
        self.assertEqual(wt.page_state("Home", "ru"), ("reviewed", []))
        (self.wiki / "Home.md").write_text(self.src.replace("Toggle", "Enable"))
        self.assertEqual(wt.page_state("Home", "ru"), ("stale", ["more"]))

    def test_refuse_concurrent_edits(self):
        packet = wt.bundle("Home", "ru")
        target = self.wiki / "Home-ru.md"
        target.write_text("Manual work")
        with self.assertRaisesRegex(ValueError, "target_sha"):
            wt.import_reviewed("Home", "ru", packet, self.tr)
        self.assertEqual(target.read_text(), "Manual work")

    def test_refuse_source_edits(self):
        packet = wt.bundle("Home", "ru")
        (self.wiki / "Home.md").write_text(self.src.replace("Toggle", "Enable"))
        with self.assertRaisesRegex(ValueError, "source_sha"):
            wt.import_reviewed("Home", "ru", packet, self.tr)

    def test_invalid_translation(self):
        for bad in (self.tr.replace("mpv --version", "mpv --help"),
                    self.tr.replace("Alt+m", "Alt+n"),
                    self.tr.replace("/Settings-menu-ru#", "/Features-ru#"),
                    self.tr.replace("| Toggle |","| Toggle | Extra |"),
                    self.tr.replace("## Дополнительно", "### Дополнительно")):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                wt.validate(self.src, bad, "ru")

    def test_existing_anchor_and_display_examples(self):
        src = '# Example\n\n`c (Cyrillic)`, Shift+letter, Ctrl+wheel. `https://example.test/a`\n'
        tr = '<a name="example"></a>\n\n# Пример\n\n`c (кириллица)`, Shift+буква, Ctrl+колёсико. `https://example.test/a`:\n'
        wt.validate(src, tr, "ru")
        self.assertEqual(wt.with_anchors(tr, src).count('<a name="example"></a>'), 1)
        with self.assertRaises(ValueError):
            wt.validate(src, tr.replace("Shift+буква", "Shift+Alt"), "ru")

    def test_menu_tree_localization(self):
        src = "# Menu\n\n```\nTranslation settings\n├─ General\n└─ Save\n```\n"
        tr = "# Меню\n\n```\nНастройки перевода\n├─ Общие\n└─ Сохранить\n```\n"
        wt.validate(src, tr, "ru")
        with self.assertRaises(ValueError):
            wt.validate(src, tr.replace("Общие", "Общая"), "ru")

    def test_translator_diagram(self):
        src = """# Translator

```
Translator
├─ ‹ Back
├─ MyMemory               (no key needed)
│    · MyMemory email      (optional)
└─ Advanced ›
     ├─ Google             · Google Translate API key
     ├─ Yandex             · Yandex API key
     ├─ DeepL              · DeepL API key
     ├─ LLM                · LLM provider · LLM model · LLM API key
     └─ Custom API         · Custom API URL · Custom API key · Custom API answer
```
"""
        tr = """# Переводчик

```
Переводчик
├─ ‹ Назад
├─ MyMemory               (ключ не нужен)
│    · Email для MyMemory (необязательно)
└─ Дополнительно ›
     ├─ Google            · Ключ API Google Translate
     ├─ Яндекс            · Ключ API Яндекса
     ├─ DeepL             · Ключ API DeepL
     ├─ LLM               · Поставщик LLM · Модель LLM · Ключ API LLM
     └─ Свой API          · URL своего API · Ключ своего API · Формат ответа API
```
"""
        wt.validate(src, tr, "ru")
        for bad in (tr.replace("Яндекс ", "Yandex "),
                    tr.replace("│    ·", "│   ·"),
                    tr.replace(" · Модель LLM", ""),
                    tr.replace(" (необязательно)", "")):
            with self.assertRaises(ValueError):
                wt.validate(src, bad, "ru")

    def test_status_legacy_manual_untouched(self):
        p = self.wiki / "Home-ru.md"
        p.write_text("<!-- esh-mt abc def -->\nOld")
        self.assertEqual(wt.page_state("Home","ru")[0], "legacy MT / needs review")
        p.write_text("Manual")
        self.assertEqual(wt.page_state("Home","ru")[0], "untracked manual")
        self.assertEqual(p.read_text(),"Manual")


if __name__ == "__main__":
    unittest.main()
