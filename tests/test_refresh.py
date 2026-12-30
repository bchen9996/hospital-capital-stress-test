"""The before-and-after report for new CMS files, checked on small hand-built tables."""

import re
from datetime import date

import pandas as pd

from hcap import refresh
from hcap.config import PROJECT_ROOT, load_config

LIMITS = {"max_hospital_change": 0.02, "max_same_report_match_change": 0.10, "max_report_age_years": 3, "margin_moves_shown": 50}
TODAY = date(2027, 1, 8)
HOSPITAL = {"hospital_name": "Test", "state": "MO", "fy_begin": "2024-07-01", "fy_end": "2025-06-30", "primary_match": "usda",
            "standalone_match": "usda", "system_name": None, "for_profit": False, "ownership": "Proprietary",
            "operating_margin": 0.02}


def hospitals(**changed: dict) -> pd.DataFrame:
    """Ten alike hospitals, h0 to h9, with the given ones changed: h1={"primary_match": "bonds"}. None drops one."""
    rows = {f"h{i}": HOSPITAL for i in range(10)} | {ccn: change and {**HOSPITAL, **change} for ccn, change in changed.items()}
    return pd.DataFrame([{"ccn": ccn, **row} for ccn, row in rows.items() if row])


def years(*left_out: tuple[str, int]) -> pd.DataFrame:
    """Two file years of h0 and h1, with the given ones left out."""
    return pd.DataFrame([{"ccn": ccn, "file_year": year, "fy_end": f"{year}-06-30",
                          "income_statement_unusable": (ccn, year) in left_out} for ccn in ("h0", "h1") for year in (2024, 2025)])


def test_identical_results_have_no_changes_even_where_a_value_is_blank() -> None:
    both = refresh.pair(hospitals(), hospitals())
    assert both["same_report"].all()
    assert not any(len(refresh.changes(both, column)) for column in {**refresh.TO_REVIEW, **refresh.MATCHES})
    assert refresh.margin_moves(both, 50).empty
    assert refresh.warnings(hospitals(), hospitals(), both, LIMITS, TODAY) == []


def test_added_and_dropped_hospitals_are_listed() -> None:
    old, new = hospitals(h1=None), hospitals(h2=None)
    assert refresh.only_in(new, old)["ccn"].tolist() == ["h1"]
    assert refresh.only_in(old, new)["ccn"].tolist() == ["h2"]


def test_newer_and_older_reports_are_told_apart() -> None:
    both = refresh.pair(hospitals(), hospitals(h1={"fy_end": "2026-06-30"}, h2={"fy_end": "2024-06-30"}))
    assert refresh.moved_reports(both, newer=True)["ccn"].tolist() == ["h1"]
    assert refresh.moved_reports(both, newer=False)["ccn"].tolist() == ["h2"]


def test_a_new_match_or_system_is_listed_with_both_values_same_reports_first() -> None:
    both = refresh.pair(hospitals(), hospitals(h1={"primary_match": "bonds", "fy_end": "2026-06-30"}, h2={"primary_match": "bonds"},
                                               h3={"system_name": "New Owner"}))
    matches, systems = refresh.changes(both, "primary_match"), refresh.changes(both, "system_name")
    assert matches[["ccn", "same_report", "before", "after"]].values.tolist() == [["h2", True, "usda", "bonds"],
                                                                                 ["h1", False, "usda", "bonds"]]
    assert systems["ccn"].tolist() == ["h3"] and systems["after"].tolist() == ["New Owner"]


def test_the_largest_margin_moves_come_first_whichever_way_they_go() -> None:
    both = refresh.pair(hospitals(), hospitals(h1={"operating_margin": 0.05}, h2={"operating_margin": -0.38},
                                               h3={"operating_margin": 0.03}))
    assert refresh.margin_moves(both, 2)[["ccn", "points"]].values.tolist() == [["h2", -40.0], ["h1", 3.0]]


def test_medicare_numbers_keep_their_leading_zeros_in_the_report() -> None:
    old = hospitals(h1=None).assign(ccn=lambda t: [f"0100{i:02}" for i in range(len(t))])
    assert "| 010008 |" in refresh.section("Dropped", refresh.only_in(old, old[old["ccn"] != "010008"]))


def test_only_years_newly_left_out_are_listed() -> None:
    found = refresh.newly_left_out(years(("h0", 2024)), years(("h0", 2024), ("h1", 2025)), hospitals())
    assert found[["ccn", "hospital_name", "file_year"]].values.tolist() == [["h1", "Test", 2025]]


def test_each_limit_gives_a_reason_to_stop() -> None:
    old, few = hospitals(), hospitals(h1=None)
    moved = hospitals(h1={"primary_match": "bonds"}, h2={"primary_match": "bonds"})
    stale = hospitals(h1={"fy_end": "2023-12-31"})
    reasons = lambda new: refresh.warnings(old, new, refresh.pair(old, new), LIMITS, TODAY)  # noqa: E731
    assert len(reasons(few)) == 1 and "from 10 to 9" in reasons(few)[0]
    assert len(reasons(moved)) == 1 and "20.0% of the 10" in reasons(moved)[0]
    assert len(reasons(stale)) == 1 and "2023-12-31" in reasons(stale)[0]
    assert "20.0% of the 10" in refresh.report(old, moved, (years(), years()), LIMITS, TODAY)


def test_a_new_match_on_a_newer_report_does_not_count_towards_stopping() -> None:
    newer = {"primary_match": "bonds", "fy_end": "2026-06-30"}
    old, new = hospitals(), hospitals(h1=newer, h2=newer, h3=newer)
    assert refresh.warnings(old, new, refresh.pair(old, new), LIMITS, TODAY) == []


def test_the_daily_check_can_read_its_date_and_address_from_the_settings() -> None:
    # The workflow reads config.yaml line by line, without a YAML reader, so the layout of these two lines matters.
    text, data = (PROJECT_ROOT / "config.yaml").read_text(encoding="utf-8"), load_config()["data"]
    posted = re.findall(r"^  hcris_posted: ([0-9-]{10})", text, re.M)
    addresses = re.findall(r'^      hcris_url: "([^"]+)"', text, re.M)
    assert posted == [data["hcris_posted"].isoformat()]
    assert addresses[0] == data["cost_reports"][max(data["cost_reports"])]["hcris_url"]
