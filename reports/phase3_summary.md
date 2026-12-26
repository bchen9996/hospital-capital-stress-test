# Phase 3 stress test summary

4444 hospitals in scope; 3766 have every input needed.

## Headroom (extra annual payment the hospital could carry)

| measure      |   hospitals with a value |   negative |   median ($M) |   25th pct ($M) |   75th pct ($M) |
|:-------------|-------------------------:|-----------:|--------------:|----------------:|----------------:|
| baseline     |                     3827 |        953 |          4.75 |            0.03 |           22.72 |
| medicaid_cut |                     3766 |       1069 |          3.7  |           -0.52 |           19.69 |
| volume_drop  |                     3766 |       1693 |          0.62 |           -3.79 |            8.94 |
| labor_shock  |                     3766 |       1174 |          3.2  |           -0.89 |           18.15 |
| combined     |                     3766 |       2187 |         -0.93 |           -8.64 |            4.27 |
| stressed     |                     3766 |       2187 |         -0.93 |           -8.64 |            4.27 |

## Which case sets stressed headroom

| lowest-headroom case   |   hospitals |
|:-----------------------|------------:|
| combined               |        3759 |
| labor_shock            |           7 |

## Affordable principal at stressed headroom

Rates and terms come from config.yaml. Each is labelled sourced (with its date) or placeholder (no public figure exists). Market rates move, so check them before relying on them.

| capital type                                        | rate incl. fees   |   term (years) | basis                                             |   median principal, hospitals with positive stressed headroom ($M) |
|:----------------------------------------------------|:------------------|---------------:|:--------------------------------------------------|-------------------------------------------------------------------:|
| USDA Community Facilities loan                      | 4.75%             |             40 | rate sourced, term sourced (as of 2026-10-01)     |                                                              124.2 |
| CDFI / New Markets Tax Credit loan                  | 5.00%             |             20 | rate placeholder, term placeholder                |                                                               87.1 |
| HUD Section 242 insured mortgage                    | 6.20%             |             25 | rate placeholder, term sourced (as of 2025-06-26) |                                                               87.7 |
| Bank loan                                           | 7.25%             |             10 | rate sourced, term placeholder (as of 2026-12-10) |                                                               48.6 |
| Tax-exempt municipal bonds                          | 5.44%             |             30 | rate sourced, term sourced (as of 2026-11-30)     |                                                              102.3 |
| Sale-leaseback / REIT (rent treated as the payment) | 7.05%             |             20 | rate sourced, term sourced (as of 2026-08-26)     |                                                               73.8 |

- **USDA Community Facilities loan:** USDA Rural Development Community Facilities direct loan rates for Oct 1 - Dec 31, 2026: market 4.750% (intermediate 4.625%, poverty 4.500%; the market tier is used as the cautious choice). Term: up to 40 years, or less if the facility's useful life or state law is shorter.
- **CDFI / New Markets Tax Credit loan:** No public rate or term. The CDFI Fund reports that almost all NMTC investments carry below-market rates (about 98%) and interest-only periods (about 97%); the tax credit's compliance period is 7 years. Real NMTC deals do not fit a level-payment loan.
- **HUD Section 242 insured mortgage:** Interest rate: no public quote (set by the market for each loan). Annual mortgage insurance premium 0.70% (70 basis points), FHA Office of Healthcare Programs premium table, Federal Register notice 2025-11808 (June 26, 2025), unchanged since 2016. Term: up to 25 years (HUD Section 242 program description).
- **Bank loan:** Bank prime loan rate, 7.25% from Dec 10, 2026, after the Federal Reserve's Dec 9 increase (Federal Reserve H.15 showed 7.00% through Dec 8). Real hospital loans are priced off prime or SOFR plus a spread. Term: no public figure.
- **Tax-exempt municipal bonds:** Bond Buyer Revenue Bond Index, 5.44% (25 revenue bonds with 30-year maturities, average rating about A1/A+), via Piper Sandler's Weekly Healthcare Market Update, Nov 30, 2026. BBB-rated hospitals pay more than this. Term matches the index's 30-year maturities.
- **Sale-leaseback / REIT (rent treated as the payment):** Rent yield: average healthcare cap rate 7.05% in Q2 2026 (Northmarq, data from Revista; mostly medical office, no hospital-specific figure is published, so hospital rents are likely higher). Term: Medical Properties Trust's recent hospital leases run 15 and 20 years.

## By state

| state   |   hospitals |   with_headroom |   negative_baseline |   negative_stressed |   median stressed ($M) |
|:--------|------------:|----------------:|--------------------:|--------------------:|-----------------------:|
| AK      |          21 |              12 |                   2 |                   8 |                  -5.03 |
| AL      |          85 |              76 |                  37 |                  55 |                  -2.58 |
| AR      |          75 |              66 |                  28 |                  54 |                  -1.91 |
| AZ      |          79 |              64 |                   4 |                  23 |                   1.74 |
| CA      |         316 |             248 |                  78 |                 179 |                  -8.93 |
| CO      |          83 |              76 |                  20 |                  50 |                  -2.55 |
| CT      |          27 |              18 |                   6 |                  16 |                 -16.04 |
| DC      |           6 |               5 |                   1 |                   3 |                  -8.67 |
| DE      |           6 |               6 |                   0 |                   3 |                   2.3  |
| FL      |         181 |             120 |                  22 |                  48 |                   4.7  |
| GA      |         127 |             115 |                  23 |                  54 |                   0.57 |
| HI      |          20 |              20 |                   4 |                   8 |                   2.68 |
| IA      |         112 |             107 |                  11 |                  45 |                   1.04 |
| ID      |          43 |              41 |                  13 |                  31 |                  -2.05 |
| IL      |         170 |             156 |                  48 |                  87 |                  -2.04 |
| IN      |         114 |             104 |                  26 |                  53 |                  -0.3  |
| KS      |         130 |             115 |                  47 |                  95 |                  -1.3  |
| KY      |          88 |              73 |                   6 |                  27 |                   2.47 |
| LA      |         110 |              93 |                  22 |                  52 |                  -0.68 |
| MA      |          60 |              54 |                  22 |                  41 |                 -19.91 |
| MD      |          43 |              35 |                   3 |                  24 |                  -7.02 |
| ME      |          33 |              30 |                   7 |                  25 |                  -4.71 |
| MI      |         127 |             101 |                  21 |                  66 |                  -2.3  |
| MN      |         123 |             108 |                  17 |                  67 |                  -0.86 |
| MO      |          99 |              89 |                  29 |                  59 |                  -1.95 |
| MS      |          93 |              80 |                  24 |                  52 |                  -0.88 |
| MT      |          61 |              56 |                  16 |                  39 |                  -0.65 |
| NC      |         100 |              86 |                  12 |                  34 |                   4.05 |
| ND      |          44 |              35 |                  13 |                  29 |                  -0.94 |
| NE      |          88 |              80 |                  10 |                  41 |                  -0.03 |
| NH      |          26 |              23 |                   4 |                  10 |                   1.35 |
| NJ      |          61 |              60 |                  11 |                  35 |                  -7.85 |
| NM      |          40 |              30 |                   2 |                   6 |                   6.28 |
| NV      |          35 |              24 |                   4 |                  10 |                   1.88 |
| NY      |         153 |             142 |                  55 |                 110 |                 -15.59 |
| OH      |         149 |             128 |                  27 |                  70 |                  -0.77 |
| OK      |         117 |              99 |                  34 |                  57 |                  -0.48 |
| OR      |          57 |              38 |                  16 |                  30 |                  -6.63 |
| PA      |         149 |             134 |                  38 |                  68 |                  -0.44 |
| RI      |          10 |              10 |                   4 |                   7 |                  -8.2  |
| SC      |          53 |              37 |                   3 |                  13 |                   5.32 |
| SD      |          58 |              50 |                   7 |                  21 |                   0.38 |
| TN      |          93 |              81 |                  18 |                  47 |                  -0.68 |
| TX      |         366 |             287 |                  70 |                 120 |                   0.99 |
| UT      |          45 |              35 |                   6 |                  13 |                   1.06 |
| VA      |          72 |              56 |                  13 |                  30 |                  -1.37 |
| VT      |          14 |              14 |                   4 |                  11 |                  -4.09 |
| WA      |          86 |              71 |                  23 |                  62 |                  -4.34 |
| WI      |         123 |             110 |                  21 |                  47 |                   1.12 |
| WV      |          46 |              44 |                  10 |                  33 |                  -2.11 |
| WY      |          27 |              24 |                  11 |                  19 |                  -2.36 |