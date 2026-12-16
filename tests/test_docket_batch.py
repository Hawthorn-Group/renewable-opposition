import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_docket_batch_selftest():
    out = subprocess.run([sys.executable, "scripts/docket_batch.py", "--selftest"], cwd=ROOT,
                         capture_output=True, text=True, check=True)
    assert "ok" in out.stdout


def test_state_dockets_config():
    cfg = json.loads((ROOT / "config" / "state_dockets.json").read_text(encoding="utf-8"))
    for st, d in cfg["states"].items():
        assert len(st) == 2 and st.isupper()
        for k in ("body", "jurisdiction", "search_hint"):
            assert d.get(k), (st, k)
        assert "cloud_access" in d and "case_portal" in d, st
