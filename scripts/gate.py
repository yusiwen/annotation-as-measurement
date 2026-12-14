#!/usr/bin/env python3
"""The gate: what a machine can check about a bilingual book.

It checks structure, not argument. A chapter can be perfectly structured and
completely wrong, which is why REVIEW.md exists; but structure is the half that can
be automated, and the half that silently rots when a slug is renamed.

    python3 scripts/gate.py            # full run, non-zero on any problem
    python3 scripts/gate.py --selftest # prove each check can fail
    python3 scripts/gate.py --terms    # term table only
"""

from __future__ import annotations

import argparse
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
LANGS = ("zh", "en")
STATUSES = {"outline", "draft", "review", "done"}
SLUG_RE = re.compile(r"^(?:\d{2}|appendix)-[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

# Length bands, by kind of page. Only status draft and beyond are counted: an
# outline has no business being measured, and measuring it teaches writers to pad.
#
# Chapters carry the argument and get a band. The preface is short by design. The
# appendices are reference pages — a table of terms, five templates, an index of
# standards — and a word band there would reward padding a list, which is the one
# thing a reference page must never do.
BANDS = {
    "chapter": {"zh": (3000, 4300), "en": (1800, 2900)},
    "preface": {"zh": (900, 2600), "en": (600, 1800)},
    "appendix": None,
}
HANZI = re.compile(r"[\u4e00-\u9fff]")
CODE_RE = re.compile(r"```.*?```", re.S)


def kind_of(slug: str) -> str:
    if slug.startswith("appendix-"):
        return "appendix"
    if slug == "00-preface":
        return "preface"
    return "chapter"


def problems_structure(root: Path) -> list[str]:
    out: list[str] = []
    summaries = {}
    for lang in LANGS:
        path = root / "src" / lang / "SUMMARY.md"
        if not path.exists():
            out.append(f"missing src/{lang}/SUMMARY.md")
            continue
        targets = [t for _, t in LINK_RE.findall(path.read_text(encoding="utf-8"))]
        summaries[lang] = targets
        for target in targets:
            page = path.parent / target
            if not page.exists():
                out.append(f"{lang}: SUMMARY links a missing page {target}")
            slug = Path(target).parent.name
            if not SLUG_RE.match(slug):
                out.append(f"{lang}: bad slug {slug!r}")
    if len(summaries) == 2:
        left = {Path(t).parent.name for t in summaries["zh"]}
        right = {Path(t).parent.name for t in summaries["en"]}
        for slug in sorted(left - right):
            out.append(f"slug {slug} exists in zh but not en")
        for slug in sorted(right - left):
            out.append(f"slug {slug} exists in en but not zh")
        if len(summaries["zh"]) != len(summaries["en"]):
            out.append(
                f"page counts differ: zh {len(summaries['zh'])} en {len(summaries['en'])}"
            )
        for lang in LANGS:
            seen = set()
            for target in summaries[lang]:
                slug = Path(target).parent.name
                if slug in seen:
                    out.append(f"{lang}: slug {slug} listed twice")
                seen.add(slug)
            # A page that exists but is not in SUMMARY never reaches the reader: mdBook
            # renders the nav from SUMMARY only. And a link that is not written as a
            # list item is silently swallowed into the previous entry by CommonMark, so
            # "listed" has to mean "listed in a shape mdBook reads".
            for page in (root / "src" / lang).glob("*/index.md"):
                if page.parent.name not in seen:
                    out.append(f"{lang}: {page.relative_to(root)} is not listed in SUMMARY.md")

            # mdBook reads the nav through CommonMark. A link line with no list marker
            # that follows another line without a blank line in between is a lazy
            # continuation: it becomes text inside the entry above and the page is
            # never rendered. Gate this shape here, because the regex above cannot see
            # the difference and the site silently loses the page.
            lines = path.read_text(encoding="utf-8").splitlines()
            for index, line in enumerate(lines):
                if "]( " in line or "](" not in line:
                    continue
                if line.lstrip().startswith("- "):
                    continue
                previous = lines[index - 1].strip() if index else ""
                # A heading or a rule ends its block, so a link on the next line is a
                # new block and mdBook reads it. A paragraph, list item or any other
                # line does not end the block, and there the link is swallowed.
                if previous and not previous.startswith("#") and previous != "---":
                    out.append(
                        f"{lang}: SUMMARY line {index + 1} starts a link without a list marker "
                        "right after another line — mdBook swallows it into the entry above"
                    )
    return out


def _pages(root: Path) -> list[Path]:
    return sorted((root / "src").glob("*/*/index.md"))


def problems_status(root: Path) -> list[str]:
    out: list[str] = []
    for page in _pages(root):
        text = page.read_text(encoding="utf-8")
        head = text.lstrip().splitlines()[0] if text.strip() else ""
        match = re.match(r"<!--\s*status:\s*([a-z]+)\s*-->", head)
        if not match:
            out.append(f"{page.relative_to(root)}: first line must be <!-- status: ... -->")
        elif match.group(1) not in STATUSES:
            out.append(f"{page.relative_to(root)}: unknown status {match.group(1)!r}")
    return out


def prose(text: str) -> str:
    """Everything the reader actually reads.

    Code, tables, HTML comments and the blockquote meta block are excluded, so a
    chapter cannot hit its band by pasting output or by adding a table.
    """
    text = CODE_RE.sub(" ", text)
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    lines = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|") or stripped.startswith("<!--"):
            continue
        if stripped.startswith(">"):
            continue
        lines.append(line)
    return "\n".join(lines)


def count(lang: str, text: str) -> int:
    body = prose(text)
    return len(HANZI.findall(body)) if lang == "zh" else len(body.split())


def problems_length(root: Path) -> list[str]:
    out: list[str] = []
    for page in _pages(root):
        lang = page.relative_to(root).parts[1]
        slug = page.parent.name
        band = BANDS[kind_of(slug)]
        if band is None:
            continue
        text = page.read_text(encoding="utf-8")
        if re.search(r"<!--\s*status:\s*(outline)\s*-->", text, re.I):
            continue
        low, high = band[lang]
        n = count(lang, text)
        if n < low:
            out.append(f"{page.relative_to(root)}: {n} {lang} units, below {low}")
        elif n > high:
            out.append(f"{page.relative_to(root)}: {n} {lang} units, above {high}")
    return out


def code_blocks(text: str) -> list[str]:
    return [block.strip() for block in re.findall(r"```[a-zA-Z]*\n(.*?)```", text, re.S)]


def problems_code_parity(root: Path) -> list[str]:
    out: list[str] = []
    for lang_page in sorted((root / "src" / "zh").glob("*/index.md")):
        slug = lang_page.parent.name
        en_page = root / "src" / "en" / slug / "index.md"
        if not en_page.exists():
            continue
        left = code_blocks(lang_page.read_text(encoding="utf-8"))
        right = code_blocks(en_page.read_text(encoding="utf-8"))
        if left != right:
            out.append(
                f"{slug}: code blocks differ between editions "
                f"({len(left)} zh, {len(right)} en)"
            )
    return out


def problems_terms(root: Path) -> list[str]:
    out: list[str] = []
    path = root / "data" / "terms.tsv"
    if not path.exists():
        return ["missing data/terms.tsv"]
    rows = [r for r in path.read_text(encoding="utf-8").splitlines() if r.strip()]
    if rows[0].split("\t")[:2] != ["zh", "en"]:
        out.append("data/terms.tsv: header must start with zh<TAB>en")
    seen = set()
    for row in rows[1:]:
        cells = row.split("\t")
        if len(cells) < 2:
            out.append(f"data/terms.tsv: row needs at least two columns: {row!r}")
            continue
        if cells[0] in seen:
            out.append(f"data/terms.tsv: duplicate zh term {cells[0]!r}")
        seen.add(cells[0])

    # Appendix A must carry every term the table defines. A glossary that drifts from
    # the table is worse than no glossary: both look authoritative and disagree. An
    # outline stub is exempt, because it has not been written yet.
    for lang, column in (("zh", 0), ("en", 1)):
        page = root / "src" / lang / "appendix-a-terms" / "index.md"
        if not page.exists():
            continue
        text = page.read_text(encoding="utf-8")
        if re.search(r"<!--\s*status:\s*outline\s*-->", text, re.I):
            continue
        for row in rows[1:]:
            cells = row.split("\t")
            if len(cells) <= column:
                continue
            term = cells[column].strip()
            if term and term not in text:
                out.append(f"appendix-a-terms ({lang}): term {term!r} is missing from the page")
    return out


CHECKS = {
    "structure": problems_structure,
    "status": problems_status,
    "length": problems_length,
    "code": problems_code_parity,
    "terms": problems_terms,
}


def run(root: Path = ROOT) -> dict[str, list[str]]:
    return {name: fn(root) for name, fn in CHECKS.items()}


# --- selftest --------------------------------------------------------------

PAGE = """<!-- status: {status} -->

# {title}

> **Thesis**: t
>
> **Deliverable**: d

## Body

{body}
"""


def _write_tree(root: Path, *, status="outline", body="word " * 10, en=True, code=None) -> None:
    for lang in LANGS:
        summary = root / "src" / lang / "SUMMARY.md"
        summary.parent.mkdir(parents=True, exist_ok=True)
        summary.write_text(
            "# Summary\n[x](01-a-thing/index.md)\n", encoding="utf-8"
        )
        page = root / "src" / lang / "01-a-thing" / "index.md"
        page.parent.mkdir(parents=True, exist_ok=True)
        text = PAGE.format(status=status, title="x", body=body)
        if code:
            text += f"\n```bash\n{code[0]}\n```\n"
        page.write_text(text, encoding="utf-8")
    if not en:
        (root / "src" / "en" / "01-a-thing" / "index.md").unlink()
    if code:
        page = root / "src" / "en" / "01-a-thing" / "index.md"
        page.write_text(page.read_text() + f"\n```bash\n{code[1]}\n```\n", encoding="utf-8")
    terms = root / "data" / "terms.tsv"
    terms.parent.mkdir(parents=True, exist_ok=True)
    terms.write_text("zh\ten\ndef\tDef\n", encoding="utf-8")


def selftest() -> int:
    cases = [
        ("structure", dict(en=False), "missing en page is reported"),
        ("status", dict(status="draftt"), "unknown status is reported"),
        ("length", dict(status="draft", body="word " * 5), "short draft is reported"),
        ("code", dict(code=("echo a", "echo b")), "code drift between editions is reported"),
    ]
    failures = 0
    for name, kwargs, label in cases:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_tree(root, **kwargs)
            found = CHECKS[name](root)
            if found:
                print(f"ok   {label}")
            else:
                print(f"FAIL {label}: check reported nothing")
                failures += 1
    # The shape that cost this book its five appendices: a link written without a list
    # marker, glued to the line above. mdBook swallows it into the previous entry, so
    # the page exists, the link resolves, and the site still has no appendix.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write_tree(root)
        for lang in LANGS:
            summary = root / "src" / lang / "SUMMARY.md"
            summary.write_text(
                "# Summary\n[x](01-a-thing/index.md)\n[y](01-a-thing/index.md)\n",
                encoding="utf-8",
            )
        found = problems_structure(root)
        if any("without a list marker" in line for line in found):
            print("ok   a SUMMARY link glued to the line above is reported")
        else:
            print(f"FAIL glued SUMMARY link: check reported {found}")
            failures += 1
    # And the clean tree must pass everything, or the checks above prove nothing.
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        _write_tree(root)
        dirty = {name: found for name, found in run(root).items() if found}
        if dirty:
            print(f"FAIL clean tree reports {dirty}")
            failures += 1
        else:
            print("ok   clean tree passes every check")
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--terms", action="store_true")
    args = parser.parse_args(argv)

    if args.selftest:
        return selftest()

    if args.terms:
        found = problems_terms(ROOT)
        for line in found:
            print(line)
        return 1 if found else 0

    result = run(ROOT)
    total = 0
    for name, found in result.items():
        if found:
            total += len(found)
            print(f"[{name}]")
            for line in found:
                print("  " + line)
        elif not args.quiet:
            print(f"[{name}] ok")
    if total:
        print(f"\ngate: {total} problem(s)")
        return 1
    if not args.quiet:
        pages = len(list((ROOT / "src" / "zh").glob("*/index.md")))
        print(f"\ngate: clean ({pages} pages x 2 languages)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
