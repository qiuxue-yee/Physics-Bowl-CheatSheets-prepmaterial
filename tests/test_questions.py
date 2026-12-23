"""Schema checks for the question index and its page."""
from collections import Counter
import json
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_question_page
import generate_crossrefs

load = lambda name: json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))
DATA, TOPICS, SOURCES = load("questions.json"), load("problem-topics.json"), load("problem-sources.json")
YEARS = [*range(2007, 2020), *range(2021, 2027)]
UNITS = [u["id"] for u in TOPICS["units"]]


class QuestionIndexTests(unittest.TestCase):
    def test_every_question_of_every_year_is_present_once_and_in_order(self):
        self.assertEqual([p["year"] for p in DATA["papers"]], YEARS)
        self.assertEqual([(q["year"], q["question"]) for q in DATA["questions"]],
                         [(y, n) for y in YEARS for n in range(1, 51)])

    def test_fields(self):
        papers = {p["year"]: p for p in DATA["papers"]}
        required = {"year", "question", "divisions", "unit", "topic", "difficulty", "answer", "page", "url"}
        optional = {"second_unit", "voided", "official_note", "doubt"}
        last = {}
        for q in DATA["questions"]:
            with self.subTest(year=q["year"], question=q["question"]):
                self.assertLessEqual(required, set(q))
                self.assertLessEqual(set(q), required | optional)
                n, paper = q["question"], papers[q["year"]]
                self.assertEqual(q["divisions"], [1] if n <= 10 else [1, 2] if n <= 40 else [2])
                self.assertIn(q["unit"], UNITS)
                if "second_unit" in q:
                    self.assertIn(q["second_unit"], UNITS)
                    self.assertNotEqual(q["second_unit"], q["unit"])
                self.assertIn(q["difficulty"], (1, 2, 3))
                self.assertTrue(q["answer"])
                self.assertEqual(q["answer"], sorted(set(q["answer"])))
                self.assertLessEqual(set(q["answer"]), set("ABCDE"))
                if len(q["answer"]) > 1 or q.get("voided"):
                    self.assertIn("official_note", q)
                self.assertTrue(1 <= q["page"] <= paper["exam_pages"])
                self.assertGreaterEqual(q["page"], last.get(q["year"], 1))
                last[q["year"]] = q["page"]
                self.assertEqual(q["url"], f'{paper["exam_url"]}#page={q["page"]}')
                self.assertTrue(q["url"].startswith("https://www.aapt.org/"))
                self.assertEqual(q["topic"], q["topic"].strip())
                self.assertTrue(2 <= len(q["topic"].split()) <= 14, q["topic"])

    def test_selected_problems_agree_with_the_index(self):
        index = {(q["year"], q["question"]): q for q in DATA["questions"]}
        self.assertEqual(set(TOPICS["problems"]), set(SOURCES))
        keys = []
        for number, source in SOURCES.items():
            q = index[source["year"], source["question"]]
            expected = [q["unit"]] + ([q["second_unit"]] if "second_unit" in q else [])
            self.assertEqual(TOPICS["problems"][number], expected, number)
            self.assertEqual(source["pdf_page"], q["page"])
            self.assertIn(source["official_answer"], q["answer"])
            keys.append((UNITS.index(q["unit"]), source["year"], source["question"]))
        self.assertEqual(keys, sorted(set(keys)), "problems must be ordered by unit, year and question")
        self.assertEqual(Counter(k[0] for k in keys), {i: 10 for i in range(12)})

    def test_generated_files_are_current(self):
        self.assertEqual((ROOT / "docs/questions.html").read_text(encoding="utf-8"), build_question_page.generate())
        self.assertEqual((ROOT / "tex/crossrefs.tex").read_text(encoding="utf-8"), generate_crossrefs.generate())

    def test_page_links(self):
        page = (ROOT / "docs/questions.html").read_text(encoding="utf-8")
        self.assertEqual(page.count("<tr data-y="), 950)
        self.assertEqual({int(n) for n in re.findall(r"#nameddest=solution\.(\d+)", page)},
                         set(map(int, SOURCES)))


if __name__ == "__main__":
    unittest.main()
