<!-- status: outline -->

# Chapter 3 — Three People, Three Answers

> **Thesis**: The first agreement number is not a score, it is a list of disagreements. A disagreement is almost always a gap in the codebook, not a lapse in the annotator.

## What this chapter is about

The twenty minutes between "I am pretty accurate" and "the three of us disagree", and what to look at afterwards.

## Key points

1. **Label twenty items in place**: no method first. Then look at three results — yours, a colleague's, an independent sheet.
2. **Raw agreement first, kappa second**: raw gives the size of the disagreement, kappa gives what survives the correction for chance.
3. **Bucket before reading**: agreed, label conflict, left blank, right blank, both blank. Both-blank is the dangerous one — it looks like agreement.
4. **Read the conflicting items**: five of seven conflicts usually share one cause, and that cause is the sentence to rewrite.
5. **A spike in blanks is a coverage hole**: not laziness — the class list has no member for those items.
6. **Redraw for round two**: rescoring the fixed codebook on the same items is two people rereading old answers, not a blind round.

## Lab

`python3 -m aam.run agree data/fixture/round-1` (0.870 raw, kappa 0.842) and `python3 -m aam.run triage data/fixture/round-1` (47 agreed, 7 conflicts, 6 blanks).

## What this chapter does not prove

Sixty items do not show that a codebook generalises. They show that two people read one definition the same way on this set.
