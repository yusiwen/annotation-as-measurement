<!-- status: outline -->

# Chapter 16 — When Not to Annotate

> **Thesis**: Annotation is the last resort. When a rule, natural labels or synthetic data will do, do that first.

## What this chapter is about

Exit criteria — the thing this field writes down least often.

## Key points

1. **Four alternatives**: rules, weak supervision (programmatic labelling), natural labels (user behaviour returning), synthetic data.
2. **How each fails**: rules drift with the distribution; weak supervision fails when labelling functions correlate; natural labels risk a feedback loop; synthetic data fails when the generator and the real problem differ.
3. **Synthetic recall is an upper bound**: the generator labels exactly the patterns it generated.
4. **Order**: rules before models, after-the-fact before in-flight — without labels there is no model, and labels only appear after the fact.
5. **Exit criterion**: stop when marginal value falls below review cost. Write it down, or the project labels forever.
6. **Cost model**: person-days × (1 + review rate) × rework factor, which is more reliable than a per-item price.

## Lab

Run the rule arm and the annotation arm on the same held-out set; if the rule wins, move the budget into definitions and acceptance.

## What this chapter does not prove

Alternatives do not fix an unclear definition. That has to be fixed wherever it appears.
