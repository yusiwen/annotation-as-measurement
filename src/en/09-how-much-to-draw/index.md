<!-- status: draft -->

# Chapter 9 — How Much to Draw

> **Thesis**: Sample size is not a feeling, it is an interval width. Stratification and hard negatives decide whether that number can stand for the thing you want to talk about.
>
> **Deliverable**: one command that returns the count, one stratification and quota table, one numeric test for a hard negative, and a draw record somebody else can replay.

## What this chapter is about

"Let us label 100 and see" survives almost every planning meeting, because it is cheap, fast, and sounds careful. It is the most expensive sentence in this book. A hundred items with no population behind them represent those hundred items. Drawn in population proportions, they leave the rare class at zero. And the number 100 decides nothing about the width of anything you later report.

Start with what the previous draft of this chapter left behind. Its only Lab line was:

`python3 -m aam.sampling.plan(60, 0.05)`

It does not run, and neither natural repair tells you what 245 is. `aam/sampling.py` has no `__main__` and `plan` is a function, not a module, so dropping the parentheses gives `ModuleNotFoundError: __path__ attribute not found on 'aam.sampling'`; dropping `.plan` as well leaves `python3 -m aam.sampling`, which prints nothing and exits 0 — the worse of the two, because it looks like it worked. The number 245 never appeared in any output. It lived in the prose, the way a fact everyone agrees on lives in prose.

This chapter drags it into output and then answers three questions: how many, which ones, and why anyone should believe you drew those.

## Write the population down first

The population is the whole batch your conclusion claims to cover. Four things at minimum: the source (which entry point, which channel), the time window (which day to which day), the language, and the unit (one message, or one whole conversation). Leave one out and the sample has one more way to be unrepresentative.

Here is a concrete way it dies. The corpus is English e-commerce support email, March to May 2026. The model will also serve Spanish chat after launch. You measure 0.87 on the email, the weekly report prints "system agreement 0.87", and the reader concludes the system is at 0.87 — while the number covers one channel, one language, three months.

So the rule: every report opens with one line of population definition, and the sample size sits immediately after it. If you cannot write that line, every percentage below it is missing a subject. The test for whether you wrote it: can a stranger take that line, go to the same entry point in the same window, and draw a fresh batch? If yes, the population is defined.

One shortcut deserves refusing. The population is not "all possible user utterances". It is the part that can enter this pipeline. What has no entry point cannot be drawn, and what cannot be drawn cannot be counted into the population — otherwise your coverage estimate stays low forever and nobody can say where the gap is.

## The unit: a message, or a thread

The annotation unit turns into a second sampling question: are you drawing items or groups? Sixty messages are not sixty independent observations if they arrive as two turns each across thirty conversations.

The cost is arithmetic. One user sends three complaints about the same order in an hour, all three are counted as samples, and the denominator is overstated by two. Two out of sixty is 3.3% — not "two extra pieces of evidence", but an interval computed on a count that was never real.

The running fixture is 60 messages, 6 classes, 3 raters, numbered q001 to q060, one item per message. That is the fixture's convenience, not the shape of real data. In a real queue, the second message in a thread usually extends the first, and its label is determined by the first.

So the sampling unit has to match the granularity of the number you will report. Reporting false positives per thousand messages means the unit is the message. Reporting resolution rate per hundred conversations means the unit is the conversation, the sample size is counted in conversations, and the report must say how many messages a conversation holds and how its label was chosen.

## Proportional allocation: the rare class draws zero

Stratified sampling splits the draw by class, source, language, difficulty. Once you have strata there is a default move called proportional allocation: if a class is 16.7% of the population, give it 16.7% of the sample. The move is correct for the big classes, zero for the rare one.

The fixture's distribution: billing, refund, delivery, account and product at 10 items each, "other" at 3, and 7 items outside the codebook entirely (the seven "can I pause my subscription" messages from Chapter 1). Draw 6 items for double-coding — one in ten — and proportional allocation expects:

| Stratum | Items | Share | Expected in a draw of 6 |
|---|---|---|---|
| billing | 10 | 16.7% | 1.0 |
| refund | 10 | 16.7% | 1.0 |
| delivery | 10 | 16.7% | 1.0 |
| account | 10 | 16.7% | 1.0 |
| product | 10 | 16.7% | 1.0 |
| other | 3 | 5.0% | 0.3 |
| coverage hole | 7 | 11.7% | 0.7 |

The seven numbers sum to 6.0. Read it as: each large class gets one item on average, "other" gets 0.3, coverage holes get 0.7. An expectation of 0.3 is not a thirty-percent chance of one item: it means seven draws out of ten contain none.

This is not hypothetical. The 0.870 in Chapter 11 was computed over 54 pairs, and the 6 blanks excluded from it all fall inside the 7 coverage holes. Had the same corpus been sampled proportionally at 6 items to estimate the abstention rate, the expectation would be 0.7 items — so every class's abstention rate would sit at 0 or at 1 forever. Neither is an estimate; one is "we drew none" and the other is "we drew only those".

The expensive version of the same bug: the class the model handles worst is usually the smallest class. Proportional allocation removes precisely the items that would expose it, and what remains gets carried by the big classes into a comfortable 0.87.

Source and language strata behave identically. The same class is harder in chat than in email; stratify by class alone and the draw is all email, so you report the email number. Difficulty needs a proxy computable before labelling: text length, presence of an order id, the historical escalation flag. What it must not be is the model's own confidence, because then "hard" is defined by the thing under test — the same anchoring problem Chapter 8 describes.

## Quotas: replace the proportion

The fix replaces the allocation rule, not the strata. Write it as a quota: at least 5 items per class; the double-coded set no larger than one tenth of the batch; the rare class outranks the proportion. That is Chapter 8's rule for the C arm, and it is a convention of this book, not a standard.

There is a defensible reason for the floor of five: below five items, "we fixed two" and "we broke two" are indistinguishable in the reading (Chapter 8). Chapter 11 supplies the counter-example — "other" scores κ 0.730, the lowest in the table, and it is low because only 3 items support it, not because the class is judged badly.

Quotas are not free. Six classes at five items is 30. If every class needs the ±0.10 precision from the next section, that is 60 per class and 360 for six. Stratification multiplies the bill by the number of strata, and that is the only honest way to quote it.

One further line belongs in the report: quota sampling changes the class mix inside the packet. "Other" is 5% of the population; in a 30-item packet of five per class it is 5/30, or 16.7%. Any pooled accuracy must then be reweighted to population shares (post-stratification) rather than averaged over the packet. A great many "overall 0.9" numbers are exactly this: an upweighted rare class plus a naive average over a packet whose proportions nobody checked.

## Hard negatives: half your negatives must look like positives

False positives can only come from negatives. If every negative differs from the positives on some surface feature, the model only has to learn that feature and the false-positive rate is zero. That is not a good model. That is a packet with no material for error.

This is the sampling cousin of the 1.000 precision in Chapter 1, and the same defect the packet leak audit watches for: the packet answering a question it was supposed to leave open. The difference is where the answer leaks — into a field, which `aam/packet.py`'s `audit()` rejects as a key-shaped leak (Chapter 8), or into the text.

Write the criterion as a number: more than half the negatives share at least one surface feature with a positive — the same brand, the same order-id format, the same word, the same sentence pattern. In executable form: in a negative pool of 43, at least 22 carry an order id.

The fixture lets you check this directly. Forty of the 60 items contain `ORD-####`: all ten billing, ten refund, ten delivery, ten product items. The ten account items, the three "other" items and the seven coverage holes do not. So "contains an order id" is a rule that splits 40 from 20 — and it cannot separate billing from refund. For a billing detector the negatives are the 43 labelled items that are not billing, and 30 of them (69.8%) carry an order id, sharing the surface feature with the positives. The fixture's negatives are therefore hard: a rule that only looks for an order id gains nothing on them.

Now make the negatives soft. Take the negatives entirely from the account class: none of them has an order id, the model learns "order id means billing", precision on the packet is 1.000, and after launch every refund item is a false positive. That is what "the false-positive rate goes to zero" means precisely: zero is a property of the packet, not of the system.

Operationally, hard negatives are not "draw another batch of negatives at random". Group the negative pool by surface feature first, then draw per group with a quota each, and record the grouping key in the draw record. Set the key before the draw, or nobody can later verify that those 30 items really share anything.

## The positive/negative mix

Precision is TP / (TP + FP). FP can only come from negatives; with no negatives FP is identically zero and precision is identically 1.000. That is an identity, not an achievement.

`negative_share` in `runs/demo/report.json` is 0.811: 43 of the 53 labelled items are not billing. This is a demonstration value on a synthetic fixture, not a measurement of any real system. It does not say the data is good. It says the packet at least gives a false positive somewhere to appear.

The opposite failure is real too. Ten positives give a recall that can only move in steps of 0.1, so one item is ten percentage points. Both directions need a quota. The rule in this book is at least as many negatives as positives, for one reason: the denominator of a false-positive rate is the negatives, and a denominator smaller than the numerator is not a rate anyone can use.

## The count is bought with width

Only now does "how many" become a question with an answer. For a half-width h around an assumed proportion p,

n = z² · p(1 − p) / h²

With z = 1.96 and p = 0.8: h = 0.10 gives 61.5, which rounds up to 62; h = 0.05 gives 246. The repository does not use the approximation. `metrics.size_for_halfwidth` starts at n = 4 and calls the Wilson interval until the half-width fits, returning 60 and 245 against the approximation's 62 and 246. The reason is width: Wilson's half-width carries a (1 + z²/n) factor, so at n = 60 it reads 0.0998 against Wald's 0.1012 — inside 0.10 versus outside, hence 60 versus 62; at ±0.05, 0.0499 against 0.0501, hence 245 versus 246. Pulling the centre toward 0.5 only skews the interval ([0.682, 0.882] at n = 60), never narrows it.

| Half-width h | Normal approx. n | Repository n | Wilson interval at that n |
|---|---|---|---|
| ±0.10 | 62 | 60 | [0.682, 0.882] |
| ±0.075 | 110 | 107 | [0.719, 0.868] |
| ±0.05 | 246 | 245 | [0.745, 0.845] |

A 60-item corpus cannot buy ±0.05. The demo's plan section says it outright: `245 items for a +/-0.05 interval (408.33% of this corpus)` — 4.08 copies of the corpus. What 60 items buy is ±0.10, since 60 is exactly the count for that band; and the interval that 54 pairs actually buy is [0.756, 0.936] — half-width 0.090, right inside that band — with the first decimal still undecided.

Three consequences travel with the number.

First, choose the width before the count. Choose the count first and you can only admit the width afterwards; choose the width first and you can still downgrade the claim when the budget is short, instead of printing 0.87 to three decimals.

Second, a per-class result carries a per-class n. At p = 0.8 with 10 items in a class, the Wilson interval is [0.490, 0.943], half-width 0.227 — two and a half times the pooled 0.090. A pooled interval over 60 items does not cover six class intervals; they are separate ledgers.

Third, when the corpus is smaller than the sample, the honest conclusion is that this is a census, not a sample. Labelling all 60 leaves no sampling error for those 60 — and the interval still exists, because it describes what a fresh batch from the same process would do, not whether this batch was big enough.

## Seed and id list

Two things make a draw replayable: the seed, and the rule that defines the strata.

`draw()` sorts by id before sampling and seeds a stream per stratum with `random.Random(f"{seed}:{name}")`. Two properties follow. The same seed over the same corpus returns the same ids regardless of file order. And adding a stratum does not reorder the others. The second matters more in practice, because strata always change.

Archive five things, and one missing item makes the draw unauditable: the seed, the quota table, the drawn id list, the codebook version, and the excluded id list. The first four prove what was drawn; the fifth proves what was not. Without it nobody can tell whether the sample was quietly swapped when a quota did not fit.

Format is unimportant — one json file and one command is enough: `{"seed": 20260311, "quotas": {...}, "ids": [...], "codebook": "v2", "excluded": [...]}`. What matters is that it answers the audit question: with the same seed, do you get the same ids? That takes thirty seconds and is the cheapest check in this chapter.

## Burned ids are never re-issued

Change the codebook and the old answers refer to old definitions, so they cannot be pooled with new ones. The second round therefore needs fresh items, and the fresh draw may not re-issue ids from the first: annotators remember what they judged, and a second sighting drifts toward the first answer (the anchoring problem, Chapter 8).

The sampler takes the burned set explicitly:

`draw(rows, quotas, key, seed, exclude=...)`

On overlap it raises `ValueError`. It does not skip the item and it does not substitute a replacement. The docstring gives the reason: silently swapping a fresh id for a burned one changes the strata you reported. That sentence belongs in the comments of any sampling script, because "skip duplicates" is every script's first instinct.

A quota larger than its pool fails the same way, with no approximately-right result. Both refusals print their exact text in the command section below.

`tests/test_sampling.py` pins four properties: same seed gives the same ids even when the input is reversed, a short stratum raises, burned ids are refused rather than replaced, and `plan` reports a width rather than a point. None of the four tests your data. All four test whether the sampler has started making decisions on your behalf.

## The command

```bash
env -u PYTHONPATH python3 -m aam.demo
python3 - <<'PY'
from aam import sampling

rows = [{"id": f"i{n:03d}", "class": "rare" if n < 10 else "common"} for n in range(40)]
first = sampling.draw(rows, {"rare": 4, "common": 6}, "class", seed=3)
print("draw", len(first), [r["id"] for r in first])
back = sampling.draw(list(reversed(rows)), {"rare": 4, "common": 6}, "class", seed=3)
print("reversed input, same ids:", [r["id"] for r in first] == [r["id"] for r in back])

try:
    sampling.draw(rows, {"rare": 4, "common": 6}, "class", seed=3, exclude=[r["id"] for r in first])
except ValueError as exc:
    print("burned:", exc)

try:
    sampling.draw(rows, {"rare": 11}, "class", seed=3)
except ValueError as exc:
    print("short:", exc)
PY
```

The section of the first command that opens with `== how many to double-code ==` is this chapter's headline: `245 items for a +/-0.05 interval (408.33% of this corpus)`. An `== acceptance ==` section follows it and belongs to Chapter 14; everything above feeds Chapter 11, and the `plan` field of `runs/demo/report.json` is the structured form of that section — `items` 245, `share_of_corpus` 4.083, `half_width` 0.0499.

The second command prints four lines:

```
draw 10 ['i000', 'i001', 'i003', 'i005', 'i016', 'i018', 'i022', 'i035', 'i036', 'i039']
reversed input, same ids: True
burned: stratum 'rare': 4 burned id(s) re-issued, e.g. ['i000', 'i001', 'i003']
short: stratum 'rare': asked 11, pool has 10
```

Forty toy items, two classes, ten drawn. The first line is the ids; the second shows that input order does not matter; the last two are two kinds of refusal. Delete all four and the argument still stands — they are a self-check, not evidence.

## What this chapter does not prove

A correct draw does not make labels correct. Stratification and quotas only guarantee that the sample covers the part of the data you are claiming about; they say nothing about whether two people can execute the codebook on those items. Hard negatives give a false positive somewhere to appear; they do not guarantee it is caught.

## Summary

1. Write the population — source, window, language, unit — before the count. Without that line every percentage is missing a subject.
2. The count is bought with width: at p = 0.8, ±0.10 is 60 items and ±0.05 is 245. On a 60-item corpus, ±0.05 is a claim on 408% of it.
3. Proportional allocation gives a 5% class an expectation of 0.3 items in a draw of six. A rare class is not under-sampled, it is never sampled; quotas multiply the bill by the number of strata.
4. Negatives must share surface features with positives — 30 of the fixture's 43 negatives carry an order id — or a zero false-positive rate is an identity, not a result.
5. Archive seed, quotas, ids, codebook version and the burned set. `draw(exclude=...)` raises on overlap instead of substituting.
