<!-- status: draft -->

# Chapter 13 — External Anchors and Gold

> **Thesis**: truth has to come from outside the process. Aggregation produces a decision, not a truth.
>
> **Deliverable**: a four-level table of truth sources, each level with what it supports and what it cannot; the three assumptions behind majority vote; Dawid–Skene's real readings on three sheets plus the three places it breaks; the trigger for each of the three alarms; a stratified report; and one line of provenance that belongs on the dataset card.

## What this chapter is about

Chapter 11 left you with a number you can compute: two annotators agree on 54 items, raw agreement 0.870, kappa 0.842. That number says the codebook can be executed by two people. It does not say the labels are right.

The cheapest way to close that gap is aggregation. Three people labelled it, so take the majority; five people labelled it, take the mode. Fifteen lines of code, one label out. The claim of this chapter is that the output of aggregation is a **decision**, not a truth. A decision takes its authority from the people who voted; a truth takes its authority from outside the process. On a report the two look identical — one accuracy figure, three decimals.

What follows: four levels of source, then what majority vote assumes, then where Dawid–Skene breaks, then the three alarms and the provenance line.

Numbers below come from the `aggregate` block of `runs/demo/report.json` — mechanism demonstrations on a synthetic fixture — except in the stratification section, where the inputs are constructed and labelled.

## Four levels of truth source

There is exactly one ordering criterion: **can this source be manufactured inside your annotation process?** The higher up the list, the less it can.

**Level one: relations a registry declares about itself.** Registration numbers, shareholder registers, related-party filings, audit workpapers. What matters about these is not their authority, it is that they are **earlier than your process**: the record was filed in 2023, your model was trained in 2025, your codebook was written last week. Nor can your pre-annotation have touched them.

This level supports the strongest conclusion available: on these items, this relation, this snapshot date, what share of your labels matches the registered fact — **and it can be recomputed per language, region, or sector**, because the registry record carries those fields. Stratification needs no extra sampling design. What it cannot support: registries are also wrong, also incomplete, also full of distinct entities sharing a name. When you agree with one, you cannot tell whether two things are right or two things are wrong. Nor does it care whether the relation you measured is the relation it recorded. The register records *who owns what*; you measured *whether these two names denote one entity*. Names matching is not quantities matching — this is the parenthesis in Chapter 14, alias resolution is not alignment.

**Level two: a consensus of adjudicating experts.** Disputed items go to someone who rules on them, blind to the other adjudicators, with the disagreements and the rule written down. This supports: the criterion was executed independently by three people **on the disputed set**, with a measured convergence rate and a record of which items took more than one round. It does not support correctness — adjudication is a vote, and a vote yields a decision. A quieter defect: the disputed set is not a sample of your population. It holds only the items people disagreed about, so an accuracy computed here describes the hardest slice and extrapolates nowhere.

**Level three: a second independent annotator.** One person labels, another labels blind. This supports exactly what Chapter 11 measured: the codebook can be executed by a second person, at this agreement, over this interval. It does not support correctness: Chapter 1 showed the mechanism, two people can be wrong together and wrong the same way.

**Level four: the author's own labels.** In this repository that is the whole of it: the gold is an answer key the author generated at preset accuracies. Its only use is demonstrating machinery. The one conclusion it supports is "on data I built myself, where I knew the answer, this code produces the numbers I expected". On a real system it produces no evidence.

One more kind sits outside the table and needs naming, because it is routinely mistaken for level one: **labels a human "confirmed" after seeing model output**. The confirmation happens after the model's answer is on screen, so the judgement is anchored (Chapter 8). High agreement there is evidence of anchoring, not of independence. It is not in the table because its truth comes from inside the process.

## What majority vote assumes

`majority()` is a dozen lines: take the most-voted label per item, and when two labels tie return `None` with `tie` set true rather than breaking the tie silently. It assumes three things. One is stated; two are hidden.

Stated: **every annotator is equally reliable.** Hidden: **their errors are uncorrelated**, and **everyone shares one label space** — no annotator holds a class the others lack.

Break the first and you can compute the damage. Three annotators at 0.70, 0.70, 0.90: under independence the first two are both wrong on the order of 9% of items (arithmetic, not a measurement). But for the majority to be wrong the third has to be wrong **on the same class**, and that is no longer a probability question — it is a question about correlated error. Breaking the other two assumptions is what bites: three people sharing one codebook and one coverage hole have their direction of error set by the codebook, not the data, and "independent" becomes a fiction.

The fixture carries a direct trace of this. Seven of the 60 items ask whether a subscription can be paused, and codebook v1 has no class for that. B abstains on six of them with an `uncovered` reason; A and C both force the nearest class, and on those six items A and C differ every single time (Chapter 11). Two people forced to lie do not tell the same lie. Now put a third person in who also forces a label, using the same rule A used — pick whichever class looks closest — and the majority returns a confident wrong answer with a healthy agreement rate beside it.

So the majority being wrong together is not bad luck. It is what **correlated error** produces. You do not need new data to detect it; you need one question: could these three people's errors have a common source — the same codebook, the same training session, the same pre-annotation model?

Ties leave their own trace. Majority vote ties on two of the 53 labelled items (q018, q050), and `majority()` returns `None` for both. That is not a failure. It is the function reporting honestly that no decision exists here. Any implementation that breaks ties by list order is making a decision on your behalf and not telling you.

## Dawid–Skene estimates reliability, not truth

The first assumption can be relaxed: stop assuming equal reliability and estimate it. Dawid–Skene (DS) does exactly that, as an EM — the E step computes each item's posterior from the current per-rater confusion matrices, the M step re-estimates those matrices from the posteriors, for a few dozen rounds. The version in `aam/truth.py` runs 60 iterations at `strength=0.05`.

The real readings are in the `aggregate` block of `runs/demo/report.json`:

| Quantity | Reading |
|---|---|
| DS estimates for r0 / r1 / r2 | 0.936 / 0.900 / 0.794 |
| Accuracies injected by the generator (Appendix D) | 0.90 / 0.85 / 0.80 |
| Measured accuracy against gold | 0.943 / 0.906 / 0.857 |
| DS prediction accuracy | 0.962 (51/53) |
| Majority vote accuracy | 1.000 (51/51, 2 ties) |

Start with rows one and three. DS never saw the gold; it ate three annotation sheets and produced 0.936/0.900/0.794, against 0.943/0.906/0.857 measured — the third figure over 49 items, because `compare` skipped four unexplained blanks, Chapter 11's denominator problem reappearing in this column. The first two differ by 0.007 and 0.006, the third by 0.063. Against row two, the design target, all three land within 0.05. That correspondence is not evidence of anything. It is a calibration run on a fixture whose answer you already had: it says the code is not miswritten, not that DS will be accurate on your data.

Then the three places it breaks.

**One: the smoothing strength decides which way the estimates shrink.** `strength` is a prior count per cell, there so that a (vote, truth) pair never observed does not become probability zero. It is also a shrinkage term. Same function, same data, only `strength` changed:

| strength | r0 | r1 | r2 |
|---|---|---|---|
| 0.05 (default) | 0.936 | 0.900 | 0.794 |
| 0.5 | 0.761 | 0.724 | 0.647 |
| 1.0 | 0.627 | 0.606 | 0.544 |

From 0.05 to 1.0 the three raters lose 0.309, 0.294 and 0.250 — roughly a quarter each. The ordering survives; every absolute value collapses. The docstring says so outright: a prior of 1.0 shrinks every accuracy estimate by about a quarter, and that is a property of the estimator, not a bug. So when a report says "DS puts this annotator at 0.63", the first question is not how good the annotator is. It is whether someone raised the smoothing during initialisation.

**Two: with two raters it is not identifiable.** EM depends on being able to separate people's error patterns. Two raters do not leave enough degrees of freedom: run DS on A and B alone and it returns 0.915 and 0.919, against 0.943 and 0.906 measured. It sees two people who differ from each other by a moderate amount and parks both near 0.917; which one is better is not recoverable. With three raters it does separate them (0.936, 0.900, 0.794 — correct order) while still flattening the gaps. This is the measured form of the docstring's "with two raters it mostly re-derives their agreement": with two, it recomputes the agreement under a new name.

**Three: its denominator is not majority vote's, so the two figures are not comparable.** DS has to label all 53 items (argmax of the posterior) and scores 51/53 = 0.962. Majority vote has a strict majority on only 51, and scores 51/51 = 1.000. DS's two errors are on exactly the items where the majority had no answer: q018 (gold refund, DS says other) and q050 (gold product, DS says other). So "majority 1.000, DS 0.962" does not mean majority vote wins. It means the majority declined to answer two items and was right on every item it answered, while DS answered everything and lost two bets.

**And the point of the section: DS does not produce truth.** Its core assumption is that, conditional on the truth, raters err independently. If three sheets share a codebook's error, that assumption is false and DS cannot detect it: the shared error reads as consensus, and the more consistent it is, the more confident the posterior. What DS outputs is the most self-consistent set of labels available *in the absence of an external anchor*. That is a different object from the correct set. It converts "all three judged it this way" into "here is how reliable each of them is"; the half that does not convert is the truth.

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

**`alarm_perfect(accuracy)`** fires at 0.9999 or above. It catches one shape of fake evidence, and that shape accounts for most of this book's cases: the gold set *is* the judged system's output. The test is a hard threshold, so it misses 0.998 — a gold that copied half the items lands in the 0.9s and passes quietly. Its value: nearly free, one comparison, no extra data, easy to make a hard CI gate.

**`alarm_not_independent(single_vs_system, between_raters)`** fires when one rater agrees with the system more than two raters agree with each other. It catches a different shape: the "expert gold" turns out to be the person who wrote the codebook, or who took part in the pre-annotation. If one person's fit to the system exceeds two people's fit to each other, that person is endorsing the system, not measuring it. The call above passes A's 0.943 against gold and A-vs-B's 0.870; note the gold there is the fixture's answer key, so the call demonstrates the trigger rather than judging a real system. Its false positive is legitimate too: if the system really is better than the annotators, it fires as well. So it is a prompt to explain, not a verdict that the data is invalid.

**`alarm_pooled_masks_strata(pooled, strata)`** fires when the strata spread is at least 0.3 and the low stratum is under 0.5 while the high one is at least 0.5. It catches a pooled figure averaging a working stratum with a dead one. The fourth call stays quiet: 0.880 and 0.620 are 0.26 apart, under the threshold — and the 0.62 stratum is already unusable. The threshold is a hard number, so this is a tripwire, not coverage.

Back to the 1.000 that Chapter 1 planted. Majority vote scores exactly 1.000 against the fixture's gold, and `alarm_perfect` fires in precisely the right place: the fixture's gold was generated from consensus, so a vote is bound to reproduce it. The 1.000 is not "three annotators did well". It is the reading for "this fixture has no external anchor". The alarm fires where the defect is.

## Strata: one pooled number covering two

A constructed example, not readings from a real system. A cross-source entity alignment task: 3650 Latin-script entity pairs with 3577 correct, 1150 Cyrillic-script pairs with 23 correct. The strata are 0.98 and 0.02; pooled, (3577 + 23) / 4800 = 0.750.

The report says "accuracy 0.750", and a reader takes it to mean the system is three-quarters usable. What actually happened is that the main language is near perfect and the other language is effectively absent — 23 right out of 1150. The 0.750 holds in neither stratum. It is what weighting by item count produces, and the weighting is what erased the 0.02. Note how gentle the erasure is: no single step is wrong, every step is compliant.

`alarm_pooled_masks_strata` was written for exactly this shape. But the correct response is not to wait for it. Waiting means you compute the strata, then the pooled figure, then discover the pooled figure is unusable. Reverse it: **report strata by default, and pool only after the strata prove close enough, with that proof on the page.**

The stratification dimension is not a free choice. It has to be a dimension that existed before annotation: language, source, region, batch, class. A dimension inferred from the labels ("stratify by difficulty") folds the effect into the explanation — that is post-hoc attribution, not stratification.

## Provenance on the dataset card

Chapter 1 said every fix in this book has the same shape: turn the missing column into a required field. This chapter's column is provenance — who supplied the truth, over how many items, measuring which relation.

The dataset card needs one parseable line, not a paragraph:

```
gold: <source: registry|adjudicated|second-rater|self> · <who> · n=<n> · relation=<which relation> · snapshot=<date>
```

Each of the three fields fails in its own way.

**Who supplied it.** "Experts" is not enough. Write who, and independent of which step. One of the acceptance checks in Chapter 14 is literally `gold provenance named`, and the lowest grade it accepts reads `self-authored synthetic fixture` — which must be followed by `demonstrates mechanics, measures nothing about a real system`. With that clause, a reader knows the numbers cannot serve as evidence. Without it, a reader assumes they measure something.

**How many, covering what.** n is the denominator and also the smallest stratum. In the Cyrillic stratum above, 23/1150 has a 95% interval of [0.013, 0.030]; writing "0.02" turns an interval 0.017 wide into a point. The smaller the stratum, the more fictitious the point.

**Which relation.** The field most often skipped. On the same entities, "are these two names one thing" (alias resolution) and "are these two records one thing across sources" (alignment) are different relations: the first can take its truth from a registry, the second usually needs a person working across sources. Different truth sources, so the two accuracies are not interchangeable.

Then the hard rule. **When there is no external anchor, write "unmeasured".** Not "not reported", not "to be added" — unmeasured, and it does not count as a pass. Of this chapter's four levels, this repository has only the fourth: the fixture's gold is author-labelled, and Appendix D states it was generated at preset accuracies. The first three levels read zero here — not a measurement that came out badly, but the absence of a measurement.

## What this chapter does not prove

What it establishes: aggregation is a decision, and the three alarms fire on the inputs given. It does not establish the correctness of any real gold set: this repository holds no external anchor and no expert adjudication, and DS's 0.936/0.900/0.794 are demonstration readings on a synthetic fixture generated at preset accuracies, not something you can carry to your own data.

## Summary

1. Truth comes from outside the process: registry-declared structure beats adjudicated consensus, which beats a second independent rater, which beats the author's own labels. The test is whether the source can be manufactured inside your annotation run.
2. Majority vote assumes equal reliability, uncorrelated errors and one shared label space. The majority being wrong together is what correlated error looks like, not bad luck.
3. DS estimates relative reliability: smoothing can shrink the whole set by about a quarter, two raters make it unidentifiable, and it never produces truth — a shared codebook error reads as consensus.
4. The three alarms are tripwires, not measurements. 1.000, inverted independence and a pooled figure covering its strata each need a column on the report before anyone asks.
5. Provenance — who, how many, which relation — has to be on the dataset card, or the accuracy is unusable. With no external anchor, the word is "unmeasured".
