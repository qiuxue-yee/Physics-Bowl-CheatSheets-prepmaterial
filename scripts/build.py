"""Build and cross-link both Physics Bowl PDFs from the repository root."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
from pdf_links import make_web_books

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / ".build" / "pdf"
ONLINE = ROOT / ".build" / "online"
# The problem book is published as SelectedProblems.pdf. Its source may still carry
# the earlier file name; the first path that exists is used.
PROBLEM_SOURCES = ("problems/SelectedProblems.tex",
                   "problems/Physics_Bowl_Initial_Version.tex")
BOOKS = [
    ("CheatSheets", "guides/physics/CheatSheets.tex"),
    ("SelectedProblems", next(path for path in PROBLEM_SOURCES if (ROOT / path).is_file())),
]
# Old public address -> current file. Both are published, so earlier links still open.
ALIASES = {"Physics_Bowl_Initial_Version.pdf": "SelectedProblems.pdf"}
# Pages that must be in docs/ next to the PDFs.
PAGES = ("index.html", "questions.html")
RELEASE_DATE = (2026, 12, 22)
ZIP_NAME = 'PhysicsBowl_Study_Collection.zip'
README = '''Physics Bowl Study Collection

CheatSheets.pdf       study guide
SelectedProblems.pdf  selected problems with solutions

The two PDFs link to each other. Keep them in the same folder and use a reader
that can open links to another local PDF; not every reader can. The versions on
the website link to each other over the web instead.

These are independent study materials and are not endorsed by AAPT.
Selected questions and some figures are attributed to AAPT source papers.
'''


def create_archive(directory: Path, source: Path) -> None:
    """Package the inspected offline PDFs with a reproducible reading note."""
    temporary = directory / (ZIP_NAME + '.tmp')
    try:
        with ZipFile(temporary, 'w', compression=ZIP_DEFLATED, compresslevel=9) as archive:
            for name, data in [*( (name + '.pdf', (source / (name + '.pdf')).read_bytes())
                                   for name, _ in BOOKS ), ('README.txt', README.encode('utf-8'))]:
                info = ZipInfo(name, (*RELEASE_DATE, 0, 0, 0))
                info.compress_type = ZIP_DEFLATED
                info.external_attr = 0o644 << 16
                archive.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
        with ZipFile(temporary) as archive:
            for name, _ in BOOKS:
                if archive.read(name + '.pdf') != (source / (name + '.pdf')).read_bytes():
                    raise ValueError(f'{name}: archive does not match verified offline PDF')
        temporary.replace(directory / ZIP_NAME)
    finally:
        temporary.unlink(missing_ok=True)


def write_docs() -> None:
    """Publish the checked books under their current and earlier addresses."""
    docs = ROOT / "docs"
    for name, _ in BOOKS:
        shutil.copy2(ONLINE / f"{name}.pdf", docs / f"{name}.pdf")
    for alias, target in ALIASES.items():
        shutil.copy2(ONLINE / target, docs / alias)
    subprocess.run([sys.executable, 'scripts/inspect_pdfs.py', '--pdf-dir', str(docs),
                    '--link-mode', 'online', '--compare-dir', str(ONLINE)], cwd=ROOT, check=True)
    create_archive(docs, BUILD)
    print('Updated verified online PDFs and the offline collection ZIP in docs/.')
    for page in PAGES:
        if not (docs / page).is_file():
            print(f"WARNING: docs/{page} is missing; the site links to it.", file=sys.stderr)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-docs", action="store_true",
                        help="copy verified PDFs to the existing docs URLs")
    args = parser.parse_args()
    subprocess.run([sys.executable, "scripts/generate_crossrefs.py", "--check"],
                   cwd=ROOT, check=True)
    if (ROOT / "scripts/build_question_page.py").is_file():
        subprocess.run([sys.executable, "scripts/build_question_page.py", "--check"],
                       cwd=ROOT, check=True)
    BUILD.mkdir(parents=True, exist_ok=True)
    if not shutil.which("pdflatex"):
        raise SystemExit("pdflatex was not found. Install TeX Live and retry.")
    env = os.environ.copy()
    released = datetime(*RELEASE_DATE, tzinfo=timezone.utc)
    env.setdefault("SOURCE_DATE_EPOCH", str(int(released.timestamp())))
    # The books refer to each other's labels. Alternating passes resolve both
    # page numbers and destinations; the last pass must have no unresolved refs.
    for pass_number in range(1, 4):
        for name, source in BOOKS:
            command = [
                "pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                "-file-line-error", f"-output-directory={BUILD}",
                f"-jobname={name}", source,
            ]
            result = subprocess.run(command, cwd=ROOT, env=env,
                                    stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, text=True,
                                    encoding="utf-8", errors="replace")
            (BUILD / f"{name}.pass{pass_number}.txt").write_text(
                result.stdout, encoding="utf-8")
            if result.returncode:
                print("\n".join(result.stdout.splitlines()[-50:]), file=sys.stderr)
                raise SystemExit(f"{name}: LaTeX failed on pass {pass_number}")
            print(f"{name}: pass {pass_number} complete")
    issues = []
    for name, _ in BOOKS:
        log = (BUILD / f"{name}.log").read_text(encoding="utf-8", errors="replace")
        checks = {
            "undefined references": r"There were undefined references|Reference .+ undefined",
            "duplicate destinations": r"destination with the same identifier",
            "multiply defined labels": r"There were multiply-defined labels",
            "text or a box running into the margin": r"Overfull \\hbox \((?:[2-9]|\d\d+)\.\d+pt too wide\)",
        }
        issues += [f"{name}: {label}" for label, pattern in checks.items()
                   if re.search(pattern, log)]
    if issues:
        raise SystemExit("PDF verification failed:\n- " + "\n- ".join(issues))
    subprocess.run([sys.executable, 'scripts/inspect_pdfs.py', '--pdf-dir', str(BUILD)], cwd=ROOT, check=True)
    make_web_books(BUILD, ONLINE)
    subprocess.run([sys.executable, 'scripts/inspect_pdfs.py', '--pdf-dir', str(ONLINE),
                    '--link-mode', 'online'], cwd=ROOT, check=True)
    if args.write_docs:
        write_docs()
    print("Both PDFs compiled with resolved cross-references.")


if __name__ == "__main__":
    main()
