<!-- status: draft -->

# Preface

> **Thesis**: Annotation is a measurement: there is a thing being measured, a rule someone else can execute, an error you can estimate, and a chain of evidence another person can rerun. Take away any one of those and what you hand over is a pile of labels, not a dataset.
>
> **Deliverable**: four questions to ask of any labelling report, and the chapter to open for each one it fails.

## What this chapter is about

This book is addressed to a situation rather than a job title.

The situation: you owe someone a labelled dataset, and that person will make a decision with it — train a model, ship a rule, sign an external claim. You have to convince them the data can carry that decision. The convincing happens in a weekly meeting, an acceptance call, or a one-page email. On that page: coverage 100%, agreement 0.87, precision 1.000. All three can hold on a system that does nothing at all, and Chapter 1 takes them apart one at a time.

The people in that situation have different titles — annotators, vendor leads, the ML engineer who owns the data budget, the researcher who has to write the methods section — and they need different things. They need one common thing: to replace *I think this set is fine* with *here is what this set supports and what it does not*. Everything in the book serves that sentence.

## Three rules

**The specific beats the plausible.** Not "agreement matters" but "raw agreement 0.870, κ 0.842, n=54, six blanks excluded". Not "be careful with pre-annotation" but "once answers are pre-filled, human agreement inflates, because both raters were anchored on the same suggestion". Plausibility buys a nod; a specific number buys a decision. Wherever a sentence could have been replaced by "it is important to note", it was cut, including in my own drafts.

**Mechanism before vocabulary.** The κ formula arrives only after the independence assumption has been explained (Chapters 1 and 11), and "coverage hole" arrives only after you have read the seven messages asking to pause a subscription (Chapter 3; Chapter 12 turns it into a class). The reverse order also works, which is the problem: hand a reader a term first and they keep the term and lose the phenomenon, because every later sentence reads as a definition of the word rather than a description of the data.

**No code that was not run.** Every block of output in this book came from a command in the repository, and each block is byte-identical across the two editions, which the gate enforces. The price is a thinner book: a few examples I wanted to include are gone because they never ran clean.

## Four ways in

You do not have to read front to back.

**If you are annotating** — today, or tomorrow morning: Chapter 4 (the four parts of a codebook), Chapter 5 (boundaries and precedence), Chapter 7 (decidability), then Chapter 12. The first two show where the codebook in your hands will seize up; Chapter 12 tells you which of three kinds of disagreement the stuck items belong to — usually not "I got it wrong" but "the codebook did not say". Add Chapter 8 on the day someone hands you pre-annotated data.

**If you commission or accept the work** — writing the statement of work, receiving the delivery, signing off: Chapter 1 for the criterion, Chapter 9 for how much to sample and how to set quotas, Chapter 10 for how blindness is constructed rather than requested, Chapter 11 for the minimum a coefficient has to be reported with, Chapter 14 for eight checks that can exit non-zero and the fields an acceptance report needs. The five templates in Appendix B are meant to be pasted into a contract.

**If you are the ML engineer** — your job is to train on this set and claim a gain: Chapter 2 decides whether that gain can be attributed to the annotation at all, Chapter 9 decides whether your test set is genuinely held out, Chapter 13 ranks truth sources into four levels and shows what provenance line each one supports, Chapter 14 is the pre-delivery check, and Chapter 16 is worth reading before you buy another round.

**If you are a researcher** — writing the methods section, hoping someone reproduces it: Chapters 3, 11 and 13 are the spine, Chapter 15 gives five ways a set lies, Appendix A settles whether we mean the same thing by the same word, Appendix C maps the standards and regulations that apply.

If you have one day: Chapters 1 through 3. They teach no method. They teach you to recognise five kinds of self-justification in someone else's report, after which the rest of the book has something to attach to.

## Four questions

Beyond the four paths, the common core is four questions. Ask all four of any labelling report put in front of you. They will not make a dataset good; they keep you from endorsing something nobody measured.

**One: what is the denominator, and how many items were excluded?** "Agreement 0.87" can be 0.870 (n=54, six blanks excluded) or 0.883 (blanks counted as agreement) — same data, two treatments. No denominator, no place in a conclusion (Chapter 11).

**Two: who supplied the truth, and did it come from inside or outside the process?** If the answer is "we did", "the last version" or "whoever agreed with it", it is not truth but echo, and any precision computed against it measures self-consistency (Chapter 13).

**Three: can a second person execute this codebook?** Not "read it" — reading is comprehension; executing is making the same call at the boundary. Without a blind round and an interval, the question has no answer (Chapters 10 and 11).

**Four: does this data measure the same quantity as the decision it has to support?** A set that labels abusive versus not cannot carry a decision about overall user experience; swap the indicator and validity breaks (Chapter 2).

All four answered means the conversation can continue. One left unanswered means you should not sign the acceptance form.

## Running the code

Python 3.11 or newer, no third-party packages. Two commands to start:

```bash
python3 -m aam.run demo    # the seven numbers the book turns on; synthetic fixture
bash scripts/verify.sh     # gate, tests, fixture, acceptance, both builds; non-zero on failure
```

`demo` prints the seven readings from the running case: 60 messages, 6 classes, 3 raters; raw agreement for A and B 0.870 (n=54, six blanks excluded), κ 0.842, AC1 0.845, α over three raters 0.695; span overlap 0.750 strict and 0.967 with tolerance; majority vote scoring 1.000 against the fixture's "truth" and tripping an alarm. Every one of those is a demo value on a synthetic fixture, not a result from any real system — the fixture sets each item's truth from a template first, then draws three answers at preset accuracies of 0.90, 0.85 and 0.80, which is why majority vote recovers it. That is the fixture's construction, not the annotators' score; Chapters 1 and 13 each say so once.

`verify.sh` is how the book verifies itself: gate, unit tests, fixture check, the acceptance script in both directions, and both language builds. Any failure exits non-zero. When you write acceptance for your own data, copy its shape, not its contents (Chapter 14).

## What this book will not do

**No price list.** Cost per thousand items, items per hour — those move by an order of magnitude with language, class count, criterion density and rework rate, and I have not measured them. Chapter 16 gives the structure of a cost model (person-days × (1 + review rate) × rework factor); the coefficients are yours to fill.

**No prophecy about machines replacing annotators.** Models can cheaply absorb part of pre-annotation and part of QA; Chapters 8 and 16 describe the mechanism of each. Whether humans are still in the loop in ten years is not a question this book can answer, and pretending otherwise trades your attention for the author's relevance.

**No unmeasured number dressed as a conclusion.** Where the book should have measured something and did not, it says *not measured* in those words, and Chapter 16 has a section with exactly that title. This is the rule easiest to break, because a good-looking number reads like an argument and is only a wish.

## Summary

1. The subject is not the annotation industry but a situation: you owe a dataset and must convince someone it can carry a decision.
2. Three rules — specific over plausible, mechanism before vocabulary, no unrun code — set both the density of this book and its limits.
3. Four reading paths follow the situation you are in; the shortest is one day on three chapters that only teach you to spot five kinds of self-justification.
4. Four questions — denominator, source of truth, executability of the codebook, whether the quantity matches the decision — and one unanswered is enough to withhold a signature.
5. Two commands: `python3 -m aam.run demo` for the seven readings, `bash scripts/verify.sh` for how the book accepts itself.
