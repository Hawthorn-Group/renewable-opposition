"""GDELT's Article List: which files a run reads, what it stores, when it
refuses, and which headlines become leads. No network."""
import gzip
import json
from datetime import datetime, timezone

import pytest
import requests

import common
import fetch
import gdelt_article_list as gal
from extractors import gdelt_article_list as ex

SID = "gdelt_article_list"
NOW = datetime(2026, 12, 22, 7, 30, tzinfo=timezone.utc)
SOURCE = next(s for s in fetch.load_sources(fetch.CONFIG_PATH) if s["source_id"] == SID)


def article(title, domain="news.example.com", desc="", lang="en", url=None):
    return {"date": "2026-12-16T10:00:00.000Z", "url": url or f"https://{domain}/{abs(hash(title))}",
            "domain": domain, "title": title, "desc": desc, "lang": lang}


def blob(*articles, junk=b""):
    return gzip.compress(b"\n".join(json.dumps(a).encode() for a in articles) + b"\n" + junk)


def row(start, end, error=""):
    return {"source_id": SID, "url": f"https://x/{{stamp}}#{start}-{end}", "error": error}


def reader(answer):
    """A read_all that answers every job with answer(url)."""
    return lambda _fn, jobs: [answer(url) for url, _t, _l in jobs]


# ── the window ───────────────────────────────────────────────────────────────

def test_the_first_window_is_fifteen_days_and_later_ones_start_where_the_last_ended():
    start, end = gal.window([], SID, NOW)
    assert end == datetime(2026, 12, 22, 6, 0, tzinfo=timezone.utc) and (end - start).days == gal.MAX_DAYS
    manifest = [row("202612080600", "202612150600"), row("202612150000", "202612220600", error="refused: x")]
    start, _ = gal.window(manifest, SID, NOW)
    assert start == datetime(2026, 12, 15, 0, 0, tzinfo=timezone.utc)     # 6 h of overlap; the error moved nothing
    start, _ = gal.window([row("202609010000", "202609080000")], SID, NOW)
    assert (end - start).days == gal.MAX_DAYS                             # an outage never asks for months


def test_file_names_cover_the_window_and_nothing_else():
    names = gal.stamps(datetime(2026, 12, 15, 0, 17, tzinfo=timezone.utc), datetime(2026, 12, 15, 2, 2, tzinfo=timezone.utc))
    assert names[:2] == ["202612150017", "202612150018"] and names[-1] == "202612150201"
    assert len(names) == 8 + 12 + 1


# ── one file ─────────────────────────────────────────────────────────────────

def test_a_file_keeps_only_the_language_and_words_the_source_asks_for():
    data = blob(article("County denies solar farm"), article("El condado niega parque solar", lang="es"),
                article("Council passes budget"), article("Windsor mayor resigns"),
                article("Battery storage plan withdrawn"), junk=b'{"lang": "en", broken')
    read, kept = gal.kept_articles(data, SOURCE["keep_title"], SOURCE["keep_lang"])
    assert read == 5
    assert [a["title"] for a in kept] == ["County denies solar farm", "Battery storage plan withdrawn"]
    assert set(kept[0]) == set(gal.FIELDS)


class Resp:
    def __init__(self, status, content=b""):
        self.status_code, self.content = status, content

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(str(self.status_code))


@pytest.mark.parametrize("answers, state", [
    ([Resp(404)], "missing"),
    ([Resp(503), Resp(200, blob(article("Solar farm denied")))], "ok"),
    ([Resp(503)] * gal.TRIES, "failed"),
    ([Resp(200, b"<html>not a gzip file")] * gal.TRIES, "failed"),
    ([Resp(200, blob(article("x"))[:-12])] * gal.TRIES, "failed"),
])
def test_a_missing_file_is_not_a_failed_one(monkeypatch, answers, state):
    left = list(answers)
    monkeypatch.setattr(gal.SESSION, "get", lambda url, timeout: left.pop(0))
    monkeypatch.setattr(gal.time, "sleep", lambda s: None)
    assert gal.read_file(("https://x", SOURCE["keep_title"], "en"))[0] == state
    assert not left


# ── one run ──────────────────────────────────────────────────────────────────

def test_a_run_stores_one_copy_and_names_its_window(monkeypatch, tmp_path):
    monkeypatch.setattr(fetch, "REPO_ROOT", tmp_path)
    monkeypatch.setattr(fetch, "RAW_DIR", tmp_path / "data" / "raw")
    same = article("County denies solar farm", url="https://a.example.com/1")
    monkeypatch.setitem(fetch.SERIES_METHODS, SID, lambda s, m, deadline, clock: gal.fetch_window(
        s, m, deadline, clock, now=NOW, read_all=reader(lambda url: ("ok", 10, [same]))))
    manifest = [row("202612150000", "202612220000")]
    rec, = fetch.process_source(SOURCE, manifest)
    assert rec["error"] == "" and rec["url"].endswith("#202612211800-202612220600")
    copy = json.loads(common.read_raw(tmp_path / rec["local_path"]))
    assert copy["articles"] == [same]                                     # one story, however many files name it
    assert copy["window"]["files"] == 12 * 12 and copy["window"]["failed"] == 0
    assert gal.last_end(manifest, SID) == datetime(2026, 12, 22, 6, 0, tzinfo=timezone.utc)


@pytest.mark.parametrize("answer, error", [
    (lambda url: ("missing", 0, []), "file names exist"),
    (lambda url: ("failed", 0, []) if "15" in url[-18:-14] else ("ok", 0, []), "no article"),
    (lambda url: ("failed", 0, []), "could not be read"),
])
def test_a_run_that_read_nothing_is_an_error_and_moves_nothing(answer, error):
    url, data, why = gal.fetch_window(SOURCE, [row("202612150000", "202612220000")], now=NOW,
                                      read_all=reader(answer))
    assert data is None and error in why


def test_a_run_out_of_time_ends_its_window_where_it_stopped():
    ticks = iter([0, 100, 100])
    url, data, why = gal.fetch_window(SOURCE, [], deadline=50, clock=lambda: next(ticks), now=NOW,
                                      read_all=reader(lambda u: ("ok", 1, [])))
    assert not why and json.loads(data)["window"]["files"] == gal.BATCH
    assert url.endswith("#202612070600-202612071801")
    assert gal.fetch_window(SOURCE, [], deadline=0, clock=lambda: 1, now=NOW)[1:] == (
        None, "skipped: run time budget reached")


# ── leads ────────────────────────────────────────────────────────────────────

def leads(tmp_path, *articles):
    path = tmp_path / "copy.json"
    path.write_text(json.dumps({"window": {}, "articles": list(articles)}), encoding="utf-8")
    return ex.extract(path, {})


@pytest.mark.parametrize("domain, desc, kept", [
    ("wnem.com", "", True),
    ("www.vnews.com", "", True),
    ("example.co.uk", "", False),
    ("example.ie", "", False),
    ("patch.us", "", True),
    ("dailymail.com", "", False),
    ("example.com", "The Quebec utility answered.", False),
    ("example.com", "A Canadian developer's plan in Michigan.", True),
])
def test_articles_from_abroad_are_dropped(tmp_path, domain, desc, kept):
    got = leads(tmp_path, article("Residents oppose solar farm", domain=domain, desc=desc))
    assert bool(got) is kept


def test_the_description_gives_the_state_a_headline_leaves_out(tmp_path):
    lead, = leads(tmp_path, article("Hillsboro residents raise safety concerns over proposed battery storage facility",
                                    desc="A plan for Hillsboro, Ohio, drew a crowd."))
    assert (lead["state"], lead["county"]) == ("OH", "Highland County")
    assert "place medium" in lead["reviewer_notes"] and "from GDELT's description" in lead["reviewer_notes"]
    assert lead["reviewer_notes"].startswith("GDELT Article List; seen 2026-12-16 (crawl date)")
    assert "Ohio" not in lead["evidence_text"] and lead["access"] == "snippet"


@pytest.mark.parametrize("title, desc, state", [
    ("Williams County extends solar moratorium", "", ""),                                # two states have one
    ("Williams County extends solar moratorium", "The county in North Dakota acted.", "ND"),
    ("Williams County extends solar moratorium", "Unlike Ohio, North Dakota has no rule.", ""),   # two states named
    ("Rock Island County Board rejects battery storage facility", "Across the river from Iowa.", "IL"),
])
def test_the_headline_wins_and_two_states_settle_nothing(tmp_path, title, desc, state):
    lead, = leads(tmp_path, article(title, desc=desc))
    assert lead["state"] == state


def test_odd_payloads_give_no_leads(tmp_path):
    path = tmp_path / "x.json"
    for payload in ([], {}, {"articles": 3}, {"articles": [None, {"title": 4, "lang": "en"}]}):
        path.write_text(json.dumps(payload), encoding="utf-8")
        assert ex.extract(path, {}) == []
