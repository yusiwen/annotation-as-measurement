<!-- status: outline -->

# Chapter 13 — External Anchors and Gold

> **Thesis**: Truth has to come from outside the process. Aggregation produces a decision, not a truth.

## What this chapter is about

Why majority vote is a decision and not an answer.

## Key points

1. **Rank the sources**: relations a registry declares > a consensus of adjudicating experts > a second independent rater > the author's own labels.
2. **What majority vote assumes**: every rater is equally reliable. When that fails, the majority can be wrong together.
3. **The limit of Dawid–Skene**: it estimates per-rater reliability, but with few raters and small n it mostly recomputes agreement. On the running case it estimates 0.936/0.900/0.794 against true 0.90/0.85/0.80.
4. **The 1.000 alarm**: when the aggregate matches the gold exactly, suspect that the gold is the aggregate.
5. **The independence alarm**: one rater agreeing with the system more than two raters agree with each other means the gold is not independent.
6. **Stratify the report**: a pooled number averages a working stratum with a dead one.
7. **Provenance on the dataset card**: who produced the truth, over how many items, measuring which relation (alias resolution is not cross-source alignment).
8. **Unmeasured is written as unmeasured**: never as passed.

## Lab

In `python3 -m aam.run demo`, majority vote scores 1.000 and the alarm fires — because the fixture's "truth" is consensus itself. That is the defect the probe exists to catch.

## What this chapter does not prove

Without an external anchor, any accuracy figure is self-certification.
