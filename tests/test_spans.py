"""Span comparison: the boundary rule is a codebook decision, so it is testable."""

from __future__ import annotations

import unittest

from aam import spans


class SpanTest(unittest.TestCase):
    def test_iou(self):
        self.assertAlmostEqual(spans.iou((0, 10), (5, 10)), 0.5)
        self.assertAlmostEqual(spans.iou((0, 10), (0, 10)), 1.0)
        self.assertAlmostEqual(spans.iou((0, 5), (5, 10)), 0.0)

    def test_both_empty_is_agreement(self):
        self.assertEqual(spans.compare_item([], []), "exact")

    def test_one_sided_empty_is_not(self):
        self.assertEqual(spans.compare_item([[0, 3]], []), "none")

    def test_boundary_tolerance_is_a_policy_not_a_default(self):
        self.assertEqual(spans.compare_item([[4, 12]], [[3, 12]], tol=0), "overlap")
        self.assertEqual(spans.compare_item([[4, 12]], [[3, 12]], tol=1), "near")

    def test_extra_span_counts_against_the_item(self):
        self.assertEqual(spans.compare_item([[0, 3]], [[0, 3], [8, 10]]), "overlap")

    def test_round_report_separates_exact_from_near(self):
        left = {"i1": [[0, 5]], "i2": [[2, 6]], "i3": []}
        right = {"i1": [[0, 5]], "i2": [[1, 6]], "i3": []}
        strict = spans.round_agreement(left, right, ["i1", "i2", "i3"], tol=0)
        loose = spans.round_agreement(left, right, ["i1", "i2", "i3"], tol=1)
        self.assertAlmostEqual(strict["exact_share"], 2 / 3)
        self.assertAlmostEqual(loose["agree_share"], 1.0)
        self.assertAlmostEqual(loose["exact_share"], 2 / 3)


if __name__ == "__main__":
    unittest.main()
