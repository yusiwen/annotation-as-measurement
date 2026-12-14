"""The coefficients, checked against arithmetic done by hand."""

from __future__ import annotations

import math
import unittest

from aam import metrics


class AgreementTest(unittest.TestCase):
    def test_perfect_agreement_is_one(self):
        a = {f"i{n}": ("x" if n % 2 else "y") for n in range(20)}
        kappa, n = metrics.cohen_kappa(a, dict(a))
        self.assertAlmostEqual(kappa, 1.0)
        self.assertEqual(n, 20)

    def test_blanks_are_dropped_not_scored(self):
        # Five items, both raters answer the same three and skip the same two.
        # A naive scorer sees 5/5 and reports 1.000.
        a = {"i1": "x", "i2": "y", "i3": "x"}
        b = {"i1": "x", "i2": "y", "i3": "x"}
        raw, used, dropped = metrics.raw_agreement(a, b, ["i1", "i2", "i3", "i4", "i5"])
        self.assertAlmostEqual(raw, 1.0)
        self.assertEqual(used, 3)
        self.assertEqual(dropped, 2)

    def test_single_label_is_nan_not_one(self):
        a = {"i1": "x", "i2": "x"}
        kappa, _ = metrics.cohen_kappa(a, dict(a))
        self.assertTrue(math.isnan(kappa))

    def test_alpha_relates_to_scotts_pi_by_the_finite_sample_factor(self):
        # With two complete coders, Krippendorff's alpha is not exactly Scott's pi:
        #   1 - alpha = (1 - pi) * (N - 1) / N   with N = the number of values.
        # That factor is why the two coefficients differ in the third decimal on
        # real data, and why quoting "alpha" and "pi" interchangeably is wrong.
        a = {"i1": "x", "i2": "x", "i3": "y", "i4": "y", "i5": "x", "i6": "z", "i7": "z", "i8": "y"}
        b = {"i1": "x", "i2": "y", "i3": "y", "i4": "x", "i5": "x", "i6": "z", "i7": "y", "i8": "y"}
        units = [[a[k], b[k]] for k in a]
        alpha = metrics.krippendorff_alpha(units)

        n = len(a)
        po = sum(1 for k in a if a[k] == b[k]) / n
        counts: dict[str, int] = {}
        for k in a:
            for label in (a[k], b[k]):
                counts[label] = counts.get(label, 0) + 1
        pe = sum((c / (2 * n)) ** 2 for c in counts.values())
        pi = (po - pe) / (1 - pe)

        total = 2 * n
        self.assertAlmostEqual(1 - alpha, (1 - pi) * (total - 1) / total, places=12)

    def test_alpha_handles_missing_ratings(self):
        units = [["x", "y", None], ["x", "x", "x"], ["y", None, "y"], ["z"]]
        alpha = metrics.krippendorff_alpha(units)
        self.assertTrue(-1.0 <= alpha <= 1.0)
        # The single-rating unit carries no pairwise information.
        self.assertAlmostEqual(
            metrics.krippendorff_alpha(units[:3]),
            metrics.krippendorff_alpha(units),
            places=12,
        )

    def test_the_paradox(self):
        """Raw 0.900, kappa under 0.5, AC1 above 0.85 on the same table."""
        a = {f"p{n:02d}": ("other" if n < 45 else "billing") for n in range(50)}
        b = {f"p{n:02d}": ("other" if n < 45 else ("refund" if n % 2 else "delivery")) for n in range(50)}
        raw, _, _ = metrics.raw_agreement(a, b)
        kappa, _ = metrics.cohen_kappa(a, b)
        ac1, _ = metrics.gwet_ac1(a, b)
        self.assertAlmostEqual(raw, 0.9)
        self.assertLess(kappa, 0.5)
        self.assertGreater(ac1, 0.85)
        # The gap is the finding, and the test records its direction.
        self.assertGreater(ac1 - kappa, 0.4)

    def test_fleiss_perfect(self):
        sheets = [{"i1": "x", "i2": "y"}] * 3
        kappa, used = metrics.fleiss_kappa(sheets, ["i1", "i2"])
        self.assertAlmostEqual(kappa, 1.0)
        self.assertEqual(used, 2)


class IntervalTest(unittest.TestCase):
    def test_wilson_matches_the_table_in_the_book(self):
        lo, hi = metrics.wilson_ci(80, 100)
        self.assertAlmostEqual(lo, 0.711, places=3)
        self.assertAlmostEqual(hi, 0.867, places=3)

    def test_wilson_is_not_symmetric_at_the_edges(self):
        lo, hi = metrics.wilson_ci(100, 100)
        self.assertAlmostEqual(lo, 0.963, places=3)
        self.assertAlmostEqual(hi, 1.0, places=12)
        # The normal approximation would report lo = hi = 1.000 here, which is how
        # "100% accurate" claims get made about 30-item sets.
        self.assertLess(lo, 1.0)

    def test_sample_size_for_a_half_width(self):
        self.assertLessEqual(metrics.size_for_halfwidth(0.05), 260)
        self.assertGreaterEqual(metrics.size_for_halfwidth(0.05), 230)
        self.assertGreater(
            metrics.size_for_halfwidth(0.05), metrics.size_for_halfwidth(0.10)
        )


if __name__ == "__main__":
    unittest.main()
