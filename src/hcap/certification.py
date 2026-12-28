"""Hospitals that closed, merged, left Medicare or changed Medicare number.

Source: CMS "Provider of Services File - Quality Improvement and Evaluation System", which gives each
Medicare number (CCN) a status code, the date it ended and often the number that replaced it.

The code says why a number ended. A closure or merger ends the hospital as a separate borrower. A status
change usually means the same hospital carries on under a new number, for example after becoming a critical
access or Rural Emergency Hospital, so its earlier reports are filed under the old one.
"""

import pandas as pd

from hcap import columns, ingest

CLOSED = "closed"
CHANGED = "changed"
STATUS_COLUMNS = ["medicare_status", "medicare_ended_on", "medicare_new_ccn", "medicare_note"]
# Why a number ended, by CMS's code (its layout document's own meanings, reworded to fit a sentence).
WHY_ENDED = {
    "01": "because of a merger or closure",
    "02": "because the hospital left Medicare, dissatisfied with its payments",
    "03": "because the hospital left Medicare rather than risk being removed",
    "04": "because the hospital left Medicare",
    "05": "because the hospital did not meet health and safety requirements",
    "06": "because the hospital did not meet the terms of its Medicare agreement",
}
MERGED_OR_CLOSED = "01"
# CMS's hospital type codes, for the types that say something new about a hospital.
NEW_TYPE = {
    "02": "a long-term care hospital", "04": "a psychiatric hospital", "05": "a rehabilitation hospital",
    "11": "a critical access hospital", "28": "a Rural Emergency Hospital, which has no inpatient beds",
}


def read_status(raw: pd.DataFrame) -> pd.DataFrame:
    """One row per hospital number: ccn, cms_name, hospital_type_code, status_code, ended_on and new_ccn.

    Other kinds of provider are dropped. `new_ccn` is missing where CMS gives none, or gives
    something that is not a hospital number.
    """
    ingest.check_columns(raw, list(columns.PROVIDER_OF_SERVICES.values()), "Provider of Services file")
    out = raw[list(columns.PROVIDER_OF_SERVICES.values())]
    out = out.rename(columns={v: k for k, v in columns.PROVIDER_OF_SERVICES.items()})
    out = out[(out["category"] == columns.HOSPITAL_CATEGORY) & out["ccn"].str.fullmatch(r"\d{6}", na=False)]
    out = out.assign(ended_on=pd.to_datetime(out["ended_on"], format="%Y%m%d", errors="coerce"),
                     new_ccn=out["new_ccn"].where(out["new_ccn"].str.fullmatch(r"\d{6}", na=False)))
    return out.drop(columns="category").drop_duplicates("ccn").reset_index(drop=True)


def replacements(status: pd.DataFrame, changed_codes: list[str], by_hand: dict[str, str]) -> dict[str, str]:
    """Old number -> the number that replaced it, for the same hospital.

    A number that ended in a merger also names another one, but that is a different hospital, so only
    `changed_codes` count. `by_hand` adds pairs CMS does not link.
    """
    changed = status[status["status_code"].isin(changed_codes) & status["new_ccn"].notna()]
    return {**dict(zip(changed["ccn"], changed["new_ccn"])), **by_hand}


def number_in_use(ccn: str, replaced: dict[str, str], in_use: set[str]) -> str:
    """The first number in `in_use` that this one leads to, following several changes in a row.
    The number itself if it is in use, or if it leads nowhere."""
    current, seen = ccn, set()
    while current not in in_use:
        seen.add(current)
        current = replaced.get(current)
        if current is None or current in seen:
            return ccn
    return current


def counted_twice(ccns: pd.Series, replaced: dict[str, str]) -> dict[str, str]:
    """Old number -> newer number, for hospitals with a report under both."""
    present = set(ccns)
    pairs = {ccn: number_in_use(ccn, replaced, present - {ccn}) for ccn in sorted(present & set(replaced))}
    return {old: new for old, new in pairs.items() if new != old}


def connect_years(reports: pd.DataFrame, replaced: dict[str, str], in_use: set[str]) -> pd.DataFrame:
    """An earlier year's reports, with each hospital's old number swapped for the one in use now.

    `reports` has one row per number. `filed_ccn` keeps the number each report was filed under. If two reports
    would end up under one number, the one filed under it is kept there, or else the one that ends last;
    the other keeps its old number, which no hospital in the latest year has.
    """
    filed = reports["ccn"]
    target = filed.map(lambda ccn: number_in_use(ccn, replaced, in_use))
    order = pd.DataFrame({"target": target, "own": target == filed, "fy_end": reports["fy_end"]})
    order = order.sort_values(["own", "fy_end"], ascending=False)
    second = order["target"].duplicated().reindex(reports.index)
    return reports.assign(ccn=target.where(~second, filed), filed_ccn=filed)


def date_text(day: pd.Timestamp) -> str:
    """A date as "January 7, 2026"."""
    return f"{day:%B} {day.day}, {day.year}"


def closed_note(row: pd.Series) -> str:
    """Why a closed, merged or withdrawn hospital gets no match."""
    when = f" on {date_text(row['ended_on'])}" if pd.notna(row["ended_on"]) else ""
    why = WHY_ENDED.get(row["status_code"])
    note = f"CMS ended this Medicare number{when}{', ' + why if why else ''}."
    if pd.notna(row["new_ccn"]):
        name = f"{row['new_name']} ({row['new_ccn']})" if pd.notna(row["new_name"]) else row["new_ccn"]
        note += f" CMS's file now lists {name} in its place."
    if row["status_code"] == MERGED_OR_CLOSED:
        return note + (" The hospital these figures describe no longer bills Medicare on its own, so it gets no match. "
                       "If it merged or was sold, its building may still treat patients under another number.")
    return note + (" It may still be open, but its past figures do not show what it could carry without Medicare "
                   "payments, so it gets no match.")


def changed_note(row: pd.Series) -> str:
    """What changed for a hospital that carries on, and why its figures may be out of date."""
    day = date_text(row["ended_on"])
    if pd.isna(row["new_ccn"]):
        return (f"CMS ended this Medicare number on {day} because the hospital's status changed, and names no new "
                "number. The figures here may be from before the change.")
    now = f" It is now {NEW_TYPE[row['new_type_code']]}." if row["new_type_code"] in NEW_TYPE else ""
    return (f"This hospital's Medicare number changed to {row['new_ccn']} on {day}.{now} "
            "The figures here may be from before the change.")


def add_status(hospitals: pd.DataFrame, status: pd.DataFrame, closed_codes: list[str],
               changed_codes: list[str], by_hand: dict[str, str]) -> pd.DataFrame:
    """Add STATUS_COLUMNS: whether each hospital's number has ended, when, what replaced it, and a sentence saying so.

    All four are blank for a number still in use, or not in CMS's file. A changed number counts only if
    the report began before the date it ended: CMS carries the old number's end date over to some new
    numbers, and a hospital filing after that date is clearly using it. `by_hand` (old number -> new number) wins
    over CMS's own link. `hospitals` needs ccn and fy_begin.
    """
    facts = status.set_index("ccn")
    rows = facts.reindex(hospitals["ccn"]).set_index(hospitals.index)
    rows["new_ccn"] = [by_hand.get(ccn, listed) for ccn, listed in zip(hospitals["ccn"], rows["new_ccn"])]
    rows = rows.assign(new_name=rows["new_ccn"].map(facts["cms_name"]),
                       new_type_code=rows["new_ccn"].map(facts["hospital_type_code"]))
    closed = rows["status_code"].isin(closed_codes)
    changed = rows["status_code"].isin(changed_codes) & (hospitals["fy_begin"] < rows["ended_on"])
    notes = pd.Series(None, index=hospitals.index, dtype=object)
    kind = notes.mask(closed, CLOSED).mask(changed, CHANGED)
    for index in hospitals.index[closed | changed]:
        notes[index] = closed_note(rows.loc[index]) if closed[index] else changed_note(rows.loc[index])
    ended = closed | changed
    return hospitals.assign(medicare_status=kind, medicare_ended_on=rows["ended_on"].where(ended),
                            medicare_new_ccn=rows["new_ccn"].where(ended), medicare_note=notes)


def status_table(hospitals: pd.DataFrame, kind: str) -> pd.DataFrame:
    """The hospitals with one status (CLOSED or CHANGED), oldest first, for the Phase 2 report."""
    rows = hospitals[hospitals["medicare_status"] == kind].sort_values(["medicare_ended_on", "ccn"])
    return pd.DataFrame({"ccn": rows["ccn"], "hospital_name": rows["hospital_name"], "state": rows["state"],
                         "number ended": rows["medicare_ended_on"].dt.strftime("%Y-%m-%d"),
                         "now listed as": rows["medicare_new_ccn"].fillna("")})
