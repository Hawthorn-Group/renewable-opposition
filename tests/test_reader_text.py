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
