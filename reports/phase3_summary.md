# Phase 3 stress test summary

4458 hospitals in scope. The 50 that closed, merged or left Medicare are left out of this summary. Of the other 4408, 3831 have every input needed.

## Headroom (extra annual payment the hospital could carry)

| measure      |   hospitals with a value |   negative |   median ($M) |   25th pct ($M) |   75th pct ($M) |
|:-------------|-------------------------:|-----------:|--------------:|----------------:|----------------:|
| baseline     |                     3877 |        979 |          4.73 |           -0.03 |           22.56 |
| medicaid_cut |                     3831 |       1104 |          3.6  |           -0.58 |           19.39 |
| volume_drop  |                     3831 |       1749 |          0.5  |           -3.91 |            8.29 |
| labor_shock  |                     3831 |       1212 |          3.08 |           -0.94 |           17.75 |
| combined     |                     3831 |       2253 |         -1.02 |           -8.77 |            3.92 |
| stressed     |                     3831 |       2253 |         -1.02 |           -8.77 |            3.92 |

## Which case sets stressed headroom

| lowest-headroom case   |   hospitals |
|:-----------------------|------------:|
| combined               |        3831 |

## Affordable principal at stressed headroom

Rates and terms come from config.yaml. Each is labelled sourced (with its date) or placeholder (no public figure exists). Market rates move, so check them before relying on them.

| capital type                                        | rate incl. fees   |   term (years) | basis                                             |   median principal, hospitals with positive stressed headroom ($M) |
|:----------------------------------------------------|:------------------|---------------:|:--------------------------------------------------|-------------------------------------------------------------------:|
| USDA Community Facilities loan                      | 4.75%             |             40 | rate sourced, term sourced (as of 2026-10-01)     |                                                              123.6 |
| CDFI / New Markets Tax Credit loan                  | 5.00%             |             20 | rate placeholder, term placeholder                |                                                               86.7 |
| HUD Section 242 insured mortgage                    | 6.20%             |             25 | rate placeholder, term sourced (as of 2025-06-26) |                                                               87.3 |
| Bank loan                                           | 7.25%             |             10 | rate sourced, term placeholder (as of 2026-12-10) |                                                               48.3 |
| Tax-exempt municipal bonds                          | 5.44%             |             30 | rate sourced, term sourced (as of 2026-11-30)     |                                                              101.8 |
| Sale-leaseback / REIT (rent treated as the payment) | 7.05%             |             20 | rate sourced, term sourced (as of 2026-08-26)     |                                                               73.4 |

- **USDA Community Facilities loan:** USDA Rural Development Community Facilities direct loan rates for Oct 1 - Dec 31, 2026: market 4.750% (intermediate 4.625%, poverty 4.500%; the market tier is used as the cautious choice). Term: up to 40 years, or less if the facility's useful life or state law is shorter.
- **CDFI / New Markets Tax Credit loan:** No public rate or term was found. The CDFI Fund reports that almost all NMTC investments carry below-market rates and interest-only periods; the tax credit's compliance period is 7 years. Real NMTC deals do not fit a level-payment loan.
- **HUD Section 242 insured mortgage:** Interest rate: no public figure was found (the market sets it for each loan). Annual mortgage insurance premium 0.70% (70 basis points), FHA Office of Healthcare Programs premium table, Federal Register notice 2025-11808 (June 26, 2025), unchanged since 2016. Term: up to 25 years (HUD Section 242 program description).
- **Bank loan:** Bank prime loan rate, 7.25% from Dec 10, 2026, after the Federal Reserve's Dec 9 increase (Federal Reserve H.15 showed 7.00% through Dec 8). Real hospital loans are priced off prime or SOFR plus a spread. Term: no public figure was found.
- **Tax-exempt municipal bonds:** Bond Buyer Revenue Bond Index, 5.44% (25 revenue bonds with 30-year maturities, average rating about A1/A+), via Piper Sandler's Weekly Healthcare Market Update, Nov 30, 2026. BBB-rated hospitals pay more than this. Term matches the index's 30-year maturities.
- **Sale-leaseback / REIT (rent treated as the payment):** Rent yield: average healthcare cap rate 7.05% in Q2 2026 (Northmarq, data from Revista; mostly medical office, no hospital-specific figure is published, so hospital rents are likely higher). Term: Medical Properties Trust's recent hospital leases run 15 and 20 years.

## By state

| state   |   hospitals |   with_headroom |   negative_baseline |   negative_stressed |   median stressed ($M) |
|:--------|------------:|----------------:|--------------------:|--------------------:|-----------------------:|
| AK      |          21 |              12 |                   2 |                   8 |                  -5.03 |
| AL      |          83 |              75 |                  39 |                  57 |                  -2.88 |
| AR      |          75 |              67 |                  30 |                  55 |                  -2.01 |
| AZ      |          81 |              67 |                   7 |                  27 |                   1.19 |
| CA      |         310 |             248 |                  80 |                 182 |                 -10.32 |
| CO      |          82 |              76 |                  19 |                  50 |                  -2.55 |
| CT      |          26 |              22 |                   8 |                  20 |                 -15.29 |
| DC      |           5 |               4 |                   1 |                   2 |                   2.37 |
| DE      |           6 |               6 |                   0 |                   4 |                  -1.41 |
| FL      |         178 |             122 |                  20 |                  47 |                   4.84 |
| GA      |         127 |             113 |                  21 |                  53 |                   0.52 |
| HI      |          20 |              18 |                   2 |                   6 |                   3.21 |
| IA      |         111 |             107 |                   9 |                  45 |                   0.9  |
| ID      |          43 |              42 |                  14 |                  33 |                  -2.12 |
| IL      |         169 |             152 |                  47 |                  85 |                  -1.95 |
| IN      |         111 |             102 |                  27 |                  53 |                  -0.4  |
| KS      |         129 |             119 |                  51 |                  99 |                  -1.18 |
| KY      |          89 |              75 |                   8 |                  29 |                   2.47 |
| LA      |         110 |              93 |                  24 |                  55 |                  -0.84 |
| MA      |          56 |              53 |                  23 |                  42 |                 -20.41 |
| MD      |          43 |              36 |                   4 |                  25 |                  -7.61 |
| ME      |          31 |              29 |                   7 |                  24 |                  -4.65 |
| MI      |         126 |             112 |                  23 |                  70 |                  -2.26 |
| MN      |         122 |             111 |                  18 |                  70 |                  -0.96 |
| MO      |          98 |              90 |                  29 |                  60 |                  -1.95 |
| MS      |          91 |              80 |                  26 |                  52 |                  -0.92 |
| MT      |          61 |              54 |                  14 |                  39 |                  -0.63 |
| NC      |         100 |              89 |                  12 |                  36 |                   3.9  |
| ND      |          44 |              40 |                  16 |                  34 |                  -0.96 |
| NE      |          88 |              84 |                  10 |                  44 |                  -0.06 |
| NH      |          26 |              23 |                   4 |                  10 |                   1.18 |
| NJ      |          61 |              58 |                  11 |                  34 |                  -7.58 |
| NM      |          40 |              31 |                   2 |                   6 |                   6.19 |
| NV      |          34 |              25 |                   3 |                  11 |                   0.91 |
| NY      |         153 |             143 |                  59 |                 115 |                 -18.51 |
| OH      |         149 |             134 |                  27 |                  74 |                  -0.91 |
| OK      |         115 |             102 |                  38 |                  62 |                  -0.52 |
| OR      |          57 |              39 |                  17 |                  32 |                  -6.86 |
| PA      |         146 |             134 |                  38 |                  70 |                  -0.8  |
| RI      |          10 |              10 |                   4 |                   7 |                  -8.76 |
| SC      |          52 |              44 |                   3 |                  18 |                   3.23 |
| SD      |          58 |              53 |                   7 |                  23 |                   0.32 |
| TN      |          93 |              83 |                  17 |                  46 |                  -0.48 |
| TX      |         362 |             297 |                  73 |                 126 |                   0.99 |
| UT      |          45 |              35 |                   6 |                  13 |                   0.64 |
| VA      |          79 |              64 |                  13 |                  32 |                  -0.21 |
| VT      |          14 |              14 |                   4 |                  11 |                  -4.1  |
| WA      |          85 |              72 |                  26 |                  65 |                  -4.69 |
| WI      |         122 |             105 |                  15 |                  41 |                   1.34 |
| WV      |          45 |              43 |                  10 |                  33 |                  -2.27 |
| WY      |          26 |              24 |                  11 |                  18 |                  -2.42 |