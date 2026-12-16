# Phase 3 stress test summary

4444 hospitals in scope; 3768 have every input needed.

## Headroom (extra annual payment the hospital could carry)

| measure      |   hospitals with a value |   negative |   median ($M) |   25th pct ($M) |   75th pct ($M) |
|:-------------|-------------------------:|-----------:|--------------:|----------------:|----------------:|
| baseline     |                     3827 |        905 |          5.16 |            0.23 |           24.99 |
| medicaid_cut |                     3768 |        981 |          4.46 |           -0.13 |           22.82 |
| volume_drop  |                     3768 |       1517 |          1.36 |           -2.65 |           11.75 |
| labor_shock  |                     3768 |       1062 |          3.98 |           -0.45 |           21.23 |
| combined     |                     3768 |       1912 |         -0.06 |           -5.38 |            7.45 |
| stressed     |                     3768 |       1912 |         -0.06 |           -5.38 |            7.45 |

## Which case sets stressed headroom

| lowest-headroom case   |   hospitals |
|:-----------------------|------------:|
| combined               |        3758 |
| labor_shock            |          10 |

## Affordable principal at stressed headroom

Rates and terms are PLACEHOLDERS from config.yaml, not official program terms.

| capital type                                        |   rate |   term (years) |   median principal, hospitals with positive stressed headroom ($M) |
|:----------------------------------------------------|-------:|---------------:|-------------------------------------------------------------------:|
| USDA Community Facilities loan                      |  0.04  |             35 |                                                              142.3 |
| CDFI / New Markets Tax Credit loan                  |  0.05  |             20 |                                                               95   |
| HUD Section 242 insured mortgage                    |  0.055 |             25 |                                                              102.3 |
| Bank loan                                           |  0.07  |             10 |                                                               53.5 |
| Tax-exempt municipal bonds                          |  0.045 |             30 |                                                              124.2 |
| Sale-leaseback / REIT (rent treated as the payment) |  0.075 |             20 |                                                               77.7 |

## By state

| state   |   hospitals |   with_headroom |   negative_baseline |   negative_stressed |   median stressed ($M) |
|:--------|------------:|----------------:|--------------------:|--------------------:|-----------------------:|
| AK      |          21 |              12 |                   2 |                   7 |                  -2.3  |
| AL      |          85 |              76 |                  35 |                  51 |                  -2    |
| AR      |          75 |              66 |                  27 |                  47 |                  -1.22 |
| AZ      |          79 |              64 |                   4 |                  17 |                   6.18 |
| CA      |         316 |             248 |                  74 |                 156 |                  -4.77 |
| CO      |          83 |              76 |                  17 |                  44 |                  -1.27 |
| CT      |          27 |              18 |                   6 |                  13 |                  -7    |
| DC      |           6 |               5 |                   1 |                   2 |                  10.38 |
| DE      |           6 |               6 |                   0 |                   2 |                   6.83 |
| FL      |         181 |             120 |                  21 |                  42 |                   7.59 |
| GA      |         127 |             115 |                  22 |                  44 |                   1.88 |
| HI      |          20 |              20 |                   3 |                   6 |                   4.93 |
| IA      |         112 |             107 |                   9 |                  32 |                   1.87 |
| ID      |          43 |              41 |                  12 |                  29 |                  -1.76 |
| IL      |         170 |             156 |                  45 |                  79 |                  -0.28 |
| IN      |         114 |             104 |                  24 |                  46 |                   1.93 |
| KS      |         130 |             115 |                  46 |                  83 |                  -0.88 |
| KY      |          88 |              73 |                   6 |                  23 |                   3.72 |
| LA      |         110 |              93 |                  21 |                  45 |                   0.2  |
| MA      |          60 |              54 |                  19 |                  38 |                 -12.97 |
| MD      |          43 |              35 |                   3 |                  20 |                  -2.26 |
| ME      |          33 |              30 |                   7 |                  22 |                  -2.61 |
| MI      |         127 |             101 |                  18 |                  52 |                  -0    |
| MN      |         123 |             109 |                  14 |                  58 |                  -0.19 |
| MO      |          99 |              89 |                  29 |                  51 |                  -1.34 |
| MS      |          93 |              80 |                  24 |                  47 |                  -0.41 |
| MT      |          61 |              56 |                  15 |                  37 |                  -0.39 |
| NC      |         100 |              86 |                  11 |                  30 |                   6.14 |
| ND      |          44 |              35 |                  12 |                  26 |                  -0.74 |
| NE      |          88 |              80 |                  10 |                  32 |                   0.28 |
| NH      |          26 |              23 |                   4 |                   9 |                   3.89 |
| NJ      |          61 |              60 |                  11 |                  33 |                  -2.65 |
| NM      |          40 |              30 |                   2 |                   6 |                   8.6  |
| NV      |          35 |              24 |                   4 |                   8 |                   3.4  |
| NY      |         153 |             142 |                  51 |                  93 |                  -7.52 |
| OH      |         149 |             128 |                  26 |                  63 |                   0.61 |
| OK      |         117 |              99 |                  33 |                  55 |                  -0.21 |
| OR      |          57 |              38 |                  16 |                  29 |                  -3.66 |
| PA      |         149 |             134 |                  38 |                  60 |                   1.56 |
| RI      |          10 |              10 |                   4 |                   6 |                  -3.38 |
| SC      |          53 |              37 |                   3 |                  10 |                   9.29 |
| SD      |          58 |              50 |                   5 |                  18 |                   0.74 |
| TN      |          93 |              81 |                  18 |                  43 |                  -0.13 |
| TX      |         366 |             287 |                  69 |                 112 |                   2.36 |
| UT      |          45 |              35 |                   6 |                  10 |                   3.2  |
| VA      |          72 |              56 |                  12 |                  24 |                   4.28 |
| VT      |          14 |              14 |                   4 |                  10 |                  -2.57 |
| WA      |          86 |              71 |                  23 |                  55 |                  -2.92 |
| WI      |         123 |             111 |                  20 |                  41 |                   1.92 |
| WV      |          46 |              44 |                   9 |                  28 |                  -1.22 |
| WY      |          27 |              24 |                  10 |                  18 |                  -1.76 |