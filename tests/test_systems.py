"""Health-system membership from the home office named on Worksheet S-2."""

import pandas as pd

from hcap import systems

ALIASES = {"BJC": "BJC HealthCare", "HCA": "HCA Healthcare", "MERCY": "Mercy"}


def test_clean_name() -> None:
    assert systems.clean_name("  bjc health-system,  inc. ") == "BJC HEALTH SYSTEM INC"
    assert systems.clean_name(None) is None and systems.clean_name("   ") is None


def test_alias_keywords_match_whole_words_only() -> None:
    assert systems.system_key("HCA INC", ALIASES) == ("HCA Healthcare", True)
    # "HEALTHCARE" contains the letters HCA; it must not match the HCA alias
    assert systems.system_key("BJC HEALTHCARE", ALIASES) == ("BJC HealthCare", True)
    assert systems.system_key("ACME HEALTHCARE", ALIASES) == ("ACME HEALTHCARE", False)
    assert systems.system_key(None, ALIASES) == (None, False)


def test_assign_systems_rules() -> None:
    df = pd.DataFrame({"home_office_name": [
        "MERCY HEALTH EAST",        # alias: member even if alone
        "Ozark Partners",           # no alias, named by two hospitals: member
        "OZARK PARTNERS",
        "New Town Hospital Corp",   # no alias, named by one hospital (own holding company): not a member
        None,                       # no home office: not a member
    ]})
    out = systems.assign_systems(df, ALIASES, min_hospitals=2)
    assert out["system_member"].tolist() == [True, True, True, False, False]
    assert out["system_name"].iloc[:3].tolist() == ["Mercy", "OZARK PARTNERS", "OZARK PARTNERS"]
    assert out["system_name"].iloc[3:].isna().all()
