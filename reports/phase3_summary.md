# Phase 3 stress test summary

4442 hospitals in scope. The 50 that closed, merged or left Medicare are left out of this summary. Of the other 4392, 3690 have every input needed.

## Headroom (extra annual payment the hospital could carry)

| measure      |   hospitals with a value |   negative |   median ($M) |   25th pct ($M) |   75th pct ($M) |
|:-------------|-------------------------:|-----------:|--------------:|----------------:|----------------:|
| baseline     |                     3751 |        946 |          4.68 |           -0.03 |           22.18 |
| medicaid_cut |                     3690 |       1061 |          3.57 |           -0.57 |           19.29 |
| volume_drop  |                     3690 |       1687 |          0.51 |           -3.9  |            8.19 |
| labor_shock  |                     3690 |       1169 |          3.03 |           -0.94 |           17.69 |
| combined     |                     3690 |       2172 |         -1.03 |           -8.81 |            3.74 |
| stressed     |                     3690 |       2172 |         -1.03 |           -8.81 |            3.74 |

## Which case sets stressed headroom

| lowest-headroom case   |   hospitals |
|:-----------------------|------------:|
| combined               |        3690 |

## Affordable principal at stressed headroom

Rates and terms come from config.yaml. Each is labelled sourced (with its date) or placeholder (no public figure exists). Market rates move, so check them before relying on them.

| capital type                                        | rate incl. fees   |   term (years) | basis                                             |   median principal, hospitals with positive stressed headroom ($M) |
|:----------------------------------------------------|:------------------|---------------:|:--------------------------------------------------|-------------------------------------------------------------------:|
| USDA Community Facilities loan                      | 4.75%             |             40 | rate sourced, term sourced (as of 2026-10-01)     |                                                              120.4 |
| CDFI / New Markets Tax Credit loan                  | 5.00%             |             20 | rate placeholder, term placeholder                |                                                               84.5 |
| HUD Section 242 insured mortgage                    | 6.20%             |             25 | rate placeholder, term sourced (as of 2025-06-26) |                                                               85   |
| Bank loan                                           | 7.25%             |             10 | rate sourced, term placeholder (as of 2026-12-10) |                                                               47.1 |
| Tax-exempt municipal bonds                          | 5.44%             |             30 | rate sourced, term sourced (as of 2026-11-30)     |                                                               99.1 |
| Sale-leaseback / REIT (rent treated as the payment) | 7.05%             |             20 | rate sourced, term sourced (as of 2026-08-26)     |                                                               71.5 |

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
| AL      |          83 |              74 |                  38 |                  56 |                  -2.8  |
| AR      |          74 |              63 |                  27 |                  51 |                  -1.82 |
| AZ      |          79 |              64 |                   5 |                  24 |                   1.46 |
| CA      |         309 |             239 |                  77 |                 175 |                 -10.5  |
| CO      |          82 |              75 |                  19 |                  49 |                  -2.45 |
| CT      |          26 |              18 |                   6 |                  16 |                 -16.04 |
| DC      |           5 |               4 |                   1 |                   2 |                   2.37 |
| DE      |           6 |               6 |                   0 |                   4 |                  -1.41 |
| FL      |         178 |             117 |                  21 |                  47 |                   4.63 |
| GA      |         127 |             112 |                  21 |                  53 |                   0.45 |
| HI      |          20 |              18 |                   2 |                   6 |                   3.21 |
| IA      |         111 |             106 |                  10 |                  44 |                   0.95 |
| ID      |          43 |              41 |                  13 |                  32 |                  -2.05 |
| IL      |         169 |             150 |                  46 |                  83 |                  -1.95 |
| IN      |         110 |             101 |                  27 |                  53 |                  -0.45 |
| KS      |         129 |             114 |                  48 |                  94 |                  -1.27 |
| KY      |          88 |              73 |                   7 |                  28 |                   2.47 |
| LA      |         110 |              93 |                  24 |                  55 |                  -0.84 |
| MA      |          56 |              48 |                  23 |                  38 |                 -23.33 |
| MD      |          43 |              34 |                   4 |                  24 |                  -7.61 |
| ME      |          31 |              29 |                   7 |                  24 |                  -4.65 |
| MI      |         126 |             100 |                  21 |                  66 |                  -2.33 |
| MN      |         122 |             107 |                  18 |                  67 |                  -0.96 |
| MO      |          98 |              88 |                  28 |                  59 |                  -1.95 |
| MS      |          91 |              78 |                  24 |                  50 |                  -0.88 |
| MT      |          61 |              54 |                  14 |                  39 |                  -0.63 |
| NC      |         100 |              84 |                  11 |                  33 |                   4.03 |
| ND      |          44 |              35 |                  14 |                  31 |                  -0.98 |
| NE      |          88 |              80 |                  10 |                  42 |                  -0.06 |
| NH      |          26 |              23 |                   4 |                  10 |                   1.18 |
| NJ      |          61 |              58 |                  11 |                  34 |                  -7.58 |
| NM      |          40 |              30 |                   2 |                   6 |                   5.72 |
| NV      |          34 |              23 |                   3 |                   9 |                   2.84 |
| NY      |         153 |             137 |                  55 |                 109 |                 -18.79 |
| OH      |         149 |             128 |                  27 |                  73 |                  -1.67 |
| OK      |         115 |              99 |                  38 |                  60 |                  -0.54 |
| OR      |          57 |              38 |                  16 |                  31 |                  -6.74 |
| PA      |         146 |             131 |                  37 |                  67 |                  -0.57 |
| RI      |          10 |              10 |                   4 |                   7 |                  -8.76 |
| SC      |          51 |              37 |                   3 |                  15 |                   2.85 |
| SD      |          58 |              50 |                   7 |                  21 |                   0.33 |
| TN      |          92 |              80 |                  17 |                  46 |                  -0.69 |
| TX      |         361 |             284 |                  70 |                 121 |                   0.85 |
| UT      |          45 |              35 |                   6 |                  13 |                   0.64 |
| VA      |          72 |              56 |                  13 |                  30 |                  -1.38 |
| VT      |          14 |              14 |                   4 |                  11 |                  -4.1  |
| WA      |          85 |              70 |                  25 |                  64 |                  -4.69 |
| WI      |         122 |             104 |                  15 |                  41 |                   1.29 |
| WV      |          45 |              43 |                  10 |                  33 |                  -2.27 |
| WY      |          26 |              23 |                  11 |                  18 |                  -2.58 |