"""When each contested project was proposed and when its outcome was decided (R3).

A project model can be tested honestly only if it sees each project as it
looked when it was proposed, and is scored on later years it has not seen.
That needs two dates per project (docs/project_dates.md):

  proposed_date  a date by which the project was public: its application,
                 its announcement, its first hearing notice, its first
                 interconnection request. The model may use only conditions
                 known before it, so a ban passed because of the project
                 cannot "predict" it.
  decision_date  the date of the event that decided the outcome (a denial, a
                 withdrawal, an approval, a court ruling). A pending project
                 has none.

Where the dates come from, and nothing else:

  proposed_date  the earliest of (a) the first request date of the project's
                 agreed Queued Up requests (data/reference/queue_matches.csv,
                 strong matches only) and (b) an agreed reading in
                 data/review/project_date_resolutions.csv. Each is a date by
                 which the project was public, so the earlier one bounds the
                 proposal best.
  decision_date  the published resolution_date when it gives a month or a
                 day (the date of the event the outcome review read), else an
                 agreed reading whose decision matches the published outcome.
                 When the two differ by more than decision_conflict_days, the
                 agreed reading replaces the published date, because two
                 readers opened the document. record_decision_date keeps the
                 published date and decision_note says why it was replaced.
                 A later construction or operation date replaces nothing.

Only a month or a day counts: a bare year cannot place a project before or
after a ban passed the same year. A queue withdrawal or operation date is
never a decision date; it is kept beside the project as a bound. No date is
ever inferred.

The reading. `batch` lists the projects still missing a date, decided ones
first. For each, an outcome-reader drafts from `card <id>` and a
blind-reviewer reads the same card; `apply draft review` writes a resolution
row for the parts both readings agree on and prints the verification_log.csv
line (the session appends it). A disputed part goes to a fresh pair of
readings in a later run, never to a person. The rules are in
config/project_dates.json.

Writes data/reference/project_dates.csv (one row per contested project),
data/reference/project_dates_report.md (coverage) and
data/review/project_date_worklist.csv.

Usage
  python scripts/project_dates.py                    build the dates, report and worklist
  python scripts/project_dates.py batch [n]          the next worklist ids not read in skip_days
  python scripts/project_dates.py card <id>          the reader's card (also the blind card)
  python scripts/project_dates.py check <packet>     check a draft or review packet
  python scripts/project_dates.py reconcile <draft> <review>
  python scripts/project_dates.py apply <draft> <review> >> data/review/verification_log.csv
  python scripts/project_dates.py --selftest
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROCESSED_DIR, ROOT, read_csv, write_csv  # noqa: E402

PROJECTS_PATH = PROCESSED_DIR / "contested_projects.csv"
MATCHES_PATH = ROOT / "data" / "reference" / "queue_matches.csv"
CONFIG_PATH = ROOT / "config" / "project_dates.json"
OUT_PATH = ROOT / "data" / "reference" / "project_dates.csv"
REPORT_PATH = ROOT / "data" / "reference" / "project_dates_report.md"
WORKLIST_PATH = ROOT / "data" / "review" / "project_date_worklist.csv"
RESOLUTIONS_PATH = ROOT / "data" / "review" / "project_date_resolutions.csv"
LOG_PATH = ROOT / "data" / "review" / "verification_log.csv"
QUEUE = "project_date"
EMDASH = "\u2014"

FIELDS = ["id", "source_record_id", "state", "county_fips", "project_name", "technology", "outcome",
          "proposed_date", "proposed_precision", "proposed_basis", "proposed_url",
          "decision_date", "decision_precision", "decision_basis", "decision_url",
          "queue_first_request_date", "queue_last_withdrawn_date", "queue_first_operational_date",
          "flag", "record_decision_date", "record_decision_url", "decision_note"]
WORKLIST_FIELDS = ["rank", "key", "source_record_id", "state", "county", "project_name", "technology",
                   "outcome", "needs"]
RESOLUTION_FIELDS = ["key", "project_name", "proposed_date", "proposed_event", "proposed_url", "proposed_access",
                     "proposed_archived_url", "decision_status", "decision_date", "decision_event", "decision_url",
                     "decision_access", "decision_archived_url", "evidence_note", "reviewer", "checked_on"]
PART_KEYS = ["date", "event", "url", "access", "archived_url", "source_kind", "quote"]
PACKET_KEYS = (["packet", "queue", "key", "agent", "date", "result"]
               + [f"proposed_{k}" for k in PART_KEYS] + ["decision_status"]
               + [f"decision_{k}" for k in PART_KEYS] + ["note", "attempts"])
CARD_PROJECT = ["id", "source_record_id", "state", "county", "municipality", "project_name", "technology",
                "capacity_mw", "developer", "outcome", "event_date_text", "description", "source_url",
                "resolution_url", "facility_name", "facility_year"]
DIRECTION = {"blocked_confirmed": "blocked", "blocked_unverified": "blocked", "advanced_confirmed": "advanced",
             "advanced_unverified": "advanced", "restricted_conditional": "restricted"}
_DATE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")


def load_config(path: Path = CONFIG_PATH) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def _s(v) -> str:
    return "" if v is None else str(v).strip()


def precision(v: str) -> str:
    """day, month, year or '' for a date string."""
    v = _s(v)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", v[:10]) and len(v) >= 10:
        return "day"
    if re.fullmatch(r"\d{4}-\d{2}", v):
        return "month"
    if re.fullmatch(r"\d{4}", v):
        return "year"
    return ""


def usable(v: str) -> str:
    """The date at month or day precision, else ''."""
    v = _s(v)
    p = precision(v)
    return v[:10] if p == "day" else v if p == "month" else ""


def floor(v: str) -> date | None:
    v = usable(v)
    if not v:
        return None
    try:
        return date.fromisoformat(v if len(v) == 10 else v + "-01")
    except ValueError:
        return None


def same_month(a: str, b: str) -> bool:
    return bool(a) and bool(b) and a[:7] == b[:7]


def pick(a: str, b: str) -> str:
    """Of two agreeing dates: the more precise when they share a month, else
    the earlier."""
    if same_month(a, b) and len(a) != len(b):
        return a if len(a) > len(b) else b
    return a if floor(a) <= floor(b) else b


# ── Building the dates ──────────────────────────────────────────────────────

def load_resolutions(path: Path = RESOLUTIONS_PATH) -> dict[str, dict]:
    """Per key, the latest agreed value of each part (a later row may fill a
    part an earlier row left blank, or replace it)."""
    out: dict[str, dict] = {}
    for r in read_csv(path):
        cur = out.setdefault(r["key"], {})
        if usable(r.get("proposed_date", "")):
            cur.update({"proposed_date": r["proposed_date"], "proposed_url": r.get("proposed_url", "")})
        if usable(r.get("decision_date", "")) or r.get("decision_status") == "pending":
            cur.update({"decision_status": r.get("decision_status", ""), "decision_date": r.get("decision_date", ""),
                        "decision_url": r.get("decision_url", ""), "decision_event": r.get("decision_event", ""),
                        "checked_on": r.get("checked_on", "")})
    return out


def settle(dec: str, res: dict, direction: str, outcome: str, cfg: dict) -> tuple[bool, str, str]:
    """(the reading replaces the published decision date, note, flag) for a
    project that has both. A replaced date is kept beside the project, and
    reading_replaces_record false in the config puts every one back."""
    read, event = usable(res["decision_date"]), res.get("decision_event", "")
    if abs((floor(dec) - floor(read)).days) <= cfg["decision_conflict_days"]:
        return False, "", ""
    if res.get("decision_status") != direction:
        return False, "", (f"a reading found the project {res.get('decision_status')} on {read}; the record says "
                           f"{outcome} on {dec}")
    if event in cfg["later_stage_events"] and floor(read) > floor(dec):
        return False, f"kept the record's date {dec}: the reading's {read} is a later stage ({event})", ""
    if not cfg["reading_replaces_record"]:
        return False, "", f"the record's decision date {dec} and a reading's {read} differ"
    checked = f", checked on {res['checked_on']}" if res.get("checked_on") else ""
    return True, f"two readings agreed on {read} ({event or 'no event given'}{checked}); the record gave {dec}", ""


def build(projects: list[dict], matches: list[dict], resolutions: dict[str, dict]) -> list[dict]:
    cfg = load_config()
    strong = {}
    for m in matches:
        if _s(m.get("match")) == "strong":
            strong[_s(m.get("id"))] = m
    rows = []
    for p in projects:
        pid = _s(p.get("id"))
        m = strong.get(pid, {})
        res = resolutions.get(pid, {})
        outcome = _s(p.get("outcome"))
        flags = []
        # proposed: the earliest of the queue request and the agreed reading
        cands = []
        if usable(m.get("first_request_date", "")):
            cands.append((floor(m["first_request_date"]), usable(m["first_request_date"]), "queue_request", ""))
        if usable(res.get("proposed_date", "")):
            cands.append((floor(res["proposed_date"]), usable(res["proposed_date"]), "reading",
                          res.get("proposed_url", "")))
        cands.sort(key=lambda c: c[0])
        prop = cands[0] if cands else (None, "", "", "")
        # decision: the published resolution date, else an agreed reading that
        # names the published outcome's direction
        direction = DIRECTION.get(outcome, "")
        dec, basis, url, note, kept = "", "", "", "", ("", "")
        if direction and usable(p.get("resolution_date", "")):
            dec, basis, url = usable(p["resolution_date"]), "record", _s(p.get("resolution_url"))
        elif direction and usable(res.get("decision_date", "")):
            if res.get("decision_status") == direction:
                dec, basis, url = usable(res["decision_date"]), "reading", res.get("decision_url", "")
            else:
                flags.append(f"a reading found a {res.get('decision_status')} decision; the record says {outcome}")
        if direction and basis == "record" and usable(res.get("decision_date", "")):
            replaces, note, conflict = settle(dec, res, direction, outcome, cfg)
            if conflict:
                flags.append(conflict)
            if replaces:
                kept = (dec, url)
                dec, basis, url = usable(res["decision_date"]), "reading", res.get("decision_url", "")
        if prop[0] and dec and floor(dec) < prop[0]:
            flags.append("decision before proposal")
        rows.append({
            "id": pid, "source_record_id": _s(p.get("source_record_id")), "state": _s(p.get("state")),
            "county_fips": _s(p.get("county_fips")), "project_name": _s(p.get("project_name")),
            "technology": _s(p.get("technology")), "outcome": outcome,
            "proposed_date": prop[1], "proposed_precision": precision(prop[1]), "proposed_basis": prop[2],
            "proposed_url": prop[3],
            "decision_date": dec, "decision_precision": precision(dec), "decision_basis": basis, "decision_url": url,
            "queue_first_request_date": _s(m.get("first_request_date")),
            "queue_last_withdrawn_date": _s(m.get("last_withdrawn_date")),
            "queue_first_operational_date": _s(m.get("first_operational_date")),
            "flag": "; ".join(flags),
            "record_decision_date": kept[0], "record_decision_url": kept[1], "decision_note": note,
        })
    rows.sort(key=lambda r: (r["state"], r["project_name"], r["id"]))
    return rows


def needs(r: dict) -> list[str]:
    out = []
    if not r["proposed_date"]:
        out.append("proposed")
    if DIRECTION.get(r["outcome"]) and not r["decision_date"]:
        out.append("decision")
    return out


def worklist(rows: list[dict], projects: list[dict]) -> list[dict]:
    """Decided projects first (confirmed before unverified, both dates missing
    before one), then the rest; a flagged project goes to the top of its
    group so a fresh reading can settle it."""
    by = {_s(p.get("id")): p for p in projects}
    rank_outcome = {"blocked_confirmed": 0, "advanced_confirmed": 0, "restricted_conditional": 0,
                    "blocked_unverified": 1, "advanced_unverified": 1}
    out = []
    for r in rows:
        n = needs(r)
        if not n:
            continue
        p = by.get(r["id"], {})
        out.append({"key": r["id"], "source_record_id": r["source_record_id"], "state": r["state"],
                    "county": _s(p.get("county")), "project_name": r["project_name"],
                    "technology": r["technology"], "outcome": r["outcome"], "needs": ";".join(n),
                    "_sort": (rank_outcome.get(r["outcome"], 2), -len(n), r["state"], r["project_name"])})
    out.sort(key=lambda w: w.pop("_sort"))
    for i, w in enumerate(out, 1):
        w["rank"] = i
    return out


def coverage(rows: list[dict]) -> dict:
    decided = [r for r in rows if DIRECTION.get(r["outcome"])]
    confirmed = [r for r in decided if r["outcome"].endswith("_confirmed") or r["outcome"] == "restricted_conditional"]
    both = [r for r in confirmed if r["proposed_date"] and r["decision_date"] and "decision before" not in r["flag"]]
    return {
        "projects": len(rows),
        "proposed": sum(1 for r in rows if r["proposed_date"]),
        "decided": len(decided),
        "decided_with_decision_date": sum(1 for r in decided if r["decision_date"]),
        "confirmed_decided": len(confirmed),
        "confirmed_with_both": len(both),
        "proposed_by_basis": dict(Counter(r["proposed_basis"] for r in rows if r["proposed_basis"])),
        "decision_by_basis": dict(Counter(r["decision_basis"] for r in rows if r["decision_basis"])),
        "replaced": sum(1 for r in rows if r["record_decision_date"]),
        "flagged": sum(1 for r in rows if r["flag"]),
    }


def _pct(k: int, n: int) -> str:
    return f"{k} of {n} ({100 * k / n:.0f}%)" if n else "0 of 0"


def report(rows: list[dict], n_resolutions: int, todo: int) -> str:
    c = coverage(rows)
    lines = [
        "# Project dates",
        "",
        "Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.",
        "",
        f"- Contested projects with a proposal date (month or day): {_pct(c['proposed'], c['projects'])}. "
        f"Basis: {', '.join(f'{k} {v}' for k, v in sorted(c['proposed_by_basis'].items())) or 'none'}.",
        f"- Decided projects with a decision date (month or day): "
        f"{_pct(c['decided_with_decision_date'], c['decided'])}. "
        f"Basis: {', '.join(f'{k} {v}' for k, v in sorted(c['decision_by_basis'].items())) or 'none'}.",
        f"- Confirmed decided projects with both dates in order: {_pct(c['confirmed_with_both'], c['confirmed_decided'])}.",
        f"- Published decision dates replaced by a date two readings agreed on: {c['replaced']} "
        f"(the published date is kept in `record_decision_date`).",
        f"- Projects flagged for a fresh reading: {c['flagged']}.",
        f"- Agreed readings in data/review/project_date_resolutions.csv: {n_resolutions}; "
        f"projects still missing a date: {todo}.",
        "",
        "| Outcome | Projects | Proposal date | Decision date | Both |",
        "|---|---:|---:|---:|---:|",
    ]
    for outcome, n in sorted(Counter(r["outcome"] for r in rows).items()):
        sub = [r for r in rows if r["outcome"] == outcome]
        lines.append(f"| {outcome} | {n} | {sum(1 for r in sub if r['proposed_date'])} | "
                     f"{sum(1 for r in sub if r['decision_date'])} | "
                     f"{sum(1 for r in sub if r['proposed_date'] and r['decision_date'])} |")
    lines += ["", "A proposal date is a date by which the project was public; a model reads only conditions "
              "known before it. A queue withdrawal or operation date is a bound, never a decision date."]
    return "\n".join(lines) + "\n"


# ── The reading: batch, card, check, reconcile, apply ──────────────────────

def batch(today: date, n: int | None = None) -> list[str]:
    cfg = load_config()
    recent = {r["key"] for r in read_csv(LOG_PATH) if r.get("queue") == QUEUE and r.get("date", "")
              and (today - date.fromisoformat(r["date"][:10])).days < cfg["skip_days"]}
    return [w["key"] for w in read_csv(WORKLIST_PATH) if w["key"] not in recent][: n or cfg["per_run"]]


def card(key: str, projects: list[dict] | None = None) -> dict:
    """What the drafter gets, and the blind-reviewer too: the project as
    published, which dates are missing, and the interconnection request
    dates already known. Never a reading."""
    cfg = load_config()
    projects = read_csv(PROJECTS_PATH) if projects is None else projects
    p = next((x for x in projects if _s(x.get("id")) == key), None)
    if p is None:
        raise SystemExit(f"{key}: no contested project has this id")
    row = next((r for r in read_csv(OUT_PATH) if r["id"] == key), None) if OUT_PATH.exists() else None
    row = row or build([p], read_csv(MATCHES_PATH), {})[0]
    expect = {k: "" for k in PACKET_KEYS}
    expect.update({"packet": "draft", "queue": QUEUE, "key": key, "attempts": []})
    return {"queue": QUEUE, "key": key, "project": {k: _s(p.get(k)) for k in CARD_PROJECT},
            "needs": needs(row) or ["proposed", "decision"],
            "known": {"queue_first_request_date": row["queue_first_request_date"],
                      "queue_last_withdrawn_date": row["queue_last_withdrawn_date"],
                      "queue_first_operational_date": row["queue_first_operational_date"]},
            "rules": "docs/project_dates.md, section 'Reading'",
            "proposed_events": cfg["proposed_events"], "decision_events": cfg["decision_events"],
            "decision_statuses": cfg["decision_statuses"], "source_kinds": cfg["source_kinds"],
            "expect": expect}


def _part_errors(packet: dict, part: str, cfg: dict) -> list[str]:
    g = {k: packet[f"{part}_{k}"] for k in PART_KEYS}
    if not g["date"]:
        return [f"{part}_{k}: blank when {part}_date is blank" for k in PART_KEYS if g[k] and k != "event"][:1]
    errs = []
    if not _DATE.fullmatch(str(g["date"])) or floor(g["date"]) is None:
        errs.append(f"{part}_date: YYYY-MM or YYYY-MM-DD (a bare year is not a date here)")
    elif floor(g["date"]) > date.fromisoformat(str(packet["date"])[:10] or date.today().isoformat()):
        errs.append(f"{part}_date: after the reading")
    events = cfg["proposed_events"] if part == "proposed" else cfg["decision_events"]
    if g["event"] not in events:
        errs.append(f"{part}_event: one of {events}")
    if not str(g["url"]).startswith("http") or not g["quote"]:
        errs.append(f"{part}: a date needs the url it was read at and the quote that gives it")
    if g["access"] not in ("opened", "archived"):
        errs.append(f"{part}_access: opened | archived (search-result text is not a reading)")
    if g["access"] == "archived" and not g["archived_url"]:
        errs.append(f"{part}_archived_url is required when access is archived")
    if g["source_kind"] not in cfg["source_kinds"]:
        errs.append(f"{part}_source_kind: one of {cfg['source_kinds']} (never a tracker)")
    return errs


def check(packet: dict) -> list[str]:
    cfg = load_config()
    errs = [f"missing {k}" for k in PACKET_KEYS if k not in packet]
    if errs:
        return errs
    if packet["packet"] not in ("draft", "review") or packet["queue"] != QUEUE:
        errs.append(f"packet must be draft or review, queue {QUEUE}")
    if not re.match(r"^agent:(outcome-reader|blind-reviewer)-\d+ ", str(packet["agent"])):
        errs.append("agent: agent:outcome-reader-<n> (...) or agent:blind-reviewer-<n> (...)")
    if packet["result"] not in ("read", "not_read", "nothing_found"):
        errs.append("result: read | not_read | nothing_found")
    if packet["result"] == "read":
        if not (packet["proposed_date"] or packet["decision_date"] or packet["decision_status"] == "pending"):
            errs.append("a reading gives a proposed_date, a decision_date or decision_status pending")
        errs += _part_errors(packet, "proposed", cfg) + _part_errors(packet, "decision", cfg)
        st = packet["decision_status"]
        if st not in cfg["decision_statuses"]:
            errs.append(f"decision_status: one of {cfg['decision_statuses']}")
        if packet["decision_date"] and st in ("pending", "unclear"):
            errs.append("a decision_date needs decision_status blocked, advanced or restricted")
        a, b = floor(packet["proposed_date"]), floor(packet["decision_date"])
        if a and b and b < a and not same_month(packet["proposed_date"], packet["decision_date"]):
            errs.append("decision_date is before proposed_date")
    elif not packet["attempts"]:
        errs.append("a packet with no reading lists every attempt")
    for k in ("note", "proposed_quote", "decision_quote"):
        if EMDASH in str(packet.get(k, "")):
            errs.append(f"{k}: no em dash")
    return errs


def _clean(text: str, limit: int) -> str:
    t = re.sub(r"\s+", " ", str(text or "")).strip()
    return t if len(t) <= limit else t[: limit - 3].rstrip() + "..."


def reconcile(draft: dict, review: dict, today: str) -> tuple[dict | None, list[str]]:
    """(resolution row or None, disagreements). A row holds only the parts
    both readings agree on; disagreements on the other part are returned too."""
    cfg = load_config()
    problems = check(draft) + check(review)
    if problems:
        return None, problems
    if draft["key"] != review["key"]:
        return None, ["draft and review are about different projects"]
    drafter, reviewer = draft["agent"].split(" (")[0], review["agent"].split(" (")[0]
    if drafter == reviewer:
        return None, ["the drafter and the reviewer are the same agent"]
    if draft["result"] != "read" or review["result"] != "read":
        return None, ["both readings must have read a document"]
    row = {k: "" for k in RESOLUTION_FIELDS}
    differ, agreed = [], []
    dp, rp = draft["proposed_date"], review["proposed_date"]
    if dp and rp:
        if abs((floor(dp) - floor(rp)).days) <= cfg["proposed_tolerance_days"]:
            src = draft if pick(dp, rp) == dp else review
            row.update({"proposed_date": src["proposed_date"], "proposed_event": src["proposed_event"],
                        "proposed_url": src["proposed_url"], "proposed_access": src["proposed_access"],
                        "proposed_archived_url": src["proposed_archived_url"]})
            agreed.append("proposed")
        else:
            differ.append(f"proposed_date: draft {dp}, review {rp}")
    elif dp or rp:
        differ.append(f"proposed_date: draft {dp or 'none'}, review {rp or 'none'}")
    ds, rs = draft["decision_status"], review["decision_status"]
    dd, rd = draft["decision_date"], review["decision_date"]
    if ds != rs:
        differ.append(f"decision_status: draft {ds}, review {rs}")
    elif ds == "pending":
        row["decision_status"] = "pending"
        agreed.append("decision (pending)")
    elif dd and rd:
        if abs((floor(dd) - floor(rd)).days) <= cfg["decision_tolerance_days"]:
            src = draft if pick(dd, rd) == dd else review
            row.update({"decision_status": ds, "decision_date": src["decision_date"],
                        "decision_event": src["decision_event"], "decision_url": src["decision_url"],
                        "decision_access": src["decision_access"],
                        "decision_archived_url": src["decision_archived_url"]})
            agreed.append("decision")
        else:
            differ.append(f"decision_date: draft {dd}, review {rd}")
    elif dd or rd:
        differ.append(f"decision_date: draft {dd or 'none'}, review {rd or 'none'}")
    if not agreed:
        return None, differ or ["the readings agree on no date"]
    p = next((x for x in read_csv(PROJECTS_PATH) if _s(x.get("id")) == draft["key"]), {})
    quotes = " ".join(f"{part} ({draft[part + '_date']}): {_clean(draft[part + '_quote'], 300)}"
                      for part in ("proposed", "decision") if draft[part + "_date"])
    row.update({"key": draft["key"], "project_name": _s(p.get("project_name")),
                "evidence_note": _clean(f"Drafted by {draft['agent']}; reviewed by {review['agent']}: agreed on "
                                        f"{', '.join(agreed)}. " + (f"Not agreed: {'; '.join(differ)}. " if differ else "")
                                        + f"{_clean(draft['note'], 500)} Review: {_clean(review['note'], 300)} "
                                        f"Quotes: {quotes}", 1800),
                "reviewer": f"{drafter} + {reviewer}", "checked_on": today})
    return row, differ


def _append(path: Path, row: dict, fields: list[str]) -> None:
    exists = path.exists() and path.stat().st_size > 0
    with path.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", extrasaction="raise")
        if not exists:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in fields})


def _log(row: dict) -> None:
    """The verification_log.csv line on stdout; the session appends it."""
    csv.DictWriter(sys.stdout, fieldnames=["date", "queue", "key", "outcome", "note"],
                   lineterminator="\n").writerow(row)


def run(write: bool = True) -> str:
    projects = read_csv(PROJECTS_PATH)
    res = load_resolutions()
    rows = build(projects, read_csv(MATCHES_PATH), res)
    todo = worklist(rows, projects)
    text = report(rows, sum(1 for _ in read_csv(RESOLUTIONS_PATH)), len(todo))
    if write:
        write_csv(OUT_PATH, rows, FIELDS)
        write_csv(WORKLIST_PATH, todo, WORKLIST_FIELDS)
        REPORT_PATH.write_text(text, encoding="utf-8")
    return text


def selftest() -> int:
    projects = [
        {"id": "con_a", "source_record_id": "A", "state": "IA", "project_name": "A Wind", "technology": "wind",
         "outcome": "blocked_confirmed", "resolution_date": "2021-03-04", "resolution_url": "https://x/a"},
        {"id": "con_b", "source_record_id": "B", "state": "IA", "project_name": "B Solar", "technology": "solar",
         "outcome": "advanced_confirmed", "resolution_date": "2020"},
        {"id": "con_c", "source_record_id": "C", "state": "IA", "project_name": "C Solar", "technology": "solar",
         "outcome": "pending", "resolution_date": ""},
    ]
    matches = [{"id": "con_a", "match": "strong", "first_request_date": "2019-05-01"},
               {"id": "con_b", "match": "possible", "first_request_date": "2017-01-01"}]
    res = {"con_a": {"proposed_date": "2018-11", "proposed_url": "https://x/p"},
           "con_b": {"decision_status": "advanced", "decision_date": "2020-06-02", "decision_url": "https://x/d"}}
    rows = {r["id"]: r for r in build(projects, matches, res)}
    a, b, c = rows["con_a"], rows["con_b"], rows["con_c"]
    assert a["proposed_date"] == "2018-11" and a["proposed_basis"] == "reading"      # earlier than the queue
    assert a["decision_date"] == "2021-03-04" and a["decision_basis"] == "record"
    assert b["proposed_date"] == "" and b["decision_basis"] == "reading"              # possible match: no date
    assert needs(c) == ["proposed"] and needs(b) == ["proposed"] and not needs(a)
    assert pick("2020-06", "2020-06-15") == "2020-06-15" and pick("2020-05-30", "2020-06-02") == "2020-05-30"
    assert usable("2020") == "" and usable("2020-01-01T00:00") == "2020-01-01"
    print("project_dates selftest: ok")
    return 0


def main(argv: list[str] | None = None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    if argv == ["--selftest"]:
        return selftest()
    if not argv:
        print(run(), end="")
        return 0
    cmd, rest = argv[0], argv[1:]
    if cmd == "batch" and len(rest) <= 1:
        print("\n".join(batch(date.today(), int(rest[0]) if rest else None)))
        return 0
    if cmd == "card" and len(rest) == 1:
        print(json.dumps(card(rest[0]), indent=2, ensure_ascii=False))
        return 0
    if cmd == "check" and len(rest) == 1:
        errs = check(json.loads(Path(rest[0]).read_text(encoding="utf-8")))
        for e in errs:
            print(f"{rest[0]}: {e}")
        return 1 if errs else 0
    if cmd in ("reconcile", "apply") and len(rest) == 2:
        d, r = (json.loads(Path(x).read_text(encoding="utf-8")) for x in rest)
        today = date.today().isoformat()
        row, differ = reconcile(d, r, today)
        for x in differ:
            print(f"disputed: {x}", file=sys.stderr)
        if cmd == "reconcile":
            if row:
                csv.DictWriter(sys.stdout, fieldnames=RESOLUTION_FIELDS, lineterminator="\n").writerow(row)
            return 0 if row else 1
        if row is None:
            if d.get("key") == r.get("key"):
                kind = "disputed" if d.get("result") == r.get("result") == "read" else (
                    d.get("result") if d.get("result") != "read" else r.get("result"))
                _log({"date": today, "queue": QUEUE, "key": d["key"], "outcome": kind,
                      "note": _clean("; ".join(differ) + f"; signed {d.get('agent', '')} + {r.get('agent', '')}.", 900)})
            return 1
        _append(RESOLUTIONS_PATH, row, RESOLUTION_FIELDS)
        parts = [f"proposed {row['proposed_date']}" if row["proposed_date"] else "",
                 f"decision {row['decision_status']} {row['decision_date']}".strip() if row["decision_status"] else ""]
        _log({"date": today, "queue": QUEUE, "key": row["key"], "outcome": "written",
              "note": _clean(f"{'; '.join(x for x in parts if x)}"
                             + (f"; not agreed: {'; '.join(differ)}" if differ else "")
                             + f"; signed {row['reviewer']}.", 900)})
        print(f"written {row['key']}: {'; '.join(x for x in parts if x)}", file=sys.stderr)
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
