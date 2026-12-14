<!-- status: draft -->

# Chapter 14 — Acceptance and Delivery

> **Thesis**: A delivery is a set of checks that can return non-zero, plus one sentence per check saying what it proves. A report that cannot refuse is only a description.
>
> **Deliverable**: the eight checks with their proof sentences, two real exit codes, the fields an acceptance report and a dataset card must carry, and a clause you can paste into a contract.

## What this chapter is about

"I think it's ready" and "the exit code is zero" sound like the same claim at different volumes. They are not; the distance between them has three parts.

First, whether the sheets can be scored at all: same items, no unexplained skips. Second, whether the numbers survive contact: does the coefficient clear its floor, and is it carried by one dominant class or a single judgement. Third, who the numbers belong to: which gold, which codebook version. Fail any part and the work does not degrade — it stops counting.

Every number below is a demonstration value from the synthetic fixture under `data/fixture/`, not a real result; the fixture says so in its own `label_provenance`.

## The first three checks: can these sheets be scored

`aam/accept.py` is 164 lines with four constants: `MIN_RATERS = 2`, `KAPPA_FLOOR = 0.667`, `PER_CLASS_FLOOR = 0.40`, `MIN_PER_CLASS = 3`. All eight checks go through one `add(name, ok, detail, proves)`, which forces each of them to answer four questions: what is it called, did it pass, why, and what does it prove.

### 1. two raters

The condition is one line, `len(sheets) >= 2`; the detail names the sheets it found.

What it proves: agreement exists as a quantity here. With one sheet kappa is undefined, and the next four checks never execute — the code nests them inside `if len(sheets) >= 2:`. The real job of this check is the denominator: with one sheet the report prints four checks, concludes `3/4 checks passed`, exits 1.

Delete `ann_b.json` and `ann_c.json` from the clean round and that is exactly what you get: `3/4 checks passed`, exit 1.

### 2. sheets match packet

`io.check_against_packet` compares each sheet's keys with the packet's ids and reports two defect classes: an id the sheet answers that the packet does not contain (a stale sheet from a rebuilt packet, or a typo), and an id the packet contains that the sheet never answered. Both are silent in a spreadsheet.

What it proves: the sheets are about the same items. When ids do not line up nothing raises: the coefficient reads low, because the scorer treats two different questions as one disagreement. A coefficient that is quietly low is worse than an error: it looks negotiable.

### 3. no unexplained blanks

`triage.abstentions` walks each sheet and splits the nulls in two. A `null` carrying a reason code (`uncovered`, `missed`, `ambiguous`) is a decision. A `null` carrying nothing is a hole. The first kind is counted in `10 abstention(s)`; the second is named in `4 without a reason`.

The sentence the code attached to this check was "the coefficient is computed on items somebody actually judged", which does not match what it refuses: the round where it fails yields the same coefficient as the round where it passes, because the four unexplained abstentions belong to rater C and the coefficient is computed over A and B alone. What it can actually reject is narrower — somebody's decision left no reason behind, so the abstention rate cannot be counted.

The sentence now reads **every item without a label carries a reason we can tabulate**, and two tests hold it: `test_defective_round_fails_on_the_unexplained_blanks` requires this round still to be refused, `test_every_check_states_what_it_proves` requires every check to have a sentence. The rule is unchanged: a proof sentence matches what the check can reject, not what its author hoped to say; where the two drift apart the check waves through exactly the case it was built for.

## The middle three: do the numbers hold up

### 4. agreement above floor

`metrics.cohen_kappa` scores A against B and compares the result with `KAPPA_FLOOR = 0.667`. One detail line carries all four numbers: `raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667`.

What it proves: two people can execute this codebook. It does not prove they were right; agreement does not answer correctness, which needs an external anchor (Chapter 13).

The 0.667 and 0.800 lines are Krippendorff's convention for α (α ≥ 0.800 to rely on, 0.667–0.800 exploratory). The book uses them as a tripwire because they do not move when the schedule does; but they belong to α, not κ, and applied to κ they throw away Chapter 1's usable codebook at κ 0.474 and po 0.900 (Chapter 11).

The `6 dropped` in that line deserves a pause. Of 60 items, rater B abstained on six with `uncovered` (q054–q059, the subscription-pause cluster). Those six are excluded, not scored as disagreement. Exclusion raises a coefficient, so the count has to sit in the parenthesis; without it, 0.842 arrives from nowhere.

### 5. per-class reported

`metrics.per_class_kappa` runs a one-vs-rest kappa per label. Anything below `PER_CLASS_FLOOR = 0.40`, or anything that comes out nan, lands in `weak`, and a non-empty `weak` fails the round.

What it proves: no class is being carried by the pooled number. A pooled 0.842 is compatible with one class at 0.95 and another at 0.10, and the class at 0.10 is usually the one the dataset exists to serve.

The fixture passes with room to spare: per class the values run 0.730 to 0.936 against a floor of 0.40. That gap is not a result — the floor only catches a class that has stopped existing, where a kappa near zero means the raters guess separately.

A field-level trap: on success the detail reads `all classes at or above floor` and prints no numbers — the verdict is there, the evidence is not.

### 6. every class has support

Group the non-null answers onto **items**, per label; any label carried by fewer than `MIN_PER_CLASS = 3` distinct items is reported as `thin`. On success the detail prints `min 3 item(s) per class` — the floor, not the observed minimum.

What it proves: the number attached to this class is not one judgement wearing a statistic. Kappa is a ratio, and a single judgement can produce one — 1.000 or nan, neither informative. Support is the minimum condition for calling the value a measurement.

This check was written wrong once, and the mistake is worth keeping: it counted *judgements*, so one item rated by three people was three, and a class occurring exactly once could pass — precisely what the check exists to refuse. Counting distinct items makes that case 1, and `test_a_class_supported_by_one_item_three_times_is_refused` builds it: six items, three raters, one class seen once, and the check must refuse.

Why it cannot be folded into check 5: check 5 asks whether the value is high, check 6 asks how many items hold it up. A one-item kappa can be high or undefined, and neither belongs in a report.

The fixture is loose here too: the six classes are carried by 10 to 16 items each, with 16 to 35 judgements, far from the floor of 3. What is demonstrated is the mechanism, not the margin.

```console
$ env -u PYTHONPATH python3 scripts/class-stats.py
class        kappa  pairs  items  judgements
billing      0.834     54     16          35
refund       0.936     54     12          26
delivery     0.878     54     14          32
account      0.733     54     16          31
product      0.877     54     15          30
other        0.730     54     10          16
```

Four columns, four quantities. `pairs 54` is the jointly answered items — identical for every class, and reading it as "54 items of class other" is the standard mistake. `items` is what supports the class; `judgements` counts rating instances, so one item all three raters called `other` contributes 1 item and 3 judgements. The floor of 3 applies to items.

## The last two: who do the numbers belong to

### 7. gold provenance named

The check passes when `label_provenance` in `codebook.json` is non-empty. On the fixture the value is a flat denial: `self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system`.

What it proves: a reader knows what the numbers measure. The code's own sentence adds a parenthesis — alias resolution is not alignment — pointing at Chapter 13: matching a name is not matching a quantity.

This is the easiest of the eight to satisfy dishonestly: any non-empty string will do. The field has to answer three questions — who produced the truth, over what sample, measuring which quantity. The fixture passes by admitting it measures nothing; the check tests explicitness, not value.

### 8. codebook version pinned

Two halves must hold together: the three sheets agree with each other, and they agree with the `version` declared in the `codebook.json` shipped beside them. The detail prints both: `sheets ['v1'], codebook.json v1`.

What it proves: the answers were collected against the definitions delivered with them, not against an earlier copy.

The check did only the first half when it was written: set `version` to `v9` in `codebook.json` while the sheets still say `v1`, and the old check returned 8/8 with exit 0, byte-identical to the clean run. Its proof sentence was larger than the code — the first kind of decoration this book exists to catch.

The fix does two things: widen the comparison to sheets-against-codebook, and add a negative control. `scripts/accept-selftest.py` breaks a copy of the clean fixture in four places on every run, starting with v9. If any control fails to refuse, it exits non-zero and `scripts/verify.sh` goes red.

```console
$ env -u PYTHONPATH python3 scripts/accept-selftest.py
ok   codebook bumped to v9: codebook version pinned refused (1 failing check(s))
ok   declared class with no items: every class has support refused (2 failing check(s))
ok   a single sheet: two raters refused (1 failing check(s))
ok   stale id from an older packet: sheets match packet refused (1 failing check(s))
```

Controls two and three prove two further things: a class declared and never used is refused by check 6, and with a single sheet checks three through six never enter the report — the verdict becomes 3/4 rather than "all passed". Refusal has to be demonstrated by an actual refusal, never by a sentence.

## The exit code is the deliverable

```console
$ env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1
[ok  ] two raters               3 sheet(s): ['A', 'B', 'C']
[ok  ] sheets match packet      every id answered, no stale ids
[FAIL] no unexplained blanks    10 abstention(s), 4 without a reason, e.g. ['q004', 'q017', 'q033']
[ok  ] agreement above floor    raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667
[ok  ] per-class reported       all classes at or above floor
[ok  ] every class has support  min 3 item(s) per class
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
[ok  ] codebook version pinned  sheets ['v1'], codebook.json v1

7/8 checks passed
  - two raters: proves agreement can be computed at all
  - sheets match packet: proves the sheets are about the same items
  - no unexplained blanks: proves every item without a label carries a reason we can tabulate
  - agreement above floor: proves the codebook is executable by two people
  - per-class reported: proves no single class is being carried by the pooled number
  - every class has support: proves each class's number is a measurement, not a single judgement
  - gold provenance named: proves the reader knows what the numbers measure (alias resolution is not alignment)
  - codebook version pinned: proves the answers were collected against the definitions delivered with them
$ echo $?
1
```

```console
$ env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1-clean
[ok  ] two raters               3 sheet(s): ['A', 'B', 'C']
[ok  ] sheets match packet      every id answered, no stale ids
[ok  ] no unexplained blanks    10 abstention(s), 0 without a reason, e.g. []
[ok  ] agreement above floor    raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667
[ok  ] per-class reported       all classes at or above floor
[ok  ] every class has support  min 3 item(s) per class
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
[ok  ] codebook version pinned  sheets ['v1'], codebook.json v1

8/8 checks passed
  - two raters: proves agreement can be computed at all
  - sheets match packet: proves the sheets are about the same items
  - no unexplained blanks: proves every item without a label carries a reason we can tabulate
  - agreement above floor: proves the codebook is executable by two people
  - per-class reported: proves no single class is being carried by the pooled number
  - every class has support: proves each class's number is a measurement, not a single judgement
  - gold provenance named: proves the reader knows what the numbers measure (alias resolution is not alignment)
  - codebook version pinned: proves the answers were collected against the definitions delivered with them
$ echo $?
0
```

Two lines differ: the third check flips from FAIL to ok, and the tally moves from 7/8 to 8/8. The exit code moves from 1 to 0.

The two directories differ in one place: `ann_c.json` gained four keys in `notes` — q004, q017, q033, q048, all valued `ambiguous`. A's and B's sheets are byte-identical; the codebook, the packet and all 60 items are untouched. Those four keys belong to a rater outside the coefficient.

That is what "the exit code is the deliverable" means. What ships is not better data but one fact — four holes became four decisions — encoded as an integer. Anyone on any machine gets the same integer.

The corollary: a check that cannot refuse is decoration. There is a cheap test — **manufacture its failure condition once**. That is now a script, `scripts/accept-selftest.py`, which breaks a copy of the fixture in four places — from a missing sheet to a codebook bumped while the sheets stay behind. All four must refuse; if one does not, the script exits non-zero and `verify.sh` goes red.

The exit code carries whether the delivery may proceed, not whether it is good. Zero says a floor was met; it is not a score.

## The fields of an acceptance report

Each check writes four fields, three of them for a human: `check`, `detail`, `proves`.

`check` is the name, and it has to be quotable in a contract: "check three failed" is useless in a delivery dispute.

`detail` has to carry the two numbers being compared and the denominator: `raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667`. A detail that says only `ok` cannot tell anyone, six months later, how narrowly it passed — 0.842 and 0.668 look identical. On failure, name three items that can be located directly (`e.g. ['q004', 'q017', 'q033']`).

`proves` is the mechanism of this chapter: if you cannot write the sentence, the check is filler. The rule runs both ways — **a defect class with no check attached lives only in its author's head.**

Two more rules: report x/y, never a percentage, since the denominator moves with the data; and keep the interval beside the coefficient — `aam.run agree data/fixture/round-1` prints `raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)`. Give 0.842 alone and it reads more settled than 0.756.

## The dataset card

The template at `docs/templates/dataset-card.md` has five sections: what this measures, construct and basis, the data, quality, limits of training use. Its job is to move the fields above onto a file that can be handed over.

The required cells, and the misreading each one blocks:

| Cell | What it blocks |
|---|---|
| Population and sampling | which population this agreement describes; 60 items are not 60 million |
| Unit | whether the denominator is an item, a sentence or a span |
| Codebook version | pairs with check 8 |
| Agreement, with n and exclusions | 0.842 was computed on 54 pairs, not on 60 items |
| Abstention code distribution | how large the coverage hole is, not just how much noise |
| Gold provenance | registry / expert adjudication / independent labelling / author's own |
| Licence | whether downstream can use it, and up to what point |
| Privacy handling | whether personal data is present, and how it was removed |
| Not measured | write "not measured"; do not go quiet |

Four cells get left blank most often: population and sampling bound the conclusion; agreement without n is the 0.87 from Chapter 1; the abstention distribution is the only quantitative door onto coverage holes; and an empty "not measured" cell claims nothing was left out.

On the fixture, those cells read: kappa 0.842 (n=54, 6 excluded); 10 abstentions, 4 uncoded in round-1 and 0 in clean; provenance a self-authored fixture; measures — nothing. A card is allowed to say it measures nothing; that is the fixture, not a defect in the card.

## The contract clause

The template at `docs/templates/acceptance-clause.md` has eight rows, one check per row, each with a sentence saying what it proves. It pastes into an internal delivery order.

The load-bearing part is three numbers: **two blind raters on at least 100 items, kappa at or above 0.667, every abstention carrying a reason.** They beat "we will annotate carefully" because a command decides each one and the answer is an exit code, not an opinion.

One honesty note: the 60-item fixture fails the 100-item clause. A repository gate and a contract are different numbers — the gate keeps the repository runnable, the contract is what a client needs. Treat the gate as the contract and you ship something that merely runs.

Write kappa into the clause, never "agreement rate". An agreement rate's denominator can be rewritten by blanks: on the same data, excluding blanks gives 0.870, counting blanks as disagreement gives 0.783, counting them as agreement gives 0.883. A clause promising agreement at or above 0.85 can be satisfied three ways.

For standards to cite, Appendix C has the index: GB/T 42755-2023, the ISO/IEC 5259 series, EU AI Act Articles 10 and 53. They say what to write down, not where the threshold sits; that number is yours to put in the delivery order.

## Where a failure goes back to

Half the value of acceptance is where the failure is sent; without a return table it ends in a meeting about making an exception.

| Symptom | Send to | Why there |
|---|---|---|
| Below the floor, conflicts dominate | Chapter 5: write the precedence rule | two classes fit and no rule decides — the codebook is missing a sentence |
| High abstention rate | Chapter 12: look for coverage holes | an abstention is not an error; it is demand that was never modelled |
| Many items "cannot tell" | Chapter 7: add evidence fields | undecidability is a design problem, not a rater problem |
| Two classes split fifty-fifty for months | merge the classes | an even split means the boundary does not exist in the data |

The table is organised by symptom, not by check name. No project manager says "per-class reported failed"; they say one class has nobody agreeing with anybody.

On the fixture this round goes to Chapter 12 in two pieces. The four uncoded abstentions (q004, q017, q033, q048) sit in four different classes, unrelated to the pause cluster: they are check three's subject, an abstention that left no reason, and a code fixes them. The seven-item hole (q054–q060, 11.7% of 60) is Chapter 12's work: fill in the codes and the exit turns 0 while those seven stay outside the codebook.

## Version and changelog

The codebook, the packet and the answers move together, or they are not allowed to disagree.

The mechanism is plain: every item has an id, answers are indexed by id, the codebook has a `version`, and each sheet copies it. Change the codebook without changing the version and old answers get read against new definitions — every difference the change created lands on the raters. It is a silent misattribution, and it always makes them look worse.

Check 8 is that mechanism turned into code, comparing both ways: sheets with each other, and sheets with the codebook; `scripts/accept-selftest.py` keeps a v9 copy to prove it refuses.

The minimum delivery record is three lines: codebook version, packet hash, each answer file with its version. When they disagree, send the round back — explanations live in meeting notes.

The changelog is one line per version: which definition changed, why, which items it affects, which batch relabels them. Miss one and nobody can tell which definition produced which label.

## What this chapter cannot prove

Passing acceptance does not mean the data trains a good model.

None of the eight checks reads a model; they read sheets, coefficients, support counts, provenance and versions. The 0.842 says two raters reach the same answer with this codebook. It does not say the labels measure the construct you meant, that 60 items represent a population, or that training improves anything.

Only one experiment proves that: train on the data, evaluate on a held-out set that took no part in annotation and was never seen by the pre-annotation model, and report the difference against the same budget spent on old data. Different experiment, different exit code: the 8/8 here is a mechanism demonstration, and the fixture says of itself that it `measures nothing about a real system`.

## Summary

1. A delivery is checks that can fail, a sentence per check saying what it proves, and an exit code. Drop any one and acceptance becomes a letter.
2. The first three checks make the sheets scorable, the middle three make the numbers stand, the last two say who the numbers belong to.
3. Write the proof sentence to match what the check can reject. Two of the eight did not match at first — four abstentions never moved a coefficient, and a v9 codebook still passed 8/8 — and both were closed: check 8 gained the second comparison and four negative controls, check 3's sentence was rewritten to what it can refuse and pinned by tests.
4. Put the compared numbers and the denominator in `detail`, and pass rates in x/y form, or the report is one word — passed — six months later.
5. Acceptance says the data can be read as a measurement. It says nothing about whether the measurement is useful.
