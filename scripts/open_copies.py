#!/usr/bin/env python3
"""
open_copies.py

Finds open copies of documents that sit on sites our reader may not open.

Some published rules rest on a page whose site tells automated readers to stay
out (config/blocked_sources.json). Price asked on 2026-12-28 that such records
be traced to open sources and fed from them. The block stays respected: this
script never requests anything from a listed site. It looks in Common Crawl
(https://commoncrawl.org), a public archive of the web that keeps the documents
it was allowed to collect, and records each copy it holds.

It looks for two things:
  address   the exact page a record cites, for every published restriction and
            every held queue row whose source or status page is on a listed host
  lead      other documents on a listed government's own site whose address
            names solar, wind, battery storage, a moratorium or a zoning code

A copy is a place to read, not a finding. The verification agents read it
(`fetch` saves it), compare it with the record and write a review row with
access "archived" and the copy's address in archived_url.

The copy's address is the archive file with the position of the document in
it: https://data.commoncrawl.org/<file>#offset=<n>&length=<n>. `fetch` takes it.
The archive keeps the first 5 MB of a long file. `fetch` saves the whole pages
of a PDF cut that way and says how many there are; quote only what they show.

Each crawl's index is read once per address: data/open_copies_manifest.json
keeps what was searched, so a weekly run reads the newest crawl and any address
added since. A crawl that fails is tried again on the next run.

Outputs
  data/open_copies.csv             one row per document found, newest copy kept
  data/open_copies_manifest.json   crawls searched, and for which targets

Usage
  python scripts/open_copies.py search [--crawls 26] [--max-runtime 900]
  python scripts/open_copies.py worklist          copies no review row cites yet
  python scripts/open_copies.py hosts             records resting on each listed host
  python scripts/open_copies.py fetch <copy_url> <file>

Standard library HTTP only.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from datetime import date
from pathlib import Path

from common import ROOT, read_csv

CONFIG = ROOT / "config" / "blocked_sources.json"
OUT = ROOT / "data" / "open_copies.csv"
MANIFEST = ROOT / "data" / "open_copies_manifest.json"
RESTRICTIONS = ROOT / "data" / "processed" / "restrictions.csv"
QUEUE = ROOT / "data" / "review" / "queue.csv"
REVIEW = [ROOT / "data" / "review" / n for n in
          ("restriction_sources.csv", "status_resolutions.csv", "date_resolutions.csv", "queue.csv")]

BASE = "https://data.commoncrawl.org/"
AGENT = "renewable-opposition"
FIELDS = ["found_url", "kind", "record_url", "instrument_ids", "captured_on", "mime", "length", "truncated",
          "copy_url", "first_seen"]
READ_COLUMNS = ("primary_source_url", "status_evidence_url")


class Refused(Exception):
    """The archive asked us to slow down: stop the run and keep what is done."""


# ── Addresses ────────────────────────────────────────────────────────────────

def host_of(url: str) -> str:
    host = (urllib.parse.urlsplit(url).hostname or "").lower()
    return re.sub(r"^www\d*\.", "", host)


def plain(url: str) -> str:
    """One spelling for an address: no scheme, no www, escapes undone, lower case."""
    return re.sub(r"^https?://(?:www\d*\.)?", "", urllib.parse.unquote(url.strip()), flags=re.I).lower().rstrip("/")


def sort_key(url: str) -> str:
    """The start of the archive's own sort key (com,example)/path) for an address,
    cut before the first character the archive may have written another way."""
    parts = urllib.parse.urlsplit(url)
    path = re.split(r"[^a-z0-9/._-]", (parts.path or "/").lower())[0]
    return ",".join(reversed(host_of(url).split("."))) + ")" + path


def load_config(path: Path = CONFIG) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def listed(url: str, cfg: dict) -> dict | None:
    host = host_of(url)
    return next((h for h in cfg["hosts"] if host == h["host"] or host.endswith("." + h["host"])), None)


def cited(cfg: dict, restrictions: list[dict], queue: list[dict]) -> dict[str, set[str]]:
    """Address on a listed host -> the instruments that rest on it."""
    out: dict[str, set[str]] = {}
    for r in restrictions:
        urls = [r.get(c) or "" for c in READ_COLUMNS]
        if not urls[0]:
            urls.append(r.get("source_url") or "")
        for u in urls:
            if u.startswith("http") and listed(u, cfg):
                out.setdefault(u, set()).add(r.get("instrument_id") or "")
    for r in queue:
        u = r.get("source_url") or ""
        if r.get("entity_type") == "restriction" and r.get("review_status") == "awaiting_review" \
                and u.startswith("http") and listed(u, cfg):
            out.setdefault(u, set()).add("queue:" + (r.get("queue_id") or ""))
    return out


def targets(cfg: dict, addresses: dict[str, set[str]]) -> dict[str, dict]:
    """What to look for in a crawl's index: target id -> {kind, key, url or host}."""
    out = {}
    for u in addresses:
        out[_id(plain(u))] = {"kind": "address", "key": sort_key(u), "url": u}
    for h in cfg["hosts"]:
        if h["kind"] == "government":
            out[_id("host:" + h["host"])] = {"kind": "lead", "key": sort_key(f"https://{h['host']}/"), "host": h["host"]}
    return out


def _id(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:10]


# ── The archive's index ──────────────────────────────────────────────────────

def http_get(url: str, start: int | None = None, length: int | None = None, tries: int = 3) -> bytes:
    headers = {"User-Agent": AGENT}
    if start is not None:
        headers["Range"] = f"bytes={start}-{start + length - 1}"
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429, 503):
                raise Refused(f"HTTP {exc.code}") from exc
            raise
        except OSError:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))
    raise OSError("unreachable")


def crawl_names(get=http_get) -> list[str]:
    """Every crawl on file, newest first."""
    page = get(BASE + "crawl-data/index.html").decode("utf-8", "replace")
    names = sorted(set(re.findall(r"CC-MAIN-20\d\d-\d\d\b(?!-)", page)), reverse=True)
    if not names:
        raise ValueError("the archive's list of crawls changed shape")
    return names


def blocks(lines, keys: list[str], cap: int) -> dict[str, list[tuple[str, int, int]]]:
    """Sort key -> the index blocks that can hold addresses starting with it.
    ``lines`` is cluster.idx, one line per block, in order: a block runs from
    its own first key to the next line's."""
    keys = sorted(set(keys))
    found: dict[str, list] = {k: [] for k in keys}
    open_keys, nxt, prev = [], 0, None
    for line in lines:
        cols = line.rstrip("\n").split("\t")
        if len(cols) < 4:
            continue
        first = cols[0].split(" ")[0]
        block = (cols[1], int(cols[2]), int(cols[3]))
        while nxt < len(keys) and keys[nxt] <= first:
            if prev:
                found[keys[nxt]].append(prev)
            open_keys.append(keys[nxt])
            nxt += 1
        open_keys = [k for k in open_keys if (first.startswith(k) or first < k) and len(found[k]) < cap]
        for k in open_keys:
            found[k].append(block)
        prev = block
    for k in keys[nxt:]:
        if prev:
            found[k].append(prev)
    return found


def entries(block: bytes):
    for line in zlib.decompress(block, 31).decode("utf-8", "replace").splitlines():
        key, _, rest = line.partition(" ")
        stamp, _, body = rest.partition(" ")
        try:
            yield key, stamp, json.loads(body)
        except ValueError:
            continue


def wanted(target: dict, key: str, item: dict, terms: re.Pattern, skip: re.Pattern) -> bool:
    if item.get("status") != "200" or not key.startswith(target["key"]):
        return False
    if target["kind"] == "address":
        return plain(item["url"]) == plain(target["url"])
    address = urllib.parse.unquote(item["url"])
    return bool(terms.search(address)) and not skip.search(address)


def search_crawl(name: str, todo: dict[str, dict], cfg: dict, get=http_get, pause: float = 1.0) -> list[dict]:
    """The rows one crawl gives for the targets in ``todo``."""
    base = f"{BASE}cc-index/collections/{name}/indexes/"
    terms, skip = re.compile(cfg["lead_terms"], re.I), re.compile(cfg["lead_skip"], re.I)
    with tempfile.TemporaryFile("w+", encoding="utf-8", errors="replace") as fh:
        fh.write(get(base + "cluster.idx").decode("utf-8", "replace"))
        fh.seek(0)
        where = blocks(fh, [t["key"] for t in todo.values()], cfg["blocks_per_target"])
    by_block: dict[tuple, list[dict]] = {}
    for t in todo.values():
        for b in where[t["key"]]:
            by_block.setdefault(b, []).append(t)
    out = []
    for (file, start, length), ts in by_block.items():
        for key, stamp, item in entries(get(base + file, start, length)):
            for t in ts:
                if wanted(t, key, item, terms, skip):
                    out.append({
                        "found_url": item["url"], "kind": t["kind"], "record_url": t.get("url", ""),
                        "captured_on": f"{stamp[:4]}-{stamp[4:6]}-{stamp[6:8]}",
                        "mime": item.get("mime-detected") or item.get("mime") or "", "length": item["length"],
                        "truncated": item.get("truncated") or "",
                        "copy_url": f"{BASE}{item['filename']}#offset={item['offset']}&length={item['length']}"})
        time.sleep(pause)
    return out


def document(copy_url: str, get=http_get) -> tuple[str, bytes, int | None]:
    """fetch(), with a PDF the archive cut short made readable. The last item is
    the number of pages kept, or None for a document that arrived whole."""
    source, body = fetch(copy_url, get)
    if body.startswith(b"%PDF") and b"startxref" not in body[-2048:]:
        return (source, *repair_pdf(body))
    return source, body, None


def merge(old: list[dict], new: list[dict], addresses: dict[str, set[str]], today: str) -> list[dict]:
    """One row per document: a whole copy before a cut one, then the newest.
    A lead that is also a cited address is kept as the address."""
    best: dict[str, dict] = {}
    for r in [*old, *new]:
        k = plain(r["found_url"])
        r = {**{f: "" for f in FIELDS}, **r}
        had = best.get(k)
        first = min(x for x in (r["first_seen"] or today, (had or {}).get("first_seen") or today))
        if had is None or (not r["truncated"], r["captured_on"]) > (not had["truncated"], had["captured_on"]):
            pick = r
        else:
            pick = had
        cites = r if r["kind"] == "address" else had if had and had["kind"] == "address" else pick
        best[k] = {**pick, "kind": cites["kind"], "record_url": cites["record_url"], "first_seen": first}
    for r in best.values():
        r["instrument_ids"] = ";".join(sorted(addresses.get(r["record_url"], ())))
    return sorted(best.values(), key=lambda r: (r["kind"], plain(r["found_url"])))


def fetch(copy_url: str, get=http_get) -> tuple[str, bytes]:
    """(the address the copy was taken from, the document) for a copy_url."""
    m = re.fullmatch(re.escape(BASE) + r"(crawl-data/[\w./-]+\.warc\.gz)#offset=(\d+)&length=(\d+)", copy_url)
    if not m or ".." in copy_url:
        raise ValueError("not a copy address from data/open_copies.csv")
    record = zlib.decompress(get(BASE + m.group(1), int(m.group(2)), int(m.group(3))), 31)
    head, _, body = record.split(b"\r\n\r\n", 2)
    uri = re.search(rb"WARC-Target-URI: (\S+)", head)
    if not uri:
        raise ValueError("the archive record has no address")
    return uri.group(1).decode(), body.removesuffix(b"\r\n\r\n")


def repair_pdf(data: bytes) -> tuple[bytes, int]:
    """(a readable PDF, pages kept) from one the archive cut short.

    Common Crawl keeps the first 5 MB of a long file, and a PDF's table of
    contents sits at its end, so ordinary readers open nothing. Every object
    that arrived whole is kept and written into a new file with a new page
    list. Nothing is guessed: a page whose text was cut off is left out, so
    page positions differ from the original's."""
    objects: dict[int, bytes] = {}
    packed: dict[int, bytes] = {}
    for m in re.finditer(rb"(?:^|[\r\n])(\d+) \d+ obj\b", data):
        end = data.find(b"endobj", m.end())
        if end < 0:
            continue
        body = data[m.end():end].strip(b"\r\n ")
        objects[int(m.group(1))] = body
        head = body[:body.find(b"stream")] if b"stream" in body else body
        if b"/ObjStm" not in head:
            continue
        start = re.search(rb"stream\r?\n", body)
        count, first = re.search(rb"/N (\d+)", head), re.search(rb"/First (\d+)", head)
        try:
            text = zlib.decompressobj().decompress(body[start.end():])
            at = [int(x) for x in text[:int(first[1])].split()][:2 * int(count[1])]
        except (TypeError, ValueError, zlib.error):
            continue
        stops = [*at[3::2], len(text) - int(first[1])]
        for number, begin, stop in zip(at[::2], at[1::2], stops):
            packed[number] = text[int(first[1]) + begin:int(first[1]) + stop].strip()
    objects = {n: b for n, b in {**packed, **objects}.items()
               if not re.search(rb"/Type\s*/(ObjStm|XRef)\b", b[:400])}

    def whole(body: bytes) -> bool:
        contents = re.search(rb"/Contents\s*(\[[^\]]*\]|\d+ \d+ R)", body)
        refs = re.findall(rb"(\d+) \d+ R", contents.group(1)) if contents else []
        return bool(refs) and all(int(r) in objects for r in refs)

    pages = [n for n, b in objects.items() if re.search(rb"/Type\s*/Page\b", b) and whole(b)]
    root = max(objects, default=0) + 1
    for n in pages:
        objects[n] = re.sub(rb"/Parent\s*\d+ \d+ R", b"/Parent %d 0 R" % (root + 1), objects[n], count=1)
    objects[root] = b"<</Type/Catalog/Pages %d 0 R>>" % (root + 1)
    objects[root + 1] = b"<</Type/Pages/Count %d/Kids[%s]>>" % (len(pages), b" ".join(b"%d 0 R" % n for n in pages))
    out, places = bytearray(b"%PDF-1.7\n"), []
    for n, body in sorted(objects.items()):
        places.append((n, len(out)))
        out += b"%d 0 obj\n" % n + body + b"\nendobj\n"
    table = len(out)
    out += b"xref\n0 1\n0000000000 65535 f \n"
    for n, place in places:
        out += b"%d 1\n%010d 00000 n \n" % (n, place)
    out += b"trailer\n<</Size %d/Root %d 0 R>>\nstartxref\n%d\n%%%%EOF\n" % (root + 2, root, table)
    return bytes(out), len(pages)


# ── Commands ─────────────────────────────────────────────────────────────────

def _write(rows: list[dict]) -> None:
    import csv
    with OUT.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows({k: r.get(k, "") for k in FIELDS} for r in rows)


def _state() -> tuple[dict, dict[str, set[str]]]:
    cfg = load_config()
    return cfg, cited(cfg, read_csv(RESTRICTIONS), read_csv(QUEUE))


def _save(rows: list[dict], done: dict, today: str) -> None:
    """After every crawl, so a run that is cut off keeps what it finished."""
    _write(rows)
    done["last_run"] = today
    MANIFEST.write_text(json.dumps(done, indent=1, sort_keys=True) + "\n", encoding="utf-8")


def search(crawls: int, max_runtime: float) -> int:
    cfg, addresses = _state()
    every = targets(cfg, addresses)
    done = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {"searched": {}}
    rows = read_csv(OUT) if OUT.exists() else []
    began, today, code = time.monotonic(), date.today().isoformat(), 0
    try:
        names = crawl_names()[:crawls]
    except Refused as exc:
        print(f"::warning::open_copies: the archive refused ({exc}); the next run tries again")
        return 0
    for name in names:
        seen = set(done["searched"].get(name, []))
        todo = {k: t for k, t in every.items() if k not in seen}
        if not todo:
            continue
        if time.monotonic() - began > max_runtime:
            print("open_copies: time is up; the rest waits for the next run")
            break
        try:
            got = search_crawl(name, todo, cfg)
        except Refused as exc:
            print(f"::warning::open_copies: the archive refused ({exc}); the rest waits for the next run")
            break
        except (OSError, ValueError, zlib.error) as exc:
            print(f"::warning::open_copies: {name} failed ({exc})")
            code = 1
            continue
        rows = merge(rows, got, addresses, today)
        done["searched"][name] = sorted(seen | set(todo))
        _save(merge(rows, [], addresses, today), done, today)
        print(f"open_copies: {name}: {len(todo)} targets, {len(got)} copies", flush=True)
    _save(merge(rows, [], addresses, today), done, today)
    return code


def worklist() -> int:
    used = "\n".join(p.read_text(encoding="utf-8") for p in REVIEW)
    rows = [r for r in read_csv(OUT) if r["copy_url"] not in used and (r["kind"] == "lead" or r["instrument_ids"])]
    for r in rows:
        cut = " (cut short)" if r["truncated"] else ""
        print(f"{r['kind']}\t{r['captured_on']}{cut}\t{r['instrument_ids']}\t{r['found_url']}\t{r['copy_url']}")
    print(f"{len(rows)} copies that no review row cites", file=sys.stderr)
    return 0


def hosts() -> int:
    cfg, addresses = _state()
    count: dict[str, set[str]] = {}
    for u, ids in addresses.items():
        count.setdefault(listed(u, cfg)["host"], set()).update(ids)
    for h in cfg["hosts"]:
        print(f"{len(count.get(h['host'], ())):4d}  {h['host']}  {h['rebuild']['decision']}: {h['rebuild']['how']}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Open copies of documents on sites our reader may not open.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search")
    s.add_argument("--crawls", type=int, default=26, help="how many of the newest crawls to cover")
    s.add_argument("--max-runtime", type=float, default=900, help="seconds after which no new crawl is started")
    sub.add_parser("worklist")
    sub.add_parser("hosts")
    f = sub.add_parser("fetch")
    f.add_argument("copy_url")
    f.add_argument("file", type=Path)
    a = ap.parse_args(argv)
    if a.cmd == "search":
        return search(a.crawls, a.max_runtime)
    if a.cmd == "fetch":
        source, body, kept = document(a.copy_url)
        print(f"{source}\n{len(body)} bytes")
        if kept is not None:
            print(f"the archive cut this PDF short: {kept} pages could be saved, and the rest is missing")
        a.file.write_bytes(body)
        return 0
    return worklist() if a.cmd == "worklist" else hosts()


if __name__ == "__main__":
    sys.exit(main())
