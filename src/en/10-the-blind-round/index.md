<!-- status: outline -->

# Chapter 10 — The Blind Round

> **Thesis**: Blindness is constructed, not requested: one page, one token, one isolated answer store.

## What this chapter is about

What a round looks like as an operation, and why a port number can void all of it.

## Key points

1. **One link per person**: the page carries no other answers, no gold, no model score.
2. **Answers on the server**: browser storage is scoped to an origin, so changing domain or port loses every answer with no warning anywhere.
3. **Fix the address before sending links**: settle TLS, host and port first.
4. **Resumable**: progress saved per click, a round can span two sittings.
5. **Hours are a design parameter**: calibration of 30 items takes about 40 minutes; 150 items take 2–3 hours each. Schedule that, not "quick".
6. **When the item writer is also a rater, agreement is only a lower bound**: they wrote the questions, the pool and the guide, so a high number says the questions were clear.

## Lab

Optional: `bash scripts/annotate-server.sh` serves a page you can actually click, with `/status` as the count that matters.

## What this chapter does not prove

Blindness removes mutual influence, not the annotator's domain priors.
