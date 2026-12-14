#!/usr/bin/env bash
# Smoke-test the labelling page: two raters, two GETs, two POSTs, two /status calls.
#
# The two-rater run is the point. With a single rater the page can post to the
# wrong token and still pass every assertion, because there is only one token; the
# bug this test exists to catch is "rater B's form posts to rater A", which needs a
# second link to be visible at all.
set -uo pipefail
cd "$(dirname "$0")/.."

TMP=$(mktemp -d)
LOG="$TMP/server.log"
PORT=$(env -u PYTHONPATH python3 - <<'PY'
import socket
s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1]); s.close()
PY
)

env -u PYTHONPATH PYTHONUNBUFFERED=1 python3 scripts/annotate-server.py \
  --round data/fixture/round-1 --out "$TMP/ann" --bind 127.0.0.1 --port "$PORT" --raters 2 \
  >"$LOG" 2>&1 &
PID=$!

cleanup() { kill "$PID" 2>/dev/null; wait "$PID" 2>/dev/null; rm -rf "$TMP"; }
trap cleanup EXIT

for _ in $(seq 1 40); do
  grep -q "link(s)" "$LOG" 2>/dev/null && break
  sleep 0.1
done

TOK_A=$(grep -o "  A: http://127.0.0.1:[0-9]*/[^/]*/" "$LOG" | sed 's#.*/\([^/]*\)/$#\1#')
TOK_B=$(grep -o "  B: http://127.0.0.1:[0-9]*/[^/]*/" "$LOG" | sed 's#.*/\([^/]*\)/$#\1#')
if [ -z "$TOK_A" ] || [ -z "$TOK_B" ]; then
  echo "[FAIL] server printed fewer than two tokens"; cat "$LOG"; exit 1
fi
test "$TOK_A" != "$TOK_B" || { echo "[FAIL] two raters share one token"; exit 1; }

A="http://127.0.0.1:$PORT/$TOK_A"
B="http://127.0.0.1:$PORT/$TOK_B"

CODE=$(curl -s -o "$TMP/page_b.html" -w '%{http_code}' "$B/")
test "$CODE" = "200" || { echo "[FAIL] rater B page returned $CODE"; exit 1; }

# The regression this test exists for: B's form must post to B.
grep -q "action=\"/$TOK_B/answer\"" "$TMP/page_b.html" \
  || { echo "[FAIL] rater B's form posts to the wrong token"; grep -o 'action="[^"]*"' "$TMP/page_b.html" | head -1; exit 1; }
if grep -q "action=\"/$TOK_A/answer\"" "$TMP/page_b.html"; then
  echo "[FAIL] rater B's page carries rater A's token"; exit 1
fi

curl -s -o /dev/null -X POST -d "q001=billing" "$A/answer"
curl -s -o /dev/null -X POST -d "q002=&q002:note=uncovered" "$B/answer"

STATUS_B=$(curl -s "$B/status")
echo "status: $STATUS_B"
echo "$STATUS_B" | grep -q '"rater": "B"' || { echo "[FAIL] /status does not identify B"; exit 1; }
echo "$STATUS_B" | grep -q '"answered": 0' || { echo "[FAIL] B's answer did not stay with B"; exit 1; }

STATUS_A=$(curl -s "$A/status")
echo "$STATUS_A" | grep -q '"answered": 1' || { echo "[FAIL] A's answer did not stay with A"; exit 1; }

# A token that does not exist must not fall back to somebody else's page.
BAD=$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:$PORT/notatoken/")
test "$BAD" = "404" || { echo "[FAIL] unknown token returned $BAD"; exit 1; }

test -f "$TMP/ann/ann_B.json" || { echo "[FAIL] no sheet written for B"; exit 1; }
# Each answer stays in its owner's file: A got q001, B got the reason code for q002.
grep -q '"q001": "billing"' "$TMP/ann/ann_A.json" || { echo "[FAIL] A's label is not in A's sheet"; exit 1; }
if grep -q '"q001"' "$TMP/ann/ann_B.json"; then
  echo "[FAIL] B's sheet contains A's label"; exit 1
fi
grep -q '"q002": "uncovered"' "$TMP/ann/ann_B.json" || { echo "[FAIL] B's reason code is not in B's sheet"; exit 1; }
test "$(stat -c '%a' "$TMP/ann/.private/tokens.json")" = "600" || { echo "[FAIL] token file is not 0600"; exit 1; }

echo "annotate-server: ok (2 raters, every answer stays with its owner)"
