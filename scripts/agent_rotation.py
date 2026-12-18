"""Which research lanes the scheduled rotation works today (docs/AGENT_ROTATION.md).

The on-call research skills (/sweep-counties, /triage-leads, /date-projects and
the rest) ran only when a session remembered them. config/agent_rotation.json
gives each one a lane with a batch and a frequency; the "Renewables rotation"
scheduled task runs this script, works the lanes it names, and logs each one.

  python scripts/agent_rotation.py due --today YYYY-MM-DD [--open-pr-files F]
      prints one JSON line per lane: due, busy (another open pull request
      changes a file the lane owns; F lists those files, one per line) or
      waiting, with the reason. "work" is true for at most max_lanes_per_run
      due lanes, most overdue first.
  python scripts/agent_rotation.py log --lane ID --today YYYY-MM-DD --branch B --note TEXT
      appends the run to the log, which is how the next run knows the date.

Nothing here reads the network: the routine gathers the open pull requests' files.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import ROOT, read_csv, write_csv  # noqa: E402

CONFIG = ROOT / "config" / "agent_rotation.json"
LOG = ROOT / "data" / "review" / "agent_rotation_log.csv"
LOG_FIELDS = ["run_date", "lane", "branch", "note"]


def load_config(path: Path = CONFIG) -> dict:
    cfg = json.loads(path.read_text())
    ids = [lane["id"] for lane in cfg["lanes"]]
    if len(ids) != len(set(ids)):
        raise ValueError("lane ids must be unique")
    for lane in cfg["lanes"]:
        if int(lane["every_days"]) < 1:
            raise ValueError(f"{lane['id']}: every_days must be at least 1")
    return cfg


def last_runs(rows: list[dict]) -> dict[str, date]:
    out: dict[str, date] = {}
    for r in rows:
        d = date.fromisoformat(r["run_date"])
        if r["lane"] not in out or d > out[r["lane"]]:
            out[r["lane"]] = d
    return out


def owned_by_open_pr(lane: dict, open_files: set[str]) -> list[str]:
    hits = []
    for own in lane.get("owns", []):
        if own.endswith("/"):
            hits += [f for f in open_files if f.startswith(own)]
        elif own in open_files:
            hits.append(own)
    return sorted(set(hits))


def plan(cfg: dict, today: date, log_rows: list[dict], open_files: set[str]) -> list[dict]:
    last = last_runs(log_rows)
    out = []
    for lane in cfg["lanes"]:
        prev = last.get(lane["id"])
        gap = (today - prev).days if prev else None
        row = {"lane": lane["id"], "command": lane["command"], "batch": lane["batch"], "goal": lane["goal"],
               "last_run": prev.isoformat() if prev else None, "work": False}
        busy = owned_by_open_pr(lane, open_files)
        extra = today.month in lane.get("extra_months", []) and (prev is None or prev < today.replace(day=1))
        if busy:
            row.update(state="busy", reason="an open pull request changes " + ", ".join(busy), overdue=0)
        elif prev is None or gap >= lane["every_days"] or extra:
            overdue = 10_000 if prev is None else max(gap - lane["every_days"], 0) + (30 if extra else 0)
            row.update(state="due", reason="never run" if prev is None else f"last run {gap} days ago", overdue=overdue)
        else:
            row.update(state="waiting", reason=f"last run {gap} days ago; due every {lane['every_days']}", overdue=0)
        out.append(row)
    order = sorted((r for r in out if r["state"] == "due"), key=lambda r: -r["overdue"])  # stable: config order breaks ties
    for r in order[: int(cfg["max_lanes_per_run"])]:
        r["work"] = True
    return out


def append_log(path: Path, lane: str, today: date, branch: str, note: str) -> None:
    rows = read_csv(path) if path.exists() else []
    rows.append({"run_date": today.isoformat(), "lane": lane, "branch": branch, "note": note})
    write_csv(path, rows, LOG_FIELDS)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("due")
    d.add_argument("--today", required=True)
    d.add_argument("--open-pr-files")
    lg = sub.add_parser("log")
    lg.add_argument("--lane", required=True)
    lg.add_argument("--today", required=True)
    lg.add_argument("--branch", required=True)
    lg.add_argument("--note", required=True)
    a = ap.parse_args(argv)
    cfg = load_config()
    log = LOG
    today = date.fromisoformat(a.today)
    if a.cmd == "due":
        files = set()
        if a.open_pr_files:
            files = {x.strip() for x in Path(a.open_pr_files).read_text().splitlines() if x.strip()}
        for row in plan(cfg, today, read_csv(log) if log.exists() else [], files):
            print(json.dumps(row))
        return 0
    if a.lane not in {lane["id"] for lane in cfg["lanes"]}:
        ap.error(f"unknown lane {a.lane}")
    append_log(log, a.lane, today, a.branch, a.note)
    return 0


if __name__ == "__main__":
    sys.exit(main())
