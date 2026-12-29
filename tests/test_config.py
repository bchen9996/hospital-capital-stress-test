"""Every rate, term and threshold in config.yaml says where it comes from."""

import re

from hcap import other_income, stress
from hcap.config import load_config

CFG = load_config()


def test_every_capital_type_is_labelled_with_a_source() -> None:
    for key, terms in CFG["capital_types"].items():
        assert terms["rate_basis"] in {"sourced", "placeholder"}, key
        assert terms["term_basis"] in {"sourced", "placeholder"}, key
        assert terms["source"].strip(), key
        if "sourced" in (terms["rate_basis"], terms["term_basis"]):
            assert terms["as_of"], f"{key}: a sourced value needs an as-of date"


def test_placeholder_rates_say_no_public_figure_was_found() -> None:
    for key, terms in CFG["capital_types"].items():
        if terms["rate_basis"] == "placeholder":
            assert "no public" in terms["source"].lower(), key


def test_ladder_sections_carry_the_citation_the_reasons_quote() -> None:
    for rung in ["usda", "hud_bank", "bonds", "sale_leaseback"]:
        assert CFG["capital_ladder"][rung]["source"].strip(), rung


def test_sale_leaseback_rent_yield_matches_its_capital_type() -> None:
    ladder = CFG["capital_ladder"]["sale_leaseback"]["rent_yield_on_fixed_assets"]
    assert ladder == CFG["capital_types"]["sale_leaseback"]["annual_rate"]


def test_sale_leaseback_bar_is_converted_to_after_management_fees() -> None:
    # MPT's 2.8x is before management fees; 2.57x / 3.09x are the 2019 medians after and before them.
    bar = CFG["capital_ladder"]["sale_leaseback"]
    assert bar["min_combined_rent_coverage"] == round(2.8 * 2.57 / 3.09, 1)
    assert "after management fees" in bar["source"]


def test_sale_leaseback_rent_floor_is_inside_the_sourced_range() -> None:
    # MPT: "approximately 5% to 7% of a hospital's net revenue".
    rent = CFG["capital_ladder"]["sale_leaseback"]
    assert 0.05 <= rent["min_rent_share_of_revenue"] <= 0.07
    assert "Medical Properties Trust" in rent["rent_share_source"]


def test_earlier_years_name_both_files_and_precede_the_latest() -> None:
    data = CFG["data"]
    assert data["earlier_years"], "HUD's three-year test needs earlier years"
    for year, urls in data["earlier_years"].items():
        assert int(year) < data["cost_report_year"], year
        assert urls["cost_report_url"].startswith("https://") and urls["hcris_url"].startswith("https://"), year
        assert str(year) in urls["cost_report_url"] and str(year) in urls["hcris_url"], year


def test_hud_rung_has_its_years_and_turnaround_exceptions() -> None:
    hud = CFG["capital_ladder"]["hud_bank"]
    assert hud["years"] == 3 and len(CFG["data"]["earlier_years"]) >= hud["years"] - 1
    assert hud["turnaround_min_debt_service_coverage"] >= hud["min_debt_service_coverage"]
    assert hud["turnaround_positive_margin_years"] >= 1


def test_other_income_settings_use_known_groups() -> None:
    m = CFG["metrics"]
    assert set(m["counted_other_income"]) <= set(other_income.GROUPS)
    assert set(m["other_income_labels"]) == set(other_income.GROUPS)
    assert all(phrase.strip() for phrases in m["other_income_labels"].values() for phrase in phrases)
    assert all(m["other_income_labels"].values())
    assert set(m["other_expense_labels"]) == set(other_income.EXPENSE_COLUMNS)
    assert all(phrase.strip() for phrases in m["other_expense_labels"].values() for phrase in phrases)


def test_bond_rung_has_a_sourced_typical_debt_load() -> None:
    bonds = CFG["capital_ladder"]["bonds"]
    assert 0 < bonds["typical_debt_service_share_of_revenue"] < 0.1
    assert bonds["typical_debt_source"].strip()


def test_medicare_status_codes_do_not_overlap_and_pairs_are_quoted() -> None:
    ended = CFG["medicare_status"]
    closed, changed = set(ended["closed_codes"]), set(ended["changed_codes"])
    assert closed and changed and not closed & changed and "00" not in closed | changed  # 00 = active
    assert all(isinstance(code, str) and re.fullmatch(r"\d{2}", code) for code in closed | changed)
    for old, new in (ended["replaced_by"] or {}).items():
        assert re.fullmatch(r"\d{6}", old) and re.fullmatch(r"\d{6}", new) and old != new
    for switch in ["no_match_when_closed", "note_changed_numbers", "drop_replaced_numbers", "connect_earlier_years"]:
        assert isinstance(ended[switch], bool)


def test_older_report_settings_are_switches_and_a_loaded_year() -> None:
    older = CFG["older_report"]
    for switch in ["use_when_latest_unusable", "not_when_newest_margin_is_worse", "not_from_an_old_number",
                   "add_missing_hospitals"]:
        assert isinstance(older[switch], bool), switch
    latest = CFG["data"]["cost_report_year"]
    assert older["max_years_back"] >= 0
    assert all(latest - back in CFG["data"]["earlier_years"] for back in range(1, older["max_years_back"] + 1))


def test_hud_fee_is_part_of_the_all_in_rate() -> None:
    hud = CFG["capital_types"]["hud_242"]
    assert stress.all_in_rate(hud) == hud["annual_rate"] + hud["annual_fee"]


def test_non_operating_income_cap_uses_years_that_are_loaded() -> None:
    years = CFG["stress"]["non_operating_income_average_years"]
    assert isinstance(years, int) and not isinstance(years, bool)
    assert 0 <= years <= len(CFG["data"]["earlier_years"]) + 1


def test_shared_balance_sheet_setting_is_a_switch() -> None:
    assert isinstance(CFG["metrics"]["shared_balance_sheet_is_missing"], bool)


def test_shared_balance_sheet_rule_needs_several_large_figures_to_agree_closely() -> None:
    m = CFG["metrics"]
    assert isinstance(m["shared_balance_sheet_min_figures"], int) and m["shared_balance_sheet_min_figures"] >= 2
    assert m["shared_balance_sheet_smallest_figure"] > 0  # or every pair of zeros would agree
    # wide enough for rounding, and far too narrow to pair unrelated hospitals
    assert 0 <= m["shared_balance_sheet_rounding"] <= m["shared_balance_sheet_smallest_figure"] / 10_000


def test_missing_principal_setting_is_measured_or_a_small_share() -> None:
    m = CFG["metrics"]
    assert isinstance(m["estimate_missing_principal"], bool)
    share = m["estimated_principal_share"]
    assert share == "median_observed" or 0 < share < 0.5
    assert 0.1 <= m["max_believable_interest_rate"] <= 1


def test_ownership_files_are_from_the_same_month() -> None:
    months = [re.search(r"_(\d{4}\.\d{2})\.\d{2}\.csv$", CFG["data"][key]).group(1) for key in ("owners_url", "enrollments_url")]
    assert months[0] == months[1]


def test_owner_rule_settings() -> None:
    owner = CFG["ownership"]
    assert isinstance(owner["min_records"], int) and 1 <= owner["min_records"] <= 3
    for ccn, entry in (owner["checked"] or {}).items():
        assert isinstance(ccn, str) and re.fullmatch(r"\d{6}", ccn), ccn
        assert isinstance(entry["for_profit"], bool)
        # It goes into a sentence inside brackets, and into a report table that a pipe would break.
        assert entry["source"].strip() and not entry["source"].endswith(".") and "|" not in entry["source"]
    for rung in ("usda", "bonds"):
        rules = CFG["capital_ladder"][rung]
        assert isinstance(rules["for_profit_allowed"], bool) and not rules["owner_rule"].endswith(".")


def test_ownership_settings_need_a_majority() -> None:
    assert isinstance(CFG["systems"]["use_ownership_records"], bool)
    assert 50 <= CFG["systems"]["min_ownership_percent"] < 100


def test_hospitals_that_are_not_members_have_quoted_ccns_and_a_reason() -> None:
    rejected = CFG["systems"]["not_members"] or {}
    for ccn, reason in rejected.items():
        assert isinstance(ccn, str) and re.fullmatch(r"\d{6}", ccn), ccn
        assert isinstance(reason, str) and reason.strip() and "|" not in reason  # a pipe would break the report's table
    # On both lists only when one system sold it to another: the first drops the old owner, the second names the new one.
    for ccn in set(rejected) & set(CFG["systems"]["confirmed_members"] or {}):
        assert "sold it to" in rejected[ccn], ccn


def test_wrong_chain_numbers_have_quoted_ccns_and_a_system() -> None:
    corrected = CFG["systems"]["wrong_chain_numbers"] or {}
    for ccn, system in corrected.items():
        assert isinstance(ccn, str) and re.fullmatch(r"\d{6}", ccn), ccn
        assert isinstance(system, str) and system.strip()
    # A home office is either no parent at all or a parent under the wrong number, never both.
    assert not set(corrected) & set(CFG["systems"]["not_members"] or {})


def test_the_website_ranges_run_from_low_to_high() -> None:
    assert all(low < high for low, high in CFG["dashboard"]["meaningful_ranges"].values())


def test_hand_checked_members_have_quoted_ccns_and_a_system() -> None:
    # An unquoted 010033 would be read as a different number (octal), and never match a hospital.
    for ccn, system in (CFG["systems"]["confirmed_members"] or {}).items():
        assert isinstance(ccn, str) and re.fullmatch(r"\d{6}", ccn), ccn
        assert isinstance(system, str) and system.strip()
