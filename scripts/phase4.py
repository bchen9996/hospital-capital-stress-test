"""Run Phase 4: locate each hospital and match it to the capital ladder.

Usage:  python scripts/phase4.py      (run phase1.py, phase2.py and phase3.py first)

Sends hospital street addresses to the U.S. Census Bureau geocoder the first time it
runs (and to OpenStreetMap for the few it cannot place); results are cached in
data/geo_cache.csv, so later runs make no calls. A first national run takes a few hours
and can be stopped and restarted: it resumes from the cache.
"""

import sys
from pathlib import Path
from urllib.parse import urlparse

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hcap import geo, ingest, matcher, stress  # noqa: E402
from hcap.config import load_config  # noqa: E402

TOWN_SOURCES = ["geocoded address", "town or township", "mailing city name", "unknown"]


def rung_table(matches: pd.DataFrame, order: list[str]) -> pd.DataFrame:
    """How many hospitals land on each rung: primary, standalone, and as an alternate."""
    members = matches["primary_match"] == matcher.SYSTEM_LEVEL
    alternates = matches["alternates"].str.split(" | ", regex=False).explode()
    count = lambda s: s.value_counts().reindex(order, fill_value=0)  # noqa: E731
    return pd.DataFrame({
        "primary match": count(matches["primary_label"]),
        "if it stood alone (all hospitals)": count(matches["standalone_label"]),
        "if it stood alone (system members only)": count(matches.loc[members, "standalone_label"]),
        "listed as alternate": count(alternates[alternates != ""]),
    }).rename_axis("rung").reset_index()


def location_coverage(matches: pd.DataFrame) -> pd.DataFrame:
    """Country-wide counts: geocoded, in an NMTC tract, and each town-population source."""
    return pd.DataFrame([
        {"fact": "address geocoded (coordinates and census tract known)", "hospitals": int(matches["geocoded"].sum())},
        {"fact": "in an NMTC low-income tract", "hospitals": int((matches["nmtc_eligible"] == True).sum())},  # noqa: E712
        *[{"fact": f"town population from: {source}", "hospitals": int((matches["town_source"] == source).sum())}
          for source in TOWN_SOURCES],
    ])


def location_by_state(matches: pd.DataFrame) -> pd.DataFrame:
    """Per state: hospitals, how many were geocoded, in an NMTC tract, and each town-population source."""
    sources = pd.crosstab(matches["state"], matches["town_source"]).reindex(columns=TOWN_SOURCES, fill_value=0)
    base = matches.groupby("state").agg(hospitals=("ccn", "size"), geocoded=("geocoded", "sum"),
                                        nmtc_tract=("nmtc_eligible", lambda s: int((s == True).sum())))  # noqa: E712
    return base.join(sources).fillna(0).astype(int).reset_index()


def match_by_state(matches: pd.DataFrame, order: list[str]) -> pd.DataFrame:
    """Per state: how many hospitals have each primary match."""
    table = pd.crosstab(matches["state"], matches["primary_label"])
    return table.reindex(columns=[c for c in order if c in table.columns]).reset_index()


def with_headroom(matches: pd.DataFrame) -> pd.DataFrame:
    """Hospitals the rungs were tested on: headroom figures known, and not closed, merged or out of Medicare."""
    known = matches["headroom_baseline"].notna() & matches["headroom_stressed"].notna()
    return matches[known & (matches["primary_match"] != matcher.CLOSED)]


def hud_table(matches: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Hospitals with headroom figures on HUD Section 242's tests: years tested, each test, each exception."""
    assessed = with_headroom(matches)
    rows = []
    for _, row in assessed.iterrows():
        test = matcher.hud_test(row, cfg)
        if test is not None:
            rows.append({**vars(test), "government": matcher.needs_government_income(row, cfg), "rung_met": bool(matcher.hud_bank(row, cfg).qualifies)})
    tests = pd.DataFrame(rows)
    out = []
    for name, group in [(f"tested on {cfg['years']} years", tests[tests["years_used"] > 1]),
                        ("tested on one year alone (fewer usable years)", tests[tests["years_used"] == 1])]:
        out += [
            {"group": name, "result": "hospitals", "count": len(group)},
            {"group": name, "result": "margin test met outright",
             "count": int((group["margin_ok"] & ~group["margin_turnaround"]).sum())},
            {"group": name, "result": "margin test met only through the turnaround exception",
             "count": int(group["margin_turnaround"].sum())},
            {"group": name, "result": "margin test failed, but met if government appropriations counted",
             "count": int(group["government"].sum())},
            {"group": name, "result": "coverage test met outright",
             "count": int((group["coverage_ok"] & ~group["coverage_turnaround"]).sum())},
            {"group": name, "result": "coverage test met only through the turnaround exception",
             "count": int(group["coverage_turnaround"].sum())},
            {"group": name, "result": "both tests met", "count": int((group["margin_ok"] & group["coverage_ok"]).sum())},
            {"group": name, "result": "both met and positive under stress (rung met)", "count": int(group["rung_met"].sum())},
        ]
    return pd.DataFrame(out)


def bond_table(matches: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Hospitals with headroom figures on the bond rung, by which debt payments coverage is tested against."""
    assessed = with_headroom(matches)
    tests = pd.DataFrame({
        "tested against": ["typical debt load" if matcher.uses_typical_debt(row, cfg) else "its own debt payments"
                           for _, row in assessed.iterrows()],
        "coverage met": [matcher.bond_coverage(row, cfg) >= cfg["min_stressed_debt_service_coverage"]
                         for _, row in assessed.iterrows()],
        "rung met (coverage and scale)": [bool(matcher.bonds(row, cfg).qualifies) for _, row in assessed.iterrows()],
    })
    grouped = tests.groupby("tested against")
    return grouped.sum().astype(int).assign(hospitals=grouped.size()).reset_index()[
        ["tested against", "hospitals", "coverage met", "rung met (coverage and scale)"]]


def passes_apart_from_owner(matches: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Hospitals with headroom figures that pass every test of the bond or USDA rung except, perhaps, the one on the
    owner. One row per hospital and rung. `cfg` is config's capital_ladder."""
    tests, rows = {"bonds": matcher.bonds, "usda": matcher.usda}, []
    for _, row in with_headroom(matches).iterrows():
        rows += [{"rung": matcher.LADDER[rung], "ccn": row["ccn"], "hospital_name": row["hospital_name"], "state": row["state"],
                  "system": "" if pd.isna(row["system_name"]) else row["system_name"], "for_profit": bool(row["for_profit"]),
                  "disputed": bool(row["owner_disputed"]), "note": row["ownership_note"]}
                 for rung, test in tests.items() if test(row, {**cfg[rung], "for_profit_allowed": True}).qualifies]
    return pd.DataFrame(rows, columns=["rung", "ccn", "hospital_name", "state", "system", "for_profit", "disputed", "note"])


def owner_section(matches: pd.DataFrame, cfg: dict) -> str:
    """Markdown: how many hospitals the owner test shuts out of bonds and USDA loans, and the disputed owners to check."""
    passing = passes_apart_from_owner(matches, cfg)
    passing["member"] = passing["system"] != ""
    counts = passing.groupby("rung").agg(
        **{"pass every other test": ("ccn", "size"), "of them for-profit": ("for_profit", "sum")}).reset_index()
    alone = passing[passing["for_profit"] & ~passing["member"]].groupby("rung").size()
    counts["for-profit and independent"] = counts["rung"].map(alone).fillna(0).astype(int)
    disputed = passing[passing["disputed"]].sort_values(["member", "rung", "state", "hospital_name"])
    disputed = disputed.drop(columns=["disputed", "member"])
    off = [rung for rung in ("bonds", "usda") if cfg[rung]["for_profit_allowed"]]
    return "\n\n".join([
        "## Owners: bonds and USDA loans\n\nFor-profit owners cannot use either (see `ownership` in config.yaml)."
        + (f" Turned off in config.yaml for: {', '.join(off)}." if off else ""),
        counts.to_markdown(index=False),
        "### Disputed owners\n\nThey pass every other test of the rung, so who owns them decides it, and CMS's records "
        "disagree or the owner was checked by hand. Independent hospitals first.\n\n"
        + (disputed.to_markdown(index=False) if len(disputed) else "_None._"),
    ])


def match_without_cap(inputs: pd.DataFrame, cfg: dict) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The stress test and matches again with every dollar of non-operating income counted, for comparison."""
    st = cfg["stress"]
    scenarios = {name: stress.Scenario(**shocks) for name, shocks in st["scenarios"].items()}
    uncapped = inputs.assign(recurring_ebida=inputs["ebida"], excess_non_operating_income=0.0)
    return matcher.run(stress.run(uncapped, scenarios, st["target_dscr"], st["variable_cost_share"],
                                  cfg["capital_types"]), cfg["capital_ladder"])


def cap_table(with_cap: tuple[pd.DataFrame, pd.DataFrame], without: tuple[pd.DataFrame, pd.DataFrame]) -> pd.DataFrame:
    """Hospitals meeting each rung, and primary matches, with and without the cap on non-operating income."""
    def met(details: pd.DataFrame) -> pd.Series:
        return details.loc[details["qualifies"] == True, "rung"].value_counts()  # noqa: E712
    return pd.DataFrame({
        "rung": list(matcher.LADDER.values()),
        **{f"{what}, {name}": counts.reindex(list(matcher.LADDER), fill_value=0).to_numpy()
           for what, pick in [("meet the rung", lambda r: met(r[1])),
                              ("primary match", lambda r: r[0]["primary_match"].value_counts())]
           for name, counts in [("no cap", pick(without)), ("with cap", pick(with_cap))]},
    })


def summary(matches: pd.DataFrame, ladder_cfg: dict, cap: pd.DataFrame, moved: int) -> str:
    """Markdown summary: rungs, HUD's and the bond rung's tests, the non-operating income cap, and
    location coverage and primary matches by state.

    `cap` comes from cap_table; `moved` is how many primary matches the cap changed.
    """
    order = list(matcher.LABELS.values())
    members = int((matches["primary_match"] == matcher.SYSTEM_LEVEL).sum())
    closed = int((matches["primary_match"] == matcher.CLOSED).sum())
    return "\n\n".join([
        f"# Phase 4 capital match summary\n\n{len(matches)} hospitals in {matches['state'].nunique()} states "
        f"(incl. DC), {members} of them in a multi-hospital system (primary match: system-level financing). "
        f"{closed} closed, merged or left Medicare and get no match. "
        "Each rung is a screen, not an eligibility decision. Thresholds come from config.yaml, where each is "
        "labelled SOURCED or PLACEHOLDER (see the README's 'Where the numbers come from').",
        "## Matches by rung\n\n" + rung_table(matches, order).to_markdown(index=False),
        "## HUD Section 242 / bank rung: HUD's tests\n\nHospitals with headroom figures, system members included "
        "(their standalone result). Turnaround exceptions only apply to the multi-year test, and HUD decides "
        "each case.\n\n" + hud_table(matches, ladder_cfg["hud_bank"]).to_markdown(index=False),
        "## Bond rung: coverage test\n\nHospitals with headroom figures, system members included. Coverage in the "
        "worst stress scenario is tested against the hospital's own debt payments or a typical bond issuer's "
        f"({ladder_cfg['bonds']['typical_debt_service_share_of_revenue']:.1%} of net patient revenue), whichever is "
        "larger.\n\n" + bond_table(matches, ladder_cfg["bonds"]).to_markdown(index=False),
        owner_section(matches, ladder_cfg),
        "## Non-operating income cap\n\nHeadroom counts gifts, investments and similar income only up to the "
        f"hospital's multi-year average. That changed {moved} primary matches. \"No cap\" counts every dollar of the "
        "hospital's latest usable year.\n\n" + cap.to_markdown(index=False),
        "## Location data coverage\n\n" + location_coverage(matches).to_markdown(index=False),
        "## Location data coverage by state\n\n" + location_by_state(matches).to_markdown(index=False),
        "## Primary match by state\n\n" + match_by_state(matches, order).to_markdown(index=False),
    ])


def addresses(con: duckdb.DuckDBPyConnection) -> pd.DataFrame:
    """One address per hospital in the stress table, from its newest report of any length."""
    columns = "ccn, hospital_name, state, hgi_state, hgi_address, hgi_city, hgi_zip, street, city, zip"
    return con.execute(
        f"WITH reports AS (SELECT {columns}, fy_end FROM hospitals "
        f"UNION ALL SELECT {columns}, fy_end FROM hospitals_history) "
        f"SELECT {columns} FROM reports WHERE ccn IN (SELECT ccn FROM stress) "
        "QUALIFY row_number() OVER (PARTITION BY ccn ORDER BY fy_end DESC) = 1 ORDER BY ccn").df()


def main() -> None:
    cfg = load_config()
    data, loc = cfg["data"], cfg["location"]
    geo_dir = ROOT / data["raw_dir"] / "geo"
    with duckdb.connect(str(ROOT / data["db_path"]), read_only=True) as con:
        stressed = con.execute("SELECT * FROM stress").df()
        address = addresses(con)

    print(f"Locating {len(address)} hospitals (cached ones are skipped)...", flush=True)
    geocoded = geo.geocode_hospitals(address, ROOT / loc["geocode_cache"], loc["osm_user_agent"] or None)
    town_file = geo_dir / Path(urlparse(loc["town_population_url"]).path).name
    towns = geo.load_town_population(ingest.download(loc["town_population_url"], town_file),
                                     loc["town_population_column"])
    nmtc = geo.load_nmtc_tracts(ingest.download(loc["nmtc_tracts_url"], geo_dir / "nmtc_tracts.xlsx"))
    located = geo.attach_location(address, geocoded, towns, nmtc, loc["township_states"])
    keep = ["ccn", "latitude", "longitude", "geocoded", "geocode_source", "tract_geoid", "nmtc_eligible",
            "town_name", "town_population", "town_source"]

    inputs = stressed.merge(located[keep], on="ccn")
    matches, details = matcher.run(inputs, cfg["capital_ladder"])
    uncapped = match_without_cap(inputs, cfg)
    moved = int((matches["primary_match"].to_numpy() != uncapped[0]["primary_match"].to_numpy()).sum())

    ingest.write_duckdb(ROOT / data["db_path"], {"matches": matches, "match_details": details})
    report_dir = ROOT / data["report_dir"]
    matches.to_csv(report_dir / "phase4_matches.csv", index=False)
    details.to_csv(report_dir / "phase4_match_details.csv", index=False)
    (report_dir / "phase4_summary.md").write_text(
        summary(matches, cfg["capital_ladder"], cap_table((matches, details), uncapped), moved), encoding="utf-8")
    print("Wrote tables 'matches' and 'match_details', reports/phase4_matches.csv, "
          "phase4_match_details.csv and phase4_summary.md")


if __name__ == "__main__":
    main()
