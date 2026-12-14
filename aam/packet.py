"""The packet: what the annotator actually receives.

Two jobs, and they are the same job from two sides. ``build`` strips everything
that would let the page answer its own question; ``audit`` fails the build when
something crept back in. The audit checks *key shapes*, not substrings, because
a legal entity can be named "Score Priority Prime" and a substring search would
refuse to ship a correct packet.
"""

from __future__ import annotations

import re
from typing import Iterable, Mapping, Sequence

DEFAULT_KEEP = ("id", "text")

# Key-shaped leaks. Matched against normalised keys, never against values.
BLOCKED_KEYS = (
    "label",
    "labels",
    "gold",
    "truth",
    "score",
    "confidence",
    "pred",
    "prediction",
    "bucket",
    "rater",
    "annotator",
    "cluster",
    "similar",
    "similarity",
    "correct",
    "answer",
)

_KEYISH = re.compile(
    r'"(?:' + "|".join(BLOCKED_KEYS) + r')(?:_[a-z0-9]+)?"\s*:',
    re.IGNORECASE,
)


def build(
    rows: Iterable[Mapping],
    keep: Sequence[str] = DEFAULT_KEEP,
    evidence: Sequence[str] = (),
) -> list[dict]:
    """Keep only the allowed keys, in a fixed order.

    Missing allowed keys are an error: an item without ``text`` is an item the
    annotator cannot decide, and it should fail here rather than in the export.

    ``evidence`` names the fields the codebook says are needed to decide one item.
    When given, every item is checked *before* the strip, so a packet without its
    evidence fails at build time instead of arriving at a page where nothing
    settles the question. Passing evidence is the caller's job precisely because
    stripping first would hide the very fields the check needs.
    """
    rows = list(rows)
    if evidence:
        problems = decidability(rows, evidence)
        if problems:
            raise ValueError(
                f"{len(problems)} item(s) missing evidence {list(evidence)}: {problems[:3]}"
            )
    packet: list[dict] = []
    for row in rows:
        missing = [k for k in keep if k not in row]
        if missing:
            raise ValueError(f"item {row.get('id', '?')}: missing {missing}")
        packet.append({k: row[k] for k in keep})
    return packet


def audit(rows: Sequence[Mapping], keep: Sequence[str] = DEFAULT_KEEP) -> list[str]:
    """Problems that make the packet a leak or an unanswerable page."""
    problems: list[str] = []
    ids: set[str] = set()
    for row in rows:
        item_id = str(row.get("id", ""))
        if not item_id:
            problems.append("item without id")
        elif item_id in ids:
            problems.append(f"duplicate id {item_id}")
        ids.add(item_id)
        extra = sorted(set(row) - set(keep))
        if extra:
            problems.append(f"item {item_id}: extra key(s) {extra}")
        for key in row:
            if _is_keyish(str(key)):
                problems.append(f"item {item_id}: key {key!r} looks like an answer")
    return problems


def _is_keyish(key: str) -> bool:
    k = key.lower()
    return any(k == b or k.startswith(b + "_") for b in BLOCKED_KEYS)


def canary(rows: Sequence[Mapping] = ({"id": "x", "text": "t"},)) -> list[str]:
    """Negative test for ``audit``: a checker that cannot fail proves nothing.

    Injects a label into a copy of the packet and returns the problems it should
    have found. ``scripts/gate.py`` runs this, so a later refactor that breaks the
    leak probe fails the build instead of shipping a suggestive page.
    """
    injected = [dict(row) for row in rows]
    if not injected:
        injected = [{"id": "x", "text": "t"}]
    injected[0] = dict(injected[0], label="payment", score=0.9)
    return audit(injected)


def decidability(rows: Sequence[Mapping], evidence: Sequence[str]) -> list[str]:
    """Items whose packet cannot settle the question.

    ``evidence`` names the fields the codebook says are needed to decide one
    item. Any item missing one of them is a builder defect: the page offers
    nothing that would settle it, so the label collected on it measures the
    annotator's tolerance for guessing.
    """
    problems: list[str] = []
    for row in rows:
        missing = [k for k in evidence if not str(row.get(k, "")).strip()]
        if missing:
            problems.append(f"item {row.get('id', '?')}: no evidence field(s) {missing}")
    return problems
