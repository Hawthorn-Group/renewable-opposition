"""Plug-in inputs for the Renewable Headwind Model (config/headwind_inputs.json)."""
import importlib
import json
import sys

import pytest
import requests

import headwind_history as hh
import headwind_inputs as hi
from common import ROOT


def test_inputs_selftest():
    assert hi._selftest() == 0


def test_config_is_usable():
    assert hi.problems(hi.config()) == []


def test_every_registered_input_is_configured_and_amended():
    reg = json.loads((ROOT / "config" / "headwind_model_registration.json").read_text(encoding="utf-8"))
    configured = {hi.name_of(e): e for e in hi.config()["inputs"]}
    for name in hi.registered(reg):
        assert name in configured, f"{name} is registered but not in config/headwind_inputs.json"
        eid = configured[name]["id"]
        assert any(eid in a["change"] for a in reg["amendments"]), f"{name} has no amendment naming it"
    # Plug-ins come after the core variables, in config order.
    assert hh.COUNTY_VARS[len(hh.COUNTY_VARS) - len(hi.names(reg=reg)):] == hi.names(reg=reg)


def test_wanted_ids_are_unique():
    ids = [w["id"] for w in hi.config()["wanted"]]
    assert len(ids) == len(set(ids)) and ids


def test_fetcher_selftests():
    import fetch_headwind_bea_income
    import fetch_headwind_cbp
    import fetch_headwind_fhfa_hpi
    import fetch_headwind_saipe
    import fetch_headwind_nass_census
    import build_headwind_local_govts
    import build_headwind_opposition
    import build_headwind_screened
    import build_headwind_lsage
    import build_headwind_stokes
    import localview_mentions
    import eia860_history
    for mod in (fetch_headwind_bea_income, fetch_headwind_fhfa_hpi, fetch_headwind_saipe, fetch_headwind_cbp,
                fetch_headwind_nass_census, build_headwind_local_govts, build_headwind_opposition,
                build_headwind_screened, build_headwind_lsage, build_headwind_stokes, localview_mentions, eia860_history):
        assert mod._selftest() == 0


def test_every_configured_input_names_its_fetcher():
    for e in hi.config()["inputs"]:
        assert (ROOT / e["fetcher"]).is_file(), f"{e['id']}: fetcher {e['fetcher']} not found"


def test_opposition_inputs_read_only_earlier_years():
    """The county opposition inputs are cumulative counts by year, read with a
    one-year lag, so a county-year never reads a record from its own year."""
    entries = [e for e in hi.config()["inputs"] if e["file"] == "county_opposition.csv"]
    assert {e["value_column"] for e in entries} == {"conflicts", "strong_tactics", "groups_same_county",
                                                    "groups_next_door"}
    assert all(int(e["lag_years"]) >= 1 and e["year_column"] == "year" for e in entries)
    inp = hi.Input(entries[0], [{"county_fips": "19113", "year": "1990", "conflicts": "0"},
                                {"county_fips": "19113", "year": "2021", "conflicts": "3"}])
    assert inp.value("19113", "IA", 2021) == 0.0 and inp.value("19113", "IA", 2022) > 1.0


# ── A source that refuses, and a source closed to automated readers ─────────

def _refuse(status):
    def get(url, **_):
        r = requests.Response()
        r.url, r.status_code = url, status
        return r
    return get


@pytest.mark.parametrize("name", ["fetch_headwind_fhfa_hpi", "fetch_headwind_saipe", "fetch_headwind_cbp"])
def test_a_refused_download_keeps_the_last_good_copy_and_a_missing_page_stops(name, tmp_path, monkeypatch, capsys):
    mod = importlib.import_module(name)
    out = tmp_path / "copy.csv"
    monkeypatch.setattr(mod, "OUT_PATH", out)
    monkeypatch.setattr(sys, "argv", [name])
    monkeypatch.setattr(requests, "get", _refuse(403))
    assert mod.main() == 1, "no copy to keep"
    out.write_text("good\n")
    assert mod.main() == 0
    assert "::warning::" + name in capsys.readouterr().out
    monkeypatch.setattr(requests, "get", _refuse(404))
    assert mod.main() == 1
    assert out.read_text() == "good\n"


@pytest.mark.parametrize("name", ["fetch_headwind_bea_income", "fetch_headwind_nass_census"])
def test_a_source_closed_to_automated_readers_is_never_requested(name, monkeypatch, capsys):
    mod = importlib.import_module(name)
    monkeypatch.setattr(sys, "argv", [name])
    monkeypatch.setattr(requests.Session, "request", lambda *a, **k: pytest.fail("a request was made"))
    before = mod.OUT_PATH.read_bytes()
    assert mod.main() == 0
    assert "robots.txt" in capsys.readouterr().out and mod.OUT_PATH.read_bytes() == before
