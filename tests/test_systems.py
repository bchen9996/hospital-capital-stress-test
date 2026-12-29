"""Health-system membership from the home office on Worksheet S-2 (chain number and name)."""

import pandas as pd
import pytest

from hcap import owners as own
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


def test_a_home_office_typed_like_an_aliased_system_belongs_to_it() -> None:
    rows = [("ST JOSEPH HEALTH", "HB0533"), ("ST JOSEPH HEALTH", "HB0533"), ("Providence Health", None)]
    out = systems.assign_systems(offices(rows), {"HB0533": "PROVIDENCE HEALTH"}, {}, [], 2)
    assert out["system_name"].tolist() == ["PROVIDENCE HEALTH"] * 3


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


def test_a_wrong_chain_number_is_not_counted_and_the_listed_system_is_shown() -> None:
    rows = [("TENET", "HB0557"), ("NOVANT", "HB0557"), ("NOVANT", "HB0999"), ("NOVANT", "HB0999"), (None, "HB0557")]
    out = systems.assign_systems(offices(rows), {}, {}, [], 2, wrong_chain_numbers={"000001": "NOVANT"})
    assert out["system_name"].iloc[:4].tolist() == ["TENET", "NOVANT", "NOVANT", "NOVANT"]
    assert out["system_source"].iloc[1] == systems.HOME_OFFICE
    # Nor does the wrong number make a system of the one hospital it really belongs to.
    alone = systems.assign_systems(offices(rows[:4]), {}, {}, [], 2, wrong_chain_numbers={"000001": "NOVANT"})
    assert alone["system_member"].tolist() == [False, True, True, True]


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
    member = df["system_name"].notna()
    source = pd.Series(systems.HOME_OFFICE, index=df.index, dtype=object).where(member)
    return systems.add_shared_balance_sheets(df.assign(system_member=member, system_source=source))


def test_hospitals_sharing_a_balance_sheet_become_one_system_named_after_the_largest() -> None:
    out = shared([None] * 4, [True, True, True, False], [0, 0, 0, None])
    assert out["system_name"].tolist()[:3] == ["HOSPITAL 1 group"] * 3 and pd.isna(out["system_name"].iloc[3])
    assert out["system_member"].tolist() == [True, True, True, False]
    assert out["system_source"].tolist()[:3] == [systems.BALANCE_SHEET] * 3 and pd.isna(out["system_source"].iloc[3])


def test_shared_balance_sheet_keeps_a_known_system_and_extends_it() -> None:
    out = shared(["Acme", None, "Bond", "Bond"], [True] * 4, [0, 0, 2, 2])
    assert out["system_name"].tolist() == ["Acme", "Acme", "Bond", "Bond"]
    assert out["system_source"].tolist() == [systems.HOME_OFFICE, systems.BALANCE_SHEET] + [systems.HOME_OFFICE] * 2


def test_shared_balance_sheet_table_lists_each_group_once() -> None:
    table = systems.shared_balance_sheet_table(shared([None, None, "Bond", "Bond"], [True] * 4, [0, 0, 2, 2]))
    assert table["hospitals"].tolist() == [2, 2]
    assert table["names"].iloc[0] == "HOSPITAL 2 (GA); HOSPITAL 3 (GA)"  # no pipes: they would break the Markdown table
    assert table["system_known_only_from_this"].tolist() == ["no", "yes"]


def owner_table(*rows: tuple[int, str, str, float | None]) -> pd.DataFrame:
    """Phase 1's hospital_owners from (hospital number, owner ID, owner name, percent). No percent = legal entity."""
    df = pd.DataFrame(rows, columns=["ccn", "owner_id", "owner_name", "ownership_percent"])
    return df.assign(ccn=[f"{n:06d}" for n in df["ccn"]],
                     relation=[own.LEGAL_ENTITY if pd.isna(p) else own.OWNER for p in df["ownership_percent"]])


def link(offices_filed: list[tuple[str | None, str | None]], *rows: tuple[int, str, str, float | None]) -> pd.DataFrame:
    return systems.add_owner_links(assign(offices_filed), owner_table(*rows), 50, 2, NAME_ALIASES)


def test_a_shared_majority_owner_or_legal_entity_makes_a_system() -> None:
    out = link([(None, None)] * 5, (0, "p", "PARENT INC", 100), (1, "p", "PARENT INC", 51),
               (2, "e", "TWO CAMPUS INC", None), (3, "e", "TWO CAMPUS INC", None), (4, "z", "ALONE INC", None))
    assert out["system_name"].tolist()[:4] == ["PARENT INC"] * 2 + ["TWO CAMPUS INC"] * 2
    assert out["system_source"].tolist()[:4] == [systems.OWNERSHIP] * 4
    assert not out["system_member"].iloc[4] and pd.isna(out["linking_owner"].iloc[4])


def test_an_owner_can_be_another_hospitals_legal_entity() -> None:
    out = link([(None, None)] * 2, (0, "p", "BIG HOSPITAL INC", None), (1, "q", "SMALL INC", None),
               (1, "p", "BIG HOSPITAL INC", 100))
    assert out["system_name"].tolist() == ["BIG HOSPITAL INC"] * 2


def test_half_or_unknown_ownership_does_not_link() -> None:
    owners = owner_table((0, "p", "PARENT INC", 100), (1, "p", "PARENT INC", 50))
    owners.loc[2] = ["000002", "p", "PARENT INC", float("nan"), own.OWNER]
    out = systems.add_owner_links(assign([(None, None)] * 3), owners, 50, 2, {})
    assert not out["system_member"].any()


def test_an_owner_whose_other_hospital_is_out_of_scope_does_not_link() -> None:
    out = link([(None, None)], (0, "p", "PARENT INC", 100), (77, "p", "PARENT INC", 100))
    assert not out["system_member"].any()


def test_owner_links_leave_existing_members_alone_and_use_the_name_most_of_them_have() -> None:
    acme = [("ACME", "HB0001"), ("ACME", "HB0001")]
    out = link([*acme, (None, None)], *[(i, "p", "ACME HOLDINGS LLC", 100) for i in range(3)])
    assert out["system_name"].tolist() == ["ACME"] * 3
    assert out["system_source"].tolist() == [systems.HOME_OFFICE] * 2 + [systems.OWNERSHIP]
    assert out["linking_owner"].isna().tolist() == [True, True, False]
    # a university that owns half of ACME's hospitals is not ACME
    out = link([*acme, (None, None)], (0, "p", "STATE UNIVERSITY", 51), (2, "p", "STATE UNIVERSITY", 51))
    assert out["system_name"].tolist() == ["ACME", "ACME", "STATE UNIVERSITY"]
    # an alias covers owner names too, and wins
    out = link([*acme, (None, None)], *[(i, "p", "HCA HOLDINGS", 100) for i in range(3)])
    assert out["system_name"].tolist() == ["ACME", "ACME", "HCA Healthcare"]


@pytest.mark.parametrize("name", [None, "", "---"])
def test_an_owner_without_a_usable_name_still_links(name: str | None) -> None:
    out = link([(None, None)] * 2, (0, "p", name, 100), (1, "p", name, 100))
    assert out["system_name"].tolist() == ["Unnamed owner"] * 2


def test_two_owners_with_as_many_hospitals_are_ranked_by_name() -> None:
    out = link([(None, None)] * 2, *[(i, o, n, 100) for i in range(2) for o, n in (("1", "ZETA"), ("2", "ALPHA"))])
    assert out["system_name"].tolist() == ["ALPHA"] * 2


def test_a_hospital_is_named_after_the_owner_with_the_most_hospitals() -> None:
    out = link([(None, None)] * 3, *[(i, "top", "TOP INC", 100) for i in range(3)],
               *[(i, "mid", "A MIDDLE INC", 100) for i in range(2)])
    assert out["system_name"].tolist() == ["TOP INC"] * 3


def test_a_hospital_that_is_not_a_member_does_not_count_toward_its_home_office() -> None:
    def members(rows: list[tuple[str | None, str | None]], rejected: list[str]) -> list[bool]:
        out = systems.assign_systems(offices(rows), CHAIN_ALIASES, NAME_ALIASES, IGNORE, 2, rejected)
        assert out["home_office_name"].tolist() == [name for name, _ in rows]  # what it filed is kept
        return out["system_member"].tolist()

    acme = ("ACME", "HB0001")
    assert members([acme] * 2, []) == [True, True]
    assert members([acme] * 2, ["000000"]) == [False, False]  # one hospital left is not a system
    assert members([acme] * 3, ["000000"]) == [False, True, True]
    assert members([("ACME", None)] * 2, ["000001"]) == [False, False]
    # an alias names the system of the one that is left
    assert members([("BJC", None)] * 2, ["000001"]) == [True, False]


def test_confirmed_members_join_only_where_nothing_else_placed_them() -> None:
    df = assign([("BJC", None), (None, None), (None, None)])
    out = systems.add_confirmed_members(df, {"000000": "Wrong", "000001": "Right Health", "999999": "Not Here"})
    assert out["system_name"].tolist()[:2] == ["BJC HealthCare", "Right Health"]
    assert out["system_source"].tolist()[:2] == [systems.HOME_OFFICE, systems.CONFIRMED]
    assert out["system_member"].tolist() == [True, True, False]
    assert systems.add_confirmed_members(df, {})["system_member"].tolist() == [True, False, False]


def test_added_members_table_lists_only_members_found_without_a_home_office() -> None:
    out = link([("BJC", None), (None, None), (None, None)], (1, "p", "PARENT INC", 90), (2, "p", "PARENT INC", 90))
    table = systems.added_members_table(out.assign(hospital_name=["A", "B", "C"], state="GA"))
    assert table[["system_name", "hospitals", "names"]].values.tolist() == [["PARENT INC", 2, "B (GA); C (GA)"]]
