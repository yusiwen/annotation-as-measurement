"""Triaging a disagreement — the part that actually improves a codebook.

Chapter 12's claim, made executable: a low coefficient is a diagnosis with three
possible causes, and only one of them is "the annotators read the same words
differently". Splitting the rows before reading them is the difference between a
round that ends in a rewrite and a round that ends in a meeting.
"""

from __future__ import annotations

from collections import Counter, defaultdict
from typing import Iterable, Mapping, Sequence

# The three buckets of an abstention, as codes the annotator picks at click time.
# A bare null with no code cannot be counted afterwards; see ``uncoded``.
NOTE_CODES = {
    "uncovered": "no class in the codebook fits this item",
    "missed": "a class exists but I could not find it in the list",
    "ambiguous": "the item genuinely supports two or more classes",
}


def split(
    left: Mapping[str, str | None],
    right: Mapping[str, str | None],
    ids: Sequence[str],
) -> dict:
    """Decompose a round into five buckets before computing anything.

    ``blank`` is separated from ``label_vs_label`` because the two defects have
    different fixes: a blank means the codebook has no member for the item (or
    the annotator did not scan the list), while a label conflict means two
    members both claim it and no precedence rule exists.

    ``both_blank`` is the trap: it looks like agreement and scores as agreement.
    """
    out = {
        "agreed": [],
        "label_vs_label": [],
        "blank_left": [],
        "blank_right": [],
        "both_blank": [],
    }
    for key in ids:
        x, y = left.get(key), right.get(key)
        if x is None and y is None:
            out["both_blank"].append(key)
        elif x is None:
            out["blank_left"].append(key)
        elif y is None:
            out["blank_right"].append(key)
        elif x == y:
            out["agreed"].append(key)
        else:
            out["label_vs_label"].append((key, x, y))

    usable = len(out["agreed"]) + len(out["label_vs_label"])
    out["counts"] = {k: len(v) for k, v in out.items() if isinstance(v, list)}
    out["usable"] = usable
    out["blank_rate"] = (
        1 - usable / len(ids) if ids else float("nan")
    )
    return out


def abstentions(sheet: Mapping, notes: Mapping[str, str] | None = None) -> dict:
    """Abstentions by code, with the uncoded ones named.

    An abstention without a reason is data you cannot mine: the coverage queue
    then has to be rebuilt by reading every skipped item by hand.
    """
    notes = dict(notes or sheet.get("notes", {}))
    by_code: Counter = Counter()
    uncoded: list[str] = []
    for key, value in sheet["answers"].items():
        if value is not None:
            continue
        code = notes.get(key)
        if code in NOTE_CODES:
            by_code[code] += 1
        else:
            uncoded.append(key)
    return {
        "by_code": dict(by_code),
        "uncoded": uncoded,
        "total": sum(by_code.values()) + len(uncoded),
    }


def precedence_candidates(pairs: Iterable[tuple[str, str, str]], limit: int | None = None) -> list[dict]:
    """Which label pairs to write a precedence rule for, most frequent first.

    The output is the deliverable of a round: not a score, but a ranked list of
    sentences the codebook is missing ("when both X and Y fit, X wins").

    ``limit`` defaults to ``None`` — every pair is reported. An earlier version
    defaulted to 5 and silently dropped the tail, which is the defect this book
    spends a chapter on: a report that truncates without saying so is worse than a
    long one.
    """
    counter: Counter = Counter()
    examples: dict[tuple[str, str], list[str]] = defaultdict(list)
    for key, x, y in pairs:
        pair = tuple(sorted((x, y)))  # type: ignore[assignment]
        counter[pair] += 1
        if len(examples[pair]) < 3:
            examples[pair].append(key)
    rows = [
        {"pair": list(pair), "count": n, "examples": examples[pair]}
        for pair, n in counter.most_common()
    ]
    return rows if limit is None else rows[:limit]


def coverage_holes(uncovered_ids: Iterable[str], texts: Mapping[str, str], limit: int = 10) -> dict:
    """The queue of items no class answered, and its size relative to the round.

    These are the candidates for a new class. They are not errors and must not be
    sent back as "please try again".
    """
    ids = sorted(uncovered_ids)
    return {
        "count": len(ids),
        "sample": [{"id": i, "text": texts.get(i, "")} for i in ids[:limit]],
    }
