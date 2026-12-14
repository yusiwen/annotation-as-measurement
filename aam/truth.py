"""Aggregating labels into a reference, and the three alarms that precede it.

The module's stance, stated in code because chapter 13 argues it in prose: an
aggregate of human labels is a *decision*, not a truth. It is a weighted vote.
What makes it usable is knowing where it came from, so every function here takes
or returns a ``provenance`` string.

``dawid_skene`` is a small, honest EM: it estimates a per-rater error pattern and
an item posterior, and it is included because majority vote assumes every rater
is equally reliable — the assumption that fails first in a real round. It is not
a substitute for an external anchor.
"""

from __future__ import annotations

import math
from collections import Counter
from typing import Mapping, Sequence

Label = str | None
Sheet = Mapping[str, Label]


def _answers(sheet: Sheet | Mapping) -> Sheet:
    """Accept either a bare ``{id: label}`` map or a loaded sheet.

    The loose shape is what a reader types at a prompt; the loaded sheet is what
    ``aam.io`` returns. Handling both here keeps every caller from having to
    remember which one it holds.
    """
    if isinstance(sheet, Mapping) and "answers" in sheet:
        return dict(sheet["answers"])  # type: ignore[arg-type]
    return dict(sheet)  # type: ignore[arg-type]


def compare(pred: Mapping[str, Label], gold: Mapping[str, Label], ids: Sequence[str]) -> dict:
    """Accuracy of ``pred`` against ``gold``, plus the interval and per-class split."""
    from . import metrics

    hits = 0
    used = 0
    per_class: dict[str, list[int]] = {}
    for key in ids:
        g, p = gold.get(key), pred.get(key)
        if g is None or p is None:
            continue
        used += 1
        ok = int(g == p)
        hits += ok
        slot = per_class.setdefault(g, [0, 0])
        slot[0] += ok
        slot[1] += 1
    if used == 0:
        return {"n": 0, "accuracy": float("nan"), "per_class": {}}
    lo, hi = metrics.wilson_ci(hits, used)
    return {
        "n": used,
        "hits": hits,
        "accuracy": hits / used,
        "interval": (lo, hi),
        "per_class": {k: (v[0] / v[1], v[1]) for k, v in sorted(per_class.items())},
    }


def majority(sheets: Sequence[Sheet], ids: Sequence[str]) -> dict[str, dict]:
    """Majority vote with support counts. Ties are marked, never broken silently."""
    out: dict[str, dict] = {}
    for key in ids:
        votes = Counter(_answers(s).get(key) for s in sheets if _answers(s).get(key) is not None)
        if not votes:
            out[key] = {"label": None, "support": 0, "tie": False}
            continue
        top = votes.most_common()
        best = top[0][1]
        winners = [lab for lab, n in top if n == best]
        out[key] = {
            "label": winners[0] if len(winners) == 1 else None,
            "support": best,
            "tie": len(winners) > 1,
            "votes": dict(votes),
        }
    return out


def dawid_skene(
    sheets: Sequence[Sheet],
    labels: Sequence[str],
    ids: Sequence[str],
    iters: int = 60,
    strength: float = 0.05,
) -> dict:
    """EM for per-rater accuracy and per-item posterior.

    Returns ``{"accuracy": {rater: p}, "posterior": {id: {label: p}}, "prior": {...}}``.
    With three raters whose true accuracies are well separated this recovers the
    ordering reliably; with two raters it mostly re-derives their agreement, which
    is the honest limit worth stating in the chapter.

    ``strength`` is the smoothing prior per cell. It exists so a never-observed
    (vote, truth) pair does not become probability zero, and it is deliberately small.
    It is not free: on this fixture a prior of 1.0 shrinks every accuracy estimate by
    about a third (0.936 -> 0.627 for the strongest rater). That is a property of the
    estimator a report has to know about, not a bug, so ``aam.demo`` prints the 0.05,
    0.5 and 1.0 rows side by side and the shrinkage is a reading rather than a warning.
    """
    q = len(labels)
    if q < 2 or len(sheets) < 2:
        raise ValueError("need >=2 labels and >=2 raters")

    prior = {lab: 1.0 / q for lab in labels}
    # P(rater says v | truth l): diagonal advantage, off-diagonal flat.
    acc = [
        {(v, l): (0.75 if v == l else 0.25 / (q - 1)) for v in labels for l in labels}
        for _ in sheets
    ]

    posterior: dict[str, dict[str, float]] = {}
    for _ in range(iters):
        for key in ids:
            logs = {}
            for lab in labels:
                total = math.log(max(prior[lab], 1e-12))
                for r, sheet in enumerate(sheets):
                    vote = _answers(sheet).get(key)
                    if vote is None or vote not in labels:
                        continue
                    total += math.log(max(acc[r][(vote, lab)], 1e-12))
                logs[lab] = total
            top = max(logs.values())
            weights = {lab: math.exp(v - top) for lab, v in logs.items()}
            norm = sum(weights.values()) or 1.0
            posterior[key] = {lab: w / norm for lab, w in weights.items()}

        # M-step. ``counts[said][truth]`` and the normalisation runs over the
        # *said* axis for each truth label, because A_r[v][l] = P(vote=v | truth=l)
        # must sum to 1 over v. Normalising the other axis is the standard way to
        # get an EM that reports every rater as 99% accurate.
        for r, sheet in enumerate(sheets):
            counts = [[0.0] * q for _ in labels]
            for key in ids:
                vote = _answers(sheet).get(key)
                if vote is None or vote not in labels:
                    continue
                said = labels.index(vote)
                for j, lab in enumerate(labels):
                    counts[said][j] += posterior[key][lab]
            for j, truth_label in enumerate(labels):
                denom = sum(counts[said][j] for said in range(q)) + strength * q
                for said, said_label in enumerate(labels):
                    acc[r][(said_label, truth_label)] = (counts[said][j] + strength) / denom

        for j, lab in enumerate(labels):
            prior[lab] = max(1e-6, sum(posterior[k][lab] for k in ids) / max(len(ids), 1))

    accuracy = {}
    for r, sheet in enumerate(sheets):
        name = sheet.get("rater") if isinstance(sheet, Mapping) else None
        accuracy[name or f"r{r}"] = (
            sum(prior[lab] * acc[r][(lab, lab)] for lab in labels) / sum(prior.values())
        )
    return {"accuracy": accuracy, "posterior": posterior, "prior": prior}


# --- the three alarms ------------------------------------------------------


def alarm_perfect(accuracy: float) -> str | None:
    """Accuracy of exactly 1.000 is a provenance defect until proven otherwise."""
    if accuracy >= 0.9999:
        return (
            "accuracy is exactly 1.000: the gold set is almost certainly a copy of the "
            "judged system's output"
        )
    return None


def alarm_not_independent(single_vs_system: float, between_raters: float) -> str | None:
    """A lone annotator who agrees with the system more than two annotators agree
    with each other has not produced independent truth."""
    if single_vs_system > between_raters:
        return (
            f"one rater agrees with the system ({single_vs_system:.3f}) more than two raters "
            f"agree with each other ({between_raters:.3f}): the set is not independent"
        )
    return None


def alarm_pooled_masks_strata(pooled: float, strata: Mapping[str, float]) -> str | None:
    """A pooled number that averages a working stratum and a dead one."""
    if not strata:
        return None
    lo = min(strata.values())
    hi = max(strata.values())
    if hi - lo >= 0.3 and lo < 0.5 <= hi:
        return (
            f"pooled {pooled:.3f} averages strata from {lo:.3f} to {hi:.3f}; "
            "report the strata, not the mean"
        )
    return None
