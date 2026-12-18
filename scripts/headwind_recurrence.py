"""A forward Headwind target: a new severe rule within 12 months, earlier rules as an input.

The registered Renewable Headwind Model (config/county_model_registration.json)
ranks how much a county resembles counties that have restricted. Its yearly
backtests (scripts/headwind_forward.py) ask a forward question, but only of
counties that never restricted: a county drops out of the frame in the year
of its first severe rule. Price asked on 2026-12-18 whether the score should
instead say what happens next, given a new development. This module tests
that framing on the same footing as stage two of the model program: every
challenger is fit only on years before the test year and scored on it.

The unit is a county-year, for every county with no undated severe rule
(an undated rule cannot be placed before or after a year). The event is a
severe rule (severity 3 or 4) dated in year t, first or not: a new
instrument, counted from the rules in force today and the ones since ended
(county_labels.label_restrictions). Each county-year reads the county as it
stood at the start of t (headwind_forward.year_values) plus three measures
of its own record before t:

  prior_severe        1 when a severe rule is dated before t
  log1p_prior_n       log(1 + the severe instruments dated before t)
  recent_severe_3y    1 when one is dated in t - 3 to t - 1

Challengers, each scored on the test year's events
  resemblance     the current framing: the registered pool fit, as of t, on
                  whether the county already has a severe rule dated before t,
                  and its score read as a ranking of year t's new rules
  forward_pool    a yearly logistic regression on the county-years before t,
                  the registered pool, every county in the frame
  forward_prior   forward_pool plus the three prior-rule measures

Rule: config/model_program.json, stage_three (the promotion rule's AUC gain
and years needed). forward_prior passes when it beats both other
challengers by that gain on that many test years. A pass is reported; the
registration amendment that would change what the published score means is
a separate step.

Writes (internal)
  data/model/headwind_recurrence.json
  data/model/headwind_recurrence.md

Usage
  python scripts/headwind_recurrence.py
"""
from __future__ import annotations

import json
import math
import statistics as st
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import county_labels  # noqa: E402
import county_restriction_model as crm  # noqa: E402
import headwind_forward as hf  # noqa: E402
import headwind_inputs  # noqa: E402
from common import ROOT, read_csv  # noqa: E402

PROGRAM_PATH = ROOT / "config" / "model_program.json"
JSON_PATH = ROOT / "data" / "model" / "headwind_recurrence.json"
REPORT_PATH = ROOT / "data" / "model" / "headwind_recurrence.md"
PRIOR = ["prior_severe", "log1p_prior_n", "recent_severe_3y"]
CHALLENGERS = ("resemblance", "forward_pool", "forward_prior")


def severe_years(restrictions: list[dict]) -> tuple[dict[str, dict[str, int]], set[str]]:
    """fips -> {instrument: year} for dated severe rules; and the counties
    with an undated one."""
    years: dict[str, dict[str, int]] = {}
    undated: set[str] = set()
    for i, r in enumerate(restrictions):
        if r.get("severity_score") not in county_labels.SEVERE:
            continue
        y = county_labels.year_of(r)
        iid = r.get("instrument_id") or r.get("id") or f"row{i}"
        for f in county_labels.counties_of(r):
            if y is None:
                undated.add(f)
            else:
                cur = years.setdefault(f, {})
                cur[iid] = min(y, cur.get(iid, y))
    return years, undated


def prior_values(ys: list[int], t: int) -> dict[str, float]:
    before = [y for y in ys if y < t]
    return {"prior_severe": float(bool(before)), "log1p_prior_n": math.log1p(len(before)),
            "recent_severe_3y": float(any(t - 3 <= y < t for y in before))}


def panel(covariates: list[dict], restrictions: list[dict], years: range, pool: list[str]) -> dict[int, dict]:
    """year -> {fips, x (pool), xp (pool + prior), y (a severe rule dated t),
    yr (a severe rule dated before t)}."""
    by_county, undated = severe_years(restrictions)
    first = {f: min(d.values()) for f, d in by_county.items() if f not in undated}
    loaded = {n: i for n, i in headwind_inputs.load(every=True).items() if n in pool}
    fips = [c["county_fips"] for c in covariates if c["county_fips"] not in undated]
    out = {}
    for t in years:
        vals = hf.year_values(covariates, t, first, pool, loaded)
        x, _ = crm.matrix(fips, vals, pool)
        pv = [prior_values(list(by_county.get(f, {}).values()), t) for f in fips]
        xp = np.hstack([x, np.array([[p[k] for k in PRIOR] for p in pv])])
        y = np.array([int(any(v == t for v in by_county.get(f, {}).values())) for f in fips])
        yr = np.array([int(p["prior_severe"]) for p in pv])
        out[t] = {"fips": fips, "x": x, "xp": xp, "y": y, "yr": yr}
    return out


def predict(p: dict, t: int, train: list[int], c: float) -> dict[str, np.ndarray]:
    out = {}
    if 0 < p[t]["yr"].sum() < len(p[t]["yr"]):
        out["resemblance"] = hf._fit(p[t]["x"], p[t]["yr"], c).predict_proba(p[t]["x"])[:, 1]
    for name, key in (("forward_pool", "x"), ("forward_prior", "xp")):
        x = np.vstack([p[s][key] for s in train])
        y = np.concatenate([p[s]["y"] for s in train])
        out[name] = hf._fit(x, y, c).predict_proba(p[t][key])[:, 1]
    return out


def run(p: dict, spec: dict) -> dict:
    s2, s3 = spec["stage_two"], spec["stage_three"]
    results: dict[str, dict] = {}
    for t in s2["test_years"]:
        train = list(range(s2["first_train_year"], t))
        for name, pr in predict(p, t, train, s2["C"]).items():
            m = hf.measures(pr, p[t]["y"])
            m["repeat_events"] = int(((p[t]["y"] == 1) & (p[t]["yr"] == 1)).sum())
            results.setdefault(name, {})[str(t)] = m
    gain, need = s3["auc_gain_min"], s3["years_needed"]
    wins = {}
    for other in ("resemblance", "forward_pool"):
        wins[other] = sum(1 for t in map(str, s2["test_years"])
                          if results.get(other, {}).get(t, {}).get("auc") is not None
                          and results["forward_prior"][t]["auc"] >= results[other][t]["auc"] + gain)
    verdicts = {name: {"median_auc": round(st.median([m["auc"] for m in by.values() if m["auc"] is not None]), 4),
                       "median_brier_skill": round(st.median([m["brier_skill"] for m in by.values()]), 4)}
                for name, by in results.items()}
    passes = all(w >= need for w in wins.values())
    return {"test_years": s2["test_years"], "rule": {"auc_gain_min": gain, "years_needed": need},
            "results": results, "verdicts": verdicts, "forward_prior_wins": wins, "passes": passes,
            "frame_note": f"{len(p[s2['test_years'][0]]['fips'])} counties (those with no undated severe rule)"}


def report(out: dict) -> str:
    r = out["rule"]
    lines = ["# Headwind forward target: a new severe rule within 12 months", "",
             "Built by `scripts/headwind_recurrence.py`. Internal. Every county-year in the frame "
             f"({out['frame_note']}); the event is a severe rule dated in the test year, first or not. "
             "Each challenger is fit only on what was known before the test year.", "",
             f"Rule: forward_prior passes when its AUC beats both other challengers by {r['auc_gain_min']} or "
             f"more on at least {r['years_needed']} of {len(out['test_years'])} test years.", "",
             "| Challenger | Test year | Counties | Events | Of them, repeat | AUC | Brier skill | ECE | Mean chance |",
             "|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    for name, by in out["results"].items():
        for t, m in by.items():
            lines.append(f"| {name} | {t} | {m['n']} | {m['events']} | {m['repeat_events']} | {m['auc']} "
                         f"| {m['brier_skill']} | {m['ece']} | {m['mean_chance']} |")
    lines += ["", "| Challenger | Median AUC | Median Brier skill |", "|---|---:|---:|"]
    for name, v in out["verdicts"].items():
        lines.append(f"| {name} | {v['median_auc']} | {v['median_brier_skill']} |")
    w = out["forward_prior_wins"]
    lines += ["", f"forward_prior beats resemblance on {w['resemblance']} test year(s) and forward_pool on "
              f"{w['forward_pool']}. Passes: {'yes' if out['passes'] else 'no'}.", ""]
    return "\n".join(lines)


def main() -> int:
    spec = json.loads(PROGRAM_PATH.read_text(encoding="utf-8"))["models"]["headwind_county"]
    s2 = spec["stage_two"]
    years = range(s2["first_train_year"], max(s2["test_years"]) + 1)
    p = panel(read_csv(crm.COVARIATES_PATH), county_labels.label_restrictions(), years, crm.POOL)
    out = run(p, spec)
    JSON_PATH.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    REPORT_PATH.write_text(report(out), encoding="utf-8")
    for name, v in out["verdicts"].items():
        print(f"{name}: median AUC {v['median_auc']}, median Brier skill {v['median_brier_skill']}")
    print(f"forward_prior wins {out['forward_prior_wins']}; passes {out['passes']}")
    print(f"Wrote {JSON_PATH.relative_to(ROOT)}, {REPORT_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
