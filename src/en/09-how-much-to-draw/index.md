<!-- status: outline -->

# Chapter 9 — How Much to Draw

> **Thesis**: Sample size is not a feeling, it is an interval width. Stratification and hard negatives decide whether that number can stand for the thing you want to talk about.

## What this chapter is about

Why "let us label 100 and see" is the most expensive opening move.

## Key points

1. **Population and unit**: say what the corpus is (sources, time window, language) before drawing, or the sample represents only itself.
2. **Stratify**: by class, source, language, difficulty. Draw in population proportions and the rare class is never checked.
3. **Hard negatives**: half the negatives should share a surface feature with a positive (same brand, same word), or the false-positive rate goes to zero by construction.
4. **Positive/negative mix**: an all-positive packet cannot show a false positive.
5. **Width sets the count**: at p=0.8, ±0.10 needs ~62 items and ±0.05 needs ~245. A 60-item corpus cannot buy ±0.05.
6. **Archive the seed and the id list**: a draw that cannot be re-issued cannot be audited.
7. **Burned ids are never re-issued**: a revised codebook needs fresh items, and the sampler must take an exclude list.

## Lab

`python3 -m aam.sampling.plan(60, 0.05)` — 245 items, 408% of this corpus. That is what "tight interval on a small corpus" actually means.

## What this chapter does not prove

A correct draw does not make labels correct, and stratification does not fix an ambiguous definition.
