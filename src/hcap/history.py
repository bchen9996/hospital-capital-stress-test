"""Several years of cost reports, for HUD Section 242's three-year test (24 CFR 242.16(a)(2)),
the average that caps non-operating income, and the share of debt repaid in a year.

Each hospital's newest report drives every other part of the tool, except where it cannot be used
(fallback.py). The years before it feed only the HUD/bank rung, the cap on non-operating income
(average_non_operating_income), the share that estimates missing loan principal (median_principal_share),
the check for years whose revenue and expenses do not fit (spike_years) and the multi-year figures shown
in the Phase 2 report, the dashboard and the website.

A "year" is a hospital's report in one CMS file, and every file is cleaned by the same rules (prepare.py).
Hospitals do not all have a report in the newest file yet, so years are counted back from each hospital's own
newest report, and for HUD's test from the report it is judged on (count_back). A year is *usable* when both its operating margin and its debt service coverage
can be calculated. A year whose revenue is far out of line with its expenses, next to the hospital's other
years, is dropped first (spike_years, drop_spikes).
"""

import numpy as np
import pandas as pd

from hcap import metrics, other_income, prepare

YEAR_COLUMNS = [
    "ccn", "filed_ccn", "file_year", "fy_end", "operating_revenue", "operating_expense", "operating_margin",
    "ebida", "existing_debt_service", "debt_service_coverage", "interest_source", "uncounted_government_income",
    "other_income_non_operating", "income_statement_unusable",
]


def revenue_to_expenses(reports: dict[int, pd.DataFrame], counted: list[str], count_other_expenses: bool) -> pd.DataFrame:
    """Operating revenue / the expenses of the operating margin: one row per hospital (ccn), one column per file year.

    `reports` maps each file year to its cleaned reports. Missing where either side is missing, zero or negative.
    """
    columns = {}
    for year, df in reports.items():
        revenue = prepare.operating_revenue(df, counted)
        expenses = prepare.margin_expenses(df, counted, count_other_expenses)
        ratio = revenue.where(revenue > 0) / expenses.where(expenses > 0)
        columns[year] = ratio.set_axis(df["ccn"])
    return pd.DataFrame(columns).sort_index(axis=1).astype(float)


def spike_years(ratios: pd.DataFrame, times: float, floor: float, max_years: int) -> pd.DataFrame:
    """True where a year's ratio is above `floor` and more than `times` that of every other year.

    Up to `max_years` years are marked together where each is that far above all the rest, if at least as many
    others remain. With two high years and one normal one, nothing says which side is wrong.
    ASSUMPTION: such a year is a filing error. `ratios` comes from revenue_to_expenses. A hospital with
    one year has nothing to compare with, so it is never marked. `times` of 0 turns the test off.
    """
    marked = ratios.notna() & False
    if not times:
        return marked
    rank = ratios.rank(axis=1, ascending=False, method="first")
    for count in range(1, max_years + 1):
        high = rank <= count
        rest, lowest_high = ratios.mask(high), ratios.where(high).min(axis=1)
        found = (rest.notna().sum(axis=1) >= count) & (lowest_high > times * rest.max(axis=1)) & (lowest_high > floor)
        marked |= high.mul(found, axis=0)
    return marked


def sudden_drops(ratios: pd.DataFrame, times: float) -> pd.DataFrame:
    """True where a year's ratio is under 1/`times` of every other year's. Reported, never changed.

    Blank the spike years in `ratios` first, or a normal year beside one looks like a drop.
    """
    if not times:
        return ratios.notna() & False
    lowest_other = pd.DataFrame({year: ratios.drop(columns=year).min(axis=1) for year in ratios})
    return ratios < lowest_other / times


def drop_spikes(reports: dict[int, pd.DataFrame], spikes: pd.DataFrame) -> dict[int, pd.DataFrame]:
    """The same reports with patient revenue and net income missing in each spike year, and
    `income_statement_unusable` saying where."""
    out = {}
    for year, df in reports.items():
        bad = df["ccn"].isin(spikes.index[spikes[year]])
        out[year] = df.assign(income_statement_unusable=bad, net_patient_revenue=df["net_patient_revenue"].mask(bad),
                              net_income=df["net_income"].mask(bad))
    return out


def ratio_table(marked: pd.DataFrame, ratios: pd.DataFrame, names: pd.DataFrame) -> pd.DataFrame:
    """One row per marked hospital: its name, the marked year(s), and its ratio in every year (for the report).

    `names` has columns ccn, hospital_name and state; hospitals not in it are left out.
    """
    rows = names[names["ccn"].isin(marked.index[marked.any(axis=1)])].sort_values(["state", "hospital_name"])
    years = [", ".join(str(year) for year in marked if marked.at[ccn, year]) for ccn in rows["ccn"]]
    shown = ratios.loc[rows["ccn"]].round(2).add_prefix("revenue / expenses ").reset_index(drop=True)
    shown = shown.astype(object).where(shown.notna(), "")
    return pd.concat([rows[["ccn", "hospital_name", "state"]].reset_index(drop=True).assign(year=years), shown], axis=1)


def yearly_figures(df: pd.DataFrame, file_year: int) -> pd.DataFrame:
    """One row per hospital for one CMS file year: the figures HUD's test reads.

    `df` is a frame from prepare.compute_metrics for that year. Non-operating income is missing,
    not zero, where the report's other income could not be itemised. `operating_expense` here is the
    expense side of the operating margin (prepare.margin_expenses). `filed_ccn` is the Medicare number the
    report was filed under, which differs from `ccn` where certification.connect_years swapped it.
    """
    itemised = other_income.itemised_difference(df).abs() <= 1
    filed = df["filed_ccn"] if "filed_ccn" in df else df["ccn"]
    return df.assign(file_year=file_year, filed_ccn=filed, operating_expense=df["margin_expenses"],
                     other_income_non_operating=df["other_income_non_operating"].where(itemised))[YEAR_COLUMNS]


def count_back(years: pd.DataFrame, newest: pd.Series, judged_on: pd.Series) -> pd.DataFrame:
    """Add `years_before_newest`: 0 for a hospital's newest report, 1 for the file year before it, and so on. Also
    `years_before_judged`, the same from the report it is judged on, which is older where the newest cannot be used.

    `newest` and `judged_on` are each hospital's file years, by ccn. Other hospitals are dropped.
    """
    known = years[years["ccn"].isin(newest.index)].reset_index(drop=True)
    return known.assign(years_before_newest=known["ccn"].map(newest).astype(int) - known["file_year"],
                        years_before_judged=known["ccn"].map(judged_on).astype(int) - known["file_year"])


def with_reports_used(years: pd.DataFrame, earlier: pd.DataFrame, result: pd.DataFrame) -> pd.DataFrame:
    """`years` with the report a hospital is judged on in place of the later one from the same file.

    `earlier` holds the yearly figures of the earlier of two reports in one file. `result` has one row per hospital,
    with the `report_year` and `fy_end` of the report it is judged on.
    """
    used = earlier.merge(result[["ccn", "report_year", "fy_end"]].rename(columns={"report_year": "file_year"}))[list(years)]
    keys = ["ccn", "file_year"]
    replaced = pd.MultiIndex.from_frame(years[keys]).isin(pd.MultiIndex.from_frame(used[keys]))
    return pd.concat([years[~replaced], used], ignore_index=True) if len(used) else years


def recent(years: pd.DataFrame, years_needed: int) -> pd.DataFrame:
    """Each hospital's `years_needed` most recent file years, counted back from its newest report."""
    return years[years["years_before_newest"].between(0, years_needed - 1)]


def shown(years: pd.DataFrame, years_needed: int) -> pd.DataFrame:
    """The years to list for each hospital: its newest report down to the last of the `years_needed` HUD's test reads."""
    return years[(years["years_before_newest"] >= 0) & (years["years_before_judged"] < years_needed)]


def usable(years: pd.DataFrame) -> pd.Series:
    """True where a year has both an operating margin and a debt service coverage figure."""
    return years["operating_margin"].notna() & years["debt_service_coverage"].notna()


def average_coverage(complete: pd.DataFrame) -> pd.DataFrame:
    """Debt service coverage over several years, per hospital (index: ccn), from years in window().

    Cash flow (EBIDA) positive every year: the mean of the yearly ratios, over the years that have
    debt payments; +inf if none has.
    ASSUMPTION: cash flow zero or negative in any year: total cash flow / total debt payments
    instead (+inf or -inf if there were no debt payments). A negative ratio cannot be averaged:
    larger debt payments bring it closer to zero, which would raise the mean.
    `coverage_from_totals` says which hospitals got the second method.
    """
    grouped = complete.groupby("ccn", sort=False)
    from_totals = ~(grouped["ebida"].min() > 0)
    totals = metrics.debt_service_coverage(grouped["ebida"].sum(), grouped["existing_debt_service"].sum())
    ratios = complete["debt_service_coverage"]
    mean = ratios.where(np.isfinite(ratios)).groupby(complete["ccn"], sort=False).mean().fillna(np.inf)
    return pd.DataFrame({"average_debt_service_coverage": mean.where(~from_totals, totals),
                         "coverage_from_totals": from_totals})


def positive_streak(margins_latest_first: pd.Series) -> int:
    """How many of the most recent years in a row had a positive operating margin."""
    count = 0
    for margin in margins_latest_first:
        if not margin > 0:
            break
        count += 1
    return count


def window(years: pd.DataFrame, years_needed: int) -> pd.DataFrame:
    """The usable years among the `years_needed` that end with the report each hospital is judged on, latest first."""
    in_window = years["years_before_judged"].between(0, years_needed - 1)
    return years[usable(years) & in_window].sort_values(["ccn", "file_year"], ascending=[True, False])


def average_non_operating_income(years: pd.DataFrame, years_needed: int) -> pd.Series:
    """Mean yearly non-operating income per hospital (index: ccn) over its most recent file years.

    Only hospitals with a figure in every one of the `years_needed` years are returned. Unlike
    window(), a year counts even when its margin or coverage cannot be calculated.
    """
    grouped = recent(years, years_needed).groupby("ccn")["other_income_non_operating"].agg(["count", "mean"])
    return grouped.loc[grouped["count"] == years_needed, "mean"].rename("average_non_operating_income")


def yearly_debt_falls(reports: dict[int, pd.DataFrame]) -> pd.Series:
    """Fall in long-term debt from one file year to the next, as a share of the first year's debt.

    `reports` maps each file year to its cleaned reports, one per hospital. One value per hospital
    and pair of consecutive years, where it has debt in both and reported no short-term notes in
    the first. Negative where debt rose.
    """
    falls = [pd.Series(dtype="float64")]
    for year in sorted(reports):
        if year + 1 not in reports:
            continue
        first, second = (
            df.assign(debt=prepare.long_term_debt(df["mortgage_payable"], df["notes_payable"], df["unsecured_loans"]))
            for df in (reports[year], reports[year + 1]))
        pair = first[["ccn", "debt", "notes_loans_short_term"]].merge(
            second[["ccn", "debt"]], on="ccn", suffixes=("", "_next"))
        pair = pair[(pair["debt"] > 0) & (pair["debt_next"] > 0) & (pair["notes_loans_short_term"] == 0)]
        falls.append(1 - pair["debt_next"] / pair["debt"])
    return pd.concat(falls, ignore_index=True)


def median_principal_share(reports: dict[int, pd.DataFrame]) -> tuple[float, int]:
    """Median of yearly_debt_falls and the number of comparisons behind it.

    Net of new borrowing, so it is more likely below scheduled principal than above it.
    """
    falls = yearly_debt_falls(reports)
    share = float(falls.median()) if len(falls) else 0.0
    if share <= 0:
        raise ValueError("The loaded years show no typical yearly fall in long-term debt. "
                         "Set metrics.estimated_principal_share to a number.")
    return share, len(falls)


def resolve_principal_share(setting: float | str, reports: dict[int, pd.DataFrame]) -> tuple[float, str]:
    """Turn the config setting into a share and a phrase saying where it came from.

    "median_observed" measures the share from `reports`; a number is used as given.
    """
    if setting == "median_observed":
        share, used = median_principal_share(reports)
        return share, f"{share:.2%}, the median yearly fall in long-term debt across {used:,} comparisons"
    if isinstance(setting, (int, float)) and not isinstance(setting, bool):
        return float(setting), f"{setting:.2%}, set in config.yaml"
    raise ValueError(f"metrics.estimated_principal_share must be 'median_observed' or a number, not {setting!r}")


def with_government_income(years: pd.DataFrame) -> pd.DataFrame:
    """The same years with government appropriations added to operating revenue (a what-if for HUD's test)."""
    revenue = years["operating_revenue"] + years["uncounted_government_income"]
    return years.assign(operating_revenue=revenue,
                        operating_margin=metrics.operating_margin(revenue, years["operating_expense"]))


def margin_figures(complete: pd.DataFrame, suffix: str = "") -> pd.DataFrame:
    """Per hospital, over years from window(): the aggregate operating margin and the positive-year streak."""
    grouped = complete.groupby("ccn", sort=False)
    totals = grouped[["operating_revenue", "operating_expense"]].sum()
    return pd.DataFrame({
        f"aggregate_operating_margin{suffix}":
            metrics.operating_margin(totals["operating_revenue"], totals["operating_expense"]),
        f"recent_positive_margin_years{suffix}": grouped["operating_margin"].agg(positive_streak),
    })


def multi_year_summary(years: pd.DataFrame, years_needed: int) -> pd.DataFrame:
    """Per hospital: usable years in the window, and HUD's figures where every year is usable.

    Columns: usable_years; aggregate_operating_margin (total operating income / total operating
    revenue, HUD's "aggregate"); average_debt_service_coverage and coverage_from_totals (see
    average_coverage); and recent_positive_margin_years (for HUD's turnaround exception). The two margin figures are
    repeated with the suffix `_with_government`, as they would be if government appropriations
    counted. All but usable_years are missing unless all `years_needed` years are usable.
    """
    usable_years = window(years, years_needed)
    counts = usable_years.groupby("ccn").size().rename("usable_years")
    complete = usable_years[usable_years["ccn"].map(counts) == years_needed]
    margins = margin_figures(complete)
    return pd.concat([
        counts,
        margins["aggregate_operating_margin"],
        average_coverage(complete),
        margins["recent_positive_margin_years"],
        margin_figures(with_government_income(complete), "_with_government"),
    ], axis=1).rename_axis("ccn").reset_index()


def wide_columns(years: pd.DataFrame, fields: tuple[str, ...] = ("operating_margin", "debt_service_coverage")) -> pd.DataFrame:
    """One row per hospital, one column per field and year, e.g. operating_margin_fy2022 (for the CSV)."""
    wide = years.pivot(index="ccn", columns="file_year", values=list(fields))
    wide.columns = [f"{field}_fy{year}" for field, year in wide.columns]
    return wide.reset_index()


def year_table(years: pd.DataFrame) -> pd.DataFrame:
    """Per file year: hospitals with a report, how many are usable, the median operating margin,
    and the median coverage among hospitals with debt payments (debt-free ones are infinite)."""
    data = years.assign(usable=usable(years))
    return data.groupby("file_year").agg(
        hospitals=("ccn", "size"),
        usable=("usable", "sum"),
        median_operating_margin=("operating_margin", lambda s: round(float(s.median()), 4)),
        median_coverage_with_debt=("debt_service_coverage", lambda s: round(float(s[np.isfinite(s)].median()), 2)),
    ).reset_index()


def margin_trend(years: pd.DataFrame, years_apart: int) -> pd.DataFrame:
    """How many hospitals' operating margin rose, fell or held between their newest report and the one `years_apart`
    file years before it (both usable)."""
    both = years[usable(years)].pivot(index="ccn", columns="years_before_newest", values="operating_margin")
    both = both.reindex(columns=[0, years_apart]).dropna()
    change = both[0] - both[years_apart]
    labels = np.select([change > 0, change < 0], ["improved", "worsened"], "unchanged")
    return pd.Series(labels).value_counts().rename_axis("operating margin").reset_index(name="hospitals")
