"""
gdelt_article_list.py
---------------------
The fetcher for sources with `fetch_method: gdelt_article_list`: GDELT's
Article List, small gzipped files that name every online news article GDELT
saw, with its title, one-line description, address, outlet, language and
date. They are plain downloads, so nothing here meets the rate limit that
refuses about half of the DOC search queries (gdelt_renewable_news).

fetch.py calls fetch_window once per run. It reads every file published since
the last stored window, keeps the articles whose language and title match the
source's `keep_lang` and `keep_title` in config/sources.yaml, and stores them
as one raw JSON copy:

  {"window": {"from", "to", "files", "failed", "articles_read"},
   "articles": [{date, url, domain, title, desc, lang}, ...]}

The full files are not kept: a week is about 1,300 of them and close to 1 GB.
GDELT keeps them at the same address, so the window names what to read again.

The manifest row's url ends in #<from>-<to>, and the next run starts there,
less OVERLAP_HOURS for files that came late. A run that finds no file, or
fails to read more than MAX_FAILED_SHARE of them, is recorded as an error and
moves nothing: the next run reads the window again. A run stopped by its time
budget stores what it read, and its window ends there.

Files appear in bursts of up to three, a minute apart, four times an hour
(MINUTES). There is no index, so a name that does not exist answers 404: that
is not a failure.

The practice is data-centers' gdelt_articles.py (the address, the minutes and
the settling time), restated for this repository's raw store and manifest.
"""
from __future__ import annotations

import gzip
import json
import re
import time
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime, timedelta, timezone

import requests

MINUTES = (1, 2, 3, 16, 17, 18, 31, 32, 33, 46, 47, 48)
STAMP = "%Y%m%d%H%M"
FIELDS = ("date", "url", "domain", "title", "desc", "lang")
# A file is read only once it is this old: data-centers found uploads running
# about an hour behind the time in the name (2026-12-26).
SETTLE_MINUTES = 90
OVERLAP_HOURS = 6
# The first window, and the longest one after an outage.
MAX_DAYS = 15
MAX_FAILED_SHARE = 0.05
WORKERS = 6
BATCH = 144          # half a day of names: how often the time budget is checked
TRIES = 3
TIMEOUT_S = 60
# One connection per worker process, kept open from file to file.
SESSION = requests.Session()


def stamps(start: datetime, end: datetime) -> list[str]:
    """The names of the files a window can hold: start <= time < end."""
    out = []
    hour = start.replace(minute=0, second=0, microsecond=0)
    while hour < end:
        for m in MINUTES:
            t = hour.replace(minute=m)
            if start <= t < end:
                out.append(t.strftime(STAMP))
        hour += timedelta(hours=1)
    return out


def _parse(stamp: str) -> datetime:
    return datetime.strptime(stamp, STAMP).replace(tzinfo=timezone.utc)


def last_end(manifest: list[dict], source_id: str) -> datetime | None:
    """Where the last stored window of this source ended."""
    for row in reversed(manifest):
        m = re.search(r"#\d{12}-(\d{12})$", row.get("url", ""))
        if row.get("source_id") == source_id and not row.get("error") and m:
            return _parse(m.group(1))
    return None


def window(manifest: list[dict], source_id: str, now: datetime) -> tuple[datetime, datetime]:
    """(from, to) for this run."""
    end = (now - timedelta(minutes=SETTLE_MINUTES)).replace(second=0, microsecond=0)
    last = last_end(manifest, source_id)
    earliest = end - timedelta(days=MAX_DAYS)
    start = max(last - timedelta(hours=OVERLAP_HOURS), earliest) if last else earliest
    return start, end


def kept_articles(blob: bytes, keep_title: str, keep_lang: str) -> tuple[int, list[dict]]:
    """(articles in one file, the ones the source keeps). A broken line is
    skipped."""
    title_rx = re.compile(keep_title, re.I)
    lang_mark = json.dumps(keep_lang).encode("utf-8")
    read, kept = 0, []
    for line in gzip.decompress(blob).splitlines():
        # Most lines are other languages: parsing only the rest is what keeps
        # a week of files to about a minute.
        if lang_mark not in line:
            read += bool(line.strip())
            continue
        try:
            art = json.loads(line)
        except ValueError:
            continue
        if not isinstance(art, dict):
            continue
        read += 1
        title = art.get("title")
        if art.get("lang") == keep_lang and isinstance(title, str) and title_rx.search(title):
            kept.append({k: art.get(k) or "" for k in FIELDS})
    return read, kept


def read_file(job: tuple[str, str, str]) -> tuple[str, int, list[dict]]:
    """('ok' | 'missing' | 'failed', articles read, articles kept) for one
    file. Runs in a worker process."""
    url, keep_title, keep_lang = job
    for attempt in range(TRIES):
        if attempt:
            time.sleep(2 * attempt)
        try:
            resp = SESSION.get(url, timeout=TIMEOUT_S)
            if resp.status_code == 404:
                return "missing", 0, []
            resp.raise_for_status()
            return ("ok", *kept_articles(resp.content, keep_title, keep_lang))
        except (requests.RequestException, OSError, EOFError):   # OSError: not a gzip file
            continue
    return "failed", 0, []


def fetch_window(source: dict, manifest: list[dict], deadline: float | None = None, clock=time.monotonic,
                 now: datetime | None = None, read_all=None) -> tuple[str, bytes | None, str]:
    """(url, the raw copy, error) for this run's window. The copy is None when
    there is an error. `read_all` maps read_file over jobs (tests pass their
    own)."""
    start, end = window(manifest, source["source_id"], now or datetime.now(timezone.utc))
    names = stamps(start, end)
    jobs = [(source["url"].format(stamp=n), source["keep_title"], source["keep_lang"]) for n in names]
    counts = {"ok": 0, "missing": 0, "failed": 0}
    read, articles, seen, done = 0, [], set(), 0
    pool = None
    if read_all is None:
        pool = ProcessPoolExecutor(WORKERS)
        read_all = pool.map
    try:
        while done < len(jobs) and not (deadline is not None and clock() >= deadline):
            batch = jobs[done:done + BATCH]
            for state, n, kept in read_all(read_file, batch):
                counts[state] += 1
                read += n
                for art in kept:
                    if art["url"] not in seen:
                        seen.add(art["url"])
                        articles.append(art)
            done += len(batch)
    finally:
        if pool:
            pool.shutdown()
    if done < len(jobs):
        end = _parse(names[done])
    url = f"{source['url']}#{start.strftime(STAMP)}-{end.strftime(STAMP)}"
    asked = counts["ok"] + counts["failed"]
    if not done:
        return url, None, "skipped: run time budget reached"
    if not asked:
        return url, None, f"refused: none of {done} file names exist"
    if counts["failed"] > MAX_FAILED_SHARE * asked:
        return url, None, f"refused: {counts['failed']} of {asked} files could not be read"
    if not read:
        return url, None, f"refused: no article in {counts['ok']} files"
    copy = {"window": {"from": start.strftime(STAMP), "to": end.strftime(STAMP), "files": counts["ok"],
                       "failed": counts["failed"], "articles_read": read},
            "articles": articles}
    return url, json.dumps(copy, ensure_ascii=False, separators=(",", ":")).encode("utf-8"), ""
