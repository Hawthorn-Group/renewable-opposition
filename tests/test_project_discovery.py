"""Project discovery: open datasets into contested-project candidates, and the
two-reader rule that writes a queue row. Fixtures only; no network."""
import project_discovery as pd


def packet(agent, **over):
    p = {k: "" for k in pd.PACKET_KEYS} | {
        "packet": "draft", "queue": "discovery", "key": "pd_x", "agent": f"{agent} (Claude Code, 2026-12-16)",
        "date": "2026-12-16", "result": "read", "verdict": "contested_new", "project_name": "Prairie Wind",
        "state": "KS", "county_fips": "20097", "technology": "wind", "status": "approved_after_opposition",
        "opposition_type": "local_residents,litigation", "description": "Neighbors sued the county in 2015.",
        "source_url": "https://example.gov/minutes.pdf", "access": "opened", "source_kind": "minutes",
        "quote": "The board heard objections.", "note": "Read the minutes.", "attempts": []}
    p.update(over)
    return p


def test_selftest():
    assert pd.selftest() == 0


def test_check_refuses_a_tracker_and_a_missing_reading():
    assert pd.check(packet("agent:project-reader-1")) == []
    assert any("tracker" in e for e in pd.check(packet("agent:project-reader-1", source_kind="tracker")))
    assert any("attempt" in e for e in pd.check(packet("agent:project-reader-1", result="not_read")))
    assert any("agent" in e for e in pd.check(packet("agent:someone-1")))


def test_reconcile_needs_two_agents_and_the_same_outcome(monkeypatch):
    monkeypatch.setattr(pd, "sorted_all", lambda: [{"candidate_id": "pd_x", "source": "s", "name": "prairie"}])
    monkeypatch.setattr(pd, "read_csv", lambda path: [])
    d = packet("agent:project-reader-1")
    out, differ = pd.reconcile(d, packet("agent:blind-reviewer-2", packet="review", status="operational"), "2026-12-16")
    assert differ == [] and out["queue_row"]["status"] == "operational"
    assert out["queue_row"]["review_status"] == "confirmed" and "Reviewed 2026-12-16 by agent:blind-reviewer-2" in out["queue_row"]["reviewer_notes"]
    out, differ = pd.reconcile(d, packet("agent:blind-reviewer-2", packet="review", status="cancelled"), "2026-12-16")
    assert out is None and "different outcomes" in differ[0]
    out, differ = pd.reconcile(d, packet("agent:project-reader-1", packet="review"), "2026-12-16")
    assert out is None and "same agent" in differ[0]
    out, differ = pd.reconcile(d, packet("agent:blind-reviewer-2", packet="review", verdict="not_contested"), "2026-12-16")
    assert out is None and differ[0].startswith("verdict")


def test_county_name_places_the_row_in_the_county_the_readers_gave():
    import build_seed_outputs as bso
    import classify
    lookup = bso.load_fips_lookup()
    for state, fips in (("MD", "24510"), ("MD", "24005"), ("MO", "29510"), ("VA", "51760"), ("VA", "51159"),
                        ("VA", "51036"), ("LA", "22033"), ("KS", "20097")):
        row = {"state": state, "county": pd.county_name(state, fips)}
        assert classify.county_fips("contested_projects", row, lookup, bso.STATE_NAMES)[0] == fips
    assert pd.county_name("CT", "09110") == "Capitol Planning Region"
