"""Local election measures from (L)SAGE, for the Renewable Headwind Model.

Source: data/reference/lsage_county_years.csv, written by the swarm job
lsage-county-coverage (config/swarm_jobs.json) through scripts/lsage_coverage.py,
which is shared with data-centers and pinned by config/swarm_format.lock. The
(L)SAGE release is pinned in config/lsage.json. License CC0 1.0; cite
"Source: Dasanaike, Noah. The Small-Area Global Elections (SAGE) Dataset.
Harvard Dataverse, doi:10.7910/DVN/YGJR1L."

Writes data/reference/headwind_inputs/lsage_local_elections.csv, one row per
county and general-election year the release holds: county_fips, year,
local_uncontested_share (the share of the county's local general-election
contests up to that year with one candidate on the ballot, write-ins aside)
and board_new_winner_share (the share of county governing-body contests up to
that year, a full term after the county's first such year in the file, won by
at least one person who had not won a seat on that body before). A share is
blank when fewer than three contests stand behind it. Every value counts only
elections held in or before its year, and the plug-in input reads it with a
one-year lag, so a request never reads its own year's or a later election.
The data center model reads the same two measures through 2022
(plg_local_uncontested_share and plg_board_new_winner_share in data-centers).

Guards before anything is written: at least 1,500 counties have an
uncontested share in some year, and at least 500 a new-winner share. A
failure writes nothing.

Usage: python scripts/build_headwind_lsage.py [--selftest]
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, read_csv, write_csv  # noqa: E402

SOURCE_PATH = ROOT / "data" / "reference" / "lsage_county_years.csv"
OUT_PATH = ROOT / "data" / "reference" / "headwind_inputs" / "lsage_local_elections.csv"
FIELDS = ["county_fips", "year", "local_uncontested_share", "board_new_winner_share"]
MIN_UNCONTESTED, MIN_NEW_WINNER = 1500, 500


def build(rows: list[dict]) -> list[dict]:
    """One row per county-year that holds at least one share."""
    out = []
    for r in rows:
        f, y = (r.get("fips") or "").strip(), (r.get("year") or "").strip()
        if len(f) != 5 or not f.isdigit() or not y.isdigit():
            continue
        u, n = r.get("local_uncontested_share") or "", r.get("gb_new_winner_share") or ""
        if u or n:
            out.append({"county_fips": f, "year": y, "local_uncontested_share": u,
                        "board_new_winner_share": n})
    return sorted(out, key=lambda r: (r["county_fips"], int(r["year"])))


def guard(out: list[dict], min_u: int = MIN_UNCONTESTED, min_n: int = MIN_NEW_WINNER) -> list[str]:
    bad = []
    u = {r["county_fips"] for r in out if r["local_uncontested_share"] != ""}
    n = {r["county_fips"] for r in out if r["board_new_winner_share"] != ""}
    if len(u) < min_u:
        bad.append(f"{len(u)} counties with an uncontested share, fewer than {min_u}")
    if len(n) < min_n:
        bad.append(f"{len(n)} counties with a new-winner share, fewer than {min_n}")
    return bad


def _selftest() -> int:
    rows = [{"fips": "21181", "year": "2018", "local_uncontested_share": "0.5", "gb_new_winner_share": ""},
            {"fips": "21181", "year": "2014", "local_uncontested_share": "", "gb_new_winner_share": ""},
            {"fips": "21181", "year": "2022", "local_uncontested_share": "0.6", "gb_new_winner_share": "0.25"},
            {"fips": "211", "year": "2022", "local_uncontested_share": "0.1", "gb_new_winner_share": ""}]
    out = build(rows)
    assert [r["year"] for r in out] == ["2018", "2022"], "a year with no share and a bad code are left out"
    assert out[1] == {"county_fips": "21181", "year": "2022", "local_uncontested_share": "0.6",
                      "board_new_winner_share": "0.25"}
    assert guard(out, 1, 1) == [] and len(guard(out, 2, 2)) == 2
    print("build_headwind_lsage selftest: ok")
    return 0


def main() -> int:
    if "--selftest" in sys.argv:
        return _selftest()
    out = build(read_csv(SOURCE_PATH))
    bad = guard(out)
    if bad:
        print("Guard failed, nothing written:\n  " + "\n  ".join(bad), file=sys.stderr)
        return 1
    write_csv(OUT_PATH, out, FIELDS)
    print(f"build_headwind_lsage: {len(out)} county-years, {len({r['county_fips'] for r in out})} counties "
          f"-> {OUT_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
