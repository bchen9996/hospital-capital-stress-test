# Phase 1 data quality report: all states, cost report file 2024

6109 cost reports for 6026 hospitals (CCNs), every facility type. 5244 matched to Hospital General Information; 6107 matched to raw HCRIS, of which 4339 are the same version of the report.

## Reports by state (55)

All facility types. Phase 2 narrows to the in-scope types and the states in config.yaml.

| state   |   reports |   hospitals |   matched_care_compare |   matched_hcris |
|:--------|----------:|------------:|-----------------------:|----------------:|
| AK      |        24 |          24 |                     23 |              24 |
| AL      |       116 |         114 |                     91 |             116 |
| AR      |       109 |         108 |                     83 |             109 |
| AZ      |       125 |         124 |                    103 |             125 |
| CA      |       413 |         404 |                    370 |             412 |
| CO      |       113 |         109 |                     96 |             113 |
| CT      |        40 |          40 |                     35 |              40 |
| DC      |        13 |          12 |                     10 |              13 |
| DE      |        15 |          15 |                     11 |              15 |
| FL      |       271 |         269 |                    211 |             271 |
| GA      |       166 |         163 |                    143 |             166 |
| GU      |         2 |           2 |                      2 |               2 |
| HI      |        25 |          25 |                     22 |              25 |
| IA      |       124 |         122 |                    118 |             124 |
| ID      |        52 |          52 |                     46 |              52 |
| IL      |       205 |         205 |                    187 |             205 |
| IN      |       170 |         169 |                    142 |             170 |
| KS      |       154 |         150 |                    140 |             154 |
| KY      |       121 |         118 |                     99 |             121 |
| LA      |       202 |         201 |                    158 |             202 |
| MA      |       101 |         100 |                     83 |             101 |
| MD      |        59 |          57 |                     55 |              59 |
| ME      |        39 |          39 |                     34 |              39 |
| MI      |       158 |         158 |                    142 |             158 |
| MN      |       141 |         139 |                    135 |             141 |
| MO      |       135 |         134 |                    115 |             135 |
| MP      |         1 |           1 |                      1 |               1 |
| MS      |       116 |         113 |                    105 |             116 |
| MT      |        64 |          64 |                     61 |              64 |
| NC      |       127 |         125 |                    116 |             127 |
| ND      |        50 |          50 |                     45 |              50 |
| NE      |        98 |          97 |                     91 |              98 |
| NH      |        30 |          30 |                     27 |              30 |
| NJ      |        93 |          93 |                     78 |              93 |
| NM      |        52 |          52 |                     44 |              52 |
| NV      |        56 |          53 |                     45 |              56 |
| NY      |       187 |         187 |                    177 |             187 |
| OH      |       232 |         224 |                    194 |             232 |
| OK      |       153 |         149 |                    132 |             153 |
| OR      |        61 |          61 |                     60 |              61 |
| PA      |       214 |         213 |                    178 |             214 |
| PR      |        62 |          61 |                     58 |              62 |
| RI      |        15 |          15 |                     12 |              15 |
| SC      |        84 |          84 |                     62 |              84 |
| SD      |        62 |          62 |                     58 |              62 |
| TN      |       141 |         140 |                    116 |             141 |
| TX      |       584 |         574 |                    453 |             583 |
| UT      |        58 |          58 |                     50 |              58 |
| VA      |       105 |         105 |                     90 |             105 |
| VI      |         2 |           2 |                      2 |               2 |
| VT      |        16 |          16 |                     16 |              16 |
| WA      |       104 |         103 |                     98 |             104 |
| WI      |       157 |         150 |                    144 |             157 |
| WV      |        62 |          61 |                     51 |              62 |
| WY      |        30 |          30 |                     26 |              30 |

## Raw HCRIS: fields added (4)

Three candidate interest measures are pulled; none has been chosen yet. A blank means the hospital reported nothing in that cell.

| field                    |   missing |   pct_missing |
|:-------------------------|----------:|--------------:|
| accumulated_depreciation |       507 |           8.3 |
| interest_ws_a            |      3874 |          63.4 |
| interest_a7_booked       |      5479 |          89.7 |
| interest_a7_allowable    |      3071 |          50.3 |

## Raw HCRIS: agreement with the public file on shared cells (46)

Same-version rows prove the parsing. Different-version rows show how much a report changed between the two CMS snapshots; for those reports the HCRIS value is used.

| version                 | field                  |   compared |   agree |   differ |
|:------------------------|:-----------------------|-----------:|--------:|---------:|
| different record number | cash                   |       1669 |    1663 |        6 |
| different record number | temp_investments       |        306 |     304 |        2 |
| different record number | total_fixed_assets     |       1729 |    1721 |        8 |
| different record number | total_assets           |       1738 |    1726 |       12 |
| different record number | notes_loans_short_term |        847 |     844 |        3 |
| different record number | mortgage_payable       |        237 |     235 |        2 |
| different record number | notes_payable          |        747 |     744 |        3 |
| different record number | unsecured_loans        |        119 |     119 |        0 |
| different record number | other_lt_liabilities   |       1324 |    1317 |        7 |
| different record number | total_lt_liabilities   |       1594 |    1586 |        8 |
| different record number | total_fund_balances    |       1736 |    1726 |       10 |
| different record number | total_patient_revenue  |       1744 |    1733 |       11 |
| different record number | net_patient_revenue    |       1744 |    1726 |       18 |
| different record number | operating_expense      |       1768 |    1743 |       25 |
| different record number | other_income           |       1731 |    1716 |       15 |
| different record number | other_expenses         |        558 |     552 |        6 |
| different record number | net_income             |       1768 |    1738 |       30 |
| different record number | depreciation           |       1752 |    1711 |       41 |
| different record number | salaries               |       1768 |    1752 |       16 |
| different record number | days_medicare          |       1753 |    1414 |      339 |
| different record number | days_medicaid          |       1596 |    1523 |       73 |
| different record number | days_total             |       1763 |    1699 |       64 |
| different record number | medicaid_net_revenue   |       1517 |    1513 |        4 |
| same record number      | cash                   |       3796 |    3796 |        0 |
| same record number      | temp_investments       |        680 |     680 |        0 |
| same record number      | total_fixed_assets     |       4014 |    4014 |        0 |
| same record number      | total_assets           |       4071 |    4071 |        0 |
| same record number      | notes_loans_short_term |       1675 |    1675 |        0 |
| same record number      | mortgage_payable       |        404 |     404 |        0 |
| same record number      | notes_payable          |       1620 |    1620 |        0 |
| same record number      | unsecured_loans        |        177 |     177 |        0 |
| same record number      | other_lt_liabilities   |       2791 |    2791 |        0 |
| same record number      | total_lt_liabilities   |       3537 |    3537 |        0 |
| same record number      | total_fund_balances    |       4062 |    4062 |        0 |
| same record number      | total_patient_revenue  |       4126 |    4126 |        0 |
| same record number      | net_patient_revenue    |       4128 |    4128 |        0 |
| same record number      | operating_expense      |       4258 |    4258 |        0 |
| same record number      | other_income           |       4085 |    4085 |        0 |
| same record number      | other_expenses         |       1073 |    1073 |        0 |
| same record number      | net_income             |       4251 |    4251 |        0 |
| same record number      | depreciation           |       4205 |    4205 |        0 |
| same record number      | salaries               |       4256 |    4256 |        0 |
| same record number      | days_medicare          |       4157 |    4157 |        0 |
| same record number      | days_medicaid          |       3431 |    3431 |        0 |
| same record number      | days_total             |       4209 |    4209 |        0 |
| same record number      | medicaid_net_revenue   |       2856 |    2856 |        0 |

## Raw HCRIS: fixed-asset roll-up failures (0)

Gross fixed assets minus accumulated depreciation should equal Worksheet G line 30.

_None found._

## Raw HCRIS: no matching record (2)



|    ccn | hospital_name                       | ccn_facility_type   | fy_begin            | fy_end              |
|-------:|:------------------------------------|:--------------------|:--------------------|:--------------------|
| 452068 | HIGHCREST HOSPITAL OF WICHITA FALLS | LTCH                | 2024-08-01 00:00:00 | 2025-08-31 00:00:00 |
| 050457 | ST. MARYS MEDICAL CENTER            | STH                 | 2024-08-01 00:00:00 | 2025-06-30 00:00:00 |

## Missing values in Phase 2 fields (22)

Blank cells are left blank. A blank may mean zero or may mean not reported; the file does not say which.

| field                  |   missing |   pct_missing |
|:-----------------------|----------:|--------------:|
| net_patient_revenue    |       235 |           3.8 |
| operating_expense      |        81 |           1.3 |
| other_income           |       291 |           4.8 |
| other_expenses         |      4480 |          73.3 |
| net_income             |        88 |           1.4 |
| depreciation           |       150 |           2.5 |
| cash                   |       644 |          10.5 |
| temp_investments       |      5124 |          83.9 |
| salaries               |        83 |           1.4 |
| mortgage_payable       |      5468 |          89.5 |
| notes_payable          |      3742 |          61.3 |
| unsecured_loans        |      5813 |          95.2 |
| other_lt_liabilities   |      1993 |          32.6 |
| total_lt_liabilities   |       977 |          16   |
| notes_loans_short_term |      3587 |          58.7 |
| total_fund_balances    |       309 |           5.1 |
| days_medicare          |       198 |           3.2 |
| days_medicaid          |      1081 |          17.7 |
| days_total             |       135 |           2.2 |
| medicaid_net_revenue   |      1735 |          28.4 |
| star_rating            |      3027 |          49.5 |
| hospital_type          |       865 |          14.2 |

## Negative values where none should exist (2111)



|    ccn | hospital_name                        | ccn_facility_type   | field                    |             value |
|-------:|:-------------------------------------|:--------------------|:-------------------------|------------------:|
| 041300 | MERCY HOSPITAL PARIS                 | CAH                 | accumulated_depreciation | -295304           |
| 042004 | ARKANSAS EXTENDED CARE HOSP-HOT SPRI | LTCH                | accumulated_depreciation | -146383           |
| 050152 | SAINT FRANCIS MEMORIAL HOSPITAL      | STH                 | accumulated_depreciation |  -71173           |
| 101304 | CALHOUN-LIBERTY HOSPITAL ASSN        | CAH                 | accumulated_depreciation |      -6.69598e+06 |
| 150101 | WHITLEY MEMORIAL HOSPITAL            | STH                 | accumulated_depreciation |      -1.20692e+08 |
| 182010 | ARH ADVANCED CARE - BIG SANDY        | LTCH                | accumulated_depreciation |      -1.52386e+06 |
| 190160 | GLENWOOD REGIONAL MEDICAL CENTER     | STH                 | accumulated_depreciation | -871161           |
| 190176 | EAST JEFFERSON GENERAL HOSPIAL       | STH                 | accumulated_depreciation |   -3829           |
| 220126 | STEWARD NORWOOD HOSPITAL             | STH                 | accumulated_depreciation | -441600           |
| 250042 | NORTHWEST MS REGIONAL MEDICAL CTR    | STH                 | accumulated_depreciation | -230461           |
| 252013 | ALLEGIANCE SPECIALTY HOSPITAL OF GRE | LTCH                | accumulated_depreciation |  -23252           |
| 450641 | NOCONA GENERAL HOSPITAL              | STH                 | accumulated_depreciation |      -5.17361e+06 |
| 500051 | OVERLAKE HOSPITAL MEDICAL CENTER     | STH                 | accumulated_depreciation |      -1.19551e+07 |
| 520063 | ST. JOSEPHS COMM. HOSPT.             | STH                 | accumulated_depreciation |      -1.58575e+08 |
| 670109 | BAYTOWN MEDICAL CENTER OP            | STH                 | accumulated_depreciation |      -1.4326e+07  |
| 010006 | NORTH ALABAMA MEDICAL CENTER         | STH                 | cash                     | -100927           |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | cash                     |      -1.98036e+06 |
| 010019 | HELEN KELLER HOSPITAL                | STH                 | cash                     |      -1.67298e+06 |
| 010049 | MEDICAL CENTER ENTERPRISE            | STH                 | cash                     | -118529           |
| 010055 | FLOWERS HOSPITAL                     | STH                 | cash                     |  -32006           |
| 010061 | HIGHLANDS MEDICAL CENTER             | STH                 | cash                     | -204862           |
| 010085 | DECATUR MORGAN - DECATUR CAMPUS      | STH                 | cash                     |  -87733           |
| 010148 | EVERGREEN MEDICAL CENTER             | STH                 | cash                     |      -2.34162e+06 |
| 010158 | RUSSELLVILLE HOSPITAL                | STH                 | cash                     | -204252           |
| 010779 | BULLOCK COUNTY HOSPITAL              | STH                 | cash                     |  -76662           |
| 012009 | NOLAND HOSPITAL BIRMINGHAM II        | LTCH                | cash                     |  -50331           |
| 012010 | NOLAND HOSPITAL DOTHAN II            | LTCH                | cash                     |   -3878           |
| 012011 | NOLAND HOSPITAL ANNISTON II          | LTCH                | cash                     |  -14111           |
| 012012 | NOLAND HOSPITAL TUSCALOOSA II        | LTCH                | cash                     |   -5448           |
| 014018 | BEHAVIORAL HEALTH CENTERS            | PH                  | cash                     |   -8045           |
| 014019 | CREEKSIDE HOSPITAL                   | PH                  | cash                     |   -9520           |
| 020006 | MAT-SU REGIONAL MED CTR              | STH                 | cash                     | -103072           |
| 022001 | ALASKA SPECIALTY HOSPITAL  LLC       | LTCH                | cash                     |      -5.39168e+07 |
| 030007 | VERDE VALLEY MEDICAL CENTER          | STH                 | cash                     |      -2.23433e+07 |
| 030024 | ST. JOSEPHS HOSPITAL & MEDICAL CTR   | STH                 | cash                     |      -6.3645e+07  |
| 030085 | NORTHWEST MEDICAL CENTER             | STH                 | cash                     |   -8433           |
| 030114 | NORTHWEST MEDICAL CENTER ORO VALLEY  | STH                 | cash                     |   -4087           |
| 030139 | ARIZONA GENERAL HOSPITAL             | STH                 | cash                     |      -1.10592e+07 |
| 030148 | NORTHWEST MEDICAL CENTER SAHUARITA   | STH                 | cash                     |   -1654           |
| 031309 | SAGE MEMORIAL HOSPITAL               | CAH                 | cash                     |      -4.11199e+06 |
| 033036 | MOUNTAIN VALLEY REGIONAL REHABILITAT | RH                  | cash                     |  -21177           |
| 034022 | ACADIA SONORA BEHAVIORAL HOSPITAL    | PH                  | cash                     | -104140           |
| 034029 | OASIS BEHAVIORAL HEALTH              | PH                  | cash                     | -224529           |
| 034030 | PALO VERDE BEHAVIORAL HEALTH         | PH                  | cash                     |  -15091           |
| 034033 | CORNERSTONE BH EL DORADO             | PH                  | cash                     |      -1.22494e+06 |
| 034038 | PHOENIX MEDICAL PSYCHIATRIC HOSPITAL | PH                  | cash                     |  -97651           |
| 034040 | VIA LINDA BEHAVIORAL HOSPITAL        | PH                  | cash                     |  -49186           |
| 034041 | AGAVE RIDGE BEHAVIORAL HOSPITAL      | PH                  | cash                     |   -8015           |
| 040007 | ST VINCENT INFIRMARY MEDICAL CENTER  | STH                 | cash                     |      -1.18479e+09 |
| 040019 | FORREST CITY MEDICAL CENTER          | STH                 | cash                     | -417152           |
| 040022 | NORTHWEST MEDICAL CENTER             | STH                 | cash                     |  -43762           |
| 040050 | OUACHITA COUNTY MEDICAL CENTER       | STH                 | cash                     | -167026           |
| 040055 | BAPTIST HEALTH MEDICAL CENTER - FS   | STH                 | cash                     |  -60559           |
| 040781 | HELENA REGIONAL MEDICAL CENTER       | STH                 | cash                     | -226095           |
| 041330 | PIGGOTT COMMUNITY HOSPITAL           | CAH                 | cash                     | -240185           |
| 041332 | UNITY HEALTH - NEWPORT               | CAH                 | cash                     |      -1.642e+06   |
| 044004 | VANTAGE POINT                        | PH                  | cash                     | -148440           |
| 044005 | BRIDGEWAY HOSPITAL                   | PH                  | cash                     |  -89420           |
| 044006 | VISTA HEALTH-FORT SMITH              | PH                  | cash                     |  -66776           |
| 044007 | RIVENDELL ARKANSAS                   | PH                  | cash                     |   -8455           |
| 044019 | SPRINGWOODS BEHAVIORAL               | PH                  | cash                     | -231882           |
| 044020 | VISTA HEALTH TEXARKANA               | PH                  | cash                     |  -29160           |
| 044022 | CONWAY BEHAVIORAL HEALTH             | PH                  | cash                     | -246523           |
| 050006 | ST. JOSEPH HOSPITAL - EUREKA         | STH                 | cash                     |      -1.34936e+08 |
| 050013 | ADVENTIST HEALTH ST. HELENA          | STH                 | cash                     |      -1.56781e+08 |
| 050038 | SANTA CLARA VALLEY MEDICAL CENTER    | STH                 | cash                     |      -2.37438e+08 |
| 050043 | SUMMIT MEDICAL CENTER                | STH                 | cash                     |      -9.96684e+06 |
| 050058 | GLENDALE MEMORIAL HOSPITAL & HLTH CT | STH                 | cash                     |      -1.76373e+07 |
| 050082 | ST. JOHNS REGIONAL MEDICAL CENTER    | STH                 | cash                     |      -1.69463e+07 |
| 050122 | DAMERON HOSPITAL                     | STH                 | cash                     |      -7.13682e+06 |
| 050125 | REGIONAL MEDICAL CENTER OF SAN JOSE  | STH                 | cash                     |   -6625           |
| 050127 | WOODLAND HEALTHCARE                  | STH                 | cash                     |      -1.43386e+07 |
| 050129 | ST. BERNARDINE MEDICAL CENTER        | STH                 | cash                     |      -1.33354e+07 |
| 050133 | ADVENTIST HEALTH AND RIDEOUT         | STH                 | cash                     |      -2.02935e+08 |
| 050136 | PETALUMA VALLEY HOSPITAL             | STH                 | cash                     |      -1.07521e+08 |
| 050152 | SAINT FRANCIS MEMORIAL HOSPITAL      | STH                 | cash                     |      -1.02047e+08 |
| 050174 | SANTA ROSA MEMORIAL HOSPITAL         | STH                 | cash                     |      -2.45878e+08 |
| 050191 | ST. MARY MEDICAL CENTER              | STH                 | cash                     |      -1.98605e+07 |
| 050204 | PALMDALE REGIONAL MEDICAL CENTER     | STH                 | cash                     |      -1.85414e+06 |
| 050291 | SUTTER SANTA ROSA REGIONAL HOSPITAL  | STH                 | cash                     |    -406           |
| 050298 | BARSTOW COMMUNITY HOSPITAL           | STH                 | cash                     |      -1.13256e+06 |
| 050305 | ALTA BATES MEDICAL CENTER            | STH                 | cash                     |  -11861           |
| 050329 | CORONA REGIONAL MEDICAL CENTER       | STH                 | cash                     |      -1.06545e+06 |
| 050367 | NORTHBAY HOSPITAL GROUP              | STH                 | cash                     |      -3.28428e+06 |
| 050464 | DOCTORS MEDICAL CENTER OF MODESTO    | STH                 | cash                     |   -5601           |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | cash                     |      -4.05619e+07 |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | cash                     |      -1.2909e+08  |
| 050506 | ADVENTIST HEALTH SIERRA VISTA        | STH                 | cash                     |      -5.37167e+07 |
| 050516 | MERCY SAN JUAN MEDICAL CENTER        | STH                 | cash                     |      -4.98112e+06 |
| 050546 | PORTERVILLE DEVELOPMENTAL CENTER     | STH                 | cash                     | -995428           |
| 050567 | MISSION HOSPITAL REG MEDICAL CENTER  | STH                 | cash                     |      -7.36565e+07 |
| 050590 | METHODIST HOSPITAL OF SACRAMENTO     | STH                 | cash                     |      -9.43573e+06 |
| 050701 | SOUTHWEST HEALTHCARE SYSTEM          | STH                 | cash                     |      -3.30404e+06 |
| 050709 | DESERT VALLEY HOSPITAL  INC.         | STH                 | cash                     | -174728           |
| 050744 | ANAHEIM GLOBAL MEDICAL CENTER        | STH                 | cash                     | -154596           |
| 050745 | CHAPMAN GLOBAL MEDICAL CENTER        | STH                 | cash                     | -270747           |
| 050746 | ORANGE COUNTY GLOBAL MEDICAL CENTER  | STH                 | cash                     | -310514           |
| 050747 | SOUTH COAST GLOBAL MEDICAL CENTER    | STH                 | cash                     | -341127           |
| 050755 | SHERMAN OAKS HOSPITAL-HLTH           | STH                 | cash                     |   -1140           |
| 050775 | TEMECULA VALLEY HOSPITAL             | STH                 | cash                     | -845568           |
| 050784 | ADVENTIST HEALTH TULARE              | STH                 | cash                     |      -6.34573e+07 |
| 051302 | SOUTHERN INYO HOSPITAL               | CAH                 | cash                     | -590580           |
| 051309 | JEROLD PHELPS COMMUNITY HOSPITAL     | CAH                 | cash                     |      -3.16463e+06 |
| 051334 | OJAI VALLEY COMMUNITY HOSPITAL       | CAH                 | cash                     | -583103           |
| 051338 | COALINGA REGIONAL MEDICAL CENTER     | CAH                 | cash                     | -225128           |
| 052033 | VIBRA HOSPITAL OF SACRAMENTO         | LTCH                | cash                     | -926465           |
| 052035 | KINDRED HOSPITAL WESTMINSTER         | LTCH                | cash                     |   -1811           |
| 052036 | KINDRED HOSPITAL SAN DIEGO           | LTCH                | cash                     |  -39736           |
| 052045 | KINDRED HOSPITAL BALDWIN PARK        | LTCH                | cash                     |     -28           |
| 052047 | NORTHERN CALIFORNIA REHAB HOSPITAL   | LTCH                | cash                     | -172711           |
| 053032 | SAN JOAQUIN VALLEY REHAB HOSPITAL    | RH                  | cash                     | -105962           |
| 053037 | SAN BERNARDINO - BALLARD REHAB HOSPI | RH                  | cash                     | -613886           |
| 054009 | RESNICK NEUROPSYCHIATRIC HOSPITAL AT | PH                  | cash                     |      -3.5757e+08  |
| 054032 | ALHAMBRA                             | PH                  | cash                     | -212540           |
| 054053 | DEL AMO HOSPITAL                     | PH                  | cash                     | -267277           |
| 054074 | ADVENTIST HEALTH VALLEJO             | PH                  | cash                     |      -3.51912e+06 |
| 054087 | SIERRA VISTA HOSPITAL                | PH                  | cash                     | -561311           |
| 054104 | HERITAGE OAKS HOSPITAL               | PH                  | cash                     |  -21150           |
| 054110 | BHC FREMONT                          | PH                  | cash                     |      -1.24925e+06 |
| 054111 | CANYON RIDGE HOSPITAL                | PH                  | cash                     | -224251           |
| 054123 | ST. JOSEPHS BEHAVIORAL HLTH CENTER   | PH                  | cash                     |      -1.9238e+06  |
| 054130 | PACIFIC GROVE HOSPITAL               | PH                  | cash                     | -122145           |
| 054154 | SAN JOSE BEHAVIORAL HEALTH           | PH                  | cash                     | -233100           |
| 054160 | RIVER VISTA BEHAVIORAL HEALTH        | PH                  | cash                     | -157556           |
| 060028 | SAINT JOSEPH HOSPITAL                | STH                 | cash                     |   -2175           |
| 060044 | ST. ELIZABETH HOSPITAL               | STH                 | cash                     |  -23073           |
| 060071 | DELTA COUNTY MEMORIAL HOSPITAL       | STH                 | cash                     | -581592           |
| 060103 | AVISTA HOSPITAL                      | STH                 | cash                     |      -2.4281e+08  |
| 060113 | ADVENTHEALTH LITTLETON HOSPITAL      | STH                 | cash                     |      -4.43357e+08 |
| 060114 | ADVENTHEALTH PARKER HOSPITAL         | STH                 | cash                     |      -3.62389e+08 |
| 060125 | ADVENT HEALTH CASTLE ROCK HOSP       | STH                 | cash                     |      -2.05168e+08 |
| 062012 | PAM SPECIALTY HOSPITAL OF DENVER     | LTCH                | cash                     |   -1307           |
| 062017 | NORTHERN COLORADO LONG TERM ACUTE HO | LTCH                | cash                     |  -46590           |
| 063039 | PAM HEALTH REHAB HOSPITAL OF GREELEY | RH                  | cash                     |   -3544           |
| 064001 | CO MENTAL HEALTH INSTITUTE - PUEBLO  | PH                  | cash                     |      -2.21755e+06 |
| 064003 | COLORADO MENTAL HEALTH INST-FT LOGAN | PH                  | cash                     | -864104           |
| 064007 | CENTENNIAL PEAKS HOSPITAL            | PH                  | cash                     | -128397           |
| 064009 | CEDAR SPRINGS BEHAVIORAL HOSPITAL    | PH                  | cash                     | -157870           |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  | cash                     | -818547           |
| 064024 | UHS OF DENVER INC                    | PH                  | cash                     | -105527           |
| 064029 | JOHNSTOWN HEIGHTS BEHAVIORAL HEALTH  | PH                  | cash                     |  -22074           |
| 070012 | ROCKVILLE GENERAL HOSPITAL  INC.     | STH                 | cash                     | -106537           |
| 070040 | HEBREW HOME & HOSPITAL               | STH                 | cash                     |  -23840           |
| 083028 | PAM REHAB HOSPITAL OF GEORGETOWN     | RH                  | cash                     |   -2001           |
| 084002 | ROCKFORD                             | PH                  | cash                     | -115999           |
| 084003 | MEADOW WOOD HOSPITAL                 | PH                  | cash                     |  -42714           |
| 084004 | DOVER BEHAVIORAL HEALTH SYSTEM       | PH                  | cash                     | -174671           |
| 084005 | SUN BEHAVIORAL DELAWARE  LLC         | PH                  | cash                     |  -79427           |
| 090001 | GEORGE WASHINGTON UNIV HOSPITAL      | STH                 | cash                     |      -4.24326e+06 |
| 094004 | PSYCH INSTITUE OF WASHINGTON         | PH                  | cash                     |  -81330           |
| 100012 | LEE MEMORIAL HOSPITAL                | STH                 | cash                     |     -75           |
| 100035 | MANATEE MEMORIAL HOSPITAL            | STH                 | cash                     |      -3.68698e+06 |
| 100055 | ADVENTHEALTH - NORTH PINELLAS        | STH                 | cash                     |      -5.7037e+07  |
| 100071 | TGH BROOKSVILLE                      | STH                 | cash                     |      -1.53393e+06 |
| 100187 | PALMETTO GENERAL HOSPITAL            | STH                 | cash                     |    -600           |
| 100226 | HCA FLORIDA ORANGE PARK HOSPITAL     | STH                 | cash                     |   -8628           |
| 100248 | HCA FLORIDA LARGO HOSPITAL           | STH                 | cash                     | -195420           |
| 100249 | TAMPA GENERAL HOSPITAL CRYSTAL RIVER | STH                 | cash                     | -966588           |
| 100299 | LAKEWOOD RANCH MEDICAL CENTER        | STH                 | cash                     | -341288           |
| 101300 | ADVENTHEALTH WAUCHULA                | CAH                 | cash                     |      -6.09732e+06 |
| 101304 | CALHOUN-LIBERTY HOSPITAL ASSN        | CAH                 | cash                     |      -3.17619e+06 |
| 102010 | KINDRED HOSPITAL SOUTH FLORIDA       | LTCH                | cash                     |  -78100           |
| 102012 | CURAHEALTH JACKSONVILLE LLC          | LTCH                | cash                     |    -505           |
| 102018 | PAM SPECIALTY HOSPITAL OF SARASOTA   | LTCH                | cash                     |  -20552           |
| 102025 | KINDRED HOSPITAL THE PALM BEACHES    | LTCH                | cash                     |  -17323           |
| 102026 | ADVENTHEALTH CONNERTON               | LTCH                | cash                     |      -3.56551e+06 |
| 103043 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -3.31184e+06 |
| 103047 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -4.76256e+06 |
| 103056 | PAM HEALTH REHAB HOSPITAL OF TAVARES | RH                  | cash                     |     -99           |
| 103062 | PAM HEALTH REHAB HOSPITAL OF VENICE  | RH                  | cash                     |  -12883           |
| 103064 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -1.41266e+06 |
| 104016 | RIVER POINT BEHAVIORAL HEALTH        | PH                  | cash                     | -237837           |
| 104026 | FT. LAUDERDALE HOSPITAL              | PH                  | cash                     | -547236           |
| 104057 | SPRINGBROOK HOSPITAL                 | PH                  | cash                     | -262355           |
| 104063 | THE WILLOUGH AT NAPLES               | PH                  | cash                     |  -93424           |
| 104069 | WEKIVA SPRINGS CENTER  LLC           | PH                  | cash                     |  -65230           |
| 104070 | PORT ST LUCIE HOSPITAL               | PH                  | cash                     | -181242           |
| 104071 | THE VINES HOSPITAL                   | PH                  | cash                     | -189594           |
| 104072 | CENTRAL FLORIDA BEHAVIORAL HEALTH    | PH                  | cash                     |  -87645           |
| 104073 | EMERALD COAST BEHAVIORAL HOSPITAL    | PH                  | cash                     | -214278           |
| 104074 | PARK ROYAL HOSPITAL                  | PH                  | cash                     |  -27005           |
| 104075 | NORTH TAMPA BEHAVIORAL HEALTH        | PH                  | cash                     | -147189           |
| 104076 | UNIVERSITY BEHAVIORAL CENTER         | PH                  | cash                     | -147897           |
| 104080 | CORAL SHORES BEHAVIORAL HEALTH       | PH                  | cash                     |  -41764           |
| 104081 | OGLETHORPE OF ORLANDO  INC.          | PH                  | cash                     |  -21418           |
| 104082 | PALM POINT BEHAVIORAL HEALTHCARE     | PH                  | cash                     |  -22396           |
| 110027 | ST. MARYS SACRED HEART HOSPITAL      | STH                 | cash                     | -109805           |
| 110075 | EAST GEORGIA REGIONAL MEDICAL CENTER | STH                 | cash                     |   -8647           |
| 110087 | NORTHSIDE HOSPITAL - GWINNETT        | STH                 | cash                     | -448992           |
| 110107 | AHN THE MEDICAL CENTER               | STH                 | cash                     |      -5.93018e+06 |
| 110168 | ADVENTHEALTH REDMOND                 | STH                 | cash                     |      -1.11234e+07 |
| 110209 | TURNING POINT HOSPITAL               | STH                 | cash                     | -282953           |
| 110226 | EMORY HILLANDALE HOSPITAL            | STH                 | cash                     |      -3.06058e+08 |
| 110779 | IRWIN COUNTY REH                     | STH                 | cash                     |      -1.18403e+06 |
| 110780 | FANNIN REGIONAL HOSPITAL             | STH                 | cash                     | -263322           |
| 111336 | MOUNTAIN LAKES MEDICAL CENTER        | CAH                 | cash                     |  -66296           |
| 112006 | EMORY LONG TERM ACUTE CARE           | LTCH                | cash                     |      -4.48045e+07 |
| 113037 | REHABILITATION HOSPITAL OF ATLANTA   | RH                  | cash                     |      -3.31139e+06 |
| 113300 | ARTHUR M. BLANK HOSPITAL  INC.       | CH                  | cash                     |      -4.39014e+06 |
| 113301 | SCOTTISH RITE CHILDRENS MEDICAL CTR  | CH                  | cash                     |      -3.55123e+06 |
| 114004 | SUMMITRIDGE HOSPITAL                 | PH                  | cash                     | -154645           |
| 114008 | COASTAL HARBOR TREATMENT CENTER      | PH                  | cash                     | -128459           |
| 114010 | UHS OF PEACHFORD LP                  | PH                  | cash                     |  -73914           |
| 114016 | ST. SIMONS BY THE SEA                | PH                  | cash                     |  -30775           |
| 114032 | SOUTHERN CRESCENT HOSPITAL           | PH                  | cash                     |  -42486           |
| 114035 | RIVERWOODS BEHAVIORAL HEALTH SYSTEM  | PH                  | cash                     | -348689           |
| 114036 | ACADIA GREENLEAF HOSPITAL            | PH                  | cash                     |  -40540           |
| 120014 | WILCOX MEMORIAL HOSPTIAL             | STH                 | cash                     |  -37642           |
| 130028 | PORTNEUF MEDICAL CENTER              | STH                 | cash                     |      -1.52053e+06 |
| 132002 | VIBRA HOSPITAL OF BOISE              | LTCH                | cash                     |  -75926           |
| 133027 | REHABILITATION HOSPITAL OF THE NORTH | RH                  | cash                     | -579591           |
| 134002 | INTERMOUNTAIN                        | PH                  | cash                     |  -91103           |
| 140010 | ENDEAVOR HEALTH CLINICAL OPERATIONS  | STH                 | cash                     |      -8.74361e+08 |
| 140013 | PROCTOR HOSPITAL                     | STH                 | cash                     |   -2107           |
| 140032 | ST. ANTHONYS MEMORIAL HOSPITAL       | STH                 | cash                     |  -18760           |
| 140052 | OSF SAINT ANTHONYS HEALTH CENTER     | STH                 | cash                     |      -1.47419e+08 |
| 140084 | VISTA MEDICAL CENTER - EAST          | STH                 | cash                     |      -3.86507e+06 |
| 140093 | OSF SACRED HEART MEDICAL CENTER      | STH                 | cash                     |      -1.43656e+08 |
| 140113 | OSF HEART OF MARY MEDICAL CENTER     | STH                 | cash                     |      -1.75314e+08 |
| 140114 | SWEDISH COVENANT HEALTH              | STH                 | cash                     |      -3.53072e+07 |
| 140120 | PEKIN MEMORIAL HOSPITAL              | STH                 | cash                     | -149571           |
| 140125 | GATEWAY REGIONAL                     | STH                 | cash                     |      -3.20812e+07 |
| 140137 | GREENVILLE REGIONAL HOSPITAL         | STH                 | cash                     |      -1.23808e+06 |
| 140145 | ST. JOSEPHS HOSPITAL                 | STH                 | cash                     |  -19267           |
| 140172 | FRANCISCAN ST. JAMES HEALTH          | STH                 | cash                     |      -1.98597e+08 |
| 140231 | EDWARD HOSPITAL                      | STH                 | cash                     | -130009           |
| 140233 | SAINT ANTHONY MEDICAL CENTER         | STH                 | cash                     |      -1.9838e+08  |
| 140252 | NORTHWEST COMMUNITY HOSPITAL         | STH                 | cash                     |      -1.24852e+07 |
| 140291 | GOOD SHEPHERD HOSPITAL               | STH                 | cash                     | -198248           |
| 141316 | HOOPESTON COMMUNITY MEMORIAL HOSPITA | CAH                 | cash                     |  -20974           |
| 141325 | OSF SAINT LUKE MEDICAL CENTER        | CAH                 | cash                     | -728626           |
| 141332 | HILLSBORO AREA HOSPITAL              | CAH                 | cash                     | -662765           |
| 141336 | ST. JOSEPHS HOSPITAL-HIGHLAND IL     | CAH                 | cash                     |  -15701           |
| 141350 | ST. FRANCIS HOSPITAL                 | CAH                 | cash                     |  -10771           |
| 142009 | KINDRED HOSPITAL LAKESHORE           | LTCH                | cash                     |  -28184           |
| 142013 | OSF DIVINE MERCY CONT CARE HOSPITAL  | LTCH                | cash                     |      -6.88925e+06 |
| 143031 | ENCOMPASS HEALTH REHABILITATION INST | RH                  | cash                     | -768384           |
| 144009 | RIVEREDGE HOSPITAL                   | PH                  | cash                     | -455524           |
| 144026 | HARTGROVE HOSPITAL                   | PH                  | cash                     | -194181           |
| 144029 | THE PAVILION FOUNDATION              | PH                  | cash                     | -157079           |
| 144034 | STREAMWOOD                           | PH                  | cash                     | -561512           |
| 144035 | LINDEN OAKS HOSPITAL                 | PH                  | cash                     |    -344           |
| 144043 | MONTROSE BEHAVIORAL HEALTH           | PH                  | cash                     | -164812           |
| 150009 | CLARK MEMORIAL HOSPITAL              | STH                 | cash                     |      -2.13131e+07 |
| 150021 | PARKVIEW HOSPITAL                    | STH                 | cash                     |   -4237           |
| 150075 | BLUFFTON REGIONAL MEDICAL CENTER     | STH                 | cash                     |  -34959           |
| 150090 | FRANCISCAN HEALTH - DYER             | STH                 | cash                     |      -8.23639e+07 |
| 150126 | FRANCISCAN HEALTH CROWN POINT        | STH                 | cash                     |      -1.27148e+08 |
| 150168 | LUTHERAN MUSCULOSKELETAL CENTER      | STH                 | cash                     |   -2802           |
| 150172 | PHYSICIANS MEDICAL CENTER            | STH                 | cash                     |      -1.39504e+06 |
| 150193 | FRANCISCAN HEALTH ORTHOPEDIC CARMEL  | STH                 | cash                     |      -6.58671e+07 |
| 151300 | COMMUNITY HOSPITAL OF BREMEN  INC.   | CAH                 | cash                     | -133384           |
| 151316 | IU HEALTH FRANKFORT HOSPITAL         | CAH                 | cash                     |      -2.17063e+07 |
| 151317 | GREENE COUNTY GENERAL HOSPITAL       | CAH                 | cash                     | -763690           |
| 151320 | IU HEALTH JAY HOSPITAL               | CAH                 | cash                     |      -1.77689e+07 |
| 151330 | ADAMS MEMORIAL HOSPITAL              | CAH                 | cash                     | -239864           |
| 151334 | SCOTT MEMORIAL HOSPITAL              | CAH                 | cash                     |      -3.39253e+06 |
| 152013 | KINDRED HOSPITAL INDIANAPOLIS NORTH  | LTCH                | cash                     |   -4030           |
| 152025 | CENTRAL INDIANA-AMG SPECIALTY HOSPIT | LTCH                | cash                     | -185051           |
| 152028 | VIBRA HOSPITAL OF NORTHWEST INDIANA  | LTCH                | cash                     |  -43759           |
| 153046 | PAM REHAB HOSP OF GREATER INDIANA    | RH                  | cash                     |   -9357           |
| 154041 | BHC MEADOWS HOSPITAL                 | PH                  | cash                     |  -23629           |
| 154047 | MICHIANA BEHAVIORAL HEALTH CTR       | PH                  | cash                     |  -25183           |
| 154051 | WELLSTONE                            | PH                  | cash                     |  -94492           |
| 154057 | OPTIONS BEHAVIORAL HEALTH SYSTEM     | PH                  | cash                     |  -63377           |
| 154058 | DOCTORS NEUROPSYCHIATRIC HOSPITAL    | PH                  | cash                     |  -27026           |
| 154061 | RIVERCREST SPECIALTY HOSPITAL  LLC   | PH                  | cash                     |  -35078           |
| 154063 | NEUROPSYCHIATRIC HOSPITAL OF INDIANA | PH                  | cash                     |  -20474           |
| 154064 | ASSURANCE HEALTH INDIANAPOLIS        | PH                  | cash                     |   -9337           |
| 154065 | NEUROBEHAVIORAL HOSPITAL LLC         | PH                  | cash                     |  -15361           |
| 154066 | BRIGHTWELL BEHAVIORAL HEALTH         | PH                  | cash                     |   -1430           |
| 154068 | MEDICAL BEHAVIORAL HOSPITAL OF INDIA | PH                  | cash                     |  -67620           |
| 154070 | MAPLE HEIGHTS BEHAVIORAL HEALTH      | PH                  | cash                     | -154691           |
| 160001 | UNITYPOINT HEALTH-MARSHALLTOWN       | STH                 | cash                     |  -19294           |
| 160089 | OTTUMWA REGIONAL HEALTH CENTER       | STH                 | cash                     |      -1.72087e+07 |
| 161304 | CHI HEALTH MERCY CORNING             | CAH                 | cash                     | -175515           |
| 164007 | CLIVE BEHAVORIAL HEALTH LLC          | PH                  | cash                     | -149248           |
| 170075 | MERCY HOSPITAL  INC.                 | STH                 | cash                     |  -13849           |
| 170123 | WESLEY MEDICAL CENTER                | STH                 | cash                     |  -96545           |
| 170185 | ST. LUKES SOUTH                      | STH                 | cash                     |      -2.79436e+07 |
| 171373 | ALLEN COUNTY REGIONAL HOSPITAL       | CAH                 | cash                     |      -1.11151e+07 |
| 174025 | ANEW HEALTH                          | PH                  | cash                     |   -5280           |
| 180024 | SPRING VIEW HOSPITAL                 | STH                 | cash                     |   -2011           |
| 180035 | ST ELIZABETH HEALTHCARE              | STH                 | cash                     |      -3.80838e+09 |
| 180043 | ADVENTHEALTH MANCHESTER              | STH                 | cash                     |      -1.59077e+07 |
| 180092 | CLARK REGIONALMEDICAL CENTER         | STH                 | cash                     |  -33803           |
| 180128 | THREE RIVERS MEDICAL CENTER          | STH                 | cash                     | -416880           |
| 180139 | KENTUCKY RIVER MEDICAL CENTER        | STH                 | cash                     | -190815           |
| 181301 | MARCUM & WALLACE MEMORIAL HOSPITAL   | CAH                 | cash                     |      -1.83082e+06 |
| 183030 | GATEWAY REHAB AT FLORENCE            | RH                  | cash                     | -321232           |
| 183033 | BAPTIST HEALTH REHABILITATION HOSPIT | RH                  | cash                     |      -6.86713e+06 |
| 184007 | THE BROOK - DUPONT                   | PH                  | cash                     | -123779           |
| 184008 | TEN BROECK HOSPITAL - KMI            | PH                  | cash                     |  -55190           |
| 184009 | RIDGE                                | PH                  | cash                     |  -29534           |
| 184012 | LINCOLN TRAIL BEHAVIORAL HEALTH      | PH                  | cash                     |  -58148           |
| 184014 | FIRST HOSPITAL HOPKINSVILLE          | PH                  | cash                     | -272345           |
| 184017 | RIVENDELL BEHAVIORAL HEALTH SRVCS KY | PH                  | cash                     | -145951           |
| 190005 | UNIVERSITY MEDICAL CTR. AT NEW ORLEA | STH                 | cash                     |  -15095           |
| 190015 | NORTH OAKS MEDICAL CENTER            | STH                 | cash                     |      -2.62258e+07 |
| 190039 | WEST JEFFERSON MEDICAL CENTER        | STH                 | cash                     |      -1.85e+08    |
| 190046 | TOURO INFIRMARY                      | STH                 | cash                     | -213854           |
| 190086 | NORTH LOUISIANA MEDICAL CENTER       | STH                 | cash                     |      -2.45846e+07 |
| 190090 | WINN PARISH MEDICAL CENTER           | STH                 | cash                     |      -1.90987e+06 |
| 190099 | AVOYELLES HOSPITAL                   | STH                 | cash                     |      -1.15705e+06 |
| 190106 | OAKDALE COMMUNITY HOSPITAL           | STH                 | cash                     |      -1.13495e+06 |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | cash                     |      -6.09717e+06 |
| 190167 | MERCY REGIONAL MEDICAL CENTER        | STH                 | cash                     | -720863           |
| 190218 | SABINE MEDICAL CENTER                | STH                 | cash                     |      -1.58388e+06 |
| 190300 | ST. CHARLES SURGICAL HOSPITAL        | STH                 | cash                     | -496490           |
| 191304 | NORTH CADDO MEDICAL CENTER           | CAH                 | cash                     | -395275           |
| 192008 | SAGE SPECIALTY CARE HOSPITAL         | LTCH                | cash                     |      -2.98823e+07 |
| 192029 | LAFAYETTE-AMG  SPECIALTY HOSPITAL    | LTCH                | cash                     |  -61158           |
| 192031 | CORNERSTONE SPECIALTY WEST MONROE    | LTCH                | cash                     |    -166           |
| 192036 | POST ACUTE MEDICAL OF HAMMOND        | LTCH                | cash                     |  -18083           |
| 192037 | HOUMA - AMG SPECIALTY HOSPITAL       | LTCH                | cash                     |  -75620           |
| 192048 | PAM II OF COVINGTON                  | LTCH                | cash                     |  -25077           |
| 192057 | SAGE SPECIALTY & REHAB OF LAFAYETTE  | LTCH                | cash                     |      -1.1442e+07  |
| 193050 | TITAN REHAB HOSPITAL OF ROSEPINE     | RH                  | cash                     |  -56538           |
| 193069 | STERLINGTON CRITICAL ACCESS HOSPITAL | RH                  | cash                     |  -61645           |
| 193078 | SAGE REHAB HOSPITAL                  | RH                  | cash                     |      -1.25779e+07 |
| 193079 | OASIS POINT REHABILITATION HOSPITAL  | RH                  | cash                     | -520951           |
| 193097 | COVINGTON AMG REHABILITATION HOSPITA | RH                  | cash                     |  -27094           |
| 194020 | BRENTWOOD BEHAVIORAL-SHREVEPORT      | PH                  | cash                     | -424830           |
| 194022 | LONGLEAF HOSPITAL                    | PH                  | cash                     | -221795           |
| 194031 | RIVER OAKS HOSPITAL                  | PH                  | cash                     |  -64297           |
| 194044 | ACADIA VERMILION HOSPITAL            | PH                  | cash                     |  -48173           |
| 194056 | COMMUNITY CARE HOSPITAL              | PH                  | cash                     | -254963           |
| 194069 | COVINGTON BEHAVIORAL HEALTH          | PH                  | cash                     | -291090           |
| 194083 | FREEDOM BEHAVIORAL HOSPITAL OF BASTR | PH                  | cash                     |  -59480           |
| 194085 | COMPASS BEHAVIORAL HEALTH CENTER OF  | PH                  | cash                     |  -19554           |
| 194088 | ST. JAMES BEHAVIORAL HEALTH HOSP     | PH                  | cash                     |  -37693           |
| 194107 | BATON ROUGE BEHAVIORAL HOSPITAL      | PH                  | cash                     |  -34243           |
| 194120 | STONEBRIDGE BEHAVIORAL HOSPITAL      | PH                  | cash                     |  -15141           |
| 194121 | FREEDOM BEHAVIORAL HOSPITAL OF LEESV | PH                  | cash                     |  -29267           |
| 200018 | THE AROOSTOOK MEDICAL CENTER         | STH                 | cash                     |      -3.10125e+06 |
| 200019 | SOUTHERN MAINE HEALTH CARE           | STH                 | cash                     | -134456           |
| 200037 | FRANKLIN MEMORIAL HOSPITAL           | STH                 | cash                     |  -14422           |
| 200041 | INLAND HOSPITAL                      | STH                 | cash                     |      -3.17817e+07 |
| 200050 | MAINE COAST MEMORIAL HOSPITAL        | STH                 | cash                     |      -1.23377e+07 |
| 210016 | AHC WHITE OAK MEDICAL CENTER         | STH                 | cash                     |      -1.45432e+08 |
| 210018 | MEDSTAR MONTGOMERY MEDICAL CENTER    | STH                 | cash                     |  -32849           |
| 210060 | FORT WASHINGTON MEDICAL CENTER       | STH                 | cash                     |      -8.71556e+06 |
| 210062 | MEDSTAR SOUTHERN MARYLAND HOSPITAL C | STH                 | cash                     |   -4984           |
| 220015 | COOLEY DICKINSON HOSPITAL            | STH                 | cash                     |      -9.92982e+06 |
| 220019 | HARRINGTON MEMORIAL HOSPITAL         | STH                 | cash                     | -776913           |
| 220033 | BEVERLY HOSPITAL                     | STH                 | cash                     |  -41326           |
| 220075 | MASSACHUSETTS EYE AND EAR INFIRMARY  | STH                 | cash                     |      -9.72814e+07 |
| 220083 | BETH ISRAEL DEACONESS HOSPITAL- NEED | STH                 | cash                     |  -71614           |
| 220119 | FAULKNER HOSPITAL                    | STH                 | cash                     |      -4.57865e+06 |
| 221304 | NORTH ADAMS REGIONAL HOSPITAL        | CAH                 | cash                     |  -19854           |
| 222000 | SPAULDING HOSPITAL CAMBRIDGE         | LTCH                | cash                     | -607000           |
| 222043 | VIBRA HOSP OF SOUTHEASTERN MASS      | LTCH                | cash                     | -962829           |
| 222046 | VIBRA HOSPITAL OF WESTERN MASSACHUSE | LTCH                | cash                     | -942404           |
| 223032 | REHAB HOSPITAL OF CAPE & ISLANDS     | RH                  | cash                     | -651376           |
| 224013 | THE ARBOUR HOSPITAL                  | PH                  | cash                     | -123554           |
| 224018 | HUMAN RESOURCE INSTITUTE             | PH                  | cash                     | -100850           |
| 224021 | FULLER MEMORIAL HOSPITAL             | PH                  | cash                     |  -77652           |
| 224038 | WALDEN BEHAVIORAL CARE               | PH                  | cash                     |  -23691           |
| 224039 | HAVERHILL PAVILION                   | PH                  | cash                     |  -22732           |
| 230022 | INSIGHT HOSPITAL AND MEDICAL CENTER  | STH                 | cash                     | -114023           |
| 230041 | BAY REGIONAL MEDICAL CENTER          | STH                 | cash                     |      -1.5544e+07  |
| 230077 | MYMICHIGAN MEDICAL CENTER SAGINAW    | STH                 | cash                     |      -1.03468e+08 |
| 230080 | MCLAREN CENTRAL MICHIGAN             | STH                 | cash                     |      -2.60838e+06 |
| 230100 | MYMICHIGAN MEDICAL CENTER TAWAS      | STH                 | cash                     |      -7.22234e+06 |
| 230105 | MCLAREN NORTHERN MICHIGAN            | STH                 | cash                     |      -1.98911e+07 |
| 230108 | PORTAGE HEALTH SYSTEM                | STH                 | cash                     |  -51442           |
| 230141 | MCLAREN FLINT                        | STH                 | cash                     |      -2.39844e+07 |
| 230197 | GENESYS REGIONAL MEDICAL CTR.        | STH                 | cash                     |      -6.12987e+06 |
| 230227 | MCLAREN MACOMB                       | STH                 | cash                     |      -1.02899e+07 |
| 230279 | ST. JOHN BRIGHTON                    | STH                 | cash                     |   -6853           |
| 230779 | STURGIS HOSPITAL  INC.               | STH                 | cash                     |      -2.5262e+07  |
| 231305 | MYMICHIGAN MEDICAL CENTER STANDISH   | CAH                 | cash                     |      -3.89082e+06 |
| 234038 | STONECREST                           | PH                  | cash                     | -199978           |
| 234044 | BRIGHTWELL BEHAVIORAL HEALTH         | PH                  | cash                     |  -17962           |
| 234046 | BRONSON BEHAVIORAL HEALTH HOSPITAL   | PH                  | cash                     |  -81275           |
| 240019 | SMDC MEDICAL CENTER                  | STH                 | cash                     |      -1.13745e+08 |
| 241300 | MAHNOMEN HEALTH CENTER               | CAH                 | cash                     |  -92234           |
| 241323 | MADELIA HEALTH                       | CAH                 | cash                     | -602933           |
| 241370 | ST. GABRIELS HOSPITAL                | CAH                 | cash                     | -392698           |
| 250007 | BILOXI REGIONAL MEDICAL CENTER       | STH                 | cash                     |      -1.38294e+06 |
| 250069 | OCHSNER RUSH MEDICAL CENTER          | STH                 | cash                     |      -1.56259e+07 |
| 250138 | RIVER OAKS HOSPITAL                  | STH                 | cash                     |  -64188           |
| 250151 | ALLIANCE HEALTH CENTER               | STH                 | cash                     | -111485           |
| 250167 | METHODIST H/C OLIVE BRANCH HOSPITAL  | STH                 | cash                     |      -3.50402e+06 |
| 250168 | UMMC-GRENADA                         | STH                 | cash                     |      -8.09412e+06 |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | cash                     |      -2.76652e+06 |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | cash                     |      -5.02525e+06 |
| 251305 | LAWRENCE COUNTY HOSPITAL             | CAH                 | cash                     | -144867           |
| 251319 | UNIVERSITY HOSPITAL & CLINICS - HOLM | CAH                 | cash                     |      -5.87959e+06 |
| 251339 | QUITMAN COMMUNITY HOSPITAL           | CAH                 | cash                     | -736194           |
| 252013 | ALLEGIANCE SPECIALTY HOSPITAL OF GRE | LTCH                | cash                     | -200661           |
| 254005 | PARKWOOD HOSPITAL                    | PH                  | cash                     | -100288           |
| 254007 | BRENTWOOD BEHAVIORAL HEALTHCARE      | PH                  | cash                     | -355820           |
| 254009 | NORTH MISSISSIPPI STATE HOSPITAL     | PH                  | cash                     |      -2.51877e+06 |
| 260048 | UNIVERSITY HEALTH TRUMAN MED CENTER  | STH                 | cash                     |      -1.05895e+06 |
| 260057 | CAMERON REGIONAL MEDICAL CENTER      | STH                 | cash                     | -773926           |
| 260078 | OZARKS MEDICAL CENTER                | STH                 | cash                     |      -1.01543e+06 |
| 260095 | CENTERPOINT MEDICAL CENTER           | STH                 | cash                     |   -5666           |
| 260102 | UNIVERSITY HEALTH LAKEWOOD MED CTR   | STH                 | cash                     |   -7368           |
| 260104 | SSM HEALTH DEPAUL HOSPITAL           | STH                 | cash                     |      -1.46395e+07 |
| 260108 | MISSOURI BAPTIST MEDICAL CENTER      | STH                 | cash                     |  -49685           |
| 262020 | LANDMARK HOSPITAL OF COLUMBIA  LLC   | LTCH                | cash                     |  -60111           |
| 264012 | CENTERPOINTE HOSPITAL                | PH                  | cash                     | -272995           |
| 264024 | LAKELAND REGIONAL HOSPITAL           | PH                  | cash                     | -132666           |
| 264030 | SIGNATURE PSYCH HOSPITAL             | PH                  | cash                     |  -15309           |
| 264032 | CENTERPOINTE HOSPITAL OF COLUMBIA    | PH                  | cash                     |  -41916           |
| 264034 | SOUTHEAST BEHAVIORAL HOSPITAL        | PH                  | cash                     |  -81152           |
| 271347 | HOLY ROSARY HOSPITAL                 | CAH                 | cash                     |  -50124           |
| 281323 | CHI HEALTH SCHUYLER                  | CAH                 | cash                     | -535000           |
| 290009 | ST MARYS REGIONAL MEDICAL CENTER     | STH                 | cash                     | -204276           |
| 290012 | ST. ROSE DOMINICAN - DELIMA          | STH                 | cash                     |      -5.39296e+06 |
| 290021 | VALLEY HOSPITAL MEDICAL CENTER       | STH                 | cash                     |      -1.35732e+06 |
| 290032 | NORTHERN NEVADA MEDICAL CENTER       | STH                 | cash                     |      -1.52048e+06 |
| 290039 | MOUNTAIN VIEW HOSPITAL               | STH                 | cash                     |  -14278           |
| 290041 | SUMMERLIN HOSPITAL MEDICAL CENTER    | STH                 | cash                     |      -1.50568e+06 |
| 290045 | ST. ROSE DOMINICAN - SIENA           | STH                 | cash                     |      -9.76755e+06 |
| 290046 | SPRING VALLEY HOSPITAL MEDICAL CNTR  | STH                 | cash                     |      -1.60746e+06 |
| 290053 | ST. ROSE DOMINICAN - SAN MARTIN      | STH                 | cash                     |      -1.15967e+07 |
| 290054 | CENTENNIAL HILLS HOSPITAL            | STH                 | cash                     | -603415           |
| 290057 | HENDERSON HOSPITAL                   | STH                 | cash                     |      -1.20796e+06 |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 | cash                     | -914022           |
| 291307 | MESA VIEW REGIONAL HOSPITAL          | CAH                 | cash                     | -688326           |
| 291311 | DESERT VIEW REGIONAL MEDICAL CENTER  | CAH                 | cash                     | -255815           |
| 292004 | PAM SPECIALTY HOSPITAL OF RENO       | LTCH                | cash                     |    -327           |
| 292006 | PAM SPECIALTY HOSPITAL OF LAS VEGAS  | LTCH                | cash                     |  -38535           |
| 292007 | LAS VEGAS AMG SPECIALTY HOSPITAL     | LTCH                | cash                     |  -23390           |
| 293034 | PAM REHAB HOSP OF CENTENNIAL HILLS   | RH                  | cash                     |  -82392           |
| 294002 | SOUTHERN NEVADA ADULT MENTAL HEALTH  | PH                  | cash                     |      -3.33265e+07 |
| 294010 | SPRING MOUNTAIN SAHARA               | PH                  | cash                     |   -6770           |
| 294010 | SPRING MOUNTAIN SAHARA               | PH                  | cash                     |    -887           |
| 294011 | SPRING MOUNTAIN TREATMENT CENTER     | PH                  | cash                     |  -31077           |
| 294011 | SPRING MOUNTAIN TREATMENT CENTER     | PH                  | cash                     |  -47019           |
| 300003 | MARY HITCHCOCK MEMORIAL HOSP         | STH                 | cash                     |      -8.43188e+06 |
| 300017 | PARKLAND MEDICAL CENTER              | STH                 | cash                     |   -2455           |
| 301306 | CONCORD HOSPITAL - FRANKLIN          | CAH                 | cash                     |   -2441           |
| 310010 | PRINCETON HEALTHCARE SYSTEM          | STH                 | cash                     |      -4.59548e+06 |
| 310011 | CAPE REGIONAL MEDICAL CENTER         | STH                 | cash                     |      -1.18408e+06 |
| 310045 | ENGLEWOOD HOSPITAL & MED CTR         | STH                 | cash                     |      -6.01619e+06 |
| 310130 | HACKENSACK UMC AT PASCACK VALLEY     | STH                 | cash                     | -564030           |
| 314001 | SUMMIT OAKS HOSPITAL                 | PH                  | cash                     | -452842           |
| 314021 | HAMPTON HOSPITAL                     | PH                  | cash                     | -138665           |
| 320006 | EASTERN NEW MEXICO MEDICAL CENTER    | STH                 | cash                     |  -35171           |
| 320065 | COVENANT HEALTH HOBBS HOSPITAL       | STH                 | cash                     |      -1.08309e+08 |
| 321309 | MIMBRES MEMORIAL HOSPITAL            | CAH                 | cash                     | -134810           |
| 321312 | ALTA VISTA REGIONAL HOSPITAL         | CAH                 | cash                     |      -2.65673e+06 |
| 322002 | KINDRED HOSPITAL ALBUQUERQUE         | LTCH                | cash                     |   -4161           |
| 323027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -1.33598e+06 |
| 324010 | BHC MESILLA VALLEY HOSPITAL LLC      | PH                  | cash                     |  -71663           |
| 324012 | THE PEAK HOSPITAL                    | PH                  | cash                     | -234605           |
| 330277 | CORNING HOSPITAL                     | STH                 | cash                     |  -13546           |
| 340032 | GASTON MEMORIAL HOSPITAL             | STH                 | cash                     | -198492           |
| 340047 | NORTH CAROLINA BAPTIST HOSPITAL      | STH                 | cash                     |      -4.01598e+06 |
| 340085 | THOMASVILLE MEDICAL CENTER           | STH                 | cash                     | -111843           |
| 340087 | THE MCDOWELL HOSPITAL                | STH                 | cash                     |   -4692           |
| 340109 | SENTARA ALBEMARLE REGL MED CTR LLC   | STH                 | cash                     |      -1.742e+07   |
| 340168 | WILMINGTON TREATMENT CENTER INC      | STH                 | cash                     | -100804           |
| 340187 | DAVIE MEDICAL CENTER                 | STH                 | cash                     | -355607           |
| 341317 | LIFEBRITE COMM HOSP OF STOKES        | CAH                 | cash                     |  -64079           |
| 342013 | PAM SPECIALTY HOSP. OF ROCKY MOUNT   | LTCH                | cash                     |  -17635           |
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                | cash                     |  -16467           |
| 344007 | OLD VINEYARD                         | PH                  | cash                     | -304369           |
| 344014 | HOLLY HILLS HOSPITAL                 | PH                  | cash                     | -512056           |
| 344016 | BRYNN MARR HOSPITAL                  | PH                  | cash                     |  -46188           |
| 344030 | STRATEGIC BEHAVIORAL CENTER LELAND   | PH                  | cash                     |  -82271           |
| 344035 | RALEIGH OAKS BEHAVIORAL HEALTH       | PH                  | cash                     | -206883           |
| 344036 | DAVIS REGIONAL MEDICAL CENTER        | PH                  | cash                     |   -5389           |
| 351325 | ST. LUKES HOSPITAL                   | CAH                 | cash                     |      -1.11725e+06 |
| 352004 | VIBRA HOSPITAL OF FARGO  LLC         | LTCH                | cash                     | -220590           |
| 352005 | VIBRA HOSPITAL OF CENTRAL DAKOTAS  L | LTCH                | cash                     | -131276           |
| 353027 | ALTRU REHABILITATION HOSPITAL        | RH                  | cash                     |      -4.97216e+06 |
| 354004 | PRAIRIE ST. JOHNS                    | PH                  | cash                     |  -99458           |
| 360010 | UNION HOSPITAL ASSOCIATION           | STH                 | cash                     |      -1.24581e+08 |
| 360016 | JEWISH HOSPITAL OF CINCINNATI        | STH                 | cash                     |  -23959           |
| 360027 | AKRON GENERAL MEDICAL CENTER         | STH                 | cash                     |  -34889           |
| 360048 | UNIV OF TOLEDO MEDL CENTER           | STH                 | cash                     |      -4.85664e+07 |
| 360064 | ST. ELIZABETH HEALTH CENTER          | STH                 | cash                     |  -38231           |
| 360070 | CCF MERCY MEDICAL CENTER             | STH                 | cash                     | -959796           |
| 360085 | THE OHIO STATE UNIVERSITY HOSPITAL   | STH                 | cash                     |      -2.68427e+09 |
| 360086 | SPRINGFIELD REGIONAL MEDICAL CENTER  | STH                 | cash                     |      -4.66839e+07 |
| 360112 | ST VINCENT MEDICAL CENTER            | STH                 | cash                     | -321905           |
| 360137 | UH CLEVELAND MEDICAL CENTER          | STH                 | cash                     | -897000           |
| 360172 | MERCY REGIONAL MEDICAL CENTER        | STH                 | cash                     |      -2.20098e+08 |
| 360175 | CLINTON MEMORIAL HOSPITAL            | STH                 | cash                     |  -95372           |
| 361310 | MERCY HEALTH-WILLARD HOSPITAL LLC    | CAH                 | cash                     |  -26252           |
| 363034 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -3.03643e+06 |
| 363302 | RAINBOW BABIES & CHILDRENS HOSPITAL  | CH                  | cash                     | -897000           |
| 363309 | NATIONWIDE CHILDRENS HOSP TOLEDO LLC | CH                  | cash                     |      -2.09577e+06 |
| 364029 | LAURELWOOD HOSPITAL                  | PH                  | cash                     |  -85966           |
| 364036 | ARROWHEAD HOSPITAL                   | PH                  | cash                     |  -55064           |
| 364038 | BELMONT PINES                        | PH                  | cash                     |  -60315           |
| 364047 | RIDGEVIEW HOSPITAL                   | PH                  | cash                     |  -17163           |
| 364048 | HAVEN BEHAVIORAL SVCS DAYTON         | PH                  | cash                     |   -1632           |
| 364054 | GBH - GENEVA                         | PH                  | cash                     |  -45992           |
| 364056 | ASSURANCE HEALTH CINCINNATI          | PH                  | cash                     |  -17026           |
| 364058 | SUN BEHAVIORAL COLUMBUS              | PH                  | cash                     | -653138           |
| 364059 | ASSURANCE HEALTH HUDSON              | PH                  | cash                     |   -3374           |
| 364060 | GBH - YOUNGSTOWN                     | PH                  | cash                     |  -88551           |
| 370001 | HILLCREST MEDICAL CENTER             | STH                 | cash                     | -120532           |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | cash                     |      -1.59004e+06 |
| 370004 | INTEGRIS MIAMI HOSPITAL              | STH                 | cash                     |      -3.76109e+07 |
| 370015 | HILLCREST HOSPITAL PRYOR             | STH                 | cash                     |  -60389           |
| 370016 | INTEGRIS HEALTH ENID HOSPITAL        | STH                 | cash                     |      -1.46285e+06 |
| 370026 | ST MARYS REGL MEDICAL CENTER         | STH                 | cash                     | -297999           |
| 370039 | HILLCREST HOSPITAL CLAREMORE         | STH                 | cash                     |  -20767           |
| 370097 | SOUTHWESTERN MEDICAL CENTER          | STH                 | cash                     | -351769           |
| 370113 | INTEGRIS GROVE  HOSPITAL             | STH                 | cash                     |      -1.73733e+07 |
| 370166 | WAGONER HOSPITAL AUTHORITY           | STH                 | cash                     | -242538           |
| 370178 | ADAIR COUNTY  HEALTH CENTER          | STH                 | cash                     |      -2.40519e+07 |
| 370192 | NORTHWEST SURGICAL HOSPITAL          | STH                 | cash                     | -132348           |
| 372005 | OKC-AMG SPECIALTY HOSPITAL           | LTCH                | cash                     |  -76367           |
| 372012 | INSPIRE SPECIALTY HOSPITAL - MW CITY | LTCH                | cash                     | -276742           |
| 372018 | POST ACUTE MEDICAL TULSA             | LTCH                | cash                     |  -23034           |
| 374006 | CARL ALBERT COMMUNITY MENTAL HEALTH  | PH                  | cash                     |      -1.33279e+06 |
| 374008 | JIM TALIAFERRO COMM MENTAL HLTH CNTR | PH                  | cash                     |      -1.07823e+06 |
| 374016 | ROLLING HILLS HOSPITAL               | PH                  | cash                     | -191407           |
| 374023 | CEDAR RIDGE HOSPITAL                 | PH                  | cash                     |  -81681           |
| 374026 | TULSA CENTER FOR BEHAVIORAL HEALTH   | PH                  | cash                     | -604367           |
| 380017 | LEGACY GOOD SAMARITAN HOSPITAL       | STH                 | cash                     |      -2.06735e+06 |
| 380020 | MCKENZIE-WILLAMETTE HOSPITAL         | STH                 | cash                     |      -1.30372e+06 |
| 380029 | SILVERTON HOSPITAL                   | STH                 | cash                     |  -90013           |
| 380060 | ADVENTIST MEDICAL CENTER-PORTLAND    | STH                 | cash                     |      -7.00817e+06 |
| 380071 | WILLAMETTE VALLEY MEDICAL CENTER     | STH                 | cash                     |      -1.1199e+06  |
| 382004 | VIBRA SPECIALTY HOSP PORTLAND        | LTCH                | cash                     |  -24498           |
| 384008 | OREGON STATE HOSPITAL                | PH                  | cash                     |      -5.06928e+06 |
| 384012 | UBH OF OREGON LLD D/BA CEDAR HILLS   | PH                  | cash                     | -325845           |
| 390036 | HERITAGE VALLEY BEAVER               | STH                 | cash                     |      -1.52843e+08 |
| 390062 | NASON HOSPITAL                       | STH                 | cash                     |  -26029           |
| 390070 | LOWER BUCKS HOSPITAL                 | STH                 | cash                     | -351169           |
| 390079 | ROBERT PACKER HOSPITAL               | STH                 | cash                     | -489905           |
| 390137 | WILKES-BARRE GENERAL HOSPITAL        | STH                 | cash                     | -984024           |
| 390139 | BRYN MAWR HOSPITAL                   | STH                 | cash                     |      -2.24097e+07 |
| 390145 | WESTMORELAND REGIONAL  HOSPITAL      | STH                 | cash                     |  -13884           |
| 390160 | CANONSBURG GENERAL HOSPITAL          | STH                 | cash                     |  -21346           |
| 390179 | THE CHESTER COUNTY HOSPITAL          | STH                 | cash                     |      -1.40014e+08 |
| 390219 | LATROBE AREA HOSPITAL                | STH                 | cash                     |      -1.55724e+06 |
| 390223 | PRESBYTERIAN MEDICAL CENTER          | STH                 | cash                     |      -2.68687e+07 |
| 390237 | REGIONAL HOSPITAL OF SCRANTON        | STH                 | cash                     |      -1.62586e+06 |
| 390331 | WILLS EYE HOSPITAL                   | STH                 | cash                     | -960392           |
| 391305 | TROY COMMUNITY HOSPITAL              | CAH                 | cash                     |  -13910           |
| 392025 | POST ACUTE MEDICAL AT NANTICOKE      | LTCH                | cash                     |   -7905           |
| 392027 | KINDRED HOSPITAL PHILADELPHIA        | LTCH                | cash                     |  -16658           |
| 393035 | GOOD SHEPHERD REHABILITATION HOSPITA | RH                  | cash                     |  -22922           |
| 394008 | FRIENDS BEHAVIORAL HEALTH SYSTEM     | PH                  | cash                     | -121408           |
| 394023 | BELMONT BEHAVIORAL HEALTHCARE        | PH                  | cash                     | -233519           |
| 394027 | FAIRMOUNT HOSPITAL                   | PH                  | cash                     | -142061           |
| 394034 | THE HORSHAM CLINIC                   | PH                  | cash                     | -226311           |
| 394040 | THE MEADOWS HOSPITAL                 | PH                  | cash                     |  -58863           |
| 394043 | CLARION PSYCHIATRIC HOSPITAL         | PH                  | cash                     | -282947           |
| 394049 | BROOKE GLEN BEHAVIORAL HOSPITAL      | PH                  | cash                     | -127545           |
| 394050 | ROXBURY PSYCHIATRIC HOSPITAL         | PH                  | cash                     |  -49881           |
| 394055 | LANCASTER BEHAVIORAL HEALTH HOSPITAL | PH                  | cash                     |    -522           |
| 394059 | GEISINGER BEHAVIORAL HEALTH CTR NE   | PH                  | cash                     | -367767           |
| 400032 | BAYAMON MEDICAL CENTER               | STH                 | cash                     | -646727           |
| 400114 | HOSPITAL DR. ALEJANDRO OTERO         | STH                 | cash                     | -619835           |
| 400135 | CENTRO COMPRENSIVO DE CANCER         | STH                 | cash                     |      -1.12408e+06 |
| 413026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -6.43141e+06 |
| 420010 | CAROLINA PINES REGIONAL MEDICAL CENT | STH                 | cash                     |   -3617           |
| 420018 | PRISMA HEALTH RICHLAND HOSPITAL      | STH                 | cash                     |  -48548           |
| 420019 | MUSC HEALTH CHESTER MEDICAL CENTER   | STH                 | cash                     |      -5.4097e+06  |
| 420023 | ST. FRANCIS HOSPITAL INC             | STH                 | cash                     |      -8.12035e+06 |
| 420030 | COLLETON MEDICAL CENTER              | STH                 | cash                     |      -1.53706e+06 |
| 420070 | PRISMA HEALTH TUOMEY HOSPITAL        | STH                 | cash                     |  -13535           |
| 420073 | LEXINGTON MEDICAL CENTER             | STH                 | cash                     |  -60256           |
| 420079 | TRIDENT REGIONAL MEDICAL CENTER      | STH                 | cash                     | -165494           |
| 420082 | AIKEN REGIONAL MEDICAL CENTER        | STH                 | cash                     |  -94555           |
| 422005 | VIBRA HOSPITAL OF CHARLESTON  LLC    | LTCH                | cash                     |  -88151           |
| 423030 | GREENWOOD REGIONAL REHABILITATION HO | RH                  | cash                     | -204333           |
| 423036 | LEXINGTON REGIONAL REHABILITATION HO | RH                  | cash                     | -198861           |
| 424002 | LIGHTHOUSE CARE CENTER OF CONWAY     | PH                  | cash                     |  -26426           |
| 424006 | PALMETTO LOW COUNTRY BHD             | PH                  | cash                     |  -33666           |
| 424008 | THREE RIVER CTR FOR BEHAV HEALTH     | PH                  | cash                     | -138154           |
| 424010 | CAROLINA CENTER                      | PH                  | cash                     | -131091           |
| 424014 | REBOUND BEHAVIORAL HEALTH            | PH                  | cash                     |  -69884           |
| 430012 | AVERA SACRED HEART HOSPITAL          | STH                 | cash                     |  -84754           |
| 430014 | AVERA ST. LUKES                      | STH                 | cash                     | -528479           |
| 430015 | AVERA ST MARYS                       | STH                 | cash                     | -233596           |
| 431340 | AVERA QUEEN OF PEACE                 | CAH                 | cash                     | -290386           |
| 433027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     | -934194           |
| 440009 | CUMBERLAND MEDICAL CENTER            | STH                 | cash                     | -208399           |
| 440030 | MORRISTOWN-HAMBLEN HOSPITAL          | STH                 | cash                     | -578483           |
| 440031 | ROANE COUNTY MEDICAL CENTER          | STH                 | cash                     | -121986           |
| 440034 | METHODIST MEDICAL CENTER             | STH                 | cash                     |      -1.06083e+06 |
| 440049 | METHODIST H/C MEMPHIS HOSPT.         | STH                 | cash                     |      -9.05016e+08 |
| 440063 | JOHNSON CITY MEDICAL CENTER          | STH                 | cash                     |  -25854           |
| 440081 | LECONTE MEDICAL CENTER               | STH                 | cash                     | -451098           |
| 440091 | MEMORIAL HEALTH CARE SYSTEM INC.     | STH                 | cash                     |      -1.38641e+08 |
| 440110 | FORT LOUDOUN MEDICAL CENTER          | STH                 | cash                     | -195788           |
| 440120 | TENNOVA HEALTHCARE - TURKEY CREEK MC | STH                 | cash                     | -368826           |
| 440125 | FORT SANDERS REGIONAL MEDICAL CENTER | STH                 | cash                     |      -2.98899e+06 |
| 440159 | DELTA MEDICAL CENTER MEMPHIS         | STH                 | cash                     | -105346           |
| 440173 | PARKWEST MEDICAL CENTER              | STH                 | cash                     |      -3.534e+06   |
| 441323 | BIG SOUTH FORK MEDICAL CENTER        | CAH                 | cash                     |  -30963           |
| 443039 | PATRICIA NEAL REHABILITATION HOSPITA | RH                  | cash                     |      -3.89771e+06 |
| 444004 | LAKESIDE HOSPITAL                    | PH                  | cash                     | -226149           |
| 444005 | BEHAVORIAL HEALTHCARE CENTERS        | PH                  | cash                     |    -474           |
| 444007 | ROLLING HILLS HOSPITAL               | PH                  | cash                     | -379582           |
| 444019 | BEHAVIORAL HEALTHCARE CENTERS  LLC   | PH                  | cash                     |   -7770           |
| 444021 | BEHAVORIAL HEALTH CENTERS            | PH                  | cash                     |    -244           |
| 444027 | CREEKSIDE BEHAVIORAL HEALTH          | PH                  | cash                     | -118052           |
| 450011 | ST. JOSEPH REGIONAL HEALTH CENTER    | STH                 | cash                     |      -3.87753e+07 |
| 450040 | COVENANT MEDICAL CENTER              | STH                 | cash                     |      -1.30747e+08 |
| 450051 | METHODIST DALLAS MEDICAL CENTER      | STH                 | cash                     |      -4.13281e+08 |
| 450055 | ROLLING PLAINS MEMORIAL HOSPITAL     | STH                 | cash                     |  -36458           |
| 450092 | FORT DUNCAN MEDICAL CENTER           | STH                 | cash                     |      -1.35341e+06 |
| 450107 | LAS PALMAS MEDICAL CENTER            | STH                 | cash                     |    -450           |
| 450119 | SOUTH TEXAS HEALTH SYSTEM            | STH                 | cash                     |      -3.03521e+06 |
| 450128 | KNAPP MEDICAL  CENTER                | STH                 | cash                     | -498560           |
| 450200 | WADLEY REGIONAL MEDICAL CENTER       | STH                 | cash                     |   -6091           |
| 450203 | MEDICAL CITY WEATHERFORD             | STH                 | cash                     |    -541           |
| 450292 | TEXAS HEALTH KAUFMAN                 | STH                 | cash                     |     -56           |
| 450388 | METHODIST HOSPITAL                   | STH                 | cash                     |  -41467           |
| 450395 | CHI ST LUKES HEALTH MEM LIVINGSTON   | STH                 | cash                     |      -2.72623e+06 |
| 450447 | NAVARRO REGIONAL HOSPITAL            | STH                 | cash                     |   -6497           |
| 450484 | WOODLAND HEIGHTS MED CENTER          | STH                 | cash                     |  -21576           |
| 450537 | METHODIST RICHARDSON MEDICAL CENTER  | STH                 | cash                     |      -3.13088e+08 |
| 450634 | MEDICAL CITY DENTON                  | STH                 | cash                     | -669788           |
| 450639 | TEXAS HEALTH H-E-B                   | STH                 | cash                     |  -10307           |
| 450659 | HOUSTON HEALTHCARE MEDICAL CENTER    | STH                 | cash                     |   -1474           |
| 450670 | HCA HOUSTON HEALTHCARE TOMBALL       | STH                 | cash                     |  -19004           |
| 450672 | MEDICAL CITY FORT WORTH              | STH                 | cash                     |  -41731           |
| 450723 | METHODIST CHARLTON MEDICAL CENTER    | STH                 | cash                     |      -2.80483e+08 |
| 450775 | HCA HOUSTON HEALTHCARE KINGWOOD      | STH                 | cash                     | -122951           |
| 450808 | NORTHWEST HILLS SURGICAL HOSPITAL    | STH                 | cash                     |      -6.36556e+06 |
| 450840 | TEXAS HEALTH HOSPITAL ALLEN          | STH                 | cash                     |     -35           |
| 451319 | CHRISTUS MFH - JACKSONVILLE          | CAH                 | cash                     |  -46612           |
| 451320 | CHAMBERS COUNTY HOSPITAL             | CAH                 | cash                     |      -1.01766e+06 |
| 451378 | BIG BEND REGIONAL MED CTR            | CAH                 | cash                     | -184336           |
| 452023 | KINDRED HOSPITAL HOUSTON             | LTCH                | cash                     |   -2737           |
| 452028 | KINDRED HOSPITAL TARRANT COUNTY      | LTCH                | cash                     |  -46464           |
| 452038 | TEXAS NEURO REHAB CENTER             | LTCH                | cash                     | -226615           |
| 452046 | HOUSTON HEALTHCARE SPECIALTY HOSP.   | LTCH                | cash                     |      -2.36877e+07 |
| 452073 | KINDRED HOSPITAL SAN ANTONIO CENTRAL | LTCH                | cash                     |   -7767           |
| 452080 | KINDRED HOSPITAL SUGAR LAND          | LTCH                | cash                     |   -3642           |
| 452094 | VICTORIA WARM SPRINGS SPECIALTY HOSP | LTCH                | cash                     |   -3558           |
| 452096 | LAREDO SPECIALTY HOSPITAL            | LTCH                | cash                     |  -10693           |
| 452097 | VIBRA SPECIALTY HOSP DALLAS          | LTCH                | cash                     |      -2.82565e+06 |
| 452102 | COVENANT SPECIALTY HOSPITAL          | LTCH                | cash                     | -117256           |
| 452106 | POST ACUTE MEDICAL OF NEW BRAUNFELS  | LTCH                | cash                     |   -4532           |
| 453031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -1.54835e+06 |
| 453035 | SA WARM SPRINGS REHAB HOSP           | RH                  | cash                     | -152252           |
| 453048 | PAM SQUARED AT BEAUMONT              | RH                  | cash                     |    -365           |
| 453059 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -1.85434e+06 |
| 453092 | SOUTH TEXAS REHABILITATION HOSPITAL  | RH                  | cash                     |  -72806           |
| 453309 | HEALTHBRIDGE CHILDRENS HOSPITAL      | CH                  | cash                     | -153421           |
| 453316 | CHILDRENS MEDICAL CENTER OF PLANO    | CH                  | cash                     |  -14460           |
| 453317 | COOK CHILDRENS MEDICAL CENTER PROSPE | CH                  | cash                     |      -2.90042e+08 |
| 453318 | NEXUS CHILDRENS HOSPITAL DALLAS      | CH                  | cash                     |  -76181           |
| 454000 | BIG SPRING STATE HOSPITAL            | PH                  | cash                     |      -3.28698e+08 |
| 454006 | TERRELL STATE HOSPITAL               | PH                  | cash                     |      -5.62775e+08 |
| 454008 | NTSH - WITCHITA FALLS & VERNON       | PH                  | cash                     |      -1.10102e+09 |
| 454009 | RUSK STATE HOSPITAL                  | PH                  | cash                     |      -5.59742e+08 |
| 454011 | SAN ANTONIO STATE HOSPITAL           | PH                  | cash                     |      -5.71005e+08 |
| 454012 | MILLWOOD HOSPITAL                    | PH                  | cash                     |  -65355           |
| 454018 | RED RIVER HOSPITAL                   | PH                  | cash                     |  -43502           |
| 454026 | WEST OAKS HOSPITAL                   | PH                  | cash                     | -116427           |
| 454064 | RIVER CREST HOSPITAL                 | PH                  | cash                     | -175658           |
| 454084 | AUSTIN STATE HOSPITAL                | PH                  | cash                     |      -5.68054e+08 |
| 454088 | RIO GRANDE STATE CENTER              | PH                  | cash                     |      -1.69221e+08 |
| 454100 | EL PASO PSYCHIATRIC CENTER           | PH                  | cash                     |      -1.61443e+08 |
| 454103 | KINGWOOD PINES HOSPITAL              | PH                  | cash                     |  -57643           |
| 454104 | UBH DENTON HOSPITAL                  | PH                  | cash                     |   -9372           |
| 454107 | BEHAVIORAL HOSPITAL OF BELLAIRE      | PH                  | cash                     |  -73805           |
| 454108 | CYPRESS CREEK HOSPITAL               | PH                  | cash                     | -137779           |
| 454109 | UBH EL PASO HOSPITAL                 | PH                  | cash                     |  -28471           |
| 454114 | CEDAR CREST HOSPITAL                 | PH                  | cash                     |  -68333           |
| 454121 | AUSTIN OAKS HOSPITAL                 | PH                  | cash                     |  -18345           |
| 454122 | OCEANS BEHAVIORAL HOSPITAL OF ABILEN | PH                  | cash                     |  -16192           |
| 454126 | DALLAS BEHAVIORAL HEALTHCARE         | PH                  | cash                     | -595662           |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | cash                     |    -260           |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | cash                     |  -21545           |
| 454129 | GEORGETOWN BEHAVIORAL HEALTH         | PH                  | cash                     | -101873           |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | cash                     |   -6208           |
| 454133 | CROSS CREEK HOSPITAL                 | PH                  | cash                     |  -36799           |
| 454135 | HOUSTON BEHAVIORAL HEALTHCARE        | PH                  | cash                     | -185096           |
| 454139 | SUN BEHAVIORAL HOUSTON               | PH                  | cash                     | -784276           |
| 454141 | PALMS BEHAVIORAL HEALTH              | PH                  | cash                     |  -35797           |
| 454146 | RIO VISTA BEHAVIORAL HEALTH          | PH                  | cash                     |   -2457           |
| 454149 | PERIMETER BEHAVIORAL HOSPITAL OF DAL | PH                  | cash                     |  -12685           |
| 454151 | MEDICAL BEHAVIORAL HOSPITAL OF CLEAR | PH                  | cash                     |  -62924           |
| 454152 | CANYON CREEK HOSPITAL                | PH                  | cash                     |  -31677           |
| 454158 | VOYAGES OF CONROE BH                 | PH                  | cash                     |  -12830           |
| 460004 | MCKAY-DEE HOSPITAL                   | STH                 | cash                     |      -2.25075e+06 |
| 460014 | MOUNTAIN WEST MEDICAL CENTER         | STH                 | cash                     | -130771           |
| 463025 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -6.41302e+06 |
| 463027 | NORTHERN UTAH REHABILITATION HOSPITA | RH                  | cash                     |  -29662           |
| 464014 | ASPEN GROVE BEHAVIORAL HOSPITAL      | PH                  | cash                     | -162267           |
| 464015 | HIGHLAND RIDGE HOSPITAL              | PH                  | cash                     |  -86655           |
| 490009 | UNIVERSITY OF VIRGINIA MEDICAL CENTE | STH                 | cash                     |      -2.0583e+07  |
| 490013 | HALIFAX REGIONAL HOSPITAL            | STH                 | cash                     | -591000           |
| 490023 | FAUQUIER HOSPITAL                    | STH                 | cash                     | -256637           |
| 490063 | INOVA FAIRFAX HOSPITAL               | STH                 | cash                     |      -1.98788e+06 |
| 490067 | BON SECOURS SOUTHSIDE MEDICAL CENTER | STH                 | cash                     |      -2.75367e+06 |
| 490069 | MEMORIAL REGIONAL MEDICAL CENTER     | STH                 | cash                     |  -67477           |
| 490092 | SOUTHAMPTON MEMORIAL HOSPITAL        | STH                 | cash                     | -224677           |
| 490094 | RICHMOND COMMUNITY HOSPITAL          | STH                 | cash                     |      -1.30405e+06 |
| 490144 | UVA HEALTH HAYMARKET MEDICAL CENTER  | STH                 | cash                     |  -17624           |
| 491308 | RAPPAHANNOCK GENERAL HOSPITAL        | CAH                 | cash                     |  -15109           |
| 494022 | POPLAR SPRINGS HOSPITAL              | PH                  | cash                     | -212475           |
| 494025 | VIRGINIA BEACH PSYCHIATRIC CENTER    | PH                  | cash                     |  -31529           |
| 500015 | MULTICARE AUBURN MEDICAL CENTER      | STH                 | cash                     |      -1.82084e+08 |
| 500044 | DEACONESS MEDICAL CENTER             | STH                 | cash                     |      -4.36543e+08 |
| 500053 | TRIOS HEALTH                         | STH                 | cash                     |      -1.83023e+06 |
| 500079 | GOOD SAMARITAN HOSPITAL              | STH                 | cash                     |      -4.71214e+08 |
| 500108 | ST JOSEPH MEDICAL CENTER             | STH                 | cash                     |      -4.66845e+08 |
| 500119 | VALLEY HOSPITAL & MEDICAL CENTER     | STH                 | cash                     |      -1.51728e+08 |
| 500129 | TACOMA GENERAL ALLENMORE HOSPITAL    | STH                 | cash                     |      -1.04966e+09 |
| 500139 | CAPITAL MEDICAL CENTER               | STH                 | cash                     |      -1.39655e+08 |
| 500141 | ST FRANCIS HOSPITAL                  | STH                 | cash                     |   -2767           |
| 500154 | MULTICARE COVINGTON MEDICAL CENTER   | STH                 | cash                     |      -6.59268e+07 |
| 503301 | MARY BRIDGE CHILDRENS HOSP & HLT CT  | CH                  | cash                     |      -4.30474e+08 |
| 504002 | BHC FAIRFAX HOSPITAL                 | PH                  | cash                     |      -1.73053e+06 |
| 504009 | NAVOS                                | PH                  | cash                     |      -1.66553e+07 |
| 504014 | INLAND NORTHWEST BEHAVIORAL HEALTH   | PH                  | cash                     | -125637           |
| 510029 | THOMAS MEMORIAL HOSPITAL             | STH                 | cash                     |      -2.75164e+07 |
| 510062 | BECKLEY ARH                          | STH                 | cash                     |   -1583           |
| 510093 | MON HEALTH MARION NEIGHBORHOOD HOSPI | STH                 | cash                     |  -19031           |
| 511317 | PLATEAU MEDICAL CENTER               | CAH                 | cash                     |      -4.73035e+06 |
| 512003 | CORNERSTONE SPECIALTY HUNTINGTON     | LTCH                | cash                     |   -1739           |
| 514001 | HIGHLAND HOSPITAL                    | PH                  | cash                     | -100587           |
| 514008 | RIVER PARK HOSPITAL                  | PH                  | cash                     |  -87748           |
| 520107 | HOLY FAMILY MEMORIAL INC             | STH                 | cash                     |  -41681           |
| 520208 | ST. MARYS JANESVILLE HOSPITAL        | STH                 | cash                     |     -27           |
| 521300 | ASPIRUS EAGLE RIVER HOSPITAL         | CAH                 | cash                     |     -22           |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | cash                     | -107432           |
| 521353 | CUMBERLAND MEMORIAL HOSPITAL         | CAH                 | cash                     | -169079           |
| 523033 | ENCOMPASS HEALTH REHABILITATION OF F | RH                  | cash                     |      -5.12229e+06 |
| 523034 | PAM HEALTH REHAB HOSPITAL OF WAUSAU  | RH                  | cash                     |  -17498           |
| 524000 | AURORA PSYCHIATRIC HOSPITAL          | PH                  | cash                     |      -1.00427e+07 |
| 524041 | WILLOW CREEK BEHAVIORAL HEALTH       | PH                  | cash                     | -166679           |
| 524042 | MIRAMOUNT BEHAVIORAL HEALTH          | PH                  | cash                     |  -74294           |
| 524043 | GRANITE HILLS HOSPITAL               | PH                  | cash                     | -225694           |
| 530006 | MEM. HOSPITAL OF SHERIDAN CTY.       | STH                 | cash                     |  -88932           |
| 530012 | WYOMING MEDICAL CENTER               | STH                 | cash                     |  -23352           |
| 530032 | EVANSTON REGIONAL                    | STH                 | cash                     | -220520           |
| 530037 | NORTH PLATTE VALLEY MEDICAL CENTER   | STH                 | cash                     |      -3.15052e+06 |
| 531317 | NORTH PLATTE VALLEY MEDICAL CENTER   | CAH                 | cash                     |      -9.24628e+06 |
| 533027 | ELKHORN VALLEY REHABILITATION HOSPIT | RH                  | cash                     |  -71296           |
| 534004 | WYOMING BEHAVIORAL INSTITUTE         | PH                  | cash                     | -174315           |
| 670010 | MAYHILL HOSPITAL                     | STH                 | cash                     |  -20521           |
| 670023 | METHODIST MANSFIELD MEDICAL CENTER   | STH                 | cash                     |      -2.55541e+08 |
| 670043 | CEDAR PARK REGIONAL MEDICAL CENTER   | STH                 | cash                     |   -3076           |
| 670080 | SETON MEDICAL CENTER HARKER HEIGHTS  | STH                 | cash                     | -967019           |
| 670102 | AD HOSPITAL EAST LLC                 | STH                 | cash                     | -693737           |
| 670125 | TEXAS CENTER FOR INFECTIOUS DISEASE  | STH                 | cash                     |      -9.73801e+07 |
| 670132 | METHODIST SOUTHLAKE MEDICAL CENTER   | STH                 | cash                     |      -2.70032e+07 |
| 670300 | METHODIST MIDLOTHIAN MEDICAL CENTER  | STH                 | cash                     |      -6.68709e+07 |
| 670321 | ADHC                                 | STH                 | cash                     | -410294           |
| 673049 | NEW BRAUNFELS REGIONAL REHABILITATIO | RH                  | cash                     | -875185           |
| 673061 | BAY AREA REHAB HOSPITAL              | RH                  | cash                     |  -14631           |
| 673067 | PAM REHAB HOSPITAL CORPUS CHRISTI    | RH                  | cash                     |  -31811           |
| 673068 | PAM HEALTH REHAB HOSP OF SUGAR LAND  | RH                  | cash                     |  -93977           |
| 673073 | LONGVIEW REHABILITATION HOSPITAL     | RH                  | cash                     | -184248           |
| 673075 | COBALT REHAB HOSPITAL EL PASO        | RH                  | cash                     | -120595           |
| 673078 | SHANNON REHABILITATION HOSPITAL  AN  | RH                  | cash                     |      -3.93517e+06 |
| 673083 | EVEREST REHAB HOSPITAL EL PASO       | RH                  | cash                     | -179194           |
| 673096 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     | -668154           |
| 010022 | CHEROKEE MEDICAL CENTER              | STH                 | depreciation             | -458399           |
| 040018 | BAPTIST HEALTH MEDICAL CENTER - VB   | STH                 | depreciation             |   -8747           |
| 043033 | CONWAY REGIONAL REHABILITATION HOSPI | RH                  | depreciation             | -248652           |
| 050135 | SO CALIF HOSPITAL AT HOLLYWOOD       | STH                 | depreciation             |      -1.00681e+06 |
| 050292 | RIVERSIDE UNIVERSITY HEALTH SYSTEM   | STH                 | depreciation             |      -1.15581e+06 |
| 050376 | HARBOR-UCLA MEDICAL CENTER           | STH                 | depreciation             |      -2.0327e+06  |
| 050717 | RANCHO LOS AMIGOS NATL.REHAB.CTR.    | STH                 | depreciation             |      -2.93763e+07 |
| 050770 | LLUMC MURRIETA                       | STH                 | depreciation             |      -1.93982e+07 |
| 052046 | KINDRED HOSPITAL PARAMOUNT           | LTCH                | depreciation             |      -1.3975e+06  |
| 053042 | ENCOMPASS HEALTH REHABILITATION OF M | RH                  | depreciation             | -730109           |
| 064003 | COLORADO MENTAL HEALTH INST-FT LOGAN | PH                  | depreciation             | -617396           |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | depreciation             |  -95808           |
| 114028 | GA REGIONAL HOSPITAL AT SAVANNAH     | PH                  | depreciation             |      -1.92986e+06 |
| 114029 | EAST CENTRAL REGIONAL HOSPITAL       | PH                  | depreciation             | -723262           |
| 114035 | RIVERWOODS BEHAVIORAL HEALTH SYSTEM  | PH                  | depreciation             |  -52887           |
| 140054 | MACNEAL HOSPITAL                     | STH                 | depreciation             |      -3.05199e+06 |
| 140180 | PRESENCE SAINTS MARY & ELIZABETH MED | STH                 | depreciation             |      -1.75966e+06 |
| 150102 | STARKE MEMORIAL HOSPITAL             | STH                 | depreciation             |      -3.4084e+06  |
| 190090 | WINN PARISH MEDICAL CENTER           | STH                 | depreciation             | -154597           |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | depreciation             |      -1.06107e+06 |
| 190164 | BYRD REGIONAL HOSPITAL               | STH                 | depreciation             | -120761           |
| 191307 | DEQUINCY MEMORIAL HOSPITAL           | CAH                 | depreciation             |  -19511           |
| 191320 | BIENVILLE MEDICAL CENTER             | CAH                 | depreciation             |  -93080           |
| 192010 | INTENSIVE SPECIALTY HOSPITAL         | LTCH                | depreciation             |  -77151           |
| 194082 | COMPASS SENIOR CARE HOSPITAL  LLC    | PH                  | depreciation             | -112040           |
| 194083 | FREEDOM BEHAVIORAL HOSPITAL OF BASTR | PH                  | depreciation             |  -35675           |
| 212002 | WESTERN MARYLAND HOSPITAL CENTER     | LTCH                | depreciation             | -445821           |
| 231311 | DECKERVILLE COMMUNITY HOSPITAL       | CAH                 | depreciation             |     -75           |
| 360155 | SOUTHWEST GENERAL HEALTH CENTER      | STH                 | depreciation             |      -7.92538e+06 |
| 364015 | APPALACHIAN RPH - ATHENS CAMPUS      | PH                  | depreciation             | -187833           |
| 390430 | LEHIGH VALLEY HOSPITAL MACUNGIE      | STH                 | depreciation             | -102196           |
| 394058 | BERWICK HOSPITAL CENTER              | PH                  | depreciation             |   -3000           |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | depreciation             |      -1.61909e+06 |
| 452108 | KINDRED HOSPITAL DALLAS CENTRAL      | LTCH                | depreciation             | -459051           |
| 454119 | CARROLLTON SPRINGS                   | PH                  | depreciation             |      -1           |
| 460014 | MOUNTAIN WEST MEDICAL CENTER         | STH                 | depreciation             | -644279           |
| 500003 | PHD#1  DBA SKAGIT VALLEY HOSPITAL    | STH                 | depreciation             |      -2.38436e+06 |
| 670265 | LEGENT ORTHOPEDIC HOSPITAL CARROLLTO | STH                 | depreciation             | -558403           |
| 010006 | NORTH ALABAMA MEDICAL CENTER         | STH                 | interest_a7_allowable    | -355367           |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | interest_a7_allowable    |    -300           |
| 010018 | CALLAHAN EYE FOUNDATION HOSP         | STH                 | interest_a7_allowable    | -214728           |
| 010150 | REGIONAL MEDICAL CTR OF CENTRAL AL   | STH                 | interest_a7_allowable    |  -33043           |
| 013300 | THE CHILDRENS HOSPITAL OF ALABAMA    | CH                  | interest_a7_allowable    |      -8.27884e+06 |
| 020008 | BARTLETT REGIONAL HOSPITAL           | STH                 | interest_a7_allowable    | -318177           |
| 020018 | YK DELTA REGIONAL HOSPITAL           | STH                 | interest_a7_allowable    | -673845           |
| 021301 | PROVIDENCE VALDEZ MEDICAL CENTER     | CAH                 | interest_a7_allowable    |   -5578           |
| 021304 | PETERSBURG MEDICAL CENTER            | CAH                 | interest_a7_allowable    |      -1           |
| 021311 | KETCHIKAN MEDICAL CENTER             | CAH                 | interest_a7_allowable    |      -2.47287e+06 |
| 021313 | SOUTH PENINSULA HOSPITAL             | CAH                 | interest_a7_allowable    | -230258           |
| 030006 | TUCSON MEDICAL CENTER                | STH                 | interest_a7_allowable    | -390038           |
| 030012 | YAVAPAI REGIONAL MEDICAL CENTER      | STH                 | interest_a7_allowable    |      -1.69057e+06 |
| 030055 | KINGMAN REGIONAL MEDICAL CENTER      | STH                 | interest_a7_allowable    | -628307           |
| 030122 | BANNER GATEWAY MEDICAL CENTER        | STH                 | interest_a7_allowable    |      -4.83356e+06 |
| 030148 | NORTHWEST MEDICAL CENTER SAHUARITA   | STH                 | interest_a7_allowable    |      -2           |
| 031304 | PAGE HOSPITAL                        | CAH                 | interest_a7_allowable    |   -1049           |
| 032001 | SSH - PHOENIX                        | LTCH                | interest_a7_allowable    |   -2150           |
| 040007 | ST VINCENT INFIRMARY MEDICAL CENTER  | STH                 | interest_a7_allowable    | -871737           |
| 040011 | CHAMBERS MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |  -16900           |
| 040036 | BAPTIST HEALTH MEDICAL CENTER- NLR   | STH                 | interest_a7_allowable    | -390394           |
| 040051 | BHMC-DREW COUNTY                     | STH                 | interest_a7_allowable    |   -1636           |
| 040067 | MAGNOLIA REGIONAL HEALTH SYSTEM  INC | STH                 | interest_a7_allowable    | -160372           |
| 040076 | BAPTIST HEALTH MEDICAL CENTER - HSC  | STH                 | interest_a7_allowable    |      -4           |
| 041309 | LAWRENCE MEMORIAL HOSPITAL           | CAH                 | interest_a7_allowable    |  -45437           |
| 041310 | STONE COUNTY MEDICAL CENTER          | CAH                 | interest_a7_allowable    |  -10591           |
| 041324 | ST. VINCENT MORRILTON                | CAH                 | interest_a7_allowable    |   -3998           |
| 050002 | ST ROSE HOSPITAL                     | STH                 | interest_a7_allowable    |  -27024           |
| 050028 | MAD RIVER COMMUNITY HOSPITAL         | STH                 | interest_a7_allowable    |   -6607           |
| 050030 | OROVILLE HOSPITAL                    | STH                 | interest_a7_allowable    |      -1           |
| 050036 | BAKERSFIELD MEMORIAL HOSPITAL        | STH                 | interest_a7_allowable    |      -1.7455e+06  |
| 050056 | ANTELOPE VALLEY HOSPITAL             | STH                 | interest_a7_allowable    |      -3.9078e+06  |
| 050057 | KAWEAH DELTA MEDICAL CENTER          | STH                 | interest_a7_allowable    | -190959           |
| 050078 | PROVIDENCE LTTL CO MARY MC SAN PEDRO | STH                 | interest_a7_allowable    |      -1.01081e+06 |
| 050084 | ST. JOSEPHS MEDICAL CENTER           | STH                 | interest_a7_allowable    |      -2.19825e+06 |
| 050093 | ST. AGNES MEDICAL CENTER             | STH                 | interest_a7_allowable    |      -3.28149e+06 |
| 050149 | CALIFORNIA HOSPITAL MEDICAL CENTER   | STH                 | interest_a7_allowable    |  -19854           |
| 050174 | SANTA ROSA MEMORIAL HOSPITAL         | STH                 | interest_a7_allowable    |  -34493           |
| 050235 | PROVIDENCE ST JOSEPH MEDICAL CENTER  | STH                 | interest_a7_allowable    | -518594           |
| 050353 | PROVIDENCE LTTL CO MARY MC TORRANCE  | STH                 | interest_a7_allowable    |      -2.79521e+06 |
| 050417 | SUTTER COAST HOSPITAL                | STH                 | interest_a7_allowable    |   -5932           |
| 051304 | JOHN C. FREMONT HEALTHCARE DISTRICT  | CAH                 | interest_a7_allowable    |   -3777           |
| 051314 | KERN VALLEY HEALTHCARE DISTRICT      | CAH                 | interest_a7_allowable    |  -15902           |
| 051323 | COLORADO RIVER MEDICAL CENTER        | CAH                 | interest_a7_allowable    | -134938           |
| 053039 | CALIFORNIA REHABILITATION INSTITUTE  | RH                  | interest_a7_allowable    |   -2395           |
| 053302 | CHILDRENS HOSPITAL LOS ANGELES       | CH                  | interest_a7_allowable    |      -1.41584e+06 |
| 060001 | NORTH COLORADO MEDICAL CENTER        | STH                 | interest_a7_allowable    |      -2.36515e+06 |
| 060012 | ST. MARY - CORWIN HOSPITAL           | STH                 | interest_a7_allowable    | -575360           |
| 060015 | ST. ANTHONY HOSPITAL                 | STH                 | interest_a7_allowable    |      -6.96753e+06 |
| 060064 | ADVENTHEALTH PORTER HOSPITAL         | STH                 | interest_a7_allowable    | -271959           |
| 060076 | STERLING REGIONAL MEDCENTER          | STH                 | interest_a7_allowable    |  -42796           |
| 060104 | ST. ANTHONY NORTH HOSPITAL           | STH                 | interest_a7_allowable    |  -89209           |
| 060113 | ADVENTHEALTH LITTLETON HOSPITAL      | STH                 | interest_a7_allowable    |  -69825           |
| 060114 | ADVENTHEALTH PARKER HOSPITAL         | STH                 | interest_a7_allowable    |  -84355           |
| 060125 | ADVENT HEALTH CASTLE ROCK HOSP       | STH                 | interest_a7_allowable    |  -21692           |
| 060126 | BANNER FORT COLLINS MEDICAL CENTER   | STH                 | interest_a7_allowable    | -290043           |
| 061301 | RIO GRANDE HOSPITAL                  | CAH                 | interest_a7_allowable    | -616054           |
| 061316 | SPANISH PEAKS REGIONAL HEALTH        | CAH                 | interest_a7_allowable    |  -54926           |
| 061320 | GUNNISON VALLEY HOSPITAL             | CAH                 | interest_a7_allowable    | -619686           |
| 061344 | ST. THOMAS MORE HOSPITAL             | CAH                 | interest_a7_allowable    | -478572           |
| 100006 | ORLANDO HEALTH                       | STH                 | interest_a7_allowable    |      -1.4994e+06  |
| 100007 | ADVENTHEALTH ORLANDO                 | STH                 | interest_a7_allowable    |      -2.66438e+06 |
| 100018 | NAPLES COMMUNITY HOSPITAL            | STH                 | interest_a7_allowable    | -266482           |
| 100052 | WINTER HAVEN HOSPITAL                | STH                 | interest_a7_allowable    | -365265           |
| 100072 | ADVENTHEALTH FISH MEMORIAL           | STH                 | interest_a7_allowable    |  -39867           |
| 100084 | LEESBURG REGIONAL MEDICAL CENTER INC | STH                 | interest_a7_allowable    | -299728           |
| 100117 | BAPTIST MEDICAL CENTER-BEACHES       | STH                 | interest_a7_allowable    | -702398           |
| 100204 | HCA FLORIDA NORTH FLORIDA HOSP       | STH                 | interest_a7_allowable    | -915658           |
| 100253 | JUPITER MEDICAL CENTER               | STH                 | interest_a7_allowable    | -453915           |
| 100290 | THE VILLAGES REGIONAL HOSPITAL       | STH                 | interest_a7_allowable    | -120435           |
| 100299 | LAKEWOOD RANCH MEDICAL CENTER        | STH                 | interest_a7_allowable    | -187752           |
| 100321 | ASCENSION ST. VINCENTS CLAY COUNTY   | STH                 | interest_a7_allowable    | -140017           |
| 101304 | CALHOUN-LIBERTY HOSPITAL ASSN        | CAH                 | interest_a7_allowable    |   -5480           |
| 101309 | HENDRY REGIONAL MEDICAL CENTER       | CAH                 | interest_a7_allowable    | -250028           |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | interest_a7_allowable    |  -10375           |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | interest_a7_allowable    |  -16248           |
| 102024 | SSH - PENSACOLA INC                  | LTCH                | interest_a7_allowable    |  -12134           |
| 103301 | NICKLAUS CHILDRENS HOSPITAL          | CH                  | interest_a7_allowable    |      -2.66654e+07 |
| 104018 | LIFESTREAM BEHAVIORAL CENTER         | PH                  | interest_a7_allowable    |      -1.29158e+06 |
| 110034 | AU MEDICAL CENTER  INC               | STH                 | interest_a7_allowable    | -635416           |
| 110046 | PIEDMONT WALTON HOSPITAL             | STH                 | interest_a7_allowable    |      -1           |
| 110089 | COFFEE REGIONAL MEDICAL CENTER       | STH                 | interest_a7_allowable    | -813897           |
| 110109 | EMANUEL MEDICAL CENTER               | STH                 | interest_a7_allowable    |  -30515           |
| 110122 | SOUTH GEORGIA MEDICAL CENTER         | STH                 | interest_a7_allowable    | -229602           |
| 110122 | SOUTH GEORGIA MEDICAL CENTER         | STH                 | interest_a7_allowable    |      -3.33428e+06 |
| 110192 | PIEDMONT EASTSIDE MEDICAL CENTER     | STH                 | interest_a7_allowable    |      -4.42018e+06 |
| 110194 | DONALSONVILLE HOSPITAL               | STH                 | interest_a7_allowable    |  -13940           |
| 111313 | PUTNAM GENERAL HOSPITAL              | CAH                 | interest_a7_allowable    |      -1           |
| 112016 | REGENCY HOSPITAL OF MACON  LLC       | LTCH                | interest_a7_allowable    |   -2853           |
| 113300 | ARTHUR M. BLANK HOSPITAL  INC.       | CH                  | interest_a7_allowable    |      -2           |
| 113301 | SCOTTISH RITE CHILDRENS MEDICAL CTR  | CH                  | interest_a7_allowable    |      -2           |
| 114012 | RIDGEVIEW INSTITUTE SMYRNA           | PH                  | interest_a7_allowable    |  -27462           |
| 121301 | KAU HOSPITAL                         | CAH                 | interest_a7_allowable    |   -5402           |
| 121307 | HALE HOOLA HAMAKUA                   | CAH                 | interest_a7_allowable    |   -4060           |
| 131311 | ST. LUKES ELMORE MEDICAL CENTER      | CAH                 | interest_a7_allowable    | -112043           |
| 131316 | BEAR LAKE MEMORIAL HOSPITAL          | CAH                 | interest_a7_allowable    | -392564           |
| 140001 | GRAHAM HOSPITAL ASSOCIATION          | STH                 | interest_a7_allowable    | -218286           |
| 140015 | BLESSING HOSPITAL                    | STH                 | interest_a7_allowable    |   -9250           |
| 140101 | MORRIS HOSPITAL                      | STH                 | interest_a7_allowable    | -273554           |
| 140120 | PEKIN MEMORIAL HOSPITAL              | STH                 | interest_a7_allowable    |  -76589           |
| 140125 | GATEWAY REGIONAL                     | STH                 | interest_a7_allowable    |   -5422           |
| 140166 | ST MARYS HOSPITAL                    | STH                 | interest_a7_allowable    |   -1886           |
| 140172 | FRANCISCAN ST. JAMES HEALTH          | STH                 | interest_a7_allowable    | -189010           |
| 140174 | PRESENCE MERCY MEDICAL CENTER        | STH                 | interest_a7_allowable    | -571067           |
| 140187 | ST. ELIZABETH HOSPITAL               | STH                 | interest_a7_allowable    | -341501           |
| 140191 | INGALLS MEMORIAL HOSPITAL            | STH                 | interest_a7_allowable    | -579133           |
| 140211 | DELNOR-COMMUNITY HOSPITAL            | STH                 | interest_a7_allowable    | -116329           |
| 141301 | KIRBY HOSPITAL                       | CAH                 | interest_a7_allowable    |      -1.18638e+06 |
| 141348 | RED BUD REGIONAL HOSPITAL            | CAH                 | interest_a7_allowable    | -521906           |
| 143027 | MARIANJOY REHAB HOSPITAL & CLINIC    | RH                  | interest_a7_allowable    |   -8099           |
| 150001 | JOHNSON MEMORIAL HOSPITAL            | STH                 | interest_a7_allowable    | -165203           |
| 150011 | MARION GENERAL HOSPITAL              | STH                 | interest_a7_allowable    | -568289           |
| 150026 | GOSHEN HOSPITAL                      | STH                 | interest_a7_allowable    |      -2.75415e+06 |
| 150030 | HENRY COUNTY MEMORIAL HOSPITAL       | STH                 | interest_a7_allowable    | -261678           |
| 150051 | IU HEALTH BLOOMINGTON HOSPITAL       | STH                 | interest_a7_allowable    |      -1.89969e+07 |
| 150059 | RIVERVIEW HOSPITAL                   | STH                 | interest_a7_allowable    |  -18829           |
| 150072 | MEMORIAL HOSPITAL LOGANSPORT         | STH                 | interest_a7_allowable    |  -87781           |
| 150086 | ST ELIZABETH DEARBORN                | STH                 | interest_a7_allowable    |  -28508           |
| 150090 | FRANCISCAN HEALTH - DYER             | STH                 | interest_a7_allowable    |  -83025           |
| 150097 | MAJOR HOSPITAL                       | STH                 | interest_a7_allowable    |      -5.39836e+06 |
| 150104 | WITHAM MEMORIAL HOSPITAL             | STH                 | interest_a7_allowable    |  -69182           |
| 150112 | COLUMBUS REGIONAL HOSPITAL           | STH                 | interest_a7_allowable    |      -1.18126e+06 |
| 150126 | FRANCISCAN HEALTH CROWN POINT        | STH                 | interest_a7_allowable    | -876997           |
| 150172 | PHYSICIANS MEDICAL CENTER            | STH                 | interest_a7_allowable    |  -39984           |
| 151300 | COMMUNITY HOSPITAL OF BREMEN  INC.   | CAH                 | interest_a7_allowable    | -121464           |
| 154031 | OAKLAWN PSYCHIATRIC CENTER  INC.     | PH                  | interest_a7_allowable    | -527391           |
| 154070 | MAPLE HEIGHTS BEHAVIORAL HEALTH      | PH                  | interest_a7_allowable    | -178605           |
| 160030 | MARY GREELEY MEDICAL CENTER          | STH                 | interest_a7_allowable    |      -1.87627e+06 |
| 161326 | MADISON COUNTY MEMORIAL HOSPITAL     | CAH                 | interest_a7_allowable    |  -13849           |
| 161332 | MANNING REGIONAL HEALTHCARE CENTER   | CAH                 | interest_a7_allowable    | -265160           |
| 161333 | STORY COUNTY HOSPITAL                | CAH                 | interest_a7_allowable    | -346853           |
| 161341 | LUCAS COUNTY HEALTH CENTER           | CAH                 | interest_a7_allowable    |  -99226           |
| 161345 | OSCEOLA REGIONAL HEALTH CENTER       | CAH                 | interest_a7_allowable    |      -1           |
| 161347 | FLOYD COUNTY HOSPITAL                | CAH                 | interest_a7_allowable    |    -148           |
| 161350 | STEWART MEMORIAL HOSPITAL            | CAH                 | interest_a7_allowable    |   -8688           |
| 161361 | VAN DIEST MEDICAL CENTER             | CAH                 | interest_a7_allowable    |  -17217           |
| 161367 | PELLA REGIONAL HEALTH CENTER         | CAH                 | interest_a7_allowable    |  -31728           |
| 161372 | BOONE COUNTY HOSPITAL                | CAH                 | interest_a7_allowable    | -316608           |
| 170017 | SUSAN B. ALLEN MEMORIAL HOSPITAL     | STH                 | interest_a7_allowable    |  -38986           |
| 170023 | ST. CATHERINE - GARDEN CITY          | STH                 | interest_a7_allowable    | -292138           |
| 170146 | PROVIDENCE MEDICAL CENTER            | STH                 | interest_a7_allowable    |  -22633           |
| 170208 | ADVENTHEALTH SOUTH OVERLAND PARK     | STH                 | interest_a7_allowable    |      -1.48442e+06 |
| 171369 | HODGEMAN COUNTY HEALTH CENTER        | CAH                 | interest_a7_allowable    |   -2562           |
| 171371 | CLAY COUNTY MEDICAL CENTER           | CAH                 | interest_a7_allowable    |   -3267           |
| 172005 | SSH - KANSAS CITY                    | LTCH                | interest_a7_allowable    |   -2062           |
| 172007 | SSH - WICHITA  INC.                  | LTCH                | interest_a7_allowable    |   -2215           |
| 174022 | OSAWATOMIE STATE HOSPITAL            | PH                  | interest_a7_allowable    |   -1666           |
| 180027 | MURRAY CALLOWAY COUNTY HOSPITAL      | STH                 | interest_a7_allowable    | -100934           |
| 180078 | PAINTSVILLE ARH HOSPITAL             | STH                 | interest_a7_allowable    |    -638           |
| 180080 | BAPTIST HEALTH CORBIN                | STH                 | interest_a7_allowable    |      -5           |
| 180087 | TAYLOR REGIONAL HOSPITAL             | STH                 | interest_a7_allowable    |  -59709           |
| 180104 | BAPTIST HEALTH PADUCAH               | STH                 | interest_a7_allowable    |  -24519           |
| 181306 | DEACONESS UNION COUNTY HOSPITAL      | CAH                 | interest_a7_allowable    |    -640           |
| 181323 | OHIO COUNTY HOSPITAL                 | CAH                 | interest_a7_allowable    | -399279           |
| 181330 | RUSSELL COUNTY HOSPITAL              | CAH                 | interest_a7_allowable    |      -1           |
| 190008 | TERREBONNE GENERAL HEALTH SYSTEM     | STH                 | interest_a7_allowable    |      -1.16603e+06 |
| 190040 | SLIDELL MEMORIAL HOSPITAL            | STH                 | interest_a7_allowable    | -287951           |
| 190041 | CHRISTUS SHREVEPORT-BOSSIER HEALTH S | STH                 | interest_a7_allowable    |   -8616           |
| 190088 | SPRINGHILL MEDICAL CENTER            | STH                 | interest_a7_allowable    |   -6323           |
| 190111 | WILLIS-KNIGHTON HEALTH SYSTEMS       | STH                 | interest_a7_allowable    |      -2.72755e+07 |
| 190114 | HOMER MEMORIAL HOSPITAL              | STH                 | interest_a7_allowable    |  -24892           |
| 191302 | ST MARTIN HOSPITAL                   | CAH                 | interest_a7_allowable    |  -66239           |
| 191326 | REEVES MEMORIAL MEDICAL CENTER       | CAH                 | interest_a7_allowable    |     -40           |
| 192007 | BRIDGEPOINT CONTINUING CARE HOSPITAL | LTCH                | interest_a7_allowable    |   -4975           |
| 192022 | LIFECARE SPECIALTY HOSPITAL OF N. LA | LTCH                | interest_a7_allowable    |   -1158           |
| 194080 | BEACON BEH HOSP NORTHSHORE           | PH                  | interest_a7_allowable    |   -4349           |
| 194094 | PHYSICIANS BEHAVIORAL HOSPITAL OF SH | PH                  | interest_a7_allowable    |  -23166           |
| 194105 | APOLLO BEHAVIORAL HEALTH HOSPITAL    | PH                  | interest_a7_allowable    |      -9           |
| 200052 | NORTHERN MAINE MEDICAL CENTER        | STH                 | interest_a7_allowable    |      -1           |
| 201302 | LINCOLN HOSPITAL                     | CAH                 | interest_a7_allowable    |  -56196           |
| 201306 | RUMFORD HOSPITAL                     | CAH                 | interest_a7_allowable    |   -3580           |
| 201311 | DOWN EAST COMMUNITY HOSPITAL         | CAH                 | interest_a7_allowable    | -350466           |
| 201314 | REDINGTON-FAIRVIEW GENERAL HOSPITAL  | CAH                 | interest_a7_allowable    |  -12215           |
| 210009 | THE JOHNS HOPKINS HOSPITAL           | STH                 | interest_a7_allowable    |      -3.11193e+06 |
| 210012 | SINAI HOSPITAL OF BALTIMORE  INC.    | STH                 | interest_a7_allowable    | -491175           |
| 210017 | GARRETT COUNTY MEMORIAL HOSPITAL     | STH                 | interest_a7_allowable    | -352256           |
| 210022 | SUBURBAN HOSPITAL                    | STH                 | interest_a7_allowable    | -368003           |
| 210024 | MEDSTAR UNION MEMORIAL HOSPITAL      | STH                 | interest_a7_allowable    |      -4.67131e+06 |
| 210048 | HOWARD COUNTY                        | STH                 | interest_a7_allowable    | -305715           |
| 210060 | FORT WASHINGTON MEDICAL CENTER       | STH                 | interest_a7_allowable    |  -83966           |
| 220035 | NORTH SHORE MEDICAL CENTER           | STH                 | interest_a7_allowable    |      -4.00402e+06 |
| 220046 | BERKSHIRE MEDICAL CENTER             | STH                 | interest_a7_allowable    |  -23177           |
| 220049 | MARLBOROUGH HOSPITAL                 | STH                 | interest_a7_allowable    | -394566           |
| 220074 | SOUTHCOAST HOSPITALS GROUP  INC      | STH                 | interest_a7_allowable    |      -1           |
| 220080 | STEWARD HOLY FAMILY HOSPITAL         | STH                 | interest_a7_allowable    |  -14028           |
| 221304 | NORTH ADAMS REGIONAL HOSPITAL        | CAH                 | interest_a7_allowable    |     -33           |
| 222027 | NEW ENGLAND SINAI                    | LTCH                | interest_a7_allowable    |   -6020           |
| 230015 | THREE RIVERS HEALTH                  | STH                 | interest_a7_allowable    |  -53737           |
| 230017 | BRONSON METHODIST HOSPITAL           | STH                 | interest_a7_allowable    |      -1.78484e+06 |
| 230019 | ASCENSION PROVIDENCE HOSPITAL        | STH                 | interest_a7_allowable    |      -2.11631e+06 |
| 230036 | MYMICHIGAN MEDICAL CENTER ALPENA     | STH                 | interest_a7_allowable    | -850438           |
| 230041 | BAY REGIONAL MEDICAL CENTER          | STH                 | interest_a7_allowable    |      -1.37014e+06 |
| 230054 | MARQUETTE GENERAL HOSPITAL           | STH                 | interest_a7_allowable    |  -10864           |
| 230069 | TRINITY HEALTH LIVINGSTON            | STH                 | interest_a7_allowable    |      -3.05526e+06 |
| 230099 | MONROE REGIONAL HOSPITAL             | STH                 | interest_a7_allowable    |   -2761           |
| 230121 | MEMORIAL HEALTHCARE                  | STH                 | interest_a7_allowable    |  -19159           |
| 230141 | MCLAREN FLINT                        | STH                 | interest_a7_allowable    | -790227           |
| 231314 | MCKENZIE HEALTH SYSTEM               | CAH                 | interest_a7_allowable    |    -952           |
| 231340 | MCLAREN THUMB REGION                 | CAH                 | interest_a7_allowable    | -116822           |
| 232023 | SSH - MACOMB COUNTY  INC.            | LTCH                | interest_a7_allowable    |   -6309           |
| 240014 | NORTHFIELD CITY HOSPITAL             | STH                 | interest_a7_allowable    | -134109           |
| 240018 | MAYO CLINIC HEALTH SYSTEM - RED WING | STH                 | interest_a7_allowable    |  -71071           |
| 240056 | RIDGEVIEW MEDICAL CENTER             | STH                 | interest_a7_allowable    |      -1           |
| 240075 | ST. JOSEPHS MEDICAL CENTER           | STH                 | interest_a7_allowable    | -298771           |
| 241317 | COOK COUNTY HOSPITAL DISTRICT        | CAH                 | interest_a7_allowable    | -279667           |
| 241318 | ELY-BLOOMENSON COMMUNITY HOSPITAL    | CAH                 | interest_a7_allowable    |   -8962           |
| 241320 | RIVERVIEW HEALTHCARE ASSOCIATION     | CAH                 | interest_a7_allowable    | -367945           |
| 241325 | CCM HEALTH                           | CAH                 | interest_a7_allowable    | -130916           |
| 241330 | MELROSE AREA HOSPITAL CENTRACARE     | CAH                 | interest_a7_allowable    |   -3444           |
| 241359 | AVERA MARSHALL REGIONAL MEDICAL CTR  | CAH                 | interest_a7_allowable    |   -9239           |
| 241363 | STEVENS COMMUNITY MEDICAL CENTER     | CAH                 | interest_a7_allowable    |   -1142           |
| 241366 | MEEKER COUNTY MEMORIAL HOSPITAL      | CAH                 | interest_a7_allowable    | -386549           |
| 241370 | ST. GABRIELS HOSPITAL                | CAH                 | interest_a7_allowable    |   -3839           |
| 241373 | PERHAM HEALTH                        | CAH                 | interest_a7_allowable    |  -74264           |
| 241374 | PIPESTONE COUNTY MEDICAL CENTER      | CAH                 | interest_a7_allowable    | -836928           |
| 250006 | BAPTIST MEM HOSPITAL UNION COUNTY    | STH                 | interest_a7_allowable    |  -43081           |
| 250009 | MAGNOLIA HOSPITAL                    | STH                 | interest_a7_allowable    | -238243           |
| 250036 | GEORGE COUNTY HOSPITAL               | STH                 | interest_a7_allowable    |  -79232           |
| 250084 | NATCHEZ REGIONAL MEDICAL CENTER      | STH                 | interest_a7_allowable    |      -2           |
| 250123 | SINGING RIVER GULFPORT               | STH                 | interest_a7_allowable    |      -4           |
| 251333 | PEARL RIVER COUNTY HOSPITAL          | CAH                 | interest_a7_allowable    | -762155           |
| 251336 | BAPTIST MEDICAL CENTER - ATTALA      | CAH                 | interest_a7_allowable    |  -83828           |
| 252003 | SSH - BELHAVEN                       | LTCH                | interest_a7_allowable    | -182808           |
| 254008 | SOUTH MISSISSIPPI STATE HOSPITAL     | PH                  | interest_a7_allowable    |  -35575           |
| 260024 | TEXAS COUNTY MEMORIAL HOSPITAL       | STH                 | interest_a7_allowable    | -542914           |
| 260048 | UNIVERSITY HEALTH TRUMAN MED CENTER  | STH                 | interest_a7_allowable    |  -72909           |
| 260062 | SAINT LUKES NORTH HOSPITAL           | STH                 | interest_a7_allowable    |  -82838           |
| 260078 | OZARKS MEDICAL CENTER                | STH                 | interest_a7_allowable    |      -4.30803e+06 |
| 260085 | ST JOSEPH MEDICAL CENTER             | STH                 | interest_a7_allowable    |      -1.25923e+06 |
| 260176 | ST. LUKES DES PERES HOSPITAL         | STH                 | interest_a7_allowable    | -234166           |
| 260179 | ST. LUKES HOSPITAL                   | STH                 | interest_a7_allowable    | -199521           |
| 260195 | CITIZENS MEMORIAL HOSPITAL DISTRICT  | STH                 | interest_a7_allowable    |      -4.08264e+06 |
| 261305 | PUTNAM COUNTY MEMORIAL HOSPITAL      | CAH                 | interest_a7_allowable    |  -10049           |
| 261308 | WASHINGTON COUNTY MEMORIAL HOSPITAL  | CAH                 | interest_a7_allowable    |   -3768           |
| 261328 | NORTHWEST MEDICAL CENTER             | CAH                 | interest_a7_allowable    |      -1           |
| 261333 | PIKE COUNTY MEMORIAL HOSPITAL        | CAH                 | interest_a7_allowable    |  -36425           |
| 261336 | IRON COUNTY HOSPITAL                 | CAH                 | interest_a7_allowable    | -180351           |
| 262017 | SSH - SPRINGFIELD INC.               | LTCH                | interest_a7_allowable    |  -31786           |
| 270051 | LOGAN HEALTH MEDICAL CENTER          | STH                 | interest_a7_allowable    |      -6.97818e+06 |
| 271313 | PIONEER MEDICAL CENTER               | CAH                 | interest_a7_allowable    |  -15681           |
| 271336 | LOGAN HEALTH WHITEFISH               | CAH                 | interest_a7_allowable    | -229454           |
| 271343 | PROVIDENCE ST JOSEPH MEDICAL CTR     | CAH                 | interest_a7_allowable    |   -6239           |
| 280130 | CHI HEALTH LAKESIDE                  | STH                 | interest_a7_allowable    | -605063           |
| 281312 | GENOA COMMUNITY HOSPITAL             | CAH                 | interest_a7_allowable    |   -3286           |
| 281324 | NEMAHA COUNTY HOSPITAL               | CAH                 | interest_a7_allowable    |    -232           |
| 281345 | PROVIDENCE MEDICAL CENTER            | CAH                 | interest_a7_allowable    | -200402           |
| 281350 | JOHNSON COUNTY HOSPITAL              | CAH                 | interest_a7_allowable    | -111775           |
| 281354 | CRETE AREA MEDICAL CENTER            | CAH                 | interest_a7_allowable    |  -83195           |
| 281358 | GORDON MEMORIAL HOSPITAL DISTRICT    | CAH                 | interest_a7_allowable    |  -17054           |
| 281359 | MEMORIAL COMMUNITY HOSPITAL          | CAH                 | interest_a7_allowable    | -220016           |
| 290007 | UNIVERSITY MEDICAL CENTER            | STH                 | interest_a7_allowable    |      -1.01013e+07 |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 | interest_a7_allowable    |      -2.302e+07   |
| 300012 | ELLIOT HOSPITAL                      | STH                 | interest_a7_allowable    | -378496           |
| 300029 | PORTSMOUTH REGIONAL HOSPITAL         | STH                 | interest_a7_allowable    |  -14582           |
| 301302 | LITTLETON REGIONAL HEALTHCARE        | CAH                 | interest_a7_allowable    | -639147           |
| 310015 | MORRISTOWN MEDICAL CENTER            | STH                 | interest_a7_allowable    |      -1.76481e+07 |
| 310027 | TRINITAS HOSPITAL                    | STH                 | interest_a7_allowable    | -945032           |
| 310029 | VIRTUA OUR LADY OF LOURDES HOSPITAL  | STH                 | interest_a7_allowable    |      -1.38014e+06 |
| 310032 | INSPIRA MEDICAL CENTER VINELAND      | STH                 | interest_a7_allowable    | -470346           |
| 310047 | SHORE MEMORIAL HOSPITAL              | STH                 | interest_a7_allowable    | -425977           |
| 310064 | ATLANTICARE REGIONAL MEDICAL CENTER  | STH                 | interest_a7_allowable    |      -1.16685e+07 |
| 310069 | INSPIRA MEDICAL CENTER MULLICA HILL  | STH                 | interest_a7_allowable    | -365528           |
| 310070 | ST. PETERS UNIVERSITY HOSPITAL       | STH                 | interest_a7_allowable    |      -1.26028e+07 |
| 310086 | KENNEDY UNIVERSITY HOSPITAL          | STH                 | interest_a7_allowable    |      -1.32045e+06 |
| 310108 | JFK UNIVERSITY MEDICAL CENTER        | STH                 | interest_a7_allowable    | -572453           |
| 312019 | SSH - NORTHEAST NEW JERSEY  INC.     | LTCH                | interest_a7_allowable    |   -2311           |
| 313025 | KESSLER INSTITUTE FOR REHABILIATATIO | RH                  | interest_a7_allowable    | -561461           |
| 313032 | MARLTON REHAB HOSPITAL               | RH                  | interest_a7_allowable    |  -62936           |
| 313036 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | interest_a7_allowable    | -763941           |
| 320005 | SAN JUAN REGIONAL MEDICAL CENTER     | STH                 | interest_a7_allowable    | -109339           |
| 320084 | ROOSEVELT GENERAL HOSPITAL           | STH                 | interest_a7_allowable    | -492415           |
| 320090 | SANTA FE MEDICAL CENTER              | STH                 | interest_a7_allowable    |      -4.85563e+06 |
| 330008 | WYOMING COUNTY COMMUNITY HOSPITAL    | STH                 | interest_a7_allowable    |  -27237           |
| 330013 | ALBANY MEDICAL CENTER HOSPITAL       | STH                 | interest_a7_allowable    |      -7.55213e+06 |
| 330027 | NASSAU UNIVERSITY MEDICAL CENTER     | STH                 | interest_a7_allowable    |      -1.87474e+06 |
| 330045 | HUNTINGTON HOSPITAL                  | STH                 | interest_a7_allowable    | -343728           |
| 330055 | NEWYORK-PRESBYTERIAN/QUEENS          | STH                 | interest_a7_allowable    |      -3.79988e+06 |
| 330074 | FREDRICK FERRIS THOMPSON HOSPITAL    | STH                 | interest_a7_allowable    |      -1.05764e+06 |
| 330106 | NORTH SHORE UNIVERSITY HOSPITAL      | STH                 | interest_a7_allowable    |      -1.8842e+06  |
| 330119 | LENOX HILL HOSPITAL                  | STH                 | interest_a7_allowable    | -738364           |
| 330162 | NORTHERN WESTCHESTER HOSPITAL        | STH                 | interest_a7_allowable    | -377241           |
| 330164 | HIGHLAND HOSPITAL                    | STH                 | interest_a7_allowable    | -799753           |
| 330180 | SAMARITAN HOSPITAL                   | STH                 | interest_a7_allowable    |    -600           |
| 330181 | GLEN COVE HOSPITAL                   | STH                 | interest_a7_allowable    | -180902           |
| 330185 | MATHER HOSPITAL                      | STH                 | interest_a7_allowable    | -345155           |
| 330191 | GLENS FALLS HOSPITAL                 | STH                 | interest_a7_allowable    |      -1           |
| 330208 | ST. JOHNS RIVERSIDE HOSPITAL         | STH                 | interest_a7_allowable    | -378900           |
| 330222 | SARATOGA HOSPITAL                    | STH                 | interest_a7_allowable    |      -1.4776e+06  |
| 330233 | BROOKDALE HOSPITAL MEDICAL CENTER    | STH                 | interest_a7_allowable    |   -7000           |
| 330246 | ST CHARLES HOSPITAL                  | STH                 | interest_a7_allowable    |  -32405           |
| 330354 | ROSWELL PARK CANCER INSTITUTE        | STH                 | interest_a7_allowable    |      -1.96718e+06 |
| 331305 | OCONNOR HOSPITAL                     | CAH                 | interest_a7_allowable    |  -94013           |
| 331323 | WYOMING COUNTY COMMUNITY HOSPITAL    | CAH                 | interest_a7_allowable    | -120843           |
| 332006 | CALVARY HOSPITAL  INC.               | LTCH                | interest_a7_allowable    | -758848           |
| 340001 | ATRIUM HEALTH CABARRUS               | STH                 | interest_a7_allowable    |      -4.0682e+06  |
| 340008 | SCOTLAND MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |      -1.89579e+06 |
| 340015 | ROWAN REGIONAL HOSPITAL              | STH                 | interest_a7_allowable    |   -9694           |
| 340021 | ATRIUM HEALTH CLEVELAND              | STH                 | interest_a7_allowable    |      -2.05001e+06 |
| 340040 | PITT COUNTY MEMORIAL HOSPITAL INC    | STH                 | interest_a7_allowable    | -768849           |
| 340047 | NORTH CAROLINA BAPTIST HOSPITAL      | STH                 | interest_a7_allowable    | -311531           |
| 340053 | PRESBYTERIAN HOSPITAL                | STH                 | interest_a7_allowable    |     -64           |
| 340084 | ATRIUM HEALTH ANSON                  | STH                 | interest_a7_allowable    |    -281           |
| 340085 | THOMASVILLE MEDICAL CENTER           | STH                 | interest_a7_allowable    |  -25971           |
| 340098 | ATRIUM HEALTH PINEVILLE              | STH                 | interest_a7_allowable    |      -3.01413e+06 |
| 340107 | EAST CAROLINA HEALTH - HERITAGE INC  | STH                 | interest_a7_allowable    |      -2.1213e+06  |
| 340119 | ATRIUM HEALTH STANLY                 | STH                 | interest_a7_allowable    | -646415           |
| 340145 | ATRIUM HEALTH LINCOLN                | STH                 | interest_a7_allowable    | -782282           |
| 340171 | PRESBYTERIAN HOSPITAL MATTHEWS       | STH                 | interest_a7_allowable    |  -10506           |
| 340190 | NOVANT HEALTH MINT HILL MEDICAL CTR  | STH                 | interest_a7_allowable    |   -8290           |
| 340195 | NOVANT HEALTH BALLANTYNE MEDICAL CTR | STH                 | interest_a7_allowable    |  -13998           |
| 341304 | EAST CAROLINA HEALTH-BERTIE          | CAH                 | interest_a7_allowable    |   -1545           |
| 341311 | CHATHAM HOSPITAL  INC                | CAH                 | interest_a7_allowable    |  -42190           |
| 341324 | THE OUTER BANKS HOSPITAL INC         | CAH                 | interest_a7_allowable    |   -1118           |
| 350019 | ALTRU HEALTH SYSTEM-ALTRU HOSPITAL   | STH                 | interest_a7_allowable    |   -4181           |
| 351308 | NELSON COUNTY HEALTH SYSTEM-HOSPITAL | CAH                 | interest_a7_allowable    |    -459           |
| 351310 | SAKAKAWEA MEDICAL CENTER             | CAH                 | interest_a7_allowable    |      -1           |
| 351319 | PEMBINA COUNTY MEMORIAL HOSPITAL     | CAH                 | interest_a7_allowable    |   -5994           |
| 351323 | CAVALIER COUNTY MEMORIAL HOSPITAL    | CAH                 | interest_a7_allowable    |  -50813           |
| 351332 | HEART OF AMERICA MEDICAL CENTER      | CAH                 | interest_a7_allowable    | -334868           |
| 360013 | WILSON MEMORIAL HOSPITAL             | STH                 | interest_a7_allowable    |  -15094           |
| 360029 | WOOD COUNTY HOSPITAL                 | STH                 | interest_a7_allowable    |      -1.37397e+06 |
| 360066 | ST. RITAS MEDICAL CENTER LLC         | STH                 | interest_a7_allowable    | -374820           |
| 360079 | KETTERING HEALTH MAIN CAMPUS         | STH                 | interest_a7_allowable    |  -78198           |
| 360085 | THE OHIO STATE UNIVERSITY HOSPITAL   | STH                 | interest_a7_allowable    |      -2.58183e+07 |
| 360092 | MEMORIAL HOSPITAL OF UNION COUNTY    | STH                 | interest_a7_allowable    | -515989           |
| 360096 | EAST LIVERPOOL CITY HOSPITAL         | STH                 | interest_a7_allowable    | -102667           |
| 360109 | COSHOCTON REGIONAL MEDICAL CENTER    | STH                 | interest_a7_allowable    |   -3179           |
| 360133 | KETTERING HEALTH DAYTON              | STH                 | interest_a7_allowable    |      -1           |
| 360144 | SOUTH POINTE HOSPITAL                | STH                 | interest_a7_allowable    | -788387           |
| 360189 | MADISON HEALTH                       | STH                 | interest_a7_allowable    |      -1.44769e+06 |
| 360197 | MARY RUTAN HOSPITAL                  | STH                 | interest_a7_allowable    | -194183           |
| 360203 | SOUTHEASTERN OHIO REG MED CTR        | STH                 | interest_a7_allowable    |  -88545           |
| 360259 | BAY PARK COMMUNITY HOSPITAL          | STH                 | interest_a7_allowable    |  -12085           |
| 360355 | OHIO VALLEY MEDICAL CENTER           | STH                 | interest_a7_allowable    |  -10635           |
| 361309 | HENRY COUNTY HOSPITAL (CAH)          | CAH                 | interest_a7_allowable    | -139110           |
| 361313 | MORROW COUNTY HOSPITAL               | CAH                 | interest_a7_allowable    |    -314           |
| 361323 | AULTMAN ORRVILLE HOSPITAL            | CAH                 | interest_a7_allowable    |   -7403           |
| 362024 | SSH - YOUNGSTOWN                     | LTCH                | interest_a7_allowable    |   -1370           |
| 362027 | SSH - AKRON  LLC                     | LTCH                | interest_a7_allowable    |   -3119           |
| 363303 | CHILDRENS HOSPITAL MEDICAL CENTER    | CH                  | interest_a7_allowable    |      -5           |
| 363306 | DAYTON CHILDRENS HOSPITAL            | CH                  | interest_a7_allowable    |      -9.09894e+06 |
| 364040 | MENTAL HEALTH SRVS FOR CLARK COUNTY  | PH                  | interest_a7_allowable    |  -48341           |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | interest_a7_allowable    |   -1105           |
| 370023 | DUNCAN REGIONAL HOSPITAL             | STH                 | interest_a7_allowable    | -433504           |
| 370054 | GRADY MEMORIAL HOSPITAL              | STH                 | interest_a7_allowable    |    -633           |
| 370056 | COMANCHE COUNTY MEMORIAL HOSPITAL    | STH                 | interest_a7_allowable    | -505624           |
| 371311 | JEFFERSON COUNTY HOSPITAL            | CAH                 | interest_a7_allowable    |   -1096           |
| 371328 | ARBUCKLE MEMORIAL HOSPITAL           | CAH                 | interest_a7_allowable    |  -17748           |
| 371336 | NEWMAN MEMORIAL HOSPITAL             | CAH                 | interest_a7_allowable    |  -64795           |
| 374021 | PARKSIDE HOSPITAL  INC.              | PH                  | interest_a7_allowable    |  -13380           |
| 380022 | SAMARITAN ALBANY GENERAL HOSPITAL    | STH                 | interest_a7_allowable    | -104347           |
| 380027 | MERCY MEDICAL CENTER                 | STH                 | interest_a7_allowable    |      -1.48823e+06 |
| 380038 | PROVIDENCE WILLAMETTE FALLS MED CTR  | STH                 | interest_a7_allowable    | -200833           |
| 380061 | PROVIDENCE PORTLAND MEDICAL CENTER   | STH                 | interest_a7_allowable    |  -77310           |
| 380082 | PROVIDENCE MILWAUKIE HOSPITAL        | STH                 | interest_a7_allowable    |  -12389           |
| 380090 | BAY AREA HOSPITAL                    | STH                 | interest_a7_allowable    |      -2.16226e+06 |
| 390012 | LANSDALE HOSPITAL                    | STH                 | interest_a7_allowable    | -330526           |
| 390013 | EVANGELICAL COMMUNITY HOSPITAL       | STH                 | interest_a7_allowable    |   -9233           |
| 390027 | TEMPLE UNIVERSITY HOSPITAL           | STH                 | interest_a7_allowable    |      -1.29085e+07 |
| 390044 | READING HOSPITAL AND MEDICAL CENTER  | STH                 | interest_a7_allowable    |      -3.29261e+07 |
| 390110 | MEMORIAL MEDICAL CENTER              | STH                 | interest_a7_allowable    |      -5.02173e+07 |
| 390146 | WARREN GENERAL HOSPITAL              | STH                 | interest_a7_allowable    |  -88687           |
| 390231 | ABINGTON MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |      -3.74735e+06 |
| 390323 | ADVANCED SURGICAL HOSPITAL           | STH                 | interest_a7_allowable    |  -34752           |
| 400109 | HOSPITAL AUXILIO MUTUO SAN PABLO     | STH                 | interest_a7_allowable    |  -56621           |
| 410012 | THE MIRIAM HOSPITAL                  | STH                 | interest_a7_allowable    |      -4.52717e+06 |
| 420004 | MEDICAL UNIVERSITY OF SOUTH CAROLINA | STH                 | interest_a7_allowable    |  -83487           |
| 420018 | PRISMA HEALTH RICHLAND HOSPITAL      | STH                 | interest_a7_allowable    |      -1           |
| 420020 | GEORGETOWN MEMORIAL HOSPITAL         | STH                 | interest_a7_allowable    | -532052           |
| 420049 | CONWAY HOSPITAL                      | STH                 | interest_a7_allowable    | -196063           |
| 420073 | LEXINGTON MEDICAL CENTER             | STH                 | interest_a7_allowable    |      -1.14748e+06 |
| 420082 | AIKEN REGIONAL MEDICAL CENTER        | STH                 | interest_a7_allowable    |      -1.40261e+06 |
| 420098 | WACCAMAW COMMUNITY HOSPITAL          | STH                 | interest_a7_allowable    |      -1.2073e+06  |
| 420104 | ROPER ST. FRANCIS MT PLEASANT HOSPIT | STH                 | interest_a7_allowable    |      -1           |
| 421304 | EDGEFIELD COUNTY HEALTHCARE          | CAH                 | interest_a7_allowable    |    -675           |
| 424015 | MIDLANDS BEHAVIORAL HEALTH HOSPITAL  | PH                  | interest_a7_allowable    |     -33           |
| 431339 | COTEAU DES PRAIRIES                  | CAH                 | interest_a7_allowable    | -106387           |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 | interest_a7_allowable    |   -1336           |
| 440015 | UNIVERSITY OF TENNESSEE MEDICAL CENT | STH                 | interest_a7_allowable    | -769268           |
| 440018 | SYCAMORE SHOALS HOSPITAL             | STH                 | interest_a7_allowable    |   -6317           |
| 440050 | GREENEVILLE COMMUNITY HOSPITAL       | STH                 | interest_a7_allowable    |  -55142           |
| 440059 | COOKEVILLE REGIONAL MEDICAL CENTER   | STH                 | interest_a7_allowable    | -706562           |
| 440091 | MEMORIAL HEALTH CARE SYSTEM INC.     | STH                 | interest_a7_allowable    |      -3.07235e+06 |
| 441304 | JOHNSON COUNTY COMMUNITY HOSPITAL    | CAH                 | interest_a7_allowable    |    -532           |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | interest_a7_allowable    |   -3057           |
| 441313 | HANCOCK COUNTY HOSPITAL              | CAH                 | interest_a7_allowable    |   -3847           |
| 442014 | SSH -MEMPHIS  INC                    | LTCH                | interest_a7_allowable    |   -1946           |
| 442015 | SSH -NORTH KNOXVILLE                 | LTCH                | interest_a7_allowable    |   -3217           |
| 442016 | SSH - TRI-CITIES  INC.               | LTCH                | interest_a7_allowable    |   -1542           |
| 450072 | BRAZOSPORT REGIONAL HEALTH SYSTEM    | STH                 | interest_a7_allowable    |   -8386           |
| 450080 | TITUS REGIONAL MEDICAL CENTER        | STH                 | interest_a7_allowable    | -212143           |
| 450108 | CONNALLY MEMORIAL MEDICAL CENTER     | STH                 | interest_a7_allowable    | -100443           |
| 450143 | ASCENSION SETON SMITHVILLE           | STH                 | interest_a7_allowable    | -146300           |
| 450148 | TEXAS HEALTH CLEBURNE                | STH                 | interest_a7_allowable    |   -4022           |
| 450211 | CHI ST LUKES HEALTH MEMORIAL LUFKIN  | STH                 | interest_a7_allowable    |   -6713           |
| 450351 | TEXAS HEALTH HARRIS METHODIST STEPHE | STH                 | interest_a7_allowable    |   -1345           |
| 450352 | HUNT REGIONAL MEDICAL CENTER         | STH                 | interest_a7_allowable    | -153734           |
| 450395 | CHI ST LUKES HEALTH MEM LIVINGSTON   | STH                 | interest_a7_allowable    |   -4887           |
| 450411 | EASTLAND MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |   -3938           |
| 450610 | MEMORIAL HERMANN MEMORIAL CITY MEDIC | STH                 | interest_a7_allowable    |  -23732           |
| 450698 | LAMB HEALTHCARE CENTER               | STH                 | interest_a7_allowable    |   -8769           |
| 450779 | TEXAS HEALTH SOUTHWEST               | STH                 | interest_a7_allowable    |  -12959           |
| 450804 | TEXAS ORTHOPEDIC HOSPITA             | STH                 | interest_a7_allowable    |      -2.36012e+06 |
| 450847 | MEMORIAL HERMANN KATY                | STH                 | interest_a7_allowable    |  -39088           |
| 450867 | ASCENSION SETON NORTHWEST            | STH                 | interest_a7_allowable    |  -33630           |
| 450872 | USMD HOSPITAL OF ARLINGTON           | STH                 | interest_a7_allowable    |  -38166           |
| 451328 | RICELAND MEDICAL CENTER              | CAH                 | interest_a7_allowable    |  -31005           |
| 451339 | THROCKMORTON COUNTY HOSPITAL         | CAH                 | interest_a7_allowable    |   -2602           |
| 451341 | HASKELL MEMORIAL HOSPITAL            | CAH                 | interest_a7_allowable    |    -642           |
| 451350 | PLAINS MEMORIAL HOSPITAL             | CAH                 | interest_a7_allowable    | -110222           |
| 451356 | MEMORIAL MEDICAL CENTER              | CAH                 | interest_a7_allowable    |   -2335           |
| 451371 | ASCENSION SETON EDGAR B DAVIS        | CAH                 | interest_a7_allowable    |  -15109           |
| 451396 | MID COAST MEDICAL CENTER-CENTRAL     | CAH                 | interest_a7_allowable    |    -310           |
| 451399 | BAYLOR COUNTY HOSPITAL DISTRICT      | CAH                 | interest_a7_allowable    |  -19025           |
| 452087 | SSH - LONGVIEW  INC.                 | LTCH                | interest_a7_allowable    |    -590           |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | interest_a7_allowable    |    -546           |
| 453306 | COVENANT CHILDRENS HOSPITAL          | CH                  | interest_a7_allowable    |  -15674           |
| 453316 | CHILDRENS MEDICAL CENTER OF PLANO    | CH                  | interest_a7_allowable    |      -5.32789e+06 |
| 460001 | UTAH VALLEY HOSPITAL                 | STH                 | interest_a7_allowable    |  -57629           |
| 460004 | MCKAY-DEE HOSPITAL                   | STH                 | interest_a7_allowable    |  -57526           |
| 460006 | LDS HOSPITAL                         | STH                 | interest_a7_allowable    |  -19035           |
| 460010 | INTERMOUNTAIN MEDICAL CENTER         | STH                 | interest_a7_allowable    | -470665           |
| 460023 | AMERICAN FORK HOSPITAL               | STH                 | interest_a7_allowable    |  -74597           |
| 460044 | ALTA VIEW HOSPITAL                   | STH                 | interest_a7_allowable    |      -3.22739e+06 |
| 470001 | CENTRAL VERMONT HOSPITAL             | STH                 | interest_a7_allowable    | -124404           |
| 474001 | BRATTLEBORO RETREAT                  | PH                  | interest_a7_allowable    | -306112           |
| 490017 | MARYVIEW HOSPITAL LLC                | STH                 | interest_a7_allowable    | -604269           |
| 490050 | VIRGINIA HOSPITAL CENTER ARLINGTON   | STH                 | interest_a7_allowable    |      -1.02582e+07 |
| 490053 | JOHNSTON MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |      -2.92199e+06 |
| 490060 | CLINCH VALLEY MEDICAL CENTER         | STH                 | interest_a7_allowable    | -139851           |
| 490114 | LONESOME PINE HOSPITAL               | STH                 | interest_a7_allowable    | -337434           |
| 490115 | TWIN COUNTY REGIONAL HOSPITAL        | STH                 | interest_a7_allowable    |  -17550           |
| 490144 | UVA HEALTH HAYMARKET MEDICAL CENTER  | STH                 | interest_a7_allowable    | -128113           |
| 490145 | STONESPRINGS HOSPITAL CENTER         | STH                 | interest_a7_allowable    |     -11           |
| 491309 | LEE COUNTY COMMUNITY HOSPITAL        | CAH                 | interest_a7_allowable    |   -1542           |
| 493301 | CHILDRENS HOSPITAL OF THE KINGS DA   | CH                  | interest_a7_allowable    |      -1.46735e+06 |
| 500037 | TOPPENISH COMMUNITY HOSPITAL         | STH                 | interest_a7_allowable    |  -23854           |
| 501329 | UNITED GENERAL MEDICAL CENTER        | CAH                 | interest_a7_allowable    |      -1           |
| 501333 | KITTITAS VALLEY COMMUNITY HOSPITAL   | CAH                 | interest_a7_allowable    |  -35299           |
| 501340 | PEACE ISLAND MEDICAL CENTER          | CAH                 | interest_a7_allowable    | -751884           |
| 504015 | SOUTH SOUND BEHAVIORAL HOSPITAL      | PH                  | interest_a7_allowable    |  -25129           |
| 510007 | ST. MARYS MEDICAL CENTER  INC.       | STH                 | interest_a7_allowable    |  -81959           |
| 510012 | PLEASANT VALLEY HOSPITAL             | STH                 | interest_a7_allowable    | -160135           |
| 511314 | POCAHONTAS MEMORIAL HOSPITAL         | CAH                 | interest_a7_allowable    |  -52459           |
| 511316 | GRANT MEMORIAL HOSPITAL              | CAH                 | interest_a7_allowable    | -259838           |
| 511319 | JEFFERSON MEMORIAL HOSPITAL          | CAH                 | interest_a7_allowable    |  -51968           |
| 511321 | ST. JOSEPHS HOSPITAL OF BUCKHANNON   | CAH                 | interest_a7_allowable    |      -1           |
| 520037 | MARSHFIELD MEDICAL CENTER            | STH                 | interest_a7_allowable    | -649150           |
| 520044 | ST. NICHOLAS HOSPITAL                | STH                 | interest_a7_allowable    |   -1301           |
| 520063 | ST. JOSEPHS COMM. HOSPT.             | STH                 | interest_a7_allowable    | -685710           |
| 520075 | ST. VINCENT HOSPITAL                 | STH                 | interest_a7_allowable    |      -1.35156e+06 |
| 520098 | UNIVERSITY OF WI HOSPITALS & CLINICS | STH                 | interest_a7_allowable    |      -5.1741e+06  |
| 520103 | COMMUNITY MEMORIAL HOSPITAL          | STH                 | interest_a7_allowable    |  -19974           |
| 521311 | ASPIRUS STANLEY HOSPITAL             | CAH                 | interest_a7_allowable    |   -6606           |
| 521336 | TAMARACK HEALTH HAYWARD MED CTR      | CAH                 | interest_a7_allowable    | -130060           |
| 521337 | ST CROIX REGIONAL MEDICAL CENTER     | CAH                 | interest_a7_allowable    |  -15417           |
| 521348 | VERNON MEMORIAL HOSPITAL             | CAH                 | interest_a7_allowable    |  -28406           |
| 521351 | REEDSBURG AREA MEDICAL CENTER        | CAH                 | interest_a7_allowable    |      -1.3176e+06  |
| 522006 | SSH - MILWAUKEE                      | LTCH                | interest_a7_allowable    |   -2799           |
| 522008 | SSH - MADISON                        | LTCH                | interest_a7_allowable    | -258772           |
| 530015 | ST. JOHNS HOSPITAL                   | STH                 | interest_a7_allowable    |  -26909           |
| 531303 | WESTON COUNTY HEALTH SERVICES        | CAH                 | interest_a7_allowable    |      -1           |
| 670043 | CEDAR PARK REGIONAL MEDICAL CENTER   | STH                 | interest_a7_allowable    | -334481           |
| 670071 | TEXAS HEALTH HEART & VASCULAR HOSP   | STH                 | interest_a7_allowable    | -206096           |
| 670779 | CROSBYTON CLINIC HOSPITAL            | STH                 | interest_a7_allowable    |   -4016           |
| 673054 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | interest_a7_allowable    |      -1.3425e+06  |
| 032002 | SSH - TUCSON                         | LTCH                | interest_a7_booked       |      -1.97298e+06 |
| 100124 | SANTA ROSA MEDICAL CENTER            | STH                 | interest_a7_booked       |  -12574           |
| 100307 | ASCENSION ST. VINCENTS SOUTHSIDE HO  | STH                 | interest_a7_booked       |  -24505           |
| 101309 | HENDRY REGIONAL MEDICAL CENTER       | CAH                 | interest_a7_booked       |   -6604           |
| 102022 | SSH - GAINESVILLE INC                | LTCH                | interest_a7_booked       | -177411           |
| 140310 | RUSH SPECIALTY HOSPITAL              | STH                 | interest_a7_booked       |      -1.87436e+06 |
| 153030 | REHABILITATION HOSPITAL OF FT WAYNE  | RH                  | interest_a7_booked       | -489300           |
| 154070 | MAPLE HEIGHTS BEHAVIORAL HEALTH      | PH                  | interest_a7_booked       | -178605           |
| 194090 | OCEANS BEHAVIORAL HOSPITAL OF LAKE C | PH                  | interest_a7_booked       |    -556           |
| 194091 | OCEANS BEHAVIORAL HOSPITAL OF HAMMON | PH                  | interest_a7_booked       |   -4327           |
| 194098 | OCEANS BEHAVIORAL HOSPITAL OF GREATE | PH                  | interest_a7_booked       |   -2831           |
| 194116 | LOUISIANA BEHAVIORAL HEALTH          | PH                  | interest_a7_booked       | -151943           |
| 260005 | SSM HEALTH ST. JOSEPH HOSPITAL - SC  | STH                 | interest_a7_booked       | -637076           |
| 260022 | NORTHEAST REGIONAL MEDICAL CENTER    | STH                 | interest_a7_booked       |  -19926           |
| 260091 | SSM HEALTH ST. MARYS HOSPITAL - STL  | STH                 | interest_a7_booked       | -696406           |
| 260104 | SSM HEALTH DEPAUL HOSPITAL           | STH                 | interest_a7_booked       |   -6753           |
| 260105 | SSM SAINT LOUIS UNIVERSITY HOSPITAL  | STH                 | interest_a7_booked       |  -71998           |
| 320063 | CARLSBAD MEDICAL CENTER              | STH                 | interest_a7_booked       |  -47009           |
| 330197 | CANTON-POTSDAM HOSPITAL              | STH                 | interest_a7_booked       |  -33860           |
| 371311 | JEFFERSON COUNTY HOSPITAL            | CAH                 | interest_a7_booked       |   -1096           |
| 371326 | ALLIANCEHEALTH MADILL                | CAH                 | interest_a7_booked       |   -1942           |
| 374027 | BEHAVIORAL HEALTH CENTER AT PORTER   | PH                  | interest_a7_booked       |   -3935           |
| 390137 | WILKES-BARRE GENERAL HOSPITAL        | STH                 | interest_a7_booked       |      -2.14657e+07 |
| 424015 | MIDLANDS BEHAVIORAL HEALTH HOSPITAL  | PH                  | interest_a7_booked       |     -33           |
| 442011 | SSH -NASHVILLE                       | LTCH                | interest_a7_booked       | -230886           |
| 442018 | SSH WEST TENNESSEE                   | LTCH                | interest_a7_booked       | -618689           |
| 450447 | NAVARRO REGIONAL HOSPITAL            | STH                 | interest_a7_booked       |  -18884           |
| 450484 | WOODLAND HEIGHTS MED CENTER          | STH                 | interest_a7_booked       |  -60087           |
| 454110 | OCEANS BEHAV HOSP OF PERMIAN BASIN   | PH                  | interest_a7_booked       |   -4936           |
| 454122 | OCEANS BEHAVIORAL HOSPITAL OF ABILEN | PH                  | interest_a7_booked       |  -10273           |
| 454123 | OCEANS BEHAVIORAL HOSPITAL OF LUFKIN | PH                  | interest_a7_booked       |    -653           |
| 454136 | OCEANS BEHAVIORAL HOSPITAL OF KATY   | PH                  | interest_a7_booked       |   -4513           |
| 512004 | SSH MORGANTOWN                       | LTCH                | interest_a7_booked       |  -63853           |
| 040076 | BAPTIST HEALTH MEDICAL CENTER - HSC  | STH                 | interest_ws_a            |      -4           |
| 050055 | CPMC - MISSION BERNAL CAMPUS         | STH                 | interest_ws_a            |  -19926           |
| 050063 | HOLLYWOOD PRESBYTERIAN MEDICAL CNTR  | STH                 | interest_ws_a            | -446880           |
| 050149 | CALIFORNIA HOSPITAL MEDICAL CENTER   | STH                 | interest_ws_a            |  -19030           |
| 050234 | SHARP CORONADO HOSPITAL              | STH                 | interest_ws_a            | -851798           |
| 050305 | ALTA BATES MEDICAL CENTER            | STH                 | interest_ws_a            | -184294           |
| 050523 | SUTTER DELTA MEDICAL CENTER          | STH                 | interest_ws_a            | -281284           |
| 050528 | MEMORIAL HOSPITAL - LOS BANOS        | STH                 | interest_ws_a            |  -24245           |
| 054096 | SUTTER CENTER FOR PSYCHIATRY         | PH                  | interest_ws_a            |  -41381           |
| 070007 | LAWRENCE & MEMORIAL HOSPITAL         | STH                 | interest_ws_a            | -237664           |
| 100151 | MAYO CLINIC FLORIDA                  | STH                 | interest_ws_a            |  -49843           |
| 150057 | FRANCISCAN HEALTH MOORESVILLE        | STH                 | interest_ws_a            | -105334           |
| 150090 | FRANCISCAN HEALTH - DYER             | STH                 | interest_ws_a            |  -83025           |
| 150109 | FRANCISCAN HEALTH LAFAYETTE          | STH                 | interest_ws_a            |      -1.59612e+06 |
| 150126 | FRANCISCAN HEALTH CROWN POINT        | STH                 | interest_ws_a            | -876997           |
| 163027 | UNIVERSITY OF IOWA HEALTH NETWORK RE | RH                  | interest_ws_a            | -127678           |
| 182002 | CONTINUING CARE HOSPITAL             | LTCH                | interest_ws_a            |   -2086           |
| 191302 | ST MARTIN HOSPITAL                   | CAH                 | interest_ws_a            |  -65920           |
| 194084 | BEACON BEHAVIORAL HOSPITAL N.O. INC  | PH                  | interest_ws_a            |   -9968           |
| 200033 | EASTERN MAINE MEDICAL CENTER         | STH                 | interest_ws_a            |   -3772           |
| 230099 | MONROE REGIONAL HOSPITAL             | STH                 | interest_ws_a            |   -2761           |
| 240779 | MAHNOMEN HEALTH CENTER               | STH                 | interest_ws_a            |    -508           |
| 261308 | WASHINGTON COUNTY MEMORIAL HOSPITAL  | CAH                 | interest_ws_a            |   -3768           |
| 331305 | OCONNOR HOSPITAL                     | CAH                 | interest_ws_a            |    -359           |
| 360259 | BAY PARK COMMUNITY HOSPITAL          | STH                 | interest_ws_a            |  -12085           |
| 373034 | ST. JOHN REHABILITATION HOSPITAL  AN | RH                  | interest_ws_a            |  -26005           |
| 390323 | ADVANCED SURGICAL HOSPITAL           | STH                 | interest_ws_a            |  -34752           |
| 423033 | TIDELANDS HEALTH REHABILITATION HOSP | RH                  | interest_ws_a            | -115042           |
| 450097 | HCA HOUSTON HEALTHCARE SOUTHEAST     | STH                 | interest_ws_a            |      -2.52177e+07 |
| 450107 | LAS PALMAS MEDICAL CENTER            | STH                 | interest_ws_a            |      -2.99099e+08 |
| 450634 | MEDICAL CITY DENTON                  | STH                 | interest_ws_a            | -826325           |
| 450647 | MEDICAL CITY DALLAS                  | STH                 | interest_ws_a            |      -4.28881e+08 |
| 450651 | MEDICAL CITY PLANO                   | STH                 | interest_ws_a            |      -1.70765e+08 |
| 450672 | MEDICAL CITY FORT WORTH              | STH                 | interest_ws_a            |      -3.52852e+07 |
| 450675 | MEDICAL CITY ARLINGTON               | STH                 | interest_ws_a            |      -3.81054e+07 |
| 450775 | HCA HOUSTON HEALTHCARE KINGWOOD      | STH                 | interest_ws_a            |      -2.94736e+06 |
| 670120 | HOSPITALS OF PROV TRANSMOUNTAIN CAMP | STH                 | interest_ws_a            |   -7527           |
| 050708 | FRESNO SURGICAL HOSPITAL             | STH                 | medicaid_net_revenue     | -160649           |
| 100055 | ADVENTHEALTH - NORTH PINELLAS        | STH                 | medicaid_net_revenue     |      -2.53603e+06 |
| 100072 | ADVENTHEALTH FISH MEMORIAL           | STH                 | medicaid_net_revenue     | -860141           |
| 100151 | MAYO CLINIC FLORIDA                  | STH                 | medicaid_net_revenue     |      -5.42827e+06 |
| 100167 | HCA FLORIDA MERCY HOSPITAL           | STH                 | medicaid_net_revenue     |      -5.14462e+06 |
| 100224 | HCA FLORIDA WOODMONT HOSPITAL        | STH                 | medicaid_net_revenue     |      -4.92962e+06 |
| 100296 | DOCTORS HOSPITAL                     | STH                 | medicaid_net_revenue     | -725228           |
| 150075 | BLUFFTON REGIONAL MEDICAL CENTER     | STH                 | medicaid_net_revenue     |      -4           |
| 260176 | ST. LUKES DES PERES HOSPITAL         | STH                 | medicaid_net_revenue     |      -5.02528e+06 |
| 330019 | NY COMMUNITY HOSPITAL OF BROOKLYN (D | STH                 | medicaid_net_revenue     |      -4.75226e+06 |
| 330246 | ST CHARLES HOSPITAL                  | STH                 | medicaid_net_revenue     |      -5.25728e+06 |
| 360266 | MOUNT CARMEL NEW ALBANY HOSPITAL     | STH                 | medicaid_net_revenue     |      -1.54925e+06 |
| 360367 | LAKE HEALTH BEACHWOOD MEDICAL CENTER | STH                 | medicaid_net_revenue     | -522149           |
| 370206 | OKLAHOMA SPINE HOSPITAL              | STH                 | medicaid_net_revenue     |  -43540           |
| 520205 | MOSH                                 | STH                 | medicaid_net_revenue     | -317770           |
| 010036 | ANDALUSIA REGIONAL HOSPITAL          | STH                 | mortgage_payable         |      -3.26672e+07 |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | mortgage_payable         | -291093           |
| 164007 | CLIVE BEHAVORIAL HEALTH LLC          | PH                  | mortgage_payable         |      -1.56308e+06 |
| 180019 | MEADOWVIEW REGIONAL MEDICAL CENTER   | STH                 | mortgage_payable         |      -2.76477e+08 |
| 180024 | SPRING VIEW HOSPITAL                 | STH                 | mortgage_payable         |      -3.59708e+07 |
| 180029 | HAZARD ARH                           | STH                 | mortgage_payable         | -362127           |
| 180101 | GEORGETOWN COMMUNITY HOSPITAL        | STH                 | mortgage_payable         |      -3.17011e+08 |
| 180116 | JACKSON PURCHASE MEDICAL CENTER      | STH                 | mortgage_payable         |      -2.09046e+08 |
| 180132 | LAKE CUMBERLAND REGIONAL HOSP        | STH                 | mortgage_payable         |      -8.30497e+08 |
| 190046 | TOURO INFIRMARY                      | STH                 | mortgage_payable         |      -4.44719e+07 |
| 200034 | ST. MARYS REGIONAL MEDICAL CENTER    | STH                 | mortgage_payable         | -990000           |
| 231321 | BELL MEMORIAL HOSPITAL               | CAH                 | mortgage_payable         |      -2.51888e+07 |
| 231332 | BRONSON LAKEVIEW HOSPITAL            | CAH                 | mortgage_payable         |   -7903           |
| 250061 | YALOBUSHA GENERAL HOSPITAL           | STH                 | mortgage_payable         | -213520           |
| 270023 | COMMUNITY MEDICAL CENTER             | STH                 | mortgage_payable         |      -1.59641e+08 |
| 290008 | NORTHEASTERN NEVADA REGIONAL HOSPITA | STH                 | mortgage_payable         |      -5.33779e+08 |
| 300011 | ST. JOSEPH HOSPITAL                  | STH                 | mortgage_payable         | -682411           |
| 320018 | MEMORIAL MEDICAL CENTER              | STH                 | mortgage_payable         |      -6.91581e+08 |
| 320033 | LOS ALAMOS MEDICAL CENTER            | STH                 | mortgage_payable         |      -2.17144e+08 |
| 340013 | RUTHERFORD HOSPITAL  INC.            | STH                 | mortgage_payable         |      -1.30711e+07 |
| 340016 | HARRIS REGIONAL HOSPITAL             | STH                 | mortgage_payable         |      -2.12627e+07 |
| 340126 | WILSON MEDICAL CENTER                | STH                 | mortgage_payable         |      -3.16223e+07 |
| 340132 | MARIA PARHAM MEDICAL CENTER          | STH                 | mortgage_payable         |      -1.56423e+07 |
| 340184 | HAYWOOD REGIONAL MEDICAL CENTER      | STH                 | mortgage_payable         |      -1.83046e+07 |
| 380071 | WILLAMETTE VALLEY MEDICAL CENTER     | STH                 | mortgage_payable         |      -3.00512e+07 |
| 390062 | NASON HOSPITAL                       | STH                 | mortgage_payable         |      -2.0942e+07  |
| 391302 | MEYERSDALE COMMUNITY HOSPITAL        | CAH                 | mortgage_payable         |      -4.07874e+06 |
| 391317 | MINERS HOSPITAL                      | CAH                 | mortgage_payable         |      -1.73053e+07 |
| 420010 | CAROLINA PINES REGIONAL MEDICAL CENT | STH                 | mortgage_payable         |      -2.83038e+07 |
| 440003 | SUMNER REGIONAL MEDICAL CENTER       | STH                 | mortgage_payable         |      -2.50376e+07 |
| 440020 | SO TENN REG MED CTR OF PULASKI       | STH                 | mortgage_payable         |      -3.56454e+07 |
| 440058 | SOUTHERN TENNESSEE MEDICAL CENTER    | STH                 | mortgage_payable         |      -1.88504e+08 |
| 440068 | ATHENS REGIONAL MEDICAL CENTER       | STH                 | mortgage_payable         |      -2.1226e+08  |
| 440175 | SOUTHERN TN LAWRENCEBURG HOSPITAL    | STH                 | mortgage_payable         |      -7.86603e+07 |
| 440187 | LIVINGSTON REGIONAL HOSPITAL         | STH                 | mortgage_payable         |      -3.64823e+07 |
| 450400 | PARKVIEW REGIONAL HOSPITAL           | STH                 | mortgage_payable         |      -1.11981e+07 |
| 450747 | PALESTINE REGIONAL MEDICAL CENTER    | STH                 | mortgage_payable         |      -1.81477e+08 |
| 460011 | CASTLEVIEW HOSPITAL                  | STH                 | mortgage_payable         |      -4.3787e+08  |
| 460030 | ASHLEY REGIONAL MEDICAL CENTER       | STH                 | mortgage_payable         |      -2.70295e+08 |
| 490023 | FAUQUIER HOSPITAL                    | STH                 | mortgage_payable         |      -3.39901e+07 |
| 490060 | CLINCH VALLEY MEDICAL CENTER         | STH                 | mortgage_payable         |      -5.65915e+07 |
| 490075 | DANVILLE REGIONAL MEDICAL CENTER     | STH                 | mortgage_payable         |      -1.65838e+08 |
| 490111 | WYTHE COUNTY COMMUNITY HOSPITAL      | STH                 | mortgage_payable         |      -3.32049e+07 |
| 510070 | RALEIGH GENERAL HOSPITAL             | STH                 | mortgage_payable         |      -1.40075e+08 |
| 520116 | WATERTOWN REGIONAL MEDICAL CENTER    | STH                 | mortgage_payable         |      -3.98145e+07 |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | mortgage_payable         |  -37837           |
| 521326 | THEDACARE MEDICAL CENTER-NEW LONDON  | CAH                 | mortgage_payable         |  -67650           |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | mortgage_payable         |  -53450           |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | mortgage_payable         |   -3902           |
| 530008 | SAGE WEST HEALTH CARE                | STH                 | mortgage_payable         |      -2.36292e+08 |
| 093025 | NATIONAL REHABILITATION HOSPITAL     | RH                  | net_patient_revenue      |      -8.62608e+06 |
| 104018 | LIFESTREAM BEHAVIORAL CENTER         | PH                  | net_patient_revenue      |      -1.66559e+07 |
| 240047 | ST. LUKES HOSPITAL OF DULUTH         | STH                 | net_patient_revenue      |      -1.13387e+09 |
| 241308 | ASPIRUS LAKE VIEW HOSPITAL           | CAH                 | net_patient_revenue      |      -2.20045e+07 |
| 380091 | KAISER SUNNYSIDE MEDICAL CENTER      | STH                 | net_patient_revenue      |      -1           |
| 380103 | KAISER WESTSIDE MEDICAL CENTER       | STH                 | net_patient_revenue      |      -1           |
| 390032 | ALLE-KISKI MEDICAL CENTER            | STH                 | net_patient_revenue      |      -1.89137e+07 |
| 520066 | MERCY HEALTH SYSTEM CORPORATION      | STH                 | net_patient_revenue      |      -1.99296e+08 |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | notes_loans_short_term   |      -5.46646e+06 |
| 040118 | NEA BAPTIST MEMORIAL HOSPITAL        | STH                 | notes_loans_short_term   |      -2.18737e+07 |
| 050222 | SHARP CHULA VISTA MEDICAL CENTER     | STH                 | notes_loans_short_term   | -720978           |
| 050231 | POMONA VALLEY HOSPITAL MED CTR       | STH                 | notes_loans_short_term   |      -2.05217e+06 |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | notes_loans_short_term   |      -1.59514e+06 |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | notes_loans_short_term   |   -4211           |
| 100057 | ADVENTHEALTH WATERMAN                | STH                 | notes_loans_short_term   |      -8.16336e+06 |
| 102026 | ADVENTHEALTH CONNERTON               | LTCH                | notes_loans_short_term   |      -2.08637e+06 |
| 112000 | ROOSEVELT WARM SPRINGS LTAC HOSPITAL | LTCH                | notes_loans_short_term   |    -581           |
| 131313 | TETON VALLEY HOSPITAL                | CAH                 | notes_loans_short_term   |   -2665           |
| 141322 | LINCOLN MEMORIAL HOSPITAL            | CAH                 | notes_loans_short_term   |      -4.93702e+06 |
| 151319 | DEACONESS GIBSON                     | CAH                 | notes_loans_short_term   |      -1.48507e+06 |
| 171314 | FW HUSTON MEMORIAL HOSPITAL          | CAH                 | notes_loans_short_term   |    -595           |
| 171388 | BOB WILSON MEMORIAL HOSPITAL         | CAH                 | notes_loans_short_term   |   -7478           |
| 180139 | KENTUCKY RIVER MEDICAL CENTER        | STH                 | notes_loans_short_term   |  -11127           |
| 210027 | UPMC-WESTERN MARYLAND CORP           | STH                 | notes_loans_short_term   | -360772           |
| 220020 | STEWARD ST. ANNES HOSPITAL           | STH                 | notes_loans_short_term   |      -6.68816e+07 |
| 250061 | YALOBUSHA GENERAL HOSPITAL           | STH                 | notes_loans_short_term   |      -1.33498e+06 |
| 250100 | BAPTIST MEM HOSPITAL GOLDEN TRIANGLE | STH                 | notes_loans_short_term   |      -2.06835e+08 |
| 260022 | NORTHEAST REGIONAL MEDICAL CENTER    | STH                 | notes_loans_short_term   | -174654           |
| 260091 | SSM HEALTH ST. MARYS HOSPITAL - STL  | STH                 | notes_loans_short_term   |    -279           |
| 321309 | MIMBRES MEMORIAL HOSPITAL            | CAH                 | notes_loans_short_term   | -183508           |
| 341324 | THE OUTER BANKS HOSPITAL INC         | CAH                 | notes_loans_short_term   |  -42653           |
| 361331 | FAYETTE COUNTY MEMORIAL HOSP         | CAH                 | notes_loans_short_term   | -217776           |
| 363026 | HILLSIDE HOSPITAL                    | RH                  | notes_loans_short_term   |      -1.35629e+07 |
| 370783 | ELKVIEW GENERAL HOSPITAL             | STH                 | notes_loans_short_term   |  -20919           |
| 371334 | CARNEGIE TRI-COUNTY MUNICIPAL HOSPIT | CAH                 | notes_loans_short_term   |   -2003           |
| 380017 | LEGACY GOOD SAMARITAN HOSPITAL       | STH                 | notes_loans_short_term   |      -6.72136e+06 |
| 380029 | SILVERTON HOSPITAL                   | STH                 | notes_loans_short_term   | -299705           |
| 393307 | ST CHRISTOPHERS HOSPITAL FOR CHILDR  | CH                  | notes_loans_short_term   |      -2.77545e+06 |
| 420098 | WACCAMAW COMMUNITY HOSPITAL          | STH                 | notes_loans_short_term   |  -21905           |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | notes_loans_short_term   |      -1.48343e+06 |
| 444004 | LAKESIDE HOSPITAL                    | PH                  | notes_loans_short_term   |    -390           |
| 450011 | ST. JOSEPH REGIONAL HEALTH CENTER    | STH                 | notes_loans_short_term   |      -1.03318e+07 |
| 451356 | MEMORIAL MEDICAL CENTER              | CAH                 | notes_loans_short_term   |  -52032           |
| 451375 | LIBERTY-DAYTON REGIONAL MEDICAL CENT | CAH                 | notes_loans_short_term   |  -13549           |
| 451391 | FRIO REGIONAL HOSPITAL               | CAH                 | notes_loans_short_term   |    -169           |
| 464014 | ASPEN GROVE BEHAVIORAL HOSPITAL      | PH                  | notes_loans_short_term   |  -27153           |
| 500007 | ISLAND HOSPITAL                      | STH                 | notes_loans_short_term   |  -10699           |
| 500036 | YAKIMA VALLEY MEMORIAL HOSPITAL      | STH                 | notes_loans_short_term   |      -1.96037e+06 |
| 504002 | BHC FAIRFAX HOSPITAL                 | PH                  | notes_loans_short_term   |      -2.22182e+06 |
| 520083 | ST. MARYS HOSPITAL                   | STH                 | notes_loans_short_term   |      -1.1281e+07  |
| 524002 | WINNEBAGO MENTAL HEALTH INSTITUTE    | PH                  | notes_loans_short_term   |      -4.16468e+07 |
| 010169 | ATMORE COMMUNITY HOSPITAL            | STH                 | notes_payable            |   -3845           |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | notes_payable            | -848039           |
| 033036 | MOUNTAIN VALLEY REGIONAL REHABILITAT | RH                  | notes_payable            |   -1106           |
| 040118 | NEA BAPTIST MEMORIAL HOSPITAL        | STH                 | notes_payable            |      -3.79878e+06 |
| 050506 | ADVENTIST HEALTH SIERRA VISTA        | STH                 | notes_payable            |      -3.28303e+06 |
| 060023 | ST. MARYS REGIONAL HOSPITAL          | STH                 | notes_payable            |      -1           |
| 060032 | HCA HEALTHONE ROSE                   | STH                 | notes_payable            |      -1.60719e+08 |
| 100057 | ADVENTHEALTH WATERMAN                | STH                 | notes_payable            |      -6.4486e+07  |
| 100209 | HCA FLORIDA KENDALL HOSPITAL         | STH                 | notes_payable            |      -1.95599e+09 |
| 100248 | HCA FLORIDA LARGO HOSPITAL           | STH                 | notes_payable            |      -7.02803e+08 |
| 102026 | ADVENTHEALTH CONNERTON               | LTCH                | notes_payable            |      -1.63298e+07 |
| 150009 | CLARK MEMORIAL HOSPITAL              | STH                 | notes_payable            | -345366           |
| 153037 | SOUTHERN INDIANA REHAB HOSPITAL      | RH                  | notes_payable            |   -1602           |
| 171369 | HODGEMAN COUNTY HEALTH CENTER        | CAH                 | notes_payable            |  -14619           |
| 190106 | OAKDALE COMMUNITY HOSPITAL           | STH                 | notes_payable            |  -23801           |
| 190208 | EAST CARROLL PARISH HOSPITAL         | STH                 | notes_payable            | -147365           |
| 191304 | NORTH CADDO MEDICAL CENTER           | CAH                 | notes_payable            | -914224           |
| 210027 | UPMC-WESTERN MARYLAND CORP           | STH                 | notes_payable            | -135122           |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | notes_payable            |  -29846           |
| 261303 | COMMUNITY HOSPITAL ASSOCIATION  INC. | CAH                 | notes_payable            | -131491           |
| 321307 | MINER OF COLFAX MEDICAL CENTER       | CAH                 | notes_payable            | -338986           |
| 323032 | REHABILITATION HOSPITAL OF SOUTHERN  | RH                  | notes_payable            |      -2.00199e+06 |
| 341322 | ST LUKES HOSPITAL                    | CAH                 | notes_payable            |   -1418           |
| 360175 | CLINTON MEMORIAL HOSPITAL            | STH                 | notes_payable            |      -2           |
| 364064 | SUNRISEVISTA HEALTH AND WELLNESS     | PH                  | notes_payable            |      -1.36396e+07 |
| 390002 | UPMC MCKEESPORT                      | STH                 | notes_payable            |  -17607           |
| 420009 | OCONEE MEMORIAL HOSPITAL             | STH                 | notes_payable            |  -30921           |
| 420015 | PH BAPTIST EASLEY HOSPITAL           | STH                 | notes_payable            |  -88644           |
| 420033 | PH GREER MEMORIAL HOSPITAL           | STH                 | notes_payable            |  -52857           |
| 420037 | PH HILLCREST HOSPITAL                | STH                 | notes_payable            |  -75978           |
| 420086 | PRISMA HEALTH BAPTIST HOSPITAL       | STH                 | notes_payable            |  -54554           |
| 420102 | PH PATEWOOD HOSPITAL                 | STH                 | notes_payable            | -121134           |
| 420106 | PH BAPTIST PARKRIDGE HOSPITAL        | STH                 | notes_payable            |   -6101           |
| 440059 | COOKEVILLE REGIONAL MEDICAL CENTER   | STH                 | notes_payable            |      -4.6394e+07  |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | notes_payable            |      -1.13779e+07 |
| 450163 | CHRISTUS SPOHN KLEBERG MEMORIAL HOSP | STH                 | notes_payable            |      -1.8763e+06  |
| 450237 | SANTA ROSA HEALTHCARE                | STH                 | notes_payable            |      -1.88032e+07 |
| 450272 | CHRISTUS SANTA ROSA - SAN MARCOS     | STH                 | notes_payable            | -426796           |
| 450747 | PALESTINE REGIONAL MEDICAL CENTER    | STH                 | notes_payable            |      -1           |
| 450872 | USMD HOSPITAL OF ARLINGTON           | STH                 | notes_payable            | -976507           |
| 451337 | W.J. MANGOLD MEMORIAL HOSPITAL       | CAH                 | notes_payable            |  -48184           |
| 453092 | SOUTH TEXAS REHABILITATION HOSPITAL  | RH                  | notes_payable            |    -573           |
| 510048 | LOGAN REGIONAL MEDICAL CENTER        | STH                 | notes_payable            |      -1.90615e+08 |
| 511314 | POCAHONTAS MEMORIAL HOSPITAL         | CAH                 | notes_payable            | -195219           |
| 533027 | ELKHORN VALLEY REHABILITATION HOSPIT | RH                  | notes_payable            |     -94           |
| 713026 | BOGALUSA REHABILITATION HOSPITAL     | RH                  | notes_payable            |  -84656           |
| 673083 | EVEREST REHAB HOSPITAL EL PASO       | RH                  | operating_expense        |      -3.1421e+06  |
| 054144 | LANGLEY PORTER PSYCHIATRIC HOSPITAL  | PH                  | temp_investments         |      -1.49496e+08 |
| 063035 | DENVER REGIONAL REHABILITATION HOSPI | RH                  | temp_investments         |   -1006           |
| 070029 | BRISTOL HOSPITAL  INC                | STH                 | temp_investments         |      -6.17784e+06 |
| 150012 | ST. JOSEPHS REG MED CENTER S. BEND   | STH                 | temp_investments         |      -9.15355e+07 |
| 190041 | CHRISTUS SHREVEPORT-BOSSIER HEALTH S | STH                 | temp_investments         |    -670           |
| 190111 | WILLIS-KNIGHTON HEALTH SYSTEMS       | STH                 | temp_investments         |  -25900           |
| 191301 | UNION GENERAL HOSPITAL  INC.         | CAH                 | temp_investments         |  -74610           |
| 194083 | FREEDOM BEHAVIORAL HOSPITAL OF BASTR | PH                  | temp_investments         | -214204           |
| 200021 | MID COAST HOSPITAL                   | STH                 | temp_investments         | -313558           |
| 220015 | COOLEY DICKINSON HOSPITAL            | STH                 | temp_investments         |      -9.77611e+06 |
| 224007 | MCLEAN HOSPITAL                      | PH                  | temp_investments         |      -2.4885e+07  |
| 250102 | MS BAPTIST MEDICAL CENTER            | STH                 | temp_investments         | -296905           |
| 260141 | UNIV OF MISSOURI HEALTH CARE         | STH                 | temp_investments         |   -1306           |
| 280132 | BELLEVUE MEDICAL CENTER              | STH                 | temp_investments         |  -75745           |
| 300011 | ST. JOSEPH HOSPITAL                  | STH                 | temp_investments         |      -3.22882e+06 |
| 360036 | WOOSTER COMMUNITY HOSPITAL           | STH                 | temp_investments         |      -7.24258e+06 |
| 360082 | EUCLID HOSPITAL                      | STH                 | temp_investments         |      -7.15069e+07 |
| 360144 | SOUTH POINTE HOSPITAL                | STH                 | temp_investments         |      -1.14162e+08 |
| 450054 | SCOTT AND WHITE MEMORIAL HOSPITAL    | STH                 | temp_investments         |    -477           |
| 520063 | ST. JOSEPHS COMM. HOSPT.             | STH                 | temp_investments         | -131365           |
| 531313 | STAR VALLEY HOSPITAL                 | CAH                 | temp_investments         | -746532           |
| 014012 | MARY S HARPER GERIATRIC PSYCH CEN    | PH                  | total_assets             |      -3.08339e+06 |
| 022001 | ALASKA SPECIALTY HOSPITAL  LLC       | LTCH                | total_assets             | -518251           |
| 030069 | HAVASU REGIONAL MEDICAL CENTER       | STH                 | total_assets             |      -4.54407e+08 |
| 031309 | SAGE MEMORIAL HOSPITAL               | CAH                 | total_assets             |      -3.21412e+06 |
| 034013 | ST. LUKES BEHAVIORAL HEALTH CENTER   | PH                  | total_assets             |      -2.33576e+06 |
| 040007 | ST VINCENT INFIRMARY MEDICAL CENTER  | STH                 | total_assets             |      -1.50014e+08 |
| 050136 | PETALUMA VALLEY HOSPITAL             | STH                 | total_assets             |      -1.94795e+07 |
| 050152 | SAINT FRANCIS MEMORIAL HOSPITAL      | STH                 | total_assets             |      -1.58431e+06 |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | total_assets             |      -3.63758e+07 |
| 050784 | ADVENTIST HEALTH TULARE              | STH                 | total_assets             |      -2.13375e+06 |
| 054009 | RESNICK NEUROPSYCHIATRIC HOSPITAL AT | PH                  | total_assets             |      -2.418e+07   |
| 054144 | LANGLEY PORTER PSYCHIATRIC HOSPITAL  | PH                  | total_assets             |      -1.26899e+08 |
| 060129 | UCHEALTH BROOMFIELD HOSPITAL         | STH                 | total_assets             |      -2.77115e+07 |
| 060130 | UCHEALTH GRANDVIEW HOSPITAL          | STH                 | total_assets             |      -2.81006e+07 |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  | total_assets             |      -2.18763e+07 |
| 100063 | MORTON PLANT NORTH BAY HOSPITAL      | STH                 | total_assets             |      -3.465e+07   |
| 100362 | BAYCARE HOSPITAL WESLEY CHAPEL       | STH                 | total_assets             |      -2.7813e+07  |
| 102020 | SSH -TALLAHASSEE  INC.               | LTCH                | total_assets             |      -2.06912e+07 |
| 102023 | SSH - PALM BEACH  LLC                | LTCH                | total_assets             |      -2.85894e+07 |
| 102028 | SSH - THE VILLAGES                   | LTCH                | total_assets             |      -4.00074e+06 |
| 102029 | SSH - FORT MYERS                     | LTCH                | total_assets             |      -1.13726e+07 |
| 110252 | NORTHSIDE HOSPITAL - DULUTH          | STH                 | total_assets             |      -2.49001e+07 |
| 112006 | EMORY LONG TERM ACUTE CARE           | LTCH                | total_assets             |      -2.31756e+07 |
| 130028 | PORTNEUF MEDICAL CENTER              | STH                 | total_assets             |      -1.92368e+08 |
| 140034 | SSM HEALTH ST. MARYS HOSPITAL        | STH                 | total_assets             |      -1.48998e+08 |
| 140052 | OSF SAINT ANTHONYS HEALTH CENTER     | STH                 | total_assets             |      -7.53628e+07 |
| 140093 | OSF SACRED HEART MEDICAL CENTER      | STH                 | total_assets             |      -6.5176e+07  |
| 140113 | OSF HEART OF MARY MEDICAL CENTER     | STH                 | total_assets             |      -7.65873e+07 |
| 140172 | FRANCISCAN ST. JAMES HEALTH          | STH                 | total_assets             |      -6.50703e+07 |
| 150069 | KINGS DAUGHTERS HOSPITAL             | STH                 | total_assets             |      -6.65947e+07 |
| 151334 | SCOTT MEMORIAL HOSPITAL              | CAH                 | total_assets             |      -1.29816e+07 |
| 152014 | SSH - EVANSVILLE  LLC.               | LTCH                | total_assets             |      -7.02548e+06 |
| 162001 | SSH - QUAD CITIES  INC.              | LTCH                | total_assets             |      -1.926e+07   |
| 172005 | SSH - KANSAS CITY                    | LTCH                | total_assets             |      -2.01966e+06 |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | total_assets             |      -1.10038e+07 |
| 230779 | STURGIS HOSPITAL  INC.               | STH                 | total_assets             |      -1.4164e+06  |
| 250085 | MARION GENERAL HOSPITAL              | STH                 | total_assets             |      -2.401e+07   |
| 251319 | UNIVERSITY HOSPITAL & CLINICS - HOLM | CAH                 | total_assets             |      -2.4213e+06  |
| 252003 | SSH - BELHAVEN                       | LTCH                | total_assets             |      -1.32586e+06 |
| 252005 | SSH - GULF COAST                     | LTCH                | total_assets             | -558430           |
| 262019 | HEARTLAND LONG TERM ACUTE CARE HOSPI | LTCH                | total_assets             |      -1.22627e+07 |
| 264035 | MARYLAND HEIGHTS CENTER FOR BH       | PH                  | total_assets             |      -1.59797e+06 |
| 290042 | HARMON HOSPITAL                      | STH                 | total_assets             |      -3.7305e+06  |
| 341328 | MURPHY MEDICAL CENTER                | CAH                 | total_assets             |      -1.93508e+07 |
| 342018 | SSH - DURHAM                         | LTCH                | total_assets             |      -2.96951e+06 |
| 360010 | UNION HOSPITAL ASSOCIATION           | STH                 | total_assets             |      -5.93447e+07 |
| 360082 | EUCLID HOSPITAL                      | STH                 | total_assets             |      -3.09157e+07 |
| 360144 | SOUTH POINTE HOSPITAL                | STH                 | total_assets             |      -2.95742e+07 |
| 360172 | MERCY REGIONAL MEDICAL CENTER        | STH                 | total_assets             |      -1.018e+08   |
| 370004 | INTEGRIS MIAMI HOSPITAL              | STH                 | total_assets             |      -3.74554e+07 |
| 372007 | SSH - TULSA / MIDTOWN LLC            | LTCH                | total_assets             |      -1.4441e+07  |
| 380007 | LEGACY EMANUEL HOSPITAL & HEALTH CTR | STH                 | total_assets             |      -4.56428e+08 |
| 380029 | SILVERTON HOSPITAL                   | STH                 | total_assets             |      -4.02846e+06 |
| 390123 | POTTSTOWN MEMORIAL MEDICAL CENTER    | STH                 | total_assets             |      -2.04547e+08 |
| 390127 | PHOENIXVILLE HOSPITAL                | STH                 | total_assets             |      -8.00753e+07 |
| 390233 | UPMC HANOVER                         | STH                 | total_assets             |      -4.51898e+06 |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 | total_assets             |      -1.00618e+07 |
| 450051 | METHODIST DALLAS MEDICAL CENTER      | STH                 | total_assets             |      -1.0248e+08  |
| 450210 | UT HEALTH EAST TEXAS CARTHAGE HOSPIT | STH                 | total_assets             | -615318           |
| 450537 | METHODIST RICHARDSON MEDICAL CENTER  | STH                 | total_assets             |      -4.60028e+07 |
| 450723 | METHODIST CHARLTON MEDICAL CENTER    | STH                 | total_assets             |      -6.27143e+07 |
| 451367 | UT HEALTH EAST TEXAS PITTSBURG       | CAH                 | total_assets             | -706197           |
| 452022 | SSH - DALLAS  INC.                   | LTCH                | total_assets             |      -5.37691e+06 |
| 453036 | BAYLOR INSTITUTE FOR REHABILITATION  | RH                  | total_assets             |      -2.61196e+08 |
| 453317 | COOK CHILDRENS MEDICAL CENTER PROSPE | CH                  | total_assets             |      -1.67581e+06 |
| 454000 | BIG SPRING STATE HOSPITAL            | PH                  | total_assets             |      -3.28047e+08 |
| 454006 | TERRELL STATE HOSPITAL               | PH                  | total_assets             |      -5.59735e+08 |
| 454008 | NTSH - WITCHITA FALLS & VERNON       | PH                  | total_assets             |      -1.09724e+09 |
| 454009 | RUSK STATE HOSPITAL                  | PH                  | total_assets             |      -9.63957e+07 |
| 454011 | SAN ANTONIO STATE HOSPITAL           | PH                  | total_assets             |      -5.65365e+08 |
| 454064 | RIVER CREST HOSPITAL                 | PH                  | total_assets             |      -3.70295e+06 |
| 454084 | AUSTIN STATE HOSPITAL                | PH                  | total_assets             |      -5.6389e+08  |
| 454088 | RIO GRANDE STATE CENTER              | PH                  | total_assets             |      -1.65668e+08 |
| 454100 | EL PASO PSYCHIATRIC CENTER           | PH                  | total_assets             |      -1.60224e+08 |
| 454154 | OCEANS BEHAVIORAL HOSPITAL AMARILLO  | PH                  | total_assets             | -902915           |
| 500015 | MULTICARE AUBURN MEDICAL CENTER      | STH                 | total_assets             |      -1.30109e+06 |
| 500044 | DEACONESS MEDICAL CENTER             | STH                 | total_assets             |      -1.39845e+08 |
| 500108 | ST JOSEPH MEDICAL CENTER             | STH                 | total_assets             |      -3.0253e+07  |
| 500129 | TACOMA GENERAL ALLENMORE HOSPITAL    | STH                 | total_assets             |      -4.41394e+08 |
| 510062 | BECKLEY ARH                          | STH                 | total_assets             |      -9.8388e+06  |
| 511310 | SUMMERS COUNTY ARH                   | CAH                 | total_assets             |      -1.85041e+06 |
| 520107 | HOLY FAMILY MEMORIAL INC             | STH                 | total_assets             |      -1.63623e+07 |
| 520206 | AURORA MEDICAL CENTER - SUMMIT       | STH                 | total_assets             |      -3.78098e+08 |
| 522008 | SSH - MADISON                        | LTCH                | total_assets             |      -7.99118e+06 |
| 670023 | METHODIST MANSFIELD MEDICAL CENTER   | STH                 | total_assets             |      -8.07873e+07 |
| 670053 | ST. LUKES SUGAR LAND HOSPITAL        | STH                 | total_assets             |      -1.22562e+08 |
| 670075 | ST LUKES HOSPITAL AT THE VINTAGE     | STH                 | total_assets             |      -9.66472e+07 |
| 670125 | TEXAS CENTER FOR INFECTIOUS DISEASE  | STH                 | total_assets             |      -8.85532e+07 |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | total_fixed_assets       |      -6.10095e+06 |
| 031309 | SAGE MEMORIAL HOSPITAL               | CAH                 | total_fixed_assets       |      -1.17033e+06 |
| 040118 | NEA BAPTIST MEMORIAL HOSPITAL        | STH                 | total_fixed_assets       |      -6.98295e+06 |
| 050308 | EL CAMINO HOSPITAL                   | STH                 | total_fixed_assets       |      -9.37617e+08 |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | total_fixed_assets       |      -4.37778e+06 |
| 050783 | COLUSA MEDICAL CENTER                | STH                 | total_fixed_assets       |  -14945           |
| 110129 | ST. FRANCIS HOSPITAL  INC.           | STH                 | total_fixed_assets       |      -3.76706e+06 |
| 190014 | OCHSNER ST. MARY                     | STH                 | total_fixed_assets       |      -2.56116e+06 |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | total_fixed_assets       |      -2.28176e+07 |
| 190318 | ACADIAN MEDICAL CENTER               | STH                 | total_fixed_assets       |      -6.10372e+06 |
| 194120 | STONEBRIDGE BEHAVIORAL HOSPITAL      | PH                  | total_fixed_assets       |  -22130           |
| 222046 | VIBRA HOSPITAL OF WESTERN MASSACHUSE | LTCH                | total_fixed_assets       |      -2.15182e+06 |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | total_fixed_assets       |      -2.33843e+06 |
| 352005 | VIBRA HOSPITAL OF CENTRAL DAKOTAS  L | LTCH                | total_fixed_assets       |  -72776           |
| 390185 | LEHIGH VALLEY HOSPITAL-HAZLETON      | STH                 | total_fixed_assets       |      -6.68615e+08 |
| 511310 | SUMMERS COUNTY ARH                   | CAH                 | total_fixed_assets       |      -2.96822e+06 |
| 673081 | REUNION REHABILITATION HOSPITAL ARLI | RH                  | total_fixed_assets       |      -1.78945e+06 |
| 010036 | ANDALUSIA REGIONAL HOSPITAL          | STH                 | total_lt_liabilities     |      -3.26672e+07 |
| 010078 | NORTHEAST ALABAMA REGIONAL MED CTR   | STH                 | total_lt_liabilities     |      -4.54234e+07 |
| 010149 | BAPTIST MEDICAL CENTER EAST          | STH                 | total_lt_liabilities     |      -1.8826e+08  |
| 020017 | ALASKA REGIONAL HOSPITAL             | STH                 | total_lt_liabilities     |      -1.00657e+09 |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | total_lt_liabilities     |      -9.26667e+06 |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | total_lt_liabilities     |      -2.72542e+06 |
| 033040 | DIGNITY HEALTH EAST VALLEY REHABILIT | RH                  | total_lt_liabilities     | -399195           |
| 034013 | ST. LUKES BEHAVIORAL HEALTH CENTER   | PH                  | total_lt_liabilities     |      -5.10906e+07 |
| 034022 | ACADIA SONORA BEHAVIORAL HOSPITAL    | PH                  | total_lt_liabilities     |      -3.96044e+07 |
| 034029 | OASIS BEHAVIORAL HEALTH              | PH                  | total_lt_liabilities     |      -4.03935e+07 |
| 040118 | NEA BAPTIST MEMORIAL HOSPITAL        | STH                 | total_lt_liabilities     |      -6.20841e+06 |
| 050022 | RIVERSIDE COMMUNITY HOSPITAL         | STH                 | total_lt_liabilities     |      -1.33899e+09 |
| 050380 | GOOD SAMARITAN HOSPITAL              | STH                 | total_lt_liabilities     |      -1.01521e+09 |
| 050481 | WEST HILLS HOSPITAL                  | STH                 | total_lt_liabilities     |      -5.20864e+08 |
| 050549 | LOS ROBLES HOSPITAL AND MEDICAL CTN. | STH                 | total_lt_liabilities     |      -5.2788e+08  |
| 050701 | SOUTHWEST HEALTHCARE SYSTEM          | STH                 | total_lt_liabilities     |      -1.38223e+08 |
| 050775 | TEMECULA VALLEY HOSPITAL             | STH                 | total_lt_liabilities     |      -4.30817e+07 |
| 052032 | KINDRED HOSPITAL LOS ANGELES         | LTCH                | total_lt_liabilities     |      -5.36042e+06 |
| 052039 | KINDRED HOSPITAL BREA                | LTCH                | total_lt_liabilities     |      -2.30879e+07 |
| 052045 | KINDRED HOSPITAL BALDWIN PARK        | LTCH                | total_lt_liabilities     |      -4.33664e+07 |
| 054032 | ALHAMBRA                             | PH                  | total_lt_liabilities     |      -1.27197e+08 |
| 054104 | HERITAGE OAKS HOSPITAL               | PH                  | total_lt_liabilities     |      -1.36847e+08 |
| 054111 | CANYON RIDGE HOSPITAL                | PH                  | total_lt_liabilities     |      -1.00448e+08 |
| 054130 | PACIFIC GROVE HOSPITAL               | PH                  | total_lt_liabilities     |      -8.71282e+06 |
| 054154 | SAN JOSE BEHAVIORAL HEALTH           | PH                  | total_lt_liabilities     |      -1.88819e+07 |
| 060014 | PRESBYTERIAN ST. LUKES MEDICAL CENT  | STH                 | total_lt_liabilities     |      -7.10511e+07 |
| 060032 | HCA HEALTHONE ROSE                   | STH                 | total_lt_liabilities     |      -8.87147e+07 |
| 060034 | SWEDISH MEDICAL CENTER               | STH                 | total_lt_liabilities     |      -9.00125e+07 |
| 060065 | HCA HEALTHONE MOUNTAIN RIDGE         | STH                 | total_lt_liabilities     |      -9.93347e+06 |
| 060100 | THE MEDICAL CENTER OF AURORA         | STH                 | total_lt_liabilities     |      -5.50452e+07 |
| 060112 | SKY RIDGE MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -3.40133e+07 |
| 062009 | KINDRED HOSPITAL DENVER              | LTCH                | total_lt_liabilities     |      -1.19153e+07 |
| 062013 | KINDRED HOSPITAL AURORA              | LTCH                | total_lt_liabilities     |      -2.56409e+07 |
| 063027 | SPALDING REHAB HOSPITAL              | RH                  | total_lt_liabilities     |      -1.29636e+08 |
| 064003 | COLORADO MENTAL HEALTH INST-FT LOGAN | PH                  | total_lt_liabilities     |   -1275           |
| 074016 | MASONICARE HEALTH CENTER             | PH                  | total_lt_liabilities     |      -3.32801e+06 |
| 084003 | MEADOW WOOD HOSPITAL                 | PH                  | total_lt_liabilities     |      -2.3439e+07  |
| 090001 | GEORGE WASHINGTON UNIV HOSPITAL      | STH                 | total_lt_liabilities     |      -2.47691e+08 |
| 100054 | TWIN CITIES HOSPITAL                 | STH                 | total_lt_liabilities     |      -1.51215e+08 |
| 100057 | ADVENTHEALTH WATERMAN                | STH                 | total_lt_liabilities     |      -6.4486e+07  |
| 100080 | HCA FLORIDA JFK HOSPITAL             | STH                 | total_lt_liabilities     |      -3.30848e+08 |
| 100092 | ROCKLEDGE REGIONAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.2536e+08  |
| 100110 | OSCEOLA REGIONAL MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -9.04313e+08 |
| 100131 | HCA FLORIDA AVENTURA HOSPITAL        | STH                 | total_lt_liabilities     |      -1.30058e+09 |
| 100156 | HCA FLORIDA LAKE CITY HOSPITAL       | STH                 | total_lt_liabilities     |      -1.74885e+08 |
| 100161 | HCA FLORIDA LAKE MONROE HOSPITAL     | STH                 | total_lt_liabilities     |      -1.87493e+08 |
| 100166 | HCA FLORIDA SARASOTA DOCTORS HOSPITA | STH                 | total_lt_liabilities     |      -2.66063e+08 |
| 100167 | HCA FLORIDA MERCY HOSPITAL           | STH                 | total_lt_liabilities     |      -1.18901e+07 |
| 100179 | HCA FL MEMORIAL HOSP. JACKSONVILLE   | STH                 | total_lt_liabilities     |      -1.51964e+09 |
| 100180 | ST. PETERSBURG GENERAL               | STH                 | total_lt_liabilities     |      -2.28637e+08 |
| 100183 | CORAL GABLES HOSPITAL                | STH                 | total_lt_liabilities     |      -1.2862e+07  |
| 100189 | HCA FLORIDA NORTHWEST HOSPITAL       | STH                 | total_lt_liabilities     |      -3.52121e+08 |
| 100204 | HCA FLORIDA NORTH FLORIDA HOSP       | STH                 | total_lt_liabilities     |      -9.13643e+08 |
| 100209 | HCA FLORIDA KENDALL HOSPITAL         | STH                 | total_lt_liabilities     |      -1.93171e+09 |
| 100212 | HCA FLORIDA OCALA HOSPITAL           | STH                 | total_lt_liabilities     |      -7.47905e+08 |
| 100213 | HCA FLORIDA BLAKE HOSPITAL           | STH                 | total_lt_liabilities     |      -4.859e+08   |
| 100217 | SEBASTIAN RIVER MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -1.16933e+08 |
| 100223 | HCA FL FT WALTON-DESTIN HOSP         | STH                 | total_lt_liabilities     |      -7.63478e+08 |
| 100224 | HCA FLORIDA WOODMONT HOSPITAL        | STH                 | total_lt_liabilities     |      -4.97425e+08 |
| 100226 | HCA FLORIDA ORANGE PARK HOSPITAL     | STH                 | total_lt_liabilities     |      -5.05055e+08 |
| 100228 | HCA FLORIDA WESTSIDE HOSPITAL        | STH                 | total_lt_liabilities     |      -9.5404e+08  |
| 100231 | WEST FLORIDA HOSPITAL                | STH                 | total_lt_liabilities     |      -6.63469e+08 |
| 100232 | HCA FLORIDA PUTNAM HOSPITAL          | STH                 | total_lt_liabilities     |      -1.53278e+07 |
| 100236 | HCA FL FAWCETT HOSPITAL              | STH                 | total_lt_liabilities     |      -6.61651e+07 |
| 100238 | HCA FLORIDA NORTHSIDE HOSPITAL       | STH                 | total_lt_liabilities     |      -1.581e+08   |
| 100242 | HCA FLORIDA GULF COAST HOSPITAL      | STH                 | total_lt_liabilities     |      -3.72839e+08 |
| 100243 | HCA FLORIDA BRANDON HOSPITAL         | STH                 | total_lt_liabilities     |      -1.7686e+09  |
| 100246 | HCA FL LAWNWOOD HOSPITAL             | STH                 | total_lt_liabilities     |      -6.90172e+08 |
| 100248 | HCA FLORIDA LARGO HOSPITAL           | STH                 | total_lt_liabilities     |      -7.00858e+08 |
| 100252 | RAULERSON HOSPITAL                   | STH                 | total_lt_liabilities     |      -3.62865e+08 |
| 100254 | HCA FLORIDA CAPITAL HOSPITAL         | STH                 | total_lt_liabilities     |      -6.84919e+08 |
| 100256 | HCA FLORIDA BAYONET POINT HOSPITAL   | STH                 | total_lt_liabilities     |      -9.35414e+08 |
| 100260 | HCA FLORIDA ST. LUCIE HOSPITAL       | STH                 | total_lt_liabilities     |      -9.92587e+08 |
| 100264 | HCA FLORIDA OAK HILL HOSPITAL        | STH                 | total_lt_liabilities     |      -7.58422e+08 |
| 100267 | ENGLEWOOD COMMUNITY HOSPITAL         | STH                 | total_lt_liabilities     |      -4.06836e+07 |
| 100269 | HCA FLORIDA PALMS WEST HOSPITAL      | STH                 | total_lt_liabilities     |      -6.03428e+08 |
| 100299 | LAKEWOOD RANCH MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -4.81839e+07 |
| 100320 | HCA FLORIDA POINCIANA HOSPITAL       | STH                 | total_lt_liabilities     |      -3.80926e+07 |
| 100350 | UCF LAKE NONA HOSPITAL               | STH                 | total_lt_liabilities     |      -4.23179e+07 |
| 102019 | KINDRED HOSPITAL OCALA               | LTCH                | total_lt_liabilities     |      -1.15755e+06 |
| 102025 | KINDRED HOSPITAL THE PALM BEACHES    | LTCH                | total_lt_liabilities     | -520286           |
| 102026 | ADVENTHEALTH CONNERTON               | LTCH                | total_lt_liabilities     |      -1.63298e+07 |
| 102027 | KINDRED HOSPITAL MELBOURNE           | LTCH                | total_lt_liabilities     |      -1.91224e+06 |
| 104072 | CENTRAL FLORIDA BEHAVIORAL HEALTH    | PH                  | total_lt_liabilities     |      -1.80211e+07 |
| 104073 | EMERALD COAST BEHAVIORAL HOSPITAL    | PH                  | total_lt_liabilities     |      -8.30818e+06 |
| 104074 | PARK ROYAL HOSPITAL                  | PH                  | total_lt_liabilities     |      -1.51036e+07 |
| 110125 | FAIRVIEW PARK HOSPITAL               | STH                 | total_lt_liabilities     |      -1.64465e+08 |
| 110177 | DOCTORS HOSPITAL OF AUGUSTA          | STH                 | total_lt_liabilities     |      -8.85663e+08 |
| 114036 | ACADIA GREENLEAF HOSPITAL            | PH                  | total_lt_liabilities     |      -2.31792e+07 |
| 121307 | HALE HOOLA HAMAKUA                   | CAH                 | total_lt_liabilities     |      -1.17444e+07 |
| 130014 | WEST VALLEY MEDICAL CENTER           | STH                 | total_lt_liabilities     |      -1.93267e+08 |
| 130018 | EASTERN IDAHO REGIONAL MEDICAL CENTE | STH                 | total_lt_liabilities     |      -1.23068e+09 |
| 130028 | PORTNEUF MEDICAL CENTER              | STH                 | total_lt_liabilities     |      -1.2497e+09  |
| 133027 | REHABILITATION HOSPITAL OF THE NORTH | RH                  | total_lt_liabilities     |      -4.29544e+06 |
| 134017 | COTTONWOOD CREEK BEHAVIORAL HOSPITAL | PH                  | total_lt_liabilities     |      -5.4259e+06  |
| 140046 | SSM HEALTH GOOD SAMARITAN HOSPITAL   | STH                 | total_lt_liabilities     |      -8.18977e+08 |
| 150009 | CLARK MEMORIAL HOSPITAL              | STH                 | total_lt_liabilities     | -345366           |
| 150024 | ESKENAZI HEALTH                      | STH                 | total_lt_liabilities     |      -3.39522e+07 |
| 150046 | TERRE HAUTE REGIONAL                 | STH                 | total_lt_liabilities     |      -3.7723e+08  |
| 154020 | REGIONAL MENTAL HEALTH CENTER        | PH                  | total_lt_liabilities     |      -3.93443e+06 |
| 154024 | VALLE VISTA                          | PH                  | total_lt_liabilities     |      -7.0998e+07  |
| 154057 | OPTIONS BEHAVIORAL HEALTH SYSTEM     | PH                  | total_lt_liabilities     |      -3.03794e+07 |
| 154067 | HENDRICKS BEHAVIORAL HOSPITAL        | PH                  | total_lt_liabilities     |      -2.16773e+07 |
| 170123 | WESLEY MEDICAL CENTER                | STH                 | total_lt_liabilities     |      -1.03205e+09 |
| 170176 | OVERLAND PARK REGIONAL MED CTR       | STH                 | total_lt_liabilities     |      -7.98215e+08 |
| 170182 | AM 1 MENORAH MEDICAL CENTER          | STH                 | total_lt_liabilities     |      -5.46722e+07 |
| 171369 | HODGEMAN COUNTY HEALTH CENTER        | CAH                 | total_lt_liabilities     |  -14619           |
| 173033 | MEADOWBROOK REHABILITATION HOSPITAL  | RH                  | total_lt_liabilities     |      -6.01422e+06 |
| 180019 | MEADOWVIEW REGIONAL MEDICAL CENTER   | STH                 | total_lt_liabilities     |      -2.69551e+08 |
| 180024 | SPRING VIEW HOSPITAL                 | STH                 | total_lt_liabilities     |      -3.47192e+07 |
| 180029 | HAZARD ARH                           | STH                 | total_lt_liabilities     | -362127           |
| 180049 | BAPTIST HEALTH RICHMOND              | STH                 | total_lt_liabilities     |      -6.24319e+07 |
| 180080 | BAPTIST HEALTH CORBIN                | STH                 | total_lt_liabilities     |      -1.97038e+08 |
| 180101 | GEORGETOWN COMMUNITY HOSPITAL        | STH                 | total_lt_liabilities     |      -2.96915e+08 |
| 180103 | BAPTIST HEALTH LEXINGTON             | STH                 | total_lt_liabilities     |      -2.67988e+08 |
| 180104 | BAPTIST HEALTH PADUCAH               | STH                 | total_lt_liabilities     |      -2.48142e+08 |
| 180116 | JACKSON PURCHASE MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -1.91364e+08 |
| 180124 | GREENVIEW REGIONAL HOSPITAL          | STH                 | total_lt_liabilities     |      -8.85531e+07 |
| 180127 | FRANKFORT REGIONAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -2.2134e+08  |
| 180132 | LAKE CUMBERLAND REGIONAL HOSP        | STH                 | total_lt_liabilities     |      -8.14351e+08 |
| 190026 | RAPIDES REGIONAL MEDICAL CENTER AM1  | STH                 | total_lt_liabilities     |      -7.17409e+08 |
| 190106 | OAKDALE COMMUNITY HOSPITAL           | STH                 | total_lt_liabilities     |  -23801           |
| 190160 | GLENWOOD REGIONAL MEDICAL CENTER     | STH                 | total_lt_liabilities     |      -2.2885e+06  |
| 190208 | EAST CARROLL PARISH HOSPITAL         | STH                 | total_lt_liabilities     | -147365           |
| 190308 | ST. BERNARD PARISH HOSPITAL          | STH                 | total_lt_liabilities     |      -3.22862e+06 |
| 191304 | NORTH CADDO MEDICAL CENTER           | CAH                 | total_lt_liabilities     | -949699           |
| 194022 | LONGLEAF HOSPITAL                    | PH                  | total_lt_liabilities     |      -4.76753e+07 |
| 194044 | ACADIA VERMILION HOSPITAL            | PH                  | total_lt_liabilities     |      -2.72168e+06 |
| 194074 | SOLUTIONS MEDICAL CONSULTING  LLC    | PH                  | total_lt_liabilities     |  -86560           |
| 210027 | UPMC-WESTERN MARYLAND CORP           | STH                 | total_lt_liabilities     | -135122           |
| 220126 | STEWARD NORWOOD HOSPITAL             | STH                 | total_lt_liabilities     |      -8.76615e+06 |
| 224039 | HAVERHILL PAVILION                   | PH                  | total_lt_liabilities     |      -2.03674e+06 |
| 230270 | COREWELL HEALTH TAYLOR               | STH                 | total_lt_liabilities     |    -135           |
| 231321 | BELL MEMORIAL HOSPITAL               | CAH                 | total_lt_liabilities     |      -2.50756e+07 |
| 231338 | COREWELL HEALTH GERBER               | CAH                 | total_lt_liabilities     |  -42234           |
| 250061 | YALOBUSHA GENERAL HOSPITAL           | STH                 | total_lt_liabilities     | -470325           |
| 250067 | CLAY COUNTY MEDICAL CORPORATION      | STH                 | total_lt_liabilities     |      -2.81256e+07 |
| 250783 | PERRY COUNTY GENERAL HOSPITAL        | STH                 | total_lt_liabilities     | -594885           |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | total_lt_liabilities     |      -1.31251e+06 |
| 251306 | PERRY COUNTY GENERAL HOSPITAL        | CAH                 | total_lt_liabilities     | -619166           |
| 251315 | BAPTIST MEDICAL CENTER - LEAKE  INC. | CAH                 | total_lt_liabilities     |  -50012           |
| 251333 | PEARL RIVER COUNTY HOSPITAL          | CAH                 | total_lt_liabilities     | -500042           |
| 260005 | SSM HEALTH ST. JOSEPH HOSPITAL - SC  | STH                 | total_lt_liabilities     |      -7.30569e+08 |
| 260011 | SSM HEALTH-ST. MARYS-JEFFERSON CITY  | STH                 | total_lt_liabilities     |      -4.43816e+08 |
| 260081 | SSM HEALTH ST CLARE HOSPITAL         | STH                 | total_lt_liabilities     |      -4.5521e+09  |
| 260091 | SSM HEALTH ST. MARYS HOSPITAL - STL  | STH                 | total_lt_liabilities     |      -1.37255e+09 |
| 260095 | CENTERPOINT MEDICAL CENTER           | STH                 | total_lt_liabilities     |      -2.06763e+08 |
| 260104 | SSM HEALTH DEPAUL HOSPITAL           | STH                 | total_lt_liabilities     |      -1.39867e+09 |
| 260105 | SSM SAINT LOUIS UNIVERSITY HOSPITAL  | STH                 | total_lt_liabilities     |      -2.17077e+08 |
| 260200 | SSM HEALTH ST. JOSEPH HOSPITAL - LSL | STH                 | total_lt_liabilities     |      -6.00318e+08 |
| 260214 | BELTON REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -7.59108e+07 |
| 264033 | SPRINGFIELD BEHAVIORAL HOSPITAL      | PH                  | total_lt_liabilities     |      -1.22763e+07 |
| 270023 | COMMUNITY MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -1.53693e+08 |
| 281310 | REGIONAL WEST GARDEN COUNTY HOSPITAL | CAH                 | total_lt_liabilities     | -467549           |
| 290003 | SUNRISE HOSPITAL AND MEDICAL CENTER  | STH                 | total_lt_liabilities     |      -1.38427e+08 |
| 290008 | NORTHEASTERN NEVADA REGIONAL HOSPITA | STH                 | total_lt_liabilities     |      -5.24751e+08 |
| 290021 | VALLEY HOSPITAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -3.36894e+08 |
| 290039 | MOUNTAIN VIEW HOSPITAL               | STH                 | total_lt_liabilities     |      -2.29719e+08 |
| 290041 | SUMMERLIN HOSPITAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.08101e+09 |
| 290042 | HARMON HOSPITAL                      | STH                 | total_lt_liabilities     |      -4.02704e+07 |
| 290046 | SPRING VALLEY HOSPITAL MEDICAL CNTR  | STH                 | total_lt_liabilities     |      -4.90455e+08 |
| 290047 | SOUTHERN HILLS HOSPITAL & MEDICAL CT | STH                 | total_lt_liabilities     |      -4.89193e+07 |
| 290054 | CENTENNIAL HILLS HOSPITAL            | STH                 | total_lt_liabilities     |      -2.29664e+08 |
| 290057 | HENDERSON HOSPITAL                   | STH                 | total_lt_liabilities     |      -1.74713e+08 |
| 294012 | SEVEN HILLS BEHAVIORAL INSTITUTE     | PH                  | total_lt_liabilities     |      -1.26988e+07 |
| 300017 | PARKLAND MEDICAL CENTER              | STH                 | total_lt_liabilities     |      -5.35954e+08 |
| 300029 | PORTSMOUTH REGIONAL HOSPITAL         | STH                 | total_lt_liabilities     |      -1.39872e+09 |
| 310054 | MOUNTAINSIDE HOSPITAL                | STH                 | total_lt_liabilities     |      -1.41806e+08 |
| 310130 | HACKENSACK UMC AT PASCACK VALLEY     | STH                 | total_lt_liabilities     |      -3.38803e+07 |
| 314021 | HAMPTON HOSPITAL                     | PH                  | total_lt_liabilities     |      -8.62615e+07 |
| 320002 | ST. VINCENT HOSPITAL                 | STH                 | total_lt_liabilities     |      -3.1798e+07  |
| 320017 | LOVELACE WOMENS HOSPITAL             | STH                 | total_lt_liabilities     |      -2.41073e+08 |
| 320018 | MEMORIAL MEDICAL CENTER              | STH                 | total_lt_liabilities     |      -6.85216e+08 |
| 320021 | PRESBYTERIAN HOSPITAL                | STH                 | total_lt_liabilities     | -362746           |
| 320022 | PLAINS REGIONAL MEDICAL CTR - CLOVIS | STH                 | total_lt_liabilities     |      -2.40304e+08 |
| 320033 | LOS ALAMOS MEDICAL CENTER            | STH                 | total_lt_liabilities     |      -2.16241e+08 |
| 320074 | LOVELACE WESTSIDE HOSPITAL           | STH                 | total_lt_liabilities     |      -5.98385e+07 |
| 320086 | LOVELACE REGIONAL HOSPITAL-ROSWELL   | STH                 | total_lt_liabilities     |      -2.48997e+07 |
| 321307 | MINER OF COLFAX MEDICAL CENTER       | CAH                 | total_lt_liabilities     | -338986           |
| 322002 | KINDRED HOSPITAL ALBUQUERQUE         | LTCH                | total_lt_liabilities     |      -2.29629e+07 |
| 323028 | LOVELACE REHABILITATION HOSPITAL     | RH                  | total_lt_liabilities     |      -6.18307e+06 |
| 324014 | CENTRAL DESERT BEHAVIORAL HH         | PH                  | total_lt_liabilities     |      -7.30503e+06 |
| 330056 | THE BROOKLYN HOSPITAL CENTER         | STH                 | total_lt_liabilities     |      -3.24074e+07 |
| 340002 | MISSION HOSPITAL                     | STH                 | total_lt_liabilities     |      -9.72836e+08 |
| 340013 | RUTHERFORD HOSPITAL  INC.            | STH                 | total_lt_liabilities     |      -1.21678e+07 |
| 340016 | HARRIS REGIONAL HOSPITAL             | STH                 | total_lt_liabilities     |      -1.69004e+07 |
| 340126 | WILSON MEDICAL CENTER                | STH                 | total_lt_liabilities     |      -2.42774e+07 |
| 340130 | ATRIUM HEALTH UNION                  | STH                 | total_lt_liabilities     | -595826           |
| 340132 | MARIA PARHAM MEDICAL CENTER          | STH                 | total_lt_liabilities     |      -1.4057e+07  |
| 340168 | WILMINGTON TREATMENT CENTER INC      | STH                 | total_lt_liabilities     |      -2.70521e+07 |
| 340184 | HAYWOOD REGIONAL MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -1.19137e+07 |
| 341307 | PENDER MEMORIAL HOSPITAL             | CAH                 | total_lt_liabilities     | -898211           |
| 342012 | KINDRED HOSPITAL GREENSBORO          | LTCH                | total_lt_liabilities     |      -1.02279e+07 |
| 354004 | PRAIRIE ST. JOHNS                    | PH                  | total_lt_liabilities     |      -1.8072e+07  |
| 360071 | VAN WERT COUNTY HOSPITAL             | STH                 | total_lt_liabilities     |      -3.58086e+06 |
| 360364 | CLEVELAND CLINIC AVON HOSPITAL       | STH                 | total_lt_liabilities     |   -5343           |
| 362020 | KINDRED HOSPITAL LIMA                | LTCH                | total_lt_liabilities     |      -2.23586e+07 |
| 362038 | ADVANCED SPECIALTY HOSP. OF TOLEDO   | LTCH                | total_lt_liabilities     | -218093           |
| 363026 | HILLSIDE HOSPITAL                    | RH                  | total_lt_liabilities     |      -1.84216e+06 |
| 363035 | SUMMA REHAB HOSPITAL                 | RH                  | total_lt_liabilities     |      -7.7395e+07  |
| 364029 | LAURELWOOD HOSPITAL                  | PH                  | total_lt_liabilities     |      -6.51674e+07 |
| 364038 | BELMONT PINES                        | PH                  | total_lt_liabilities     |      -4.87881e+07 |
| 364041 | OHIO HOSPITAL FOR PSYCHIATRY         | PH                  | total_lt_liabilities     |      -4.72522e+07 |
| 364047 | RIDGEVIEW HOSPITAL                   | PH                  | total_lt_liabilities     |      -2.89955e+07 |
| 364048 | HAVEN BEHAVIORAL SVCS DAYTON         | PH                  | total_lt_liabilities     |      -1.47131e+06 |
| 364060 | GBH - YOUNGSTOWN                     | PH                  | total_lt_liabilities     |      -1.55514e+07 |
| 370001 | HILLCREST MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -9.66723e+07 |
| 370015 | HILLCREST HOSPITAL PRYOR             | STH                 | total_lt_liabilities     |      -1.69045e+07 |
| 370026 | ST MARYS REGL MEDICAL CENTER         | STH                 | total_lt_liabilities     |      -2.67339e+07 |
| 370094 | SSM HEALTH ST ANTHONY HOSPITAL - MID | STH                 | total_lt_liabilities     |      -2.65449e+08 |
| 370149 | ST ANTHONY SHAWNEE HOSPITAL          | STH                 | total_lt_liabilities     |      -1.11293e+08 |
| 370202 | HILLCREST HOSPITAL SOUTH             | STH                 | total_lt_liabilities     |      -1.62226e+08 |
| 371332 | SEILING MUNICIPAL HOSPITAL           | CAH                 | total_lt_liabilities     |   -4379           |
| 373025 | VALIR REHAB HOSPITAL                 | RH                  | total_lt_liabilities     | -101709           |
| 374016 | ROLLING HILLS HOSPITAL               | PH                  | total_lt_liabilities     |      -4.09654e+07 |
| 380005 | ASHLAND COMMUNITY HOSPITAL           | STH                 | total_lt_liabilities     | -248684           |
| 380071 | WILLAMETTE VALLEY MEDICAL CENTER     | STH                 | total_lt_liabilities     |      -2.9295e+07  |
| 390002 | UPMC MCKEESPORT                      | STH                 | total_lt_liabilities     |  -17607           |
| 390032 | ALLE-KISKI MEDICAL CENTER            | STH                 | total_lt_liabilities     | -797660           |
| 390062 | NASON HOSPITAL                       | STH                 | total_lt_liabilities     |      -2.07603e+07 |
| 391302 | MEYERSDALE COMMUNITY HOSPITAL        | CAH                 | total_lt_liabilities     |      -3.29836e+06 |
| 391317 | MINERS HOSPITAL                      | CAH                 | total_lt_liabilities     |      -1.71914e+07 |
| 393307 | ST CHRISTOPHERS HOSPITAL FOR CHILDR  | CH                  | total_lt_liabilities     |      -2.62253e+08 |
| 394052 | HAVEN BEHAVIORAL SVCS OF READING LLC | PH                  | total_lt_liabilities     |      -3.01722e+07 |
| 394053 | HAVEN BEHAVIORAL HOSP- PHILADELPHIA  | PH                  | total_lt_liabilities     |      -1.2043e+06  |
| 404007 | HOSPITAL PSIQUIATRICO CABO ROJO      | PH                  | total_lt_liabilities     |   -3796           |
| 420010 | CAROLINA PINES REGIONAL MEDICAL CENT | STH                 | total_lt_liabilities     |      -2.83038e+07 |
| 420015 | PH BAPTIST EASLEY HOSPITAL           | STH                 | total_lt_liabilities     | -335477           |
| 420020 | GEORGETOWN MEMORIAL HOSPITAL         | STH                 | total_lt_liabilities     |      -9.83267e+06 |
| 420033 | PH GREER MEMORIAL HOSPITAL           | STH                 | total_lt_liabilities     |  -52857           |
| 420037 | PH HILLCREST HOSPITAL                | STH                 | total_lt_liabilities     |  -75978           |
| 420079 | TRIDENT REGIONAL MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -3.44937e+08 |
| 420082 | AIKEN REGIONAL MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -2.62123e+08 |
| 420085 | GRAND STRAND REGIONAL MED CTR        | STH                 | total_lt_liabilities     |      -8.1643e+08  |
| 420098 | WACCAMAW COMMUNITY HOSPITAL          | STH                 | total_lt_liabilities     |      -2.21507e+08 |
| 431336 | SANFORD MEDICAL CENTER VERMILLION    | CAH                 | total_lt_liabilities     | -330000           |
| 440003 | SUMNER REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -3.5843e+06  |
| 440006 | SKYLINE MEDICAL CENTER               | STH                 | total_lt_liabilities     |      -2.62593e+08 |
| 440020 | SO TENN REG MED CTR OF PULASKI       | STH                 | total_lt_liabilities     |      -3.50528e+07 |
| 440058 | SOUTHERN TENNESSEE MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.7726e+08  |
| 440059 | COOKEVILLE REGIONAL MEDICAL CENTER   | STH                 | total_lt_liabilities     |      -5.25291e+07 |
| 440068 | ATHENS REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -2.08152e+08 |
| 440150 | SUMMIT MEDICAL CENTER                | STH                 | total_lt_liabilities     |      -9.89402e+08 |
| 440156 | PARKRIDGE MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -8.61265e+08 |
| 440161 | TRISTAR CENTENNIAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.56039e+09 |
| 440175 | SOUTHERN TN LAWRENCEBURG HOSPITAL    | STH                 | total_lt_liabilities     |      -7.771e+07   |
| 440187 | LIVINGSTON REGIONAL HOSPITAL         | STH                 | total_lt_liabilities     |      -3.64823e+07 |
| 440194 | TRISTAR HENDERSONVILLE MEDICAL CENTE | STH                 | total_lt_liabilities     |      -3.0091e+08  |
| 440197 | SOUTHERN HILLS MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -4.17307e+07 |
| 440227 | TRISTAR STONECREST MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -4.1751e+08  |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | total_lt_liabilities     |      -2.24663e+07 |
| 444029 | PINEWOOD SPRINGS                     | PH                  | total_lt_liabilities     | -769201           |
| 450051 | METHODIST DALLAS MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -8.04881e+08 |
| 450083 | UT HEALTH EAST TEXAS TYLER           | STH                 | total_lt_liabilities     |      -8.13567e+07 |
| 450087 | MEDICAL CITY NORTH HILLS             | STH                 | total_lt_liabilities     |      -1.87367e+08 |
| 450092 | FORT DUNCAN MEDICAL CENTER           | STH                 | total_lt_liabilities     |      -2.1702e+08  |
| 450097 | HCA HOUSTON HEALTHCARE SOUTHEAST     | STH                 | total_lt_liabilities     |      -2.96116e+08 |
| 450107 | LAS PALMAS MEDICAL CENTER            | STH                 | total_lt_liabilities     |      -3.31928e+09 |
| 450119 | SOUTH TEXAS HEALTH SYSTEM            | STH                 | total_lt_liabilities     |      -3.79073e+08 |
| 450163 | CHRISTUS SPOHN KLEBERG MEMORIAL HOSP | STH                 | total_lt_liabilities     |      -1.8763e+06  |
| 450194 | UT HEALTH EAST TEXAS JACKSONVILLE    | STH                 | total_lt_liabilities     |      -1.15759e+07 |
| 450203 | MEDICAL CITY WEATHERFORD             | STH                 | total_lt_liabilities     |      -1.90747e+07 |
| 450209 | NORTHWEST TEXAS HOSPITAL             | STH                 | total_lt_liabilities     |      -2.92188e+07 |
| 450210 | UT HEALTH EAST TEXAS CARTHAGE HOSPIT | STH                 | total_lt_liabilities     |      -1.15486e+07 |
| 450222 | CONROE REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -3.92207e+08 |
| 450237 | SANTA ROSA HEALTHCARE                | STH                 | total_lt_liabilities     |      -1.31113e+07 |
| 450324 | TEXOMA MEDICAL CENTER                | STH                 | total_lt_liabilities     |      -1.25788e+08 |
| 450388 | METHODIST HOSPITAL                   | STH                 | total_lt_liabilities     |      -4.47532e+09 |
| 450389 | UT HEATH ATHENS                      | STH                 | total_lt_liabilities     |      -1.00544e+08 |
| 450400 | PARKVIEW REGIONAL HOSPITAL           | STH                 | total_lt_liabilities     |      -1.11981e+07 |
| 450431 | ST DAVIDS MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -2.54071e+09 |
| 450475 | UT HEALTH EAST TEXAS HENDERSON HOSPI | STH                 | total_lt_liabilities     |      -8.74023e+07 |
| 450518 | THE MEDICAL CTR OF SOUTHEAST TEXAS   | STH                 | total_lt_liabilities     |      -2.81985e+07 |
| 450537 | METHODIST RICHARDSON MEDICAL CENTER  | STH                 | total_lt_liabilities     |      -6.92049e+08 |
| 450617 | CLEAR LAKE REG MED CTR               | STH                 | total_lt_liabilities     |      -1.85098e+09 |
| 450643 | DOCTORS HOSPITAL OF LAREDO           | STH                 | total_lt_liabilities     |      -7.57746e+07 |
| 450647 | MEDICAL CITY DALLAS                  | STH                 | total_lt_liabilities     |      -5.37484e+09 |
| 450651 | MEDICAL CITY PLANO                   | STH                 | total_lt_liabilities     |      -2.27386e+09 |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -2.01006e+06 |
| 450662 | VALLEY REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -7.09959e+08 |
| 450672 | MEDICAL CITY FORT WORTH              | STH                 | total_lt_liabilities     |      -4.02298e+08 |
| 450674 | WOMANS HOSPITAL OF TEXAS             | STH                 | total_lt_liabilities     |      -2.90743e+09 |
| 450711 | RIO GRANDE REGIONAL HOSPITAL         | STH                 | total_lt_liabilities     |      -8.69008e+08 |
| 450713 | SOUTH AUSTIN MEDICAL CENTER          | STH                 | total_lt_liabilities     |      -9.89429e+08 |
| 450718 | ROUND ROCK MEDICAL CENTER            | STH                 | total_lt_liabilities     |      -5.96839e+08 |
| 450723 | METHODIST CHARLTON MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -2.23245e+08 |
| 450747 | PALESTINE REGIONAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.81477e+08 |
| 450775 | HCA HOUSTON HEALTHCARE KINGWOOD      | STH                 | total_lt_liabilities     |      -1.13571e+07 |
| 450788 | CORPUS CHRISTI MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -7.83669e+08 |
| 450809 | NORTH AUSTIN MEDICAL CENTER          | STH                 | total_lt_liabilities     |      -1.58628e+09 |
| 450828 | CHRISTUS SPOHN ALICE                 | STH                 | total_lt_liabilities     |      -6.3304e+06  |
| 450872 | USMD HOSPITAL OF ARLINGTON           | STH                 | total_lt_liabilities     | -976507           |
| 451367 | UT HEALTH EAST TEXAS PITTSBURG       | CAH                 | total_lt_liabilities     |      -3.05837e+07 |
| 451380 | UT HEALTH EAST TEXAS QUITMAN HOSPITA | CAH                 | total_lt_liabilities     |      -1.61331e+07 |
| 451382 | COMANCHE COUNTY MEDICAL CENTER       | CAH                 | total_lt_liabilities     |      -2.02886e+06 |
| 452034 | CORNERSTONE SPECIALTY ROUND ROCK     | LTCH                | total_lt_liabilities     |      -1.47048e+06 |
| 452079 | KINDRED HOSPITAL EL PASO             | LTCH                | total_lt_liabilities     |      -3.55793e+06 |
| 452095 | SOLARA SPECIALTY MCALLEN             | LTCH                | total_lt_liabilities     |      -6.50257e+06 |
| 453072 | UT HEALTH EAST TEXAS REHAB HOSPITAL  | RH                  | total_lt_liabilities     |      -9.2297e+06  |
| 454018 | RED RIVER HOSPITAL                   | PH                  | total_lt_liabilities     |      -3.98113e+07 |
| 454060 | LAUREL RIDGE HOSPITAL                | PH                  | total_lt_liabilities     |      -1.58579e+08 |
| 454114 | CEDAR CREST HOSPITAL                 | PH                  | total_lt_liabilities     |      -3.5806e+07  |
| 460005 | OGDEN REGIONAL MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -7.06901e+08 |
| 460011 | CASTLEVIEW HOSPITAL                  | STH                 | total_lt_liabilities     |      -4.37391e+08 |
| 460013 | MOUNTAIN VIEW HOSPITAL               | STH                 | total_lt_liabilities     |      -1.41712e+08 |
| 460017 | BRIGHAM CITY COMMUNITY HOSPITAL      | STH                 | total_lt_liabilities     |      -1.16507e+08 |
| 460030 | ASHLEY REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -2.61748e+08 |
| 460042 | AM1  LAKEVIEW HOSPITAL               | STH                 | total_lt_liabilities     |      -2.76987e+08 |
| 460047 | ST MARKS HOSPITAL                    | STH                 | total_lt_liabilities     |      -1.1566e+09  |
| 460052 | TIMPANOGOS REGIONAL HOSPITAL         | STH                 | total_lt_liabilities     |      -3.15058e+08 |
| 460060 | LONE PEAK HOSPITAL                   | STH                 | total_lt_liabilities     |      -5.81781e+07 |
| 461305 | MILFORD  MEMORIAL HOSPITAL           | CAH                 | total_lt_liabilities     | -447396           |
| 490020 | TRICITIES HOSPITAL                   | STH                 | total_lt_liabilities     |      -1.68446e+08 |
| 490023 | FAUQUIER HOSPITAL                    | STH                 | total_lt_liabilities     |      -1.63914e+06 |
| 490048 | LEWIS GALE MEDICAL CENTER            | STH                 | total_lt_liabilities     |      -1.10553e+09 |
| 490060 | CLINCH VALLEY MEDICAL CENTER         | STH                 | total_lt_liabilities     |      -3.97317e+07 |
| 490075 | DANVILLE REGIONAL MEDICAL CENTER     | STH                 | total_lt_liabilities     |      -1.4836e+08  |
| 490107 | RESTON HOSPITAL                      | STH                 | total_lt_liabilities     |      -9.75608e+08 |
| 490110 | LEWISGALE HOSPITAL - MONTGOMERY      | STH                 | total_lt_liabilities     |      -3.53913e+08 |
| 490111 | WYTHE COUNTY COMMUNITY HOSPITAL      | STH                 | total_lt_liabilities     |      -3.26701e+07 |
| 490112 | CJW MEDICAL CENTER                   | STH                 | total_lt_liabilities     |      -1.77472e+09 |
| 490117 | CARILION TAZEWELL COMMUNITY HOSPITAL | STH                 | total_lt_liabilities     | -210606           |
| 490118 | HENRICO DOCTORS HOSPITAL             | STH                 | total_lt_liabilities     |      -1.80328e+09 |
| 490126 | LEWISGALEHOSPITAL - ALLEGHANY        | STH                 | total_lt_liabilities     |      -1.17071e+08 |
| 490144 | UVA HEALTH HAYMARKET MEDICAL CENTER  | STH                 | total_lt_liabilities     |      -3.42949e+06 |
| 494023 | DOMINION HOSPITAL                    | PH                  | total_lt_liabilities     |      -9.87532e+07 |
| 500044 | DEACONESS MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -1.62668e+08 |
| 500079 | GOOD SAMARITAN HOSPITAL              | STH                 | total_lt_liabilities     |      -9.23032e+08 |
| 500119 | VALLEY HOSPITAL & MEDICAL CENTER     | STH                 | total_lt_liabilities     |      -1.15796e+08 |
| 500129 | TACOMA GENERAL ALLENMORE HOSPITAL    | STH                 | total_lt_liabilities     |      -2.54326e+09 |
| 500154 | MULTICARE COVINGTON MEDICAL CENTER   | STH                 | total_lt_liabilities     |      -9.4522e+06  |
| 501335 | ENUMCLAW REGIONAL HOSPITAL DBA SEH   | CAH                 | total_lt_liabilities     |      -2.01833e+06 |
| 503301 | MARY BRIDGE CHILDRENS HOSP & HLT CT  | CH                  | total_lt_liabilities     |      -1.02852e+09 |
| 510048 | LOGAN REGIONAL MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -1.70857e+08 |
| 510070 | RALEIGH GENERAL HOSPITAL             | STH                 | total_lt_liabilities     |      -1.29535e+08 |
| 520028 | MONROE CLINIC                        | STH                 | total_lt_liabilities     |      -4.33636e+08 |
| 520045 | THEDACARE REGIONAL MEDICAL CENTER -  | STH                 | total_lt_liabilities     | -800616           |
| 520045 | THEDACARE REGIONAL MEDICAL CENTER -  | STH                 | total_lt_liabilities     | -380353           |
| 520057 | ST. CLARE HOSPITAL                   | STH                 | total_lt_liabilities     |      -2.18288e+08 |
| 520083 | ST. MARYS HOSPITAL                   | STH                 | total_lt_liabilities     |      -1.74634e+09 |
| 520088 | SSM HEALTH ST. AGNES HOSPITAL        | STH                 | total_lt_liabilities     |      -4.92855e+08 |
| 520103 | COMMUNITY MEMORIAL HOSPITAL          | STH                 | total_lt_liabilities     |      -6.06722e+06 |
| 520116 | WATERTOWN REGIONAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.87977e+07 |
| 520206 | AURORA MEDICAL CENTER - SUMMIT       | STH                 | total_lt_liabilities     |  -10441           |
| 520208 | ST. MARYS JANESVILLE HOSPITAL        | STH                 | total_lt_liabilities     |      -1.81071e+09 |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | total_lt_liabilities     |  -37837           |
| 521326 | THEDACARE MEDICAL CENTER-NEW LONDON  | CAH                 | total_lt_liabilities     |  -67650           |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | total_lt_liabilities     |  -53450           |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | total_lt_liabilities     |   -3902           |
| 524002 | WINNEBAGO MENTAL HEALTH INSTITUTE    | PH                  | total_lt_liabilities     |      -2.24831e+07 |
| 524014 | BROWN COUNTY COMMUNITY TREATMENT CTR | PH                  | total_lt_liabilities     |      -7.34685e+06 |
| 530008 | SAGE WEST HEALTH CARE                | STH                 | total_lt_liabilities     |      -2.26941e+08 |
| 533027 | ELKHORN VALLEY REHABILITATION HOSPIT | RH                  | total_lt_liabilities     |      -1.17938e+07 |
| 670023 | METHODIST MANSFIELD MEDICAL CENTER   | STH                 | total_lt_liabilities     |      -8.71911e+08 |
| 670055 | METHODIST STONE OAK HOSPITAL         | STH                 | total_lt_liabilities     |      -5.02426e+08 |
| 670103 | MEDICAL CITY ALLIANCE                | STH                 | total_lt_liabilities     |      -4.69617e+07 |
| 673027 | CENTRAL TEXAS REHABILITATION HOSPITA | RH                  | total_lt_liabilities     | -964146           |
| 713026 | BOGALUSA REHABILITATION HOSPITAL     | RH                  | total_lt_liabilities     |  -84656           |
| 020017 | ALASKA REGIONAL HOSPITAL             | STH                 | unsecured_loans          |      -1.00936e+09 |
| 050022 | RIVERSIDE COMMUNITY HOSPITAL         | STH                 | unsecured_loans          |      -1.34152e+09 |
| 050112 | SANTA MONICA UCLA MEDICAL CENTER     | STH                 | unsecured_loans          |      -3.59e+07    |
| 050380 | GOOD SAMARITAN HOSPITAL              | STH                 | unsecured_loans          |      -1.01778e+09 |
| 050481 | WEST HILLS HOSPITAL                  | STH                 | unsecured_loans          |      -5.2131e+08  |
| 050549 | LOS ROBLES HOSPITAL AND MEDICAL CTN. | STH                 | unsecured_loans          |      -5.42547e+08 |
| 050701 | SOUTHWEST HEALTHCARE SYSTEM          | STH                 | unsecured_loans          |      -1.38223e+08 |
| 050775 | TEMECULA VALLEY HOSPITAL             | STH                 | unsecured_loans          |      -4.30817e+07 |
| 060014 | PRESBYTERIAN ST. LUKES MEDICAL CENT  | STH                 | unsecured_loans          |      -7.38818e+07 |
| 060034 | SWEDISH MEDICAL CENTER               | STH                 | unsecured_loans          |      -1.20164e+08 |
| 060065 | HCA HEALTHONE MOUNTAIN RIDGE         | STH                 | unsecured_loans          |      -1.14634e+07 |
| 060100 | THE MEDICAL CENTER OF AURORA         | STH                 | unsecured_loans          |      -5.74634e+07 |
| 060112 | SKY RIDGE MEDICAL CENTER             | STH                 | unsecured_loans          |      -5.15766e+07 |
| 063027 | SPALDING REHAB HOSPITAL              | RH                  | unsecured_loans          |      -1.29644e+08 |
| 090001 | GEORGE WASHINGTON UNIV HOSPITAL      | STH                 | unsecured_loans          |      -3.25857e+08 |
| 100080 | HCA FLORIDA JFK HOSPITAL             | STH                 | unsecured_loans          |      -3.36129e+08 |
| 100110 | OSCEOLA REGIONAL MEDICAL CENTER      | STH                 | unsecured_loans          |      -9.1846e+08  |
| 100131 | HCA FLORIDA AVENTURA HOSPITAL        | STH                 | unsecured_loans          |      -1.31201e+09 |
| 100156 | HCA FLORIDA LAKE CITY HOSPITAL       | STH                 | unsecured_loans          |      -1.751e+08   |
| 100161 | HCA FLORIDA LAKE MONROE HOSPITAL     | STH                 | unsecured_loans          |      -1.88149e+08 |
| 100166 | HCA FLORIDA SARASOTA DOCTORS HOSPITA | STH                 | unsecured_loans          |      -2.66531e+08 |
| 100167 | HCA FLORIDA MERCY HOSPITAL           | STH                 | unsecured_loans          |      -2.39411e+07 |
| 100179 | HCA FL MEMORIAL HOSP. JACKSONVILLE   | STH                 | unsecured_loans          |      -1.52631e+09 |
| 100180 | ST. PETERSBURG GENERAL               | STH                 | unsecured_loans          |      -2.28687e+08 |
| 100183 | CORAL GABLES HOSPITAL                | STH                 | unsecured_loans          |      -1.49696e+07 |
| 100189 | HCA FLORIDA NORTHWEST HOSPITAL       | STH                 | unsecured_loans          |      -3.59735e+08 |
| 100204 | HCA FLORIDA NORTH FLORIDA HOSP       | STH                 | unsecured_loans          |      -9.25968e+08 |
| 100212 | HCA FLORIDA OCALA HOSPITAL           | STH                 | unsecured_loans          |      -7.53553e+08 |
| 100213 | HCA FLORIDA BLAKE HOSPITAL           | STH                 | unsecured_loans          |      -4.90801e+08 |
| 100223 | HCA FL FT WALTON-DESTIN HOSP         | STH                 | unsecured_loans          |      -7.73301e+08 |
| 100224 | HCA FLORIDA WOODMONT HOSPITAL        | STH                 | unsecured_loans          |      -4.98179e+08 |
| 100226 | HCA FLORIDA ORANGE PARK HOSPITAL     | STH                 | unsecured_loans          |      -5.05605e+08 |
| 100228 | HCA FLORIDA WESTSIDE HOSPITAL        | STH                 | unsecured_loans          |      -9.5448e+08  |
| 100231 | WEST FLORIDA HOSPITAL                | STH                 | unsecured_loans          |      -6.67348e+08 |
| 100232 | HCA FLORIDA PUTNAM HOSPITAL          | STH                 | unsecured_loans          |      -1.53742e+07 |
| 100236 | HCA FL FAWCETT HOSPITAL              | STH                 | unsecured_loans          |      -6.91306e+07 |
| 100238 | HCA FLORIDA NORTHSIDE HOSPITAL       | STH                 | unsecured_loans          |      -1.58221e+08 |
| 100242 | HCA FLORIDA GULF COAST HOSPITAL      | STH                 | unsecured_loans          |      -3.74329e+08 |
| 100243 | HCA FLORIDA BRANDON HOSPITAL         | STH                 | unsecured_loans          |      -1.77165e+09 |
| 100246 | HCA FL LAWNWOOD HOSPITAL             | STH                 | unsecured_loans          |      -6.90988e+08 |
| 100252 | RAULERSON HOSPITAL                   | STH                 | unsecured_loans          |      -3.80691e+08 |
| 100254 | HCA FLORIDA CAPITAL HOSPITAL         | STH                 | unsecured_loans          |      -6.97185e+08 |
| 100256 | HCA FLORIDA BAYONET POINT HOSPITAL   | STH                 | unsecured_loans          |      -9.36803e+08 |
| 100260 | HCA FLORIDA ST. LUCIE HOSPITAL       | STH                 | unsecured_loans          |      -9.97855e+08 |
| 100264 | HCA FLORIDA OAK HILL HOSPITAL        | STH                 | unsecured_loans          |      -7.64095e+08 |
| 100267 | ENGLEWOOD COMMUNITY HOSPITAL         | STH                 | unsecured_loans          |      -4.11774e+07 |
| 100269 | HCA FLORIDA PALMS WEST HOSPITAL      | STH                 | unsecured_loans          |      -6.05365e+08 |
| 100299 | LAKEWOOD RANCH MEDICAL CENTER        | STH                 | unsecured_loans          |      -5.11839e+07 |
| 100320 | HCA FLORIDA POINCIANA HOSPITAL       | STH                 | unsecured_loans          |      -4.50384e+07 |
| 100350 | UCF LAKE NONA HOSPITAL               | STH                 | unsecured_loans          |      -5.28876e+07 |
| 110125 | FAIRVIEW PARK HOSPITAL               | STH                 | unsecured_loans          |      -1.64785e+08 |
| 110177 | DOCTORS HOSPITAL OF AUGUSTA          | STH                 | unsecured_loans          |      -8.96836e+08 |
| 130014 | WEST VALLEY MEDICAL CENTER           | STH                 | unsecured_loans          |      -1.98004e+08 |
| 130018 | EASTERN IDAHO REGIONAL MEDICAL CENTE | STH                 | unsecured_loans          |      -1.23173e+09 |
| 150046 | TERRE HAUTE REGIONAL                 | STH                 | unsecured_loans          |      -3.77307e+08 |
| 170123 | WESLEY MEDICAL CENTER                | STH                 | unsecured_loans          |      -1.07317e+09 |
| 170176 | OVERLAND PARK REGIONAL MED CTR       | STH                 | unsecured_loans          |      -7.98781e+08 |
| 170182 | AM 1 MENORAH MEDICAL CENTER          | STH                 | unsecured_loans          |      -6.35535e+07 |
| 180124 | GREENVIEW REGIONAL HOSPITAL          | STH                 | unsecured_loans          |      -9.24943e+07 |
| 180127 | FRANKFORT REGIONAL MEDICAL CENTER    | STH                 | unsecured_loans          |      -2.21501e+08 |
| 180132 | LAKE CUMBERLAND REGIONAL HOSP        | STH                 | unsecured_loans          |   -4406           |
| 190026 | RAPIDES REGIONAL MEDICAL CENTER AM1  | STH                 | unsecured_loans          |      -7.17999e+08 |
| 190160 | GLENWOOD REGIONAL MEDICAL CENTER     | STH                 | unsecured_loans          |      -5.92302e+06 |
| 260095 | CENTERPOINT MEDICAL CENTER           | STH                 | unsecured_loans          |      -2.11521e+08 |
| 260105 | SSM SAINT LOUIS UNIVERSITY HOSPITAL  | STH                 | unsecured_loans          |      -2.17077e+08 |
| 260214 | BELTON REGIONAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -7.69756e+07 |
| 290003 | SUNRISE HOSPITAL AND MEDICAL CENTER  | STH                 | unsecured_loans          |      -1.4128e+08  |
| 290021 | VALLEY HOSPITAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -3.52269e+08 |
| 290039 | MOUNTAIN VIEW HOSPITAL               | STH                 | unsecured_loans          |      -2.34807e+08 |
| 290041 | SUMMERLIN HOSPITAL MEDICAL CENTER    | STH                 | unsecured_loans          |      -1.08101e+09 |
| 290046 | SPRING VALLEY HOSPITAL MEDICAL CNTR  | STH                 | unsecured_loans          |      -4.90455e+08 |
| 290047 | SOUTHERN HILLS HOSPITAL & MEDICAL CT | STH                 | unsecured_loans          |      -5.10163e+07 |
| 290054 | CENTENNIAL HILLS HOSPITAL            | STH                 | unsecured_loans          |      -2.29664e+08 |
| 290057 | HENDERSON HOSPITAL                   | STH                 | unsecured_loans          |      -1.74713e+08 |
| 300017 | PARKLAND MEDICAL CENTER              | STH                 | unsecured_loans          |      -5.40743e+08 |
| 300029 | PORTSMOUTH REGIONAL HOSPITAL         | STH                 | unsecured_loans          |      -1.41862e+09 |
| 340002 | MISSION HOSPITAL                     | STH                 | unsecured_loans          |      -9.98744e+08 |
| 370026 | ST MARYS REGL MEDICAL CENTER         | STH                 | unsecured_loans          |      -2.67339e+07 |
| 370215 | OKLAHOMA HEART HOSPITAL              | STH                 | unsecured_loans          |      -2.2885e+06  |
| 420079 | TRIDENT REGIONAL MEDICAL CENTER      | STH                 | unsecured_loans          |      -3.50081e+08 |
| 420082 | AIKEN REGIONAL MEDICAL CENTER        | STH                 | unsecured_loans          |      -3.09697e+08 |
| 420085 | GRAND STRAND REGIONAL MED CTR        | STH                 | unsecured_loans          |      -8.21472e+08 |
| 440006 | SKYLINE MEDICAL CENTER               | STH                 | unsecured_loans          |      -2.65128e+08 |
| 440150 | SUMMIT MEDICAL CENTER                | STH                 | unsecured_loans          |      -1.00148e+09 |
| 440156 | PARKRIDGE MEDICAL CENTER             | STH                 | unsecured_loans          |      -8.65084e+08 |
| 440161 | TRISTAR CENTENNIAL MEDICAL CENTER    | STH                 | unsecured_loans          |      -1.59003e+09 |
| 440194 | TRISTAR HENDERSONVILLE MEDICAL CENTE | STH                 | unsecured_loans          |      -3.0197e+08  |
| 440197 | SOUTHERN HILLS MEDICAL CENTER        | STH                 | unsecured_loans          |      -4.98331e+07 |
| 440227 | TRISTAR STONECREST MEDICAL CENTER    | STH                 | unsecured_loans          |      -4.2033e+08  |
| 444029 | PINEWOOD SPRINGS                     | PH                  | unsecured_loans          | -769339           |
| 450087 | MEDICAL CITY NORTH HILLS             | STH                 | unsecured_loans          |      -1.91365e+08 |
| 450092 | FORT DUNCAN MEDICAL CENTER           | STH                 | unsecured_loans          |      -2.1702e+08  |
| 450097 | HCA HOUSTON HEALTHCARE SOUTHEAST     | STH                 | unsecured_loans          |      -2.98333e+08 |
| 450107 | LAS PALMAS MEDICAL CENTER            | STH                 | unsecured_loans          |      -3.32333e+09 |
| 450119 | SOUTH TEXAS HEALTH SYSTEM            | STH                 | unsecured_loans          |      -3.79073e+08 |
| 450203 | MEDICAL CITY WEATHERFORD             | STH                 | unsecured_loans          |      -2.14487e+07 |
| 450209 | NORTHWEST TEXAS HOSPITAL             | STH                 | unsecured_loans          |      -2.92188e+07 |
| 450222 | CONROE REGIONAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -4.03553e+08 |
| 450324 | TEXOMA MEDICAL CENTER                | STH                 | unsecured_loans          |      -1.25788e+08 |
| 450388 | METHODIST HOSPITAL                   | STH                 | unsecured_loans          |      -4.50982e+09 |
| 450431 | ST DAVIDS MEDICAL CENTER             | STH                 | unsecured_loans          |      -2.54286e+09 |
| 450617 | CLEAR LAKE REG MED CTR               | STH                 | unsecured_loans          |      -1.85968e+09 |
| 450643 | DOCTORS HOSPITAL OF LAREDO           | STH                 | unsecured_loans          |      -7.57746e+07 |
| 450647 | MEDICAL CITY DALLAS                  | STH                 | unsecured_loans          |      -5.40005e+09 |
| 450651 | MEDICAL CITY PLANO                   | STH                 | unsecured_loans          |      -2.28373e+09 |
| 450662 | VALLEY REGIONAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -7.10919e+08 |
| 450672 | MEDICAL CITY FORT WORTH              | STH                 | unsecured_loans          |      -4.05067e+08 |
| 450674 | WOMANS HOSPITAL OF TEXAS             | STH                 | unsecured_loans          |      -2.91752e+09 |
| 450711 | RIO GRANDE REGIONAL HOSPITAL         | STH                 | unsecured_loans          |      -8.77595e+08 |
| 450713 | SOUTH AUSTIN MEDICAL CENTER          | STH                 | unsecured_loans          |      -9.94988e+08 |
| 450718 | ROUND ROCK MEDICAL CENTER            | STH                 | unsecured_loans          |      -5.99492e+08 |
| 450775 | HCA HOUSTON HEALTHCARE KINGWOOD      | STH                 | unsecured_loans          |      -4.48177e+07 |
| 450788 | CORPUS CHRISTI MEDICAL CENTER        | STH                 | unsecured_loans          |      -7.84691e+08 |
| 450804 | TEXAS ORTHOPEDIC HOSPITA             | STH                 | unsecured_loans          |      -4.2556e+07  |
| 450809 | NORTH AUSTIN MEDICAL CENTER          | STH                 | unsecured_loans          |      -1.58995e+09 |
| 451311 | SWEENY COMMUNITY HOSPITAL            | CAH                 | unsecured_loans          |  -49108           |
| 460005 | OGDEN REGIONAL MEDICAL CENTER        | STH                 | unsecured_loans          |      -7.3292e+08  |
| 460013 | MOUNTAIN VIEW HOSPITAL               | STH                 | unsecured_loans          |      -1.41782e+08 |
| 460017 | BRIGHAM CITY COMMUNITY HOSPITAL      | STH                 | unsecured_loans          |      -1.16548e+08 |
| 460042 | AM1  LAKEVIEW HOSPITAL               | STH                 | unsecured_loans          |      -2.91946e+08 |
| 460047 | ST MARKS HOSPITAL                    | STH                 | unsecured_loans          |      -1.1679e+09  |
| 460052 | TIMPANOGOS REGIONAL HOSPITAL         | STH                 | unsecured_loans          |      -3.20227e+08 |
| 460060 | LONE PEAK HOSPITAL                   | STH                 | unsecured_loans          |      -6.36685e+07 |
| 490020 | TRICITIES HOSPITAL                   | STH                 | unsecured_loans          |      -1.68809e+08 |
| 490048 | LEWIS GALE MEDICAL CENTER            | STH                 | unsecured_loans          |      -1.10654e+09 |
| 490107 | RESTON HOSPITAL                      | STH                 | unsecured_loans          |      -9.80387e+08 |
| 490110 | LEWISGALE HOSPITAL - MONTGOMERY      | STH                 | unsecured_loans          |      -3.58405e+08 |
| 490112 | CJW MEDICAL CENTER                   | STH                 | unsecured_loans          |      -1.77927e+09 |
| 490118 | HENRICO DOCTORS HOSPITAL             | STH                 | unsecured_loans          |      -1.81015e+09 |
| 490126 | LEWISGALEHOSPITAL - ALLEGHANY        | STH                 | unsecured_loans          |      -1.17121e+08 |
| 494023 | DOMINION HOSPITAL                    | PH                  | unsecured_loans          |      -9.89386e+07 |
| 670055 | METHODIST STONE OAK HOSPITAL         | STH                 | unsecured_loans          |      -5.10262e+08 |
| 670071 | TEXAS HEALTH HEART & VASCULAR HOSP   | STH                 | unsecured_loans          | -842155           |
| 670103 | MEDICAL CITY ALLIANCE                | STH                 | unsecured_loans          |      -9.15373e+07 |

## Failed consistency checks (1676)



|    ccn | hospital_name                        | ccn_facility_type   | check                                     |
|-------:|:-------------------------------------|:--------------------|:------------------------------------------|
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | balance sheet does not balance            |
| 370245 | CLINTON REGIONAL HOSPITAL            | STH                 | balance sheet does not balance            |
| 130025 | MADISON MEMORIAL HOSPITAL            | STH                 | balance sheet does not balance            |
| 021312 | SAMUEL SIMMONDS MEMORIAL HOSPITAL    | CAH                 | balance sheet does not balance            |
| 111303 | JASPER MEMORIAL HOSPITAL             | CAH                 | balance sheet does not balance            |
| 021305 | WRANGELL MEDICAL CENTER              | CAH                 | balance sheet does not balance            |
| 451325 | CONCHO COUNTY HOSPITAL               | CAH                 | balance sheet does not balance            |
| 251307 | NOXUBEE COUNTY HOSPITAL              | CAH                 | balance sheet does not balance            |
| 250009 | MAGNOLIA HOSPITAL                    | STH                 | balance sheet does not balance            |
| 420108 | UNION MEDICAL CENTER                 | STH                 | balance sheet does not balance            |
| 521333 | BLACK RIVER MEMORIAL HOSPITAL        | CAH                 | balance sheet does not balance            |
| 140124 | JOHN H. STROGER JR. HOSP OF COOK CTY | STH                 | balance sheet does not balance            |
| 140300 | PROVIDENT HOSPITAL                   | STH                 | balance sheet does not balance            |
| 171384 | NEWMAN REGIONAL HEALTH               | CAH                 | balance sheet does not balance            |
| 031302 | NORTHERN COCHISE COMMUNITY HOSPITAL  | CAH                 | balance sheet does not balance            |
| 501307 | ODESSA MEMORIAL HOSPITAL             | CAH                 | balance sheet does not balance            |
| 061325 | PIONEERS MEDICAL CENTER              | CAH                 | balance sheet does not balance            |
| 190308 | ST. BERNARD PARISH HOSPITAL          | STH                 | balance sheet does not balance            |
| 061343 | KEEFE MEMORIAL HOSPITAL              | CAH                 | balance sheet does not balance            |
| 150024 | ESKENAZI HEALTH                      | STH                 | balance sheet does not balance            |
| 451339 | THROCKMORTON COUNTY HOSPITAL         | CAH                 | balance sheet does not balance            |
| 171364 | OSBORNE COUNTY MEMORIAL HOSPITAL     | CAH                 | balance sheet does not balance            |
| 310083 | EAST ORANGE GENERAL HOSPITAL         | STH                 | balance sheet does not balance            |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | balance sheet does not balance            |
| 310058 | BERGEN NEW BRIDGE MEDICAL CENTER     | STH                 | balance sheet does not balance            |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 | balance sheet does not balance            |
| 524014 | BROWN COUNTY COMMUNITY TREATMENT CTR | PH                  | balance sheet does not balance            |
| 111302 | BLECKLEY MEMORIAL HOSPITAL           | CAH                 | balance sheet does not balance            |
| 141303 | WARNER HOSPITAL AND HEALTH SERVICES  | CAH                 | balance sheet does not balance            |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | balance sheet does not balance            |
| 161318 | VETERANS MEMORIAL HOSPITAL           | CAH                 | balance sheet does not balance            |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | balance sheet does not balance            |
| 271309 | PRAIRIE COMMUNITY HOSPITAL           | CAH                 | balance sheet does not balance            |
| 321308 | CIBOLA GENERAL HOSPITAL              | CAH                 | balance sheet does not balance            |
| 441306 | ERLANGER BLEDSOE HOSPITAL            | CAH                 | balance sheet does not balance            |
| 041320 | LITTLE RIVER MEMORIAL                | CAH                 | balance sheet does not balance            |
| 531315 | SOUTH LINCOLN HOSPITAL DISTRICT      | CAH                 | balance sheet does not balance            |
| 490144 | UVA HEALTH HAYMARKET MEDICAL CENTER  | STH                 | balance sheet does not balance            |
| 231301 | KALKASKA MEMORIAL HEALTH CENTER      | CAH                 | balance sheet does not balance            |
| 420004 | MEDICAL UNIVERSITY OF SOUTH CAROLINA | STH                 | balance sheet does not balance            |
| 420026 | MUSC HEALTH COLUMBIA MEDICAL CENTER  | STH                 | balance sheet does not balance            |
| 420048 | MUSC HEALTH KERSHAW MEDICAL CENTER   | STH                 | balance sheet does not balance            |
| 420091 | MUSC HEALTH FLORENCE MEDICAL CENTER  | STH                 | balance sheet does not balance            |
| 020008 | BARTLETT REGIONAL HOSPITAL           | STH                 | balance sheet does not balance            |
| 051326 | PLUMAS DISTRICT HOSPITAL CAH         | CAH                 | balance sheet does not balance            |
| 500064 | HARBORVIEW MEDICAL CENTER            | STH                 | balance sheet does not balance            |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | balance sheet does not balance            |
| 050113 | SAN MATEO MEDICAL CENTER             | STH                 | balance sheet does not balance            |
| 050262 | RONALD REAGAN UCLA                   | STH                 | balance sheet does not balance            |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | balance sheet does not balance            |
| 050551 | UCI HEALTH - LOS ALAMITOS            | STH                 | balance sheet does not balance            |
| 420019 | MUSC HEALTH CHESTER MEDICAL CENTER   | STH                 | balance sheet does not balance            |
| 460009 | U OF U HOSPITALS & CLINICS           | STH                 | balance sheet does not balance            |
| 054144 | LANGLEY PORTER PSYCHIATRIC HOSPITAL  | PH                  | balance sheet does not balance            |
| 064001 | CO MENTAL HEALTH INSTITUTE - PUEBLO  | PH                  | balance sheet does not balance            |
| 371337 | EASTERN OKLAHOMA MEDICAL CENTER      | CAH                 | balance sheet does not balance            |
| 381307 | HARNEY DISTRICT HOSPITAL             | CAH                 | balance sheet does not balance            |
| 420036 | MUSC HEALTH LANCASTER MEDICAL CENTER | STH                 | balance sheet does not balance            |
| 050090 | SONOMA VALLEY HEALTH CARE DISTRICT   | STH                 | balance sheet does not balance            |
| 260141 | UNIV OF MISSOURI HEALTH CARE         | STH                 | balance sheet does not balance            |
| 050292 | RIVERSIDE UNIVERSITY HEALTH SYSTEM   | STH                 | balance sheet does not balance            |
| 064003 | COLORADO MENTAL HEALTH INST-FT LOGAN | PH                  | balance sheet does not balance            |
| 030022 | VALLEYWISE HEALTH MEDICAL CENTER     | STH                 | balance sheet does not balance            |
| 450641 | NOCONA GENERAL HOSPITAL              | STH                 | balance sheet does not balance            |
| 050581 | UCI  HEALTH - LAKEWOOD               | STH                 | balance sheet does not balance            |
| 261333 | PIKE COUNTY MEMORIAL HOSPITAL        | CAH                 | balance sheet does not balance            |
| 314011 | UNIVERSITY BEHAVIORAL HEALTHCARE     | PH                  | balance sheet does not balance            |
| 370078 | OSU MEDICAL CENTER                   | STH                 | balance sheet does not balance            |
| 260061 | NEVADA REGIONAL MEDICAL CENTER       | STH                 | balance sheet does not balance            |
| 403301 | UNIVERSITY PEDIATRIC HOSPITAL        | CH                  | balance sheet does not balance            |
| 150037 | HANCOCK REGIONAL HOSPITAL            | STH                 | balance sheet does not balance            |
| 524008 | MENDOTA MENTAL HEALTH INSTITUTE      | PH                  | balance sheet does not balance            |
| 524002 | WINNEBAGO MENTAL HEALTH INSTITUTE    | PH                  | balance sheet does not balance            |
| 331323 | WYOMING COUNTY COMMUNITY HOSPITAL    | CAH                 | balance sheet does not balance            |
| 420117 | MEDICAL UNIVERSITY HOSPITAL AUTHORIT | STH                 | balance sheet does not balance            |
| 111326 | SGMC  LANIER CAMPUS                  | CAH                 | balance sheet does not balance            |
| 330008 | WYOMING COUNTY COMMUNITY HOSPITAL    | STH                 | balance sheet does not balance            |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | balance sheet does not balance            |
| 010114 | UAB MEDICAL WEST                     | STH                 | balance sheet does not balance            |
| 440002 | JACKSON-MADISON COUNTY GENERAL HOSP  | STH                 | balance sheet does not balance            |
| 440059 | COOKEVILLE REGIONAL MEDICAL CENTER   | STH                 | balance sheet does not balance            |
| 014007 | BRYCE HOSPITAL                       | PH                  | balance sheet does not balance            |
| 010078 | NORTHEAST ALABAMA REGIONAL MED CTR   | STH                 | balance sheet does not balance            |
| 420055 | MUSC HEALTH MARION  MEDICAL CENTER   | STH                 | balance sheet does not balance            |
| 520098 | UNIVERSITY OF WI HOSPITALS & CLINICS | STH                 | balance sheet does not balance            |
| 100281 | MEMORIAL HOSPITAL WEST               | STH                 | balance sheet does not balance            |
| 100285 | MEMORIAL HOSPITAL MIRAMAR            | STH                 | balance sheet does not balance            |
| 050855 | KFH - SAN MARCOS                     | STH                 | no balance sheet reported                 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | no balance sheet reported                 |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | no balance sheet reported                 |
| 429801 | PH TRANSPLANT CENTER                 | TC                  | no balance sheet reported                 |
| 364053 | HIGHLAND SPRINGS                     | PH                  | no balance sheet reported                 |
| 104078 | SUNCOAST BEHAVIORAL HEALTH CENTER    | PH                  | no balance sheet reported                 |
| 014014 | BAYPOINTE BEHAVIORAL HEALTH          | PH                  | no balance sheet reported                 |
| 031307 | PARKER INDIAN HEALTH CENTER          | CAH                 | no balance sheet reported                 |
| 031308 | HU HU KAM MEMORIAL HOSPITAL          | CAH                 | no balance sheet reported                 |
| 021309 | KANAKANAK HOSPITAL                   | CAH                 | no balance sheet reported                 |
| 030138 | WESTERN REGIONAL MEDICAL CENTER      | STH                 | no balance sheet reported                 |
| 444023 | OAK HILLS BEHAVIORAL CENTER          | PH                  | no balance sheet reported                 |
| 514011 | HIGHLAND CLARKSBURG HOSPITAL         | PH                  | no balance sheet reported                 |
| 374012 | BROOKHAVEN MEADOWBROOK HOSPITAL      | PH                  | no balance sheet reported                 |
| 031305 | HOPI HEALTH CENTER                   | CAH                 | no balance sheet reported                 |
| 431383 | PHS HOSPITAL - EAGLE BUTTE           | CAH                 | no balance sheet reported                 |
| 094001 | ST. ELIZABETHS HOSPITAL              | PH                  | no balance sheet reported                 |
| 014015 | BEACON CHILDRENS HOSPITAL            | PH                  | no balance sheet reported                 |
| 021310 | MANIILAQ HEALTH CENTER               | CAH                 | no balance sheet reported                 |
| 453314 | TEXAS SCOTTISH RITE HOSPITAL FOR CRI | CH                  | no balance sheet reported                 |
| 660001 | COMMONWEALTH HEALTH CENTER           | STH                 | no balance sheet reported                 |
| 031320 | SAN CARLOS APACHE HEALTHCARE CORP    | CAH                 | no balance sheet reported                 |
| 241358 | CASS LAKE INDIAN HOSPITAL            | CAH                 | no balance sheet reported                 |
| 271339 | CROW/NORTHERN CHEYENNE INDIAN HOSPIT | CAH                 | no balance sheet reported                 |
| 044021 | WOODRIDGE OF WEST MEMPHIS LLC        | PH                  | no balance sheet reported                 |
| 050581 | UCI  HEALTH - LAKEWOOD               | STH                 | no balance sheet reported                 |
| 053038 | TOTALLY KIDS REHABILITATION HOSPITAL | RH                  | no balance sheet reported                 |
| 134018 | STATE HOSPITAL WEST                  | PH                  | no balance sheet reported                 |
| 370170 | LAWTON INDIAN HOSPITAL               | STH                 | no balance sheet reported                 |
| 414003 | EMMA P. BRADLEY HOSPITAL             | PH                  | no balance sheet reported                 |
| 400134 | SAN JORGE CHILDRENS HOSPITAL INC.    | STH                 | no balance sheet reported                 |
| 374017 | WILLOW CREST HOSPITAL                | PH                  | no balance sheet reported                 |
| 400134 | THE SAN JORGE HOSPITAL INC.          | STH                 | no balance sheet reported                 |
| 454148 | PERIMETER HOSPITAL OF ARLINGTON      | PH                  | no balance sheet reported                 |
| 050510 | KFH - SAN RAFAEL                     | STH                 | no balance sheet reported                 |
| 050512 | KFH - FREMONT                        | STH                 | no balance sheet reported                 |
| 050677 | KFH - WOODLAND HILLS                 | STH                 | no balance sheet reported                 |
| 050855 | KFH - SAN MARCOS                     | STH                 | no balance sheet reported                 |
| 380091 | KAISER SUNNYSIDE MEDICAL CENTER      | STH                 | no balance sheet reported                 |
| 380103 | KAISER WESTSIDE MEDICAL CENTER       | STH                 | no balance sheet reported                 |
| 423300 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | no balance sheet reported                 |
| 454153 | CARRUS BEHAVIORAL HOSPITAL           | PH                  | no balance sheet reported                 |
| 030084 | CHINLE COMPREHENSIVE CARE FACILITY   | STH                 | no balance sheet reported                 |
| 030113 | USPHS HOSPITAL-WHITERIVER            | STH                 | no balance sheet reported                 |
| 050072 | KFH - WALNUT CREEK                   | STH                 | no balance sheet reported                 |
| 050073 | KFH - VALLEJO                        | STH                 | no balance sheet reported                 |
| 050075 | KFH - OAKLAND                        | STH                 | no balance sheet reported                 |
| 050411 | KFH - SOUTH BAY                      | STH                 | no balance sheet reported                 |
| 051990 | SUNLAND HOME FOUNDATION              | RNMHC               | no balance sheet reported                 |
| 280065 | GREAT PLAINS HEALTH                  | STH                 | no balance sheet reported                 |
| 313302 | WEISMAN CHILDRENS REHAB HOSPITAL     | CH                  | no balance sheet reported                 |
| 370171 | CHEROKEE NATION WW HASTINGS HOSPITAL | STH                 | no balance sheet reported                 |
| 430084 | USPHS HOSPITAL - ROSEBUD             | STH                 | no balance sheet reported                 |
| 014006 | MOUNTAIN VIEW HOSPITAL               | PH                  | no balance sheet reported                 |
| 020026 | ALASKA NATIVE MEDICAL CENTER         | STH                 | no balance sheet reported                 |
| 050070 | KFH - SOUTH SAN FRANCISCO            | STH                 | no balance sheet reported                 |
| 050076 | KFH - SAN FRANCISCO                  | STH                 | no balance sheet reported                 |
| 050137 | KFH - PANORAMA CITY                  | STH                 | no balance sheet reported                 |
| 050138 | KFH - LOS ANGELES                    | STH                 | no balance sheet reported                 |
| 050139 | KFH - DOWNEY                         | STH                 | no balance sheet reported                 |
| 050140 | KFH - FONTANA                        | STH                 | no balance sheet reported                 |
| 050425 | KFH - SACRAMENTO                     | STH                 | no balance sheet reported                 |
| 050515 | KFH - SAN DIEGO                      | STH                 | no balance sheet reported                 |
| 050541 | KFH - REDWOOD CITY                   | STH                 | no balance sheet reported                 |
| 050604 | KFH- SAN JOSE                        | STH                 | no balance sheet reported                 |
| 050609 | KFH - OC-ANAHEIM                     | STH                 | no balance sheet reported                 |
| 050674 | KFH - SOUTH SACRAMENTO               | STH                 | no balance sheet reported                 |
| 050686 | KFH - RIVERSIDE                      | STH                 | no balance sheet reported                 |
| 050690 | KFH - SANTA ROSA                     | STH                 | no balance sheet reported                 |
| 050723 | KFH - BALDWIN PARK                   | STH                 | no balance sheet reported                 |
| 050748 | KFH - MANTECA                        | STH                 | no balance sheet reported                 |
| 050760 | KFH - ANTIOCH                        | STH                 | no balance sheet reported                 |
| 050765 | KFH - MORENO VALLEY                  | STH                 | no balance sheet reported                 |
| 050767 | KFH - VACAVILLE                      | STH                 | no balance sheet reported                 |
| 050772 | KFH - ROSEVILLE                      | STH                 | no balance sheet reported                 |
| 050777 | KFH - SAN LEANDRO                    | STH                 | no balance sheet reported                 |
| 100181 | LARKIN COMMUNITY HOSPITAL            | STH                 | no balance sheet reported                 |
| 263304 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | no balance sheet reported                 |
| 314024 | MEADOWVIEW PSYCHIATRIC HOSPITAL      | PH                  | no balance sheet reported                 |
| 320057 | SANTA FE INDIAN HOSPITAL             | STH                 | no balance sheet reported                 |
| 320061 | GALLUP INDIAN MEDICAL CENTER         | STH                 | no balance sheet reported                 |
| 331990 | HIGH RIDGE HOUSE                     | RNMHC               | no balance sheet reported                 |
| 340156 | CHEROKEE INDIAN HOSPITAL AUTHORITY   | STH                 | no balance sheet reported                 |
| 370173 | CLAREMORE INDIAN HOSPITAL            | STH                 | no balance sheet reported                 |
| 370180 | CHICKASAW NATION MEDICAL CENTER      | STH                 | no balance sheet reported                 |
| 380047 | ST CHARLES MEDICAL CENTER            | STH                 | no balance sheet reported                 |
| 381313 | ST. CHARLES MED CTR - PRINEVILLE     | CAH                 | no balance sheet reported                 |
| 381324 | ST CHARLES MADRAS                    | CAH                 | no balance sheet reported                 |
| 430098 | PINE RIDGE HOSPITAL                  | STH                 | no balance sheet reported                 |
| 450010 | UNITED REGIONAL HEALTH CARE SYSTEM   | STH                 | no balance sheet reported                 |
| 020018 | YK DELTA REGIONAL HOSPITAL           | STH                 | no balance sheet reported                 |
| 030073 | TUBA CITY REG HEALTH CARE CORP       | STH                 | no balance sheet reported                 |
| 030078 | PHOENIX INDIAN MEDICAL CENTER        | STH                 | no balance sheet reported                 |
| 050561 | KFH - WEST LOS ANGELES               | STH                 | no balance sheet reported                 |
| 270074 | BLACKFEET COMMUNITY HOSPITAL         | STH                 | no balance sheet reported                 |
| 320060 | ZUNI COMPREHENSIVE HEALTH CENTER     | STH                 | no balance sheet reported                 |
| 320062 | CROWNPOINT INDIAN HOSPITAL           | STH                 | no balance sheet reported                 |
| 350063 | QUENTIN N BURDICK MEMORIAL HOSPITAL  | STH                 | no balance sheet reported                 |
| 370172 | CHOCTAW NATION HEALTH CARE CENTER    | STH                 | no balance sheet reported                 |
| 030071 | FORT DEFIANCE INDIAN HOSPITAL        | STH                 | no balance sheet reported                 |
| 030074 | SELLS HOSPITAL                       | STH                 | no balance sheet reported                 |
| 050710 | KFH - FRESNO                         | STH                 | no balance sheet reported                 |
| 194118 | MERCY BEHAVIORAL HOSPITAL            | PH                  | no balance sheet reported                 |
| 194119 | FREEDOM BEHAVIORAL HOSPITAL OF FERRI | PH                  | no balance sheet reported                 |
| 240206 | RED LAKE INDIAN HOSPITAL             | STH                 | no balance sheet reported                 |
| 320059 | NORTHERN NAVAJO MEDICAL CENTER       | STH                 | no balance sheet reported                 |
| 363308 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | no balance sheet reported                 |
| 370246 | CARRUS LAKESIDE HOSPITAL             | STH                 | no balance sheet reported                 |
| 393309 | SHRINERS                             | CH                  | no balance sheet reported                 |
| 400010 | CASTANER HOSPITAL                    | STH                 | no balance sheet reported                 |
| 453311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | no balance sheet reported                 |
| 670327 | EXCEPTIONAL COMMUNITY HOSPITAL LUBBO | STH                 | no balance sheet reported                 |
| 053311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | no balance sheet reported                 |
| 123301 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | no balance sheet reported                 |
| 223304 | THE SHRINERS HOSPITAL FOR CHILDREN   | CH                  | no balance sheet reported                 |
| 333301 | BLYTHEDALE CHILDRENS HOSPITAL        | CH                  | no balance sheet reported                 |
| 334064 | SAGAMORE CHILDRENS PSYCHIATRIC CTR   | PH                  | no balance sheet reported                 |
| 334065 | W NY CHILDRENS PSYCHIATRIC CTR       | PH                  | no balance sheet reported                 |
| 334066 | ROCKLAND CHILDRENS PSYCHIATRIC CENT  | PH                  | no balance sheet reported                 |
| 334067 | NEW YORK CITY CHILDRENS PSYCH CENTE  | PH                  | no balance sheet reported                 |
| 383300 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | no balance sheet reported                 |
| 400139 | HOSPITAL EPISCOPAL SAN LUCAS METRO   | STH                 | no balance sheet reported                 |
| 500052 | KFH - WASHINGTON                     | STH                 | no balance sheet reported                 |
| 503302 | SHRINERS HOSPITALS FOR CHILDRENS     | CH                  | no balance sheet reported                 |
| 510094 | WILLIAMSON MEMORIAL INC              | STH                 | no balance sheet reported                 |
| 670259 | CAPROCK HOSPITAL                     | STH                 | no balance sheet reported                 |
| 670331 | MID COAST MEDICAL CENTER - TRINITY   | STH                 | no balance sheet reported                 |
| 143302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | no balance sheet reported                 |
| 244016 | PRAIRIECARE                          | PH                  | no balance sheet reported                 |
| 390430 | LEHIGH VALLEY HOSPITAL MACUNGIE      | STH                 | no balance sheet reported                 |
| 464007 | BENCHMARK BHVRL HELTH SYST           | PH                  | no balance sheet reported                 |
| 054150 | KAISER PERMANENTE HELATH FACILITY    | PH                  | no balance sheet reported                 |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 | no balance sheet reported                 |
| 314020 | ESSEX COUNTY HOSPITAL CENTER         | PH                  | no balance sheet reported                 |
| 493300 | CUMBERLAND HOSPITAL                  | CH                  | no balance sheet reported                 |
| 250127 | CHOCTAW HEALTH CENTER                | STH                 | no balance sheet reported                 |
| 280059 | TWELVE CLANS UNITY HOSPITAL          | STH                 | no balance sheet reported                 |
| 144039 | GARFIELD PARK HOSPITAL               | PH                  | no balance sheet reported                 |
| 373300 | J D MCCARTY HANDICAPPED CTR          | CH                  | no balance sheet reported                 |
| 014000 | HILL CREST HOSPITAL                  | PH                  | no balance sheet reported                 |
| 014013 | PREMIER BEH SOLUTIONS OF ALABAMA     | PH                  | no balance sheet reported                 |
| 464001 | UTAH STATE HOSPITAL                  | PH                  | no balance sheet reported                 |
| 050071 | KFH - SANTA CLARA                    | STH                 | no balance sheet reported                 |
| 373303 | THE CHILDRENSS CENTER                | CH                  | no balance sheet reported                 |
| 212003 | DEERS HEAD CENTER                    | LTCH                | no balance sheet reported                 |
| 214004 | SPRINGFIELD HOSPITAL CENTER          | PH                  | no balance sheet reported                 |
| 214018 | SPRINGGROVE HOSPITAL CENTER          | PH                  | no balance sheet reported                 |
| 174016 | PRAIRIE VIEW  INC.                   | PH                  | no balance sheet reported                 |
| 424013 | WILLIAM J MCCORD TREATMENT FACILITY  | PH                  | no balance sheet reported                 |
| 044013 | BHC PINNACLE POINTE HOSPITAL LLC     | PH                  | no balance sheet reported                 |
| 074015 | ALBERT J SOLNIT CHILDRENS CENTER S   | PH                  | no balance sheet reported                 |
| 214002 | EASTERN SHORE HOSPITAL CENTER        | PH                  | no balance sheet reported                 |
| 321305 | NOR-LEA HOSPITAL                     | CAH                 | no balance sheet reported                 |
| 443302 | ST JUDE CHILDRENS RESEARCH HOSPITAL  | CH                  | no balance sheet reported                 |
| 264020 | ROYAL OAKS HOSPITAL                  | PH                  | no balance sheet reported                 |
| 390324 | PHYSICIANS CARE SURGICAL HOSPITAL    | STH                 | no balance sheet reported                 |
| 222006 | LEMUEL SHATTUCK HOSPITAL             | LTCH                | no balance sheet reported                 |
| 224001 | TAUNTON STATE HOSPITAL               | PH                  | no balance sheet reported                 |
| 304000 | NEW HAMPSHIRE HOSPITAL               | PH                  | no balance sheet reported                 |
| 314013 | TRENTON PSYCHIATRIC HOSPITAL         | PH                  | no balance sheet reported                 |
| 344004 | CENTRAL REGIONAL HOSPITAL            | PH                  | no balance sheet reported                 |
| 312014 | MATHENY SCHOOL & HOSPITAL            | LTCH                | no balance sheet reported                 |
| 191321 | LALLIE KEMP REGIONAL MEDICAL CENTER  | CAH                 | no balance sheet reported                 |
| 224031 | CAPE COD AND ISLANDS MENTAL HEALTH C | PH                  | no balance sheet reported                 |
| 501337 | LOURDES MEDICAL CENTER               | CAH                 | no balance sheet reported                 |
| 222003 | TEWKSBURY HOSPITAL                   | LTCH                | no balance sheet reported                 |
| 254010 | MSH- RECEIVING UNITS                 | PH                  | no balance sheet reported                 |
| 050348 | UCI MEDICAL CENTER                   | STH                 | no balance sheet reported                 |
| 314005 | ANCORA PSYCHIATRIC HOSPITAL          | PH                  | no balance sheet reported                 |
| 314016 | GREYSTONE PARK PSYCH. HOSPITAL       | PH                  | no balance sheet reported                 |
| 364007 | TWIN VALLEY RPH - COLUMBUS CAMPUS    | PH                  | no balance sheet reported                 |
| 364014 | NORTHWEST - TOLEDO RPH               | PH                  | no balance sheet reported                 |
| 364031 | HEARTLAND RPH                        | PH                  | no balance sheet reported                 |
| 364035 | SUMMIT RPH                           | PH                  | no balance sheet reported                 |
| 140059 | JERSEY COMMUNITY HOSPITAL DIST       | STH                 | no balance sheet reported                 |
| 144037 | ELGIN MENTAL HEALTH CENTER           | PH                  | no balance sheet reported                 |
| 144038 | CHOATE MENTAL HEALTH CENTER          | PH                  | no balance sheet reported                 |
| 214012 | THOMAS B. FINAN                      | PH                  | no balance sheet reported                 |
| 280009 | CHI HEALTH GOOD SAMARITAN            | STH                 | no balance sheet reported                 |
| 350002 | ST ALEXIUS MEDICAL CENTER            | STH                 | no balance sheet reported                 |
| 351324 | MERCY HOSPITAL OF VALLEY CITY        | CAH                 | no balance sheet reported                 |
| 380102 | SHMC-RIVERBEND                       | STH                 | no balance sheet reported                 |
| 381301 | COTTAGE GROVE COMMUNITY HOSPITAL     | CAH                 | no balance sheet reported                 |
| 501329 | UNITED GENERAL MEDICAL CENTER        | CAH                 | no balance sheet reported                 |
| 501340 | PEACE ISLAND MEDICAL CENTER          | CAH                 | no balance sheet reported                 |
| 351333 | MERCY HOSPITAL                       | CAH                 | no balance sheet reported                 |
| 351334 | MERCY MEDICAL CENTER                 | CAH                 | no balance sheet reported                 |
| 394038 | FOUNDATIONS BEHAVIORAL HEALTH        | PH                  | no balance sheet reported                 |
| 194008 | EAST LA STATE MENTAL HEALTH SYSTEM   | PH                  | no balance sheet reported                 |
| 213300 | MT WASHINGTON PEDIATRIC HOSPITAL  IN | CH                  | no balance sheet reported                 |
| 364067 | BLUESTONE CHILD AND ADOLESCENT PSYCH | PH                  | no balance sheet reported                 |
| 381316 | PEACE HARBOR HOSPITAL                | CAH                 | no balance sheet reported                 |
| 500050 | PEACEHEALTH SOUTHWEST MEDICAL CENTER | STH                 | no balance sheet reported                 |
| 104007 | NORTHEAST FLORIDA STATE HOSPITAL     | PH                  | no balance sheet reported                 |
| 104084 | NEUROBEHAVIORAL HEALTH OF THE PALM B | PH                  | no balance sheet reported                 |
| 222023 | WESTERN MASSACHUSETTS HOSPITAL       | LTCH                | no balance sheet reported                 |
| 454065 | HICKORY TRAIL HOSPITAL               | PH                  | no balance sheet reported                 |
| 500030 | ST. JOSEPH MEDICAL CENTER            | STH                 | no balance sheet reported                 |
| 390025 | KENSINGTON HOSPITAL                  | STH                 | no balance sheet reported                 |
| 500041 | ST. JOHN MEDICAL CENTER              | STH                 | no balance sheet reported                 |
| 264028 | HAWTHORN CHILDRENS PSYCH. CTR.       | PH                  | no balance sheet reported                 |
| 263303 | RANKEN JORDAN                        | CH                  | no balance sheet reported                 |
| 280081 | CHI HEALTH IMMANUEL                  | STH                 | no balance sheet reported                 |
| 144021 | PACKARD MENTAL HEALTH CENTER         | PH                  | no balance sheet reported                 |
| 144028 | JOHN J MADDEN MENTAL HEALTH CENTER   | PH                  | no balance sheet reported                 |
| 224040 | DR. SOLOMON CARTER FULLER MENTAL HL  | PH                  | no balance sheet reported                 |
| 393304 | THE CHILDRENS HOME OF PITTSBURGH     | CH                  | no balance sheet reported                 |
| 224032 | WORCESTER RECOVERY CENTER AND HOSP   | PH                  | no balance sheet reported                 |
| 244011 | ANNANDALE BEHAVIORAL HEALTH HSP      | PH                  | no balance sheet reported                 |
| 244014 | BEMIDJI BEHAVORIAL HEALTH HSP        | PH                  | no balance sheet reported                 |
| 114013 | WEST CENTRAL GA REGIONAL HOSPITAL    | PH                  | no balance sheet reported                 |
| 114019 | GEORGIA REGIONAL HOSPITAL AT ATLANTA | PH                  | no balance sheet reported                 |
| 114028 | GA REGIONAL HOSPITAL AT SAVANNAH     | PH                  | no balance sheet reported                 |
| 194025 | CENTRAL LA. STATE HOSPITAL           | PH                  | no balance sheet reported                 |
| 224028 | CORRIGAN MENTAL HEALTH CENTER        | PH                  | no balance sheet reported                 |
| 444008 | WESTERN MENTAL HLTH INSTIT.          | PH                  | no balance sheet reported                 |
| 204004 | DOROTHEA DIX PSYCHIATRIC CENTER      | PH                  | no balance sheet reported                 |
| 204008 | RIVERVIEW PSYCHIATRIC HOSPITAL       | PH                  | no balance sheet reported                 |
| 244005 | CHILD & ADOLESCENT BEH. HEALTH SRVS. | PH                  | no balance sheet reported                 |
| 444001 | MEMPHIS MENTAL HLTH INSTITUTE        | PH                  | no balance sheet reported                 |
| 444002 | MOCCASIN BEND MENTAL HLTH INSTITUTE  | PH                  | no balance sheet reported                 |
| 444014 | MIDDLE TENN MENTAL HLTH INSTITUTE    | PH                  | no balance sheet reported                 |
| 074012 | SOUTHWEST CT MENTAL HEALTH SYSTEM    | PH                  | no balance sheet reported                 |
| 334013 | PILGRIM P.C.                         | PH                  | no balance sheet reported                 |
| 334015 | ROCKLAND P.C.                        | PH                  | no balance sheet reported                 |
| 334043 | SOUTH BEACH P.C.                     | PH                  | no balance sheet reported                 |
| 364053 | HIGHLAND SPRINGS                     | PH                  | no balance sheet reported                 |
| 074003 | CONNECTICUT VALLEY HOSPITAL          | PH                  | no balance sheet reported                 |
| 164002 | MENTAL HEALTH INSTITUTE              | PH                  | no balance sheet reported                 |
| 334001 | HUTCHINGS P.C.                       | PH                  | no balance sheet reported                 |
| 334004 | CREEDMOOR P.C.                       | PH                  | no balance sheet reported                 |
| 334046 | CAPITAL DISTRICT P.C.                | PH                  | no balance sheet reported                 |
| 474004 | VERMONT PSYCHIATRIC CARE HOSPITAL    | PH                  | no balance sheet reported                 |
| 244015 | BAXTER BEHAVORIAL HEALTH HSP         | PH                  | no balance sheet reported                 |
| 334009 | NEW YORK P.I.                        | PH                  | no balance sheet reported                 |
| 334012 | GREATER BINGHAMTON H.C.              | PH                  | no balance sheet reported                 |
| 364011 | NORTHCOAST RPH                       | PH                  | no balance sheet reported                 |
| 364015 | APPALACHIAN RPH - ATHENS CAMPUS      | PH                  | no balance sheet reported                 |
| 144010 | CHICAGO READ MENTAL HEALTH CENTER    | PH                  | no balance sheet reported                 |
| 144016 | ALTON MENTAL HEALTH CENTER           | PH                  | no balance sheet reported                 |
| 334052 | BUFFALO P.C.                         | PH                  | no balance sheet reported                 |
| 334063 | KINGSBORO P.C.                       | PH                  | no balance sheet reported                 |
| 412001 | ELEANOR SLATER HOSPITAL              | LTCH                | no balance sheet reported                 |
| 054122 | NAPA STATE HOSPITAL                  | PH                  | no balance sheet reported                 |
| 264004 | FULTON STATE HOSPITAL                | PH                  | no balance sheet reported                 |
| 264005 | SMMHC                                | PH                  | no balance sheet reported                 |
| 264007 | N.W. MO PSYCHIATRIC REHAB CTR        | PH                  | no balance sheet reported                 |
| 264008 | CENTER FOR BEHAVIORAL MEDICINE       | PH                  | no balance sheet reported                 |
| 264010 | ST. LOUIS FORENSIC TREATMENT CENTER  | PH                  | no balance sheet reported                 |
| 334003 | ST. LAWRENCE P.C.                    | PH                  | no balance sheet reported                 |
| 334020 | ROCHESTER P.C.                       | PH                  | no balance sheet reported                 |
| 334045 | ELMIRA P.C.                          | PH                  | no balance sheet reported                 |
| 334054 | MANHATTAN P.C.                       | PH                  | no balance sheet reported                 |
| 334060 | KIRBY FORENSIC P.C.                  | PH                  | no balance sheet reported                 |
| 334061 | MID-HUDSON P.C.                      | PH                  | no balance sheet reported                 |
| 334053 | BRONX P.C.                           | PH                  | no balance sheet reported                 |
| 212002 | WESTERN MARYLAND HOSPITAL CENTER     | LTCH                | no balance sheet reported                 |
| 164003 | MENTAL HEALTH INSTITUTE              | PH                  | no balance sheet reported                 |
| 433300 | LIFESCAPE                            | CH                  | no balance sheet reported                 |
| 034021 | ARIZONA STATE HOSPITAL               | PH                  | no balance sheet reported                 |
| 054133 | METROPOLITAN STATE HOSPITAL          | PH                  | no balance sheet reported                 |
| 244002 | ANOKA-METRO REGIONAL TREATMENT CTR.  | PH                  | no balance sheet reported                 |
| 053306 | CHILDRENS HOSPITAL AT MISSION        | CH                  | no balance sheet reported                 |
| 244012 | ALEXANDRIA BEHAVORIAL HEALTH HSP     | PH                  | no balance sheet reported                 |
| 244013 | FERGUS FALLS CBHH                    | PH                  | no balance sheet reported                 |
| 244017 | CBHH- ROCHESTER                      | PH                  | no balance sheet reported                 |
| 250780 | JEFFERSON COUNTY HOSPITAL            | STH                 | no balance sheet reported                 |
| 074011 | CONNECTICUT MENTAL HEALTH CENTER     | PH                  | no balance sheet reported                 |
| 104001 | SOUTH FLORIDA STATE HOSPITAL         | PH                  | no balance sheet reported                 |
| 193092 | BETHESDA REHABILITATION HOSPITALINC  | RH                  | no balance sheet reported                 |
| 334021 | MOHAWK VALLEY P.C.                   | PH                  | no balance sheet reported                 |
| 304001 | HAMPSTEAD HOSPITAL                   | PH                  | no balance sheet reported                 |
| 250134 | WHITFIELD MEDICAL SURGICAL CENTER    | STH                 | no balance sheet reported                 |
| 444033 | COMPASS INTERVENTION CENTER          | PH                  | no balance sheet reported                 |
| 450675 | MEDICAL CITY ARLINGTON               | STH                 | no balance sheet reported                 |
| 054149 | WILLOW ROCK CENTER                   | PH                  | no balance sheet reported                 |
| 274004 | MONTANA CHILDRENS HOME AND HOSPITAL  | PH                  | no balance sheet reported                 |
| 374025 | OAKWOOD SPRINGS                      | PH                  | no balance sheet reported                 |
| 271315 | FORT BELKNAP HEALTH CENTER           | CAH                 | no balance sheet reported                 |
| 024002 | ALASKA PSYCHIATRIC INSTITUTE         | PH                  | no balance sheet reported                 |
| 054028 | GATEWAYS HOSPITAL                    | PH                  | no balance sheet reported                 |
| 220110 | BRIGHAM AND WOMENS HOSPITAL          | STH                 | no balance sheet reported                 |
| 053308 | HEALTHBRIDGE CHILDRENS HOSPITAL ORAN | CH                  | no balance sheet reported                 |
| 220177 | NANTUCKET COTTAGE HOSPITAL           | STH                 | no balance sheet reported                 |
| 394001 | NORRISTOWN STATE HOSPITAL            | PH                  | no balance sheet reported                 |
| 394016 | WARREN STATE HOSPITAL                | PH                  | no balance sheet reported                 |
| 394026 | TORRANCE STATE                       | PH                  | no balance sheet reported                 |
| 394012 | CLARKS SUMMIT STATE  HOSPITAL        | PH                  | no balance sheet reported                 |
| 394014 | WERNERSVILLE STATE HOSPITAL          | PH                  | no balance sheet reported                 |
| 394004 | DANVILLE STATE                       | PH                  | no balance sheet reported                 |
| 010175 | EAMC-LANIER                          | STH                 | no balance sheet reported                 |
| 110113 | BURKE MEDICAL CENTER                 | STH                 | no balance sheet reported                 |
| 044017 | METHODIST BEHAVIORAL HOSPITAL        | PH                  | no balance sheet reported                 |
| 050435 | FALLBROOK DISTRICT HOSPITAL          | STH                 | no balance sheet reported                 |
| 351364 | STANDING ROCK IHS HOSPITAL           | CAH                 | no balance sheet reported                 |
| 010118 | VAUGHAN REGIONAL MEDICAL CENTER      | STH                 | no balance sheet reported                 |
| 021314 | MT EDGECUMBE HOSPITAL                | CAH                 | no balance sheet reported                 |
| 314027 | CORNERSTONE BEHAVIORAL HEALTH HOSPIT | PH                  | no balance sheet reported                 |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | net patient revenue missing or zero       |
| 429801 | PH TRANSPLANT CENTER                 | TC                  | net patient revenue missing or zero       |
| 364053 | HIGHLAND SPRINGS                     | PH                  | net patient revenue missing or zero       |
| 104078 | SUNCOAST BEHAVIORAL HEALTH CENTER    | PH                  | net patient revenue missing or zero       |
| 014014 | BAYPOINTE BEHAVIORAL HEALTH          | PH                  | net patient revenue missing or zero       |
| 031307 | PARKER INDIAN HEALTH CENTER          | CAH                 | net patient revenue missing or zero       |
| 031308 | HU HU KAM MEMORIAL HOSPITAL          | CAH                 | net patient revenue missing or zero       |
| 021309 | KANAKANAK HOSPITAL                   | CAH                 | net patient revenue missing or zero       |
| 444023 | OAK HILLS BEHAVIORAL CENTER          | PH                  | net patient revenue missing or zero       |
| 514011 | HIGHLAND CLARKSBURG HOSPITAL         | PH                  | net patient revenue missing or zero       |
| 374012 | BROOKHAVEN MEADOWBROOK HOSPITAL      | PH                  | net patient revenue missing or zero       |
| 031305 | HOPI HEALTH CENTER                   | CAH                 | net patient revenue missing or zero       |
| 431383 | PHS HOSPITAL - EAGLE BUTTE           | CAH                 | net patient revenue missing or zero       |
| 094001 | ST. ELIZABETHS HOSPITAL              | PH                  | net patient revenue missing or zero       |
| 014015 | BEACON CHILDRENS HOSPITAL            | PH                  | net patient revenue missing or zero       |
| 021310 | MANIILAQ HEALTH CENTER               | CAH                 | net patient revenue missing or zero       |
| 453314 | TEXAS SCOTTISH RITE HOSPITAL FOR CRI | CH                  | net patient revenue missing or zero       |
| 660001 | COMMONWEALTH HEALTH CENTER           | STH                 | net patient revenue missing or zero       |
| 031320 | SAN CARLOS APACHE HEALTHCARE CORP    | CAH                 | net patient revenue missing or zero       |
| 241358 | CASS LAKE INDIAN HOSPITAL            | CAH                 | net patient revenue missing or zero       |
| 271339 | CROW/NORTHERN CHEYENNE INDIAN HOSPIT | CAH                 | net patient revenue missing or zero       |
| 044021 | WOODRIDGE OF WEST MEMPHIS LLC        | PH                  | net patient revenue missing or zero       |
| 053038 | TOTALLY KIDS REHABILITATION HOSPITAL | RH                  | net patient revenue missing or zero       |
| 134018 | STATE HOSPITAL WEST                  | PH                  | net patient revenue missing or zero       |
| 370170 | LAWTON INDIAN HOSPITAL               | STH                 | net patient revenue missing or zero       |
| 414003 | EMMA P. BRADLEY HOSPITAL             | PH                  | net patient revenue missing or zero       |
| 400134 | SAN JORGE CHILDRENS HOSPITAL INC.    | STH                 | net patient revenue missing or zero       |
| 370244 | CREEK NATION HOSPITAL COUNCIL OAK    | STH                 | net patient revenue missing or zero       |
| 374017 | WILLOW CREST HOSPITAL                | PH                  | net patient revenue missing or zero       |
| 400134 | THE SAN JORGE HOSPITAL INC.          | STH                 | net patient revenue missing or zero       |
| 454148 | PERIMETER HOSPITAL OF ARLINGTON      | PH                  | net patient revenue missing or zero       |
| 423300 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | net patient revenue missing or zero       |
| 454153 | CARRUS BEHAVIORAL HOSPITAL           | PH                  | net patient revenue missing or zero       |
| 030084 | CHINLE COMPREHENSIVE CARE FACILITY   | STH                 | net patient revenue missing or zero       |
| 030113 | USPHS HOSPITAL-WHITERIVER            | STH                 | net patient revenue missing or zero       |
| 051990 | SUNLAND HOME FOUNDATION              | RNMHC               | net patient revenue missing or zero       |
| 280065 | GREAT PLAINS HEALTH                  | STH                 | net patient revenue missing or zero       |
| 313302 | WEISMAN CHILDRENS REHAB HOSPITAL     | CH                  | net patient revenue missing or zero       |
| 370171 | CHEROKEE NATION WW HASTINGS HOSPITAL | STH                 | net patient revenue missing or zero       |
| 430084 | USPHS HOSPITAL - ROSEBUD             | STH                 | net patient revenue missing or zero       |
| 014006 | MOUNTAIN VIEW HOSPITAL               | PH                  | net patient revenue missing or zero       |
| 020026 | ALASKA NATIVE MEDICAL CENTER         | STH                 | net patient revenue missing or zero       |
| 263304 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | net patient revenue missing or zero       |
| 320057 | SANTA FE INDIAN HOSPITAL             | STH                 | net patient revenue missing or zero       |
| 320061 | GALLUP INDIAN MEDICAL CENTER         | STH                 | net patient revenue missing or zero       |
| 331990 | HIGH RIDGE HOUSE                     | RNMHC               | net patient revenue missing or zero       |
| 340156 | CHEROKEE INDIAN HOSPITAL AUTHORITY   | STH                 | net patient revenue missing or zero       |
| 370173 | CLAREMORE INDIAN HOSPITAL            | STH                 | net patient revenue missing or zero       |
| 370180 | CHICKASAW NATION MEDICAL CENTER      | STH                 | net patient revenue missing or zero       |
| 430098 | PINE RIDGE HOSPITAL                  | STH                 | net patient revenue missing or zero       |
| 020018 | YK DELTA REGIONAL HOSPITAL           | STH                 | net patient revenue missing or zero       |
| 030073 | TUBA CITY REG HEALTH CARE CORP       | STH                 | net patient revenue missing or zero       |
| 030078 | PHOENIX INDIAN MEDICAL CENTER        | STH                 | net patient revenue missing or zero       |
| 270074 | BLACKFEET COMMUNITY HOSPITAL         | STH                 | net patient revenue missing or zero       |
| 320060 | ZUNI COMPREHENSIVE HEALTH CENTER     | STH                 | net patient revenue missing or zero       |
| 320062 | CROWNPOINT INDIAN HOSPITAL           | STH                 | net patient revenue missing or zero       |
| 350063 | QUENTIN N BURDICK MEMORIAL HOSPITAL  | STH                 | net patient revenue missing or zero       |
| 370172 | CHOCTAW NATION HEALTH CARE CENTER    | STH                 | net patient revenue missing or zero       |
| 030071 | FORT DEFIANCE INDIAN HOSPITAL        | STH                 | net patient revenue missing or zero       |
| 030074 | SELLS HOSPITAL                       | STH                 | net patient revenue missing or zero       |
| 194118 | MERCY BEHAVIORAL HOSPITAL            | PH                  | net patient revenue missing or zero       |
| 194119 | FREEDOM BEHAVIORAL HOSPITAL OF FERRI | PH                  | net patient revenue missing or zero       |
| 240206 | RED LAKE INDIAN HOSPITAL             | STH                 | net patient revenue missing or zero       |
| 320059 | NORTHERN NAVAJO MEDICAL CENTER       | STH                 | net patient revenue missing or zero       |
| 363308 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | net patient revenue missing or zero       |
| 370246 | CARRUS LAKESIDE HOSPITAL             | STH                 | net patient revenue missing or zero       |
| 393309 | SHRINERS                             | CH                  | net patient revenue missing or zero       |
| 400010 | CASTANER HOSPITAL                    | STH                 | net patient revenue missing or zero       |
| 453311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | net patient revenue missing or zero       |
| 670327 | EXCEPTIONAL COMMUNITY HOSPITAL LUBBO | STH                 | net patient revenue missing or zero       |
| 053311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | net patient revenue missing or zero       |
| 123301 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | net patient revenue missing or zero       |
| 223304 | THE SHRINERS HOSPITAL FOR CHILDREN   | CH                  | net patient revenue missing or zero       |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 | net patient revenue missing or zero       |
| 333301 | BLYTHEDALE CHILDRENS HOSPITAL        | CH                  | net patient revenue missing or zero       |
| 334064 | SAGAMORE CHILDRENS PSYCHIATRIC CTR   | PH                  | net patient revenue missing or zero       |
| 334065 | W NY CHILDRENS PSYCHIATRIC CTR       | PH                  | net patient revenue missing or zero       |
| 334066 | ROCKLAND CHILDRENS PSYCHIATRIC CENT  | PH                  | net patient revenue missing or zero       |
| 334067 | NEW YORK CITY CHILDRENS PSYCH CENTE  | PH                  | net patient revenue missing or zero       |
| 383300 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | net patient revenue missing or zero       |
| 400139 | HOSPITAL EPISCOPAL SAN LUCAS METRO   | STH                 | net patient revenue missing or zero       |
| 503302 | SHRINERS HOSPITALS FOR CHILDRENS     | CH                  | net patient revenue missing or zero       |
| 510094 | WILLIAMSON MEMORIAL INC              | STH                 | net patient revenue missing or zero       |
| 670259 | CAPROCK HOSPITAL                     | STH                 | net patient revenue missing or zero       |
| 670331 | MID COAST MEDICAL CENTER - TRINITY   | STH                 | net patient revenue missing or zero       |
| 143302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | net patient revenue missing or zero       |
| 244016 | PRAIRIECARE                          | PH                  | net patient revenue missing or zero       |
| 464007 | BENCHMARK BHVRL HELTH SYST           | PH                  | net patient revenue missing or zero       |
| 054150 | KAISER PERMANENTE HELATH FACILITY    | PH                  | net patient revenue missing or zero       |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 | net patient revenue missing or zero       |
| 493300 | CUMBERLAND HOSPITAL                  | CH                  | net patient revenue missing or zero       |
| 250127 | CHOCTAW HEALTH CENTER                | STH                 | net patient revenue missing or zero       |
| 280059 | TWELVE CLANS UNITY HOSPITAL          | STH                 | net patient revenue missing or zero       |
| 144039 | GARFIELD PARK HOSPITAL               | PH                  | net patient revenue missing or zero       |
| 373300 | J D MCCARTY HANDICAPPED CTR          | CH                  | net patient revenue missing or zero       |
| 014000 | HILL CREST HOSPITAL                  | PH                  | net patient revenue missing or zero       |
| 014013 | PREMIER BEH SOLUTIONS OF ALABAMA     | PH                  | net patient revenue missing or zero       |
| 464001 | UTAH STATE HOSPITAL                  | PH                  | net patient revenue missing or zero       |
| 373303 | THE CHILDRENSS CENTER                | CH                  | net patient revenue missing or zero       |
| 212003 | DEERS HEAD CENTER                    | LTCH                | net patient revenue missing or zero       |
| 214004 | SPRINGFIELD HOSPITAL CENTER          | PH                  | net patient revenue missing or zero       |
| 214018 | SPRINGGROVE HOSPITAL CENTER          | PH                  | net patient revenue missing or zero       |
| 174016 | PRAIRIE VIEW  INC.                   | PH                  | net patient revenue missing or zero       |
| 424013 | WILLIAM J MCCORD TREATMENT FACILITY  | PH                  | net patient revenue missing or zero       |
| 044013 | BHC PINNACLE POINTE HOSPITAL LLC     | PH                  | net patient revenue missing or zero       |
| 074015 | ALBERT J SOLNIT CHILDRENS CENTER S   | PH                  | net patient revenue missing or zero       |
| 214002 | EASTERN SHORE HOSPITAL CENTER        | PH                  | net patient revenue missing or zero       |
| 321305 | NOR-LEA HOSPITAL                     | CAH                 | net patient revenue missing or zero       |
| 443302 | ST JUDE CHILDRENS RESEARCH HOSPITAL  | CH                  | net patient revenue missing or zero       |
| 264020 | ROYAL OAKS HOSPITAL                  | PH                  | net patient revenue missing or zero       |
| 222006 | LEMUEL SHATTUCK HOSPITAL             | LTCH                | net patient revenue missing or zero       |
| 224001 | TAUNTON STATE HOSPITAL               | PH                  | net patient revenue missing or zero       |
| 304000 | NEW HAMPSHIRE HOSPITAL               | PH                  | net patient revenue missing or zero       |
| 344004 | CENTRAL REGIONAL HOSPITAL            | PH                  | net patient revenue missing or zero       |
| 161319 | MERCYONE ELKADER MEDICAL CENTER      | CAH                 | net patient revenue missing or zero       |
| 312014 | MATHENY SCHOOL & HOSPITAL            | LTCH                | net patient revenue missing or zero       |
| 191321 | LALLIE KEMP REGIONAL MEDICAL CENTER  | CAH                 | net patient revenue missing or zero       |
| 224031 | CAPE COD AND ISLANDS MENTAL HEALTH C | PH                  | net patient revenue missing or zero       |
| 501337 | LOURDES MEDICAL CENTER               | CAH                 | net patient revenue missing or zero       |
| 222003 | TEWKSBURY HOSPITAL                   | LTCH                | net patient revenue missing or zero       |
| 254010 | MSH- RECEIVING UNITS                 | PH                  | net patient revenue missing or zero       |
| 364007 | TWIN VALLEY RPH - COLUMBUS CAMPUS    | PH                  | net patient revenue missing or zero       |
| 364014 | NORTHWEST - TOLEDO RPH               | PH                  | net patient revenue missing or zero       |
| 364031 | HEARTLAND RPH                        | PH                  | net patient revenue missing or zero       |
| 364035 | SUMMIT RPH                           | PH                  | net patient revenue missing or zero       |
| 140059 | JERSEY COMMUNITY HOSPITAL DIST       | STH                 | net patient revenue missing or zero       |
| 144037 | ELGIN MENTAL HEALTH CENTER           | PH                  | net patient revenue missing or zero       |
| 144038 | CHOATE MENTAL HEALTH CENTER          | PH                  | net patient revenue missing or zero       |
| 214012 | THOMAS B. FINAN                      | PH                  | net patient revenue missing or zero       |
| 280009 | CHI HEALTH GOOD SAMARITAN            | STH                 | net patient revenue missing or zero       |
| 350002 | ST ALEXIUS MEDICAL CENTER            | STH                 | net patient revenue missing or zero       |
| 351324 | MERCY HOSPITAL OF VALLEY CITY        | CAH                 | net patient revenue missing or zero       |
| 351333 | MERCY HOSPITAL                       | CAH                 | net patient revenue missing or zero       |
| 351334 | MERCY MEDICAL CENTER                 | CAH                 | net patient revenue missing or zero       |
| 394038 | FOUNDATIONS BEHAVIORAL HEALTH        | PH                  | net patient revenue missing or zero       |
| 521357 | MERCY WALWORTH HOSPITAL              | CAH                 | net patient revenue missing or zero       |
| 194008 | EAST LA STATE MENTAL HEALTH SYSTEM   | PH                  | net patient revenue missing or zero       |
| 213300 | MT WASHINGTON PEDIATRIC HOSPITAL  IN | CH                  | net patient revenue missing or zero       |
| 364067 | BLUESTONE CHILD AND ADOLESCENT PSYCH | PH                  | net patient revenue missing or zero       |
| 104084 | NEUROBEHAVIORAL HEALTH OF THE PALM B | PH                  | net patient revenue missing or zero       |
| 222023 | WESTERN MASSACHUSETTS HOSPITAL       | LTCH                | net patient revenue missing or zero       |
| 454065 | HICKORY TRAIL HOSPITAL               | PH                  | net patient revenue missing or zero       |
| 390025 | KENSINGTON HOSPITAL                  | STH                 | net patient revenue missing or zero       |
| 264028 | HAWTHORN CHILDRENS PSYCH. CTR.       | PH                  | net patient revenue missing or zero       |
| 263303 | RANKEN JORDAN                        | CH                  | net patient revenue missing or zero       |
| 280081 | CHI HEALTH IMMANUEL                  | STH                 | net patient revenue missing or zero       |
| 144021 | PACKARD MENTAL HEALTH CENTER         | PH                  | net patient revenue missing or zero       |
| 144028 | JOHN J MADDEN MENTAL HEALTH CENTER   | PH                  | net patient revenue missing or zero       |
| 224040 | DR. SOLOMON CARTER FULLER MENTAL HL  | PH                  | net patient revenue missing or zero       |
| 393304 | THE CHILDRENS HOME OF PITTSBURGH     | CH                  | net patient revenue missing or zero       |
| 224032 | WORCESTER RECOVERY CENTER AND HOSP   | PH                  | net patient revenue missing or zero       |
| 244011 | ANNANDALE BEHAVIORAL HEALTH HSP      | PH                  | net patient revenue missing or zero       |
| 244014 | BEMIDJI BEHAVORIAL HEALTH HSP        | PH                  | net patient revenue missing or zero       |
| 114013 | WEST CENTRAL GA REGIONAL HOSPITAL    | PH                  | net patient revenue missing or zero       |
| 114019 | GEORGIA REGIONAL HOSPITAL AT ATLANTA | PH                  | net patient revenue missing or zero       |
| 114028 | GA REGIONAL HOSPITAL AT SAVANNAH     | PH                  | net patient revenue missing or zero       |
| 194025 | CENTRAL LA. STATE HOSPITAL           | PH                  | net patient revenue missing or zero       |
| 224028 | CORRIGAN MENTAL HEALTH CENTER        | PH                  | net patient revenue missing or zero       |
| 444008 | WESTERN MENTAL HLTH INSTIT.          | PH                  | net patient revenue missing or zero       |
| 204004 | DOROTHEA DIX PSYCHIATRIC CENTER      | PH                  | net patient revenue missing or zero       |
| 204008 | RIVERVIEW PSYCHIATRIC HOSPITAL       | PH                  | net patient revenue missing or zero       |
| 244005 | CHILD & ADOLESCENT BEH. HEALTH SRVS. | PH                  | net patient revenue missing or zero       |
| 444001 | MEMPHIS MENTAL HLTH INSTITUTE        | PH                  | net patient revenue missing or zero       |
| 444002 | MOCCASIN BEND MENTAL HLTH INSTITUTE  | PH                  | net patient revenue missing or zero       |
| 444014 | MIDDLE TENN MENTAL HLTH INSTITUTE    | PH                  | net patient revenue missing or zero       |
| 074012 | SOUTHWEST CT MENTAL HEALTH SYSTEM    | PH                  | net patient revenue missing or zero       |
| 334013 | PILGRIM P.C.                         | PH                  | net patient revenue missing or zero       |
| 334015 | ROCKLAND P.C.                        | PH                  | net patient revenue missing or zero       |
| 334043 | SOUTH BEACH P.C.                     | PH                  | net patient revenue missing or zero       |
| 364053 | HIGHLAND SPRINGS                     | PH                  | net patient revenue missing or zero       |
| 074003 | CONNECTICUT VALLEY HOSPITAL          | PH                  | net patient revenue missing or zero       |
| 164002 | MENTAL HEALTH INSTITUTE              | PH                  | net patient revenue missing or zero       |
| 334001 | HUTCHINGS P.C.                       | PH                  | net patient revenue missing or zero       |
| 334004 | CREEDMOOR P.C.                       | PH                  | net patient revenue missing or zero       |
| 334046 | CAPITAL DISTRICT P.C.                | PH                  | net patient revenue missing or zero       |
| 474004 | VERMONT PSYCHIATRIC CARE HOSPITAL    | PH                  | net patient revenue missing or zero       |
| 244015 | BAXTER BEHAVORIAL HEALTH HSP         | PH                  | net patient revenue missing or zero       |
| 334009 | NEW YORK P.I.                        | PH                  | net patient revenue missing or zero       |
| 334012 | GREATER BINGHAMTON H.C.              | PH                  | net patient revenue missing or zero       |
| 364011 | NORTHCOAST RPH                       | PH                  | net patient revenue missing or zero       |
| 364015 | APPALACHIAN RPH - ATHENS CAMPUS      | PH                  | net patient revenue missing or zero       |
| 144010 | CHICAGO READ MENTAL HEALTH CENTER    | PH                  | net patient revenue missing or zero       |
| 144016 | ALTON MENTAL HEALTH CENTER           | PH                  | net patient revenue missing or zero       |
| 334052 | BUFFALO P.C.                         | PH                  | net patient revenue missing or zero       |
| 334063 | KINGSBORO P.C.                       | PH                  | net patient revenue missing or zero       |
| 412001 | ELEANOR SLATER HOSPITAL              | LTCH                | net patient revenue missing or zero       |
| 054122 | NAPA STATE HOSPITAL                  | PH                  | net patient revenue missing or zero       |
| 334003 | ST. LAWRENCE P.C.                    | PH                  | net patient revenue missing or zero       |
| 334020 | ROCHESTER P.C.                       | PH                  | net patient revenue missing or zero       |
| 334045 | ELMIRA P.C.                          | PH                  | net patient revenue missing or zero       |
| 334054 | MANHATTAN P.C.                       | PH                  | net patient revenue missing or zero       |
| 334060 | KIRBY FORENSIC P.C.                  | PH                  | net patient revenue missing or zero       |
| 334061 | MID-HUDSON P.C.                      | PH                  | net patient revenue missing or zero       |
| 334053 | BRONX P.C.                           | PH                  | net patient revenue missing or zero       |
| 212002 | WESTERN MARYLAND HOSPITAL CENTER     | LTCH                | net patient revenue missing or zero       |
| 164003 | MENTAL HEALTH INSTITUTE              | PH                  | net patient revenue missing or zero       |
| 433300 | LIFESCAPE                            | CH                  | net patient revenue missing or zero       |
| 034021 | ARIZONA STATE HOSPITAL               | PH                  | net patient revenue missing or zero       |
| 054133 | METROPOLITAN STATE HOSPITAL          | PH                  | net patient revenue missing or zero       |
| 244002 | ANOKA-METRO REGIONAL TREATMENT CTR.  | PH                  | net patient revenue missing or zero       |
| 053306 | CHILDRENS HOSPITAL AT MISSION        | CH                  | net patient revenue missing or zero       |
| 244012 | ALEXANDRIA BEHAVORIAL HEALTH HSP     | PH                  | net patient revenue missing or zero       |
| 244013 | FERGUS FALLS CBHH                    | PH                  | net patient revenue missing or zero       |
| 244017 | CBHH- ROCHESTER                      | PH                  | net patient revenue missing or zero       |
| 250780 | JEFFERSON COUNTY HOSPITAL            | STH                 | net patient revenue missing or zero       |
| 074011 | CONNECTICUT MENTAL HEALTH CENTER     | PH                  | net patient revenue missing or zero       |
| 193092 | BETHESDA REHABILITATION HOSPITALINC  | RH                  | net patient revenue missing or zero       |
| 334021 | MOHAWK VALLEY P.C.                   | PH                  | net patient revenue missing or zero       |
| 304001 | HAMPSTEAD HOSPITAL                   | PH                  | net patient revenue missing or zero       |
| 250134 | WHITFIELD MEDICAL SURGICAL CENTER    | STH                 | net patient revenue missing or zero       |
| 444033 | COMPASS INTERVENTION CENTER          | PH                  | net patient revenue missing or zero       |
| 054149 | WILLOW ROCK CENTER                   | PH                  | net patient revenue missing or zero       |
| 274004 | MONTANA CHILDRENS HOME AND HOSPITAL  | PH                  | net patient revenue missing or zero       |
| 374025 | OAKWOOD SPRINGS                      | PH                  | net patient revenue missing or zero       |
| 271315 | FORT BELKNAP HEALTH CENTER           | CAH                 | net patient revenue missing or zero       |
| 024002 | ALASKA PSYCHIATRIC INSTITUTE         | PH                  | net patient revenue missing or zero       |
| 054028 | GATEWAYS HOSPITAL                    | PH                  | net patient revenue missing or zero       |
| 220110 | BRIGHAM AND WOMENS HOSPITAL          | STH                 | net patient revenue missing or zero       |
| 053308 | HEALTHBRIDGE CHILDRENS HOSPITAL ORAN | CH                  | net patient revenue missing or zero       |
| 220177 | NANTUCKET COTTAGE HOSPITAL           | STH                 | net patient revenue missing or zero       |
| 394001 | NORRISTOWN STATE HOSPITAL            | PH                  | net patient revenue missing or zero       |
| 394016 | WARREN STATE HOSPITAL                | PH                  | net patient revenue missing or zero       |
| 394026 | TORRANCE STATE                       | PH                  | net patient revenue missing or zero       |
| 394012 | CLARKS SUMMIT STATE  HOSPITAL        | PH                  | net patient revenue missing or zero       |
| 394014 | WERNERSVILLE STATE HOSPITAL          | PH                  | net patient revenue missing or zero       |
| 394004 | DANVILLE STATE                       | PH                  | net patient revenue missing or zero       |
| 010175 | EAMC-LANIER                          | STH                 | net patient revenue missing or zero       |
| 110113 | BURKE MEDICAL CENTER                 | STH                 | net patient revenue missing or zero       |
| 044017 | METHODIST BEHAVIORAL HOSPITAL        | PH                  | net patient revenue missing or zero       |
| 050435 | FALLBROOK DISTRICT HOSPITAL          | STH                 | net patient revenue missing or zero       |
| 351364 | STANDING ROCK IHS HOSPITAL           | CAH                 | net patient revenue missing or zero       |
| 010118 | VAUGHAN REGIONAL MEDICAL CENTER      | STH                 | net patient revenue missing or zero       |
| 114029 | EAST CENTRAL REGIONAL HOSPITAL       | PH                  | net patient revenue missing or zero       |
| 021314 | MT EDGECUMBE HOSPITAL                | CAH                 | net patient revenue missing or zero       |
| 100285 | MEMORIAL HOSPITAL MIRAMAR            | STH                 | net patient revenue missing or zero       |
| 280779 | WARREN MEMORIAL HOSPITAL             | STH                 | net patient revenue exceeds gross charges |
| 501301 | GARFIELD MEMORIAL HOSPITAL           | CAH                 | net patient revenue exceeds gross charges |
| 372023 | MUSCOGEE CREEK NATION LONG TERM CARE | LTCH                | net patient revenue exceeds gross charges |
| 250782 | GREENE COUNTY HOSPITAL               | STH                 | net patient revenue exceeds gross charges |
| 061307 | RANGELY DISTRICT HOSPITAL            | CAH                 | net patient revenue exceeds gross charges |
| 171300 | GRISELL MEMORIAL HOSPITAL DIST #1    | CAH                 | net patient revenue exceeds gross charges |
| 171322 | HAMILTON COUNTY HOSPITAL             | CAH                 | net patient revenue exceeds gross charges |
| 171323 | STAFFORD COUNTY HOSPITAL             | CAH                 | net patient revenue exceeds gross charges |
| 451339 | THROCKMORTON COUNTY HOSPITAL         | CAH                 | net patient revenue exceeds gross charges |
| 461305 | MILFORD  MEMORIAL HOSPITAL           | CAH                 | net patient revenue exceeds gross charges |
| 171332 | KIOWA COUNTY MEMORIAL HOSPITAL       | CAH                 | net patient revenue exceeds gross charges |
| 170781 | RUSH COUNTY MEMORIAL HOSPITAL        | STH                 | net patient revenue exceeds gross charges |
| 161315 | KEOKUK COUNTY HEALTH CENTER          | CAH                 | net patient revenue exceeds gross charges |
| 051327 | SENECA DISTRICT HOSPITAL             | CAH                 | net patient revenue exceeds gross charges |
| 064001 | CO MENTAL HEALTH INSTITUTE - PUEBLO  | PH                  | net patient revenue exceeds gross charges |
| 381310 | PIONEER MEMORIAL HOSPITAL            | CAH                 | net patient revenue exceeds gross charges |
| 191319 | ACADIA-ST. LANDRY HOSPITAL           | CAH                 | net patient revenue exceeds gross charges |
| 181309 | CASEY COUNTY HOSPITAL                | CAH                 | net patient revenue exceeds gross charges |
| 451366 | COCHRAN MEMORIAL HOSPITAL            | CAH                 | net patient revenue exceeds gross charges |
| 281316 | WEBSTER COUNTY COMMUNITY HOSPITAL    | CAH                 | net patient revenue exceeds gross charges |
| 370214 | LINDSAY MUNICIPAL HOSPITAL AUTHORITY | STH                 | net patient revenue exceeds gross charges |
| 171306 | WICHITA COUNTY HEALTH CENTER         | CAH                 | net patient revenue exceeds gross charges |
| 171309 | JEWELL COUNTY HOSPITAL               | CAH                 | net patient revenue exceeds gross charges |
| 191300 | ST. HELENA PARISH HOSPITAL           | CAH                 | net patient revenue exceeds gross charges |
| 171324 | SATANTA DISTRICT HOSPITAL            | CAH                 | net patient revenue exceeds gross charges |
| 171334 | MEDICINE LODGE MEMORIAL HOSPITAL     | CAH                 | net patient revenue exceeds gross charges |
| 451329 | RANKIN COUNTY HOSPITAL DISTRICT      | CAH                 | net patient revenue exceeds gross charges |
| 171312 | COMANCHE COUNTY HOSPITAL             | CAH                 | net patient revenue exceeds gross charges |
| 171303 | LANE COUNTY HOSPITAL                 | CAH                 | net patient revenue exceeds gross charges |
| 171301 | GREAT PLAINS OF ELLINWOOD  INC.      | CAH                 | net patient revenue exceeds gross charges |
| 171360 | LINCOLN COUNTY HOSPITAL              | CAH                 | net patient revenue exceeds gross charges |
| 171304 | ASHLAND HEALTH CENTER                | CAH                 | net patient revenue exceeds gross charges |
| 224047 | WESTERN MASSACHUSETTS BEHAVIORAL HOS | PH                  | negative net assets (fund balance)        |
| 454134 | HAVEN BEHAVIORAL HOSPITAL OF FRISCO  | PH                  | negative net assets (fund balance)        |
| 194120 | STONEBRIDGE BEHAVIORAL HOSPITAL      | PH                  | negative net assets (fund balance)        |
| 103061 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | negative net assets (fund balance)        |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | negative net assets (fund balance)        |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | negative net assets (fund balance)        |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 464015 | HIGHLAND RIDGE HOSPITAL              | PH                  | negative net assets (fund balance)        |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | negative net assets (fund balance)        |
| 344032 | TRIANGLE SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 220095 | HENRY HEYWOOD MEMORIAL HOSPITAL      | STH                 | negative net assets (fund balance)        |
| 454131 | WESTPARK SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | negative net assets (fund balance)        |
| 014012 | MARY S HARPER GERIATRIC PSYCH CEN    | PH                  | negative net assets (fund balance)        |
| 222027 | NEW ENGLAND SINAI                    | LTCH                | negative net assets (fund balance)        |
| 220017 | STEWARD CARNEY HOSPITAL  INC         | STH                 | negative net assets (fund balance)        |
| 454144 | WOODLAND SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 064028 | DENVER SPRINGS                       | PH                  | negative net assets (fund balance)        |
| 172005 | SSH - KANSAS CITY                    | LTCH                | negative net assets (fund balance)        |
| 454124 | MESA SPRINGS                         | PH                  | negative net assets (fund balance)        |
| 034032 | COPPER SPRINGS                       | PH                  | negative net assets (fund balance)        |
| 100359 | SARASOTA MEMORIAL HOSPITAL VENICE    | STH                 | negative net assets (fund balance)        |
| 420086 | PRISMA HEALTH BAPTIST HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 491302 | CARILION GILES COMMUNITY HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 650001 | GUAM MEMORIAL HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 101311 | MADISON MEMORIAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 111332 | BROOKS COUNTY HOSPITAL               | CAH                 | negative net assets (fund balance)        |
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                | negative net assets (fund balance)        |
| 420106 | PH BAPTIST PARKRIDGE HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 370166 | WAGONER HOSPITAL AUTHORITY           | STH                 | negative net assets (fund balance)        |
| 420018 | PRISMA HEALTH RICHLAND HOSPITAL      | STH                 | negative net assets (fund balance)        |
| 670132 | METHODIST SOUTHLAKE MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 021312 | SAMUEL SIMMONDS MEMORIAL HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 250162 | OCHSNER MED CTR - HANCOCK            | STH                 | negative net assets (fund balance)        |
| 442010 | BAPTIST MEM RESTORATIVE CARE HOSP.   | LTCH                | negative net assets (fund balance)        |
| 050660 | USC NORRIS CANCER HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 371318 | FAIRFAX COMMUNITY HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 420109 | MCLEOD HEALTH CLARENDON              | STH                 | negative net assets (fund balance)        |
| 031309 | SAGE MEMORIAL HOSPITAL               | CAH                 | negative net assets (fund balance)        |
| 180066 | LOGAN MEMORIAL HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 250085 | MARION GENERAL HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 251333 | PEARL RIVER COUNTY HOSPITAL          | CAH                 | negative net assets (fund balance)        |
| 050002 | ST ROSE HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 130071 | ST. LUKES NAMPA MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 251313 | BAPTIST MEDICAL CENTER - YAZOO       | CAH                 | negative net assets (fund balance)        |
| 400137 | DOCTORS CENTER HOSPITAL DORADO       | STH                 | negative net assets (fund balance)        |
| 452114 | ATRIUM MEDICAL CENTER                | LTCH                | negative net assets (fund balance)        |
| 220116 | TUFTS MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 250104 | JEFF ANDERSON REGIONAL MEDICAL CENTE | STH                 | negative net assets (fund balance)        |
| 250117 | HIGHLAND COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 010044 | MARION REGIONAL MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 131310 | ST. LUKES JEROME LTD                 | CAH                 | negative net assets (fund balance)        |
| 250002 | TISHOMINGO HEALTH SERVICES           | STH                 | negative net assets (fund balance)        |
| 251315 | BAPTIST MEDICAL CENTER - LEAKE  INC. | CAH                 | negative net assets (fund balance)        |
| 251326 | JEFFERSON DAVIS GENERAL HOSPITAL     | CAH                 | negative net assets (fund balance)        |
| 251337 | TIPPAH COUNTY HOSPITAL               | CAH                 | negative net assets (fund balance)        |
| 371316 | STROUD REGIONAL MEDICAL CENTER       | CAH                 | negative net assets (fund balance)        |
| 070003 | DAY KIMBALL HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 250020 | WEBSTER HEALTH SERVICES              | STH                 | negative net assets (fund balance)        |
| 250123 | SINGING RIVER GULFPORT               | STH                 | negative net assets (fund balance)        |
| 251309 | FIELD MEMORIAL COMMUNITY HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 371314 | PHYSICIANS HOSPITAL AT ANADARKO      | CAH                 | negative net assets (fund balance)        |
| 221304 | NORTH ADAMS REGIONAL HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 251318 | NORTH SUNFLOWER COUNTY HOSPITAL      | CAH                 | negative net assets (fund balance)        |
| 371301 | PRAGUE COMMUNITY HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 230779 | STURGIS HOSPITAL  INC.               | STH                 | negative net assets (fund balance)        |
| 101307 | DOCTORS MEMORIAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 200041 | INLAND HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 251331 | BMH - CALHOUN                        | CAH                 | negative net assets (fund balance)        |
| 252014 | NORTH MISSISSIPPI SPECIALTY HOSPITAL | LTCH                | negative net assets (fund balance)        |
| 452022 | SSH - DALLAS  INC.                   | LTCH                | negative net assets (fund balance)        |
| 190318 | ACADIAN MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 501338 | SNOQUALMIE VALLEY HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 190086 | NORTH LOUISIANA MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 030148 | NORTHWEST MEDICAL CENTER SAHUARITA   | STH                 | negative net assets (fund balance)        |
| 193099 | OCHSNER REHABILITATION HOSPITAL      | RH                  | negative net assets (fund balance)        |
| 252013 | ALLEGIANCE SPECIALTY HOSPITAL OF GRE | LTCH                | negative net assets (fund balance)        |
| 264030 | SIGNATURE PSYCH HOSPITAL             | PH                  | negative net assets (fund balance)        |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 | negative net assets (fund balance)        |
| 341316 | HIGHLANDS CASHIERS HOSPITAL          | CAH                 | negative net assets (fund balance)        |
| 341326 | MH ANGEL MEDICAL CENTER LLLP         | CAH                 | negative net assets (fund balance)        |
| 341329 | BLUE RIDGE REGIONAL HOSPITAL         | CAH                 | negative net assets (fund balance)        |
| 342018 | SSH - DURHAM                         | LTCH                | negative net assets (fund balance)        |
| 344036 | DAVIS REGIONAL MEDICAL CENTER        | PH                  | negative net assets (fund balance)        |
| 370097 | SOUTHWESTERN MEDICAL CENTER          | STH                 | negative net assets (fund balance)        |
| 430099 | REHAB & CRITICAL CARE HOSPITAL OF BL | STH                 | negative net assets (fund balance)        |
| 480002 | GOV. JUAN F. LUIS HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 044019 | SPRINGWOODS BEHAVIORAL               | PH                  | negative net assets (fund balance)        |
| 102023 | SSH - PALM BEACH  LLC                | LTCH                | negative net assets (fund balance)        |
| 150086 | ST ELIZABETH DEARBORN                | STH                 | negative net assets (fund balance)        |
| 190053 | OCHSNER AMERICAN LEGION HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 294016 | DESERT WINDS HOSPITAL                | PH                  | negative net assets (fund balance)        |
| 360082 | EUCLID HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 370099 | HILLCREST HOSPITAL CUSHING           | STH                 | negative net assets (fund balance)        |
| 370183 | HILLCREST HOSPITAL HENRYETTA         | STH                 | negative net assets (fund balance)        |
| 400006 | DOCTORS CENTER HOSPITAL SAN JUAN I   | STH                 | negative net assets (fund balance)        |
| 480001 | ROY L SCHNEIDER HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 500037 | TOPPENISH COMMUNITY HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 670010 | MAYHILL HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 030136 | ARIZONA GENERAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 030139 | ARIZONA GENERAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 050122 | DAMERON HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 050257 | GOOD SAMARITAN HOSPITAL-BAKERSFIELD  | STH                 | negative net assets (fund balance)        |
| 053041 | REHABILITATION HOSPITAL OF SOUTHERN  | RH                  | negative net assets (fund balance)        |
| 054153 | OCEAN VIEW PSYCHIATRIC FACILITY      | PH                  | negative net assets (fund balance)        |
| 060126 | BANNER FORT COLLINS MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 153037 | SOUTHERN INDIANA REHAB HOSPITAL      | RH                  | negative net assets (fund balance)        |
| 351329 | SANFORD HILLSBORO                    | CAH                 | negative net assets (fund balance)        |
| 370094 | SSM HEALTH ST ANTHONY HOSPITAL - MID | STH                 | negative net assets (fund balance)        |
| 400132 | DOCTORS CENTER HOSPITAL CAROLINA     | STH                 | negative net assets (fund balance)        |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | negative net assets (fund balance)        |
| 500139 | CAPITAL MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 030088 | BANNER BAYWOOD MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 030115 | BANNER ESTRELLA MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 040164 | UNITY HEALTH - JACKSONVILLE          | STH                 | negative net assets (fund balance)        |
| 050013 | ADVENTIST HEALTH ST. HELENA          | STH                 | negative net assets (fund balance)        |
| 050239 | ADVENTIST HEALTH GLENDALE            | STH                 | negative net assets (fund balance)        |
| 050785 | DOCS SURGICAL HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 050854 | ANAHEIM COMMUNITY HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 054151 | AURORA SANTA ROSA BEHAVIORAL HEALTH  | PH                  | negative net assets (fund balance)        |
| 054158 | ALISO RIDGE BEHAVIORAL HEALTH        | PH                  | negative net assets (fund balance)        |
| 054159 | SACRAMENTO BEHAVIORAL HEALTHCARE     | PH                  | negative net assets (fund balance)        |
| 060001 | NORTH COLORADO MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 150059 | RIVERVIEW HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 150193 | FRANCISCAN HEALTH ORTHOPEDIC CARMEL  | STH                 | negative net assets (fund balance)        |
| 171373 | ALLEN COUNTY REGIONAL HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 190308 | ST. BERNARD PARISH HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 194031 | RIVER OAKS HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 194107 | BATON ROUGE BEHAVIORAL HOSPITAL      | PH                  | negative net assets (fund balance)        |
| 200034 | ST. MARYS REGIONAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 320091 | THREE CROSSES REGIONAL HOSPITAL      | STH                 | negative net assets (fund balance)        |
| 331304 | MARGARETVILLE HOSPITAL               | CAH                 | negative net assets (fund balance)        |
| 360234 | MERCY HEALTH WEST HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 361327 | CHWC-MONTPELIER                      | CAH                 | negative net assets (fund balance)        |
| 423034 | MIDLANDS REGIONAL REHABILITATION HOS | RH                  | negative net assets (fund balance)        |
| 423036 | LEXINGTON REGIONAL REHABILITATION HO | RH                  | negative net assets (fund balance)        |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 454129 | GEORGETOWN BEHAVIORAL HEALTH         | PH                  | negative net assets (fund balance)        |
| 454139 | SUN BEHAVIORAL HOUSTON               | PH                  | negative net assets (fund balance)        |
| 454161 | MC MENTAL HEALTH WELLNESS FRISCO     | PH                  | negative net assets (fund balance)        |
| 463027 | NORTHERN UTAH REHABILITATION HOSPITA | RH                  | negative net assets (fund balance)        |
| 490067 | BON SECOURS SOUTHSIDE MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 490097 | SOUTHERN VIRGINIA REGIONAL MED. CTR. | STH                 | negative net assets (fund balance)        |
| 500015 | MULTICARE AUBURN MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 501308 | COULEE MEDICAL CENTER                | CAH                 | negative net assets (fund balance)        |
| 521328 | MARSHFIELD MEDICAL CENTER-LADYSMITH  | CAH                 | negative net assets (fund balance)        |
| 670069 | METHODIST MCKINNEY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 030155 | EXCEPTIONAL HLTH CARE BULLHEAD CITY  | STH                 | negative net assets (fund balance)        |
| 041331 | OZARKS COMMUNITY HOSPITAL OF GRAVETT | CAH                 | negative net assets (fund balance)        |
| 041333 | SEVIER COUNTY MEDICAL CENTER         | CAH                 | negative net assets (fund balance)        |
| 050133 | ADVENTIST HEALTH AND RIDEOUT         | STH                 | negative net assets (fund balance)        |
| 050194 | WATSONVILLE COMMUNITY HOSPTIAL       | STH                 | negative net assets (fund balance)        |
| 050204 | PALMDALE REGIONAL MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 050236 | ADVENTIST HEALTH SIMI VALLEY         | STH                 | negative net assets (fund balance)        |
| 054077 | AURORA VISTA DEL MAR BHS             | PH                  | negative net assets (fund balance)        |
| 054155 | BAKERSFIELD BEHAVIORAL HEALTHCARE HO | PH                  | negative net assets (fund balance)        |
| 111314 | LIFEBRITE COMMUNITY HOSPITAL OF EARL | CAH                 | negative net assets (fund balance)        |
| 150024 | ESKENAZI HEALTH                      | STH                 | negative net assets (fund balance)        |
| 170197 | KANSAS MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 171322 | HAMILTON COUNTY HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 171323 | STAFFORD COUNTY HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 180779 | CRITTENDEN COMMUNITY HOSPITAL LLC    | STH                 | negative net assets (fund balance)        |
| 190039 | WEST JEFFERSON MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 190256 | DOCTORS HOSPITAL OF SLIDELL LLC      | STH                 | negative net assets (fund balance)        |
| 190270 | SOUTHERN SURGICAL HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 210016 | AHC WHITE OAK MEDICAL CENTER         | STH                 | negative net assets (fund balance)        |
| 250783 | PERRY COUNTY GENERAL HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 254013 | OCEANS BEHAVIORAL HOSPITAL TUPELO    | PH                  | negative net assets (fund balance)        |
| 260105 | SSM SAINT LOUIS UNIVERSITY HOSPITAL  | STH                 | negative net assets (fund balance)        |
| 271389 | BIG SKY MEDICAL CENTER               | CAH                 | negative net assets (fund balance)        |
| 294015 | RENO BEHAVIORAL HEALTHCARE HOSPITAL  | PH                  | negative net assets (fund balance)        |
| 310025 | BAYONNE MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 320090 | SANTA FE MEDICAL CENTER              | STH                 | negative net assets (fund balance)        |
| 330014 | JAMAICA HOSPITAL MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 330169 | MOUNT SINAI HEALTH SYSTEM-BETH ISRAE | STH                 | negative net assets (fund balance)        |
| 330208 | ST. JOHNS RIVERSIDE HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 360172 | MERCY REGIONAL MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 361310 | MERCY HEALTH-WILLARD HOSPITAL LLC    | CAH                 | negative net assets (fund balance)        |
| 361311 | HARRISON COMMUNITY HOSPITAL          | CAH                 | negative net assets (fund balance)        |
| 364056 | ASSURANCE HEALTH CINCINNATI          | PH                  | negative net assets (fund balance)        |
| 400130 | HOSPITAL METROPOLITANO DE LA MONTANA | STH                 | negative net assets (fund balance)        |
| 451389 | PECOS COUNTY MEMORIAL HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 452118 | HOUSTON METHODIST ST. CATHERINE LTAC | LTCH                | negative net assets (fund balance)        |
| 454132 | SAN ANTONIO BEHAVIORAL HEALTHCARE    | PH                  | negative net assets (fund balance)        |
| 454135 | HOUSTON BEHAVIORAL HEALTHCARE        | PH                  | negative net assets (fund balance)        |
| 454149 | PERIMETER BEHAVIORAL HOSPITAL OF DAL | PH                  | negative net assets (fund balance)        |
| 454154 | OCEANS BEHAVIORAL HOSPITAL AMARILLO  | PH                  | negative net assets (fund balance)        |
| 500044 | DEACONESS MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 520215 | MARSHFIELD MEDICAL CENTER - RIVER RE | STH                 | negative net assets (fund balance)        |
| 673027 | CENTRAL TEXAS REHABILITATION HOSPITA | RH                  | negative net assets (fund balance)        |
| 673056 | WARM SPRINGS REHAB VICTORIA          | RH                  | negative net assets (fund balance)        |
| 011304 | OCHSNER CHOCTAW GENERAL              | CAH                 | negative net assets (fund balance)        |
| 011307 | MEDICAL CENTER BARBOUR               | CAH                 | negative net assets (fund balance)        |
| 034038 | PHOENIX MEDICAL PSYCHIATRIC HOSPITAL | PH                  | negative net assets (fund balance)        |
| 041302 | DARDANELLE HOSPITAL                  | CAH                 | negative net assets (fund balance)        |
| 044020 | VISTA HEALTH TEXARKANA               | PH                  | negative net assets (fund balance)        |
| 050058 | GLENDALE MEMORIAL HOSPITAL & HLTH CT | STH                 | negative net assets (fund balance)        |
| 050089 | COMMUNITY HOSPITAL OF SAN BERNARDINO | STH                 | negative net assets (fund balance)        |
| 050127 | WOODLAND HEALTHCARE                  | STH                 | negative net assets (fund balance)        |
| 050152 | SAINT FRANCIS MEMORIAL HOSPITAL      | STH                 | negative net assets (fund balance)        |
| 050588 | SAN DIMAS COMMUNITY HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 050684 | MENIFEE VALLEY MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 050697 | PATIENTS HOSPITAL OF REDDING         | STH                 | negative net assets (fund balance)        |
| 050704 | MISSION COMMUNITY HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 050771 | COAST PLAZA HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 050780 | FOOTHILL REG MEDICAL CENTER          | STH                 | negative net assets (fund balance)        |
| 050784 | ADVENTIST HEALTH TULARE              | STH                 | negative net assets (fund balance)        |
| 051306 | GLENN MEDICAL CENTER                 | CAH                 | negative net assets (fund balance)        |
| 051325 | ADVENTIST HEALTH MENDOCINO COAST     | CAH                 | negative net assets (fund balance)        |
| 051338 | COALINGA REGIONAL MEDICAL CENTER     | CAH                 | negative net assets (fund balance)        |
| 052043 | KENTFIELD & SAN FRANCISCO SPECIALTY  | LTCH                | negative net assets (fund balance)        |
| 070027 | MANCHESTER MEMORIAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 111336 | MOUNTAIN LAKES MEDICAL CENTER        | CAH                 | negative net assets (fund balance)        |
| 130074 | IDAHO FALLS COMMUNITY HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 131317 | BENEWAH COMMUNITY HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 140209 | METHODIST MEDICAL CTR OF ILLINOIS    | STH                 | negative net assets (fund balance)        |
| 150069 | KINGS DAUGHTERS HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 190005 | UNIVERSITY MEDICAL CTR. AT NEW ORLEA | STH                 | negative net assets (fund balance)        |
| 190176 | EAST JEFFERSON GENERAL HOSPIAL       | STH                 | negative net assets (fund balance)        |
| 190303 | HAMMOND SURGICAL  LLC                | STH                 | negative net assets (fund balance)        |
| 190313 | NEW ORLEANS EAST HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 191320 | BIENVILLE MEDICAL CENTER             | CAH                 | negative net assets (fund balance)        |
| 194115 | REGIONS BEHAVIORAL HOSPITAL          | PH                  | negative net assets (fund balance)        |
| 251322 | OCHSNER LAIRD HOSPITAL               | CAH                 | negative net assets (fund balance)        |
| 251335 | OCHSNER STENNIS HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 251339 | QUITMAN COMMUNITY HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 252004 | OCHSNER SPECIALTY HOSPITAL           | LTCH                | negative net assets (fund balance)        |
| 260011 | SSM HEALTH-ST. MARYS-JEFFERSON CITY  | STH                 | negative net assets (fund balance)        |
| 260160 | MERCY HOSPITAL STODDARD              | STH                 | negative net assets (fund balance)        |
| 280139 | GRAND ISLAND REGIONAL MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 294013 | DESERT PARKWAY BEHAVIORAL HEALTHCARE | PH                  | negative net assets (fund balance)        |
| 310016 | CHRIST HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 310040 | HOBOKEN UNIVERSITY MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 310044 | CAPITAL HEALTH MED CENTER - HOPEWELL | STH                 | negative net assets (fund balance)        |
| 310083 | EAST ORANGE GENERAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 330027 | NASSAU UNIVERSITY MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 330144 | IRA DAVENPORT MEMORIAL HOSPITAL  INC | STH                 | negative net assets (fund balance)        |
| 330158 | GOOD SAMARITAN HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 330205 | ST ANTHONYS COMMUNITY HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 340195 | NOVANT HEALTH BALLANTYNE MEDICAL CTR | STH                 | negative net assets (fund balance)        |
| 341314 | CAH #1 - WASHINGTON                  | CAH                 | negative net assets (fund balance)        |
| 360144 | SOUTH POINTE HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 363045 | LIBERTY REHABILITATION HOSPITAL      | RH                  | negative net assets (fund balance)        |
| 363047 | CINCINNATI REHABILITATION            | RH                  | negative net assets (fund balance)        |
| 390180 | CROZER CHESTER MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 400126 | HOSP. METROPOLITANO DE SAN GERMAN    | STH                 | negative net assets (fund balance)        |
| 410004 | ROGER WILLIAMS MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 410005 | OUR LADY OF FATIMA HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 441314 | LAUDERDALE COMMUNITY HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 441322 | HOUSTON COUNTY COMMUNITY HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 441323 | BIG SOUTH FORK MEDICAL CENTER        | CAH                 | negative net assets (fund balance)        |
| 444031 | KNOXVILLE CENTER FOR BEHAVIORAL MEDI | PH                  | negative net assets (fund balance)        |
| 450379 | DALLAS MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 450469 | WILSON N JONES REGIONAL MEDICAL CTR  | STH                 | negative net assets (fund balance)        |
| 451396 | MID COAST MEDICAL CENTER-CENTRAL     | CAH                 | negative net assets (fund balance)        |
| 454157 | OCEANS BEHAVIORAL HOSPITAL LUBBOCK   | PH                  | negative net assets (fund balance)        |
| 490140 | STAFFORD HOSPITAL                    | STH                 | negative net assets (fund balance)        |
| 501325 | FORKS COMMUNITY HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 510058 | CAMDEN-CLARK MEMORIAL HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 513025 | SENECA REHABILITATION HOSPITAL       | RH                  | negative net assets (fund balance)        |
| 521342 | INDIANHEAD MEDICAL CENTER            | CAH                 | negative net assets (fund balance)        |
| 650003 | GUAM REGIONAL MEDICAL CITY           | STH                 | negative net assets (fund balance)        |
| 670006 | THE HOSPITAL AT WESTLAKE MEDICAL CTR | STH                 | negative net assets (fund balance)        |
| 673035 | BIR AT FORT WORTH                    | RH                  | negative net assets (fund balance)        |
| 673073 | LONGVIEW REHABILITATION HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 673077 | TEXAS REHABILITATION HOSPITAL OF KEL | RH                  | negative net assets (fund balance)        |
| 743027 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | negative net assets (fund balance)        |
| 041306 | IZARD REGIONAL HOSPITAL              | CAH                 | negative net assets (fund balance)        |
| 063036 | DENVER REHABILITATION HOSPITAL  LLC  | RH                  | negative net assets (fund balance)        |
| 240004 | HENNEPIN COUNTY MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 330086 | THE MOUNT VERNON HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 390116 | SUBURBAN COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 450808 | NORTHWEST HILLS SURGICAL HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 452121 | CONTINUECARE HOSPITAL AT MEDICAL CEN | LTCH                | negative net assets (fund balance)        |
| 022001 | ALASKA SPECIALTY HOSPITAL  LLC       | LTCH                | negative net assets (fund balance)        |
| 034035 | AVENIR BEHAVIORAL HEALTH CENTER      | PH                  | negative net assets (fund balance)        |
| 034041 | AGAVE RIDGE BEHAVIORAL HOSPITAL      | PH                  | negative net assets (fund balance)        |
| 040781 | HELENA REGIONAL MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 050543 | COLLEGE HOSPITAL COSTA MESA          | STH                 | negative net assets (fund balance)        |
| 050590 | METHODIST HOSPITAL OF SACRAMENTO     | STH                 | negative net assets (fund balance)        |
| 054160 | RIVER VISTA BEHAVIORAL HEALTH        | PH                  | negative net assets (fund balance)        |
| 103066 | NORTH FLORIDA REHABILITATION HOSPITA | RH                  | negative net assets (fund balance)        |
| 140158 | INSIGHTS HOSPITAL AND MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 144043 | MONTROSE BEHAVIORAL HEALTH           | PH                  | negative net assets (fund balance)        |
| 174026 | CORTERRA OF WICHITA LLC              | PH                  | negative net assets (fund balance)        |
| 192057 | SAGE SPECIALTY & REHAB OF LAFAYETTE  | LTCH                | negative net assets (fund balance)        |
| 193079 | OASIS POINT REHABILITATION HOSPITAL  | RH                  | negative net assets (fund balance)        |
| 193094 | PATHWAY REHABILITATION HOSPITAL  LLC | RH                  | negative net assets (fund balance)        |
| 234044 | BRIGHTWELL BEHAVIORAL HEALTH         | PH                  | negative net assets (fund balance)        |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 294016 | THRIVE BEHAVIORAL HEALTH             | PH                  | negative net assets (fund balance)        |
| 330006 | ST. JOSEPHS MEDICAL CENTER           | STH                 | negative net assets (fund balance)        |
| 330046 | MOUNT SINAI ST. LUKES ROOSEVELT HOSP | STH                 | negative net assets (fund balance)        |
| 330221 | WYCKOFF HEIGHTS MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 330233 | BROOKDALE HOSPITAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 330350 | UNIVERSITY HOSPITAL AT DOWNSTATE     | STH                 | negative net assets (fund balance)        |
| 331317 | LEWIS COUNTY GENERAL HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 334022 | BRYLIN HOSPITALS                     | PH                  | negative net assets (fund balance)        |
| 364065 | GLENWOOD BEHAVIORAL HEALTH HOSPITAL  | PH                  | negative net assets (fund balance)        |
| 364066 | ASSURANCE HEALTH TOLEDO              | PH                  | negative net assets (fund balance)        |
| 370201 | SURGICAL HOSPITAL OF OKLAHOMA        | STH                 | negative net assets (fund balance)        |
| 370240 | INTEGRIS COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 371300 | ATOKA COUNTY MEDICAL CENTER          | CAH                 | negative net assets (fund balance)        |
| 372019 | CORNERSTONE SPECIALTY SHAWNEE        | LTCH                | negative net assets (fund balance)        |
| 394062 | HAVEN BEHAVIORAL SVCS OF W CHESTER   | PH                  | negative net assets (fund balance)        |
| 452096 | LAREDO SPECIALTY HOSPITAL            | LTCH                | negative net assets (fund balance)        |
| 453319 | TEXAS CHILDRENS HOSPITAL N AUSTIN    | CH                  | negative net assets (fund balance)        |
| 454126 | DALLAS BEHAVIORAL HEALTHCARE         | PH                  | negative net assets (fund balance)        |
| 462004 | KPC PROMISE HOSPITAL OF SALT LAKE    | LTCH                | negative net assets (fund balance)        |
| 492012 | INOVA SPECIALTY HOSPITAL             | LTCH                | negative net assets (fund balance)        |
| 510002 | GREENBRIER VALLEY MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 510029 | THOMAS MEMORIAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 510030 | DAVIS MEMORIAL HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 670321 | ADHC                                 | STH                 | negative net assets (fund balance)        |
| 673048 | TEXAS REHABILITATION HOSPITAL OF FT. | RH                  | negative net assets (fund balance)        |
| 033046 | CLEARSKY REHABILIATION HOSPITAL OF W | RH                  | negative net assets (fund balance)        |
| 064029 | JOHNSTOWN HEIGHTS BEHAVIORAL HEALTH  | PH                  | negative net assets (fund balance)        |
| 102020 | SSH -TALLAHASSEE  INC.               | LTCH                | negative net assets (fund balance)        |
| 184018 | BELLEFONTE HOSPITAL AND RECOVERY CEN | PH                  | negative net assets (fund balance)        |
| 192004 | KPC PROMISE HOSPITAL OF BATON ROUGE  | LTCH                | negative net assets (fund balance)        |
| 194007 | NORTHLAKE BEHAVIORAL HEALTH SYSTEM   | PH                  | negative net assets (fund balance)        |
| 194088 | ST. JAMES BEHAVIORAL HEALTH HOSP     | PH                  | negative net assets (fund balance)        |
| 194120 | STONEBRIDGE BEHAVIORAL HOSPITAL      | PH                  | negative net assets (fund balance)        |
| 224044 | AURORA WESTBOROUGH BHS               | PH                  | negative net assets (fund balance)        |
| 252007 | SSH - JACKSON INC                    | LTCH                | negative net assets (fund balance)        |
| 264035 | MARYLAND HEIGHTS CENTER FOR BH       | PH                  | negative net assets (fund balance)        |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 320009 | LOVELACE MEDICAL CENTER- DOWNTOWN    | STH                 | negative net assets (fund balance)        |
| 360026 | GREENE MEMORIAL HOSPITAL  INC.       | STH                 | negative net assets (fund balance)        |
| 360132 | KETTERING HEALTH HAMILTON            | STH                 | negative net assets (fund balance)        |
| 440238 | HAYWOOD COUNTY COMMUNITY HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | negative net assets (fund balance)        |
| 454151 | MEDICAL BEHAVIORAL HOSPITAL OF CLEAR | PH                  | negative net assets (fund balance)        |
| 510093 | MON HEALTH MARION NEIGHBORHOOD HOSPI | STH                 | negative net assets (fund balance)        |
| 520214 | ASCENSION WISCONSIN EMERUS MENOMONEE | STH                 | negative net assets (fund balance)        |
| 670054 | FOUNDATION SURGICAL OF SAN ANTONIO   | STH                 | negative net assets (fund balance)        |
| 670115 | CLEVELAND EMERGENCY HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 670267 | THE WOODLANDS SPECIALTY HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 670326 | BRUSHY CREEK FAMILY HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 673088 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  | negative net assets (fund balance)        |
| 743025 | EVEREST REHABILITATION HOSPITAL SAN  | RH                  | negative net assets (fund balance)        |
| 321313 | REHOBOTH MCKINLEY CHRISTIAN HOSPITAL | CAH                 | negative net assets (fund balance)        |
| 452111 | ATRIUM MEDICAL CENTER                | LTCH                | negative net assets (fund balance)        |
| 524041 | WILLOW CREEK BEHAVIORAL HEALTH       | PH                  | negative net assets (fund balance)        |
| 063039 | PAM HEALTH REHAB HOSPITAL OF GREELEY | RH                  | negative net assets (fund balance)        |
| 523032 | CLEARSKY REHABILIATION HOSPITAL OF K | RH                  | negative net assets (fund balance)        |
| 673089 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  | negative net assets (fund balance)        |
| 040782 | SMC MEDICAL CENTER                   | STH                 | negative net assets (fund balance)        |
| 342017 | ASHEVILLE SPECIALTY HOSPITAL  LLC    | LTCH                | negative net assets (fund balance)        |
| 451340 | SHAMROCK GENERAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 224047 | WESTERN MASSACHUSETTS BEHAVIORAL HOS | PH                  | negative net assets (fund balance)        |
| 380029 | SILVERTON HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 030152 | MARICOPA COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 050782 | CASA COLINA HOSPITAL AND CENTERS FOR | STH                 | negative net assets (fund balance)        |
| 394058 | BERWICK HOSPITAL CENTER              | PH                  | negative net assets (fund balance)        |
| 452060 | KPC PROMISE HOSPITAL OF AMARILLO LLC | LTCH                | negative net assets (fund balance)        |
| 460054 | CACHE VALLEY HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 400128 | HOSPITAL METRO HATO REY  INC.        | STH                 | negative net assets (fund balance)        |
| 452122 | EL PASO LTAC HOSPITAL                | LTCH                | negative net assets (fund balance)        |
| 033043 | REUNION REHABILITATION HOSPITAL PHOE | RH                  | negative net assets (fund balance)        |
| 192006 | CORNERSTONE SPECIALTY BOSSIER CITY   | LTCH                | negative net assets (fund balance)        |
| 103061 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | negative net assets (fund balance)        |
| 170199 | MINIMALLY INVASIVE SURGERY HOSPITAL  | STH                 | negative net assets (fund balance)        |
| 363046 | PAM HEALTH REHAB HOSP OF MIAMISBURG  | RH                  | negative net assets (fund balance)        |
| 524043 | GRANITE HILLS HOSPITAL               | PH                  | negative net assets (fund balance)        |
| 040153 | WADLEY MEDICAL CENTER AT HOPE        | STH                 | negative net assets (fund balance)        |
| 063038 | REUNION REHABILITATION HOSPITAL INVE | RH                  | negative net assets (fund balance)        |
| 330411 | UNITY SPECIALITY HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 454159 | CEDAR HILLS BEHAVIORAL               | PH                  | negative net assets (fund balance)        |
| 070012 | ROCKVILLE GENERAL HOSPITAL  INC.     | STH                 | negative net assets (fund balance)        |
| 330405 | HELEN HAYES HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 394061 | WYOMING VALLEY BEHAVIORAL HEALTH     | PH                  | negative net assets (fund balance)        |
| 140210 | HARRISBURG MEDICAL CENTER  INC.      | STH                 | negative net assets (fund balance)        |
| 190090 | WINN PARISH MEDICAL CENTER           | STH                 | negative net assets (fund balance)        |
| 373035 | PAM REHAB HOSPITAL OF TULSA          | RH                  | negative net assets (fund balance)        |
| 053044 | BAKERSFIELD REHABILITATION HOSPITAL  | RH                  | negative net assets (fund balance)        |
| 053045 | 10240 SACRAMENTO REHABILITATION HOSP | RH                  | negative net assets (fund balance)        |
| 053047 | 10220 STOCKTON REGIONAL REHABILITATI | RH                  | negative net assets (fund balance)        |
| 160089 | OTTUMWA REGIONAL HEALTH CENTER       | STH                 | negative net assets (fund balance)        |
| 194056 | COMMUNITY CARE HOSPITAL              | PH                  | negative net assets (fund balance)        |
| 194121 | FREEDOM BEHAVIORAL HOSPITAL OF LEESV | PH                  | negative net assets (fund balance)        |
| 312024 | SILVER LAKE HOSPITAL LTACH           | LTCH                | negative net assets (fund balance)        |
| 190106 | OAKDALE COMMUNITY HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 154071 | ETHAN CROSSING OF INDIANAPOLIS       | PH                  | negative net assets (fund balance)        |
| 371334 | CARNEGIE TRI-COUNTY MUNICIPAL HOSPIT | CAH                 | negative net assets (fund balance)        |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | negative net assets (fund balance)        |
| 012014 | NORTH ALABAMA SPECIALTY HOSPITAL     | LTCH                | negative net assets (fund balance)        |
| 030153 | EAST VALLEY ER AND HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 364068 | HUBER HEIGHTS HOLDINGS LLC           | PH                  | negative net assets (fund balance)        |
| 450833 | ENNIS REGIONAL MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 050506 | ADVENTIST HEALTH SIERRA VISTA        | STH                 | negative net assets (fund balance)        |
| 330224 | HEALTHALLIANCE HOSPITAL MARYS AVE CA | STH                 | negative net assets (fund balance)        |
| 030037 | TEMPE ST. LUKES HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 030121 | MOUNTAIN VISTA MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 251330 | FRANKLIN COUNTY HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 390035 | QUAKERTOWN COMMUNITY HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 190317 | OCHSNER LSU HEALTH - ST MARY MED CTR | STH                 | negative net assets (fund balance)        |
| 271307 | BENEFIS TETON MEDICAL CENTER         | CAH                 | negative net assets (fund balance)        |
| 164007 | CLIVE BEHAVORIAL HEALTH LLC          | PH                  | negative net assets (fund balance)        |
| 454152 | CANYON CREEK HOSPITAL                | PH                  | negative net assets (fund balance)        |
| 254011 | GULFPORT BEHAVIORAL HEALTH SYSTEM    | PH                  | negative net assets (fund balance)        |
| 180066 | THE MEDICAL CENTER AT RUSSELLVILLE   | STH                 | negative net assets (fund balance)        |
| 100029 | NORTH SHORE MEDICAL CENTER AND FMC   | STH                 | negative net assets (fund balance)        |
| 100053 | HIALEAH HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 100187 | PALMETTO GENERAL HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 450035 | ST JOSEPH MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 371338 | HARMON MEMORIAL HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 453035 | SA WARM SPRINGS REHAB HOSP           | RH                  | negative net assets (fund balance)        |
| 522008 | SSH - MADISON                        | LTCH                | negative net assets (fund balance)        |
| 673078 | SHANNON REHABILITATION HOSPITAL  AN  | RH                  | negative net assets (fund balance)        |
| 452100 | MESQUITE SPECIALTY HOSPITAL          | LTCH                | negative net assets (fund balance)        |
| 193058 | BASTROP REHABILITATION HOSPITAL      | RH                  | negative net assets (fund balance)        |
| 450678 | WHITE ROCK MEDICAL CENTER            | STH                 | negative net assets (fund balance)        |
| 363040 | REHABILITATION HOSPITAL OF NORTHWEST | RH                  | negative net assets (fund balance)        |
| 370004 | INTEGRIS MIAMI HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 052049 | KINDRED HOSPITAL RANCHO              | LTCH                | negative net assets (fund balance)        |
| 382004 | VIBRA SPECIALTY HOSP PORTLAND        | LTCH                | negative net assets (fund balance)        |
| 100291 | MELBOURNE REGIONAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 520107 | HOLY FAMILY MEMORIAL INC             | STH                 | negative net assets (fund balance)        |
| 180004 | MUHLENBERG COMMUNITY HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 390211 | SHARON REGIONAL HEALTH SYSTEM        | STH                 | negative net assets (fund balance)        |
| 052036 | KINDRED HOSPITAL SAN DIEGO           | LTCH                | negative net assets (fund balance)        |
| 191307 | DEQUINCY MEMORIAL HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 052034 | KINDRED HOSPITAL SAN FRANCISCO       | LTCH                | negative net assets (fund balance)        |
| 052035 | KINDRED HOSPITAL WESTMINSTER         | LTCH                | negative net assets (fund balance)        |
| 052037 | KINDRED HOSPITAL ONTARIO             | LTCH                | negative net assets (fund balance)        |
| 102013 | KINDRED HOSPITAL CENTRAL TAMPA       | LTCH                | negative net assets (fund balance)        |
| 152007 | KINDRED HOSPITAL INDIANAPOLIS        | LTCH                | negative net assets (fund balance)        |
| 182001 | KINDRED HOSPITAL LOUISVILLE          | LTCH                | negative net assets (fund balance)        |
| 262018 | KINDRED HOSPITAL NORTHLAND           | LTCH                | negative net assets (fund balance)        |
| 442007 | KINDRED HOSPITAL CHATTANOOGA         | LTCH                | negative net assets (fund balance)        |
| 330332 | ST. JOSEPH HOSPITAL                  | STH                 | negative net assets (fund balance)        |
| 330401 | ST. CATHERINE OF SIENA MEDICAL CENTE | STH                 | negative net assets (fund balance)        |
| 462005 | UTAH VALLEY SPECIALTY HOSPITAL       | LTCH                | negative net assets (fund balance)        |
| 104080 | CORAL SHORES BEHAVIORAL HEALTH       | PH                  | negative net assets (fund balance)        |
| 011305 | ST. VINCENTS BLOUNT                  | CAH                 | negative net assets (fund balance)        |
| 041316 | SMC MEDICAL CENTER                   | CAH                 | negative net assets (fund balance)        |
| 511307 | GRAFTON CITY HOSPITAL                | CAH                 | negative net assets (fund balance)        |
| 104071 | THE VINES HOSPITAL                   | PH                  | negative net assets (fund balance)        |
| 241321 | GRACEVILLE HEALTH CENTER             | CAH                 | negative net assets (fund balance)        |
| 340060 | UNC ROCKINGHAM HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 060129 | UCHEALTH BROOMFIELD HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 060132 | UCHEALTH HIGHLANDS RANCH HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 364049 | DUBLIN SPRINGS                       | PH                  | negative net assets (fund balance)        |
| 364051 | BECKETT SPRINGS                      | PH                  | negative net assets (fund balance)        |
| 060130 | UCHEALTH GRANDVIEW HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 341328 | MURPHY MEDICAL CENTER                | CAH                 | negative net assets (fund balance)        |
| 011306 | TANNER MEDICAL CENTER ALABAMA  INC.  | CAH                 | negative net assets (fund balance)        |
| 050136 | PETALUMA VALLEY HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 100363 | ADVENTHEALTH PALM COAST PARKWAY      | STH                 | negative net assets (fund balance)        |
| 390327 | WELLSPAN SURGERY AND REHAB HOSPITAL  | STH                 | negative net assets (fund balance)        |
| 390336 | HAMPDEN MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 394051 | PENNSYLVANIA PSYCHIATRIC INSTITUTE   | PH                  | negative net assets (fund balance)        |
| 420004 | MEDICAL UNIVERSITY OF SOUTH CAROLINA | STH                 | negative net assets (fund balance)        |
| 420026 | MUSC HEALTH COLUMBIA MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 420048 | MUSC HEALTH KERSHAW MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 502002 | KINDRED HOSPITAL FIRST HILL          | LTCH                | negative net assets (fund balance)        |
| 042013 | CONTINUED CARE HOSPITAL JONESBORO    | LTCH                | negative net assets (fund balance)        |
| 050082 | ST. JOHNS REGIONAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 060128 | UCHEALTH LONGS PEAK HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 102028 | SSH - THE VILLAGES                   | LTCH                | negative net assets (fund balance)        |
| 110781 | TAYLOR REGIONAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 121302 | KOHALA HOSPITAL                      | CAH                 | negative net assets (fund balance)        |
| 251319 | UNIVERSITY HOSPITAL & CLINICS - HOLM | CAH                 | negative net assets (fund balance)        |
| 340159 | PERSON MEMORIAL HOSPITAL INC         | STH                 | negative net assets (fund balance)        |
| 341311 | CHATHAM HOSPITAL  INC                | CAH                 | negative net assets (fund balance)        |
| 390156 | MERCY CATHOLIC MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 450610 | MEMORIAL HERMANN MEMORIAL CITY MEDIC | STH                 | negative net assets (fund balance)        |
| 670031 | ST. LUKES PATIENTS MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 670053 | ST. LUKES SUGAR LAND HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 060124 | ORTHOCOLORADO HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 140137 | GREENVILLE REGIONAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 160153 | MERCYONE SIOUXLAND MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 161321 | AVERA MERRILL PIONEER HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 320065 | COVENANT HEALTH HOBBS HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 390267 | FORBES REGIONAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 390334 | AHN WEXFORD HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 391304 | BUCKTAIL MEDICAL CENTER              | CAH                 | negative net assets (fund balance)        |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | negative net assets (fund balance)        |
| 452028 | KINDRED HOSPITAL TARRANT COUNTY      | LTCH                | negative net assets (fund balance)        |
| 490145 | STONESPRINGS HOSPITAL CENTER         | STH                 | negative net assets (fund balance)        |
| 040137 | ST VINCENT NORTH                     | STH                 | negative net assets (fund balance)        |
| 050124 | VERDUGO HILLS HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 050129 | ST. BERNARDINE MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 050191 | ST. MARY MEDICAL CENTER              | STH                 | negative net assets (fund balance)        |
| 050262 | RONALD REAGAN UCLA                   | STH                 | negative net assets (fund balance)        |
| 054009 | RESNICK NEUROPSYCHIATRIC HOSPITAL AT | PH                  | negative net assets (fund balance)        |
| 054123 | ST. JOSEPHS BEHAVIORAL HLTH CENTER   | PH                  | negative net assets (fund balance)        |
| 120007 | KUAKINI MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 151303 | ASCENSION ST. VINCENT JENNINGS       | CAH                 | negative net assets (fund balance)        |
| 170191 | UKHS GREAT BEND CAMPUS               | STH                 | negative net assets (fund balance)        |
| 291300 | MT. GRANT GENERAL HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 350070 | INNOVIS HEALTH                       | STH                 | negative net assets (fund balance)        |
| 351325 | ST. LUKES HOSPITAL                   | CAH                 | negative net assets (fund balance)        |
| 360014 | OBLENESS MEMORIAL HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 360348 | DUBLIN METHODIST HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | negative net assets (fund balance)        |
| 050454 | UCSF MEDICAL CENTER                  | STH                 | negative net assets (fund balance)        |
| 050599 | UC DAVIS MEDICAL CENTER              | STH                 | negative net assets (fund balance)        |
| 050770 | LLUMC MURRIETA                       | STH                 | negative net assets (fund balance)        |
| 151301 | ASCENSION ST. VINCENT RANDOLPH       | CAH                 | negative net assets (fund balance)        |
| 171348 | NORTON COUNTY HOSPITAL               | CAH                 | negative net assets (fund balance)        |
| 231328 | ASCENSION ALLEGAN HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 261310 | SCOTLAND COUNTY MEMORIAL HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 390335 | ST LUKES HOSPITAL-CARBON CAMPUS      | STH                 | negative net assets (fund balance)        |
| 390339 | LANCASTER MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 394023 | BELMONT BEHAVIORAL HEALTHCARE        | PH                  | negative net assets (fund balance)        |
| 420019 | MUSC HEALTH CHESTER MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 670300 | METHODIST MIDLOTHIAN MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 060044 | ST. ELIZABETH HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 064001 | CO MENTAL HEALTH INSTITUTE - PUEBLO  | PH                  | negative net assets (fund balance)        |
| 080003 | ST. FRANCIS HOSPITAL  WILMINGTON     | STH                 | negative net assets (fund balance)        |
| 132001 | NORTHERN IDAHO ADVANCED CARE HOSPITA | LTCH                | negative net assets (fund balance)        |
| 193074 | UNITED MEDICAL HEALTHWEST -  NEW ORL | RH                  | negative net assets (fund balance)        |
| 250168 | UMMC-GRENADA                         | STH                 | negative net assets (fund balance)        |
| 262019 | HEARTLAND LONG TERM ACUTE CARE HOSPI | LTCH                | negative net assets (fund balance)        |
| 390330 | ST. LUKES HOSPITAL - MONROE CAMPUS   | STH                 | negative net assets (fund balance)        |
| 460003 | HOLY CROSS HOSPITAL - SALT LAKE      | STH                 | negative net assets (fund balance)        |
| 460041 | HOLY CROSS HOSPITAL - DAVIS          | STH                 | negative net assets (fund balance)        |
| 053309 | MEMORIALCARE MCWHLB                  | CH                  | negative net assets (fund balance)        |
| 171388 | BOB WILSON MEMORIAL HOSPITAL         | CAH                 | negative net assets (fund balance)        |
| 230117 | ASCENSION BORGESS HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 230208 | UM HEALTH-SPARROW CARSON             | STH                 | negative net assets (fund balance)        |
| 232034 | BORGESS-PIPP HEALTH CENTER           | LTCH                | negative net assets (fund balance)        |
| 290007 | UNIVERSITY MEDICAL CENTER            | STH                 | negative net assets (fund balance)        |
| 290012 | ST. ROSE DOMINICAN - DELIMA          | STH                 | negative net assets (fund balance)        |
| 290053 | ST. ROSE DOMINICAN - SAN MARTIN      | STH                 | negative net assets (fund balance)        |
| 381307 | HARNEY DISTRICT HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 390056 | PENN HIGHLANDS HUNTINGDON            | STH                 | negative net assets (fund balance)        |
| 390272 | VALLEY FORGE MEDICAL CENTER          | STH                 | negative net assets (fund balance)        |
| 393035 | GOOD SHEPHERD REHABILITATION HOSPITA | RH                  | negative net assets (fund balance)        |
| 040084 | SALINE MEMORIAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 050025 | UCSD MEDICAL CENTER                  | STH                 | negative net assets (fund balance)        |
| 050045 | EL CENTRO REGIONAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 140308 | MERCY CRYSTAL LAKE HOSP AND MED CTR  | STH                 | negative net assets (fund balance)        |
| 220066 | THE MERCY HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 371327 | OKEENE MUNICIPAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 390050 | ALLEGHENY GENERAL HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 390123 | POTTSTOWN MEMORIAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 390127 | PHOENIXVILLE HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 670075 | ST LUKES HOSPITAL AT THE VINTAGE     | STH                 | negative net assets (fund balance)        |
| 050373 | LOS ANGELES GENERAL MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 050376 | HARBOR-UCLA MEDICAL CENTER           | STH                 | negative net assets (fund balance)        |
| 050737 | GARFIELD MEDICAL CENTER              | STH                 | negative net assets (fund balance)        |
| 120005 | HILO MEDICAL CENTER                  | STH                 | negative net assets (fund balance)        |
| 121301 | KAU HOSPITAL                         | CAH                 | negative net assets (fund balance)        |
| 130003 | ST JOSEPH REGIONAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 140018 | MOUNT SINAI HOSPITAL MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 281310 | REGIONAL WEST GARDEN COUNTY HOSPITAL | CAH                 | negative net assets (fund balance)        |
| 451369 | GOLDEN PLAINS COMMUNITY HOSPITAL     | CAH                 | negative net assets (fund balance)        |
| 460051 | HOLY CROSS HOSPITAL - JORDAN VALLEY  | STH                 | negative net assets (fund balance)        |
| 500108 | ST JOSEPH MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 670059 | ST. LUKES LAKESIDE HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 034040 | VIA LINDA BEHAVIORAL HOSPITAL        | PH                  | negative net assets (fund balance)        |
| 050038 | SANTA CLARA VALLEY MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 050040 | LAC OLIVE VIEW/UCLA MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 050292 | RIVERSIDE UNIVERSITY HEALTH SYSTEM   | STH                 | negative net assets (fund balance)        |
| 050717 | RANCHO LOS AMIGOS NATL.REHAB.CTR.    | STH                 | negative net assets (fund balance)        |
| 064003 | COLORADO MENTAL HEALTH INST-FT LOGAN | PH                  | negative net assets (fund balance)        |
| 260102 | UNIVERSITY HEALTH LAKEWOOD MED CTR   | STH                 | negative net assets (fund balance)        |
| 390204 | NAZARETH HOSPITAL-PHILA  PA          | STH                 | negative net assets (fund balance)        |
| 394034 | THE HORSHAM CLINIC                   | PH                  | negative net assets (fund balance)        |
| 050228 | ZUCKERBERG SAN FRANCISCO GENERAL     | STH                 | negative net assets (fund balance)        |
| 330199 | METROPOLITAN HOSPITAL CENTER         | STH                 | negative net assets (fund balance)        |
| 390183 | MINERS MEMORIAL MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 060131 | UCHEALTH GREELEY HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | negative net assets (fund balance)        |
| 120019 | KONA COMMUNITY HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 160032 | MERCYONE NEWTON MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 390112 | WINDBER HOSPITAL  INC.               | STH                 | negative net assets (fund balance)        |
| 193070 | MMO REHAB AND WELLNESS CENTER        | RH                  | negative net assets (fund balance)        |
| 250049 | BEACHAM MEMORIAL HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 390110 | MEMORIAL MEDICAL CENTER              | STH                 | negative net assets (fund balance)        |
| 271303 | GRANITE COUNTY MEDICAL CENTER        | CAH                 | negative net assets (fund balance)        |
| 314011 | UNIVERSITY BEHAVIORAL HEALTHCARE     | PH                  | negative net assets (fund balance)        |
| 330140 | ST. JOSEPHS HOSPITAL HEALTH CENTER   | STH                 | negative net assets (fund balance)        |
| 360085 | THE OHIO STATE UNIVERSITY HOSPITAL   | STH                 | negative net assets (fund balance)        |
| 360118 | MEDCENTRAL HEALTH SYSTEM             | STH                 | negative net assets (fund balance)        |
| 360152 | DOCTORS HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 361320 | HOLZER MEDICAL CENTER JACKSON        | CAH                 | negative net assets (fund balance)        |
| 390237 | REGIONAL HOSPITAL OF SCRANTON        | STH                 | negative net assets (fund balance)        |
| 150195 | UCHICAGO MEDICINE NORTHWEST INDIANA  | STH                 | negative net assets (fund balance)        |
| 381309 | LAKE HEALTH DISTRICT                 | CAH                 | negative net assets (fund balance)        |
| 450211 | CHI ST LUKES HEALTH MEMORIAL LUFKIN  | STH                 | negative net assets (fund balance)        |
| 670783 | ST LUKES HEALTH MEMORIAL SAN AUGUST  | STH                 | negative net assets (fund balance)        |
| 040007 | ST VINCENT INFIRMARY MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 264034 | SOUTHEAST BEHAVIORAL HOSPITAL        | PH                  | negative net assets (fund balance)        |
| 452046 | HOUSTON HEALTHCARE SPECIALTY HOSP.   | LTCH                | negative net assets (fund balance)        |
| 310119 | UH - UNIVERSITY HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 241991 | BEACON HAVEN                         | RNMHC               | negative net assets (fund balance)        |
| 262013 | SSH - ST LOUIS INC.                  | LTCH                | negative net assets (fund balance)        |
| 364058 | SUN BEHAVIORAL COLUMBUS              | PH                  | negative net assets (fund balance)        |
| 380007 | LEGACY EMANUEL HOSPITAL & HEALTH CTR | STH                 | negative net assets (fund balance)        |
| 390162 | ST LUKES HOSPITAL - EASTON CAMPUS    | STH                 | negative net assets (fund balance)        |
| 403301 | UNIVERSITY PEDIATRIC HOSPITAL        | CH                  | negative net assets (fund balance)        |
| 150009 | CLARK MEMORIAL HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 390044 | READING HOSPITAL AND MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 440061 | WEST TN HEALTHCARE VOLUNTEER HOSPITA | STH                 | negative net assets (fund balance)        |
| 440072 | DYERSBURG REGIONAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 454029 | ASCENSION SETON SHOAL CREEK          | PH                  | negative net assets (fund balance)        |
| 341305 | SWAIN COUNTY HOSPITAL                | CAH                 | negative net assets (fund balance)        |
| 450659 | HOUSTON HEALTHCARE MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 673081 | REUNION REHABILITATION HOSPITAL ARLI | RH                  | negative net assets (fund balance)        |
| 214020 | J KENT MCNEW FAMILY MEDICAL CENTER   | PH                  | negative net assets (fund balance)        |
| 492009 | SSH - RICHMOND                       | LTCH                | negative net assets (fund balance)        |
| 673080 | REUNION REHABILITATION HOSPITAL PLAN | RH                  | negative net assets (fund balance)        |
| 344034 | DOROTHEA DIX BEHAVIORAL HEALTH       | PH                  | negative net assets (fund balance)        |
| 400004 | ASOCIACION HOSPITAL DEL MAESTRO      | STH                 | negative net assets (fund balance)        |
| 060009 | IH LUTHERAN HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 104082 | PALM POINT BEHAVIORAL HEALTHCARE     | PH                  | negative net assets (fund balance)        |
| 440159 | DELTA MEDICAL CENTER MEMPHIS         | STH                 | negative net assets (fund balance)        |
| 514009 | MILDRED MITCHELL-BATEMAN HOSPITAL    | PH                  | negative net assets (fund balance)        |
| 040153 | SW ARKANSAS REGIONAL MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 232039 | PIONEER SPECIALTY HOSPITAL           | LTCH                | negative net assets (fund balance)        |
| 033045 | REUNION REHABILITATION HOSPITAL PEOR | RH                  | negative net assets (fund balance)        |
| 523031 | GREEN BAY REHABILITATION HOSPITAL    | RH                  | negative net assets (fund balance)        |
| 064028 | DENVER SPRINGS                       | PH                  | negative net assets (fund balance)        |
| 252005 | SSH - GULF COAST                     | LTCH                | negative net assets (fund balance)        |
| 330219 | ERIE COUNTY MEDICAL CENTER           | STH                 | negative net assets (fund balance)        |
| 374026 | TULSA CENTER FOR BEHAVIORAL HEALTH   | PH                  | negative net assets (fund balance)        |
| 051334 | OJAI VALLEY COMMUNITY HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 132002 | VIBRA HOSPITAL OF BOISE              | LTCH                | negative net assets (fund balance)        |
| 452032 | VIBRA HOSPITAL OF CLEAR LAKE         | LTCH                | negative net assets (fund balance)        |
| 121300 | KAUAI VETERANS MEMORIAL HOSPITAL     | CAH                 | negative net assets (fund balance)        |
| 422006 | CONTINUECARE HOSP AT PALMETTO HEALTH | LTCH                | negative net assets (fund balance)        |
| 371335 | HASKELL REGIONAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 171342 | RUSH COUNTY MEMORIAL HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 032004 | CORNERSTONE SPECIALTY TUCSON         | LTCH                | negative net assets (fund balance)        |
| 192012 | RIVERSIDE HOSPITAL-EAST              | LTCH                | negative net assets (fund balance)        |
| 192031 | CORNERSTONE SPECIALTY WEST MONROE    | LTCH                | negative net assets (fund balance)        |
| 370112 | SEQUOYAH COUNTY CITY OF SALLISAW HOS | STH                 | negative net assets (fund balance)        |
| 443033 | QUILLEN REHABILITATION HOSPITAL  A   | RH                  | negative net assets (fund balance)        |
| 490116 | LEWISGALE HOSPITAL-PULASKI           | STH                 | negative net assets (fund balance)        |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | negative net assets (fund balance)        |
| 112006 | EMORY LONG TERM ACUTE CARE           | LTCH                | negative net assets (fund balance)        |
| 362023 | SSH - BOARDMAN INC                   | LTCH                | negative net assets (fund balance)        |
| 454124 | MESA SPRINGS                         | PH                  | negative net assets (fund balance)        |
| 042010 | CORNERSTONE SPECIALTY LITTLE ROCK    | LTCH                | negative net assets (fund balance)        |
| 102029 | SSH - FORT MYERS                     | LTCH                | negative net assets (fund balance)        |
| 193031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | negative net assets (fund balance)        |
| 251302 | MONROE REGIONAL HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 252003 | SSH - BELHAVEN                       | LTCH                | negative net assets (fund balance)        |
| 452101 | SOLARA SPECIALTY HARLINGEN           | LTCH                | negative net assets (fund balance)        |
| 032002 | SSH - TUCSON                         | LTCH                | negative net assets (fund balance)        |
| 052050 | KINDRED HOSPITAL SOUTH BAY           | LTCH                | negative net assets (fund balance)        |
| 112004 | SSH - ES MIDTOWN ATLANTA             | LTCH                | negative net assets (fund balance)        |
| 140062 | PALOS COMMUNITY HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 264012 | CENTERPOINTE HOSPITAL                | PH                  | negative net assets (fund balance)        |
| 362026 | SSH - CLEVELAND                      | LTCH                | negative net assets (fund balance)        |
| 372007 | SSH - TULSA / MIDTOWN LLC            | LTCH                | negative net assets (fund balance)        |
| 450403 | MEDICAL CITY MCKINNEY                | STH                 | negative net assets (fund balance)        |
| 452073 | KINDRED HOSPITAL SAN ANTONIO CENTRAL | LTCH                | negative net assets (fund balance)        |
| 452107 | CORNERSTONE SPECIALTY CONROE         | LTCH                | negative net assets (fund balance)        |
| 454094 | MEDICAL CITY GREEN OAKS HOSPITAL     | PH                  | negative net assets (fund balance)        |
| 512003 | CORNERSTONE SPECIALTY HUNTINGTON     | LTCH                | negative net assets (fund balance)        |
| 670322 | LEGENT SURGICAL HOSPITAL PLANO       | STH                 | negative net assets (fund balance)        |
| 112018 | LANDMARK HOSPITAL OF SAVANNAH        | LTCH                | negative net assets (fund balance)        |
| 180130 | BAPTIST HEALTH LOUISVILLE            | STH                 | negative net assets (fund balance)        |
| 262010 | KINDRED HOSPITAL ST. ANTHONY         | LTCH                | negative net assets (fund balance)        |
| 512005 | SSH WEIRTON                          | LTCH                | negative net assets (fund balance)        |
| 192007 | BRIDGEPOINT CONTINUING CARE HOSPITAL | LTCH                | negative net assets (fund balance)        |
| 194103 | SEASIDE HEALTH SYSTEM                | PH                  | negative net assets (fund balance)        |
| 150044 | BAPTIST HEALTH FLOYD                 | STH                 | negative net assets (fund balance)        |
| 222046 | VIBRA HOSPITAL OF WESTERN MASSACHUSE | LTCH                | negative net assets (fund balance)        |
| 362033 | KINDRED HOSPITAL DAYTON              | LTCH                | negative net assets (fund balance)        |
| 371340 | MEMORIAL HOSPITAL OF TEXAS COUNTY    | CAH                 | negative net assets (fund balance)        |
| 452016 | KINDRED HOSPITAL SAN ANTONIO         | LTCH                | negative net assets (fund balance)        |
| 452075 | KINDRED HOSPITAL CLEAR LAKE          | LTCH                | negative net assets (fund balance)        |
| 670265 | LEGENT ORTHOPEDIC HOSPITAL CARROLLTO | STH                 | negative net assets (fund balance)        |
| 084005 | SUN BEHAVIORAL DELAWARE  LLC         | PH                  | negative net assets (fund balance)        |
| 162001 | SSH - QUAD CITIES  INC.              | LTCH                | negative net assets (fund balance)        |
| 373037 | TULSA REHABILITATION HOSPITAL        | RH                  | negative net assets (fund balance)        |
| 122001 | LEAHI HOSPITAL                       | LTCH                | negative net assets (fund balance)        |
| 104085 | BOYNTON BEACH FLORIDA BEHAVIORAL HEA | PH                  | negative net assets (fund balance)        |
| 062014 | VIBRA HOSPITAL DENVER                | LTCH                | negative net assets (fund balance)        |
| 154066 | BRIGHTWELL BEHAVIORAL HEALTH         | PH                  | negative net assets (fund balance)        |
| 192008 | SAGE SPECIALTY CARE HOSPITAL         | LTCH                | negative net assets (fund balance)        |
| 192010 | INTENSIVE SPECIALTY HOSPITAL         | LTCH                | negative net assets (fund balance)        |
| 454006 | TERRELL STATE HOSPITAL               | PH                  | negative net assets (fund balance)        |
| 454008 | NTSH - WITCHITA FALLS & VERNON       | PH                  | negative net assets (fund balance)        |
| 454011 | SAN ANTONIO STATE HOSPITAL           | PH                  | negative net assets (fund balance)        |
| 454088 | RIO GRANDE STATE CENTER              | PH                  | negative net assets (fund balance)        |
| 150047 | LUTHERAN DOWNTOWN HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 454000 | BIG SPRING STATE HOSPITAL            | PH                  | negative net assets (fund balance)        |
| 410013 | THE WESTERLY HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 450644 | HCA HOUSTON HEALTHCARE WEST          | STH                 | negative net assets (fund balance)        |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  | negative net assets (fund balance)        |
| 262020 | LANDMARK HOSPITAL OF COLUMBIA  LLC   | LTCH                | negative net assets (fund balance)        |
| 501311 | EAST ADAMS RURAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 174025 | ANEW HEALTH                          | PH                  | negative net assets (fund balance)        |
| 063303 | CHCO - COLORADO SPRINGS              | CH                  | negative net assets (fund balance)        |
| 100002 | BETHESDA HOSPITAL                    | STH                 | negative net assets (fund balance)        |
| 152014 | SSH - EVANSVILLE  LLC.               | LTCH                | negative net assets (fund balance)        |
| 422005 | VIBRA HOSPITAL OF CHARLESTON  LLC    | LTCH                | negative net assets (fund balance)        |
| 100360 | HCA FLORIDA UNIVERSITY HOSPITAL      | STH                 | negative net assets (fund balance)        |
| 413026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | negative net assets (fund balance)        |
| 042011 | ADVANCED CARE HOSPITAL OF WHITE CO.  | LTCH                | negative net assets (fund balance)        |
| 010128 | JACKSON MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 164006 | EAGLE VIEW BEHAVIORAL HEALTH         | PH                  | negative net assets (fund balance)        |
| 450669 | MEDICAL CITY LEWISVILLE              | STH                 | negative net assets (fund balance)        |
| 371326 | ALLIANCEHEALTH MADILL                | CAH                 | negative net assets (fund balance)        |
| 450822 | MEDICAL CITY LAS COLINAS             | STH                 | negative net assets (fund balance)        |
| 452044 | LIFECARE SPEC HOSP OF NORTH TEXAS    | LTCH                | negative net assets (fund balance)        |
| 450670 | HCA HOUSTON HEALTHCARE TOMBALL       | STH                 | negative net assets (fund balance)        |
| 454119 | CARROLLTON SPRINGS                   | PH                  | negative net assets (fund balance)        |
| 670106 | HCA HOUSTON HEALTHCARE PEARLAND      | STH                 | negative net assets (fund balance)        |
| 400127 | ADMIN DE SERVICIOS MEDICOS DE PR     | STH                 | negative net assets (fund balance)        |
| 454133 | CROSS CREEK HOSPITAL                 | PH                  | negative net assets (fund balance)        |
| 490117 | CARILION TAZEWELL COMMUNITY HOSPITAL | STH                 | negative net assets (fund balance)        |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 454121 | AUSTIN OAKS HOSPITAL                 | PH                  | negative net assets (fund balance)        |
| 454131 | WESTPARK SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 454144 | WOODLAND SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 260027 | AM 1 RESEARCH MED CTR                | STH                 | negative net assets (fund balance)        |
| 032006 | PHOENIX SPECIALTY HOSPITAL           | LTCH                | negative net assets (fund balance)        |
| 152013 | KINDRED HOSPITAL INDIANAPOLIS NORTH  | LTCH                | negative net assets (fund balance)        |
| 390067 | UPMC PINNACLE HOSPITALS              | STH                 | negative net assets (fund balance)        |
| 222007 | HEBREW REHABILITATION CENTER         | LTCH                | negative net assets (fund balance)        |
| 250081 | ANDERSON REGIONAL MED CTR-SOUTH CAMP | STH                 | negative net assets (fund balance)        |
| 194113 | LAKE PINES HOSPITAL  LLC             | PH                  | negative net assets (fund balance)        |
| 424015 | MIDLANDS BEHAVIORAL HEALTH HOSPITAL  | PH                  | negative net assets (fund balance)        |
| 360068 | THE TOLEDO HOSPITAL                  | STH                 | negative net assets (fund balance)        |
| 450163 | CHRISTUS SPOHN KLEBERG MEMORIAL HOSP | STH                 | negative net assets (fund balance)        |
| 100330 | MEDICAL CENTER OF DELTONA            | STH                 | negative net assets (fund balance)        |
| 390233 | UPMC HANOVER                         | STH                 | negative net assets (fund balance)        |
| 524042 | MIRAMOUNT BEHAVIORAL HEALTH          | PH                  | negative net assets (fund balance)        |
| 422008 | PH N GREENVILLE LT ACUTE CARE HOSP   | LTCH                | negative net assets (fund balance)        |
| 230077 | MYMICHIGAN MEDICAL CENTER SAGINAW    | STH                 | negative net assets (fund balance)        |
| 330011 | OUR LADY OF LOURDES MEMORIAL HOSP    | STH                 | negative net assets (fund balance)        |
| 450271 | MEDICAL CITY DECATUR                 | STH                 | negative net assets (fund balance)        |
| 251306 | PERRY COUNTY GENERAL HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 261314 | HERMANN AREA DISTRICT HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 291309 | BOULDER CITY HOSPITAL                | CAH                 | negative net assets (fund balance)        |
| 153042 | LAFAYETTE REGIONAL REHABILITATION HO | RH                  | negative net assets (fund balance)        |
| 171344 | WILSON MEDICAL CENTER                | CAH                 | negative net assets (fund balance)        |
| 250007 | BILOXI REGIONAL MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 171326 | LOGAN COUNTY HOSPITAL                | CAH                 | negative net assets (fund balance)        |
| 140084 | VISTA MEDICAL CENTER - EAST          | STH                 | negative net assets (fund balance)        |
| 150166 | PINNACLE HOSPITAL                    | STH                 | negative net assets (fund balance)        |
| 173035 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  | negative net assets (fund balance)        |
| 300014 | FRISBIE MEMORIAL HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 330246 | ST CHARLES HOSPITAL                  | STH                 | negative net assets (fund balance)        |
| 330259 | MERCY MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 150075 | BLUFFTON REGIONAL MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 102010 | KINDRED HOSPITAL SOUTH FLORIDA       | LTCH                | negative net assets (fund balance)        |
| 102015 | KINDRED HOSPITAL NORTH FLORIDA       | LTCH                | negative net assets (fund balance)        |
| 140125 | GATEWAY REGIONAL                     | STH                 | negative net assets (fund balance)        |
| 292002 | KINDRED HOSPITAL LAS VEGAS           | LTCH                | negative net assets (fund balance)        |
| 452039 | KINDRED HOSPITAL HOUSTON NORTHWEST   | LTCH                | negative net assets (fund balance)        |
| 452080 | KINDRED HOSPITAL SUGAR LAND          | LTCH                | negative net assets (fund balance)        |
| 452034 | CORNERSTONE SPECIALTY ROUND ROCK     | LTCH                | negative net assets (fund balance)        |
| 140294 | DEACONESS ILLINOIS CROSSROADS        | STH                 | negative net assets (fund balance)        |
| 173032 | REHABILITATION HOSP OF OVERLAND PARK | RH                  | negative net assets (fund balance)        |
| 670131 | BAYLOR SCOTT & WHITE - BUDA          | STH                 | negative net assets (fund balance)        |
| 010012 | DEKALB REGIONAL MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 190014 | OCHSNER ST. MARY                     | STH                 | negative net assets (fund balance)        |
| 510012 | PLEASANT VALLEY HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 531317 | NORTH PLATTE VALLEY MEDICAL CENTER   | CAH                 | negative net assets (fund balance)        |
| 190167 | MERCY REGIONAL MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 262016 | LANDMARK HOSPITAL OF JOPLIN  LLC     | LTCH                | negative net assets (fund balance)        |
| 250038 | MADISON RIVER OAKS MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 052044 | SELECT SPECIALTY HOSPITAL - SAN DIEG | LTCH                | negative net assets (fund balance)        |
| 060030 | MCKEE MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 454009 | RUSK STATE HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 454084 | AUSTIN STATE HOSPITAL                | PH                  | negative net assets (fund balance)        |
| 150183 | MONROE HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 163026 | EASTERN IOWA REHABILITATION HOSPITAL | RH                  | negative net assets (fund balance)        |
| 251324 | WALTHALL COUNTY GENERAL HOSPITAL     | CAH                 | negative net assets (fund balance)        |
| 371309 | PAWHUSKA HOSPITAL  INC.              | CAH                 | negative net assets (fund balance)        |
| 454100 | EL PASO PSYCHIATRIC CENTER           | PH                  | negative net assets (fund balance)        |
| 522005 | LAKEVIEW SPECIALTY HOSPT & REHAB     | LTCH                | negative net assets (fund balance)        |
| 224013 | THE ARBOUR HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 344035 | RALEIGH OAKS BEHAVIORAL HEALTH       | PH                  | negative net assets (fund balance)        |
| 104057 | SPRINGBROOK HOSPITAL                 | PH                  | negative net assets (fund balance)        |
| 453317 | COOK CHILDRENS MEDICAL CENTER PROSPE | CH                  | negative net assets (fund balance)        |
| 040154 | BHMC-CONWAY                          | STH                 | negative net assets (fund balance)        |
| 050393 | PIH HEALTH HOSPITAL - DOWNEY         | STH                 | negative net assets (fund balance)        |
| 052052 | KINDRED HOSPITAL RIVERSIDE           | LTCH                | negative net assets (fund balance)        |
| 100049 | HCA FLORIDA HIGHLANDS HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 103027 | ST JOHNS REHABILITATION HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 291304 | PERSHING GENERAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 330279 | MERCY HOSPITAL OF BUFFALO            | STH                 | negative net assets (fund balance)        |
| 052046 | KINDRED HOSPITAL PARAMOUNT           | LTCH                | negative net assets (fund balance)        |
| 424014 | REBOUND BEHAVIORAL HEALTH            | PH                  | negative net assets (fund balance)        |
| 142006 | KINDRED HOSPITAL SYCAMORE            | LTCH                | negative net assets (fund balance)        |
| 142009 | KINDRED HOSPITAL LAKESHORE           | LTCH                | negative net assets (fund balance)        |
| 192013 | CORNERSTONE SPECIALTY SOUTHWEST LOUI | LTCH                | negative net assets (fund balance)        |
| 250096 | CROSSGATES RIVER OAKS HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 010011 | ST. VINCENTS EAST                    | STH                 | negative net assets (fund balance)        |
| 010024 | JACKSON HOSPITAL AND CLINIC  INC     | STH                 | negative net assets (fund balance)        |
| 010034 | COMMUNITY HOSPITAL INC.              | STH                 | negative net assets (fund balance)        |
| 010052 | LAKE MARTIN COMMUNITY HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 010056 | ST VINCENTS BIRMINGHAM               | STH                 | negative net assets (fund balance)        |
| 010085 | DECATUR MORGAN - DECATUR CAMPUS      | STH                 | negative net assets (fund balance)        |
| 010091 | GROVE HILL MEMORIAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 010108 | PRATTVILLE BAPTIST HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 010129 | NORTH BALDWIN INFIRMARY              | STH                 | negative net assets (fund balance)        |
| 010130 | ST. VINCENTS ST. CLAIR               | STH                 | negative net assets (fund balance)        |
| 010138 | HILL HOSPITAL OF SUMTER COUNTY       | STH                 | negative net assets (fund balance)        |
| 010157 | SHOALS HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 010158 | RUSSELLVILLE HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 100126 | HCA FLORIDA PASADENA HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 110003 | MEMORIAL SATILLA HEALTH              | STH                 | negative net assets (fund balance)        |
| 110032 | STEPHENS COUNTY HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 220062 | ADCARE HOSPITAL OF WORCESTER         | STH                 | negative net assets (fund balance)        |
| 222000 | SPAULDING HOSPITAL CAMBRIDGE         | LTCH                | negative net assets (fund balance)        |
| 670125 | TEXAS CENTER FOR INFECTIOUS DISEASE  | STH                 | negative net assets (fund balance)        |
| 110129 | ST. FRANCIS HOSPITAL  INC.           | STH                 | negative net assets (fund balance)        |
| 110150 | ATRIUM HEALTH NAVICENT BALDWIN       | STH                 | negative net assets (fund balance)        |
| 250044 | BAPTIST MEM HOSPITAL BOONEVILLE      | STH                 | negative net assets (fund balance)        |
| 371330 | MANGUM REGIONAL MEDICAL CENTER       | CAH                 | negative net assets (fund balance)        |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 440016 | BAPTIST MEM HOSPITAL HUNTINGDON      | STH                 | negative net assets (fund balance)        |
| 440102 | LINCOLN MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 050125 | REGIONAL MEDICAL CENTER OF SAN JOSE  | STH                 | negative net assets (fund balance)        |
| 453036 | BAYLOR INSTITUTE FOR REHABILITATION  | RH                  | negative net assets (fund balance)        |
| 224022 | BOURNEWOOD HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 260085 | ST JOSEPH MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 151324 | FRANCISCAN HEALTH RENSSELAER         | CAH                 | negative net assets (fund balance)        |
| 334027 | SOUTH OAKS HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 010069 | MEDICAL CENTER BARBOUR               | STH                 | negative net assets (fund balance)        |
| 050211 | ALAMEDA HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 153049 | BLOOMINGTON REGIONAL REHABILITATION  | RH                  | negative net assets (fund balance)        |
| 230031 | LAKE HURON MEDICAL CENTER            | STH                 | negative net assets (fund balance)        |
| 170009 | SAINT JOHN HOSPITAL                  | STH                 | negative net assets (fund balance)        |
| 170204 | ROCK REGIONAL HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 054074 | ADVENTIST HEALTH VALLEJO             | PH                  | negative net assets (fund balance)        |
| 190006 | UNIVERSITY HOSPITAL & CLINICS        | STH                 | negative net assets (fund balance)        |
| 462003 | WESTERN PEAKS SPECIALTY HOSPITAL     | LTCH                | negative net assets (fund balance)        |
| 262017 | SSH - SPRINGFIELD INC.               | LTCH                | negative net assets (fund balance)        |
| 500053 | TRIOS HEALTH                         | STH                 | negative net assets (fund balance)        |
| 010061 | HIGHLANDS MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 150177 | UNITY PHYSICIANS HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 220098 | NASHOBA VALLEY HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 670080 | SETON MEDICAL CENTER HARKER HEIGHTS  | STH                 | negative net assets (fund balance)        |
| 050054 | SAN GORGONIO MEMORIAL                | STH                 | negative net assets (fund balance)        |
| 242004 | FAIRVIEW BETHESDA HOSPITAL           | LTCH                | negative net assets (fund balance)        |
| 400005 | EASTERN HEALTH LLC                   | STH                 | negative net assets (fund balance)        |
| 050320 | ALAMEDA HEALTH SYSTEM                | STH                 | negative net assets (fund balance)        |
| 260005 | SSM HEALTH ST. JOSEPH HOSPITAL - SC  | STH                 | negative net assets (fund balance)        |
| 140049 | WEST SUBURBAN HOSP MED CTR           | STH                 | negative net assets (fund balance)        |
| 140053 | ST. JOHNS HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 040055 | BAPTIST HEALTH MEDICAL CENTER - FS   | STH                 | negative net assets (fund balance)        |
| 140082 | LOUIS A. WEISS MEMORIAL HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 140166 | ST MARYS HOSPITAL                    | STH                 | negative net assets (fund balance)        |
| 140172 | FRANCISCAN ST. JAMES HEALTH          | STH                 | negative net assets (fund balance)        |
| 140187 | ST. ELIZABETH HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 444021 | BEHAVORIAL HEALTH CENTERS            | PH                  | negative net assets (fund balance)        |
| 010078 | NORTHEAST ALABAMA REGIONAL MED CTR   | STH                 | negative net assets (fund balance)        |
| 420011 | CANNON MEMORIAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 440065 | NORTHCREST MEDICAL CENTER            | STH                 | negative net assets (fund balance)        |
| 140034 | SSM HEALTH ST. MARYS HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 140068 | ROSELAND COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 100125 | HOMESTEAD HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 140052 | OSF SAINT ANTHONYS HEALTH CENTER     | STH                 | negative net assets (fund balance)        |
| 140093 | OSF SACRED HEART MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 400079 | HOSPITAL BUEN SAMARITANO             | STH                 | negative net assets (fund balance)        |
| 100063 | MORTON PLANT NORTH BAY HOSPITAL      | STH                 | negative net assets (fund balance)        |
| 140113 | OSF HEART OF MARY MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 190011 | OCHSNER LSU HEALTH MONROE            | STH                 | negative net assets (fund balance)        |
| 310096 | ST. MICHAELS MEDICAL CENTER          | STH                 | negative net assets (fund balance)        |
| 520037 | MARSHFIELD MEDICAL CENTER            | STH                 | negative net assets (fund balance)        |
| 151334 | SCOTT MEMORIAL HOSPITAL              | CAH                 | negative net assets (fund balance)        |
| 360010 | UNION HOSPITAL ASSOCIATION           | STH                 | negative net assets (fund balance)        |
| 390184 | HIGHLANDS HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 070004 | SHARON HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 330184 | MONTEFIORE NEW ROCHELLE HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 050289 | SETON MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 520202 | MARSHFIELD MEDICAL CENTER WESTON     | STH                 | negative net assets (fund balance)        |
| 070029 | BRISTOL HOSPITAL  INC                | STH                 | negative net assets (fund balance)        |
| 223032 | REHAB HOSPITAL OF CAPE & ISLANDS     | RH                  | negative net assets (fund balance)        |
| 261320 | LAFAYETTE REGIONAL HEALTH CENTER     | CAH                 | negative net assets (fund balance)        |
| 360076 | ATRIUM MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 110076 | EMORY DECATUR HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 110082 | ST. JOSEPHS OF ATLANTA               | STH                 | negative net assets (fund balance)        |
| 420055 | MUSC HEALTH MARION  MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 451378 | BIG BEND REGIONAL MED CTR            | CAH                 | negative net assets (fund balance)        |
| 450831 | VISTA MEDICAL CENTER HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 490141 | SPOTSYLVANIA REGIONAL MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 520210 | MARSHFIELD MEDICAL CENTER-EAU CLAIRE | STH                 | negative net assets (fund balance)        |
| 520212 | MARSHFIELD MEDICAL CENTER-MINOCQUA   | STH                 | negative net assets (fund balance)        |
| 151316 | IU HEALTH FRANKFORT HOSPITAL         | CAH                 | negative net assets (fund balance)        |
| 100313 | ASCENSION SACRED HEART GULF          | STH                 | negative net assets (fund balance)        |
| 442017 | REGIONAL ONE HEALTH EXTENDED CARE HO | LTCH                | negative net assets (fund balance)        |
| 172004 | HIGHCREST HOSPITAL AT OVERLAND PARK  | LTCH                | negative net assets (fund balance)        |
| 100362 | BAYCARE HOSPITAL WESLEY CHAPEL       | STH                 | negative net assets (fund balance)        |
| 070040 | HEBREW HOME & HOSPITAL               | STH                 | zero or missing total patient days        |
| 150191 | FRANCISCAN BEACON HOSPITAL           | STH                 | zero or missing total patient days        |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | zero or missing total patient days        |
| 429801 | PH TRANSPLANT CENTER                 | TC                  | zero or missing total patient days        |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | zero or missing total patient days        |
| 104078 | SUNCOAST BEHAVIORAL HEALTH CENTER    | PH                  | zero or missing total patient days        |
| 014014 | BAYPOINTE BEHAVIORAL HEALTH          | PH                  | zero or missing total patient days        |
| 370781 | HARPER COUNTY COMMUNITY HOSPITAL     | STH                 | zero or missing total patient days        |
| 444023 | OAK HILLS BEHAVIORAL CENTER          | PH                  | zero or missing total patient days        |
| 514011 | HIGHLAND CLARKSBURG HOSPITAL         | PH                  | zero or missing total patient days        |
| 374012 | BROOKHAVEN MEADOWBROOK HOSPITAL      | PH                  | zero or missing total patient days        |
| 014015 | BEACON CHILDRENS HOSPITAL            | PH                  | zero or missing total patient days        |
| 453314 | TEXAS SCOTTISH RITE HOSPITAL FOR CRI | CH                  | zero or missing total patient days        |
| 230779 | STURGIS HOSPITAL  INC.               | STH                 | zero or missing total patient days        |
| 241358 | CASS LAKE INDIAN HOSPITAL            | CAH                 | zero or missing total patient days        |
| 044021 | WOODRIDGE OF WEST MEMPHIS LLC        | PH                  | zero or missing total patient days        |
| 053038 | TOTALLY KIDS REHABILITATION HOSPITAL | RH                  | zero or missing total patient days        |
| 134018 | STATE HOSPITAL WEST                  | PH                  | zero or missing total patient days        |
| 220126 | STEWARD NORWOOD HOSPITAL             | STH                 | zero or missing total patient days        |
| 280779 | WARREN MEMORIAL HOSPITAL             | STH                 | zero or missing total patient days        |
| 414003 | EMMA P. BRADLEY HOSPITAL             | PH                  | zero or missing total patient days        |
| 170780 | MERCY HOSPITAL  INC.                 | STH                 | zero or missing total patient days        |
| 250784 | SHARKEY ISSAQUENA COMMUNITY HOSPITAL | STH                 | zero or missing total patient days        |
| 400134 | SAN JORGE CHILDRENS HOSPITAL INC.    | STH                 | zero or missing total patient days        |
| 670010 | MAYHILL HOSPITAL                     | STH                 | zero or missing total patient days        |
| 250782 | GREENE COUNTY HOSPITAL               | STH                 | zero or missing total patient days        |
| 374017 | WILLOW CREST HOSPITAL                | PH                  | zero or missing total patient days        |
| 400134 | THE SAN JORGE HOSPITAL INC.          | STH                 | zero or missing total patient days        |
| 454148 | PERIMETER HOSPITAL OF ARLINGTON      | PH                  | zero or missing total patient days        |
| 121305 | LANAI COMMUNITY HOSPITAL             | CAH                 | zero or missing total patient days        |
| 423300 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | zero or missing total patient days        |
| 454153 | CARRUS BEHAVIORAL HOSPITAL           | PH                  | zero or missing total patient days        |
| 670779 | CROSBYTON CLINIC HOSPITAL            | STH                 | zero or missing total patient days        |
| 051990 | SUNLAND HOME FOUNDATION              | RNMHC               | zero or missing total patient days        |
| 180779 | CRITTENDEN COMMUNITY HOSPITAL LLC    | STH                 | zero or missing total patient days        |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | zero or missing total patient days        |
| 250783 | PERRY COUNTY GENERAL HOSPITAL        | STH                 | zero or missing total patient days        |
| 260779 | PARKLAND HLTH CTR - BONNE TERRE      | STH                 | zero or missing total patient days        |
| 400130 | HOSPITAL METROPOLITANO DE LA MONTANA | STH                 | zero or missing total patient days        |
| 014006 | MOUNTAIN VIEW HOSPITAL               | PH                  | zero or missing total patient days        |
| 251339 | QUITMAN COMMUNITY HOSPITAL           | CAH                 | zero or missing total patient days        |
| 263304 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | zero or missing total patient days        |
| 320057 | SANTA FE INDIAN HOSPITAL             | STH                 | zero or missing total patient days        |
| 331990 | HIGH RIDGE HOUSE                     | RNMHC               | zero or missing total patient days        |
| 370779 | PERRY MEMORIAL HOSPITAL              | STH                 | zero or missing total patient days        |
| 010110 | BULLOCK COUNTY HOSPITAL              | STH                 | zero or missing total patient days        |
| 040781 | HELENA REGIONAL MEDICAL CENTER       | STH                 | zero or missing total patient days        |
| 170779 | SOUTH CENTRAL KS REGIONAL MEDICAL CT | STH                 | zero or missing total patient days        |
| 194118 | MERCY BEHAVIORAL HOSPITAL            | PH                  | zero or missing total patient days        |
| 194119 | FREEDOM BEHAVIORAL HOSPITAL OF FERRI | PH                  | zero or missing total patient days        |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | zero or missing total patient days        |
| 363308 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | zero or missing total patient days        |
| 370246 | CARRUS LAKESIDE HOSPITAL             | STH                 | zero or missing total patient days        |
| 393309 | SHRINERS                             | CH                  | zero or missing total patient days        |
| 400010 | CASTANER HOSPITAL                    | STH                 | zero or missing total patient days        |
| 453311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | zero or missing total patient days        |
| 670327 | EXCEPTIONAL COMMUNITY HOSPITAL LUBBO | STH                 | zero or missing total patient days        |
| 053311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | zero or missing total patient days        |
| 123301 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | zero or missing total patient days        |
| 223304 | THE SHRINERS HOSPITAL FOR CHILDREN   | CH                  | zero or missing total patient days        |
| 333301 | BLYTHEDALE CHILDRENS HOSPITAL        | CH                  | zero or missing total patient days        |
| 334064 | SAGAMORE CHILDRENS PSYCHIATRIC CTR   | PH                  | zero or missing total patient days        |
| 334065 | W NY CHILDRENS PSYCHIATRIC CTR       | PH                  | zero or missing total patient days        |
| 334066 | ROCKLAND CHILDRENS PSYCHIATRIC CENT  | PH                  | zero or missing total patient days        |
| 334067 | NEW YORK CITY CHILDRENS PSYCH CENTE  | PH                  | zero or missing total patient days        |
| 383300 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | zero or missing total patient days        |
| 400139 | HOSPITAL EPISCOPAL SAN LUCAS METRO   | STH                 | zero or missing total patient days        |
| 503302 | SHRINERS HOSPITALS FOR CHILDRENS     | CH                  | zero or missing total patient days        |
| 510094 | WILLIAMSON MEMORIAL INC              | STH                 | zero or missing total patient days        |
| 670093 | ASPIRE HOSPITAL  LLC                 | STH                 | zero or missing total patient days        |
| 670259 | CAPROCK HOSPITAL                     | STH                 | zero or missing total patient days        |
| 670331 | MID COAST MEDICAL CENTER - TRINITY   | STH                 | zero or missing total patient days        |
| 143302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | zero or missing total patient days        |
| 040782 | SMC MEDICAL CENTER                   | STH                 | zero or missing total patient days        |
| 244016 | PRAIRIECARE                          | PH                  | zero or missing total patient days        |
| 670781 | ANSON GENERAL HOSPITAL               | STH                 | zero or missing total patient days        |
| 464007 | BENCHMARK BHVRL HELTH SYST           | PH                  | zero or missing total patient days        |
| 110780 | FANNIN REGIONAL HOSPITAL             | STH                 | zero or missing total patient days        |
| 170781 | RUSH COUNTY MEMORIAL HOSPITAL        | STH                 | zero or missing total patient days        |
| 330411 | UNITY SPECIALITY HOSPITAL            | STH                 | zero or missing total patient days        |
| 070012 | ROCKVILLE GENERAL HOSPITAL  INC.     | STH                 | zero or missing total patient days        |
| 330405 | HELEN HAYES HOSPITAL                 | STH                 | zero or missing total patient days        |
| 054150 | KAISER PERMANENTE HELATH FACILITY    | PH                  | zero or missing total patient days        |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 | zero or missing total patient days        |
| 493300 | CUMBERLAND HOSPITAL                  | CH                  | zero or missing total patient days        |
| 010779 | BULLOCK COUNTY HOSPITAL              | STH                 | zero or missing total patient days        |
| 144039 | GARFIELD PARK HOSPITAL               | PH                  | zero or missing total patient days        |
| 373300 | J D MCCARTY HANDICAPPED CTR          | CH                  | zero or missing total patient days        |
| 014000 | HILL CREST HOSPITAL                  | PH                  | zero or missing total patient days        |
| 014013 | PREMIER BEH SOLUTIONS OF ALABAMA     | PH                  | zero or missing total patient days        |
| 373303 | THE CHILDRENSS CENTER                | CH                  | zero or missing total patient days        |
| 174016 | PRAIRIE VIEW  INC.                   | PH                  | zero or missing total patient days        |
| 424013 | WILLIAM J MCCORD TREATMENT FACILITY  | PH                  | zero or missing total patient days        |
| 044013 | BHC PINNACLE POINTE HOSPITAL LLC     | PH                  | zero or missing total patient days        |
| 074015 | ALBERT J SOLNIT CHILDRENS CENTER S   | PH                  | zero or missing total patient days        |
| 443302 | ST JUDE CHILDRENS RESEARCH HOSPITAL  | CH                  | zero or missing total patient days        |
| 264020 | ROYAL OAKS HOSPITAL                  | PH                  | zero or missing total patient days        |
| 370783 | ELKVIEW GENERAL HOSPITAL             | STH                 | zero or missing total patient days        |
| 250152 | MISSISSIPPI METHODIST REHAB CENTER   | STH                 | zero or missing total patient days        |
| 110781 | TAYLOR REGIONAL HOSPITAL             | STH                 | zero or missing total patient days        |
| 371306 | MERCY HEALTH/LOVE COUNTY             | CAH                 | zero or missing total patient days        |
| 040783 | DEWITT HOSPITAL & NURSING HOME  INC  | STH                 | zero or missing total patient days        |
| 320779 | GUADALUPE COUNTY HOSPITAL            | STH                 | zero or missing total patient days        |
| 394038 | FOUNDATIONS BEHAVIORAL HEALTH        | PH                  | zero or missing total patient days        |
| 213300 | MT WASHINGTON PEDIATRIC HOSPITAL  IN | CH                  | zero or missing total patient days        |
| 364067 | BLUESTONE CHILD AND ADOLESCENT PSYCH | PH                  | zero or missing total patient days        |
| 104084 | NEUROBEHAVIORAL HEALTH OF THE PALM B | PH                  | zero or missing total patient days        |
| 670783 | ST LUKES HEALTH MEMORIAL SAN AUGUST  | STH                 | zero or missing total patient days        |
| 390025 | KENSINGTON HOSPITAL                  | STH                 | zero or missing total patient days        |
| 264028 | HAWTHORN CHILDRENS PSYCH. CTR.       | PH                  | zero or missing total patient days        |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | zero or missing total patient days        |
| 263303 | RANKEN JORDAN                        | CH                  | zero or missing total patient days        |
| 393304 | THE CHILDRENS HOME OF PITTSBURGH     | CH                  | zero or missing total patient days        |
| 440159 | DELTA MEDICAL CENTER MEMPHIS         | STH                 | zero or missing total patient days        |
| 440779 | TRISTAR ASHLAND CITY MEDICAL CENTER  | STH                 | zero or missing total patient days        |
| 670780 | FALLS COMMUNITY HOSPITAL AND CLINIC  | STH                 | zero or missing total patient days        |
| 433300 | LIFESCAPE                            | CH                  | zero or missing total patient days        |
| 053306 | CHILDRENS HOSPITAL AT MISSION        | CH                  | zero or missing total patient days        |
| 250780 | JEFFERSON COUNTY HOSPITAL            | STH                 | zero or missing total patient days        |
| 122001 | LEAHI HOSPITAL                       | LTCH                | zero or missing total patient days        |
| 110779 | IRWIN COUNTY REH                     | STH                 | zero or missing total patient days        |
| 444033 | COMPASS INTERVENTION CENTER          | PH                  | zero or missing total patient days        |
| 054149 | WILLOW ROCK CENTER                   | PH                  | zero or missing total patient days        |
| 274004 | MONTANA CHILDRENS HOME AND HOSPITAL  | PH                  | zero or missing total patient days        |
| 250017 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | zero or missing total patient days        |
| 040780 | EUREKA SPRINGS HOSPITAL              | STH                 | zero or missing total patient days        |
| 054028 | GATEWAYS HOSPITAL                    | PH                  | zero or missing total patient days        |
| 190779 | OUR LADY OF THE LAKE ASSUMPTION COM  | STH                 | zero or missing total patient days        |
| 053308 | HEALTHBRIDGE CHILDRENS HOSPITAL ORAN | CH                  | zero or missing total patient days        |
| 240779 | MAHNOMEN HEALTH CENTER               | STH                 | zero or missing total patient days        |
| 250017 | TRACE REGIONAL HOSPITAL              | STH                 | zero or missing total patient days        |
| 440231 | TRUSTPOINT HOSPITAL                  | STH                 | zero or missing total patient days        |
| 044017 | METHODIST BEHAVIORAL HOSPITAL        | PH                  | zero or missing total patient days        |
| 050435 | FALLBROOK DISTRICT HOSPITAL          | STH                 | zero or missing total patient days        |
| 370780 | BLACKWELL REGIONAL HOSPITAL          | STH                 | zero or missing total patient days        |

## Partial-year or odd-length reports (330)

Outside 360-371 days.

|    ccn | hospital_name                        | ccn_facility_type   | fy_begin            | fy_end              |   period_days |   reports_for_ccn |
|-------:|:-------------------------------------|:--------------------|:--------------------|:--------------------|--------------:|------------------:|
| 110234 | SGMC BERRIEN CAMPUS                  | STH                 | 2023-10-01 00:00:00 | 2023-10-31 00:00:00 |            31 |                 2 |
| 111326 | SGMC  LANIER CAMPUS                  | CAH                 | 2023-10-01 00:00:00 | 2023-10-31 00:00:00 |            31 |                 2 |
| 110122 | SOUTH GEORGIA MEDICAL CENTER         | STH                 | 2023-10-01 00:00:00 | 2023-10-31 00:00:00 |            31 |                 2 |
| 224047 | WESTERN MASSACHUSETTS BEHAVIORAL HOS | PH                  | 2023-11-22 00:00:00 | 2023-12-31 00:00:00 |            40 |                 2 |
| 260050 | MOSAIC MEDICAL CENTER - MARYVILLE    | STH                 | 2024-07-01 00:00:00 | 2024-08-12 00:00:00 |            43 |                 1 |
| 194120 | STONEBRIDGE BEHAVIORAL HOSPITAL      | PH                  | 2023-11-17 00:00:00 | 2023-12-31 00:00:00 |            45 |                 2 |
| 042006 | SSH - FORT SMITH                     | LTCH                | 2024-09-01 00:00:00 | 2024-10-16 00:00:00 |            46 |                 1 |
| 250017 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | 2024-07-01 00:00:00 | 2024-08-18 00:00:00 |            49 |                 2 |
| 150191 | FRANCISCAN BEACON HOSPITAL           | STH                 | 2024-01-01 00:00:00 | 2024-02-29 00:00:00 |            60 |                 1 |
| 454134 | HAVEN BEHAVIORAL HOSPITAL OF FRISCO  | PH                  | 2024-01-01 00:00:00 | 2024-02-29 00:00:00 |            60 |                 1 |
| 340187 | DAVIE MEDICAL CENTER                 | STH                 | 2024-01-01 00:00:00 | 2024-03-01 00:00:00 |            61 |                 1 |
| 440185 | BRADLEY MEDICAL CENTER               | STH                 | 2024-08-01 00:00:00 | 2024-09-30 00:00:00 |            61 |                 1 |
| 152028 | VIBRA HOSPITAL OF NORTHWEST INDIANA  | LTCH                | 2023-11-01 00:00:00 | 2023-12-31 00:00:00 |            61 |                 2 |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | 2023-11-01 00:00:00 | 2023-12-31 00:00:00 |            61 |                 2 |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | 2023-11-01 00:00:00 | 2023-12-31 00:00:00 |            61 |                 2 |
| 180095 | CRITTENDEN COMMUNITY HOSPITAL LLC    | STH                 | 2024-01-01 00:00:00 | 2024-03-12 00:00:00 |            72 |                 1 |
| 460049 | THE ORTHOPEDIC SPECIALTY HOSPITAL    | STH                 | 2024-01-01 00:00:00 | 2024-03-14 00:00:00 |            74 |                 1 |
| 070040 | HEBREW HOME & HOSPITAL               | STH                 | 2023-10-01 00:00:00 | 2023-12-19 00:00:00 |            80 |                 1 |
| 050855 | KFH - SAN MARCOS                     | STH                 | 2023-10-11 00:00:00 | 2023-12-31 00:00:00 |            82 |                 2 |
| 050570 | FOUNTAIN VALLEY REG MEDICAL CENTER   | STH                 | 2024-01-01 00:00:00 | 2024-03-26 00:00:00 |            86 |                 3 |
| 050481 | WEST HILLS HOSPITAL                  | STH                 | 2024-01-01 00:00:00 | 2024-03-28 00:00:00 |            88 |                 3 |
| 491308 | RAPPAHANNOCK GENERAL HOSPITAL        | CAH                 | 2024-09-01 00:00:00 | 2024-11-30 00:00:00 |            91 |                 1 |
| 161300 | MERCYONE PRIMGHAR MEDICAL CENTER     | CAH                 | 2024-07-01 00:00:00 | 2024-09-29 00:00:00 |            91 |                 1 |
| 110135 | TAYLOR REGIONAL HOSPITAL             | STH                 | 2024-04-01 00:00:00 | 2024-06-30 00:00:00 |            91 |                 1 |
| 490136 | ST. FRANCIS MEDICAL CENTER           | STH                 | 2024-09-01 00:00:00 | 2024-11-30 00:00:00 |            91 |                 1 |
| 420023 | ST. FRANCIS HOSPITAL INC             | STH                 | 2024-09-01 00:00:00 | 2024-11-30 00:00:00 |            91 |                 1 |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | 2024-07-01 00:00:00 | 2024-09-29 00:00:00 |            91 |                 2 |
| 490069 | MEMORIAL REGIONAL MEDICAL CENTER     | STH                 | 2024-09-01 00:00:00 | 2024-11-30 00:00:00 |            91 |                 1 |
| 490094 | RICHMOND COMMUNITY HOSPITAL          | STH                 | 2024-09-01 00:00:00 | 2024-11-30 00:00:00 |            91 |                 1 |
| 490059 | BON SECOURS - ST. MARYS HOSPITAL     | STH                 | 2024-09-01 00:00:00 | 2024-11-30 00:00:00 |            91 |                 1 |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | 2024-01-01 00:00:00 | 2024-03-31 00:00:00 |            91 |                 1 |
| 490017 | MARYVIEW HOSPITAL LLC                | STH                 | 2024-09-01 00:00:00 | 2024-11-30 00:00:00 |            91 |                 1 |
| 490041 | MARY IMMACULATE HOSPITAL             | STH                 | 2024-09-01 00:00:00 | 2024-11-30 00:00:00 |            91 |                 1 |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | 2024-04-01 00:00:00 | 2024-06-30 00:00:00 |            91 |                 2 |
| 170075 | MERCY HOSPITAL  INC.                 | STH                 | 2023-10-01 00:00:00 | 2023-12-31 00:00:00 |            92 |                 1 |
| 361327 | CHWC-MONTPELIER                      | CAH                 | 2023-10-01 00:00:00 | 2023-12-31 00:00:00 |            92 |                 2 |
| 150115 | MEMORIAL HOSP & HEALTH CARE CTR      | STH                 | 2024-07-01 00:00:00 | 2024-09-30 00:00:00 |            92 |                 1 |
| 201316 | MAINEHEALTH FRANKLIN HOSPITAL        | CAH                 | 2024-07-01 00:00:00 | 2024-09-30 00:00:00 |            92 |                 1 |
| 360121 | COMMUNITY HOSPITAL OF WILLIAMS CITY  | STH                 | 2023-10-01 00:00:00 | 2023-12-31 00:00:00 |            92 |                 2 |
| 030121 | MOUNTAIN VISTA MEDICAL CENTER        | STH                 | 2024-07-01 00:00:00 | 2024-10-02 00:00:00 |            94 |                 1 |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | 2024-03-29 00:00:00 | 2024-06-30 00:00:00 |            94 |                 3 |
| 050551 | UCI HEALTH - LOS ALAMITOS            | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 |                 2 |
| 180139 | KENTUCKY RIVER MEDICAL CENTER        | STH                 | 2024-09-01 00:00:00 | 2024-12-05 00:00:00 |            96 |                 1 |
| 050581 | UCI  HEALTH - LAKEWOOD               | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 |                 2 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 |                 2 |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 |                 3 |
| 513025 | PETERSON HEALTHCARE AND REHAB        | RH                  | 2024-01-01 00:00:00 | 2024-04-08 00:00:00 |            99 |                 2 |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 | 2023-10-01 00:00:00 | 2024-01-10 00:00:00 |           102 |                 1 |
| 214022 | UPPER CHESAPEAKE BEHAVIORAL HEALTH   | PH                  | 2024-03-21 00:00:00 | 2024-06-30 00:00:00 |           102 |                 2 |
| 670331 | MID COAST MEDICAL CENTER - TRINITY   | STH                 | 2024-09-19 00:00:00 | 2024-12-31 00:00:00 |           104 |                 1 |
| 503027 | NORTHWEST WASHINGTON REHABILITATION  | RH                  | 2024-09-19 00:00:00 | 2024-12-31 00:00:00 |           104 |                 1 |
| 161382 | ST. ANTHONY REGIONAL HOSPITAL        | CAH                 | 2024-03-18 00:00:00 | 2024-06-30 00:00:00 |           105 |                 2 |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | 2024-03-11 00:00:00 | 2024-06-30 00:00:00 |           112 |                 2 |
| 010110 | BULLOCK COUNTY HOSPITAL              | STH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 041316 | SMC MEDICAL CENTER                   | CAH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 241300 | MAHNOMEN HEALTH CENTER               | CAH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 171342 | RUSH COUNTY MEMORIAL HOSPITAL        | CAH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 462003 | WESTERN PEAKS SPECIALTY HOSPITAL     | LTCH                | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 030131 | OASIS HOSPITAL                       | STH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 464015 | HIGHLAND RIDGE HOSPITAL              | PH                  | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 222027 | NEW ENGLAND SINAI                    | LTCH                | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 422005 | VIBRA HOSPITAL OF CHARLESTON  LLC    | LTCH                | 2024-09-01 00:00:00 | 2024-12-31 00:00:00 |           122 |                 1 |
| 042013 | CONTINUED CARE HOSPITAL JONESBORO    | LTCH                | 2024-07-01 00:00:00 | 2024-10-30 00:00:00 |           122 |                 1 |
| 180066 | LOGAN MEMORIAL HOSPITAL              | STH                 | 2024-03-01 00:00:00 | 2024-06-30 00:00:00 |           122 |                 2 |
| 250042 | DELTA HEALTH NORTHWEST REGIONAL      | STH                 | 2023-10-01 00:00:00 | 2024-01-31 00:00:00 |           123 |                 2 |
| 030037 | TEMPE ST. LUKES HOSPITAL             | STH                 | 2024-06-01 00:00:00 | 2024-10-02 00:00:00 |           124 |                 1 |
| 510094 | WILLIAMSON MEMORIAL INC              | STH                 | 2024-08-28 00:00:00 | 2024-12-31 00:00:00 |           126 |                 1 |
| 452087 | SSH - LONGVIEW  INC.                 | LTCH                | 2024-01-01 00:00:00 | 2024-05-06 00:00:00 |           127 |                 1 |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 | 2024-03-05 00:00:00 | 2024-07-09 00:00:00 |           127 |                 1 |
| 174027 | ST. VERONICA                         | PH                  | 2024-02-22 00:00:00 | 2024-06-30 00:00:00 |           130 |                 2 |
| 330008 | WYOMING COUNTY COMMUNITY HOSPITAL    | STH                 | 2024-01-01 00:00:00 | 2024-05-15 00:00:00 |           136 |                 1 |
| 370245 | CLINTON REGIONAL HOSPITAL            | STH                 | 2024-02-15 00:00:00 | 2024-06-30 00:00:00 |           137 |                 2 |
| 103061 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | 2023-11-14 00:00:00 | 2024-03-31 00:00:00 |           139 |                 2 |
| 034041 | AGAVE RIDGE BEHAVIORAL HOSPITAL      | PH                  | 2024-08-15 00:00:00 | 2024-12-31 00:00:00 |           139 |                 1 |
| 390430 | LEHIGH VALLEY HOSPITAL MACUNGIE      | STH                 | 2024-08-12 00:00:00 | 2024-12-31 00:00:00 |           142 |                 1 |
| 453319 | TEXAS CHILDRENS HOSPITAL N AUSTIN    | CH                  | 2024-05-07 00:00:00 | 2024-09-30 00:00:00 |           147 |                 1 |
| 010069 | MEDICAL CENTER BARBOUR               | STH                 | 2024-01-01 00:00:00 | 2024-05-29 00:00:00 |           150 |                 1 |
| 210002 | UNIVERSITY OF MARYLAND MED SYS       | STH                 | 2024-02-01 00:00:00 | 2024-06-30 00:00:00 |           151 |                 2 |
| 100048 | JAY HOSPITAL                         | STH                 | 2023-10-01 00:00:00 | 2024-02-29 00:00:00 |           152 |                 1 |
| 160029 | UNIVERSITY OF IOWA HEALTH CARE MEDIC | STH                 | 2024-01-31 00:00:00 | 2024-06-30 00:00:00 |           152 |                 2 |
| 451372 | MULESHOE AREA MEDICAL CENTER         | CAH                 | 2023-10-01 00:00:00 | 2024-02-29 00:00:00 |           152 |                 2 |
| 372019 | CORNERSTONE SPECIALTY SHAWNEE        | LTCH                | 2024-09-01 00:00:00 | 2025-01-31 00:00:00 |           153 |                 1 |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 | 2024-07-01 00:00:00 | 2024-11-30 00:00:00 |           153 |                 1 |
| 294010 | SPRING MOUNTAIN SAHARA               | PH                  | 2024-08-01 00:00:00 | 2024-12-31 00:00:00 |           153 |                 2 |
| 250784 | SHARKEY ISSAQUENA COMMUNITY HOSPITAL | STH                 | 2024-05-01 00:00:00 | 2024-09-30 00:00:00 |           153 |                 1 |
| 170006 | VIA CHRISTI HOSPITAL PITTSBURG  INC. | STH                 | 2024-04-01 00:00:00 | 2024-08-31 00:00:00 |           153 |                 2 |
| 294016 | THRIVE BEHAVIORAL HEALTH             | PH                  | 2024-08-01 00:00:00 | 2024-12-31 00:00:00 |           153 |                 2 |
| 673041 | CARRUS REHABILITATION HOSPITAL       | RH                  | 2024-08-01 00:00:00 | 2024-12-31 00:00:00 |           153 |                 1 |
| 192006 | CORNERSTONE SPECIALTY BOSSIER CITY   | LTCH                | 2024-09-01 00:00:00 | 2025-01-31 00:00:00 |           153 |                 1 |
| 294011 | SPRING MOUNTAIN TREATMENT CENTER     | PH                  | 2024-08-01 00:00:00 | 2024-12-31 00:00:00 |           153 |                 2 |
| 153037 | SOUTHERN INDIANA REHAB HOSPITAL      | RH                  | 2024-07-01 00:00:00 | 2024-12-01 00:00:00 |           154 |                 1 |
| 400134 | SAN JORGE CHILDRENS HOSPITAL INC.    | STH                 | 2024-01-01 00:00:00 | 2024-06-06 00:00:00 |           158 |                 2 |
| 530011 | MEM. HOSPT. OF SWEETWATER COUNTY     | STH                 | 2024-07-01 00:00:00 | 2024-12-05 00:00:00 |           158 |                 1 |
| 250017 | TRACE REGIONAL HOSPITAL              | STH                 | 2024-01-22 00:00:00 | 2024-06-30 00:00:00 |           161 |                 2 |
| 374027 | BEHAVIORAL HEALTH CENTER AT PORTER   | PH                  | 2024-07-22 00:00:00 | 2024-12-31 00:00:00 |           163 |                 1 |
| 360044 | WAYNE HOSPITAL COMPANY               | STH                 | 2024-01-01 00:00:00 | 2024-06-12 00:00:00 |           164 |                 1 |
| 429801 | PH TRANSPLANT CENTER                 | TC                  | 2023-10-01 00:00:00 | 2024-03-17 00:00:00 |           169 |                 1 |
| 140147 | RICHLAND MEMORIAL HOSPITAL           | STH                 | 2024-01-01 00:00:00 | 2024-06-18 00:00:00 |           170 |                 1 |
| 251329 | GREENE COUNTY HOSPITAL               | CAH                 | 2023-10-01 00:00:00 | 2024-03-19 00:00:00 |           171 |                 1 |
| 060118 | ST. ANTHONY SUMMIT HOSPITAL          | STH                 | 2024-01-12 00:00:00 | 2024-06-30 00:00:00 |           171 |                 2 |
| 390104 | UPMC KANE                            | STH                 | 2024-07-01 00:00:00 | 2024-12-23 00:00:00 |           176 |                 1 |
| 192013 | CORNERSTONE SPECIALTY SOUTHWEST LOUI | LTCH                | 2024-09-01 00:00:00 | 2025-02-28 00:00:00 |           181 |                 1 |
| 520045 | THEDACARE REGIONAL MEDICAL CENTER -  | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 364053 | HIGHLAND SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454124 | MESA SPRINGS                         | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 344032 | TRIANGLE SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 050238 | USC ARCADIA HOSPITAL                 | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 520160 | THEDACARE REGIONAL MEDICAL CENTER AP | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 100029 | NORTH SHORE MEDICAL CENTER AND FMC   | STH                 | 2024-05-01 00:00:00 | 2024-10-29 00:00:00 |           182 |                 1 |
| 100053 | HIALEAH HOSPITAL                     | STH                 | 2024-05-01 00:00:00 | 2024-10-29 00:00:00 |           182 |                 1 |
| 521355 | THEDACARE-BERLIN                     | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 281310 | REGIONAL WEST GARDEN COUNTY HOSPITAL | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 364051 | BECKETT SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521346 | THEDACARE MEDICAL CENTER - SHAWANO   | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 360203 | SOUTHEASTERN OHIO REG MED CTR        | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454131 | WESTPARK SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454119 | CARROLLTON SPRINGS                   | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 034032 | COPPER SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 240047 | ST. LUKES HOSPITAL OF DULUTH         | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454144 | WOODLAND SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 090003 | HOWARD UNIVERSITY HOSPITAL CORP      | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454127 | ROCK SPRINGS                         | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 241308 | ASPIRUS LAKE VIEW HOSPITAL           | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 170049 | OLATHE MEDICAL CENTER                | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 064028 | DENVER SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 364049 | DUBLIN SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 100183 | CORAL GABLES HOSPITAL                | STH                 | 2024-05-01 00:00:00 | 2024-10-29 00:00:00 |           182 |                 1 |
| 360071 | VAN WERT COUNTY HOSPITAL             | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 374025 | OAKWOOD SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 504013 | RAINIER SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521326 | THEDACARE MEDICAL CENTER-NEW LONDON  | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 100187 | PALMETTO GENERAL HOSPITAL            | STH                 | 2024-05-01 00:00:00 | 2024-10-29 00:00:00 |           182 |                 1 |
| 170109 | MIAMI COUNTY MEDICAL CENTER          | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 250783 | PERRY COUNTY GENERAL HOSPITAL        | STH                 | 2024-04-01 00:00:00 | 2024-09-30 00:00:00 |           183 |                 1 |
| 041322 | FULTON COUNTY HOSPITAL               | CAH                 | 2024-07-01 00:00:00 | 2024-12-30 00:00:00 |           183 |                 1 |
| 450271 | MEDICAL CITY DECATUR                 | STH                 | 2023-12-01 00:00:00 | 2024-05-31 00:00:00 |           183 |                 1 |
| 251306 | PERRY COUNTY GENERAL HOSPITAL        | CAH                 | 2023-10-01 00:00:00 | 2024-03-31 00:00:00 |           183 |                 1 |
| 231330 | MARLETTE REGIONAL HOSPITAL           | CAH                 | 2024-07-01 00:00:00 | 2024-12-31 00:00:00 |           184 |                 1 |
| 231311 | DECKERVILLE COMMUNITY HOSPITAL       | CAH                 | 2024-07-01 00:00:00 | 2024-12-31 00:00:00 |           184 |                 1 |
| 190114 | HOMER MEMORIAL HOSPITAL              | STH                 | 2024-07-01 00:00:00 | 2024-12-31 00:00:00 |           184 |                 1 |
| 221304 | NORTH ADAMS REGIONAL HOSPITAL        | CAH                 | 2024-03-28 00:00:00 | 2024-09-30 00:00:00 |           187 |                 1 |
| 043038 | JEFFERSON REGIONAL REHABILITATION AN | RH                  | 2024-06-26 00:00:00 | 2024-12-31 00:00:00 |           189 |                 1 |
| 194121 | FREEDOM BEHAVIORAL HOSPITAL OF LEESV | PH                  | 2024-06-26 00:00:00 | 2024-12-31 00:00:00 |           189 |                 1 |
| 454161 | MC MENTAL HEALTH WELLNESS FRISCO     | PH                  | 2024-04-24 00:00:00 | 2024-10-31 00:00:00 |           191 |                 1 |
| 364055 | SOJOURN AT SENECA                    | PH                  | 2024-06-20 00:00:00 | 2024-12-31 00:00:00 |           195 |                 1 |
| 103066 | NORTH FLORIDA REHABILITATION HOSPITA | RH                  | 2024-06-20 00:00:00 | 2024-12-31 00:00:00 |           195 |                 1 |
| 250782 | GREENE COUNTY HOSPITAL               | STH                 | 2024-03-20 00:00:00 | 2024-09-30 00:00:00 |           195 |                 1 |
| 141355 | RICHLAND MEMORIAL HOSPITAL           | CAH                 | 2024-06-19 00:00:00 | 2024-12-31 00:00:00 |           196 |                 1 |
| 142006 | KINDRED HOSPITAL SYCAMORE            | LTCH                | 2024-09-01 00:00:00 | 2025-03-18 00:00:00 |           199 |                 1 |
| 142009 | KINDRED HOSPITAL LAKESHORE           | LTCH                | 2024-09-01 00:00:00 | 2025-03-18 00:00:00 |           199 |                 1 |
| 190319 | ALEXANDRIA HOSPITAL LLC              | STH                 | 2024-07-16 00:00:00 | 2025-01-31 00:00:00 |           200 |                 1 |
| 140310 | RUSH SPECIALTY HOSPITAL              | STH                 | 2024-05-14 00:00:00 | 2024-11-30 00:00:00 |           201 |                 1 |
| 361335 | WAYNE HOSPITAL COMPANY               | CAH                 | 2024-06-13 00:00:00 | 2024-12-31 00:00:00 |           202 |                 1 |
| 390211 | SHARON REGIONAL HEALTH SYSTEM        | STH                 | 2024-07-01 00:00:00 | 2025-01-20 00:00:00 |           204 |                 1 |
| 050342 | PIONEERS MEM. HOSPITAL               | STH                 | 2024-07-01 00:00:00 | 2025-01-20 00:00:00 |           204 |                 1 |
| 400134 | THE SAN JORGE HOSPITAL INC.          | STH                 | 2024-06-07 00:00:00 | 2024-12-31 00:00:00 |           208 |                 2 |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | 2023-11-01 00:00:00 | 2024-05-31 00:00:00 |           213 |                 2 |
| 510031 | ST FRANCIS HOSPITAL                  | STH                 | 2023-10-01 00:00:00 | 2024-04-30 00:00:00 |           213 |                 1 |
| 251338 | SHARKEY-ISSAQUENA COMM HOSPITAL      | CAH                 | 2023-10-01 00:00:00 | 2024-04-30 00:00:00 |           213 |                 1 |
| 294010 | SPRING MOUNTAIN SAHARA               | PH                  | 2024-01-01 00:00:00 | 2024-07-31 00:00:00 |           213 |                 2 |
| 294016 | DESERT WINDS HOSPITAL                | PH                  | 2024-01-01 00:00:00 | 2024-07-31 00:00:00 |           213 |                 2 |
| 294011 | SPRING MOUNTAIN TREATMENT CENTER     | PH                  | 2024-01-01 00:00:00 | 2024-07-31 00:00:00 |           213 |                 2 |
| 101315 | JAY HOSPITAL                         | CAH                 | 2024-03-01 00:00:00 | 2024-09-30 00:00:00 |           214 |                 1 |
| 451372 | MULESHOE AREA MEDICAL CENTER         | CAH                 | 2024-03-01 00:00:00 | 2024-09-30 00:00:00 |           214 |                 2 |
| 390337 | GEISINGER MEDICAL CENTER MUNCY       | STH                 | 2024-07-01 00:00:00 | 2025-01-31 00:00:00 |           215 |                 1 |
| 450851 | BAYLOR HEART AND VASCULAR HOSPITAL   | STH                 | 2024-07-01 00:00:00 | 2025-01-31 00:00:00 |           215 |                 1 |
| 364069 | HICKORY BEHAVIORAL CENTER AT CAMBRID | PH                  | 2024-05-31 00:00:00 | 2024-12-31 00:00:00 |           215 |                 1 |
| 011307 | MEDICAL CENTER BARBOUR               | CAH                 | 2024-05-30 00:00:00 | 2024-12-31 00:00:00 |           216 |                 1 |
| 304001 | HAMPSTEAD HOSPITAL                   | PH                  | 2024-07-01 00:00:00 | 2025-02-02 00:00:00 |           217 |                 1 |
| 103064 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | 2024-05-22 00:00:00 | 2024-12-31 00:00:00 |           224 |                 1 |
| 234046 | BRONSON BEHAVIORAL HEALTH HOSPITAL   | PH                  | 2024-05-22 00:00:00 | 2024-12-31 00:00:00 |           224 |                 1 |
| 134018 | STATE HOSPITAL WEST                  | PH                  | 2023-11-17 00:00:00 | 2024-06-30 00:00:00 |           227 |                 1 |
| 462004 | KPC PROMISE HOSPITAL OF SALT LAKE    | LTCH                | 2024-05-19 00:00:00 | 2024-12-31 00:00:00 |           227 |                 1 |
| 452060 | KPC PROMISE HOSPITAL OF AMARILLO LLC | LTCH                | 2024-05-19 00:00:00 | 2024-12-31 00:00:00 |           227 |                 1 |
| 192004 | KPC PROMISE HOSPITAL OF BATON ROUGE  | LTCH                | 2024-05-19 00:00:00 | 2024-12-31 00:00:00 |           227 |                 1 |
| 331323 | WYOMING COUNTY COMMUNITY HOSPITAL    | CAH                 | 2024-05-16 00:00:00 | 2024-12-31 00:00:00 |           230 |                 1 |
| 032006 | PHOENIX SPECIALTY HOSPITAL           | LTCH                | 2024-05-14 00:00:00 | 2024-12-31 00:00:00 |           232 |                 1 |
| 743027 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | 2024-05-07 00:00:00 | 2024-12-31 00:00:00 |           239 |                 1 |
| 140174 | PRESENCE MERCY MEDICAL CENTER        | STH                 | 2024-07-01 00:00:00 | 2025-02-28 00:00:00 |           243 |                 1 |
| 140155 | PRESENCE ST. MARYS HOSPITAL          | STH                 | 2024-07-01 00:00:00 | 2025-02-28 00:00:00 |           243 |                 1 |
| 140180 | PRESENCE SAINTS MARY & ELIZABETH MED | STH                 | 2024-07-01 00:00:00 | 2025-02-28 00:00:00 |           243 |                 1 |
| 140217 | PRESENCE SAINT JOSEPH HOSPITAL ELGIN | STH                 | 2024-07-01 00:00:00 | 2025-02-28 00:00:00 |           243 |                 1 |
| 140007 | PRESENCE ST. JOSEPH MEDICAL CENTER   | STH                 | 2024-07-01 00:00:00 | 2025-02-28 00:00:00 |           243 |                 1 |
| 142011 | HOLY FAMILY MEDICAL CENTER           | LTCH                | 2024-07-01 00:00:00 | 2025-02-28 00:00:00 |           243 |                 1 |
| 220017 | STEWARD CARNEY HOSPITAL  INC         | STH                 | 2024-01-01 00:00:00 | 2024-08-30 00:00:00 |           243 |                 1 |
| 250042 | NORTHWEST MS REGIONAL MEDICAL CTR    | STH                 | 2024-02-01 00:00:00 | 2024-09-30 00:00:00 |           243 |                 2 |
| 140117 | PRESENCE RESURRECTION MEDICAL CENTER | STH                 | 2024-07-01 00:00:00 | 2025-02-28 00:00:00 |           243 |                 1 |
| 140080 | PRESENCE SAINT FRANCIS HOSPITAL      | STH                 | 2024-07-01 00:00:00 | 2025-02-28 00:00:00 |           243 |                 1 |
| 370006 | INTEGRIS HEALTH PONCA CITY HOSPITAL  | STH                 | 2023-11-01 00:00:00 | 2024-06-30 00:00:00 |           243 |                 2 |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | 2023-11-01 00:00:00 | 2024-06-30 00:00:00 |           243 |                 2 |
| 220098 | NASHOBA VALLEY HOSPITAL              | STH                 | 2024-01-01 00:00:00 | 2024-08-30 00:00:00 |           243 |                 1 |
| 190160 | GLENWOOD REGIONAL MEDICAL CENTER     | STH                 | 2024-03-01 00:00:00 | 2024-10-29 00:00:00 |           243 |                 1 |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 | 2024-01-01 00:00:00 | 2024-08-31 00:00:00 |           244 |                 1 |
| 200019 | SOUTHERN MAINE HEALTH CARE           | STH                 | 2023-10-01 00:00:00 | 2024-05-31 00:00:00 |           244 |                 1 |
| 192022 | LIFECARE SPECIALTY HOSPITAL OF N. LA | LTCH                | 2024-06-01 00:00:00 | 2025-01-30 00:00:00 |           244 |                 1 |
| 014019 | CREEKSIDE HOSPITAL                   | PH                  | 2024-05-01 00:00:00 | 2024-12-31 00:00:00 |           245 |                 1 |
| 400139 | HOSPITAL EPISCOPAL SAN LUCAS METRO   | STH                 | 2024-05-01 00:00:00 | 2024-12-31 00:00:00 |           245 |                 1 |
| 040782 | SMC MEDICAL CENTER                   | STH                 | 2024-05-01 00:00:00 | 2024-12-31 00:00:00 |           245 |                 1 |
| 240779 | MAHNOMEN HEALTH CENTER               | STH                 | 2024-05-01 00:00:00 | 2024-12-31 00:00:00 |           245 |                 1 |
| 010779 | BULLOCK COUNTY HOSPITAL              | STH                 | 2024-05-01 00:00:00 | 2024-12-31 00:00:00 |           245 |                 1 |
| 170781 | RUSH COUNTY MEMORIAL HOSPITAL        | STH                 | 2024-05-01 00:00:00 | 2024-12-31 00:00:00 |           245 |                 1 |
| 670327 | EXCEPTIONAL COMMUNITY HOSPITAL LUBBO | STH                 | 2024-04-26 00:00:00 | 2024-12-31 00:00:00 |           250 |                 1 |
| 394062 | HAVEN BEHAVIORAL SVCS OF W CHESTER   | PH                  | 2024-04-26 00:00:00 | 2024-12-31 00:00:00 |           250 |                 1 |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  | 2024-07-01 00:00:00 | 2025-03-09 00:00:00 |           252 |                 1 |
| 430099 | REHAB & CRITICAL CARE HOSPITAL OF BL | STH                 | 2024-02-23 00:00:00 | 2024-10-31 00:00:00 |           252 |                 1 |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | 2023-10-20 00:00:00 | 2024-06-30 00:00:00 |           255 |                 2 |
| 394059 | GEISINGER BEHAVIORAL HEALTH CTR NE   | PH                  | 2023-10-18 00:00:00 | 2024-06-30 00:00:00 |           257 |                 2 |
| 454064 | RIVER CREST HOSPITAL                 | PH                  | 2024-01-01 00:00:00 | 2024-09-16 00:00:00 |           260 |                 1 |
| 280779 | WARREN MEMORIAL HOSPITAL             | STH                 | 2024-01-11 00:00:00 | 2024-09-30 00:00:00 |           264 |                 1 |
| 513025 | SENECA REHABILITATION HOSPITAL       | RH                  | 2024-04-09 00:00:00 | 2024-12-31 00:00:00 |           267 |                 2 |
| 192012 | RIVERSIDE HOSPITAL-EAST              | LTCH                | 2024-09-01 00:00:00 | 2025-05-29 00:00:00 |           271 |                 1 |
| 370246 | CARRUS LAKESIDE HOSPITAL             | STH                 | 2024-04-04 00:00:00 | 2024-12-31 00:00:00 |           272 |                 1 |
| 010128 | JACKSON MEDICAL CENTER               | STH                 | 2024-01-01 00:00:00 | 2024-09-29 00:00:00 |           273 |                 2 |
| 030155 | EXCEPTIONAL HLTH CARE BULLHEAD CITY  | STH                 | 2024-04-03 00:00:00 | 2024-12-31 00:00:00 |           273 |                 1 |
| 220111 | GOOD SAMARITAN MEDICAL CENTER        | STH                 | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 261311 | MERCY HOSPITAL PERRY COUNTY          | CAH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 451384 | D.M. COGDELL MEMORIAL HOSPITAL       | CAH                 | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 200037 | FRANKLIN MEMORIAL HOSPITAL           | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 1 |
| 264030 | SIGNATURE PSYCH HOSPITAL             | PH                  | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 220020 | STEWARD ST. ANNES HOSPITAL           | STH                 | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 340042 | ONSLOW MEMORIAL HOSPITAL             | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 180009 | KINGS DAUGHTERS MEDICAL CENTER       | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 |                 2 |
| 180066 | THE MEDICAL CENTER AT RUSSELLVILLE   | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 |                 2 |
| 220073 | MORTON HOSPITAL                      | STH                 | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 170780 | MERCY HOSPITAL  INC.                 | STH                 | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 673095 | SAN ANTONIO REHABILITATION HOSPITAL  | RH                  | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 220036 | STEWARD ST. ELIZABETHS MEDICAL CTR   | STH                 | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 220080 | STEWARD HOLY FAMILY HOSPITAL         | STH                 | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 110781 | TAYLOR REGIONAL HOSPITAL             | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 |                 1 |
| 060049 | YAMPA VALLEY MEDICAL CENTER          | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 360361 | KINGS DAUGHTERS MED CENTER OHIO      | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 |                 3 |
| 052057 | SONOMA SPECIALTY HOSPITAL LLC        | LTCH                | 2024-04-01 00:00:00 | 2024-12-31 00:00:00 |           275 |                 1 |
| 010012 | DEKALB REGIONAL MEDICAL CENTER       | STH                 | 2024-04-01 00:00:00 | 2024-12-31 00:00:00 |           275 |                 1 |
| 171319 | HOLTON COMMUNITY HOSPITAL            | CAH                 | 2024-04-01 00:00:00 | 2024-12-31 00:00:00 |           275 |                 1 |
| 124001 | SUTTER PACIFIC KAHI MOHALA HOSP      | PH                  | 2024-01-01 00:00:00 | 2024-10-07 00:00:00 |           281 |                 1 |
| 530032 | EVANSTON REGIONAL                    | STH                 | 2024-05-01 00:00:00 | 2025-02-06 00:00:00 |           282 |                 1 |
| 670333 | WESTOVER HILLS BAPTIST HOSPITAL      | STH                 | 2024-09-20 00:00:00 | 2025-06-30 00:00:00 |           284 |                 1 |
| 074017 | HEBREW HOME & HOSPITAL - PSYCH       | PH                  | 2023-12-21 00:00:00 | 2024-09-30 00:00:00 |           285 |                 1 |
| 314027 | CORNERSTONE BEHAVIORAL HEALTH HOSPIT | PH                  | 2024-01-01 00:00:00 | 2024-10-14 00:00:00 |           288 |                 1 |
| 050726 | STANISLAUS SURGICAL                  | STH                 | 2024-01-01 00:00:00 | 2024-10-14 00:00:00 |           288 |                 1 |
| 743025 | EVEREST REHABILITATION HOSPITAL SAN  | RH                  | 2024-03-18 00:00:00 | 2024-12-31 00:00:00 |           289 |                 1 |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | 2024-01-01 00:00:00 | 2024-10-16 00:00:00 |           290 |                 1 |
| 400109 | HOSPITAL AUXILIO MUTUO SAN PABLO     | STH                 | 2023-12-15 00:00:00 | 2024-09-30 00:00:00 |           291 |                 1 |
| 034013 | ST. LUKES BEHAVIORAL HEALTH CENTER   | PH                  | 2024-06-01 00:00:00 | 2025-03-19 00:00:00 |           292 |                 1 |
| 180779 | CRITTENDEN COMMUNITY HOSPITAL LLC    | STH                 | 2024-03-13 00:00:00 | 2024-12-31 00:00:00 |           294 |                 1 |
| 100291 | MELBOURNE REGIONAL MEDICAL CENTER    | STH                 | 2024-01-01 00:00:00 | 2024-10-22 00:00:00 |           296 |                 1 |
| 360374 | MERCY HEALTH KINGS MILLS HOSPITAL    | STH                 | 2024-03-11 00:00:00 | 2024-12-31 00:00:00 |           296 |                 1 |
| 100217 | SEBASTIAN RIVER MEDICAL CENTER       | STH                 | 2024-01-01 00:00:00 | 2024-10-22 00:00:00 |           296 |                 1 |
| 100092 | ROCKLEDGE REGIONAL MEDICAL CENTER    | STH                 | 2024-01-01 00:00:00 | 2024-10-22 00:00:00 |           296 |                 1 |
| 362025 | SPECIALTY HOSPITAL OF LORAIN         | LTCH                | 2024-01-01 00:00:00 | 2024-10-23 00:00:00 |           297 |                 1 |
| 530037 | NORTH PLATTE VALLEY MEDICAL CENTER   | STH                 | 2023-10-16 00:00:00 | 2024-08-08 00:00:00 |           298 |                 1 |
| 103065 | ORLANDO REHABILITATION HOSPITAL  LLC | RH                  | 2024-08-03 00:00:00 | 2025-05-31 00:00:00 |           302 |                 1 |
| 192031 | CORNERSTONE SPECIALTY WEST MONROE    | LTCH                | 2024-09-01 00:00:00 | 2025-06-30 00:00:00 |           303 |                 1 |
| 170006 | MERCY HOSPITAL PITTSBURG             | STH                 | 2024-09-01 00:00:00 | 2025-06-30 00:00:00 |           303 |                 2 |
| 363026 | HILLSIDE HOSPITAL                    | RH                  | 2024-01-01 00:00:00 | 2024-10-29 00:00:00 |           303 |                 1 |
| 450200 | WADLEY REGIONAL MEDICAL CENTER       | STH                 | 2024-01-01 00:00:00 | 2024-10-30 00:00:00 |           304 |                 1 |
| 381319 | ST. ANTHONY HOSPITAL                 | CAH                 | 2024-07-01 00:00:00 | 2025-04-30 00:00:00 |           304 |                 1 |
| 181332 | FLEMING COUNTY HOSPITAL              | CAH                 | 2024-08-01 00:00:00 | 2025-05-31 00:00:00 |           304 |                 1 |
| 100249 | TAMPA GENERAL HOSPITAL CRYSTAL RIVER | STH                 | 2023-12-01 00:00:00 | 2024-09-30 00:00:00 |           305 |                 1 |
| 100071 | TGH BROOKSVILLE                      | STH                 | 2023-12-01 00:00:00 | 2024-09-30 00:00:00 |           305 |                 1 |
| 454159 | CEDAR HILLS BEHAVIORAL               | PH                  | 2024-02-28 00:00:00 | 2024-12-31 00:00:00 |           308 |                 1 |
| 220126 | STEWARD NORWOOD HOSPITAL             | STH                 | 2024-01-01 00:00:00 | 2024-11-04 00:00:00 |           309 |                 1 |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | 2024-08-19 00:00:00 | 2025-06-30 00:00:00 |           316 |                 1 |
| 331307 | CLIFTON-FINE HOSPITAL                | CAH                 | 2024-01-01 00:00:00 | 2024-11-11 00:00:00 |           316 |                 1 |
| 040015 | MENA MEDICAL CENTER                  | STH                 | 2024-01-01 00:00:00 | 2024-11-12 00:00:00 |           317 |                 1 |
| 261340 | MOSAIC MEDICAL CENTER - MARYVILLE    | CAH                 | 2024-08-13 00:00:00 | 2025-06-30 00:00:00 |           322 |                 1 |
| 394061 | WYOMING VALLEY BEHAVIORAL HEALTH     | PH                  | 2024-02-13 00:00:00 | 2024-12-31 00:00:00 |           323 |                 1 |
| 040153 | SW ARKANSAS REGIONAL MEDICAL CENTER  | STH                 | 2024-09-19 00:00:00 | 2025-08-08 00:00:00 |           324 |                 2 |
| 230013 | PONTIAC GENERAL HOSPITAL             | STH                 | 2024-01-01 00:00:00 | 2024-11-23 00:00:00 |           328 |                 1 |
| 184018 | BELLEFONTE HOSPITAL AND RECOVERY CEN | PH                  | 2024-02-07 00:00:00 | 2024-12-31 00:00:00 |           329 |                 1 |
| 453318 | NEXUS CHILDRENS HOSPITAL DALLAS      | CH                  | 2024-02-05 00:00:00 | 2024-12-31 00:00:00 |           331 |                 1 |
| 050457 | ST. MARYS MEDICAL CENTER             | STH                 | 2024-08-01 00:00:00 | 2025-06-30 00:00:00 |           334 |                 1 |
| 032004 | CORNERSTONE SPECIALTY TUCSON         | LTCH                | 2024-09-01 00:00:00 | 2025-07-31 00:00:00 |           334 |                 1 |
| 450518 | THE MEDICAL CTR OF SOUTHEAST TEXAS   | STH                 | 2023-12-01 00:00:00 | 2024-10-29 00:00:00 |           334 |                 1 |
| 150195 | UCHICAGO MEDICINE NORTHWEST INDIANA  | STH                 | 2024-07-31 00:00:00 | 2025-06-30 00:00:00 |           335 |                 1 |
| 454029 | ASCENSION SETON SHOAL CREEK          | PH                  | 2024-07-01 00:00:00 | 2025-05-31 00:00:00 |           335 |                 1 |
| 420080 | HILTON HEAD HOSPITAL                 | STH                 | 2024-02-01 00:00:00 | 2024-12-31 00:00:00 |           335 |                 1 |
| 420089 | EAST COOPER REGIONAL MEDICAL CENTER  | STH                 | 2024-02-01 00:00:00 | 2024-12-31 00:00:00 |           335 |                 1 |
| 110122 | SOUTH GEORGIA MEDICAL CENTER         | STH                 | 2023-11-01 00:00:00 | 2024-09-30 00:00:00 |           335 |                 2 |
| 104084 | NEUROBEHAVIORAL HEALTH OF THE PALM B | PH                  | 2024-02-01 00:00:00 | 2024-12-31 00:00:00 |           335 |                 1 |
| 110234 | SGMC BERRIEN CAMPUS                  | STH                 | 2023-11-01 00:00:00 | 2024-09-30 00:00:00 |           335 |                 2 |
| 111326 | SGMC  LANIER CAMPUS                  | CAH                 | 2023-11-01 00:00:00 | 2024-09-30 00:00:00 |           335 |                 2 |
| 452111 | ATRIUM MEDICAL CENTER                | LTCH                | 2023-12-01 00:00:00 | 2024-10-31 00:00:00 |           336 |                 1 |
| 523034 | PAM HEALTH REHAB HOSPITAL OF WAUSAU  | RH                  | 2024-05-30 00:00:00 | 2025-04-30 00:00:00 |           336 |                 1 |
| 440035 | TENNOVA HEALTHCARE CLARKSVILLE       | STH                 | 2023-10-01 00:00:00 | 2024-08-31 00:00:00 |           336 |                 2 |
| 010055 | FLOWERS HOSPITAL                     | STH                 | 2023-10-01 00:00:00 | 2024-08-31 00:00:00 |           336 |                 2 |
| 373025 | VALIR REHAB HOSPITAL                 | RH                  | 2024-01-01 00:00:00 | 2024-12-09 00:00:00 |           344 |                 1 |
| 743028 | EXALT HEALTH REHAB CONROE            | RH                  | 2024-09-17 00:00:00 | 2025-08-31 00:00:00 |           349 |                 1 |
| 103062 | PAM HEALTH REHAB HOSPITAL OF VENICE  | RH                  | 2024-01-17 00:00:00 | 2024-12-31 00:00:00 |           350 |                 1 |
| 040153 | WADLEY MEDICAL CENTER AT HOPE        | STH                 | 2023-10-01 00:00:00 | 2024-09-18 00:00:00 |           354 |                 2 |
| 174026 | CORTERRA OF WICHITA LLC              | PH                  | 2024-01-11 00:00:00 | 2024-12-31 00:00:00 |           356 |                 1 |
| 363047 | CINCINNATI REHABILITATION            | RH                  | 2024-01-08 00:00:00 | 2024-12-31 00:00:00 |           359 |                 1 |
| 172004 | HIGHCREST HOSPITAL AT OVERLAND PARK  | LTCH                | 2024-08-25 00:00:00 | 2025-08-31 00:00:00 |           372 |                 1 |
| 400120 | HOSPITAL PAVIA CAGUAS                | STH                 | 2023-12-20 00:00:00 | 2024-12-31 00:00:00 |           378 |                 1 |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | 2023-10-01 00:00:00 | 2024-10-16 00:00:00 |           382 |                 1 |
| 400005 | EASTERN HEALTH LLC                   | STH                 | 2023-12-13 00:00:00 | 2024-12-31 00:00:00 |           385 |                 1 |
| 364068 | HUBER HEIGHTS HOLDINGS LLC           | PH                  | 2023-12-13 00:00:00 | 2024-12-31 00:00:00 |           385 |                 1 |
| 103063 | REUNION REHABILITATION HOSPITAL JACK | RH                  | 2023-12-12 00:00:00 | 2024-12-31 00:00:00 |           386 |                 1 |
| 331322 | MASSENA MEMORIAL HOSPITAL            | CAH                 | 2023-12-07 00:00:00 | 2024-12-31 00:00:00 |           391 |                 1 |
| 040781 | HELENA REGIONAL MEDICAL CENTER       | STH                 | 2023-12-05 00:00:00 | 2024-12-31 00:00:00 |           393 |                 1 |
| 673096 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | 2023-12-04 00:00:00 | 2024-12-31 00:00:00 |           394 |                 1 |
| 260176 | ST. LUKES DES PERES HOSPITAL         | STH                 | 2024-07-01 00:00:00 | 2025-07-30 00:00:00 |           395 |                 1 |
| 040051 | BHMC-DREW COUNTY                     | STH                 | 2023-12-03 00:00:00 | 2024-12-31 00:00:00 |           395 |                 1 |
| 370112 | SEQUOYAH COUNTY CITY OF SALLISAW HOS | STH                 | 2024-04-01 00:00:00 | 2025-04-30 00:00:00 |           395 |                 1 |
| 400128 | HOSPITAL METRO HATO REY  INC.        | STH                 | 2024-01-01 00:00:00 | 2025-01-30 00:00:00 |           396 |                 1 |
| 452068 | HIGHCREST HOSPITAL OF WICHITA FALLS  | LTCH                | 2024-08-01 00:00:00 | 2025-08-31 00:00:00 |           396 |                 1 |
| 342017 | ASHEVILLE SPECIALTY HOSPITAL  LLC    | LTCH                | 2023-10-01 00:00:00 | 2024-10-30 00:00:00 |           396 |                 1 |
| 100220 | GULF COAST MEDICAL CENTER            | STH                 | 2023-10-01 00:00:00 | 2024-10-31 00:00:00 |           397 |                 1 |
| 100244 | CAPE CORAL HOSPITAL                  | STH                 | 2023-10-01 00:00:00 | 2024-10-31 00:00:00 |           397 |                 1 |
| 040780 | EUREKA SPRINGS HOSPITAL              | STH                 | 2023-12-01 00:00:00 | 2024-12-31 00:00:00 |           397 |                 1 |
| 100012 | LEE MEMORIAL HOSPITAL                | STH                 | 2023-10-01 00:00:00 | 2024-10-31 00:00:00 |           397 |                 1 |
| 113037 | REHABILITATION HOSPITAL OF ATLANTA   | RH                  | 2024-06-28 00:00:00 | 2025-07-31 00:00:00 |           399 |                 1 |
| 670326 | BRUSHY CREEK FAMILY HOSPITAL         | STH                 | 2023-11-29 00:00:00 | 2024-12-31 00:00:00 |           399 |                 1 |
| 040783 | DEWITT HOSPITAL & NURSING HOME  INC  | STH                 | 2024-05-27 00:00:00 | 2025-06-30 00:00:00 |           400 |                 1 |
| 450143 | ASCENSION SETON SMITHVILLE           | STH                 | 2024-07-01 00:00:00 | 2025-08-10 00:00:00 |           406 |                 1 |
| 063039 | PAM HEALTH REHAB HOSPITAL OF GREELEY | RH                  | 2024-03-20 00:00:00 | 2025-04-30 00:00:00 |           407 |                 1 |
| 054160 | RIVER VISTA BEHAVIORAL HEALTH        | PH                  | 2023-11-17 00:00:00 | 2024-12-31 00:00:00 |           411 |                 1 |
| 413026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | 2024-08-13 00:00:00 | 2025-09-30 00:00:00 |           414 |                 1 |
| 183033 | BAPTIST HEALTH REHABILITATION HOSPIT | RH                  | 2024-07-10 00:00:00 | 2025-08-31 00:00:00 |           418 |                 1 |
| 100077 | BAYFRONT HEALTH PORT CHARLOTTE       | STH                 | 2024-01-01 00:00:00 | 2025-02-28 00:00:00 |           425 |                 1 |
| 171387 | COFFEYVILLE REG MEDICAL CENTER  INC. | CAH                 | 2023-11-01 00:00:00 | 2024-12-31 00:00:00 |           427 |                 1 |
| 453321 | DRISCOLL CHLDRN HOSP RIO GRANDE VALL | CH                  | 2024-06-20 00:00:00 | 2025-08-31 00:00:00 |           438 |                 1 |
| 531317 | NORTH PLATTE VALLEY MEDICAL CENTER   | CAH                 | 2024-08-09 00:00:00 | 2025-10-31 00:00:00 |           449 |                 1 |
| 523033 | ENCOMPASS HEALTH REHABILITATION OF F | RH                  | 2023-12-01 00:00:00 | 2025-02-28 00:00:00 |           456 |                 1 |

## Hospitals with more than one report (164)



|    ccn | hospital_name                        | ccn_facility_type   | fy_begin            | fy_end              |   period_days | is_latest_for_ccn   |
|-------:|:-------------------------------------|:--------------------|:--------------------|:--------------------|--------------:|:--------------------|
| 010055 | FLOWERS HOSPITAL                     | STH                 | 2023-10-01 00:00:00 | 2024-08-31 00:00:00 |           336 | False               |
| 010055 | FLOWERS HOSPITAL                     | STH                 | 2024-09-01 00:00:00 | 2025-08-31 00:00:00 |           365 | True                |
| 010128 | JACKSON MEDICAL CENTER               | STH                 | 2024-01-01 00:00:00 | 2024-09-29 00:00:00 |           273 | False               |
| 010128 | JACKSON MEDICAL CENTER               | STH                 | 2024-09-30 00:00:00 | 2025-09-30 00:00:00 |           366 | True                |
| 034032 | COPPER SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 034032 | COPPER SPRINGS                       | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 040153 | WADLEY MEDICAL CENTER AT HOPE        | STH                 | 2023-10-01 00:00:00 | 2024-09-18 00:00:00 |           354 | False               |
| 040153 | SW ARKANSAS REGIONAL MEDICAL CENTER  | STH                 | 2024-09-19 00:00:00 | 2025-08-08 00:00:00 |           324 | True                |
| 050238 | USC ARCADIA HOSPITAL                 | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 050238 | USC ARCADIA HOSPITAL                 | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 050481 | WEST HILLS HOSPITAL                  | STH                 | 2024-01-01 00:00:00 | 2024-03-28 00:00:00 |            88 | False               |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | 2024-03-29 00:00:00 | 2024-06-30 00:00:00 |            94 | False               |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 050551 | UCI HEALTH - LOS ALAMITOS            | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 | False               |
| 050551 | UCI HEALTH - LOS ALAMITOS            | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 050570 | FOUNTAIN VALLEY REG MEDICAL CENTER   | STH                 | 2024-01-01 00:00:00 | 2024-03-26 00:00:00 |            86 | False               |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 | False               |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 | True                |
| 050581 | UCI  HEALTH - LAKEWOOD               | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 | False               |
| 050581 | UCI  HEALTH - LAKEWOOD               | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 | False               |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 | True                |
| 050855 | KFH - SAN MARCOS                     | STH                 | 2023-10-11 00:00:00 | 2023-12-31 00:00:00 |            82 | False               |
| 050855 | KFH - SAN MARCOS                     | STH                 | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |           366 | True                |
| 060049 | YAMPA VALLEY MEDICAL CENTER          | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 | False               |
| 060049 | YAMPA VALLEY MEDICAL CENTER          | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 060118 | ST. ANTHONY SUMMIT HOSPITAL          | STH                 | 2024-01-12 00:00:00 | 2024-06-30 00:00:00 |           171 | False               |
| 060118 | ST. ANTHONY SUMMIT HOSPITAL          | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | 2023-10-20 00:00:00 | 2024-06-30 00:00:00 |           255 | False               |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 064028 | DENVER SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 064028 | DENVER SPRINGS                       | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 090003 | HOWARD UNIVERSITY HOSPITAL CORP      | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 090003 | HOWARD UNIVERSITY HOSPITAL CORP      | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | 2023-11-01 00:00:00 | 2024-05-31 00:00:00 |           213 | False               |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | 2024-06-01 00:00:00 | 2025-05-31 00:00:00 |           365 | True                |
| 103061 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | 2023-11-14 00:00:00 | 2024-03-31 00:00:00 |           139 | False               |
| 103061 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | 2024-04-01 00:00:00 | 2025-03-31 00:00:00 |           365 | True                |
| 110122 | SOUTH GEORGIA MEDICAL CENTER         | STH                 | 2023-10-01 00:00:00 | 2023-10-31 00:00:00 |            31 | False               |
| 110122 | SOUTH GEORGIA MEDICAL CENTER         | STH                 | 2023-11-01 00:00:00 | 2024-09-30 00:00:00 |           335 | True                |
| 110234 | SGMC BERRIEN CAMPUS                  | STH                 | 2023-10-01 00:00:00 | 2023-10-31 00:00:00 |            31 | False               |
| 110234 | SGMC BERRIEN CAMPUS                  | STH                 | 2023-11-01 00:00:00 | 2024-09-30 00:00:00 |           335 | True                |
| 111326 | SGMC  LANIER CAMPUS                  | CAH                 | 2023-10-01 00:00:00 | 2023-10-31 00:00:00 |            31 | False               |
| 111326 | SGMC  LANIER CAMPUS                  | CAH                 | 2023-11-01 00:00:00 | 2024-09-30 00:00:00 |           335 | True                |
| 152028 | VIBRA HOSPITAL OF NORTHWEST INDIANA  | LTCH                | 2023-11-01 00:00:00 | 2023-12-31 00:00:00 |            61 | False               |
| 152028 | NW INDIANA-AMG SPECIALTY HOSPITAL    | LTCH                | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |           366 | True                |
| 160029 | UNIVERSITY OF IOWA HEALTH CARE MEDIC | STH                 | 2024-01-31 00:00:00 | 2024-06-30 00:00:00 |           152 | False               |
| 160029 | UNIVERSITY OF IOWA HEALTH CARE MEDIC | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 161382 | ST. ANTHONY REGIONAL HOSPITAL        | CAH                 | 2024-03-18 00:00:00 | 2024-06-30 00:00:00 |           105 | False               |
| 161382 | ST. ANTHONY REGIONAL HOSPITAL        | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 170006 | VIA CHRISTI HOSPITAL PITTSBURG  INC. | STH                 | 2024-04-01 00:00:00 | 2024-08-31 00:00:00 |           153 | False               |
| 170006 | MERCY HOSPITAL PITTSBURG             | STH                 | 2024-09-01 00:00:00 | 2025-06-30 00:00:00 |           303 | True                |
| 170049 | OLATHE MEDICAL CENTER                | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 170049 | OLATHE MEDICAL CENTER                | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 170109 | MIAMI COUNTY MEDICAL CENTER          | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 170109 | MIAMI COUNTY MEDICAL CENTER          | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 174027 | ST. VERONICA                         | PH                  | 2024-02-22 00:00:00 | 2024-06-30 00:00:00 |           130 | False               |
| 174027 | ST. VERONICA                         | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 180009 | KINGS DAUGHTERS MEDICAL CENTER       | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 | False               |
| 180009 | KINGS DAUGHTERS MEDICAL CENTER       | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 180066 | LOGAN MEMORIAL HOSPITAL              | STH                 | 2024-03-01 00:00:00 | 2024-06-30 00:00:00 |           122 | False               |
| 180066 | THE MEDICAL CENTER AT RUSSELLVILLE   | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 | True                |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | 2024-04-01 00:00:00 | 2024-06-30 00:00:00 |            91 | False               |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 194120 | STONEBRIDGE BEHAVIORAL HOSPITAL      | PH                  | 2023-11-17 00:00:00 | 2023-12-31 00:00:00 |            45 | False               |
| 194120 | STONEBRIDGE BEHAVIORAL HOSPITAL      | PH                  | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |           366 | True                |
| 210002 | UNIVERSITY OF MARYLAND MED SYS       | STH                 | 2024-02-01 00:00:00 | 2024-06-30 00:00:00 |           151 | False               |
| 210002 | UNIVERSITY OF MARYLAND MED SYS       | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 214022 | UPPER CHESAPEAKE BEHAVIORAL HEALTH   | PH                  | 2024-03-21 00:00:00 | 2024-06-30 00:00:00 |           102 | False               |
| 214022 | UPPER CHESAPEAKE BEHAVIORAL HEALTH   | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 224047 | WESTERN MASSACHUSETTS BEHAVIORAL HOS | PH                  | 2023-11-22 00:00:00 | 2023-12-31 00:00:00 |            40 | False               |
| 224047 | WESTERN MASSACHUSETTS BEHAVIORAL HOS | PH                  | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |           366 | True                |
| 240047 | ST. LUKES HOSPITAL OF DULUTH         | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 240047 | ST. LUKES HOSPITAL OF DULUTH         | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 241308 | ASPIRUS LAKE VIEW HOSPITAL           | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 241308 | ASPIRUS LAKE VIEW HOSPITAL           | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 250017 | TRACE REGIONAL HOSPITAL              | STH                 | 2024-01-22 00:00:00 | 2024-06-30 00:00:00 |           161 | False               |
| 250017 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | 2024-07-01 00:00:00 | 2024-08-18 00:00:00 |            49 | True                |
| 250042 | DELTA HEALTH NORTHWEST REGIONAL      | STH                 | 2023-10-01 00:00:00 | 2024-01-31 00:00:00 |           123 | False               |
| 250042 | NORTHWEST MS REGIONAL MEDICAL CTR    | STH                 | 2024-02-01 00:00:00 | 2024-09-30 00:00:00 |           243 | True                |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | 2023-11-01 00:00:00 | 2023-12-31 00:00:00 |            61 | False               |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |           366 | True                |
| 261311 | MERCY HOSPITAL PERRY COUNTY          | CAH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 | False               |
| 261311 | MERCY HOSPITAL PERRY COUNTY          | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 281310 | REGIONAL WEST GARDEN COUNTY HOSPITAL | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 281310 | GARDEN COUNTY HEALTH SERVICES        | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 294010 | SPRING MOUNTAIN SAHARA               | PH                  | 2024-01-01 00:00:00 | 2024-07-31 00:00:00 |           213 | False               |
| 294010 | SPRING MOUNTAIN SAHARA               | PH                  | 2024-08-01 00:00:00 | 2024-12-31 00:00:00 |           153 | True                |
| 294011 | SPRING MOUNTAIN TREATMENT CENTER     | PH                  | 2024-01-01 00:00:00 | 2024-07-31 00:00:00 |           213 | False               |
| 294011 | SPRING MOUNTAIN TREATMENT CENTER     | PH                  | 2024-08-01 00:00:00 | 2024-12-31 00:00:00 |           153 | True                |
| 294016 | DESERT WINDS HOSPITAL                | PH                  | 2024-01-01 00:00:00 | 2024-07-31 00:00:00 |           213 | False               |
| 294016 | THRIVE BEHAVIORAL HEALTH             | PH                  | 2024-08-01 00:00:00 | 2024-12-31 00:00:00 |           153 | True                |
| 340042 | ONSLOW MEMORIAL HOSPITAL             | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 | False               |
| 340042 | ONSLOW MEMORIAL HOSPITAL             | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 344032 | TRIANGLE SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 344032 | TRIANGLE SPRINGS                     | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 360071 | VAN WERT COUNTY HOSPITAL             | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 360071 | VAN WERT COUNTY HOSPITAL             | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 360121 | COMMUNITY HOSPITAL OF WILLIAMS CITY  | STH                 | 2023-10-01 00:00:00 | 2023-12-31 00:00:00 |            92 | False               |
| 360121 | COMMUNITY HOSPITAL OF WILLIAMS CITY  | STH                 | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |           366 | True                |
| 360203 | SOUTHEASTERN OHIO REG MED CTR        | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 360203 | SOUTHEASTERN OHIO REG MED CTR        | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 360361 | KINGS DAUGHTERS MED CENTER OHIO      | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 | False               |
| 360361 | KINGS DAUGHTERS MED CENTER OHIO      | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 361327 | CHWC-MONTPELIER                      | CAH                 | 2023-10-01 00:00:00 | 2023-12-31 00:00:00 |            92 | False               |
| 361327 | CHWC-MONTPELIER                      | CAH                 | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |           366 | True                |
| 364049 | DUBLIN SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 364049 | DUBLIN SPRINGS                       | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 364051 | BECKETT SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 364051 | BECKETT SPRINGS                      | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 364053 | HIGHLAND SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 364053 | HIGHLAND SPRINGS                     | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | 2023-11-01 00:00:00 | 2024-06-30 00:00:00 |           243 | False               |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 370006 | INTEGRIS HEALTH PONCA CITY HOSPITAL  | STH                 | 2023-11-01 00:00:00 | 2024-06-30 00:00:00 |           243 | False               |
| 370006 | INTEGRIS HEALTH PONCA CITY HOSPITAL  | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 370245 | CLINTON REGIONAL HOSPITAL            | STH                 | 2024-02-15 00:00:00 | 2024-06-30 00:00:00 |           137 | False               |
| 370245 | CLINTON REGIONAL HOSPITAL            | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 374025 | OAKWOOD SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 374025 | OAKWOOD SPRINGS                      | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 394059 | GEISINGER BEHAVIORAL HEALTH CTR NE   | PH                  | 2023-10-18 00:00:00 | 2024-06-30 00:00:00 |           257 | False               |
| 394059 | GEISINGER BEHAVIORAL HEALTH CTR NE   | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 400134 | SAN JORGE CHILDRENS HOSPITAL INC.    | STH                 | 2024-01-01 00:00:00 | 2024-06-06 00:00:00 |           158 | False               |
| 400134 | THE SAN JORGE HOSPITAL INC.          | STH                 | 2024-06-07 00:00:00 | 2024-12-31 00:00:00 |           208 | True                |
| 440035 | TENNOVA HEALTHCARE CLARKSVILLE       | STH                 | 2023-10-01 00:00:00 | 2024-08-31 00:00:00 |           336 | False               |
| 440035 | TENNOVA HEALTHCARE CLARKSVILLE       | STH                 | 2024-09-01 00:00:00 | 2025-08-31 00:00:00 |           365 | True                |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | 2024-03-11 00:00:00 | 2024-06-30 00:00:00 |           112 | False               |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 451372 | MULESHOE AREA MEDICAL CENTER         | CAH                 | 2023-10-01 00:00:00 | 2024-02-29 00:00:00 |           152 | False               |
| 451372 | MULESHOE AREA MEDICAL CENTER         | CAH                 | 2024-03-01 00:00:00 | 2024-09-30 00:00:00 |           214 | True                |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | 2023-11-01 00:00:00 | 2023-12-31 00:00:00 |            61 | False               |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | 2024-01-01 00:00:00 | 2024-12-31 00:00:00 |           366 | True                |
| 454119 | CARROLLTON SPRINGS                   | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 454119 | CARROLLTON SPRINGS                   | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 454124 | MESA SPRINGS                         | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 454124 | MESA SPRINGS                         | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 454127 | ROCK SPRINGS                         | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 454127 | ROCK SPRINGS                         | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | 2024-07-01 00:00:00 | 2024-09-29 00:00:00 |            91 | True                |
| 454131 | WESTPARK SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 454131 | WESTPARK SPRINGS                     | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 454144 | WOODLAND SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 454144 | WOODLAND SPRINGS                     | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 504013 | RAINIER SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 504013 | RAINIER SPRINGS                      | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 513025 | PETERSON HEALTHCARE AND REHAB        | RH                  | 2024-01-01 00:00:00 | 2024-04-08 00:00:00 |            99 | False               |
| 513025 | SENECA REHABILITATION HOSPITAL       | RH                  | 2024-04-09 00:00:00 | 2024-12-31 00:00:00 |           267 | True                |
| 520045 | THEDACARE REGIONAL MEDICAL CENTER -  | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 520045 | THEDACARE REGIONAL MEDICAL CENTER -  | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 520160 | THEDACARE REGIONAL MEDICAL CENTER AP | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 520160 | THEDACARE REGIONAL MEDICAL CENTER AP | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 521326 | THEDACARE MEDICAL CENTER-NEW LONDON  | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 521326 | THEDACARE MEDICAL CENTER-NEW LONDON  | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 521346 | THEDACARE MEDICAL CENTER - SHAWANO   | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 521346 | THEDACARE MEDICAL CENTER - SHAWANO   | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 521355 | THEDACARE-BERLIN                     | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 521355 | THEDACARE-BERLIN                     | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |

## No match in Hospital General Information (865)

These have no hospital type, star rating, or Care Compare address.

|    ccn | hospital_name                        | ccn_facility_type   |
|-------:|:-------------------------------------|:--------------------|
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 |
| 010018 | CALLAHAN EYE FOUNDATION HOSP         | STH                 |
| 010059 | LAWRENCE MEDICAL CENTER              | STH                 |
| 010069 | MEDICAL CENTER BARBOUR               | STH                 |
| 010073 | CLAY COUNTY HOSPITAL                 | STH                 |
| 010102 | JOHN PAUL JONES HOSPITAL             | STH                 |
| 010120 | MONROE COUNTY HOSPITAL               | STH                 |
| 010125 | LAKELAND COMMUNITY HOSPITAL          | STH                 |
| 010175 | EAMC-LANIER                          | STH                 |
| 012006 | INFIRMARY LTAC HOSPITAL              | LTCH                |
| 012008 | SSH - BIRMINGHAM                     | LTCH                |
| 012009 | NOLAND HOSPITAL BIRMINGHAM II        | LTCH                |
| 012010 | NOLAND HOSPITAL DOTHAN II            | LTCH                |
| 012011 | NOLAND HOSPITAL ANNISTON II          | LTCH                |
| 012012 | NOLAND HOSPITAL TUSCALOOSA II        | LTCH                |
| 012014 | NORTH ALABAMA SPECIALTY HOSPITAL     | LTCH                |
| 013025 | ENCOMPASS HEALTH LAKESHORE REHABILIT | RH                  |
| 013028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 013029 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 013030 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 013031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 013032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 013033 | REGIONAL REHABILITATION HOSPITAL     | RH                  |
| 014013 | PREMIER BEH SOLUTIONS OF ALABAMA     | PH                  |
| 014019 | CREEKSIDE HOSPITAL                   | PH                  |
| 022001 | ALASKA SPECIALTY HOSPITAL  LLC       | LTCH                |
| 030131 | OASIS HOSPITAL                       | STH                 |
| 032001 | SSH - PHOENIX                        | LTCH                |
| 032002 | SSH - TUCSON                         | LTCH                |
| 032004 | CORNERSTONE SPECIALTY TUCSON         | LTCH                |
| 032005 | SSH - ARIZONA  INC.                  | LTCH                |
| 032006 | PHOENIX SPECIALTY HOSPITAL           | LTCH                |
| 033025 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 033028 | ENCOMPASS HEALTH REHABILITATION INST | RH                  |
| 033029 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 033032 | ENCOMPASS HEALTH VALLEY OF THE SUN R | RH                  |
| 033034 | YUMA REHABILITATION HOSPITAL  AN AFF | RH                  |
| 033036 | MOUNTAIN VALLEY REGIONAL REHABILITAT | RH                  |
| 033037 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 033038 | SCOTTSDALE HRH                       | RH                  |
| 033039 | COBALT REHAB HOSPITAL SURPRISE       | RH                  |
| 033040 | DIGNITY HEALTH EAST VALLEY REHABILIT | RH                  |
| 033041 | REHABILITATION HOSPITAL OF NORTHERN  | RH                  |
| 033042 | BHSM REHABILITATION                  | RH                  |
| 033043 | REUNION REHABILITATION HOSPITAL PHOE | RH                  |
| 033044 | DIGNITY HEALTH EAST VALLEY REHABILIT | RH                  |
| 033045 | REUNION REHABILITATION HOSPITAL PEOR | RH                  |
| 033046 | CLEARSKY REHABILIATION HOSPITAL OF W | RH                  |
| 040015 | MENA MEDICAL CENTER                  | STH                 |
| 040067 | MAGNOLIA REGIONAL HEALTH SYSTEM  INC | STH                 |
| 040072 | BHMC- STUTTGART                      | STH                 |
| 040153 | SW ARKANSAS REGIONAL MEDICAL CENTER  | STH                 |
| 040153 | WADLEY MEDICAL CENTER AT HOPE        | STH                 |
| 041316 | SMC MEDICAL CENTER                   | CAH                 |
| 042004 | ARKANSAS EXTENDED CARE HOSP-HOT SPRI | LTCH                |
| 042006 | SSH - FORT SMITH                     | LTCH                |
| 042008 | ARKANSAS EXTENDED CARE HOSPITAL-FT S | LTCH                |
| 042009 | RH OF NORTHWESTARKANSAS  LLC         | LTCH                |
| 042010 | CORNERSTONE SPECIALTY LITTLE ROCK    | LTCH                |
| 042011 | ADVANCED CARE HOSPITAL OF WHITE CO.  | LTCH                |
| 042012 | BAPTIST HEALTH EXTENDED CARE         | LTCH                |
| 042013 | CONTINUED CARE HOSPITAL JONESBORO    | LTCH                |
| 043026 | BAPTIST HEALTH REHABILITATION INSTIT | RH                  |
| 043028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 043029 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 043031 | CHI ST. VINCENT SHERWOOD REHABILITAT | RH                  |
| 043032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 043033 | CONWAY REGIONAL REHABILITATION HOSPI | RH                  |
| 043034 | SOUTHEAST REHAB LLC                  | RH                  |
| 043035 | CHI ST. VINCENT HOT SPRINGS REHABILI | RH                  |
| 043036 | ROGERS REHABILITATION HOSPITAL       | RH                  |
| 043037 | MERCY REHABILITATION HOSPITAL FORT S | RH                  |
| 043038 | JEFFERSON REGIONAL REHABILITATION AN | RH                  |
| 044013 | BHC PINNACLE POINTE HOSPITAL LLC     | PH                  |
| 050125 | REGIONAL MEDICAL CENTER OF SAN JOSE  | STH                 |
| 050435 | FALLBROOK DISTRICT HOSPITAL          | STH                 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 |
| 050785 | DOCS SURGICAL HOSPITAL               | STH                 |
| 051990 | SUNLAND HOME FOUNDATION              | RNMHC               |
| 051991 | BROADVIEW  INC.                      | RNMHC               |
| 051993 | ARDEN WOOD  INC.                     | RNMHC               |
| 052031 | BARLOW RESPIRATORY HOSPITAL          | LTCH                |
| 052032 | KINDRED HOSPITAL LOS ANGELES         | LTCH                |
| 052033 | VIBRA HOSPITAL OF SACRAMENTO         | LTCH                |
| 052034 | KINDRED HOSPITAL SAN FRANCISCO       | LTCH                |
| 052035 | KINDRED HOSPITAL WESTMINSTER         | LTCH                |
| 052036 | KINDRED HOSPITAL SAN DIEGO           | LTCH                |
| 052037 | KINDRED HOSPITAL ONTARIO             | LTCH                |
| 052038 | KINDRED HOSPITAL LA MIRADA           | LTCH                |
| 052039 | KINDRED HOSPITAL BREA                | LTCH                |
| 052043 | KENTFIELD & SAN FRANCISCO SPECIALTY  | LTCH                |
| 052044 | SELECT SPECIALTY HOSPITAL - SAN DIEG | LTCH                |
| 052045 | KINDRED HOSPITAL BALDWIN PARK        | LTCH                |
| 052046 | KINDRED HOSPITAL PARAMOUNT           | LTCH                |
| 052047 | NORTHERN CALIFORNIA REHAB HOSPITAL   | LTCH                |
| 052049 | KINDRED HOSPITAL RANCHO              | LTCH                |
| 052050 | KINDRED HOSPITAL SOUTH BAY           | LTCH                |
| 052052 | KINDRED HOSPITAL RIVERSIDE           | LTCH                |
| 052054 | MONROVIA MEMORIAL HOSPITAL           | LTCH                |
| 052055 | CENTRAL VALLEY SPECIALTY HOSPITAL    | LTCH                |
| 052057 | SONOMA SPECIALTY HOSPITAL LLC        | LTCH                |
| 053031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 053032 | SAN JOAQUIN VALLEY REHAB HOSPITAL    | RH                  |
| 053034 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 053037 | SAN BERNARDINO - BALLARD REHAB HOSPI | RH                  |
| 053038 | TOTALLY KIDS REHABILITATION HOSPITAL | RH                  |
| 053039 | CALIFORNIA REHABILITATION INSTITUTE  | RH                  |
| 053040 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 053041 | REHABILITATION HOSPITAL OF SOUTHERN  | RH                  |
| 053042 | ENCOMPASS HEALTH REHABILITATION OF M | RH                  |
| 053043 | PALOMAR HEALTH REHABILITATION INSTIT | RH                  |
| 053044 | BAKERSFIELD REHABILITATION HOSPITAL  | RH                  |
| 053045 | 10240 SACRAMENTO REHABILITATION HOSP | RH                  |
| 053046 | SACRAMENTO SIERRA REHAB HOSPITAL     | RH                  |
| 053047 | 10220 STOCKTON REGIONAL REHABILITATI | RH                  |
| 054156 | MOTION PICTURE AND TELEVISION FUND   | PH                  |
| 062009 | KINDRED HOSPITAL DENVER              | LTCH                |
| 062011 | CRAIG HOSPITAL                       | LTCH                |
| 062012 | PAM SPECIALTY HOSPITAL OF DENVER     | LTCH                |
| 062013 | KINDRED HOSPITAL AURORA              | LTCH                |
| 062014 | VIBRA HOSPITAL DENVER                | LTCH                |
| 062017 | NORTHERN COLORADO LONG TERM ACUTE HO | LTCH                |
| 063027 | SPALDING REHAB HOSPITAL              | RH                  |
| 063030 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 063033 | NORTHERN COLORADO REHABILITATION HOS | RH                  |
| 063034 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 063035 | DENVER REGIONAL REHABILITATION HOSPI | RH                  |
| 063036 | DENVER REHABILITATION HOSPITAL  LLC  | RH                  |
| 063037 | PAM SPEC. HOSPITAL OF WESTMINSTER    | RH                  |
| 063038 | REUNION REHABILITATION HOSPITAL INVE | RH                  |
| 063039 | PAM HEALTH REHAB HOSPITAL OF GREELEY | RH                  |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  |
| 064029 | JOHNSTOWN HEIGHTS BEHAVIORAL HEALTH  | PH                  |
| 070012 | ROCKVILLE GENERAL HOSPITAL  INC.     | STH                 |
| 070040 | HEBREW HOME & HOSPITAL               | STH                 |
| 072003 | GAYLORD HOSPITAL  INC                | LTCH                |
| 072004 | HOSPITAL FOR SPECIAL CARE            | LTCH                |
| 073025 | MOUNT SINAI REHABILITATION HOSPTIAL  | RH                  |
| 082000 | SSH - WILMINGTON  INC                | LTCH                |
| 083026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 083027 | PAM REHAB HOSPITAL OF DOVER          | RH                  |
| 083028 | PAM REHAB HOSPITAL OF GEORGETOWN     | RH                  |
| 092002 | SPECIALTY HOSPITAL CAPITOL HILL      | LTCH                |
| 092003 | BRIDGEPOINT CC HOSP- NATIONAL HARBOR | LTCH                |
| 093025 | NATIONAL REHABILITATION HOSPITAL     | RH                  |
| 100047 | BAYFRONT HEALTH PUNTA GORDA          | STH                 |
| 100048 | JAY HOSPITAL                         | STH                 |
| 100092 | ROCKLEDGE REGIONAL MEDICAL CENTER    | STH                 |
| 102001 | SSH - MIAMI                          | LTCH                |
| 102003 | SSH -ORLANDO                         | LTCH                |
| 102009 | KINDRED HOSPITAL BAY AREA ST. PETERS | LTCH                |
| 102010 | KINDRED HOSPITAL SOUTH FLORIDA       | LTCH                |
| 102012 | CURAHEALTH JACKSONVILLE LLC          | LTCH                |
| 102013 | KINDRED HOSPITAL CENTRAL TAMPA       | LTCH                |
| 102015 | KINDRED HOSPITAL NORTH FLORIDA       | LTCH                |
| 102017 | SSH - PANAMA CITY  INC               | LTCH                |
| 102018 | PAM SPECIALTY HOSPITAL OF SARASOTA   | LTCH                |
| 102019 | KINDRED HOSPITAL OCALA               | LTCH                |
| 102020 | SSH -TALLAHASSEE  INC.               | LTCH                |
| 102021 | BAYCARE ALLIANT HOSPITAL             | LTCH                |
| 102022 | SSH - GAINESVILLE INC                | LTCH                |
| 102023 | SSH - PALM BEACH  LLC                | LTCH                |
| 102024 | SSH - PENSACOLA INC                  | LTCH                |
| 102025 | KINDRED HOSPITAL THE PALM BEACHES    | LTCH                |
| 102026 | ADVENTHEALTH CONNERTON               | LTCH                |
| 102027 | KINDRED HOSPITAL MELBOURNE           | LTCH                |
| 102028 | SSH - THE VILLAGES                   | LTCH                |
| 102029 | SSH - FORT MYERS                     | LTCH                |
| 102030 | SSH - DAYTONA BEACH                  | LTCH                |
| 102031 | SSH - MIAMI LAKES                    | LTCH                |
| 103026 | ST. CATHERINES REHAB HOSPITAL        | RH                  |
| 103027 | ST JOHNS REHABILITATION HOSPITAL     | RH                  |
| 103028 | ENCOMPASS HEALTH REHABILITATION HOS  | RH                  |
| 103031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103033 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103034 | SEA PINES REHABILITATION HOSPITAL  A | RH                  |
| 103036 | WEST GABLES REHABILITATION HOSPITAL  | RH                  |
| 103037 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103038 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103039 | BROOKS REHABILITATION                | RH                  |
| 103040 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103042 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103043 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103044 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103045 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103046 | ARCHER REHABILITATION  LLC           | RH                  |
| 103047 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103048 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103049 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103050 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103051 | TAMPA GENERAL REHABILIATION HOSPITAL | RH                  |
| 103052 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103053 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103054 | REHABILIATION HOSPITAL OF NAPLES     | RH                  |
| 103055 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103056 | PAM HEALTH REHAB HOSPITAL OF TAVARES | RH                  |
| 103057 | PAM HEALTH REHAB HOSPITAL OF JUPITER | RH                  |
| 103061 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  |
| 103061 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  |
| 103062 | PAM HEALTH REHAB HOSPITAL OF VENICE  | RH                  |
| 103063 | REUNION REHABILITATION HOSPITAL JACK | RH                  |
| 103064 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103065 | ORLANDO REHABILITATION HOSPITAL  LLC | RH                  |
| 103066 | NORTH FLORIDA REHABILITATION HOSPITA | RH                  |
| 110135 | TAYLOR REGIONAL HOSPITAL             | STH                 |
| 110780 | FANNIN REGIONAL HOSPITAL             | STH                 |
| 110781 | TAYLOR REGIONAL HOSPITAL             | STH                 |
| 112000 | ROOSEVELT WARM SPRINGS LTAC HOSPITAL | LTCH                |
| 112003 | SHEPHERD CENTER                      | LTCH                |
| 112004 | SSH - ES MIDTOWN ATLANTA             | LTCH                |
| 112006 | EMORY LONG TERM ACUTE CARE           | LTCH                |
| 112007 | KENNESTONE HOSPITAL AT WINDY HILL    | LTCH                |
| 112011 | SSH - SAVANNAH  INC.                 | LTCH                |
| 112012 | COLUMBUS SPECIALTY HOSPITAL          | LTCH                |
| 112013 | SSH - AUGUSTA UH INC                 | LTCH                |
| 112016 | REGENCY HOSPITAL OF MACON  LLC       | LTCH                |
| 112017 | LANDMARK HOSPITAL OF ATHENS  LLC     | LTCH                |
| 112018 | LANDMARK HOSPITAL OF SAVANNAH        | LTCH                |
| 113028 | ROOSEVELT WARM SPRINGS REHAB HOSP    | RH                  |
| 113029 | AHN REHABILITATION HOSPITAL          | RH                  |
| 113030 | WALTON REHABILITATION HOSPITAL  AN A | RH                  |
| 113031 | EMORY REHABILITATION HOSPITAL        | RH                  |
| 113032 | REHABILITATION HOSPITAL OF NEWNAN    | RH                  |
| 113033 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 113034 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 113035 | REHABILITATION HOSPITAL OF HENRY     | RH                  |
| 113037 | REHABILITATION HOSPITAL OF ATLANTA   | RH                  |
| 122001 | LEAHI HOSPITAL                       | LTCH                |
| 123025 | REHABILITATION HOSPITAL OF THE PACIF | RH                  |
| 124001 | SUTTER PACIFIC KAHI MOHALA HOSP      | PH                  |
| 131308 | CASCADE MEDICAL CENTER               | CAH                 |
| 132001 | NORTHERN IDAHO ADVANCED CARE HOSPITA | LTCH                |
| 132002 | VIBRA HOSPITAL OF BOISE              | LTCH                |
| 133027 | REHABILITATION HOSPITAL OF THE NORTH | RH                  |
| 133028 | SAINT ALPHONSUS REGIONAL REHABILITAT | RH                  |
| 134018 | STATE HOSPITAL WEST                  | PH                  |
| 140001 | GRAHAM HOSPITAL ASSOCIATION          | STH                 |
| 140147 | RICHLAND MEMORIAL HOSPITAL           | STH                 |
| 140310 | RUSH SPECIALTY HOSPITAL              | STH                 |
| 142006 | KINDRED HOSPITAL SYCAMORE            | LTCH                |
| 142008 | KINDRED HOSPITAL CHICAGO             | LTCH                |
| 142009 | KINDRED HOSPITAL LAKESHORE           | LTCH                |
| 142010 | RML HEALTH PROVIDERS  L.P.           | LTCH                |
| 142011 | HOLY FAMILY MEDICAL CENTER           | LTCH                |
| 142013 | OSF DIVINE MERCY CONT CARE HOSPITAL  | LTCH                |
| 143025 | SCHWAB REHAB HOSP & CARE NETWORK     | RH                  |
| 143026 | SHIRLEY RYAN ABILITYLAB              | RH                  |
| 143027 | MARIANJOY REHAB HOSPITAL & CLINIC    | RH                  |
| 143028 | VAN MATRE ENCOMPASS HEALTH REHABILIT | RH                  |
| 143029 | ANDERSON REHABILITATION HOSPITAL     | RH                  |
| 143030 | THE REHABILITATION INSTITUTE OF SOUT | RH                  |
| 143031 | ENCOMPASS HEALTH REHABILITATION INST | RH                  |
| 143032 | THE QUAD CITIES REHABILITATION INSTI | RH                  |
| 144039 | GARFIELD PARK HOSPITAL               | PH                  |
| 150158 | IU HEALTH WEST HOSPITAL              | STH                 |
| 150161 | IU HEALTH NORTH HOSPITAL             | STH                 |
| 150191 | FRANCISCAN BEACON HOSPITAL           | STH                 |
| 150193 | FRANCISCAN HEALTH ORTHOPEDIC CARMEL  | STH                 |
| 152007 | KINDRED HOSPITAL INDIANAPOLIS        | LTCH                |
| 152013 | KINDRED HOSPITAL INDIANAPOLIS NORTH  | LTCH                |
| 152014 | SSH - EVANSVILLE  LLC.               | LTCH                |
| 152020 | ASCENSION ST VINCENT SETON SPECIALTY | LTCH                |
| 152024 | RH OF NORTHWEST INDIANA  LLC         | LTCH                |
| 152025 | CENTRAL INDIANA-AMG SPECIALTY HOSPIT | LTCH                |
| 152028 | NW INDIANA-AMG SPECIALTY HOSPITAL    | LTCH                |
| 152028 | VIBRA HOSPITAL OF NORTHWEST INDIANA  | LTCH                |
| 153025 | ENCOMPASS HEALTH DEACONESS REHABILIT | RH                  |
| 153028 | REHABILITATION HOSPITAL OF INDIANA   | RH                  |
| 153030 | REHABILITATION HOSPITAL OF FT WAYNE  | RH                  |
| 153037 | SOUTHERN INDIANA REHAB HOSPITAL      | RH                  |
| 153042 | LAFAYETTE REGIONAL REHABILITATION HO | RH                  |
| 153043 | COMMUNITY REHABILITATION HOSPITAL NO | RH                  |
| 153044 | COMMUNITY REHABILITATION HOSPITAL SO | RH                  |
| 153045 | COMMUNITY STROKE AND REHABILITATION  | RH                  |
| 153046 | PAM REHAB HOSP OF GREATER INDIANA    | RH                  |
| 153047 | REHABILITATION HOSPITAL OF NORTHERN  | RH                  |
| 153048 | INDIANAPOLIS REHABILITATION HOSPITAL | RH                  |
| 153049 | BLOOMINGTON REGIONAL REHABILITATION  | RH                  |
| 153050 | COMMUNITY REHABILITATION HOSPITAL WE | RH                  |
| 154021 | RADIANT HEALTH SERVICES              | PH                  |
| 154035 | 4C HEALTH                            | PH                  |
| 154057 | OPTIONS BEHAVIORAL HEALTH SYSTEM     | PH                  |
| 161300 | MERCYONE PRIMGHAR MEDICAL CENTER     | CAH                 |
| 162001 | SSH - QUAD CITIES  INC.              | LTCH                |
| 162003 | SSH - DES MOINES                     | LTCH                |
| 163025 | MERCYONE REHABILITATION HOSPITAL DES | RH                  |
| 163026 | EASTERN IOWA REHABILITATION HOSPITAL | RH                  |
| 163027 | UNIVERSITY OF IOWA HEALTH NETWORK RE | RH                  |
| 170075 | MERCY HOSPITAL  INC.                 | STH                 |
| 170204 | ROCK REGIONAL HOSPITAL               | STH                 |
| 171342 | RUSH COUNTY MEMORIAL HOSPITAL        | CAH                 |
| 172004 | HIGHCREST HOSPITAL AT OVERLAND PARK  | LTCH                |
| 172005 | SSH - KANSAS CITY                    | LTCH                |
| 172007 | SSH - WICHITA  INC.                  | LTCH                |
| 173025 | KANSAS REHABILITATION HOSPITAL  A JO | RH                  |
| 173026 | MIDAMERICA REHABILITATION HOSPITAL   | RH                  |
| 173028 | VIA CHRISTI REHAB CENTER  INC        | RH                  |
| 173032 | REHABILITATION HOSP OF OVERLAND PARK | RH                  |
| 173033 | MEADOWBROOK REHABILITATION HOSPITAL  | RH                  |
| 173034 | JOHNSON COUNTY REHABILITATION HOSPIT | RH                  |
| 173035 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  |
| 174016 | PRAIRIE VIEW  INC.                   | PH                  |
| 180095 | CRITTENDEN COMMUNITY HOSPITAL LLC    | STH                 |
| 180139 | KENTUCKY RIVER MEDICAL CENTER        | STH                 |
| 181332 | FLEMING COUNTY HOSPITAL              | CAH                 |
| 182001 | KINDRED HOSPITAL LOUISVILLE          | LTCH                |
| 182002 | CONTINUING CARE HOSPITAL             | LTCH                |
| 182003 | SSH - LEXINGTON  INC                 | LTCH                |
| 182004 | SSH - NORTHERN KENTUCKY  LLC         | LTCH                |
| 182005 | COMMONWEALTH REGIONAL SPECIALTY HOSP | LTCH                |
| 182006 | CCH AT BAPTIST HEALTH CORBIN         | LTCH                |
| 182008 | CONTINUECARE HOSPITAL AT BAPTIST HEA | LTCH                |
| 182009 | CONTINUECARE HOSPITAL MADISONVILLE   | LTCH                |
| 182010 | ARH ADVANCED CARE - BIG SANDY        | LTCH                |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                |
| 183026 | CARDINAL HILL REHABILITATION HOSPITA | RH                  |
| 183027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 183028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 183029 | SOUTHERN KENTUCKY REHAB HOSPITAL     | RH                  |
| 183030 | GATEWAY REHAB AT FLORENCE            | RH                  |
| 183032 | U OF L REHAB HOSPITAL                | RH                  |
| 183033 | BAPTIST HEALTH REHABILITATION HOSPIT | RH                  |
| 184018 | BELLEFONTE HOSPITAL AND RECOVERY CEN | PH                  |
| 192004 | KPC PROMISE HOSPITAL OF BATON ROUGE  | LTCH                |
| 192006 | CORNERSTONE SPECIALTY BOSSIER CITY   | LTCH                |
| 192007 | BRIDGEPOINT CONTINUING CARE HOSPITAL | LTCH                |
| 192011 | PAM SPECIALTY HOSPITAL OF SHREVEPORT | LTCH                |
| 192012 | RIVERSIDE HOSPITAL-EAST              | LTCH                |
| 192013 | CORNERSTONE SPECIALTY SOUTHWEST LOUI | LTCH                |
| 192015 | OCHSNER EXTENDED CARE HOSPITAL       | LTCH                |
| 192016 | SPECIALTY HOSPITAL                   | LTCH                |
| 192022 | LIFECARE SPECIALTY HOSPITAL OF N. LA | LTCH                |
| 192028 | RIVERBRIDGE SPECIALTY HOSPITAL       | LTCH                |
| 192029 | LAFAYETTE-AMG  SPECIALTY HOSPITAL    | LTCH                |
| 192031 | CORNERSTONE SPECIALTY WEST MONROE    | LTCH                |
| 192032 | LA EXTENDED CARE OF LAFAYETTE        | LTCH                |
| 192035 | LLC-1  LLC                           | LTCH                |
| 192036 | POST ACUTE MEDICAL OF HAMMOND        | LTCH                |
| 192037 | HOUMA - AMG SPECIALTY HOSPITAL       | LTCH                |
| 192041 | ZACHARY-AMG SPECIALTY HOSPITAL       | LTCH                |
| 192043 | RIVERSIDE HOSPITAL OF LOUISIANA      | LTCH                |
| 192048 | PAM II OF COVINGTON                  | LTCH                |
| 192057 | SAGE SPECIALTY & REHAB OF LAFAYETTE  | LTCH                |
| 193028 | BATON ROUGE REHAB HOSPITAL           | RH                  |
| 193031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 193044 | N. OAKS REHABILITATION HOSPITAL      | RH                  |
| 193050 | TITAN REHAB HOSPITAL OF ROSEPINE     | RH                  |
| 193058 | BASTROP REHABILITATION HOSPITAL      | RH                  |
| 193067 | REHAB HOSPITAL OF JENNINGS           | RH                  |
| 193069 | STERLINGTON CRITICAL ACCESS HOSPITAL | RH                  |
| 193070 | MMO REHAB AND WELLNESS CENTER        | RH                  |
| 193074 | UNITED MEDICAL HEALTHWEST -  NEW ORL | RH                  |
| 193078 | SAGE REHAB HOSPITAL                  | RH                  |
| 193079 | OASIS POINT REHABILITATION HOSPITAL  | RH                  |
| 193080 | SPECIALTY REHABILITATION HOSPITAL    | RH                  |
| 193086 | LEESVILLE REHABILITATION HOSPITAL    | RH                  |
| 193090 | THE NEUROMEDICAL CENTER REHAB        | RH                  |
| 193092 | BETHESDA REHABILITATION HOSPITALINC  | RH                  |
| 193093 | LAFAYETTE PHYSICAL REHAB             | RH                  |
| 193094 | PATHWAY REHABILITATION HOSPITAL  LLC | RH                  |
| 193096 | ACADIANA REHABILITATION              | RH                  |
| 193097 | COVINGTON AMG REHABILITATION HOSPITA | RH                  |
| 193099 | OCHSNER REHABILITATION HOSPITAL      | RH                  |
| 200019 | SOUTHERN MAINE HEALTH CARE           | STH                 |
| 200037 | FRANKLIN MEMORIAL HOSPITAL           | STH                 |
| 200041 | INLAND HOSPITAL                      | STH                 |
| 200052 | NORTHERN MAINE MEDICAL CENTER        | STH                 |
| 203025 | NEW ENGLAND REHABILITATION HOSPITAL  | RH                  |
| 212002 | WESTERN MARYLAND HOSPITAL CENTER     | LTCH                |
| 212003 | DEERS HEAD CENTER                    | LTCH                |
| 213028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 213029 | ADVENTIST REHAB. HOSPT. OF MD        | RH                  |
| 221990 | CHESTNUT HILL BENEVOLENT ASSOCIATION | RNMHC               |
| 222000 | SPAULDING HOSPITAL CAMBRIDGE         | LTCH                |
| 222002 | PAM SPECIALTY HOSPITAL OF STOUGHTON  | LTCH                |
| 222003 | TEWKSBURY HOSPITAL                   | LTCH                |
| 222006 | LEMUEL SHATTUCK HOSPITAL             | LTCH                |
| 222007 | HEBREW REHABILITATION CENTER         | LTCH                |
| 222023 | WESTERN MASSACHUSETTS HOSPITAL       | LTCH                |
| 222027 | NEW ENGLAND SINAI                    | LTCH                |
| 222043 | VIBRA HOSP OF SOUTHEASTERN MASS      | LTCH                |
| 222046 | VIBRA HOSPITAL OF WESTERN MASSACHUSE | LTCH                |
| 222047 | WHITTIER HOSPITAL-BRADFORD           | LTCH                |
| 222048 | WHITTIER HOSPITAL-WESTBOROUGH        | LTCH                |
| 223026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 223027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 223029 | FAIRLAWN REHABILITATION HOSPITAL  AN | RH                  |
| 223030 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 223032 | REHAB HOSPITAL OF CAPE & ISLANDS     | RH                  |
| 223034 | SPAULDING REHABILITATION HOSPITAL    | RH                  |
| 230013 | PONTIAC GENERAL HOSPITAL             | STH                 |
| 230055 | DICKINSON COUNTY HEALTHCARE SYSTEM   | STH                 |
| 232012 | SSH - FLINT  INC                     | LTCH                |
| 232019 | VIBRA HOSPITAL SOUTHEASTERN MICHIGAN | LTCH                |
| 232020 | MCLAREN BAY SPECIAL CARE             | LTCH                |
| 232023 | SSH - MACOMB COUNTY  INC.            | LTCH                |
| 232024 | SSH - ANN ARBOR                      | LTCH                |
| 232029 | SSH - SPECTRUM HEALTH                | LTCH                |
| 232031 | SSH - WYANDOTTE                      | LTCH                |
| 232033 | SSH -SAGINAW  INC.                   | LTCH                |
| 232034 | BORGESS-PIPP HEALTH CENTER           | LTCH                |
| 232035 | SSH - KALAMAZOO                      | LTCH                |
| 232037 | UM HEALTH-SPARROW SPECIALITY         | LTCH                |
| 232039 | PIONEER SPECIALTY HOSPITAL           | LTCH                |
| 233026 | MARY FREE BED REHAB HOSPITAL         | RH                  |
| 233027 | REHABILITATION INSTITUTE OF MICHIGAN | RH                  |
| 240052 | LAKE REGION HEALTHCARE               | STH                 |
| 241300 | MAHNOMEN HEALTH CENTER               | CAH                 |
| 241991 | BEACON HAVEN                         | RNMHC               |
| 242004 | FAIRVIEW BETHESDA HOSPITAL           | LTCH                |
| 242005 | REGENCY HOSPITAL OF MINNEAPOLIS LLC  | LTCH                |
| 244016 | PRAIRIECARE                          | PH                  |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 |
| 251306 | PERRY COUNTY GENERAL HOSPITAL        | CAH                 |
| 251329 | GREENE COUNTY HOSPITAL               | CAH                 |
| 251338 | SHARKEY-ISSAQUENA COMM HOSPITAL      | CAH                 |
| 252003 | SSH - BELHAVEN                       | LTCH                |
| 252004 | OCHSNER SPECIALTY HOSPITAL           | LTCH                |
| 252005 | SSH - GULF COAST                     | LTCH                |
| 252006 | REGENCY HOSPITAL OF MERIDIAN         | LTCH                |
| 252007 | SSH - JACKSON INC                    | LTCH                |
| 252014 | NORTH MISSISSIPPI SPECIALTY HOSPITAL | LTCH                |
| 253027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 260050 | MOSAIC MEDICAL CENTER - MARYVILLE    | STH                 |
| 260070 | PEMISCOT COUNTY MEMORIAL HOSPITAL    | STH                 |
| 260176 | ST. LUKES DES PERES HOSPITAL         | STH                 |
| 262010 | KINDRED HOSPITAL ST. ANTHONY         | LTCH                |
| 262013 | SSH - ST LOUIS INC.                  | LTCH                |
| 262015 | LANDMARK HOSPITAL OF CAPE GIRARDEAU  | LTCH                |
| 262016 | LANDMARK HOSPITAL OF JOPLIN  LLC     | LTCH                |
| 262017 | SSH - SPRINGFIELD INC.               | LTCH                |
| 262018 | KINDRED HOSPITAL NORTHLAND           | LTCH                |
| 262019 | HEARTLAND LONG TERM ACUTE CARE HOSPI | LTCH                |
| 262020 | LANDMARK HOSPITAL OF COLUMBIA  LLC   | LTCH                |
| 263027 | RUSK REHABILITATION HOSPITAL  AN AFF | RH                  |
| 263028 | THE REHABILITATION INSTITUTE OF ST.  | RH                  |
| 263029 | MERCY REHABILITATION HOSPITAL ST. LO | RH                  |
| 263030 | ST. LUKES REHAB HOSPITAL             | RH                  |
| 263031 | SSM SELECT REHAB ST LOUIS  LLC       | RH                  |
| 263032 | MERCY REHABILITATION HOSPITAL SPRING | RH                  |
| 263034 | MERCY REHABILITATION HOSPITAL ST. LO | RH                  |
| 264028 | HAWTHORN CHILDRENS PSYCH. CTR.       | PH                  |
| 264030 | SIGNATURE PSYCH HOSPITAL             | PH                  |
| 271310 | GARFIELD CO. HEALTH CENTER           | CAH                 |
| 272001 | ADVANCED CARE HOSPITAL OF MONTANA    | LTCH                |
| 273025 | REHABILITATION HOSPITAL OF MONTANA   | RH                  |
| 281310 | GARDEN COUNTY HEALTH SERVICES        | CAH                 |
| 281310 | REGIONAL WEST GARDEN COUNTY HOSPITAL | CAH                 |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 |
| 282000 | MADONNA REHABILITATION LTC HOSPITAL  | LTCH                |
| 282001 | SSH - OMAHA  INC.                    | LTCH                |
| 282003 | MADONNA REHAB OMAHA LTC HOSPITAL     | LTCH                |
| 283025 | MADONNA REHABILITATION HOSPITAL      | RH                  |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 |
| 292002 | KINDRED HOSPITAL LAS VEGAS           | LTCH                |
| 292003 | HORIZON SPEC HOSPITAL-LAS VEGAS      | LTCH                |
| 292004 | PAM SPECIALTY HOSPITAL OF RENO       | LTCH                |
| 292006 | PAM SPECIALTY HOSPITAL OF LAS VEGAS  | LTCH                |
| 292007 | LAS VEGAS AMG SPECIALTY HOSPITAL     | LTCH                |
| 293026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 293032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 293033 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 293034 | PAM REHAB HOSP OF CENTENNIAL HILLS   | RH                  |
| 293035 | DIGNITY HEALTH REHABILITATION HOSPIT | RH                  |
| 303026 | NORTHEAST REHABILITATION HOSPITAL    | RH                  |
| 303027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 304001 | HAMPSTEAD HOSPITAL                   | PH                  |
| 312014 | MATHENY SCHOOL & HOSPITAL            | LTCH                |
| 312017 | ACHS CENTRAL JERSEY                  | LTCH                |
| 312018 | THE REHAB HOSPITAL AT RARITAN BAY    | LTCH                |
| 312019 | SSH - NORTHEAST NEW JERSEY  INC.     | LTCH                |
| 312020 | KINDRED HOSPITAL NEW JERSEY          | LTCH                |
| 312022 | SSH WILLINGBORO                      | LTCH                |
| 312023 | SSH - ATLANTIC CITY                  | LTCH                |
| 312025 | HACKENSACK MERIDIAN LTACH            | LTCH                |
| 313025 | KESSLER INSTITUTE FOR REHABILIATATIO | RH                  |
| 313027 | LAWRENCE REHAB HOSPITAL              | RH                  |
| 313029 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 313032 | MARLTON REHAB HOSPITAL               | RH                  |
| 313035 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 313036 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 313038 | ATLANTIC REHABILITATION INSTITUTE    | RH                  |
| 322002 | KINDRED HOSPITAL ALBUQUERQUE         | LTCH                |
| 322003 | ALBUQUERQUE - AMG SPECIALTY HOSPITAL | LTCH                |
| 322004 | ADVANCED CARE HOSPITAL OF SOUTHERN N | LTCH                |
| 323026 | NEW MEXICO REHABILITATION CENTER     | RH                  |
| 323027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 323028 | LOVELACE REHABILITATION HOSPITAL     | RH                  |
| 323032 | REHABILITATION HOSPITAL OF SOUTHERN  | RH                  |
| 323033 | CLEARSKY REHAB HOSPITAL OF RIO RANCH | RH                  |
| 330008 | WYOMING COUNTY COMMUNITY HOSPITAL    | STH                 |
| 330144 | IRA DAVENPORT MEMORIAL HOSPITAL  INC | STH                 |
| 330166 | WESTFIELD MEMORIAL HOSPITAL          | STH                 |
| 330211 | CLAXTON HEPBURN MEDICAL CENTER       | STH                 |
| 330410 | TERENCE CARDINAL COOKE HEALTH CARE   | STH                 |
| 331307 | CLIFTON-FINE HOSPITAL                | CAH                 |
| 331990 | HIGH RIDGE HOUSE                     | RNMHC               |
| 332006 | CALVARY HOSPITAL  INC.               | LTCH                |
| 332008 | HENRY J. CARTER                      | LTCH                |
| 333030 | BURKE REHABILITATION HOSPITAL        | RH                  |
| 340187 | DAVIE MEDICAL CENTER                 | STH                 |
| 342012 | KINDRED HOSPITAL GREENSBORO          | LTCH                |
| 342013 | PAM SPECIALTY HOSP. OF ROCKY MOUNT   | LTCH                |
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                |
| 342015 | CAROLINAS CONTINUECARE PINEVILLE     | LTCH                |
| 342017 | ASHEVILLE SPECIALTY HOSPITAL  LLC    | LTCH                |
| 342018 | SSH - DURHAM                         | LTCH                |
| 342020 | SSH -GREENSBORO                      | LTCH                |
| 343025 | CAREPARTNERS REHAB HOSPITAL          | RH                  |
| 343026 | CAROLINAS REHABILITATION             | RH                  |
| 343027 | NOVANT HEALTH REHABILITATION HOSPITA | RH                  |
| 351308 | NELSON COUNTY HEALTH SYSTEM-HOSPITAL | CAH                 |
| 352004 | VIBRA HOSPITAL OF FARGO  LLC         | LTCH                |
| 352005 | VIBRA HOSPITAL OF CENTRAL DAKOTAS  L | LTCH                |
| 353026 | PAM REHABILITATION HOSPITAL OF FARGO | RH                  |
| 353027 | ALTRU REHABILITATION HOSPITAL        | RH                  |
| 360044 | WAYNE HOSPITAL COMPANY               | STH                 |
| 362004 | DANIEL DRAKE CENTER FOR POST-ACUTE C | LTCH                |
| 362015 | GRACE HOSPITAL                       | LTCH                |
| 362016 | SSH -NE OHIO                         | LTCH                |
| 362019 | SSH - CINCINNATI  INC.               | LTCH                |
| 362020 | KINDRED HOSPITAL LIMA                | LTCH                |
| 362022 | SSH - COLUMBUS INC.                  | LTCH                |
| 362023 | SSH - BOARDMAN INC                   | LTCH                |
| 362024 | SSH - YOUNGSTOWN                     | LTCH                |
| 362025 | SPECIALTY HOSPITAL OF LORAIN         | LTCH                |
| 362026 | SSH - CLEVELAND                      | LTCH                |
| 362027 | SSH - AKRON  LLC                     | LTCH                |
| 362028 | PAM SPECIALTY HOSPITAL OF MIAMISBURG | LTCH                |
| 362029 | REGENCY HOSPITAL OF NORTH CENTRAL    | LTCH                |
| 362031 | SSH - SOUTHEAST OHIO                 | LTCH                |
| 362033 | KINDRED HOSPITAL DAYTON              | LTCH                |
| 362036 | REGENCY HOSPITAL OF TOLEDO           | LTCH                |
| 362037 | REGENCY HOSPITAL OF COLUMBUS         | LTCH                |
| 362038 | ADVANCED SPECIALTY HOSP. OF TOLEDO   | LTCH                |
| 363026 | HILLSIDE HOSPITAL                    | RH                  |
| 363033 | THE REHABILITATION INSTITUTE OF OHIO | RH                  |
| 363034 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 363035 | SUMMA REHAB HOSPITAL                 | RH                  |
| 363036 | UNIVERSITY HOSPITALS REHABILITATION  | RH                  |
| 363037 | OHIOHEALTH REHABILITATION HOSPITAL   | RH                  |
| 363038 | CLEVELAND CLINIC REHABILITATION HOSP | RH                  |
| 363039 | UNIVERSITY HOSPITALS AVON REHABILITA | RH                  |
| 363040 | REHABILITATION HOSPITAL OF NORTHWEST | RH                  |
| 363041 | TRIHEALTH REHABILITATION HOSPITAL    | RH                  |
| 363042 | MOUNT CARMEL REHABILITATION HOSPITAL | RH                  |
| 363043 | ENCOMPASS HEALTH REHABIITATION HOSPI | RH                  |
| 363045 | LIBERTY REHABILITATION HOSPITAL      | RH                  |
| 363046 | PAM HEALTH REHAB HOSP OF MIAMISBURG  | RH                  |
| 363047 | CINCINNATI REHABILITATION            | RH                  |
| 364038 | BELMONT PINES                        | PH                  |
| 364067 | BLUESTONE CHILD AND ADOLESCENT PSYCH | PH                  |
| 364068 | HUBER HEIGHTS HOLDINGS LLC           | PH                  |
| 364069 | HICKORY BEHAVIORAL CENTER AT CAMBRID | PH                  |
| 370245 | CLINTON REGIONAL HOSPITAL            | STH                 |
| 370245 | CLINTON REGIONAL HOSPITAL            | STH                 |
| 370246 | CARRUS LAKESIDE HOSPITAL             | STH                 |
| 372004 | PAM SPECIALTY HOSP OF OKLAHOMA CITY  | LTCH                |
| 372005 | OKC-AMG SPECIALTY HOSPITAL           | LTCH                |
| 372007 | SSH - TULSA / MIDTOWN LLC            | LTCH                |
| 372009 | SSH - OKLAHOMA CITY  INC.            | LTCH                |
| 372012 | INSPIRE SPECIALTY HOSPITAL - MW CITY | LTCH                |
| 372018 | POST ACUTE MEDICAL TULSA             | LTCH                |
| 372019 | CORNERSTONE SPECIALTY SHAWNEE        | LTCH                |
| 372022 | CORNERSTONE SPECIALTY MUSKOGEE       | LTCH                |
| 372023 | MUSCOGEE CREEK NATION LONG TERM CARE | LTCH                |
| 373025 | VALIR REHAB HOSPITAL                 | RH                  |
| 373033 | MERCY REHABILITATION HOSPITAL OKLAHO | RH                  |
| 373034 | ST. JOHN REHABILITATION HOSPITAL  AN | RH                  |
| 373035 | PAM REHAB HOSPITAL OF TULSA          | RH                  |
| 373036 | MERCY REHABILITATION HOSPITAL OKLAHO | RH                  |
| 373037 | TULSA REHABILITATION HOSPITAL        | RH                  |
| 373038 | OKLAHOMA CITY REHABILITATION HOSPITA | RH                  |
| 373039 | ASCENSION ST.JOHN REHABILITATION HOS | RH                  |
| 374017 | WILLOW CREST HOSPITAL                | PH                  |
| 382004 | VIBRA SPECIALTY HOSP PORTLAND        | LTCH                |
| 390104 | UPMC KANE                            | STH                 |
| 390146 | WARREN GENERAL HOSPITAL              | STH                 |
| 390326 | ST LUKE HOSPITAL ANDERSON CAMPUS     | STH                 |
| 390337 | GEISINGER MEDICAL CENTER MUNCY       | STH                 |
| 392025 | POST ACUTE MEDICAL AT NANTICOKE      | LTCH                |
| 392027 | KINDRED HOSPITAL PHILADELPHIA        | LTCH                |
| 392028 | PAM SPEC HOSPITAL OF PITTSBURGH      | LTCH                |
| 392031 | SSH - JOHNSTOWN  INC.                | LTCH                |
| 392033 | GOOD SHEPHERD SPECIALTY HOSPITAL     | LTCH                |
| 392036 | SSH - LAUREL HIGHLANDS  INC          | LTCH                |
| 392037 | SSH - ERIE                           | LTCH                |
| 392039 | SSH - CENTRAL PA                     | LTCH                |
| 392043 | PAM SPEC HOSP OF HERITAGE VALLEY     | LTCH                |
| 392044 | SSH - PITTSBURGH / UPMC              | LTCH                |
| 392045 | SSH - MCKEESPORT                     | LTCH                |
| 392050 | GOOD SHEPHERD PENN PARTNERS          | LTCH                |
| 393025 | BRYN MAWR REHABILITATION HOSPITAL    | RH                  |
| 393026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 393027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 393030 | ALLIED SERVICES REHAB HOSPITAL       | RH                  |
| 393031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 393035 | GOOD SHEPHERD REHABILITATION HOSPITA | RH                  |
| 393036 | JOHN HEINZ INSTIT. OF REHAB MEDICINE | RH                  |
| 393037 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 393038 | MAGEE REHABILITATION HOSPITAL        | RH                  |
| 393039 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 393040 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 393045 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 393046 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 393047 | GEISINGER ENCOMPASS HEALTH REHABILIT | RH                  |
| 393053 | PENN STATE HERSHEY REHABILITATION LL | RH                  |
| 393054 | LANCASTER REHABILITATION HOSPITAL    | RH                  |
| 393055 | ST. MARY REHABILITATION HOSPITAL     | RH                  |
| 393056 | HELEN M. SIMPSON REHABILITATION HOSP | RH                  |
| 394038 | FOUNDATIONS BEHAVIORAL HEALTH        | PH                  |
| 394061 | WYOMING VALLEY BEHAVIORAL HEALTH     | PH                  |
| 400126 | HOSP. METROPOLITANO DE SAN GERMAN    | STH                 |
| 403025 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 403026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 403027 | MULTY MEDICAL FACILITIES             | RH                  |
| 412001 | ELEANOR SLATER HOSPITAL              | LTCH                |
| 413025 | REHABILITATION HOSPITAL OF RHODE ISL | RH                  |
| 413026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 420117 | MEDICAL UNIVERSITY HOSPITAL AUTHORIT | STH                 |
| 422004 | SPARTANBURG HOSPITAL FOR RESTORATIVE | LTCH                |
| 422005 | VIBRA HOSPITAL OF CHARLESTON  LLC    | LTCH                |
| 422006 | CONTINUECARE HOSP AT PALMETTO HEALTH | LTCH                |
| 422007 | REGENCY HOSPITAL OF FLORENCE         | LTCH                |
| 422008 | PH N GREENVILLE LT ACUTE CARE HOSP   | LTCH                |
| 422009 | REGENCY HOSPITAL OF GREENVILLE       | LTCH                |
| 423025 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 423026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 423027 | MUSC HEALTH REHABILITATION HOSPITAL  | RH                  |
| 423028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 423029 | ANMED HEALTH REHABILITATION HOSPITAL | RH                  |
| 423030 | GREENWOOD REGIONAL REHABILITATION HO | RH                  |
| 423031 | SPARTANBURG REHABILITATION INSTITUTE | RH                  |
| 423032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 423033 | TIDELANDS HEALTH REHABILITATION HOSP | RH                  |
| 423034 | MIDLANDS REGIONAL REHABILITATION HOS | RH                  |
| 423035 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 423036 | LEXINGTON REGIONAL REHABILITATION HO | RH                  |
| 424013 | WILLIAM J MCCORD TREATMENT FACILITY  | PH                  |
| 424015 | MIDLANDS BEHAVIORAL HEALTH HOSPITAL  | PH                  |
| 429801 | PH TRANSPLANT CENTER                 | TC                  |
| 430099 | REHAB & CRITICAL CARE HOSPITAL OF BL | STH                 |
| 431317 | LANDMANN-JUNGMAN MEMORIAL HOSPITAL   | CAH                 |
| 432002 | SSH - SIOUX FALLS  INC               | LTCH                |
| 433027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 440001 | UNICOI COUNTY HOSPITAL               | STH                 |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 |
| 442007 | KINDRED HOSPITAL CHATTANOOGA         | LTCH                |
| 442010 | BAPTIST MEM RESTORATIVE CARE HOSP.   | LTCH                |
| 442011 | SSH -NASHVILLE                       | LTCH                |
| 442014 | SSH -MEMPHIS  INC                    | LTCH                |
| 442015 | SSH -NORTH KNOXVILLE                 | LTCH                |
| 442016 | SSH - TRI-CITIES  INC.               | LTCH                |
| 442017 | REGIONAL ONE HEALTH EXTENDED CARE HO | LTCH                |
| 442018 | SSH WEST TENNESSEE                   | LTCH                |
| 443025 | SISKIN HOSPITAL FOR PHYSICAL REHABIL | RH                  |
| 443027 | REHABILITATION HOSPITAL OF KINGSPORT | RH                  |
| 443028 | VANDERBILT STALLWORTH REHABILITATION | RH                  |
| 443029 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 443030 | WEST TENNESSEE HEALTHCARE REHABILITA | RH                  |
| 443031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 443032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 443033 | QUILLEN REHABILITATION HOSPITAL  A   | RH                  |
| 443034 | BAPTIST MEMORIAL REHABILITATION HOSP | RH                  |
| 443035 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 443036 | WEST TENNESSEE HEALTHCARE REHABILITA | RH                  |
| 443037 | KNOXVILLE REHABILITATION HOSPITAL    | RH                  |
| 443038 | SAINT THOMAS REHABILITATION HOSPITAL | RH                  |
| 443039 | PATRICIA NEAL REHABILITATION HOSPITA | RH                  |
| 444033 | COMPASS INTERVENTION CENTER          | PH                  |
| 450143 | ASCENSION SETON SMITHVILLE           | STH                 |
| 450271 | MEDICAL CITY DECATUR                 | STH                 |
| 450411 | EASTLAND MEMORIAL HOSPITAL           | STH                 |
| 450498 | STEPHENS MEMORIAL HOSPITAL           | STH                 |
| 450827 | KELL WEST REGIONAL HOSPITAL          | STH                 |
| 451990 | THE LEAVES  INC.                     | RNMHC               |
| 452016 | KINDRED HOSPITAL SAN ANTONIO         | LTCH                |
| 452018 | TX HLTH SPECIALTY HOSP FORT WORTH    | LTCH                |
| 452022 | SSH - DALLAS  INC.                   | LTCH                |
| 452023 | KINDRED HOSPITAL HOUSTON             | LTCH                |
| 452028 | KINDRED HOSPITAL TARRANT COUNTY      | LTCH                |
| 452029 | CONTINUECARE HOSPITAL AT HENDRICK MC | LTCH                |
| 452032 | VIBRA HOSPITAL OF CLEAR LAKE         | LTCH                |
| 452034 | CORNERSTONE SPECIALTY ROUND ROCK     | LTCH                |
| 452038 | TEXAS NEURO REHAB CENTER             | LTCH                |
| 452039 | KINDRED HOSPITAL HOUSTON NORTHWEST   | LTCH                |
| 452041 | CARRUS SPECIALTY HOSPITAL            | LTCH                |
| 452044 | LIFECARE SPEC HOSP OF NORTH TEXAS    | LTCH                |
| 452046 | HOUSTON HEALTHCARE SPECIALTY HOSP.   | LTCH                |
| 452059 | PAM SPC HOSP OF SAN ANTONIO MED CTR  | LTCH                |
| 452060 | KPC PROMISE HOSPITAL OF AMARILLO LLC | LTCH                |
| 452061 | PAM SQUARED AT TEXARKANA             | LTCH                |
| 452062 | WARM SPRINGS SPECIALITY HOSPITAL     | LTCH                |
| 452068 | HIGHCREST HOSPITAL OF WICHITA FALLS  | LTCH                |
| 452073 | KINDRED HOSPITAL SAN ANTONIO CENTRAL | LTCH                |
| 452075 | KINDRED HOSPITAL CLEAR LAKE          | LTCH                |
| 452079 | KINDRED HOSPITAL EL PASO             | LTCH                |
| 452080 | KINDRED HOSPITAL SUGAR LAND          | LTCH                |
| 452083 | MID JEFFERSON EXTENDED CARE HOSPT.   | LTCH                |
| 452086 | PAM SQUARED AT CORPUS CHRISTI        | LTCH                |
| 452087 | SSH - LONGVIEW  INC.                 | LTCH                |
| 452090 | WARM SPRINGS SPECIALTY HOSP OF SA    | LTCH                |
| 452091 | TYLER CONTINUECARE HOSPITAL          | LTCH                |
| 452094 | VICTORIA WARM SPRINGS SPECIALTY HOSP | LTCH                |
| 452095 | SOLARA SPECIALTY MCALLEN             | LTCH                |
| 452096 | LAREDO SPECIALTY HOSPITAL            | LTCH                |
| 452097 | VIBRA SPECIALTY HOSP DALLAS          | LTCH                |
| 452100 | MESQUITE SPECIALTY HOSPITAL          | LTCH                |
| 452101 | SOLARA SPECIALTY HARLINGEN           | LTCH                |
| 452102 | COVENANT SPECIALTY HOSPITAL          | LTCH                |
| 452105 | BAYLOR SCOTT & WHITE CONTINUING CARE | LTCH                |
| 452106 | POST ACUTE MEDICAL OF NEW BRAUNFELS  | LTCH                |
| 452107 | CORNERSTONE SPECIALTY CONROE         | LTCH                |
| 452108 | KINDRED HOSPITAL DALLAS CENTRAL      | LTCH                |
| 452111 | ATRIUM MEDICAL CENTER                | LTCH                |
| 452118 | HOUSTON METHODIST ST. CATHERINE LTAC | LTCH                |
| 452121 | CONTINUECARE HOSPITAL AT MEDICAL CEN | LTCH                |
| 452122 | EL PASO LTAC HOSPITAL                | LTCH                |
| 453025 | MEMORIAL HERMANN TIRR                | RH                  |
| 453029 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453035 | SA WARM SPRINGS REHAB HOSP           | RH                  |
| 453036 | BAYLOR INSTITUTE FOR REHABILITATION  | RH                  |
| 453040 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453042 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453047 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453048 | PAM SQUARED AT BEAUMONT              | RH                  |
| 453053 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453054 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453056 | CHRISTUS TRINITY MOTHER FRANCES REHA | RH                  |
| 453057 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453059 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 453072 | UT HEALTH EAST TEXAS REHAB HOSPITAL  | RH                  |
| 453091 | WESLACO REGIONAL REHABILITATION HOSP | RH                  |
| 453092 | SOUTH TEXAS REHABILITATION HOSPITAL  | RH                  |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  |
| 454029 | ASCENSION SETON SHOAL CREEK          | PH                  |
| 454064 | RIVER CREST HOSPITAL                 | PH                  |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  |
| 454134 | HAVEN BEHAVIORAL HOSPITAL OF FRISCO  | PH                  |
| 460049 | THE ORTHOPEDIC SPECIALTY HOSPITAL    | STH                 |
| 462003 | WESTERN PEAKS SPECIALTY HOSPITAL     | LTCH                |
| 462004 | KPC PROMISE HOSPITAL OF SALT LAKE    | LTCH                |
| 462005 | UTAH VALLEY SPECIALTY HOSPITAL       | LTCH                |
| 463025 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 463027 | NORTHERN UTAH REHABILITATION HOSPITA | RH                  |
| 464007 | BENCHMARK BHVRL HELTH SYST           | PH                  |
| 464015 | HIGHLAND RIDGE HOSPITAL              | PH                  |
| 491991 | LYNN HOUSE OF POTOMAC VALLEY  INC.   | RNMHC               |
| 492001 | LAKE TAYLOR TRANSITIONAL CARE HOSPIT | LTCH                |
| 492007 | HOSPITAL FOR EXTENDED RECOVERY       | LTCH                |
| 492008 | SSH - HAMPTON ROADS                  | LTCH                |
| 492009 | SSH - RICHMOND                       | LTCH                |
| 492010 | CENTRA SPECIALTY HOSPITAL            | LTCH                |
| 492012 | INOVA SPECIALTY HOSPITAL             | LTCH                |
| 493027 | RIVERSIDE REHABILITATION INSTITUTE   | RH                  |
| 493028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 493029 | UVA ENCOMPASS HEALTH REHABILITATION  | RH                  |
| 493031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 493032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 493033 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 493034 | REHABILITATION HOSPITAL OF BRISTOL   | RH                  |
| 493036 | SHELTERING ARMS INSTITUTE            | RH                  |
| 501311 | EAST ADAMS RURAL HOSPITAL            | CAH                 |
| 501992 | SUNRISE HAVEN                        | RNMHC               |
| 502002 | KINDRED HOSPITAL FIRST HILL          | LTCH                |
| 503025 | ST. LUKES REHABILITATION INST.       | RH                  |
| 503026 | CHI FRANCISCAN REHABILITATION HOSPIT | RH                  |
| 503027 | NORTHWEST WASHINGTON REHABILITATION  | RH                  |
| 510031 | ST FRANCIS HOSPITAL                  | STH                 |
| 512002 | SSH - CHARLESTON                     | LTCH                |
| 512003 | CORNERSTONE SPECIALTY HUNTINGTON     | LTCH                |
| 512004 | SSH MORGANTOWN                       | LTCH                |
| 512005 | SSH WEIRTON                          | LTCH                |
| 513025 | PETERSON HEALTHCARE AND REHAB        | RH                  |
| 513025 | SENECA REHABILITATION HOSPITAL       | RH                  |
| 513026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 513027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 513028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 513030 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 520215 | MARSHFIELD MEDICAL CENTER - RIVER RE | STH                 |
| 522005 | LAKEVIEW SPECIALTY HOSPT & REHAB     | LTCH                |
| 522006 | SSH - MILWAUKEE                      | LTCH                |
| 522008 | SSH - MADISON                        | LTCH                |
| 523025 | ASCENSION SACRED HEART REHABILITATIO | RH                  |
| 523027 | PROHEALTH REHABILITATION HOSPITAL OF | RH                  |
| 523028 | UW HEALTH REHABILITATION HOSPITAL    | RH                  |
| 523029 | MILWAUKEE REHABILITATION HOSPITAL  L | RH                  |
| 523031 | GREEN BAY REHABILITATION HOSPITAL    | RH                  |
| 523032 | CLEARSKY REHABILIATION HOSPITAL OF K | RH                  |
| 523033 | ENCOMPASS HEALTH REHABILITATION OF F | RH                  |
| 523034 | PAM HEALTH REHAB HOSPITAL OF WAUSAU  | RH                  |
| 524038 | BELLIN PSYCHIATRIC CENTER  INC.      | PH                  |
| 530011 | MEM. HOSPT. OF SWEETWATER COUNTY     | STH                 |
| 530032 | EVANSTON REGIONAL                    | STH                 |
| 530037 | NORTH PLATTE VALLEY MEDICAL CENTER   | STH                 |
| 533027 | ELKHORN VALLEY REHABILITATION HOSPIT | RH                  |
| 670259 | CAPROCK HOSPITAL                     | STH                 |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 |
| 673025 | POST ACUTE MEDICAL AT ALLEN          | RH                  |
| 673027 | CENTRAL TEXAS REHABILITATION HOSPITA | RH                  |
| 673029 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673030 | KATE DISHMAN REHAB HOSPITAL          | RH                  |
| 673031 | METHODIST REHABILITATION HOSPITAL    | RH                  |
| 673032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673034 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673035 | BIR AT FORT WORTH                    | RH                  |
| 673036 | REHABILITATION INSTITUTE OF DENTON   | RH                  |
| 673038 | MEMORIAL HERMANN REHAB HOSP KATY     | RH                  |
| 673039 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673041 | CARRUS REHABILITATION HOSPITAL       | RH                  |
| 673042 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673043 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673044 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673045 | MESQUITE REHABILITATION INSTITUTE    | RH                  |
| 673046 | BAYLOR INSTITUTE FOR REHABILITATION  | RH                  |
| 673048 | TEXAS REHABILITATION HOSPITAL OF FT. | RH                  |
| 673049 | NEW BRAUNFELS REGIONAL REHABILITATIO | RH                  |
| 673050 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673052 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673053 | CORPUS CHRISTI REHABILITATION HOSPIT | RH                  |
| 673054 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673055 | ACCEL REHABILITATION HOSPITAL PLANO  | RH                  |
| 673056 | WARM SPRINGS REHAB VICTORIA          | RH                  |
| 673057 | WARM SPRINGS REHAB HOSP KYLE         | RH                  |
| 673058 | BSW LAKEWAY                          | RH                  |
| 673059 | LAREDO REHABILITATION HOSPITAL       | RH                  |
| 673060 | TEXAS REHABILITATION HOSPITAL OF ARL | RH                  |
| 673061 | BAY AREA REHAB HOSPITAL              | RH                  |
| 673062 | WEATHERFORD REHABILITATION HOSPITAL  | RH                  |
| 673063 | TRUSTPOINT REHABILITATION HOSPITAL O | RH                  |
| 673065 | CHI ST. JOSEPH HEALTH REHABILITATION | RH                  |
| 673066 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673067 | PAM REHAB HOSPITAL CORPUS CHRISTI    | RH                  |
| 673068 | PAM HEALTH REHAB HOSP OF SUGAR LAND  | RH                  |
| 673069 | PAM REHAB HOSP OF ROUND ROCK         | RH                  |
| 673070 | SOUTH PLAINS REHABILITATION HOSPITAL | RH                  |
| 673071 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 673072 | PAM REHAB HOSP OF HOUSTON HEIGHTS    | RH                  |
| 673073 | LONGVIEW REHABILITATION HOSPITAL     | RH                  |
| 673074 | TEMPLE REHABILITATION HOSPITAL       | RH                  |
| 673075 | COBALT REHAB HOSPITAL EL PASO        | RH                  |
| 673076 | REHAB HOSPITAL OF FLOWER MOUND       | RH                  |
| 673077 | TEXAS REHABILITATION HOSPITAL OF KEL | RH                  |
| 673078 | SHANNON REHABILITATION HOSPITAL  AN  | RH                  |
| 673079 | ENCOMPASS HEALTH REHABILITATION OF W | RH                  |
| 673080 | REUNION REHABILITATION HOSPITAL PLAN | RH                  |
| 673081 | REUNION REHABILITATION HOSPITAL ARLI | RH                  |
| 673083 | EVEREST REHAB HOSPITAL EL PASO       | RH                  |
| 673088 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  |
| 673089 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  |
| 673095 | SAN ANTONIO REHABILITATION HOSPITAL  | RH                  |
| 673096 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 713025 | NORTH SHORE REHABILITATION HOSPITAL  | RH                  |
| 713026 | BOGALUSA REHABILITATION HOSPITAL     | RH                  |
| 713028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 713029 | SHREVEPORT REHABILITATION HOSPITAL   | RH                  |
| 743025 | EVEREST REHABILITATION HOSPITAL SAN  | RH                  |
| 743027 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  |
| 743028 | EXALT HEALTH REHAB CONROE            | RH                  |

## Ownership records (1)

From CMS's Hospital All Owners and Hospital Enrollments files. Any size of stake counts here; Phase 2 applies the majority test, to find system hospitals their home office did not place. Hospitals report their own owners, and some report none.

|   hospitals |   whose legal entity is behind another hospital too |   with an owner that is behind another hospital too |
|------------:|----------------------------------------------------:|----------------------------------------------------:|
|        6026 |                                                3451 |                                                3546 |

## Medicare numbers that have ended (7)

From CMS's Provider of Services file, by status code: 00 active; 01 merger or closure; 02-04 left voluntarily; 05-06 removed by CMS; 07 status change, usually to a new number. Phase 2 uses these to drop double counts and connect earlier years, and Phase 4 to give closed hospitals no match.

| status_code     |   hospitals |   names_another_number |
|:----------------|------------:|-----------------------:|
| 00              |        5826 |                    924 |
| 01              |         109 |                     30 |
| 04              |           2 |                      0 |
| 05              |           4 |                      0 |
| 06              |           1 |                      0 |
| 07              |          82 |                     68 |
| not in the file |           2 |                      0 |

## Every year loaded (3)

The earlier files are read and matched to raw HCRIS the same way as the latest. They feed only HUD Section 242's three-year test, the cap on non-operating income, the share that estimates loan principal and the three-year figures in the reports.

|   file_year |   reports |   hospitals |   matched_hcris |   same_version |
|------------:|----------:|------------:|----------------:|---------------:|
|        2022 |      6069 |        6004 |            6069 |           5720 |
|        2023 |      6109 |        6046 |            6109 |           5146 |
|        2024 |      6109 |        6026 |            6107 |           4339 |

## Other income by kind, every facility type (3)

Billions of dollars, from Worksheet G-3 lines 6 to 24, sorted by the rules in config.yaml (`metrics.other_income_labels`). The last column counts reports whose lines do not add up to the total on line 25, including reports with no HCRIS record.

|   file_year |   operating |   government |   non_operating |   total |   not_itemised |
|------------:|------------:|-------------:|----------------:|--------:|---------------:|
|        2022 |        93.8 |         17.6 |            15.7 |   127.1 |              0 |
|        2023 |       103.9 |         20.1 |            40.5 |   164.5 |              0 |
|        2024 |       123.4 |         21.6 |            45.3 |   190.3 |              2 |

## Other expenses by kind, every facility type (3)

Billions of dollars, from Worksheet G-3 line 27, sorted by label (`metrics.other_expense_labels`). The last column counts reports whose lines do not add up to the total on line 28.

|   file_year |   operating |   non_operating |   total |   not_itemised |
|------------:|------------:|----------------:|--------:|---------------:|
|        2022 |         6.1 |             6.1 |    12.1 |              0 |
|        2023 |         5.6 |             0.7 |     6.3 |              0 |
|        2024 |         7.8 |             1.3 |     9.1 |              0 |
