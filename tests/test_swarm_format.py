"""The swarm harness and the (L)SAGE worker, shared with data-centers.

scripts/swarm.py and scripts/lsage_coverage.py are the same bytes as the
files of those names in data-centers, pinned by config/swarm_format.lock
(the SHA-256 of each and the data-centers commit they came from). A change
to either file is made in data-centers first; this repository then moves the
pin in its own pull request.
"""
import hashlib
import json
import subprocess
import sys

from common import ROOT

LOCK = ROOT / "config" / "swarm_format.lock"


def test_shared_files_match_the_lock():
    lock = json.loads(LOCK.read_text(encoding="utf-8"))
    assert lock["source_commit"], "the lock names the data-centers commit"
    for rel, want in lock["files"].items():
        got = hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()
        assert got == want, f"{rel} differs from config/swarm_format.lock: change it in data-centers first"


def test_shared_selftests():
    for script in ("scripts/swarm.py", "scripts/lsage_coverage.py"):
        p = subprocess.run([sys.executable, str(ROOT / script), "--selftest"], cwd=ROOT,
                           capture_output=True, text=True, timeout=300)
        assert p.returncode == 0, p.stdout[-2000:] + p.stderr[-2000:]


def test_jobs_name_their_parts():
    jobs = json.loads((ROOT / "config" / "swarm_jobs.json").read_text(encoding="utf-8"))["jobs"]
    ids = [j["id"] for j in jobs]
    assert len(ids) == len(set(ids)) and "lsage-county-coverage" in ids
    for j in jobs:
        w = j["worker"]
        if w["mode"] == "script":
            assert (ROOT / w["cmd"][1]).is_file(), f"{j['id']}: worker {w['cmd'][1]} not found"
        else:
            assert (ROOT / ".claude" / "agents" / f"{w['agent']}.md").is_file(), f"{j['id']}: no agent {w['agent']}"


def test_lsage_config_points_at_this_repository():
    cfg = json.loads((ROOT / "config" / "lsage.json").read_text(encoding="utf-8"))
    assert (ROOT / cfg["counties"]["path"]).is_file()
    for key in ("output", "years_output"):
        assert cfg[key].startswith("data/reference/")
