"""What drives a county's Renewable Headwind band.

For a county in the lower or higher band, name the two or three profile
inputs that pull its score that way. The portal uses them to say why the
score and the county record disagree when they do (strict rules but a
profile unlike restricting counties, or few rules but a profile like them).
Everything it weighs is in config/headwind_gap.json.

An input's pull is its full-fit coefficient in the scored model
(data/model/county_restriction_metrics.json) times the county's value
standardized over every county, as the model's own scaler does it. The score
reads the county's profile, never its own rules, so the phrases describe the
profile only.

Reads   config/headwind_gap.json, data/model/county_restriction_metrics.json,
        data/reference/county_covariates.csv (through county_restriction_model)
Writes  nothing; county_record_score.py writes the headwind_drivers column
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config" / "headwind_gap.json"
SEP = "; "


def load_config() -> dict:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def pulls(cfg: dict) -> dict[str, list[tuple[str, float, float, float]]]:
    """fips -> [(variable, z, pull, raw)] for the configured model, or {} when
    the model stopped or did not choose variables."""
    import numpy as np

    import county_restriction_model as crm

    metrics = json.loads(crm.METRICS_PATH.read_text(encoding="utf-8"))
    res = next((r for r in metrics["results"] if r["label"] == cfg["label"] and r["run"] == cfg["run"]), None)
    if not res or res.get("stopped") or not res.get("coefficients"):
        return {}
    names = list(res["coefficients"])
    cov = crm.read_csv(crm.COVARIATES_PATH)
    fips = [c["county_fips"] for c in cov]
    x, _ = crm.matrix(fips, crm.variables(cov, None), crm.POOL)
    xs = x[:, [crm.POOL.index(n) for n in names]]
    sd = xs.std(0)
    sd[sd == 0] = 1.0
    z = (xs - xs.mean(0)) / sd
    b = np.array([res["coefficients"][n]["full_fit"] for n in names])
    p = z * b
    return {f: [(n, float(z[i, j]), float(p[i, j]), float(xs[i, j])) for j, n in enumerate(names)]
            for i, f in enumerate(fips)}


def phrase(cfg: dict, var: str, z: float, raw: float) -> str:
    ph = cfg["phrases"].get(var)
    if not ph:
        return ""
    if raw == 0 and ph.get("zero"):
        return ph["zero"]
    return ph["high"] if z > 0 else ph["low"]


def drivers(band: str, county_pulls, cfg: dict) -> str:
    """The inputs that pull the score toward its band, joined by SEP, or blank."""
    way = cfg["bands"].get(band)
    if way is None or not county_pulls:
        return ""
    sign = -1 if way == "down" else 1
    picked = sorted((t for t in county_pulls if sign * t[2] >= cfg["min_pull"]), key=lambda t: -sign * t[2])
    out = []
    for var, z, _, raw in picked:
        p = phrase(cfg, var, z, raw)
        if p and p not in out:
            out.append(p)
        if len(out) >= cfg["max_inputs"]:
            break
    return SEP.join(out)


def annotate(rows: list[dict], cfg: dict | None = None, by_fips: dict | None = None) -> None:
    """Set headwind_drivers on every record score row."""
    cfg = cfg or load_config()
    by_fips = pulls(cfg) if by_fips is None else by_fips
    for r in rows:
        r["headwind_drivers"] = drivers(r.get("headwind_band", ""), by_fips.get(r["county_fips"]), cfg)
