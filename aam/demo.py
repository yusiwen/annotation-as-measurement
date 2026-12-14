"""One command that runs every computation the book quotes.

    python3 -m aam.demo            # print the report
    python3 -m aam.demo --out runs/demo

The report is written to ``runs/`` as a record, not as a build output: prose in
the book cites a number by pointing at this file, and ``scripts/verify.sh``
re-runs the demo into ``tmp/`` so the committed record never drifts silently.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from . import accept, io, metrics, packet, sampling, spans, triage, truth

ROOT = Path(__file__).resolve().parent.parent
FIX = ROOT / "data" / "fixture"


def _paradox_table() -> dict:
    """50 items, 45 shared 'other', 5 flat disagreements: raw 0.900."""
    a, b = {}, {}
    for i in range(50):
        key = f"p{i:02d}"
        a[key] = "other" if i < 45 else "billing"
        b[key] = "other" if i < 45 else ("refund" if i % 2 else "delivery")
    return {"a": a, "b": b}


def build() -> dict:
    items = io.load_items(FIX / "round-1" / "items.jsonl")
    ids = sorted(items)
    sheets = {p.stem.replace("ann_", ""): io.load_sheet(p) for p in sorted((FIX / "round-1").glob("ann_*.json"))}
    truth_rows = io.read_jsonl(FIX / "keys" / "round-1.truth.jsonl")
    gold = {r["id"]: r["truth"] for r in truth_rows}
    labelled = [i for i in ids if gold.get(i) != "unlabelled"]

    left, right = sheets["a"]["answers"], sheets["b"]["answers"]
    raw, used, dropped = metrics.raw_agreement(left, right, ids)
    kappa, _ = metrics.cohen_kappa(left, right, ids)
    ac1, _ = metrics.gwet_ac1(left, right, ids)
    units = [[s["answers"].get(i) for s in sheets.values()] for i in ids]
    alpha = metrics.krippendorff_alpha(units)
    alpha_pair = metrics.krippendorff_alpha([[left.get(i), right.get(i)] for i in ids])
    lo, hi = metrics.wilson_ci(round(raw * used), used)
    per_class = metrics.per_class_kappa(left, right, list(Counter(gold[i] for i in labelled).keys()))

    split = triage.split(left, right, ids)
    abst = {name: triage.abstentions(sheet) for name, sheet in sheets.items()}
    holes = [i for i in ids if gold.get(i) == "unlabelled"]

    paradox = _paradox_table()
    p_raw, _, _ = metrics.raw_agreement(paradox["a"], paradox["b"])
    p_kappa, _ = metrics.cohen_kappa(paradox["a"], paradox["b"])
    p_ac1, _ = metrics.gwet_ac1(paradox["a"], paradox["b"])

    span_items = io.load_items(FIX / "spans" / "items.jsonl")
    span_a = {r["id"]: r["spans"] for r in io.read_jsonl(FIX / "spans" / "ann_a.jsonl")}
    span_b = {r["id"]: r["spans"] for r in io.read_jsonl(FIX / "spans" / "ann_b.jsonl")}
    span_strict = spans.round_agreement(span_a, span_b, sorted(span_items), tol=0)
    span_tol = spans.round_agreement(span_a, span_b, sorted(span_items), tol=1)

    maj = truth.majority([s["answers"] for s in sheets.values()], labelled)
    maj_pred = {k: v["label"] for k, v in maj.items() if v["label"]}
    ds = truth.dawid_skene([s["answers"] for s in sheets.values()], list(Counter(gold[i] for i in labelled)), labelled)
    ds_pred = {k: max(p, key=p.get) for k, p in ds["posterior"].items() if k in labelled}
    ties = sum(1 for v in maj.values() if v.get("tie"))

    by_rater = {}
    for name, sheet in sheets.items():
        cmp = truth.compare(sheet["answers"], {i: gold[i] for i in labelled}, labelled)
        by_rater[name] = cmp

    acc_majority = truth.compare(maj_pred, {i: gold[i] for i in labelled}, labelled)
    acc_ds = truth.compare(ds_pred, {i: gold[i] for i in labelled}, labelled)

    # The prior is not free, and the item set is not neutral. Both are printed
    # because a reader who only sees the strength=0.05 row will believe the
    # per-rater numbers are properties of the raters.
    labels = list(Counter(gold[i] for i in labelled))
    smoothing = []
    for strength in (0.05, 0.5, 1.0):
        fitted = truth.dawid_skene([s["answers"] for s in sheets.values()], labels, labelled, strength=strength)
        smoothing.append({
            "strength": strength,
            "raters": {k: round(v, 3) for k, v in fitted["accuracy"].items()},
        })
    over_all = truth.dawid_skene([s["answers"] for s in sheets.values()], labels, ids)

    plan = sampling.plan(len(ids), 0.05)
    negatives = sampling.negative_share(
        [{"label": gold[i]} for i in labelled], "label", "billing"
    )

    acc_round = accept.run(FIX / "round-1")
    acc_clean = accept.run(FIX / "round-1-clean")

    return {
        "round": {
            "items": len(ids),
            "labels": len(per_class),
            "sheets": {name: {"rater": s["rater"], "codebook": s["codebook"], "role": s.get("role", "")} for name, s in sheets.items()},
            "coverage_hole_items": len(holes),
        },
        "agreement": {
            "pair": "A vs B",
            "raw": raw,
            "raw_interval": (lo, hi),
            "pairs_used": used,
            "pairs_dropped": dropped,
            "cohen_kappa": kappa,
            "gwet_ac1": ac1,
            "krippendorff_alpha_3raters": alpha,
            "krippendorff_alpha_pair": alpha_pair,
            "per_class": {k: {"kappa": v[0], "n": v[1]} for k, v in per_class.items()},
        },
        "blanks": {
            "counts": split["counts"],
            "blank_rate": split["blank_rate"],
            "abstentions": abst,
        },
        "triage": {
            "label_vs_label": [
                {"id": k, "a": x, "b": y} for k, x, y in split["label_vs_label"]
            ],
            "precedence_candidates": triage.precedence_candidates(split["label_vs_label"]),
        },
        "paradox": {
            "n": 50,
            "raw": p_raw,
            "cohen_kappa": p_kappa,
            "gwet_ac1": p_ac1,
        },
        "spans": {
            "strict": span_strict,
            "tol1": span_tol,
        },
        "aggregate": {
            "rater_accuracy": {k: v["accuracy"] for k, v in by_rater.items()},
            "majority_accuracy": acc_majority["accuracy"],
            "dawid_skene_accuracy": acc_ds["accuracy"],
            "dawid_skene_rater_accuracy": ds["accuracy"],
            "dawid_skene_raters_over_all_60": {k: round(v, 3) for k, v in over_all["accuracy"].items()},
            "smoothing": smoothing,
            "majority_ties": ties,
            # Both alarms are computed on purpose. On this fixture the majority
            # vote reproduces the answer key exactly, because the fixture fixes each
            # item's truth from a template *first* and then draws the three sheets
            # from it at 0.90/0.85/0.80 — so a perfect score is the fixture's
            # construction, not the raters' achievement, and it is exactly the shape
            # the alarm exists to flag.
            "alarms": [
                a
                for a in (
                    truth.alarm_perfect(acc_majority["accuracy"]),
                    truth.alarm_perfect(acc_ds["accuracy"]),
                )
                if a
            ],
        },
        "plan": plan,
        "negative_share": negatives,
        "acceptance": {
            "round_1": acc_round,
            "round_1_clean": acc_clean,
            "round_1_failures": [r["check"] for r in acc_round if not r["ok"]],
            "clean_failures": [r["check"] for r in acc_clean if not r["ok"]],
        },
    }


def render(report: dict) -> str:
    a, b, c = report["agreement"], report["blanks"], report["triage"]
    lines = [
        "== the round ==",
        f"  items {report['round']['items']}  labels {report['round']['labels']}  "
        f"coverage-hole items {report['round']['coverage_hole_items']}",
        "",
        "== agreement, A vs B ==",
        f"  raw {a['raw']:.3f}  [{a['raw_interval'][0]:.3f}, {a['raw_interval'][1]:.3f}]  "
        f"pairs {a['pairs_used']} (dropped {a['pairs_dropped']})",
        f"  cohen kappa {a['cohen_kappa']:.3f}   gwet AC1 {a['gwet_ac1']:.3f}   "
        f"alpha (A,B) {a['krippendorff_alpha_pair']:.3f}   alpha (3 raters) {a['krippendorff_alpha_3raters']:.3f}",
        "  per class: "
        + "  ".join(f"{k} {v['kappa']:.3f}" for k, v in a["per_class"].items()),
        "",
        "== blanks ==",
        f"  {b['counts']}",
        "  abstentions: "
        + "; ".join(
            f"{name} {v['by_code']} uncoded {len(v['uncoded'])}" for name, v in b["abstentions"].items()
        ),
        "",
        "== disagreement triage ==",
        f"  label-vs-label {len(c['label_vs_label'])}  "
        f"precedence candidates {len(c['precedence_candidates'])}",
        "  top pairs: "
        + "  ".join(f"{p['pair']}x{p['count']}" for p in c["precedence_candidates"][:3]),
        "",
        "== the kappa paradox, hand-built ==",
        f"  n 50  raw {report['paradox']['raw']:.3f}  kappa {report['paradox']['cohen_kappa']:.3f}  "
        f"AC1 {report['paradox']['gwet_ac1']:.3f}",
        "",
        "== spans (order id) ==",
        f"  strict exact {report['spans']['strict']['exact_share']:.3f}  "
        f"{report['spans']['strict']['counts']}",
        f"  tol=1 exact {report['spans']['tol1']['exact_share']:.3f}  "
        f"agrees {report['spans']['tol1']['agree_share']:.3f}  "
        f"{report['spans']['tol1']['counts']}",
        "",
        "== aggregating ==",
        f"  raters { {k: round(v, 3) for k, v in report['aggregate']['rater_accuracy'].items()} }",
        f"  majority {report['aggregate']['majority_accuracy']:.3f}  "
        f"ties {report['aggregate']['majority_ties']}  "
        f"dawid-skene {report['aggregate']['dawid_skene_accuracy']:.3f}",
        f"  DS-estimated rater accuracy "
        f"{ {k: round(v, 3) for k, v in report['aggregate']['dawid_skene_rater_accuracy'].items()} }",
        "  smoothing (the prior is not free): "
        + "  ".join(
            f"{row['strength']:.2f} -> " + " ".join(f"{k} {v:.3f}" for k, v in row["raters"].items())
            for row in report["aggregate"]["smoothing"]
        ),
        "  over all 60 items (holes included) "
        f"{report['aggregate']['dawid_skene_raters_over_all_60']}"
        "  -- the order flips: DS is fitting the seven items nobody could code",
        "  alarms: "
        + ("; ".join(report["aggregate"]["alarms"]) if report["aggregate"]["alarms"] else "none"),
        "",
        "== how many to double-code ==",
        f"  {report['plan']['items']} items for a +/-0.05 interval "
        f"({report['plan']['share_of_corpus']:.2%} of this corpus)",
        "",
        "== acceptance ==",
        f"  round-1 fails: {report['acceptance']['round_1_failures']}",
        f"  round-1-clean fails: {report['acceptance']['clean_failures']}",
    ]
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=None, help="directory for report.json / report.md")
    parser.add_argument("--quiet", action="store_true")
    args = parser.parse_args(argv)

    report = build()
    text = render(report)
    if not args.quiet:
        print(text)

    if args.out:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "report.json").write_text(json.dumps(report, indent=2, sort_keys=True, default=str) + "\n", encoding="utf-8")
        (out / "report.md").write_text("# aam demo report\n\n```\n" + text + "\n```\n", encoding="utf-8")
        if not args.quiet:
            print(f"\nwrote {out}/report.json and report.md")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
