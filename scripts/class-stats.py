#!/usr/bin/env python3
"""Per-class report: kappa, pairs, distinct items, judgement instances.

Chapter 14 needs this table because the acceptance gate's pass line prints no
numbers, and because two of those columns are routinely confused:

* ``pairs`` is the number of items both raters of the pair answered. It is the same
  for every class, so reading it as "items of this class" is the standard misread.
* ``items`` counts distinct items carrying the class across all sheets; ``judgements``
  counts rating instances. Three raters on one item is 1 item and 3 judgements, and
  the support check counts items.

    python3 scripts/class-stats.py [round-dir]
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from aam import io, metrics  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    root = Path(argv[0]) if argv else ROOT / "data" / "fixture" / "round-1"
    labels = json.loads((root / "codebook.json").read_text(encoding="utf-8"))["labels"]
    sheets = {p.stem.replace("ann_", ""): io.load_sheet(p) for p in sorted(root.glob("ann_*.json"))}
    names = sorted(sheets)
    left, right = sheets[names[0]]["answers"], sheets[names[1]]["answers"]

    items: dict[str, set[str]] = defaultdict(set)
    judgements: dict[str, int] = defaultdict(int)
    for sheet in sheets.values():
        for item_id, value in sheet["answers"].items():
            if value is not None:
                items[value].add(item_id)
                judgements[value] += 1

    print(f"{'class':<10}{'kappa':>8}{'pairs':>7}{'items':>7}{'judgements':>12}")
    for label, (kappa, n) in metrics.per_class_kappa(left, right, labels).items():
        print(f"{label:<10}{kappa:>8.3f}{n:>7}{len(items[label]):>7}{judgements[label]:>12}")
    print()
    print(f"pair {names[0]} vs {names[1]}; sheets {names}")
    print("pairs is the same for every class (items both raters answered); items <= judgements")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
