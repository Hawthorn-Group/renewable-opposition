#!/usr/bin/env python3
"""
lsage_coverage.py

What the (L)SAGE local election returns (configs/lsage.json) hold for each
U.S. county: the years with any contest, how many local contests (county,
municipal, township, school and special district), how many contests for the
county's own governing body, and how many local general-election contests had
one candidate on the ballot. It is the first job on the swarm harness
(scripts/swarm.py, job lsage-county-coverage): one unit per state, so a
state that fails or changes is redone alone.

It answers two questions before anything is built on (L)SAGE: which counties
it covers today (its first release is uneven: some states hold every county
and year, others a few counties or one year), and whether its contest history
is wide enough to become a county variable (contested seats, turnover). It
reads public returns only and names no client.

  fetch STATE OUTDIR    download the pinned release's state file, check its
                        README states the pinned release date, write
                        OUTDIR/<STATE>.csv and OUTDIR/<STATE>.meta.json
  validate STATE OUTDIR every county is a real county of one state, counts are
                        whole and consistent, vote sums agree with the file's
                        own totals; exit 2 (partial) when over 1% disagree
  merge OUTDIR          every state's rows into data/lsage_county_coverage.csv
  --selftest            offline

Exit codes follow the swarm harness: 0 done, 1 failed, 2 partial, 5 not
published. The last printed line is the note on the progress board.
Stdlib only; Python 3.11.
"""
from __future__ import annotations

import argparse
import collections
import csv
import glob
import hashlib
import io
import json
import os
import shutil
import re
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# The same file runs in data-centers (configs/) and renewable-opposition
# (config/), pinned byte for byte by each repository's lsage format lock. Where
# the county set and the outputs live is read from lsage.json, so nothing here
# names one repository.
CONFIG = os.path.join(ROOT, "configs" if os.path.isdir(os.path.join(ROOT, "configs")) else "config",
                      "lsage.json")
COUNTY_SET = {"path": "data/county_aggregate.csv", "fips": "fips", "state": "state", "name": "county_name"}
OUT = os.path.join(ROOT, "data", "lsage_county_coverage.csv")
COLUMNS = ("fips", "state", "first_year", "last_year", "years", "contests", "local_contests",
           "governing_body_contests", "governing_body_years", "local_general_contests",
           "local_general_one_candidate",
           "local_general_contests_pre2023", "local_general_one_candidate_pre2023",
           "local_uncontested_share_pre2023", "gb_general_contests_pre2023",
           "gb_new_winner_contests_pre2023", "gb_new_winner_eligible_pre2023",
           "gb_new_winner_share_pre2023", "release")
# The optional yearly table (lsage.json "years_output"): the same window
# measures through each general-election year the county holds, so a reader
# can take the value known before a given date and nothing later.
YEAR_COLUMNS = ("fips", "state", "year", "local_general_contests", "local_general_one_candidate",
                "local_uncontested_share", "gb_general_contests", "gb_new_winner_contests",
                "gb_new_winner_eligible", "gb_new_winner_share", "release")
# Model columns use elections before 2023 only, so they predate the data center
# opposition records they would be tested against. A share needs this many
# contests behind it, or it is left blank.
CUTOFF_YEAR = 2022
MIN_CONTESTS = 3
UA = "Mozilla/5.0 (compatible; HawthornResearch/1.0; public election returns)"
csv.field_size_limit(10 ** 8)


def config() -> dict:
    with open(CONFIG, encoding="utf-8") as fh:
        return json.load(fh)


def county_spec() -> dict:
    """Where the repository's county set is, and its column names."""
    return {**COUNTY_SET, **config().get("counties", {})}


def out_path(key: str = "output", default: str | None = OUT) -> str | None:
    rel = config().get(key)
    return os.path.join(ROOT, rel) if rel else default


def download(url: str, dest: str) -> str:
    """Stream to a file; returns its sha256."""
    h = hashlib.sha256()
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=600) as r, open(dest, "wb") as fh:
        while chunk := r.read(1 << 20):
            h.update(chunk)
            fh.write(chunk)
    return h.hexdigest()


def summarize(rows, cfg: dict, home: tuple[str, dict] | None = None) -> tuple[dict, dict]:
    """County rows and run counts from (L)SAGE rows (dicts).

    home is (state FIPS prefix, {county name: FIPS}) for the state the file
    covers. A row whose county code lies in another state but whose county
    name is one of the home state's is recoded to the home county and counted
    (the 2026-12-15 West Virginia file gives Marion, Wood and Harrison the
    codes of same-named counties in Kentucky, Ohio and Mississippi)."""
    local, gov = set(cfg["local_levels"]), set(cfg["governing_body_types"])
    years = collections.defaultdict(set)
    contests = collections.defaultdict(dict)  # fips -> contest key -> facts
    unit_votes = collections.defaultdict(lambda: [0, None])
    n = dropped = recoded = unmatched = 0
    for r in rows:
        n += 1
        fips = (r.get("NAME2_b") or "").strip()
        if not re.fullmatch(r"\d{5}", fips):
            dropped += 1
            continue
        if home and not fips.startswith(home[0]):
            fixed = home[1].get(name_key(r.get("NAME2") or ""))
            if not fixed:
                # Another state's code with no home county of that name (two
                # statewide rows in the West Virginia file): left out, counted.
                unmatched += 1
                continue
            fips = fixed
            recoded += 1
        key = (r.get("date") or r.get("year"), r.get("special_type") or r.get("office_raw"),
               r.get("round") or "")
        c = contests[fips].setdefault(key, {"level": r.get("office_level") or "",
                                            "type": r.get("office_type") or "",
                                            "kind": r.get("election_kind") or "",
                                            "year": r.get("year") or "", "cands": set()})
        cand = (r.get("candidate") or "").strip()
        if cand and str(r.get("writein")).lower() != "true" and c["level"] != "ballot_measure":
            c["cands"].add(cand.upper())
            try:
                v = int(float(r.get("votes") or 0))
            except ValueError:
                v = 0
            c.setdefault("votes", collections.Counter())[cand.upper()] += v
            if (r.get("seats") or "").isdigit():
                c["seats"] = max(int(r["seats"]), 1)
        years[fips].add(r.get("year") or "")
        # A unit's total is per vote type (election day, early, mail) where
        # the file splits them, so compare like with like.
        uk = (fips, key, r.get("NAME3_b") or r.get("NAME3") or "", r.get("vote_type") or "")
        try:
            unit_votes[uk][0] += int(float(r.get("votes") or 0))
            if r.get("total_votes"):
                unit_votes[uk][1] = int(float(r["total_votes"]))
        except ValueError:
            pass
    checked = sum(1 for v in unit_votes.values() if v[1] is not None)
    off = sum(1 for v in unit_votes.values() if v[1] is not None and v[0] > v[1])
    out = {}
    for fips, cs in contests.items():
        loc = [c for c in cs.values() if c["level"] in local]
        gb = [c for c in cs.values() if c["type"] in gov]
        lg = [c for c in loc if c["kind"] == "general"]
        ys = sorted(y for y in years[fips] if y)
        model = pre_window(cs.values(), local, gov)
        general_years = sorted({c["year"] for c in cs.values() if c["kind"] == "general" and c["year"].isdigit()})
        yearly = [{**window(cs.values(), local, gov, int(y)), "fips": fips, "year": y} for y in general_years]
        out[fips] = {**model, "fips": fips, "first_year": ys[0] if ys else "", "last_year": ys[-1] if ys else "",
                     "years": ";".join(ys), "contests": len(cs), "local_contests": len(loc),
                     "governing_body_contests": len(gb),
                     "governing_body_years": ";".join(sorted({c["year"] for c in gb if c["year"]})),
                     "local_general_contests": len(lg),
                     "local_general_one_candidate": sum(len(c["cands"]) == 1 for c in lg),
                     "_years": yearly}
    return out, {"rows": n, "dropped_no_county": dropped, "recoded_other_state": recoded,
                 "dropped_other_state": unmatched,
                 "units_checked": checked, "units_votes_over_total": off}


def winners(c: dict) -> set[str]:
    """The top `seats` names by votes (one seat when the file gives none)."""
    votes = c.get("votes") or {}
    return {person_key(n) for n, _ in votes.most_common(c.get("seats", 1))} if votes else set()


def person_key(name: str) -> str:
    """'JOHN A. SMITH JR.' and 'John Smith' both give 'JOHN SMITH'."""
    words = re.sub(r"[^A-Z ]", " ", name.upper()).split()
    return " ".join(w for w in words if len(w) > 1 and w not in ("JR", "SR", "II", "III", "IV"))


def pre_window(contests, local: set, gov: set) -> dict:
    """Model columns from general-election contests held up to CUTOFF_YEAR."""
    return {f"{k}_pre2023": v for k, v in window(contests, local, gov, CUTOFF_YEAR).items()}


def window(contests, local: set, gov: set, cutoff: int) -> dict:
    """Window measures from general-election contests held up to `cutoff`.

    Uncontested share: local general contests with one candidate (write-ins
    aside). New-winner share: governing-body general contests, in a year after
    the county's first governing-body year in the file, where at least one
    winner had not won a governing-body contest in an earlier year. It counts
    new faces, not incumbents beaten: the file has no incumbent flag."""
    pre = [c for c in contests if c["kind"] == "general" and c["year"].isdigit()
           and int(c["year"]) <= cutoff]
    loc = [c for c in pre if c["level"] in local]
    one = sum(len(c["cands"]) == 1 for c in loc)
    gb = sorted((c for c in pre if c["type"] in gov), key=lambda c: c["year"])
    seen, first_year, eligible, new = set(), gb[0]["year"] if gb else "", 0, 0
    for year in sorted({c["year"] for c in gb}):
        this = [c for c in gb if c["year"] == year]
        # A seat is checked only once a full four-year term has passed since
        # the county's first year in the file, so its last holder can be in it.
        if int(year) >= int(first_year) + 4:
            for c in this:
                w = winners(c)
                if w:
                    eligible += 1
                    new += bool(w - seen)
        for c in this:
            seen |= winners(c)
    share = lambda a, b: round(a / b, 4) if b >= MIN_CONTESTS else ""
    return {"local_general_contests": len(loc), "local_general_one_candidate": one,
            "local_uncontested_share": share(one, len(loc)),
            "gb_general_contests": len(gb), "gb_new_winner_contests": new,
            "gb_new_winner_eligible": eligible,
            "gb_new_winner_share": share(new, eligible)}


def name_key(name: str) -> str:
    """'Marion County, West Virginia' and 'Marion' both give 'marion'."""
    name = name.split(",")[0].strip().lower()
    return re.sub(r" (county|parish|borough|census area|municipality)$", "", name)


def home_counties(state: str) -> tuple[str, dict] | None:
    """(state FIPS prefix, {county name: FIPS}) from the platform's county set."""
    names, prefixes, spec = {}, set(), county_spec()
    with open(os.path.join(ROOT, spec["path"]), encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r.get(spec["state"]) == state:
                fips = r[spec["fips"]].zfill(5)
                prefixes.add(fips[:2])
                key = name_key(r.get(spec["name"]) or "")
                # Two counties with one name in a state (a city and a county
                # in Virginia) are left alone rather than guessed.
                names[key] = None if key in names else fips
    if len(prefixes) != 1:
        return None
    return prefixes.pop(), {k: v for k, v in names.items() if v}


def fetch(state: str, outdir: str) -> int:
    cfg = config()
    os.makedirs(outdir, exist_ok=True)
    url = cfg["base_url"] + cfg["file"].format(state=state)
    with tempfile.TemporaryDirectory() as tmp:
        zpath = os.path.join(tmp, "state.zip")
        try:
            sha = download(url, zpath)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(f"{state}: no file in this release")
                return 5
            print(f"{state}: download failed (HTTP {e.code})")
            return 1
        except (urllib.error.URLError, TimeoutError) as e:
            print(f"{state}: download failed ({e})")
            return 1
        z = zipfile.ZipFile(zpath)
        readme = next((n for n in z.namelist() if n.lower().endswith("readme.txt")), None)
        text = z.read(readme).decode("utf-8", "replace") if readme else ""
        m = re.search(r"Released (\d{4}-\d{2}-\d{2})", text)
        if not m or m.group(1) != cfg["release"]:
            print(f"{state}: file is release {m.group(1) if m else 'unknown'}, pinned "
                  f"{cfg['release']}; change lsage.json on purpose to move")
            return 1
        name = next(n for n in z.namelist() if n.lower().endswith(".csv"))
        with z.open(name) as fh:
            rows = csv.DictReader(io.TextIOWrapper(fh, encoding="utf-8-sig"))
            counties, counts = summarize(rows, cfg, home_counties(state))
    with open(os.path.join(outdir, f"{state}.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        for fips in sorted(counties):
            w.writerow({**counties[fips], "state": state, "release": cfg["release"]})
    if cfg.get("years_output"):
        with open(os.path.join(outdir, f"{state}.years.csv"), "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=YEAR_COLUMNS, lineterminator="\n")
            w.writeheader()
            for fips in sorted(counties):
                for y in counties[fips]["_years"]:
                    w.writerow({**y, "state": state, "release": cfg["release"]})
    meta = {"state": state, "release": cfg["release"], "url": url, "sha256": sha, **counts,
            "counties": len(counties)}
    with open(os.path.join(outdir, f"{state}.meta.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(meta, fh, indent=1)
    print(f"{state}: {counts['rows']:,} rows, {len(counties)} counties, "
          f"{sum(c['local_contests'] for c in counties.values()):,} local contests")
    return 0


def county_set() -> set[str]:
    spec = county_spec()
    with open(os.path.join(ROOT, spec["path"]), encoding="utf-8") as fh:
        return {r[spec["fips"]].zfill(5) for r in csv.DictReader(fh)}


# County codes the Census county set has retired: Connecticut's eight old
# counties (planning regions since 2022) and Bedford city, VA (joined Bedford
# County in 2013).
LEGACY = {f"090{n:02d}" for n in range(1, 16, 2)} | {"51515"}


def validate(state: str, outdir: str, counties: set[str] | None = None) -> int:
    path, mpath = os.path.join(outdir, f"{state}.csv"), os.path.join(outdir, f"{state}.meta.json")
    if not (os.path.exists(path) and os.path.exists(mpath)):
        print(f"{state}: no output to check")
        return 1
    counties = counties if counties is not None else county_set()
    with open(mpath, encoding="utf-8") as fh:
        meta = json.load(fh)
    with open(path, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh))
    if not rows:
        print(f"{state}: the file holds no county")
        return 5
    unknown = [r["fips"] for r in rows if r["fips"] not in counties]
    prefixes = collections.Counter(r["fips"][:2] for r in rows)
    # Retired codes (LEGACY) do not map one to one onto today's counties, so
    # the state comes back partial and keeps them as they are.
    legacy = [f for f in unknown if f in LEGACY]
    if unknown and len(legacy) == len(unknown) and len(prefixes) == 1:
        print(f"{state}: {len(rows)} counties, {len(legacy)} under retired county codes "
              f"({', '.join(sorted(legacy))})")
        return 2
    if unknown or len(prefixes) > 1:
        print(f"{state}: {len(unknown)} unknown county codes, {len(prefixes)} state prefixes")
        return 1
    for r in rows:
        ints = [int(r[k]) for k in ("contests", "local_contests", "governing_body_contests",
                                    "local_general_contests", "local_general_one_candidate")]
        if min(ints) < 0 or ints[1] > ints[0] or ints[2] > ints[0] or ints[4] > ints[3]:
            print(f"{state}: inconsistent counts for {r['fips']}")
            return 1
        if (int(r["gb_new_winner_contests_pre2023"]) > int(r["gb_new_winner_eligible_pre2023"])
                or any(r[k] not in ("", None) and not 0 <= float(r[k]) <= 1
                       for k in ("local_uncontested_share_pre2023", "gb_new_winner_share_pre2023"))):
            print(f"{state}: a model share is out of range for {r['fips']}")
            return 1
    ypath = os.path.join(outdir, f"{state}.years.csv")
    if os.path.exists(ypath):
        bad = check_years(rows, ypath)
        if bad:
            print(f"{state}: {bad}")
            return 1
    share = meta["units_votes_over_total"] / max(meta["units_checked"], 1)
    note = (f"{state}: {len(rows)} counties; {meta['units_votes_over_total']:,} of "
            f"{meta['units_checked']:,} unit tallies exceed their own total")
    if meta.get("recoded_other_state"):
        note += (f"; {meta['recoded_other_state']:,} rows carried another state's county code "
                 "and were recoded by county name")
    if meta.get("dropped_other_state"):
        note += f"; {meta['dropped_other_state']:,} rows with another state's code were left out"
    print(note)
    flagged = meta.get("recoded_other_state") or meta.get("dropped_other_state")
    return 2 if share > 0.01 or flagged else 0


def check_years(rows: list[dict], ypath: str) -> str:
    """The yearly table agrees with the county table: shares lie between 0 and
    1, counts never fall from one year to the next, and the last year up to
    CUTOFF_YEAR gives the county table's pre-2023 columns exactly."""
    with open(ypath, encoding="utf-8") as fh:
        years = list(csv.DictReader(fh))
    by = collections.defaultdict(list)
    for y in years:
        by[y["fips"]].append(y)
    keys = ("local_general_contests", "local_general_one_candidate", "local_uncontested_share",
            "gb_general_contests", "gb_new_winner_contests", "gb_new_winner_eligible", "gb_new_winner_share")
    for r in rows:
        ys = sorted(by.get(r["fips"], []), key=lambda y: int(y["year"]))
        for a, b in zip(ys, ys[1:]):
            if int(b["local_general_contests"]) < int(a["local_general_contests"]):
                return f"yearly counts fall for {r['fips']} in {b['year']}"
        for y in ys:
            if any(y[k] not in ("", None) and not 0 <= float(y[k]) <= 1
                   for k in ("local_uncontested_share", "gb_new_winner_share")):
                return f"a yearly share is out of range for {r['fips']} in {y['year']}"
        pre = [y for y in ys if int(y["year"]) <= CUTOFF_YEAR]
        want = {k: r[f"{k}_pre2023"] for k in keys}
        got = {k: pre[-1][k] for k in keys} if pre else None
        if got is None and int(r["local_general_contests_pre2023"] or 0) == 0 \
                and int(r["gb_general_contests_pre2023"] or 0) == 0:
            continue
        if got is None or any(str(got[k]) != str(want[k]) for k in keys):
            return f"the yearly table disagrees with the pre-2023 columns for {r['fips']}"
    return ""


def merge(outdir: str, dest: str | None = None, years_dest: str | None = None) -> int:
    dest = dest or out_path()
    rows = []
    for p in sorted(glob.glob(os.path.join(outdir, "*.csv"))):
        if p.endswith(".years.csv"):
            continue
        with open(p, encoding="utf-8") as fh:
            rows += list(csv.DictReader(fh))
    if not rows:
        print("no state output to merge")
        return 1
    rows.sort(key=lambda r: r["fips"])
    with open(dest, "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=COLUMNS, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} counties in {os.path.relpath(dest, ROOT)}")
    ypaths = sorted(glob.glob(os.path.join(outdir, "*.years.csv")))
    years_dest = years_dest or (out_path("years_output", None) if ypaths else None)
    if years_dest:
        years = []
        for p in ypaths:
            with open(p, encoding="utf-8") as fh:
                years += list(csv.DictReader(fh))
        years.sort(key=lambda r: (r["fips"], int(r["year"])))
        with open(years_dest, "w", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=YEAR_COLUMNS, lineterminator="\n")
            w.writeheader()
            w.writerows(years)
        print(f"{len(years)} county-years in {os.path.relpath(years_dest, ROOT)}")
    return 0


def selftest() -> int:
    cfg = {"local_levels": ["county", "municipal", "school"],
           "governing_body_types": ["county_commission"]}
    base = {"NAME2_b": "99001", "date": "2026-11-03", "year": "2026", "round": "",
            "election_kind": "general", "writein": "false", "NAME3_b": "P1"}
    rows = [
        {**base, "special_type": "Board D1", "office_level": "county", "office_type": "county_commission",
         "candidate": "A", "votes": "60", "total_votes": "100"},
        {**base, "special_type": "Board D1", "office_level": "county", "office_type": "county_commission",
         "candidate": "B", "votes": "40", "total_votes": "100"},
        {**base, "special_type": "Board D2", "office_level": "county", "office_type": "county_commission",
         "candidate": "C", "votes": "90", "total_votes": "90"},
        {**base, "special_type": "Board D2", "office_level": "county", "office_type": "county_commission",
         "candidate": "Write-in", "writein": "true", "votes": "3", "total_votes": "90"},
        {**base, "special_type": "Governor", "office_level": "state", "office_type": "governor",
         "candidate": "G", "votes": "10", "total_votes": "10"},
        {**base, "NAME2_b": "", "special_type": "x", "office_level": "county", "candidate": "Z"},
    ]
    out, counts = summarize(rows, cfg)
    c = out["99001"]
    checks = [
        ("contests are counted once each", c["contests"] == 3 and c["local_contests"] == 2),
        ("governing body contests are found", c["governing_body_contests"] == 2),
        ("a race with one name (write-ins aside) counts as one candidate",
         c["local_general_one_candidate"] == 1),
        ("rows with no county are dropped and counted", counts["dropped_no_county"] == 1),
        ("unit tallies over their own total are counted", counts["units_votes_over_total"] == 1),
    ]
    wrong = {**base, "NAME2_b": "21155", "NAME2": "Marion", "special_type": "Board D1",
             "office_level": "county", "office_type": "county_commission", "candidate": "A",
             "votes": "1", "total_votes": "1"}
    other = {**wrong, "NAME2_b": "39173", "NAME2": "Wood"}
    out2, counts2 = summarize([wrong, other], cfg, ("99", {"marion": "99003"}))
    checks.append(("another state's code is recoded by county name",
                   "99003" in out2 and counts2["recoded_other_state"] == 1))
    checks.append(("another state's code with no home name is left out and counted",
                   "39173" not in out2 and counts2["dropped_other_state"] == 1))
    old = {**base, "date": "2018-11-06", "year": "2018", "special_type": "Board D1",
           "office_level": "county", "office_type": "county_commission", "total_votes": "100"}
    hist = [{**old, "candidate": "A", "votes": "70"}, {**old, "candidate": "Q", "votes": "30"},
            {**old, "date": "2020-11-03", "year": "2020", "special_type": "Board D2", "candidate": "A", "votes": "5"},
            {**old, "date": "2020-11-03", "year": "2020", "special_type": "Board D3", "candidate": "N", "votes": "5"},
            {**old, "date": "2022-11-08", "year": "2022", "special_type": "Board D1", "candidate": "N", "votes": "9"},
            {**old, "date": "2024-11-05", "year": "2024", "special_type": "Board D1", "candidate": "Z", "votes": "9"}]
    m, _ = summarize(hist, cfg)
    m = m["99001"]
    checks.append(("new-winner share waits a full term and stops at 2022",
                   m["gb_new_winner_eligible_pre2023"] == 1 and m["gb_new_winner_contests_pre2023"] == 0
                   and m["gb_new_winner_share_pre2023"] == ""))
    ys = {y["year"]: y for y in summarize(hist, cfg)[0]["99001"]["_years"]}
    checks.append(("the yearly table holds every general-election year",
                   sorted(ys) == ["2018", "2020", "2022", "2024"]))
    checks.append(("the yearly row for 2022 gives the pre-2023 columns",
                   all(ys["2022"][k] == m[f"{k}_pre2023"] for k in ("local_general_contests",
                       "local_uncontested_share", "gb_new_winner_eligible", "gb_new_winner_share"))))
    checks.append(("a yearly row reads no later election",
                   ys["2018"]["local_general_contests"] == 1 and ys["2024"]["local_general_contests"] == 5))
    checks.append(("names match across spellings", person_key("JOHN A. SMITH JR.") == person_key("John Smith")))
    checks.append(("a share with too few contests is blank", m["local_uncontested_share_pre2023"] == 0.75
                   and summarize(hist[:2], cfg)[0]["99001"]["local_uncontested_share_pre2023"] == ""))
    checks.append(("county names drop the word County and the state",
                   name_key("Marion County, West Virginia") == "marion"))
    with tempfile.TemporaryDirectory() as tmp:
        with open(os.path.join(tmp, "XX.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLUMNS, lineterminator="\n", extrasaction="ignore")
            w.writeheader()
            w.writerow({**c, "state": "XX", "release": "2026-12-15"})
        with open(os.path.join(tmp, "XX.meta.json"), "w") as fh:
            json.dump({**counts, "units_checked": 100, "units_votes_over_total": 0}, fh)
        checks.append(("a clean state validates", validate("XX", tmp, {"99001"}) == 0))
        checks.append(("an unknown county fails", validate("XX", tmp, {"99002"}) == 1))
        with open(os.path.join(tmp, "XX.meta.json"), "w") as fh:
            json.dump({**counts, "units_checked": 100, "units_votes_over_total": 5}, fh)
        checks.append(("over 1% bad tallies is partial", validate("XX", tmp, {"99001"}) == 2))
        for name in ("CT.csv", "CT.meta.json"):
            shutil.copy(os.path.join(tmp, name.replace("CT", "XX")), os.path.join(tmp, name))
        with open(os.path.join(tmp, "CT.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLUMNS, lineterminator="\n", extrasaction="ignore")
            w.writeheader()
            w.writerow({**c, "fips": "09001", "state": "CT", "release": "2026-12-15"})
        checks.append(("old Connecticut county codes are partial", validate("CT", tmp, {"09110"}) == 2))
        os.remove(os.path.join(tmp, "CT.csv")); os.remove(os.path.join(tmp, "CT.meta.json"))
        hrow = {**m, "state": "YY", "release": "2026-12-15"}
        with open(os.path.join(tmp, "YY.csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=COLUMNS, lineterminator="\n", extrasaction="ignore")
            w.writeheader()
            w.writerow(hrow)
        shutil.copy(os.path.join(tmp, "XX.meta.json"), os.path.join(tmp, "YY.meta.json"))
        with open(os.path.join(tmp, "YY.meta.json"), "w") as fh:
            json.dump({**counts, "units_checked": 100, "units_votes_over_total": 0}, fh)

        def write_years(yrows):
            with open(os.path.join(tmp, "YY.years.csv"), "w", newline="") as fh:
                w = csv.DictWriter(fh, fieldnames=YEAR_COLUMNS, lineterminator="\n")
                w.writeheader()
                for y in yrows:
                    w.writerow({**y, "state": "YY", "release": "2026-12-15"})
        write_years(ys.values())
        checks.append(("a yearly table that agrees validates", validate("YY", tmp, {"99001"}) == 0))
        write_years([{**y, "local_uncontested_share": 0.5} if y["year"] == "2022" else y for y in ys.values()])
        checks.append(("a yearly table that disagrees fails", validate("YY", tmp, {"99001"}) == 1))
        write_years(ys.values())
        dest, ydest = os.path.join(tmp, "merged.out"), os.path.join(tmp, "years.out")
        checks.append(("merge writes every county and every county-year", merge(tmp, dest, ydest) == 0
                       and len(list(csv.DictReader(open(dest)))) == 2
                       and len(list(csv.DictReader(open(ydest)))) == 4))
    bad = 0
    for name, ok in checks:
        print(("PASS " if ok else "FAIL ") + name)
        bad += not ok
    return 1 if bad else 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="(L)SAGE county coverage, one state at a time.")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("cmd", nargs="?", choices=["fetch", "validate", "merge"])
    ap.add_argument("args", nargs="*")
    a = ap.parse_args(argv)
    if a.selftest:
        return selftest()
    if a.cmd == "fetch" and len(a.args) == 2:
        return fetch(*a.args)
    if a.cmd == "validate" and len(a.args) == 2:
        return validate(*a.args)
    if a.cmd == "merge" and len(a.args) == 1:
        return merge(a.args[0])
    ap.print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
