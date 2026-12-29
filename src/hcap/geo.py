"""Location facts for each hospital: coordinates, census tract, town and town population.

Sources:
  - U.S. Census Bureau geocoder (address -> coordinates, 2020 tract, incorporated place,
    county subdivision)
  - Census Bureau city/town population file, all states (place or town/township -> population)
  - CDFI Fund NMTC Low-Income Community dataset (tract -> eligible yes/no)
"""

import re
import time
from pathlib import Path

import pandas as pd
import requests

from hcap import states

GEOCODER_URL = "https://geocoding.geo.census.gov/geocoder/geographies/onelineaddress"
CENSUS_POINT_URL = "https://geocoding.geo.census.gov/geocoder/geographies/coordinates"
OSM_URL = "https://nominatim.openstreetmap.org/search"
GEO_COLUMNS = ["ccn", "geocoded_address", "latitude", "longitude", "tract_geoid", "place_geoid",
               "place_name", "cousub_geoid", "geocode_source"]
GEO_ID_COLUMNS = {"ccn": str, "tract_geoid": str, "place_geoid": str, "cousub_geoid": str}
# Words the Census puts after a place or town name ("Jefferson City city", "Voorhees township").
CENSUS_SUFFIX = r"\s+(TOWN\s+CITY|CHARTER TOWNSHIP|CITY|TOWN|VILLAGE|BOROUGH|TOWNSHIP|PLANTATION|MUNICIPALITY)$"


def clean_street(street: str) -> str:
    """Tidy a street line so the geocoder can read it: drop PO boxes, spell 'ONE' as 1."""
    street = re.sub(r",?\s*P\.?\s?O\.?\s*BOX.*$", "", street.upper().strip())
    street = re.sub(r"^ONE\b", "1", street)
    return re.sub(r"\s+", " ", street.replace(".", " ").replace("'", "")).strip()


def normalize_town(name: str, census_name: bool = False) -> str:
    """Comparable town name: upper case, 'ST.' spelled out.

    Census names end in a type word ("Jefferson City city", "Voorhees township",
    "Agawam Town city"); `census_name=True` drops it.
    """
    name = name.upper().strip()
    if census_name:
        name = re.sub(CENSUS_SUFFIX, "", name)
    name = re.sub(r"\bSTE\b\.?", "SAINTE", name)
    name = re.sub(r"\bST\b\.?", "SAINT", name)
    return re.sub(r"[^A-Z ]", "", name).strip()


def candidate_addresses(row: pd.Series) -> list[str]:
    """Addresses to try, best first: Care Compare address, then the cost report address.

    A street line that is only a PO box is skipped (the geocoder needs a street).
    """
    cost_state = row.get("state")
    hgi_state = row.get("hgi_state") if pd.notna(row.get("hgi_state")) else cost_state
    pairs = [
        (row.get("hgi_address"), row.get("hgi_city"), hgi_state, row.get("hgi_zip")),
        (row.get("street"), row.get("city"), cost_state, row.get("zip")),
    ]
    found = [f"{clean_street(street)}, {city}, {state} {str(zip_code)[:5]}"
             for street, city, state, zip_code in pairs
             if pd.notna(street) and pd.notna(city) and pd.notna(state) and clean_street(street)]
    return list(dict.fromkeys(found))


def layer_ids(layers: dict) -> dict:
    """Tract, incorporated place and county subdivision from a geocoder geographies block."""
    tract = (layers.get("Census Tracts") or [{}])[0]
    place = (layers.get("Incorporated Places") or [{}])[0]
    cousub = (layers.get("County Subdivisions") or [{}])[0]
    return {"tract_geoid": tract.get("GEOID"), "place_geoid": place.get("GEOID"),
            "place_name": place.get("NAME"), "cousub_geoid": cousub.get("GEOID")}


def parse_geocoder_response(payload: dict) -> dict | None:
    """Pull coordinates, tract and incorporated place out of a geocoder reply. None if no match."""
    matches = payload.get("result", {}).get("addressMatches", [])
    if not matches:
        return None
    match = matches[0]
    return {
        "latitude": match["coordinates"]["y"],
        "longitude": match["coordinates"]["x"],
        **layer_ids(match.get("geographies", {})),
    }


def get_json(
    session: requests.Session, url: str, params: dict, headers: dict | None = None, tries: int = 4
) -> dict | list | None:
    """GET a JSON reply, retrying network errors and server errors (5xx) with a growing pause."""
    for attempt in range(1, tries + 1):
        try:
            resp = session.get(url, params=params, headers=headers, timeout=60)
            if resp.status_code < 500:
                resp.raise_for_status()
                return resp.json()
        except (requests.ConnectionError, requests.Timeout):
            if attempt == tries:
                raise
        if attempt == tries:
            resp.raise_for_status()
        time.sleep(5 * attempt)
    return None


def geocode_address(address: str, session: requests.Session) -> dict | None:
    """Look up one address with the Census geocoder."""
    params = {"address": address, "benchmark": "Public_AR_Current", "vintage": "Current_Current", "format": "json"}
    return parse_geocoder_response(get_json(session, GEOCODER_URL, params))


def parse_point_response(payload: dict) -> dict:
    """Tract, incorporated place and county subdivision from a Census coordinates lookup."""
    return layer_ids(payload.get("result", {}).get("geographies", {}))


def geographies_for_point(latitude: float, longitude: float, session: requests.Session) -> dict:
    """Ask the Census geocoder which tract and town a coordinate falls in."""
    params = {"x": longitude, "y": latitude, "benchmark": "Public_AR_Current",
              "vintage": "Current_Current", "format": "json"}
    return parse_point_response(get_json(session, CENSUS_POINT_URL, params))


def parse_osm_response(results: list[dict], state_name: str) -> dict | None:
    """Coordinates of the first OpenStreetMap hit inside the state. None if there is none.

    The state must be a whole part of the address, so "Kansas" does not match "Arkansas".
    """
    for hit in results:
        if state_name in [part.strip() for part in hit.get("display_name", "").split(",")]:
            return {"latitude": float(hit["lat"]), "longitude": float(hit["lon"])}
    return None


def geocode_with_osm(row: pd.Series, session: requests.Session, user_agent: str) -> dict | None:
    """Fallback: find the hospital with OpenStreetMap's Nominatim, by address then by name.

    Nominatim's usage policy asks for an identifying User-Agent and at most one request a second.
    A hit only counts if it lies in the hospital's own state.
    """
    state_name = states.name(row.get("state"))
    if state_name is None:
        return None
    queries = [*candidate_addresses(row), f"{row['hospital_name']}, {row['city']}, {state_name}"]
    for query in queries:
        time.sleep(1.1)
        found = get_json(session, OSM_URL, {"q": query, "format": "jsonv2", "countrycodes": "us", "limit": 3},
                         headers={"User-Agent": user_agent})
        point = parse_osm_response(found, state_name)
        if point:
            return {"geocoded_address": query, **point,
                    **geographies_for_point(point["latitude"], point["longitude"], session)}
    return None


def read_geo_cache(cache_path: Path) -> pd.DataFrame:
    """The geocode cache, with every expected column (older caches lack `cousub_geoid`)."""
    if not cache_path.exists():
        return pd.DataFrame(columns=GEO_COLUMNS)
    return pd.read_csv(cache_path, dtype=GEO_ID_COLUMNS).reindex(columns=GEO_COLUMNS)


def save_geo_cache(cache: pd.DataFrame, rows: list[dict], cache_path: Path) -> pd.DataFrame:
    """Add newly geocoded rows to the cache (replacing older rows for the same CCN) and write it."""
    new = pd.DataFrame(rows, columns=GEO_COLUMNS)
    cache = pd.concat([cache[~cache["ccn"].isin(new["ccn"])], new], ignore_index=True)
    cache_path.parent.mkdir(parents=True, exist_ok=True)
    cache.to_csv(cache_path, index=False)
    return cache


def locate_one(row: pd.Series, session: requests.Session, osm_user_agent: str | None) -> dict:
    """Geocode one hospital: Census geocoder first, OpenStreetMap if that finds nothing."""
    for address in candidate_addresses(row):
        result = geocode_address(address, session)
        if result:
            return {"ccn": row["ccn"], "geocoded_address": address, **result, "geocode_source": "census"}
    if osm_user_agent:
        result = geocode_with_osm(row, session, osm_user_agent)
        if result:
            return {"ccn": row["ccn"], **result, "geocode_source": "openstreetmap"}
    return {"ccn": row["ccn"], "geocode_source": "not found"}


def house_number(address: object) -> str | None:
    """The number an address starts with, or None."""
    found = re.match(r"\d+", address) if isinstance(address, str) else None
    return found.group() if found else None


def has_moved(row: pd.Series, located_at: object) -> bool:
    """True when none of a hospital's addresses has the house number of the one it was located at (`located_at`).

    A different spelling of the same address (ST for STREET) is not a move, and an address without a number says nothing.
    """
    saved, current = house_number(located_at), {house_number(address) for address in candidate_addresses(row)} - {None}
    return bool(saved and current) and saved not in current


def geocode_hospitals(
    hospitals: pd.DataFrame, cache_path: Path, osm_user_agent: str | None = None, save_every: int = 25
) -> pd.DataFrame:
    """Geocode every hospital once, and again if it moves; results are cached in a CSV so reruns make no calls.

    The Census geocoder is tried first. If it has no match and `osm_user_agent` is given,
    OpenStreetMap is tried. `geocode_source` records which service placed the hospital.
    The cache is written every `save_every` hospitals, so an interrupted run resumes
    where it stopped.
    """
    cache = read_geo_cache(cache_path)
    done = cache[cache["geocode_source"].notna()].set_index("ccn")["geocoded_address"]
    todo = hospitals[[row["ccn"] not in done.index or has_moved(row, done[row["ccn"]]) for _, row in hospitals.iterrows()]]
    rows: list[dict] = []
    with requests.Session() as session:
        for count, (_, row) in enumerate(todo.iterrows(), 1):
            rows.append(locate_one(row, session, osm_user_agent))
            if count % save_every == 0 or count == len(todo):
                cache, rows = save_geo_cache(cache, rows, cache_path), []
                print(f"  geocoded {count} of {len(todo)}", flush=True)
    return cache


def load_town_population(path: Path, population_column: str) -> pd.DataFrame:
    """Population of every incorporated place and county subdivision (town, township).

    Census summary level 162 = incorporated place (GEOID = state + place code);
    061 = county subdivision (GEOID = state + county + subdivision code).
    `geo_type` is "place" or "township".
    """
    raw = pd.read_csv(path, dtype=str, encoding="latin-1")
    places = raw[raw["SUMLEV"] == "162"]
    townships = raw[raw["SUMLEV"] == "061"]
    return pd.concat([
        pd.DataFrame({"geoid": places["STATE"] + places["PLACE"], "geo_type": "place",
                      "state_fips": places["STATE"], "town_name": places["NAME"],
                      "town_population": pd.to_numeric(places[population_column])}),
        pd.DataFrame({"geoid": townships["STATE"] + townships["COUNTY"] + townships["COUSUB"],
                      "geo_type": "township", "state_fips": townships["STATE"], "town_name": townships["NAME"],
                      "town_population": pd.to_numeric(townships[population_column])}),
    ], ignore_index=True)


def load_nmtc_tracts(path: Path) -> pd.DataFrame:
    """CDFI Fund list of 2020 census tracts and whether each is an NMTC Low-Income Community."""
    raw = pd.read_excel(path, sheet_name=0, header=1, dtype=str)
    tract_col, eligible_col = raw.columns[0], raw.columns[2]
    if "GEOID" not in tract_col or "Qualify For NMTC" not in eligible_col:
        raise KeyError(f"NMTC file layout changed: {tract_col!r}, {eligible_col!r}")
    return pd.DataFrame({
        "tract_geoid": raw[tract_col].str.zfill(11),
        "nmtc_eligible": raw[eligible_col].str.strip().str.upper() == "YES",
    })


def tract_key(geoid: pd.Series) -> pd.Series:
    """Tract codes in a form both sources share, for joining the CDFI Fund's list to the geocoder.

    In 2022 the Census Bureau replaced Connecticut's counties with planning regions, so the geocoder
    returns new county digits and the CDFI Fund's list has the old ones. The tracts and their last six
    digits did not change, so Connecticut is keyed on state + those six. Other states keep all 11.
    """
    connecticut = geoid.str.startswith(states.fips("CT"), na=False)
    return geoid.where(~connecticut, states.fips("CT") + geoid.str[-6:])


def nmtc_by_key(nmtc: pd.DataFrame) -> pd.Series:
    """NMTC eligibility indexed by `tract_key`. Raises if tracts sharing a key disagree."""
    keyed = nmtc.assign(key=tract_key(nmtc["tract_geoid"])).drop_duplicates(["key", "nmtc_eligible"])
    conflicts = keyed.loc[keyed["key"].duplicated(), "key"].tolist()
    if conflicts:
        raise ValueError(f"NMTC file: tracts sharing a code disagree on eligibility: {conflicts}")
    return keyed.set_index("key")["nmtc_eligible"]


def towns_by_name(towns: pd.DataFrame, township_states: list[str]) -> pd.DataFrame:
    """Town lookup by (state FIPS, comparable name), for matching a mailing city.

    Places everywhere; towns/townships only in `township_states`. A name used by two
    different towns of the same kind in one state is ambiguous and dropped. Where a place
    and a township share a name (common in New England), the place is kept.
    """
    township_fips = {states.fips(code) for code in township_states}
    usable = towns[(towns["geo_type"] == "place") | towns["state_fips"].isin(township_fips)]
    keyed = usable.assign(key=usable["state_fips"] + "|" + usable["town_name"].map(
        lambda n: normalize_town(n, census_name=True)))
    unique = keyed.drop_duplicates(["key", "geo_type"], keep=False)
    return unique.sort_values("geo_type").drop_duplicates("key").set_index("key")  # "place" < "township"


def mailing_keys(state: pd.Series, city: pd.Series) -> pd.Series:
    """(state FIPS, comparable city name) keys matching `towns_by_name`. Blank if either is unknown."""
    keys = [f"{states.fips(s)}|{normalize_town(c)}" if states.fips(s) and isinstance(c, str) else None
            for s, c in zip(state, city)]
    return pd.Series(keys, index=state.index, dtype=object)


def attach_location(
    df: pd.DataFrame, geo: pd.DataFrame, towns: pd.DataFrame, nmtc: pd.DataFrame, township_states: list[str]
) -> pd.DataFrame:
    """Join location facts onto the hospital table. `df` needs ccn, state, hgi_city and city.

    Town population, first match wins (`town_source` records which):
      1. "geocoded address": the incorporated place the address falls in;
      2. "town or township": outside any place, the town/township it falls in, only in
         `township_states` (where those are general-purpose local governments);
      3. "mailing city name": the mailing city matched by name within the same state;
      4. "unknown".
    `nmtc_eligible` stays missing when the address could not be geocoded (tract unknown) or
    the tract is not in the CDFI Fund's file.
    """
    out = df.merge(geo, on="ccn", how="left")
    places = towns[towns["geo_type"] == "place"].set_index("geoid")
    townships = towns[towns["geo_type"] == "township"].set_index("geoid")
    in_township_state = out["state"].isin(township_states)
    mailing = out["hgi_city"].fillna(out["city"])
    candidates = [
        ("geocoded address", out["place_geoid"].map(places["town_population"]), out["place_name"]),
        ("town or township", out["cousub_geoid"].map(townships["town_population"]).where(in_township_state),
         out["cousub_geoid"].map(townships["town_name"])),
        ("mailing city name", mailing_keys(out["state"], mailing).map(
            towns_by_name(towns, township_states)["town_population"]), mailing.str.title()),
    ]
    out["town_population"], out["town_name"], out["town_source"] = float("nan"), None, "unknown"
    for source, population, name in candidates:
        use = out["town_population"].isna() & population.notna()
        out.loc[use, ["town_population", "town_name", "town_source"]] = pd.DataFrame(
            {"town_population": population, "town_name": name, "town_source": source})[use]
    out["town_name"] = out["town_name"].fillna(out["place_name"]).fillna(mailing.str.title())
    out["nmtc_eligible"] = tract_key(out["tract_geoid"]).map(nmtc_by_key(nmtc))
    out["geocoded"] = out["latitude"].notna()
    return out
