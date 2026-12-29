"""The public website's data: what docs/ needs from the database and config.yaml, as plain JSON.

The site recalculates the stress test and the capital ladder in the browser (docs/js/model.js), so it gets
the inputs, not the results. tests/test_site.py checks that both versions give the same answers.
"""

import json
import math
from datetime import date
from pathlib import Path
from typing import Any

import pandas as pd

from hcap import dashboard, hcris, matcher, states, stress
from hcap.history import shown

# Columns of the `matches` table the page reads. Results are left out, because the page works them out.
TEXT = ["ccn", "hospital_name", "state", "fy_end", "system_name", "system_source", "flags", "older_report",
        "older_report_note", "medicare_status", "medicare_note", "ownership_note", "principal_source", "interest_source",
        "tract_geoid", "town_name", "town_source"]
TRUE_FALSE = ["is_full_year", "system_member", "shared_balance_sheet", "coverage_from_totals", "nmtc_eligible", "for_profit"]
NUMBERS = ["star_rating", "beds", "period_days", "operating_margin", "ebida", "recurring_ebida", "existing_debt_service",
           "principal_due", "days_cash_on_hand", "avg_age_of_plant", "debt_to_capitalization", "medicaid_share_days",
           "medicare_share_days", "medicaid_net_revenue", "net_patient_revenue", "salaries", "operating_expense",
           "depreciation", "interest_expense", "current_portion_ltd", "net_income", "total_fixed_assets",
           "operating_revenue", "margin_expenses", "uncounted_government_income", "usable_years",
           "aggregate_operating_margin", "average_debt_service_coverage", "recent_positive_margin_years",
           "aggregate_operating_margin_with_government", "recent_positive_margin_years_with_government",
           "average_non_operating_income", "excess_non_operating_income", "other_income_non_operating",
           "town_population"]
HISTORY_TEXT = ["ccn", "filed_ccn", "fy_end", "interest_source"]
HISTORY_TRUE_FALSE = ["income_statement_unusable"]
HISTORY_NUMBERS = ["file_year", "operating_margin", "debt_service_coverage"]

WORKSHEETS = {"A000000": "A", "A700002": "A-7 Part II", "A700003": "A-7 Part III", "G000000": "G", "G300000": "G-3",
              "S100001": "S-10", "S300001": "S-3 Part I"}

# The map projection: Albers equal-area with Alaska and Hawaii moved in, exactly as in the state outlines
# (us-atlas states-albers-10m.json, drawn with d3.geoAlbersUsa at scale 1300 and centre 487.5, 305).
SCALE, CENTRE = 1300.0, (487.5, 305.0)
# rotation, centre longitude and latitude, two parallels, size, and shift as a share of SCALE
LOWER_48 = (96.0, -0.6, 38.7, 29.5, 45.5, 1.0, 0.0, 0.0)
INSETS = {"AK": (154.0, -2.0, 58.5, 55.0, 65.0, 0.35, -0.307, 0.201),
          "HI": (157.0, -3.0, 19.9, 8.0, 18.0, 1.0, -0.205, 0.212)}


def project(longitude: float, latitude: float, state: str) -> tuple[float, float]:
    """Where a place falls on the site's 975 x 610 map."""
    rotate, lon0, lat0, first, second, size, right, down = INSETS.get(state, LOWER_48)
    s0 = math.sin(math.radians(first))
    n = (s0 + math.sin(math.radians(second))) / 2
    c = 1 + s0 * (2 * n - s0)

    def raw(lon: float, lat: float) -> tuple[float, float]:
        r, angle = math.sqrt(c - 2 * n * math.sin(math.radians(lat))) / n, math.radians(lon) * n
        return r * math.sin(angle), math.sqrt(c) / n - r * math.cos(angle)

    (x, y), (x0, y0), k = raw(longitude + rotate, latitude), raw(lon0, lat0), SCALE * size
    return CENTRE[0] + right * SCALE + k * (x - x0), CENTRE[1] + down * SCALE - k * (y - y0)


def number(value: Any) -> float | int | str | None:
    """A number for JSON: None if missing, 'inf' or '-inf' if infinite, a whole number without its '.0'."""
    if pd.isna(value):
        return None
    if math.isinf(value):
        return "inf" if value > 0 else "-inf"
    return int(value) if float(value).is_integer() else float(value)


def text(value: Any) -> str | None:
    """Text for JSON: None if missing, dates as 2024-06-30."""
    if pd.isna(value):
        return None
    return value.strftime("%Y-%m-%d") if isinstance(value, pd.Timestamp) else str(value)


def table(df: pd.DataFrame, texts: list[str], flags: list[str], numbers: list[str]) -> dict[str, list]:
    """The chosen columns as lists, one value per row."""
    return {**{c: [text(v) for v in df[c]] for c in texts},
            **{c: [None if pd.isna(v) else int(v) for v in df[c]] for c in flags},
            **{c: [number(v) for v in df[c]] for c in numbers}}


def hospitals(matches: pd.DataFrame) -> dict[str, list]:
    """Every hospital's inputs, plus its place on the map (x and y, None if it could not be located)."""
    df = matches.sort_values("ccn")
    places = [(None, None) if pd.isna(lat) else tuple(round(v, 2) for v in project(lon, lat, state))
              for lon, lat, state in zip(df["longitude"], df["latitude"], df["state"])]
    return {**table(df, TEXT, TRUE_FALSE, NUMBERS), "x": [x for x, _ in places], "y": [y for _, y in places]}


def history(years: pd.DataFrame, years_shown: int) -> dict[str, list]:
    """Every hospital's figures for its most recent years of cost reports (see history.shown), latest first."""
    df = shown(years, years_shown).sort_values(["ccn", "file_year"], ascending=[True, False])
    return table(df, HISTORY_TEXT, HISTORY_TRUE_FALSE, HISTORY_NUMBERS)


def form_line(cell: hcris.Cell) -> str:
    """Where a figure sits on the cost report form, such as 'G-3 line 3'."""
    lines = [str(int(line)) for line in cell.lines]
    return f"{WORKSHEETS[cell.worksheet]} line{'s' if len(lines) > 1 else ''} {', '.join(lines)}"


def form_lines() -> dict[str, str]:
    """The form line behind each figure the page shows straight from the cost report."""
    names = ["net_patient_revenue", "operating_expense", "net_income", "depreciation", "salaries", "medicaid_net_revenue",
             "total_fixed_assets"]
    return {**{name: form_line(hcris.CHECKS[name]) for name in names},
            "interest_expense": f"{form_line(hcris.FIELDS['interest_ws_a'])} + {form_line(hcris.FIELDS['interest_a7_booked'])}",
            "current_portion_ltd": form_line(hcris.CHECKS["notes_loans_short_term"]),
            "days": form_line(hcris.CHECKS["days_total"])}


def basis(terms: dict) -> str:
    """Where a loan's rate and term come from, in a few words, such as 'sourced, October 2026'."""
    rate, term = terms["rate_basis"], terms["term_basis"]
    dated = f"{rate}, {date.fromisoformat(terms['as_of']):%B %Y}" if rate == "sourced" else rate
    return dated if rate == term else f"rate {dated}; term {term}"


def capital_types(cfg: dict) -> dict[str, dict]:
    """Each capital type's terms, with the all-in rate and where they come from."""
    return {key: {"label": t["label"], "all_in_rate": stress.all_in_rate(t), "term_years": t["term_years"], "basis": basis(t)}
            for key, t in cfg["capital_types"].items()}


HUD_RULE = "https://www.law.cornell.edu/cfr/text/24/242.16"
HUD_PROJECTED = 1.40  # 24 CFR 242.16(a)(4)(ii). Mentioned on the page, not used in any calculation
USDA_GUARANTEED = 50_000  # 7 U.S.C. 1991(a)(13)(C), for loans USDA guarantees. Mentioned on the page, not used
WHAT_IF = "published figure, used as a what-if"
RATE_LINKS = {  # the page behind each rate in config.yaml, as listed in README.md
    "usda_community_facilities": ("USDA", "https://www.rd.usda.gov/programs-services/community-facilities/community-facilities-direct-loan-grant-program"),
    "cdfi_nmtc": ("CDFI Fund", "https://www.cdfifund.gov/documents/data-releases"),
    "hud_242": ("Federal Register", "https://www.govinfo.gov/content/pkg/FR-2025-06-26/html/2025-11808.htm"),
    "bank_loan": ("Federal Reserve data", "https://fred.stlouisfed.org/series/DPRIME"),
    "tax_exempt_bonds": ("Piper Sandler", "https://www.pipersandler.com/sites/default/files/document/whu113026.pdf"),
    "sale_leaseback": ("Northmarq", "https://www.northmarq.com/insights/research/healthcare-vital-signs-investors-buying-income"),
}


def sources(cfg: dict) -> list[dict[str, str]]:
    """The page's table of where each number comes from. Values are read from config.yaml; README.md says more."""
    shocks, ladder = cfg["stress"]["scenarios"]["combined"], cfg["capital_ladder"]
    hud, bond, lease = ladder["hud_bank"], ladder["bonds"], ladder["sale_leaseback"]
    rows = [
        ("Medicaid revenue cut", f"{shocks['medicaid_cut']:.0%}", WHAT_IF, "The 2025 reconciliation law: $911B less federal "
         "Medicaid spending over 2025–2034 by the Congressional Budget Office's estimate, which KFF puts at 14% of federal "
         "Medicaid spending. State spending is not in that figure.", "KFF",
         "https://www.kff.org/medicaid/allocating-cbos-estimates-of-federal-medicaid-spending-reductions-across-the-states-enacted-reconciliation-package/"),
        ("Drop in patients", f"{shocks['volume_drop']:.0%}", WHAT_IF, "Fall in U.S. hospitals' adjusted discharges, "
         "January–November 2020 against 2019.", "Kaufman Hall",
         "https://www.kaufmanhall.com/sites/default/files/documents/2020-12/Dec.%202020%20National%20Hospital%20Flash%20Report_KaufmanHall.pdf"),
        ("Rise in salaries", f"{shocks['labor_increase']:.0%}", WHAT_IF, "Largest 12-month rise in private hospital wages and "
         "salaries in ten years, to the third quarter of 2022.", "Bureau of Labor Statistics",
         "https://data.bls.gov/timeseries/CIU2026220000000I"),
        ("Costs that fall with volume", f"{cfg['stress']['variable_cost_share']:.0%}", "assumption", "No public figure was "
         "found. A 1999 study of one Chicago hospital put short-run variable costs nearer 16%, which would make the drop in "
         "patients much harsher.", "", ""),
        ("Required cushion on payments", f"{cfg['stress']['target_dscr']:.2f}x", "sourced", "HUD Section 242's minimum for "
         f"current debt service coverage. HUD also looks for {HUD_PROJECTED:.2f}x or more in projected coverage.",
         "24 CFR 242.16", HUD_RULE),
        ("USDA town size", f"{ladder['usda']['max_town_population']:,} people or fewer", "sourced", "Limit for direct Community "
         f"Facilities loans and grants. For loans USDA only guarantees it is {USDA_GUARANTEED:,}, which is not tested here.",
         "7 U.S.C. 1991(a)(13)(C)", "https://www.law.cornell.edu/uscode/text/7/1991"),
        ("Owner, for bonds and USDA loans", "public or nonprofit", "sourced", "Hospital bonds need a 501(c)(3) or government "
         "owner. USDA lends to public bodies, nonprofits and tribes (7 CFR 1942.17(b)).", "26 U.S.C. 145",
         "https://www.law.cornell.edu/uscode/text/26/145"),
        ("CDFI / New Markets location", "low-income census tract", "sourced",
         "The list of New Markets Tax Credit low-income communities.", "CDFI Fund", "https://www.cdfifund.gov/documents/geographic-reports"),
        ("HUD / bank tests", f"margin {hud['min_operating_margin']:.0%} or more, coverage {hud['min_debt_service_coverage']:.2f}x or more, "
         f"over {hud['years']} years", "sourced for HUD, assumption for banks", "HUD Section 242's financial tests, with its "
         "turnaround exceptions. Banks publish no standard, so the same tests stand in for theirs. Headroom must also stay "
         "positive in the bad year, which is this tool's own condition.", "24 CFR 242.16(a)(2)", HUD_RULE),
        ("Bond coverage", f"{bond['min_stressed_debt_service_coverage']:.1f}x in the bad year", "sourced",
         "Fitch's median for BBB-rated nonprofit hospitals, average of fiscal years 2021 and 2022.", "Copy posted by the Vermont Legislature",
         "https://legislature.vermont.gov/Documents/2026/Workgroups/Senate%20Health%20and%20Welfare/Bills/H.482/Witness%20Documents/H.482~Nancy%20Kane~2023%20Median%20Ratios-%20Not-for-Profit%20Hospitals%20and%20Healthcare%20Systems~5-6-2025.pdf"),
        ("Bond size floor", f"{matcher.money(bond['min_net_patient_revenue'])} net patient revenue", "placeholder",
         "No public minimum size for issuing bonds was found.", "", ""),
        ("Sale-leaseback coverage", f"{lease['min_combined_rent_coverage']:.1f}x in the bad year", "sourced, then converted",
         "Coverage of this landlord's acute care tenants, 12 months to the first quarter of 2026, converted to after management fees.",
         "Medical Properties Trust", "https://s206.q4cdn.com/146646187/files/doc_financials/2026/q2/2Q-2026-Supplemental-FINAL.pdf"),
    ]
    rates = [(t["label"], f"{stress.all_in_rate(t):.2%}, {t['term_years']} years", basis(t), " ".join(t["source"].split()),
              *RATE_LINKS[key]) for key, t in cfg["capital_types"].items()]
    return [dict(zip(("setting", "value", "basis", "source", "link", "url"), row, strict=True)) for row in rows + rates]


def settings(cfg: dict) -> dict[str, Any]:
    """Every number and shared phrase the page needs. Nothing here is typed into the website itself."""
    base, combined = cfg["stress"], cfg["stress"]["scenarios"]["combined"]
    return {
        "start": {"medicaid_cut": combined["medicaid_cut"], "volume_drop": combined["volume_drop"],
                  "labor_increase": combined["labor_increase"], "target_dscr": base["target_dscr"],
                  "variable_cost_share": base["variable_cost_share"]},
        "sliders": cfg["dashboard"]["sliders"],
        "bands": cfg["dashboard"]["headroom_margin_bands"],
        "meaningful_ranges": cfg["dashboard"]["meaningful_ranges"],
        "band_labels": dashboard.band_labels(cfg["dashboard"]["headroom_margin_bands"]),
        "ladder": cfg["capital_ladder"],
        "capital_types": capital_types(cfg),
        "match_labels": matcher.LABELS,
        "rungs": list(matcher.LADDER),
        "sale_leaseback_warning": matcher.SALE_LEASEBACK_WARNING,
        "states": {code: {"fips": fips, "name": name} for code, (fips, name) in states.STATES.items()},
        "form_lines": form_lines(),
        "sources": sources(cfg),
        "disclaimer": dashboard.DISCLAIMER,
    }


def write(folder: Path, name: str, content: dict) -> Path:
    """Save one JSON file, compactly. Python writes each number in full, so nothing is rounded."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_text(json.dumps(content, separators=(",", ":"), ensure_ascii=False, allow_nan=False),
                    encoding="utf-8", newline="\n")
    return path
