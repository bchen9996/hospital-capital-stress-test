"""Hospitals whose latest cost report cannot be used, and the older report used in its place.

Two groups, each with its own switches in config.yaml (`older_report`):

1. The latest report has no usable figure for something the stress test needs, so the hospital has no headroom.
   Its figures are taken from the year before, whole: the two reports are never mixed. Two safeguards keep an
   older, better year from hiding newer bad news.
2. The hospital has no report long enough to use in the latest file at all, although it is still operating.
   It is added from its older report.
"""

from collections.abc import Mapping
from typing import Any

import pandas as pd

from hcap import certification, prepare, stress

USED = "used"  # figures come from the older report
ADDED = "added"  # the same, for a hospital with no usable-length report in the latest file
HELD_BACK = "held back"  # an older report would work, but a safeguard stopped it
COLUMNS = ["report_year", "older_report", "older_report_note"]
FLAG = "figures are from an older report"
ACTIVE = "00"  # CMS's status code for a Medicare number still in use
# Who the hospital is comes from its latest report even when the figures do not.
IDENTITY = ["hospital_name", "state", "city", "county", "ccn_facility_type", "hospital_type", "ownership", "control_type",
            "star_rating", "rural_urban", "home_office_name", "home_office_chain",
            "system_name", "system_member", "system_source", "linking_owner"]


def missing_hospitals(older: pd.DataFrame, present: set[str], filed: set[str], status: pd.DataFrame,
                      replaced: dict[str, str], latest_year: int) -> pd.DataFrame:
    """The older reports of operating hospitals that the latest file leaves out.

    `older` is one earlier year's cleaned reports, `present` the hospitals already in the latest year, `filed` every
    number with a report of any length in the latest year (public file or raw HCRIS). A hospital counts as operating
    if CMS lists its number as active and it either filed something in the latest year, or had nothing due: the
    latest file holds years that begin by September 30, so an older report running to that day leaves no gap.
    """
    active = set(status.loc[status["status_code"] == ACTIVE, "ccn"]) - set(replaced)
    nothing_due = older["fy_end"] >= pd.Timestamp(latest_year, 9, 30)
    ccn = older["ccn"]
    return older[~ccn.isin(present) & ccn.isin(active) & (ccn.isin(filed) | nothing_due)]


def why_missing(ccn: str, fy_end: pd.Timestamp, short: pd.DataFrame, latest_year: int) -> str:
    """Why an added hospital has no report of its own in the latest year, as a sentence or two.

    `short` holds the metrics of the added hospitals' reports in the latest public file, which were too short to use.
    """
    newer = short[short["ccn"] == ccn].sort_values("period_days")
    if len(newer):
        days, margin = int(newer["period_days"].iloc[-1]), newer["operating_margin"].iloc[-1]
        shows = "" if pd.isna(margin) else f" It shows an operating margin of {margin:.1%}, but over so few days that proves little."
        return f"Its newer report covers only {days} days, too short to use.{shows}"
    if fy_end >= pd.Timestamp(latest_year, 9, 30):
        return f"It had no report due in CMS's {latest_year} file, the latest one this tool uses."
    return f"Its newer report is not in CMS's {latest_year} public file."


def period_ending(row: Mapping[str, Any]) -> str:
    """What a report covers: "the year ending June 30, 2024", or "the 184 days ending ..." if it is not a full year."""
    day, full = row["fy_end"], row.get("is_full_year")
    length = "year" if full is None or pd.isna(full) or full else f"{int(row['period_days'])} days"
    return f"the {length} ending {certification.date_text(day)}"


def added_note(report: pd.Series, why: str, sold: str | None = None) -> str:
    """The note on a hospital added from an older report. `sold` says who sold it to whom since, and when."""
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


def older_rows(older: pd.DataFrame, who: pd.DataFrame, chosen: list[str]) -> pd.DataFrame:
    """The older report's row for each `chosen` hospital, with IDENTITY taken from `who` instead."""
    figures = older.set_index("ccn").loc[chosen].drop(columns=IDENTITY)
    return figures.join(who.set_index("ccn")[IDENTITY]).reset_index()[list(older.columns)]


def swap(latest: pd.DataFrame, older: pd.DataFrame, chosen: list[str]) -> pd.DataFrame:
    """`latest` with every figure of the `chosen` hospitals replaced by the older report's, in the same order."""
    if not chosen:
        return latest
    rows = [latest[~latest["ccn"].isin(chosen)], older_rows(older, latest, chosen)]
    return pd.concat(rows, ignore_index=True).set_index("ccn").loc[latest["ccn"]].reset_index()[list(latest.columns)]


def mark(df: pd.DataFrame, notes: dict[str, str], kind: str, year: int | None = None) -> pd.DataFrame:
    """Record `kind` and a note for the hospitals in `notes`; `year` is the file year their figures come from, if older."""
    hit = df["ccn"].isin(list(notes))
    out = df.assign(older_report=df["older_report"].mask(hit, kind),
                    older_report_note=df["older_report_note"].mask(hit, df["ccn"].map(notes)))
    if year is not None:
        out["report_year"] = out["report_year"].mask(hit, year)
        out["flags"] = prepare.add_flag(out["flags"], hit, FLAG)
    return out


def unmarked(df: pd.DataFrame, latest_year: int) -> pd.DataFrame:
    """`df` with COLUMNS added, as for hospitals whose latest report is used."""
    blank = pd.Series(None, index=df.index, dtype=object)
    return df.assign(report_year=latest_year, older_report=blank, older_report_note=blank)


def table(df: pd.DataFrame, kind: str) -> pd.DataFrame:
    """The hospitals of one kind, for the Phase 2 report."""
    rows = df[df["older_report"] == kind].sort_values(["state", "hospital_name"])
    return pd.DataFrame({"ccn": rows["ccn"], "hospital_name": rows["hospital_name"], "state": rows["state"],
                         "system": rows["system_name"].fillna(""), "note": rows["older_report_note"]})
