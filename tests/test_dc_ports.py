"""The data-centers port ledger and its scanner (docs/DATA_CENTER_PORTS.md)."""
import copy
import hashlib
import subprocess

import pytest

import dc_ports as dp

ITEM = {"id": "a-check", "from": ["#1"], "idea": "x", "goals": ["R1"], "status": "queued", "priority": 2,
        "target": "", "reason": "y", "decided_on": "2026-12-27"}


def ledger(*items, **extra):
    return {"scanned_through": "a" * 40, "scanned_on": "2026-12-27", "items": list(items),
            "routine_titles": [r"\[skip ci\]", "^Daily research"], "routine_paths": ["data/"], "shared_files": [], **extra}


def test_the_committed_ledger_is_well_formed():
    real = dp.load()
    assert dp.errors(real) == []
    assert real["scanned_through"] != "0" * 40
    for pair in real["shared_files"]:
        assert (dp.ROOT / pair["here"]).is_file() and (dp.ROOT / pair["lock"]).is_file()


def test_every_ported_or_covered_item_points_at_files_that_exist():
    for item in dp.load()["items"]:
        if item["status"] in ("ported", "covered"):
            for path in item["target"].split(", "):
                assert (dp.ROOT / path).exists(), f"{item['id']}: {path}"


@pytest.mark.parametrize("change, says", [
    ({"status": "done"}, "unknown status"), ({"from": ["1025"]}, "#123"), ({"goals": []}, "R1 to R6"),
    ({"priority": 0}, "priority"), ({"status": "ported", "target": "x"}, "ported_in"),
    ({"status": "covered"}, "target"), ({"decided_on": "today"}, "not a date"), ({"reason": " "}, "reason"),
])
def test_a_bad_item_is_refused(change, says):
    assert dp.errors(ledger(ITEM)) == []
    assert any(says in e for e in dp.errors(ledger({**ITEM, **change})))


def test_ids_are_unique_and_the_queue_is_in_priority_order():
    assert any("twice" in e for e in dp.errors(ledger(ITEM, copy.deepcopy(ITEM))))
    items = [{**ITEM, "id": "b", "priority": 3}, {**ITEM, "id": "c", "priority": 1},
             {**ITEM, "id": "d", "priority": 1, "status": "covered", "target": "x"}, {**ITEM, "id": "e", "priority": 1}]
    assert [i["id"] for i in dp.queued(ledger(*items))] == ["c", "e", "b"]


@pytest.fixture
def repo(tmp_path):
    def git(*args):
        return subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@example.org",
                               "-c", "commit.gpgsign=false", *args], check=True, capture_output=True, text=True).stdout

    def commit(path, text, subject):
        (tmp_path / path).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / path).write_text(text)
        git("add", "-A")
        git("commit", "-qm", subject)

    git("init", "-qb", "main")
    commit("README.md", "one", "Start")
    base = git("rev-parse", "HEAD").strip()
    git("checkout", "-qb", "topic")
    commit("recall.py", '"""What became of each recall."""\n', "work in progress")
    git("checkout", "-q", "main")
    git("merge", "-q", "--no-ff", "topic", "-m", "Merge pull request #7 from x/topic\n\nRead recall results")
    commit("scan.py", "x = 1\n", "Widen the scan (#8)")
    commit("log.py", "x = 1\n", "Daily research: 2026-12-01 (#9)")
    commit("data/rows.csv", "a\n", "Add rows (#10)")
    return tmp_path, base


def test_a_scan_lists_merges_and_squashes_and_counts_the_routine_ones(repo):
    path, base = repo
    found, left_out = dp.changes(path, base, "main", ledger())
    assert [(c["pr"], c["title"]) for c in found] == [("#7", "Read recall results"), ("#8", "Widen the scan (#8)")]
    assert found[0]["files"] == ["A recall.py"]
    assert found[0]["new_scripts"] == {"recall.py": "What became of each recall."}
    assert left_out == 2  # the routine title, and the change under data/ only


def test_a_shared_file_that_moved_is_reported(repo, tmp_path_factory):
    path, _ = repo
    here = tmp_path_factory.mktemp("here")
    (here / "scan.py").write_bytes((path / "scan.py").read_bytes())
    pair = {"here": "scan.py", "data_centers": "scan.py", "lock": "x.lock"}
    assert dp.format_drift(path, "main", ledger(shared_files=[pair]), here) == []
    (here / "scan.py").write_text("x = 2\n")
    assert len(dp.format_drift(path, "main", ledger(shared_files=[pair]), here)) == 1
    assert "has no" in dp.format_drift(path, "main", ledger(shared_files=[{**pair, "data_centers": "gone.py"}]), here)[0]


def test_every_shared_file_matches_the_hash_its_lock_pins():
    for pair in dp.load()["shared_files"]:
        digest = hashlib.sha256((dp.ROOT / pair["here"]).read_bytes()).hexdigest()
        assert digest in (dp.ROOT / pair["lock"]).read_text(), pair["here"]
