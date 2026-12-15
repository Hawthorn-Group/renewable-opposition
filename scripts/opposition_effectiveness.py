"""Share of decided contested projects that ended blocked, by decision year (R3).

The renewables counterpart of data-centers' opposition_effectiveness.py
(trend question 1 there, added 2026-12-11). The code is this repository's
own. The output columns, table names and summary keys follow data-centers,
so either repository can read the other's file.

Every contested project in this repository is a project that drew local
opposition, so each one counts as opposed. For each year, the module counts
the contested projects whose outcome was decided that year
(blocked_confirmed or advanced_confirmed) and the share that ended
blocked_confirmed, with a 95% Wilson interval. It then compares each
reported year with the one before (the change in share, with a Newcombe
interval).

Two tables are written:
  dated       the year of the published resolution_date (the date of the
              event that the resolution's read document records)
  proxy_year  the same, and for a decided project with no resolution_date,
              the first year in its event_date_text (headwind_history's
              contested_year). The proxy year is the year opposition was
              reported, which can come before the decision.

A year is reported from the first year with at least MIN_N decided projects
in that table. A change between years is called a change only when its
interval excludes zero in both tables and both agree on its direction.

The figures describe recorded outcomes. Decision dates are missing more often
for some outcomes than others (the summary counts them), and later years hold
more records because the sources found more. A change in the share is not
evidence that opposition caused any decision. Nothing here enters a score.

Output (rewritten on every build by build_seed_outputs.py):
  data/processed/opposition_effectiveness.csv           one row per table and year
  data/processed/opposition_effectiveness_summary.json  date coverage, year-on-year changes

Usage
  python scripts/opposition_effectiveness.py
  python scripts/opposition_effectiveness.py --selftest
"""
from __future__ import annotations

import json
import math
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import PROCESSED_DIR, read_csv, wilson, write_csv  # noqa: E402
from headwind_history import contested_year  # noqa: E402

OUT = PROCESSED_DIR / "opposition_effectiveness.csv"
OUT_JSON = PROCESSED_DIR / "opposition_effectiveness_summary.json"
FIELDS = ["table", "year", "opposed_decided", "blocked", "advanced", "blocked_share", "ci_low", "ci_high"]

BLOCKED = "blocked_confirmed"
ADVANCED = "advanced_confirmed"
MIN_N = 5  # a year is reported from the first year with at least this many decisions
Z = 1.959964


def newcombe(k1: int, n1: int, k2: int, n2: int) -> tuple[float | None, float | None]:
    """Interval for p2 - p1 (Newcombe's hybrid score method)."""
    if not n1 or not n2:
        return None, None
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1, Z)
    l2, u2 = wilson(k2, n2, Z)
    d = p2 - p1
    return (round(d - math.sqrt((p2 - l2) ** 2 + (u1 - p1) ** 2), 4),
            round(d + math.sqrt((u2 - p2) ** 2 + (p1 - l1) ** 2), 4))


def dated_year(p: dict) -> int | None:
    m = re.match(r"((?:19|20)\d\d)", (p.get("resolution_date") or "").strip())
    return int(m.group(1)) if m else None


def decided(projects: list[dict]) -> list[dict]:
    return [p for p in projects if p.get("outcome") in (BLOCKED, ADVANCED)]


def year_table(projects: list[dict], proxy: bool) -> dict[int, list[int]]:
    """{year: [blocked, advanced]}, from the first year with MIN_N decisions."""
    out: dict[int, list[int]] = {}
    for p in decided(projects):
        y = contested_year(p) if proxy else dated_year(p)
        if y is None:
            continue
        cell = out.setdefault(y, [0, 0])
        cell[0 if p["outcome"] == BLOCKED else 1] += 1
    first = next((y for y in sorted(out) if sum(out[y]) >= MIN_N), None)
    return {} if first is None else {y: out[y] for y in sorted(out) if y >= first}


def coverage(projects: list[dict]) -> dict:
    cov: dict[str, dict[str, int]] = {}
    for p in decided(projects):
        c = cov.setdefault(f"{p['outcome']}|opposed", {"decided": 0, "dated": 0})
        c["decided"] += 1
        c["dated"] += int(dated_year(p) is not None)
    return dict(sorted(cov.items()))


def build(projects: list[dict], today: date) -> tuple[list[dict], dict]:
    tables = {"dated": year_table(projects, False), "proxy_year": year_table(projects, True)}
    rows, changes = [], {}
    for name, tab in tables.items():
        years = sorted(tab)
        for y in years:
            b, a = tab[y]
            lo, hi = wilson(b, b + a, Z)
            rows.append({"table": name, "year": y, "opposed_decided": b + a, "blocked": b, "advanced": a,
                         "blocked_share": round(b / (b + a), 4), "ci_low": lo, "ci_high": hi})
        ch = []
        for y0, y1 in zip(years, years[1:]):
            (b0, a0), (b1, a1) = tab[y0], tab[y1]
            lo, hi = newcombe(b0, b0 + a0, b1, b1 + a1)
            ch.append({"from": y0, "to": y1, "change_in_blocked_share": round(b1 / (b1 + a1) - b0 / (b0 + a0), 4),
                       "ci95": [lo, hi], "interval_excludes_zero": lo is not None and (lo > 0 or hi < 0),
                       "to_year_partial": y1 == today.year})
        changes[name] = ch
    proxy = {(c["from"], c["to"]): c for c in changes["proxy_year"]}
    agree = []
    for a in changes["dated"]:
        b = proxy.get((a["from"], a["to"]))
        if b is None:
            continue
        same = (a["interval_excludes_zero"] and b["interval_excludes_zero"]
                and (a["change_in_blocked_share"] > 0) == (b["change_in_blocked_share"] > 0))
        agree.append({"from": a["from"], "to": a["to"], "both_tables_agree_on_a_change": same})
    summary = {
        "as_of": today.isoformat(),
        "measure": "share of opposed projects decided in a year that ended blocked_confirmed",
        "opposed": "every contested project (each record exists because the project drew local opposition)",
        "min_decisions_first_year": MIN_N,
        "decision_date_coverage": coverage(projects),
        "year_on_year": changes,
        "trend_reported_only_when_both_tables_agree": agree,
        "note": ("Decision dates are missing more often for some outcomes than others, and later years hold "
                 "more records because the sources found more. A change in the share is a description of "
                 "recorded outcomes, not evidence that opposition caused them."),
    }
    return rows, summary


def run(datasets: dict, today: date | None = None, write: bool = True) -> int:
    rows, summary = build(datasets.get("contested_projects", []), today or date.today())
    if write:
        write_csv(OUT, rows, FIELDS)
        OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
        OUT_JSON.write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return len(rows)


def selftest() -> int:
    fails = []

    def check(name: str, cond: bool) -> None:
        print(("PASS " if cond else "FAIL ") + name)
        if not cond:
            fails.append(name)

    def p(pid, outcome, res="", event=""):
        return {"id": pid, "outcome": outcome, "resolution_date": res, "event_date_text": event}

    rows = ([p(f"b{i}", BLOCKED, "2024-03-01") for i in range(4)] + [p("a1", ADVANCED, "2024-05")]
            + [p(f"c{i}", BLOCKED, "2025") for i in range(2)] + [p(f"d{i}", ADVANCED, "2025-07-01") for i in range(3)]
            + [p("e1", BLOCKED, "2019-01-01"),                     # a thin early year: left out
               p("f1", ADVANCED, "", "Approved in March 2025"),  # undated: proxy only
               p("g1", "pending", "2025-01-01"),                 # not decided
               p("h1", "blocked_unverified", "2025-01-01"),      # not confirmed
               p("i1", ADVANCED, "", "")])                        # no year anywhere
    t = year_table(rows, False)
    check("dated 2024", t.get(2024) == [4, 1])
    check("dated 2025 drops undated, pending and unconfirmed", t.get(2025) == [2, 3])
    check("years before the first year with MIN_N decisions are left out", 2019 not in t)
    check("proxy adds the undated project by its event year", year_table(rows, True).get(2025) == [2, 4])
    check("wilson bounds", wilson(0, 10, Z)[0] == 0.0 and wilson(10, 10, Z)[1] == 1.0)
    check("wilson empty", wilson(0, 0, Z) == (None, None))
    lo, hi = newcombe(1, 2, 1, 1)
    check("newcombe ordered", lo is not None and lo < hi)
    out, s = build(rows, date(2025, 12, 15))
    cov = s["decision_date_coverage"]
    check("coverage counts the undated", cov["advanced_confirmed|opposed"] == {"decided": 6, "dated": 4})
    check("partial year flagged", s["year_on_year"]["dated"][-1]["to_year_partial"])
    check("columns follow data-centers", list(out[0]) == FIELDS)
    check("no outcome model or score column", not {"score", "probability", "severity_score"} & set(FIELDS))
    print(f"{len(fails)} failed")
    return 1 if fails else 0


def main(argv) -> int:
    if "--selftest" in argv:
        return selftest()
    n = run({"contested_projects": read_csv(PROCESSED_DIR / "contested_projects.csv")})
    print(f"Opposition effectiveness: {n} table row(s) written to data/processed/opposition_effectiveness.csv")
    for r in read_csv(OUT):
        print(f"{r['table']:<10} {r['year']}  n={r['opposed_decided']:<3} blocked={r['blocked']:<3} "
              f"share={r['blocked_share']}  [{r['ci_low']}, {r['ci_high']}]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
