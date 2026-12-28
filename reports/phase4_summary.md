# Phase 4 capital match summary

4444 hospitals in 51 states (incl. DC), 3064 of them in a multi-hospital system (primary match: system-level financing). Each rung is a screen, not an eligibility decision. Thresholds come from config.yaml, where each is labelled SOURCED or PLACEHOLDER (see the README's 'Where the numbers come from').

## Matches by rung

| rung                                                       |   primary match |   if it stood alone (all hospitals) |   if it stood alone (system members only) |   listed as alternate |
|:-----------------------------------------------------------|----------------:|------------------------------------:|------------------------------------------:|----------------------:|
| System-level financing                                     |            3064 |                                   0 |                                         0 |                     0 |
| Grants / affiliation / Rural Emergency Hospital conversion |             453 |                                1231 |                                       778 |                     0 |
| USDA Community Facilities loan                             |             211 |                                 373 |                                       162 |                  1101 |
| CDFI / New Markets Tax Credits                             |             334 |                                 755 |                                       421 |                   615 |
| HUD Section 242 / bank loan                                |             194 |                                 873 |                                       679 |                   474 |
| Tax-exempt municipal bonds                                 |              58 |                                 493 |                                       435 |                     0 |
| Sale-leaseback / REIT capital                              |               0 |                                   0 |                                         0 |                   411 |
| Cannot assess                                              |             130 |                                 719 |                                       589 |                     0 |

## HUD Section 242 / bank rung: HUD's tests

Hospitals with headroom figures, system members included (their standalone result). Turnaround exceptions only apply to the multi-year test, and HUD decides each case.

| group                                                | result                                                           |   count |
|:-----------------------------------------------------|:-----------------------------------------------------------------|--------:|
| tested on 3 years                                    | hospitals                                                        |    3427 |
| tested on 3 years                                    | margin test met outright                                         |    1849 |
| tested on 3 years                                    | margin test met only through the turnaround exception            |      63 |
| tested on 3 years                                    | margin test failed, but met if government appropriations counted |     132 |
| tested on 3 years                                    | coverage test met outright                                       |    2596 |
| tested on 3 years                                    | coverage test met only through the turnaround exception          |     205 |
| tested on 3 years                                    | both tests met                                                   |    1891 |
| tested on 3 years                                    | both met and positive under stress (rung met)                    |    1240 |
| tested on the latest year alone (fewer usable years) | hospitals                                                        |     297 |
| tested on the latest year alone (fewer usable years) | margin test met outright                                         |     167 |
| tested on the latest year alone (fewer usable years) | margin test met only through the turnaround exception            |       0 |
| tested on the latest year alone (fewer usable years) | margin test failed, but met if government appropriations counted |      13 |
| tested on the latest year alone (fewer usable years) | coverage test met outright                                       |     210 |
| tested on the latest year alone (fewer usable years) | coverage test met only through the turnaround exception          |       0 |
| tested on the latest year alone (fewer usable years) | both tests met                                                   |     164 |
| tested on the latest year alone (fewer usable years) | both met and positive under stress (rung met)                    |     107 |

## Bond rung: coverage test

Hospitals with headroom figures, system members included. Coverage in the worst stress scenario is tested against the hospital's own debt payments or a typical bond issuer's (2.5% of net patient revenue), whichever is larger.

| tested against        |   hospitals |   coverage met |   rung met (coverage and scale) |
|:----------------------|------------:|---------------:|--------------------------------:|
| its own debt payments |        1168 |            131 |                              74 |
| typical debt load     |        2557 |            684 |                             419 |

## Non-operating income cap

Headroom counts gifts, investments and similar income only up to the hospital's multi-year average. That changed 75 primary matches. "No cap" counts every dollar of the latest year.

| rung                                                       |   meet the rung, no cap |   meet the rung, with cap |   primary match, no cap |   primary match, with cap |
|:-----------------------------------------------------------|------------------------:|--------------------------:|------------------------:|--------------------------:|
| Grants / affiliation / Rural Emergency Hospital conversion |                     882 |                       932 |                     422 |                       453 |
| USDA Community Facilities loan                             |                    1502 |                      1474 |                     206 |                       211 |
| CDFI / New Markets Tax Credits                             |                    1403 |                      1370 |                     333 |                       334 |
| HUD Section 242 / bank loan                                |                    1414 |                      1347 |                     209 |                       194 |
| Tax-exempt municipal bonds                                 |                     574 |                       493 |                      80 |                        58 |
| Sale-leaseback / REIT capital                              |                     458 |                       411 |                       0 |                         0 |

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
| AL      |                       53 |                                                           22 |                                1 |                                6 |                             2 |                            0 |               1 |
| AR      |                       42 |                                                           14 |                                3 |                                9 |                             5 |                            0 |               2 |
| AZ      |                       61 |                                                            2 |                                3 |                                4 |                             5 |                            2 |               2 |
| CA      |                      242 |                                                           26 |                                5 |                               22 |                             7 |                            3 |              11 |
| CO      |                       47 |                                                           11 |                                8 |                               12 |                             5 |                            0 |               0 |
| CT      |                       20 |                                                            0 |                                0 |                                3 |                             0 |                            2 |               2 |
| DC      |                        4 |                                                            1 |                                0 |                                1 |                             0 |                            0 |               0 |
| DE      |                        5 |                                                            0 |                                1 |                                0 |                             0 |                            0 |               0 |
| FL      |                      157 |                                                            7 |                                4 |                                6 |                             2 |                            3 |               2 |
| GA      |                       87 |                                                           13 |                                1 |                               16 |                             4 |                            0 |               6 |
| HI      |                       19 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |
| IA      |                       77 |                                                            1 |                                8 |                               10 |                            14 |                            1 |               1 |
| ID      |                       23 |                                                            8 |                                5 |                                6 |                             0 |                            0 |               1 |
| IL      |                      119 |                                                           17 |                                2 |                               14 |                            14 |                            1 |               3 |
| IN      |                       83 |                                                           15 |                                4 |                                7 |                             2 |                            3 |               0 |
| KS      |                       40 |                                                           40 |                               17 |                               20 |                             4 |                            1 |               8 |
| KY      |                       68 |                                                            2 |                                4 |                                8 |                             6 |                            0 |               0 |
| LA      |                       49 |                                                           16 |                                4 |                               11 |                            18 |                            3 |               9 |
| MA      |                       50 |                                                            5 |                                0 |                                1 |                             2 |                            0 |               2 |
| MD      |                       37 |                                                            2 |                                0 |                                2 |                             1 |                            1 |               0 |
| ME      |                       24 |                                                            2 |                                4 |                                1 |                             2 |                            0 |               0 |
| MI      |                      101 |                                                            5 |                                6 |                                6 |                             4 |                            0 |               5 |
| MN      |                       83 |                                                           11 |                                7 |                               16 |                             4 |                            0 |               2 |
| MO      |                       60 |                                                           18 |                                8 |                                8 |                             4 |                            1 |               0 |
| MS      |                       53 |                                                           12 |                                3 |                               10 |                             4 |                            3 |               8 |
| MT      |                       28 |                                                            7 |                               13 |                                8 |                             5 |                            0 |               0 |
| NC      |                       83 |                                                            5 |                                0 |                                4 |                             4 |                            4 |               0 |
| ND      |                       22 |                                                            9 |                                4 |                                6 |                             2 |                            0 |               1 |
| NE      |                       27 |                                                            9 |                               19 |                               12 |                            15 |                            2 |               4 |
| NH      |                       20 |                                                            2 |                                0 |                                2 |                             1 |                            1 |               0 |
| NJ      |                       47 |                                                            5 |                                0 |                                4 |                             1 |                            4 |               0 |
| NM      |                       25 |                                                            1 |                                2 |                                9 |                             0 |                            2 |               1 |
| NV      |                       24 |                                                            1 |                                1 |                                5 |                             3 |                            0 |               1 |
| NY      |                      116 |                                                           21 |                                2 |                                5 |                             4 |                            0 |               5 |
| OH      |                      112 |                                                           12 |                                5 |                                6 |                             3 |                            5 |               6 |
| OK      |                       75 |                                                           18 |                                7 |                                9 |                             4 |                            1 |               3 |
| OR      |                       40 |                                                            8 |                                3 |                                4 |                             1 |                            0 |               1 |
| PA      |                      132 |                                                           11 |                                1 |                                0 |                             1 |                            2 |               2 |
| RI      |                        9 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |
| SC      |                       46 |                                                            1 |                                3 |                                2 |                             1 |                            0 |               0 |
| SD      |                       34 |                                                            4 |                                5 |                                5 |                             8 |                            1 |               1 |
| TN      |                       81 |                                                            3 |                                2 |                                3 |                             1 |                            0 |               3 |
| TX      |                      233 |                                                           41 |                               23 |                               18 |                            16 |                            5 |              30 |
| UT      |                       34 |                                                            1 |                                3 |                                2 |                             4 |                            0 |               1 |
| VA      |                       66 |                                                            4 |                                0 |                                0 |                             0 |                            1 |               1 |
| VT      |                        5 |                                                            3 |                                0 |                                5 |                             0 |                            1 |               0 |
| WA      |                       43 |                                                           14 |                                8 |                               17 |                             2 |                            0 |               2 |
| WI      |                       97 |                                                            6 |                                6 |                                1 |                             8 |                            5 |               0 |
| WV      |                       38 |                                                            4 |                                0 |                                4 |                             0 |                            0 |               0 |
| WY      |                        8 |                                                            9 |                                4 |                                3 |                             1 |                            0 |               2 |