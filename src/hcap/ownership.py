"""Whether each hospital's owner is for-profit. Tax-exempt bonds and USDA Community Facilities loans are not open to those.

CMS has three records of who owns a hospital, and each one is wrong for some hospitals:

  its cost report         the hospital's own answer, "type of control" (Worksheet S-2, line 21)
  CMS's hospital list     "Hospital Ownership" in Hospital General Information
  CMS's enrollment file   "PROPRIETARY NONPROFIT" in Hospital Enrollments

A hospital counts as for-profit when at least `min_records` of them say so, or every record it has, if it has fewer.
The list checked by hand in config.yaml (`ownership.checked`) comes before the records.
"""

from collections.abc import Iterable

import pandas as pd

# Each record's name in a sentence, and the values in it that mean for-profit. On the cost report 1-2 are nonprofit,
# 3-6 for-profit (individual, corporation, partnership, other) and 7-13 government.
FOR_PROFIT: dict[str, list[str]] = {
    "its cost report": ["3", "4", "5", "6"],
    "CMS's hospital list": ["Proprietary", "Physician"],
    "CMS's enrollment file": ["P"],
}


def read_records(hospitals: pd.DataFrame, enrolled: pd.DataFrame) -> pd.DataFrame:
    """What each record says about each hospital: True (for-profit), False (nonprofit or public) or missing.

    `enrolled` is Phase 1's enrolled_as table (see owners.enrolled_as). One column per record, same index as `hospitals`.
    """
    values = [hospitals["control_type"], hospitals["ownership"], hospitals["ccn"].map(enrolled.set_index("ccn")["enrolled_as"])]
    return pd.DataFrame({name: value.isin(codes).astype("boolean").where(value.notna())
                         for (name, codes), value in zip(FOR_PROFIT.items(), values, strict=True)})


def enough_say_so(records: pd.DataFrame, min_records: int) -> pd.Series:
    """True where at least `min_records` records say for-profit, or all of them where there are fewer. No record: False."""
    known = records.notna().sum(axis=1)
    return (known > 0) & (records.fillna(False).sum(axis=1) >= known.clip(upper=min_records))


def listed(names: Iterable[str]) -> str:
    """Names as a phrase: 'its cost report, CMS's hospital list and CMS's enrollment file'."""
    *most, last = names
    return f"{', '.join(most)} and {last}" if most else last


def sentence(names: list[str], says: str) -> str:
    """A sentence saying what some of the records say. Empty if there are none."""
    if not names:
        return ""
    text = listed(names)
    return f" {text[0].upper()}{text[1:]} {'say' if len(names) > 1 else 'says'} {says}."


def owner_note(records: pd.Series, for_profit: bool, checked: str | None) -> str:
    """Who the owner is taken to be, and on what evidence. Empty for a hospital that no record calls for-profit.

    `records` is one row of read_records, `checked` the source for a hospital checked by hand.
    """
    yes, no = [name for name, said in records.items() if said is True], [name for name, said in records.items() if said is False]
    kind = "for-profit" if for_profit else "nonprofit or public"
    others = sentence(no, "it is nonprofit or public") if for_profit else sentence(yes, "it is for-profit")
    if checked:
        return f"Its owner is {kind} (checked by hand: {checked}).{others}"
    if not yes:
        return ""
    if for_profit:
        return f"Its owner {'is taken to be' if no else 'is'} for-profit, going by {listed(yes)}.{others}"
    return f"Its owner is taken to be nonprofit or public, going by {listed(no)}.{others}"


def add_owner(hospitals: pd.DataFrame, enrolled: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Add `for_profit`, `ownership_note` and `owner_disputed` (the records disagree, or it was decided by hand).
    `cfg` is config's `ownership`."""
    records, checked = read_records(hospitals, enrolled), cfg["checked"] or {}
    by_hand = hospitals["ccn"].map({ccn: entry["for_profit"] for ccn, entry in checked.items()})
    for_profit = enough_say_so(records, cfg["min_records"]).where(by_hand.isna(), by_hand.eq(True))
    rows = records.astype(object).to_dict("records")
    notes = [owner_note(pd.Series(row), flag, checked.get(ccn, {}).get("source"))
             for ccn, row, flag in zip(hospitals["ccn"], rows, for_profit)]
    disputed = (records.nunique(axis=1) > 1) | by_hand.notna()
    return hospitals.assign(for_profit=for_profit, owner_disputed=disputed,
                            ownership_note=pd.Series(notes, index=hospitals.index, dtype=object).replace("", None))


def agreement_table(hospitals: pd.DataFrame, enrolled: pd.DataFrame) -> pd.DataFrame:
    """How many hospitals each combination of records covers, and how many of those count as for-profit."""
    words = read_records(hospitals, enrolled).astype(object).map(
        lambda said: "no record" if pd.isna(said) else "for-profit" if said else "not for-profit")
    counts = words.assign(for_profit=hospitals["for_profit"]).groupby(list(FOR_PROFIT))["for_profit"].agg(["size", "sum"])
    return (counts.rename(columns={"size": "hospitals", "sum": "count as for-profit"})
            .sort_values("hospitals", ascending=False).reset_index())
