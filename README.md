# Physics Bowl Study Guide

Two free books and a question index for students preparing for the AAPT PhysicsBowl. [中文](README.zh.md)

**[Open the website](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/)**

| [Study guide](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/CheatSheets.pdf) | [Selected problems](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/SelectedProblems.pdf) |
| :---: | :---: |
| ![A guide page on pulleys, with a sketch, formulas and conditions](docs/previews/guide.png) | ![A page of solutions from the problem book](docs/previews/problems.png) |

## What it is for

The PhysicsBowl has 40 questions in 45 minutes and covers most of high-school physics. AAPT publishes the
old exams, but they are sorted by year. It is hard to find ten questions on one topic, or to look up the
idea behind a question you got wrong.

- The **study guide** explains each topic: the idea in plain words, a sketch where it helps, the formulas,
  when they hold, and common mistakes.
- The **problem book** has ten exam problems for each unit. Each question links to its solution at the back
  and to the unit of the guide that explains it.
- The **[question index](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/questions.html)** sorts every question by unit, topic and level, and
  opens the official exam at the right page.

## How it is made

Both books are written in LaTeX. A Python script builds them together, so that the page numbers and links
between them are always right. It then checks the links and the page margins before it writes the website files.

The recorded sources are in [`data/`](data). The tests in [`tests/`](tests) calculate the numbers in the
guide's examples again and compare them with the printed ones.

## In numbers

| | | Where to check |
| :--- | ---: | :--- |
| Units in the guide | 12 | [`guides/physics/units/`](guides/physics/units) |
| Worked examples in the guide | 89 | [review record](REVIEW.md#study-guide-examples) |
| Selected problems | 120 | [`data/problem-sources.json`](data/problem-sources.json) |
| Exam questions in the index, 2007 to 2026 | 950 | [question index](https://qiuxue-yee.github.io/Physics-Bowl-CheatSheets-prepmaterial/questions.html) |

## Build it yourself

You need Python 3 and TeX Live. From the repository root:

```sh
python -m pip install PyMuPDF
python scripts/build.py --write-docs
python -m unittest discover -s tests
```

The files are described in the [developer notes](docs/DEVELOPMENT.md).

## Known shortcomings

- No physics teacher has reviewed the books. The [review record](REVIEW.md) says what was checked and how.
- The guide is short. It has nothing on inductors, particle physics or the history of physics, and the
  exam sometimes asks about them.
- Nobody has measured whether the books improve scores.
- Offline, the links between the two PDFs work only in some readers.

If you find a mistake, please [open an issue](https://github.com/qiuxue-yee/Physics-Bowl-CheatSheets-prepmaterial/issues).

## Rights

This is an independent project by Ray Zhou and is not endorsed by AAPT. AAPT holds the rights to the exam
questions and to the figures taken from the exams; [THIRD_PARTY.md](THIRD_PARTY.md) lists them. The
[AAPT archive](https://www.aapt.org/Programs/PhysicsBowl/printexams.cfm) has the official exams and solutions. The original text of the books is shared under
[CC BY-NC-SA 4.0](LICENSE), which does not cover AAPT material.
