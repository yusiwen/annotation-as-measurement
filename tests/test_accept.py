"""The acceptance gate, tested in both directions.

A check that cannot fail is decoration. These tests pin the failure on the
defective fixture and the pass on the fixed one, so a refactor that turns the gate
into a rubber stamp fails here first.
"""

from __future__ import annotations

import unittest
from pathlib import Path

from aam import accept, demo, triage

ROOT = Path(__file__).resolve().parent.parent
FIX = ROOT / "data" / "fixture"


class AcceptTest(unittest.TestCase):
    def test_defective_round_fails_on_the_unexplained_blanks(self):
        rows = accept.run(FIX / "round-1")
        failed = [r["check"] for r in rows if not r["ok"]]
        self.assertEqual(failed, ["no unexplained blanks"])

    def test_fixed_round_passes(self):
        rows = accept.run(FIX / "round-1-clean")
        self.assertEqual([r["check"] for r in rows if not r["ok"]], [])

    def test_every_check_states_what_it_proves(self):
        for row in accept.run(FIX / "round-1-clean"):
            self.assertTrue(row["proves"].strip(), row["check"])


class TriageTest(unittest.TestCase):
    def test_both_blank_is_its_own_bucket(self):
        split = triage.split({"i1": None, "i2": "x"}, {"i1": None, "i2": "y"}, ["i1", "i2"])
        self.assertEqual(split["counts"]["both_blank"], 1)
        self.assertEqual(split["counts"]["label_vs_label"], 1)
        self.assertEqual(split["usable"], 1)

    def test_uncoded_abstention_is_counted(self):
        sheet = {"answers": {"i1": None, "i2": None}, "notes": {"i1": "uncovered"}}
        report = triage.abstentions(sheet)
        self.assertEqual(report["total"], 2)
        self.assertEqual(report["uncoded"], ["i2"])

    def test_precedence_candidates_are_ranked(self):
        pairs = [("i1", "a", "b"), ("i2", "b", "a"), ("i3", "c", "d")]
        rows = triage.precedence_candidates(pairs)
        self.assertEqual(rows[0]["pair"], ["a", "b"])
        self.assertEqual(rows[0]["count"], 2)


class DemoTest(unittest.TestCase):
    def test_demo_runs_and_agrees_with_the_gate(self):
        report = demo.build()
        self.assertEqual(report["round"]["items"], 60)
        self.assertGreater(report["agreement"]["cohen_kappa"], 0.667)
        self.assertEqual(
            report["acceptance"]["round_1_failures"], ["no unexplained blanks"]
        )
        self.assertEqual(report["acceptance"]["clean_failures"], [])


if __name__ == "__main__":
    unittest.main()
