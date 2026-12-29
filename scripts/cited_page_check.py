#!/usr/bin/env python3
"""Check a reading against the page it cites, before anyone relies on it.

Every reading in this repository names a document and quotes it. This module
opens that document again and looks for the quote, so a sentence that is not on
the page is caught by a machine and not by the sample the qc-auditor opens.

  python scripts/cited_page_check.py packets .packets/<run>/restriction/*.draft.json
  python scripts/cited_page_check.py rows --base origin/main

`packets` takes the draft and review packets of docs/AGENTS.md. `rows` takes
the rows this checkout adds or changes in the review files, against a commit.

What it says about each reading
  ok        the page opened and every quote is on it
  missing   the page opened and a quote is not on it. In a packet this is an
            error (exit 1): the reader corrects the quote or the source, or the
            session opens the page and sees the quote there (some code
            websites load their text later). In a row it is a question,
            because a note may also quote the record.
  look      a quote is on the page only in part (a page break or a scanned
            word can do this), or the page does not show the reading's date
            or place. Open the page and decide.
  unread    this module could not read the page (refused, a bot check, a
            scan, a spreadsheet, a page built in the browser). It says
            nothing against the reading: the reader may have another route.

It never signs in, answers a bot check or tries another way round a refusal.
It writes nothing, and a match is never evidence that a reading is right: the
blind second reading decides that.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import shutil
import subprocess
import sys
import unicodedata
import zipfile
import zlib
from html import unescape
from html.parser import HTMLParser
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import open_copies  # noqa: E402
from common import ROOT, read_csv  # noqa: E402
from fetch import SESSION  # noqa: E402

REVIEW = "data/review"
# file: (key column, link column, date column, text that quotes the page)
ROW_FILES = {
    "restriction_sources.csv": ("instrument_id", "primary_source_url", "", "note"),
    "outcome_resolutions.csv": ("source_record_id", "evidence_url", "evidence_date", "evidence_note"),
    "status_resolutions.csv": ("instrument_id", "evidence_url", "evidence_date", "note"),
    "date_resolutions.csv": ("instrument_id", "evidence_url", "date_enacted", "note"),
    "queue.csv": ("queue_id", "source_url", "adopted_date", "evidence_text"),
}
READ_ACCESS = ("opened", "archived")
MONTHS = ("January February March April May June July August September October November December").split()
MIN_PAGE = 200          # letters and digits: less than this is not a page of text
THIN_PAGE = 1500        # a missing quote on a page this short is not held against the reading
MIN_WORDS = 4           # a shorter quoted passage is a term, not a quotation
WINDOW = 6              # words per piece when a quote is looked for in part
PART = 0.6              # share of pieces found that makes a quote a partial match
MAX_BYTES = 60_000_000
_WALL = re.compile(r"just a moment|verify(ing)? (that )?you are (a )?human|enable javascript|captcha|access denied|"
                   r"request unsuccessful|attention required|unusual traffic", re.I)
_QUOTED = re.compile(r"(?:^|(?<=[\s(:]))\"(?=\S)([^\"]{12,900})(?<=\S)\"|“([^”]{12,900})”")
_GAP = re.compile(r"\s*(?:\[[^\]]{0,80}\]|\.\s?\.\s?\.|…|\s[/|]\s|\n\s*\n)\s*")
_SKIP_TAGS = {"script", "style", "noscript", "template", "svg"}


def _s(v) -> str:
    return "" if v is None else str(v).strip()


def squeeze(text: str) -> str:
    """Letters and digits only, so a line break, a hyphen at the end of a
    line or a curly quote never hides a match."""
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", text).casefold())


class _Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        self.skip += tag in _SKIP_TAGS

    def handle_endtag(self, tag):
        if tag in _SKIP_TAGS and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def html_text(html: str) -> str:
    p = _Text()
    p.feed(html)
    p.close()
    return " ".join(p.parts)


def docx_text(body: bytes) -> str:
    """The words of a Word file; "" for a spreadsheet or any other archive."""
    try:
        with zipfile.ZipFile(io.BytesIO(body)) as z:
            info = z.getinfo("word/document.xml")
            if info.file_size > MAX_BYTES:
                return ""
            xml = z.read(info).decode("utf-8", "replace")
    except (KeyError, zipfile.BadZipFile):
        return ""
    return unescape(re.sub(r"<[^>]+>", "", re.sub(r"</w:p>|<w:br[^>]*>|<w:tab[^>]*>", " ", xml)))


def pdf_text(body: bytes) -> str:
    """The text layer, one form feed after each page."""
    if not shutil.which("pdftotext"):
        return ""
    done = subprocess.run(["pdftotext", "-q", "-", "-"], input=body, capture_output=True, timeout=120)
    return done.stdout.decode("utf-8", "replace")


def read_page(url: str, get=SESSION.get) -> tuple[str, str]:
    """(text, ""), or ("", why it could not be read)."""
    if not re.match(r"https?://", url):
        return "", "no web address"
    if url.startswith(open_copies.BASE):  # one document inside an archive file of about 1 GB
        try:
            text = pdf_text(open_copies.document(url)[1])
        except (OSError, ValueError, zlib.error, open_copies.Refused, subprocess.TimeoutExpired) as e:
            return "", type(e).__name__
        return (text, "") if len(squeeze(text)) >= MIN_PAGE else ("", "an archived file with no text layer")
    try:
        with get(url, timeout=40, stream=True) as r:
            if r.status_code != 200:
                return "", f"HTTP {r.status_code}"
            body = b""
            for chunk in r.iter_content(1 << 20):
                body += chunk
                if len(body) > MAX_BYTES:
                    return "", "too large"
            kind = r.headers.get("Content-Type", "").lower()
            charset = r.encoding if "charset" in kind else "utf-8"
    except requests.RequestException as e:
        return "", type(e).__name__
    if body[:1024].lstrip().startswith(b"%PDF"):
        try:
            text, what = pdf_text(body), "a PDF with no text layer, or no pdftotext here"
        except subprocess.TimeoutExpired:
            return "", "a PDF that took too long"
    elif body.startswith(b"PK"):
        text, what = docx_text(body), "a spreadsheet or another file that is not a page of text"
    elif re.search(r"html|^text/|[/+]xml|json", kind):
        try:
            raw = body.decode(charset, "replace")
        except LookupError:
            raw = body.decode("utf-8", "replace")
        text, what = (html_text(raw) if "<" in raw[:2000] else raw), "a page with almost no text"
    else:
        return "", f"not a page of text ({kind or 'no type given'})"
    n = len(squeeze(text))
    if n < THIN_PAGE and _WALL.search(text):
        return "", "a bot check or a refusal page"
    return (text, "") if n >= MIN_PAGE else ("", what)


def passages(quote: str) -> list[str]:
    """A quote cut where the reader left words out."""
    return [p for p in _GAP.split(quote) if len(p.split()) >= MIN_WORDS]


def share_found(passage: str, page: str) -> float:
    """1.0 when the passage is on the (squeezed) page, else the share of its
    pieces of WINDOW words that are."""
    if squeeze(passage) in page:
        return 1.0
    words = passage.split()
    pieces = [squeeze(" ".join(words[i:i + WINDOW])) for i in range(0, len(words), WINDOW)]
    pieces = [p for p in pieces if p]
    return min(0.99, sum(p in page for p in pieces) / len(pieces)) if len(pieces) > 1 else 0.0


def date_on_page(value: str, text: str) -> bool:
    """True when the page shows the date, to the precision it is given in."""
    m = re.fullmatch(r"(\d{4})(?:-(\d\d))?(?:-(\d\d))?", value)
    if not m or (m[2] and not 1 <= int(m[2]) <= 12):
        return True
    y, mo, d = m[1], int(m[2] or 0), int(m[3] or 0)
    if not mo:
        return y in text
    name = rf"{MONTHS[mo - 1][:3]}(?:{MONTHS[mo - 1][3:]}|t)?\.?"
    if d:
        rx = (rf"{y}-{mo:02d}-{d:02d}|\b{name}\s*{d}(?:st|nd|rd|th)?\b|\b{d}(?:st|nd|rd|th)?\s+(?:day\s+of\s+)?{name}"
              rf"|\b0?{mo}[/.-]0?{d}[/.-](?:{y}|{y[2:]})\b")
    else:
        rx = rf"{y}-{mo:02d}|\b{name}\s*(?:\d{{1,2}}(?:st|nd|rd|th)?,?\s*)?{y}|\b0?{mo}/(?:\d{{1,2}}/)?(?:{y}|{y[2:]})\b"
    return re.search(rx, text, re.I) is not None


def place_name(name: str) -> str:
    """"Dearborn County" -> "Dearborn", "Clinton Township (Butler County)" -> "Clinton"."""
    name = re.split(r"[(,;]", name)[0]
    return re.sub(r"\b(county|parish|borough|township|town|city|village|charter|of)\b", " ", name, flags=re.I).strip()


def packet_readings(p: dict, where: str) -> list[dict]:
    """The documents one packet says were read, each with what it quotes."""
    out = []

    def add(item: dict, name: str, link: str = "source_url", quote: str = "quote", when: str = "", place: str = ""):
        if _s(item.get("access")) not in READ_ACCESS or not _s(item.get(quote)):
            return
        out.append({"where": name, "url": _s(item.get("archived_url")) or _s(item.get(link)),
                    "quotes": passages(_s(item.get(quote))), "date": when, "place": place, "strict": True})

    if _s(p.get("queue")) == "county":
        for i, r in enumerate(p.get("restrictions") or [], start=1):
            if isinstance(r, dict):
                add(r, f"{where} restrictions[{i}]", quote="evidence_text", when=_s(r.get("adopted_date")),
                    place=_s(r.get("municipality")) or _s(r.get("county")) or _s(p.get("county")))
        return out
    for name, link in (("cases", "case_source_url"), ("leads", "source_url"), ("items", "source_url")):
        for i, item in enumerate(p.get(name) or [], start=1):
            if isinstance(item, dict):
                add(item, f"{where} {name}[{i}]", link=link)
    add(p, where, when=_s(p.get("evidence_date")) or _s(p.get("date_enacted")))
    return out


def row_readings(name: str, rows: list[dict]) -> list[dict]:
    key, link, when, text = ROW_FILES[name]
    out = []
    for r in rows:
        if _s(r.get("access")) not in READ_ACCESS:
            continue
        found = [a or b for a, b in _QUOTED.findall(_s(r.get(text)))]
        if name == "queue.csv" and not found:
            found = [_s(r.get(text))]
        quotes = [p for q in found for p in passages(q)]
        if quotes:
            out.append({"where": f"{name}:{_s(r.get(key))}", "url": _s(r.get("archived_url")) or _s(r.get(link)),
                        "quotes": quotes, "date": _s(r.get(when)) if when else "",
                        "place": _s(r.get("jurisdiction")) or _s(r.get("municipality")) or _s(r.get("county")),
                        "strict": False})
    return out


def changed_rows(name: str, base: str) -> list[dict]:
    done = subprocess.run(["git", "show", f"{base}:{REVIEW}/{name}"], cwd=ROOT, capture_output=True, check=True)
    old = {tuple(sorted(r.items())) for r in csv.DictReader(io.StringIO(done.stdout.decode("utf-8-sig")))}
    return [r for r in read_csv(ROOT / REVIEW / name) if tuple(sorted(r.items())) not in old]


def judge(reading: dict, reader) -> dict:
    text, why = reader(reading["url"])
    out = {"where": reading["where"], "url": reading["url"], "says": []}
    if why:
        return {**out, "result": "unread", "says": [why]}
    page, thin = squeeze(text), len(squeeze(text)) < THIN_PAGE
    scans = sum(len(squeeze(leaf)) < 40 for leaf in text.split("\f")[:-1])
    missing = False
    for q in reading["quotes"]:
        share = share_found(q, page)
        short = q if len(q) <= 90 else q[:87] + "..."
        if share == 1:
            continue
        if share >= PART:
            out["says"].append(f'on the page in part: "{short}"')
        elif scans:
            out["says"].append(f'not in the text layer, but {scans} of the pages are scans: "{short}"')
        elif thin:
            return {**out, "result": "unread", "says": ["a short page without the quote; it may load the rest later"]}
        else:
            missing = True
            out["says"].append(f'not on the page: "{short}"')
    if reading["date"] and not date_on_page(reading["date"], text):
        out["says"].append(f"the page does not show the date {reading['date']}")
    place = place_name(reading["place"])
    if place and squeeze(place) not in page:
        out["says"].append(f"the page does not name {place}")
    return {**out, "result": "missing" if missing else "look" if out["says"] else "ok"}


def run(readings: list[dict], reader=read_page) -> list[dict]:
    seen: dict[str, tuple[str, str]] = {}

    def once(url):
        if url not in seen:
            seen[url] = reader(url)
        return seen[url]

    return [judge(r, once) for r in readings]


def main(argv=None, reader=read_page) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("packets").add_argument("packets", nargs="+")
    sub.add_parser("rows").add_argument("--base", default="origin/main")
    a = ap.parse_args(argv)
    if a.cmd == "packets":
        readings = [r for path in a.packets
                    for r in packet_readings(json.loads(Path(path).read_text(encoding="utf-8")), path)]
    else:
        readings = [r for name in ROW_FILES for r in row_readings(name, changed_rows(name, a.base))]
    results = run(readings, reader)
    for r in results:
        if r["result"] != "ok":
            print(f"{r['result']:8}{r['where']}  {r['url']}")
            for line in r["says"]:
                print(f"        {line}")
    count = {k: sum(r["result"] == k for r in results) for k in ("ok", "missing", "look", "unread")}
    print(f"{len(results)} readings with a quote: " + ", ".join(f"{n} {k}" for k, n in count.items()))
    return int(a.cmd == "packets" and count["missing"] > 0)


if __name__ == "__main__":
    raise SystemExit(main())
