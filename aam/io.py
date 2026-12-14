"""Reading and writing annotation sheets.

The file shapes are deliberately boring, because a sheet that needs a decoder is
a sheet that will be mistranscribed:

    items.jsonl      one {"id": ..., "text": ...} per line
    ann_<rater>.json one {"rater", "codebook", "answers": {id: label|null}, "notes": {id: code}}

``answers`` values are either a label string or ``null`` for an explicit
abstention. A missing key and a ``null`` value are different things: the first
is a hole in the sheet, the second is a decision. Most naive agreement code
conflates them, and that is how blank sheets score 1.000.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Iterable, Mapping


class SheetError(ValueError):
    """A sheet that cannot be used as evidence."""


def read_jsonl(path: str | Path) -> list[dict]:
    rows: list[dict] = []
    with open(path, encoding="utf-8") as fh:
        for lineno, line in enumerate(fh, 1):
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:  # pragma: no cover - data defect
                raise SheetError(f"{path}:{lineno}: not JSON ({exc})") from exc
    return rows


def write_jsonl(path: str | Path, rows: Iterable[Mapping]) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def load_items(path: str | Path) -> dict[str, dict]:
    """Items as ``{id: item}``, refusing duplicates and missing fields."""
    items: dict[str, dict] = {}
    for row in read_jsonl(path):
        for key in ("id", "text"):
            if key not in row:
                raise SheetError(f"{path}: item without {key!r}: {row!r}")
        if row["id"] in items:
            raise SheetError(f"{path}: duplicate id {row['id']!r}")
        items[row["id"]] = row
    if not items:
        raise SheetError(f"{path}: no items")
    return items


def load_sheet(path: str | Path) -> dict:
    """One rater's sheet: ``{rater, codebook, answers, notes}``."""
    with open(path, encoding="utf-8") as fh:
        try:
            sheet = json.load(fh)
        except json.JSONDecodeError as exc:
            raise SheetError(f"{path}: not JSON ({exc})") from exc
    for key in ("rater", "answers"):
        if key not in sheet:
            raise SheetError(f"{path}: missing {key!r}")
    if not isinstance(sheet["answers"], dict):
        raise SheetError(f"{path}: answers must be an object")
    sheet.setdefault("codebook", "unknown")
    sheet.setdefault("notes", {})
    return sheet


def answers_of(sheet: Mapping) -> dict[str, str | None]:
    return dict(sheet["answers"])


def check_against_packet(sheet: Mapping, items: Mapping[str, dict]) -> list[str]:
    """Problems that make a sheet incomparable with the packet.

    Two defect classes, both silent in a spreadsheet:

    * an answered id that is not in the packet (a stale sheet from a rebuilt
      packet, or a typo)
    * an unanswered id, reported rather than scored: the sheet is incomplete,
      and an incomplete sheet is not a low-agreement sheet.
    """
    problems: list[str] = []
    answered = set(sheet["answers"])
    unknown = sorted(answered - set(items))
    if unknown:
        problems.append(
            f"{sheet.get('rater', '?')}: {len(unknown)} id(s) not in packet, e.g. {unknown[:3]}"
        )
    missing = sorted(set(items) - answered)
    if missing:
        problems.append(
            f"{sheet.get('rater', '?')}: {len(missing)} item(s) never answered, e.g. {missing[:3]}"
        )
    return problems
