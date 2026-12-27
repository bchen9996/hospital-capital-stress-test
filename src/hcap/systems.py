"""Which hospitals belong to a multi-hospital health system.

Source: Worksheet S-2 of each hospital's cost report, which gives the home office's
CMS chain number and its name. The chain number groups spelling variants of the same
home office ("HCA", "HCA INC", "HCA HEALTHCARE" all file under 44H070). Large systems
use regional home offices, each with its own number, so aliases in config.yaml merge
those into one system. The name is free text and only used where there is no number.

A hospital is a SYSTEM MEMBER when an alias names its system, or when at least
`min_hospitals` in-scope hospitals nationwide share its chain number, or share its
cleaned home office name. A home office used by one hospital only (for example its own
holding company) does not make it a member.

Hospitals that file the same balance sheet are one organization, so they are members too,
even when none of them names a home office (see add_shared_balance_sheets).

Counts are meant to be taken over every in-scope hospital in the country, before any
state filter, so a system with one hospital in the chosen states is still recognised.
"""

import re

import pandas as pd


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
    return groups.where(aliased, groups.map(common).fillna(fallback))


def assign_systems(
    df: pd.DataFrame,
    chain_aliases: dict[str, str],
    name_aliases: dict[str, str],
    ignore_names: list[str],
    min_hospitals: int,
) -> pd.DataFrame:
    """Add `system_name` (blank unless a member) and `system_member` (bool) to each hospital.

    `df` needs `home_office_name` and `home_office_chain`. Pass every in-scope hospital
    nationwide so the counts are complete; filter to states afterwards. A name containing
    an `ignore_names` keyword is treated as blank (some hospitals typed their Medicare
    contractor's name instead of a home office).
    """
    out = df.copy()
    chain_aliases = {clean_chain(str(k)): v for k, v in (chain_aliases or {}).items()}
    raw_names = out["home_office_name"].where(
        ~out["home_office_name"].map(lambda n: is_ignored(n, ignore_names or [])))
    names = raw_names.map(clean_name)
    chains = out["home_office_chain"].map(clean_chain)
    keys = [group_key(n, c, chain_aliases, name_aliases or {}) for n, c in zip(raw_names, chains)]
    groups = pd.Series([k for k, _ in keys], index=out.index, dtype=object)
    aliased = pd.Series([a for _, a in keys], index=out.index, dtype=bool)
    shared_chain = chains.map(chains.value_counts()).fillna(0) >= min_hospitals
    shared_name = names.map(names.value_counts()).fillna(0) >= min_hospitals
    out["system_member"] = groups.notna() & (aliased | shared_chain | shared_name)
    out["system_name"] = display_names(groups, names, aliased).where(out["system_member"])
    return out


def largest_hospital_group(group: pd.DataFrame) -> str:
    """Name for hospitals sharing a balance sheet: the system one of them already has, else the largest one's name."""
    named = group["system_name"].dropna()
    if len(named):
        return str(named.mode().iloc[0])
    largest = group.sort_values(["net_patient_revenue", "ccn"], ascending=[False, True]).iloc[0]
    return f"{largest['hospital_name']} group"


def add_shared_balance_sheets(df: pd.DataFrame) -> pd.DataFrame:
    """Make hospitals that share a balance sheet members of one system, where they are not members already.

    `df` has been through assign_systems and prepare.drop_shared_balance_sheet. Adds
    `system_from_balance_sheet`: True only where this rule, not a home office, made the hospital a member.
    A hospital that shares only with excluded facility types is not made a member: that is not a second hospital
    of the kind this tool covers.
    """
    out = df.copy()
    out["system_from_balance_sheet"] = False
    for _, group in df[df["shared_balance_sheet"]].groupby("balance_sheet_group"):
        new = group.index[~group["system_member"]]
        if len(group) < 2 or new.empty:
            continue
        out.loc[new, "system_name"] = largest_hospital_group(group)
        out.loc[new, ["system_member", "system_from_balance_sheet"]] = True
    return out


def shared_balance_sheet_table(df: pd.DataFrame) -> pd.DataFrame:
    """One row per shared balance sheet: the system, its hospitals, any excluded hospital that filed the same
    one, and whether this rule made them members."""
    shared = df[df["shared_balance_sheet"]].sort_values(["system_name", "balance_sheet_group", "hospital_name"])
    label = shared["hospital_name"] + " (" + shared["state"] + ")"
    shared = shared.assign(label=label, system_name=shared["system_name"].fillna("(independent)"),
                           excluded=shared["excluded_sharers"].fillna(""))
    table = shared.groupby(["system_name", "balance_sheet_group"]).agg(
        hospitals=("ccn", "size"), names=("label", "; ".join), also_filed_by_excluded_hospital=("excluded", "first"),
        system_known_only_from_this=("system_from_balance_sheet", lambda x: "yes" if x.any() else "no"))
    return table.reset_index().drop(columns="balance_sheet_group")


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
