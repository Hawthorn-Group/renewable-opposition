"""Project dates and their reading: fixtures only, no network."""
import copy

import project_dates as pd


def project(pid, outcome="blocked_confirmed", resolution_date=""):
    return {"id": pid, "source_record_id": pid.upper(), "state": "IA", "county_fips": "19001",
            "project_name": f"{pid} Wind", "technology": "wind", "outcome": outcome,
            "resolution_date": resolution_date, "resolution_url": "https://example.org/r"}


def packet(kind="draft", agent="agent:outcome-reader-1 (Claude Code, 2026-12-18)", **kw):
    p = {k: "" for k in pd.PACKET_KEYS}
    p.update({"packet": kind, "queue": "project_date", "key": "con_a", "agent": agent, "date": "2026-12-18",
              "result": "read", "attempts": [], "note": "read the county minutes"})
    p.update(kw)
    return p


def proposed(d, url="https://example.org/p"):
    return {"proposed_date": d, "proposed_event": "application_filed", "proposed_url": url,
            "proposed_access": "opened", "proposed_source_kind": "minutes", "proposed_quote": "filed an application"}


def decided(d, status="blocked"):
    return {"decision_status": status, "decision_date": d, "decision_event": "permit_denied",
            "decision_url": "https://example.org/d", "decision_access": "opened",
            "decision_source_kind": "minutes", "decision_quote": "the board denied the permit"}


def test_selftest():
    assert pd.selftest() == 0


def test_the_earliest_proposal_wins_and_a_bare_year_never_counts():
    rows = pd.build([project("con_a", resolution_date="2022")],
                    [{"id": "con_a", "match": "strong", "first_request_date": "2020-02-03"}],
                    {"con_a": {"proposed_date": "2019", "decision_status": "blocked", "decision_date": "2021-07"}})
    r = rows[0]
    assert r["proposed_date"] == "2020-02-03" and r["proposed_basis"] == "queue_request"
    assert r["decision_date"] == "2021-07" and r["decision_basis"] == "reading"


def test_a_reading_in_the_other_direction_is_flagged_not_used():
    r = pd.build([project("con_a")], [], {"con_a": {"decision_status": "advanced", "decision_date": "2021-07"}})[0]
    assert r["decision_date"] == "" and "advanced" in r["flag"]


def conflict(event="permit_denied", status="blocked", date="2021-07-06"):
    return {"con_a": {"decision_status": status, "decision_date": date, "decision_event": event,
                      "decision_url": "https://example.org/d", "checked_on": "2026-12-18"}}


def test_an_agreed_reading_replaces_a_conflicting_record_and_keeps_it():
    r = pd.build([project("con_a", resolution_date="2022-03-01")], [], conflict())[0]
    assert (r["decision_date"], r["decision_basis"], r["decision_url"]) == ("2021-07-06", "reading", "https://example.org/d")
    assert (r["record_decision_date"], r["record_decision_url"]) == ("2022-03-01", "https://example.org/r")
    assert r["flag"] == "" and "2022-03-01" in r["decision_note"]


def test_a_close_or_later_stage_or_opposite_reading_replaces_nothing():
    record = project("con_a", resolution_date="2021-06-01")
    close = pd.build([record], [], conflict())[0]
    assert close["decision_date"] == "2021-06-01" and close["decision_note"] == close["flag"] == ""
    built = dict(record, outcome="advanced_confirmed")
    later = pd.build([built], [], conflict("commercial_operation", "advanced", "2024-03-14"))[0]
    assert later["decision_date"] == "2021-06-01" and "later stage" in later["decision_note"] and later["flag"] == ""
    other = pd.build([record], [], conflict("permit_approved", "advanced", "2020-06-11"))[0]
    assert other["decision_date"] == "2021-06-01" and "project advanced on 2020-06-11" in other["flag"]


def test_the_config_switch_puts_the_record_back(monkeypatch):
    cfg = {**pd.load_config(), "reading_replaces_record": False}
    monkeypatch.setattr(pd, "load_config", lambda: cfg)
    r = pd.build([project("con_a", resolution_date="2022-03-01")], [], conflict())[0]
    assert r["decision_date"] == "2022-03-01" and "differ" in r["flag"] and r["record_decision_date"] == ""


def test_worklist_puts_confirmed_decided_projects_first():
    rows = pd.build([project("con_p", outcome="pending"), project("con_u", outcome="blocked_unverified"),
                     project("con_c")], [], {})
    todo = pd.worklist(rows, [])
    assert [w["key"] for w in todo] == ["con_c", "con_u", "con_p"]
    assert todo[-1]["needs"] == "proposed"


def test_check_refuses_a_year_a_tracker_and_a_missing_quote():
    p = packet(**proposed("2019"), decision_status="pending")
    assert any("bare year" in e for e in pd.check(p))
    p = packet(**proposed("2019-04"), decision_status="pending")
    p["proposed_source_kind"] = "tracker"
    assert any("tracker" in e for e in pd.check(p))
    p = packet(**proposed("2019-04"), decision_status="pending")
    p["proposed_quote"] = ""
    assert pd.check(p)
    assert pd.check(packet(**proposed("2019-04"), **decided("2021-05-01"))) == []


def test_reconcile_writes_only_the_parts_that_agree(monkeypatch):
    monkeypatch.setattr(pd, "read_csv", lambda path: [project("con_a")])
    d = packet(**proposed("2019-04"), **decided("2021-05-03"))
    r = packet("review", "agent:blind-reviewer-1 (Claude Code, 2026-12-18)",
               **proposed("2019-09-12", url="https://example.org/q"), **decided("2021-09-01"))
    row, differ = pd.reconcile(d, r, "2026-12-18")
    assert row["proposed_date"] == "2019-04" and row["decision_date"] == ""
    assert differ and "decision_date" in differ[0]
    r2 = copy.deepcopy(r)
    r2.update(decided("2021-05-20"))
    row, differ = pd.reconcile(d, r2, "2026-12-18")
    assert row["decision_date"] == "2021-05-03" and not differ      # within 31 days: the earlier
    r2.update(decided("2021-05"))
    d2 = copy.deepcopy(d)
    d2.update(decided("2021-05-20"))
    assert pd.reconcile(d2, r2, "2026-12-18")[0]["decision_date"] == "2021-05-20"   # the more precise
    same = copy.deepcopy(d)
    same["packet"] = "review"
    assert pd.reconcile(d, same, "2026-12-18")[0] is None             # a self-review


def test_pending_needs_both_readings_to_say_so(monkeypatch):
    monkeypatch.setattr(pd, "read_csv", lambda path: [project("con_a", outcome="pending")])
    d = packet(**proposed("2023-01"), decision_status="pending")
    r = packet("review", "agent:blind-reviewer-2 (Claude Code, 2026-12-18)", **proposed("2023-03-02"),
               decision_status="unclear")
    row, differ = pd.reconcile(d, r, "2026-12-18")
    assert row["proposed_date"] == "2023-01" and row["decision_status"] == "" and differ
