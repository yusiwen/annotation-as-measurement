"""The acceptance gate, tested in both directions.

A check that cannot fail is decoration. These tests pin the failure on the
defective fixture and the pass on the fixed one, so a refactor that turns the gate
into a rubber stamp fails here first.
"""

from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from aam import accept, demo, triage

ROOT = Path(__file__).resolve().parent.parent
FIX = ROOT / "data" / "fixture"


def _copy_clean(tmp: Path) -> Path:
    target = tmp / "round"
    shutil.copytree(FIX / "round-1-clean", target)
    return target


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

    def test_a_moved_codebook_version_is_refused(self):
        """The check must fail when the sheets were collected against an older
        codebook. Comparing the sheets only with each other passes this case,
        which is how a round survives a codebook edit nobody relabelled."""
        with tempfile.TemporaryDirectory() as tmp:
            root = _copy_clean(Path(tmp))
            path = root / "codebook.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["version"] = "v9"
            path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True), encoding="utf-8")
            failed = [r["check"] for r in accept.run(root) if not r["ok"]]
            self.assertEqual(failed, ["codebook version pinned"])

    def test_a_declared_class_with_no_items_is_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = _copy_clean(Path(tmp))
            path = root / "codebook.json"
            data = json.loads(path.read_text(encoding="utf-8"))
            data["labels"] = list(data["labels"]) + ["pause"]
            path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True), encoding="utf-8")
            failed = [r["check"] for r in accept.run(root) if not r["ok"]]
            # A class nobody used also makes its own one-vs-rest kappa
            # unreportable, so both checks fire; the point is that support fails.
            self.assertIn("every class has support", failed)

    def test_a_class_supported_by_one_item_three_times_is_refused(self):
        """Support counts distinct items, not judgement instances.

        Three raters on one item give three judgements and one item of support.
        Counting judgements lets a class that occurs exactly once pass, which is
        the failure this check exists to catch.
        """
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "r"
            root.mkdir()
            items = [{"id": f"i{n:02d}", "text": f"t{n}"} for n in range(6)]
            (root / "items.jsonl").write_text(
                "".join(json.dumps(row) + "\n" for row in items), encoding="utf-8"
            )
            answers = {row["id"]: ("rare" if row["id"] == "i00" else "common") for row in items}
            for rater in ("A", "B", "C"):
                (root / f"ann_{rater}.json").write_text(
                    json.dumps({"rater": rater, "codebook": "v1", "answers": answers, "notes": {}}),
                    encoding="utf-8",
                )
            (root / "codebook.json").write_text(
                json.dumps({"version": "v1", "labels": ["common", "rare"], "label_provenance": "synthetic"}),
                encoding="utf-8",
            )
            rows = accept.run(root)
            support = next(r for r in rows if r["check"] == "every class has support")
            self.assertFalse(support["ok"])
            self.assertIn("rare", support["detail"])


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
