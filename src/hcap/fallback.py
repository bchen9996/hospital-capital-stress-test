"""Hospitals whose newest cost report cannot be used, and the older report used in its place.

Three groups, with their switches in config.yaml (`older_report`):

1. The newest report has no usable figure for something the stress test needs, so the hospital has no headroom.
   Its figures are taken from the report before it, whole: the two reports are never mixed. Two safeguards keep an
   older, better year from hiding newer bad news.
2. The newest report is too short to use, or the newest files have none although the hospital is still operating.
   Its figures come from the last report that is long enough.
3. The next report was due, but is not in CMS's file. The figures stay, with a note.
"""

from collections.abc import Collection, Mapping
from typing import Any

import pandas as pd

from hcap import certification, prepare, stress

USED = "used"  # figures come from the older report, because the newest one cannot be stress-tested
ADDED = "added"  # figures come from the older report, because no newer one is long enough
HELD_BACK = "held back"  # an older report would work, but a safeguard stopped it
OVERDUE = "overdue"  # figures come from the newest report, but the next one was due and is missing
COLUMNS = ["report_year", "older_report", "older_report_note"]
FLAG = "figures are from an older report"
ACTIVE = "00"  # CMS's status code for a Medicare number still in use
# Who the hospital is comes from its latest report even when the figures do not.
IDENTITY = ["hospital_name", "state", "city", "county", "ccn_facility_type", "hospital_type", "ownership", "control_type",
            "star_rating", "rural_urban", "home_office_name", "home_office_chain",
            "system_name", "system_member", "system_source", "linking_owner"]
# The part of it that a cost report gives, even one too short for anything else.
HOME_OFFICE = ["home_office_name", "home_office_chain"]
IN_REPORT = ["hospital_name", "state", "city", "county", "control_type", "rural_urban", *HOME_OFFICE]


def missing_hospitals(older: pd.DataFrame, present: set[str], filed: set[str], status: pd.DataFrame,
                      replaced: dict[str, str], latest_year: int) -> pd.DataFrame:
    """The older reports of operating hospitals that the newest files leave out.

    `older` is one earlier year's cleaned reports, `present` the hospitals already found in a newer file, `filed` every
    number with a report of any length in the newest files. A hospital counts as operating if CMS lists its number as
    active and it either filed something there, or had nothing due: the `latest_year` file holds years that begin by
    September 30, so an older report running to that day leaves no gap.
    """
    active = set(status.loc[status["status_code"] == ACTIVE, "ccn"]) - set(replaced)
    nothing_due = older["fy_end"] >= pd.Timestamp(latest_year, 9, 30)
    ccn = older["ccn"]
    return older[~ccn.isin(present) & ccn.isin(active) & (ccn.isin(filed) | nothing_due)]


def with_newest_identity(hospitals: pd.DataFrame, newer: pd.DataFrame, sold: Collection[str] = ()) -> pd.DataFrame:
    """`hospitals` with IN_REPORT taken from a newer report where there is one: after a sale, it names the new owner.

    `newer` holds the reports too short to use for anything else, one per hospital. A line it leaves blank changes
    nothing, except that a hospital in `sold` does not keep its previous owner's home office.
    """
    out, facts = hospitals.copy(), newer.set_index("ccn")[IN_REPORT]
    hit = out["ccn"].isin(facts.index)
    was, now = out.loc[hit, IN_REPORT], facts.loc[out.loc[hit, "ccn"]].set_axis(out.index[hit])
    was[HOME_OFFICE] = was[HOME_OFFICE].mask(out.loc[hit, "ccn"].isin(list(sold)) | now["home_office_name"].notna())
    out.loc[hit, IN_REPORT] = now.where(now.notna(), was).to_numpy()
    return out


def why_older(short: pd.Series | None, latest_year: int) -> str:
    """Why no newer report is used for a hospital, as a sentence or two.

    `short` is the metrics of its newer report, which was too short to use. None: it had nothing due (missing_hospitals).
    """
    if short is None:
        return f"It had no report due in CMS's {latest_year} file, the latest one this tool uses."
    margin = short["operating_margin"]
    shows = "" if pd.isna(margin) else f" It shows an operating margin of {margin:.1%}, but over so few days that proves little."
    return f"Its newer report covers only {int(short['period_days'])} days, too short to use.{shows}"


def next_report_due(fy_end: pd.Timestamp) -> pd.Timestamp:
    """When the report for the year after `fy_end` is due: by the end of the fifth month after that year, or 150 days
    after it if it does not end with a month (42 CFR 413.24(f)(2)(i))."""
    if fy_end.is_month_end:
        return fy_end + pd.offsets.MonthEnd(12 + 5)
    return fy_end + pd.DateOffset(years=1, days=150)


def overdue_note(fy_end: pd.Timestamp, file_ends: pd.Timestamp) -> str:
    """The note on a hospital whose next report was due, but is not in CMS's file, which runs to `file_ends`."""
    return (f"This hospital's next report was due by {certification.date_text(next_report_due(fy_end))}, but it is not in "
            f"CMS's file, which runs to {certification.date_text(file_ends)}. These figures are from the report before it.")


def period_ending(row: Mapping[str, Any]) -> str:
    """What a report covers: "the year ending June 30, 2024", or "the 184 days ending ..." if it is not a full year."""
    day, full = row["fy_end"], row.get("is_full_year")
    length = "year" if full is None or pd.isna(full) or full else f"{int(row['period_days'])} days"
    return f"the {length} ending {certification.date_text(day)}"


def added_note(report: pd.Series, why: str, sold: str | None = None) -> str:
    """The note on a hospital with no newer report long enough to use. `sold` says who sold it to whom since, and when."""
    owner = f" {sold}, so these are the previous owner's figures." if sold else ""
    return f"These figures are from the report for {period_ending(report)}. {why}{owner}"


def used_note(latest: pd.Series, older: pd.Series, old_number: str | None = None) -> str:
    """The note on a hospital whose latest report was set aside.

    Both rows come from stress.run. `old_number` is the Medicare number the older report was filed under, if another.
    """
    missing = stress.missing_inputs_text(latest)
    margin = latest["operating_margin"]
    newer = ("That newer report has no usable operating margin either, so whether results have since worsened is unknown."
             if pd.isna(margin) else f"That newer report shows an operating margin of {margin:.1%}.")
    filed = f", filed under an earlier Medicare number, {old_number}" if old_number else ""
    return (f"These figures are from the report for {period_ending(older)}{filed}. The report for "
            f"{period_ending(latest)} has no usable figure for {missing}, so it could not be stress-tested. {newer}")


def held_back_note(older: pd.Series, newest_margin: float, old_number: str | None) -> str:
    """The note on a hospital that stays unassessed because a safeguard stopped the older report."""
    start = f"The report for {period_ending(older)} could be stress-tested, but is not used: "
    if old_number:
        return start + (f"it was filed under an earlier Medicare number, {old_number}, so it may describe a different "
                        "kind of hospital.")
    return start + f"the operating margin has since fallen to {newest_margin:.1%}, so it would look too strong."


def candidates(latest: pd.DataFrame, older: pd.DataFrame, skip: set[str], lowest_since: pd.Series) -> pd.DataFrame:
    """Hospitals with no headroom in the latest report but with headroom in the older one (index: ccn).

    Both frames come from stress.run. `skip` leaves out hospitals already settled, or that get no match anyway.
    `lowest_since` is each hospital's lowest operating margin in the years after the older report (index: ccn).
    """
    new = latest.set_index("ccn")
    old = older.set_index("ccn")
    unusable = new.index[new["headroom_stressed"].isna() & ~new.index.isin(list(skip))]
    usable = old.index[old["headroom_stressed"].notna()]
    both = unusable[unusable.isin(usable)]
    filed = old["filed_ccn"] if "filed_ccn" in old else old.index.to_series()
    return pd.DataFrame({
        "newest_margin": lowest_since.reindex(both), "older_margin": old.loc[both, "operating_margin"],
        "filed_ccn": filed.loc[both],
    })


def safeguards(found: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Add `old_number` and `worse_since`: which safeguard, if any, stops each candidate.

    ASSUMPTION: a newest margin that is negative and below the older one is bad news the older report would hide. An
    unknown margin on either side stops nothing.
    """
    worse = (found["newest_margin"] < 0) & (found["newest_margin"] < found["older_margin"])
    return found.assign(old_number=(found["filed_ccn"] != found.index) & cfg["not_from_an_old_number"],
                        worse_since=worse & cfg["not_when_newest_margin_is_worse"])


def rows_from(reports: pd.DataFrame, who: pd.DataFrame, chosen: list[str]) -> pd.DataFrame:
    """The row in `reports` for each `chosen` hospital, with IDENTITY taken from `who` instead."""
    figures = reports.set_index("ccn").loc[chosen].drop(columns=IDENTITY)
    return figures.join(who.set_index("ccn")[IDENTITY]).reset_index()[list(reports.columns)]


def swap(latest: pd.DataFrame, older: pd.DataFrame, chosen: list[str]) -> pd.DataFrame:
    """`latest` with every figure of the `chosen` hospitals replaced by the older report's, in the same order."""
    if not chosen:
        return latest
    rows = [latest[~latest["ccn"].isin(chosen)], rows_from(older, latest, chosen)]
    return pd.concat(rows, ignore_index=True).set_index("ccn").loc[latest["ccn"]].reset_index()[list(latest.columns)]


def mark(df: pd.DataFrame, notes: dict[str, str], kind: str) -> pd.DataFrame:
    """Record `kind` and a note for the hospitals in `notes`, and a flag if their figures are from an older report."""
    hit = df["ccn"].isin(list(notes))
    out = df.assign(older_report=df["older_report"].mask(hit, kind),
                    older_report_note=df["older_report_note"].mask(hit, df["ccn"].map(notes)))
    if kind in (USED, ADDED):
        out["flags"] = prepare.add_flag(out["flags"], hit, FLAG)
    return out


def unmarked(df: pd.DataFrame, year: int) -> pd.DataFrame:
    """The metrics of one file year with COLUMNS added, and no hospital marked yet."""
    blank = pd.Series(None, index=df.index, dtype=object)
    return df.assign(report_year=year, older_report=blank, older_report_note=blank)


def table(df: pd.DataFrame, kind: str) -> pd.DataFrame:
    """The hospitals of one kind, for the Phase 2 report."""
    rows = df[df["older_report"] == kind].sort_values(["state", "hospital_name"])
    return pd.DataFrame({"ccn": rows["ccn"], "hospital_name": rows["hospital_name"], "state": rows["state"],
                         "system": rows["system_name"].fillna(""), "note": rows["older_report_note"]})
