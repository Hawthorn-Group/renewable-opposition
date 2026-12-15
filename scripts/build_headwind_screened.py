"""The wide screen's shortlist as a Headwind plug-in input file.

scripts/headwind_screen.py screens a table of outside county variables (the
first is the data-centers county feature table) and puts a shortlist through
the full promotion rule. A shortlisted variable that has not passed yet stays
worth re-testing as the record grows, so this script copies just the
shortlisted columns of the table into this repository, where the weekly
promotion rule trials them as plug-in inputs (config/headwind_inputs.json, one
entry per column, file screened_county.csv). Nothing enters the fit until a
registration amendment names it.

Only the shortlisted columns are copied, each from a public source (the
config entry names it). The values are static (measured once), so each
counts as a static plug-in input.

Writes data/reference/headwind_inputs/screened_county.csv: county_fips and
one column per shortlisted variable, for every county in the table.

Guards before anything is written: at least 3,000 counties, and every
shortlisted column present in the table. A failure writes nothing.

Usage: python scripts/build_headwind_screened.py [--file PATH] [--selftest]
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, write_csv  # noqa: E402

PROGRAM_PATH = ROOT / "config" / "model_program.json"
SCREEN_PATH = ROOT / "data" / "model" / "headwind_screen.json"
OUT_PATH = ROOT / "data" / "reference" / "headwind_inputs" / "screened_county.csv"
MIN_COUNTIES = 3000


def build(rows: list[dict], fips_column: str, columns: list[str]) -> list[dict]:
    out = []
    for r in rows:
        f = str(r.get(fips_column) or "").strip().zfill(5)
        if len(f) != 5 or not f.isdigit():
            continue
        out.append({"county_fips": f, **{c: (r.get(c) or "").strip() for c in columns}})
    return sorted(out, key=lambda r: r["county_fips"])


def guard(out: list[dict], header: list[str], columns: list[str], min_counties: int = MIN_COUNTIES) -> list[str]:
    bad = [f"{c} is not in the table" for c in columns if c not in header]
    if len(out) < min_counties:
        bad.append(f"{len(out)} counties, fewer than {min_counties}")
    return bad


def _selftest() -> int:
    rows = [{"fips": "1001", "a": "1.5", "b": ""}, {"fips": "x", "a": "2"}, {"fips": "42001", "a": "3", "b": "4"}]
    out = build(rows, "fips", ["a", "b"])
    assert [r["county_fips"] for r in out] == ["01001", "42001"], out
    assert out[0] == {"county_fips": "01001", "a": "1.5", "b": ""}, "a missing value stays empty"
    assert guard(out, ["fips", "a", "b"], ["a", "b"], 2) == []
    assert len(guard(out, ["fips", "a"], ["a", "b"], 3)) == 2
    print("build_headwind_screened selftest: ok")
    return 0


def main() -> int:
    if "--selftest" in sys.argv:
        return _selftest()
    screen = json.loads(SCREEN_PATH.read_text(encoding="utf-8"))
    key = screen["meta"]["table"]
    table = json.loads(PROGRAM_PATH.read_text(encoding="utf-8"))["models"]["headwind_county"]["stage_three"][
        "screen"]["tables"][key]
    path = Path(sys.argv[sys.argv.index("--file") + 1]) if "--file" in sys.argv else ROOT / table["file"]
    columns = list(dict.fromkeys([*screen.get("passers", []), *screen["shortlist"]]))
    with path.open(encoding="utf-8", newline="") as fh:
        reader = csv.DictReader(fh)
        header, rows = list(reader.fieldnames or []), list(reader)
    out = build(rows, table["fips_column"], columns)
    bad = guard(out, header, columns)
    if bad:
        print("Guard failed, nothing written:\n  " + "\n  ".join(bad), file=sys.stderr)
        return 1
    write_csv(OUT_PATH, out, ["county_fips", *columns])
    print(f"Wrote {OUT_PATH.relative_to(ROOT)}: {len(out)} counties, {len(columns)} columns ({', '.join(columns)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
