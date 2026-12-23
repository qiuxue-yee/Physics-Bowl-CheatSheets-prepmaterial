"""Recompute the numeric guide examples and compare them with the printed solutions."""
from __future__ import annotations

from math import acos, asin, atan2, cos, degrees, exp, hypot, isclose, log, pi, radians, sin, sqrt
from pathlib import Path
import re
import unittest

UNITS = Path(__file__).resolve().parents[1] / "guides/physics/units"
G, R, MU0, HC = 9.8, 8.314, 4e-7 * pi, 1240.0


def solutions() -> dict[tuple[int, int], str]:
    result = {}
    for unit, path in enumerate(sorted(UNITS.glob("*.tex")), 1):
        text = path.read_text(encoding="utf-8")
        for number, body in enumerate(re.findall(
                r"\\begin\{solutionbox\}(.*?)\\end\{solutionbox\}", text, re.S), 1):
            result[unit, number] = body
    return result


def integrate(function, start, stop, steps=2000):
    """Simpson's rule, used so the check does not repeat the printed antiderivative."""
    h = (stop - start) / steps
    inner = sum((4 if i % 2 else 2) * function(start + i * h) for i in range(1, steps))
    return h / 3 * (function(start) + function(stop) + inner)


def orbit():
    radius, surface = 6.37e6 + 4.00e5, 6.37e6
    gm = G * surface**2
    speed = sqrt(gm / radius)
    return radius, gm, speed, 2 * pi * radius / speed


def ice_in_water():
    spare = 0.20 * 4190 * 25 - 0.050 * 3.34e5
    return spare / (0.25 * 4190)


RADIUS, GM, V_ORBIT, T_ORBIT = orbit()
LAMBDA = log(2) / (5 * 3600)

# (unit, example): [(computed value, printed value, text that must appear), ...]
CHECKS = {
    (1, 1): [(hypot(30, 40), 50, "50"), (degrees(atan2(40, 30)), 53.1, "53.1")],
    (1, 2): [(100 * cos(radians(30)), 86.6, "86.6"), (100 * sin(radians(30)), 50, "50")],
    (1, 4): [(20 / 4, 5, "5"), (integrate(lambda t: 5 * t, 0, 4), 40, "40")],
    (2, 1): [(20 / 5, 4, "4")],
    (2, 2): [(2 * G, 19.6, "19.6")],
    (2, 3): [(0.2 * 3 * G, 5.88, "5.88")],
    (2, 4): [(200 * 0.1, 20, "20")],
    (2, 5): [((3 - 2) * G / 5, 1.96, "1.96"), (2 * (G + G / 5), 23.5, "23.5")],
    (2, 6): [(200 / 2, 100, "100"), (2 * 1.5, 3.0, "3.0")],
    (2, 7): [(20**2 / 50, 8, "8m")],
    (2, 9): [(RADIUS, 6.77e6, r"6.77\times10^6"), (GM, 3.98e14, r"3.98\times10^{14}"),
             (V_ORBIT, 7.66e3, r"7.66\times10^3"), (T_ORBIT, 5.55e3, r"5.55\times10^3"),
             (T_ORBIT / 60, 92, "92")],
    (2, 10): [(10 * 3, 30, "30")],
    (2, 11): [(10 / 2, 5, "(0,5)")],
    (3, 1): [(30 * 5, 150, "150")],
    (3, 2): [(50 * 10, 500, "500"), (sqrt(2 * 500 / 5), 14.1, "14.1")],
    (3, 3): [(sqrt(2 * G * 5), 9.9, "9.9")],
    (3, 4): [(integrate(lambda x: 100 * x, 0, 0.2), 2, "2")],
    (4, 1): [(hypot(24, 32), 40, "40")],
    (4, 2): [(integrate(lambda t: 10 * t, 0, 2), 20, "20")],
    (4, 3): [((2 - 3) * 5 / 5, -1, "-1"), (2 * 2 * 5 / 5, 4, "4")],
    (4, 4): [(4 * 6 / 6, 4, "4"), (0.5 * 4 * 36, 72, "72"), (0.5 * 6 * 16, 48, "48")],
    (4, 5): [((3 * 0 + 2 * 5) / 5, 2, "2")],
    (4, 7): [(2000 * log(2.5), 1833, "1833")],
    (4, 8): [(10 * 1500, 15000, "15000")],
    (5, 1): [(10 / 2, 5, "5")],
    (5, 2): [(0.5 * 5 * 20**2, 1000, "1000")],
    (5, 3): [(4.0 * 2.0 / 1.6, 5.0, "5.0"), (0.5 * 4 * 2**2, 8.0, "8.0"),
             (0.5 * 1.6 * 5**2, 20, "20")],
    (5, 4): [(25 * 4 * 2, 200, "200"), (0.5 * 100 * 4 + 25 * 4, 300, "300"),
             (200 / 300, 0.67, "0.67"), (0.5 * 300 * (2 / 3)**2, 67, "67")],
    (5, 8): [(0.5 * 3 * 4 + 0.5 * (0.4 * 3 * 0.2**2) * 100, 8.4, "8.4")],
    (6, 2): [(50 * 2, 100, "100")],
    (6, 3): [(2 * 1.2 * 200, 480, "480")],
    (6, 4): [(350 / 320 * 440, 481, "481")],
    (7, 2): [(2 * (0.1 / 0.05)**2, 8, "8")],
    (7, 3): [(1e5 + 500 * (4 - 25) - 1000 * G * 3, 6.01e4, r"6.01\times10^4")],
    (7, 4): [(0.1 * 2100 * 10 / 1e3, 2.1, "2.1"), (0.1 * 3.34e5 / 1e3, 33.4, "33.4"),
             (0.1 * 4190 * 20 / 1e3, 8.4, "8.4"),
             ((2100 + 33400 + 8380) / 1e3, 43.9, "43.9")],
    (7, 5): [(ice_in_water(), 4.1, "4.1")],
    (7, 7): [(2e5 * 0.01 / R, 241, "241")],
    (7, 8): [(200 / 800, 0.25, r"25\%")],
    (7, 9): [(1 / (1.5 + 5), 2 / 13, r"\dfrac{2}{13}"), (2 / 13, 0.154, r"15\%")],
    (7, 10): [(1 - 300 / 500, 0.4, r"40\%")],
    (7, 11): [(integrate(lambda v: R / v, 1, 2), 5.76, "5.76")],
    (8, 2): [(1 / (1 / 2 + 1 / 3), 1.2, "1.2")],
    (8, 3): [(0.5 * 10e-6 * 50**2, 1.25e-2, r"1.25\times10^{-2}")],
    (9, 2): [(12 / 6, 2, "I=2"), (2 * 2, 4, "4"), (2 * 4, 8, "8")],
    (10, 4): [(MU0 * 5 / (2 * pi * 0.02), 5.0e-5, r"5.0\times10^{-5}")],
    (10, 5): [(MU0 * 2000 * 2, 5.0e-3, r"5.0\times10^{-3}")],
    (10, 6): [(3e8 / 600e-9, 5e14, r"5\times10^{14}")],
    (11, 1): [(degrees(asin(sin(radians(40)) / 1.33)), 28.9, "28.9")],
    (11, 2): [(degrees(asin(1 / 1.5)), 41.8, "41.8")],
    (11, 3): [(1 / (1 / 10 - 1 / 30), 15, "s'=15"), (1 / (1 / 10 - 1 / 5), -10, "s'=-10")],
    (11, 4): [(1 / (-1 / 20 - 1 / 20), -10, "s'=-10"), (10 / 20, 0.5, "0.5")],
    (11, 5): [(1 / (1 / 30 - 1 / 60), 60, "f=60"), (60 / 30, 2, "=2")],
    (12, 1): [(1 / sqrt(1 - 0.64), 5 / 3, r"\tfrac{5}{3}")],
    (12, 3): [(13.6 / 4 - 13.6 / 9, 1.89, "1.89"),
              (HC / (13.6 / 4 - 13.6 / 9), 656, "656")],
    (12, 4): [(13.6 * (1 - 1 / 16), 12.75, "12.75"), (HC / 12.75, 97, "97")],
    (12, 5): [(80 * 0.5**(24 / 8), 10, "10")],
    (12, 6): [(15 / 3, 5.0, "5.0"), (LAMBDA, 3.85e-5, r"3.85\times10^{-5}"),
              (960 / LAMBDA, 2.5e7, r"2.5\times10^7")],
}


class GuideExampleTests(unittest.TestCase):
    def test_printed_numbers_match_a_fresh_calculation(self):
        printed = solutions()
        for key, checks in CHECKS.items():
            for value, shown, text in checks:
                with self.subTest(example=key, text=text):
                    self.assertIn(text, printed[key])
                    self.assertTrue(isclose(value, shown, rel_tol=0.011),
                                    f"computed {value}, printed {shown}")

    def test_projectile_formulas_against_time_stepping(self):
        speed, angle, dt = 17.0, radians(35), 1e-5
        x = y = t = top = 0.0
        vx, vy = speed * cos(angle), speed * sin(angle)
        while True:
            x, y, t = x + vx * dt, y + vy * dt - 0.5 * G * dt * dt, t + dt
            vy -= G * dt
            top = max(top, y)
            if y <= 0:
                break
        self.assertAlmostEqual(t, 2 * speed * sin(angle) / G, delta=1e-3)
        self.assertAlmostEqual(x, speed**2 * sin(2 * angle) / G, delta=1e-2)
        self.assertAlmostEqual(top, speed**2 * sin(angle)**2 / (2 * G), delta=1e-3)

    def test_resonance_peak_is_exact_only_below_the_stated_damping(self):
        def amplitude(w, zeta):
            return 1 / sqrt((1 - w * w)**2 + (2 * zeta * w)**2)
        grid = [i / 20000 for i in range(40000)]
        for zeta in (0.1, 0.3, 0.6):
            peak = max(grid, key=lambda w: amplitude(w, zeta))
            self.assertAlmostEqual(peak, sqrt(1 - 2 * zeta**2), delta=1e-3)
        self.assertEqual(max(grid, key=lambda w: amplitude(w, 0.8)), 0)

    def test_pendulum_accuracy_claims(self):
        for angle, limit in ((10, 0.002), (23, 0.0105)):
            amplitude = radians(angle)
            k = sin(amplitude / 2)
            ratio = 2 / pi * integrate(lambda p: 1 / sqrt(1 - (k * sin(p))**2), 0, pi / 2)
            self.assertGreater(ratio, 1)
            self.assertLess(ratio - 1, limit)
            self.assertAlmostEqual(ratio, 1 + amplitude**2 / 16, delta=1e-4)

    def test_other_stated_facts(self):
        self.assertAlmostEqual(G * (6.37e6 / RADIUS)**2, 8.7, delta=0.05)
        self.assertAlmostEqual(sqrt(2 * G * 6.37e6) / 1e3, 11.2, delta=0.05)
        self.assertGreater(1 - exp(-5), 0.99)
        self.assertAlmostEqual(degrees(acos(0.5)) / 180 * 2, 2 / 3)  # share of the cycle with |x|>A/2


if __name__ == "__main__":
    unittest.main()
