"""The acceptance gate: the book's checklist, as code that exits non-zero.

Chapter 14's claim is that a delivery is a set of checks that can fail, plus a
sentence per check saying what it proves. This module is that claim in its
weakest useful form — every check is a few lines, and the value is in the
refusal, not the report.

Run it against a round directory::

    python3 -m aam.accept data/fixture/round-1
"""

from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

from . import io, metrics, triage

MIN_RATERS = 2
KAPPA_FLOOR = 0.667  # Krippendorff's "tentative conclusions" floor; the book argues for it
PER_CLASS_FLOOR = 0.40
MIN_PER_CLASS = 3


def _sheets(root: Path) -> list[dict]:
    return [io.load_sheet(p) for p in sorted(root.glob("ann_*.json"))]


def run(root: str | Path, kappa_floor: float = KAPPA_FLOOR) -> list[dict]:
    root = Path(root)
    rows: list[dict] = []

    def add(name: str, ok: bool, detail: str, proves: str) -> None:
        rows.append({"check": name, "ok": bool(ok), "detail": detail, "proves": proves})

    items = io.load_items(root / "items.jsonl")
    sheets = _sheets(root)
    codebook_path = root / "codebook.json"
    codebook = json.loads(codebook_path.read_text(encoding="utf-8")) if codebook_path.exists() else {}
    labels = list(codebook.get("labels", []))

    add(
        "two raters",
        len(sheets) >= MIN_RATERS,
        f"{len(sheets)} sheet(s): {[s['rater'] for s in sheets]}",
        "agreement can be computed at all",
    )

    problems = []
    for sheet in sheets:
        problems.extend(io.check_against_packet(sheet, items))
    add(
        "sheets match packet",
        not problems,
        "; ".join(problems) or "every id answered, no stale ids",
        "the sheets are about the same items",
    )

    if len(sheets) >= 2:
        left, right = sheets[0], sheets[1]
        split = triage.split(left["answers"], right["answers"], list(items))
        # A null *with* a code is a decision; a null without one is a hole. Only
        # the second kind fails, and the count of the first kind is reported.
        unexplained = []
        abstained = 0
        for sheet in sheets:
            report = triage.abstentions(sheet)
            abstained += report["total"]
            unexplained.extend(report["uncoded"])
        add(
            "no unexplained blanks",
            not unexplained,
            f"{abstained} abstention(s), {len(unexplained)} without a reason, e.g. {unexplained[:3]}",
            "the coefficient is computed on items somebody actually judged",
        )

        kappa, n = metrics.cohen_kappa(left["answers"], right["answers"], list(items))
        raw, used, dropped = metrics.raw_agreement(left["answers"], right["answers"], list(items))
        add(
            "agreement above floor",
            kappa >= kappa_floor,
            f"raw {raw:.3f} over {used} pair(s) ({dropped} dropped), kappa {kappa:.3f} vs floor {kappa_floor}",
            "the codebook is executable by two people",
        )

        if labels:
            per_class = metrics.per_class_kappa(left["answers"], right["answers"], labels)
            weak = {k: round(v[0], 3) for k, v in per_class.items() if v[1] and (v[0] != v[0] or v[0] < PER_CLASS_FLOOR)}
            add(
                "per-class reported",
                not weak,
                f"weak or unreportable: {weak}" if weak else "all classes at or above floor",
                "no single class is being carried by the pooled number",
            )

            support = Counter()
            for sheet in sheets:
                support.update(v for v in sheet["answers"].values() if v is not None)
            thin = {lab: support.get(lab, 0) for lab in labels if support.get(lab, 0) < MIN_PER_CLASS}
            add(
                "every class has support",
                not thin,
                f"thin: {thin}" if thin else f"min {MIN_PER_CLASS} judgement(s) per class",
                "each class's number is a measurement, not a single judgement",
            )

    provenance = codebook.get("label_provenance", "")
    add(
        "gold provenance named",
        bool(provenance),
        provenance or "codebook.json has no label_provenance field",
        "the reader knows what the numbers measure (alias resolution is not alignment)",
    )

    versions = {s.get("codebook", "unknown") for s in sheets}
    add(
        "codebook version pinned",
        len(versions) == 1 and "unknown" not in versions,
        f"versions seen: {sorted(versions)}",
        "the sheet and the definitions belong to each other",
    )
    return rows


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print("usage: python3 -m aam.accept <round-dir>", file=sys.stderr)
        return 2
    rows = run(argv[0])
    width = max(len(r["check"]) for r in rows)
    failed = 0
    for row in rows:
        mark = "ok  " if row["ok"] else "FAIL"
        print(f"[{mark}] {row['check']:<{width}}  {row['detail']}")
        if not row["ok"]:
            failed += 1
    print()
    print(f"{len(rows) - failed}/{len(rows)} checks passed")
    for row in rows:
        print(f"  - {row['check']}: proves {row['proves']}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
