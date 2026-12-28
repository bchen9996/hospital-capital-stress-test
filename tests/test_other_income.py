"""Sorting other income into operating, government and non-operating money."""

import pandas as pd
import pytest

from hcap import other_income
from hcap.config import load_config

PHRASES = load_config()["metrics"]["other_income_labels"]
EXPENSE_PHRASES = load_config()["metrics"]["other_expense_labels"]


@pytest.mark.parametrize("line, group", [
    ("00600", "non_operating"), ("00700", "non_operating"), ("00701", "non_operating"),  # gifts, investments
    ("00800", "operating"), ("01200", "operating"), ("01400", "operating"),  # telephone, parking, meals
    ("01700", "operating"), ("02200", "operating"),  # drug sales, rent
    ("02300", "government"), ("02301", "government"),
    ("02450", "non_operating"), ("02499", "non_operating"),  # COVID-19 relief
])
def test_named_lines(line: str, group: str) -> None:
    assert other_income.classify(line, "CAFETERIA", PHRASES) == group


@pytest.mark.parametrize("label, group", [
    ("RETAIL PHARMACY", "operating"), ("340B REVENUE", "operating"), ("OTHER OPERATING REVENUE", "operating"),
    ("OTHER REVENUE", "operating"), ("MISC INCOME", "operating"), (None, "operating"), ("", "operating"),
    ("NET ASSETS RELEASED FROM RESTRICTION", "operating"),
    ("Investment income", "non_operating"), ("GAIN/LOSS ON SALE", "non_operating"),
    ("OTHER NON-OPERATING INCOME", "non_operating"), ("NONOPERATING INCOME", "non_operating"),
    ("INTERCOMPANY REVENUE", "non_operating"), ("REVENUE FROM AFFILIATES", "non_operating"),
    ("UNRESTRICTED CONTRIBUTIONS", "non_operating"), ("UNREALIZED INVESTMENT INCOME", "non_operating"),
    ("APPROPRIATIONS FROM SPECIAL FUNDS -", "government"), ("DISTRICT TAX REVENUE-M&O", "government"),
    ("NON OPERATING REVENUE -SALES TAX", "government"),  # government is checked before non-operating
    ("AD VALOREM TAX", "government"), ("MILL LEVY", "government"), ("REV FROM TAXATION", "government"),
    ("INCOME FROM SUB - CAMDEN", "non_operating"), ("JV INCOME", "non_operating"),
    ("DEFINED BENEFIT TERMINATION", "non_operating"), ("EMPLOYEE RETENTION CREDIT", "non_operating"),
    ("GIFT SHOP", "operating"), ("GIFTS", "non_operating"),  # the exceptions
    ("MEDICAID PROVIDER TAX REVENUE", "operating"), ("MCAID PROV TAX REV", "operating"),
])
def test_write_in_labels(label: str | None, group: str) -> None:
    assert other_income.classify("02401", label, PHRASES) == group


def test_phrases_match_only_at_the_start_of_a_word() -> None:
    assert other_income.matches_any("LOSS ON SALE", ["loss"])
    assert not other_income.matches_any("GLOSSARY SALES", ["loss"])


def test_lines_are_joined_to_labels_and_summed_by_group() -> None:
    cells = pd.DataFrame([
        ("1", "G300000", "00300", "00100", 1000.0),  # patient revenue: not other income
        ("1", "G300000", "00700", "00100", 50.0), ("1", "G300000", "01400", "00100", 20.0),
        ("1", "G300000", "02400", "00100", 7.0), ("1", "G300000", "02401", "00100", 5.0),
        ("1", "G300000", "02500", "00100", 82.0),  # the total: not counted again
        ("2", "G300000", "02300", "00100", 9.0), ("2", "G000000", "01400", "00100", 99.0),
    ], columns=["rpt", "ws", "line", "col", "val"])
    labels = pd.DataFrame([("1", "02401", "INTEREST INCOME"), ("2", "02400", "UNUSED")],
                          columns=["rpt", "line", "label"])
    lines = other_income.other_income_lines(cells, labels)
    assert lines["val"].sum() == 91 and lines.loc[lines["line"] == "02400", "label"].tolist() == [None]
    out = other_income.group_totals(lines, PHRASES).set_index("hcris_rpt_rec_num")
    assert out.loc["1"].tolist() == [27, 0, 55]  # operating 20 + 7; non-operating 50 + 5
    assert out.loc["2"].tolist() == [0, 9, 0]


@pytest.mark.parametrize("label, group", [
    ("NURSING HOME SERVICES-PARK MANOR", "operating"), ("UPL EXPENSES", "operating"), ("BAD DEBT", "operating"),
    ("INTEREST EXPENSE", "operating"), ("ACFR: NON-OPER EXP: IGT EXPENSE", "operating"),  # funds Medicaid payments
    ("INTERGOVERNMENTAL TRANSFERS", "operating"), ("PHYSICIAN LOSSES", "operating"), ("MISC", "operating"),
    ("", "operating"),
    ("LOSS ON INVESTMENTS", "non_operating"), ("ASSET IMPAIRMENT", "non_operating"),
    ("HOME OFFICE EXPENSES", "non_operating"), ("TRANSFER TO AFFILIATES", "non_operating"),
    ("NON-OPERATING EXPENSE", "non_operating"), ("PENSION SETTLEMENT", "non_operating"),
    ("NET PERIODIC BENEFIT COST", "non_operating"), ("STATE FUNDED EXPENDITURES", "non_operating"),
    ("DISASTER RECOVERY REIMB. - CAPITAL", "non_operating"), ("FEDERAL AND STATE TAX", "non_operating"),
    ("PHYSICIAN NET LOSSES", "operating"), ("RESTRUCTURING COSTS", "operating"),
])
def test_other_expense_labels(label: str, group: str) -> None:
    assert other_income.classify_label(label, EXPENSE_PHRASES) == group


def test_other_expenses_are_summed_by_group_without_the_total_line() -> None:
    cells = pd.DataFrame([
        ("1", "G300000", "02600", "00100", 999.0),  # a subtotal above the expense lines
        ("1", "G300000", "02700", "00100", 40.0), ("1", "G300000", "02701", "00100", 5.0),
        ("1", "G300000", "02702", "00100", -3.0), ("1", "G300000", "02800", "00100", 42.0),
    ], columns=["rpt", "ws", "line", "col", "val"])
    labels = pd.DataFrame([("1", "02700", "NURSING HOME"), ("1", "02702", "GAIN ON INVESTMENTS")],
                          columns=["rpt", "line", "label"])
    out = other_income.expense_totals(other_income.other_expense_lines(cells, labels), EXPENSE_PHRASES)
    assert out[["other_expenses_operating", "other_expenses_non_operating"]].iloc[0].tolist() == [45, -3]
    assert other_income.expense_difference(out.assign(other_expenses=42.0)).tolist() == [0]
    assert other_income.expense_difference(out.assign(other_expenses=50.0)).tolist() == [8]


def test_itemised_difference_is_the_unexplained_part() -> None:
    df = pd.DataFrame({"other_income": [82.0, 40.0, None], "other_income_operating": [27.0, None, None],
                       "other_income_government": [0.0, None, None], "other_income_non_operating": [55.0, None, None]})
    assert other_income.itemised_difference(df).tolist() == [0, 40, 0]
