# Developer notes

| Path | What it contains |
| :--- | :--- |
| `guides/physics/CheatSheets.tex` | Study guide: entry point and its layout macros |
| `guides/physics/units/` | One source file per unit |
| `problems/` | Problem book: questions, solutions and figures |
| `tex/common.tex` | Preamble shared by both books |
| `tex/crossrefs.tex` | Links between the books, written by `scripts/generate_crossrefs.py` |
| `data/` | Topic map, sources and the question index |
| `docs/` | The website: home page, question index, PDFs and previews |
| `scripts/` and `tests/` | Build and checks |

`docs/SelectedProblems.pdf` is the current problem book. `docs/Physics_Bowl_Initial_Version.pdf` is a copy
of it, kept because earlier links use that name. The build writes both.

Install Python 3 and TeX Live with pdfLaTeX, TikZ, tcolorbox and siunitx. From
the repository root:

```sh
python -m pip install PyMuPDF
python scripts/build.py --write-docs
python -m unittest discover -s tests
python scripts/inspect_pdfs.py
python scripts/inspect_pdfs.py --pdf-dir docs --link-mode online --compare-dir .build/online
```

The build alternates LaTeX passes to resolve references between books. The PDF
inspection checks page bounds, companion destinations and source links. The
build verifies the offline PDFs, creates online editions with HTTPS companion
links, checks both forms before publishing, and packages the offline editions
with reading instructions. Tests compare their text, page images and targets.
Integrity tests compare answers against the recorded key data; the editorial
review documents the separate comparison with AAPT's published keys.
When editing the topic map or sources, update the JSON files in `data/` and
run `python scripts/generate_crossrefs.py` before building. GitHub Actions
builds the PDFs on pushes to `main`. The `docs/` reading page is published
when GitHub Pages is enabled for the repository and configured to use GitHub
Actions; otherwise the build still produces the PDF artifacts.

