"""Every rate, term and threshold in config.yaml says where it comes from."""

from hcap import stress
from hcap.config import load_config

CFG = load_config()


def test_every_capital_type_is_labelled_with_a_source() -> None:
    for key, terms in CFG["capital_types"].items():
        assert terms["rate_basis"] in {"sourced", "placeholder"}, key
        assert terms["term_basis"] in {"sourced", "placeholder"}, key
        assert terms["source"].strip(), key
        if "sourced" in (terms["rate_basis"], terms["term_basis"]):
            assert terms["as_of"], f"{key}: a sourced value needs an as-of date"


def test_placeholder_rates_say_no_public_figure_exists() -> None:
    for key, terms in CFG["capital_types"].items():
        if terms["rate_basis"] == "placeholder":
            assert "no public" in terms["source"].lower(), key


def test_ladder_sections_carry_the_citation_the_reasons_quote() -> None:
    for rung in ["usda", "hud_bank", "bonds", "sale_leaseback"]:
        assert CFG["capital_ladder"][rung]["source"].strip(), rung


def test_sale_leaseback_rent_yield_matches_its_capital_type() -> None:
    ladder = CFG["capital_ladder"]["sale_leaseback"]["rent_yield_on_fixed_assets"]
    assert ladder == CFG["capital_types"]["sale_leaseback"]["annual_rate"]


def test_hud_fee_is_part_of_the_all_in_rate() -> None:
    hud = CFG["capital_types"]["hud_242"]
    assert stress.all_in_rate(hud) == hud["annual_rate"] + hud["annual_fee"]
