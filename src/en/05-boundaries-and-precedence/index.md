<!-- status: outline -->

# Chapter 5 — Boundaries and Precedence

> **Thesis**: When two classes both fit, who wins must be written down in one sentence beforehand. Left unwritten, it produces disagreements that look like carelessness.

## What this chapter is about

What a boundary conflict actually looks like, and why it must be settled before labelling.

## Key points

1. **The ladder**: specific before general, general before catch-all, catch-all before abstain — four rungs, one sentence each.
2. **Write a decidable order**: "refund progress" before "payment error", because the criterion is whether the user asks where the money is or why it left.
3. **Rank by frequency**: a conflict seen twice or more in one round earns a rule; a single occurrence may be a slip.
4. **Every rule carries its own counterexample**: the case where the precedence does not apply.
5. **Changing a rule means a version bump and a fresh draw**; otherwise the new rule is fitted to the old answers.
6. **Merge before you add**: two classes that split five-to-five are often one class.

## Lab

The `precedence_candidates` output of `python3 -m aam.run triage`: take the top three and write the ladder.

## What this chapter does not prove

Precedence cannot save two classes that are the same thing. That is a merge.
