"""scripts/review_merge.py: review files merged by key, so branches that each
append rows merge over each other."""
import subprocess

import review_merge as rm

HEAD = "instrument_id,jurisdiction,state,primary_source_url,verdict,checked_on,note,reviewer,access,archived_url\n"
LOG_HEAD = "date,queue,key,outcome,note\n"
SOURCES = "data/review/restriction_sources.csv"


def row(i, verdict="confirmed", on="2026-11-08"):
    return f"{i},P,KS,https://example.gov/{i},{verdict},{on},n,a + b,opened,\n"


def log(day, key, outcome="written"):
    return f"{day},restriction,{key},{outcome},x\n"


def test_selftest():
    assert rm.selftest() == 0


def test_branches_that_append_to_the_same_files_merge_in_git(tmp_path, monkeypatch):
    monkeypatch.setattr(rm, "ROOT", tmp_path)

    def git(*a):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a], cwd=tmp_path, check=True,
                       capture_output=True)

    def commit(msg, sources, logtext):
        (tmp_path / SOURCES).write_text(sources, newline="")
        (tmp_path / rm.LOG).write_text(logtext, newline="")
        git("add", "-A")
        git("commit", "-q", "-m", msg)

    (tmp_path / "data/review").mkdir(parents=True)
    git("init", "-q", "-b", "main")
    git("config", "user.name", "t")
    git("config", "user.email", "t@example.org")
    commit("base", HEAD + row("a"), LOG_HEAD + log("2026-11-07", "a"))
    for name, extra, day in (("one", row("b") + row("c"), "2026-11-08"),
                             ("two", row("b", on="2026-11-09") + row("c", "contradicts", "2026-11-09") + row("d"),
                              "2026-11-09")):
        git("checkout", "-q", "-b", name, "main")
        commit(name, HEAD + row("a") + extra, LOG_HEAD + log("2026-11-07", "a") + log(day, "b") + log(day, "c"))
    git("checkout", "-q", "-b", "all", "main")
    assert rm.merge_ref("one") == 0 and rm.merge_ref("two") == 0
    # b: the earlier of two agreeing readings. c: the readings disagree, so no
    # row and a disputed line. d: read once. Every attempt is in the log.
    assert (tmp_path / SOURCES).read_text() == HEAD + row("a") + row("b") + row("d")
    lines = (tmp_path / rm.LOG).read_text().splitlines()
    assert len(lines) == 7 and lines[-1].startswith("2026-11-09,restriction,c,disputed,")
    assert rm.merge_ref("two") == 0                      # already merged: nothing to do
    # Both branches are now ancestors, so their pull requests close as merged.
    for name in ("one", "two"):
        assert subprocess.run(["git", "merge-base", "--is-ancestor", name, "HEAD"], cwd=tmp_path).returncode == 0


def test_a_row_changed_differently_on_both_sides_stops_the_merge():
    base = HEAD + row("a")
    try:
        rm.merge_rows(SOURCES, base, HEAD + row("a", on="2026-11-09"), HEAD + row("a", "contradicts"))
    except rm.Conflict as e:
        assert "changed differently" in str(e)
    else:
        raise AssertionError("expected a conflict")


def test_state_law_rows_from_two_branches_merge_by_policy():
    path = "data/review/state_policies_candidates.csv"
    head = "policy_id,state,summary\n"
    base = head + "ME-other-1,ME,old\nVA-other-1,VA,old\n"
    ours = head + "ME-other-1,ME,new\nVA-other-1,VA,old\nOR-other-2,OR,x\n"
    theirs = head + "ME-other-1,ME,old\nVA-other-1,VA,new\nVA-local_preemption-1,VA,y\n"
    merged, disputed, _ = rm.merge_rows(path, base, ours, theirs)
    assert merged == head + "ME-other-1,ME,new\nVA-other-1,VA,new\nOR-other-2,OR,x\nVA-local_preemption-1,VA,y\n"
    assert disputed == []


QUEUE = "data/review/queue.csv"
QUEUE_HEAD = "queue_id,source_id,entity_type,state,county,municipality,project_name,technology,source_url,description,review_status\n"


def lead(qid, name, status="lead", county=""):
    return f"{qid},s,restriction,KS,{county},,,wind,https://example.gov/{name},{name},{status}\n"


def test_new_intake_leads_and_rows_merged_meanwhile_are_all_kept():
    base = QUEUE_HEAD + lead("q_1", "old") + lead("", "by hand", "confirmed")
    ours = base + lead("q_2", "new lead")
    # Meanwhile main gained two rows without an id, triaged q_1, and the build
    # promoted the hand-added row, which gives it its id.
    theirs = (QUEUE_HEAD + lead("q_1", "old", "pending", "Ellis County") + lead("q_9", "by hand", "promoted")
              + lead("", "x", "confirmed") + lead("", "y", "confirmed"))
    merged, disputed, _ = rm.merge_rows(QUEUE, base, ours, theirs)
    assert sorted(merged.splitlines()) == sorted((theirs + lead("q_2", "new lead")).splitlines())
    assert merged.startswith(QUEUE_HEAD) and disputed == []


def test_every_merged_file_that_exists_has_the_key_columns_and_no_repeated_key():
    for path in rm.FILES:
        f = rm.ROOT / path
        if f.exists():
            text = f.read_text(encoding="utf-8")
            assert rm.merge_rows(path, text, text, text)[0].count("\n") == text.count("\n"), path


def test_the_intake_push_survives_a_merge_to_main_from_its_shallow_checkout(tmp_path, monkeypatch):
    """The live intake of 2026-12-29: main gained queue rows, through a merge
    of a branch older than the job's two-commit checkout, while it fetched."""
    def git(where, *a):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.org", *a], cwd=where,
                              check=True, capture_output=True, text=True).stdout

    def commit(where, msg, text, manifest):
        (where / "data/raw").mkdir(parents=True, exist_ok=True)
        (where / "data/review").mkdir(parents=True, exist_ok=True)
        (where / QUEUE).write_text(text, newline="")
        (where / "data/raw/manifest.csv").write_text(manifest, newline="")
        git(where, "add", "-A")
        git(where, "commit", "-q", "-m", msg)

    up, job = tmp_path / "up", tmp_path / "job"
    up.mkdir()
    git(up, "init", "-q", "-b", "main")
    git(up, "config", "receive.denyCurrentBranch", "ignore")
    q, m = QUEUE_HEAD + lead("q_1", "old"), "source_id,url\ns,1\n"
    commit(up, "first", q, m)
    git(up, "branch", "research")
    for i in (2, 3, 4):
        m += f"s,{i}\n"
        commit(up, f"later {i}", q, m)
    git(tmp_path, "clone", "-q", "--depth", "2", up.as_uri(), "job")
    git(job, "config", "user.name", "t")
    git(job, "config", "user.email", "t@example.org")
    git(up, "checkout", "-q", "research")
    commit(up, "reviewed row", q + lead("", "reviewed", "confirmed"), "source_id,url\ns,1\n")
    git(up, "checkout", "-q", "main")
    git(up, "merge", "-q", "--no-ff", "--no-edit", "research")
    commit(job, "intake", q + lead("q_2", "new lead"), m + "s,5\n")

    git(job, "fetch", "-q", "--no-tags", "origin", "main")
    monkeypatch.setattr(rm, "ROOT", job)
    assert rm.merge_ref("origin/main") == 0
    git(job, "push", "-q", "origin", "HEAD:main")
    assert git(up, "show", f"main:{QUEUE}") == q + lead("q_2", "new lead") + lead("", "reviewed", "confirmed")
    assert git(up, "show", "main:data/raw/manifest.csv") == m + "s,5\n"
