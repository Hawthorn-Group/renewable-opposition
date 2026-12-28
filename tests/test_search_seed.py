"""The search seed script, shared with data-centers.

scripts/search_seed.py is the same bytes as the file of that name in
data-centers, pinned by config/search_seed_format.lock. Change it there first;
this repository then moves the pin. The guide (docs/web_searching.md) and the
lists (config/search_seeds.json) belong to this repository.
"""
import hashlib
import json
import subprocess
import sys

from common import ROOT

LOCK = ROOT / "config" / "search_seed_format.lock"


def test_shared_file_matches_the_lock():
    lock = json.loads(LOCK.read_text(encoding="utf-8"))
    assert lock["source_commit"]
    for rel, want in lock["files"].items():
        assert hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() == want, f"{rel} differs from the lock"


def test_selftest_reads_this_repositorys_guide_and_lists():
    p = subprocess.run([sys.executable, str(ROOT / "scripts" / "search_seed.py"), "--selftest"], cwd=ROOT,
                       capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stdout + p.stderr
