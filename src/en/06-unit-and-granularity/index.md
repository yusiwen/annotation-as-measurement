<!-- status: draft -->

# Chapter 6 — Unit and Granularity

> **Thesis**: How much text one label covers — a whole message, a sentence, a box, a character span — is a decision that has to be written down before annotation starts. Left unwritten, boundary disputes get filed as annotator error, and two numbers taken at two different units are not comparable at all.
>
> **Deliverable**: A table pairing each unit with its denominator, four box rules you can paste into a codebook, a one-sentence span boundary policy plus one tolerance number, a readout that separates 0.750 from 0.967, and a measurement showing which way two coefficients move when the class list is coarsened.

## What this chapter is about

Chapter 5 settles who wins when two classes both fit. This chapter backs up one step: how much text does one label cover?

The codebook in this repository says nothing about it. `data/fixture/round-1/codebook.json` carries `labels`, `precedence`, `abstain` and `version`. There is no `unit` key. Every downstream number — 0.870, 0.842 — rests on an assumption nobody wrote down: one label equals one message. For a 60-message task it happens to hold, which is exactly why nobody notices it is an assumption.

Unit is not formatting. It fixes the denominator. Whether agreement divides by items, sentences, boxes or candidate entity pairs, a new unit means a new denominator — and the two numbers look identical in a report, both three decimals between zero and one.

Who pays for the missing sentence has a clean answer in this fixture. Same texts, same two people, one task: extract the order number. Strict agreement is 0.750 (a demonstration value from a synthetic fixture). Of the 15 items that disagree, 13 differ by a single character: B's span includes one leading space, `" ORD-2507"` against `"ORD-2507"`. The codebook never said whether a leading space belongs inside the span, so those 13 items land in the report as B being sloppy. Nobody knows whether B is sloppy. What is known is that one missing sentence books 21.7% of the items as annotator error.

## Six units, six denominators

Read the list against the denominator: every row answers one question, what does this number divide by.

| Unit | What one label covers | Denominator | Who fixes it |
|---|---|---|---|
| message | one message or document | item count | sampling (chapter 9), outside the annotation |
| sentence | one sentence | sentence count | segmentation, itself an annotation |
| box | one object instance in an image | instance count | the annotator, one box at a time |
| span | one character range | item count; one item can hold several ranges, so matching is one-to-one | the boundary policy |
| pair | whether a relation holds between two entities | candidate pairs, n(n−1) | the candidate generation rule |
| edge | one relation in a graph | the edge set | the extraction scope, which differs per annotator |

Down that column the denominator slides from outside the annotation to inside it.

Message-level agreement has a denominator fixed by sampling. Sixty is sixty, both annotators share it, and that is what makes a message-level κ mean anything.

The first collapse is at sentence level, in segmentation. Two people split one paragraph and can end with different sentence counts: full stops, semicolons, the dot in an abbreviation, a list line break — each is a judgement. Different denominators, no defined proportion. You have to measure segmentation agreement first, and that needs a unit of its own (align on sentence starts, or score character F1?). Every sentence-level project hits this wall in week one.

At box level the denominator is the instance count, and the annotator produces it by drawing. So box agreement is not a proportion but a matching: pair boxes one-to-one by IoU, count what pairs as "both marked this object", push the rest into over-marked and missed. Whether those buckets enter the denominator is a separate decision, shaped like chapter 11's question about blanks.

For spans the denominator is the item count while the verdict is per range; the one-to-one matching is described below.

Entity pairs produce impressive numbers for free. With n entities there are n(n−1) ordered pairs and almost all mean nothing. Twenty entities give 380 candidates; if the true edges number 30, then on the 350 negatives both annotators do nothing and therefore agree: 350/380 = 0.921 is where this dataset starts, not what it achieved (arithmetic, not a fixture reading). Pair-level raw agreement is governed by the negative rate, and the negative rate by the candidate rule — so the metric measures your candidate generator, not your annotators.

Edges are the worst case, because the two edge sets can differ. A extracts 30, B extracts 34, eight of them only on B's side. No shared denominator now, only precision and recall against one side, or a fixed candidate set judged present or absent. Say which one you used, or "edge agreement 0.78" means nothing.

One rule closes the section: **change the unit and you change the name of the metric.** `raw_message`, `raw_sentence` and `span_exact` are three quantities. They may not share the word "agreement", and they may never sit on one line for comparison. Chapter 11's output line, which mixed a pairwise κ with a three-rater α, is the same disease.

## Single label, multi label

How many labels one item may carry is the second decision, and it decides what disagreement looks like.

Single-label forces a choice. One radio button can be pressed, so an item where two classes fit must lose one. Where the axe falls is intuition unless a precedence rule settles it: chapter 5's q060 drew product, billing and delivery from three annotators, each answer having grabbed a real word in the message. The report shows three conflicts. What happened is a fake conflict forced by single-label; allow sets, and all three might have written two correct labels.

Multi-label is not an upgrade. It moves the conflict from "which one" to "which one did you leave out", and the cheapest reporting convention — "any overlap counts as agreement" — scores `{billing}` and `{billing, refund}` as agreeing. That folds a real difference (one person thinks one class applies, the other thinks both do) down to zero. The looser the set comparison, the less conflict you can see.

Multi-label adds a free parameter: cardinality. One annotator writes one label, another four; every coverage metric rewards the four, every precision metric the one. Without a cap, annotators compete on nerve, not judgement.

Both need precedence, in different shapes. Single-label needs a precedence table: who wins when both classes fit — chapter 5's four-rung ladder. Multi-label needs three things: a cardinality cap written as a number ("at most 2"), a primary label, and the sentence "the primary label is chosen by the same precedence table". Drop that third sentence and the primary label becomes another act of free discretion, only better hidden — in the report it looks like the output of a rule.

Two mechanical points. Store sets in a fixed order: `{refund, billing}` and `{billing, refund}` are the same set, but a literal comparison scores a disagreement. This book's span comparison sorts inside `clean()` for that reason: sorting deletes a meaningless degree of freedom. And change the cardinality, change the coefficient: multi-valued agreement needs nominal α in its multi-value form, which this repository does not implement, so that number is **unmeasured** here (same gap as chapter 11).

## Boxes: four rules you can paste into a codebook

Disagreement in image work is rarely "I can't see it". It is usually "nobody said that doesn't count". Four rules, one sentence each, all decidable at the page.

One, nested instances. Rule: **every visible instance gets its own box; nesting does not merge instances.** A person holding a dog is two instances and two boxes. The judgement you must write is "one instance or two", and it has to be executable: can it be grasped separately, is it still distinguishable when occluded? If not — cartons stacked with no visible layers — record `ambiguous` and put the item on the pending list; do not make someone invent a rule on the spot.

Two, occlusion. Rule: **box the estimated full extent of the object, including occluded parts; visible pixels are not the unit.** Write it the other way, "box only what you can see", and a car half-hidden behind a tree gets two boxes from two people who are both right; the missing sentence manufactured the disagreement. To record how hard occlusion made the item, use a separate `visible_ratio` field — chapter 9 wants it for difficulty stratification.

Three, truncation. Rule: **an instance crossing the frame edge is labelled only if at least 30% of it lies inside; below 30% it goes to the ignored set, not the negative set.** The 30% is this book's example value; pick your own and write it down. The load-bearing half is the second clause: ignored and negative stay apart. Treat a half-visible object as a negative and the model learns that things at the frame edge do not exist — an error no acceptance metric shows you, only weak recall near the borders.

Four, small objects. Rule: **instances whose shorter side is under 8 px go to the ignored set, neither positive nor negative.** Eight pixels is another example value. The threshold changes the denominator directly: 8 and 16 give different recall for the same model, and by how much this book has not measured (**unmeasured**). Write it not because it is correct but because it must be a number: "skip the tiny ones" is not a rule at the page, since tiny is whatever each annotator decides.

Three conventions make "the box is correct" definable: coordinate order (x1, y1, x2, y2), whether the bottom-right edge counts (half-open or closed), integers or floats. Plus the matching threshold: IoU 0.5 or above pairs two boxes. Those four numbers define the unit.

## Spans: one sentence of policy, one number of tolerance

A span task hides two decisions, and codebooks usually record neither.

**Boundary policy, one sentence**: the span starts at the first character of the entity and ends one position past its last character; a leading space, trailing punctuation and articles are not included. One sentence settles spaces, punctuation and articles at once, because it gives a single start-and-end criterion instead of three exceptions.

**Tolerance, one number**: plus or minus one character, applied only to "the boundary is close", never to "does it exist". "A small offset is allowed" is useless, because small is decided by whoever judges, and the judges are two different people.

The 13 disagreements in this fixture are what that sentence is worth. B's span carries the leading space, and strict agreement reads 0.750. Write the policy the other way — "include the leading space" — and strict agreement is still 0.750. Not one digit moves; all that changes is which side is recorded as the error. That is the point to carry out of this section: **the metric has no opinion about who is right.** 0.750 says the two annotators disagree, not who is wrong. The policy decides whose name goes on the error list, so a vague policy silently blames whoever was more careful.

Token offsets bind the policy to one tokenizer: change it and every historical offset moves, which retires the old data. Pre-annotation is worse, since the model's offsets belong to its tokenizer. This fixture uses characters.

## One real readout: 0.750 and 0.967

```bash
env -u PYTHONPATH python3 -m aam.run spans data/fixture/spans
```

```text
tol=0: exact 0.750  agrees 0.750  {"exact": 45, "near": 0, "none": 2, "overlap": 13}
tol=1: exact 0.750  agrees 0.967  {"exact": 45, "near": 13, "none": 2, "overlap": 0}
```

Both lines carry `exact` 0.750, and that is not a typo: tolerance cannot make an item byte-identical. What it buys is the second column — `agrees 0.967`, i.e. (45 + 13) / 60 = 58/60. Left is byte-identical pairs; right is agreement inside the declared tolerance.

Both columns must print together: the first version printed `exact` alone, so both readings said 0.750 and the switch looked useless while thirteen items had already moved.

`compare_item` in `aam/spans.py` decides one item in a fixed order:

1. `clean()` first: drop empty ranges, sort. Order and duplication therefore cannot affect the verdict.
2. Both sides empty → `exact`. The comment gives the reason: both saying nothing is there is also an answer.
3. Only one side empty → `none`. That is a disagreement about existence, not about boundary; the two defects do not belong in one bucket.
4. Identical sets → `exact`.
5. Otherwise a greedy one-to-one matching: best IoU, ties to the earliest start, pair removed from the pool.
6. Per pair: every boundary within tolerance and not identical → `near`; else IoU at least 0.5 → `overlap`; else → `none`.
7. Anything left in the pool → `overlap`. Over-marking costs you.
8. The item takes its worst pair, ordered exact, near, overlap, none.

The order inside step 6 is the crux: `near` is tested before `overlap`. At tolerance 1 those 13 items have IoU 0.889 — comfortably over 0.5, which is why they read `overlap` at tolerance 0 — and now they are labelled `near` before IoU is consulted. Characters, offsets and IoU are unchanged. Only the bucket moved.

So 0.967 is not an improvement in precision. It is the same answers under a different policy, with 13 items carried from overlap into near. "Tolerance raised agreement to 0.967" is false; the true sentence is "at a tolerance of one character, agreement is 0.967".

The two readings are not comparable, and the direction is fixed: as tolerance grows exact can only stay the same (an identical pair is always near) and the near set contains the exact set, so `agree_share` is monotone non-decreasing. It shows a trend, not a comparison: it cannot share a table with someone else's 0.967 unless unit, boundary policy and tolerance all match.

## Both sides empty is also an answer

Inside 0.750 there is a split: of 60 items, 20 are empty on both sides (q031 to q040, q051 to q060 — no order number in the text), 25 are character-identical, 13 differ by one space, 2 are marked on one side only.

The code calls the first 20 `exact`. Whether that default is right depends on what a negative is worth in your task, and this is the step almost nobody decomposes. The block below does it; its last three lines are for the next section.

```bash
env -u PYTHONPATH python3 - <<'PY'
from pathlib import Path
from aam import io, metrics

FIX = Path("data/fixture")
SP, R1 = FIX / "spans", FIX / "round-1"

items = io.load_items(SP / "items.jsonl")
sheets = {p.stem.replace("ann_", ""): {r["id"]: r["spans"]
          for r in io.read_jsonl(p)} for p in sorted(SP.glob("ann_*.jsonl"))}
a, b = sheets["a"], sheets["b"]
ids = sorted(items)
same = sum(1 for i in ids if a.get(i) and a[i] == b.get(i))
both_empty = sum(1 for i in ids if not a.get(i) and not b.get(i))
positive = sum(1 for i in ids if a.get(i) or b.get(i))
print(f"positive {same}/{positive} = {same/positive:.3f}  "
      f"negative {both_empty}/{both_empty} = 1.000  "
      f"pooled {same + both_empty}/{len(ids)} = {(same + both_empty)/len(ids):.3f}")

answers = {p.stem.replace("ann_", ""): io.load_sheet(p)["answers"]
           for p in sorted(R1.glob("ann_*.json"))}
ids1 = sorted(io.load_items(R1 / "items.jsonl"))
money = {"billing": "money", "refund": "money"}
merge4 = {**money, "delivery": "goods", "product": "goods"}
merge2 = {k: "issue" for k in ("billing", "refund", "delivery", "product", "account")}
for name, groups in (("6 classes", {}), ("4 classes", merge4), ("2 classes", merge2)):
    left = {i: groups.get(answers["a"].get(i), answers["a"].get(i)) for i in ids1}
    right = {i: groups.get(answers["b"].get(i), answers["b"].get(i)) for i in ids1}
    raw, used, _ = metrics.raw_agreement(left, right, ids1)
    kappa, _ = metrics.cohen_kappa(left, right, ids1)
    print(f"merge {name}: raw {raw:.3f}  kappa {kappa:.3f}  over {used} pairs")
PY
```

```text
positive 25/40 = 0.625  negative 20/20 = 1.000  pooled 45/60 = 0.750
merge 6 classes: raw 0.870  kappa 0.842  over 54 pairs
merge 4 classes: raw 0.870  kappa 0.809  over 54 pairs
merge 2 classes: raw 0.963  kappa 0.730  over 54 pairs
```

The first line is the decomposition. Same answers, two sides: among the 40 items carrying an order number, 25 are strictly identical, 0.625; among the 20 that do not, both annotators said nothing, 20/20, 1.000. The pooled 0.750 mixes those two at a weight of 40 to 20.

All three are correct, and they answer three questions. 0.625 asks "do we extract the same thing where there is something to extract". 1.000 asks "do we stay silent in the same places". 0.750 asks "what comes out when you mix them". Report only the third and your reader believes the extraction half runs at 0.75, when it runs at 0.625 plus a free 1.000.

The distortion grows with the negative rate. Real extraction corpora are often nine-tenths negative; the same two annotators at the same 0.625 on positives pool to something above 0.95. Nobody lied — the denominator filled up with items neither annotator had to work for.

So the rule is one sentence: **report span agreement on both sides, or at minimum report how many rows in the denominator are empty on both sides.** Either form lets a reader reconstruct the other number. A pooled figure alone makes the choice for them — the choice to count negatives as achievement.

## Granularity: halve the class list, two numbers move opposite ways

Unit governs how much text a label covers; granularity governs how finely classes are cut. They get conflated because both make numbers move.

Same answers, only the class table changes, nobody re-annotates. The last three lines of the block above: from 6 classes to 4 (billing plus refund → money, delivery plus product → goods), raw agreement does not move a digit and κ drops 0.033. From 6 to 2 (everything else into issue, other kept), raw agreement rises from 0.870 to 0.963 and κ falls from 0.842 to 0.730.

The mechanism is arithmetic. Merging is many-to-one: an item that agreed still agrees, so po can only stay or rise. pe can only stay or rise too, because grouping adds cross terms to the products of marginals. Both go up, κ is their ratio, and the direction is undetermined. Hence "coarsen the classes to raise agreement" is not a predictable operation. It reliably raises raw agreement (by 0.093 here) while reliably lowering κ (by 0.112).

Write that into the codebook beside the unit declaration: **class-table version and unit statement travel together.** V1 with six classes and the same answers folded to two are two datasets, and neither may be compared with the other. Chapter 5 asks whether to merge two classes; this section says what merging does to the numbers. You need both, or merging looks free.

## The commands for this chapter

`env -u PYTHONPATH python3 -m aam.run spans data/fixture/spans` prints the two lines quoted above. The `python` block prints one line of positive-negative split and three lines of class merging. `env -u PYTHONPATH python3 -m unittest tests.test_spans -v` runs six tests that form the arithmetic floor: two of them are this chapter's policies — `test_both_empty_is_agreement`, and `test_boundary_tolerance_is_a_policy_not_a_default` (one example, tolerance 0 says overlap, tolerance 1 says near). They prove the code behaves as written against your policy, not that the policy is right.

## What this chapter does not prove

The two readouts show that two boundary policies on the same characters produce two incomparable numbers. They do not show which policy is closer to the truth, and no choice of tolerance changes whether the extraction task was worth running.

## Summary

1. Unit precedes metric: message, sentence, box, span, entity pair, edge — six units, six denominators. Change the unit and you change the metric's name; two units never share one line of a table.
2. The finer the unit, the more the denominator is produced by the annotation itself: segmentation at sentence level, instance counts at box level, the candidate rule at pair level.
3. Coarsening the classes lifts po and pe together: six to two takes raw agreement from 0.870 to 0.963 while κ goes from 0.842 to 0.730. Merging is not free noise reduction.
4. Single-label needs a precedence table; multi-label needs a cardinality cap and a primary label chosen by that same table, with sets compared after sorting.
5. The span boundary policy is one sentence (spaces, punctuation, articles) and the tolerance is one number. 0.750 and 0.967 are two policies, not two measurements: 13 items changed bucket.
