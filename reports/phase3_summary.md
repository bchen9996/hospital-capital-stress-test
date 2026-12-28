# Phase 3 stress test summary

4444 hospitals in scope; 3725 have every input needed.

## Headroom (extra annual payment the hospital could carry)

| measure      |   hospitals with a value |   negative |   median ($M) |   25th pct ($M) |   75th pct ($M) |
|:-------------|-------------------------:|-----------:|--------------:|----------------:|----------------:|
| baseline     |                     3786 |        965 |          4.65 |           -0.08 |           22.06 |
| medicaid_cut |                     3725 |       1082 |          3.52 |           -0.6  |           19.14 |
| volume_drop  |                     3725 |       1709 |          0.49 |           -4    |            8.18 |
| labor_shock  |                     3725 |       1191 |          2.98 |           -0.97 |           17.53 |
| combined     |                     3725 |       2197 |         -1.04 |           -9.03 |            3.78 |
| stressed     |                     3725 |       2197 |         -1.04 |           -9.03 |            3.78 |

## Which case sets stressed headroom

| lowest-headroom case   |   hospitals |
|:-----------------------|------------:|
| combined               |        3725 |

## Affordable principal at stressed headroom

Rates and terms come from config.yaml. Each is labelled sourced (with its date) or placeholder (no public figure exists). Market rates move, so check them before relying on them.

| capital type                                        | rate incl. fees   |   term (years) | basis                                             |   median principal, hospitals with positive stressed headroom ($M) |
|:----------------------------------------------------|:------------------|---------------:|:--------------------------------------------------|-------------------------------------------------------------------:|
| USDA Community Facilities loan                      | 4.75%             |             40 | rate sourced, term sourced (as of 2026-10-01)     |                                                              122.5 |
| CDFI / New Markets Tax Credit loan                  | 5.00%             |             20 | rate placeholder, term placeholder                |                                                               85.9 |
| HUD Section 242 insured mortgage                    | 6.20%             |             25 | rate placeholder, term sourced (as of 2025-06-26) |                                                               86.5 |
| Bank loan                                           | 7.25%             |             10 | rate sourced, term placeholder (as of 2026-12-10) |                                                               47.9 |
| Tax-exempt municipal bonds                          | 5.44%             |             30 | rate sourced, term sourced (as of 2026-11-30)     |                                                              100.9 |
| Sale-leaseback / REIT (rent treated as the payment) | 7.05%             |             20 | rate sourced, term sourced (as of 2026-08-26)     |                                                               72.8 |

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
| AL      |          85 |              76 |                  39 |                  58 |                  -2.8  |
| AR      |          75 |              64 |                  27 |                  52 |                  -1.76 |
| AZ      |          79 |              64 |                   5 |                  24 |                   1.46 |
| CA      |         316 |             241 |                  78 |                 177 |                 -10.5  |
| CO      |          83 |              76 |                  20 |                  50 |                  -2.55 |
| CT      |          27 |              18 |                   6 |                  16 |                 -16.04 |
| DC      |           6 |               5 |                   1 |                   3 |                  -8.67 |
| DE      |           6 |               6 |                   0 |                   4 |                  -1.42 |
| FL      |         181 |             120 |                  22 |                  48 |                   4.7  |
| GA      |         127 |             112 |                  21 |                  53 |                   0.45 |
| HI      |          20 |              18 |                   2 |                   6 |                   3.21 |
| IA      |         112 |             107 |                  11 |                  45 |                   0.9  |
| ID      |          43 |              41 |                  13 |                  32 |                  -2.05 |
| IL      |         170 |             150 |                  46 |                  83 |                  -1.95 |
| IN      |         114 |             104 |                  27 |                  53 |                  -0.3  |
| KS      |         130 |             115 |                  49 |                  95 |                  -1.3  |
| KY      |          88 |              73 |                   7 |                  28 |                   2.47 |
| LA      |         110 |              93 |                  24 |                  55 |                  -0.84 |
| MA      |          60 |              52 |                  25 |                  40 |                 -21.77 |
| MD      |          43 |              34 |                   4 |                  24 |                  -7.61 |
| ME      |          33 |              30 |                   7 |                  25 |                  -4.71 |
| MI      |         127 |             100 |                  21 |                  66 |                  -2.33 |
| MN      |         123 |             108 |                  18 |                  68 |                  -1    |
| MO      |          99 |              89 |                  29 |                  60 |                  -1.96 |
| MS      |          93 |              80 |                  25 |                  52 |                  -0.92 |
| MT      |          61 |              54 |                  14 |                  39 |                  -0.63 |
| NC      |         100 |              84 |                  11 |                  33 |                   4.03 |
| ND      |          44 |              35 |                  14 |                  31 |                  -0.98 |
| NE      |          88 |              80 |                  10 |                  42 |                  -0.06 |
| NH      |          26 |              23 |                   4 |                  10 |                   1.18 |
| NJ      |          61 |              58 |                  11 |                  34 |                  -7.58 |
| NM      |          40 |              30 |                   2 |                   6 |                   5.72 |
| NV      |          35 |              24 |                   4 |                  10 |                   1.87 |
| NY      |         153 |             137 |                  55 |                 109 |                 -18.79 |
| OH      |         149 |             128 |                  27 |                  72 |                  -1.31 |
| OK      |         117 |              99 |                  38 |                  60 |                  -0.54 |
| OR      |          57 |              38 |                  16 |                  31 |                  -6.74 |
| PA      |         149 |             134 |                  39 |                  69 |                  -0.78 |
| RI      |          10 |              10 |                   4 |                   7 |                  -8.76 |
| SC      |          53 |              37 |                   3 |                  15 |                   2.85 |
| SD      |          58 |              50 |                   7 |                  21 |                   0.33 |
| TN      |          93 |              81 |                  18 |                  47 |                  -0.73 |
| TX      |         366 |             287 |                  73 |                 124 |                   0.66 |
| UT      |          45 |              35 |                   6 |                  13 |                   0.64 |
| VA      |          72 |              56 |                  13 |                  30 |                  -1.38 |
| VT      |          14 |              14 |                   4 |                  11 |                  -4.1  |
| WA      |          86 |              71 |                  26 |                  65 |                  -4.87 |
| WI      |         123 |             104 |                  15 |                  41 |                   1.29 |
| WV      |          46 |              44 |                  10 |                  33 |                  -2.23 |
| WY      |          27 |              24 |                  12 |                  19 |                  -2.42 |