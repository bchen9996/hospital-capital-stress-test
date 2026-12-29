"""Run Phase 1: ingest, filter, join, store, and write the data quality report.

Usage:  python scripts/phase1.py
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hcap import certification, hcris, ingest, other_income, owners, quality  # noqa: E402
from hcap.config import load_config  # noqa: E402


def add_hcris(hospitals: pd.DataFrame, url: str, year: int, raw_dir: Path, m: dict) -> pd.DataFrame:
    """Download raw HCRIS, match each report by CCN + period, and attach the extra fields.

    `m` is config's `metrics`: its phrase lists sort other income and other expenses (see other_income.py)."""
    folder = hcris.unzip(ingest.download(url, raw_dir / "hcris" / f"HOSP10FY{year}.ZIP"))
    out = hcris.match_reports(hospitals, hcris.read_rpt(folder / f"HOSP10_{year}_rpt.csv"))
    cells = hcris.read_cells(
        folder / f"HOSP10_{year}_nmrc.csv",
        out["hcris_rpt_rec_num"].dropna().tolist(),
        hcris.worksheets_needed(),
    )
    checks = {**hcris.CHECKS, "gross_fixed_assets": hcris.GROSS_FIXED}
    out = out.merge(hcris.build_fields(cells, hcris.FIELDS), on="hcris_rpt_rec_num", how="left")
    out = out.merge(hcris.build_fields(cells, checks, prefix="hcris_"), on="hcris_rpt_rec_num", how="left")
    alpha, matched = folder / f"HOSP10_{year}_alpha.csv", out["hcris_rpt_rec_num"].dropna().tolist()
    labels = hcris.read_line_labels(alpha, matched, other_income.WORKSHEET)
    income = other_income.group_totals(other_income.other_income_lines(cells, labels), m["other_income_labels"])
    expenses = other_income.expense_totals(other_income.other_expense_lines(cells, labels), m["other_expense_labels"])
    out = out.merge(income, on="hcris_rpt_rec_num", how="left").merge(expenses, on="hcris_rpt_rec_num", how="left")
    home_office = hcris.read_home_office(alpha, matched)
    return out.merge(home_office, on="hcris_rpt_rec_num", how="left")


def section(title: str, frame: pd.DataFrame, note: str = "") -> str:
    """Render one report section as markdown."""
    body = frame.to_markdown(index=False) if len(frame) else "_None found._"
    return f"## {title} ({len(frame)})\n\n{note}\n\n{body}\n"


def by_state(hospitals: pd.DataFrame) -> pd.DataFrame:
    """Reports and hospitals per state, with how many matched each source."""
    return (hospitals.groupby("state")
            .agg(reports=("ccn", "size"), hospitals=("ccn", "nunique"),
                 matched_care_compare=("hgi_matched", "sum"), matched_hcris=("hcris_matched", "sum"))
            .reset_index())


def build_year(cost_raw: pd.DataFrame, hgi: pd.DataFrame, year: int, hcris_url: str,
               raw_dir: Path, q: dict, m: dict) -> pd.DataFrame:
    """One CMS file year: tidy the cost report, add period fields, join hospital info and
    attach the raw HCRIS fields. No value is replaced yet (see hcris.apply_newer_version)."""
    cost = ingest.tidy_cost_report(cost_raw)
    cost = ingest.add_period_fields(cost, q["full_year_min_days"], q["full_year_max_days"])
    return add_hcris(ingest.join_hgi(cost, hgi), hcris_url, year, raw_dir, m)


def load_earlier_years(earlier: dict, hgi: pd.DataFrame, raw_dir: Path, q: dict, prefer_hcris: bool,
                       m: dict) -> pd.DataFrame:
    """Every earlier year in config, built like the latest year and stacked with a `file_year` column."""
    frames = []
    for year, urls in sorted(earlier.items()):
        raw = ingest.read_raw_csv(ingest.download(urls["cost_report_url"], raw_dir / f"CostReport_{year}_Final.csv"))
        frame = build_year(raw, hgi, int(year), urls["hcris_url"], raw_dir, q, m)
        if prefer_hcris:
            frame = hcris.apply_newer_version(frame, list(hcris.CHECKS))
        frames.append(frame.assign(file_year=int(year)))
        print(f"Cost report {year}: {len(frame)} reports.", flush=True)
    return pd.concat(frames, ignore_index=True)


def load_owners(data: dict, raw_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Download the CMS ownership and enrollment files. Returns the organizations behind several hospitals, and whether
    each hospital enrolled as for-profit."""
    owner_file, enrollments = (
        ingest.read_raw_csv(ingest.download(data[key], raw_dir / "ownership" / data[key].rsplit("/", 1)[-1]))
        for key in ("owners_url", "enrollments_url"))
    return owners.hospital_owners(owner_file, enrollments), owners.enrolled_as(enrollments)


def load_medicare_status(data: dict, raw_dir: Path) -> pd.DataFrame:
    """Download CMS's Provider of Services file and keep each hospital number's status and replacement."""
    url = data["provider_of_services_url"]
    return certification.read_status(ingest.read_raw_csv(ingest.download(url, raw_dir / url.rsplit("/", 1)[-1])))


def reports_filed(year: int, raw_dir: Path) -> pd.DataFrame:
    """Every report in one year's raw HCRIS, however short, including those the public file leaves out.
    The file is already unzipped by add_hcris."""
    return hcris.read_rpt(raw_dir / "hcris" / f"HOSP10_{year}_rpt.csv")[["ccn", "fy_begin", "fy_end"]]


def main() -> None:
    cfg = load_config()
    data, q, m = cfg["data"], cfg["quality"], cfg["metrics"]
    raw_dir = ROOT / data["raw_dir"]
    year = data["cost_report_year"]

    cost_raw = ingest.read_raw_csv(ingest.download(data["cost_report_url"], raw_dir / f"CostReport_{year}_Final.csv"))
    hgi_raw = ingest.read_raw_csv(ingest.download(data["hgi_url"], raw_dir / "Hospital_General_Information.csv"))

    print(f"Cost report {year}: {cost_raw.shape[0]} rows x {cost_raw.shape[1]} columns. Actual column names:")
    for i, name in enumerate(cost_raw.columns, 1):
        print(f"  {i:>3}. {name}")

    # Every state is loaded: health-system membership is counted nationwide in Phase 2,
    # which then keeps only the states named in config.yaml.
    hgi = ingest.tidy_hgi(hgi_raw)
    hospitals = build_year(cost_raw, hgi, year, data["hcris_url"], raw_dir, q, m)
    # Agreement is measured before any value is replaced.
    agreement = quality.hcris_agreement(hospitals, list(hcris.CHECKS))
    prefer_hcris = data["prefer_hcris_when_versions_differ"]
    if prefer_hcris:
        hospitals = hcris.apply_newer_version(hospitals, list(hcris.CHECKS))
    # Earlier years feed only HUD's three-year test, the cap on non-operating income, the share that
    # estimates loan principal, the check for years whose revenue and expenses do not fit, and the reports.
    history = load_earlier_years(data.get("earlier_years") or {}, hgi, raw_dir, q, prefer_hcris, m)
    hospital_owners, enrolled_as = load_owners(data, raw_dir)
    medicare_status = load_medicare_status(data, raw_dir)
    every_year = pd.concat([hospitals.assign(file_year=year), history], ignore_index=True)

    ingest.write_duckdb(ROOT / data["db_path"], {
        "cost_report_raw": cost_raw,
        "hgi_raw": hgi_raw,
        "hospitals": hospitals,
        "hospitals_history": history,
        "hospital_owners": hospital_owners,
        "enrolled_as": enrolled_as,
        "medicare_status": medicare_status,
        "reports_filed": reports_filed(year, raw_dir),
    })

    report = "\n".join([
        f"# Phase 1 data quality report: all states, cost report file {year}\n",
        f"{len(hospitals)} cost reports for {hospitals['ccn'].nunique()} hospitals (CCNs), every facility "
        f"type. {int(hospitals['hgi_matched'].sum())} matched to Hospital General Information; "
        f"{int(hospitals['hcris_matched'].sum())} matched to raw HCRIS, of which "
        f"{int(hospitals['hcris_same_version'].sum())} are the same version of the report.\n",
        section("Reports by state", by_state(hospitals),
                "All facility types. Phase 2 narrows to the in-scope types and the states in config.yaml."),
        section("Raw HCRIS: fields added", quality.missing_summary(hospitals, quality.HCRIS_FIELDS),
                "Three candidate interest measures are pulled; none has been chosen yet. "
                "A blank means the hospital reported nothing in that cell."),
        section("Raw HCRIS: agreement with the public file on shared cells",
                agreement,
                "Same-version rows prove the parsing. Different-version rows show how much a report "
                "changed between the two CMS snapshots; for those reports the HCRIS value is used."),
        section("Raw HCRIS: fixed-asset roll-up failures", quality.fixed_asset_rollup(hospitals),
                "Gross fixed assets minus accumulated depreciation should equal Worksheet G line 30."),
        section("Raw HCRIS: no matching record", quality.unmatched_hcris(hospitals)),
        section("Missing values in Phase 2 fields", quality.missing_summary(hospitals, quality.PHASE2_FIELDS),
                "Blank cells are left blank. A blank may mean zero or may mean not reported; the file does not say which."),
        section("Negative values where none should exist",
                quality.negative_values(hospitals, [*quality.NON_NEGATIVE_FIELDS, *quality.HCRIS_FIELDS])),
        section("Failed consistency checks", quality.impossible_values(hospitals, q["balance_tolerance_dollars"])),
        section("Partial-year or odd-length reports", quality.partial_year(hospitals),
                f"Outside {q['full_year_min_days']}-{q['full_year_max_days']} days."),
        section("Hospitals with more than one report", quality.duplicate_ccn(hospitals)),
        section("No match in Hospital General Information", quality.unmatched_hgi(hospitals),
                "These have no hospital type, star rating, or Care Compare address."),
        section("Ownership records", quality.owner_coverage(hospitals, hospital_owners),
                "From CMS's Hospital All Owners and Hospital Enrollments files. Any size of stake counts here; "
                "Phase 2 applies the majority test, to find system hospitals their home office did not place. "
                "Hospitals report their own owners, and some report none."),
        section("Medicare numbers that have ended", quality.ended_numbers(hospitals, medicare_status),
                "From CMS's Provider of Services file, by status code: 00 active; 01 merger or closure; 02-04 left "
                "voluntarily; 05-06 removed by CMS; 07 status change, usually to a new number. Phase 2 uses these to "
                "drop double counts and connect earlier years, and Phase 4 to give closed hospitals no match."),
        section("Every year loaded",
                quality.year_coverage(every_year),
                "The earlier files are read and matched to raw HCRIS the same way as the latest. They feed "
                "only HUD Section 242's three-year test, the cap on non-operating income, the share that estimates "
                "loan principal and the three-year figures in the reports."),
        section("Other income by kind, every facility type", quality.other_income_by_year(every_year),
                "Billions of dollars, from Worksheet G-3 lines 6 to 24, sorted by the rules in config.yaml "
                "(`metrics.other_income_labels`). The last column counts reports whose lines do not add up to "
                "the total on line 25, including reports with no HCRIS record."),
        section("Other expenses by kind, every facility type", quality.other_expenses_by_year(every_year),
                "Billions of dollars, from Worksheet G-3 line 27, sorted by label (`metrics.other_expense_labels`). "
                "The last column counts reports whose lines do not add up to the total on line 28."),
    ])
    out = ROOT / data["report_dir"] / "phase1_data_quality.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report, encoding="utf-8")
    print(f"\nWrote {out.relative_to(ROOT)} and {data['db_path']}")


if __name__ == "__main__":
    main()
