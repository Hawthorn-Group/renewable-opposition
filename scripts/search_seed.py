#!/usr/bin/env python3
"""
search_seed.py

Gives a research agent somewhere unusual to begin. Agents that work in parallel
and type the same obvious query read the same well-linked pages, and a model
asked to "be different" tends to pick the same few differences. So the seed is
drawn by code, from three lists (docs/web_searching.md, section 2):

  starting path      one of the eight in the guide's table
  unusual document   a kind of file few people search for (a soil boring log)
  unusual setting    a feature that changes who wrote about a place (a quarry)

The document and the setting come from configs/search_seeds.json. They are
prompts for a search and say nothing about the item. The same item, date and
pass always give the same seed; a new two-week period gives a new one, so a
repeat search begins elsewhere.

Usage
  python3 scripts/search_seed.py KEY [KEY ...]     one seed per item id or topic
  python3 scripts/search_seed.py KEY --second      for a second reader of the item
  python3 scripts/search_seed.py KEY --papers      for tools, papers and datasets
  python3 scripts/search_seed.py --selftest
Stdlib only; Python 3.11.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE_MD = os.path.join(ROOT, "docs", "web_searching.md")
CONFIGS = [os.path.join(ROOT, d, "search_seeds.json") for d in ("configs", "config")]
PERIOD_DAYS = 14     # as long as a logged item stays out of the research batches


def starting_paths(kind: str = "records") -> list[str]:
    """The starting paths in order, from the guide's table."""
    with open(GUIDE_MD, encoding="utf-8") as fh:
        rows = re.findall(r"^\| (\d)\. ([^|]+?) \| ([^|]+?) \| ([^|]+?) \|", fh.read(), flags=re.M)
    if [int(n) for n, *_ in rows] != list(range(1, 9)):
        raise RuntimeError("docs/web_searching.md: the starting path table has moved or changed shape")
    return [f"{n}. {name}: {papers if kind == 'papers' else records}" for n, name, records, papers in rows]


def _draw(*parts) -> int:
    return int(hashlib.sha256("|".join(map(str, parts)).encode("utf-8")).hexdigest(), 16)


def starting_path(key: str, day: date, second: bool = False, kind: str = "records") -> str:
    """The item's path. It moves on by one each period; a second reader starts four away."""
    paths = starting_paths(kind)
    return paths[(_draw(key) + day.toordinal() // PERIOD_DAYS + (4 if second else 0)) % len(paths)]


def lists(kind: str = "records") -> dict[str, list[str]]:
    with open(next(p for p in CONFIGS if os.path.exists(p)), encoding="utf-8") as fh:
        return json.load(fh)["lists"][kind]


def rare_details(key: str, day: date, second: bool = False, kind: str = "records") -> tuple[str, str]:
    """One kind of document and one setting, drawn apart, so the pairs number in the hundreds."""
    period, li = day.toordinal() // PERIOD_DAYS, lists(kind)
    return tuple(li[name][_draw(name, key, period, second) % len(li[name])] for name in ("documents", "settings"))


def seed(key: str, day: date, second: bool = False, kind: str = "records") -> str:
    document, setting = rare_details(key, day, second, kind)
    return (f"Starting path: {starting_path(key, day, second, kind)}\n"
            f"Unusual document to look for: {document}\n"
            f"Unusual setting to try: {setting}\n"
            "(The last two are prompts for a search. They are not facts about the item.)")


def selftest() -> int:
    bad = 0

    def check(name, cond):
        nonlocal bad
        bad += not cond
        print(("ok   " if cond else "FAIL ") + name)

    d0 = date(2026, 12, 28)
    later = d0 + timedelta(days=PERIOD_DAYS)
    check("the guide lists eight paths", len(starting_paths()) == 8)
    check("a batch spreads over every path",
          len({starting_path(f"{i:05d}", d0) for i in range(1, 80, 2)}) == 8)
    check("the same item and date give the same path",
          starting_path("19001", d0) == starting_path("19001", d0))
    check("a repeat search and a second reader start elsewhere",
          len({starting_path("19001", d0), starting_path("19001", later),
               starting_path("19001", d0, True)}) == 3)
    for kind in ("records", "papers"):
        li = lists(kind)
        check(f"{kind}: no entry is repeated", all(len(v) == len(set(v)) >= 20 for v in li.values()))
        pairs = {rare_details(f"{i:05d}", d0, kind=kind) for i in range(1, 41)}
        check(f"{kind}: forty items draw at least thirty different pairs", len(pairs) >= 30)
    check("the details change on a repeat and for a second reader",
          len({rare_details("19001", d0), rare_details("19001", later), rare_details("19001", d0, True)}) == 3)
    check("a paper seed uses the paper column", starting_path("x", d0) != starting_path("x", d0, kind="papers"))
    print("all checks passed" if not bad else f"{bad} check(s) failed")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[1])
    ap.add_argument("keys", nargs="*", metavar="KEY")
    ap.add_argument("--second", action="store_true")
    ap.add_argument("--papers", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not a.keys:
        ap.error("give at least one item id or topic")
    for k in a.keys:
        print(f"[{k}]\n{seed(k, date.today(), a.second, 'papers' if a.papers else 'records')}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
