"""Sampling: reproducibility, burned ids, and the interval a size buys."""

from __future__ import annotations

import unittest

from aam import sampling


def corpus():
    rows = []
    for n in range(40):
        rows.append({"id": f"i{n:03d}", "text": f"t{n}", "class": "rare" if n < 10 else "common"})
    return rows


class DrawTest(unittest.TestCase):
    def test_same_seed_same_items(self):
        rows = corpus()
        first = sampling.draw(rows, {"rare": 4, "common": 6}, "class", seed=3)
        second = sampling.draw(list(reversed(rows)), {"rare": 4, "common": 6}, "class", seed=3)
        self.assertEqual([r["id"] for r in first], [r["id"] for r in second])

    def test_stratum_shortage_is_an_error(self):
        with self.assertRaises(ValueError):
            sampling.draw(corpus(), {"rare": 99}, "class", seed=3)

    def test_burned_ids_are_refused_not_replaced(self):
        rows = corpus()
        with self.assertRaises(ValueError):
            sampling.draw(rows, {"rare": 4}, "class", seed=3, exclude=[r["id"] for r in rows if r["class"] == "rare"])

    def test_a_row_without_a_stratum_is_an_error(self):
        """A missing stratum used to fall into a "" bucket nothing asks for and
        vanish from the draw without a word."""
        rows = corpus() + [{"id": "i999", "text": "t", "class": ""}]
        with self.assertRaises(ValueError):
            sampling.draw(rows, {"rare": 4, "common": 6}, "class", seed=3)
        rows[-1]["class"] = None
        with self.assertRaises(ValueError):
            sampling.draw(rows, {"rare": 4, "common": 6}, "class", seed=3)

    def test_plan_reports_a_width_not_a_point(self):
        plan = sampling.plan(60, 0.05)
        self.assertGreaterEqual(plan["items"], 200)
        self.assertGreater(plan["share_of_corpus"], 1.0)  # a 60-item corpus cannot buy it
        lo, hi = plan["interval_at_assumed_p"]
        self.assertLessEqual((hi - lo) / 2, 0.0501)

    def test_negative_share(self):
        rows = [{"label": "pos"}, {"label": "neg"}, {"label": "neg"}, {"label": "neg"}]
        self.assertAlmostEqual(sampling.negative_share(rows, "label", "pos"), 0.75)


if __name__ == "__main__":
    unittest.main()
