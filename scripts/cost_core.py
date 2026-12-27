"""cost_core.py: the cost model's shared core, format version 2.

One file, kept byte for byte the same in two repositories:
pricephillips/data-centers (cost_core.py) and
pricephillips/renewable-opposition (scripts/cost_core.py). Each repository
pins its SHA-256 in a cost format lock (configs/cost_format.lock there,
config/cost_format.lock in renewable-opposition), and the weekly
variable-format.yml job compares the two locks.

It holds the parts of the cost ledger that do not depend on the industry:

  - the anchor format: validate_anchors, with two optional extensions
    (per-technology anchors and per-market figures), anchor, anchor_range,
    county_key, county_names and stale_ids;
  - dates: parse_partial and span_range (day, month or year precision);
  - range arithmetic on (low, high) pairs: delay_cost (escalation plus the
    deferral of a project's net value), capital_at_risk and carrying;
  - the wording guard: BANNED and banned_hits;
  - the lock check: sha256_file, lock_problems and compare_locks.

What a project is, its capital basis, its revenue model, the anchor values,
the ledger columns and every text stay in each repository's own modules.

The core is standard library only. It reads no repository file and names no
repository path, and it imports nothing from either repository.

Version 2 (2026-12-27) corrects the cost of a delay. Version 1 added
undiscounted escalation to the present value given up on the whole net income
stream. It never credited that the construction money is also spent later, so
it overstated the cost. delay_cost replaces version 1's escalation and
deferral_cost.

Changing anything in this file changes the format: copy the same bytes to
both repositories and update both locks in the same week.

Usage
  python cost_core.py --selftest
  python cost_core.py --compare-lock MINE THEIRS
      MINE is this repository's cost lock and THEIRS the sibling's. Prints
      each difference, and fails when this file does not match MINE or the
      two locks differ.
"""

from __future__ import annotations

import argparse
import calendar
import hashlib
import json
import os
import re
import sys
from datetime import date

FORMAT_VERSION = 2
LOCK_KEYS = ("format_version", "core_sha256")

DAYS_PER_MONTH = 30.44

# Scorekeeping and causal wording. A cost module fails its run when its own
# generated text matches; names copied from records are the caller's to skip.
BANNED = re.compile(r"\b(win|wins|loss|losses|lost|caused by|attributable to|due to opposition)\b",
                    re.IGNORECASE)

ANCHOR_FIELDS = ("anchor_id", "description", "unit", "source", "source_date", "confidence",
                 "reverify_by")
CONFIDENCE = ("published", "assumption")


# ---------------------------------------------------------------------------
# Anchor format
# ---------------------------------------------------------------------------

class AnchorError(ValueError):
    pass


def _is_number(v) -> bool:
    """An int or a float. True and False are refused: JSON true would price as 1."""
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def validate_anchors(anchors: list[dict], required=(), technologies=(),
                     market_anchors=()) -> dict[str, dict]:
    """Check every anchor's fields and return the anchors by id.

    Every anchor needs an id, description, unit, source, source_date
    (YYYY-MM), confidence (published or assumption), reverify_by (YYYY-MM-DD)
    and numbers 0 <= value_low <= value_high. A published anchor needs a
    source_url that starts with http. Each id in `required` must be present.

    Two extensions, each refused unless the caller enables it:
      technologies    an anchor may name a `technology` from this list; its
                      id then ends in _<technology>.
      market_anchors  the anchors listed may carry `markets`: entries with a
                      market name, source, source_url, two-letter states,
                      optional counties and their own value range.
    """
    by_id: dict[str, dict] = {}
    for a in anchors:
        aid = a.get("anchor_id", "?")
        for f in ANCHOR_FIELDS:
            if not str(a.get(f) or "").strip():
                raise AnchorError(f"anchor {aid}: missing {f}")
        if aid in by_id:
            raise AnchorError(f"anchor {aid}: duplicate id")
        if a["confidence"] not in CONFIDENCE:
            raise AnchorError(f"anchor {aid}: confidence must be published or assumption")
        if a["confidence"] == "published" and not str(a.get("source_url") or "").startswith("http"):
            raise AnchorError(f"anchor {aid}: published anchor needs a source_url")
        lo, hi = a.get("value_low"), a.get("value_high")
        if not all(_is_number(v) for v in (lo, hi)) or not 0 <= lo <= hi:
            raise AnchorError(f"anchor {aid}: needs 0 <= value_low <= value_high")
        if not re.fullmatch(r"\d{4}-\d{2}", a["source_date"]):
            raise AnchorError(f"anchor {aid}: source_date must be YYYY-MM")
        try:
            date.fromisoformat(a["reverify_by"])
        except ValueError:
            raise AnchorError(f"anchor {aid}: reverify_by must be YYYY-MM-DD") from None
        tech = a.get("technology", "")
        if tech and tech not in technologies:
            if not technologies:
                raise AnchorError(f"anchor {aid}: technology is not used here")
            raise AnchorError(f"anchor {aid}: technology must be one of {', '.join(technologies)}")
        if tech and not aid.endswith("_" + tech):
            raise AnchorError(f"anchor {aid}: a {tech} anchor's id ends in _{tech}")
        markets = a.get("markets") or []
        if markets and aid not in market_anchors:
            raise AnchorError(f"anchor {aid}: only {', '.join(market_anchors) or 'no anchors'} take markets")
        for m in markets:
            name = str(m.get("market") or "").strip()
            for f in ("market", "source", "source_url"):
                if not str(m.get(f) or "").strip():
                    raise AnchorError(f"anchor {aid} market {name or '?'}: missing {f}")
            if not str(m["source_url"]).startswith("http"):
                raise AnchorError(f"anchor {aid} market {name}: source_url must be a URL")
            states = m.get("states") or []
            if not states or not all(re.fullmatch(r"[A-Z]{2}", st or "") for st in states):
                raise AnchorError(f"anchor {aid} market {name}: states must be two-letter codes")
            mlo, mhi = m.get("value_low"), m.get("value_high")
            if not all(_is_number(v) for v in (mlo, mhi)) or not 0 <= mlo <= mhi:
                raise AnchorError(f"anchor {aid} market {name}: needs 0 <= value_low <= value_high")
        by_id[aid] = a
    missing = [i for i in required if i not in by_id]
    if missing:
        raise AnchorError(f"anchors missing: {', '.join(missing)}")
    return by_id


def anchor(anchors: dict, base: str, technology: str = "") -> dict:
    """The technology's own anchor (<base>_<technology>) when there is one,
    else the shared one."""
    return (technology and anchors.get(f"{base}_{technology}")) or anchors[base]


def pair(a: dict) -> tuple[float, float]:
    """An anchor's (value_low, value_high)."""
    return a["value_low"], a["value_high"]


def county_key(name: str) -> str:
    """'St. Joseph County' and 'st joseph' -> 'stjoseph'; 'La Porte' and
    'laporte' -> 'laporte'."""
    n = (name or "").strip().lower()
    n = n[:-len(" county")] if n.endswith(" county") else n
    return re.sub(r"[^a-z]", "", n)


def county_names(county: str) -> set[str]:
    return {county_key(c) for c in re.split(r"[;,]", county or "") if county_key(c)}


def anchor_range(a: dict, state: str, county: str) -> tuple[float, float, str]:
    """(low, high, market name or "") for a project. A market entry applies
    when the project's state is listed and, if the entry lists counties,
    every county the project names is among them."""
    counties = county_names(county)
    for m in a.get("markets") or []:
        if state not in m["states"]:
            continue
        listed = {county_key(c) for c in m.get("counties") or []}
        if listed and not (counties and counties <= listed):
            continue
        return m["value_low"], m["value_high"], m["market"]
    return a["value_low"], a["value_high"], ""


def stale_ids(anchors: dict[str, dict], as_of: date) -> set[str]:
    """Anchors past their reverify_by date on `as_of`."""
    return {i for i, a in anchors.items() if as_of > date.fromisoformat(a["reverify_by"])}


# ---------------------------------------------------------------------------
# Dates
# ---------------------------------------------------------------------------

def parse_partial(v: str) -> tuple[date | None, str]:
    """(date, precision) for YYYY-MM-DD, YYYY-MM (floored to the 1st) or
    YYYY; (None, "") for anything else."""
    s = (v or "").strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):
        try:
            return date.fromisoformat(s), "day"
        except ValueError:
            return None, ""
    if re.fullmatch(r"\d{4}-\d{2}", s):
        y, m = int(s[:4]), int(s[5:])
        return (date(y, m, 1), "month") if 1 <= m <= 12 else (None, "")
    if re.fullmatch(r"\d{4}", s):
        return date(int(s), 1, 1), "year"
    return None, ""


def _month_slack(d: date, precision: str) -> int:
    return calendar.monthrange(d.year, d.month)[1] - 1 if precision == "month" else 0


def span_range(start: date, start_precision: str, end: date, end_precision: str) -> tuple[int, int]:
    """(shortest, longest) span in days. A month-precision date is stored as
    the 1st of its month, so the true date is on or after it: a
    month-precision start can only shorten the span (by up to the rest of the
    month), a month-precision end only lengthen it. The low end is floored at
    1 day."""
    span = (end - start).days
    return max(1, span - _month_slack(start, start_precision)), span + _month_slack(end, end_precision)


# ---------------------------------------------------------------------------
# Range arithmetic: every argument and result is a (low, high) pair
# ---------------------------------------------------------------------------

def capital_at_risk(capital, share) -> tuple[float, float]:
    """Development capital at risk on a block: capital x predevelopment share."""
    return capital[0] * share[0], capital[1] * share[1]


def carrying(deployed, rate, *, months=None, days=None) -> tuple[float, float]:
    """Carrying cost on capital already deployed: deployed x annual rate x
    months / 12. Give the span as months, or as days (divided by
    DAYS_PER_MONTH)."""
    if (months is None) == (days is None):
        raise ValueError("carrying: give months or days, not both")
    if days is not None:
        return (deployed[0] * rate[0] * days[0] / DAYS_PER_MONTH / 12,
                deployed[1] * rate[1] * days[1] / DAYS_PER_MONTH / 12)
    return deployed[0] * rate[0] * months[0] / 12, deployed[1] * rate[1] * months[1] / 12


def stream_value(net: float, years: float, r: float) -> float:
    """Present value, at the start date, of `net` a year for `years` years."""
    return net * years if r <= 0 else net * (1 - (1 + r) ** -years) / r


def delay_at(capital: float, g: float, r: float, months: float, value: float | None) -> tuple[float, float]:
    """(escalation, deferral) at single values, in present dollars at the
    original start date.

    A project worth `value` at its start costs `capital` to build. Started t
    years later, its present value is ((value - capital x (1 + g)^t) x D) with
    D = (1 + r)^-t. The fall in value splits exactly into
      escalation  capital x ((1 + g)^t - 1) x D, the higher price of the same
                  building, paid later;
      deferral    (value - capital) x (1 - D), the time value of the net gain.
    The net gain is floored at 0: a project worth building recovers at least
    its cost, so a stream that falls short of it (a first lease term, say) is
    read as breaking even, never as a gain from waiting. With no `value` the
    deferral is 0 and only escalation is priced."""
    t = months / 12
    d = 1.0 if r <= 0 else (1 + r) ** -t
    gain = 0.0 if value is None else max(0.0, value - capital)
    return capital * ((1 + g) ** t - 1) * d, gain * (1 - d)


RATE_STEPS = 20


def delay_cost(capital, escalation_rate, discount, months, net=None, term=None) -> dict:
    """Cost of starting a project `months` later: ranges for `escalation`,
    `deferral` and their `total`. Every argument is a (low, high) pair. `net`
    (net income a year) and `term` (years) may both be left out, which prices
    escalation alone.

    Each range is the extreme over every combination of the inputs, so the
    total is not the sum of the two components' ends: a higher capital cost
    raises escalation and lowers the net gain deferred. The total has its
    minimum in capital where the net gain reaches 0, so that point is tried
    when it lies inside the capital range, and the discount rate, in which the
    cost is not monotone, is stepped across its range."""
    if (net is None) != (term is None):
        raise ValueError("delay_cost: give both net and term, or neither")
    r0, r1 = discount
    rates = sorted({r0 + (r1 - r0) * i / RATE_STEPS for i in range(RATE_STEPS + 1)})
    points = []
    for r in rates:
        values = {None} if net is None else {stream_value(net[0], term[0], r), stream_value(net[1], term[1], r)}
        for v in values:
            capitals = {capital[0], capital[1]}
            if v is not None:
                capitals.add(min(max(v, capital[0]), capital[1]))
            points += [delay_at(c, g, r, mo, v) for c in capitals
                       for g in set(escalation_rate) for mo in set(months)]
    esc, dfr = [p[0] for p in points], [p[1] for p in points]
    tot = [p[0] + p[1] for p in points]
    return {"escalation": (min(esc), max(esc)), "deferral": (min(dfr), max(dfr)), "total": (min(tot), max(tot))}


# ---------------------------------------------------------------------------
# Wording guard
# ---------------------------------------------------------------------------

def banned_hits(texts: dict[str, str]) -> list[str]:
    """'name:line' for every line of every text that uses banned wording."""
    return [f"{name}:{i}" for name, text in texts.items()
            for i, line in enumerate(text.splitlines(), 1) if BANNED.search(line)]


# ---------------------------------------------------------------------------
# Lock
# ---------------------------------------------------------------------------

def sha256_file(path) -> str:
    """SHA-256 with CRLF line endings read as LF."""
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read().replace(b"\r\n", b"\n")).hexdigest()


def _read_lock(path) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def lock_problems(lock_path, core_path=__file__) -> list[str]:
    """This core file against a cost format lock: format version and hash."""
    name = os.path.basename(str(lock_path))
    try:
        lock = _read_lock(lock_path)
    except (OSError, ValueError):
        return [f"{name}: missing or unreadable"]
    probs = []
    if lock.get("format_version") != FORMAT_VERSION:
        probs.append(f"{name}: format_version {lock.get('format_version')} but "
                     f"cost_core.py is {FORMAT_VERSION}")
    try:
        got = sha256_file(core_path)
    except OSError:
        return probs + ["cost_core.py: missing"]
    if got != lock.get("core_sha256"):
        probs.append(f"cost_core.py: SHA-256 {got[:12]} differs from {name} core_sha256 "
                     f"{str(lock.get('core_sha256'))[:12]}: a change to the shared core "
                     "bumps the lock in both repositories")
    return probs


def compare_locks(mine, theirs, core_path=__file__) -> list[str]:
    """This repository's lock problems, plus every lock key that differs
    between this repository's lock and the sibling's."""
    probs = lock_problems(mine, core_path)
    try:
        a, b = _read_lock(mine), _read_lock(theirs)
    except (OSError, ValueError) as exc:
        return probs + [f"cost lock: cannot read ({type(exc).__name__}: {exc})"]
    probs += [f"cost lock: {k} is {a.get(k)!r} here and {b.get(k)!r} in the sibling; copy "
              "cost_core.py and the lock so both repositories run one core"
              for k in LOCK_KEYS if a.get(k) != b.get(k)]
    return probs


# ---------------------------------------------------------------------------
# Selftest (fixtures only; reads no repository file)
# ---------------------------------------------------------------------------

def _fixture() -> list[dict]:
    base = dict(description="d", unit="u", source="s", source_date="2026-01",
                confidence="published", source_url="https://example.org/x",
                reverify_by="2027-01-31")
    return [dict(base, anchor_id="capex_per_mw", value_low=10e6, value_high=12e6),
            dict(base, anchor_id="capex_per_mw_solar", technology="solar",
                 value_low=1e6, value_high=2e6),
            dict(base, anchor_id="carrying_rate", value_low=0.07, value_high=0.10,
                 confidence="assumption", source_url="", reverify_by="2026-06-30")]


def selftest() -> int:
    import tempfile
    ok = True

    def check(label, cond):
        nonlocal ok
        print(f"  {'PASS' if cond else 'FAIL'}  {label}")
        if not cond:
            ok = False

    techs = ("solar", "wind")

    def raises(mutate, **kw) -> bool:
        bad = _fixture()
        mutate(bad)
        try:
            validate_anchors(bad, **kw)
        except AnchorError:
            return True
        return False

    by_id = validate_anchors(_fixture(), required=("carrying_rate",), technologies=techs)
    check("anchors: a valid registry loads by id", set(by_id) == {"capex_per_mw", "capex_per_mw_solar",
                                                                   "carrying_rate"})
    check("anchors: published without a URL fails",
          raises(lambda b: b[0].update(source_url=""), technologies=techs))
    check("anchors: an assumption may omit its URL", not raises(lambda b: None, technologies=techs))
    check("anchors: low above high fails", raises(lambda b: b[0].update(value_low=13e6), technologies=techs))
    check("anchors: a boolean value fails (JSON true is not 1)",
          raises(lambda b: b[0].update(value_low=True, value_high=True), technologies=techs))
    check("anchors: bad confidence fails", raises(lambda b: b[0].update(confidence="guess"), technologies=techs))
    check("anchors: source_date must be YYYY-MM", raises(lambda b: b[0].update(source_date="2026"),
                                                         technologies=techs))
    check("anchors: reverify_by must be a date", raises(lambda b: b[0].update(reverify_by="soon"),
                                                        technologies=techs))
    check("anchors: duplicate id fails", raises(lambda b: b.append(dict(b[0])), technologies=techs))
    check("anchors: a missing required id fails",
          raises(lambda b: None, required=("capex_per_mw_wind",), technologies=techs))
    check("technology: refused when the repository passes no technologies", raises(lambda b: None))
    check("technology: an unknown technology fails",
          raises(lambda b: b[1].update(technology="nuclear"), technologies=techs))
    check("technology: the id must end in _<technology>",
          raises(lambda b: b[1].update(anchor_id="solar_capex"), technologies=techs))
    check("technology: its own anchor wins, the shared one is the fallback",
          anchor(by_id, "capex_per_mw", "solar")["anchor_id"] == "capex_per_mw_solar"
          and anchor(by_id, "capex_per_mw", "wind")["anchor_id"] == "capex_per_mw"
          and anchor(by_id, "capex_per_mw")["anchor_id"] == "capex_per_mw")

    mk = dict(market="Testville", states=["IA"], counties=["linn"], value_low=8e6, value_high=9e6,
              source="s", source_url="https://example.org/m")
    check("markets: refused unless the anchor is a market anchor",
          raises(lambda b: b[0].update(markets=[mk]), technologies=techs))
    m_ok = _fixture()[:1]
    m_ok[0]["markets"] = [mk]
    mby = validate_anchors(m_ok, market_anchors=("capex_per_mw",))
    check("markets: a valid entry loads", mby["capex_per_mw"]["markets"][0]["market"] == "Testville")
    for label, change in (("without a source URL", dict(source_url="")),
                          ("with a bad state code", dict(states=["Iowa"])),
                          ("with a boolean value", dict(value_low=False, value_high=True))):
        bad = _fixture()[:1]
        bad[0]["markets"] = [dict(mk, **change)]
        try:
            validate_anchors(bad, market_anchors=("capex_per_mw",))
            failed = False
        except AnchorError:
            failed = True
        check(f"markets: an entry {label} fails", failed)
    a = mby["capex_per_mw"]
    check("markets: county inside the entry takes the market range",
          anchor_range(a, "IA", "Linn County") == (8e6, 9e6, "Testville"))
    check("markets: a county outside, or one of two outside, falls back to national",
          anchor_range(a, "IA", "polk") == (10e6, 12e6, "")
          and anchor_range(a, "IA", "linn; polk") == (10e6, 12e6, ""))
    check("markets: county names match across case, the word County and punctuation",
          county_names("St. Joseph; La Porte") == {county_key("St Joseph County"), county_key("laporte")})
    check("stale: past reverify_by only", stale_ids(by_id, date(2026, 10, 19)) == {"carrying_rate"})

    check("dates: day, month and year precision",
          parse_partial("2026-03-04") == (date(2026, 3, 4), "day")
          and parse_partial("2026-03") == (date(2026, 3, 1), "month")
          and parse_partial("2026") == (date(2026, 1, 1), "year")
          and parse_partial("2026-13") == (None, "") and parse_partial("March") == (None, ""))
    check("span: day precision is not widened",
          span_range(date(2026, 1, 15), "day", date(2026, 7, 14), "day") == (180, 180))
    check("span: a month-precision start shortens by up to (31 - 1) days",
          span_range(date(2026, 1, 1), "month", date(2026, 7, 20), "day") == (170, 200))
    check("span: a month-precision end lengthens; the low end is floored at 1",
          span_range(date(2026, 3, 1), "month", date(2026, 3, 10), "day") == (1, 9)
          and span_range(date(2026, 1, 1), "day", date(2026, 2, 1), "month") == (31, 58))

    check("capital at risk: capital x share", capital_at_risk((1e9, 1.2e9), (0.01, 0.03)) == (1e9 * 0.01, 1.2e9 * 0.03))
    check("carrying: by days and by months",
          carrying((1e6, 2e6), (0.07, 0.10), days=(91, 91)) == (1e6 * 0.07 * 91 / DAYS_PER_MONTH / 12,
                                                                 2e6 * 0.10 * 91 / DAYS_PER_MONTH / 12)
          and carrying((1e6, 2e6), (0.07, 0.10), months=(6, 6)) == (1e6 * 0.07 * 6 / 12, 2e6 * 0.10 * 6 / 12))
    try:
        carrying((1, 1), (0.1, 0.1))
        both_missing = False
    except ValueError:
        both_missing = True
    check("carrying: refuses a call with no span", both_missing)

    def near(x, y, tol=1e-9):
        return abs(x - y) <= tol * max(1.0, abs(x), abs(y))

    # Hand case: $1.0B to build, $160M a year for 15 years, 10% cost of
    # capital, 5% escalation, 12 months late.
    one = delay_cost((1e9, 1e9), (0.05, 0.05), (0.1, 0.1), (12, 12), (1.6e8, 1.6e8), (15, 15))
    v = 1.6e8 * (1 - 1.1 ** -15) / 0.1
    check("delay: escalation is the higher price, paid a year later", near(one["escalation"][0], 1e9 * 0.05 / 1.1))
    check("delay: deferral is the time value of the net gain", near(one["deferral"][0], (v - 1e9) * (1 - 1 / 1.1)))
    check("delay: the two add up to the fall in the project's present value",
          near(one["total"][0], (v - 1e9) - (v - 1e9 * 1.05) / 1.1))
    check("delay: far below the version 1 figure, which deferred the whole stream",
          one["total"][0] < 0.7 * (1e9 * 0.05 + v * (1 - 1 / 1.1)))
    check("delay: a stream below the capital cost breaks even, never gains from waiting",
          delay_cost((1e9, 1e9), (0.0, 0.0), (0.1, 0.1), (12, 12), (1e7, 1e7), (10, 10))["total"] == (0.0, 0.0))
    check("delay: no slip and no discounting cost what they should",
          delay_cost((1e9, 1e9), (0.05, 0.05), (0.1, 0.1), (0, 0), (1.6e8, 1.6e8), (15, 15))["total"] == (0.0, 0.0)
          and near(delay_cost((1e9, 1e9), (0.05, 0.05), (0, 0), (12, 12), (1.6e8, 1.6e8), (15, 15))["total"][0], 5e7))
    alone = delay_cost((1e9, 1.2e9), (0.04, 0.06), (0.07, 0.10), (6, 9))
    check("delay: without income, escalation alone",
          alone["deferral"] == (0.0, 0.0) and alone["total"] == alone["escalation"]
          and near(alone["total"][0], 1e9 * (1.04 ** 0.5 - 1) * 1.1 ** -0.5)
          and near(alone["total"][1], 1.2e9 * (1.06 ** 0.75 - 1) * 1.07 ** -0.75))
    try:
        delay_cost((1, 1), (0, 0), (0, 0), (1, 1), net=(1, 1))
        half_given = False
    except ValueError:
        half_given = True
    check("delay: refuses net income without a term", half_given)
    args = ((1.0e9, 1.6e9), (0.03, 0.07), (0.06, 0.12), (10, 14), (1.1e8, 2.2e8), (10, 15))
    out = delay_cost(*args)
    grid = [[lo + (hi - lo) * i / 6 for i in range(7)] for lo, hi in args]
    inside = []
    for c in grid[0]:
        for g in grid[1][::3]:
            for r in grid[2]:
                for t in grid[3][::3]:
                    for n in grid[4]:
                        for y in grid[5][::3]:
                            e, d = delay_at(c, g, r, t, stream_value(n, y, r))
                            inside.append((e, d, e + d))
    check("delay: the ranges hold every combination inside them (9,261 tried)",
          len(inside) == 9261 and all(
              out[k][0] - 1 <= min(p[i] for p in inside) and max(p[i] for p in inside) <= out[k][1] + 1
              for i, k in enumerate(("escalation", "deferral", "total"))))
    check("delay: the total lies within the sum of the components' ends",
          out["escalation"][0] + out["deferral"][0] <= out["total"][0] <= out["total"][1]
          <= out["escalation"][1] + out["deferral"][1])

    check("wording: scorekeeping, attribution and 'due to opposition' are caught, one hit per line",
          banned_hits({"x": "a cost attributable to opposition\nthe county lost\nfine\n"
                            "a slip due to opposition\nthe projected loss of revenue"})
          == ["x:1", "x:2", "x:4", "x:5"])
    check("wording: plain cost text is clean",
          banned_hits({"x": "deferred revenue exposure, an upper bound; the closest town"}) == [])

    with tempfile.TemporaryDirectory() as td:
        core = os.path.join(td, "cost_core.py")
        with open(core, "wb") as fh:
            fh.write(b"core\r\nbytes\n")
        lock = {"format_version": FORMAT_VERSION, "core_sha256": sha256_file(core), "updated": "fixture"}
        mine, same, other = (os.path.join(td, n) for n in ("mine.lock", "same.lock", "other.lock"))
        for path, body in ((mine, lock), (same, dict(lock, updated="other day")),
                           (other, dict(lock, core_sha256="0" * 64))):
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(body, fh)
        check("lock: CRLF reads as LF", sha256_file(core) == hashlib.sha256(b"core\nbytes\n").hexdigest())
        check("lock: a matching core passes", lock_problems(mine, core) == [])
        check("lock: a changed core is named", any("SHA-256" in p for p in lock_problems(other, core)))
        check("lock: a missing lock is named", lock_problems(os.path.join(td, "none.lock"), core)
              == ["none.lock: missing or unreadable"])
        check("compare: equal keys pass even when 'updated' differs", compare_locks(mine, same, core) == [])
        check("compare: a different core hash is named",
              any("core_sha256" in p and "sibling" in p for p in compare_locks(mine, other, core)))

    print("selftest:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--compare-lock", nargs=2, metavar=("MINE", "THEIRS"),
                    help="compare this repository's cost lock with the sibling's")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.compare_lock:
        probs = compare_locks(*a.compare_lock)
        for p in probs:
            print(f"cost_core: {p}")
        print("cost_core: locks", "differ" if probs else "match")
        return 1 if probs else 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
