"""Location facts: addresses, geocoder replies, town population and the order it is taken in."""

from pathlib import Path

import pandas as pd
import pytest

from hcap import geo

TOWNSHIP_STATES = ["NJ", "MA"]


def test_clean_street_and_town_names() -> None:
    assert geo.clean_street("26136 US Highway 59, PO Box 107") == "26136 US HIGHWAY 59"
    assert geo.clean_street("One Hospital Drive") == "1 HOSPITAL DRIVE"
    assert geo.normalize_town("Jefferson City city", census_name=True) == "JEFFERSON CITY"
    assert geo.normalize_town("JEFFERSON CITY") == "JEFFERSON CITY"
    assert geo.normalize_town("Ste. Genevieve city", census_name=True) == geo.normalize_town("SAINTE GENEVIEVE")
    assert geo.normalize_town("St. Louis city", census_name=True) == geo.normalize_town("SAINT LOUIS")


def test_census_type_words_are_dropped() -> None:
    assert geo.normalize_town("Voorhees township", census_name=True) == "VOORHEES"
    assert geo.normalize_town("Clinton charter township", census_name=True) == "CLINTON"
    assert geo.normalize_town("State College borough", census_name=True) == "STATE COLLEGE"
    assert geo.normalize_town("Agawam Town city", census_name=True) == "AGAWAM"


def test_candidate_addresses_use_each_hospitals_own_state() -> None:
    row = pd.Series({"hgi_address": "100 Main St", "hgi_city": "TOPEKA", "hgi_state": "KS", "hgi_zip": "66604",
                     "street": "PO Box 9", "city": "TOPEKA", "state": "KS", "zip": "66604-1234"})
    assert geo.candidate_addresses(row) == ["100 MAIN ST, TOPEKA, KS 66604"]
    no_care_compare = pd.Series({"hgi_address": None, "hgi_city": None, "hgi_state": None, "hgi_zip": None,
                                 "street": "1 Elm", "city": "CAMDEN", "state": "NJ", "zip": "08103"})
    assert geo.candidate_addresses(no_care_compare) == ["1 ELM, CAMDEN, NJ 08103"]


def at(address: str | None, mailing: str = "PO Box 9") -> pd.Series:
    """A hospital at one address, with another on its cost report."""
    return pd.Series({"ccn": "000001", "hgi_address": address, "hgi_city": "TOPEKA", "hgi_state": "KS", "hgi_zip": "66604",
                      "street": mailing, "city": "TOPEKA", "state": "KS", "zip": "66604"})


def test_a_hospital_has_moved_when_no_address_has_the_old_house_number() -> None:
    located_at = "100 MAIN ST, TOPEKA, KS 66604"
    assert geo.has_moved(at("200 Elm St"), located_at)
    assert not geo.has_moved(at("100 Main Street"), located_at)  # the same place, spelled another way
    assert not geo.has_moved(at("200 Elm St", mailing="100 Main St"), located_at)  # its cost report still has the old one
    assert not geo.has_moved(at("Main St and Elm St"), located_at) and not geo.has_moved(at("200 Elm St"), None)


def test_only_new_and_moved_hospitals_are_looked_up(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    asked = []
    monkeypatch.setattr(geo, "locate_one", lambda row, *_: asked.append(row["ccn"]) or {"ccn": row["ccn"], "geocode_source": "census"})
    cache = tmp_path / "geo_cache.csv"
    geo.geocode_hospitals(pd.DataFrame([at("100 Main St")]), cache)
    saved = geo.read_geo_cache(cache).assign(geocoded_address="100 MAIN ST, TOPEKA, KS 66604")
    saved.to_csv(cache, index=False)
    hospitals = pd.DataFrame([at("100 Main Street"), at("7 New Rd").replace("000001", "000002")])
    geo.geocode_hospitals(hospitals, cache)
    geo.geocode_hospitals(pd.DataFrame([at("200 Elm St")]), cache)
    assert asked == ["000001", "000002", "000001"]


def test_parse_geocoder_response() -> None:
    payload = {"result": {"addressMatches": [{
        "coordinates": {"x": -92.3, "y": 38.9},
        "geographies": {"Census Tracts": [{"GEOID": "29019001100"}],
                        "Incorporated Places": [{"GEOID": "2915670", "NAME": "Columbia city"}],
                        "County Subdivisions": [{"GEOID": "2901992578"}]},
    }]}}
    out = geo.parse_geocoder_response(payload)
    assert out == {"latitude": 38.9, "longitude": -92.3, "tract_geoid": "29019001100",
                   "place_geoid": "2915670", "place_name": "Columbia city", "cousub_geoid": "2901992578"}
    assert geo.parse_geocoder_response({"result": {"addressMatches": []}}) is None


def test_osm_hit_must_be_in_the_hospitals_state() -> None:
    hits = [{"display_name": "Springfield, Illinois, United States", "lat": "39.8", "lon": "-89.6"},
            {"display_name": "Springfield, Missouri, United States", "lat": "37.2", "lon": "-93.3"}]
    assert geo.parse_osm_response(hits, "Missouri") == {"latitude": 37.2, "longitude": -93.3}
    assert geo.parse_osm_response(hits, "Kansas") is None
    # Whole parts only: Kansas is not Arkansas, Virginia is not West Virginia.
    arkansas = [{"display_name": "Fort Smith, Sebastian County, Arkansas, 72901, United States",
                 "lat": "35.4", "lon": "-94.4"}]
    assert geo.parse_osm_response(arkansas, "Kansas") is None
    assert geo.parse_osm_response(arkansas, "Arkansas") == {"latitude": 35.4, "longitude": -94.4}
    west_virginia = [{"display_name": "Morgantown, West Virginia, United States", "lat": "39.6", "lon": "-79.9"}]
    assert geo.parse_osm_response(west_virginia, "Virginia") is None


def test_load_town_population_reads_places_and_townships(tmp_path: Path) -> None:
    csv = tmp_path / "towns.csv"
    csv.write_text(
        "SUMLEV,STATE,COUNTY,PLACE,COUSUB,NAME,ESTIMATESBASE2020\n"
        "162,29,000,70000,00000,Springfield city,169176\n"
        "061,34,007,00000,76220,Voorhees township,30000\n"
        "050,29,077,00000,00000,Greene County,298915\n", encoding="latin-1")
    towns = geo.load_town_population(csv, "ESTIMATESBASE2020")
    assert towns[["geoid", "geo_type", "town_population"]].values.tolist() == [
        ["2970000", "place", 169176], ["3400776220", "township", 30000]]


def towns() -> pd.DataFrame:
    return pd.DataFrame([
        {"geoid": "2970000", "geo_type": "place", "state_fips": "29", "town_name": "Springfield city", "town_population": 169_176},
        {"geoid": "1772000", "geo_type": "place", "state_fips": "17", "town_name": "Springfield city", "town_population": 114_394},
        {"geoid": "3400776220", "geo_type": "township", "state_fips": "34", "town_name": "Voorhees township", "town_population": 30_000},
        {"geoid": "2900100000", "geo_type": "township", "state_fips": "29", "town_name": "Ozark township", "town_population": 900},
        {"geoid": "2500100000", "geo_type": "township", "state_fips": "25", "town_name": "Plymouth town", "town_population": 61_000},
        {"geoid": "2554000", "geo_type": "place", "state_fips": "25", "town_name": "Plymouth city", "town_population": 7_000},
    ])


def test_town_population_order_place_then_township_then_mailing_name() -> None:
    hospitals = pd.DataFrame({
        "ccn": ["A", "B", "C", "D", "E", "F"],
        "state": ["MO", "NJ", "MO", "IL", "MO", "MA"],
        "hgi_city": ["SPRINGFIELD", "VOORHEES", "NOWHERE", "SPRINGFIELD", "SPRINGFIELD", "PLYMOUTH"],
        "city": [None] * 6,
    })
    geo_rows = pd.DataFrame({
        "ccn": ["A", "B", "C", "D", "E", "F"],
        "latitude": [37.2, 39.8, 38.0, None, 37.0, 41.9], "longitude": [-93.3, -74.9, -92.0, None, -93.0, -70.6],
        "tract_geoid": ["t1", "t2", "t3", None, "t5", "t6"],
        "place_geoid": ["2970000", None, None, None, None, None],
        "place_name": ["Springfield city", None, None, None, None, None],
        # C sits in a Missouri township, which is not used: Missouri is not a township state.
        "cousub_geoid": [None, "3400776220", "2900100000", None, None, None],
    })
    nmtc = pd.DataFrame({"tract_geoid": ["t1", "t2"], "nmtc_eligible": [True, False]})
    out = geo.attach_location(hospitals, geo_rows, towns(), nmtc, TOWNSHIP_STATES).set_index("ccn")
    assert out["town_source"].to_dict() == {
        "A": "geocoded address", "B": "town or township", "C": "unknown",
        "D": "mailing city name", "E": "mailing city name", "F": "mailing city name"}
    assert out.loc["B", "town_population"] == 30_000 and out.loc["B", "town_name"] == "Voorhees township"
    # The mailing-name match stays inside the hospital's own state: Springfield IL vs MO.
    assert out.loc["D", "town_population"] == 114_394 and out.loc["E", "town_population"] == 169_176
    # A place and a town with the same name in a township state: the place is used.
    assert out.loc["F", "town_population"] == 7_000
    assert out.loc["A", "nmtc_eligible"] == True and pd.isna(out.loc["D", "nmtc_eligible"])  # noqa: E712
    assert out["geocoded"].tolist() == [True, True, True, False, True, True]


def test_connecticut_tracts_match_on_their_last_six_digits() -> None:
    # 09140 is a planning region (geocoder) and 09009 the old county (CDFI Fund file): the same tract.
    nmtc = pd.DataFrame({
        "tract_geoid": ["09009120200", "09001990000", "09009990000", "29019001100"],
        "nmtc_eligible": [True, False, False, True],
    })
    tracts = pd.Series(["09140120200", "09190990000", "29019001100", "29510001100", None])
    out = geo.tract_key(tracts).map(geo.nmtc_by_key(nmtc))
    # Missouri needs all 11 digits, so the same last six in another county is not a match.
    assert out.iloc[:3].tolist() == [True, False, True]
    assert out.iloc[3:].isna().all()


def test_attach_location_reads_connecticut_eligibility_and_keeps_the_geocoded_tract() -> None:
    hospitals = pd.DataFrame({"ccn": ["A"], "state": ["CT"], "hgi_city": ["DERBY"], "city": ["DERBY"]})
    located = pd.DataFrame({"ccn": ["A"], "latitude": [41.3], "longitude": [-73.1], "tract_geoid": ["09140120200"],
                            "place_geoid": [None], "place_name": [None], "cousub_geoid": [None]})
    nmtc = pd.DataFrame({"tract_geoid": ["09009120200"], "nmtc_eligible": [True]})
    out = geo.attach_location(hospitals, located, towns(), nmtc, TOWNSHIP_STATES).iloc[0]
    assert out["nmtc_eligible"] == True and out["tract_geoid"] == "09140120200"  # noqa: E712


def test_tracts_sharing_a_code_must_agree_on_eligibility() -> None:
    nmtc = pd.DataFrame({"tract_geoid": ["09001990000", "09009990000"], "nmtc_eligible": [True, False]})
    with pytest.raises(ValueError, match="09990000"):
        geo.nmtc_by_key(nmtc)
