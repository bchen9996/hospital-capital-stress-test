"""Tests for raw HCRIS extraction, using a tiny hand-built cell table."""

import os
import zipfile
from pathlib import Path

import pandas as pd
import pytest

from hcap import columns, hcris, quality


def _cells() -> pd.DataFrame:
    rows = [
        # report 1: buildings 1000 less 400, equipment 500 less 100 (sub-line), total 1000
        ("1", "G000000", "01500", "00100", 1000.0),
        ("1", "G000000", "01600", "00100", -400.0),
        ("1", "G000000", "02300", "00100", 500.0),
        ("1", "G000000", "02401", "00100", -100.0),
        ("1", "G000000", "03000", "00100", 1000.0),
        ("1", "A000000", "11300", "00200", 75.0),
        ("1", "A000000", "11300", "00300", 75.0),  # column 3 must be ignored
        ("1", "A700003", "00300", "01100", 60.0),
        ("1", "A700003", "00100", "01100", 60.0),  # line 1 must be ignored (line 3 is the total)
        # report 2: plant fund column, and no interest cells at all
        ("2", "G000000", "01600", "00400", -250.0),
    ]
    return pd.DataFrame(rows, columns=["rpt", "ws", "line", "col", "val"])


def test_accumulated_depreciation_sums_contra_lines_as_positive() -> None:
    out = hcris.build_fields(_cells(), hcris.FIELDS).set_index("hcris_rpt_rec_num")
    assert out.loc["1", "accumulated_depreciation"] == 500.0  # 400 + 100
    assert out.loc["2", "accumulated_depreciation"] == 250.0


def test_interest_uses_only_the_named_line_and_column() -> None:
    out = hcris.build_fields(_cells(), hcris.FIELDS).set_index("hcris_rpt_rec_num")
    assert out.loc["1", "interest_ws_a"] == 75.0
    assert out.loc["1", "interest_a7_allowable"] == 60.0


def test_absent_cells_stay_missing_not_zero() -> None:
    out = hcris.build_fields(_cells(), hcris.FIELDS).set_index("hcris_rpt_rec_num")
    assert pd.isna(out.loc["2", "interest_ws_a"])
    assert pd.isna(out.loc["1", "interest_a7_booked"])


def test_match_reports_by_ccn_and_period_flags_version_change() -> None:
    period = {"fy_begin": pd.to_datetime(["2024-01-01"] * 2), "fy_end": pd.to_datetime(["2024-12-31"] * 2)}
    hospitals = pd.DataFrame({"ccn": ["000001", "000002"], "rpt_rec_num": ["10", "20"], **period})
    rpt = pd.DataFrame({"hcris_rpt_rec_num": ["10", "99"], "ccn": ["000001", "000002"],
                        "hcris_status": ["1", "5"], **period})
    out = hcris.match_reports(hospitals, rpt)
    assert out["hcris_matched"].tolist() == [True, True]
    assert out["hcris_same_version"].tolist() == [True, False]


def test_fixed_asset_rollup_flags_only_the_broken_report() -> None:
    ids = {"hospital_name": ["a", "b"], "ccn_facility_type": ["STH", "STH"]}
    df = pd.DataFrame({"ccn": ["1", "2"], **ids, "hcris_gross_fixed_assets": [1500.0, 1500.0],
                       "accumulated_depreciation": [500.0, 500.0],
                       "hcris_total_fixed_assets": [1000.0, 900.0]})
    out = quality.fixed_asset_rollup(df)
    assert out["ccn"].tolist() == ["2"] and out.loc[0, "gap"] == 100.0


def test_read_home_office_from_alpha_file(tmp_path) -> None:
    alpha = tmp_path / "alpha.csv"
    alpha.write_text(
        "1,S200001,14000,00100,Y\n"
        "1,S200001,14000,00200,HB1804\n"
        "1,S200001,14100,00100,  BJC HEALTH SYSTEM  \n"
        "1,S200001,14100,00200,WPS\n"           # contractor name: not wanted
        "1,A000000,14100,00100,NOT S-2\n"        # other worksheet: ignored
        "2,S200001,14000,00100,N\n"
        "2,S200001,14100,00100,   \n",
        encoding="utf-8")
    out = hcris.read_text(alpha, hcris.HOME_OFFICE_TEXT).set_index("hcris_rpt_rec_num")
    assert out.loc["1"].tolist() == ["Y", "HB1804", "BJC HEALTH SYSTEM"]
    assert out.loc["2", "related_org_or_home_office"] == "N"
    assert pd.isna(out.loc["2", "home_office_name"]) and pd.isna(out.loc["2", "home_office_chain"])


def test_line_labels_come_from_the_wanted_worksheet(tmp_path: Path) -> None:
    alpha = tmp_path / "alpha.csv"
    alpha.write_text("1,G300000,02401,00000, RETAIL PHARMACY \n1,G200000,02401,00000,WRONG SHEET\n"
                     "1,G300000,02401,00100,WRONG COLUMN\n", encoding="utf-8")
    assert hcris.read_line_labels(alpha, "G300000").values.tolist() == [["1", "02401", "RETAIL PHARMACY"]]


def _raw_year() -> hcris.RawYear:
    """Two raw reports. The second answered nothing."""
    rpt = pd.DataFrame({"hcris_rpt_rec_num": ["1", "2"], "ccn": ["010001", "011300"], "hcris_status": "1",
                        "fy_begin": pd.Timestamp("2025-01-01"), "fy_end": pd.Timestamp("2025-12-31"),
                        "processed_on": pd.Timestamp("2026-05-01")})
    numbers = [("G000000", "00100", "00100", 70.0), ("G000000", "00100", "00400", 5.0), ("G300000", "00300", "00100", 900.0),
               ("S200001", "00300", "00400", 1.0), ("S200001", "02600", "00100", 2.0), ("S300001", "01400", "00200", 25.0)]
    cells = pd.DataFrame([("1", *cell) for cell in numbers], columns=["rpt", "ws", "line", "col", "val"])
    text = pd.DataFrame({"hcris_rpt_rec_num": ["1"], **{name: [None] for name in [*hcris.SUMMARY_TEXT, *hcris.HOME_OFFICE_TEXT]}})
    return hcris.RawYear(rpt=rpt, cells=cells, text=text.assign(hospital_name="A", state="AL"), labels=pd.DataFrame())


def test_summary_file_rebuilds_every_column_the_tool_reads() -> None:
    out = hcris.summary_file(_raw_year())
    assert list(out.columns) == [*columns.COST_REPORT_TEXT, *columns.COST_REPORT_NUMERIC]
    first, empty = out.iloc[0], out.iloc[1]
    assert (first["cash"], first["net_patient_revenue"], first["beds"]) == (75.0, 900.0, 25.0)  # cash is summed over the funds
    assert (first["hospital_name"], first["state"], first["rpt_rec_num"], first["ccn_facility_type"]) == ("A", "AL", "1", "STH")
    assert (first["provider_type"], first["rural_urban"]) == ("1", "R")  # as the public-use file spells them
    assert empty["ccn_facility_type"] == "CAH" and empty[[*columns.COST_REPORT_NUMERIC, "hospital_name"]].isna().all()


@pytest.mark.parametrize("last_four, expected", [
    ("0001", "STH"), ("0780", "STH"), ("0879", "STH"), ("0880", "ORD"), ("1300", "CAH"), ("1399", "CAH"), ("1990", "RNMHC"),
    ("2000", "LTCH"), ("3025", "RH"), ("3300", "CH"), ("4000", "PH"), ("4499", "PH"), ("9800", "TC")])
def test_facility_types_follow_the_last_four_digits(last_four: str, expected: str) -> None:
    assert hcris.facility_type(pd.Series(["01" + last_four])).tolist() == [expected]


def _zip_with(path: Path, text: str) -> None:
    with zipfile.ZipFile(path, "w") as zf:
        zf.writestr("report.csv", text)


def test_a_replaced_zip_is_unzipped_again_and_an_unchanged_one_is_not(tmp_path: Path) -> None:
    archive, extracted = tmp_path / "year.zip", tmp_path / "report.csv"
    _zip_with(archive, "first")
    assert hcris.unzip(archive) == tmp_path and extracted.read_text() == "first"
    extracted.write_text("kept!")  # the same size, and newer than the zip
    hcris.unzip(archive)
    assert extracted.read_text() == "kept!"
    _zip_with(archive, "a longer second file")
    hcris.unzip(archive)
    assert extracted.read_text() == "a longer second file"
    _zip_with(archive, "the same length here")
    os.utime(archive, (extracted.stat().st_mtime + 60,) * 2)  # downloaded a minute after the last one was unzipped
    hcris.unzip(archive)
    assert extracted.read_text() == "the same length here"
