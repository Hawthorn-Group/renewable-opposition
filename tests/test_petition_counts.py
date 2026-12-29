"""Petition signature counts: only from sites that allow it, spaced, and never naming a person."""
import json
import urllib.error

import pytest

import opposition_intensity as oi
import petition_counts as pc

ROBOTS = "User-agent: SomeBot\nCrawl-Delay: 20\n\nUser-agent *\nDisallow: /signature/comment/\n"
LIST = ('Search results <a href="/petitions/stop-it.html" class="petitions-block-item">x</a>'
        '<a href="/petitions/bees.html" class="petitions-block-item">y</a>')


def page(title, signatures="1,136", target="Loudoun County, Virginia Board of Supervisors", body="The developer is from Minnesota."):
    return (f'<meta property="og:title" content="{title}"/><meta property="target" x="target" content="{target}"/>'
            f'<meta property="signatures" x="s" content="{signatures}"/><meta property="author" content="Pat Example"/>'
            f'<meta property="created" x="c" content="1444647362"/><div class="wordwrap"><p>{body}</p></div>'
            f'<div role="tabpanel" id="sign">')


class Resp:
    def __init__(self, text):
        self.text = text

    def read(self, _n=-1):
        return self.text.encode()

    def __enter__(self):
        return self

    def __exit__(self, *_a):
        return False


@pytest.fixture
def cfg():
    return pc.load_config()


@pytest.fixture
def site(cfg):
    return next(s for s in cfg["sites"] if s["site"] == "gopetition.com")


def web(asked, pages):
    def opener(req, timeout=0):
        url = req.full_url
        asked.append((url, req.get_header("User-agent")))
        if url.endswith("robots.txt"):
            return Resp(ROBOTS)
        if "/search/" in url:
            return Resp(LIST)
        got = pages[url.rsplit("/", 1)[1].removesuffix(".html")]
        if isinstance(got, int):
            raise urllib.error.HTTPError(url, got, "", {}, None)
        return Resp(got)
    return opener


PAGES = {"stop-it": page("Stop the solar farm &amp; its fence"), "bees": page("Save the bees")}


def read(site, rows=(), today="2026-12-29", pages=PAGES, asked=None, waits=None, readings=None, off_topic=(), limit=None):
    return pc.read_site(site, readings or {}, list(off_topic), list(rows), today, limit,
                        web(asked if asked is not None else [], pages), (waits if waits is not None else []).append)


def test_an_on_topic_petition_is_kept_and_placed(site):
    rows, _ = read(site)
    assert len(rows) == 1
    r = rows[0]
    assert (r["petition_id"], r["signatures"], r["opened"]) == ("stop-it", 1136, "2015-10-12")
    assert (r["technology"], r["position"], r["state"], r["county_fips"]) == ("solar", "oppose", "VA", "51107")
    assert set(r) == set(pc.FIELDS)


def test_a_state_named_only_in_the_body_places_nothing(site):
    rows, notes = read(site, pages={**PAGES, "stop-it": page("Stop the solar farm", target="Township officials")})
    assert rows[0]["state"] == "" and any("not settled" in n for n in notes)


def test_nobody_is_named(site):
    rows, notes = read(site)
    assert "Example" not in json.dumps([rows, notes])
    assert not {"author", "organizer", "signer", "comment"} & set(pc.FIELDS)


def test_robots_first_our_own_name_and_spaced_requests(site):
    asked, waits = [], []
    read(site, asked=asked, waits=waits)
    assert asked[0][0] == site["robots_url"]
    assert {agent for _, agent in asked} == {pc.AGENT}
    assert len(waits) == len(asked) - 1 and set(waits) == {site["min_interval_s"]} and site["min_interval_s"] >= 20


def test_a_robots_rule_missing_its_colon_still_binds():
    rules = pc.robots_rules(ROBOTS)
    assert not rules.can_fetch(pc.AGENT, "https://x.example/signature/comment/1")
    assert rules.can_fetch(pc.AGENT, "https://x.example/petitions/a.html")


def test_a_closed_site_is_never_requested(cfg):
    closed = [s for s in cfg["sites"] if s["decision"] != "read"]
    assert closed
    for s in closed:
        asked = []
        with pytest.raises(pc.Stopped):
            pc.Site(s, web(asked, {}))
        assert asked == []


def test_a_refusal_a_block_page_or_a_changed_page_stops_the_site(site):
    with pytest.raises(pc.Stopped):
        read(site, pages={**PAGES, "stop-it": 403})
    with pytest.raises(pc.Stopped):
        read(site, pages={**PAGES, "stop-it": "Just a moment..."})
    with pytest.raises(pc.Stopped):
        read(site, pages={**PAGES, "stop-it": "<html></html>"})
    with pytest.raises(pc.Stopped):
        pc.gopetition_list("<html></html>")


def test_a_petition_taken_down_is_noted_and_the_rest_are_read(site):
    rows, notes = read(site, pages={**PAGES, "bees": 404})
    assert len(rows) == 1 and any("no longer on the site" in n for n in notes)


def test_read_again_only_when_due_and_the_oldest_first(site):
    first, _ = read(site)
    assert read(site, first, "2027-01-04")[0] == []
    assert len(read(site, first, "2027-02-02")[0]) == 1
    asked = []
    read(site, first, "2027-02-02", asked=asked, limit=1)
    assert asked[-1][0].endswith("/bees.html")  # never read, so it goes first


def test_an_off_topic_petition_is_not_opened(site):
    asked = []
    assert read(site, off_topic=["stop-it", "bees"], asked=asked)[0] == []
    assert not any("/petitions/" in url for url, _ in asked)


@pytest.mark.parametrize("title,want", [
    ("Stop the Horse Heaven Hills Wind Farm Project", "oppose"),
    ("Citizens Against Solar Farms", "oppose"),
    ("Support the Solar Center", "support"),
    ("Repeal the wind farm ban", ""),
    ("Wind farm rules for our county", ""),
    ("Stop the solar ban in Ohio", ""),
    ("End the moratorium on wind", ""),
    ("Moratorium on battery storage in Vermont", "oppose"),
])
def test_position_is_said_only_when_the_title_is_plain(title, want):
    assert pc.position(title) == want


def test_an_agents_reading_wins_over_the_words(site):
    mine = {"stop-it": {"technology": "wind", "position": "support", "state": "OH", "county_fips": "39139"}}
    row = read(site, readings=mine)[0][0]
    assert (row["technology"], row["position"], row["state"], row["basis"]) == ("wind", "support", "OH", "read")


def test_only_opposing_placed_petitions_are_counted_once():
    base = {"site": "gopetition.com", "petition_id": "a", "title": "Stop the wind farm", "read_date": "2026-12-29",
            "signatures": "40", "technology": "wind", "position": "oppose", "state": "WA", "county_fips": "53005",
            "url": "https://x.example/a"}
    readings = [base, {**base, "read_date": "2027-01-29", "signatures": "55"},
                {**base, "petition_id": "b", "position": "support"}, {**base, "petition_id": "c", "position": ""},
                {**base, "petition_id": "d", "state": ""}, {**base, "petition_id": "e", "signatures": "0"}]
    rows = oi.build([], [], [], readings)
    assert [(r["record_id"], r["value"], r["record_date"]) for r in rows] == [("gopetition.com/a", 55, "2027-01-29")]
    assert set(rows[0]) == set(oi.FIELDS)


def test_config_is_dated_and_complete(cfg):
    for s in cfg["sites"]:
        assert s["decision"] in ("read", "closed") and s["checked_on"] and s["basis"]
        if s["decision"] == "read":
            assert s["reader"] in pc.READERS
    for pid, r in cfg["readings"].items():
        assert set(r) == {"technology", "position", "state", "county_fips"}, pid
        assert r["position"] in ("oppose", "support", "neither")
        assert set(r["technology"].split(";")) <= {"solar", "wind", "battery_storage"}
        assert not r["county_fips"] or len(r["county_fips"]) == 5
    assert not set(cfg["readings"]) & set(cfg["off_topic"])
