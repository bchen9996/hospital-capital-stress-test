"""Run Phase 2: compute financial metrics for in-scope hospitals.

Usage:  python scripts/phase2.py      (run scripts/phase1.py first)
"""

import sys
from collections.abc import Iterable
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hcap import certification as cert  # noqa: E402
from hcap import fallback  # noqa: E402
from hcap import history as hist  # noqa: E402
from hcap import ingest, other_income, ownership, prepare, states, stress, systems  # noqa: E402
from hcap.config import load_config, newest_file_years, unused_entries  # noqa: E402

METRICS = [
    "operating_margin", "ebida", "days_cash_on_hand", "avg_age_of_plant",
    "debt_to_capitalization", "existing_debt_service", "medicaid_share_days", "medicare_share_days",
]
SYSTEMS_SHOWN = 40
OUTPUT = [
    "ccn", "hospital_name", "state", "city", "county", "ccn_facility_type", "hospital_type", "ownership", "control_type",
    "star_rating", "rural_urban", "beds", "fy_begin", "fy_end", "period_days", "is_full_year",
    "operating_revenue", "operating_expense", "net_income", "depreciation", "interest_expense",
    "cash", "temp_investments", "long_term_debt", "current_portion_ltd", "principal_due", "principal_source",
    "total_fund_balances",
    "accumulated_depreciation", "total_fixed_assets", "salaries", "medicaid_net_revenue", "total_patient_revenue",
    "net_patient_revenue", "other_income", "other_expenses", "total_expenses", "interest_source",
    *other_income.COLUMNS.values(), "uncounted_government_income",
    *other_income.EXPENSE_COLUMNS.values(), "margin_expenses", "income_statement_unusable",
    "home_office_name", "home_office_chain", "system_name", "system_member", "system_source", "linking_owner",
    "shared_balance_sheet",
    *METRICS, "debt_service_coverage", "flags",
]


def system_counts(result: pd.DataFrame) -> pd.DataFrame:
    """Hospitals per system (independents as one row), with the interest caveats for each."""
    return (result.assign(system=result["system_name"].fillna("(independent)"))
            .groupby("system").agg(hospitals=("ccn", "size"),
                                   debt_service_zero=("existing_debt_service", lambda x: int((x == 0).sum())),
                                   interest_estimated=("interest_source", lambda x: int((x == "estimated").sum())),
                                   interest_missing=("interest_source", lambda x: int((x == "missing").sum())))
            .sort_values("hospitals", ascending=False).reset_index())


def state_counts(result: pd.DataFrame) -> pd.DataFrame:
    """Hospitals per state: system members and where interest expense came from."""
    sources = pd.crosstab(result["state"], result["interest_source"])
    members = result.groupby("state")["system_member"].agg(hospitals="size", system_members="sum")
    return members.join(sources.add_prefix("interest ")).fillna(0).astype(int).reset_index()


def revenue_table(result: pd.DataFrame, counted: list[str]) -> pd.DataFrame:
    """Net patient revenue and each kind of other income: total dollars, hospitals with any, and whether it counts."""
    kinds = {"net patient revenue": "net_patient_revenue",
             **{f"other income: {g.replace('_', '-')}": other_income.COLUMNS[g] for g in other_income.GROUPS}}
    in_revenue = {"net_patient_revenue", *(other_income.COLUMNS[g] for g in counted)}
    return pd.DataFrame([{"income": name, "$ billions": round(result[col].sum() / 1e9, 1),
                          "hospitals reporting any": int((result[col].fillna(0) != 0).sum()),
                          "in operating revenue": "yes" if col in in_revenue else "no"}
                         for name, col in kinds.items()])


def expense_table(result: pd.DataFrame, m: dict) -> pd.DataFrame:
    """Operating expenses and each kind of other expense: total dollars, hospitals with any, and whether it counts."""
    counts = m["count_other_expenses"] and other_income.OPERATING in m["counted_other_income"]
    kinds = {"operating expenses": ("operating_expense", True),
             "other expenses: operating": (other_income.EXPENSE_COLUMNS[other_income.OPERATING], counts),
             "other expenses: non-operating": (other_income.EXPENSE_COLUMNS[other_income.NON_OPERATING], False)}
    return pd.DataFrame([{"expense": name, "$ billions": round(result[col].sum() / 1e9, 1),
                          "hospitals reporting any": int((result[col].fillna(0) != 0).sum()),
                          "in the operating margin": "yes" if used else "no"} for name, (col, used) in kinds.items()])


def spike_section(ratios: pd.DataFrame, spikes: pd.DataFrame, drops: pd.DataFrame, result: pd.DataFrame, m: dict) -> str:
    """Markdown: the years dropped because revenue and expenses do not fit, and the sudden drops left as filed."""
    if not m["spike_ratio"]:
        return "## Years whose revenue and expenses do not fit\n\nNot checked: `metrics.spike_ratio` is 0."
    tables = [hist.ratio_table(marked, ratios, result) for marked in (spikes, drops)]
    dropped, low = (t.to_markdown(index=False) if len(t) else "_None._" for t in tables)
    pair = (" Two years are left out together when both are that far above every other year and at least two others remain."
            if m["spike_max_years"] == 2 else "")
    return (f"## Years whose revenue and expenses do not fit\n\nRevenue / expenses is more than {m['spike_ratio']} times every other "
            f"year's and above {m['spike_min_ratio']}.{pair} That year's patient revenue and net income are treated as "
            f"missing.\n\n{dropped}\n\n### Sudden drops, left as filed\n\nRevenue / expenses is under "
            f"1/{m['spike_ratio']} of every other year's. Many are real, such as a hospital that is closing.\n\n{low}")


def principal_section(result: pd.DataFrame, note: str) -> str:
    """Markdown: where each hospital's loan principal came from. `note` is from principal_share."""
    by_source = result.groupby("principal_source")["principal_due"].agg(hospitals="size", dollars="sum")
    table = by_source.assign(dollars=(by_source["dollars"] / 1e9).round(2)).sort_values("hospitals", ascending=False)
    table = table.rename_axis("principal source").rename(columns={"dollars": "$ billions a year"}).reset_index()
    return ("## Where loan principal came from\n\n" + table.to_markdown(index=False)
            + f"\n\nReported = short-term notes and loans. Where they are zero, principal is {note}.")


def summary(result: pd.DataFrame, review: pd.DataFrame, shared: pd.DataFrame, added: pd.DataFrame,
            rejected: pd.DataFrame, principal_note: str, m: dict) -> str:
    """Markdown summary: coverage and spread of each metric, systems, states, and flag counts.

    `shared` lists the groups of hospitals that filed one balance sheet, and `added` the system members found
    from ownership records or by hand. `rejected` lists the hospitals whose home office is not a parent.
    `principal_note` says how missing loan principal was estimated (from principal_share).
    `m` is config's `metrics`, which says what counts in the operating margin.
    """
    stats = result[METRICS].describe(percentiles=[0.25, 0.5, 0.75]).T
    stats = stats[["count", "min", "25%", "50%", "75%", "max"]].rename(columns={"count": "hospitals with a value"})
    flags = result["flags"].str.split("; ").explode()
    flag_counts = flags[flags != ""].value_counts().rename_axis("flag").reset_index(name="hospitals")
    by_system = system_counts(result)
    shown = by_system.head(SYSTEMS_SHOWN + 1)  # +1: the independents row is usually first
    rest = by_system.iloc[len(shown):]
    sources = result["interest_source"].value_counts().rename_axis("interest source").reset_index(name="hospitals")
    members = int(result["system_member"].sum())
    return "\n\n".join([
        f"# Phase 2 metrics summary\n\n{len(result)} hospitals in scope in {result['state'].nunique()} "
        f"states (incl. DC); {members} are in a multi-hospital system.",
        "## Coverage and spread\n\n" + stats.round(3).to_markdown(),
        "## What counts as operating revenue\n\n"
        "Other income is sorted line by line from Worksheet G-3 (see `metrics.other_income_labels` in "
        "config.yaml). What counts affects operating margin only.\n\n"
        + revenue_table(result, m["counted_other_income"]).to_markdown(index=False)
        + "\n\nOther expenses (line 27) are sorted by label too (`metrics.other_expense_labels`).\n\n"
        + expense_table(result, m).to_markdown(index=False),
        "## Where interest expense came from\n\n" + sources.to_markdown(index=False)
        + "\n\nEstimated interest = long-term debt x a yearly rate (see \"Which report each hospital is judged on\").",
        principal_section(result, principal_note),
        "## Health systems\n\n" + source_counts(result).to_markdown(index=False) + "\n\n"
        "Home office: named on Worksheet S-2. Ownership records: same legal entity or majority owner in Medicare's "
        "enrollment files. Checked by hand: `systems.confirmed_members` in config.yaml.\n\n"
        "Membership is counted over every in-scope hospital nationwide. Independents include hospitals "
        "whose home office is only their own holding company. "
        f"Largest {SYSTEMS_SHOWN} systems; {len(rest)} smaller systems with {int(rest['hospitals'].sum())} "
        "hospitals are not listed.\n\n" + shown.to_markdown(index=False),
        "## Systems to check: hospitals filed under more than one chain number\n\n"
        "Expected where an alias merges regional home offices (for example Mercy). Elsewhere it can mean "
        "a shared name is grouping unrelated hospitals, or a chain number was mistyped. Numbers known to be wrong are "
        "listed in `systems.wrong_chain_numbers` in config.yaml, and those hospitals appear under their own system.\n\n"
        + (review.to_markdown(index=False) if len(review) else "_None._"),
        "## System members their home office did not place\n\n"
        "Most name none. Found from ownership records or the hand-checked list. Read this for wrong links.\n\n"
        + (added.to_markdown(index=False) if len(added) else "_None._"),
        "## Home offices that are not a parent\n\n"
        "Checked by hand: `systems.not_members` in config.yaml, which gives the sources.\n\n"
        + (rejected.to_markdown(index=False) if len(rejected) else "_None._"),
        "## Hospitals that filed the same balance sheet\n\n"
        "Several large balance sheet figures agree, apart from rounding (see "
        "`metrics.shared_balance_sheet_is_missing` in config.yaml), so the figures cover all of them. Every line "
        "where any of them reports an amount is treated as missing, and the hospitals count as one system. "
        "Excluded facility types are compared too (PH psychiatric, CH children's, LTCH long-term care, RH "
        "rehabilitation); sharing with one of those alone does not make a hospital a system member.\n\n"
        + (shared.to_markdown(index=False) if len(shared) else "_None._"),
        "## By state\n\n" + state_counts(result).to_markdown(index=False),
        "## Flags\n\n" + flag_counts.to_markdown(index=False),
    ])


def clean_year(reports: pd.DataFrame, scope: dict, m: dict) -> pd.DataFrame:
    """One year's reports: one per in-scope hospital, unusable revenue dropped, blanks read as zero
    where allowed, balance sheets shared by several hospitals dropped, scaled to 12 months.

    Balance sheets are compared across every facility type, and only then are the excluded types dropped.
    """
    selected = prepare.select_reports(reports, scope["min_period_days"])
    selected = prepare.drop_unusable_revenue(selected)
    if m["blank_lines_are_zero_when_statement_filed"]:
        selected = prepare.fill_blank_lines(selected)
    if m["shared_balance_sheet_is_missing"]:
        selected = prepare.drop_shared_balance_sheet(
            selected, m["shared_balance_sheet_min_figures"], m["shared_balance_sheet_smallest_figure"],
            m["shared_balance_sheet_rounding"], m["shared_balance_sheet_rounding_share"])
    else:
        selected = selected.assign(shared_balance_sheet=False, balance_sheet_group=pd.NA)
    selected = prepare.keep_facility_types(selected, scope["facility_types"])
    return prepare.annualize(selected, m["days_in_year"])


def with_systems(selected: pd.DataFrame, sys_cfg: dict, owners: pd.DataFrame) -> pd.DataFrame:
    """Health-system membership: from home offices, then ownership records, the hand-checked list and
    shared balance sheets. Each step only adds hospitals that the ones before it left out. The first two
    skip the hospitals in `not_members`.

    `owners` is Phase 1's hospital_owners table. `selected` must be every in-scope hospital nationwide,
    so a state filter cannot hide a system's other hospitals.
    """
    rejected = list(sys_cfg["not_members"] or {})
    assigned = systems.assign_systems(selected, sys_cfg["chain_aliases"], sys_cfg["name_aliases"],
                                      sys_cfg["ignore_names"], sys_cfg["min_hospitals"], rejected,
                                      sys_cfg["wrong_chain_numbers"])
    if sys_cfg["use_ownership_records"]:
        owners = owners[~owners["ccn"].isin(rejected)]
        assigned = systems.add_owner_links(assigned, owners, sys_cfg["min_ownership_percent"],
                                           sys_cfg["min_hospitals"], sys_cfg["name_aliases"])
    else:
        assigned = assigned.assign(linking_owner=None)
    assigned = systems.add_confirmed_members(assigned, sys_cfg["confirmed_members"])
    return systems.add_shared_balance_sheets(assigned)


def without_replaced_numbers(reports: pd.DataFrame, replaced: dict[str, str], scope: dict
                             ) -> tuple[pd.DataFrame, dict[str, str]]:
    """One year's reports without those filed under an old Medicare number, where the hospital also has a usable
    report under its new one in the same file. Returns (reports, old number -> new number for the ones dropped)."""
    usable = prepare.select_reports(reports, scope["min_period_days"])
    twice = cert.counted_twice(usable.loc[usable["ccn_facility_type"].isin(scope["facility_types"]), "ccn"], replaced)
    return reports[~reports["ccn"].isin(list(twice))].reset_index(drop=True), twice


def clean_files(files: dict[int, pd.DataFrame], replaced: dict[str, str], scope: dict, m: dict
                ) -> tuple[dict[int, pd.DataFrame], dict[int, dict[str, str]]]:
    """Every file year through without_replaced_numbers and clean_year. Returns (reports per year, numbers dropped per year)."""
    cleaned, dropped = {}, {}
    for year, reports in files.items():
        kept, dropped[year] = without_replaced_numbers(reports, replaced, scope)
        cleaned[year] = clean_year(kept, scope, m)
    return cleaned, dropped


def newest_reports(cleaned: dict[int, pd.DataFrame], newest_years: list[int], replaced: dict[str, str]) -> pd.DataFrame:
    """Each hospital's newest report among the `newest_years` files (latest first), all long enough to use.

    A hospital that changed its Medicare number between two files is kept only under the new one. Balance sheet group
    numbers start again in every file, so the year is added to them: hospitals from two files never share a group.
    """
    newest = pd.concat([cleaned[year].assign(balance_sheet_group=cleaned[year]["balance_sheet_group"] + year * 1_000_000)
                        for year in newest_years], ignore_index=True).drop_duplicates("ccn")
    return newest[~newest["ccn"].isin(list(cert.counted_twice(newest["ccn"], replaced)))].reset_index(drop=True)


def with_medicare_status(result: pd.DataFrame, status: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """Add whether each hospital's Medicare number has ended. A rule turned off in config marks nobody."""
    return cert.add_status(result, status, cfg["closed_codes"] if cfg["no_match_when_closed"] else [],
                           cfg["changed_codes"] if cfg["note_changed_numbers"] else [], cfg["replaced_by"] or {})


def owner_section(result: pd.DataFrame, enrolled: pd.DataFrame, cfg: dict) -> str:
    """Markdown: what CMS's three records say about each owner, and which hospitals were decided by hand."""
    by_hand = result[result["ccn"].isin(list(cfg["checked"] or {}))]
    checked = by_hand[["ccn", "hospital_name", "state", "for_profit", "ownership_note"]]
    return "\n\n".join([
        f"## For-profit owners\n\n{int(result['for_profit'].sum())} hospitals count as for-profit, so tax-exempt bonds and "
        f"USDA loans are not open to them (see `ownership` in config.yaml). At least {cfg['min_records']} records have to "
        "say so, or every record there is. The Phase 4 summary lists the disputed ones where it matters.",
        ownership.agreement_table(result, enrolled).to_markdown(index=False),
        "### Checked by hand\n\n" + (checked.to_markdown(index=False) if len(checked) else "_None._"),
    ])


def status_section(result: pd.DataFrame, years: pd.DataFrame, twice: dict[str, str]) -> str:
    """Markdown: hospitals whose Medicare number has ended, double counts dropped, and earlier years connected.

    `twice` maps old numbers to new ones, where one of the newest files has a report under both.
    """
    moved = years[years["filed_ccn"] != years["ccn"]]
    names = result.set_index("ccn")["hospital_name"]
    connected = moved.sort_values(["ccn", "file_year"]).groupby("ccn").agg(
        old_number=("filed_ccn", lambda s: ", ".join(s.unique())), years=("file_year", lambda s: ", ".join(map(str, s))))
    connected.insert(0, "hospital_name", connected.index.map(names))
    dropped = pd.DataFrame({"old number": list(twice), "kept": list(twice.values()),
                            "hospital_name": [names.get(new) for new in twice.values()]})
    text = lambda table: table.to_markdown(index=False) if len(table) else "_None._"  # noqa: E731
    return "\n\n".join([
        "## Medicare numbers that have ended\n\nFrom CMS's Provider of Services file (see `medicare_status` in "
        "config.yaml).",
        "### Closed, merged or out of Medicare: no match\n\n" + text(cert.status_table(result, cert.CLOSED)),
        "### Changed number or status: match kept, with a note\n\n" + text(cert.status_table(result, cert.CHANGED)),
        "### Reports under both numbers in one file: only the new one kept\n\n" + text(dropped),
        "### Earlier years filed under an old number\n\n" + text(connected.reset_index()),
    ])


def source_counts(result: pd.DataFrame) -> pd.DataFrame:
    """Hospitals by how their health system is known."""
    return (result["system_source"].fillna("(independent)").value_counts()
            .rename_axis("system known from").reset_index(name="hospitals"))


def interest_rate(selected: pd.DataFrame, m: dict) -> tuple[float | None, str]:
    """The rate that estimates missing interest, from one file year's national frame, and where it came from."""
    if not m["estimate_missing_interest_from_debt"]:
        return None, "no rate (estimation is turned off)"
    return prepare.resolve_interest_rate(m["estimated_interest_rate"], selected)


def principal_share(cleaned: dict[int, pd.DataFrame], m: dict) -> tuple[float | None, str]:
    """The share of debt repaid a year that estimates missing principal, and a phrase describing the estimate.

    `cleaned` maps every file year to its national frame. One share serves all years.
    """
    if not m["estimate_missing_principal"]:
        return None, "not estimated (metrics.estimate_missing_principal is off)"
    if not m["blank_lines_are_zero_when_statement_filed"] and m["estimated_principal_share"] == "median_observed":
        # Hospitals leave the line blank instead of typing zero, so there is nothing to measure or to estimate.
        return None, "not estimated (blank lines are not read as zero, so no hospital reports zero notes)"
    share, source = hist.resolve_principal_share(m["estimated_principal_share"], cleaned)
    interest_route = (" (or of booked interest / the estimated interest rate, if there is no usable debt figure)"
                      if m["estimate_missing_interest_from_debt"] else "")
    return share, f"estimated as a share of long-term debt{interest_route}: {source}"


def year_metrics(selected: pd.DataFrame, m: dict, rate: float | None, share: float | None) -> pd.DataFrame:
    """The Phase 2 metrics for one year's cleaned reports."""
    return prepare.compute_metrics(selected, m["counted_other_income"], m["days_in_year"],
                                   m["assume_zero_interest_when_no_debt"], rate, share,
                                   m["max_believable_interest_rate"], m["count_other_expenses"])


def years_back(years: Iterable[int], newest: int, cfg: dict) -> list[int]:
    """The file years that may stand in for the `newest` one, latest first (see `older_report` in config)."""
    return sorted((y for y in years if newest - cfg["max_years_back"] <= y < newest), reverse=True)


def with_missing_hospitals(newest: pd.DataFrame, cleaned: dict[int, pd.DataFrame], filed: set[str], status: pd.DataFrame,
                           replaced: dict[str, str], newest_years: list[int], cfg: dict) -> pd.DataFrame:
    """newest_reports, plus operating hospitals with no usable-length report in those files, on their last older one.

    `filed` is every number with a report of any length in the newest files. The balance sheets of the added hospitals
    are not compared with anyone's.
    """
    found, present = [newest], set(newest["ccn"])
    for year in years_back(cleaned, min(newest_years), cfg) if cfg["add_missing_hospitals"] else []:
        rows = fallback.missing_hospitals(cleaned[year], present, filed, status, replaced, max(newest_years))
        found.append(rows.assign(balance_sheet_group=pd.Series(pd.NA, index=rows.index, dtype="Int64")))
        present |= set(rows["ccn"])
    return pd.concat([frame for frame in found if len(frame)], ignore_index=True)


def newer_short_reports(files: dict[int, pd.DataFrame], hospitals: pd.DataFrame, newest_years: list[int]) -> pd.DataFrame:
    """Each hospital's newest report of any length, where that is newer than the one it is judged on: too short to use."""
    newest = pd.concat([files[year] for year in newest_years]).sort_values("fy_end").drop_duplicates("ccn", keep="last")
    judged_on = newest["ccn"].map(hospitals.set_index("ccn")["fy_end"])
    return newest[newest["fy_end"] > judged_on].reset_index(drop=True)


def other_metrics(reports: pd.DataFrame, scope: dict, m: dict, rates: dict[int, float | None], share: float | None
                  ) -> dict[int, pd.DataFrame]:
    """The metrics, per file year, of reports that are not in the yearly frames: newer_short_reports and same_file_reports.

    Their balance sheets are compared only with each other's, and their revenue is not checked against other years.
    """
    return {int(year): year_metrics(clean_year(group, {**scope, "min_period_days": 1}, m).assign(income_statement_unusable=False),
                                    m, rates[int(year)], share) for year, group in reports.groupby("file_year")}


def short_metrics(short: pd.DataFrame, scope: dict, m: dict, rates: dict[int, float | None], share: float | None) -> pd.DataFrame:
    """The metrics of newer_short_reports, by ccn. Only the notes on those hospitals use them."""
    frames = other_metrics(short, scope, m, rates, share)
    return (pd.concat(frames.values()) if frames else short).set_index("ccn")


def same_file_reports(files: dict[int, pd.DataFrame], newest_years: list[int], scope: dict) -> pd.DataFrame:
    """The earlier report of each hospital with two long enough to use in one of the newest files."""
    return pd.concat([prepare.earlier_reports(files[year], scope["min_period_days"]) for year in newest_years], ignore_index=True)


def newest_rows(hospitals: pd.DataFrame, metrics: dict[int, pd.DataFrame]) -> pd.DataFrame:
    """The metrics of the report each hospital is judged on, one row per hospital, sorted by Medicare number.

    `hospitals` has been through with_systems. Its `file_year` says which year in `metrics` the report is from.
    """
    rows = [fallback.rows_from(fallback.unmarked(metrics[int(year)].reindex(columns=OUTPUT), int(year)), group, group["ccn"].tolist())
            for year, group in hospitals.groupby("file_year")]
    return pd.concat(rows, ignore_index=True).sort_values("ccn", ignore_index=True)


def without_newer(hospitals: pd.DataFrame, short: pd.DataFrame, status: pd.DataFrame, newest_years: list[int]) -> set[str]:
    """The hospitals judged on an older report because no newer one is long enough to use.

    `short` comes from newer_short_reports. A hospital whose number has ended is left out: with_medicare_status gives it
    a note of its own.
    """
    active = hospitals["ccn"].isin(status.loc[status["status_code"] == fallback.ACTIVE, "ccn"])
    older = hospitals["ccn"].isin(short["ccn"]) | (hospitals["file_year"] < min(newest_years))
    return set(hospitals.loc[active & older, "ccn"])


def with_added_notes(result: pd.DataFrame, short: pd.DataFrame, older: set[str], latest_year: int, sold: dict[str, str]
                     ) -> pd.DataFrame:
    """Mark the hospitals in `older` (see without_newer), and say why they have no newer report.

    `short` comes from short_metrics. `sold` is config's list of hospitals sold since the report they are judged on.
    """
    notes = {row["ccn"]: fallback.added_note(
        row, fallback.why_older(short.loc[row["ccn"]] if row["ccn"] in short.index else None, latest_year), sold.get(row["ccn"]))
        for _, row in result[result["ccn"].isin(older)].iterrows()}
    return fallback.mark(result, notes, fallback.ADDED)


def with_overdue_notes(result: pd.DataFrame, short: pd.DataFrame, latest_year: int, file_ends: pd.Timestamp, days: int) -> pd.DataFrame:
    """Mark the hospitals whose next report was due at least `days` before the `latest_year` file ends, but is not in it.

    Hospitals that carry another note about their report or their Medicare number are left alone.
    """
    waiting = result[(result["report_year"] < latest_year) & result["older_report"].isna() & result["medicare_status"].isna()
                     & ~result["ccn"].isin(short.index)]
    late = {ccn: fallback.overdue_note(fy_end, file_ends) for ccn, fy_end in zip(waiting["ccn"], waiting["fy_end"])
            if fallback.next_report_due(fy_end) + pd.DateOffset(days=days) <= file_ends}
    return fallback.mark(result, late, fallback.OVERDUE)


def stress_tested(df: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """The stress test's columns, to see which hospitals have every input it needs. The cap on non-operating income
    is left out because it never decides whether there is a figure."""
    st = cfg["stress"]
    scenarios = {name: stress.Scenario(**shocks) for name, shocks in st["scenarios"].items()}
    return stress.run(df.assign(recurring_ebida=df["ebida"]), scenarios, st["target_dscr"], st["variable_cost_share"], {})


def with_older_reports(result: pd.DataFrame, metrics: dict[int, pd.DataFrame], closed: set[str], latest_year: int,
                       cfg: dict, same_file: dict[int, pd.DataFrame] | None = None) -> pd.DataFrame:
    """Use an older report for hospitals whose report in the `latest_year` file is their newest but cannot be
    stress-tested, and note who was held back.

    `metrics` maps every file year to its year_metrics. `closed` hospitals get no match, so theirs are left alone.
    `same_file` maps a file year to the metrics of same_file_reports, which are newer than any report in the file before.
    """
    rules = cfg["older_report"]
    if not rules["use_when_latest_unusable"]:
        return result
    latest = stress_tested(result, cfg).set_index("ccn", drop=False)
    settled = closed | set(result.loc[result["older_report"].notna() | (result["report_year"] != latest_year), "ccn"])
    lowest_since = latest["operating_margin"]
    before = [(year, metrics[year]) for year in years_back(metrics, latest_year, rules)]
    if before and latest_year in (same_file or {}):
        before.insert(0, (latest_year, same_file[latest_year]))
    for year, frame in before:
        reports = stress_tested(frame, cfg).set_index("ccn", drop=False)
        found = fallback.candidates(latest, reports, settled, lowest_since)
        found = fallback.safeguards(found, rules)
        lowest_since = pd.concat([lowest_since, reports["operating_margin"].reindex(latest.index)], axis=1).min(axis=1)
        held = found["old_number"] | found["worse_since"]
        used = {ccn: fallback.used_note(latest.loc[ccn], reports.loc[ccn],
                                        row["filed_ccn"] if row["filed_ccn"] != ccn else None)
                for ccn, row in found[~held].iterrows()}
        stopped = {ccn: fallback.held_back_note(reports.loc[ccn], row["newest_margin"],
                                                row["filed_ccn"] if row["old_number"] else None)
                   for ccn, row in found[held].iterrows()}
        older = fallback.unmarked(frame.reindex(columns=OUTPUT), year)
        result = fallback.mark(fallback.swap(result, older, list(used)), used, fallback.USED)
        result = fallback.mark(result, stopped, fallback.HELD_BACK)
        settled |= set(found.index)
    return result


REPORT_KINDS = {  # what each value of `older_report` means, for the report
    fallback.USED: "before the newest, which cannot be stress-tested",
    fallback.ADDED: "last one long enough to use",
    fallback.HELD_BACK: "newest, which cannot be stress-tested (older one held back)",
    fallback.OVERDUE: "newest, although the next was due",
}


def older_report_section(result: pd.DataFrame, notes: dict[int, str]) -> str:
    """Markdown: which file year each hospital's figures come from, and the hospitals with a note about their report.

    `notes` says which interest rate each file year uses, and where it came from.
    """
    text = lambda kind: (lambda t: t.to_markdown(index=False) if len(t) else "_None._")(fallback.table(result, kind))  # noqa: E731
    count = lambda kind: int((result["older_report"] == kind).sum())  # noqa: E731
    used = pd.crosstab(result["older_report"].map(REPORT_KINDS).fillna("newest").rename("report"), result["report_year"])
    used.columns = [f"{year} file" for year in used.columns]
    rates = "\n".join(f"- {year}: {note}" for year, note in sorted(notes.items(), reverse=True))
    return "\n\n".join([
        "## Which report each hospital is judged on\n\nA hospital's newest report, unless it cannot be used (see `older_report` in "
        "config.yaml). Every figure in this report, except the multi-year ones, is from the report counted here. "
        f"Year-ends run from {cert.date_text(result['fy_end'].min())} to {cert.date_text(result['fy_end'].max())}.",
        used.sort_values(used.columns[-1], ascending=False).reset_index().to_markdown(index=False),
        "Missing interest is estimated at the rate for the report's own file year:\n\n" + rates,
        f"### Newest report could not be stress-tested, so the one before is used ({count(fallback.USED)})\n\n" + text(fallback.USED),
        f"### No newer report is long enough to use ({count(fallback.ADDED)})\n\n" + text(fallback.ADDED),
        f"### Held back by a safeguard: still cannot be assessed ({count(fallback.HELD_BACK)})\n\n" + text(fallback.HELD_BACK),
        f"### Next report was due, but is not in the file ({count(fallback.OVERDUE)})\n\n" + text(fallback.OVERDUE),
    ])


def unused_section(unused: list[dict[str, str]]) -> str:
    """Markdown: the hand-checked entries in config.yaml that no hospital fits (see config.unused_entries)."""
    return ("## Hand-checked entries that fit no hospital\n\nThese entries in config.yaml change nothing with this data: the "
            "hospital has left it or changed its Medicare number, or (`sold_since`) now has a newer report. Look at them "
            "after loading new data.\n\n" + (pd.DataFrame(unused).to_markdown(index=False) if unused else "_None._"))


def history_section(result: pd.DataFrame, years: pd.DataFrame, needed: int) -> str:
    """Markdown: coverage and medians per file year, usable years per hospital, margin trend."""
    usable = result["usable_years"].value_counts().sort_index(ascending=False)
    usable = usable.rename_axis("usable years").reset_index(name="hospitals")
    return "\n\n".join([
        f"## Multi-year figures (for HUD Section 242's {needed}-year test)\n\n"
        "Every file is cleaned by the same rules. A year is usable when both its operating margin and its debt service "
        f"coverage can be calculated, and each hospital's {needed} years are counted back from the report it is judged on. These "
        "figures feed only the HUD/bank rung, the cap on non-operating income (last section), the share that estimates loan "
        "principal, the check for years whose revenue and expenses do not fit, and the hospitals listed above whose "
        "newest report cannot be used.",
        "### By file year\n\n" + hist.year_table(years).to_markdown(index=False),
        "### Usable years per hospital\n\nFewer than "
        f"{needed}: the HUD/bank rung applies HUD's floors to one year alone, the latest that can be used.\n\n" + usable.to_markdown(index=False),
        f"### Operating margin, newest report vs. {needed - 1} years before\n\n"
        + hist.margin_trend(years, needed - 1).to_markdown(index=False),
    ])


def cap_section(result: pd.DataFrame, years: pd.DataFrame, average_years: int) -> str:
    """Markdown: non-operating income by year, and how much of the newest year's headroom leaves out."""
    if not average_years:
        return "## Non-operating income in headroom\n\nNot capped: `stress.non_operating_income_average_years` is 0."
    averaged = result.loc[result["average_non_operating_income"].notna(), "ccn"]
    window = hist.recent(years[years["ccn"].isin(averaged)], average_years)
    by_year = window.groupby("years_before_newest")["other_income_non_operating"].sum() / 1e9
    capped = result["excess_non_operating_income"] > 0
    uncapped = result["average_non_operating_income"].isna()
    return "\n\n".join([
        "## Non-operating income in headroom\n\nGifts, investments and similar income count toward headroom only up "
        f"to the hospital's own {average_years}-year average. EBIDA and HUD's tests are not affected.",
        by_year.round(1).rename("$ billions, hospitals with every year").rename_axis("years before the newest report").reset_index()
        .to_markdown(index=False),
        f"- {int(capped.sum()):,} hospitals are capped; ${result['excess_non_operating_income'].sum() / 1e9:.1f}B "
        f"is left out.\n- {int(uncapped.sum()):,} have no {average_years}-year average, so they are not capped.",
    ])


def main() -> None:
    cfg = load_config()
    data, scope, m, ended, rules = cfg["data"], cfg["scope"], cfg["metrics"], cfg["medicare_status"], cfg["older_report"]
    newest_years, needed = newest_file_years(data), cfg["capital_ladder"]["hud_bank"]["years"]
    with duckdb.connect(str(ROOT / data["db_path"]), read_only=True) as con:
        reports, owners, enrolled, status = (con.execute(f"SELECT * FROM {table}").df() for table in (
            "cost_reports", "hospital_owners", "enrolled_as", "medicare_status"))
    files = {int(year): frame.reset_index(drop=True) for year, frame in reports.groupby("file_year")}
    filed = set(pd.concat([files[year]["ccn"] for year in newest_years]))
    closed = set(status.loc[status["status_code"].isin(ended["closed_codes"]), "ccn"]) if ended["no_match_when_closed"] else set()

    replaced = cert.replacements(status, ended["changed_codes"], ended["replaced_by"] or {})
    cleaned, dropped = clean_files(files, replaced if ended["drop_replaced_numbers"] else {}, scope, m)
    hospitals = newest_reports(cleaned, newest_years, replaced if ended["drop_replaced_numbers"] else {})
    hospitals = with_missing_hospitals(hospitals, cleaned, filed, status, replaced, newest_years, rules)
    short = newer_short_reports(files, hospitals, newest_years)
    hospitals = fallback.with_newest_identity(hospitals, short, rules["sold_since"] or {})
    # Counted nationwide, so the state filter below cannot hide a system's other hospitals.
    hospitals = with_systems(hospitals, cfg["systems"], owners)
    older = without_newer(hospitals, short, status, newest_years)
    unused = unused_entries(cfg, set(hospitals["ccn"]), older, set(reports["ccn"]))
    if ended["connect_earlier_years"]:
        cleaned = {year: cert.connect_years(frame, replaced, set(hospitals["ccn"])) for year, frame in cleaned.items()}

    # Also nationwide, so a one-state run estimates interest and principal the same way.
    rates, notes = {}, {}
    for year, frame in cleaned.items():
        rates[year], notes[year] = interest_rate(frame, m)
    ratios = hist.revenue_to_expenses(cleaned, m["counted_other_income"], m["count_other_expenses"])
    spikes = hist.spike_years(ratios, m["spike_ratio"], m["spike_min_ratio"], m["spike_max_years"])
    cleaned = hist.drop_spikes(cleaned, spikes)
    share, principal_note = principal_share(cleaned, m)
    metrics = {year: year_metrics(frame, m, rates[year], share) for year, frame in cleaned.items()}
    short = short_metrics(short, scope, m, rates, share)
    same_file = other_metrics(same_file_reports(files, newest_years, scope), scope, m, rates, share)

    hospitals = hospitals[hospitals["state"].isin(states.resolve_states(cfg["states"]))].reset_index(drop=True)
    result = with_added_notes(newest_rows(hospitals, metrics), short, older, newest_years[0], rules["sold_since"] or {})
    for year in newest_years:
        result = with_older_reports(result, metrics, closed, year, cfg, same_file)
    years, earlier = (pd.concat([hist.yearly_figures(frame, year) for year, frame in frames.items()], ignore_index=True)
                      if frames else None for frames in (metrics, same_file))
    if earlier is not None:
        years = hist.with_reports_used(years, earlier, result)
    years = hist.count_back(years, hospitals.set_index("ccn")["file_year"], result.set_index("ccn")["report_year"])
    result = result.merge(hist.multi_year_summary(years, needed), on="ccn", how="left")
    result["usable_years"] = result["usable_years"].fillna(0).astype(int)
    result["coverage_from_totals"] = result["coverage_from_totals"].eq(True)  # False where there is no average
    cap_years = cfg["stress"]["non_operating_income_average_years"]
    average = hist.average_non_operating_income(years, cap_years) if cap_years else None
    result = prepare.cap_non_operating_income(result, average, cap_years)
    result = with_medicare_status(result, status, ended)
    file_ends = files[newest_years[0]]["processed_on"].max()
    result = with_overdue_notes(result, short, newest_years[0], file_ends, rules["overdue_after_days"])
    result = ownership.add_owner(result, enrolled, cfg["ownership"])

    ingest.write_duckdb(ROOT / data["db_path"], {"metrics": result, "metrics_history": years})
    report_dir = ROOT / data["report_dir"]
    result.merge(hist.wide_columns(years), on="ccn", how="left").to_csv(report_dir / "phase2_metrics.csv", index=False)
    twice = {old: new for year in newest_years for old, new in dropped[year].items()}
    (report_dir / "phase2_summary.md").write_text(
        summary(result, systems.review_table(result), systems.shared_balance_sheet_table(hospitals),
                systems.added_members_table(result),
                systems.rejected_members_table(result, cfg["systems"]["not_members"]),
                principal_note, m) + "\n\n"
        + spike_section(ratios, spikes, hist.sudden_drops(ratios.mask(spikes), m["spike_ratio"]), result, m) + "\n\n"
        + owner_section(result, enrolled, cfg["ownership"]) + "\n\n"
        + status_section(result, years, twice) + "\n\n"
        + older_report_section(result, notes) + "\n\n"
        + history_section(result, years, needed) + "\n\n"
        + cap_section(result, years, cap_years) + "\n\n"
        + unused_section(unused), encoding="utf-8")
    print("\n".join(f"Missing interest in the {year} file is estimated at {note}." for year, note in sorted(notes.items(), reverse=True)))
    print(f"Missing loan principal is {principal_note}.")
    print(f"{len(unused)} hand-checked entries in config.yaml fit no hospital (last section of the summary).")
    print(f"{len(result)} hospitals in scope, judged on their report in: "
          + ", ".join(f"{year} ({n:,})" for year, n in result["report_year"].value_counts().sort_index(ascending=False).items())
          + f". {int((result['usable_years'] >= needed).sum())} have {needed} usable years, and "
          f"{int(result['older_report'].isin([fallback.USED, fallback.ADDED]).sum())} use an older report. Wrote tables 'metrics' and "
          "'metrics_history', reports/phase2_metrics.csv and reports/phase2_summary.md")


if __name__ == "__main__":
    main()
