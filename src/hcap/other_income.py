"""Sort a hospital's "other income" and "other expenses" into operating and non-operating money.

Worksheet G-3 of the cost report lists other income line by line (lines 6 to 24), and
hospitals type their own label for each entry on the catch-all line 24. HUD's definition of
operating margin (24 CFR 242.1) counts patient-related activities such as the cafeteria and
parking, and leaves out general contributions, investment gains, endowment income and income
from related entities. This module applies that split. The label lists are in config.yaml.

Line 27 lists other expenses the same way, each with a typed label. Income counted above often has its cost
there (a nursing home, say), so the operating ones belong in the operating margin too.
"""

import re

import pandas as pd

WORKSHEET = "G300000"
OPERATING, GOVERNMENT, NON_OPERATING = "operating", "government", "non_operating"
GROUPS = (OPERATING, GOVERNMENT, NON_OPERATING)
COLUMNS = {group: f"other_income_{group}" for group in GROUPS}
EXPENSE_COLUMNS = {group: f"other_expenses_{group}" for group in (OPERATING, NON_OPERATING)}

# 5-digit line codes: "02400" is line 24 and "02401" is subline 24.01.
FIRST_LINE, TOTAL_LINE = "00600", "02500"
FIRST_EXPENSE_LINE, EXPENSE_TOTAL_LINE = "02700", "02800"
GIFTS_AND_INVESTMENTS = ("006", "007")
GOVERNMENT_APPROPRIATIONS = "023"
CATCH_ALL = "024"
FIRST_COVID_SUBLINE = "02450"  # line 24.50, COVID-19 public health emergency funding


def matches_any(label: str, phrases: list[str]) -> bool:
    """Whether any phrase appears in the label at the start of a word, ignoring case."""
    return any(re.search(rf"\b{re.escape(phrase)}", label, re.IGNORECASE) for phrase in phrases)


def classify_label(label: str, phrases: dict[str, list[str]]) -> str:
    """The group for a write-in on line 24 or 27. A label that matches no list counts as operating."""
    for group in GROUPS:
        if matches_any(label, phrases.get(group, [])):
            return group
    return OPERATING


def classify(line: str, label: str | None, phrases: dict[str, list[str]]) -> str:
    """The group for one amount on Worksheet G-3 lines 6 to 24."""
    if line[:3] in GIFTS_AND_INVESTMENTS or line >= FIRST_COVID_SUBLINE:
        return NON_OPERATING
    if line[:3] == GOVERNMENT_APPROPRIATIONS:
        return GOVERNMENT
    if line[:3] == CATCH_ALL:
        return classify_label(label or "", phrases)
    return OPERATING


def lines_between(cells: pd.DataFrame, labels: pd.DataFrame, first: str, total: str) -> pd.DataFrame:
    """Every amount from line `first` up to (not including) `total`, with its typed label (None if blank).

    Columns rpt, line, val, label. `cells` comes from hcris.read_cells and `labels` from hcris.read_line_labels.
    """
    wanted = ((cells["ws"] == WORKSHEET) & (cells["col"] == "00100")
              & (cells["line"] >= first) & (cells["line"] < total))
    out = cells.loc[wanted, ["rpt", "line", "val"]].merge(labels, on=["rpt", "line"], how="left", validate="m:1")
    return out.assign(label=out["label"].astype(object).where(out["label"].notna(), None))


def other_income_lines(cells: pd.DataFrame, labels: pd.DataFrame) -> pd.DataFrame:
    """Every other-income amount (lines 6 to 24) with its typed label."""
    return lines_between(cells, labels, FIRST_LINE, TOTAL_LINE)


def other_expense_lines(cells: pd.DataFrame, labels: pd.DataFrame) -> pd.DataFrame:
    """Every other-expense amount (line 27 and its sublines) with its typed label."""
    return lines_between(cells, labels, FIRST_EXPENSE_LINE, EXPENSE_TOTAL_LINE)


def totals_by_group(lines: pd.DataFrame, groups: list[str], columns: dict[str, str]) -> pd.DataFrame:
    """One row per report with a dollar total for each group in `columns` (zero where a group is empty)."""
    wide = lines.assign(group=groups).pivot_table(index="rpt", columns="group", values="val", aggfunc="sum")
    wide = wide.reindex(columns=list(columns)).fillna(0.0).rename(columns=columns)
    return wide.rename_axis(index="hcris_rpt_rec_num", columns=None).reset_index()


def group_totals(lines: pd.DataFrame, phrases: dict[str, list[str]]) -> pd.DataFrame:
    """Other income per report, by group. `lines` comes from other_income_lines."""
    return totals_by_group(
        lines, [classify(line, label, phrases) for line, label in zip(lines["line"], lines["label"])], COLUMNS)


def expense_totals(lines: pd.DataFrame, phrases: dict[str, list[str]]) -> pd.DataFrame:
    """Other expenses per report, by group. `lines` comes from other_expense_lines."""
    return totals_by_group(lines, [classify_label(label or "", phrases) for label in lines["label"]], EXPENSE_COLUMNS)


def itemised_difference(df: pd.DataFrame) -> pd.Series:
    """Total other income (line 25) minus the three groups. Not zero means the lines do not explain the total."""
    return df["other_income"].fillna(0) - df[list(COLUMNS.values())].fillna(0).sum(axis=1)


def expense_difference(df: pd.DataFrame) -> pd.Series:
    """Total other expenses (line 28) minus the two groups. Not zero means the lines do not explain the total."""
    return df["other_expenses"].fillna(0) - df[list(EXPENSE_COLUMNS.values())].fillna(0).sum(axis=1)
