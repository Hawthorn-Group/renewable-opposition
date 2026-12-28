"""Moratorium terms (scripts/moratorium_terms.py) and how the record score reads them."""
import json
from datetime import date

import county_record_score as rs
import moratorium_terms as mt
import record_score_fit
from common import ROOT

T = date(2026, 11, 19)
CFG = json.loads((ROOT / "config" / "county_record_score.json").read_text(encoding="utf-8"))


def test_selftests():
    mt._selftest()
    assert record_score_fit._selftest() == 0


def test_a_ban_is_permanent_and_a_moratorium_is_a_pause():
    assert mt.derive({"restriction_type": "ban", "description": "Utility-scale solar is prohibited."}, T)["term"] \
        == "permanent"
    assert mt.derive({"restriction_type": "ban", "description": "A temporary ban for 12 months."}, T)["term"] \
        == "temporary"
    assert mt.derive({"restriction_type": "moratorium"}, T)["term"] == "temporary"


def test_conditional_extension_wording_is_not_an_extension():
    r = mt.derive({"restriction_type": "moratorium", "date_enacted_iso": "2026-07-02",
                   "description": "Runs to 2027-07-02 unless zoning amendments take effect sooner or it is extended."},
                  T)
    assert r["extensions"] == "0" and r["ends_on"] == "2027-07-02" and r["ends_on_basis"] == "text"


def test_an_as_of_date_is_not_an_extension_date():
    r = mt.derive({"restriction_type": "moratorium", "status": "extended",
                   "description": "Active/extended as of 2026-09-23. Extended on May 12, 2026."}, T)
    assert r["extensions"] == "1" and r["last_extended_on"] == "2026-05-12"


def _inst(**kw):
    return {"severity": 4, "currency": "in_force", "jurisdiction_type": "County", "techs": {"solar"},
            "term": "temporary", "extensions": 0, "months_in_force": 0.0, "drafting": "", **kw}


def test_term_factor_lowers_a_new_pause_and_never_raises_a_score():
    new = rs.instrument_points(_inst(), CFG)
    long = rs.instrument_points(_inst(extensions=2, months_in_force=24), CFG)
    drafting = rs.instrument_points(_inst(drafting="active"), CFG)
    ban = rs.instrument_points(_inst(term="permanent"), CFG)
    unclear = rs.instrument_points(_inst(term="unclear"), CFG)
    assert drafting < new < long <= ban == unclear == 40
    assert rs.instrument_points(_inst(extensions=9, months_in_force=120), CFG) == 40
    assert rs.instrument_points(_inst(severity=2), CFG) == 12      # standards are not pauses


def test_weights_table_lists_the_term_weights():
    factors = {w["factor"] for w in rs.weights(CFG) if w["part"] == "Moratorium terms"}
    assert "Rules being drafted" in factors and "Each extension on record" in factors


def test_a_stated_term_gives_an_approximate_end_date():
    r = mt.derive({"restriction_type": "moratorium", "date_enacted_iso": "2026-09-18",
                   "description": "Ordinance No. 18-01, a one-year moratorium on solar energy systems."}, T)
    assert r["ends_on"] == "2027-09-18" and r["ends_on_basis"] == "term"
    r = mt.derive({"restriction_type": "moratorium", "date_enacted_iso": "2026-01-31",
                   "description": "The board adopted a moratorium for 6 months."}, T)
    assert r["ends_on"] == "2026-07-31" and r["ends_on_basis"] == "term"
    # A month-only start gives a month-only end, read as the end of that month.
    assert mt.derive({"restriction_type": "moratorium", "date_enacted_iso": "2026-09",
                      "description": "A one-year moratorium."}, T)["ends_on"] == "2027-09"
    # No start at all, in the field or the text: no end date.
    assert mt.derive({"restriction_type": "moratorium", "description": "A one-year moratorium."}, T)["ends_on"] == ""


def test_a_pause_whose_own_text_says_it_ended_reads_lapsed():
    import classify
    row = {"restriction_type": "moratorium", "status": "active", "state": "KS", "jurisdiction": "Example County",
           "technology": "solar",
           "description": "In September 2023, the county enacted a 6-month moratorium on solar applications."}
    classify.stamp("restrictions", row, T)
    assert (row["ends_on"], row["currency"]) == ("2024-03", "lapsed_unconfirmed")
    row = {**row, "description": "A moratorium while the county drafts rules. In 2025 the county adopted new "
                                 "regulations, officially ending the moratorium."}
    classify.stamp("restrictions", row, T)
    assert row["drafting"] == "adopted" and row["currency"] == "lapsed_unconfirmed"
    settled = {**row, "status_checked_on": "2026-11-01"}
    classify.stamp("restrictions", settled, T)
    assert settled["currency"] == "in_force"


def _pause(text, today=date(2026, 12, 27), **row):
    r = mt.derive({"restriction_type": "moratorium", "status": "active", "description": text, **row}, today)
    return r["ends_on"], r["ends_on_basis"]


def test_a_term_in_days_or_weeks_gives_an_end_date():
    assert _pause("The city set a 180-day moratorium.", date_enacted_iso="2026-09-08") == ("2027-03-07", "term")
    assert _pause("A moratorium on large projects for 26 weeks.", date_enacted_iso="2026-01-01") \
        == ("2026-07-02", "term")
    # Only a month is known, so the days run from its last day and the end is never early.
    assert _pause("On October 9, 2024, the city put in place a 45-day moratorium.") == ("2024-12", "term")


def test_an_extension_with_its_own_term_moves_the_end():
    assert _pause("In January 2019, the county adopted a 60-day moratorium, which was extended by 90 days in "
                  "March 2019.")[1] == "term"
    assert _pause("In October 2022, the board imposed a 6-month moratorium. In April 2023, it extended the moratorium "
                  "for 18 months. In December 2024, it extended the moratorium by another 6 months.") \
        == ("2025-06", "term")
    # The last extension states no term, so the record does not say when the pause ends.
    assert _pause("In June 2022, the county set a 6-month moratorium. It approved a 180-day extension in June 2023. "
                  "In November 2023, the county extended the moratorium again.") == ("", "")
    assert _pause("On April 25, 2023, the county adopted a 90-day moratorium, later extended by 60 days to "
                  "August 15, 2023.") == ("2023-08-15", "text")


def test_an_expiration_is_an_end_date_and_not_an_extension_date():
    r = mt.derive({"restriction_type": "moratorium", "status": "extended",
                   "description": "Reported by two trackers, giving a current expiration of 2026-07-31 (extended "
                                  "2025-12-09 to 2026-07-31)."}, date(2026, 12, 27))
    assert (r["ends_on"], r["ends_on_basis"], r["last_extended_on"]) == ("2026-07-31", "text", "2025-12-09")
    assert _pause("Listed with an expiration of 2026-03-01.", date_enacted_iso="2026-03") == ("", "")


def test_no_end_date_when_the_text_shows_the_restriction_went_on():
    assert _pause("Extended to August 25, 2026. Active as of 2026-09-23.") == ("", "")
    assert _pause("In October 2023, the board enacted a 180-day moratorium. In March 2024, it enacted an ordinance "
                  "that bans solar farms of 10 MW or more.") == ("", "")
    assert _pause("In September 2025, the county extended the moratorium for an additional 6 months, through 2026.") \
        == ("", "")


def test_a_pending_rule_has_no_months_in_force():
    row = {"restriction_type": "ban", "status": "pending", "date_enacted_iso": "2026-07-10",
           "description": "Solar would be prohibited."}
    assert mt.derive(row, T)["months_in_force"] == ""
    assert mt.derive({**row, "status": "active"}, T)["months_in_force"] == "4.3"


def test_drafting_that_is_not_stated_is_not_active():
    assert mt.drafting("Whether the county is drafting new solar rules is not stated in the minutes.") == ("", "")
    assert mt.drafting("The county is drafting new solar rules.")[0] == "active"


def _read(note, **row):
    return mt.derive({"restriction_type": "moratorium", "status": "extended", "date_enacted_iso": "2024-05-17",
                      "description": "A moratorium.", "status_note": note, **row}, date(2026, 12, 27))


def test_a_status_readings_list_settles_the_extensions():
    r = _read("First adopted: 2024-05-17. Extensions: 2024-12-10, Resolution 2024-042, 12 months; 2025-12-12, "
              "Resolution 2025-034, one year, through 2026-12-31. Runs to: 2026-12-31, as the counselor stated. The "
              "extension was discussed on 2026-06-16.")
    assert (r["extensions"], r["last_extended_on"], r["ends_on"]) == ("2", "2025-12-12", "2026-12-31")
    none = _read("Extensions or renewals: none found in the minutes. The extension was tabled 2025-07-22.",
                 status="active")
    assert (none["extensions"], none["last_extended_on"]) == ("0", "")


def test_the_span_of_minutes_read_is_not_an_end_date():
    r = _read("I read the minutes from 2025-09-09 through 2026-12-08. Runs to: not stated.", status="active")
    assert (r["ends_on"], r["ends_on_basis"]) == ("", "")


def test_an_inferred_extension_is_not_counted():
    r = mt.derive({"restriction_type": "moratorium", "status": "active", "description":
                   "A hearing on 2026-03-12 suggests the moratorium has been repeatedly extended."}, T)
    assert (r["extensions"], r["last_extended_on"]) == ("0", "")
