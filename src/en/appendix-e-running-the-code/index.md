<!-- status: outline -->

# Appendix E — Running the Code

> **Thesis**: One command produces the report, one command verifies the book.

## What this chapter is about

Environment, commands, expected output.

## Key points

1. Environment: Python 3.11+, no third-party packages. `bash scripts/verify.sh` runs the gate, the tests, the fixture check and both language builds.
2. Seven commands map to seven chapters: demo / agree / triage / spans / accept / plan / build-fixture.
3. Expected output is quoted with each command and matches the prose byte for byte.
4. The gate checks that pasted code blocks match the modules; edit the module and the build goes red.
5. `bash scripts/serve.sh` previews the bilingual site locally.

## Lab

`bash scripts/verify.sh`

## What this chapter does not prove

A green build does not mean the content is right. That is what the cold read in REVIEW.md is for.
