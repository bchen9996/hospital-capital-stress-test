"""Phase 5 helpers: everything the dashboard computes, kept free of Streamlit so it can be tested."""

import pandas as pd

from hcap import certification, matcher, stress
from hcap.stress import Scenario

DISCLAIMER = (
    "Screening and educational tool only. Not financial, investment, or municipal advisory advice. "
    "Based on public data that may be up to 3 years old."
)

# Diverging scale: red = negative headroom, blue = positive, grey = cannot assess, or closed.
BAND_COLORS = ["#b3261e", "#eb9a93", "#7fb0ea", "#1c5cab"]
NO_DATA_COLOR = "#8c8c88"
# Dot outline: dark ring for hospitals in a multi-hospital system, white for independents.
SYSTEM_RING = "#1f1f1f"
INDEPENDENT_RING = "#ffffff"


def ring_color(system_member: object) -> str:
    """Outline colour for a map dot."""
    return SYSTEM_RING if system_member is True or system_member == True else INDEPENDENT_RING  # noqa: E712

SCENARIO_LABELS = {
    "baseline": "Baseline", "medicaid_cut": "Medicaid cut", "volume_drop": "Volume drop",
    "labor_shock": "Labor shock", "combined": "Combined",
}


def build_scenarios(medicaid_cut: float, volume_drop: float, labor_increase: float) -> dict[str, Scenario]:
    """The four scenarios for a given set of shock sizes."""
    return {
        "medicaid_cut": Scenario(medicaid_cut=medicaid_cut),
        "volume_drop": Scenario(volume_drop=volume_drop),
        "labor_shock": Scenario(labor_increase=labor_increase),
        "combined": Scenario(medicaid_cut=medicaid_cut, volume_drop=volume_drop, labor_increase=labor_increase),
    }


def recompute(
    base: pd.DataFrame,
    scenarios: dict[str, Scenario],
    target_dscr: float,
    variable_cost_share: float,
    capital_types: dict[str, dict],
    ladder_cfg: dict,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Rerun the stress test and the capital matcher. Returns (hospitals, per-rung details)."""
    stressed = stress.run(base, scenarios, target_dscr, variable_cost_share, capital_types)
    hospitals, details = matcher.run(stressed, ladder_cfg)
    hospitals["headroom_stressed_margin"] = hospitals["headroom_stressed"] / hospitals["net_patient_revenue"].where(
        hospitals["net_patient_revenue"] > 0)
    hospitals["label"] = hospitals["hospital_name"].str.title() + " (" + hospitals["ccn"] + ")"
    return hospitals, details


def band_labels(bands: list[float]) -> list[str]:
    """Legend text for each colour band, lowest first."""
    low, mid, high = bands
    return [f"below {low:.0%}", f"{low:.0%} to {mid:.0%}", f"{mid:.0%} to {high:.0%}", f"above {high:.0%}"]


def band_color(margin: float | None, bands: list[float]) -> str:
    """Map colour for a stressed-headroom margin. Grey when it cannot be assessed."""
    if margin is None or pd.isna(margin):
        return NO_DATA_COLOR
    return BAND_COLORS[sum(margin >= edge for edge in bands)]


def dot_color(row: pd.Series, bands: list[float]) -> str:
    """Map colour for one hospital: its headroom band, or grey if it closed, merged or left Medicare."""
    return NO_DATA_COLOR if matcher.is_closed(row) else band_color(row["headroom_stressed_margin"], bands)


CLOSED_TILE = "Closed, merged, etc."  # longer names are cut off in the row of counts


def headline_counts(hospitals: pd.DataFrame) -> dict[str, int]:
    """The numbers at the top of the page. Closed hospitals count only in the total and in their own number."""
    closed = hospitals["primary_match"] == matcher.CLOSED
    still_open = hospitals[~closed]
    headroom = still_open["headroom_stressed"]
    return {
        "Hospitals": len(hospitals),
        "In a health system": int(still_open["system_member"].fillna(False).astype(bool).sum()),
        "Positive under stress": int((headroom > 0).sum()),
        "Negative under stress": int((headroom <= 0).sum()),
        "Cannot assess": int(headroom.isna().sum()),
        CLOSED_TILE: int(closed.sum()),
    }


def status_notice(row: pd.Series) -> str:
    """A warning for a hospital whose Medicare number has ended, or '' for any other."""
    if matcher.is_closed(row):
        return f"**{matcher.CLOSED_LABEL}.** Its past figures are shown below for reference only."
    return row["medicare_note"] if row.get("medicare_status") == certification.CHANGED else ""


def owner_note(row: pd.Series, ladder_cfg: dict) -> str:
    """Who the owner is taken to be and what follows from it, or '' if no record calls it for-profit (see ownership.py)."""
    note = row.get("ownership_note")
    if note is None or pd.isna(note) or matcher.is_closed(row):
        return ""
    return " ".join([note, *(f"{ladder_cfg[rung]['owner_rule']}." for rung in ("bonds", "usda")
                             if not ladder_cfg[rung]["for_profit_allowed"])])


def older_report_notice(row: pd.Series) -> str:
    """The note on a hospital shown on an older report, or held back from one, or '' for any other."""
    note = row.get("older_report_note")
    return "" if note is None or pd.isna(note) else note


def map_bounds(hospitals: pd.DataFrame) -> list[list[float]] | None:
    """[[south, west], [north, east]] around every located hospital. None if none are located."""
    located = hospitals[hospitals["latitude"].notna() & hospitals["longitude"].notna()]
    if located.empty:
        return None
    return [[float(located["latitude"].min()), float(located["longitude"].min())],
            [float(located["latitude"].max()), float(located["longitude"].max())]]


def nearest_label(hospitals: pd.DataFrame, click: dict | None) -> str | None:
    """Label of the hospital whose dot was clicked (the map reports the dot's coordinates)."""
    if not click or click.get("lat") is None:
        return None
    located = hospitals[hospitals["latitude"].notna()]
    distance = (located["latitude"] - click["lat"]) ** 2 + (located["longitude"] - click["lng"]) ** 2
    return located.loc[distance.idxmin(), "label"]


def fmt_money(value: float | None) -> str:
    """Dollar amount, or 'n/a' when missing."""
    return "n/a" if value is None or pd.isna(value) else matcher.money(value)


def plain_dollars(text: str) -> str:
    """Escape dollar signs, which Streamlit would otherwise read as the start and end of a formula."""
    return text.replace("$", "\\$")


def fmt_pct(value: float | None) -> str:
    return "n/a" if value is None or pd.isna(value) else f"{value:.1%}"


def fmt_number(value: float | None, suffix: str = "") -> str:
    return "n/a" if value is None or pd.isna(value) else f"{value:,.1f}{suffix}"


def scenario_table(row: pd.Series) -> pd.DataFrame:
    """One hospital's EBIDA and headroom under each scenario. The baseline is the EBIDA headroom starts from."""
    names = [n for n in SCENARIO_LABELS if n == "baseline" or f"headroom_{n}" in row.index]
    return pd.DataFrame({
        "Scenario": [SCENARIO_LABELS[n] for n in names],
        "EBIDA": [fmt_money(row["recurring_ebida"] if n == "baseline" else row[f"ebida_{n}"]) for n in names],
        "Headroom": [fmt_money(row[f"headroom_{n}"]) for n in names],
    })


def cash_flow_note(row: pd.Series) -> str:
    """Why the stress test starts from less than the EBIDA shown above it, or '' when the two are equal."""
    note = matcher.capped_income_note(row)
    if not note:
        return ""
    return (f"The stress test starts from {fmt_money(row['recurring_ebida'])}, not the full EBIDA of "
            f"{fmt_money(row['ebida'])}.{note}")


def system_books_note(row: pd.Series) -> str:
    """What a system hospital's own figures leave out."""
    if row.get("shared_balance_sheet"):
        return ("This hospital filed one balance sheet together with other hospitals in its system, so cash, debt and "
                "other balance sheet figures are treated as missing unless they are zero for all of them.")
    return ("These are this hospital's own books. Health systems often carry debt and interest at the "
            "parent, so its debt service may be understated and its headroom overstated.")


PRINCIPAL_NOTES: dict[str, str] = {
    "estimated from debt": "a typical share of its long-term debt",
    "estimated from interest": "the interest it books, because its balance sheet shows no long-term debt that would explain it",
}


def principal_note(row: pd.Series) -> str:
    """How much of the debt service figure is estimated loan principal, or '' when none of it is."""
    basis = PRINCIPAL_NOTES.get(row.get("principal_source"))
    if basis is None or pd.isna(row["existing_debt_service"]):
        return ""
    amount = "less than $1K" if row["principal_due"] < 1000 else fmt_money(row["principal_due"])
    return (f"Debt service includes an estimated {amount} a year of loan principal. "
            f"The hospital reports no short-term debt, so this is estimated from {basis}.")


def missing_inputs_note(row: pd.Series) -> str:
    """Why a hospital has no stress test: the inputs with no usable figure in its cost report."""
    note = f"Not available: the cost report has no usable figure for {stress.missing_inputs_text(row)}."
    if row.get("shared_balance_sheet") and (pd.isna(row["interest_expense"]) or pd.isna(row["current_portion_ltd"])):
        note += " Its balance sheet covers several hospitals, so debt figures from it are treated as missing."
    return note


def principal_table(row: pd.Series, capital_types: dict[str, dict]) -> pd.DataFrame:
    """Loan size each capital type's rate (including fees) and term would support at stressed headroom,
    with where each rate and term comes from."""
    return pd.DataFrame({
        "Capital type": [t["label"] for t in capital_types.values()],
        "Rate": [f"{stress.all_in_rate(t):.2%}" for t in capital_types.values()],
        "Term": [f"{t['term_years']} years" for t in capital_types.values()],
        "Basis": [stress.basis_text(t) for t in capital_types.values()],
        "Affordable principal": [fmt_money(row[f"principal_{k}"]) for k in capital_types],
    })


def in_range(row: pd.Series, name: str, ranges: dict[str, list[float]]) -> float:
    """A figure, or missing where it is outside its range in `dashboard.meaningful_ranges` (config.yaml)."""
    low, high = ranges[name]
    return float("nan") if row[name] < low or row[name] > high else row[name]


def fmt_coverage(value: float | None) -> str:
    """Debt service coverage as text: 2.40x, 'over 100x', 'negative cash flow', 'no debt payments' (cash flow positive or
    not), or 'n/a'."""
    if value is None or pd.isna(value):
        return "n/a"
    if value == float("inf"):
        return "no debt payments"
    if value == float("-inf"):
        return "no debt payments, cash flow not positive"
    if value < 0:
        return "negative cash flow"
    return f"{matcher.ratio(value, 0)}x"


def history_table(years: pd.DataFrame) -> pd.DataFrame:
    """One hospital's figures for each year of cost reports, latest first (rows from `metrics_history`)."""
    ordered = years.sort_values("file_year", ascending=False)
    return pd.DataFrame({
        "Year ending": [f"{pd.Timestamp(d):%b %Y}" for d in ordered["fy_end"]],
        "Operating margin": [fmt_pct(v) for v in ordered["operating_margin"]],
        "Debt coverage": [fmt_coverage(v) for v in ordered["debt_service_coverage"]],
        "Interest": ordered["interest_source"].tolist(),
    })


def old_number_note(years: pd.DataFrame) -> str:
    """A sentence naming the years filed under an earlier Medicare number, else ''."""
    moved = years[years["filed_ccn"] != years["ccn"]].sort_values("file_year")
    if moved.empty:
        return ""
    dates = " and ".join(f"{pd.Timestamp(d):%b %Y}" for d in moved["fy_end"])
    return (f"Filed under an earlier Medicare number, {' and '.join(moved['filed_ccn'].unique())}: "
            f"the year{'s' if len(moved) > 1 else ''} ending {dates}.")


def unusable_years_note(years: pd.DataFrame) -> str:
    """A sentence naming the years left out because their revenue and expenses do not fit, else ''."""
    bad = years[years["income_statement_unusable"].eq(True)].sort_values("file_year")
    if bad.empty:
        return ""
    dates = " and ".join(f"{pd.Timestamp(d):%b %Y}" for d in bad["fy_end"])
    start = (f"The reports for the years ending {dates} are left out: their" if len(bad) > 1
             else f"The report for the year ending {dates} is left out: its")
    return f"{start} revenue and expenses do not fit together, compared with this hospital's other years."


def hud_summary(row: pd.Series, ladder_cfg: dict) -> str:
    """One line saying which figures the HUD/bank rung tested for this hospital."""
    test = matcher.hud_test(row, ladder_cfg["hud_bank"])
    if test is None:
        return "HUD's tests cannot be applied: the operating margin is missing."
    if test.years_used == 1:
        return (f"HUD Section 242 looks at {ladder_cfg['hud_bank']['years']} years; this hospital has "
                f"{test.years_available} usable{matcher.up_to_report_used(test)}, so the HUD/bank rung uses {test.latest_year} alone.")
    coverage = matcher.average_coverage_text(
        test.coverage, ladder_cfg["hud_bank"]["min_debt_service_coverage"], test.coverage_from_totals)
    return (f"HUD Section 242 looks at {test.years_used} years: the aggregate operating margin is {test.margin:.1%} "
            f"and {coverage}.")


TABLE_COLUMNS = {
    "hospital_name": "Hospital", "town_name": "Town", "system_name": "System",
    "ccn_facility_type": "Type", "beds": "Beds",
    "star_rating": "Stars", "operating_margin": "Operating margin", "days_cash_on_hand": "Days cash",
    "avg_age_of_plant": "Age of plant (yrs)", "debt_to_capitalization": "Debt / capitalization",
    "medicaid_share_days": "Medicaid share of days", "medicare_share_days": "Medicare share of days",
    "ebida": "EBIDA ($)", "recurring_ebida": "EBIDA used for headroom ($)",
    "existing_debt_service": "Existing debt service ($)",
    "headroom_baseline": "Baseline headroom ($)", "headroom_stressed": "Stressed headroom ($)",
    "headroom_stressed_margin": "Stressed headroom / revenue", "primary_label": "Primary match",
    "standalone_label": "If it stood alone", "alternates": "Other rungs it fits", "for_profit": "For-profit owner",
    "flags": "Data caveats",
    "medicare_note": "Medicare number note", "older_report_note": "Older report note", "ccn": "CCN",
}


def export_table(hospitals: pd.DataFrame) -> pd.DataFrame:
    """The sortable table: one row per hospital with readable column names."""
    return hospitals[list(TABLE_COLUMNS)].rename(columns=TABLE_COLUMNS)
