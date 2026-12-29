"""Dashboard helpers, plus a smoke test that the whole page renders."""

from pathlib import Path

import duckdb
import pandas as pd
import pytest

from hcap import certification, fallback, matcher, stress
from hcap import dashboard as dash
from hcap.config import load_config

ROOT = Path(__file__).resolve().parents[1]
BANDS = [-0.05, 0.0, 0.05]
HOSPITAL_PICKER = "Hospital (or click a dot on the map)"
needs_db = pytest.mark.skipif(not (ROOT / "data" / "hospitals.duckdb").exists(), reason="database not built")


def picker(app, label: str):
    """A selectbox found by its label (the sidebar's state picker comes first on the page)."""
    return next(box for box in app.selectbox if box.label == label)


def test_band_color_picks_the_right_band() -> None:
    assert dash.band_color(-0.10, BANDS) == dash.BAND_COLORS[0]
    assert dash.band_color(-0.01, BANDS) == dash.BAND_COLORS[1]
    assert dash.band_color(0.0, BANDS) == dash.BAND_COLORS[2]  # zero counts as not negative
    assert dash.band_color(0.20, BANDS) == dash.BAND_COLORS[3]
    assert dash.band_color(float("nan"), BANDS) == dash.NO_DATA_COLOR


def test_band_labels() -> None:
    assert dash.band_labels(BANDS) == ["below -5%", "-5% to 0%", "0% to 5%", "above 5%"]


def test_build_scenarios_combined_carries_all_three_shocks() -> None:
    combined = dash.build_scenarios(0.1, 0.2, 0.05)["combined"]
    assert (combined.medicaid_cut, combined.volume_drop, combined.labor_increase) == (0.1, 0.2, 0.05)


def test_formatters_handle_missing_values() -> None:
    assert dash.fmt_money(None) == "n/a" and dash.fmt_pct(float("nan")) == "n/a"
    assert dash.fmt_money(2_500_000) == "$2.5M" and dash.fmt_pct(0.123) == "12.3%"
    assert dash.fmt_number(14.56, " yrs") == "14.6 yrs"


def test_disclaimer_wording_is_exact() -> None:
    assert dash.DISCLAIMER == (
        "Screening and educational tool only. Not financial, investment, or municipal advisory advice. "
        "Based on public data that may be up to 3 years old."
    )


def test_bigger_shock_never_raises_stressed_headroom() -> None:
    cfg = load_config()
    base = pd.DataFrame({
        "ccn": ["1"], "hospital_name": ["test"], "flags": [""], "ebida": [100.0], "recurring_ebida": [100.0], "operating_margin": [0.04],
        "existing_debt_service": [30.0], "net_patient_revenue": [1000.0], "medicaid_net_revenue": [200.0],
        "medicaid_share_days": [0.2], "salaries": [400.0], "operating_expense": [960.0],
        "depreciation": [50.0], "interest_expense": [10.0], "total_fixed_assets": [500.0],
        "town_population": [5000.0], "town_name": ["Smallville"], "town_source": ["geocoded address"],
        "nmtc_eligible": [False], "tract_geoid": ["29000000100"],
    })
    def stressed(volume_drop: float) -> float:
        hospitals, _ = dash.recompute(base, dash.build_scenarios(0.1, volume_drop, 0.05), 1.25, 0.4,
                                      cfg["capital_types"], cfg["capital_ladder"])
        return hospitals.loc[0, "headroom_stressed"]
    assert stressed(0.20) < stressed(0.10) < stressed(0.0)


@needs_db
def test_app_renders_without_error() -> None:
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    assert not app.exception
    assert any(dash.DISCLAIMER in caption.value for caption in app.caption)


@needs_db
def test_sliders_recalculate_the_page() -> None:
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    negative = lambda a: int(next(m.value for m in a.metric if m.label == "Negative under stress"))  # noqa: E731
    before = negative(app)
    volume = next(s for s in app.sidebar.slider if s.label == "Patient volume drop")
    volume.set_value(0.30).run()
    assert not app.exception
    assert negative(app) > before  # a deeper volume drop pushes more hospitals negative


def test_map_bounds_wrap_located_hospitals_only() -> None:
    hospitals = pd.DataFrame({"latitude": [38.0, 39.5, None], "longitude": [-94.0, -90.1, None]})
    assert dash.map_bounds(hospitals) == [[38.0, -94.0], [39.5, -90.1]]
    assert dash.map_bounds(hospitals.iloc[2:]) is None


def test_nearest_label_finds_the_clicked_dot() -> None:
    hospitals = pd.DataFrame({"label": ["A", "B", "C"], "latitude": [38.0, 39.0, None], "longitude": [-92.0, -94.0, None]})
    assert dash.nearest_label(hospitals, {"lat": 39.0001, "lng": -94.0001}) == "B"
    assert dash.nearest_label(hospitals, None) is None


def test_ring_color_marks_only_confirmed_system_members() -> None:
    assert dash.ring_color(True) == dash.SYSTEM_RING
    for value in (False, None, float("nan")):
        assert dash.ring_color(value) == dash.INDEPENDENT_RING


@needs_db
def test_opens_on_the_default_state() -> None:
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    assert picker(app, "State").value == load_config()["dashboard"]["default_state"]
    assert app.title[0].value.endswith("Missouri")


@needs_db
def test_switching_state_redraws_for_that_state() -> None:
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    picker(app, "State").set_value("KS").run()
    assert not app.exception
    assert app.title[0].value.endswith("Kansas")
    assert all(o.endswith(")") for o in picker(app, HOSPITAL_PICKER).options)
    assert not any(o.startswith("Mercy Hospital Springfield") for o in picker(app, HOSPITAL_PICKER).options)
    picker(app, "State").set_value("TX").run()
    assert not app.exception and app.title[0].value.endswith("Texas")


@needs_db
def test_system_hospital_shows_its_standalone_result() -> None:
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    pick = next(o for o in picker(app, HOSPITAL_PICKER).options if o.startswith("Mercy Hospital Springfield"))
    picker(app, HOSPITAL_PICKER).set_value(pick).run()
    assert not app.exception
    assert any("System-level financing" in box.value for box in app.info)
    assert any("If it stood alone" in md.value for md in app.markdown)


def test_principal_table_shows_rate_with_fees_and_basis() -> None:
    types = load_config()["capital_types"]
    row = pd.Series({f"principal_{k}": 1_000_000.0 for k in types})
    table = dash.principal_table(row, types)
    assert list(table.columns) == ["Capital type", "Rate", "Term", "Basis", "Affordable principal"]
    hud = table[table["Capital type"] == types["hud_242"]["label"]].iloc[0]
    expected = types["hud_242"]["annual_rate"] + types["hud_242"]["annual_fee"]
    assert hud["Rate"] == f"{expected:.2%}"  # interest plus the insurance premium
    assert hud["Basis"].startswith("rate placeholder, term sourced")


def test_fmt_coverage_handles_no_debt_and_missing() -> None:
    assert dash.fmt_coverage(2.345) == "2.35x"
    assert dash.fmt_coverage(float("inf")) == "no debt payments"
    assert dash.fmt_coverage(float("-inf")) == "no debt payments, cash flow not positive"
    assert dash.fmt_coverage(None) == "n/a"
    assert dash.fmt_coverage(-2.89) == "negative cash flow"
    assert dash.fmt_coverage(4500.0) == "over 100x"


def test_a_figure_outside_its_range_counts_as_missing() -> None:
    ranges = {"avg_age_of_plant": [0, 100]}
    ages = [dash.in_range(pd.Series({"avg_age_of_plant": age}), "avg_age_of_plant", ranges) for age in (12.5, 100, 9_326_697, -3)]
    assert ages[:2] == [12.5, 100] and all(pd.isna(age) for age in ages[2:])


def test_history_table_lists_years_latest_first() -> None:
    years = pd.DataFrame({
        "ccn": ["1", "1"], "file_year": [2023, 2024], "fy_end": pd.to_datetime(["2023-06-30", "2024-06-30"]),
        "operating_margin": [-0.012, 0.034], "debt_service_coverage": [1.5, float("inf")],
        "interest_source": ["booked", "assumed zero"],
    })
    table = dash.history_table(years)
    assert list(table.columns) == ["Year ending", "Operating margin", "Debt coverage", "Interest"]
    assert table["Year ending"].tolist() == ["Jun 2024", "Jun 2023"]
    assert table["Operating margin"].tolist() == ["3.4%", "-1.2%"]
    assert table["Debt coverage"].tolist() == ["no debt payments", "1.50x"]


def test_unusable_years_are_named() -> None:
    years = pd.DataFrame({"fy_end": pd.to_datetime(["2024-06-30", "2023-06-30"]), "file_year": [2024, 2023],
                          "income_statement_unusable": [False, True]})
    assert dash.unusable_years_note(years).startswith("The report for the year ending Jun 2023 is left out")
    assert dash.unusable_years_note(years.head(1)) == ""
    assert dash.unusable_years_note(years.assign(income_statement_unusable=True)) == (
        "The reports for the years ending Jun 2023 and Jun 2024 are left out: their revenue and expenses do not fit together, "
        "compared with this hospital's other years.")


def test_hud_summary_names_the_years_tested() -> None:
    ladder = load_config()["capital_ladder"]
    row = pd.Series({"operating_margin": 0.05, "ebida": 2e6, "existing_debt_service": 1e6, "usable_years": 3,
                     "aggregate_operating_margin": 0.021, "average_debt_service_coverage": 1.8,
                     "recent_positive_margin_years": 3})
    start = "HUD Section 242 looks at 3 years: the aggregate operating margin is 2.1% and "
    assert dash.hud_summary(row, ladder) == start + "cash flow covers debt payments 1.80x on average."
    for coverage, from_totals, text in (
        (float("inf"), False, "it had no debt payments in any year, with positive cash flow every year."),
        (float("inf"), True, "it had no debt payments in any year, with positive total cash flow (cash flow was not "
                             "positive in every year, so the years are added up, not averaged)."),
        (float("-inf"), True, "it had no debt payments in any year, and total cash flow was not positive."),
        (-0.4, True, "total cash flow was negative, so it did not cover debt payments."),
    ):
        row["average_debt_service_coverage"], row["coverage_from_totals"] = coverage, from_totals
        assert dash.hud_summary(row, ladder) == start + text
    two_years = row.copy()
    two_years["usable_years"] = 2
    assert dash.hud_summary(two_years, ladder) == ("HUD Section 242 looks at 3 years; this hospital has 2 usable, "
                                                   "so the HUD/bank rung uses the latest year alone.")


@needs_db
def test_hospital_panel_shows_the_last_three_years() -> None:
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    assert any(md.value == "**Last three years of cost reports**" for md in app.markdown)
    assert any("HUD Section 242 looks at" in caption.value for caption in app.caption)


def test_scenario_table_baseline_is_the_ebida_headroom_starts_from() -> None:
    row = pd.Series({"ebida": 14e6, "recurring_ebida": 10e6, "headroom_baseline": 5e6})
    assert dash.scenario_table(row).iloc[0].tolist() == ["Baseline", "$10.0M", "$5.0M"]


def test_cash_flow_note_gives_both_figures_only_when_capped() -> None:
    row = pd.Series({"ebida": 14e6, "recurring_ebida": 10e6, "excess_non_operating_income": 4e6,
                     "average_non_operating_income": 1e6, "other_income_non_operating": 5e6})
    assert dash.cash_flow_note(row).startswith("The stress test starts from $10.0M, not the full EBIDA of $14.0M.")
    row["excess_non_operating_income"] = 0.0
    assert dash.cash_flow_note(row) == ""


def test_missing_stress_test_names_the_inputs_that_are_missing() -> None:
    row = pd.Series({field: 1.0 for field in stress.INPUTS})
    row["net_patient_revenue"] = row["medicaid_revenue_est"] = float("nan")
    start = "Not available: the cost report has no usable figure for"
    assert dash.missing_inputs_note(row) == f"{start} net patient revenue."  # Medicaid is blank only because of it
    row["net_patient_revenue"], row["salaries"] = 1.0, float("nan")
    assert dash.missing_inputs_note(row) == f"{start} Medicaid revenue or salaries."
    row["shared_balance_sheet"] = True
    assert "balance sheet" not in dash.missing_inputs_note(row)  # no debt figure is missing, so it is not to blame
    row["current_portion_ltd"] = float("nan")
    assert "balance sheet covers several hospitals" in dash.missing_inputs_note(row)


def test_system_note_does_not_call_a_shared_balance_sheet_the_hospitals_own() -> None:
    assert "own books" in dash.system_books_note(pd.Series({"shared_balance_sheet": False}))
    assert "own books" not in dash.system_books_note(pd.Series({"shared_balance_sheet": True}))


@needs_db
def test_every_hospital_without_a_stress_test_is_told_why() -> None:
    stressed = pd.read_csv(ROOT / "reports" / "phase3_stress.csv", dtype={"ccn": str}, low_memory=False)
    has_every_input = stressed[list(stress.INPUTS)].notna().all(axis=1)
    assert (has_every_input == stressed["headroom_stressed"].notna()).all()


def test_plain_dollars_stops_amounts_being_read_as_a_formula() -> None:
    assert dash.plain_dollars("from $1.0M to $2.0M") == "from \\$1.0M to \\$2.0M"


@needs_db
def test_capped_hospital_explains_its_cash_flow() -> None:
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    pick = next(o for o in picker(app, HOSPITAL_PICKER).options if o.endswith("(260141)"))  # capped, independent
    picker(app, HOSPITAL_PICKER).set_value(pick).run()
    assert not app.exception
    assert any(caption.value.startswith("The stress test starts from") for caption in app.caption)
    assert any("at its average over recent years" in box.value for box in app.info)


def test_principal_note_appears_only_when_principal_is_estimated() -> None:
    row = pd.Series({"principal_source": "estimated from debt", "principal_due": 2e6, "existing_debt_service": 5e6})
    assert dash.principal_note(row) == (
        "Debt service includes an estimated $2.0M a year of loan principal. The hospital reports no short-term debt, "
        "so this is estimated from a typical share of its long-term debt.")
    row["principal_source"] = "estimated from interest"
    assert "from the interest it books" in dash.principal_note(row)
    assert "an estimated less than $1K a year" in dash.principal_note(row.replace(2e6, 0.73))
    row["existing_debt_service"] = float("nan")
    assert dash.principal_note(row) == ""  # no debt service figure is shown, so there is nothing to explain
    for source in ("reported", "none", "missing"):
        assert dash.principal_note(pd.Series({"principal_source": source, "principal_due": 2e6,
                                              "existing_debt_service": 5e6})) == ""


@needs_db
def test_hospital_panel_explains_estimated_principal() -> None:
    from streamlit.testing.v1 import AppTest

    matches = pd.read_csv(ROOT / "reports" / "phase4_matches.csv", dtype={"ccn": str}, low_memory=False)
    missouri = matches[(matches["state"] == "MO") & matches["existing_debt_service"].notna()]
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    for source, expected in (("estimated from debt", True), ("estimated from interest", True), ("reported", False)):
        ccn = missouri.loc[missouri["principal_source"] == source, "ccn"].iloc[0]
        pick = next(o for o in picker(app, HOSPITAL_PICKER).options if o.endswith(f"({ccn})"))
        picker(app, HOSPITAL_PICKER).set_value(pick).run()
        assert not app.exception
        assert any("Debt service includes an estimated" in c.value for c in app.caption) is expected


def closed_and_open() -> pd.DataFrame:
    """One closed hospital with a headroom figure, and one open hospital."""
    return pd.DataFrame({
        "primary_match": [matcher.CLOSED, "usda"], "medicare_status": [certification.CLOSED, None],
        "medicare_note": ["CMS ended this Medicare number.", None], "system_member": [True, False],
        "headroom_stressed": [5.0, 5.0], "headroom_stressed_margin": [0.2, 0.2],
    })


def test_a_closed_hospital_is_grey_and_counted_on_its_own() -> None:
    hospitals = closed_and_open()
    assert [dash.dot_color(row, BANDS) for _, row in hospitals.iterrows()] == [dash.NO_DATA_COLOR, dash.BAND_COLORS[3]]
    counts = dash.headline_counts(hospitals)
    assert (counts["Positive under stress"], counts[dash.CLOSED_TILE], counts["Cannot assess"]) == (1, 1, 0)
    assert counts["In a health system"] == 0  # the only member is the closed hospital
    parts = ["Positive under stress", "Negative under stress", "Cannot assess", dash.CLOSED_TILE]
    assert sum(counts[p] for p in parts) == counts["Hospitals"]


def test_status_notice_covers_closed_and_changed_hospitals_only() -> None:
    closed, still_open = (row for _, row in closed_and_open().iterrows())
    assert matcher.CLOSED_LABEL in dash.status_notice(closed)
    assert dash.status_notice(still_open) == ""
    changed = pd.Series({"medicare_status": certification.CHANGED, "medicare_note": "Now 671302."})
    assert dash.status_notice(changed) == "Now 671302."


def test_older_report_notice_is_blank_for_hospitals_on_their_latest_report() -> None:
    assert dash.older_report_notice(pd.Series({"older_report_note": "From 2023."})) == "From 2023."
    assert dash.older_report_notice(pd.Series({"older_report_note": None})) == ""
    assert dash.older_report_notice(pd.Series({"ccn": "000001"})) == ""


@needs_db
@pytest.mark.parametrize("kind", [fallback.USED, fallback.HELD_BACK])
def test_an_older_report_is_announced_on_the_hospital_page(kind: str) -> None:
    from streamlit.testing.v1 import AppTest

    with duckdb.connect(str(ROOT / load_config()["data"]["db_path"]), read_only=True) as con:
        found = con.execute("SELECT state, hospital_name, ccn, older_report_note, fy_end FROM matches WHERE older_report = ? "
                            "AND primary_match <> 'system_level' ORDER BY ccn LIMIT 1", [kind]).fetchone()
    if found is None:
        pytest.skip(f"no hospital {kind}")
    state, name, ccn, note, fy_end = found
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    next(box for box in app.sidebar.selectbox if box.label == "State").set_value(state).run()
    picker(app, HOSPITAL_PICKER).set_value(f"{pd.Series([name]).str.title()[0]} ({ccn})").run()
    assert not app.exception
    assert any(box.value == note for box in app.warning)
    assert any(f"fiscal year ending {fy_end:%b %Y}" in caption.value for caption in app.caption)
    assert any("could borrow" in text.value for text in app.markdown) is (kind == fallback.USED)


def test_old_number_note_names_the_years_filed_under_it() -> None:
    years = pd.DataFrame({"ccn": ["B"] * 3, "filed_ccn": ["B", "A", "A"], "file_year": [2024, 2023, 2022],
                          "fy_end": pd.to_datetime(["2024-12-31", "2023-12-31", "2022-12-31"])})
    note = dash.old_number_note(years)
    assert "number, A:" in note and "Dec 2022 and Dec 2023" in note and "2024" not in note
    assert dash.old_number_note(years.head(1)) == ""


@needs_db
def test_a_closed_hospital_page_shows_the_notice_and_no_loan_sizes() -> None:
    from streamlit.testing.v1 import AppTest

    with duckdb.connect(str(ROOT / load_config()["data"]["db_path"]), read_only=True) as con:
        found = con.execute("SELECT state, hospital_name, ccn FROM matches WHERE primary_match = ? "
                            "AND headroom_stressed IS NOT NULL ORDER BY ccn LIMIT 1", [matcher.CLOSED]).fetchone()
    if found is None:
        pytest.skip("no closed hospital with headroom figures")
    state, name, ccn = found
    app = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    next(box for box in app.sidebar.selectbox if box.label == "State").set_value(state).run()
    label = f"{pd.Series([name]).str.title()[0]} ({ccn})"
    picker(app, HOSPITAL_PICKER).set_value(label).run()
    assert not app.exception
    assert any(matcher.CLOSED_LABEL in box.value for box in app.warning)
    assert not any("could borrow" in text.value for text in app.markdown)
