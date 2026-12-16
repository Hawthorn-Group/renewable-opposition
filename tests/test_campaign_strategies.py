"""scripts/campaign_strategies.py: two-coder strategy codes and their measurement."""
import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_selftest_passes():
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "campaign_strategies.py"), "--selftest"],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_codebook_codes_are_unique_and_sided():
    book = json.loads((ROOT / "config" / "campaign_strategies.json").read_text(encoding="utf-8"))
    codes = [s["code"] for s in book["strategies"]]
    assert len(codes) == len(set(codes))
    assert {s["side"] for s in book["strategies"]} == set(book["sides"])


def test_committed_codes_are_two_coder_and_quoted_from_the_record():
    book = json.loads((ROOT / "config" / "campaign_strategies.json").read_text(encoding="utf-8"))
    known = {s["code"] for s in book["strategies"]}
    with (ROOT / "data" / "processed" / "contested_projects.csv").open(encoding="utf-8") as f:
        text = {r["id"]: (r["long_description"] or r["description"]) for r in csv.DictReader(f)}
    with (ROOT / "data" / "review" / "campaign_strategies.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert rows
    for r in rows:
        assert r["code"] in known
        assert r["timing"] in book["timing"]
        assert r["drafter"] and r["reviewer"] and r["drafter"] != r["reviewer"]
        if r["project_id"] in text:  # a record later dropped from the table keeps its row
            assert r["quote_drafter"] in text[r["project_id"]]
