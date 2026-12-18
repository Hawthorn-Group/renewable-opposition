"""Headwind drivers (scripts/headwind_gap.py): which profile inputs pull a
county's Renewable Headwind score toward its band."""
import json

import headwind_gap as hg
from common import ROOT

CFG = json.loads((ROOT / "config" / "headwind_gap.json").read_text(encoding="utf-8"))


def _pulls(**kw):
    """variable -> (z, pull, raw)"""
    return [(n, z, p, raw) for n, (z, p, raw) in kw.items()]


def test_lower_band_names_the_largest_downward_pulls():
    pulls = _pulls(log1p_queue_mw=(-1.7, -0.40, 0.0), state_severe_share=(-0.5, -0.32, 0.1),
                   neighbor_severe_share=(-0.8, -0.25, 0.0), log_population=(-0.9, -0.24, 9.0),
                   pct_bachelors_plus=(-1.4, 0.14, 9.8))
    out = hg.drivers("lower", pulls, CFG)
    assert out.split(hg.SEP) == ["no grid connection requests", "few counties in its state with severe rules",
                                 "no neighboring county with severe rules"]


def test_higher_band_names_upward_pulls():
    pulls = _pulls(log_population=(1.5, 0.42, 12.0), log1p_queue_mw=(1.2, 0.27, 6.0),
                   in_poverty_pct=(0.5, -0.2, 18.0))
    assert hg.drivers("higher", pulls, CFG) == "a large population; many grid connection requests"


def test_nothing_for_the_typical_band_small_pulls_or_no_model():
    pulls = _pulls(log_population=(-1.0, -0.3, 9.0))
    assert hg.drivers("typical", pulls, CFG) == ""
    assert hg.drivers("higher", pulls, CFG) == ""
    assert hg.drivers("", pulls, CFG) == ""
    assert hg.drivers("lower", _pulls(log_population=(-0.1, -0.01, 9.0)), CFG) == ""
    assert hg.drivers("lower", None, CFG) == ""


def test_every_pool_variable_has_both_phrases_and_the_model_matches_the_profile_column():
    import county_record_score as rs
    reg = json.loads((ROOT / "config" / "county_model_registration.json").read_text(encoding="utf-8"))
    pool = [k for k in reg["variables"] if not k.startswith("_")]
    for v in pool:
        assert {"low", "high"} <= set(CFG["phrases"].get(v, {})), v
    assert f"{CFG['label']}__{CFG['run']}" == rs.PROFILE_COLUMN


def test_annotate_sets_the_column_on_every_row():
    rows = [{"county_fips": "1", "headwind_band": "higher"},
            {"county_fips": "2", "headwind_band": "lower"}]
    hg.annotate(rows, CFG, {"1": _pulls(in_local_govts=(2.0, 0.4, 3.0))})
    assert [r["headwind_drivers"] for r in rows] == ["many local governments", ""]
