"""Wind projects coded for opposition from the news (Stokes et al., PNAS 2023).

Source: the replication data for Stokes, Franzblau, Lovering and Miljanich,
"Prevalence and predictors of wind energy opposition in North America",
PNAS 120 (2023), e2302313120, doi:10.1073/pnas.2302313120. Harvard Dataverse,
doi:10.7910/DVN/LE2V0R, version 1, file wind_data_usa.csv: 1,184 U.S. wind
projects that came online (or were cancelled) from 2000 to 2016, each coded
from about 35,000 news articles for opposition (protests, letters to the
editor, court cases, legislation or permitting). License CC0 1.0; cite the
article.

The authors coded every project the same way from the news, so the file
counts opposition where this repository's own record has not looked. It is
read two ways:

  data/reference/stokes_wind_projects.csv
      one row per project: state, name, county (from its census tract), year,
      status, whether opposition was found and its forms. The file's tract
      demographic columns (including race and ethnicity shares) are not
      carried: a client score never ranks counties by race.
  data/reference/headwind_inputs/stokes_wind_opposition.csv
      per county, the number of wind projects and of opposed wind projects
      through each year (by the project's year in the file), with a 1999 row
      of zeros for every county, so a county with no project reads 0 and not
      missing. A proposed Headwind input (stokes_wind_opposed), trialled by
      the weekly promotion rule; it stops at 2016, so later requests read the
      2016 count.

Guard: at least 1,100 projects placed in a county and at least 150 coded as
opposed, or nothing is written.

Usage: python scripts/build_headwind_stokes.py [--selftest] [--file wind_data_usa.csv]
"""
from __future__ import annotations

import csv
import io
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, read_csv, write_csv  # noqa: E402

URL = "https://dataverse.harvard.edu/api/access/datafile/7339850?format=original"
COUNTIES = ROOT / "data" / "reference" / "county_covariates.csv"
PROJECTS_OUT = ROOT / "data" / "reference" / "stokes_wind_projects.csv"
INPUT_OUT = ROOT / "data" / "reference" / "headwind_inputs" / "stokes_wind_opposition.csv"
PROJECT_FIELDS = ["state", "plant_name", "county_fips", "year", "status", "is_anti_wind", "letters_use",
                  "courts_use", "legislation_use", "protesters_mean", "total_mw", "source"]
INPUT_FIELDS = ["county_fips", "year", "wind_projects", "wind_opposed"]
MIN_PLACED, MIN_OPPOSED = 1100, 150


def projects(raw: list[dict]) -> list[dict]:
    out = []
    for r in raw:
        tract = (r.get("cen_tract_id") or "").strip().split(".")[0]
        y = (r.get("year") or "").strip()
        if not tract.isdigit() or len(tract) not in (10, 11) or not y.isdigit():
            continue
        row = {k: ("" if (r.get(k) or "").strip() == "NA" else (r.get(k) or "").strip()) for k in PROJECT_FIELDS
               if k != "county_fips"}
        row["county_fips"] = tract.zfill(11)[:5]
        out.append(row)
    return sorted(out, key=lambda r: (r["county_fips"], r["year"], r["plant_name"]))


def county_years(rows: list[dict], counties: list[str]) -> list[dict]:
    by: dict[str, dict[int, list[int]]] = {}
    for r in rows:
        d = by.setdefault(r["county_fips"], {}).setdefault(int(r["year"]), [0, 0])
        d[0] += 1
        d[1] += int(r["is_anti_wind"] == "1")
    out = [{"county_fips": c, "year": 1999, "wind_projects": 0, "wind_opposed": 0} for c in counties]
    for c, years in by.items():
        n = o = 0
        for y in sorted(years):
            n, o = n + years[y][0], o + years[y][1]
            out.append({"county_fips": c, "year": y, "wind_projects": n, "wind_opposed": o})
    return sorted(out, key=lambda r: (r["county_fips"], r["year"]))


def guard(rows: list[dict]) -> list[str]:
    bad = []
    if len(rows) < MIN_PLACED:
        bad.append(f"{len(rows)} projects placed, fewer than {MIN_PLACED}")
    opp = sum(r["is_anti_wind"] == "1" for r in rows)
    if opp < MIN_OPPOSED:
        bad.append(f"{opp} opposed projects, fewer than {MIN_OPPOSED}")
    return bad


def _selftest() -> int:
    raw = [{"state": "OH", "plant_name": "a", "cen_tract_id": "39065000400", "year": "2011", "status": "Operating",
            "is_anti_wind": "1", "white_perc": "0.9", "letters_use": "1", "courts_use": "0", "legislation_use": "NA"},
           {"state": "AL", "plant_name": "b", "cen_tract_id": "1001020100", "year": "2009", "is_anti_wind": "0"},
           {"state": "OH", "plant_name": "c", "cen_tract_id": "39065000500", "year": "2013", "is_anti_wind": "0"},
           {"state": "OH", "plant_name": "d", "cen_tract_id": "NA", "year": "2013", "is_anti_wind": "1"}]
    p = projects(raw)
    assert [r["county_fips"] for r in p] == ["01001", "39065", "39065"], "tract to county, leading zero kept"
    assert "white_perc" not in p[1] and p[1]["legislation_use"] == "", "race columns dropped, NA blank"
    cy = county_years(p, ["01001", "39065", "48001"])
    oh = [(r["year"], r["wind_projects"], r["wind_opposed"]) for r in cy if r["county_fips"] == "39065"]
    assert oh == [(1999, 0, 0), (2011, 1, 1), (2013, 2, 1)], oh
    assert [r["year"] for r in cy if r["county_fips"] == "48001"] == [1999]
    assert guard(p) and not guard(p * 600)
    print("build_headwind_stokes selftest: ok")
    return 0


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return _selftest()
    if "--file" in argv:
        text = Path(argv[argv.index("--file") + 1]).read_text(encoding="utf-8")
    else:
        req = urllib.request.Request(URL, headers={"User-Agent": "renewable-opposition"})
        with urllib.request.urlopen(req, timeout=120) as r:
            text = r.read().decode("utf-8")
    rows = projects(list(csv.DictReader(io.StringIO(text))))
    bad = guard(rows)
    if bad:
        print("Guard failed, nothing written:\n  " + "\n  ".join(bad), file=sys.stderr)
        return 1
    counties = sorted({c["county_fips"].zfill(5) for c in read_csv(COUNTIES)})
    write_csv(PROJECTS_OUT, rows, PROJECT_FIELDS)
    write_csv(INPUT_OUT, county_years(rows, counties), INPUT_FIELDS)
    print(f"build_headwind_stokes: {len(rows)} projects, {sum(r['is_anti_wind'] == '1' for r in rows)} opposed, "
          f"{len({r['county_fips'] for r in rows})} counties")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
