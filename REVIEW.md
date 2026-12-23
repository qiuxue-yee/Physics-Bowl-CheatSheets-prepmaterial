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

data/problem-sources.json records each source paper, original question number,
PDF page, official answer, and official solutions URL. The printed problem set
links directly to the source paper, and the automated integrity test compares
every selected answer to the recorded official key.

Corrections that required more than a formatting change:

- **9:** The short bypasses bulb 4. Bulb 2 dims rather than going out; the
  corrected branch currents still give the official answer, bulbs 1 and 3.
- **12:** The capacitance is 5.0 F as shown in the source figure; its value is
  not needed for the voltage calculation at the specified current.
- **22, 23, 28, 29, 36:** Reconnected the appropriate original figures to the
  questions. The repository's previous image filenames did not match question
  numbers.
- **23:** The three equal force magnitudes imply an incline angle of 60 degrees;
  the original explanation did not state this constraint.
- **26:** Restored the original 2015 scenario: vertical rain, a descending car,
  and a 29-degree apparent angle. Correct relative-velocity calculation gives
  5.93 m/s.
- **27:** Replaced an unrelated incline image with a new conical-pendulum
  diagram and corrected the numerical substitution.
- **28:** Corrected the sign in the work–energy balance.
- **30, 33, 39:** Made the original exam's g = 10 m/s² convention explicit;
  problem 39's substitution now retains the required cosine factor.
- **38–39:** Moved the answers into the same answer-box format used elsewhere.

All remaining selected problems were read against their statements and
solutions; their listed answer letters match the official keys. A source may
have appeared in more than one exam; the reference records one verified
occurrence.

## Outstanding items

- Original figure files are kept in `problems/figures/`. Two are not used in
  the current problem set; they are retained rather than discarded.
- The question statements and several figures originate with AAPT. The
  repository documents their provenance but does not claim ownership or grant
  a license for AAPT material.
- This review does not establish real-world learning outcomes, readership or
  endorsement. Collect feedback and report only results that can be verified.
- Recheck altered examples, source references and page links after future
  edits. PDF links to a companion file require both PDFs to remain together.
