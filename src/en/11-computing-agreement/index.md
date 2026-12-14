<!-- status: draft -->

# Chapter 11 — Computing Agreement

> **Thesis**: A coefficient is a product of its denominator. Report raw agreement and the abstention count first, then the coefficient, then which rows it excluded.
>
> **Deliverable**: a table you can work by hand, three blank conventions and their three numbers, one interval, a per-class breakdown, and a parenthesis you can paste into a report.

## What this chapter is about

Chapter 10 put each annotator behind a page nobody else could see. This chapter is the step after they come out: folding two answer sheets into one number.

That step looks like arithmetic and is not. One 60-item round, one codebook, three annotators, and this repository will hand you 0.870, 0.783, 0.883, 0.842, 0.845, 0.749 and 0.695. Each of the seven can defend its definition, each would look unremarkable in a report, and no two of them mean the same thing. What you have to learn is not the formula; it is the decision each formula makes on your behalf.

Every number below comes from the synthetic fixture in `data/fixture/`: 60 messages, six classes, annotators A, B and C — demonstration values for the mechanism, not measurements of any real system. What travels with you is recomputable: each number with a command that produces it, and a parenthesis stating its denominator.

Start with the smallest table in the book. Fifty items, no blanks, no third annotator, small enough for paper.

## One 2×2 table, worked to the end

Fifty items. On 45 of them both annotators say "other". The remaining five they split: A calls all five "billing", B calls three "refund" and two "delivery".

| | B: other | B: refund | B: delivery | B total |
|---|---|---|---|---|
| A: other | 45 | 0 | 0 | 45 |
| A: billing | 0 | 3 | 2 | 5 |
| A total | 45 | 3 | 2 | 50 |

Raw agreement counts the diagonal and nothing else:

po = 45 / 50 = 0.900

Chance agreement asks a hypothetical question: if each annotator drew labels independently from their own marginal distribution, how often would the two draws land on the same class? Only diagonal cells contribute, so the answer is row share times column share, summed:

pe = (45×45 + 5×0 + 0×3 + 0×2) / 50² = 2025 / 2500 = 0.810

Which gives

κ = (po − pe) / (1 − pe) = (0.900 − 0.810) / (1 − 0.810) = 0.090 / 0.190 = 0.474

Three numbers, three sentences. 0.900 is how many items got the same answer. 0.810 is how many would have got the same answer with nobody looking at the data. 0.190 is what remains to be earned.

Watch the denominator. It is not 50; it is 0.190. A reader who sees "κ = 0.474" supplies 50, and the quantity in their head is not the one you computed. What 0.474 says is: of nineteen available points, nine were used.

This is why kappa is so often depressing on real annotation data. The more one class dominates, the closer pe creeps to 1, the narrower the available room, and a handful of disagreements is enough to push kappa under 0.5. Whether two people were reading the same definition is a separate question, and kappa does not answer it.

## Swapping the chance baseline: same po, 0.474 or 0.893

AC1 (Gwet's AC1) keeps po and replaces where pe comes from.

It drops the independent-draws assumption and substitutes a milder one: an annotator is either applying the criterion, in which case they agree, or guessing, in which case they guess uniformly over the q classes. Chance agreement becomes the sum of p(1 − p) over classes, divided by (q − 1):

| Class | Ratings, both sheets | Share p | p(1−p) |
|---|---|---|---|
| other | 90 | 0.90 | 0.0900 |
| billing | 5 | 0.05 | 0.0475 |
| refund | 3 | 0.03 | 0.0291 |
| delivery | 2 | 0.02 | 0.0196 |

The column sums to 0.1862, and with four classes we divide by three:

pe = 0.1862 / 3 = 0.062

AC1 = (0.900 − 0.062) / (1 − 0.062) = 0.838 / 0.938 = 0.893

Same po. The chance floor falls from 0.810 to 0.062, the available room rises from 0.190 to 0.938, and the verdict flips from "barely better than a coin" to "solidly reliable". The two coefficients are 0.419 apart — within 0.055 of kappa's own value.

Neither is a mistake; they answer different questions. Kappa asks how often two annotators collide if they ignore the data and draw from their habits. AC1 asks how often they collide if they only guess when unsure. When one class holds nine tenths of the items, the first assumption is furthest from reality, because it makes "both said the big class" nearly automatic.

Three consequences, all of which go in the report.

First, kappa does not travel alone. Put po and the class distribution beside it. A raw 0.87 next to a kappa of 0.47 reads like two annotators fighting; in fact they agree closely and the classes are lopsided.

Second, AC1 is not a decoration either. When po is high, kappa low and AC1 high — all three at once — what you have is a clear definition applied to a skewed class distribution: good news that kappa alone reports as bad.

Third, report both. Choosing one decides the chance assumption for the reader, and the reader does not know you chose.

## Blanks: three conventions, three numbers, one parenthesis

Now the real round: 60 items, A answered all of them, B left q054 through q059 empty. The cross-tabulation of the pair is:

| Situation | Items |
|---|---|
| Both gave the same answer | 47 |
| Both answered, differently | 7 |
| A answered, B blank | 6 |
| B answered, A blank | 0 |
| Both blank | 0 |

"Blank" here is a property of the pair, not of the person. Seen from B's side the same six rows are an abstention, and an abstention carrying the reason code `uncovered`. Chapter 12 lives on that difference; for now, hold one thing: an abstention with a reason stays countable afterwards, a bare blank does not.

Three conventions follow from one table:

1. Exclude blanks, score only the items both answered: 47 / 54 = 0.870.
2. Count blanks as disagreement, denominator 60: 47 / 60 = 0.783.
3. Count blanks as agreement: 53 / 60 = 0.883.

All three are correct, because all three denominators are correct. A report usually carries one, and the author usually cannot say which. The third convention has a darker ceiling too: if both annotators skip the same items and agree on everything else, blanks fill the numerator until it reaches 1.000 — which is exactly the 1.000 in Chapter 1, where each annotator skipped half the set and both skipped the same half. Here the both-blank count is zero, so the convention stops at 0.883 rather than 1.000.

The real problem is not the choice among three. It is that these six blanks are not random. All six sit inside the seven coverage-hole items — the "can I pause my subscription" messages codebook v1 has no class for. Excluding blanks therefore removed the contested rows without saying so: 0.870 was computed on the remaining 54, and six of seven holes vanished that way. The seventh, q060, stayed in because B forced it into billing, against A's product and C's delivery.

Hence the rule has to be a sentence you can paste: **every coefficient carries a parenthesis with n, the excluded count, the number of annotators and the pairing** — kappa 0.842 (n=54, 6 blanks excluded, two annotators a×b). If you cannot write the parenthesis, you do not know where the number came from.

It is worth measuring how much this matters. The gap between 0.870 and 0.783 is 0.087. The gap between kappa and AC1 on this data is 0.003. Changing the blank convention moves the number twenty-nine times further than changing the coefficient. Settle the denominator before you argue about which coefficient.

## The interval: a bare 0.870 is false precision

The proportion 47/54, with a Wilson interval:

0.870, 95% interval [0.756, 0.936], half-width 0.090

Read it as: same process, same codebook, another 60 items, and raw agreement has reason to land anywhere between 0.76 and 0.94. A report that writes "0.870" with nothing after it claims knowledge of the third decimal while the first one is still unsettled.

Why not the normal approximation? Because agreement reports live at the edge. With 54 of 54, the normal approximation returns [1.000, 1.000], a zero-width interval — and that is exactly how "100% accurate on 30 items" gets written. Wilson returns [0.963, 1.000]. Both assertions are in `tests/test_metrics.py`, one named `test_wilson_is_not_symmetric_at_the_edges`.

Width is bought with items and there is no other currency. At p=0.87, 100 items buy a half-width of 0.066 and 200 items buy 0.047. At p=0.8, 100 items give 0.078 and 200 give 0.055, while ±0.05 needs 245 items — against a corpus of 60, which is 408% of it (Chapter 9). On a 60-item corpus the honest line is "0.870 [0.756, 0.936]", not "0.870".

The interval attaches to raw agreement alone, because raw agreement is the only quantity here with an unambiguous denominator. Intervals for kappa and alpha want a bootstrap, which this book does not implement: unmeasured. Bolting the raw-agreement interval onto a kappa is just false precision wearing a different hat.

## Per class: 0.842 is nobody's score

A pooled coefficient can be held up by the big classes or dragged down by a small one, and the pooled number cannot tell you which happened. So compute one-vs-rest, per class, all on the same 54 pairs:

| Class | κ (one-vs-rest) | n | Both said it | Only A | Only B |
|---|---|---|---|---|---|
| billing | 0.834 | 54 | 10 | 1 | 2 |
| refund | 0.936 | 54 | 9 | 0 | 1 |
| delivery | 0.878 | 54 | 9 | 2 | 0 |
| account | 0.733 | 54 | 7 | 2 | 2 |
| product | 0.877 | 54 | 9 | 1 | 1 |
| other | 0.730 | 54 | 3 | 1 | 1 |

The band runs 0.730 to 0.936, 0.206 wide, with the pooled 0.842 somewhere in the middle. So "overall 0.842" is false for every individual class: billing sits at 0.834, account at 0.733.

The six average 0.831, which is not 0.842. One-vs-rest kappa is not additive: do not average it, and do not expect the parts to reconcile with the whole.

The one to look at is "other": 0.730, the lowest, resting on three items both annotators called other. In a one-vs-rest table the other 51 rows fall in the "no" cell, which lifts pe close to po and leaves kappa almost nothing to measure. That is not "other is hard"; it is "this number is untrustworthy at this sample size". And a class only one annotator ever used returns nan rather than 1.000 (see `test_single_label_is_nan_not_one`) — so when a report shows 1.000, ask this question first.

## When alpha stops being optional

Kappa is defined for two annotators, no missing ratings, one label per item. Break any of the three and you are on Krippendorff's alpha; break all three and stop computing until you have fixed the design.

Missing ratings. Alpha works from a coincidence matrix, and a unit enters it as long as two ratings survive. One annotator's absence does not delete the item — precisely the property kappa lacks.

More than two annotators. With three, kappa exists only pairwise, and you then face a question with no accepted answer: how to combine three pairwise kappas into one number.

Multi-valued annotation. An item carrying several labels, or a unit that is a span whose boundaries can partly overlap. This book handles spans with tolerance instead (0.750 strict, 0.967 at ±1 character); the multi-valued form of nominal alpha is not implemented here, so: unmeasured.

Fleiss' kappa is the usual substitute, and it has a hard requirement: every item must carry a full set of ratings. One missing rating drops the entire item. On this round the price is concrete.

Of 60 items, B is missing on 6 (the abstentions over the coverage holes) and C is missing on 4 (q004, q017, q033, q048 — bare blanks). Only 50 items have all three ratings, so 16.7% is discarded. Fleiss over those 50 items is 0.749; alpha over all 60 is 0.695. Same three-rater design, 0.054 apart.

The rule: **when the discarded share passes 10%, report alpha instead, and list the rows you threw away** (a rule of this book, not a standard). Here 16.7% passes. Look at which ten went: six are holes B abstained on, four are bare blanks from C on items where A and B agreed exactly. So 0.749 and 0.695 differ by more than a denominator — Fleiss discards four agreed items, alpha keeps six contested ones in the matrix.

One symbol trap remains. With two annotators Fleiss reduces to Scott's pi — 0.842 here, against alpha(A,B) at 0.844. The third-decimal gap is the finite-sample factor (N−1)/N with N = 108, pinned down by `test_alpha_relates_to_scotts_pi_by_the_finite_sample_factor`. Writing one for the other changes no conclusion and makes your numbers irreproducible.

## One dataset, two denominators: 0.844 and 0.695

This is the part of the chapter worth keeping. The demo report prints two alphas side by side:

| Denominator | Two annotators a×b | Three annotators a×b×c |
|---|---|---|
| All 60 items | 0.844 | 0.695 |
| Without the 7 coverage holes (53) | 0.864 | 0.782 |

The gap is 0.149. The tempting explanation is "different denominators: the three-rater version includes the seven items with no class, and it includes C's abstentions". That is half right, and not the half you would guess. Take it apart.

Hold the annotators fixed and change only the item set. Two raters move 0.844 to 0.864, a shift of 0.020. Three raters move 0.695 to 0.782, a shift of 0.087. That slice belongs to the denominator: the seven coverage holes enter alpha's coincidence matrix, B abstains on them, A and C each force a class, and on those six items A and C differ every single time — six items, six disagreements (q054: A says account, C says other; the other five pairs differ too). Alpha books all of them as genuine disagreement.

Hold the item set fixed at 53 and add a third person. 0.864 becomes 0.782, a shift of 0.082. That slice belongs to C, whose accuracy is 0.857 against A's 0.943 and B's 0.906 (the aggregating block of the demo). One of three annotators judging differently is enough to move alpha.

The two slices sum to 0.169, larger than the 0.149 total — alpha is not additive, and the two causes interact. So the accurate sentence is: **roughly half the gap is the denominator and half is the extra person**. "It's mostly the denominator" quietly charges C's disagreements to the coverage holes.

The conclusion survives and strengthens: there is no approximate relationship between 0.844 and 0.695, and no correction factor. They answer different questions — two people executing 60 items, three executing the same data. Printing them on one line is an error.

That error has already happened in this repository's own command. The second line of `agree` used to read:

```
cohen kappa 0.842  gwet AC1 0.845  krippendorff alpha 0.695
```

The first two are a×b over 54 pairs; the third is three annotators over 60, under a heading that says "pair a vs b". Copy it and you conclude that the alpha for a and b is 0.695, when it is 0.844.

The fix is two lines, each carrying its own counts:

```
pair a vs b: raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)
cohen kappa 0.842  gwet AC1 0.845  alpha(pair) 0.844  over 54 pairs
alpha(3 raters) 0.695  over all 60 items
```

`tests/test_run_output.py` holds those lines: the second must not contain 0.695, the third must state its counts. A fix like this can be undone by the next refactor, so the test is part of the fix.

## The threshold belongs to alpha, not to kappa

Krippendorff's convention: alpha at or above 0.800 supports conclusions you can rely on, 0.667 to 0.800 supports exploratory ones, below 0.667 discard.

That is a threshold for alpha. You will see it quoted as a universal pass mark for "agreement coefficients", and that is a misuse.

On this one dataset, a three-rater design reporting 0.695 lands in "exploratory", while a two-rater design reporting 0.844 lands in "reliable". Both verdicts are right, provided the report says which design was run. The data did not change; the annotator set and the item set did, and with them the object the threshold applies to.

Applying 0.667 to kappa is worse. The table from Chapter 1 has kappa 0.474, which the threshold would discard — and its po is 0.900 and its AC1 is 0.893. What gets thrown away is a codebook two people can execute, discarded on the authority of a threshold that was never about kappa.

As for 0.842 itself: kappa has no agreed threshold, and clearing 0.800 does not make it reliable. What supports a conclusion is four things standing together — raw agreement, its interval, the per-class breakdown, plus the abstention and exclusion counts. The coefficient is a summary of those four, not a replacement for them.

## The commands

```bash
python3 -m aam.run demo
python3 -m aam.run agree data/fixture/round-1
python3 -m unittest tests.test_metrics -v
```

The `agree` output is the three lines above; a mixed-denominator line is worth seeing once before it is fixed.

The third blank convention, the two-slice decomposition and the Fleiss comparison are only partly in demo's output; this probe fills them in (run from the repository root):

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io, metrics, triage

FIX = Path("data/fixture")
ids = sorted(io.load_items(FIX / "round-1" / "items.jsonl"))
sh = {p.stem.replace("ann_", ""): io.load_sheet(p)["answers"]
      for p in sorted((FIX / "round-1").glob("ann_*.json"))}
hole = {r["id"] for r in io.read_jsonl(FIX / "keys" / "round-1.truth.jsonl")
        if r["truth"] == "unlabelled"}
keep = [i for i in ids if i not in hole]

s = triage.split(sh["a"], sh["b"], ids)["counts"]
agree, differ = s["agreed"], s["label_vs_label"]
blank = s["blank_left"] + s["blank_right"] + s["both_blank"]
n = len(ids)
print(f"both answered {agree + differ} of {n}  {s}")
print(f"exclude {agree/(agree+differ):.3f}  blank=disagree {agree/n:.3f}  blank=agree {(agree+blank)/n:.3f}")
dropped = [i for i in ids if sh["a"].get(i) is None or sh["b"].get(i) is None]
print(f"dropped rows that are coverage holes {sum(1 for i in dropped if i in hole)} of {len(hole)}")

def alpha(names, items):
    return metrics.krippendorff_alpha([[sh[k].get(i) for k in names] for i in items])

print(f"alpha 2 raters  all {alpha('ab', ids):.3f}  no-hole {alpha('ab', keep):.3f}")
print(f"alpha 3 raters  all {alpha('abc', ids):.3f}  no-hole {alpha('abc', keep):.3f}")
print("fleiss 3 raters %.3f over %d items" % metrics.fleiss_kappa(list(sh.values()), ids))
PY
```

Six lines come back, and every number in this chapter that `agree` does not print is on one of them:

```
both answered 54 of 60  {'agreed': 47, 'label_vs_label': 7, 'blank_left': 0, 'blank_right': 6, 'both_blank': 0}
exclude 0.870  blank=disagree 0.783  blank=agree 0.883
dropped rows that are coverage holes 6 of 7
alpha 2 raters  all 0.844  no-hole 0.864
alpha 3 raters  all 0.695  no-hole 0.782
fleiss 3 raters 0.749 over 50 items
```

The ten tests in `tests.test_metrics` are the arithmetic floor under that table. They do not show your data is usable; they show these formulas were not miswritten on a handful of hand-computed cases. The three assertions in `test_the_paradox` — po equal to 0.9, kappa below 0.5, AC1 above 0.85 — are the table from the second section.

## What this chapter does not prove

A coefficient measures whether this definition can be executed by two people, or three, on the same items — not whether the labels are right. Every number here comes from a synthetic fixture and is a demonstration value, not agreement evidence for any real system.

## Summary

1. Every coefficient here is shaped (po − pe)/(1 − pe); work po and pe by hand once, and only then argue about which coefficient.
2. Excluding six blanks lifts raw agreement to 0.870, and all six sit inside the seven coverage holes — what got excluded was not noise but the contested part.
3. Every coefficient carries a parenthesis with n, exclusions, annotator count and pairing; raw agreement also carries an interval, 0.090 half-width on 54 pairs.
4. Two denominators on one dataset are not comparable (0.844 against 0.695); decompose the gap, and it splits about half to the denominator and half to the extra person.
5. A threshold belongs to a specific coefficient: 0.800 and 0.667 are alpha's, and applying them to kappa discards a codebook that works.
