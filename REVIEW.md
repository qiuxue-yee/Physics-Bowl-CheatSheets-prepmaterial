# Editorial and accuracy review

Review of the reorganized edition, 2026-10-30. The baseline is Git commit
bd56eec91492894cd103475f2dcb63368ea1c4ee; the original sources and PDFs
remain available in its history.

The review covered the statements, worked solutions, units, assumptions, and
topic placement of all **71 guide examples** and **39 selected problems**.
The selected answers were also compared with the official AAPT answer keys.
The checks are documented below and in the regression tests; they are not a
substitute for an independent subject-matter review.

The automated integrity test compares the printed answers to the recorded
keys in `data/problem-sources.json`; it does not independently retrieve or
recheck AAPT's current publications. The key comparison above describes the
editorial review, not a live verification performed by the test.

The public website's PDFs use HTTPS companion links so browser PDF viewers can
open the other book. The ZIP retains local-file companion links for compatible
offline PDF readers. Automated checks compare the editions' text, sample page
images and link destinations.

## Study guide examples

Second review, 2026-12-22. The guide now has **89 worked examples** in 53 topics. The October review above
covered the 71 examples of that edition. In December all 71 were solved again in two groups, and 18
examples were added. In the second group each answer was worked out before the printed solution was read.
**No printed answer to the 71 examples was wrong.** The review did find wrong or missing conditions, which
are listed below. This was a self-check, not a review by a physics teacher.

Example numbers restart in each unit. The numbers below are those of the present edition.

| Unit | Solved again, first group (25) | Solved again, second group (46) | New (18) |
| --- | --- | --- | --- |
| 1. Kinematics | 1, 3, 6, 8, 9, 10 | 2, 4, 5, 7 | |
| 2. Newtonian dynamics | | 1, 2, 3, 4, 7, 8, 10, 11 | 5, 6, 9 |
| 3. Work, energy, power | 2 | 1, 3, 4, 5, 6 | |
| 4. Momentum and collisions | 3, 4, 7 | 1, 2, 5, 6, 8 | |
| 5. Rotational motion | 5, 8, 9 | 1, 2, 6, 7, 10 | 3, 4 |
| 6. Oscillations and waves | 1, 4, 5 | 2, 3 | |
| 7. Fluids and thermodynamics | 3, 7, 11 | 1, 2, 6, 10 | 4, 5, 8, 9 |
| 8. Electrostatics | 1 | 2, 3, 4 | |
| 9. DC circuits | | 1, 2, 3, 4 | |
| 10. Magnetism and induction | 1 | 2, 3, 6, 7 | 4, 5 |
| 11. Optics | 1, 2, 5 | 6 | 3, 4 |
| 12. Modern physics | 1 | 2 | 3, 4, 5, 6, 7 |

In the second group the work was also checked with a computer where that made sense: projectile motion by
time steps, the isothermal work and the moments of inertia by numerical integration, and the RC circuit by
solving its equation numerically. `tests/test_guide_examples.py` calculates the numbers of the old and new
examples again, in 57 of the 89 examples, and compares them with the printed text.

What was found and changed:

- **6.4 Doppler effect.** The guide said that the speeds must be small. The formula for sound is exact along
  the line of motion as long as the source is slower than sound. An observer moving away must also be slower
  than sound. The explanation of the formula stood one section too early and was moved.
- **6.5 Driven oscillations.** The peak at $\omega_0\sqrt{1-2\zeta^2}$ is exact for
  $\zeta<1/\sqrt2$, not an approximation for light damping. For larger $\zeta$ there is no peak.
- **6.1 Pendulum.** The small-angle formula is good to 0.2% at 10 degrees and to 1% at 23 degrees. The guide
  had claimed only 1% at 10 degrees.
- **Unit 7, Example 7.** The answer 240.6 K was printed as about 240 K. The data now have three significant
  figures and the answer is 241 K.
- **Unit 5, Example 6.** The axis must be parallel to the central axis of the disk. This is now stated.
- **Unit 11, Example 6.** A bright fringe of order $m$ exists only if $|m|\lambda\le d$. This is now stated.
- **2.6 Impulse** now names the net force, and **8.1** says that $V=0$ is taken far away from a point charge.
- **5.2 Angular momentum** had two examples about rolling. They moved to 5.4, and 5.2 has two examples of
  conservation.
- **Unit 12** promised atomic spectra but did not cover them. Section 12.3 was added.
- Topics that the selected problems use but the guide did not explain were added: pulleys, circular orbits,
  latent heat and mirrors. Heat engines, Ampere's law and nuclear decay now have examples.

## Selected problems

The problem book was rebuilt in December 2026. It now has 120 problems, ten
for each unit, ordered by year and question number. The question part comes
first and the solution part second.

- The 39 earlier problems keep their text, figures and solutions. A script
  compared all 39 with the previous edition and found no difference except
  the new numbers and figure file names.
- The 81 new problems give the year, the question number and one line in our
  own words. The question itself stays in the official exam. Each has a key
  insight, a solution and a common mistake.

Each new problem was solved before its answer was compared with the official
one. All 81 answers agree with the official letters. For the exams from 2018
on, the short official solutions had been seen earlier, while the answer keys
were read, so for those years the check was less independent. Two answers
agree only after rounding: 2022 Question 28 (0.225, printed 0.230) and 2024
Question 44 (2096 N, printed 2090 N).

`tests/test_calculations.py` recalculates 27 of the new answers. No teacher
or other outside reader has reviewed the new solutions.

### New numbers of the 39 earlier problems

Old number → new number: 1→1, 2→11, 3→51, 4→61, 5→12, 6→62, 7→81, 8→92, 9→83, 10→2, 11→63, 12→84, 13→3, 14→24, 15→42, 16→43, 17→44, 18→64, 19→65, 20→45, 21→105, 22→85, 23→15, 24→54, 25→108, 26→5, 27→16, 28→17, 29→38, 30→8, 31→57, 32→118, 33→39, 34→110, 35→9, 36→19, 37→69, 38→50, 39→7.

### Earlier corrections

The new numbers are used here.

- **5** (2015 Question 36): Restored the original scenario: vertical rain, a
  descending car, and a 29-degree apparent angle. The correct relative-velocity
  calculation gives 5.93 m/s.
- **7, 8, 39** (2017 Question 32, 2018 Question 28, 2019 Question 16): Made the
  original exam's g = 10 m/s² convention explicit. The substitution in 7 now
  keeps the required cosine factor.
- **15** (2015 Question 24): The three equal force magnitudes imply an incline
  angle of 60 degrees; the original explanation did not state this.
- **16** (2015 Question 40): Replaced an unrelated incline image with a new
  conical-pendulum diagram and corrected the numerical substitution.
- **17** (2017 Question 25): Corrected the sign in the work–energy balance.
- **83** (2009 Question 26): The short bypasses bulb 4. Bulb 2 dims rather than
  going out; the corrected currents still give the official answer, bulbs 1
  and 3.
- **84** (2009 Question 36): The capacitance is 5.0 F, as in the source figure.
  Its value is not needed.
- **15, 17, 19, 38, 85**: Reconnected the right figures. All 19 figures were
  compared again with the exam pages in December 2026, and all match.

## Question index

`data/questions.json` lists every question of the 19 exams that AAPT offers
from 2007 to 2026, 50 per year and 950 in total. AAPT lists no exam for
2020. Every exam page was read, and each question was sorted by hand. The
rules for units and levels are in the file.

| Unit | Questions | Level 1 / 2 / 3 | In the problem book |
| --- | ---: | ---: | ---: |
| 1. Kinematics | 193 | 124 / 50 / 19 | 1–10 |
| 2. Newtonian Dynamics | 111 | 57 / 44 / 10 | 11–20 |
| 3. Work, Energy, Power | 51 | 31 / 17 / 3 | 21–30 |
| 4. Momentum and Collisions | 40 | 15 / 17 / 8 | 31–40 |
| 5. Rotational Motion | 59 | 20 / 23 / 16 | 41–50 |
| 6. Oscillations and Waves | 71 | 43 / 24 / 4 | 51–60 |
| 7. Fluids and Thermodynamics | 105 | 57 / 36 / 12 | 61–70 |
| 8. Electrostatics | 48 | 19 / 23 / 6 | 71–80 |
| 9. DC Circuits | 60 | 17 / 29 / 14 | 81–90 |
| 10. Magnetism and Induction | 56 | 17 / 29 / 10 | 91–100 |
| 11. Optics | 62 | 26 / 30 / 6 | 101–110 |
| 12. Modern Physics | 94 | 61 / 23 / 10 | 111–120 |
| Total | 950 | 487 / 345 / 118 | 120 |

### Checks

- All 38 official PDFs (exam and solutions for each year) were downloaded from
  the addresses in the file on 22 December 2026. Page numbers refer to these
  files.
- For 2007 to 2017 the official letters appear twice, in a table and in the
  solution text. The two agree for all 550 questions. For 2018 to 2026 they
  appear once and were read from the text of the PDF.
- A random sample of 120 questions, ten per unit, was sorted a second time
  from the original pages without looking at the first result. The unit differed
  for 5 of 120 (4.2%). Two were errors and were corrected (2012 Question 23
  and 2026 Question 13), and three were borderline. No page number or topic was
  wrong. The level differed by one for 27 of 120 (22%) and never by two, so a
  level is only a rough guide. Both readings were done by the same reviewer.
- A search for the same two errors in the other questions found none.

### Official corrections

| Year | Question | Official answer | Remark |
| ---: | ---: | --- | --- |
| 2019 | 6 | B or C | Officially two answers: a conversion printed in the question is wrong, which makes B valid as well as the intended C. |
| 2019 | 26 | D | Officially voided on paper: choice D was misprinted in the PDF, so everyone who used the PDF received credit. |
| 2024 | 9 | A or C | Officially two answers: A if the normal force is taken into account, C if it is not. |
| 2026 | 23 | B or D | Officially two answers: B and D are the same amount written in two ways. |
| 2026 | 44 | C or D | Officially two answers: C and D are both true. |
| 2026 | 49 | C | Official remark: C was intended, but the two pressures are switched in the printed choice. |

### Doubtful questions and keys

These are our own findings. AAPT has not confirmed them. The index keeps the
official letter.

| Year | Question | Official answer | Our note |
| ---: | ---: | --- | --- |
| 2007 | 50 | A | Choice A is printed as 0.405 time constants, but the official solution finds 0.313. The 2024 exam repeats the question with 0.313. |
| 2019 | 30 | C | The official solution spins the wheel as if its axle were fixed. For a wheel that really rolls along the ground, the question does not say how the axle is held, so the speed is not determined. |
| 2019 | 44 | A | Choice E can also be defended, because the allowed standing-wave frequencies depend on the length. |
| 2021 | 33 | A | The letter is right, but the official reason (equal length) is not sufficient. The two pin positions happen to give equal periods. |
| 2022 | 9 | B | The key says B, a decrease in potential energy, but the truck climbs. The official explanation (energy goes into height, heat and work) supports D. |
| 2022 | 15 | D | Direct calculation gives about 64 s. The printed choice is 62.4 s, probably because the two periods were rounded first. |
| 2022 | 36 | A | The key says all colors leave together. In glass red light is faster, and for slanted light it leaves first, which is choice B. |
| 2022 | 50 | C | The size is right, but the work done on a gas that is compressed is positive. The printed choices are all negative. |
| 2023 | 22 | A | With the data given, the point of equal pulls is about 2.6 x 10^5 km from Earth, which is not a choice. The key gives the distance of the real Lagrange point, which has a different definition. |
| 2023 | 24 | C | Three seconds of sound travel is about 1030 m. The printed choice is 1080 m. |
| 2024 | 15 | C | The letter is right, but the official reason is not: a smaller restoring torque alone would make the period longer. |
| 2025 | 49 | E | The letter is right, but the official explanation says the fields cancel. They add up. |
| 2026 | 47 | A | With a vertical field, only its part perpendicular to the rails counts, and the terminal speed is about 2.7 m/s. The key gives 2.3 m/s. |
| 2026 | 48 | B | If Q means charge, choice A is also correct. |

## Outstanding items

- Problem 85 (2012 Question 39): choice (C) was misprinted as 18.0 Ω. It now reads 16.0 Ω, as in the exam. The answer did not change.
- Problem 108 (2015 Question 34): the book leaves out the middle column of the
  answer table in the exam.
- The question statements and 19 figures originate with AAPT. No permission is
  recorded; see `THIRD_PARTY.md`.
- This review does not establish real-world learning outcomes, readership or
  endorsement. Collect feedback and report only results that can be verified.
- Recheck altered examples, source references and page links after future
  edits. PDF links to a companion file require both PDFs to remain together.
