"""scripts/moratorium_census.py: local governments with a moratorium or ban on
record, each counted once (data-centers' unit, status groups and columns)."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import moratorium_census as mc  # noqa: E402
from common import PROCESSED_DIR, read_csv  # noqa: E402


def test_selftest_passes():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "moratorium_census.py"), "--selftest"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_columns_match_data_centers():
    # data-centers: state, jurisdictions, the five status groups, town_unrecorded (left out here).
    shared = ["state", "jurisdictions", "adopted", "expired", "proposed", "not_adopted", "unknown"]
    assert [f for f in mc.FIELDS if f in shared] == shared


def test_published_record_adds_up():
    restrictions = read_csv(PROCESSED_DIR / "restrictions.csv")
    ended = read_csv(PROCESSED_DIR / "ended_restrictions.csv")
    counts, places = mc.build(restrictions + ended,
                              mc.Matcher(read_csv(mc.CENSUS_GOVERNMENTS), mc.geo.all_counties()))
    us = counts[0]
    assert (us["technology"], us["state"]) == ("all", "US")
    assert us["jurisdictions"] == sum(us[g] for g in mc.GROUPS)
    states = [c for c in counts if c["technology"] == "all" and c["state"] != "US"]
    for f in mc.FIELDS[2:]:
        assert us[f] == sum(c[f] for c in states), f
    everywhere = [p for p in places if p["technology"] == "all"]
    geoids = [p["geoid"] for p in everywhere if p["geoid"]]
    assert len(geoids) == len(set(geoids))
    # Every counted record sits under exactly one government.
    ids = [i for p in everywhere for i in p["record_ids"].split(";")]
    assert sorted(ids) == sorted({r["id"] for r in restrictions + ended if mc.counted(r)})
    # A government is one count here and never more than its technologies' counts together.
    by_tech = sum(c["jurisdictions"] for c in counts if c["technology"] != "all" and c["state"] == "US")
    assert us["jurisdictions"] <= by_tech
