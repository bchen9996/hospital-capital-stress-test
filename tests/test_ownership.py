"""Whether an owner is for-profit, from three CMS records and a list checked by hand."""

import pandas as pd
import pytest

from hcap import ownership

CFG = {"min_records": 2, "checked": None}
YES, NO = {"control_type": "4", "ownership": "Proprietary", "enrolled_as": "P"}, {"control_type": "2", "ownership": "Voluntary non-profit - Private", "enrolled_as": "N"}


def owner(control_type: str | None, listed_as: str | None, enrolled_as: str | None, cfg: dict = CFG) -> pd.Series:
    """One hospital, 000001, through add_owner."""
    hospitals = pd.DataFrame({"ccn": ["000001"], "control_type": [control_type], "ownership": [listed_as]}, dtype=object)
    enrolled = pd.DataFrame({"ccn": ["000001", "000002"], "enrolled_as": [enrolled_as, "P"]}, dtype=object).dropna()
    return ownership.add_owner(hospitals, enrolled, cfg).iloc[0]


def says(cost_report: bool | None, hospital_list: bool | None, enrollment: bool | None, cfg: dict = CFG) -> pd.Series:
    """The same, from what each record says: True (for-profit), False or None (no record)."""
    pick = lambda key, answer: None if answer is None else (YES if answer else NO)[key]  # noqa: E731
    return owner(pick("control_type", cost_report), pick("ownership", hospital_list), pick("enrolled_as", enrollment), cfg)


@pytest.mark.parametrize("records, for_profit", [
    ((True, True, True), True), ((True, True, False), True), ((True, False, True), True), ((False, True, True), True),
    ((True, False, False), False), ((False, True, False), False), ((False, False, True), False), ((False, False, False), False),
    ((True, None, True), True), ((True, None, False), False), ((True, None, None), True), ((False, None, None), False),
    ((None, None, None), False),
])
def test_two_records_decide_or_every_one_there_is(records: tuple, for_profit: bool) -> None:
    assert bool(says(*records)["for_profit"]) is for_profit


@pytest.mark.parametrize("code, for_profit", [("1", False), ("2", False), *((str(n), True) for n in range(3, 7)), *((str(n), False) for n in range(7, 14))])
def test_cost_report_codes(code: str, for_profit: bool) -> None:
    assert bool(owner(code, None, None)["for_profit"]) is for_profit


@pytest.mark.parametrize("listed_as, for_profit", [
    ("Proprietary", True), ("Physician", True), ("Voluntary non-profit - Church", False), ("Government - Local", False), ("Tribal", False)])
def test_hospital_list_kinds(listed_as: str, for_profit: bool) -> None:
    assert bool(owner(None, listed_as, None)["for_profit"]) is for_profit


def test_one_record_is_enough_only_when_config_says_so() -> None:
    assert not says(False, True, False)["for_profit"]
    assert says(False, True, False, {**CFG, "min_records": 1})["for_profit"]
    assert not says(False, True, True, {**CFG, "min_records": 3})["for_profit"]


def test_the_note_names_the_records_on_each_side() -> None:
    assert says(True, True, True)["ownership_note"] == (
        "Its owner is for-profit, going by its cost report, CMS's hospital list and CMS's enrollment file.")
    assert says(False, True, True)["ownership_note"] == (
        "Its owner is taken to be for-profit, going by CMS's hospital list and CMS's enrollment file. Its cost report says it "
        "is nonprofit or public.")
    assert says(False, True, False)["ownership_note"] == (
        "Its owner is taken to be nonprofit or public, going by its cost report and CMS's enrollment file. CMS's hospital list "
        "says it is for-profit.")
    assert says(False, False, None)["ownership_note"] is None


def test_the_hand_checked_list_comes_first_and_says_why() -> None:
    cfg = {**CFG, "checked": {"000001": {"for_profit": False, "source": "a public district owns it"}}}
    row = says(False, True, True, cfg)
    assert not row["for_profit"] and row["owner_disputed"]
    assert row["ownership_note"] == ("Its owner is nonprofit or public (checked by hand: a public district owns it). CMS's hospital "
                                     "list and CMS's enrollment file say it is for-profit.")
    other = says(False, False, False, {**CFG, "checked": {"000001": {"for_profit": True, "source": "sold in 2025"}}})
    assert other["for_profit"] and other["ownership_note"].startswith("Its owner is for-profit (checked by hand: sold in 2025).")


def test_records_that_disagree_are_disputed() -> None:
    assert says(True, True, False)["owner_disputed"] and says(True, None, False)["owner_disputed"]
    assert not says(True, True, True)["owner_disputed"] and not says(False, None, False)["owner_disputed"]


def test_agreement_table_counts_every_hospital_once() -> None:
    hospitals = pd.DataFrame({"ccn": ["1", "2", "3"], "control_type": ["4", "4", "2"], "ownership": ["Proprietary", "Proprietary", None]})
    enrolled = pd.DataFrame({"ccn": ["1", "2"], "enrolled_as": ["P", "P"]})
    table = ownership.agreement_table(ownership.add_owner(hospitals, enrolled, CFG), enrolled)
    assert table["hospitals"].tolist() == [2, 1] and table["count as for-profit"].tolist() == [2, 0]
    assert table.iloc[1, :3].tolist() == ["not for-profit", "no record", "no record"]
