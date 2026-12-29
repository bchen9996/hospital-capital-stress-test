"""Phase 5 dashboard.

Run:  streamlit run app.py      (after scripts/phase1.py ... phase4.py have built the database)
"""

import sys
from pathlib import Path

import duckdb
import folium
import pandas as pd
import streamlit as st
from streamlit_folium import st_folium

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))

from hcap import dashboard as dash  # noqa: E402
from hcap import matcher, states  # noqa: E402
from hcap.config import load_config  # noqa: E402
from hcap.history import recent  # noqa: E402

LOCATION = ["ccn", "latitude", "longitude", "geocoded", "geocode_source", "tract_geoid", "nmtc_eligible",
            "town_name", "town_population", "town_source"]


@st.cache_data
def load_base(db_path: str) -> pd.DataFrame:
    """Phase 2 metrics plus Phase 4 location facts: the inputs the sliders recompute from."""
    with duckdb.connect(db_path, read_only=True) as con:
        metrics = con.execute("SELECT * FROM metrics").df()
        location = con.execute(f"SELECT {', '.join(LOCATION)} FROM matches").df()
    return metrics.merge(location, on="ccn")


@st.cache_data
def load_history(db_path: str) -> pd.DataFrame:
    """Each hospital's figures for every year of cost reports (Phase 2 table `metrics_history`)."""
    with duckdb.connect(db_path, read_only=True) as con:
        return con.execute("SELECT * FROM metrics_history").df()


def sidebar_state(available: list[str], default: str) -> str:
    """State picker. Changing state clears the selected hospital, which belongs to the old state."""
    codes = sorted(available, key=lambda c: states.name(c) or c)
    chosen = st.sidebar.selectbox("State", codes, index=codes.index(default) if default in codes else 0,
                                  format_func=lambda c: states.name(c) or c, key="state")
    if st.session_state.get("state_shown") != chosen:
        st.session_state["state_shown"] = chosen
        for key in ("selected", "last_click"):
            st.session_state.pop(key, None)
    return chosen


def sidebar_sliders(cfg: dict) -> dict[str, float]:
    """Scenario assumption sliders. Starting values and ranges come from config.yaml."""
    st.sidebar.header("Scenario assumptions")
    st.sidebar.caption("Move a slider and every number, colour and match on the page is recalculated.")
    ranges, defaults = cfg["dashboard"]["sliders"], cfg["stress"]
    combined = defaults["scenarios"]["combined"]
    start = {"target_dscr": defaults["target_dscr"], "variable_cost_share": defaults["variable_cost_share"], **combined}
    labels = {
        "target_dscr": ("Target debt service coverage (x)", "%.2f"),
        "medicaid_cut": ("Medicaid revenue cut", "%.2f"),
        "volume_drop": ("Patient volume drop", "%.2f"),
        "labor_increase": ("Salary increase", "%.2f"),
        "variable_cost_share": ("Share of costs that fall with volume", "%.2f"),
    }
    values = {}
    for key, (label, fmt) in labels.items():
        low, high, step = ranges[key]
        values[key] = st.sidebar.slider(label, float(low), float(high), float(start[key]), float(step), format=fmt)
    st.sidebar.caption("Fractions: 0.10 means 10%.")
    return values


def draw_map(hospitals: pd.DataFrame, cfg: dict, state: str) -> str | None:
    """Folium map coloured by stressed headroom. Returns the label of the hospital clicked, if any."""
    bands = cfg["dashboard"]["headroom_margin_bands"]
    fmap = folium.Map(tiles="OpenStreetMap")
    bounds = dash.map_bounds(hospitals)
    if bounds:
        fmap.fit_bounds(bounds)
    for _, row in hospitals[hospitals["latitude"].notna()].iterrows():
        system = "" if pd.isna(row["system_name"]) else f"<br>System: {row['system_name']}"
        folium.CircleMarker(
            location=[row["latitude"], row["longitude"]], radius=8,
            weight=3 if row["system_member"] else 2, color=dash.ring_color(row["system_member"]),
            fill=True, fill_color=dash.dot_color(row, bands), fill_opacity=0.95,
            tooltip=row["label"],
            popup=folium.Popup(
                f"<b>{row['label']}</b>{system}<br>Stressed headroom: {dash.fmt_money(row['headroom_stressed'])} a year"
                f"<br>Primary match: {row['primary_label']}", max_width=320),
        ).add_to(fmap)
    chips = [*zip(dash.BAND_COLORS, dash.band_labels(bands)), (dash.NO_DATA_COLOR, "cannot assess, or closed")]
    legend = " &nbsp; ".join(
        f"<span style='display:inline-block;width:12px;height:12px;border-radius:50%;background:{c};"
        f"margin-right:4px;vertical-align:middle'></span>{text}" for c, text in chips)
    ring = (f"<span style='display:inline-block;width:10px;height:10px;border-radius:50%;"
            f"border:3px solid {dash.SYSTEM_RING};margin-right:4px;vertical-align:middle'></span>")
    st.markdown(f"<div style='font-size:0.85rem'>Stressed headroom as a share of patient revenue: &nbsp; {legend}"
                f" &nbsp;&nbsp;|&nbsp;&nbsp; {ring}dark ring = part of a health system</div>",
                unsafe_allow_html=True)
    out = st_folium(fmap, height=520, use_container_width=True, returned_objects=["last_object_clicked"],
                    key=f"map_{state}")
    return dash.nearest_label(hospitals, (out or {}).get("last_object_clicked"))


def show_history(row: pd.Series, history: pd.DataFrame, cfg: dict) -> None:
    """The hospital's operating margin and debt coverage in its most recent years of cost reports."""
    years = recent(history[history["ccn"] == row["ccn"]], cfg["capital_ladder"]["hud_bank"]["years"])
    st.markdown("**Last three years of cost reports**")
    if years.empty:
        st.write("No cost reports from earlier years.")
    else:
        st.dataframe(dash.history_table(years), hide_index=True, use_container_width=True)
        if note := dash.unusable_years_note(years):
            st.write(note)
        if note := dash.old_number_note(years):
            st.write(note)
    if matcher.is_closed(row):
        return
    st.caption(dash.hud_summary(row, cfg["capital_ladder"]) + " The other years feed only the HUD/bank rung, "
               "the average that caps non-operating income, the national share that estimates loan principal and the "
               "check for years whose revenue and expenses do not fit.")


def show_hospital(row: pd.Series, details: pd.DataFrame, history: pd.DataFrame, cfg: dict) -> None:
    """Metrics, scenario results and capital matches for one hospital."""
    st.subheader(row["label"])
    stars = "no star rating" if pd.isna(row["star_rating"]) else f"{row['star_rating']:.0f} of 5 stars"
    population = "" if pd.isna(row["town_population"]) else f" (population {row['town_population']:,.0f})"
    system = "independent" if pd.isna(row["system_name"]) else f"part of {row['system_name']}"
    st.caption(f"{row['hospital_type'] or row['ccn_facility_type']} · {row['town_name']}{population} · {system} · "
               f"{stars} · fiscal year ending {pd.Timestamp(row['fy_end']):%b %Y}")
    if row["flags"]:
        st.caption(f"Data caveats: {row['flags']}")
    if dash.status_notice(row):
        st.warning(dash.status_notice(row))
    if dash.older_report_notice(row):
        st.warning(dash.older_report_notice(row))

    ranges = cfg["dashboard"]["meaningful_ranges"]
    tiles = [
        ("Operating margin", dash.fmt_pct(dash.in_range(row, "operating_margin", ranges))),
        ("EBIDA", dash.fmt_money(row["ebida"])),
        ("Days cash on hand", dash.fmt_number(dash.in_range(row, "days_cash_on_hand", ranges))),
        ("Average age of plant", dash.fmt_number(dash.in_range(row, "avg_age_of_plant", ranges), " yrs")),
        ("Debt / capitalization", dash.fmt_pct(dash.in_range(row, "debt_to_capitalization", ranges))),
        ("Debt service (approx.)", dash.fmt_money(row["existing_debt_service"])),
        ("Medicaid share of days", dash.fmt_pct(row["medicaid_share_days"])),
        ("Medicare share of days", dash.fmt_pct(row["medicare_share_days"])),
    ]
    for start in (0, 4):
        for column, (name, value) in zip(st.columns(4), tiles[start:start + 4]):
            column.metric(name, value)
    if dash.principal_note(row):
        st.caption(dash.plain_dollars(dash.principal_note(row)))
    show_history(row, history, cfg)
    in_system = row["primary_match"] == matcher.SYSTEM_LEVEL
    if in_system:
        st.caption(dash.system_books_note(row))

    left, right = st.columns(2)
    with left:
        st.markdown("**Stress test**")
        if pd.isna(row["headroom_stressed"]):
            st.write(dash.missing_inputs_note(row))
        else:
            if dash.cash_flow_note(row):
                st.caption(dash.plain_dollars(dash.cash_flow_note(row)))
            st.dataframe(dash.scenario_table(row), hide_index=True, use_container_width=True)
            could = "could have carried on these past figures" if matcher.is_closed(row) else "could carry"
            st.caption(f"Headroom is the extra annual debt or rent payment the hospital {could}. "
                       f"Stressed headroom (the lowest): {dash.fmt_money(row['headroom_stressed'])} a year.")
            if not matcher.is_closed(row):
                st.markdown("**What that payment could borrow**")
                st.dataframe(dash.principal_table(row, cfg["capital_types"]), hide_index=True, use_container_width=True)
    with right:
        st.markdown("**Capital match**")
        st.info(f"**Primary: {row['primary_label']}**\n\n{dash.plain_dollars(row['primary_reason'])}")
        if in_system:
            with st.container(border=True):
                st.markdown(f"**If it stood alone: {row['standalone_label']}**  \n"
                            f"{dash.plain_dollars(row['standalone_reason'])}")
        mine = details[details["ccn"] == row["ccn"]].set_index("rung")
        shown = {row["primary_match"], row["standalone_match"]}
        prefix = "Also fits on its own figures" if in_system else "Alternate"
        for rung in [r for r in reversed(list(matcher.LADDER)) if r in mine.index and r not in shown]:
            if mine.loc[rung, "qualifies"] is True or mine.loc[rung, "qualifies"] == True:  # noqa: E712
                st.success(f"**{prefix}: {mine.loc[rung, 'label']}**\n\n"
                           f"{dash.plain_dollars(mine.loc[rung, 'reason'])}")
        if row["sale_leaseback_warning"]:
            st.warning(row["sale_leaseback_warning"])
        if dash.owner_note(row, cfg["capital_ladder"]):
            st.caption(dash.owner_note(row, cfg["capital_ladder"]))
        with st.expander("Why each rung of the ladder does or does not fit"):
            if mine.empty:
                st.write("No rung was tested because this hospital closed, merged or left Medicare."
                         if matcher.is_closed(row) else
                         "No rung was tested because headroom could not be calculated.")
            for rung, item in mine.iterrows():
                mark = {True: "✅ Fits", False: "❌ Does not fit"}.get(item["qualifies"], "❔ Unknown")
                st.markdown(f"**{item['label']}** — {mark}  \n{dash.plain_dollars(item['reason'])}")
                if rung == "sale_leaseback":
                    st.caption(matcher.SALE_LEASEBACK_WARNING)
        st.caption("Each rung is a screen, not an eligibility decision. Thresholds, rates and terms are set in "
                   "config.yaml, each labelled as sourced (with its source and date) or a placeholder; the "
                   "README's 'Where the numbers come from' table lists them all.")


def main() -> None:
    st.set_page_config(page_title="Hospital capital stress test", layout="wide")
    cfg = load_config()
    db_path = ROOT / cfg["data"]["db_path"]
    if not db_path.exists():
        st.error("No database found. Run scripts/phase1.py through scripts/phase4.py first.")
        st.stop()

    base = load_base(str(db_path))
    state = sidebar_state(base["state"].dropna().unique().tolist(), cfg["dashboard"]["default_state"])
    s = sidebar_sliders(cfg)
    # Only the chosen state is recalculated, so slider moves stay quick even for Texas.
    hospitals, details = dash.recompute(
        base[base["state"] == state].reset_index(drop=True),
        dash.build_scenarios(s["medicaid_cut"], s["volume_drop"], s["labor_increase"]),
        s["target_dscr"], s["variable_cost_share"], cfg["capital_types"], cfg["capital_ladder"])
    hospitals = hospitals.sort_values("label").reset_index(drop=True)

    st.title(f"Hospital capital stress test: {states.name(state) or state}")
    counts = dash.headline_counts(hospitals)
    for column, (name, value) in zip(st.columns(len(counts)), counts.items()):
        column.metric(name, value)

    clicked = draw_map(hospitals, cfg, state)
    off_map = int(hospitals["latitude"].isna().sum())
    if off_map:
        st.caption(f"{off_map} hospital(s) could not be located and are not on the map; they are in the list below.")
    if clicked and clicked != st.session_state.get("last_click") and clicked in set(hospitals["label"]):
        st.session_state["last_click"] = clicked
        st.session_state["selected"] = clicked

    st.selectbox("Hospital (or click a dot on the map)", hospitals["label"], key="selected")
    show_hospital(hospitals.set_index("label").reset_index().query("label == @st.session_state.selected").iloc[0],
                  details, load_history(str(db_path)), cfg)

    st.subheader("All hospitals")
    st.caption("Click a column heading to sort.")
    table = dash.export_table(hospitals)
    st.dataframe(table, hide_index=True, use_container_width=True, column_config={
        "Operating margin": st.column_config.NumberColumn(format="percent"),
        "Debt / capitalization": st.column_config.NumberColumn(format="percent"),
        "Medicaid share of days": st.column_config.NumberColumn(format="percent"),
        "Medicare share of days": st.column_config.NumberColumn(format="percent"),
        "Stressed headroom / revenue": st.column_config.NumberColumn(format="percent"),
        "Days cash": st.column_config.NumberColumn(format="%.0f"),
        "Age of plant (yrs)": st.column_config.NumberColumn(format="%.1f"),
        "EBIDA ($)": st.column_config.NumberColumn(format="dollar"),
        "EBIDA used for headroom ($)": st.column_config.NumberColumn(format="dollar"),
        "Existing debt service ($)": st.column_config.NumberColumn(format="dollar"),
        "Baseline headroom ($)": st.column_config.NumberColumn(format="dollar"),
        "Stressed headroom ($)": st.column_config.NumberColumn(format="dollar"),
    })
    st.download_button("Download table as CSV", table.to_csv(index=False).encode("utf-8"),
                       file_name=f"hospital_capital_matches_{state}.csv", mime="text/csv")

    st.divider()
    st.caption(dash.DISCLAIMER)


main()
