# Phase 1 data quality report: all states, cost report files 2025, 2024

6199 cost reports for 6104 hospitals (CCNs), every facility type: each hospital's newest, from the latest of these files that has one. 3810 come from raw HCRIS, because CMS's public-use file does not have them. 5311 matched to Hospital General Information; 6198 matched to raw HCRIS, of which 5631 are the same version of the report.

## Reports by state (55)

All facility types. Phase 2 narrows to the in-scope types and the states in config.yaml.

| state   |   reports |   hospitals |   matched_care_compare |   matched_hcris |
|:--------|----------:|------------:|-----------------------:|----------------:|
| AK      |        24 |          24 |                     23 |              24 |
| AL      |       119 |         117 |                     94 |             119 |
| AR      |       111 |         110 |                     85 |             111 |
| AZ      |       130 |         127 |                    107 |             130 |
| CA      |       412 |         405 |                    369 |             411 |
| CO      |       114 |         110 |                     97 |             114 |
| CT      |        40 |          40 |                     35 |              40 |
| DC      |        14 |          13 |                     11 |              14 |
| DE      |        15 |          15 |                     11 |              15 |
| FL      |       287 |         276 |                    224 |             287 |
| GA      |       168 |         168 |                    141 |             168 |
| GU      |         2 |           2 |                      2 |               2 |
| HI      |        25 |          25 |                     22 |              25 |
| IA      |       124 |         122 |                    118 |             124 |
| ID      |        55 |          54 |                     48 |              55 |
| IL      |       206 |         206 |                    187 |             206 |
| IN      |       171 |         170 |                    144 |             171 |
| KS      |       154 |         150 |                    140 |             154 |
| KY      |       122 |         120 |                    100 |             122 |
| LA      |       203 |         203 |                    158 |             203 |
| MA      |       100 |         100 |                     82 |             100 |
| MD      |        60 |          58 |                     55 |              60 |
| ME      |        40 |          40 |                     35 |              40 |
| MI      |       161 |         160 |                    145 |             161 |
| MN      |       141 |         139 |                    135 |             141 |
| MO      |       136 |         135 |                    115 |             136 |
| MP      |         1 |           1 |                      1 |               1 |
| MS      |       119 |         116 |                    108 |             119 |
| MT      |        64 |          64 |                     61 |              64 |
| NC      |       138 |         126 |                    125 |             138 |
| ND      |        50 |          50 |                     45 |              50 |
| NE      |        97 |          97 |                     91 |              97 |
| NH      |        31 |          30 |                     28 |              31 |
| NJ      |        94 |          93 |                     79 |              94 |
| NM      |        53 |          53 |                     44 |              53 |
| NV      |        54 |          54 |                     43 |              54 |
| NY      |       195 |         193 |                    183 |             195 |
| OH      |       233 |         226 |                    192 |             233 |
| OK      |       154 |         150 |                    134 |             154 |
| OR      |        61 |          61 |                     60 |              61 |
| PA      |       215 |         214 |                    179 |             215 |
| PR      |        63 |          63 |                     58 |              63 |
| RI      |        15 |          15 |                     12 |              15 |
| SC      |        85 |          85 |                     62 |              85 |
| SD      |        63 |          63 |                     58 |              63 |
| TN      |       143 |         142 |                    117 |             143 |
| TX      |       597 |         587 |                    464 |             597 |
| UT      |        58 |          58 |                     50 |              58 |
| VA      |       106 |         106 |                     91 |             106 |
| VI      |         2 |           2 |                      2 |               2 |
| VT      |        16 |          16 |                     16 |              16 |
| WA      |       104 |         103 |                     98 |             104 |
| WI      |       160 |         153 |                    147 |             160 |
| WV      |        61 |          61 |                     51 |              61 |
| WY      |        33 |          33 |                     29 |              33 |

## Raw HCRIS: fields added (4)

Three candidate interest measures are pulled; none has been chosen yet. A blank means the hospital reported nothing in that cell.

| field                    |   missing |   pct_missing |
|:-------------------------|----------:|--------------:|
| accumulated_depreciation |       508 |           8.2 |
| interest_ws_a            |      3970 |          64   |
| interest_a7_booked       |      5548 |          89.5 |
| interest_a7_allowable    |      3167 |          51.1 |

## Raw HCRIS: agreement with CMS's public-use file, 2024 (94)

Every column this tool reads from the public-use file, rebuilt from raw HCRIS. Same-version rows prove the rebuilding, which supplies every report of a year CMS has not summarised yet. Different-version rows show how much a report changed between the two CMS snapshots; for those reports the HCRIS value of the financial fields is used.

| version                 | field                       |   compared |   agree |   differ |
|:------------------------|:----------------------------|-----------:|--------:|---------:|
| different record number | hospital_name               |       1768 |    1766 |        2 |
| different record number | street                      |       1768 |    1768 |        0 |
| different record number | city                        |       1768 |    1768 |        0 |
| different record number | state                       |       1768 |    1768 |        0 |
| different record number | zip                         |       1768 |    1768 |        0 |
| different record number | county                      |       1628 |    1628 |        0 |
| different record number | cbsa                        |       1768 |    1768 |        0 |
| different record number | rural_urban                 |       1768 |    1765 |        3 |
| different record number | ccn_facility_type           |       1768 |    1768 |        0 |
| different record number | provider_type               |       1768 |    1768 |        0 |
| different record number | control_type                |       1768 |    1765 |        3 |
| different record number | fte                         |       1760 |    1754 |        6 |
| different record number | beds                        |       1764 |    1757 |        7 |
| different record number | days_medicare               |       1753 |    1414 |      339 |
| different record number | days_medicaid               |       1596 |    1523 |       73 |
| different record number | days_total                  |       1763 |    1699 |       64 |
| different record number | salaries                    |       1768 |    1752 |       16 |
| different record number | depreciation                |       1752 |    1711 |       41 |
| different record number | total_costs                 |       1768 |    1474 |      294 |
| different record number | cash                        |       1669 |    1663 |        6 |
| different record number | temp_investments            |        306 |     304 |        2 |
| different record number | total_current_assets        |       1735 |    1724 |       11 |
| different record number | total_fixed_assets          |       1729 |    1721 |        8 |
| different record number | total_assets                |       1738 |    1726 |       12 |
| different record number | notes_loans_short_term      |        847 |     844 |        3 |
| different record number | total_current_liabilities   |       1733 |    1722 |       11 |
| different record number | mortgage_payable            |        237 |     235 |        2 |
| different record number | notes_payable               |        747 |     744 |        3 |
| different record number | unsecured_loans             |        119 |     119 |        0 |
| different record number | other_lt_liabilities        |       1324 |    1317 |        7 |
| different record number | total_lt_liabilities        |       1594 |    1586 |        8 |
| different record number | total_liabilities           |       1733 |    1723 |       10 |
| different record number | total_fund_balances         |       1736 |    1726 |       10 |
| different record number | total_liab_and_fund         |       1736 |    1725 |       11 |
| different record number | inpatient_revenue           |       1741 |    1730 |       11 |
| different record number | outpatient_revenue          |       1660 |    1648 |       12 |
| different record number | total_patient_revenue       |       1744 |    1733 |       11 |
| different record number | contractual_allowances      |       1735 |    1719 |       16 |
| different record number | net_patient_revenue         |       1744 |    1726 |       18 |
| different record number | operating_expense           |       1768 |    1743 |       25 |
| different record number | net_income_patient_services |       1768 |    1739 |       29 |
| different record number | other_income                |       1731 |    1716 |       15 |
| different record number | total_income                |       1768 |    1738 |       30 |
| different record number | other_expenses              |        558 |     552 |        6 |
| different record number | net_income                  |       1768 |    1738 |       30 |
| different record number | medicaid_net_revenue        |       1517 |    1513 |        4 |
| different record number | medicaid_charges            |       1513 |    1510 |        3 |
| same record number      | hospital_name               |       4339 |    4339 |        0 |
| same record number      | street                      |       4339 |    4338 |        1 |
| same record number      | city                        |       4339 |    4339 |        0 |
| same record number      | state                       |       4339 |    4339 |        0 |
| same record number      | zip                         |       4339 |    4339 |        0 |
| same record number      | county                      |       3918 |    3918 |        0 |
| same record number      | cbsa                        |       4260 |    4260 |        0 |
| same record number      | rural_urban                 |       4260 |    4260 |        0 |
| same record number      | ccn_facility_type           |       4339 |    4339 |        0 |
| same record number      | provider_type               |       4339 |    4339 |        0 |
| same record number      | control_type                |       4339 |    4339 |        0 |
| same record number      | fte                         |       4223 |    4223 |        0 |
| same record number      | beds                        |       4221 |    4221 |        0 |
| same record number      | days_medicare               |       4157 |    4157 |        0 |
| same record number      | days_medicaid               |       3431 |    3431 |        0 |
| same record number      | days_total                  |       4209 |    4209 |        0 |
| same record number      | salaries                    |       4256 |    4256 |        0 |
| same record number      | depreciation                |       4205 |    4205 |        0 |
| same record number      | total_costs                 |       4260 |    4260 |        0 |
| same record number      | cash                        |       3796 |    3796 |        0 |
| same record number      | temp_investments            |        680 |     680 |        0 |
| same record number      | total_current_assets        |       4057 |    4057 |        0 |
| same record number      | total_fixed_assets          |       4014 |    4014 |        0 |
| same record number      | total_assets                |       4071 |    4071 |        0 |
| same record number      | notes_loans_short_term      |       1675 |    1675 |        0 |
| same record number      | total_current_liabilities   |       4046 |    4046 |        0 |
| same record number      | mortgage_payable            |        404 |     404 |        0 |
| same record number      | notes_payable               |       1620 |    1620 |        0 |
| same record number      | unsecured_loans             |        177 |     177 |        0 |
| same record number      | other_lt_liabilities        |       2791 |    2791 |        0 |
| same record number      | total_lt_liabilities        |       3537 |    3537 |        0 |
| same record number      | total_liabilities           |       4047 |    4047 |        0 |
| same record number      | total_fund_balances         |       4062 |    4062 |        0 |
| same record number      | total_liab_and_fund         |       4069 |    4069 |        0 |
| same record number      | inpatient_revenue           |       4098 |    4098 |        0 |
| same record number      | outpatient_revenue          |       3674 |    3674 |        0 |
| same record number      | total_patient_revenue       |       4126 |    4126 |        0 |
| same record number      | contractual_allowances      |       4070 |    4070 |        0 |
| same record number      | net_patient_revenue         |       4128 |    4128 |        0 |
| same record number      | operating_expense           |       4258 |    4258 |        0 |
| same record number      | net_income_patient_services |       4260 |    4260 |        0 |
| same record number      | other_income                |       4085 |    4085 |        0 |
| same record number      | total_income                |       4249 |    4249 |        0 |
| same record number      | other_expenses              |       1073 |    1073 |        0 |
| same record number      | net_income                  |       4251 |    4251 |        0 |
| same record number      | medicaid_net_revenue        |       2856 |    2856 |        0 |
| same record number      | medicaid_charges            |       2848 |    2848 |        0 |

## Raw HCRIS: fixed-asset roll-up failures (0)

Gross fixed assets minus accumulated depreciation should equal Worksheet G line 30.

_None found._

## Raw HCRIS: no matching record (1)



|    ccn | hospital_name            | ccn_facility_type   | fy_begin            | fy_end              |
|-------:|:-------------------------|:--------------------|:--------------------|:--------------------|
| 050457 | ST. MARYS MEDICAL CENTER | STH                 | 2024-08-01 00:00:00 | 2025-06-30 00:00:00 |

## Missing values in Phase 2 fields (22)

Blank cells are left blank. A blank may mean zero or may mean not reported; the file does not say which.

| field                  |   missing |   pct_missing |
|:-----------------------|----------:|--------------:|
| net_patient_revenue    |       246 |           4   |
| operating_expense      |        84 |           1.4 |
| other_income           |       341 |           5.5 |
| other_expenses         |      4581 |          73.9 |
| net_income             |        90 |           1.5 |
| depreciation           |       162 |           2.6 |
| cash                   |       693 |          11.2 |
| temp_investments       |      5196 |          83.8 |
| salaries               |        90 |           1.5 |
| mortgage_payable       |      5583 |          90.1 |
| notes_payable          |      3863 |          62.3 |
| unsecured_loans        |      5900 |          95.2 |
| other_lt_liabilities   |      2006 |          32.4 |
| total_lt_liabilities   |      1005 |          16.2 |
| notes_loans_short_term |      3683 |          59.4 |
| total_fund_balances    |       321 |           5.2 |
| days_medicare          |       217 |           3.5 |
| days_medicaid          |      1105 |          17.8 |
| days_total             |       149 |           2.4 |
| medicaid_net_revenue   |      1806 |          29.1 |
| star_rating            |      3101 |          50   |
| hospital_type          |       888 |          14.3 |

## Negative values where none should exist (2116)



|    ccn | hospital_name                        | ccn_facility_type   | field                    |             value |
|-------:|:-------------------------------------|:--------------------|:-------------------------|------------------:|
| 014016 | THE SANCTUARY AT THE WOODLANDS       | PH                  | accumulated_depreciation |  -50702           |
| 041300 | MERCY HOSPITAL PARIS                 | CAH                 | accumulated_depreciation | -295304           |
| 042004 | ARKANSAS EXTENDED CARE HOSP-HOT SPRI | LTCH                | accumulated_depreciation | -146383           |
| 182010 | ARH ADVANCED CARE - BIG SANDY        | LTCH                | accumulated_depreciation |      -1.52386e+06 |
| 190160 | GLENWOOD REGIONAL MEDICAL CENTER     | STH                 | accumulated_depreciation | -871161           |
| 190176 | EAST JEFFERSON GENERAL HOSPIAL       | STH                 | accumulated_depreciation |  -12385           |
| 220126 | STEWARD NORWOOD HOSPITAL             | STH                 | accumulated_depreciation | -441600           |
| 224038 | WALDEN BEHAVIORAL CARE               | PH                  | accumulated_depreciation |      -1.73715e+06 |
| 251333 | PEARL RIVER COUNTY HOSPITAL          | CAH                 | accumulated_depreciation |      -1.49326e+06 |
| 330136 | MARY IMOGENE BASSETT HOSPITAL        | STH                 | accumulated_depreciation |      -4.46675e+07 |
| 363045 | LIBERTY REHABILITATION HOSPITAL      | RH                  | accumulated_depreciation |      -1.90836e+06 |
| 450641 | NOCONA GENERAL HOSPITAL              | STH                 | accumulated_depreciation |      -5.17361e+06 |
| 500051 | OVERLAKE HOSPITAL MEDICAL CENTER     | STH                 | accumulated_depreciation |      -1.19551e+07 |
| 520063 | ST. JOSEPHS COMM. HOSPT.             | STH                 | accumulated_depreciation |      -1.58575e+08 |
| 010006 | NORTH ALABAMA MEDICAL CENTER         | STH                 | cash                     | -100927           |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | cash                     | -772411           |
| 010019 | HELEN KELLER HOSPITAL                | STH                 | cash                     |      -3.88534e+06 |
| 010055 | FLOWERS HOSPITAL                     | STH                 | cash                     |  -32006           |
| 010099 | D W MCMILLAN MEMORIAL HOSPITAL       | STH                 | cash                     | -174449           |
| 010103 | PRINCETON BAPTIST MEDICAL CENTER     | STH                 | cash                     | -870019           |
| 010158 | RUSSELLVILLE HOSPITAL                | STH                 | cash                     | -178146           |
| 010779 | BULLOCK COUNTY HOSPITAL              | STH                 | cash                     |   -3091           |
| 011307 | MEDICAL CENTER BARBOUR               | CAH                 | cash                     | -340391           |
| 012009 | NOLAND HOSPITAL BIRMINGHAM II        | LTCH                | cash                     |  -50331           |
| 012010 | NOLAND HOSPITAL DOTHAN II            | LTCH                | cash                     |   -3878           |
| 012011 | NOLAND HOSPITAL ANNISTON II          | LTCH                | cash                     |  -14111           |
| 012012 | NOLAND HOSPITAL TUSCALOOSA II        | LTCH                | cash                     |   -5448           |
| 014018 | BEHAVIORAL HEALTH CENTERS            | PH                  | cash                     |  -22658           |
| 014019 | CREEKSIDE HOSPITAL                   | PH                  | cash                     |   -9520           |
| 030006 | TUCSON MEDICAL CENTER                | STH                 | cash                     |      -3.30667e+06 |
| 030007 | VERDE VALLEY MEDICAL CENTER          | STH                 | cash                     |      -2.23433e+07 |
| 030024 | ST. JOSEPHS HOSPITAL & MEDICAL CTR   | STH                 | cash                     |      -6.3645e+07  |
| 030085 | NORTHWEST MEDICAL CENTER             | STH                 | cash                     |   -2523           |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | cash                     |      -1.34541e+06 |
| 030139 | ARIZONA GENERAL HOSPITAL             | STH                 | cash                     |      -1.58282e+07 |
| 030148 | NORTHWEST MEDICAL CENTER SAHUARITA   | STH                 | cash                     |   -2870           |
| 032006 | PHOENIX SPECIALTY HOSPITAL           | LTCH                | cash                     | -188133           |
| 033036 | MOUNTAIN VALLEY REGIONAL REHABILITAT | RH                  | cash                     |  -21177           |
| 034022 | ACADIA SONORA BEHAVIORAL HOSPITAL    | PH                  | cash                     |  -67581           |
| 034026 | UBH OF PHOENIX  LLC DBA VALLEY HSP   | PH                  | cash                     |  -67503           |
| 034029 | OASIS BEHAVIORAL HEALTH              | PH                  | cash                     | -174060           |
| 034030 | PALO VERDE BEHAVIORAL HEALTH         | PH                  | cash                     |  -15091           |
| 034033 | CORNERSTONE BH EL DORADO             | PH                  | cash                     |      -1.22494e+06 |
| 034038 | PHOENIX MEDICAL PSYCHIATRIC HOSPITAL | PH                  | cash                     |  -79874           |
| 034040 | VIA LINDA BEHAVIORAL HOSPITAL        | PH                  | cash                     |  -49186           |
| 034041 | AGAVE RIDGE BEHAVIORAL HOSPITAL      | PH                  | cash                     |  -75403           |
| 040007 | ST VINCENT INFIRMARY MEDICAL CENTER  | STH                 | cash                     |      -1.18479e+09 |
| 040019 | FORREST CITY MEDICAL CENTER          | STH                 | cash                     | -368093           |
| 040022 | NORTHWEST MEDICAL CENTER             | STH                 | cash                     |  -45915           |
| 041331 | OZARKS COMMUNITY HOSPITAL OF GRAVETT | CAH                 | cash                     | -193717           |
| 041332 | UNITY HEALTH - NEWPORT               | CAH                 | cash                     | -502331           |
| 044005 | BRIDGEWAY HOSPITAL                   | PH                  | cash                     |  -62190           |
| 044007 | RIVENDELL ARKANSAS                   | PH                  | cash                     |  -56378           |
| 044019 | SPRINGWOODS BEHAVIORAL               | PH                  | cash                     | -119794           |
| 044020 | VISTA HEALTH TEXARKANA               | PH                  | cash                     |  -72929           |
| 044022 | CONWAY BEHAVIORAL HEALTH             | PH                  | cash                     |  -70274           |
| 050006 | ST. JOSEPH HOSPITAL - EUREKA         | STH                 | cash                     |      -1.34936e+08 |
| 050013 | ADVENTIST HEALTH ST. HELENA          | STH                 | cash                     |      -4.65232e+07 |
| 050038 | SANTA CLARA VALLEY MEDICAL CENTER    | STH                 | cash                     |      -2.37438e+08 |
| 050043 | SUMMIT MEDICAL CENTER                | STH                 | cash                     |      -6.5584e+07  |
| 050058 | GLENDALE MEMORIAL HOSPITAL & HLTH CT | STH                 | cash                     |      -2.23218e+07 |
| 050078 | PROVIDENCE LTTL CO MARY MC SAN PEDRO | STH                 | cash                     |      -1.1773e+07  |
| 050082 | ST. JOHNS REGIONAL MEDICAL CENTER    | STH                 | cash                     |      -1.69463e+07 |
| 050089 | COMMUNITY HOSPITAL OF SAN BERNARDINO | STH                 | cash                     |      -2.67348e+06 |
| 050127 | WOODLAND HEALTHCARE                  | STH                 | cash                     |      -1.62537e+07 |
| 050129 | ST. BERNARDINE MEDICAL CENTER        | STH                 | cash                     |      -1.33354e+07 |
| 050136 | PETALUMA VALLEY HOSPITAL             | STH                 | cash                     |      -1.07521e+08 |
| 050152 | SAINT FRANCIS MEMORIAL HOSPITAL      | STH                 | cash                     |      -1.15448e+08 |
| 050174 | SANTA ROSA MEMORIAL HOSPITAL         | STH                 | cash                     |      -2.45878e+08 |
| 050191 | ST. MARY MEDICAL CENTER              | STH                 | cash                     |      -1.98605e+07 |
| 050204 | PALMDALE REGIONAL MEDICAL CENTER     | STH                 | cash                     |      -2.68319e+06 |
| 050236 | ADVENTIST HEALTH SIMI VALLEY         | STH                 | cash                     |   -1502           |
| 050298 | BARSTOW COMMUNITY HOSPITAL           | STH                 | cash                     | -505630           |
| 050329 | CORONA REGIONAL MEDICAL CENTER       | STH                 | cash                     | -962757           |
| 050367 | NORTHBAY HOSPITAL GROUP              | STH                 | cash                     | -194457           |
| 050378 | PACIFICA HOSPITAL OF THE VALLEY      | STH                 | cash                     |      -6.97465e+06 |
| 050407 | CHINESE HOSPITAL                     | STH                 | cash                     |      -2.09072e+06 |
| 050464 | DOCTORS MEDICAL CENTER OF MODESTO    | STH                 | cash                     |   -5601           |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | cash                     |      -4.05619e+07 |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | cash                     |      -1.2909e+08  |
| 050516 | MERCY SAN JUAN MEDICAL CENTER        | STH                 | cash                     |      -4.98112e+06 |
| 050546 | PORTERVILLE DEVELOPMENTAL CENTER     | STH                 | cash                     | -995428           |
| 050567 | MISSION HOSPITAL REG MEDICAL CENTER  | STH                 | cash                     |      -7.36565e+07 |
| 050590 | METHODIST HOSPITAL OF SACRAMENTO     | STH                 | cash                     |      -4.735e+06   |
| 050660 | USC NORRIS CANCER HOSPITAL           | STH                 | cash                     |   -8086           |
| 050684 | MENIFEE VALLEY MEDICAL CENTER        | STH                 | cash                     |   -1821           |
| 050701 | SOUTHWEST HEALTHCARE SYSTEM          | STH                 | cash                     |      -3.70889e+06 |
| 050744 | ANAHEIM GLOBAL MEDICAL CENTER        | STH                 | cash                     |   -1949           |
| 050745 | CHAPMAN GLOBAL MEDICAL CENTER        | STH                 | cash                     |   -4788           |
| 050755 | SHERMAN OAKS HOSPITAL-HLTH           | STH                 | cash                     |  -47656           |
| 050758 | MONTCLAIR HOSPITAL MEDICAL CENTER    | STH                 | cash                     |  -27667           |
| 050775 | TEMECULA VALLEY HOSPITAL             | STH                 | cash                     |      -2.61156e+06 |
| 050784 | ADVENTIST HEALTH TULARE              | STH                 | cash                     | -329463           |
| 051302 | SOUTHERN INYO HOSPITAL               | CAH                 | cash                     | -590580           |
| 051309 | JEROLD PHELPS COMMUNITY HOSPITAL     | CAH                 | cash                     |      -3.16463e+06 |
| 051334 | OJAI VALLEY COMMUNITY HOSPITAL       | CAH                 | cash                     | -282779           |
| 051338 | COALINGA REGIONAL MEDICAL CENTER     | CAH                 | cash                     | -524517           |
| 052033 | VIBRA HOSPITAL OF SACRAMENTO         | LTCH                | cash                     | -926465           |
| 052035 | KINDRED HOSPITAL WESTMINSTER         | LTCH                | cash                     |   -1811           |
| 052036 | KINDRED HOSPITAL SAN DIEGO           | LTCH                | cash                     |  -39736           |
| 052045 | KINDRED HOSPITAL BALDWIN PARK        | LTCH                | cash                     |     -28           |
| 053031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -2.87126e+06 |
| 053037 | SAN BERNARDINO - BALLARD REHAB HOSPI | RH                  | cash                     | -613886           |
| 053045 | 10240 SACRAMENTO REHABILITATION HOSP | RH                  | cash                     | -557484           |
| 054009 | RESNICK NEUROPSYCHIATRIC HOSPITAL AT | PH                  | cash                     |      -3.5757e+08  |
| 054032 | ALHAMBRA                             | PH                  | cash                     | -205961           |
| 054053 | DEL AMO HOSPITAL                     | PH                  | cash                     | -225379           |
| 054055 | COLLEGE HOSPITAL  INC                | PH                  | cash                     | -564663           |
| 054074 | ADVENTIST HEALTH VALLEJO             | PH                  | cash                     | -965563           |
| 054087 | SIERRA VISTA HOSPITAL                | PH                  | cash                     | -360531           |
| 054110 | BHC FREMONT                          | PH                  | cash                     |      -1.24925e+06 |
| 054111 | CANYON RIDGE HOSPITAL                | PH                  | cash                     | -161248           |
| 054123 | ST. JOSEPHS BEHAVIORAL HLTH CENTER   | PH                  | cash                     |      -1.9238e+06  |
| 054130 | PACIFIC GROVE HOSPITAL               | PH                  | cash                     |  -91091           |
| 054154 | SAN JOSE BEHAVIORAL HEALTH           | PH                  | cash                     |      -1.0515e+06  |
| 054158 | ALISO RIDGE BEHAVIORAL HEALTH        | PH                  | cash                     |   -9939           |
| 054160 | RIEVER VISTA BEHAVIORAL HEALTH       | PH                  | cash                     |  -47094           |
| 060044 | ST. ELIZABETH HOSPITAL               | STH                 | cash                     |  -23073           |
| 060064 | ADVENTHEALTH PORTER HOSPITAL         | STH                 | cash                     |      -1.15851e+08 |
| 060100 | THE MEDICAL CENTER OF AURORA         | STH                 | cash                     | -193993           |
| 060103 | AVISTA HOSPITAL                      | STH                 | cash                     |      -9.53991e+06 |
| 060113 | ADVENTHEALTH LITTLETON HOSPITAL      | STH                 | cash                     |      -1.43677e+08 |
| 060125 | ADVENT HEALTH CASTLE ROCK HOSP       | STH                 | cash                     |      -1.10532e+06 |
| 062012 | PAM SPECIALTY HOSPITAL OF DENVER     | LTCH                | cash                     |   -1307           |
| 063033 | NORTHERN COLORADO REHABILITATION HOS | RH                  | cash                     | -237467           |
| 063037 | PAM SPEC. HOSPITAL OF WESTMINSTER    | RH                  | cash                     |   -8289           |
| 063039 | PAM HEALTH REHAB HOSPITAL OF GREELEY | RH                  | cash                     |    -269           |
| 064001 | CO MENTAL HEALTH INSTITUTE - PUEBLO  | PH                  | cash                     |      -2.21755e+06 |
| 064003 | COLORADO MENTAL HEALTH INST-FT LOGAN | PH                  | cash                     | -864104           |
| 064007 | CENTENNIAL PEAKS HOSPITAL            | PH                  | cash                     | -248200           |
| 064009 | CEDAR SPRINGS BEHAVIORAL HOSPITAL    | PH                  | cash                     | -139502           |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  | cash                     | -818547           |
| 064024 | UHS OF DENVER INC                    | PH                  | cash                     |  -63529           |
| 064026 | PEAK VIEW BEHAVIORAL HEALTH          | PH                  | cash                     | -231657           |
| 064030 | WEST PINES BEHAVIORAL HOSPITAL       | PH                  | cash                     |   -1046           |
| 070029 | BRISTOL HOSPITAL  INC                | STH                 | cash                     | -759228           |
| 070040 | HEBREW HOME & HOSPITAL               | STH                 | cash                     |  -23840           |
| 083027 | PAM REHAB HOSPITAL OF DOVER          | RH                  | cash                     |  -10629           |
| 083028 | PAM REHAB HOSPITAL OF GEORGETOWN     | RH                  | cash                     |   -1913           |
| 084002 | ROCKFORD                             | PH                  | cash                     |  -86811           |
| 084003 | MEADOW WOOD HOSPITAL                 | PH                  | cash                     | -124858           |
| 084004 | DOVER BEHAVIORAL HEALTH SYSTEM       | PH                  | cash                     |  -25602           |
| 084005 | SUN BEHAVIORAL DELAWARE  LLC         | PH                  | cash                     |  -92884           |
| 090001 | GEORGE WASHINGTON UNIV HOSPITAL      | STH                 | cash                     |      -4.65976e+06 |
| 090012 | CEDAR HILL REGIONAL MEDICAL CENTER   | STH                 | cash                     | -645196           |
| 094004 | PSYCH INSTITUE OF WASHINGTON         | PH                  | cash                     | -250382           |
| 100012 | LEE MEMORIAL HOSPITAL                | STH                 | cash                     |     -75           |
| 100035 | MANATEE MEMORIAL HOSPITAL            | STH                 | cash                     |      -1.1637e+06  |
| 100049 | HCA FLORIDA HIGHLANDS HOSPITAL       | STH                 | cash                     |   -7121           |
| 100055 | ADVENTHEALTH - NORTH PINELLAS        | STH                 | cash                     |      -5.64976e+07 |
| 100071 | TGH BROOKSVILLE                      | STH                 | cash                     |      -3.05858e+06 |
| 100092 | ROCKLEDGE REGIONAL MEDICAL CENTER    | STH                 | cash                     |    -400           |
| 100110 | OSCEOLA REGIONAL MEDICAL CENTER      | STH                 | cash                     | -102412           |
| 100226 | HCA FLORIDA ORANGE PARK HOSPITAL     | STH                 | cash                     |   -8628           |
| 100236 | HCA FL FAWCETT HOSPITAL              | STH                 | cash                     |  -11785           |
| 100249 | TAMPA GENERAL HOSPITAL CRYSTAL RIVER | STH                 | cash                     |      -1.38439e+06 |
| 100264 | HCA FLORIDA OAK HILL HOSPITAL        | STH                 | cash                     |   -3052           |
| 102010 | KINDRED HOSPITAL SOUTH FLORIDA       | LTCH                | cash                     |  -78100           |
| 102012 | CURAHEALTH JACKSONVILLE LLC          | LTCH                | cash                     |    -505           |
| 102018 | PAM SPECIALTY HOSPITAL OF SARASOTA   | LTCH                | cash                     |  -20552           |
| 102025 | KINDRED HOSPITAL THE PALM BEACHES    | LTCH                | cash                     |  -17323           |
| 103043 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -2.91525e+07 |
| 103056 | PAM HEALTH REHAB HOSPITAL OF TAVARES | RH                  | cash                     |   -1654           |
| 103062 | PAM HEALTH REHAB HOSPITAL OF VENICE  | RH                  | cash                     |   -2003           |
| 103069 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     | -834534           |
| 103070 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -5.91182e+07 |
| 104016 | RIVER POINT BEHAVIORAL HEALTH        | PH                  | cash                     | -237837           |
| 104026 | FT. LAUDERDALE HOSPITAL              | PH                  | cash                     | -162586           |
| 104049 | SOUTHERN WINDS HOSPITAL  LLC         | PH                  | cash                     |      -1.41059e+06 |
| 104057 | SPRINGBROOK HOSPITAL                 | PH                  | cash                     | -378539           |
| 104063 | THE WILLOUGH AT NAPLES               | PH                  | cash                     | -316201           |
| 104069 | WEKIVA SPRINGS CENTER  LLC           | PH                  | cash                     |  -65230           |
| 104070 | PORT ST LUCIE HOSPITAL               | PH                  | cash                     | -149053           |
| 104071 | THE VINES HOSPITAL                   | PH                  | cash                     | -189594           |
| 104072 | CENTRAL FLORIDA BEHAVIORAL HEALTH    | PH                  | cash                     |  -91610           |
| 104073 | EMERALD COAST BEHAVIORAL HOSPITAL    | PH                  | cash                     | -106746           |
| 104074 | PARK ROYAL HOSPITAL                  | PH                  | cash                     |  -45263           |
| 104075 | NORTH TAMPA BEHAVIORAL HEALTH        | PH                  | cash                     |  -10690           |
| 104076 | UNIVERSITY BEHAVIORAL CENTER         | PH                  | cash                     |  -88921           |
| 104080 | CORAL SHORES BEHAVIORAL HEALTH       | PH                  | cash                     |  -41764           |
| 104081 | OGLETHORPE OF ORLANDO  INC.          | PH                  | cash                     |  -85067           |
| 104082 | PALM POINT BEHAVIORAL HEALTHCARE     | PH                  | cash                     |  -40627           |
| 104087 | NORTH PORT BEHAVIORAL HEALTH         | PH                  | cash                     |  -27830           |
| 110027 | ST. MARYS SACRED HEART HOSPITAL      | STH                 | cash                     | -109805           |
| 110168 | ADVENTHEALTH REDMOND                 | STH                 | cash                     |      -1.11234e+07 |
| 110209 | TURNING POINT HOSPITAL               | STH                 | cash                     |  -67635           |
| 110226 | EMORY HILLANDALE HOSPITAL            | STH                 | cash                     |      -3.06058e+08 |
| 110779 | IRWIN COUNTY REH                     | STH                 | cash                     |      -2.04349e+06 |
| 111338 | BLUE RIDGE MEDICAL CENTER            | CAH                 | cash                     |      -1.49802e+06 |
| 112006 | EMORY LONG TERM ACUTE CARE           | LTCH                | cash                     |      -4.48045e+07 |
| 113037 | REHABILITATION HOSPITAL OF ATLANTA   | RH                  | cash                     |      -3.31139e+06 |
| 113038 | REHABILITATION HOSPITAL OF ATHENS    | RH                  | cash                     |      -5.59272e+06 |
| 113300 | ARTHUR M. BLANK HOSPITAL  INC.       | CH                  | cash                     |      -2.75404e+07 |
| 113301 | SCOTTISH RITE CHILDRENS MEDICAL CTR  | CH                  | cash                     |      -1.03484e+07 |
| 114004 | SUMMITRIDGE HOSPITAL                 | PH                  | cash                     |  -85426           |
| 114008 | COASTAL HARBOR TREATMENT CENTER      | PH                  | cash                     | -172448           |
| 114010 | UHS OF PEACHFORD LP                  | PH                  | cash                     | -243506           |
| 114032 | SOUTHERN CRESCENT HOSPITAL           | PH                  | cash                     | -112639           |
| 114035 | RIVERWOODS BEHAVIORAL HEALTH SYSTEM  | PH                  | cash                     | -563955           |
| 114036 | ACADIA GREENLEAF HOSPITAL            | PH                  | cash                     | -126912           |
| 120014 | WILCOX MEMORIAL HOSPTIAL             | STH                 | cash                     |  -37642           |
| 130028 | PORTNEUF MEDICAL CENTER              | STH                 | cash                     |      -1.93557e+06 |
| 132001 | NORTHERN IDAHO ADVANCED CARE HOSPITA | LTCH                | cash                     |  -73828           |
| 132002 | VIBRA HOSPITAL OF BOISE              | LTCH                | cash                     |  -75926           |
| 133027 | REHABILITATION HOSPITAL OF THE NORTH | RH                  | cash                     | -579591           |
| 134002 | INTERMOUNTAIN                        | PH                  | cash                     |  -66996           |
| 140007 | ST. JOSEPH MEDICAL CENTER - JOLIET   | STH                 | cash                     |  -28078           |
| 140012 | OSF SAINT KATHARINE MEDICAL CENTER   | STH                 | cash                     |      -7.24953e+07 |
| 140032 | ST. ANTHONYS MEMORIAL HOSPITAL       | STH                 | cash                     |  -18760           |
| 140052 | OSF SAINT ANTHONYS HEALTH CENTER     | STH                 | cash                     |      -1.60406e+08 |
| 140080 | SAINT FRANCIS HOSPITAL               | STH                 | cash                     |  -35691           |
| 140093 | OSF SACRED HEART MEDICAL CENTER      | STH                 | cash                     |      -1.7048e+08  |
| 140113 | OSF HEART OF MARY MEDICAL CENTER     | STH                 | cash                     |      -2.1669e+08  |
| 140117 | RESURRECTION MEDICAL CENTER          | STH                 | cash                     | -186412           |
| 140120 | PEKIN MEMORIAL HOSPITAL              | STH                 | cash                     |  -72589           |
| 140127 | CARLE  BROMENN MEDICAL CENTER        | STH                 | cash                     | -149615           |
| 140137 | GREENVILLE REGIONAL HOSPITAL         | STH                 | cash                     |      -1.23808e+06 |
| 140145 | ST. JOSEPHS HOSPITAL                 | STH                 | cash                     |  -19267           |
| 140155 | ST. MARYS HOSPITAL - KANKAKEE        | STH                 | cash                     |    -258           |
| 140172 | FRANCISCAN ST. JAMES HEALTH          | STH                 | cash                     |      -2.23104e+08 |
| 140174 | MERCY MEDICAL CENTER                 | STH                 | cash                     |   -6095           |
| 140200 | ELMHURST MEMORIAL HOSPITAL           | STH                 | cash                     |      -3.51824e+06 |
| 140217 | SAINT JOSEPH HOSPITAL ELGIN          | STH                 | cash                     |  -17765           |
| 140231 | EDWARD HOSPITAL                      | STH                 | cash                     |      -3.62246e+07 |
| 140233 | SAINT ANTHONY MEDICAL CENTER         | STH                 | cash                     |      -2.44603e+08 |
| 141310 | MENDOTA COMMUNITY HOSPITAL           | CAH                 | cash                     |      -3.20798e+06 |
| 141316 | HOOPESTON COMMUNITY MEMORIAL HOSPITA | CAH                 | cash                     | -351858           |
| 141325 | OSF SAINT LUKE MEDICAL CENTER        | CAH                 | cash                     | -731891           |
| 141332 | HILLSBORO AREA HOSPITAL              | CAH                 | cash                     | -662765           |
| 141336 | ST. JOSEPHS HOSPITAL-HIGHLAND IL     | CAH                 | cash                     |  -15701           |
| 141350 | ST. FRANCIS HOSPITAL                 | CAH                 | cash                     |  -10771           |
| 142009 | KINDRED HOSPITAL LAKESHORE           | LTCH                | cash                     |  -28184           |
| 142013 | OSF DIVINE MERCY CONT CARE HOSPITAL  | LTCH                | cash                     |      -6.88925e+06 |
| 143031 | ENCOMPASS HEALTH REHABILITATION INST | RH                  | cash                     | -768384           |
| 144009 | RIVEREDGE HOSPITAL                   | PH                  | cash                     | -569285           |
| 144026 | HARTGROVE HOSPITAL                   | PH                  | cash                     | -417838           |
| 144029 | THE PAVILION FOUNDATION              | PH                  | cash                     | -147878           |
| 144034 | STREAMWOOD                           | PH                  | cash                     | -561512           |
| 144035 | LINDEN OAKS HOSPITAL                 | PH                  | cash                     |      -1.09381e+06 |
| 144043 | MONTROSE BEHAVIORAL HEALTH           | PH                  | cash                     | -584929           |
| 150006 | LAPORTE HOSPITAL                     | STH                 | cash                     |   -1238           |
| 150009 | CLARK MEMORIAL HOSPITAL              | STH                 | cash                     |      -2.13131e+07 |
| 150090 | FRANCISCAN HEALTH - DYER             | STH                 | cash                     |      -7.55774e+07 |
| 150126 | FRANCISCAN HEALTH CROWN POINT        | STH                 | cash                     |      -1.22084e+08 |
| 150165 | FRANCISCAN HEALTH MUNSTER            | STH                 | cash                     |      -3.93221e+07 |
| 150193 | FRANCISCAN HEALTH ORTHOPEDIC CARMEL  | STH                 | cash                     |      -6.89662e+07 |
| 151316 | IU HEALTH FRANKFORT HOSPITAL         | CAH                 | cash                     |      -1.74117e+07 |
| 151320 | IU HEALTH JAY HOSPITAL               | CAH                 | cash                     |      -1.64319e+07 |
| 151331 | HARRISON COUNTY HOSPITAL             | CAH                 | cash                     |  -82495           |
| 152013 | KINDRED HOSPITAL INDIANAPOLIS NORTH  | LTCH                | cash                     |   -4030           |
| 152025 | CENTRAL INDIANA-AMG SPECIALTY HOSPIT | LTCH                | cash                     | -185051           |
| 153049 | BLOOMINGTON REGIONAL REHABILITATION  | RH                  | cash                     |  -79351           |
| 154041 | BHC MEADOWS HOSPITAL                 | PH                  | cash                     |  -55555           |
| 154047 | MICHIANA BEHAVIORAL HEALTH CTR       | PH                  | cash                     |  -25183           |
| 154051 | WELLSTONE                            | PH                  | cash                     | -116312           |
| 154057 | OPTIONS BEHAVIORAL HEALTH SYSTEM     | PH                  | cash                     | -404300           |
| 154058 | DOCTORS NEUROPSYCHIATRIC HOSPITAL    | PH                  | cash                     |  -19780           |
| 154061 | RIVERCREST SPECIALTY HOSPITAL  LLC   | PH                  | cash                     |  -19238           |
| 154063 | NEUROPSYCHIATRIC HOSPITAL OF INDIANA | PH                  | cash                     |  -21130           |
| 154064 | ASSURANCE HEALTH INDIANAPOLIS        | PH                  | cash                     |   -9808           |
| 154065 | NEUROBEHAVIORAL HOSPITAL LLC         | PH                  | cash                     |  -16633           |
| 154068 | MEDICAL BEHAVIORAL HOSPITAL OF INDIA | PH                  | cash                     |  -38925           |
| 154070 | MAPLE HEIGHTS BEHAVIORAL HEALTH      | PH                  | cash                     |  -41068           |
| 160089 | OTTUMWA REGIONAL HEALTH CENTER       | STH                 | cash                     |      -1.72087e+07 |
| 161304 | CHI HEALTH MERCY CORNING             | CAH                 | cash                     | -175515           |
| 161381 | SANFORD MEDICAL CENTER SHELDON       | CAH                 | cash                     |   -1068           |
| 164006 | EAGLE VIEW BEHAVIORAL HEALTH         | PH                  | cash                     | -155885           |
| 164007 | CLIVE BEHAVORIAL HEALTH LLC          | PH                  | cash                     |  -82460           |
| 170027 | PRATT REGIONAL MEDICAL CENTER        | STH                 | cash                     | -199184           |
| 170075 | MERCY HOSPITAL  INC.                 | STH                 | cash                     |  -13849           |
| 170185 | ST. LUKES SOUTH                      | STH                 | cash                     |      -1.65253e+07 |
| 171337 | WAMEGO HOSPITAL ASSOCIATION          | CAH                 | cash                     | -211533           |
| 171374 | FREDONIA REGIONAL HOSPITAL           | CAH                 | cash                     |  -88530           |
| 173032 | REHABILITATION HOSP OF OVERLAND PARK | RH                  | cash                     |   -2707           |
| 173033 | MEADOWBROOK REHABILITATION HOSPITAL  | RH                  | cash                     | -141856           |
| 174025 | ANEW HEALTH                          | PH                  | cash                     |  -10456           |
| 180043 | ADVENTHEALTH MANCHESTER              | STH                 | cash                     |      -9.58443e+06 |
| 180092 | CLARK REGIONALMEDICAL CENTER         | STH                 | cash                     |  -33803           |
| 180128 | THREE RIVERS MEDICAL CENTER          | STH                 | cash                     | -718817           |
| 180139 | KENTUCKY RIVER MEDICAL CENTER        | STH                 | cash                     | -190815           |
| 181301 | MERCY HEALTH-MARCUM & WALLACE HOSPIT | CAH                 | cash                     |      -1.78863e+06 |
| 181334 | KENTUCKY RIVER MEDICAL CENTER        | CAH                 | cash                     | -616046           |
| 183029 | SOUTHERN KENTUCKY REHAB HOSPITAL     | RH                  | cash                     |  -81777           |
| 183033 | BAPTIST HEALTH REHABILITATION HOSPIT | RH                  | cash                     |      -6.86713e+06 |
| 184007 | THE BROOK - DUPONT                   | PH                  | cash                     | -129018           |
| 184008 | TEN BROECK HOSPITAL - KMI            | PH                  | cash                     |  -46516           |
| 184009 | RIDGE                                | PH                  | cash                     | -225249           |
| 184012 | LINCOLN TRAIL BEHAVIORAL HEALTH      | PH                  | cash                     |  -58148           |
| 184014 | FIRST HOSPITAL HOPKINSVILLE          | PH                  | cash                     |  -22083           |
| 184017 | RIVENDELL BEHAVIORAL HEALTH SRVCS KY | PH                  | cash                     | -141061           |
| 190015 | NORTH OAKS MEDICAL CENTER            | STH                 | cash                     |      -2.62258e+07 |
| 190039 | WEST JEFFERSON MEDICAL CENTER        | STH                 | cash                     |      -2.22762e+08 |
| 190099 | AVOYELLES HOSPITAL                   | STH                 | cash                     |      -1.15705e+06 |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | cash                     |      -6.09717e+06 |
| 190167 | MERCY REGIONAL MEDICAL CENTER        | STH                 | cash                     | -292525           |
| 190300 | ST. CHARLES SURGICAL HOSPITAL        | STH                 | cash                     | -157314           |
| 190302 | OMEGA HOSPITAL LLC                   | STH                 | cash                     | -262966           |
| 190318 | ACADIAN MEDICAL CENTER               | STH                 | cash                     | -200084           |
| 191304 | NORTH CADDO MEDICAL CENTER           | CAH                 | cash                     | -395275           |
| 191307 | DEQUINCY MEMORIAL HOSPITAL           | CAH                 | cash                     |  -88910           |
| 192004 | BATON ROUGE SPECIALTY HOSPITAL       | LTCH                | cash                     |  -66142           |
| 192008 | SAGE SPECIALTY CARE HOSPITAL         | LTCH                | cash                     |      -2.98823e+07 |
| 192013 | SAGE SPECIALTY HOSPITAL OF LAKE CHAR | LTCH                | cash                     |      -1.57343e+06 |
| 192029 | LAFAYETTE-AMG  SPECIALTY HOSPITAL    | LTCH                | cash                     | -118317           |
| 192031 | CORNERSTONE SPECIALTY WEST MONROE    | LTCH                | cash                     |    -166           |
| 192037 | HOUMA - AMG SPECIALTY HOSPITAL       | LTCH                | cash                     |  -75620           |
| 192057 | SAGE SPECIALTY & REHAB OF LAFAYETTE  | LTCH                | cash                     |      -2.62439e+07 |
| 193050 | TITAN REHAB HOSPITAL OF ROSEPINE     | RH                  | cash                     |  -56538           |
| 193078 | SAGE REHAB HOSPITAL                  | RH                  | cash                     |      -2.79684e+07 |
| 193079 | OASIS POINT REHABILITATION HOSPITAL  | RH                  | cash                     | -520951           |
| 193086 | LEESVILLE REHABILITATION HOSPITAL    | RH                  | cash                     | -143728           |
| 193097 | COVINGTON AMG REHABILITATION HOSPITA | RH                  | cash                     |  -27094           |
| 194020 | BRENTWOOD BEHAVIORAL-SHREVEPORT      | PH                  | cash                     | -349752           |
| 194022 | LONGLEAF HOSPITAL                    | PH                  | cash                     | -167676           |
| 194031 | RIVER OAKS HOSPITAL                  | PH                  | cash                     | -137812           |
| 194044 | ACADIA VERMILION HOSPITAL            | PH                  | cash                     | -264486           |
| 194056 | COMMUNITY CARE HOSPITAL              | PH                  | cash                     | -254963           |
| 194069 | COVINGTON BEHAVIORAL HEALTH          | PH                  | cash                     |  -44232           |
| 194107 | BATON ROUGE BEHAVIORAL HOSPITAL      | PH                  | cash                     |  -34243           |
| 200018 | THE AROOSTOOK MEDICAL CENTER         | STH                 | cash                     |      -5.47859e+06 |
| 200019 | SOUTHERN MAINE HEALTH CARE           | STH                 | cash                     | -134456           |
| 200037 | FRANKLIN MEMORIAL HOSPITAL           | STH                 | cash                     |  -14422           |
| 200041 | INLAND HOSPITAL                      | STH                 | cash                     |      -5.43091e+07 |
| 200050 | MAINE COAST MEMORIAL HOSPITAL        | STH                 | cash                     |      -5.72704e+06 |
| 210016 | AHC WHITE OAK MEDICAL CENTER         | STH                 | cash                     |      -1.34815e+08 |
| 210018 | MEDSTAR MONTGOMERY MEDICAL CENTER    | STH                 | cash                     |  -32849           |
| 210060 | FORT WASHINGTON MEDICAL CENTER       | STH                 | cash                     |      -1.05548e+07 |
| 210062 | MEDSTAR SOUTHERN MARYLAND HOSPITAL C | STH                 | cash                     |   -4984           |
| 220002 | MOUNT AUBURN HOSPITAL                | STH                 | cash                     |  -32514           |
| 220015 | COOLEY DICKINSON HOSPITAL            | STH                 | cash                     |      -2.28752e+07 |
| 220075 | MASSACHUSETTS EYE AND EAR INFIRMARY  | STH                 | cash                     |      -4.0522e+07  |
| 220088 | NEW ENGLAND BAPTIST HOSPITAL         | STH                 | cash                     | -590714           |
| 220101 | NEWTON WELLESLEY HOSPITAL            | STH                 | cash                     |      -3.05127e+07 |
| 222000 | SPAULDING HOSPITAL CAMBRIDGE         | LTCH                | cash                     |      -1.33449e+06 |
| 222046 | VIBRA HOSPITAL OF WESTERN MASSACHUSE | LTCH                | cash                     | -942404           |
| 223032 | REHAB HOSPITAL OF CAPE & ISLANDS     | RH                  | cash                     |  -72424           |
| 223034 | SPAULDING REHABILITATION HOSPITAL    | RH                  | cash                     | -325631           |
| 224007 | MCLEAN HOSPITAL                      | PH                  | cash                     |      -2.44471e+07 |
| 224013 | THE ARBOUR HOSPITAL                  | PH                  | cash                     | -167465           |
| 224018 | HUMAN RESOURCE INSTITUTE             | PH                  | cash                     | -110644           |
| 224021 | FULLER MEMORIAL HOSPITAL             | PH                  | cash                     | -116228           |
| 224039 | HAVERHILL PAVILION                   | PH                  | cash                     |   -6728           |
| 224044 | AURORA WESTBOROUGH BHS               | PH                  | cash                     | -649622           |
| 230041 | BAY REGIONAL MEDICAL CENTER          | STH                 | cash                     |      -6.01373e+07 |
| 230077 | MYMICHIGAN MEDICAL CENTER SAGINAW    | STH                 | cash                     |      -1.03468e+08 |
| 230100 | MYMICHIGAN MEDICAL CENTER TAWAS      | STH                 | cash                     |      -7.22234e+06 |
| 230105 | MCLAREN NORTHERN MICHIGAN            | STH                 | cash                     |      -3.06676e+06 |
| 230108 | PORTAGE HEALTH SYSTEM                | STH                 | cash                     |  -73094           |
| 230117 | ASCENSION BORGESS HOSPITAL           | STH                 | cash                     |      -3.01011e+06 |
| 230151 | COREWELL HEALTH- FARMINGTON HILLS    | STH                 | cash                     |      -1.85614e+06 |
| 230197 | GENESYS REGIONAL MEDICAL CTR.        | STH                 | cash                     |      -6.12987e+06 |
| 230244 | GARDEN CITY HOSPITAL OSTEOPATHIC     | STH                 | cash                     | -336406           |
| 230264 | INSIGHT SURGICAL HOSPITAL            | STH                 | cash                     | -118746           |
| 230279 | ST. JOHN BRIGHTON                    | STH                 | cash                     |   -6853           |
| 230779 | STURGIS HOSPITAL  INC.               | STH                 | cash                     |      -3.26447e+07 |
| 231305 | MYMICHIGAN MEDICAL CENTER STANDISH   | CAH                 | cash                     |      -3.89082e+06 |
| 231328 | ASCENSION ALLEGAN HOSPITAL           | CAH                 | cash                     |   -8684           |
| 232039 | PIONEER SPECIALTY HOSPITAL           | LTCH                | cash                     |  -20747           |
| 234011 | HENRY FORD BEHAVIORAL HEALTH         | PH                  | cash                     | -411460           |
| 234030 | FOREST VIEW HOSPITAL                 | PH                  | cash                     |   -7047           |
| 234038 | STONECREST                           | PH                  | cash                     | -234535           |
| 234046 | BRONSON BEHAVIORAL HEALTH HOSPITAL   | PH                  | cash                     |  -88323           |
| 234047 | KALAMAZOO BEHAVORIAL HEALTH HOSPITAL | PH                  | cash                     |  -86459           |
| 240001 | NORTH MEMORIAL HEALTH HOSPITAL       | STH                 | cash                     |      -1.4611e+06  |
| 240019 | SMDC MEDICAL CENTER                  | STH                 | cash                     |      -1.13745e+08 |
| 241300 | MAHNOMEN HEALTH CENTER               | CAH                 | cash                     |  -92234           |
| 241323 | MADELIA HEALTH                       | CAH                 | cash                     | -602933           |
| 241370 | ST. GABRIELS HOSPITAL                | CAH                 | cash                     | -392698           |
| 250007 | BILOXI REGIONAL MEDICAL CENTER       | STH                 | cash                     |      -1.38294e+06 |
| 250038 | UMMC-MADISON                         | STH                 | cash                     |      -6.03078e+06 |
| 250069 | OCHSNER RUSH MEDICAL CENTER          | STH                 | cash                     |      -6.88045e+06 |
| 250151 | ALLIANCE HEALTH CENTER               | STH                 | cash                     | -237404           |
| 250168 | UMMC-GRENADA                         | STH                 | cash                     |      -8.09412e+06 |
| 250174 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | cash                     | -731190           |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | cash                     |      -2.76652e+06 |
| 250780 | JEFFERSON COUNTY HOSPITAL            | STH                 | cash                     |      -6.81999e+06 |
| 251319 | UNIVERSITY HOSPITAL & CLINICS - HOLM | CAH                 | cash                     |      -5.87959e+06 |
| 251339 | QUITMAN COMMUNITY HOSPITAL           | CAH                 | cash                     | -794356           |
| 254005 | PARKWOOD HOSPITAL                    | PH                  | cash                     |  -70529           |
| 254007 | BRENTWOOD BEHAVIORAL HEALTHCARE      | PH                  | cash                     | -214320           |
| 254009 | NORTH MISSISSIPPI STATE HOSPITAL     | PH                  | cash                     |      -2.51877e+06 |
| 260048 | UNIVERSITY HEALTH TRUMAN MED CENTER  | STH                 | cash                     |      -1.05895e+06 |
| 260102 | UNIVERSITY HEALTH LAKEWOOD MED CTR   | STH                 | cash                     |   -7368           |
| 260162 | BARNES JEWISH WEST COUNTY HOSPITAL   | STH                 | cash                     |  -10881           |
| 260163 | PARKLAND HEALTH CENTER - FARMINGTON  | STH                 | cash                     | -125130           |
| 260779 | PARKLAND HLTH CTR - BONNE TERRE      | STH                 | cash                     | -125130           |
| 260780 | PEMISCOT COUNTY MEMORIAL HOSPITAL    | STH                 | cash                     |   -2410           |
| 262020 | LANDMARK HOSPITAL OF COLUMBIA  LLC   | LTCH                | cash                     | -123267           |
| 264012 | CENTERPOINTE HOSPITAL                | PH                  | cash                     | -640980           |
| 264024 | LAKELAND REGIONAL HOSPITAL           | PH                  | cash                     | -564502           |
| 264030 | SIGNATURE PSYCH HOSPITAL             | PH                  | cash                     |  -15309           |
| 264032 | CENTERPOINTE HOSPITAL OF COLUMBIA    | PH                  | cash                     | -145498           |
| 264034 | SOUTHEAST BEHAVIORAL HOSPITAL        | PH                  | cash                     |  -81152           |
| 280779 | WARREN MEMORIAL HOSPITAL             | STH                 | cash                     | -211200           |
| 281323 | CHI HEALTH SCHUYLER                  | CAH                 | cash                     | -535000           |
| 283300 | BOYS TOWN NATIONAL RESEARCH HOSPITAL | CH                  | cash                     | -102048           |
| 290012 | ST. ROSE DOMINICAN - DELIMA          | STH                 | cash                     |      -5.39296e+06 |
| 290021 | VALLEY HOSPITAL MEDICAL CENTER       | STH                 | cash                     |      -2.07194e+06 |
| 290032 | NORTHERN NEVADA MEDICAL CENTER       | STH                 | cash                     |      -2.25049e+06 |
| 290039 | MOUNTAIN VIEW HOSPITAL               | STH                 | cash                     |  -12618           |
| 290041 | SUMMERLIN HOSPITAL MEDICAL CENTER    | STH                 | cash                     |      -2.50843e+06 |
| 290045 | ST. ROSE DOMINICAN - SIENA           | STH                 | cash                     |      -9.76755e+06 |
| 290046 | SPRING VALLEY HOSPITAL MEDICAL CNTR  | STH                 | cash                     | -951863           |
| 290053 | ST. ROSE DOMINICAN - SAN MARTIN      | STH                 | cash                     |      -1.15967e+07 |
| 290054 | CENTENNIAL HILLS HOSPITAL            | STH                 | cash                     |      -1.62067e+06 |
| 290057 | HENDERSON HOSPITAL                   | STH                 | cash                     |      -2.3449e+06  |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 | cash                     | -914022           |
| 290062 | WEST HENDERSON HOSPITAL              | STH                 | cash                     |      -1.05955e+06 |
| 291307 | MESA VIEW REGIONAL HOSPITAL          | CAH                 | cash                     | -688326           |
| 292004 | PAM SPECIALTY HOSPITAL OF RENO       | LTCH                | cash                     |    -327           |
| 292006 | PAM SPECIALTY HOSPITAL OF LAS VEGAS  | LTCH                | cash                     |  -38535           |
| 292007 | LAS VEGAS AMG SPECIALTY HOSPITAL     | LTCH                | cash                     |  -23390           |
| 293034 | PAM REHAB HOSP OF CENTENNIAL HILLS   | RH                  | cash                     |   -1977           |
| 294002 | SOUTHERN NEVADA ADULT MENTAL HEALTH  | PH                  | cash                     |      -3.33265e+07 |
| 294010 | SPRING MOUNTAIN SAHARA               | PH                  | cash                     |     -17           |
| 294011 | SPRING MOUNTAIN TREATMENT CENTER     | PH                  | cash                     |  -59610           |
| 300003 | MARY HITCHCOCK MEMORIAL HOSP         | STH                 | cash                     |      -5.83681e+06 |
| 300005 | CONCORD HOSPITAL - LACONIA           | STH                 | cash                     | -828559           |
| 300011 | ST. JOSEPH HOSPITAL                  | STH                 | cash                     | -282000           |
| 300014 | FRISBIE MEMORIAL HOSPITAL            | STH                 | cash                     |   -4671           |
| 300017 | PARKLAND MEDICAL CENTER              | STH                 | cash                     |   -2455           |
| 301306 | CONCORD HOSPITAL - FRANKLIN          | CAH                 | cash                     | -255174           |
| 310010 | PRINCETON HEALTHCARE SYSTEM          | STH                 | cash                     |      -4.59548e+06 |
| 310045 | ENGLEWOOD HOSPITAL & MED CTR         | STH                 | cash                     | -369799           |
| 310054 | MOUNTAINSIDE HOSPITAL                | STH                 | cash                     | -999187           |
| 310130 | HACKENSACK UMC AT PASCACK VALLEY     | STH                 | cash                     | -564030           |
| 314001 | SUMMIT OAKS HOSPITAL                 | PH                  | cash                     | -164993           |
| 314021 | HAMPTON HOSPITAL                     | PH                  | cash                     | -151051           |
| 320006 | EASTERN NEW MEXICO MEDICAL CENTER    | STH                 | cash                     |  -35171           |
| 320065 | COVENANT HEALTH HOBBS HOSPITAL       | STH                 | cash                     |      -1.08309e+08 |
| 321309 | MIMBRES MEMORIAL HOSPITAL            | CAH                 | cash                     | -657085           |
| 321312 | ALTA VISTA REGIONAL HOSPITAL         | CAH                 | cash                     |      -2.65673e+06 |
| 322002 | KINDRED HOSPITAL ALBUQUERQUE         | LTCH                | cash                     |   -4161           |
| 322004 | ADVANCED CARE HOSPITAL OF SOUTHERN N | LTCH                | cash                     |  -90920           |
| 323032 | REHABILITATION HOSPITAL OF SOUTHERN  | RH                  | cash                     | -212193           |
| 324010 | BHC MESILLA VALLEY HOSPITAL LLC      | PH                  | cash                     |  -41916           |
| 324012 | THE PEAK HOSPITAL                    | PH                  | cash                     |  -53418           |
| 324013 | HAVEN BEHAVIORAL SEN CARE OF ALBUQUR | PH                  | cash                     |  -17185           |
| 330211 | CLAXTON HEPBURN MEDICAL CENTER       | STH                 | cash                     |      -5.05648e+06 |
| 330277 | CORNING HOSPITAL                     | STH                 | cash                     |  -13546           |
| 340014 | FORSYTH MEMORIAL HOSPITAL  INC       | STH                 | cash                     |      -1.21745e+06 |
| 340032 | GASTON MEMORIAL HOSPITAL             | STH                 | cash                     | -198492           |
| 340053 | PRESBYTERIAN HOSPITAL                | STH                 | cash                     |      -2.58523e+06 |
| 340087 | MCDOWELL HOSPITAL                    | STH                 | cash                     |    -441           |
| 340109 | SENTARA ALBEMARLE REGL MED CTR LLC   | STH                 | cash                     |      -3.6111e+07  |
| 340116 | FRYE REGIONAL MEDICAL CENTER         | STH                 | cash                     | -242077           |
| 340168 | WILMINGTON TREATMENT CENTER INC      | STH                 | cash                     | -130884           |
| 340187 | DAVIE MEDICAL CENTER                 | STH                 | cash                     | -355607           |
| 341303 | FIRSTHEALTH MONTGOMERY MEMORIAL CAH  | CAH                 | cash                     |  -13831           |
| 341322 | ADVENTHEALTH POLK                    | CAH                 | cash                     |      -1.40576e+06 |
| 342013 | PAM SPECIALTY HOSP. OF ROCKY MOUNT   | LTCH                | cash                     |  -17635           |
| 344007 | OLD VINEYARD                         | PH                  | cash                     |  -72110           |
| 344014 | HOLLY HILLS HOSPITAL                 | PH                  | cash                     | -313095           |
| 344016 | BRYNN MARR HOSPITAL                  | PH                  | cash                     |  -46188           |
| 344030 | STRATEGIC BEHAVIORAL CENTER LELAND   | PH                  | cash                     |  -23647           |
| 351312 | NORTHWOOD DEACONESS HEALTH CENTER    | CAH                 | cash                     | -226807           |
| 351325 | ST. LUKES HOSPITAL                   | CAH                 | cash                     |      -1.11725e+06 |
| 351329 | SANFORD HILLSBORO                    | CAH                 | cash                     |   -1007           |
| 352004 | VIBRA HOSPITAL OF FARGO  LLC         | LTCH                | cash                     | -220590           |
| 352005 | VIBRA HOSPITAL OF CENTRAL DAKOTAS  L | LTCH                | cash                     | -131276           |
| 353026 | PAM REHABILITATION HOSPITAL OF FARGO | RH                  | cash                     |   -5349           |
| 353027 | ALTRU REHABILITATION HOSPITAL        | RH                  | cash                     |      -1.71651e+06 |
| 354004 | PRAIRIE ST. JOHNS                    | PH                  | cash                     |  -84096           |
| 360027 | AKRON GENERAL MEDICAL CENTER         | STH                 | cash                     |  -14849           |
| 360048 | UNIV OF TOLEDO MEDL CENTER           | STH                 | cash                     |      -4.85664e+07 |
| 360064 | MERCY HEALTH YOUNGSTOWN  LLC         | STH                 | cash                     | -319758           |
| 360070 | CCF MERCY MEDICAL CENTER             | STH                 | cash                     | -968551           |
| 360085 | THE OHIO STATE UNIVERSITY HOSPITAL   | STH                 | cash                     |      -2.68427e+09 |
| 360086 | COMMUNITY MERCY HEALTH PARTNERS      | STH                 | cash                     |      -7.39068e+07 |
| 360137 | UH CLEVELAND MEDICAL CENTER          | STH                 | cash                     | -896000           |
| 360172 | MERCY HEALTH-REGIONAL MEDICAL CENTER | STH                 | cash                     |      -2.63438e+08 |
| 360270 | MERCY HEALTH - DEFIANCE HOSPITAL LLC | STH                 | cash                     |      -1.39998e+06 |
| 361310 | MERCY HEALTH-WILLARD HOSPITAL  LLC   | CAH                 | cash                     |  -28324           |
| 363034 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -3.43552e+06 |
| 363302 | RAINBOW BABIES & CHILDRENS HOSPITAL  | CH                  | cash                     | -896000           |
| 364029 | LAURELWOOD HOSPITAL                  | PH                  | cash                     |  -80657           |
| 364036 | ARROWHEAD HOSPITAL                   | PH                  | cash                     |  -12673           |
| 364038 | BELMONT PINES                        | PH                  | cash                     |  -60315           |
| 364041 | OHIO HOSPITAL FOR PSYCHIATRY         | PH                  | cash                     | -195196           |
| 364047 | RIDGEVIEW HOSPITAL                   | PH                  | cash                     |  -26895           |
| 364054 | GBH - GENEVA                         | PH                  | cash                     |  -49071           |
| 364056 | ASSURANCE HEALTH CINCINNATI          | PH                  | cash                     |   -4737           |
| 364058 | SUN BEHAVIORAL COLUMBUS              | PH                  | cash                     |  -50985           |
| 364059 | ASSURANCE HEALTH HUDSON              | PH                  | cash                     |   -4077           |
| 364060 | GBH - YOUNGSTOWN                     | PH                  | cash                     | -103098           |
| 364065 | GLENWOOD BEHAVIORAL HEALTH HOSPITAL  | PH                  | cash                     |   -8167           |
| 364066 | ASSURANCE HEALTH TOLEDO              | PH                  | cash                     |   -1304           |
| 370001 | HILLCREST MEDICAL CENTER             | STH                 | cash                     | -120532           |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | cash                     |      -1.59004e+06 |
| 370004 | INTEGRIS MIAMI HOSPITAL              | STH                 | cash                     |      -3.76109e+07 |
| 370016 | INTEGRIS HEALTH ENID HOSPITAL        | STH                 | cash                     |      -1.46285e+06 |
| 370026 | ST MARYS REGL MEDICAL CENTER         | STH                 | cash                     | -690454           |
| 370113 | INTEGRIS GROVE  HOSPITAL             | STH                 | cash                     |      -1.73733e+07 |
| 370178 | ADAIR COUNTY  HEALTH CENTER          | STH                 | cash                     |      -2.41411e+07 |
| 370183 | HILLCREST HOSPITAL HENRYETTA         | STH                 | cash                     |   -5593           |
| 370192 | NORTHWEST SURGICAL HOSPITAL          | STH                 | cash                     | -164069           |
| 370201 | SURGICAL HOSPITAL OF OKLAHOMA        | STH                 | cash                     | -281839           |
| 370203 | COMMUNITY HOSPITAL                   | STH                 | cash                     |      -1.04064e+06 |
| 370228 | BAILEY MEDICAL CENTER                | STH                 | cash                     |  -37175           |
| 372005 | OKC-AMG SPECIALTY HOSPITAL           | LTCH                | cash                     |  -76367           |
| 372012 | INSPIRE SPECIALTY HOSPITAL - MW CITY | LTCH                | cash                     | -440596           |
| 372018 | POST ACUTE MEDICAL TULSA             | LTCH                | cash                     |  -23034           |
| 373035 | PAM REHAB HOSPITAL OF TULSA          | RH                  | cash                     |  -19733           |
| 374006 | CARL ALBERT COMMUNITY MENTAL HEALTH  | PH                  | cash                     |      -1.33279e+06 |
| 374008 | JIM TALIAFERRO COMM MENTAL HLTH CNTR | PH                  | cash                     |      -1.07823e+06 |
| 374016 | ROLLING HILLS HOSPITAL               | PH                  | cash                     | -358848           |
| 374023 | CEDAR RIDGE HOSPITAL                 | PH                  | cash                     |  -75679           |
| 374026 | TULSA CENTER FOR BEHAVIORAL HEALTH   | PH                  | cash                     | -604367           |
| 380017 | LEGACY GOOD SAMARITAN HOSPITAL       | STH                 | cash                     |  -13116           |
| 380020 | MCKENZIE-WILLAMETTE HOSPITAL         | STH                 | cash                     |      -2.1223e+06  |
| 380029 | SILVERTON HOSPITAL                   | STH                 | cash                     |  -32643           |
| 380060 | ADVENTIST MEDICAL CENTER-PORTLAND    | STH                 | cash                     | -361775           |
| 384008 | OREGON STATE HOSPITAL                | PH                  | cash                     |      -5.06928e+06 |
| 390036 | HERITAGE VALLEY BEAVER               | STH                 | cash                     |      -1.52843e+08 |
| 390062 | NASON HOSPITAL                       | STH                 | cash                     |  -26029           |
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
| 391318 | UPMC KANE                            | CAH                 | cash                     | -273955           |
| 392025 | POST ACUTE MEDICAL AT NANTICOKE      | LTCH                | cash                     |   -7905           |
| 392027 | KINDRED HOSPITAL PHILADELPHIA        | LTCH                | cash                     |  -16658           |
| 393035 | GOOD SHEPHERD REHABILITATION HOSPITA | RH                  | cash                     |  -22922           |
| 394008 | FRIENDS BEHAVIORAL HEALTH SYSTEM     | PH                  | cash                     | -207375           |
| 394023 | BELMONT BEHAVIORAL HEALTHCARE        | PH                  | cash                     | -233519           |
| 394027 | FAIRMOUNT HOSPITAL                   | PH                  | cash                     | -142061           |
| 394034 | THE HORSHAM CLINIC                   | PH                  | cash                     | -226311           |
| 394040 | THE MEADOWS HOSPITAL                 | PH                  | cash                     |  -58863           |
| 394043 | CLARION PSYCHIATRIC HOSPITAL         | PH                  | cash                     | -282947           |
| 394049 | BROOKE GLEN BEHAVIORAL HOSPITAL      | PH                  | cash                     | -110354           |
| 394050 | ROXBURY PSYCHIATRIC HOSPITAL         | PH                  | cash                     | -112907           |
| 394053 | HAVEN BEHAVIORAL HOSP- PHILADELPHIA  | PH                  | cash                     |    -569           |
| 394055 | LANCASTER BEHAVIORAL HEALTH HOSPITAL | PH                  | cash                     |    -522           |
| 394058 | BERWICK HOSPITAL CENTER              | PH                  | cash                     | -230529           |
| 394059 | GEISINGER BEHAVIORAL HEALTH CTR NE   | PH                  | cash                     | -367767           |
| 400032 | BAYAMON MEDICAL CENTER               | STH                 | cash                     | -102312           |
| 400126 | HOSP. METROPOLITANO DE SAN GERMAN    | STH                 | cash                     | -504726           |
| 400135 | CENTRO COMPRENSIVO DE CANCER         | STH                 | cash                     |      -1.12408e+06 |
| 404007 | HOSPITAL PSIQUIATRICO CABO ROJO      | PH                  | cash                     |  -17134           |
| 413026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -6.43141e+06 |
| 414000 | BUTLER HOSPITAL                      | PH                  | cash                     |      -8.69562e+06 |
| 420018 | PRISMA HEALTH RICHLAND HOSPITAL      | STH                 | cash                     |  -38363           |
| 420019 | MUSC HEALTH CHESTER MEDICAL CENTER   | STH                 | cash                     |      -5.4097e+06  |
| 420023 | ST. FRANCIS HOSPITAL INC             | STH                 | cash                     |      -1.04092e+08 |
| 420082 | AIKEN REGIONAL MEDICAL CENTER        | STH                 | cash                     |      -1.57053e+06 |
| 420098 | WACCAMAW COMMUNITY HOSPITAL          | STH                 | cash                     |   -2638           |
| 423030 | GREENWOOD REGIONAL REHABILITATION HO | RH                  | cash                     | -448067           |
| 423036 | LEXINGTON REGIONAL REHABILITATION HO | RH                  | cash                     |  -56529           |
| 423037 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -1.19656e+06 |
| 424002 | LIGHTHOUSE CARE CENTER OF CONWAY     | PH                  | cash                     | -176445           |
| 424006 | PALMETTO LOW COUNTRY BHD             | PH                  | cash                     |  -84334           |
| 424010 | CAROLINA CENTER                      | PH                  | cash                     |  -24943           |
| 424014 | REBOUND BEHAVIORAL HEALTH            | PH                  | cash                     |  -86937           |
| 430012 | AVERA SACRED HEART HOSPITAL          | STH                 | cash                     |  -84754           |
| 430014 | AVERA ST. LUKES                      | STH                 | cash                     | -528479           |
| 430015 | AVERA ST MARYS                       | STH                 | cash                     | -233596           |
| 431340 | AVERA QUEEN OF PEACE                 | CAH                 | cash                     | -290386           |
| 432003 | REHAB & CRITICAL CARE HOSPITAL OF BL | LTCH                | cash                     | -845009           |
| 433027 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     | -995646           |
| 440009 | CUMBERLAND MEDICAL CENTER            | STH                 | cash                     | -208399           |
| 440030 | MORRISTOWN-HAMBLEN HOSPITAL          | STH                 | cash                     | -578483           |
| 440031 | ROANE COUNTY MEDICAL CENTER          | STH                 | cash                     | -121986           |
| 440033 | LAFOLLETTE MEDICAL CENTER            | STH                 | cash                     |  -28659           |
| 440034 | METHODIST MEDICAL CENTER             | STH                 | cash                     |      -1.51588e+06 |
| 440049 | METHODIST H/C MEMPHIS HOSPT.         | STH                 | cash                     |      -1.95416e+08 |
| 440063 | JOHNSON CITY MEDICAL CENTER          | STH                 | cash                     |  -25854           |
| 440081 | COVENANT HEALTH LECONTE              | STH                 | cash                     | -473918           |
| 440091 | MEMORIAL HEALTH CARE SYSTEM INC.     | STH                 | cash                     |      -1.38641e+08 |
| 440110 | FORT LOUDOUN MEDICAL CENTER          | STH                 | cash                     | -397793           |
| 440125 | FORT SANDERS REGIONAL MEDICAL CENTER | STH                 | cash                     |      -3.12002e+06 |
| 440173 | PARKWEST MEDICAL CENTER              | STH                 | cash                     |      -3.534e+06   |
| 443032 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -1.24957e+07 |
| 443039 | PATRICIA NEAL REHABILITATION HOSPITA | RH                  | cash                     |      -3.89771e+06 |
| 444004 | LAKESIDE HOSPITAL                    | PH                  | cash                     | -236711           |
| 444005 | BEHAVORIAL HEALTHCARE CENTERS        | PH                  | cash                     |   -4440           |
| 444007 | ROLLING HILLS HOSPITAL               | PH                  | cash                     | -299883           |
| 444019 | BEHAVIORAL HEALTHCARE CENTERS  LLC   | PH                  | cash                     |  -22627           |
| 444021 | BEHAVORIAL HEALTH CENTERS            | PH                  | cash                     |  -10831           |
| 444024 | BEHAVIORAL HEALTH CENTERS            | PH                  | cash                     |  -21728           |
| 444027 | CREEKSIDE BEHAVIORAL HEALTH          | PH                  | cash                     |  -30388           |
| 444034 | DELTA SPECIALTY HOSPITAL             | PH                  | cash                     | -146116           |
| 450011 | ST. JOSEPH REGIONAL HEALTH CENTER    | STH                 | cash                     |      -3.87753e+07 |
| 450040 | COVENANT MEDICAL CENTER              | STH                 | cash                     |      -1.30747e+08 |
| 450051 | METHODIST DALLAS MEDICAL CENTER      | STH                 | cash                     |      -4.13281e+08 |
| 450092 | FORT DUNCAN MEDICAL CENTER           | STH                 | cash                     |      -1.21482e+06 |
| 450107 | LAS PALMAS MEDICAL CENTER            | STH                 | cash                     |    -450           |
| 450119 | SOUTH TEXAS HEALTH SYSTEM            | STH                 | cash                     |      -7.05237e+06 |
| 450200 | WADLEY REGIONAL MEDICAL CENTER       | STH                 | cash                     |   -6091           |
| 450203 | MEDICAL CITY WEATHERFORD             | STH                 | cash                     |   -3139           |
| 450209 | NORTHWEST TEXAS HOSPITAL             | STH                 | cash                     | -371440           |
| 450222 | CONROE REGIONAL MEDICAL CENTER       | STH                 | cash                     |   -8532           |
| 450292 | TEXAS HEALTH KAUFMAN                 | STH                 | cash                     |    -319           |
| 450324 | TEXOMA MEDICAL CENTER                | STH                 | cash                     | -762522           |
| 450351 | TEXAS HEALTH HARRIS METHODIST STEPHE | STH                 | cash                     |   -9699           |
| 450388 | METHODIST HOSPITAL                   | STH                 | cash                     |  -41467           |
| 450395 | CHI ST LUKES HEALTH MEM LIVINGSTON   | STH                 | cash                     |      -2.72623e+06 |
| 450431 | ST DAVIDS MEDICAL CENTER             | STH                 | cash                     |  -19742           |
| 450447 | NAVARRO REGIONAL HOSPITAL            | STH                 | cash                     |   -7444           |
| 450537 | METHODIST RICHARDSON MEDICAL CENTER  | STH                 | cash                     |      -3.13088e+08 |
| 450634 | MEDICAL CITY DENTON                  | STH                 | cash                     |  -17477           |
| 450643 | DOCTORS HOSPITAL OF LAREDO           | STH                 | cash                     |      -1.1767e+06  |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | cash                     | -549206           |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | cash                     |      -2.17818e+06 |
| 450659 | HOUSTON HEALTHCARE MEDICAL CENTER    | STH                 | cash                     |   -1474           |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | cash                     |      -3.02924e+06 |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | cash                     |      -7.09782e+06 |
| 450670 | HCA HOUSTON HEALTHCARE TOMBALL       | STH                 | cash                     |  -19004           |
| 450723 | METHODIST CHARLTON MEDICAL CENTER    | STH                 | cash                     |      -2.80483e+08 |
| 450775 | HCA HOUSTON HEALTHCARE KINGWOOD      | STH                 | cash                     |  -46536           |
| 450822 | MEDICAL CITY LAS COLINAS             | STH                 | cash                     |      -3.47362e+06 |
| 450825 | CORNERSTONE REGIONAL HOSPITAL        | STH                 | cash                     | -791560           |
| 450834 | THE PHYSICIAN CENTRE                 | STH                 | cash                     | -157873           |
| 451319 | CHRISTUS MFH - JACKSONVILLE          | CAH                 | cash                     |  -46612           |
| 451378 | BIG BEND REGIONAL MED CTR            | CAH                 | cash                     | -117126           |
| 452023 | KINDRED HOSPITAL HOUSTON             | LTCH                | cash                     |   -2737           |
| 452028 | KINDRED HOSPITAL TARRANT COUNTY      | LTCH                | cash                     |  -46464           |
| 452038 | TEXAS NEURO REHAB CENTER             | LTCH                | cash                     | -163810           |
| 452046 | HOUSTON HEALTHCARE SPECIALTY HOSP.   | LTCH                | cash                     |      -7.788e+06   |
| 452062 | WARM SPRINGS SPECIALITY HOSPITAL     | LTCH                | cash                     |   -3966           |
| 452068 | HIGHCREST HOSPITAL OF WICHITA FALLS  | LTCH                | cash                     | -312867           |
| 452073 | KINDRED HOSPITAL SAN ANTONIO CENTRAL | LTCH                | cash                     |   -7767           |
| 452080 | KINDRED HOSPITAL SUGAR LAND          | LTCH                | cash                     |   -3642           |
| 452094 | VICTORIA WARM SPRINGS SPECIALTY HOSP | LTCH                | cash                     |   -2479           |
| 452096 | LAREDO SPECIALTY HOSPITAL            | LTCH                | cash                     |  -10693           |
| 452097 | VIBRA SPECIALTY HOSP DALLAS          | LTCH                | cash                     |  -44032           |
| 452102 | COVENANT SPECIALTY HOSPITAL          | LTCH                | cash                     | -117256           |
| 453031 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -2.05454e+06 |
| 453035 | SA WARM SPRINGS REHAB HOSP           | RH                  | cash                     | -152252           |
| 453048 | PAM SQUARED AT BEAUMONT              | RH                  | cash                     |  -17411           |
| 453059 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -1.85434e+06 |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | cash                     |   -6861           |
| 453309 | HEALTHBRIDGE CHILDRENS HOSPITAL      | CH                  | cash                     |  -73979           |
| 453317 | COOK CHILDRENS MEDICAL CENTER PROSPE | CH                  | cash                     |      -3.27883e+08 |
| 454000 | BIG SPRING STATE HOSPITAL            | PH                  | cash                     |      -3.28698e+08 |
| 454006 | TERRELL STATE HOSPITAL               | PH                  | cash                     |      -5.62775e+08 |
| 454008 | NTSH - WITCHITA FALLS & VERNON       | PH                  | cash                     |      -1.10102e+09 |
| 454009 | RUSK STATE HOSPITAL                  | PH                  | cash                     |      -5.59742e+08 |
| 454011 | SAN ANTONIO STATE HOSPITAL           | PH                  | cash                     |      -5.71005e+08 |
| 454012 | MILLWOOD HOSPITAL                    | PH                  | cash                     |  -93530           |
| 454018 | RED RIVER HOSPITAL                   | PH                  | cash                     |  -69665           |
| 454060 | LAUREL RIDGE HOSPITAL                | PH                  | cash                     | -661953           |
| 454064 | RIVER CREST HOSPITAL                 | PH                  | cash                     | -175658           |
| 454084 | AUSTIN STATE HOSPITAL                | PH                  | cash                     |      -5.68054e+08 |
| 454088 | RIO GRANDE STATE CENTER              | PH                  | cash                     |      -1.69221e+08 |
| 454100 | EL PASO PSYCHIATRIC CENTER           | PH                  | cash                     |      -1.61443e+08 |
| 454103 | KINGWOOD PINES HOSPITAL              | PH                  | cash                     |  -96872           |
| 454104 | UBH DENTON HOSPITAL                  | PH                  | cash                     |  -29889           |
| 454107 | BEAHVIORAL HOSPITAL OF BELLAIRE      | PH                  | cash                     | -176076           |
| 454108 | CYPRESS CREEK HOSPITAL               | PH                  | cash                     | -107240           |
| 454114 | CEDAR CREST HOSPITAL                 | PH                  | cash                     |  -52821           |
| 454121 | AUSTIN OAKS HOSPITAL                 | PH                  | cash                     |  -18345           |
| 454122 | OCEANS BEHAVIORAL HOSPITAL OF ABILEN | PH                  | cash                     |  -16192           |
| 454126 | DALLAS BEHAVIORAL HEALTHCARE         | PH                  | cash                     | -111301           |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | cash                     |    -260           |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | cash                     |  -21545           |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | cash                     |   -6208           |
| 454139 | SUN BEHAVIORAL HOUSTON               | PH                  | cash                     |  -70916           |
| 454141 | PALMS BEHAVIORAL HEALTH              | PH                  | cash                     |  -53398           |
| 454146 | RIO VISTA BEHAVIORAL HEALTH          | PH                  | cash                     |  -82420           |
| 454148 | PERIMETER HOSPITAL OF ARLINGTON      | PH                  | cash                     |  -27931           |
| 454149 | PERIMETER BEHAVIORAL HOSPITAL OF DAL | PH                  | cash                     |  -19606           |
| 454151 | MEDICAL BEHAVIORAL HOSPITAL OF CLEAR | PH                  | cash                     |  -66053           |
| 454152 | CANYON CREEK HOSPITAL                | PH                  | cash                     |  -59984           |
| 454158 | VOYAGES OF CONROE BH                 | PH                  | cash                     |  -12830           |
| 460014 | MOUNTAIN WEST MEDICAL CENTER         | STH                 | cash                     | -527401           |
| 463025 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -5.7588e+06  |
| 464014 | ASPEN GROVE BEHAVIORAL HOSPITAL      | PH                  | cash                     | -681972           |
| 464015 | HIGHLAND RIDGE HOSPITAL              | PH                  | cash                     |  -86655           |
| 480002 | GOV. JUAN F. LUIS HOSPITAL           | STH                 | cash                     |      -4.80036e+06 |
| 490009 | UNIVERSITY OF VIRGINIA MEDICAL CENTE | STH                 | cash                     |      -2.0583e+07  |
| 490013 | HALIFAX REGIONAL HOSPITAL            | STH                 | cash                     | -139000           |
| 490017 | MARYVIEW HOSPITAL LLC DBA BON SECOUR | STH                 | cash                     | -123218           |
| 490021 | CENTRA HEALTH                        | STH                 | cash                     |      -6.10832e+06 |
| 490037 | SHORE MEMORIAL HOSPITAL              | STH                 | cash                     |   -3617           |
| 490063 | INOVA FAIRFAX HOSPITAL               | STH                 | cash                     | -202931           |
| 490069 | BON SECOURS MEMORIAL REGIONAL MEDICA | STH                 | cash                     | -911315           |
| 490092 | BON SECOURS MERCY HEALTH FRANKLIN LL | STH                 | cash                     | -112960           |
| 490094 | BON SECOURS RICHMOND COMMUNITY HOSPI | STH                 | cash                     |      -2.30816e+06 |
| 490107 | RESTON HOSPITAL                      | STH                 | cash                     |  -28257           |
| 490111 | WYTHE COUNTY COMMUNITY HOSPITAL      | STH                 | cash                     |   -1114           |
| 490118 | HENRICO DOCTORS HOSPITAL             | STH                 | cash                     |   -5378           |
| 490144 | UVA HEALTH HAYMARKET MEDICAL CENTER  | STH                 | cash                     |  -17624           |
| 490145 | STONESPRINGS HOSPITAL CENTER         | STH                 | cash                     |   -2323           |
| 494022 | POPLAR SPRINGS HOSPITAL              | PH                  | cash                     | -212475           |
| 494025 | VIRGINIA BEACH PSYCHIATRIC CENTER    | PH                  | cash                     | -199582           |
| 500015 | MULTICARE AUBURN MEDICAL CENTER      | STH                 | cash                     |      -3.21324e+08 |
| 500037 | TOPPENISH COMMUNITY HOSPITAL         | STH                 | cash                     |   -7162           |
| 500044 | DEACONESS MEDICAL CENTER             | STH                 | cash                     |      -7.71603e+08 |
| 500079 | GOOD SAMARITAN HOSPITAL              | STH                 | cash                     |      -8.35245e+08 |
| 500108 | ST JOSEPH MEDICAL CENTER             | STH                 | cash                     |      -4.66845e+08 |
| 500119 | VALLEY HOSPITAL & MEDICAL CENTER     | STH                 | cash                     |      -2.72092e+08 |
| 500129 | TACOMA GENERAL ALLENMORE HOSPITAL    | STH                 | cash                     |      -1.9489e+09  |
| 500139 | CAPITAL MEDICAL CENTER               | STH                 | cash                     |      -2.24494e+08 |
| 500141 | ST FRANCIS HOSPITAL                  | STH                 | cash                     |   -2767           |
| 500150 | LEGACY SALMON CREEK HOSPITAL         | STH                 | cash                     |   -5794           |
| 500154 | MULTICARE COVINGTON MEDICAL CENTER   | STH                 | cash                     |      -1.25757e+08 |
| 503301 | MARY BRIDGE CHILDRENS HOSP & HLT CT  | CH                  | cash                     |      -8.20585e+08 |
| 504002 | BHC FAIRFAX HOSPITAL                 | PH                  | cash                     |      -1.73053e+06 |
| 504009 | NAVOS                                | PH                  | cash                     |      -2.97069e+07 |
| 510062 | BECKLEY ARH                          | STH                 | cash                     |   -1583           |
| 511317 | PLATEAU MEDICAL CENTER               | CAH                 | cash                     |      -3.43425e+06 |
| 512003 | CORNERSTONE SPECIALTY HUNTINGTON     | LTCH                | cash                     |   -1739           |
| 514001 | HIGHLAND HOSPITAL                    | PH                  | cash                     |  -68533           |
| 514008 | RIVER PARK HOSPITAL                  | PH                  | cash                     | -135538           |
| 520057 | ST. CLARE HOSPITAL                   | STH                 | cash                     | -300059           |
| 520107 | HOLY FAMILY MEMORIAL INC             | STH                 | cash                     |  -41681           |
| 521300 | ASPIRUS EAGLE RIVER HOSPITAL         | CAH                 | cash                     |     -22           |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | cash                     | -107432           |
| 521353 | CUMBERLAND MEMORIAL HOSPITAL         | CAH                 | cash                     | -169079           |
| 523033 | ENCOMPASS HEALTH REHABILITATION OF F | RH                  | cash                     |      -4.23381e+06 |
| 523034 | PAM HEALTH REHAB HOSPITAL OF WAUSAU  | RH                  | cash                     |   -6090           |
| 524000 | AURORA PSYCHIATRIC HOSPITAL          | PH                  | cash                     |      -1.63868e+07 |
| 524041 | WILLOW CREEK BEHAVIORAL HEALTH       | PH                  | cash                     | -282969           |
| 524042 | MIRAMOUNT BEHAVIORAL HEALTH          | PH                  | cash                     |  -49433           |
| 524043 | GRANITE HILLS HOSPITAL               | PH                  | cash                     | -234110           |
| 524045 | SHOREWOOD BEHAVIORAL HEALTH          | PH                  | cash                     |  -18831           |
| 530006 | MEM. HOSPITAL OF SHERIDAN CTY.       | STH                 | cash                     |  -88932           |
| 530032 | EVANSTON REGIONAL                    | STH                 | cash                     | -220520           |
| 530037 | NORTH PLATTE VALLEY MEDICAL CENTER   | STH                 | cash                     |      -3.15052e+06 |
| 531317 | NORTH PLATTE VALLEY MEDICAL CENTER   | CAH                 | cash                     |      -9.24628e+06 |
| 531319 | EVANSTON REGIONAL                    | CAH                 | cash                     | -623813           |
| 533027 | ELKHORN VALLEY REHABILITATION HOSPIT | RH                  | cash                     |  -71296           |
| 534004 | WYOMING BEHAVIORAL INSTITUTE         | PH                  | cash                     | -121697           |
| 670023 | METHODIST MANSFIELD MEDICAL CENTER   | STH                 | cash                     |      -2.55541e+08 |
| 670080 | SETON MEDICAL CENTER HARKER HEIGHTS  | STH                 | cash                     | -967019           |
| 670102 | AD HOSPITAL EAST LLC                 | STH                 | cash                     | -807106           |
| 670103 | MEDICAL CITY ALLIANCE                | STH                 | cash                     |  -20306           |
| 670125 | TEXAS CENTER FOR INFECTIOUS DISEASE  | STH                 | cash                     |      -9.73801e+07 |
| 670132 | METHODIST SOUTHLAKE MEDICAL CENTER   | STH                 | cash                     |      -4.03114e+07 |
| 670300 | METHODIST MIDLOTHIAN MEDICAL CENTER  | STH                 | cash                     |      -6.68709e+07 |
| 670321 | ADHC                                 | STH                 | cash                     | -225252           |
| 670335 | UT HEALTH SAN ANTONIO MULTISPECIALTY | STH                 | cash                     |      -1.47442e+08 |
| 670340 | METHODIST CELINA MEDICAL CENTER      | STH                 | cash                     |      -1.87926e+07 |
| 673025 | POST ACUTE MEDICAL AT ALLEN          | RH                  | cash                     |   -1184           |
| 673045 | MESQUITE REHABILITATION INSTITUTE    | RH                  | cash                     | -158106           |
| 673054 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     | -264188           |
| 673059 | LAREDO REHABILITATION HOSPITAL       | RH                  | cash                     |  -18831           |
| 673061 | BAY AREA REHAB HOSPITAL              | RH                  | cash                     |  -14631           |
| 673067 | PAM REHAB HOSPITAL CORPUS CHRISTI    | RH                  | cash                     |  -31811           |
| 673075 | COBALT REHAB HOSPITAL EL PASO        | RH                  | cash                     |    -292           |
| 673078 | SHANNON REHABILITATION HOSPITAL  AN  | RH                  | cash                     |      -3.93517e+06 |
| 673096 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     | -429774           |
| 713026 | BOGALUSA REHABILITATION HOSPITAL     | RH                  | cash                     | -103724           |
| 743030 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | cash                     |      -5.69765e+06 |
| 010022 | CHEROKEE MEDICAL CENTER              | STH                 | depreciation             | -376334           |
| 033044 | DIGNITY HEALTH EAST VALLEY REHABILIT | RH                  | depreciation             |    -120           |
| 042012 | BAPTIST HEALTH EXTENDED CARE         | LTCH                | depreciation             |    -391           |
| 043033 | CONWAY REGIONAL REHABILITATION HOSPI | RH                  | depreciation             | -298298           |
| 050055 | CPMC - MISSION BERNAL CAMPUS         | STH                 | depreciation             | -748483           |
| 050292 | RIVERSIDE UNIVERSITY HEALTH SYSTEM   | STH                 | depreciation             |      -1.15581e+06 |
| 050352 | BARTON MEMORIAL HOSPITAL             | STH                 | depreciation             |      -2.18046e+06 |
| 050376 | HARBOR-UCLA MEDICAL CENTER           | STH                 | depreciation             |      -2.0327e+06  |
| 050717 | RANCHO LOS AMIGOS NATL.REHAB.CTR.    | STH                 | depreciation             |      -2.93763e+07 |
| 050770 | LLUMC MURRIETA                       | STH                 | depreciation             |      -1.93982e+07 |
| 052046 | KINDRED HOSPITAL PARAMOUNT           | LTCH                | depreciation             |      -1.3975e+06  |
| 053042 | ENCOMPASS HEALTH REHABILITATION OF M | RH                  | depreciation             | -817199           |
| 060071 | DELTA COUNTY MEMORIAL HOSPITAL       | STH                 | depreciation             |  -21653           |
| 064003 | COLORADO MENTAL HEALTH INST-FT LOGAN | PH                  | depreciation             | -617396           |
| 100135 | TALLAHASSEE MEMORIAL HOSPITAL        | STH                 | depreciation             |  -93802           |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | depreciation             |  -95808           |
| 114028 | GA REGIONAL HOSPITAL AT SAVANNAH     | PH                  | depreciation             |      -1.92986e+06 |
| 114029 | EAST CENTRAL REGIONAL HOSPITAL       | PH                  | depreciation             | -723262           |
| 140054 | MACNEAL HOSPITAL                     | STH                 | depreciation             |      -3.05199e+06 |
| 141316 | HOOPESTON COMMUNITY MEMORIAL HOSPITA | CAH                 | depreciation             |    -600           |
| 141355 | RICHLAND MEMORIAL HOSPITAL           | CAH                 | depreciation             |  -15553           |
| 150115 | MEMORIAL HOSP & HEALTH CARE CTR      | STH                 | depreciation             |  -13666           |
| 174020 | COTTONWOOD SPRINGS                   | PH                  | depreciation             | -336360           |
| 190090 | WINN PARISH MEDICAL CENTER           | STH                 | depreciation             | -137156           |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | depreciation             |      -1.06107e+06 |
| 190164 | BYRD REGIONAL HOSPITAL               | STH                 | depreciation             | -120761           |
| 191307 | DEQUINCY MEMORIAL HOSPITAL           | CAH                 | depreciation             |   -5750           |
| 192010 | INTENSIVE SPECIALTY HOSPITAL         | LTCH                | depreciation             |  -77151           |
| 193069 | STERLINGTON CRITICAL ACCESS HOSPITAL | RH                  | depreciation             |   -2099           |
| 194121 | FREEDOM BEHAVIORAL HOSPITAL OF LEESV | PH                  | depreciation             |  -57343           |
| 212002 | WESTERN MARYLAND HOSPITAL CENTER     | LTCH                | depreciation             | -445821           |
| 231311 | DECKERVILLE COMMUNITY HOSPITAL       | CAH                 | depreciation             |    -150           |
| 260074 | MOBERLY REGIONAL MEDICAL CENTER      | STH                 | depreciation             |      -1.78709e+06 |
| 364015 | APPALACHIAN RPH - ATHENS CAMPUS      | PH                  | depreciation             | -187833           |
| 450596 | LAKE GRANBURY MEDICAL CENTER         | STH                 | depreciation             |      -1.99616e+07 |
| 452108 | KINDRED HOSPITAL DALLAS CENTRAL      | LTCH                | depreciation             | -459051           |
| 454119 | CARROLLTON SPRINGS                   | PH                  | depreciation             |      -1           |
| 500139 | CAPITAL MEDICAL CENTER               | STH                 | depreciation             | -567529           |
| 523027 | PROHEALTH REHABILITATION HOSPITAL OF | RH                  | depreciation             | -105538           |
| 670265 | LEGENT ORTHOPEDIC HOSPITAL CARROLLTO | STH                 | depreciation             | -558403           |
| 010006 | NORTH ALABAMA MEDICAL CENTER         | STH                 | interest_a7_allowable    | -355367           |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | interest_a7_allowable    |    -232           |
| 010018 | CALLAHAN EYE FOUNDATION HOSP         | STH                 | interest_a7_allowable    |      -1.08503e+06 |
| 010083 | SOUTH BALDWIN REGIONAL MEDICAL CENTE | STH                 | interest_a7_allowable    |      -1.32932e+07 |
| 010089 | WALKER BAPTIST MEDICAL CENTER        | STH                 | interest_a7_allowable    |  -14906           |
| 013300 | THE CHILDRENS HOSPITAL OF ALABAMA    | CH                  | interest_a7_allowable    |      -7.95167e+06 |
| 020008 | BARTLETT REGIONAL HOSPITAL           | STH                 | interest_a7_allowable    | -318177           |
| 020018 | YK DELTA REGIONAL HOSPITAL           | STH                 | interest_a7_allowable    | -801486           |
| 021301 | PROVIDENCE VALDEZ MEDICAL CENTER     | CAH                 | interest_a7_allowable    |    -377           |
| 021304 | PETERSBURG MEDICAL CENTER            | CAH                 | interest_a7_allowable    |      -1           |
| 021311 | KETCHIKAN MEDICAL CENTER             | CAH                 | interest_a7_allowable    |      -2.47287e+06 |
| 021313 | SOUTH PENINSULA HOSPITAL             | CAH                 | interest_a7_allowable    | -230258           |
| 030012 | YAVAPAI REGIONAL MEDICAL CENTER      | STH                 | interest_a7_allowable    | -946931           |
| 030055 | KINGMAN REGIONAL MEDICAL CENTER      | STH                 | interest_a7_allowable    | -628307           |
| 030122 | BANNER GATEWAY MEDICAL CENTER        | STH                 | interest_a7_allowable    |      -5.97861e+06 |
| 031304 | PAGE HOSPITAL                        | CAH                 | interest_a7_allowable    |    -329           |
| 033039 | COBALT REHAB HOSPITAL SURPRISE       | RH                  | interest_a7_allowable    |     -45           |
| 040007 | ST VINCENT INFIRMARY MEDICAL CENTER  | STH                 | interest_a7_allowable    | -871737           |
| 040011 | CHAMBERS MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |  -16900           |
| 040036 | BAPTIST HEALTH MEDICAL CENTER- NLR   | STH                 | interest_a7_allowable    | -365111           |
| 040114 | BAPTIST HEALTH MEDICAL CENTER - LR   | STH                 | interest_a7_allowable    |  -18639           |
| 041309 | LAWRENCE MEMORIAL HOSPITAL           | CAH                 | interest_a7_allowable    |  -45437           |
| 041324 | ST. VINCENT MORRILTON                | CAH                 | interest_a7_allowable    |   -3998           |
| 041334 | MENA MEDICAL CENTER                  | CAH                 | interest_a7_allowable    | -248827           |
| 050002 | ST ROSE HOSPITAL                     | STH                 | interest_a7_allowable    |   -5108           |
| 050028 | MAD RIVER COMMUNITY HOSPITAL         | STH                 | interest_a7_allowable    |   -6607           |
| 050056 | ANTELOPE VALLEY HOSPITAL             | STH                 | interest_a7_allowable    |      -3.9078e+06  |
| 050057 | KAWEAH DELTA MEDICAL CENTER          | STH                 | interest_a7_allowable    | -190959           |
| 050063 | HOLLYWOOD PRESBYTERIAN MEDICAL CNTR  | STH                 | interest_a7_allowable    | -960442           |
| 050084 | ST. JOSEPHS MEDICAL CENTER           | STH                 | interest_a7_allowable    |      -2.19825e+06 |
| 050093 | ST. AGNES MEDICAL CENTER             | STH                 | interest_a7_allowable    |      -3.28149e+06 |
| 050139 | KFH - DOWNEY                         | STH                 | interest_a7_allowable    |      -1.00423e+06 |
| 050174 | SANTA ROSA MEMORIAL HOSPITAL         | STH                 | interest_a7_allowable    |  -34493           |
| 050335 | ADVENTIST HEALTH SONORA              | STH                 | interest_a7_allowable    |      -1.66247e+06 |
| 050353 | PROVIDENCE LTTL CO MARY MC TORRANCE  | STH                 | interest_a7_allowable    |      -3.846e+06   |
| 050417 | SUTTER COAST HOSPITAL                | STH                 | interest_a7_allowable    |   -5562           |
| 050488 | EDEN MEDICAL CENTER                  | STH                 | interest_a7_allowable    |      -1           |
| 050624 | HENRY MAYO NEWHALL MEMORIAL HOSPITAL | STH                 | interest_a7_allowable    |      -7.90453e+06 |
| 051304 | JOHN C. FREMONT HEALTHCARE DISTRICT  | CAH                 | interest_a7_allowable    |   -3777           |
| 051314 | KERN VALLEY HEALTHCARE DISTRICT      | CAH                 | interest_a7_allowable    |  -15902           |
| 051323 | COLORADO RIVER MEDICAL CENTER        | CAH                 | interest_a7_allowable    | -127947           |
| 053302 | CHILDRENS HOSPITAL LOS ANGELES       | CH                  | interest_a7_allowable    |      -1.41584e+06 |
| 060001 | BANNER NORTH COLORADO MEDICAL CENTER | STH                 | interest_a7_allowable    |      -3.56534e+06 |
| 060012 | ST. MARY - CORWIN HOSPITAL           | STH                 | interest_a7_allowable    | -575360           |
| 060015 | ST. ANTHONY HOSPITAL                 | STH                 | interest_a7_allowable    |      -6.96753e+06 |
| 060064 | ADVENTHEALTH PORTER HOSPITAL         | STH                 | interest_a7_allowable    |   -1111           |
| 060104 | ST. ANTHONY NORTH HOSPITAL           | STH                 | interest_a7_allowable    |  -89209           |
| 060113 | ADVENTHEALTH LITTLETON HOSPITAL      | STH                 | interest_a7_allowable    |  -64778           |
| 060125 | ADVENT HEALTH CASTLE ROCK HOSP       | STH                 | interest_a7_allowable    |   -8471           |
| 060126 | BANNER FORT COLLINS MEDICAL CENTER   | STH                 | interest_a7_allowable    | -458709           |
| 061305 | MELISSA MEMORIAL HOSPITAL            | CAH                 | interest_a7_allowable    |      -1           |
| 061320 | GUNNISON VALLEY HOSPITAL             | CAH                 | interest_a7_allowable    |      -1.27457e+06 |
| 061327 | SOUTHWEST MEMORIAL HOSPITAL          | CAH                 | interest_a7_allowable    | -768210           |
| 061344 | ST. THOMAS MORE HOSPITAL             | CAH                 | interest_a7_allowable    | -478572           |
| 070004 | SHARON HOSPITAL                      | STH                 | interest_a7_allowable    |   -1142           |
| 070016 | ST. MARYS HOSPITAL                   | STH                 | interest_a7_allowable    |  -15190           |
| 070034 | NORWALK HOSPITAL                     | STH                 | interest_a7_allowable    |      -1.13977e+06 |
| 070035 | THE HOSPITAL OF CENTRAL CONNECTICUT  | STH                 | interest_a7_allowable    |   -9000           |
| 072004 | HOSPITAL FOR SPECIAL CARE            | LTCH                | interest_a7_allowable    |      -1           |
| 090001 | GEORGE WASHINGTON UNIV HOSPITAL      | STH                 | interest_a7_allowable    |   -3917           |
| 090012 | CEDAR HILL REGIONAL MEDICAL CENTER   | STH                 | interest_a7_allowable    |    -776           |
| 100006 | ORLANDO HEALTH                       | STH                 | interest_a7_allowable    |      -1.4994e+06  |
| 100007 | ADVENTHEALTH ORLANDO                 | STH                 | interest_a7_allowable    |      -2.63655e+06 |
| 100018 | NAPLES COMMUNITY HOSPITAL            | STH                 | interest_a7_allowable    | -276471           |
| 100035 | MANATEE MEMORIAL HOSPITAL            | STH                 | interest_a7_allowable    |   -2642           |
| 100084 | LEESBURG REGIONAL MEDICAL CENTER INC | STH                 | interest_a7_allowable    | -299728           |
| 100117 | BAPTIST MEDICAL CENTER-BEACHES       | STH                 | interest_a7_allowable    | -654208           |
| 100173 | ADVENTHEALTH TAMPA                   | STH                 | interest_a7_allowable    |      -2.20549e+06 |
| 100204 | HCA FLORIDA NORTH FLORIDA HOSP       | STH                 | interest_a7_allowable    |   -4052           |
| 100275 | WELLINGTON REGL MEDICAL CENTER       | STH                 | interest_a7_allowable    |   -1653           |
| 100290 | THE VILLAGES REGIONAL HOSPITAL       | STH                 | interest_a7_allowable    | -120435           |
| 100299 | LAKEWOOD RANCH MEDICAL CENTER        | STH                 | interest_a7_allowable    |  -64224           |
| 100321 | ASCENSION ST. VINCENTS CLAY COUNTY   | STH                 | interest_a7_allowable    | -140017           |
| 101304 | CALHOUN-LIBERTY HOSPITAL ASSN        | CAH                 | interest_a7_allowable    |  -14274           |
| 101308 | NORTHWEST FLORIDA COMMUNITY HOSPITAL | CAH                 | interest_a7_allowable    |  -54065           |
| 101309 | HENDRY REGIONAL MEDICAL CENTER       | CAH                 | interest_a7_allowable    | -204114           |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | interest_a7_allowable    |  -10375           |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | interest_a7_allowable    |  -16248           |
| 102003 | SSH -ORLANDO                         | LTCH                | interest_a7_allowable    | -102076           |
| 102020 | SSH -TALLAHASSEE  INC.               | LTCH                | interest_a7_allowable    |  -49343           |
| 103067 | UF HEALTH REHAB HOSP JACKSONVILLE    | RH                  | interest_a7_allowable    |    -432           |
| 103301 | NICKLAUS CHILDRENS HOSPITAL          | CH                  | interest_a7_allowable    |      -2.38139e+07 |
| 104018 | LIFESTREAM BEHAVIORAL CENTER         | PH                  | interest_a7_allowable    |      -1.29158e+06 |
| 110034 | AU MEDICAL CENTER  INC               | STH                 | interest_a7_allowable    | -635416           |
| 110046 | PIEDMONT WALTON HOSPITAL             | STH                 | interest_a7_allowable    |      -1           |
| 110089 | COFFEE REGIONAL MEDICAL CENTER       | STH                 | interest_a7_allowable    | -551569           |
| 110109 | EMANUEL MEDICAL CENTER               | STH                 | interest_a7_allowable    |  -30515           |
| 110122 | SOUTH GEORGIA MEDICAL CENTER         | STH                 | interest_a7_allowable    |      -3.35109e+06 |
| 110192 | PIEDMONT EASTSIDE MEDICAL CENTER     | STH                 | interest_a7_allowable    |      -4.42018e+06 |
| 110194 | DONALSONVILLE HOSPITAL               | STH                 | interest_a7_allowable    |  -13940           |
| 113300 | ARTHUR M. BLANK HOSPITAL  INC.       | CH                  | interest_a7_allowable    |      -2           |
| 113301 | SCOTTISH RITE CHILDRENS MEDICAL CTR  | CH                  | interest_a7_allowable    |      -2           |
| 114012 | RIDGEVIEW INSTITUTE SMYRNA           | PH                  | interest_a7_allowable    |  -24994           |
| 121301 | KAU HOSPITAL                         | CAH                 | interest_a7_allowable    |   -5402           |
| 121307 | HALE HOOLA HAMAKUA                   | CAH                 | interest_a7_allowable    |   -4060           |
| 131316 | BEAR LAKE MEMORIAL HOSPITAL          | CAH                 | interest_a7_allowable    | -350925           |
| 140015 | BLESSING HOSPITAL                    | STH                 | interest_a7_allowable    |  -26369           |
| 140080 | SAINT FRANCIS HOSPITAL               | STH                 | interest_a7_allowable    |  -48955           |
| 140101 | MORRIS HOSPITAL                      | STH                 | interest_a7_allowable    | -276936           |
| 140120 | PEKIN MEMORIAL HOSPITAL              | STH                 | interest_a7_allowable    |   -3587           |
| 140122 | UCM ADVENTHEALTH HINSDALE            | STH                 | interest_a7_allowable    | -321037           |
| 140125 | GATEWAY REGIONAL                     | STH                 | interest_a7_allowable    |   -3857           |
| 140166 | ST MARYS HOSPITAL                    | STH                 | interest_a7_allowable    |   -1886           |
| 140187 | ST. ELIZABETH HOSPITAL               | STH                 | interest_a7_allowable    | -341501           |
| 140191 | INGALLS MEMORIAL HOSPITAL            | STH                 | interest_a7_allowable    | -579133           |
| 140211 | DELNOR-COMMUNITY HOSPITAL            | STH                 | interest_a7_allowable    | -116329           |
| 141301 | KIRBY HOSPITAL                       | CAH                 | interest_a7_allowable    |      -1.18638e+06 |
| 143027 | MARIANJOY REHAB HOSPITAL & CLINIC    | RH                  | interest_a7_allowable    |   -8099           |
| 150001 | JOHNSON MEMORIAL HOSPITAL            | STH                 | interest_a7_allowable    |  -94693           |
| 150002 | METHODIST HOSPITALS  INC             | STH                 | interest_a7_allowable    |  -67726           |
| 150006 | LAPORTE HOSPITAL                     | STH                 | interest_a7_allowable    |      -2.3773e+07  |
| 150011 | MARION GENERAL HOSPITAL              | STH                 | interest_a7_allowable    | -568289           |
| 150026 | GOSHEN HOSPITAL                      | STH                 | interest_a7_allowable    |      -1.94735e+06 |
| 150030 | HENRY COUNTY MEMORIAL HOSPITAL       | STH                 | interest_a7_allowable    | -270359           |
| 150051 | IU HEALTH BLOOMINGTON HOSPITAL       | STH                 | interest_a7_allowable    |      -2.1728e+07  |
| 150059 | RIVERVIEW HOSPITAL                   | STH                 | interest_a7_allowable    |   -8222           |
| 150072 | MEMORIAL HOSPITAL LOGANSPORT         | STH                 | interest_a7_allowable    |    -750           |
| 150072 | PARKVIEW LOGANSPORT                  | STH                 | interest_a7_allowable    |   -9901           |
| 150086 | ST ELIZABETH DEARBORN                | STH                 | interest_a7_allowable    |     -10           |
| 150089 | BALL MEMORIAL HOSPITAL               | STH                 | interest_a7_allowable    |      -1.96741e+07 |
| 150090 | FRANCISCAN HEALTH - DYER             | STH                 | interest_a7_allowable    |  -38289           |
| 150097 | MAJOR HOSPITAL                       | STH                 | interest_a7_allowable    |      -4.36166e+06 |
| 150102 | STARKE MEMORIAL HOSPITAL             | STH                 | interest_a7_allowable    |      -1.20259e+06 |
| 150104 | WITHAM MEMORIAL HOSPITAL             | STH                 | interest_a7_allowable    |  -16062           |
| 150112 | COLUMBUS REGIONAL HOSPITAL           | STH                 | interest_a7_allowable    |      -1.89351e+06 |
| 150158 | IU HEALTH WEST HOSPITAL              | STH                 | interest_a7_allowable    |      -2.55111e+07 |
| 150172 | PHYSICIANS MEDICAL CENTER            | STH                 | interest_a7_allowable    |  -52224           |
| 151300 | COMMUNITY HOSPITAL OF BREMEN  INC.   | CAH                 | interest_a7_allowable    | -104865           |
| 151304 | RUSH MEMORIAL HOSPITAL               | CAH                 | interest_a7_allowable    |  -23927           |
| 154031 | OAKLAWN PSYCHIATRIC CENTER  INC.     | PH                  | interest_a7_allowable    | -527391           |
| 154067 | HENDRICKS BEHAVIORAL HOSPITAL        | PH                  | interest_a7_allowable    |   -1024           |
| 160030 | MARY GREELEY MEDICAL CENTER          | STH                 | interest_a7_allowable    |      -1.87627e+06 |
| 161326 | MADISON COUNTY MEMORIAL HOSPITAL     | CAH                 | interest_a7_allowable    |  -13849           |
| 161332 | MANNING REGIONAL HEALTHCARE CENTER   | CAH                 | interest_a7_allowable    | -265160           |
| 161333 | STORY COUNTY HOSPITAL                | CAH                 | interest_a7_allowable    | -346853           |
| 161341 | LUCAS COUNTY HEALTH CENTER           | CAH                 | interest_a7_allowable    |  -99226           |
| 161345 | OSCEOLA REGIONAL HEALTH CENTER       | CAH                 | interest_a7_allowable    |      -1           |
| 161347 | FLOYD COUNTY HOSPITAL                | CAH                 | interest_a7_allowable    |    -148           |
| 161350 | STEWART MEMORIAL HOSPITAL            | CAH                 | interest_a7_allowable    |   -4938           |
| 161361 | VAN DIEST MEDICAL CENTER             | CAH                 | interest_a7_allowable    |  -17217           |
| 161372 | BOONE COUNTY HOSPITAL                | CAH                 | interest_a7_allowable    | -316608           |
| 170023 | ST. CATHERINE - GARDEN CITY          | STH                 | interest_a7_allowable    | -292138           |
| 170146 | PROVIDENCE MEDICAL CENTER            | STH                 | interest_a7_allowable    |  -12829           |
| 171369 | HODGEMAN COUNTY HEALTH CENTER        | CAH                 | interest_a7_allowable    |   -2385           |
| 171371 | CLAY COUNTY MEDICAL CENTER           | CAH                 | interest_a7_allowable    |   -2272           |
| 174022 | OSAWATOMIE STATE HOSPITAL            | PH                  | interest_a7_allowable    |   -1666           |
| 180027 | MURRAY CALLOWAY COUNTY HOSPITAL      | STH                 | interest_a7_allowable    |  -60538           |
| 180078 | PAINTSVILLE ARH HOSPITAL             | STH                 | interest_a7_allowable    |    -638           |
| 180080 | BAPTIST HEALTH CORBIN                | STH                 | interest_a7_allowable    |      -5           |
| 180087 | TAYLOR REGIONAL HOSPITAL             | STH                 | interest_a7_allowable    |  -59709           |
| 180102 | MERCY HEALTH-LOURDES HOSPITAL LLC    | STH                 | interest_a7_allowable    | -573585           |
| 180104 | BAPTIST HEALTH PADUCAH               | STH                 | interest_a7_allowable    |  -24519           |
| 181306 | DEACONESS UNION COUNTY HOSPITAL      | CAH                 | interest_a7_allowable    |    -140           |
| 181319 | BRECKINRIDGE HEALTH  INC             | CAH                 | interest_a7_allowable    |  -28286           |
| 181323 | OHIO COUNTY HOSPITAL                 | CAH                 | interest_a7_allowable    | -186806           |
| 181330 | RUSSELL COUNTY HOSPITAL              | CAH                 | interest_a7_allowable    |      -1           |
| 190008 | TERREBONNE GENERAL HEALTH SYSTEM     | STH                 | interest_a7_allowable    | -635408           |
| 190039 | WEST JEFFERSON MEDICAL CENTER        | STH                 | interest_a7_allowable    |  -55798           |
| 190040 | SLIDELL MEMORIAL HOSPITAL            | STH                 | interest_a7_allowable    | -584585           |
| 190041 | CHRISTUS SHREVEPORT-BOSSIER HEALTH S | STH                 | interest_a7_allowable    |   -8616           |
| 190088 | SPRINGHILL MEDICAL CENTER            | STH                 | interest_a7_allowable    |   -8609           |
| 190111 | WILLIS-KNIGHTON HEALTH SYSTEMS       | STH                 | interest_a7_allowable    |      -2.65537e+07 |
| 190114 | HOMER MEMORIAL HOSPITAL              | STH                 | interest_a7_allowable    |  -49390           |
| 192022 | LIFECARE SPECIALTY HOSPITAL OF N. LA | LTCH                | interest_a7_allowable    |   -1158           |
| 194080 | BEACON BEH HOSP NORTHSHORE           | PH                  | interest_a7_allowable    |  -13705           |
| 194086 | OCEANS BEHAVIORAL HOSPITAL OF BATON  | PH                  | interest_a7_allowable    |  -13281           |
| 194094 | PHYSICIANS BEHAVIORAL HOSPITAL OF SH | PH                  | interest_a7_allowable    |  -10813           |
| 200063 | MAINEHEALTH PENBAY HOSPITAL          | STH                 | interest_a7_allowable    |      -1           |
| 201302 | LINCOLN HOSPITAL                     | CAH                 | interest_a7_allowable    |  -45608           |
| 201306 | RUMFORD HOSPITAL                     | CAH                 | interest_a7_allowable    |   -3580           |
| 201314 | REDINGTON-FAIRVIEW GENERAL HOSPITAL  | CAH                 | interest_a7_allowable    |  -12215           |
| 201316 | MAINEHEALTH FRANKLIN HOSPITAL        | CAH                 | interest_a7_allowable    |      -1.41518e+06 |
| 210009 | THE JOHNS HOPKINS HOSPITAL           | STH                 | interest_a7_allowable    |      -3.11193e+06 |
| 210012 | SINAI HOSPITAL OF BALTIMORE  INC.    | STH                 | interest_a7_allowable    | -491175           |
| 210017 | GARRETT COUNTY MEMORIAL HOSPITAL     | STH                 | interest_a7_allowable    |  -99587           |
| 210022 | SUBURBAN HOSPITAL                    | STH                 | interest_a7_allowable    | -368003           |
| 210024 | MEDSTAR UNION MEMORIAL HOSPITAL      | STH                 | interest_a7_allowable    |      -4.67131e+06 |
| 210048 | HOWARD COUNTY                        | STH                 | interest_a7_allowable    | -305715           |
| 210057 | AHC SHADY GROVE MEDICAL CENTER       | STH                 | interest_a7_allowable    | -212252           |
| 220001 | HEALTHALLIANCE-CLINTON               | STH                 | interest_a7_allowable    |      -1.64942e+06 |
| 220035 | NORTH SHORE MEDICAL CENTER           | STH                 | interest_a7_allowable    |      -1.99573e+06 |
| 220046 | BERKSHIRE MEDICAL CENTER             | STH                 | interest_a7_allowable    |      -5.39157e+06 |
| 220049 | MARLBOROUGH HOSPITAL                 | STH                 | interest_a7_allowable    |  -92703           |
| 220065 | BAYSTATE NOBLE HOSPITAL              | STH                 | interest_a7_allowable    |  -21730           |
| 220080 | LG NEWCORP INC                       | STH                 | interest_a7_allowable    |    -125           |
| 220108 | BIDMC-MILTON HOSPITAL  INC           | STH                 | interest_a7_allowable    | -111823           |
| 220163 | UMASS MEMORIAL MEDICAL CENTER        | STH                 | interest_a7_allowable    |      -7.57179e+06 |
| 221303 | ATHOL MEMORIAL HOSPITAL              | CAH                 | interest_a7_allowable    |    -128           |
| 221304 | NORTH ADAMS REGIONAL HOSPITAL        | CAH                 | interest_a7_allowable    |     -33           |
| 222027 | NEW ENGLAND SINAI                    | LTCH                | interest_a7_allowable    |   -6020           |
| 230015 | THREE RIVERS HEALTH                  | STH                 | interest_a7_allowable    |  -39441           |
| 230019 | ASCENSION PROVIDENCE HOSPITAL        | STH                 | interest_a7_allowable    |      -2.11631e+06 |
| 230036 | MYMICHIGAN MEDICAL CENTER ALPENA     | STH                 | interest_a7_allowable    | -850438           |
| 230054 | MARQUETTE GENERAL HOSPITAL           | STH                 | interest_a7_allowable    |  -10864           |
| 230069 | TRINITY HEALTH LIVINGSTON            | STH                 | interest_a7_allowable    |      -3.05526e+06 |
| 230121 | MEMORIAL HEALTHCARE                  | STH                 | interest_a7_allowable    |      -1           |
| 231315 | ASCENSION BORGESS - LEE HOSPITAL     | CAH                 | interest_a7_allowable    |   -3166           |
| 240014 | NORTHFIELD CITY HOSPITAL             | STH                 | interest_a7_allowable    | -148800           |
| 240075 | ST. JOSEPHS MEDICAL CENTER           | STH                 | interest_a7_allowable    | -298771           |
| 241317 | COOK COUNTY HOSPITAL DISTRICT        | CAH                 | interest_a7_allowable    | -284597           |
| 241318 | ELY-BLOOMENSON COMMUNITY HOSPITAL    | CAH                 | interest_a7_allowable    |  -24569           |
| 241320 | RIVERVIEW HEALTHCARE ASSOCIATION     | CAH                 | interest_a7_allowable    | -152195           |
| 241325 | CCM HEALTH                           | CAH                 | interest_a7_allowable    | -263213           |
| 241330 | MELROSE AREA HOSPITAL CENTRACARE     | CAH                 | interest_a7_allowable    |   -3444           |
| 241336 | KITTSON MEMORIAL HOSPITAL            | CAH                 | interest_a7_allowable    |      -1           |
| 241359 | AVERA MARSHALL REGIONAL MEDICAL CTR  | CAH                 | interest_a7_allowable    |   -9239           |
| 241363 | STEVENS COMMUNITY MEDICAL CENTER     | CAH                 | interest_a7_allowable    |   -1142           |
| 241370 | ST. GABRIELS HOSPITAL                | CAH                 | interest_a7_allowable    |   -3839           |
| 241374 | PIPESTONE COUNTY MEDICAL CENTER      | CAH                 | interest_a7_allowable    | -836928           |
| 250009 | MAGNOLIA HOSPITAL                    | STH                 | interest_a7_allowable    | -459124           |
| 250084 | NATCHEZ REGIONAL MEDICAL CENTER      | STH                 | interest_a7_allowable    |    -273           |
| 250095 | SOUTH SUNFLOWER COUNTY HOSPITAL      | STH                 | interest_a7_allowable    | -113239           |
| 250100 | BAPTIST MEM HOSPITAL GOLDEN TRIANGLE | STH                 | interest_a7_allowable    |     -47           |
| 250172 | HIGHLAND HILLS MEDICAL CENTER        | STH                 | interest_a7_allowable    |   -6045           |
| 251309 | FIELD MEMORIAL COMMUNITY HOSPITAL    | CAH                 | interest_a7_allowable    | -218240           |
| 252003 | SSH - BELHAVEN                       | LTCH                | interest_a7_allowable    | -182808           |
| 254008 | SOUTH MISSISSIPPI STATE HOSPITAL     | PH                  | interest_a7_allowable    |  -35575           |
| 254011 | GULFPORT BEHAVIORAL HEALTH SYSTEM    | PH                  | interest_a7_allowable    |   -6865           |
| 254014 | OCEANS BEHAVIORAL HOSPITAL JACKSON   | PH                  | interest_a7_allowable    |  -65281           |
| 260017 | PHELPS COUNTY REGIONAL MEDICAL CNTR  | STH                 | interest_a7_allowable    | -102395           |
| 260024 | TEXAS COUNTY MEMORIAL HOSPITAL       | STH                 | interest_a7_allowable    | -518280           |
| 260048 | UNIVERSITY HEALTH TRUMAN MED CENTER  | STH                 | interest_a7_allowable    |  -72909           |
| 260062 | SAINT LUKES NORTH HOSPITAL           | STH                 | interest_a7_allowable    |  -46426           |
| 260078 | OZARKS MEDICAL CENTER                | STH                 | interest_a7_allowable    |      -1.50106e+06 |
| 260085 | ST JOSEPH MEDICAL CENTER             | STH                 | interest_a7_allowable    |      -1.2845e+06  |
| 260176 | ST. LUKES DES PERES HOSPITAL         | STH                 | interest_a7_allowable    | -234166           |
| 260179 | ST. LUKES HOSPITAL                   | STH                 | interest_a7_allowable    | -199521           |
| 260195 | CITIZENS MEMORIAL HOSPITAL DISTRICT  | STH                 | interest_a7_allowable    |      -4.08264e+06 |
| 261305 | PUTNAM COUNTY MEMORIAL HOSPITAL      | CAH                 | interest_a7_allowable    |  -10049           |
| 261308 | WASHINGTON COUNTY MEMORIAL HOSPITAL  | CAH                 | interest_a7_allowable    |   -3768           |
| 261328 | NORTHWEST MEDICAL CENTER             | CAH                 | interest_a7_allowable    |      -1           |
| 261333 | PIKE COUNTY MEMORIAL HOSPITAL        | CAH                 | interest_a7_allowable    |  -36425           |
| 261336 | IRON COUNTY HOSPITAL                 | CAH                 | interest_a7_allowable    | -180351           |
| 270051 | LOGAN HEALTH MEDICAL CENTER          | STH                 | interest_a7_allowable    |      -3.95957e+06 |
| 271313 | PIONEER MEDICAL CENTER               | CAH                 | interest_a7_allowable    |  -15681           |
| 280129 | NEBRASKA ORTHOPAEDIC HOSPITAL LLC    | STH                 | interest_a7_allowable    |   -4266           |
| 280130 | CHI HEALTH LAKESIDE                  | STH                 | interest_a7_allowable    | -605063           |
| 281312 | GENOA COMMUNITY HOSPITAL             | CAH                 | interest_a7_allowable    |   -3286           |
| 281322 | FRANCISCAN HEALTHCARE                | CAH                 | interest_a7_allowable    |  -14071           |
| 281324 | NEMAHA COUNTY HOSPITAL               | CAH                 | interest_a7_allowable    |    -155           |
| 281344 | CHERRY COUNTY HOSPITAL               | CAH                 | interest_a7_allowable    |  -30773           |
| 281345 | PROVIDENCE MEDICAL CENTER            | CAH                 | interest_a7_allowable    | -175668           |
| 281350 | JOHNSON COUNTY HOSPITAL              | CAH                 | interest_a7_allowable    | -111775           |
| 281354 | CRETE AREA MEDICAL CENTER            | CAH                 | interest_a7_allowable    |  -77159           |
| 281358 | GORDON MEMORIAL HOSPITAL DISTRICT    | CAH                 | interest_a7_allowable    |  -17054           |
| 281359 | MEMORIAL COMMUNITY HOSPITAL          | CAH                 | interest_a7_allowable    | -208412           |
| 290007 | UNIVERSITY MEDICAL CENTER            | STH                 | interest_a7_allowable    |      -1.01013e+07 |
| 290021 | VALLEY HOSPITAL MEDICAL CENTER       | STH                 | interest_a7_allowable    | -153758           |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 | interest_a7_allowable    |      -2.302e+07   |
| 300012 | ELLIOT HOSPITAL                      | STH                 | interest_a7_allowable    | -378496           |
| 300029 | PORTSMOUTH REGIONAL HOSPITAL         | STH                 | interest_a7_allowable    |  -77890           |
| 301308 | VALLEY REGIONAL HOSPITAL             | CAH                 | interest_a7_allowable    | -560401           |
| 310008 | HOLY NAME HOSPITAL                   | STH                 | interest_a7_allowable    | -336450           |
| 310014 | COOPER UNIVERSITY HOSPITAL           | STH                 | interest_a7_allowable    |    -321           |
| 310015 | MORRISTOWN MEDICAL CENTER            | STH                 | interest_a7_allowable    |      -1.65722e+07 |
| 310027 | TRINITAS HOSPITAL                    | STH                 | interest_a7_allowable    | -652684           |
| 310028 | NEWTON MEDICAL CENTER                | STH                 | interest_a7_allowable    |    -171           |
| 310029 | VIRTUA OUR LADY OF LOURDES HOSPITAL  | STH                 | interest_a7_allowable    |      -1.45727e+06 |
| 310040 | HOBOKEN UNIVERSITY MEDICAL CENTER    | STH                 | interest_a7_allowable    | -863243           |
| 310047 | SHORE MEMORIAL HOSPITAL              | STH                 | interest_a7_allowable    | -916319           |
| 310064 | ATLANTICARE REGIONAL MEDICAL CENTER  | STH                 | interest_a7_allowable    |      -1.02223e+07 |
| 310070 | ST. PETERS UNIVERSITY HOSPITAL       | STH                 | interest_a7_allowable    |      -1.12184e+07 |
| 310086 | KENNEDY UNIVERSITY HOSPITAL          | STH                 | interest_a7_allowable    |      -1.32045e+06 |
| 310108 | JFK UNIVERSITY MEDICAL CENTER        | STH                 | interest_a7_allowable    | -572453           |
| 310115 | HACKETTSTOWN MEDICAL CENTER          | STH                 | interest_a7_allowable    |     -24           |
| 313025 | KESSLER INSTITUTE FOR REHABILIATATIO | RH                  | interest_a7_allowable    |      -3.39297e+06 |
| 313036 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | interest_a7_allowable    | -763941           |
| 320005 | SAN JUAN REGIONAL MEDICAL CENTER     | STH                 | interest_a7_allowable    | -109339           |
| 320084 | ROOSEVELT GENERAL HOSPITAL           | STH                 | interest_a7_allowable    | -492415           |
| 320090 | SANTA FE MEDICAL CENTER              | STH                 | interest_a7_allowable    |      -4.87012e+06 |
| 330008 | WYOMING COUNTY COMMUNITY HOSPITAL    | STH                 | interest_a7_allowable    |  -27237           |
| 330013 | ALBANY MEDICAL CENTER HOSPITAL       | STH                 | interest_a7_allowable    |      -2.45576e+06 |
| 330027 | NASSAU UNIVERSITY MEDICAL CENTER     | STH                 | interest_a7_allowable    | -856103           |
| 330045 | HUNTINGTON HOSPITAL                  | STH                 | interest_a7_allowable    | -110672           |
| 330055 | NEWYORK-PRESBYTERIAN/QUEENS          | STH                 | interest_a7_allowable    |      -3.52274e+06 |
| 330074 | FREDRICK FERRIS THOMPSON HOSPITAL    | STH                 | interest_a7_allowable    |      -1.13297e+06 |
| 330164 | HIGHLAND HOSPITAL                    | STH                 | interest_a7_allowable    | -799753           |
| 330180 | SAMARITAN HOSPITAL                   | STH                 | interest_a7_allowable    |    -600           |
| 330191 | GLENS FALLS HOSPITAL                 | STH                 | interest_a7_allowable    |      -1           |
| 330208 | ST. JOHNS RIVERSIDE HOSPITAL         | STH                 | interest_a7_allowable    | -378235           |
| 330233 | BROOKDALE HOSPITAL MEDICAL CENTER    | STH                 | interest_a7_allowable    |    -538           |
| 330354 | ROSWELL PARK CANCER INSTITUTE        | STH                 | interest_a7_allowable    |      -2.63835e+06 |
| 331302 | ELIZABETHTOWN COMMUNITY HOSPITAL     | CAH                 | interest_a7_allowable    | -331148           |
| 331322 | MASSENA MEMORIAL HOSPITAL            | CAH                 | interest_a7_allowable    |   -6515           |
| 331323 | WYOMING COUNTY COMMUNITY HOSPITAL    | CAH                 | interest_a7_allowable    | -379664           |
| 340008 | SCOTLAND MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |      -2.47991e+06 |
| 340040 | PITT COUNTY MEMORIAL HOSPITAL INC    | STH                 | interest_a7_allowable    | -749068           |
| 340047 | NORTH CAROLINA BAPTIST HOSPITAL      | STH                 | interest_a7_allowable    | -187095           |
| 340085 | THOMASVILLE MEDICAL CENTER           | STH                 | interest_a7_allowable    |  -14055           |
| 340113 | CAROLINAS MEDICAL CENTER             | STH                 | interest_a7_allowable    |  -47079           |
| 340171 | PRESBYTERIAN HOSPITAL MATTHEWS       | STH                 | interest_a7_allowable    |   -9120           |
| 340190 | NOVANT HEALTH MINT HILL MEDICAL CTR  | STH                 | interest_a7_allowable    |   -4903           |
| 340195 | NOVANT HEALTH BALLANTYNE MEDICAL CTR | STH                 | interest_a7_allowable    |   -8187           |
| 341311 | CHATHAM HOSPITAL  INC                | CAH                 | interest_a7_allowable    |  -42190           |
| 350011 | SANFORD MEDICAL CENTER - FARGO       | STH                 | interest_a7_allowable    |  -44365           |
| 350019 | ALTRU HEALTH SYSTEM-ALTRU HOSPITAL   | STH                 | interest_a7_allowable    |   -3501           |
| 351310 | SAKAKAWEA MEDICAL CENTER             | CAH                 | interest_a7_allowable    |      -1           |
| 351319 | PEMBINA COUNTY MEMORIAL HOSPITAL     | CAH                 | interest_a7_allowable    |  -35113           |
| 351323 | CAVALIER COUNTY MEMORIAL HOSPITAL    | CAH                 | interest_a7_allowable    |  -50813           |
| 360013 | WILSON MEMORIAL HOSPITAL             | STH                 | interest_a7_allowable    |  -22302           |
| 360016 | JEWISH HOSPITAL LLC DBA THE JEWISH H | STH                 | interest_a7_allowable    |  -10161           |
| 360029 | WOOD COUNTY HOSPITAL                 | STH                 | interest_a7_allowable    |      -1.37397e+06 |
| 360079 | KETTERING HEALTH MAIN CAMPUS         | STH                 | interest_a7_allowable    |  -72304           |
| 360084 | AULTMAN HOSPITAL                     | STH                 | interest_a7_allowable    |      -2.67187e+06 |
| 360085 | THE OHIO STATE UNIVERSITY HOSPITAL   | STH                 | interest_a7_allowable    |      -2.58183e+07 |
| 360092 | MEMORIAL HOSPITAL OF UNION COUNTY    | STH                 | interest_a7_allowable    | -185606           |
| 360109 | COSHOCTON REGIONAL MEDICAL CENTER    | STH                 | interest_a7_allowable    |   -3449           |
| 360144 | SOUTH POINTE HOSPITAL                | STH                 | interest_a7_allowable    | -773640           |
| 360172 | MERCY HEALTH-REGIONAL MEDICAL CENTER | STH                 | interest_a7_allowable    | -555406           |
| 360180 | CLEVELAND CLINIC HOSPITAL            | STH                 | interest_a7_allowable    |      -1.70726e+07 |
| 360189 | MADISON HEALTH                       | STH                 | interest_a7_allowable    |      -1.36724e+06 |
| 360197 | MARY RUTAN HOSPITAL                  | STH                 | interest_a7_allowable    | -180305           |
| 360203 | SOUTHEASTERN OHIO REG MED CTR        | STH                 | interest_a7_allowable    |  -88545           |
| 360230 | HILLCREST HOSPITAL                   | STH                 | interest_a7_allowable    |      -9.20111e+06 |
| 360355 | OHIO VALLEY MEDICAL CENTER           | STH                 | interest_a7_allowable    |   -1748           |
| 361309 | HENRY COUNTY HOSPITAL (CAH)          | CAH                 | interest_a7_allowable    |  -88946           |
| 361313 | MORROW COUNTY HOSPITAL               | CAH                 | interest_a7_allowable    |    -224           |
| 361318 | FOSTORIA COMMUNITY HOSPITAL          | CAH                 | interest_a7_allowable    |   -3197           |
| 361323 | AULTMAN ORRVILLE HOSPITAL            | CAH                 | interest_a7_allowable    |   -4738           |
| 361335 | WAYNE HOSPITAL COMPANY               | CAH                 | interest_a7_allowable    |      -1.63342e+06 |
| 363306 | DAYTON CHILDRENS HOSPITAL            | CH                  | interest_a7_allowable    |      -9.09894e+06 |
| 364040 | MENTAL HEALTH SRVS FOR CLARK COUNTY  | PH                  | interest_a7_allowable    |  -48341           |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | interest_a7_allowable    |   -1105           |
| 370023 | DUNCAN REGIONAL HOSPITAL             | STH                 | interest_a7_allowable    | -433504           |
| 370026 | ST MARYS REGL MEDICAL CENTER         | STH                 | interest_a7_allowable    |    -611           |
| 370056 | COMANCHE COUNTY MEMORIAL HOSPITAL    | STH                 | interest_a7_allowable    | -505624           |
| 371311 | JEFFERSON COUNTY HOSPITAL            | CAH                 | interest_a7_allowable    |   -1096           |
| 371328 | ARBUCKLE MEMORIAL HOSPITAL           | CAH                 | interest_a7_allowable    |  -17348           |
| 371336 | NEWMAN MEMORIAL HOSPITAL             | CAH                 | interest_a7_allowable    | -152511           |
| 374021 | PARKSIDE HOSPITAL  INC.              | PH                  | interest_a7_allowable    | -160813           |
| 380001 | MID-COLUMBIA MEDICAL CENTER          | STH                 | interest_a7_allowable    | -129022           |
| 380022 | SAMARITAN ALBANY GENERAL HOSPITAL    | STH                 | interest_a7_allowable    |  -99171           |
| 380025 | LEGACY MOUNT HOOD MEDICAL CENTER     | STH                 | interest_a7_allowable    |  -10829           |
| 380027 | MERCY MEDICAL CENTER                 | STH                 | interest_a7_allowable    |      -1.48823e+06 |
| 380090 | BAY AREA HOSPITAL                    | STH                 | interest_a7_allowable    |      -2.16226e+06 |
| 390012 | LANSDALE HOSPITAL                    | STH                 | interest_a7_allowable    | -330526           |
| 390013 | EVANGELICAL COMMUNITY HOSPITAL       | STH                 | interest_a7_allowable    |   -9233           |
| 390027 | TEMPLE UNIVERSITY HOSPITAL           | STH                 | interest_a7_allowable    |      -1.29085e+07 |
| 390044 | READING HOSPITAL AND MEDICAL CENTER  | STH                 | interest_a7_allowable    |      -3.29261e+07 |
| 390110 | MEMORIAL MEDICAL CENTER              | STH                 | interest_a7_allowable    |      -5.02173e+07 |
| 390231 | ABINGTON MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |      -3.74735e+06 |
| 390316 | SURGICAL INSTITUTE OF READING        | STH                 | interest_a7_allowable    | -127467           |
| 390323 | ADVANCED SURGICAL HOSPITAL           | STH                 | interest_a7_allowable    |  -16227           |
| 400109 | HOSPITAL AUXILIO MUTUO SAN PABLO     | STH                 | interest_a7_allowable    | -243155           |
| 400111 | HOSPITAL SAN CARLOS BORROMEO         | STH                 | interest_a7_allowable    |    -718           |
| 400126 | HOSP. METROPOLITANO DE SAN GERMAN    | STH                 | interest_a7_allowable    |   -9641           |
| 410012 | THE MIRIAM HOSPITAL                  | STH                 | interest_a7_allowable    |      -4.79495e+06 |
| 420004 | MEDICAL UNIVERSITY OF SOUTH CAROLINA | STH                 | interest_a7_allowable    |  -83487           |
| 420020 | GEORGETOWN MEMORIAL HOSPITAL         | STH                 | interest_a7_allowable    | -839113           |
| 420023 | ST. FRANCIS HOSPITAL INC             | STH                 | interest_a7_allowable    | -189057           |
| 420049 | CONWAY HOSPITAL                      | STH                 | interest_a7_allowable    | -195590           |
| 420082 | AIKEN REGIONAL MEDICAL CENTER        | STH                 | interest_a7_allowable    |      -1.66269e+06 |
| 420087 | ROPER HOSPITAL INC.                  | STH                 | interest_a7_allowable    |      -2.03329e+06 |
| 420098 | WACCAMAW COMMUNITY HOSPITAL          | STH                 | interest_a7_allowable    | -612358           |
| 421304 | EDGEFIELD COUNTY HEALTHCARE          | CAH                 | interest_a7_allowable    |   -5000           |
| 424015 | MIDLANDS BEHAVIORAL HEALTH HOSPITAL  | PH                  | interest_a7_allowable    |     -35           |
| 431309 | COMMUNITY MEMORIAL HOSPITAL          | CAH                 | interest_a7_allowable    |      -1           |
| 431339 | COTEAU DES PRAIRIES                  | CAH                 | interest_a7_allowable    |  -80652           |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 | interest_a7_allowable    |   -1336           |
| 440018 | SYCAMORE SHOALS HOSPITAL             | STH                 | interest_a7_allowable    |   -6317           |
| 440050 | GREENEVILLE COMMUNITY HOSPITAL       | STH                 | interest_a7_allowable    |  -55142           |
| 440059 | COOKEVILLE REGIONAL MEDICAL CENTER   | STH                 | interest_a7_allowable    | -706562           |
| 440091 | MEMORIAL HEALTH CARE SYSTEM INC.     | STH                 | interest_a7_allowable    |      -3.07235e+06 |
| 441304 | JOHNSON COUNTY COMMUNITY HOSPITAL    | CAH                 | interest_a7_allowable    |    -532           |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | interest_a7_allowable    |   -3057           |
| 441313 | HANCOCK COUNTY HOSPITAL              | CAH                 | interest_a7_allowable    |   -3847           |
| 450072 | BRAZOSPORT REGIONAL HEALTH SYSTEM    | STH                 | interest_a7_allowable    |   -8386           |
| 450080 | TITUS REGIONAL MEDICAL CENTER        | STH                 | interest_a7_allowable    |  -37175           |
| 450108 | CONNALLY MEMORIAL MEDICAL CENTER     | STH                 | interest_a7_allowable    | -129558           |
| 450143 | ASCENSION SETON SMITHVILLE           | STH                 | interest_a7_allowable    | -146300           |
| 450147 | DETAR HEALTHCARE SYSTEMS             | STH                 | interest_a7_allowable    |  -67665           |
| 450203 | MEDICAL CITY WEATHERFORD             | STH                 | interest_a7_allowable    |      -1           |
| 450211 | CHI ST LUKES HEALTH MEMORIAL LUFKIN  | STH                 | interest_a7_allowable    |   -6713           |
| 450351 | TEXAS HEALTH HARRIS METHODIST STEPHE | STH                 | interest_a7_allowable    |    -517           |
| 450395 | CHI ST LUKES HEALTH MEM LIVINGSTON   | STH                 | interest_a7_allowable    |   -4887           |
| 450411 | EASTLAND MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |   -2031           |
| 450489 | MEDICAL ARTS HOSPITAL                | STH                 | interest_a7_allowable    |  -77552           |
| 450610 | MEMORIAL HERMANN MEMORIAL CITY MEDIC | STH                 | interest_a7_allowable    |  -23732           |
| 450674 | WOMANS HOSPITAL OF TEXAS             | STH                 | interest_a7_allowable    |      -2.3337e+08  |
| 450694 | EL CAMPO MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |   -5853           |
| 450698 | LAMB HEALTHCARE CENTER               | STH                 | interest_a7_allowable    |   -2853           |
| 450779 | TEXAS HEALTH SOUTHWEST               | STH                 | interest_a7_allowable    |   -6965           |
| 450804 | TEXAS ORTHOPEDIC HOSPITA             | STH                 | interest_a7_allowable    |      -2.2237e+06  |
| 450847 | MEMORIAL HERMANN KATY                | STH                 | interest_a7_allowable    | -105384           |
| 450867 | ASCENSION SETON NORTHWEST            | STH                 | interest_a7_allowable    |  -33630           |
| 450872 | USMD HOSPITAL OF ARLINGTON           | STH                 | interest_a7_allowable    |  -59528           |
| 450880 | BAYLOR SURGICAL HOSPITAL AT FORT WOR | ORD                 | interest_a7_allowable    |    -500           |
| 451328 | RICELAND MEDICAL CENTER              | CAH                 | interest_a7_allowable    |  -28627           |
| 451332 | PALACIOS COMMUNITY MEDICAL CENTER    | CAH                 | interest_a7_allowable    |   -2247           |
| 451337 | W.J. MANGOLD MEMORIAL HOSPITAL       | CAH                 | interest_a7_allowable    |   -9505           |
| 451341 | HASKELL MEMORIAL HOSPITAL            | CAH                 | interest_a7_allowable    |    -872           |
| 451350 | PLAINS MEMORIAL HOSPITAL             | CAH                 | interest_a7_allowable    | -263978           |
| 451371 | ASCENSION SETON EDGAR B DAVIS        | CAH                 | interest_a7_allowable    |  -15109           |
| 451396 | LLANO REGIONAL HOSPITAL              | CAH                 | interest_a7_allowable    |    -793           |
| 451399 | BAYLOR COUNTY HOSPITAL DISTRICT      | CAH                 | interest_a7_allowable    |  -19025           |
| 452087 | SSH - LONGVIEW  INC.                 | LTCH                | interest_a7_allowable    |    -590           |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | interest_a7_allowable    |   -3923           |
| 453306 | COVENANT CHILDRENS HOSPITAL          | CH                  | interest_a7_allowable    |  -15674           |
| 460001 | UTAH VALLEY HOSPITAL                 | STH                 | interest_a7_allowable    |  -57629           |
| 460004 | MCKAY-DEE HOSPITAL                   | STH                 | interest_a7_allowable    |  -57525           |
| 460006 | LDS HOSPITAL                         | STH                 | interest_a7_allowable    |  -19111           |
| 460010 | INTERMOUNTAIN MEDICAL CENTER         | STH                 | interest_a7_allowable    | -511469           |
| 460023 | AMERICAN FORK HOSPITAL               | STH                 | interest_a7_allowable    |  -74597           |
| 460044 | ALTA VIEW HOSPITAL                   | STH                 | interest_a7_allowable    |      -3.4243e+06  |
| 461302 | MOAB REGIONAL HOSPITAL               | CAH                 | interest_a7_allowable    |  -61955           |
| 470001 | CENTRAL VERMONT HOSPITAL             | STH                 | interest_a7_allowable    |  -66652           |
| 474001 | BRATTLEBORO RETREAT                  | PH                  | interest_a7_allowable    | -321932           |
| 490017 | MARYVIEW HOSPITAL LLC DBA BON SECOUR | STH                 | interest_a7_allowable    | -899829           |
| 490050 | VIRGINIA HOSPITAL CENTER ARLINGTON   | STH                 | interest_a7_allowable    |      -6.10017e+06 |
| 490053 | JOHNSTON MEMORIAL HOSPITAL           | STH                 | interest_a7_allowable    |      -2.92199e+06 |
| 490059 | BON SECOURS ST MARYS HOSPITAL OF RIC | STH                 | interest_a7_allowable    |  -62027           |
| 490107 | RESTON HOSPITAL                      | STH                 | interest_a7_allowable    | -173373           |
| 490114 | LONESOME PINE HOSPITAL               | STH                 | interest_a7_allowable    | -337434           |
| 490144 | UVA HEALTH HAYMARKET MEDICAL CENTER  | STH                 | interest_a7_allowable    | -128113           |
| 491308 | CHESAPEAKE HOSPITAL LLC DBA RAPPAHAN | CAH                 | interest_a7_allowable    | -188418           |
| 491309 | LEE COUNTY COMMUNITY HOSPITAL        | CAH                 | interest_a7_allowable    |   -1542           |
| 493301 | CHILDRENS HOSPITAL OF THE KINGS DA   | CH                  | interest_a7_allowable    |      -1.46735e+06 |
| 500025 | SWEDISH MEDICAL CENTER CHERRY HILL   | STH                 | interest_a7_allowable    |  -23493           |
| 500027 | SWEDISH MEDICAL CENTER               | STH                 | interest_a7_allowable    |  -52470           |
| 500037 | TOPPENISH COMMUNITY HOSPITAL         | STH                 | interest_a7_allowable    |  -36323           |
| 500053 | TRIOS HEALTH                         | STH                 | interest_a7_allowable    |   -9094           |
| 501329 | UNITED GENERAL MEDICAL CENTER        | CAH                 | interest_a7_allowable    |      -1           |
| 501333 | KITTITAS VALLEY COMMUNITY HOSPITAL   | CAH                 | interest_a7_allowable    |  -14266           |
| 501340 | PEACE ISLAND MEDICAL CENTER          | CAH                 | interest_a7_allowable    | -751884           |
| 504015 | SOUTH SOUND BEHAVIORAL HOSPITAL      | PH                  | interest_a7_allowable    |   -6858           |
| 510001 | WEST VIRGINIA UNIVERSITY HOSPITALS   | STH                 | interest_a7_allowable    |      -1           |
| 510007 | ST. MARYS MEDICAL CENTER  INC.       | STH                 | interest_a7_allowable    |      -2.00741e+06 |
| 510012 | PLEASANT VALLEY HOSPITAL             | STH                 | interest_a7_allowable    | -120313           |
| 510050 | WHEELING HOSPITAL                    | STH                 | interest_a7_allowable    |  -60172           |
| 511308 | BRAXTON COUNTY MEMORIAL HOSPITAL     | CAH                 | interest_a7_allowable    |      -2           |
| 511314 | POCAHONTAS MEMORIAL HOSPITAL         | CAH                 | interest_a7_allowable    |  -52459           |
| 511319 | JEFFERSON MEMORIAL HOSPITAL          | CAH                 | interest_a7_allowable    |  -35462           |
| 520044 | ST. NICHOLAS HOSPITAL                | STH                 | interest_a7_allowable    |   -1301           |
| 520063 | ST. JOSEPHS COMM. HOSPT.             | STH                 | interest_a7_allowable    | -685710           |
| 520075 | ST. VINCENT HOSPITAL                 | STH                 | interest_a7_allowable    |      -1.35156e+06 |
| 520098 | UNIVERSITY OF WI HOSPITALS & CLINICS | STH                 | interest_a7_allowable    |      -5.1741e+06  |
| 520103 | COMMUNITY MEMORIAL HOSPITAL          | STH                 | interest_a7_allowable    |  -19974           |
| 520194 | ORTHOPAEDIC HOSPITAL OF WISCONSIN    | STH                 | interest_a7_allowable    |    -498           |
| 521304 | ST. JOSEPHS HEALTH SERVICES          | CAH                 | interest_a7_allowable    | -531924           |
| 521311 | ASPIRUS STANLEY HOSPITAL             | CAH                 | interest_a7_allowable    |   -6606           |
| 521318 | LADD MEMORIAL HOSPTIAL               | CAH                 | interest_a7_allowable    | -154763           |
| 521333 | BLACK RIVER MEMORIAL HOSPITAL        | CAH                 | interest_a7_allowable    |  -75235           |
| 521336 | TAMARACK HEALTH HAYWARD MED CTR      | CAH                 | interest_a7_allowable    |  -61571           |
| 521337 | ST CROIX REGIONAL MEDICAL CENTER     | CAH                 | interest_a7_allowable    |   -6541           |
| 521348 | VERNON MEMORIAL HOSPITAL             | CAH                 | interest_a7_allowable    |  -28405           |
| 521351 | REEDSBURG AREA MEDICAL CENTER        | CAH                 | interest_a7_allowable    |      -1.90012e+06 |
| 522008 | SSH - MADISON                        | LTCH                | interest_a7_allowable    | -258772           |
| 530015 | ST. JOHNS HOSPITAL                   | STH                 | interest_a7_allowable    |  -26909           |
| 531303 | WESTON COUNTY HEALTH SERVICES        | CAH                 | interest_a7_allowable    |      -1           |
| 670071 | TEXAS HEALTH HEART & VASCULAR HOSP   | STH                 | interest_a7_allowable    | -192729           |
| 670779 | CROSBYTON CLINIC HOSPITAL            | STH                 | interest_a7_allowable    |   -2678           |
| 673054 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | interest_a7_allowable    |      -1.2232e+06  |
| 032002 | SSH - TUCSON                         | LTCH                | interest_a7_booked       |      -1.97298e+06 |
| 052044 | SELECT SPECIALTY HOSPITAL - SAN DIEG | LTCH                | interest_a7_booked       |      -1.3493e+06  |
| 100124 | SANTA ROSA MEDICAL CENTER            | STH                 | interest_a7_booked       |  -12574           |
| 100307 | ASCENSION ST. VINCENTS SOUTHSIDE HO  | STH                 | interest_a7_booked       |  -24505           |
| 102022 | SSH - GAINESVILLE INC                | LTCH                | interest_a7_booked       | -177411           |
| 103067 | UF HEALTH REHAB HOSP JACKSONVILLE    | RH                  | interest_a7_booked       |      -1.73965e+06 |
| 134017 | COTTONWOOD CREEK BEHAVIORAL HOSPITAL | PH                  | interest_a7_booked       |   -7377           |
| 140310 | RUSH SPECIALTY HOSPITAL              | STH                 | interest_a7_booked       |      -1.87436e+06 |
| 194081 | OCEANS BEHAVIORAL HOSPITAL OF DERIDD | PH                  | interest_a7_booked       |   -1570           |
| 194086 | OCEANS BEHAVIORAL HOSPITAL OF BATON  | PH                  | interest_a7_booked       |  -13281           |
| 194090 | OCEANS BEHAVIORAL HOSPITAL OF LAKE C | PH                  | interest_a7_booked       |    -559           |
| 194091 | OCEANS BEHAVIORAL HOSPITAL OF HAMMON | PH                  | interest_a7_booked       |  -12101           |
| 194096 | OCEANS BEHAVIORAL HOSPITAL OF ALEXAN | PH                  | interest_a7_booked       |    -324           |
| 194098 | OCEANS BEHAVIORAL HOSPITAL OF GREATE | PH                  | interest_a7_booked       |   -4214           |
| 194116 | LOUISIANA BEHAVIORAL HEALTH          | PH                  | interest_a7_booked       | -114783           |
| 250084 | NATCHEZ REGIONAL MEDICAL CENTER      | STH                 | interest_a7_booked       |  -16299           |
| 254012 | OCEANS BEHAVIORAL HOSPITAL BILOXI    | PH                  | interest_a7_booked       |   -2002           |
| 260022 | NORTHEAST REGIONAL MEDICAL CENTER    | STH                 | interest_a7_booked       |  -19926           |
| 260105 | SSM SAINT LOUIS UNIVERSITY HOSPITAL  | STH                 | interest_a7_booked       | -505247           |
| 260110 | MERCY HOSPITAL SOUTHEAST             | STH                 | interest_a7_booked       |    -448           |
| 320063 | CARLSBAD MEDICAL CENTER              | STH                 | interest_a7_booked       |  -47009           |
| 324013 | HAVEN BEHAVIORAL SEN CARE OF ALBUQUR | PH                  | interest_a7_booked       |   -7136           |
| 330197 | CANTON-POTSDAM HOSPITAL              | STH                 | interest_a7_booked       |  -89181           |
| 364048 | HAVEN BEHAVIORAL SVCS DAYTON         | PH                  | interest_a7_booked       |   -1139           |
| 371311 | JEFFERSON COUNTY HOSPITAL            | CAH                 | interest_a7_booked       |   -1096           |
| 373025 | SSM HEALTH REHAB HOSP-OKLAHOMA CITY  | RH                  | interest_a7_booked       |      -3.38827e+06 |
| 374027 | BEHAVIORAL HEALTH CENTER AT PORTER   | PH                  | interest_a7_booked       |  -74375           |
| 380002 | THREE RIVERS MEDICAL CENTER          | STH                 | interest_a7_booked       |      -1           |
| 390137 | WILKES-BARRE GENERAL HOSPITAL        | STH                 | interest_a7_booked       |      -2.14657e+07 |
| 394052 | HAVEN BEHAVIORAL SVCS OF READING LLC | PH                  | interest_a7_booked       |   -1195           |
| 394053 | HAVEN BEHAVIORAL HOSP- PHILADELPHIA  | PH                  | interest_a7_booked       |   -5905           |
| 394062 | HAVEN BEHAVIORAL SVCS OF W CHESTER   | PH                  | interest_a7_booked       |   -7141           |
| 424015 | MIDLANDS BEHAVIORAL HEALTH HOSPITAL  | PH                  | interest_a7_booked       |     -35           |
| 442011 | SSH -NASHVILLE                       | LTCH                | interest_a7_booked       | -230886           |
| 442018 | SSH WEST TENNESSEE                   | LTCH                | interest_a7_booked       | -419259           |
| 450147 | DETAR HEALTHCARE SYSTEMS             | STH                 | interest_a7_booked       |  -67665           |
| 450674 | WOMANS HOSPITAL OF TEXAS             | STH                 | interest_a7_booked       |      -2.3337e+08  |
| 454110 | OCEANS BEHAV HOSP OF PERMIAN BASIN   | PH                  | interest_a7_booked       |   -5321           |
| 454117 | OCEANS BEHAVIORAL HOSPITAL OF LONGV  | PH                  | interest_a7_booked       |   -1496           |
| 454122 | OCEANS BEHAVIORAL HOSPITAL OF ABILEN | PH                  | interest_a7_booked       |   -3771           |
| 454150 | OCEANS BEHAVIORAL HOSPITAL WACO      | PH                  | interest_a7_booked       |   -2605           |
| 454155 | OCEANS BEHAVIORAL HOSPITAL CORPUS CH | PH                  | interest_a7_booked       |   -4691           |
| 504015 | SOUTH SOUND BEHAVIORAL HOSPITAL      | PH                  | interest_a7_booked       |    -414           |
| 512004 | SSH MORGANTOWN                       | LTCH                | interest_a7_booked       |  -63853           |
| 050055 | CPMC - MISSION BERNAL CAMPUS         | STH                 | interest_ws_a            |  -15705           |
| 050063 | HOLLYWOOD PRESBYTERIAN MEDICAL CNTR  | STH                 | interest_ws_a            | -960442           |
| 050234 | SHARP CORONADO HOSPITAL              | STH                 | interest_ws_a            | -709191           |
| 050305 | ALTA BATES MEDICAL CENTER            | STH                 | interest_ws_a            | -180372           |
| 050523 | SUTTER DELTA MEDICAL CENTER          | STH                 | interest_ws_a            |  -68119           |
| 050528 | MEMORIAL HOSPITAL - LOS BANOS        | STH                 | interest_ws_a            |  -60300           |
| 100151 | MAYO CLINIC FLORIDA                  | STH                 | interest_ws_a            | -282652           |
| 140007 | ST. JOSEPH MEDICAL CENTER - JOLIET   | STH                 | interest_ws_a            |  -44008           |
| 140117 | RESURRECTION MEDICAL CENTER          | STH                 | interest_ws_a            |   -4646           |
| 140180 | ST. MARYS HOSPITAL - NAZARETH        | STH                 | interest_ws_a            | -129049           |
| 140200 | ELMHURST MEMORIAL HOSPITAL           | STH                 | interest_ws_a            |     -17           |
| 140217 | SAINT JOSEPH HOSPITAL ELGIN          | STH                 | interest_ws_a            |   -3879           |
| 150090 | FRANCISCAN HEALTH - DYER             | STH                 | interest_ws_a            |  -38289           |
| 150109 | FRANCISCAN HEALTH LAFAYETTE          | STH                 | interest_ws_a            |  -34104           |
| 150126 | FRANCISCAN HEALTH CROWN POINT        | STH                 | interest_ws_a            | -413293           |
| 182002 | CONTINUING CARE HOSPITAL             | LTCH                | interest_ws_a            |   -2086           |
| 200033 | EASTERN MAINE MEDICAL CENTER         | STH                 | interest_ws_a            |   -4371           |
| 220175 | METROWEST MEDICAL CENTER             | STH                 | interest_ws_a            |  -37255           |
| 230277 | HURON VALLEY-SINAI HOSPITAL          | STH                 | interest_ws_a            |   -8499           |
| 261308 | WASHINGTON COUNTY MEMORIAL HOSPITAL  | CAH                 | interest_ws_a            |   -3768           |
| 310027 | TRINITAS HOSPITAL                    | STH                 | interest_ws_a            |   -5815           |
| 310029 | VIRTUA OUR LADY OF LOURDES HOSPITAL  | STH                 | interest_ws_a            |      -2.15371e+06 |
| 361318 | FOSTORIA COMMUNITY HOSPITAL          | CAH                 | interest_ws_a            |   -3197           |
| 390323 | ADVANCED SURGICAL HOSPITAL           | STH                 | interest_ws_a            |  -16227           |
| 450097 | HCA HOUSTON HEALTHCARE SOUTHEAST     | STH                 | interest_ws_a            |      -2.88885e+07 |
| 450107 | LAS PALMAS MEDICAL CENTER            | STH                 | interest_ws_a            |      -2.99099e+08 |
| 450647 | MEDICAL CITY DALLAS                  | STH                 | interest_ws_a            |      -4.28881e+08 |
| 450651 | MEDICAL CITY PLANO                   | STH                 | interest_ws_a            |      -1.81954e+08 |
| 450672 | MEDICAL CITY FORT WORTH              | STH                 | interest_ws_a            |      -3.99219e+07 |
| 450675 | MEDICAL CITY ARLINGTON               | STH                 | interest_ws_a            |      -3.81054e+07 |
| 450775 | HCA HOUSTON HEALTHCARE KINGWOOD      | STH                 | interest_ws_a            |      -1.42231e+07 |
| 100151 | MAYO CLINIC FLORIDA                  | STH                 | medicaid_net_revenue     |      -6.79502e+06 |
| 100167 | HCA FLORIDA MERCY HOSPITAL           | STH                 | medicaid_net_revenue     |      -5.14462e+06 |
| 100224 | HCA FLORIDA WOODMONT HOSPITAL        | STH                 | medicaid_net_revenue     |      -4.92962e+06 |
| 151310 | PARKVIEW WABASH HOSPITAL  INC.       | CAH                 | medicaid_net_revenue     | -227527           |
| 260176 | ST. LUKES DES PERES HOSPITAL         | STH                 | medicaid_net_revenue     |      -5.02528e+06 |
| 360266 | MOUNT CARMEL NEW ALBANY HOSPITAL     | STH                 | medicaid_net_revenue     |      -1.54925e+06 |
| 360367 | LAKE HEALTH BEACHWOOD MEDICAL CENTER | STH                 | medicaid_net_revenue     |      -1.42863e+06 |
| 370206 | OKLAHOMA SPINE HOSPITAL              | STH                 | medicaid_net_revenue     |  -71832           |
| 371330 | MANGUM REGIONAL MEDICAL CENTER       | CAH                 | medicaid_net_revenue     |      -3.31346e+06 |
| 490002 | RUSSELL COUNTY HOSPITAL              | STH                 | medicaid_net_revenue     |      -1.91145e+06 |
| 520205 | MOSH                                 | STH                 | medicaid_net_revenue     | -408493           |
| 520215 | MARSHFIELD MEDICAL CENTER - RIVER RE | STH                 | medicaid_net_revenue     |  -38703           |
| 010036 | ANDALUSIA REGIONAL HOSPITAL          | STH                 | mortgage_payable         |      -3.43118e+07 |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | mortgage_payable         | -208706           |
| 100002 | BETHESDA HOSPITAL                    | STH                 | mortgage_payable         |      -1           |
| 180029 | HAZARD ARH                           | STH                 | mortgage_payable         | -362127           |
| 190046 | TOURO INFIRMARY                      | STH                 | mortgage_payable         |      -4.09892e+07 |
| 200034 | ST. MARYS REGIONAL MEDICAL CENTER    | STH                 | mortgage_payable         |      -1.239e+06   |
| 231321 | BELL MEMORIAL HOSPITAL               | CAH                 | mortgage_payable         |      -2.51888e+07 |
| 231332 | BRONSON LAKEVIEW HOSPITAL            | CAH                 | mortgage_payable         |   -7506           |
| 250061 | YALOBUSHA GENERAL HOSPITAL           | STH                 | mortgage_payable         | -442259           |
| 290008 | NORTHEASTERN NEVADA REGIONAL HOSPITA | STH                 | mortgage_payable         |      -5.33779e+08 |
| 320018 | MEMORIAL MEDICAL CENTER              | STH                 | mortgage_payable         |      -7.47513e+08 |
| 340013 | RUTHERFORD HOSPITAL  INC.            | STH                 | mortgage_payable         |      -1.30711e+07 |
| 340016 | HARRIS REGIONAL HOSPITAL             | STH                 | mortgage_payable         |      -2.12627e+07 |
| 340184 | HAYWOOD REGIONAL MEDICAL CENTER      | STH                 | mortgage_payable         |      -1.83046e+07 |
| 361304 | GREENFIELD AREA MEDICAL CENTER       | CAH                 | mortgage_payable         |   -2430           |
| 361334 | PIKE COMMUNITY HOSPITAL              | CAH                 | mortgage_payable         |   -3248           |
| 390062 | NASON HOSPITAL                       | STH                 | mortgage_payable         |      -2.0942e+07  |
| 391302 | MEYERSDALE COMMUNITY HOSPITAL        | CAH                 | mortgage_payable         |      -4.07874e+06 |
| 391317 | MINERS HOSPITAL                      | CAH                 | mortgage_payable         |      -1.73053e+07 |
| 420010 | CAROLINA PINES REGIONAL MEDICAL CENT | STH                 | mortgage_payable         |      -2.9567e+07  |
| 440003 | SUMNER REGIONAL MEDICAL CENTER       | STH                 | mortgage_payable         |      -2.50376e+07 |
| 440068 | ATHENS REGIONAL MEDICAL CENTER       | STH                 | mortgage_payable         |      -2.39e+08    |
| 440187 | LIVINGSTON REGIONAL HOSPITAL         | STH                 | mortgage_payable         |      -3.39812e+07 |
| 441301 | TROUSDALE MEDICAL CENTER             | CAH                 | mortgage_payable         |      -3.65212e+06 |
| 450400 | PARKVIEW REGIONAL HOSPITAL           | STH                 | mortgage_payable         |      -1.32763e+07 |
| 450747 | PALESTINE REGIONAL MEDICAL CENTER    | STH                 | mortgage_payable         |      -1.81371e+08 |
| 510048 | LOGAN REGIONAL MEDICAL CENTER        | STH                 | mortgage_payable         |      -8.08924e+07 |
| 510070 | RALEIGH GENERAL HOSPITAL             | STH                 | mortgage_payable         |      -1.40075e+08 |
| 520116 | WATERTOWN REGIONAL MEDICAL CENTER    | STH                 | mortgage_payable         |      -3.98145e+07 |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | mortgage_payable         |  -37837           |
| 521326 | THEDACARE MEDICAL CENTER-NEW LONDON  | CAH                 | mortgage_payable         |  -67650           |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | mortgage_payable         |  -53450           |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | mortgage_payable         |   -3902           |
| 530008 | SAGE WEST HEALTH CARE                | STH                 | mortgage_payable         |      -2.35765e+08 |
| 530038 | SUBLETTE COUNTY HOSPITAL DISTRCIT    | STH                 | mortgage_payable         |  -71681           |
| 064024 | UHS OF DENVER INC                    | PH                  | net_patient_revenue      |      -3.37979e+07 |
| 093025 | NATIONAL REHABILITATION HOSPITAL     | RH                  | net_patient_revenue      |      -8.62608e+06 |
| 100236 | HCA FL FAWCETT HOSPITAL              | STH                 | net_patient_revenue      |      -2.02142e+09 |
| 104018 | LIFESTREAM BEHAVIORAL CENTER         | PH                  | net_patient_revenue      |      -1.66559e+07 |
| 232020 | MCLAREN BAY SPECIAL CARE             | LTCH                | net_patient_revenue      | -147916           |
| 240047 | ST. LUKES HOSPITAL OF DULUTH         | STH                 | net_patient_revenue      |      -1.13387e+09 |
| 241308 | ASPIRUS LAKE VIEW HOSPITAL           | CAH                 | net_patient_revenue      |      -2.20045e+07 |
| 370245 | CLINTON REGIONAL HOSPITAL            | STH                 | net_patient_revenue      |      -2.1394e+06  |
| 380091 | KAISER SUNNYSIDE MEDICAL CENTER      | STH                 | net_patient_revenue      |      -1           |
| 380103 | KAISER WESTSIDE MEDICAL CENTER       | STH                 | net_patient_revenue      |      -1           |
| 390032 | ALLE-KISKI MEDICAL CENTER            | STH                 | net_patient_revenue      |      -1.89137e+07 |
| 440159 | DELTA MEDICAL CENTER MEMPHIS         | STH                 | net_patient_revenue      |      -5.01708e+06 |
| 441323 | BIG SOUTH FORK MEDICAL CENTER        | CAH                 | net_patient_revenue      |      -1.19743e+06 |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | net_patient_revenue      |      -3.60516e+06 |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | net_patient_revenue      |      -2.63198e+07 |
| 520011 | LAKEVIEW MEDICAL CENTER OF RICE LAKE | STH                 | net_patient_revenue      |      -2.65321e+08 |
| 520066 | MERCY HEALTH SYSTEM CORPORATION      | STH                 | net_patient_revenue      |      -1.99296e+08 |
| 010112 | WHITFIELD REGIONAL HOSPITAL          | STH                 | notes_loans_short_term   | -695821           |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | notes_loans_short_term   |      -5.46646e+06 |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | notes_loans_short_term   |  -44681           |
| 050222 | SHARP CHULA VISTA MEDICAL CENTER     | STH                 | notes_loans_short_term   | -356366           |
| 050335 | ADVENTIST HEALTH SONORA              | STH                 | notes_loans_short_term   |  -32041           |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | notes_loans_short_term   |      -1.59514e+06 |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | notes_loans_short_term   |   -4211           |
| 070018 | GREENWICH HOSPITAL                   | STH                 | notes_loans_short_term   |   -1196           |
| 100057 | ADVENTHEALTH WATERMAN                | STH                 | notes_loans_short_term   |      -1.05336e+07 |
| 140251 | COMMUNITY FIRST MEDICAL CENTER       | STH                 | notes_loans_short_term   | -577394           |
| 141322 | LINCOLN MEMORIAL HOSPITAL            | CAH                 | notes_loans_short_term   |      -7.12955e+06 |
| 151319 | DEACONESS GIBSON                     | CAH                 | notes_loans_short_term   |      -1.11496e+06 |
| 171388 | BOB WILSON MEMORIAL HOSPITAL         | CAH                 | notes_loans_short_term   |   -7478           |
| 180139 | KENTUCKY RIVER MEDICAL CENTER        | STH                 | notes_loans_short_term   |  -11127           |
| 181334 | KENTUCKY RIVER MEDICAL CENTER        | CAH                 | notes_loans_short_term   |  -21991           |
| 190302 | OMEGA HOSPITAL LLC                   | STH                 | notes_loans_short_term   |  -73840           |
| 210027 | UPMC-WESTERN MARYLAND CORP           | STH                 | notes_loans_short_term   | -360772           |
| 220086 | BETH ISRAEL DEACONESS MEDICAL CENTER | STH                 | notes_loans_short_term   |      -1.12524e+08 |
| 241322 | INTL FALLS MEMORIAL HOSPITAL         | CAH                 | notes_loans_short_term   |   -3852           |
| 250061 | YALOBUSHA GENERAL HOSPITAL           | STH                 | notes_loans_short_term   |      -1.33498e+06 |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | notes_loans_short_term   |  -46055           |
| 260022 | NORTHEAST REGIONAL MEDICAL CENTER    | STH                 | notes_loans_short_term   | -174654           |
| 321309 | MIMBRES MEMORIAL HOSPITAL            | CAH                 | notes_loans_short_term   | -247428           |
| 330270 | HOSPITAL FOR SPECIAL SURGERY         | STH                 | notes_loans_short_term   |     -64           |
| 343028 | PEAK REHABILITATION HOSPITAL         | RH                  | notes_loans_short_term   |  -17621           |
| 363026 | HILLSIDE HOSPITAL                    | RH                  | notes_loans_short_term   |      -1.35629e+07 |
| 363039 | UNIVERSITY HOSPITALS AVON REHABILITA | RH                  | notes_loans_short_term   |   -5107           |
| 363049 | MERCY HEALTH REHABILITATION          | RH                  | notes_loans_short_term   |  -11275           |
| 370783 | ELKVIEW GENERAL HOSPITAL             | STH                 | notes_loans_short_term   |  -20919           |
| 371334 | CARNEGIE TRI-COUNTY MUNICIPAL HOSPIT | CAH                 | notes_loans_short_term   |   -2003           |
| 373033 | MERCY REHABILITATION HOSPITAL OKLAHO | RH                  | notes_loans_short_term   |   -3758           |
| 380017 | LEGACY GOOD SAMARITAN HOSPITAL       | STH                 | notes_loans_short_term   |      -1.22629e+07 |
| 380029 | SILVERTON HOSPITAL                   | STH                 | notes_loans_short_term   | -897341           |
| 393055 | ST. MARY REHABILITATION HOSPITAL     | RH                  | notes_loans_short_term   |   -6817           |
| 393307 | ST CHRISTOPHERS HOSPITAL FOR CHILDR  | CH                  | notes_loans_short_term   |      -2.77545e+06 |
| 394058 | BERWICK HOSPITAL CENTER              | PH                  | notes_loans_short_term   | -525624           |
| 420071 | SELF REGIONAL HEALTHCARE             | STH                 | notes_loans_short_term   |      -2.4965e+07  |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | notes_loans_short_term   |      -1.48343e+06 |
| 450011 | ST. JOSEPH REGIONAL HEALTH CENTER    | STH                 | notes_loans_short_term   |      -1.03318e+07 |
| 450698 | LAMB HEALTHCARE CENTER               | STH                 | notes_loans_short_term   |   -7054           |
| 450825 | CORNERSTONE REGIONAL HOSPITAL        | STH                 | notes_loans_short_term   | -224050           |
| 451343 | ELECTRA MEMORIAL HOSPITAL            | CAH                 | notes_loans_short_term   |  -21031           |
| 464014 | ASPEN GROVE BEHAVIORAL HOSPITAL      | PH                  | notes_loans_short_term   |  -38576           |
| 500007 | ISLAND HOSPITAL                      | STH                 | notes_loans_short_term   |  -10699           |
| 500150 | LEGACY SALMON CREEK HOSPITAL         | STH                 | notes_loans_short_term   | -133397           |
| 504002 | BHC FAIRFAX HOSPITAL                 | PH                  | notes_loans_short_term   |      -2.22182e+06 |
| 524002 | WINNEBAGO MENTAL HEALTH INSTITUTE    | PH                  | notes_loans_short_term   |      -4.16468e+07 |
| 670781 | ANSON GENERAL HOSPITAL               | STH                 | notes_loans_short_term   |   -2135           |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | notes_payable            |  -22178           |
| 010169 | ATMORE COMMUNITY HOSPITAL            | STH                 | notes_payable            |  -25949           |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | notes_payable            | -766668           |
| 033036 | MOUNTAIN VALLEY REGIONAL REHABILITAT | RH                  | notes_payable            |   -1106           |
| 050506 | ADVENTIST HEALTH SIERRA VISTA        | STH                 | notes_payable            |      -1.54985e+06 |
| 050633 | ADVENTIST HEALTH TWIN CITIES         | STH                 | notes_payable            |      -1.40108e+06 |
| 060023 | ST. MARYS REGIONAL HOSPITAL          | STH                 | notes_payable            |      -1           |
| 100057 | ADVENTHEALTH WATERMAN                | STH                 | notes_payable            |      -6.1464e+07  |
| 100131 | HCA FLORIDA AVENTURA HOSPITAL        | STH                 | notes_payable            |      -5.50465e+07 |
| 100204 | HCA FLORIDA NORTH FLORIDA HOSP       | STH                 | notes_payable            |      -1.03764e+09 |
| 100209 | HCA FLORIDA KENDALL HOSPITAL         | STH                 | notes_payable            |      -9.66008e+07 |
| 110036 | MEMORIAL HEALTH UNIV MED CENTER      | STH                 | notes_payable            |  -61011           |
| 150009 | CLARK MEMORIAL HOSPITAL              | STH                 | notes_payable            | -345366           |
| 153037 | SOUTHERN INDIANA REHAB HOSPITAL      | RH                  | notes_payable            |   -1602           |
| 171335 | STEVENS COUNTY HOSPITAL              | CAH                 | notes_payable            |     -90           |
| 190026 | RAPIDES REGIONAL MEDICAL CENTER      | STH                 | notes_payable            |   -9339           |
| 190208 | EAST CARROLL PARISH HOSPITAL         | STH                 | notes_payable            | -147365           |
| 191304 | NORTH CADDO MEDICAL CENTER           | CAH                 | notes_payable            | -914224           |
| 194087 | FREEDOM BEHAVIORAL HOSPITAL OF MONRO | PH                  | notes_payable            |  -49208           |
| 210027 | UPMC-WESTERN MARYLAND CORP           | STH                 | notes_payable            | -135122           |
| 241303 | SANFORD HOSPITAL TRACY               | CAH                 | notes_payable            |  -32112           |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | notes_payable            |  -29846           |
| 261303 | COMMUNITY HOSPITAL ASSOCIATION  INC. | CAH                 | notes_payable            | -131491           |
| 300005 | CONCORD HOSPITAL - LACONIA           | STH                 | notes_payable            | -403659           |
| 321307 | MINER OF COLFAX MEDICAL CENTER       | CAH                 | notes_payable            | -338986           |
| 323032 | REHABILITATION HOSPITAL OF SOUTHERN  | RH                  | notes_payable            |      -2.00199e+06 |
| 364064 | SUNRISEVISTA HEALTH AND WELLNESS     | PH                  | notes_payable            |      -1.92591e+07 |
| 370206 | OKLAHOMA SPINE HOSPITAL              | STH                 | notes_payable            |      -2.90869e+06 |
| 390002 | UPMC MCKEESPORT                      | STH                 | notes_payable            |  -17607           |
| 390323 | ADVANCED SURGICAL HOSPITAL           | STH                 | notes_payable            |    -967           |
| 420009 | OCONEE MEMORIAL HOSPITAL             | STH                 | notes_payable            |  -92762           |
| 420033 | PH GREER MEMORIAL HOSPITAL           | STH                 | notes_payable            | -123183           |
| 420037 | PH HILLCREST HOSPITAL                | STH                 | notes_payable            | -186738           |
| 420086 | PRISMA HEALTH BAPTIST HOSPITAL       | STH                 | notes_payable            | -145477           |
| 420102 | PH PATEWOOD HOSPITAL                 | STH                 | notes_payable            | -255727           |
| 420106 | PH BAPTIST PARKRIDGE HOSPITAL        | STH                 | notes_payable            |  -16270           |
| 430097 | SANFORD ABERDEEN MEDICAL CENTER      | STH                 | notes_payable            |      -1           |
| 440059 | COOKEVILLE REGIONAL MEDICAL CENTER   | STH                 | notes_payable            |      -4.6394e+07  |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | notes_payable            |      -1.13779e+07 |
| 450163 | CHRISTUS SPOHN KLEBERG MEMORIAL HOSP | STH                 | notes_payable            |      -1.8763e+06  |
| 450237 | SANTA ROSA HEALTHCARE                | STH                 | notes_payable            |      -1.88032e+07 |
| 450272 | CHRISTUS SANTA ROSA - SAN MARCOS     | STH                 | notes_payable            | -426796           |
| 450462 | TEXAS HEALTH DALLAS                  | STH                 | notes_payable            |  -69007           |
| 450747 | PALESTINE REGIONAL MEDICAL CENTER    | STH                 | notes_payable            |      -1           |
| 451311 | SWEENY COMMUNITY HOSPITAL            | CAH                 | notes_payable            |  -44522           |
| 451351 | LYNN COUNTY HOSPITAL                 | CAH                 | notes_payable            |  -96601           |
| 453092 | SOUTH TEXAS REHABILITATION HOSPITAL  | RH                  | notes_payable            |    -581           |
| 511314 | POCAHONTAS MEMORIAL HOSPITAL         | CAH                 | notes_payable            | -195219           |
| 520083 | ST. MARYS HOSPITAL                   | STH                 | notes_payable            |      -1.65633e+06 |
| 533027 | ELKHORN VALLEY REHABILITATION HOSPIT | RH                  | notes_payable            |     -94           |
| 150046 | TERRE HAUTE REGIONAL                 | STH                 | operating_expense        |      -1.97862e+07 |
| 054144 | LANGLEY PORTER PSYCHIATRIC HOSPITAL  | PH                  | temp_investments         |      -1.49496e+08 |
| 063035 | DENVER REGIONAL REHABILITATION HOSPI | RH                  | temp_investments         |   -1006           |
| 070029 | BRISTOL HOSPITAL  INC                | STH                 | temp_investments         |      -5.15584e+06 |
| 150012 | ST. JOSEPHS REG MED CENTER S. BEND   | STH                 | temp_investments         |      -9.15355e+07 |
| 190041 | CHRISTUS SHREVEPORT-BOSSIER HEALTH S | STH                 | temp_investments         |    -670           |
| 190111 | WILLIS-KNIGHTON HEALTH SYSTEMS       | STH                 | temp_investments         |   -3080           |
| 191301 | UNION GENERAL HOSPITAL  INC.         | CAH                 | temp_investments         |  -74610           |
| 194083 | FREEDOM BEHAVIORAL HOSPITAL OF BASTR | PH                  | temp_investments         | -214204           |
| 220015 | COOLEY DICKINSON HOSPITAL            | STH                 | temp_investments         |      -1.02975e+07 |
| 220119 | FAULKNER HOSPITAL                    | STH                 | temp_investments         |      -5.25479e+06 |
| 220177 | NANTUCKET COTTAGE HOSPITAL           | STH                 | temp_investments         |      -5.49723e+06 |
| 223032 | REHAB HOSPITAL OF CAPE & ISLANDS     | RH                  | temp_investments         |      -1.08594e+06 |
| 224007 | MCLEAN HOSPITAL                      | PH                  | temp_investments         |      -6.13195e+07 |
| 250102 | MS BAPTIST MEDICAL CENTER            | STH                 | temp_investments         |      -7.92724e+06 |
| 260141 | UNIV OF MISSOURI HEALTH CARE         | STH                 | temp_investments         |   -1306           |
| 280132 | BELLEVUE MEDICAL CENTER              | STH                 | temp_investments         |  -74995           |
| 310057 | VIRTUA MOUNT HOLLY HOSPITAL          | STH                 | temp_investments         | -276760           |
| 310061 | VIRTUA WILLINGBORO HOSPITAL          | STH                 | temp_investments         | -152461           |
| 360010 | UNION HOSPITAL ASSOCIATION           | STH                 | temp_investments         |      -1.24154e+08 |
| 360036 | WOOSTER COMMUNITY HOSPITAL           | STH                 | temp_investments         |      -2.62663e+07 |
| 360082 | EUCLID HOSPITAL                      | STH                 | temp_investments         |      -9.00648e+07 |
| 360144 | SOUTH POINTE HOSPITAL                | STH                 | temp_investments         |      -1.32412e+08 |
| 450054 | SCOTT AND WHITE MEMORIAL HOSPITAL    | STH                 | temp_investments         |    -477           |
| 520063 | ST. JOSEPHS COMM. HOSPT.             | STH                 | temp_investments         | -131365           |
| 531313 | STAR VALLEY HOSPITAL                 | CAH                 | temp_investments         | -746532           |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | total_assets             | -552647           |
| 010012 | DEKALB REGIONAL MEDICAL CENTER       | STH                 | total_assets             |      -1.73436e+06 |
| 010085 | DECATUR MORGAN - DECATUR CAMPUS      | STH                 | total_assets             |      -2.66977e+06 |
| 030069 | HAVASU REGIONAL MEDICAL CENTER       | STH                 | total_assets             |      -4.54407e+08 |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | total_assets             |      -8.2223e+06  |
| 040007 | ST VINCENT INFIRMARY MEDICAL CENTER  | STH                 | total_assets             |      -1.50014e+08 |
| 050136 | PETALUMA VALLEY HOSPITAL             | STH                 | total_assets             |      -1.94795e+07 |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | total_assets             |      -3.63758e+07 |
| 054009 | RESNICK NEUROPSYCHIATRIC HOSPITAL AT | PH                  | total_assets             |      -2.418e+07   |
| 054144 | LANGLEY PORTER PSYCHIATRIC HOSPITAL  | PH                  | total_assets             |      -1.26899e+08 |
| 060009 | IH LUTHERAN HOSPITAL                 | STH                 | total_assets             |      -5.79456e+07 |
| 060129 | UCHEALTH BROOMFIELD HOSPITAL         | STH                 | total_assets             |      -2.77115e+07 |
| 060130 | UCHEALTH GRANDVIEW HOSPITAL          | STH                 | total_assets             |      -2.81006e+07 |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  | total_assets             |      -2.18763e+07 |
| 100047 | BAYFRONT HEALTH PUNTA GORDA          | STH                 | total_assets             |      -2.09693e+08 |
| 100063 | MORTON PLANT NORTH BAY HOSPITAL      | STH                 | total_assets             |      -2.01925e+07 |
| 100362 | BAYCARE HOSPITAL WESLEY CHAPEL       | STH                 | total_assets             |      -2.5664e+07  |
| 102020 | SSH -TALLAHASSEE  INC.               | LTCH                | total_assets             |      -2.34873e+07 |
| 102023 | SSH - PALM BEACH  LLC                | LTCH                | total_assets             |      -2.86455e+07 |
| 102028 | SSH - THE VILLAGES                   | LTCH                | total_assets             |      -4.00074e+06 |
| 102029 | SSH - FORT MYERS                     | LTCH                | total_assets             |      -1.13726e+07 |
| 110252 | NORTHSIDE HOSPITAL - DULUTH          | STH                 | total_assets             |      -3.73214e+07 |
| 112006 | EMORY LONG TERM ACUTE CARE           | LTCH                | total_assets             |      -2.31756e+07 |
| 130028 | PORTNEUF MEDICAL CENTER              | STH                 | total_assets             |      -2.55689e+08 |
| 140052 | OSF SAINT ANTHONYS HEALTH CENTER     | STH                 | total_assets             |      -8.40305e+07 |
| 140093 | OSF SACRED HEART MEDICAL CENTER      | STH                 | total_assets             |      -8.62773e+07 |
| 140113 | OSF HEART OF MARY MEDICAL CENTER     | STH                 | total_assets             |      -1.25889e+08 |
| 140172 | FRANCISCAN ST. JAMES HEALTH          | STH                 | total_assets             |      -1.56596e+08 |
| 150069 | KINGS DAUGHTERS HOSPITAL             | STH                 | total_assets             |      -5.97884e+07 |
| 151334 | SCOTT MEMORIAL HOSPITAL              | CAH                 | total_assets             |      -1.81171e+07 |
| 152014 | SSH - EVANSVILLE  LLC.               | LTCH                | total_assets             |      -1.28016e+07 |
| 162001 | SSH - QUAD CITIES  INC.              | LTCH                | total_assets             |      -2.16497e+07 |
| 172005 | SSH - KANSAS CITY                    | LTCH                | total_assets             |      -1.74621e+06 |
| 180066 | THE MEDICAL CENTER AT RUSSELLVILLE   | STH                 | total_assets             |      -2.2753e+06  |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | total_assets             |      -1.10038e+07 |
| 200041 | INLAND HOSPITAL                      | STH                 | total_assets             |      -3.39416e+07 |
| 230779 | STURGIS HOSPITAL  INC.               | STH                 | total_assets             |      -3.0187e+06  |
| 250085 | MARION GENERAL HOSPITAL              | STH                 | total_assets             |      -2.76089e+07 |
| 250780 | JEFFERSON COUNTY HOSPITAL            | STH                 | total_assets             |      -6.81941e+06 |
| 251319 | UNIVERSITY HOSPITAL & CLINICS - HOLM | CAH                 | total_assets             |      -2.4213e+06  |
| 252003 | SSH - BELHAVEN                       | LTCH                | total_assets             |      -1.32586e+06 |
| 252005 | SSH - GULF COAST                     | LTCH                | total_assets             |      -5.62495e+06 |
| 252007 | SSH - JACKSON INC                    | LTCH                | total_assets             |      -7.44653e+06 |
| 262017 | SSH - SPRINGFIELD INC.               | LTCH                | total_assets             |      -2.38901e+06 |
| 262019 | HEARTLAND LONG TERM ACUTE CARE HOSPI | LTCH                | total_assets             |      -1.22627e+07 |
| 340129 | LAKE NORMAN REGIONAL MEDICAL CENTER  | STH                 | total_assets             |      -1.74343e+08 |
| 340166 | ATRIUM HEALTH UNIVERSITY CITY        | STH                 | total_assets             |      -4.74717e+07 |
| 341328 | MURPHY MEDICAL CENTER                | CAH                 | total_assets             |      -1.93508e+07 |
| 342018 | SSH - DURHAM                         | LTCH                | total_assets             |      -4.4119e+06  |
| 360010 | UNION HOSPITAL ASSOCIATION           | STH                 | total_assets             |      -2.38869e+07 |
| 360082 | EUCLID HOSPITAL                      | STH                 | total_assets             |      -3.77361e+07 |
| 360144 | SOUTH POINTE HOSPITAL                | STH                 | total_assets             |      -3.14441e+07 |
| 360172 | MERCY HEALTH-REGIONAL MEDICAL CENTER | STH                 | total_assets             |      -1.25244e+08 |
| 370004 | INTEGRIS MIAMI HOSPITAL              | STH                 | total_assets             |      -3.74554e+07 |
| 372007 | SSH - TULSA / MIDTOWN LLC            | LTCH                | total_assets             |      -1.4441e+07  |
| 380007 | LEGACY EMANUEL HOSPITAL & HEALTH CTR | STH                 | total_assets             |      -6.29645e+08 |
| 380029 | SILVERTON HOSPITAL                   | STH                 | total_assets             |      -1.64662e+07 |
| 390123 | POTTSTOWN MEMORIAL MEDICAL CENTER    | STH                 | total_assets             |      -2.04547e+08 |
| 390127 | PHOENIXVILLE HOSPITAL                | STH                 | total_assets             |      -8.00753e+07 |
| 390233 | UPMC HANOVER                         | STH                 | total_assets             |      -4.51898e+06 |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 | total_assets             |      -1.00618e+07 |
| 440780 | WAYNE MEDICAL CENTER                 | STH                 | total_assets             |      -9.62836e+06 |
| 450035 | ST JOSEPH MEDICAL CENTER             | STH                 | total_assets             | -681397           |
| 450051 | METHODIST DALLAS MEDICAL CENTER      | STH                 | total_assets             |      -1.0248e+08  |
| 450194 | UT HEALTH EAST TEXAS JACKSONVILLE    | STH                 | total_assets             |      -2.56942e+06 |
| 450210 | UT HEALTH EAST TEXAS CARTHAGE HOSPIT | STH                 | total_assets             | -615318           |
| 450537 | METHODIST RICHARDSON MEDICAL CENTER  | STH                 | total_assets             |      -4.60028e+07 |
| 450723 | METHODIST CHARLTON MEDICAL CENTER    | STH                 | total_assets             |      -6.27143e+07 |
| 451367 | UT HEALTH EAST TEXAS PITTSBURG       | CAH                 | total_assets             |      -2.82145e+06 |
| 452022 | SSH - DALLAS  INC.                   | LTCH                | total_assets             |      -7.17832e+06 |
| 453036 | BAYLOR INSTITUTE FOR REHABILITATION  | RH                  | total_assets             |      -2.61196e+08 |
| 453317 | COOK CHILDRENS MEDICAL CENTER PROSPE | CH                  | total_assets             |      -7.57077e+07 |
| 454000 | BIG SPRING STATE HOSPITAL            | PH                  | total_assets             |      -3.28047e+08 |
| 454006 | TERRELL STATE HOSPITAL               | PH                  | total_assets             |      -5.59735e+08 |
| 454008 | NTSH - WITCHITA FALLS & VERNON       | PH                  | total_assets             |      -1.09724e+09 |
| 454009 | RUSK STATE HOSPITAL                  | PH                  | total_assets             |      -9.63957e+07 |
| 454011 | SAN ANTONIO STATE HOSPITAL           | PH                  | total_assets             |      -5.65365e+08 |
| 454050 | GLEN OAKS HOSPITAL                   | PH                  | total_assets             | -173573           |
| 454064 | RIVER CREST HOSPITAL                 | PH                  | total_assets             |      -3.70295e+06 |
| 454084 | AUSTIN STATE HOSPITAL                | PH                  | total_assets             |      -5.6389e+08  |
| 454088 | RIO GRANDE STATE CENTER              | PH                  | total_assets             |      -1.65668e+08 |
| 454100 | EL PASO PSYCHIATRIC CENTER           | PH                  | total_assets             |      -1.60224e+08 |
| 454154 | OCEANS BEHAVIORAL HOSPITAL AMARILLO  | PH                  | total_assets             |      -1.65033e+06 |
| 500015 | MULTICARE AUBURN MEDICAL CENTER      | STH                 | total_assets             |      -1.92986e+08 |
| 500044 | DEACONESS MEDICAL CENTER             | STH                 | total_assets             |      -4.58269e+08 |
| 500079 | GOOD SAMARITAN HOSPITAL              | STH                 | total_assets             |      -2.94361e+08 |
| 500108 | ST JOSEPH MEDICAL CENTER             | STH                 | total_assets             |      -3.0253e+07  |
| 500119 | VALLEY HOSPITAL & MEDICAL CENTER     | STH                 | total_assets             |      -9.57978e+07 |
| 500129 | TACOMA GENERAL ALLENMORE HOSPITAL    | STH                 | total_assets             |      -1.35373e+09 |
| 500139 | CAPITAL MEDICAL CENTER               | STH                 | total_assets             |      -2.08182e+07 |
| 500154 | MULTICARE COVINGTON MEDICAL CENTER   | STH                 | total_assets             |      -8.56864e+06 |
| 503301 | MARY BRIDGE CHILDRENS HOSP & HLT CT  | CH                  | total_assets             |      -2.42458e+07 |
| 510062 | BECKLEY ARH                          | STH                 | total_assets             |      -9.8388e+06  |
| 511310 | SUMMERS COUNTY ARH                   | CAH                 | total_assets             |      -1.85041e+06 |
| 520107 | HOLY FAMILY MEMORIAL INC             | STH                 | total_assets             |      -1.63623e+07 |
| 520206 | AURORA MEDICAL CENTER - SUMMIT       | STH                 | total_assets             |      -2.24368e+08 |
| 520214 | ASCENSION WISCONSIN EMERUS MENOMONEE | STH                 | total_assets             |      -8.82159e+06 |
| 522005 | LAKEVIEW SPECIALTY HOSPT & REHAB     | LTCH                | total_assets             | -695859           |
| 522008 | SSH - MADISON                        | LTCH                | total_assets             |      -7.99118e+06 |
| 670023 | METHODIST MANSFIELD MEDICAL CENTER   | STH                 | total_assets             |      -8.07873e+07 |
| 670053 | ST. LUKES SUGAR LAND HOSPITAL        | STH                 | total_assets             |      -1.22562e+08 |
| 670075 | ST LUKES HOSPITAL AT THE VINTAGE     | STH                 | total_assets             |      -9.66472e+07 |
| 670125 | TEXAS CENTER FOR INFECTIOUS DISEASE  | STH                 | total_assets             |      -8.85532e+07 |
| 670335 | UT HEALTH SAN ANTONIO MULTISPECIALTY | STH                 | total_assets             |      -2.61112e+07 |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | total_fixed_assets       |  -62650           |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | total_fixed_assets       |      -2.79808e+06 |
| 050308 | EL CAMINO HOSPITAL                   | STH                 | total_fixed_assets       |      -9.37617e+08 |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | total_fixed_assets       |      -4.37778e+06 |
| 050684 | MENIFEE VALLEY MEDICAL CENTER        | STH                 | total_fixed_assets       | -469539           |
| 050783 | COLUSA MEDICAL CENTER                | STH                 | total_fixed_assets       |  -71187           |
| 140049 | WEST SUBURBAN HOSP MED CTR           | STH                 | total_fixed_assets       |  -82526           |
| 150046 | TERRE HAUTE REGIONAL                 | STH                 | total_fixed_assets       | -113022           |
| 190014 | OCHSNER ST. MARY                     | STH                 | total_fixed_assets       |      -1.4024e+06  |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | total_fixed_assets       |      -2.28176e+07 |
| 190318 | ACADIAN MEDICAL CENTER               | STH                 | total_fixed_assets       |      -7.81363e+06 |
| 220086 | BETH ISRAEL DEACONESS MEDICAL CENTER | STH                 | total_fixed_assets       |      -1.0437e+08  |
| 222046 | VIBRA HOSPITAL OF WESTERN MASSACHUSE | LTCH                | total_fixed_assets       |      -2.15182e+06 |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | total_fixed_assets       |      -2.33843e+06 |
| 340166 | ATRIUM HEALTH UNIVERSITY CITY        | STH                 | total_fixed_assets       |      -1.14571e+08 |
| 352005 | VIBRA HOSPITAL OF CENTRAL DAKOTAS  L | LTCH                | total_fixed_assets       |  -72776           |
| 390185 | LEHIGH VALLEY HOSPITAL-HAZLETON      | STH                 | total_fixed_assets       |      -6.68615e+08 |
| 420018 | PRISMA HEALTH RICHLAND HOSPITAL      | STH                 | total_fixed_assets       |      -3.26647e+07 |
| 420086 | PRISMA HEALTH BAPTIST HOSPITAL       | STH                 | total_fixed_assets       |      -1.08288e+07 |
| 422008 | PH N GREENVILLE LT ACUTE CARE HOSP   | LTCH                | total_fixed_assets       | -243093           |
| 430091 | BLACK HILLS SURGICAL HOSPITAL LLP    | STH                 | total_fixed_assets       |      -1.57678e+07 |
| 450035 | ST JOSEPH MEDICAL CENTER             | STH                 | total_fixed_assets       | -461948           |
| 504009 | NAVOS                                | PH                  | total_fixed_assets       | -159036           |
| 511310 | SUMMERS COUNTY ARH                   | CAH                 | total_fixed_assets       |      -2.96822e+06 |
| 673081 | REUNION REHABILITATION HOSPITAL ARLI | RH                  | total_fixed_assets       |      -1.78945e+06 |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | total_lt_liabilities     |  -22178           |
| 010036 | ANDALUSIA REGIONAL HOSPITAL          | STH                 | total_lt_liabilities     |      -3.43118e+07 |
| 010149 | BAPTIST MEDICAL CENTER EAST          | STH                 | total_lt_liabilities     |      -1.8826e+08  |
| 014015 | BEACON CHILDRENS HOSPITAL            | PH                  | total_lt_liabilities     | -984742           |
| 014016 | THE SANCTUARY AT THE WOODLANDS       | PH                  | total_lt_liabilities     | -399571           |
| 020017 | ALASKA REGIONAL HOSPITAL             | STH                 | total_lt_liabilities     |      -1.08872e+09 |
| 021301 | PROVIDENCE VALDEZ MEDICAL CENTER     | CAH                 | total_lt_liabilities     |  -12144           |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | total_lt_liabilities     |      -3.44897e+06 |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | total_lt_liabilities     |      -2.40669e+06 |
| 030147 | BANNER OCOTILLO MEDICAL CENTER       | STH                 | total_lt_liabilities     | -367859           |
| 031304 | PAGE HOSPITAL                        | CAH                 | total_lt_liabilities     |   -5256           |
| 034022 | ACADIA SONORA BEHAVIORAL HOSPITAL    | PH                  | total_lt_liabilities     |      -4.56495e+07 |
| 034029 | OASIS BEHAVIORAL HEALTH              | PH                  | total_lt_liabilities     |      -5.16795e+07 |
| 050022 | RIVERSIDE COMMUNITY HOSPITAL         | STH                 | total_lt_liabilities     |      -1.33899e+09 |
| 050329 | CORONA REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -3.81746e+06 |
| 050380 | GOOD SAMARITAN HOSPITAL              | STH                 | total_lt_liabilities     |      -1.12685e+09 |
| 050481 | WEST HILLS HOSPITAL                  | STH                 | total_lt_liabilities     |      -5.20864e+08 |
| 050549 | LOS ROBLES HOSPITAL AND MEDICAL CTN. | STH                 | total_lt_liabilities     |      -6.85954e+08 |
| 050701 | SOUTHWEST HEALTHCARE SYSTEM          | STH                 | total_lt_liabilities     |      -9.25595e+07 |
| 050775 | TEMECULA VALLEY HOSPITAL             | STH                 | total_lt_liabilities     |      -8.47321e+07 |
| 052032 | KINDRED HOSPITAL LOS ANGELES         | LTCH                | total_lt_liabilities     |      -5.36042e+06 |
| 052039 | KINDRED HOSPITAL BREA                | LTCH                | total_lt_liabilities     |      -2.30879e+07 |
| 052045 | KINDRED HOSPITAL BALDWIN PARK        | LTCH                | total_lt_liabilities     |      -4.33664e+07 |
| 053032 | SAN JOAQUIN VALLEY REHAB HOSPITAL    | RH                  | total_lt_liabilities     | -642763           |
| 054032 | ALHAMBRA                             | PH                  | total_lt_liabilities     |      -1.39804e+08 |
| 054130 | PACIFIC GROVE HOSPITAL               | PH                  | total_lt_liabilities     |      -5.84502e+06 |
| 054154 | SAN JOSE BEHAVIORAL HEALTH           | PH                  | total_lt_liabilities     |      -4.50226e+07 |
| 060014 | PRESBYTERIAN ST. LUKES MEDICAL CENT  | STH                 | total_lt_liabilities     |      -7.10511e+07 |
| 060032 | HCA HEALTHONE ROSE                   | STH                 | total_lt_liabilities     |      -7.5518e+07  |
| 060034 | SWEDISH MEDICAL CENTER               | STH                 | total_lt_liabilities     |      -9.10009e+07 |
| 060065 | HCA HEALTHONE MOUNTAIN RIDGE         | STH                 | total_lt_liabilities     |      -2.25731e+07 |
| 060100 | THE MEDICAL CENTER OF AURORA         | STH                 | total_lt_liabilities     |      -3.98806e+07 |
| 060112 | SKY RIDGE MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -3.40133e+07 |
| 062009 | KINDRED HOSPITAL DENVER              | LTCH                | total_lt_liabilities     |      -1.19153e+07 |
| 062013 | KINDRED HOSPITAL AURORA              | LTCH                | total_lt_liabilities     |      -2.56409e+07 |
| 063027 | SPALDING REHAB HOSPITAL              | RH                  | total_lt_liabilities     |      -1.29636e+08 |
| 064003 | COLORADO MENTAL HEALTH INST-FT LOGAN | PH                  | total_lt_liabilities     |   -1275           |
| 074016 | MASONICARE HEALTH CENTER             | PH                  | total_lt_liabilities     |      -3.59365e+06 |
| 084003 | MEADOW WOOD HOSPITAL                 | PH                  | total_lt_liabilities     |      -2.4216e+07  |
| 090001 | GEORGE WASHINGTON UNIV HOSPITAL      | STH                 | total_lt_liabilities     |      -2.85137e+08 |
| 100054 | TWIN CITIES HOSPITAL                 | STH                 | total_lt_liabilities     |      -1.51215e+08 |
| 100057 | ADVENTHEALTH WATERMAN                | STH                 | total_lt_liabilities     |      -6.1464e+07  |
| 100080 | HCA FLORIDA JFK HOSPITAL             | STH                 | total_lt_liabilities     |      -3.30848e+08 |
| 100110 | OSCEOLA REGIONAL MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -1.02029e+09 |
| 100131 | HCA FLORIDA AVENTURA HOSPITAL        | STH                 | total_lt_liabilities     |      -1.45423e+09 |
| 100156 | HCA FLORIDA LAKE CITY HOSPITAL       | STH                 | total_lt_liabilities     |      -1.83453e+08 |
| 100161 | HCA FLORIDA LAKE MONROE HOSPITAL     | STH                 | total_lt_liabilities     |      -1.87493e+08 |
| 100166 | HCA FLORIDA SARASOTA DOCTORS HOSPITA | STH                 | total_lt_liabilities     |      -3.01051e+08 |
| 100167 | HCA FLORIDA MERCY HOSPITAL           | STH                 | total_lt_liabilities     |      -1.18901e+07 |
| 100179 | HCA FL MEMORIAL HOSP. JACKSONVILLE   | STH                 | total_lt_liabilities     |      -1.77642e+09 |
| 100180 | ST. PETERSBURG GENERAL               | STH                 | total_lt_liabilities     |      -2.28637e+08 |
| 100189 | HCA FLORIDA NORTHWEST HOSPITAL       | STH                 | total_lt_liabilities     |      -4.24238e+08 |
| 100204 | HCA FLORIDA NORTH FLORIDA HOSP       | STH                 | total_lt_liabilities     |      -1.0266e+09  |
| 100209 | HCA FLORIDA KENDALL HOSPITAL         | STH                 | total_lt_liabilities     |      -2.1519e+09  |
| 100212 | HCA FLORIDA OCALA HOSPITAL           | STH                 | total_lt_liabilities     |      -7.47905e+08 |
| 100213 | HCA FLORIDA BLAKE HOSPITAL           | STH                 | total_lt_liabilities     |      -4.859e+08   |
| 100223 | HCA FL FT WALTON-DESTIN HOSP         | STH                 | total_lt_liabilities     |      -7.63478e+08 |
| 100224 | HCA FLORIDA WOODMONT HOSPITAL        | STH                 | total_lt_liabilities     |      -4.97425e+08 |
| 100226 | HCA FLORIDA ORANGE PARK HOSPITAL     | STH                 | total_lt_liabilities     |      -5.05055e+08 |
| 100228 | HCA FLORIDA WESTSIDE HOSPITAL        | STH                 | total_lt_liabilities     |      -1.05778e+09 |
| 100231 | WEST FLORIDA HOSPITAL                | STH                 | total_lt_liabilities     |      -6.63469e+08 |
| 100232 | HCA FLORIDA PUTNAM HOSPITAL          | STH                 | total_lt_liabilities     |      -1.53278e+07 |
| 100236 | HCA FL FAWCETT HOSPITAL              | STH                 | total_lt_liabilities     |      -7.49271e+07 |
| 100238 | HCA FLORIDA NORTHSIDE HOSPITAL       | STH                 | total_lt_liabilities     |      -1.86939e+08 |
| 100242 | HCA FLORIDA GULF COAST HOSPITAL      | STH                 | total_lt_liabilities     |      -5.0576e+08  |
| 100243 | HCA FLORIDA BRANDON HOSPITAL         | STH                 | total_lt_liabilities     |      -1.99215e+09 |
| 100246 | HCA FL LAWNWOOD HOSPITAL             | STH                 | total_lt_liabilities     |      -9.04877e+08 |
| 100248 | HCA FLORIDA LARGO HOSPITAL           | STH                 | total_lt_liabilities     |      -6.85769e+08 |
| 100252 | RAULERSON HOSPITAL                   | STH                 | total_lt_liabilities     |      -3.62865e+08 |
| 100254 | HCA FLORIDA CAPITAL HOSPITAL         | STH                 | total_lt_liabilities     |      -6.84919e+08 |
| 100256 | HCA FLORIDA BAYONET POINT HOSPITAL   | STH                 | total_lt_liabilities     |      -1.09305e+09 |
| 100260 | HCA FLORIDA ST. LUCIE HOSPITAL       | STH                 | total_lt_liabilities     |      -1.08046e+09 |
| 100264 | HCA FLORIDA OAK HILL HOSPITAL        | STH                 | total_lt_liabilities     |      -8.95898e+08 |
| 100267 | ENGLEWOOD COMMUNITY HOSPITAL         | STH                 | total_lt_liabilities     |      -3.39979e+07 |
| 100269 | HCA FLORIDA PALMS WEST HOSPITAL      | STH                 | total_lt_liabilities     |      -6.03428e+08 |
| 100275 | WELLINGTON REGL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -2.36298e+07 |
| 100299 | LAKEWOOD RANCH MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -2.65703e+06 |
| 100320 | HCA FLORIDA POINCIANA HOSPITAL       | STH                 | total_lt_liabilities     |      -3.80926e+07 |
| 100350 | UCF LAKE NONA HOSPITAL               | STH                 | total_lt_liabilities     |      -7.42005e+07 |
| 102019 | KINDRED HOSPITAL OCALA               | LTCH                | total_lt_liabilities     |      -1.15755e+06 |
| 102025 | KINDRED HOSPITAL THE PALM BEACHES    | LTCH                | total_lt_liabilities     | -520286           |
| 102027 | KINDRED HOSPITAL MELBOURNE           | LTCH                | total_lt_liabilities     |      -1.91224e+06 |
| 104072 | CENTRAL FLORIDA BEHAVIORAL HEALTH    | PH                  | total_lt_liabilities     |      -2.62795e+07 |
| 104073 | EMERALD COAST BEHAVIORAL HOSPITAL    | PH                  | total_lt_liabilities     |      -1.06738e+07 |
| 104074 | PARK ROYAL HOSPITAL                  | PH                  | total_lt_liabilities     |      -2.01728e+07 |
| 104081 | OGLETHORPE OF ORLANDO  INC.          | PH                  | total_lt_liabilities     |      -1.198e+07   |
| 110125 | FAIRVIEW PARK HOSPITAL               | STH                 | total_lt_liabilities     |      -1.64465e+08 |
| 110177 | DOCTORS HOSPITAL OF AUGUSTA          | STH                 | total_lt_liabilities     |      -8.52972e+08 |
| 112000 | ROOSEVELT WARM SPRINGS LTAC HOSPITAL | LTCH                | total_lt_liabilities     |    -476           |
| 112017 | LANDMARK HOSPITAL OF ATHENS  LLC     | LTCH                | total_lt_liabilities     |      -1.25736e+07 |
| 114036 | ACADIA GREENLEAF HOSPITAL            | PH                  | total_lt_liabilities     |      -2.055e+07   |
| 121307 | HALE HOOLA HAMAKUA                   | CAH                 | total_lt_liabilities     |      -1.17444e+07 |
| 130014 | WEST VALLEY MEDICAL CENTER           | STH                 | total_lt_liabilities     |      -1.97665e+08 |
| 130018 | EASTERN IDAHO REGIONAL MEDICAL CENTE | STH                 | total_lt_liabilities     |      -1.33326e+09 |
| 130028 | PORTNEUF MEDICAL CENTER              | STH                 | total_lt_liabilities     |      -1.4094e+09  |
| 133027 | REHABILITATION HOSPITAL OF THE NORTH | RH                  | total_lt_liabilities     |      -4.29544e+06 |
| 140034 | SSM HEALTH ST. MARYS HOSPITAL        | STH                 | total_lt_liabilities     |      -1.95894e+07 |
| 150009 | CLARK MEMORIAL HOSPITAL              | STH                 | total_lt_liabilities     | -345366           |
| 150024 | ESKENAZI HEALTH                      | STH                 | total_lt_liabilities     |      -4.03428e+07 |
| 150046 | TERRE HAUTE REGIONAL                 | STH                 | total_lt_liabilities     |      -4.54835e+08 |
| 154020 | REGIONAL MENTAL HEALTH CENTER        | PH                  | total_lt_liabilities     |      -3.93443e+06 |
| 154024 | VALLE VISTA                          | PH                  | total_lt_liabilities     |      -7.0998e+07  |
| 154057 | OPTIONS BEHAVIORAL HEALTH SYSTEM     | PH                  | total_lt_liabilities     |      -2.44513e+07 |
| 154067 | HENDRICKS BEHAVIORAL HOSPITAL        | PH                  | total_lt_liabilities     |      -3.91569e+07 |
| 170123 | WESLEY MEDICAL CENTER                | STH                 | total_lt_liabilities     |      -2.54627e+08 |
| 170176 | OVERLAND PARK REGIONAL MED CTR       | STH                 | total_lt_liabilities     |      -7.98215e+08 |
| 170182 | AM 1 MENORAH MEDICAL CENTER          | STH                 | total_lt_liabilities     |      -5.46722e+07 |
| 173033 | MEADOWBROOK REHABILITATION HOSPITAL  | RH                  | total_lt_liabilities     | -796875           |
| 180029 | HAZARD ARH                           | STH                 | total_lt_liabilities     | -362127           |
| 180049 | BAPTIST HEALTH RICHMOND              | STH                 | total_lt_liabilities     |      -6.24319e+07 |
| 180080 | BAPTIST HEALTH CORBIN                | STH                 | total_lt_liabilities     |      -1.97038e+08 |
| 180103 | BAPTIST HEALTH LEXINGTON             | STH                 | total_lt_liabilities     |      -2.67988e+08 |
| 180104 | BAPTIST HEALTH PADUCAH               | STH                 | total_lt_liabilities     |      -2.48142e+08 |
| 180124 | GREENVIEW REGIONAL HOSPITAL          | STH                 | total_lt_liabilities     |      -1.09713e+08 |
| 180127 | FRANKFORT REGIONAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -2.2134e+08  |
| 180779 | CRITTENDEN COMMUNITY HOSPITAL LLC    | STH                 | total_lt_liabilities     | -885667           |
| 183029 | SOUTHERN KENTUCKY REHAB HOSPITAL     | RH                  | total_lt_liabilities     | -415021           |
| 190026 | RAPIDES REGIONAL MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -7.84972e+08 |
| 190160 | GLENWOOD REGIONAL MEDICAL CENTER     | STH                 | total_lt_liabilities     |      -2.2885e+06  |
| 190208 | EAST CARROLL PARISH HOSPITAL         | STH                 | total_lt_liabilities     | -147365           |
| 190278 | SPECIALISTS HOSPITAL OF SHREVEPORT   | STH                 | total_lt_liabilities     | -140705           |
| 190308 | ST. BERNARD PARISH HOSPITAL          | STH                 | total_lt_liabilities     |      -2.96284e+06 |
| 191304 | NORTH CADDO MEDICAL CENTER           | CAH                 | total_lt_liabilities     | -949699           |
| 194022 | LONGLEAF HOSPITAL                    | PH                  | total_lt_liabilities     |      -5.39484e+07 |
| 194044 | ACADIA VERMILION HOSPITAL            | PH                  | total_lt_liabilities     | -648847           |
| 194074 | SOLUTIONS MEDICAL CONSULTING  LLC    | PH                  | total_lt_liabilities     |  -86560           |
| 194087 | FREEDOM BEHAVIORAL HOSPITAL OF MONRO | PH                  | total_lt_liabilities     |  -49208           |
| 210027 | UPMC-WESTERN MARYLAND CORP           | STH                 | total_lt_liabilities     | -135122           |
| 220126 | STEWARD NORWOOD HOSPITAL             | STH                 | total_lt_liabilities     |      -8.76615e+06 |
| 224039 | HAVERHILL PAVILION                   | PH                  | total_lt_liabilities     |      -4.81286e+06 |
| 230269 | COREWELL HEALTH- TROY                | STH                 | total_lt_liabilities     |  -42134           |
| 230270 | COREWELL HEALTH TAYLOR               | STH                 | total_lt_liabilities     |    -135           |
| 231321 | BELL MEMORIAL HOSPITAL               | CAH                 | total_lt_liabilities     |      -2.50756e+07 |
| 232039 | PIONEER SPECIALTY HOSPITAL           | LTCH                | total_lt_liabilities     | -174699           |
| 241303 | SANFORD HOSPITAL TRACY               | CAH                 | total_lt_liabilities     |  -32112           |
| 241347 | SANFORD HOSPITAL CANBY               | CAH                 | total_lt_liabilities     |  -20746           |
| 250061 | YALOBUSHA GENERAL HOSPITAL           | STH                 | total_lt_liabilities     | -992433           |
| 250067 | CLAY COUNTY MEDICAL CORPORATION      | STH                 | total_lt_liabilities     |      -4.40076e+07 |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | total_lt_liabilities     |      -6.00663e+06 |
| 250783 | PERRY COUNTY GENERAL HOSPITAL        | STH                 | total_lt_liabilities     | -578698           |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | total_lt_liabilities     |      -1.31251e+06 |
| 251306 | PERRY COUNTY GENERAL HOSPITAL        | CAH                 | total_lt_liabilities     | -619166           |
| 251333 | PEARL RIVER COUNTY HOSPITAL          | CAH                 | total_lt_liabilities     | -500042           |
| 260005 | SSM HEALTH ST. JOSEPH HOSPITAL - SC  | STH                 | total_lt_liabilities     |      -9.68146e+08 |
| 260011 | SSM HEALTH-ST. MARYS-JEFFERSON CITY  | STH                 | total_lt_liabilities     |      -6.03542e+08 |
| 260081 | SSM HEALTH ST CLARE HOSPITAL         | STH                 | total_lt_liabilities     |      -4.87228e+09 |
| 260095 | CENTERPOINT MEDICAL CENTER           | STH                 | total_lt_liabilities     |      -2.73586e+08 |
| 260104 | SSM HEALTH DEPAUL HOSPITAL           | STH                 | total_lt_liabilities     |      -1.79953e+09 |
| 260105 | SSM SAINT LOUIS UNIVERSITY HOSPITAL  | STH                 | total_lt_liabilities     |      -3.17701e+08 |
| 260200 | SSM HEALTH ST. JOSEPH HOSPITAL - LSL | STH                 | total_lt_liabilities     |      -8.11546e+08 |
| 260214 | BELTON REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -9.66626e+07 |
| 264033 | SPRINGFIELD BEHAVIORAL HOSPITAL      | PH                  | total_lt_liabilities     |      -3.39168e+06 |
| 290008 | NORTHEASTERN NEVADA REGIONAL HOSPITA | STH                 | total_lt_liabilities     |      -5.24751e+08 |
| 290021 | VALLEY HOSPITAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -3.63294e+08 |
| 290039 | MOUNTAIN VIEW HOSPITAL               | STH                 | total_lt_liabilities     |      -3.68208e+08 |
| 290041 | SUMMERLIN HOSPITAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.21442e+09 |
| 290042 | HARMON HOSPITAL                      | STH                 | total_lt_liabilities     |      -5.73604e+07 |
| 290046 | SPRING VALLEY HOSPITAL MEDICAL CNTR  | STH                 | total_lt_liabilities     |      -5.95837e+08 |
| 290047 | SOUTHERN HILLS HOSPITAL & MEDICAL CT | STH                 | total_lt_liabilities     |      -1.22494e+08 |
| 290054 | CENTENNIAL HILLS HOSPITAL            | STH                 | total_lt_liabilities     |      -3.00073e+08 |
| 290057 | HENDERSON HOSPITAL                   | STH                 | total_lt_liabilities     |      -2.92493e+08 |
| 294012 | SEVEN HILLS BEHAVIORAL INSTITUTE     | PH                  | total_lt_liabilities     |      -1.26988e+07 |
| 300005 | CONCORD HOSPITAL - LACONIA           | STH                 | total_lt_liabilities     | -403659           |
| 300017 | PARKLAND MEDICAL CENTER              | STH                 | total_lt_liabilities     |      -5.35954e+08 |
| 300029 | PORTSMOUTH REGIONAL HOSPITAL         | STH                 | total_lt_liabilities     |      -1.60964e+09 |
| 310054 | MOUNTAINSIDE HOSPITAL                | STH                 | total_lt_liabilities     |      -2.67818e+08 |
| 310130 | HACKENSACK UMC AT PASCACK VALLEY     | STH                 | total_lt_liabilities     |      -3.38803e+07 |
| 314021 | HAMPTON HOSPITAL                     | PH                  | total_lt_liabilities     |      -8.95584e+07 |
| 320002 | ST. VINCENT HOSPITAL                 | STH                 | total_lt_liabilities     |      -3.1798e+07  |
| 320017 | LOVELACE WOMENS HOSPITAL             | STH                 | total_lt_liabilities     |      -2.41073e+08 |
| 320018 | MEMORIAL MEDICAL CENTER              | STH                 | total_lt_liabilities     |      -7.41493e+08 |
| 320021 | PRESBYTERIAN HOSPITAL                | STH                 | total_lt_liabilities     |      -1.91826e+06 |
| 320022 | PLAINS REGIONAL MEDICAL CTR - CLOVIS | STH                 | total_lt_liabilities     |      -2.60809e+08 |
| 320074 | LOVELACE WESTSIDE HOSPITAL           | STH                 | total_lt_liabilities     |      -7.27881e+07 |
| 320086 | LOVELACE REGIONAL HOSPITAL-ROSWELL   | STH                 | total_lt_liabilities     |      -3.44479e+07 |
| 321301 | SOCORRO GENERAL HOSPITAL             | CAH                 | total_lt_liabilities     |      -5.74678e+06 |
| 321307 | MINER OF COLFAX MEDICAL CENTER       | CAH                 | total_lt_liabilities     | -338986           |
| 322002 | KINDRED HOSPITAL ALBUQUERQUE         | LTCH                | total_lt_liabilities     |      -2.29629e+07 |
| 323028 | LOVELACE REHABILITATION HOSPITAL     | RH                  | total_lt_liabilities     |      -6.18307e+06 |
| 324014 | CENTRAL DESERT BEHAVIORAL HH         | PH                  | total_lt_liabilities     |      -7.30503e+06 |
| 340002 | MISSION HOSPITAL                     | STH                 | total_lt_liabilities     |      -1.22676e+09 |
| 340013 | RUTHERFORD HOSPITAL  INC.            | STH                 | total_lt_liabilities     |      -1.21678e+07 |
| 340016 | HARRIS REGIONAL HOSPITAL             | STH                 | total_lt_liabilities     |      -1.69004e+07 |
| 340168 | WILMINGTON TREATMENT CENTER INC      | STH                 | total_lt_liabilities     |      -3.74186e+07 |
| 340184 | HAYWOOD REGIONAL MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -1.19137e+07 |
| 342012 | KINDRED HOSPITAL GREENSBORO          | LTCH                | total_lt_liabilities     |      -1.02279e+07 |
| 354004 | PRAIRIE ST. JOHNS                    | PH                  | total_lt_liabilities     |      -2.52248e+07 |
| 360071 | VAN WERT COUNTY HOSPITAL             | STH                 | total_lt_liabilities     |      -3.58086e+06 |
| 361304 | GREENFIELD AREA MEDICAL CENTER       | CAH                 | total_lt_liabilities     |   -2430           |
| 361334 | PIKE COMMUNITY HOSPITAL              | CAH                 | total_lt_liabilities     |   -3248           |
| 362020 | KINDRED HOSPITAL LIMA                | LTCH                | total_lt_liabilities     |      -2.23586e+07 |
| 363026 | HILLSIDE HOSPITAL                    | RH                  | total_lt_liabilities     |      -1.84216e+06 |
| 363035 | SUMMA REHAB HOSPITAL                 | RH                  | total_lt_liabilities     |      -8.1523e+07  |
| 364029 | LAURELWOOD HOSPITAL                  | PH                  | total_lt_liabilities     |      -6.90614e+07 |
| 364038 | BELMONT PINES                        | PH                  | total_lt_liabilities     |      -4.87881e+07 |
| 364041 | OHIO HOSPITAL FOR PSYCHIATRY         | PH                  | total_lt_liabilities     |      -4.64301e+07 |
| 364047 | RIDGEVIEW HOSPITAL                   | PH                  | total_lt_liabilities     |      -2.7081e+07  |
| 364060 | GBH - YOUNGSTOWN                     | PH                  | total_lt_liabilities     |      -2.2536e+07  |
| 370001 | HILLCREST MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -9.66723e+07 |
| 370015 | HILLCREST HOSPITAL PRYOR             | STH                 | total_lt_liabilities     |      -2.0905e+07  |
| 370026 | ST MARYS REGL MEDICAL CENTER         | STH                 | total_lt_liabilities     |      -2.91831e+07 |
| 370037 | SSM HEALTH ST ANTHONY HOSPITAL - OKC | STH                 | total_lt_liabilities     |      -3.53153e+09 |
| 370094 | SSM HEALTH ST ANTHONY HOSPITAL - MID | STH                 | total_lt_liabilities     |      -4.03057e+08 |
| 370149 | ST ANTHONY SHAWNEE HOSPITAL          | STH                 | total_lt_liabilities     |      -1.57773e+08 |
| 370202 | HILLCREST HOSPITAL SOUTH             | STH                 | total_lt_liabilities     |      -1.8751e+08  |
| 370206 | OKLAHOMA SPINE HOSPITAL              | STH                 | total_lt_liabilities     |      -2.90869e+06 |
| 371332 | SEILING MUNICIPAL HOSPITAL           | CAH                 | total_lt_liabilities     |   -4379           |
| 374016 | ROLLING HILLS HOSPITAL               | PH                  | total_lt_liabilities     |      -4.13456e+07 |
| 380005 | ASHLAND COMMUNITY HOSPITAL           | STH                 | total_lt_liabilities     | -625684           |
| 380038 | PROVIDENCE WILLAMETTE FALLS MED CTR  | STH                 | total_lt_liabilities     |      -1.76127e+06 |
| 390002 | UPMC MCKEESPORT                      | STH                 | total_lt_liabilities     |  -17607           |
| 390032 | ALLE-KISKI MEDICAL CENTER            | STH                 | total_lt_liabilities     | -797660           |
| 390062 | NASON HOSPITAL                       | STH                 | total_lt_liabilities     |      -2.07603e+07 |
| 391302 | MEYERSDALE COMMUNITY HOSPITAL        | CAH                 | total_lt_liabilities     |      -3.29836e+06 |
| 391317 | MINERS HOSPITAL                      | CAH                 | total_lt_liabilities     |      -1.71914e+07 |
| 393307 | ST CHRISTOPHERS HOSPITAL FOR CHILDR  | CH                  | total_lt_liabilities     |      -2.62253e+08 |
| 404007 | HOSPITAL PSIQUIATRICO CABO ROJO      | PH                  | total_lt_liabilities     |   -3797           |
| 420009 | OCONEE MEMORIAL HOSPITAL             | STH                 | total_lt_liabilities     |      -2.35366e+06 |
| 420010 | CAROLINA PINES REGIONAL MEDICAL CENT | STH                 | total_lt_liabilities     |      -2.95524e+07 |
| 420020 | GEORGETOWN MEMORIAL HOSPITAL         | STH                 | total_lt_liabilities     |      -8.11726e+06 |
| 420033 | PH GREER MEMORIAL HOSPITAL           | STH                 | total_lt_liabilities     | -123183           |
| 420037 | PH HILLCREST HOSPITAL                | STH                 | total_lt_liabilities     | -186738           |
| 420071 | SELF REGIONAL HEALTHCARE             | STH                 | total_lt_liabilities     |      -9.61653e+07 |
| 420082 | AIKEN REGIONAL MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -3.19798e+08 |
| 420085 | GRAND STRAND REGIONAL MED CTR        | STH                 | total_lt_liabilities     |      -8.1643e+08  |
| 420086 | PRISMA HEALTH BAPTIST HOSPITAL       | STH                 | total_lt_liabilities     | -145477           |
| 420098 | WACCAMAW COMMUNITY HOSPITAL          | STH                 | total_lt_liabilities     |      -2.45185e+08 |
| 420102 | PH PATEWOOD HOSPITAL                 | STH                 | total_lt_liabilities     | -255727           |
| 420106 | PH BAPTIST PARKRIDGE HOSPITAL        | STH                 | total_lt_liabilities     |  -16270           |
| 430097 | SANFORD ABERDEEN MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -1           |
| 440003 | SUMNER REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -3.5843e+06  |
| 440006 | SKYLINE MEDICAL CENTER               | STH                 | total_lt_liabilities     |      -3.12449e+08 |
| 440059 | COOKEVILLE REGIONAL MEDICAL CENTER   | STH                 | total_lt_liabilities     |      -5.25291e+07 |
| 440068 | ATHENS REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -2.3543e+08  |
| 440150 | SUMMIT MEDICAL CENTER                | STH                 | total_lt_liabilities     |      -1.13917e+09 |
| 440156 | PARKRIDGE MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -9.79895e+08 |
| 440161 | TRISTAR CENTENNIAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.86686e+09 |
| 440187 | LIVINGSTON REGIONAL HOSPITAL         | STH                 | total_lt_liabilities     |      -3.39812e+07 |
| 440194 | TRISTAR HENDERSONVILLE MEDICAL CENTE | STH                 | total_lt_liabilities     |      -3.0091e+08  |
| 440197 | SOUTHERN HILLS MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -4.17307e+07 |
| 440227 | TRISTAR STONECREST MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -4.96166e+08 |
| 441301 | TROUSDALE MEDICAL CENTER             | CAH                 | total_lt_liabilities     |      -3.44902e+06 |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | total_lt_liabilities     |      -2.24663e+07 |
| 444023 | WOODRIDGE OF WEST TENNESSEE  LLC     | PH                  | total_lt_liabilities     |      -6.45778e+06 |
| 444029 | PINEWOOD SPRINGS                     | PH                  | total_lt_liabilities     | -769201           |
| 450051 | METHODIST DALLAS MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -8.04881e+08 |
| 450083 | UT HEALTH EAST TEXAS TYLER           | STH                 | total_lt_liabilities     |      -1.50974e+08 |
| 450087 | MEDICAL CITY NORTH HILLS             | STH                 | total_lt_liabilities     |      -1.87367e+08 |
| 450092 | FORT DUNCAN MEDICAL CENTER           | STH                 | total_lt_liabilities     |      -2.61309e+08 |
| 450097 | HCA HOUSTON HEALTHCARE SOUTHEAST     | STH                 | total_lt_liabilities     |      -3.51824e+08 |
| 450107 | LAS PALMAS MEDICAL CENTER            | STH                 | total_lt_liabilities     |      -3.31928e+09 |
| 450119 | SOUTH TEXAS HEALTH SYSTEM            | STH                 | total_lt_liabilities     |      -5.19122e+08 |
| 450163 | CHRISTUS SPOHN KLEBERG MEMORIAL HOSP | STH                 | total_lt_liabilities     |      -1.8763e+06  |
| 450194 | UT HEALTH EAST TEXAS JACKSONVILLE    | STH                 | total_lt_liabilities     |      -1.87507e+07 |
| 450203 | MEDICAL CITY WEATHERFORD             | STH                 | total_lt_liabilities     |      -4.05528e+07 |
| 450209 | NORTHWEST TEXAS HOSPITAL             | STH                 | total_lt_liabilities     |      -7.03302e+06 |
| 450210 | UT HEALTH EAST TEXAS CARTHAGE HOSPIT | STH                 | total_lt_liabilities     |      -1.15486e+07 |
| 450222 | CONROE REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -4.59311e+08 |
| 450237 | SANTA ROSA HEALTHCARE                | STH                 | total_lt_liabilities     |      -1.31113e+07 |
| 450324 | TEXOMA MEDICAL CENTER                | STH                 | total_lt_liabilities     |      -2.02517e+08 |
| 450388 | METHODIST HOSPITAL                   | STH                 | total_lt_liabilities     |      -4.47532e+09 |
| 450389 | UT HEATH ATHENS                      | STH                 | total_lt_liabilities     |      -1.00544e+08 |
| 450400 | PARKVIEW REGIONAL HOSPITAL           | STH                 | total_lt_liabilities     |      -1.32763e+07 |
| 450431 | ST DAVIDS MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -2.80176e+09 |
| 450465 | MATAGORDA REGIONAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |  -13049           |
| 450475 | UT HEALTH EAST TEXAS HENDERSON HOSPI | STH                 | total_lt_liabilities     |      -1.21398e+08 |
| 450518 | THE MEDICAL CTR OF SOUTHEAST TEXAS   | STH                 | total_lt_liabilities     |      -2.81985e+07 |
| 450537 | METHODIST RICHARDSON MEDICAL CENTER  | STH                 | total_lt_liabilities     |      -6.92049e+08 |
| 450617 | CLEAR LAKE REG MED CTR               | STH                 | total_lt_liabilities     |      -1.98447e+09 |
| 450634 | MEDICAL CITY DENTON                  | STH                 | total_lt_liabilities     |      -1.9861e+07  |
| 450643 | DOCTORS HOSPITAL OF LAREDO           | STH                 | total_lt_liabilities     |      -1.05314e+08 |
| 450647 | MEDICAL CITY DALLAS                  | STH                 | total_lt_liabilities     |      -5.37484e+09 |
| 450651 | MEDICAL CITY PLANO                   | STH                 | total_lt_liabilities     |      -2.56952e+09 |
| 450662 | VALLEY REGIONAL MEDICAL CENTER       | STH                 | total_lt_liabilities     |      -7.28313e+08 |
| 450672 | MEDICAL CITY FORT WORTH              | STH                 | total_lt_liabilities     |      -4.44154e+08 |
| 450674 | WOMANS HOSPITAL OF TEXAS             | STH                 | total_lt_liabilities     |      -3.21194e+09 |
| 450711 | RIO GRANDE REGIONAL HOSPITAL         | STH                 | total_lt_liabilities     |      -9.99036e+08 |
| 450713 | SOUTH AUSTIN MEDICAL CENTER          | STH                 | total_lt_liabilities     |      -1.13056e+09 |
| 450718 | ROUND ROCK MEDICAL CENTER            | STH                 | total_lt_liabilities     |      -6.69198e+08 |
| 450723 | METHODIST CHARLTON MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -2.23245e+08 |
| 450747 | PALESTINE REGIONAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.81371e+08 |
| 450775 | HCA HOUSTON HEALTHCARE KINGWOOD      | STH                 | total_lt_liabilities     |      -1.04192e+08 |
| 450788 | CORPUS CHRISTI MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -7.83669e+08 |
| 450804 | TEXAS ORTHOPEDIC HOSPITA             | STH                 | total_lt_liabilities     |      -7.87203e+06 |
| 450809 | NORTH AUSTIN MEDICAL CENTER          | STH                 | total_lt_liabilities     |      -1.58628e+09 |
| 450828 | CHRISTUS SPOHN ALICE                 | STH                 | total_lt_liabilities     |      -6.3304e+06  |
| 450875 | PHYSICIANS SURGICAL HOSPITAL         | STH                 | total_lt_liabilities     |      -2.37027e+06 |
| 451351 | LYNN COUNTY HOSPITAL                 | CAH                 | total_lt_liabilities     |  -96601           |
| 451367 | UT HEALTH EAST TEXAS PITTSBURG       | CAH                 | total_lt_liabilities     |      -4.85246e+07 |
| 451380 | UT HEALTH EAST TEXAS QUITMAN HOSPITA | CAH                 | total_lt_liabilities     |      -1.61331e+07 |
| 451382 | COMANCHE COUNTY MEDICAL CENTER       | CAH                 | total_lt_liabilities     |  -66926           |
| 452034 | CORNERSTONE SPECIALTY ROUND ROCK     | LTCH                | total_lt_liabilities     |      -1.47048e+06 |
| 452079 | KINDRED HOSPITAL EL PASO             | LTCH                | total_lt_liabilities     |      -3.55793e+06 |
| 452095 | SOLARA SPECIALTY MCALLEN             | LTCH                | total_lt_liabilities     |      -6.50257e+06 |
| 452097 | VIBRA SPECIALTY HOSP DALLAS          | LTCH                | total_lt_liabilities     |  -11556           |
| 453072 | UT HEALTH EAST TEXAS REHAB HOSPITAL  | RH                  | total_lt_liabilities     |      -9.2297e+06  |
| 454018 | RED RIVER HOSPITAL                   | PH                  | total_lt_liabilities     |      -4.58603e+07 |
| 454060 | LAUREL RIDGE HOSPITAL                | PH                  | total_lt_liabilities     |      -1.76524e+08 |
| 454114 | CEDAR CREST HOSPITAL                 | PH                  | total_lt_liabilities     |      -3.82977e+07 |
| 454146 | RIO VISTA BEHAVIORAL HEALTH          | PH                  | total_lt_liabilities     |      -1.57909e+06 |
| 460005 | OGDEN REGIONAL MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -7.06901e+08 |
| 460013 | MOUNTAIN VIEW HOSPITAL               | STH                 | total_lt_liabilities     |      -1.41712e+08 |
| 460017 | BRIGHAM CITY COMMUNITY HOSPITAL      | STH                 | total_lt_liabilities     |      -1.16507e+08 |
| 460042 | LAKEVIEW HOSPITAL                    | STH                 | total_lt_liabilities     |      -3.24534e+08 |
| 460047 | ST MARKS HOSPITAL                    | STH                 | total_lt_liabilities     |      -1.1566e+09  |
| 460052 | TIMPANOGOS REGIONAL HOSPITAL         | STH                 | total_lt_liabilities     |      -3.71579e+08 |
| 460060 | LONE PEAK HOSPITAL                   | STH                 | total_lt_liabilities     |      -5.81781e+07 |
| 461305 | MILFORD  MEMORIAL HOSPITAL           | CAH                 | total_lt_liabilities     | -447396           |
| 490020 | TRICITIES HOSPITAL                   | STH                 | total_lt_liabilities     |      -2.19703e+08 |
| 490048 | LEWIS GALE MEDICAL CENTER            | STH                 | total_lt_liabilities     |      -1.26555e+09 |
| 490107 | RESTON HOSPITAL                      | STH                 | total_lt_liabilities     |      -1.09044e+09 |
| 490110 | LEWISGALE HOSPITAL - MONTGOMERY      | STH                 | total_lt_liabilities     |      -3.90931e+08 |
| 490112 | CJW MEDICAL CENTER                   | STH                 | total_lt_liabilities     |      -1.77472e+09 |
| 490117 | CARILION TAZEWELL COMMUNITY HOSPITAL | STH                 | total_lt_liabilities     | -136345           |
| 490118 | HENRICO DOCTORS HOSPITAL             | STH                 | total_lt_liabilities     |      -2.09093e+09 |
| 490126 | LEWISGALEHOSPITAL - ALLEGHANY        | STH                 | total_lt_liabilities     |      -1.27549e+08 |
| 490144 | UVA HEALTH HAYMARKET MEDICAL CENTER  | STH                 | total_lt_liabilities     |      -3.42949e+06 |
| 494023 | DOMINION HOSPITAL                    | PH                  | total_lt_liabilities     |      -9.52828e+07 |
| 500015 | MULTICARE AUBURN MEDICAL CENTER      | STH                 | total_lt_liabilities     |      -9.3381e+07  |
| 500044 | DEACONESS MEDICAL CENTER             | STH                 | total_lt_liabilities     |      -4.76054e+08 |
| 500079 | GOOD SAMARITAN HOSPITAL              | STH                 | total_lt_liabilities     |      -1.4222e+09  |
| 500119 | VALLEY HOSPITAL & MEDICAL CENTER     | STH                 | total_lt_liabilities     |      -2.33668e+08 |
| 500129 | TACOMA GENERAL ALLENMORE HOSPITAL    | STH                 | total_lt_liabilities     |      -3.71682e+09 |
| 500139 | CAPITAL MEDICAL CENTER               | STH                 | total_lt_liabilities     |      -3.92645e+07 |
| 500154 | MULTICARE COVINGTON MEDICAL CENTER   | STH                 | total_lt_liabilities     |      -1.2231e+08  |
| 501335 | ENUMCLAW REGIONAL HOSPITAL DBA SEH   | CAH                 | total_lt_liabilities     |      -2.01833e+06 |
| 503301 | MARY BRIDGE CHILDRENS HOSP & HLT CT  | CH                  | total_lt_liabilities     |      -1.23086e+09 |
| 510048 | LOGAN REGIONAL MEDICAL CENTER        | STH                 | total_lt_liabilities     |      -7.96938e+07 |
| 510070 | RALEIGH GENERAL HOSPITAL             | STH                 | total_lt_liabilities     |      -1.29535e+08 |
| 520028 | MONROE CLINIC                        | STH                 | total_lt_liabilities     |      -6.78756e+08 |
| 520045 | THEDACARE REGIONAL MEDICAL CENTER -  | STH                 | total_lt_liabilities     | -800616           |
| 520045 | THEDACARE REGIONAL MEDICAL CENTER -  | STH                 | total_lt_liabilities     | -380353           |
| 520057 | ST. CLARE HOSPITAL                   | STH                 | total_lt_liabilities     |      -2.93027e+08 |
| 520088 | SSM HEALTH ST. AGNES HOSPITAL        | STH                 | total_lt_liabilities     |      -7.81719e+08 |
| 520103 | COMMUNITY MEMORIAL HOSPITAL          | STH                 | total_lt_liabilities     |      -6.06722e+06 |
| 520116 | WATERTOWN REGIONAL MEDICAL CENTER    | STH                 | total_lt_liabilities     |      -1.87977e+07 |
| 520206 | AURORA MEDICAL CENTER - SUMMIT       | STH                 | total_lt_liabilities     |  -23581           |
| 520208 | ST. MARYS JANESVILLE HOSPITAL        | STH                 | total_lt_liabilities     |      -1.91997e+09 |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | total_lt_liabilities     |  -37837           |
| 521326 | THEDACARE MEDICAL CENTER-NEW LONDON  | CAH                 | total_lt_liabilities     |  -67650           |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | total_lt_liabilities     |  -53450           |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | total_lt_liabilities     |   -3902           |
| 524002 | WINNEBAGO MENTAL HEALTH INSTITUTE    | PH                  | total_lt_liabilities     |      -2.24831e+07 |
| 530008 | SAGE WEST HEALTH CARE                | STH                 | total_lt_liabilities     |      -2.23071e+08 |
| 533027 | ELKHORN VALLEY REHABILITATION HOSPIT | RH                  | total_lt_liabilities     |      -1.17938e+07 |
| 670023 | METHODIST MANSFIELD MEDICAL CENTER   | STH                 | total_lt_liabilities     |      -8.71911e+08 |
| 670055 | METHODIST STONE OAK HOSPITAL         | STH                 | total_lt_liabilities     |      -6.0765e+08  |
| 670103 | MEDICAL CITY ALLIANCE                | STH                 | total_lt_liabilities     |      -1.1482e+08  |
| 020017 | ALASKA REGIONAL HOSPITAL             | STH                 | unsecured_loans          |      -1.09064e+09 |
| 050022 | RIVERSIDE COMMUNITY HOSPITAL         | STH                 | unsecured_loans          |      -1.34152e+09 |
| 050112 | SANTA MONICA UCLA MEDICAL CENTER     | STH                 | unsecured_loans          |      -3.59e+07    |
| 050329 | CORONA REGIONAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -3.81746e+06 |
| 050380 | GOOD SAMARITAN HOSPITAL              | STH                 | unsecured_loans          |      -1.12866e+09 |
| 050481 | WEST HILLS HOSPITAL                  | STH                 | unsecured_loans          |      -5.2131e+08  |
| 050549 | LOS ROBLES HOSPITAL AND MEDICAL CTN. | STH                 | unsecured_loans          |      -6.86869e+08 |
| 050701 | SOUTHWEST HEALTHCARE SYSTEM          | STH                 | unsecured_loans          |      -9.25595e+07 |
| 050775 | TEMECULA VALLEY HOSPITAL             | STH                 | unsecured_loans          |      -8.47321e+07 |
| 060014 | PRESBYTERIAN ST. LUKES MEDICAL CENT  | STH                 | unsecured_loans          |      -7.38818e+07 |
| 060032 | HCA HEALTHONE ROSE                   | STH                 | unsecured_loans          |      -1.45731e+08 |
| 060034 | SWEDISH MEDICAL CENTER               | STH                 | unsecured_loans          |      -1.19531e+08 |
| 060065 | HCA HEALTHONE MOUNTAIN RIDGE         | STH                 | unsecured_loans          |      -2.45016e+07 |
| 060100 | THE MEDICAL CENTER OF AURORA         | STH                 | unsecured_loans          |      -4.22173e+07 |
| 060112 | SKY RIDGE MEDICAL CENTER             | STH                 | unsecured_loans          |      -5.15766e+07 |
| 063027 | SPALDING REHAB HOSPITAL              | RH                  | unsecured_loans          |      -1.29644e+08 |
| 090001 | GEORGE WASHINGTON UNIV HOSPITAL      | STH                 | unsecured_loans          |      -3.68e+08    |
| 100080 | HCA FLORIDA JFK HOSPITAL             | STH                 | unsecured_loans          |      -3.36129e+08 |
| 100110 | OSCEOLA REGIONAL MEDICAL CENTER      | STH                 | unsecured_loans          |      -1.03414e+09 |
| 100131 | HCA FLORIDA AVENTURA HOSPITAL        | STH                 | unsecured_loans          |      -1.4094e+09  |
| 100134 | ED FRASER MEMORIAL HOSPITAL          | STH                 | unsecured_loans          |      -7           |
| 100156 | HCA FLORIDA LAKE CITY HOSPITAL       | STH                 | unsecured_loans          |      -1.84261e+08 |
| 100161 | HCA FLORIDA LAKE MONROE HOSPITAL     | STH                 | unsecured_loans          |      -1.88149e+08 |
| 100166 | HCA FLORIDA SARASOTA DOCTORS HOSPITA | STH                 | unsecured_loans          |      -3.01245e+08 |
| 100167 | HCA FLORIDA MERCY HOSPITAL           | STH                 | unsecured_loans          |      -2.39411e+07 |
| 100179 | HCA FL MEMORIAL HOSP. JACKSONVILLE   | STH                 | unsecured_loans          |      -1.7817e+09  |
| 100180 | ST. PETERSBURG GENERAL               | STH                 | unsecured_loans          |      -2.28687e+08 |
| 100189 | HCA FLORIDA NORTHWEST HOSPITAL       | STH                 | unsecured_loans          |      -4.29912e+08 |
| 100209 | HCA FLORIDA KENDALL HOSPITAL         | STH                 | unsecured_loans          |      -2.07505e+09 |
| 100212 | HCA FLORIDA OCALA HOSPITAL           | STH                 | unsecured_loans          |      -7.53553e+08 |
| 100213 | HCA FLORIDA BLAKE HOSPITAL           | STH                 | unsecured_loans          |      -4.90801e+08 |
| 100223 | HCA FL FT WALTON-DESTIN HOSP         | STH                 | unsecured_loans          |      -7.73301e+08 |
| 100224 | HCA FLORIDA WOODMONT HOSPITAL        | STH                 | unsecured_loans          |      -4.98179e+08 |
| 100226 | HCA FLORIDA ORANGE PARK HOSPITAL     | STH                 | unsecured_loans          |      -5.05605e+08 |
| 100228 | HCA FLORIDA WESTSIDE HOSPITAL        | STH                 | unsecured_loans          |      -1.058e+09   |
| 100231 | WEST FLORIDA HOSPITAL                | STH                 | unsecured_loans          |      -6.67348e+08 |
| 100232 | HCA FLORIDA PUTNAM HOSPITAL          | STH                 | unsecured_loans          |      -1.53742e+07 |
| 100236 | HCA FL FAWCETT HOSPITAL              | STH                 | unsecured_loans          |      -7.78914e+07 |
| 100238 | HCA FLORIDA NORTHSIDE HOSPITAL       | STH                 | unsecured_loans          |      -1.87027e+08 |
| 100242 | HCA FLORIDA GULF COAST HOSPITAL      | STH                 | unsecured_loans          |      -5.0691e+08  |
| 100243 | HCA FLORIDA BRANDON HOSPITAL         | STH                 | unsecured_loans          |      -1.99417e+09 |
| 100246 | HCA FL LAWNWOOD HOSPITAL             | STH                 | unsecured_loans          |      -9.07596e+08 |
| 100248 | HCA FLORIDA LARGO HOSPITAL           | STH                 | unsecured_loans          |      -6.86722e+08 |
| 100252 | RAULERSON HOSPITAL                   | STH                 | unsecured_loans          |      -3.80691e+08 |
| 100254 | HCA FLORIDA CAPITAL HOSPITAL         | STH                 | unsecured_loans          |      -6.97185e+08 |
| 100256 | HCA FLORIDA BAYONET POINT HOSPITAL   | STH                 | unsecured_loans          |      -1.09416e+09 |
| 100260 | HCA FLORIDA ST. LUCIE HOSPITAL       | STH                 | unsecured_loans          |      -1.08605e+09 |
| 100264 | HCA FLORIDA OAK HILL HOSPITAL        | STH                 | unsecured_loans          |      -9.00151e+08 |
| 100267 | ENGLEWOOD COMMUNITY HOSPITAL         | STH                 | unsecured_loans          |      -3.41726e+07 |
| 100269 | HCA FLORIDA PALMS WEST HOSPITAL      | STH                 | unsecured_loans          |      -6.05365e+08 |
| 100275 | WELLINGTON REGL MEDICAL CENTER       | STH                 | unsecured_loans          |      -2.36298e+07 |
| 100299 | LAKEWOOD RANCH MEDICAL CENTER        | STH                 | unsecured_loans          |      -2.65703e+06 |
| 100320 | HCA FLORIDA POINCIANA HOSPITAL       | STH                 | unsecured_loans          |      -4.50384e+07 |
| 100350 | UCF LAKE NONA HOSPITAL               | STH                 | unsecured_loans          |      -8.42254e+07 |
| 110125 | FAIRVIEW PARK HOSPITAL               | STH                 | unsecured_loans          |      -1.64785e+08 |
| 110177 | DOCTORS HOSPITAL OF AUGUSTA          | STH                 | unsecured_loans          |      -8.6221e+08  |
| 130014 | WEST VALLEY MEDICAL CENTER           | STH                 | unsecured_loans          |      -2.03457e+08 |
| 130018 | EASTERN IDAHO REGIONAL MEDICAL CENTE | STH                 | unsecured_loans          |      -1.33453e+09 |
| 150046 | TERRE HAUTE REGIONAL                 | STH                 | unsecured_loans          |      -4.54878e+08 |
| 170123 | WESLEY MEDICAL CENTER                | STH                 | unsecured_loans          |      -2.95941e+08 |
| 170176 | OVERLAND PARK REGIONAL MED CTR       | STH                 | unsecured_loans          |      -7.98781e+08 |
| 170182 | AM 1 MENORAH MEDICAL CENTER          | STH                 | unsecured_loans          |      -6.35535e+07 |
| 180124 | GREENVIEW REGIONAL HOSPITAL          | STH                 | unsecured_loans          |      -1.1306e+08  |
| 180127 | FRANKFORT REGIONAL MEDICAL CENTER    | STH                 | unsecured_loans          |      -2.21501e+08 |
| 190026 | RAPIDES REGIONAL MEDICAL CENTER      | STH                 | unsecured_loans          |      -7.85532e+08 |
| 190160 | GLENWOOD REGIONAL MEDICAL CENTER     | STH                 | unsecured_loans          |      -5.92302e+06 |
| 260095 | CENTERPOINT MEDICAL CENTER           | STH                 | unsecured_loans          |      -2.79604e+08 |
| 260214 | BELTON REGIONAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -9.75128e+07 |
| 290021 | VALLEY HOSPITAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -3.78669e+08 |
| 290039 | MOUNTAIN VIEW HOSPITAL               | STH                 | unsecured_loans          |      -3.72598e+08 |
| 290041 | SUMMERLIN HOSPITAL MEDICAL CENTER    | STH                 | unsecured_loans          |      -1.21442e+09 |
| 290046 | SPRING VALLEY HOSPITAL MEDICAL CNTR  | STH                 | unsecured_loans          |      -5.95837e+08 |
| 290047 | SOUTHERN HILLS HOSPITAL & MEDICAL CT | STH                 | unsecured_loans          |      -1.24145e+08 |
| 290054 | CENTENNIAL HILLS HOSPITAL            | STH                 | unsecured_loans          |      -3.00073e+08 |
| 290057 | HENDERSON HOSPITAL                   | STH                 | unsecured_loans          |      -2.92493e+08 |
| 300017 | PARKLAND MEDICAL CENTER              | STH                 | unsecured_loans          |      -5.40743e+08 |
| 300029 | PORTSMOUTH REGIONAL HOSPITAL         | STH                 | unsecured_loans          |      -1.62913e+09 |
| 340002 | MISSION HOSPITAL                     | STH                 | unsecured_loans          |      -1.24645e+09 |
| 370026 | ST MARYS REGL MEDICAL CENTER         | STH                 | unsecured_loans          |      -2.91831e+07 |
| 420071 | SELF REGIONAL HEALTHCARE             | STH                 | unsecured_loans          |      -7.296e+07   |
| 420082 | AIKEN REGIONAL MEDICAL CENTER        | STH                 | unsecured_loans          |      -3.6438e+08  |
| 420085 | GRAND STRAND REGIONAL MED CTR        | STH                 | unsecured_loans          |      -8.21472e+08 |
| 440006 | SKYLINE MEDICAL CENTER               | STH                 | unsecured_loans          |      -3.18131e+08 |
| 440150 | SUMMIT MEDICAL CENTER                | STH                 | unsecured_loans          |      -1.15157e+09 |
| 440156 | PARKRIDGE MEDICAL CENTER             | STH                 | unsecured_loans          |      -9.83489e+08 |
| 440161 | TRISTAR CENTENNIAL MEDICAL CENTER    | STH                 | unsecured_loans          |      -1.88816e+09 |
| 440194 | TRISTAR HENDERSONVILLE MEDICAL CENTE | STH                 | unsecured_loans          |      -3.0197e+08  |
| 440197 | SOUTHERN HILLS MEDICAL CENTER        | STH                 | unsecured_loans          |      -4.98331e+07 |
| 440227 | TRISTAR STONECREST MEDICAL CENTER    | STH                 | unsecured_loans          |      -4.98311e+08 |
| 444029 | PINEWOOD SPRINGS                     | PH                  | unsecured_loans          | -769339           |
| 450087 | MEDICAL CITY NORTH HILLS             | STH                 | unsecured_loans          |      -1.91365e+08 |
| 450092 | FORT DUNCAN MEDICAL CENTER           | STH                 | unsecured_loans          |      -2.61309e+08 |
| 450097 | HCA HOUSTON HEALTHCARE SOUTHEAST     | STH                 | unsecured_loans          |      -3.53749e+08 |
| 450107 | LAS PALMAS MEDICAL CENTER            | STH                 | unsecured_loans          |      -3.32333e+09 |
| 450119 | SOUTH TEXAS HEALTH SYSTEM            | STH                 | unsecured_loans          |      -5.19122e+08 |
| 450203 | MEDICAL CITY WEATHERFORD             | STH                 | unsecured_loans          |      -4.20001e+07 |
| 450209 | NORTHWEST TEXAS HOSPITAL             | STH                 | unsecured_loans          |      -7.03302e+06 |
| 450222 | CONROE REGIONAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -4.80145e+08 |
| 450324 | TEXOMA MEDICAL CENTER                | STH                 | unsecured_loans          |      -2.02517e+08 |
| 450388 | METHODIST HOSPITAL                   | STH                 | unsecured_loans          |      -4.50982e+09 |
| 450431 | ST DAVIDS MEDICAL CENTER             | STH                 | unsecured_loans          |      -2.80608e+09 |
| 450617 | CLEAR LAKE REG MED CTR               | STH                 | unsecured_loans          |      -1.99254e+09 |
| 450634 | MEDICAL CITY DENTON                  | STH                 | unsecured_loans          |      -2.28896e+07 |
| 450643 | DOCTORS HOSPITAL OF LAREDO           | STH                 | unsecured_loans          |      -1.05314e+08 |
| 450647 | MEDICAL CITY DALLAS                  | STH                 | unsecured_loans          |      -5.40005e+09 |
| 450651 | MEDICAL CITY PLANO                   | STH                 | unsecured_loans          |      -2.57838e+09 |
| 450662 | VALLEY REGIONAL MEDICAL CENTER       | STH                 | unsecured_loans          |      -7.2886e+08  |
| 450672 | MEDICAL CITY FORT WORTH              | STH                 | unsecured_loans          |      -4.45808e+08 |
| 450674 | WOMANS HOSPITAL OF TEXAS             | STH                 | unsecured_loans          |      -3.21963e+09 |
| 450711 | RIO GRANDE REGIONAL HOSPITAL         | STH                 | unsecured_loans          |      -1.0068e+09  |
| 450713 | SOUTH AUSTIN MEDICAL CENTER          | STH                 | unsecured_loans          |      -1.1389e+09  |
| 450718 | ROUND ROCK MEDICAL CENTER            | STH                 | unsecured_loans          |      -6.74729e+08 |
| 450775 | HCA HOUSTON HEALTHCARE KINGWOOD      | STH                 | unsecured_loans          |      -1.34344e+08 |
| 450788 | CORPUS CHRISTI MEDICAL CENTER        | STH                 | unsecured_loans          |      -7.84691e+08 |
| 450804 | TEXAS ORTHOPEDIC HOSPITA             | STH                 | unsecured_loans          |      -5.00868e+07 |
| 450809 | NORTH AUSTIN MEDICAL CENTER          | STH                 | unsecured_loans          |      -1.58995e+09 |
| 460005 | OGDEN REGIONAL MEDICAL CENTER        | STH                 | unsecured_loans          |      -7.3292e+08  |
| 460013 | MOUNTAIN VIEW HOSPITAL               | STH                 | unsecured_loans          |      -1.41782e+08 |
| 460017 | BRIGHAM CITY COMMUNITY HOSPITAL      | STH                 | unsecured_loans          |      -1.16548e+08 |
| 460042 | LAKEVIEW HOSPITAL                    | STH                 | unsecured_loans          |      -3.40746e+08 |
| 460047 | ST MARKS HOSPITAL                    | STH                 | unsecured_loans          |      -1.1679e+09  |
| 460052 | TIMPANOGOS REGIONAL HOSPITAL         | STH                 | unsecured_loans          |      -3.76003e+08 |
| 460060 | LONE PEAK HOSPITAL                   | STH                 | unsecured_loans          |      -6.36685e+07 |
| 490020 | TRICITIES HOSPITAL                   | STH                 | unsecured_loans          |      -2.19715e+08 |
| 490048 | LEWIS GALE MEDICAL CENTER            | STH                 | unsecured_loans          |      -1.27285e+09 |
| 490107 | RESTON HOSPITAL                      | STH                 | unsecured_loans          |      -1.09418e+09 |
| 490110 | LEWISGALE HOSPITAL - MONTGOMERY      | STH                 | unsecured_loans          |      -3.94191e+08 |
| 490112 | CJW MEDICAL CENTER                   | STH                 | unsecured_loans          |      -1.77927e+09 |
| 490118 | HENRICO DOCTORS HOSPITAL             | STH                 | unsecured_loans          |      -2.09652e+09 |
| 490126 | LEWISGALEHOSPITAL - ALLEGHANY        | STH                 | unsecured_loans          |      -1.27562e+08 |
| 494023 | DOMINION HOSPITAL                    | PH                  | unsecured_loans          |      -9.5328e+07  |
| 670055 | METHODIST STONE OAK HOSPITAL         | STH                 | unsecured_loans          |      -6.3019e+08  |
| 670103 | MEDICAL CITY ALLIANCE                | STH                 | unsecured_loans          |      -1.58369e+08 |

## Failed consistency checks (1723)



|    ccn | hospital_name                        | ccn_facility_type   | check                                     |
|-------:|:-------------------------------------|:--------------------|:------------------------------------------|
| 021312 | SAMUEL SIMMONDS MEMORIAL HOSPITAL    | CAH                 | balance sheet does not balance            |
| 010780 | EAMC-LANIER                          | STH                 | balance sheet does not balance            |
| 021305 | WRANGELL MEDICAL CENTER              | CAH                 | balance sheet does not balance            |
| 451341 | HASKELL MEMORIAL HOSPITAL            | CAH                 | balance sheet does not balance            |
| 010061 | HIGHLANDS MEDICAL CENTER             | STH                 | balance sheet does not balance            |
| 501338 | SNOQUALMIE VALLEY HOSPITAL           | CAH                 | balance sheet does not balance            |
| 140124 | JOHN H. STROGER JR. HOSP OF COOK CTY | STH                 | balance sheet does not balance            |
| 170068 | SOUTHWEST MEDICAL CENTER             | STH                 | balance sheet does not balance            |
| 171311 | ROOKS COUNTY HEALTH CENTER           | CAH                 | balance sheet does not balance            |
| 171368 | MINNEOLA DISTRICT HOSPITAL           | CAH                 | balance sheet does not balance            |
| 110079 | GRADY MEMORIAL HOSPITAL              | STH                 | balance sheet does not balance            |
| 171344 | WILSON MEDICAL CENTER                | CAH                 | balance sheet does not balance            |
| 171364 | OSBORNE COUNTY MEMORIAL HOSPITAL     | CAH                 | balance sheet does not balance            |
| 151317 | GREENE COUNTY GENERAL HOSPITAL       | CAH                 | balance sheet does not balance            |
| 150024 | ESKENAZI HEALTH                      | STH                 | balance sheet does not balance            |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | balance sheet does not balance            |
| 171322 | HAMILTON COUNTY HOSPITAL             | CAH                 | balance sheet does not balance            |
| 501307 | ODESSA MEMORIAL HOSPITAL             | CAH                 | balance sheet does not balance            |
| 021301 | PROVIDENCE VALDEZ MEDICAL CENTER     | CAH                 | balance sheet does not balance            |
| 190308 | ST. BERNARD PARISH HOSPITAL          | STH                 | balance sheet does not balance            |
| 041334 | MENA MEDICAL CENTER                  | CAH                 | balance sheet does not balance            |
| 061305 | MELISSA MEMORIAL HOSPITAL            | CAH                 | balance sheet does not balance            |
| 170779 | SOUTH CENTRAL KS REGIONAL MEDICAL CT | STH                 | balance sheet does not balance            |
| 501324 | THREE RIVERS HOSPITAL                | CAH                 | balance sheet does not balance            |
| 420071 | SELF REGIONAL HEALTHCARE             | STH                 | balance sheet does not balance            |
| 421301 | ABBEVILLE AREA MEDICAL CENTER        | CAH                 | balance sheet does not balance            |
| 150104 | WITHAM MEMORIAL HOSPITAL             | STH                 | balance sheet does not balance            |
| 450253 | BELLVILLE MEDICAL CENTER             | STH                 | balance sheet does not balance            |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | balance sheet does not balance            |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | balance sheet does not balance            |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 | balance sheet does not balance            |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | balance sheet does not balance            |
| 161318 | VETERANS MEMORIAL HOSPITAL           | CAH                 | balance sheet does not balance            |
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
| 261333 | PIKE COUNTY MEMORIAL HOSPITAL        | CAH                 | balance sheet does not balance            |
| 314011 | UNIVERSITY BEHAVIORAL HEALTHCARE     | PH                  | balance sheet does not balance            |
| 370078 | OSU MEDICAL CENTER                   | STH                 | balance sheet does not balance            |
| 260061 | NEVADA REGIONAL MEDICAL CENTER       | STH                 | balance sheet does not balance            |
| 403301 | UNIVERSITY PEDIATRIC HOSPITAL        | CH                  | balance sheet does not balance            |
| 524008 | MENDOTA MENTAL HEALTH INSTITUTE      | PH                  | balance sheet does not balance            |
| 524002 | WINNEBAGO MENTAL HEALTH INSTITUTE    | PH                  | balance sheet does not balance            |
| 420117 | MEDICAL UNIVERSITY HOSPITAL AUTHORIT | STH                 | balance sheet does not balance            |
| 330008 | WYOMING COUNTY COMMUNITY HOSPITAL    | STH                 | balance sheet does not balance            |
| 440002 | JACKSON-MADISON COUNTY GENERAL HOSP  | STH                 | balance sheet does not balance            |
| 440059 | COOKEVILLE REGIONAL MEDICAL CENTER   | STH                 | balance sheet does not balance            |
| 014007 | BRYCE HOSPITAL                       | PH                  | balance sheet does not balance            |
| 420055 | MUSC HEALTH MARION  MEDICAL CENTER   | STH                 | balance sheet does not balance            |
| 520098 | UNIVERSITY OF WI HOSPITALS & CLINICS | STH                 | balance sheet does not balance            |
| 100281 | MEMORIAL HOSPITAL WEST               | STH                 | balance sheet does not balance            |
| 100285 | MEMORIAL HOSPITAL MIRAMAR            | STH                 | balance sheet does not balance            |
| 330060 | CARTHAGE AREA HOSPITAL               | STH                 | no balance sheet reported                 |
| 010175 | EAMC-LANIER                          | STH                 | no balance sheet reported                 |
| 440001 | UNICOI COUNTY HOSPITAL               | STH                 | no balance sheet reported                 |
| 370247 | EHC ARDMORE LLC                      | STH                 | no balance sheet reported                 |
| 670259 | CAPROCK HOSPITAL                     | STH                 | no balance sheet reported                 |
| 064029 | JOHNSTOWN HEIGHTS BEHAVIORAL HEALTH  | PH                  | no balance sheet reported                 |
| 320057 | SANTA FE INDIAN HOSPITAL             | STH                 | no balance sheet reported                 |
| 452111 | THE HEART HOSPITAL CORINTH           | LTCH                | no balance sheet reported                 |
| 194122 | GBC BEHAVIORAL HEALTH                | PH                  | no balance sheet reported                 |
| 330060 | CARTHAGE AREA HOSPITAL               | STH                 | no balance sheet reported                 |
| 670010 | MAYHILL HOSPITAL                     | STH                 | no balance sheet reported                 |
| 514011 | HIGHLAND-CLARKSBURG HOSPITAL         | PH                  | no balance sheet reported                 |
| 014014 | BAYPOINTE HEALTH                     | PH                  | no balance sheet reported                 |
| 021309 | KANAKANAK HOSPITAL                   | CAH                 | no balance sheet reported                 |
| 031307 | PARKER INDIAN HEALTH CENTER          | CAH                 | no balance sheet reported                 |
| 031305 | HOPI HEALTH CENTER                   | CAH                 | no balance sheet reported                 |
| 031308 | HU HU KAM MEMORIAL HOSPITAL          | CAH                 | no balance sheet reported                 |
| 371333 | CREEK NATION COMMUNITY HOSPITAL      | CAH                 | no balance sheet reported                 |
| 021310 | MANIILAQ HEALTH CENTER               | CAH                 | no balance sheet reported                 |
| 351364 | STANDING ROCK IHS HOSPITAL           | CAH                 | no balance sheet reported                 |
| 234026 | KALAMAZOO PSYCHIATRIC HOSPITAL       | PH                  | no balance sheet reported                 |
| 660001 | COMMONWEALTH HEALTH CENTER           | STH                 | no balance sheet reported                 |
| 101309 | HENDRY REGIONAL MEDICAL CENTER       | CAH                 | no balance sheet reported                 |
| 170014 | ADVENTHEALTH OTTAWA                  | STH                 | no balance sheet reported                 |
| 094001 | ST. ELIZABETHS HOSPITAL              | PH                  | no balance sheet reported                 |
| 031320 | SAN CARLOS APACHE HEALTHCARE CORP    | CAH                 | no balance sheet reported                 |
| 241358 | CASS LAKE INDIAN HOSPITAL            | CAH                 | no balance sheet reported                 |
| 271315 | FORT BELKNAP HEALTH CENTER           | CAH                 | no balance sheet reported                 |
| 271339 | CROW/NORTHERN CHEYENNE INDIAN HOSPIT | CAH                 | no balance sheet reported                 |
| 431383 | PHS HOSPITAL - EAGLE BUTTE           | CAH                 | no balance sheet reported                 |
| 330044 | WYNN HOSPITAL                        | STH                 | no balance sheet reported                 |
| 030113 | USPHS HOSPITAL-WHITERIVER            | STH                 | no balance sheet reported                 |
| 104078 | SUNCOAST BEHAVIORAL HEALTH CENTER    | PH                  | no balance sheet reported                 |
| 053038 | TOTALLY KIDS REHABILITATION HOSPITAL | RH                  | no balance sheet reported                 |
| 374012 | BROOKHAVEN MEADOWBROOK HOSPITAL      | PH                  | no balance sheet reported                 |
| 320060 | ZUNI COMPREHENSIVE HEALTH CENTER     | STH                 | no balance sheet reported                 |
| 051990 | SUNLAND HOME FOUNDATION              | RNMHC               | no balance sheet reported                 |
| 454153 | CARRUS BEHAVIORAL HOSPITAL           | PH                  | no balance sheet reported                 |
| 240206 | RED LAKE INDIAN HOSPITAL             | STH                 | no balance sheet reported                 |
| 314024 | MEADOWVIEW PSYCHIATRIC HOSPITAL      | PH                  | no balance sheet reported                 |
| 313302 | WEISMAN CHILDRENS REHAB HOSPITAL     | CH                  | no balance sheet reported                 |
| 244016 | PRAIRIECARE                          | PH                  | no balance sheet reported                 |
| 374017 | WILLOW CREST HOSPITAL                | PH                  | no balance sheet reported                 |
| 350063 | QUENTIN N BURDICK MEMORIAL HOSPITAL  | STH                 | no balance sheet reported                 |
| 320062 | CROWNPOINT INDIAN HOSPITAL           | STH                 | no balance sheet reported                 |
| 370170 | LAWTON INDIAN HOSPITAL               | STH                 | no balance sheet reported                 |
| 050070 | KFH - SOUTH SAN FRANCISCO            | STH                 | no balance sheet reported                 |
| 050071 | KFH - SANTA CLARA                    | STH                 | no balance sheet reported                 |
| 050072 | KFH - WALNUT CREEK                   | STH                 | no balance sheet reported                 |
| 050411 | KFH - SOUTH BAY                      | STH                 | no balance sheet reported                 |
| 050510 | KFH - SAN RAFAEL                     | STH                 | no balance sheet reported                 |
| 050541 | KFH - REDWOOD CITY                   | STH                 | no balance sheet reported                 |
| 050604 | KFH- SAN JOSE                        | STH                 | no balance sheet reported                 |
| 050677 | KFH - WOODLAND HILLS                 | STH                 | no balance sheet reported                 |
| 050076 | KFH - SAN FRANCISCO                  | STH                 | no balance sheet reported                 |
| 050512 | KFH - FREMONT                        | STH                 | no balance sheet reported                 |
| 050690 | KFH - SANTA ROSA                     | STH                 | no balance sheet reported                 |
| 050710 | KFH - FRESNO                         | STH                 | no balance sheet reported                 |
| 050855 | KFH - SAN MARCOS                     | STH                 | no balance sheet reported                 |
| 414003 | EMMA P. BRADLEY HOSPITAL             | PH                  | no balance sheet reported                 |
| 050748 | KFH - MANTECA                        | STH                 | no balance sheet reported                 |
| 050075 | KFH - OAKLAND                        | STH                 | no balance sheet reported                 |
| 050138 | KFH - LOS ANGELES                    | STH                 | no balance sheet reported                 |
| 050139 | KFH - DOWNEY                         | STH                 | no balance sheet reported                 |
| 050140 | KFH - FONTANA                        | STH                 | no balance sheet reported                 |
| 050515 | KFH - SAN DIEGO                      | STH                 | no balance sheet reported                 |
| 061315 | YUMA DISTRICT HOSPITAL               | CAH                 | no balance sheet reported                 |
| 050137 | KFH - PANORAMA CITY                  | STH                 | no balance sheet reported                 |
| 370171 | CHEROKEE NATION WW HASTINGS HOSPITAL | STH                 | no balance sheet reported                 |
| 150158 | IU HEALTH WEST HOSPITAL              | STH                 | no balance sheet reported                 |
| 050073 | KFH - VALLEJO                        | STH                 | no balance sheet reported                 |
| 050425 | KFH - SACRAMENTO                     | STH                 | no balance sheet reported                 |
| 050561 | KFH - WEST LOS ANGELES               | STH                 | no balance sheet reported                 |
| 050609 | KFH - OC-ANAHEIM                     | STH                 | no balance sheet reported                 |
| 050674 | KFH - SOUTH SACRAMENTO               | STH                 | no balance sheet reported                 |
| 050686 | KFH - RIVERSIDE                      | STH                 | no balance sheet reported                 |
| 050723 | KFH - BALDWIN PARK                   | STH                 | no balance sheet reported                 |
| 050760 | KFH - ANTIOCH                        | STH                 | no balance sheet reported                 |
| 050765 | KFH - MORENO VALLEY                  | STH                 | no balance sheet reported                 |
| 050772 | KFH - ROSEVILLE                      | STH                 | no balance sheet reported                 |
| 050777 | KFH - SAN LEANDRO                    | STH                 | no balance sheet reported                 |
| 050767 | KFH - VACAVILLE                      | STH                 | no balance sheet reported                 |
| 263304 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | no balance sheet reported                 |
| 380091 | KAISER SUNNYSIDE MEDICAL CENTER      | STH                 | no balance sheet reported                 |
| 423300 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | no balance sheet reported                 |
| 380103 | KAISER WESTSIDE MEDICAL CENTER       | STH                 | no balance sheet reported                 |
| 370180 | CHICKASAW NATION MEDICAL CENTER      | STH                 | no balance sheet reported                 |
| 100181 | LARKIN COMMUNITY HOSPITAL            | STH                 | no balance sheet reported                 |
| 150161 | IU HEALTH NORTH HOSPITAL             | STH                 | no balance sheet reported                 |
| 330006 | ST. JOSEPHS MEDICAL CENTER           | STH                 | no balance sheet reported                 |
| 320061 | GALLUP INDIAN MEDICAL CENTER         | STH                 | no balance sheet reported                 |
| 030084 | CHINLE COMPREHENSIVE CARE FACILITY   | STH                 | no balance sheet reported                 |
| 330229 | BROOKS-TLC HOSPITAL SYSTEM  INC.     | STH                 | no balance sheet reported                 |
| 020026 | ALASKA NATIVE MEDICAL CENTER         | STH                 | no balance sheet reported                 |
| 030071 | FORT DEFIANCE INDIAN HOSPITAL        | STH                 | no balance sheet reported                 |
| 270074 | BLACKFEET COMMUNITY HOSPITAL         | STH                 | no balance sheet reported                 |
| 340156 | CHEROKEE INDIAN HOSPITAL AUTHORITY   | STH                 | no balance sheet reported                 |
| 363304 | CHILDRENS HOSPITAL FOR REHABILITATI  | CH                  | no balance sheet reported                 |
| 363308 | SHRINERS HOSPITALS FOR CHILDREN - C  | CH                  | no balance sheet reported                 |
| 250127 | CHOCTAW HEALTH CENTER                | STH                 | no balance sheet reported                 |
| 331324 | CARTHAGE AREA HOSPITAL               | CAH                 | no balance sheet reported                 |
| 060071 | DELTA COUNTY MEMORIAL HOSPITAL       | STH                 | no balance sheet reported                 |
| 370172 | CHOCTAW NATION HEALTH CARE CENTER    | STH                 | no balance sheet reported                 |
| 430084 | USPHS HOSPITAL - ROSEBUD             | STH                 | no balance sheet reported                 |
| 430098 | PINE RIDGE HOSPITAL                  | STH                 | no balance sheet reported                 |
| 454026 | WEST OAKS HOSPITAL                   | PH                  | no balance sheet reported                 |
| 030078 | PHOENIX INDIAN MEDICAL CENTER        | STH                 | no balance sheet reported                 |
| 210017 | GARRETT COUNTY MEMORIAL HOSPITAL     | STH                 | no balance sheet reported                 |
| 334067 | NEW YORK CITY CHILDRENS PSYCH CENTER | PH                  | no balance sheet reported                 |
| 380047 | ST CHARLES MEDICAL CENTER            | STH                 | no balance sheet reported                 |
| 381313 | ST. CHARLES MED CTR - PRINEVILLE     | CAH                 | no balance sheet reported                 |
| 020018 | YK DELTA REGIONAL HOSPITAL           | STH                 | no balance sheet reported                 |
| 030073 | TUBA CITY REG HEALTH CARE CORP       | STH                 | no balance sheet reported                 |
| 370173 | CLAREMORE INDIAN HOSPITAL            | STH                 | no balance sheet reported                 |
| 021314 | MT EDGECUMBE HOSPITAL                | CAH                 | no balance sheet reported                 |
| 170199 | MINIMALLY INVASIVE SURGERY HOSPITAL  | STH                 | no balance sheet reported                 |
| 334065 | WESTERN NEW YORK CHILDRENS PSYCHIAT  | PH                  | no balance sheet reported                 |
| 333301 | BLYTHEDALE CHILDRENS HOSPITAL        | CH                  | no balance sheet reported                 |
| 030074 | SELLS HOSPITAL                       | STH                 | no balance sheet reported                 |
| 280059 | TWELVE CLANS UNITY HOSPITAL          | STH                 | no balance sheet reported                 |
| 320059 | NORTHERN NAVAJO MEDICAL CENTER       | STH                 | no balance sheet reported                 |
| 334064 | SAGAMORE CHILDRENS PSYCH CENTER      | PH                  | no balance sheet reported                 |
| 334066 | ROCKLAND CHILDRENS PSYCHIATRIC CENT  | PH                  | no balance sheet reported                 |
| 453311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | no balance sheet reported                 |
| 403028 | VARMED                               | RH                  | no balance sheet reported                 |
| 184018 | BELLEFONTE HOSPITAL AND RECOVERY CEN | PH                  | no balance sheet reported                 |
| 190320 | RISE COMMUNITY HOSPITAL LLC          | STH                 | no balance sheet reported                 |
| 500052 | KFH - WASHINGTON                     | STH                 | no balance sheet reported                 |
| 390211 | SHARON REGIONAL HEALTH SYSTEM        | STH                 | no balance sheet reported                 |
| 362024 | SELECT SPECIALTY HOSPITAL YOUNGSTOWN | LTCH                | no balance sheet reported                 |
| 393309 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | no balance sheet reported                 |
| 670331 | MID COAST MEDICAL CENTER - TRINITY   | STH                 | no balance sheet reported                 |
| 400139 | HOSPITAL EPISCOPAL                   | STH                 | no balance sheet reported                 |
| 194119 | FREEDOM BEHAVIORAL HEALTH SYSTEM     | PH                  | no balance sheet reported                 |
| 381324 | ST CHARLES MADRAS                    | CAH                 | no balance sheet reported                 |
| 223304 | THE SHRINERS HOSPITAL FOR CHILDREN   | CH                  | no balance sheet reported                 |
| 143302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | no balance sheet reported                 |
| 314020 | ESSEX COUNTY HOSPITAL CENTER         | PH                  | no balance sheet reported                 |
| 394038 | FOUNDATIONS BEHAVIORAL HEALTH        | PH                  | no balance sheet reported                 |
| 014006 | MOUNTAIN VIEW HOSPITAL               | PH                  | no balance sheet reported                 |
| 493300 | CUMBERLAND HOSPITAL LLC              | CH                  | no balance sheet reported                 |
| 123301 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | no balance sheet reported                 |
| 503302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | no balance sheet reported                 |
| 510094 | WILLIAMSON MEMORIAL                  | STH                 | no balance sheet reported                 |
| 054150 | KAISER PERMANENTE PSYCHIATRIC FACILI | PH                  | no balance sheet reported                 |
| 104084 | 901 45TH STREET WEST PALM BEACH FLOR | PH                  | no balance sheet reported                 |
| 324015 | NEW MEXICO BEHAVIORAL HEALTHCARE LLC | PH                  | no balance sheet reported                 |
| 464007 | BENCHMARK BEHAVIORAL HEALTH SYSTEM I | PH                  | no balance sheet reported                 |
| 053311 | SHRINERS HOSPITAL CHILDREN           | CH                  | no balance sheet reported                 |
| 383300 | SHCRINERS HOSPITALS FOR CHILDREN     | CH                  | no balance sheet reported                 |
| 030195 | KAYENTA ALTERNATIVE RURAL HOSPITAL   | STH                 | no balance sheet reported                 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | no balance sheet reported                 |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | no balance sheet reported                 |
| 429801 | PH TRANSPLANT CENTER                 | TC                  | no balance sheet reported                 |
| 364053 | HIGHLAND SPRINGS                     | PH                  | no balance sheet reported                 |
| 134018 | STATE HOSPITAL WEST                  | PH                  | no balance sheet reported                 |
| 331990 | HIGH RIDGE HOUSE                     | RNMHC               | no balance sheet reported                 |
| 194118 | MERCY BEHAVIORAL HOSPITAL            | PH                  | no balance sheet reported                 |
| 400010 | CASTANER HOSPITAL                    | STH                 | no balance sheet reported                 |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 | no balance sheet reported                 |
| 144039 | GARFIELD PARK HOSPITAL               | PH                  | no balance sheet reported                 |
| 373300 | J D MCCARTY HANDICAPPED CTR          | CH                  | no balance sheet reported                 |
| 014000 | HILL CREST HOSPITAL                  | PH                  | no balance sheet reported                 |
| 014013 | PREMIER BEH SOLUTIONS OF ALABAMA     | PH                  | no balance sheet reported                 |
| 464001 | UTAH STATE HOSPITAL                  | PH                  | no balance sheet reported                 |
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
| 194008 | EAST LA STATE MENTAL HEALTH SYSTEM   | PH                  | no balance sheet reported                 |
| 213300 | MT WASHINGTON PEDIATRIC HOSPITAL  IN | CH                  | no balance sheet reported                 |
| 364067 | BLUESTONE CHILD AND ADOLESCENT PSYCH | PH                  | no balance sheet reported                 |
| 381316 | PEACE HARBOR HOSPITAL                | CAH                 | no balance sheet reported                 |
| 500050 | PEACEHEALTH SOUTHWEST MEDICAL CENTER | STH                 | no balance sheet reported                 |
| 104007 | NORTHEAST FLORIDA STATE HOSPITAL     | PH                  | no balance sheet reported                 |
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
| 024002 | ALASKA PSYCHIATRIC INSTITUTE         | PH                  | no balance sheet reported                 |
| 054028 | GATEWAYS HOSPITAL                    | PH                  | no balance sheet reported                 |
| 053308 | HEALTHBRIDGE CHILDRENS HOSPITAL ORAN | CH                  | no balance sheet reported                 |
| 394001 | NORRISTOWN STATE HOSPITAL            | PH                  | no balance sheet reported                 |
| 394016 | WARREN STATE HOSPITAL                | PH                  | no balance sheet reported                 |
| 394026 | TORRANCE STATE                       | PH                  | no balance sheet reported                 |
| 394012 | CLARKS SUMMIT STATE  HOSPITAL        | PH                  | no balance sheet reported                 |
| 394014 | WERNERSVILLE STATE HOSPITAL          | PH                  | no balance sheet reported                 |
| 394004 | DANVILLE STATE                       | PH                  | no balance sheet reported                 |
| 044017 | METHODIST BEHAVIORAL HOSPITAL        | PH                  | no balance sheet reported                 |
| 050435 | FALLBROOK DISTRICT HOSPITAL          | STH                 | no balance sheet reported                 |
| 010118 | VAUGHAN REGIONAL MEDICAL CENTER      | STH                 | no balance sheet reported                 |
| 180154 | PINEVILLE COMMUNITY HEALTH CENTER    | STH                 | no balance sheet reported                 |
| 051339 | PALO VERDE HOSPITAL                  | CAH                 | no balance sheet reported                 |
| 010175 | EAMC-LANIER                          | STH                 | net patient revenue missing or zero       |
| 440001 | UNICOI COUNTY HOSPITAL               | STH                 | net patient revenue missing or zero       |
| 370247 | EHC ARDMORE LLC                      | STH                 | net patient revenue missing or zero       |
| 670259 | CAPROCK HOSPITAL                     | STH                 | net patient revenue missing or zero       |
| 064029 | JOHNSTOWN HEIGHTS BEHAVIORAL HEALTH  | PH                  | net patient revenue missing or zero       |
| 320057 | SANTA FE INDIAN HOSPITAL             | STH                 | net patient revenue missing or zero       |
| 452111 | THE HEART HOSPITAL CORINTH           | LTCH                | net patient revenue missing or zero       |
| 194122 | GBC BEHAVIORAL HEALTH                | PH                  | net patient revenue missing or zero       |
| 514011 | HIGHLAND-CLARKSBURG HOSPITAL         | PH                  | net patient revenue missing or zero       |
| 014014 | BAYPOINTE HEALTH                     | PH                  | net patient revenue missing or zero       |
| 021309 | KANAKANAK HOSPITAL                   | CAH                 | net patient revenue missing or zero       |
| 370057 | MUSCOGEE CREEK NATION MED CENTER     | STH                 | net patient revenue missing or zero       |
| 031307 | PARKER INDIAN HEALTH CENTER          | CAH                 | net patient revenue missing or zero       |
| 301306 | CONCORD HOSPITAL - FRANKLIN          | CAH                 | net patient revenue missing or zero       |
| 031305 | HOPI HEALTH CENTER                   | CAH                 | net patient revenue missing or zero       |
| 031308 | HU HU KAM MEMORIAL HOSPITAL          | CAH                 | net patient revenue missing or zero       |
| 370244 | CREEK NATION HOSPITAL COUNCIL OAK    | STH                 | net patient revenue missing or zero       |
| 371333 | CREEK NATION COMMUNITY HOSPITAL      | CAH                 | net patient revenue missing or zero       |
| 021310 | MANIILAQ HEALTH CENTER               | CAH                 | net patient revenue missing or zero       |
| 010780 | EAMC-LANIER                          | STH                 | net patient revenue missing or zero       |
| 351364 | STANDING ROCK IHS HOSPITAL           | CAH                 | net patient revenue missing or zero       |
| 660001 | COMMONWEALTH HEALTH CENTER           | STH                 | net patient revenue missing or zero       |
| 101309 | HENDRY REGIONAL MEDICAL CENTER       | CAH                 | net patient revenue missing or zero       |
| 170014 | ADVENTHEALTH OTTAWA                  | STH                 | net patient revenue missing or zero       |
| 094001 | ST. ELIZABETHS HOSPITAL              | PH                  | net patient revenue missing or zero       |
| 031320 | SAN CARLOS APACHE HEALTHCARE CORP    | CAH                 | net patient revenue missing or zero       |
| 241358 | CASS LAKE INDIAN HOSPITAL            | CAH                 | net patient revenue missing or zero       |
| 271315 | FORT BELKNAP HEALTH CENTER           | CAH                 | net patient revenue missing or zero       |
| 271339 | CROW/NORTHERN CHEYENNE INDIAN HOSPIT | CAH                 | net patient revenue missing or zero       |
| 431383 | PHS HOSPITAL - EAGLE BUTTE           | CAH                 | net patient revenue missing or zero       |
| 030113 | USPHS HOSPITAL-WHITERIVER            | STH                 | net patient revenue missing or zero       |
| 104078 | SUNCOAST BEHAVIORAL HEALTH CENTER    | PH                  | net patient revenue missing or zero       |
| 053038 | TOTALLY KIDS REHABILITATION HOSPITAL | RH                  | net patient revenue missing or zero       |
| 374012 | BROOKHAVEN MEADOWBROOK HOSPITAL      | PH                  | net patient revenue missing or zero       |
| 320060 | ZUNI COMPREHENSIVE HEALTH CENTER     | STH                 | net patient revenue missing or zero       |
| 051990 | SUNLAND HOME FOUNDATION              | RNMHC               | net patient revenue missing or zero       |
| 454153 | CARRUS BEHAVIORAL HOSPITAL           | PH                  | net patient revenue missing or zero       |
| 240206 | RED LAKE INDIAN HOSPITAL             | STH                 | net patient revenue missing or zero       |
| 313302 | WEISMAN CHILDRENS REHAB HOSPITAL     | CH                  | net patient revenue missing or zero       |
| 244016 | PRAIRIECARE                          | PH                  | net patient revenue missing or zero       |
| 374017 | WILLOW CREST HOSPITAL                | PH                  | net patient revenue missing or zero       |
| 350063 | QUENTIN N BURDICK MEMORIAL HOSPITAL  | STH                 | net patient revenue missing or zero       |
| 320062 | CROWNPOINT INDIAN HOSPITAL           | STH                 | net patient revenue missing or zero       |
| 370170 | LAWTON INDIAN HOSPITAL               | STH                 | net patient revenue missing or zero       |
| 414003 | EMMA P. BRADLEY HOSPITAL             | PH                  | net patient revenue missing or zero       |
| 061315 | YUMA DISTRICT HOSPITAL               | CAH                 | net patient revenue missing or zero       |
| 370171 | CHEROKEE NATION WW HASTINGS HOSPITAL | STH                 | net patient revenue missing or zero       |
| 263304 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | net patient revenue missing or zero       |
| 423300 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | net patient revenue missing or zero       |
| 370180 | CHICKASAW NATION MEDICAL CENTER      | STH                 | net patient revenue missing or zero       |
| 320061 | GALLUP INDIAN MEDICAL CENTER         | STH                 | net patient revenue missing or zero       |
| 030084 | CHINLE COMPREHENSIVE CARE FACILITY   | STH                 | net patient revenue missing or zero       |
| 020026 | ALASKA NATIVE MEDICAL CENTER         | STH                 | net patient revenue missing or zero       |
| 030071 | FORT DEFIANCE INDIAN HOSPITAL        | STH                 | net patient revenue missing or zero       |
| 270074 | BLACKFEET COMMUNITY HOSPITAL         | STH                 | net patient revenue missing or zero       |
| 340156 | CHEROKEE INDIAN HOSPITAL AUTHORITY   | STH                 | net patient revenue missing or zero       |
| 363304 | CHILDRENS HOSPITAL FOR REHABILITATI  | CH                  | net patient revenue missing or zero       |
| 363308 | SHRINERS HOSPITALS FOR CHILDREN - C  | CH                  | net patient revenue missing or zero       |
| 250127 | CHOCTAW HEALTH CENTER                | STH                 | net patient revenue missing or zero       |
| 370172 | CHOCTAW NATION HEALTH CARE CENTER    | STH                 | net patient revenue missing or zero       |
| 430084 | USPHS HOSPITAL - ROSEBUD             | STH                 | net patient revenue missing or zero       |
| 430098 | PINE RIDGE HOSPITAL                  | STH                 | net patient revenue missing or zero       |
| 454026 | WEST OAKS HOSPITAL                   | PH                  | net patient revenue missing or zero       |
| 030078 | PHOENIX INDIAN MEDICAL CENTER        | STH                 | net patient revenue missing or zero       |
| 210017 | GARRETT COUNTY MEMORIAL HOSPITAL     | STH                 | net patient revenue missing or zero       |
| 334067 | NEW YORK CITY CHILDRENS PSYCH CENTER | PH                  | net patient revenue missing or zero       |
| 020018 | YK DELTA REGIONAL HOSPITAL           | STH                 | net patient revenue missing or zero       |
| 030073 | TUBA CITY REG HEALTH CARE CORP       | STH                 | net patient revenue missing or zero       |
| 370173 | CLAREMORE INDIAN HOSPITAL            | STH                 | net patient revenue missing or zero       |
| 021314 | MT EDGECUMBE HOSPITAL                | CAH                 | net patient revenue missing or zero       |
| 170199 | MINIMALLY INVASIVE SURGERY HOSPITAL  | STH                 | net patient revenue missing or zero       |
| 334065 | WESTERN NEW YORK CHILDRENS PSYCHIAT  | PH                  | net patient revenue missing or zero       |
| 333301 | BLYTHEDALE CHILDRENS HOSPITAL        | CH                  | net patient revenue missing or zero       |
| 030074 | SELLS HOSPITAL                       | STH                 | net patient revenue missing or zero       |
| 280059 | TWELVE CLANS UNITY HOSPITAL          | STH                 | net patient revenue missing or zero       |
| 320059 | NORTHERN NAVAJO MEDICAL CENTER       | STH                 | net patient revenue missing or zero       |
| 334064 | SAGAMORE CHILDRENS PSYCH CENTER      | PH                  | net patient revenue missing or zero       |
| 334066 | ROCKLAND CHILDRENS PSYCHIATRIC CENT  | PH                  | net patient revenue missing or zero       |
| 453311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | net patient revenue missing or zero       |
| 403028 | VARMED                               | RH                  | net patient revenue missing or zero       |
| 184018 | BELLEFONTE HOSPITAL AND RECOVERY CEN | PH                  | net patient revenue missing or zero       |
| 190320 | RISE COMMUNITY HOSPITAL LLC          | STH                 | net patient revenue missing or zero       |
| 390211 | SHARON REGIONAL HEALTH SYSTEM        | STH                 | net patient revenue missing or zero       |
| 362024 | SELECT SPECIALTY HOSPITAL YOUNGSTOWN | LTCH                | net patient revenue missing or zero       |
| 393309 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | net patient revenue missing or zero       |
| 670331 | MID COAST MEDICAL CENTER - TRINITY   | STH                 | net patient revenue missing or zero       |
| 400139 | HOSPITAL EPISCOPAL                   | STH                 | net patient revenue missing or zero       |
| 194119 | FREEDOM BEHAVIORAL HEALTH SYSTEM     | PH                  | net patient revenue missing or zero       |
| 223304 | THE SHRINERS HOSPITAL FOR CHILDREN   | CH                  | net patient revenue missing or zero       |
| 143302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | net patient revenue missing or zero       |
| 394038 | FOUNDATIONS BEHAVIORAL HEALTH        | PH                  | net patient revenue missing or zero       |
| 014006 | MOUNTAIN VIEW HOSPITAL               | PH                  | net patient revenue missing or zero       |
| 493300 | CUMBERLAND HOSPITAL LLC              | CH                  | net patient revenue missing or zero       |
| 123301 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | net patient revenue missing or zero       |
| 503302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | net patient revenue missing or zero       |
| 510094 | WILLIAMSON MEMORIAL                  | STH                 | net patient revenue missing or zero       |
| 054150 | KAISER PERMANENTE PSYCHIATRIC FACILI | PH                  | net patient revenue missing or zero       |
| 104084 | 901 45TH STREET WEST PALM BEACH FLOR | PH                  | net patient revenue missing or zero       |
| 324015 | NEW MEXICO BEHAVIORAL HEALTHCARE LLC | PH                  | net patient revenue missing or zero       |
| 464007 | BENCHMARK BEHAVIORAL HEALTH SYSTEM I | PH                  | net patient revenue missing or zero       |
| 053311 | SHRINERS HOSPITAL CHILDREN           | CH                  | net patient revenue missing or zero       |
| 383300 | SHCRINERS HOSPITALS FOR CHILDREN     | CH                  | net patient revenue missing or zero       |
| 030195 | KAYENTA ALTERNATIVE RURAL HOSPITAL   | STH                 | net patient revenue missing or zero       |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | net patient revenue missing or zero       |
| 429801 | PH TRANSPLANT CENTER                 | TC                  | net patient revenue missing or zero       |
| 364053 | HIGHLAND SPRINGS                     | PH                  | net patient revenue missing or zero       |
| 134018 | STATE HOSPITAL WEST                  | PH                  | net patient revenue missing or zero       |
| 331990 | HIGH RIDGE HOUSE                     | RNMHC               | net patient revenue missing or zero       |
| 194118 | MERCY BEHAVIORAL HOSPITAL            | PH                  | net patient revenue missing or zero       |
| 400010 | CASTANER HOSPITAL                    | STH                 | net patient revenue missing or zero       |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 | net patient revenue missing or zero       |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 | net patient revenue missing or zero       |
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
| 521357 | MERCY WALWORTH HOSPITAL              | CAH                 | net patient revenue missing or zero       |
| 194008 | EAST LA STATE MENTAL HEALTH SYSTEM   | PH                  | net patient revenue missing or zero       |
| 213300 | MT WASHINGTON PEDIATRIC HOSPITAL  IN | CH                  | net patient revenue missing or zero       |
| 364067 | BLUESTONE CHILD AND ADOLESCENT PSYCH | PH                  | net patient revenue missing or zero       |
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
| 074011 | CONNECTICUT MENTAL HEALTH CENTER     | PH                  | net patient revenue missing or zero       |
| 193092 | BETHESDA REHABILITATION HOSPITALINC  | RH                  | net patient revenue missing or zero       |
| 334021 | MOHAWK VALLEY P.C.                   | PH                  | net patient revenue missing or zero       |
| 304001 | HAMPSTEAD HOSPITAL                   | PH                  | net patient revenue missing or zero       |
| 250134 | WHITFIELD MEDICAL SURGICAL CENTER    | STH                 | net patient revenue missing or zero       |
| 444033 | COMPASS INTERVENTION CENTER          | PH                  | net patient revenue missing or zero       |
| 054149 | WILLOW ROCK CENTER                   | PH                  | net patient revenue missing or zero       |
| 274004 | MONTANA CHILDRENS HOME AND HOSPITAL  | PH                  | net patient revenue missing or zero       |
| 374025 | OAKWOOD SPRINGS                      | PH                  | net patient revenue missing or zero       |
| 024002 | ALASKA PSYCHIATRIC INSTITUTE         | PH                  | net patient revenue missing or zero       |
| 054028 | GATEWAYS HOSPITAL                    | PH                  | net patient revenue missing or zero       |
| 053308 | HEALTHBRIDGE CHILDRENS HOSPITAL ORAN | CH                  | net patient revenue missing or zero       |
| 394001 | NORRISTOWN STATE HOSPITAL            | PH                  | net patient revenue missing or zero       |
| 394016 | WARREN STATE HOSPITAL                | PH                  | net patient revenue missing or zero       |
| 394026 | TORRANCE STATE                       | PH                  | net patient revenue missing or zero       |
| 394012 | CLARKS SUMMIT STATE  HOSPITAL        | PH                  | net patient revenue missing or zero       |
| 394014 | WERNERSVILLE STATE HOSPITAL          | PH                  | net patient revenue missing or zero       |
| 394004 | DANVILLE STATE                       | PH                  | net patient revenue missing or zero       |
| 044017 | METHODIST BEHAVIORAL HOSPITAL        | PH                  | net patient revenue missing or zero       |
| 050435 | FALLBROOK DISTRICT HOSPITAL          | STH                 | net patient revenue missing or zero       |
| 010118 | VAUGHAN REGIONAL MEDICAL CENTER      | STH                 | net patient revenue missing or zero       |
| 114029 | EAST CENTRAL REGIONAL HOSPITAL       | PH                  | net patient revenue missing or zero       |
| 100285 | MEMORIAL HOSPITAL MIRAMAR            | STH                 | net patient revenue missing or zero       |
| 180154 | PINEVILLE COMMUNITY HEALTH CENTER    | STH                 | net patient revenue missing or zero       |
| 051339 | PALO VERDE HOSPITAL                  | CAH                 | net patient revenue missing or zero       |
| 451329 | RANKIN COUNTY HOSPITAL DISTRICT      | CAH                 | net patient revenue exceeds gross charges |
| 171301 | GREAT PLAINS OF ELLINWOOD  INC.      | CAH                 | net patient revenue exceeds gross charges |
| 451366 | COCHRAN MEMORIAL HOSPITAL            | CAH                 | net patient revenue exceeds gross charges |
| 280779 | WARREN MEMORIAL HOSPITAL             | STH                 | net patient revenue exceeds gross charges |
| 191300 | ST. HELENA PARISH HOSPITAL           | CAH                 | net patient revenue exceeds gross charges |
| 171306 | WICHITA COUNTY HEALTH CENTER         | CAH                 | net patient revenue exceeds gross charges |
| 171334 | MEDICINE LODGE MEMORIAL HOSPITAL     | CAH                 | net patient revenue exceeds gross charges |
| 501301 | GARFIELD MEMORIAL HOSPITAL           | CAH                 | net patient revenue exceeds gross charges |
| 171304 | ASHLAND HEALTH CENTER                | CAH                 | net patient revenue exceeds gross charges |
| 171303 | LANE COUNTY HOSPITAL                 | CAH                 | net patient revenue exceeds gross charges |
| 171310 | GREAT PLAINS OF CHEYENNE COUNTY  INC | CAH                 | net patient revenue exceeds gross charges |
| 372023 | MUSCOGEE CREEK NATION LONG TERM CARE | LTCH                | net patient revenue exceeds gross charges |
| 171300 | GRISELL MEMORIAL HOSPITAL DIST #1    | CAH                 | net patient revenue exceeds gross charges |
| 061307 | RANGELY DISTRICT HOSPITAL            | CAH                 | net patient revenue exceeds gross charges |
| 171309 | JEWELL COUNTY HOSPITAL               | CAH                 | net patient revenue exceeds gross charges |
| 171332 | KIOWA COUNTY MEMORIAL HOSPITAL       | CAH                 | net patient revenue exceeds gross charges |
| 171312 | COMANCHE COUNTY HOSPITAL             | CAH                 | net patient revenue exceeds gross charges |
| 461305 | MILFORD  MEMORIAL HOSPITAL           | CAH                 | net patient revenue exceeds gross charges |
| 171323 | STAFFORD COUNTY HOSPITAL             | CAH                 | net patient revenue exceeds gross charges |
| 171322 | HAMILTON COUNTY HOSPITAL             | CAH                 | net patient revenue exceeds gross charges |
| 170781 | RUSH COUNTY MEMORIAL HOSPITAL        | STH                 | net patient revenue exceeds gross charges |
| 171360 | LINCOLN COUNTY HOSPITAL              | CAH                 | net patient revenue exceeds gross charges |
| 161315 | KEOKUK COUNTY HEALTH CENTER          | CAH                 | net patient revenue exceeds gross charges |
| 051327 | SENECA DISTRICT HOSPITAL             | CAH                 | net patient revenue exceeds gross charges |
| 064001 | CO MENTAL HEALTH INSTITUTE - PUEBLO  | PH                  | net patient revenue exceeds gross charges |
| 381310 | PIONEER MEMORIAL HOSPITAL            | CAH                 | net patient revenue exceeds gross charges |
| 191319 | ACADIA-ST. LANDRY HOSPITAL           | CAH                 | net patient revenue exceeds gross charges |
| 181309 | CASEY COUNTY HOSPITAL                | CAH                 | net patient revenue exceeds gross charges |
| 281316 | WEBSTER COUNTY COMMUNITY HOSPITAL    | CAH                 | net patient revenue exceeds gross charges |
| 370214 | LINDSAY MUNICIPAL HOSPITAL AUTHORITY | STH                 | net patient revenue exceeds gross charges |
| 100053 | HIALEAH HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 100183 | CORAL GABLES HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 030037 | HONORHEALTH TEMPE MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 030121 | HONORHEALTH MOUNTAIN VISTA MED CTR   | STH                 | negative net assets (fund balance)        |
| 100029 | NORTH SHORE MEDICAL CENTER AND FMC   | STH                 | negative net assets (fund balance)        |
| 100187 | PALMETTO GENERAL HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 250174 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | negative net assets (fund balance)        |
| 430099 | REHAB & CRITICAL CARE HOSPITAL OF BL | STH                 | negative net assets (fund balance)        |
| 363048 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | negative net assets (fund balance)        |
| 314027 | MOUNTAINVIEW BEHAVIORAL HOSPITAL     | PH                  | negative net assets (fund balance)        |
| 100092 | ROCKLEDGE REGIONAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 524045 | SHOREWOOD BEHAVIORAL HEALTH          | PH                  | negative net assets (fund balance)        |
| 260160 | MERCY HOSPITAL STODDARD              | STH                 | negative net assets (fund balance)        |
| 224047 | WESTERN MASSACHUSETTS BEHAVIORAL HOS | PH                  | negative net assets (fund balance)        |
| 250038 | MADISON RIVER OAKS MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 104087 | NORTH PORT BEHAVIORAL HEALTH         | PH                  | negative net assets (fund balance)        |
| 140068 | ROSELAND COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 193094 | PATHWAY REHABILITATION HOSPITAL  LLC | RH                  | negative net assets (fund balance)        |
| 510012 | PLEASANT VALLEY HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 050125 | REGIONAL MEDICAL CENTER OF SAN JOSE  | STH                 | negative net assets (fund balance)        |
| 220036 | STEWARD ST. ELIZABETHS MEDICAL CTR   | STH                 | negative net assets (fund balance)        |
| 220111 | GOOD SAMARITAN MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 050660 | USC NORRIS CANCER HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 440780 | WAYNE MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 200041 | INLAND HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 160153 | MERCYONE SIOUXLAND MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 251309 | FIELD MEMORIAL COMMUNITY HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 010034 | COMMUNITY HOSPITAL INC.              | STH                 | negative net assets (fund balance)        |
| 021312 | SAMUEL SIMMONDS MEMORIAL HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 371301 | PRAGUE COMMUNITY HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 262013 | SSH - ST LOUIS INC.                  | LTCH                | negative net assets (fund balance)        |
| 443033 | QUILLEN REHABILITATION HOSPITAL  A   | RH                  | negative net assets (fund balance)        |
| 070003 | DAY KIMBALL HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 111332 | BROOKS COUNTY HOSPITAL               | CAH                 | negative net assets (fund balance)        |
| 362004 | DANIEL DRAKE CENTER FOR POST-ACUTE C | LTCH                | negative net assets (fund balance)        |
| 422004 | SPARTANBURG HOSPITAL FOR RESTORATIVE | LTCH                | negative net assets (fund balance)        |
| 220062 | ADCARE HOSPITAL OF WORCESTER         | STH                 | negative net assets (fund balance)        |
| 010045 | FAYETTE MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 011302 | RED BAY HOSPITAL                     | CAH                 | negative net assets (fund balance)        |
| 110032 | STEPHENS COUNTY HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 131310 | ST. LUKES JEROME LTD                 | CAH                 | negative net assets (fund balance)        |
| 250044 | BAPTIST MEM HOSPITAL BOONEVILLE      | STH                 | negative net assets (fund balance)        |
| 250085 | MARION GENERAL HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 250117 | HIGHLAND COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 250162 | OCHSNER MED CTR - HANCOCK            | STH                 | negative net assets (fund balance)        |
| 074008 | NATCHAUG HOSPITAL                    | PH                  | negative net assets (fund balance)        |
| 101311 | MADISON MEMORIAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 140052 | OSF SAINT ANTHONYS HEALTH CENTER     | STH                 | negative net assets (fund balance)        |
| 232039 | PIONEER SPECIALTY HOSPITAL           | LTCH                | negative net assets (fund balance)        |
| 251326 | JEFFERSON DAVIS GENERAL HOSPITAL     | CAH                 | negative net assets (fund balance)        |
| 251333 | PEARL RIVER COUNTY HOSPITAL          | CAH                 | negative net assets (fund balance)        |
| 422008 | PH N GREENVILLE LT ACUTE CARE HOSP   | LTCH                | negative net assets (fund balance)        |
| 490117 | CARILION TAZEWELL COMMUNITY HOSPITAL | STH                 | negative net assets (fund balance)        |
| 670132 | METHODIST SOUTHLAKE MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 040019 | FORREST CITY MEDICAL CENTER          | STH                 | negative net assets (fund balance)        |
| 042011 | ADVANCED CARE HOSPITAL OF WHITE CO.  | LTCH                | negative net assets (fund balance)        |
| 103027 | ST JOHNS REHABILITATION HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 140093 | OSF SACRED HEART MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 370166 | WAGONER HOSPITAL AUTHORITY           | STH                 | negative net assets (fund balance)        |
| 371314 | PHYSICIANS HOSPITAL AT ANADARKO      | CAH                 | negative net assets (fund balance)        |
| 400137 | DOCTORS CENTER HOSPITAL OH-DORADO    | STH                 | negative net assets (fund balance)        |
| 410013 | THE WESTERLY HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 440016 | BAPTIST MEM HOSPITAL HUNTINGDON      | STH                 | negative net assets (fund balance)        |
| 480001 | ROY L SCHNEIDER HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 100330 | MEDICAL CENTER OF DELTONA            | STH                 | negative net assets (fund balance)        |
| 520215 | MARSHFIELD MEDICAL CENTER - RIVER RE | STH                 | negative net assets (fund balance)        |
| 010019 | HELEN KELLER HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 010150 | REGIONAL MEDICAL CTR OF CENTRAL AL   | STH                 | negative net assets (fund balance)        |
| 100090 | FLAGLER HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 221304 | NORTH ADAMS REGIONAL HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 250081 | ANDERSON REGIONAL MED CTR-SOUTH CAMP | STH                 | negative net assets (fund balance)        |
| 250783 | PERRY COUNTY GENERAL HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 251315 | BAPTIST MEDICAL CENTER - LEAKE  INC. | CAH                 | negative net assets (fund balance)        |
| 251324 | WALTHALL COUNTY GENERAL HOSPITAL     | CAH                 | negative net assets (fund balance)        |
| 251331 | BMH - CALHOUN                        | CAH                 | negative net assets (fund balance)        |
| 261320 | LAFAYETTE REGIONAL HEALTH CENTER     | CAH                 | negative net assets (fund balance)        |
| 050002 | ST ROSE HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 050393 | PIH HEALTH DOWNEY HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 223032 | REHAB HOSPITAL OF CAPE & ISLANDS     | RH                  | negative net assets (fund balance)        |
| 251313 | BAPTIST MEDICAL CENTER - YAZOO       | CAH                 | negative net assets (fund balance)        |
| 371316 | STROUD REGIONAL MEDICAL CENTER       | CAH                 | negative net assets (fund balance)        |
| 100125 | HOMESTEAD HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 150075 | BLUFFTON REGIONAL MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 190318 | ACADIAN MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 220029 | ANNA JAQUES HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 480002 | GOV. JUAN F. LUIS HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 101307 | DOCTORS MEMORIAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 140012 | OSF SAINT KATHARINE MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 140294 | DEACONESS ILLINOIS CROSSROADS        | STH                 | negative net assets (fund balance)        |
| 220116 | TUFTS MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 440185 | BRADLEY MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 453317 | COOK CHILDRENS MEDICAL CENTER PROSPE | CH                  | negative net assets (fund balance)        |
| 070004 | SHARON HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 100002 | BETHESDA HOSPITAL                    | STH                 | negative net assets (fund balance)        |
| 190167 | MERCY REGIONAL MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 104057 | SPRINGBROOK HOSPITAL                 | PH                  | negative net assets (fund balance)        |
| 140113 | OSF HEART OF MARY MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 251318 | NORTH SUNFLOWER COUNTY HOSPITAL      | CAH                 | negative net assets (fund balance)        |
| 252014 | NORTH MISSISSIPPI SPECIALTY HOSPITAL | LTCH                | negative net assets (fund balance)        |
| 070029 | BRISTOL HOSPITAL  INC                | STH                 | negative net assets (fund balance)        |
| 250020 | WEBSTER HEALTH SERVICES              | STH                 | negative net assets (fund balance)        |
| 250104 | JEFF ANDERSON REGIONAL MEDICAL CENTE | STH                 | negative net assets (fund balance)        |
| 400126 | HOSP. METROPOLITANO DE SAN GERMAN    | STH                 | negative net assets (fund balance)        |
| 010044 | MARION REGIONAL MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 104082 | PALM POINT BEHAVIORAL HEALTHCARE     | PH                  | negative net assets (fund balance)        |
| 250002 | TISHOMINGO HEALTH SERVICES           | STH                 | negative net assets (fund balance)        |
| 371318 | FAIRFAX COMMUNITY HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 452114 | ATRIUM MEDICAL CENTER                | LTCH                | negative net assets (fund balance)        |
| 190086 | NORTH LOUISIANA MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 222007 | HEBREW REHABILITATION CENTER         | LTCH                | negative net assets (fund balance)        |
| 250780 | JEFFERSON COUNTY HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 650001 | GUAM MEMORIAL HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 341329 | BLUE RIDGE REGIONAL HOSPITAL         | CAH                 | negative net assets (fund balance)        |
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                | negative net assets (fund balance)        |
| 490145 | STONESPRINGS HOSPITAL CENTER         | STH                 | negative net assets (fund balance)        |
| 010061 | HIGHLANDS MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 172005 | SSH - KANSAS CITY                    | LTCH                | negative net assets (fund balance)        |
| 280779 | WARREN MEMORIAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 440159 | DELTA MEDICAL CENTER MEMPHIS         | STH                 | negative net assets (fund balance)        |
| 100049 | HCA FLORIDA HIGHLANDS HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 132001 | NORTHERN IDAHO ADVANCED CARE HOSPITA | LTCH                | negative net assets (fund balance)        |
| 432003 | REHAB & CRITICAL CARE HOSPITAL OF BL | LTCH                | negative net assets (fund balance)        |
| 010021 | DALE MEDICAL CENTER                  | STH                 | negative net assets (fund balance)        |
| 040118 | NEA BAPTIST MEMORIAL HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 252013 | ALLEGIANCE SPECIALTY HOSPITAL OF GRE | LTCH                | negative net assets (fund balance)        |
| 110253 | SOUTH GEORGIA SPECIALTY HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 194113 | LAKE PINES HOSPITAL  LLC             | PH                  | negative net assets (fund balance)        |
| 450035 | ST JOSEPH MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 670335 | UT HEALTH SAN ANTONIO MULTISPECIALTY | STH                 | negative net assets (fund balance)        |
| 341316 | HIGHLANDS CASHIERS HOSPITAL          | CAH                 | negative net assets (fund balance)        |
| 220020 | LIFESPAN OF MASSACHUSETTS FALL RIVER | STH                 | negative net assets (fund balance)        |
| 452097 | VIBRA SPECIALTY HOSP DALLAS          | LTCH                | negative net assets (fund balance)        |
| 454148 | PERIMETER HOSPITAL OF ARLINGTON      | PH                  | negative net assets (fund balance)        |
| 220073 | LIFESPAN OF MASSACHUSETTS TAUNTON    | STH                 | negative net assets (fund balance)        |
| 501338 | SNOQUALMIE VALLEY HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 501308 | COULEE MEDICAL CENTER                | CAH                 | negative net assets (fund balance)        |
| 053041 | REHABILITATION HOSPITAL OF SOUTHERN  | RH                  | negative net assets (fund balance)        |
| 102023 | SSH - PALM BEACH  LLC                | LTCH                | negative net assets (fund balance)        |
| 190053 | OCHSNER AMERICAN LEGION HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 224013 | THE ARBOUR HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 370099 | HILLCREST HOSPITAL CUSHING           | STH                 | negative net assets (fund balance)        |
| 370183 | HILLCREST HOSPITAL HENRYETTA         | STH                 | negative net assets (fund balance)        |
| 370097 | SOUTHWESTERN MEDICAL CENTER          | STH                 | negative net assets (fund balance)        |
| 084005 | SUN BEHAVIORAL DELAWARE  LLC         | PH                  | negative net assets (fund balance)        |
| 454139 | SUN BEHAVIORAL HOUSTON               | PH                  | negative net assets (fund balance)        |
| 050122 | DAMERON HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 442010 | BAPTIST MEM RESTORATIVE CARE HOSP.   | LTCH                | negative net assets (fund balance)        |
| 190256 | DOCTORS HOSPITAL OF SLIDELL LLC      | STH                 | negative net assets (fund balance)        |
| 040164 | UNITY HEALTH - JACKSONVILLE          | STH                 | negative net assets (fund balance)        |
| 371300 | ATOKA COUNTY MEDICAL CENTER          | CAH                 | negative net assets (fund balance)        |
| 452091 | TYLER CONTINUECARE HOSPITAL          | LTCH                | negative net assets (fund balance)        |
| 400006 | DOCTORS CENTER HOSPITAL SAN JUAN I   | STH                 | negative net assets (fund balance)        |
| 423034 | MIDLANDS REGIONAL REHABILITATION HOS | RH                  | negative net assets (fund balance)        |
| 423036 | LEXINGTON REGIONAL REHABILITATION HO | RH                  | negative net assets (fund balance)        |
| 463027 | NORTHERN UTAH REHABILITATION HOSPITA | RH                  | negative net assets (fund balance)        |
| 144043 | MONTROSE BEHAVIORAL HEALTH           | PH                  | negative net assets (fund balance)        |
| 060126 | BANNER FORT COLLINS MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 154066 | BRIGHTWELL BEHAVIORAL HEALTH         | PH                  | negative net assets (fund balance)        |
| 424014 | REBOUND BEHAVIORAL HEALTH            | PH                  | negative net assets (fund balance)        |
| 102020 | SSH -TALLAHASSEE  INC.               | LTCH                | negative net assets (fund balance)        |
| 130066 | NORTHWEST SPECIALTY HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 261314 | HERMANN AREA DISTRICT HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 452041 | CARRUS SPECIALTY HOSPITAL            | LTCH                | negative net assets (fund balance)        |
| 041331 | OZARKS COMMUNITY HOSPITAL OF GRAVETT | CAH                 | negative net assets (fund balance)        |
| 103070 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | negative net assets (fund balance)        |
| 452105 | BAYLOR SCOTT & WHITE CONTINUING CARE | LTCH                | negative net assets (fund balance)        |
| 030089 | BANNER THUNDERBIRD MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 030115 | BANNER ESTRELLA MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 060001 | BANNER NORTH COLORADO MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 190270 | SOUTHERN SURGICAL HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 194007 | NORTHLAKE BEHAVIORAL HEALTH SYSTEM   | PH                  | negative net assets (fund balance)        |
| 264012 | CENTERPOINTE HOSPITAL                | PH                  | negative net assets (fund balance)        |
| 050194 | WATSONVILLE COMMUNITY HOSPTIAL       | STH                 | negative net assets (fund balance)        |
| 190303 | HAMMOND SURGICAL  LLC                | STH                 | negative net assets (fund balance)        |
| 451369 | GOLDEN PLAINS COMMUNITY HOSPITAL     | CAH                 | negative net assets (fund balance)        |
| 452022 | SSH - DALLAS  INC.                   | LTCH                | negative net assets (fund balance)        |
| 454133 | CROSS CREEK HOSPITAL                 | PH                  | negative net assets (fund balance)        |
| 454151 | MEDICAL BEHAVIORAL HOSPITAL OF CLEAR | PH                  | negative net assets (fund balance)        |
| 011304 | OCHSNER CHOCTAW GENERAL              | CAH                 | negative net assets (fund balance)        |
| 011307 | MEDICAL CENTER BARBOUR               | CAH                 | negative net assets (fund balance)        |
| 111314 | LIFEBRITE COMMUNITY HOSPITAL OF EARL | CAH                 | negative net assets (fund balance)        |
| 111336 | MOUNTAIN LAKES MEDICAL CENTER        | CAH                 | negative net assets (fund balance)        |
| 174025 | ANEW HEALTH                          | PH                  | negative net assets (fund balance)        |
| 040154 | BHMC-CONWAY                          | STH                 | negative net assets (fund balance)        |
| 040782 | SMC MEDICAL CENTER                   | STH                 | negative net assets (fund balance)        |
| 041302 | DARDANELLE HOSPITAL                  | CAH                 | negative net assets (fund balance)        |
| 041306 | IZARD REGIONAL HOSPITAL              | CAH                 | negative net assets (fund balance)        |
| 090012 | CEDAR HILL REGIONAL MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 151316 | IU HEALTH FRANKFORT HOSPITAL         | CAH                 | negative net assets (fund balance)        |
| 171344 | WILSON MEDICAL CENTER                | CAH                 | negative net assets (fund balance)        |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 252005 | SSH - GULF COAST                     | LTCH                | negative net assets (fund balance)        |
| 390041 | UNIONTOWN HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 400130 | HOSPITAL METROPOLITANO DE LA MONTANA | STH                 | negative net assets (fund balance)        |
| 452118 | HOUSTON METHODIST ST. CATHERINE LTAC | LTCH                | negative net assets (fund balance)        |
| 521342 | INDIANHEAD MEDICAL CENTER            | CAH                 | negative net assets (fund balance)        |
| 743027 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | negative net assets (fund balance)        |
| 053046 | SACRAMENTO SIERRA REHAB HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 063303 | CHCO - COLORADO SPRINGS              | CH                  | negative net assets (fund balance)        |
| 163026 | EASTERN IOWA REHABILITATION HOSPITAL | RH                  | negative net assets (fund balance)        |
| 171312 | COMANCHE COUNTY HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 210016 | AHC WHITE OAK MEDICAL CENTER         | STH                 | negative net assets (fund balance)        |
| 260105 | SSM SAINT LOUIS UNIVERSITY HOSPITAL  | STH                 | negative net assets (fund balance)        |
| 103066 | NORTH FLORIDA REHABILITATION HOSPITA | RH                  | negative net assets (fund balance)        |
| 222043 | VIBRA HOSP OF SOUTHEASTERN MASS      | LTCH                | negative net assets (fund balance)        |
| 320090 | SANTA FE MEDICAL CENTER              | STH                 | negative net assets (fund balance)        |
| 360010 | UNION HOSPITAL ASSOCIATION           | STH                 | negative net assets (fund balance)        |
| 370094 | SSM HEALTH ST ANTHONY HOSPITAL - MID | STH                 | negative net assets (fund balance)        |
| 454129 | GEORGETOWN BEHAVIORAL HEALTH         | PH                  | negative net assets (fund balance)        |
| 500037 | TOPPENISH COMMUNITY HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 050204 | PALMDALE REGIONAL MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 110129 | ST. FRANCIS HOSPITAL  INC.           | STH                 | negative net assets (fund balance)        |
| 113039 | NORTHEAST GEORGIA REHABILITATION     | RH                  | negative net assets (fund balance)        |
| 150024 | ESKENAZI HEALTH                      | STH                 | negative net assets (fund balance)        |
| 151334 | SCOTT MEMORIAL HOSPITAL              | CAH                 | negative net assets (fund balance)        |
| 171373 | ALLEN COUNTY REGIONAL HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 250096 | CROSSGATES RIVER OAKS HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 260005 | SSM HEALTH ST. JOSEPH HOSPITAL - SC  | STH                 | negative net assets (fund balance)        |
| 500044 | DEACONESS MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 500139 | CAPITAL MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 670342 | METHODIST CYPRESS HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 021307 | CORDOVA COMMUNITY MEDICAL CENTER     | CAH                 | negative net assets (fund balance)        |
| 150086 | ST ELIZABETH DEARBORN                | STH                 | negative net assets (fund balance)        |
| 193099 | OCHSNER REHABILITATION HOSPITAL      | RH                  | negative net assets (fund balance)        |
| 363049 | MERCY HEALTH REHABILITATION          | RH                  | negative net assets (fund balance)        |
| 400132 | DOCTORS CENTER HOSPITAL CAROLINA     | STH                 | negative net assets (fund balance)        |
| 450469 | WILSON N JONES REGIONAL MEDICAL CTR  | STH                 | negative net assets (fund balance)        |
| 500015 | MULTICARE AUBURN MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 034038 | PHOENIX MEDICAL PSYCHIATRIC HOSPITAL | PH                  | negative net assets (fund balance)        |
| 152014 | SSH - EVANSVILLE  LLC.               | LTCH                | negative net assets (fund balance)        |
| 330279 | MERCY HOSPITAL OF BUFFALO            | STH                 | negative net assets (fund balance)        |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 743025 | EVEREST REHABILITATION HOSPITAL SAN  | RH                  | negative net assets (fund balance)        |
| 151324 | FRANCISCAN HEALTH RENSSELAER         | CAH                 | negative net assets (fund balance)        |
| 153042 | LAFAYETTE REGIONAL REHABILITATION HO | RH                  | negative net assets (fund balance)        |
| 162003 | SSH - DES MOINES                     | LTCH                | negative net assets (fund balance)        |
| 171323 | STAFFORD COUNTY HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 252004 | OCHSNER SPECIALTY HOSPITAL           | LTCH                | negative net assets (fund balance)        |
| 330259 | MERCY MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 441322 | HOUSTON COUNTY COMMUNITY HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 673073 | LONGVIEW REHABILITATION HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 010158 | RUSSELLVILLE HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 050257 | GOOD SAMARITAN HOSPITAL-BAKERSFIELD  | STH                 | negative net assets (fund balance)        |
| 111338 | BLUE RIDGE MEDICAL CENTER            | CAH                 | negative net assets (fund balance)        |
| 140034 | SSM HEALTH ST. MARYS HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 150177 | UNITY PHYSICIANS HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 150183 | MONROE HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 330332 | ST. JOSEPH HOSPITAL                  | STH                 | negative net assets (fund balance)        |
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                | negative net assets (fund balance)        |
| 343028 | PEAK REHABILITATION HOSPITAL         | RH                  | negative net assets (fund balance)        |
| 360068 | THE TOLEDO HOSPITAL                  | STH                 | negative net assets (fund balance)        |
| 360144 | SOUTH POINTE HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 361327 | CHWC-MONTPELIER                      | CAH                 | negative net assets (fund balance)        |
| 364056 | ASSURANCE HEALTH CINCINNATI          | PH                  | negative net assets (fund balance)        |
| 490140 | STAFFORD HOSPITAL                    | STH                 | negative net assets (fund balance)        |
| 510030 | DAVIS MEMORIAL HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 510093 | MON HEALTH MARION NEIGHBORHOOD HOSPI | STH                 | negative net assets (fund balance)        |
| 040055 | BAPTIST HEALTH MEDICAL CENTER - FS   | STH                 | negative net assets (fund balance)        |
| 150069 | KINGS DAUGHTERS HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 170009 | SAINT JOHN HOSPITAL                  | STH                 | negative net assets (fund balance)        |
| 170197 | KANSAS MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 171322 | HAMILTON COUNTY HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 173032 | REHABILITATION HOSP OF OVERLAND PARK | RH                  | negative net assets (fund balance)        |
| 173035 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  | negative net assets (fund balance)        |
| 230031 | LAKE HURON MEDICAL CENTER            | STH                 | negative net assets (fund balance)        |
| 234042 | BEHAVIORAL CENTER OF MICHIGAN        | PH                  | negative net assets (fund balance)        |
| 250027 | WINSTON MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 260085 | ST JOSEPH MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 280139 | GRAND ISLAND REGIONAL MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 330135 | BON SECOURS COMMUNITY HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 330158 | GOOD SAMARITAN HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 330205 | ST ANTHONYS COMMUNITY HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 330401 | ST. CATHERINE OF SIENA MEDICAL CENTE | STH                 | negative net assets (fund balance)        |
| 673035 | BIR AT FORT WORTH                    | RH                  | negative net assets (fund balance)        |
| 010779 | BULLOCK COUNTY HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 150166 | PINNACLE HOSPITAL                    | STH                 | negative net assets (fund balance)        |
| 310096 | ST. MICHAELS MEDICAL CENTER          | STH                 | negative net assets (fund balance)        |
| 330169 | MOUNT SINAI HEALTH SYSTEM-BETH ISRAE | STH                 | negative net assets (fund balance)        |
| 330219 | ERIE COUNTY MEDICAL CENTER           | STH                 | negative net assets (fund balance)        |
| 380020 | MCKENZIE-WILLAMETTE HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 390304 | ROXBOROUGH MEMORIAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 452060 | TEXAS SPECIALTY HOSPITAL             | LTCH                | negative net assets (fund balance)        |
| 044019 | SPRINGWOODS BEHAVIORAL               | PH                  | negative net assets (fund balance)        |
| 290062 | WEST HENDERSON HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 380014 | GOOD SAMARITAN HOSPITAL CORVALLIS    | STH                 | negative net assets (fund balance)        |
| 450644 | HCA HOUSTON HEALTHCARE WEST          | STH                 | negative net assets (fund balance)        |
| 453318 | NEXUS CHILDRENS HOSPITAL DALLAS      | CH                  | negative net assets (fund balance)        |
| 490067 | BON SECOURS MERCY HEALTH PETERSBURG  | STH                 | negative net assets (fund balance)        |
| 490097 | BON SECOURS MERCY HEALTH EMPORIA LLC | STH                 | negative net assets (fund balance)        |
| 510002 | GREENBRIER VALLEY MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 513025 | SENECA REHABILITATION HOSPITAL       | RH                  | negative net assets (fund balance)        |
| 010024 | JACKSON HOSPITAL AND CLINIC  INC     | STH                 | negative net assets (fund balance)        |
| 022001 | ALASKA SPECIALTY HOSPITAL  LLC       | LTCH                | negative net assets (fund balance)        |
| 070027 | MANCHESTER MEMORIAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 100029 | NORTH SHORE MEDICAL CENTER AND FMC   | STH                 | negative net assets (fund balance)        |
| 100183 | CORAL GABLES HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 200034 | ST. MARYS REGIONAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 224022 | BOURNEWOOD HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 224044 | AURORA WESTBOROUGH BHS               | PH                  | negative net assets (fund balance)        |
| 224045 | HOSPITAL FOR BEHAVIORAL MEDICINE     | PH                  | negative net assets (fund balance)        |
| 271307 | BENEFIS TETON MEDICAL CENTER         | CAH                 | negative net assets (fund balance)        |
| 330246 | ST CHARLES HOSPITAL                  | STH                 | negative net assets (fund balance)        |
| 331317 | LEWIS COUNTY GENERAL HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 454079 | MEDICAL CITY MENTAL HEALTH AND WELLN | PH                  | negative net assets (fund balance)        |
| 454132 | SAN ANTONIO BEHAVIORAL HEALTHCARE    | PH                  | negative net assets (fund balance)        |
| 670069 | METHODIST MCKINNEY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 673027 | CENTRAL TEXAS REHABILITATION HOSPITA | RH                  | negative net assets (fund balance)        |
| 673083 | EVEREST REHAB HOSPITAL EL PASO       | RH                  | negative net assets (fund balance)        |
| 140125 | GATEWAY REGIONAL                     | STH                 | negative net assets (fund balance)        |
| 140209 | METHODIST MEDICAL CTR OF ILLINOIS    | STH                 | negative net assets (fund balance)        |
| 360026 | GREENE MEMORIAL HOSPITAL  INC.       | STH                 | negative net assets (fund balance)        |
| 360360 | SOIN MEDICAL CENTER                  | STH                 | negative net assets (fund balance)        |
| 361311 | HARRISON COMMUNITY HOSPITAL          | CAH                 | negative net assets (fund balance)        |
| 371335 | HASKELL REGIONAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 500053 | TRIOS HEALTH                         | STH                 | negative net assets (fund balance)        |
| 030136 | ARIZONA GENERAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 050784 | ADVENTIST HEALTH TULARE              | STH                 | negative net assets (fund balance)        |
| 054151 | AURORA SANTA ROSA BEHAVIORAL HEALTH  | PH                  | negative net assets (fund balance)        |
| 190308 | ST. BERNARD PARISH HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 330046 | MOUNT SINAI ST. LUKES ROOSEVELT HOSP | STH                 | negative net assets (fund balance)        |
| 330059 | MONTEFIORE MEDICAL CENTER            | STH                 | negative net assets (fund balance)        |
| 052043 | KENTFIELD & SAN FRANCISCO SPECIALTY  | LTCH                | negative net assets (fund balance)        |
| 063036 | DENVER REHABILITATION HOSPITAL  LLC  | RH                  | negative net assets (fund balance)        |
| 100362 | BAYCARE HOSPITAL WESLEY CHAPEL       | STH                 | negative net assets (fund balance)        |
| 103063 | REUNION REHABILITATION HOSPITAL JACK | RH                  | negative net assets (fund balance)        |
| 251302 | MONROE REGIONAL HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 260027 | RESEARCH MED CTR                     | STH                 | negative net assets (fund balance)        |
| 271389 | BIG SKY MEDICAL CENTER               | CAH                 | negative net assets (fund balance)        |
| 310044 | CAPITAL HEALTH MED CENTER- HOPEWELL  | STH                 | negative net assets (fund balance)        |
| 330014 | JAMAICA HOSPITAL MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 330027 | NASSAU UNIVERSITY MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 330086 | THE MOUNT VERNON HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 330208 | ST. JOHNS RIVERSIDE HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 330800 | IRA DAVENPORT MEMORIAL HOSPITAL  INC | STH                 | negative net assets (fund balance)        |
| 360076 | ATRIUM MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 360132 | KETTERING HEALTH HAMILTON            | STH                 | negative net assets (fund balance)        |
| 363045 | LIBERTY REHABILITATION HOSPITAL      | RH                  | negative net assets (fund balance)        |
| 454118 | LONESTAR BEHAVIORAL HEALTH           | PH                  | negative net assets (fund balance)        |
| 454157 | OCEANS BEHAVIORAL HOSPITAL LUBBOCK   | PH                  | negative net assets (fund balance)        |
| 010012 | DEKALB REGIONAL MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 043038 | JEFFERSON REGIONAL REHABILITATION AN | RH                  | negative net assets (fund balance)        |
| 100063 | MORTON PLANT NORTH BAY HOSPITAL      | STH                 | negative net assets (fund balance)        |
| 130074 | IDAHO FALLS COMMUNITY HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 140172 | FRANCISCAN ST. JAMES HEALTH          | STH                 | negative net assets (fund balance)        |
| 190005 | UNIVERSITY MEDICAL CTR. AT NEW ORLEA | STH                 | negative net assets (fund balance)        |
| 190176 | EAST JEFFERSON GENERAL HOSPIAL       | STH                 | negative net assets (fund balance)        |
| 191307 | DEQUINCY MEMORIAL HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 193078 | SAGE REHAB HOSPITAL                  | RH                  | negative net assets (fund balance)        |
| 294015 | RENO BEHAVIORAL HEALTHCARE HOSPITAL  | PH                  | negative net assets (fund balance)        |
| 330184 | MONTEFIORE NEW ROCHELLE HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 330221 | WYCKOFF HEIGHTS MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 370212 | OK CENTER FOR ORTHOPEDIC & MULTI     | STH                 | negative net assets (fund balance)        |
| 444031 | KNOXVILLE CENTER FOR BEHAVIORAL MEDI | PH                  | negative net assets (fund balance)        |
| 454161 | MC MENTAL HEALTH WELLNESS FRISCO     | PH                  | negative net assets (fund balance)        |
| 501311 | EAST ADAMS RURAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 050127 | WOODLAND HEALTHCARE                  | STH                 | negative net assets (fund balance)        |
| 050378 | PACIFICA HOSPITAL OF THE VALLEY      | STH                 | negative net assets (fund balance)        |
| 190313 | NEW ORLEANS EAST HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 194088 | ST. JAMES BEHAVIORAL HEALTH HOSP     | PH                  | negative net assets (fund balance)        |
| 194121 | FREEDOM BEHAVIORAL HOSPITAL OF LEESV | PH                  | negative net assets (fund balance)        |
| 310083 | EAST ORANGE GENERAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 320091 | THREE CROSSES REGIONAL HOSPITAL      | STH                 | negative net assets (fund balance)        |
| 400079 | HOSPITAL BUEN SAMARITANO             | STH                 | negative net assets (fund balance)        |
| 413025 | REHABILITATION HOSPITAL OF RHODE ISL | RH                  | negative net assets (fund balance)        |
| 454154 | OCEANS BEHAVIORAL HOSPITAL AMARILLO  | PH                  | negative net assets (fund balance)        |
| 503027 | NORTHWEST WASHINGTON REHABILITATION  | RH                  | negative net assets (fund balance)        |
| 522005 | LAKEVIEW SPECIALTY HOSPT & REHAB     | LTCH                | negative net assets (fund balance)        |
| 713026 | BOGALUSA REHABILITATION HOSPITAL     | RH                  | negative net assets (fund balance)        |
| 030108 | THE CORE INSTITUTE SPECIALTY HOSPITA | STH                 | negative net assets (fund balance)        |
| 050013 | ADVENTIST HEALTH ST. HELENA          | STH                 | negative net assets (fund balance)        |
| 050133 | ADVENTIST HEALTH AND RIDEOUT         | STH                 | negative net assets (fund balance)        |
| 050236 | ADVENTIST HEALTH SIMI VALLEY         | STH                 | negative net assets (fund balance)        |
| 050590 | METHODIST HOSPITAL OF SACRAMENTO     | STH                 | negative net assets (fund balance)        |
| 051334 | OJAI VALLEY COMMUNITY HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 054074 | ADVENTIST HEALTH VALLEJO             | PH                  | negative net assets (fund balance)        |
| 054077 | AURORA VISTA DEL MAR BHS             | PH                  | negative net assets (fund balance)        |
| 060009 | IH LUTHERAN HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 070005 | WATERBURY HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 140158 | INSIGHTS HOSPITAL AND MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 191320 | BIENVILLE MEDICAL CENTER             | CAH                 | negative net assets (fund balance)        |
| 330350 | UNIVERSITY HOSPITAL AT DOWNSTATE     | STH                 | negative net assets (fund balance)        |
| 360086 | COMMUNITY MERCY HEALTH PARTNERS      | STH                 | negative net assets (fund balance)        |
| 360172 | MERCY HEALTH-REGIONAL MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 360234 | MERCY HEALTH-WEST HOSPITAL  LLC DBA  | STH                 | negative net assets (fund balance)        |
| 361310 | MERCY HEALTH-WILLARD HOSPITAL  LLC   | CAH                 | negative net assets (fund balance)        |
| 410005 | OUR LADY OF FATIMA HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 450379 | DALLAS MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 452121 | CONTINUECARE HOSPITAL AT MEDICAL CEN | LTCH                | negative net assets (fund balance)        |
| 454135 | HOUSTON BEHAVIORAL HEALTHCARE        | PH                  | negative net assets (fund balance)        |
| 050506 | ADVENTIST HEALTH SIERRA VISTA        | STH                 | negative net assets (fund balance)        |
| 050697 | PATIENTS HOSPITAL OF REDDING         | STH                 | negative net assets (fund balance)        |
| 050771 | COAST PLAZA HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 050854 | ANAHEIM COMMUNITY HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 051325 | ADVENTIST HEALTH MENDOCINO COAST     | CAH                 | negative net assets (fund balance)        |
| 054153 | OCEAN VIEW PSYCHIATRIC FACILITY      | PH                  | negative net assets (fund balance)        |
| 054155 | BAKERSFIELD BEHAVIORAL HEALTHCARE HO | PH                  | negative net assets (fund balance)        |
| 054158 | ALISO RIDGE BEHAVIORAL HEALTH        | PH                  | negative net assets (fund balance)        |
| 054159 | SACRAMENTO BEHAVIORAL HEALTHCARE     | PH                  | negative net assets (fund balance)        |
| 251322 | OCHSNER LAIRD HOSPITAL               | CAH                 | negative net assets (fund balance)        |
| 294013 | DESERT PARKWAY BEHAVIORAL HEALTHCARE | PH                  | negative net assets (fund balance)        |
| 310040 | HOBOKEN UNIVERSITY MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 330233 | BROOKDALE HOSPITAL MEDICAL CENTER    | STH                 | negative net assets (fund balance)        |
| 410004 | ROGER WILLIAMS MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 050704 | MISSION COMMUNITY HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 230022 | INSIGHT HOSPITAL AND MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 370201 | SURGICAL HOSPITAL OF OKLAHOMA        | STH                 | negative net assets (fund balance)        |
| 370240 | INTEGRIS COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 100053 | HIALEAH HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 131317 | BENEWAH COMMUNITY HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 140082 | LOUIS A. WEISS MEMORIAL HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 170781 | RUSH COUNTY MEMORIAL HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 171329 | CALDWELL REGIONAL MEDICAL CENTER     | CAH                 | negative net assets (fund balance)        |
| 251339 | QUITMAN COMMUNITY HOSPITAL           | CAH                 | negative net assets (fund balance)        |
| 380001 | MID-COLUMBIA MEDICAL CENTER          | STH                 | negative net assets (fund balance)        |
| 450730 | CARROLLTON REGIONAL MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 030139 | ARIZONA GENERAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 050058 | GLENDALE MEMORIAL HOSPITAL & HLTH CT | STH                 | negative net assets (fund balance)        |
| 050089 | COMMUNITY HOSPITAL OF SAN BERNARDINO | STH                 | negative net assets (fund balance)        |
| 051338 | COALINGA REGIONAL MEDICAL CENTER     | CAH                 | negative net assets (fund balance)        |
| 152028 | NW INDIANA-AMG SPECIALTY HOSPITAL    | LTCH                | negative net assets (fund balance)        |
| 162001 | SSH - QUAD CITIES  INC.              | LTCH                | negative net assets (fund balance)        |
| 190039 | WEST JEFFERSON MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 252007 | SSH - JACKSON INC                    | LTCH                | negative net assets (fund balance)        |
| 262016 | LANDMARK HOSPITAL OF JOPLIN  LLC     | LTCH                | negative net assets (fund balance)        |
| 262020 | LANDMARK HOSPITAL OF COLUMBIA  LLC   | LTCH                | negative net assets (fund balance)        |
| 310025 | BAYONNE MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 341314 | CAH #1 - WASHINGTON                  | CAH                 | negative net assets (fund balance)        |
| 342018 | SSH - DURHAM                         | LTCH                | negative net assets (fund balance)        |
| 344035 | RALEIGH OAKS BEHAVIORAL HEALTH       | PH                  | negative net assets (fund balance)        |
| 360082 | EUCLID HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 363047 | CINCINNATI REHABILITATION            | RH                  | negative net assets (fund balance)        |
| 422005 | CHARLESTON-AMG SPECIALTY HOSPITAL IN | LTCH                | negative net assets (fund balance)        |
| 424015 | MIDLANDS BEHAVIORAL HEALTH HOSPITAL  | PH                  | negative net assets (fund balance)        |
| 650003 | GUAM REGIONAL MEDICAL CITY           | STH                 | negative net assets (fund balance)        |
| 670073 | METHODIST HOSPITAL FOR SURGERY       | STH                 | negative net assets (fund balance)        |
| 670340 | METHODIST CELINA MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 030037 | HONORHEALTH TEMPE MEDICAL CENTER     | STH                 | negative net assets (fund balance)        |
| 030121 | HONORHEALTH FOUR PEAKS MED CTR       | STH                 | negative net assets (fund balance)        |
| 050543 | COLLEGE HOSPITAL COSTA MESA          | STH                 | negative net assets (fund balance)        |
| 051306 | GLENN MEDICAL CENTER                 | CAH                 | negative net assets (fund balance)        |
| 452046 | HOUSTON HEALTHCARE SPECIALTY HOSP.   | LTCH                | negative net assets (fund balance)        |
| 050684 | MENIFEE VALLEY MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 100126 | HCA FLORIDA PASADENA HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 291309 | BOULDER CITY HOSPITAL                | CAH                 | negative net assets (fund balance)        |
| 300034 | CATHOLIC MEDICAL CENTER              | STH                 | negative net assets (fund balance)        |
| 670106 | HCA HOUSTON HEALTHCARE PEARLAND      | STH                 | negative net assets (fund balance)        |
| 251335 | OCHSNER STENNIS HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 344030 | STRATEGIC BEHAVIORAL CENTER LELAND   | PH                  | negative net assets (fund balance)        |
| 230144 | FOREST HEALTH MEDICAL CENTER  LLC    | STH                 | negative net assets (fund balance)        |
| 382004 | VIBRA SPECIALTY HOSP PORTLAND        | LTCH                | negative net assets (fund balance)        |
| 030153 | EAST VALLEY ER AND HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 164006 | EAGLE VIEW BEHAVIORAL HEALTH         | PH                  | negative net assets (fund balance)        |
| 100107 | HCA FL LEHIGH HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 154060 | PARK CENTER  INC.                    | PH                  | negative net assets (fund balance)        |
| 154072 | MISSION BEHAVIORAL HEALTH HOSPITAL   | PH                  | negative net assets (fund balance)        |
| 190014 | OCHSNER ST. MARY                     | STH                 | negative net assets (fund balance)        |
| 262017 | SSH - SPRINGFIELD INC.               | LTCH                | negative net assets (fund balance)        |
| 044021 | WOODRIDGE OF WEST MEMPHIS LLC        | PH                  | negative net assets (fund balance)        |
| 150193 | FRANCISCAN HEALTH ORTHOPEDIC CARMEL  | STH                 | negative net assets (fund balance)        |
| 192004 | BATON ROUGE SPECIALTY HOSPITAL       | LTCH                | negative net assets (fund balance)        |
| 281310 | GARDEN COUNTY HEALTH SERVICES        | CAH                 | negative net assets (fund balance)        |
| 453319 | TEXAS CHILDRENS HOSPITAL N AUSTIN    | CH                  | negative net assets (fund balance)        |
| 100284 | WESTCHESTER GENERAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 390430 | LEHIGH VALLEY HOSPITAL MACUNGIE      | STH                 | negative net assets (fund balance)        |
| 154055 | BRENTWOOD SPRINGS                    | PH                  | negative net assets (fund balance)        |
| 234047 | KALAMAZOO BEHAVORIAL HEALTH HOSPITAL | PH                  | negative net assets (fund balance)        |
| 264035 | MARYLAND HEIGHTS CENTER FOR BH       | PH                  | negative net assets (fund balance)        |
| 364066 | ASSURANCE HEALTH TOLEDO              | PH                  | negative net assets (fund balance)        |
| 370246 | CARRUS LAKESIDE HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 451354 | OLNEY HAMILTON HOSPITAL DISTRICT     | CAH                 | negative net assets (fund balance)        |
| 034035 | AVENIR BEHAVIORAL HEALTH CENTER      | PH                  | negative net assets (fund balance)        |
| 032006 | PHOENIX SPECIALTY HOSPITAL           | LTCH                | negative net assets (fund balance)        |
| 230779 | STURGIS HOSPITAL  INC.               | STH                 | negative net assets (fund balance)        |
| 440238 | HAYWOOD COUNTY COMMUNITY HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 250174 | PROGRESSIVE HEALTH OF HOLLY SPRINGS  | STH                 | negative net assets (fund balance)        |
| 034041 | AGAVE RIDGE BEHAVIORAL HOSPITAL      | PH                  | negative net assets (fund balance)        |
| 164007 | CLIVE BEHAVORIAL HEALTH LLC          | PH                  | negative net assets (fund balance)        |
| 320009 | LOVELACE MEDICAL CENTER- DOWNTOWN    | STH                 | negative net assets (fund balance)        |
| 452032 | VIBRA HOSPITAL OF CLEAR LAKE         | LTCH                | negative net assets (fund balance)        |
| 454126 | DALLAS BEHAVIORAL HEALTHCARE         | PH                  | negative net assets (fund balance)        |
| 070012 | ROCKVILLE GENERAL HOSPITAL  INC.     | STH                 | negative net assets (fund balance)        |
| 300014 | FRISBIE MEMORIAL HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 334002 | FOUR WINDS  INC.                     | PH                  | negative net assets (fund balance)        |
| 462004 | SALT LAKE SPECIALTY HOSPITAL         | LTCH                | negative net assets (fund balance)        |
| 194031 | RIVER OAKS HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 524041 | WILLOW CREEK BEHAVIORAL HEALTH       | PH                  | negative net assets (fund balance)        |
| 524042 | MIRAMOUNT BEHAVIORAL HEALTH          | PH                  | negative net assets (fund balance)        |
| 294016 | THRIVE BEHAVIORAL HEALTH             | PH                  | negative net assets (fund balance)        |
| 670054 | FOUNDATION SURGICAL OF SAN ANTONIO   | STH                 | negative net assets (fund balance)        |
| 670327 | EXCEPTIONAL COMM. HOSPITAL LUBBOCK   | STH                 | negative net assets (fund balance)        |
| 260011 | SSM HEALTH-ST. MARYS-JEFFERSON CITY  | STH                 | negative net assets (fund balance)        |
| 044020 | VISTA HEALTH TEXARKANA               | PH                  | negative net assets (fund balance)        |
| 254013 | OCEANS BEHAVIORAL HOSPITAL TUPELO    | PH                  | negative net assets (fund balance)        |
| 310016 | CHRIST HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 380007 | LEGACY EMANUEL HOSPITAL & HEALTH CTR | STH                 | negative net assets (fund balance)        |
| 670326 | BRUSHY CREEK FAMILY HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 010085 | DECATUR MORGAN - DECATUR CAMPUS      | STH                 | negative net assets (fund balance)        |
| 052044 | SELECT SPECIALTY HOSPITAL - SAN DIEG | LTCH                | negative net assets (fund balance)        |
| 182005 | COMMONWEALTH REGIONAL SPECIALTY HOSP | LTCH                | negative net assets (fund balance)        |
| 380029 | SILVERTON HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 460054 | CACHE VALLEY HOSPITAL                | STH                 | negative net assets (fund balance)        |
| 492012 | INOVA SPECIALTY HOSPITAL             | LTCH                | negative net assets (fund balance)        |
| 010157 | SHOALS HOSPITAL                      | STH                 | negative net assets (fund balance)        |
| 100365 | NORTH WALTON DOCTORS HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 103061 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | negative net assets (fund balance)        |
| 314027 | MOUNTAINVIEW BEHAVIORAL HOSPITAL     | PH                  | negative net assets (fund balance)        |
| 364052 | CLEARVISTA HEALTH & WELNESS          | PH                  | negative net assets (fund balance)        |
| 520214 | ASCENSION WISCONSIN EMERUS MENOMONEE | STH                 | negative net assets (fund balance)        |
| 670346 | BAYLOR SCOTT & WHITE MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 524043 | GRANITE HILLS HOSPITAL               | PH                  | negative net assets (fund balance)        |
| 454152 | CANYON CREEK HOSPITAL                | PH                  | negative net assets (fund balance)        |
| 050782 | CASA COLINA HOSPITAL AND CENTERS FOR | STH                 | negative net assets (fund balance)        |
| 063038 | REUNION REHABILITATION HOSPITAL INVE | RH                  | negative net assets (fund balance)        |
| 180066 | THE MEDICAL CENTER AT RUSSELLVILLE   | STH                 | negative net assets (fund balance)        |
| 033043 | REUNION REHABILITATION HOSPITAL PHOE | RH                  | negative net assets (fund balance)        |
| 033046 | CLEARSKY REHABILIATION HOSPITAL OF A | RH                  | negative net assets (fund balance)        |
| 053044 | BAKERSFIELD REHABILITATION HOSPITAL  | RH                  | negative net assets (fund balance)        |
| 053047 | 10220 STOCKTON REGIONAL REHABILITATI | RH                  | negative net assets (fund balance)        |
| 154071 | ETHAN CROSSING OF INDIANAPOLIS       | PH                  | negative net assets (fund balance)        |
| 254014 | OCEANS BEHAVIORAL HOSPITAL JACKSON   | PH                  | negative net assets (fund balance)        |
| 194120 | FREEDOM BEHAVIORAL HOSPITAL OF LAKE  | PH                  | negative net assets (fund balance)        |
| 312024 | SILVER LAKE HOSPITAL LTACH           | LTCH                | negative net assets (fund balance)        |
| 373035 | PAM REHAB HOSPITAL OF TULSA          | RH                  | negative net assets (fund balance)        |
| 673088 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  | negative net assets (fund balance)        |
| 673089 | CLEARSKY REHABILITIATION HOSPITAL OF | RH                  | negative net assets (fund balance)        |
| 050581 | UCI  HEALTH - LAKEWOOD               | STH                 | negative net assets (fund balance)        |
| 052038 | KINDRED HOSPITAL LA MIRADA           | LTCH                | negative net assets (fund balance)        |
| 330405 | HELEN HAYES HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 371330 | MANGUM REGIONAL MEDICAL CENTER       | CAH                 | negative net assets (fund balance)        |
| 444034 | DELTA SPECIALTY HOSPITAL             | PH                  | negative net assets (fund balance)        |
| 363046 | PAM HEALTH REHAB HOSP OF MIAMISBURG  | RH                  | negative net assets (fund balance)        |
| 363048 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | negative net assets (fund balance)        |
| 050239 | ADVENTIST HEALTH GLENDALE            | STH                 | negative net assets (fund balance)        |
| 450808 | NORTHWEST HILLS SURGICAL HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 670321 | ADHC                                 | STH                 | negative net assets (fund balance)        |
| 030155 | EXCEPTIONAL HLTH CARE BULLHEAD CITY  | STH                 | negative net assets (fund balance)        |
| 063039 | PAM HEALTH REHAB HOSPITAL OF GREELEY | RH                  | negative net assets (fund balance)        |
| 454159 | CEDAR HILLS BEHAVIORAL               | PH                  | negative net assets (fund balance)        |
| 190090 | WINN PARISH MEDICAL CENTER           | STH                 | negative net assets (fund balance)        |
| 190106 | OAKDALE COMMUNITY HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 670330 | AMARILLO NORTH TEXAS EMERGENCY CENTE | STH                 | negative net assets (fund balance)        |
| 394061 | WYOMING VALLEY BEHAVIORAL HEALTH     | PH                  | negative net assets (fund balance)        |
| 390116 | SUBURBAN COMMUNITY HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 394058 | BERWICK HOSPITAL CENTER              | PH                  | negative net assets (fund balance)        |
| 670115 | CLEVELAND EMERGENCY HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 490141 | SPOTSYLVANIA REGIONAL MEDICAL CENTER | STH                 | negative net assets (fund balance)        |
| 454134 | HAVEN BEHAVIORAL HOSPITAL OF FRISCO  | PH                  | negative net assets (fund balance)        |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | negative net assets (fund balance)        |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | negative net assets (fund balance)        |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | negative net assets (fund balance)        |
| 464015 | HIGHLAND RIDGE HOSPITAL              | PH                  | negative net assets (fund balance)        |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | negative net assets (fund balance)        |
| 344032 | TRIANGLE SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 454131 | WESTPARK SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | negative net assets (fund balance)        |
| 222027 | NEW ENGLAND SINAI                    | LTCH                | negative net assets (fund balance)        |
| 220017 | STEWARD CARNEY HOSPITAL  INC         | STH                 | negative net assets (fund balance)        |
| 454144 | WOODLAND SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 064028 | DENVER SPRINGS                       | PH                  | negative net assets (fund balance)        |
| 454124 | MESA SPRINGS                         | PH                  | negative net assets (fund balance)        |
| 034032 | COPPER SPRINGS                       | PH                  | negative net assets (fund balance)        |
| 264030 | SIGNATURE PSYCH HOSPITAL             | PH                  | negative net assets (fund balance)        |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 | negative net assets (fund balance)        |
| 153037 | SOUTHERN INDIANA REHAB HOSPITAL      | RH                  | negative net assets (fund balance)        |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | negative net assets (fund balance)        |
| 050785 | DOCS SURGICAL HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 194107 | BATON ROUGE BEHAVIORAL HOSPITAL      | PH                  | negative net assets (fund balance)        |
| 330144 | IRA DAVENPORT MEMORIAL HOSPITAL  INC | STH                 | negative net assets (fund balance)        |
| 390180 | CROZER CHESTER MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 193079 | OASIS POINT REHABILITATION HOSPITAL  | RH                  | negative net assets (fund balance)        |
| 372019 | CORNERSTONE SPECIALTY SHAWNEE        | LTCH                | negative net assets (fund balance)        |
| 452096 | LAREDO SPECIALTY HOSPITAL            | LTCH                | negative net assets (fund balance)        |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | negative net assets (fund balance)        |
| 670267 | THE WOODLANDS SPECIALTY HOSPITAL     | STH                 | negative net assets (fund balance)        |
| 342017 | ASHEVILLE SPECIALTY HOSPITAL  LLC    | LTCH                | negative net assets (fund balance)        |
| 400128 | HOSPITAL METRO HATO REY  INC.        | STH                 | negative net assets (fund balance)        |
| 452122 | EL PASO LTAC HOSPITAL                | LTCH                | negative net assets (fund balance)        |
| 040153 | WADLEY MEDICAL CENTER AT HOPE        | STH                 | negative net assets (fund balance)        |
| 330411 | UNITY SPECIALITY HOSPITAL            | STH                 | negative net assets (fund balance)        |
| 160089 | OTTUMWA REGIONAL HEALTH CENTER       | STH                 | negative net assets (fund balance)        |
| 194056 | COMMUNITY CARE HOSPITAL              | PH                  | negative net assets (fund balance)        |
| 371334 | CARNEGIE TRI-COUNTY MUNICIPAL HOSPIT | CAH                 | negative net assets (fund balance)        |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | negative net assets (fund balance)        |
| 012014 | NORTH ALABAMA SPECIALTY HOSPITAL     | LTCH                | negative net assets (fund balance)        |
| 364068 | HUBER HEIGHTS HOLDINGS LLC           | PH                  | negative net assets (fund balance)        |
| 450833 | ENNIS REGIONAL MEDICAL CENTER        | STH                 | negative net assets (fund balance)        |
| 251330 | FRANKLIN COUNTY HOSPITAL             | CAH                 | negative net assets (fund balance)        |
| 390035 | QUAKERTOWN COMMUNITY HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 190317 | OCHSNER LSU HEALTH - ST MARY MED CTR | STH                 | negative net assets (fund balance)        |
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
| 520107 | HOLY FAMILY MEMORIAL INC             | STH                 | negative net assets (fund balance)        |
| 180004 | MUHLENBERG COMMUNITY HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 052036 | KINDRED HOSPITAL SAN DIEGO           | LTCH                | negative net assets (fund balance)        |
| 052034 | KINDRED HOSPITAL SAN FRANCISCO       | LTCH                | negative net assets (fund balance)        |
| 052035 | KINDRED HOSPITAL WESTMINSTER         | LTCH                | negative net assets (fund balance)        |
| 052037 | KINDRED HOSPITAL ONTARIO             | LTCH                | negative net assets (fund balance)        |
| 102013 | KINDRED HOSPITAL CENTRAL TAMPA       | LTCH                | negative net assets (fund balance)        |
| 152007 | KINDRED HOSPITAL INDIANAPOLIS        | LTCH                | negative net assets (fund balance)        |
| 182001 | KINDRED HOSPITAL LOUISVILLE          | LTCH                | negative net assets (fund balance)        |
| 262018 | KINDRED HOSPITAL NORTHLAND           | LTCH                | negative net assets (fund balance)        |
| 442007 | KINDRED HOSPITAL CHATTANOOGA         | LTCH                | negative net assets (fund balance)        |
| 462005 | UTAH VALLEY SPECIALTY HOSPITAL       | LTCH                | negative net assets (fund balance)        |
| 104080 | CORAL SHORES BEHAVIORAL HEALTH       | PH                  | negative net assets (fund balance)        |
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
| 161321 | AVERA MERRILL PIONEER HOSPITAL       | CAH                 | negative net assets (fund balance)        |
| 320065 | COVENANT HEALTH HOBBS HOSPITAL       | STH                 | negative net assets (fund balance)        |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 390267 | FORBES REGIONAL HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 390334 | AHN WEXFORD HOSPITAL                 | STH                 | negative net assets (fund balance)        |
| 391304 | BUCKTAIL MEDICAL CENTER              | CAH                 | negative net assets (fund balance)        |
| 441310 | RHEA MEDICAL CENTER                  | CAH                 | negative net assets (fund balance)        |
| 452028 | KINDRED HOSPITAL TARRANT COUNTY      | LTCH                | negative net assets (fund balance)        |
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
| 261310 | SCOTLAND COUNTY MEMORIAL HOSPITAL    | CAH                 | negative net assets (fund balance)        |
| 390335 | ST LUKES HOSPITAL-CARBON CAMPUS      | STH                 | negative net assets (fund balance)        |
| 390339 | LANCASTER MEDICAL CENTER             | STH                 | negative net assets (fund balance)        |
| 394023 | BELMONT BEHAVIORAL HEALTHCARE        | PH                  | negative net assets (fund balance)        |
| 420019 | MUSC HEALTH CHESTER MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 670300 | METHODIST MIDLOTHIAN MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 060044 | ST. ELIZABETH HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 064001 | CO MENTAL HEALTH INSTITUTE - PUEBLO  | PH                  | negative net assets (fund balance)        |
| 080003 | ST. FRANCIS HOSPITAL  WILMINGTON     | STH                 | negative net assets (fund balance)        |
| 193074 | UNITED MEDICAL HEALTHWEST -  NEW ORL | RH                  | negative net assets (fund balance)        |
| 250168 | UMMC-GRENADA                         | STH                 | negative net assets (fund balance)        |
| 262019 | HEARTLAND LONG TERM ACUTE CARE HOSPI | LTCH                | negative net assets (fund balance)        |
| 390330 | ST. LUKES HOSPITAL - MONROE CAMPUS   | STH                 | negative net assets (fund balance)        |
| 460003 | HOLY CROSS HOSPITAL - SALT LAKE      | STH                 | negative net assets (fund balance)        |
| 460041 | HOLY CROSS HOSPITAL - DAVIS          | STH                 | negative net assets (fund balance)        |
| 053309 | MEMORIALCARE MCWHLB                  | CH                  | negative net assets (fund balance)        |
| 171388 | BOB WILSON MEMORIAL HOSPITAL         | CAH                 | negative net assets (fund balance)        |
| 230208 | UM HEALTH-SPARROW CARSON             | STH                 | negative net assets (fund balance)        |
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
| 310119 | UH - UNIVERSITY HOSPITAL             | STH                 | negative net assets (fund balance)        |
| 241991 | BEACON HAVEN                         | RNMHC               | negative net assets (fund balance)        |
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
| 514009 | MILDRED MITCHELL-BATEMAN HOSPITAL    | PH                  | negative net assets (fund balance)        |
| 040153 | SW ARKANSAS REGIONAL MEDICAL CENTER  | STH                 | negative net assets (fund balance)        |
| 033045 | REUNION REHABILITATION HOSPITAL PEOR | RH                  | negative net assets (fund balance)        |
| 523031 | GREEN BAY REHABILITATION HOSPITAL    | RH                  | negative net assets (fund balance)        |
| 064028 | DENVER SPRINGS                       | PH                  | negative net assets (fund balance)        |
| 374026 | TULSA CENTER FOR BEHAVIORAL HEALTH   | PH                  | negative net assets (fund balance)        |
| 132002 | VIBRA HOSPITAL OF BOISE              | LTCH                | negative net assets (fund balance)        |
| 121300 | KAUAI VETERANS MEMORIAL HOSPITAL     | CAH                 | negative net assets (fund balance)        |
| 422006 | CONTINUECARE HOSP AT PALMETTO HEALTH | LTCH                | negative net assets (fund balance)        |
| 171342 | RUSH COUNTY MEMORIAL HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 032004 | CORNERSTONE SPECIALTY TUCSON         | LTCH                | negative net assets (fund balance)        |
| 192012 | RIVERSIDE HOSPITAL-EAST              | LTCH                | negative net assets (fund balance)        |
| 192031 | CORNERSTONE SPECIALTY WEST MONROE    | LTCH                | negative net assets (fund balance)        |
| 370112 | SEQUOYAH COUNTY CITY OF SALLISAW HOS | STH                 | negative net assets (fund balance)        |
| 490116 | LEWISGALE HOSPITAL-PULASKI           | STH                 | negative net assets (fund balance)        |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | negative net assets (fund balance)        |
| 112006 | EMORY LONG TERM ACUTE CARE           | LTCH                | negative net assets (fund balance)        |
| 454124 | MESA SPRINGS                         | PH                  | negative net assets (fund balance)        |
| 042010 | CORNERSTONE SPECIALTY LITTLE ROCK    | LTCH                | negative net assets (fund balance)        |
| 102029 | SSH - FORT MYERS                     | LTCH                | negative net assets (fund balance)        |
| 252003 | SSH - BELHAVEN                       | LTCH                | negative net assets (fund balance)        |
| 452101 | SOLARA SPECIALTY HARLINGEN           | LTCH                | negative net assets (fund balance)        |
| 032002 | SSH - TUCSON                         | LTCH                | negative net assets (fund balance)        |
| 052050 | KINDRED HOSPITAL SOUTH BAY           | LTCH                | negative net assets (fund balance)        |
| 112004 | SSH - ES MIDTOWN ATLANTA             | LTCH                | negative net assets (fund balance)        |
| 140062 | PALOS COMMUNITY HOSPITAL             | STH                 | negative net assets (fund balance)        |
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
| 150044 | BAPTIST HEALTH FLOYD                 | STH                 | negative net assets (fund balance)        |
| 222046 | VIBRA HOSPITAL OF WESTERN MASSACHUSE | LTCH                | negative net assets (fund balance)        |
| 362033 | KINDRED HOSPITAL DAYTON              | LTCH                | negative net assets (fund balance)        |
| 371340 | MEMORIAL HOSPITAL OF TEXAS COUNTY    | CAH                 | negative net assets (fund balance)        |
| 452016 | KINDRED HOSPITAL SAN ANTONIO         | LTCH                | negative net assets (fund balance)        |
| 452075 | KINDRED HOSPITAL CLEAR LAKE          | LTCH                | negative net assets (fund balance)        |
| 670265 | LEGENT ORTHOPEDIC HOSPITAL CARROLLTO | STH                 | negative net assets (fund balance)        |
| 373037 | TULSA REHABILITATION HOSPITAL        | RH                  | negative net assets (fund balance)        |
| 122001 | LEAHI HOSPITAL                       | LTCH                | negative net assets (fund balance)        |
| 104085 | BOYNTON BEACH FLORIDA BEHAVIORAL HEA | PH                  | negative net assets (fund balance)        |
| 062014 | VIBRA HOSPITAL DENVER                | LTCH                | negative net assets (fund balance)        |
| 192008 | SAGE SPECIALTY CARE HOSPITAL         | LTCH                | negative net assets (fund balance)        |
| 192010 | INTENSIVE SPECIALTY HOSPITAL         | LTCH                | negative net assets (fund balance)        |
| 454006 | TERRELL STATE HOSPITAL               | PH                  | negative net assets (fund balance)        |
| 454008 | NTSH - WITCHITA FALLS & VERNON       | PH                  | negative net assets (fund balance)        |
| 454011 | SAN ANTONIO STATE HOSPITAL           | PH                  | negative net assets (fund balance)        |
| 454088 | RIO GRANDE STATE CENTER              | PH                  | negative net assets (fund balance)        |
| 150047 | LUTHERAN DOWNTOWN HOSPITAL           | STH                 | negative net assets (fund balance)        |
| 454000 | BIG SPRING STATE HOSPITAL            | PH                  | negative net assets (fund balance)        |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  | negative net assets (fund balance)        |
| 413026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | negative net assets (fund balance)        |
| 010128 | JACKSON MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 450669 | MEDICAL CITY LEWISVILLE              | STH                 | negative net assets (fund balance)        |
| 452044 | LIFECARE SPEC HOSP OF NORTH TEXAS    | LTCH                | negative net assets (fund balance)        |
| 450670 | HCA HOUSTON HEALTHCARE TOMBALL       | STH                 | negative net assets (fund balance)        |
| 454119 | CARROLLTON SPRINGS                   | PH                  | negative net assets (fund balance)        |
| 400127 | ADMIN DE SERVICIOS MEDICOS DE PR     | STH                 | negative net assets (fund balance)        |
| 190144 | MINDEN MEDICAL CENTER                | STH                 | negative net assets (fund balance)        |
| 454121 | AUSTIN OAKS HOSPITAL                 | PH                  | negative net assets (fund balance)        |
| 454131 | WESTPARK SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 454144 | WOODLAND SPRINGS                     | PH                  | negative net assets (fund balance)        |
| 152013 | KINDRED HOSPITAL INDIANAPOLIS NORTH  | LTCH                | negative net assets (fund balance)        |
| 390067 | UPMC PINNACLE HOSPITALS              | STH                 | negative net assets (fund balance)        |
| 450163 | CHRISTUS SPOHN KLEBERG MEMORIAL HOSP | STH                 | negative net assets (fund balance)        |
| 390233 | UPMC HANOVER                         | STH                 | negative net assets (fund balance)        |
| 230077 | MYMICHIGAN MEDICAL CENTER SAGINAW    | STH                 | negative net assets (fund balance)        |
| 330011 | OUR LADY OF LOURDES MEMORIAL HOSP    | STH                 | negative net assets (fund balance)        |
| 450271 | MEDICAL CITY DECATUR                 | STH                 | negative net assets (fund balance)        |
| 251306 | PERRY COUNTY GENERAL HOSPITAL        | CAH                 | negative net assets (fund balance)        |
| 250007 | BILOXI REGIONAL MEDICAL CENTER       | STH                 | negative net assets (fund balance)        |
| 102010 | KINDRED HOSPITAL SOUTH FLORIDA       | LTCH                | negative net assets (fund balance)        |
| 102015 | KINDRED HOSPITAL NORTH FLORIDA       | LTCH                | negative net assets (fund balance)        |
| 292002 | KINDRED HOSPITAL LAS VEGAS           | LTCH                | negative net assets (fund balance)        |
| 452039 | KINDRED HOSPITAL HOUSTON NORTHWEST   | LTCH                | negative net assets (fund balance)        |
| 452080 | KINDRED HOSPITAL SUGAR LAND          | LTCH                | negative net assets (fund balance)        |
| 452034 | CORNERSTONE SPECIALTY ROUND ROCK     | LTCH                | negative net assets (fund balance)        |
| 670131 | BAYLOR SCOTT & WHITE - BUDA          | STH                 | negative net assets (fund balance)        |
| 531317 | NORTH PLATTE VALLEY MEDICAL CENTER   | CAH                 | negative net assets (fund balance)        |
| 454009 | RUSK STATE HOSPITAL                  | PH                  | negative net assets (fund balance)        |
| 454084 | AUSTIN STATE HOSPITAL                | PH                  | negative net assets (fund balance)        |
| 454100 | EL PASO PSYCHIATRIC CENTER           | PH                  | negative net assets (fund balance)        |
| 052052 | KINDRED HOSPITAL RIVERSIDE           | LTCH                | negative net assets (fund balance)        |
| 291304 | PERSHING GENERAL HOSPITAL            | CAH                 | negative net assets (fund balance)        |
| 052046 | KINDRED HOSPITAL PARAMOUNT           | LTCH                | negative net assets (fund balance)        |
| 142006 | KINDRED HOSPITAL SYCAMORE            | LTCH                | negative net assets (fund balance)        |
| 142009 | KINDRED HOSPITAL LAKESHORE           | LTCH                | negative net assets (fund balance)        |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | negative net assets (fund balance)        |
| 010091 | GROVE HILL MEMORIAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 010108 | PRATTVILLE BAPTIST HOSPITAL          | STH                 | negative net assets (fund balance)        |
| 010138 | HILL HOSPITAL OF SUMTER COUNTY       | STH                 | negative net assets (fund balance)        |
| 670125 | TEXAS CENTER FOR INFECTIOUS DISEASE  | STH                 | negative net assets (fund balance)        |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 440102 | LINCOLN MEDICAL CENTER               | STH                 | negative net assets (fund balance)        |
| 453036 | BAYLOR INSTITUTE FOR REHABILITATION  | RH                  | negative net assets (fund balance)        |
| 010069 | MEDICAL CENTER BARBOUR               | STH                 | negative net assets (fund balance)        |
| 050211 | ALAMEDA HOSPITAL                     | STH                 | negative net assets (fund balance)        |
| 170204 | ROCK REGIONAL HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 190006 | UNIVERSITY HOSPITAL & CLINICS        | STH                 | negative net assets (fund balance)        |
| 462003 | WESTERN PEAKS SPECIALTY HOSPITAL     | LTCH                | negative net assets (fund balance)        |
| 220098 | NASHOBA VALLEY HOSPITAL              | STH                 | negative net assets (fund balance)        |
| 670080 | SETON MEDICAL CENTER HARKER HEIGHTS  | STH                 | negative net assets (fund balance)        |
| 050054 | SAN GORGONIO MEMORIAL                | STH                 | negative net assets (fund balance)        |
| 400005 | EASTERN HEALTH LLC                   | STH                 | negative net assets (fund balance)        |
| 050320 | ALAMEDA HEALTH SYSTEM                | STH                 | negative net assets (fund balance)        |
| 140053 | ST. JOHNS HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 140166 | ST MARYS HOSPITAL                    | STH                 | negative net assets (fund balance)        |
| 140187 | ST. ELIZABETH HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 440065 | NORTHCREST MEDICAL CENTER            | STH                 | negative net assets (fund balance)        |
| 190011 | OCHSNER LSU HEALTH MONROE            | STH                 | negative net assets (fund balance)        |
| 390184 | HIGHLANDS HOSPITAL                   | STH                 | negative net assets (fund balance)        |
| 050289 | SETON MEDICAL CENTER                 | STH                 | negative net assets (fund balance)        |
| 110076 | EMORY DECATUR HOSPITAL               | STH                 | negative net assets (fund balance)        |
| 110082 | ST. JOSEPHS OF ATLANTA               | STH                 | negative net assets (fund balance)        |
| 420055 | MUSC HEALTH MARION  MEDICAL CENTER   | STH                 | negative net assets (fund balance)        |
| 450831 | VISTA MEDICAL CENTER HOSPITAL        | STH                 | negative net assets (fund balance)        |
| 100313 | ASCENSION SACRED HEART GULF          | STH                 | negative net assets (fund balance)        |
| 442017 | REGIONAL ONE HEALTH EXTENDED CARE HO | LTCH                | negative net assets (fund balance)        |
| 172004 | HIGHCREST HOSPITAL AT OVERLAND PARK  | LTCH                | negative net assets (fund balance)        |
| 670112 | CUMBERLAND SURGICAL HOSPITAL         | STH                 | negative net assets (fund balance)        |
| 452068 | HIGHCREST HOSPITAL OF WICHITA FALLS  | LTCH                | negative net assets (fund balance)        |
| 010175 | EAMC-LANIER                          | STH                 | zero or missing total patient days        |
| 440001 | UNICOI COUNTY HOSPITAL               | STH                 | zero or missing total patient days        |
| 250174 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | zero or missing total patient days        |
| 370247 | EHC ARDMORE LLC                      | STH                 | zero or missing total patient days        |
| 100047 | BAYFRONT HEALTH PUNTA GORDA          | STH                 | zero or missing total patient days        |
| 670259 | CAPROCK HOSPITAL                     | STH                 | zero or missing total patient days        |
| 330799 | CLIFTON-FINE HEALTHCARE CORPORATION  | STH                 | zero or missing total patient days        |
| 064029 | JOHNSTOWN HEIGHTS BEHAVIORAL HEALTH  | PH                  | zero or missing total patient days        |
| 320057 | SANTA FE INDIAN HOSPITAL             | STH                 | zero or missing total patient days        |
| 452111 | THE HEART HOSPITAL CORINTH           | LTCH                | zero or missing total patient days        |
| 194122 | GBC BEHAVIORAL HEALTH                | PH                  | zero or missing total patient days        |
| 440780 | WAYNE MEDICAL CENTER                 | STH                 | zero or missing total patient days        |
| 670010 | MAYHILL HOSPITAL                     | STH                 | zero or missing total patient days        |
| 514011 | HIGHLAND-CLARKSBURG HOSPITAL         | PH                  | zero or missing total patient days        |
| 014014 | BAYPOINTE HEALTH                     | PH                  | zero or missing total patient days        |
| 250784 | SHARKEY ISSAQUENA COMMUNITY HOSPITAL | STH                 | zero or missing total patient days        |
| 010780 | EAMC-LANIER                          | STH                 | zero or missing total patient days        |
| 110780 | FANNIN REGIONAL HOSPITAL             | STH                 | zero or missing total patient days        |
| 170780 | MERCY HOSPITAL  INC.                 | STH                 | zero or missing total patient days        |
| 250783 | PERRY COUNTY GENERAL HOSPITAL        | STH                 | zero or missing total patient days        |
| 040779 | FIVE RIVERS MEDICAL CENTER           | STH                 | zero or missing total patient days        |
| 250780 | JEFFERSON COUNTY HOSPITAL            | STH                 | zero or missing total patient days        |
| 280779 | WARREN MEMORIAL HOSPITAL             | STH                 | zero or missing total patient days        |
| 440159 | DELTA MEDICAL CENTER MEMPHIS         | STH                 | zero or missing total patient days        |
| 010781 | JOHN PAUL JONES HOSPITAL             | STH                 | zero or missing total patient days        |
| 130779 | CASCADE MEDICAL CENTER               | STH                 | zero or missing total patient days        |
| 370781 | HARPER COUNTY COMMUNITY HOSPITAL     | STH                 | zero or missing total patient days        |
| 104078 | SUNCOAST BEHAVIORAL HEALTH CENTER    | PH                  | zero or missing total patient days        |
| 053038 | TOTALLY KIDS REHABILITATION HOSPITAL | RH                  | zero or missing total patient days        |
| 374012 | BROOKHAVEN MEADOWBROOK HOSPITAL      | PH                  | zero or missing total patient days        |
| 051990 | SUNLAND HOME FOUNDATION              | RNMHC               | zero or missing total patient days        |
| 454153 | CARRUS BEHAVIORAL HOSPITAL           | PH                  | zero or missing total patient days        |
| 244016 | PRAIRIECARE                          | PH                  | zero or missing total patient days        |
| 374017 | WILLOW CREST HOSPITAL                | PH                  | zero or missing total patient days        |
| 370779 | PERRY MEMORIAL HOSPITAL              | STH                 | zero or missing total patient days        |
| 670779 | CROSBYTON CLINIC HOSPITAL            | STH                 | zero or missing total patient days        |
| 414003 | EMMA P. BRADLEY HOSPITAL             | PH                  | zero or missing total patient days        |
| 240779 | MAHNOMEN HEALTH CENTER               | STH                 | zero or missing total patient days        |
| 040780 | EUREKA SPRINGS HOSPITAL              | STH                 | zero or missing total patient days        |
| 040782 | SMC MEDICAL CENTER                   | STH                 | zero or missing total patient days        |
| 250781 | PANOLA MEDICAL CENTER                | STH                 | zero or missing total patient days        |
| 330799 | CLIFTON-FINE HOSPITAL                | STH                 | zero or missing total patient days        |
| 400130 | HOSPITAL METROPOLITANO DE LA MONTANA | STH                 | zero or missing total patient days        |
| 110779 | IRWIN COUNTY REH                     | STH                 | zero or missing total patient days        |
| 250786 | SMITH COUNTY EMERGENCY HOSPITAL      | STH                 | zero or missing total patient days        |
| 263304 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | zero or missing total patient days        |
| 423300 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | zero or missing total patient days        |
| 010779 | BULLOCK COUNTY HOSPITAL              | STH                 | zero or missing total patient days        |
| 260779 | PARKLAND HLTH CTR - BONNE TERRE      | STH                 | zero or missing total patient days        |
| 180779 | CRITTENDEN COMMUNITY HOSPITAL LLC    | STH                 | zero or missing total patient days        |
| 330800 | IRA DAVENPORT MEMORIAL HOSPITAL  INC | STH                 | zero or missing total patient days        |
| 363304 | CHILDRENS HOSPITAL FOR REHABILITATI  | CH                  | zero or missing total patient days        |
| 363308 | SHRINERS HOSPITALS FOR CHILDREN - C  | CH                  | zero or missing total patient days        |
| 040781 | HELENA REGIONAL MEDICAL CENTER       | STH                 | zero or missing total patient days        |
| 121305 | LANAI COMMUNITY HOSPITAL             | CAH                 | zero or missing total patient days        |
| 170779 | SOUTH CENTRAL KS REGIONAL MEDICAL CT | STH                 | zero or missing total patient days        |
| 170781 | RUSH COUNTY MEMORIAL HOSPITAL        | STH                 | zero or missing total patient days        |
| 334067 | NEW YORK CITY CHILDRENS PSYCH CENTER | PH                  | zero or missing total patient days        |
| 334065 | WESTERN NEW YORK CHILDRENS PSYCHIAT  | PH                  | zero or missing total patient days        |
| 250782 | GREENE COUNTY HOSPITAL               | STH                 | zero or missing total patient days        |
| 333301 | BLYTHEDALE CHILDRENS HOSPITAL        | CH                  | zero or missing total patient days        |
| 260780 | PEMISCOT COUNTY MEMORIAL HOSPITAL    | STH                 | zero or missing total patient days        |
| 334064 | SAGAMORE CHILDRENS PSYCH CENTER      | PH                  | zero or missing total patient days        |
| 334066 | ROCKLAND CHILDRENS PSYCHIATRIC CENT  | PH                  | zero or missing total patient days        |
| 453311 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | zero or missing total patient days        |
| 670347 | BAYLOR SCOTT & WHITE THE HEART HOSPI | STH                 | zero or missing total patient days        |
| 403028 | VARMED                               | RH                  | zero or missing total patient days        |
| 184018 | BELLEFONTE HOSPITAL AND RECOVERY CEN | PH                  | zero or missing total patient days        |
| 230779 | STURGIS HOSPITAL  INC.               | STH                 | zero or missing total patient days        |
| 362024 | SELECT SPECIALTY HOSPITAL YOUNGSTOWN | LTCH                | zero or missing total patient days        |
| 393309 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | zero or missing total patient days        |
| 670331 | MID COAST MEDICAL CENTER - TRINITY   | STH                 | zero or missing total patient days        |
| 070012 | ROCKVILLE GENERAL HOSPITAL  INC.     | STH                 | zero or missing total patient days        |
| 400139 | HOSPITAL EPISCOPAL                   | STH                 | zero or missing total patient days        |
| 194119 | FREEDOM BEHAVIORAL HEALTH SYSTEM     | PH                  | zero or missing total patient days        |
| 370780 | BLACKWELL REGIONAL HOSPITAL          | STH                 | zero or missing total patient days        |
| 223304 | THE SHRINERS HOSPITAL FOR CHILDREN   | CH                  | zero or missing total patient days        |
| 143302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | zero or missing total patient days        |
| 330801 | WESTFIELD MEMORIAL HOSPITAL          | STH                 | zero or missing total patient days        |
| 394038 | FOUNDATIONS BEHAVIORAL HEALTH        | PH                  | zero or missing total patient days        |
| 014006 | MOUNTAIN VIEW HOSPITAL               | PH                  | zero or missing total patient days        |
| 493300 | CUMBERLAND HOSPITAL LLC              | CH                  | zero or missing total patient days        |
| 370178 | ADAIR COUNTY  HEALTH CENTER          | STH                 | zero or missing total patient days        |
| 123301 | SHRINERS HOSPITAL FOR CHILDREN       | CH                  | zero or missing total patient days        |
| 503302 | SHRINERS HOSPITALS FOR CHILDREN      | CH                  | zero or missing total patient days        |
| 670781 | ANSON GENERAL HOSPITAL               | STH                 | zero or missing total patient days        |
| 510094 | WILLIAMSON MEMORIAL                  | STH                 | zero or missing total patient days        |
| 054150 | KAISER PERMANENTE PSYCHIATRIC FACILI | PH                  | zero or missing total patient days        |
| 330405 | HELEN HAYES HOSPITAL                 | STH                 | zero or missing total patient days        |
| 104084 | 901 45TH STREET WEST PALM BEACH FLOR | PH                  | zero or missing total patient days        |
| 324015 | NEW MEXICO BEHAVIORAL HEALTHCARE LLC | PH                  | zero or missing total patient days        |
| 464007 | BENCHMARK BEHAVIORAL HEALTH SYSTEM I | PH                  | zero or missing total patient days        |
| 053311 | SHRINERS HOSPITAL CHILDREN           | CH                  | zero or missing total patient days        |
| 383300 | SHCRINERS HOSPITALS FOR CHILDREN     | CH                  | zero or missing total patient days        |
| 670093 | ASPIRE HOSPITAL  LLC                 | STH                 | zero or missing total patient days        |
| 070040 | HEBREW HOME & HOSPITAL               | STH                 | zero or missing total patient days        |
| 150191 | FRANCISCAN BEACON HOSPITAL           | STH                 | zero or missing total patient days        |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | zero or missing total patient days        |
| 429801 | PH TRANSPLANT CENTER                 | TC                  | zero or missing total patient days        |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | zero or missing total patient days        |
| 134018 | STATE HOSPITAL WEST                  | PH                  | zero or missing total patient days        |
| 220126 | STEWARD NORWOOD HOSPITAL             | STH                 | zero or missing total patient days        |
| 331990 | HIGH RIDGE HOUSE                     | RNMHC               | zero or missing total patient days        |
| 010110 | BULLOCK COUNTY HOSPITAL              | STH                 | zero or missing total patient days        |
| 194118 | MERCY BEHAVIORAL HOSPITAL            | PH                  | zero or missing total patient days        |
| 400010 | CASTANER HOSPITAL                    | STH                 | zero or missing total patient days        |
| 330411 | UNITY SPECIALITY HOSPITAL            | STH                 | zero or missing total patient days        |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 | zero or missing total patient days        |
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
| 213300 | MT WASHINGTON PEDIATRIC HOSPITAL  IN | CH                  | zero or missing total patient days        |
| 364067 | BLUESTONE CHILD AND ADOLESCENT PSYCH | PH                  | zero or missing total patient days        |
| 670783 | ST LUKES HEALTH MEMORIAL SAN AUGUST  | STH                 | zero or missing total patient days        |
| 390025 | KENSINGTON HOSPITAL                  | STH                 | zero or missing total patient days        |
| 264028 | HAWTHORN CHILDRENS PSYCH. CTR.       | PH                  | zero or missing total patient days        |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | zero or missing total patient days        |
| 263303 | RANKEN JORDAN                        | CH                  | zero or missing total patient days        |
| 393304 | THE CHILDRENS HOME OF PITTSBURGH     | CH                  | zero or missing total patient days        |
| 440779 | TRISTAR ASHLAND CITY MEDICAL CENTER  | STH                 | zero or missing total patient days        |
| 670780 | FALLS COMMUNITY HOSPITAL AND CLINIC  | STH                 | zero or missing total patient days        |
| 433300 | LIFESCAPE                            | CH                  | zero or missing total patient days        |
| 053306 | CHILDRENS HOSPITAL AT MISSION        | CH                  | zero or missing total patient days        |
| 122001 | LEAHI HOSPITAL                       | LTCH                | zero or missing total patient days        |
| 444033 | COMPASS INTERVENTION CENTER          | PH                  | zero or missing total patient days        |
| 054149 | WILLOW ROCK CENTER                   | PH                  | zero or missing total patient days        |
| 274004 | MONTANA CHILDRENS HOME AND HOSPITAL  | PH                  | zero or missing total patient days        |
| 250017 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | zero or missing total patient days        |
| 054028 | GATEWAYS HOSPITAL                    | PH                  | zero or missing total patient days        |
| 190779 | OUR LADY OF THE LAKE ASSUMPTION COM  | STH                 | zero or missing total patient days        |
| 053308 | HEALTHBRIDGE CHILDRENS HOSPITAL ORAN | CH                  | zero or missing total patient days        |
| 250017 | TRACE REGIONAL HOSPITAL              | STH                 | zero or missing total patient days        |
| 440231 | TRUSTPOINT HOSPITAL                  | STH                 | zero or missing total patient days        |
| 044017 | METHODIST BEHAVIORAL HOSPITAL        | PH                  | zero or missing total patient days        |
| 050435 | FALLBROOK DISTRICT HOSPITAL          | STH                 | zero or missing total patient days        |

## Partial-year or odd-length reports (407)

Outside 360-371 days.

|    ccn | hospital_name                        | ccn_facility_type   | fy_begin            | fy_end              |   period_days |   reports_for_ccn |
|-------:|:-------------------------------------|:--------------------|:--------------------|:--------------------|--------------:|------------------:|
| 452111 | THE HEART HOSPITAL CORINTH           | LTCH                | 2024-11-01 00:00:00 | 2024-11-30 00:00:00 |            30 |                 1 |
| 440001 | UNICOI COUNTY HOSPITAL               | STH                 | 2025-01-01 00:00:00 | 2025-01-31 00:00:00 |            31 |                 1 |
| 260050 | MOSAIC MEDICAL CENTER - MARYVILLE    | STH                 | 2024-07-01 00:00:00 | 2024-08-12 00:00:00 |            43 |                 1 |
| 042006 | SSH - FORT SMITH                     | LTCH                | 2024-09-01 00:00:00 | 2024-10-16 00:00:00 |            46 |                 1 |
| 250017 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | 2024-07-01 00:00:00 | 2024-08-18 00:00:00 |            49 |                 2 |
| 330799 | CLIFTON-FINE HEALTHCARE CORPORATION  | STH                 | 2024-11-12 00:00:00 | 2024-12-31 00:00:00 |            50 |                 2 |
| 200052 | NORTHERN MAINE MEDICAL CENTER        | STH                 | 2024-10-01 00:00:00 | 2024-11-20 00:00:00 |            51 |                 1 |
| 234011 | KINGSWOOD HOSPITAL                   | PH                  | 2025-01-01 00:00:00 | 2025-02-22 00:00:00 |            53 |                 2 |
| 100107 | LEHIGH REGIONAL                      | STH                 | 2025-01-01 00:00:00 | 2025-02-26 00:00:00 |            57 |                 2 |
| 064029 | JOHNSTOWN HEIGHTS BEHAVIORAL HEALTH  | PH                  | 2025-01-01 00:00:00 | 2025-02-28 00:00:00 |            59 |                 1 |
| 150191 | FRANCISCAN BEACON HOSPITAL           | STH                 | 2024-01-01 00:00:00 | 2024-02-29 00:00:00 |            60 |                 1 |
| 454134 | HAVEN BEHAVIORAL HOSPITAL OF FRISCO  | PH                  | 2024-01-01 00:00:00 | 2024-02-29 00:00:00 |            60 |                 1 |
| 052038 | KINDRED HOSPITAL LA MIRADA           | LTCH                | 2025-09-01 00:00:00 | 2025-10-31 00:00:00 |            61 |                 1 |
| 250038 | UMMC-MADISON                         | STH                 | 2025-05-01 00:00:00 | 2025-06-30 00:00:00 |            61 |                 2 |
| 340187 | DAVIE MEDICAL CENTER                 | STH                 | 2024-01-01 00:00:00 | 2024-03-01 00:00:00 |            61 |                 1 |
| 010175 | EAMC-LANIER                          | STH                 | 2024-10-01 00:00:00 | 2024-11-30 00:00:00 |            61 |                 1 |
| 160153 | MERCYONE SIOUXLAND MEDICAL CENTER    | STH                 | 2025-07-01 00:00:00 | 2025-08-31 00:00:00 |            62 |                 1 |
| 100187 | PALMETTO GENERAL HOSPITAL            | STH                 | 2024-10-30 00:00:00 | 2024-12-31 00:00:00 |            63 |                 2 |
| 100053 | HIALEAH HOSPITAL                     | STH                 | 2024-10-30 00:00:00 | 2024-12-31 00:00:00 |            63 |                 2 |
| 100029 | NORTH SHORE MEDICAL CENTER AND FMC   | STH                 | 2024-10-30 00:00:00 | 2024-12-31 00:00:00 |            63 |                 2 |
| 100183 | CORAL GABLES HOSPITAL                | STH                 | 2024-10-30 00:00:00 | 2024-12-31 00:00:00 |            63 |                 2 |
| 330060 | CARTHAGE AREA HOSPITAL               | STH                 | 2024-10-23 00:00:00 | 2024-12-31 00:00:00 |            70 |                 2 |
| 180095 | CRITTENDEN COMMUNITY HOSPITAL LLC    | STH                 | 2024-01-01 00:00:00 | 2024-03-12 00:00:00 |            72 |                 1 |
| 670259 | CAPROCK HOSPITAL                     | STH                 | 2024-10-01 00:00:00 | 2024-12-12 00:00:00 |            73 |                 1 |
| 460049 | THE ORTHOPEDIC SPECIALTY HOSPITAL    | STH                 | 2024-01-01 00:00:00 | 2024-03-14 00:00:00 |            74 |                 1 |
| 370247 | EHC ARDMORE LLC                      | STH                 | 2024-10-18 00:00:00 | 2024-12-31 00:00:00 |            75 |                 2 |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | 2024-10-17 00:00:00 | 2024-12-31 00:00:00 |            76 |                 2 |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | 2024-10-17 00:00:00 | 2024-12-31 00:00:00 |            76 |                 2 |
| 314027 | MOUNTAINVIEW BEHAVIORAL HOSPITAL     | PH                  | 2024-10-15 00:00:00 | 2024-12-31 00:00:00 |            78 |                 2 |
| 250174 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | 2024-10-15 00:00:00 | 2024-12-31 00:00:00 |            78 |                 2 |
| 070040 | HEBREW HOME & HOSPITAL               | STH                 | 2023-10-01 00:00:00 | 2023-12-19 00:00:00 |            80 |                 1 |
| 330211 | CLAXTON HEPBURN MEDICAL CENTER       | STH                 | 2025-01-01 00:00:00 | 2025-03-25 00:00:00 |            84 |                 1 |
| 050570 | FOUNTAIN VALLEY REG MEDICAL CENTER   | STH                 | 2024-01-01 00:00:00 | 2024-03-26 00:00:00 |            86 |                 3 |
| 193094 | PATHWAY REHABILITATION HOSPITAL  LLC | RH                  | 2025-01-01 00:00:00 | 2025-03-27 00:00:00 |            86 |                 1 |
| 050481 | WEST HILLS HOSPITAL                  | STH                 | 2024-01-01 00:00:00 | 2024-03-28 00:00:00 |            88 |                 3 |
| 154035 | 4C HEALTH                            | PH                  | 2025-07-01 00:00:00 | 2025-09-27 00:00:00 |            89 |                 1 |
| 030121 | HONORHEALTH MOUNTAIN VISTA MED CTR   | STH                 | 2024-10-03 00:00:00 | 2024-12-31 00:00:00 |            90 |                 2 |
| 030037 | HONORHEALTH TEMPE MEDICAL CENTER     | STH                 | 2024-10-03 00:00:00 | 2024-12-31 00:00:00 |            90 |                 2 |
| 050125 | REGIONAL MEDICAL CENTER OF SAN JOSE  | STH                 | 2025-01-01 00:00:00 | 2025-03-31 00:00:00 |            90 |                 1 |
| 161300 | MERCYONE PRIMGHAR MEDICAL CENTER     | CAH                 | 2024-07-01 00:00:00 | 2024-09-29 00:00:00 |            91 |                 1 |
| 250779 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | 2024-01-01 00:00:00 | 2024-03-31 00:00:00 |            91 |                 1 |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | 2024-04-01 00:00:00 | 2024-06-30 00:00:00 |            91 |                 2 |
| 110135 | TAYLOR REGIONAL HOSPITAL             | STH                 | 2024-04-01 00:00:00 | 2024-06-30 00:00:00 |            91 |                 1 |
| 140068 | ROSELAND COMMUNITY HOSPITAL          | STH                 | 2025-04-01 00:00:00 | 2025-06-30 00:00:00 |            91 |                 1 |
| 340129 | DUKE HEALTH LAKE NORMAN HOSPITAL     | STH                 | 2025-04-01 00:00:00 | 2025-06-30 00:00:00 |            91 |                 2 |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | 2024-07-01 00:00:00 | 2024-09-29 00:00:00 |            91 |                 2 |
| 300003 | MARY HITCHCOCK MEMORIAL HOSP         | STH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 010011 | ST. VINCENTS EAST                    | STH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 010130 | ST. VINCENTS ST. CLAIR               | STH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 010173 | ST. VINCENTS CHILTON                 | STH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 341315 | BLADEN COUNTY HOSPITAL               | CAH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 300019 | CHESHIRE MEDICAL CENTER              | STH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 340071 | HARNETT HEALTH SYSTEM                | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 340091 | THE MOSES H. CONE MEMORIAL HOSPITAL  | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 010056 | ST VINCENTS BIRMINGHAM               | STH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 362004 | DANIEL DRAKE CENTER FOR POST-ACUTE C | LTCH                | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 340188 | CAPE FEAR VALLEY HOKE HOSPITAL       | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 340028 | CAPE FEAR VALLEY MEDICAL CENTER      | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 170075 | MERCY HOSPITAL  INC.                 | STH                 | 2023-10-01 00:00:00 | 2023-12-31 00:00:00 |            92 |                 1 |
| 011305 | ST. VINCENTS BLOUNT                  | CAH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 301304 | NEW LONDON HOSPITAL                  | CAH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 452097 | VIBRA SPECIALTY HOSP DALLAS          | LTCH                | 2025-08-01 00:00:00 | 2025-10-31 00:00:00 |            92 |                 1 |
| 100315 | VIERA HOSPITAL INC                   | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 301305 | ALICE PECK DAY MEMORIAL HOSPITAL     | CAH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 100316 | PALM BAY HOSPITAL                    | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 100177 | CAPE CANAVERAL HOSPITAL INC          | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 100019 | HOLMES REGL MEDICAL CENTER           | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 440011 | BLOUNT MEMORIAL HOSPITAL             | STH                 | 2025-07-01 00:00:00 | 2025-09-30 00:00:00 |            92 |                 1 |
| 340070 | ALAMANCE REGIONAL MEDICAL CENTER     | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 |                 2 |
| 430099 | REHAB & CRITICAL CARE HOSPITAL OF BL | STH                 | 2024-11-01 00:00:00 | 2025-01-31 00:00:00 |            92 |                 1 |
| 050481 | UCLA WEST VALLEY MEDICAL CENTER      | STH                 | 2024-03-29 00:00:00 | 2024-06-30 00:00:00 |            94 |                 3 |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 |                 3 |
| 180139 | KENTUCKY RIVER MEDICAL CENTER        | STH                 | 2024-09-01 00:00:00 | 2024-12-05 00:00:00 |            96 |                 1 |
| 050551 | UCI HEALTH - LOS ALAMITOS            | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 |                 2 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 |                 2 |
| 234048 | PONTIAC GENERAL HOSPITAL             | PH                  | 2025-09-25 00:00:00 | 2025-12-31 00:00:00 |            98 |                 1 |
| 281330 | WARREN MEMORIAL HOSPITAL             | CAH                 | 2023-10-01 00:00:00 | 2024-01-10 00:00:00 |           102 |                 1 |
| 214022 | UPPER CHESAPEAKE BEHAVIORAL HEALTH   | PH                  | 2024-03-21 00:00:00 | 2024-06-30 00:00:00 |           102 |                 2 |
| 131308 | CASCADE MEDICAL CENTER               | CAH                 | 2024-10-01 00:00:00 | 2025-01-10 00:00:00 |           102 |                 1 |
| 150046 | TERRE HAUTE REGIONAL                 | STH                 | 2025-09-01 00:00:00 | 2025-12-12 00:00:00 |           103 |                 1 |
| 363048 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | 2024-12-18 00:00:00 | 2025-03-31 00:00:00 |           104 |                 2 |
| 440159 | DELTA MEDICAL CENTER MEMPHIS         | STH                 | 2025-04-01 00:00:00 | 2025-07-13 00:00:00 |           104 |                 1 |
| 161382 | ST. ANTHONY REGIONAL HOSPITAL        | CAH                 | 2024-03-18 00:00:00 | 2024-06-30 00:00:00 |           105 |                 2 |
| 330801 | WESTFIELD MEMORIAL HOSPITAL          | STH                 | 2025-09-17 00:00:00 | 2025-12-31 00:00:00 |           106 |                 1 |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | 2024-03-11 00:00:00 | 2024-06-30 00:00:00 |           112 |                 2 |
| 064030 | WEST PINES BEHAVIORAL HOSPITAL       | PH                  | 2025-03-06 00:00:00 | 2025-06-30 00:00:00 |           117 |                 1 |
| 090012 | CEDAR HILL REGIONAL MEDICAL CENTER   | STH                 | 2025-09-04 00:00:00 | 2025-12-31 00:00:00 |           119 |                 1 |
| 250124 | MAGEE GENERAL HOSPITAL               | STH                 | 2025-01-01 00:00:00 | 2025-04-30 00:00:00 |           120 |                 1 |
| 250038 | MADISON RIVER OAKS MEDICAL CENTER    | STH                 | 2025-01-01 00:00:00 | 2025-04-30 00:00:00 |           120 |                 2 |
| 030131 | OASIS HOSPITAL                       | STH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 464015 | HIGHLAND RIDGE HOSPITAL              | PH                  | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 462003 | WESTERN PEAKS SPECIALTY HOSPITAL     | LTCH                | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 222027 | NEW ENGLAND SINAI                    | LTCH                | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 171342 | RUSH COUNTY MEMORIAL HOSPITAL        | CAH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 241300 | MAHNOMEN HEALTH CENTER               | CAH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 041316 | SMC MEDICAL CENTER                   | CAH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 010110 | BULLOCK COUNTY HOSPITAL              | STH                 | 2024-01-01 00:00:00 | 2024-04-30 00:00:00 |           121 |                 1 |
| 452032 | VIBRA HOSPITAL OF CLEAR LAKE         | LTCH                | 2025-09-01 00:00:00 | 2025-12-31 00:00:00 |           122 |                 1 |
| 042013 | CONTINUED CARE HOSPITAL JONESBORO    | LTCH                | 2024-07-01 00:00:00 | 2024-10-30 00:00:00 |           122 |                 1 |
| 104087 | NORTH PORT BEHAVIORAL HEALTH         | PH                  | 2025-03-01 00:00:00 | 2025-06-30 00:00:00 |           122 |                 1 |
| 300034 | CATHOLIC MEDICAL CENTER              | STH                 | 2024-10-01 00:00:00 | 2025-01-31 00:00:00 |           123 |                 2 |
| 670323 | ADVANCED ODESSA HOSPITAL & CLINICS   | STH                 | 2024-03-05 00:00:00 | 2024-07-09 00:00:00 |           127 |                 1 |
| 452087 | SSH - LONGVIEW  INC.                 | LTCH                | 2024-01-01 00:00:00 | 2024-05-06 00:00:00 |           127 |                 1 |
| 190320 | RISE COMMUNITY HOSPITAL LLC          | STH                 | 2025-08-25 00:00:00 | 2025-12-31 00:00:00 |           129 |                 1 |
| 174027 | ST. VERONICA                         | PH                  | 2024-02-22 00:00:00 | 2024-06-30 00:00:00 |           130 |                 2 |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | STH                 | 2024-10-01 00:00:00 | 2025-02-10 00:00:00 |           133 |                 1 |
| 330008 | WYOMING COUNTY COMMUNITY HOSPITAL    | STH                 | 2024-01-01 00:00:00 | 2024-05-15 00:00:00 |           136 |                 1 |
| 260070 | PEMISCOT COUNTY MEMORIAL HOSPITAL    | STH                 | 2025-01-01 00:00:00 | 2025-05-20 00:00:00 |           140 |                 1 |
| 370245 | CLINTON REGIONAL HOSPITAL            | STH                 | 2025-07-01 00:00:00 | 2025-11-20 00:00:00 |           143 |                 1 |
| 134019 | STATE HOSPITAL NORTH                 | PH                  | 2025-02-05 00:00:00 | 2025-06-30 00:00:00 |           146 |                 1 |
| 400141 | CENTRO MEDICO DEL NORESTE            | STH                 | 2025-08-07 00:00:00 | 2025-12-31 00:00:00 |           147 |                 1 |
| 010069 | MEDICAL CENTER BARBOUR               | STH                 | 2024-01-01 00:00:00 | 2024-05-29 00:00:00 |           150 |                 1 |
| 450851 | THE HEART HOSPITAL DALLAS            | STH                 | 2025-02-01 00:00:00 | 2025-06-30 00:00:00 |           150 |                 1 |
| 100047 | BAYFRONT HEALTH PUNTA GORDA          | STH                 | 2024-10-01 00:00:00 | 2025-02-27 00:00:00 |           150 |                 1 |
| 520215 | MARSHFIELD MEDICAL CENTER - RIVER RE | STH                 | 2025-01-01 00:00:00 | 2025-05-31 00:00:00 |           151 |                 1 |
| 210002 | UNIVERSITY OF MARYLAND MED SYS       | STH                 | 2024-02-01 00:00:00 | 2024-06-30 00:00:00 |           151 |                 2 |
| 160029 | UNIVERSITY OF IOWA HEALTH CARE MEDIC | STH                 | 2024-01-31 00:00:00 | 2024-06-30 00:00:00 |           152 |                 2 |
| 100048 | JAY HOSPITAL                         | STH                 | 2023-10-01 00:00:00 | 2024-02-29 00:00:00 |           152 |                 1 |
| 440010 | WAYNE MEDICAL CENTER                 | STH                 | 2024-07-01 00:00:00 | 2024-11-30 00:00:00 |           153 |                 1 |
| 194122 | GBC BEHAVIORAL HEALTH                | PH                  | 2025-01-29 00:00:00 | 2025-06-30 00:00:00 |           153 |                 1 |
| 170006 | VIA CHRISTI HOSPITAL PITTSBURG  INC. | STH                 | 2024-04-01 00:00:00 | 2024-08-31 00:00:00 |           153 |                 2 |
| 372019 | CORNERSTONE SPECIALTY SHAWNEE        | LTCH                | 2024-09-01 00:00:00 | 2025-01-31 00:00:00 |           153 |                 1 |
| 452046 | HOUSTON HEALTHCARE SPECIALTY HOSP.   | LTCH                | 2025-08-01 00:00:00 | 2025-12-31 00:00:00 |           153 |                 1 |
| 153037 | SOUTHERN INDIANA REHAB HOSPITAL      | RH                  | 2024-07-01 00:00:00 | 2024-12-01 00:00:00 |           154 |                 1 |
| 450411 | EASTLAND MEMORIAL HOSPITAL           | STH                 | 2025-07-01 00:00:00 | 2025-12-01 00:00:00 |           154 |                 1 |
| 103070 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | 2025-07-28 00:00:00 | 2025-12-31 00:00:00 |           157 |                 1 |
| 530011 | MEM. HOSPT. OF SWEETWATER COUNTY     | STH                 | 2024-07-01 00:00:00 | 2024-12-05 00:00:00 |           158 |                 1 |
| 670336 | BANDERA FAMILY HOSPITAL LLC          | STH                 | 2024-12-24 00:00:00 | 2025-06-01 00:00:00 |           160 |                 1 |
| 050342 | IMPERIAL VALLEY HEALTHCARE DISTRICT  | STH                 | 2025-01-21 00:00:00 | 2025-06-30 00:00:00 |           161 |                 1 |
| 390211 | SHARON REGIONAL HEALTH SYSTEM        | STH                 | 2025-01-21 00:00:00 | 2025-06-30 00:00:00 |           161 |                 1 |
| 250017 | TRACE REGIONAL HOSPITAL              | STH                 | 2024-01-22 00:00:00 | 2024-06-30 00:00:00 |           161 |                 2 |
| 530038 | SUBLETTE COUNTY HOSPITAL DISTRCIT    | STH                 | 2025-09-16 00:00:00 | 2026-02-25 00:00:00 |           163 |                 1 |
| 010062 | WIREGRASS MEDICAL CENTER             | STH                 | 2024-10-01 00:00:00 | 2025-03-13 00:00:00 |           164 |                 1 |
| 360044 | WAYNE HOSPITAL COMPANY               | STH                 | 2024-01-01 00:00:00 | 2024-06-12 00:00:00 |           164 |                 1 |
| 110780 | FANNIN REGIONAL HOSPITAL             | STH                 | 2025-01-01 00:00:00 | 2025-06-15 00:00:00 |           166 |                 1 |
| 403028 | VARMED                               | RH                  | 2025-07-18 00:00:00 | 2025-12-31 00:00:00 |           167 |                 1 |
| 429801 | PH TRANSPLANT CENTER                 | TC                  | 2023-10-01 00:00:00 | 2024-03-17 00:00:00 |           169 |                 1 |
| 140147 | RICHLAND MEMORIAL HOSPITAL           | STH                 | 2024-01-01 00:00:00 | 2024-06-18 00:00:00 |           170 |                 1 |
| 251329 | GREENE COUNTY HOSPITAL               | CAH                 | 2023-10-01 00:00:00 | 2024-03-19 00:00:00 |           171 |                 1 |
| 060118 | ST. ANTHONY SUMMIT HOSPITAL          | STH                 | 2024-01-12 00:00:00 | 2024-06-30 00:00:00 |           171 |                 2 |
| 330060 | CARTHAGE AREA HOSPITAL               | STH                 | 2025-01-01 00:00:00 | 2025-06-22 00:00:00 |           173 |                 2 |
| 671302 | STEPHENS MEMORIAL HOSPITAL           | CAH                 | 2025-04-08 00:00:00 | 2025-09-30 00:00:00 |           176 |                 1 |
| 390104 | UPMC KANE                            | STH                 | 2024-07-01 00:00:00 | 2024-12-23 00:00:00 |           176 |                 1 |
| 260160 | MERCY HOSPITAL STODDARD              | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 1 |
| 104063 | THE WILLOUGH AT NAPLES               | PH                  | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 2 |
| 100092 | ROCKLEDGE REGIONAL MEDICAL CENTER    | STH                 | 2024-10-23 00:00:00 | 2025-04-21 00:00:00 |           181 |                 1 |
| 390116 | SUBURBAN COMMUNITY HOSPITAL          | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 1 |
| 150072 | MEMORIAL HOSPITAL LOGANSPORT         | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 2 |
| 340084 | ATRIUM HEALTH ANSON                  | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 2 |
| 361313 | MORROW COUNTY HOSPITAL               | CAH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 1 |
| 260110 | MERCY HOSPITAL SOUTHEAST             | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 1 |
| 340119 | ATRIUM HEALTH STANLY                 | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 2 |
| 224047 | WESTERN MASSACHUSETTS BEHAVIORAL HOS | PH                  | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 1 |
| 524045 | SHOREWOOD BEHAVIORAL HEALTH          | PH                  | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 |                 1 |
| 364049 | DUBLIN SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454128 | WELLBRIDGE HEALTHCARE FORT WORTH     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 364051 | BECKETT SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 034032 | COPPER SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 504013 | RAINIER SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 170109 | MIAMI COUNTY MEDICAL CENTER          | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454144 | WOODLAND SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 340129 | LAKE NORMAN REGIONAL MEDICAL CENTER  | STH                 | 2024-10-01 00:00:00 | 2025-03-31 00:00:00 |           182 |                 2 |
| 064028 | DENVER SPRINGS                       | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 360071 | VAN WERT COUNTY HOSPITAL             | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 050238 | USC ARCADIA HOSPITAL                 | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 344032 | TRIANGLE SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454131 | WESTPARK SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454124 | MESA SPRINGS                         | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521355 | THEDACARE-BERLIN                     | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521303 | THEDACARE MED CTR - WILD ROSE        | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521326 | THEDACARE MEDICAL CENTER-NEW LONDON  | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 090003 | HOWARD UNIVERSITY HOSPITAL CORP      | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521334 | THEDACARE MEDICAL CENTER - WAUPACA   | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 521346 | THEDACARE MEDICAL CENTER - SHAWANO   | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 520045 | THEDACARE REGIONAL MEDICAL CENTER -  | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 240047 | ST. LUKES HOSPITAL OF DULUTH         | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 364053 | HIGHLAND SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454127 | ROCK SPRINGS                         | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 454119 | CARROLLTON SPRINGS                   | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 010102 | JOHN PAUL JONES HOSPITAL             | STH                 | 2024-10-01 00:00:00 | 2025-03-31 00:00:00 |           182 |                 1 |
| 520160 | THEDACARE REGIONAL MEDICAL CENTER AP | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 170049 | OLATHE MEDICAL CENTER                | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 374025 | OAKWOOD SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 360203 | SOUTHEASTERN OHIO REG MED CTR        | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 241308 | ASPIRUS LAKE VIEW HOSPITAL           | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 |                 2 |
| 251306 | PERRY COUNTY GENERAL HOSPITAL        | CAH                 | 2023-10-01 00:00:00 | 2024-03-31 00:00:00 |           183 |                 1 |
| 450271 | MEDICAL CITY DECATUR                 | STH                 | 2023-12-01 00:00:00 | 2024-05-31 00:00:00 |           183 |                 1 |
| 113039 | NORTHEAST GEORGIA REHABILITATION     | RH                  | 2025-07-02 00:00:00 | 2025-12-31 00:00:00 |           183 |                 1 |
| 010781 | JOHN PAUL JONES HOSPITAL             | STH                 | 2025-04-01 00:00:00 | 2025-09-30 00:00:00 |           183 |                 1 |
| 192013 | SAGE SPECIALTY HOSPITAL OF LAKE CHAR | LTCH                | 2025-03-01 00:00:00 | 2025-08-31 00:00:00 |           184 |                 1 |
| 231315 | ASCENSION BORGESS - LEE HOSPITAL     | CAH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 1 |
| 104063 | AXIOM BEHAVIORAL HEALTH AT NAPLES    | PH                  | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 2 |
| 232034 | BORGESS-PIPP HEALTH CENTER           | LTCH                | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 1 |
| 230117 | ASCENSION BORGESS HOSPITAL           | STH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 1 |
| 340084 | ATRIUM HEALTH ANSON                  | STH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 2 |
| 231310 | SCHEURER HOSPITAL                    | CAH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 1 |
| 150072 | PARKVIEW LOGANSPORT                  | STH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 2 |
| 231328 | ASCENSION ALLEGAN HOSPITAL           | CAH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 1 |
| 340119 | ATRIUM HEALTH STANLY                 | STH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 |                 2 |
| 271310 | GARFIELD CO. HEALTH CENTER           | CAH                 | 2025-07-01 00:00:00 | 2026-01-04 00:00:00 |           188 |                 1 |
| 450498 | STEPHENS MEMORIAL HOSPITAL           | STH                 | 2024-10-01 00:00:00 | 2025-04-07 00:00:00 |           189 |                 1 |
| 391318 | UPMC KANE                            | CAH                 | 2024-12-24 00:00:00 | 2025-06-30 00:00:00 |           189 |                 1 |
| 331324 | CARTHAGE AREA HOSPITAL               | CAH                 | 2025-06-23 00:00:00 | 2025-12-31 00:00:00 |           192 |                 1 |
| 090008 | NOT-FOR-PROFIT HOSPITAL CORPORATION  | STH                 | 2024-10-01 00:00:00 | 2025-04-14 00:00:00 |           196 |                 1 |
| 390146 | WARREN GENERAL HOSPITAL              | STH                 | 2025-07-01 00:00:00 | 2026-01-13 00:00:00 |           197 |                 1 |
| 524046 | ROGERS MEMORIAL HOSPITAL BROWN DEER  | PH                  | 2025-06-18 00:00:00 | 2025-12-31 00:00:00 |           197 |                 1 |
| 142009 | KINDRED HOSPITAL LAKESHORE           | LTCH                | 2024-09-01 00:00:00 | 2025-03-18 00:00:00 |           199 |                 1 |
| 142006 | KINDRED HOSPITAL SYCAMORE            | LTCH                | 2024-09-01 00:00:00 | 2025-03-18 00:00:00 |           199 |                 1 |
| 111338 | BLUE RIDGE MEDICAL CENTER            | CAH                 | 2025-06-16 00:00:00 | 2025-12-31 00:00:00 |           199 |                 1 |
| 011309 | WIREGRASS MEDICAL CENTER             | CAH                 | 2025-03-14 00:00:00 | 2025-09-30 00:00:00 |           201 |                 1 |
| 140310 | RUSH SPECIALTY HOSPITAL              | STH                 | 2024-05-14 00:00:00 | 2024-11-30 00:00:00 |           201 |                 1 |
| 103069 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | 2025-06-10 00:00:00 | 2025-12-31 00:00:00 |           205 |                 1 |
| 531318 | MEM. HOSPT. OF SWEETWATER COUNTY     | CAH                 | 2024-12-06 00:00:00 | 2025-06-30 00:00:00 |           207 |                 1 |
| 440780 | WAYNE MEDICAL CENTER                 | STH                 | 2024-12-01 00:00:00 | 2025-06-30 00:00:00 |           212 |                 1 |
| 040132 | LEO N LEVI MEMORIAL HOSPITAL         | STH                 | 2025-01-01 00:00:00 | 2025-07-31 00:00:00 |           212 |                 1 |
| 192006 | CORNERSTONE POST ACUTE CARE OF BOSSI | LTCH                | 2025-02-01 00:00:00 | 2025-08-31 00:00:00 |           212 |                 1 |
| 250099 | GREENWOOD LEFLORE HOSPITAL           | STH                 | 2024-10-01 00:00:00 | 2025-04-30 00:00:00 |           212 |                 1 |
| 510031 | ST FRANCIS HOSPITAL                  | STH                 | 2023-10-01 00:00:00 | 2024-04-30 00:00:00 |           213 |                 1 |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | 2023-11-01 00:00:00 | 2024-05-31 00:00:00 |           213 |                 2 |
| 251338 | SHARKEY-ISSAQUENA COMM HOSPITAL      | CAH                 | 2023-10-01 00:00:00 | 2024-04-30 00:00:00 |           213 |                 1 |
| 670335 | UT HEALTH SAN ANTONIO MULTISPECIALTY | STH                 | 2025-01-31 00:00:00 | 2025-08-31 00:00:00 |           213 |                 1 |
| 050506 | ADVENTIST HEALTH SIERRA VISTA        | STH                 | 2025-06-01 00:00:00 | 2025-12-31 00:00:00 |           214 |                 1 |
| 050633 | ADVENTIST HEALTH TWIN CITIES         | STH                 | 2025-06-01 00:00:00 | 2025-12-31 00:00:00 |           214 |                 1 |
| 430005 | PRAIRIE LAKES HEALTH CARE CENTER     | STH                 | 2025-06-01 00:00:00 | 2025-12-31 00:00:00 |           214 |                 1 |
| 390337 | GEISINGER MEDICAL CENTER MUNCY       | STH                 | 2024-07-01 00:00:00 | 2025-01-31 00:00:00 |           215 |                 1 |
| 281310 | GARDEN COUNTY HEALTH SERVICES        | CAH                 | 2025-07-01 00:00:00 | 2026-01-31 00:00:00 |           215 |                 1 |
| 030196 | PRESCOTT COMMUNITY HOSPITAL          | STH                 | 2025-05-30 00:00:00 | 2025-12-31 00:00:00 |           216 |                 1 |
| 304001 | HAMPSTEAD HOSPITAL                   | PH                  | 2024-07-01 00:00:00 | 2025-02-02 00:00:00 |           217 |                 1 |
| 250786 | SMITH COUNTY EMERGENCY HOSPITAL      | STH                 | 2025-02-26 00:00:00 | 2025-09-30 00:00:00 |           217 |                 1 |
| 670346 | BAYLOR SCOTT & WHITE MEDICAL CENTER  | STH                 | 2025-08-25 00:00:00 | 2026-03-31 00:00:00 |           219 |                 1 |
| 140082 | LOUIS A. WEISS MEMORIAL HOSPITAL     | STH                 | 2025-01-01 00:00:00 | 2025-08-08 00:00:00 |           220 |                 1 |
| 140001 | GRAHAM HOSPITAL ASSOCIATION          | STH                 | 2025-07-01 00:00:00 | 2026-02-08 00:00:00 |           223 |                 1 |
| 490148 | HARBOUR VIEW MEDICAL CENTER LLC      | STH                 | 2025-05-23 00:00:00 | 2025-12-31 00:00:00 |           223 |                 1 |
| 260780 | PEMISCOT COUNTY MEMORIAL HOSPITAL    | STH                 | 2025-05-21 00:00:00 | 2025-12-31 00:00:00 |           225 |                 1 |
| 134018 | STATE HOSPITAL WEST                  | PH                  | 2023-11-17 00:00:00 | 2024-06-30 00:00:00 |           227 |                 2 |
| 104086 | TAMPA BEHAVIORAL HOSPITAL  LLC       | PH                  | 2025-05-19 00:00:00 | 2025-12-31 00:00:00 |           227 |                 1 |
| 110073 | DORMINY MEDICAL CENTER               | STH                 | 2025-08-01 00:00:00 | 2026-03-17 00:00:00 |           229 |                 1 |
| 524047 | ROGERS MEMORIAL HOSPITAL WEST ALLIS  | PH                  | 2025-05-14 00:00:00 | 2025-12-31 00:00:00 |           232 |                 1 |
| 010059 | LAWRENCE MEDICAL CENTER              | STH                 | 2024-10-01 00:00:00 | 2025-05-23 00:00:00 |           235 |                 1 |
| 453096 | AMARILLO REHABILITATION HOSPITAL     | RH                  | 2025-01-01 00:00:00 | 2025-08-28 00:00:00 |           240 |                 1 |
| 271319 | RUBY VALLEY HOSPITAL                 | CAH                 | 2024-11-01 00:00:00 | 2025-06-30 00:00:00 |           242 |                 1 |
| 360175 | CLINTON MEMORIAL HOSPITAL            | STH                 | 2025-01-01 00:00:00 | 2025-08-30 00:00:00 |           242 |                 1 |
| 370006 | INTEGRIS HEALTH PONCA CITY HOSPITAL  | STH                 | 2023-11-01 00:00:00 | 2024-06-30 00:00:00 |           243 |                 2 |
| 220017 | STEWARD CARNEY HOSPITAL  INC         | STH                 | 2024-01-01 00:00:00 | 2024-08-30 00:00:00 |           243 |                 1 |
| 670010 | MAYHILL HOSPITAL                     | STH                 | 2025-01-01 00:00:00 | 2025-08-31 00:00:00 |           243 |                 1 |
| 370002 | INTEGRIS HEALTH WOODWARD HOSPITAL    | STH                 | 2023-11-01 00:00:00 | 2024-06-30 00:00:00 |           243 |                 2 |
| 220098 | NASHOBA VALLEY HOSPITAL              | STH                 | 2024-01-01 00:00:00 | 2024-08-30 00:00:00 |           243 |                 1 |
| 192022 | LIFECARE SPECIALTY HOSPITAL OF N. LA | LTCH                | 2024-06-01 00:00:00 | 2025-01-30 00:00:00 |           244 |                 1 |
| 200019 | SOUTHERN MAINE HEALTH CARE           | STH                 | 2023-10-01 00:00:00 | 2024-05-31 00:00:00 |           244 |                 1 |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | STH                 | 2024-01-01 00:00:00 | 2024-08-31 00:00:00 |           244 |                 1 |
| 014019 | CREEKSIDE HOSPITAL                   | PH                  | 2024-05-01 00:00:00 | 2024-12-31 00:00:00 |           245 |                 1 |
| 370178 | ADAIR COUNTY  HEALTH CENTER          | STH                 | 2025-07-01 00:00:00 | 2026-03-04 00:00:00 |           247 |                 1 |
| 050581 | UCI  HEALTH - LAKEWOOD               | STH                 | 2025-07-01 00:00:00 | 2026-03-06 00:00:00 |           249 |                 1 |
| 064023 | COLORADO WEST PSYCHIATRIC HOSPITAL   | PH                  | 2024-07-01 00:00:00 | 2025-03-09 00:00:00 |           252 |                 1 |
| 200041 | INLAND HOSPITAL                      | STH                 | 2024-10-01 00:00:00 | 2025-06-10 00:00:00 |           253 |                 1 |
| 060133 | ST. FRANCIS HOSPITAL - INTERQUEST    | STH                 | 2023-10-20 00:00:00 | 2024-06-30 00:00:00 |           255 |                 2 |
| 033047 | EXALT HEALTH REHAB SCOTTSDALE        | RH                  | 2024-12-19 00:00:00 | 2025-08-31 00:00:00 |           256 |                 1 |
| 394059 | GEISINGER BEHAVIORAL HEALTH CTR NE   | PH                  | 2023-10-18 00:00:00 | 2024-06-30 00:00:00 |           257 |                 2 |
| 330166 | WESTFIELD MEMORIAL HOSPITAL          | STH                 | 2025-01-01 00:00:00 | 2025-09-16 00:00:00 |           259 |                 1 |
| 454064 | RIVER CREST HOSPITAL                 | PH                  | 2024-01-01 00:00:00 | 2024-09-16 00:00:00 |           260 |                 1 |
| 670112 | CUMBERLAND SURGICAL HOSPITAL         | STH                 | 2024-09-01 00:00:00 | 2025-05-19 00:00:00 |           261 |                 1 |
| 444034 | DELTA SPECIALTY HOSPITAL             | PH                  | 2025-07-14 00:00:00 | 2026-03-31 00:00:00 |           261 |                 1 |
| 130779 | CASCADE MEDICAL CENTER               | STH                 | 2025-01-11 00:00:00 | 2025-09-30 00:00:00 |           263 |                 1 |
| 234047 | KALAMAZOO BEHAVORIAL HEALTH HOSPITAL | PH                  | 2025-04-08 00:00:00 | 2025-12-31 00:00:00 |           268 |                 1 |
| 181334 | KENTUCKY RIVER MEDICAL CENTER        | CAH                 | 2024-12-06 00:00:00 | 2025-08-31 00:00:00 |           269 |                 1 |
| 192012 | RIVERSIDE HOSPITAL-EAST              | LTCH                | 2024-09-01 00:00:00 | 2025-05-29 00:00:00 |           271 |                 1 |
| 400126 | HOSP. METROPOLITANO DE SAN GERMAN    | STH                 | 2025-01-01 00:00:00 | 2025-09-29 00:00:00 |           272 |                 1 |
| 070012 | ROCKVILLE GENERAL HOSPITAL  INC.     | STH                 | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 154057 | OPTIONS BEHAVIORAL HEALTH SYSTEM     | PH                  | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 010089 | WALKER BAPTIST MEDICAL CENTER        | STH                 | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 010101 | CITIZENS BAPTIST MEDICAL CENTER      | STH                 | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 140012 | OSF SAINT KATHARINE MEDICAL CENTER   | STH                 | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 362024 | SELECT SPECIALTY HOSPITAL YOUNGSTOWN | LTCH                | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 010103 | PRINCETON BAPTIST MEDICAL CENTER     | STH                 | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 010128 | JACKSON MEDICAL CENTER               | STH                 | 2024-01-01 00:00:00 | 2024-09-29 00:00:00 |           273 |                 2 |
| 010016 | SHELBY BAPTIST MEDICAL CENTER        | STH                 | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 432003 | REHAB & CRITICAL CARE HOSPITAL OF BL | LTCH                | 2025-02-01 00:00:00 | 2025-10-31 00:00:00 |           273 |                 1 |
| 010139 | BROOKWOOD BAPTIST MEDICAL CENTER     | STH                 | 2025-01-01 00:00:00 | 2025-09-30 00:00:00 |           273 |                 1 |
| 200037 | FRANKLIN MEMORIAL HOSPITAL           | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 1 |
| 060049 | YAMPA VALLEY MEDICAL CENTER          | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 |                 2 |
| 264030 | SIGNATURE PSYCH HOSPITAL             | PH                  | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 |                 3 |
| 673095 | SAN ANTONIO REHABILITATION HOSPITAL  | RH                  | 2024-01-01 00:00:00 | 2024-09-30 00:00:00 |           274 |                 1 |
| 340042 | ONSLOW MEMORIAL HOSPITAL             | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 180009 | KINGS DAUGHTERS MEDICAL CENTER       | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 360361 | KINGS DAUGHTERS MED CENTER OHIO      | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 110781 | TAYLOR REGIONAL HOSPITAL             | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 |                 1 |
| 261311 | MERCY HOSPITAL PERRY COUNTY          | CAH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 |                 2 |
| 451338 | CULBERSON HOSPITAL                   | CAH                 | 2025-04-01 00:00:00 | 2025-12-31 00:00:00 |           275 |                 1 |
| 351308 | NELSON COUNTY HEALTH SYSTEM-HOSPITAL | CAH                 | 2025-07-01 00:00:00 | 2026-04-01 00:00:00 |           275 |                 1 |
| 451340 | SHAMROCK GENERAL HOSPITAL            | CAH                 | 2025-04-01 00:00:00 | 2025-12-31 00:00:00 |           275 |                 1 |
| 103067 | UF HEALTH REHAB HOSP JACKSONVILLE    | RH                  | 2024-10-29 00:00:00 | 2025-07-31 00:00:00 |           276 |                 1 |
| 334068 | CLAXTON HEPBURN MEDICAL CENTER       | PH                  | 2025-03-27 00:00:00 | 2025-12-31 00:00:00 |           280 |                 1 |
| 343028 | PEAK REHABILITATION HOSPITAL         | RH                  | 2025-03-27 00:00:00 | 2025-12-31 00:00:00 |           280 |                 1 |
| 124001 | SUTTER PACIFIC KAHI MOHALA HOSP      | PH                  | 2024-01-01 00:00:00 | 2024-10-07 00:00:00 |           281 |                 1 |
| 530032 | EVANSTON REGIONAL                    | STH                 | 2024-05-01 00:00:00 | 2025-02-06 00:00:00 |           282 |                 1 |
| 670333 | WESTOVER HILLS BAPTIST HOSPITAL      | STH                 | 2024-09-20 00:00:00 | 2025-06-30 00:00:00 |           284 |                 1 |
| 034013 | COLLEGE MEDICAL CENTER PHOENIX LLC   | PH                  | 2025-03-20 00:00:00 | 2025-12-31 00:00:00 |           287 |                 1 |
| 110253 | SOUTH GEORGIA SPECIALTY HOSPITAL     | STH                 | 2024-12-18 00:00:00 | 2025-09-30 00:00:00 |           287 |                 1 |
| 050726 | STANISLAUS SURGICAL                  | STH                 | 2024-01-01 00:00:00 | 2024-10-14 00:00:00 |           288 |                 1 |
| 670342 | METHODIST CYPRESS HOSPITAL           | STH                 | 2025-03-17 00:00:00 | 2025-12-31 00:00:00 |           290 |                 1 |
| 030195 | KAYENTA ALTERNATIVE RURAL HOSPITAL   | STH                 | 2024-12-09 00:00:00 | 2025-09-30 00:00:00 |           296 |                 1 |
| 362025 | SPECIALTY HOSPITAL OF LORAIN         | LTCH                | 2024-01-01 00:00:00 | 2024-10-23 00:00:00 |           297 |                 1 |
| 670340 | METHODIST CELINA MEDICAL CENTER      | STH                 | 2025-04-10 00:00:00 | 2026-01-31 00:00:00 |           297 |                 1 |
| 524038 | BELLIN PSYCHIATRIC CENTER  INC.      | PH                  | 2024-10-01 00:00:00 | 2025-07-25 00:00:00 |           298 |                 1 |
| 530037 | NORTH PLATTE VALLEY MEDICAL CENTER   | STH                 | 2023-10-16 00:00:00 | 2024-08-08 00:00:00 |           298 |                 1 |
| 103065 | ORLANDO REHABILITATION HOSPITAL  LLC | RH                  | 2024-08-03 00:00:00 | 2025-05-31 00:00:00 |           302 |                 1 |
| 363026 | HILLSIDE HOSPITAL                    | RH                  | 2024-01-01 00:00:00 | 2024-10-29 00:00:00 |           303 |                 1 |
| 170006 | MERCY HOSPITAL PITTSBURG             | STH                 | 2024-09-01 00:00:00 | 2025-06-30 00:00:00 |           303 |                 2 |
| 192031 | CORNERSTONE SPECIALTY WEST MONROE    | LTCH                | 2024-09-01 00:00:00 | 2025-06-30 00:00:00 |           303 |                 1 |
| 450200 | WADLEY REGIONAL MEDICAL CENTER       | STH                 | 2024-01-01 00:00:00 | 2024-10-30 00:00:00 |           304 |                 1 |
| 010018 | CALLAHAN EYE FOUNDATION HOSP         | STH                 | 2024-10-01 00:00:00 | 2025-07-31 00:00:00 |           304 |                 1 |
| 100126 | HCA FLORIDA PASADENA HOSPITAL        | STH                 | 2024-10-01 00:00:00 | 2025-07-31 00:00:00 |           304 |                 1 |
| 181332 | FLEMING COUNTY HOSPITAL              | CAH                 | 2024-08-01 00:00:00 | 2025-05-31 00:00:00 |           304 |                 1 |
| 381319 | ST. ANTHONY HOSPITAL                 | CAH                 | 2024-07-01 00:00:00 | 2025-04-30 00:00:00 |           304 |                 1 |
| 442010 | BAPTIST MEM RESTORATIVE CARE HOSP.   | LTCH                | 2024-10-01 00:00:00 | 2025-07-31 00:00:00 |           304 |                 1 |
| 010780 | EAMC-LANIER                          | STH                 | 2024-12-01 00:00:00 | 2025-09-30 00:00:00 |           304 |                 1 |
| 140180 | ST. MARYS HOSPITAL - NAZARETH        | STH                 | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 140174 | MERCY MEDICAL CENTER                 | STH                 | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 100077 | ADVENTHEALTH PORT CHARLOTTE          | STH                 | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 140217 | SAINT JOSEPH HOSPITAL ELGIN          | STH                 | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 142011 | HOLY FAMILY MEDICAL CENTER           | LTCH                | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 140155 | ST. MARYS HOSPITAL - KANKAKEE        | STH                 | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 140080 | SAINT FRANCIS HOSPITAL               | STH                 | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 140117 | RESURRECTION MEDICAL CENTER          | STH                 | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 140007 | ST. JOSEPH MEDICAL CENTER - JOLIET   | STH                 | 2025-03-01 00:00:00 | 2025-12-31 00:00:00 |           306 |                 1 |
| 060030 | MCKEE MEDICAL CENTER                 | STH                 | 2025-01-01 00:00:00 | 2025-11-04 00:00:00 |           308 |                 1 |
| 220126 | STEWARD NORWOOD HOSPITAL             | STH                 | 2024-01-01 00:00:00 | 2024-11-04 00:00:00 |           309 |                 1 |
| 234011 | HENRY FORD BEHAVIORAL HEALTH         | PH                  | 2025-02-23 00:00:00 | 2025-12-31 00:00:00 |           312 |                 2 |
| 201317 | NORTHERN MAINE MEDICAL CENTER        | CAH                 | 2024-11-21 00:00:00 | 2025-09-30 00:00:00 |           314 |                 1 |
| 331307 | CLIFTON-FINE HOSPITAL                | CAH                 | 2024-01-01 00:00:00 | 2024-11-11 00:00:00 |           316 |                 1 |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | 2024-08-19 00:00:00 | 2025-06-30 00:00:00 |           316 |                 1 |
| 010125 | LAKELAND COMMUNITY HOSPITAL          | STH                 | 2025-01-01 00:00:00 | 2025-11-13 00:00:00 |           317 |                 1 |
| 040015 | MENA MEDICAL CENTER                  | STH                 | 2024-01-01 00:00:00 | 2024-11-12 00:00:00 |           317 |                 1 |
| 261340 | MOSAIC MEDICAL CENTER - MARYVILLE    | CAH                 | 2024-08-13 00:00:00 | 2025-06-30 00:00:00 |           322 |                 1 |
| 100364 | ADVENTHEALTH RIVERVIEW               | STH                 | 2024-11-12 00:00:00 | 2025-09-30 00:00:00 |           323 |                 1 |
| 254014 | OCEANS BEHAVIORAL HOSPITAL JACKSON   | PH                  | 2025-02-11 00:00:00 | 2025-12-31 00:00:00 |           324 |                 1 |
| 040153 | SW ARKANSAS REGIONAL MEDICAL CENTER  | STH                 | 2024-09-19 00:00:00 | 2025-08-08 00:00:00 |           324 |                 2 |
| 531319 | EVANSTON REGIONAL                    | CAH                 | 2025-02-07 00:00:00 | 2025-12-31 00:00:00 |           328 |                 1 |
| 230013 | PONTIAC GENERAL HOSPITAL             | STH                 | 2024-01-01 00:00:00 | 2024-11-23 00:00:00 |           328 |                 1 |
| 324015 | NEW MEXICO BEHAVIORAL HEALTHCARE LLC | PH                  | 2025-02-05 00:00:00 | 2025-12-31 00:00:00 |           330 |                 1 |
| 061312 | ESTES PARK MEDICAL CENTER            | CAH                 | 2025-01-01 00:00:00 | 2025-11-30 00:00:00 |           334 |                 1 |
| 050457 | ST. MARYS MEDICAL CENTER             | STH                 | 2024-08-01 00:00:00 | 2025-06-30 00:00:00 |           334 |                 1 |
| 100012 | LEE MEMORIAL HOSPITAL                | STH                 | 2024-11-01 00:00:00 | 2025-09-30 00:00:00 |           334 |                 1 |
| 261323 | CEDAR COUNTY MEMORIAL HOSPITAL       | CAH                 | 2025-02-01 00:00:00 | 2025-12-31 00:00:00 |           334 |                 1 |
| 100220 | GULF COAST MEDICAL CENTER            | STH                 | 2024-11-01 00:00:00 | 2025-09-30 00:00:00 |           334 |                 1 |
| 100244 | CAPE CORAL HOSPITAL                  | STH                 | 2024-11-01 00:00:00 | 2025-09-30 00:00:00 |           334 |                 1 |
| 032004 | CORNERSTONE SPECIALTY TUCSON         | LTCH                | 2024-09-01 00:00:00 | 2025-07-31 00:00:00 |           334 |                 1 |
| 450827 | KELL WEST REGIONAL HOSPITAL          | STH                 | 2025-01-01 00:00:00 | 2025-12-01 00:00:00 |           335 |                 1 |
| 150195 | UCHICAGO MEDICINE NORTHWEST INDIANA  | STH                 | 2024-07-31 00:00:00 | 2025-06-30 00:00:00 |           335 |                 1 |
| 454029 | ASCENSION SETON SHOAL CREEK          | PH                  | 2024-07-01 00:00:00 | 2025-05-31 00:00:00 |           335 |                 1 |
| 440035 | TENNOVA HEALTHCARE CLARKSVILLE       | STH                 | 2023-10-01 00:00:00 | 2024-08-31 00:00:00 |           336 |                 2 |
| 010055 | FLOWERS HOSPITAL                     | STH                 | 2023-10-01 00:00:00 | 2024-08-31 00:00:00 |           336 |                 2 |
| 100107 | HCA FL LEHIGH HOSPITAL               | STH                 | 2025-02-27 00:00:00 | 2026-01-31 00:00:00 |           339 |                 2 |
| 092003 | BRIDGEPOINT CC HOSP- NATIONAL HARBOR | LTCH                | 2025-01-01 00:00:00 | 2025-12-08 00:00:00 |           342 |                 1 |
| 092002 | SPECIALTY HOSPITAL CAPITOL HILL      | LTCH                | 2025-01-01 00:00:00 | 2025-12-08 00:00:00 |           342 |                 1 |
| 192007 | BRIDGEPOINT CONTINUING CARE HOSPITAL | LTCH                | 2025-01-01 00:00:00 | 2025-12-08 00:00:00 |           342 |                 1 |
| 100217 | SEBASTIAN RIVER MEDICAL CENTER       | STH                 | 2024-10-23 00:00:00 | 2025-09-30 00:00:00 |           343 |                 1 |
| 100291 | ORLANDO HEALTH MELBOURNE HOSPITAL    | STH                 | 2024-10-23 00:00:00 | 2025-09-30 00:00:00 |           343 |                 1 |
| 010120 | MONROE COUNTY HOSPITAL               | STH                 | 2024-10-01 00:00:00 | 2025-09-12 00:00:00 |           347 |                 1 |
| 743028 | EXALT HEALTH REHAB CONROE            | RH                  | 2024-09-17 00:00:00 | 2025-08-31 00:00:00 |           349 |                 1 |
| 230055 | DICKINSON COUNTY HEALTHCARE SYSTEM   | STH                 | 2025-01-01 00:00:00 | 2025-12-16 00:00:00 |           350 |                 1 |
| 183029 | SOUTHERN KENTUCKY REHAB HOSPITAL     | RH                  | 2025-01-01 00:00:00 | 2025-12-16 00:00:00 |           350 |                 1 |
| 423037 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | 2024-10-15 00:00:00 | 2025-09-30 00:00:00 |           351 |                 1 |
| 040153 | WADLEY MEDICAL CENTER AT HOPE        | STH                 | 2023-10-01 00:00:00 | 2024-09-18 00:00:00 |           354 |                 2 |
| 172004 | HIGHCREST HOSPITAL AT OVERLAND PARK  | LTCH                | 2024-08-25 00:00:00 | 2025-08-31 00:00:00 |           372 |                 1 |
| 363049 | MERCY HEALTH REHABILITATION          | RH                  | 2024-12-20 00:00:00 | 2025-12-31 00:00:00 |           377 |                 1 |
| 100365 | NORTH WALTON DOCTORS HOSPITAL        | STH                 | 2024-12-18 00:00:00 | 2025-12-31 00:00:00 |           379 |                 1 |
| 290062 | WEST HENDERSON HOSPITAL              | STH                 | 2024-12-17 00:00:00 | 2025-12-31 00:00:00 |           380 |                 1 |
| 364068 | HUBER HEIGHTS HOLDINGS LLC           | PH                  | 2023-12-13 00:00:00 | 2024-12-31 00:00:00 |           385 |                 1 |
| 400005 | EASTERN HEALTH LLC                   | STH                 | 2023-12-13 00:00:00 | 2024-12-31 00:00:00 |           385 |                 1 |
| 373025 | SSM HEALTH REHAB HOSP-OKLAHOMA CITY  | RH                  | 2024-12-10 00:00:00 | 2025-12-31 00:00:00 |           387 |                 1 |
| 743031 | HORIZON MEDICAL CENTER MCKINNEY      | RH                  | 2024-12-10 00:00:00 | 2025-12-31 00:00:00 |           387 |                 1 |
| 040072 | BHMC- STUTTGART                      | STH                 | 2025-01-01 00:00:00 | 2026-01-25 00:00:00 |           390 |                 1 |
| 370097 | SOUTHWESTERN MEDICAL CENTER          | STH                 | 2024-11-01 00:00:00 | 2025-11-30 00:00:00 |           395 |                 1 |
| 370112 | SEQUOYAH COUNTY CITY OF SALLISAW HOS | STH                 | 2024-04-01 00:00:00 | 2025-04-30 00:00:00 |           395 |                 1 |
| 260176 | ST. LUKES DES PERES HOSPITAL         | STH                 | 2024-07-01 00:00:00 | 2025-07-30 00:00:00 |           395 |                 1 |
| 150193 | FRANCISCAN HEALTH ORTHOPEDIC CARMEL  | STH                 | 2025-01-01 00:00:00 | 2026-01-31 00:00:00 |           396 |                 1 |
| 490017 | MARYVIEW HOSPITAL LLC DBA BON SECOUR | STH                 | 2024-12-01 00:00:00 | 2025-12-31 00:00:00 |           396 |                 1 |
| 490059 | BON SECOURS ST MARYS HOSPITAL OF RIC | STH                 | 2024-12-01 00:00:00 | 2025-12-31 00:00:00 |           396 |                 1 |
| 400128 | HOSPITAL METRO HATO REY  INC.        | STH                 | 2024-01-01 00:00:00 | 2025-01-30 00:00:00 |           396 |                 1 |
| 490136 | BON SECOURS ST FRANCIS MEDICAL CENTE | STH                 | 2024-12-01 00:00:00 | 2025-12-31 00:00:00 |           396 |                 1 |
| 342017 | ASHEVILLE SPECIALTY HOSPITAL  LLC    | LTCH                | 2023-10-01 00:00:00 | 2024-10-30 00:00:00 |           396 |                 1 |
| 490069 | BON SECOURS MEMORIAL REGIONAL MEDICA | STH                 | 2024-12-01 00:00:00 | 2025-12-31 00:00:00 |           396 |                 1 |
| 490041 | MARY IMMACULATE HOSPITAL LLC DBA MAR | STH                 | 2024-12-01 00:00:00 | 2025-12-31 00:00:00 |           396 |                 1 |
| 420023 | ST. FRANCIS HOSPITAL INC             | STH                 | 2024-12-01 00:00:00 | 2025-12-31 00:00:00 |           396 |                 1 |
| 490094 | BON SECOURS RICHMOND COMMUNITY HOSPI | STH                 | 2024-12-01 00:00:00 | 2025-12-31 00:00:00 |           396 |                 1 |
| 491308 | CHESAPEAKE HOSPITAL LLC DBA RAPPAHAN | CAH                 | 2024-12-01 00:00:00 | 2025-12-31 00:00:00 |           396 |                 1 |
| 450518 | THE MEDICAL CTR OF SOUTHEAST TEXAS   | STH                 | 2024-10-30 00:00:00 | 2025-11-30 00:00:00 |           397 |                 1 |
| 113037 | REHABILITATION HOSPITAL OF ATLANTA   | RH                  | 2024-06-28 00:00:00 | 2025-07-31 00:00:00 |           399 |                 1 |
| 040783 | DEWITT HOSPITAL & NURSING HOME  INC  | STH                 | 2024-05-27 00:00:00 | 2025-06-30 00:00:00 |           400 |                 1 |
| 450143 | ASCENSION SETON SMITHVILLE           | STH                 | 2024-07-01 00:00:00 | 2025-08-10 00:00:00 |           406 |                 1 |
| 370246 | CARRUS LAKESIDE HOSPITAL             | STH                 | 2025-01-01 00:00:00 | 2026-02-14 00:00:00 |           410 |                 1 |
| 413026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | 2024-08-13 00:00:00 | 2025-09-30 00:00:00 |           414 |                 1 |
| 041334 | MENA MEDICAL CENTER                  | CAH                 | 2024-11-13 00:00:00 | 2025-12-31 00:00:00 |           414 |                 1 |
| 113038 | REHABILITATION HOSPITAL OF ATHENS    | RH                  | 2025-04-09 00:00:00 | 2026-05-31 00:00:00 |           418 |                 1 |
| 183033 | BAPTIST HEALTH REHABILITATION HOSPIT | RH                  | 2024-07-10 00:00:00 | 2025-08-31 00:00:00 |           418 |                 1 |
| 040067 | MAGNOLIA REGIONAL HEALTH SYSTEM  INC | STH                 | 2024-10-01 00:00:00 | 2025-11-24 00:00:00 |           420 |                 1 |
| 060096 | VAIL VALLEY MEDICAL CENTER           | STH                 | 2024-11-01 00:00:00 | 2025-12-31 00:00:00 |           426 |                 1 |
| 190160 | GLENWOOD REGIONAL MEDICAL CENTER     | STH                 | 2024-10-30 00:00:00 | 2025-12-31 00:00:00 |           428 |                 1 |
| 501311 | EAST ADAMS RURAL HOSPITAL            | CAH                 | 2025-01-01 00:00:00 | 2026-03-05 00:00:00 |           429 |                 1 |
| 453321 | DRISCOLL CHLDRN HOSP RIO GRANDE VALL | CH                  | 2024-06-20 00:00:00 | 2025-08-31 00:00:00 |           438 |                 1 |
| 531317 | NORTH PLATTE VALLEY MEDICAL CENTER   | CAH                 | 2024-08-09 00:00:00 | 2025-10-31 00:00:00 |           449 |                 1 |
| 743030 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  | 2024-11-25 00:00:00 | 2026-02-28 00:00:00 |           461 |                 1 |

## Hospitals with more than one report (188)



|    ccn | hospital_name                        | ccn_facility_type   | fy_begin            | fy_end              |   period_days | is_latest_for_ccn   |
|-------:|:-------------------------------------|:--------------------|:--------------------|:--------------------|--------------:|:--------------------|
| 010055 | FLOWERS HOSPITAL                     | STH                 | 2023-10-01 00:00:00 | 2024-08-31 00:00:00 |           336 | False               |
| 010055 | FLOWERS HOSPITAL                     | STH                 | 2024-09-01 00:00:00 | 2025-08-31 00:00:00 |           365 | True                |
| 010128 | JACKSON MEDICAL CENTER               | STH                 | 2024-01-01 00:00:00 | 2024-09-29 00:00:00 |           273 | False               |
| 010128 | JACKSON MEDICAL CENTER               | STH                 | 2024-09-30 00:00:00 | 2025-09-30 00:00:00 |           366 | True                |
| 030037 | HONORHEALTH TEMPE MEDICAL CENTER     | STH                 | 2024-10-03 00:00:00 | 2024-12-31 00:00:00 |            90 | False               |
| 030037 | HONORHEALTH TEMPE MEDICAL CENTER     | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 030121 | HONORHEALTH MOUNTAIN VISTA MED CTR   | STH                 | 2024-10-03 00:00:00 | 2024-12-31 00:00:00 |            90 | False               |
| 030121 | HONORHEALTH FOUR PEAKS MED CTR       | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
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
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | 2024-03-27 00:00:00 | 2024-06-30 00:00:00 |            96 | False               |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | STH                 | 2024-07-01 00:00:00 | 2025-03-31 00:00:00 |           274 | True                |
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
| 100019 | HOLMES REGL MEDICAL CENTER           | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 100019 | HOLMES REGL MEDICAL CENTER           | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 100029 | NORTH SHORE MEDICAL CENTER AND FMC   | STH                 | 2024-10-30 00:00:00 | 2024-12-31 00:00:00 |            63 | False               |
| 100029 | NORTH SHORE MEDICAL CENTER AND FMC   | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 100053 | HIALEAH HOSPITAL                     | STH                 | 2024-10-30 00:00:00 | 2024-12-31 00:00:00 |            63 | False               |
| 100053 | HIALEAH HOSPITAL                     | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 100107 | LEHIGH REGIONAL                      | STH                 | 2025-01-01 00:00:00 | 2025-02-26 00:00:00 |            57 | False               |
| 100107 | HCA FL LEHIGH HOSPITAL               | STH                 | 2025-02-27 00:00:00 | 2026-01-31 00:00:00 |           339 | True                |
| 100177 | CAPE CANAVERAL HOSPITAL INC          | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 100177 | CAPE CANAVERAL HOSPITAL INC          | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 100183 | CORAL GABLES HOSPITAL                | STH                 | 2024-10-30 00:00:00 | 2024-12-31 00:00:00 |            63 | False               |
| 100183 | CORAL GABLES HOSPITAL                | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 100187 | PALMETTO GENERAL HOSPITAL            | STH                 | 2024-10-30 00:00:00 | 2024-12-31 00:00:00 |            63 | False               |
| 100187 | PALMETTO GENERAL HOSPITAL            | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 100315 | VIERA HOSPITAL INC                   | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 100315 | VIERA HOSPITAL INC                   | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 100316 | PALM BAY HOSPITAL                    | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 100316 | PALM BAY HOSPITAL                    | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | 2023-11-01 00:00:00 | 2024-05-31 00:00:00 |           213 | False               |
| 101314 | DOCTORS MEMORIAL                     | CAH                 | 2024-06-01 00:00:00 | 2025-05-31 00:00:00 |           365 | True                |
| 104063 | THE WILLOUGH AT NAPLES               | PH                  | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 | False               |
| 104063 | AXIOM BEHAVIORAL HEALTH AT NAPLES    | PH                  | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 | True                |
| 134018 | STATE HOSPITAL WEST                  | PH                  | 2023-11-17 00:00:00 | 2024-06-30 00:00:00 |           227 | False               |
| 134018 | STATE HOSPITAL WEST                  | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 150072 | MEMORIAL HOSPITAL LOGANSPORT         | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 | False               |
| 150072 | PARKVIEW LOGANSPORT                  | STH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 | True                |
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
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | 2024-04-01 00:00:00 | 2024-06-30 00:00:00 |            91 | False               |
| 182011 | ARH ADVANCED CARE - KENTUCKY RIVER   | LTCH                | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 210002 | UNIVERSITY OF MARYLAND MED SYS       | STH                 | 2024-02-01 00:00:00 | 2024-06-30 00:00:00 |           151 | False               |
| 210002 | UNIVERSITY OF MARYLAND MED SYS       | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 214022 | UPPER CHESAPEAKE BEHAVIORAL HEALTH   | PH                  | 2024-03-21 00:00:00 | 2024-06-30 00:00:00 |           102 | False               |
| 214022 | UPPER CHESAPEAKE BEHAVIORAL HEALTH   | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 234011 | KINGSWOOD HOSPITAL                   | PH                  | 2025-01-01 00:00:00 | 2025-02-22 00:00:00 |            53 | False               |
| 234011 | HENRY FORD BEHAVIORAL HEALTH         | PH                  | 2025-02-23 00:00:00 | 2025-12-31 00:00:00 |           312 | True                |
| 240047 | ST. LUKES HOSPITAL OF DULUTH         | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 240047 | ST. LUKES HOSPITAL OF DULUTH         | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 241308 | ASPIRUS LAKE VIEW HOSPITAL           | CAH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 241308 | ASPIRUS LAKE VIEW HOSPITAL           | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 250017 | TRACE REGIONAL HOSPITAL              | STH                 | 2024-01-22 00:00:00 | 2024-06-30 00:00:00 |           161 | False               |
| 250017 | PROGRESSIVE HEALTH GROUP OF HOUSTON  | STH                 | 2024-07-01 00:00:00 | 2024-08-18 00:00:00 |            49 | True                |
| 250038 | MADISON RIVER OAKS MEDICAL CENTER    | STH                 | 2025-01-01 00:00:00 | 2025-04-30 00:00:00 |           120 | False               |
| 250038 | UMMC-MADISON                         | STH                 | 2025-05-01 00:00:00 | 2025-06-30 00:00:00 |            61 | True                |
| 250174 | ALLIANCE HEALTHCARE SYSTEM           | STH                 | 2024-10-15 00:00:00 | 2024-12-31 00:00:00 |            78 | False               |
| 250174 | PROGRESSIVE HEALTH OF HOLLY SPRINGS  | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 261311 | MERCY HOSPITAL PERRY COUNTY          | CAH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 | False               |
| 261311 | MERCY HOSPITAL PERRY COUNTY          | CAH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 300034 | CATHOLIC MEDICAL CENTER              | STH                 | 2024-10-01 00:00:00 | 2025-01-31 00:00:00 |           123 | False               |
| 300034 | CATHOLIC MEDICAL CENTER              | STH                 | 2025-02-01 00:00:00 | 2026-01-31 00:00:00 |           365 | True                |
| 314027 | MOUNTAINVIEW BEHAVIORAL HOSPITAL     | PH                  | 2024-10-15 00:00:00 | 2024-12-31 00:00:00 |            78 | False               |
| 314027 | MOUNTAINVIEW BEHAVIORAL HOSPITAL     | PH                  | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 330060 | CARTHAGE AREA HOSPITAL               | STH                 | 2024-10-23 00:00:00 | 2024-12-31 00:00:00 |            70 | False               |
| 330060 | CARTHAGE AREA HOSPITAL               | STH                 | 2025-01-01 00:00:00 | 2025-06-22 00:00:00 |           173 | True                |
| 330799 | CLIFTON-FINE HEALTHCARE CORPORATION  | STH                 | 2024-11-12 00:00:00 | 2024-12-31 00:00:00 |            50 | False               |
| 330799 | CLIFTON-FINE HOSPITAL                | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 340028 | CAPE FEAR VALLEY MEDICAL CENTER      | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 340028 | CAPE FEAR VALLEY MEDICAL CENTER      | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 340042 | ONSLOW MEMORIAL HOSPITAL             | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 | False               |
| 340042 | ONSLOW MEMORIAL HOSPITAL             | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 340070 | ALAMANCE REGIONAL MEDICAL CENTER     | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 340070 | ALAMANCE REGIONAL MEDICAL CENTER     | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 340071 | HARNETT HEALTH SYSTEM                | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 340071 | HARNETT HEALTH SYSTEM                | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 340084 | ATRIUM HEALTH ANSON                  | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 | False               |
| 340084 | ATRIUM HEALTH ANSON                  | STH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 | True                |
| 340091 | THE MOSES H. CONE MEMORIAL HOSPITAL  | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 340091 | THE MOSES H. CONE MEMORIAL HOSPITAL  | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 340119 | ATRIUM HEALTH STANLY                 | STH                 | 2025-01-01 00:00:00 | 2025-06-30 00:00:00 |           181 | False               |
| 340119 | ATRIUM HEALTH STANLY                 | STH                 | 2025-07-01 00:00:00 | 2025-12-31 00:00:00 |           184 | True                |
| 340129 | LAKE NORMAN REGIONAL MEDICAL CENTER  | STH                 | 2024-10-01 00:00:00 | 2025-03-31 00:00:00 |           182 | False               |
| 340129 | DUKE HEALTH LAKE NORMAN HOSPITAL     | STH                 | 2025-04-01 00:00:00 | 2025-06-30 00:00:00 |            91 | True                |
| 340188 | CAPE FEAR VALLEY HOKE HOSPITAL       | STH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 340188 | CAPE FEAR VALLEY HOKE HOSPITAL       | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 341315 | BLADEN COUNTY HOSPITAL               | CAH                 | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 341315 | BLADEN COUNTY HOSPITAL               | CAH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                | 2024-10-01 00:00:00 | 2024-12-31 00:00:00 |            92 | False               |
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 344032 | TRIANGLE SPRINGS                     | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 344032 | TRIANGLE SPRINGS                     | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 360071 | VAN WERT COUNTY HOSPITAL             | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 360071 | VAN WERT COUNTY HOSPITAL             | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 360203 | SOUTHEASTERN OHIO REG MED CTR        | STH                 | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 360203 | SOUTHEASTERN OHIO REG MED CTR        | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 360361 | KINGS DAUGHTERS MED CENTER OHIO      | STH                 | 2023-10-01 00:00:00 | 2024-06-30 00:00:00 |           274 | False               |
| 360361 | KINGS DAUGHTERS MED CENTER OHIO      | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 363048 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | 2024-12-18 00:00:00 | 2025-03-31 00:00:00 |           104 | False               |
| 363048 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  | 2025-04-01 00:00:00 | 2026-03-31 00:00:00 |           365 | True                |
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
| 370247 | EHC ARDMORE LLC                      | STH                 | 2024-10-18 00:00:00 | 2024-12-31 00:00:00 |            75 | False               |
| 370247 | EHC ARDMORE LLC                      | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 374025 | OAKWOOD SPRINGS                      | PH                  | 2024-01-01 00:00:00 | 2024-06-30 00:00:00 |           182 | False               |
| 374025 | OAKWOOD SPRINGS                      | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 394059 | GEISINGER BEHAVIORAL HEALTH CTR NE   | PH                  | 2023-10-18 00:00:00 | 2024-06-30 00:00:00 |           257 | False               |
| 394059 | GEISINGER BEHAVIORAL HEALTH CTR NE   | PH                  | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 440035 | TENNOVA HEALTHCARE CLARKSVILLE       | STH                 | 2023-10-01 00:00:00 | 2024-08-31 00:00:00 |           336 | False               |
| 440035 | TENNOVA HEALTHCARE CLARKSVILLE       | STH                 | 2024-09-01 00:00:00 | 2025-08-31 00:00:00 |           365 | True                |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | 2024-03-11 00:00:00 | 2024-06-30 00:00:00 |           112 | False               |
| 450508 | NACOGDOCHES MEMORIAL HOSP            | STH                 | 2024-07-01 00:00:00 | 2025-06-30 00:00:00 |           365 | True                |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | 2024-10-17 00:00:00 | 2024-12-31 00:00:00 |            76 | False               |
| 450653 | SCENIC MOUNTAIN MEDICAL CENTER       | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | 2024-10-17 00:00:00 | 2024-12-31 00:00:00 |            76 | False               |
| 450661 | ODESSA REGIONAL HOSPITAL             | STH                 | 2025-01-01 00:00:00 | 2025-12-31 00:00:00 |           365 | True                |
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

## No match in Hospital General Information (888)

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
| 033046 | CLEARSKY REHABILIATION HOSPITAL OF A | RH                  |
| 033047 | EXALT HEALTH REHAB SCOTTSDALE        | RH                  |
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
| 103062 | PAM HEALTH REHAB HOSPITAL OF VENICE  | RH                  |
| 103063 | REUNION REHABILITATION HOSPITAL JACK | RH                  |
| 103064 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103065 | ORLANDO REHABILITATION HOSPITAL  LLC | RH                  |
| 103066 | NORTH FLORIDA REHABILITATION HOSPITA | RH                  |
| 103067 | UF HEALTH REHAB HOSP JACKSONVILLE    | RH                  |
| 103069 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 103070 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 104086 | TAMPA BEHAVIORAL HOSPITAL  LLC       | PH                  |
| 110135 | TAYLOR REGIONAL HOSPITAL             | STH                 |
| 110253 | SOUTH GEORGIA SPECIALTY HOSPITAL     | STH                 |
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
| 113030 | REHABILITATION HOSPITAL OF AUGUSTA   | RH                  |
| 113031 | EMORY REHABILITATION HOSPITAL        | RH                  |
| 113032 | REHABILITATION HOSPITAL OF NEWNAN    | RH                  |
| 113033 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 113034 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 113035 | REHABILITATION HOSPITAL OF HENRY     | RH                  |
| 113036 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 113037 | REHABILITATION HOSPITAL OF ATLANTA   | RH                  |
| 113038 | REHABILITATION HOSPITAL OF ATHENS    | RH                  |
| 113039 | NORTHEAST GEORGIA REHABILITATION     | RH                  |
| 122001 | LEAHI HOSPITAL                       | LTCH                |
| 123025 | REHABILITATION HOSPITAL OF THE PACIF | RH                  |
| 124001 | SUTTER PACIFIC KAHI MOHALA HOSP      | PH                  |
| 131308 | CASCADE MEDICAL CENTER               | CAH                 |
| 132001 | NORTHERN IDAHO ADVANCED CARE HOSPITA | LTCH                |
| 132002 | VIBRA HOSPITAL OF BOISE              | LTCH                |
| 133027 | REHABILITATION HOSPITAL OF THE NORTH | RH                  |
| 133028 | SAINT ALPHONSUS REGIONAL REHABILITAT | RH                  |
| 134018 | STATE HOSPITAL WEST                  | PH                  |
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
| 142015 | RUSH SPECIALTY HOSPITAL LLC          | LTCH                |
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
| 192004 | BATON ROUGE SPECIALTY HOSPITAL       | LTCH                |
| 192006 | CORNERSTONE POST ACUTE CARE OF BOSSI | LTCH                |
| 192007 | BRIDGEPOINT CONTINUING CARE HOSPITAL | LTCH                |
| 192011 | PAM SPECIALTY HOSPITAL OF SHREVEPORT | LTCH                |
| 192012 | RIVERSIDE HOSPITAL-EAST              | LTCH                |
| 192013 | SAGE SPECIALTY HOSPITAL OF LAKE CHAR | LTCH                |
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
| 194122 | GBC BEHAVIORAL HEALTH                | PH                  |
| 200019 | SOUTHERN MAINE HEALTH CARE           | STH                 |
| 200037 | FRANKLIN MEMORIAL HOSPITAL           | STH                 |
| 200041 | INLAND HOSPITAL                      | STH                 |
| 200052 | NORTHERN MAINE MEDICAL CENTER        | STH                 |
| 203025 | NEW ENGLAND REHABILITATION HOSPITAL  | RH                  |
| 212002 | WESTERN MARYLAND HOSPITAL CENTER     | LTCH                |
| 212003 | DEERS HEAD CENTER                    | LTCH                |
| 213028 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 213029 | ADVENTIST REHAB. HOSPT. OF MD        | RH                  |
| 213030 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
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
| 260780 | PEMISCOT COUNTY MEMORIAL HOSPITAL    | STH                 |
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
| 324015 | NEW MEXICO BEHAVIORAL HEALTHCARE LLC | PH                  |
| 330008 | WYOMING COUNTY COMMUNITY HOSPITAL    | STH                 |
| 330060 | CARTHAGE AREA HOSPITAL               | STH                 |
| 330060 | CARTHAGE AREA HOSPITAL               | STH                 |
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
| 342014 | HIGHSMITH RAINEY MEMORIAL HOSPITAL   | LTCH                |
| 342015 | CAROLINAS CONTINUECARE PINEVILLE     | LTCH                |
| 342017 | ASHEVILLE SPECIALTY HOSPITAL  LLC    | LTCH                |
| 342018 | SSH - DURHAM                         | LTCH                |
| 342020 | SSH -GREENSBORO                      | LTCH                |
| 343025 | CAREPARTNERS REHAB HOSPITAL          | RH                  |
| 343026 | CAROLINAS REHABILITATION             | RH                  |
| 343027 | NOVANT HEALTH REHABILITATION HOSPITA | RH                  |
| 343028 | PEAK REHABILITATION HOSPITAL         | RH                  |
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
| 362024 | SELECT SPECIALTY HOSPITAL YOUNGSTOWN | LTCH                |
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
| 363048 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  |
| 363048 | CLEARSKY REHABILITATION HOSPITAL OF  | RH                  |
| 363049 | MERCY HEALTH REHABILITATION          | RH                  |
| 364038 | BELMONT PINES                        | PH                  |
| 364067 | BLUESTONE CHILD AND ADOLESCENT PSYCH | PH                  |
| 364068 | HUBER HEIGHTS HOLDINGS LLC           | PH                  |
| 364069 | HICKORY BEHAVIORAL CENTER AT CAMBRID | PH                  |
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
| 373025 | SSM HEALTH REHAB HOSP-OKLAHOMA CITY  | RH                  |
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
| 403028 | VARMED                               | RH                  |
| 412001 | ELEANOR SLATER HOSPITAL              | LTCH                |
| 413025 | REHABILITATION HOSPITAL OF RHODE ISL | RH                  |
| 413026 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 420117 | MEDICAL UNIVERSITY HOSPITAL AUTHORIT | STH                 |
| 422004 | SPARTANBURG HOSPITAL FOR RESTORATIVE | LTCH                |
| 422005 | CHARLESTON-AMG SPECIALTY HOSPITAL IN | LTCH                |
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
| 423037 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 424013 | WILLIAM J MCCORD TREATMENT FACILITY  | PH                  |
| 424015 | MIDLANDS BEHAVIORAL HEALTH HOSPITAL  | PH                  |
| 429801 | PH TRANSPLANT CENTER                 | TC                  |
| 430099 | REHAB & CRITICAL CARE HOSPITAL OF BL | STH                 |
| 431317 | LANDMANN-JUNGMAN MEMORIAL HOSPITAL   | CAH                 |
| 432002 | SSH - SIOUX FALLS  INC               | LTCH                |
| 432003 | REHAB & CRITICAL CARE HOSPITAL OF BL | LTCH                |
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
| 444034 | DELTA SPECIALTY HOSPITAL             | PH                  |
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
| 452060 | TEXAS SPECIALTY HOSPITAL             | LTCH                |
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
| 452111 | THE HEART HOSPITAL CORINTH           | LTCH                |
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
| 454029 | ASCENSION SETON SHOAL CREEK          | PH                  |
| 454064 | RIVER CREST HOSPITAL                 | PH                  |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  |
| 454130 | WELLBRIDGE HEALTHCARE GREATER DALLAS | PH                  |
| 454134 | HAVEN BEHAVIORAL HOSPITAL OF FRISCO  | PH                  |
| 460049 | THE ORTHOPEDIC SPECIALTY HOSPITAL    | STH                 |
| 462003 | WESTERN PEAKS SPECIALTY HOSPITAL     | LTCH                |
| 462004 | SALT LAKE SPECIALTY HOSPITAL         | LTCH                |
| 462005 | UTAH VALLEY SPECIALTY HOSPITAL       | LTCH                |
| 463025 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 463027 | NORTHERN UTAH REHABILITATION HOSPITA | RH                  |
| 464007 | BENCHMARK BEHAVIORAL HEALTH SYSTEM I | PH                  |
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
| 670330 | AMARILLO NORTH TEXAS EMERGENCY CENTE | STH                 |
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
| 743030 | ENCOMPASS HEALTH REHABILITATION HOSP | RH                  |
| 743031 | HORIZON MEDICAL CENTER MCKINNEY      | RH                  |

## Ownership records (1)

From CMS's Hospital All Owners and Hospital Enrollments files. Any size of stake counts here; Phase 2 applies the majority test, to find system hospitals their home office did not place. Hospitals report their own owners, and some report none.

|   hospitals |   whose legal entity is behind another hospital too |   with an owner that is behind another hospital too |
|------------:|----------------------------------------------------:|----------------------------------------------------:|
|        6104 |                                                3448 |                                                3577 |

## Medicare numbers that have ended (7)

From CMS's Provider of Services file, by status code: 00 active; 01 merger or closure; 02-04 left voluntarily; 05-06 removed by CMS; 07 status change, usually to a new number. Phase 2 uses these to drop double counts and connect earlier years, and Phase 4 to give closed hospitals no match.

| status_code     |   hospitals |   names_another_number |
|:----------------|------------:|-----------------------:|
| 00              |        5897 |                    926 |
| 01              |         110 |                     30 |
| 04              |           2 |                      0 |
| 05              |           4 |                      0 |
| 06              |           1 |                      0 |
| 07              |          85 |                     71 |
| not in the file |           5 |                      0 |

## Every year loaded (4)

A CMS file holds the reports whose fiscal year begins in that federal fiscal year (October to September). Every file is read the same way. Phase 2 judges each hospital on its newest usable report.

|   file_year |   reports |   hospitals |   only_in_raw_hcris |   matched_hcris |   same_version |
|------------:|----------:|------------:|--------------------:|----------------:|---------------:|
|        2022 |      6069 |        6004 |                   0 |            6069 |           5720 |
|        2023 |      6109 |        6046 |                   0 |            6109 |           5146 |
|        2024 |      6114 |        6030 |                   6 |            6113 |           4345 |
|        2025 |      3805 |        3771 |                3805 |            3805 |           3805 |

## Other income by kind, every facility type (4)

Billions of dollars, from Worksheet G-3 lines 6 to 24, sorted by the rules in config.yaml (`metrics.other_income_labels`). The last column counts reports whose lines do not add up to the total on line 25, including reports with no HCRIS record.

|   file_year |   operating |   government |   non_operating |   total |   not_itemised |
|------------:|------------:|-------------:|----------------:|--------:|---------------:|
|        2022 |        93.8 |         17.6 |            15.7 |   127.1 |              0 |
|        2023 |       103.9 |         20.1 |            40.5 |   164.5 |              0 |
|        2024 |       123.4 |         21.6 |            45.3 |   190.3 |              1 |
|        2025 |        85.3 |         12.9 |            28.6 |   126.7 |              0 |

## Other expenses by kind, every facility type (4)

Billions of dollars, from Worksheet G-3 line 27, sorted by label (`metrics.other_expense_labels`). The last column counts reports whose lines do not add up to the total on line 28.

|   file_year |   operating |   non_operating |   total |   not_itemised |
|------------:|------------:|----------------:|--------:|---------------:|
|        2022 |         6.1 |             6.1 |    12.1 |              0 |
|        2023 |         5.6 |             0.7 |     6.3 |              0 |
|        2024 |         7.8 |             1.3 |     9.1 |              0 |
|        2025 |         4.2 |            -0   |     4.1 |              0 |
