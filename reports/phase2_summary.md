# Phase 2 metrics summary

4444 hospitals in scope in 51 states (incl. DC); 2749 are in a multi-hospital system.

## Coverage and spread

|                        |   hospitals with a value |             min |             25% |          50% |          75% |            max |
|:-----------------------|-------------------------:|----------------:|----------------:|-------------:|-------------:|---------------:|
| operating_margin       |                     4371 |   -37.993       |    -0.046       |  0.03        |  0.113       |    0.856       |
| ebida                  |                     3836 |    -3.86625e+09 |     1.41647e+06 |  8.98664e+06 |  3.63594e+07 |    2.20268e+09 |
| days_cash_on_hand      |                     4234 | -3801.83        |     0.067       | 13.592       | 71.826       | 3438.61        |
| avg_age_of_plant       |                     4105 |   -47.352       |     7.536       | 12.454       | 18.604       |    9.3267e+06  |
| debt_to_capitalization |                     3692 |     0           |     0           |  0.022       |  0.286       |   87.684       |
| existing_debt_service  |                     3826 |     0           | 20573.4         |  1.00438e+06 |  4.99906e+06 |    1.31072e+09 |
| medicaid_share_days    |                     3947 |     0           |     0.019       |  0.045       |  0.092       |    0.999       |
| medicare_share_days    |                     4372 |     0.001       |     0.206       |  0.282       |  0.406       |    1           |

## What counts as operating revenue

Other income is sorted line by line from Worksheet G-3 (see `metrics.other_income_labels` in config.yaml). What counts affects operating margin only.

| income                      |   $ billions |   hospitals reporting any | in operating revenue   |
|:----------------------------|-------------:|--------------------------:|:-----------------------|
| net patient revenue         |       1392   |                      4373 | yes                    |
| other income: operating     |        113.1 |                      4329 | yes                    |
| other income: government    |         19.4 |                       964 | no                     |
| other income: non-operating |         41.2 |                      3503 | no                     |

## Where interest expense came from

| interest source   |   hospitals |
|:------------------|------------:|
| booked            |        2197 |
| estimated         |         841 |
| assumed zero      |         834 |
| missing           |         572 |

Estimated interest = long-term debt x 4.29%, the median of booked interest / long-term debt across 1,484 hospitals.

## Where loan principal came from

| principal source        |   hospitals |   $ billions a year |
|:------------------------|------------:|--------------------:|
| reported                |        2219 |               16    |
| none                    |         918 |                0    |
| estimated from debt     |         661 |                1.74 |
| estimated from interest |         469 |                1.14 |
| missing                 |         177 |                0    |

Reported = short-term notes and loans. Where they are zero, principal is estimated as a share of long-term debt (or of booked interest / the estimated interest rate, if there is no usable debt figure): 3.15%, the median yearly fall in long-term debt across 1,249 comparisons.

## Health systems (home office on Worksheet S-2)

Membership is counted over every in-scope hospital nationwide. Independents include hospitals whose home office is only their own holding company. Largest 40 systems; 352 smaller systems with 1583 hospitals are not listed.

| system                         |   hospitals |   debt_service_zero |   interest_estimated |   interest_missing |
|:-------------------------------|------------:|--------------------:|---------------------:|-------------------:|
| (independent)                  |        1695 |                 185 |                  269 |                 97 |
| HCA Healthcare                 |         152 |                   0 |                   35 |                102 |
| LIFEPOINT HEALTH               |          63 |                   0 |                   12 |                 40 |
| Community Health Systems       |          56 |                   0 |                   55 |                  1 |
| TENET HEALTHCARE CORPORATION   |          45 |                   2 |                    2 |                  2 |
| ADVENTHEALTH                   |          41 |                   0 |                   15 |                  1 |
| PROVIDENCE HEALTH SERVICES     |          40 |                   1 |                   27 |                 12 |
| Prime Healthcare               |          39 |                  31 |                    0 |                  6 |
| COMMONSPIRIT HEALTH FKA CHI    |          38 |                  11 |                   10 |                  3 |
| KAISER FOUNDATION HOSPITALS    |          36 |                   1 |                    0 |                 35 |
| TRINITY HEALTH                 |          35 |                   5 |                   11 |                  7 |
| DIGNITY HEALTH                 |          34 |                   0 |                    1 |                  0 |
| Mercy                          |          32 |                  26 |                    3 |                  1 |
| UNIVERSAL HEALTH SERVICES INC  |          28 |                   1 |                    8 |                 13 |
| BANNER HEALTH                  |          28 |                   6 |                   17 |                  1 |
| INTERMOUNTAIN HEALTHCARE INC   |          27 |                   1 |                    0 |                  0 |
| AHS MANAGEMENT COMPANY INC     |          25 |                  25 |                    0 |                  0 |
| SSM Health                     |          24 |                   3 |                    4 |                  5 |
| BON SECOURS MERCY HEALTH       |          23 |                  21 |                    2 |                  0 |
| SUTTER HEALTH                  |          23 |                   1 |                    1 |                  6 |
| SANFORD                        |          22 |                  10 |                    1 |                  3 |
| STEWARD HEALTH CARE SYSTEM LLC |          22 |                   6 |                    4 |                  2 |
| ADVENTIST HEALTH               |          21 |                   0 |                    1 |                  0 |
| ADVOCATE HEALTH CARE           |          20 |                   8 |                    3 |                  9 |
| UPMC                           |          20 |                   5 |                   12 |                  3 |
| BJC HealthCare                 |          19 |                   6 |                    0 |                  0 |
| MERCY HEALTH NETWORK INC       |          19 |                   2 |                    3 |                  0 |
| BAYLOR SCOTT WHITE HEALTH      |          19 |                   9 |                    5 |                  5 |
| BAPTIST MEM HEALTH CARE CORP   |          18 |                   7 |                    7 |                  4 |
| COREWELL HEALTH                |          18 |                   7 |                    0 |                 11 |
| CHRISTUS HEALTH                |          18 |                   5 |                    5 |                  6 |
| CATHOLIC HEALTH INITIATIVES    |          17 |                   3 |                    4 |                  4 |
| CMHA D B A ATRIUM HEALTH       |          17 |                  12 |                    0 |                  2 |
| BALLAD HEALTH                  |          17 |                   2 |                    2 |                  0 |
| PIEDMONT HEALTHCARE INC        |          17 |                   4 |                    2 |                  0 |
| WVUHS                          |          17 |                   0 |                   16 |                  0 |
| COMMONSPIRIT MOUNTAIN REGION   |          16 |                   1 |                    8 |                  1 |
| CLEVELAND CLINIC               |          16 |                   4 |                    6 |                  1 |
| OSF HEALTHCARE SYSTEM          |          15 |                  15 |                    0 |                  0 |
| ASPIRUS INC                    |          15 |                   2 |                    7 |                  1 |
| SURGERY CENTER HOLDINGS INC    |          14 |                   0 |                    4 |                  0 |

## Systems to check: hospitals filed under more than one chain number

Expected where an alias merges regional home offices (for example Mercy). Elsewhere it can mean a shared name is grouping unrelated hospitals, or a chain number was mistyped.

| system_name                          |   hospitals | chain_numbers                                                                          |   chain_count | home_office_names                                                                                       |
|:-------------------------------------|------------:|:---------------------------------------------------------------------------------------|--------------:|:--------------------------------------------------------------------------------------------------------|
| HCA Healthcare                       |         152 | (none), 44H070                                                                         |             2 | HCA | HCA INC | HCA HEALTHCARE                                                                          |
| LIFEPOINT HEALTH                     |          63 | 44H097, HB0616                                                                         |             2 | LIFEPOINT HEALTH | LIFEPOINT HOSPITALS | LIFEPOINT HEALTH INC                                           |
| ADVENTHEALTH                         |          41 | 108013, HF8013                                                                         |             2 | ADVENTHEALTH | ADVENTIST HEALTH SYSTEM | ADVENTIST HEALTH SYSTEMS                                       |
| PROVIDENCE HEALTH SERVICES           |          40 | (none), HB0456                                                                         |             2 | PROVIDENCE HEALTH SERVICES | PROVIDENCE HEALTH AND SERVICES | PROVIDENCE HEALTH SYSTEM WASHINGT         |
| KAISER FOUNDATION HOSPITALS          |          36 | (none), HB0532                                                                         |             2 | KAISER FOUNDATION HOSPITALS | KAISER FOUNDATIONS HOSPITALS                                              |
| TRINITY HEALTH                       |          35 | 902022, 902049, HB1432, HB2396                                                         |             4 | TRINITY HEALTH | TRINITY HEALTH CORPORATION | TRINITY HEALTH HOME OFFICE                                |
| DIGNITY HEALTH                       |          34 | 051199, 951199, HB1184                                                                 |             3 | DIGNITY HEALTH                                                                                          |
| Mercy                                |          32 | (none), 269018, 269034, 269037, 37H009, HB0285, HB0719, HB0845, HB0858, HB1812, HB1815 |            11 | MERCY HEALTH OKLAHOMA COMMUNITIES | MERCY HEALTH EAST COMMUNITIES | MERCY HOSPITAL FORT SMITH           |
| BANNER HEALTH                        |          28 | (none), H56900                                                                         |             2 | BANNER HEALTH | BANNER HEALTH SYSTEM | NAME BANNER HEALTH                                               |
| SSM Health                           |          24 | (none), 269020, HB0982, HB1798, HB2404                                                 |             5 | SSM HEALTH CARE OKLAHOMA | SSM HEALTH CARE CORPORATION | SSM HEALTH                                     |
| SANFORD                              |          22 | (none), HB0667                                                                         |             2 | SANFORD                                                                                                 |
| UPMC                                 |          20 | (none), H00067, H00164, HB0164                                                         |             4 | UPMC | UPMC HEALTH SYSTEM | UNIVERSITY OF PITTBURGH MEDICAL CENT                                        |
| BAYLOR SCOTT WHITE HEALTH            |          19 | (none), H09963                                                                         |             2 | BAYLOR SCOTT WHITE HEALTH | BAYLOR SCOTT AND WHITE HEALTHCARE | BAYLOR SCOTT WHITE                      |
| BJC HealthCare                       |          19 | 269038, HB1804, HB1816                                                                 |             3 | BJC HEALTH SYSTEM | BJC HEALTHCARE | SAINT LUKES HEALTH SYSTEM                                          |
| CHRISTUS HEALTH                      |          18 | (none), H09452                                                                         |             2 | CHRISTUS HEALTH                                                                                         |
| BAPTIST MEM HEALTH CARE CORP         |          18 | (none), 44H026                                                                         |             2 | BAPTIST MEM HEALTH CARE CORP | BAPTIST MEMORIAL HEALTH CARE CORP | BAPTIST MEMORIAL HEALTH CARE CORPORA |
| COREWELL HEALTH                      |          18 | (none), HB1353, HB1434, HB1438                                                         |             4 | COREWELL HEALTH | SPECTRUM HEALTH SYSTEM | COREWELL HEALTH SYSTEM                                       |
| PIEDMONT HEALTHCARE INC              |          17 | (none), HB0138                                                                         |             2 | PIEDMONT HEALTHCARE INC | PIEDMONT HEALTHCARE                                                           |
| OSF HEALTHCARE SYSTEM                |          15 | 149006, HB1728                                                                         |             2 | OSF HEALTHCARE SYSTEM                                                                                   |
| TEXAS HEALTH RESOURCES               |          14 | 459333, H09933                                                                         |             2 | TEXAS HEALTH RESOURCES | CHRISTUS TMF HEALTH SYSTEM | NAME TEXAS HEALTH RESOURCES                       |
| DEACONESS HEALTH SYSTEM              |          13 | (none), HB0778                                                                         |             2 | DEACONESS HEALTH SYSTEM                                                                                 |
| BAPTIST HEALTH                       |          13 | HB0280, HB1916                                                                         |             2 | BAPTIST HEALTH                                                                                          |
| HOSPITAL SISTERS HEALTH SYSTEM       |          13 | (none), 14H005                                                                         |             2 | HOSPITAL SISTERS HEALTH SYSTEM | HOSPITAL SISTERS HEALTH SYSTEMS                                        |
| UNIVERSITY OF COLORADO HEALTH        |          12 | (none), HB0670                                                                         |             2 | UNIVERSITY OF COLORADO HEALTH                                                                           |
| AVERA MCKENNAN HOSPITAL              |          12 | (none), 43H001                                                                         |             2 | AVERA MCKENNAN HOSPITAL                                                                                 |
| NORTHWELL HEALTHCARE INC             |          12 | (none), HB2348                                                                         |             2 | NORTHWELL HEALTHCARE INC | NORTHWELL HEALTH                                                             |
| KINDRED HEALTHCARE OPERATING LLC     |          11 | 44H017, HB1754                                                                         |             2 | KINDRED HEALTHCARE OPERATING LLC | KINDRED HEALTHCARE OPER LLC                                          |
| MARSHFIELD CLINIC HEALTH SYSTEM      |          11 | (none), HB0813                                                                         |             2 | MARSHFIELD CLINIC HEALTH SYSTEM | MARSHFILED CLINIC HEALTH SYSTEM                                       |
| RWJBARNABAS HEALTH                   |          11 | (none), H53560                                                                         |             2 | RWJBARNABAS HEALTH                                                                                      |
| ST JOSEPH HEALTH SYSTEM              |          10 | H09484, HB0533                                                                         |             2 | ST JOSEPH HEALTH SYSTEM | ST JOSEPH HEALTH | PROVIDENCE HEALTH SERVICES                                 |
| PARKVIEW HEALTH SYSTEM INC           |          10 | (none), 15H032                                                                         |             2 | PARKVIEW HEALTH SYSTEM INC                                                                              |
| BAYCARE HEALTH SYSTEM                |          10 | H08170, HF8170                                                                         |             2 | BAYCARE HEALTH SYSTEM                                                                                   |
| UNIVERSITY HOSPITALS HEALTH SYSTEM   |          10 | (none), HB0405                                                                         |             2 | UNIVERSITY HOSPITALS HEALTH SYSTEM | UNIVERSITY HOSPITAL HEALTH SYSTEM | UNIVERSITY HOSPITALS           |
| ST LUKES HEALTH SYSTEM               |           9 | HB0664, HB0754                                                                         |             2 | ST LUKES HEALTH SYSTEM | ST LUKES HEALTH SYSTEM INC                                                     |
| PEACEHEALTH                          |           9 | (none), HB0438                                                                         |             2 | PEACEHEALTH                                                                                             |
| CENTRACARE HEALTH SYSTEM             |           9 | HB0496, HB4096                                                                         |             2 | CENTRACARE HEALTH SYSTEM | CENTRACARE HEALTH SYSTEMS | CENTRACARE HEALTH                                |
| HENRY FORD HEALTH SYSTEM             |           9 | HB1354, HF1354                                                                         |             2 | HENRY FORD HEALTH SYSTEM                                                                                |
| ROCHESTER REGIONAL HEALTH            |           9 | (none), HB0946                                                                         |             2 | ROCHESTER REGIONAL HEALTH                                                                               |
| BAPTIST HEALTHCARE SYSTEM            |           8 | (none), 189901, 18H001                                                                 |             3 | BAPTIST HEALTHCARE SYSTEM                                                                               |
| CENTRAL IOWA HOSPITAL CORPORATION    |           8 | (none), H48280                                                                         |             2 | CENTRAL IOWA HOSPITAL CORPORATION | CIHS | CENTRAL IOWA HOSPITAL CORPORTION                             |
| WELLSTAR HEALTH SYSTEM               |           8 | (none), H09908                                                                         |             2 | WELLSTAR HEALTH SYSTEM | WELLSTAR HEALTH SYSTEM INC                                                     |
| HACKENSACK MERIDIAN HEALTH INC       |           8 | H53670, HB5367                                                                         |             2 | HACKENSACK MERIDIAN HEALTH INC | HACKENSACK MERIDIAN HEALTH | HACKENSACK MERIDAN HEALTH INC             |
| MULTICARE HEALTH SYSTEM              |           8 | HB0016, HB0355                                                                         |             2 | MULTICARE HEALTH SYSTEM | ST THOMAS HEALTH SERVICE                                                      |
| NORTHWESTERN MEMORIAL HEALTHCARE     |           7 | (none), HB0640                                                                         |             2 | NORTHWESTERN MEMORIAL HEALTHCARE | NORTHWESTERN HEALTH | NORTHWESTERN MEMORIAL HEALTHCARE AND           |
| PENN HIGHLANDS HEALTHCARE INC        |           7 | (none), HB0674                                                                         |             2 | PENN HIGHLANDS HEALTHCARE INC                                                                           |
| NORTH MS HEALTH SERVICES             |           7 | (none), H02930                                                                         |             2 | NORTH MS HEALTH SERVICES | NORTH MISSISSIPPI HEALTH SERVICES                                            |
| HAWAII HEALTH SYSTEMS CORP           |           7 | 952005, HB1242                                                                         |             2 | HAWAII HEALTH SYSTEMS CORP | NAME HAWAII HEALTH SYSTEMS CORPORA | HAWAII HEALTH SYSTEMS CORPORATION     |
| AVERA HEALTH                         |           7 | (none), H15762                                                                         |             2 | AVERA HEALTH                                                                                            |
| BILLINGS CLINIC HOME OFFICE          |           7 | (none), HB0827                                                                         |             2 | BILLINGS CLINIC HOME OFFICE | BILLINGS CLINIC                                                           |
| KETTERING MEDICAL ADMIN SUPPORT      |           7 | 36H147, HB0416                                                                         |             2 | KETTERING MEDICAL ADMIN SUPPORT | KETTERING HEALTH NETWORK                                              |
| HARTFORD HEALTHCARE                  |           7 | HB0947, HB9047                                                                         |             2 | HARTFORD HEALTHCARE                                                                                     |
| METHODIST HOSPITALS OF DALLAS        |           6 | (none), H09968                                                                         |             2 | METHODIST HOSPITALS OF DALLAS | METHODIST HOSPITAL OF DALLAS                                            |
| VALLEY HEALTH                        |           6 | 941004, HB1508                                                                         |             2 | VALLEY HEALTH                                                                                           |
| BRYAN HEALTH                         |           6 | 280003, HB0203                                                                         |             2 | BRYAN HEALTH                                                                                            |
| FRANCISCAN ALLIANCE                  |           6 | (none), 15H014                                                                         |             2 | FRANCISCAN ALLIANCE | FRANCISCAN ALLIANCE INC AND AFFLI | FRANCISCAN ALLIANCE INC AND AFFILI            |
| MAINEHEALTH                          |           6 | (none), HB0090                                                                         |             2 | MAINEHEALTH | MAINE HEALTH                                                                              |
| JOHNS HOPKINS HEALTH SYSTEM          |           5 | (none), H37260                                                                         |             2 | JOHNS HOPKINS HEALTH SYSTEM | JOHNS HOPKINS HEALTH SYSYTEM REG FIN                                      |
| LAFAYETTE GENERAL HOME OFFICE        |           5 | (none), HB0100                                                                         |             2 | LAFAYETTE GENERAL HOME OFFICE                                                                           |
| SAMARITAN HEALTH SERVICES            |           5 | (none), HB0452                                                                         |             2 | SAMARITAN HEALTH SERVICES                                                                               |
| SOUTHERN ILLINOIS HEALTHCARE         |           5 | (none), 14H124                                                                         |             2 | SOUTHERN ILLINOIS HEALTHCARE                                                                            |
| YALE NEW HAVEN HEALTH SERVICES CORP  |           5 | (none), HB0948                                                                         |             2 | YALE NEW HAVEN HEALTH SERVICES CORP                                                                     |
| UNIVERSITY OF VERMONT HEALTH NETWORK |           5 | (none), HB0680                                                                         |             2 | UNIVERSITY OF VERMONT HEALTH NETWORK | UVM HEALTH NETWORK                                               |
| COMMONSPIRIT HEALTH                  |           4 | (none), HB2317                                                                         |             2 | COMMONSPIRIT HEALTH                                                                                     |
| ASCENSION ST VINCENTS HEALTH CARE    |           4 | H08035, HF8035                                                                         |             2 | ASCENSION ST VINCENTS HEALTH CARE | ST VINCENTS HEALTH CARE | ST VINCENTS HEALTH SYSTEM                 |
| SCRIPPS HEALTH                       |           4 | 951111, HB1104                                                                         |             2 | SCRIPPS HEALTH                                                                                          |
| ST LUKES HEALTHCARE                  |           4 | (none), H58570                                                                         |             2 | ST LUKES HEALTHCARE | NAME NAME ST LUKES HEALTHCARE                                                     |
| VIA CHRISTI HEALTH                   |           4 | 178006, H08006                                                                         |             2 | VIA CHRISTI HEALTH | SISTS OF MERCY HEALTH SYSTEM                                                       |
| UNIVERSITY OF KANSAS HEALTH SYSTEM   |           4 | (none), HB0861                                                                         |             2 | UNIVERSITY OF KANSAS HEALTH SYSTEM | UNIVERSITY OF KANASAS HEALTH SYSTEM                                |
| KPC HEALTHCARE INC                   |           4 | (none), 559033                                                                         |             2 | KPC HEALTHCARE INC | KPC HEALTHCARE LLC                                                                 |
| PENN STATE HEALTH                    |           4 | H80829, HB0829                                                                         |             2 | PENN STATE HEALTH                                                                                       |
| MONONGALIA HEALTH SYSTEM             |           4 | (none), HB1529                                                                         |             2 | MONONGALIA HEALTH SYSTEM                                                                                |
| MAYO CLINIC                          |           4 | HB0480, HB0847                                                                         |             2 | MAYO CLINIC | MAYO CLINIC ROCHESTER | MAYO FOUNDATION                                                   |
| BEACON HEALTH SYSTEM                 |           4 | 15H013, HB0683                                                                         |             2 | BEACON HEALTH SYSTEM                                                                                    |
| BAYSTATE ADMINISTRATIVE SERVICES     |           4 | (none), H41190                                                                         |             2 | BAYSTATE ADMINISTRATIVE SERVICES                                                                        |
| USC HEALTH SYSTEM                    |           4 | (none), HB0993                                                                         |             2 | USC HEALTH SYSTEM | USC HEALTH SYSTEMS                                                                  |
| BRADEN HEALTH INC                    |           3 | (none), HB2520                                                                         |             2 | BRADEN HEALTH INC                                                                                       |
| UNITY HEALTH                         |           3 | (none), HB2507                                                                         |             2 | UNITY HEALTH                                                                                            |
| CHI HEALTH                           |           3 | (none), HB1835                                                                         |             2 | CHI HEALTH                                                                                              |
| EPHRAIM MCDOWELL HEALTH INC          |           3 | (none), 18H029                                                                         |             2 | EPHRAIM MCDOWELL HEALTH INC | EPHRIAM MCDOWELL HEALTH INC                                               |
| CENTRA HEALTH                        |           3 | 942014, HB1536                                                                         |             2 | CENTRA HEALTH | CENTRA HEALTH INC                                                                       |
| ST PETERS HEALTH PARTNERS            |           3 | HB0673, HB0763                                                                         |             2 | ST PETERS HEALTH PARTNERS                                                                               |
| RENOWN HEALTH                        |           3 | (none), 299003                                                                         |             2 | RENOWN HEALTH                                                                                           |
| ST CHARLES HEALTH SYSTEM             |           3 | H09041, HB0454                                                                         |             2 | ST CHARLES HEALTH SYSTEM                                                                                |
| LCMC HEALTH                          |           3 | (none), HB0745                                                                         |             2 | LCMC HEALTH                                                                                             |
| TOWER HEALTH                         |           3 | 390044, HB2297                                                                         |             2 | TOWER HEALTH                                                                                            |
| ASCENSION HEALTH                     |           2 | (none), 269008                                                                         |             2 | ASCENSION HEALTH                                                                                        |
| CAREPOINT HEALTH MANAGEMENT          |           2 | (none), HB0794                                                                         |             2 | CAREPOINT HEALTH MANAGEMENT                                                                             |
| COGNIZANT MANAGEMENT SOLUTIONS LLC   |           2 | (none), HB2585                                                                         |             2 | COGNIZANT MANAGEMENT SOLUTIONS LLC                                                                      |
| COMMUNITY MEMORIAL HEALTH SYSTEM     |           2 | (none), HB0556                                                                         |             2 | COMMUNITY MEMORIAL HEALTH SYSTEM                                                                        |
| Citizens Memorial Healthcare         |           2 | (none), HB0874                                                                         |             2 | CITIZENS MEMORIAL HOSPITAL DISTRICT                                                                     |
| INTERHEALTH                          |           2 | (none), 559003                                                                         |             2 | INTERHEALTH                                                                                             |
| GRAND COLUMBIA HEALTH ALLIANCE       |           2 | (none), HB2509                                                                         |             2 | GRAND COLUMBIA HEALTH ALLIANCE                                                                          |
| MEADVILLE MEDICAL CENTER             |           2 | (none), HB0786                                                                         |             2 | MEADVILLE MEDICAL CENTER                                                                                |
| SALEM HEALTH                         |           2 | (none), HB0575                                                                         |             2 | SALEM HEALTH                                                                                            |
| REGIONAL WEST HEALTH SERVICES        |           2 | (none), HB0931                                                                         |             2 | REGIONAL WEST HEALTH SERVICES                                                                           |
| WAYNE MEMORIAL HEALTH SYSTEM INC     |           2 | (none), HB2620                                                                         |             2 | WAYNE MEMORIAL HEALTH SYSTEM INC                                                                        |

## Hospitals that filed the same balance sheet

Several large balance sheet figures agree, apart from rounding (see `metrics.shared_balance_sheet_is_missing` in config.yaml), so the figures cover all of them. Every line where any of them reports an amount is treated as missing, and the hospitals count as one system. Excluded facility types are compared too (PH psychiatric, CH children's, LTCH long-term care, RH rehabilitation); sharing with one of those alone does not make a hospital a system member.

| system_name                             |   hospitals | names                                                                                                                                                                                                                                          | also_filed_by_excluded_hospital          | system_known_only_from_this   |
|:----------------------------------------|------------:|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------|:------------------------------|
| ADVOCATE HEALTH CARE                    |           6 | ADVOCATE CHRIST HOSPITAL (IL); ADVOCATE GOOD SAMARITAN HOSPITAL (IL); ADVOCATE LUTHERAN GENERAL HOSPITAL (IL); ADVOCATE NORTH SIDE HEALTH NETWORK (IL); ADVOCATE SOUTHLAND HEALTH NETWORK (IL); CONDELL MEDICAL CENTER (IL)                    |                                          | no                            |
| ALAMEDA HEALTH SYSTEM                   |           2 | ALAMEDA HEALTH SYSTEM (CA); ALAMEDA HOSPITAL (CA)                                                                                                                                                                                              |                                          | no                            |
| ARKANSAS HEART HOSPITAL group           |           2 | ARKANSAS HEART HOSPITAL (AR); ENCORE MEDICAL CENTER (AR)                                                                                                                                                                                       |                                          | yes                           |
| ASCENSION MICHIGAN HOME OFFICE          |           1 | ASCENSION BORGESS HOSPITAL (MI)                                                                                                                                                                                                                | BORGESS-PIPP HEALTH CENTER (LTCH)        | no                            |
| BAYHEALTH MEDICAL CENTER INC            |           2 | BAYHEALTH HOSPITAL  KENT CAMPUS (DE); BAYHEALTH HOSPITAL  SUSSEX CAMPUS (DE)                                                                                                                                                                   |                                          | no                            |
| BJC HealthCare                          |           2 | PARKLAND HEALTH CENTER - FARMINGTON (MO); PARKLAND HLTH CTR - BONNE TERRE (MO)                                                                                                                                                                 |                                          | no                            |
| GENERAL HEALTH SYSTEM                   |           2 | BATON ROUGE GENERAL (LA); THE GENERAL (LA)                                                                                                                                                                                                     |                                          | no                            |
| GREATER HUDSON VALLEY HEALTH SYSTEM     |           2 | GARNET HEALTH MEDICAL CENTER - CATSK (NY); GARNET HEALTH MEDICAL CENTER - CATSK (NY)                                                                                                                                                           |                                          | no                            |
| HACKENSACK MERIDIAN HEALTH INC          |           5 | BAYSHORE MEDICAL CENTER (NJ); HMH -OCEAN UNIVERSITY MEDICAL CENTER (NJ); JERSEY SHORE UNIVERSITY MED CTR (NJ); JFK UNIVERSITY MEDICAL CENTER (NJ); RIVERVIEW MEDICAL CENTER (NJ)                                                               |                                          | no                            |
| HEALTHALLIANCE-CLINTON group            |           2 | HARRINGTON MEMORIAL HOSPITAL (MA); HEALTHALLIANCE-CLINTON (MA)                                                                                                                                                                                 |                                          | yes                           |
| HENRY FORD HEALTH SYSTEM                |           2 | HENRY FORD HOSPITAL (MI); HENRY FORD WEST BLOOMFIELD HOSPITAL (MI)                                                                                                                                                                             |                                          | no                            |
| INSPIRA MEDICAL CENTER VINELAND group   |           2 | INSPIRA MEDICAL CENTER MULLICA HILL (NJ); INSPIRA MEDICAL CENTER VINELAND (NJ)                                                                                                                                                                 |                                          | yes                           |
| MARSHFIELD CLINIC HEALTH SYSTEM         |           6 | MARSHFIELD MEDICAL CENTER (WI); MARSHFIELD MEDICAL CENTER - RIVER RE (WI); MARSHFIELD MEDICAL CENTER WESTON (WI); MARSHFIELD MEDICAL CENTER-EAU CLAIRE (WI); MARSHFIELD MEDICAL CENTER-LADYSMITH (WI); MARSHFIELD MEDICAL CENTER-MINOCQUA (WI) |                                          | no                            |
| MAUI HEALTH SYSTEM A KAISER FOUNDATI    |           3 | KULA HOSPITAL (HI); LANAI COMMUNITY HOSPITAL (HI); MAUI MEMORIAL MEDICAL CENTER (HI)                                                                                                                                                           |                                          | no                            |
| MERCY HOME OFFICE                       |           2 | MERCY HEALTH SYSTEM CORPORATION (WI); MERCY WALWORTH HOSPITAL (WI)                                                                                                                                                                             |                                          | no                            |
| NORTHEAST MONTANA HEALTH SERVICES group |           2 | NORTHEAST MONTANA HEALTH SERVICES (MT); NORTHEAST MONTANA HEALTHCARE-POPLAR (MT)                                                                                                                                                               |                                          | yes                           |
| SOUTH GEORGIA MEDICAL CENTER group      |           3 | SGMC  LANIER CAMPUS (GA); SGMC BERRIEN CAMPUS (GA); SOUTH GEORGIA MEDICAL CENTER (GA)                                                                                                                                                          |                                          | yes                           |
| SUTTER HEALTH                           |           3 | CALIFORNIA PACIFIC MEDICAL CENTER (CA); CPMC - MISSION BERNAL CAMPUS (CA); CPMC-R.K. DAVIES MEDICAL CENTER (CA)                                                                                                                                |                                          | no                            |
| SUTTER HEALTH                           |           2 | ALTA BATES MEDICAL CENTER (CA); SUMMIT MEDICAL CENTER (CA)                                                                                                                                                                                     |                                          | no                            |
| SUTTER HEALTH                           |           2 | MILLS PENINSULA MEDICAL CENTER (CA); SUTTER MATERNITY & SURGERY CENTER (CA)                                                                                                                                                                    |                                          | no                            |
| SUTTER HEALTH                           |           1 | SUTTER MEDICAL CENTER - SACRAMENTO (CA)                                                                                                                                                                                                        | SUTTER CENTER FOR PSYCHIATRY (PH)        | no                            |
| TRINITY REGIONAL HEALTH SYSTEM          |           2 | TRINITY BETTENDORF (IA); TRINITY ROCK ISLAND (IL)                                                                                                                                                                                              |                                          | no                            |
| UMMS                                    |           1 | UPPER CHESAPEAKE MEDICAL CENTER (MD)                                                                                                                                                                                                           | UPPER CHESAPEAKE BEHAVIORAL HEALTH (PH)  | no                            |
| UNIVERSITY HOSPITALS HEALTH SYSTEM      |           1 | UH CLEVELAND MEDICAL CENTER (OH)                                                                                                                                                                                                               | RAINBOW BABIES & CHILDRENS HOSPITAL (CH) | no                            |
| WAKE COUNTY HOSPITAL SYSTEM             |           2 | WAKE MED CARY HOSPITAL (NC); WAKEMED RALEIGH CAMPUS (NC)                                                                                                                                                                                       |                                          | no                            |

## By state

| state   |   hospitals |   system_members |   interest assumed zero |   interest booked |   interest estimated |   interest missing |
|:--------|------------:|-----------------:|------------------------:|------------------:|---------------------:|-------------------:|
| AK      |          21 |               14 |                       5 |                 5 |                    4 |                  7 |
| AL      |          85 |               41 |                      11 |                48 |                   17 |                  9 |
| AR      |          75 |               41 |                      14 |                46 |                    9 |                  6 |
| AZ      |          79 |               59 |                      11 |                28 |                   27 |                 13 |
| CA      |         316 |              216 |                      48 |               149 |                   59 |                 60 |
| CO      |          83 |               47 |                       1 |                50 |                   25 |                  7 |
| CT      |          27 |               19 |                       2 |                13 |                    5 |                  7 |
| DC      |           6 |                4 |                       4 |                 1 |                    0 |                  1 |
| DE      |           6 |                3 |                       0 |                 5 |                    1 |                  0 |
| FL      |         181 |              145 |                      17 |                64 |                   43 |                 57 |
| GA      |         127 |               63 |                      22 |                74 |                   21 |                 10 |
| HI      |          20 |               18 |                       7 |                 8 |                    3 |                  2 |
| IA      |         112 |               76 |                      20 |                76 |                   12 |                  4 |
| ID      |          43 |               21 |                       8 |                32 |                    2 |                  1 |
| IL      |         170 |              100 |                      46 |                78 |                   30 |                 16 |
| IN      |         114 |               81 |                      28 |                41 |                   38 |                  7 |
| KS      |         130 |               41 |                      23 |                69 |                   26 |                 12 |
| KY      |          88 |               62 |                      37 |                24 |                   13 |                 14 |
| LA      |         110 |               43 |                      16 |                69 |                   16 |                  9 |
| MA      |          60 |               42 |                       4 |                44 |                    6 |                  6 |
| MD      |          43 |               32 |                       0 |                13 |                   22 |                  8 |
| ME      |          33 |               18 |                       1 |                24 |                    5 |                  3 |
| MI      |         127 |               98 |                      25 |                66 |                   16 |                 20 |
| MN      |         123 |               80 |                      18 |                70 |                   22 |                 13 |
| MO      |          99 |               59 |                      20 |                54 |                   16 |                  9 |
| MS      |          93 |               41 |                      11 |                41 |                   30 |                 11 |
| MT      |          61 |               25 |                       6 |                44 |                    5 |                  6 |
| NC      |         100 |               78 |                      29 |                38 |                   20 |                 13 |
| ND      |          44 |               22 |                       3 |                29 |                    4 |                  8 |
| NE      |          88 |               32 |                      12 |                59 |                   13 |                  4 |
| NH      |          26 |               21 |                       1 |                18 |                    4 |                  3 |
| NJ      |          61 |               38 |                       8 |                42 |                    9 |                  2 |
| NM      |          40 |               25 |                      12 |                13 |                    6 |                  9 |
| NV      |          35 |               24 |                       5 |                12 |                    7 |                 11 |
| NY      |         153 |               71 |                      17 |                99 |                   26 |                 11 |
| OH      |         149 |               98 |                      49 |                55 |                   26 |                 19 |
| OK      |         117 |               73 |                      35 |                65 |                    8 |                  9 |
| OR      |          57 |               40 |                       4 |                31 |                    9 |                 13 |
| PA      |         149 |              103 |                      27 |                56 |                   53 |                 13 |
| RI      |          10 |                9 |                       3 |                 6 |                    1 |                  0 |
| SC      |          53 |               42 |                      14 |                16 |                    7 |                 16 |
| SD      |          58 |               31 |                      13 |                31 |                    6 |                  8 |
| TN      |          93 |               79 |                      22 |                37 |                   23 |                 11 |
| TX      |         366 |              209 |                     100 |               152 |                   60 |                 54 |
| UT      |          45 |               33 |                       2 |                28 |                    5 |                 10 |
| VA      |          72 |               56 |                      22 |                14 |                   22 |                 14 |
| VT      |          14 |                5 |                       0 |                11 |                    3 |                  0 |
| WA      |          86 |               39 |                      12 |                53 |                   15 |                  6 |
| WI      |         123 |               91 |                      31 |                52 |                   24 |                 16 |
| WV      |          46 |               33 |                       6 |                22 |                   16 |                  2 |
| WY      |          27 |                8 |                       2 |                22 |                    1 |                  2 |

## Flags

| flag                                                                                          |   hospitals |
|:----------------------------------------------------------------------------------------------|------------:|
| non-operating income capped at its 3-year average in headroom                                 |        1830 |
| values taken from newer HCRIS version                                                         |        1529 |
| interest not reported                                                                         |        1368 |
| interest estimated from long-term debt (median reported rate)                                 |         841 |
| interest assumed zero (none reported, no debt on balance sheet)                               |         834 |
| loan principal estimated from long-term debt (none reported)                                  |         661 |
| interest missing (headroom cannot be calculated)                                              |         572 |
| negative net assets                                                                           |         533 |
| loan principal estimated from booked interest (no usable debt figure)                         |         469 |
| negative cash                                                                                 |         379 |
| long-term debt unusable (negative component)                                                  |         212 |
| no balance sheet                                                                              |         113 |
| partial year scaled to 12 months                                                              |         110 |
| non-operating income not capped (fewer than 3 years)                                          |          61 |
| balance sheet is shared with other hospitals, treated as missing                              |          60 |
| no patient days reported                                                                      |          51 |
| interest negative, unusable                                                                   |          45 |
| short-term notes negative, unusable                                                           |          32 |
| net patient revenue zero or negative as filed, treated as missing (stress test cannot be run) |           6 |
| other income not itemised (left out of operating revenue)                                     |           1 |

## Multi-year figures (for HUD Section 242's 3-year test)

Each earlier CMS file is cleaned by the same rules as the latest. A year is usable when both its operating margin and its debt service coverage can be calculated. These figures feed only the HUD/bank rung, the cap on non-operating income (last section) and the share that estimates loan principal; everything else uses the latest year.

Estimated interest rate, by file year:

- 2022: 4.00%, the median of booked interest / long-term debt across 1,574 hospitals
- 2023: 4.24%, the median of booked interest / long-term debt across 1,544 hospitals
- 2024: 4.29%, the median of booked interest / long-term debt across 1,484 hospitals

### By file year

|   file_year |   hospitals |   usable |   median_operating_margin |   median_coverage_with_debt |
|------------:|------------:|---------:|--------------------------:|----------------------------:|
|        2022 |        4343 |     3716 |                    0.0001 |                        2.91 |
|        2023 |        4379 |     3767 |                    0.0198 |                        4.2  |
|        2024 |        4444 |     3782 |                    0.0302 |                        4.9  |

### Usable years per hospital

Fewer than 3: the HUD/bank rung applies HUD's floors to the latest year alone.

|   usable years |   hospitals |
|---------------:|------------:|
|              3 |        3464 |
|              2 |         343 |
|              1 |         187 |
|              0 |         450 |

### Operating margin, 2022 vs. 2024

| operating margin   |   hospitals |
|:-------------------|------------:|
| improved           |        2316 |
| worsened           |        1206 |

## Non-operating income in headroom

Gifts, investments and similar income count toward headroom only up to the hospital's own 3-year average. EBIDA and HUD's tests are not affected.

|   file year |   $ billions, hospitals with every year |
|------------:|----------------------------------------:|
|        2022 |                                    13.9 |
|        2023 |                                    36.3 |
|        2024 |                                    41.1 |

- 1,830 hospitals are capped; $15.1B is left out.
- 114 have no 3-year average, so they are not capped.