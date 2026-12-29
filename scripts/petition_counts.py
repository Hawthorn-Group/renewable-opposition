#!/usr/bin/env python3
"""
petition_counts.py
------------------
Dated signature counts on petitions about solar, wind and battery storage,
read from the petition sites that allow it (R1).

opposition_intensity.py finds a signature count only when a record's own text
states one. This script reads the counts at the petition itself, so a petition
no record mentions is counted too, and its growth can be followed.

config/petition_sites.json holds one dated decision per site. A site marked
`closed` is never requested. A site marked `read` has a reader here: GoPetition
is the only one. For each search term the reader lists the site's petitions in
the United States, opens each one, and keeps the ones about a solar, wind or
battery project or rule. A petition already on file is opened again after
`reread_days`.

What a petition asks for matters: some support a project or ask a county to
lift its ban. `position` says oppose, support or neither. It comes from `readings` in
the config when an agent has read the petition, else from the title's own words
when they are plain. When neither settles it, or no state is found, the field
stays blank, the run names the petition, and opposition_intensity.py leaves it
out.

Never kept: the name of a signer or an organizer, or a comment. The petition
page names its author, and nothing here reads that field.

The site's robots.txt is read first and followed, with one request at a time,
`min_interval_s` apart. A refusal, a challenge page or a changed page stops
that site and keeps its rows. Nothing here goes around a block.

Output
  data/reference/petition_readings.csv   one row per petition per reading date

Usage
  python scripts/petition_counts.py [--max-petitions N] [--strict]

The practice is data-centers' (its petition counts, #1093), restated for this
repository's technologies and place finder. Standard library HTTP only.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
from datetime import date, datetime, timezone

import news_place
from common import ROOT, read_csv, write_csv

CONFIG = ROOT / "config" / "petition_sites.json"
OUT = ROOT / "data" / "reference" / "petition_readings.csv"
AGENT = "renewable-opposition"
FIELDS = ["read_date", "site", "petition_id", "title", "opened", "signatures", "technology", "position", "state",
          "county_fips", "basis", "url"]

TECHNOLOGY = [
    ("solar", re.compile(r"\bsolar\b(?! (?:system|eclipse))|\bphotovoltaic", re.I)),
    ("wind", re.compile(r"\bwind[\s-]*(?:farms?|turbines?|projects?|energy|power|mills?|facilit\w+|development)\b|"
                        r"\bwindmills?\b|\bturbines\b", re.I)),
    ("battery_storage", re.compile(r"\bBESS\b|\bbatter(?:y|ies)\b[^.]{0,30}\b(?:storage|facilit\w+|plant)|"
                                   r"\benergy storage\b", re.I)),
]
_AGAINST = re.compile(r"\b(?:stop|no|not|say no|against|oppos\w+|reject|deny|halt|prevent|ban|moratorium|"
                      r"don'?t (?:let|allow|build))\b", re.I)
_FOR = re.compile(r"\b(?:support\w*|promote|approve|allow|in favou?r|repeal|lift|overturn|yes to|save our solar)\b", re.I)
# "Stop the solar ban" is against a ban, so it settles nothing.
_BAN = re.compile(r"\b(?:ban|moratorium)\b", re.I)
_UNDO = re.compile(r"\b(?:stop|end|no|not|against|oppos\w+|reject|deny|halt|prevent|reverse|remove|cancel|undo|"
                   r"rescind)\b", re.I)
CHALLENGE = re.compile(r"you have been blocked|just a moment\.\.\.|attention required|verify you are human", re.I)


class Stopped(Exception):
    """The site refused, blocked or changed: stop reading it and keep its rows."""


def load_config() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def robots_rules(text: str) -> urllib.robotparser.RobotFileParser:
    """robots.txt as rules. A "User-agent *" line with its colon left out is
    read as the rule for every reader, which is what the site meant."""
    rules = urllib.robotparser.RobotFileParser()
    rules.parse(re.sub(r"(?im)^(user-agent)[ \t]+(?=\*)", r"\1: ", text).splitlines())
    return rules


class Site:
    """One readable petition site: robots.txt first, then one paced request at a time."""

    def __init__(self, cfg: dict, opener=urllib.request.urlopen, sleep=time.sleep):
        if cfg["decision"] != "read":
            raise Stopped(f"{cfg['site']} is closed to us")
        self.cfg, self.opener, self.sleep, self.asked = cfg, opener, sleep, False
        self.rules = robots_rules(self._fetch(cfg["robots_url"]))

    def _fetch(self, url: str) -> str:
        if self.asked:
            self.sleep(self.cfg["min_interval_s"])
        self.asked = True
        try:
            with self.opener(urllib.request.Request(url, headers={"User-Agent": AGENT}), timeout=60) as resp:
                text = resp.read(3_000_000).decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            if exc.code in (404, 410) and "/petitions/" in url:
                return ""  # a petition taken down
            raise Stopped(f"{url} answered HTTP {exc.code}") from exc
        except OSError as exc:
            raise Stopped(f"{url}: {exc}") from exc
        if CHALLENGE.search(text[:5000]):
            raise Stopped(f"{url} answered with a block page")
        return text

    def get(self, url: str) -> str:
        if not self.rules.can_fetch(AGENT, url):
            raise Stopped(f"robots.txt closes {url}")
        return self._fetch(url)


# ── GoPetition ───────────────────────────────────────────────────────────────

def gopetition_list(page: str) -> list[str]:
    if "Search results" not in page:
        raise Stopped("the GoPetition search page changed")
    return re.findall(r'href="/petitions/([\w%.-]+?)\.html" class="petitions-block-item"', page)


def gopetition_page(page: str) -> dict:
    """What is kept from a petition page: never its author or its signers."""
    def meta(name):
        m = re.search(rf'<meta property="{name}"[^>]*\bcontent="([^"]*)"', page)
        return " ".join(html.unescape(m.group(1)).split()) if m else ""
    title, signatures, opened = meta("og:title"), meta("signatures"), meta("created")
    if not title or not re.fullmatch(r"[\d,]+", signatures):
        raise Stopped("the GoPetition petition page changed")
    body = " ".join(re.findall(r'<div class="wordwrap">(.*?)</div>', page, re.S))
    text = html.unescape(re.sub(r"<[^>]+>", " ", body))
    return {"title": title, "target": meta("target"), "signatures": int(signatures.replace(",", "")),
            "opened": datetime.fromtimestamp(int(opened), timezone.utc).date().isoformat() if opened.isdigit() else "",
            "text": " ".join(text.split())}


READERS = {"gopetition": (gopetition_list, gopetition_page)}


# ── What a petition is about ─────────────────────────────────────────────────

def technologies(text: str) -> str:
    return ";".join(t for t, pat in TECHNOLOGY if pat.search(text))


def position(title: str) -> str:
    """oppose or support when the title says so plainly, else blank. A title
    with words of both kinds ("Repeal the wind farm ban"), or against a ban, settles nothing."""
    if _BAN.search(title) and _UNDO.search(title):
        return ""
    against, in_favor = bool(_AGAINST.search(title)), bool(_FOR.search(title))
    return "" if against == in_favor else "oppose" if against else "support"


def describe(petition: dict, reading: dict | None) -> dict:
    """technology, position, state and county_fips, and who decided them:
    `read` for an agent's reading in the config, `words` for the rules here."""
    if reading:
        return {**{k: reading.get(k, "") for k in ("technology", "position", "state", "county_fips")}, "basis": "read"}
    at = news_place.locate(petition["title"])
    if not at.state:
        at = news_place.locate(f"{petition['title']}. {petition['target']}")
    # The title or the target must name the technology and the place. A body
    # that mentions solar once is usually about something else, and one that
    # names a state may mean the developer's (a Michigan petition was put in
    # Minnesota that way).
    return {"technology": technologies(f"{petition['title']}. {petition['target']}"),
            "position": position(petition["title"]), "state": at.state, "county_fips": at.county_fips,
            "basis": "words"}


# ── Run ──────────────────────────────────────────────────────────────────────

def read_site(cfg: dict, readings: dict, off_topic: list[str], rows: list[dict], today: str,
              limit: int | None = None, opener=urllib.request.urlopen, sleep=time.sleep) -> tuple[list[dict], list[str]]:
    """(this run's rows, notes on petitions a reader still has to settle)."""
    list_of, page_of = READERS[cfg["reader"]]
    site, found, notes, new = Site(cfg, opener, sleep), [], [], []
    for term in cfg["terms"]:
        found += list_of(site.get(cfg["search_url"].format(term=urllib.parse.quote_plus(term))))
    last: dict[str, str] = {}
    for r in rows:
        if r["site"] == cfg["site"]:
            last[r["petition_id"]] = max(r["read_date"], last.get(r["petition_id"], ""))
    age = {i: (date.fromisoformat(today) - date.fromisoformat(d)).days for i, d in last.items()}
    due = [i for i in dict.fromkeys([*found, *last])
           if i not in off_topic and (i not in last or age[i] >= cfg["reread_days"])]
    # Never read first, then the longest since a reading.
    due.sort(key=lambda i: last.get(i, ""))
    for pid in due[:limit or cfg["max_petitions"]]:
        url = cfg["petition_url"].format(id=pid)
        page = site.get(url)
        if not page:
            notes.append(f"{pid}: no longer on the site")
            continue
        petition = page_of(page)
        about = describe(petition, readings.get(pid))
        if not about["technology"]:
            if technologies(petition["text"]):
                notes.append(f"{pid}: names a technology only in its body; add it to readings or off_topic")
            continue
        if not (about["position"] and about["state"]):
            notes.append(f"{pid}: position or state not settled; add it to readings")
        new.append({"read_date": today, "site": cfg["site"], "petition_id": pid, "title": petition["title"],
                    "opened": petition["opened"], "signatures": petition["signatures"], **about, "url": url})
    return new, notes


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[3])
    ap.add_argument("--max-petitions", type=int, help="petitions to open this run (default: the config's)")
    ap.add_argument("--strict", action="store_true", help="exit 1 when a readable site could not be read")
    args = ap.parse_args(argv)
    cfg, today, stopped = load_config(), date.today().isoformat(), 0
    rows = read_csv(OUT) if OUT.exists() else []
    for site in cfg["sites"]:
        if site["decision"] != "read":
            continue
        try:
            new, notes = read_site(site, cfg["readings"], cfg["off_topic"], rows, today, args.max_petitions)
        except Stopped as exc:
            stopped += 1
            print(f"::warning::petition_counts: {site['site']} not read ({exc}); its rows are kept")
            continue
        rows += new
        print(f"{site['site']}: {len(new)} petition(s) read, {len(rows)} reading(s) on file")
        for note in notes:
            print(f"  {note}")
    rows.sort(key=lambda r: (r["site"], r["petition_id"], r["read_date"]))
    if rows:
        write_csv(OUT, rows, FIELDS)
    return 1 if args.strict and stopped else 0


if __name__ == "__main__":
    sys.exit(main())
