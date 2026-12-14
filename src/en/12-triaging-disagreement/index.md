<!-- status: outline -->

# Chapter 12 — Triaging Disagreement

> **Thesis**: A low score is a diagnosis: too many abstentions means check coverage, many label conflicts means write precedence. Only the third bucket is an ambiguous definition.

## What this chapter is about

Replacing "be more careful" with three pointed edits.

## Key points

1. **Three buckets**: no class fits (coverage hole), a class exists but was missed (instruction defect), genuinely ambiguous (definition defect).
2. **An abstention carries a code**: a bare null cannot be counted afterwards, only reread item by item.
3. **A coverage hole becomes a candidate class**: group the "no class fits" items by theme; enough of them is a new class.
4. **Redraw after a fix**: scoring the same items again is a calibration round, not a blind one; the old items go on the exclude list.
5. **The deliverable of a round is rules**: three to five precedence sentences beat one coefficient.
6. **A codebook change moves the historical data**: either relabel, or state the version on the dataset card.

## Lab

`python3 -m aam.run triage data/fixture/round-1` — 6 abstentions carry `uncovered`, 4 carry nothing, which is exactly what acceptance refuses.

## What this chapter does not prove

Agreement measured after the rewrite cannot be used to support a conclusion drawn before it.
