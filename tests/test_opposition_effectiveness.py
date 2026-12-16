"""scripts/opposition_effectiveness.py: the share of decided contested projects
that ended blocked, by decision year (data-centers' columns and tables)."""
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))


def test_selftest_passes():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "opposition_effectiveness.py"), "--selftest"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def _p(outcome, res):
    return {"outcome": outcome, "resolution_date": res, "event_date_text": ""}


def test_counts_only_confirmed_outcomes():
    import opposition_effectiveness as oe
    rows = [_p("blocked_confirmed", "2024-01-01")] * 3 + [_p("advanced_confirmed", "2024-06")] * 2 + \
        [_p("blocked_unverified", "2024-02-01"), _p("pending", "2024-02-01")]
    out, summary = oe.build(rows, date(2025, 1, 1))
    dated = [r for r in out if r["table"] == "dated"]
    assert dated == [{"table": "dated", "year": 2024, "opposed_decided": 5, "blocked": 3, "advanced": 2,
                      "blocked_share": 0.6, "ci_low": dated[0]["ci_low"], "ci_high": dated[0]["ci_high"]}]
    assert 0 < dated[0]["ci_low"] < 0.6 < dated[0]["ci_high"] < 1
    assert "not evidence that opposition caused" in summary["note"]


def test_columns_match_data_centers():
    import opposition_effectiveness as oe
    assert oe.FIELDS == ["table", "year", "opposed_decided", "blocked", "advanced", "blocked_share",
                         "ci_low", "ci_high"]


def test_shared_wilson_matches_trigger_backtest():
    import trigger_backtest as tb
    from common import wilson
    assert tb.wilson(3, 10) == wilson(3, 10, tb.Z90)
