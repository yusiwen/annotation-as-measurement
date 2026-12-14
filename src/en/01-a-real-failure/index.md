<!-- status: outline -->

# Chapter 1 — A Real Failure

> **Thesis**: Five flattering numbers can all be true of a layer that does nothing. The common defect in annotation reporting is not a lie — it is self-certification.

## What this chapter is about

Why the book opens with a failure, and why "it looks great" is an occupational disease here.

## Key points

1. **30% of 591 papers fall short**: Klie et al. (*Computational Linguistics* 50(3), 2024) hand-audited 591 papers that introduce text datasets and judged the quality management of 30% to be only subpar. The two most frequent errors were misuse of agreement coefficients and miscalculated annotation error rates. People publishing in top venues get these two wrong.
2. **Precision of exactly 1.000**: use the system's own output as gold, then score the system against it. A tautology, not a measurement.
3. **Every injected fault caught**: the faults were generated as the complement of the constraints. A key built to fit the lock opens it every time.
4. **High agreement is not correctness**: when 45 of 50 items share one class, raw agreement is 0.900, Cohen's kappa is 0.474, and AC1 is 0.893 on the same table. All three numbers are true.
5. **Blanks can be scored as agreement**: two raters each skip half the items, the same half, and a naive scorer reports 1.000.
6. This book accepts three forms of evidence only: an external anchor, blind agreement, or a gain on an independent held-out set. Everything else is narration.

## Lab

`python3 -m aam.run demo` — seven numbers in one report; find the ones that certify themselves.

## What this chapter does not prove

It gives no per-item price. Cost varies by task, language and expertise by one to two orders of magnitude, so any single figure is fiction.
