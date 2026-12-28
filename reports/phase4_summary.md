# Phase 4 capital match summary

4458 hospitals in 51 states (incl. DC), 3037 of them in a multi-hospital system (primary match: system-level financing). 50 closed, merged or left Medicare and get no match. Each rung is a screen, not an eligibility decision. Thresholds come from config.yaml, where each is labelled SOURCED or PLACEHOLDER (see the README's 'Where the numbers come from').

## Matches by rung

| rung                                                       |   primary match |   if it stood alone (all hospitals) |   if it stood alone (system members only) |   listed as alternate |
|:-----------------------------------------------------------|----------------:|------------------------------------:|------------------------------------------:|----------------------:|
| System-level financing                                     |            3037 |                                   0 |                                         0 |                     0 |
| Grants / affiliation / Rural Emergency Hospital conversion |             470 |                                1259 |                                       789 |                     0 |
| USDA Community Facilities loan                             |             215 |                                 388 |                                       173 |                  1131 |
| CDFI / New Markets Tax Credits                             |             338 |                                 776 |                                       438 |                   634 |
| HUD Section 242 / bank loan                                |             194 |                                 896 |                                       702 |                   496 |
| Tax-exempt municipal bonds                                 |              60 |                                 512 |                                       452 |                     0 |
| Sale-leaseback / REIT capital                              |               0 |                                   0 |                                         0 |                   425 |
| Cannot assess                                              |              94 |                                 577 |                                       483 |                     0 |
| Closed, merged or out of Medicare                          |              50 |                                  50 |                                         0 |                     0 |

## HUD Section 242 / bank rung: HUD's tests

Hospitals with headroom figures, system members included (their standalone result). Turnaround exceptions only apply to the multi-year test, and HUD decides each case.

| group                                         | result                                                           |   count |
|:----------------------------------------------|:-----------------------------------------------------------------|--------:|
| tested on 3 years                             | hospitals                                                        |    3436 |
| tested on 3 years                             | margin test met outright                                         |    1854 |
| tested on 3 years                             | margin test met only through the turnaround exception            |      64 |
| tested on 3 years                             | margin test failed, but met if government appropriations counted |     133 |
| tested on 3 years                             | coverage test met outright                                       |    2607 |
| tested on 3 years                             | coverage test met only through the turnaround exception          |     209 |
| tested on 3 years                             | both tests met                                                   |    1897 |
| tested on 3 years                             | both met and positive under stress (rung met)                    |    1245 |
| tested on one year alone (fewer usable years) | hospitals                                                        |     393 |
| tested on one year alone (fewer usable years) | margin test met outright                                         |     228 |
| tested on one year alone (fewer usable years) | margin test met only through the turnaround exception            |       0 |
| tested on one year alone (fewer usable years) | margin test failed, but met if government appropriations counted |      13 |
| tested on one year alone (fewer usable years) | coverage test met outright                                       |     285 |
| tested on one year alone (fewer usable years) | coverage test met only through the turnaround exception          |       0 |
| tested on one year alone (fewer usable years) | both tests met                                                   |     224 |
| tested on one year alone (fewer usable years) | both met and positive under stress (rung met)                    |     147 |

## Bond rung: coverage test

Hospitals with headroom figures, system members included. Coverage in the worst stress scenario is tested against the hospital's own debt payments or a typical bond issuer's (2.5% of net patient revenue), whichever is larger.

| tested against        |   hospitals |   coverage met |   rung met (coverage and scale) |
|:----------------------|------------:|---------------:|--------------------------------:|
| its own debt payments |        1186 |            129 |                              73 |
| typical debt load     |        2645 |            710 |                             439 |

## Non-operating income cap

Headroom counts gifts, investments and similar income only up to the hospital's multi-year average. That changed 79 primary matches. "No cap" counts every dollar of the hospital's latest usable year.

| rung                                                       |   meet the rung, no cap |   meet the rung, with cap |   primary match, no cap |   primary match, with cap |
|:-----------------------------------------------------------|------------------------:|--------------------------:|------------------------:|--------------------------:|
| Grants / affiliation / Rural Emergency Hospital conversion |                     899 |                       952 |                     437 |                       470 |
| USDA Community Facilities loan                             |                    1550 |                      1519 |                     211 |                       215 |
| CDFI / New Markets Tax Credits                             |                    1444 |                      1410 |                     335 |                       338 |
| HUD Section 242 / bank loan                                |                    1463 |                      1392 |                     209 |                       194 |
| Tax-exempt municipal bonds                                 |                     597 |                       512 |                      85 |                        60 |
| Sale-leaseback / REIT capital                              |                     477 |                       425 |                       0 |                         0 |

## Location data coverage

| fact                                                  |   hospitals |
|:------------------------------------------------------|------------:|
| address geocoded (coordinates and census tract known) |        4410 |
| in an NMTC low-income tract                           |        2198 |
| town population from: geocoded address                |        3846 |
| town population from: town or township                |         203 |
| town population from: mailing city name               |         267 |
| town population from: unknown                         |         142 |

## Location data coverage by state

| state   |   hospitals |   geocoded |   nmtc_tract |   geocoded address |   town or township |   mailing city name |   unknown |
|:--------|------------:|-----------:|-------------:|-------------------:|-------------------:|--------------------:|----------:|
| AK      |          21 |         20 |            3 |                 18 |                  0 |                   2 |         1 |
| AL      |          85 |         85 |           50 |                 85 |                  0 |                   0 |         0 |
| AR      |          76 |         74 |           45 |                 73 |                  0 |                   3 |         0 |
| AZ      |          81 |         77 |           36 |                 66 |                  0 |                   2 |        13 |
| CA      |         317 |        315 |          145 |                283 |                  0 |                  15 |        19 |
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
| IN      |         115 |        114 |           42 |                103 |                  0 |                  12 |         0 |
| KS      |         130 |        126 |           58 |                123 |                  0 |                   7 |         0 |
| KY      |          89 |         89 |           53 |                 79 |                  0 |                   5 |         5 |
| LA      |         110 |        110 |           60 |                 88 |                  0 |                  15 |         7 |
| MA      |          60 |         60 |           32 |                 46 |                 14 |                   0 |         0 |
| MD      |          43 |         42 |           26 |                 22 |                  0 |                   7 |        14 |
| ME      |          33 |         33 |           16 |                 14 |                 19 |                   0 |         0 |
| MI      |         127 |        126 |           72 |                110 |                 16 |                   1 |         0 |
| MN      |         123 |        121 |           74 |                120 |                  1 |                   1 |         1 |
| MO      |          99 |         98 |           46 |                 90 |                  0 |                   9 |         0 |
| MS      |          92 |         89 |           64 |                 84 |                  0 |                   7 |         1 |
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
| SC      |          54 |         54 |           30 |                 46 |                  0 |                   6 |         2 |
| SD      |          58 |         57 |           22 |                 50 |                  0 |                   5 |         3 |
| TN      |          94 |         94 |           56 |                 92 |                  0 |                   1 |         1 |
| TX      |         367 |        362 |          164 |                338 |                  0 |                  25 |         4 |
| UT      |          45 |         45 |           22 |                 44 |                  0 |                   0 |         1 |
| VA      |          79 |         79 |           49 |                 50 |                  0 |                  18 |        11 |
| VT      |          14 |         14 |            8 |                  5 |                  9 |                   0 |         0 |
| WA      |          86 |         86 |           50 |                 83 |                  0 |                   2 |         1 |
| WI      |         123 |        121 |           45 |                114 |                  7 |                   2 |         0 |
| WV      |          46 |         45 |           24 |                 37 |                  0 |                   8 |         1 |
| WY      |          26 |         26 |           11 |                 25 |                  0 |                   1 |         0 |

## Primary match by state

| state   |   System-level financing |   Grants / affiliation / Rural Emergency Hospital conversion |   USDA Community Facilities loan |   CDFI / New Markets Tax Credits |   HUD Section 242 / bank loan |   Tax-exempt municipal bonds |   Cannot assess |   Closed, merged or out of Medicare |
|:--------|-------------------------:|-------------------------------------------------------------:|---------------------------------:|---------------------------------:|------------------------------:|-----------------------------:|----------------:|------------------------------------:|
| AK      |                       15 |                                                            2 |                                2 |                                1 |                             0 |                            0 |               1 |                                   0 |
| AL      |                       51 |                                                           22 |                                1 |                                6 |                             2 |                            0 |               1 |                                   2 |
| AR      |                       43 |                                                           15 |                                3 |                                8 |                             5 |                            0 |               1 |                                   1 |
| AZ      |                       63 |                                                            2 |                                3 |                                4 |                             5 |                            2 |               2 |                                   0 |
| CA      |                      238 |                                                           29 |                                5 |                               22 |                             7 |                            3 |               6 |                                   7 |
| CO      |                       46 |                                                           11 |                                8 |                               12 |                             5 |                            0 |               0 |                                   1 |
| CT      |                       19 |                                                            1 |                                0 |                                3 |                             0 |                            2 |               1 |                                   1 |
| DC      |                        4 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |                                   1 |
| DE      |                        5 |                                                            0 |                                1 |                                0 |                             0 |                            0 |               0 |                                   0 |
| FL      |                      154 |                                                            7 |                                4 |                                6 |                             2 |                            3 |               2 |                                   3 |
| GA      |                       88 |                                                           13 |                                1 |                               16 |                             5 |                            0 |               4 |                                   0 |
| HI      |                       19 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |                                   0 |
| IA      |                       76 |                                                            1 |                                9 |                               10 |                            13 |                            1 |               1 |                                   1 |
| ID      |                       23 |                                                            9 |                                5 |                                6 |                             0 |                            0 |               0 |                                   0 |
| IL      |                      118 |                                                           18 |                                2 |                               14 |                            14 |                            1 |               2 |                                   1 |
| IN      |                       80 |                                                           15 |                                4 |                                7 |                             2 |                            3 |               0 |                                   4 |
| KS      |                       40 |                                                           41 |                               18 |                               23 |                             2 |                            1 |               4 |                                   1 |
| KY      |                       68 |                                                            3 |                                4 |                                8 |                             6 |                            0 |               0 |                                   0 |
| LA      |                       49 |                                                           16 |                                4 |                               11 |                            18 |                            3 |               9 |                                   0 |
| MA      |                       46 |                                                            5 |                                0 |                                2 |                             2 |                            0 |               1 |                                   4 |
| MD      |                       37 |                                                            2 |                                0 |                                2 |                             1 |                            1 |               0 |                                   0 |
| ME      |                       22 |                                                            2 |                                4 |                                1 |                             2 |                            0 |               0 |                                   2 |
| MI      |                      101 |                                                            5 |                                6 |                                6 |                             4 |                            0 |               4 |                                   1 |
| MN      |                       82 |                                                           11 |                                7 |                               16 |                             4 |                            0 |               2 |                                   1 |
| MO      |                       59 |                                                           18 |                                8 |                                8 |                             4 |                            1 |               0 |                                   1 |
| MS      |                       51 |                                                           13 |                                3 |                               10 |                             4 |                            3 |               7 |                                   1 |
| MT      |                       28 |                                                            7 |                               13 |                                8 |                             5 |                            0 |               0 |                                   0 |
| NC      |                       83 |                                                            5 |                                0 |                                4 |                             4 |                            4 |               0 |                                   0 |
| ND      |                       22 |                                                            9 |                                4 |                                6 |                             2 |                            0 |               1 |                                   0 |
| NE      |                       27 |                                                           10 |                               19 |                               12 |                            15 |                            2 |               3 |                                   0 |
| NH      |                       20 |                                                            2 |                                0 |                                2 |                             1 |                            1 |               0 |                                   0 |
| NJ      |                       47 |                                                            5 |                                0 |                                4 |                             1 |                            4 |               0 |                                   0 |
| NM      |                       25 |                                                            1 |                                2 |                                9 |                             0 |                            3 |               0 |                                   0 |
| NV      |                       23 |                                                            1 |                                1 |                                6 |                             3 |                            0 |               0 |                                   1 |
| NY      |                      116 |                                                           23 |                                2 |                                5 |                             4 |                            0 |               3 |                                   0 |
| OH      |                      112 |                                                           12 |                                5 |                                7 |                             4 |                            4 |               5 |                                   0 |
| OK      |                       74 |                                                           18 |                                8 |                                9 |                             3 |                            1 |               2 |                                   2 |
| OR      |                       40 |                                                            8 |                                3 |                                4 |                             1 |                            0 |               1 |                                   0 |
| PA      |                      129 |                                                           12 |                                1 |                                0 |                             1 |                            2 |               1 |                                   3 |
| RI      |                        9 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |                                   0 |
| SC      |                       45 |                                                            1 |                                3 |                                2 |                             1 |                            0 |               0 |                                   2 |
| SD      |                       34 |                                                            4 |                                5 |                                5 |                             8 |                            1 |               1 |                                   0 |
| TN      |                       81 |                                                            3 |                                2 |                                3 |                             1 |                            0 |               3 |                                   1 |
| TX      |                      230 |                                                           45 |                               24 |                               18 |                            17 |                            6 |              22 |                                   5 |
| UT      |                       34 |                                                            1 |                                3 |                                2 |                             4 |                            0 |               1 |                                   0 |
| VA      |                       73 |                                                            4 |                                0 |                                0 |                             0 |                            1 |               1 |                                   0 |
| VT      |                        5 |                                                            3 |                                0 |                                5 |                             0 |                            1 |               0 |                                   0 |
| WA      |                       42 |                                                           14 |                                8 |                               17 |                             3 |                            0 |               1 |                                   1 |
| WI      |                       96 |                                                            6 |                                6 |                                1 |                             8 |                            5 |               0 |                                   1 |
| WV      |                       37 |                                                            4 |                                0 |                                4 |                             0 |                            0 |               0 |                                   1 |
| WY      |                        8 |                                                            8 |                                4 |                                3 |                             1 |                            1 |               1 |                                   0 |