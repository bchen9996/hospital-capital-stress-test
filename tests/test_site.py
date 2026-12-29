"""The public website: its data matches the database, and its JavaScript gives the same answers as the Python."""

import json
import math
import random
import re
import shutil
import subprocess
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
import pytest

from hcap import dashboard as dash
from hcap import matcher, site
from hcap.config import load_config

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
CFG = load_config()
SETTINGS = site.settings(CFG)
KEYS = list(SETTINGS["start"])


def read(name: str) -> dict:
    return json.loads((DOCS / "data" / name).read_text(encoding="utf-8"))


def frame(name: str, texts: list[str]) -> pd.DataFrame:
    """A site data file as a table, with the types the Python version expects."""
    df = pd.DataFrame(read(name))
    for column in df.columns.difference(texts):
        df[column] = pd.to_numeric(df[column])  # reads "inf" and "-inf" too
    if "fy_end" in df:
        df["fy_end"] = pd.to_datetime(df["fy_end"])
    return df


def tables(*names: str) -> list[pd.DataFrame]:
    """Tables from the database the phases write."""
    path = ROOT / CFG["data"]["db_path"]
    if not path.exists():
        pytest.skip("No database: run phases 1 to 4 first")
    with duckdb.connect(str(path), read_only=True) as con:
        return [con.execute(f"SELECT * FROM {name}").df() for name in names]


def run_node(script: str) -> object:
    """What a short JavaScript module prints, read as JSON."""
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node is not installed")
    result = subprocess.run([node, "--input-type=module"], input=script, capture_output=True, text=True, encoding="utf-8", check=True)
    return json.loads(result.stdout)


def slider_mixes(count: int, seed: int = 7) -> list[dict[str, float]]:
    """The starting settings, all sliders at each end, each slider at each end alone, then random mixes."""
    ranges, start = SETTINGS["sliders"], SETTINGS["start"]
    ends = [{key: ranges[key][side] for key in KEYS} for side in (0, 1)]
    single = [{**start, key: ranges[key][side]} for key in KEYS for side in (0, 1)]
    pick = random.Random(seed)
    steps = {key: round((ranges[key][1] - ranges[key][0]) / ranges[key][2]) for key in KEYS}
    mixed = [{key: round(ranges[key][0] + pick.randint(0, steps[key]) * ranges[key][2], 2) for key in KEYS}
             for _ in range(count)]
    return [start, *ends, *single, *mixed]


def run_site_model(mixes: list[dict[str, float]]) -> list[list[dict]]:
    """What the website works out for every hospital, one list per setting, then the notes."""
    node = shutil.which("node")
    if node is None:
        pytest.skip("Node is not installed")
    result = subprocess.run([node, str(ROOT / "tests" / "site_model.mjs")], input=json.dumps(mixes),
                            capture_output=True, text=True, encoding="utf-8", check=False)
    assert result.returncode == 0, result.stderr
    return [json.loads(line) for line in result.stdout.splitlines()]


def same_numbers(ours: pd.Series, theirs: list, name: str, close: float = 1e-6) -> None:
    """Equal to about 11 digits, or within `close`; the two languages may differ in the last digit."""
    np.testing.assert_allclose(pd.to_numeric(pd.Series(theirs)).to_numpy(float), ours.to_numpy(float),
                               rtol=1e-11, atol=close, err_msg=name)


def python_answers(base: pd.DataFrame, mix: dict[str, float]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """The Python tool's hospitals and verdicts at one slider setting."""
    scenarios = dash.build_scenarios(mix["medicaid_cut"], mix["volume_drop"], mix["labor_increase"])
    return dash.recompute(base, scenarios, mix["target_dscr"], mix["variable_cost_share"], CFG["capital_types"],
                          CFG["capital_ladder"])


def compare_chart(hospitals: pd.DataFrame, mix: dict[str, float], site_side: pd.DataFrame) -> None:
    """Each step of the chart is the right size, and they add up to headroom."""
    steps, left = pd.DataFrame(site_side["bridge_steps"].tolist()), hospitals["ebida_combined"]
    medicaid, salaries = hospitals["medicaid_revenue_est"] * mix["medicaid_cut"], hospitals["salaries"] * mix["labor_increase"]
    expected = {"medicaid": -medicaid, "salaries": -salaries, "volume": left - hospitals["recurring_ebida"] + medicaid + salaries,
                "cushion": left / mix["target_dscr"] - left, "debt": -hospitals["existing_debt_service"]}
    assert sorted(expected) == sorted(steps.columns)
    for name, change in expected.items():
        same_numbers(change, steps[name], f"chart step {name} at {mix}", close=0.01)
    same_numbers(hospitals["headroom_combined"], site_side["bridge_headroom"], "chart total")
    same_numbers(hospitals["headroom_combined"], site_side["bridge_start"] + steps.sum(axis=1, skipna=False), "chart steps", close=0.01)


def compare(hospitals: pd.DataFrame, details: pd.DataFrame, mix: dict[str, float], answers: list[dict]) -> None:
    """Every number, match and sentence for every hospital at one slider setting."""
    site_side = pd.DataFrame(answers)
    assert hospitals["ccn"].tolist() == site_side["ccn"].tolist()
    each_scenario = [f"{figure}_{name}" for name in ("medicaid_cut", "volume_drop", "labor_shock", "combined")
                     for figure in ("ebida", "headroom")]
    for name in ("headroom_baseline", "headroom_stressed", "ebida_stressed", "headroom_stressed_margin", "medicaid_revenue_est",
                 *each_scenario):
        same_numbers(hospitals[name], site_side[name], f"{name} at {mix}")
    compare_chart(hospitals, mix, site_side)
    assert hospitals["binding_scenario"].fillna("").tolist() == site_side["binding_scenario"].fillna("").tolist()
    for i, key in enumerate(CFG["capital_types"]):
        same_numbers(hospitals[f"principal_{key}"], [p[i] for p in site_side["principal"]], key)
    for name in ("primary_match", "primary_reason", "standalone_match", "standalone_reason"):
        wrong = hospitals[name].to_numpy() != site_side[name].to_numpy()
        assert not wrong.any(), (mix, name, int(wrong.sum()), hospitals.loc[wrong, name].iloc[0], site_side.loc[wrong, name].iloc[0])
    assert hospitals["alternates"].tolist() == [" | ".join(matcher.LADDER[a] for a in alt) for alt in site_side["alternates"]]
    ours = [(c, r, None if pd.isna(q) else bool(q), text) for c, r, q, text in
            zip(details["ccn"], details["rung"], details["qualifies"], details["reason"])]
    theirs = [(row["ccn"], *v) for row in answers for v in row["verdicts"]]
    assert len(ours) == len(theirs)
    different = [(a, b) for a, b in zip(ours, theirs) if a != b]
    assert not different, (mix, len(different), different[0])
    unknown = hospitals["headroom_stressed"].isna().to_numpy()
    assert [dash.missing_inputs_note(row) for _, row in hospitals[unknown].iterrows()] == site_side.loc[unknown, "missing_note"].tolist()
    compare_match_notes(hospitals, site_side["match_notes"])


def compare_match_notes(hospitals: pd.DataFrame, notes: pd.Series) -> None:
    """The page's own notes beside a match sit on the hospitals they describe, and on no others."""
    alone, also = hospitals["standalone_match"], hospitals["alternates"].str
    fits_bonds_or_usda = alone.isin(["bonds", "usda"]) | also.contains(matcher.LADDER["bonds"]) | also.contains(matcher.LADDER["usda"])
    needed = {
        "nobody would lend": (alone == "grants_affiliation") & (hospitals["headroom_baseline"] >= 0),
        "before the bad year": alone.isin(["usda", "cdfi_nmtc"]) & (hospitals["headroom_stressed"] <= 0),
        "for-profit": (hospitals["for_profit"] == 1) & fits_bonds_or_usda,
    }
    for words, expected in needed.items():
        assert notes.str.contains(words).tolist() == expected.tolist(), words


def compare_notes(base: pd.DataFrame, years: pd.DataFrame, notes: list[dict]) -> None:
    """The caveats and figures shown on a hospital's panel, which do not depend on the sliders."""
    by_hospital = dict(tuple(years.groupby("ccn")))
    for (_, row), theirs in zip(base.iterrows(), notes):
        mine = by_hospital.get(row["ccn"], years.iloc[:0])
        ours = {"ccn": row["ccn"], "status": dash.status_notice(row).replace("**", ""), "cash_flow": dash.cash_flow_note(row),
                "books": dash.system_books_note(row), "principal": dash.principal_note(row),
                "hud": dash.hud_summary(row, CFG["capital_ladder"]), "margin": dash.fmt_pct(row["operating_margin"]),
                "ebida": dash.fmt_money(row["ebida"]), "days_cash": dash.fmt_number(row["days_cash_on_hand"]),
                "not_meaningful": [name for name, (low, high) in SETTINGS["meaningful_ranges"].items() if row[name] < low or row[name] > high],
                "coverage": dash.history_table(mine)["Debt coverage"].tolist(), "old_number": dash.old_number_note(mine),
                "unusable": dash.unusable_years_note(mine)}
        assert ours == theirs


@pytest.mark.parametrize("part", range(4))  # in parts, so they can be run side by side
def test_the_website_gives_the_same_answers_as_python(part: int) -> None:
    mixes = slider_mixes(10)[part::4]
    *answers, _ = run_site_model(mixes)
    base = frame("hospitals.json", site.TEXT)
    for mix, answer in zip(mixes, answers, strict=True):
        compare(*python_answers(base, mix), mix, answer)


def test_the_website_starts_from_the_saved_results() -> None:
    # The test above reads the site's own data on both sides, so it cannot see a column exported wrongly. This one can.
    matches, details = tables("matches", "match_details")
    hospitals = matches.sort_values("ccn", ignore_index=True)
    hospitals["for_profit"] = hospitals["ownership"].isin(["Proprietary", "Physician"])
    revenue = hospitals["net_patient_revenue"]
    hospitals["headroom_stressed_margin"] = hospitals["headroom_stressed"] / revenue.where(revenue > 0)
    answers, _ = run_site_model([SETTINGS["start"]])
    compare(hospitals, details.sort_values("ccn", kind="stable"), SETTINGS["start"], answers)


def test_the_website_gives_the_same_notes_as_python() -> None:
    [notes] = run_site_model([])
    compare_notes(frame("hospitals.json", site.TEXT), frame("history.json", site.HISTORY_TEXT), notes)


def test_the_site_data_matches_the_database() -> None:
    matches, years = tables("matches", "metrics_history")
    exported = read("hospitals.json")
    assert exported == json.loads(json.dumps(site.hospitals(matches)))
    assert exported["for_profit"].count(1) == matches["ownership"].isin(["Proprietary", "Physician"]).sum()
    assert exported["for_profit"].count(None) == matches["ownership"].isna().sum()
    assert read("history.json") == json.loads(json.dumps(site.history(years)))


def test_the_site_settings_match_the_config() -> None:
    assert read("settings.json") == json.loads(json.dumps(SETTINGS))


def test_the_page_reads_the_columns_the_exporter_calls_text() -> None:
    script = (DOCS / "js" / "model.js").read_text(encoding="utf-8")
    for name, columns in (("HOSPITAL_TEXT", site.TEXT), ("HISTORY_TEXT", site.HISTORY_TEXT)):
        listed = re.search(rf"export const {name} = \[(.*?)\];", script, re.S).group(1)
        assert re.findall(r'"(\w+)"', listed) == columns


def test_form_lines_come_from_the_cells_the_tool_reads() -> None:
    lines = site.form_lines()
    assert lines["net_patient_revenue"] == "G-3 line 3"
    assert lines["interest_expense"] == "A line 113 + A-7 Part II line 3"
    assert lines["current_portion_ltd"] == "G line 40"


def test_places_land_on_the_map() -> None:
    # What d3.geoAlbersUsa().scale(1300).translate([487.5, 305]) gives for the same places.
    from_d3 = {
        (-90.2, 38.63, "MO"): (599.769, 303.531), (-73.97, 40.78, "NY"): (869.963, 214.103),
        (-122.4, 37.77, "CA"): (35.142, 261.638), (-80.19, 25.76, "FL"): (822.781, 572.572),
        (-149.9, 61.2, "AK"): (112.287, 544.422), (-135.3, 57.05, "AK"): (176.197, 566.701),
        (-157.86, 21.31, "HI"): (266.924, 549.120), (-155.09, 19.72, "HI"): (326.154, 584.894),
    }
    for place, expected in from_d3.items():
        assert site.project(*place) == pytest.approx(expected, abs=0.01)


def test_the_website_rounds_as_python_does() -> None:
    # The two languages differ on exact halves: Python writes 0.125 as 0.12, and JavaScript alone would write 0.13.
    pick = random.Random(5)
    values = [0.125, 0.375, -0.125, 2.5, 3.5, 0.5, -0.5, 8.345, 1.005, 0.0, -0.3]
    values += [pick.randint(-10**7, 10**7) / 2 ** pick.randint(1, 5) for _ in range(500)]
    cases = [[value, digits] for value in values for digits in (0, 1, 2)]
    printed = run_node(f'import {{ fixed }} from "{(DOCS / "js" / "model.js").as_uri()}";'
                       f"console.log(JSON.stringify({json.dumps(cases)}.map(([value, digits]) => fixed(value, digits))));")
    assert printed == [f"{value:.{digits}f}" for value, digits in cases]


def test_names_in_capitals_are_put_in_ordinary_case() -> None:
    names = {"ST MARYS HOSPITAL OF BLUE SPRINGS": "St Marys Hospital of Blue Springs", "UPMC EAST": "UPMC East",
             "MCLEOD HEALTH": "McLeod Health", "O'CONNOR HOSPITAL": "O'Connor Hospital", "CHILDREN'S HOSPITAL": "Children's Hospital",
             "THE GUTHRIE CLINIC": "The Guthrie Clinic", "Mercy": "Mercy", "OCONNOR HOSPITAL": "O'Connor Hospital",
             "UPMC MCKEESPORT": "UPMC McKeesport", "MCHS RED WING": "MCHS Red Wing", "ADVENTHEALTH OCALA": "AdventHealth Ocala",
             "KFH- SAN JOSE": "KFH - San Jose", "HMH -OCEAN": "HMH - Ocean", "NOR-LEA HOSPITAL": "Nor-Lea Hospital"}
    towns = {"Dothan city": "Dothan", "Lake Success village": "Lake Success", "Lower Merion township": "Lower Merion township",
             "Nashville-Davidson metropolitan government (balance)": "Nashville-Davidson"}
    printed = run_node(f'import {{ ordinaryCase, townName }} from "{(DOCS / "js" / "names.js").as_uri()}";'
                       f"console.log(JSON.stringify([{json.dumps(list(names))}.map(ordinaryCase), {json.dumps(list(towns))}.map(townName)]));")
    assert printed == [list(names.values()), list(towns.values())]


def test_the_page_opens_on_a_hospital_without_caveats() -> None:
    script = (DOCS / "js" / "app.js").read_text(encoding="utf-8")
    start = frame("hospitals.json", site.TEXT).set_index("ccn").loc[re.search(r'START_HOSPITAL = "(\d{6})"', script).group(1)]
    assert start["system_member"] == 0 and start["usable_years"] == 3 and not start["flags"]
    assert pd.isna(start["older_report"]) and pd.isna(start["medicare_status"]) and pd.notna(start["x"])


def test_numbers_survive_json() -> None:
    assert [site.number(v) for v in (float("nan"), math.inf, -math.inf, 3.0, 0.1)] == [None, "inf", "-inf", 3, 0.1]
