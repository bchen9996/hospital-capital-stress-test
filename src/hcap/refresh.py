"""What new CMS files changed: the matches before and after a refresh, side by side.

Used by scripts/compare_refresh.py. It reads results and never changes them. Both tables are
reports/phase4_matches.csv, which has every column of the earlier phases too.
"""

from datetime import date

import pandas as pd

NAMES = ["ccn", "hospital_name", "state"]
MATCHES = {"primary_match": "Main match", "standalone_match": "Match if it stood alone"}
TO_REVIEW = {"system_name": "Health system", "for_profit": "For-profit", "ownership": "Type of owner"}


def pair(old: pd.DataFrame, new: pd.DataFrame) -> pd.DataFrame:
    """The hospitals in both tables, one row each: columns ending in `_old` and `_new`, and `same_report`, which is
    true where both are judged on a report for the same dates."""
    both = old.merge(new, on="ccn", suffixes=("_old", "_new"), validate="one_to_one")
    same = (both["fy_begin_old"] == both["fy_begin_new"]) & (both["fy_end_old"] == both["fy_end_new"])
    return both.assign(hospital_name=both["hospital_name_new"], state=both["state_new"], same_report=same)


def only_in(table: pd.DataFrame, other: pd.DataFrame) -> pd.DataFrame:
    """The hospitals in `table` that `other` does not have."""
    return table.loc[~table["ccn"].isin(other["ccn"]), [*NAMES, "fy_end", "primary_match"]]


def differs(both: pd.DataFrame, column: str) -> pd.Series:
    """True where `column` is not the same before and after. Two blanks are the same."""
    before, after = both[f"{column}_old"], both[f"{column}_new"]
    return before.ne(after) & ~(before.isna() & after.isna())


def changes(both: pd.DataFrame, column: str) -> pd.DataFrame:
    """The hospitals whose `column` changed, with both values. Those still on the same report come first."""
    rows = both[differs(both, column)].sort_values(["same_report", "state", "hospital_name"], ascending=[False, True, True])
    return rows[[*NAMES, "same_report", f"{column}_old", f"{column}_new"]].rename(
        columns={f"{column}_old": "before", f"{column}_new": "after"})


def totals(old: pd.DataFrame, new: pd.DataFrame, column: str) -> pd.DataFrame:
    """How many hospitals have each value of `column`, before and after."""
    out = pd.DataFrame({"before": old[column].value_counts(), "after": new[column].value_counts()}).fillna(0).astype(int)
    return out.assign(change=out["after"] - out["before"]).rename_axis(column).reset_index()


def moved_reports(both: pd.DataFrame, newer: bool) -> pd.DataFrame:
    """The hospitals now judged on a report that ends later (`newer`) or earlier than before."""
    before, after = both["fy_end_old"], both["fy_end_new"]
    rows = both[after > before if newer else after < before]
    return rows[[*NAMES, "fy_end_old", "fy_end_new"]].rename(columns={"fy_end_old": "before", "fy_end_new": "after"})


def margin_moves(both: pd.DataFrame, shown: int) -> pd.DataFrame:
    """The `shown` hospitals whose operating margin moved most, in points."""
    move = (both["operating_margin_new"] - both["operating_margin_old"]).mul(100).round(1)
    rows = both.assign(points=move, before=both["operating_margin_old"].mul(100).round(1),
                       after=both["operating_margin_new"].mul(100).round(1))[move.abs() > 0]
    rows = rows.sort_values("points", key=abs, ascending=False).head(shown)
    return rows[[*NAMES, "same_report", "before", "after", "points"]]


def newly_left_out(old: pd.DataFrame, new: pd.DataFrame, names: pd.DataFrame) -> pd.DataFrame:
    """The hospital years left out now but not before, because revenue and expenses do not fit.

    `old` and `new` are docs/data/history.json, one row per hospital and file year. `names` has each hospital's name and state.
    """
    key = ["ccn", "file_year"]
    before, after = (t.loc[t["income_statement_unusable"].eq(True), [*key, "fy_end"]] for t in (old, new))
    known = pd.MultiIndex.from_frame(after[key]).isin(pd.MultiIndex.from_frame(before[key]))
    return after[~known].merge(names[NAMES], on="ccn", how="left")[[*NAMES, "file_year", "fy_end"]]


def years_old(day: date, today: date) -> float:
    """How many years before `today` a report ended."""
    return (today - day).days / 365.25


def warnings(old: pd.DataFrame, new: pd.DataFrame, both: pd.DataFrame, limits: dict, today: date) -> list[str]:
    """The reasons to stop before publishing, by the limits under `refresh` in config.yaml. Empty: none."""
    found = []
    size = abs(len(new) - len(old)) / len(old)
    if size > limits["max_hospital_change"]:
        found.append(f"The number of hospitals went from {len(old):,} to {len(new):,}, a change of {size:.1%}.")
    same = both[both["same_report"]]
    moved = differs(same, "primary_match").mean() if len(same) else 0.0
    if moved > limits["max_same_report_match_change"]:
        found.append(f"{moved:.1%} of the {len(same):,} hospitals still on the same report have another main match.")
    oldest = date.fromisoformat(str(new["fy_end"].min())[:10])
    if years_old(oldest, today) > limits["max_report_age_years"]:
        found.append(f"The oldest report ended on {oldest}, so the disclaimer's \"up to 3 years old\" is no longer true.")
    return found


def section(title: str, rows: pd.DataFrame) -> str:
    """One part of the report: a heading with the number of rows, then the rows. Medicare numbers keep their leading zeros."""
    return f"## {title} ({len(rows):,})\n\n" + (rows.to_markdown(index=False, disable_numparse=True) if len(rows) else "_None._")


def report(old: pd.DataFrame, new: pd.DataFrame, history: tuple[pd.DataFrame, pd.DataFrame], limits: dict, today: date) -> str:
    """The whole comparison as markdown. `history` is docs/data/history.json before and after."""
    both = pair(old, new)
    stop = warnings(old, new, both, limits, today)
    return "\n\n".join([
        "# What the refresh changed",
        f"{len(old):,} hospitals before, {len(new):,} after. Of the {len(both):,} in both, {int(both['same_report'].sum()):,} are "
        "judged on a report for the same dates.",
        "## Stop before publishing\n\n" + ("\n".join(f"- {line}" for line in stop) or "_No limit was passed._"),
        section("Hospitals added", only_in(new, old)),
        section("Hospitals dropped", only_in(old, new)),
        *(f"## {title}: totals\n\n" + totals(old, new, column).to_markdown(index=False) for column, title in MATCHES.items()),
        *(section(f"{title}: changed", changes(both, column)) for column, title in {**TO_REVIEW, **MATCHES}.items()),
        section("Years newly left out: revenue and expenses do not fit", newly_left_out(*history, new)),
        section("Now judged on an older report than before", moved_reports(both, newer=False)),
        section("Largest moves in operating margin, in percent", margin_moves(both, limits["margin_moves_shown"])),
        section("Now judged on a newer report", moved_reports(both, newer=True)),
    ]) + "\n"
