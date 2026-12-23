"""Tests for tell_scan.py. Run with: python -m unittest discover -s tests"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[1]
    / "skills/human-academic-writing/scripts/tell_scan.py"
)


def scan(text):
    with tempfile.TemporaryDirectory() as folder:
        draft = Path(folder) / "draft.txt"
        draft.write_text(text, encoding="utf-8")
        result = subprocess.run(
            [sys.executable, "-X", "utf8", str(SCRIPT), str(draft)],
            capture_output=True, encoding="utf-8", check=True,
        )
    return result.stdout


class TellScanTest(unittest.TestCase):
    def test_counts_watch_words_in_any_case_and_form(self):
        out = scan("We Delved into the data. This is a pivotal result.")
        self.assertIn("watch-words=2", out)
        self.assertIn("['delved', 'pivotal']", out)

    def test_plain_text_has_no_hits(self):
        out = scan("We ran twelve trials. Three of them failed.")
        self.assertIn("watch-words=0", out)
        self.assertIn("residue found: []", out)

    def test_finds_leftover_chat_text(self):
        out = scan("Certainly! Here is the revised abstract for you.")
        self.assertIn("'certainly!'", out)
        self.assertIn("'here is the revised'", out)

    def test_counts_em_and_en_dashes(self):
        self.assertIn("em/en dashes: 2", scan("One \u2014 two, pages 3\u20134 here."))

    def test_empty_draft_does_not_crash(self):
        self.assertIn("words=0", scan(""))


if __name__ == "__main__":
    unittest.main()
