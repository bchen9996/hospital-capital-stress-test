"""Run Phase 2: compute financial metrics for in-scope hospitals.

Usage:  python scripts/phase2.py      (run scripts/phase1.py first)
"""

import sys
from pathlib import Path

import duckdb
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hcap import certification as cert  # noqa: E402
from hcap import fallback  # noqa: E402
from hcap import history as hist  # noqa: E402
from hcap import ingest, other_income, ownership, prepare, states, stress, systems  # noqa: E402
from hcap.config import load_config  # noqa: E402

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
    return (f"## Years whose revenue and expenses do not fit\n\nRevenue / expenses is more than {m['spike_ratio']} times every other "
            f"year's and above {m['spike_min_ratio']}. That year's patient revenue and net income are treated as "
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
            rejected: pd.DataFrame, interest_note: str, principal_note: str, m: dict) -> str:
    """Markdown summary: coverage and spread of each metric, systems, states, and flag counts.

    `shared` lists the groups of hospitals that filed one balance sheet, and `added` the system members found
    from ownership records or by hand. `rejected` lists the hospitals whose home office is not a parent.
    `interest_note` says which rate estimated missing interest, and where it came from; `principal_note`
    says how missing loan principal was estimated (from principal_share).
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
        + f"\n\nEstimated interest = long-term debt x {interest_note}.",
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
            m["shared_balance_sheet_rounding"])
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


def without_replaced_numbers(hospitals: pd.DataFrame, replaced: dict[str, str], scope: dict
                             ) -> tuple[pd.DataFrame, dict[str, str]]:
    """The latest year's reports without those filed under an old Medicare number, where the hospital also has a
    usable report under its new one. Returns (reports, old number -> new number for the ones dropped)."""
    usable = prepare.select_reports(hospitals, scope["min_period_days"])
    twice = cert.counted_twice(usable.loc[usable["ccn_facility_type"].isin(scope["facility_types"]), "ccn"], replaced)
    return hospitals[~hospitals["ccn"].isin(list(twice))].reset_index(drop=True), twice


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
    """Markdown: hospitals whose Medicare number has ended, double counts dropped, and earlier years connected."""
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
        "### Reports under both numbers: only the new one kept\n\n" + text(dropped),
        "### Earlier years filed under an old number\n\n" + text(connected.reset_index()),
    ])


def source_counts(result: pd.DataFrame) -> pd.DataFrame:
    """Hospitals by how their health system is known."""
    return (result["system_source"].fillna("(independent)").value_counts()
            .rename_axis("system known from").reset_index(name="hospitals"))


def interest_rate(selected: pd.DataFrame, m: dict) -> tuple[float | None, str]:
    """The rate that estimates missing interest, from this year's national frame, and where it came from."""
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


def earlier_years(cleaned: dict[int, pd.DataFrame], m: dict, share: float | None
                  ) -> tuple[dict[int, pd.DataFrame], dict[int, str]]:
    """Each earlier year's cleaned reports, measured by the same rules as the latest, with its own interest rate.

    Returns (metrics per year, the interest-rate note for each year).
    """
    frames, notes = {}, {}
    for year, selected in cleaned.items():
        rate, notes[year] = interest_rate(selected, m)
        frames[year] = year_metrics(selected, m, rate, share)
    return frames, notes


def years_back(cleaned: dict[int, pd.DataFrame], latest_year: int, cfg: dict) -> list[int]:
    """The earlier file years that may stand in for the latest one, newest first (see `older_report` in config)."""
    return sorted((y for y in cleaned if latest_year - cfg["max_years_back"] <= y < latest_year), reverse=True)


def find_missing(cleaned: dict[int, pd.DataFrame], selected: pd.DataFrame, filed: set[str], status: pd.DataFrame,
                 replaced: dict[str, str], latest_year: int, cfg: dict) -> pd.DataFrame:
    """Operating hospitals with no usable-length report in the latest year, from their newest older report.

    Adds `file_year`. Their balance sheets are not compared with the latest year's.
    """
    found = [cleaned[latest_year - 1].iloc[:0]] if latest_year - 1 in cleaned else []
    present = set(selected["ccn"])
    for year in years_back(cleaned, latest_year, cfg) if cfg["add_missing_hospitals"] else []:
        found.append(fallback.missing_hospitals(cleaned[year], present, filed, status, replaced, latest_year))
        present |= set(found[-1]["ccn"])
    if not found:
        return selected.iloc[:0].assign(file_year=[])
    return pd.concat(found, ignore_index=True).assign(balance_sheet_group=pd.NA)


def short_reports(hospitals: pd.DataFrame, missing: pd.DataFrame, scope: dict, m: dict, rate: float | None,
                  share: float | None) -> pd.DataFrame:
    """Metrics from the latest-year reports of find_missing's hospitals, which are too short to use. For the notes only."""
    reports = clean_year(hospitals[hospitals["ccn"].isin(missing["ccn"])], {**scope, "min_period_days": 1}, m)
    return year_metrics(reports.assign(income_statement_unusable=False), m, rate, share)


def missing_notes(missing: pd.DataFrame, short: pd.DataFrame, not_members: dict[str, str], latest_year: int
                  ) -> dict[str, str]:
    """The note for each hospital from find_missing. `not_members` (config) says which ones were sold since."""
    sold = {ccn: reason for ccn, reason in not_members.items() if "sold it to" in reason}
    return {row["ccn"]: fallback.added_note(row, fallback.why_missing(row["ccn"], row["fy_end"], short, latest_year),
                                            sold.get(row["ccn"]))
            for _, row in missing.iterrows()}


def append_missing(selected: pd.DataFrame, missing: pd.DataFrame) -> pd.DataFrame:
    """The latest year's reports with find_missing's below them."""
    if missing.empty:
        return selected.reindex(columns=[*selected.columns, *missing.columns.difference(selected.columns)])
    return pd.concat([selected, missing.dropna(axis=1, how="all")], ignore_index=True)


def with_missing(result: pd.DataFrame, missing: pd.DataFrame, metrics: dict[int, pd.DataFrame],
                 notes: dict[str, str]) -> pd.DataFrame:
    """Add find_missing's hospitals to the latest year's metrics. `missing` has been through with_systems."""
    for year, group in missing.groupby("file_year"):
        older = fallback.unmarked(metrics[year].reindex(columns=OUTPUT), int(year))
        rows = fallback.older_rows(older, group, group["ccn"].tolist())
        result = pd.concat([result, fallback.mark(rows, notes, fallback.ADDED, int(year))], ignore_index=True)
    return result


def stress_tested(df: pd.DataFrame, cfg: dict) -> pd.DataFrame:
    """The stress test's columns, to see which hospitals have every input it needs. The cap on non-operating income
    is left out because it never decides whether there is a figure."""
    st = cfg["stress"]
    scenarios = {name: stress.Scenario(**shocks) for name, shocks in st["scenarios"].items()}
    return stress.run(df.assign(recurring_ebida=df["ebida"]), scenarios, st["target_dscr"], st["variable_cost_share"], {})


def with_older_reports(result: pd.DataFrame, metrics: dict[int, pd.DataFrame], closed: set[str], latest_year: int,
                       cfg: dict) -> pd.DataFrame:
    """Use an older report for hospitals whose latest one cannot be stress-tested, and note who was held back.

    `metrics` is every earlier year's, from earlier_years. `closed` hospitals get no match, so theirs are left alone.
    """
    rules = cfg["older_report"]
    if not rules["use_when_latest_unusable"]:
        return result
    latest = stress_tested(result, cfg).set_index("ccn", drop=False)
    settled = closed | set(result.loc[result["older_report"].notna(), "ccn"])
    lowest_since = latest["operating_margin"]
    for year in years_back(metrics, latest_year, rules):
        reports = stress_tested(metrics[year], cfg).set_index("ccn", drop=False)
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
        older = fallback.unmarked(metrics[year].reindex(columns=OUTPUT), year)
        result = fallback.mark(fallback.swap(result, older, list(used)), used, fallback.USED, year)
        result = fallback.mark(result, stopped, fallback.HELD_BACK)
        settled |= set(found.index)
    return result


def older_report_section(result: pd.DataFrame, latest_year: int) -> str:
    """Markdown: hospitals whose figures come from an older report, and those a safeguard held back."""
    text = lambda kind: (lambda t: t.to_markdown(index=False) if len(t) else "_None._")(fallback.table(result, kind))  # noqa: E731
    count = lambda kind: int((result["older_report"] == kind).sum())  # noqa: E731
    return "\n\n".join([
        f"## Figures from an older report\n\nHospitals whose {latest_year} report cannot be used (see `older_report` in "
        "config.yaml). Every figure for them in this report, except the multi-year ones, is from the older report.",
        f"### Latest report could not be stress-tested ({count(fallback.USED)})\n\n" + text(fallback.USED),
        f"### Added: no usable-length report in the latest file ({count(fallback.ADDED)})\n\n" + text(fallback.ADDED),
        f"### Held back by a safeguard: still cannot be assessed ({count(fallback.HELD_BACK)})\n\n"
        + text(fallback.HELD_BACK),
    ])


def history_section(result: pd.DataFrame, years: pd.DataFrame, notes: dict[int, str], needed: int) -> str:
    """Markdown: interest rate per year, coverage and medians per year, usable years, margin trend."""
    first, last = int(years["file_year"].min()), int(years["file_year"].max())
    usable = result["usable_years"].value_counts().sort_index(ascending=False)
    usable = usable.rename_axis("usable years").reset_index(name="hospitals")
    rates = "\n".join(f"- {year}: {note}" for year, note in sorted(notes.items()))
    return "\n\n".join([
        f"## Multi-year figures (for HUD Section 242's {needed}-year test)\n\n"
        "Each earlier CMS file is cleaned by the same rules as the latest. A year is usable when both its "
        "operating margin and its debt service coverage can be calculated. These figures feed only the "
        "HUD/bank rung, the cap on non-operating income (last section), the share that estimates loan "
        "principal, the check for years whose revenue and expenses do not fit, and the hospitals listed above whose "
        "latest report cannot be used; everything else uses the latest year.\n\nEstimated interest rate, by file year:\n\n" + rates,
        "### By file year\n\n" + hist.year_table(years).to_markdown(index=False),
        "### Usable years per hospital\n\nFewer than "
        f"{needed}: the HUD/bank rung applies HUD's floors to one year alone, the latest that can be used.\n\n" + usable.to_markdown(index=False),
        f"### Operating margin, {first} vs. {last}\n\n" + hist.margin_trend(years, first, last).to_markdown(index=False),
    ])


def cap_section(result: pd.DataFrame, years: pd.DataFrame, average_years: int) -> str:
    """Markdown: non-operating income by year, and how much of the latest year's headroom leaves out."""
    if not average_years:
        return "## Non-operating income in headroom\n\nNot capped: `stress.non_operating_income_average_years` is 0."
    averaged = result.loc[result["average_non_operating_income"].notna(), "ccn"]
    by_year = years[years["ccn"].isin(averaged)].groupby("file_year")["other_income_non_operating"].sum() / 1e9
    capped = result["excess_non_operating_income"] > 0
    uncapped = result["average_non_operating_income"].isna()
    return "\n\n".join([
        "## Non-operating income in headroom\n\nGifts, investments and similar income count toward headroom only up "
        f"to the hospital's own {average_years}-year average. EBIDA and HUD's tests are not affected.",
        by_year.round(1).rename("$ billions, hospitals with every year").rename_axis("file year").reset_index()
        .to_markdown(index=False),
        f"- {int(capped.sum()):,} hospitals are capped; ${result['excess_non_operating_income'].sum() / 1e9:.1f}B "
        f"is left out.\n- {int(uncapped.sum()):,} have no {average_years}-year average, so they are not capped.",
    ])


def main() -> None:
    cfg = load_config()
    data, scope, m, ended = cfg["data"], cfg["scope"], cfg["metrics"], cfg["medicare_status"]
    latest_year, needed = data["cost_report_year"], cfg["capital_ladder"]["hud_bank"]["years"]
    with duckdb.connect(str(ROOT / data["db_path"]), read_only=True) as con:
        hospitals = con.execute("SELECT * FROM hospitals").df()
        history = con.execute("SELECT * FROM hospitals_history").df()
        owners = con.execute("SELECT * FROM hospital_owners").df()
        enrolled = con.execute("SELECT * FROM enrolled_as").df()
        status = con.execute("SELECT * FROM medicare_status").df()
        filed = set(con.execute("SELECT ccn FROM reports_filed").df()["ccn"]) | set(hospitals["ccn"])

    every_report = hospitals
    replaced, twice = cert.replacements(status, ended["changed_codes"], ended["replaced_by"] or {}), {}
    if ended["drop_replaced_numbers"]:
        hospitals, twice = without_replaced_numbers(hospitals, replaced, scope)
    selected = clean_year(hospitals, scope, m)
    cleaned = {int(year): clean_year(reports, scope, m) for year, reports in history.groupby("file_year")}
    missing = find_missing(cleaned, selected, filed, status, replaced, latest_year, cfg["older_report"])
    # Counted nationwide first, so the state filter below cannot hide a system's other hospitals.
    selected = with_systems(append_missing(selected, missing), cfg["systems"], owners)
    if ended["connect_earlier_years"]:
        cleaned = {year: cert.connect_years(reports, replaced, set(selected["ccn"])) for year, reports in cleaned.items()}
    # From here the hospitals with no latest report wait on their own, so they cannot move the latest year's rates.
    from_older = selected["ccn"].isin(missing["ccn"])
    missing, selected = selected[from_older], selected[~from_older].reset_index(drop=True)
    # Also nationwide, so a one-state run estimates interest with the same rate.
    rate, interest_note = interest_rate(selected, m)
    ratios = hist.revenue_to_expenses({**cleaned, latest_year: selected}, m["counted_other_income"],
                                      m["count_other_expenses"])
    spikes = hist.spike_years(ratios, m["spike_ratio"], m["spike_min_ratio"])
    cleaned = hist.drop_spikes({**cleaned, latest_year: selected}, spikes)
    share, principal_note = principal_share(cleaned, m)
    selected = cleaned.pop(latest_year)
    chosen_states = states.resolve_states(cfg["states"])
    selected = selected[selected["state"].isin(chosen_states)].reset_index(drop=True)
    result = fallback.unmarked(year_metrics(selected, m, rate, share)[OUTPUT], latest_year)

    earlier, notes = earlier_years(cleaned, m, share)
    years = pd.concat([hist.yearly_figures(result, latest_year),
                       *[hist.yearly_figures(df, year) for year, df in earlier.items()]], ignore_index=True)
    missing = missing[missing["state"].isin(chosen_states)]
    short = short_reports(every_report, missing, scope, m, rate, share)
    result = with_missing(result, missing, earlier,
                          missing_notes(missing, short, cfg["systems"]["not_members"] or {}, latest_year))
    closed = set(status.loc[status["status_code"].isin(ended["closed_codes"]), "ccn"]) if ended["no_match_when_closed"] else set()
    result = with_older_reports(result, earlier, closed, latest_year, cfg)
    years = years[years["ccn"].isin(result["ccn"])].reset_index(drop=True)
    result = result.merge(hist.multi_year_summary(years, latest_year, needed), on="ccn", how="left")
    result["usable_years"] = result["usable_years"].fillna(0).astype(int)
    result["coverage_from_totals"] = result["coverage_from_totals"].eq(True)  # False where there is no average
    cap_years = cfg["stress"]["non_operating_income_average_years"]
    average = hist.average_non_operating_income(years, latest_year, cap_years) if cap_years else None
    result = prepare.cap_non_operating_income(result, average, cap_years)
    result = with_medicare_status(result, status, ended)
    result = ownership.add_owner(result, enrolled, cfg["ownership"])

    ingest.write_duckdb(ROOT / data["db_path"], {"metrics": result, "metrics_history": years})
    report_dir = ROOT / data["report_dir"]
    result.merge(hist.wide_columns(years), on="ccn", how="left").to_csv(report_dir / "phase2_metrics.csv", index=False)
    (report_dir / "phase2_summary.md").write_text(
        summary(result, systems.review_table(result), systems.shared_balance_sheet_table(selected),
                systems.added_members_table(result),
                systems.rejected_members_table(result, cfg["systems"]["not_members"]),
                interest_note, principal_note, m) + "\n\n"
        + spike_section(ratios, spikes, hist.sudden_drops(ratios.mask(spikes), m["spike_ratio"]), result, m) + "\n\n"
        + owner_section(result, enrolled, cfg["ownership"]) + "\n\n"
        + status_section(result, years, twice) + "\n\n"
        + older_report_section(result, latest_year) + "\n\n"
        + history_section(result, years, {**notes, latest_year: interest_note}, needed) + "\n\n"
        + cap_section(result, years, cap_years), encoding="utf-8")
    print(f"Estimated interest uses {interest_note}.")
    print(f"Missing loan principal is {principal_note}.")
    print(f"{len(hospitals)} reports -> {len(result)} hospitals in scope; "
          f"{int((result['usable_years'] >= needed).sum())} have {needed} usable years, and "
          f"{int(result['older_report'].isin([fallback.USED, fallback.ADDED]).sum())} use an older report. Wrote tables 'metrics' and "
          "'metrics_history', reports/phase2_metrics.csv and reports/phase2_summary.md")


if __name__ == "__main__":
    main()
