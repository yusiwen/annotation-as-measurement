<!-- status: draft -->

# Chapter 4 — The Four Parts of a Codebook

> **Thesis**: A class needs a definition, includes, boundaries and a counterexample at the same time. Missing any one of them, annotators will invent their own rule at the boundary.
>
> **Deliverable**: four parts you can check one at a time, one merge that left a dangling boundary behind, one check that goes red when the version drifts, and a one-page card per class that ships with the data.

## What this chapter is about

Three annotators, a six-class codebook, one message sitting on a boundary. They disagree, and none of them broke a rule.

That is the situation this chapter is for. It looks exactly like incompetence and it has an entirely different cause: the codebook carried class names and three precedence lines, and nothing about why an item belongs to a class. The missing half does not wait in the file for a fix. Each annotator fills it in privately, differently, invisibly.

The four parts are the fix: a **criterion** (one sentence, executable), **includes** (three to five features you can see), **boundaries** (name the neighbouring classes, and say who wins when both fit), and a **counterexample** (looks like the class, is not, and comes from outside the packet).

Each missing part breaks in its own place, which is why "write it more clearly" never fixes all four. No criterion: everyone uses their own. No includes: anyone can claim the item fits. No boundary: when two classes fit, the answer depends on the day. No counterexample: nobody knows which side of the line an item falls on — the counterexample is the only thing that turns "where is the boundary" into a claim someone can test.

One fact sets the urgency. Open `data/fixture/round-1/codebook.json` and the top level holds six keys: `labels`, `precedence`, `abstain`, `name`, `version`, `label_provenance`. None of the four parts is among them. Names, precedence and abstention codes are there; criteria are not — they exist in the head of whoever wrote the file, or in a requirements document with no version number.

## The criterion: one sentence, executable, no "or"

Here is the version people actually write:

> `refund`: the user has a question about a refund, or the money has not arrived on time, or they want to return the item.

Three faults, each more expensive than the last. "Has a question" is not on the page; it is a state of mind, and a criterion containing a state of mind hands the decision back to the annotator's common sense. The two "or"s cram three unrelated criteria into one class — where the refund went, when it arrives, whether the item goes back — and three criteria mean three classes. "On time" has no reference point: promised date or payment date, and does the page even carry that field? An unanchored deadline is two different deadlines in two people's hands.

Rewriting takes one sentence:

> The text asks whether the money came back (`refund status`, `not received`, `still pending`, `money back`), not how the money was taken.

Watch the second half. It reads like a criterion and it is really a boundary — aimed at `billing`. This is where the four parts divide labour: the criterion states what holds; the boundary states which class wins when two hold at once. Mixing them has a concrete cost. On an item where both classes fit, the criterion contradicts itself, because a precedence rule is buried inside it with no order, no counterexample and no statement of when it does not apply.

Whether a criterion is executable needs no statistics to test. Hand it to someone who did not design it, give them only the page fields, ask "does this item fit, yes or no". If their answer matches yours, the criterion holds. If they ask what you mean by X, then X is an undefined noun — go define it, and do not come back to train them.

## Includes: three to five things an eye can catch

There are two ways to get includes wrong, and both are common.

The first is tautology: `includes: all messages related to refunds.` That renames the class. It excludes nothing, and it cannot be used to check a single item.

The second is breadth: `includes: mentions money, mentions an order number, mentions dissatisfaction, mentions support.` The first two hold for `billing` and `refund` alike, so they cannot separate the pair those two classes most need separated; the last two are tone, not features. Together they filter nothing while giving the annotator the feeling of having checked — worse than leaving the row empty.

The shape that works is three to five strings or field values an eye can catch: `refund`, `refund status`, `money back`, `chargeback`. Their job is recall — see one, stop, go back to the criterion. The criterion decides; includes only tell you where to look.

One rule keeps them honest: every include must point at a specific branch of the criterion. If you cannot say which branch, it was copied from another project and should be deleted.

## Boundaries: name a class that still exists

The day the classes were merged, the change looked small. The story below is reconstructed on this book's six classes; the sequence is the one that happens, and the merge occurred in another project, so its version numbers have nothing to do with the fixture.

v1 had seven classes, and `complaint` overlapped `other` so reliably that the same grumbling ticket circulated between three people. So v2 deleted `complaint` and declared it merged into `other`. The commit touched two lines: one key removed from `labels`, `version` bumped from v1 to v2.

Nobody touched the boundary paragraphs. The `refund` card still said:

> Unlike `complaint`: a complaint is about tone, a refund is about money.

`complaint` no longer existed. The sentence was still grammatical, still harmless to any machine — nothing parsed it — and it pointed at nothing.

The next day produced three answers.

A could not find `complaint` in the codebook, asked "where is the complaint class", and was told verbally to use `other`. She did. That answer never entered a file, so it became A's private rule, invisible to the next batch.

B executed the text literally: if the codebook says complaint is a class distinct from refund, she has to decide whether this item is a complaint first. She decided it was, found the class did not exist, filled in `other`, and wrote `complaint` in the note. She followed the codebook exactly, and her note feeds no statistic.

C read half the sentence and moved on — a complaint is about tone, a refund is about money — so an item complaining about product quality, which fits neither criterion, went to `product`.

One batch of items in a complaining tone produced three kinds of answer. The shape in the report is familiar: per-class kappa for `other` is 0.730, lowest of the six (a demo value from the synthetic fixture). When this shape shows up in a real project, nobody traces it to one leftover sentence, because leftover sentences do not appear in reports.

The mechanism fits in a line: **a boundary is a pointer, not an adjective.** It points at a key in `labels`. Delete the key and keep the pointer, and the pointer becomes discretion — every annotator has to decide for themselves whether the sentence still counts, and the decision leaves only a label behind.

Fix all three places at once: `labels`; `precedence` (does any rule name the deleted class); and the boundary paragraph on every card. Then close the ambiguity properly:

- keep an alias table at the top of the codebook: `complaint → other`, with the merge date, the reason and how many already-labelled items it touched;
- rewrite the boundary sentence to address classes that exist, or delete it;
- bump the version.

The check is cheap enough to be embarrassing: pull every class name mentioned in every boundary paragraph, take the set difference against `labels`; anything left over is a dangling reference. Under twenty classes, you can do it by eye before committing. This book states it as a rule rather than a command — `aam` has no such check and I did not write one — so it stands as a rule: **every class named in a boundary paragraph must appear literally in `labels`.**

The second half of a boundary is who wins. Of v1's three `precedence` lines, line 1 covers q017 on a literal reading, while the answer key records `refund` (Chapter 5 takes that pair apart; here it is only a reading). The lesson: precedence decides which class wins when both fit, not which class an item belongs to — that is the criterion's job. When the criterion is vague, precedence delivers items into the wrong class with great consistency, so consistently that the report looks like the boundary is clear.

## Counterexamples: from outside the packet, with a reason

The first wrong version takes an item from the current batch. The `refund` counterexample is written as `q001` (`I was charged twice for order ORD-2507 this month`). The problem is not that it fails to look like a refund — the problem is that it has already been labelled. All three annotators have seen its answer and heard it argued over. It is an answer now, not a question. It is also useless for the next batch, which will not contain q001.

The second wrong version picks something far away: the `refund` counterexample is "a user asking how to change their password". It puts no pressure on the boundary and cannot show which line someone will cross.

What works is close, but outside, with a sentence saying why:

> Looks like `refund`, is not: `The refund for ORD-7715 was issued a month ago, but my card was charged again on Tuesday.` A refund, an order number, money — and the text asks why the charge came back. Label `billing`.

The source must be outside the packet: a previous round, a public ticket queue, or a minimal pair you build yourself. The ORD-7715 line comes from a historic ticket in another project, and the minimal pair is built on the fly. q001 runs the other way — it is inside the batch, which is exactly why it can only serve as a negative example. The minimal pair earns its keep: copy one item, change a single word, and force the criterion to separate the two on that word —

> label `billing`: `The refund for ORD-7715 was issued a month ago, but my card was charged again on Tuesday.`
>
> label `refund`: `The refund for ORD-7715 was issued a month ago, but my card was refunded again on Tuesday.`

One word apart, `charged` and `refunded`. If the criterion cannot separate them, it is missing a field reference, which is Chapter 7's problem.

## One criterion per class

The rule is short: a criterion containing "or" is two classes.

It hides in three ways. The explicit "or" is easy. Coordinate nouns are harder — "refunds and returns", "shipping and delivery" sound like one thing in English and are two criteria on the page. Conditionals are hardest: "if unshipped, refund; if shipped, return" reads like one rule and is actually two classes plus a field (shipment status).

Why people write them anyway: it saves a card. The price is that disagreement inside the class is hidden. Two annotators each take one branch, both comply, both are right, and the split lands in the agreement number looking like noise — and the standard advice for noise is another training round, which cannot fix a criterion.

Splitting takes three steps. Turn every "or", every coordinate noun and every conditional into a candidate class name. For each pair, ask whether the page carries a field that only one of them uses. If yes, split into two classes with two cards. If no, they are not two classes: they are one class that is missing a field. Chapter 7's q061 is the second case — proactive refund and disputed refund have clean criteria, but the page has no `dispute_flag`, so splitting them decides nothing.

## Write the codebook before you annotate

The reverse order looks like this: label fifty items, then sit down and summarise what everyone chose into rules. It has a reassuring surface — the rules match the data, because the rules were copied out of the data.

Three signatures identify it. Every rule in the codebook can be traced to an item already labelled, and none of them is the predictive form "if you see X, label Y". The number of classes equals the number of distinct answers already produced, with no class reserved for items nobody has seen. And nobody can use the codebook to decide a new item, because there are no new items left.

The mechanism: writing a codebook is prediction, annotating is testing it. Reverse the order and prediction disappears, so you can no longer tell "the criterion is right" from "the criterion says what I thought yesterday". On a ratified codebook those two are the same object.

The order is: draft the codebook, pilot twenty items, revise the codebook and bump the version, then annotate for real.

The twenty pilot items do not enter the batch and do not enter agreement. They shaped the criteria, or the criteria shaped them; either direction ends their status as independent observation. Folding them into the real batch is a self-confirmation of the kind Chapter 1 lists — the number improves and it measures something else.

## The version goes in the file

An agreement coefficient answers one question: the same definitions, executed twice, how far apart were the two sets of answers. Put v1 and v2 answers into one coefficient and you have averaged two different measurements; the result belongs to neither.

The fingerprint is easy: the drop concentrates in the classes you edited. Change `refund` and `refund`'s per-class number falls while the other five barely move. When you see that shape, check the version before booking training.

The repository has code for this. `data/fixture/round-1/codebook.json` carries `version: "v1"`, and each of `ann_a.json`, `ann_b.json`, `ann_c.json` carries a `codebook` key, all set to `v1`. A check in `aam.accept` named `codebook version pinned` requires both halves: the three sheets agree with each other, and they agree with the `codebook.json` shipped beside them.

Half is not enough. Sheets on v1 with a `codebook.json` bumped to v2 fails the check:

```text
[FAIL] codebook version pinned  sheets ['v1'], codebook.json v2 — sheets and codebook disagree
6/8 checks passed
```

The untouched directory scores 7/8 (the other red line is `no unexplained blanks`, Chapter 12). Copy the fixture, change only `version` to `v2`, and 7/8 becomes 6/8. The value of that assertion is not that it fails; it is that it fails before the data leaves the building.

What counts as a version bump: editing a criterion, deleting a class, merging classes, changing precedence, changing what an abstention code means. What does not: adding reason codes, adding an evidence list (Chapter 7), fixing a typo. `round-1` and `round-1-clean` are the second kind — sixty identical items, A and B identical item by item, and the only difference is C filling four bare blanks with `ambiguous`. Two states of one version, two directories.

A bump also owes one line: which already-labelled items it touched. That is the last column of the version table in `docs/templates/codebook-card.md`. Skip it and nobody can answer, next round, whether those labels still count.

## One card per class

`docs/templates/codebook-card.md` is a table, one per class. Field by field:

| Field | What it means |
|---|---|
| label | must appear literally in `labels`, or the card is an orphan |
| criterion | one sentence, executable, no "or"; a stranger with only the page can run it |
| includes | three to five visible features, for recall, never for the decision |
| boundaries | name the adjacent classes and say **who wins** when both fit |
| counterexample | looks like it but is not, **from outside the packet**, plus why not |
| abstention code | `uncovered` / `missed` / `ambiguous`; pick one, no free text |

The card also carries three self-checks, and the first is the probe for this chapter's accident: does every class named in the boundary exist in the class list? The second asks whether the counterexample is an item from this batch. The third asks whether a different person, holding only this card, can decide three boundary items.

One card per page, so twenty classes is twenty pages. That is not documentation debt; it is part of the deliverable. When the data ships, the definitions that decided it ship too. Labels without a codebook are a reading with no unit attached.

## The command for this chapter

```bash
env -u PYTHONPATH python3 -m aam.run demo
```

Two stretches of that output are enough:

```text
== the round ==
  items 60  labels 6  coverage-hole items 7
…
  per class: billing 0.834  refund 0.936  delivery 0.878  account 0.733  product 0.877  other 0.730
```

Six classes, seven coverage holes, and `other` at the bottom with 0.730 (demo values from the synthetic fixture).

A backstop class is not an exception to the four parts; it is one way of writing them. Its criterion can only be "none of the other five criteria hold", its includes are empty because it has no positive feature, only a negation, its boundaries are all five classes, and its counterexample is any item that looks like it belongs to a class and got dumped into the backstop anyway. Leave those sentences unwritten and `other` becomes a bin — and a bin's agreement is always the lowest in the table, not because those items are hard, but because it has no criterion.

## What this chapter does not prove

The four parts prove that definitions exist, not that anyone understood them. Understanding needs Chapter 7's stranger test and Chapter 10's blind round — and even those only prove the definitions can be executed by two people, never that the class list is right. Only an external anchor answers that (Chapter 13).

## Summary

1. A class needs four things at once: an executable criterion, three to five visible includes, boundaries that name existing classes, and a counterexample from outside the packet. Whatever is missing is filled in privately by each annotator, and the fill is invisible.
2. A boundary is a pointer, not an adjective. A merge that leaves "unlike X" behind after X is gone is the cheapest and hardest-to-find codebook accident in this book: three people give three answers and the report only shows `other` scoring low.
3. An "or" in a criterion is a second class. Whether to split turns on one question — does the page carry a field only one side uses? If not, you are missing a field, not a class.
4. Codebook first, then annotation; the version goes in the file. `codebook version pinned` fails when sheets and codebook disagree (v1 sheets with a v2 codebook: 7/8 becomes 6/8), and pooling v1 with v2 answers yields a number that belongs to neither measurement.
