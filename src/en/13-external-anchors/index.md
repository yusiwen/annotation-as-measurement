<!-- status: draft -->

# Chapter 13 — External Anchors and Gold

> **Thesis**: truth has to come from outside the process. Aggregation produces a decision, not a truth.
>
> **Deliverable**: a four-level table of truth sources, each level with what it supports and what it cannot; the three assumptions behind majority vote; Dawid–Skene's real readings on three sheets plus the three places it breaks; the trigger for each of the three alarms; a stratified report; and one line of provenance that belongs on the dataset card.

## What this chapter is about

Chapter 11 left you with a number you can compute: two annotators agree on 54 items, raw agreement 0.870, kappa 0.842. That number says the codebook can be executed by two people. It does not say the labels are right.

The cheapest way to close that gap is aggregation: three people labelled it, take the majority; five, the mode. Fifteen lines of code, one label out. This chapter's claim is that aggregation produces a **decision**, not a truth — a decision takes its authority from the people who voted, a truth from outside the process, and on a report the two look identical: one accuracy figure, three decimals.

What follows: four levels of source, what majority vote assumes, where Dawid–Skene breaks, then the alarms and the provenance line.

Numbers below come from the `aggregate` block of `runs/demo/report.json` — demonstrations on a synthetic fixture — except in the stratification section, where the inputs are constructed.

## Four levels of truth source

There is exactly one ordering criterion: **can this source be manufactured inside your annotation process?** The higher up the list, the less it can.

**Level one: relations a registry declares about itself.** Registration numbers, shareholder registers, related-party filings, audit workpapers. What matters is not their authority but that they are **earlier than your process**: the record was filed in 2023, your model trained in 2025, your codebook written last week — and your pre-annotation cannot have touched them.

This level supports the strongest conclusion available: on these items, this relation, this snapshot date, what share of your labels matches the registered fact — **and it can be recomputed per language, region, or sector**, because the registry record carries those fields. Stratification needs no extra sampling design. What it cannot support: registries are also wrong, incomplete, and full of distinct entities sharing a name, so agreement with one cannot tell you whether two things are right or two are wrong. Nor does it care whether the relation you measured is the relation it recorded: the register records *who owns what*, you measured *whether these two names denote one entity*, and names matching is not quantities matching — the parenthesis in Chapter 14, alias resolution is not alignment.

**Level two: a consensus of adjudicating experts.** Disputed items go to someone who rules on them, blind to the other adjudicators, with the disagreements and the rule written down. This supports: the criterion was executed independently by three people **on the disputed set**, with a measured convergence rate and a record of which items took more than one round. It does not support correctness — adjudication is a vote, and a vote yields a decision. A quieter defect: the disputed set is not a sample of your population; it holds only what people disagreed about, so an accuracy here describes the hardest slice.

**Level three: a second independent annotator.** One person labels, another labels blind. This supports what Chapter 11 measured: the codebook can be executed by a second person, at this agreement, over this interval. Not correctness: Chapter 1 showed two people can be wrong together and wrong the same way.

**Level four: the author's own labels.** In this repository that is the whole of it: the gold is an answer key generated at preset accuracies. Its only use is demonstrating machinery — the one conclusion it supports is "on data I built myself, this code produces the numbers I expected". On a real system it produces no evidence.

One more kind sits outside the table, routinely mistaken for level one: **labels a human "confirmed" after seeing model output**. The confirmation happens after the model's answer is on screen, so the judgement is anchored (Chapter 8). High agreement there is evidence of anchoring, not independence — and it is not in the table because its truth comes from inside the process.

## What majority vote assumes

`majority()` is a dozen lines: take the most-voted label per item, and when two labels tie return `None` with `tie` set true rather than breaking the tie silently. It assumes three things: one stated, two hidden.

Stated: **every annotator is equally reliable.** Hidden: **their errors are uncorrelated**, and **everyone shares one label space** — no annotator holds a class the others lack.

Break the first and you can compute the damage: three annotators at 0.70, 0.70, 0.90, the first two both wrong on the order of 9% of items under independence (arithmetic, not a measurement). For the majority to be wrong the third must be wrong **on the same class** — no longer a probability question but a question about correlated error. The other two assumptions are what bite: three people sharing one codebook and one coverage hole take their direction of error from the codebook, and "independent" becomes a fiction.

The fixture carries a direct trace of this. Seven of the 60 items ask whether a subscription can be paused, and codebook v1 has no class for that. B abstains on six of them (q054–q059) with an `uncovered` reason and forces a `billing` label onto the seventh, q060; A and C abstain on none, force the nearest class on all seven, and differ every single time (Chapter 11). Two people forced to lie do not tell the same lie. Now put a third person in who also forces a label, using the same rule A used — pick whichever class looks closest — and the majority returns a confident wrong answer with a healthy agreement rate beside it.

So the majority being wrong together is not bad luck; it is what **correlated error** produces. Detecting it needs no new data, only one question: could these three people's errors share a source — the same codebook, the same training session, the same pre-annotation model?

Ties leave their own trace: majority vote ties on two of the 53 labelled items (q018, q050) and `majority()` returns `None` for both. Not a failure — the function reporting honestly that no decision exists. Any implementation that breaks ties by list order decides for you without telling you.

## Dawid–Skene estimates reliability, not truth

The first assumption can be relaxed: estimate reliability instead of assuming it. Dawid–Skene (DS) does that as an EM — the E step computes each item's posterior from the current per-rater confusion matrices, the M step re-estimates those from the posteriors. The version in `aam/truth.py` runs 60 iterations at `strength=0.05`.

The readings are in the `aggregate` block of `runs/demo/report.json`:

| Quantity | Reading |
|---|---|
| DS estimates for r0 / r1 / r2 | 0.936 / 0.900 / 0.794 |
| Accuracies injected by the generator (Appendix D) | 0.90 / 0.85 / 0.80 |
| Measured accuracy against gold | 0.943 / 0.906 / 0.857 |
| DS prediction accuracy | 0.962 (51/53) |
| Majority vote accuracy | 1.000 (51/51, 2 ties) |

Start with rows one and three. DS never saw the gold; it ate three sheets and produced 0.936/0.900/0.794 against 0.943/0.906/0.857 measured — the third over 49 items, because `compare` skipped four unexplained blanks (Chapter 11's denominator problem again). The first two differ by 0.007 and 0.006, the third by 0.063; against row two, the design target, all three land within 0.05. That correspondence is not evidence: it is a calibration run on a fixture whose answer you already had, saying the code is not miswritten, not that DS will be accurate on your data.

Then the three places it breaks.

**One: the smoothing strength decides which way the estimates shrink.** `strength` is a prior count per cell, there so that a (vote, truth) pair never observed does not become probability zero. It is also a shrinkage term. Same function, same data, only `strength` changed:

| strength | r0 | r1 | r2 |
|---|---|---|---|
| 0.05 (default) | 0.936 | 0.900 | 0.794 |
| 0.5 | 0.761 | 0.724 | 0.647 |
| 1.0 | 0.627 | 0.606 | 0.544 |

None of those rows is hand-copied: the demo prints them as a single line on every run, and the second line below is the reading the next paragraph needs.

```console
$ env -u PYTHONPATH python3 -m aam.run demo | grep -E 'smoothing|over all 60'
  smoothing (the prior is not free): 0.05 -> r0 0.936 r1 0.900 r2 0.794  0.50 -> r0 0.761 r1 0.724 r2 0.647  1.00 -> r0 0.627 r1 0.606 r2 0.544
  over all 60 items (holes included) {'r0': 0.835, 'r1': 0.902, 'r2': 0.784}  -- the order flips: DS is fitting the seven items nobody could code
```

From 0.05 to 1.0 the three raters lose 0.309, 0.294 and 0.250 — about a third for the strongest (0.936 → 0.627). The ordering survives here; every absolute value collapses. The docstring says so: a prior of 1.0 shrinks each estimate by about a third, a property of the estimator and not a bug. So when a report says "DS puts this annotator at 0.63", ask whether someone raised the smoothing, not how good the annotator is.

**Two: with two raters it is not identifiable.** EM depends on being able to separate people's error patterns. Two raters do not leave enough degrees of freedom: run DS on A and B alone and it returns 0.915 and 0.919, against 0.943 and 0.906 measured. It sees two people who differ from each other by a moderate amount and parks both near 0.917; which one is better is not recoverable. With three raters it does separate them (0.936, 0.900, 0.794 — correct order, over the 53 items that have a truth) while still flattening the gaps. This is the measured form of the docstring's "with two raters it mostly re-derives their agreement": with two, it recomputes the agreement under a new name.

**That order arrives with a denominator, and the denominator is not optional.** Count the seven items nobody could code (all 60) and the same DS returns the second line above: r0 0.835, r1 0.902, r2 0.784 — the order flips. That is not noise but a mechanism: DS takes an argmax on every item, including the seven no class can hold, so there it fits the noise three raters invented rather than their reliability, and the shape of that noise makes one confusion matrix look cleanest. "DS can tell who is more reliable" therefore holds on the items somebody could code, not on the whole set. Quote the n beside the DS column.

**Three: its denominator is not majority vote's, so the two figures are not comparable.** DS labels all 53 items with a truth (argmax of the posterior) and scores 51/53 = 0.962. Majority vote has a strict majority on only 51, and scores 51/51 = 1.000. DS's two errors are on exactly the items where the majority had no answer: q018 (gold refund, DS says other) and q050 (gold product, DS says other). So "majority 1.000, DS 0.962" does not mean majority vote wins. It means the majority declined to answer two items and was right on every item it answered, while DS answered everything and lost two bets.

**And the point of the section: DS does not produce truth.** Its assumption is that, given the truth, raters err independently; if three sheets share a codebook's error, that assumption is false and DS cannot detect it — the shared error reads as consensus, and the more consistent it is, the more confident the posterior. DS outputs the most self-consistent labels available *without an external anchor*, which is a different object from the correct set: it turns "all three judged it this way" into "here is how reliable each is", and the half that does not convert is the truth.

## The three alarms

The bottom of `aam/truth.py` holds three functions, each returning a sentence or `None`. None of them decides right from wrong. Each decides whether the shape of a number matches a known shape of fake evidence.

```python
from aam import truth

print(truth.alarm_perfect(1.000))
print(truth.alarm_not_independent(0.943, 0.870))
print(truth.alarm_pooled_masks_strata(0.750, {"latin": 0.980, "cyrillic": 0.020}))
print(truth.alarm_pooled_masks_strata(0.750, {"latin": 0.880, "cyrillic": 0.620}))
```

Four lines out:

```
accuracy is exactly 1.000: the gold set is almost certainly a copy of the judged system's output
one rater agrees with the system (0.943) more than two raters agree with each other (0.870): the set is not independent
pooled 0.750 averages strata from 0.020 to 0.980; report the strata, not the mean
None
```

**`alarm_perfect(accuracy)`** fires at 0.9999 or above. It catches one shape of fake evidence, and that shape accounts for most of this book's cases: the gold set *is* the judged system's output. The threshold is hard, so it misses 0.998: a gold that copied half the items lands in the 0.9s and passes quietly. Its value: nearly free, one comparison, no extra data, easy to make a CI gate.

**`alarm_not_independent(single_vs_system, between_raters)`** fires when one rater agrees with the system more than two raters agree with each other. It catches a different shape: the "expert gold" turns out to be the person who wrote the codebook, or who took part in the pre-annotation. If one person's fit to the system exceeds two people's fit to each other, that person is endorsing the system, not measuring it. The call above passes A's 0.943 against gold and A-vs-B's 0.870 — borrowing the fixture's answer key as a stand-in for the system, whose printed sentence keeps the parameter name `single_vs_system`; in real use both sides come from the same judged system. Its false positive is legitimate too: a system genuinely better than its annotators fires it. So it is a prompt to explain, not a verdict that the data is invalid.

**`alarm_pooled_masks_strata(pooled, strata)`** fires when the strata spread is at least 0.3 and the low stratum is under 0.5 while the high one is at least 0.5. It catches a pooled figure averaging a working stratum with a dead one. The fourth call stays quiet: 0.880 and 0.620 are 0.26 apart, under the threshold — and the 0.62 stratum is already unusable. The threshold is hard, so this is a tripwire, not coverage.

Back to the 1.000 Chapter 1 planted. Majority vote scores exactly 1.000 against the fixture's gold and `alarm_perfect` fires in the right place: the gold was generated from consensus, so a vote is bound to reproduce it. That 1.000 is not "three annotators did well" but the reading for "this fixture has no external anchor" — the alarm fires where the defect is.

## Strata: one pooled number covering two

A constructed example, not readings from a real system. A cross-source entity alignment task: 3650 Latin-script entity pairs with 3577 correct, 1150 Cyrillic-script pairs with 23 correct. The strata are 0.98 and 0.02; pooled, (3577 + 23) / 4800 = 0.750.

The report says "accuracy 0.750", and a reader takes it as three-quarters usable. What happened is that the main language is near perfect and the other is effectively absent — 23 right out of 1150. The 0.750 holds in neither stratum; it is what weighting by item count produces, and the weighting erased the 0.02. Note how gentle that is: no step is wrong, every step is compliant.

`alarm_pooled_masks_strata` was written for exactly this shape. But the response is not to wait for it — waiting means computing the strata, then the pooled figure, then discovering the pooled figure is unusable. Reverse it: **report strata by default, and pool only after the strata prove close enough, with that proof on the page.**

The stratification dimension is not a free choice: it must have existed before annotation — language, source, region, batch, class. A dimension inferred from the labels ("stratify by difficulty") folds the effect into the explanation; that is post-hoc attribution, not stratification.

## Provenance on the dataset card

Chapter 1 said every fix in this book has the same shape: turn the missing column into a required field. This chapter's column is provenance — who supplied the truth, over how many items, measuring which relation.

The dataset card needs one parseable line, not a paragraph:

```
gold: <source: registry|adjudicated|second-rater|self> · <who> · n=<n> · relation=<which relation> · snapshot=<date>
```

Each of the three fields fails in its own way.

**Who supplied it.** "Experts" is not enough. Write who, and independent of which step. One of the acceptance checks in Chapter 14 is literally `gold provenance named`, and the lowest grade it accepts reads `self-authored synthetic fixture` — which must be followed by `demonstrates mechanics, measures nothing about a real system`. With it, a reader knows the numbers cannot serve as evidence; without it, one assumes they measure something.

**How many, covering what.** n is the denominator and also the smallest stratum. In the Cyrillic stratum above, 23/1150 has a 95% interval of [0.013, 0.030]; writing "0.02" turns an interval 0.017 wide into a point — the smaller the stratum, the more fictitious the point.

**Which relation.** The field most often skipped. On the same entities, "are these two names one thing" (alias resolution) and "are these two records one thing across sources" (alignment) are different relations: the first can take its truth from a registry, the second usually needs a person working across sources — different truth sources, so the accuracies are not interchangeable.

Then the hard rule: **with no external anchor, write "unmeasured"** — not "not reported", not "to be added", and it does not count as a pass. Of the four levels this repository has only the fourth: the fixture's gold is author-labelled at preset accuracies (Appendix D). The first three read zero here — not a bad measurement, but the absence of one.

## What this chapter does not prove

What it establishes: aggregation is a decision, and the three alarms fire on the inputs given. Not the correctness of any real gold set: there is no external anchor and no adjudication here, and DS's 0.936/0.900/0.794 are demonstration readings on a synthetic fixture, not something you can carry to your own data.

## Summary

1. Truth comes from outside the process: registry-declared structure beats adjudicated consensus, which beats a second independent rater, which beats the author's own labels. The test is whether the source can be manufactured inside your annotation run.
2. Majority vote assumes equal reliability, uncorrelated errors and one shared label space. The majority being wrong together is what correlated error looks like, not bad luck.
3. DS estimates relative reliability: smoothing can shrink the whole set by about a third (0.936 → 0.627), two raters make it unidentifiable, counting the seven holes in the denominator reverses the order, and it never produces truth — a shared codebook error reads as consensus.
4. The three alarms are tripwires, not measurements. 1.000, inverted independence and a pooled figure covering its strata each need a column on the report before anyone asks.
5. Provenance — who, how many, which relation — has to be on the dataset card, or the accuracy is unusable. With no external anchor, the word is "unmeasured".
