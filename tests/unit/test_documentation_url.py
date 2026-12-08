#! python3  # noqa: E265

"""Documentation URL opened by the Help menu and the settings page (no QGIS needed)."""

import re
import unittest
from pathlib import Path

from scientific_color_maps.__about__ import (
    DOCUMENTATION_LANGUAGES,
    __uri_documentation__,
    documentation_url,
)

MKDOCS = Path(__file__).parents[2] / "mkdocs.yml"


class TestDocumentationUrl(unittest.TestCase):
    def test_translated_languages(self):
        self.assertEqual(documentation_url("fr"), f"{__uri_documentation__}fr/")
        self.assertEqual(documentation_url("zh_CN"), f"{__uri_documentation__}zh/")
        self.assertEqual(documentation_url("AR"), f"{__uri_documentation__}ar/")

    def test_english_and_others(self):
        for locale in ("en", "en_US", "de", "", None):
            with self.subTest(locale=locale):
                self.assertEqual(documentation_url(locale), __uri_documentation__)

    def test_languages_of_the_documentation(self):
        """The languages built by mkdocs.yml (en is the root) are those the plugin links to."""
        locales = set(re.findall(r"^\s*- locale: (\w+)", MKDOCS.read_text(encoding="utf-8"), re.M))
        self.assertEqual(locales - {"en"}, set(DOCUMENTATION_LANGUAGES))
        self.assertIn(__uri_documentation__.rstrip("/"), MKDOCS.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
