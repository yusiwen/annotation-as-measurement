"""Drawing the sample: strata, quotas, burned ids, and "how many items".

Three failures this module exists to prevent, all of them invisible in a report:

* a draw whose class shares follow the source instead of the decision, so the
  rare class that the model gets wrong never gets checked;
* a redraw over the same corpus after the codebook changed, which re-issues
  items both raters have already seen (``overlap``);
* a sample size chosen by feel and then reported to two decimal places
  (``plan`` returns the interval you will actually get).
"""

from __future__ import annotations

import random
from collections import Counter, defaultdict
from typing import Iterable, Mapping, Sequence

from . import metrics


def strata(rows: Iterable[Mapping], key: str) -> Counter:
    return Counter(str(r.get(key, "")) for r in rows)


def draw(
    rows: Sequence[Mapping],
    quotas: Mapping[str, int],
    key: str,
    seed: int,
    exclude: Iterable[str] = (),
    id_key: str = "id",
) -> list[Mapping]:
    """Deterministic stratified draw.

    Sorted by id before sampling, so the same seed over the same corpus yields
    the same items in the same order regardless of file order or platform. A
    draw you cannot re-issue is a draw nobody can audit.

    ``exclude`` is the burned set — ids already labelled in an earlier round.
    Overlap is asserted, not filtered: silently replacing a burned id with a
    fresh one changes the strata you reported.
    """
    burned = set(exclude)
    by_stratum: dict[str, list[Mapping]] = defaultdict(list)
    missing: list[str] = []
    for row in sorted(rows, key=lambda r: str(r[id_key])):
        value = row.get(key) if key in row else None
        if value is None or str(value).strip() == "":
            # A row with no stratum would land in a bucket nothing asks for and be
            # dropped without a word. That is the silent shortfall this module exists
            # to prevent, so it is an error.
            missing.append(str(row.get(id_key, "?")))
            continue
        by_stratum[str(value)].append(row)
    if missing:
        raise ValueError(f"{len(missing)} row(s) missing stratum {key!r}, e.g. {missing[:3]}")

    out: list[Mapping] = []
    for name, quota in quotas.items():
        pool = by_stratum.get(name, [])
        if len(pool) < quota:
            raise ValueError(f"stratum {name!r}: asked {quota}, pool has {len(pool)}")
        rng = random.Random(f"{seed}:{name}")
        picked = rng.sample(pool, quota)
        clash = sorted({str(r[id_key]) for r in picked} & burned)
        if clash:
            raise ValueError(f"stratum {name!r}: {len(clash)} burned id(s) re-issued, e.g. {clash[:3]}")
        out.extend(picked)
    return sorted(out, key=lambda r: str(r[id_key]))


def plan(n_items: int, half_width: float, assumed: float = 0.8) -> dict:
    """What to say when someone asks "how many should we double-code?".

    Returns the double-coded subset size and the share of the corpus it is, plus
    the interval that size buys — the honest answer is a width, never a point.
    """
    needed = metrics.size_for_halfwidth(half_width, assumed)
    lo, hi = metrics.wilson_ci(round(assumed * needed), needed)
    return {
        "items": needed,
        "share_of_corpus": needed / n_items if n_items else float("nan"),
        "interval_at_assumed_p": (lo, hi),
        "half_width": (hi - lo) / 2,
    }


def negative_share(rows: Iterable[Mapping], key: str, positive: str) -> float:
    """Share of items that are *not* the positive class.

    A set with no negatives cannot show a false positive. Chapter 9 uses this to
    refuse a packet where every item is a hit.
    """
    rows = list(rows)
    if not rows:
        return float("nan")
    return sum(1 for r in rows if r.get(key) != positive) / len(rows)
