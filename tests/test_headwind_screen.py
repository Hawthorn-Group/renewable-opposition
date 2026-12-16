"""The wide screen (scripts/headwind_screen.py) and the promotion rule's
bundles (scripts/headwind_promotion.py): a whole table of outside variables,
screened cheaply, and the pool tested with many variables at once."""
import json

import numpy as np

import headwind_promotion as hp
import headwind_screen as hs
from common import ROOT


def spec():
    return {"stage_two": {"first_train_year": 2010, "test_years": [2021, 2022, 2023], "C": 1.0},
            "stage_three": {"auc_gain_min": 0.01, "years_needed": 2, "calibration_stage": "pilot", "shuffles": 3,
                            "seed": 0, "candidates": [],
                            "screen": {"median_gain_min": 0.005, "years_positive_min": 2, "shortlist_max": 5,
                                       "min_coverage": 0.9}},
            "stages": [{"stage": "pilot", "ece_max": 0.10}]}


def panel(seed=0, n=600, last=2024):
    """Column 0 is the pool's signal; the table adds b (a real signal) and noise."""
    rng = np.random.default_rng(seed)
    fips = [f"{i:05d}" for i in range(n)]
    b, noise = rng.normal(size=n), rng.normal(size=n)
    p = {}
    for t in range(2010, last + 1):
        a = rng.normal(size=n)
        z = -3.0 + 1.0 * a + 1.2 * b
        y = (rng.random(n) < 1 / (1 + np.exp(-z))).astype(int)
        p[t] = {"fips": fips, "x": a.reshape(-1, 1), "y": y, "y4": y}
    table = {f: {"b": float(b[i]), "noise": float(noise[i]), "sparse": (1.0 if i < 10 else None),
                 "flat": 2.0} for i, f in enumerate(fips)}
    return p, table


def test_eligible_applies_rules_then_the_catalog():
    table = {"fips_column": "fips", "id_columns": ["state"],
             "exclude": {"policy": ["race_share"], "outcome": ["nrel_*"]}}
    cat = {"ok": {"leakage_class": "none"}, "late": {"leakage_class": "pre_outcome"},
           "race_share": {"leakage_class": "none"}, "nrel_ban": {"leakage_class": "none"}}
    keep, out = hs.eligible(["fips", "state", "ok", "late", "race_share", "nrel_ban", "label"], table, cat)
    assert keep == ["ok"]
    assert out["race_share"] == "policy" and out["nrel_ban"] == "outcome"
    assert "pre_outcome" in out["late"] and "catalog" in out["label"]


def test_augment_drops_thin_and_flat_columns_and_fills_medians():
    p, table = panel()
    q, usable, dropped = hs.augment(p, table, ["b", "noise", "sparse", "flat"], 0.9)
    assert usable == ["b", "noise"] and set(dropped) == {"sparse", "flat"}
    assert q[2015]["x"].shape == (600, 3) and not np.isnan(q[2015]["x"]).any()


def test_the_screen_shortlists_a_real_signal_not_noise():
    p, table = panel()
    q, usable, _ = hs.augment(p, table, ["b", "noise"], 0.9)
    out = hs.run(q, ["a"], usable, spec(), 2024, {"b": "real", "noise": "none"})
    assert out["shortlist"] == ["b"]
    assert out["passers"] == ["b"]
    assert out["screened"]["noise"]["median_gain"] < 0.005
    b = out["bundles"]
    assert set(b) >= {"pool alone", "pool + rule passers", "pool + every candidate (L2)", "pool + every candidate (L1)"}
    assert b["pool + rule passers"]["confirmation_auc"] > b["pool alone"]["confirmation_auc"]
    assert "pool + rule passers" in hp.beating(b)


def test_bundles_without_a_confirmation_year_never_beat_the_pool():
    p, table = panel(last=2023)
    q, usable, _ = hs.augment(p, table, ["b"], 0.9)
    b = hp.bundles(q, ["a", "b"], ["a"], ["b"], spec(), 2024)
    assert b["pool alone"]["confirmation_auc"] is None
    assert hp.beating(b) == []


def test_the_real_config_names_a_screen_table_and_leaves_race_out():
    s3 = json.loads((ROOT / "config" / "model_program.json").read_text())["models"]["headwind_county"]["stage_three"]
    sc = s3["screen"]
    for k in ("median_gain_min", "years_positive_min", "shortlist_max", "min_coverage", "tables"):
        assert k in sc
    for t in sc["tables"].values():
        policy = [v for k, v in t["exclude"].items() if k.startswith("policy")]
        assert policy and "plg_acs_nh_white_share" in policy[0]
