"""Extractor for GDELT's Article List (source_id gdelt_article_list).

Input: one raw copy stored by scripts/gdelt_article_list.py, {"window": {...},
"articles": [{date, url, domain, title, desc, lang}]}: every English headline
of the window with a solar, wind or battery word in it.

Output: the leads gdelt_renewable_news makes, by the same rules. That module
decides which headlines are local opposition and how each is read; this one
turns an Article List row into the shape it reads, and settles two things the
DOC search gives and the Article List does not:

  the country   the DOC search names the outlet's country. Here an article is
                dropped when its address ends in another country's code, when
                its outlet is one of FOREIGN_OUTLETS, or when GDELT's one-line
                description is about another country and names no US state.
                Anything else is kept, so a lead can still be foreign: triage
                opens the article before anything is promoted.
  the state     a headline often names a county or a town and leaves out the
                state, while the description gives it. When the headline
                places nothing and the description names exactly one state,
                the headline is placed again with that state, at no more than
                medium confidence, and the note says where the state came
                from.

The description is never stored in a lead as evidence.
"""
from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

from common import STATE_NAMES, read_raw
from extractors import gdelt_renewable_news as news
from news_place import CONFIDENCE_RANK, Place, locate, named_states

ORIGIN = "GDELT Article List"

# Two-letter endings US outlets use too, so they say nothing of the country.
GENERIC_ENDINGS = {"us", "co", "io", "tv", "fm", "me", "ai", "cc", "ws"}
# Outlets abroad on a .com or .net address, seen in the 2026-12-14 to 12-19 files.
FOREIGN_OUTLETS = {
    "timesofindia.indiatimes.com", "economictimes.indiatimes.com", "hindustantimes.com", "thehindu.com",
    "channelnewsasia.com", "straitstimes.com", "pravdareport.com", "dailymail.com", "farminguk.com",
    "manxradio.com", "theturtleislandnews.com", "sherbrookerecord.com", "qcostarica.com",
}


def from_us(domain: str, desc: str) -> bool:
    ending = domain.rsplit(".", 1)[-1]
    if len(ending) == 2 and ending not in GENERIC_ENDINGS:
        return False
    if domain in FOREIGN_OUTLETS:
        return False
    return not news.FOREIGN.search(desc) or bool(named_states(desc))


def place(headline: str, desc: str) -> Place:
    """The headline's place, read with the description's state when the
    headline alone places nothing."""
    found = locate(headline)
    states = named_states(desc)
    if found.state or named_states(headline) or len(states) != 1:
        return found
    again = locate(f"{headline}, {STATE_NAMES[states[0]]}")
    if again.state != states[0]:
        return found
    confidence = min(again.confidence, "medium", key=lambda c: CONFIDENCE_RANK[c])
    return replace(again, confidence=confidence, reason=f"{again.reason} (state from GDELT's description)")


def extract(raw_path: Path, source: dict) -> list[dict]:
    payload = json.loads(read_raw(Path(raw_path)).decode("utf-8-sig"))
    rows = payload.get("articles") if isinstance(payload, dict) else None
    articles, descs = [], {}
    for row in rows if isinstance(rows, list) else []:
        if not isinstance(row, dict):
            continue
        art = {k: v for k, v in row.items() if isinstance(v, str)}
        domain = art.get("domain", "").lower().removeprefix("www.")
        desc = news.plain(art.get("desc", ""))
        if art.get("lang") != "en" or not from_us(domain, desc):
            continue
        articles.append({"url": art.get("url", ""), "title": art.get("title", ""), "domain": domain,
                         "seendate": art.get("date", "").replace("-", ""), "language": "English",
                         "sourcecountry": "United States"})
        descs.setdefault(art.get("title", ""), desc)
    return news.leads(articles, ORIGIN, lambda art, headline: place(headline, descs.get(art["title"], "")))
