<!-- status: draft -->

# Appendix B — The template pack

> **Thesis**: A template earns its place by what it leaves blank. The cell you cannot fill is the decision you have not made.
>
> **What this appendix delivers**: when each of the five templates is used, which cells are mandatory, and the number you get when one is filled in wrongly.

## When each template is used

The templates themselves live in `docs/templates/`, five Markdown files to copy and rename. This page is about using them.

| Template | When | Leave it unfilled and |
|---|---|---|
| `codebook-card.md` | while writing the codebook (Ch. 4, 5, 7) | the criterion stays in someone's head; the coefficient still computes, but it computes two people's instincts |
| `sampling-sheet.md` | before drawing (Ch. 9) | the interval has no denominator; rare classes draw zero items and their coefficient cannot be reported |
| `agreement-report.md` | after computing (Ch. 10, 11) | the coefficient has no n and no exclusion count; readers cannot tell 0.870 from 0.783 from 0.883 |
| `acceptance-clause.md` | signing a contract or handing over (Ch. 14) | delivery collapses into "I think it's fine", with no exit code and nothing to recompute in a dispute |
| `dataset-card.md` | handing the data downstream (Ch. 2, 13, 14) | nobody knows what these labels measure; a blank "not measured" cell claims everything was measured |

The order you fill them in is not the order of this table. Sampling sheet first (it fixes the population and the denominator), codebook card second (it fixes the criteria), agreement report third, acceptance clause fourth (it quotes numbers from the first three), dataset card last (it states the conclusions to outsiders). Get the order wrong and the earlier document is void: a codebook card written before the denominator exists is a set of criteria for classes whose size nobody knows.

## Codebook card: would a different person put this item in the same class?

The question it answers is whether two people holding only this card classify one item the same way.

**Mandatory cells, and why each one cannot be empty.** The template has six rows: class, criterion, includes, boundaries, counterexample, abstention codes. Below are the four that are easy to leave empty and expensive when you do; the two left out are **class** and **includes** — without the class name nobody knows which class the card is about, and without includes the criterion is a slogan.

- **Criterion**: one sentence, executable, no "or". A criterion with an "or" in it hands the decision back to the annotator, who will not tell you which branch he took (Ch. 5: adjectives on the page carry no information).
- **Boundaries**: name the neighbouring classes, and say which one wins when both fit. Drop the "which one wins" half and the cell is a reminder, not a rule.
- **Counterexample**: from outside the batch. One drawn from the batch prints the answer on the question paper.
- **Abstention codes**: `uncovered` / `missed` / `ambiguous`. The three map to three different repairs — add a class, change the page, write a precedence sentence — so collapsing them into "couldn't label it" throws away the diagnosis (Ch. 12).

**Fill it wrong once.** Take the seven conflicting pairs in Chapter 5. q017 and q009 are nearly the same message (cancelled, still charged): on q017 both A and B said refund and the answer key agrees, on q009 all three said billing and the key agrees. Nothing in the criterion said whether "cancelled before shipping" or "charged anyway" takes precedence, so one sentence pattern landed in two classes. Those seven conflicts sit on seven different class pairs, one occurrence each — and by the frequency rule that means no new precedence rule should be written at all this round: a rule fitted to one pair leaves the other six as "violations", which come back next round looking like annotators who did not read the codebook. The more expensive version is writing the rule where no conflict occurs: codebook v1 says "account before billing when the message asks about access, not money", and not one of the four account conflicts (q018, q036, q037, q040) is account against billing.

Boundaries also have to reach the tolerance level, because that level moves the number. Span overlap is 0.750 under strict matching and 0.967 once the boundary may be off by one character (Ch. 6, 11). Both numbers are correct; the only difference is whether "is this boundary right" was written down. If it was not, your 0.750 gets read as bad annotation.

## Sampling sheet: how wide a claim can this sample support?

The question is not how many items to draw. It is how many items it takes to buy the interval width you want.

**Mandatory cells.** The template has eight rows: population, sampling unit, strata key, per-stratum quota, seed, exclude set, target interval width, positive/negative ratio. Six are listed below, with the strata key and the quota merged into one line; the one left out is the **sampling unit** — not hard to fill, but filled at a granularity other than the quantity you will report, and n and the interval are void together (Ch. 9, second section).

- **Target interval width**: the anchor for the whole sheet. Without it n is a feeling; with it n is a division.
- **Population**: source, time window, language, deduplication rule. Sixty items are not six hundred thousand, and this cell decides how far the conclusion travels.
- **Strata key and per-stratum quota**: proportional allocation makes a class holding 5% of the population vanish from any small sample.
- **Seed**: the only evidence that someone else can draw the same ids.
- **Exclude set**: path or hash of the ids already spent in the previous round. It is the evidence of what was *not* drawn, not fastidiousness.
- **Positive/negative ratio**: how many negatives share a surface feature with a positive; the false-positive denominator lives in the negatives.

**Fill it wrong once.** Ask for ±0.05 on a 60-item corpus: that width needs 245 items, or 408% of the corpus — the `plan` section of `aam.run demo` prints `245 items for a +/-0.05 interval (408.33% of this corpus)`. The tightest band 60 items can buy is ±0.10, and the interval actually computed over 54 pairs is [0.756, 0.936], half-width 0.090: the first decimal place is still undecided. Proportional allocation is just as computable: the "other" class holds 5% of the population, so six draws give it an expectation of 0.3 items — not "few", but "seven times out of seven, none". Thin support does not stop you reporting the class coefficient, it makes the report worthless: `other` has three pairs where both annotators chose it, κ 0.730 is the lowest in the table, and the reason is support, not judgement (Ch. 11). Finally the exclude set has to be passed in explicitly: `draw(exclude=)` raises `ValueError` on an overlap rather than skipping or substituting, because silently swapping an id changes the strata you reported.

## Agreement report: can two people reproduce the same definitions?

It answers whether the codebook is executable by two people. It does not answer whether the labels are right.

**Mandatory cells.** The template has eleven rows. Five are listed below, covering six of them; the five left out are **round**, **codebook version**, and one row each for Cohen's κ, Krippendorff α and Gwet AC1 — the three coefficients folded into "raters and pairing", because without saying who is paired with whom and what was excluded, none of the three has a parenthesis.

- **n and exclusions**: blanks on the left, on the right, on both. Excluding raises the coefficient, so the count belongs in the parentheses.
- **Raters and pairing**: a two-rater a×b figure and a three-rater α are not the same quantity.
- **Raw agreement with its interval**: the only quantity with an unambiguous denominator, and the only one that gets an interval.
- **Per-class coefficients**: a pooled figure can hold with one class at 0.95 and another at 0.10.
- **Abstention distribution**: `uncovered` / `missed` / `ambiguous` / no reason, counted separately.

**Fill it wrong once.** Same 60 items, same codebook, same three annotators: this repository produces eight numbers — 0.870, 0.783, 0.883, 0.842, 0.845, 0.844, 0.749, 0.695 (Ch. 11). A report saying "agreement 0.87" leaves the reader unable to tell which one it is, and shifting the blank convention moves the number twenty-nine times further than swapping the coefficient does. Hence the rule, short enough to copy into a report: **κ 0.842 (n=54, 6 blanks excluded, two raters a×b)**. If you cannot write that, the number has no provenance. Four more failures come from the same place: 0.842 and 0.844 belong to Scott's π and α(A,B) respectively, one finite-sample factor (N−1)/N apart with N=108, and using one symbol for both makes the figure impossible to recompute; 0.844 against 0.695 are two different designs, where the discard rate is 16.7% — above this book's 10% rule, so the report should switch to α and list what was dropped; 0.842 holds for no individual class (billing 0.834, account 0.733, other 0.730); and intervals for κ and α need a bootstrap this book does not implement, so that cell says "not measured" rather than borrowing the raw rate's interval.

## Acceptance clause: can this deliverable be refused?

It answers whether something that should not pass can actually fail.

**Mandatory cells.** Eight rows of three: the check name, the pass condition, what it proves. Where a failure returns lives in a second table, four rows written by symptom — coefficient under 0.667 with conflicts dominating returns to Ch. 5 for a precedence rule; a high abstention rate to Ch. 12 for the coverage holes; many items you "can't tell" to Ch. 7 for an evidence field; two classes running fifty-fifty to merging them rather than writing a rule. The name has to be quotable in a contract — "check three failed" is useless in a delivery dispute, `no unexplained blanks` is not. Write the proof sentence against what the check can refuse, not against what the author wants to say. A check whose proof sentence cannot be written should be deleted; a check that refuses nothing is decoration.

**Fill it wrong once.** Two directories in this repository hold the same 60 items, the same codebook, and byte-identical sheets for A and B; the only difference is four extra keys in the `notes` of `ann_c.json` (q004, q017, q033, q048, all `ambiguous`). `round-1` prints `7/8 checks passed` with exit code 1; `round-1-clean` prints `8/8` with exit code 0. The four keys belong to the one person excluded from the coefficient, so κ is 0.842 in both runs — the coefficient did not move by a thousandth. That is exactly how check three was first written: its proof sentence claimed the coefficient is computed on items somebody actually judged, and the comparison above shows it refuses no coefficient at all. What it can refuse is a decision that left no reason behind. Check eight has the same history: it originally compared the three sheets with each other, so bumping `codebook.json` to v9 while the sheets still said v1 passed 8/8 with exit code 0 and byte-identical output. Now it compares sheets against the codebook, and `scripts/accept-selftest.py` starts every run from a v9 copy.

The clause also has to name the quantity. The same data gives 0.870 / 0.783 / 0.883 under three blank conventions, so a clause saying "agreement ≥ 0.85" signs a different promise depending on the convention; write κ, not "agreement". Three requirements are genuinely hard: at least 100 doubly-blind items, κ ≥ 0.667, every abstention carrying a reason. The fixture has 60 items and fails **contract clause 1** (at least 100 doubly-blind items) — the template's first row only asks for "≥ 2 blind sheets", which is what the gate checks, so the fixture passes `accept` and fails the contract, and that row therefore needs the note "the contract asks for ≥ 100". The repository gate is a floor that keeps things runnable, the contract is what a delivery needs, and mixing them hands you data that "runs" while the repository goes red every time.

## Dataset card: what this data measures, and what it does not

It answers whether a reader who took no part in the annotation can tell what the labels may be used for.

**Mandatory cells.** The first line is "this data measures ______ only, not ______". Next come four cells that are not optional: **construct** (what you meant to measure), **indicator** (what the label substitutes for it), **criterion source** (who defined it, against which document), and **known construct gap** (which part of the construct the labels cannot reach). Then the data block (population and sampling, item and class counts, annotation unit, codebook version, licence, privacy handling), the quality block (doubly-blind count, raw agreement / coefficient / interval, n with the exclusion count, abstention distribution, truth provenance), and the section on what was not measured. Three quality rows cannot be skipped: the doubly-blind count decides whether the coefficient has a denominator; raw agreement / coefficient / interval is the only one carrying an interval; and **n with the exclusion count** must say what the denominator is, how many rows were excluded and why — a coefficient alone has no denominator.

**Fill it wrong once.** Provenance is the easiest cell to fake: check seven passes on any non-empty string, and the fixture's `self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system` passes. Used properly the cell answers three questions — who supplied it, how large the sample, which quantity it measures. The other blanks each cost something specific: agreement without n throws the card back to the 0.87 of Chapter 1; no abstention row and the coverage hole does not exist on paper (10 abstentions, 6 `uncovered` and 4 without a reason, against 7 of 60 items — 11.7% of demand left unmodelled); a blank "not measured" section claims everything was measured, so the κ and α intervals this book does not implement get written as "not measured" rather than left empty.

## Three rules for using the pack

1. **Never delete a blank cell.** Deleting one moves that decision to a hallway conversation, and hallway decisions are never recomputed.
2. **Give every number a source.** Which command, which artefact under `runs/`, which round's sample. A number without a source is self-evidence by another name (Ch. 1).
3. **Hand over all five.** The acceptance clause quotes the agreement report, the dataset card quotes both. Ship one and nobody is forced to face the blanks in the other four.

## What this appendix does not prove

A template does not write the criterion for you. Five fully filled sheets whose numbers all trace to a command prove that this round of annotation was recorded and can be recomputed. They do not prove the labels measured the construct you meant (Ch. 2), nor that sixty items represent the population (Ch. 9). No table does those two things for you.
