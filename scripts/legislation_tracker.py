"""The renewables legislation tracker: one published row per state bill on solar, wind or storage.

LegiScan's weekly feed (scripts/fetch_legiscan.py) lists the bills and the
state session model (scripts/legislative_sessions.py) says which are alive.
Neither says what a bill is about. This script joins them to one reading per
bill (data/review/bill_readings.csv) and publishes the result for the public
tracker page (legislation-tracker.html) and the client portal.

A reading is made from the bill's official title and summary: whether it
belongs in the tracker, its topic, the size of project it is about, what it
would do to siting if it became law, and a one-line summary
(config/legislation_tracker.json defines every code). Two readers make it, and
the second never sees the first one's answers. `apply` settles them by rule:

  scope differs      nothing is written, so the bill stays unread
  topic differs      the second reader's topic
  scale differs      both
  effect differs     unclear
  summary            the drafter's, with any correction the second reader made

A bill with no reading, or whose official title or summary changed after it
was read, is published as "not yet read", never as harmless. What LegiScan
says became law is shown as LegiScan's report until a reader has read the
statute (review_status `confirmed` in state_bill_leads.csv).

Outputs
  data/processed/state_bills.csv    one row per bill in the tracker
  data/processed/state_bills.json   the same with labels, session dates and counts

Usage
  python scripts/legislation_tracker.py                      publish
  python scripts/legislation_tracker.py cards --out DIR      blind cards for unread bills
  python scripts/legislation_tracker.py apply --draft F --review F [--summaries F]
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROCESSED_DIR, REVIEW_DIR, ROOT, read_csv, write_csv  # noqa: E402

CONFIG = ROOT / "config" / "legislation_tracker.json"
CALENDAR = ROOT / "config" / "legislative_sessions.json"
LEADS = REVIEW_DIR / "state_bill_leads.csv"
STATUS = REVIEW_DIR / "state_bill_status.csv"
READINGS = REVIEW_DIR / "bill_readings.csv"
OUT_CSV = PROCESSED_DIR / "state_bills.csv"
OUT_JSON = PROCESSED_DIR / "state_bills.json"

READING_FIELDS = ["bill_id", "state", "bill_number", "text_sha", "scope", "topic", "scale", "effect",
                  "summary", "readings_agree", "drafted_by", "reviewer", "reviewed_on"]
OUT_FIELDS = ["bill_id", "state", "session", "bill_number", "title", "summary", "technology", "topic",
              "topic_label", "scale", "effect", "effect_label", "read", "outcome", "outcome_label",
              "stage", "stage_label", "status_detail", "quiet", "dies_on", "last_action",
              "last_action_date", "sponsors", "law_checked", "state_policy_id", "bill_url",
              "legiscan_url", "text_url", "session_source_url"]
# Resolutions and memorials are adopted; they do not become law. Maine's
# "Resolve" bills carry LD numbers and do become law, so they do not match.
_RESOLUTION = re.compile(r"^(?:[HSA])?(?:JR|CR|JM|CM|R|M)\d")
_STAGE = {"Introduced": "introduced", "Engrossed": "one_chamber", "Enrolled": "both_chambers",
          "Vetoed": "both_chambers"}


def load_config() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))


def text_sha(lead: dict) -> str:
    text = f"{lead.get('title', '')}\n{lead.get('description', '')}"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def reading_for(lead: dict, readings: dict[str, dict]) -> dict | None:
    """The bill's reading, unless its official text changed since."""
    r = readings.get(lead["bill_id"])
    return r if r and r.get("text_sha") == text_sha(lead) else None


def unread(leads: list[dict], readings: dict[str, dict]) -> list[dict]:
    return [x for x in leads if reading_for(x, readings) is None]


def outcome_of(lead: dict, verdict: dict) -> str:
    v = verdict.get("verdict", "")
    if v == "enacted":
        return "adopted" if _RESOLUTION.match(lead.get("bill_number", "")) else "law"
    if verdict.get("is_dead") == "yes":
        return "dead"
    return "alive" if v and v != "unconfirmed" else "unconfirmed"


def bill_row(lead: dict, verdict: dict, reading: dict | None, cfg: dict, today: date) -> dict:
    outcome = outcome_of(lead, verdict)
    stage = outcome if outcome in ("law", "adopted") else _STAGE.get(lead.get("status", ""), "")
    acted = lead.get("last_action_date", "")
    quiet = ""
    if outcome == "alive" and acted:
        quiet = "yes" if (today - date.fromisoformat(acted)).days > cfg["quiet_after_days"] else "no"
    topic, effect = (reading or {}).get("topic", ""), (reading or {}).get("effect", "")
    return {
        **{k: lead.get(k, "") for k in ("bill_id", "state", "session", "bill_number", "title", "technology",
                                        "last_action", "last_action_date", "legiscan_url", "text_url")},
        "sponsors": "" if lead.get("sponsors") == "none listed" else lead.get("sponsors", ""),
        "summary": (reading or {}).get("summary", ""),
        "topic": topic, "topic_label": cfg["topics"].get(topic, {}).get("label", ""),
        "scale": (reading or {}).get("scale", ""),
        "effect": effect, "effect_label": cfg["effects"].get(effect, {}).get("label", "Not yet read"),
        "read": "yes" if reading else "no",
        "outcome": outcome, "outcome_label": cfg["outcomes"][outcome],
        "stage": stage, "stage_label": cfg["stages"].get(stage, {}).get("label", ""),
        "status_detail": verdict.get("verdict_label", ""), "quiet": quiet,
        "dies_on": verdict.get("death_date", "") if outcome == "alive" else "",
        "law_checked": "yes" if outcome == "law" and lead.get("review_status") == "confirmed" else "",
        "state_policy_id": lead.get("policy_id", "") if lead.get("review_status") == "confirmed" else "",
        "bill_url": lead.get("state_url", "") or lead.get("legiscan_url", ""),
        "session_source_url": verdict.get("source_url", ""),
    }


def sessions_of(leads: list[dict], verdicts: dict[str, dict], calendar: dict, shown: set[str]) -> list[dict]:
    """The session dates behind the bills shown, from entries two readers checked."""
    count = Counter((verdicts[x["bill_id"]].get("session_key", ""), x["state"])
                    for x in leads if x["bill_id"] in shown and x["bill_id"] in verdicts)
    out = []
    for (key, st), n in count.items():
        entry = next((s for s in (calendar["states"].get(st) or {}).get("sessions", []) if s.get("key") == key), None)
        if not key or not entry or not entry.get("reviewed_by"):
            continue
        src = next((s["url"] for s in entry.get("sources", []) if s.get("url", "").startswith("http")), "")
        out.append({"state": st, "session": entry.get("name", ""), "convened": entry.get("convened", ""),
                    "adjourned": entry.get("adjourned_sine_die", ""), "bills_die": entry.get("death_date", ""),
                    "bills": n, "source_url": src})
    return sorted(out, key=lambda s: (s["state"], s["convened"]))


def build(leads: list[dict], verdicts: list[dict], readings: list[dict], calendar: dict, cfg: dict,
          today: date) -> dict:
    v_by_id = {v["bill_id"]: v for v in verdicts}
    r_by_id = {r["bill_id"]: r for r in readings}
    rows, screened_out = [], 0
    # LegiScan lists a carried-over bill again under the next session. Keep
    # that newer record only; the title guards against a reused number.
    listed = Counter((x["state"], x["bill_number"], x["title"]) for x in leads)
    for lead in leads:
        if (v_by_id.get(lead["bill_id"], {}).get("verdict") == "carried_over"
                and listed[lead["state"], lead["bill_number"], lead["title"]] > 1):
            continue
        reading = reading_for(lead, r_by_id)
        if reading and reading["scope"] == "out":
            screened_out += 1
            continue
        rows.append(bill_row(lead, v_by_id.get(lead["bill_id"], {}), reading, cfg, today))
    rows.sort(key=lambda r: (r["state"], r["session"], r["bill_number"], r["bill_id"]))
    ids = {r["bill_id"] for r in rows}
    return {
        "as_of": today.isoformat(),
        "bills_checked_on": max((x.get("last_seen", "") for x in leads), default=""),
        "screened_out": screened_out,
        **{k: cfg[k] for k in ("topics", "effects", "scales", "stages", "outcomes", "quiet_after_days",
                               "attribution")},
        "sessions": sessions_of(leads, v_by_id, calendar, ids),
        "bills": rows,
    }


def problems(readings: list[dict], cfg: dict) -> list[str]:
    out, seen = [], set()
    for r in readings:
        bid = r["bill_id"]
        if bid in seen:
            out.append(f"{bid}: read twice")
        seen.add(bid)
        if not r["drafted_by"] or not r["reviewer"] or r["drafted_by"] == r["reviewer"]:
            out.append(f"{bid}: needs a second reader who is not the drafter")
        if r["scope"] == "out":
            continue
        if r["scope"] != "in":
            out.append(f"{bid}: scope {r['scope']!r}")
        for field, allowed in (("topic", cfg["topics"]), ("effect", cfg["effects"]), ("scale", cfg["scales"])):
            if r[field] not in allowed:
                out.append(f"{bid}: {field} {r[field]!r} is not in config/legislation_tracker.json")
        if not r["summary"]:
            out.append(f"{bid}: no summary")
    return out


def card(lead: dict) -> dict:
    same = lead["description"] == lead["title"]
    return {"bill_id": lead["bill_id"], "state": lead["state"], "bill_number": lead["bill_number"],
            "title": lead["title"], "description": "(same as title)" if same else lead["description"]}


def settle(lead: dict, d: dict, r: dict, fix: str, signatures: tuple[str, str], today: str) -> dict | None:
    """One reading from two, by the rules in the module docstring."""
    if d["scope"] != r["scope"]:
        return None
    row = {"bill_id": lead["bill_id"], "state": lead["state"], "bill_number": lead["bill_number"],
           "text_sha": text_sha(lead), "scope": d["scope"], "topic": "", "scale": "", "effect": "", "summary": "",
           "drafted_by": signatures[0], "reviewer": signatures[1], "reviewed_on": today, "readings_agree": "yes"}
    if d["scope"] == "in":
        row.update(topic=r["topic"], scale=d["scale"] if d["scale"] == r["scale"] else "both",
                   effect=d["effect"] if d["effect"] == r["effect"] else "unclear",
                   summary=fix or d["summary"])
        differ = [k for k in ("topic", "scale", "effect") if d[k] != r[k]]
        if differ:
            row["readings_agree"] = "differ:" + ";".join(differ)
    return row


def apply(leads: list[dict], readings: list[dict], draft: dict, review: dict, fixes: dict[str, str],
          today: str) -> tuple[list[dict], list[str]]:
    signatures = (draft["signature"], review["signature"])
    if not all(signatures) or signatures[0] == signatures[1]:
        raise SystemExit("the draft and the review need two different signatures")
    by_id = {r["bill_id"]: r for r in readings}
    left = []
    for lead in leads:
        bid = lead["bill_id"]
        d, r = draft["bills"].get(bid), review["bills"].get(bid)
        if not d or not r:
            continue
        row = settle(lead, d, r, fixes.get(f"{lead['state']} {lead['bill_number']}", ""), signatures, today)
        if row is None:
            left.append(bid)
        else:
            by_id[bid] = row
    return sorted(by_id.values(), key=lambda x: (x["state"], x["bill_number"], x["bill_id"])), left


def _json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--today", type=date.fromisoformat, default=date.today())
    sub = ap.add_subparsers(dest="cmd")
    c = sub.add_parser("cards", help="write blind cards for the unread bills")
    c.add_argument("--out", required=True)
    a = sub.add_parser("apply", help="settle a draft and a blind review into bill_readings.csv")
    a.add_argument("--draft", required=True)
    a.add_argument("--review", required=True)
    a.add_argument("--summaries", help="the second reader's corrections to the summaries")
    args = ap.parse_args(argv)

    cfg, leads, readings = load_config(), read_csv(LEADS), read_csv(READINGS)
    by_id = {r["bill_id"]: r for r in readings}
    if args.cmd == "cards":
        todo = unread(leads, by_id)
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "cards.blind.json").write_text(json.dumps([card(x) for x in todo], indent=0) + "\n", encoding="utf-8")
        print(f"{len(todo)} unread bills in {out / 'cards.blind.json'}")
        return 0
    if args.cmd == "apply":
        fixes = {w["key"]: w["fix"] for w in _json(args.summaries)["wrong"]} if args.summaries else {}
        readings, left = apply(leads, readings, _json(args.draft), _json(args.review), fixes,
                               args.today.isoformat())
        bad = problems(readings, cfg)
        if bad:
            print("\n".join(bad), file=sys.stderr)
            return 1
        write_csv(READINGS, readings, READING_FIELDS)
        print(f"{len(readings)} readings; {len(left)} left unread because the readers differ on scope: {left}")
        return 0

    bad = problems(readings, cfg)
    if bad:
        print("\n".join(bad), file=sys.stderr)
        return 1
    calendar = json.loads(CALENDAR.read_text(encoding="utf-8"))
    out = build(leads, read_csv(STATUS), readings, calendar, cfg, args.today)
    write_csv(OUT_CSV, out["bills"], OUT_FIELDS)
    OUT_JSON.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_CSV.relative_to(ROOT)}/.json: {len(out['bills'])} bills, "
          f"{sum(b['read'] == 'no' for b in out['bills'])} not yet read, {out['screened_out']} screened out")
    return 0


if __name__ == "__main__":
    sys.exit(main())
