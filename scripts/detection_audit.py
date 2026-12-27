"""How many local solar, wind and storage rules does the record miss?

docs/coverage_audit.md compares two trackers with each other, so it cannot say
what both miss. This audit searches a random sample of counties by one fixed
protocol, without looking at the record, and then asks which of the rules it
found the record already holds (docs/detection_audit.md; the design is
registered in config/detection_audit.json).

  draw      Writes the registered sample and freezes the record's rows for the
            sampled counties. Refuses to run twice: the sample is never redrawn.
  batch     Prints the next counties not yet searched, for one auditor
            (.claude/agents/detection-auditor.md). Never shows the record.
  check     Checks an auditor's or a reviewer's packet.
  add       Appends an auditor's packet to the log and the findings, every
            finding pending.
  cards     Writes one card of pending findings for a blind-reviewer: the
            claims and their sources, never the auditor's notes.
  review    Writes a reviewer's verdicts. Refuses a reviewer's own finding.
  report    data/model/detection_audit.json and docs/detection_audit_report.md.

Only findings a second reader confirmed count. The result describes the
record, not why places make rules.

Usage
  python scripts/detection_audit.py draw
  python scripts/detection_audit.py batch --size 10 --skip 0
  python scripts/detection_audit.py check .packets/<run>/audit-1.json
  python scripts/detection_audit.py add .packets/<run>/audit-1.json
  python scripts/detection_audit.py cards --out .packets/<run> --size 20
  python scripts/detection_audit.py review .packets/<run>/audit-review-1.review.json
  python scripts/detection_audit.py report
"""
from __future__ import annotations

import argparse
import json
import math
import random
import re
import sys
from datetime import date, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import (  # noqa: E402
    PROCESSED_DIR, REVIEW_DIR, ROOT, jurisdiction_key, jurisdiction_kind, read_csv, technology_tokens, wilson,
    write_csv,
)

CONFIG = ROOT / "config" / "detection_audit.json"
COVARIATES = ROOT / "data" / "reference" / "county_covariates.csv"
GOVERNMENTS = ROOT / "data" / "census_governments_2024.csv"
RESTRICTIONS = PROCESSED_DIR / "restrictions.csv"
ENDED = PROCESSED_DIR / "ended_restrictions.csv"
SAMPLE = REVIEW_DIR / "detection_audit_sample.csv"
RECORD = REVIEW_DIR / "detection_audit_record.csv"
LOG = REVIEW_DIR / "detection_audit_log.csv"
FINDINGS = REVIEW_DIR / "detection_audit_findings.csv"
METRICS = ROOT / "data" / "model" / "detection_audit.json"
REPORT = ROOT / "docs" / "detection_audit_report.md"

Z90 = 1.644854
RESAMPLES = 2000
TECHNOLOGIES = ("solar", "wind", "battery_storage")
LEVELS = ("county", "city", "town", "township", "village", "borough")
STATUSES = ("in_force", "ended", "unknown")
COMPLETENESS = ("complete", "partial", "undeterminable")
VERDICTS = ("confirmed", "rejected", "unverifiable")
SOURCE_KINDS = ("instrument", "minutes", "official_copy", "news")

SAMPLE_FIELDS = ["order", "county_fips", "state", "county", "population", "band", "band_size", "named_governments"]
RECORD_FIELDS = ["county_fips", "id", "layer", "state", "jurisdiction", "jurisdiction_type", "technology",
                 "restriction_type", "enacted", "ends_on", "source"]
LOG_FIELDS = ["county_fips", "state", "county", "searched_on", "completeness", "governments_searched",
              "searches_run", "rules_found", "auditor", "note"]
FINDING_FIELDS = ["finding_id", "county_fips", "state", "county", "government", "government_level", "technology",
                  "restriction_type", "detail", "enacted_on", "status", "ended_on", "source_kind", "source_url",
                  "accessed", "quote", "auditor", "review", "reviewer", "reviewed_on", "review_note"]
CLAIMS = ["finding_id", "state", "county", "government", "government_level", "technology", "restriction_type",
          "detail", "enacted_on", "status", "ended_on", "source_kind", "source_url", "quote"]
CORRECTABLE = ("government", "government_level", "technology", "restriction_type", "detail", "enacted_on", "status",
               "ended_on")


def config() -> dict:
    return json.loads(CONFIG.read_text(encoding="utf-8"))


# ── Dates ────────────────────────────────────────────────────────────────────

def day_range(text: str) -> tuple[date, date] | None:
    """First and last day a date can mean: 2025, 2025-06 and 2025-06-03 all read."""
    m = re.fullmatch(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", (text or "").strip())
    if not m:
        return None
    y, mo, d = int(m[1]), int(m[2] or 0), int(m[3] or 0)
    try:
        if d:
            return date(y, mo, d), date(y, mo, d)
        if mo:
            return date(y, mo, 1), date(y + mo // 12, mo % 12 + 1, 1) - timedelta(days=1)
        return date(y, 1, 1), date(y, 12, 31)
    except ValueError:
        return None


# ── Sample ───────────────────────────────────────────────────────────────────

def draw(frame: list[dict], governments: list[dict], cfg: dict) -> list[dict]:
    """The registered sample: per_band counties from each population band, in
    an order that interleaves the bands."""
    rows = sorted(frame, key=lambda r: (int(float(r["population"])), r["county_fips"]))
    n, k = len(rows), cfg["bands"]
    banded = [rows[n * b // k:n * (b + 1) // k] for b in range(k)]
    rng = random.Random(cfg["seed"])
    picks = [rng.sample(sorted(b, key=lambda r: r["county_fips"]), min(cfg["per_band"], len(b))) for b in banded]
    zoning = set(cfg["township_zoning_states"])
    local: dict[str, list[str]] = {}
    for g in governments:
        if g["funcstat"] == "A" and (g["kind"] == "place" or g["state"] in zoning):
            local.setdefault(g["county_fips"], []).append(g["name"])
    out: list[dict] = []
    for i in range(cfg["per_band"]):
        for b in range(k):
            if i >= len(picks[b]):
                continue
            c = picks[b][i]
            names = sorted(set(local.get(c["county_fips"], [])))
            named = random.Random(f"{cfg['seed']}:{c['county_fips']}").sample(
                names, min(cfg["named_governments"], len(names)))
            out.append({"order": len(out) + 1, "county_fips": c["county_fips"], "state": c["state"],
                        "county": c["county"], "population": int(float(c["population"])), "band": b + 1,
                        "band_size": len(banded[b]), "named_governments": "; ".join(named)})
    return out


def freeze(sample: list[dict], restrictions: list[dict], ended: list[dict]) -> list[dict]:
    """The record's rules in the sampled counties, published and ended."""
    wanted = {r["county_fips"] for r in sample}
    out = []
    for layer, rows in (("published", restrictions), ("ended", ended)):
        for r in rows:
            for fips in sorted(set((r.get("county_fips_all") or "").split(";")) & wanted):
                out.append({"county_fips": fips, "id": r["id"], "layer": layer, "state": r["state"],
                            "jurisdiction": r["jurisdiction"], "jurisdiction_type": r["jurisdiction_type"],
                            "technology": r["technology"], "restriction_type": r["restriction_type"],
                            "enacted": r["date_enacted_iso"], "ends_on": r["ends_on"], "source": r["source"]})
    return sorted(out, key=lambda r: (r["county_fips"], r["id"]))


# ── Matching ─────────────────────────────────────────────────────────────────

def family(restriction_type: str, cfg: dict) -> str:
    return "pause_or_ban" if restriction_type in cfg["families"]["pause_or_ban"] else "siting_limit"


def government_key(state: str, level: str, name: str) -> str:
    # A Pennsylvania borough is municipal; the record calls only Alaska's a county.
    return jurisdiction_key(state, "county" if level == "county" else "municipal", name)


def same_pause(finding: dict, row: dict, days: int) -> bool:
    """False only when both dates are known and name different pauses."""
    a, b = day_range(finding["enacted_on"]), day_range(row["enacted"])
    if a is None or b is None:
        return True
    slack = timedelta(days=days)
    end = day_range(row.get("ends_on", ""))
    return a[1] >= b[0] - slack and a[0] <= max(b[1] + slack, end[1] if end else b[1])


def held_technologies(finding: dict, record: list[dict], cfg: dict) -> set[str]:
    """Which of the finding's technologies the record has a matching rule for."""
    key = government_key(finding["state"], finding["government_level"], finding["government"])
    fam = family(finding["restriction_type"], cfg)
    out = set()
    for r in record:
        if r["county_fips"] != finding["county_fips"] or family(r["restriction_type"], cfg) != fam:
            continue
        if jurisdiction_key(r["state"], jurisdiction_kind(r["jurisdiction_type"]), r["jurisdiction"]) != key:
            continue
        if fam == "pause_or_ban" and not same_pause(finding, r, cfg["match_days"]):
            continue
        out |= set(technology_tokens(finding["technology"])) & set(technology_tokens(r["technology"]))
    return out


def in_scope(finding: dict, cfg: dict) -> str:
    """'window' (enacted inside it), 'standing' (in force, older or undated), or ''."""
    first = date.fromisoformat(cfg["period"]["enacted_from"])
    last = date.fromisoformat(cfg["period"]["enacted_to"])
    when = day_range(finding["enacted_on"])
    if when and when[0] > last:
        return ""
    if when and when[0] >= first:
        return "window"
    if finding["status"] == "in_force":
        return "standing"
    ended = day_range(finding.get("ended_on", ""))
    return "standing" if when and ended and ended[0] > last else ""


# ── Packets ──────────────────────────────────────────────────────────────────

def packet_problems(packet: dict, sample: list[dict]) -> list[str]:
    out = []
    kind = packet.get("packet")
    if kind not in ("audit", "audit_review"):
        return ["packet must be audit or audit_review"]
    if not re.fullmatch(r"agent:[a-z-]+-\d+ \(.+\)", packet.get("agent", "")):
        out.append("agent must be a signature, for example agent:detection-auditor-1 (Claude Code, 2026-12-27)")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", packet.get("date", "")):
        out.append("date must be YYYY-MM-DD")
    unquoted = {**packet, "findings": [{k: v for k, v in f.items() if k != "quote"} for f in packet.get("findings", [])]}
    if "\u2014" in json.dumps(unquoted, ensure_ascii=False):
        out.append("an em dash outside a quote")
    if kind == "audit_review":
        for v in packet.get("verdicts", []):
            where = v.get("finding_id") or "a verdict with no finding_id"
            if v.get("verdict") not in VERDICTS:
                out.append(f"{where}: verdict must be one of {', '.join(VERDICTS)}")
            if not v.get("note"):
                out.append(f"{where}: say what the source shows in note")
            for field in v.get("corrections") or {}:
                if field not in CORRECTABLE:
                    out.append(f"{where}: {field} cannot be corrected")
            out += [f"{where}: {p}" for p in value_problems(v.get("corrections") or {})]
        return out
    known = {r["county_fips"] for r in sample}
    logged = set()
    for c in packet.get("counties", []):
        fips = c.get("county_fips", "")
        if fips not in known:
            out.append(f"{fips or 'a county with no FIPS'}: not in the sample")
        if fips in logged:
            out.append(f"{fips}: listed twice")
        logged.add(fips)
        if c.get("completeness") not in COMPLETENESS:
            out.append(f"{fips}: completeness must be one of {', '.join(COMPLETENESS)}")
        if not c.get("governments_searched") or not c.get("searches_run") or not c.get("note"):
            out.append(f"{fips}: fill governments_searched, searches_run and note")
    for i, f in enumerate(packet.get("findings", []), 1):
        where = f"finding {i} ({f.get('county_fips', '')} {f.get('government', '')})"
        if f.get("county_fips") not in logged:
            out.append(f"{where}: its county is not in counties")
        for field in ("government", "government_level", "technology", "restriction_type", "status", "source_kind",
                      "source_url", "quote", "detail"):
            if not f.get(field):
                out.append(f"{where}: {field} is empty")
        if f.get("source_kind") not in SOURCE_KINDS:
            out.append(f"{where}: source_kind must be one of {', '.join(SOURCE_KINDS)}")
        if not re.match(r"https?://", f.get("source_url", "")):
            out.append(f"{where}: source_url must be a web address")
        out += [f"{where}: {p}" for p in value_problems(f)]
    return out


def value_problems(f: dict) -> list[str]:
    cfg, out = config(), []
    types = [t for group in cfg["families"].values() for t in group]
    if "restriction_type" in f and f["restriction_type"] not in types:
        out.append(f"restriction_type must be one of {', '.join(types)}")
    if "government_level" in f and f["government_level"] not in LEVELS:
        out.append(f"government_level must be one of {', '.join(LEVELS)}")
    if "status" in f and f["status"] not in STATUSES:
        out.append(f"status must be one of {', '.join(STATUSES)}")
    if "technology" in f:
        techs = [t.strip() for t in (f["technology"] or "").split(";") if t.strip()]
        if not techs or any(t not in TECHNOLOGIES for t in techs):
            out.append(f"technology must list {', '.join(TECHNOLOGIES)}, separated by semicolons")
    for field in ("enacted_on", "ended_on"):
        if f.get(field) and day_range(f[field]) is None:
            out.append(f"{field} must be YYYY, YYYY-MM or YYYY-MM-DD, or blank")
    return out


def add(packet: dict, log: list[dict], findings: list[dict], sample: list[dict]) -> tuple[list[dict], list[dict]]:
    done = {r["county_fips"] for r in log}
    names = {r["county_fips"]: r for r in sample}
    counts: dict[str, int] = {}
    for r in findings:
        counts[r["county_fips"]] = max(counts.get(r["county_fips"], 0), int(r["finding_id"].split("-")[-1]))
    new_log, new_findings = list(log), list(findings)
    for c in packet["counties"]:
        fips = c["county_fips"]
        if fips in done:
            raise SystemExit(f"{fips} is already logged")
        mine = [f for f in packet["findings"] if f["county_fips"] == fips]
        place = {"county_fips": fips, "state": names[fips]["state"], "county": names[fips]["county"]}
        new_log.append({**place, "searched_on": packet["date"], "completeness": c["completeness"],
                        "governments_searched": c["governments_searched"], "searches_run": c["searches_run"],
                        "rules_found": len(mine), "auditor": packet["agent"], "note": c["note"]})
        for f in mine:
            counts[fips] = counts.get(fips, 0) + 1
            row = {k: str(f.get(k) or "").strip() for k in FINDING_FIELDS}
            row.update({**place, "finding_id": f"da-{fips}-{counts[fips]}", "accessed": packet["date"],
                        "auditor": packet["agent"], "review": "pending", "reviewer": "", "reviewed_on": "",
                        "review_note": ""})
            new_findings.append(row)
    return new_log, new_findings


def apply_review(packet: dict, findings: list[dict]) -> list[dict]:
    by_id = {r["finding_id"]: r for r in findings}
    for v in packet["verdicts"]:
        row = by_id.get(v["finding_id"])
        if row is None:
            raise SystemExit(f"{v['finding_id']}: no such finding")
        if row["review"] != "pending":
            raise SystemExit(f"{v['finding_id']}: already {row['review']}")
        if row["auditor"] == packet["agent"]:
            raise SystemExit(f"{v['finding_id']}: nobody reviews their own finding")
        fixes = {k: str(x or "") for k, x in (v.get("corrections") or {}).items() if str(x or "") != row[k]}
        said = "".join(f" Corrected {k} from {row[k] or 'blank'} to {x or 'blank'}." for k, x in fixes.items())
        row.update({**fixes, "review": v["verdict"], "reviewer": packet["agent"], "reviewed_on": packet["date"],
                    "review_note": v["note"].strip() + said})
    return findings


# ── Estimates ────────────────────────────────────────────────────────────────

def share(rows: list[dict]) -> dict:
    k, n = sum(r["held"] for r in rows), len(rows)
    lo, hi = wilson(k, n, Z90)
    return {"rules": n, "held": k, "share": round(k / n, 4) if n else None, "interval_90": [lo, hi]}


def weighted_share(rules: dict[str, list[dict]], drawn: dict[int, list[str]], sizes: dict[int, int]) -> float | None:
    hit = total = 0.0
    for b, counties in drawn.items():
        w = sizes[b] / len(counties)
        for fips in counties:
            hit += w * sum(r["held"] for r in rules.get(fips, []))
            total += w * len(rules.get(fips, []))
    return hit / total if total else None


def interval(rules: dict, by_band: dict, sizes: dict, seed: int) -> list[float | None]:
    """90% interval for the weighted share, resampling counties within bands,
    because rules in one county are found or missed together."""
    rng = random.Random(seed)
    got = []
    for _ in range(RESAMPLES):
        v = weighted_share(rules, {b: rng.choices(c, k=len(c)) for b, c in by_band.items()}, sizes)
        if v is not None:
            got.append(v)
    got.sort()
    if not got:
        return [None, None]
    return [round(got[int(0.05 * len(got))], 4), round(got[min(len(got) - 1, int(0.95 * len(got)))], 4)]


def two_lists(audit: set[str], record: set[str], searched: int) -> dict:
    """Chapman's estimate of the counties with a rule. It assumes the two lists
    find counties independently; a place easy to search is easier for both, so
    the true number is more likely above the estimate than below it."""
    a, r, both = len(audit), len(record), len(audit & record)
    est = (a + 1) * (r + 1) / (both + 1) - 1
    sd = math.sqrt((a + 1) * (r + 1) * (a - both) * (r - both) / ((both + 1) ** 2 * (both + 2)))
    either = len(audit | record)
    return {"counties_searched": searched, "audit": a, "record": r, "both": both, "either": either,
            "estimated_total": round(est, 1),
            "interval_90": [round(max(either, est - Z90 * sd), 1), round(max(either, est + Z90 * sd), 1)],
            "audit_share": round(a / est, 3) if est else None, "record_share": round(r / est, 3) if est else None}


def analyze(sample: list[dict], log: list[dict], findings: list[dict], record: list[dict], cfg: dict) -> dict:
    band = {r["county_fips"]: int(r["band"]) for r in sample}
    sizes = {int(r["band"]): int(r["band_size"]) for r in sample}
    done = {r["county_fips"] for r in log if r["completeness"] in ("complete", "partial")}
    by_band = {b: sorted(f for f in done if band[f] == b) for b in sorted(sizes)}
    by_band = {b: c for b, c in by_band.items() if c}
    counted, by_tech = [], {t: [] for t in TECHNOLOGIES}
    for f in findings:
        scope = in_scope(f, cfg)
        if f["review"] != "confirmed" or f["county_fips"] not in done or not scope:
            continue
        held = held_technologies(f, record, cfg)
        row = {**f, "held": bool(held), "scope": scope, "family": family(f["restriction_type"], cfg)}
        counted.append(row)
        for t in technology_tokens(f["technology"]):
            by_tech[t].append({"held": t in held})
    places: dict[tuple, bool] = {}
    for r in counted:
        k = (r["county_fips"], government_key(r["state"], r["government_level"], r["government"]), r["family"])
        places[k] = places.get(k, False) or r["held"]
    rules: dict[str, list[dict]] = {}
    for r in counted:
        rules.setdefault(r["county_fips"], []).append(r)
    audit_counties = set(rules)
    record_counties = {r["county_fips"] for r in record} & done
    w = weighted_share(rules, by_band, sizes)
    missed = [r for r in counted if not r["held"]]
    return {
        "registered": cfg["registered"], "period": cfg["period"],
        "counties_searched": len(done),
        "counties_undeterminable": sum(r["completeness"] == "undeterminable" for r in log),
        "counties_partial": sum(r["completeness"] == "partial" for r in log),
        "findings": {k: sum(f["review"] == k for f in findings) for k in ("pending", *VERDICTS)},
        "confirmed_out_of_period": sum(f["review"] == "confirmed" and not in_scope(f, cfg) for f in findings),
        "share_held": {**share(counted), "weighted": round(w, 4) if w is not None else None,
                       "weighted_interval_90": interval(rules, by_band, sizes, cfg["seed"])},
        "places": share([{"held": h} for h in places.values()]),
        "by_band": {b: {"band_size": sizes[b], "counties_searched": len(c),
                        "population": [min(int(r["population"]) for r in sample if int(r["band"]) == b),
                                       max(int(r["population"]) for r in sample if int(r["band"]) == b)],
                        **share([r for f in c for r in rules.get(f, [])]),
                        "counties_with_rule_audit": len(audit_counties & set(c)),
                        "counties_with_rule_record": len(record_counties & set(c))} for b, c in by_band.items()},
        "by_family": {k: share([r for r in counted if r["family"] == k]) for k in cfg["families"]},
        "by_government": {k: share([r for r in counted if (r["government_level"] == "county") == (k == "county")])
                          for k in ("county", "municipal")},
        "by_technology": {t: share(v) for t, v in by_tech.items()},
        "by_scope": {k: share([r for r in counted if r["scope"] == k]) for k in ("window", "standing")},
        "counties": two_lists(audit_counties, record_counties, len(done)),
        "missed": {"rules": len(missed), "counties": len({r["county_fips"] for r in missed}),
                   "counties_with_nothing_on_record": len({r["county_fips"] for r in missed} - record_counties)},
        "missed_ids": sorted(r["finding_id"] for r in missed),
    }


# ── Report ───────────────────────────────────────────────────────────────────

LABELS = {"pause_or_ban": "Moratorium or ban", "siting_limit": "Siting limit (setback, height, size, noise, district)",
          "county": "County government", "municipal": "City, town, village or township", "solar": "Solar",
          "wind": "Wind", "battery_storage": "Battery storage",
          "window": "Enacted 2023-01-01 to 2026-06-30", "standing": "In force, enacted before 2023 or undated"}


def pct(x: float | None) -> str:
    return "n/a" if x is None else f"{100 * x:.0f}%"


def span(iv: list) -> str:
    return "n/a" if iv[0] is None else f"{pct(iv[0])} to {pct(iv[1])}"


def report(m: dict) -> str:
    s, c = m["share_held"], m["counties"]
    lines = [
        "# Detection audit: how many local rules the record misses", "",
        "Generated by `scripts/detection_audit.py report`. How it works, and its limits: `docs/detection_audit.md`.", "",
        "The record is this project's list of local solar, wind, and storage rules. "
        f"The audit searched {m['counties_searched']} randomly drawn counties without looking at it. A second "
        f"reader confirmed {s['rules']} local rules on solar, wind, or battery storage in force on "
        f"{m['period']['enacted_to']} or enacted between {m['period']['enacted_from']} and that day. The "
        f"record held {s['held']} of them. Weighted so that the sample stands for all counties, it held "
        f"{pct(s['weighted'])} "
        f"(90% interval, the likely range, {span(s['weighted_interval_90'])}).", "",
        f"One town can renew a moratorium several times, and each renewal is a rule. A family of rule is either a "
        f"moratorium or ban, or a siting limit. Counting each government once per family leaves {m['places']['rules']} "
        f"cases, and the record held {m['places']['held']} of them "
        f"({pct(m['places']['share'])}, 90% interval {span(m['places']['interval_90'])}).", "",
        "## By county size", "",
        "| Population of the counties drawn | Counties searched | Rules found | Held by the record | Share held (90% interval) | "
        "Counties with a rule, audit | Counties with a rule, record |", "|---|---:|---:|---:|---|---:|---:|"]
    for b in m["by_band"].values():
        lines.append(f"| {b['population'][0]:,} to {b['population'][1]:,} | {b['counties_searched']} | {b['rules']} | "
                     f"{b['held']} | {pct(b['share'])} ({span(b['interval_90'])}) | {b['counties_with_rule_audit']} | "
                     f"{b['counties_with_rule_record']} |")
    lines += ["", "The audit and the record are separate lists, and each has counties the other lacks. In "
              f"{c['record'] - c['both']} counties the record had a rule and the audit found none.", "",
              "## By kind of rule", "", "| Group | Rules found | Held | Share held (90% interval) |",
              "|---|---:|---:|---|"]
    for group in ("by_family", "by_government", "by_scope", "by_technology"):
        for k, v in m[group].items():
            lines.append(f"| {LABELS[k]} | {v['rules']} | {v['held']} | {pct(v['share'])} ({span(v['interval_90'])}) |")
    lines += ["", "A rule that covers two technologies is counted once in every group except the last three rows, "
              "where it is counted under each technology. The intervals in both tables treat each rule as separate, "
              "so they are too narrow where one county has many rules.", "",
              "## Counties with at least one rule", "",
              f"Of the {c['counties_searched']} searched counties, the audit found a rule in {c['audit']}, the record "
              f"had one in {c['record']}, and {c['both']} were on both lists. If the two lists find counties "
              f"independently, about {c['estimated_total']:.0f} of the searched counties have a rule (90% interval "
              f"{c['interval_90'][0]:.0f} to {c['interval_90'][1]:.0f}). Rules that are easy to find are easy for both, "
              "so the true number is probably higher.", "",
              "## What was missed", "",
              f"The record lacked {m['missed']['rules']} confirmed rules in {m['missed']['counties']} counties. "
              f"In {m['missed']['counties_with_nothing_on_record']} of those counties it held no rule at all, so a "
              "county with no rule on record may still have one. The rules, "
              "with their sources, are in `data/review/detection_audit_findings.csv`.", "",
              "## How complete the search was", "",
              f"Of the {m['counties_searched']} counties, {m['counties_partial']} were searched only in part, because a "
              f"code or minutes page could not be opened. Another {m['counties_undeterminable']} could not be "
              f"searched and are left out. Of the findings, the "
              f"second reader confirmed {m['findings']['confirmed']}, rejected {m['findings']['rejected']}, and could not "
              f"verify {m['findings']['unverifiable']}; {m['findings']['pending']} still wait for a second reading. "
              f"{m['confirmed_out_of_period']} confirmed rules fall outside the period and are not counted, "
              f"which leaves {s['rules']}.", ""]
    return "\n".join(lines)


# ── Command line ─────────────────────────────────────────────────────────────

def load(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def checked(path: str, kind: str) -> dict:
    packet = load(path)
    problems = packet_problems(packet, read_csv(SAMPLE))
    if packet.get("packet") != kind:
        problems.append(f"expected a packet of kind {kind}")
    if problems:
        raise SystemExit("\n".join(problems))
    return packet


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("draw")
    p = sub.add_parser("batch")
    p.add_argument("--size", type=int, default=10)
    p.add_argument("--skip", type=int, default=0)
    for name in ("check", "add", "review"):
        sub.add_parser(name).add_argument("packet")
    p = sub.add_parser("cards")
    p.add_argument("--out", required=True)
    p.add_argument("--size", type=int, default=20)
    sub.add_parser("report")
    a = ap.parse_args(argv)
    cfg = config()
    if a.command == "draw":
        if SAMPLE.exists():
            raise SystemExit("The sample exists. It is registered and never redrawn.")
        sample = draw(read_csv(COVARIATES), read_csv(GOVERNMENTS), cfg)
        record = freeze(sample, read_csv(RESTRICTIONS), read_csv(ENDED))
        write_csv(SAMPLE, sample, SAMPLE_FIELDS)
        write_csv(RECORD, record, RECORD_FIELDS)
        write_csv(LOG, [], LOG_FIELDS)
        write_csv(FINDINGS, [], FINDING_FIELDS)
        print(f"Drew {len(sample)} counties.")
    elif a.command == "batch":
        done = {r["county_fips"] for r in read_csv(LOG)}
        todo = [r for r in read_csv(SAMPLE) if r["county_fips"] not in done][a.skip:a.skip + a.size]
        print(json.dumps([{k: r[k] for k in ("county_fips", "state", "county", "population", "named_governments")}
                          for r in todo], indent=1))
    elif a.command == "check":
        problems = packet_problems(load(a.packet), read_csv(SAMPLE))
        print("\n".join(problems) or "The packet is well formed.")
        return 1 if problems else 0
    elif a.command == "add":
        log, findings = add(checked(a.packet, "audit"), read_csv(LOG), read_csv(FINDINGS), read_csv(SAMPLE))
        write_csv(LOG, log, LOG_FIELDS)
        write_csv(FINDINGS, findings, FINDING_FIELDS)
        print(f"{len(log)} counties logged, {len(findings)} findings.")
    elif a.command == "cards":
        pending = [r for r in read_csv(FINDINGS) if r["review"] == "pending"]
        for i in range(0, len(pending), a.size):
            card = {"queue": "detection_audit", "claims": [{k: r[k] for k in CLAIMS} for r in pending[i:i + a.size]]}
            path = Path(a.out) / f"audit-review-{i // a.size + 1}.blind.json"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps(card, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
            print(path)
    elif a.command == "review":
        write_csv(FINDINGS, apply_review(checked(a.packet, "audit_review"), read_csv(FINDINGS)), FINDING_FIELDS)
    else:
        m = analyze(read_csv(SAMPLE), read_csv(LOG), read_csv(FINDINGS), read_csv(RECORD), cfg)
        METRICS.write_text(json.dumps(m, indent=1) + "\n", encoding="utf-8")
        REPORT.write_text(report(m), encoding="utf-8")
        s = m["share_held"]
        print(f"{m['counties_searched']} counties, {s['rules']} rules, {s['held']} held, weighted {pct(s['weighted'])}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
