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
