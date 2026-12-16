#!/usr/bin/env python3
"""Local government meetings that discussed solar, wind or battery storage.

Source: LocalView, the database of local government public meetings posted
to YouTube (Barari, Simko and Reece; Harvard Dataverse, CC0 1.0), pinned in
config/localview.json. About 309,000 meetings from about 990 places,
2008 to 2026, each with its auto-generated transcript. The swarm job
localview-meeting-mentions (config/swarm_jobs.json) runs one unit per
transcript archive: the worker streams the archive (nothing is saved to
disk) and searches every transcript for the configured terms.

A meeting mentions a technology when its transcript holds the technology's
pattern. It is a siting meeting when a restriction word (moratorium,
ordinance, setback, special use permit, rezoning, siting, ban and the like)
falls within `window` characters of a technology word. Auto-captions make
mistakes, so a hit is a lead to read, never a finding: a siting meeting is
not a restriction, and nothing here enters the record without the usual
reading and blind review.

  fetch UNIT OUTDIR   stream the pinned archive UNIT (part1, part2, part3);
                      write OUTDIR/<UNIT>.csv (one row per meeting with a hit)
                      and OUTDIR/<UNIT>.meta.json (counts and the file's size)
  validate UNIT OUTDIR  the rows are whole, every id is unique, counts agree
  merge OUTDIR        join the hits to the pinned metadata, place each meeting
                      in its county, and write the three outputs named in
                      config/localview.json:
                        county_years    per county and year: meetings,
                                        meetings with a transcript, meetings
                                        mentioning each technology, siting
                                        meetings
                        meetings        every siting meeting, with its date,
                                        body, county, link and one snippet
                        headwind_input  per county and year, the share of the
                                        county's transcribed meetings through
                                        that year that were siting meetings
                                        (blank under min_meetings); a
                                        proposed Headwind input, trialled by
                                        the weekly promotion rule
  --selftest          offline

A meeting is placed by LocalView's own place code: a five-digit code is a
county; a seven-digit code is a Census place, placed in the county holding
its Gazetteer internal point (geo.county_at); a meeting that covers several
places uses LocalView's predicted place. Unplaced meetings are counted and
left out.

Exit codes follow the swarm harness: 0 done, 1 failed, 2 partial. The last
printed line is the note on the progress board. Run it in a session or on
Price's Mac, never in GitHub Actions (about 5.5 GB of archives).
"""
from __future__ import annotations

import csv
import gzip
import io
import json
import re
import sys
import tarfile
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, write_csv  # noqa: E402

CONFIG = ROOT / "config" / "localview.json"
HIT_FIELDS = ["id", "channel_id", "solar", "wind", "storage", "siting", "snippet"]
NO_TRANSCRIPT = "<No transcript available>"
TIMESTAMP = re.compile(r"\[\d+:\d\d(?::\d\d)?\]")


def config() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))


class Matcher:
    def __init__(self, cfg: dict):
        self.terms = {k: re.compile(v, re.I) for k, v in cfg["terms"].items()}
        self.restriction = re.compile(cfg["restriction"], re.I)
        self.window, self.snip = int(cfg["window"]), int(cfg["snippet_chars"])

    def scan(self, text: str) -> dict | None:
        text = " ".join(TIMESTAMP.sub(" ", text).split())
        counts = {k: len(p.findall(text)) for k, p in self.terms.items()}
        if not any(counts.values()):
            return None
        snippet, siting = "", 0
        for k, p in self.terms.items():
            for m in p.finditer(text):
                lo, hi = max(0, m.start() - self.window), m.end() + self.window
                if self.restriction.search(text, lo, hi):
                    siting += 1
                    if not snippet:
                        half = self.snip // 2
                        a, b = max(0, m.start() - half), min(len(text), m.end() + half)
                        snippet = text[a:b]
        return {**counts, "siting": siting, "snippet": snippet}


def _name_ids(name: str) -> tuple[str, str] | None:
    base = name.rsplit("/", 1)[-1]
    for ext in (".txt.gz", ".txt"):
        if base.endswith(ext):
            base = base[: -len(ext)]
            break
    else:
        return None
    if "__" not in base:
        return None
    ch, vid = base.split("__", 1)
    return ch, vid


def scan_tar(stream, matcher: Matcher) -> tuple[list[dict], dict]:
    rows, stats = [], {"files": 0, "no_transcript": 0, "unreadable": 0}
    read_ids: list[str] = []
    with tarfile.open(fileobj=stream, mode="r|") as tar:
        for m in tar:
            if not m.isfile():
                continue
            ids = _name_ids(m.name)
            if not ids:
                continue
            stats["files"] += 1
            raw = tar.extractfile(m).read()
            try:
                text = (gzip.decompress(raw) if m.name.endswith(".gz") else raw).decode("utf-8", "replace")
            except (OSError, EOFError):
                stats["unreadable"] += 1
                continue
            if text.strip().startswith(NO_TRANSCRIPT):
                stats["no_transcript"] += 1
                continue
            read_ids.append(ids[1])
            hit = matcher.scan(text)
            if hit:
                rows.append({"id": ids[1], "channel_id": ids[0], **hit})
    stats["read_ids"] = read_ids
    return rows, stats


def _open(url: str, timeout: int = 600):
    """Dataverse refuses urllib's default user agent."""
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "renewable-opposition"}),
                                  timeout=timeout)


class ResumingStream(io.RawIOBase):
    """A forward-only download that reopens with an HTTP Range from where it
    stopped when the connection drops (long downloads through a proxy do)."""

    def __init__(self, url: str, tries: int = 8):
        self.url, self.pos, self.tries, self.resp = url, 0, tries, None
        self.size = 0
        self._open()

    def _open(self):
        req = urllib.request.Request(self.url, headers={"User-Agent": "renewable-opposition",
                                                        **({"Range": f"bytes={self.pos}-"} if self.pos else {})})
        self.resp = urllib.request.urlopen(req, timeout=600)
        if self.pos and self.resp.status != 206:
            raise OSError("the server ignored the Range request")
        if not self.pos:
            self.size = int(self.resp.headers.get("Content-Length") or 0)

    def readable(self):
        return True

    def readinto(self, b):
        for attempt in range(self.tries):
            try:
                n = self.resp.readinto(b)
                self.pos += n
                return n
            except (ConnectionError, TimeoutError, OSError):
                if attempt == self.tries - 1:
                    raise
                try:
                    self.resp.close()
                except OSError:
                    pass
                self._open()
        return 0


def _url(cfg: dict, file_id: int) -> str:
    return f"{cfg['api']}/access/datafile/{file_id}"


def _check_pin(cfg: dict) -> str | None:
    url = f"{cfg['api']}/datasets/:persistentId/?persistentId={cfg['doi']}"
    with _open(url, 120) as r:
        v = json.load(r)["data"]["latestVersion"]
    got = f"{v.get('versionNumber')}.{v.get('versionMinorNumber')}"
    ids = {f["dataFile"]["id"] for f in v["files"]}
    want = set(cfg["units"].values()) | {cfg["meta_file_id"]}
    if got != cfg["version"] or not want <= ids:
        return f"LocalView is at version {got}, the pin is {cfg['version']}: change config/localview.json on purpose"
    return None


def fetch(unit: str, outdir: Path) -> int:
    cfg = config()
    if unit not in cfg["units"]:
        print(f"unknown unit {unit}")
        return 1
    bad = _check_pin(cfg)
    if bad:
        print(bad)
        return 1
    outdir.mkdir(parents=True, exist_ok=True)
    stream = ResumingStream(_url(cfg, cfg["units"][unit]))
    rows, stats = scan_tar(io.BufferedReader(stream, 1 << 20), Matcher(cfg))
    size = stream.size
    if size and stream.pos != size:
        print(f"{unit}: read {stream.pos} of {size} bytes")
        return 1
    write_csv(outdir / f"{unit}.csv", rows, HIT_FIELDS)
    meta = {"unit": unit, "file_id": cfg["units"][unit], "bytes": size, "hits": len(rows), **stats,
            "version": cfg["version"]}
    (outdir / f"{unit}.meta.json").write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")
    print(f"{unit}: {stats['files']} files, {len(rows)} with a hit, "
          f"{sum(1 for x in rows if int(x['siting']))} siting")
    return 0


def validate(unit: str, outdir: Path) -> int:
    meta = json.loads((outdir / f"{unit}.meta.json").read_text(encoding="utf-8"))
    with open(outdir / f"{unit}.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    ids = [r["id"] for r in rows]
    problems = []
    if meta["files"] < 1000:
        problems.append(f"only {meta['files']} transcripts read")
    if len(rows) != meta["hits"]:
        problems.append("row count differs from the meta file")
    if len(set(ids)) != len(ids):
        problems.append("a meeting id repeats")
    for r in rows:
        if not all(str(r[k]).isdigit() for k in ("solar", "wind", "storage", "siting")):
            problems.append(f"{r['id']}: counts are not whole numbers")
            break
    if meta["unreadable"] > 0.01 * meta["files"]:
        print(f"{unit}: {meta['unreadable']} unreadable transcripts")
        return 2
    print(f"{unit}: " + ("; ".join(problems) if problems else f"ok, {len(rows)} rows"))
    return 1 if problems else 0


# ---------------------------------------------------------------- merge

def place_points(cfg: dict) -> dict[str, tuple[float, float]]:
    """Census place GEOID (7 digits) -> internal point, from the Gazetteer."""
    with _open(cfg["gazetteer_places"], 300) as r:
        z = zipfile.ZipFile(io.BytesIO(r.read()))
    name = next(n for n in z.namelist() if n.endswith(".txt"))
    out = {}
    with z.open(name) as f:
        rd = csv.DictReader(io.TextIOWrapper(f, encoding="utf-8"), delimiter="\t")
        for r in rd:
            r = {k.strip(): (v or "").strip() for k, v in r.items()}
            try:
                out[r["GEOID"]] = (float(r["INTPTLAT"]), float(r["INTPTLONG"]))
            except (KeyError, ValueError):
                continue
    return out


def county_of(code: str, predicted: str, points: dict, county_at) -> str:
    code = (code or "").strip()
    if ";" in code:
        code = (predicted or "").strip()
    code = code.split(".")[0]
    if code.isdigit() and len(code) in (4, 5):
        return code.zfill(5)
    if code.isdigit() and len(code) in (6, 7):
        pt = points.get(code.zfill(7))
        return county_at(*pt) if pt else ""
    return ""


def aggregate(meta_rows: list[dict], hits: dict[str, dict], min_meetings: int) -> tuple[list, list, list]:
    """meta_rows: id, county_fips, year, date, government_type, place, title,
    has_transcript (bool). Returns county_years, siting meetings, headwind rows."""
    cy: dict[tuple[str, int], dict] = {}
    siting = []
    for m in meta_rows:
        f, y = m["county_fips"], m["year"]
        if not f or not y:
            continue
        c = cy.setdefault((f, y), {"county_fips": f, "year": y, "meetings": 0, "transcribed": 0,
                                   "solar": 0, "wind": 0, "storage": 0, "siting": 0})
        c["meetings"] += 1
        if not m["has_transcript"]:
            continue
        c["transcribed"] += 1
        h = hits.get(m["id"])
        if not h:
            continue
        for k in ("solar", "wind", "storage"):
            c[k] += int(int(h[k]) > 0)
        if int(h["siting"]) > 0:
            c["siting"] += 1
            siting.append({"meeting_id": m["id"], "url": "https://youtube.com/watch?v=" + m["id"],
                           "county_fips": f, "place": m["place"], "government_type": m["government_type"],
                           "meeting_date": m["date"], "title": m["title"][:160].replace("\u2014", " - ").replace("\u2013", "-"),
                           "solar": h["solar"], "wind": h["wind"], "storage": h["storage"],
                           "snippet": h["snippet"].replace("\u2014", " - ").replace("\u2013", "-")})
    county_years = sorted(cy.values(), key=lambda r: (r["county_fips"], r["year"]))
    head, run = [], {}
    for r in county_years:
        t = run.setdefault(r["county_fips"], [0, 0])
        t[0] += r["transcribed"]
        t[1] += r["siting"]
        share = f"{t[1] / t[0]:.4f}" if t[0] >= min_meetings else ""
        head.append({"county_fips": r["county_fips"], "year": r["year"], "transcribed_to_date": t[0],
                     "siting_to_date": t[1], "siting_meeting_share": share})
    siting.sort(key=lambda r: (r["county_fips"], r["meeting_date"], r["meeting_id"]))
    return county_years, siting, head


def merge(outdir: Path) -> int:
    import duckdb
    import geo

    cfg = config()
    hits: dict[str, dict] = {}
    for unit in cfg["units"]:
        with open(outdir / f"{unit}.csv", newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                hits[r["id"]] = r
    meta_path = outdir / "meta_localview.parquet"
    if not meta_path.exists():
        with _open(_url(cfg, cfg["meta_file_id"])) as r:
            meta_path.write_bytes(r.read())
    tx: set[str] = set()
    for unit in cfg["units"]:
        tx |= set(json.loads((outdir / f"{unit}.meta.json").read_text(encoding="utf-8"))["read_ids"])
    con = duckdb.connect()
    raw = con.execute(
        "select id, cast(st_fips as varchar), cast(predicted_st_fips as varchar), "
        "try_cast(meeting_date as date), coalesce(government_type, ''), coalesce(place_names, ''), "
        "coalesce(title, '') from read_parquet(?)", [str(meta_path)]).fetchall()
    points = place_points(cfg)
    rows, unplaced = [], 0
    for vid, code, pred, d, gov, place, title in raw:
        f = county_of(code, pred, points, geo.county_at)
        if not f:
            unplaced += 1
        rows.append({"id": vid, "county_fips": f, "year": d.year if d else None, "date": d.isoformat() if d else "",
                     "government_type": gov, "place": place, "title": title,
                     "has_transcript": vid in tx})
    county_years, siting, head = aggregate(rows, hits, int(cfg["min_meetings"]))
    o = cfg["outputs"]
    write_csv(ROOT / o["county_years"], county_years,
              ["county_fips", "year", "meetings", "transcribed", "solar", "wind", "storage", "siting"])
    write_csv(ROOT / o["meetings"], siting,
              ["meeting_id", "url", "county_fips", "place", "government_type", "meeting_date", "title",
               "solar", "wind", "storage", "snippet"])
    write_csv(ROOT / o["headwind_input"], head,
              ["county_fips", "year", "transcribed_to_date", "siting_to_date", "siting_meeting_share"])
    counties = {r["county_fips"] for r in county_years}
    print(f"merge: {len(raw)} meetings, {unplaced} unplaced, {len(counties)} counties, "
          f"{len(siting)} siting meetings")
    return 0


def _selftest() -> int:
    cfg = config()
    mt = Matcher(cfg)
    assert mt.scan("we discussed the budget and the parks") is None
    h = mt.scan("the board will vote on a moratorium on solar [0:06:27] farms until the ordinance is ready")
    assert h and h["solar"] == 1 and h["siting"] == 1 and "moratorium" in h["snippet"]
    assert mt.scan("the solar panels on the library roof and the ordinance on fences") is None, "rooftop panels"
    h = mt.scan("a solar farm for the park" + " x" * 400 + " the ordinance on fences")
    assert h and h["solar"] == 1 and h["siting"] == 0, "a restriction word far away is not siting"
    h = mt.scan("a wind turbine setback of 1,000 feet; battery storage too")
    assert h["wind"] == 1 and h["storage"] == 1 and h["siting"] >= 1
    assert mt.scan("the wind blew the tent away") is None, "plain wind is not a technology"
    # a tar in memory, the way the archives are laid out
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as t:
        for name, text in [("UCa__v1.txt.gz", "a solar farm moratorium tonight"), ("UCa__v2.txt.gz", NO_TRANSCRIPT),
                           ("UCb__v3.txt.gz", "budget only")]:
            data = gzip.compress(text.encode())
            ti = tarfile.TarInfo(name)
            ti.size = len(data)
            t.addfile(ti, io.BytesIO(data))
    buf.seek(0)
    rows, stats = scan_tar(buf, mt)
    assert stats == {"files": 3, "no_transcript": 1, "unreadable": 0, "read_ids": ["v1", "v3"]}, stats
    assert [r["id"] for r in rows] == ["v1"] and rows[0]["channel_id"] == "UCa"
    pts = {"2108902": (38.0, -84.5)}
    assert county_of("21017", "", pts, lambda a, b: "x") == "21017"
    assert county_of("4013", "", pts, lambda a, b: "x") == "04013"
    assert county_of("2108902", "", pts, lambda a, b: "21067") == "21067"
    assert county_of("2108902; 2100001", "2108902", pts, lambda a, b: "21067") == "21067"
    assert county_of("9999999", "", pts, lambda a, b: "21067") == ""
    meta = [{"id": f"m{i}", "county_fips": "21067", "year": 2015 + i // 15, "date": f"{2015 + i // 15}-01-01",
             "government_type": "PLANNING COMMISSION", "place": "Lexington", "title": "t", "has_transcript": True}
            for i in range(30)]
    hits = {"m3": {"solar": "2", "wind": "0", "storage": "0", "siting": "1", "snippet": "solar moratorium"},
            "m20": {"solar": "1", "wind": "0", "storage": "0", "siting": "0", "snippet": ""}}
    cy, siting, head = aggregate(meta, hits, 20)
    assert [(r["year"], r["meetings"], r["solar"], r["siting"]) for r in cy] == [(2015, 15, 1, 1), (2016, 15, 1, 0)]
    assert len(siting) == 1 and siting[0]["url"].endswith("m3")
    assert head[0]["siting_meeting_share"] == "" and head[1]["siting_meeting_share"] == "0.0333"
    print("localview_mentions selftest: ok")
    return 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] == "--selftest":
        return _selftest()
    cmd = argv[0]
    if cmd == "fetch" and len(argv) == 3:
        return fetch(argv[1], Path(argv[2]))
    if cmd == "validate" and len(argv) == 3:
        return validate(argv[1], Path(argv[2]))
    if cmd == "merge" and len(argv) == 2:
        return merge(Path(argv[1]))
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
