#!/usr/bin/env python3
"""The sample-size table chapter 9 quotes: half-width in, items out.

Wilson half-widths, not the normal approximation, because an agreement report lives
on the boundary. The normal approximation is printed beside it for contrast: it is
what produces "0.10 needs 62" in older notes, while the honest search returns 60.

    python3 scripts/sample-size-table.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from aam import metrics  # noqa: E402


def normal(approx_hw: float, p: float = 0.8, z: float = 1.96) -> int:
    return int(-(-z * z * p * (1 - p) / (approx_hw**2) // 1))


def main() -> int:
    print(f"{'half-width':>10}{'items (Wilson)':>16}{'items (normal)':>16}")
    for hw in (0.10, 0.08, 0.05, 0.03):
        print(f"{hw:>10.2f}{metrics.size_for_halfwidth(hw):>16}{normal(hw):>16}")
    print()
    print("p = 0.8; Wilson search starts at n=4 and stops at the first n that meets the width")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
