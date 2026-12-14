#!/usr/bin/env bash
# The book's single verification entry point. Non-zero on any failure.
#   bash scripts/verify.sh    gate selftest + gate + tests + fixture + demo + accept + build
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

FAIL=0
FAILED=""

run() {
  local name="$1"; shift
  echo
  echo "== ${name} =="
  if "$@"; then return 0; fi
  echo "[FAIL] ${name}"
  FAIL=1
  FAILED="${FAILED}${name}; "
}

# A checker that has quietly stopped being able to fail reports success for every
# step after it, so the selftest runs first.
run "gate selftest"   env -u PYTHONPATH python3 scripts/gate.py --selftest
run "gate"            env -u PYTHONPATH python3 scripts/gate.py --quiet
run "tests"           env -u PYTHONPATH python3 -m unittest discover -s tests -t . --quiet
run "fixture"         env -u PYTHONPATH python3 scripts/build-fixture.py --check
# The acceptance gate is only worth having if each check can refuse. This proves
# it per check, on copies of the clean fixture, before anything is reported.
run "accept selftest" env -u PYTHONPATH python3 scripts/accept-selftest.py
# The committed runs/ artefacts are a record of one run, not a build output;
# verify writes to tmp/ so a passing check does not dirty the tree.
run "demo"            env -u PYTHONPATH python3 -m aam.demo --quiet --out tmp/verify-demo

# Acceptance is tested in both directions. A gate that cannot refuse is decoration,
# so the defective fixture must fail and the fixed one must pass.
run "accept is honest" bash -c 'env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1 >/dev/null 2>&1; test $? -eq 1'
run "accept passes"   env -u PYTHONPATH python3 -m aam.accept data/fixture/round-1-clean
run "server smoke"    bash scripts/test-annotate-server.sh
run "build"           bash scripts/build.sh

echo
echo "== build assertions =="
assert() {
  if eval "$1"; then echo "ok   $2"; else echo "[FAIL] $2"; FAIL=1; FAILED="${FAILED}$2; "; fi
}
assert "test -f book/zh/index.html && test -f book/en/index.html" "both editions built"
assert "grep -q 'theme/lang' book/zh/01-a-real-failure/index.html" "zh page loads the switcher"
assert "grep -q 'theme/lang' book/en/01-a-real-failure/index.html" "en page loads the switcher"
assert "grep -q '\"zh\"' theme/lang.js && grep -q '\"en\"' theme/lang.js" "switcher knows both languages"
assert "grep -q 'CC BY-NC-SA' book/index.html && grep -q 'Apache-2.0' book/index.html" "landing page states both licences"
assert "test \"$(ls book/zh/*/index.html | wc -l)\" = \"$(ls book/en/*/index.html | wc -l)\"" "same page count in both builds"
# mdBook renders the sidebar from SUMMARY.md alone. A page whose SUMMARY entry is
# malformed (say, a link that CommonMark reads as a continuation of the previous
# list item) is silently dropped from the site while the gate stays green — which is
# exactly what happened to all five appendices. Count the rendered pages instead.
assert "test \"$(ls book/zh/*/index.html | wc -l)\" = \"$(ls src/zh/*/index.md | wc -l)\"" "every zh page reached the site"
assert "test \"$(ls book/en/*/index.html | wc -l)\" = \"$(ls src/en/*/index.md | wc -l)\"" "every en page reached the site"
assert "grep -q 'appendix-a-terms' book/zh/toc.html && grep -q 'appendix-a-terms' book/en/toc.html" "appendices appear in the sidebar"
assert "grep -q '30%' book/zh/01-a-real-failure/index.html" "chapter 1 carries its number"

echo
if [ "$FAIL" -ne 0 ]; then
  echo "verify: FAILED -> ${FAILED}"
  exit 1
fi
echo "verify: all checks passed"
