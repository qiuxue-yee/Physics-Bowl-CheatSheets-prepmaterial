"""Regression checks against the original structure and recorded answer keys."""
from __future__ import annotations

import json
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MAP = json.loads((ROOT / "data/problem-topics.json").read_text(encoding="utf-8"))
SOURCES = json.loads((ROOT / "data/problem-sources.json").read_text(encoding="utf-8"))


def parts(folder: str) -> dict[int, str]:
    """Blocks of problems/questions or problems/solutions by problem number."""
    result = {}
    for path in sorted((ROOT / "problems" / folder).glob("*.tex")):
        text = path.read_text(encoding="utf-8")
        markers = list(re.finditer(r"(?m)^% Problem (\d+)\s*$", text))
        for index, marker in enumerate(markers):
            number = int(marker.group(1))
            end = markers[index + 1].start() if index + 1 < len(markers) else len(text)
            if number in result:
                raise AssertionError(f"Duplicate problem {number}")
            result[number] = text[marker.start():end]
    return result


def problem_blocks() -> dict[int, str]:
    questions, solutions = parts("questions"), parts("solutions")
    if list(questions) != list(solutions):
        raise AssertionError("Questions and solutions do not match")
    return {number: questions[number] + solutions[number] for number in questions}


class MaterialIntegrityTests(unittest.TestCase):
    def test_units_and_examples_are_preserved(self):
        units = sorted((ROOT / "guides/physics/units").glob("*.tex"))
        self.assertEqual(len(units), 12)
        example_counts = []
        labels = set()
        point_count = 0
        for unit in units:
            text = unit.read_text(encoding="utf-8")
            label = re.search(r"\\label\{unit:([^}]+)\}", text)
            self.assertIsNotNone(label, unit)
            self.assertNotIn(label.group(1), labels)
            labels.add(label.group(1))
            point_count += text.count(r"\begin{KnowledgePoint}")
            starts = text.count(r"\begin{cheatproblem}")
            self.assertEqual(starts, text.count(r"\end{cheatproblem}"), unit)
            for example in re.findall(
                r"\\begin\{cheatproblem\}(.*?)\\end\{cheatproblem\}", text, re.S
            ):
                self.assertIn(r"\begin{solutionbox}", example, unit)
            example_counts.append(starts)
        self.assertEqual(labels, {u["id"] for u in MAP["units"]})
        self.assertEqual(point_count, 53)
        self.assertEqual(example_counts, [10, 11, 6, 8, 10, 5, 11, 4, 4, 7, 6, 7])

    def test_all_questions_have_sources_and_match_recorded_answer_keys(self):
        questions, solutions = parts("questions"), parts("solutions")
        self.assertEqual(list(questions), list(range(1, len(SOURCES) + 1)))
        self.assertEqual(list(questions), list(solutions))
        reproduced = 0
        for number, question in questions.items():
            with self.subTest(problem=number):
                source, solution, n = SOURCES[str(number)], solutions[number], "{" + str(number) + "}"
                self.assertEqual(question.count(r"\label{prob:" + str(number) + "}"), 1)
                self.assertIn(r"\StudyGuideLinks" + n, question)
                self.assertIn(r"\SolutionLink" + n, question)
                for word in ("answerbox", "insightbox", "solutionbox", "finalanswer"):
                    self.assertNotIn(word, question)
                self.assertIn(r"\SolutionHead" + n, solution)
                self.assertIn(r"\begin{insightbox}", solution)
                self.assertIn(r"\begin{solutionbox}", solution)
                if source["text"] == "reproduced":
                    reproduced += 1
                    self.assertIn(r"\ProblemSource" + n, question)
                else:
                    self.assertEqual(source["text"], "paraphrased")
                    self.assertIn(r"\ExamLink" + n, question)
                    self.assertNotIn(r"\begin{enumerate}", question)
                    self.assertNotIn(r"\includegraphics", question)
                    self.assertIn(r"\Trap{", solution)
                answer = re.search(r"\\finalanswer\{\(([A-E])\)", solution)
                self.assertIsNotNone(answer)
                self.assertEqual(answer.group(1), source["official_answer"])
                self.assertTrue(source["url"].startswith("https://www.aapt.org/"))
                self.assertTrue(source["solutions_url"].startswith("https://www.aapt.org/"))
                self.assertGreater(source["pdf_page"], 0)
        self.assertEqual(reproduced, 39)

    def test_every_figure_is_used_once_by_the_question_it_is_named_after(self):
        used = []
        for number, block in parts("questions").items():
            source = SOURCES[str(number)]
            for filename in re.findall(r"\\includegraphics(?:\[[^]]+\])?\{([^}]+)\}", block):
                with self.subTest(problem=number, filename=filename):
                    self.assertEqual(filename, f"{source['year']}-q{source['question']:02d}.png")
                used.append(filename)
        files = [path.name for path in (ROOT / "problems/figures").glob("*.png")]
        self.assertEqual(sorted(used), sorted(files))
        conical = next(n for n, s in SOURCES.items() if (s["year"], s["question"]) == (2015, 40))
        self.assertIn(r"\begin{tikzpicture}", parts("questions")[int(conical)])

    def test_third_party_table_lists_every_reproduced_question_and_figure(self):
        text = (ROOT / "THIRD_PARTY.md").read_text(encoding="utf-8")
        rows = re.findall(r"(?m)^\| (\d+) \| (\d{4}) \| (\d+) \| (\d+) \| (.*?) \|$", text)
        questions = parts("questions")
        expected = []
        for number, source in SOURCES.items():
            if source["text"] == "reproduced":
                figure = re.search(r"\\includegraphics(?:\[[^]]+\])?\{([^}]+)\}", questions[int(number)])
                expected.append((number, str(source["year"]), str(source["question"]), str(source["pdf_page"]),
                                 f"`{figure.group(1)}`" if figure else
                                 "redrawn in LaTeX" if "tikzpicture" in questions[int(number)] else "none"))
        self.assertEqual(rows, expected)


if __name__ == "__main__":
    unittest.main()
