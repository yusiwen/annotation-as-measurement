<!-- status: outline -->

# Chapter 15 — Five Ways a Set Lies

> **Thesis**: Five kinds of fake evidence all hold up perfectly in a report, and each has a cheap probe.

## What this chapter is about

Turning "that cannot be right" into a command.

## Key points

1. **Self-labelled, self-scored**: the author writes and grades the items, so agreement is a lower bound on question clarity.
2. **Model output as gold**: precision 1.000. The probe is the question "who produced this 1.000".
3. **A mean hiding strata**: pooled 0.75 can be 0.98 and 0.02 averaged. The probe is to stratify.
4. **Blanks as agreement**: both sides skip half. The probe is to exclude and print the count.
5. **Pre-annotation anchoring**: 90% acceptance with 3% correction. The probe is a pure-human arm.
6. **Probes belong in CI**: an unrun probe is not a probe. The ones in this book run inside `scripts/verify.sh`.

## Lab

Constructed cases for `aam.truth.alarm_perfect`, `alarm_not_independent` and `alarm_pooled_masks_strata`.

## What this chapter does not prove

A probe catches these five known shapes, not the sixth.
