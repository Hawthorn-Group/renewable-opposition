"""The detection audit (scripts/detection_audit.py): a fixed random sample, a
search that never sees the record, and a match that suits renewables rules."""
import copy

import pytest

import detection_audit as da
from common import read_csv

CFG = da.config()


def finding(**kw):
    base = {"finding_id": "da-01001-1", "county_fips": "01001", "state": "MI", "county": "X",
            "government": "Hillsdale Township", "government_level": "township", "technology": "solar",
            "restriction_type": "setback", "detail": "500 ft", "enacted_on": "2024-05-01", "status": "in_force",
            "ended_on": "", "source_kind": "instrument", "source_url": "https://example.gov/a", "quote": "500 feet",
            "auditor": "agent:detection-auditor-1 (Claude Code, 2026-12-27)", "review": "confirmed", "reviewer": "",
            "reviewed_on": "", "review_note": ""}
    return {**base, **kw}


def rule(**kw):
    base = {"county_fips": "01001", "id": "r1", "layer": "published", "state": "MI", "jurisdiction": "Hillsdale",
            "jurisdiction_type": "Municipality", "technology": "solar", "restriction_type": "height_limit",
            "enacted": "", "ends_on": "", "source": "s"}
    return {**base, **kw}


def held(f, r):
    return da.held_technologies(f, [r], CFG)


def test_the_committed_sample_is_the_registered_draw():
    drawn = da.draw(read_csv(da.COVARIATES), read_csv(da.GOVERNMENTS), CFG)
    kept = read_csv(da.SAMPLE)
    assert [str(r["order"]) for r in drawn] == [r["order"] for r in kept]
    assert len({r["county_fips"] for r in kept}) == CFG["bands"] * CFG["per_band"]
    assert [r["band"] for r in kept[:5]] == ["1", "2", "3", "4", "5"], "any prefix is balanced"


def test_a_frame_with_known_sizes_draws_the_same_counties_twice():
    frame = [{"county_fips": f"{i:05d}", "state": "OH", "county": str(i), "population": str(1000 + i)}
             for i in range(500)]
    towns = [{"county_fips": "00001", "kind": "county_subdivision", "state": s, "name": n, "funcstat": f}
             for s, n, f in (("OH", "A township", "A"), ("OH", "B township", "B"), ("KS", "C township", "A"))]
    a, b = da.draw(frame, towns, CFG), da.draw(list(reversed(frame)), towns, CFG)
    assert a == b and {r["band_size"] for r in a} == {100}
    named = {r["county_fips"]: r["named_governments"] for r in da.draw(frame[:200], towns, CFG)}
    assert named["00001"] == "A township", "only active governments that can zone are named"


def test_batches_and_cards_never_show_the_record_or_the_auditor(tmp_path, monkeypatch, capsys):
    da.main(["batch", "--size", "3"])
    shown = capsys.readouterr().out
    assert "band" not in shown and "held" not in shown and "rules" not in shown
    assert not {"auditor", "review", "review_note"} & set(da.CLAIMS)


def test_an_undated_record_row_still_matches():
    """A data center assumption would fail here: data-centers matches on a date
    within 90 days, and nine in ten renewables rules on record carry none."""
    assert held(finding(), rule()) == {"solar"}
    assert held(finding(), rule(enacted="2011-01-01")) == {"solar"}, "a code amended since is the same rule"


def test_match_needs_the_government_a_technology_and_the_family():
    assert not held(finding(), rule(jurisdiction="Jackson"))
    assert not held(finding(), rule(jurisdiction_type="County")), "a county is not the township of its name"
    assert not held(finding(), rule(technology="wind"))
    assert not held(finding(), rule(restriction_type="moratorium"))
    assert held(finding(technology="solar; wind"), rule(technology="wind")) == {"wind"}


def test_a_pennsylvania_borough_is_municipal():
    f = finding(state="PA", government="Bath Borough", government_level="borough")
    assert held(f, rule(state="PA", jurisdiction="Bath"))


def test_two_dated_pauses_must_be_the_same_pause():
    f = finding(restriction_type="moratorium", enacted_on="2025-06-10")
    assert held(f, rule(restriction_type="ban_or_moratorium", enacted="2025-04-01"))
    assert not held(f, rule(restriction_type="moratorium", enacted="2022-04-01"))
    assert held(f, rule(restriction_type="moratorium", enacted="2024-08-01", ends_on="2025-12-31"))
    assert held(f, rule(restriction_type="moratorium", enacted="2025"))


@pytest.mark.parametrize("fields, scope", [
    ({"enacted_on": "2024-05"}, "window"),
    ({"enacted_on": "2024-05", "status": "ended"}, "window"),
    ({"enacted_on": "2009"}, "standing"),
    ({"enacted_on": ""}, "standing"),
    ({"enacted_on": "", "status": "unknown"}, ""),
    ({"enacted_on": "2020", "status": "ended", "ended_on": "2021"}, ""),
    ({"enacted_on": "2020", "status": "ended", "ended_on": "2026-08-01"}, "standing"),
    ({"enacted_on": "2026-07-01"}, ""),
])
def test_what_the_period_counts(fields, scope):
    assert da.in_scope(finding(**fields), CFG) == scope


def sample(n=4):
    return [{"order": i, "county_fips": f"0100{i}", "state": "MI", "county": "X", "population": str(1000 * i),
             "band": 1 if i <= n // 2 else 2, "band_size": 100 if i <= n // 2 else 300, "named_governments": ""}
            for i in range(1, n + 1)]


def log(n=4, **kw):
    return [{"county_fips": f"0100{i}", "completeness": kw.get(f"c{i}", "complete")} for i in range(1, n + 1)]


def test_the_share_is_weighted_by_band_and_counts_only_confirmed_rules():
    found = [finding(), finding(finding_id="b", county_fips="01003"),
             finding(finding_id="c", county_fips="01003", review="rejected"),
             finding(finding_id="d", county_fips="01004", review="pending")]
    m = da.analyze(sample(), log(), found, [rule()], CFG)
    assert (m["share_held"]["rules"], m["share_held"]["held"]) == (2, 1)
    assert m["share_held"]["weighted"] == 0.25, "one held at weight 50, one missed at weight 150"
    assert m["missed_ids"] == ["b"] and m["missed"]["counties_with_nothing_on_record"] == 1


def test_a_renewed_moratorium_is_one_place():
    found = [finding(restriction_type="moratorium", enacted_on=d) for d in ("2023-01-05", "2024-06-01", "2025-06-01")]
    m = da.analyze(sample(), log(), found, [rule(restriction_type="moratorium", enacted="2023-01-05")], CFG)
    assert (m["share_held"]["rules"], m["share_held"]["held"]) == (3, 1)
    assert (m["places"]["rules"], m["places"]["held"]) == (1, 1)


def test_a_county_that_could_not_be_searched_is_left_out():
    m = da.analyze(sample(), log(c1="undeterminable"), [finding()], [rule()], CFG)
    assert m["counties_searched"] == 3 and m["share_held"]["rules"] == 0
    assert m["share_held"]["weighted"] is None and "n/a" in da.report(m)


def test_two_list_estimate():
    t = da.two_lists({"a", "b", "c"}, {"b", "c", "d"}, 10)
    assert (t["both"], t["either"], t["estimated_total"]) == (2, 4, 4.3)
    assert t["interval_90"][0] >= 4


def packet():
    f = {k: v for k, v in finding().items() if k not in ("finding_id", "auditor", "review")}
    return {"packet": "audit", "agent": "agent:detection-auditor-1 (Claude Code, 2026-12-27)", "date": "2026-12-27",
            "counties": [{"county_fips": "01001", "completeness": "complete", "governments_searched": "X County",
                          "searches_run": 8, "note": "Read the code."}], "findings": [f]}


def test_a_packet_is_checked_added_and_reviewed_once_by_someone_else():
    p = packet()
    assert da.packet_problems(p, sample()) == []
    rows, found = da.add(p, [], [], sample())
    assert rows[0]["rules_found"] == 1 and found[0]["finding_id"] == "da-01001-1" and found[0]["review"] == "pending"
    with pytest.raises(SystemExit):
        da.add(p, rows, found, sample())
    verdict = {"packet": "audit_review", "agent": p["agent"], "date": "2026-12-27", "verdicts": [
        {"finding_id": "da-01001-1", "verdict": "confirmed", "note": "Read it.",
         "corrections": {"enacted_on": "2024-06-01"}}]}
    with pytest.raises(SystemExit, match="own finding"):
        da.apply_review(verdict, copy.deepcopy(found))
    verdict["agent"] = "agent:blind-reviewer-1 (Claude Code, 2026-12-27)"
    done = da.apply_review(verdict, copy.deepcopy(found))
    assert done[0]["enacted_on"] == "2024-06-01" and "from 2024-05-01 to 2024-06-01" in done[0]["review_note"]
    with pytest.raises(SystemExit, match="already confirmed"):
        da.apply_review(verdict, done)


@pytest.mark.parametrize("change, said", [
    ({"technology": "solar, wind"}, "technology"), ({"restriction_type": "pause"}, "restriction_type"),
    ({"enacted_on": "May 2024"}, "enacted_on"), ({"quote": ""}, "quote"), ({"county_fips": "99999"}, "county"),
])
def test_a_bad_finding_is_named(change, said):
    p = packet()
    p["findings"][0].update(change)
    assert any(said in x for x in da.packet_problems(p, sample()))


def test_every_finding_on_file_is_well_formed():
    known = {r["county_fips"] for r in read_csv(da.LOG)}
    ids = [r["finding_id"] for r in read_csv(da.FINDINGS)]
    assert len(ids) == len(set(ids))
    for r in read_csv(da.FINDINGS):
        assert r["county_fips"] in known and not da.value_problems(r), r["finding_id"]
        assert r["review"] == "pending" or r["reviewer"] not in ("", r["auditor"]), r["finding_id"]
