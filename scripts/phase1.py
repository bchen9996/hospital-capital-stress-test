"""Run Phase 1: ingest, filter, join, store, and write the data quality report.

Usage:  python scripts/phase1.py
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hcap import certification, columns, hcris, ingest, other_income, owners, quality  # noqa: E402
from hcap.config import load_config, newest_file_years  # noqa: E402

REPORT_KEY = ["ccn", "fy_begin", "fy_end"]


def read_public_file(url: str, year: int, raw_dir: Path) -> pd.DataFrame:
    """CMS's public-use file for one year, exactly as downloaded."""
    return ingest.read_raw_csv(ingest.download(url, raw_dir / f"CostReport_{year}_Final.csv"))


def print_columns(raw: pd.DataFrame, year: int) -> None:
    """Show a public-use file's actual column names (columns.py was written from them, and ingest.check_columns checks them)."""
    print(f"CMS's public-use file for {year}: {raw.shape[0]} rows x {raw.shape[1]} columns. Actual column names:")
    for i, name in enumerate(raw.columns, 1):
        print(f"  {i:>3}. {name}")


def overlaps(reports: pd.DataFrame, others: pd.DataFrame) -> pd.Series:
    """True for each of the `reports` that shares at least one day with one of the same hospital's `others`."""
    pairs = reports[REPORT_KEY].reset_index().merge(others[REPORT_KEY], on="ccn", suffixes=("", "_other"))
    shared = (pairs["fy_begin"] <= pairs["fy_end_other"]) & (pairs["fy_begin_other"] <= pairs["fy_end"])
    return pd.Series(reports.index.isin(pairs.loc[shared, "index"]), index=reports.index)


def every_report(public: pd.DataFrame | None, rebuilt: pd.DataFrame) -> pd.DataFrame:
    """All of one year's reports: those in the public-use file, then the raw ones it leaves out.

    `public` is None for a year CMS has not summarised yet. `from_raw` marks the reports taken from `rebuilt`
    (hcris.summary_file). A listed report gives way to a raw one the file leaves out for the same days: CMS has since
    corrected its dates.
    """
    if public is None:
        return rebuilt.assign(from_raw=True)
    in_raw, listed = (pd.MultiIndex.from_frame(a[REPORT_KEY]).isin(pd.MultiIndex.from_frame(b[REPORT_KEY]))
                      for a, b in ((public, rebuilt), (rebuilt, public)))
    added = rebuilt[~listed]
    corrected = pd.Series(~in_raw, index=public.index) & overlaps(public, added)
    return pd.concat([public[~corrected].assign(from_raw=False), added.assign(from_raw=True)], ignore_index=True)


def add_hcris(reports: pd.DataFrame, raw: hcris.RawYear, rebuilt: pd.DataFrame, m: dict) -> pd.DataFrame:
    """Match each report to raw HCRIS by CCN + period, and attach the fields the public-use file lacks.

    The columns it does have are attached too, as raw HCRIS gives them (prefix `hcris_`). `m` is config's `metrics`:
    its phrase lists sort other income and other expenses (see other_income.py).
    """
    income = other_income.other_income_lines(raw.cells, raw.labels)
    expenses = other_income.other_expense_lines(raw.cells, raw.labels)
    again = rebuilt.drop(columns=["rpt_rec_num", *REPORT_KEY]).add_prefix("hcris_")
    out = hcris.match_reports(reports, raw.rpt)
    for part in [
        hcris.build_fields(raw.cells, hcris.FIELDS),
        hcris.build_fields(raw.cells, {"gross_fixed_assets": hcris.GROSS_FIXED}, prefix="hcris_"),
        again.assign(hcris_rpt_rec_num=rebuilt["rpt_rec_num"]),
        other_income.group_totals(income, m["other_income_labels"]),
        other_income.expense_totals(expenses, m["other_expense_labels"]),
        raw.text[["hcris_rpt_rec_num", *hcris.HOME_OFFICE_TEXT]],
    ]:
        out = out.merge(part, on="hcris_rpt_rec_num", how="left")
    return out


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


def build_year(year: int, urls: dict[str, str], hgi: pd.DataFrame, raw_dir: Path, q: dict, m: dict) -> pd.DataFrame:
    """One CMS file year: every report with its period fields, hospital info and raw HCRIS fields. No value is
    replaced yet (see hcris.apply_newer_version).

    `urls` is the year's entry under `cost_reports` in config. Without a cost_report_url, every report comes from raw HCRIS.
    """
    raw = hcris.read_year(hcris.unzip(ingest.download(urls["hcris_url"], raw_dir / "hcris" / f"HOSP10FY{year}.ZIP")), year)
    rebuilt, url = hcris.summary_file(raw), urls.get("cost_report_url")
    public = ingest.tidy_cost_report(read_public_file(url, year, raw_dir)) if url else None
    reports = ingest.add_period_fields(every_report(public, rebuilt), q["full_year_min_days"], q["full_year_max_days"])
    out = add_hcris(ingest.join_hgi(reports, hgi), raw, rebuilt, m).assign(file_year=year)
    print(f"Cost report {year}: {len(out)} reports, {int(out['from_raw'].sum())} of them from raw HCRIS only.", flush=True)
    return out


def newest_reports(years: dict[int, pd.DataFrame], newest_years: list[int]) -> pd.DataFrame:
    """For the quality checks: every report in the latest file, then those in the next one of hospitals the latest
    one does not have, and so on through `newest_years` (latest first)."""
    checked = years[newest_years[0]]
    for year in newest_years[1:]:
        checked = pd.concat([checked, years[year][~years[year]["ccn"].isin(checked["ccn"])]], ignore_index=True)
    return checked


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


def main() -> None:
    cfg = load_config()
    data, q, m = cfg["data"], cfg["quality"], cfg["metrics"]
    raw_dir = ROOT / data["raw_dir"]
    files, newest = data["cost_reports"], newest_file_years(data)
    hgi_raw = ingest.read_raw_csv(ingest.download(data["hgi_url"], raw_dir / "Hospital_General_Information.csv"))

    # Every state is loaded: health-system membership is counted nationwide in Phase 2,
    # which then keeps only the states named in config.yaml.
    hgi = ingest.tidy_hgi(hgi_raw)
    years = {year: build_year(year, files[year], hgi, raw_dir, q, m) for year in sorted(files, reverse=True)}
    # Agreement is measured before any value is replaced, on the latest year CMS has summarised.
    summarised = max(year for year in files if files[year].get("cost_report_url"))
    cost_raw = read_public_file(files[summarised]["cost_report_url"], summarised, raw_dir)
    print_columns(cost_raw, summarised)
    agreement = quality.hcris_agreement(years[summarised], columns.SUMMARY_COLUMNS)
    fields = list(hcris.CHECKS) if data["prefer_hcris_when_versions_differ"] else []
    years = {year: hcris.apply_newer_version(frame, fields) for year, frame in years.items()}
    hospital_owners, enrolled_as = load_owners(data, raw_dir)
    medicare_status = load_medicare_status(data, raw_dir)
    every_year, hospitals = pd.concat(years.values(), ignore_index=True), newest_reports(years, newest)

    ingest.write_duckdb(ROOT / data["db_path"], {
        "cost_report_raw": cost_raw,
        "hgi_raw": hgi_raw,
        "cost_reports": every_year,
        "hospital_owners": hospital_owners,
        "enrolled_as": enrolled_as,
        "medicare_status": medicare_status,
    })

    report = "\n".join([
        f"# Phase 1 data quality report: all states, cost report file{'s' if len(newest) > 1 else ''} "
        f"{', '.join(map(str, newest))}\n",
        f"{len(hospitals)} cost reports for {hospitals['ccn'].nunique()} hospitals (CCNs), every facility type: each "
        f"hospital's newest, from the latest of {'these files' if len(newest) > 1 else 'this file'} that has one. "
        f"{int(hospitals['from_raw'].sum())} come from raw HCRIS, because CMS's public-use file does not have them. "
        f"{int(hospitals['hgi_matched'].sum())} matched to Hospital General Information; "
        f"{int(hospitals['hcris_matched'].sum())} matched to raw HCRIS, of which "
        f"{int(hospitals['hcris_same_version'].sum())} are the same version of the report.\n",
        section("Reports by state", by_state(hospitals),
                "All facility types. Phase 2 narrows to the in-scope types and the states in config.yaml."),
        section("Raw HCRIS: fields added", quality.missing_summary(hospitals, quality.HCRIS_FIELDS),
                "Three candidate interest measures are pulled; none has been chosen yet. "
                "A blank means the hospital reported nothing in that cell."),
        section(f"Raw HCRIS: agreement with CMS's public-use file, {summarised}",
                agreement,
                "Every column this tool reads from the public-use file, rebuilt from raw HCRIS. Same-version rows prove "
                "the rebuilding, which supplies every report of a year CMS has not summarised yet. Different-version "
                "rows show how much a report changed between the two CMS snapshots; for those reports the HCRIS value "
                "of the financial fields is used."),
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
                "A CMS file holds the reports whose fiscal year begins in that federal fiscal year (October to "
                "September). Every file is read the same way. Phase 2 judges each hospital on its newest usable report."),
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
