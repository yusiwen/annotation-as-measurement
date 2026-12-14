"""Agreement coefficients, implemented the long way so the book can show them.

Every number the book quotes is produced here, and each function is written to
be readable next to its formula rather than to be fast. The three that matter:

* ``cohen_kappa``        — two raters, chance corrected, per-rater marginals
* ``krippendorff_alpha`` — any number of raters, missing data allowed
* ``gwet_ac1``           — the fix for the case where kappa collapses

The rest are the helpers a report needs: raw agreement, per-class agreement,
a confidence interval, and the sample size that interval implies.
"""

from __future__ import annotations

import math
from collections import Counter
from typing import Iterable, Mapping, Sequence

Label = str | None


def _pairs(
    a: Mapping[str, Label], b: Mapping[str, Label], ids: Iterable[str] | None = None
) -> list[tuple[str, str, str]]:
    """Triples ``(id, a, b)`` where *both* sides answered.

    A blank on either side is dropped, not counted as agreement. Dropping is
    itself an assumption (it flatters the pair), so every public function that
    drops returns how many it dropped.
    """
    keys = list(a) if ids is None else list(ids)
    out: list[tuple[str, str, str]] = []
    for key in keys:
        x, y = a.get(key), b.get(key)
        if x is None or y is None:
            continue
        out.append((key, x, y))
    return out


def raw_agreement(
    a: Mapping[str, Label], b: Mapping[str, Label], ids: Iterable[str] | None = None
) -> tuple[float, int, int]:
    """``(proportion agreeing, pairs used, pairs dropped)``."""
    triples = _pairs(a, b, ids)
    total = len(list(a)) if ids is None else len(list(ids))
    used = len(triples)
    if used == 0:
        return float("nan"), 0, total
    agree = sum(1 for _, x, y in triples if x == y)
    return agree / used, used, total - used


def cohen_kappa(
    a: Mapping[str, Label], b: Mapping[str, Label], ids: Iterable[str] | None = None
) -> tuple[float, int]:
    """Cohen's kappa on the ids both sides answered.

    Returns ``(kappa, n)``. ``nan`` when chance agreement is 1.0 — a single
    label used by both raters everywhere, which is not agreement but a codebook
    with no decision in it.
    """
    triples = _pairs(a, b, ids)
    n = len(triples)
    if n == 0:
        return float("nan"), 0
    po = sum(1 for _, x, y in triples if x == y) / n
    ca = Counter(x for _, x, _ in triples)
    cb = Counter(y for _, _, y in triples)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in set(ca) | set(cb))
    if pe >= 1.0:
        return float("nan"), n
    return (po - pe) / (1.0 - pe), n


def fleiss_kappa(sheets: Sequence[Mapping[str, Label]], ids: Sequence[str]) -> tuple[float, int]:
    """Fleiss' kappa for a fixed number of raters with complete data.

    Incomplete items are dropped (and counted), because Fleiss' formula assumes
    every item got the same number of ratings. If that drop is large the honest
    move is Krippendorff's alpha, which was built for missing data.
    """
    m = len(sheets)
    if m < 2:
        return float("nan"), 0
    used = 0
    counts: list[Counter] = []
    for key in ids:
        row = [s.get(key) for s in sheets]
        if any(v is None for v in row):
            continue
        counts.append(Counter(row))  # type: ignore[arg-type]
        used += 1
    if used == 0:
        return float("nan"), 0
    p_items = []
    for c in counts:
        p_items.append((sum(v * v for v in c.values()) - m) / (m * (m - 1)))
    p_bar = sum(p_items) / used
    totals = Counter()
    for c in counts:
        totals.update(c)
    n_ratings = used * m
    p_e = sum((v / n_ratings) ** 2 for v in totals.values())
    if p_e >= 1.0:
        return float("nan"), used
    return (p_bar - p_e) / (1.0 - p_e), used


def krippendorff_alpha(units: Sequence[Sequence[Label]], level: str = "nominal") -> float:
    """Krippendorff's alpha (nominal) via the coincidence matrix.

    ``units`` is per item, the values each rater gave; ``None`` entries are
    missing ratings and are simply absent. Items with fewer than two ratings
    carry no information about agreement and drop out of the coincidence matrix,
    while still contributing to the expected disagreement through their raters'
    marginals — which is exactly the property kappa lacks.

    Only the nominal metric is implemented. Ordinal and interval alphas differ
    in ``delta`` alone, and this book never needs them.
    """
    if level != "nominal":
        raise ValueError("only level='nominal' is implemented")
    clean = [[v for v in unit if v is not None] for unit in units]
    clean = [u for u in clean if len(u) >= 2]
    if not clean:
        return float("nan")

    coincidence: Counter = Counter()
    total = 0.0
    for unit in clean:
        m = len(unit)
        total += m  # each unit contributes sum over pairs of 1/(m-1) == m
        for i, x in enumerate(unit):
            for j, y in enumerate(unit):
                if i == j:
                    continue
                coincidence[(x, y)] += 1.0 / (m - 1)

    observed = sum(v for (x, y), v in coincidence.items() if x != y)
    marginals: Counter = Counter()
    for (x, y), v in coincidence.items():
        marginals[x] += v
        marginals[y] += v
    # Each pair is counted from both ends above, so halve to get row sums.
    marginals = Counter({k: v / 2.0 for k, v in marginals.items()})
    n = sum(marginals.values())
    if n < 2:
        return float("nan")
    do = observed / total
    de = (n * n - sum(v * v for v in marginals.values())) / (n * (n - 1))
    if de <= 0:
        return float("nan")
    return 1.0 - do / de


def gwet_ac1(
    a: Mapping[str, Label], b: Mapping[str, Label], ids: Iterable[str] | None = None
) -> tuple[float, int]:
    """Gwet's AC1 for two raters, nominal.

    Included because chapter 11 needs the case where raw agreement is 0.90,
    Cohen's kappa is 0.44 and AC1 is 0.88 on the same table. kappa's chance
    correction assumes raters draw labels independently from a shared
    distribution; when one label dominates, that assumption is what breaks, not
    the raters.
    """
    triples = _pairs(a, b, ids)
    n = len(triples)
    if n == 0:
        return float("nan"), 0
    po = sum(1 for _, x, y in triples if x == y) / n
    ca = Counter(x for _, x, _ in triples)
    cb = Counter(y for _, _, y in triples)
    labels = set(ca) | set(cb)
    q = len(labels)
    if q < 2:
        return float("nan"), n
    pe = sum(((ca[c] + cb[c]) / (2 * n)) * (1 - (ca[c] + cb[c]) / (2 * n)) for c in labels) / (q - 1)
    if pe >= 1.0:
        return float("nan"), n
    return (po - pe) / (1.0 - pe), n


def per_class_kappa(
    a: Mapping[str, Label], b: Mapping[str, Label], labels: Sequence[str]
) -> dict[str, tuple[float, int]]:
    """One-vs-rest kappa per label.

    The pooled number hides the class that scores zero, and the class that scores
    zero is the finding. Report both.
    """
    out: dict[str, tuple[float, int]] = {}
    for label in labels:
        aa = {k: ("yes" if v == label else "no") for k, v in a.items() if v is not None}
        bb = {k: ("yes" if v == label else "no") for k, v in b.items() if v is not None}
        out[label] = cohen_kappa(aa, bb)
    return out


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Wilson score interval for a proportion.

    Used for agreement and for accuracy. The normal approximation is unusable
    near 1.0, which is exactly where annotation reports live.
    """
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return centre - half, centre + half


def size_for_halfwidth(half_width: float, p: float = 0.8, z: float = 1.96) -> int:
    """Smallest n whose Wilson interval half-width is at or below ``half_width``.

    The answer to "how many items do we double-code": at p=0.8 a half-width of 0.10
    needs 60 items and 0.05 needs 245 (the normal approximation says 62 and 246;
    ``scripts/sample-size-table.py`` prints both columns side by side). Nothing about
    the classifier changes those numbers; only the precision you are willing to
    report does.
    """
    if not 0 < half_width < 1:
        raise ValueError("half_width must be in (0,1)")
    n = 4
    while n < 100_000:
        lo, hi = wilson_ci(round(p * n), n, z)
        if (hi - lo) / 2 <= half_width:
            return n
        n += 1
    raise ValueError("no n found")
