import csv
import io

import build_sabin_seeds as bss
import build_seed_outputs as bso
import county_labels as cl
import ended_restrictions as er
import fetch_moratorium_nation as fmn

MN_FIELDS = ["state", "state_abbrev", "jurisdiction", "jurisdiction_type", "date_enacted_iso", "enacted_status",
             "moratorium_id", "sectors", "legal_basis", "trigger", "current_status", "has_verify_tags",
             "current_end_date_iso", "latitude", "longitude"]


def mn_csv(rows: list[dict]) -> str:
    out = io.StringIO()
    w = csv.DictWriter(out, MN_FIELDS)
    w.writeheader()
    for r in rows:
        w.writerow({f: r.get(f, "") for f in MN_FIELDS})
    return out.getvalue()


def mn(mid: str, status: str, sectors: str = '["solar"]') -> dict:
    return {"state": "Iowa", "state_abbrev": "IA", "jurisdiction": f"Place {mid}", "jurisdiction_type": "Town",
            "date_enacted_iso": "2022-05-01", "enacted_status": status, "moratorium_id": mid, "sectors": sectors}


def sabin(rid: str, status: str, mechanism: str = "moratorium (solar)") -> dict:
    return {"record_id": rid, "state": "IA", "county": "Linn County", "municipality": "",
            "extraction_source_section": "local_restrictions", "policy_mechanism": mechanism,
            "technology": "solar", "status": status, "adopted_or_event_date_text": "October 2022",
            "short_description": "Linn County adopted a moratorium on utility-scale solar.",
            "long_description": "In October 2022, Linn County adopted a moratorium on utility-scale solar.",
            "has_litigation": "", "notes": ""}


def test_moratorium_nation_keeps_ended_instruments_apart_from_the_seed():
    text = mn_csv([mn("a", "active"), mn("b", "expired"), mn("c", "replaced", '["wind", "data_center"]'),
                   mn("d", "rescinded"), mn("e", "expired", '["data_center"]')])
    kept, excluded = fmn.transform(text)
    assert [r["moratorium_id"] for r in kept] == ["a"]
    ended = fmn.ended_rows(text)
    assert [(r["moratorium_id"], r["technology"], r["status"], r["ended_status"]) for r in ended] == [
        ("b", "solar", "expired", "expired"), ("c", "wind", "lifted", "replaced"),
        ("d", "solar", "lifted", "rescinded")]
    assert all(r["severity_score"] == 4 for r in ended)


def test_sabin_ended_rows_are_built_only_when_asked_and_scored_as_in_force():
    records = [sabin("REC-1", "expired"), sabin("REC-2", "in_force"), sabin("REC-3", "cancelled")]
    seed, review, _ = bss.build_restrictions(records, {})
    ended: list[dict] = []
    seed2, review2, _ = bss.build_restrictions(records, {}, ended=ended)
    assert seed == seed2 and review == review2
    assert [r["source_record_id"] for r in seed] == ["REC-2"]
    assert [(r["source_record_id"], r["status"], r["severity_score"]) for r in ended] == [("REC-1", "expired", 4)]


def test_build_skips_instruments_the_seed_already_carries_and_sabin_duplicates():
    text = mn_csv([mn("live", "expired"), mn("gone", "expired")])
    seed = [{"moratorium_id": "live", "source": fmn.SOURCE_LABEL, "jurisdiction": "Place live",
             "jurisdiction_type": "Town", "state": "IA", "technology": "solar"}]
    rows = er.build([sabin("REC-1", "expired")], seed, text)
    assert sorted(r.get("moratorium_id") or r.get("source_record_id") for r in rows) == ["REC-1", "gone"]
    assert all(r["ended_status"] for r in rows)


def test_labels_count_an_ended_severe_rule():
    frame = [{"county_fips": "19113", "state": "IA", "county": "Linn County"}]
    ended = {"severity_score": "4", "date_text": "October 2022", "county_fips_all": "19113",
             "source": "Sabin Center", "ended_status": "expired"}
    without = cl.label_rows([], frame)[0]
    with_ended = cl.label_rows([ended], frame)[0]
    assert (without["has_severe"], without["new_severe_2022_2025"]) == (0, 0)
    assert (with_ended["has_severe"], with_ended["new_severe_2022_2025"], with_ended["n_severe_ended"]) == (1, 1, 1)


def _seed(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, sorted({k for r in rows for k in r}) or ["state"])
        w.writeheader()
        w.writerows(rows)


def test_an_ended_rule_never_builds_as_in_force_and_never_blocks_a_live_one(tmp_path, monkeypatch):
    live, _ = fmn.transform(mn_csv([mn("a", "active"), mn("b", "active")]))
    ended = fmn.ended_rows(mn_csv([mn("b", "expired"), mn("c", "expired")]))
    for r in live + ended:
        r["description"] = "A moratorium on solar."
    _seed(tmp_path / "restrictions_seed.csv", live)
    _seed(tmp_path / "ended.csv", ended)
    monkeypatch.setattr(bso, "SEED_DIR", tmp_path)
    monkeypatch.setattr(bso, "ENDED_SEED", tmp_path / "ended.csv")
    for name in ("apply_restriction_sources", "apply_date_resolutions"):
        monkeypatch.setattr(bso.resolutions, name, lambda rows, retired=None: [])

    def older_reading(rows, retired=None):
        for r in rows:
            r["status"] = "active"      # a reading taken while each rule was in force
        return []

    monkeypatch.setattr(bso.resolutions, "apply_status_resolutions", older_reading)
    out: list[dict] = []
    rows, errors = bso.build_entity("restrictions", "restrictions_seed.csv", ended=out)
    assert errors == []
    assert sorted(r["moratorium_id"] for r in rows) == ["a", "b"]
    assert [(r["moratorium_id"], r["status"]) for r in out] == [("c", "expired")]
