<!-- status: draft -->

# Appendix A — Terms

> **Thesis**: The same word means different things in three traditions, so half of a review argument is people using one word for two quantities. This page aims at one thing only: knowing which tradition the other person is speaking.
>
> **Deliverable**: 27 working definitions in five groups, three worked cases of genuine ambiguity, and the rule that settles a conflict with the prose.

## What this chapter is about

Three traditions meet in one project. Content analysis (the Krippendorff line) asks whether two people can execute one definition. Machine-learning evaluation asks whether a number is real and whether it can be attributed. Inspection and acceptance asks whether this batch ships.

They share vocabulary and mean different quantities by it. The 27 terms below are defined in `data/terms.tsv`; this page is the readable edition of that file. Each entry is one sentence plus one concrete case, and every number in those cases is a demo value from the book's synthetic fixture, not an external benchmark.

## Reliability and validity

This group answers whether the exercise counts as a measurement at all. Order matters: first whether the label measures the thing it claims (validity), then whether a second person can reproduce it (reliability). Reverse the order and you get a tidy dataset about the wrong quantity.

- **construct**: the thing you actually want to measure; a label is only its indicator, and no interface has ever shown you "customer satisfaction".
- **indicator**: an observable, recordable stand-in someone else can re-check — "asked for a refund" is an indicator of dissatisfaction, imperfect but recordable.
- **validity**: whether the label measures what it claims; a codebook for "abusive" that raters apply as "is the tone polite" has zero validity at any agreement level.
- **reliability**: whether one definition can be executed twice the same way; it says nothing about correctness, because two people can be wrong in agreement.
- **inter-coder agreement**: whether two or more raters who cannot see each other's answers return the same answer; report it with n, the number excluded and the class distribution, or the denominator is unknown.
- **interval**: the uncertainty around an estimate; raw agreement 0.870 belongs in a report as 0.870 [0.756, 0.936], and a bare point estimate hides its own width.

## Codebook and criteria

This group is about turning a judgement into something another person can execute. Where the writing stalls, the criterion is not yet decided — and a class without a criterion gets a private rule invented at the boundary, by each rater, documented nowhere.

- **codebook**: classes, criteria, boundaries and abstention codes together; drop any one and the raters supply it themselves, each with a different version.
- **criterion**: an executable condition for putting an item in a class — one sentence, checkable by a third person, with no "or" in it.
- **precedence**: who wins when an item satisfies two classes; an unwritten precedence rule is not absent, it is one per rater.
- **unit**: how much a single label covers — a whole message, a sentence, a box, a span, an entity pair; change the unit and the agreement numbers stop being comparable.
- **granularity**: how coarse the units and the class split are; merging six classes into two lifts raw agreement from 0.870 to 0.963 while κ falls from 0.842 to 0.730 (Chapter 6), and the seven coverage holes in Chapter 12 get absorbed into a big class and leave the report.
- **abstention**: declining to label, with a reason code attached; abstention is a decision, the reason is the data, and an abstention without a code cannot be counted.
- **coverage hole**: an item that no class in the codebook can hold — in the book's fixture, the seven messages asking to pause a subscription (11.7%); that measures a need that was never modelled, not noise.

## Annotation in practice

This group covers who labels and what gets drawn. What these have in common: the credibility of the result is set by the arrangement, not by how conscientious the annotators are.

- **stratified**: sampling in batches by class, source, language or difficulty, each with its own quota; sample proportionally and the rare class never reaches a usable count.
- **hard negative**: a negative that shares surface features with the positives — "cancel my order" and "cancel my subscription" share three words and only one of them is a refund case.
- **blind round**: a round in which no rater can see another's answers; blindness is constructed (one token per person, a page that holds nobody else's answers), never requested.
- **pre-annotation**: the model proposes or pre-fills; it saves time and pushes every human judgement in the same direction.
- **anchoring**: the pull an existing answer exerts on later judgement; which is why agreement measured after pre-annotation is an upper bound rather than an estimate — it measures two people agreeing with the model.
- **blank**: no answer given; unlike abstention, which is a decision, a blank is a hole. Exclude it from agreement and report how many, or the denominator drifts.
- **tolerance**: the permitted boundary offset, written as a number; span matching is 0.750 strict and 0.967 at one character of tolerance, and those two numbers answer different questions.

## Truth and aggregation

This is the group where words blur most. Aggregation hands you a decision; truth demands a source. Both print as one accuracy figure and three decimals.

- **aggregation**: combining several label sets into one decision; majority vote and Dawid–Skene are both aggregation, and their output is a decision, not a fact.
- **truth**: the value treated as correct; aggregation is not truth — a vote's authority comes from the people voting, not from the world.
- **gold**: the label set used as the scoring baseline; it can come from inside your own process, in which case it is an echo, and precision 1.000 is the symptom.
- **external anchor**: a truth source from outside the annotation process — a registry record, an independent adjudication, a measurement that never touched this round; it is the only thing that upgrades agreement into correctness.

## Quality and delivery

These three do not describe the data. They describe the sentences you write about the data.

- **acceptance**: a set of checks that can fail, each with a stated claim to proof; a check that cannot exit non-zero is a description, not acceptance.
- **dataset card**: what a set measures, what it does not measure, and where it came from; the "does not measure" row prevents more misuse than the other one.
- **provenance**: who supplied the truth, over how large a sample, measuring which quantity — written next to the truth value, not in a footnote.

## One word, three meanings

These three cause real arguments. Nobody is confused; the word carries a different denominator in each tradition.

**Consistency.** In content analysis the word is descriptive: two raters happen to return the same answer, which consistency permits and agreement does not — a shared bias can manufacture consistency, never agreement. In ordinary speech it means behaving the same way over time, harmless on its own and corrosive in a meeting, where "we need consistency" is heard as "we need agreement". In acceptance it usually means batch-to-batch stability: the same rater giving the same answer a week later, which is test–retest, with time in the denominator instead of people. Three meanings, three denominators: person × person, earlier versus later, batch versus batch.

**Truth, gold, anchor.** In statistics, truth is the unknown quantity being estimated — it exists and cannot be seen. In engineering, gold is the answer key you score against — visible, and possibly produced inside your own process. In acceptance, an anchor must come from outside the process; it need not be correct, it must not be yours. Treat the three as synonyms and you write the report in Chapter 1: score the system against its own output, then announce precision 1.000.

**Tolerance.** In measurement it is the physical deviation an instrument may show, a number on a drawing. In annotation it is a parameter of the criterion — does a one-character offset count as a hit (0.750 versus 0.967). In acceptance it is a release threshold: how many failed items still let the batch ship. A physical constant, part of a definition, and a commercial decision; put the same number in all three slots and the report goes slack exactly where it should be tight.

## Which version wins

This page is the readable edition of `data/terms.tsv`, not a replacement for it. Where the glossary and the prose disagree, `data/terms.tsv` wins — and the gate checks that both editions of this page carry every term in that file, so one missing word turns the build red.

Nothing here derives the statistics: the denominators behind κ and α, and the two ways of computing chance agreement, are in Chapter 11; the four levels of truth sources are in Chapter 13; the eight checks are in Chapter 14.
