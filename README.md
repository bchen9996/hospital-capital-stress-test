# Hospital capital stress test

Screens each hospital's finances from public CMS data, estimates how much new annual
debt or rent payment it could carry, reruns that under stress, and matches it to a rung
on a capital ladder. Built in phases. All five phases are built: data ingestion, financial
metrics, stress test, capital matcher and dashboard. It covers short-term acute and critical
access hospitals in all 50 states and DC. It started as a Missouri pilot, and Missouri is
still used as the worked example below.

Puerto Rico (50 hospitals) and Guam, the U.S. Virgin Islands and the Northern Mariana Islands
(5) are left out: the Census town population file does not cover Puerto Rico, and the Census
geocoder does not cover the island areas. To run a subset, set `states:` in `config.yaml` to a
list such as `[MO, KS]`.

Screening and educational tool only. Not financial, investment, or municipal advisory advice.
Based on public data that may be 1-2 years old.

## Run it

```bash
pip install -r requirements.txt
python scripts/phase1.py     # downloads CMS files, builds data/hospitals.duckdb, writes the quality report
python scripts/phase2.py     # computes metrics; writes reports/phase2_metrics.csv and phase2_summary.md
python scripts/phase3.py     # headroom, stress scenarios, affordable principal
python scripts/phase4.py     # geocodes addresses (Census Bureau, then OpenStreetMap), matches hospitals to the capital ladder
streamlit run app.py         # the dashboard
pytest
```

The first `phase4.py` run geocodes about 4,400 addresses, which takes roughly an hour. It saves
progress every 25 hospitals to `data/geo_cache.csv`, so it can be stopped and restarted, and
later runs make no geocoding calls.

**If a download or geocoding call fails with `CERTIFICATE_VERIFY_FAILED`,** antivirus software
(Avast, for example) is inspecting HTTPS traffic with its own certificate, which Windows trusts
but Python does not. Run `pip install pip-system-certs` in the same environment so Python uses
the Windows certificate store. Do not turn certificate checking off.
## Layout

| Path | What it is |
|---|---|
| `config.yaml` | Every data source, threshold, rate and scenario assumption |
| `src/hcap/columns.py` | CMS column names as verified in the downloaded files, mapped to short names |
| `src/hcap/ingest.py` | Download, join, write DuckDB (every state) |
| `src/hcap/states.py` | The 50 states and DC: postal code, FIPS code, name |
| `src/hcap/systems.py` | Health-system membership from the home office on Worksheet S-2 |
| `src/hcap/geo.py` | Geocoding, town population, NMTC tracts |
| `src/hcap/hcris.py` | Read interest and accumulated depreciation from raw HCRIS |
| `src/hcap/quality.py` | Data quality checks (report only; nothing is corrected) |
| `scripts/phase1.py` | Runs Phase 1 end to end |
| `reports/phase1_data_quality.md` | The data quality report |
| `data/hospitals.duckdb` | Tables `cost_report_raw`, `hgi_raw`, `hospitals` (all states, joined), then `metrics`, `stress`, `matches`, `match_details` |

## Data sources

- **CMS Hospital Provider Cost Report, 2024 file** (data.cms.gov). A CMS-curated extract of
  117 fields from Form CMS-2552-10. The "2024" file holds reports whose fiscal year *begins*
  in federal fiscal year 2024 (October 2023 to September 2024), so year-ends run from
  mid-2024 to August 2025.
- **CMS Hospital General Information** (Care Compare): hospital type, ownership, star rating, address.

Joined on CCN (the 6-digit CMS Certification Number).

- **Raw HCRIS, federal FY 2024** (`HOSP10FY2024.ZIP`, downloads.cms.gov): the full cost report,
  one row per cell. Used only for fields the extract leaves out. Matched on CCN + reporting
  period, not record number, because 1,768 of the 6,109 reports were amended or settled
  between the two CMS snapshots and carry a new record number in HCRIS.

## Fields pulled from raw HCRIS

| Field | Cells | Coverage (of 6,109 reports, all facility types) |
|---|---|---|
| `accumulated_depreciation` | Worksheet G lines 14, 16, 18, 20, 22, 24, 26, 28, all fund columns, sign flipped | 5,602 |
| `interest_ws_a` | Worksheet A line 113 "Interest expense", column 2 (as booked) | 2,235 |
| `interest_a7_booked` | A-7 Part II line 3 column 11 (capital interest booked in the capital cost centres) | 630 |
| `interest_a7_allowable` | A-7 Part III line 3 column 11 (after reclassifications and Medicare adjustments; can be negative) | 3,038 |
| `related_org_or_home_office`, `home_office_chain`, `home_office_name` | Worksheet S-2 Part I line 140 columns 1–2 and line 141 column 1 (text cells, from the alpha file) | 6,028 answered; 4,026 name a home office; 3,784 give its chain number |

How the cells were verified: five cells that exist in both sources (cash, total fixed assets,
depreciation, net income, net patient revenue) agree exactly on every same-version report, the
alpha file labels Worksheet A line 113 "INTEREST EXPENSE", and gross fixed assets minus
accumulated depreciation equals Worksheet G line 30 for every report.

## Known gaps

- **Interest expense has no single clean source.** Which of the three measures to use (or how
  to combine them) is an open methodology decision. Hospitals owned by health systems often
  carry debt and interest at the parent, so their cost report shows little or none.
- **Current portion of long-term debt is not a line on the form.** The nearest proxy is
  Worksheet G line 40, "Notes and loans payable (short term)", which is in the extract.
- No values are guessed for either.

## Metrics (Phase 2)

Formulas are in `src/hcap/metrics.py`; the rules that prepare their inputs are in
`src/hcap/prepare.py`. Every switch mentioned below is in `config.yaml`.

**Operating margin** = (operating revenue − operating expenses) / operating revenue.
How many cents of each revenue dollar are left after running the hospital. Operating revenue
is net patient revenue only by default, which makes hospitals that rely on tax support, grants
or 340B income look worse than they are. Set `operating_revenue_includes_other_income: true`
to add other income.

**EBIDA** = net income + interest expense + depreciation.
Roughly the cash the hospital generates in a year before paying lenders. It is the pool that
debt payments come out of.

**Days cash on hand** = (cash + short-term investments) / ((total expenses − depreciation) / 365).
How many days the hospital could keep paying its bills if revenue stopped. Hospitals owned by
a health system often sweep cash to the parent every night, so a near-zero figure for a system
hospital says little about the system's liquidity. Long-term investments are not counted.

**Average age of plant** = accumulated depreciation / annual depreciation expense, in years.
How run-down the buildings and equipment are. Higher means older and a bigger capital need.
Depreciation here is the capital-related figure from Worksheet A-7; where a hospital reports
very little of it, the result is implausibly high.

**Debt-to-capitalization** = long-term debt / (long-term debt + net assets).
How much of the hospital's long-term funding is borrowed. Long-term debt is mortgages +
notes + unsecured loans. It is left blank where any of those is negative (health-system intercompany
balances) or where debt plus net assets is not positive.

**Existing debt service** ≈ interest expense + current portion of long-term debt.
**This is an approximation.** The cost report has no principal-payment line and no
"current portion" line, so short-term notes and loans payable (Worksheet G line 40) stands in.
It can overstate (line 40 includes lines of credit) or understate (system-level debt).

**Medicaid share and Medicare share of days** = that payer's inpatient days / total inpatient days.
A stand-in for payer mix. These day counts are believed to exclude managed-care (HMO) days,
which would understate both shares, Medicaid especially. Not yet confirmed.

### Rules applied before the formulas

- **Scope:** short-term acute and critical access hospitals only (`scope.facility_types`): 4,444
  hospitals (3,075 short-term acute, 1,369 critical access) after the rules below.
- **One report per hospital:** the latest. Reports under 180 days are dropped.
- **Partial years:** revenue, expense and other flow amounts are scaled to 365 days.
- **Blanks:** a blank line counts as zero only if the hospital filed that statement.
- **Interest expense:** Worksheet A line 113 + A-7 Part II capital interest. If neither is
  reported, or the total is negative, the next two rules apply; if neither does, interest is
  left blank, and so are EBIDA, debt service and headroom.
- **Report version:** where raw HCRIS holds a newer version of a report than the public file,
  all overlapping fields come from HCRIS.

- **Zero interest:** a hospital that reports no interest and shows no debt on its balance
  sheet is assumed to pay none (`assume_zero_interest_when_no_debt`).
- **Estimated interest:** where interest is still missing but long-term debt is positive,
  interest = long-term debt × 5% (`estimated_interest_rate`, a **placeholder**). The estimate is
  treated like booked interest: it is assumed to sit inside the hospital's reported expenses, so
  EBIDA adds it back and debt service includes it. Turn off with `estimate_missing_interest_from_debt`.
  This covers 870 hospitals; 542 still have no usable interest figure.

Each hospital carries a `flags` column listing which of these caveats apply to it, and an
`interest_source` column: `booked`, `assumed zero`, `estimated` or `missing`.

### Health systems

Each cost report answers, on Worksheet S-2, whether the hospital has a home office, and gives
the home office's CMS **chain number** and its **name**. `src/hcap/systems.py` uses both:

1. **Grouping.** A hospital is grouped by a chain-number alias in `config.yaml`, else a name
   alias, else its chain number, else its cleaned home office name. The chain number does most
   of the work: it pulls spelling variants together (HCA's 152 hospitals file under several
   spellings of the name but one number). Letter O and I in a chain number are read as 0 and 1,
   because the same number is often typed both ways ("44H070" and "44HO70"); all 31 numbers this
   merges were checked by hand.
2. **Aliases** merge the regional home offices large systems file under (Mercy uses 10 numbers
   across Missouri, Arkansas, Oklahoma and Kansas). Name aliases are kept only for keywords that
   mean one system nationwide: "MERCY" alone would also catch Bon Secours Mercy Health,
   Mercyhealth (Rockford) and MercyOne, which are different systems.
3. **Membership.** A hospital is a **system member** when an alias covers it, or when at least two
   in-scope hospitals **nationwide** share its chain number or its home office name. The count is
   taken before the state filter, so a system with one hospital in the chosen states is still
   recognised. A hospital whose home office is only its own holding company counts as independent.
4. **Ignored names.** Some hospitals typed their Medicare contractor's name (Palmetto GBA, Novitas,
   WPS, First Coast, National Government Services) as the home office. Those names are treated
   as blank (`systems.ignore_names`).

2,738 of the 4,444 hospitals are system members. `reports/phase2_summary.md` lists the largest
40 systems and a **"systems to check"** table: every system whose hospitals file under more than
one chain number, which is where a wrong grouping would show up.

Known limits:
- System names are whatever the home office filed, so one parent can appear under regional
  names (CommonSpirit shows as "COMMONSPIRIT HEALTH FKA CHI", "DIGNITY HEALTH", "CATHOLIC HEALTH
  INITIATIVES" and "COMMONSPIRIT MOUNTAIN REGION"). Membership is unaffected.
- Two unrelated systems with the same name are counted together in the summary table (St. Luke's
  in Idaho and in Iowa; Baptist Health in Arkansas and in Alabama). Membership is unaffected.
- A few chain numbers are mistyped into another system's number (one Novant and one Adventist
  hospital file under Tenet's). They are still members, under the wrong name.
- Two aliases rest on facts outside the cost report and are commented in the config: Saint Luke's
  Health System is grouped with BJC (they combined in 2024), and "Southeast Hospital" is the home
  office of the two Mercy hospitals in Cape Girardeau and Dexter, Missouri.

**Missouri, as a check:** the national method gives the same 59 system members among Missouri's
99 hospitals as the earlier Missouri-only method (Mercy 15, BJC 14, SSM 7, HCA 5, CoxHealth 4,
Mosaic 3, Community Health Systems 3, two each for Citizens Memorial, Freeman, Prime and
University Health), and every financial figure is unchanged.

**Why it matters:** system hospitals' debt and interest often sit at the parent. Of the 2,234
system hospitals with a headroom figure, 634 show zero debt service of their own.

## Stress test (Phase 3)

Formulas are in `src/hcap/stress.py`. Every parameter is under `stress:` in `config.yaml`
and is an assumption to tune, not a forecast.

**Headroom** = (EBIDA / target DSCR) − existing debt service.
The extra annual debt or rent payment the hospital could take on and still keep EBIDA at
1.25 times its total payments. Negative means it is already below that cushion.

**Scenarios.** Each one recomputes EBIDA, then headroom. Debt service does not change.

| Scenario | What happens | Default |
|---|---|---|
| Medicaid cut | Medicaid net revenue falls; no expense falls with it | 10% |
| Volume drop | Net patient revenue falls; only the variable share of cash operating expenses falls with it | 10% drop, 40% variable |
| Labor shock | Salary expense rises | 5% |
| Combined | All three, compounding | as above |

- Medicaid revenue is the figure reported on Worksheet S-10 where it is positive and no larger
  than net patient revenue; otherwise Medicaid's share of inpatient days times net patient revenue.
- Cash operating expenses = operating expenses − depreciation − interest.
- Salaries are from Worksheet A and exclude benefits and contract labor, so the labor shock
  is on the light side.

**Stressed headroom** is the lowest of the baseline and the four scenarios.

**Affordable principal** converts stressed headroom to a loan amount for each capital type with
the level-payment annuity formula, principal = payment × (1 − (1 + r)^−n) / r. The rates and
terms under `capital_types:` are **placeholders**, not official program terms or market quotes.

## Capital ladder (Phase 4)

Rules are in `src/hcap/matcher.py`, one small function per rung. No machine learning.
**Every threshold under `capital_ladder:` in `config.yaml` is a placeholder invented for
screening. None is an official eligibility rule of any program, lender or investor.**

| Rung | Screening rule used here |
|---|---|
| System-level financing (not a rung) | The hospital is a system member. Its parent usually borrows for it, so the system's credit decides. Applied before the ladder; switch: `capital_ladder.system_members.primary_is_system_level`. |
| 1. Grants / affiliation / Rural Emergency Hospital conversion | Baseline headroom is negative. Also the fallback when headroom is positive but no other rung fits. |
| 2. USDA Community Facilities loan | Baseline headroom is not negative, and the town has 20,000 people or fewer |
| 3. CDFI / New Markets Tax Credits | Baseline headroom is not negative, and the census tract is on the CDFI Fund's NMTC low-income list |
| 4. HUD Section 242 / bank loan | Baseline headroom is at least 2% of patient revenue and stressed headroom stays above zero |
| 5. Tax-exempt municipal bonds | Stressed headroom is at least 3% of patient revenue and net patient revenue is at least $75M |
| 6. Sale-leaseback / REIT capital | Combined-scenario EBIDA covers existing debt service plus an estimated rent at least 2.0 times. Always shown with a warning; never the primary match. |

- **If it stood alone** (`standalone_match`) is the highest rung a hospital qualifies for on its
  own figures. For an independent hospital it is also the **primary match**. For a system member
  the primary match is system-level financing and the standalone result is kept for reference;
  its headroom is likely overstated, so read it as an upper bound.
- **Alternates** are the other rungs it qualifies for. Each rung, met or not, gets a
  plain-English reason in `match_details`.
- **Cannot assess:** hospitals with no baseline or no stressed headroom figure get no
  standalone match: 676 of 4,444 hospitals. 504 of them are system members, whose primary
  match is still system-level, which leaves 172 independent hospitals with no match at all.
- **Estimated rent** for rung 6 = 7.5% of the net book value of fixed assets. This is a
  construction of this tool, not how a real lease would be priced.

### Location data

- **Coordinates and census tract:** U.S. Census Bureau geocoder, from the street address.
  It places 3,950 of the 4,444 hospitals. The rest go to OpenStreetMap's geocoder, which
  finds 446; their tract then comes from a Census coordinate lookup. 48 hospitals are still
  unlocated, so their NMTC status is unknown and they are not on the map. Results are kept
  in `data/geo_cache.csv`.
- **Town population** comes from the Census Bureau's city and town file (April 2020 base).
  The first of these that applies is used:
  1. the incorporated city, town or village the address falls in (3,835 hospitals);
  2. the town or township it falls in, but only in the 12 states where towns and townships
     are real local governments: CT, ME, MA, MI, MN, NH, NJ, NY, PA, RI, VT, WI
     (`location.township_states`; 203 hospitals). Elsewhere a township is often only a
     survey area, so its population says little about the community;
  3. the mailing city's name, matched against towns in the same state only, so Springfield,
     Missouri is never given Springfield, Illinois' population (266 hospitals);
  4. otherwise unknown (140 hospitals), and the USDA rung reports that it cannot tell.
- **Unknown town population** is mostly hospitals in unincorporated communities. All 20
  Hawaii hospitals are unknown, because Hawaii has no incorporated towns. The others are
  mostly in California (19), Florida (16), Maryland (14), Arizona (13) and Virginia (9):
  places like Silver Spring MD, Arlington VA, Lehigh Acres FL, and Indian Health Service
  hospitals on reservations.
- **Geocoder slips:** a geocoder can put an address on the wrong street with the same name.
  For example, 100 W Main St, Springfield, Ohio is placed in Clifton village, a few miles
  away in the same ZIP code. For 247 hospitals the geocoded town differs from the mailing
  city. Most are real suburbs (a Lake Success hospital with a New Hyde Park mailing address)
  or spelling differences. None of the 247 gets a USDA match, the only rung that uses town
  population.
- **NMTC low-income tracts:** the CDFI Fund's eligibility dataset (2016-2020 ACS, 2020 tracts).
- A town of 20,000 or fewer is not the same as USDA-eligible: small suburbs of large metro
  areas pass this screen. USDA's own eligibility map is the real test.
- The CMS rural/urban flag in the cost report is not used. It marks Barnes-Jewish Hospital in
  St. Louis as rural, so it is not trusted here.

## Dashboard (Phase 5)

```bash
streamlit run app.py
```

- **State picker** at the top of the left sidebar. The page opens on `dashboard.default_state`
  (Missouri). The map zooms to the chosen state, and the counts, hospital list and table show
  that state only. Only that state is recalculated when a slider moves, so the page stays
  quick even for Texas (about 370 hospitals).
- **Map:** one dot per hospital, coloured by stressed headroom as a share of net patient
  revenue (red = negative, blue = positive, grey = cannot assess). The colour bands are
  `dashboard.headroom_margin_bands` in `config.yaml`. A dark ring marks a hospital that is part
  of a health system.
- **Click a dot** (or use the dropdown under the map) to see that hospital's metrics, its
  headroom under each scenario, what that payment could borrow, and its capital matches
  with the reason for every rung.
- **Sliders** in the left sidebar change the target coverage ratio, the three shock sizes
  and the variable cost share. The stress test and the capital matches are recalculated on
  every change; the Phase 2 metrics are not affected.
- **Table:** every hospital in the state, sortable by clicking a column heading, with a CSV
  download. The national tables are in `reports/`.
- The page logic lives in `app.py`; everything it calculates is in `src/hcap/dashboard.py`.

### What the stress test cannot see

- Hospitals owned by a health system often show no debt and no interest of their own, because
  the parent borrows. Their debt service reads as zero and their headroom is overstated. They
  are identified and routed to system-level financing, but the system's own debt is not
  measured: that needs the system's audited financial statements, which are not CMS data.
- 870 hospitals' interest is an estimate (long-term debt × a placeholder rate).
- 676 of the 4,444 hospitals get no stressed headroom:
  - 617 have no baseline headroom. 542 of them have no usable interest figure and no
    long-term debt to estimate it from. The other 75 have no balance sheet, unusable debt
    fields, or an income statement too incomplete to give EBIDA.
  - 59 have a baseline but cannot be stressed, almost all because their Medicaid revenue
    cannot be estimated (no Worksheet S-10 figure and no Medicaid day count).
