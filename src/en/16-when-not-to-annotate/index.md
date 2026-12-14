<!-- status: draft -->

# Chapter 16 — When Not to Annotate

> **Thesis**: Annotation is the last resort: if a rule, a natural label or synthetic data will do, do that first.
>
> **Deliverable**: what each of the four substitutes measures, what it costs and when it fails; the ordering rules → after-the-fact annotation → model → in-flight annotation; a stop criterion settled by three numbers and four conditions; a cost model in person-days × (1 + review rate) × rework factor; and the design of a comparison this chapter did not run.

## What this chapter is about

The previous fifteen chapters answered how to turn a pass into a measurement; this one asks an earlier question: whether to run it.

A support team with thirty thousand tickets almost always opens the project the same way: label thirty thousand tickets, then train. Nobody objects; it looks like the only path. It is a hypothesis, and a cheap one to kill: how far a rule set gets, how much traffic already carries a natural label, and what a thousand more labels buy are all estimable before the first item is drawn.

The difficulty is procedural, not technical. A per-item price is a number everyone in the room can compute; forty lines of regex comes with no quote, and the latency of a natural label never appears in a schedule. Annotation is visible work and its substitutes are invisible work — the same incentive as Chapter 1: doing it beautifully and doing it correctly look identical in a spreadsheet, and "we annotated" looks better than "we did not need to".

The chapter does not argue for less annotation. It offers decisions: what to try first, when to replace it, when to stop.

## Four substitutes, and what each one measures

| Substitute | What it measures | Price (assumptions, this chapter) | When it fails |
|---|---|---|---|
| Rules | Whether the criterion you wrote can be executed | 2–3 person-days to write, 0.1–0.2/week to maintain | Wording changes; the rule keeps firing silently |
| Weak supervision | How far a set of labelling functions corroborates itself | 0.5–2 person-days per function, plus 100–300 calibration items | The functions correlate, so agreement is not evidence |
| Natural labels | Decisions users have already made | Zero annotation days; latency from a day to a quarter | You only see the items the system decided on |
| Synthetic data | The generator | Minutes per thousand items | The generator and the real problem diverge |

The prices are assumptions, not vendor quotes: nothing in this chapter was measured, and the last section turns that into a task. Rank the four by evidential strength, not price: rules hand you a readable error list, weak supervision weights over functions that corroborate each other, natural labels a real but skewed denominator, synthetic data the generator.

## Rules: they measure the sentence, not the model

A rule is a codebook criterion in executable form. Writing "an item containing `invoice` and `twice` is billing" already pushes the criterion to where somebody else can run it, which is what Chapters 4 and 5 ask for. Rules are not the enemy of annotation; they are the codebook's first execution.

What it measures is neither model capability nor truth but whether the sentence fires correctly on real data. The denominator is the items it fires on, not all items; the gap is coverage, and coverage belongs in the same sentence as precision — otherwise a rule that recognises three phrasings reports 0.99 and means nothing.

Price (assumption): twenty to sixty lines per class, three classes to start, two person-days. Maintenance is a weekly cost, not a project cost. Annotation is a one-off; a rule set is a subscription.

Failure: drift. Gama et al. define it cleanly in their survey (ACM Computing Surveys 46(4), 2014): the relation between input and target changes over time. The trouble with rules is that drift is silent: new phrasings miss the regex, the items fall into the default class, and field-level consistency still reads 100%.

So report a rule by time bucket, never pooled. A pooled 0.90 can be 0.97 three months ago averaged with 0.80 last month. A probe that fits in a weekly note: sample fifty fired items, count three boxes — right, wrong, cannot tell. When the third box passes one in five, the rule has become a guess.

What is expensive about rules is not writing them but that their errors are readable: every miss points at a line. That makes a rule set the only thing that gives a first baseline and a first error list at zero labels.

## Weak supervision: it measures agreement between functions

Programmatic labelling means writing functions that each vote on some items and abstain on the rest; a generative model weights them by how they agree and disagree, and merges the votes into a label. Snorkel is the packaged version of that idea (Ratner et al., PVLDB 11(3), 2017).

What it measures: with no gold set, the weights can only come from agreement, so agreement becomes the only evidence there is. It does not measure truth; it measures how far these functions corroborate each other. Say so in the report, because it bounds the claim.

Price (assumption): half a day to two days per function, which is usually cheaper than people expect. What you cannot skip is a small hand-labelled calibration set, 100 to 300 items, used to check that the merged labels are not simply the functions' shared prejudice. That part is annotation.

Failure: correlation. Two functions that query the same lexicon, come from the same knowledge base or were written by the same person are not two votes; they are one vote cast twice. When correlation is high, shared error passes as independent evidence, weights are inflated, coverage is inflated, and the report shows nothing unusual. This is Chapter 1's first self-proof with five functions instead of one: manufacturing evidence and then grading against it.

The probe is cheap: build a pairwise agreement matrix. Any pair above 0.95 on the same items gets merged into a single vote and the pipeline is re-run; the drop in coverage is the amount double-counted. A coarser version: delete five functions. If coverage falls two points, those five were always one vote. A function that never abstains contributes almost nothing to the weights while pulling consensus toward itself, which is why a healthy set is half narrow.

## Natural labels: they measure decisions already made

Refunds, repeat complaints, escalated tickets, returns, conversion after a click. Nobody labels these, and they sit closer to the outcome you care about than any annotation sheet. They are the only free substitute, and the easiest to misuse.

What it measures: whether the system's judgement was right on the items the system handled. Read the subject of that sentence again — not all items.

Price (assumption): zero annotation days, paid for elsewhere. Latency is one: a refund settles in a week, a quarterly reconciliation in ninety days. Coverage is the other: items that were decided are never a random sample.

Failure: the feedback loop. The system only processes what it routed, so items it never surfaced never acquire a label. Train on these labels and the model learns the routing policy of the day, not the problem. Chapter 1's self-proof replays one level up: last version's decision used as gold for this version. The literature calls it the selective labels problem (Lakkaraju et al., KDD 2017): whether an outcome is observed depends on a human or legacy decision, and the unobserved part is not in the sample.

A probe you can run weekly: decided coverage, the share of items carrying a natural label, stratified by class and by source. Where a class sits below thirty percent, natural labels from that class cannot evaluate a model — not because precision is low, but because the denominator is not the population you claim. That belongs on the dataset card; the next team will not compute it.

Ordering follows too: natural labels appear only after the fact, fitting after-the-fact evaluation rather than in-flight decisions — unless you randomise what gets shown, forcing some items in front of users. That is where the next section's order comes from.

## Synthetic data: it measures the generator

The generator writes the text and the label together, so they share a source. That is not a defect of synthetic data; it is the definition.

What it measures: the generator's preferences. The skew is not random; it runs along three seams. Vocabulary: template sentences have no long tail of real phrasing. Boundaries: the generator does not produce ambiguous items, because ambiguity takes a person to adjudicate. Difficulty: it does not produce items nobody can call, so the abstention rate is identically zero.

Price (assumption): minutes per thousand items, near enough to zero. The expensive part is writing the generator correctly, which requires real samples: you need real failure shapes before you can generate decent negatives.

Failure is quietest on recall. The recall you measure is a ceiling: the generator labels exactly the patterns it generated, the negatives come from the same templates, so recall approaches 1.0 by construction. Chapter 1's second self-proof has the same shape — faults generated by complementing the rules, rules catching every one — except that generator was called a validator, this one a data generator.

This book is its own example: the sixty messages under `data/fixture/` come from `scripts/build-fixture.py`, labels injected at preset accuracies of 0.90, 0.85 and 0.80. Every 0.870, 0.842 and 1.000 here is a demonstration value. Appendix D states the conclusion you can quote directly: **synthetic data cannot estimate agreement in a real setting**. The fixture's `label_provenance` says the same thing in machine-readable form: `self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system`.

The criterion is two lists. Synthetic data can build hard negatives (the items a human also hesitates over), stress a pipeline, and dry-run a new class to see whether its boundary fights an existing one. It cannot estimate real agreement or real recall. A report claiming that synthetic data proves a rule reaches 0.9 is reporting its own generator.

## Order: rules before models, after-the-fact before in-flight

Four steps, each one consuming the previous step's output: rules (zero labels, two person-days) → after-the-fact annotation (the expensive one, producing the first truth) → model (needs labels to train) → in-flight annotation (human-in-the-loop, active learning; needs a model to run).

The chain follows from definitions, not taste. Without labels there is no model; labels appear only after the fact; therefore in-flight annotation is the third step. Skip to human-in-the-loop and the number is uninterpretable: you cannot tell whether the person in the loop is correcting or confirming. That is the bias Chapter 8 describes: the default has answered once, disagreeing costs more than answering, so the acceptance rate rises through the interface and leaves no trace.

Every level needs an exit condition written in advance. A project without one does not label forever in any benign sense; it keeps reporting slightly better numbers whose intervals overlap.

The other common ordering mistake is to build the model first and add rules after. A rule's value is the readable baseline it gives you at zero labels; bolted on afterwards it becomes a footnote to the model, useful for explaining it and useless for replacing it.

## The stop criterion: which numbers, compared against what

Stopping is not "we have enough" but "the next batch earns less than reviewing it costs" — decidable, or it is a mood.

Three numbers:

1. **Gain Δ** — the difference on the held-out set after adding a thousand freshly labelled items. Report the difference, not the absolute score (Chapter 1: only gain on an independent held-out set shows the pass produced anything).
2. **Interval** — the interval around Δ. Chapter 11 says this step is not implemented: compute it yourself and ship the code, or mark it unmeasured in the report too. Its width is the smallest effect you can see; an effect smaller than the width was not measured, which is not the same as absent.
3. **Review person-days R** — the review cost of this batch, computed as in the next section.

Four conditions; all four have to hold:

- Two consecutive rounds of a thousand items each, with Δ's interval crossing zero both times and its upper bound converted at the metric's price per point into money, then divided by the cost of a person-day into days, still below this batch's review cost R — both unit prices are explicit inputs written beside the line, not hidden constants;
- A half-width above 0.02 on both intervals — wider than the gain you are after. Another thousand at a time buys noise; move to five thousand at once, or stay put;
- The rule arm no more than 0.02 behind the annotation arm on the same held-out set (0.02 is a target, not a measurement; the next section says how to test it);
- Abstention rate moving less than one point across the last two rounds, with no new-class candidates. That one is about coverage: once coverage is stable, more labels no longer change the codebook.

One more condition outranks the four: **where Δ's interval lies entirely below zero, stop** — the labels are making the metric worse, and the answer goes back to the codebook and the definition, not to more data. The first condition reads the interval for value, the second for resolution; the last two judge cost and coverage. Five conditions belong in the same place, because stopping is never one reason. It is several reasons arriving together.

Stopping is not idling. The freed person-days go into definitions and acceptance: sharpen the criteria (Chapter 4), wire the eight checks into delivery (Chapter 14). One sentence you can paste into a plan: "from round three, thirty percent of the annotation budget moves to codebook and acceptance."

## The cost model: person-days × (1 + review rate) × rework factor

"0.4 yuan an item (about five cents)" leaves out three things: review, rework and abstentions.

Count person-days instead, with three factors:

- Person-days per round = items ÷ items per person-day;
- Review rate = reviewed items ÷ all items. Under a blind double pass it is 1.0, and that is the most commonly dropped term — a per-item quote almost never includes a second reader;
- Rework factor = 1 + the share that has to be relabelled. The moment the codebook changes, old labels are either reprocessed or declared on the dataset card (Chapter 12) — invisible in a per-item contract.

```bash
# five thousand items; the quoted price hides review and rework
awk 'BEGIN{ a=5000/400; r=0.30; k=1.25; d=a*(1+r)*k
  printf "labelling %.1f  with review+rework %.1f  min/item %.2f -> %.2f\n", a, d, 480*a/5000, 480*d/5000
  printf "rules 26 weeks %.1f  annotation 2 rounds %.1f  ratio %.1f\n", 3+0.2*26, d*2, d*2/(3+0.2*26) }'
```

You should see `labelling 12.5  with review+rework 20.3  min/item 1.20 -> 1.95`, then `rules 26 weeks 8.2  annotation 2 rounds 40.6  ratio 5.0`. The inputs are this chapter's assumptions: five thousand items, four hundred per person-day, a thirty percent review rate, a rework factor of 1.25. Substitute your own and the conclusion may invert, which is how the model is meant to be used.

Why it beats a per-item price: per-item pricing buries review rate and rework factor in the vendor's schedule and returns them as a surcharge or a delay, while the contract still shows one number. Person-days times factors puts both variables on the table.

Ask three questions before signing: does the price include review, how is rework billed, are abstained items billed at all. The third gets mumbled, and the abstention rate is the only quantitative entry into coverage holes (Chapter 12: 11.7% here).

## Not measured

This chapter contains no measured comparison. The repository has no rule arm, `aam/` has no rule module, `data/fixture/` is a synthetic fixture, and Appendix D already states that it cannot estimate anything real. Every number here — 0.02, one point, a thirty percent review rate, a 1.25 rework factor, 8.2 and 40.6 person-days — is an assumption or a target, not a result. The section is not a disclaimer: a number never measured looks exactly like one that was, and will be read as measured in someone's next report.

The experiment to run next has six constraints; drop one and the conclusion does not hold.

1. **One held-out set** — at least two hundred items, stratified, real data, never used to build any arm, kept in a read-only directory.
2. **One budget** — twelve person-days, split three ways.
3. **Three arms** — a rule arm (two person-days writing rules, zero labels), an annotation arm (twelve person-days), a hybrid arm (two plus six person-days of correction).
4. **Vary the label source only** — same codebook, same held-out set, same scoring script, same scorer.
5. **Report three numbers** — score and interval on the held-out set, total person-days to reach it, maintenance person-days after three months.
6. **Write the verdict first** — if the rule arm's interval overlaps the annotation arm's and it costs less than half the person-days, ship the rules.

The design has limits: two hundred items resolve only large differences; separating 0.02 takes thousands (Chapter 9's table); it speaks about one task, not a family.

## What this chapter does not prove

Substitutes do not fix an unclear definition. That has to be fixed wherever it appears.

Concretely: a rule that scores 0.93 does not tell you whether it measures the construct you care about. It tells you that this criterion can be executed. The construct question has no substitute; it goes back to Chapter 2.

## Summary

1. Annotation is the last resort. The four substitutes line up by evidential strength: rules give a readable error list, weak supervision gives agreement between functions, natural labels give a real but skewed denominator, synthetic data gives the generator.
2. Each fails in one specific way: rules drift and do not complain; labelling functions correlate and agreement passes as evidence; natural labels see only decided items, so Chapter 1's self-proof reappears at the system level; synthetic data diverges from the real problem.
3. Synthetic recall is a ceiling, and the generator labels exactly what it generated. This book's fixture is synthetic data, so Appendix D's sentence — synthetic data cannot estimate agreement in a real setting — governs every number in this chapter.
4. The order follows from definitions: no labels, no model, and labels only appear after the fact. Rules first, then models; after-the-fact first, then in-flight.
5. Stop on three numbers and four conditions; cost with person-days × (1 + review rate) × rework factor. None of it is measured — next round, same held-out set, same budget, only the label source varies.
