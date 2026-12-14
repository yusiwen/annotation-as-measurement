#!/usr/bin/env bash
# Smoke-test the labelling page: one GET, one POST, one /status that must agree.
# Deliberately tiny — the point is that the round survives a restart and that the
# count comes from the server, not from the page's own memory.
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
  --round data/fixture/round-1 --out "$TMP/ann" --bind 127.0.0.1 --port "$PORT" --raters 1 \
  >"$LOG" 2>&1 &
PID=$!

cleanup() { kill "$PID" 2>/dev/null; wait "$PID" 2>/dev/null; rm -rf "$TMP"; }
trap cleanup EXIT

for _ in $(seq 1 40); do
  grep -q "link(s)" "$LOG" 2>/dev/null && break
  sleep 0.1
done

TOKEN=$(grep -o 'http://127.0.0.1:[0-9]*/[^/]*/' "$LOG" | head -1 | sed 's#.*/\([^/]*\)/$#\1#')
if [ -z "$TOKEN" ]; then
  echo "[FAIL] server printed no token"; cat "$LOG"; exit 1
fi

BASE="http://127.0.0.1:$PORT/$TOKEN"
CODE=$(curl -s -o /dev/null -w '%{http_code}' "$BASE/")
test "$CODE" = "200" || { echo "[FAIL] page returned $CODE"; exit 1; }

curl -s -o /dev/null -X POST -d "q001=billing" "$BASE/answer"
curl -s -o /dev/null -X POST -d "q002=&q002:note=uncovered" "$BASE/answer"

STATUS=$(curl -s "$BASE/status")
echo "status: $STATUS"
echo "$STATUS" | grep -q '"answered": 1' || { echo "[FAIL] server disagrees with the click"; exit 1; }

# A token that does not exist must not fall back to somebody else's page.
BAD=$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:$PORT/notatoken/")
test "$BAD" = "404" || { echo "[FAIL] unknown token returned $BAD"; exit 1; }

test -f "$TMP/ann/ann_A.json" || { echo "[FAIL] no sheet written"; exit 1; }
test "$(stat -c '%a' "$TMP/ann/.private/tokens.json")" = "600" || { echo "[FAIL] token file is not 0600"; exit 1; }

echo "annotate-server: ok"
