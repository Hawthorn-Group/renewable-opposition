"""Later news: which stored headline belongs to which open record, and where it
puts that record on the verification worklists."""
import json
from datetime import date

import pytest

import later_news as ln
import verification_worklist as vw


def stored(tmp_path, *arts):
    rows = [{"date": when, "url": url, "domain": domain, "title": title, "desc": desc, "lang": "en"}
            for when, url, domain, title, desc in arts]
    (tmp_path / "a.json").write_text(json.dumps({"articles": rows}), encoding="utf-8")
    return ln.headlines([tmp_path])


def one(tmp_path, title, desc="", domain="news.example.com"):
    return stored(tmp_path, ("2026-12-16", "https://news.example.com/a", domain, title, desc))


def project(name, **kw):
    return {"source_record_id": "P1", "project_name": name, "state": "WY", "county": "Laramie County",
            "municipality": "", "technology": "wind", "outcome": "pending", "event_date_text": "2025", **kw}


def rule(**kw):
    return {"instrument_id": "R1", "jurisdiction": "Williams County", "jurisdiction_type": "County", "state": "ND",
            "technology": "solar;battery_storage", "currency": "lapsed_unconfirmed", "status_as_of": "2026-06-01",
            "evidence_level": "compiled_record", "scope": "renewables_only", **kw}


@pytest.mark.parametrize("name, key", [
    ("Rainbow Springs Solar Farm", "rainbow springs"), ("Laramie Range Wind Project", "laramie range"),
    ("Solar project", ""), ("50 MW Solar Farm", ""), ("Leon Wind", "leon"), ("Highland Wind Farm Phase II", "highland"),
])
def test_a_project_is_known_by_the_words_that_are_its_own(name, key):
    assert ln.project_key(name) == key


@pytest.mark.parametrize("name, title, desc, kw, why", [
    ("Laramie Range Wind Project", "Laramie Range wind developers withdraw applications", "", {}, "names the project"),
    ("Laramie Range Wind Project", "Laramie Range solar plan withdrawn", "", {}, ""),                # another technology
    ("Laramie Range Wind Project", "Laramie Range wind farm denied", "The Colorado board voted.", {}, ""),
    ("Highland Wind Farm", "Highland wind farm denied", "", {}, ""),                                 # one word, no place
    ("Highland Wind Farm", "Highland wind farm denied", "Laramie County acted.", {}, "names the project and its place"),
    ("Highland Wind Farm", "Highland wind farm denied", "The Wyoming council acted.", {}, "names the project and its place"),
    ("Lexington Wind Project", "Wind farm planned for Lexington landfill", "", {"municipality": "Lexington"}, ""),
    ("Laramie County Wind Farm", "Laramie County weighs wind farm rules", "", {}, ""),
])
def test_a_headline_about_a_project(tmp_path, name, title, desc, kw, why):
    h, = one(tmp_path, title, desc)
    assert ln.matches_project(project(name, **kw), h) == why


@pytest.mark.parametrize("title, desc, kw, why", [
    ("Williams County extends solar, battery moratorium to June 2027", "", {}, "names the place and a rule, no state named"),
    ("Williams County extends solar moratorium", "The North Dakota county acted.", {}, "names the place and a rule"),
    ("Williams County extends solar moratorium", "The Ohio county acted.", {}, ""),
    ("Williams County extends wind farm moratorium", "", {}, ""),                                    # another technology
    ("Williams County solar farm opens", "", {}, ""),                                                # no rule
    ("Milan County extends solar moratorium", "", {"jurisdiction": "Milan", "jurisdiction_type": "City"}, ""),
    ("Milan extends solar moratorium", "", {"jurisdiction": "Milan", "jurisdiction_type": "City"},
     "names the place and a rule, no state named"),
    ("Williams County board discusses solar ordinance", "", {"currency": "in_force"}, ""),
    ("Williams County lifts ban on solar farms", "", {"currency": "in_force"}, "names the place and a rule, no state named"),
])
def test_a_headline_about_a_rule(tmp_path, title, desc, kw, why):
    h, = one(tmp_path, title, desc)
    assert ln.matches_rule(rule(**kw), h) == why


def test_foreign_undated_and_repeated_articles_are_left_out(tmp_path):
    got = stored(tmp_path,
                 ("2026-12-16", "https://a.example.com/1", "a.example.com", "County denies solar farm", ""),
                 ("2026-12-17", "https://a.example.com/1", "a.example.com", "County denies solar farm", ""),
                 ("", "https://a.example.com/2", "a.example.com", "County denies solar farm", ""),
                 ("2026-12-16", "https://b.co.uk/3", "b.co.uk", "Council denies solar farm", ""),
                 ("2026-12-16", "https://a.example.com/4", "a.example.com", "Council passes budget", ""))
    assert [h["url"] for h in got] == ["https://a.example.com/1"]


def test_an_address_that_carries_a_month_dates_the_story():
    seen = date(2026, 12, 16)
    assert ln.published("https://x.com/2025/07/story", seen) == date(2025, 7, 31)
    assert ln.published("https://x.com/2026/12/story", seen) == seen
    assert ln.published("https://x.com/story", seen) == seen


def test_only_open_records_and_only_later_headlines(tmp_path):
    news = stored(tmp_path,
                  ("2025-06-01", "https://a.example.com/old", "a.example.com", "Laramie Range wind farm proposed", ""),
                  ("2026-10-15", "https://a.example.com/1", "a.example.com", "Laramie Range wind farm withdrawn", ""),
                  ("2026-12-16", "https://a.example.com/2", "a.example.com", "Laramie Range wind farm returns", ""))
    p = project("Laramie Range Wind Project")
    found, _ = ln.later_news([p, {**p, "source_record_id": "P2", "outcome": "blocked_confirmed"}], [], news)
    assert set(found) == {"P1"} and found["P1"]["url"] == "https://a.example.com/2"
    assert found["P1"]["note"] == ("2026-12-16 Laramie Range wind farm returns; "
                                   "2026-10-15 Laramie Range wind farm withdrawn")


def test_a_headline_older_than_the_last_check_is_not_news(tmp_path):
    news = one(tmp_path, "Williams County lifts ban on solar farms")
    r = rule(currency="in_force")
    assert set(ln.later_news([], [r], news)[1]) == {"R1"}
    assert ln.later_news([], [{**r, "status_checked_on": "2026-12-20"}], news)[1] == {}


def test_later_news_puts_a_record_first_and_gives_its_address():
    later = {"P1": {"url": "https://a.example.com/2", "note": "2026-12-16 Withdrawn"}}
    rows = vw.outcome_rows([project("Old Wind", source_record_id="P0", outcome="blocked_unverified"),
                            project("Laramie Range Wind Project")], set(), later=later, today=date(2026, 12, 27))
    assert [(r["source_record_id"], r["located_url"], r["later_news"]) for r in rows] == [
        ("P1", "https://a.example.com/2", "2026-12-16 Withdrawn"), ("P0", "", "")]
    rows = vw.outcome_rows([project("X")], set(), {"P1": "https://county.gov/doc"}, later=later)
    assert rows[0]["located_url"] == "https://county.gov/doc"             # an address someone chose is kept


def test_a_checked_rule_comes_back_when_news_says_it_changed():
    later = {"R1": {"url": "https://a.example.com/2", "note": "2026-12-16 Lifted"}}
    r = rule(currency="in_force", status="active")
    assert vw.restriction_rows([r], {"R1"}) == []
    row, = vw.restriction_rows([r], {"R1"}, later=later)
    assert row["later_news"] == "2026-12-16 Lifted" and row["located_url"] == "https://a.example.com/2"


def test_a_decision_two_date_readings_agreed_on_locates_the_outcome_document():
    ps = [project("Old Wind", id="con_1", source_record_id="P0"), project("Open Solar", id="con_2", source_record_id="P2")]
    readings = [{"key": "con_1", "decision_status": "blocked", "decision_url": "https://county.gov/denial"},
                {"key": "con_2", "decision_status": "pending", "decision_url": "https://county.gov/agenda"},
                {"key": "con_gone", "decision_status": "blocked", "decision_url": "https://county.gov/x"}]
    dated = vw.dated_decisions(ps, readings)
    assert dated == {"P0": "https://county.gov/denial"}                  # a pending reading settles nothing
    rows = {r["source_record_id"]: r for r in vw.outcome_rows(ps, set(), dated=dated)}
    assert rows["P0"]["located_url"] == "https://county.gov/denial" and rows["P2"]["located_url"] == ""
    assert rows["P0"]["outcome"] == ps[0]["outcome"]                     # a lead, never a change
    later = {"P0": {"url": "https://a.example.com/2", "note": "2026-12-16 Withdrawn"}}
    assert vw.outcome_rows(ps, set(), dated=dated, later=later)[0]["located_url"] == "https://a.example.com/2"


def test_projects_with_no_source_record_id_each_get_their_own_row(tmp_path):
    ps = [project("Laramie Range Wind Project", id="con_1", source_record_id=""),
          project("Open Solar", id="con_2", source_record_id="", outcome="advanced_unverified")]
    dated = vw.dated_decisions(ps, [{"key": "con_2", "decision_status": "advanced", "decision_url": "https://county.gov/a"}])
    later, _ = ln.later_news(ps, [], one(tmp_path, "Laramie Range wind farm withdrawn"))
    rows = {r["source_record_id"]: r for r in vw.outcome_rows(ps, set(), dated=dated, later=later)}
    assert rows["con_2"]["located_url"] == "https://county.gov/a"
    assert rows["con_1"]["later_news"] and not rows["con_2"]["later_news"]
    assert set(vw.outcome_rows(ps, {"con_1"})[0].items()) >= {("source_record_id", "con_2")}
