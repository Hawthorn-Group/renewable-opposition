"""The project universe: fixtures only."""
import project_universe as pu


def test_selftest():
    assert pu.selftest() == 0


def test_a_canceled_plant_is_the_withdrawn_request_not_a_second_row():
    req = [{"queue_project_id": "spp:1", "project_name": "", "state": "KS", "county_fips": "20001",
            "technology": "wind", "capacity_mw": "200", "request_date": "2017-01-01", "status": "withdrawn",
            "withdrawn_date": "2019-01-01", "operational_date": ""}]
    plants = [{"plant_id": "5", "source": "eia860m", "name": "W", "state": "KS", "county_fips": "20001",
               "technology": "wind", "capacity_mw": "199", "status": "canceled_or_postponed", "year": ""},
              {"plant_id": "6", "source": "uswtdb", "name": "W", "state": "KS", "county_fips": "20001",
               "technology": "wind", "capacity_mw": "199", "status": "operating", "year": "2019"}]
    rows = pu.build(req, plants, [], [], [], [])
    assert [r["universe_id"] for r in rows] == ["q:spp:1"]


def _plant(pid, tech, mw, status):
    return {"plant_id": pid, "source": "eia860m", "name": "K", "state": "WI", "county_fips": "55025",
            "technology": tech, "capacity_mw": mw, "status": status, "year": ""}


def _request(qid, tech, mw, status):
    return {"queue_project_id": qid, "project_name": "", "state": "WI", "county_fips": "55025", "technology": tech,
            "capacity_mw": mw, "request_date": "2019-01-01", "status": status, "withdrawn_date": "",
            "operational_date": ""}


def test_a_contested_plant_with_a_request_is_one_marked_row():
    rows = pu.build([_request("miso:1", "solar", "300", "active")], [_plant("7", "solar", "300", "planned")],
                    [{"id": "con_k", "project_name": "K", "state": "WI", "county_fips": "55025", "technology": "solar",
                      "capacity_mw": "300", "outcome": "advanced_confirmed"}],
                    [], [{"id": "con_k", "match": "strong", "facility_ids": "eia:7"}], [])
    assert [(r["universe_id"], r["contested_id"]) for r in rows] == [("q:miso:1", "con_k")]


def test_a_link_for_one_status_of_a_plant_keeps_its_other_rows():
    rows = pu.build([_request("miso:2", "battery_storage", "550", "active")],
                    [_plant("8", "battery_storage", "550", "under_construction"),
                     _plant("8", "solar", "550", "operating")], [], [], [], [])
    assert [r["universe_id"] for r in rows] == ["eia:8:operating", "q:miso:2"]
