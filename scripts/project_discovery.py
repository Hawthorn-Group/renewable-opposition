"""Find contested solar, wind and storage projects from open data, not from a tracker (project discovery).

Nearly every contested project in data/processed/contested_projects.csv came
from the Sabin Center's report. This script lists projects that open
datasets name and that the record does not hold, so a reader can look for
the acting body's own record (a permit decision, minutes, a docket, a court
record) or a local news report of the fight. Each source is one entry in
config/project_discovery.json: a file in data/reference/, the rows to keep,
and which columns hold the name, state, county and year. A row of a source is
a lead about a project, never a record: the dataset says who coded it, not
what a public body did.

Sorting (deterministic)
  known    the record or the review queue already holds a project of the
           same state whose name shares a distinctive word with it
           (name_stopwords in the config are not distinctive)
  open     neither, and no reading of it is in
           data/review/project_discovery_resolutions.csv

Reading. The project-reader agent reads an open candidate's card and drafts
a verdict (verdicts in the config); a blind-reviewer reads the same card on
its own. `apply` writes only what both readings agree on: a resolution row
for every agreed candidate, and for `contested_new` a contested_project row
in data/review/queue.csv with review_status confirmed, which
promote_reviewed.py publishes on the next build with the document both
readers opened as its source.

Usage
  python scripts/project_discovery.py                  counts by source and sort
  python scripts/project_discovery.py batch [N]        the next N open candidates (per_run by default)
  python scripts/project_discovery.py card <id>        the reader's card (also the blind card)
  python scripts/project_discovery.py check <packet>   check a draft or review packet
  python scripts/project_discovery.py reconcile <draft> <review>   print what apply would write
  python scripts/project_discovery.py apply <draft> <review>       append it; prints its log line (the session runs this with >> data/review/verification_log.csv)
  python scripts/project_discovery.py --selftest
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geo  # noqa: E402
from classify import SOURCE_KINDS  # noqa: E402
from common import ROOT, read_csv  # noqa: E402

CONFIG_PATH = ROOT / "config" / "project_discovery.json"
CONTESTED_PATH = ROOT / "data" / "processed" / "contested_projects.csv"
QUEUE_PATH = ROOT / "data" / "review" / "queue.csv"
RESOLUTIONS_PATH = ROOT / "data" / "review" / "project_discovery_resolutions.csv"
LOG_PATH = ROOT / "data" / "review" / "verification_log.csv"
EMDASH = "\u2014"
RESOLUTION_FIELDS = ["candidate_id", "source", "name", "verdict", "matched_id", "queue_id", "county_fips",
                     "evidence_url", "access", "archived_url", "evidence_note", "reviewer", "checked_on"]
PACKET_KEYS = ["packet", "queue", "key", "agent", "date", "result", "verdict", "matched_id", "project_name",
               "state", "county_fips", "municipality", "technology", "status", "opposition_type",
               "opposition_groups", "first_event_date", "description", "source_url", "access",
               "archived_url", "source_kind", "quote", "note", "attempts"]
# Values both readings must give alike before anything is written. For a
# contested_new verdict the status must also land on the same outcome
# (build_sabin_seeds.OUTCOME: approved and operational both read advanced), and
# the later of the two in the config's statuses is written.
AGREE_ON = ["verdict", "matched_id", "state", "county_fips", "technology"]
COUNTY_WORD = {"LA": "Parish", "AK": "Borough"}


def load_config(path: Path = CONFIG_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def tokens(name: str, stop: set[str]) -> set[str]:
    words = re.findall(r"[a-z0-9]+", str(name or "").lower().replace("'", ""))
    return {w for w in words if len(w) >= 3 and w not in stop and not w.isdigit()}


def county_name(state: str, fips: str) -> str:
    """The county name the build looks up to place the row. The boundary file
    gives bare names, so an independent city (county code 510 and up) is named
    "X city", or it would read as the county of the same name beside it, and
    Connecticut's 2024 units are planning regions, not counties."""
    n = geo.name(fips)
    if n and fips[2:] >= "510" and not n.lower().endswith(" city"):
        return f"{n} city"
    if n and fips[:2] == "09":
        return f"{n} Planning Region"
    if fips == "11001":
        return n
    if not n or n.lower().endswith((" city", " county", " parish", " borough", " area", " municipality")):
        return n
    return f"{n} {COUNTY_WORD.get(state, 'County')}"


def candidate_id(source: str, state: str, name: str, fips: str) -> str:
    raw = "|".join((source, state, str(name).strip().lower(), fips))
    return "pd_" + hashlib.sha1(raw.encode("utf-8")).hexdigest()[:10]


def candidates(cfg: dict) -> list[dict]:
    out = []
    for sid, src in cfg["sources"].items():
        f = src["fields"]
        for r in read_csv(ROOT / src["file"]):
            if any(str(r.get(k, "")) != v for k, v in src.get("where", {}).items()):
                continue
            fips = str(r.get(f["county_fips"], "")).zfill(5) if r.get(f["county_fips"]) else ""
            tech = src.get("technology") or str(r.get(f.get("technology", ""), ""))
            out.append({"candidate_id": candidate_id(sid, r[f["state"]], r[f["name"]], fips), "source": sid,
                        "name": r[f["name"]], "state": r[f["state"]], "county_fips": fips,
                        "county": county_name(r[f["state"]], fips) if fips else "", "technology": tech,
                        "year": r.get(f["year"], ""), "source_status": r.get(f["status"], ""),
                        "capacity_mw": r.get(f.get("capacity_mw", ""), ""), "rank": src.get("rank", 9)})
    return out


def held_projects() -> list[dict]:
    """Every contested project the record or the review queue holds (a rejected queue row is not held)."""
    rows = [{"id": r["id"], "state": r["state"], "name": r["project_name"], "technology": r["technology"],
             "county_fips": r.get("county_fips_all") or r.get("county_fips", ""), "outcome": r.get("outcome", ""),
             "source": "record"} for r in read_csv(CONTESTED_PATH)]
    rows += [{"id": r["queue_id"] or "", "state": r["state"], "name": r["project_name"], "technology": r["technology"],
              "county_fips": "", "outcome": r["review_status"], "source": "queue"}
             for r in read_csv(QUEUE_PATH)
             if r.get("entity_type") == "contested_project" and r.get("review_status") != "rejected"]
    return rows


def sort_candidates(cands: list[dict], held: list[dict], resolved: set[str], cfg: dict) -> list[dict]:
    stop = set(cfg["name_stopwords"])
    held_tokens = [(h, tokens(h["name"], stop)) for h in held]
    for c in cands:
        t = tokens(c["name"], stop)
        hit = next((h for h, ht in held_tokens if h["state"] == c["state"] and t & ht), None) if t else None
        c["sort"] = "known" if hit else ("resolved" if c["candidate_id"] in resolved else "open")
        c["matched_id"] = hit["id"] if hit else ""
    order = cfg.get("status_order", {})
    cands.sort(key=lambda c: (c["rank"], order.get(c["source_status"], 1), -int(c["year"] or 0), c["candidate_id"]))
    return cands


def sorted_all() -> list[dict]:
    cfg = load_config()
    resolved = {r["candidate_id"] for r in read_csv(RESOLUTIONS_PATH)}
    return sort_candidates(candidates(cfg), held_projects(), resolved, cfg)


def batch(today: date, n: int | None = None) -> list[str]:
    """The next open candidates, skipping any logged in the last skip_days."""
    cfg = load_config()
    recent = {r["key"] for r in read_csv(LOG_PATH) if r.get("queue") == "discovery" and r.get("date")
              and (today - date.fromisoformat(r["date"][:10])).days < cfg["skip_days"]}
    return [c["candidate_id"] for c in sorted_all()
            if c["sort"] == "open" and c["candidate_id"] not in recent][: n or cfg["per_run"]]


def card(cid: str) -> dict:
    """What the project-reader gets, and the blind-reviewer too: the dataset's
    own facts and the contested projects already on record in that county."""
    cfg = load_config()
    c = next((x for x in sorted_all() if x["candidate_id"] == cid), None)
    if c is None:
        raise SystemExit(f"{cid}: not a candidate")
    src = cfg["sources"][c["source"]]
    in_county = [{k: h[k] for k in ("id", "name", "technology", "outcome")} for h in held_projects()
                 if c["county_fips"] and c["county_fips"] in h["county_fips"].split(";")]
    return {"queue": "discovery", "key": cid,
            "candidate": {k: c[k] for k in ("source", "name", "state", "county_fips", "county", "technology",
                                            "year", "source_status", "capacity_mw")},
            "source": src["label"], "citation_url": src["citation_url"], "what_the_source_says": src["signal"],
            "records_in_county": in_county, "verdicts": cfg["verdicts"], "statuses": cfg["statuses"],
            "opposition_types": cfg["opposition_types"], "technologies": cfg["technologies"],
            "source_kinds": list(SOURCE_KINDS), "expect": {k: "" for k in PACKET_KEYS} | {"attempts": []}}


def check(packet: dict) -> list[str]:
    cfg = load_config()
    errs = [f"missing {k}" for k in PACKET_KEYS if k not in packet]
    if errs:
        return errs
    if packet["packet"] not in ("draft", "review") or packet["queue"] != "discovery":
        errs.append("packet must be draft or review, queue discovery")
    if not re.match(r"^agent:(project-reader|blind-reviewer)-\d+ ", packet["agent"]):
        errs.append("agent: agent:project-reader-<n> (...) or agent:blind-reviewer-<n> (...)")
    if packet["result"] not in ("read", "not_read", "nothing_found"):
        errs.append("result: read | not_read | nothing_found")
    if packet["result"] == "read":
        v = packet["verdict"]
        if v not in cfg["verdicts"]:
            errs.append(f"verdict: one of {cfg['verdicts']}")
        if packet["access"] not in ("opened", "archived"):
            errs.append("access: opened | archived (search-result text is not a reading)")
        if packet["access"] == "archived" and not packet["archived_url"]:
            errs.append("archived_url is required when access is archived")
        if not str(packet["source_url"]).startswith("http") or not packet["quote"]:
            errs.append("a reading needs source_url and the quote it rests on")
        if packet["source_kind"] not in SOURCE_KINDS:
            errs.append(f"source_kind: one of {list(SOURCE_KINDS)}")
        if v == "same_as_record" and not packet["matched_id"]:
            errs.append("matched_id names the record or queue row it is the same as")
        if v == "contested_new":
            if packet["source_kind"] == "tracker":
                errs.append("contested_new rests on the body's own record, a court record or news, never a tracker")
            if packet["technology"] not in cfg["technologies"]:
                errs.append(f"technology: one of {cfg['technologies']}")
            if packet["status"] not in cfg["statuses"]:
                errs.append(f"status: one of {cfg['statuses']}")
            if not (re.fullmatch(r"\d{5}", packet["county_fips"]) and geo.known(packet["county_fips"])):
                errs.append("county_fips: the 2024 county FIPS the document places the project in")
            if not re.fullmatch(r"[A-Z]{2}", packet["state"]):
                errs.append("state: two letters")
            for k in ("project_name", "description", "opposition_type"):
                if not str(packet[k]).strip():
                    errs.append(f"{k} is required for contested_new")
            bad = [t.strip() for t in str(packet["opposition_type"]).split(",")
                   if t.strip() and t.strip() not in cfg["opposition_types"]]
            if bad:
                errs.append(f"opposition_type: comma list of {cfg['opposition_types']}")
        if packet["first_event_date"] and not re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", packet["first_event_date"]):
            errs.append("first_event_date: YYYY, YYYY-MM or YYYY-MM-DD")
    elif not packet["attempts"]:
        errs.append("a packet with no reading lists every attempt")
    for k in ("note", "quote", "project_name", "description"):
        if EMDASH in str(packet.get(k, "")):
            errs.append(f"{k}: no em dash")
    return errs


def _clean(text: str, limit: int) -> str:
    t = re.sub(r"\s+", " ", str(text or "")).strip()
    return t if len(t) <= limit else t[: limit - 3].rstrip() + "..."


def reconcile(draft: dict, review: dict, today: str) -> tuple[dict | None, list[str]]:
    """({"resolution": row, "queue_row": row or None} or None, disagreements)."""
    problems = check(draft) + check(review)
    if problems:
        return None, problems
    if draft["key"] != review["key"]:
        return None, ["draft and review are about different candidates"]
    drafter, reviewer = draft["agent"].split(" (")[0], review["agent"].split(" (")[0]
    if drafter == reviewer:
        return None, ["the drafter and the reviewer are the same agent"]
    if draft["result"] != "read" or review["result"] != "read":
        return None, ["both readings must have read a document"]
    differ = [f"{k}: draft {draft[k]!r}, review {review[k]!r}" for k in AGREE_ON
              if str(draft[k]).strip() != str(review[k]).strip()]
    status = draft["status"]
    if not differ and draft["verdict"] == "contested_new":
        from build_sabin_seeds import OUTCOME
        if OUTCOME.get(draft["status"]) != OUTCOME.get(review["status"]):
            differ.append(f"status: draft {draft['status']!r}, review {review['status']!r} (different outcomes)")
        else:
            order = load_config()["statuses"]
            status = max(draft["status"], review["status"], key=order.index)
    if differ:
        return None, differ
    cand = next((c for c in sorted_all() if c["candidate_id"] == draft["key"]), None)
    if cand is None:
        return None, [f"{draft['key']}: not a candidate"]
    note = (f"Drafted by {draft['agent']}; reviewed by {review['agent']}: agreed. "
            f"{_clean(draft['note'], 600)}")
    qrow = None
    if draft["verdict"] == "contested_new":
        qrow = {"source_id": f"project_discovery_{today}", "raw_path": "", "extracted_at": today,
                "entity_type": "contested_project", "review_status": "confirmed",
                "reviewer_notes": (f"Found {today} by project discovery ({cand['source']}, {draft['key']}). "
                                   f"Drafted by {draft['agent']}: {_clean(draft['note'], 600)} "
                                   f"Second document: {review['source_url']} ({review['access']}). "
                                   f"Reviewed {today} by {review['agent']}: confirmed (both readings agree)."),
                "state": draft["state"], "county": county_name(draft["state"], draft["county_fips"]),
                "municipality": draft["municipality"], "project_name": draft["project_name"],
                "technology": draft["technology"], "description": _clean(draft["description"], 900),
                "source_url": draft["source_url"], "opposition_type": draft["opposition_type"],
                "first_event_date": draft["first_event_date"], "status": status,
                "opposition_groups": draft["opposition_groups"], "evidence_text": _clean(draft["quote"], 600),
                "access": draft["access"], "archived_url": draft["archived_url"],
                "source_kind": draft["source_kind"]}
        from promote_reviewed import queue_id
        qrow["queue_id"] = queue_id(qrow, {r["queue_id"] for r in read_csv(QUEUE_PATH)})
    res = {"candidate_id": draft["key"], "source": cand["source"], "name": cand["name"],
           "verdict": draft["verdict"], "matched_id": draft["matched_id"],
           "queue_id": qrow["queue_id"] if qrow else "", "county_fips": draft["county_fips"],
           "evidence_url": draft["source_url"], "access": draft["access"], "archived_url": draft["archived_url"],
           "evidence_note": f"{note} Quote: {_clean(draft['quote'], 400)}",
           "reviewer": f"{drafter} + {reviewer}", "checked_on": today}
    return {"resolution": res, "queue_row": qrow}, []


def _append(path: Path, row: dict, fields: list[str] | None = None) -> None:
    exists = path.exists() and path.stat().st_size > 0
    if exists:
        with path.open(newline="", encoding="utf-8") as f:
            fields = next(csv.reader(f))
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", extrasaction="raise")
        if not exists:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in fields})


def _log(row: dict) -> None:
    """Print the verification_log.csv line on stdout; the session appends it
    (apply ... >> data/review/verification_log.csv), so the log stays a file
    only people and the record-editor write."""
    csv.DictWriter(sys.stdout, fieldnames=["date", "queue", "key", "outcome", "note"],
                   lineterminator="\n").writerow(row)


def summary() -> str:
    rows = sorted_all()
    by = Counter((c["source"], c["sort"]) for c in rows)
    return "\n".join(f"{s:22} {k:9} {n}" for (s, k), n in sorted(by.items()))


def selftest() -> int:
    cfg = {"name_stopwords": ["wind", "farm", "llc"], "status_order": {"Cancelled": 0}}
    held = [{"id": "con_1", "state": "IL", "name": "Twin Groves Wind Farm"}]
    cands = [{"candidate_id": "a", "name": "twin groves", "state": "IL", "rank": 1, "source_status": "Operating", "year": "2007"},
             {"candidate_id": "b", "name": "twin groves", "state": "IA", "rank": 1, "source_status": "Cancelled", "year": "2010"},
             {"candidate_id": "c", "name": "wind farm llc", "state": "IL", "rank": 1, "source_status": "Operating", "year": "2012"}]
    out = {c["candidate_id"]: c for c in sort_candidates(cands, held, {"c"}, cfg)}
    assert out["a"]["sort"] == "known" and out["a"]["matched_id"] == "con_1"
    assert out["b"]["sort"] == "open"          # another state is another project
    assert out["c"]["sort"] == "resolved"      # stopwords alone never match
    assert [c["candidate_id"] for c in cands][0] == "b"   # cancelled first
    assert candidate_id("s", "IL", "X", "17113") == candidate_id("s", "IL", " x ", "17113")
    print("project_discovery selftest: ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["--selftest"]:
        return selftest()
    if not argv:
        print(summary())
        return 0
    cmd, rest = argv[0], argv[1:]
    if cmd == "batch" and len(rest) <= 1:
        print("\n".join(batch(date.today(), int(rest[0]) if rest else None)))
        return 0
    if cmd == "card" and len(rest) == 1:
        print(json.dumps(card(rest[0]), indent=2))
        return 0
    if cmd == "check" and len(rest) == 1:
        errs = check(json.loads(Path(rest[0]).read_text(encoding="utf-8")))
        for e in errs:
            print(f"{rest[0]}: {e}")
        return 1 if errs else 0
    if cmd in ("reconcile", "apply") and len(rest) == 2:
        d, r = (json.loads(Path(p).read_text(encoding="utf-8")) for p in rest)
        out, differ = reconcile(d, r, date.today().isoformat())
        today = date.today().isoformat()
        if out is None:
            for x in differ:
                print(f"disputed: {x}", file=sys.stderr)
            if cmd == "apply" and d.get("key") == r.get("key"):
                kind = "disputed" if d.get("result") == r.get("result") == "read" else (
                    d.get("result") if d.get("result") != "read" else r.get("result"))
                _log({"date": today, "queue": "discovery", "key": d["key"], "outcome": kind,
                      "note": _clean("; ".join(differ) + f"; signed {d.get('agent', '')} + {r.get('agent', '')}.", 900)})
            return 1
        if cmd == "reconcile":
            print(json.dumps(out, indent=2))
            return 0
        _append(RESOLUTIONS_PATH, out["resolution"], RESOLUTION_FIELDS)
        if out["queue_row"]:
            _append(QUEUE_PATH, out["queue_row"])
        res = out["resolution"]
        _log({"date": today, "queue": "discovery", "key": res["candidate_id"], "outcome": "written",
              "note": f"{res['verdict']}: {res['evidence_url']} ({res['access']}); signed {res['reviewer']}."})
        print(f"written {out['resolution']['candidate_id']}: {out['resolution']['verdict']}"
              + (f" -> queue {out['queue_row']['queue_id']}" if out["queue_row"] else ""), file=sys.stderr)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
