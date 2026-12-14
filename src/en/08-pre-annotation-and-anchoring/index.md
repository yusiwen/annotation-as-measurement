<!-- status: draft -->

# Chapter 8 — Pre-annotation and Anchoring

> **Thesis**: Model pre-annotation saves time and disguises "does a human agree with the model" as "is the model right". Without one pure-human arm, only one of those numbers ever reaches your report.
>
> **Deliverable**: what each of the three shapes can measure, one scene concrete enough to remember, a three-arm layout with the two numbers to report, the click-level fields that make those numbers recoverable at all, and a full account of why this chapter's key numbers are unmeasured.

## What this chapter is about

One word covers three different actions. A model may suggest a label beside the text; it may pre-fill the label; it may label nearly everything itself while a human spot-checks a sample. On a page these look like variations on a theme. On a report they produce quantities with different denominators, so the first job here is to keep them apart.

The hard one is the middle action. The moment the page loads, the question "what is this item" has already been answered for you. Every click after that is not an answer, it is a check on an answer that exists. An answer already sitting on the page pulls the next judgement toward it, and the name for that is anchoring. Anchoring is not new. What pre-annotation does is industrialise it: not an occasional number inside a story, but every page starting from an answer.

Whether the export records ten judgements or ten confirmations is invisible: `"q001": "billing"` written after a rater read the whole message and chose it is the same byte string as `"q001": "billing"` left standing because it was already selected.

So the question is not whether pre-annotation is good. It is a narrower set of three: what can each shape measure, why the readings cannot be substituted for one another, and which arm has to be added to the experiment before you are allowed to quote a saving.

## Three shapes, three denominators

| Shape | What the page shows | What it measures | What it cannot measure |
|---|---|---|---|
| Suggestion | One line beside the text: "model thinks billing"; nothing filled | Whether a person still re-derives the answer after seeing a plausible one | Acceptance; if nobody opens the line, nothing was measured |
| Pre-fill | A category already selected, changeable | Whether the person touches it (agreement rate) | How many changes were right; the direction of a change without a reference |
| Full automation plus spot checks | Most items never reach a human | How accurate the model is on the checked sample | Whether a human would have judged differently; new classes and coverage holes |

The rows differ in denominator, not in degree. The suggestion arm divides by items where the suggestion was opened, the pre-fill arm by items that arrived pre-filled, the automation arm by items that were checked. All three are legitimate. None converts into another, for three reasons.

First, the decision point differs. In the suggestion arm a person spends an action — a click, a hover — before seeing anything, so acceptance carries a component of "how many people bothered to look". In the pre-fill arm the default is the answer, so acceptance carries a component of "how many people did not bother to move". Those components cannot be separated inside one number, which is why two acceptance rates from two shapes cannot be compared with each other, only each against its own previous run.

Second, the shapes carry different side information. A suggestion can ship a score, a runner-up, a model note. A pre-fill ships a value, and the page has nowhere to put a confidence. So the pre-fill arm's acceptance rate cannot be stratified by model confidence, and you cannot tell whether what got accepted was the model's strong territory or its weak one — which is exactly the input to the decision "is more review needed".

Third, the side effects differ. The automation arm produces no record of what a human changed, so it has no correction rate at all: it has one number, model precision on a sample. That number describes the model, not the annotation process. Printing it under "annotation quality" is self-certification in the shape described in chapter 1, with a new coat of paint.

## The bias has a direction: acceptance up, discovery down

Picture a page. Items 54 to 60 in the book's fixture all ask whether a subscription can be paused. The codebook has six categories — billing, refund, delivery, account, product, other — and not one of them is that. The previous model version never saw the phrasing, so it filled all seven with the nearest class: `billing`, occasionally `account`.

Rater B opens the page. Reading q054, her own judgement is "this is not billing". But the `billing` radio button is already lit. To change it she has to select another radio, open the `abstain because` dropdown, pick a reason code, and then justify that to an input box that will never reply. She hits save.

On the same items, on a page with nothing pre-filled, B abstained six times out of those seven and attached `uncovered` each time. Not because she was more diligent that day: the page was empty, "what is this" had to be answered once, and the honest answer was "no category holds it". Between the two versions there is exactly one difference, a default value, and it costs a coverage hole.

Three layers of mechanism, each worth keeping separately.

One: a model can only pre-fill classes it has. That is a stronger statement than it looks. **The ceiling of pre-fill is the model's label set**, so pre-fill can never help you discover a new class; it can only help you file new items into old ones faster. The only signal that a new class is needed is abstention, and abstention requires the page to be empty first.

Two: a default value is already a decision. Answering an empty page is making your own judgement. Editing a default is overriding somebody else's, which costs a judgement plus an objection, and the objection has no recipient. Costs are asymmetric, and so is the data.

Three: the bias leaves no trace. It is not a forged acceptance rate; it is an acceptance rate manufactured by layout, and no later audit can find it, because the log contains one line: a label was saved.

The most expensive layer is usually missed. Pre-fill does not mainly depress accuracy; it depresses the abstention rate, and the abstention rate is the only trace a coverage hole leaves. What pre-annotation really breaks is not a handful of mislabelled items. It is the categories that the next codebook version should have grown.

## One arm separates the two questions: no model on the page

Split the same items into three arms and the "what did it save" and "what did it break" questions finally get separate answers.

| Arm | Page | Every item seen by a human? | Reported |
|---|---|---|---|
| A — pre-annotation only | Model output, a small sample spot-checked | Mostly no | Precision on the checked sample |
| B — pre-annotation plus human | Pre-filled value, confirmed or edited item by item | Yes | Acceptance rate, edit rate |
| C — pure human | Empty page, same items, no suggestion at all | Yes | Baseline accuracy, abstention rate |

The quota is worth doing the arithmetic on first: with six classes and 60 items, a tenth of the batch is 6 and classes × 5 is 30, so the larger is 30 — half the batch. A small batch either loses classes first or is double-coded whole.

Four rules; drop one and the difference stops meaning anything.

Same items in all three arms, with B and C assigned at random per item — not two batches annotated separately, or the gap absorbs a difference in batch difficulty.

Stratify arm C by class rather than taking a tail slice. If the rare classes all land in B, you have measured pre-annotation where it is strongest, and you will conclude it is free (chapter 9 covers why proportional sampling never reaches rare classes).

Arm C's quota is the larger of the two: at least a tenth of the batch, and at least five items per class. This is the book's rule, not a standard. Five per class is the point below which "two right" and "two wrong" in one class cannot be told apart.

Codebook version and model version go in the same table as the numbers for all three arms. Without that column, the difference belongs to nobody.

Prerequisite: arms A and B need one of the interface repairs below — a `:kept` field or an "accept suggestion" button. As the page stands, `pred` is audited as a leak and POST writes back only non-empty values, so neither arm runs as this chapter describes; only arm C is measurable, and the difference cannot be computed.

Two numbers, with the denominator written into the sentence.

**Acceptance rate** = pre-filled items left untouched ÷ items that received a pre-fill. This is internal to arm B; arm C plays no part.

**Correction rate** = changed items that match the reference ÷ items that were changed. How hard this number is depends entirely on the reference. Against an external anchor (chapter 13) it means "how many changes were right". Against arm C's majority vote it means only "changed to agree with pure human work", and it has to be labelled that way — at which point it is a different quantity wearing the same name.

The third number is the one that carries the argument: the accuracy gap between arm B and arm C on the same items against the same reference. It is the direct reading of "how much quality did pre-annotation cost", and it needs no extra budget because both arms score the same items. Its blind spot belongs in the report too: an error both arms make contributes zero to the gap.

And one number can only be captured live: how much of arm B's "untouched" was genuine agreement. It does not exist in stored data. The next section says why.

## The numbers in this chapter are unmeasured

The book's fixture contains no pre-annotation. That is a property of the fixture, not an omission, and it can be checked line by line.

`data/fixture/round-1/items.jsonl` gives every item two keys, `id` and `text`. No suggestion, no score, no model name.

`codebook.json` has six keys: `labels`, `precedence`, `abstain`, `name`, `version`, `label_provenance`. Nowhere does it record which model this version faced, because there is no model on the other side.

The answer sheet `ann_a.json` holds five keys: `answers`, `notes`, `rater`, `role` and `codebook`. **The provenance of a label is not in it**, so the acceptance rate was lost the moment the data landed on disk. It has to be recorded at click time; it cannot be reconstructed.

`aam/packet.py` lists `pred`, `prediction`, `confidence` and `score` in `BLOCKED_KEYS`, and `_is_keyish` ignores the `keep` argument: a field explicitly declared as a suggestion is still judged a leak by the audit. The book's own page builder cannot ship a pre-annotated page.

So the honest sentence is short: **this chapter measured no acceptance rate, no correction rate, and no minutes saved**. Any percentage printed here would be a demo value, and a demo value is worse than a blank in this particular slot, because it is indistinguishable from a measurement to the reader. Filling it in would add one more way a labelling report can lie while looking normal.

There is a reason to treat the gap as an asset rather than a disclaimer. Every number this repository can produce is a mechanical demonstration on a synthetic fixture — the `label_provenance` string says so: self-authored, demonstrates mechanics, measures nothing about a real system. Pre-annotation's effect does not depend on what the fixture looks like. It depends on how people treat a default that is already lit. Measuring it needs no richer fixture; it needs click logs from real people on a real page.

So the design for the next measurement is the three arms above plus a log line per click:

| Field | Why it has to be there |
|---|---|
| `item_id`, `arm`, `rater` | The skeleton of the comparison; without `arm`, B and C are one pile |
| `model`, `model_version` | The subject of the sentence you will write in six months |
| `suggested`, `score` | Stratify by confidence, so you know whether the strong or weak territory was accepted |
| `touched`, `final` | Numerator and denominator of acceptance |
| `ms_to_save` | The only time term in the ledger; nothing else measures "what was saved" |
| `abstained`, `note_code` | The trace that new-class discovery leaves |

Drop one column and that number gets filled in later by interviews, and interviews return memory, and memory edits itself in the direction of "we did fine".

## The ledger has to carry review

Cost tables for pre-annotation almost always show one side: labelling hours saved. The other side is review, and review usually does not get its own row, which makes the table look like a profit.

| Item | Direction | How to measure it | Measured here? |
|---|---|---|---|
| Labelling time (read and judge) | Down | Milliseconds from render to save, per item | No |
| Review time | Up, paid by the same person | Same column, split by arm | No |
| Correction time | Up | Mean time on edited items, against from-scratch items | No |
| Coverage holes | Up, and deferred to the next codebook | Abstention rate and external anchors; not in the log | No |
| Rework rounds | Up, and the most expensive | Counted per round, attributed to whoever called it | No |

The mechanism in one line: pre-fill trades "read and judge" for "read and check". Judging gets more expensive as items get harder; checking gets cheaper as the model agrees with the codebook. On the majority classes the two move together and the ledger looks wonderful. On a rare class they move apart: one wrong pre-fill costs three steps — notice it is wrong, work out what is right, write it down and explain it to the next person — and three steps are more than judging from scratch.

Reported totals are weighted averages, and the weighting is set by the majority class. That is the precise location of the distortion: pre-annotation is always priced by the items it handles best. Split the ledger by class, for the same reason agreement is reported by class.

There is a further entry that only appears at rework time. Human errors cluster in a few hard classes and have a recognisable shape. Pre-fill errors are spread evenly by the model — a little in every class, never much in any. Even errors are the hardest to find downstream, because they have no shape and every item passes a single-item review. Of the ways data lies in chapter 15, this is the one that walks through acceptance.

One sentence belongs in the methods section. How much review you need depends on the acceptance rate, and how much the acceptance rate can be trusted depends on whether arm C exists. Before arm C exists, "acceptance is high, so we can review less" is a circular argument wearing the costume of an efficiency.

## Four requirements the page has to meet

First, one click clears a pre-filled value. Clearing has to be an action, not a run of deletions: on a text-shaped label, removing a pre-filled span costs far more than unchecking a radio, and in a multi-line field "how much of it counts as clear" is itself a judgement.

Second, abstention is its own control, not something you reach by deleting text. A pre-fill puts the answer on the page first, so the decision "I will not judge this" has to travel through "get this text off my screen" before it can be made. If abstaining can only be done by clearing, the cost of abstaining scales with how much was pre-filled, and the abstention rate starts measuring the tightness of your interface instead of the state of your codebook.

Third, a pre-filled value has to be traceable: which model, which version, in small text on the page and in the answer record. Change the model or the codebook and an old acceptance rate means something else. An acceptance rate with no subject gets read, six months later, as "our model is good".

Fourth, and this is the one that costs something: acceptance must be an explicit action, never an absence of action. The POST branch of `scripts/annotate-server.py` writes back only non-empty values, so a radio button that arrived checked and a radio button a human chose come back identical — `answers` cannot tell them apart. In the page's current shape, then, pre-fill cannot be measured at all, because the cell that would hold the measurement does not exist.

There are two repairs, at different prices. Add an explicit field such as `:kept` so the page reports "I did not move this", or demote the pre-fill to an "accept suggestion" button that has to be clicked. The second turns the default back into a suggestion, and acceptance will drop immediately — and the part that drops is exactly the part the default was producing.

## The command for this chapter

```bash
bash scripts/test-annotate-server.sh
```

```
status: {"rater": "B", "answered": 0, "total": 60}
annotate-server: ok (2 raters, every answer stays with its owner)
```

The script runs two raters: two pages, two posts, two `/status` calls, one 404 probe for an unknown token. The bug it exists to catch is rater B's form posting to rater A's token, which a single-rater page cannot show. The `answered` line reads 0 because what was sent to B was a reason code and no label: the server keeps blank answers and reason codes apart, so abstaining is the result of a dedicated action, not of deleting an answer. A's `q001` sits on A's own `/status`, which the script asserts separately. That is the second interface requirement, in this repository, in two lines of output.

You will not find pre-fill in that command, because the page refuses it: `pred` is audited as a leak, as noted above. The absence is not an oversight. It is the reason the rest of this chapter's numbers are unmeasured.

## What this chapter does not prove

Three arms prove one thing only: on this batch, with this model version and this codebook, pre-fill changed how many people stopped judging for themselves. They do not prove that the labels it kept were right — that needs an external anchor (chapter 13) — and they do not prove the saved hours still exist in the next release.

## Summary

1. Suggestion, pre-fill, and automation with spot checks are three quantities with three denominators. Their readings do not transfer, and the automation arm's precision describes the model, not the process.
2. The bias has a direction: acceptance up, abstention down, new-class discovery down. The mechanism is that a default has already answered the question, objecting costs more than answering, and the objection has no recipient.
3. The only layout that separates "what it saved" from "what it broke" is three arms on the same items — pre-annotation only, pre-annotation plus human, pure human — reporting acceptance and correction, with the correction rate's reference stated.
4. This chapter's acceptance rate, correction rate, and saved minutes are unmeasured: the fixture has no pre-annotation and the page builder treats `pred` as a leak. That is a checkable blank, not an omission, and a demo value must not be used to fill it.
5. Fix four things on the page first: clearing is one click, abstaining is its own control, accepting is an explicit action, and every pre-fill carries its model version. Without all four, none of the numbers above can be measured at all.
