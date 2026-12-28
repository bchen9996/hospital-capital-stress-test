"""Older reports standing in for a latest report that cannot be used."""

import runpy
from pathlib import Path

import pandas as pd
import pytest

from hcap import fallback
from hcap.config import load_config

CFG = load_config()
LATEST = 2024
RULES = {"max_years_back": 1, "use_when_latest_unusable": True, "not_when_newest_margin_is_worse": True,
         "not_from_an_old_number": True, "add_missing_hospitals": True}


@pytest.fixture(scope="module")
def phase2() -> dict:
    return runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase2.py"))


def metrics(phase2: dict, *hospitals: dict) -> pd.DataFrame:
    """A Phase 2 metrics frame with every stress test input present unless a hospital overrides it."""
    usable = {
        "ccn": "000001", "hospital_name": "A", "state": "MO", "fy_end": pd.Timestamp("2024-12-31"), "flags": "",
        "ebida": 10.0, "net_income": 5.0, "interest_expense": 2.0, "depreciation": 3.0, "current_portion_ltd": 1.0,
        "existing_debt_service": 3.0, "net_patient_revenue": 100.0, "medicaid_net_revenue": 20.0, "salaries": 40.0,
        "medicaid_share_days": 0.2, "operating_expense": 95.0, "operating_margin": 0.05, "system_name": "BIG",
    }
    numbers = [field for field, value in usable.items() if isinstance(value, float)]
    frame = pd.DataFrame([{**usable, **h} for h in hospitals])
    return frame.astype({field: float for field in numbers}).reindex(columns=phase2["OUTPUT"])


NO_INTEREST = {"interest_expense": None, "ebida": None, "existing_debt_service": None}
OLD_END = {"fy_end": pd.Timestamp("2023-12-31")}


def run(phase2: dict, latest: dict, older: dict, closed: set[str] = frozenset(), **rules: object) -> pd.Series:
    """One hospital through with_older_reports."""
    result = fallback.unmarked(metrics(phase2, latest), LATEST)
    filed = older.pop("filed_ccn", older.get("ccn", "000001"))
    before = metrics(phase2, {**OLD_END, "hospital_name": "OLD NAME", "system_name": None, **older}).assign(filed_ccn=filed)
    cfg = {**CFG, "older_report": {**RULES, **rules}}
    return phase2["with_older_reports"](result, {2023: before}, set(closed), LATEST, cfg).iloc[0]


def test_an_unusable_latest_report_is_replaced_whole_and_says_so(phase2: dict) -> None:
    row = run(phase2, {**NO_INTEREST, "operating_margin": 0.02, "net_patient_revenue": 111.0}, {"net_patient_revenue": 90.0})
    assert row["older_report"] == fallback.USED and row["report_year"] == 2023
    assert (row["net_patient_revenue"], row["ebida"], row["operating_margin"]) == (90.0, 10.0, 0.05)  # all from 2023
    assert row["fy_end"] == OLD_END["fy_end"]
    assert (row["hospital_name"], row["system_name"]) == ("A", "BIG")  # who it is comes from the latest report
    assert row["older_report_note"] == (
        "These figures are from the report for the year ending December 31, 2023. The report for the year ending "
        "December 31, 2024 has no usable figure for interest expense, so it could not be stress-tested. That newer "
        "report shows an operating margin of 2.0%.")
    assert fallback.FLAG in row["flags"]


def test_a_usable_latest_report_is_never_replaced(phase2: dict) -> None:
    row = run(phase2, {"operating_margin": 0.01}, {"operating_margin": 0.2})
    assert pd.isna(row["older_report"]) and row["operating_margin"] == 0.01 and row["report_year"] == LATEST


def test_an_unusable_older_report_is_never_used(phase2: dict) -> None:
    row = run(phase2, NO_INTEREST, {"salaries": None})
    assert pd.isna(row["older_report"]) and pd.isna(row["ebida"]) and row["flags"] == ""


@pytest.mark.parametrize("newest, stopped", [(-0.10, True), (-0.01, True), (0.01, False), (None, False)])
def test_newer_bad_news_stops_the_older_report(phase2: dict, newest: float | None, stopped: bool) -> None:
    latest = {**NO_INTEREST, "operating_margin": newest}
    row = run(phase2, latest, {"operating_margin": 0.05})
    assert (row["older_report"] == fallback.HELD_BACK) is stopped
    assert pd.isna(row["ebida"]) is stopped
    off = run(phase2, latest, {"operating_margin": 0.05}, not_when_newest_margin_is_worse=False)
    assert off["older_report"] == fallback.USED


def test_a_bad_year_in_between_stops_a_still_older_report(phase2: dict) -> None:
    result = fallback.unmarked(metrics(phase2, {**NO_INTEREST, "operating_margin": None}), LATEST)
    middle = metrics(phase2, {**OLD_END, "salaries": None, "operating_margin": -0.13}).assign(filed_ccn="000001")
    oldest = metrics(phase2, {"fy_end": pd.Timestamp("2022-12-31"), "operating_margin": -0.01}).assign(filed_ccn="000001")
    cfg = {**CFG, "older_report": {**RULES, "max_years_back": 2}}
    row = phase2["with_older_reports"](result, {2023: middle, 2022: oldest}, set(), LATEST, cfg).iloc[0]
    assert row["older_report"] == fallback.HELD_BACK and "fallen to -13.0%" in row["older_report_note"]


def test_the_note_says_when_the_newer_margin_is_unknown(phase2: dict) -> None:
    note = run(phase2, {**NO_INTEREST, "operating_margin": None}, {})["older_report_note"]
    assert "whether results have since worsened is unknown" in note


def test_a_partial_year_is_not_called_a_year() -> None:
    day = pd.Timestamp("2024-06-30")
    assert fallback.period_ending({"fy_end": day, "period_days": 366, "is_full_year": True}) == "the year ending June 30, 2024"
    assert fallback.period_ending({"fy_end": day, "period_days": 184, "is_full_year": False}) == "the 184 days ending June 30, 2024"


def test_a_negative_margin_that_improved_does_not_stop_it(phase2: dict) -> None:
    row = run(phase2, {**NO_INTEREST, "operating_margin": -0.02}, {"operating_margin": -0.08})
    assert row["older_report"] == fallback.USED


def test_a_report_under_an_old_number_is_held_back(phase2: dict) -> None:
    row = run(phase2, NO_INTEREST, {"filed_ccn": "000009"})
    assert row["older_report"] == fallback.HELD_BACK and row["report_year"] == LATEST
    assert "earlier Medicare number, 000009" in row["older_report_note"]
    assert run(phase2, NO_INTEREST, {"filed_ccn": "000009"}, not_from_an_old_number=False)["older_report"] == fallback.USED


def test_closed_hospitals_and_a_rule_turned_off_change_nothing(phase2: dict) -> None:
    assert pd.isna(run(phase2, NO_INTEREST, {}, closed={"000001"})["older_report"])
    assert pd.isna(run(phase2, NO_INTEREST, {}, use_when_latest_unusable=False)["older_report"])
    assert pd.isna(run(phase2, NO_INTEREST, {}, max_years_back=0)["older_report"])


def test_swap_keeps_the_order_of_hospitals(phase2: dict) -> None:
    latest = metrics(phase2, {"ccn": "000002"}, {"ccn": "000001"}, {"ccn": "000003"})
    out = fallback.swap(latest, metrics(phase2, {"ccn": "000001", "ebida": 7.0}), ["000001"])
    assert out["ccn"].tolist() == ["000002", "000001", "000003"] and out["ebida"].tolist() == [10.0, 7.0, 10.0]


def missing(**changes: object) -> list[str]:
    """CCNs missing_hospitals would add, for one hospital with a 2023 report and a short 2024 one."""
    facts = {"ccn": "000001", "fy_end": "2024-06-30", "code": "00", "present": set(), "filed": {"000001"}, "replaced": {},
             **changes}
    older = pd.DataFrame({"ccn": [facts["ccn"]], "fy_end": pd.to_datetime([facts["fy_end"]])})
    status = pd.DataFrame({"ccn": ["000001"], "status_code": [facts["code"]]})
    return fallback.missing_hospitals(older, facts["present"], facts["filed"], status, facts["replaced"], LATEST)["ccn"].tolist()


def test_a_missing_hospital_is_added_only_if_it_still_operates() -> None:
    assert missing() == ["000001"]
    assert missing(filed=set()) == []  # filed nothing since, though a report was due
    assert missing(filed=set(), fy_end="2024-09-30") == ["000001"]  # nothing was due
    assert missing(present={"000001"}) == []
    assert missing(code="01") == [] and missing(code="07") == []
    assert missing(replaced={"000001": "000002"}) == []
    assert missing(ccn="000005", filed={"000005"}) == []  # not in CMS's status file


def test_added_note_says_why_there_is_no_newer_report() -> None:
    latest = pd.DataFrame({"ccn": ["000001"], "period_days": [91], "operating_margin": [0.027]})
    june, september = pd.Timestamp("2024-06-30"), pd.Timestamp("2024-09-30")
    short = fallback.why_missing("000001", june, latest, LATEST)
    assert "only 91 days" in short and "operating margin of 2.7%" in short
    sold = fallback.added_note(pd.Series({"fy_end": june}), short, "A sold it to B in July 2024")
    assert sold.endswith("A sold it to B in July 2024, so these are the previous owner's figures.")
    assert "no report due" in fallback.why_missing("000002", september, latest, LATEST)
    assert "not in CMS's 2024 public file" in fallback.why_missing("000002", june, latest, LATEST)


def test_added_hospitals_join_with_older_figures_and_their_system(phase2: dict) -> None:
    result = fallback.unmarked(metrics(phase2, {}), LATEST)
    older = metrics(phase2, {"ccn": "000002", "ebida": 7.0, "system_name": None})
    found = older.assign(system_name="BIG", file_year=2023)
    out = phase2["with_missing"](result, found, {2023: older}, {"000002": "Why."})
    row = out.set_index("ccn").loc["000002"]
    assert (row["ebida"], row["system_name"], row["older_report"], row["report_year"]) == (7.0, "BIG", fallback.ADDED, 2023)
    assert out["ccn"].tolist() == ["000001", "000002"]
