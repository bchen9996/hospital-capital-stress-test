# Phase 3 stress test summary

4444 hospitals in scope; 3768 have every input needed.

## Headroom (extra annual payment the hospital could carry)

| measure      |   hospitals with a value |   negative |   median ($M) |   25th pct ($M) |   75th pct ($M) |
|:-------------|-------------------------:|-----------:|--------------:|----------------:|----------------:|
| baseline     |                     3827 |        904 |          5.16 |            0.24 |           24.99 |
| medicaid_cut |                     3768 |       1013 |          4.14 |           -0.28 |           21.87 |
| volume_drop  |                     3768 |       1585 |          1.06 |           -3.08 |           10.7  |
| labor_shock  |                     3768 |       1111 |          3.7  |           -0.61 |           20.41 |
| combined     |                     3768 |       2081 |         -0.58 |           -7.34 |            5.83 |
| stressed     |                     3768 |       2081 |         -0.58 |           -7.34 |            5.83 |

## Which case sets stressed headroom

| lowest-headroom case   |   hospitals |
|:-----------------------|------------:|
| combined               |        3759 |
| labor_shock            |           9 |

## Affordable principal at stressed headroom

Rates and terms come from config.yaml. Each is labelled sourced (with its date) or placeholder (no public figure exists). Market rates move, so check them before relying on them.

| capital type                                        | rate incl. fees   |   term (years) | basis                                             |   median principal, hospitals with positive stressed headroom ($M) |
|:----------------------------------------------------|:------------------|---------------:|:--------------------------------------------------|-------------------------------------------------------------------:|
| USDA Community Facilities loan                      | 4.75%             |             40 | rate sourced, term sourced (as of 2026-10-01)     |                                                              132.2 |
| CDFI / New Markets Tax Credit loan                  | 5.00%             |             20 | rate placeholder, term placeholder                |                                                               92.8 |
| HUD Section 242 insured mortgage                    | 6.20%             |             25 | rate placeholder, term sourced (as of 2025-06-26) |                                                               93.4 |
| Bank loan                                           | 7.25%             |             10 | rate sourced, term placeholder (as of 2026-12-10) |                                                               51.7 |
| Tax-exempt municipal bonds                          | 5.44%             |             30 | rate sourced, term sourced (as of 2026-11-30)     |                                                              108.9 |
| Sale-leaseback / REIT (rent treated as the payment) | 7.05%             |             20 | rate sourced, term sourced (as of 2026-08-26)     |                                                               78.6 |

- **USDA Community Facilities loan:** USDA Rural Development Community Facilities direct loan rates for Oct 1 - Dec 31, 2026: market 4.750% (intermediate 4.625%, poverty 4.500%; the market tier is used as the cautious choice). Term: up to 40 years, or less if the facility's useful life or state law is shorter.
- **CDFI / New Markets Tax Credit loan:** No public rate or term. The CDFI Fund reports that almost all NMTC investments carry below-market rates (about 98%) and interest-only periods (about 97%); the tax credit's compliance period is 7 years. Real NMTC deals do not fit a level-payment loan.
- **HUD Section 242 insured mortgage:** Interest rate: no public quote (set by the market for each loan). Annual mortgage insurance premium 0.70% (70 basis points), FHA Office of Healthcare Programs premium table, Federal Register notice 2025-11808 (June 26, 2025), unchanged since 2016. Term: up to 25 years (HUD Section 242 program description).
- **Bank loan:** Bank prime loan rate, 7.25% from Dec 10, 2026, after the Federal Reserve's Dec 9 increase (Federal Reserve H.15 showed 7.00% through Dec 8). Real hospital loans are priced off prime or SOFR plus a spread. Term: no public figure.
- **Tax-exempt municipal bonds:** Bond Buyer Revenue Bond Index, 5.44% (25 revenue bonds with 30-year maturities, average rating about A1/A+), via Piper Sandler's Weekly Healthcare Market Update, Nov 30, 2026. BBB-rated hospitals pay more than this. Term matches the index's 30-year maturities.
- **Sale-leaseback / REIT (rent treated as the payment):** Rent yield: average healthcare cap rate 7.05% in Q2 2026 (Northmarq, data from Revista; mostly medical office, no hospital-specific figure is published, so hospital rents are likely higher). Term: Medical Properties Trust's recent hospital leases run 15 and 20 years.

## By state

| state   |   hospitals |   with_headroom |   negative_baseline |   negative_stressed |   median stressed ($M) |
|:--------|------------:|----------------:|--------------------:|--------------------:|-----------------------:|
| AK      |          21 |              12 |                   2 |                   7 |                  -3.56 |
| AL      |          85 |              76 |                  35 |                  54 |                  -2.5  |
| AR      |          75 |              66 |                  27 |                  52 |                  -1.52 |
| AZ      |          79 |              64 |                   4 |                  20 |                   3.63 |
| CA      |         316 |             248 |                  74 |                 175 |                  -7.52 |
| CO      |          83 |              76 |                  17 |                  47 |                  -1.79 |
| CT      |          27 |              18 |                   6 |                  14 |                 -10.27 |
| DC      |           6 |               5 |                   1 |                   3 |                  -8.67 |
| DE      |           6 |               6 |                   0 |                   3 |                   2.8  |
| FL      |         181 |             120 |                  21 |                  47 |                   5.82 |
| GA      |         127 |             115 |                  22 |                  49 |                   1.28 |
| HI      |          20 |              20 |                   3 |                   6 |                   3.67 |
| IA      |         112 |             107 |                   9 |                  40 |                   1.21 |
| ID      |          43 |              41 |                  12 |                  30 |                  -2.05 |
| IL      |         170 |             156 |                  44 |                  83 |                  -1    |
| IN      |         114 |             104 |                  24 |                  49 |                   0.78 |
| KS      |         130 |             115 |                  46 |                  89 |                  -1.14 |
| KY      |          88 |              73 |                   6 |                  26 |                   2.93 |
| LA      |         110 |              93 |                  21 |                  50 |                  -0.56 |
| MA      |          60 |              54 |                  19 |                  38 |                 -15.67 |
| MD      |          43 |              35 |                   3 |                  22 |                  -6.3  |
| ME      |          33 |              30 |                   7 |                  24 |                  -3.66 |
| MI      |         127 |             101 |                  18 |                  55 |                  -0.87 |
| MN      |         123 |             109 |                  14 |                  65 |                  -0.7  |
| MO      |          99 |              89 |                  29 |                  57 |                  -1.77 |
| MS      |          93 |              80 |                  24 |                  52 |                  -0.78 |
| MT      |          61 |              56 |                  15 |                  38 |                  -0.62 |
| NC      |         100 |              86 |                  11 |                  32 |                   4.46 |
| ND      |          44 |              35 |                  12 |                  28 |                  -0.9  |
| NE      |          88 |              80 |                  10 |                  36 |                   0.13 |
| NH      |          26 |              23 |                   4 |                  10 |                   2.41 |
| NJ      |          61 |              60 |                  11 |                  34 |                  -5.36 |
| NM      |          40 |              30 |                   2 |                   6 |                   8.06 |
| NV      |          35 |              24 |                   4 |                  10 |                   2.9  |
| NY      |         153 |             142 |                  51 |                 101 |                 -10.42 |
| OH      |         149 |             128 |                  26 |                  70 |                  -0.72 |
| OK      |         117 |              99 |                  33 |                  57 |                  -0.48 |
| OR      |          57 |              38 |                  16 |                  30 |                  -5.25 |
| PA      |         149 |             134 |                  38 |                  67 |                  -0.05 |
| RI      |          10 |              10 |                   4 |                   7 |                  -6.3  |
| SC      |          53 |              37 |                   3 |                  10 |                   7.93 |
| SD      |          58 |              50 |                   5 |                  21 |                   0.43 |
| TN      |          93 |              81 |                  18 |                  47 |                  -0.68 |
| TX      |         366 |             287 |                  69 |                 118 |                   1.42 |
| UT      |          45 |              35 |                   6 |                  12 |                   1.06 |
| VA      |          72 |              56 |                  12 |                  27 |                   1.97 |
| VT      |          14 |              14 |                   4 |                  10 |                  -3.53 |
| WA      |          86 |              71 |                  23 |                  59 |                  -3.86 |
| WI      |         123 |             111 |                  20 |                  46 |                   1.51 |
| WV      |          46 |              44 |                   9 |                  29 |                  -1.94 |
| WY      |          27 |              24 |                  10 |                  19 |                  -2.22 |