"""Which hospitals belong to a multi-hospital health system.

Source: the home office named on Worksheet S-2 of each hospital's cost report. The
name is filed as free text, so spellings vary ("BJC HEALTHCARE", "BJC HEALTH SYSTEM").
Names are grouped with the keyword aliases in config.yaml; a name no alias covers is
grouped with identical names after cleaning.

A hospital is a SYSTEM MEMBER when its home office is a system named in the aliases,
or when two or more in-state hospitals name the same home office. A home office named
by only one hospital and covered by no alias (for example a hospital's own holding
company) does not make it a system member.
"""

import re

import pandas as pd


def clean_name(name: str | None) -> str | None:
    """Upper case, punctuation removed, spaces collapsed. None for a blank name."""
    if name is None or pd.isna(name) or not str(name).strip():
        return None
    return re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9 ]", " ", str(name).upper())).strip()


def system_key(name: str | None, aliases: dict[str, str]) -> tuple[str | None, bool]:
    """(system name, matched an alias). Keywords match whole words, first alias wins."""
    cleaned = clean_name(name)
    if cleaned is None:
        return None, False
    for keyword, system in aliases.items():
        if re.search(rf"\b{re.escape(clean_name(keyword))}\b", cleaned):
            return system, True
    return cleaned, False


def assign_systems(df: pd.DataFrame, aliases: dict[str, str], min_hospitals: int) -> pd.DataFrame:
    """Add `system_name` (blank unless a member) and `system_member` (bool) to each hospital."""
    out = df.copy()
    keys = out["home_office_name"].map(lambda n: system_key(n, aliases))
    name, aliased = keys.str[0], keys.str[1].astype(bool)
    counts = name.map(name.value_counts())
    out["system_member"] = name.notna() & (aliased | (counts >= min_hospitals))
    out["system_name"] = name.where(out["system_member"])
    return out
