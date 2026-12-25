"""Local governments that acted to pause or ban solar, wind or storage (R1, R2).

The renewables counterpart of data-centers' scripts/moratorium_census.py
(added there 2026-12-15). The code is this repository's own. The unit, the
status groups, their order and the output columns follow data-centers, so
either repository can read the other's file.

The headline figures count instruments. A count of the places that acted needs
another unit, so this module counts the same record by government: one local government (a county, city, town, township or village)
with a moratorium or ban on record counts once, however many instruments,
technologies or renewals it has.

What counts
  A published restriction (data/processed/restrictions.csv) or a rule that no
  longer applies (ended_restrictions.csv) whose restriction_type is
  moratorium, ban or ban_or_moratorium, and whose jurisdiction is local. A rule
  on data centers alone (scope data_center_only) is left out, as it is from the
  headline figures.

One government, once
  Each jurisdiction is matched to its Census GEOID with geoid_match, the rule
  the database uses. A name with no single match is keyed by state, name, kind
  and county. It joins a matched government only when exactly one of the same
  name, a compatible kind and a shared county is in the count. `unmatched`
  counts the governments left with no GEOID.

Status (the most advanced one among a government's rows, in this order)
  adopted       status active or extended
  expired       the rule ended: expired, lifted, replaced or rescinded
  proposed      status pending
  not_adopted   voted down or withdrawn (the published record holds none yet)
  unknown       no one has settled whether the rule still applies
`lapsed_unconfirmed` counts the adopted governments whose every adopted rule
has passed its own end date with no extension read (`currency` on the row).
Subtract it before quoting what is in force today.
`multi_sector` counts the governments whose every rule here also covers data
centers (`scope` on the row), so a renewables-only figure can leave them out.

Output (rewritten on every build by build_seed_outputs.py)
  data/processed/moratorium_census.csv                one row per technology and state, and a US row
  data/processed/moratorium_census_jurisdictions.csv  one row per technology and government, with its record ids

The figures are descriptive counts of what the record holds, and nothing here
enters a score. data-centers' town_unrecorded column is left out: every row
here names its jurisdiction.

Usage
  python scripts/moratorium_census.py
  python scripts/moratorium_census.py --selftest
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import geo  # noqa: E402
import geoid_match  # noqa: E402
from common import PROCESSED_DIR, ROOT, jurisdiction_kind, read_csv, write_csv  # noqa: E402

OUT = PROCESSED_DIR / "moratorium_census.csv"
OUT_JURISDICTIONS = PROCESSED_DIR / "moratorium_census_jurisdictions.csv"
CENSUS_GOVERNMENTS = ROOT / "data" / "census_governments_2024.csv"

TYPES = ("moratorium", "ban", "ban_or_moratorium")
STATUS_GROUP = {"active": "adopted", "extended": "adopted",
                "expired": "expired", "lifted": "expired", "replaced": "expired", "rescinded": "expired",
                "pending": "proposed",
                "defeated": "not_adopted", "withdrawn": "not_adopted", "cancelled": "not_adopted"}
GROUP_RANK = {"adopted": 4, "expired": 3, "proposed": 2, "not_adopted": 1, "unknown": 0}
GROUPS = ("adopted", "expired", "proposed", "not_adopted", "unknown")
ALL = "all"
FIELDS = ["technology", "state", "jurisdictions", *GROUPS, "lapsed_unconfirmed", "multi_sector", "unmatched"]
JURISDICTION_FIELDS = ["technology", "state", "jurisdiction", "geoid", "county_fips", "status_group",
                       "lapsed_unconfirmed", "multi_sector", "record_ids"]


def counted(r: dict) -> bool:
    return (r.get("restriction_type") in TYPES and bool(r.get("state"))
            and r.get("scope") != "data_center_only"
            and jurisdiction_kind(r.get("jurisdiction_type") or "") != "state")


def group_of(r: dict) -> str:
    return STATUS_GROUP.get((r.get("status") or "").strip().lower(), "unknown")


def _counties(r: dict) -> set[str]:
    return {f for f in (r.get("county_fips_all") or "").split(";") if f}


class Matcher:
    """geoid_match.match with the Census governments and county names loaded."""

    def __init__(self, governments: list[dict], counties: list[str]):
        self.idx = geoid_match.index(governments)
        self.kind = {g["geoid"]: geoid_match.census_split(g["name"])[1] for g in governments}
        code_of = {g["geoid"][:2]: g["state"] for g in governments}
        self.county_names: dict[str, dict[str, str]] = {}
        for f in counties:
            self.county_names.setdefault(code_of.get(f[:2], ""), {})[f] = geo.name(f)
        self.neighbors = {f: set(geo.neighbors(f)) for f in counties}

    def __call__(self, r: dict) -> str:
        return geoid_match.match(self.idx, r["state"], r.get("jurisdiction_type") or "", r.get("jurisdiction") or "",
                                 _counties(r), self.county_names.get(r["state"], {}), "", self.neighbors)["geoid"]


def assign(rows: list[dict], matcher: Matcher) -> dict[tuple, list[dict]]:
    """{government: its rows}. A government is ('geoid', code), or a name key
    for a jurisdiction that no single Census government fits."""
    out: dict[tuple, list[dict]] = {}
    loose = []
    for r in rows:
        g = matcher(r)
        if g:
            out.setdefault(("geoid", g), []).append(r)
        else:
            loose.append(r)
    # Matched governments by state, kind of body and base name, for the loose rows.
    named: dict[tuple, dict[tuple, tuple[str | None, set[str]]]] = {}
    for key, rs in out.items():
        for r in rs:
            body = jurisdiction_kind(r.get("jurisdiction_type") or "")
            base = geoid_match.record_split(r["jurisdiction"], r.get("jurisdiction_type") or "")[0]
            _, places = named.setdefault((r["state"], body, base), {}).setdefault(key, (None, set()))
            named[(r["state"], body, base)][key] = (matcher.kind.get(key[1]), places | _counties(r))
    for r in loose:
        body = jurisdiction_kind(r.get("jurisdiction_type") or "")
        base, kind, _ = geoid_match.record_split(r.get("jurisdiction") or "", r.get("jurisdiction_type") or "")
        here = _counties(r)
        fits = [k for k, (k_kind, places) in named.get((r["state"], body, base), {}).items()
                if (not kind or not k_kind or kind == k_kind) and here & places]
        key = fits[0] if len(fits) == 1 else ("name", r["state"], body, base, kind or "", ";".join(sorted(here)))
        out.setdefault(key, []).append(r)
    return out


def summarize(key: tuple, rows: list[dict], technology: str) -> dict:
    best = max((group_of(r) for r in rows), key=GROUP_RANK.__getitem__)
    adopted = [r for r in rows if group_of(r) == "adopted"]
    return {"technology": technology, "state": rows[0]["state"],
            "jurisdiction": min((r["jurisdiction"] for r in rows), key=lambda n: (len(n), n)),
            "geoid": key[1] if key[0] == "geoid" else "",
            "county_fips": ";".join(sorted(set().union(*(_counties(r) for r in rows)))),
            "status_group": best,
            "lapsed_unconfirmed": int(bool(adopted) and all(r.get("currency") == "lapsed_unconfirmed"
                                                            for r in adopted)),
            "multi_sector": int(all(r.get("scope") == "multi_sector_data_centers" for r in rows)),
            "record_ids": ";".join(sorted({r["id"] for r in rows}))}


def build(rows: list[dict], matcher: Matcher) -> tuple[list[dict], list[dict]]:
    governments = assign([r for r in rows if counted(r)], matcher)
    techs = sorted({r["technology"] for rs in governments.values() for r in rs})
    places = []
    for tech in (ALL, *techs):
        for key, rs in governments.items():
            mine = rs if tech == ALL else [r for r in rs if r["technology"] == tech]
            if mine:
                places.append(summarize(key, mine, tech))
    order = {t: i for i, t in enumerate((ALL, *techs))}
    places.sort(key=lambda p: (order[p["technology"]], p["state"], p["jurisdiction"], p["geoid"], p["record_ids"]))
    tally: dict[tuple[str, str], dict] = {}
    for p in places:
        for state in ("US", p["state"]):
            c = tally.setdefault((p["technology"], state),
                                 {"technology": p["technology"], "state": state,
                                  **{f: 0 for f in FIELDS[2:]}})
            c["jurisdictions"] += 1
            c[p["status_group"]] += 1
            c["lapsed_unconfirmed"] += p["lapsed_unconfirmed"]
            c["multi_sector"] += p["multi_sector"]
            c["unmatched"] += int(not p["geoid"])
    counts = sorted(tally.values(), key=lambda c: (order[c["technology"]], c["state"] != "US",
                                                   -c["jurisdictions"], c["state"]))
    return counts, places


def run(restrictions: list[dict], ended: list[dict], write: bool = True) -> dict:
    """The national row for every technology together."""
    matcher = Matcher(read_csv(CENSUS_GOVERNMENTS), geo.all_counties())
    counts, places = build(restrictions + ended, matcher)
    if write:
        write_csv(OUT, counts, FIELDS)
        write_csv(OUT_JURISDICTIONS, places, JURISDICTION_FIELDS)
    return counts[0] if counts else {"technology": ALL, "state": "US", **{f: 0 for f in FIELDS[2:]}}


def selftest() -> int:
    fails = 0

    def check(name: str, got, want) -> None:
        nonlocal fails
        ok = got == want
        fails += not ok
        print(("PASS " if ok else "FAIL ") + name + ("" if ok else f": {got!r} != {want!r}"))

    def gov(geoid: str, name: str, kind: str, county: str) -> dict:
        return {"geoid": geoid, "state": "NY", "name": name, "kind": kind, "county_fips": county, "funcstat": "A"}

    matcher = Matcher([gov("3600101", "Alder town", "cousub", "36001"), gov("3600102", "Alder village", "place", "36001"),
                       gov("3600301", "Alder town", "cousub", "36003"), gov("3600103", "Birch town", "cousub", "36001"),
                       ], ["36001", "36003"])

    def row(i: str, name: str, status: str, jtype: str = "Town", county: str = "36001", tech: str = "solar",
            rtype: str = "moratorium", currency: str = "in_force") -> dict:
        return {"id": i, "state": "NY", "jurisdiction": name, "jurisdiction_type": jtype, "status": status,
                "technology": tech, "restriction_type": rtype, "county_fips_all": county, "currency": currency,
                "scope": "multi_sector_data_centers" if i == "f" else "renewables_only"}

    rows = [
        row("a", "Birch", "expired"), row("b", "Town of Birch", "active", "Municipality", tech="wind"),
        row("c", "Alder", "pending"), row("d", "Alder Village", "active", "Municipality",
                                          currency="lapsed_unconfirmed"),
        row("e", "Alder", "unknown", county="36003"),
        row("f", "Nowhere", "active"), row("g", "Nowhere", "expired"),
        row("h", "Birch", "active", rtype="setback"), row("i", "New York", "active", "State"),
        row("j", "Albany County", "lifted", "County"),
        {**row("l", "Cedar", "active"), "scope": "data_center_only"},
    ]
    counts, places = build(rows, matcher)
    us = counts[0]
    check("one government counts once", us["jurisdictions"], 6)
    check("the most advanced status wins", (us["adopted"], us["expired"], us["proposed"], us["unknown"]), (3, 1, 1, 1))
    check("an adopted rule past its end date is flagged", us["lapsed_unconfirmed"], 1)
    check("a government with one renewables-only rule is not multi-sector", us["multi_sector"], 0)
    alone = build([r for r in rows if r["id"] == "f"], matcher)[0][0]
    check("a government whose every rule covers data centers is", alone["multi_sector"], 1)
    check("an unmatched name counts once", us["unmatched"], 1)
    birch = next(p for p in places if p["geoid"] == "3600103")
    check("both names of one town are one row", birch["record_ids"], "a;b")
    solar = next(c for c in counts if (c["technology"], c["state"]) == ("solar", "US"))
    check("status is read per technology", (solar["jurisdictions"], solar["adopted"], solar["expired"]), (6, 2, 2))
    ambiguous = build([row("k", "Alder", "active", "Municipality")], matcher)[0][0]
    check("a name two governments share is not guessed", ambiguous["unmatched"], 1)
    joined = build([row("k", "Alder", "active", "Municipality"), row("c", "Alder", "pending")], matcher)[0][0]
    check("and joins the one government of that name on record",
          (joined["jurisdictions"], joined["unmatched"]), (1, 0))
    print(f"{fails} failed")
    return 1 if fails else 0


def main(argv) -> int:
    if "--selftest" in argv:
        return selftest()
    us = run(read_csv(PROCESSED_DIR / "restrictions.csv"), read_csv(PROCESSED_DIR / "ended_restrictions.csv"))
    print("Moratorium census: " + ", ".join(f"{us[f]} {f}" for f in FIELDS[2:]))
    for c in read_csv(OUT):
        if c["state"] == "US" or c["technology"] == ALL:
            print(" ".join(f"{c[f]:>6}" if f in FIELDS[2:] else f"{c[f]:<16}" for f in FIELDS))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
