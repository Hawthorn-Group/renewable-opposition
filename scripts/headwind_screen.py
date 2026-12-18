"""Wide screen of outside county variables for the Headwind county model.

docs/model_program.md, stage three ("The wide screen"). The promotion rule
(scripts/headwind_promotion.py) trials a handful of plug-in inputs at full
cost (ten shuffled controls each). This script puts a whole table of outside
county variables through the same rolling-origin yearly backtests cheaply,
so only the few that show a gain reach the full rule.

The table is any wide county file keyed by five-digit FIPS: the first is the
data-centers model's county feature table (data/county_features_expanded.csv
in pricephillips/data-centers, with its catalog), read from a local checkout
and never copied here. config/model_program.json
(headwind_county.stage_three.screen) names the file, the columns left out and
why, and the thresholds. A new table is one more entry there.

Steps, all on the stage two test years (each fit on county-years before the
test year, scored on that year):
  1. screen    every eligible variable is added to the registered pool on its
               own: AUC gain per test year, and whether its coefficient keeps
               one sign. No shuffled controls.
  2. shortlist the variables whose median gain and years with a gain pass the
               screen thresholds go through the full promotion rule
               (headwind_promotion.trial), shuffled controls included.
  3. bundles   the pool plus several variables at once, to answer "would a
               model with more variables rank better": the rule's passers, the
               whole shortlist, every eligible variable with the pool's L2
               penalty, and every eligible variable with an L1 penalty chosen
               on the last training year. Each is scored on the test years and,
               fit on every year through the last test year, on the next year
               (the confirmation year, partly observed), which no step of the
               screen looked at.

Static values (measured once, mostly recently) stand in for every year, as the
ACS attributes in the pool do; the report says so.

Writes (internal)
  data/model/headwind_screen.json   every variable's screen, the trials, the bundles
  data/model/headwind_screen.md     the report

Usage
  python scripts/headwind_screen.py [--table dc_county_features] [--file PATH]
"""
from __future__ import annotations

import argparse
import csv
import json
import math
import statistics as st
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import county_restriction_model as crm  # noqa: E402
import headwind_forward as hf  # noqa: E402
import headwind_promotion as hp  # noqa: E402
from common import ROOT, read_csv  # noqa: E402

PROGRAM_PATH = ROOT / "config" / "model_program.json"
JSON_PATH = ROOT / "data" / "model" / "headwind_screen.json"
REPORT_PATH = ROOT / "data" / "model" / "headwind_screen.md"


def eligible(columns: list[str], table: dict, catalog: dict | None = None) -> tuple[list[str], dict[str, str]]:
    """The table's columns that may be screened, and why each other one is left out."""
    left_out: dict[str, str] = {}
    keep = []
    rules = table.get("exclude", {})
    for c in columns:
        if c in (table["fips_column"], *table.get("id_columns", [])):
            continue
        reason = None
        for why, pats in rules.items():
            if any(c == p or (p.endswith("*") and c.startswith(p[:-1])) for p in pats):
                reason = why
                break
        if reason is None and catalog is not None:
            meta = catalog.get(c)
            if meta is None:
                reason = "not in the catalog (a label or id column)"
            elif meta.get("leakage_class", "none") != "none":
                reason = f"leakage class {meta['leakage_class']} in the source catalog"
        if reason:
            left_out[c] = reason
        else:
            keep.append(c)
    return keep, left_out


def load_table(path: Path, fips_column: str, names: list[str]) -> dict[str, dict[str, float | None]]:
    out: dict[str, dict[str, float | None]] = {}
    with path.open(encoding="utf-8", newline="") as fh:
        for r in csv.DictReader(fh):
            f = str(r[fips_column]).zfill(5)
            out[f] = {n: crm._f(r.get(n)) for n in names}
    return out


def augment(p: dict, table: dict[str, dict], names: list[str], min_coverage: float) -> tuple[dict, list[str], dict]:
    """The panel with the table's columns appended (static across years; a
    missing value takes the column median of that year's at-risk counties).
    Columns with too few values or one value only are dropped."""
    fips_all = p[min(p)]["fips"]
    usable, dropped = [], {}
    for n in names:
        vals = [table.get(f, {}).get(n) for f in fips_all]
        have = [v for v in vals if v is not None and not math.isnan(v)]
        if len(have) < min_coverage * len(vals):
            dropped[n] = f"values for {len(have)} of {len(vals)} counties"
        elif len(set(have)) < 2:
            dropped[n] = "one value only"
        else:
            usable.append(n)
    out = {}
    for t, d in p.items():
        x = np.array([[np.nan if (v := table.get(f, {}).get(n)) is None else v for n in usable] for f in d["fips"]], float)
        for j in range(x.shape[1]):
            bad = np.isnan(x[:, j])
            if bad.any():
                x[bad, j] = np.nanmedian(x[:, j])
        out[t] = {**d, "x": np.hstack([d["x"], x])}
    return out, usable, dropped


def screen_one(p: dict, champ_ix: list[int], j: int, spec: dict, champ_pred: dict) -> dict:
    s2 = spec["stage_two"]
    gains, coefs = [], []
    for t in s2["test_years"]:
        train = list(range(s2["first_train_year"], t))
        px, bx = hp._fit_year(p, t, train, [*champ_ix, j], s2["C"])
        a_c, a_x = hp._auc(champ_pred[t], p[t]["y"]), hp._auc(px, p[t]["y"])
        gains.append(None if a_c is None or a_x is None else round(a_x - a_c, 4))
        coefs.append(round(float(bx[-1]), 4))
    g = [x for x in gains if x is not None]
    return {"gains": gains, "median_gain": round(st.median(g), 4) if g else None,
            "years_with_gain": sum(1 for x in g if x >= spec["stage_three"]["auc_gain_min"]),
            "years_positive": sum(1 for x in g if x > 0),
            "sign_stable": crm.is_sign_stable(coefs), "coefs": coefs}


def run(p: dict, pool: list[str], extra: list[str], spec: dict, confirm: int | None, labels: dict) -> dict:
    sc = spec["stage_three"]["screen"]
    s2 = spec["stage_two"]
    names = [*pool, *extra]
    champ_ix = list(range(len(pool)))
    champ_pred = {t: hp._fit_year(p, t, list(range(s2["first_train_year"], t)), champ_ix, s2["C"])[0]
                  for t in s2["test_years"]}
    screened = {}
    for k, n in enumerate(extra):
        screened[n] = {"label": labels.get(n, ""), **screen_one(p, champ_ix, len(pool) + k, spec, champ_pred)}
    short = [n for n, r in screened.items()
             if r["median_gain"] is not None and r["median_gain"] >= sc["median_gain_min"]
             and r["years_positive"] >= sc["years_positive_min"] and r["sign_stable"]]
    short = sorted(short, key=lambda n: -screened[n]["median_gain"])[: sc["shortlist_max"]]
    trials = [hp.trial(p, names, pool, n, spec) for n in short]
    passers = [t["candidate"] for t in trials if t["promote"]]
    bundles = hp.bundles(p, names, pool, extra, spec, confirm,
                         {"pool + rule passers": passers, "pool + shortlist": short})
    return {"screened": screened, "shortlist": short, "trials": trials, "passers": passers, "bundles": bundles}


def report(out: dict, meta: dict) -> str:
    sc = meta["screen"]
    lines = ["# Headwind wide screen (model program, stage three)", "",
             f"Built by `scripts/headwind_screen.py` on {meta['as_of']}. Internal. Table: `{meta['table']}` "
             f"({meta['source']}), {meta['n_columns']} columns: {meta['n_eligible']} screened, "
             f"{meta['n_left_out']} left out by rule, {meta['n_dropped']} dropped for missing values.", "",
             "Each variable is added on its own to the registered pool and fit, like the pool alone, on "
             f"county-years before each test year ({', '.join(str(t) for t in meta['test_years'])}), then scored "
             "on that year's first severe restrictions. The values are measured once (mostly recently) and stand "
             "in for every year, as the pool's ACS attributes do, so a variable shaped by the restrictions "
             "themselves can look better than it is. The full promotion rule and the confirmation year guard "
             "against that.", "",
             f"Shortlist rule: median AUC gain at least {sc['median_gain_min']}, a gain above zero in at least "
             f"{sc['years_positive_min']} test years, one coefficient sign in every year; at most "
             f"{sc['shortlist_max']} go on to the full rule.", "",
             "## Would more variables rank better?", "",
             f"AUC of the pool's model with each set of variables. The confirmation year ({meta['confirm']}) is "
             "the next year after the last test year, partly observed so far; no step of this screen looked at it.",
             "", *hp.bundle_table(out["bundles"], meta["test_years"], meta["confirm"])]
    lines += ["", "## The full promotion rule on the shortlist", ""]
    if out["trials"]:
        lines += ["| Candidate | Label | Years with gain | Median AUC gain | Best control gain | Sign stable "
                  "| Pool signs lost | Promote |", "|---|---|---:|---:|---:|---|---|---|"]
        for t in out["trials"]:
            lines.append(f"| {t['candidate']} | {out['screened'][t['candidate']]['label']} | {t['years_with_gain']} "
                         f"| {t['median_auc_gain']} | {t['best_control_gain']} | {hp._yn(t['candidate_sign_stable'])} "
                         f"| {', '.join(t['pool_signs_lost']) or 'none'} | {hp._yn(t['promote'])} |")
    else:
        lines.append("No variable passed the screen.")
    lines += ["", f"Passed the full rule: {', '.join(out['passers']) or 'none'}.", "",
              "## Top of the screen", "",
              "The 30 variables with the largest median gain on their own.", "",
              "| Variable | Label | Gain by test year | Median | Sign stable |", "|---|---|---|---:|---|"]
    top = sorted((r for r in out["screened"].items() if r[1]["median_gain"] is not None),
                 key=lambda kv: -kv[1]["median_gain"])[:30]
    for n, r in top:
        lines.append(f"| {n} | {r['label']} | {', '.join(str(g) for g in r['gains'])} | {r['median_gain']} "
                     f"| {hp._yn(r['sign_stable'])} |")
    lines += ["", "## Left out by rule", ""]
    by_reason: dict[str, list[str]] = {}
    for c, why in meta["left_out"].items():
        by_reason.setdefault(why, []).append(c)
    for why, cs in by_reason.items():
        lines.append(f"- {why}: {len(cs)} ({', '.join(cs[:12])}{', ...' if len(cs) > 12 else ''})")
    lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--table", default=None, help="the table's key in stage_three.screen.tables (default: the first)")
    ap.add_argument("--file", default=None, help="the table's path, if not the configured one")
    ap.add_argument("--if-changed", action="store_true",
                    help="do nothing when the table's catalog hash matches the last screen's")
    args = ap.parse_args()
    spec = json.loads(PROGRAM_PATH.read_text(encoding="utf-8"))["models"]["headwind_county"]
    sc = spec["stage_three"]["screen"]
    key = args.table or next(iter(sc["tables"]))
    table = sc["tables"][key]
    path = Path(args.file or (ROOT / table["file"]))
    if not path.exists():
        print(f"{path} not found: check out {table['source']} beside this repository or pass --file.")
        return 1
    catalog, content_hash = None, None
    if table.get("catalog"):
        cpath = path.parent / Path(table["catalog"]).name if args.file else ROOT / table["catalog"]
        if cpath.exists():
            cat = json.loads(cpath.read_text(encoding="utf-8"))
            catalog, content_hash = cat.get("features"), cat.get("content_hash")
    if args.if_changed and content_hash and JSON_PATH.exists():
        last = json.loads(JSON_PATH.read_text(encoding="utf-8")).get("meta", {})
        if last.get("table") == key and last.get("content_hash") == content_hash:
            print(f"{key}: catalog hash {content_hash} unchanged since the last screen; nothing to do")
            return 0
    with path.open(encoding="utf-8", newline="") as fh:
        columns = next(csv.reader(fh))
    names, left_out = eligible(columns, table, catalog)
    data = load_table(path, table["fips_column"], names)
    s2 = spec["stage_two"]
    confirm = max(s2["test_years"]) + 1
    pool = list(crm.POOL)
    p = hf.panel(read_csv(crm.COVARIATES_PATH), hf.county_labels.label_restrictions(),
                 range(s2["first_train_year"], confirm + 1), pool)
    p, usable, dropped = augment(p, data, names, sc["min_coverage"])
    labels = {n: (catalog or {}).get(n, {}).get("label", "") for n in usable}
    out = run(p, pool, usable, spec, confirm, labels)
    meta = {"as_of": str(np.datetime64("today")), "table": key, "source": table["source"],
            "content_hash": content_hash,
            "n_columns": len(columns), "n_eligible": len(usable), "n_left_out": len(left_out),
            "n_dropped": len(dropped), "left_out": {**left_out, **{k: f"dropped: {v}" for k, v in dropped.items()}},
            "test_years": s2["test_years"], "confirm": confirm, "screen": sc}
    JSON_PATH.write_text(json.dumps({"meta": meta, **out}, indent=2) + "\n", encoding="utf-8")
    REPORT_PATH.write_text(report(out, meta), encoding="utf-8")
    for name, b in out["bundles"].items():
        print(f"{name}: median test AUC {b['median_test_auc']}, confirmation {b['confirmation_auc']}")
    print(f"Screened {len(usable)}; shortlist {len(out['shortlist'])}; passed the rule: {out['passers'] or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
