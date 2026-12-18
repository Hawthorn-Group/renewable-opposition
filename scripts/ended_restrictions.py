"""Ended restrictions: local instruments that were enacted and no longer apply.

data/processed/restrictions.csv holds the rules in force today, by design. The
Renewable Headwind Model's labels (scripts/county_labels.py) ask a different
question: when did a county first enact a severe rule? A moratorium that ran
from 2022 to 2023 answers it, though it is no longer in force. Without these
rows a county whose severe moratorium has ended is labelled as never having
restricted (Linn County, IA, whose 2022 to 2023 solar moratorium the Sabin
Center lists as expired, is the case that showed it).

This module writes data/seed/ended_restrictions_seed.csv from two sources,
each read and scored by its own builder, so the severity rule stays in one
place:

  Sabin Center    the entries scripts/build_sabin_seeds.py holds back as
                  expired or lifted (sabin_restrictions_review.csv), built by
                  build_restrictions(ended=...) and scored as they stood while
                  in force. A cancelled entry never took effect and is left
                  out.
  Moratorium      renewables instruments whose enacted_status is expired,
  Nation          replaced or rescinded, which fetch_moratorium_nation.py
                  leaves out of the seed (ended_rows there). An instrument the
                  restrictions seed already carries is skipped, so a newer
                  upstream status never doubles a published row.

A Sabin entry that Moratorium Nation also lists (in force or ended) is
dropped by the Sabin builder's own duplicate rule.

scripts/build_seed_outputs.py reads the seed beside restrictions_seed.csv, so
dated readings (date_resolutions.csv) and county placement reach these rows
too, and writes them with every instrument a status reading found lifted or
expired to data/processed/ended_restrictions.csv. Nothing here is published as
in force; restrictions.csv is unchanged.

Usage
  python scripts/ended_restrictions.py                  # fetches Moratorium Nation
  python scripts/ended_restrictions.py --mn-file inventory.csv
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_sabin_seeds as bss  # noqa: E402
import fetch_moratorium_nation as fmn  # noqa: E402
from common import ROOT, SEED_DIR, read_csv, write_csv  # noqa: E402

SEED_PATH = SEED_DIR / "ended_restrictions_seed.csv"
FIELDS = bss.RESTRICTION_FIELDS + [f for f in fmn.FIELDNAMES if f not in bss.RESTRICTION_FIELDS] + ["ended_status"]


def build(sabin_records: list[dict], restrictions_seed: list[dict], mn_text: str) -> list[dict]:
    live = {r.get("moratorium_id") for r in restrictions_seed if r.get("moratorium_id")}
    mn = [r for r in fmn.ended_rows(mn_text) if r["moratorium_id"] not in live]
    sabin: list[dict] = []
    bss.build_restrictions(sabin_records, bss.moratorium_nation_index(restrictions_seed + mn), ended=sabin)
    for r in sabin:
        r["ended_status"] = r["status"]
        r.pop("_pin", None)  # the Sabin builder's id-pinning marker; ended rows keep their own ids
    rows = mn + sabin
    rows.sort(key=lambda x: (x["state"], x["jurisdiction"].lower(), x["technology"],
                             x.get("moratorium_id") or x.get("source_record_id") or ""))
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mn-file", type=Path, help="a local copy of Moratorium Nation's moratorium_inventory.csv")
    args = ap.parse_args()
    mn_text = args.mn_file.read_text(encoding="utf-8-sig") if args.mn_file else fmn.fetch_source_csv()
    records, _ = bss.merge_editions(read_csv(bss.RECORDS_PATH), read_csv(bss.RECORDS_2025_PATH),
                                    read_csv(bss.CROSSWALK_PATH))
    rows = build(records, read_csv(bss.RESTRICTIONS_PATH), mn_text)
    write_csv(SEED_PATH, rows, FIELDS)
    by = {}
    for r in rows:
        key = ("Sabin" if r.get("source_record_id") else "Moratorium Nation", r["ended_status"])
        by[key] = by.get(key, 0) + 1
    print(f"Ended restrictions: {len(rows)} rows (" + ", ".join(f"{s} {st} {n}" for (s, st), n in sorted(by.items()))
          + f"); severe {sum(1 for r in rows if int(r['severity_score']) >= 3)}")
    print(f"Wrote {SEED_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
