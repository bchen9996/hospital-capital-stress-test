"""Which report each hospital is judged on: the newest of two files, or an older one when that cannot be used."""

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


def test_an_earlier_report_in_the_same_file_comes_before_the_year_before(phase2: dict) -> None:
    result = fallback.unmarked(metrics(phase2, {**NO_INTEREST, "operating_margin": None}), LATEST)
    half = {LATEST: metrics(phase2, {"fy_end": pd.Timestamp("2024-06-30"), "operating_margin": -0.11, "ebida": 4.0})}
    years = {2023: metrics(phase2, OLD_END).assign(filed_ccn="000001")}
    used = lambda same, **rules: phase2["with_older_reports"](  # noqa: E731
        result, years, set(), LATEST, {**CFG, "older_report": {**RULES, **rules}}, same).iloc[0]
    row = used(half)
    assert (row["report_year"], row["ebida"], row["older_report"]) == (LATEST, 4.0, fallback.USED)
    assert "June 30, 2024" in row["older_report_note"]
    assert pd.isna(used(half, max_years_back=0)["older_report"])
    # One that cannot be used either is passed over, but its margin still counts as newer bad news.
    assert used({LATEST: half[LATEST].assign(salaries=None)})["older_report"] == fallback.HELD_BACK
    assert used({})["report_year"] == 2023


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


def test_a_newest_report_from_an_earlier_file_is_left_to_its_own_year(phase2: dict) -> None:
    # One pass per newest file: hospital 1 is judged on 2025, and hospital 2 on 2024, because 2025 has no report of it.
    result = pd.concat([fallback.unmarked(metrics(phase2, {"ccn": "000001", **NO_INTEREST}), 2025),
                        fallback.unmarked(metrics(phase2, {"ccn": "000002", **NO_INTEREST}), 2024)], ignore_index=True)
    years = {year: metrics(phase2, *({"ccn": ccn, "ebida": float(year)} for ccn in ("000001", "000002"))).assign(
        filed_ccn=["000001", "000002"]) for year in (2025, 2024, 2023)}
    cfg = {**CFG, "older_report": RULES}
    after_2025 = phase2["with_older_reports"](result, years, set(), 2025, cfg).set_index("ccn")
    assert after_2025["report_year"].tolist() == [2024, 2024] and after_2025["older_report"].notna().tolist() == [True, False]
    both = phase2["with_older_reports"](after_2025.reset_index(), years, set(), 2024, cfg).set_index("ccn")
    assert both["report_year"].tolist() == [2024, 2023] and both["ebida"].tolist() == [2024.0, 2023.0]


def cleaned_year(year: int, *hospitals: tuple) -> pd.DataFrame:
    """One file year after clean_year, as far as newest_reports reads it: (ccn, balance sheet group) pairs."""
    return pd.DataFrame(hospitals, columns=["ccn", "balance_sheet_group"]).astype({"balance_sheet_group": "Int64"}).assign(
        file_year=year, fy_end=pd.Timestamp(year, 12, 31))


def test_each_hospital_is_judged_on_its_newest_file(phase2: dict) -> None:
    cleaned = {2025: cleaned_year(2025, ("1", 0), ("2", 0), ("NEW", pd.NA)), 2023: cleaned_year(2023, ("5", pd.NA)),
               2024: cleaned_year(2024, ("1", pd.NA), ("3", 0), ("4", 0), ("OLD", pd.NA))}
    out = phase2["newest_reports"](cleaned, [2025, 2024], {"OLD": "NEW"}).set_index("ccn")
    # 5 has no report in either file, and OLD is the number NEW had before
    assert out["file_year"].to_dict() == {"1": 2025, "2": 2025, "NEW": 2025, "3": 2024, "4": 2024}
    groups = out["balance_sheet_group"]
    assert groups["1"] == groups["2"] != groups["3"] == groups["4"]  # group 0 of one file is not group 0 of the other
    assert "OLD" in phase2["newest_reports"](cleaned, [2025, 2024], {})["ccn"].tolist()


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
    short = fallback.why_older(pd.Series({"period_days": 91, "operating_margin": 0.027}), LATEST)
    assert "only 91 days" in short and "operating margin of 2.7%" in short
    sold = fallback.added_note(pd.Series({"fy_end": pd.Timestamp("2024-06-30")}), short, "A sold it to B in July 2024")
    assert sold.startswith("These figures are from the report for the year ending June 30, 2024.")
    assert sold.endswith("A sold it to B in July 2024, so these are the previous owner's figures.")
    assert "margin" not in fallback.why_older(pd.Series({"period_days": 91, "operating_margin": None}), LATEST)
    assert "no report due in CMS's 2024 file" in fallback.why_older(None, LATEST)


def status_of(**codes: str) -> pd.DataFrame:
    """CMS's status file: Medicare number without its first letter -> status code."""
    return pd.DataFrame({"ccn": [name[1:] for name in codes], "status_code": list(codes.values())})


def test_hospitals_no_newer_file_has_are_added_from_an_older_one(phase2: dict) -> None:
    older = cleaned_year(2023, *((ccn, 0) for ccn in "12345"))
    older.loc[older["ccn"] == "4", "fy_end"] = pd.Timestamp("2024-09-30")
    cleaned = {2024: cleaned_year(2024, ("1", 0)), 2023: older}
    status = status_of(n1="00", n2="00", n3="01", n4="00", n5="00")
    newest = phase2["newest_reports"](cleaned, [2024], {})
    out = phase2["with_missing_hospitals"](newest, cleaned, {"1", "2", "3"}, status, {}, [2024], RULES)
    # 3 has closed. 4 and 5 filed nothing since, but only 4's year ran so late that nothing was due.
    assert out[["ccn", "file_year"]].values.tolist() == [["1", 2024], ["2", 2023], ["4", 2023]]
    assert out["balance_sheet_group"].isna().tolist() == [False, True, True]
    off = {**RULES, "add_missing_hospitals": False}
    assert phase2["with_missing_hospitals"](newest, cleaned, {"2"}, status, {}, [2024], off)["ccn"].tolist() == ["1"]


def test_added_hospitals_have_older_figures_and_the_identity_of_today(phase2: dict) -> None:
    years = {2024: metrics(phase2, {"ccn": "000001"}), 2023: metrics(phase2, {"ccn": "000002", "ebida": 7.0, "system_name": None})}
    hospitals = pd.concat([years[2024].assign(file_year=2024), years[2023].assign(file_year=2023, system_name="BIG")])
    result = phase2["newest_rows"](hospitals, years)
    assert result["ccn"].tolist() == ["000001", "000002"] and result["report_year"].tolist() == [2024, 2023]
    out = phase2["with_added_notes"](result, pd.DataFrame(), {"000002"}, LATEST, {}).set_index("ccn")
    row = out.loc["000002"]
    assert (row["ebida"], row["system_name"], row["older_report"]) == (7.0, "BIG", fallback.ADDED)
    assert fallback.FLAG in row["flags"] and "no report due" in row["older_report_note"]
    assert pd.isna(out.loc["000001", "older_report"]) and out.loc["000001", "flags"] == ""


def test_a_newer_report_too_short_to_use_names_the_owner_but_gives_no_figures(phase2: dict) -> None:
    reports = {column: "" for column in fallback.IN_REPORT}
    long, short = (pd.DataFrame([{**reports, "ccn": "1", "fy_end": pd.Timestamp(end), "home_office_name": owner, "file_year": year}])
                   for end, owner, year in (("2024-12-31", "SELLER", 2024), ("2025-03-31", "BUYER", 2025)))
    found = phase2["newer_short_reports"]({2025: short, 2024: long}, long, [2025, 2024])
    assert found["home_office_name"].tolist() == ["BUYER"]
    assert fallback.with_newest_identity(long, found)["home_office_name"].tolist() == ["BUYER"]
    assert phase2["newer_short_reports"]({2025: short, 2024: long}, short, [2025, 2024]).empty  # it is judged on that one
    blank = short.assign(home_office_name=None, home_office_chain=None, county=None)
    kept = fallback.with_newest_identity(long.assign(county="POLK"), blank)
    assert (kept["home_office_name"].iloc[0], kept["county"].iloc[0]) == ("SELLER", "POLK")  # blank lines change nothing
    gone = fallback.with_newest_identity(long.assign(county="POLK"), blank, {"1"})  # except the home office after a sale
    assert pd.isna(gone["home_office_name"].iloc[0]) and gone["county"].iloc[0] == "POLK"
    status = status_of(n1="00")
    assert phase2["without_newer"](long, found, status, [2025, 2024]) == {"1"}
    assert phase2["without_newer"](long, found, status_of(n1="01"), [2025, 2024]) == set()  # its closing is noted instead
    assert phase2["without_newer"](long, found.iloc[:0], status, [2025, 2024]) == set()


@pytest.mark.parametrize("year_ends, due", [
    ("2024-12-31", "2026-05-31"), ("2025-03-31", "2026-08-31"), ("2024-09-30", "2026-02-28"),
    ("2024-08-15", "2026-01-12")])  # a year that does not end with a month: 150 days
def test_the_next_report_is_due_five_months_after_its_year_ends(year_ends: str, due: str) -> None:
    assert fallback.next_report_due(pd.Timestamp(year_ends)) == pd.Timestamp(due)


def test_only_a_report_overdue_by_enough_days_is_noted(phase2: dict) -> None:
    ends = {"000001": "2025-03-31", "000002": "2025-04-30", "000003": "2025-03-31", "000004": "2025-03-31", "000005": "2025-03-31"}
    result = metrics(phase2, *({"ccn": ccn, "fy_end": pd.Timestamp(end)} for ccn, end in ends.items()))
    result = fallback.unmarked(result, 2024).assign(medicare_status=[None, None, "changed", None, None])
    result.loc[4, "report_year"] = 2025
    short = pd.DataFrame(index=["000004"])
    out = phase2["with_overdue_notes"](result, short, 2025, pd.Timestamp("2026-09-30"), 30).set_index("ccn")
    # 1 was due on August 31 and 2 on September 30. 3 has another note, 4 a short newer report and 5 the newest file's.
    assert out["older_report"].notna().tolist() == [True, False, False, False, False]
    assert out.loc["000001", "older_report"] == fallback.OVERDUE and out.loc["000001", "flags"] == ""
    assert out.loc["000001", "older_report_note"] == (
        "This hospital's next report was due by August 31, 2026, but it is not in CMS's file, which runs to September 30, 2026. "
        "These figures are from the report before it.")
