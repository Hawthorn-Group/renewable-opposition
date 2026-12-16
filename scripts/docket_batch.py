#!/usr/bin/env python3
"""The next batch for the state-siting-dockets swarm job.

Reads the ranked outcome worklist (data/review/outcome_worklist.csv, built by
verification_worklist.py), keeps the contested projects in the states that
config/state_dockets.json lists, skips any project the verification log shows
was attempted in the last SKIP_DAYS days (the daily routine's rule), and
prints the first --per-state projects of each state in worklist order, with the
state's docket portal beside each.

Each unit is one project. The outcome-reader claims it, builds the card
(python3 scripts/review_packets.py card outcome <source_record_id>) and reads
the state siting docket first. The blind-reviewer and the record-editor then
work the packets as the daily routine does, so nothing here writes a review
file.

  python3 scripts/docket_batch.py --states NY,OH --per-state 4 --csv \
      > work/swarm/state-siting-dockets/batch.csv
  python3 scripts/docket_batch.py --selftest
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config" / "state_dockets.json"
WORKLIST = ROOT / "data" / "review" / "outcome_worklist.csv"
LOG = ROOT / "data" / "review" / "verification_log.csv"
SKIP_DAYS = 14
FIELDS = ["source_record_id", "state", "county", "project_name", "technology", "outcome",
          "docket_body", "status_list", "case_portal", "search_hint"]


def recent_keys(log_rows: list[dict], today: dt.date, days: int = SKIP_DAYS) -> set[str]:
    out = set()
    for r in log_rows:
        if r.get("queue") != "outcome":
            continue
        try:
            d = dt.date.fromisoformat(r.get("date", "")[:10])
        except ValueError:
            continue
        if (today - d).days < days:
            out.add(r.get("key", ""))
    return out


def batch(worklist: list[dict], dockets: dict, states: list[str], per_state: int,
          skip: set[str]) -> list[dict]:
    rows, taken = [], {s: 0 for s in states}
    for r in sorted(worklist, key=lambda r: int(r.get("priority") or 10**9)):
        st = r.get("state", "")
        if st not in taken or taken[st] >= per_state or r["source_record_id"] in skip:
            continue
        d = dockets[st]
        rows.append({"source_record_id": r["source_record_id"], "state": st,
                     "county": r.get("county", ""), "project_name": r.get("project_name", ""),
                     "technology": r.get("technology", ""), "outcome": r.get("outcome", ""),
                     "docket_body": d["body"], "status_list": d.get("status_list", ""),
                     "case_portal": d.get("case_portal", ""), "search_hint": d.get("search_hint", "")})
        taken[st] += 1
    return rows


def _read(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with open(path, encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _selftest() -> None:
    dockets = {"NY": {"body": "ORES", "status_list": "u", "case_portal": "p", "search_hint": "h"},
               "OH": {"body": "OPSB", "case_portal": "p"}}
    wl = [{"priority": "3", "source_record_id": "A", "state": "NY"},
          {"priority": "1", "source_record_id": "B", "state": "NY"},
          {"priority": "2", "source_record_id": "C", "state": "OH"},
          {"priority": "4", "source_record_id": "D", "state": "NY"},
          {"priority": "5", "source_record_id": "E", "state": "VA"}]
    log = [{"date": "2026-12-10", "queue": "outcome", "key": "B"},
           {"date": "2026-11-01", "queue": "outcome", "key": "A"},
           {"date": "2026-12-10", "queue": "restriction", "key": "D"}]
    skip = recent_keys(log, dt.date(2026, 12, 16))
    assert skip == {"B"}, skip
    got = batch(wl, dockets, ["NY", "OH"], 2, skip)
    assert [r["source_record_id"] for r in got] == ["C", "A", "D"], got
    assert got[0]["docket_body"] == "OPSB" and got[0]["status_list"] == ""
    print("docket_batch selftest: ok")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--states", default="", help="comma list; default every state in the config")
    ap.add_argument("--per-state", type=int, default=4)
    ap.add_argument("--today", default="")
    ap.add_argument("--csv", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        _selftest()
        return 0
    dockets = json.loads(CONFIG.read_text(encoding="utf-8"))["states"]
    states = [s.strip().upper() for s in a.states.split(",") if s.strip()] or sorted(dockets)
    missing = [s for s in states if s not in dockets]
    if missing:
        raise SystemExit(f"docket_batch: no docket entry for {missing} in {CONFIG.name}")
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    rows = batch(_read(WORKLIST), dockets, states, a.per_state, recent_keys(_read(LOG), today))
    if a.csv:
        w = csv.DictWriter(sys.stdout, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    else:
        for r in rows:
            print(f"{r['state']}  {r['source_record_id']:<12} {r['outcome']:<20} {r['project_name']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
