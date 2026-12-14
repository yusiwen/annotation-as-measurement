<!-- status: draft -->

# Chapter 12 — Triaging Disagreement

> **Thesis**: A low score is a diagnosis: too many abstentions means check coverage, many label conflicts means write precedence. Only the third bucket is an ambiguous definition.
>
> **Deliverable**: a triage sheet routing seventeen anomalous rows to six outlets, the three reason codes and the repair each implies, an audit of the codes themselves (how many of ten abstentions survive it), a way to order coverage holes into a class candidate, a rule for counting conflicts by label pair rather than by item, and a disposition list for old labels once the codebook moves.

## What this chapter is about

Chapter 3 spread the round on the table: sixty items, three sheets, thirteen rows where the pair disagreed. This chapter does not re-sort those thirteen. It answers the next question — given that something is wrong, what do you touch first?

"A low score" is a famously useless phrase. The same 0.870 can come from at least four different diseases: no class fits the item at all; a class fits and the annotator did not find it; two classes fit and nobody wrote down which wins; the criterion is right but two people both skipped that row. The prescriptions are four different objects — a new class, a different list order on the page, one precedence sentence, a different person. Applying the wrong one raises no error; it lowers next round's number uninformatively.

One structural fact first, or the arithmetic will not add up. Chapter 3's five-bucket table is computed **per pair**: it walks sheets a and b only. The third sheet's four blanks are not in that table at all — on q004, q017, q033 and q048 both a and b answered, and answered the same class, so a×b records agreement, while c skipped them. No cell in the report has room for that, because the report is about the pair. So this chapter handles thirteen plus four — seventeen rows — and the last four surface only when abstentions are counted per person.

Route the seventeen rows and you get this chapter's sheet:

| Outlet | Rows | Which | What changes |
|---|---|---|---|
| Add a class | 7 | q054–q059, q060 | the class list |
| Second hole candidate | 1 | q050 | add a class, or log it as a rejection |
| Rewrite a criterion | 4 | q018, q028, q040, q048 | the criterion column of the precedence table |
| Change the page | 2 | q004, q033 | list order and grouping |
| Add a field | 1 | q017 | the packet (chapter 7) |
| Talk to a person | 2 | q036, q037 | not the codebook |

Seventeen rows, six outlets. Read the round as one number and all six collapse into "be more careful" — right for two rows, wrong for the other fifteen.

## Three ratios before you turn any page

Diagnosis starts with arithmetic, not items, because the ratios decide which column to open. All three need their denominators:

- share of abstentions carrying a code: 6/10 = 0.60;
- abstention rate: 6/60 = 0.100 (`blank_rate` in `triage.split`);
- label conflicts as a share of usable pairs: 7/54 = 0.130, where 54 = 47 + 7.

The first decides whether the round can be diagnosed at all. 0.60 means four of ten abstentions arrived without a reason, and those four point at no column: each could be a coverage hole (like b's six) or a skipped row (like c's four). So before any attribution, the only move is to reread those four items, ask why the answer was withheld, and write a code. The cost is four items.

The other two decide which page you open. Here 0.130 and 0.100 sit in the same decade, so neither outranks the other; what settles the order is a third judgement — whether the two columns are the same disease. This round they are. The seven coverage holes produced six blanks plus one forced label: q060, where A says product, B says billing and C says delivery, three people in three directions. It never became a blank, so it stayed in the denominator. Seven of the thirteen anomalous rows come from one missing class. So coverage first, conflicts second, definitions last — not because definitions matter least, but because they cost most: rewriting a criterion touches historical labels, adding a class touches only the class list.

## Three codes, three different repairs

Mechanism first. An abstention is not a missing answer; it is a decision — "I will not judge this one". A decision needs a reason, and the reason has to come from a closed set, or it cannot be counted. In `aam/triage.py` the set has three members:

```python
NOTE_CODES = {
    "uncovered": "no class in the codebook fits this item",
    "missed": "a class exists but I could not find it in the list",
    "ambiguous": "the item genuinely supports two or more classes",
}
```

Each code implies a different repair, in a different place:

| Code | Use it when | Repair | Afterwards |
|---|---|---|---|
| uncovered | six classes tried, none holds, not even the catch-all | the class list, or one class's criterion | the row has an answer |
| missed | the class is on the list and I did not find it | the page: order, grouping, items per screen | same class, no search |
| ambiguous | two classes hold and I can state two opposing criteria | one precedence sentence; a field when the fields cannot separate them | judgeable, or on the pending list |

The third row has two endings: a sentence (precedence) and a data field. q017 needs a cancellation timestamp and a charge timestamp, and v1's packet carries an id and a body (chapter 7). Merged, the codebook acquires "use business judgement", which carries no information at the moment of the click.

The `missed` row is the one writers turn into training. It is not: if the class is on the list and the annotator did not find it, the object to change is the page — six classes in one column, three below the fold, nobody clicks below the fold. No `missed` was recorded this round, which does not mean there were none; the next section finds two.

The three codes also fix what this chapter must report: of ten abstentions, how many uncovered, how many missed, how many ambiguous. The answer is 6, 0, 4 — and both the 0 and the 4 are wrong, because four had no code.

## A bare null is not a blank cell, it is missing data

```bash
env -u PYTHONPATH python3 -m aam.run triage data/fixture/round-1
```

```text
agreed=47  label_vs_label=7  blank_left=0  blank_right=6  both_blank=0
a: {'by_code': {}, 'uncoded': [], 'total': 0}
b: {'by_code': {'uncovered': 6}, 'uncoded': [], 'total': 6}
c: {'by_code': {}, 'uncoded': ['q004', 'q017', 'q033', 'q048'], 'total': 4}
  ['account', 'other'] x1  e.g. ['q018']
  ['billing', 'delivery'] x1  e.g. ['q028']
  ['account', 'product'] x1  e.g. ['q036']
  ['account', 'refund'] x1  e.g. ['q037']
  ['account', 'delivery'] x1  e.g. ['q040']
  ['billing', 'other'] x1  e.g. ['q050']
  ['billing', 'product'] x1  e.g. ['q060']
```

The first line is chapter 3's table, the last seven are label pairs; the middle three are this chapter's door: abstentions counted per sheet.

Sheet b: six, all carrying `uncovered`. Sheet c: four, `by_code` empty, the ids sitting in `uncoded`. `abstentions` keeps the two apart, and not out of tidiness — coded blanks go straight into a queue, uncoded ones have to be reread one at a time.

A bare null costs in three layers, each more expensive than the last.

**The denominator.** You do not know what those four are, so the abstention rate can only be reported as 6/60, and that 0.100 holds only under the assumption that the other four are not abstentions.

**The direction.** Attribution has to name an outlet, and a bare null fits all four. b's six are a coverage hole; c's four cross two columns when read. Two diseases in one file, indistinguishable.

**Reproducibility.** A coded abstention lets the next person rebuild the queue from the file; an uncoded one needs whoever wrote it to remember, and nobody does by then.

So acceptance carries a hard check:

```bash
env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1
```

```text
[ok  ] two raters               3 sheet(s): ['A', 'B', 'C']
[ok  ] sheets match packet      every id answered, no stale ids
[FAIL] no unexplained blanks    10 abstention(s), 4 without a reason, e.g. ['q004', 'q017', 'q033']
[ok  ] agreement above floor    raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667
[ok  ] per-class reported       all classes at or above floor
[ok  ] every class has support  min 3 item(s) per class
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
[ok  ] codebook version pinned  sheets ['v1'], codebook.json v1

7/8 checks passed
```

The `10 abstention(s), 4 without a reason` line counts all ten (6 + 4), reports the four without a reason, and names the first three ids. What the other checks prove is chapter 14's job.

It checks presence, never correctness: an `ambiguous` read off the item and an `ambiguous` typed in to clear the gate are the same string. The next section takes that up.

## A code is a claim, so it can be refuted

A reason code is not a comment field. It is a falsifiable claim: "no class in this list fits this item." Falsifying it is cheap — look at what the other two people answered. If both landed on the same named class, the claim has been weakened at least once: two readers each found a landing point.

```python
import sys
sys.path.insert(0, ".")
from pathlib import Path
from aam import io, triage

fix = Path("data/fixture/round-1")
sheets = {p.stem.replace("ann_", ""): io.load_sheet(p) for p in sorted(fix.glob("ann_*.json"))}
for name in ("b", "c"):
    report = triage.abstentions(sheets[name])
    for key in sorted([*sheets[name].get("notes", {}), *report["uncoded"]]):
        others = [sheets[o]["answers"][key] for o in "abc" if o != name]
        print(f"{name} {key} {str(sheets[name]['notes'].get(key)):<9} others={others} agree={len(set(others)) == 1}")
```

```text
b q054 uncovered others=['account', 'other'] agree=False
b q055 uncovered others=['account', 'product'] agree=False
b q056 uncovered others=['billing', 'delivery'] agree=False
b q057 uncovered others=['other', 'account'] agree=False
b q058 uncovered others=['billing', 'other'] agree=False
b q059 uncovered others=['product', 'delivery'] agree=False
c q004 None      others=['billing', 'billing'] agree=True
c q017 None      others=['refund', 'refund'] agree=True
c q033 None      others=['account', 'account'] agree=True
c q048 None      others=['product', 'product'] agree=True
```

The two halves read differently.

For b's six `uncovered` rows the other two never agree: a says account, account, billing, other, billing, product; c says other, product, delivery, account, other, delivery. Three directions, nobody saying "this is the class". The code survives.

For c's four, the other two agree every time, and not one of the four is `uncovered`. Reading the items: q004 is "a charge on my statement for an order I never placed" — billing's criterion plainly holds, and both a and b said billing; q033 is "delete my account" — account, and both said account. Those two are `missed`: the class was on the list and the row was skipped. q017 is "cancelled before shipping, still charged", which chapter 5 records as the counterexample to precedence row 1 — both criteria hold and v1's fields cannot separate them, so it is genuinely ambiguous, but the remedy is a new field rather than a sentence. q048 is "the wrong model in the box", whose second landing point is delivery (the wrong item shipped); it sits on the product/delivery boundary row 2 governs, and row 2's phrase "sent the wrong thing" was never split.

So the correct triage of four bare nulls is two `missed` plus two `ambiguous`. In `round-1-clean` all four were filled in as `ambiguous`, and `missed` appears zero times.

That distribution should not be read as chance. A code written after the fact has a bias: `uncovered` and `ambiguous` both mean "the codebook's fault", `missed` means "my fault", and the person filling it in is the one who skipped the row. This is not a morals problem; it is an incentive direction, the same one chapter 1 describes when a pretty number and a correct number look identical in a spreadsheet. Chapter 5's claim — fill in the codes and the round's abstentions become countable for the first time — is right. Countable is not correct. Filling codes fixes presence; this section fixes truth.

Three rules, usable today:

1. Write the code at the moment of the click. Anything written later is tagged `posthoc` and stays out of the class queue.
2. Every code carries one quoted phrase from the item ("no class here covers pause"), or it is just an attitude.
3. Once per round, run the cross-check: pull every row where a code contradicts the other two answers. A non-zero count means the codes are absorbing blame on someone's behalf.

## Coverage holes: seven items, 11.7%, one class

```python
import sys
sys.path.insert(0, ".")
from pathlib import Path
from aam import io, triage

fix = Path("data/fixture/round-1")
items = io.load_items(fix / "items.jsonl")
holes = [r["id"] for r in io.read_jsonl(fix.parent / "keys" / "round-1.truth.jsonl")
         if r["truth"] == "unlabelled"]
queue = triage.coverage_holes(set(holes), {k: v["text"] for k, v in items.items()})
print(queue["count"], len(queue["sample"]), f"{queue['count'] / len(items):.1%}")
print(queue["sample"][0]["id"], queue["sample"][0]["text"])
```

```text
7 7 11.7%
q054 Can I pause my subscription for two months while I travel
```

`coverage_holes` returns two fields, `count` and `sample`, and the shape is the argument.

**The first cell is a denominator.** The 7 has to travel with its 60. 11.7% says how much of this round's traffic has no home. The same seven items are 11.7% of a 60-item sample and 1.2% of a 600-item one — a class candidate in the first case, long-tail noise in the second. Counts do not speak; shares do.

**The sample is sorted by id, not by importance.** That is for reruns: change the analyst or the day and the order does not move, so any difference between runs comes from the data. A rank above id has to be a criterion you wrote down, not a function default.

**The function does not group by theme, because it cannot.** The seven items are seven phrasings — pause, skip, hold, suspend, temporarily stop — of one request: suspend without cancelling. Grouping is the human step, and it ends in a criterion you can judge: the user explicitly asks to pause, skip or postpone a subscription (or one delivery) and does not ask to cancel.

Order the queue with three tests.

1. **Is there enough?** Chapter 14 requires at least three distinct items per class (`MIN_PER_CLASS = 3`). Seven is enough for one class and not for two: split by theme into "pause/suspend" and "skip one delivery" and you get five and two; the second is below the floor, and two new classes force an immediate boundary decision (chapter 5: a near-fifty-fifty pair should be merged, not split). One class, not two.
2. **Does it eat an existing class?** Look at a's answers on the six: account, account, billing, other, billing, product — four classes. Existing classes are already fighting over these items, so the new class does not invent demand; it turns fighting into routing. Widen billing instead ("anything about subscription fees") and it swallows all seven, while the half of pause that has nothing to do with money stays wrong.
3. **Which old items change label?** That is the bill the next section pays: adding a class moves the boundary of every past answer, not just these seven.

`q050` is a second candidate outside the seven — the text says only that the battery drains within an hour, so the quality defect is stated and the warranty claim is an inference, not in the text; no class fits it, and the key does not mark it unlabelled. Items like this enter the queue tagged "read, not keyed", and the tag stays separate, or the denominator grows quietly.

Write the criterion and the boundary together, or the class is `other` under a new name. The criterion is the sentence above; the boundary has to name delivery (skipping one shipment) and billing (whether a paused period is charged), and has to say that cancelling remains a different act. Otherwise the class inflates into "anything subscription-related", the seven become one unjudgeable bucket, and every item in it needs its boundary judged again.

## Conflicts: count pairs, not items

"Many conflicts, so write precedence" is right, but its premise is usually skipped: there have to be many conflicts *on the same pair*. This round's seven conflicts land on seven different pairs, one each (`precedence_candidates` returns nothing but x1, chapter 5). A pair seen once could be a slip, a misread, or a real boundary; one instance cannot separate the three.

So the column's output is not a rule, it is a trigger: when the same pair appears again next round, on a different item, and both sides can state the criterion they relied on, then you write "when Y's criterion holds, X is not allowed". Zero rules this round is not a failure; it is the correct reading of this column. The failure is not writing it down and re-deriving it from scratch next round.

The unit matters more than the number. Count by item and seven conflicts reads as "that is a lot, time to write rules". Count by pair and it reads as "every pair has exactly one piece of evidence". Same data, opposite decision. `precedence_candidates` prints pairs, not items: the function's shape is the criterion.

The column therefore has three legitimate outputs, and only the first is a rule:

| Output | When | This round |
|---|---|---|
| A written precedence | same pair, two or more rows, different items | 0 |
| A trigger list | same pair seen once | all seven pairs, under chapter 5's three conditions |
| A conversation | the answer has no landing point in the text | 2 (q036, q037) |

"Zero rules, seven pairs on the trigger list, one class candidate, two people to talk to" is the core of this round's deliverable. It is not a score, and it is more useful than one: next round starts from a written trigger instead of re-arguing whether to add rules.

The full deliverable is five lines, and dropping one turns the report back into a number: abstention counts by code, with the denominator and the `uncoded` count; the coverage queue with its share, its one-sentence class criterion and that criterion's boundary; the precedence or trigger list, including why it is empty; the redraw decision — new sample or not, what is on the exclude list, whether this round was blind or calibration; and the version disposition, meaning which line of the dataset card says what happened to the old labels. Filling five lines into a table is more work than writing "overall quality looks good", and much harder to fake.

## After the codebook moves

Three things happen at once, and dropping any one makes the numbers incomparable.

**One: old answers cannot be pooled with new ones.** These sheets carry `codebook: v1`. Ship a v2 definition in the same directory as v1 answers and acceptance refuses. Bump `version` in `codebook.json` to `v2` and rerun: the pass count drops from 7 to 6, and the extra line is

```text
[FAIL] codebook version pinned  sheets ['v1'], codebook.json v2 — sheets and codebook disagree
```

The check stops nobody. It makes pooling impossible to do quietly.

**Two: the same items can never be a blind round again.** Relabelling is a calibration round: three people have read these items, argued about seven of them, and remember which class they wrote. What gets measured is memory. The machine catches half of it — `sampling.draw` takes an `exclude` set of burned ids and raises on overlap instead of swapping in a fresh item:

```python
import sys
sys.path.insert(0, ".")
from pathlib import Path
from aam import io, sampling

items = io.load_items(Path("data/fixture/round-1/items.jsonl"))
rows = [{"id": k, "stratum": "s"} for k in sorted(items)]
sampling.draw(rows, {"s": 10}, "stratum", seed=7, exclude=[r["id"] for r in rows])
```

```text
ValueError: stratum 's': 10 burned id(s) re-issued, e.g. ['q001', 'q003', 'q018']
```

`draw` asserts instead of filtering, because filtering changes the stratum shares you reported: the item that got replaced belonged to a quota, and a silent substitution moves the quota while the table still shows the old number.

**Three: changing the codebook changes the quantity being measured.** Add a `pause` class and those six items move from uncountable to countable; the denominator moves; v2's kappa and v1's kappa are no longer the same ruler. A v2 number cannot support a v1 conclusion, and the reverse is equally true.

Old labels have three routes. Pick one and write it on the dataset card (chapter 14). Relabel everything and archive the v1 answers, never in the same table. Or promote without backfill: keep the old labels and let the card say "v1, no pause class, seven items unlabelled", so anyone training on it knows that 11.7% is not in there. Or patch locally: relabel the seven affected items and their neighbours, and write "v1 + 7-item patch". Choosing none of the three means the next team reads v1 answers with a v2 codebook, and nobody tells them.

## What this chapter does not prove

Agreement measured after the rewrite cannot be used to support a conclusion drawn before it: what changed is the quantity being measured, not the error.

## Summary

1. A low score is a triage sheet, not a verdict: seventeen rows route to six outlets, and the six repairs are not interchangeable.
2. Of the three abstention codes only `ambiguous` points at a definition; this round's ten abstentions are six uncovered and four that, once read, split into two missed and two ambiguous.
3. A code is a claim the other two sheets can refute: b's six survive; c's four post-hoc codes all contradict the other two answers, and only two of the four are genuinely ambiguous.
4. Each column has its own unit — coverage holes count as a share (7/60 = 11.7%, enough for one class), conflicts count as pairs (seven items on seven pairs, so zero rules and a trigger list).
5. Changing the codebook changes the quantity measured: relabel, or write the version on the dataset card. A coefficient pooled across versions has no denominator.
