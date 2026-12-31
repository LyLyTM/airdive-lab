import unittest
from fractions import Fraction

from airdive_lab import (consistent_denominators, gains, lead_arithmetic,
                         per_task_decomposition, selection_space, wilson)


class TestAirDiveLab(unittest.TestCase):
    def test_gains_points(self):
        g = gains()
        self.assertEqual(g["selective_points"], Fraction(204, 10))
        self.assertEqual(g["all_points"], Fraction(136, 10))
        self.assertEqual(g["selective_vs_all_points"], Fraction(68, 10))

    def test_gains_relative(self):
        g = gains()
        self.assertEqual(g["selective_relative"], Fraction(204, 578))
        self.assertAlmostEqual(float(g["selective_relative"]), 0.353, places=3)

    def test_helped_mean_near_ceiling(self):
        d = per_task_decomposition()
        self.assertEqual(d["helped_mean_points"], Fraction(2754, 35))
        self.assertGreater(float(d["helped_mean_points"]), 78)

    def test_unhelped_implied_disruption(self):
        d = per_task_decomposition()
        self.assertEqual(d["unhelped_mean_points"], Fraction(-459, 50))
        self.assertEqual(d["unhelped_tasks"], 20)

    def test_decomposition_reconstructs(self):
        d = per_task_decomposition()
        total = 7 * d["helped_mean_points"] + 20 * d["unhelped_mean_points"]
        self.assertEqual(total, d["all_sum_points"])

    def test_margin_shift(self):
        la = lead_arithmetic()
        self.assertEqual(la["margin_shift_points"], Fraction(277, 10))
        self.assertAlmostEqual(float(la["margin_ratio"]), 2.179, places=3)

    def test_oft_under_pi_list(self):
        self.assertEqual(lead_arithmetic()["oft_under_pi_list"],
                         Fraction(270, 10))

    def test_swap_shift_fraction(self):
        la = lead_arithmetic()
        self.assertAlmostEqual(
            float(la["swap_shift_vs_margin_shift"]), 0.312, places=3)

    def test_selection_space(self):
        self.assertEqual(selection_space(), 888030)

    def test_denominators(self):
        cd = consistent_denominators()
        self.assertEqual(cd["any_n"], (147, (85, 115, 105)))
        self.assertEqual(cd["equal_per_task"], (486, 18, (281, 380, 347)))

    def test_wilson_contains_point(self):
        lo, hi = wilson(Fraction(578, 10), 540)
        self.assertLess(lo, 57.8)
        self.assertGreater(hi, 57.8)

    def test_wilson_narrows_with_n(self):
        w_small = wilson(Fraction(782, 10), 270)
        w_large = wilson(Fraction(782, 10), 2700)
        self.assertLess(w_large[1] - w_large[0], w_small[1] - w_small[0])


if __name__ == "__main__":
    unittest.main()
