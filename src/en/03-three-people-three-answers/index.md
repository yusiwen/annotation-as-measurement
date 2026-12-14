<!-- status: draft -->

# Chapter 3 — Three People, Three Answers

> **Thesis**: The first agreement number is not a score. It is a list of disagreements, and on that list nearly every entry belongs to the codebook — eleven of thirteen in this round — not to the annotator.
>
> **Deliverable**: a twenty-item round labelled before any method was discussed, the five-way split, one number set with its denominators attached, a cause-grouping of the seven conflicts, and the rule that round two needs a new sample.

## What this chapter is about

The afternoon the first round closes, three people put their sheets side by side, and one of two things happens. Raw agreement comes out at 0.950 and everyone wants to go home, or seven items do not match and the room starts arguing about who misread what.

Both reactions are the same reflex: read the total first, then go looking for a person. This chapter reverses the order. Split into five buckets, read the conflicting texts, compute a coefficient last. What comes back is a different picture: of the seven conflicts, five trace to something the codebook never wrote — one missing class, three missing boundary sentences, one rule whose trigger is a word off — and two trace to someone who did not look. The 0.870 everyone was about to quote was computed after dropping six items, and A and C disagree on all six, in one contiguous stretch where no class applies (q054–q059).

Every number here comes from `data/fixture/round-1`: 60 messages, 6 classes, three sheets (A, B, C). It is a synthetic fixture and these are demo values, not measurements of any real system. It still earns its place as teaching material because it compresses "a first round" into three commands, and a reader who runs the same sequence on their own data will see the same shape come back.

Start with the smallest move: label, with no method agreed in advance.

## Twenty items, before anyone explains the method

One rule. Finish twenty items before anybody says "this one should be…". No criteria, no boundary debate, no peeking at a colleague's sheet.

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io

items = io.load_items(Path("data/fixture/round-1/items.jsonl"))
for key in sorted(items)[:20]:
    print(key, items[key]["text"])
PY
```

These are the first twenty items of the fixture, and they are plausibly what your own first batch looks like: charges and refunds, nothing that requires opening a back office. Three people label them — you, a colleague, and one independent sheet. The third person sat out the codebook discussion and reads only the codebook. That matters: he has no reason to defend the team's habits.

Put the three columns side by side:

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io

fix = Path("data/fixture/round-1")
ids = sorted(io.load_items(fix / "items.jsonl"))[:20]
sheets = {p.stem.replace("ann_", ""): io.load_sheet(p)["answers"]
          for p in sorted(fix.glob("ann_*.json"))}
rows = [k for k in ids if len({sheets[s].get(k) for s in "abc"}) > 1]
print(f"{len(rows)} of {len(ids)} items differ across a, b, c")
for k in rows:
    print(k, "a", sheets["a"].get(k), "b", sheets["b"].get(k), "c", sheets["c"].get(k))
PY
```

Six lines come back, and they carry everything surprising about the exercise:

```
6 of 20 items differ across a, b, c
q004 a billing b billing c None
q013 a refund b refund c other
q016 a refund b refund c other
q017 a refund b refund c None
q018 a other b account c refund
q019 a refund b refund c product
```

In order of how much each one should bother you:

First, you and your colleague agree on nineteen of twenty. Raw agreement 0.950, kappa 0.909 (n=20). This is exactly the number that ends a project early: it sits 0.080 above the round figure of 0.870, and that 0.870 is itself already the result of dropping six items.

Second, the independent sheet turns six of the twenty into work: four label differences and two blanks at q004 and q017. The blanks carry no reason code, which means that after the fact there is no way to count why he stopped — two of those six items cannot even be asked about.

Third, three of the four label differences are one event. On q013, q016 and q019 both of you said refund and the independent sheet said other, other, product. You are not wandering across six classes; you are splitting on one word. A deviation that concentrated is worth a question: perhaps he read refund differently — not "anything about a refund" but "the money is already back" — and nothing in the codebook rules that reading out. That makes it a codebook gap rather than a personal failure. Confirming it does not need a coefficient; it needs one question: "how would you answer q016 for the customer?"

One limit: in the fixture these three items are random mislabels (preset accuracy 0.80), not a stable reading of C's. This paragraph demonstrates how to ask, not what C thought; on real data, this step is where a person's reading actually shows up.

Fourth, q018 is the only item in twenty where all three answers differ: `Only one of the two items in ORD-2081 was refunded`. Other, account, refund. Everybody understood the sentence, and the sentence has two units in it and only one of them was refunded — a shape the codebook has no slot for.

Now put the 0.950 back where it came from. The first twenty items carry three classes in A's answers — billing 10, refund 9, other 1; B gave account on q018; and in both A's and B's sheets, delivery and product do not appear until item twenty-one. On the last forty, kappa is 0.766 (n=34) — 0.143 below the first twenty. Same codebook, same two people, different items.

So the honest first finding is not "we agree". It is "we agree on this batch". Both halves go in the report, because the second half is the prefix every later number inherits, and reports usually publish only the first half.

## Five buckets, not one number

Expand to all sixty and split before computing anything. `python3 -m aam.run triage data/fixture/round-1` prints this table on its first line:

| Bucket | Items | What fixes it |
|---|---|---|
| agreed | 47 | nothing |
| label_vs_label | 7 | a criterion, or a precedence rule |
| blank_left | 0 | look at the left rater |
| blank_right | 6 | check for a coverage hole first |
| both_blank | 0 | the dangerous one, see below |

The five buckets sum to 60, and `agreed + label_vs_label = 54` — that 54 is the denominator of every coefficient that follows.

Split first because the five buckets have five different repairs, and a coefficient flattens them into one. Seven label conflicts want "when both fit, which wins". Six blanks want "does this class exist at all". Both-blanks — none this round, but the column stays — want "is the criterion readable at all". No single 0.870 treats all three.

`both_blank` gets its own row because it looks like agreement: in a naive implementation the row is `None == None`, which is true, so it scores as a match. This round has zero of them, and that zero is luck, not design — A answered all sixty. Let A also notice that six items fit no class (one person spotting a hole usually means the other can too) and both abstain, and the same data scores 53/60 = 0.883 under "blank counts as agreement"; let the other fifty-four all agree and that convention fills straight up to 1.000. That is how chapter 1's "each skipped half, the same half, agreement 1.000" gets built.

You do not need to read code to test an implementation for this. Count its columns. An implementation that prints only agree/disagree cannot show you `both_blank` — the value is not low, it is absent. The first job of the split is to turn a zero into a zero you can see.

Which raises the question of why a third person is worth the calendar time. When two raters agree, you cannot tell agreement from shared error, and that gap is where reliability stops short of correctness. A third sheet giving a different answer proves at least that a single reading was never forced: the three items in this chapter where all three answers differ — q018, q050, q060 — only became visible because the third sheet existed. With two people, q018 is just "you said other, he said account", a standoff with no evidence that the item supports two defensible answers. The price is arithmetic: two raters take kappa, three raters take alpha, and the two numbers have different denominators and do not compare (chapter 11). The third sheet earns its keep by killing the assumption of one reading, not by raising the score.

## 0.870 and 0.842 each carry a denominator

```bash
python3 -m aam.run agree data/fixture/round-1
```

```
pair a vs b: raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)
cohen kappa 0.842  gwet AC1 0.845  alpha(pair) 0.844  over 54 pairs
alpha(3 raters) 0.695  over all 60 items
```

Line one: raw agreement 0.870 is 47/54. The bracket is a Wilson interval of half-width 0.090 — on sixty items the first decimal is still somewhere between 7 and 9, and the second is out of reach.

Line two: kappa 0.842 uses the same 54 pairs and changes only the correction for chance; AC1 at 0.845 and alpha at 0.844 sit within 0.003 of it.

Line three is a different denominator: three raters, all 60 items, alpha 0.695. It cannot be compared with line two and must not share a sentence with it. The command prints them on separate lines on purpose — each line states its own rater count and item count.

One rule survives this section: **every coefficient carries a parenthesis with n, items dropped, raters, and the pair** — kappa 0.842 (n=54, 6 blanks dropped, a×b). If you cannot write the parenthesis, the number has no provenance.

## The six dropped items all sit inside the seven holes

Now the six blanks. A third command puts the counts and the coverage holes in one run:

```bash
python3 - <<'PY'
from pathlib import Path
from aam import io, triage

fix = Path("data/fixture/round-1")
ids = sorted(io.load_items(fix / "items.jsonl"))
sheets = {p.stem.replace("ann_", ""): io.load_sheet(p)["answers"]
          for p in sorted(fix.glob("ann_*.json"))}
print(triage.split(sheets["a"], sheets["b"], ids)["counts"])
holes = [r["id"] for r in io.read_jsonl(fix.parent / "keys" / "round-1.truth.jsonl")
         if r["truth"] == "unlabelled"]
dropped = [k for k in ids if sheets["a"].get(k) is None or sheets["b"].get(k) is None]
print(f"holes {len(holes)}  dropped {len(dropped)}  dropped that are holes {sum(k in holes for k in dropped)}")
PY
```

```
{'agreed': 47, 'label_vs_label': 7, 'blank_left': 0, 'blank_right': 6, 'both_blank': 0}
holes 7  dropped 6  dropped that are holes 6
```

Seven holes, six items dropped, all six inside the holes.

All seven ask the same thing in seven phrasings: `Can I pause my subscription for two months while I travel`, `I want to skip the next three deliveries`, `Is it possible to suspend the plan instead of cancelling it`, `Please hold my subscription until September`, `I would like to pause the monthly box, not end it`, `Can the subscription be put on hold for one billing cycle`, `How do I temporarily stop deliveries without losing my discount`. None of codebook v1's six classes is "pause", and `other` is a catch-all — routing a request that demands an action into the catch-all hides the demand.

B abstained on six of these with the reason code `uncovered`, which is why they can be counted afterwards. A and C did not abstain. A said account, account, billing, other, billing, product. C said other, product, delivery, account, other, delivery. Six items, six disagreements, not one collision.

This is the hinge of the chapter. 0.870 was computed after those six were removed, and those six are the one contiguous stretch where the two raters who did answer never agreed. "Drop the blanks" quietly removed the most contested block in the round, and it left no trace: the report says 0.870, not 0.870 with the note that every dropped item belonged to a class that does not exist.

The seventh hole, q060, stays in the denominator because B did not abstain and forced it into billing; the three answers there are product, billing, delivery. So the same undefined request takes two shapes depending on who meets it. One annotator abstains: countable, and excluded. The other forces a label: uncountable, still in the denominator, and it drags the coefficient down. Chapter 12 turns those two shapes into a three-way triage.

## Seven conflicts, four causes

Read the seven conflicting items and sort them. `triage` prints all seven pairs, each with an example; seven pairs, each appearing exactly once:

| Item | Text (truncated) | A | B | C | Cause |
|---|---|---|---|---|---|
| q018 | Only one of the two items in ORD-2081 was refunded | other | account | refund | rule misses by a word |
| q028 | … can it be expedited | delivery | billing | delivery | no boundary written |
| q036 | My account was locked after three attempts … | account | product | account | no anchor in text |
| q037 | The app logged me out on every device … | account | refund | account | no anchor in text |
| q040 | Someone changed my password, I did not receive a notification | delivery | account | account | no boundary written |
| q050 | The battery in ORD-4380 drains within an hour | billing | other | product | no boundary written |
| q060 | How do I temporarily stop deliveries without losing my discount | product | billing | delivery | missing class |

**One missing class (q060).** q060 is the seventh pause item leaking out of the hole. Three-way split, and all three answers can be defended from the text. That is the signature of a coverage hole: nobody is wrong, three people each picked their own nearest class.

**Three boundaries never written (q028, q040, q050).** The only text the codebook contains about delivery is one precedence line — "complaint is about arrival, not the item". In q040, delivery means a notification that never arrived; whether "arrival" stretches to notifications was never decided. In q028, expedite is a dispatch request and the codebook does not contain the word. Those two are the edges of a word. q050 is another layer: the text says only that the battery drains within an hour, labeling it `product` holds, and yet nobody ever wrote where `product` stops and `billing` starts — so the three raters each took their own nearest: billing, other, product. It is not a hole item (the holes are the seven pause requests, q054–q060); it is a class-to-class boundary nobody wrote.

**A rule that fires one word too late (q018).** The first precedence rule reads "billing before refund when the message asks about a charge that was not refunded". It covers "not refunded". This item is "half refunded". The rule exists, its trigger is a word off, and because A ended on `other` the rule was never even called.

**No anchor in the text (q036, q037).** q036 contains no product word; q037 contains no refund word. On these two the colleague produced an answer with nothing in the sentence to support it. That is not a codebook problem. It is the only pair of items in the round that sends you to a person.

One observation matters more than the grouping. Codebook v1 carries three precedence rules — billing before refund, delivery before product, account before billing. The seven conflicting pairs are other×account, billing×delivery, account×product, account×refund, account×delivery, billing×other, billing×product. Three rules, seven conflicts, empty intersection.

That is not bad luck; it is how precedence rules fail. They get written as "class X wins", while the conflicts that actually occur sit between other pairs. The person writing the rules had billing-versus-refund on their mind; the data produced account-versus-product. And no pair repeats: every one of the seven appears exactly once (`x1` in `precedence_candidates`), so ranking by frequency has nothing to rank — seven-way tie for first. The list stops being a priority order and becomes a grouping problem. So the deliverable of a first round is not one more precedence line. It is a table sorted by cause: which items need a class, which need a criterion, which need one word added to a trigger, and which need a conversation.

The test for sorting is a single question: **can this answer be anchored to a word in the item?** If yes, the codebook offered two entries and the codebook changes. If no, the answer has nothing to stand on and the annotator gets asked. By that test, five of seven conflicts are the codebook's, two are the annotator's; add the six blanks, which are all the codebook's, and eleven of thirteen rows belong to the codebook.

The test is coarse, and this is the part to argue with. q028's billing is not entirely baseless — expediting usually costs money — and q036's product can be defended as "he means the app". I put both on the annotator's side because neither answer has a noun to point at; another reader could move q028 across. Grouping conflicts is a reading, not a measurement, which is exactly why the next round has to express the outcome as a rule instead of leaving it in someone's head.

## Round two changes the sample, not the items

Once the codebook is fixed, the reflex is to rescore the same items and watch kappa climb.

No. Rescoring the same items is a calibration round, not a blind round. All three people have read these items, argued about seven of them, and remember what they wrote. What you measure is memory, not whether the new criterion can be executed. Chapter 10 builds blindness out of one page per person and answers stored server-side; on the same items that isolation is physically gone.

What changes is the sample:

1. Draw again from the same population with the same quotas, and size the draw by chapter 9's arithmetic instead of reusing this round. A ±0.05 interval needs 245 items — 408% of this sixty-item corpus. Sixty items cannot buy anything narrower than ±0.090.
2. Move the seven hole items into a known set. They are already known to fit no class, so stop testing people on them; turn them into a targeted question — "with a pause class added, where does each of these land?" That measures the new criterion, not reliability.
3. Put the previous items into an exclusion set, or use them only for calibration. A calibration round can support "the rewritten sentence now reads the same to two people". It cannot support "the codebook works".
4. Report three things in round two, or it does not count: raw agreement with its interval, the five-way split, per-class kappa. Round two's numbers do not exist in this chapter — `data/fixture/` holds one round only, so this is **not measured**.

## The commands for this chapter

```bash
python3 -m aam.run triage data/fixture/round-1
python3 -m aam.run agree data/fixture/round-1
python3 -m aam.run demo
```

`triage` gives the five-way split and the conflicting pairs, `agree` gives three coefficients with their denominators, `demo` prints them alongside the numbers other chapters use. All three run on the synthetic fixture, and every figure quoted above maps to one of those lines.

## What this chapter does not prove

Sixty items do not show that a codebook generalises. They show that two people read one definition the same way on these sixty — a definition that does not exist for seven of the items. The 0.870 and 0.842 here are synthetic fixture values and cannot serve as reliability evidence for any real system.

## Summary

1. A first round produces a list of disagreements, not a score: 47 agreed, 7 conflicts, 6 right-side blanks, 0 left-side, 0 both-blank, summing to 60.
2. Coefficients inherit their denominators: 0.870 is 47/54, all six dropped items sit inside the seven coverage holes, and A and C disagree on every one of the six.
3. `both_blank` resembles agreement, so it needs its own row; an agree/disagree implementation cannot show it.
4. Five of seven conflicts have an anchor in the text and two do not, and the three existing precedence rules intersect none of the seven pairs — the fix is a criterion, not another precedence line.
5. Rescoring the same items after a rewrite is calibration; round two needs a new sample or it measures memory.
