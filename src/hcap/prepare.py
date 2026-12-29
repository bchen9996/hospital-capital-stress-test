"""Turn the Phase 1 table into clean, annual inputs for the metric formulas.

Every judgement call (scope, blanks, partial years, what counts as debt and interest)
lives here, so metrics.py stays pure arithmetic.
"""

from collections import Counter
from itertools import chain

import numpy as np
import pandas as pd

from hcap import metrics, other_income

BALANCE_SHEET_LINES = [
    "cash", "temp_investments", "notes_loans_short_term",
    "mortgage_payable", "notes_payable", "unsecured_loans", "other_lt_liabilities",
]
# Everything read from the balance sheet, which is the group's when several hospitals file the same one.
SHARED_LINES = [*BALANCE_SHEET_LINES, "total_fixed_assets", "accumulated_depreciation", "total_fund_balances"]
# Compared between hospitals to find a shared balance sheet.
COMPARED_FIGURES = ["total_assets", *SHARED_LINES]
INCOME_LINES = ["other_income", "other_expenses", *other_income.COLUMNS.values(), *other_income.EXPENSE_COLUMNS.values()]

# Amounts that accumulate over the reporting period, so a short period needs scaling up.
FLOW_FIELDS = [
    "net_patient_revenue", "total_patient_revenue", "operating_expense", "other_income",
    "other_expenses", "net_income", "depreciation", "salaries", "medicaid_net_revenue",
    "interest_ws_a", "interest_a7_booked", *other_income.COLUMNS.values(), *other_income.EXPENSE_COLUMNS.values(),
]


def select_reports(df: pd.DataFrame, min_period_days: int) -> pd.DataFrame:
    """One report per hospital of any facility type: the latest one long enough to annualize."""
    usable = df[df["period_days"] >= min_period_days]
    return usable[usable["fy_end"] == usable.groupby("ccn")["fy_end"].transform("max")].reset_index(drop=True)


def earlier_reports(df: pd.DataFrame, min_period_days: int) -> pd.DataFrame:
    """The long-enough reports that select_reports passes over, because the hospital has a later one in the same file."""
    usable = df[df["period_days"] >= min_period_days]
    return usable[usable["fy_end"] < usable.groupby("ccn")["fy_end"].transform("max")].reset_index(drop=True)


def keep_facility_types(df: pd.DataFrame, facility_types: list[str]) -> pd.DataFrame:
    """Only the in-scope facility types.

    Runs after drop_shared_balance_sheet, so that a balance sheet shared with an excluded hospital (say a
    psychiatric one) is still caught. Adds `excluded_sharers`: the names and facility types of those hospitals.
    """
    keep = df["ccn_facility_type"].isin(facility_types)
    excluded = df[~keep & df["balance_sheet_group"].notna()]
    labels = excluded["hospital_name"] + " (" + excluded["ccn_facility_type"] + ")"
    names = labels.groupby(excluded["balance_sheet_group"]).agg("; ".join).to_dict()
    out = df[keep].reset_index(drop=True)
    out["excluded_sharers"] = pd.Series([names.get(g) for g in out["balance_sheet_group"]], index=out.index, dtype=object)
    return out


def usable_patient_revenue(revenue: pd.Series) -> pd.Series:
    """Net patient revenue, missing where it was filed as zero or less.

    A hospital with patients cannot earn nothing from them, so such a figure is a filing error.
    Kept, a negative figure would make the stress test read lost volume as a gain.
    """
    return revenue.where(revenue > 0)


def drop_unusable_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Blank unusable net patient revenue, and record where in `patient_revenue_unusable`."""
    out = df.copy()
    out["net_patient_revenue"] = usable_patient_revenue(df["net_patient_revenue"])
    out["patient_revenue_unusable"] = df["net_patient_revenue"].notna() & out["net_patient_revenue"].isna()
    return out


def agreeing_pairs(amounts: pd.Series, smallest: float, rounding: float, share: float = 0.0) -> list[tuple[int, int]]:
    """Pairs of rows whose amounts are within `rounding` dollars of each other, or within `share` of the larger one.

    Amounts smaller than `smallest` (ignoring the sign) are skipped, as are blanks. `amounts` needs a
    unique, sortable index. Sorting first means only neighbours have to be compared.
    """
    usable = amounts[amounts.abs() >= smallest].sort_values()
    rows, values = usable.index.tolist(), usable.to_numpy(dtype=float)
    pairs: list[tuple[int, int]] = []
    for step in range(1, len(values)):
        allowed = np.maximum(rounding, share * np.maximum(np.abs(values[step:]), np.abs(values[:-step])))
        close = np.flatnonzero(values[step:] - values[:-step] <= allowed)
        if not len(close):  # no two amounts this far apart in the order are close, so none further apart are
            break
        pairs += [(min(rows[i], rows[i + step]), max(rows[i], rows[i + step])) for i in close]
    return pairs


def balance_sheet_groups(df: pd.DataFrame, min_figures: int, smallest: float, rounding: float, share: float = 0.0) -> pd.Series:
    """A number shared by the hospitals that filed one balance sheet, missing for all other hospitals.

    Two hospitals filed the same one when at least `min_figures` of COMPARED_FIGURES agree (see
    agreeing_pairs). One figure can agree by chance; two large ones do not. Hospitals linked through
    a third are in one group.
    """
    counts = Counter(chain.from_iterable(agreeing_pairs(df[col], smallest, rounding, share) for col in COMPARED_FIGURES))
    group: dict[int, int] = {}
    for (a, b), figures in counts.items():
        if figures >= min_figures:
            joined = {group.setdefault(a, a), group.setdefault(b, b)}
            group.update({row: min(joined) for row, g in group.items() if g in joined})
    return pd.Series(df.index.map(group), index=df.index, dtype="Int64")


def drop_shared_balance_sheet(df: pd.DataFrame, min_figures: int, smallest: float, rounding: float, share: float = 0.0
                              ) -> pd.DataFrame:
    """Blank balance sheet lines that belong to a whole group, and record where.

    `df` has one row per hospital of every facility type, for one file year. Adds `balance_sheet_group` (see
    balance_sheet_groups, which explains the settings) and `shared_balance_sheet` (true or false).
    A line stays zero only where no hospital in the group reports an amount on it: one copy showing
    zero debt proves nothing when another copy shows some. Total assets are kept as filed. The income
    statement is left alone: it is nearly always each hospital's own.
    """
    out = df.copy()
    out["balance_sheet_group"] = balance_sheet_groups(df, min_figures, smallest, rounding, share)
    out["shared_balance_sheet"] = out["balance_sheet_group"].notna()
    for col in SHARED_LINES:
        has_amount = out[col].fillna(0) != 0
        out[col] = out[col].mask(has_amount.groupby(out["balance_sheet_group"]).transform("any").eq(True))
    return out


def fill_blank_lines(df: pd.DataFrame) -> pd.DataFrame:
    """Read a blank line as zero, but only where the hospital filed that statement."""
    out = df.copy()
    has_balance_sheet = out["total_assets"].notna()
    has_income_statement = out["net_income"].notna()
    for col in BALANCE_SHEET_LINES:
        out.loc[has_balance_sheet, col] = out.loc[has_balance_sheet, col].fillna(0)
    for col in INCOME_LINES:
        out.loc[has_income_statement, col] = out.loc[has_income_statement, col].fillna(0)
    return out


def annualize(df: pd.DataFrame, days_in_year: int) -> pd.DataFrame:
    """Scale flow amounts of partial-year reports to a full year. Full-year rows are untouched."""
    out = df.copy()
    partial = ~out["is_full_year"]
    factor = days_in_year / out.loc[partial, "period_days"]
    for col in FLOW_FIELDS:
        out.loc[partial, col] = out.loc[partial, col] * factor
    out["annualized"] = partial
    return out


def interest_expense(interest_ws_a: pd.Series, interest_a7_booked: pd.Series) -> pd.Series:
    """Interest as booked: Worksheet A line 113 plus A-7 Part II capital interest.

    Missing when neither cell is reported, and missing when the total is negative.
    It is never assumed to be zero.
    """
    total = pd.concat([interest_ws_a, interest_a7_booked], axis=1).sum(axis=1, min_count=1)
    return total.where(total >= 0)


def assume_zero_interest(
    interest: pd.Series, reported: pd.Series, long_term_debt: pd.Series, current_portion: pd.Series
) -> pd.Series:
    """Set interest to zero where none was reported AND the balance sheet shows no debt.

    ASSUMPTION: a hospital with no borrowings pays no interest. Hospitals whose debt is
    positive, negative or unknown are left missing.
    """
    no_debt = (long_term_debt == 0) & (current_portion == 0)
    return interest.mask(~reported & no_debt, 0.0)


def estimate_interest_from_debt(interest: pd.Series, long_term_debt: pd.Series, rate: float) -> pd.Series:
    """Fill missing interest with long-term debt x rate, where long-term debt is positive.

    ASSUMPTION: the hospital pays roughly `rate` on its balance-sheet debt, and that cost is
    already inside its reported expenses (so EBIDA adds it back like any booked interest).
    Missing stays missing where debt is zero, negative or unknown.
    """
    return interest.fillna((long_term_debt * rate).where(long_term_debt > 0))


def long_term_debt(mortgage: pd.Series, notes: pd.Series, unsecured: pd.Series) -> pd.Series:
    """Mortgages + notes + unsecured loans. Missing if any component is negative.

    Negative components are health-system intercompany balances, not debt.
    """
    parts = pd.concat([mortgage, notes, unsecured], axis=1)
    return parts.sum(axis=1, skipna=False).where((parts >= 0).all(axis=1))


def median_reported_rate(df: pd.DataFrame) -> tuple[float, int]:
    """Median of booked interest / long-term debt, over hospitals that report both above zero.

    Returns (rate, number of hospitals used). This is the rate used to estimate interest
    for hospitals that report debt but no usable interest figure.
    """
    booked = interest_expense(df["interest_ws_a"], df["interest_a7_booked"])
    debt = long_term_debt(df["mortgage_payable"], df["notes_payable"], df["unsecured_loans"])
    usable = (booked > 0) & (debt > 0)
    if not usable.any():
        raise ValueError("No hospital reports both interest and long-term debt, so no median rate exists.")
    return float((booked[usable] / debt[usable]).median()), int(usable.sum())


def resolve_interest_rate(setting: float | str, df: pd.DataFrame) -> tuple[float, str]:
    """Turn the config setting into a rate and a sentence saying where it came from.

    "median_reported" computes the rate from `df`; a number is used as given.
    """
    if setting == "median_reported":
        rate, used = median_reported_rate(df)
        return rate, f"{rate:.2%}, the median of booked interest / long-term debt across {used:,} hospitals"
    if isinstance(setting, (int, float)) and not isinstance(setting, bool):
        return float(setting), f"{setting:.2%}, set in config.yaml"
    raise ValueError(f"metrics.estimated_interest_rate must be 'median_reported' or a number, not {setting!r}")


def current_portion_proxy(notes_loans_short_term: pd.Series) -> pd.Series:
    """Short-term notes and loans, standing in for current portion of long-term debt."""
    return notes_loans_short_term.where(notes_loans_short_term >= 0)


def estimate_principal(
    reported: pd.Series, long_term_debt: pd.Series, booked_interest: pd.Series,
    share: float | None, interest_rate: float | None, max_interest_rate: float | None = None,
) -> tuple[pd.Series, pd.Series]:
    """Principal due in a year, and where each figure came from.

    `reported` is current_portion_proxy. ASSUMPTION: a hospital that reports none of it but has
    long-term debt still repays `share` of that debt a year. One that books interest but shows no
    usable long-term debt is taken to owe interest / `interest_rate`, and to repay the same share of that.
    Debt is not usable when booked interest is more than `max_interest_rate` of it: that interest must
    come from borrowing the balance sheet does not show. None accepts any debt figure.
    Reported amounts are never changed, and missing stays missing. A `share` of None turns the
    estimate off; an `interest_rate` of None (or zero) turns off the second kind, so any debt is used.
    """
    has_debt = long_term_debt > 0
    if interest_rate and max_interest_rate is not None:
        has_debt &= ~(booked_interest > long_term_debt * max_interest_rate)
    pays_interest = ~has_debt & (booked_interest > 0)
    due = reported.copy()
    source = pd.Series("none", index=reported.index).mask(reported > 0, "reported").mask(reported.isna(), "missing")
    if share is not None:
        from_debt = (reported == 0) & has_debt
        due = due.mask(from_debt, long_term_debt * share)
        source = source.mask(from_debt, "estimated from debt")
        if interest_rate:
            from_interest = (reported == 0) & pays_interest
            due = due.mask(from_interest, booked_interest / interest_rate * share)
            source = source.mask(from_interest, "estimated from interest")
    return due, source


def operating_revenue(df: pd.DataFrame, counted: list[str]) -> pd.Series:
    """Net patient revenue plus the kinds of other income that config counts as operating.

    A kind that is missing (the report has no raw HCRIS record to itemise it) adds nothing.
    """
    unknown = set(counted) - set(other_income.GROUPS)
    if unknown:
        raise ValueError(f"metrics.counted_other_income has unknown kinds: {sorted(unknown)}")
    return df["net_patient_revenue"] + df[[other_income.COLUMNS[g] for g in counted]].fillna(0).sum(axis=1)


def margin_expenses(df: pd.DataFrame, counted: list[str], count_other_expenses: bool) -> pd.Series:
    """The expenses that operating margin is measured against: operating expenses plus the operating other expenses.

    The second part joins only when config says so and the matching income counts (`counted` includes operating).
    It is left out where the report's lines do not add up to its total.
    """
    if not (count_other_expenses and other_income.OPERATING in counted):
        return df["operating_expense"]
    itemised = other_income.expense_difference(df).abs() <= 1
    extra = df[other_income.EXPENSE_COLUMNS[other_income.OPERATING]].fillna(0)
    return df["operating_expense"] + extra.where(itemised, 0)


def uncounted_government_income(df: pd.DataFrame, counted: list[str]) -> pd.Series:
    """Government appropriations left out of operating revenue (zero when config counts them)."""
    amount = df[other_income.COLUMNS[other_income.GOVERNMENT]].fillna(0)
    return amount * 0 if other_income.GOVERNMENT in counted else amount


def excess_non_operating_income(latest: pd.Series, average: pd.Series) -> pd.Series:
    """How far the latest year's non-operating income is above the hospital's own multi-year average.

    Zero when it is at or below the average, or when there is no average to compare with.
    """
    return (latest - average).clip(lower=0).fillna(0.0)


def recurring_ebida(ebida: pd.Series, excess: pd.Series) -> pd.Series:
    """EBIDA without the excess non-operating income: the cash flow that headroom starts from."""
    return ebida - excess


def add_flag(flags: pd.Series, applies: pd.Series, text: str) -> pd.Series:
    """Append one caveat to the '; '-joined flags of the hospitals it applies to."""
    return flags.where(~applies, (flags + "; " + text).str.removeprefix("; "))


def cap_non_operating_income(df: pd.DataFrame, average: pd.Series | None, years: int) -> pd.DataFrame:
    """Add the average, the excess over it, `recurring_ebida`, and a flag where the cap did or could not apply.

    `average` is indexed by ccn (history.average_non_operating_income); None turns the cap off.
    """
    out = df.copy()
    out["average_non_operating_income"] = float("nan") if average is None else out["ccn"].map(average).astype(float)
    latest = out["other_income_non_operating"]
    out["excess_non_operating_income"] = excess_non_operating_income(latest, out["average_non_operating_income"])
    out["recurring_ebida"] = recurring_ebida(out["ebida"], out["excess_non_operating_income"])
    if average is not None:
        out["flags"] = add_flag(out["flags"], out["excess_non_operating_income"] > 0,
                                f"non-operating income capped at its {years}-year average in headroom")
        out["flags"] = add_flag(out["flags"], out["average_non_operating_income"].isna() & (latest > 0),
                                f"non-operating income not capped (fewer than {years} years)")
    return out


def build_flags(df: pd.DataFrame) -> pd.Series:
    """Plain-English caveats for each hospital, joined with '; '."""
    no_interest = ~df["interest_reported"]
    in_raw = df["hcris_matched"].eq(True) if "hcris_matched" in df else pd.Series(True, index=df.index)
    tests = {
        "partial year scaled to 12 months": df["annualized"],
        "values taken from newer HCRIS version": df["values_from_hcris"],
        "other income not itemised (left out of operating revenue)": other_income.itemised_difference(df).abs() > 1,
        "net patient revenue zero or negative as filed, treated as missing (stress test cannot be run)":
            df["patient_revenue_unusable"],
        "revenue and expenses do not fit together, income treated as missing (stress test cannot be run)":
            df["income_statement_unusable"],
        "other expenses not itemised (left out of the operating margin)": other_income.expense_difference(df).abs() > 1,
        "no balance sheet": df["total_assets"].isna(),
        "balance sheet is shared with other hospitals, treated as missing": df["shared_balance_sheet"],
        "interest assumed zero (none reported, no debt on balance sheet)": (df["interest_source"] == "assumed zero") & in_raw,
        "interest assumed zero (raw report not available, no debt on balance sheet)":
            (df["interest_source"] == "assumed zero") & ~in_raw,
        "interest not reported": no_interest & (df["interest_source"] != "assumed zero"),
        "interest negative, unusable": ~no_interest & df["interest_booked"].isna(),
        "interest estimated from long-term debt (median reported rate)": df["interest_source"] == "estimated",
        "interest missing (headroom cannot be calculated)": df["interest_expense"].isna(),
        "loan principal estimated from long-term debt (none reported)": df["principal_source"] == "estimated from debt",
        "loan principal estimated from booked interest (no usable debt figure)":
            df["principal_source"] == "estimated from interest",
        "long-term debt unusable (negative component)":
            df["total_assets"].notna() & df["long_term_debt"].isna() & ~df["shared_balance_sheet"],
        "short-term notes negative, unusable": df["notes_loans_short_term"] < 0,
        "negative cash": df["cash"] < 0,
        "negative net assets": df["total_fund_balances"] < 0,
        "no patient days reported": df["days_total"].fillna(0) == 0,
    }
    labels = pd.DataFrame(tests).fillna(False)
    return labels.apply(lambda row: "; ".join(labels.columns[row.to_numpy(dtype=bool)]), axis=1)


def interest_source(booked: pd.Series, after_zero: pd.Series, final: pd.Series) -> pd.Series:
    """Where each hospital's interest figure came from: booked, assumed zero, estimated, or missing."""
    source = pd.Series("missing", index=booked.index)
    source[final.notna()] = "estimated"
    source[after_zero.notna()] = "assumed zero"
    source[booked.notna()] = "booked"
    return source


def compute_metrics(
    df: pd.DataFrame,
    counted_other_income: list[str],
    days_in_year: int,
    zero_interest_when_no_debt: bool,
    estimated_interest_rate: float | None = None,
    estimated_principal_share: float | None = None,
    max_interest_rate: float | None = None,
    count_other_expenses: bool = False,
) -> pd.DataFrame:
    """Add derived inputs, the Phase 2 metrics, and the flags column.

    `df` has been through drop_unusable_revenue, drop_shared_balance_sheet, annualize and history.drop_spikes.
    `counted_other_income`: which kinds of other income join operating revenue (see other_income.py).
    `estimated_interest_rate`: None leaves missing interest blank; a rate fills it from
    long-term debt (see estimate_interest_from_debt).
    `estimated_principal_share`: None counts no principal where none is reported; a share
    estimates it, and `max_interest_rate` decides when a debt figure is too small to use for that
    (see estimate_principal).
    `count_other_expenses`: whether operating other expenses count in the operating margin (see margin_expenses).
    """
    out = df.copy()
    out["interest_reported"] = out["interest_ws_a"].notna() | out["interest_a7_booked"].notna()
    out["interest_booked"] = interest_expense(out["interest_ws_a"], out["interest_a7_booked"])
    out["long_term_debt"] = long_term_debt(out["mortgage_payable"], out["notes_payable"], out["unsecured_loans"])
    out["current_portion_ltd"] = current_portion_proxy(out["notes_loans_short_term"])
    interest = out["interest_booked"]
    if zero_interest_when_no_debt:
        interest = assume_zero_interest(
            interest, out["interest_reported"], out["long_term_debt"], out["current_portion_ltd"])
    after_zero = interest
    if estimated_interest_rate is not None:
        interest = estimate_interest_from_debt(interest, out["long_term_debt"], estimated_interest_rate)
    out["interest_expense"] = interest
    out["interest_source"] = interest_source(out["interest_booked"], after_zero, interest)
    out["operating_revenue"] = operating_revenue(out, counted_other_income)
    out["uncounted_government_income"] = uncounted_government_income(out, counted_other_income)
    out["total_expenses"] = out["operating_expense"] + out["other_expenses"]

    out["margin_expenses"] = margin_expenses(out, counted_other_income, count_other_expenses)
    out["operating_margin"] = metrics.operating_margin(out["operating_revenue"], out["margin_expenses"])
    out["ebida"] = metrics.ebida(out["net_income"], out["interest_expense"], out["depreciation"])
    out["days_cash_on_hand"] = metrics.days_cash_on_hand(
        out["cash"], out["temp_investments"], out["total_expenses"], out["depreciation"], days_in_year)
    out["avg_age_of_plant"] = metrics.average_age_of_plant(out["accumulated_depreciation"], out["depreciation"])
    out["debt_to_capitalization"] = metrics.debt_to_capitalization(out["long_term_debt"], out["total_fund_balances"])
    out["principal_due"], out["principal_source"] = estimate_principal(
        out["current_portion_ltd"], out["long_term_debt"], out["interest_booked"],
        estimated_principal_share, estimated_interest_rate, max_interest_rate)
    out["existing_debt_service"] = metrics.existing_debt_service(out["interest_expense"], out["principal_due"])
    out["debt_service_coverage"] = metrics.debt_service_coverage(out["ebida"], out["existing_debt_service"])
    out["medicaid_share_days"] = metrics.payer_share(out["days_medicaid"], out["days_total"])
    out["medicare_share_days"] = metrics.payer_share(out["days_medicare"], out["days_total"])
    out["flags"] = build_flags(out)
    return out
