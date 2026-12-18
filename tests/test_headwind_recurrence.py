import math

import numpy as np

import headwind_recurrence as hr


def test_severe_years_counts_instruments_and_flags_undated():
    rows = [
        {"severity_score": "4", "date_text": "2019", "county_fips_all": "00001", "instrument_id": "a"},
        {"severity_score": "4", "date_text": "2019", "county_fips_all": "00001", "instrument_id": "a"},
        {"severity_score": "3", "date_enacted_iso": "2023-02-01", "county_fips_all": "00001;00002",
         "instrument_id": "b"},
        {"severity_score": "2", "date_text": "2020", "county_fips_all": "00003", "instrument_id": "c"},
        {"severity_score": "4", "date_text": "", "county_fips_all": "00004", "instrument_id": "d"},
    ]
    years, undated = hr.severe_years(rows)
    assert years == {"00001": {"a": 2019, "b": 2023}, "00002": {"b": 2023}}
    assert undated == {"00004"}


def test_prior_values_read_only_years_before_t():
    assert hr.prior_values([2019, 2023], 2023) == {
        "prior_severe": 1.0, "log1p_prior_n": math.log1p(1), "recent_severe_3y": 0.0}
    assert hr.prior_values([2021, 2023], 2024)["recent_severe_3y"] == 1.0
    assert hr.prior_values([2025], 2024) == {"prior_severe": 0.0, "log1p_prior_n": 0.0, "recent_severe_3y": 0.0}


def test_run_scores_each_challenger_on_the_test_years():
    rng = np.random.default_rng(0)
    p = {}
    for t in range(2015, 2023):
        x = rng.normal(size=(300, 2))
        prior = (rng.random(300) < 0.2).astype(int)
        y = (rng.random(300) < 0.05 + 0.2 * prior).astype(int)
        p[t] = {"fips": [str(i) for i in range(300)], "x": x, "xp": np.hstack([x, prior[:, None]]),
                "y": y, "yr": prior}
    spec = {"stage_two": {"first_train_year": 2015, "test_years": [2021, 2022], "C": 0.1},
            "stage_three": {"auc_gain_min": 0.01, "years_needed": 2}}
    out = hr.run(p, spec)
    assert set(out["results"]) == set(hr.CHALLENGERS)
    assert out["forward_prior_wins"]["forward_pool"] == 2
