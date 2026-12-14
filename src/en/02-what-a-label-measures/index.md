<!-- status: draft -->

# Chapter 2 — What a Label Measures

> **Thesis**: A label is an indicator of a construct, never the construct itself. High agreement says two people executed one criterion; it does not say that criterion measured the thing you meant.
>
> **Deliverable**: a constructed case with 0.900 agreement and zero validity, the four questions run on it one at a time, a table of what evidence each question can actually get (a command, external material, or nothing measured), and the one sentence that belongs on the first screen of the dataset card.

## What this chapter is about

Chapter 1 closed half of a sentence: agreement answers whether two people can execute the same definition. This chapter asks the second half, which is the harder one — while that definition was being executed, which quantity was being measured?

The difference starts with what a label is. No screen has an "abuse" attribute; it has characters, an order number, a timestamp. A label is not an observed property. It is a substitute — recordable, re-checkable — standing in for something nobody can see directly. The invisible thing is the **construct**; the substitute is the **indicator**. A gap always sits between them, and no amount of codebook detail closes it: detail written into a codebook governs execution, not measurement.

That gap also imposes an order: settle it before the classes are written. Do it the other way round and the classes grow their own explanation. Six classes on paper each look self-evident, and the self-evidence comes from the reader — five readers, five versions. Write "this data measures X and not Y" first and the classes are that sentence unfolded. Write the classes first and there is nowhere left to put the sentence.

## A constructed failure: 0.900 agreement, zero validity

The case below is constructed. It is not a record of any real project. It earns its space because the report looks clean.

A support-message project. Codebook v1 has two classes: `abuse` and `not_abuse`. The `abuse` criterion is "the message carries hostility directed at a support agent". Five includes: `stupid`, `useless`, `shut up`, all caps, repeated exclamation marks. Two annotators, 60 messages each, neither sees the other's sheet. Raw agreement 0.900 (a constructed value).

Nothing is wrong with the number or the process. The criterion is written down, the includes are visible on the page, and the two annotators never talked. Afterwards each is asked what they were looking at when they coded q031, and they give the same answer:

> I looked at whether it was polite. No `please`, no `thank you`, sentences not finished — I coded that as abuse.

The codebook wanted hostility. Both annotators executed politeness. The two overlap on most messages, so the criterion ran cleanly and agreement came out at 0.900. And the data now measures how polite each message is. It can no longer support a single sentence about this quarter's abuse rate. This is not low validity. It is zero.

One line of mechanism: **high agreement proves two people executed one criterion; it never proves that criterion measured the construct.** The gap is not in execution, it is in the definition, and nothing automatic inspects a definition.

The four questions below are run on this case, in order. Psychometrics slices this problem other ways — content, face, criterion, convergent — but these four are the cut that can be answered about one dataset.

## Question one: what quantity is being measured

Write the conclusion first, the labels second. If the conclusion to be supported is "how many of the messages support received this quarter were abusive", the construct is hostility aimed at a person, not an impression of rudeness. The criterion then has to survive one test: read it to whoever will sign that conclusion and ask whether the proportion it produces is the proportion they wanted.

The step everyone skips is writing the construct as a class name. "This data measures abuse" is not a construct statement; it is the indicator's name copied out. A statement you can act on carries a negation: **this data measures X, and does not measure Y.** "Measures abuse, does not measure user satisfaction" is a construct statement. "Measures abuse" only restates the label.

The evidence this question can get is external material and nothing else: the requirements document behind the decision, how the indicator gets used downstream, who signs the conclusion. No command answers it, and `aam` has none — the construct is not in the data, it is in the decision you have to make.

## Question two: how far the indicator sits from the construct

The gap has to be nameable. "There is a gap" is not a finding. This case's gap has a name: **a legal threat delivered calmly**.

`I have forwarded this thread to my lawyer, thank you for your attention.` Courteous, no hostile word, and it must not be coded `not_abuse` — it is the item this project most needs to catch. The reverse exists too: `Thanks a lot for nothing, three days of silence` carries a politeness marker and hostility in every clause. Both sit in the gap, pointing opposite ways.

The criterion's includes serve two different masters. `stupid`, `useless`, `shut up` form a threat lexicon that reaches a subset of abuse. All caps and repeated exclamation marks are tone features; they measure politeness, abuse's neighbour, not abuse. One class holding both kinds of include splits the gap in two: one half is a miss (the legal threat), the other half is a false hit (courteous but barbed).

Politeness and abuse correlate only in the overlap. On messages that are both impolite and hostile, the two measurements agree; outside the overlap one rises while the other falls. So "the annotators agree" holds beautifully inside the overlap, and the report never says what share of the denominator sits there.

This question gets evidence on two levels. A command gives a lower bound: abstention rate and coverage holes show the class list does not even cover the *label space*. On the synthetic fixture there are 7 coverage holes; B abstains on 6 of them with the reason code `uncovered`, and C leaves 4 blank with no reason at all (`aam.run triage`, demo values from the synthetic fixture). That proves some items fit no class at all. It does not prove the items that did fit are the construct. What the construct domain contains — which situations count as abuse — can only come from outside: legal's escalation rules, support's triage policy, a citable industry definition. How large the gap is: not measured.

## Question three: swap the method, same answer?

Convergence asks one thing: take the same items, measure them with a method that differs in construction, and see whether the answers match.

"Differs in construction" is the whole of that sentence. The same codebook with two different people is not a second method; that is reliability, and it is Chapter 11. Two keyword lists over the same messages are not a second method either — both are lists of words sharing one way of failing. A usable second method separates from the first in material or in process: hand the raw messages to legal, who never saw the codebook, and ask which ones they would forward to counsel. Or pull "which queue this ticket was escalated to" out of the ticketing system as an independent record.

In this case the two rankings disagree, and they disagree exactly where the gap is (both score columns are assumed values, not measurements):

| Message (constructed) | Threat-lexicon score (assumed value) | Politeness score (assumed value) |
|---|---|---|
| `You useless bunch, I want my money back` | 2 | 0 |
| `I have forwarded this thread to my lawyer, thank you for your attention` | 0 | 3 |
| `Thanks a lot for nothing, three days of silence` | 0 | 1 |
| `Please confirm the refund date for ORD-2507` | 0 | 3 |
| `Shut up and fix my order` | 1 | 0 |

Sorted by lexicon, rows one and five lead and the other three tie at the bottom — the legal threat is indistinguishable from a routine question. Sorted by politeness, rows two and four tie at the most courteous end while rows one and five sit at the bottom. The two orders agree in the overlap (rows one and five) and part company in the gap (rows two and three).

So the answer to this question comes in halves: inside the overlap the two methods agree, at the gap they do not. Reporting the first half is safe. Collapsing both halves into one correlation is not, because that number is decided by how many items fall in the overlap — and overlap size is a property of the construct domain, not of data quality.

The evidence: external material plus one new annotation. This chapter has no reading from a second method; `data/fixture` holds one set of labels and one codebook. **Not measured.**

## Question four: measure a neighbouring construct

Discrimination asks the mirror question. If this data really measures hostility, then measuring an adjacent but distinct construct — politeness — alongside it should separate the two. Separated means: **agreement with the neighbouring construct is lower than agreement with a second method for the same construct.** If the first is the higher of the two, you have one quantity carrying two names.

This question has to run together with question three, because its test is the relative height of two lines; run convergence alone and you hold one line. The table above already answers it for these five messages: abuse and politeness order items the same way inside the overlap and oppositely at the gap, so here they are two quantities. Had the project sampled only the overlap — impolite and openly hostile — the two lines would nearly coincide, and you could not tell one quantity from two.

The politeness scores above are assumed. The real move is to label that second column on the same items, with a criterion written independently rather than copied from `abuse`. Copy it and the two columns are duplicates of one column; discriminant validity then "passes" every time, because it is measuring itself.

The evidence for this question: not measured. The fixture has no second construct column, and this chapter will not manufacture one — a column I generate from an assumed correlation only proves my generator can produce that correlation, which is Chapter 13's fourth level: labels the author wrote demonstrate mechanism and nothing else.

## Asking only about convergence lets two constructs share one answer

The relation between the four questions compresses into a line: **convergence asks about direction, discrimination asks about cause.**

Convergence returns a number — the share of items on which two methods agree — and says nothing about where that number came from. Two methods can agree because both measure the construct. They can also agree because both are dominated by the same third thing, which in this case is politeness. On the report the two cases look identical: a high agreement rate and a sentence claiming convergent evidence.

Discrimination is the only move that separates them, and it costs twice the material: the neighbouring construct has to be labelled too. That is why most projects run convergence and stop. Convergence looks like "find someone else to label it a different way". Discrimination requires arguing that two constructs are not one construct, and that is a claim someone can attack.

Write the price plainly: asking only about convergence lets two constructs share a single answer. Once they share it, the report carries the construct's name and the numbers of a different quantity, and both documents stay internally consistent. This failure differs from Chapter 1's five self-confirmations. Those cheat at the level of numbers. This one keeps the numbers honest and misplaces the name — and no check script reads names.

## The evidence each question can get

| Question | A command can give | Only external material can give | Not measured |
|---|---|---|---|
| One, what quantity | nothing | requirements document, downstream use, signatory | the construct itself, never observed |
| Two, distance to construct | `aam.run triage` (abstentions, coverage holes) | the construct-domain list: legal policy, escalation rules | how large the gap is |
| Three, convergence | nothing (needs a second method) | independent records: escalation queues, expert adjudication | a reading from a second method |
| Four, discrimination | nothing (needs the neighbour's labels) | a criterion for the neighbour, written independently | that column |

The table exists to turn "I don't know" into a cell someone can write down. Three of four cells say not measured — not because the chapter is lazy, but because this project did not measure: no second method, no neighbouring labels, no construct-domain list. Written as "not measured", the next person can fill it in. Written as an assumed 0.86, the next person believes it was already filled.

Nor does any of the four get fixed by labelling a few hundred more items. Questions one and four need material, not volume; the gap in question two does not shrink as the denominator grows, it only becomes more legible.

## The backstop class translates "I am unsure" into "this is something else"

Chapter 4 already settled one thing: a backstop class is not an exception to the four parts, and its criterion can only read "none of the other five criteria hold". That is a legitimate criterion and this chapter does not touch it. What this chapter adds is the neighbouring cell: **a backstop that says only "none of the above" and carries no criterion is doing a different job.**

The difference shows up during execution. "None of the other five hold" makes the annotator decide a negation five times, and each of those five decisions can be re-checked. "None of the above" requires no decision at all. It requires a hesitation, transcribed as an assertion.

Those are not the same answer. "I am unsure" is a statement about the annotator. "This is something else" is a statement about the message. The instant the translation happens the construct changes: from six classes to six classes plus a bin. Items in the bin share no property except that no class fit them, so the bin cannot appear in any conclusion drawn per class — and it is usually the largest block in the table.

The fixture shows the shape: per-class kappa for `other` is 0.730, lowest of the six (`aam.run demo`, demo values from the synthetic fixture). Chapter 4 gave the cause — not difficulty, but the absence of a criterion. This chapter adds the second half: it is also low because three different things are binned together. Genuinely other items, items no class fits, and items the annotator declined to decide.

Pick one of two exits. Write the criterion as "all five other criteria are false", making the backstop a conjunction of five negations. Or delete the column and use the `uncovered` abstention code instead. An abstention is a decision and, with a reason code, it can be counted (Chapter 12). A bin is not a decision; it is the absence of one, wearing a label, and it will be read as data.

## The commands for this chapter

```bash
env -u PYTHONPATH python3 -m aam.run triage data/fixture/round-1
env -u PYTHONPATH python3 -m aam.run agree  data/fixture/round-1
```

```text
agreed=47  label_vs_label=7  blank_left=0  blank_right=6  both_blank=0
cohen kappa 0.842  gwet AC1 0.845  alpha(pair) 0.844  over 54 pairs
```

This chapter has no readings of its own; both lines are borrowed, each with its command. The first is Chapter 3's five-way split: of 60 items, 6 are blank on the right, because an annotator concluded no class fit. The second is Chapter 11's kappa, 0.842 (n=54, 6 blanks excluded, `aam.run agree`). Together they mark this chapter's boundary. The 0.842 says the criterion can be executed by two people. The 6 blanks say that while executing it, someone found the class list insufficient. Neither says the criterion measures abuse.

There is no validity command in `aam`. That is not an unfinished corner: validity does not produce a number a script can compute. Of the four questions, only the second has a lower bound you can run. The other three are answered in a filing cabinet, not in `report.json`.

## One sentence on the first screen of the dataset card

The first section of the dataset card is one line of blanks (`docs/templates/dataset-card.md`):

> This data measures ______ only. It does not measure ______.

Three fillings, and the difference is not rhetorical:

- Fails: `This sheet labels the six classes of support messages.` That is a class inventory, not a measurement claim.
- Half: `This data measures which kind of problem the user ran into.` The construct is named; the gap is not, so the reader widens it privately.
- Passes: `This data measures which of six problem classes a message belongs to, or that it belongs to none. It does not measure how unhappy the user is, and it does not measure how well support replied.`

Why the third counts as recomputable: given that sentence, that codebook and that data, a third person can re-run question two and reach the same judgement on question one. It promises no number, so it needs no trust.

It also has to be written before the classes, which has a testable consequence: written first, it yields fewer classes, because some classes cannot carry the X. Written last, it becomes a paraphrase of the class list.

## What this chapter does not prove

This chapter gives no statistical test of validity and no sample size. Validity has no "passed" state, only the answers to four questions, and for three of the four this book can only tell you where to fetch the material.

What it can do is one thing: turn the four answers into a sentence someone can recompute, on the first screen of the dataset card — **this data measures X, it does not measure Y**. If one of the four questions has no answer, the data cannot support that conclusion. Not "has lower validity". Cannot.

## Summary

1. A label is a construct's indicator, never the construct. 0.900 agreement can be entirely real and validity can be zero at the same time: two people executed one criterion, and that criterion measured something else (constructed case).
2. The gap has to be nameable. Here it is "a legal threat delivered calmly"; a gap you cannot put into words has not been looked for.
3. Convergence asks about direction, discrimination about cause. Asking only about convergence lets two constructs share one answer — the report carries one name and the numbers of another quantity.
4. The four questions take different evidence. Question two has a lower bound you can run (abstentions and coverage holes: 7 holes and 6 `uncovered` abstentions in the fixture); questions one, three and four need external material; three of the four cells read "not measured".
5. "All five other criteria are false" is a legitimate backstop criterion (Chapter 4). A backstop that says only "none of the above" translates "I am unsure" into "this is something else", and the construct becomes six classes plus a bin.
