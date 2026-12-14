<!-- status: draft -->

# Chapter 15 — Five Ways a Set Lies

> **Thesis**: Five kinds of fake evidence survive a report intact, and each one has a command you can run; the command's reach stops exactly where its blind spot begins.
>
> **Deliverable**: five probes, five real outputs, one sentence per probe about what it cannot catch, and the five items a new probe has to ship with before CI will trust it.

## What this chapter is

Chapter 1 answered *why* a set certifies itself: the incentive points the same way as the flattering answer, the report has no column for the missing denominator, and five stories grow out of that gap. This chapter retells none of those stories. It cuts them into a catalogue you can run, one cell per shape: a symptom, a command, a real output, and a sentence about what the probe cannot see.

The two jobs are not interchangeable: a story is how you recognise the failure across the room, a probe is how you produce evidence when the person across the room disagrees. The story needs telling once; the probe earns repetition because it prints the same line every time, and someone who does not trust you can reproduce it.

Here is the catalogue up front. Details follow, cell by cell.

| Shape | Command | The line that matters | Cannot catch | Chapter 1 |
|---|---|---|---|---|
| Self-labelled, self-scored | `python3 -m aam.accept <round>` | `gold provenance named` | a field that is non-empty, not a statement that is true | — (no such cell) |
| Model output as gold | `aam.run demo` | `majority 1.000` plus the alarm | independent gold that happens to score 1.000 | #1 |
| Mean over strata | `truth.alarm_pooled_masks_strata` | `averages strata from …` | one stratum that is merely bad | — (no strata) |
| Blanks as agreement | `aam.run agree` | `54 pairs (6 dropped)` | exclusion that is right and large | #4 |
| Pre-annotation anchoring | none | none | unmeasured in this repository | #1 (its pre-annotation branch) |

Two cells are empty, and that is not a typesetting slip. The fifth has nothing to run here: it gets written up as unmeasured, with a design that could measure it, rather than a demonstration number that reads exactly like a measurement. The last column says the same about the two lists: Chapter 1's five are shapes of self-certification, this chapter keeps only the ones with a runnable probe, and stories #2 and #5 have none here.

One premise stands before any of this: **a probe is legitimate because it can go red, not because it exists.** A check that always returns ok and a correct check look identical in a report; every section below names the occasion when the difference shows.

## One: self-labelled, self-scored

The symptom in a sentence: the person who wrote the labels also grades them, and the report only says "there is a gold set and here is its accuracy". The subject is missing, and that slot is the only place that says what the number is good for.

In this repository the probe is one check inside the acceptance gate:

```bash
python3 -m aam.accept data/fixture/round-1
```

Seventh of eight:

```
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
```

That sentence is the book's standing verdict on its own numbers, and it is also the provenance for every fixture figure in this chapter: synthetic fixture, demonstration values, mechanics only, no claim about a real system.

Chapter 14 said any non-empty string passes here; this section runs the fudge. The check is one line, `bool(provenance)`. Copy the clean fixture, change that field, run it again:

```bash
mkdir -p tmp/junk15 && cp -r data/fixture/round-1-clean/. tmp/junk15/
sed -i 's/"label_provenance": "[^"]*"/"label_provenance": "x"/' tmp/junk15/codebook.json
python3 -m aam.accept tmp/junk15 | grep -E 'provenance named|checks passed'
```

```
[ok  ] gold provenance named    x
8/8 checks passed
```

Eight of eight, exit code 0. A provenance consisting of the letter `x` is, to the machine, the same object as the sentence about measuring nothing. That is not a bug, it is a boundary in plain sight: the check asks whether something was written, not whether it is true. So the check sits in the right place; using it as the conclusion is where it goes wrong.

Three things it cannot catch.

First, a non-empty field. `"x"` passes, `"see appendix"` passes, and a self-authored key pasted from a model run passes. The third is worse than the first two, because it reads like an external anchor.

Second, whether the sentence matches what actually happened in `answers`. Inside one codebook, `label_provenance` is a sentence and `answers` is sixty judgements; the check reads only the sentence. A provenance claiming two clinicians coded independently, attached to a sheet one person filled in, is indistinguishable from a true claim.

Third, version drift. Provenance lives in `codebook.json`, and codebooks change version. Provenance written for v1 does not sign labels produced under v2 — the eighth check, `codebook version pinned`, owns that half, and the two have to be read together. Either one alone leaves the hole open.

The actionable half is in how you write the sentence: who produced it, at what n, measuring which quantity. Drop any one of the three and a reviewer can refuse it on the spot, because the dropped part is the subject of the number the reader is about to cite. Each row of the gate also prints a `proves` line, and this row's is `proves the reader knows what the numbers measure (alias resolution is not alignment)`. That clause is the whole cell.

## Two: model output as gold

The probe here is `aam.truth.alarm_perfect`, and it fires in the demo without being asked:

```bash
python3 -m aam.run demo
```

Under `== aggregating ==`:

```
  raters {'a': 0.943, 'b': 0.906, 'c': 0.857}
  majority 1.000  ties 2  dawid-skene 0.962
  DS-estimated rater accuracy {'r0': 0.936, 'r1': 0.9, 'r2': 0.794}
  smoothing (the prior is not free): 0.05 -> r0 0.936 r1 0.900 r2 0.794  0.50 -> r0 0.761 r1 0.724 r2 0.647  1.00 -> r0 0.627 r1 0.606 r2 0.544
  over all 60 items (holes included) {'r0': 0.835, 'r1': 0.902, 'r2': 0.784}  -- the order flips: DS is fitting the seven items nobody could code
  alarms: accuracy is exactly 1.000: the gold set is almost certainly a copy of the judged system's output
```

Two numbers from one run: majority vote 1.000, Dawid-Skene 0.962. Their denominators differ — 51 against 53, the arithmetic Chapter 13 works through — so the values are not comparable; only the trigger is, and one alarm fires while the other does not. That contrast is worth a pause, because it shows the alarm catches the arithmetic coincidence of an exact score, not the provenance. Swap the aggregator and the same defect goes quiet. Bad news: the probe's sensitivity depends on a choice you made for other reasons.

Three direct calls measure the edges:

```bash
python3 - <<'PY'
from aam import truth

print("1.000 ->", truth.alarm_perfect(1.0))
print("0.999 ->", truth.alarm_perfect(0.999))
print("0.983 ->", truth.alarm_perfect(0.983))
PY
```

```
1.000 -> accuracy is exactly 1.000: the gold set is almost certainly a copy of the judged system's output
0.999 -> None
0.983 -> None
```

Two things it cannot catch; the second matters more.

First, the reverse case: gold that really is independent, sixty items, all correct. The alarm fires, correctly — "independence not established" — but it does not distinguish causes, so it can never clear you. Clearing you takes the provenance sentence, and that check only looks for non-emptiness.

Second, the threshold: `alarm_perfect` tests `>= 0.9999`, so 0.999 is silent — a stolen key that gets six items wrong out of six thousand escapes. That is not hypothetical; the second line above is the measurement.

One more number has to travel with 1.000, or "exactly right" and "genuinely good" stay the same value in your hands: n. Sixty out of sixty has a Wilson lower bound of 0.940, meaning the system is at least 0.94; 1.000 at n=6000 is a different claim. Report accuracy, n and interval in one sentence, and the reader can start to decide whether the 1.000 is a result or a defect. The fourth is the provenance sentence: when it is missing, treat 1.000 as a defect, which is the alarm's default.

## Three: a mean over strata

This cell needs a constructed case, because the fixture has no stratum column. Keep it checkable by hand: 90 Latin items at 0.98, 10 Cyrillic at 0.02.

```
pooled = (0.98 × 90 + 0.02 × 10) / 100 = 0.884
```

0.884 clears the 0.800 bar and the 0.667 bar, and in a report it is a reassuring number. One of its two populations is not working at all. The probe:

```bash
python3 - <<'PY'
from aam import truth

pooled = (0.98 * 90 + 0.02 * 10) / 100
print(f"pooled {pooled:.3f} ->", truth.alarm_pooled_masks_strata(pooled, {"latin": 0.98, "cyrillic": 0.02}))
print("milder spread ->", truth.alarm_pooled_masks_strata(0.94, {"latin": 0.98, "cyrillic": 0.62}))
PY
```

```
pooled 0.884 -> pooled 0.884 averages strata from 0.020 to 0.980; report the strata, not the mean
milder spread -> None
```

The second line is the more useful one. Strata at 0.98 and 0.62, weighted 90 to 10, pooled 0.944: 0.62 is already unusable and the probe stays quiet. The trigger is hard-wired to two conditions that must both hold — a spread of at least 0.3, and a worst stratum below 0.5. It catches a dead stratum, not a weak one.

Three more things it cannot catch, and the first two fail silently.

The stratum column has to exist. Without a `language` column in the export, `strata` is an empty dict and the function returns `None` — the identical value it returns when every stratum is excellent. This is the sentence to carry out of the chapter: `None` is not a pass but an absence of measurement. A report that prints `None` as "no issues" has a probe lying on its behalf.

Three strata. Take 0.95, 0.88, 0.79 at thirty items each: mean 0.873, worst 0.16 below best, no alarm, because nothing dropped under 0.5. That shape is more common than the dead stratum: every stratum looks usable on its own.

The weighting. Pooled is weighted by n, so a rare stratum cannot move the mean — and the rare stratum is often the one the decision turns on: highest cost of error, smallest sample. Chapter 9 works through how proportional sampling loses rare classes.

The actionable half: report the table of strata, not only the pooled figure; put n after every stratum; below ten items in a stratum, report the item count instead of a coefficient. How large a stratum must be is chapter 11's business: the threshold belongs to the coefficient, the sample size to the stratum, and both belong in the parenthesis.

## Four: blanks as agreement

Half of this probe is already in the default output:

```bash
python3 -m aam.run agree data/fixture/round-1
```

```
pair a vs b: raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)
cohen kappa 0.842  gwet AC1 0.845  alpha(pair) 0.844  over 54 pairs
alpha(3 raters) 0.695  over all 60 items
```

The three denominators — 0.870 excluding blanks, 0.783 counting them as disagreement, 0.883 counting them as agreement — were computed in chapter 11 and are not recomputed here (synthetic fixture values). What this section adds is the half `agree` does not print: who the six dropped pairs were.

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io

FIX = Path("data/fixture")
ids = sorted(io.load_items(FIX / "round-1" / "items.jsonl"))
sh = {p.stem.replace("ann_", ""): io.load_sheet(p)["answers"]
      for p in sorted((FIX / "round-1").glob("ann_*.json"))}
hole = {r["id"] for r in io.read_jsonl(FIX / "keys" / "round-1.truth.jsonl")
        if r["truth"] == "unlabelled"}
dropped = [i for i in ids if sh["a"].get(i) is None or sh["b"].get(i) is None]
print(f"dropped {len(dropped)} of {len(ids)}  dropped that are holes {sum(i in hole for i in dropped)}")
print(f"holes {len(hole)}  holes kept because a rater forced a class {len(hole - set(dropped))}")
PY
```

```
dropped 6 of 60  dropped that are holes 6
holes 7  holes kept because a rater forced a class 1
```

The first line is the point of this probe: all six exclusions are coverage holes. This was not a quiet cull of awkward items; it was the removal of items no class could hold — which is why 0.870 is the denominator the book adopts out of the three.

The second line leaves a loose end. One of the seven holes stayed in, because a rater forced a class onto it. It never appears in `dropped`, and it does appear in the denominator. Six items were correctly escorted out and one stayed in the wrong way; whether that inflates or deflates the coefficient depends on whether the forced class was right, and the probe does not know.

Correct exclusion also needs its second half: a blank has to carry a reason code. Without one, removal has no defence, because you cannot tell whether you removed "no class fits" or "this person could not be bothered". Round one fails precisely there:

```
[FAIL] no unexplained blanks    10 abstention(s), 4 without a reason, e.g. ['q004', 'q017', 'q033']
```

Ten abstentions, four without a code. That is the only failing check out of eight on the fixture, and it fails in the right place: the other seven would happily pass a round in which nobody could explain a single abstention.

What it cannot catch: exclusion that is correct and large. Six of sixty is ten per cent. Suppose a round has thirty per cent abstentions, every one coded `uncovered`, every one matching a hole: every check above passes, the coefficient holds on the remaining seventy per cent, and that part is what the codebook is best at. The honest sentence is then not "agreement was 0.87" but "the codebook covered 70% of the sample; on that 70% agreement was 0.87". The probe computes both numbers. Which sentence reaches the report is not its decision.

Actionable: report the exclusion rate and the ratio of dropped items to holes, require a code on every abstention; above ten per cent excluded, read the coefficient as a lower bound.

## Five: pre-annotation anchoring

No command, no output — and the absence is checkable. Three facts, one run:

```bash
python3 - <<'PY'
import json
from pathlib import Path
from aam import io, packet

FIX = Path("data/fixture/round-1")
items = io.load_items(FIX / "items.jsonl")
print("item keys", sorted(items["q001"]))
print("codebook keys", sorted(json.loads((FIX / "codebook.json").read_text(encoding="utf-8"))))
print("blocked keys", sorted(packet.BLOCKED_KEYS))
PY
```

```
item keys ['id', 'text']
codebook keys ['abstain', 'label_provenance', 'labels', 'name', 'precedence', 'version']
blocked keys ['annotator', 'answer', 'bucket', 'cluster', 'confidence', 'correct', 'gold', 'label', 'labels', 'pred', 'prediction', 'rater', 'score', 'similar', 'similarity', 'truth']
```

The items hold `id` and `text` only, so "what the model suggested" does not exist in the data. None of the six codebook keys records a model version, so an acceptance rate would have no subject. And `pred` and `prediction` sit in `BLOCKED_KEYS`: this book's packet builder treats a pre-filled field as an answer leak.

Put the three together and the acceptance rate is gone the moment the data lands and cannot be reconstructed. That is not this repository being lazy, it is a property of the data: whether a label was judged from scratch or was a default nobody touched, the export holds the same byte string. Chapter 8 takes that apart and gives the four interface rules that would fix it.

So this cell ships a design instead of a probe. Same items, randomly assigned across three arms — pre-annotation only, pre-annotation plus human, human only; the human arm at least a tenth of the batch and at least five items per class; report acceptance rate and correction rate, and name the reference the correction rate is measured against in the same sentence; the third and most useful number is the accuracy difference between the two human arms against one external anchor.

What it cannot catch: nothing, because there is no probe. And the emptiness is the finding: four cells of this chapter run, the fifth can only be designed, and the easiest thing is to write "designed" where a reader reads "measured". Unmeasured, written as unmeasured, beats a demonstration value, which reads exactly like the real thing.

## Probes belong in CI

A probe outside CI is documentation. This repository has one entry point:

```bash
grep -n '^run ' scripts/verify.sh
```

```
22:run "gate selftest"   env -u PYTHONPATH python3 scripts/gate.py --selftest
23:run "gate"            env -u PYTHONPATH python3 scripts/gate.py --quiet
24:run "tests"           env -u PYTHONPATH python3 -m unittest discover -s tests -t . --quiet
25:run "fixture"         env -u PYTHONPATH python3 scripts/build-fixture.py --check
28:run "accept selftest" env -u PYTHONPATH python3 scripts/accept-selftest.py
31:run "demo"            env -u PYTHONPATH python3 -m aam.demo --quiet --out tmp/verify-demo
35:run "accept is honest" bash -c 'env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1 >/dev/null 2>&1; test $? -eq 1'
36:run "accept passes"   env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1-clean
37:run "server smoke"    bash scripts/test-annotate-server.sh
38:run "build"           bash scripts/build.sh
```

Ten lines, three shapes of negative control, deliberately different.

One: the gate selftest, four plus one. Four constructed errors and one clean tree:

```
ok   missing en page is reported
ok   unknown status is reported
ok   short draft is reported
ok   code drift between editions is reported
ok   clean tree passes every check
```

The last line is the underrated one. The first four prove the checks can fire; the fifth proves they do not fire at a clean tree. Drop it and a checker that rejects everything still collects four oks. It runs first in `verify.sh`, under a comment: a checker that has quietly lost the ability to fail reports success for every step after it.

Two: the acceptance selftest, four controls. Each breaks exactly one thing on a copy of the clean fixture and asserts that a named check refuses:

```
ok   codebook bumped to v9: codebook version pinned refused (1 failing check(s))
ok   declared class with no items: every class has support refused (2 failing check(s))
ok   a single sheet: two raters refused (1 failing check(s))
ok   stale id from an older packet: sheets match packet refused (1 failing check(s))
```

The count in the parentheses is itself an assertion. Bumping the codebook version should fail *one* check; if two fail, the edit touched something else as well and the control is no longer testing the thing it claims to test.

Three: unit tests. Of forty-seven, `tests/test_truth.py` gives every alarm a positive and a negative: `alarm_perfect(1.0)` must not be `None`, and `alarm_perfect(0.93)` must be `None`. Without the second assertion, replacing the function body with `return "..."` keeps the suite green.

A gap has to be written down, but it is not provenance. The four acceptance controls hit checks 1, 2, 6 and 8; check 3 is covered by `round-1` plus `accept is honest`; check 5 goes red as a side effect of the declared-class control, which fails two checks at once. What has no negative control is **check 4 (agreement above floor) and check 7**: nothing drives the coefficient under the floor, and the `8/8 checks passed` from section one, with `"x"` as provenance, is the evidence that check 7 slips through. The book left check 7 unfixed: fixing it requires first deciding what counts as a true statement, which has no cheap mechanical test, and a control on character counts or keywords would make the cell look guarded, which is worse than a visible gap.

## What a new probe has to ship with

Five items. Miss one and the probe is decoration; each item answers a failure that has already happened here.

One: a test that fails on the old code. One assertion that the probe fires, one that it stays quiet, and both able to go red against the version without the probe in it. If the test is green on the old code you shipped documentation.

Two: a control in the acceptance-selftest shape. Break one thing on a clean copy, assert the named check refuses, and assert the failing count is 1. Chapter 11 set the precedent when it fixed an output line mixing two denominators: someone could put that line back in a later refactor, so the test was part of the fix.

Three: one `run` line in `scripts/verify.sh`, with a name that matches the command in the chapter word for word. Mismatched names mean nobody can map a report number back to a CI log six months later — and every cell in this chapter rests on that line being reproducible by someone else.

Four: one sentence in the docstring, "what it cannot catch", identical to the sentence in the chapter. An unwritten boundary becomes a theorem in the next reader's hands; written down, it is a tool with a known blind spot that can be combined with others.

Five: an output line that carries its own denominator, and a test that pins it. `raw 0.870 over 54 pairs (6 dropped)` is the template: value, denominator and exclusion count on one line. A line that prints only `ok` tells nobody how narrowly it passed.

The one most often skipped is the first: it asks for a test that goes red, and going red earns nothing visible at commit time. The only rebuttal here: of all the probes you write, that red test decides whether they still fire tomorrow.

## What this chapter does not prove

This catalogue covers five shapes that have already left marks in `aam/` and `tests/`. A probe for the sixth shape has to wait for a sixth failure, and that failure is currently in neither the code nor the CI — nothing here can tell you what it will look like.

## Summary

1. A probe is legitimate because it can go red, not because it exists. Four of five cells run; the fifth, pre-annotation anchoring, is unmeasured in this repository, and what it gets is a three-arm design rather than a number.
2. Each probe's reach ends where its blind spot begins. Provenance checks non-emptiness only — `"x"` scores 8/8 — `alarm_perfect` catches an exact 1.000 and misses 0.999, `alarm_pooled_masks_strata` needs one stratum under 0.5, and the `dropped` count cannot tell correct exclusion from large exclusion.
3. `ok` and `None` are not "no problem": `ok` means not triggered, `None` often means not checked. With no stratum column, the alarm returns `None`, indistinguishable from every stratum being fine.
4. New probes ship as a set: a test that goes red, a control that breaks one thing, a `verify.sh` line, a sentence about the boundary, an output line with a denominator. Checks 4 (the floor) and 7 (provenance) have no negative control in CI, and that is this book's gap today.
