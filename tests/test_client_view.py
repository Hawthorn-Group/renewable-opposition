"""The client-view audit (scripts/client_view_audit.py) and its question bank."""
import json

import client_view_audit as cva
from common import ROOT


def test_selftest():
    assert cva._selftest() == 0


def test_every_question_names_a_known_check_or_none():
    q = json.loads((ROOT / "config" / "reader_questions.json").read_text(encoding="utf-8"))
    ids = [x["id"] for x in q["questions"]]
    assert len(ids) == len(set(ids))
    for x in q["questions"]:
        assert x["ask"].strip()
        assert x["check"] == "" or x["check"] in cva.ROUTES or x["check"] in (
            "HEADLINE_RECORD_MISMATCH", "STATE_RULES_NOT_SHOWN")


PAUSE = {"instrument_id": "i", "jurisdiction": "Any County", "technology": "wind", "restriction_type": "moratorium",
         "severity_score": "4", "currency": "in_force", "verification": "verified", "term": "temporary",
         "extensions": "0", "date_enacted_iso": "2026-01-13"}


def _line(**row):
    return next(x for x in cva.profile("1", [{**PAUSE, **row}], None, []).splitlines() if x.startswith("- Any County"))


def test_a_permanent_or_pending_rule_shows_no_pause_terms():
    assert "permanent, no end date" in _line(term="permanent") and "drafting" not in _line(term="permanent")
    pending = _line(currency="pending", months_in_force="4.4")
    assert "dated 2026-01-13, not adopted" in pending and "months in force" not in pending
    assert "extensions , " not in _line(term="unclear", extensions="")


def test_no_extension_is_stated_only_after_a_status_check():
    assert "extensions ?" in _line()
    assert "extensions 0" in _line(status_checked_on="2026-11-01")
    assert "extensions 2" in _line(extensions="2")


def test_the_source_date_shows_when_no_checked_date_is_on_record():
    assert "adopted 2023 (year only)" in _line(date_enacted_iso="", date_text="2023")
    assert "adopted, reported date May 2020" in _line(date_enacted_iso="", date_text="May 2020")
    assert "adopted ?" in _line(date_enacted_iso="", date_text="")
    assert "in_force (status as of 2026-09-23)" in _line(status_as_of="2026-09-23")


def test_zero_credit_ties_and_projects():
    scores = cva.with_ties({f: {"state": "OH", "us_rank": "3", "state_rank": "1", "approval_credit": "0.0"}
                            for f in ("39003", "39011", "39091")} | {"1": {"state": "KS", "us_rank": "9"}})
    text = cva.profile("39003", [], scores["39003"], [], [{"project_name": "Birch", "technology": "solar",
                                                           "outcome": "pending"}])
    assert "approvals 0" in text and "-0.0" not in text and text.count("(tied with 2 others)") == 2
    assert "- Birch | solar | pending" in text
    assert scores["1"]["us_ties"] == 0 and scores["1"]["state_ties"] == 0


def test_long_text_is_cut_at_a_sentence_or_a_word():
    assert cva.shorten("Adopted on Dec. 22, 2025, for one full year. It covers wind.", 50) == \
        "Adopted on Dec. 22, 2025, for one full year."
    assert cva.shorten("one two three four", 9) == "one two ..."
    assert cva.shorten("short", 9) == "short"
