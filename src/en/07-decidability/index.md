<!-- status: draft -->

# Chapter 7 — Decidability

> **Thesis**: When the packet contains nothing that would settle an item, the labels collected measure the annotator's willingness to guess, not their ability. That is the item writer's defect.
>
> **Deliverable**: an evidence list written per class, a check that fails at build time and names the missing field, an arm design that keeps an evidence gap visible instead of erasing it, and a five-minute stranger test.

## What this chapter is about

One message, one page, two classes, and both of them fit.

Suppose the next codebook splits "refund" in two. `refund-voluntary` is a return the merchant started; `refund-disputed` is a chargeback the cardholder filed with the issuing bank, which came back through the acquirer. Each has one criterion, clearly written. Now put this item in the batch: `{"id": "q061", "text": "I want the money for ORD-8103 back on my card"}`. It satisfies voluntary, and it satisfies disputed: the customer wants money back, and money comes back by either road. Separating them takes a field that is not on the page — which channel handled the payment.

**Decidability** means there is a criterion executable from the fields on the page, and it makes exactly one of the competing classes true. That item is not decidable: not because it is hard, but because the page is missing the single field that separates the two classes.

Nothing marks it afterwards. In the export an undecidable item looks like a hard item and like an item somebody misread: an id, a label, a timestamp. You cannot find it in the data, only on the page. So the work belongs to the moment when the page is still yours; once the labels come back you hold a number that cannot say how much of it was guessed.

## One paragraph of text, two legitimate classes

Show that item to three people and you get three answers, all of them confident.

"Voluntary" has a solid case: the customer says the money never arrived, the merchant's system shows the refund issued, so a voluntary refund is stuck somewhere. "Disputed" is equally solid: "I want the money back" is chargeback language, and a voluntary refund needs no request. Both use only the text, both land on a criterion, neither is carelessness. The difference is which case each of them has seen before.

Be precise about this disagreement. It is not two people reading different codebooks, and it is not one of them skimming. It is **stable disagreement under insufficient information**: each fills the empty cell with their own prior. The filling is invisible, which is why talking cannot repair it. Explain the item once — "count these as voluntary" — and they change that answer, then return to the prior on the next item of the same shape, because a prior is stable and an instruction is a one-off.

The second property is worse. The label carries no information about the item but does carry the base rate. If eight in ten such items are voluntary refunds, an annotator who never reads the text and always answers "voluntary" is right eight times in ten, and on the report is indistinguishable from somebody who reads carefully — unless you break the items out by class. Accuracy here measures your sampling ratio.

The third closes the escape. Reach for a second annotator and you will find high agreement, because the two share a prior: same team, same training session, same examples. Chapter 11's κ assumes two independent draws, and a shared prior is the least independent case there is. "Two people guessed from the same prior" gets recorded as "two people judged the same", and filed as evidence that the codebook can be executed. Hence the check belongs on the page: **agreement asks about two people; decidability asks about this page.**

## The evidence list: what it takes to settle one item

The fix is not more diligence. It is one line per class: to decide an item of this class, these fields must be on the page. That line belongs to the class, not to the item, and it has a name — the **evidence list**.

| Class | Fields the criterion needs | Field it owns |
|---|---|---|
| refund-voluntary | text + acquirer `dispute_flag` | yes (`dispute_flag` false) |
| refund-disputed | text + acquirer `dispute_flag` | yes (`dispute_flag` true) |
| company-active | name + country of registration + registry number | yes (registry number resolves status) |
| company-name-collision | name + country + address | yes (address separates homonyms) |
| cross-border | text + acquirer country + merchant country | yes (differing countries) |
| late-delivery complaint | text + order date + today's date | yes (the difference) |
| refund progress vs payment error | text + cancellation time + charge time | yes (the gap between the two timestamps) |

The last row is not hypothetical: q017 in chapter 5 is its first instance — the text is all there, the two timestamps are not.

Three rules; break one and the table is decoration.

First, every field must be a key the item actually has, not information you believe you could obtain. "Customer order history" from an interface that does not supply it is worth as little as nothing: open one item, check the key names, delete whatever does not match.

Second, every class needs a field it owns. Two classes sharing a field set, both criteria satisfied, are not two classes (Chapter 4): merge them or add a field.

Third, the list gets frozen into the codebook version. `data/fixture/round-1/codebook.json` has six keys — `labels`, `precedence`, `abstain`, `name`, `version`, `label_provenance` — and no `evidence`. That is what most codebooks look like: classes, precedence and abstention codes written, the evidence list absent, because writing it forces the question of what each item is judged on. Chapter 4's four parts are therefore still incomplete — the criterion exists, its input was never declared.

## The check enforces the list; it does not judge it

Once the list exists, the check is mechanical. `aam.packet.decidability(rows, evidence)` compares each row against the list and names the item and the field; `packet.build(rows, evidence=...)` wires that list in front of the strip, so a missing field stops the build. The repository ships a probe for exactly this:

```bash
python3 scripts/probe-decidability.py
```

Four lines come back:

```
('text',) -> 0 problems []
('text', 'country') -> 60 problems ["item q001: no evidence field(s) ['country']"]
build refused: 60 item(s) missing evidence ['text', 'country']
built keys ['id', 'text']
```

Lines one and two: same data, same function, 0 becomes 60. The fixture's items carry `id` and `text`, so these 60 were never stripped — the field was never written.

Line three: hand the list to `build` and it refuses **before** anything ships. Line four: what refuses is the list, not the field — the packet still carries only `id` and `text`.

`decidability` is therefore a mirror for the list, not a judge of it: it does not decide whether text plus country is enough, it reports whether the batch carries a country. A wrong list still returns 0, confidently. Its value is **stopping** — turning a spoken sentence into an assertion that fails during the build.

Two tests are the two shapes of that gate: `test_build_refuses_a_packet_whose_evidence_is_missing` wants `build` to raise; `test_decidability_names_the_missing_evidence` wants a named problem on the row whose country is `""` (`.strip()` makes a single space count as missing).

Run it:

```bash
env -u PYTHONPATH python3 -m unittest tests.test_packet
```

```
........
----------------------------------------------------------------------
Ran 8 tests in 0.000s

OK
```

Eight tests, two shapes kept apart: no text cannot be read, so `build` stops; `decidability` on its own only returns a list. Once that list reaches `build(evidence=...)`, a missing field stops the build like a missing `text`.

## Fail at build time, not when someone abstains

The objection writes itself: let the annotator abstain, count the abstentions afterwards, and the defect surfaces on its own.

It does not, for three reasons.

One, abstention is not a failure signal in most pipelines; it is a missing value. Chapter 11 has done this arithmetic: missing values leave the denominator, and "54 of 60 pairs both answered" leaves no trace behind. You end up looking at a clean table that does not say which six rows went missing.

Two, the cost lands on the annotator. An abstention returns the item to the queue, somebody has to look again, throughput drops a notch. Most annotators do that arithmetic and then enter the closest label. Not laziness — rationality.

Three, abstention carries no location. A null says "not answered"; it does not say which field was missing. To turn it into a fixable defect you reread the item, reread the codebook, and guess.

The fixture shows the shape. Take the seven items no class can hold (q054 to q060, from Chapter 1). Three annotators, 21 cells. B abstains on six of them with the `uncovered` reason; the other 15 cells receive a class. A and C agree on none of the seven. The 15 filled cells look exactly like the labels on the other 53. They enter the same agreement computation and get read later as "boundary disagreement" or "annotator noise".

Keep three diseases apart, because the treatments differ:

| Symptom | Missing | Where to fix |
|---|---|---|
| no class fits (the 7 coverage holes) | a class | add one, or make it an abstention code (Chapter 12) |
| two classes both fit (q061 above) | a field | add the evidence field, or merge the classes |
| a class fits but was missed | a cue | change the page's prompt (Chapter 8) |

All three look like "the annotator did not give me what I wanted". One needs a class, one a field, one a prompt; misdiagnose and you spend a round changing the wrong thing.

Our rule: after the build and before the send, run `decidability` and read 20 random items by hand. If two or more of the 20 cannot be settled, the batch does not ship. It is cheap, and it lands at the cheapest possible moment: before the build a fix is one line of JSON; afterwards it is a rerun, a relabel, and a paragraph explaining why the denominator moved.

## The two sides need not be symmetric: keep the gap as an arm

Here is the classic mistake, and it arrives with a respectable motive.

You are resolving company names. Set A came from a registry that carries registration numbers and addresses; set B has nothing but names. To make the two "look fair" you strip A down to names. The reasoning sounds scientific: control the variables, give both sides the same conditions, then compare.

That is aligning two instruments by dismantling one of them. You want to know whether an annotator can execute the criterion, and the criterion needs the address and the registration number. Remove them and it cannot run, so you measure something else — intuition about which company usually owns this name. Worse, the removal is invisible: the report says both sides used the same page, and a reader takes that as rigour.

Make the gap a variable instead of erasing it. Same question, same codebook, same items, three arms:

| Arm | Fields on the page | Question it answers |
|---|---|---|
| 1 | name | how far a name alone gets you |
| 2 | name + country | how much one field adds |
| 3 | name + country + address | how much the next field adds |

Each arm reports agreement (with Chapter 11's parenthetical), accuracy against an external anchor (Chapter 13), and the difference between arms. The difference is the finding, and it is harder than "this field helps". This book has not run those arms; the numbers are unmeasured, because the repository has no entity-resolution fixture, and inventing one would only produce demonstration values.

Two traps. The difference can be negative — noisy fields, inconsistent formats, misread country codes, a field that pushes judgment toward "guess by country" — and a negative difference is often the most valuable one.

Arms also interact, so report by stratum. The name-plus-country arm loses ground on cross-border homonyms: same name, different country, and annotators anchor on the prominent field and skip the address. Pooling averages that away. Stratify by country and by whether a homonym exists, each with its own n.

## Not being able to read the script is a design problem

Some undecidability does not come from a missing field. It comes from a missing person.

Write the criterion as a sentence that can be executed, not as an attitude: split the batch by script; for each stratum, at least two annotators present must read that script in the original. Fewer than two, and the stratum does not run this round.

There is a second clause, equally executable: those two must not both have learned the task from one translation. Two people who read the original but whose worked examples all came from the same rendering are measuring the stability of that rendering. A translation that turns "may be" into "is" makes both of them wrong in the same direction, and identically wrong.

Domain knowledge is the same problem from the other side. Deciding whether a medical bill double-charged means reading the line-item coding rules; without them an annotator judges by "the same number appears twice" and produces a set that agrees closely and is entirely wrong. Hardest to catch: the internal agreement looks excellent and there is usually no anchor to contradict it.

Three legitimate responses: replace the person, even for a few items; stratify — give the layer to the readers, report it separately, never fold it into the total; decline — write the layer into the dataset card under "what this set does not measure". One illegitimate response: let people who cannot read it label anyway, then discharge the problem in a limitations paragraph as "annotator skill was limited". That is not a limitation. It files an error under the heading of noise.

One more that slips past: machine translation. A translation is not the original, and using it as one means treating a translator as an instrument you never calibrate. If you need it, give it its own arm — same items, one arm on the original and one on the rendering, with agreement and the difference reported. That difference is the translator's resolution on this layer.

## "Look harder" is not a fix

When an undecidable item comes back, the natural move is to explain it: "count this as voluntary, the merchant system already shows the refund issued."

They change the answer, to match yours exactly. Then the report says agreement went up.

Measurement has a name for this: calibration. A calibrated answer is no longer an independent observation — you measured that they learned your judgment, not that your judgment is right, and not that the item is decidable. The fingerprint is easy to spot: coached items jump to agreement 1.000, and the next batch of the same shape drops straight back.

So the test is not whether the explanation was clear. It is whether the fix can be written as a rule naming no item. "Count q061 as voluntary" is an answer. "Route cross-channel refunds by the acquirer's `dispute_flag`, and the page must carry that field" is a rule. Chapter 5 asks every rule to come with a case that would refute it; add one more requirement: the rule must run on an item nobody has seen. If it cannot, what is missing is a field, not an explanation.

All three correct fixes — add a field, merge the classes, add an abstention code — change the page or the codebook. None of them changes the annotator's attention. **Undecidability is a property of the question, and attention cannot change a property of the question.**

## The stranger test

One more check, five minutes long, too cheap to skip.

Find somebody who did not design the task. Give them three to five items, at least one you consider borderline, and the page only — the built JSON or the rendered form, no codebook, no context. Ask three questions.

What on this page would settle the item?
How would you judge it, and which characters on the page are you using?
If I swapped the class for the other one, would the evidence in your hand change?

Record two things: whether they can point at the deciding field without the codebook, and whether their answer matches yours.

There are only three readings. "There is nothing on this page, I am guessing" — a writer's defect, and this batch does not ship. They point at the field and pick the wrong class — a codebook problem, back to Chapter 4. They point at the field and pick the right class — the item is decidable on this page, and that verdict came from somebody who did not know the answer.

A stranger is required because whoever wrote the item already knows the answer: their sense that "this settles it" is memory, not evidence. Same principle as the blind round (Chapter 10) applied from the other side — that one keeps other people's answers out of your judgment, this one keeps your own knowledge out.

## The commands for this chapter

```bash
env -u PYTHONPATH python3 -m unittest tests.test_packet -v
```

Eight ok and a final OK is the expected result. One of those tests watches this chapter: `test_decidability_names_the_missing_evidence`.

Then confirm that it can fail, because a check that is always green proves nothing. Change the second row's `country` from `""` to `"PT"` and the assertion `len(problems) == 1` receives 0, so the test goes red; change it back and it is green. `packet.canary` makes the same idea permanent: it injects a `label` key and requires `audit` to report it, and Chapter 14 turns this kind of self-check into an exit code.

## What this chapter does not prove

`decidability` proves that the items carry the fields you declared, not that those fields suffice to separate the two classes — a complete and plausible field set can still fail to decide, and that takes the stranger test and an external anchor (Chapter 13), neither of which is inside this check.

## Summary

1. When two legitimate classes both fit and the page supplies no distinguishing field, the label comes from the annotator's prior: it tracks the base rate, not ability, and on the report it is indistinguishable from skill.
2. Write the evidence list per class and freeze it into the codebook; `decidability` is only a mirror for that list. Same data, list changed from `("text",)` to `("text", "country")`, count moves from 0 to 60.
3. Missing fields must be stopped at build time: `build` raises on a missing `text`, and once `evidence=` is passed, on a missing evidence field too; `decidability` alone returns a named list. Abstention is not a reliable signal — seven items no class can hold produced only six abstentions and 15 filled cells.
4. Keep an evidence gap as an experiment arm (name only / +country / +address) and report the difference; deleting the fields one side holds so that both "look fair" is dismantling one instrument to match the other.
5. Not reading the script or not knowing the field is a resolution problem: with fewer than two readers of the original in a stratum, that stratum does not run this round; if you use a translation, make it its own arm.
