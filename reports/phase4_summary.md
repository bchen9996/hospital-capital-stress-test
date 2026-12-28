# Phase 4 capital match summary

4444 hospitals in 51 states (incl. DC), 3028 of them in a multi-hospital system (primary match: system-level financing). Each rung is a screen, not an eligibility decision. Thresholds come from config.yaml, where each is labelled SOURCED or PLACEHOLDER (see the README's 'Where the numbers come from').

## Matches by rung

| rung                                                       |   primary match |   if it stood alone (all hospitals) |   if it stood alone (system members only) |   listed as alternate |
|:-----------------------------------------------------------|----------------:|------------------------------------:|------------------------------------------:|----------------------:|
| System-level financing                                     |            3028 |                                   0 |                                         0 |                     0 |
| Grants / affiliation / Rural Emergency Hospital conversion |             466 |                                1229 |                                       763 |                     0 |
| USDA Community Facilities loan                             |             206 |                                 371 |                                       165 |                  1104 |
| CDFI / New Markets Tax Credits                             |             339 |                                 752 |                                       413 |                   620 |
| HUD Section 242 / bank loan                                |             201 |                                 880 |                                       679 |                   480 |
| Tax-exempt municipal bonds                                 |              64 |                                 497 |                                       433 |                     0 |
| Sale-leaseback / REIT capital                              |               0 |                                   0 |                                         0 |                   414 |
| Cannot assess                                              |             140 |                                 715 |                                       575 |                     0 |

## HUD Section 242 / bank rung: HUD's tests

Hospitals with headroom figures, system members included (their standalone result). Turnaround exceptions only apply to the multi-year test, and HUD decides each case.

| group                                                | result                                                           |   count |
|:-----------------------------------------------------|:-----------------------------------------------------------------|--------:|
| tested on 3 years                                    | hospitals                                                        |    3437 |
| tested on 3 years                                    | margin test met outright                                         |    1907 |
| tested on 3 years                                    | margin test met only through the turnaround exception            |      63 |
| tested on 3 years                                    | margin test failed, but met if government appropriations counted |     134 |
| tested on 3 years                                    | coverage test met outright                                       |    2606 |
| tested on 3 years                                    | coverage test met only through the turnaround exception          |     205 |
| tested on 3 years                                    | both tests met                                                   |    1939 |
| tested on 3 years                                    | both met and positive under stress (rung met)                    |    1257 |
| tested on the latest year alone (fewer usable years) | hospitals                                                        |     291 |
| tested on the latest year alone (fewer usable years) | margin test met outright                                         |     164 |
| tested on the latest year alone (fewer usable years) | margin test met only through the turnaround exception            |       0 |
| tested on the latest year alone (fewer usable years) | margin test failed, but met if government appropriations counted |      13 |
| tested on the latest year alone (fewer usable years) | coverage test met outright                                       |     205 |
| tested on the latest year alone (fewer usable years) | coverage test met only through the turnaround exception          |       0 |
| tested on the latest year alone (fewer usable years) | both tests met                                                   |     161 |
| tested on the latest year alone (fewer usable years) | both met and positive under stress (rung met)                    |     103 |

## Bond rung: coverage test

Hospitals with headroom figures, system members included. Coverage in the worst stress scenario is tested against the hospital's own debt payments or a typical bond issuer's (2.5% of net patient revenue), whichever is larger.

| tested against        |   hospitals |   coverage met |   rung met (coverage and scale) |
|:----------------------|------------:|---------------:|--------------------------------:|
| its own debt payments |        1168 |            131 |                              74 |
| typical debt load     |        2561 |            688 |                             423 |

## Non-operating income cap

Headroom counts gifts, investments and similar income only up to the hospital's multi-year average. That changed 76 primary matches. "No cap" counts every dollar of the latest year.

| rung                                                       |   meet the rung, no cap |   meet the rung, with cap |   primary match, no cap |   primary match, with cap |
|:-----------------------------------------------------------|------------------------:|--------------------------:|------------------------:|--------------------------:|
| Grants / affiliation / Rural Emergency Hospital conversion |                     882 |                       932 |                     435 |                       466 |
| USDA Community Facilities loan                             |                    1503 |                      1475 |                     200 |                       206 |
| CDFI / New Markets Tax Credits                             |                    1405 |                      1372 |                     338 |                       339 |
| HUD Section 242 / bank loan                                |                    1428 |                      1360 |                     216 |                       201 |
| Tax-exempt municipal bonds                                 |                     578 |                       497 |                      87 |                        64 |
| Sale-leaseback / REIT capital                              |                     461 |                       414 |                       0 |                         0 |

## Location data coverage

| fact                                                  |   hospitals |
|:------------------------------------------------------|------------:|
| address geocoded (coordinates and census tract known) |        4396 |
| in an NMTC low-income tract                           |        2191 |
| town population from: geocoded address                |        3835 |
| town population from: town or township                |         203 |
| town population from: mailing city name               |         266 |
| town population from: unknown                         |         140 |

## Location data coverage by state

| state   |   hospitals |   geocoded |   nmtc_tract |   geocoded address |   town or township |   mailing city name |   unknown |
|:--------|------------:|-----------:|-------------:|-------------------:|-------------------:|--------------------:|----------:|
| AK      |          21 |         20 |            3 |                 18 |                  0 |                   2 |         1 |
| AL      |          85 |         85 |           50 |                 85 |                  0 |                   0 |         0 |
| AR      |          75 |         73 |           45 |                 72 |                  0 |                   3 |         0 |
| AZ      |          79 |         75 |           35 |                 64 |                  0 |                   2 |        13 |
| CA      |         316 |        314 |          144 |                282 |                  0 |                  15 |        19 |
| CO      |          83 |         82 |           38 |                 73 |                  0 |                   9 |         1 |
| CT      |          27 |         26 |           18 |                 17 |                  9 |                   1 |         0 |
| DC      |           6 |          6 |            4 |                  6 |                  0 |                   0 |         0 |
| DE      |           6 |          6 |            3 |                  5 |                  0 |                   1 |         0 |
| FL      |         181 |        181 |           76 |                137 |                  0 |                  28 |        16 |
| GA      |         127 |        124 |           83 |                108 |                  0 |                  19 |         0 |
| HI      |          20 |         20 |           10 |                  0 |                  0 |                   0 |        20 |
| IA      |         112 |        111 |           46 |                108 |                  0 |                   4 |         0 |
| ID      |          43 |         43 |           22 |                 42 |                  0 |                   1 |         0 |
| IL      |         170 |        169 |           91 |                165 |                  0 |                   5 |         0 |
| IN      |         114 |        113 |           42 |                102 |                  0 |                  12 |         0 |
| KS      |         130 |        126 |           58 |                123 |                  0 |                   7 |         0 |
| KY      |          88 |         88 |           52 |                 78 |                  0 |                   5 |         5 |
| LA      |         110 |        110 |           60 |                 88 |                  0 |                  15 |         7 |
| MA      |          60 |         60 |           32 |                 46 |                 14 |                   0 |         0 |
| MD      |          43 |         42 |           26 |                 22 |                  0 |                   7 |        14 |
| ME      |          33 |         33 |           16 |                 14 |                 19 |                   0 |         0 |
| MI      |         127 |        126 |           72 |                110 |                 16 |                   1 |         0 |
| MN      |         123 |        121 |           74 |                120 |                  1 |                   1 |         1 |
| MO      |          99 |         98 |           46 |                 90 |                  0 |                   9 |         0 |
| MS      |          93 |         90 |           65 |                 85 |                  0 |                   7 |         1 |
| MT      |          61 |         60 |           25 |                 54 |                  0 |                   4 |         3 |
| NC      |         100 |         99 |           56 |                 89 |                  0 |                   8 |         3 |
| ND      |          44 |         43 |           14 |                 43 |                  0 |                   0 |         1 |
| NE      |          88 |         86 |           34 |                 83 |                  0 |                   5 |         0 |
| NH      |          26 |         26 |           14 |                 15 |                 11 |                   0 |         0 |
| NJ      |          61 |         60 |           26 |                 37 |                 23 |                   1 |         0 |
| NM      |          40 |         39 |           24 |                 36 |                  0 |                   0 |         4 |
| NV      |          35 |         35 |           15 |                 25 |                  0 |                   5 |         5 |
| NY      |         153 |        153 |           78 |                126 |                 27 |                   0 |         0 |
| OH      |         149 |        149 |           70 |                131 |                  0 |                  15 |         3 |
| OK      |         117 |        116 |           57 |                113 |                  0 |                   4 |         0 |
| OR      |          57 |         57 |           25 |                 55 |                  0 |                   1 |         1 |
| PA      |         149 |        147 |           63 |                 83 |                 64 |                   2 |         0 |
| RI      |          10 |         10 |            3 |                  7 |                  3 |                   0 |         0 |
| SC      |          53 |         53 |           29 |                 45 |                  0 |                   6 |         2 |
| SD      |          58 |         57 |           22 |                 50 |                  0 |                   5 |         3 |
| TN      |          93 |         93 |           56 |                 91 |                  0 |                   1 |         1 |
| TX      |         366 |        361 |          164 |                337 |                  0 |                  25 |         4 |
| UT      |          45 |         45 |           22 |                 44 |                  0 |                   0 |         1 |
| VA      |          72 |         72 |           45 |                 46 |                  0 |                  17 |         9 |
| VT      |          14 |         14 |            8 |                  5 |                  9 |                   0 |         0 |
| WA      |          86 |         86 |           50 |                 83 |                  0 |                   2 |         1 |
| WI      |         123 |        121 |           45 |                114 |                  7 |                   2 |         0 |
| WV      |          46 |         45 |           24 |                 37 |                  0 |                   8 |         1 |
| WY      |          27 |         27 |           11 |                 26 |                  0 |                   1 |         0 |

## Primary match by state

| state   |   System-level financing |   Grants / affiliation / Rural Emergency Hospital conversion |   USDA Community Facilities loan |   CDFI / New Markets Tax Credits |   HUD Section 242 / bank loan |   Tax-exempt municipal bonds |   Cannot assess |
|:--------|-------------------------:|-------------------------------------------------------------:|---------------------------------:|---------------------------------:|------------------------------:|-----------------------------:|----------------:|
| AK      |                       15 |                                                            2 |                                2 |                                1 |                             0 |                            0 |               1 |
| AL      |                       45 |                                                           26 |                                1 |                                7 |                             2 |                            0 |               4 |
| AR      |                       42 |                                                           14 |                                3 |                                9 |                             5 |                            0 |               2 |
| AZ      |                       61 |                                                            2 |                                3 |                                4 |                             6 |                            2 |               1 |
| CA      |                      235 |                                                           31 |                                5 |                               23 |                             7 |                            3 |              12 |
| CO      |                       47 |                                                           11 |                                8 |                               12 |                             5 |                            0 |               0 |
| CT      |                       20 |                                                            0 |                                0 |                                3 |                             0 |                            2 |               2 |
| DC      |                        4 |                                                            1 |                                0 |                                1 |                             0 |                            0 |               0 |
| DE      |                        4 |                                                            0 |                                1 |                                1 |                             0 |                            0 |               0 |
| FL      |                      157 |                                                            7 |                                4 |                                6 |                             2 |                            3 |               2 |
| GA      |                       84 |                                                           14 |                                1 |                               16 |                             4 |                            0 |               8 |
| HI      |                       19 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |
| IA      |                       80 |                                                            1 |                                7 |                                9 |                            13 |                            1 |               1 |
| ID      |                       23 |                                                            8 |                                5 |                                6 |                             0 |                            0 |               1 |
| IL      |                      120 |                                                           15 |                                2 |                               14 |                            15 |                            1 |               3 |
| IN      |                       83 |                                                           15 |                                4 |                                7 |                             2 |                            3 |               0 |
| KS      |                       47 |                                                           36 |                               15 |                               20 |                             4 |                            0 |               8 |
| KY      |                       69 |                                                            2 |                                4 |                                8 |                             5 |                            0 |               0 |
| LA      |                       48 |                                                           16 |                                3 |                               12 |                            19 |                            3 |               9 |
| MA      |                       50 |                                                            5 |                                0 |                                1 |                             2 |                            0 |               2 |
| MD      |                       36 |                                                            2 |                                0 |                                2 |                             2 |                            1 |               0 |
| ME      |                       22 |                                                            2 |                                4 |                                3 |                             2 |                            0 |               0 |
| MI      |                      101 |                                                            5 |                                6 |                                6 |                             4 |                            0 |               5 |
| MN      |                       83 |                                                           11 |                                7 |                               16 |                             4 |                            0 |               2 |
| MO      |                       60 |                                                           19 |                                7 |                                7 |                             5 |                            1 |               0 |
| MS      |                       51 |                                                           13 |                                3 |                               11 |                             4 |                            3 |               8 |
| MT      |                       30 |                                                            7 |                               12 |                                8 |                             4 |                            0 |               0 |
| NC      |                       82 |                                                            5 |                                0 |                                4 |                             4 |                            5 |               0 |
| ND      |                       22 |                                                            9 |                                4 |                                6 |                             2 |                            0 |               1 |
| NE      |                       32 |                                                            9 |                               18 |                               10 |                            13 |                            2 |               4 |
| NH      |                       21 |                                                            1 |                                0 |                                2 |                             1 |                            1 |               0 |
| NJ      |                       47 |                                                            5 |                                0 |                                4 |                             1 |                            4 |               0 |
| NM      |                       25 |                                                            1 |                                2 |                                9 |                             0 |                            2 |               1 |
| NV      |                       24 |                                                            1 |                                1 |                                5 |                             3 |                            0 |               1 |
| NY      |                      105 |                                                           29 |                                3 |                                5 |                             4 |                            1 |               6 |
| OH      |                      107 |                                                           12 |                                5 |                                8 |                             5 |                            5 |               7 |
| OK      |                       79 |                                                           17 |                                6 |                                8 |                             2 |                            1 |               4 |
| OR      |                       40 |                                                            8 |                                3 |                                4 |                             1 |                            0 |               1 |
| PA      |                      127 |                                                           13 |                                1 |                                1 |                             3 |                            2 |               2 |
| RI      |                        9 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |
| SC      |                       46 |                                                            1 |                                3 |                                2 |                             1 |                            0 |               0 |
| SD      |                       33 |                                                            4 |                                5 |                                5 |                             8 |                            2 |               1 |
| TN      |                       80 |                                                            3 |                                2 |                                3 |                             1 |                            0 |               4 |
| TX      |                      222 |                                                           41 |                               24 |                               18 |                            21 |                            9 |              31 |
| UT      |                       34 |                                                            1 |                                3 |                                2 |                             4 |                            0 |               1 |
| VA      |                       66 |                                                            4 |                                0 |                                0 |                             0 |                            1 |               1 |
| VT      |                        5 |                                                            3 |                                0 |                                5 |                             0 |                            1 |               0 |
| WA      |                       45 |                                                           12 |                                8 |                               17 |                             2 |                            0 |               2 |
| WI      |                       97 |                                                            6 |                                6 |                                1 |                             8 |                            5 |               0 |
| WV      |                       36 |                                                            5 |                                1 |                                4 |                             0 |                            0 |               0 |
| WY      |                        8 |                                                            9 |                                4 |                                3 |                             1 |                            0 |               2 |