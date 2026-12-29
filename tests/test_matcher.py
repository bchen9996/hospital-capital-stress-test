"""Capital ladder rules, tested rung by rung on hand-built hospitals."""

import re

import pandas as pd
import pytest

from hcap import fallback, matcher, stress, systems

CFG = {
    "usda": {"max_town_population": 20000, "source": "usda-law-cite", "for_profit_allowed": False, "owner_rule": "usda-owner-cite"},
    "hud_bank": {"years": 3, "min_operating_margin": 0.0, "min_debt_service_coverage": 1.25,
                 "turnaround_positive_margin_years": 2, "turnaround_min_debt_service_coverage": 1.4,
                 "source": "hud-rule-cite"},
    "bonds": {"min_stressed_debt_service_coverage": 3.0, "min_net_patient_revenue": 75_000_000,
              "typical_debt_service_share_of_revenue": 0.025, "source": "fitch-median-cite",
              "typical_debt_source": "fitch-debt-cite", "for_profit_allowed": False, "owner_rule": "bond-owner-cite"},
    "sale_leaseback": {"rent_yield_on_fixed_assets": 0.075, "min_rent_share_of_revenue": 0.02,
                       "min_combined_rent_coverage": 2.0, "can_be_primary": False,
                       "source": "reit-coverage-cite", "rent_share_source": "reit-rent-cite"},
}


def hospital(**overrides: object) -> dict:
    """A strong, large, urban hospital outside any low-income tract; tests override what they need."""
    base = {
        "ccn": "000001", "flags": "",
        "headroom_baseline": 10e6, "headroom_stressed": 5e6, "binding_scenario": "combined",
        "net_patient_revenue": 100e6, "operating_margin": 0.05,
        "ebida": 12e6, "ebida_stressed": 10e6,  # worst scenario: 10x own debt, 4x a typical 2.5M load
        "ebida_combined": 8e6, "existing_debt_service": 1e6,
        # rent = 7.5% x 40M = 3M, above the floor of 2% x 100M = 2M ; coverage = 8 / (1 + 3) = 2.0
        "total_fixed_assets": 40e6,
        "town_population": 150_000, "town_name": "Bigtown", "town_source": "geocoded address",
        "nmtc_eligible": False, "tract_geoid": "29000000100",
    }
    return {**base, **overrides}


def test_negative_baseline_goes_to_grants_only() -> None:
    out = matcher.match_hospital(hospital(headroom_baseline=-2e6, headroom_stressed=-6e6, ebida_combined=-1e6,
                                          ebida=0.5e6, ebida_stressed=-3e6, operating_margin=-0.04,
                                          town_population=3000, nmtc_eligible=True), CFG)
    assert out["primary"] == "grants_affiliation"
    assert out["alternates"] == []  # rural and low-income tract do not help: it cannot carry a loan
    assert "-$2.0M" in out["primary_reason"]


def test_thin_rural_hospital_gets_usda() -> None:
    # baseline 0.5M on 100M revenue = 0.5% (thin), negative under stress, town of 4,000
    out = matcher.match_hospital(hospital(headroom_baseline=0.5e6, headroom_stressed=-1e6, ebida_combined=0,
                                          ebida_stressed=0, town_population=4000), CFG)
    assert out["primary"] == "usda" and out["alternates"] == []


def test_town_over_limit_fails_usda() -> None:
    assert matcher.usda(hospital(town_population=20001), CFG["usda"]).qualifies is False
    passed = matcher.usda(hospital(town_population=20000), CFG["usda"])
    assert passed.qualifies is True and "20,000-person limit (usda-law-cite)" in passed.reason


def test_a_for_profit_owner_is_shut_out_of_bonds_and_usda_only() -> None:
    row = hospital(town_population=3000, nmtc_eligible=True)
    open_to = {v.rung: v.qualifies for v in matcher.all_verdicts(row, CFG)}
    assert open_to["bonds"] and open_to["usda"]
    barred = {v.rung: v for v in matcher.all_verdicts({**row, "for_profit": True}, CFG)}
    assert barred["bonds"].qualifies is False and barred["bonds"].reason == "Its owner is for-profit. bond-owner-cite."
    assert barred["usda"].qualifies is False and barred["usda"].reason == "Its owner is for-profit. usda-owner-cite."
    for rung in ("cdfi_nmtc", "hud_bank", "sale_leaseback"):
        assert barred[rung].qualifies == open_to[rung]


def test_the_next_rung_takes_over_for_a_for_profit_owner() -> None:
    assert matcher.match_hospital(hospital(), CFG)["primary"] == "bonds"
    assert matcher.match_hospital(hospital(for_profit=True), CFG)["primary"] == "hud_bank"
    thin = hospital(headroom_baseline=0.5e6, headroom_stressed=-1e6, ebida_combined=0, ebida_stressed=0, town_population=4000)
    assert matcher.match_hospital({**thin, "for_profit": True}, CFG)["primary"] == "grants_affiliation"


@pytest.mark.parametrize("for_profit", [False, None, float("nan"), pd.NA])
def test_other_owners_are_not_shut_out(for_profit: object) -> None:
    assert matcher.bonds(hospital(for_profit=for_profit), CFG["bonds"]).qualifies is True


def test_the_owner_rule_can_be_turned_off_for_each_rung() -> None:
    row = hospital(for_profit=True, town_population=3000)
    assert matcher.bonds(row, {**CFG["bonds"], "for_profit_allowed": True}).qualifies is True
    assert matcher.usda(row, {**CFG["usda"], "for_profit_allowed": True}).qualifies is True


def test_low_income_tract_gets_cdfi_and_unknown_tract_is_unknown() -> None:
    assert matcher.cdfi_nmtc(hospital(nmtc_eligible=True)).qualifies is True
    assert matcher.cdfi_nmtc(hospital(nmtc_eligible=False)).qualifies is False
    not_listed = matcher.cdfi_nmtc(hospital(nmtc_eligible=None))
    assert not_listed.qualifies is None and "29000000100 is not in the CDFI Fund's file" in not_listed.reason
    not_located = matcher.cdfi_nmtc(hospital(nmtc_eligible=None, tract_geoid=None))
    assert not_located.qualifies is None and "could not be geocoded" in not_located.reason


def test_debt_service_coverage_handles_no_debt() -> None:
    assert matcher.debt_service_coverage(2.5e6, 1e6) == pytest.approx(2.5)
    assert matcher.debt_service_coverage(1.0, 0.0) == float("inf")
    assert matcher.debt_service_coverage(-1.0, 0.0) == float("-inf")


def three_years(**overrides: object) -> dict:
    """The default hospital with three usable years: 4% aggregate margin, 2.0x average coverage."""
    multi_year = {"usable_years": 3, "aggregate_operating_margin": 0.04, "average_debt_service_coverage": 2.0,
                  "recent_positive_margin_years": 3}
    return hospital(**{**multi_year, **overrides})


def test_hud_bank_three_years_meets_both_floors() -> None:
    passed = matcher.hud_bank(three_years(), CFG["hud_bank"])
    assert passed.qualifies is True
    assert "Over 3 years the aggregate operating margin is 4.0%" in passed.reason
    assert "2.00x on average" in passed.reason and "hud-rule-cite" in passed.reason
    assert "turnaround" not in passed.reason and "stand-in" not in passed.reason


def test_hud_bank_three_year_margin_fails_without_two_positive_years() -> None:
    failed = matcher.hud_bank(three_years(aggregate_operating_margin=-0.01, recent_positive_margin_years=1),
                              CFG["hud_bank"])
    assert failed.qualifies is False
    assert "under HUD's 0% floor" in failed.reason and "turnaround exception does not apply" in failed.reason


def test_hud_bank_margin_turnaround_exception() -> None:
    passed = matcher.hud_bank(three_years(aggregate_operating_margin=-0.01, recent_positive_margin_years=2),
                              CFG["hud_bank"])
    assert passed.qualifies is True
    assert "margin test only through HUD's turnaround exception" in passed.reason
    assert "HUD decides case by case" in passed.reason


def test_hud_bank_coverage_turnaround_exception_needs_1_4x_in_the_latest_year() -> None:
    cfg = CFG["hud_bank"]
    # Average 1.0x misses 1.25x; latest year EBIDA 1.4M / debt service 1M = 1.40x meets the exception.
    passed = matcher.hud_bank(three_years(average_debt_service_coverage=1.0, ebida=1.4e6), cfg)
    assert passed.qualifies is True and "coverage test only through HUD's turnaround exception (1.40x" in passed.reason
    failed = matcher.hud_bank(three_years(average_debt_service_coverage=1.0, ebida=1.39e6), cfg)
    assert failed.qualifies is False and "1.39x is under HUD's 1.4x turnaround exception" in failed.reason


@pytest.mark.parametrize("coverage, from_totals, qualifies, wording", [
    (1.5, False, True, "cash flow covers debt payments 1.50x on average"),
    (float("inf"), False, True, "no debt payments in any year, with positive cash flow every year"),
    (1.5, True, True, "total cash flow covers total debt payments 1.50x (cash flow was not positive in every year"),
    (float("inf"), True, True, "no debt payments in any year, with positive total cash flow (cash flow was not"),
    (-0.4, True, False, "total cash flow was negative, so it did not cover debt payments"),
    (float("-inf"), True, False, "no debt payments in any year, and total cash flow was not positive"),
])
def test_hud_bank_says_how_the_years_were_combined(
    coverage: float, from_totals: bool, qualifies: bool, wording: str
) -> None:
    row = three_years(average_debt_service_coverage=coverage, coverage_from_totals=from_totals, ebida=1e6)
    verdict = matcher.hud_bank(row, CFG["hud_bank"])  # latest year 1.0x, so no turnaround exception
    assert verdict.qualifies is qualifies and wording in verdict.reason


@pytest.mark.parametrize("flag, expected", [(True, True), (False, False), (None, False), (float("nan"), False), (pd.NA, False)])
def test_missing_coverage_flag_means_averaged(flag: object, expected: bool) -> None:
    test = matcher.hud_test(three_years(coverage_from_totals=flag), CFG["hud_bank"])
    assert test is not None and test.coverage_from_totals is expected


@pytest.mark.parametrize("own_debt", [0.0, 1e6, 5e6])
@pytest.mark.parametrize("years", [1, 3])
def test_no_reason_prints_a_negative_or_infinite_ratio(own_debt: float, years: int) -> None:
    average = -1e6 / own_debt if own_debt else float("-inf")
    row = three_years(usable_years=years, existing_debt_service=own_debt, ebida=-1e6, ebida_stressed=-2e6,
                      ebida_combined=-2e6, average_debt_service_coverage=average, coverage_from_totals=True)
    reasons = {v.rung: v.reason for v in matcher.all_verdicts(row, CFG)}
    assert not any(re.search(r"-[\d.]+x|inf|-[\d.]+ times", reason) for reason in reasons.values())
    assert all("not positive" in reasons[r] or "negative" in reasons[r] for r in ("hud_bank", "bonds", "sale_leaseback"))


def test_hud_bank_three_years_still_needs_positive_stress() -> None:
    failed = matcher.hud_bank(three_years(headroom_stressed=-1), CFG["hud_bank"])
    assert failed.qualifies is False and "does not stay positive" in failed.reason


def test_hud_bank_with_fewer_years_uses_the_latest_year_and_says_so() -> None:
    cfg = CFG["hud_bank"]
    # Two usable years: the multi-year figures are ignored (a failing aggregate would otherwise sink it).
    row = hospital(usable_years=2, aggregate_operating_margin=-0.5, average_debt_service_coverage=0.1)
    passed = matcher.hud_bank(row, cfg)
    assert passed.qualifies is True and passed.reason.startswith("Only 2 usable years of cost reports")
    assert "one-year stand-in" in passed.reason and "Operating margin is 5.0%" in passed.reason
    one = matcher.hud_bank(hospital(usable_years=1), cfg)
    assert one.reason.startswith("Only the latest year of cost reports is usable")


@pytest.mark.parametrize("kind", [fallback.USED, fallback.ADDED])
def test_reasons_name_the_year_of_an_older_report(kind: str) -> None:
    older = {"older_report": kind, "fy_end": pd.Timestamp("2024-06-30")}
    one = matcher.hud_bank(hospital(usable_years=2, **older), CFG["hud_bank"])
    assert "applied to the year ending June 30, 2024 alone" in one.reason and "latest year" not in one.reason
    # A newer year may still be usable for HUD's test, so the reason says where the count ends.
    assert one.reason.startswith("Only 2 usable years of cost reports up to the one used here, so")
    assert matcher.hud_bank(hospital(usable_years=1, **older), CFG["hud_bank"]).reason.startswith(
        "Only one year of cost reports up to the one used here is usable, so")
    turnaround = three_years(average_debt_service_coverage=1.0, ebida=1.4e6, **older)
    assert "1.40x in the year ending June 30, 2024" in matcher.hud_bank(turnaround, CFG["hud_bank"]).reason
    held = hospital(usable_years=1, older_report=fallback.HELD_BACK, fy_end=pd.Timestamp("2025-06-30"))
    assert "the latest year" in matcher.hud_bank(held, CFG["hud_bank"]).reason


def test_hud_test_reports_how_each_test_was_met() -> None:
    test = matcher.hud_test(three_years(aggregate_operating_margin=-0.01, recent_positive_margin_years=2),
                            CFG["hud_bank"])
    assert (test.years_used, test.margin_ok, test.margin_turnaround) == (3, True, True)
    assert (test.coverage_ok, test.coverage_turnaround) == (True, False)
    fallback = matcher.hud_test(hospital(), CFG["hud_bank"])
    assert fallback.years_used == 1 and fallback.years_available == 0


def test_hud_bank_uses_hud_floors_and_positive_stress() -> None:
    """One-year stand-in (no multi-year figures on the row)."""
    cfg = CFG["hud_bank"]
    passed = matcher.hud_bank(hospital(), cfg)
    assert passed.qualifies is True and "hud-rule-cite" in passed.reason
    assert matcher.hud_bank(hospital(operating_margin=0.0), cfg).qualifies is True  # 0% meets the floor
    low_margin = matcher.hud_bank(hospital(operating_margin=-0.001), cfg)
    assert low_margin.qualifies is False and "Operating margin is -0.1%" in low_margin.reason
    assert matcher.hud_bank(hospital(ebida=1.25e6), cfg).qualifies is True  # coverage exactly 1.25
    assert matcher.hud_bank(hospital(ebida=1.2e6), cfg).qualifies is False  # 1.20 < 1.25
    turns_negative = matcher.hud_bank(hospital(headroom_stressed=-1), cfg)
    assert turns_negative.qualifies is False and "does not stay positive" in turns_negative.reason


def test_hud_bank_with_no_debt_or_no_margin() -> None:
    cfg = CFG["hud_bank"]
    no_debt = matcher.hud_bank(hospital(existing_debt_service=0.0), cfg)
    assert no_debt.qualifies is True and "no debt payments" in no_debt.reason
    assert matcher.hud_bank(hospital(operating_margin=float("nan")), cfg).qualifies is None


def test_bonds_need_stressed_coverage_at_the_bbb_median_and_scale() -> None:
    cfg = CFG["bonds"]
    own = {"existing_debt_service": 4e6}  # above the typical 2.5% x 100M = 2.5M, so its own debt is tested
    passed = matcher.bonds(hospital(**own, ebida_stressed=12e6), cfg)  # exactly 3.0x, $100M revenue
    assert passed.qualifies is True and "3.0x bar (fitch-median-cite)" in passed.reason
    assert "typical" not in passed.reason
    thin = matcher.bonds(hospital(**own, ebida_stressed=11.6e6), cfg)
    assert thin.qualifies is False and "covers debt payments 2.90x" in thin.reason
    small = matcher.bonds(hospital(net_patient_revenue=50e6), cfg)
    assert small.qualifies is False and "placeholder" in small.reason


@pytest.mark.parametrize("own_debt, wording", [(0.0, "it has no debt payments of its own"),
                                               (1e6, "its own debt payments are smaller, $1.0M a year")])
def test_bonds_with_little_or_no_debt_are_tested_on_a_typical_load(own_debt: float, wording: str) -> None:
    cfg = CFG["bonds"]  # typical load = 2.5% x 100M = 2.5M, so 3.0x needs 7.5M
    passed = matcher.bonds(hospital(existing_debt_service=own_debt, ebida_stressed=7.5e6), cfg)
    assert passed.qualifies is True and wording in passed.reason and "fitch-debt-cite" in passed.reason
    thin = matcher.bonds(hospital(existing_debt_service=own_debt, ebida_stressed=7.4e6), cfg)
    assert thin.qualifies is False and "2.96x a typical bond issuer's debt payments" in thin.reason
    assert matcher.bonds(hospital(existing_debt_service=own_debt, ebida_stressed=-1.0), cfg).qualifies is False


def test_bond_coverage_uses_the_larger_debt_load() -> None:
    cfg = CFG["bonds"]
    assert matcher.bond_coverage(hospital(), cfg) == pytest.approx(4.0)  # 10M / 2.5M, not 10M / 1M
    assert matcher.uses_typical_debt(hospital(existing_debt_service=2.5e6), cfg) is False  # equal: its own
    assert matcher.bond_coverage(hospital(existing_debt_service=5e6), cfg) == pytest.approx(2.0)


def test_rent_coverage_formula() -> None:
    # 8M / (1M existing + 7.5% x 40M = 3M rent) = 2.0
    assert matcher.rent_coverage(hospital(), CFG["sale_leaseback"]) == pytest.approx(2.0)


def test_estimated_rent_is_the_larger_of_book_value_and_revenue_share() -> None:
    cfg = CFG["sale_leaseback"]
    assert matcher.estimated_rent(hospital(), cfg) == pytest.approx(3e6)  # 7.5% x 40M beats 2% x 100M
    written_down = hospital(total_fixed_assets=4e6)  # 7.5% x 4M = 0.3M, so the floor of 2M applies
    assert matcher.estimated_rent(written_down, cfg) == pytest.approx(2e6)
    assert matcher.rent_coverage(written_down, cfg) == pytest.approx(8 / 3)  # 8M / (1M + 2M)
    assert "($3.0M a year, 7.50% of its fixed assets' book value)" in matcher.sale_leaseback(hospital(), cfg).reason
    assert "($2.0M a year, 2% of net patient revenue, reit-rent-cite)" in matcher.sale_leaseback(written_down, cfg).reason


@pytest.mark.parametrize("fixed", [0, -5e6, None, float("nan")])
def test_no_fixed_assets_means_no_rent_estimate(fixed: float | None) -> None:
    row = hospital(total_fixed_assets=fixed)
    assert matcher.estimated_rent(row, CFG["sale_leaseback"]) is None
    assert matcher.rent_coverage(row, CFG["sale_leaseback"]) is None
    assert matcher.sale_leaseback(row, CFG["sale_leaseback"]).qualifies is None


def test_sale_leaseback_is_alternate_only_and_always_warns() -> None:
    df = pd.DataFrame([hospital()])
    matches, details = matcher.run(df, CFG)
    row = matches.iloc[0]
    assert row["primary_match"] == "bonds"
    assert row["alternates"].split(" | ") == [matcher.LADDER["sale_leaseback"], matcher.LADDER["hud_bank"]]
    assert row["sale_leaseback_warning"].startswith("WARNING")
    slb = details[details["rung"] == "sale_leaseback"].iloc[0]
    assert slb["warning"].startswith("WARNING")


def test_rent_coverage_just_under_the_bar_does_not_read_as_equal_to_it() -> None:
    reason = matcher.sale_leaseback(hospital(ebida_combined=7.88e6), CFG["sale_leaseback"]).reason  # 7.88 / 4 = 1.97
    assert ") 1.97 times, below the 2.0x bar" in reason
    reason = matcher.sale_leaseback(hospital(ebida_combined=7.99e6), CFG["sale_leaseback"]).reason  # 1.9975
    assert ") 1.99 times, below the 2.0x bar" in reason


def test_ratio_rounds_down_only_when_rounding_would_reach_the_bar() -> None:
    assert matcher.ratio(2.2951, 2.3) == "2.29"
    assert matcher.ratio(2.3, 2.3) == "2.30"
    assert matcher.ratio(1.186, 2.3) == "1.19"
    assert matcher.ratio(2.396, 2.3) == "2.40"
    assert matcher.times(1.3999, 1.4) == "1.39x"


def test_rent_share_with_half_a_percent_is_not_rounded_in_the_reason() -> None:
    cfg = {**CFG["sale_leaseback"], "min_rent_share_of_revenue": 0.055}
    assert "5.5% of net patient revenue" in matcher.rent_text(hospital(total_fixed_assets=1.0), cfg)


def test_sale_leaseback_below_threshold_is_not_offered() -> None:
    out = matcher.match_hospital(hospital(ebida_combined=7.9e6), CFG)  # coverage 1.98
    assert "sale_leaseback" not in out["alternates"]
    reason = matcher.sale_leaseback(hospital(ebida_combined=7.9e6), CFG["sale_leaseback"]).reason
    assert "2.0x bar (reit-coverage-cite)" in reason


def test_positive_but_nothing_qualifies_falls_back_to_grants() -> None:
    # thin, urban, not low-income, negative under stress
    out = matcher.match_hospital(hospital(headroom_baseline=0.5e6, headroom_stressed=-1e6, ebida_combined=0,
                                          ebida_stressed=0), CFG)
    assert out["primary"] == "grants_affiliation"
    assert "meets no debt rung" in out["primary_reason"]
    assert "does not stay positive under stress" in out["primary_reason"]


def test_fallback_reason_names_the_margin_when_that_is_what_fails() -> None:
    # headroom holds up under stress, but the hospital loses money and is short of the bond bar
    out = matcher.match_hospital(hospital(operating_margin=-0.05, ebida_stressed=7e6), CFG)
    assert out["primary"] == "grants_affiliation"
    assert "The margin is under HUD's 0% floor" in out["primary_reason"]
    assert "under stress" not in out["primary_reason"]


INPUTS = dict.fromkeys(stress.INPUTS, 1e6)  # every figure the stress test needs


def test_missing_headroom_cannot_be_assessed() -> None:
    missing = float("nan")
    row = {**hospital(headroom_baseline=missing, headroom_stressed=missing), **INPUTS,
           "interest_expense": missing, "depreciation": missing, "current_portion_ltd": missing}
    out = matcher.match_hospital(row, CFG)
    assert out["primary"] == matcher.CANNOT_ASSESS and out["alternates"] == []
    assert out["primary_reason"] == ("Headroom could not be calculated, because the cost report has no usable figure for "
                                     "interest expense, depreciation or short-term debt.")


def test_missing_stressed_headroom_cannot_be_assessed_and_meets_no_rung() -> None:
    # what a hospital with unusable patient revenue looks like: a baseline, but no stress result
    missing = float("nan")
    row = {**hospital(operating_margin=missing, headroom_stressed=missing, ebida_stressed=missing, ebida_combined=missing),
           **INPUTS, "net_patient_revenue": missing, "medicaid_revenue_est": missing}
    matches, details = matcher.run(pd.DataFrame([{**row, "system_member": False}]), CFG)
    assert matches.iloc[0]["standalone_match"] == matcher.CANNOT_ASSESS
    assert matches.iloc[0]["standalone_reason"] == ("It could not be stress-tested, because the cost report has no usable "
                                                    "figure for net patient revenue.")
    assert details.empty  # no rung is tested at all


def test_a_coverage_ratio_too_large_to_mean_anything_is_put_in_words() -> None:
    assert matcher.coverage_text(100.0, 1.25) == "cash flow covers debt payments 100.00x"
    assert matcher.coverage_text(113_092_810.19, 1.25) == "cash flow covers debt payments over 100x"


SYSTEM_CFG = {**CFG, "system_members": {"primary_is_system_level": True}}


def test_system_member_gets_system_level_primary_and_keeps_standalone_result() -> None:
    out = matcher.match_hospital(hospital(system_member=True, system_name="Mercy"), SYSTEM_CFG)
    assert out["primary"] == matcher.SYSTEM_LEVEL and "Part of Mercy" in out["primary_reason"]
    assert out["standalone"] == "bonds"  # what the default strong hospital gets on its own figures
    assert out["alternates"] == ["sale_leaseback", "hud_bank"]


def test_system_track_can_be_switched_off() -> None:
    cfg = {**CFG, "system_members": {"primary_is_system_level": False}}
    out = matcher.match_hospital(hospital(system_member=True, system_name="Mercy"), cfg)
    assert out["primary"] == out["standalone"] == "bonds"


def test_independent_and_unknown_membership_use_their_own_figures() -> None:
    for member in (False, None, float("nan")):
        out = matcher.match_hospital(hospital(system_member=member), SYSTEM_CFG)
        assert out["primary"] == "bonds"


def test_system_member_without_headroom_is_still_system_level() -> None:
    row = hospital(system_member=True, system_name="SSM Health", headroom_baseline=float("nan"))
    out = matcher.match_hospital(row, SYSTEM_CFG)
    assert out["primary"] == matcher.SYSTEM_LEVEL and out["standalone"] == matcher.CANNOT_ASSESS


def test_run_writes_standalone_columns() -> None:
    df = pd.DataFrame([hospital(ccn="1", system_member=True, system_name="Mercy"),
                       hospital(ccn="2", system_member=False, system_name=None)])
    matches, details = matcher.run(df, SYSTEM_CFG)
    assert matches["primary_label"].tolist() == [matcher.SYSTEM_LEVEL_LABEL, "Tax-exempt municipal bonds"]
    assert matches["standalone_label"].tolist() == ["Tax-exempt municipal bonds"] * 2
    assert len(details) == 12  # six rungs each
    assert (matches["sale_leaseback_warning"] != "").all()  # both fit sale-leaseback, so both warn


def test_money_format() -> None:
    assert matcher.money(3_200_000) == "$3.2M" and matcher.money(-450_000) == "-$450K"


def test_hud_reason_notes_government_income_only_when_it_decides_the_margin_test() -> None:
    cfg = CFG["hud_bank"]
    money_in = {"operating_revenue": 100e6, "margin_expenses": 105e6, "operating_margin": -0.05,
                "uncounted_government_income": 8e6}
    one_year = matcher.hud_bank(hospital(**money_in), cfg)  # (108 - 105) / 108 would be positive
    assert one_year.qualifies is False
    assert "if its government appropriations ($8.0M in the latest year) counted" in one_year.reason
    too_small = matcher.hud_bank(hospital(**{**money_in, "uncounted_government_income": 1e6}), cfg)
    assert "government appropriations" not in too_small.reason

    failing = three_years(**money_in, aggregate_operating_margin=-0.04, recent_positive_margin_years=0,
                          aggregate_operating_margin_with_government=0.01,
                          recent_positive_margin_years_with_government=1)
    assert "government appropriations" in matcher.hud_bank(failing, cfg).reason
    still = {**failing, "aggregate_operating_margin_with_government": -0.01}
    assert "government appropriations" not in matcher.hud_bank(still, cfg).reason
    turnaround = {**still, "recent_positive_margin_years_with_government": 2}
    assert "government appropriations" in matcher.hud_bank(turnaround, cfg).reason
    passing = three_years(**{**money_in, "operating_margin": 0.05})
    assert "government appropriations" not in matcher.hud_bank(passing, cfg).reason


CAPPED = {"excess_non_operating_income": 6e6, "average_non_operating_income": 2e6, "other_income_non_operating": 8e6}


def test_reason_says_when_non_operating_income_was_capped() -> None:
    reason = matcher.match_hospital(hospital(**CAPPED), CFG)["primary_reason"]
    assert "at its average over recent years, $2.0M, not the latest year's $8.0M." in reason
    for excess in (0.0, float("nan")):
        plain = matcher.match_hospital(hospital(**{**CAPPED, "excess_non_operating_income": excess}), CFG)
        assert "non-operating income" not in plain["primary_reason"]


def test_hud_coverage_reads_full_ebida_even_when_capped() -> None:
    # EBIDA 1.25M covers the 1M debt service exactly 1.25x; after the cap only 0.5M would be left.
    row = hospital(**CAPPED, ebida=1.25e6, recurring_ebida=0.5e6)
    assert matcher.hud_bank(row, CFG["hud_bank"]).qualifies is True


def test_system_reason_does_not_mention_the_cap() -> None:
    row = hospital(**CAPPED, system_member=True, system_name="SSM Health")
    out = matcher.match_hospital(row, {**CFG, "system_members": {"primary_is_system_level": True}})
    assert "non-operating" not in out["primary_reason"] and "non-operating" in out["standalone_reason"]


def test_system_known_from_a_shared_balance_sheet_does_not_claim_a_home_office() -> None:
    row = hospital(system_member=True, system_name="BIG HOSPITAL group")
    named = matcher.match_hospital(row, SYSTEM_CFG)["primary_reason"]
    shared = matcher.match_hospital({**row, "system_source": "shared balance sheet"}, SYSTEM_CFG)["primary_reason"]
    assert "going by the home office in its cost report" in named and "balance sheet" not in named
    assert "filed the same balance sheet" in shared and "home office" not in shared


def test_system_known_from_owners_or_by_hand_says_so() -> None:
    row = hospital(system_member=True, system_name="ACME")
    owned = matcher.match_hospital({**row, "system_source": systems.OWNERSHIP}, SYSTEM_CFG)["primary_reason"]
    by_hand = matcher.match_hospital({**row, "system_source": systems.CONFIRMED}, SYSTEM_CFG)["primary_reason"]
    assert "Medicare's ownership records" in owned and "home office" not in owned
    assert "public sources" in by_hand and "checked by hand" in by_hand


def test_a_closed_hospital_gets_no_match_even_in_a_system() -> None:
    row = hospital(medicare_status="closed", medicare_note="CMS ended this number.", system_member=True, system_name="BIG")
    out = matcher.match_hospital(row, CFG)
    assert out["primary"] == out["standalone"] == matcher.CLOSED
    assert out["primary_reason"] == "CMS ended this number."
    assert out["alternates"] == [] and out["verdicts"] == []


def test_a_changed_number_keeps_its_match() -> None:
    changed = matcher.match_hospital(hospital(medicare_status="changed", medicare_note="Now 001300."), CFG)
    assert changed["primary"] == matcher.match_hospital(hospital(), CFG)["primary"]
    assert not matcher.is_closed(hospital(medicare_status=float("nan")))


def test_run_labels_a_closed_hospital_and_lists_no_rungs() -> None:
    frame = pd.DataFrame([hospital(medicare_status="closed", medicare_note="Ended."), hospital(ccn="000002", medicare_status=None)])
    matches, details = matcher.run(frame, CFG)
    assert matches["primary_label"].tolist()[0] == matcher.CLOSED_LABEL
    assert set(details["ccn"]) == {"000002"}
