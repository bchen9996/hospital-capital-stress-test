"""Capital ladder rules, tested rung by rung on hand-built hospitals."""

import pandas as pd
import pytest

from hcap import matcher

CFG = {
    "usda": {"max_town_population": 20000, "source": "usda-law-cite"},
    "hud_bank": {"min_operating_margin": 0.0, "min_debt_service_coverage": 1.25, "source": "hud-rule-cite"},
    "bonds": {"min_stressed_debt_service_coverage": 3.0, "min_net_patient_revenue": 75_000_000,
              "source": "fitch-median-cite"},
    "sale_leaseback": {"rent_yield_on_fixed_assets": 0.075, "min_combined_rent_coverage": 2.0, "can_be_primary": False,
                       "source": "reit-coverage-cite"},
}


def hospital(**overrides: object) -> dict:
    """A strong, large, urban hospital outside any low-income tract; tests override what they need."""
    base = {
        "ccn": "000001", "flags": "",
        "headroom_baseline": 10e6, "headroom_stressed": 5e6, "binding_scenario": "combined",
        "net_patient_revenue": 100e6, "operating_margin": 0.05,
        "ebida": 12e6, "ebida_stressed": 6e6,  # coverage 12x before stress, 6x in the worst scenario
        "ebida_combined": 8e6, "existing_debt_service": 1e6,
        "total_fixed_assets": 40e6,  # rent = 7.5% x 40M = 3M ; coverage = 8 / (1 + 3) = 2.0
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


def test_low_income_tract_gets_cdfi_and_unknown_tract_is_unknown() -> None:
    assert matcher.cdfi_nmtc(hospital(nmtc_eligible=True)).qualifies is True
    assert matcher.cdfi_nmtc(hospital(nmtc_eligible=False)).qualifies is False
    assert matcher.cdfi_nmtc(hospital(nmtc_eligible=None)).qualifies is None


def test_debt_service_coverage_handles_no_debt() -> None:
    assert matcher.debt_service_coverage(2.5e6, 1e6) == pytest.approx(2.5)
    assert matcher.debt_service_coverage(1.0, 0.0) == float("inf")
    assert matcher.debt_service_coverage(-1.0, 0.0) == float("-inf")


def test_hud_bank_uses_hud_floors_and_positive_stress() -> None:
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
    passed = matcher.bonds(hospital(), cfg)  # 6x in the worst scenario, $100M revenue
    assert passed.qualifies is True and "3.0x bar (fitch-median-cite)" in passed.reason
    assert matcher.bonds(hospital(ebida_stressed=3.0e6), cfg).qualifies is True  # exactly 3.0x
    thin = matcher.bonds(hospital(ebida_stressed=2.9e6), cfg)
    assert thin.qualifies is False and "2.90x" in thin.reason
    small = matcher.bonds(hospital(net_patient_revenue=50e6), cfg)
    assert small.qualifies is False and "placeholder" in small.reason


def test_bonds_without_debt_need_positive_stressed_cash_flow() -> None:
    cfg = CFG["bonds"]
    assert matcher.bonds(hospital(existing_debt_service=0.0, ebida_stressed=1.0), cfg).qualifies is True
    losing = matcher.bonds(hospital(existing_debt_service=0.0, ebida_stressed=-1.0), cfg)
    assert losing.qualifies is False and "cash flow is negative" in losing.reason


def test_rent_coverage_formula() -> None:
    # 8M / (1M existing + 7.5% x 40M = 3M rent) = 2.0
    assert matcher.rent_coverage(hospital(), 0.075) == pytest.approx(2.0)
    assert matcher.rent_coverage(hospital(total_fixed_assets=0), 0.075) is None


def test_sale_leaseback_is_alternate_only_and_always_warns() -> None:
    df = pd.DataFrame([hospital()])
    matches, details = matcher.run(df, CFG)
    row = matches.iloc[0]
    assert row["primary_match"] == "bonds"
    assert row["alternates"].split(" | ") == [matcher.LADDER["sale_leaseback"], matcher.LADDER["hud_bank"]]
    assert row["sale_leaseback_warning"].startswith("WARNING")
    slb = details[details["rung"] == "sale_leaseback"].iloc[0]
    assert slb["warning"].startswith("WARNING")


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


def test_missing_headroom_cannot_be_assessed() -> None:
    out = matcher.match_hospital(hospital(headroom_baseline=float("nan"), flags="interest negative, unusable"), CFG)
    assert out["primary"] == matcher.CANNOT_ASSESS and out["alternates"] == []
    assert "interest negative" in out["primary_reason"]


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
