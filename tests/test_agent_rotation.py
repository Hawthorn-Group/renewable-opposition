"""The agent rotation: which lanes a scheduled run works (docs/AGENT_ROTATION.md)."""
from datetime import date
from pathlib import Path

import agent_rotation as ar

CFG = ar.load_config()
IDS = {lane["id"] for lane in CFG["lanes"]}
ROOT = Path(__file__).resolve().parent.parent


def by_lane(rows):
    return {r["lane"]: r for r in rows}


def test_config_names_real_commands_and_agents():
    for lane in CFG["lanes"]:
        assert (ROOT / ".claude" / "commands" / (lane["command"].lstrip("/") + ".md")).exists(), lane["id"]
        for agent in lane["agents"]:
            assert (ROOT / ".claude" / "agents" / f"{agent}.md").exists(), agent
        assert lane["goal"].startswith("R")


def test_first_run_caps_lanes_and_keeps_config_order():
    rows = ar.plan(CFG, date(2026, 12, 21), [], set())
    worked = [r["lane"] for r in rows if r["work"]]
    assert worked == [lane["id"] for lane in CFG["lanes"]][: CFG["max_lanes_per_run"]]
    assert all(r["state"] == "due" for r in rows)


def test_recent_run_waits_and_most_overdue_goes_first():
    today = date(2026, 12, 21)
    log = [{"run_date": "2026-12-20", "lane": lane["id"], "branch": "b", "note": ""} for lane in CFG["lanes"]]
    log += [{"run_date": "2026-12-01", "lane": "status-check", "branch": "b", "note": ""},
            {"run_date": "2026-12-12", "lane": "lead-triage", "branch": "b", "note": ""}]
    log = [r for r in log if not (r["lane"] in {"status-check", "lead-triage"} and r["run_date"] == "2026-12-20")]
    rows = by_lane(ar.plan(CFG, today, log, set()))
    assert rows["county-sweep"]["state"] == "waiting"
    assert rows["status-check"]["work"] and rows["lead-triage"]["work"]
    assert rows["status-check"]["overdue"] > rows["lead-triage"]["overdue"]


def test_open_pull_request_on_owned_file_makes_lane_busy():
    rows = by_lane(ar.plan(CFG, date(2026, 12, 21), [], {"docs/county_checks/2026-12-20-sweep.md",
                                                          "data/review/project_date_resolutions.csv"}))
    assert rows["county-sweep"]["state"] == "busy" and not rows["county-sweep"]["work"]
    assert rows["project-dates"]["state"] == "busy"
    assert rows["lead-triage"]["work"]


def test_january_makes_the_session_lane_due_once_more():
    log = [{"run_date": "2026-12-28", "lane": "session-calendars", "branch": "b", "note": ""}]
    assert by_lane(ar.plan(CFG, date(2027, 1, 4), log, set()))["session-calendars"]["state"] == "due"
    log.append({"run_date": "2027-01-04", "lane": "session-calendars", "branch": "b", "note": ""})
    assert by_lane(ar.plan(CFG, date(2027, 1, 11), log, set()))["session-calendars"]["state"] == "waiting"


def test_log_round_trip(tmp_path):
    path = tmp_path / "log.csv"
    ar.append_log(path, "lead-triage", date(2026, 12, 21), "claude/rotation-2026-12-21", "30 leads")
    ar.append_log(path, "lead-triage", date(2026, 12, 28), "claude/rotation-2026-12-28", "30 leads")
    assert ar.last_runs(ar.read_csv(path)) == {"lead-triage": date(2026, 12, 28)}
