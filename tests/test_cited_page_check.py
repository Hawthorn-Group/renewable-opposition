"""scripts/cited_page_check.py: a reading against the page it cites. Offline."""
import io
import json
import zipfile

import cited_page_check as c
import pytest

FILLER = "The board reviewed the minutes of the previous meeting and approved the consent agenda. " * 40
PAGE = ("Delta County Board of Commissioners. On April 2, 2026 the Board voted 3-0 to adopt a mora-\ntorium on "
        "commercial solar energy facilities for a period of twelve months. " + FILLER)
QUOTE = "voted 3-0 to adopt a moratorium on commercial solar energy facilities"


def draft(**over):
    return {"packet": "draft", "queue": "status", "key": "x", "access": "opened", "source_url": "https://a.example/1",
            "quote": QUOTE, "evidence_date": "2026-04-02", **over}


def judged(p, text=PAGE, why=""):
    return c.run(c.packet_readings(p, "p.json"), lambda url: (text, why))[0]


def test_a_quote_on_the_page_is_ok_across_a_line_break():
    assert judged(draft())["result"] == "ok"


def test_a_quote_with_words_left_out_is_read_in_parts():
    q = "Delta County Board of Commissioners ... commercial solar energy facilities for a period [of] twelve months"
    assert judged(draft(quote=q))["result"] == "ok"


def test_a_quote_not_on_the_page_is_missing():
    r = judged(draft(quote="the Board banned every wind turbine in the county forever"))
    assert r["result"] == "missing" and "banned every wind turbine" in r["says"][0]


def test_a_quote_broken_by_a_page_footer_is_only_a_look():
    text = PAGE.replace("energy facilities for", "energy facilities Page 4 of 9 for")
    q = "On April 2, 2026 the Board voted 3-0 to adopt a moratorium on commercial solar energy facilities for a period"
    assert judged(draft(quote=q), text)["result"] == "look"


def test_a_page_that_cannot_be_read_says_nothing_against_the_reading():
    r = judged(draft(), "", "HTTP 403")
    assert r["result"] == "unread" and r["says"] == ["HTTP 403"]
    assert judged(draft(), "Delta County. " * 30)["result"] == "unread"


def test_a_scanned_page_among_others_is_a_look():
    assert judged(draft(quote="shall cease on the first day of June"), PAGE + "\f \f" + FILLER + "\f")["result"] == "look"


def test_the_date_and_the_place_are_questions():
    r = judged(draft(evidence_date="2026-05-02"))
    assert r["result"] == "look" and r["says"] == ["the page does not show the date 2026-05-02"]
    rows = [{"instrument_id": "x", "access": "opened", "primary_source_url": "https://a.example/1",
             "jurisdiction": "Ogle County", "note": f'Minutes: "{QUOTE}"'}]
    r = c.run(c.row_readings("restriction_sources.csv", rows), lambda url: (PAGE, ""))[0]
    assert r["result"] == "look" and r["says"] == ["the page does not name Ogle"]


@pytest.mark.parametrize("value,text,shown", [
    ("2026-04-02", "April 2, 2026", True), ("2026-04-02", "04/02/2026", True), ("2026-04-02", "2nd day of April", True),
    ("2026-04-02", "April 21, 2026", False), ("2026-09-08", "Sept. 8", True), ("2026-04", "April 14, 2026", True),
    ("2026-04", "April 2025", False), ("2026", "in 2026", True), ("", "", True)])
def test_date_forms(value, text, shown):
    assert c.date_on_page(value, text) is shown


def test_only_readings_that_opened_a_page_are_checked():
    assert c.packet_readings(draft(access="snippet"), "p") == []
    assert c.packet_readings(draft(quote=""), "p") == []
    assert c.packet_readings(draft(archived_url="https://b.example/copy", access="archived"), "p")[0]["url"] == \
        "https://b.example/copy"


def test_county_drafts_and_case_packets_give_one_reading_each():
    county = {"queue": "county", "county": "Delta County", "restrictions": [
        {"access": "opened", "source_url": "https://a.example/1", "evidence_text": QUOTE, "adopted_date": "2026-04-02"}]}
    assert judged(county)["result"] == "ok"
    case = {"queue": "case", "cases": [{"access": "opened", "case_source_url": "https://a.example/2", "quote": QUOTE}]}
    assert c.packet_readings(case, "p")[0]["url"] == "https://a.example/2"


def test_a_row_is_checked_on_the_text_its_note_quotes():
    note = f'Said "{QUOTE}" and then "twelve months" of it.'
    row = {"instrument_id": "x", "access": "opened", "evidence_url": "https://a.example/1", "note": note}
    assert c.row_readings("status_resolutions.csv", [row])[0]["quotes"] == [QUOTE]
    assert c.row_readings("status_resolutions.csv", [dict(row, note="no quote")]) == []


class Reply:
    def __init__(self, body, kind, code=200):
        self.body, self.status_code, self.headers, self.encoding = body, code, {"Content-Type": kind}, "utf-8"

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False

    def iter_content(self, n):
        yield self.body


def read(body, kind, code=200):
    return c.read_page("https://a.example/1", get=lambda url, **k: Reply(body, kind, code))


def test_reading_pages():
    text, why = read(f"<html><script>var x</script><p>{PAGE}</p></html>".encode(), "text/html; charset=utf-8")
    assert not why and "Delta County" in text and "var x" not in text
    assert read(b"", "text/html", 403) == ("", "HTTP 403")
    assert read(b"<html>" + b"Just a moment... verifying your browser for this site " * 8, "text/html")[1] == \
        "a bot check or a refusal page"
    assert "not a page of text" in read(b"\x00" * 900, "image/png")[1]
    assert c.read_page("ftp://a.example/1")[1] == "no web address"


def test_a_word_file_is_read_and_a_spreadsheet_is_not():
    def packed(name, body):
        buf = io.BytesIO()
        with zipfile.ZipFile(buf, "w") as z:
            z.writestr(name, body)
        return buf.getvalue()
    text, why = read(packed("word/document.xml", f"<w:p><w:t>{FILLER} Smith &amp; Co</w:t></w:p>"), "application/x")
    assert not why and "Smith & Co" in text
    assert "spreadsheet" in read(packed("xl/workbook.xml", "<x/>"), "application/x")[1]


def test_a_missing_quote_fails_packets(tmp_path, capsys):
    p = tmp_path / "x.draft.json"
    p.write_text(json.dumps(draft()), encoding="utf-8")
    assert c.main(["packets", str(p)], lambda url: (PAGE, "")) == 0
    assert c.main(["packets", str(p)], lambda url: (FILLER, "")) == 1
    assert "not on the page" in capsys.readouterr().out
