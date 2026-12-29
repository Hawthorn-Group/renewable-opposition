#!/usr/bin/env python3
"""Later news about records that are still open.

A record is usually built from early coverage ("Board to vote on solar
moratorium"), so it cannot say how the matter ended. This module looks for
each open record in the headlines that live intake has stored
(data/raw/gdelt_article_list/ and data/raw/gdelt_renewable_news/) and gives
the ones published after the record's own date.

verification_worklist.py calls it on every build. A record with later news
moves to the top of its worklist with the headline's address in located_url,
so the daily verification routine reads that article next. A headline is a
place to look and never evidence: nothing here changes a record, and a rule on
the books still needs its own source document (docs/VERIFICATION_ROUTINE.md).

Which headline belongs to which record
  A project    the headline carries the project's name less its common words
               ("Rainbow Springs Solar Farm" gives "rainbow springs"), and the
               same technology. A name of one word also needs the state, the
               county or the town in the headline or in GDELT's description.
               A project named only for its county or town is not looked for.
  A rule       the headline names the rule's county or town, one of its
               technologies, and an instrument (moratorium, ban, ordinance,
               zoning and the like). When neither the headline nor the
               description names a state, the match says so. A rule in
               force is matched only by a headline that says a rule was
               lifted, extended or has expired.
  Either       a headline that names another state and not the record's own
               is not a match, nor is one from an outlet abroad.

Usage
  python scripts/later_news.py            print the matches; writes nothing
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from classify import latest_date  # noqa: E402
from common import PROCESSED_DIR, ROOT, read_raw  # noqa: E402
from extractors import gdelt_article_list as article_list  # noqa: E402
from extractors import gdelt_renewable_news as news  # noqa: E402
from news_place import named_states, norm  # noqa: E402
from resolutions import record_key  # noqa: E402

RAW = ROOT / "data" / "raw"
RAW_FOLDERS = ("gdelt_article_list", "gdelt_renewable_news")
OPEN_OUTCOMES = ("pending", "needs_review")
SHOWN = 3              # headlines a note lists, newest first
OPEN_RULES = ("pending", "lapsed_unconfirmed")
# Words that say what a project is and not which one it is.
COMMON_WORDS = frozenset(
    "solar wind farm farms project projects energy power center centre facility storage battery bess park ranch "
    "station plant array generation generating renewable renewables community development proposed proposal the "
    "of and at in near a an i ii iii iv phase llc inc co company county township town city village unnamed "
    "multiple various several utility scale mw megawatt offshore onshore turbine turbines system systems".split())
# Hints that name a rule and not a project's own permit.
RULE_HINTS = {"moratorium", "pause", "ban", "setback", "ordinance", "zoning"}


def _s(v) -> str:
    return "" if v is None else str(v).strip()


def day(text: str) -> date | None:
    m = re.match(r"(\d{4})-?(\d{2})-?(\d{2})", text or "")
    try:
        return date(*map(int, m.groups())) if m else None
    except ValueError:
        return None


def published(url: str, seen: date | None) -> date | None:
    """GDELT's date is the day it saw the page. An address that carries an
    earlier year and month (/2025/07/) gives the last day of that month."""
    m = re.search(r"/(20\d{2})/(0[1-9]|1[0-2])/", url)
    if not m or seen is None:
        return seen
    return min(seen, latest_date(f"{m.group(1)}-{m.group(2)}") or seen)


def headlines(folders=None) -> list[dict]:
    """Every stored US headline that names a technology, oldest first, each
    address once: {date, url, title, text, techs, states}."""
    out: dict[str, dict] = {}
    for folder in folders or [RAW / f for f in RAW_FOLDERS]:
        for path in sorted(Path(folder).glob("*.json*")):
            payload = json.loads(read_raw(path).decode("utf-8-sig"))
            for art in payload.get("articles", []) if isinstance(payload, dict) else []:
                if not isinstance(art, dict):
                    continue
                art = {k: v for k, v in art.items() if isinstance(v, str)}
                url = art.get("url", "")
                when = published(url, day(art.get("date") or art.get("seendate") or ""))
                title = news.description_of(news.tidy(news.plain(art.get("title", ""))))
                if url in out or when is None or not url.startswith(("http://", "https://")):
                    continue
                techs = news.technologies(title)
                desc = news.plain(art.get("desc", ""))
                domain = art.get("domain", "").lower().removeprefix("www.")
                if not techs or not article_list.from_us(domain, desc):
                    continue
                text = f"{title}. {desc}"
                out[url] = {"date": when, "url": url, "title": title, "text": norm(text), "title_norm": norm(title),
                            "techs": set(techs), "states": set(named_states(text)),
                            "rule_change": bool(news.status(title, "restriction")),
                            "rule": bool(RULE_HINTS & set(news.hints(title)))}
    return sorted(out.values(), key=lambda h: (h["date"], h["url"]))


def has(text: str, name: str) -> bool:
    return bool(name) and f" {name} " in f" {text} "


def project_key(name: str) -> str:
    """The words of a project's name that say which project it is, when they
    stand together; '' when the name has none."""
    words = norm(name).split()
    while words and (words[-1] in COMMON_WORDS or words[-1].isdigit()):
        words.pop()
    while words and (words[0] in COMMON_WORDS or words[0].isdigit()):
        words.pop(0)
    key = " ".join(words)
    return key if len(key) >= 4 else ""


def _names(row: dict) -> list[str]:
    """The record's town and county, as a headline prints them."""
    town = re.sub(r"^(?:town|city|village|township|charter township) of ", "", norm(_s(row.get("municipality"))))
    return [n for n in (town, norm(_s(row.get("county")))) if n]


def _state_agrees(row: dict, h: dict) -> bool:
    return not h["states"] or _s(row.get("state")) in h["states"]


def matches_project(row: dict, h: dict) -> str:
    """Why the headline is about this project, or ''."""
    key = project_key(_s(row.get("project_name")))
    # "Will County Solar Farm" has no name of its own: every solar story from
    # the county would match.
    places = {n.removesuffix(" county").removesuffix(" parish") for n in _names(row)}
    if not key or key in places or not has(h["title_norm"], key) or not _state_agrees(row, h):
        return ""
    if not h["techs"] & set(_s(row.get("technology")).split(";")):
        return ""
    if h["states"] or any(has(h["text"], n) for n in _names(row)):
        return "names the project and its place"
    return "names the project" if len(key.split()) > 1 else ""


def matches_rule(row: dict, h: dict) -> str:
    """Why the headline is about this rule, or ''."""
    name = norm(_s(row.get("jurisdiction")))
    kind = _s(row.get("jurisdiction_type")).lower()
    if kind in ("county", "parish") and not name.endswith((" county", " parish")):
        name = f"{name} {kind}"
    if len(name) < 4 or not h["rule"] or not has(h["title_norm"], name) or not _state_agrees(row, h):
        return ""
    if not h["techs"] & set(_s(row.get("technology")).split(";")):
        return ""
    # "Milan" is also "Milan Township" or "Milan County": the headline's next
    # word must not turn the town into something else.
    if kind not in ("county", "parish") and re.search(rf"\b{re.escape(name)} (?:county|parish)\b", h["title_norm"]):
        return ""
    if _s(row.get("currency")) not in OPEN_RULES and not h["rule_change"]:
        return ""
    return "names the place and a rule" + ("" if h["states"] else ", no state named")


def _found(rows: list[dict], key, matcher, since, stored: list[dict]) -> dict[str, dict]:
    """key(row) -> {url, why, note}: the newest match, and a note of the last few."""
    out: dict[str, dict] = {}
    for row in rows:
        start, titles = since(row), {}
        for h in stored:
            why = matcher(row, h) if start is None or h["date"] > start else ""
            if why:                       # stored is oldest first: the last one wins
                titles.pop(h["title"], None)
                titles[h["title"]] = (h, why)
        if titles:
            last = list(titles.values())[-SHOWN:][::-1]
            out[key(row)] = {"url": last[0][0]["url"], "why": last[0][1],
                                     "note": "; ".join(f"{h['date'].isoformat()} {h['title']}" for h, _ in last)}
    return out


def later_news(projects: list[dict], restrictions: list[dict], stored: list[dict]
               ) -> tuple[dict[str, dict], dict[str, dict]]:
    """(record_key -> newest later headline, instrument_id -> the same),
    for open records, and for rules in force that a headline says changed."""
    open_projects = [p for p in projects if _s(p.get("outcome")) in OPEN_OUTCOMES]
    return (_found(open_projects, record_key, matches_project,
                   lambda p: latest_date(_s(p.get("event_date_text"))), stored),
            _found(restrictions, lambda r: _s(r.get("instrument_id")), matches_rule,
                   rule_known_to, stored))


def rule_known_to(row: dict) -> date | None:
    """The last day anyone read this rule's status or its source, so a
    headline already followed up does not bring the rule back."""
    known = [day(_s(row.get(f))) for f in ("status_as_of", "status_checked_on", "primary_source_checked_on")]
    return max((d for d in known if d), default=day(_s(row.get("date_enacted_iso"))))


def main() -> int:
    projects = json.loads((PROCESSED_DIR / "contested_projects.json").read_text(encoding="utf-8"))
    restrictions = json.loads((PROCESSED_DIR / "restrictions.json").read_text(encoding="utf-8"))
    stored = headlines()
    for label, found in zip(("project", "rule"), later_news(projects, restrictions, stored), strict=True):
        for rid, h in found.items():
            print(f"{label} {rid}: {h['note']} ({h['why']}) {h['url']}")
        print(f"{len(found)} {label}(s) with later news, from {len(stored)} stored headlines")
    return 0


if __name__ == "__main__":
    sys.exit(main())
