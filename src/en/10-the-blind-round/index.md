<!-- status: draft -->

# Chapter 10 — The Blind Round

> **Thesis**: Blindness is constructed, not requested: one page, one token, one isolated answer store.
>
> **Deliverable**: the four construction requirements as they exist in code, one real run of the acceptance script, a rule for when the URL is final, and a sentence about lower bounds for the method section.

## What this chapter is about

"Label on your own, don't look at each other" is said at every kickoff and agreed to by everyone in the room. As a request it is clear. As a constraint it is empty: it does not say where answers are stored, how the second person proves they never saw the first person's work, or what evidence a peek would leave.

A blind round needs the constraint, not the request. Chapter 3 showed why three people given one codebook produce three answers. This chapter keeps them from influencing each other, and argues that only the shape of the page can do it.

Three ordinary paths break blindness, and none needs anyone to lie. A shared spreadsheet with one tab each: everyone can stay in their own tab, and the interface still puts the other tabs exactly as close as your own — one wrong click, no record. Worse, the owner (usually the project lead) sees all tabs, so one remark — "A put q017 under refund" — contaminates B's next twenty judgments. A shared laptop with one browser profile: if answers live in the browser, B opens the page and finds A's half-finished sheet pre-filled. And conversation: "what did you put for q017" has a polite form, "which category would this go in", and in one office it costs nothing.

All three are shape problems. Put one person's answers where another can reach them and they will be reached. The rest of this chapter walks four countermeasures in `scripts/annotate-server.py`, one at a time.

## One token per person: identity is a file

In that server a person is one thing: the first path segment of the URL.

`tokens_for()` does three things: read, top up, rewrite atomically. The path is built in `main()` as `out / ".private" / "tokens.json"`, with `out` defaulting to `annotation/`.

Tokens are minted once and then left alone. `secrets.token_urlsafe(12)` is 96 bits, 16 characters encoded, and real links look like `http://127.0.0.1:8791/SgwsmBGHWrL2Ca_e/`. An existing file is read, missing rows are appended, and the whole file is rewritten atomically (`.tmp`, then `os.replace`). The reproducible assertion: two starts with the same `--out` on two ports leave `tokens.json` byte-identical, links unchanged to the character. That is scheduling, not neatness. A 150-item round takes each person two to three hours and routinely spans days; minting fresh tokens per start voids both links every time you restart, and the second sitting never happens.

`os.chmod(store, 0o600)` sits outside the `if`, so every start sets it — idempotent, not a first-creation-only line — and `ls -l` shows `-rw-------`. The start that grows the file adds one layer: the `.tmp` is set to 0600 before `os.replace`, so the file is never briefly readable. The token is the credential — no account, no password, no reset. Whoever holds that file opens everyone's page, including the half-finished one. Containers get this wrong most often: default umask 022 means the file is 0644 without the chmod, readable by every user on the host.

`--raters` applies only when the file holds fewer rows than asked for: extra raters are appended, existing tokens and links are left alone, so neither a restart nor a new person voids a link. Removing a rater or rotating a token means editing the JSON by hand. Measure it: `--raters 1` then `--raters 3` prints `3 link(s)` and `tokens.json` goes from one row to three, A's token unchanged. Deliberate: adding a person must not void the links of people already working.

Distribution is part of the construction. A link is a credential; one private message each. A group send is a send to everybody, and the recipient list is a roster.

The boundary, stated rather than hidden: this layer separates raters, not operators. Whoever can read that file sees everything, off the page. Sharing a host between organisations means an authentication layer in front, which is separate work.

## The page carries nothing that belongs to anyone else

`_form()` is the only function producing interface. It puts three things on the page: item id, item text, candidate labels.

Labels come from `codebook.json` — six here: billing, refund, delivery, account, product, other. No earlier answers, no model score, no history from anyone. This matters more than it looks. Predictions on the page make the round a review, not a blind round (chapter 8 prices that). Somebody's earlier labels are worse: not pre-annotation, but one person's judgment installed as everyone's starting point.

Abstention is its own control, with three fixed reason codes: `uncovered`, `missed`, `ambiguous`. A code plus a blank answer is the only way the page says "I am not judging this". Enumeration rather than free text is what makes abstention countable — chapter 1's 11.7% coverage hole was counted out of exactly these three values.

Resuming runs through `checked`: when the stored answer equals a label, that radio renders selected, so a returning rater need not reconstruct where they stopped.

Identity resolution is `_rater()`: first path segment, table lookup, `404 no such round` on a miss, no fallback. Fallback is the classic hole. For convenience an unknown token becomes "the default user", every mistyped link lands in one sheet, and two raters quietly become one — the only symptom being a sheet that grew strangely long.

No route lists other people's work: no rater index, no `/sheets`, no export. Fetching the root path returns 404, since `_rater()` finds no first segment. Enumerating raters requires reading `tokens.json` — a filesystem permission, not a page feature. That is the precise meaning of isolation here: between raters, not against the operator.

## Answers live on the server, behind one atomic replace

The POST branch resolves token to person, then derives `ann_<rater>.json`. Existing file: read whole. Missing: an empty sheet carrying rater, codebook version, empty `answers`, empty `notes` — so a sheet states who it belongs to and which codebook produced it.

The merge is per key. Keys ending in `:note` go to `notes`, and an empty value deletes the entry. Every other key must be a known item id with a non-empty value before reaching `answers`. That condition is chapter 8's line about acceptance being an action: an empty value means nobody clicked the cell, and storing it would invent an answer.

Then the sheet does not go back in place. It goes to `path.with_suffix(".tmp")`, and then through `os.replace(tmp, path)`.

The reason is specific enough to trip over. The server is a `ThreadingHTTPServer`, so two or three saves can be in flight at once. `os.replace` is atomic within one filesystem: a reader sees the old file or the new one, never a half-written JSON. Without it, a sheet killed mid-write is simply corrupt, the next start raises on `json.loads`, and the round is unreadable. And that sheet is the only copy of two hours of work — not a cache, not rebuildable.

Same-directory is part of it: `with_suffix(".tmp")` puts the temporary beside the real file on the same filesystem, which is what makes the replace atomic. Writing to the system temp directory and moving back raises `OSError` across devices, at the moment you were saving effort. One request writes one atomic block, so "half saved" is not a state this code reaches.

## `/status` is the only count you can quote

The page top shows `{done}/{total} answered`, computed once at render and never updating itself. There is no script and no client-side storage: a radio click changes local DOM, sends nothing, saves nothing. What transmits is the form submit; the server answers 303, the browser refetches, and only then is the heading current.

So that number fails three ways: a snapshot from render time; possibly a cached page after the back button, older than the file; and visible only on that person's screen, where the coordinator is not.

One quotable count exists: `GET /<token>/status`, which reads the file once and returns JSON. Nothing in it comes from a variable — `answered` is the length of the answers map, `total` the length of the item list.

It also fixes a definition: `answered` counts answers, not reason codes. The test script fires two POSTs, `q001=billing` and `q002=&q002:note=uncovered`, and reads `answered` 1, because the second carries only a reason. Not a defect — this is why chapter 1's coverage hole is visible: abstentions and blanks counted apart is what makes 11.7% countable. Treat "a form was submitted" as "an item was answered" and the abstention rate drops to zero overnight.

## HTTP/1.1 and Content-Length: why a burst of saves goes missing

One class attribute looks decorative: `protocol_version = "HTTP/1.1"`. It decides how every response ends.

`BaseHTTPRequestHandler` defaults to `HTTP/1.0`. The difference is the boundary, not the number. Under 1.0 a response ends by closing the connection. Under 1.1 the connection is kept, so the body length must be stated with `Content-Length` or chunked encoding, or the client never learns where to stop. Hence every response here goes through `_send()`, which sets `Content-Length` unconditionally, and the 303 branch writes `Content-Length: 0` even with no body.

Drop the attribute or the header and the symptoms are recognisable and hard to diagnose: a submit that looks successful (303) after which answers are missing, or a page spinning forever because the end marker never comes. Three raters hitting "Save all" at once, sixty fields each, produces sporadic silent loss. It is chapter 1's precision of 1.000 again: the error sits in a layer nobody watches.

In my run the 303 response began `HTTP/1.1 303 See Other` and ended `Content-Length: 0`. Both must be right before a browser reuses the connection.

## The origin trap: change the address, lose the answers

An origin is a tuple: scheme, host, port. `http://10.4.19.7:8787`, `http://10.4.19.7:8788` and `https://annot.example.com` are three unrelated origins. Every browser storage API — localStorage, sessionStorage, IndexedDB, cookies — is scoped to that tuple, silently. Open the same page under a different origin and you do not get "there was progress here"; you get a clean 0/60.

This dictates the order of operations. With answers in the browser, the address and the answers are one object: changing the port, adding a certificate, pointing a domain at the box all delete data. And that happens after "let two people try it" and before the real send — after somebody has spent time.

Server-side storage removes half of it. Sheets live under `annotation/`, named by rater, indifferent to URLs, so a port change moves links, not answers. I checked that half: same `--out`, first on 8791 then 8792, `tokens.json` byte-identical, `ann_A.json` intact. Moving the address here costs a dead link (refused connection, or 404 on a token that no longer resolves), not lost work.

A dead link is still expensive. One rule: **settle the final URL before sending links.** Four items — scheme (certificate or not), host (domain or IP), port (80/443 or high), and how long the round is valid. Change any one after links are out and you resend, by which time the second person is waiting on the third.

If they cannot be settled, take the lowest rung: fixed IP, fixed port, stated expiry, and one sentence in the message saying the round is valid only at that address.

## Resumable, with hours as a design parameter

Resuming is free because every POST is read-merge-write, not whole-file overwrite: a request carrying only `q037=refund` does not erase the thirty answers before it. The merge unit is the item, so a round can span two sittings or survive a device change — provided the URL has not moved.

Order is fixed too, sorted by id, q001 through q060, identical on both visits. Worth writing down, because "the order changes" is the design choice most often mistaken for a feature: pagination, shuffling, difficulty ordering each cost ten minutes of re-orientation on the second visit.

Estimate hours in advance. Scheduling values for this book's case: 30 calibration items in roughly 40 minutes, 80 seconds each; the real round of 150 items at two to three hours per person, 48 to 72 seconds each. They differ because part of calibration is arguing and rewriting criteria, which does not recur. Both are scheduling values, not measurements: this project never logged per-item time, so anything about the shape of the distribution is unmeasured here.

One hard rule: a person's round is one sitting, or two sittings of at least 45 minutes. Ten minutes at a time is the most expensive way to work, because every re-entry rebuilds the criteria and the rebuilding never reaches a timesheet.

## When the item writer also rates, agreement is a lower bound

If one of the two answer sets came from the person who wrote the items — common, since the lead writes prompts, candidate pool and guide, then labels a set too — the number changes meaning.

The writer's knowledge of "what this one should be" did not come from reading the codebook; it came from writing it. Agreement with the second rater therefore shows something useful: the item text can carry author intent to someone who did not write it. A real test of executability, in one direction.

Disagreement is the more informative outcome. If the author and one other person cannot converge, the item text has a hole — not carelessness, but a criterion never written down. So the number is useful and cannot be pushed upward. High agreement does not imply the codebook works on unseen items, does not imply both raters were right, does not imply the labels can train anything.

The reason is the denominator. Those 60 items were chosen by the author and read repeatedly while the text was written, so they are not a random sample (chapter 9). Executability measured on a repeatedly-read sample looks better than executability on unseen items.

Report it as a lower bound. The author holds two advantages — intent that never reached the codebook, and intimacy with these 60 items — and both push the number up. At minimum it proves this item text was reproduced once by a second person; it cannot place "how much would two strangers agree". Writing the words lower bound keeps a reader from comparing it against coefficients in the literature.

Two repairs: take the author out of labelling and use two people who wrote none of the text; or anchor externally (chapter 13). Neither is available here.

## The command for this chapter

```bash
bash scripts/test-annotate-server.sh
```

```
status: {"rater": "B", "answered": 0, "total": 60}
annotate-server: ok (2 raters, every answer stays with its owner)
```

Three readings.

The first line is B's ledger: 60 items, none answered. The script sends B only a reason code, no label, so 0 is right; A's one answer arrives in a separate request and the script then asserts A's `/status` shows 1.

The second line is the verdict, printed only if fourteen assertions hold, in five groups: two distinct tokens (2); B's page and form `action` both point at B (3); every answer and reason code stays with its owner (7); an unknown token returns 404 (1); `tokens.json` is mode 600 (1). Any failure means a non-zero exit and a line beginning `[FAIL]`.

The third reading is coverage, and it is the one worth keeping. This script used to start with `--raters 1`, and in that mode it cannot see the defect that matters most: a form whose `action` is hard-wired to the server's first token, so B saves into A's sheet and is redirected to A's page. With one link there is no second person, and every assertion still passes. Switching to two raters found exactly that bug, and the code now builds the form from the token in the URL. The coverage of a test is itself something to test; a one-person smoke test checks routing, not blindness.

## What this chapter does not prove

Server-side isolation separates raters, not operators: whoever can read the token file opens every page, and the page does not prevent it.

## Summary

1. Blindness is not a sentence but four decisions — what goes on the page, how identity is represented, where answers are stored, when the address is fixed. Only code turns them into constraints.
2. One token per person, kept in `annotation/.private/tokens.json` (0600) and reused across restarts; an unknown token returns 404 instead of falling back to a default user, because that fallback merges two people into one.
3. Answers live on the server, one file per rater, replaced atomically with `os.replace()`; `/status` is the only quotable count, and `answered` counts answers rather than reason codes.
4. An origin is scheme plus host plus port. Client-side storage dies with it silently; server-side storage only breaks the link. Settle the final address before distributing links.
5. Schedule 30 items at 40 minutes, 150 items at two to three hours. When the item writer rates too, agreement is a lower bound, not an estimate.
