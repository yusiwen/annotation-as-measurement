"""Span agreement: when the label is a position, not a category.

Chapter 6 makes one point with this module: the unit of annotation is a decision,
and a span task hides two of them — where the boundary is, and whether a
near-miss counts as the same answer. Both have to be written into the codebook,
because "annotators disagree about offsets" is usually a codebook that never
said whether punctuation belongs inside the span.
"""

from __future__ import annotations

from typing import Iterable, Mapping, Sequence

Span = tuple[int, int]
SpanMap = Mapping[str, Sequence[Sequence[int]]]


def clean(spans: Iterable[Sequence[int]]) -> list[Span]:
    out: list[Span] = []
    for s in spans:
        start, end = int(s[0]), int(s[1])
        if start < 0 or end < start:
            raise ValueError(f"bad span {s!r}")
        if end > start:
            out.append((start, end))
    return sorted(out)


def iou(a: Span, b: Span) -> float:
    inter = max(0, min(a[1], b[1]) - max(a[0], b[0]))
    union = max(a[1], b[1]) - min(a[0], b[0])
    return inter / union if union else 0.0


def near(a: Span, b: Span, tol: int) -> bool:
    """Both boundaries within ``tol`` characters.

    ``tol=0`` is exact match. Anything above zero is a policy decision that
    belongs in the codebook, with the number written down.
    """
    return abs(a[0] - b[0]) <= tol and abs(a[1] - b[1]) <= tol


def compare_item(
    left: Sequence[Sequence[int]], right: Sequence[Sequence[int]], tol: int = 0
) -> str:
    """``exact`` | ``near`` | ``overlap`` | ``none`` for one item.

    Greedy best-match, one-to-one. Ties go to the earliest span, so the result
    is deterministic and two runs never disagree with each other.
    """
    a, b = clean(left), clean(right)
    if not a and not b:
        return "exact"  # both said "nothing here", which is an answer
    if bool(a) != bool(b):
        return "none"
    if a == b:
        return "exact"
    pool = list(b)
    worst = "exact"
    for span in a:
        if not pool:
            return "none"
        best = max(pool, key=lambda s: (iou(span, s), -s[0]))
        if near(span, best, tol) and span != best:
            worst = _worse(worst, "near")
        elif iou(span, best) >= 0.5:
            worst = _worse(worst, "overlap")
        else:
            worst = "none"
        pool.remove(best)
    if pool:
        worst = _worse(worst, "overlap")
    return worst


_ORDER = {"exact": 0, "near": 1, "overlap": 2, "none": 3}


def _worse(x: str, y: str) -> str:
    return x if _ORDER[x] >= _ORDER[y] else y


def round_agreement(
    left: SpanMap, right: SpanMap, ids: Sequence[str], tol: int = 0
) -> dict:
    counts = {"exact": 0, "near": 0, "overlap": 0, "none": 0}
    bad: list[tuple[str, str]] = []
    skipped = 0
    for key in ids:
        if key not in left or key not in right:
            skipped += 1
            continue
        verdict = compare_item(left[key], right[key], tol)
        counts[verdict] += 1
        if verdict != "exact":
            bad.append((key, verdict))
    used = sum(counts.values())
    exact_share = counts["exact"] / used if used else float("nan")
    agree_share = (counts["exact"] + counts["near"]) / used if used else float("nan")
    return {
        "counts": counts,
        "used": used,
        "skipped": skipped,
        "exact_share": exact_share,
        # What the codebook's tolerance buys: at tol=0 this equals exact_share,
        # and the gap between the two is the number a boundary rule is worth.
        "agree_share": agree_share,
        "disagreements": bad,
    }
