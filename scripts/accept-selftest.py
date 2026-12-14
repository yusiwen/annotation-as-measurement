#!/usr/bin/env python3
"""Negative controls for the acceptance gate.

Every control breaks one thing on a copy of the clean fixture and asserts that the
named check refuses. A check that cannot fail is decoration, so this script is the
evidence that the gate is not decoration — and it is cheap enough to run in CI.

    python3 scripts/accept-selftest.py

Exits non-zero if any control fails to fire.
"""

from __future__ import annotations

import json
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from aam import accept  # noqa: E402

CLEAN = ROOT / "data" / "fixture" / "round-1-clean"


def controls(root: Path) -> list[tuple[str, Path, str]]:
    """(name, round dir, check that must fail)."""
    out: list[tuple[str, Path, str]] = []
    sandbox = root / "sandbox"

    # 1. The codebook moved on; the sheets did not.
    versioned = sandbox / "version"
    shutil.copytree(CLEAN, versioned)
    path = versioned / "codebook.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["version"] = "v9"
    path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    out.append(("codebook bumped to v9", versioned, "codebook version pinned"))

    # 2. A class is declared and nothing uses it.
    unused = sandbox / "unused"
    shutil.copytree(CLEAN, unused)
    path = unused / "codebook.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["labels"] = list(data["labels"]) + ["pause"]
    path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    out.append(("declared class with no items", unused, "every class has support"))

    # 3. Only one sheet survives.
    lonely = sandbox / "lonely"
    shutil.copytree(CLEAN, lonely)
    (lonely / "ann_b.json").unlink()
    (lonely / "ann_c.json").unlink()
    out.append(("a single sheet", lonely, "two raters"))

    # 4. An answer names an item the packet does not contain.
    stale = sandbox / "stale"
    shutil.copytree(CLEAN, stale)
    path = stale / "ann_a.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["answers"]["q999"] = "billing"
    path.write_text(json.dumps(data, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    out.append(("stale id from an older packet", stale, "sheets match packet"))
    return out


def main() -> int:
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, path, expected in controls(Path(tmp)):
            rows = accept.run(path)
            failed = [r["check"] for r in rows if not r["ok"]]
            if expected in failed:
                print(f"ok   {name}: {expected} refused ({len(failed)} failing check(s))")
            else:
                print(f"FAIL {name}: {expected} did not refuse; failed {failed}")
                failures += 1
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
