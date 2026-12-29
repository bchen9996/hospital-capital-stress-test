"""Tests for the data-preparation rules that feed the metric formulas."""

import runpy
from pathlib import Path

import pandas as pd
import pytest

from hcap import history, prepare, systems


def s(*values: float | None) -> pd.Series:
    return pd.Series(values, dtype="float64")


def test_select_reports_takes_the_latest_one_that_is_long_enough() -> None:
    df = pd.DataFrame({
        "ccn": ["1", "2", "3", "3", "4", "5", "5"],
        "fy_end": pd.to_datetime(["2024-12-31", "2024-06-30", "2024-03-31", "2025-03-31", "2024-02-12", "2024-06-30", "2024-08-12"]),
        "period_days": [365, 366, 274, 365, 43, 364, 43],
    })
    out = prepare.select_reports(df, 180)
    # the first report of 3 is superseded. 4 has only a 43-day one, and 5 keeps its full year although a 43-day one follows.
    assert out[["ccn", "period_days"]].values.tolist() == [["1", 365], ["2", 366], ["3", 365], ["5", 364]]


def test_keep_facility_types_drops_excluded_hospitals_but_names_those_that_shared() -> None:
    df = pd.DataFrame({
        "ccn": ["1", "2", "3", "4"], "hospital_name": ["MAIN", "MIND", "OTHER MIND", "RURAL"],
        "ccn_facility_type": ["STH", "PH", "PH", "CAH"], "balance_sheet_group": pd.array([0, 0, pd.NA, pd.NA], "Int64")})
    out = prepare.keep_facility_types(df, ["STH", "CAH"])
    assert out["ccn"].tolist() == ["1", "4"] and out.index.tolist() == [0, 1]
    assert out["excluded_sharers"].iloc[0] == "MIND (PH)" and pd.isna(out["excluded_sharers"].iloc[1])


def test_interest_adds_the_two_booked_sources() -> None:
    out = prepare.interest_expense(s(100, None, None), s(None, 40, None))
    assert out.iloc[:2].tolist() == [100, 40]
    assert pd.isna(out.iloc[2])  # nothing reported stays missing, not zero


def test_interest_negative_is_unusable() -> None:
    assert prepare.interest_expense(s(None), s(-500)).isna().all()


def test_estimate_interest_only_fills_missing_with_positive_debt() -> None:
    interest = s(300, None, None, None, None)
    debt = s(1000, 2000, 0, None, -50)
    out = prepare.estimate_interest_from_debt(interest, debt, 0.05)
    assert out.iloc[0] == 300           # booked interest is never replaced
    assert out.iloc[1] == 100           # 2000 x 5%
    assert out.iloc[2:].isna().all()    # zero, unknown or negative debt: nothing to estimate from


def test_interest_source_records_which_rule_applied() -> None:
    booked = s(10, None, None, None)
    after_zero = s(10, 0, None, None)
    final = s(10, 0, 5, None)
    assert prepare.interest_source(booked, after_zero, final).tolist() == [
        "booked", "assumed zero", "estimated", "missing"]


def test_long_term_debt_sums_three_lines() -> None:
    assert prepare.long_term_debt(s(10), s(20), s(5)).tolist() == [35]


def test_long_term_debt_missing_if_any_component_negative_or_blank() -> None:
    out = prepare.long_term_debt(s(10, 10), s(20, None), s(-500, 5))
    assert out.isna().all()


def test_annualize_scales_only_partial_years() -> None:
    row = {c: [100.0, 100.0] for c in prepare.FLOW_FIELDS}
    df = pd.DataFrame({**row, "period_days": [365, 73], "is_full_year": [True, False], "cash": [7.0, 7.0]})
    out = prepare.annualize(df, 365)
    # 73 days is one fifth of a year, so 100 becomes 500; the full-year row and cash are untouched
    assert out["net_income"].tolist() == pytest.approx([100, 500])
    assert out["cash"].tolist() == [7, 7]
    assert out["annualized"].tolist() == [False, True]


def test_patient_revenue_of_zero_or_less_becomes_missing() -> None:
    out = prepare.drop_unusable_revenue(pd.DataFrame({"net_patient_revenue": [-5.0, 0.0, 5.0, None]}))
    assert out["net_patient_revenue"].isna().tolist() == [True, True, False, True]
    assert out.loc[2, "net_patient_revenue"] == 5.0
    # a figure that was never filed is missing already, so it is not called a bad filing
    assert out["patient_revenue_unusable"].tolist() == [True, True, False, False]


def test_every_year_is_cleaned_of_unusable_patient_revenue() -> None:
    # clean_year runs on the latest file and on each earlier one
    script = Path(__file__).parents[1] / "scripts" / "phase2.py"
    clean_year = runpy.run_path(str(script))["clean_year"]
    reports = pd.DataFrame({
        **{c: [100.0, 100.0] for c in prepare.FLOW_FIELDS}, "ccn": ["000001", "000002"], "hospital_name": ["A", "B"],
        "ccn_facility_type": ["STH", "STH"], "fy_end": pd.Timestamp("2024-12-31"), "period_days": [365, 365],
        "is_full_year": [True, True]}).assign(net_patient_revenue=[-7.0, 7.0])
    out = clean_year(reports, {"facility_types": ["STH"], "min_period_days": 180},
                     {"blank_lines_are_zero_when_statement_filed": False, "days_in_year": 365,
                      "shared_balance_sheet_is_missing": False})
    assert out["net_patient_revenue"].isna().tolist() == [True, False]


def _report(net_patient_revenue: float | None) -> pd.DataFrame:
    """One complete, ordinary cost report with the given net patient revenue."""
    return pd.DataFrame([{
        **{c: 0.0 for c in [*prepare.BALANCE_SHEET_LINES, *prepare.INCOME_LINES]},
        **{c: 100.0 for c in ("total_patient_revenue", "operating_expense", "net_income", "depreciation", "salaries",
                              "medicaid_net_revenue", "interest_ws_a", "interest_a7_booked", "total_assets",
                              "total_fund_balances", "accumulated_depreciation", "days_medicaid", "days_medicare",
                              "days_total")},
        "net_patient_revenue": net_patient_revenue, "annualized": False, "values_from_hcris": False,
        "total_fixed_assets": 100.0, "shared_balance_sheet": False, "income_statement_unusable": False,
    }])


@pytest.mark.parametrize("revenue, flagged", [(-5.0, True), (0.0, True), (200.0, False), (None, False)])
def test_unusable_patient_revenue_is_flagged_and_leaves_no_margin(revenue: float | None, flagged: bool) -> None:
    df = prepare.drop_unusable_revenue(_report(revenue).astype({"net_patient_revenue": "float64"}))
    out = prepare.compute_metrics(df, ["operating"], 365, True).iloc[0]
    assert ("net patient revenue zero or negative as filed" in out["flags"]) is flagged
    assert pd.isna(out["operating_margin"]) == (revenue != 200.0)


def test_fill_blank_lines_only_when_statement_was_filed() -> None:
    blank = {c: [None, None] for c in [*prepare.BALANCE_SHEET_LINES, *prepare.INCOME_LINES]}
    df = pd.DataFrame({**blank, "total_assets": [500.0, None], "net_income": [None, 9.0]}).astype("float64")
    out = prepare.fill_blank_lines(df)
    assert out.loc[0, "cash"] == 0 and pd.isna(out.loc[1, "cash"])
    assert pd.isna(out.loc[0, "other_expenses"]) and out.loc[1, "other_expenses"] == 0


def _interest_frame(ws_a: list, a7: list, mortgage: list) -> pd.DataFrame:
    """Raw cost report columns for the interest-rate median: interest on two worksheets, debt on three lines."""
    n = len(ws_a)
    return pd.DataFrame({
        "interest_ws_a": ws_a, "interest_a7_booked": a7,
        "mortgage_payable": mortgage, "notes_payable": [0.0] * n, "unsecured_loans": [0.0] * n,
    }, dtype="float64")


def test_median_reported_rate_uses_only_hospitals_reporting_both() -> None:
    df = _interest_frame(
        ws_a=[40, 60, 100, 0, 50, None],
        a7=[None, None, None, None, None, None],
        mortgage=[1000, 1000, 1000, 1000, 0, 1000],
    )
    rate, used = prepare.median_reported_rate(df)
    # usable: 4%, 6%, 10% ; skipped: zero interest, zero debt, no interest
    assert used == 3 and rate == pytest.approx(0.06)


def test_median_reported_rate_needs_at_least_one_hospital() -> None:
    with pytest.raises(ValueError):
        prepare.median_reported_rate(_interest_frame([0.0], [None], [1000.0]))


def test_resolve_interest_rate_from_data_or_a_number() -> None:
    df = _interest_frame([40, 60], [None, None], [1000, 1000])
    rate, note = prepare.resolve_interest_rate("median_reported", df)
    assert rate == pytest.approx(0.05) and "2 hospitals" in note
    rate, note = prepare.resolve_interest_rate(0.07, df)
    assert rate == 0.07 and "config.yaml" in note
    with pytest.raises(ValueError):
        prepare.resolve_interest_rate("five percent", df)


def income(**overrides: object) -> pd.DataFrame:
    base = {"net_patient_revenue": 100.0, "other_income_operating": 20.0, "other_income_government": 7.0,
            "other_income_non_operating": 5.0}
    return pd.DataFrame([{**base, **overrides}])


@pytest.mark.parametrize("counted, revenue, left_out", [
    ([], 100, 7), (["operating"], 120, 7), (["operating", "government"], 127, 0),
    (["operating", "government", "non_operating"], 132, 0)])
def test_operating_revenue_adds_only_the_counted_kinds(counted: list[str], revenue: float, left_out: float) -> None:
    assert prepare.operating_revenue(income(), counted).tolist() == [revenue]
    assert prepare.uncounted_government_income(income(), counted).tolist() == [left_out]


def test_report_without_itemised_income_keeps_patient_revenue_only() -> None:
    blank = income(other_income_operating=None, other_income_government=None, other_income_non_operating=None)
    assert prepare.operating_revenue(blank.astype("float64"), ["operating"]).tolist() == [100]


def _with_other_expenses(**overrides: object) -> pd.DataFrame:
    """Revenue of 200 plus 300 of nursing home income, whose cost of 290 is on the other-expenses line."""
    return _report(200.0).assign(**{"other_income": 300.0, "other_income_operating": 300.0, "other_expenses": 294.0,
                                    "other_expenses_operating": 290.0, "other_expenses_non_operating": 4.0,
                                    "patient_revenue_unusable": False, **overrides})


def test_operating_other_expenses_lower_the_margin_and_nothing_else() -> None:
    kwargs = {"counted_other_income": ["operating"], "days_in_year": 365, "zero_interest_when_no_debt": True}
    off = prepare.compute_metrics(_with_other_expenses(), **kwargs).iloc[0]
    on = prepare.compute_metrics(_with_other_expenses(), **kwargs, count_other_expenses=True).iloc[0]
    assert off["operating_margin"] == pytest.approx(400 / 500) and on["operating_margin"] == pytest.approx(110 / 500)
    assert set(off.index[off.astype(str) != on.astype(str)]) == {"margin_expenses", "operating_margin"}


def test_other_expenses_are_left_out_when_the_lines_miss_the_total_or_their_income_does_not_count() -> None:
    unexplained = _with_other_expenses(other_expenses=500.0)
    assert prepare.margin_expenses(unexplained, ["operating"], True).tolist() == [100]
    out = prepare.compute_metrics(unexplained, ["operating"], 365, True, count_other_expenses=True)
    assert "other expenses not itemised" in out["flags"].iloc[0]
    assert "other expenses" not in prepare.compute_metrics(
        _with_other_expenses(), ["operating"], 365, True, count_other_expenses=True)["flags"].iloc[0]
    assert prepare.margin_expenses(_with_other_expenses(), [], True).tolist() == [100]  # patient revenue only


def test_other_expenses_are_scaled_to_a_full_year() -> None:
    half = _with_other_expenses(is_full_year=False, period_days=73)
    assert prepare.annualize(half, 365)["other_expenses_operating"].tolist() == [290 * 5]


def test_unknown_kind_of_other_income_is_refused() -> None:
    with pytest.raises(ValueError, match="unknown kinds"):
        prepare.operating_revenue(income(), ["operatng"])


def test_non_operating_income_is_capped_at_the_average_and_never_raised() -> None:
    latest, average = s(120, 40, -10, 50, 30), s(50, 50, 20, None, -20)
    # above the average, below it, a loss below it, no average to compare with, average is a loss
    assert prepare.excess_non_operating_income(latest, average).tolist() == [70, 0, 0, 0, 50]


def test_cap_adds_recurring_ebida_and_says_what_it_did() -> None:
    df = pd.DataFrame({"ccn": ["A", "B", "C", "D"], "flags": ["", "", "negative cash", ""], "ebida": [100.0] * 4,
                       "other_income_non_operating": [60.0, 10.0, 60.0, 0.0]})
    average = pd.Series({"A": 20.0, "B": 20.0})
    out = prepare.cap_non_operating_income(df, average, 3).set_index("ccn")
    assert out["recurring_ebida"].tolist() == [60.0, 100.0, 100.0, 100.0]
    assert out["ebida"].tolist() == [100.0] * 4
    assert out.loc["A", "flags"] == "non-operating income capped at its 3-year average in headroom"
    assert out.loc["C", "flags"] == "negative cash; non-operating income not capped (fewer than 3 years)"
    assert out.loc["B", "flags"] == "" and out.loc["D", "flags"] == ""


def test_cap_can_be_turned_off() -> None:
    df = pd.DataFrame({"ccn": ["A"], "flags": [""], "ebida": [100.0], "other_income_non_operating": [60.0]})
    out = prepare.cap_non_operating_income(df, None, 0).iloc[0]
    assert out["recurring_ebida"] == 100.0 and out["flags"] == ""


def test_agreeing_pairs_allow_for_rounding_and_skip_small_blank_and_zero_amounts() -> None:
    assert prepare.agreeing_pairs(s(5000, 7000, 5002), 1000, 2) == [(0, 2)]
    assert prepare.agreeing_pairs(s(5000, 5003), 1000, 2) == []
    assert prepare.agreeing_pairs(s(-5000, -5001, 5000), 1000, 2) == [(0, 1)]  # the sign has to agree too
    assert prepare.agreeing_pairs(s(1, 1, 0, 0, None, None, 999, 999), 1000, 2) == []
    assert prepare.agreeing_pairs(s(1000, 1000), 1000, 0) == [(0, 1)]
    assert sorted(prepare.agreeing_pairs(s(5000, 5001, 5002), 1000, 2)) == [(0, 1), (0, 2), (1, 2)]


def test_large_amounts_may_differ_by_a_share_instead_of_a_few_dollars() -> None:
    # Advocate Christ's copy of its group's balance sheet is $1,000 off on each line.
    group, copy = 37_900_000_000, 37_900_001_000
    assert prepare.agreeing_pairs(s(group, copy), 1_000_000, 2) == []
    assert prepare.agreeing_pairs(s(group, copy), 1_000_000, 2, 1e-6) == [(0, 1)]
    assert prepare.agreeing_pairs(s(5_000_000, 5_000_006), 1_000_000, 2, 1e-6) == []  # a millionth of it is only $5
    assert prepare.agreeing_pairs(s(1_500_000, 1_500_002), 1_000_000, 2, 1e-6) == [(0, 1)]  # $2 is still allowed below that


def _sheets(**lines: list[float]) -> pd.DataFrame:
    """Balance sheets with the given lines; every other line is zero."""
    count = len(next(iter(lines.values())))
    return pd.DataFrame({**{c: [0.0] * count for c in prepare.COMPARED_FIGURES}, **lines}).astype("float64")


def _groups(df: pd.DataFrame) -> list[int | None]:
    """balance_sheet_groups with two figures of at least 1,000 needed and 2 of rounding allowed."""
    return [None if pd.isna(g) else int(g) for g in prepare.balance_sheet_groups(df, 2, 1000, 2)]


def test_one_agreeing_figure_is_not_a_shared_balance_sheet_but_two_are() -> None:
    assert _groups(_sheets(total_assets=[9000, 9000], cash=[2000, 3000])) == [None, None]
    assert _groups(_sheets(total_assets=[9000, 9001], cash=[2000, 2000])) == [0, 0]
    # the totals can differ widely, as they do for one Sutter campus
    assert _groups(_sheets(total_assets=[9000, 5000], cash=[2000, 2000], total_fund_balances=[4000, 4002])) == [0, 0]
    # agreeing amounts have to be on the same line
    assert _groups(_sheets(total_assets=[9000, 8000], cash=[2000, 3000], notes_payable=[3000, 2000])) == [None, None]


@pytest.mark.parametrize("line", [c for c in prepare.COMPARED_FIGURES if c != "cash"])
def test_every_compared_figure_counts(line: str) -> None:
    assert _groups(_sheets(cash=[2000, 2000], **{line: [7000, 7001]})) == [0, 0]


def test_the_figures_compared_are_total_assets_and_every_shared_line() -> None:
    assert len(prepare.COMPARED_FIGURES) == 11 == len({"total_assets", *prepare.SHARED_LINES})


def test_placeholder_balance_sheets_are_not_shared() -> None:
    # three Oklahoma hospitals typed $1 for total assets, cash and net assets
    assert _groups(_sheets(total_assets=[1, 1, 1], cash=[1, 1, 1], total_fund_balances=[1, 1, 1])) == [None] * 3


@pytest.mark.parametrize("order", [[0, 1, 2, 3, 4, 5], [2, 0, 5, 4, 1, 3], [5, 4, 3, 2, 1, 0]])
def test_hospitals_linked_through_a_third_are_one_group_in_any_order(order: list[int]) -> None:
    # 0 and 2 agree on nothing themselves, but both agree with 1. Hospitals 3 and 4 are a second group.
    df = _sheets(total_assets=[9000, 9000, 8000, 6000, 6000, 7000], cash=[2000, 2000, 3000, 5000, 5000, 5000],
                 notes_payable=[0, 4000, 4000, 0, 0, 0], total_fixed_assets=[0, 5000, 5000, 0, 0, 0])
    groups = dict(zip(order, _groups(df.iloc[order].reset_index(drop=True))))
    assert groups[0] == groups[1] == groups[2] and groups[0] is not None
    assert groups[3] == groups[4] and groups[3] is not None and groups[3] != groups[0]
    assert groups[5] is None


def _campuses(**overrides: object) -> pd.DataFrame:
    """Two campuses that filed one balance sheet, then an unrelated hospital with the same debt."""
    df = pd.concat([_report(200.0)] * 3, ignore_index=True).assign(
        total_assets=[9000.0, 9001.0, 9500.0], total_fixed_assets=[3000.0, 3000.0, 4000.0], notes_payable=1000.0,
        patient_revenue_unusable=False)
    return df.assign(**overrides)


def _drop_shared(df: pd.DataFrame) -> pd.DataFrame:
    """drop_shared_balance_sheet with settings that suit the small amounts used here."""
    return prepare.drop_shared_balance_sheet(df, min_figures=2, smallest=1000, rounding=2)


def test_shared_lines_become_missing_but_a_shared_zero_stays_zero() -> None:
    out = _drop_shared(_campuses())
    assert out["shared_balance_sheet"].tolist() == [True, True, False]
    assert out["mortgage_payable"].tolist() == [0, 0, 0]
    assert out["net_income"].tolist() == [100, 100, 100]  # the income statement is left alone


def test_a_zero_is_not_trusted_when_another_copy_shows_an_amount() -> None:
    # Harrington Memorial shows $2.1M of notes and HealthAlliance-Clinton none, on one balance sheet
    out = _drop_shared(_campuses(notes_payable=[700.0, 0.0, 0.0], unsecured_loans=[None, 0.0, 0.0]))
    assert out["notes_payable"].isna().tolist() == [True, True, False]
    # a blank is not an amount, so the zero beside it stays
    assert out["unsecured_loans"].isna().tolist() == [True, False, False]


@pytest.mark.parametrize("amount", [5000.0, -5000.0])
def test_every_shared_balance_sheet_line_is_dropped(amount: float) -> None:
    lines = {col: [amount, amount, 3 * amount] for col in prepare.SHARED_LINES}
    out = _drop_shared(_campuses(**lines))
    for col in prepare.SHARED_LINES:
        assert out[col].isna().tolist() == [True, True, False], col
    for col in ("cash", "temp_investments", "notes_loans_short_term", "mortgage_payable", "notes_payable",
                "unsecured_loans", "total_fixed_assets", "accumulated_depreciation", "total_fund_balances"):
        assert col in prepare.SHARED_LINES


def test_interest_is_not_estimated_from_shared_debt_but_booked_interest_is_kept() -> None:
    df = _campuses(interest_ws_a=[None, 7.0, None], interest_a7_booked=float("nan")).astype({"interest_ws_a": "float64"})
    out = prepare.compute_metrics(_drop_shared(df), ["operating"], 365, True, 0.05)
    assert out["interest_source"].tolist() == ["missing", "booked", "estimated"]
    assert out["interest_expense"].tolist()[1:] == [7, 50]


def test_shared_balance_sheet_with_no_debt_still_means_no_interest() -> None:
    df = _campuses(notes_payable=0.0, interest_ws_a=float("nan"), interest_a7_booked=float("nan"))
    out = prepare.compute_metrics(_drop_shared(df), ["operating"], 365, True, 0.05)
    assert (out["interest_source"] == "assumed zero").all() and (out["existing_debt_service"] == 0).all()
    assert out["flags"].str.contains("none reported, no debt on balance sheet").all()
    absent = prepare.compute_metrics(_drop_shared(df).assign(hcris_matched=False), ["operating"], 365, True, 0.05)
    assert absent["flags"].str.contains("raw report not available, no debt on balance sheet").all()
    assert not absent["flags"].str.contains("none reported, no debt").any()


def test_the_earlier_of_two_long_reports_in_a_file_is_found() -> None:
    df = pd.DataFrame({"ccn": ["1", "1", "1", "2"], "period_days": [182, 365, 60, 365],
                       "fy_end": pd.to_datetime(["2024-06-30", "2025-06-30", "2023-12-31", "2024-12-31"])})
    assert prepare.earlier_reports(df, 180)["fy_end"].tolist() == [pd.Timestamp("2024-06-30")]
    assert prepare.select_reports(df, 180)["fy_end"].tolist() == [pd.Timestamp("2025-06-30"), pd.Timestamp("2024-12-31")]


def test_shared_balance_sheet_has_one_flag_of_its_own() -> None:
    out = prepare.compute_metrics(_drop_shared(_campuses()), ["operating"], 365, True)
    flag = "balance sheet is shared with other hospitals, treated as missing"
    assert [flags.count(flag) for flags in out["flags"]] == [1, 1, 0]
    assert not out["flags"].str.contains("negative component").any()


def test_every_year_drops_shared_balance_sheets_only_when_told_to() -> None:
    script = Path(__file__).parents[1] / "scripts" / "phase2.py"
    clean_year = runpy.run_path(str(script))["clean_year"]
    reports = _campuses().assign(ccn=["1", "2", "3"], hospital_name=["A", "B", "C"], ccn_facility_type="STH",
                                 fy_end=pd.Timestamp("2024-12-31"), period_days=365, is_full_year=True)
    for column in prepare.FLOW_FIELDS:
        reports[column] = reports.get(column, 0.0)
    for on, expected in ((True, [True, True, False]), (False, [False] * 3)):
        out = clean_year(reports, {"facility_types": ["STH"], "min_period_days": 180},
                         {"blank_lines_are_zero_when_statement_filed": True, "days_in_year": 365,
                          "shared_balance_sheet_is_missing": on, "shared_balance_sheet_min_figures": 2,
                          "shared_balance_sheet_smallest_figure": 1000, "shared_balance_sheet_rounding": 2,
                          "shared_balance_sheet_rounding_share": 0})
        assert out["notes_payable"].isna().tolist() == expected == out["shared_balance_sheet"].tolist()


def test_balance_sheet_shared_with_an_excluded_hospital_is_caught_without_making_a_system() -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    reports = _campuses().assign(
        ccn=["1", "2", "3"], hospital_name=["MAIN", "MIND", "C"], state="GA", home_office_name=None,
        home_office_chain=None, ccn_facility_type=["STH", "PH", "STH"], fy_end=pd.Timestamp("2024-12-31"),
        period_days=365, is_full_year=True)
    for column in prepare.FLOW_FIELDS:
        reports[column] = reports.get(column, 0.0)
    cleaned = phase2["clean_year"](
        reports, {"facility_types": ["STH"], "min_period_days": 180},
        {"blank_lines_are_zero_when_statement_filed": True, "days_in_year": 365,
         "shared_balance_sheet_is_missing": True, "shared_balance_sheet_min_figures": 2,
         "shared_balance_sheet_smallest_figure": 1000, "shared_balance_sheet_rounding": 2,
         "shared_balance_sheet_rounding_share": 0})
    assert cleaned["ccn"].tolist() == ["1", "3"] and cleaned["notes_payable"].isna().tolist() == [True, False]
    out = phase2["with_systems"](cleaned, {"chain_aliases": {}, "name_aliases": {}, "ignore_names": [],
                                           "min_hospitals": 2, "use_ownership_records": False,
                                           "confirmed_members": {}, "not_members": {},
                                           "wrong_chain_numbers": {}}, pd.DataFrame())
    assert not out["system_member"].any()
    table = systems.shared_balance_sheet_table(out)
    assert table[["system_name", "also_filed_by_excluded_hospital"]].values.tolist() == [["(independent)", "MIND (PH)"]]


def test_phase2_joins_shared_balance_sheets_into_systems_and_reports_it() -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    hospitals = _drop_shared(_campuses()).assign(
        ccn=["1", "2", "3"], hospital_name=["A", "B", "C"], home_office_name=[None, None, "SOLO"], home_office_chain=None)
    sys_cfg = {"chain_aliases": {}, "name_aliases": {}, "ignore_names": [], "min_hospitals": 2,
               "use_ownership_records": False, "confirmed_members": {}, "not_members": {}, "wrong_chain_numbers": {}}
    out = phase2["with_systems"](hospitals, sys_cfg, pd.DataFrame())
    assert out["system_member"].tolist() == [True, True, False]
    assert out["system_source"].tolist()[:2] == ["shared balance sheet"] * 2
    # the matcher's reason and the dashboard's notes read these two columns
    assert {"system_source", "shared_balance_sheet"} <= set(phase2["OUTPUT"])


def test_phase2_uses_ownership_records_only_when_told_to() -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    hospitals = _campuses().assign(ccn=["1", "2", "3"], hospital_name=["A", "B", "C"], home_office_name=None,
                                   home_office_chain=None, shared_balance_sheet=False, balance_sheet_group=pd.NA)
    owners = pd.DataFrame({"ccn": ["1", "2"], "owner_id": "p", "owner_name": "PARENT INC", "relation": "owner",
                           "ownership_percent": 100.0})
    sys_cfg = {"chain_aliases": {}, "name_aliases": {}, "ignore_names": [], "min_hospitals": 2,
               "min_ownership_percent": 50, "confirmed_members": {"3": "By Hand"},
               "not_members": {}, "wrong_chain_numbers": {}}
    on = phase2["with_systems"](hospitals, {**sys_cfg, "use_ownership_records": True}, owners)
    off = phase2["with_systems"](hospitals, {**sys_cfg, "use_ownership_records": False}, owners)
    assert on["system_name"].tolist() == ["PARENT INC", "PARENT INC", "By Hand"]
    assert off["system_member"].tolist() == [False, False, True] and off["linking_owner"].isna().all()
    # PARENT INC is no parent of hospital 1, which leaves hospital 2 as its only one
    rejected = phase2["with_systems"](
        hospitals, {**sys_cfg, "use_ownership_records": True, "not_members": {"1": "management only"}}, owners)
    assert rejected["system_member"].tolist() == [False, False, True]


def test_a_hospital_that_is_not_a_member_still_joins_through_a_shared_balance_sheet() -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    hospitals = _drop_shared(_campuses()).assign(ccn=["1", "2", "3"], hospital_name=["A", "B", "C"], state="GA",
                                                 home_office_name="ACME", home_office_chain=None)
    not_members = {"1": "management only", "3": "left in 2023"}
    out = phase2["with_systems"](hospitals, {
        "chain_aliases": {}, "name_aliases": {}, "ignore_names": [], "min_hospitals": 2,
        "use_ownership_records": False, "confirmed_members": {}, "not_members": not_members,
        "wrong_chain_numbers": {}}, pd.DataFrame())
    assert out["system_source"].tolist()[:2] == ["shared balance sheet"] * 2 and not out["system_member"].iloc[2]
    table = systems.rejected_members_table(out, not_members)
    assert table["why it is not a parent"].tolist() == ["management only", "left in 2023"]
    assert table["home office filed"].tolist() == ["ACME"] * 2 and table["system now"].iloc[1] == "(independent)"


def test_phase2_still_runs_with_the_shared_balance_sheet_rule_off() -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    reports = _campuses().assign(
        ccn=["1", "2", "3"], hospital_name=["A", "B", "C"], state="GA", home_office_name=[None, None, "SOLO"],
        home_office_chain=None,
        ccn_facility_type="STH", fy_end=pd.Timestamp("2024-12-31"), period_days=365, is_full_year=True)
    for column in prepare.FLOW_FIELDS:
        reports[column] = reports.get(column, 0.0)
    cleaned = phase2["clean_year"](reports, {"facility_types": ["STH"], "min_period_days": 180},
                                   {"blank_lines_are_zero_when_statement_filed": True, "days_in_year": 365,
                                    "shared_balance_sheet_is_missing": False})
    out = phase2["with_systems"](cleaned, {"chain_aliases": {}, "name_aliases": {}, "ignore_names": [],
                                           "min_hospitals": 2, "use_ownership_records": False,
                                           "confirmed_members": {}, "not_members": {},
                                           "wrong_chain_numbers": {}}, pd.DataFrame())
    assert not out["system_member"].any() and out["system_source"].isna().all()
    assert systems.shared_balance_sheet_table(out).empty


def test_principal_is_estimated_only_where_none_is_reported() -> None:
    # share 4%, interest rate 5%
    reported = s(7, 0, 0, 0, None, 0, 0)
    debt = s(1000, 1000, 0, None, 1000, 0, 0)
    interest = s(50, 50, 50, 50, 50, 0, None)
    due, source = prepare.estimate_principal(reported, debt, interest, 0.04, 0.05)
    assert source.tolist() == ["reported", "estimated from debt", "estimated from interest", "estimated from interest",
                               "missing", "none", "none"]
    # 1000 x 4% = 40; interest 50 / 5% = 1000 of debt, so also 40
    assert due.iloc[:4].tolist() == pytest.approx([7, 40, 40, 40])
    assert pd.isna(due.iloc[4]) and due.iloc[5:].tolist() == [0, 0]


def test_principal_estimate_can_be_turned_off_in_whole_or_in_part() -> None:
    reported, debt, interest = s(0, 0), s(1000, 0), s(50, 50)
    due, source = prepare.estimate_principal(reported, debt, interest, None, 0.05)
    assert due.tolist() == [0, 0] and source.tolist() == ["none", "none"]
    due, source = prepare.estimate_principal(reported, debt, interest, 0.04, None)
    assert due.tolist() == [40, 0] and source.tolist() == ["estimated from debt", "none"]


def test_debt_too_small_to_explain_the_interest_is_not_used_for_principal() -> None:
    # share 4%, interest rate 5%, cutoff 25%: interest of 26 on 100 of debt is too much, 25 is not
    reported, debt, interest = s(0, 0, 7, 0), s(100, 100, 100, 100), s(26, 25, 26, None)
    due, source = prepare.estimate_principal(reported, debt, interest, 0.04, 0.05, 0.25)
    assert source.tolist() == ["estimated from interest", "estimated from debt", "reported", "estimated from debt"]
    assert due.tolist() == pytest.approx([20.8, 4, 7, 4])  # 26 / 5% x 4% = 20.8
    # With the interest route off, the debt figure is all there is.
    due, source = prepare.estimate_principal(reported, debt, interest, 0.04, None, 0.25)
    assert due.iloc[0] == 4 and source.iloc[0] == "estimated from debt"


@pytest.mark.parametrize("lines, principal, flag", [
    ({"notes_payable": 1000.0}, 40.0, "estimated from long-term debt (none reported)"),
    ({"notes_payable": 700.0}, 160.0, "estimated from booked interest (no usable debt figure)"),  # interest is 29% of it
    ({}, 160.0, "estimated from booked interest (no usable debt figure)"),       # interest 200 / 5% x 4%
    ({"notes_payable": -5.0}, 160.0, "estimated from booked interest (no usable debt figure)"),
    ({"notes_payable": 1000.0, "notes_loans_short_term": 9.0}, 9.0, None),
    ({"interest_ws_a": None, "interest_a7_booked": None}, 0.0, None),
])
def test_estimated_principal_reaches_debt_service_and_is_flagged(
    lines: dict[str, float | None], principal: float, flag: str | None
) -> None:
    df = _report(200.0).assign(patient_revenue_unusable=False, **lines)
    df = df.astype({"interest_ws_a": "float64", "interest_a7_booked": "float64"})
    out = prepare.compute_metrics(df, ["operating"], 365, True, 0.05, 0.04, 0.25).iloc[0]
    assert out["principal_due"] == pytest.approx(principal)
    assert out["existing_debt_service"] == pytest.approx(out["interest_expense"] + principal)
    assert out["flags"].count("loan principal estimated") == (flag is not None)
    assert flag is None or f"loan principal {flag}" in out["flags"]


def test_negative_or_shared_short_term_notes_leave_principal_missing() -> None:
    negative = _report(200.0).assign(patient_revenue_unusable=False, notes_payable=1000.0, notes_loans_short_term=-1.0)
    out = prepare.compute_metrics(negative, ["operating"], 365, True, 0.05, 0.04).iloc[0]
    assert out["principal_source"] == "missing" and pd.isna(out["existing_debt_service"])
    shared = _drop_shared(_campuses(notes_loans_short_term=9.0))
    out = prepare.compute_metrics(shared, ["operating"], 365, True, 0.05, 0.04)
    assert out["principal_source"].tolist() == ["missing", "missing", "reported"]


def test_phase2_applies_one_principal_share_to_every_year() -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    m = {"estimate_missing_principal": True, "estimated_principal_share": 0.04, "counted_other_income": ["operating"],
         "days_in_year": 365, "assume_zero_interest_when_no_debt": True, "estimate_missing_interest_from_debt": True,
         "estimated_interest_rate": 0.05, "max_believable_interest_rate": 0.25,
         "blank_lines_are_zero_when_statement_filed": True, "count_other_expenses": True}
    report = _report(200.0).assign(ccn="1", fy_end=pd.Timestamp("2023-06-30"), notes_payable=1000.0,
                                   patient_revenue_unusable=False)
    share, note = phase2["principal_share"]({2022: report, 2023: report}, m)
    assert share == 0.04 and "config.yaml" in note
    rate, _ = phase2["interest_rate"](report, m)
    assert phase2["year_metrics"](report, m, rate, share)["existing_debt_service"].iloc[0] == 240.0  # interest 200 + principal 40
    assert {"principal_due", "principal_source"} <= set(phase2["OUTPUT"])


def test_a_spike_in_the_latest_year_leaves_no_margin_and_no_cash_flow() -> None:
    reports = {2023: _report(200.0).assign(ccn="1", patient_revenue_unusable=False),
               2024: _report(200.0).assign(ccn="1", patient_revenue_unusable=False)}
    spikes = pd.DataFrame({2023: [False], 2024: [True]}, index=["1"])
    out = [prepare.compute_metrics(df, ["operating"], 365, True, 0.05).iloc[0]
           for df in history.drop_spikes(reports, spikes).values()]
    assert pd.notna(out[0]["operating_margin"]) and pd.notna(out[0]["ebida"])
    assert pd.isna(out[1]["operating_margin"]) and pd.isna(out[1]["ebida"])


def test_phase2_report_lists_spike_years_and_says_when_they_are_not_checked() -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    ratios = pd.DataFrame({2023: [1.0, 1.0], 2024: [4.0, 0.2]}, index=["1", "2"])
    names = pd.DataFrame({"ccn": ["1", "2"], "hospital_name": ["HIGH", "LOW"], "state": "TX"})
    m = {"spike_ratio": 2, "spike_min_ratio": 1.5, "spike_max_years": 2}
    text = phase2["spike_section"](ratios, ratios > 3, ratios < 0.5, names, m)
    spikes, drops = text.split("### Sudden drops")
    assert "HIGH" in spikes and "LOW" not in spikes and "LOW" in drops and "HIGH" not in drops
    assert "Two years are left out together" in spikes
    assert "Two years" not in phase2["spike_section"](ratios, ratios > 3, ratios < 0.5, names, {**m, "spike_max_years": 1})
    assert "Not checked" in phase2["spike_section"](ratios, ratios > 9, ratios > 9, names, {**m, "spike_ratio": 0})


def test_phase2_expense_table_says_what_the_margin_counts() -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    result = pd.DataFrame({"operating_expense": [5e9, 1e9], "other_expenses_operating": [2e9, 0.0],
                           "other_expenses_non_operating": [0.0, -1e9]})
    counted = {on: phase2["expense_table"](result, {"count_other_expenses": on, "counted_other_income": ["operating"]})
               for on in (True, False)}
    assert counted[True]["$ billions"].tolist() == [6.0, 2.0, -1.0]
    assert counted[True]["in the operating margin"].tolist() == ["yes", "yes", "no"]
    assert counted[False]["in the operating margin"].tolist() == ["yes", "no", "no"]


@pytest.mark.parametrize("changed, share, says, never_says", [
    ({}, 0.04, "or of booked interest", "not estimated"),
    ({"estimate_missing_interest_from_debt": False}, 0.04, "estimated as a share of long-term debt: 4.00%", "interest"),
    ({"estimate_missing_principal": False}, None, "not estimated", "share of long-term debt"),
    ({"estimated_principal_share": "median_observed", "blank_lines_are_zero_when_statement_filed": False},
     None, "not estimated (blank lines", "share of long-term debt"),
])
def test_phase2_report_says_how_principal_was_estimated_under_each_switch(
    changed: dict, share: float | None, says: str, never_says: str
) -> None:
    phase2 = runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))
    m = {"estimate_missing_principal": True, "estimated_principal_share": 0.04,
         "estimate_missing_interest_from_debt": True, "blank_lines_are_zero_when_statement_filed": True, **changed}
    result = pd.DataFrame({"principal_source": ["reported", "none"], "principal_due": [2e9, 0.0]})
    found, note = phase2["principal_share"]({}, m)
    text = phase2["principal_section"](result, note)
    assert found == share and says in text and never_says not in note
