<!-- status: outline -->

# Appendix D — The Running Case and Its Licence

> **Thesis**: A fixture is a fixture, not evidence: its job is to make every failure reproducible.

## What this chapter is about

60 messages, 3 raters, 4 deliberate defects, and why none of these numbers is a measurement.

## Key points

1. The text is synthetic, generated from templates; labels are injected at preset accuracies: A 0.90, B 0.85, C 0.80.
2. Four deliberate defects: 7 messages about pausing a subscription that no class covers; B abstains on 6 of them with `uncovered`; C abstains on 4 with no reason; B's order-id span drops one leading space.
3. The generator is `scripts/build-fixture.py`; `--check` re-derives the files so the numbers cannot drift.
4. So the repository's 0.870 / 0.842 are demonstration values, not measurements of any real system.
5. Licences: code Apache-2.0, prose CC BY-NC-SA 4.0, fixture under the code licence.

## Lab

`python3 scripts/build-fixture.py --check`

## What this chapter does not prove

Synthetic data cannot estimate a real agreement rate.
