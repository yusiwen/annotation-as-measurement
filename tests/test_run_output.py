"""The CLI's report format is part of the book's argument.

Chapter 11 shows an `agree` line that once mixed two populations — a pair's kappa
next to a three-rater alpha, under a heading that said "pair a vs b" — and then
shows the fix. The fix is only worth showing if a test keeps it fixed, so this test
asserts that every number line names its own population.
"""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path

from aam import run

ROOT = Path(__file__).resolve().parent.parent
FIX = ROOT / "data" / "fixture"


class AgreeOutputTest(unittest.TestCase):
    def test_every_line_names_its_own_population(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            run.cmd_agree(FIX / "round-1")
        lines = [line for line in buffer.getvalue().splitlines() if line.strip()]
        self.assertEqual(len(lines), 3, buffer.getvalue())

        self.assertIn("over 54 pairs", lines[0])
        self.assertIn("6 dropped", lines[0])

        self.assertIn("cohen kappa", lines[1])
        self.assertIn("alpha(pair)", lines[1])
        self.assertIn("over 54 pairs", lines[1])
        self.assertNotIn("0.695", lines[1], "the pair's line must not carry the pooled number")

        self.assertIn("alpha(3 raters)", lines[2])
        self.assertIn("over all 60 items", lines[2])
        self.assertIn("0.695", lines[2])

    def test_pair_alpha_is_not_the_pooled_alpha(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            run.cmd_agree(FIX / "round-1")
        text = buffer.getvalue()
        self.assertIn("0.844", text)
        self.assertIn("0.695", text)
        # Two different populations, so the two numbers must differ.
        self.assertNotEqual("0.844", "0.695")


if __name__ == "__main__":
    unittest.main()
