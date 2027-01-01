#!/usr/bin/env python3
"""Compare README_ja.md with README.md and list what has drifted apart.

Usage: python3 scripts/check_readme_ja.py [directory of the two files]

Exit status 0 when they agree, 1 when they do not. Works offline, with the
standard library only. It compares:
  - the rows of the product, project and app tables, with the links of each row
  - the prices of the licensed products and the sponsorship amounts
  - every link of the two files, apart from the exceptions listed below
  - the links to a place within README_ja.md

It cannot compare the meaning of the text. After changing a description or
the terms of a sponsorship in README.md, read README_ja.md as well.
"""
import re
import sys
from pathlib import Path

REPO = "https://github.com/cool-japan/cool-japan/blob/main/"

# English link -> the link README_ja.md uses in its place.
REPLACED = {
    "https://cooljapan.tech/wasm/en/": "https://cooljapan.tech/wasm/",
    "https://cooljapan.tech/wasm/terms/en/#prices": "https://cooljapan.tech/wasm/terms/#prices",
    "https://cooljapan.tech": "https://ja.cooljapan.tech/",
    "https://sky.cooljapan.tech/": "https://sky.cooljapan.tech/ja/",
    "assets/oxisky-shinjuku.webp": "assets/oxisky-shinjuku-ja.webp",
    "assets/oxigis-tour.webp": "assets/oxigis-tokyo-ja.webp",
    REPO + "README_ja.md": REPO + "README.md",
}
# Links left out of README_ja.md on purpose.
ONLY_ENGLISH = {
    "https://img.shields.io/badge/crates-": "exact crate count, changes often",
    "https://img.shields.io/badge/Read_the_Story-": "badge; the story is linked in the text",
}
# Links that only README_ja.md has, on purpose.
ONLY_JAPANESE = {
    "https://wik.jp/": "OxiRS in use, for readers in Japan",
    "https://laos.jp/": "OxiRS in use, for readers in Japan",
}
MONEY = re.compile(r"\$[\d,]+k?")
LINK = re.compile(r"\]\(([^)\s]+)\)")


def links(text):
    return {REPLACED.get(u, u) for u in LINK.findall(text) if not u.startswith("#")}


def rows(text):
    """Map the key of each table row to (links, amounts).

    The key is the name in bold or the project column; apps, whose names are
    translated, go by the link in their first cell.
    """
    found = {}
    for line in text.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        first = cells[0]
        if first in ("...", "…") or len(cells) < 3 or set(first) <= set("-: "):
            continue
        app = LINK.search(first)
        if app:
            key = app.group(1)
        elif cells[-1].startswith("[→]") and not re.match(r"\*\*Oxi", first):
            key = cells[1]
        elif first.startswith("**"):
            key = first.strip("*")
        else:
            continue  # a heading
        found[key] = (links(line), MONEY.findall(line))
    return found


def compare(english, japanese):
    problems = []
    en, ja = rows(english), rows(japanese)
    if not en:
        problems.append("no table rows found in README.md: has its layout changed?")
    problems += [f"row missing from README_ja.md: {k}" for k in en if k not in ja]
    problems += [f"row only in README_ja.md: {k}" for k in ja if k not in en]
    for key in en.keys() & ja.keys():
        for what, a, b in zip(("links", "amounts"), en[key], ja[key]):
            if a != b:
                problems.append(f"{what} of {key} differ: README.md {a}, README_ja.md {b}")

    en_links, ja_links = links(english), links(japanese)
    for url in sorted(en_links - ja_links):
        if not url.startswith(tuple(ONLY_ENGLISH)):
            problems.append(f"link missing from README_ja.md: {url}")
    problems += [f"link only in README_ja.md: {u}" for u in sorted(ja_links - en_links - ONLY_JAPANESE.keys())]

    anchors = set(re.findall(r'<a id="([^"]+)">', japanese))
    for url in sorted(set(LINK.findall(japanese))):
        if url.startswith("#") and url[1:] not in anchors:
            problems.append(f"README_ja.md links to {url}, which it does not have")
    return problems


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    english = (root / "README.md").read_text(encoding="utf-8")
    japanese = (root / "README_ja.md").read_text(encoding="utf-8")
    problems = compare(english, japanese)
    for problem in problems:
        print(problem)
    print(f"{len(problems)} difference(s), {len(rows(english))} table rows compared")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
