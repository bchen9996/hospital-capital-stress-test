"""Tests for Phase 1 helpers, using tiny hand-built frames."""

import runpy
from pathlib import Path

import pandas as pd
import pytest

from hcap import ingest, quality


@pytest.fixture(scope="module")
def phase1() -> dict:
    return runpy.run_path(str(Path(__file__).parents[1] / "scripts" / "phase1.py"))


def test_normalize_ccn_pads_leading_zeros() -> None:
    assert ingest.normalize_ccn(pd.Series(["10001", " 260050 "])).tolist() == ["010001", "260050"]


def test_check_columns_raises_on_renamed_column() -> None:
    with pytest.raises(KeyError, match="Net Income"):
        ingest.check_columns(pd.DataFrame({"a": [1]}), ["Net Income"], "test")


def _periods() -> pd.DataFrame:
    return pd.DataFrame({
        "ccn": ["000001", "000002", "000002"],
        "fy_begin": pd.to_datetime(["2024-01-01", "2023-10-01", "2024-07-01"]),
        "fy_end": pd.to_datetime(["2024-12-31", "2024-06-30", "2025-06-30"]),
    })


def test_period_days_counts_both_end_dates() -> None:
    out = ingest.add_period_fields(_periods(), 360, 371)
    assert out["period_days"].tolist() == [366, 274, 365]  # 2024 is a leap year


def test_partial_year_and_latest_flags() -> None:
    out = ingest.add_period_fields(_periods(), 360, 371)
    assert out["is_full_year"].tolist() == [True, False, True]
    assert out["reports_for_ccn"].tolist() == [1, 2, 2]
    assert out["is_latest_for_ccn"].tolist() == [True, False, True]


def test_reports_only_the_raw_file_has_are_added_once(phase1: dict) -> None:
    raw = _periods().assign(cash=[1.0, 2.0, 3.0])
    public = _periods().iloc[[1]].assign(cash=20.0)
    out = phase1["every_report"](public, raw)
    assert out[["ccn", "cash", "from_raw"]].values.tolist() == [["000002", 20.0, False], ["000001", 1.0, True], ["000002", 3.0, True]]
    assert phase1["every_report"](None, raw)["from_raw"].all()  # a year CMS has not summarised


def test_a_listed_report_gives_way_when_cms_has_corrected_its_dates(phase1: dict) -> None:
    raw = _periods().assign(cash=[1.0, 2.0, 3.0])
    stale = raw.iloc[[2]].assign(fy_end=pd.Timestamp("2025-07-31"), cash=30.0)  # raw HCRIS says June 30
    out = phase1["every_report"](pd.concat([raw.iloc[[0, 1]], stale]), raw)
    assert out["cash"].tolist() == [1.0, 2.0, 3.0] and out["from_raw"].tolist() == [False, False, True]
    unknown = raw.iloc[[2]].assign(ccn="000009", cash=9.0)  # not in raw HCRIS at all, so it stays
    assert 9.0 in phase1["every_report"](pd.concat([raw, unknown]), raw)["cash"].tolist()


def test_quality_checks_cover_each_hospitals_newest_file(phase1: dict) -> None:
    years = {2025: pd.DataFrame({"ccn": ["1"], "file_year": 2025}), 2024: pd.DataFrame({"ccn": ["1", "2"], "file_year": 2024}),
             2023: pd.DataFrame({"ccn": ["3"], "file_year": 2023})}
    assert phase1["newest_reports"](years, [2025, 2024]).values.tolist() == [["1", 2025], ["2", 2024]]


def test_agreement_compares_text_and_numbers_and_skips_raw_only_reports() -> None:
    df = pd.DataFrame({"hcris_matched": True, "hcris_same_version": True, "from_raw": [False, False, False, True],
                       "cash": [1.0, 2.0, None, 9.0], "hcris_cash": [1.0, 5.0, None, 9.0],
                       "city": ["A ", "B", "C", "D"], "hcris_city": ["A", "B", None, "D"]})
    out = quality.hcris_agreement(df, ["cash", "city"]).set_index("field")
    assert out["compared"].to_dict() == {"cash": 2, "city": 3} and out["agree"].to_dict() == {"cash": 1, "city": 2}


def test_join_hgi_marks_unmatched_without_dropping() -> None:
    cost = pd.DataFrame({"ccn": ["000001", "000009"]})
    hgi = pd.DataFrame({"ccn": ["000001"], "star_rating": [4.0]})
    out = ingest.join_hgi(cost, hgi)
    assert out["hgi_matched"].tolist() == [True, False]
    assert pd.isna(out.loc[1, "star_rating"])


def test_negative_values_reports_only_negatives() -> None:
    df = pd.DataFrame({
        "ccn": ["1", "2"], "hospital_name": ["a", "b"], "ccn_facility_type": ["STH", "CAH"],
        "cash": [-5.0, 10.0], "beds": [20.0, None],
    })
    out = quality.negative_values(df, ["cash", "beds"])
    assert out[["ccn", "field", "value"]].values.tolist() == [["1", "cash", -5.0]]


def test_missing_summary_counts_blanks() -> None:
    out = quality.missing_summary(pd.DataFrame({"x": [1.0, None, None, 4.0]}), ["x"])
    assert out.loc[0, "missing"] == 2 and out.loc[0, "pct_missing"] == 50.0
