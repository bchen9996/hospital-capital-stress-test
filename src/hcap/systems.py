"""Which hospitals belong to a multi-hospital health system.

First source: Worksheet S-2 of each hospital's cost report, which gives the home office's
CMS chain number and its name. The chain number groups spelling variants of the same
home office ("HCA", "HCA INC", "HCA HEALTHCARE" all file under 44H070). Large systems
use regional home offices, each with its own number, so aliases in config.yaml merge
those into one system. The name is free text and only used where there is no number.

A hospital is a SYSTEM MEMBER when an alias names its system, or when at least
`min_hospitals` in-scope hospitals nationwide share its chain number, or share its
cleaned home office name. A home office used by one hospital only (for example its own
holding company) does not make it a member.

Many system hospitals name no home office. Three more steps look for them, each touching only
hospitals the steps before it left out, and `system_source` records which one it was:
add_owner_links (the same legal entity or majority owner in Medicare's ownership records),
add_confirmed_members (a hand-checked list in config.yaml) and add_shared_balance_sheets
(hospitals that file the same balance sheet are one organization).

`not_members` in config.yaml lists hospitals whose home office or owner on record turned out not to be a
parent, such as a management company. The first two steps skip them. `wrong_chain_numbers` lists hospitals that
gave another system's chain number, with the system to use instead.

Counts are meant to be taken over every in-scope hospital in the country, before any
state filter, so a system with one hospital in the chosen states is still recognised.
"""

import re
from collections.abc import Collection, Mapping

import pandas as pd

from hcap import owners as own

HOME_OFFICE, OWNERSHIP, CONFIRMED, BALANCE_SHEET = (
    "home office", "ownership records", "checked by hand", "shared balance sheet")


def clean_name(name: str | None) -> str | None:
    """Upper case, punctuation removed, spaces collapsed. None for a blank name."""
    if name is None or pd.isna(name) or not str(name).strip():
        return None
    return re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9 ]", " ", str(name).upper())).strip()


def clean_chain(chain: str | None) -> str | None:
    """Chain number upper-cased and stripped, letter O read as zero and I as one. None for a blank.

    Chain numbers are digits after an H, HB or HF prefix, but the same home office is
    often typed both ways ("44H070" and "44HO70", "HB0470" and "HBO470").
    """
    if chain is None or pd.isna(chain) or not str(chain).strip():
        return None
    return str(chain).strip().upper().replace("O", "0").replace("I", "1")


def name_alias(name: str | None, aliases: dict[str, str]) -> str | None:
    """System named by the first keyword found as whole words in the home office name."""
    cleaned = clean_name(name)
    if cleaned is None:
        return None
    for keyword, system in aliases.items():
        if re.search(rf"\b{re.escape(clean_name(keyword))}\b", cleaned):
            return system
    return None


def is_ignored(name: str | None, ignore: list[str]) -> bool:
    """True when the name contains an ignored keyword (whole words), e.g. a Medicare contractor."""
    cleaned = clean_name(name)
    return cleaned is not None and any(
        re.search(rf"\b{re.escape(clean_name(word))}\b", cleaned) for word in ignore)


def group_key(
    name: str | None, chain: str | None, chain_aliases: dict[str, str], name_aliases: dict[str, str]
) -> tuple[str | None, bool]:
    """(group key, matched an alias). Order: chain alias, name alias, chain number, cleaned name."""
    chain = clean_chain(chain)
    if chain and chain in chain_aliases:
        return chain_aliases[chain], True
    alias = name_alias(name, name_aliases)
    if alias:
        return alias, True
    if chain:
        return f"chain {chain}", False
    return clean_name(name), False


def display_names(groups: pd.Series, names: pd.Series, aliased: pd.Series) -> pd.Series:
    """Readable system name per hospital: the alias, else the group's most common home office name."""
    counts = pd.DataFrame({"group": groups, "name": names}).dropna().value_counts().reset_index(name="n")
    counts = counts.sort_values(["group", "n", "name"], ascending=[True, False, True])
    common = counts.drop_duplicates("group").set_index("group")["name"]
    fallback = groups.str.removeprefix("chain ").radd("Home office ")
    known = groups.map(common)
    return groups.where(aliased, known.where(known.notna(), fallback))


def assign_systems(
    df: pd.DataFrame,
    chain_aliases: dict[str, str],
    name_aliases: dict[str, str],
    ignore_names: list[str],
    min_hospitals: int,
    not_members: Collection[str] = (),
    wrong_chain_numbers: Mapping[str, str] | None = None,
) -> pd.DataFrame:
    """Add `system_name` (blank unless a member), `system_member` (bool) and `system_source` to each hospital.

    `df` needs `home_office_name` and `home_office_chain`. Pass every in-scope hospital
    nationwide so the counts are complete; filter to states afterwards. A name containing
    an `ignore_names` keyword is treated as blank (some hospitals typed their Medicare
    contractor's name instead of a home office).

    The home office of a hospital in `not_members` (CCNs) is treated as blank too, before anything is counted:
    a hospital that shared it with that one alone is then not a member either, unless an alias names its system.

    A hospital in `wrong_chain_numbers` (CCN -> system) gave another system's chain number. The number is not
    counted, and the hospital is a member of the system named there.
    """
    out = df.copy()
    rejected = out["ccn"].isin(list(not_members))
    corrected = out["ccn"].map(dict(wrong_chain_numbers or {}))
    chain_aliases = {clean_chain(str(k)): v for k, v in (chain_aliases or {}).items()}
    raw_names = out["home_office_name"].where(
        ~out["home_office_name"].map(lambda n: is_ignored(n, ignore_names or [])) & ~rejected)
    names = raw_names.map(clean_name)
    chains = out["home_office_chain"].where(~rejected & corrected.isna()).map(clean_chain)
    keys = [group_key(n, c, chain_aliases, name_aliases or {}) for n, c in zip(raw_names, chains)]
    groups = pd.Series([k for k, _ in keys], index=out.index, dtype=object).where(corrected.isna(), corrected)
    aliased = pd.Series([a for _, a in keys], index=out.index, dtype=bool) | corrected.notna()
    aliased |= groups.isin(groups[aliased])  # a home office typed exactly like a system an alias names belongs to it
    shared_chain = chains.map(chains.value_counts()).fillna(0) >= min_hospitals
    shared_name = names.map(names.value_counts()).fillna(0) >= min_hospitals
    out["system_member"] = groups.notna() & (aliased | shared_chain | shared_name)
    out["system_name"] = display_names(groups, names, aliased).where(out["system_member"])
    out["system_source"] = pd.Series(HOME_OFFICE, index=out.index, dtype=object).where(out["system_member"])
    return out


def add_members(df: pd.DataFrame, names: pd.Series, source: str) -> pd.DataFrame:
    """Make hospitals members of the systems in `names` (indexed like `df`, blank for none), unless they already are."""
    out = df.copy()
    new = names.notna() & ~out["system_member"]
    out.loc[new, "system_name"] = names[new]
    out.loc[new, "system_member"] = True
    out.loc[new, "system_source"] = source
    return out


def controlling_organizations(
    df: pd.DataFrame, owners: pd.DataFrame, min_percent: float, min_hospitals: int
) -> pd.DataFrame:
    """Organizations that control several of the hospitals in `df`: one row per hospital and organization.

    `owners` is owners.hospital_owners. An organization controls a hospital when it is the hospital's legal
    entity or owns more than `min_percent` of it, directly or indirectly. Only organizations with at least
    `min_hospitals` are returned; `hospitals` counts them.
    """
    controls = (owners["relation"] == own.LEGAL_ENTITY) | (owners["ownership_percent"] > min_percent)
    links = owners[controls & owners["ccn"].isin(df["ccn"])].drop_duplicates(["ccn", "owner_id"])
    links = links.assign(hospitals=links.groupby("owner_id")["ccn"].transform("size"))
    return links[links["hospitals"] >= min_hospitals]


def owner_display_name(
    filed: str | None, known: pd.Series, system_sizes: pd.Series, name_aliases: dict[str, str]
) -> str:
    """Name to show for an organization that owns several hospitals. `filed` is its own name; `known` holds the
    system name each of its hospitals already has (blank for none); `system_sizes` counts each system's hospitals.

    An alias wins. Next is the system most common among its hospitals, if the organization owns more than half of
    that system. (The University of Chicago owns four AdventHealth hospitals, but AdventHealth is far larger, so
    it is not the university's system.) Otherwise, `filed`.
    """
    alias = name_alias(filed, name_aliases)
    counts = known.value_counts()
    if alias is None and len(counts) and counts.iloc[0] * 2 > system_sizes[counts.index[0]]:
        return counts.index[0]
    return alias or (filed if clean_name(filed) else "Unnamed owner")


def owner_system_names(links: pd.DataFrame, known: pd.Series, name_aliases: dict[str, str]) -> pd.Series:
    """owner_display_name for each organization in `links`, by owner ID. `known` is each hospital's system by ccn."""
    sizes = known.value_counts()
    names = {owner_id: owner_display_name(group["owner_name"].iloc[0], group["ccn"].map(known), sizes, name_aliases)
             for owner_id, group in links.groupby("owner_id")}
    return pd.Series(names, dtype=object)


def add_owner_links(
    df: pd.DataFrame, owners: pd.DataFrame, min_percent: float, min_hospitals: int, name_aliases: dict[str, str]
) -> pd.DataFrame:
    """Make a hospital a member when an organization that controls it also controls another hospital in `df`.

    `df` has been through assign_systems and holds every in-scope hospital nationwide. A hospital controlled by
    several such organizations is named after the one with the most hospitals. Adds `linking_owner`: that
    organization's name, for the hospitals this step made members.
    """
    links = controlling_organizations(df, owners, min_percent, min_hospitals)
    named = owner_system_names(links, df.set_index("ccn")["system_name"], name_aliases or {})
    widest = links.sort_values(["ccn", "hospitals", "owner_name", "owner_id"], ascending=[True, False, True, True])
    widest = widest.drop_duplicates("ccn").set_index("ccn")
    out = add_members(df, df["ccn"].map(widest["owner_id"].map(named)), OWNERSHIP)
    out["linking_owner"] = df["ccn"].map(widest["owner_name"]).where(out["system_source"] == OWNERSHIP)
    return out


def add_confirmed_members(df: pd.DataFrame, confirmed: dict[str, str]) -> pd.DataFrame:
    """Make the hospitals on the hand-checked list (ccn -> system) members, unless they already are."""
    return add_members(df, df["ccn"].map(confirmed or {}), CONFIRMED)


def largest_hospital_group(group: pd.DataFrame) -> str:
    """Name for hospitals sharing a balance sheet: the system one of them already has, else the largest one's name."""
    named = group["system_name"].dropna()
    if len(named):
        return str(named.mode().iloc[0])
    largest = group.sort_values(["net_patient_revenue", "ccn"], ascending=[False, True]).iloc[0]
    return f"{largest['hospital_name']} group"


def add_shared_balance_sheets(df: pd.DataFrame) -> pd.DataFrame:
    """Make hospitals that share a balance sheet members of one system, where they are not members already.

    `df` has been through assign_systems and prepare.drop_shared_balance_sheet. A hospital that shares only
    with excluded facility types is not made a member: that is not a second hospital of the kind this tool covers.
    """
    names = pd.Series(None, index=df.index, dtype=object)
    for _, group in df[df["shared_balance_sheet"]].groupby("balance_sheet_group"):
        if len(group) > 1:
            names[group.index] = largest_hospital_group(group)
    return add_members(df, names, BALANCE_SHEET)


def shared_balance_sheet_table(df: pd.DataFrame) -> pd.DataFrame:
    """One row per shared balance sheet: the system, its hospitals, any excluded hospital that filed the same
    one, and whether this rule made them members."""
    shared = df[df["shared_balance_sheet"]].sort_values(["system_name", "balance_sheet_group", "hospital_name"])
    label = shared["hospital_name"] + " (" + shared["state"] + ")"
    shared = shared.assign(label=label, system_name=shared["system_name"].fillna("(independent)"),
                           excluded=shared["excluded_sharers"].fillna(""))
    table = shared.groupby(["system_name", "balance_sheet_group"]).agg(
        hospitals=("ccn", "size"), names=("label", "; ".join), also_filed_by_excluded_hospital=("excluded", "first"),
        system_known_only_from_this=("system_source", lambda x: "yes" if (x == BALANCE_SHEET).any() else "no"))
    return table.reset_index().drop(columns="balance_sheet_group")


def added_members_table(df: pd.DataFrame) -> pd.DataFrame:
    """Hospitals their home office did not place in a system, but their owners or the hand-checked list did."""
    added = df[df["system_source"].isin([OWNERSHIP, CONFIRMED])].sort_values(["system_name", "state", "hospital_name"])
    label = added["hospital_name"] + " (" + added["state"] + ")"
    table = added.assign(label=label).groupby(["system_name", "system_source"]).agg(
        hospitals=("ccn", "size"), names=("label", "; ".join))
    return table.reset_index()


def rejected_members_table(df: pd.DataFrame, not_members: dict[str, str]) -> pd.DataFrame:
    """Hospitals on the `not_members` list (ccn -> reason): the home office each filed, why it is not counted, and
    the system the hospital is in anyway, if another step placed it."""
    listed = df[df["ccn"].isin(list(not_members or {}))].sort_values(["state", "hospital_name"])
    return pd.DataFrame({
        "hospital": listed["hospital_name"] + " (" + listed["state"] + ")",
        "home office filed": listed["home_office_name"].fillna("(none)"),
        "why it is not a parent": listed["ccn"].map(not_members or {}),
        "system now": listed["system_name"].fillna("(independent)"),
    }).reset_index(drop=True)


def review_table(df: pd.DataFrame) -> pd.DataFrame:
    """Systems whose hospitals file under more than one chain number, for a person to check.

    Expected for regional home offices merged by an alias; a surprise elsewhere can mean a
    keyword alias or a shared name is pulling unrelated hospitals together.
    """
    members = df[df["system_member"].fillna(False).astype(bool)].assign(
        chain=df["home_office_chain"].map(clean_chain).fillna("(none)"),
        name=df["home_office_name"].map(clean_name))
    table = members.groupby("system_name").agg(
        hospitals=("ccn", "size"),
        chain_numbers=("chain", lambda s: ", ".join(sorted(s.unique()))),
        chain_count=("chain", "nunique"),
        home_office_names=("name", lambda s: " | ".join(s.value_counts().index[:3])),
    )
    return table[table["chain_count"] > 1].sort_values("hospitals", ascending=False).reset_index()
