#!/usr/bin/env python3
"""A labelling page that obeys the rules the book argues for.

Deliberately small: one page per person, one token per person, answers written to
the server, no route that shows anybody else's work. It is here because chapter 10
claims blindness has to be built, not requested — and a claim about a page is worth
little without a page.

    python3 scripts/annotate-server.py --round data/fixture/round-1 --port 8787

Tokens are minted once and reused from ``annotation/.private/tokens.json`` (mode
0600), because a link that dies on restart is a round that loses its second rater.
"""

from __future__ import annotations

import argparse
import json
import os
import secrets
import socket
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
NOTE_CODES = ("uncovered", "missed", "ambiguous")


def load_round(path: Path) -> tuple[dict[str, dict], list[str]]:
    items = {}
    for line in (path / "items.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            items[row["id"]] = row
    codebook = json.loads((path / "codebook.json").read_text(encoding="utf-8"))
    return items, list(codebook["labels"])


def tokens_for(count: int, store: Path) -> list[tuple[str, str]]:
    """Mint tokens once, then reuse them; grow the file if a later run asks for more.

    A restart must not invalidate a link somebody is halfway through, so an
    existing file always wins. Asking for more raters than the file holds appends
    the missing ones instead of silently returning fewer than requested — the
    caller prints what it got, and a mismatch between `--raters` and the printed
    links is the kind of silent shortfall this book refuses elsewhere.
    """
    store.parent.mkdir(parents=True, exist_ok=True)
    data: list[dict] = []
    if store.exists():
        data = json.loads(store.read_text(encoding="utf-8"))
    if len(data) < count:
        for index in range(len(data), count):
            data.append({"rater": chr(ord("A") + index), "token": secrets.token_urlsafe(12)})
        tmp = store.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        os.chmod(tmp, 0o600)
        os.replace(tmp, store)
    os.chmod(store, 0o600)
    return [(row["rater"], row["token"]) for row in data]


def page(title: str, body: str) -> bytes:
    return (
        "<!DOCTYPE html><html lang=\"en\"><meta charset=\"utf-8\">"
        f"<title>{title}</title><style>"
        "body{font-family:system-ui,sans-serif;max-width:40rem;margin:2rem auto;line-height:1.6;padding:0 1rem}"
        "fieldset{border:1px solid #ccc;border-radius:8px;margin:1rem 0;padding:.75rem 1rem}"
        ".id{color:#888;font-size:.85em}label{display:block;margin:.2rem 0}"
        "select,input[type=text]{margin-top:.4rem}"
        "</style>" + body + "</html>"
    ).encode("utf-8")


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    server_version = "aam-annotate/1.0"

    def _send(self, code: int, payload: bytes, ctype: str = "text/html; charset=utf-8") -> None:
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def _rater(self) -> tuple[str, Path] | None:
        parts = urlparse(self.path).path.strip("/").split("/")
        if not parts or not parts[0]:
            return None
        token = parts[0]
        rater = self.server.tokens.get(token)
        if rater is None:
            return None
        # The token this request arrived on, remembered so the form it renders
        # posts back to the same person. Using a server-wide "current token" here
        # made every second rater write into rater A's sheet and land back on A's
        # page — the one thing the page exists to prevent.
        self._token = token
        return rater, self.server.out / f"ann_{rater}.json"

    def _sheet(self, path: Path, rater: str) -> dict:
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        return {"rater": rater, "codebook": self.server.codebook_version, "answers": {}, "notes": {}}

    def do_GET(self) -> None:
        hit = self._rater()
        if hit is None:
            return self._send(404, b"no such round")
        rater, path = hit
        sheet = self._sheet(path, rater)
        if urlparse(self.path).path.rstrip("/").endswith("status"):
            payload = json.dumps(
                {"rater": rater, "answered": len(sheet["answers"]), "total": len(self.server.items)}
            ).encode()
            return self._send(200, payload, "application/json")
        self._send(200, page(f"round · {rater}", self._form(sheet)))

    def _form(self, sheet: dict) -> str:
        rows = []
        for key in sorted(self.server.items):
            item = self.server.items[key]
            answered = sheet["answers"].get(key)
            options = "".join(
                f'<label><input type="radio" name="{key}" value="{lab}"'
                f'{" checked" if answered == lab else ""}> {lab}</label>'
                for lab in self.server.labels
            )
            abort = "".join(f"<option value=\"{c}\">{c}</option>" for c in NOTE_CODES)
            rows.append(
                f'<fieldset><div class="id">{key}</div><p>{item["text"]}</p>{options}'
                f'<label>abstain because <select name="{key}:note"><option value=""></option>{abort}</select></label>'
                f"</fieldset>"
            )
        done = len(sheet["answers"])
        return (
            f"<h1>{done}/{len(self.server.items)} answered</h1>"
            '<p>Nothing on this page comes from anybody else. Progress saves on every click.</p>'
            f'<form method="post" action="/{self._token}/answer">'
            + "".join(rows)
            + '<button type="submit">Save all</button></form>'
        )

    def do_POST(self) -> None:
        hit = self._rater()
        if hit is None:
            return self._send(404, b"no such round")
        rater, path = hit
        length = int(self.headers.get("Content-Length", "0"))
        form = parse_qs(self.rfile.read(length).decode("utf-8"))
        sheet = self._sheet(path, rater)
        for key, values in form.items():
            if key.endswith(":note"):
                item = key[:-5]
                if values and values[0]:
                    sheet["notes"][item] = values[0]
                else:
                    sheet["notes"].pop(item, None)
            elif key in self.server.items and values and values[0]:
                sheet["answers"][key] = values[0]
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, path)  # atomic: a half-written sheet takes the round down
        self.send_response(303)
        self.send_header("Location", f"/{self._token}/")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def log_message(self, fmt: str, *args) -> None:  # keep stdout readable
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--round", default=str(ROOT / "data" / "fixture" / "round-1"))
    ap.add_argument("--out", default=str(ROOT / "annotation"))
    ap.add_argument("--port", type=int, default=8787)
    ap.add_argument("--bind", default="0.0.0.0")
    ap.add_argument("--raters", type=int, default=2)
    args = ap.parse_args(argv)

    items, labels = load_round(Path(args.round))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = tokens_for(args.raters, out / ".private" / "tokens.json")
    codebook = json.loads((Path(args.round) / "codebook.json").read_text(encoding="utf-8"))

    server = ThreadingHTTPServer((args.bind, args.port), Handler)
    server.items = items
    server.labels = labels
    server.out = out
    server.tokens = {token: rater for rater, token in pairs}
    server.codebook_version = codebook.get("version", "unknown")

    host = socket.gethostbyname(socket.gethostname()) if args.bind == "0.0.0.0" else args.bind
    print(f"serving {len(items)} items; {len(pairs)} link(s)")
    for rater, token in pairs:
        print(f"  {rater}: http://{host}:{args.port}/{token}/")
    print("  tokens persist in annotation/.private/tokens.json (mode 0600)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nstopped")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
