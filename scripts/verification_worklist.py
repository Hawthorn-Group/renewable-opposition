#!/usr/bin/env python3
"""Ranked worklists of what to verify next, rebuilt from data/processed/.

Writes
  data/review/outcome_worklist.csv       contested projects whose outcome is not
                                         confirmed, most consequential first,
                                         and old approvals with nothing built
  data/review/restriction_worklist.csv   restriction instruments with no primary
                                         source, weakest evidence first

Each row says what evidence would settle it and gives a search query to start
from. A reviewer records the answer in data/review/outcome_resolutions.csv or
data/review/restriction_sources.csv (see resolutions.py); the next build
applies it and the item drops off these lists once its access is opened or
archived. A row seen only as search-index text (access snippet) stays on the
list, with its URL in located_url, because the source still has to be read.
Nothing here edits a record.

Ranking
  Outcomes      blocked_unverified, then advanced_unverified, then needs_review,
                then approval_check, then pending. A blocked or advanced claim is what a reader
                quotes, so it is checked first. Inside a tier, litigated projects
                first, then the oldest event (an old pending project has most
                likely been decided since).
  Restrictions  compiled_flagged (Moratorium Nation [VERIFY] tags), then
                compiled_record, then report_citation (Sabin). Inside a tier,
                renewables_only before multi-sector, higher severity first,
                then active before extended before pending. NREL rows are
                compiled_flagged, so they come first, most severe first.

Old approvals (approval_check; after data-centers' approval_lapse_audit.py)
  A permit usually runs out when nothing is built in time, and the record
  goes on saying "advanced". A project is listed when its approval was
  confirmed more than APPROVAL_DAYS ago, no plant inventory shows it
  operating or under construction, and the evidence note on file does not say
  so either. It leaves the list for APPROVAL_DAYS once a reading has been
  logged; readings before APPROVAL_ASKED did not ask this question. Power
  lines are left out: no inventory here would show one as built.

flags (restrictions) says why an item needs a closer look: an NREL row whose
values disagree with a Sabin, Moratorium Nation or queue row for the same
jurisdiction (conflicts_with), and an NREL row whose features the accuracy
sample contradicted or could not check (data/review/nrel_sample_review.csv).

Currency and age (adapted from pricephillips/data-center-map
stale_pending_audit.py and status_resolution.py; copied in spirit, not
imported). A record goes wrong by sitting still, so each list also says how
long an item has been in its current state and whether its own text already
reports the decision:
  Restrictions  an instrument past its own end date with no confirmed
                extension (classify.currency lapsed_unconfirmed) is listed
                first of all, whatever its tier, and stays listed even after
                a primary-source check made before the end date, because the
                question is new: was it extended? A pending instrument whose
                status_as_of is more than STALE_PENDING_DAYS old is flagged
                stale: a vote follows a proposal within weeks to months, so
                an old "pending" has most likely been decided.
  County impact (restrictions; after data-center-map's label_moving rank):
                re-verifying some instruments would change what a county
                shows, and those come first within their group. county_impact
                is sole_severe when the instrument is the only severe
                renewables-only instrument in one of its counties (settling
                it moves the county between severe and not), sole_record when
                it is the only restriction of any kind there, else blank.
  Sibling source (restrictions): when another instrument for the same
                jurisdiction and technology (any source family) is verified
                against a primary source, that document almost certainly
                covers this one too. Its URL goes in located_url when the
                row has none, and flags says which instrument holds it. A
                town, city or township matches only within its own county. A
                lead for the reviewer: the row stays unverified until someone
                reads the document against it.
  Outcomes      age_days counts from the latest date in event_date_text (the
                end of its precision, so "2023" is measured from 2023-12-31).
                A pending project older than STALE_OUTCOME_DAYS is flagged
                recheck=overdue. decision_language lists the words in the
                row's own text that state a completed decision (approved,
                denied, withdrawn) when no word in the text says the step was
                not final (proposed, hearing, appeal, lawsuit); such a row is
                cheap to settle and sorts first within its tier. Both are
                leads for a reviewer; neither changes a record.

  Later news    later_news lists headlines live intake stored after the
                record's own date (scripts/later_news.py): a project that is
                pending or needs review, a rule that is pending or past its
                end date, or a rule in force that a headline says was lifted
                or extended. Such a row comes first in its list, and the
                newest headline's address goes in located_url when the row
                has none. A headline is a place to look, never evidence.

  Dated         when two readings of a project's dates already agreed on a
  decisions     decision (data/review/project_date_resolutions.csv), the
                document they opened goes in located_url when the row has
                none. They were asked when the project was decided, not
                whether the decision still stands, so the outcome is read
                again before the record changes.

Usage
  python scripts/verification_worklist.py
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from classify import latest_date  # noqa: E402
from common import (  # noqa: E402
    PROCESSED_DIR, REVIEW_DIR, ROOT, STATE_NAMES, jurisdiction_key, jurisdiction_kind, read_csv, write_csv,
)
from later_news import headlines, later_news  # noqa: E402
from resolutions import record_key  # noqa: E402

OUTCOME_WORKLIST = REVIEW_DIR / "outcome_worklist.csv"
VERIFICATION_LOG = REVIEW_DIR / "verification_log.csv"
RESTRICTION_WORKLIST = REVIEW_DIR / "restriction_worklist.csv"
PROJECT_DATES = REVIEW_DIR / "project_date_resolutions.csv"
QUEUE_MATCHES = ROOT / "data" / "reference" / "queue_matches.csv"

OUTCOME_TIERS = ("blocked_unverified", "advanced_unverified", "needs_review", "approval_check", "pending")
WHAT_CONFIRMS = {
    "blocked_unverified": "Withdrawal or cancellation notice, permit or zoning denial, "
                          "or interconnection queue withdrawal",
    "advanced_unverified": "Permit or zoning approval, construction start, or commercial "
                           "operation (EIA-860, utility or developer announcement)",
    "needs_review": "The project's current status from county records or recent coverage",
    "approval_check": "What happened after the approval: construction, operation, an extension, "
                      "a withdrawal, or a permit that ran out",
    "pending": "Any decision since the event date: approval, denial or withdrawal",
}
EVIDENCE_TIERS = ("compiled_flagged", "compiled_record", "report_citation")
# How long a "pending" may sit before the list says to look again. The
# data-center-map thresholds: a moratorium vote follows its proposal within
# 120 days; anything else defaults to a year.
STALE_PENDING_DAYS = 120
STALE_OUTCOME_DAYS = 365
APPROVAL_DAYS = 365
APPROVAL_ASKED = date(2026, 12, 27)
BUILT_STATUS = ("operating", "under_construction")
# Words in an evidence note that say the project was built or is being built.
# "not under construction" and "does not say the site is operating" are not.
BUILT = re.compile(
    r"\b(commercial operation|began operat\w+|in operation|operating (since|month|turbine|\d)|fully operational|"
    r"energized|construction (began|started|is complete)|finished building|installation was completed|"
    r"operating (tab|sheet): plant id|plant \d+ [^.]{0,40}under construction)|"
    r"\((OP|U)\) (operating|under construction)", re.I)
LAPSED = "lapsed_unconfirmed"
DECIDED = ("blocked", "advanced", "restricted")
IMPACT_RANK = {"sole_severe": 0, "sole_record": 1, "": 2}
SEVERE = 3
# A completed decision stated in the past tense, and the words that mean the
# step was not final (or that the decision is being contested).
DECISION = re.compile(
    r"\b(approved|adopted|enacted|denied|rejected|withdrawn|withdrew|cancell?ed|abandoned|dismissed|granted|"
    r"upheld|overturned|unanimously (approved|adopted|voted|rejected|denied)|voted (down|to approve|to deny|"
    r"to reject))\b", re.I)
NOT_FINAL = re.compile(
    r"\b(initial|first reading|preliminary|tentative(ly)?|consider(s|ing)?|weigh(s|ing)?|to vote|will vote|"
    r"set to|plans? to|propos(e|es|ed|al)|draft(s|ing)?|move[sd]? toward|towards?|hearing|could|may|seeks?|"
    r"push(es)? for|calls? for|urge[sd]?|asks?|appeal(s|ed|ing)?|pending|lawsuit|sue[sd]?|suit|"
    r"challeng(e|es|ed|ing)|petition(s|ed)?|intervene[sd]?|remand(s|ed)?)\b", re.I)
# "May 2024" or "May 7" is a date, not the modal verb NOT_FINAL looks for.
_MAY_DATE = re.compile(r"\bMay\s+(?=\d)")
STATUS_ORDER = {"active": 0, "extended": 1, "pending": 2}
TECH_WORDS = {"solar": "solar", "wind": "wind", "battery_storage": "battery storage"}

OUTCOME_FIELDS = ["priority", "tier", "source_record_id", "state", "county", "municipality",
                  "project_name", "technology", "outcome", "event_date_text", "age_days", "recheck",
                  "decision_language", "has_litigation",
                  "what_would_confirm", "located_url", "search_query", "facility_status",
                  "facility_conflict", "queue_conflict", "later_news"]
RESTRICTION_FIELDS = ["priority", "tier", "instrument_id", "state", "jurisdiction",
                      "jurisdiction_type", "scope", "county_impact", "technologies", "status", "currency",
                      "status_as_of",
                      "severity_score", "date_enacted_iso", "current_end_date_iso", "legal_basis",
                      "located_url", "search_query", "flags", "later_news"]


def _s(v) -> str:
    return "" if v is None else str(v).strip()


def _year(text: str) -> int:
    m = re.search(r"(19|20)\d{2}", text or "")
    return int(m.group(0)) if m else 9999


def _techs(value: str) -> list[str]:
    return [t for t in _s(value).split(";") if t]


def _state_name(code: str) -> str:
    return STATE_NAMES.get(code, code)


def age_days(text: str, today: date) -> int | None:
    when = latest_date(text)
    return (today - when).days if when else None


def decision_language(text: str) -> str:
    """The decision words a text states, or "" when it also says the step was
    not final (or when it states none)."""
    text = _MAY_DATE.sub(" ", text or "")
    if NOT_FINAL.search(text):
        return ""
    words = sorted({m.group(0).lower() for m in DECISION.finditer(text or "")})
    return "; ".join(words)


def _row_text(row: dict) -> str:
    return " ".join(_s(row.get(f)) for f in ("description", "long_description", "notes"))


def approval_checks(projects: list[dict], notes: dict[str, str], log: list[dict], today: date) -> set[str]:
    """Record ids of old confirmed approvals that nothing shows as built and
    that no reading has looked at since the question was first asked."""
    since = max(APPROVAL_ASKED, today - timedelta(days=APPROVAL_DAYS)).isoformat()
    asked = {_s(r.get("key")) for r in log if r.get("queue") == "outcome" and _s(r.get("date")) > since}
    out = set()
    for p in projects:
        rid, when = record_key(p), latest_date(_s(p.get("resolution_date")))
        if (_s(p.get("outcome")) == "advanced_confirmed" and rid not in asked
                and when and (today - when).days > APPROVAL_DAYS
                and _techs(p.get("technology")) not in ([], ["transmission"])
                and _s(p.get("facility_status")) not in BUILT_STATUS and not BUILT.search(notes.get(rid, ""))):
            out.add(rid)
    return out


def dated_decisions(projects: list[dict], readings: list[dict]) -> dict[str, str]:
    """record_key -> the document in which two readings of the project's
    dates agreed on a decision. A reading that found none (pending) names no
    document that could settle the outcome."""
    urls = {_s(r.get("key")): _s(r.get("decision_url")) for r in readings
            if _s(r.get("decision_status")) in DECIDED and _s(r.get("decision_url"))}
    return {record_key(p): urls[_s(p.get("id"))] for p in projects if _s(p.get("id")) in urls}


def outcome_rows(projects: list[dict], resolved: set[str], located: dict[str, str] | None = None,
                 today: date | None = None, queue_conflicts: dict[str, str] | None = None,
                 later: dict[str, dict] | None = None, old_approvals: set[str] | None = None,
                 dated: dict[str, str] | None = None) -> list[dict]:
    """queue_conflicts: record_key -> the conflict scripts/queue_matches.py
    found between a strong queue match and the published outcome.
    old_approvals: the ids approval_checks() returns.
    dated: the documents dated_decisions() returns."""
    today = today or date.today()
    queue_conflicts, later = queue_conflicts or {}, later or {}
    seen, rows = set(), []
    for p in projects:
        rid, outcome = record_key(p), _s(p.get("outcome"))
        old = rid in (old_approvals or ())
        if rid in seen or not old and (outcome not in OUTCOME_TIERS or rid in resolved):
            continue
        tier = "approval_check" if old else outcome
        seen.add(rid)
        tech = " ".join(TECH_WORDS.get(t, t) for t in _techs(p.get("technology")))
        place = _s(p.get("municipality")) or _s(p.get("county"))
        name = _s(p.get("project_name"))
        query = " ".join(x for x in (f'"{name}"' if name else "", tech, place,
                                     _state_name(_s(p.get("state")))) if x)
        age = age_days(_s(p.get("event_date_text")), today)
        overdue = outcome == "pending" and age is not None and age > STALE_OUTCOME_DAYS
        rows.append({
            "tier": tier, "source_record_id": rid, "state": p.get("state"),
            "county": p.get("county"), "municipality": p.get("municipality"),
            "project_name": name, "technology": p.get("technology"), "outcome": outcome,
            "event_date_text": p.get("event_date_text"),
            "age_days": "" if age is None else age,
            "recheck": f"overdue: pending {age} days, past {STALE_OUTCOME_DAYS}" if overdue else "",
            "decision_language": decision_language(_row_text(p)) if outcome in ("pending", "needs_review") else "",
            "has_litigation": p.get("has_litigation"),
            "what_would_confirm": WHAT_CONFIRMS[tier],
            "located_url": (located or {}).get(rid, "") or later.get(rid, {}).get("url", "")
            or ("" if old else (dated or {}).get(rid, "")),
            "search_query": query,
            "facility_status": p.get("facility_status") or "",
            "facility_conflict": p.get("facility_conflict") or "",
            "queue_conflict": queue_conflicts.get(rid, ""),
            "later_news": later.get(rid, {}).get("note", ""),
        })
    # Later news goes first: someone reported on the project since the record
    # was made. Then a plant inventory that contradicts the outcome: its drafted
    # evidence note is in data/review/facility_matches.csv. Then a queue match
    # that does (data/reference/queue_matches.csv): every request withdrawn,
    # or one operating.
    rows.sort(key=lambda r: (not r["later_news"], not r["facility_conflict"], not r["queue_conflict"], OUTCOME_TIERS.index(r["tier"]),
                             not r["decision_language"], _s(r["has_litigation"]) != "yes",
                             _year(_s(r["event_date_text"])), r["state"], r["project_name"]))
    for i, r in enumerate(rows, 1):
        r["priority"] = i
    return rows


def _fips(row: dict) -> list[str]:
    return [f for f in _s(row.get("county_fips_all") or row.get("county_fips")).split(";") if f]


def _severity(row: dict) -> int:
    try:
        return int(row.get("severity_score") or 0)
    except (TypeError, ValueError):
        return 0


def county_impacts(restrictions: list[dict]) -> dict[str, str]:
    """instrument_id -> sole_severe | sole_record | "" over every published
    renewables-only restriction (the map's figure), by county_fips_all."""
    per_county: dict[str, set[str]] = {}
    severe_per_county: dict[str, set[str]] = {}
    severity: dict[str, int] = {}
    counties: dict[str, set[str]] = {}
    for r in restrictions:
        iid = _s(r.get("instrument_id"))
        if not iid or _s(r.get("scope")) != "renewables_only":
            continue
        severity[iid] = max(severity.get(iid, 0), _severity(r))
        for f in _fips(r):
            counties.setdefault(iid, set()).add(f)
            per_county.setdefault(f, set()).add(iid)
    for iid, sev in severity.items():
        if sev >= SEVERE:
            for f in counties.get(iid, ()):
                severe_per_county.setdefault(f, set()).add(iid)
    out: dict[str, str] = {}
    for iid, fs in counties.items():
        if severity[iid] >= SEVERE and any(len(severe_per_county.get(f, ())) == 1 for f in fs):
            out[iid] = "sole_severe"
        elif any(len(per_county.get(f, ())) == 1 for f in fs):
            out[iid] = "sole_record"
        else:
            out[iid] = ""
    return out


def _place_keys(row: dict) -> set[tuple]:
    """The places a row can match on. A municipality's name repeats within a
    state (Pennsylvania has a Jackson Township in many counties), so it gets
    one key per county it lies in, and none when its county is unknown. A
    county's or state's own name is unique, so it needs no county code."""
    kind = jurisdiction_kind(_s(row.get("jurisdiction_type")))
    try:
        key = (jurisdiction_key(_s(row.get("state")), kind, _s(row.get("jurisdiction"))), _s(row.get("technology")))
    except ValueError:
        return set()
    return {(*key, f) for f in _fips(row)} if kind == "municipal" else {(*key, "")}


def sibling_sources(restrictions: list[dict]) -> dict[str, tuple[str, str]]:
    """instrument_id -> (sibling instrument_id, its primary_source_url) for
    every unverified instrument that shares jurisdiction (a municipality within
    its county) and technology with a verified one from another instrument."""
    held: dict[tuple, tuple[str, str]] = {}
    for r in restrictions:
        if _s(r.get("verification")) == "verified" and _s(r.get("primary_source_url")):
            for key in _place_keys(r):
                held.setdefault(key, (_s(r.get("instrument_id")), _s(r.get("primary_source_url"))))
    out: dict[str, tuple[str, str]] = {}
    for r in restrictions:
        iid = _s(r.get("instrument_id"))
        if _s(r.get("verification")) == "verified":
            continue
        for key in sorted(_place_keys(r)):
            if key in held and held[key][0] != iid:
                out.setdefault(iid, held[key])
    return out


def restriction_rows(restrictions: list[dict], checked: set[str],
                     located: dict[str, str] | None = None, sample: dict[str, list[str]] | None = None,
                     today: date | None = None, later: dict[str, dict] | None = None) -> list[dict]:
    today, later = today or date.today(), later or {}
    impact = county_impacts(restrictions)
    siblings = sibling_sources(restrictions)
    inst: dict[str, dict] = {}
    for r in restrictions:
        iid = _s(r.get("instrument_id"))
        lapsed = _s(r.get("currency")) == LAPSED
        # A lapsed instrument is listed whatever its evidence and whether or
        # not it was checked before: the question (was it extended?) is new.
        # So is one with later news.
        if not iid or (not lapsed and iid not in later and (iid in checked or _s(r.get("evidence_level")) not in EVIDENCE_TIERS)):
            continue
        cur = inst.setdefault(iid, {**r, "_techs": set()})
        cur["_techs"].update(_techs(r.get("technology")))
    rows = []
    for iid, r in inst.items():
        techs = sorted(r["_techs"])
        currency, as_of = _s(r.get("currency")), _s(r.get("status_as_of"))
        age = age_days(as_of, today) if as_of else None
        stale = _s(r.get("status")) == "pending" and age is not None and age > STALE_PENDING_DAYS
        sibling = siblings.get(iid)
        located_url = (located or {}).get(iid, "") or (sibling[1] if sibling else "") \
            or later.get(iid, {}).get("url", "")
        currency_flags = [
            f"end date {_s(r.get('current_end_date_iso'))} passed with no confirmed extension" if currency == LAPSED
            else "",
            f"pending {age} days (since {as_of}), past {STALE_PENDING_DAYS}" if stale else "",
            f"primary source held by {sibling[0]} (same jurisdiction and technology)" if sibling else "",
        ]
        place = _s(r.get("jurisdiction")) or _s(r.get("county"))
        query = " ".join(x for x in (f'"{place}"' if place else "", _state_name(_s(r.get("state"))),
                                     " OR ".join(TECH_WORDS.get(t, t) for t in techs),
                                     _s(r.get("restriction_type")) or "ordinance") if x)
        rows.append({
            "tier": r.get("evidence_level"), "instrument_id": iid, "state": r.get("state"),
            "jurisdiction": place, "jurisdiction_type": r.get("jurisdiction_type"),
            "scope": r.get("scope"), "county_impact": impact.get(iid, ""),
            "technologies": ";".join(techs), "status": r.get("status"),
            "currency": currency, "status_as_of": as_of,
            "severity_score": r.get("severity_score"),
            "date_enacted_iso": r.get("date_enacted_iso"),
            "current_end_date_iso": r.get("current_end_date_iso"),
            "legal_basis": r.get("legal_basis"), "located_url": located_url,
            "search_query": query,
            "flags": "; ".join(x for x in (
                *currency_flags,
                f"values conflict with {r['conflicts_with']}" if _s(r.get("conflicts_with")) else "",
                *(sample or {}).get(iid, [])) if x),
            "later_news": later.get(iid, {}).get("note", ""),
        })
    rows.sort(key=lambda r: (not r["later_news"], r["currency"] != LAPSED,
                             EVIDENCE_TIERS.index(r["tier"]) if r["tier"] in EVIDENCE_TIERS else len(EVIDENCE_TIERS),
                             _s(r["scope"]) != "renewables_only",
                             IMPACT_RANK.get(r["county_impact"], 2),
                             -int(r["severity_score"] or 0),
                             STATUS_ORDER.get(_s(r["status"]), 9), r["state"], r["jurisdiction"]))
    for i, r in enumerate(rows, 1):
        r["priority"] = i
    return rows


def split_by_access(rows: list[dict], key: str, url: str) -> tuple[set[str], dict[str, str]]:
    """(keys whose source was opened or archived, key -> URL of the ones seen
    only as search-index text). A read source settles the item; a snippet is
    a located lead that still has to be read."""
    read, leads = set(), {}
    for r in rows:
        if _s(r.get("access")) in ("opened", "archived"):
            read.add(_s(r.get(key)))
        else:
            leads[_s(r.get(key))] = _s(r.get(url))
    return read, leads


def main() -> int:
    projects = json.loads((PROCESSED_DIR / "contested_projects.json").read_text(encoding="utf-8"))
    restrictions = json.loads((PROCESSED_DIR / "restrictions.json").read_text(encoding="utf-8"))
    resolved, lead_outcomes = split_by_access(read_csv(REVIEW_DIR / "outcome_resolutions.csv"),
                                              "source_record_id", "evidence_url")
    checked, lead_sources = split_by_access(read_csv(REVIEW_DIR / "restriction_sources.csv"),
                                            "instrument_id", "primary_source_url")
    sample: dict[str, list[str]] = {}
    for r in read_csv(REVIEW_DIR / "nrel_sample_review.csv"):
        if r.get("verdict") in ("contradicts", "unverifiable"):
            sample.setdefault(_s(r.get("instrument_id")), []).append(
                f"NREL sample: {r['feature']} {r['verdict']}")
    queue_conflicts = {record_key(m): _s(m.get("conflict"))
                       for m in read_csv(QUEUE_MATCHES) if m.get("match") == "strong" and _s(m.get("conflict"))}
    project_news, rule_news = later_news(projects, restrictions, headlines())
    notes = {_s(r.get("source_record_id")): _s(r.get("evidence_note"))
             for r in read_csv(REVIEW_DIR / "outcome_resolutions.csv")}
    outcomes = outcome_rows(projects, resolved, lead_outcomes, queue_conflicts=queue_conflicts, later=project_news,
                            old_approvals=approval_checks(projects, notes, read_csv(VERIFICATION_LOG), date.today()),
                            dated=dated_decisions(projects, read_csv(PROJECT_DATES)))
    restr = restriction_rows(restrictions, checked, lead_sources, sample, later=rule_news)
    write_csv(OUTCOME_WORKLIST, outcomes, OUTCOME_FIELDS)
    write_csv(RESTRICTION_WORKLIST, restr, RESTRICTION_FIELDS)
    print(f"verification_worklist: {len(outcomes)} outcomes, {len(restr)} restriction instruments; later news on "
          f"{len(project_news)} projects and {len(rule_news)} rules")
    return 0


if __name__ == "__main__":
    sys.exit(main())
