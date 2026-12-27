"""A source that refuses every request is named, and one bad run is not enough."""
import fetch
import silent_sources as ss


def rows(sid, day, *errors):
    return [{"source_id": sid, "fetch_date": f"{day}T07:23:0{i}+00:00", "error": e} for i, e in enumerate(errors)]


NO = "403 Client Error: Forbidden for url: https://webapi.example.com/v1/x/matters?a=b"


def test_a_source_refused_twice_in_a_row_is_silent():
    m = rows("a", "2026-12-01", "", NO) + rows("a", "2026-12-08", NO, NO) + rows("a", "2026-12-15", NO, NO)
    assert ss.silent(m, ["a"]) == [{"source_id": "a", "runs": 2, "requests": 4, "since": "2026-12-08",
                                    "last_answer": "2026-12-01", "error": "403 Client Error: Forbidden"}]


def test_one_bad_run_or_one_answer_is_not_silence():
    assert ss.silent(rows("a", "2026-12-01", "") + rows("a", "2026-12-08", NO), ["a"]) == []
    assert ss.silent(rows("a", "2026-12-01", NO, NO) + rows("a", "2026-12-08", NO, ""), ["a"]) == []
    assert ss.silent([], ["a"]) == []


def test_a_source_that_never_answered_and_one_no_longer_read():
    m = rows("a", "2026-12-01", NO) + rows("a", "2026-12-08", NO) + rows("old", "2026-12-01", NO) + rows("old", "2026-12-08", NO)
    found = ss.silent(m, ["a"])
    assert [s["source_id"] for s in found] == ["a"] and found[0]["last_answer"] == ""
    assert "| a | 2026-12-01 | 2 | 2 | never | 403 Client Error: Forbidden |" in ss.report(found)


def test_the_manifest_of_2026_12_22_names_legistar_alone():
    ids = [s["source_id"] for s in fetch.active_sources(fetch.load_sources(fetch.CONFIG_PATH), intake=True)]
    m = [r for r in fetch.load_manifest(fetch.MANIFEST_PATH) if r["fetch_date"] < "2026-12-23"]
    found = ss.silent(m, ids)
    assert [(s["source_id"], s["since"], s["requests"]) for s in found] == [
        ("legistar_renewable_matters", "2026-12-08", 33)]


def test_the_command_writes_the_report_and_the_outputs(tmp_path, monkeypatch):
    monkeypatch.setattr("sys.argv", ["x", "--report", str(tmp_path / "r.md"), "--github-output", str(tmp_path / "o")])
    monkeypatch.setattr(fetch, "load_manifest", lambda p: [])
    assert ss.main() == 0
    assert (tmp_path / "o").read_text() == "status=ok\ncount=0\n"
    assert (tmp_path / "r.md").read_text().startswith("Every live intake source answered")
