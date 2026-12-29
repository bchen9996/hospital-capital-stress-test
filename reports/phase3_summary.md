# Phase 3 stress test summary

4482 hospitals in scope. The 51 that closed, merged or left Medicare are left out of this summary. Of the other 4431, 3822 have every input needed.

## Headroom (extra annual payment the hospital could carry)

| measure      |   hospitals with a value |   negative |   median ($M) |   25th pct ($M) |   75th pct ($M) |
|:-------------|-------------------------:|-----------:|--------------:|----------------:|----------------:|
| baseline     |                     3880 |        960 |          5.23 |            0.05 |           24.76 |
| medicaid_cut |                     3822 |       1080 |          4.05 |           -0.52 |           21.42 |
| volume_drop  |                     3822 |       1679 |          0.79 |           -3.6  |           10.48 |
| labor_shock  |                     3822 |       1186 |          3.71 |           -0.86 |           19.55 |
| combined     |                     3822 |       2170 |         -0.81 |           -8.16 |            5.39 |
| stressed     |                     3822 |       2170 |         -0.81 |           -8.16 |            5.39 |

## Which case sets stressed headroom

| lowest-headroom case   |   hospitals |
|:-----------------------|------------:|
| combined               |        3822 |

## Affordable principal at stressed headroom

Rates and terms come from config.yaml. Each is labelled sourced (with its date) or placeholder (no public figure exists). Market rates move, so check them before relying on them.

| capital type                                        | rate incl. fees   |   term (years) | basis                                             |   median principal, hospitals with positive stressed headroom ($M) |
|:----------------------------------------------------|:------------------|---------------:|:--------------------------------------------------|-------------------------------------------------------------------:|
| USDA Community Facilities loan                      | 4.75%             |             40 | rate sourced, term sourced (as of 2026-10-01)     |                                                              142.3 |
| CDFI / New Markets Tax Credit loan                  | 5.00%             |             20 | rate placeholder, term placeholder                |                                                               99.9 |
| HUD Section 242 insured mortgage                    | 6.20%             |             25 | rate placeholder, term sourced (as of 2025-06-26) |                                                              100.5 |
| Bank loan                                           | 7.25%             |             10 | rate sourced, term placeholder (as of 2026-12-10) |                                                               55.6 |
| Tax-exempt municipal bonds                          | 5.44%             |             30 | rate sourced, term sourced (as of 2026-11-30)     |                                                              117.2 |
| Sale-leaseback / REIT (rent treated as the payment) | 7.05%             |             20 | rate sourced, term sourced (as of 2026-08-26)     |                                                               84.6 |

- **USDA Community Facilities loan:** USDA Rural Development Community Facilities direct loan rates for Oct 1 - Dec 31, 2026: market 4.750% (intermediate 4.625%, poverty 4.500%; the market tier is used as the cautious choice). Term: up to 40 years, or less if the facility's useful life or state law is shorter.
- **CDFI / New Markets Tax Credit loan:** No public rate or term was found. The CDFI Fund reports that almost all NMTC investments carry below-market rates and interest-only periods; the tax credit's compliance period is 7 years. Real NMTC deals do not fit a level-payment loan.
- **HUD Section 242 insured mortgage:** Interest rate: no public figure was found (the market sets it for each loan). Annual mortgage insurance premium 0.70% (70 basis points), FHA Office of Healthcare Programs premium table, Federal Register notice 2025-11808 (June 26, 2025), unchanged since 2016. Term: up to 25 years (HUD Section 242 program description).
- **Bank loan:** Bank prime loan rate, 7.25% from Dec 10, 2026, after the Federal Reserve's Dec 9 increase (Federal Reserve H.15 showed 7.00% through Dec 8). Real hospital loans are priced off prime or SOFR plus a spread. Term: no public figure was found.
- **Tax-exempt municipal bonds:** Bond Buyer Revenue Bond Index, 5.44% (25 revenue bonds with 30-year maturities, average rating about A1/A+), via Piper Sandler's Weekly Healthcare Market Update, Nov 30, 2026. BBB-rated hospitals pay more than this. Term matches the index's 30-year maturities.
- **Sale-leaseback / REIT (rent treated as the payment):** Rent yield: average healthcare cap rate 7.05% in Q2 2026 (Northmarq, data from Revista; mostly medical office, no hospital-specific figure is published, so hospital rents are likely higher). Term: Medical Properties Trust's recent hospital leases run 15 and 20 years.

## By state

| state   |   hospitals |   with_headroom |   negative_baseline |   negative_stressed |   median stressed ($M) |
|:--------|------------:|----------------:|--------------------:|--------------------:|-----------------------:|
| AK      |          21 |              12 |                   1 |                   5 |                   3.9  |
| AL      |          83 |              75 |                  42 |                  60 |                  -3.66 |
| AR      |          75 |              66 |                  29 |                  51 |                  -1.57 |
| AZ      |          83 |              70 |                  12 |                  30 |                   2.38 |
| CA      |         309 |             245 |                  79 |                 168 |                  -8.68 |
| CO      |          82 |              74 |                  15 |                  55 |                  -2.92 |
| CT      |          26 |              18 |                   8 |                  16 |                 -14.11 |
| DC      |           5 |               4 |                   1 |                   2 |                   2.37 |
| DE      |           6 |               6 |                   0 |                   4 |                  -1.74 |
| FL      |         180 |             124 |                  30 |                  57 |                   1.59 |
| GA      |         128 |             115 |                  26 |                  56 |                   0.53 |
| HI      |          20 |              19 |                   3 |                   7 |                   2.15 |
| IA      |         111 |             107 |                  10 |                  43 |                   0.89 |
| ID      |          43 |              41 |                  14 |                  34 |                  -2.05 |
| IL      |         169 |             154 |                  42 |                  86 |                  -1.43 |
| IN      |         111 |             103 |                  23 |                  51 |                   0.14 |
| KS      |         129 |             116 |                  46 |                  90 |                  -0.97 |
| KY      |          90 |              76 |                  13 |                  28 |                   2.14 |
| LA      |         110 |              95 |                  29 |                  60 |                  -1.26 |
| MA      |          56 |              56 |                  15 |                  43 |                  -9.95 |
| MD      |          43 |              36 |                   4 |                  25 |                  -7.65 |
| ME      |          31 |              29 |                   5 |                  22 |                  -4.7  |
| MI      |         126 |             107 |                  20 |                  64 |                  -1.8  |
| MN      |         122 |             109 |                  14 |                  65 |                  -0.71 |
| MO      |          98 |              91 |                  28 |                  57 |                  -1.93 |
| MS      |          93 |              80 |                  34 |                  57 |                  -1.48 |
| MT      |          61 |              53 |                  12 |                  34 |                  -0.51 |
| NC      |         100 |              89 |                  14 |                  31 |                   5.25 |
| ND      |          44 |              40 |                  11 |                  32 |                  -0.9  |
| NE      |          88 |              83 |                   7 |                  33 |                   0.55 |
| NH      |          26 |              23 |                   4 |                  13 |                  -2.08 |
| NJ      |          61 |              58 |                   8 |                  31 |                  -2.92 |
| NM      |          40 |              31 |                   4 |                   6 |                   8.02 |
| NV      |          35 |              25 |                   2 |                  11 |                   0.89 |
| NY      |         154 |             137 |                  54 |                 108 |                 -14.93 |
| OH      |         149 |             133 |                  22 |                  71 |                  -0.46 |
| OK      |         116 |             101 |                  35 |                  55 |                  -0.23 |
| OR      |          57 |              37 |                  17 |                  30 |                  -5.43 |
| PA      |         148 |             135 |                  40 |                  70 |                  -0.57 |
| RI      |          10 |              10 |                   3 |                   5 |                  -3.35 |
| SC      |          52 |              40 |                   2 |                  16 |                   5.11 |
| SD      |          58 |              52 |                   5 |                  22 |                   0.55 |
| TN      |          94 |              83 |                  20 |                  44 |                  -0.24 |
| TX      |         369 |             302 |                  75 |                 128 |                   0.99 |
| UT      |          45 |              35 |                   8 |                  14 |                   1.02 |
| VA      |          80 |              67 |                  10 |                  25 |                   7.8  |
| VT      |          14 |              14 |                   4 |                  11 |                  -4.81 |
| WA      |          85 |              72 |                  26 |                  59 |                  -4.24 |
| WI      |         122 |             106 |                  14 |                  47 |                   1.44 |
| WV      |          46 |              43 |                  10 |                  21 |                   1.2  |
| WY      |          27 |              25 |                  10 |                  17 |                  -2.18 |