"""Multi-year figures for HUD's three-year test, checked on small hand-built examples."""

import math

import pandas as pd
import pytest

from hcap import history, metrics

INF = math.inf


def years(rows: list[tuple], newest: dict[str, int] | None = None) -> pd.DataFrame:
    """Yearly figures: (ccn, file_year, revenue, expense, margin, coverage). Debt payments are 1 a year.

    `newest` is the file year of each hospital's newest report, 2024 for a hospital it leaves out.
    """
    frame = pd.DataFrame(rows, columns=["ccn", "file_year", "operating_revenue", "operating_expense",
                                        "operating_margin", "debt_service_coverage"])
    counted_from = frame["ccn"].map(newest or {}).fillna(2024).astype(int)
    frame = frame.assign(ebida=frame["debt_service_coverage"], existing_debt_service=1.0,
                         years_before_newest=counted_from - frame["file_year"],
                         years_before_judged=counted_from - frame["file_year"])
    return frame.assign(fy_end=pd.to_datetime(frame["file_year"].astype(str) + "-06-30"),
                        uncounted_government_income=0.0)


def test_aggregate_margin_is_pooled_not_averaged() -> None:
    # Revenue 900 / 900 / 100 and operating income 90 / 90 / -50: pooled 130 / 1900 = 6.84%,
    # while the plain average of the margins (10%, 10%, -50%) is -10%.
    frame = years([("A", 2022, 900, 810, 0.10, 2.0), ("A", 2023, 900, 810, 0.10, 2.0), ("A", 2024, 100, 150, -0.50, 2.0)])
    out = history.multi_year_summary(frame, 3).iloc[0]
    assert out["aggregate_operating_margin"] == pytest.approx(130 / 1900)


def coverage(ebida: list[float], debt_service: list[float]) -> tuple[float, bool]:
    """average_coverage for one hospital: (the figure, whether it came from totals)."""
    frame = pd.DataFrame({"ccn": "A", "ebida": ebida, "existing_debt_service": debt_service}).astype(
        {"ebida": float, "existing_debt_service": float})
    frame["debt_service_coverage"] = metrics.debt_service_coverage(frame["ebida"], frame["existing_debt_service"])
    out = history.average_coverage(frame).loc["A"]
    return out["average_debt_service_coverage"], bool(out["coverage_from_totals"])


@pytest.mark.parametrize("ebida, debt_service, expected, from_totals", [
    ([20, 10, 30], [10, 10, 10], 2.0, False),     # mean of 2, 1, 3
    ([20, 10, 30], [10, 0, 30], 1.5, False),      # mean of 2 and 1: the debt-free year is left out
    ([20, 10, 30], [0, 0, 0], INF, False),
    ([60, -10, 30], [10, 20, 10], 2.0, True),     # 80 / 40, where the mean of 6, -0.5, 3 would be 2.83
    ([60, 0, 30], [10, 20, 15], 2.0, True),       # zero is not positive either
    ([60, -10, 30], [10, 0, 10], 4.0, True),      # a loss in a debt-free year counts: 80 / 20
    ([10, -40, 10], [1, 100, 1], -20 / 102, True),  # the mean of 10, -0.4, 10 would read 6.5x
    ([10, -5, 10], [0, 0, 0], INF, True),
    ([10, -50, 10], [0, 0, 0], -INF, True),
])
def test_average_coverage_adds_the_years_up_when_one_has_no_positive_cash_flow(
    ebida: list[float], debt_service: list[float], expected: float, from_totals: bool
) -> None:
    assert coverage(ebida, debt_service) == (pytest.approx(expected), from_totals)


@pytest.mark.parametrize("ebida", [[20, 10, 30], [60, -10, 30], [5, -1, 2]])
def test_more_debt_never_raises_coverage_when_total_cash_flow_is_positive(ebida: list[float]) -> None:
    for year in range(3):
        figures = []
        for payment in (0, 1, 10, 100, 1000):
            debt_service = [10.0, 10.0, 10.0]
            debt_service[year] = payment
            figures.append(coverage(ebida, debt_service))
        if figures[0][1]:  # from totals
            assert [f for f, _ in figures] == sorted((f for f, _ in figures), reverse=True)
        else:  # the mean leaves out a debt-free year, so start from the first year with payments
            assert [f for f, _ in figures[1:]] == sorted((f for f, _ in figures[1:]), reverse=True)


def test_multi_year_summary_says_which_coverage_came_from_totals() -> None:
    frame = years([("A", y, 100, 95, 0.05, 2.0) for y in (2022, 2023, 2024)]
                  + [("B", 2022, 100, 95, 0.05, -1.0), ("B", 2023, 100, 95, 0.05, 4.0), ("B", 2024, 100, 95, 0.05, 6.0)])
    out = history.multi_year_summary(frame, 3).set_index("ccn")
    assert out["coverage_from_totals"].tolist() == [False, True]
    assert out["average_debt_service_coverage"].tolist() == pytest.approx([2.0, 3.0])


def test_usable_years_count_only_years_with_margin_and_coverage() -> None:
    frame = years([
        ("A", 2022, 100, 95, 0.05, 2.0), ("A", 2023, 100, 95, 0.05, None), ("A", 2024, 100, 95, 0.05, 2.0),
        ("B", 2022, 100, 95, 0.05, 2.0), ("B", 2023, 100, 95, 0.05, 2.0), ("B", 2024, 100, 95, 0.05, 2.0),
    ])
    out = history.multi_year_summary(frame, 3).set_index("ccn")
    assert out.loc["A", "usable_years"] == 2 and pd.isna(out.loc["A", "aggregate_operating_margin"])
    assert out.loc["B", "usable_years"] == 3 and out.loc["B", "aggregate_operating_margin"] == pytest.approx(0.05)


def test_years_outside_the_window_are_ignored() -> None:
    frame = years([("A", 2021, 100, 50, 0.5, 9.0), ("A", 2023, 100, 95, 0.05, 2.0), ("A", 2024, 100, 95, 0.05, 2.0)])
    assert history.multi_year_summary(frame, 3).iloc[0]["usable_years"] == 2


def test_years_are_counted_back_from_each_hospitals_own_newest_report() -> None:
    rows = [(ccn, year, 100, 95, 0.05, float(year - 2020)) for ccn in "ABC" for year in (2022, 2023, 2024, 2025)]
    newest = pd.Series({"A": 2025, "B": 2024})
    counted = history.count_back(years(rows).drop(columns=["years_before_newest", "years_before_judged"]), newest, newest)
    assert counted.set_index(["ccn", "file_year"])["years_before_newest"].to_dict() == {
        ("A", 2022): 3, ("A", 2023): 2, ("A", 2024): 1, ("A", 2025): 0,
        ("B", 2022): 2, ("B", 2023): 1, ("B", 2024): 0, ("B", 2025): -1}  # C is not judged at all
    recent = history.recent(counted, 3)
    assert recent.groupby("ccn")["file_year"].agg(list).to_dict() == {"A": [2023, 2024, 2025], "B": [2022, 2023, 2024]}
    out = history.multi_year_summary(counted, 3).set_index("ccn")["average_debt_service_coverage"]
    assert out.to_dict() == {"A": pytest.approx(4.0), "B": pytest.approx(3.0)}  # means of 3, 4, 5 and of 2, 3, 4


def test_huds_years_end_with_the_report_the_hospital_is_judged_on() -> None:
    # The 2025 report cannot be used, so the hospital is judged on 2024: HUD's three years are 2022 to 2024.
    rows = [("A", 2022, 100, 95, 0.05, 2.0), ("A", 2023, 100, 95, 0.05, 3.0), ("A", 2024, 100, 95, 0.05, 4.0),
            ("A", 2025, 100, 95, 0.05, None)]
    counted = history.count_back(years(rows), pd.Series({"A": 2025}), pd.Series({"A": 2024}))
    out = history.multi_year_summary(counted, 3).iloc[0]
    assert out["usable_years"] == 3 and out["average_debt_service_coverage"] == pytest.approx(3.0)
    assert history.recent(counted, 3)["file_year"].tolist() == [2023, 2024, 2025]  # the cap counts from the newest
    assert history.shown(counted, 3)["file_year"].tolist() == [2022, 2023, 2024, 2025]


def test_the_earlier_of_two_reports_in_a_file_replaces_the_later_one_where_it_is_used() -> None:
    frame = years([("A", 2024, 100, 95, None, None), ("A", 2023, 100, 95, 0.05, 2.0), ("B", 2024, 100, 95, 0.05, 2.0)])
    earlier = years([("A", 2024, 60, 50, 0.1, 3.0), ("B", 2024, 60, 50, 0.1, 3.0)]).assign(fy_end=pd.Timestamp("2023-12-31"))
    result = pd.DataFrame({"ccn": ["A", "B"], "report_year": 2024, "fy_end": pd.to_datetime(["2023-12-31", "2024-06-30"])})
    out = history.with_reports_used(frame, earlier, result).set_index(["ccn", "file_year"])["operating_margin"]
    assert out.to_dict() == {("A", 2024): 0.1, ("A", 2023): 0.05, ("B", 2024): 0.05}


def test_recent_positive_margin_years_counts_back_from_the_latest() -> None:
    assert history.positive_streak(pd.Series([0.02, 0.01, -0.03])) == 2
    assert history.positive_streak(pd.Series([-0.01, 0.05, 0.05])) == 0
    assert history.positive_streak(pd.Series([0.0, 0.05])) == 0  # zero is not positive
    frame = years([("A", 2022, 100, 120, -0.2, 1.0), ("A", 2023, 100, 99, 0.01, 1.0), ("A", 2024, 100, 98, 0.02, 1.0)])
    assert history.multi_year_summary(frame, 3).iloc[0]["recent_positive_margin_years"] == 2


def test_wide_columns_are_named_by_year() -> None:
    frame = years([("A", 2023, 100, 95, 0.05, 2.0), ("A", 2024, 100, 90, 0.10, 3.0)])
    wide = history.wide_columns(frame)
    assert list(wide.columns) == ["ccn", "operating_margin_fy2023", "operating_margin_fy2024",
                                  "debt_service_coverage_fy2023", "debt_service_coverage_fy2024"]
    assert wide.iloc[0]["operating_margin_fy2024"] == pytest.approx(0.10)


def test_margin_trend_compares_first_and_last_year() -> None:
    frame = years([("A", 2022, 100, 95, 0.05, 2.0), ("A", 2024, 100, 90, 0.10, 2.0),
                   ("B", 2022, 100, 95, 0.05, 2.0), ("B", 2024, 100, 99, 0.01, 2.0)])
    trend = history.margin_trend(frame, 2).set_index("operating margin")["hospitals"]
    assert trend.to_dict() == {"improved": 1, "worsened": 1}


def test_margin_trend_uses_each_hospitals_own_years() -> None:
    # A is judged on 2025 and B on 2024, so A's 2022 and B's missing 2022 are not compared with anything.
    frame = years([("A", 2022, 100, 50, 0.50, 2.0), ("A", 2023, 100, 95, 0.05, 2.0), ("A", 2025, 100, 90, 0.10, 2.0),
                   ("B", 2023, 100, 95, 0.05, 2.0), ("B", 2024, 100, 99, 0.01, 2.0)], {"A": 2025})
    assert history.margin_trend(frame, 2).values.tolist() == [["improved", 1]]


def test_government_income_figures_sit_beside_the_real_ones() -> None:
    frame = years([("A", y, 100, 104, -0.04, 2.0) for y in (2022, 2023, 2024)])
    frame["uncounted_government_income"] = [0.0, 10.0, 10.0]
    out = history.multi_year_summary(frame, 3).set_index("ccn").loc["A"]
    assert out["aggregate_operating_margin"] == pytest.approx(-12 / 300)
    assert out["recent_positive_margin_years"] == 0
    assert out["aggregate_operating_margin_with_government"] == pytest.approx(8 / 320)
    assert out["recent_positive_margin_years_with_government"] == 2


def test_average_non_operating_income_needs_every_year_but_not_a_usable_one() -> None:
    frame = years([("A", 2022, 100, 95, 0.05, None), ("A", 2023, 100, 95, 0.05, 2.0), ("A", 2024, 100, 95, 0.05, 2.0),
                   ("B", 2023, 100, 95, 0.05, 2.0), ("B", 2024, 100, 95, 0.05, 2.0),
                   ("C", 2022, 100, 95, 0.05, 2.0), ("C", 2023, 100, 95, 0.05, 2.0), ("C", 2024, 100, 95, 0.05, 2.0),
                   ("A", 2021, 100, 95, 0.05, 2.0)])
    frame["other_income_non_operating"] = [-30.0, 30.0, 60.0, 5.0, 5.0, 5.0, None, 5.0, 999.0]
    out = history.average_non_operating_income(frame, 3)
    # A: 2022 has no coverage figure but still counts, and 2021 is outside the window.
    # B has only two years, and C has a blank one.
    assert out.to_dict() == {"A": pytest.approx(20.0)}


def test_yearly_figures_blank_out_income_that_was_not_itemised() -> None:
    frame = years([("A", 2024, 100, 95, 0.05, 2.0), ("B", 2024, 100, 95, 0.05, 2.0)]).drop(columns="file_year").assign(
        ebida=1.0, existing_debt_service=1.0, interest_source="booked", margin_expenses=97.0, other_income=[50.0, 50.0],
        income_statement_unusable=False,
        other_income_operating=[30.0, 0.0], other_income_government=0.0, other_income_non_operating=[20.0, 0.0])
    out = history.yearly_figures(frame, 2024)["other_income_non_operating"]
    assert out.iloc[0] == 20.0 and pd.isna(out.iloc[1])  # B's lines do not explain its total, so zero is not a fact
    assert history.yearly_figures(frame, 2024)["operating_expense"].tolist() == [97, 97]  # what the margin uses


RATIOS = pd.DataFrame({
    2022: [8.3, 0.8, None, 3.0, 1.0, 2.0, 0.9, 0.9], 2023: [1.1, 0.8, 7.0, 3.5, 1.1, 1.0, None, 0.4],
    2024: [1.2, 2.8, 0.8, 3.1, 0.3, 0.9, None, 0.4]},
    index=["early", "latest", "two years", "always high", "drop", "exactly twice", "one year", "normal then low"])


def test_spike_years_need_every_other_year_to_be_far_lower() -> None:
    spikes = history.spike_years(RATIOS, 2, 1.5, 1)
    assert [(ccn, year) for ccn in RATIOS.index for year in RATIOS if spikes.at[ccn, year]] == [
        ("early", 2022), ("latest", 2024), ("two years", 2023)]
    assert not history.spike_years(RATIOS, 0, 1.5, 2).any(axis=None)  # turned off


def test_two_high_years_are_marked_together_if_two_normal_ones_remain() -> None:
    ratios = pd.DataFrame({
        2022: [2.03, 8.0, 2.3, 1.0, 1.4, 3.0, 5.0], 2023: [1.01, 1.0, 2.4, 1.8, 1.4, 1.0, 5.0],
        2024: [0.92, 1.1, 0.4, 3.5, 0.5, 1.6, 1.0], 2025: [2.44, 3.0, None, 2.6, 0.6, 3.5, 1.0]},
        index=["two high", "of two sizes", "one normal", "three high", "below the floor", "near miss", "equal highs"])
    marked = history.spike_years(ratios, 2, 1.5, 2)
    assert {ccn: [year for year in marked if marked.at[ccn, year]] for ccn in marked.index if marked.loc[ccn].any()} == {
        "two high": [2022, 2025], "of two sizes": [2022, 2025], "equal highs": [2022, 2023]}
    alone = history.spike_years(ratios, 2, 1.5, 1)
    assert [(ccn, year) for ccn in alone.index for year in alone if alone.at[ccn, year]] == [("of two sizes", 2022)]
    names = pd.DataFrame({"ccn": ["two high"], "hospital_name": ["H"], "state": ["ME"]})
    assert history.ratio_table(marked, ratios, names)["year"].tolist() == ["2022, 2025"]


def test_a_normal_year_beside_a_spike_is_not_a_sudden_drop() -> None:
    drops = history.sudden_drops(RATIOS.mask(history.spike_years(RATIOS, 2, 1.5, 2)), 2)
    assert drops.index[drops.any(axis=1)].tolist() == ["drop"]
    names = pd.DataFrame({"ccn": ["drop", "early"], "hospital_name": ["D", "E"], "state": ["TX", "PA"]})
    table = history.ratio_table(drops, RATIOS, names)
    assert table["hospital_name"].tolist() == ["D"] and table["year"].tolist() == ["2024"]


def test_spike_years_lose_their_income_statement_and_the_hud_test_falls_back() -> None:
    reports = {year: pd.DataFrame({
        "ccn": ["A", "B"], "net_patient_revenue": [900.0 if year == 2022 else 100.0, 100.0],
        "other_income_operating": 0.0, "operating_expense": 95.0, "net_income": 5.0}) for year in (2022, 2023, 2024)}
    ratios = history.revenue_to_expenses(reports, ["operating"], False)
    out = history.drop_spikes(reports, history.spike_years(ratios, 2, 1.5, 2))
    assert out[2022]["net_patient_revenue"].isna().tolist() == [True, False]
    assert out[2022]["net_income"].isna().tolist() == out[2022]["income_statement_unusable"].tolist() == [True, False]
    assert not out[2023]["income_statement_unusable"].any() and reports[2022]["net_income"].notna().all()

    margins = [1 - 95 / r for r in (900, 100, 100)]
    frame = years([("A", y, 100, 95, None if y == 2022 else m, 2.0) for y, m in zip((2022, 2023, 2024), margins)])
    summary = history.multi_year_summary(frame, 3).iloc[0]
    assert summary["usable_years"] == 2 and pd.isna(summary["aggregate_operating_margin"])


def test_nothing_is_a_spike_when_only_one_year_is_loaded() -> None:
    assert not history.spike_years(RATIOS[[2022]], 2, 1.5, 2).any(axis=None)


def test_counting_other_expenses_can_decide_what_is_a_spike() -> None:
    reports = {year: pd.DataFrame({
        "ccn": ["A"], "net_patient_revenue": [250.0 if year == 2022 else 100.0], "other_income_operating": 0.0,
        "operating_expense": 100.0, "other_expenses": extra, "other_expenses_operating": extra,
        "other_expenses_non_operating": 0.0}) for year, extra in ((2022, 60.0), (2023, 0.0))}
    marked = [history.spike_years(history.revenue_to_expenses(reports, ["operating"], count), 2, 1.5, 2).at["A", 2022]
              for count in (False, True)]
    assert marked == [True, False]  # 2.5 against 1.0, then 1.56 against 1.0


def debt_reports(rows: list[tuple]) -> pd.DataFrame:
    """One year's cleaned reports: (ccn, long-term debt, short-term notes)."""
    frame = pd.DataFrame(rows, columns=["ccn", "mortgage_payable", "notes_loans_short_term"])
    return frame.assign(notes_payable=0.0, unsecured_loans=0.0)


def test_principal_share_is_the_median_yearly_fall_in_debt() -> None:
    reports = {
        2022: debt_reports([("A", 100.0, 0.0), ("B", 100.0, 0.0), ("C", 100.0, 5.0), ("D", 100.0, 0.0), ("E", 0.0, 0.0)]),
        2023: debt_reports([("A", 96.0, 0.0), ("B", 120.0, 0.0), ("C", 50.0, 0.0), ("D", 0.0, 0.0), ("E", 100.0, 0.0)]),
        2024: debt_reports([("A", 72.0, 0.0), ("B", 114.0, 0.0), ("F", 10.0, 0.0)]),
    }
    # 2022-23: A falls 4%, B rises 20%; C reported notes, D paid its debt off and E had none, so they are left out.
    # 2023-24: A falls 25%, B 5%. Median of -20%, 4%, 5%, 25% = 4.5%.
    share, used = history.median_principal_share(reports)
    assert share == pytest.approx(0.045) and used == 4


def test_principal_share_only_compares_consecutive_years() -> None:
    reports = {2021: debt_reports([("A", 100.0, 0.0)]), 2024: debt_reports([("A", 50.0, 0.0)])}
    with pytest.raises(ValueError, match="Set metrics.estimated_principal_share to a number"):
        history.median_principal_share(reports)


def test_principal_share_needs_two_years_unless_config_gives_a_number() -> None:
    one_year = {2024: debt_reports([("A", 100.0, 0.0)])}
    with pytest.raises(ValueError, match="Set metrics.estimated_principal_share to a number"):
        history.resolve_principal_share("median_observed", one_year)
    share, note = history.resolve_principal_share(0.05, one_year)
    assert share == 0.05 and note == "5.00%, set in config.yaml"
    with pytest.raises(ValueError, match="must be"):
        history.resolve_principal_share("typical", one_year)
