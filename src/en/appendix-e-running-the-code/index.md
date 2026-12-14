<!-- status: draft -->

# Appendix E — Running the Code

> **Thesis**: Every number in this book should come with a command, an output you can read, and an exit code a CI job can act on — but a green build only means the structure is intact, not that the prose is right.
>
> **Deliverable**: a fourteen-line table (command → chapter → what you should see), the two environment traps, and a way to read the gate when it goes red.

## What this chapter is about

Three commands show you the whole book. `aam.run demo` prints nine sections, `bash scripts/verify.sh` runs the book's own acceptance, `bash scripts/serve.sh` serves both editions. Every other command belongs to one chapter and produces either the table that chapter argues from or the error it is built to refuse.

This appendix lines them up in a table, then covers the three things the table has no room for: what a clean environment means, how to read an exit code, and which line to look at first when something fails. It does not re-argue the readings — each block points back to the chapter that does.

## Environment

Python 3.11 or later, zero third-party packages. `dependencies = []` in `pyproject.toml` is a constraint rather than an omission: a reader who has to resolve a dependency tree before Chapter 1 is a reader who never reaches Chapter 2. There is no `pip install`, no virtualenv ritual; clone and run.

Two traps, both of which will make you suspect the code instead of the environment.

One: **prefix `python3 -m aam.*` with `env -u PYTHONPATH`**. The repository root holds an `aam/` package, and `python3 -m aam.run` finds it because the working directory is on `sys.path`. If `PYTHONPATH` points at a second copy of `aam` — an editable install you forgot about, say — the import lands there, and the traceback cites line numbers that do not exist in the file in front of you. Worse, it may succeed and quietly run stale code. The `python3 -m aam.*` commands in this table, and every Python line inside `verify.sh`, carry the prefix. The `scripts/*.py` entry points do not need it: they put the repository root at the front of `sys.path` themselves. If you skip the prefix and the result is strange, start with `python3 -c 'import aam; print(aam.__file__)'` and see where the import came from.

Two: **mdbook missing from `PATH` is not a failure**. The build goes through `scripts/build.sh`, and mdbook is fixed by the flake: the `flake.nix` devShell provides it, with the version pinned in `flake.lock`. When mdbook is not on `PATH`, `scripts/md.sh` falls back to `nix develop --command mdbook`, so `bash scripts/build.sh` passes either way. `book.toml` here uses keys that need mdbook ≥ 0.5, and 0.4.x refuses to deserialize it; the exact version is in `flake.lock`, and `md.sh` prints `mdbook --version` as it enters the dev shell (0.5.4 on this machine). With neither mdbook nor nix, `verify.sh` runs until `== build ==` and fails there — the nine stages before it are all still valid, because structure, tests, fixture and acceptance never touch rendering.

## The command table

| Command | Chapter | What you should see |
|---|---|---|
| `bash scripts/verify.sh` | all | ten stages plus seven build assertions, ending in `verify: all checks passed`; on failure it collects names into `verify: FAILED -> <stage>; ` and exits 1 |
| `env -u PYTHONPATH python3 -m aam.run demo` | 1, 13 | nine sections and one alarm (full text below): `0.870`, `0.842`, `0.474`, `0.750`, `0.967`, `1.000` |
| `env -u PYTHONPATH python3 -m aam.run agree data/fixture/round-1` | 3, 11 | three lines: raw agreement with its interval, three coefficients, three-rater α |
| `env -u PYTHONPATH python3 -m aam.run triage data/fixture/round-1` | 12 | the five-cell decomposition, each rater's abstention codes, seven precedence candidates |
| `env -u PYTHONPATH python3 -m aam.run spans data/fixture/spans` | 6 | two lines: 0.750 at `tol=0`, 0.967 at `tol=1` |
| `env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1` | 14 | eight checks, `7/8 checks passed`, **exit code 1** |
| `env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1-clean` | 14 | `8/8 checks passed`, **exit code 0** |
| `python3 scripts/accept-selftest.py` | 14 | four `ok` lines, each a defect refused by its own check |
| `python3 scripts/class-stats.py` | 14 | six per-class rows of `kappa / pairs / items / judgements` |
| `python3 scripts/probe-decidability.py` | 7 | three probe lines, then `built keys ['id', 'text']` |
| `python3 scripts/sample-size-table.py` | 9 | four rows of half-width against n: 60 items at 0.10, 245 at 0.05 |
| `python3 scripts/build-fixture.py --check` | Appendix D | `fixture: 15 file(s) match the builder` |
| `bash scripts/test-annotate-server.sh` | 10 | one `/status` count, then `annotate-server: ok (2 raters, every answer stays with its owner)` |
| `bash scripts/serve.sh` | all | two builds, then `preview: http://localhost:8080/zh/  and  /en/` |

## The full demo output

```console
$ env -u PYTHONPATH python3 -m aam.run demo
== the round ==
  items 60  labels 6  coverage-hole items 7

== agreement, A vs B ==
  raw 0.870  [0.756, 0.936]  pairs 54 (dropped 6)
  cohen kappa 0.842   gwet AC1 0.845   alpha (A,B) 0.844   alpha (3 raters) 0.695
  per class: billing 0.834  refund 0.936  delivery 0.878  account 0.733  product 0.877  other 0.730

== blanks ==
  {'agreed': 47, 'label_vs_label': 7, 'blank_left': 0, 'blank_right': 6, 'both_blank': 0}
  abstentions: a {} uncoded 0; b {'uncovered': 6} uncoded 0; c {} uncoded 4

== disagreement triage ==
  label-vs-label 7  precedence candidates 7
  top pairs: ['account', 'other']x1  ['billing', 'delivery']x1  ['account', 'product']x1

== the kappa paradox, hand-built ==
  n 50  raw 0.900  kappa 0.474  AC1 0.893

== spans (order id) ==
  strict exact 0.750  {'exact': 45, 'near': 0, 'overlap': 13, 'none': 2}
  tol=1 exact 0.750  agrees 0.967  {'exact': 45, 'near': 13, 'overlap': 0, 'none': 2}

== aggregating ==
  raters {'a': 0.943, 'b': 0.906, 'c': 0.857}
  majority 1.000  ties 2  dawid-skene 0.962
  DS-estimated rater accuracy {'r0': 0.936, 'r1': 0.9, 'r2': 0.794}
  smoothing (the prior is not free): 0.05 -> r0 0.936 r1 0.900 r2 0.794  0.50 -> r0 0.761 r1 0.724 r2 0.647  1.00 -> r0 0.627 r1 0.606 r2 0.544
  over all 60 items (holes included) {'r0': 0.835, 'r1': 0.902, 'r2': 0.784}  -- the order flips: DS is fitting the seven items nobody could code
  alarms: accuracy is exactly 1.000: the gold set is almost certainly a copy of the judged system's output

== how many to double-code ==
  245 items for a +/-0.05 interval (408.33% of this corpus)

== acceptance ==
  round-1 fails: ['no unexplained blanks']
  round-1-clean fails: []
```

`runs/demo/report.md` holds the same text and `runs/demo/report.json` the same readings in structured form (Chapter 9 reads its `plan` section). `runs/` is a **record of one run**, not a build artefact: `verify.sh` writes its demo to `tmp/verify-demo/` so the record and the build never overwrite each other. That is why a `verify.sh` run adds nothing to `runs/` or `book/` in `git status`.

## Two short outputs

`agree` in three lines is the doorway to Chapter 11:

```console
$ env -u PYTHONPATH python3 -m aam.run agree data/fixture/round-1
pair a vs b: raw 0.870 [0.756, 0.936] over 54 pairs (6 dropped)
cohen kappa 0.842  gwet AC1 0.845  alpha(pair) 0.844  over 54 pairs
alpha(3 raters) 0.695  over all 60 items
```

The third line counts 60 where the two above it count 54, on purpose. Three-rater α needs C's answers; the A/B pair cannot use them. Printed together, the two denominators are Chapter 1's bracket rule doing its work.

`accept` differs between the two directories in one check only; everything else is identical word for word:

```console
$ env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1
[ok  ] two raters               3 sheet(s): ['A', 'B', 'C']
[ok  ] sheets match packet      every id answered, no stale ids
[FAIL] no unexplained blanks    10 abstention(s), 4 without a reason, e.g. ['q004', 'q017', 'q033']
[ok  ] agreement above floor    raw 0.870 over 54 pair(s) (6 dropped), kappa 0.842 vs floor 0.667
[ok  ] per-class reported       all classes at or above floor
[ok  ] every class has support  min 3 item(s) per class
[ok  ] gold provenance named    self-authored synthetic fixture; demonstrates mechanics, measures nothing about a real system
[ok  ] codebook version pinned  sheets ['v1'], codebook.json v1

7/8 checks passed
```

Three details are worth keeping. The `[FAIL]` line names item ids rather than saying "there is a problem with the data". The last `[ok]` line quotes the fixture's own disclaimer, which shows that the check tests whether the provenance is stated, not whether it is flattering. And the eight one-line "this check proves…" notes that follow `7/8 checks passed` are not pasted here: they exist for a human reader and removing them would not change the exit code.

## Reading exit codes

| Command | Pass | Refuse | What it prints when it refuses |
|---|---|---|---|
| `aam.accept` | 0 | 1 | at least one `[FAIL]` line and `n/8 checks passed` |
| `scripts/build-fixture.py --check` | 0 | 1 | `fixture drift:` plus `differs …` / `missing …` per file |
| `scripts/gate.py` | 0 | 1 | a category name (`[code]`, `[length]`, …) and each problem |
| `scripts/accept-selftest.py` | 0 | 1 | which deliberate defect went unrefused |
| `bash scripts/verify.sh` | 0 | 1 | `verify: FAILED -> <stage>; ` |

Three ways to misread them.

One: **a 0 from `accept` and a 0 from `--check` are different sentences.** The first says this dataset is deliverable; the second says these files still match the generator. Two zeroes printed close together read like a single "all fine", and a fixture can pass acceptance while already having drifted — as long as the drift is somewhere acceptance does not look.

Two: **a 0 from `accept-selftest.py` means four refusals worked.** It runs backwards: on a copy of the clean fixture it breaks one thing at a time and requires the matching check to refuse. A line turning `FAIL` means some check has stopped sounding, and a silent check reports success for every step after it — which is why it runs after the tests and the fixture and before the demo (gate selftest, gate, tests, fixture, accept selftest).

Three: **`verify.sh` does not stop early.** Its `run` helper appends the failed stage name to `FAILED` and carries on, printing `verify: FAILED -> gate; build; ` once at the end before exiting 1. You get the full list, not the first failure. Debugging locally, run the single command; in CI the full list is worth more, because you fix four things in one round instead of four rounds.

## Building and previewing

`bash scripts/serve.sh` does two things: `scripts/build.sh` (sync the theme assets, then one mdbook build per language into `book/zh` and `book/en`), then `python3 -m http.server 8080 --directory book`. `PORT=9000 bash scripts/serve.sh` moves the port.

Plain `mdbook serve` also works, but it serves one language and the language button disables itself. The mechanism is plain: `theme/lang.js` rewrites the path segment that is exactly `zh` or `en` into the other one, and returns nothing when no such segment exists — `mdbook serve` serves from `book/zh`, where the path has no `zh` segment, so the button disables rather than pointing at a 404. To test the button, serve from `book/`, which is what `serve.sh` does.

## When it goes red

| Symptom | Category | Fix |
|---|---|---|
| `code blocks differ between editions (1 zh, 0 en)` | code | the same block is no longer byte-identical across editions; comments, blank lines and `$` prompts all count |
| `NNN zh units, below 3000` | length | a chapter is under its band; `outline` pages are exempt, appendices have no band |
| `first line must be <!-- status: ... -->` | status | the status comment must be the first characters of the file, with no blank line above |
| `term '...' is missing from the page` | terms | Appendix A is missing a term defined in `data/terms.tsv` |
| `SUMMARY links a missing page` / `slug ... exists in zh but not en` | structure | renaming a slug means editing SUMMARY and both editions at once |
| `fixture drift: differs round-1/ann_c.json` | fixture | the fixture changed without the builder, or the builder ran and was not committed |
| `[FAIL] build`, log containing `command not found` for `mdbook` or `nix` | environment | install mdbook or nix; the nine stages before it are unaffected |

The gate itself (`python3 scripts/gate.py`) checks five things: structure, status, length, code, terms. It is also checked: `python3 scripts/gate.py --selftest` builds five scenarios, the first four of which require a check to fire and the fifth of which requires a clean tree to produce nothing. Drop the fifth and a gate that flags everything would still collect four `ok` lines.

## Summary

1. The environment is Python 3.11+ with no packages; prefix `python3 -m aam.*` with `env -u PYTHONPATH`, or you may be running a different `aam`.
2. The fourteen commands each point back at a chapter, and every output can be replayed from `runs/demo/` or from your own terminal.
3. A 0 means different things per command: deliverable for `accept`, undrifted for `--check`, still able to refuse for `accept-selftest`.
4. `verify.sh` collects failures rather than stopping, so its list is complete.

## What this chapter does not prove

A green build does not mean the content is right. The gate inspects structure: whether the two editions share their code blocks byte for byte, word bands, status markers, whether the term table matches Appendix A, whether the slugs pair up. It cannot tell you that the thesis on this page is supported, or that 0.842 is followed by its denominator — a chapter with an argument running on the spot and numbers with no provenance goes green as long as its structure is intact. So a green run is followed by a human pass, the seven checks in `REVIEW.md`: the thesis is evidenced rather than restated; every number traces to a command or an artefact; a real failure is on the page; the pasted output is real; "what this chapter does not prove" is specific enough to constrain a reader's conclusion; each term appears first with its English original; pick any three paragraphs and deleting them would change something. Both passes, or it is not finished — one pass is just a correctly typeset manuscript.
