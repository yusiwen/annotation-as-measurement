<!-- status: draft -->

# Appendix D — The Running Case and Its Licence

> **Thesis**: A fixture answers for its own mechanics and nothing else: it makes every failure in this book replayable with one command — which is exactly why it can say nothing about real data.
>
> **Deliverable**: a spec you can recompute (60 messages, 6 classes, 3 raters, 4 deliberate defects), a table pairing each number with the command that produces it, and the licence terms.

## What this chapter is about

One sample carries the whole book: 60 support messages, 6 classes, three raters A, B and C. The 0.870 in Chapter 1, the κ of 0.842 in Chapter 11, the 0.750 and 0.967 in Chapter 6, the 7/8 in Chapter 14 — all of them are readings off the same set of files.

This appendix does two jobs. First, it makes those readings recomputable by someone else: where the files are, what generated them, which four things are broken on purpose, and which command produces which number. Second, it draws the limit. The text was written by the author from templates and the labels were injected at preset probabilities, so the fixture measures the code. It does not measure your business.

## Five directories, fifteen files

| Path | Contents | Who reads it |
|---|---|---|
| `round-1/items.jsonl` | 60 lines, `id` and `text` only | packed into a packet and sent to annotators |
| `round-1/codebook.json` | codebook v1: 6 classes, three precedence rules, abstention codes | shipped with the packet |
| `round-1/ann_a.json`, `ann_b.json`, `ann_c.json` | the three sheets, with `answers` and `notes` kept apart | agreement and acceptance |
| `round-1-clean/` | the same round with C's four abstentions given a reason (`ambiguous`) | Chapter 14's positive control |
| `spans/items.jsonl`, `ann_a.jsonl`, `ann_b.jsonl` | order-id spans over the same texts, one file per rater | Chapter 6 |
| `keys/round-1.truth.jsonl` | 60 lines of answer key, **never sent to an annotator** | only `aam.run demo` |
| `concentrated/README.md` | the hand-built 50-item table behind the kappa paradox | Chapters 1 and 11 |

5 + 5 + 3 + 1 + 1 = 15, which is the number `--check` prints at the end.

The location of the answer key deserves a sentence of its own. `keys/` is not an input to the packet: `aam.packet.build` carries only `id` and the evidence fields out of `items.jsonl`, and the last line of the build probe is `built keys ['id', 'text']`. Someone holding a packet therefore cannot reach the truth by any route. All they can do is compare their own judgement with somebody else's — the shape Chapter 10 asks for.

## How it is generated

The generator is `scripts/build-fixture.py`, seeded twice: `Random(20261214)` for the texts, `Random(7)` for the votes. 60 = ten templates per class; the last seven of the ten `other` templates are overwritten with messages about pausing a subscription, and their truth is set to `unlabelled`. The distribution is therefore not a tidy 6 × 10:

| Truth | billing | refund | delivery | account | product | other | unlabelled |
|---|---|---|---|---|---|---|---|
| Items | 10 | 10 | 10 | 10 | 10 | 3 | 7 |

Labels are injected at a probability: A 0.90, B 0.85, C 0.80. Those are parameters of the generator, not the skill of an annotator. The demo's `raters {'a': 0.943, 'b': 0.906, 'c': 0.857}` is what this seed drew over the 53 items that have a truth — A happens to hit 50 of them, and 50/53 = 0.943. An injected 0.90 coming out as 0.943 is not a bug in the builder; it is what 53 draws do. A builder whose three numbers came out exact would be the one to distrust. C's 0.857 has 49 in the denominator: 53 minus the four items C left blank.

## The four deliberate defects

**One: seven messages no class can hold** (`q054`–`q060`). None of the six classes in codebook v1 covers "pause my subscription", so these seven carry `unlabelled` as truth and every accuracy figure excludes them. The two independent raters respond differently: B abstains on six of them with the note `uncovered`, and on the seventh (`q060`) picks a class anyway; C abstains on none and forces all seven into the nearest class.

Watch the counting here. **An abstention count sizes this hole at six; the hole is seven.** That is 7/60 = 11.7% of the sample outside the codebook, and one item left no trace in the abstention data at all. Only the truth file sizes the hole; abstentions alone undercount it.

**Two: B's six abstentions cut the pairing to 54.** A and B never form a pair on those six items, so they leave the denominator: `raw 0.870 [0.756, 0.936] pairs 54 (dropped 6)`. The same sheets scored with blanks counted as disagreement give one number, with blanks counted as agreement another. This is where Chapter 1's rule comes from — every coefficient carries a bracket with n and the number of dropped items.

**Three: C's four unexplained abstentions** (`q004`, `q017`, `q033`, `q048`). The abstention exists, the reason does not, so it cannot be mined. Chapter 14's third check refuses here: `10 abstention(s), 4 without a reason`, 7/8, exit code 1. Note that 10 is the total (B's 6 plus C's 4), not 4. `round-1-clean/` changes one thing — it gives those four a reason — and lands on 8/8, exit code 0. That pair of directories is the only single-variable control in the book.

**Four: B's order-id span is off by one leading space.** `q004` reads `There is a charge on my statement for order ORD-2184 I never placed`. A records `[44, 52]` — `ORD-2184`. B records `[43, 52]` — ` ORD-2184`, having started at the space. The shift only lands on items carrying an order id, so it is 13 items out of 60, and B misses `q002` and `q041` outright. Strict matching gives 0.750 (45 exact / 13 overlap / 2 none) — those 13 overlaps are the 13 shifted items; a ±1-character tolerance gives 0.967 (45 exact / 13 near / 2 none). One disagreement, two boundary policies, two numbers — Chapter 6 stands on that gap.

## What these numbers are, and are not

| Number | Where it comes from | What it establishes |
|---|---|---|
| 0.870 · 0.842 · 0.845 · 0.695 | `aam.run agree data/fixture/round-1` | four coefficients over the same sheets disagree; the last counts 60 items, the first three count 54 pairs |
| 0.750 · 0.967 | `aam.run spans data/fixture/spans` | a boundary policy can score one disagreement as 0 or as 1 |
| 0.900 · 0.474 · 0.893 | `aam.run demo` (the 50-item table in `concentrated/`) | with classes this concentrated, κ and AC1 part company by 0.42 |
| 1.000 and the alarm | `aam.run demo` | a gold set copied from the judged system hits the ceiling, and the alarm still names it |
| 7/8 against 8/8 | `aam.accept` on the two directories | an exit code can keep "abstained without a reason" out of a delivery |

**0.870, 0.842, 0.750 and 0.967 are demonstration values, not measurements of any real system.** Change the seed, edit one template, add one more abstention on B's sheet, and all four move. What they establish is one thing: **each mechanism reproduces.** Every deliberate defect has a command and an output you can recompute, and anyone who clones the repository and runs `bash scripts/verify.sh` gets the same lines on their own machine. What they cannot establish is in the section below.

The third row of that table hides a useful counter-example. `concentrated/README.md` is the hand-written note for the 50-item table, and it says `kappa 0.444, AC1 0.878` — not the 0.474 / 0.893 the demo prints. `--check` guarantees that file is byte-identical to the string inside the builder; it does not guarantee the sentence is arithmetically right. Trust Chapter 1's derivation and the demo's 0.474. The book keeps its own example close: **byte-identical and correct are two different properties.**

## Recomputing

```console
$ env -u PYTHONPATH python3 scripts/build-fixture.py --check
fixture: 15 file(s) match the builder
```

Three warnings.

First, without `--check` the script **rewrites** all fifteen files. Look at `git diff` before committing after a fixture edit, or you will commit the rewrite on top of your change.

Second, `--check` rebuilds everything in memory and compares byte for byte. A missing file, an extra file, a one-byte difference — all of them count as drift. `README.md` is the single exemption; it is not the builder's business.

Third, `bash scripts/verify.sh` runs exactly this line in its `== fixture ==` stage. That is why the four defects, and the numbers they produce, cannot quietly turn into a more flattering version of themselves six months from now.

## Licence

- **Prose** is CC BY-NC-SA 4.0; the full text is `LICENSE-BOOK.md`. You may republish, adapt and translate it with attribution, for non-commercial use, under the same licence.
- **Code** is Apache-2.0; the full text is `LICENSE`. Commercial use and closed-source redistribution are fine, provided copyright notices and change notes are kept.
- **The fixture** — `data/fixture/` and `scripts/build-fixture.py` — carries the code licence, Apache-2.0. The text is synthesised from templates and contains no real user data. Replacing it with a sample of your own requires nobody's permission.
- **Quoting a number** means quoting the command with it. "κ of 0.842" on its own is a conclusion; the same figure next to the three lines `agree` prints is a checkable conclusion.

## What this chapter does not prove

It cannot give you an agreement rate, an abstention rate, or a rater's skill for any real business. The 60 synthetic messages carry no real distribution of demand, no fatigue, no training effect, and not one disagreement that was not anticipated — all four defects were written in, so all four land where they were aimed.

## Summary

1. The fixture is 60 messages, 6 classes, 3 raters and 4 deliberate defects across 15 files; `--check` recomputes it byte for byte and goes red on drift.
2. 0.870 / 0.842 / 0.750 / 0.967 are demonstration values: they show that the mechanisms reproduce, not how any system performs.
3. The answer key lives in `keys/` and cannot travel in a packet: `built keys ['id', 'text']`.
4. Prose is CC BY-NC-SA 4.0; code and fixture are Apache-2.0.
