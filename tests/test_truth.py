"""Aggregation and the alarms."""

from __future__ import annotations

import random
import unittest

from aam import truth


def synthetic(n=300, seed=11):
    labels = ["a", "b", "c", "d", "e"]
    rng = random.Random(seed)
    gold = {f"i{i:03d}": rng.choice(labels) for i in range(n)}
    accs = [0.90, 0.70, 0.55]
    sheets = []
    for index, acc in enumerate(accs):
        answers = {}
        for key, label in gold.items():
            if rng.random() < acc:
                answers[key] = label
            else:
                answers[key] = rng.choice([lab for lab in labels if lab != label])
        sheets.append({"rater": f"r{index}", "answers": answers})
    return labels, gold, sheets, accs


class DawidSkeneTest(unittest.TestCase):
    def test_recovers_the_ordering_of_rater_ability(self):
        labels, gold, sheets, accs = synthetic()
        result = truth.dawid_skene(sheets, labels, sorted(gold))
        estimated = result["accuracy"]
        self.assertGreater(estimated["r0"], estimated["r1"])
        self.assertGreater(estimated["r1"], estimated["r2"])
        for name, real in zip(("r0", "r1", "r2"), accs):
            self.assertAlmostEqual(estimated[name], real, delta=0.12)

    def test_majority_marks_ties_instead_of_breaking_them(self):
        sheets = [
            {"i1": "x", "i2": "y"},
            {"i1": "y", "i2": "y"},
            {"i1": "z", "i2": "y"},
        ]
        out = truth.majority(sheets, ["i1", "i2"])
        self.assertTrue(out["i1"]["tie"])
        self.assertIsNone(out["i1"]["label"])
        self.assertEqual(out["i2"]["label"], "y")


class AlarmTest(unittest.TestCase):
    def test_perfect_score_alarm(self):
        self.assertIsNotNone(truth.alarm_perfect(1.0))
        self.assertIsNone(truth.alarm_perfect(0.93))

    def test_independence_alarm(self):
        self.assertIsNotNone(truth.alarm_not_independent(0.95, 0.72))
        self.assertIsNone(truth.alarm_not_independent(0.70, 0.75))

    def test_pooled_mean_alarm(self):
        self.assertIsNotNone(truth.alarm_pooled_masks_strata(0.75, {"latin": 0.98, "cyrillic": 0.02}))
        self.assertIsNone(truth.alarm_pooled_masks_strata(0.9, {"latin": 0.92, "cyrillic": 0.88}))


if __name__ == "__main__":
    unittest.main()
