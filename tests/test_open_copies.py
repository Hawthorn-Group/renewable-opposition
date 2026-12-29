"""Open copies of blocked sources (scripts/open_copies.py), offline: a small
archive built here stands in for Common Crawl's."""
import gzip
import json
import zlib

import open_copies as oc
import pytest

TODAY = "2026-12-29"
CFG = {"blocks_per_target": 8, "lead_terms": r"solar|zoning[ _-]*ordinance", "lead_skip": r"/tag/",
       "hosts": [{"host": "county.gov", "kind": "government"}, {"host": "codes.com", "kind": "vendor"}]}
CITED = "https://www.county.gov/sites/%7BAB-1%7D/Wind_Rules(1).pdf"


def line(key, url, offset, **extra):
    item = {"url": url, "status": "200", "mime": "application/pdf", "length": "50", "offset": str(offset),
            "filename": "crawl-data/CC-MAIN-2026-30/a.warc.gz", **extra}
    return f"{key} 20260719053429 {json.dumps(item)}"


class Archive:
    """cluster.idx with one line per block, and the blocks themselves."""

    def __init__(self, *groups):
        self.blob, rows = b"", []
        for g in groups:
            packed = gzip.compress("\n".join(g).encode())
            rows.append(f"{g[0].split()[0]} 20260719\tcdx-00000.gz\t{len(self.blob)}\t{len(packed)}\t1")
            self.blob += packed
        self.index, self.asked = "\n".join(rows).encode(), []

    def __call__(self, url, start=None, length=None):
        self.asked.append(url)
        return self.index if url.endswith("cluster.idx") else self.blob[start:start + length]


def test_sort_key_stops_before_characters_the_archive_may_write_another_way():
    assert oc.sort_key(CITED) == "gov,county)/sites/"
    assert oc.plain(CITED) == oc.plain("http://county.gov/sites/{AB-1}/wind_rules(1).PDF")


def test_blocks_include_the_one_that_starts_before_the_key():
    idx = ["com,a)/ 1\tf\t0\t10\t1", "gov,county)/m 1\tf\t10\t10\t2", "org,z)/ 1\tf\t20\t10\t3"]
    found = oc.blocks(idx, ["gov,county)/", "zz,last)/"], cap=8)
    assert found["gov,county)/"] == [("f", 0, 10), ("f", 10, 10)]
    assert found["zz,last)/"] == [("f", 20, 10)]


def test_search_keeps_the_cited_page_and_leads_and_never_asks_a_blocked_site():
    archive = Archive(
        ["com,a)/ 20260719 {}"],
        [line("gov,county)/a/solar.pdf", "https://county.gov/a/solar.pdf", 1),
         line("gov,county)/budget.pdf", "https://county.gov/budget.pdf", 2),
         line("gov,county)/sites/%7bab-1%7d/wind_rules(1).pdf", CITED, 3, truncated="length"),
         line("gov,county)/tag/solar", "https://county.gov/tag/solar", 4),
         line("gov,county)/z/solar.pdf", "https://county.gov/z/solar.pdf", 5, status="404")])
    todo = oc.targets(CFG, {CITED: {"queue:q_1"}})
    rows = oc.search_crawl("CC-MAIN-2026-30", todo, CFG, get=archive, pause=0)
    assert {(r["kind"], r["found_url"]) for r in rows} == {("address", CITED), ("lead", "https://county.gov/a/solar.pdf")}
    assert all(u.startswith(oc.BASE) for u in archive.asked)


def test_cited_counts_published_rules_and_held_rows_on_listed_hosts_only():
    published = [{"instrument_id": "a", "primary_source_url": CITED, "status_evidence_url": "https://codes.com/1"},
                 {"instrument_id": "b", "primary_source_url": "https://open.gov/x", "source_url": CITED},
                 {"instrument_id": "c", "source_url": "https://lib.codes.com/2"}]
    queue = [{"queue_id": "q1", "entity_type": "restriction", "review_status": s, "source_url": "https://codes.com/3"}
             for s in ("awaiting_review", "rejected")]
    assert oc.cited(CFG, published, queue) == {CITED: {"a"}, "https://codes.com/1": {"a"},
                                               "https://lib.codes.com/2": {"c"}, "https://codes.com/3": {"queue:q1"}}


def test_merge_prefers_a_whole_copy_then_the_newest_and_keeps_the_first_date():
    def row(day, cut="", kind="address"):
        return {"found_url": CITED, "kind": kind, "record_url": CITED if kind == "address" else "",
                "captured_on": day, "truncated": cut, "copy_url": day}
    old = [{**row("2025-01-01"), "first_seen": "2026-01-01"}]
    got = oc.merge(old, [row("2026-05-05", "length"), row("2026-02-02", kind="lead")], {CITED: {"a", "b"}}, TODAY)
    assert len(got) == 1
    assert (got[0]["copy_url"], got[0]["first_seen"]) == ("2026-02-02", "2026-01-01")
    assert (got[0]["kind"], got[0]["instrument_ids"]) == ("address", "a;b")


def test_a_refusal_stops_the_run_and_keeps_what_was_done(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(oc, "OUT", tmp_path / "o.csv")
    monkeypatch.setattr(oc, "MANIFEST", tmp_path / "m.json")
    monkeypatch.setattr(oc, "_state", lambda: (CFG, {CITED: {"a"}}))
    monkeypatch.setattr(oc, "crawl_names", lambda: ["C3", "C2", "C1"])
    asked = []

    def crawl(name, todo, cfg):
        asked.append(name)
        if name == "C2":
            raise oc.Refused("HTTP 403")
        return []
    monkeypatch.setattr(oc, "search_crawl", crawl)
    assert oc.search(3, 60) == 0
    assert asked == ["C3", "C2"]
    assert list(json.loads((tmp_path / "m.json").read_text())["searched"]) == ["C3"]
    assert "refused" in capsys.readouterr().out
    asked.clear()
    oc.search(1, 60)
    assert asked == [], "a crawl already searched for every target is not read again"


def test_fetch_returns_the_document_and_takes_only_archive_addresses():
    record = gzip.compress(b"WARC/1.0\r\nWARC-Target-URI: https://county.gov/a.pdf\r\n\r\nHTTP/1.1 200 OK\r\n"
                           b"Content-Length: 4\r\n\r\n%PDF\r\n\r\n")
    copy = oc.BASE + f"crawl-data/CC-MAIN-2026-30/a.warc.gz#offset=7&length={len(record)}"
    assert oc.fetch(copy, get=lambda url, start, length: record) == ("https://county.gov/a.pdf", b"%PDF")
    for bad in ("https://county.gov/a.pdf", oc.BASE + "crawl-data/../x.warc.gz#offset=1&length=2"):
        with pytest.raises(ValueError):
            oc.fetch(bad, get=lambda *a: record)


def test_a_cut_pdf_keeps_its_whole_pages():
    packed = zlib.compress(b"7 0 <</Type/Font>>")
    cut = (b"%PDF-1.7\n1 0 obj\n<</Type/Page/Parent 9 0 R/Contents 2 0 R>>\nendobj\n"
           b"2 0 obj\n<</Length 5>>stream\nhello\nendstream\nendobj\n"
           b"3 0 obj\n<</Type/Page/Parent 9 0 R/Contents 4 0 R>>\nendobj\n"
           b"5 0 obj\n<</Type/ObjStm/N 1/First 4>>stream\n" + packed + b"\nendstream\nendobj\n"
           b"4 0 obj\n<</Length 9>>stream\nlost")
    pdf, pages = oc.repair_pdf(cut)
    assert pages == 1, "the page whose text was cut off is left out"
    assert b"/Kids[1 0 R]" in pdf and b"7 0 obj\n<</Type/Font>>" in pdf and b"ObjStm" not in pdf
    assert pdf[int(pdf.split(b"startxref\n")[1].split()[0]):].startswith(b"xref")


def test_config_lists_each_host_once_with_a_rebuild_decision():
    cfg = oc.load_config()
    hosts = [h["host"] for h in cfg["hosts"]]
    assert len(hosts) == len(set(hosts))
    for h in cfg["hosts"]:
        assert h["kind"] in ("vendor", "government") and h["bars"] in ("all", "named") and h["checked_on"]
        rebuild = h["rebuild"]
        assert rebuild["decision"] in ("built", "planned", "no") and rebuild["how"]
        assert (rebuild["decision"] == "built") == bool(rebuild.get("with"))
        assert all((oc.ROOT / f).exists() for f in rebuild.get("with", []))


def test_a_copy_inside_a_very_large_file_is_never_published_as_a_link():
    from resolutions import linkable
    assert linkable(oc.BASE + "crawl-data/a.warc.gz#offset=1&length=2") == ""
    assert linkable("https://web.archive.org/web/2024/https://a.gov/x") == "https://web.archive.org/web/2024/https://a.gov/x"


def test_the_page_check_reads_one_document_not_the_whole_file(monkeypatch):
    import cited_page_check as cpc
    monkeypatch.setattr(oc, "document", lambda url: ("https://county.gov/a.pdf", b"%PDF", None))
    monkeypatch.setattr(cpc, "pdf_text", lambda body: "Setback of 750 feet from any residence. " * 40)

    def never(*a, **k):
        raise AssertionError("the archive file was requested whole")
    text, why = cpc.read_page(oc.BASE + "crawl-data/a.warc.gz#offset=1&length=2", get=never)
    assert "750 feet" in text and why == ""
