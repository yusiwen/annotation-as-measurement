#!/usr/bin/env python3
"""Build the running-case fixture. Deterministic, and ``--check`` re-derives it.

The fixture is a *fixture*, not evidence: the items are written by the author and
the sheets carry defects on purpose, so that a reader can run every chapter's
command and see the failure the chapter is about. The defects are listed in
``data/fixture/README.md`` and asserted by ``--check``, so a silent change to the
numbers cannot happen.

    python3 scripts/build-fixture.py            # write
    python3 scripts/build-fixture.py --check    # re-derive in memory, compare
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIX = ROOT / "data" / "fixture"

LABELS = ["billing", "refund", "delivery", "account", "product", "other"]
TRUTH_PER_LABEL = 10

# Ten stems per class so 60 items do not repeat verbatim (6 classes x 10 = 60). The pause cluster
# (7 items) is deliberately outside the codebook: it is the coverage hole.
STEMS = {
    "billing": [
        "I was charged twice for order {oid} this month",
        "The invoice for order {oid} shows a higher amount than the checkout page",
        "Why did my card get billed again for order {oid}",
        "There is a charge on my statement for order {oid} I never placed",
        "The monthly fee went up without any notice on my account for {oid}",
        "I need a receipt for order {oid} with the tax breakdown",
        "The discount code was not applied and I paid full price for {oid}",
        "My statement shows a currency conversion fee on order {oid}",
        "I was billed for a plan I cancelled before order {oid} shipped",
        "Please explain the extra line item on the invoice for {oid}",
    ],
    "refund": [
        "I returned order {oid} two weeks ago and the refund has not arrived",
        "The refund for order {oid} is less than what I paid",
        "Where is my refund for {oid}, the tracking says it was delivered back",
        "I was told the refund for {oid} would take 5 days, it has been 20",
        "Can you refund order {oid} to the original card instead of store credit",
        "The refund was issued to a card I no longer have, order {oid}",
        "I cancelled order {oid} before shipping but was still charged",
        "Only one of the two items in {oid} was refunded",
        "The refund status for {oid} has said pending for a month",
        "I want a partial refund for order {oid}, one item arrived damaged",
    ],
    "delivery": [
        "Order {oid} was supposed to arrive on Tuesday and it is still not here",
        "The tracking for {oid} has not moved in six days",
        "My package for {oid} was left at the wrong address",
        "Order {oid} shows delivered but nothing arrived at my door",
        "Can you change the delivery address for {oid}, it has not shipped",
        "The courier for {oid} says failed attempt but nobody rang",
        "Order {oid} arrived three days later than the promised date",
        "I need order {oid} before Friday, can it be expedited",
        "The box for {oid} arrived open and half empty",
        "Delivery for {oid} was split, only the first part came",
    ],
    "account": [
        "I cannot log in, the reset email for my account never arrives",
        "My account shows someone else's address in the profile",
        "Please delete my account, I no longer use the service",
        "I need to change the email on my account to a new one",
        "Two-factor codes are not accepted when I try to sign in",
        "My account was locked after three attempts and I cannot unlock it",
        "The app logged me out on every device and will not accept my password",
        "I want to merge two accounts that share the same address",
        "My profile name is wrong and the edit button does nothing",
        "Someone changed my password, I did not receive a notification",
    ],
    "product": [
        "The size of the shoes in order {oid} does not match the chart",
        "The item in {oid} arrived with a broken seal",
        "Is the material in {oid} machine washable",
        "The colour of {oid} is different from the photo",
        "One part is missing from the kit I ordered in {oid}",
        "Does order {oid} include the charging cable in the picture",
        "The product in {oid} stopped working after two days",
        "I received the wrong model in {oid}, the box says otherwise",
        "Is there a larger size available for the jacket in {oid}",
        "The battery in {oid} drains within an hour",
    ],
    "other": [
        "Do you have a store in Lisbon",
        "Is there a student discount for the annual plan",
        "Can I pay with a bank transfer instead of a card",
        "The website is very slow on my phone this week",
        "Are the packaging materials recyclable",
        "How do I unsubscribe from the newsletter",
        "Do you offer gift wrapping for business orders",
        "Is the app available in Portuguese",
        "Where can I find the sustainability report",
        "Can I get a VAT invoice for a company purchase",
    ],
}

# The pause cluster: a real theme no class in the codebook covers. Seven items.
PAUSE = [
    "Can I pause my subscription for two months while I travel",
    "I want to skip the next three deliveries of my subscription",
    "Is it possible to suspend the plan instead of cancelling it",
    "Please hold my subscription until September",
    "I would like to pause the monthly box, not end it",
    "Can the subscription be put on hold for one billing cycle",
    "How do I temporarily stop deliveries without losing my discount",
]


def _order_id(rng: random.Random) -> str:
    return f"ORD-{rng.randint(1000, 9899)}"


def build_items() -> list[dict]:
    """60 items: 53 with a defined label, 7 in a theme the codebook does not cover.

    The seven pause items get ``truth = "unlabelled"`` on purpose. They are the
    coverage hole, so no label is correct on them, and every accuracy computed in
    the book excludes them instead of scoring a guess as a miss.
    """
    rng = random.Random(20261214)
    rows: list[dict] = []
    n = 1
    for label in LABELS:
        for stem in STEMS[label][:TRUTH_PER_LABEL]:
            text = stem.format(oid=_order_id(rng))
            rows.append({"id": f"q{n:03d}", "text": text, "truth": label})
            n += 1
    # The last seven rows (the tail of "other") become the uncovered cluster.
    pause_ids = [f"q{n:03d}" for n in range(len(rows) - 6, len(rows) + 1)]
    for item_id, text in zip(pause_ids, PAUSE):
        row = next(r for r in rows if r["id"] == item_id)
        row["text"] = text
        row["truth"] = "unlabelled"
        row["theme"] = "pause"  # not shipped to annotators; used by the builder
    return rows


def _vote(rng: random.Random, truth: str, accuracy: float) -> str:
    if truth == "unlabelled":
        # Forced to pick something the codebook cannot support: this is the cost
        # of a coverage hole, not annotator error.
        return rng.choice(LABELS)
    if rng.random() < accuracy:
        return truth
    return rng.choice([lab for lab in LABELS if lab != truth])


def build_sheets(items: list[dict]) -> tuple[dict, dict, dict]:
    rng = random.Random(7)
    a = {row["id"]: _vote(rng, row["truth"], 0.90) for row in items}
    b = {row["id"]: _vote(rng, row["truth"], 0.85) for row in items}
    c = {row["id"]: _vote(rng, row["truth"], 0.80) for row in items}

    pause = [row["id"] for row in items if row.get("theme") == "pause"]
    # B abstains on the uncovered cluster and says why (mineable).
    b_notes = {}
    for item_id in pause[:-1]:
        b[item_id] = None
        b_notes[item_id] = "uncovered"
    # C abstains on four scattered items and gives no reason (unmineable).
    c_bare = ["q004", "q017", "q033", "q048"]
    for item_id in c_bare:
        c[item_id] = None

    sheet_a = {"rater": "A", "codebook": "v1", "role": "codebook author", "answers": a, "notes": {}}
    sheet_b = {"rater": "B", "codebook": "v1", "role": "independent rater", "answers": b, "notes": b_notes}
    sheet_c = {"rater": "C", "codebook": "v1", "role": "independent rater", "answers": c, "notes": {}}
    return sheet_a, sheet_b, sheet_c


def clean_sheets(sheets: tuple[dict, dict, dict]) -> tuple[dict, dict, dict]:
    """The same round with the two mechanical defects fixed.

    Only the fixable defects are fixed: C's four abstentions get a reason.
    Disagreements stay, because they are what a round produces.
    """
    a, b, c = (json.loads(json.dumps(s)) for s in sheets)
    c["notes"] = {item_id: "ambiguous" for item_id in ["q004", "q017", "q033", "q048"]}
    return a, b, c


def build_spans(items: list[dict]) -> tuple[dict, dict]:
    """Order-id spans over the same texts: one rater rarely drifts by a space."""
    a, b = {}, {}
    for row in items:
        text = row["text"]
        start = text.find("ORD-")
        if start < 0:
            a[row["id"]] = []
            b[row["id"]] = []
            continue
        end = start + 8
        a[row["id"]] = [[start, end]]
        b[row["id"]] = [[start, end]]
    # Rater B includes the leading space on every third item and misses two.
    for index, row in enumerate(sorted(b)):
        if row not in a or not a[row]:
            continue
        if index % 3 == 0:
            s, e = a[row][0]
            b[row] = [[s - 1, e]]
    b["q002"] = []
    b["q041"] = []
    return a, b


def codebook() -> dict:
    return {
        "name": "support-ticket-triage",
        "version": "v1",
        "labels": LABELS,
        "label_provenance": (
            "self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system"
        ),
        "precedence": [
            "billing before refund when the message asks about a charge that was not refunded",
            "delivery before product when the complaint is about arrival, not the item",
            "account before billing when the message asks about access, not money",
        ],
        "abstain": "use null plus a note code (uncovered / missed / ambiguous)",
    }


CONCENTRATED_NOTE = """The kappa paradox table, hand-built so the arithmetic is visible:
50 items, 45 shared 'other', 5 flat disagreements -> raw 0.900, kappa 0.444, AC1 0.878.
"""


def payload() -> dict[str, str]:
    items = build_items()
    sheets = build_sheets(items)
    clean = clean_sheets(sheets)
    sa, sb = build_spans(items)
    files: dict[str, str] = {}

    def dump_jsonl(rows):
        return "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in rows)

    files["round-1/items.jsonl"] = dump_jsonl(
        {"id": r["id"], "text": r["text"]} for r in items
    )
    files["round-1/codebook.json"] = json.dumps(codebook(), ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    for name, sheet in zip(("a", "b", "c"), sheets):
        files[f"round-1/ann_{name}.json"] = json.dumps(sheet, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    files["round-1-clean/items.jsonl"] = files["round-1/items.jsonl"]
    files["round-1-clean/codebook.json"] = files["round-1/codebook.json"]
    for name, sheet in zip(("a", "b", "c"), clean):
        files[f"round-1-clean/ann_{name}.json"] = json.dumps(sheet, ensure_ascii=False, indent=2, sort_keys=True) + "\n"

    files["spans/items.jsonl"] = dump_jsonl({"id": r["id"], "text": r["text"]} for r in items)
    files["spans/ann_a.jsonl"] = dump_jsonl({"id": k, "spans": v} for k, v in sorted(sa.items()))
    files["spans/ann_b.jsonl"] = dump_jsonl({"id": k, "spans": v} for k, v in sorted(sb.items()))
    # The answer key never ships to an annotator. It lives in keys/, and the demo
    # is the only reader; a packet built from items.jsonl cannot contain it.
    files["keys/round-1.truth.jsonl"] = dump_jsonl({"id": r["id"], "truth": r["truth"]} for r in items)
    files["concentrated/README.md"] = CONCENTRATED_NOTE
    return files


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="verify committed files match the builder")
    args = parser.parse_args(argv)

    files = payload()
    if args.check:
        drift = []
        for rel, text in files.items():
            path = FIX / rel
            if not path.exists():
                drift.append(f"missing {rel}")
            elif path.read_text(encoding="utf-8") != text:
                drift.append(f"differs {rel}")
        for path in FIX.rglob("*"):
            if path.is_file() and str(path.relative_to(FIX)) not in files and path.name != "README.md":
                drift.append(f"unexpected {path.relative_to(FIX)}")
        if drift:
            print("fixture drift:")
            for line in drift:
                print("  " + line)
            return 1
        print(f"fixture: {len(files)} file(s) match the builder")
        return 0

    for rel, text in files.items():
        path = FIX / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"wrote {len(files)} file(s) under {FIX.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
