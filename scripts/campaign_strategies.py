"""Campaign strategies in decided contested projects, measured against the
county conditions each project developed in (R3, R4).

Price, 2026-12-15: "is there an easy way where you can identify strategies
used in successful or failed renewable development campaigns in the past so
we can measure them given the conditions they developed in", then "since we
are selling a product, we dont need to be too conservative" and "causation is
sometimes okay".

Three steps, each a subcommand:

  cards    One card per decided project (blocked or advanced, confirmed or
           unverified): its id, state, technology and the record text the
           source published. The outcome is left off the card, so a coder is
           not steered by it (the text itself may still say what happened).
  apply    Takes two independent codings of the same cards (a drafter's and a
           blind reviewer's packet) and keeps only the codes both made, with a
           quote from each. Writes data/review/campaign_strategies.csv.
  measure  For each strategy used before the decision: how many blocked and
           advanced projects used it, the blocked share with and without it,
           and an odds ratio adjusted for the county conditions the project
           outcome model registers (scripts/project_outcome_model.py
           raw_inputs). Writes data/model/campaign_strategy_measures.csv and
           data/model/campaign_strategy_report.md.

The codebook is config/campaign_strategies.json. A code that is not marked
means the record text does not mention the strategy, not that it was not
used. The outputs stay internal: no page or client reads them.

Usage
  python scripts/campaign_strategies.py cards > cards.jsonl
  python scripts/campaign_strategies.py apply DRAFT.json REVIEW.json
  python scripts/campaign_strategies.py measure
  python scripts/campaign_strategies.py --selftest
"""
from __future__ import annotations

import json
import math
import sys

import warnings

import numpy as np

warnings.filterwarnings("ignore", category=FutureWarning)

from common import PROCESSED_DIR, ROOT, read_csv, write_csv

CODEBOOK = ROOT / "config" / "campaign_strategies.json"
CODED = ROOT / "data" / "review" / "campaign_strategies.csv"
COVARIATES = ROOT / "data" / "reference" / "county_covariates.csv"
OUT_DIR = ROOT / "data" / "model"
FIELDS = ["project_id", "state", "code", "side", "timing", "quote_drafter",
          "quote_reviewer", "drafter", "reviewer", "coded_on"]
SEED = 20261215


def _s(v) -> str:
    return "" if v is None else str(v).strip()


def codebook() -> dict:
    return json.loads(CODEBOOK.read_text(encoding="utf-8"))


def decided(projects: list[dict], book: dict) -> list[dict]:
    keep = set(book["outcomes"]["blocked"]) | set(book["outcomes"]["advanced"])
    return [p for p in projects if _s(p.get("outcome")) in keep]


def card(p: dict) -> dict:
    text = _s(p.get("long_description")) or _s(p.get("description"))
    return {"project_id": _s(p.get("id")), "state": _s(p.get("state")),
            "project_name": _s(p.get("project_name")), "technology": _s(p.get("technology")),
            "county": _s(p.get("county")), "municipality": _s(p.get("municipality")),
            "event_date_text": _s(p.get("event_date_text")), "text": text,
            "source_url": _s(p.get("source_url"))}


def cmd_cards(projects=None) -> list[dict]:
    projects = read_csv(PROCESSED_DIR / "contested_projects.csv") if projects is None else projects
    return [card(p) for p in decided(projects, codebook()) if card(p)["text"]]


# --- apply ---------------------------------------------------------------

def _index(packet: dict, known: set[str]) -> dict:
    out = {}
    for c in packet.get("codes", []):
        code = _s(c.get("code"))
        if code not in known:
            raise ValueError(f"unknown code {code!r} in {packet.get('coder')}")
        out[(_s(c.get("project_id")), code)] = c
    return out


def reconcile(draft: dict, review: dict, book: dict, cards: list[dict], coded_on: str) -> tuple[list[dict], dict]:
    """Codes both coders made on the same project. Timing agrees or becomes unclear."""
    side = {s["code"]: s["side"] for s in book["strategies"]}
    text = {c["project_id"]: c["text"] for c in cards}
    state = {c["project_id"]: c["state"] for c in cards}
    d, r = _index(draft, set(side)), _index(review, set(side))
    rows = []
    for key in sorted(set(d) & set(r)):
        pid, code = key
        qd, qr = _s(d[key].get("quote")), _s(r[key].get("quote"))
        # Each quote must be in the record text word for word, so no coder adds a fact.
        if pid not in text or qd not in text[pid] or qr not in text[pid] or not qd or not qr:
            continue
        td, tr = _s(d[key].get("timing")), _s(r[key].get("timing"))
        rows.append({"project_id": pid, "state": state[pid], "code": code, "side": side[code],
                     "timing": td if td == tr else "unclear", "quote_drafter": qd, "quote_reviewer": qr,
                     "drafter": _s(draft.get("coder")), "reviewer": _s(review.get("coder")),
                     "coded_on": coded_on})
    stats = agreement(d, r, [c["project_id"] for c in cards], list(side))
    return rows, stats


def agreement(d: dict, r: dict, ids: list[str], codes: list[str]) -> dict:
    """Per-code agreement between the two coders over every card (Cohen's kappa)."""
    out = {}
    n = len(ids)
    for code in codes:
        a = [int((i, code) in d) for i in ids]
        b = [int((i, code) in r) for i in ids]
        both = sum(x and y for x, y in zip(a, b))
        po = sum(x == y for x, y in zip(a, b)) / n if n else 0
        pa, pb = sum(a) / n if n else 0, sum(b) / n if n else 0
        pe = pa * pb + (1 - pa) * (1 - pb)
        out[code] = {"drafter": sum(a), "reviewer": sum(b), "both": both,
                     "kappa": round((po - pe) / (1 - pe), 3) if pe < 1 else None}
    return out


# --- measure -------------------------------------------------------------

def _controls(projects: list[dict], names: list[str]) -> dict:
    import project_outcome_model as pom
    cov = {_s(r.get("county_fips")): r for r in read_csv(COVARIATES)}
    return {_s(p.get("id")): [pom.raw_inputs(p, cov).get(n) for n in names] for p in projects}


def _fill(x: np.ndarray) -> np.ndarray:
    x = x.copy()
    for j in range(x.shape[1]):
        col = x[:, j]
        med = np.nanmedian(col) if np.isfinite(col).any() else 0.0
        col[~np.isfinite(col)] = med
    return x


def adjusted_or(flag: np.ndarray, ctrl: np.ndarray, y: np.ndarray, draws: int = 1000) -> dict:
    """Odds ratio of blocked for the strategy, holding the controls, with a bootstrap 90% interval."""
    from sklearn.linear_model import LogisticRegression

    def fit(idx):
        x = np.column_stack([flag[idx], _fill(ctrl[idx])])
        sd = x.std(axis=0)
        sd[sd == 0] = 1
        xs = (x - x.mean(axis=0)) / sd
        if len(set(y[idx])) < 2 or len(set(flag[idx])) < 2:
            return None
        m = LogisticRegression(C=1.0, max_iter=2000).fit(xs, y[idx])
        return math.exp(m.coef_[0][0] / sd[0])

    point = fit(np.arange(len(y)))
    rng = np.random.default_rng(SEED)
    boots = [b for b in (fit(rng.integers(0, len(y), len(y))) for _ in range(draws)) if b is not None]
    lo, hi = (np.percentile(boots, [5, 95]) if boots else (None, None))
    return {"or": point, "lo": float(lo) if lo is not None else None, "hi": float(hi) if hi is not None else None}


def measure(projects: list[dict], coded: list[dict], book: dict, confirmed_only: bool, draws: int = 1000) -> list[dict]:
    keep = set(book["outcomes"]["confirmed_only"]) if confirmed_only else \
        set(book["outcomes"]["blocked"]) | set(book["outcomes"]["advanced"])
    blocked = set(book["outcomes"]["blocked"])
    ps = [p for p in projects if _s(p.get("outcome")) in keep]
    ids = [_s(p.get("id")) for p in ps]
    y = np.array([int(_s(p.get("outcome")) in blocked) for p in ps])
    names = book["measurement"]["controls"]
    cm = _controls(ps, names)
    ctrl = np.array([[np.nan if v is None else v for v in cm[i]] for i in ids], dtype=float)
    used = {}
    for r in coded:
        if r["timing"] == "before":
            used.setdefault(r["code"], set()).add(r["project_id"])
    out = []
    for s in book["strategies"]:
        have = used.get(s["code"], set())
        flag = np.array([int(i in have) for i in ids])
        n_with, n_without = int(flag.sum()), int((1 - flag).sum())
        b_with = int((flag & y).sum())
        b_without = int(((1 - flag) & y).sum())
        row = {"code": s["code"], "side": s["side"], "label": s["label"],
               "sample": "confirmed" if confirmed_only else "confirmed_and_unverified",
               "n_projects": len(ids), "n_with": n_with, "blocked_with": b_with, "advanced_with": n_with - b_with,
               "blocked_share_with": round(b_with / n_with, 3) if n_with else None,
               "blocked_share_without": round(b_without / n_without, 3) if n_without else None,
               "odds_ratio_adj": None, "or_lo90": None, "or_hi90": None, "enough_cases": False}
        minc = book["measurement"]["min_cases_per_cell"]
        if min(b_with, n_with - b_with) >= minc // 2 and n_with >= minc:
            row["enough_cases"] = True
            res = adjusted_or(flag, ctrl, y, draws)
            row["odds_ratio_adj"] = round(res["or"], 2) if res["or"] else None
            row["or_lo90"] = round(res["lo"], 2) if res["lo"] else None
            row["or_hi90"] = round(res["hi"], 2) if res["hi"] else None
        out.append(row)
    return out


def report(rows: list[dict], stats: dict | None) -> str:
    lines = ["# Campaign strategies and outcomes (internal)", "",
             "Generated by `scripts/campaign_strategies.py measure` from `data/review/campaign_strategies.csv` "
             "and `data/processed/contested_projects.csv`. Codebook: `config/campaign_strategies.json`. "
             "Internal only: no page or client reads this file.", "",
             "Blocked share is the share of projects ending blocked. The adjusted odds ratio holds technology, "
             "capacity, year and the county conditions fixed (population density, degree share, income, 2020 vote). "
             "Above 1 goes with more blocking, below 1 with less. The interval is a 90% bootstrap interval. "
             "Codes come from record text, so a project with no code may still have used the strategy.", ""]
    for sample in ("confirmed_and_unverified", "confirmed"):
        sub = [r for r in rows if r["sample"] == sample]
        if not sub:
            continue
        lines += [f"## Sample: {sample.replace('_', ' ')} ({sub[0]['n_projects']} projects)", "",
                  "| Strategy | Side | With | Blocked | Advanced | Blocked share with | without | Adj. odds ratio (90%) |",
                  "|---|---|---:|---:|---:|---:|---:|---|"]
        for r in sub:
            orr = f"{r['odds_ratio_adj']} ({r['or_lo90']} to {r['or_hi90']})" if r["odds_ratio_adj"] else "too few cases"
            lines.append(f"| {r['label']} | {r['side']} | {r['n_with']} | {r['blocked_with']} | {r['advanced_with']} | "
                         f"{r['blocked_share_with']} | {r['blocked_share_without']} | {orr} |")
        lines.append("")
    if stats:
        lines += ["## Coder agreement", "",
                  "Each project was coded twice, by a drafter and a blind reviewer who could not see the draft. "
                  "Only codes both made are kept.", "",
                  "| Code | Drafter | Reviewer | Both | Kappa |", "|---|---:|---:|---:|---:|"]
        for code, s in stats.items():
            lines.append(f"| {code} | {s['drafter']} | {s['reviewer']} | {s['both']} | {s['kappa']} |")
        lines.append("")
    return "\n".join(lines)


def cmd_measure(draws: int = 1000) -> None:
    book = codebook()
    projects = read_csv(PROCESSED_DIR / "contested_projects.csv")
    coded = read_csv(CODED)
    rows = measure(projects, coded, book, False, draws) + measure(projects, coded, book, True, draws)
    write_csv(OUT_DIR / "campaign_strategy_measures.csv", rows, list(rows[0]))
    sp = OUT_DIR / "campaign_strategy_agreement.json"
    stats = json.loads(sp.read_text(encoding="utf-8")) if sp.exists() else None
    (OUT_DIR / "campaign_strategy_report.md").write_text(report(rows, stats), encoding="utf-8")


def selftest() -> int:
    book = codebook()
    cards = [{"project_id": "p1", "state": "OH", "text": "The developer offered a PILOT. Residents formed a group."},
             {"project_id": "p2", "state": "OH", "text": "The county denied it."}]
    draft = {"coder": "agent:d", "codes": [
        {"project_id": "p1", "code": "dev_community_payments", "timing": "before", "quote": "offered a PILOT"},
        {"project_id": "p1", "code": "opp_organised_group", "timing": "before", "quote": "formed a group"},
        {"project_id": "p2", "code": "opp_local_rules", "timing": "before", "quote": "not in text"}]}
    review = {"coder": "agent:r", "codes": [
        {"project_id": "p1", "code": "dev_community_payments", "timing": "unclear", "quote": "a PILOT"},
        {"project_id": "p2", "code": "opp_local_rules", "timing": "before", "quote": "The county denied it."}]}
    rows, stats = reconcile(draft, review, book, cards, "2026-12-15")
    assert [(r["project_id"], r["code"], r["timing"]) for r in rows] == [("p1", "dev_community_payments", "unclear")], rows
    assert stats["opp_organised_group"]["both"] == 0
    try:
        reconcile({"coder": "x", "codes": [{"project_id": "p1", "code": "nope"}]}, review, book, cards, "d")
        raise AssertionError("unknown code accepted")
    except ValueError:
        pass
    rng = np.random.default_rng(1)
    flag = rng.integers(0, 2, 200)
    y = (rng.random(200) < 0.3 + 0.4 * flag).astype(int)
    res = adjusted_or(flag, rng.normal(size=(200, 2)), y, draws=50)
    assert res["or"] > 1.5 and res["lo"] < res["or"] < res["hi"], res
    print("selftest ok")
    return 0


def main(argv: list[str]) -> int:
    if not argv or argv[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if argv[0] == "--selftest":
        return selftest()
    if argv[0] == "cards":
        for c in cmd_cards():
            print(json.dumps(c, ensure_ascii=False))
        return 0
    if argv[0] == "apply":
        book = codebook()
        draft, review = (json.loads(open(p, encoding="utf-8").read()) for p in argv[1:3])
        coded_on = argv[3] if len(argv) > 3 else "2026-12-15"
        rows, stats = reconcile(draft, review, book, cmd_cards(), coded_on)
        write_csv(CODED, rows, FIELDS)
        OUT_DIR.mkdir(parents=True, exist_ok=True)
        (OUT_DIR / "campaign_strategy_agreement.json").write_text(json.dumps(stats, indent=1) + "\n", encoding="utf-8")
        print(f"{len(rows)} agreed codes written to {CODED.relative_to(ROOT)}")
        return 0
    if argv[0] == "measure":
        cmd_measure()
        print("wrote data/model/campaign_strategy_measures.csv and campaign_strategy_report.md")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
