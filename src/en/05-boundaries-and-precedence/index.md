<!-- status: draft -->

# Chapter 5 — Boundaries and Precedence

> **Thesis**: When two classes both fit, the winner has to be written down before labelling, in one sentence an annotator can apply at the page. Left unwritten, the disagreement returns to the review meeting wearing the face of carelessness.
>
> **Deliverable**: A four-rung ladder with one item that decides each rung, a precedence table with order, criterion and counterexample columns, the honest result of ranking conflicts by frequency (this round earns no new rule, and the trigger for writing one), and a test for when to merge two classes instead.

## What this chapter is about

Chapter 4 gives every class four parts, and the part called "boundary" gets one line: name the neighbouring classes and say who wins. This chapter turns that line into something executable.

That cell is the one most often filled with adjectives. "Use your judgement." "Follow business reality." "Pick the closest fit." Each sentence is permanently true of the codebook and permanently unusable at the page. At the moment the click happens it supplies no information, so one annotator fills the gap with her intuition and the next fills it with his. Neither of them experiences it as guessing.

The damage arrives in pairs: one message, two people choose opposite sides, and the report shows one more label conflict. In this round's synthetic fixture — 60 messages, six classes, three annotators, every number a demonstration of mechanism rather than a measurement — 47 items agree, 7 are label conflicts, 6 are blank. At the review meeting those seven get read as "these two never read the codebook", or more cheaply, "they are both a bit sloppy".

The claim here is that this reading is wrong: none of the seven can be fixed by rereading the codebook. Each is a receipt for one of three defects — a missing sentence (no boundary written), a missing class (a coverage hole), a missing field (an undecidable item). Three different repairs. Fold them into "sloppy" and none of them gets done.

## One review meeting, three answers

Take q060: `How do I temporarily stop deliveries without losing my discount`. The three answers are product, billing and delivery, sitting in `ann_a.json`, `ann_b.json` and `ann_c.json`; the answer key records the item as `unlabelled`.

A and B alone already show the shape this chapter is about: both classes fit, two annotators take different sides. Adding C makes it sharper. The message offers three handles — "stop deliveries" points at delivery, "losing my discount" points at billing, and "temporarily stop" points at a class the codebook does not have. Each person grabbed a different handle, nobody misread the handle they grabbed, and three answers still do not add up to an answer.

At the meeting this item is filed as carelessness and the fix is "tell them to reread the codebook". Ten readings will not produce an answer: none of v1's six classes holds a pause request, and a precedence rule would not help either, because neither candidate class should win.

Two sentences are missing. One belongs on the fourth rung: when no class holds the item, abstain, and give a reason code. The other is a new class: subscription pause or hold. B got half of it right, abstaining on six items with `uncovered`; C's four bare blanks only become countable once `round-1-clean` fills their codes in as `ambiguous`. Chapter 12 turns this into a three-way split, and only after that split does a new class become a candidate.

What this chapter owes you is smaller: a two-way message settled in thirty seconds at the page instead of an hour in a room.

## The ladder: four rungs, one sentence each

A ladder is four levels, not a ranking of class importance. It answers "which level do I try first", one executable sentence per rung.

| Rung | One sentence | The item that decides it this round | What it decides |
|---|---|---|---|
| 1 Specific | The class with the narrower criterion wins: if one class writes the request into its criterion while the other can only infer from topic, take the first | q020 "I want a partial refund … one item arrived damaged": product must infer the item is broken, refund has the demand inside the verb | refund — all three annotators, and the answer key |
| 2 General | If any named class's criterion holds, the catch-all is unavailable | q018 "Only one of the two items in ORD-2081 was refunded": money came back for one item, so refund's criterion holds | refund; A said other and B said account, and this rung blocks both |
| 3 Catch-all | If no named class holds but the catch-all other does, label other rather than abstain | q053 "Can I pay with a bank transfer instead of a card" | other — all three, and the answer key |
| 4 Abstain | If even the catch-all cannot hold the item, abstain with a reason code; a blank without a code is not countable | q054 "Can I pause my subscription for two months": A said account, C said other, B abstained with uncovered | only B's handling survives into the report; the key says unlabelled |

The order is the content. Reverse it and you get a disaster. Allow abstention before you require a named class and every half-unsure item joins it, so you can no longer tell which seven items lacked a class and which were simply skipped. Put the catch-all ahead of the named classes and other eats everything, because the catch-all's criterion is always satisfied: "other" means "none of the above", and it has no further condition.

Rungs 2 and 3 usually get compressed into "pick the closest fit". They have to stay apart, because "closest" is a comparison, a comparison needs a shared scale, and the annotator at the page does not have one. Kept apart, both sentences are switches: does a named class's criterion hold, yes or no. No comparison, no "closest".

Rung 1 is the hard one. "Specific beats general" is useless as written, because nobody knows which class is more specific. The workable move is to make specificity countable: how many things must the criterion confirm. q036 is account after confirming "cannot get in"; it is product only after confirming "the item is faulty", and the message contains no item. A difference you can count is a criterion; a difference you cannot count is taste.

The ladder also has to survive being tested in reverse: change one rung at a time and look for items that change label. Remove rung 4 — no abstention allowed — and q054 turns from an abstention into an account-versus-other conflict between A and C, so that rung is carrying load. Swap rungs 1 and 2 and nothing moves: q036 is the only conflict whose verdict rests on rung 1's counting criterion — account needs only "cannot get in", while product needs "the item is faulty" and this message carries no item — and it lands on account under either order. When no item flips, the rung is unmeasured on this sample — it exists in the codebook and nothing shows it is carrying load.

One pattern is worth noticing in the other direction. The items this ladder can already decide produce almost no disagreement: all three annotators agree on q020 and q053, and two of three on q036. The conflicts cluster on items like q018 and q054, where the answer was either never written down or does not exist in the codebook yet. A conflict is evidence that a rule is absent, not that the people are careless.

## Write the order as a table, not as adjectives

Take the pair this case collides with most: refund progress against payment error.

q019 reads `The refund status for ORD-3789 has said pending for a month`; q001 reads `I was charged twice for order ORD-2507 this month`. Both mention money, both carry an order number, and both contain words that read as refund and as charged. In a slightly coarser codebook either item can land in refund or in billing, the two annotators take opposite sides, and neither can name the sentence they violated.

The criterion is a single question: is the user asking whether the money came back, or how it was taken? q019 asks whether it came back — pending for a month, the money has not returned — so refund. q001 asks how it was taken — the same order charged twice — so billing. That sentence is decidable on the spot, and it can be checked in reverse: whoever labels q019 as billing has to point at the clause asking about the method of payment, and there is none.

In the codebook this becomes a precedence list, not an adjective. Version v1's `codebook.json` already carries three:

- `billing before refund when the message asks about a charge that was not refunded`
- `delivery before product when the complaint is about arrival, not the item`
- `account before billing when the message asks about access, not money`

The shape is right and the criterion is half a step short. With order, criterion and counterexample added:

| # | Rule | Criterion (the decidable half) | Where it does not apply |
|---|---|---|---|
| 1 | Refund progress before payment error | "Did the money come back" (pending, has not arrived, where is my refund) → refund; "how was it taken" (charged twice, invoice shows, fee went up) → billing | q017 "I cancelled order ORD-4018 before shipping but was still charged": both criteria hold |
| 2 | Arrival before product | Complaint about the delivery leg — not arrived, arriving late, delivered to the wrong place → delivery; about the thing itself → product | q042 "The item in ORD-7615 arrived with a broken seal": broken packaging is about the goods, so product — all three, and the answer key |
| 3 | Access before billing | Asks about getting in → account; asks about money → billing | q005 "the monthly fee went up without any notice on my account": says account, asks about money |

The table carries three things an adjective cannot: order (who is first), criterion (why), counterexample (when not). Drop any one and it stops being a rule and becomes advice.

There is a side effect worth knowing in advance: the ordering itself will be challenged. Someone will ask why refund progress outranks billing. If you cannot answer, the criterion in row 1 is unfinished — the order is not wrong. Order can always be swapped. A criterion cannot be an adjective.

## Every rule carries its own counterexample

A counterexample is not a disclaimer. It converts a judgement call into an event you can count.

A rule without a counterexample claims to hold on every ambiguous case. The first time one appears, the annotator has two options: follow the rule or follow common sense. She picks one and does not report which. That is where the disagreement comes from, and on the report it looks exactly like carelessness.

q017 is row 1's counterexample. Read literally, `I cancelled order ORD-4018 before shipping but was still charged` asks how the money was taken — cancelled, still charged — so billing. A and B both said refund, and the answer key says refund. Meanwhile q009, `I was billed for a plan I cancelled before order ORD-5904 shipped`, is nearly the same event: all three said billing and the key says billing.

The difference between the two items is not in the text; it is in business state. One is a charge after a subscription plan was cancelled, the other a charge after an order was cancelled before shipping. v1's package carries an id and a body and nothing else — no cancellation time, no charge time — so the pair cannot be separated at the page. That is chapter 7's work. All this chapter can do is put the pair on a pending list marked "needs two fields: cancellation time and charge time", instead of leaving the next person to guess again.

Once the counterexample is written, the rule acquires a boundary: it covers q019 and q001, it does not cover q017. The three annotators' choices can now be counted in two places — inside the boundary by right and wrong, outside it by whether the item reached the pending list. Pooled together, the two treatments of q017 cancel out and the report says "agreement on this pair is low", which tells nobody what to change.

## Which rule first: run the triage

You cannot write ten rules at once; nobody would apply them. Which one first has a cheap answer: count.

```bash
python3 -m aam.run triage data/fixture/round-1
```

```text
agreed=47  label_vs_label=7  blank_left=0  blank_right=6  both_blank=0
a: {'by_code': {}, 'uncoded': [], 'total': 0}
b: {'by_code': {'uncovered': 6}, 'uncoded': [], 'total': 6}
c: {'by_code': {}, 'uncoded': ['q004', 'q017', 'q033', 'q048'], 'total': 4}
  ['account', 'other'] x1  e.g. ['q018']
  ['billing', 'delivery'] x1  e.g. ['q028']
  ['account', 'product'] x1  e.g. ['q036']
  ['account', 'refund'] x1  e.g. ['q037']
  ['account', 'delivery'] x1  e.g. ['q040']
  ['billing', 'other'] x1  e.g. ['q050']
  ['billing', 'product'] x1  e.g. ['q060']
```

The last seven lines are `precedence_candidates`: a label pair, a count, an example. The largest count in this round is **1**.

So the honest conclusion: **by the frequency rule, this round earns no new precedence rule at all.** Seven conflicts land on seven distinct pairs, each seen once. A conflict seen once may be a slip, a mislabel, or a real boundary problem, and one instance cannot tell the three apart.

(This version prints all seven. An earlier one defaulted to five with no notice — the silent truncation this book spends a chapter on: q050 and q060 were simply absent, and only a hand count revealed the missing rows. A report may be long; it may not be short without saying so.)

What this round delivers is therefore not a rule but a trigger, written so the next round knows when to pick up the pen:

1. The same pair appears at least once more in the next round, on a **different item** (relabelling the same item does not count).
2. In at least one of the two occurrences, both annotators can state the criterion they used; a disagreement with no stated criterion is a mislabel, not a boundary.
3. What gets written is not "X outranks Y" but rung 2 made concrete: "while Y's criterion holds, X is unavailable".

For instance: if `['account','other']` reappears next round, the sentence is "when account's criterion holds, other is not available as a fallback", not "account matters more than other" — the latter would push q018, where account's criterion does not hold, into account as well.

The frequency table rewards a second reading. Across the seven pairs, account appears four times (q018, q036, q037, q040), billing three, the rest twice or less. The signal is not a pair; it is the boundary of one class. And the rule v1 wrote for account is `account before billing when the message asks about access, not money`: not one of the four conflicts is account against billing. The rule was written in a direction where no conflict occurs.

That is not bad luck. Authors write the rule for the neighbour they hold in mind; the conflicts land where the annotators actually read. The frequency table earns its place because it does not care which pair the author was thinking about. Those lines are the output of the command above: it groups the items where a and b disagree by class pair, printing each pair's count and its first three examples. Of the 60 items, 13 cells differ — 7 where the two gave different classes, 6 where B left the cell blank — and grouping them yields 7 pairs, one occurrence each.

## Merge before you add a rule

Adding a rule assumes that two classes genuinely need separating. That assumption does not always hold.

The test: a pair alternates across consecutive rounds at close to fifty-fifty, and every item can supply two opposite criteria. Precedence then solves nothing — whatever you write covers half the items and turns the other half into violations of your own rule. Fifty-fifty means the boundary is not in the data; it is in the class list. Stapling two names together costs one extra decision per item, and the criterion still has to be invented.

This fixture has no such pair: all seven appear once. The test is therefore unmeasured in this repository, and it comes with a criterion but no example. Chapter 14's return table picks the line up — two classes long-term fifty-fifty, return to merge, because "fifty-fifty says this boundary does not exist in the data". That table is organised by symptom rather than by check name, and this row needs no verdict on who was right, only a ratio — which makes it the cheapest row on the page.

## Changing a rule: bump the version, change the sample

When the table changes, the codebook goes to v2, the old answers stay under v1, and the two are never pooled (chapter 11: a coefficient with two denominators has none). Relabelling the same items buys "two people reread the new codebook", not a blind round; chapter 12 takes that apart.

The repository holds a ready-made illustration. `round-1` and `round-1-clean` contain the identical 60 items, A's and B's answers are identical line for line, and the only addition in the clean copy is C's four reason codes (`q004`, `q017`, `q033`, `q048` set to `ambiguous`). The change lives entirely in whether the data can be counted, so the difference between the two directories proves that reason codes make acceptance pass; it cannot be evidence that a rule change worked. To show v2 is better you need a fresh draw.

## The page that goes into the codebook

```text
precedence v2
1  refund before billing   : "did the money come back" -> refund | "how was it taken" -> billing
   not applicable: q017 (both criteria hold; needs cancellation time + charge time)
2  delivery before product : complaint about the delivery leg (not arrived / late / misdelivered) -> delivery | about the item itself -> product
   not applicable: q042 (a broken seal is about the goods, not the delivery leg)
3  account before billing  : asks about access -> account | asks about money -> billing
   not applicable: q005 (mentions "account", asks about a fee)
4  abstain only when no named class and no catch-all fits; always with a reason code
```

## What this chapter does not prove

Precedence makes ambiguous items decidable; it cannot show the class list itself is right. An item like q060 gets no answer from the best-written table, because what it needs is a new class and an abstention, not a winner.

## Summary

1. Write the order as a table with three columns — order, criterion, counterexample. Adjectives ("pick the closest fit") carry no information at the page; they hand the decision back to intuition.
2. The ladder's order is the content: specific, general, catch-all, abstain. Abstain first and coverage holes become an abstention rate; catch-all first and other eats every class.
3. Frequency decides which rule to write: seven conflicts on seven pairs, maximum count 1, so this round earns none. A written trigger matters more than a rule.
4. Every rule carries the case where it does not apply; the counterexample turns a judgement call into a countable event. q017 needs two fields, cancellation time and charge time, not a new rule.
5. A pair that stays fifty-fifty across rounds should be merged, not governed. Changing a rule means a version bump and a fresh sample.
