"""Closed, merged and renumbered hospitals: sorting CMS's codes, dropping double counts, connecting earlier years."""

import pandas as pd
import pytest

from hcap import certification as cert
from hcap import columns
from hcap.config import load_config

CFG = load_config()["medicare_status"]
CLOSED_CODES, CHANGED_CODES = CFG["closed_codes"], CFG["changed_codes"]


def status(*rows: tuple) -> pd.DataFrame:
    """read_status output from (ccn, status code, end date, new number, type code) tuples."""
    raw = pd.DataFrame([{
        "PRVDR_NUM": ccn, "FAC_NAME": f"HOSPITAL {ccn}", "PRVDR_CTGRY_CD": "01", "PRVDR_CTGRY_SBTYP_CD": kind,
        "PGM_TRMNTN_CD": code, "TRMNTN_EXPRTN_DT": ended, "CROSS_REF_PROVIDER_NUMBER": new,
    } for ccn, code, ended, new, kind in rows])
    return cert.read_status(raw)


def marked(code: str, ended: str | None = "20250601", new: str | None = None, begins: str = "2024-01-01",
           new_type: str = "11") -> pd.Series:
    """The status columns of one hospital whose number has `code`."""
    listed = [("000001", code, ended, new, "01")] + ([(new, "00", None, None, new_type)] if new else [])
    hospitals = pd.DataFrame({"ccn": ["000001"], "fy_begin": pd.to_datetime([begins])})
    return cert.add_status(hospitals, status(*listed), CLOSED_CODES, CHANGED_CODES, {}).iloc[0]


def test_read_status_keeps_hospitals_and_real_numbers_only() -> None:
    raw = pd.DataFrame({
        "PRVDR_NUM": ["010001", "01014F", "015001"], "FAC_NAME": ["A", "B", "C"], "PRVDR_CTGRY_CD": ["01", "01", "05"],
        "PRVDR_CTGRY_SBTYP_CD": ["01"] * 3, "PGM_TRMNTN_CD": ["07"] * 3, "TRMNTN_EXPRTN_DT": ["20250601"] * 3,
        "CROSS_REF_PROVIDER_NUMBER": ["01C0001042", None, None]})
    out = cert.read_status(raw)
    assert out["ccn"].tolist() == ["010001"]
    assert out["new_ccn"].isna().all()  # a surgery centre's number is not a hospital's
    assert out.loc[0, "ended_on"] == pd.Timestamp(2025, 6, 1)


def test_read_status_raises_when_a_column_is_renamed() -> None:
    with pytest.raises(KeyError):
        cert.read_status(pd.DataFrame({"PRVDR_NUM": ["010001"]}))
    assert "PRVDR_NUM" in columns.PROVIDER_OF_SERVICES.values()


@pytest.mark.parametrize("code", ["01", "02", "03", "04", "05", "06"])
def test_every_ending_code_counts_as_closed_whatever_the_report_date(code: str) -> None:
    for begins in ("2024-01-01", "2025-07-01"):
        row = marked(code, begins=begins)
        assert row["medicare_status"] == cert.CLOSED
        assert "June 1, 2025" in row["medicare_note"] and "no match" in row["medicare_note"]


def test_only_a_merger_or_closure_is_called_one() -> None:
    assert "merger or closure" in marked("01")["medicare_note"]
    removed = marked("05")["medicare_note"]
    assert "may still be open" in removed and "merger" not in removed


def test_a_merged_hospital_names_the_one_cms_points_to() -> None:
    assert "HOSPITAL 000002 (000002)" in marked("01", new="000002")["medicare_note"]


def test_a_hand_checked_number_wins_over_cms_link_and_leaves_a_closed_hospital_closed() -> None:
    listed = status(("000001", "07", "20250601", "000009", "01"), ("000002", "01", "20250601", None, "01"),
                    ("001300", "00", None, None, "11"), ("000003", "00", None, None, "01"))
    hospitals = pd.DataFrame({"ccn": ["000001", "000002"], "fy_begin": pd.to_datetime(["2024-01-01"] * 2)})
    out = cert.add_status(hospitals, listed, CLOSED_CODES, CHANGED_CODES, {"000001": "001300", "000002": "000003"})
    assert out["medicare_new_ccn"].tolist() == ["001300", "000003"]
    assert out["medicare_status"].tolist() == [cert.CHANGED, cert.CLOSED]
    assert "critical access" in out.loc[0, "medicare_note"] and "HOSPITAL 000003" in out.loc[1, "medicare_note"]


def test_an_active_or_unlisted_hospital_is_untouched() -> None:
    assert marked("00", ended=None)[cert.STATUS_COLUMNS].isna().all()
    hospitals = pd.DataFrame({"ccn": ["999999"], "fy_begin": pd.to_datetime(["2024-01-01"])})
    out = cert.add_status(hospitals, status(("000001", "01", "20250601", None, "01")), CLOSED_CODES, CHANGED_CODES, {})
    assert out.loc[0, cert.STATUS_COLUMNS].isna().all()


def test_a_changed_number_says_what_the_hospital_is_now() -> None:
    row = marked("07", new="001300")
    assert row["medicare_status"] == cert.CHANGED and row["medicare_new_ccn"] == "001300"
    assert "001300" in row["medicare_note"] and "critical access" in row["medicare_note"]
    assert "Rural Emergency Hospital" in marked("07", new="000780", new_type="28")["medicare_note"]
    assert "It is now" not in marked("07", new="000002", new_type="01")["medicare_note"]
    assert "names no new number" in marked("07")["medicare_note"]


def test_a_number_used_on_or_after_the_change_is_not_marked() -> None:
    # CMS gives some new numbers the old number's end date.
    assert pd.isna(marked("07", begins="2025-06-01")["medicare_status"])
    assert marked("07", begins="2025-05-31")["medicare_status"] == cert.CHANGED


def test_a_merger_is_not_a_replacement_but_a_hand_checked_pair_is() -> None:
    listed = status(("000001", "01", "20250601", "000009", "01"), ("000002", "07", "20250601", "001302", "01"))
    assert cert.replacements(listed, CHANGED_CODES, {"000003": "001303"}) == {"000002": "001302", "000003": "001303"}


def test_number_in_use_follows_several_changes_and_survives_a_loop() -> None:
    replaced = {"A": "B", "B": "C", "X": "Y", "Y": "X"}
    assert cert.number_in_use("A", replaced, {"C"}) == "C"
    assert cert.number_in_use("A", replaced, {"B", "C"}) == "B"
    assert cert.number_in_use("C", replaced, {"C"}) == "C"
    assert cert.number_in_use("A", replaced, set()) == "A"
    assert cert.number_in_use("X", replaced, {"Z"}) == "X"


def test_counted_twice_needs_a_report_under_both_numbers() -> None:
    replaced = {"A": "B", "B": "C", "D": "E"}
    assert cert.counted_twice(pd.Series(["A", "C", "D"]), replaced) == {"A": "C"}
    assert cert.counted_twice(pd.Series(["A", "B", "C"]), replaced) == {"A": "B", "B": "C"}


def test_connect_years_prefers_the_report_filed_under_the_number_in_use() -> None:
    reports = pd.DataFrame({"ccn": ["OLD1", "OLD2", "NEW2", "SAME"],
                            "fy_end": pd.to_datetime(["2023-06-30", "2023-09-30", "2023-06-30", "2023-06-30"])}, index=[5, 6, 7, 8])
    out = cert.connect_years(reports, {"OLD1": "NEW1", "OLD2": "NEW2"}, {"NEW1", "NEW2", "SAME"})
    assert out["ccn"].tolist() == ["NEW1", "OLD2", "NEW2", "SAME"]
    assert out["filed_ccn"].tolist() == ["OLD1", "OLD2", "NEW2", "SAME"]


def test_connect_years_takes_the_later_of_two_old_numbers() -> None:
    reports = pd.DataFrame({"ccn": ["A", "B"], "fy_end": pd.to_datetime(["2022-12-31", "2023-06-30"])})
    out = cert.connect_years(reports, {"A": "B", "B": "C"}, {"C"})
    assert out["ccn"].tolist() == ["A", "C"]


def test_status_table_lists_one_kind() -> None:
    hospitals = pd.DataFrame({"ccn": ["1", "2"], "hospital_name": ["A", "B"], "state": ["TX", "KS"],
                              "medicare_status": [cert.CLOSED, None], "medicare_new_ccn": [None, None],
                              "medicare_ended_on": pd.to_datetime(["2025-06-01", None])})
    out = cert.status_table(hospitals, cert.CLOSED)
    assert out["ccn"].tolist() == ["1"] and out["number ended"].tolist() == ["2025-06-01"]
    assert cert.status_table(hospitals, cert.CHANGED).empty
