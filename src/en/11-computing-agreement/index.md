<!-- status: outline -->

# Chapter 11 — Computing Agreement

> **Thesis**: A coefficient is a product of its denominator. Report raw agreement and the abstention count first, then the coefficient, then which rows it excluded.

## What this chapter is about

A 2×2 table worked by hand, and only then the question of when to change coefficient.

## Key points

1. **Work one 2×2 by hand**: po, pe, kappa = (po−pe)/(1−pe). Once by hand, and every later number has a floor under it.
2. **Exclude blanks and print how many**: excluding is a preference, so the count belongs next to the number.
3. **The paradox**: with concentrated classes, po=0.900, kappa=0.474 and AC1=0.893. Low kappa is not the same as people disagreeing.
4. **When alpha is mandatory**: missing ratings, more than two raters, multi-valued labels. Alpha is built for missingness.
5. **Fleiss needs completeness**: one missing rating drops the whole item; when that drop is large, report alpha instead.
6. **Report an interval**: 0.870 over 54 pairs has a 95% interval of [0.756, 0.936]. Without it you are reporting false precision.
7. **Report per class**: the pooled number is held up by the big classes while a small one can sit near zero.
8. **Alpha(A,B) and alpha(3 raters) are not comparable**: 0.845 versus 0.695 differs because of the denominator (whether the seven coverage-hole items are in), not because the raters changed standard.

## Lab

`python3 -m aam.run agree data/fixture/round-1`; hand-computed cases live in `tests/test_metrics.py`.

## What this chapter does not prove

A coefficient does not measure whether labels are right. It measures whether two people read one definition.
