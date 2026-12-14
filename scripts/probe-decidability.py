#!/usr/bin/env python3
"""Probe used by chapter 7: the evidence list is a mirror, and build refuses.

Kept as a file rather than a heredoc so the output quoted in the book can be
reproduced with one command on any machine:

    python3 scripts/probe-decidability.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from aam import io, packet  # noqa: E402


def main() -> int:
    rows = [{"id": k, **v} for k, v in sorted(io.load_items(ROOT / "data/fixture/round-1/items.jsonl").items())]
    for evidence in (("text",), ("text", "country")):
        problems = packet.decidability(rows, evidence)
        print(evidence, "->", len(problems), "problems", problems[:1])
    try:
        packet.build(rows, evidence=("text", "country"))
    except ValueError as exc:
        print("build refused:", str(exc).split(":")[0])
    print("built keys", sorted(packet.build(rows)[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
