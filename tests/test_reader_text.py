"""Review state stays out of the text a reader sees (build_seed_outputs.reader_text)."""
import build_seed_outputs as bso


def test_verify_tags_move_from_the_description_to_the_notes():
    row = {"description": "Active, no repeal found. [VERIFY instrument number not confirmed at confidence 0.6 in the "
                          "2026-07 refresh]. Legal basis: ordinance.", "notes": None}
    bso.reader_text(row)
    assert row["description"] == "Active, no repeal found. Legal basis: ordinance."
    assert row["notes"] == ("To verify, per the source: instrument number not confirmed at confidence 0.6 in the "
                            "2026-07 refresh.")


def test_a_confirmed_nrel_row_says_when_it_was_checked():
    note = ("NREL compiled this with large language models and asks that it be validated; not verified against the "
            "ordinance. NREL does not record whether it is in force.")
    row = {"description": "x", "notes": note, "primary_source_verdict": "confirmed",
           "primary_source_checked_on": "2026-11-06"}
    bso.reader_text(row)
    assert row["notes"] == ("NREL compiled this with large language models; a reviewer checked it against the ordinance "
                            "on 2026-11-06. NREL does not record whether it is in force.")
    unread = {"description": "x", "notes": note, "primary_source_verdict": None}
    bso.reader_text(unread)
    assert unread["notes"] == note


def test_a_moratorium_nation_description_opens_with_the_law_and_drops_no_word():
    text = ("Fires elsewhere; concerns of residents. Active as of 2026-09-23. Extended on December 3, 2025. "
            "Legal basis: Local Law No. 2-2024, a six-month moratorium.")
    assert bso.rule_first(text) == (
        "Local Law No. 2-2024, a six-month moratorium. Active as of 2026-09-23. Extended on December 3, 2025. "
        "Background: Fires elsewhere; concerns of residents.")
    # An opening that states the rule is not background.
    assert bso.rule_first("Town-wide pause on battery storage. Active as of 2026-09-23. Legal basis: Local Law 1.") \
        == "Local Law 1. Town-wide pause on battery storage. Active as of 2026-09-23."
    assert bso.rule_first("Reported active; no source was located.") == "Reported active; no source was located."


def test_a_later_status_reading_comes_before_the_trackers_account():
    row = {"instrument_id": "mn:x", "description": "Fires. Reported active, expiring 2026-09-30. Legal basis: Law 1.",
           "status": "extended", "current_end_date_iso": "2027-06-15", "status_checked_on": "2026-12-28"}
    bso.reader_text(row)
    assert row["description"] == ("Law 1. Extended, to 2027-06-15 (status read on 2026-12-28). Earlier report: Reported "
                                  "active, expiring 2026-09-30. Background: Fires.")
    other = {"instrument_id": "sabin:x", "description": "Fires. Active. Legal basis: Law 1."}
    bso.reader_text(other)
    assert other["description"] == "Fires. Active. Legal basis: Law 1."
