#! python3  # noqa: E265

"""Changelog of metadata.txt written from CHANGELOG.md, with dates (no QGIS needed)."""

import configparser
import importlib.util
import subprocess
import sys
import unittest
from pathlib import Path

SCRIPT = Path(__file__).parents[2] / "scripts" / "update_metadata_changelog.py"
_spec = importlib.util.spec_from_file_location("update_metadata_changelog", SCRIPT)
script = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(script)

CHANGELOG = """# CHANGELOG

Intro with `## X.Y.Z - YYYY-MM-DD` in it.

<!-- --8<-- [start:changelog] -->
## Unreleased

- Not in metadata.txt

## 3.0.0 - 2026-12-08

Added:

- New `thing`, 100% done (`%SystemRoot%`)

Fixed:

- A bug

## 2.0 - 2026-11-25

- Older
<!-- --8<-- [end:changelog] -->
"""

METADATA = """[general]
name=Scientific Color Maps
version=3.0.0
about=Some text

    on several lines

changelog=
    old hand-written
        - entries

tags=a, b
"""


class TestChangelog(unittest.TestCase):
    def test_read_releases(self):
        releases = script.read_releases(CHANGELOG)
        self.assertEqual([(v, d) for v, d, _ in releases], [("3.0.0", "2026-12-08"), ("2.0", "2026-11-25")])
        self.assertEqual(releases[0][2], ["Added:", "- New `thing`, 100% done (`%SystemRoot%`)", "Fixed:", "- A bug"])
        self.assertEqual(releases[1][2], ["- Older"])  # the end marker is not part of it

    def test_metadata(self):
        """Versions with their dates, no Markdown code marks, no "%" (configparser interpolation)."""
        text = script.updated_metadata(METADATA, script.read_releases(CHANGELOG))
        self.assertNotIn("old hand-written", text)
        self.assertNotIn("Not in metadata.txt", text)  # "## Unreleased" is not a release
        self.assertIn("about=Some text\n\n    on several lines\n", text)  # the rest is kept
        self.assertTrue(text.endswith("\ntags=a, b\n"))  # entries after the changelog too
        parser = configparser.ConfigParser()  # default interpolation, as QGIS reads metadata.txt
        parser.read_string(text)
        changelog = parser["general"]["changelog"]
        self.assertEqual(
            changelog.splitlines(),
            [
                "",
                "3.0.0 (2026-12-08)",
                "Added:",
                "- New thing, 100 done (SystemRoot)",
                "Fixed:",
                "- A bug",
                "2.0 (2026-11-25)",
                "- Older",
            ],
        )
        self.assertEqual(parser["general"]["tags"], "a, b")
        # idempotent
        self.assertEqual(script.updated_metadata(text, script.read_releases(CHANGELOG)), text)

    def test_repository_in_sync(self):
        """metadata.txt matches CHANGELOG.md (run `make changelog` if not)."""
        result = subprocess.run([sys.executable, str(SCRIPT), "--check"], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
