"""scripts/legislation_tracker.py: bills, session verdicts and readings into the published tracker."""
from datetime import date

import legislation_tracker as lt
import pytest
from common import read_csv

CFG = lt.load_config()
TODAY = date(2026, 12, 25)


def lead(**kw):
    return {"bill_id": "1", "state": "VT", "session": "2026", "bill_number": "H101", "title": "Solar setbacks",
            "description": "Sets setbacks for solar.", "technology": "solar", "status": "Introduced",
            "last_action": "Referred", "last_action_date": "2026-03-01", "legiscan_url": "https://legiscan.com/VT/bill/H101",
            "last_seen": "2026-12-22", "review_status": "lead", **kw}


def reading(x, **kw):
    return {"bill_id": x["bill_id"], "state": x["state"], "bill_number": x["bill_number"], "text_sha": lt.text_sha(x),
            "scope": "in", "topic": "standards", "scale": "large", "effect": "limits", "summary": "Sets solar setbacks",
            "readings_agree": "yes", "drafted_by": "agent:a", "reviewer": "agent:b", "reviewed_on": "2026-12-25", **kw}


def build(leads, verdicts=(), readings=(), calendar=None):
    return lt.build(list(leads), list(verdicts), list(readings), calendar or {"states": {}}, CFG, TODAY)


def test_a_bill_carries_its_reading_and_its_session_verdict():
    x = lead()
    b = build([x], [{"bill_id": "1", "verdict": "pending_in_session", "is_dead": "no", "death_date": "2027-01-06"}],
              [reading(x)])["bills"][0]
    assert (b["topic_label"], b["effect_label"], b["read"]) == ("Setbacks and siting standards", "Adds limits", "yes")
    assert (b["outcome"], b["stage"], b["quiet"], b["dies_on"]) == ("alive", "introduced", "yes", "2027-01-06")


def test_a_reading_stops_counting_when_the_official_text_changes():
    old = lead()
    b = build([lead(description="Bans solar.")], [], [reading(old)])["bills"][0]
    assert b["read"] == "no" and b["effect_label"] == "Not yet read" and not b["topic"] and not b["summary"]


def test_a_bill_off_the_subject_is_left_out_and_counted():
    x = lead()
    out = build([x], [], [reading(x, scope="out")])
    assert out["bills"] == [] and out["screened_out"] == 1


def test_a_carried_over_bill_counts_once_when_the_next_session_lists_it():
    old, new = lead(), lead(bill_id="2", session="2027")
    v = [{"bill_id": "1", "verdict": "carried_over", "is_dead": "no"}]
    assert [b["bill_id"] for b in build([old, new], v)["bills"]] == ["2"]
    assert [b["bill_id"] for b in build([old], v)["bills"]] == ["1"]
    assert len(build([old, lead(bill_id="2", title="Another bill")], v)["bills"]) == 2


@pytest.mark.parametrize("number,verdict,dead,want", [
    ("H101", "enacted", "no", "law"), ("SCR12", "enacted", "no", "adopted"), ("HR5", "enacted", "no", "adopted"),
    ("HB5", "enacted", "no", "law"), ("LD12", "enacted", "no", "law"), ("H1", "dead_session_ended", "yes", "dead"),
    ("H1", "unconfirmed", "", "unconfirmed"), ("H1", "", "", "unconfirmed"), ("H1", "carried_over", "no", "alive")])
def test_outcomes(number, verdict, dead, want):
    assert lt.outcome_of(lead(bill_number=number), {"verdict": verdict, "is_dead": dead}) == want


def test_a_law_is_checked_only_when_a_reader_read_the_statute():
    v = [{"bill_id": "1", "verdict": "enacted", "is_dead": "no"}]
    assert build([lead()], v)["bills"][0]["law_checked"] == ""
    b = build([lead(review_status="confirmed", policy_id="VT-other-1")], v)["bills"][0]
    assert b["law_checked"] == "yes" and b["state_policy_id"] == "VT-other-1"


def test_two_readers_are_settled_by_rule():
    x = lead()
    d = {"scope": "in", "topic": "ban", "scale": "large", "effect": "limits", "summary": "Bans solar"}
    r = {"scope": "in", "topic": "standards", "scale": "small", "effect": "conditions"}
    row = lt.settle(x, d, r, "Sets setbacks", ("agent:a", "agent:b"), "2026-12-25")
    assert (row["topic"], row["scale"], row["effect"], row["summary"]) == ("standards", "both", "unclear", "Sets setbacks")
    assert row["readings_agree"] == "differ:topic;scale;effect"
    assert lt.settle(x, d, {**r, "scope": "out"}, "", ("agent:a", "agent:b"), "2026-12-25") is None


def test_one_reader_cannot_be_both():
    with pytest.raises(SystemExit):
        lt.apply([lead()], [], {"signature": "agent:a", "bills": {}}, {"signature": "agent:a", "bills": {}}, {}, "2026-12-25")
    assert any("second reader" in p for p in lt.problems([reading(lead(), reviewer="agent:a")], CFG))


def test_an_unknown_code_is_a_problem():
    assert lt.problems([reading(lead())], CFG) == []
    assert any("topic" in p for p in lt.problems([reading(lead(), topic="weather")], CFG))


def test_a_blind_card_holds_only_the_official_text():
    assert set(lt.card(lead(review_note="secret"))) == {"bill_id", "state", "bill_number", "title", "description"}


def test_the_committed_readings_are_sound_and_publish():
    readings = read_csv(lt.READINGS)
    assert readings and lt.problems(readings, CFG) == []
    out = build(read_csv(lt.LEADS), read_csv(lt.STATUS), readings)
    assert set(out["bills"][0]) == set(lt.OUT_FIELDS)
    assert all(b["bill_url"].startswith("http") for b in out["bills"])
