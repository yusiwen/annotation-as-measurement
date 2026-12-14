<!-- status: outline -->

# Chapter 7 — Decidability

> **Thesis**: When the packet contains nothing that would settle an item, the labels collected measure the annotator's willingness to guess, not their ability. That is the item writer's defect.

## What this chapter is about

What "this question cannot be answered" looks like, and why it must be caught before the links go out.

## Key points

1. **The evidence list**: for each class, write which fields are needed to decide one item (text, country, address, date, registration number).
2. **A missing field is undecidable**: fail at build time, not when someone abstains.
3. **The two sides need not be symmetric**: withholding evidence from one side so both "look fair" is the classic mistake here. Keep the gap as an experiment arm (name only / name+country / name+country+address) instead of hiding it.
4. **Language and domain knowledge are part of the instrument**: not being able to read the script, or not knowing the field, is a design problem, not a diligence problem.
5. **Do not fix undecidability with "look harder"**: that produces agreement with you, not a measurement.
6. **The stranger test**: show the page to somebody who did not build it and ask what on this page would settle the item.

## Lab

`python3 -m aam.packet.decidability(rows, ("text", "country"))` names the item and the missing field.

## What this chapter does not prove

Decidable is not answerable: without an expert in the room, a decidable item can still be unanswerable.
