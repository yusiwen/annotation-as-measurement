<!-- status: draft -->

# Chapter 1 — A Real Failure

> **Thesis**: Five flattering numbers can all be true of a layer that does nothing. The common defect in annotation reporting is not a lie — it is self-certification.
>
> **Deliverable**: a criterion for what counts as evidence, and one operation that shows self-certification happening.

## What this chapter is about

Start with a report. Four lines:

This report is one I assembled from the usual shapes; the four numbers correspond to nothing this repository produces. The only lines you can recompute here are the ones `demo` prints further down.

| What the report says | The number |
|---|---|
| We labelled 10,000 items covering all 16 classes | 100% coverage |
| Two annotators reached 0.87 agreement | raw agreement 0.870 |
| The model's precision is 1.000 | precision 1.000 |
| Five validation rules caught all 40 injected faults | 0 escaped |

Each line earns a nod in a review meeting, and each can hold on a system that does nothing at all. This chapter takes the four lines apart and shows where each one breaks.

It is not a story about honesty. In 2024 *Computational Linguistics* published an unflattering piece of work: Klie, Eckart de Castilho and Gurevych took 591 papers that introduce text datasets, hand-coded each one, and asked how the authors managed annotation quality — did they say who annotated, did they compute agreement, did they adjudicate disagreements, did they validate the data. Most papers came out fine, but 30% of them did not. And the two most frequent errors were not omissions: they were mistakes. Misuse of agreement coefficients, and miscalculated annotation error rates.

The two share a property: both make a report look better. A coefficient with the wrong denominator usually runs high; an error rate with the wrong denominator usually runs low. So this is not a competence problem, it is an incentive problem — on a slide, "done well" and "done right" are the same pixels.

That is why the book opens with a failure. If the answer were "label harder", a timesheet would do. What is actually missing is a different set of tools: how to turn an annotation job into a measurement, and how to show the measurement holds. The rest of this chapter takes apart the five shapes that look like it holds.

Four lines, five breaks — the agreement line breaks twice: concentrated classes push kappa down, and blanks leave the denominator.

## Self-certification #1: precision of exactly 1.000

The cheapest one goes like this. Run your tool over the data. Save the tool's output as the ground truth. Score the tool against that ground truth. Precision 1.000, recall 1.000, F1 1.000.

That is not a measurement, it is a tautology. It answers "is the tool consistent with itself", a question that needs no data.

Nobody does this on purpose. It arrives in three mild forms: pre-labelling with the model and then counting only how much a human changed; scoring this version against last version's output and calling the difference an improvement; and using annotator A's answers as gold when scoring annotator B. The third is the most common and the most respectable — A is the expert, and an expert is supposed to be the answer key.

The probe is almost embarrassingly cheap: ask who produced the 1.000. If the answer is "we did", "the previous release", or "the person who agreed with it", it is not a benchmark, it is an echo. A real benchmark comes from outside the process: a field a registry declares, an external standard's ruling, or an independent measurement that took no part in this round.

The running case has one of these baked in. Chapter 13 shows three annotators' majority vote scoring exactly 1.000 against the fixture's "truth" — because the fixture fixes each item's truth first and only then draws answers at a preset accuracy, so majority vote recovers all 51 of them (two more are ties). The 1.000 is the fixture's construction, not the annotators' score, and the code raises an alarm on it.

## Self-certification #2: 100% of the injected faults

Write five validation rules. Generate faults as the complement of each rule — a checksum rule gets a sample with the last digit altered, an enum rule gets a value outside the list — then count how many the rules catch. Result: 40 faults, 40 caught, none escaped.

That looks like validation and is a tautology: the faults were built to the shape of the rules, so of course the rules recognise them. A key cut to fit the lock opens it every time.

Real faults do not grow to the shape of your rules. They look like this: the field is well-formed but means the wrong thing; the value is legal but belongs to last quarter; two records are individually valid and jointly contradictory. What these have in common is that none of them sits in the complement of your rule set.

A usable criterion: if the faults were constructed in order to validate, their recall is an upper bound, not an estimate. You may report it, but the sentence has to continue — "generated as the complement of rule X". Without that clause the number quietly turns from a bound into a capability.

## Self-certification #3: high agreement, and neither rater can say what they judged

This one hides behind real mathematics.

Take 50 items, 45 of which share one class. Two annotators agree on the 45 and split the remaining five between them:

| Metric | Value | What it computes |
|---|---|---|
| raw agreement | 0.900 | 45 of 50 identical |
| Cohen's kappa | 0.474 | after correcting for chance |
| Gwet's AC1 | 0.893 | a different chance correction |

All three are correct. Why does kappa fall to 0.474?

Kappa's chance term assumes both raters draw labels independently from their own marginals, and asks how often those draws collide. Here A's marginals are 45 "other" and 5 "billing"; B's are 45 "other", 3 "refund" and 2 "delivery". So

pe = (45/50) × (45/50) + 0 + … = 0.81

With po at 0.900, kappa is (0.900 − 0.81) / (1 − 0.81) = 0.09 / 0.19 = 0.474. Kappa is saying: two people drawing at random would already collide 81% of the time, so only nine points of agreement are real, and those nine are divided by the nineteen points that were available.

The problem is the assumption. Real annotators are not drawing independently — they read the same codebook, the same data, and the same business priors. When one class dominates, the independence assumption is furthest from the truth, and kappa drifts furthest from it.

AC1 replaces the assumption. It computes each class's share p, takes p(1 − p), and divides by (number of classes − 1). On this table the dominant class contributes only 0.09; all four classes together contribute 0.186, which over three degrees is pe = 0.062. So AC1 = (0.900 − 0.062) / (1 − 0.062) = 0.893. Same po, two different luck baselines, 0.42 apart.

Three consequences, all of which belong in the report.

First, kappa alone is not enough. Report raw agreement and the class distribution beside it. A raw 0.87 with a kappa of 0.47 reads like two annotators fighting; in fact they agree closely and the classes are simply concentrated.

Second, the threshold depends on the use. Krippendorff's convention is alpha at or above 0.800 for conclusions you can rely on, 0.667 to 0.800 for tentative ones, below 0.667 discard. That is a threshold for alpha, not for kappa. Treating 0.667 as sacred gets you the table above.

Third, agreement and correctness are different measurements. On those five items all three raters may be wrong, or one may be right while two are wrong together. Agreement answers "can two people execute this definition". It does not answer "is the definition right". That needs an external anchor, which is Chapter 13.

## Self-certification #4: the items both raters skipped

Sixty items, two annotators, each answered part of the set. The scorer walks the 60 and skips any item where either side is blank — and in a naive implementation those skipped items never enter the denominator. Worse, an implementation that treats two blanks as agreement (`None == None` is true) reports 1.000 when both raters skip the same half.

The probe is as cheap as the last one: exclude blanks, and print how many you excluded. In the running case only 54 of 60 items have both answers. Excluding the other six gives raw agreement 0.870; counting blanks as disagreement gives 0.783; counting them as agreement gives 0.883 — and if both raters skipped the same items while agreeing on the rest, that convention climbs all the way to 1.000.

Three conventions, three numbers, and the report usually contains one. So the rule in this book: every coefficient carries a parenthesis with n and the number of excluded rows — "kappa 0.842 (n=54, 6 blanks excluded)". If you cannot write the parenthesis, you do not know where the number came from.

## Self-certification #5: 100% class coverage

The first four live in the numbers. This one lives in the wording, which makes it harder to challenge: "our codebook covers all 16 classes."

That sentence is permanently true — 16 classes cover 16 classes. The question it avoids is: how many real items fall outside all 16.

In the running case, 7 of 60 messages ask whether a subscription can be paused. None of the six classes — billing, refund, delivery, account, product, other — is that. Of the seven, annotator B abstained on six with a recorded reason; annotator C forced them into the nearest class. That is not 11.7% noise, it is 11.7% of demand that was never modelled.

So coverage is not a property you claim, it is a quantity you measure: in a real sample, how many items no class can hold. The quantity has a name, the abstention rate, and it only becomes countable when an abstention must carry a reason. Chapter 12 turns that into a three-way triage.

## Why this report passes review

A fair question: how does something this obvious survive.

Because the review asks whether a step was done, not what the denominator was. You say "two annotators, agreement 0.87", and what the reviewer hears is: two people labelled it, and agreement was computed. All three boxes are ticked. Whether 0.87 was computed over 60 items or 54, he has no reason to suspect and nowhere to look.

This is a property of the form, not of the people. A report with one column called "agreement" has no physical place to write n; a report with one column called "accuracy" has no place to write who produced the truth. Numbers presented in a table with no room for the missing field can only ever look like that.

Which is why every fix in this book has the same shape: turn the missing column into a required field. Chapter 11 makes n and the exclusion count mandatory next to every coefficient, Chapter 13 makes provenance mandatory on every gold set, Chapter 14 turns eight checks into an exit code. None of these is "try harder". They make it impossible to pass while staying vague.

## So what counts as evidence

This book accepts three forms.

An external anchor: truth from outside the process. The strongest is a structured relation the source itself declares — a registry, a filing, an audit record — because it is reproducible and can be stratified by language or region. Next is a consensus of independent experts, remembering that adjudication is a vote and not a truth, so report how many adjudicated and by what rule. Weakest is the author's own labels, which are a lower bound and nothing more.

Blind agreement: two or more annotators, none of whom can see the others' answers, scored and reported with an interval and per class. It proves exactly one thing — that this codebook can be executed by two people. It does not prove the codebook is complete, and it does not prove the labels are right.

A gain on an independent held-out set: train on the new labels, evaluate on a set that took no part in annotation and was never seen by the pre-annotation model, and report the difference against the same budget spent on old data rather than an absolute score. This is the only evidence that the labelling produced anything.

Everything else — coverage, field agreement, a zero violation rate, a precision of 1.000 — is narration. It can be worthless while true, and very handsome while false.

## The command

```bash
python3 -m aam.run demo
```

You get a report with seven groups of numbers: raw agreement 0.870, kappa 0.842, AC1 0.845, alpha(A,B) 0.844, alpha over three raters 0.695 — 0.844 and 0.845 are two different coefficients (pairwise alpha and Gwet's AC1), not one number rounded two ways — plus the paradox table's 0.900 / 0.474 / 0.893, the span figures 0.750 strict and 0.967 tolerant, and majority vote at 1.000 with its alarm. All of it comes from the synthetic fixture in `data/fixture/`, which carries four deliberate defects described in Appendix D.

Then do one thing with that report: label each number by its source — external anchor, blind agreement, held-out gain, or none of the above. A number with no source is one of the five shapes in this chapter.

## What this chapter does not prove

This chapter teaches one thing: how to recognise self-certification. Sampling is Chapter 9, blindness is Chapter 10, coefficients and intervals are Chapter 11. A number that survives all five probes is not thereby certified — it is only shown not to be self-certification, and whether the labels are right only an external anchor can answer (Chapter 13). Every fixture reading quoted here is a synthetic demo value.

## Summary

1. The core defect in annotation reporting is not fabrication but self-certification: proving a process with its own output.
2. Suspiciously good numbers have five familiar shapes: gold copied from the system, faults built to the rules, concentrated classes pushing kappa down, blanks scored as agreement, and coverage claimed rather than measured.
3. Each has a cheap probe, and a probe is worth having only when it runs as a command in CI.
4. This book accepts three forms of evidence: an external anchor, blind agreement, a gain on an independent held-out set. Everything else can hold on a layer that does nothing.
