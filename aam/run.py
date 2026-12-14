"""CLI: the four commands the chapters actually tell the reader to run.

    python3 -m aam.run demo
    python3 -m aam.run agree  data/fixture/round-1
    python3 -m aam.run triage data/fixture/round-1
    python3 -m aam.run spans  data/fixture/spans
    python3 -m aam.run accept data/fixture/round-1     # exits non-zero on failure

Each subcommand prints a table and returns an exit code, so the same command works
as a chapter illustration and as a CI step.
"""

from __future__ import annotations

import sys
from pathlib import Path


def _load_round(root: Path):
    from . import io

    items = io.load_items(root / "items.jsonl")
    sheets = {p.stem.replace("ann_", ""): io.load_sheet(p) for p in sorted(root.glob("ann_*.json"))}
    return items, sheets


def cmd_agree(root: Path) -> int:
    from . import metrics

    items, sheets = _load_round(root)
    ids = sorted(items)
    names = sorted(sheets)
    if len(names) < 2:
        print("need two sheets", file=sys.stderr)
        return 2
    left, right = sheets[names[0]]["answers"], sheets[names[1]]["answers"]
    raw, used, dropped = metrics.raw_agreement(left, right, ids)
    kappa, n = metrics.cohen_kappa(left, right, ids)
    ac1, _ = metrics.gwet_ac1(left, right, ids)
    alpha_pair = metrics.krippendorff_alpha([[left.get(i), right.get(i)] for i in ids])
    alpha_all = metrics.krippendorff_alpha([[s["answers"].get(i) for s in sheets.values()] for i in ids])
    lo, hi = metrics.wilson_ci(round(raw * used), used)
    print(f"pair {names[0]} vs {names[1]}: raw {raw:.3f} [{lo:.3f}, {hi:.3f}] over {used} pairs ({dropped} dropped)")
    print(f"cohen kappa {kappa:.3f}  gwet AC1 {ac1:.3f}  alpha(pair) {alpha_pair:.3f}  over {used} pairs")
    # The pooled line names its own population: one number per line, one
    # denominator per number. Mixing the pair's kappa with a three-rater alpha on
    # one line is how a reader copies 0.695 into a report about A and B.
    print(f"alpha({len(names)} raters) {alpha_all:.3f}  over all {len(ids)} items")
    return 0


def cmd_triage(root: Path) -> int:
    from . import triage

    items, sheets = _load_round(root)
    ids = sorted(items)
    left, right = sheets["a"]["answers"], sheets["b"]["answers"]
    split = triage.split(left, right, ids)
    print(json_counts(split["counts"]))
    for sheet_name, sheet in sheets.items():
        print(f"{sheet_name}: {triage.abstentions(sheet)}")
    candidates = triage.precedence_candidates(split["label_vs_label"])
    for row in candidates:
        print(f"  {row['pair']} x{row['count']}  e.g. {row['examples']}")
    return 0


def json_counts(counts: dict) -> str:
    return "  ".join(f"{k}={v}" for k, v in counts.items())


def cmd_spans(root: Path) -> int:
    import json

    from . import io, spans

    items = io.load_items(root / "items.jsonl")
    sheets = {p.stem.replace("ann_", ""): {r["id"]: r["spans"] for r in io.read_jsonl(p)} for p in sorted(root.glob("ann_*.jsonl"))}
    names = sorted(sheets)
    ids = sorted(items)
    for tol in (0, 1):
        report = spans.round_agreement(sheets[names[0]], sheets[names[1]], ids, tol=tol)
        # Both shares, always. Printing only the exact share makes the two
        # policies look identical (0.750 twice) and hides the number the tolerant
        # policy exists to produce.
        print(
            f"tol={tol}: exact {report['exact_share']:.3f}  agrees {report['agree_share']:.3f}  "
            f"{json.dumps(report['counts'], sort_keys=True)}"
        )
    return 0


def cmd_demo() -> int:
    from . import demo

    return demo.main([])


def cmd_accept(root: Path) -> int:
    from . import accept

    return accept.main([str(root)])


COMMANDS = {
    "demo": (cmd_demo, False),
    "agree": (cmd_agree, True),
    "triage": (cmd_triage, True),
    "spans": (cmd_spans, True),
    "accept": (cmd_accept, True),
}


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in COMMANDS:
        print(__doc__)
        return 2
    name, rest = argv[0], argv[1:]
    fn, wants_path = COMMANDS[name]
    if wants_path:
        if not rest:
            print(f"usage: python3 -m aam.run {name} <dir>", file=sys.stderr)
            return 2
        return fn(Path(rest[0]))
    return fn()


if __name__ == "__main__":
    raise SystemExit(main())
