"""Health-system membership from the home office on Worksheet S-2 (chain number and name)."""

import pandas as pd

from hcap import systems

CHAIN_ALIASES = {"HB1812": "Mercy", "HB1815": "Mercy"}
NAME_ALIASES = {"BJC": "BJC HealthCare", "HCA": "HCA Healthcare"}
IGNORE = ["PALMETTO GBA", "NOVITAS"]


def offices(rows: list[tuple[str | None, str | None]]) -> pd.DataFrame:
    """Hospitals from (home office name, chain number) pairs."""
    return pd.DataFrame({
        "ccn": [f"{i:06d}" for i in range(len(rows))],
        "home_office_name": [name for name, _ in rows],
        "home_office_chain": [chain for _, chain in rows],
    })


def assign(rows: list[tuple[str | None, str | None]]) -> pd.DataFrame:
    return systems.assign_systems(offices(rows), CHAIN_ALIASES, NAME_ALIASES, IGNORE, min_hospitals=2)


def test_clean_name() -> None:
    assert systems.clean_name("  bjc health-system,  inc. ") == "BJC HEALTH SYSTEM INC"
    assert systems.clean_name(None) is None and systems.clean_name("   ") is None


def test_clean_chain_reads_letter_o_and_i_as_digits() -> None:
    assert systems.clean_chain(" 44ho70 ") == "44H070"
    assert systems.clean_chain("95II51") == systems.clean_chain("951151")
    assert systems.clean_chain(None) is None and systems.clean_chain("  ") is None


def test_name_alias_keywords_match_whole_words_only() -> None:
    assert systems.name_alias("HCA INC", NAME_ALIASES) == "HCA Healthcare"
    # "HEALTHCARE" contains the letters HCA; it must not match the HCA alias
    assert systems.name_alias("BJC HEALTHCARE", NAME_ALIASES) == "BJC HealthCare"
    assert systems.name_alias("ACME HEALTHCARE", NAME_ALIASES) is None
    assert systems.name_alias(None, NAME_ALIASES) is None


def test_group_key_order_chain_alias_then_name_alias_then_chain_then_name() -> None:
    assert systems.group_key("BJC HEALTHCARE", "HB1812", CHAIN_ALIASES, NAME_ALIASES) == ("Mercy", True)
    assert systems.group_key("BJC HEALTHCARE", "HB9999", CHAIN_ALIASES, NAME_ALIASES) == ("BJC HealthCare", True)
    assert systems.group_key("Acme Health", "HB9999", CHAIN_ALIASES, NAME_ALIASES) == ("chain HB9999", False)
    assert systems.group_key("Acme Health", None, CHAIN_ALIASES, NAME_ALIASES) == ("ACME HEALTH", False)
    assert systems.group_key(None, None, CHAIN_ALIASES, NAME_ALIASES) == (None, False)


def test_chain_number_groups_spelling_variants() -> None:
    out = assign([("ACME HEALTH", "HB0001"), ("Acme Health System Inc", "HBO001"), ("ACME HLTH", "HB0001")])
    assert out["system_member"].all()
    assert out["system_name"].nunique() == 1
    assert out["system_name"].iloc[0] == "ACME HEALTH"  # most common name within the chain group


def test_chain_alias_merges_regional_home_offices() -> None:
    out = assign([("MERCY HEALTH EAST COMMUNITIES", "HB1812"), ("MERCY HEALTH SPRINGFIELD", "HB1815")])
    assert out["system_member"].all() and set(out["system_name"]) == {"Mercy"}


def test_singleton_chain_is_member_only_when_its_name_is_shared() -> None:
    out = assign([
        ("TRINITY HEALTH", "HB0100"), ("TRINITY HEALTH", "HB0100"),  # a system's main home office
        ("TRINITY HEALTH", "HB0200"),                                # same name, its own regional number
        ("New Town Hospital Corp", "HB0300"),                        # own holding company: independent
        (None, None),                                                # no home office: independent
    ])
    assert out["system_member"].tolist() == [True, True, True, False, False]
    assert out["system_name"].iloc[:3].tolist() == ["TRINITY HEALTH"] * 3
    assert out["system_name"].iloc[3:].isna().all()


def test_names_alone_group_hospitals_without_chain_numbers() -> None:
    out = assign([("Ozark Partners", None), ("OZARK PARTNERS", None), ("Lone Hospital", None)])
    assert out["system_member"].tolist() == [True, True, False]


def test_contractor_names_are_ignored() -> None:
    out = assign([("PALMETTO GBA", None), ("Palmetto GBA", None), ("NOVITAS SOLUTIONS INC", "HB0400"),
                  ("ACME HEALTH", "HB0400")])
    # Two hospitals typing their Medicare contractor's name do not make a system ...
    assert out["system_member"].tolist()[:2] == [False, False]
    # ... and a contractor name never becomes a system's display name.
    assert out["system_name"].iloc[2:].tolist() == ["ACME HEALTH", "ACME HEALTH"]


def test_review_table_lists_systems_spanning_chain_numbers() -> None:
    out = assign([("MERCY EAST", "HB1812"), ("MERCY SPRINGFIELD", "HB1815"), ("ACME", "HB0001"), ("ACME", "HB0001")])
    review = systems.review_table(out)
    assert review["system_name"].tolist() == ["Mercy"]
    assert review.loc[0, "chain_numbers"] == "HB1812, HB1815"


def shared(names: list[str | None], shared_flags: list[bool], groups: list[int | None]) -> pd.DataFrame:
    """Hospitals after assign_systems, with who shares a balance sheet; the second one has the most revenue."""
    df = pd.DataFrame({
        "ccn": [str(i) for i in range(len(names))], "hospital_name": [f"HOSPITAL {i}" for i in range(len(names))],
        "state": "GA", "system_name": pd.Series(names, dtype=object), "balance_sheet_group": groups,
        "shared_balance_sheet": shared_flags, "excluded_sharers": None, "net_patient_revenue": [None, 90.0, 20.0, 500.0][:len(names)]})
    return systems.add_shared_balance_sheets(df.assign(system_member=df["system_name"].notna()))


def test_hospitals_sharing_a_balance_sheet_become_one_system_named_after_the_largest() -> None:
    out = shared([None] * 4, [True, True, True, False], [0, 0, 0, None])
    assert out["system_name"].tolist()[:3] == ["HOSPITAL 1 group"] * 3 and pd.isna(out["system_name"].iloc[3])
    assert out["system_member"].tolist() == [True, True, True, False] == out["system_from_balance_sheet"].tolist()


def test_shared_balance_sheet_keeps_a_known_system_and_extends_it() -> None:
    out = shared(["Acme", None, "Bond", "Bond"], [True] * 4, [0, 0, 2, 2])
    assert out["system_name"].tolist() == ["Acme", "Acme", "Bond", "Bond"]
    assert out["system_from_balance_sheet"].tolist() == [False, True, False, False]


def test_shared_balance_sheet_table_lists_each_group_once() -> None:
    table = systems.shared_balance_sheet_table(shared([None, None, "Bond", "Bond"], [True] * 4, [0, 0, 2, 2]))
    assert table["hospitals"].tolist() == [2, 2]
    assert table["names"].iloc[0] == "HOSPITAL 2 (GA); HOSPITAL 3 (GA)"  # no pipes: they would break the Markdown table
    assert table["system_known_only_from_this"].tolist() == ["no", "yes"]
