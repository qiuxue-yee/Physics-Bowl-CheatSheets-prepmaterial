"""Check that the home page and both READMEs point at things that exist."""
from html import unescape
from pathlib import Path
import re
import unittest

import fitz

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
HOME = (DOCS / "index.html").read_text(encoding="utf-8")


class SiteTests(unittest.TestCase):
    def test_home_page_links_exist(self):
        for target in set(re.findall(r'(?:href|src)="([^"]+)"', HOME)):
            if target.startswith("https://"):
                continue
            with self.subTest(target=target):
                self.assertTrue((DOCS / target.split("#")[0]).is_file())

    def test_contents_table_matches_the_guide(self):
        with fitz.open(DOCS / "CheatSheets.pdf") as guide:
            names = guide.resolve_names()
            titles = [re.sub(r"\s+\[Extension\]$", "", title).split(" ", 1)[1]
                      for level, title, _ in guide.get_toc() if level > 1]
        links = re.findall(r'CheatSheets\.pdf#nameddest=([\w.]+)">([^<]+)</a>', HOME)
        self.assertEqual([unescape(text).replace("\u2019", "'") for _, text in links], titles)
        for destination, _ in links:
            self.assertIn(destination, names)

    def test_old_address_serves_the_current_problem_book(self):
        self.assertEqual((DOCS / "Physics_Bowl_Initial_Version.pdf").read_bytes(),
                         (DOCS / "SelectedProblems.pdf").read_bytes())

    def test_readme_links_exist(self):
        for name in ("README.md", "README.zh.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            for target in re.findall(r"\]\(([^)#]+)\)", text):
                if not target.startswith("https://"):
                    with self.subTest(readme=name, target=target):
                        self.assertTrue((ROOT / target).exists())


if __name__ == "__main__":
    unittest.main()
