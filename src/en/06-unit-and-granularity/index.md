<!-- status: outline -->

# Chapter 6 — Unit and Granularity

> **Thesis**: Whether the label applies to the whole message, a sentence, a box or a character span is a decision written down in advance. Left vague, boundary disputes get recorded as annotator error.

## What this chapter is about

How the choice of unit decides whether two numbers are comparable.

## Key points

1. **Fix the unit first**: message, sentence, box, span, entity pair, edge. Change the unit and nothing is comparable.
2. **Single or multi label**: single choice forces a tie-break; multi-label hides the conflict. Both need precedence.
3. **Nested boxes and partial visibility**: occlusion, truncation, boxes under N pixels — one rule each.
4. **Span boundary policy**: spaces, punctuation, articles. One sentence, not "be reasonable".
5. **Tolerance is a number**: ±0 characters, ±1 character, or IoU ≥ 0.5 yield three different rates.
6. **Report strict and tolerant**: on the same round, strict agreement is 0.750 and ±1 character gives 0.967.

## Lab

`python3 -m aam.run spans data/fixture/spans` — 45/60 strict, 58/60 at ±1.

## What this chapter does not prove

Tolerance does not decide whether the task is worth doing.
