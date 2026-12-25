# Phase 4 capital match summary

4444 hospitals in 51 states (incl. DC), 2738 of them in a multi-hospital system (primary match: system-level financing). Each rung is a screen, not an eligibility decision. Thresholds come from config.yaml, where each is labelled SOURCED or PLACEHOLDER (see the README's 'Where the numbers come from').

## Matches by rung

| rung                                                       |   primary match |   if it stood alone (all hospitals) |   if it stood alone (system members only) |   listed as alternate |
|:-----------------------------------------------------------|----------------:|------------------------------------:|------------------------------------------:|----------------------:|
| System-level financing                                     |            2738 |                                   0 |                                         0 |                     0 |
| Grants / affiliation / Rural Emergency Hospital conversion |             528 |                                1170 |                                       642 |                     0 |
| USDA Community Facilities loan                             |             211 |                                 364 |                                       153 |                  1160 |
| CDFI / New Markets Tax Credits                             |             370 |                                 736 |                                       366 |                   680 |
| HUD Section 242 / bank loan                                |             289 |                                 909 |                                       620 |                   556 |
| Tax-exempt municipal bonds                                 |             136 |                                 589 |                                       453 |                     0 |
| Sale-leaseback / REIT capital                              |               0 |                                   0 |                                         0 |                   742 |
| Cannot assess                                              |             172 |                                 676 |                                       504 |                     0 |

## HUD Section 242 / bank rung: HUD's tests

Hospitals with headroom figures, system members included (their standalone result). Turnaround exceptions only apply to the multi-year test, and HUD decides each case.

| group                                                | result                                                           |   count |
|:-----------------------------------------------------|:-----------------------------------------------------------------|--------:|
| tested on 3 years                                    | hospitals                                                        |    3480 |
| tested on 3 years                                    | margin test met outright                                         |    1928 |
| tested on 3 years                                    | margin test met only through the turnaround exception            |      63 |
| tested on 3 years                                    | margin test failed, but met if government appropriations counted |     136 |
| tested on 3 years                                    | coverage test met outright                                       |    2590 |
| tested on 3 years                                    | coverage test met only through the turnaround exception          |     265 |
| tested on 3 years                                    | both tests met                                                   |    1951 |
| tested on 3 years                                    | both met and positive under stress (rung met)                    |    1360 |
| tested on the latest year alone (fewer usable years) | hospitals                                                        |     286 |
| tested on the latest year alone (fewer usable years) | margin test met outright                                         |     163 |
| tested on the latest year alone (fewer usable years) | margin test met only through the turnaround exception            |       0 |
| tested on the latest year alone (fewer usable years) | margin test failed, but met if government appropriations counted |      13 |
| tested on the latest year alone (fewer usable years) | coverage test met outright                                       |     205 |
| tested on the latest year alone (fewer usable years) | coverage test met only through the turnaround exception          |       0 |
| tested on the latest year alone (fewer usable years) | both tests met                                                   |     160 |
| tested on the latest year alone (fewer usable years) | both met and positive under stress (rung met)                    |     105 |

## Bond rung: coverage test

Hospitals with headroom figures, system members included. Coverage in the worst stress scenario is tested against the hospital's own debt payments or a typical bond issuer's (2.5% of net patient revenue), whichever is larger.

| tested against        |   hospitals |   coverage met |   rung met (coverage and scale) |
|:----------------------|------------:|---------------:|--------------------------------:|
| its own debt payments |        1030 |            133 |                              78 |
| typical debt load     |        2738 |            814 |                             511 |

## Location data coverage

| fact                                                  |   hospitals |
|:------------------------------------------------------|------------:|
| address geocoded (coordinates and census tract known) |        4396 |
| in an NMTC low-income tract                           |        2173 |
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
| CT      |          27 |         26 |            0 |                 17 |                  9 |                   1 |         0 |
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
| AK      |                       14 |                                                            2 |                                2 |                                1 |                             1 |                            0 |               1 |
| AL      |                       41 |                                                           26 |                                1 |                                8 |                             4 |                            0 |               5 |
| AR      |                       39 |                                                           15 |                                3 |                                9 |                             7 |                            0 |               2 |
| AZ      |                       59 |                                                            1 |                                2 |                                3 |                             7 |                            5 |               2 |
| CA      |                      216 |                                                           38 |                                5 |                               27 |                             8 |                           10 |              12 |
| CO      |                       47 |                                                            8 |                                8 |                               14 |                             5 |                            1 |               0 |
| CT      |                       19 |                                                            2 |                                2 |                                0 |                             0 |                            2 |               2 |
| DC      |                        4 |                                                            1 |                                0 |                                1 |                             0 |                            0 |               0 |
| DE      |                        3 |                                                            0 |                                1 |                                1 |                             1 |                            0 |               0 |
| FL      |                      145 |                                                           10 |                                6 |                                8 |                             4 |                            4 |               4 |
| GA      |                       60 |                                                           19 |                                2 |                               18 |                            10 |                            9 |               9 |
| HI      |                       18 |                                                            2 |                                0 |                                0 |                             0 |                            0 |               0 |
| IA      |                       76 |                                                            1 |                                7 |                                9 |                            17 |                            1 |               1 |
| ID      |                       21 |                                                            8 |                                3 |                                8 |                             2 |                            0 |               1 |
| IL      |                      100 |                                                           20 |                                1 |                               15 |                            23 |                            4 |               7 |
| IN      |                       81 |                                                           15 |                                5 |                                4 |                             5 |                            4 |               0 |
| KS      |                       41 |                                                           37 |                               15 |                               19 |                             8 |                            2 |               8 |
| KY      |                       62 |                                                            2 |                                5 |                                8 |                             7 |                            3 |               1 |
| LA      |                       43 |                                                           16 |                                3 |                               14 |                            20 |                            3 |              11 |
| MA      |                       40 |                                                            6 |                                0 |                                7 |                             2 |                            3 |               2 |
| MD      |                       32 |                                                            3 |                                0 |                                3 |                             3 |                            1 |               1 |
| ME      |                       18 |                                                            4 |                                5 |                                3 |                             2 |                            0 |               1 |
| MI      |                       98 |                                                            6 |                                4 |                                6 |                             5 |                            1 |               7 |
| MN      |                       80 |                                                            9 |                                7 |                               15 |                             9 |                            1 |               2 |
| MO      |                       59 |                                                           19 |                                7 |                                6 |                             5 |                            2 |               1 |
| MS      |                       41 |                                                           17 |                                4 |                               11 |                             7 |                            5 |               8 |
| MT      |                       23 |                                                           11 |                               13 |                                8 |                             5 |                            1 |               0 |
| NC      |                       78 |                                                            4 |                                0 |                                4 |                             6 |                            7 |               1 |
| ND      |                       22 |                                                            7 |                                5 |                                6 |                             3 |                            0 |               1 |
| NE      |                       32 |                                                            9 |                               16 |                               10 |                            15 |                            2 |               4 |
| NH      |                       21 |                                                            1 |                                0 |                                2 |                             1 |                            1 |               0 |
| NJ      |                       36 |                                                           10 |                                1 |                                5 |                             4 |                            5 |               0 |
| NM      |                       25 |                                                            1 |                                2 |                                9 |                             0 |                            2 |               1 |
| NV      |                       24 |                                                            1 |                                1 |                                5 |                             2 |                            1 |               1 |
| NY      |                       71 |                                                           43 |                                3 |                               16 |                            10 |                            3 |               7 |
| OH      |                       98 |                                                           14 |                                5 |                                8 |                             8 |                            7 |               9 |
| OK      |                       73 |                                                           15 |                                5 |                               10 |                             6 |                            2 |               6 |
| OR      |                       40 |                                                            8 |                                3 |                                4 |                             1 |                            0 |               1 |
| PA      |                      103 |                                                           20 |                                3 |                                2 |                             8 |                           10 |               3 |
| RI      |                        9 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |
| SC      |                       42 |                                                            1 |                                2 |                                2 |                             4 |                            1 |               1 |
| SD      |                       31 |                                                            4 |                                5 |                                6 |                             8 |                            3 |               1 |
| TN      |                       79 |                                                            4 |                                2 |                                3 |                             1 |                            0 |               4 |
| TX      |                      209 |                                                           41 |                               24 |                               18 |                            25 |                           15 |              34 |
| UT      |                       33 |                                                            2 |                                3 |                                2 |                             4 |                            0 |               1 |
| VA      |                       56 |                                                            6 |                                0 |                                2 |                             2 |                            5 |               1 |
| VT      |                        5 |                                                            3 |                                0 |                                4 |                             1 |                            1 |               0 |
| WA      |                       39 |                                                           14 |                                8 |                               17 |                             5 |                            0 |               3 |
| WI      |                       91 |                                                            6 |                                7 |                                2 |                             5 |                            9 |               3 |
| WV      |                       33 |                                                            6 |                                1 |                                4 |                             2 |                            0 |               0 |
| WY      |                        8 |                                                            9 |                                4 |                                3 |                             1 |                            0 |               2 |