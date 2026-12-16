"""Phase 4: rules-based capital ladder. No machine learning; every rule is readable below.

Each rung has one function that looks at a hospital and returns a Verdict: does it
qualify (yes / no / unknown), and a plain-English reason. Thresholds come from
config.yaml, where each is labelled SOURCED, ONE-YEAR STAND-IN or PLACEHOLDER. Each
config section's `source` text is quoted in the reasons. Passing a rung is a screen,
not an eligibility decision by any program or lender.
"""

from dataclasses import dataclass
from typing import Any, Mapping

import pandas as pd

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
LABELS: dict[str, str] = {SYSTEM_LEVEL: SYSTEM_LEVEL_LABEL, **LADDER, CANNOT_ASSESS: CANNOT_ASSESS_LABEL}

SALE_LEASEBACK_WARNING = (
    "WARNING: a sale-leaseback gives up ownership of the buildings in exchange for a long lease "
    "whose rent usually rises every year and must be paid whatever happens to patient volume. "
    "Hospitals have been pushed into distress by leases like this. Treat it as a last resort "
    "and get independent advice."
)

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
    """EBIDA / existing debt service, as HUD defines it. Infinite when there is no debt service."""
    if debt_service <= 0:
        return float("inf") if ebida > 0 else float("-inf")
    return ebida / debt_service


def times(value: float) -> str:
    """A coverage ratio as text: 2.4x, or 'no debt payments' when infinite."""
    return "no debt payments" if value == float("inf") else f"{value:.2f}x"


def grants_affiliation(row: Row) -> Verdict:
    """Rung 1: negative baseline headroom."""
    base = row["headroom_baseline"]
    if base < 0:
        return Verdict("grants_affiliation", True,
                       f"Baseline headroom is {money(base)} a year: cash flow does not cover existing "
                       "payments with the required cushion, so new debt is not supportable.")
    return Verdict("grants_affiliation", False,
                   f"Baseline headroom is positive ({money(base)} a year), so it is not limited to non-debt options.")


def usda(row: Row, cfg: dict) -> Verdict:
    """Rung 2: non-negative baseline headroom AND a town at or under the population limit."""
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
        return Verdict("cdfi_nmtc", None, "The address could not be geocoded, so its census tract is unknown.")
    tract = row["tract_geoid"]
    if eligible:
        return Verdict("cdfi_nmtc", True,
                       f"Census tract {tract} is on the CDFI Fund's list of NMTC low-income communities.")
    return Verdict("cdfi_nmtc", False, f"Census tract {tract} is not on the CDFI Fund's list of NMTC low-income communities.")


def hud_bank(row: Row, cfg: dict) -> Verdict:
    """Rung 4: meets HUD Section 242's operating margin and coverage floors (on one year)
    and headroom stays positive under stress."""
    op_margin, stressed = row["operating_margin"], row["headroom_stressed"]
    coverage = debt_service_coverage(row["ebida"], row["existing_debt_service"])
    margin_floor, coverage_floor = cfg["min_operating_margin"], cfg["min_debt_service_coverage"]
    if pd.isna(op_margin):
        return Verdict("hud_bank", None, "Operating margin could not be calculated.")
    floors = f"{margin_floor:.0%} operating margin and {coverage_floor:.2f}x coverage ({cfg['source']})"
    if op_margin < margin_floor:
        return Verdict("hud_bank", False, f"Operating margin is {op_margin:.1%}, under the floors of {floors}.")
    if coverage < coverage_floor:
        return Verdict("hud_bank", False,
                       f"Cash flow covers debt payments {times(coverage)}, under the floors of {floors}.")
    if stressed <= 0:
        return Verdict("hud_bank", False,
                       f"It meets the floors of {floors}, but headroom falls to {money(stressed)} a year in the "
                       f"{row['binding_scenario']} scenario, so it does not stay positive under stress.")
    return Verdict("hud_bank", True,
                   f"Operating margin is {op_margin:.1%} and cash flow covers debt payments {times(coverage)}, "
                   f"meeting the floors of {floors}. Headroom stays positive under stress "
                   f"({money(stressed)} a year in the worst scenario).")


def bonds(row: Row, cfg: dict) -> Verdict:
    """Rung 5: solid coverage even under the worst stress scenario, plus enough scale."""
    stressed_ebida, debt_service, revenue = row["ebida_stressed"], row["existing_debt_service"], row["net_patient_revenue"]
    coverage = debt_service_coverage(stressed_ebida, debt_service)
    floor, scale = cfg["min_stressed_debt_service_coverage"], cfg["min_net_patient_revenue"]
    bar = f"the {floor:.1f}x bar ({cfg['source']})"
    if coverage < floor:
        shown = "cash flow is negative" if coverage == float("-inf") else f"cash flow covers debt payments {times(coverage)}"
        return Verdict("bonds", False, f"In the worst stress scenario {shown}, under {bar}.")
    if revenue < scale:
        return Verdict("bonds", False,
                       f"Net patient revenue is {money(revenue)}, under this tool's {money(scale)} placeholder for scale "
                       "(no public minimum size for issuing bonds exists).")
    return Verdict("bonds", True,
                   f"Even in the worst stress scenario cash flow covers debt payments {times(coverage)}, "
                   f"at or above {bar}, and net patient revenue is {money(revenue)}.")


def rent_coverage(row: Row, rent_yield: float) -> float | None:
    """Combined-scenario EBIDA / (existing debt service + hypothetical rent).

    Hypothetical rent = rent_yield x net book value of fixed assets. None if no fixed assets.
    """
    fixed = row["total_fixed_assets"]
    if pd.isna(fixed) or fixed <= 0:
        return None
    return row["ebida_combined"] / (row["existing_debt_service"] + rent_yield * fixed)


def sale_leaseback(row: Row, cfg: dict) -> Verdict:
    """Rung 6: only if rent coverage stays above a high threshold in the combined stress scenario."""
    coverage, floor = rent_coverage(row, cfg["rent_yield_on_fixed_assets"]), cfg["min_combined_rent_coverage"]
    if coverage is None:
        return Verdict("sale_leaseback", None, "No fixed assets are reported, so a rent figure cannot be estimated.")
    detail = (f"Under the combined stress scenario, cash flow would cover existing payments plus an estimated "
              f"rent {coverage:.1f} times")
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


def standalone_match(row: Row, cfg: dict) -> dict[str, Any]:
    """The ladder result from the hospital's own figures, as if it stood alone.

    Primary = the highest rung it qualifies for (sale-leaseback only if config allows).
    Alternates = every other rung it qualifies for, highest first.
    """
    if pd.isna(row["headroom_baseline"]) or pd.isna(row["headroom_stressed"]):
        reason = ("Headroom could not be calculated because a required input is missing "
                  f"({row.get('flags') or 'see flags'}).")
        return {"primary": CANNOT_ASSESS, "primary_reason": reason, "alternates": [], "verdicts": []}

    verdicts = all_verdicts(row, cfg)
    qualified = [v for v in reversed(verdicts) if v.qualifies]
    can_lead = [v for v in qualified if v.rung != "sale_leaseback" or cfg["sale_leaseback"]["can_be_primary"]]
    if can_lead:
        primary, reason = can_lead[0].rung, can_lead[0].reason
    else:
        primary = "grants_affiliation"
        reason = ("Baseline headroom is positive but it meets no debt rung's screen "
                  "(not rural, not in an eligible tract, and headroom is thin or turns negative under stress).")
    return {
        "primary": primary,
        "primary_reason": reason,
        "alternates": [v.rung for v in qualified if v.rung != primary],
        "verdicts": verdicts,
    }


def system_reason(system: str) -> str:
    """Why a system member's primary match is system-level financing."""
    return (f"Part of {system}, which its cost report names as its home office. Health systems usually "
            "borrow centrally for their hospitals (often through an obligated group), so the system's "
            "finances, not this hospital's own figures, decide what capital it can get. Debt and interest "
            "are often carried by the parent, so this hospital's own headroom is likely overstated. "
            "The result 'if it stood alone' is shown for reference.")


def is_system_member(row: Row) -> bool:
    """True only for a hospital positively identified as a system member."""
    member = row.get("system_member")
    return bool(member) and not pd.isna(member)


def match_hospital(row: Row, cfg: dict) -> dict[str, Any]:
    """Primary match, alternates and reasons for one hospital.

    Independents: the standalone ladder result. System members (when config says so):
    primary is system-level financing; the standalone result is kept alongside.
    """
    alone = standalone_match(row, cfg)
    result = {**alone, "standalone": alone["primary"], "standalone_reason": alone["primary_reason"]}
    if is_system_member(row) and cfg["system_members"]["primary_is_system_level"]:
        result["primary"] = SYSTEM_LEVEL
        result["primary_reason"] = system_reason(row["system_name"])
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
