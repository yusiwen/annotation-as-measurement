<!-- status: outline -->

# Chapter 14 — Acceptance and Delivery

> **Thesis**: A delivery is a set of checks that can fail, plus one sentence per check saying what it proves.

## What this chapter is about

From "I think it is ready" to an exit code of zero.

## Key points

1. **Eight checks**: two raters, sheets match packet, no unexplained blanks, coefficient above the floor, per-class reported, every class has support, gold provenance named, codebook version pinned.
2. **The exit code is the deliverable**: a report can be read, a check can be run. Only the first is marketing.
3. **Each check names what it proves**: if you cannot write that sentence, the check is filler.
4. **Dataset card fields**: population, sampling, unit, codebook version, agreement, abstention codes, gold provenance, licence, privacy handling.
5. **Contract language**: "two blind raters, ≥100 items, κ ≥ 0.667, every abstention coded" is worth more than any verbal promise.
6. **Where a failure goes back to**: below the floor goes to Chapter 5, too many blanks to Chapter 12, undecidable items to Chapter 7.
7. **Version and changelog**: codebook, packet and answers move together or they do not match.

## Lab

`python3 -m aam.accept data/fixture/round-1` exits 1; `data/fixture/round-1-clean` exits 0 with 8/8.

## What this chapter does not prove

Passing acceptance does not mean the data trains a good model. That is a different experiment on a held-out set.
