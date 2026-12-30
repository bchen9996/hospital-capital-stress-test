# Hospital capital stress test

**See it live: [bchen9996.github.io/hospital-capital-stress-test](https://bchen9996.github.io/hospital-capital-stress-test/).**
Look up a hospital, set how bad the year gets, and see how much new debt it could carry and from whom.

Screens each hospital's finances from public CMS data, estimates how much new annual
debt or rent payment it could carry, reruns that under stress, and matches it to a rung
on a capital ladder. Built in phases. All five phases are built: data ingestion, financial
metrics, stress test, capital matcher and dashboard. It covers short-term acute and critical
access hospitals in all 50 states and DC. It started as a Missouri pilot, and Missouri is
still used as the worked example below.

Puerto Rico (53 hospitals) and Guam, the U.S. Virgin Islands and the Northern Mariana Islands
(5) are left out: the Census town population file does not cover Puerto Rico, and the Census
geocoder does not cover the island areas. To run a subset, set `states:` in `config.yaml` to a
list such as `[MO, KS]`.

Screening and educational tool only. Not financial, investment, or municipal advisory advice.
Based on public data that may be up to 3 years old.

## Run it

```bash
pip install -r requirements.txt
python scripts/phase1.py     # downloads CMS files, builds data/hospitals.duckdb, writes the quality report
python scripts/phase2.py     # computes metrics; writes reports/phase2_metrics.csv and phase2_summary.md
python scripts/phase3.py     # headroom, stress scenarios, affordable principal
python scripts/phase4.py     # geocodes addresses (Census Bureau, then OpenStreetMap), matches hospitals to the capital ladder
streamlit run app.py         # the dashboard
python scripts/build_site.py # writes the website's data files (see Website)
pytest                       # the website's comparison test needs Node and is skipped without it
```

`phase1.py` downloads four years of raw cost reports (HCRIS zips, 84 to 137 MB each) and CMS's summary of three of them
(about 4 MB each), plus two hospital ownership files and the Provider of Services file (11 MB). Zipped and unzipped, the
raw reports take about 3.5 GB in `data/raw/hcris`. Each hospital is judged on its newest report, from the 2025 or 2024 file. The
earlier years feed only HUD's three-year test (see the capital ladder), the average that caps non-operating income (see the
stress test), the share that estimates loan principal (see the rules under Metrics), and the hospitals whose newest report
cannot be used.

The first `phase4.py` run geocodes about 4,500 addresses, which takes an hour or more. It saves
progress every 25 hospitals to `data/geo_cache.csv`, so it can be stopped and restarted, and
later runs make no geocoding calls.

**If a download or geocoding call fails with `CERTIFICATE_VERIFY_FAILED`,** antivirus software
(Avast, for example) is inspecting HTTPS traffic with its own certificate, which Windows trusts
but Python does not. Run `pip install pip-system-certs` in the same environment so Python uses
the Windows certificate store. Do not turn certificate checking off.

**If a download fails with `404 Client Error`,** the agency has moved or replaced that file. Find the new address on the
agency's site and change the link in `config.yaml`. The cost report and ownership links point to one dated version on
purpose, because a newer version would change the financial results. The raw HCRIS links are not dated: CMS updates those
files in place, so a fresh setup may read later versions of some reports.

## Refresh the data

CMS updates the raw cost reports every quarter. The files used here were posted in October 2026 and hold reports processed up to
September 30, 2026. Their 2025 file is still filling up: it has 3,805 reports, against 6,114 for 2024.

GitHub checks CMS's date once a day (`.github/workflows/check-cms.yml`). When CMS posts new files, it opens an issue in this
repository. GitHub pauses the check after 60 days without activity here. The repository's Actions page turns it back on.

1. **Raw cost reports.** CMS reissues every year's file at once, so replace all four. Move the zips from `data/raw/hcris` to
   `data/raw/previous` and keep them until the new results are published: CMS overwrites its files, so the old ones cannot be
   downloaded again. The links never change, so Phase 1 downloads the new versions and unzips them again. Then set
   `data.hcris_posted` in `config.yaml` to the date CMS posted them.
2. **Files with a date in their link** (cost report summaries, ownership, Provider of Services). Change the link in `config.yaml`,
   and delete the old copy if the new file has the same name. Take both ownership files from the same month.
3. **When CMS posts its 2025 summary,** add the link as `cost_report_url` under `2025`. Until then Phase 1 builds the
   same columns from the raw reports.
4. **Rerun** phases 1 to 4, then `python scripts/build_site.py`, then `pytest`.
5. **Review.** Before committing, run `python scripts/compare_refresh.py`. It compares the results with the last commit and writes
   `data/refresh_changes.md`: hospitals added or dropped, new matches, new owners and systems, and the largest moves in
   operating margin. It also says when a change is large enough to explain before publishing (`refresh` in `config.yaml`).
   Hospitals get sold, so the hand-kept lists in `config.yaml` go out of date: check each hospital whose system or owner
   changed. In `reports/phase2_summary.md`, look at "Systems to check" and "Hand-checked entries that fit no hospital".
6. **Check the disclaimer.** It says the data may be up to 3 years old, which describes the reports hospitals are judged on.
   `reports/phase2_summary.md` gives the oldest year-end. HUD's three-year test and the average that caps non-operating income
   also read the years before.
7. **Publish** by committing and pushing `docs/`.

To start a new file year, add it at the top of `data.cost_reports`. Each hospital is then judged on its newest report from
the latest two files, and every other year moves back by one.

## Layout

| Path | What it is |
|---|---|
| `config.yaml` | Every data source, threshold, rate and scenario, each labelled with where it comes from |
| `src/hcap/columns.py` | CMS column names as verified in the downloaded files, mapped to short names |
| `src/hcap/ingest.py` | Download, join, write DuckDB (every state) |
| `src/hcap/states.py` | The 50 states and DC: postal code, FIPS code, name |
| `src/hcap/systems.py` | Health-system membership: home office, CMS ownership records, hand-checked list, shared balance sheet |
| `src/hcap/owners.py` | Reads CMS's hospital ownership files; drops the people named in them |
| `src/hcap/ownership.py` | Which hospitals count as for-profit, from CMS's three records and a hand-checked list |
| `src/hcap/certification.py` | Hospitals that closed, merged or changed Medicare number: sorts CMS's codes, drops double counts, connects earlier years |
| `src/hcap/fallback.py` | Uses a hospital's older report where the newest one cannot be used, and notes overdue reports |
| `src/hcap/geo.py` | Geocoding, town population, NMTC tracts |
| `src/hcap/hcris.py` | Raw HCRIS: the fields CMS's summary leaves out, and whole reports for a year CMS has not summarised |
| `src/hcap/quality.py` | Data quality checks (report only; nothing is corrected) |
| `src/hcap/other_income.py` | Sorts other income into operating, government and non-operating, and other expenses into operating and non-operating |
| `src/hcap/history.py` | The earlier years: HUD's aggregate operating margin and average coverage, average non-operating income, the share of debt repaid in a year, and years whose revenue and expenses do not fit |
| `src/hcap/refresh.py` | Compares the results before and after new CMS files |
| `src/hcap/site.py` | What the website needs from the database and `config.yaml`: the data files, map positions and table of sources |
| `docs/` | The public website. `docs/js/model.js` repeats the stress test and the capital ladder in the browser |
| `scripts/phase1.py` | Runs Phase 1 end to end |
| `scripts/build_site.py` | Writes `docs/data/` for the website |
| `scripts/compare_refresh.py` | Lists what changed since the last commit, to review before publishing |
| `.github/workflows/check-cms.yml` | Opens an issue when CMS posts new cost reports |
| `tests/test_site.py` | Checks that the website and the Python tool give the same answers |
| `reports/phase1_data_quality.md` | The data quality report |
| `data/hospitals.duckdb` | Tables `cost_report_raw`, `hgi_raw`, `cost_reports` (every report of every file, joined; `file_year` says which), `hospital_owners` (organizations behind several hospitals), `enrolled_as` (for-profit or nonprofit, from the enrollment file), `medicare_status` (which Medicare numbers have ended), then `metrics`, `metrics_history` (each hospital's figures for every year), `stress`, `matches`, `match_details` |

## Data sources

- **Raw cost reports (HCRIS), files 2022 to 2025** (downloads.cms.gov): the full Form CMS-2552-10, one row per cell. A file
  holds the reports whose fiscal year *begins* in that federal fiscal year, so "2025" means October 2024 to September
  2025, and most of its year-ends fall between June 2025 and June 2026.
- **CMS Hospital Provider Cost Report, files 2022 to 2024** (data.cms.gov): CMS's own summary, 117 fields per report.
  - CMS has not posted one for 2025, so the tool builds the same columns from the raw reports.
  - As a check, Phase 1 rebuilds the 2024 file the same way. On the 4,339 reports where both sources hold the same version, every
    figure agrees. One street address does not.
- **Which year is used:** each hospital's newest report, from the 2025 or 2024 file. The two files before it are used only for
  HUD Section 242's three-year test, the average that caps non-operating income, the share that estimates loan principal, the check
  for years whose revenue and expenses do not fit, the multi-year figures, and hospitals whose newest report
  [cannot be used](#when-the-newest-report-cannot-be-used).
- **CMS Hospital General Information** (Care Compare), the version CMS modified on October 26, 2026: hospital type,
  ownership, star rating, address. No dollar figure comes from it. CMS removes the old file each time it posts a new one,
  so the link in `config.yaml` always gives the current version, and a fresh setup later on may show newer star ratings.
  Hospitals CMS no longer lists have no rating. To refresh the file, delete
  `data/raw/Hospital_General_Information.csv` and rerun phases 1 to 4.
- **CMS Hospital All Owners and Hospital Enrollments**, January 2026 (data.cms.gov): each hospital's legal entity
  and owners, as reported to Medicare. Used to find health-system members (see [Health systems](#health-systems)) and
  for-profit owners (see [the capital ladder](#capital-ladder-phase-4)).
- **CMS Provider of Services File (Quality Improvement and Evaluation System)**, third quarter of 2026 (data.cms.gov): which
  Medicare numbers have ended, when, why and what replaced them. CMS dates it July 1, 2026, but it runs to late September. See
  [Hospitals that closed](#hospitals-that-closed-merged-or-changed-medicare-number).

Joined on CCN (the 6-digit CMS Certification Number). For 2022 to 2024, CMS's summary and the raw reports are matched on CCN +
reporting period, not record number: 1,768 of the 6,109 reports in the 2024 summary were amended or settled before the raw
file was made, and carry a new record number there. Raw HCRIS also has 6 reports for 2024 that the summary lacks.

## Fields pulled from raw HCRIS

CMS's summary leaves these out, so every year takes them from the raw reports. Coverage is counted over all facility types.

| Field | Cells | 2025 file (3,805 reports) | 2024 file (6,115 reports) |
|---|---|---|---|
| `accumulated_depreciation` | Worksheet G lines 14, 16, 18, 20, 22, 24, 26, 28, all fund columns, sign flipped | 3,547 | 5,606 |
| `interest_ws_a` | Worksheet A line 113 "Interest expense", column 2 (as booked) | 1,411 | 2,237 |
| `interest_a7_booked` | A-7 Part II line 3 column 11 (capital interest booked in the capital cost centres) | 435 | 630 |
| `interest_a7_allowable` | A-7 Part III line 3 column 11 (after reclassifications and Medicare adjustments; can be negative) | 1,929 | 3,041 |
| `other_income_operating`, `other_income_government`, `other_income_non_operating` | Worksheet G-3 lines 6 to 24, column 1, sorted by line and by the label typed on each line 24 entry (alpha file). See [Operating margin](#metrics-phase-2). The three add up to line 25 | 3,636 | 5,820 |
| `other_expenses_operating`, `other_expenses_non_operating` | Worksheet G-3 line 27 and its sublines, column 1, sorted by the label typed on each entry (alpha file). The two add up to line 28 | 990 | 1,629 |
| `related_org_or_home_office`, `home_office_chain`, `home_office_name` | Worksheet S-2 Part I line 140 columns 1–2 and line 141 column 1 (text cells, from the alpha file) | 3,756 answered; 2,468 name a home office; 2,318 give its chain number | 6,034; 4,027; 3,785 |

How the cells were verified: five cells that exist in both sources (cash, total fixed assets,
depreciation, net income, net patient revenue) agree exactly on every same-version report, the
alpha file labels Worksheet A line 113 "INTEREST EXPENSE", and gross fixed assets minus
accumulated depreciation equals Worksheet G line 30 for every report.

## Known gaps

- **Interest expense has no single clean source.** The tool adds two of the three measures
  (Worksheet A line 113 and A-7 Part II). Hospitals owned by health systems often
  carry debt and interest at the parent, so their cost report shows little or none.
- **Current portion of long-term debt is not a line on the form.** The nearest proxy is
  Worksheet G line 40, "Notes and loans payable (short term)", which is in the extract.
- **Phase 1 fills in neither.** Phase 2 estimates some of the missing figures, by the rules
  below, and flags every hospital where it does.

## Metrics (Phase 2)

Formulas are in `src/hcap/metrics.py`; the rules that prepare their inputs are in
`src/hcap/prepare.py`. Every switch mentioned below is in `config.yaml`.

**Two kinds of count appear below.** What a rule does now is counted on the reports used now. What a rule changed when it was
added was measured on the 2024 cost reports, before the 2025 ones came in, and is labelled that way.

**Operating margin** = (operating revenue − operating expenses) / operating revenue.
How many cents of each revenue dollar are left after running the hospital. Operating revenue
is net patient revenue plus the hospital's **operating** other income. The expenses already include
the cost of running the pharmacy, the cafeteria and research, so leaving that income out would make
those hospitals look worse than they are. Operating expenses are the hospital's total operating expenses plus
its **operating** other expenses, which it reports on a separate line (see
[Other expenses](#other-expenses-count-too) below).

The cost report lists other income line by line (Worksheet G-3, lines 6 to 24). The tool sorts it
into three kinds, following HUD's definitions in
[24 CFR 242.1](https://www.law.cornell.edu/cfr/text/24/242.1):

| Kind | What it holds | In-scope hospitals, report used | Counted |
|---|---|---|---|
| Operating | Lines 8–22 (cafeteria, parking, rent, drug sales, tuition) and the catch-all line 24, unless its label says otherwise | $129.7B | yes |
| Government | Line 23, and line 24 entries labelled as appropriations or local tax support | $21.1B | no |
| Non-operating | Lines 6–7 (gifts, investments), COVID relief, and line 24 entries labelled as investments, gifts, related-company income or one-off gains | $43.8B | no |

- The word lists that sort line 24 are `metrics.other_income_labels` in `config.yaml`. They are this
  tool's reading of the rule: HUD classifies each item under its own written guidance.
- **Unclear labels count as operating.** About $27B of the operating total in the 2024 file is labelled only "other
  revenue", "misc income" or nothing at all. The form has separate lines for gifts and
  investments, so this line should be mostly operating, but some of it may not be.
- **Switch:** `metrics.counted_other_income`. `[]` counts patient revenue only, and listing all three
  kinds counts everything.
- This changes operating margin only. EBIDA starts from net income, which already includes all other
  income, investment gains and gifts too. Headroom and the stress test cap the non-operating part (see
  [Non-operating income is capped](#non-operating-income-is-capped)).
- A report with no raw HCRIS record cannot be itemised. It keeps patient revenue only and is
  flagged (1 hospital, St. Mary's in San Francisco).

#### Other expenses count too

Hospitals list some costs on their own line, Worksheet G-3 line 27, outside total operating expenses. Often they are the
cost of something whose income is counted above. Limestone Medical Center in Texas takes in about $195M a year
from outside its own patient care and pays out $184M, mostly as "UPL expenses" (a Medicaid payment program). Counting only the income would make
its three-year margin 86%. With both sides it is 2.4%.

The tool sorts each line 27 entry by the label the hospital typed. HUD defines operating expenses as the costs of
patient care, such as salaries, supplies and the cost of capital
([24 CFR 242.1](https://www.law.cornell.edu/cfr/text/24/242.1)).

| Kind | What it holds | In-scope hospitals, report used | Counted |
|---|---|---|---|
| Operating | Nursing homes, doctors' practices, bad debt, interest, payments that fund Medicaid (IGT, provider taxes), and any unclear or blank label | $7.0B at 852 hospitals | yes |
| Non-operating | Investment losses, write-downs, transfers to related companies, home office costs, pensions, income tax, disaster and state funding, earlier years' items | $3.3B of costs, less $3.7B of income typed as a negative expense, at 636 hospitals | no |

- **Effect when added:** the latest margin moved by more than 5 points at 126 hospitals, and the median fell from 3.0% to 2.6%. Three-year
  margins changed most in Texas: Uvalde Memorial from 80% to 16%, Stephens Memorial from 72% to −4%, Medina Regional from 36% to 9%.
  Two primary matches changed, both from HUD/bank: Beauregard Memorial in Louisiana is now USDA, and Stephens
  Memorial is CDFI/NMTC. Seven stand-alone matches changed, those two included.
- **Only the operating margin changes.** EBIDA already includes these costs. The stress test does not shock them.
- **Income typed on this line** (a negative expense) is sorted the same way. NewYork-Presbyterian alone typed $1.1B.
- **Some lines will be sorted wrongly,** because hospitals type the labels. In the 2024 file about 70% of the dollars match no word list and
  count as operating by default; about $2B of it is blank or says only something like "other" or "misc". That can make a margin too
  low. ProMedica Hickman in Michigan and Ascension Providence in Texas lost their stand-alone HUD/bank match on such
  labels alone.
- If the lines did not add up to the reported total, none would be counted and the hospital would be flagged. None does so now.
- **Switches:** `metrics.count_other_expenses` turns this off, and `metrics.other_expense_labels` holds the word lists.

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

**Existing debt service** ≈ interest expense + loan principal due in a year.
**This is an approximation.** The cost report has no line for principal payments, so short-term
notes and loans payable (Worksheet G line 40) stand in for them. Where a hospital reports none, principal
is estimated (see "Loan principal" below). The figure can overstate (line 40 includes lines of
credit) or understate (system-level debt).

**Medicaid share and Medicare share of days** = that payer's inpatient days / total inpatient days.
A stand-in for payer mix. These day counts are believed to exclude managed-care (HMO) days,
which would understate both shares, Medicaid especially. Not yet confirmed.

### Rules applied before the formulas

- **Scope:** short-term acute and critical access hospitals only (`scope.facility_types`): 4,482
  hospitals (3,104 short-term acute, 1,378 critical access) after the rules below.
- **One report per hospital:** its newest, from the 2025 or 2024 file (`data.newest_report_years`). Reports under 180 days are
  dropped. 2,719 hospitals are judged on a 2025 report and 1,727 on a 2024 one, mostly because their 2025 report is not in CMS's
  file yet. The other 36 use a 2023 report. Year-ends run from April 30, 2024 to June 30, 2026.
- **Where the newest report cannot be used,** 146 hospitals use the one before (see
  [When the newest report cannot be used](#when-the-newest-report-cannot-be-used)).
- **Partial years:** revenue, expense and other flow amounts are scaled to 365 days.
- **Blanks:** a blank line counts as zero only if the hospital filed that statement.
- **Unusable patient revenue:** net patient revenue of zero or less is treated as missing, in every
  file. Nine hospitals filed a negative figure in their newest report (HCA Florida Fawcett's is −$2.0B). Kept, it would make the
  stress test read lost volume as a gain. These figures cannot be stress-tested. Four of the nine use their report before that
  one; the other five carry a flag that says why, and any EBIDA shown for them comes from the same questionable filing.
- **Years whose revenue and expenses do not fit:** some hospitals have one or two years with revenue far above expenses while their
  other years are normal. St. Luke's Hospital in Bethlehem, Pennsylvania reports 8.3 times its expenses in the 2022 file, then 1.15 and 1.2. It left
  its discounts blank, so its net revenue is really its full list prices. That made its three-year margin 71%.
  - **Test:** revenue ÷ expenses is more than 2 times that of every other year, and above 1.5. Both sides are the ones the
    operating margin uses.
  - **Two years at once:** two high years would hide each other, so they are also tested as a pair. Both have to be more than 2
    times every other year and above 1.5, and at least two normal years have to remain.
  - **What happens:** that year's patient revenue and net income are treated as missing. If an earlier year is left out, HUD's
    tests use the latest usable year alone. If it is the newest year, that report gives no headroom, so
    the hospital uses the report before, if a [safeguard](#when-the-newest-report-cannot-be-used) does not stop it.
  - **Who:** 25 hospitals with one such year, and one with two. In 12 of them net revenue equals list prices. At Lewis County General in New York the
    expenses are the wrong side ($23M for 2023, against $83M and $108M).
  - **The one with two** is Eastern Maine Medical Center. Its revenue is 2.03 times its expenses in the 2022 file and 2.44 times
    in the 2025 file, against 1.01 and 0.92 in between. It only just passes: 2.03 is 2.004 times 1.01. It is now judged on its
    2024 report, so its margin went from 59% to −8.9% and its stand-alone match from bonds to grants/affiliation. It belongs
    to Northern Light Health, so its primary match stayed the same.
  - **Seven are in the newest year.** Six use the report before: Eastern Maine (ME), Maricopa (AZ), Tallahassee Memorial (FL), Mount Sinai Morningside
    and West (NY), Physicians Care Surgical (PA) and Northwest Hills Surgical (TX). Marshfield Medical Center-Minocqua (WI)
    typed $1.6B of other revenue, and cannot be assessed.
  - **Effect when the one-year test was added:** no primary match changed. Four stand-alone matches went from bonds to "cannot assess"; Physicians Care
    Surgical already was.
  - **The cutoffs are this tool's assumption.** A ratio of 1.5 would catch 33 hospitals and 3 would catch 18.
  - **Sudden drops are left as filed.** 14 hospitals have one year far *below* the others. Many are real: Sharkey-Issaquena in
    Mississippi went from 1,245 patient days to 158. A wrong one makes a hospital look weaker, not stronger.
    `reports/phase2_summary.md` lists both groups.
  - **What it misses:** a hospital with fewer than two normal years beside two or more high ones, because nothing says which side is wrong.
    Parkland Health Center in Bonne Terre, Missouri has three high years out of four. It also
    misses the few (about 30) with only one year to compare. A balancing entry can also hide a bad year: AD Hospital East in Texas filed list prices as its 2023 revenue, then took most of it back as a $692M
    "reconciling item" among its other expenses, so the year is kept.
  - **High margins every year are left as filed.** 90 hospitals show more than 30% in all three years, 50 of them HCA's. That is
    not a one-year error, and this tool does not know the reason.
  - **Switch:** `metrics.spike_ratio` (0 turns it off), `metrics.spike_min_ratio` and `metrics.spike_max_years` (1 leaves out one
    year at most).
- **Interest expense:** Worksheet A line 113 + A-7 Part II capital interest. If neither is
  reported, or the total is negative, the next two rules apply; if neither does, interest is
  left blank, and so are EBIDA, debt service and headroom.
- **Report version:** where raw HCRIS holds a newer version of a report than the public file,
  all overlapping fields come from HCRIS. Where CMS has since corrected a report's dates, only the corrected report is kept.

- **Zero interest:** a hospital that reports no interest and shows no debt on its balance
  sheet is assumed to pay none (`assume_zero_interest_when_no_debt`).
- **Estimated interest:** where interest is still missing but long-term debt is positive,
  interest = long-term debt × the median rate hospitals actually report (`estimated_interest_rate:
  median_reported`). That is booked interest ÷ long-term debt, over every in-scope hospital in the
  file that reports both above zero: 4.44% across 906 hospitals in the 2025 file, and 4.30% across 1,484 in the 2024 file. Each
  report uses its own file's rate. It is worked out before the state filter, so a one-state run uses the same rate. The estimate is
  treated like booked interest: it is assumed to sit inside the hospital's reported expenses, so
  EBIDA adds it back and debt service includes it. Turn off with `estimate_missing_interest_from_debt`
  (this also turns off principal estimated from interest, below).
  This covers 880 hospitals; 505 still have no usable interest figure.
- **Loan principal:** many hospitals owe money but report no short-term notes. The tool used to read that as
  repaying nothing, which overstated what they could afford. Now it estimates the principal for 1,170 hospitals
  (405 of them independent):
  - **Long-term debt on the balance sheet (676 hospitals):** principal = long-term debt × 3.43%.
  - **Interest booked, but no usable long-term debt figure (494 hospitals):** the debt is taken to be interest ÷ the
    interest rate above, and then the same 3.43% applies.
    - 449 of them show no long-term debt, or a figure that cannot be used. Most of these (367) report "other long-term
      liabilities", which the tool does not count as debt because that line also holds things like pensions and leases.
    - The other 45 show debt far too small to explain their interest. Texas Health Harris Methodist books $16.7M of
      interest against $3,103 of debt. The test is interest above 25% of the debt (`max_believable_interest_rate`, this
      tool's assumption). The exact cutoff matters little: 20% would catch 46 hospitals, and 30% would catch 43.
  - **Where 3.43% comes from:** it is the median yearly fall in long-term debt in the 2022–2025 cost reports themselves, over
    1,652 comparisons of one year with the next. They cover hospitals nationwide that had debt in both years and no
    short-term notes in the first. A level-payment loan at 4.44% with about 19 years left repays the same share.
    One share is used for every year.
  - **Why reported notes are kept as they are:** among hospitals with notes whose long-term debt fell by less than 30%,
    the notes were about equal to the fall (median ratio 1.02 to 1.03, on the 2022–2024 reports). Missing or negative notes still leave debt
    service blank.
  - **How much:** the estimates now come to $3.4B a year.
  - **Effect when added:** $2.9B a year of principal. 22 primary matches moved to a lower rung, and 61 stand-alone matches did.
    Hospitals with negative baseline headroom went from 932 to 965. No match changed for a hospital without
    an estimate. In Missouri no primary match changed, and one stand-alone match did (St. Luke's East, a system member).
  - **It is probably still too low.** The share is net of new borrowing: debt rose in 31% of the comparisons.
    So headroom may still be somewhat overstated.
  - **It is one national figure.** It cannot reflect a hospital's own loan terms, such as a new bond that pays only
    interest at first. When added, half the share would have changed 15 primary matches instead of 22, and one and a half times
    the share 29.
  - **Switches:** `metrics.estimate_missing_principal`, `metrics.estimated_principal_share` and
    `metrics.max_believable_interest_rate`.
- **Shared balance sheets:** some hospitals file one balance sheet for several hospitals together. SGMC Berrien in Georgia
  has about $13M of patient revenue but reports $274M of long-term debt, because it, South Georgia Medical Center and
  SGMC Lanier each filed the same one. On the 2024 reports, the tool used to estimate $12.2M of yearly interest for Berrien from such debt, more
  than its total operating expenses.
  - **Test:** another hospital's balance sheet agrees on at least two figures of $1M or more, each to within
    $2 or one part in a million, whichever is larger. The figures compared are total assets, cash, investments, each debt line,
    other long-term liabilities, fixed assets, accumulated depreciation and net assets. That finds 54 of the hospitals judged here;
    `reports/phase2_summary.md` lists them.
  - **Every facility type is compared**, including the psychiatric, children's, rehabilitation and long-term hospitals this
    tool does not screen. Iredell Memorial in North Carolina, for example, shares only with its own psychiatric hospital. That
    alone does not make a hospital a system member, so Iredell stays independent.
  - **Why not just the same total assets:** the first version of this rule needed the totals to match to the dollar, which
    found 49 in the 2024 file. There it missed copies that differ by rounding, such as Harrington Memorial and HealthAlliance-Clinton in
    Massachusetts ($2 apart), and copies with a few lines changed, such as Sutter's Mills-Peninsula and Maternity & Surgery
    Center (about $16,000 apart). Allowing a wider gap in the total would not work, because unrelated hospitals can land
    close together: a UCLA hospital and one in Florida are $30 apart.
  - **Why one part in a million:** very large balance sheets can differ by more than rounding. Advocate Christ in Illinois files its
    parent's $37.9 billion balance sheet, off by $1,000 a line, and a flat $2 missed it. This part of the test catches only that hospital.
  - **The settings are this tool's assumptions, but matter little.** In the 2022–2024 files, any flat allowance from $2 to $100 finds
    the same hospitals. At $1,000 unrelated pairs appear. The $1M floor keeps out petty cash, round
    sums and the $1 that three Oklahoma hospitals typed as a placeholder.
  - **What happens:** every balance sheet line (cash, investments, debt, fixed assets, accumulated depreciation,
    net assets) where any hospital in the group reports an amount is treated as missing for all of them. Interest the hospital booked itself is kept.
    The rule applies to each year's file.
  - **A zero is kept only where the whole group agrees.** A debt line that is zero for every hospital, or blank and so read
    as zero (see above), still means no debt. If one copy shows an amount, a zero on another proves nothing: in the 2024 file
    Harrington shows $2.1M of notes, and HealthAlliance-Clinton none. Where such a hospital books interest of its own, its
    principal is estimated from that interest.
  - **They count as one health system**, so their primary match is system-level financing. Every one that shares with another hospital screened
    here is now a member without this rule. The rule stays as a
    backstop. A group found only this way is named after its largest hospital, not its real parent.
    Membership is judged on the newest reports only.
  - **Cost:** 39 of the 54 have no stressed headroom or stand-alone match, and all 54 lose days cash on hand, age of
    plant and debt-to-capitalization where they had them. That is stricter than it needs to be for a main
    campus such as South Georgia Medical Center, which earns most of its group's revenue. Splitting the debt by revenue
    was tried and dropped, because the split would be this tool's invention.
  - **It cannot tell whose balance sheet it is.** Harrington and HealthAlliance-Clinton filed separate ones for 2022 and
    2023, the same one for 2024 and separate ones again for 2025. In a year they share, both lose it, even if only one of them
    filed the wrong copy.
  - **What it misses:** small hospitals whose balance sheet has fewer than two figures of $1M or more.
  - **Income is left as filed.** The two Northeast Montana hospitals also filed one income statement for both, so their
    EBIDA is the group's and their operating margins mean little. Neither gets a stand-alone match. UH Cleveland's
    patient revenue is likewise the same as that of the children's hospital it shares with.
  - **Large debt on its own is not treated as an error.** Holy Cross Hospital in Salt Lake City reports long-term debt of 3.2
    times its patient revenue. No other hospital reports the same balance sheet, so there is no proof it is wrong.
  - **Switch:** `metrics.shared_balance_sheet_is_missing`. The test itself is set by `shared_balance_sheet_min_figures`,
    `shared_balance_sheet_smallest_figure`, `shared_balance_sheet_rounding` and `shared_balance_sheet_rounding_share`.

Each hospital carries a `flags` column listing which of these caveats apply to it, and an
`interest_source` column: `booked`, `assumed zero`, `estimated` or `missing`. `principal_source` does the same
for loan principal: `reported`, `estimated from debt`, `estimated from interest`, `none` or `missing`.

### Hospitals that closed, merged or changed Medicare number

Cost reports are up to three years old, and some of the hospitals in them have since closed, merged or been given a new
Medicare number (CCN). CMS's **Provider of Services file** gives every number a status code, the date it ended and often the
number that replaced it. `src/hcap/certification.py` applies four rules, each with its own switch under
`medicare_status` in `config.yaml`:

| Rule | Who | What happens |
|---|---|---|
| Closed, merged or out of Medicare (codes 01 to 06) | 51 hospitals | No match, primary or stand-alone. The reason says when and why the number ended, and what CMS lists in its place. |
| Changed number or status (code 07) | 40 hospitals | The match stays, with a note. Many became critical access or Rural Emergency Hospitals, and their figures may be from before that. |
| Reports under both the old and new number | John Paul Jones (AL), Perry County (MS), North Platte Valley (WY) and Regional Medical Center of San José (CA) | Only the new number is kept, so no hospital is counted twice. |
| Earlier years filed under an old number | 75 hospitals | Those years count as the hospital's own history. |

- **San José is a merger.** HCA sold it to Santa Clara County in April 2025, and it now shares Santa Clara Valley Medical Center's
  number. CMS's file does not mark the old number as ended, so the link was added by hand.
- **Effect on primary matches when added:** the 50 hospitals closed then had system-level financing (40), "cannot assess" (6), CDFI/NMTC (2)
  and grants/affiliation (2). Connecting earlier years changed five more: Wayne Hospital in Ohio went from bonds to
  CDFI/NMTC, Rush County and Morton County in Kansas from HUD/bank to CDFI/NMTC, and St. Anthony Regional in Iowa and
  Harper County in Oklahoma from HUD/bank to USDA. Each had passed on one good year. Two system members changed only on their
  own figures: Perry County (MS) and Pampa Regional (TX).
- **Past figures are kept.** A closed hospital still appears in the tables and on the dashboard, with its old figures and a
  notice. It is left out of the Phase 3 and Phase 4 counts of hospitals that pass or fail a test, but still counts in Phase 2's,
  including the median interest rate and principal share, because its report was valid for its year.
- **Hand-checked links.** CMS lists some old and new numbers without linking them. `medicare_status.replaced_by` adds 21
  pairs. Apart from San José, the name and address match in each, and in all but two the new number starts within about a week of the old one's end.
- **A changed number gets no note if the report began after the change.** CMS copies the old number's end date onto some new
  numbers, and a hospital reporting after that date is clearly using the new one.

What it gets wrong:

- **"Closed" covers more than closing.** CMS uses one code for closures and mergers. A merged hospital's building may still
  treat patients as another hospital's campus. Merit Health Biloxi in Mississippi was sold, and is open under a new number and
  owner. A hospital CMS removed (codes 05 and 06) may still be open.
- **Later closures are missed.** The file runs to late September 2026. It still shows two hospitals as active that
  have stopped treating patients: West Suburban near Chicago (March 2026) and Mid Coast Medical Center in Trinity, Texas (April 2025). For a newer file, change
  `data.provider_of_services_url`.
- **System membership still counts closed hospitals,** because it describes the period the reports cover. Three open
  hospitals are members only through one that has since closed or merged: St. Luke's Chesterfield
  (MO), Manchester Memorial (CT) and Prairie Ridge (MN). Treating them as independent would be wrong for at least
  Manchester, which Hartford HealthCare bought in January 2026.
- **The hospital that absorbed another is matched on its old figures.** Prairie Ridge, with 10 beds, now shares its
  Medicare number with the much larger Lake Region Healthcare in Fergus Falls.
- **One hospital can split in two.** Claxton-Hepburn (NY) kept its psychiatric unit under a new number, while its acute care
  moved to Carthage Area Hospital. Its note mentions only the first.
- Six hospitals are missing from CMS's current hospital list but are not marked as ended, such as Clinton Regional in Oklahoma, which
  became a Rural Emergency Hospital under a new number in November 2025. They are left as they are.

### When the newest report cannot be used

Each hospital starts from its newest report, in the 2025 or 2024 file. Some of those reports leave out interest or another figure the
stress test needs, and some cover only a few months. `src/hcap/fallback.py` then uses the report before it, usually from the
file one year older, with its own switches under `older_report` in `config.yaml`:

| Rule | Who | What happens |
|---|---|---|
| The newest report gives no stressed headroom, and the one before does | 128 hospitals, 36 of them independent | Every figure comes from the older report. The two are never mixed, except in the average that caps non-operating income. |
| No report of 180 days or more in its newest file | 18 hospitals | Added from the last report long enough to use. |
| The older report would work, but a safeguard stops it | 45 hospitals, 18 of them independent | Still "cannot assess", with a note saying why. |
| The next report was due, but CMS's file does not have it | 7 hospitals | The match stays, with a note. |

- **Every one of these hospitals carries a note** (`older_report_note`) with the date of the report used and what was wrong with
  the newer one, plus its operating margin if known. If the hospital changed hands since, the note says the figures are the
  previous owner's. `older_report.sold_since` lists four: Duke's Lake Norman (NC), UMMC-Madison (MS), Sharon Regional (PA) and Imperial
  Valley (CA). The dashboard and the website show the note at the top of the hospital's page.
- **First safeguard: newer bad news wins.** The older report is not used if the newest operating margin is negative and lower than
  before (37 hospitals). Hospital for Special Surgery in New York would otherwise be matched to bonds on 2024 figures that
  include $132M of non-operating income, although its operating margin has since fallen from −1.2% to −14.2%.
- **Second safeguard: same kind of hospital.** The older report is not used if it was filed under an earlier Medicare number
  (8 hospitals). Most of them became critical access or Rural Emergency Hospitals since.
- **Who was added:** hospitals whose newest report covers only two to five months, usually because they changed owner or fiscal year.
  Five are the St. Vincent's hospitals in Alabama and four are Dartmouth's in New Hampshire.
- **"Still operating"** means that CMS lists the number as active, and the hospital either filed something in the newest files or
  had nothing due. Others stay out.
- **Overdue** means the report was due at least 30 days before the raw file ends. Medicare gives a hospital five months after its
  year ends ([42 CFR 413.24(f)(2)](https://www.law.cornell.edu/cfr/text/42/413.24)). Of the hospitals whose report was due by August 31,
  2026, 99.6% have one in the file. Of those due on September 30, only 17% do, so those are treated as not in yet.
- **Matches:** the 36 independents judged on the report before get grants/affiliation (23), HUD/bank (9), CDFI/NMTC (2) and bonds (2).
- **The 12 independent HUD/bank and bond matches that rest on an older report were checked by hand.** All 12 had a real surplus in
  it. Ten have a newer margin, and all ten are still positive, from 1.3% to 41.8%. Maricopa (AZ) and Nor-Lea (NM) have none.

What it gets wrong:

- **These figures are older than the rest.** The reports used end between April 2024 and June 2025. The hospital may look
  different now. Greene County in Alabama gets HUD/bank on its 2024 report, but its administrator said in October 2025 that a tax lien had
  [taken all its reserves](https://greenecodemocrat.com/2025/10/30/greene-county-commission-provides-240000-in-assistance-to-the-greene-county-health-system/).
- **An unknown newer margin stops nothing.** Where the newest report has no usable revenue either, the tool cannot tell whether things
  got worse, and the note says so. This applies to 31 hospitals, Maricopa and Nor-Lea among them.
- **The first safeguard does not apply to the 18 added hospitals,** because a report of a few months is too short to judge by. Its
  margin is in the note instead.
- **HUD's three years end with the report used,** not the newest one. 50 of the 128 have fewer than three usable years by then, so they
  are tested on that report alone. The reason says so.
- **The first safeguard is blunt.** It also holds back some hospitals that would have been matched to
  grants/affiliation, where newer bad news would not change the answer.
- **Sharon Regional** closed again in November 2026 and [is in bankruptcy](https://www.healthcaredive.com/news/tenors-pa-hospital-turnaround-ends-in-bankruptcy/875959/).
  CMS's files do not show it yet.

### Health systems

Each cost report answers, on Worksheet S-2, whether the hospital has a home office, and gives
the home office's CMS **chain number** and its **name**. `src/hcap/systems.py` uses both:

1. **Grouping.** A hospital is grouped by a chain-number alias in `config.yaml`, else a name
   alias, else its chain number, else its cleaned home office name. The chain number does most
   of the work: it pulls spelling variants together (HCA's 153 hospitals file under several
   spellings of the name but one number). Letter O and I in a chain number are read as 0 and 1,
   because the same number is often typed both ways ("44H070" and "44HO70").
2. **Aliases** merge the regional home offices large systems file under (Mercy uses 10 numbers
   across Missouri, Arkansas, Oklahoma and Kansas). Name aliases are kept only for keywords that
   mean one system nationwide: "MERCY" alone would also catch Bon Secours Mercy Health,
   Mercyhealth (Rockford) and MercyOne, which are different systems. Aliases also separate different systems that file the same
   name, such as Baptist Health in Arkansas and in Montgomery, Alabama.
3. **Membership.** A hospital is a **system member** when an alias covers it, or when at least two
   in-scope hospitals **nationwide** share its chain number or its home office name. The count is
   taken before the state filter, so a system with one hospital in the chosen states is still
   recognised. A hospital whose home office is only its own holding company counts as independent.
4. **Ownership records.** Many system hospitals leave the home office blank. A hospital the first three steps left out
   becomes a member when Medicare's enrollment records show that it and at least one other in-scope hospital
   have the same legal entity, or the same organization as an owner of **more than 50%**, directly or indirectly.
   Hospitals are matched on the owner's ID, as CMS's guidance suggests. It takes the system name most of that
   owner's hospitals already use, otherwise the owner's name.
   - The 50% cutoff is this tool's assumption. At 80%, 19 fewer hospitals would be members. Counting every stake of
     5% or more would add 21.
   - "Operational/managerial control" does not count. It covers real parents, but also companies that only run a
     hospital under contract.
   - The January 2026 files are used because they fall inside or just after the years the 2025 cost reports cover.
   - The files also name directors and shareholders. Those people are dropped as the files are read, and so are
     family trusts and doctors' practices. None is stored in the database or shown.
5. **Hand-checked list.** `systems.confirmed_members` in `config.yaml` lists 175 hospitals the records miss, such as UMass
   Memorial Medical Center, each with its source. It is judged as of January 2026.
   - First, 196 hospitals were checked: 96 that CMS links to another only by "control", and the 100 largest that were
     still independent. Of these, 78 were added, plus 15 sister hospitals with a source showing the same parent.
   - Then 255 independents that a federal list ties to a system were checked (see the cross-check below). That added 64,
     plus 4 sister hospitals and two Baylor joint ventures (Frisco and Las Colinas) left open the first time.
   - A management contract, a loose affiliation or a minority stake was not enough. A long-term lease was.
   - With the 2025 reports, every hospital whose system changed was reviewed, and the list was updated for sales. Glenwood in
     Louisiana now belongs to Healthcare Systems of America, for example, and Holy Family in Massachusetts to Lawrence General, which
     bought it from Steward in October 2024.
6. **Shared balance sheets.** Hospitals that filed the same balance sheet are members of one system even if none
   names a home office (see the rule above). The group is then named after its largest hospital.
7. **Ignored names and wrong numbers.** Some hospitals typed their Medicare contractor's name (Palmetto GBA, Novitas,
   WPS, First Coast, National Government Services) as the home office. Those names are treated
   as blank (`systems.ignore_names`). Another 24 name their owner but give a different system's chain number, such as a
   Novant hospital that gives Tenet's, or still name an old or minority owner. `systems.wrong_chain_numbers` names the right system
   for each. They were found by comparing the home office name on every member's report with the system it was shown under, and
   checked against AHRQ's 2023 file or CMS's ownership records. Only their names change, not their matches.
8. **Home offices that are not a parent.** `systems.not_members` lists 28 hospitals that name a home office, or have an
   owner on record, that does not own them. A public source shows only management, shared services or an affiliation,
   or that the tie has ended. Their home office is treated as blank before hospitals are counted, so 4 more
   that were left alone in their group are independent too. A hospital sold to another system is also in step 5 under
   its new one. `reports/phase2_summary.md` lists the 28 with reasons.

3,106 of the 4,482 hospitals are system members: 2,743 through their home office, 205 through ownership
records and 158 through the hand-checked list (the other 17 on it are already found another way). 39 of the 3,106 have since closed,
merged or left Medicare. Steps 4 and 5 give system-level financing to 359 open hospitals. On their own figures they would get
grants/affiliation (129), HUD/bank (90), CDFI/NMTC (52), bonds (38), USDA (9) or "cannot assess" (41).

**Cross-check against a federal list.** The Agency for Healthcare Research and Quality (AHRQ) publishes a
[file linking hospitals to health systems](https://www.ahrq.gov/chsp/data-resources/compendium.html). Its 2023 file was
compared with this tool's list, when that list was built on the 2024 reports.
- It covered 2,984 of the 3,028 hospitals that were members then, and grouped 2,878 of them (96%) with another hospital
  in this tool.
- It was used only to choose which hospitals to check, never as proof, because it counts joint management as well as
  ownership. The tool does not need the file to run.
- **255 independents it ties to a system** were checked: 64 looked owned by one, 188 were not and 3 were unclear. 63 of
  the 64 were added; for Oklahoma Center for Orthopedic & Multi-Specialty Surgery no source gives the size of the
  owner's stake. One of the unclear ones, Ashtabula County Medical Center in Ohio, was added with its sister hospital,
  Glenbeigh.
- **106 members it groups with no other hospital here** were checked: 75 were right, 27 were not and 4 were unclear.
  26 of the 27 went on the list in step 8, with 4 more found along the way. The other, Delta Medical Center in
  Memphis, stays a member because its owner, Acadia, has other hospitals here.
- **Effect when added:** 70 hospitals joined a system and 34 left one, so 104 primary matches changed. The 70 came from
  grants/affiliation (24), HUD/bank (13), CDFI/NMTC (11), bonds (8), USDA (3) and "cannot assess" (11). The 34 went to
  grants/affiliation (11), HUD/bank (8), USDA (7), CDFI/NMTC (5), bonds (2) and "cannot assess" (1). No stand-alone match
  changed.

Each hospital's `system_source` says how its membership is known. `reports/phase2_summary.md` lists the largest
40 systems and a **"systems to check"** table: every system whose hospitals file under more than
one chain number, which is where a wrong grouping would show up.

Known limits:
- **Ownership is self-reported** to Medicare, and can be missing or out of date. A hospital sold after January 2026
  shows its earlier owner.
- **A majority owner may not borrow for the hospital.** Some of these are joint ventures, such as surgical hospitals.
  On the hand-checked list, Shands Jacksonville and Overlake borrow through groups of their own, and nothing found
  shows that the State University of New York's three hospitals borrow together.
  Terrebonne General in Louisiana is a member only because its public district also owns a hospital that Ochsner runs.
- **Some independents may still belong to a system,** and some members may only be managed by theirs. Independents that
  neither CMS nor AHRQ ties to another hospital were checked only if they were among the 100 largest. Members that both
  AHRQ and this tool group together were not rechecked.
- **AHRQ's file describes 2023**, and 95 hospitals (44 members and 51 independents, as counted before the check) are not
  in it. Later sales are caught only where a source was found.
- **Unclear cases stay as they were.**
  - Still independent: Fairfield Memorial (IL), Midwest Surgical (NE), Methodist Hospital for Surgery (TX),
    EvergreenHealth's two hospitals (WA), Bethesda (OH), Community Memorial (NY), Surgical
    Hospital of Oklahoma, Oklahoma Center for Orthopedic & Multi-Specialty Surgery, and Insight's three hospitals (MI and IL). So
    are Exceptional Healthcare's Maricopa (AZ) and Lubbock (TX), where two investors together hold most of the shares and neither
    holds a majority.
  - Still members: Winn Parish (LA), AD Hospital East (TX), Genesis (OH) and Franciscan Healthcare (NE).
- **A minority owner can still have a say over borrowing.** Premier Health owns a third of Wayne HealthCare (OH), which is matched to
  bonds, and has a veto over large borrowing. SSM Health owns 40% of Stoughton
  Hospital (WI), also matched to bonds.
- **Some hand-checked calls are close.** Morrow County (OH) counts because OhioHealth's lease began on January 1, 2025.
  Carthage and Claxton-Hepburn (NY) count as North Star Health hospitals on the weakest evidence of any added.
  Slidell Memorial (LA) and Kimball (NE) do not, because they have joint operating agreements but keep their own owners.
- System names are whatever the home office filed, so one parent can appear under regional
  names. Trinity Health's MercyOne hospitals in Iowa mostly show as "TRINITY HEALTH", but three show as "MERCYONE NORTHEAST IOWA" and
  one as "MERCY HEALTH NETWORK INC", a name 17 local hospitals there also file under, many of them county-owned. Indian
  Health Service hospitals show by area. Membership is unaffected.
- Two aliases rest on facts outside the cost report and are commented in the config: Saint Luke's
  Health System is grouped with BJC (they combined in 2024), and "Southeast Hospital" is the home
  office of the two Mercy hospitals in Cape Girardeau and Dexter, Missouri.

**Missouri, as a check:** when built, the home office steps gave the same 59 system members among Missouri's
99 hospitals as the earlier Missouri-only method, and every Missouri financial figure matched. Missouri now has 60:
- 57 through their home office: Mercy 15, BJC 14, SSM 7, HCA 5, CoxHealth 4, Mosaic 3, Community Health Systems 3, and
  two each for Freeman, Prime and University Health.
- Liberty Hospital, now part of the University of Kansas Health System, through ownership records.
- St. Luke's Hospital in Chesterfield and St. Luke's Des Peres (closed in 2025, so it gets no match), through the
  hand-checked list.
- The two Citizens Memorial hospitals are no longer counted (step 8).

**Why it matters:** system hospitals' debt and interest often sit at the parent. Of the 2,560
open system hospitals with a stressed headroom figure, 732 show zero debt service of their own.

### Multi-year figures (for HUD's three-year test)

HUD Section 242 judges a hospital on its three most recent years, so Phase 2 measures every report in the 2022 to 2025 files, and
**counts three years back from the report each hospital is judged on**: 2025, 2024 and 2023 for one hospital, 2024, 2023 and 2022 for another.
Every file goes through exactly the same rules:
one report per hospital, partial years scaled to 12 months, the same blank and interest rules.
Missing interest is estimated with **that file's** median reported rate, worked out nationally:
4.00% in 2022 (1,574 hospitals), 4.24% in 2023 (1,543), 4.30% in 2024 (1,484) and 4.44% in 2025 (906).
Missing loan principal is estimated with the same 3.43% share in every year.

A year is **usable** when both its operating margin and its debt service coverage can be
calculated. Of the 4,482 hospitals, 3,572 have three usable years, 291 have two, 166 have one
and 453 have none.

- **Aggregate operating margin** = total operating income over the three years ÷ total
  operating revenue. HUD does not define "aggregate"; pooling the years is the plain reading.
- **Average debt service coverage** is worked out in one of two ways. HUD gives no formula: the first is the
  plain reading of "average", and the second is this tool's assumption:
  - **Cash flow positive every year (2,488 hospitals):** the mean of the three yearly coverage ratios, over the
    years that have debt payments. A year with no debt payments is left out of the mean, so it cannot swamp it.
    If no year has debt payments, the test counts as met.
  - **Cash flow zero or negative in any year (1,084 hospitals):** total cash flow over the three years ÷ total debt
    payments. If no year has debt payments, total cash flow must be positive. A negative ratio cannot be averaged,
    because larger debt payments bring it closer to zero, so more debt would raise the mean. The `coverage_from_totals`
    column marks these hospitals.

Margins have been recovering: the median operating margin was −0.4% in the 2022 file, 1.6% in 2023, 2.6% in 2024 and
3.1% in 2025. The 2025 file is still filling up. Compared with two years before its newest report, the margin improved at 2,255
hospitals and worsened at 1,342. Because earlier years were worse, three-year figures are usually tougher than the newest year alone.

`phase2_summary.md` shows these counts; `phase2_metrics.csv` has each file year's operating margin and
coverage (`operating_margin_fy2022` and so on); table `metrics_history` has every year in long form.

## Stress test (Phase 3)

Formulas are in `src/hcap/stress.py`. Every parameter is under `stress:` in `config.yaml`.
The scenarios are "what if" tests, not forecasts.

**Headroom** = (EBIDA, with non-operating income capped / target DSCR) − existing debt service.
The extra annual debt or rent payment the hospital could take on and still keep EBIDA at
1.25 times its total payments. Negative means it is already below that cushion. The 1.25 is
HUD Section 242's minimum debt service coverage.

### Non-operating income is capped

A strong market year or a large gift raises net income, and so EBIDA, but it cannot be counted on to
pay a 25-year loan. For the hospitals with all three years, non-operating income (gifts, investments and
similar) was $43.5B in the newest report, $39.5B a year before and $33.4B two years before.

So headroom counts it only up to the **hospital's own average over its three most recent years**. If the newest year is lower,
the newest year is used: the cap never raises cash flow. The result is `recurring_ebida`, and headroom,
every scenario, the bond rung and the sale-leaseback rung all start from it.

- **HUD's coverage test does not use the cap.** HUD's ratio starts from net income, gains included
  ([24 CFR 242.1](https://www.law.cornell.edu/cfr/text/24/242.1)). The HUD/bank rung is touched only
  through this tool's extra condition that headroom stays positive under stress.
- **Why an average.** The National Federation of Municipal Analysts'
  [recommended term sheet](https://nfma.memberclicks.net/assets/documents/DG.BP.rbp_hosp_term_sheet.doc.pdf) (2005, p. 72)
  counts non-operating income but leaves out unrealized gains, asset sales and extraordinary items. The cost
  report puts dividends and paper gains on one line, so they cannot be told apart. The average is this
  tool's stand-in, not a published rule.
- **Effect:** 1,814 hospitals are capped, and $9.7B is left out. 56 primary matches would be different
  without the cap: bonds has 66 instead of 80, HUD/bank 216 instead of 224, and grants/affiliation
  449 instead of 418.
- **Switch:** `stress.non_operating_income_average_years`. 0 turns the cap off.

What it gets wrong:

- A hospital whose endowment income is growing steadily is capped too.
- Some hospitals book investment losses as an expense (Worksheet G-3 line 27, about $3.6B in 2022).
  Those losses are not in the average, so those hospitals' caps are too high. Others book gains there as a negative
  expense, and those are not capped.
- The 2022 file includes COVID relief, which raises the averages that reach back to it.
- Income from related companies is averaged with the rest, although some of it recurs.
- 76 hospitals lack an itemised figure in at least one of the three years and are not capped. The 38 with
  non-operating income in the year used are flagged.

### Scenarios

Each one recomputes EBIDA, then headroom. Debt service does not change. Each
shock is sized to a real recent episode, so the combined scenario is all three in one year.

| Scenario | What happens | Size | Sized to |
|---|---|---|---|
| Medicaid cut | Medicaid net revenue falls; no expense falls with it | 14% | CBO's estimate of the 2025 reconciliation law: federal Medicaid spending 14% lower over 2025–2034 |
| Volume drop | Net patient revenue falls; only the variable share of cash operating expenses falls with it | 11% drop, 40% variable | U.S. hospital adjusted discharges, down 11.1% in January–November 2020 against 2019 |
| Labor shock | Salary expense rises | 6% | Hospital wages and salaries, largest 12-month rise of the last ten years (5.98%, year to Q3 2022) |
| Combined | All three, compounding | as above | |

- The Medicaid figure is the federal share only and phases in over several years, so applying all
  of it in one year is severe.
- In 2020, hospital revenue fell less than volume (gross operating revenue −3.8% over the same
  months), because the patients who still came were sicker. Applying the volume drop to revenue
  in full is therefore harsh.
- The 40% variable cost share is still an **assumption** with no public source behind it. One
  academic estimate, from a single Chicago hospital (Roberts et al., JAMA 1999), put short-run variable
  costs at about 16% of the total; using that would make the volume scenario much harsher.
- **Losing patients never raises cash flow.** The costs saved are capped at the revenue lost. When this cap was added, 13
  hospitals had gained cash in the volume scenario, and for 17 the volume drop added cash within the combined
  one, because their costs are far above their patient revenue (Alameda Health System's total operating expenses are
  4.6 times it). Those 17 got lower stressed headroom, and no match changed. The cap is this tool's assumption.
  In the combined scenario the volume drop then has no net effect on such hospitals, which may still be too kind.

- Medicaid revenue is the figure reported on Worksheet S-10 where it is positive and no larger
  than net patient revenue; otherwise Medicaid's share of inpatient days times net patient revenue.
- Cash operating expenses = operating expenses − depreciation − interest.
- Salaries are from Worksheet A and exclude benefits and contract labor, so the labor shock
  is on the light side.

**Stressed headroom** is the lowest of the baseline and the four scenarios.

**Affordable principal** converts stressed headroom to a loan amount for each capital type with
the level-payment annuity formula, principal = payment × (1 − (1 + r)^−n) / r, where r is the
interest rate plus any annual fee (HUD's 0.70% mortgage insurance premium). Each rate and term
under `capital_types:` is labelled sourced (with its date) or placeholder; see
[Where the numbers come from](#where-the-numbers-come-from).

## Capital ladder (Phase 4)

Rules are in `src/hcap/matcher.py`, one small function per rung. No machine learning.
**Each rung is a screen, not an eligibility decision.** Passing one means the hospital looks
like a candidate; the program, lender or investor makes the real decision on far more
information. Thresholds come from `capital_ladder:` in `config.yaml`, and each is labelled
there (see [Where the numbers come from](#where-the-numbers-come-from)). Every reason the tool
gives quotes the source of the threshold it used.

| Rung | Screening rule used here |
|---|---|
| System-level financing (not a rung) | The hospital is a system member. Its parent usually borrows for it, so the system's credit decides. Applied before the ladder; switch: `capital_ladder.system_members.primary_is_system_level`. |
| Closed, merged or out of Medicare (not a rung) | CMS has ended the hospital's Medicare number for one of those reasons. It gets no match and no rung is tested. Applied before everything else; switch: `medicare_status.no_match_when_closed`. |
| 1. Grants / affiliation / Rural Emergency Hospital conversion | Baseline headroom is negative. Also the fallback when headroom is positive but no other rung fits. |
| 2. USDA Community Facilities loan | The owner is not for-profit, baseline headroom is not negative, and the town has 20,000 people or fewer (the limit in federal law for direct loans) |
| 3. CDFI / New Markets Tax Credits | Baseline headroom is not negative, and the census tract is on the CDFI Fund's NMTC low-income list |
| 4. HUD Section 242 / bank loan | Over the three most recent years, an aggregate operating margin of at least 0% and average debt service coverage of at least 1.25x, or HUD's turnaround exceptions (HUD's tests); and stressed headroom stays above zero. With fewer than three usable years, both floors are applied to the latest usable year. |
| 5. Tax-exempt municipal bonds | The owner is not for-profit. Even in the worst stress scenario, EBIDA covers debt payments at least 3.0 times (Fitch's BBB median), and net patient revenue is at least $75M (placeholder). "Debt payments" is the larger of the hospital's own and a typical bond issuer's, 2.5% of net patient revenue (also Fitch's BBB median). |
| 6. Sale-leaseback / REIT capital | Combined-scenario EBIDA covers existing debt service plus an estimated rent (at least 5% of net patient revenue) at least 2.3 times (the coverage of a hospital REIT's current tenants, converted to after management fees). Always shown with a warning; never the primary match. |

- **HUD Section 242** ([24 CFR 242.16(a)(2)](https://www.law.cornell.edu/cfr/text/24/242.16))
  looks at the three most recent years:
  1. an **aggregate operating margin** of at least 0%, unless the hospital has turned around:
     a positive operating margin in each of the last two years;
  2. **average debt service coverage** of at least 1.25, unless it has turned around: at least
     1.4 in the most recent year.

  The tool applies both, exceptions included. HUD decides each turnaround case, so a reason that
  passes only through an exception says so. A hospital with fewer than three usable years is
  tested on the latest usable year alone, and its reason says that too (a one-year stand-in). Banks
  publish no standard, so HUD's tests stand in for both.
- **Now:** 1,469 hospitals meet this rung. 3,502 are tested on three years and 318 on one year alone. It is the primary match
  of 216 and the stand-alone match of 1,033. The history below was measured on the 2024 reports.
- **How the HUD rung changed when operating other income counted.** 1,465 hospitals met the rung,
  against 1,098 when operating revenue was patient revenue only:
  - 368 gained it. About a third of them (125) would still show a loss over the years tested if the income
    with unclear labels were left out, so treat those as the least certain.
  - 1 lost it: SGHS Brunswick in Georgia, which books large losses under labels the tool cannot
    recognise ("INCOME FROM CHSI").
  - The cap on non-operating income later took 72 off, leaving 1,393. Those hospitals still pass HUD's own
    two tests, but their headroom no longer stays positive under stress. One more, Mercy Health System in
    Wisconsin, dropped out when negative patient revenue was treated as missing, leaving 1,392. Four more dropped out when
    shared balance sheets were, leaving 1,388. Estimating missing loan principal took 25 more, leaving
    1,363, and catching shared balance sheets that differ slightly took 2 more, leaving 1,361.
    Comparing with excluded hospitals took 1 more (Upper Chesapeake), leaving 1,360. Counting other expenses took
    9 more, and 4 can no longer be assessed because their latest year's revenue and expenses do not fit, leaving 1,347. The rules for
    [ended Medicare numbers](#hospitals-that-closed-merged-or-changed-medicare-number) took 13 more, leaving 1,334. Using
    [older reports](#when-the-newest-report-cannot-be-used) where the newest cannot be used added 58, making 1,392.
  - Primary matches on this rung went from 152 to 289, "if it stood alone" from 624 to 909. The new primary matches came from CDFI/NMTC (76), USDA (40)
    and grants/affiliation (22), and 1 left.
  - **Government appropriations** are left out, because HUD counts them only at its discretion, when
    they have been received reliably. Now 135 hospitals fail the margin test but would meet it with them
    (104 are independent, many of them small public hospitals); their reason says so.
- **How the HUD rung changed with three years** (measured earlier, on patient revenue only). At the time, of the 3,768 hospitals with headroom figures,
  3,480 are tested on three years, 286 on the latest year alone, and 2 have no operating margin.
  1,098 meet the rung, against 1,184 under the old one-year test:
  - 124 lost it, every one on the three-year margin: a positive 2024 that does not make up for
    earlier losses (122 of them lost money in both 2022 and 2023).
  - 38 gained it: each lost money in 2024, but not over the three years (23 were in the black in
    both earlier years). 2 of the 38 pass the coverage test only through the turnaround exception.

  Primary matches on this rung went from 138 to 124; "if it stood alone" from 477 to 440. (The
  later change to the bond rung, below, moved more hospitals here: 152 and 624.)
  `phase4_summary.md` breaks down each test and each exception.
- **Where this tool's figures differ from HUD's:**
  - Cost reports are not the audited financial statements HUD requires.
  - HUD sorts income as operating or non-operating item by item. This tool sorts by line and label,
    and counts unclear labels as operating. Unclear income can make its margin higher than HUD's, and unclear
    expenses can make it lower.
  - HUD's coverage denominator uses the current portion of long-term debt from the *previous*
    year's statement; this tool uses the same year's short-term notes, or its estimate where there are none,
    as it does everywhere.
  - HUD does not say how to average three years of coverage when one of them has negative cash flow. This tool then
    divides the totals (see [Multi-year figures](#multi-year-figures-for-huds-three-year-test)). It used to average the
    yearly ratios, which let 25 hospitals reach 1.25x although they lost cash over the three years. When added, the change moved
    1,089 averages but no matches: 29 hospitals stopped meeting the coverage test and 26 started to, and none of those
    55 changed on this rung.
  - The two methods sit side by side, so a hospital whose worst year is just above zero is averaged and one just below
    is totalled. And in a mean, one very strong year can hide weak ones: on the 2024 reports, 38 hospitals with positive cash flow every
    year average 1.25x or more but would fall short on totals.
- **Debt service coverage** is EBIDA ÷ (interest + loan principal), the same shape as HUD's definition. On the HUD/bank rung, a hospital with no debt payments at all meets
  the coverage test when its cash flow is positive.
- **The bond rung tests room for a new bond, not just existing debt.** Coverage is measured
  against the hospital's own debt payments or a typical bond issuer's (2.5% of net patient
  revenue), whichever is larger. Without this, a hospital with little or no debt passed almost
  automatically. In practice stressed EBIDA must be at least 7.5% of net patient revenue.
  - Of the 3,822 open hospitals with headroom figures, 2,647 carry less than the typical load, so they
    are tested on it. The median hospital's own payments are about 1.2% of revenue. 453 hospitals meet the rung now.
  - When this rule was added, 589 hospitals met the rung (507 after the cap on non-operating income, and 396 once for-profit
    owners were left out), against 885 when only existing debt counted. No hospital gained it.
    Of the 296 that lost it, 96 have no debt payments and 200 have payments below the typical load.
  - Primary matches on this rung went from 201 to 136 when this rule was added (now 66, after the later changes). Of those 65 hospitals, 28 moved to HUD/bank,
    22 to CDFI/NMTC, 5 to USDA and 10 to grants/affiliation.
  - It is strict in one way: Fitch's medians describe an ordinary year, and here they are applied to the
    worst stress scenario. It is lenient in another: Fitch divides by total revenue, which is a little
    larger than net patient revenue.
- **Positive headroom but no debt rung.** 59 independent hospitals are matched to grants/affiliation
  even though their baseline headroom is positive. For 6 of them headroom also survives the stress
  test; what they fail is HUD's margin floor. Cambridge Health Alliance in Massachusetts is one. Read those matches with care.
- **For-profit owners cannot use bonds or USDA loans.** Tax-exempt bonds need a nonprofit or government owner
  ([26 U.S.C. 145](https://www.law.cornell.edu/uscode/text/26/145)), and hospitals are not among the other facilities that
  qualify ([26 U.S.C. 142(a)](https://www.law.cornell.edu/uscode/text/26/142)). USDA Community Facilities loans go to public
  bodies, nonprofits and tribes ([7 CFR 1942.17(b)](https://www.law.cornell.edu/cfr/text/7/1942.17)). HUD Section 242, bank
  loans, CDFI/NMTC and sale-leasebacks stay open to every owner.
  - CMS has three records of the owner: the cost report, its hospital list and its enrollment file. A hospital counts as
    for-profit when at least two of them say so (`ownership.min_records`). One is not enough, because each record is wrong
    for some hospitals: only the hospital list calls Eisenhower Medical Center in California for-profit, and the
    [IRS list of exempt organizations](https://www.irs.gov/charities-non-profits/exempt-organizations-business-master-file-extract-eo-bmf)
    has had it as a 501(c)(3) organization since 1966. The records disagree for 386 hospitals. The enrollment file
    gives no answer for a "disregarded entity", which is taxed as part of its one owner.
  - A hand-checked list, `ownership.checked`, overrides the records. It has six hospitals. Golden
    Plains and Rice in Texas, and Helena in Arkansas, are nonprofit or public. Memorial Satilla and Meadows in Georgia, and Reston
    in Virginia, belong to HCA, a for-profit company. Each entry gives its source.
  - 735 hospitals count as for-profit. 118 of them pass every other bond test and 97 every other USDA test, most of them
    system members. Among independent hospitals, the rule keeps 4 out of bonds and 15 out of USDA loans.
  - **Effect when added:** for 8 independent hospitals the rule changed the primary match: 5 moved from bonds to HUD/bank (Core
    Institute Specialty AZ, Indiana Orthopaedic, Hudson Regional NJ, OK Center for Orthopedic, Orthopaedic Hospital of
    Wisconsin) and 3 from USDA to grants/affiliation (Valley Forge PA, Hill Regional TX, Hospital at Westlake TX).
  - `phase4_summary.md` lists the hospitals where the records disagree and the owner decides the rung. The page of every
    hospital with a for-profit owner or a disagreement says which record says what.
  - The records can be out of date for a hospital that was sold recently. To allow for-profits on a rung, set its
    `for_profit_allowed` to true.
- **If it stood alone** (`standalone_match`) is the highest rung a hospital qualifies for on its
  own figures. For an independent hospital it is also the **primary match**. For a system member
  the primary match is system-level financing and the standalone result is kept for reference;
  its headroom is likely overstated, so read it as an upper bound.
- **Alternates** are the other rungs it qualifies for. Each rung, met or not, gets a
  plain-English reason in `match_details`.
- **Cannot assess:** hospitals with no baseline or no stressed headroom figure get no
  standalone match: 609 of the 4,431 still open. 507 of them are system members, whose primary
  match is still system-level, which leaves 102 independent hospitals with no match at all.
- **Estimated rent** for rung 6 is the larger of two figures:
  1. 7.05% (an average healthcare property yield) × the net book value of fixed assets;
  2. 5% of net patient revenue. Medical Properties Trust, a hospital landlord, says its rent
     is typically "approximately 5% to 7% of a hospital's net revenue". This is the low end.

  Book value alone made old buildings look too cheap to rent, because they are written down on the books. On the 2024
  reports, across hospitals with fixed assets, the median rent came to 2.6% of patient revenue, and 140 of the 784 hospitals that
  passed had rent below 1%. (The same 7.05% on original cost, before depreciation, would give a median of 6.4%.)
  - The 5% sets the rent for 3,294 of the 3,776 hospitals tested on this rung, and 469 meet it.
  - When added, the 5% took the rung from 784 hospitals to 434: 350 lost it and none gained it. No primary match
    changed, because this rung is never the primary match.
  - Using the 5% as a floor is this tool's assumption. The range is one landlord's description of its own leases in
    2022, and it does not separate general hospitals from other types. It says "net revenue"; this tool applies it to
    net patient revenue.
  - A real lease would be priced on an appraisal. Where a hospital reports no usable fixed-asset figure (46 of those
    with headroom figures), there is nothing to estimate from, so this rung reads as unknown.
- **The sale-leaseback bar is converted to match this tool's cash flow.** Medical Properties Trust's
  hospital tenants cover their rent 2.8 times, but that counts cash flow *before* management fees. EBIDA
  is after them, and the cost report has no clean figure to add back. So the bar is converted instead:
  2.8 × (2.57 ÷ 3.09) = 2.3, using hospital landlords' median coverage after and before those fees.
  - When added, before the rent floor above, this took the rung from 683 hospitals to 784: 102 gained it, and Mercy Health System
    lost it because its patient revenue is unusable. No primary match changed.
  - The conversion is this tool's assumption. The medians are from 2019 and cover several landlords, whose
    own ratios ran from about 0.75 to 0.91.
  - 2.8x is what current tenants achieve, not a minimum. The only hospital minimum found is one lease:
    [Ventas and Ardent](https://www.sec.gov/Archives/edgar/data/1756655/000119312524165883/d754933dex1012.htm)
    (2015, section 5.15.1) requires 2.2 times, before management fees.
  - Existing debt payments stay in the test, although sale proceeds often repay some debt. Rent the hospital
    already pays stays deducted from cash flow, because those leases would continue.

### Location data

- **Coordinates and census tract:** U.S. Census Bureau geocoder, from the street address.
  It places 3,976 of the 4,482 hospitals. The rest go to OpenStreetMap's geocoder, which
  finds 456; their tract then comes from a Census coordinate lookup. 50 hospitals are still
  unlocated, so their NMTC status is unknown and they are not on the map. Results are kept
  in `data/geo_cache.csv`.
- **Town population** comes from the Census Bureau's city and town file (April 2020 base).
  The first of these that applies is used:
  1. the incorporated city, town or village the address falls in (3,863 hospitals);
  2. the town or township it falls in, but only in the 12 states where towns and townships
     are real local governments: CT, ME, MA, MI, MN, NH, NJ, NY, PA, RI, VT, WI
     (`location.township_states`; 204 hospitals). Elsewhere a township is often only a
     survey area, so its population says little about the community;
  3. the mailing city's name, matched against towns in the same state only, so Springfield,
     Missouri is never given Springfield, Illinois' population (270 hospitals);
  4. otherwise unknown (145 hospitals), and the USDA rung reports that it cannot tell.
- **Unknown town population** is mostly hospitals in unincorporated communities. All 20
  Hawaii hospitals are unknown, because Hawaii has no incorporated towns. The others are
  mostly in California (19), Florida (17), Maryland (14), Arizona (14) and Virginia (11):
  places like Silver Spring MD, Arlington VA, Lehigh Acres FL, and Indian Health Service
  hospitals on reservations.
- **Geocoder slips:** a geocoder can put an address on the wrong street with the same name.
  For example, 100 W Main St, Springfield, Ohio is placed in Clifton village, a few miles
  away in the same ZIP code. For 300 hospitals the geocoded town's name differs from the mailing
  city's. Most are real suburbs (a Lake Success hospital with a New Hyde Park mailing address)
  or spelling differences. The town matters only for the USDA rung. 2 of the 300 have USDA as their
  primary match: Bethesda OH and Mountainview MT (a spelling difference). Check the town on the first.
- **NMTC low-income tracts:** the CDFI Fund's eligibility dataset (2016-2020 ACS, 2020 tracts), dated September 3, 2026.
  If its link in `config.yaml` stops working, the current file is on the CDFI Fund's
  [Geographic-Based Reports page](https://www.cdfifund.gov/documents/geographic-reports).
- **Connecticut tracts:** in 2022 the Census Bureau replaced the state's counties with planning regions. The geocoder
  returns the new codes and the CDFI Fund's file uses the old ones, so Connecticut tracts are matched on their last six
  digits. Those did not change: they agree for all 879 tracts in
  [CTData's crosswalk](https://github.com/CT-Data-Collaborative/2022-tract-crosswalk). Before this fix, all 27
  hospitals read as unknown. Now only Stamford Hospital does, because its address could not be located. 18 are in
  low-income tracts, and 8 of those meet the CDFI rung (none did before). It is the primary match for Griffin and Bristol.
- A town of 20,000 or fewer is not the same as USDA-eligible: small suburbs of large metro
  areas pass this screen. USDA's own eligibility map is the real test.
- The CMS rural/urban flag in the cost report is not used. It marks Barnes-Jewish Hospital in
  St. Louis as rural, so it is not trusted here.

## Where the numbers come from

Every threshold, rate and scenario size lives in `config.yaml` with a label:

- **Sourced:** taken from a law, a regulation, a published rate or a published report, with a date.
- **One-year stand-in:** a real multi-year rule applied to one year, because the hospital has
  too few usable years of cost reports (now only the HUD fallback).
- **Anchored scenario:** a stress size taken from a real recent episode. It is still a "what if".
- **Placeholder:** no public figure was found, so the number is this tool's choice.
- **Assumption:** a modelling choice, not a published figure.

Market rates move. The dated ones below were checked in December 2026; check them again before
relying on them.

| Setting | Value | Source | As of | Label |
|---|---|---|---|---|
| USDA town population limit | 20,000 | [7 U.S.C. 1991(a)(13)(C)](https://www.law.cornell.edu/uscode/text/7/1991); [7 CFR 3570.53](https://www.law.cornell.edu/cfr/text/7/3570.53). For direct loans and grants; the limit for loans USDA only guarantees is 50,000 | law | sourced |
| Owner, for bonds and USDA loans | not for-profit; 2 of 3 records decide | [26 U.S.C. 145](https://www.law.cornell.edu/uscode/text/26/145) for bonds, [7 CFR 1942.17(b)](https://www.law.cornell.edu/cfr/text/7/1942.17) for USDA. Needing two of CMS's three ownership records is this tool's rule. | law | sourced rule, assumed test |
| USDA Community Facilities rate, term | 4.75%, 40 years | [USDA Rural Development](https://www.rd.usda.gov/programs-services/community-facilities/community-facilities-direct-loan-grant-program): market tier (intermediate 4.625%, poverty 4.50%); up to 40 years or the facility's useful life | Oct–Dec 2026 | sourced |
| HUD / bank floors | aggregate operating margin ≥ 0%, average coverage ≥ 1.25x, over 3 years | [24 CFR 242.16(a)(2)(i)–(ii)](https://www.law.cornell.edu/cfr/text/24/242.16), three most recent audited years | regulation | sourced (one-year stand-in for hospitals with fewer than three usable years) |
| HUD coverage when a year has no positive cash flow | total cash flow ÷ total debt payments over the 3 years | None. HUD does not say how to average such years | n/a | assumption |
| What counts as operating revenue | operating other income in; gifts, investments, related-company income, COVID relief and government appropriations out | [24 CFR 242.1](https://www.law.cornell.edu/cfr/text/24/242.1), definitions of "operating margin" and "non-operating revenues and expenses". The label lists that apply it are this tool's. | regulation | sourced rule, assumed sorting |
| What counts as an operating expense | total operating expenses, plus other expenses unless the label says investment loss, write-down, related company, home office, pension or similar | [24 CFR 242.1](https://www.law.cornell.edu/cfr/text/24/242.1), definition of operating expenses. The label lists that apply it are this tool's. | regulation | sourced rule, assumed sorting |
| A year whose revenue and expenses do not fit | revenue ÷ expenses above 1.5 and more than 2 times every other year's | None | n/a | assumption |
| Which hospitals get no match because they closed, merged or left Medicare | CMS status codes 01 to 06 | [Provider of Services File - Quality Improvement and Evaluation System](https://data.cms.gov/provider-characteristics/hospitals-and-other-facilities); codes defined in CMS's [layout](https://data.cms.gov/sites/default/files/2023-07/0ca58d5d-7914-4532-b22d-41741d3e6151/P.QWB.POSQ.OTHER.LAYOUT.MAR23.pdf). Giving them no match is this tool's rule. | Q3 2026 | sourced codes, rule is an assumption |
| HUD turnaround exceptions | positive margin in each of the last 2 years; coverage ≥ 1.4x in the latest year | [24 CFR 242.16(a)(2)(i)–(ii)](https://www.law.cornell.edu/cfr/text/24/242.16); HUD decides each case | regulation | sourced |
| Target coverage for headroom | 1.25x | [24 CFR 242.16(a)(2)(ii) and (a)(4)(ii)](https://www.law.cornell.edu/cfr/text/24/242.16): HUD's minimum for current coverage. It also looks for 1.40x or more in projected coverage, which is not used here | regulation | sourced |
| Non-operating income in headroom | lower of the latest year and the hospital's 3-year average | [NFMA recommended term sheet for hospital debt](https://nfma.memberclicks.net/assets/documents/DG.BP.rbp_hosp_term_sheet.doc.pdf), p. 72, "Income Available for Debt Service": counts non-operating income, leaves out unrealized gains, asset sales and extraordinary items. The average is this tool's stand-in. | Dec 2005 | assumption |
| HUD Section 242 term, premium | 25 years; 0.70% a year | [HUD Section 242](https://hud.gov/federal_housing_administration/healthcare_facilities/section_242/About_242); premium table in [Federal Register 2025-11808](https://www.govinfo.gov/content/pkg/FR-2025-06-26/html/2025-11808.htm) | Jun 2025 | sourced |
| HUD Section 242 interest rate | 5.5% | none: set by the market for each loan | | placeholder |
| Bank loan rate | 7.25% | Bank prime rate after the Federal Reserve's December 9, 2026 increase ([H.15 / FRED](https://fred.stlouisfed.org/series/DPRIME) showed 7.00% through December 8) | Dec 10, 2026 | sourced |
| Bank loan term | 10 years | none | | placeholder |
| Bond rate, term | 5.44%, 30 years | Bond Buyer Revenue Bond Index (30-year revenue bonds rated about A1/A+), in [Piper Sandler's Weekly Healthcare Market Update](https://www.pipersandler.com/sites/default/files/document/whu113026.pdf). BBB hospitals pay more. | Nov 30, 2026 | sourced |
| Bond coverage bar | 3.0x | Fitch BBB median EBITDA debt service coverage: 2.0x (FY2022) and 4.0x (FY2021), averaged. "2023 Median Ratios: Not-for-Profit Hospitals and Healthcare Systems", July 2023, [public copy posted by the Vermont Legislature](https://legislature.vermont.gov/Documents/2026/Workgroups/Senate%20Health%20and%20Welfare/Bills/H.482/Witness%20Documents/H.482~Nancy%20Kane~2023%20Median%20Ratios-%20Not-for-Profit%20Hospitals%20and%20Healthcare%20Systems~5-6-2025.pdf) | FY2021–22 data | sourced |
| Bond typical debt load | 2.5% of revenue a year | Fitch BBB median maximum annual debt service as % of revenues: 2.5% in both FY2022 and FY2021 (same report, p. 7) | FY2021–22 data | sourced |
| Bond scale floor | $75M net patient revenue | none: no public minimum size was found. Fitch's BBB median revenue ($791M) is a midpoint of rated systems, not a floor. | | placeholder |
| NMTC rate, term | 5.0%, 20 years | none. The [CDFI Fund](https://www.cdfifund.gov/documents/data-releases) reports almost all NMTC investments carry below-market rates and interest-only periods; the credit's compliance period is 7 years. | | placeholder |
| Sale-leaseback rent yield | 7.05% | Average healthcare cap rate, Q2 2026 ([Northmarq](https://www.northmarq.com/insights/research/healthcare-vital-signs-investors-buying-income), Revista data; mostly medical office). No hospital figure is published, so hospital rents are likely higher. | Aug 2026 | sourced |
| Sale-leaseback rent floor | 5% of net patient revenue | "our rent typically represents approximately 5% to 7% of a hospital's net revenue": Medical Properties Trust's CEO, [Q2 2022 earnings call transcript](https://allmind.ai/earnings/event/bt_MPW_2022_Q2) | Aug 3, 2022 | sourced figure, use as a floor is an assumption |
| Sale-leaseback lease term | 20 years | Medical Properties Trust's recent hospital leases (15 and 20 years) | 2026 | sourced |
| Sale-leaseback coverage bar | 2.3x = 2.8 × (2.57 ÷ 3.09) | 2.8x: general acute care tenants' rent coverage before management fees (EBITDARM ÷ rent, 12 months to Q1 2026), [Medical Properties Trust 2Q 2026 supplemental](https://s206.q4cdn.com/146646187/files/doc_financials/2026/q2/2Q-2026-Supplemental-FINAL.pdf), p. 13. 2.57x and 3.09x: hospital landlords' median coverage after and before management fees, Stifel data in [The Appraisal Journal](https://appraisalinstitute.org/getmedia/b18daf18-9821-4783-9e7f-c072f75e4fff/taj_issue_4-23_feat1_leased_fee_ch_18.pdf), Issue 4 2023, p. 223. Typical coverage of current tenants, not an underwriting minimum. | Q1 2026; Mar 2019 | sourced figures, conversion is an assumption |
| Estimated interest rate | 4.44% (2024 file: 4.30%; 2023 file: 4.24%; 2022 file: 4.00%) | Median of booked interest ÷ long-term debt in the cost reports themselves (906 hospitals in the 2025 file; 1,484, 1,543 and 1,574 in the earlier ones), each year from its own file | each file | sourced (data) |
| Estimated loan principal | 3.43% of long-term debt a year | Median yearly fall in long-term debt in the cost reports themselves (1,652 comparisons between consecutive years), for hospitals that report no short-term notes. Using it as the principal a hospital owes is this tool's assumption. | 2022–2025 files | sourced figure (data), use is an assumption |
| Largest believable interest rate | 25% of long-term debt | None. Booked interest above this means the debt figure is too small to use, so principal is estimated from the interest | n/a | assumption |
| Medicaid cut | 14% | CBO via [KFF](https://www.kff.org/medicaid/allocating-cbos-estimates-of-federal-medicaid-spending-reductions-across-the-states-enacted-reconciliation-package/): $911B, 14% of federal Medicaid spending, 2025–2034 | 2025 law | anchored scenario |
| Volume drop | 11% | [Kaufman Hall National Hospital Flash Report, December 2020](https://www.kaufmanhall.com/sites/default/files/documents/2020-12/Dec.%202020%20National%20Hospital%20Flash%20Report_KaufmanHall.pdf): adjusted discharges −11.1%, January–November 2020 | 2020 | anchored scenario |
| Labor shock | 6% | [BLS Employment Cost Index](https://data.bls.gov/timeseries/CIU2026220000000I), private hospital wages and salaries: largest 12-month rise of the last ten years, 5.98% (year to Q3 2022) | 2016–2026 | anchored scenario |
| Variable cost share | 40% | none | | assumption |

What a change in any of these does: edit `config.yaml` and rerun phases 2–4 (or move the
sliders on the dashboard, for the stress settings). The tests in `tests/test_config.py` check that
every capital type carries a label, a source and, if sourced, a date.

## Website

The site is [bchen9996.github.io/hospital-capital-stress-test](https://bchen9996.github.io/hospital-capital-stress-test/).
GitHub Pages serves the `docs/` folder from the `main` branch. It is plain HTML, CSS and JavaScript with no build step. It
sets no cookies and loads nothing from other sites.

- **It covers every state at once.** Everything is recalculated in the visitor's browser when a slider moves. The link
  remembers the hospital and the settings, so a result can be shared.
- **To update it** after a change to the data or `config.yaml`, rerun the phases the change affects, run
  `python scripts/build_site.py`, then commit and push `docs/`.
- **The rules exist twice,** in Python and in `docs/js/model.js`. Change both together. `tests/test_site.py` runs both on
  every hospital at 23 slider settings and fails if any figure, match or reason differs. It needs
  [Node](https://nodejs.org) (checked with version 24).
- **The page's table of sources** is a shorter copy of the one above. Its values and the descriptions of the six loan
  rates come from `config.yaml`. The other descriptions are written in `src/hcap/site.py`, so update them there too.
- **Some figures are left out.** One outside `dashboard.meaningful_ranges` in `config.yaml`, such as an average building age
  of nine million years, reads "not meaningful" here and "n/a" on the dashboard. The CSV file has every figure as
  calculated.
- **To look at it on your own computer,** serve `docs/` with a local web server. Opening `index.html` as a file does not
  work, because browsers then block its data files.
- `docs/preview.png` is the picture shown when someone shares the link. Retake it if the opening screen changes.
- The state outlines ([us-atlas](https://github.com/topojson/us-atlas)) and the fonts (Public Sans, IBM Plex Mono) are
  saved in `docs/vendor/` with their licenses.

## Dashboard (Phase 5)

```bash
streamlit run app.py
```

- **State picker** at the top of the left sidebar. The page opens on `dashboard.default_state`
  (Missouri). The map zooms to the chosen state, and the counts, hospital list and table show
  that state only. Only that state is recalculated when a slider moves, so the page stays
  quick even for Texas (about 370 hospitals).
- **Map:** one dot per hospital, coloured by stressed headroom as a share of net patient
  revenue (red = negative, blue = positive, grey = cannot assess, or closed, merged or out of Medicare). The colour bands are
  `dashboard.headroom_margin_bands` in `config.yaml`. A dark ring marks a hospital that is part
  of a health system.
- **Click a dot** (or use the dropdown under the map) to see that hospital's metrics, its
  operating margin and debt coverage in each of the last three years (with the figures HUD's
  test used), its headroom under each scenario, what that payment could borrow, and its
  capital matches with the reason for every rung.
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
- 880 hospitals' interest is an estimate (long-term debt × the median rate in the file their report comes from).
- 1,170 hospitals' loan principal is an estimate, and probably a low one (see "Loan principal" in the
  [rules](#rules-applied-before-the-formulas)). Another 2,199 use short-term notes in its place.
- 609 of the 4,431 hospitals still open get no stressed headroom:
  - 551 have no baseline headroom. 494 of them have no usable interest figure and no usable
    long-term debt to estimate it from. The other 57 have no balance sheet of their own, unusable debt
    fields or an income statement too incomplete to give EBIDA.
  - 58 have a baseline but cannot be stressed, almost all because their Medicaid revenue
    cannot be estimated (no Worksheet S-10 figure and no Medicaid day count). Four of them have no usable patient revenue.
- 146 hospitals' figures come from the report before their newest, because the newest cannot be used (see
  [When the newest report cannot be used](#when-the-newest-report-cannot-be-used)).
