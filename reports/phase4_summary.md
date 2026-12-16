# Phase 4 capital match summary

4444 hospitals in 51 states (incl. DC), 2738 of them in a multi-hospital system (primary match: system-level financing). Each rung is a screen, not an eligibility decision. Thresholds come from config.yaml, where each is labelled SOURCED, ONE-YEAR STAND-IN or PLACEHOLDER (see the README's 'Where the numbers come from').

## Matches by rung

| rung                                                       |   primary match |   if it stood alone (all hospitals) |   if it stood alone (system members only) |   listed as alternate |
|:-----------------------------------------------------------|----------------:|------------------------------------:|------------------------------------------:|----------------------:|
| System-level financing                                     |            2738 |                                   0 |                                         0 |                     0 |
| Grants / affiliation / Rural Emergency Hospital conversion |             537 |                                1176 |                                       639 |                     0 |
| USDA Community Facilities loan                             |             241 |                                 414 |                                       173 |                  1110 |
| CDFI / New Markets Tax Credits                             |             417 |                                 816 |                                       399 |                   600 |
| HUD Section 242 / bank loan                                |             138 |                                 477 |                                       339 |                   707 |
| Tax-exempt municipal bonds                                 |             201 |                                 885 |                                       684 |                     0 |
| Sale-leaseback / REIT capital                              |               0 |                                   0 |                                         0 |                   742 |
| Cannot assess                                              |             172 |                                 676 |                                       504 |                     0 |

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
| AL      |                       41 |                                                           26 |                                1 |                               11 |                             1 |                            0 |               5 |
| AR      |                       39 |                                                           15 |                                4 |                               12 |                             2 |                            1 |               2 |
| AZ      |                       59 |                                                            1 |                                2 |                                4 |                             5 |                            6 |               2 |
| CA      |                      216 |                                                           40 |                                5 |                               26 |                             2 |                           15 |              12 |
| CO      |                       47 |                                                            8 |                                9 |                               15 |                             2 |                            2 |               0 |
| CT      |                       19 |                                                            2 |                                2 |                                0 |                             0 |                            2 |               2 |
| DC      |                        4 |                                                            1 |                                0 |                                1 |                             0 |                            0 |               0 |
| DE      |                        3 |                                                            0 |                                1 |                                1 |                             0 |                            1 |               0 |
| FL      |                      145 |                                                           10 |                                5 |                                8 |                             2 |                            7 |               4 |
| GA      |                       60 |                                                           19 |                                2 |                               19 |                             5 |                           13 |               9 |
| HI      |                       18 |                                                            2 |                                0 |                                0 |                             0 |                            0 |               0 |
| IA      |                       76 |                                                            1 |                               12 |                               10 |                             8 |                            4 |               1 |
| ID      |                       21 |                                                            8 |                                3 |                                8 |                             2 |                            0 |               1 |
| IL      |                      100 |                                                           22 |                                3 |                               16 |                            14 |                            8 |               7 |
| IN      |                       81 |                                                           15 |                                6 |                                4 |                             0 |                            8 |               0 |
| KS      |                       41 |                                                           37 |                               16 |                               23 |                             3 |                            2 |               8 |
| KY      |                       62 |                                                            2 |                                5 |                                9 |                             5 |                            4 |               1 |
| LA      |                       43 |                                                           16 |                               10 |                               19 |                             8 |                            3 |              11 |
| MA      |                       40 |                                                            6 |                                0 |                                7 |                             1 |                            4 |               2 |
| MD      |                       32 |                                                            3 |                                0 |                                4 |                             1 |                            2 |               1 |
| ME      |                       18 |                                                            4 |                                5 |                                4 |                             0 |                            1 |               1 |
| MI      |                       98 |                                                            6 |                                4 |                                8 |                             3 |                            1 |               7 |
| MN      |                       80 |                                                            9 |                                7 |                               19 |                             4 |                            2 |               2 |
| MO      |                       59 |                                                           19 |                                7 |                                7 |                             2 |                            4 |               1 |
| MS      |                       41 |                                                           17 |                                4 |                               11 |                             6 |                            6 |               8 |
| MT      |                       23 |                                                           11 |                               15 |                                9 |                             2 |                            1 |               0 |
| NC      |                       78 |                                                            4 |                                1 |                                4 |                             3 |                            9 |               1 |
| ND      |                       22 |                                                            7 |                                6 |                                7 |                             1 |                            0 |               1 |
| NE      |                       32 |                                                            9 |                               19 |                               14 |                             8 |                            2 |               4 |
| NH      |                       21 |                                                            1 |                                0 |                                3 |                             0 |                            1 |               0 |
| NJ      |                       36 |                                                           10 |                                1 |                                5 |                             1 |                            8 |               0 |
| NM      |                       25 |                                                            1 |                                1 |                                9 |                             0 |                            3 |               1 |
| NV      |                       24 |                                                            2 |                                1 |                                5 |                             1 |                            1 |               1 |
| NY      |                       71 |                                                           43 |                                3 |                               16 |                             5 |                            8 |               7 |
| OH      |                       98 |                                                           14 |                                5 |                                9 |                             4 |                           10 |               9 |
| OK      |                       73 |                                                           15 |                                5 |                               10 |                             4 |                            4 |               6 |
| OR      |                       40 |                                                            8 |                                3 |                                4 |                             0 |                            1 |               1 |
| PA      |                      103 |                                                           20 |                                3 |                                2 |                             6 |                           12 |               3 |
| RI      |                        9 |                                                            1 |                                0 |                                0 |                             0 |                            0 |               0 |
| SC      |                       42 |                                                            1 |                                2 |                                3 |                             2 |                            2 |               1 |
| SD      |                       31 |                                                            5 |                                8 |                                7 |                             3 |                            3 |               1 |
| TN      |                       79 |                                                            5 |                                2 |                                3 |                             0 |                            0 |               4 |
| TX      |                      209 |                                                           42 |                               28 |                               24 |                            10 |                           19 |              34 |
| UT      |                       33 |                                                            2 |                                3 |                                2 |                             4 |                            0 |               1 |
| VA      |                       56 |                                                            6 |                                0 |                                2 |                             1 |                            6 |               1 |
| VT      |                        5 |                                                            3 |                                0 |                                4 |                             0 |                            2 |               0 |
| WA      |                       39 |                                                           15 |                                8 |                               20 |                             1 |                            0 |               3 |
| WI      |                       91 |                                                            6 |                                7 |                                2 |                             3 |                           11 |               3 |
| WV      |                       33 |                                                            6 |                                1 |                                3 |                             2 |                            1 |               0 |
| WY      |                        8 |                                                            9 |                                4 |                                3 |                             0 |                            1 |               2 |