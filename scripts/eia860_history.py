#!/usr/bin/env python3
"""When each planned solar, wind or storage plant appeared in Form EIA-860,
and what became of it.

Source: the Form EIA-860 annual archives (U.S. Energy Information
Administration, public domain), pinned in config/eia860.json. Each year's
generator workbook lists every generator that is operable, proposed, retired
or canceled at the end of that year. Read in order, the years show when a
planned plant was first reported, how its status moved (planned, approvals
pending, approved, under construction), and the year it began operating, was
canceled, or dropped out of the report without either.

The swarm job eia860-history (config/swarm_jobs.json) runs one unit per
report year.

  fetch YEAR OUTDIR     download that year's archive and write
                        OUTDIR/<YEAR>.csv: one row per solar, wind or battery
                        storage generator on the Operable, Proposed or Retired
                        and Canceled sheets, with the plant's coordinates
                        where the plant workbook gives them (from 2013)
  validate YEAR OUTDIR  every sheet was found, codes are whole, statuses known
  merge OUTDIR          read every year in order and write the two outputs
                        named in config/eia860.json:
                          plants          one row per plant that was ever
                                          proposed: technology, county, the
                                          first and last year it was reported
                                          as proposed, its status path, its
                                          outcome and the year of the outcome
                          headwind_input  per county and year, the plants
                                          proposed to date and the plants
                                          canceled or dropped to date; a
                                          proposed Headwind input, trialled
                                          by the weekly promotion rule
  --selftest            offline

Outcomes (a plant's generators of these technologies taken together):
  operating       at least one generator later reported operable
  canceled        reported canceled (status CN, or IP in the earlier years:
                  canceled, indefinitely postponed or no longer planned) and
                  never operable
  dropped         left the report while still proposed, neither operable nor
                  canceled; the outcome year is the first report year it is
                  missing from. A drop is not a confirmed cancellation: the
                  owner may have stopped reporting, or the plant may have
                  been renumbered.
  still_proposed  proposed in the last year read

A plant is placed in its county by its coordinates (geo.county_at), or by the
county and state the workbook names when it has none. Exit codes follow the
swarm harness: 0 done, 1 failed, 2 partial. Run it in a session or on
Price's Mac, never in GitHub Actions.
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, STATE_NAMES, write_csv  # noqa: E402

CONFIG = ROOT / "config" / "eia860.json"
LOOKUP = ROOT / "data" / "county_fips_lookup.json"
ROW_FIELDS = ["report_year", "sheet", "plant_code", "generator_id", "plant_name", "state", "county",
              "technology", "status", "capacity_mw", "planned_year", "operating_year", "retirement_year",
              "latitude", "longitude"]
PLANT_FIELDS = ["plant_code", "plant_name", "state", "county", "county_fips", "technologies", "capacity_mw",
                "first_proposed", "last_proposed", "status_path", "outcome", "outcome_year", "generators"]
INPUT_FIELDS = ["county_fips", "year", "proposed_to_date", "canceled_or_dropped_to_date"]
ALIASES = {"capacity_mw": ("nameplate_capacity_mw", "nameplate"),
           "planned_year": ("current_year", "effective_year"),
           "retirement_year": ("retirement_year",), "operating_year": ("operating_year",)}
SHEETS = (("operable", "operable"), ("proposed", "proposed"), ("retired", "retired_canceled"))


def config() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def norm(h) -> str:
    return re.sub(r"[^a-z0-9]+", "_", str(h or "").strip().lower()).strip("_")


def _num(v) -> str:
    s = str(v if v is not None else "").strip()
    try:
        x = float(s)
    except ValueError:
        return ""
    return str(int(x)) if x == int(x) else f"{x:g}"


def read_sheet(rows, sheet: str, year: int, sources: dict) -> list[dict]:
    """rows: an iterator of row tuples. Finds the header row, keeps the
    configured energy sources."""
    rows = iter(rows)
    head = None
    for _ in range(6):
        r = next(rows, None)
        if r is None:
            break
        h = [norm(x) for x in r]
        if "plant_code" in h and "generator_id" in h:
            head = h
            break
    if head is None:
        raise ValueError(f"{year} {sheet}: no header row")
    ix = {k: i for i, k in enumerate(head) if k}

    def get(r, *names):
        for n in names:
            if n in ix and ix[n] < len(r):
                v = r[ix[n]]
                return "" if v is None else str(v).strip()
        return ""

    out = []
    for r in rows:
        tech = sources.get(get(r, "energy_source_1").upper())
        if not tech:
            continue
        code = _num(get(r, "plant_code"))
        if not code:
            continue
        out.append({"report_year": year, "sheet": sheet, "plant_code": code,
                    "generator_id": get(r, "generator_id"), "plant_name": get(r, "plant_name"),
                    "state": get(r, "state").upper(), "county": get(r, "county"), "technology": tech,
                    "status": get(r, "status").upper(), "capacity_mw": _num(get(r, *ALIASES["capacity_mw"])),
                    "planned_year": _num(get(r, *ALIASES["planned_year"])),
                    "operating_year": _num(get(r, "operating_year")),
                    "retirement_year": _num(get(r, "retirement_year")), "latitude": "", "longitude": ""})
    return out


def read_year(data: bytes, year: int, cfg: dict) -> tuple[list[dict], list[str]]:
    import openpyxl

    z = zipfile.ZipFile(io.BytesIO(data))
    names = [n for n in z.namelist() if n.lower().endswith(".xlsx")]
    gen = next((n for n in names if "generator" in n.lower().rsplit("/", 1)[-1]), None)
    plant = next((n for n in names if "plant" in n.lower().rsplit("/", 1)[-1]), None)
    if not gen:
        raise ValueError(f"{year}: no generator workbook in {names}")
    wb = openpyxl.load_workbook(io.BytesIO(z.read(gen)), read_only=True)
    rows, seen = [], []
    for ws in wb.worksheets:
        t = ws.title.lower()
        kind = next((k for key, k in SHEETS if key in t), None)
        if kind:
            seen.append(kind)
            rows += read_sheet(ws.iter_rows(values_only=True), kind, year, cfg["energy_sources"])
    if plant:
        pw = openpyxl.load_workbook(io.BytesIO(z.read(plant)), read_only=True).worksheets[0]
        it = pw.iter_rows(values_only=True)
        head = None
        for _ in range(6):
            h = [norm(x) for x in next(it, ())]
            if "plant_code" in h:
                head = h
                break
        if head and "latitude" in head:
            ic, ila, ilo = head.index("plant_code"), head.index("latitude"), head.index("longitude")
            pts = {}
            for r in it:
                c = _num(r[ic] if ic < len(r) else "")
                if c:
                    pts[c] = (_num(r[ila]), _num(r[ilo]))
            for row in rows:
                row["latitude"], row["longitude"] = pts.get(row["plant_code"], ("", ""))
    return rows, seen


def fetch(unit: str, outdir: Path) -> int:
    cfg = config()
    year = int(unit)
    if year not in cfg["years"]:
        print(f"{unit} is not a configured year")
        return 1
    req = urllib.request.Request(cfg["url"].format(year=year), headers={"User-Agent": "renewable-opposition"})
    with urllib.request.urlopen(req, timeout=300) as r:
        data = r.read()
    rows, seen = read_year(data, year, cfg)
    outdir.mkdir(parents=True, exist_ok=True)
    write_csv(outdir / f"{year}.csv", rows, ROW_FIELDS)
    (outdir / f"{year}.meta.json").write_text(json.dumps({"year": year, "bytes": len(data), "sheets": seen,
                                                          "rows": len(rows)}) + "\n", encoding="utf-8")
    by = {k: sum(1 for x in rows if x["sheet"] == k) for k in ("operable", "proposed", "retired_canceled")}
    print(f"{year}: {len(rows)} generators ({by['operable']} operable, {by['proposed']} proposed, "
          f"{by['retired_canceled']} retired or canceled)")
    return 0


def validate(unit: str, outdir: Path) -> int:
    cfg = config()
    meta = json.loads((outdir / f"{unit}.meta.json").read_text(encoding="utf-8"))
    with open(outdir / f"{unit}.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    bad = []
    if sorted(set(meta["sheets"])) != ["operable", "proposed", "retired_canceled"]:
        bad.append(f"sheets found: {meta['sheets']}")
    if len(rows) != meta["rows"] or len(rows) < 500:
        bad.append(f"{len(rows)} rows")
    known = set(cfg["proposed_statuses"])
    odd = {r["status"] for r in rows if r["sheet"] == "proposed"} - known
    if odd:
        bad.append(f"unknown proposed statuses {sorted(odd)}")
    if any(not r["plant_code"].isdigit() for r in rows):
        bad.append("a plant code is not a whole number")
    print(f"{unit}: " + ("; ".join(bad) if bad else f"ok, {len(rows)} rows"))
    return 1 if bad else 0


# ---------------------------------------------------------------- merge

def history(rows: list[dict], last_year: int, canceled: tuple = ("CN", "IP")) -> list[dict]:
    """One row per plant that was ever proposed."""
    by: dict[str, list[dict]] = {}
    for r in rows:
        by.setdefault(r["plant_code"], []).append(r)
    out = []
    for code, rs in by.items():
        prop = [r for r in rs if r["sheet"] == "proposed"]
        if not prop:
            continue
        years = sorted({int(r["report_year"]) for r in prop})
        first, lastp = years[0], years[-1]
        op = sorted(int(r["report_year"]) for r in rs if r["sheet"] == "operable" and int(r["report_year"]) >= first)
        cn = sorted(int(r["report_year"]) for r in rs if r["sheet"] == "retired_canceled" and r["status"] in canceled)
        path, prev = [], None
        for y in years:
            st = "/".join(sorted({r["status"] for r in prop if int(r["report_year"]) == y}))
            if st != prev:
                path.append(f"{y}:{st}")
                prev = st
        if op:
            outcome, oy = "operating", op[0]
        elif cn:
            outcome, oy = "canceled", cn[0]
        elif lastp == last_year:
            outcome, oy = "still_proposed", ""
        else:
            outcome, oy = "dropped", lastp + 1
        latest = max(rs, key=lambda r: int(r["report_year"]))
        cap = sum(float(r["capacity_mw"] or 0) for r in prop if int(r["report_year"]) == lastp)
        located = [r for r in sorted(rs, key=lambda r: -int(r["report_year"])) if r["latitude"] and r["longitude"]]
        out.append({"plant_code": code, "plant_name": latest["plant_name"], "state": latest["state"],
                    "county": latest["county"], "technologies": "/".join(sorted({r["technology"] for r in prop})),
                    "capacity_mw": f"{cap:g}", "first_proposed": first, "last_proposed": lastp,
                    "status_path": ";".join(path), "outcome": outcome, "outcome_year": oy,
                    "generators": len({r["generator_id"] for r in prop}),
                    "_lat": located[0]["latitude"] if located else "",
                    "_lon": located[0]["longitude"] if located else ""})
    return sorted(out, key=lambda r: int(r["plant_code"]))


def place(plants: list[dict], county_at, lookup: dict) -> int:
    missed = 0
    for p in plants:
        f = ""
        try:
            if p["_lat"] and p["_lon"]:
                f = county_at(float(p["_lat"]), float(p["_lon"])) or ""
        except ValueError:
            f = ""
        if not f:
            st = STATE_NAMES.get(p["state"], "").lower()
            c = p["county"].lower().strip()
            f = lookup.get(f"{c}|{st}") or lookup.get(f"{c} county|{st}") or ""
        p["county_fips"] = f
        missed += not f
    return missed


def county_years(plants: list[dict], counties: list[str], last_year: int) -> list[dict]:
    ev: dict[str, dict[int, list[int]]] = {}
    for p in plants:
        f = p["county_fips"]
        if not f:
            continue
        ev.setdefault(f, {}).setdefault(int(p["first_proposed"]), [0, 0])[0] += 1
        if p["outcome"] in ("canceled", "dropped") and int(p["outcome_year"]) <= last_year:
            ev[f].setdefault(int(p["outcome_year"]), [0, 0])[1] += 1
    first = min((y for d in ev.values() for y in d), default=2011)
    out = [{"county_fips": c, "year": first - 1, "proposed_to_date": 0, "canceled_or_dropped_to_date": 0}
           for c in counties]
    for c, d in ev.items():
        n = x = 0
        for y in sorted(d):
            n, x = n + d[y][0], x + d[y][1]
            out.append({"county_fips": c, "year": y, "proposed_to_date": n, "canceled_or_dropped_to_date": x})
    return sorted(out, key=lambda r: (r["county_fips"], r["year"]))


def merge(outdir: Path) -> int:
    import geo

    cfg = config()
    rows = []
    for y in cfg["years"]:
        with open(outdir / f"{y}.csv", newline="", encoding="utf-8") as f:
            rows += list(csv.DictReader(f))
    last = max(cfg["years"])
    plants = history(rows, last, tuple(cfg["canceled_statuses"]))
    lookup = {k: v for k, v in json.loads(LOOKUP.read_text(encoding="utf-8")).items() if k != "_comment"}
    missed = place(plants, geo.county_at, lookup)
    counties = sorted(geo.all_counties())
    o = cfg["outputs"]
    write_csv(ROOT / o["plants"], [{k: p[k] for k in PLANT_FIELDS} for p in plants], PLANT_FIELDS)
    write_csv(ROOT / o["headwind_input"], county_years(plants, counties, last), INPUT_FIELDS)
    tally = {k: sum(p["outcome"] == k for p in plants) for k in ("operating", "canceled", "dropped", "still_proposed")}
    print(f"merge: {len(plants)} plants ever proposed, {missed} unplaced; " +
          ", ".join(f"{v} {k}" for k, v in tally.items()))
    return 0


def _selftest() -> int:
    src = {"SUN": "solar", "WND": "wind", "MWH": "battery_storage"}
    sheet = [("note",), ("Plant Code", "Generator ID", "Plant Name", "State", "County", "Status",
                         "Nameplate Capacity (MW)", "Current Year", "Energy Source 1"),
             (101, "PV1", "Sun A", "KY", "Nicholas", "P", 80.0, 2015, "SUN"),
             (102, "G1", "Gas B", "KY", "Bath", "P", 50, 2015, "NG"),
             (103.0, "W1", "Wind C", "OH", "Logan", "L", 100, 2016, "WND")]
    rs = read_sheet(sheet, "proposed", 2013, src)
    assert [r["plant_code"] for r in rs] == ["101", "103"] and rs[0]["capacity_mw"] == "80"
    old = [("PLANT_CODE", "GENERATOR_ID", "STATE", "COUNTY", "STATUS", "NAMEPLATE", "ENERGY_SOURCE_1"),
           (5, "B1", "TX", "Kern", "OP", 10, "MWH")]
    assert read_sheet(old, "operable", 2011, src)[0]["technology"] == "battery_storage"

    def row(y, sheet, code, st="P", lat=""):
        return {"report_year": str(y), "sheet": sheet, "plant_code": code, "generator_id": "1",
                "plant_name": code, "state": "KY", "county": "Nicholas", "technology": "solar", "status": st,
                "capacity_mw": "10", "planned_year": "", "operating_year": "", "retirement_year": "",
                "latitude": lat, "longitude": "-84" if lat else ""}
    rows = [row(2013, "proposed", "1"), row(2014, "proposed", "1", "U"), row(2015, "operable", "1", "OP"),
            row(2013, "proposed", "2"), row(2014, "retired_canceled", "2", "IP"),
            row(2013, "proposed", "3"), row(2014, "proposed", "3"),
            row(2016, "proposed", "4", lat="38.3"), row(2015, "operable", "5", "OP")]
    h = {p["plant_code"]: p for p in history(rows, 2016)}
    assert set(h) == {"1", "2", "3", "4"}, "a plant never proposed is left out"
    assert (h["1"]["outcome"], h["1"]["outcome_year"], h["1"]["status_path"]) == ("operating", 2015, "2013:P;2014:U")
    assert (h["2"]["outcome"], h["2"]["outcome_year"]) == ("canceled", 2014)
    assert (h["3"]["outcome"], h["3"]["outcome_year"]) == ("dropped", 2015)
    assert h["4"]["outcome"] == "still_proposed"
    plants = list(h.values())
    missed = place(plants, lambda a, b: "21181", {"nicholas|kentucky": "21181"})
    assert missed == 0 and all(p["county_fips"] == "21181" for p in plants)
    cy = county_years(plants, ["21181", "21001"], 2016)
    k = [(r["year"], r["proposed_to_date"], r["canceled_or_dropped_to_date"]) for r in cy if r["county_fips"] == "21181"]
    assert k == [(2012, 0, 0), (2013, 3, 0), (2014, 3, 1), (2015, 3, 2), (2016, 4, 2)], k
    assert [r["year"] for r in cy if r["county_fips"] == "21001"] == [2012]
    print("eia860_history selftest: ok")
    return 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] == "--selftest":
        return _selftest()
    if argv[0] == "fetch" and len(argv) == 3:
        return fetch(argv[1], Path(argv[2]))
    if argv[0] == "validate" and len(argv) == 3:
        return validate(argv[1], Path(argv[2]))
    if argv[0] == "merge" and len(argv) == 2:
        return merge(Path(argv[1]))
    print(__doc__)
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
