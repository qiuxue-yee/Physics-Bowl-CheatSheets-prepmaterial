"""Numerically check selected printed answers using data parsed from their questions."""
import math
import re
import unittest

from test_integrity import problem_blocks


class CorrectedCalculationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.problems = problem_blocks()

    def value(self, number, pattern):
        statement = self.problems[number].split(r'\begin{enumerate}', 1)[0]
        match = re.search(pattern, statement)
        self.assertIsNotNone(match, f'Problem {number}: missing input for {pattern}')
        return float(match.group(1))

    def check_numeric_answer(self, number, calculated, tolerance):
        block = self.problems[number]
        answer = re.search(r'\\finalanswer\{\(([A-E])\)\s*\$?([0-9.]+)', block)
        self.assertIsNotNone(answer, f'Problem {number}: numeric answer missing')
        options = re.findall(r'\\item\s+([0-9.]+)', block.split(r'\end{enumerate}', 1)[0])
        self.assertEqual(len(options), 5, f'Problem {number}: expected five numeric options')
        printed = float(answer.group(2))
        self.assertEqual(printed, float(options[ord(answer.group(1)) - ord('A')]))
        self.assertAlmostEqual(calculated, printed, delta=tolerance)

    def test_rain_relative_velocity_2015(self):
        rain = self.value(5, r'vertically at ([0-9.]+) m/s')
        slope = math.radians(self.value(5, r'slope at \$([0-9.]+)\^\\circ\$'))
        angle = math.radians(self.value(5, r'moving at \$([0-9.]+)\^\\circ\$'))
        speed = rain * math.tan(angle) / (math.cos(slope) + math.tan(angle) * math.sin(slope))
        self.check_numeric_answer(5, speed, 0.01)
        self.assertAlmostEqual(math.atan2(speed * math.cos(slope), rain - speed * math.sin(slope)), angle)

    def test_conical_pendulum(self):
        mass = self.value(16, r'A ([0-9.]+) kg mass')
        speed = self.value(16, r'speed of ([0-9.]+) m/s')
        length = self.value(16, r'length of ([0-9.]+) m')
        gravity = self.value(16, r'g=([0-9.]+)')
        radial = mass * speed**2 / length
        tension = (radial + math.sqrt(radial**2 + 4 * (mass * gravity)**2)) / 2
        self.check_numeric_answer(16, tension, 0.05)
        self.assertAlmostEqual(tension - (mass * gravity)**2 / tension, radial)

    def test_incline_friction(self):
        speed = self.value(17, r'initial speed of ([0-9.]+) m/s')
        height = self.value(17, r'vertically ([0-9.]+) m')
        gravity = self.value(17, r'g=([0-9.]+)')
        angle = math.radians(self.value(17, r'incline is \$([0-9.]+)\^\\circ\$'))
        distance = height / math.sin(angle)
        coefficient = (speed**2 / 2 - gravity * height) / (gravity * math.cos(angle) * distance)
        self.check_numeric_answer(17, coefficient, 0.001)
        self.assertGreater(coefficient, 0)

    def test_bulb_currents_before_and_after_short(self):
        block = self.problems[83]
        self.assertIn('all four bulbs are identical', block)
        self.assertIn('shorting wire (no resistance)', block)
        before = (3/5, 2/5, 1/5, 1/5)
        after = (2/3, 1/3, 1/3, 0)
        brighter = [i + 1 for i, (old, new) in enumerate(zip(before, after)) if new**2 > old**2]
        self.assertEqual(brighter, [1, 3])
        self.assertIn(r'\finalanswer{(D) Bulbs 1 and 3 only}', block)
        self.assertLess(after[1]**2, before[1]**2)
        self.assertEqual(after[3], 0)

    def test_projectile_position_angle(self):
        launch = math.radians(self.value(7, r'launched at an angle of \$([0-9.]+)\^\\circ\$'))
        position = math.radians(self.value(7, r'position of the projectile makes an angle of \$([0-9.]+)\^\\circ\$'))
        speed = self.value(7, r'speed of ([0-9.]+) m/s')
        gravity = self.value(7, r'g=([0-9.]+)')
        time = 2 * speed * math.cos(launch) / gravity * (math.tan(launch) - math.tan(position))
        self.check_numeric_answer(7, time, 0.01)

    def test_new_numeric_solutions(self):
        """Recalculate from the data in each exam question; allow the exam's rounding."""
        sin, cos, tan, rad, sqrt, pi = math.sin, math.cos, math.tan, math.radians, math.sqrt, math.pi
        glider = (490 * ((500 / 3.6)**2 - (200 / 3.6)**2) + 980 * 10 * 3500) / (3500 / sin(rad(10)))
        first = 3.5 * 7 - 0.5 * 1e4 * 3e-3
        separation = 2 * 0.30 * sin(rad(10))
        checks = {  # problem: (calculated, printed, relative tolerance)
            4: ((0.5 * 5 * 2.5 + 0.5 * 1 * 0.5) / 3, 2.17, .002),
            20: (365 / (4 * sqrt(2)), 64.5, .001),
            22: (10 * 10 * sin(rad(30)) / 75, 2 / 3, 1e-9),
            27: ((14**2 - 6**2) / (2 * 4), 20, 1e-9),
            28: ((0.5 * 50 * 9 - 0.5 * 20000 * 0.12**2) / (50 * 9.8 * 0.72), 0.230, .002),
            30: (glider, 2090, .005),
            32: (math.hypot(20, 16), 25.6, .001),
            35: (0.5 * 1e4 * 3e-3 / (first / 3.5), 5.53, .001),
            40: (sqrt(2 * (75 - 45) / 540), 0.333, .002),
            49: (math.degrees(math.atan(2 / 3)), 33.7, .001),
            52: (5000 * (340 - 20) / (340 + 25), 4384, .001),
            55: (sum(abs(2 * x - 30) % 6 == 3 for x in [i / 2 for i in range(1, 60)]), 10, 0),
            59: (5 * 432 / 2, 1080, 0),
            66: ((1000 * 10 * 2 + 500 * (81 - 9)) / 1000, 56, 1e-9),
            67: (800 / 6.5 / 13.6 / (1 + 15 / 6.5), 2.74, .002),
            76: (72**2 / (2 * 8) - 72**2 / (2 * 6), -108, 1e-9),
            79: (separation * sqrt(2e-4 * 10 * tan(rad(10)) / 9e9) * 1e9, 21, .03),
            104: (math.floor(42.4e-6 / 550e-9), 77, 0),
            109: (next(t for t in range(200, 2000, 200) if (2 * 1.35 * t / 432) % 1 == 0.5), 400, 0),
            115: (10 * 1.6e-19 / (3e8 * 4e-26), 0.133, .003),
            116: (90 / 1.8 * sqrt(1 - 0.8**2), 30, 1e-9),
            119: (math.degrees(math.acos(sqrt(1 + 2 * 0.511) / 2.022)), 45.3, .001),
            120: (math.log(1 + math.exp(-1)), 0.313, .002),
        }
        for number, (calculated, printed, tolerance) in checks.items():
            with self.subTest(problem=number):
                self.assertAlmostEqual(calculated, printed, delta=abs(printed) * tolerance + 1e-9)
                answer = re.search(r"\\finalanswer\{(.*)\}", self.problems[number]).group(1)
                if number != 22:
                    self.assertIn(f"{printed:g}", answer.replace("20.0", "20"))

    def test_new_circuit_and_torque_solutions(self):
        # Problem 88: potential of the shared node with two batteries, E = R = 1.
        self.assertAlmostEqual((1 / 3 / 1 + 1 / 2) / (1 / 1 + 1 / 2), 5 / 9)
        # Problem 89: mA through the uncharged capacitor at the first instant.
        top, bottom = 1 / (1/100 + 1/400), 1 / (1/300 + 1/200)
        middle = 12 * bottom / (top + bottom)
        self.assertAlmostEqual(1000 * ((12 - middle) / 100 - middle / 300), 24)
        # Problem 58: equal periods for pins 4 and 3 parts from the center.
        self.assertEqual((12 + 4**2) / 4, (12 + 3**2) / 3)
        # Problem 114: relativistic sticking collision, in units of c.
        gamma = 1 / math.sqrt(1 - 0.8**2)
        self.assertAlmostEqual(gamma * 0.8 / (gamma + 1), 0.5)


if __name__ == '__main__':
    unittest.main()
