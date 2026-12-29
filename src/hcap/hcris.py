"""Pull fields the CMS public-use file lacks from raw HCRIS (Form CMS-2552-10).

Raw HCRIS is three header-less CSVs per fiscal year:
  *_rpt.csv   one row per cost report (record number, CCN, period, status)
  *_nmrc.csv  one row per numeric cell (record number, worksheet, line, column, value)
  *_alpha.csv one row per text cell
Line and column codes are 5 digits: line "01400" is line 14, "01401" is subline 14.01;
column "00100" is column 1.

CMS also summarises these reports in the public-use file that columns.py describes, but months later. summary_file
rebuilds that file's columns from the raw cells, for reports CMS has not summarised yet.
"""

import zipfile
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

import duckdb
import pandas as pd

from hcap import columns


@dataclass(frozen=True)
class Cell:
    """A set of worksheet cells that are summed into one field.

    lines: 3-digit line prefixes, so sublines are included ("014" matches 14 and 14.01).
    cols: full 5-digit column codes.
    sign: -1 flips contra-asset lines (reported negative) to a positive number.
    """

    worksheet: str
    lines: tuple[str, ...]
    cols: tuple[str, ...]
    sign: int = 1


_G_FUNDS = ("00100", "00200", "00300", "00400")  # general, specific purpose, endowment, plant

# New fields. Line labels were confirmed against the HCRIS alpha file ("11300INTEREST EXPENSE")
# and the fixed-asset roll-up (gross lines + these contra lines = G line 30).
FIELDS: dict[str, Cell] = {
    # Worksheet G, "accumulated depreciation" line under each depreciable asset class.
    "accumulated_depreciation": Cell(
        "G000000", ("014", "016", "018", "020", "022", "024", "026", "028"), _G_FUNDS, sign=-1),
    # Interest as booked in the trial balance, on the dedicated interest cost centre.
    "interest_ws_a": Cell("A000000", ("113",), ("00200",)),
    # Capital-related interest booked directly in the capital cost centres (A-7 Part II).
    "interest_a7_booked": Cell("A700002", ("003",), ("01100",)),
    # Capital-related interest after reclassifications and Medicare adjustments (A-7 Part III).
    "interest_a7_allowable": Cell("A700003", ("003",), ("01100",)),
}

# Cells that ALSO exist in the public-use file, at the locations its data dictionary gives.
# Two uses: (1) same-version reports must agree exactly, which proves the parsing;
# (2) when HCRIS holds a newer version of a report, these values replace the public file's.
CHECKS: dict[str, Cell] = {
    "cash": Cell("G000000", ("001",), _G_FUNDS),
    "temp_investments": Cell("G000000", ("002",), _G_FUNDS),
    "total_fixed_assets": Cell("G000000", ("030",), _G_FUNDS),
    "total_assets": Cell("G000000", ("036",), _G_FUNDS),
    "notes_loans_short_term": Cell("G000000", ("040",), _G_FUNDS),
    "mortgage_payable": Cell("G000000", ("046",), _G_FUNDS),
    "notes_payable": Cell("G000000", ("047",), _G_FUNDS),
    "unsecured_loans": Cell("G000000", ("048",), _G_FUNDS),
    "other_lt_liabilities": Cell("G000000", ("049",), _G_FUNDS),
    "total_lt_liabilities": Cell("G000000", ("050",), _G_FUNDS),
    "total_fund_balances": Cell("G000000", ("059",), _G_FUNDS),
    "total_patient_revenue": Cell("G300000", ("001",), ("00100",)),
    "net_patient_revenue": Cell("G300000", ("003",), ("00100",)),
    "operating_expense": Cell("G300000", ("004",), ("00100",)),
    "other_income": Cell("G300000", ("025",), ("00100",)),
    "other_expenses": Cell("G300000", ("028",), ("00100",)),
    "net_income": Cell("G300000", ("029",), ("00100",)),
    "depreciation": Cell("A700003", ("003",), ("00900",)),
    "salaries": Cell("A000000", ("200",), ("00100",)),
    "days_medicare": Cell("S300001", ("014",), ("00600",)),
    "days_medicaid": Cell("S300001", ("014",), ("00700",)),
    "days_total": Cell("S300001", ("014",), ("00800",)),
    "medicaid_net_revenue": Cell("S100001", ("002",), ("00100",)),
}

# The other cells of the public-use file, which summary_file needs to rebuild it. They sit where CMS's data dictionary
# says. The Phase 1 report compares every rebuilt column with CMS's own file.
SUMMARY: dict[str, Cell] = {
    "provider_type": Cell("S200001", ("003",), ("00400",)),
    "rural_urban": Cell("S200001", ("026",), ("00100",)),
    "fte": Cell("S300001", ("014",), ("01000",)),
    "beds": Cell("S300001", ("014",), ("00200",)),
    "total_costs": Cell("C000001", ("202",), ("00300",)),
    "total_current_assets": Cell("G000000", ("011",), _G_FUNDS),
    "total_current_liabilities": Cell("G000000", ("045",), _G_FUNDS),
    "total_liabilities": Cell("G000000", ("051",), _G_FUNDS),
    "total_liab_and_fund": Cell("G000000", ("060",), _G_FUNDS),
    "inpatient_revenue": Cell("G200000", ("028",), ("00100",)),
    "outpatient_revenue": Cell("G200000", ("028",), ("00200",)),
    "contractual_allowances": Cell("G300000", ("002",), ("00100",)),
    "net_income_patient_services": Cell("G300000", ("005",), ("00100",)),
    "total_income": Cell("G300000", ("026",), ("00100",)),
    "medicaid_charges": Cell("S100001", ("006",), ("00100",)),
}
RURAL_URBAN = {1: "U", 2: "R"}  # Worksheet S-2 line 26, as the public-use file spells it

# CMS's facility types, by the last four digits of the Medicare number. TC (transplant center) is any other number.
FACILITY_TYPES = {
    "STH": (1, 879), "ORD": (880, 899), "CAH": (1300, 1399), "RNMHC": (1990, 1999), "LTCH": (2000, 2299),
    "RH": (3025, 3099), "CH": (3300, 3399), "PH": (4000, 4499),
}
OTHER_FACILITY_TYPE = "TC"

# Gross fixed-asset lines on Worksheet G (land through non-depreciable minor equipment).
GROSS_FIXED = Cell(
    "G000000", ("012", "013", "015", "017", "019", "021", "023", "025", "027", "029"), _G_FUNDS)
# The whole income statement, because other_income.py sorts its write-in lines.
INCOME_STATEMENT = Cell("G300000", tuple(f"{line:03}" for line in range(1, 30)), ("00100",))
WANTED = [*FIELDS.values(), *CHECKS.values(), *SUMMARY.values(), GROSS_FIXED, INCOME_STATEMENT]

# Worksheet S-2 Part I, text cells: name -> (line, column). The first group is in the public-use file.
SUMMARY_TEXT: dict[str, tuple[str, str]] = {
    "hospital_name": ("00300", "00100"),
    "street": ("00100", "00100"),
    "city": ("00200", "00100"),
    "state": ("00200", "00200"),
    "zip": ("00200", "00300"),
    "county": ("00200", "00400"),
    "cbsa": ("00300", "00300"),
    "control_type": ("02100", "00100"),
}
# Line 140 asks "Are there any related organization or home office costs?" (column 1, Y/N) and gives the home office
# chain number (column 2); line 141 column 1 is the home office's name.
HOME_OFFICE_TEXT: dict[str, tuple[str, str]] = {
    "related_org_or_home_office": ("14000", "00100"),
    "home_office_chain": ("14000", "00200"),
    "home_office_name": ("14100", "00100"),
}
TEXT_WORKSHEET = "S200001"

RPT_COLUMNS = {0: "hcris_rpt_rec_num", 2: "ccn", 4: "hcris_status", 5: "fy_begin", 6: "fy_end", 7: "processed_on"}


@dataclass(frozen=True)
class RawYear:
    """One year's raw HCRIS files, cut down to the cells this tool reads. Every report is in all four."""

    rpt: pd.DataFrame  # one row per report (read_rpt)
    cells: pd.DataFrame  # one row per number (read_cells)
    text: pd.DataFrame  # one row per report: the Worksheet S-2 answers above (read_text)
    labels: pd.DataFrame  # one row per labelled line of Worksheet G-3 (read_line_labels)


def unzip(zip_path: Path) -> Path:
    """Extract a HCRIS zip next to itself. Returns the folder.

    Files already extracted from this zip are left alone. CMS updates a year's zip under the same name, so one that
    differs in size, or is older than the zip, is extracted again.
    """
    with zipfile.ZipFile(zip_path) as zf:
        for item in zf.infolist():
            done = zip_path.parent / item.filename
            if (not done.exists() or done.stat().st_size != item.file_size
                    or done.stat().st_mtime < zip_path.stat().st_mtime):
                zf.extract(item, zip_path.parent)
    return zip_path.parent


def read_year(folder: Path, year: int) -> RawYear:
    """Read one year's three unzipped files."""
    alpha = folder / f"HOSP10_{year}_alpha.csv"
    return RawYear(rpt=read_rpt(folder / f"HOSP10_{year}_rpt.csv"),
                   cells=read_cells(folder / f"HOSP10_{year}_nmrc.csv", WANTED),
                   text=read_text(alpha, {**SUMMARY_TEXT, **HOME_OFFICE_TEXT}),
                   labels=read_line_labels(alpha, INCOME_STATEMENT.worksheet))


def read_rpt(path: Path) -> pd.DataFrame:
    """Read the report index: record number, CCN, status code, reporting period and the day CMS processed it."""
    raw = pd.read_csv(path, header=None, dtype=str)
    out = raw[list(RPT_COLUMNS)].rename(columns=RPT_COLUMNS)
    for col in ("fy_begin", "fy_end", "processed_on"):
        out[col] = pd.to_datetime(out[col], format="%m/%d/%Y")
    return out


def match_reports(hospitals: pd.DataFrame, rpt: pd.DataFrame) -> pd.DataFrame:
    """Attach the HCRIS record for the same CCN and reporting period.

    The public-use file and HCRIS are different snapshots, so the record number can
    differ when a report was amended or settled in between. `hcris_same_version`
    says whether the record numbers agree.
    """
    out = hospitals.merge(rpt, on=["ccn", "fy_begin", "fy_end"], how="left", validate="one_to_one")
    out["hcris_matched"] = out["hcris_rpt_rec_num"].notna()
    out["hcris_same_version"] = out["hcris_rpt_rec_num"] == out["rpt_rec_num"]
    return out


def read_cells(nmrc_path: Path, wanted: Iterable[Cell]) -> pd.DataFrame:
    """Every numeric cell that one of the specs covers, for every report (long format)."""
    keys = {(spec.worksheet, line, col) for spec in wanted for line in spec.lines for col in spec.cols}
    con = duckdb.connect()
    con.register("keys", pd.DataFrame(sorted(keys), columns=["ws", "line", "col"]))
    schema = "{'rpt':'VARCHAR','ws':'VARCHAR','line':'VARCHAR','col':'VARCHAR','val':'DOUBLE'}"
    return con.execute(
        f"SELECT n.* FROM read_csv(?, header=false, columns={schema}) n "
        "SEMI JOIN keys k ON n.ws = k.ws AND n.line[:3] = k.line AND n.col = k.col",
        [str(nmrc_path)],
    ).df()


def sum_cell(sheet: pd.DataFrame, spec: Cell) -> pd.Series:
    """Sum the cells a spec describes, per report. Reports with no such cells are absent. `sheet`: one worksheet's cells."""
    mask = sheet["line"].str[:3].isin(spec.lines) & sheet["col"].isin(spec.cols)
    return spec.sign * sheet[mask].groupby("rpt")["val"].sum()


def build_fields(cells: pd.DataFrame, specs: dict[str, Cell], prefix: str = "") -> pd.DataFrame:
    """One row per report, one column per spec. Missing stays missing (never zero-filled)."""
    sheets = dict(tuple(cells.groupby("ws")))  # split first, because searching every cell for every spec is slow
    wide = pd.DataFrame({prefix + name: sum_cell(sheets.get(spec.worksheet, cells.iloc[:0]), spec) for name, spec in specs.items()})
    return wide.rename_axis("hcris_rpt_rec_num").reset_index()


def apply_newer_version(df: pd.DataFrame, fields: list[str]) -> pd.DataFrame:
    """Where HCRIS holds a different version of a report, take shared fields from HCRIS.

    Keeps every input consistent with the version that interest and accumulated
    depreciation were read from. The public-file value is kept in `<field>_public`.
    With no fields, nothing is replaced.
    """
    out = df.copy()
    newer = out["hcris_matched"] & ~out["hcris_same_version"] & bool(fields)
    for field in fields:
        out[f"{field}_public"] = out[field]
        out.loc[newer, field] = out.loc[newer, f"hcris_{field}"]
    out["values_from_hcris"] = newer
    return out


_ALPHA_SCHEMA = "{'rpt':'VARCHAR','ws':'VARCHAR','line':'VARCHAR','col':'VARCHAR','txt':'VARCHAR'}"


def read_text(alpha_path: Path, wanted: dict[str, tuple[str, str]]) -> pd.DataFrame:
    """One row per report: its Worksheet S-2 text answers, one column per name in `wanted` (name -> line, column).

    Blank answers stay missing. Names are kept exactly as filed (spelling varies).
    """
    con = duckdb.connect()
    con.register("keys", pd.DataFrame([(name, *cell) for name, cell in wanted.items()], columns=["name", "line", "col"]))
    cells = con.execute(
        f"SELECT a.rpt, k.name, nullif(trim(a.txt), '') AS txt FROM read_csv(?, header=false, columns={_ALPHA_SCHEMA}) a "
        "JOIN keys k ON a.line = k.line AND a.col = k.col WHERE a.ws = ?",
        [str(alpha_path), TEXT_WORKSHEET],
    ).df()
    wide = cells.pivot(index="rpt", columns="name", values="txt").reindex(columns=list(wanted))
    return wide.rename_axis(index="hcris_rpt_rec_num", columns=None).reset_index()


def read_line_labels(alpha_path: Path, worksheet: str) -> pd.DataFrame:
    """The text a hospital typed as a line's description (column 0): one row per report and line."""
    return duckdb.connect().execute(
        f"SELECT a.rpt, a.line, max(trim(a.txt)) AS label FROM read_csv(?, header=false, columns={_ALPHA_SCHEMA}) a "
        "WHERE a.ws = ? AND a.col = '00000' GROUP BY ALL",
        [str(alpha_path), worksheet],
    ).df()


def facility_type(ccn: pd.Series) -> pd.Series:
    """CMS's facility type for each Medicare number (see FACILITY_TYPES)."""
    last_four = ccn.str[-4:].astype(int)
    out = pd.Series(OTHER_FACILITY_TYPE, index=ccn.index, dtype=object)
    for name, (first, last) in FACILITY_TYPES.items():
        out[last_four.between(first, last)] = name
    return out


def summary_file(raw: RawYear) -> pd.DataFrame:
    """The columns this tool reads from CMS's public-use file, rebuilt from raw HCRIS: one row per report.

    Same names and types as ingest.tidy_cost_report, with the raw record number as `rpt_rec_num`.
    """
    out = raw.rpt.merge(build_fields(raw.cells, {**CHECKS, **SUMMARY}), on="hcris_rpt_rec_num", how="left")
    out = out.merge(raw.text[["hcris_rpt_rec_num", *SUMMARY_TEXT]], on="hcris_rpt_rec_num", how="left")
    provider_type = out["provider_type"].map(lambda code: None if pd.isna(code) else str(int(code)))
    out = out.assign(rpt_rec_num=out["hcris_rpt_rec_num"], ccn_facility_type=facility_type(out["ccn"]),
                     provider_type=provider_type, rural_urban=out["rural_urban"].map(RURAL_URBAN))
    return out[[*columns.COST_REPORT_TEXT, *columns.COST_REPORT_NUMERIC]]
