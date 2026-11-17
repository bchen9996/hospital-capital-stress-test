"""Run Phase 2: compute financial metrics for in-scope hospitals.

Usage:  python scripts/phase2.py      (run scripts/phase1.py first)
"""

import sys
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hcap import ingest, prepare, systems  # noqa: E402
from hcap.config import load_config  # noqa: E402

METRICS = [
    "operating_margin", "ebida", "days_cash_on_hand", "avg_age_of_plant",
    "debt_to_capitalization", "existing_debt_service", "medicaid_share_days", "medicare_share_days",
]
OUTPUT = [
    "ccn", "hospital_name", "city", "county", "ccn_facility_type", "hospital_type", "ownership",
    "star_rating", "rural_urban", "beds", "fy_begin", "fy_end", "period_days",
    "operating_revenue", "operating_expense", "net_income", "depreciation", "interest_expense",
    "cash", "temp_investments", "long_term_debt", "current_portion_ltd", "total_fund_balances",
    "accumulated_depreciation", "total_fixed_assets", "salaries", "medicaid_net_revenue", "total_patient_revenue",
    "net_patient_revenue", "other_income", "other_expenses", "total_expenses", "interest_source",
    "home_office_name", "system_name", "system_member",
    *METRICS, "flags",
]


def summary(result: pd.DataFrame) -> str:
    """Markdown summary: coverage and spread of each metric, and how often each flag fires."""
    stats = result[METRICS].describe(percentiles=[0.25, 0.5, 0.75]).T
    stats = stats[["count", "min", "25%", "50%", "75%", "max"]].rename(columns={"count": "hospitals with a value"})
    flags = result["flags"].str.split("; ").explode()
    flag_counts = flags[flags != ""].value_counts().rename_axis("flag").reset_index(name="hospitals")
    by_system = (result.assign(system=result["system_name"].fillna("(independent)"))
               .groupby("system").agg(hospitals=("ccn", "size"),
                                      debt_service_zero=("existing_debt_service", lambda x: int((x == 0).sum())),
                                      interest_estimated=("interest_source", lambda x: int((x == "estimated").sum())),
                                      interest_missing=("interest_source", lambda x: int((x == "missing").sum())))
               .sort_values("hospitals", ascending=False).reset_index())
    sources = result["interest_source"].value_counts().rename_axis("interest source").reset_index(name="hospitals")
    return "\n\n".join([
        f"# Phase 2 metrics summary\n\n{len(result)} hospitals in scope.",
        "## Coverage and spread\n\n" + stats.round(3).to_markdown(),
        "## Where interest expense came from\n\n" + sources.to_markdown(index=False),
        "## Health systems (home office named on Worksheet S-2)\n\n"
        "Independents include hospitals whose home office is only their own holding company.\n\n"
        + by_system.to_markdown(index=False),
        "## Flags\n\n" + flag_counts.to_markdown(index=False),
    ])


def main() -> None:
    cfg = load_config()
    data, scope, m = cfg["data"], cfg["scope"], cfg["metrics"]
    with duckdb.connect(str(ROOT / data["db_path"]), read_only=True) as con:
        hospitals = con.execute("SELECT * FROM hospitals").df()

    selected = prepare.select_reports(hospitals, scope["facility_types"], scope["min_period_days"])
    if m["blank_lines_are_zero_when_statement_filed"]:
        selected = prepare.fill_blank_lines(selected)
    selected = prepare.annualize(selected, m["days_in_year"])
    selected = systems.assign_systems(
        selected, cfg["systems"]["aliases"], cfg["systems"]["min_hospitals_in_state"])
    result = prepare.compute_metrics(
        selected, m["operating_revenue_includes_other_income"], m["days_in_year"],
        m["assume_zero_interest_when_no_debt"],
        m["estimated_interest_rate"] if m["estimate_missing_interest_from_debt"] else None,
    )[OUTPUT]

    ingest.write_duckdb(ROOT / data["db_path"], {"metrics": result})
    report_dir = ROOT / data["report_dir"]
    result.to_csv(report_dir / "phase2_metrics.csv", index=False)
    (report_dir / "phase2_summary.md").write_text(summary(result), encoding="utf-8")
    print(f"{len(hospitals)} reports -> {len(result)} hospitals in scope. Wrote table 'metrics', "
          "reports/phase2_metrics.csv and reports/phase2_summary.md")


if __name__ == "__main__":
    main()
