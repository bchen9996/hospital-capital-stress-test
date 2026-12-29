"""Phase 4: rules-based capital ladder. No machine learning; every rule is readable below.

Each rung has one function that looks at a hospital and returns a Verdict: does it
qualify (yes / no / unknown), and a plain-English reason. Thresholds come from
config.yaml, where each is labelled SOURCED or PLACEHOLDER. Each config section's
`source` text is quoted in the reasons. Passing a rung is a screen, not an eligibility
decision by any program or lender.

The HUD/bank rung is the only one that tests more than the latest year: it applies HUD
Section 242's three-year tests to the multi-year columns from history.py, or the latest
year alone (a one-year stand-in) when fewer years are usable. Where the figures come from an older
report (fallback.py), the reasons name its year instead of saying "the latest year".
"""

import math
from dataclasses import dataclass
from typing import Any, Mapping

import pandas as pd

from hcap import certification, fallback, stress, systems

# The ladder, from least to most financial strength required.
LADDER: dict[str, str] = {
    "grants_affiliation": "Grants / affiliation / Rural Emergency Hospital conversion",
    "usda": "USDA Community Facilities loan",
    "cdfi_nmtc": "CDFI / New Markets Tax Credits",
    "hud_bank": "HUD Section 242 / bank loan",
    "bonds": "Tax-exempt municipal bonds",
    "sale_leaseback": "Sale-leaseback / REIT capital",
}
CANNOT_ASSESS = "cannot_assess"
CANNOT_ASSESS_LABEL = "Cannot assess"
SYSTEM_LEVEL = "system_level"
SYSTEM_LEVEL_LABEL = "System-level financing"
CLOSED = "closed_or_merged"
CLOSED_LABEL = "Closed, merged or out of Medicare"
LABELS: dict[str, str] = {SYSTEM_LEVEL: SYSTEM_LEVEL_LABEL, **LADDER, CANNOT_ASSESS: CANNOT_ASSESS_LABEL,
                          CLOSED: CLOSED_LABEL}

SALE_LEASEBACK_WARNING = (
    "WARNING: a sale-leaseback gives up ownership of the buildings in exchange for a long lease "
    "whose rent usually rises every year and must be paid whatever happens to patient volume. "
    "Hospitals have been pushed into distress by leases like this. Treat it as a last resort "
    "and get independent advice."
)

# A coverage ratio above this reads "over 100x". Debt payments are then close to zero, so its size says nothing.
MOST_COVERAGE_SHOWN = 100

Row = Mapping[str, Any]


@dataclass(frozen=True)
class Verdict:
    """Result of testing one hospital against one rung. `qualifies` is None when unknown."""

    rung: str
    qualifies: bool | None
    reason: str


def money(value: float) -> str:
    """Dollars as a short string: $3.2M, -$450K."""
    if value == 0:
        return "$0"
    sign = "-" if value < 0 else ""
    value = abs(value)
    return f"{sign}${value / 1e6:.1f}M" if value >= 1e6 else f"{sign}${value / 1e3:.0f}K"


def debt_service_coverage(ebida: float, debt_service: float) -> float:
    """EBIDA / existing debt service, as HUD defines it, for one hospital.

    Same rule as metrics.debt_service_coverage: with no debt service, +inf when EBIDA is
    positive and -inf otherwise.
    """
    if debt_service <= 0:
        return float("inf") if ebida > 0 else float("-inf")
    return ebida / debt_service


def ratio(value: float, bar: float) -> str:
    """A coverage ratio to two decimals, rounded down if rounding would make a miss read as meeting `bar`."""
    if value > MOST_COVERAGE_SHOWN:
        return f"over {MOST_COVERAGE_SHOWN}"
    text = f"{value:.2f}"
    return f"{math.floor(value * 100) / 100:.2f}" if value < bar <= float(text) else text


def times(value: float, bar: float) -> str:
    """A coverage ratio as text: 2.40x, or 'no debt payments' when infinite."""
    return "no debt payments" if value == float("inf") else f"{ratio(value, bar)}x"


def coverage_text(value: float, bar: float) -> str:
    """One year's coverage as a clause: 'cash flow covers debt payments 2.40x'. A negative ratio is
    put in words, because its size means nothing."""
    if value == float("inf"):
        return "it has no debt payments and cash flow is positive"
    if value == float("-inf"):
        return "it has no debt payments and cash flow is not positive"
    if value < 0:
        return "cash flow is negative, so it does not cover debt payments"
    return f"cash flow covers debt payments {ratio(value, bar)}x"


def average_coverage_text(value: float, bar: float, from_totals: bool) -> str:
    """Coverage over several years as a clause. `from_totals`: which method (see history.average_coverage)."""
    if not from_totals:
        if value == float("inf"):
            return "it had no debt payments in any year, with positive cash flow every year"
        return coverage_text(value, bar) + " on average"
    if value == float("-inf"):
        return "it had no debt payments in any year, and total cash flow was not positive"
    if value < 0:
        return "total cash flow was negative, so it did not cover debt payments"
    figure = ("it had no debt payments in any year, with positive total cash flow" if value == float("inf")
              else f"total cash flow covers total debt payments {ratio(value, bar)}x")
    return f"{figure} (cash flow was not positive in every year, so the years are added up, not averaged)"


def owner_barred(row: Row, cfg: dict) -> bool:
    """Whether a rung is closed to this hospital because its owner is for-profit (see ownership.py)."""
    owner = row.get("for_profit")
    return not cfg["for_profit_allowed"] and owner is not None and not pd.isna(owner) and bool(owner)


def grants_affiliation(row: Row) -> Verdict:
    """Rung 1: negative baseline headroom."""
    base = row["headroom_baseline"]
    if base < 0:
        return Verdict("grants_affiliation", True,
                       f"Baseline headroom is {money(base)} a year: cash flow does not cover existing "
                       "payments with the required cushion, so this screen finds no room for new debt.")
    return Verdict("grants_affiliation", False,
                   f"Baseline headroom is positive ({money(base)} a year), so it is not limited to non-debt options.")


def usda(row: Row, cfg: dict) -> Verdict:
    """Rung 2: a public or nonprofit owner, non-negative baseline headroom, and a town at or under the population limit."""
    if owner_barred(row, cfg):
        return Verdict("usda", False, f"Its owner is for-profit. {cfg['owner_rule']}.")
    base, pop, limit = row["headroom_baseline"], row["town_population"], cfg["max_town_population"]
    if base < 0:
        return Verdict("usda", False, f"Baseline headroom is negative ({money(base)} a year); it cannot carry a loan.")
    if pd.isna(pop):
        return Verdict("usda", None, "Town population could not be determined, so rural status is unknown.")
    where = f"{row['town_name']} (population {pop:,.0f}, from {row['town_source']})"
    if pop <= limit:
        return Verdict("usda", True,
                       f"Baseline headroom is positive ({money(base)} a year) and it is in {where}, "
                       f"within the {limit:,}-person limit ({cfg['source']}). USDA's own eligibility map is "
                       "the real test.")
    return Verdict("usda", False, f"It is in {where}, above the {limit:,}-person limit ({cfg['source']}).")


def cdfi_nmtc(row: Row) -> Verdict:
    """Rung 3: located in an NMTC-eligible low-income census tract, with non-negative baseline headroom."""
    base, eligible = row["headroom_baseline"], row["nmtc_eligible"]
    if base < 0:
        return Verdict("cdfi_nmtc", False, f"Baseline headroom is negative ({money(base)} a year); it cannot carry a loan.")
    if pd.isna(eligible):
        if pd.isna(row["tract_geoid"]):
            return Verdict("cdfi_nmtc", None, "The address could not be geocoded, so its census tract is unknown.")
        return Verdict("cdfi_nmtc", None, f"Census tract {row['tract_geoid']} is not in the CDFI Fund's file, so "
                                          "whether it is a low-income community is unknown.")
    tract = row["tract_geoid"]
    if eligible:
        return Verdict("cdfi_nmtc", True,
                       f"Census tract {tract} is on the CDFI Fund's list of NMTC low-income communities.")
    return Verdict("cdfi_nmtc", False, f"Census tract {tract} is not on the CDFI Fund's list of NMTC low-income communities.")


LATEST_YEAR = "the latest year"  # how reasons name the year of a hospital's newest report


@dataclass(frozen=True)
class HudTest:
    """HUD Section 242's two tests for one hospital (24 CFR 242.16(a)(2)).

    `years_used` is the number of years tested: cfg["years"], or 1 for the one-year stand-in
    used when fewer years are usable (`years_available`). `margin` and `coverage` are the
    figures tested (aggregate and average over the years, or the latest year's). A test met
    only through HUD's turnaround exception has its `*_turnaround` flag set. `coverage_from_totals`:
    the coverage is a ratio of totals, not a mean of yearly ratios (see history.average_coverage).
    """

    years_used: int
    years_available: int
    margin: float
    coverage: float
    latest_coverage: float
    margin_ok: bool
    coverage_ok: bool
    margin_turnaround: bool = False
    coverage_turnaround: bool = False
    coverage_from_totals: bool = False
    latest_year: str = LATEST_YEAR  # how to name the year behind latest_coverage


def uses_older_report(row: Row) -> bool:
    """True where the hospital's figures come from an older report, because its latest could not be used."""
    return row.get("older_report") in (fallback.USED, fallback.ADDED)


def year_words(row: Row) -> str:
    """How to name the year the hospital's own figures cover."""
    return fallback.period_ending(row) if uses_older_report(row) else LATEST_YEAR


def usable_years(row: Row) -> int:
    """How many usable years of cost reports the hospital has (0 when not recorded)."""
    value = row.get("usable_years")
    return 0 if value is None or pd.isna(value) else int(value)


def coverage_from_totals(row: Row) -> bool:
    """Whether the multi-year coverage is a ratio of totals (False when not recorded)."""
    value = row.get("coverage_from_totals")
    return False if value is None or pd.isna(value) else bool(value)


def hud_test(row: Row, cfg: dict) -> HudTest | None:
    """Apply HUD's operating margin and coverage tests. None if the latest operating margin is missing.

    With cfg["years"] usable years: the aggregate margin must reach its floor, or the margin must
    have been positive in each of the last `turnaround_positive_margin_years`; average coverage
    (or coverage from totals, see history.average_coverage) must reach its floor, or the latest
    year must reach `turnaround_min_debt_service_coverage`.
    With fewer usable years: both floors are applied to the latest year alone.
    """
    if pd.isna(row["operating_margin"]):
        return None
    latest = debt_service_coverage(row["ebida"], row["existing_debt_service"])
    floor, coverage_floor = cfg["min_operating_margin"], cfg["min_debt_service_coverage"]
    available = usable_years(row)
    if available < cfg["years"]:
        margin = row["operating_margin"]
        return HudTest(1, available, margin, latest, latest, bool(margin >= floor), bool(latest >= coverage_floor),
                       latest_year=year_words(row))
    margin, coverage = row["aggregate_operating_margin"], row["average_debt_service_coverage"]
    margin_turn = bool(margin < floor and row["recent_positive_margin_years"] >= cfg["turnaround_positive_margin_years"])
    coverage_turn = bool(coverage < coverage_floor and latest >= cfg["turnaround_min_debt_service_coverage"])
    return HudTest(cfg["years"], available, margin, coverage, latest,
                   bool(margin >= floor) or margin_turn, bool(coverage >= coverage_floor) or coverage_turn,
                   margin_turn, coverage_turn, coverage_from_totals(row), year_words(row))


def up_to_report_used(test: HudTest) -> str:
    """Where a hospital is judged on an older report: a reminder that HUD's years end with that one, not the newest."""
    return "" if test.latest_year == LATEST_YEAR else " up to the one used here"


def hud_figures(test: HudTest, cfg: dict) -> str:
    """The figures HUD's tests read, as a sentence (with the one-year stand-in noted first)."""
    floor = cfg["min_debt_service_coverage"]
    if test.years_used == 1:
        one_year = "the latest year" if test.latest_year == LATEST_YEAR else "one year"
        have = (f"Only {one_year} of cost reports{up_to_report_used(test)} is usable" if test.years_available <= 1
                else f"Only {test.years_available} usable years of cost reports{up_to_report_used(test)}")
        return (f"{have}, so HUD's {cfg['years']}-year tests are applied to {test.latest_year} alone "
                f"(a one-year stand-in). Operating margin is {test.margin:.1%} and {coverage_text(test.coverage, floor)}")
    return (f"Over {test.years_used} years the aggregate operating margin is {test.margin:.1%} and "
            f"{average_coverage_text(test.coverage, floor, test.coverage_from_totals)}")


def hud_floors(cfg: dict) -> str:
    """HUD's two floors and their citation, as a phrase."""
    return (f"HUD's floors of {cfg['min_operating_margin']:.0%} operating margin and "
            f"{cfg['min_debt_service_coverage']:.2f}x coverage ({cfg['source']})")


def hud_pass(test: HudTest, cfg: dict) -> str:
    """How a hospital meets HUD's tests: outright, or only through the turnaround exception."""
    parts = []
    if test.margin_turnaround:
        parts.append("the margin test only through HUD's turnaround exception (positive margin in each of "
                     f"the last {cfg['turnaround_positive_margin_years']} years)")
    if test.coverage_turnaround:
        latest = (f"no debt payments and positive cash flow in {test.latest_year}" if test.latest_coverage == float("inf")
                  else f"{times(test.latest_coverage, cfg['turnaround_min_debt_service_coverage'])} in {test.latest_year}, at least "
                       f"{cfg['turnaround_min_debt_service_coverage']:.1f}x")
        parts.append(f"the coverage test only through HUD's turnaround exception ({latest})")
    if not parts:
        return f", meeting {hud_floors(cfg)}."
    return f". Measured against {hud_floors(cfg)}, it passes {' and '.join(parts)}, which HUD decides case by case."


def hud_failure(test: HudTest, cfg: dict) -> str:
    """Why a hospital fails HUD's tests, including why the turnaround exception does not save it."""
    if not test.margin_ok:
        reason = f"The margin is under HUD's {cfg['min_operating_margin']:.0%} floor ({cfg['source']})"
        if test.years_used > 1:
            reason += (f", and it was not positive in each of the last {cfg['turnaround_positive_margin_years']} "
                       "years, so HUD's turnaround exception does not apply")
        return reason + "."
    turnaround = cfg["turnaround_min_debt_service_coverage"]
    reason = f"Coverage is under HUD's {cfg['min_debt_service_coverage']:.2f}x floor ({cfg['source']})"
    if test.years_used > 1 and test.latest_coverage < 0:
        reason += (f", and cash flow was not positive in {test.latest_year}, so HUD's "
                   f"{turnaround:.1f}x turnaround exception does not apply")
    elif test.years_used > 1:
        reason += (f", and {test.latest_year}'s {times(test.latest_coverage, turnaround)} is under HUD's "
                   f"{turnaround:.1f}x turnaround exception")
    return reason + "."


def with_government_income(row: Row) -> dict[str, Any]:
    """The hospital's row as it would be if government appropriations counted as operating revenue."""
    revenue = row["operating_revenue"] + row["uncounted_government_income"]
    margin = (revenue - row["margin_expenses"]) / revenue if revenue > 0 else float("nan")
    return {**row, "operating_margin": margin,
            "aggregate_operating_margin": row.get("aggregate_operating_margin_with_government"),
            "recent_positive_margin_years": row.get("recent_positive_margin_years_with_government")}


def needs_government_income(row: Row, cfg: dict) -> bool:
    """Whether HUD's margin test fails now but would be met if government appropriations counted."""
    if "uncounted_government_income" not in row:
        return False
    now, then = hud_test(row, cfg), hud_test(with_government_income(row), cfg)
    return now is not None and then is not None and not now.margin_ok and then.margin_ok


def government_note(row: Row, cfg: dict) -> str:
    """A sentence for hospitals whose margin result depends on government appropriations, else ''."""
    if not needs_government_income(row, cfg):
        return ""
    return (f" It would meet the margin test if its government appropriations "
            f"({money(row['uncounted_government_income'])} in {year_words(row)}) counted, which HUD can allow for "
            "income it judges reliable.")


def hud_bank(row: Row, cfg: dict) -> Verdict:
    """Rung 4: meets HUD Section 242's operating margin and coverage tests (over three years,
    or the latest year if fewer are usable) and headroom stays positive under stress."""
    test = hud_test(row, cfg)
    if test is None:
        return Verdict("hud_bank", None, "Operating margin could not be calculated.")
    figures = hud_figures(test, cfg)
    if not (test.margin_ok and test.coverage_ok):
        return Verdict("hud_bank", False, f"{figures}. {hud_failure(test, cfg)}{government_note(row, cfg)}")
    meets = figures + hud_pass(test, cfg)
    stressed = row["headroom_stressed"]
    if stressed <= 0:
        return Verdict("hud_bank", False,
                       f"{meets} But headroom falls to {money(stressed)} a year in the {row['binding_scenario']} "
                       "scenario, so it does not stay positive under stress.")
    return Verdict("hud_bank", True,
                   f"{meets} Headroom stays positive under stress ({money(stressed)} a year in the worst scenario).")


def typical_bond_debt_service(row: Row, cfg: dict) -> float:
    """A typical bond issuer's yearly debt payments at this hospital's size (a share of net patient revenue)."""
    return cfg["typical_debt_service_share_of_revenue"] * row["net_patient_revenue"]


def uses_typical_debt(row: Row, cfg: dict) -> bool:
    """Whether the bond rung tests the typical debt load, because the hospital's own payments are smaller."""
    return bool(typical_bond_debt_service(row, cfg) > row["existing_debt_service"])


def bond_coverage(row: Row, cfg: dict) -> float:
    """Worst-scenario EBIDA / the larger of existing debt service and a typical bond issuer's."""
    typical = uses_typical_debt(row, cfg)
    debt_service = typical_bond_debt_service(row, cfg) if typical else row["existing_debt_service"]
    return debt_service_coverage(row["ebida_stressed"], debt_service)


def bond_coverage_text(row: Row, cfg: dict) -> str:
    """The bond coverage as a clause, saying so when it is measured against a typical debt load."""
    coverage, floor = bond_coverage(row, cfg), cfg["min_stressed_debt_service_coverage"]
    if not uses_typical_debt(row, cfg):
        return coverage_text(coverage, floor)
    own = row["existing_debt_service"]
    has = f"its own debt payments are smaller, {money(own)} a year" if own > 0 else "it has no debt payments of its own"
    covers = (f"cash flow is negative ({money(row['ebida_stressed'])} a year), so it covers none of" if coverage < 0
              else f"cash flow is {ratio(coverage, floor)}x")
    return (f"{covers} a typical bond issuer's debt payments "
            f"({cfg['typical_debt_service_share_of_revenue']:.1%} of revenue, {cfg['typical_debt_source']}; here "
            f"{money(typical_bond_debt_service(row, cfg))} a year, used because {has})")


def bonds(row: Row, cfg: dict) -> Verdict:
    """Rung 5: a public or nonprofit owner, solid coverage of existing or typical debt payments in the worst stress
    scenario, and enough scale."""
    if owner_barred(row, cfg):
        return Verdict("bonds", False, f"Its owner is for-profit. {cfg['owner_rule']}.")
    revenue, coverage, clause = row["net_patient_revenue"], bond_coverage(row, cfg), bond_coverage_text(row, cfg)
    floor, scale = cfg["min_stressed_debt_service_coverage"], cfg["min_net_patient_revenue"]
    bar = f"the {floor:.1f}x bar ({cfg['source']})"
    if coverage < 0:
        return Verdict("bonds", False, f"In the worst stress scenario {clause}. That is under {bar}.")
    if coverage < floor:
        return Verdict("bonds", False, f"In the worst stress scenario {clause}, under {bar}.")
    if revenue < scale:
        return Verdict("bonds", False,
                       f"Net patient revenue is {money(revenue)}, under this tool's {money(scale)} placeholder for scale "
                       "(no public minimum size for issuing bonds was found).")
    return Verdict("bonds", True,
                   f"Even in the worst stress scenario {clause}, at or above {bar}, and net "
                   f"patient revenue is {money(revenue)}.")


def typical_rent(row: Row, cfg: dict) -> float:
    """The low end of a typical hospital rent at this hospital's size (a share of net patient revenue)."""
    return cfg["min_rent_share_of_revenue"] * row["net_patient_revenue"]


def estimated_rent(row: Row, cfg: dict) -> float | None:
    """Hypothetical yearly rent: the larger of a yield on the net book value of fixed assets and
    `typical_rent`, because old buildings are written down far below what a buyer would pay.
    None if fixed assets are missing, zero or negative, since there is nothing to estimate from.
    """
    fixed = row["total_fixed_assets"]
    if pd.isna(fixed) or fixed <= 0:
        return None
    return max(cfg["rent_yield_on_fixed_assets"] * fixed, typical_rent(row, cfg))


def rent_text(row: Row, cfg: dict) -> str:
    """The estimated rent in dollars and what set it, as a phrase."""
    rent, share = estimated_rent(row, cfg), cfg["min_rent_share_of_revenue"]
    if rent > typical_rent(row, cfg):
        return f"{money(rent)} a year, {cfg['rent_yield_on_fixed_assets']:.2%} of its fixed assets' book value"
    return f"{money(rent)} a year, {share * 100:g}% of net patient revenue, {cfg['rent_share_source']}"


def rent_coverage(row: Row, cfg: dict) -> float | None:
    """Combined-scenario EBIDA / (existing debt service + estimated rent). None if there is no rent estimate.

    EBIDA is after management fees and after any rent the hospital already pays, so the bar it is
    compared with must be after management fees too (see config.yaml).
    """
    rent = estimated_rent(row, cfg)
    return None if rent is None else row["ebida_combined"] / (row["existing_debt_service"] + rent)


def sale_leaseback(row: Row, cfg: dict) -> Verdict:
    """Rung 6: only if rent coverage stays above a high threshold in the combined stress scenario."""
    coverage, floor = rent_coverage(row, cfg), cfg["min_combined_rent_coverage"]
    if coverage is None:
        return Verdict("sale_leaseback", None, 
                       "There is no usable fixed-asset figure for this hospital, so a rent figure cannot be estimated.")
    if coverage < 0:
        return Verdict("sale_leaseback", False,
                       "Under the combined stress scenario, cash flow would be negative, so it would not cover existing "
                       f"payments plus an estimated rent ({rent_text(row, cfg)}). That is below the {floor:.1f}x bar "
                       f"({cfg['source']}).")
    detail = (f"Under the combined stress scenario, cash flow would cover existing payments plus an estimated "
              f"rent ({rent_text(row, cfg)}) {ratio(coverage, floor)} times")
    bar = f"the {floor:.1f}x bar ({cfg['source']})"
    if coverage >= floor:
        return Verdict("sale_leaseback", True, f"{detail}, at or above {bar}.")
    return Verdict("sale_leaseback", False, f"{detail}, below {bar}.")


def all_verdicts(row: Row, cfg: dict) -> list[Verdict]:
    """Test one hospital against every rung, in ladder order."""
    return [
        grants_affiliation(row), usda(row, cfg["usda"]), cdfi_nmtc(row),
        hud_bank(row, cfg["hud_bank"]), bonds(row, cfg["bonds"]), sale_leaseback(row, cfg["sale_leaseback"]),
    ]


def capped_income_note(row: Row) -> str:
    """A sentence for hospitals whose headroom leaves out unusually high non-operating income, else ''."""
    excess = row.get("excess_non_operating_income")
    if excess is None or pd.isna(excess) or excess <= 0:
        return ""
    return (" Headroom counts its non-operating income (gifts, investments and similar) at its average over recent "
            f"years, {money(row['average_non_operating_income'])}, not {year_words(row)}'s "
            f"{money(row['other_income_non_operating'])}.")


def cannot_assess_reason(row: Row) -> str:
    """Why a hospital has no ladder result, naming the inputs its report has no usable figure for."""
    what = "Headroom could not be calculated" if pd.isna(row["headroom_baseline"]) else "It could not be stress-tested"
    return f"{what}, because the cost report has no usable figure for {stress.missing_inputs_text(row)}."


def standalone_match(row: Row, cfg: dict) -> dict[str, Any]:
    """The ladder result from the hospital's own figures, as if it stood alone.

    Primary = the highest rung it qualifies for (sale-leaseback only if config allows).
    Alternates = every other rung it qualifies for, highest first.
    """
    if pd.isna(row["headroom_baseline"]) or pd.isna(row["headroom_stressed"]):
        return {"primary": CANNOT_ASSESS, "primary_reason": cannot_assess_reason(row), "alternates": [], "verdicts": []}

    verdicts = all_verdicts(row, cfg)
    qualified = [v for v in reversed(verdicts) if v.qualifies]
    can_lead = [v for v in qualified if v.rung != "sale_leaseback" or cfg["sale_leaseback"]["can_be_primary"]]
    if can_lead:
        primary, reason = can_lead[0].rung, can_lead[0].reason
    else:
        primary = "grants_affiliation"
        hud = next(v.reason for v in verdicts if v.rung == "hud_bank")
        reason = ("Baseline headroom is positive but it meets no debt rung's screen (each rung's own reason "
                  f"says why). On the HUD / bank rung: {hud}")
    return {
        "primary": primary,
        "primary_reason": reason + capped_income_note(row),
        "alternates": [v.rung for v in qualified if v.rung != primary],
        "verdicts": verdicts,
    }


SYSTEM_KNOWN_FROM: dict[str, str] = {
    systems.HOME_OFFICE: "going by the home office in its cost report",
    systems.OWNERSHIP: "because Medicare's ownership records show the same legal entity or majority owner "
                       "behind it and at least one other hospital",
    systems.CONFIRMED: "which public sources show owns or controls it (checked by hand, because its cost report "
                       "alone does not show it)",
    systems.BALANCE_SHEET: "because it filed the same balance sheet as the other hospitals in the group",
}


def system_reason(row: Row) -> str:
    """Why a system member's primary match is system-level financing, and how its system is known."""
    known = SYSTEM_KNOWN_FROM[row.get("system_source") or systems.HOME_OFFICE]
    return (f"Part of {row['system_name']}, {known}. Health systems usually "
            "borrow centrally for their hospitals (often through an obligated group), so the system's "
            "finances, not this hospital's own figures, decide what capital it can get. Debt and interest "
            "are often carried by the parent, so this hospital's own headroom is likely overstated. "
            "The result 'if it stood alone' is shown for reference.")


def is_system_member(row: Row) -> bool:
    """True only for a hospital positively identified as a system member."""
    member = row.get("system_member")
    return bool(member) and not pd.isna(member)


def is_closed(row: Row) -> bool:
    """True for a hospital that closed, merged or left Medicare (see certification.py)."""
    return row.get("medicare_status") == certification.CLOSED


def match_hospital(row: Row, cfg: dict) -> dict[str, Any]:
    """Primary match, alternates and reasons for one hospital.

    A hospital that closed, merged or left Medicare gets no match at all. Independents: the standalone
    ladder result. System members (when config says so): primary is system-level financing; the standalone result is kept alongside.
    """
    if is_closed(row):
        reason = row["medicare_note"]
        return {"primary": CLOSED, "primary_reason": reason, "alternates": [], "verdicts": [],
                "standalone": CLOSED, "standalone_reason": reason}
    alone = standalone_match(row, cfg)
    result = {**alone, "standalone": alone["primary"], "standalone_reason": alone["primary_reason"]}
    if is_system_member(row) and cfg["system_members"]["primary_is_system_level"]:
        result["primary"] = SYSTEM_LEVEL
        result["primary_reason"] = system_reason(row)
    return result


def run(df: pd.DataFrame, cfg: dict) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Match every hospital. Returns (one row per hospital, one row per hospital x rung)."""
    summaries, details = [], []
    for _, row in df.iterrows():
        result = match_hospital(row, cfg)
        offered = [result["primary"], result["standalone"], *result["alternates"]]
        summaries.append({
            "ccn": row["ccn"],
            "primary_match": result["primary"],
            "primary_label": LABELS[result["primary"]],
            "primary_reason": result["primary_reason"],
            "standalone_match": result["standalone"],
            "standalone_label": LABELS[result["standalone"]],
            "standalone_reason": result["standalone_reason"],
            "alternates": " | ".join(LADDER[a] for a in result["alternates"]),
            "sale_leaseback_warning": SALE_LEASEBACK_WARNING if "sale_leaseback" in offered else "",
        })
        details += [{
            "ccn": row["ccn"], "rung": v.rung, "label": LADDER[v.rung], "qualifies": v.qualifies,
            "reason": v.reason, "warning": SALE_LEASEBACK_WARNING if v.rung == "sale_leaseback" else "",
        } for v in result["verdicts"]]
    detail_frame = pd.DataFrame(details, columns=["ccn", "rung", "label", "qualifies", "reason", "warning"])
    return df.merge(pd.DataFrame(summaries), on="ccn"), detail_frame
