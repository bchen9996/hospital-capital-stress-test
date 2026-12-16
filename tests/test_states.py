"""The state reference table and the `states:` setting."""

import pytest

from hcap import states


def test_all_means_50_states_and_dc() -> None:
    codes = states.resolve_states("all")
    assert len(codes) == 51 and "DC" in codes and "PR" not in codes


def test_a_list_is_checked_and_normalised() -> None:
    assert states.resolve_states(["mo", " KS "]) == ["MO", "KS"]
    with pytest.raises(ValueError, match="PR"):
        states.resolve_states(["MO", "PR"])
    with pytest.raises(ValueError):
        states.resolve_states("MO")


def test_fips_and_names() -> None:
    assert states.fips("MO") == "29" and states.name("MO") == "Missouri"
    assert states.fips("GU") is None and states.name(None) is None
