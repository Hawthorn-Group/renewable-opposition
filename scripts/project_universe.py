"""The project universe: every solar, wind and storage project that sought to
be built, with the contested ones marked (R3).

A project model trained only on contested projects sees every project as
opposed. The universe adds the projects that went through, or fell away,
without a recorded fight (docs/project_universe.md):

  queue_request   every interconnection request in LBNL Queued Up
                  (data/reference/queue_projects.csv) with a county. Its
                  request date is its proposal date; its withdrawal or
                  operation date bounds what became of it.
  plant           every EIA-860M plant (data/reference/facilities.csv, one
                  source so a plant is counted once) that no queue request in
                  its county already stands for: the same technology, a size
                  that agrees, a matching stage, and for an operating plant
                  an operating year within one year. Mostly plants older than the queue data or
                  too small for a transmission queue. A plant has no proposal
                  date.
  contested_only  a contested project matched to neither, with its proposal
                  date from data/reference/project_dates.csv.

A contested project marks the requests of its strong queue match
(data/reference/queue_matches.csv), or else the EIA plant of its strong plant
match (data/review/facility_matches.csv). A row that no contested project
marks is not an unopposed project: most counties are unexamined, so it is a
project with no recorded opposition. Nothing here is a rate of opposition,
and nothing reaches a page.

Writes data/reference/project_universe.csv and
data/reference/project_universe_report.md.

Usage
  python scripts/project_universe.py
  python scripts/project_universe.py --selftest
"""
from __future__ import annotations

import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import facility_matches as fm  # noqa: E402
from common import PROCESSED_DIR, ROOT, read_csv, write_csv  # noqa: E402

REF = ROOT / "data" / "reference"
QUEUE_PATH = REF / "queue_projects.csv"
FACILITIES_PATH = REF / "facilities.csv"
MATCHES_PATH = REF / "queue_matches.csv"
DATES_PATH = REF / "project_dates.csv"
FACILITY_MATCHES_PATH = ROOT / "data" / "review" / "facility_matches.csv"
PROJECTS_PATH = PROCESSED_DIR / "contested_projects.csv"
OUT_PATH = REF / "project_universe.csv"
REPORT_PATH = REF / "project_universe_report.md"

FIELDS = ["universe_id", "kind", "queue_project_id", "eia_plant_id", "name", "state", "county_fips", "technology",
          "capacity_mw", "proposed_date", "status", "withdrawn_date", "operational_date", "plant_year",
          "contested_id", "contested_outcome"]


def _s(v) -> str:
    return "" if v is None else str(v).strip()


def _year(v: str) -> int | None:
    v = _s(v)[:4]
    return int(v) if v.isdigit() else None


# A plant's EIA status -> the queue statuses a request standing for it can have.
SAME_STAGE = {"operating": {"operational"}, "planned": {"active", "suspended"},
              "under_construction": {"active", "suspended", "operational"}, "canceled_or_postponed": {"withdrawn"}}


def plant_links(plants: list[dict], requests: list[dict]) -> dict[tuple[str, str], str]:
    """EIA plant row (plant id, status) -> the queue request that stands for
    it. A plant has one row per status, and a request stands for one row: the same county
    and technology, a size within 20%, a matching stage (SAME_STAGE), and for
    an operating plant operating years within one. Each request is used once,
    largest plants first."""
    pool = defaultdict(list)
    for r in requests:
        if r["county_fips"]:
            pool[r["county_fips"]].append(r)
    used, out = set(), {}
    for p in sorted(plants, key=lambda x: -float(x["capacity_mw"] or 0)):
        py = _year(p["year"])
        pt = fm.techs(p["technology"])
        stages = SAME_STAGE.get(p["status"], set())
        for r in pool.get(p["county_fips"], []):
            if r["queue_project_id"] in used or r["status"] not in stages or not (pt & fm.techs(r["technology"])):
                continue
            ry = _year(r["operational_date"])
            if p["status"] == "operating" and py and ry and abs(py - ry) > 1:
                continue
            if fm.capacity_agrees(p["capacity_mw"], r["capacity_mw"]):
                used.add(r["queue_project_id"])
                out[p["plant_id"], p["status"]] = r["queue_project_id"]
                break
    return out


def build(requests, plants, projects, matches, facility_matches, dates) -> list[dict]:
    pdate = {d["id"]: d["proposed_date"] for d in dates}
    outcome = {p["id"]: p["outcome"] for p in projects}
    req_owner, plant_owner = {}, {}
    for m in matches:
        if m["match"] == "strong":
            for q in m["queue_project_ids"].split(";"):
                req_owner.setdefault(q, m["id"])
    for f in facility_matches:
        if f["match"] == "strong" and f["id"] not in {m["id"] for m in matches if m["match"] == "strong"}:
            for fid in f["facility_ids"].split(";"):
                if fid.startswith("eia:"):
                    plant_owner.setdefault(fid.split(":")[1], f["id"])
    eia = [p for p in plants if p["source"] == "eia860m" and p["county_fips"]
           and fm.techs(p["technology"]) & {"solar", "wind", "battery_storage"}]
    linked = plant_links(eia, requests)
    # The request that stands for a contested plant carries its mark, so the
    # project is one row, not a contested plant and an unmarked request.
    for (pid, _status), q in linked.items():
        if pid in plant_owner:
            req_owner.setdefault(q, plant_owner[pid])
    rows = []
    for r in requests:
        if not r["county_fips"]:
            continue
        cid = req_owner.get(r["queue_project_id"], "")
        rows.append({"universe_id": f"q:{r['queue_project_id']}", "kind": "queue_request",
                     "queue_project_id": r["queue_project_id"], "name": r["project_name"], "state": r["state"],
                     "county_fips": r["county_fips"], "technology": r["technology"], "capacity_mw": r["capacity_mw"],
                     "proposed_date": r["request_date"], "status": r["status"], "withdrawn_date": r["withdrawn_date"],
                     "operational_date": r["operational_date"], "contested_id": cid,
                     "contested_outcome": outcome.get(cid, "")})
    for p in eia:
        cid = plant_owner.get(p["plant_id"], "")
        q = linked.get((p["plant_id"], p["status"]))
        if q and (not cid or req_owner.get(q) == cid):
            continue
        rows.append({"universe_id": f"eia:{p['plant_id']}:{p['status']}", "kind": "plant",
                     "eia_plant_id": p["plant_id"], "name": p["name"], "state": p["state"],
                     "county_fips": p["county_fips"], "technology": p["technology"], "capacity_mw": p["capacity_mw"],
                     "status": p["status"], "plant_year": p["year"], "contested_id": cid,
                     "contested_outcome": outcome.get(cid, "")})
    held = {r["contested_id"] for r in rows if r["contested_id"]}
    for p in projects:
        if p["id"] in held:
            continue
        rows.append({"universe_id": f"c:{p['id']}", "kind": "contested_only", "name": p["project_name"],
                     "state": p["state"], "county_fips": p["county_fips"], "technology": p["technology"],
                     "capacity_mw": p["capacity_mw"], "proposed_date": pdate.get(p["id"], ""),
                     "status": "", "contested_id": p["id"], "contested_outcome": p["outcome"]})
    rows = [{k: r.get(k, "") for k in FIELDS} for r in rows]
    rows.sort(key=lambda r: (r["state"], r["county_fips"], r["kind"], r["universe_id"]))
    return rows


def report(rows: list[dict], projects: list[dict]) -> str:
    kinds = Counter(r["kind"] for r in rows)
    contested_ids = {p["id"] for p in projects}
    by_kind = defaultdict(set)
    for r in rows:
        if r["contested_id"]:
            by_kind[r["kind"]].add(r["contested_id"])
    in_queue, in_plant = by_kind["queue_request"], by_kind["plant"] - by_kind["queue_request"]
    n = len(contested_ids)
    pct = lambda k: f"{k} of {n} ({100 * k / n:.0f}%)" if n else "0"  # noqa: E731
    lines = [
        "# Project universe",
        "",
        "Written by `scripts/project_universe.py`. Do not edit by hand. Method: `docs/project_universe.md`.",
        "",
        f"- Rows: {len(rows)} ({', '.join(f'{k} {v}' for k, v in sorted(kinds.items()))}).",
        f"- Contested projects with an interconnection request (a strong match, or the request that stands for their EIA plant): {pct(len(in_queue))}.",
        f"- Contested projects matched to an EIA plant only: {pct(len(in_plant))}.",
        f"- Contested projects matched to neither (their own row): {pct(kinds['contested_only'])}.",
        f"- Rows with a proposal date: {sum(1 for r in rows if r['proposed_date'])}.",
        "",
        "| Kind | Status | Rows | Marked contested |",
        "|---|---|---:|---:|",
    ]
    for (k, st), c in sorted(Counter((r["kind"], r["status"]) for r in rows).items()):
        lines.append(f"| {k} | {st or '(none)'} | {c} | "
                     f"{sum(1 for r in rows if r['kind'] == k and r['status'] == st and r['contested_id'])} |")
    lines += ["", "A row no contested project marks has no recorded opposition; it is not known to be unopposed, "
              "because most counties are unexamined. Several queue requests can be one project."]
    return "\n".join(lines) + "\n"


def selftest() -> int:
    req = [{"queue_project_id": "pjm:1", "project_name": "A", "state": "IA", "county_fips": "19001",
            "technology": "wind", "capacity_mw": "100", "request_date": "2015-01-01", "status": "operational",
            "withdrawn_date": "", "operational_date": "2018-06-01"},
           {"queue_project_id": "pjm:2", "project_name": "", "state": "IA", "county_fips": "19001",
            "technology": "solar", "capacity_mw": "50", "request_date": "2020-01-01", "status": "withdrawn",
            "withdrawn_date": "2021-01-01", "operational_date": ""}]
    plants = [{"plant_id": "9", "source": "eia860m", "name": "A Wind", "state": "IA", "county_fips": "19001",
               "technology": "wind", "capacity_mw": "99", "status": "operating", "year": "2018"},
              {"plant_id": "8", "source": "eia860m", "name": "Old", "state": "IA", "county_fips": "19001",
               "technology": "wind", "capacity_mw": "10", "status": "operating", "year": "2001"}]
    projects = [{"id": "con_b", "project_name": "B Solar", "state": "IA", "county_fips": "19001",
                 "technology": "solar", "capacity_mw": "50", "outcome": "blocked_confirmed"},
                {"id": "con_c", "project_name": "C Solar", "state": "IA", "county_fips": "19001",
                 "technology": "solar", "capacity_mw": "5", "outcome": "pending"}]
    matches = [{"id": "con_b", "match": "strong", "queue_project_ids": "pjm:2"}]
    rows = {r["universe_id"]: r for r in build(req, plants, projects, matches, [], [{"id": "con_c", "proposed_date": "2022-02"}])}
    assert rows["q:pjm:2"]["contested_id"] == "con_b"
    assert "eia:9:operating" not in rows and "eia:8:operating" in rows      # the queue request stands for plant 9
    assert rows["c:con_c"]["proposed_date"] == "2022-02" and "c:con_b" not in rows
    print("project_universe selftest: ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["--selftest"]:
        return selftest()
    if not QUEUE_PATH.exists():
        print(f"{QUEUE_PATH.relative_to(ROOT)} is missing; run scripts/fetch_queued_up.py first", file=sys.stderr)
        return 1
    projects = read_csv(PROJECTS_PATH)
    rows = build(read_csv(QUEUE_PATH), read_csv(FACILITIES_PATH), projects, read_csv(MATCHES_PATH),
                 read_csv(FACILITY_MATCHES_PATH), read_csv(DATES_PATH))
    write_csv(OUT_PATH, rows, FIELDS)
    text = report(rows, projects)
    REPORT_PATH.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
