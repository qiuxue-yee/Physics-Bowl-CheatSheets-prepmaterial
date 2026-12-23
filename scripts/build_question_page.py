"""Write docs/questions.html from data/questions.json: one static page, no framework."""
from __future__ import annotations

from html import escape
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs/questions.html"
BOOK = "SelectedProblems.pdf"

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PhysicsBowl Question Index</title>
<meta name="description" content="Every PhysicsBowl question from 2007 to 2026, sorted by topic, with links to the official exams.">
<link rel="icon" href="assets/favicon.svg">
<style>
:root { color-scheme: light; accent-color: #000; }
* { box-sizing: border-box; }
body { margin: 0 auto; max-width: 62rem; padding: 1.5rem 1rem 3rem; background: #fff; color: #000;
  font: 1rem/1.45 "Times New Roman", Times, serif; }
h1 { font-size: 1.7rem; line-height: 1.2; margin: 0 0 .6rem; }
h2 { font-size: 1.2rem; margin: 1.8rem 0 .5rem; }
p { max-width: 44rem; margin: 0 0 .7rem; }
a { color: inherit; text-underline-offset: 2px; }
form { display: flex; flex-wrap: wrap; gap: .6rem 1rem; align-items: end; margin: 1.2rem 0 .8rem; }
label { display: block; font-size: .95rem; }
input[type=search], select, button { display: block; font: inherit; color: #000; background: #fff;
  border: 1px solid #000; border-radius: 0; padding: .3rem .4rem; height: 2.3rem; }
.search { flex: 1 1 14rem; }
.search input { width: 100%; }
.check { display: flex; align-items: center; gap: .4rem; height: 2.3rem; }
:focus-visible { outline: 2px solid #000; outline-offset: 2px; }
#count { margin: 0 0 .5rem; }
table { width: 100%; border-collapse: collapse; }
th, td { text-align: left; vertical-align: top; padding: .35rem .9rem .35rem 0; border-bottom: 1px solid #ccc; }
th { border-bottom: 1px solid #000; }
td:first-child, td:last-child { white-space: nowrap; }
td:nth-child(4), th:nth-child(4) { text-align: center; }
small { display: block; font-size: .88rem; color: #333; }
.hide .a { display: none; }
tr[hidden], form[hidden] { display: none; }
@media (max-width: 640px) {
  thead { position: absolute; clip-path: inset(50%); width: 1px; height: 1px; overflow: hidden; }
  table, tbody { display: block; }
  tr { display: block; padding: .55rem 0; border-bottom: 1px solid #ccc; }
  td, td:nth-child(4) { display: inline; padding: 0 .7rem 0 0; border: 0; text-align: left; }
  td:nth-child(2) { display: block; padding: 0; }
  td:nth-child(4)::before { content: "Level "; }
  td.a::before { content: "Answer "; }
  .hide td.a { display: none; }
  form > div { flex: 1 1 40%; min-width: 0; }
  .search { flex-basis: 100%; }
  select { width: 100%; }
}
@media print { form { display: none; } }
</style>
</head>
"""

SCRIPT = """<script>
(function () {
  var form = document.querySelector('form'), table = document.querySelector('table'),
      rows = Array.prototype.slice.call(table.tBodies[0].rows), count = document.getElementById('count');
  var data = rows.map(function (r) {
    return { r: r, y: r.dataset.y, u: ' ' + r.dataset.u + ' ', d: r.dataset.d,
             b: r.cells[5].textContent.trim() !== '',
             t: (r.cells[0].textContent + ' ' + r.cells[1].firstChild.textContent + ' ' + r.cells[2].textContent).toLowerCase() };
  });
  function apply() {
    var u = form.unit.value, y = form.year.value, d = form.level.value, b = form.book.checked,
        words = form.q.value.toLowerCase().split(/\\s+/).filter(Boolean), n = 0;
    data.forEach(function (e) {
      var ok = (!u || e.u.indexOf(' ' + u + ' ') >= 0) && (!y || e.y === y) && (!d || e.d === d) &&
               (!b || e.b) && words.every(function (w) { return e.t.indexOf(w) >= 0; });
      e.r.hidden = !ok; if (ok) n++;
    });
    count.textContent = n ? n + ' of ' + data.length + ' questions' : 'No question matches. Remove a filter or a word.';
    table.classList.toggle('hide', !form.answers.checked);
  }
  form.hidden = false;
  form.addEventListener('input', apply);
  form.addEventListener('reset', function () { setTimeout(apply, 0); });
  form.addEventListener('submit', function (e) { e.preventDefault(); });
  apply();
})();
</script>
"""


def options(pairs) -> str:
    return "".join(f'<option value="{escape(str(v))}">{escape(str(t))}</option>' for v, t in pairs)


def generate() -> str:
    data = json.loads((ROOT / "data/questions.json").read_text(encoding="utf-8"))
    units = {u["id"]: u["title"] for u in
             json.loads((ROOT / "data/problem-topics.json").read_text(encoding="utf-8"))["units"]}
    book = {(s["year"], s["question"]): int(n) for n, s in
            json.loads((ROOT / "data/problem-sources.json").read_text(encoding="utf-8")).items()}
    questions = data["questions"]
    years = sorted({q["year"] for q in questions})
    levels = data["difficulty_rule"]
    parts = [HEAD, '<body>\n<p><a href="index.html">Physics Bowl Study Guide</a></p>\n'
             "<h1>PhysicsBowl Question Index</h1>\n"
             f"<p>All {len(questions)} questions from {years[0]} to {years[-1]}. The year opens the official exam "
             f"at the right page. {len(book)} questions also have a link to our solution.</p>\n",
             '<form hidden>\n'
             '<div class="search"><label for="q">Search topics</label><input type="search" id="q" name="q" autocomplete="off"></div>\n'
             '<div><label for="unit">Unit</label><select id="unit" name="unit"><option value="">All units</option>'
             + options(units.items()) + '</select></div>\n'
             '<div><label for="year">Year</label><select id="year" name="year"><option value="">All years</option>'
             + options((y, y) for y in reversed(years)) + '</select></div>\n'
             '<div><label for="level">Level</label><select id="level" name="level"><option value="">All levels</option>'
             + options((d, d) for d in "123") + '</select></div>\n'
             '<label class="check"><input type="checkbox" name="book"> With solution</label>\n'
             '<label class="check"><input type="checkbox" name="answers"> Show answers</label>\n'
             '<button type="reset">Clear</button>\n</form>\n'
             f'<p id="count" aria-live="polite">{len(questions)} questions</p>\n'
             '<table>\n<thead><tr><th scope="col">Exam</th><th scope="col">Topic</th><th scope="col">Unit</th>'
             '<th scope="col">Level</th><th scope="col" class="a">Answer</th><th scope="col">Solution</th></tr></thead>\n<tbody>\n']
    for q in questions:
        ids = [q["unit"]] + ([q["second_unit"]] if "second_unit" in q else [])
        notes = "".join(f'<small class="a">{label} {escape(q[key])}</small>'
                        for key, label in (("official_note", ""), ("doubt", "Our note:")) if key in q)
        number = book.get((q["year"], q["question"]))
        link = (f'<a href="{BOOK}#nameddest=solution.{number}">Problem {number}</a>' if number else "")
        parts.append(f'<tr data-y="{q["year"]}" data-u="{" ".join(ids)}" data-d="{q["difficulty"]}">'
                     f'<td><a href="{escape(q["url"])}">{q["year"]} Q{q["question"]}</a></td>'
                     f'<td>{escape(q["topic"][0].upper() + q["topic"][1:])}{notes}</td><td>{escape("; ".join(units[i] for i in ids))}</td>'
                     f'<td>{q["difficulty"]}</td><td class="a">{" or ".join(q["answer"])}</td><td>{link}</td></tr>\n')
    parts.append("</tbody>\n</table>\n<h2>Notes</h2>\n"
                 f"<p>Level 1: {escape(levels['1'])}. Level 2: {escape(levels['2'])}. "
                 f"Level 3: {escape(levels['3'])}. Topics and levels are our own judgment.</p>\n"
                 "<p>Answers are the official letters. Turn on “Show answers” to see them, together with "
                 "official corrections and our own doubts.</p>\n"
                 "<p>Questions 1–10 are for Division 1 only and Questions 41–50 for Division 2 only. "
                 "AAPT lists no exam for 2020.</p>\n<p>AAPT holds the rights to the exams. "
                 "This index is independent and is not endorsed by AAPT. It has no question text, only links. "
                 'The <a href="https://www.aapt.org/Programs/PhysicsBowl/printexams.cfm">official archive</a> '
                 "has all exams and solutions.</p>\n")
    parts += [SCRIPT, "</body>\n</html>\n"]
    return "".join(parts)


def main() -> None:
    text = generate()
    if "--check" in sys.argv:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != text:
            raise SystemExit("docs/questions.html is stale; run python scripts/build_question_page.py")
        print("The question page matches the index.")
        return
    OUTPUT.write_text(text, encoding="utf-8", newline="\n")
    print(f"Wrote {OUTPUT.relative_to(ROOT)} ({len(text) // 1024} KB)")


if __name__ == "__main__":
    main()
