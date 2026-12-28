# Phase 2 metrics summary

4442 hospitals in scope in 51 states (incl. DC); 3063 are in a multi-hospital system.

## Coverage and spread

|                        |   hospitals with a value |             min |             25% |          50% |          75% |            max |
|:-----------------------|-------------------------:|----------------:|----------------:|-------------:|-------------:|---------------:|
| operating_margin       |                     4364 |   -37.993       |    -0.049       |  0.026       |  0.107       |    0.855       |
| ebida                  |                     3829 |    -3.86625e+09 |     1.41673e+06 |  8.97216e+06 |  3.62421e+07 |    2.20268e+09 |
| days_cash_on_hand      |                     4232 | -3801.83        |     0.067       | 13.616       | 71.874       | 3438.61        |
| avg_age_of_plant       |                     4103 |   -47.352       |     7.539       | 12.455       | 18.605       |    9.3267e+06  |
| debt_to_capitalization |                     3691 |     0           |     0           |  0.022       |  0.286       |   87.684       |
| existing_debt_service  |                     3824 |     0           | 20591.1         |  1.00439e+06 |  5.00112e+06 |    1.31073e+09 |
| medicaid_share_days    |                     3946 |     0           |     0.019       |  0.045       |  0.092       |    0.999       |
| medicare_share_days    |                     4370 |     0.001       |     0.206       |  0.282       |  0.406       |    1           |

## What counts as operating revenue

Other income is sorted line by line from Worksheet G-3 (see `metrics.other_income_labels` in config.yaml). What counts affects operating margin only.

| income                      |   $ billions |   hospitals reporting any | in operating revenue   |
|:----------------------------|-------------:|--------------------------:|:-----------------------|
| net patient revenue         |       1388.6 |                      4366 | yes                    |
| other income: operating     |        113.1 |                      4327 | yes                    |
| other income: government    |         19.4 |                       964 | no                     |
| other income: non-operating |         41.2 |                      3501 | no                     |

Other expenses (line 27) are sorted by label too (`metrics.other_expense_labels`).

| expense                       |   $ billions |   hospitals reporting any | in the operating margin   |
|:------------------------------|-------------:|--------------------------:|:--------------------------|
| operating expenses            |       1444.5 |                      4435 | yes                       |
| other expenses: operating     |          6.9 |                       861 | yes                       |
| other expenses: non-operating |          1   |                       650 | no                        |

## Where interest expense came from

| interest source   |   hospitals |
|:------------------|------------:|
| booked            |        2195 |
| estimated         |         841 |
| assumed zero      |         834 |
| missing           |         572 |

Estimated interest = long-term debt x 4.29%, the median of booked interest / long-term debt across 1,483 hospitals.

## Where loan principal came from

| principal source        |   hospitals |   $ billions a year |
|:------------------------|------------:|--------------------:|
| reported                |        2219 |               16    |
| none                    |         918 |                0    |
| estimated from debt     |         660 |                1.74 |
| estimated from interest |         468 |                1.14 |
| missing                 |         177 |                0    |

Reported = short-term notes and loans. Where they are zero, principal is estimated as a share of long-term debt (or of booked interest / the estimated interest rate, if there is no usable debt figure): 3.15%, the median yearly fall in long-term debt across 1,258 comparisons.

## Health systems

| system known from   |   hospitals |
|:--------------------|------------:|
| home office         |        2709 |
| (independent)       |        1379 |
| ownership records   |         192 |
| checked by hand     |         162 |

Home office: named on Worksheet S-2. Ownership records: same legal entity or majority owner in Medicare's enrollment files. Checked by hand: `systems.confirmed_members` in config.yaml.

Membership is counted over every in-scope hospital nationwide. Independents include hospitals whose home office is only their own holding company. Largest 40 systems; 424 smaller systems with 1864 hospitals are not listed.

| system                         |   hospitals |   debt_service_zero |   interest_estimated |   interest_missing |
|:-------------------------------|------------:|--------------------:|---------------------:|-------------------:|
| (independent)                  |        1379 |                 130 |                  196 |                 69 |
| HCA Healthcare                 |         152 |                   0 |                   35 |                102 |
| LIFEPOINT HEALTH               |          63 |                   0 |                   12 |                 40 |
| Community Health Systems       |          56 |                   0 |                   55 |                  1 |
| TENET HEALTHCARE CORPORATION   |          49 |                   2 |                    2 |                  2 |
| PROVIDENCE HEALTH SERVICES     |          42 |                   1 |                   29 |                 12 |
| ADVENTHEALTH                   |          42 |                   0 |                   15 |                  1 |
| Prime Healthcare               |          39 |                  31 |                    0 |                  6 |
| TRINITY HEALTH                 |          39 |                   5 |                   12 |                  8 |
| COMMONSPIRIT HEALTH FKA CHI    |          39 |                  11 |                   11 |                  3 |
| DIGNITY HEALTH                 |          36 |                   1 |                    1 |                  0 |
| KAISER FOUNDATION HOSPITALS    |          36 |                   1 |                    0 |                 35 |
| Mercy                          |          33 |                  27 |                    3 |                  1 |
| BANNER HEALTH                  |          28 |                   6 |                   17 |                  1 |
| UNIVERSAL HEALTH SERVICES INC  |          28 |                   1 |                    8 |                 13 |
| INTERMOUNTAIN HEALTHCARE INC   |          27 |                   1 |                    0 |                  0 |
| BAYLOR SCOTT WHITE HEALTH      |          27 |                   9 |                    5 |                  5 |
| AHS MANAGEMENT COMPANY INC     |          25 |                  25 |                    0 |                  0 |
| BON SECOURS MERCY HEALTH       |          24 |                  22 |                    2 |                  0 |
| SUTTER HEALTH                  |          23 |                   1 |                    1 |                  6 |
| SANFORD                        |          23 |                  11 |                    1 |                  3 |
| SSM Health                     |          23 |                   3 |                    5 |                  5 |
| ADVENTIST HEALTH               |          22 |                   0 |                    2 |                  0 |
| STEWARD HEALTH CARE SYSTEM LLC |          22 |                   6 |                    4 |                  2 |
| UPMC                           |          22 |                   5 |                   13 |                  3 |
| ADVOCATE HEALTH CARE           |          20 |                   8 |                    3 |                  9 |
| BJC HealthCare                 |          20 |                   6 |                    0 |                  0 |
| MERCY HEALTH NETWORK INC       |          19 |                   2 |                    3 |                  0 |
| WVUHS                          |          19 |                   0 |                   17 |                  0 |
| BAPTIST MEM HEALTH CARE CORP   |          18 |                   7 |                    7 |                  4 |
| COREWELL HEALTH                |          18 |                   7 |                    0 |                 11 |
| CHRISTUS HEALTH                |          18 |                   5 |                    5 |                  6 |
| CMHA D B A ATRIUM HEALTH       |          17 |                  12 |                    0 |                  2 |
| CATHOLIC HEALTH INITIATIVES    |          17 |                   3 |                    4 |                  4 |
| PIEDMONT HEALTHCARE INC        |          17 |                   4 |                    2 |                  0 |
| TEXAS HEALTH RESOURCES         |          17 |                   3 |                    2 |                  2 |
| BALLAD HEALTH                  |          17 |                   2 |                    2 |                  0 |
| COMMONSPIRIT MOUNTAIN REGION   |          16 |                   1 |                    8 |                  1 |
| CLEVELAND CLINIC               |          16 |                   4 |                    6 |                  1 |
| ASPIRUS INC                    |          15 |                   2 |                    7 |                  1 |
| OSF HEALTHCARE SYSTEM          |          15 |                  15 |                    0 |                  0 |

## Systems to check: hospitals filed under more than one chain number

Expected where an alias merges regional home offices (for example Mercy). Elsewhere it can mean a shared name is grouping unrelated hospitals, or a chain number was mistyped.

| system_name                               |   hospitals | chain_numbers                                                                          |   chain_count | home_office_names                                                                                           |
|:------------------------------------------|------------:|:---------------------------------------------------------------------------------------|--------------:|:------------------------------------------------------------------------------------------------------------|
| HCA Healthcare                            |         152 | (none), 44H070                                                                         |             2 | HCA | HCA INC | HCA HEALTHCARE                                                                              |
| LIFEPOINT HEALTH                          |          63 | 44H097, HB0616                                                                         |             2 | LIFEPOINT HEALTH | LIFEPOINT HOSPITALS | LIFEPOINT HEALTH INC                                               |
| TENET HEALTHCARE CORPORATION              |          49 | (none), HB0557                                                                         |             2 | TENET HEALTHCARE CORPORATION | ADVENTIST HEALTH SYSTEMS | NOVANT HEALTH INC                                 |
| ADVENTHEALTH                              |          42 | (none), 108013, HF8013                                                                 |             3 | ADVENTHEALTH | ADVENTIST HEALTH SYSTEM | ADVENTIST HEALTH SYSTEMS                                           |
| PROVIDENCE HEALTH SERVICES                |          42 | (none), HB0456, HB1878                                                                 |             3 | PROVIDENCE HEALTH SERVICES | PROVIDENCE HEALTH AND SERVICES | PROVIDENCE HEALTH SYSTEM WASHINGT             |
| COMMONSPIRIT HEALTH FKA CHI               |          39 | (none), HB1601                                                                         |             2 | COMMONSPIRIT HEALTH FKA CHI | COMMONSPIRIT HEALTH | MERCYONE DES MOINES MEDICAL CENTER                      |
| TRINITY HEALTH                            |          39 | (none), 902022, 902049, HB1432, HB2396                                                 |             5 | TRINITY HEALTH | TRINITY HEALTH CORPORATION | TRINITY HEALTH HOME OFFICE                                    |
| DIGNITY HEALTH                            |          36 | (none), 051199, 951199, HB1184                                                         |             4 | DIGNITY HEALTH                                                                                              |
| KAISER FOUNDATION HOSPITALS               |          36 | (none), HB0532                                                                         |             2 | KAISER FOUNDATION HOSPITALS | KAISER FOUNDATIONS HOSPITALS                                                  |
| Mercy                                     |          33 | (none), 269018, 269034, 269037, 37H009, HB0285, HB0719, HB0845, HB0858, HB1812, HB1815 |            11 | MERCY HEALTH OKLAHOMA COMMUNITIES | MERCY HEALTH EAST COMMUNITIES | MERCY HOSPITAL FORT SMITH               |
| BANNER HEALTH                             |          28 | (none), H56900                                                                         |             2 | BANNER HEALTH | BANNER HEALTH SYSTEM | NAME BANNER HEALTH                                                   |
| BAYLOR SCOTT WHITE HEALTH                 |          27 | (none), H09963                                                                         |             2 | BAYLOR SCOTT WHITE HEALTH | BAYLOR SCOTT AND WHITE HEALTHCARE | BAYLOR SCOTT WHITE                          |
| BON SECOURS MERCY HEALTH                  |          24 | (none), HB0923                                                                         |             2 | BON SECOURS MERCY HEALTH                                                                                    |
| SSM Health                                |          23 | (none), 269020, HB0982, HB1798, HB2404                                                 |             5 | SSM HEALTH CARE CORPORATION | SSM HEALTH | SSM HEALTH CARE OKLAHOMA                                         |
| SANFORD                                   |          23 | (none), HB0667                                                                         |             2 | SANFORD | SANFORD BEMIDJI                                                                                   |
| ADVENTIST HEALTH                          |          22 | (none), HB1165                                                                         |             2 | ADVENTIST HEALTH | ADVENTIST HEALTH SYSTEMS WEST | ADVENTIST HEALTH SYSTEM WEST                             |
| UPMC                                      |          22 | (none), H00067, H00164, HB0081, HB0164                                                 |             5 | UPMC | UPMC HEALTH SYSTEM | UNIVERSITY OF PITTBURGH MEDICAL CENT                                            |
| BJC HealthCare                            |          20 | (none), 269038, HB1804, HB1816                                                         |             4 | BJC HEALTH SYSTEM | BJC HEALTHCARE | SAINT LUKES HEALTH SYSTEM                                              |
| WVUHS                                     |          19 | (none), HB1531, HB1532                                                                 |             3 | WVUHS | WEST VIRGINIA UNITED HEALTH SYSTEMS | W VIRGINIA UNITED HLTH SYSTEMS                                |
| CHRISTUS HEALTH                           |          18 | (none), H09452                                                                         |             2 | CHRISTUS HEALTH                                                                                             |
| BAPTIST MEM HEALTH CARE CORP              |          18 | (none), 44H026                                                                         |             2 | BAPTIST MEM HEALTH CARE CORP | BAPTIST MEMORIAL HEALTH CARE CORP | BAPTIST MEMORIAL HEALTH CARE CORPORA     |
| COREWELL HEALTH                           |          18 | (none), HB1353, HB1434, HB1438                                                         |             4 | COREWELL HEALTH | SPECTRUM HEALTH SYSTEM | COREWELL HEALTH SYSTEM                                           |
| TEXAS HEALTH RESOURCES                    |          17 | (none), 459333, H09933                                                                 |             3 | TEXAS HEALTH RESOURCES | CHRISTUS TMF HEALTH SYSTEM | NAME TEXAS HEALTH RESOURCES                           |
| PIEDMONT HEALTHCARE INC                   |          17 | (none), HB0138                                                                         |             2 | PIEDMONT HEALTHCARE INC | PIEDMONT HEALTHCARE                                                               |
| OSF HEALTHCARE SYSTEM                     |          15 | 149006, HB1728                                                                         |             2 | OSF HEALTHCARE SYSTEM                                                                                       |
| OHIOHEALTH                                |          14 | (none), HB0381                                                                         |             2 | OHIOHEALTH | OHIOHEALTH CORPORATION                                                                         |
| HOSPITAL SISTERS HEALTH SYSTEM            |          14 | (none), 14H005                                                                         |             2 | HOSPITAL SISTERS HEALTH SYSTEM | HOSPITAL SISTERS HEALTH SYSTEMS | HOSPITAL SISTER HEALTH SYSTEM            |
| AVERA MCKENNAN HOSPITAL                   |          13 | (none), 43H001, H55850                                                                 |             3 | AVERA MCKENNAN HOSPITAL | AVERA MCKENNAN HOSPITAL HO                                                        |
| BAPTIST HEALTH                            |          13 | HB0280, HB1916                                                                         |             2 | BAPTIST HEALTH                                                                                              |
| University of California                  |          12 | (none), 951151, HB0646                                                                 |             3 | THE REGENTS OF THE UNIVERSITY OF CA | UCOP | UNIVERSITY OF CALIFORNIA                                       |
| UNIVERSITY OF COLORADO HEALTH             |          12 | (none), HB0670                                                                         |             2 | UNIVERSITY OF COLORADO HEALTH                                                                               |
| RWJBARNABAS HEALTH                        |          12 | (none), H53560                                                                         |             2 | RWJBARNABAS HEALTH                                                                                          |
| NORTHWELL HEALTHCARE INC                  |          12 | (none), HB2348                                                                         |             2 | NORTHWELL HEALTHCARE INC | NORTHWELL HEALTH                                                                 |
| BETH ISRAEL LAHEY HEALTH                  |          11 | (none), HB0920                                                                         |             2 | BETH ISRAEL LAHEY HEALTH | BETH ISRAEL LAHEY HEALTH INC                                                     |
| INTEGRIS HEALTH                           |          11 | (none), 37H00E                                                                         |             2 | INTEGRIS HEALTH | INTEGRIS HEALTH SYSTEMS | INTEGRIS HEALTH SYSTEM                                          |
| DEACONESS HEALTH SYSTEM                   |          11 | (none), HB0778                                                                         |             2 | DEACONESS HEALTH SYSTEM                                                                                     |
| KINDRED HEALTHCARE OPERATING LLC          |          11 | 44H017, HB1754                                                                         |             2 | KINDRED HEALTHCARE OPERATING LLC | KINDRED HEALTHCARE OPER LLC                                              |
| MARSHFIELD CLINIC HEALTH SYSTEM           |          11 | (none), HB0813                                                                         |             2 | MARSHFIELD CLINIC HEALTH SYSTEM | MARSHFILED CLINIC HEALTH SYSTEM                                           |
| QUORUM HEALTH CORPORATION                 |          11 | (none), HB0776                                                                         |             2 | QUORUM HEALTH CORPORATION | QUORUM HEALTH                                                                   |
| BAYCARE HEALTH SYSTEM                     |          10 | H08170, HF8170                                                                         |             2 | BAYCARE HEALTH SYSTEM                                                                                       |
| PARKVIEW HEALTH SYSTEM INC                |          10 | (none), 15H032                                                                         |             2 | PARKVIEW HEALTH SYSTEM INC                                                                                  |
| MULTICARE HEALTH SYSTEM                   |          10 | (none), HB0016, HB0355                                                                 |             3 | MULTICARE HEALTH SYSTEM | ST THOMAS HEALTH SERVICE                                                          |
| ST JOSEPH HEALTH SYSTEM                   |          10 | H09484, HB0533                                                                         |             2 | ST JOSEPH HEALTH SYSTEM | ST JOSEPH HEALTH | PROVIDENCE HEALTH SERVICES                                     |
| UNIVERSITY HOSPITALS HEALTH SYSTEM        |          10 | (none), HB0405                                                                         |             2 | UNIVERSITY HOSPITALS HEALTH SYSTEM | UNIVERSITY HOSPITAL HEALTH SYSTEM | UNIVERSITY HOSPITALS               |
| ROCHESTER REGIONAL HEALTH                 |           9 | (none), HB0946                                                                         |             2 | ROCHESTER REGIONAL HEALTH                                                                                   |
| WELLSTAR HEALTH SYSTEM                    |           9 | (none), H09908                                                                         |             2 | WELLSTAR HEALTH SYSTEM | WELLSTAR HEALTH SYSTEM INC | WELLSTAR MCG HEALTH INC                               |
| PEACEHEALTH                               |           9 | (none), HB0438                                                                         |             2 | PEACEHEALTH                                                                                                 |
| CENTRACARE HEALTH SYSTEM                  |           9 | HB0496, HB4096                                                                         |             2 | CENTRACARE HEALTH SYSTEM | CENTRACARE HEALTH SYSTEMS | CENTRACARE HEALTH                                    |
| HACKENSACK MERIDIAN HEALTH INC            |           9 | (none), H53670, HB5367                                                                 |             3 | HACKENSACK MERIDIAN HEALTH INC | HACKENSACK MERIDIAN HEALTH | HACKENSACK MERIDAN HEALTH INC                 |
| HENRY FORD HEALTH SYSTEM                  |           9 | HB1354, HF1354                                                                         |             2 | HENRY FORD HEALTH SYSTEM                                                                                    |
| MAINEHEALTH                               |           9 | (none), H01302, HB0090, HB0123                                                         |             4 | MAINEHEALTH | MAINE HEALTH | MID COAST HEALTH MANAGEMENT CORP                                               |
| AHMC HEALTHCARE INC                       |           9 | (none), 559032, HB1587                                                                 |             3 | AHMC HEALTHCARE INC | AHMC HEATLHCARE INC | NAME                                                            |
| BAPTIST HEALTHCARE SYSTEM                 |           8 | (none), 189901, 18H001                                                                 |             3 | BAPTIST HEALTHCARE SYSTEM                                                                                   |
| Huntsville Hospital Health System         |           8 | (none), HB1918, HB1922                                                                 |             3 | HEALTHGROUP OF ALABAMA | JACKSON CO HC AUTHORITY                                                            |
| HAWAII HEALTH SYSTEMS CORP                |           8 | (none), 952005, HB1242                                                                 |             3 | HAWAII HEALTH SYSTEMS CORP | NAME HAWAII HEALTH SYSTEMS CORPORA | HAWAII HEALTH SYSTEMS CORPORATION         |
| Mayo Clinic                               |           8 | HB0480, HB0618, HB0847, HF8187                                                         |             4 | MAYO FOUNDATION | MAYO CLINIC ROCHESTER | MAYO CLINIC                                                       |
| ST LUKES HEALTH SYSTEM                    |           8 | HB0664, HB0754                                                                         |             2 | ST LUKES HEALTH SYSTEM                                                                                      |
| NORTHWESTERN MEMORIAL HEALTHCARE          |           8 | (none), HB0640                                                                         |             2 | NORTHWESTERN MEMORIAL HEALTHCARE | CADENCE HEALTH | NORTHWESTERN HEALTH                                     |
| AVERA HEALTH                              |           8 | (none), H15762                                                                         |             2 | AVERA HEALTH                                                                                                |
| UAB Health System                         |           8 | (none), HB0578                                                                         |             2 | ST VINCENTS HEALTH SYSTEM                                                                                   |
| CENTRAL IOWA HOSPITAL CORPORATION         |           8 | (none), H48280                                                                         |             2 | CENTRAL IOWA HOSPITAL CORPORATION | CIHS | CENTRAL IOWA HOSPITAL CORPORTION                                 |
| HealthPartners                            |           8 | HB0471, HB0489                                                                         |             2 | GHI INC | GROUP HEALTH INC | PARK NICOLLET HEALTH SERVICES                                                  |
| ST THOMAS HEALTH SERVICES                 |           8 | (none), H58430                                                                         |             2 | ST THOMAS HEALTH SERVICES | ST THOMAS HEALTH SERVICE                                                        |
| RUSH HEALTH SYSTEMS INC                   |           7 | (none), H08230                                                                         |             2 | RUSH HEALTH SYSTEMS INC                                                                                     |
| Dartmouth Health                          |           7 | (none), HB0148, HB2382                                                                 |             3 | DARTMOUTH HITCHCOCK HEALTH | DARTMOUTH HITCHCOCK | VALLEY REGIONAL HEALTHCARE                               |
| ALTA HOSPITALS SYSTEM LLC                 |           7 | (none), HB1202                                                                         |             2 | ALTA HOSPITALS SYSTEM LLC                                                                                   |
| MEMORIAL HERMANN HEALTH SYSTEM            |           7 | (none), H09955, H09956                                                                 |             3 | MEMORIAL HERMANN HEALTH SYSTEM | MEMORIAL HERMANN | MEMORIAL HERMANN HEALTH HEALTH SYSTE                    |
| PENN HIGHLANDS HEALTHCARE INC             |           7 | (none), HB0674                                                                         |             2 | PENN HIGHLANDS HEALTHCARE INC                                                                               |
| NORTH MS HEALTH SERVICES                  |           7 | (none), H02930                                                                         |             2 | NORTH MS HEALTH SERVICES | NORTH MISSISSIPPI HEALTH SERVICES                                                |
| HARTFORD HEALTHCARE                       |           7 | HB0947, HB9047                                                                         |             2 | HARTFORD HEALTHCARE                                                                                         |
| KETTERING MEDICAL ADMIN SUPPORT           |           7 | 36H147, HB0416                                                                         |             2 | KETTERING MEDICAL ADMIN SUPPORT | KETTERING HEALTH NETWORK                                                  |
| METHODIST HOSPITALS OF DALLAS             |           7 | (none), H09968                                                                         |             2 | METHODIST HOSPITALS OF DALLAS | METHODIST HOSPITAL OF DALLAS                                                |
| UNIVERSITY OF VERMONT HEALTH NETWORK      |           6 | (none), HB0680                                                                         |             2 | UNIVERSITY OF VERMONT HEALTH NETWORK | UNIVERSITY OF VT HEALTH NETWORK | UVM HEALTH NETWORK                 |
| BRYAN HEALTH                              |           6 | 280003, HB0203                                                                         |             2 | BRYAN HEALTH                                                                                                |
| Montefiore                                |           6 | (none), HB0954                                                                         |             2 | MONTEFIORE MEDICINE ACADEMIC HEALTH | MONTEFIORE MEDICINE ACADEMIN HEALTH | MONTEFIORE HEALTH SYSTEM        |
| VALLEY HEALTH                             |           6 | 941004, HB1508                                                                         |             2 | VALLEY HEALTH                                                                                               |
| FRANCISCAN ALLIANCE                       |           6 | (none), 15H014                                                                         |             2 | FRANCISCAN ALLIANCE | FRANCISCAN ALLIANCE INC AND AFFLI | FRANCISCAN ALLIANCE INC AND AFFILI                |
| VIA CHRISTI HEALTH                        |           6 | (none), 178006, H08006                                                                 |             3 | VIA CHRISTI HEALTH | SISTS OF MERCY HEALTH SYSTEM | VIA CHRISTI HEALTH SYSTEMS                              |
| JOHNS HOPKINS HEALTH SYSTEM               |           5 | (none), H37260                                                                         |             2 | JOHNS HOPKINS HEALTH SYSTEM | JOHNS HOPKINS HEALTH SYSYTEM REG FIN                                          |
| Endeavor Health                           |           5 | (none), 14H131                                                                         |             2 | EDWARD ELMHURST HEALTH                                                                                      |
| CARLE HEALTH SYSTEM                       |           5 | (none), 04H077, 14H077                                                                 |             3 | CARLE HEALTH SYSTEM | CARLE HEALTH SYSTEMS | THE CARLE FOUNDATION                                           |
| FRANCISCAN MISSIONARIES OF OUR LADY       |           5 | (none), H54040                                                                         |             2 | FRANCISCAN MISSIONARIES OF OUR LADY                                                                         |
| EXCELA HEALTH                             |           5 | (none), HB0305                                                                         |             2 | EXCELA HEALTH                                                                                               |
| YALE NEW HAVEN HEALTH SERVICES CORP       |           5 | (none), HB0948                                                                         |             2 | YALE NEW HAVEN HEALTH SERVICES CORP                                                                         |
| SAMARITAN HEALTH SERVICES                 |           5 | (none), HB0452                                                                         |             2 | SAMARITAN HEALTH SERVICES                                                                                   |
| MEMORIAL HEALTH SYSTEMS                   |           5 | (none), 14H058                                                                         |             2 | MEMORIAL HEALTH SYSTEMS | MEMORIAL HELATH SYSTEM | MEMORIAL HEALTH                                          |
| UNIVERSITY OF KANSAS HEALTH SYSTEM        |           5 | (none), HB0861, HB0927                                                                 |             3 | UNIVERSITY OF KANSAS HEALTH SYSTEM | NEW LIBERTY HOSPITAL CORPORATION | UNIVERSITY OF KANASAS HEALTH SYSTEM |
| UnityPoint Health                         |           5 | H00185, H55770, H58570                                                                 |             3 | NAME NAME ST LUKES HEALTHCARE | UNITYPOINT HEALTH IA HEALTH SYSTEM | ST LUKES HEALTHCARE                    |
| KPC HEALTHCARE INC                        |           5 | (none), 559033                                                                         |             2 | KPC HEALTHCARE INC | KPC HEALTHCARE LLC                                                                     |
| BILLINGS CLINIC HOME OFFICE               |           5 | (none), HB0827                                                                         |             2 | BILLINGS CLINIC HOME OFFICE                                                                                 |
| BASSETT HEALTHCARE NETWORK                |           5 | (none), HB2476                                                                         |             2 | BASSETT HEALTHCARE NETWORK                                                                                  |
| Vandalia Health                           |           5 | (none), HB2483, HB2601                                                                 |             3 | VANDALIA HEALTH | DAVIS HEALTH SYSTEMS INC | VANDALIA HEALTH SYSTEM                                         |
| LAFAYETTE GENERAL HOME OFFICE             |           5 | (none), HB0100                                                                         |             2 | LAFAYETTE GENERAL HOME OFFICE                                                                               |
| COMMONSPIRIT HEALTH                       |           5 | (none), HB2317                                                                         |             2 | COMMONSPIRIT HEALTH | COMMONSPRIT HEALTH                                                                    |
| USC HEALTH SYSTEM                         |           4 | (none), HB0993                                                                         |             2 | USC HEALTH SYSTEM | USC HEALTH SYSTEMS                                                                      |
| BEACON HEALTH SYSTEM                      |           4 | 15H013, HB0683                                                                         |             2 | BEACON HEALTH SYSTEM                                                                                        |
| ASCENSION ST VINCENTS HEALTH CARE         |           4 | H08035, HF8035                                                                         |             2 | ASCENSION ST VINCENTS HEALTH CARE | ST VINCENTS HEALTH CARE | ST VINCENTS HEALTH SYSTEM                     |
| City of Hope                              |           4 | 14H130, HB1119                                                                         |             2 | CANCER TREATMENT CENTERS OF AMERICA | CTCA | CITY OF HOPE DEVELOPMENT CENTER                                |
| BAYSTATE ADMINISTRATIVE SERVICES          |           4 | (none), H41190                                                                         |             2 | BAYSTATE ADMINISTRATIVE SERVICES                                                                            |
| LCMC HEALTH                               |           4 | (none), HB0745                                                                         |             2 | LCMC HEALTH                                                                                                 |
| THE GUTHRIE CLINIC                        |           4 | 036820, HB0306                                                                         |             2 | THE GUTHRIE CLINIC | NAME THE GUTHRIE CLINIC                                                                |
| Northeast Georgia Health System           |           4 | (none), HB2561                                                                         |             2 | NORTHEAST GEORGIA HEALTH SYSTEMS IN                                                                         |
| PENN STATE HEALTH                         |           4 | H80829, HB0829                                                                         |             2 | PENN STATE HEALTH                                                                                           |
| SCRIPPS HEALTH                            |           4 | 951111, HB1104                                                                         |             2 | SCRIPPS HEALTH                                                                                              |
| MONONGALIA HEALTH SYSTEM                  |           4 | (none), HB1529                                                                         |             2 | MONONGALIA HEALTH SYSTEM                                                                                    |
| COVENANT HEALTH INC                       |           3 | HB0130, HB2201                                                                         |             2 | COVENANT HEALTH INC | ST MARYS HEALTH SYSTEM                                                                |
| MERCY HEALTH SYSTEM                       |           3 | (none), H02091                                                                         |             2 | MERCY HEALTH SYSTEM | WPS                                                                                   |
| ALAMEDA HEALTH SYSTEM                     |           3 | (none), HB0732                                                                         |             2 | ALAMEDA HEALTH SYSTEM                                                                                       |
| UF Health                                 |           3 | (none), HF8044                                                                         |             2 | SHANDS HEALTHCARE                                                                                           |
| CENTRA HEALTH                             |           3 | 942014, HB1536                                                                         |             2 | CENTRA HEALTH | CENTRA HEALTH INC                                                                           |
| CONCORD REGIONAL HEALTHCARE               |           3 | (none), HB0197                                                                         |             2 | CONCORD REGIONAL HEALTHCARE                                                                                 |
| RENOWN HEALTH                             |           3 | (none), 299003                                                                         |             2 | RENOWN HEALTH                                                                                               |
| ST PETERS HEALTH PARTNERS                 |           3 | HB0673, HB0763                                                                         |             2 | ST PETERS HEALTH PARTNERS                                                                                   |
| ST CHARLES HEALTH SYSTEM                  |           3 | H09041, HB0454                                                                         |             2 | ST CHARLES HEALTH SYSTEM                                                                                    |
| THE UNIVERSITY OF CHICAGO MEDICAL CENTER  |           3 | (none), HB2386                                                                         |             2 | UCM COMMUNITY HEALTH HOSPITAL INC                                                                           |
| TOWER HEALTH                              |           3 | 390044, HB2297                                                                         |             2 | TOWER HEALTH                                                                                                |
| UNITY HEALTH                              |           3 | (none), HB2507                                                                         |             2 | UNITY HEALTH                                                                                                |
| EPHRAIM MCDOWELL HEALTH INC               |           3 | (none), 18H029                                                                         |             2 | EPHRAIM MCDOWELL HEALTH INC | EPHRIAM MCDOWELL HEALTH INC                                                   |
| BRADEN HEALTH INC                         |           3 | (none), HB2520                                                                         |             2 | BRADEN HEALTH INC                                                                                           |
| INTERHEALTH                               |           3 | (none), 559003                                                                         |             2 | INTERHEALTH | PIH HEALTH INC INTERHEALTH                                                                    |
| Erlanger Health                           |           3 | (none), 44H102                                                                         |             2 | ERLANGER HEALTH SYSTEM                                                                                      |
| CAREPOINT HEALTH MANAGEMENT               |           3 | (none), HB0794                                                                         |             2 | CAREPOINT HEALTH MANAGEMENT | CARE POINT MANAGEMENT                                                         |
| ANDERSON HEALTHCARE                       |           2 | (none), HB0972                                                                         |             2 | ANDERSON HEALTH CARE | ANDERSON HEALTHCARE                                                                  |
| ASCENSION HEALTH                          |           2 | (none), 269008                                                                         |             2 | ASCENSION HEALTH                                                                                            |
| AUM GLOBAL HEALTHCARE MANAGEMENT, LLC     |           2 | (none), HB2549                                                                         |             2 | WESTLAW MANAGWEMENT GROUP | WESTLAW MANAGEMENT GROUP LLC                                                    |
| Luminis Health                            |           2 | (none), HB2415                                                                         |             2 | LUMINIS HEALTH INC                                                                                          |
| GREAT RIVER HEALTH SYSTEM INC             |           2 | (none), HB0937                                                                         |             2 | GREAT RIVER HEALTH SYSTEM | GREAT RIVERS HEALTH SYSTEM                                                      |
| COGNIZANT MANAGEMENT SOLUTIONS LLC        |           2 | (none), HB2585                                                                         |             2 | COGNIZANT MANAGEMENT SOLUTIONS LLC                                                                          |
| COMMUNITY HOSPITALS OF CENTRAL CALIFORNIA |           2 | 951097, HB1091                                                                         |             2 | COMMUNITY HOSPITALS OF CENTRAL CA | COMMUNITY HOSPITALS CENTRAL CA                                          |
| COMMUNITY MEMORIAL HEALTH SYSTEM          |           2 | (none), HB0556                                                                         |             2 | COMMUNITY MEMORIAL HEALTH SYSTEM                                                                            |
| Cayuga Health System                      |           2 | 330307, HB2517                                                                         |             2 | CAYUGA MEDICAL CENTER PART OF CAYUG | CAYUGA HEALTH SYSTEM                                                  |
| Cooper University Health Care             |           2 | (none), 310014                                                                         |             2 | COOPER HEALTH SYSTEM                                                                                        |
| BLANCHARD VALLEY HEALTH SYSTEM            |           2 | (none), HB0825                                                                         |             2 | BLANCHARD VALLEY HEALTH SYSTEM                                                                              |
| HEALTHCARE PARTNERS INVESTMENTS LLC       |           2 | (none), H09394                                                                         |             2 | HEALTHCARE PARTNERS INVESTMENT LLC | HEALTHCARE PARTNERS INVESMENTS LLC                                     |
| SALEM HEALTH                              |           2 | (none), HB0575                                                                         |             2 | SALEM HEALTH                                                                                                |
| MEADVILLE MEDICAL CENTER                  |           2 | (none), HB0786                                                                         |             2 | MEADVILLE MEDICAL CENTER                                                                                    |
| UNC Health Appalachian                    |           2 | (none), HB2088                                                                         |             2 | APPALACHIAN REGIONAL HEALTH CARE | ARHS                                                                     |
| T.J. Regional Health                      |           2 | (none), HB0733                                                                         |             2 | T J REGIONAL HEALTH | TJ REGIONAL HEALTH                                                                    |
| Sinai Chicago                             |           2 | (none), HB2389                                                                         |             2 | SINAI HEALTH SYSTEM                                                                                         |
| WAYNE MEMORIAL HEALTH SYSTEM INC          |           2 | (none), HB2620                                                                         |             2 | WAYNE MEMORIAL HEALTH SYSTEM INC                                                                            |

## System members their home office did not place

Most name none. Found from ownership records or the hand-checked list. Read this for wrong links.

| system_name                                     | system_source     |   hospitals | names                                                                                                                                                                                                                                                                                                                        |
|:------------------------------------------------|:------------------|------------:|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ADVENTHEALTH                                    | checked by hand   |           1 | ST LUKES HOSPITAL (NC)                                                                                                                                                                                                                                                                                                       |
| ADVENTIST HEALTH                                | checked by hand   |           1 | DELANO REGIONAL MED. CTR. (CA)                                                                                                                                                                                                                                                                                               |
| AHMC HEALTHCARE INC                             | ownership records |           2 | DOCTORS HOSPITAL OF RIVERSIDE (CA); SETON MEDICAL CENTER (CA)                                                                                                                                                                                                                                                                |
| ALAMEDA HEALTH SYSTEM                           | checked by hand   |           1 | ST ROSE HOSPITAL (CA)                                                                                                                                                                                                                                                                                                        |
| ALLEGHENY HEALTH NETWORK                        | ownership records |           2 | WESTFIELD MEMORIAL HOSPITAL (NY); SAINT VINCENT HOSPITAL (PA)                                                                                                                                                                                                                                                                |
| ALTA HOSPITALS SYSTEM LLC                       | ownership records |           1 | WATERBURY HOSPITAL (CT)                                                                                                                                                                                                                                                                                                      |
| AMERICAN HEALTHCARE SYSTEMS CORP INC            | checked by hand   |           2 | AMERICAN HEALTHCARE SYSTEMS (NC); WILSON N JONES REGIONAL MEDICAL CTR (TX)                                                                                                                                                                                                                                                   |
| AMERICAN HEALTHCARE SYSTEMS CORP INC            | ownership records |           2 | GATEWAY REGIONAL (IL); VISTA MEDICAL CENTER - EAST (IL)                                                                                                                                                                                                                                                                      |
| ANDERSON HEALTHCARE                             | ownership records |           2 | ANDERSON HOSPITAL (IL); COMMUNITY HOSPITAL OF STAUNTON (IL)                                                                                                                                                                                                                                                                  |
| ARKANSAS HEART HOSPITAL LLC                     | ownership records |           2 | ARKANSAS HEART HOSPITAL (AR); ENCORE MEDICAL CENTER (AR)                                                                                                                                                                                                                                                                     |
| AUM GLOBAL HEALTHCARE MANAGEMENT, LLC           | ownership records |           2 | LOUIS A. WEISS MEMORIAL HOSPITAL (IL); WEST SUBURBAN HOSP MED CTR (IL)                                                                                                                                                                                                                                                       |
| AVERA HEALTH                                    | ownership records |           1 | TYLER HEALTHCARE CENTER (MN)                                                                                                                                                                                                                                                                                                 |
| American Advanced Management                    | checked by hand   |           3 | COALINGA REGIONAL MEDICAL CENTER (CA); COLUSA MEDICAL CENTER (CA); GLENN MEDICAL CENTER (CA)                                                                                                                                                                                                                                 |
| AnMed                                           | checked by hand   |           2 | ANMED HEALTH (SC); CANNON MEMORIAL HOSPITAL (SC)                                                                                                                                                                                                                                                                             |
| Arnot Health                                    | checked by hand   |           2 | ARNOT-OGDEN MEDICAL CENTER (NY); IRA DAVENPORT MEMORIAL HOSPITAL  INC (NY)                                                                                                                                                                                                                                                   |
| Ashtabula County Medical Center                 | checked by hand   |           2 | ASHTABULA COUNTY MEDICAL CENTER (OH); GLENBEIGH HEALTH SOURCES (OH)                                                                                                                                                                                                                                                          |
| BASSETT HEALTHCARE NETWORK                      | ownership records |           1 | BASSETT HOSPITAL OF SCHOHARIE COUNTY (NY)                                                                                                                                                                                                                                                                                    |
| BAYLOR SCOTT WHITE HEALTH                       | checked by hand   |           8 | BAYLOR MEDICAL CENTER AT FRISCO (TX); BAYLOR MEDICAL CENTER AT UPTOWN (TX); BAYLOR ORTHOPEDIC AND SPINE HOSPITAL (TX); BAYLOR SCOTT AND WHITE MC AT SUNNYVA (TX); BAYLOR SURGICAL HOSPITAL LAS COLINAS (TX); HERITAGE PARK SURGICAL HOSPITAL (TX); NORTH CENTRAL SURGICAL HOSPITAL (TX); TEXAS SPINE AND JOINT HOSPITAL (TX) |
| BETH ISRAEL LAHEY HEALTH                        | ownership records |           1 | NEW ENGLAND BAPTIST HOSPITAL (MA)                                                                                                                                                                                                                                                                                            |
| BJC HealthCare                                  | ownership records |           1 | KANSAS CITY ORTHOPAEDIC INSTITUTE (KS)                                                                                                                                                                                                                                                                                       |
| BLANCHARD VALLEY HEALTH SYSTEM                  | ownership records |           2 | BLANCHARD VALLEY REG. HEALTH CENTER (OH); BLUFFTON HOSPITAL (OH)                                                                                                                                                                                                                                                             |
| BMC Health System                               | checked by hand   |           1 | BOSTON MEDICAL CENTER (MA)                                                                                                                                                                                                                                                                                                   |
| BMH INC                                         | ownership records |           2 | BINGHAM MEMORIAL HOSPITAL (ID); GROVE CREEK MEDICAL CENTER (ID)                                                                                                                                                                                                                                                              |
| BON SECOURS CHARITY HEALTH SYSTEM, INC.         | ownership records |           3 | BON SECOURS COMMUNITY HOSPITAL (NY); GOOD SAMARITAN HOSPITAL (NY); ST ANTHONYS COMMUNITY HOSPITAL (NY)                                                                                                                                                                                                                       |
| BON SECOURS MERCY HEALTH                        | ownership records |           1 | INSTITUTE FOR ORTHOPAEDIC SURGERY (OH)                                                                                                                                                                                                                                                                                       |
| BOZEMAN DEACONESS HEALTH SERVICES               | ownership records |           2 | BIG SKY MEDICAL CENTER (MT); BOZEMAN DEACONESS HEALTH SERVICES (MT)                                                                                                                                                                                                                                                          |
| Benefis Health System                           | checked by hand   |           1 | BENEFIS HOSPITALS  INC. (MT)                                                                                                                                                                                                                                                                                                 |
| Benefis Health System                           | ownership records |           2 | BENEFIS TETON MEDICAL CENTER (MT); MISSOURI RIVER MEDICAL CENTER (MT)                                                                                                                                                                                                                                                        |
| CAPITAL HEALTH SYSTEM, INC.                     | ownership records |           2 | CAPITAL HEALTH MED CENTER - HOPEWELL (NJ); CAPITAL HEALTH REGIONAL MEDICAL CTR (NJ)                                                                                                                                                                                                                                          |
| CAREPOINT HEALTH MANAGEMENT                     | ownership records |           1 | HOBOKEN UNIVERSITY MEDICAL CENTER (NJ)                                                                                                                                                                                                                                                                                       |
| CARILION CLINIC                                 | checked by hand   |           2 | CARILION MEDICAL CENTER (VA); CARILION NEW RIVER VALLEY MED CENTER (VA)                                                                                                                                                                                                                                                      |
| CARILION CLINIC                                 | ownership records |           4 | CARILION FRANKLIN MEMORIAL HOSPITAL (VA); CARILION GILES COMMUNITY HOSPITAL (VA); CARILION ROCKBRIDGE COMMUNITY HOSP (VA); CARILION TAZEWELL COMMUNITY HOSPITAL (VA)                                                                                                                                                         |
| CARLE HEALTH SYSTEM                             | ownership records |           2 | CARLE FOUNDATION HOSPITAL (IL); RICHLAND MEMORIAL HOSPITAL (IL)                                                                                                                                                                                                                                                              |
| CITY & COUNTY OF SAN FRANCISCO                  | ownership records |           2 | LAGUNA HONDA HOSPITAL (CA); ZUCKERBERG SAN FRANCISCO GENERAL (CA)                                                                                                                                                                                                                                                            |
| COMMONSPIRIT HEALTH                             | checked by hand   |           1 | ST CLARE HOSPITAL (WA)                                                                                                                                                                                                                                                                                                       |
| COMMONSPIRIT HEALTH FKA CHI                     | ownership records |           1 | HOLY CROSS HOSPITAL - SALT LAKE (UT)                                                                                                                                                                                                                                                                                         |
| COMMUNITY HOSPITALS OF CENTRAL CALIFORNIA       | ownership records |           2 | CLOVIS COMMUNITY MEDICAL CENTER (CA); COMMUNITY REGIONAL MEDICAL CENTER (CA)                                                                                                                                                                                                                                                 |
| CONCORD REGIONAL HEALTHCARE                     | checked by hand   |           1 | CONCORD HOSPITAL  INC. (NH)                                                                                                                                                                                                                                                                                                  |
| COVENANT HEALTH INC                             | ownership records |           1 | ST. MARYS REGIONAL MEDICAL CENTER (ME)                                                                                                                                                                                                                                                                                       |
| Cayuga Health System                            | checked by hand   |           2 | CAYUGA MEDICAL CENTER AT ITHACA (NY); SCHUYLER HOSPITAL (NY)                                                                                                                                                                                                                                                                 |
| Cedars-Sinai Health System                      | checked by hand   |           4 | CEDARS-SINAI MARINA HOSPITAL (CA); CEDARS-SINAI MEDICAL CENTER (CA); HUNTINGTON HOSPITAL (CA); TORRANCE MEMORIAL MEDICAL CENTER (CA)                                                                                                                                                                                         |
| ChristianaCare                                  | checked by hand   |           2 | CHRISTIANA CARE HEALTH SYSTEM (DE); UNION HOSPITAL OF CECIL COUNTY (MD)                                                                                                                                                                                                                                                      |
| City of Hope                                    | checked by hand   |           1 | CITY OF HOPE NATIONAL MEDICAL CTR (CA)                                                                                                                                                                                                                                                                                       |
| Cooper University Health Care                   | checked by hand   |           2 | CAPE REGIONAL MEDICAL CENTER (NJ); COOPER UNIVERSITY HOSPITAL (NJ)                                                                                                                                                                                                                                                           |
| DIGNITY HEALTH                                  | ownership records |           2 | ARIZONA SPECIALTY HOSPITAL (AZ); ST. MARYS MEDICAL CENTER (CA)                                                                                                                                                                                                                                                               |
| Dartmouth Health                                | checked by hand   |           1 | VALLEY REGIONAL HOSPITAL (NH)                                                                                                                                                                                                                                                                                                |
| Down East Community Hospital                    | checked by hand   |           2 | CALAIS COMMUNITY HOSPITAL (ME); DOWN EAST COMMUNITY HOSPITAL (ME)                                                                                                                                                                                                                                                            |
| EXCELA HEALTH                                   | checked by hand   |           1 | BUTLER MEMORIAL HOSPITAL (PA)                                                                                                                                                                                                                                                                                                |
| EXCELA HEALTH                                   | ownership records |           1 | CLARION HOSPITAL (PA)                                                                                                                                                                                                                                                                                                        |
| Emory Healthcare                                | checked by hand   |           2 | EMORY JOHNS CREEK HOSPITAL (GA); ST. JOSEPHS OF ATLANTA (GA)                                                                                                                                                                                                                                                                 |
| Emory Healthcare                                | ownership records |           4 | EMORY DECATUR HOSPITAL (GA); EMORY HILLANDALE HOSPITAL (GA); EMORY UNIVERSITY HOSPITAL (GA); EMORY UNIVERSITY HOSPITAL MIDTOWN (GA)                                                                                                                                                                                          |
| Endeavor Health                                 | ownership records |           3 | ENDEAVOR HEALTH CLINICAL OPERATIONS (IL); NORTHWEST COMMUNITY HOSPITAL (IL); SWEDISH COVENANT HEALTH (IL)                                                                                                                                                                                                                    |
| Erlanger Health                                 | ownership records |           1 | MURPHY MEDICAL CENTER (NC)                                                                                                                                                                                                                                                                                                   |
| Escambia County Health Care Authority           | checked by hand   |           2 | ATMORE COMMUNITY HOSPITAL (AL); D W MCMILLAN MEMORIAL HOSPITAL (AL)                                                                                                                                                                                                                                                          |
| FLORIDA HEALTH SCIENCES CENTER INC              | ownership records |           3 | TAMPA GENERAL HOSPITAL (FL); TAMPA GENERAL HOSPITAL CRYSTAL RIVER (FL); TGH BROOKSVILLE (FL)                                                                                                                                                                                                                                 |
| FORREST COUNTY GENERAL HOSPITAL                 | checked by hand   |           1 | WALTHALL COUNTY GENERAL HOSPITAL (MS)                                                                                                                                                                                                                                                                                        |
| FORREST COUNTY GENERAL HOSPITAL                 | ownership records |           6 | FORREST GENERAL HOSPITAL (MS); HIGHLAND COMMUNITY HOSPITAL (MS); JEFFERSON DAVIS GENERAL HOSPITAL (MS); MARION GENERAL HOSPITAL (MS); PEARL RIVER COUNTY HOSPITAL (MS); PERRY COUNTY GENERAL HOSPITAL (MS)                                                                                                                   |
| FRANCISCAN MISSIONARIES OF OUR LADY             | checked by hand   |           2 | OUR LADY OF THE ANGELS HOSPITAL MC (LA); ST. FRANCIS MEDICAL CENTER (LA)                                                                                                                                                                                                                                                     |
| Froedtert ThedaCare Health                      | checked by hand   |           1 | FROEDTERT MEM. LUTHERAN HOSPT. (WI)                                                                                                                                                                                                                                                                                          |
| Froedtert ThedaCare Health                      | ownership records |           3 | COMMUNITY MEMORIAL HOSPITAL (WI); FROEDTERT HLTH NEIGHORHOOD HOSP LLC (WI); ST. JOSEPHS COMM. HOSPT. (WI)                                                                                                                                                                                                                    |
| GREAT RIVER HEALTH SYSTEM INC                   | ownership records |           2 | HENRY COUNTY HEALTH CENTER (IA); SOUTHEAST IOWA REGIONAL MEDICAL CTR (IA)                                                                                                                                                                                                                                                    |
| HACKENSACK MERIDIAN HEALTH INC                  | ownership records |           1 | RARITAN BAY MEDICAL CENTER (NJ)                                                                                                                                                                                                                                                                                              |
| HAWAII HEALTH SYSTEMS CORP                      | checked by hand   |           1 | KAHUKU MEDICAL CENTER (HI)                                                                                                                                                                                                                                                                                                   |
| HEALTHCARE PARTNERS INVESTMENTS LLC             | ownership records |           2 | COMMUNITY HOSPITAL (OK); NORTHWEST SURGICAL HOSPITAL (OK)                                                                                                                                                                                                                                                                    |
| HENDRICK MEDICAL CENTER                         | ownership records |           2 | HENDRICK MEDICAL CENTER (TX); HENDRICK MEDICAL CENTER BROWNWOOD (TX)                                                                                                                                                                                                                                                         |
| HOAG MEMORIAL HOSPITAL PRESBYTERIAN             | ownership records |           2 | HOAG MEMORIAL HOSPITAL PRESBYTERIAN (CA); HOAG ORTHOPEDIC INSTITUTE (CA)                                                                                                                                                                                                                                                     |
| HOSPITAL SISTERS HEALTH SYSTEM                  | checked by hand   |           1 | ST. ELIZABETH HOSPITAL (IL)                                                                                                                                                                                                                                                                                                  |
| Halifax Health                                  | checked by hand   |           2 | HALIFAX MEDICAL CENTER (FL); MEDICAL CENTER OF DELTONA (FL)                                                                                                                                                                                                                                                                  |
| HealthPartners                                  | checked by hand   |           1 | PARK NICOLLET METHODIST HOSPITAL (MN)                                                                                                                                                                                                                                                                                        |
| Heywood Healthcare                              | checked by hand   |           2 | ATHOL MEMORIAL HOSPITAL (MA); HENRY HEYWOOD MEMORIAL HOSPITAL (MA)                                                                                                                                                                                                                                                           |
| Huntsville Hospital Health System               | checked by hand   |           2 | HIGHLANDS MEDICAL CENTER (AL); LINCOLN MEDICAL CENTER (TN)                                                                                                                                                                                                                                                                   |
| Huntsville Hospital Health System               | ownership records |           1 | DEKALB REGIONAL MEDICAL CENTER (AL)                                                                                                                                                                                                                                                                                          |
| INSPIRA HEALTH NETWORK INC                      | ownership records |           2 | INSPIRA MEDICAL CENTER MULLICA HILL (NJ); INSPIRA MEDICAL CENTER VINELAND (NJ)                                                                                                                                                                                                                                               |
| INTEGRIS HEALTH                                 | ownership records |           1 | MCBRIDE CLINIC ORTHOPEDIC HOSPITAL (OK)                                                                                                                                                                                                                                                                                      |
| INTERHEALTH                                     | ownership records |           1 | PIH HEALTH GOOD SAMARITAN HOSPITAL (CA)                                                                                                                                                                                                                                                                                      |
| Ivy Creek Healthcare                            | checked by hand   |           2 | ELMORE COMMUNITY HOSPITAL (AL); LAKE MARTIN COMMUNITY HOSPITAL (AL)                                                                                                                                                                                                                                                          |
| Jefferson Health                                | ownership records |           7 | KENNEDY UNIVERSITY HOSPITAL (NJ); ABINGTON MEMORIAL HOSPITAL (PA); ALBERT EINSTEIN MEDICAL CENTER (PA); EINSTEIN MEDICAL CENTER MONTGOMERY (PA); LANSDALE HOSPITAL (PA); ROTHMAN ORTHOPAEDIC SPECIALTY HOSPIT (PA); THOMAS JEFFERSON UNIV. HOSPITAL (PA)                                                                     |
| KPC HEALTHCARE INC                              | ownership records |           1 | VICTOR VALLEY GLOBAL MEDICAL CENTER (CA)                                                                                                                                                                                                                                                                                     |
| Kaleida Health                                  | checked by hand   |           2 | KALEIDA HEALTH (NY); UPPER ALLEGHENY HEALTH SYSTEM (NY)                                                                                                                                                                                                                                                                      |
| LARKIN HEALTH SYSTEM, LLC                       | ownership records |           2 | LARKIN COMMUNITY HOSPITAL (FL); LARKIN HOSP PALM SPRINGS CAMPUS  LLC (FL)                                                                                                                                                                                                                                                    |
| LCMC HEALTH                                     | ownership records |           1 | WEST JEFFERSON MEDICAL CENTER (LA)                                                                                                                                                                                                                                                                                           |
| LECOM Health                                    | checked by hand   |           2 | CORRY MEMORIAL HOSPITAL (PA); MILLCREEK COMMUNITY HOSPITAL (PA)                                                                                                                                                                                                                                                              |
| LEHIGH VALLEY HEALTH NETWORK                    | checked by hand   |           2 | LEHIGH VALLEY (PA); LEHIGH VALLEY HOSPITAL-HAZLETON (PA)                                                                                                                                                                                                                                                                     |
| LEHIGH VALLEY HEALTH NETWORK                    | ownership records |           3 | LEHIGH VALLEY HOSPITAL - SCHUYLKILL (PA); POCONO MEDICAL CENTER (PA); POCONO MEDICAL CENTER DICKSON CITY (PA)                                                                                                                                                                                                                |
| Luminis Health                                  | checked by hand   |           2 | ANNE ARUNDEL MEDICAL CENTER INC. (MD); DOCTORS COMMUNITY HOSPITAL (MD)                                                                                                                                                                                                                                                       |
| MAIMONIDES MEDICAL CENTER                       | ownership records |           2 | MAIMONIDES MEDICAL CENTER (NY); NY COMMUNITY HOSPITAL OF BROOKLYN (D (NY)                                                                                                                                                                                                                                                    |
| MAINEHEALTH                                     | ownership records |           3 | LINCOLN HOSPITAL (ME); MID COAST HOSPITAL (ME); PENOBSCOT BAY MEDICAL CENTER (ME)                                                                                                                                                                                                                                            |
| MEDICAL FACILITIES USA HOLDINGS INC             | ownership records |           3 | ARKANSAS SURGICAL HOSPITAL (AR); OKLAHOMA SPINE HOSPITAL (OK); SIOUX FALLS SPECIALTY HOSPITAL (SD)                                                                                                                                                                                                                           |
| MEMORIAL HEALTH SYSTEMS                         | ownership records |           1 | DECATUR MEMORIAL HOSPITAL (IL)                                                                                                                                                                                                                                                                                               |
| MEMORIAL HERMANN HEALTH SYSTEM                  | checked by hand   |           1 | MEMORIAL HERMANN FIRST COLONY (TX)                                                                                                                                                                                                                                                                                           |
| MEMORIAL HERMANN HEALTH SYSTEM                  | ownership records |           1 | MEMORIAL HERMANN MEMORIAL CITY MEDIC (TX)                                                                                                                                                                                                                                                                                    |
| MEMORIAL REGIONAL HOSPITAL                      | ownership records |           1 | MEMORIAL REGIONAL HOSPITAL (FL)                                                                                                                                                                                                                                                                                              |
| MERCY HEALTH SYSTEM                             | ownership records |           1 | ST. MARY MEDICAL CENTER (PA)                                                                                                                                                                                                                                                                                                 |
| METHODIST HOSPITALS OF DALLAS                   | ownership records |           1 | METHODIST SOUTHLAKE MEDICAL CENTER (TX)                                                                                                                                                                                                                                                                                      |
| MULTICARE HEALTH SYSTEM                         | checked by hand   |           1 | OVERLAKE HOSPITAL MEDICAL CENTER (WA)                                                                                                                                                                                                                                                                                        |
| MULTICARE HEALTH SYSTEM                         | ownership records |           1 | YAKIMA VALLEY MEMORIAL HOSPITAL (WA)                                                                                                                                                                                                                                                                                         |
| Mayo Clinic                                     | checked by hand   |           1 | MAYO CLINIC FLORIDA (FL)                                                                                                                                                                                                                                                                                                     |
| MediSys Health Network                          | checked by hand   |           2 | FLUSHING HOSPITAL MEDICAL CENTER (NY); JAMAICA HOSPITAL MEDICAL CENTER (NY)                                                                                                                                                                                                                                                  |
| Memorial Health System (Marietta)               | checked by hand   |           3 | MARIETTA MEMORIAL HOSPITAL (OH); SELBY GENERAL HOSPITAL (OH); SISTERSVILLE GENERAL HOSPITAL (WV)                                                                                                                                                                                                                             |
| Mercy                                           | ownership records |           1 | MERCY SPECIALTY HOSPITAL - SOUTHEAST (KS)                                                                                                                                                                                                                                                                                    |
| Mount Sinai Health System                       | checked by hand   |           5 | MOUNT SINAI HEALTH SYSTEM-BETH ISRAE (NY); MOUNT SINAI HOSPITAL (NY); MOUNT SINAI ST. LUKES ROOSEVELT HOSP (NY); NEW YORK EYE AND EAR INFIRMARY (NY); SOUTH NASSAU COMMUNITIES HOSPITAL (NY)                                                                                                                                 |
| NORTHEAST MONTANA HEALTH SERVICES INC           | ownership records |           2 | NORTHEAST MONTANA HEALTH SERVICES (MT); NORTHEAST MONTANA HEALTHCARE-POPLAR (MT)                                                                                                                                                                                                                                             |
| NORTHSIDE HOSPITAL INC                          | ownership records |           5 | NORTHSIDE HOSPITAL (GA); NORTHSIDE HOSPITAL - DULUTH (GA); NORTHSIDE HOSPITAL - GWINNETT (GA); NORTHSIDE HOSPITAL FORSYTH (GA); NORTHSIDE HOSPITAL-CHEROKEE  INC. (GA)                                                                                                                                                       |
| NORTHWESTERN MEMORIAL HEALTHCARE                | ownership records |           1 | DELNOR-COMMUNITY HOSPITAL (IL)                                                                                                                                                                                                                                                                                               |
| NORTON HEALTHCARE - INDIANA, INC                | ownership records |           1 | CLARK MEMORIAL HOSPITAL (IN)                                                                                                                                                                                                                                                                                                 |
| NUTEX HEALTH HOLDCO LLC                         | ownership records |           2 | EAST VALLEY ER AND HOSPITAL (AZ); ALEXANDRIA HOSPITAL LLC (LA)                                                                                                                                                                                                                                                               |
| NewYork-Presbyterian                            | checked by hand   |           3 | NEW YORK PRESBYTERIAN HOSPITAL (NY); NEW YORK PRESBYTERIAN HUDSON VALLEY (NY); NEWYORK-PRESBYTERIAN/QUEENS (NY)                                                                                                                                                                                                              |
| North Star Health Alliance                      | checked by hand   |           2 | CARTHAGE AREA HOSPITAL (NY); CLAXTON HEPBURN MEDICAL CENTER (NY)                                                                                                                                                                                                                                                             |
| Northeast Georgia Health System                 | checked by hand   |           4 | NGMC BARROW (GA); NGMC HABERSHAM (GA); NGMC LUMPKIN  LLC (GA); NORTHEAST GEORGIA MEDICAL CENTER (GA)                                                                                                                                                                                                                         |
| OHIO STATE UNIVERSITY                           | ownership records |           2 | ARTHUR G JAMES CANCER HOSPITAL (OH); THE OHIO STATE UNIVERSITY HOSPITAL (OH)                                                                                                                                                                                                                                                 |
| OHIOHEALTH                                      | checked by hand   |           1 | MORROW COUNTY HOSPITAL (OH)                                                                                                                                                                                                                                                                                                  |
| OHIOHEALTH                                      | ownership records |           2 | SOUTHEASTERN OHIO REG MED CTR (OH); VAN WERT COUNTY HOSPITAL (OH)                                                                                                                                                                                                                                                            |
| Owensboro Health                                | checked by hand   |           3 | MUHLENBERG COMMUNITY HOSPITAL (KY); OWENSBORO HEALTH REGIONAL HOSPITAL (KY); OWENSBORO HEALTH TWIN LAKES MEDICAL (KY)                                                                                                                                                                                                        |
| PROVIDENCE HEALTH SERVICES                      | checked by hand   |           1 | GRACE MEDICAL CENTER (TX)                                                                                                                                                                                                                                                                                                    |
| PUBLIC HOSPITAL DIST NO 1 SKAGIT                | ownership records |           2 | CASCADE VALLEY HOSPITAL (WA); PHD#1  DBA SKAGIT VALLEY HOSPITAL (WA)                                                                                                                                                                                                                                                         |
| QUORUM HEALTH CORPORATION                       | ownership records |           1 | FANNIN REGIONAL HOSPITAL (GA)                                                                                                                                                                                                                                                                                                |
| RECTOR & VISITORS OF THE UNIVERSITY OF VIRGINIA | ownership records |           4 | CULPEPER (VA); UNIVERSITY OF VIRGINIA MEDICAL CENTE (VA); UVA EEALTH PRINCE WILLIAM MEDICAL (VA); UVA HEALTH HAYMARKET MEDICAL CENTER (VA)                                                                                                                                                                                   |
| RURAL WELLNESS HEALTHCARE LLC                   | checked by hand   |           1 | FAIRFAX COMMUNITY HOSPITAL (OK)                                                                                                                                                                                                                                                                                              |
| RURAL WELLNESS HEALTHCARE LLC                   | ownership records |           2 | PHYSICIANS HOSPITAL AT ANADARKO (OK); STROUD REGIONAL MEDICAL CENTER (OK)                                                                                                                                                                                                                                                    |
| RUSH HEALTH SYSTEMS INC                         | ownership records |           1 | OCHSNER AMERICAN LEGION HOSPITAL (LA)                                                                                                                                                                                                                                                                                        |
| RWJBARNABAS HEALTH                              | checked by hand   |           1 | TRINITAS HOSPITAL (NJ)                                                                                                                                                                                                                                                                                                       |
| SANFORD                                         | ownership records |           1 | SANFORD BAGLEY MEDICAL CENTER (MN)                                                                                                                                                                                                                                                                                           |
| SARAH BUSH LINCOLN HEALTH CENTER                | ownership records |           2 | FAYETTE COUNTY HOSPITAL (IL); SARAH BUSH LINCOLN HEALTH CENTER (IL)                                                                                                                                                                                                                                                          |
| SELF REGIONAL HEALTHCARE                        | ownership records |           2 | EDGEFIELD COUNTY HEALTHCARE (SC); SELF REGIONAL HEALTHCARE (SC)                                                                                                                                                                                                                                                              |
| SINGING RIVER HEALTH SYSTEM                     | ownership records |           2 | SINGING RIVER GULFPORT (MS); SINGING RIVER HEALTH SYSTEM (MS)                                                                                                                                                                                                                                                                |
| SOUTH GEORGIA MEDICAL CENTER INC                | ownership records |           3 | SGMC  LANIER CAMPUS (GA); SGMC BERRIEN CAMPUS (GA); SOUTH GEORGIA MEDICAL CENTER (GA)                                                                                                                                                                                                                                        |
| SOUTHEAST ALASKA REGIONAL HEALTH CONSORTIUM     | ownership records |           1 | WRANGELL MEDICAL CENTER (AK)                                                                                                                                                                                                                                                                                                 |
| SOUTHEAST GEORGIA HEALTH SYSTEM, INC            | ownership records |           2 | SGHS - BRUNSWICK CAMPUS (GA); SGHS - CAMDEN CAMPUS (GA)                                                                                                                                                                                                                                                                      |
| SOUTHWEST MISSISSIPPI REGIONAL MEDICAL CENTER   | ownership records |           2 | LAWRENCE COUNTY HOSPITAL (MS); SOUTHWEST MS REGIONAL MED CENTER (MS)                                                                                                                                                                                                                                                         |
| SSM Health                                      | ownership records |           1 | SSM HEALTH ST. AGNES HOSPITAL (WI)                                                                                                                                                                                                                                                                                           |
| ST LUKES HEALTH NETWORK INC                     | ownership records |           9 | ST LUKES WARREN HOSPITAL (NJ); GEISINGER STLUKES (PA); MINERS MEMORIAL MEDICAL CENTER (PA); QUAKERTOWN COMMUNITY HOSPITAL (PA); ST LUKE HOSPITAL ANDERSON CAMPUS (PA); ST LUKES HOSPITAL - EASTON CAMPUS (PA); ST LUKES HOSPITAL-CARBON CAMPUS (PA); ST. LUKES HOSPITAL (PA); ST. LUKES HOSPITAL - MONROE CAMPUS (PA)        |
| ST THOMAS HEALTH SERVICES                       | checked by hand   |           1 | THE CENTER FOR SPINAL SURGERY (TN)                                                                                                                                                                                                                                                                                           |
| STORMONT-VAIL HEALTHCARE INC                    | ownership records |           2 | STORMONT VAIL - FLINT HILLS (KS); STORMONT-VAIL REGIONAL HEALTH CENTER (KS)                                                                                                                                                                                                                                                  |
| Samaritan Health (Watertown)                    | checked by hand   |           2 | CLIFTON-FINE HOSPITAL (NY); SAMARITAN MEDICAL CENTER (NY)                                                                                                                                                                                                                                                                    |
| Sinai Chicago                                   | checked by hand   |           2 | HOLY CROSS HOSPITAL (IL); MOUNT SINAI HOSPITAL MEDICAL CENTER (IL)                                                                                                                                                                                                                                                           |
| St. Luke's Hospital (Chesterfield)              | checked by hand   |           2 | ST. LUKES DES PERES HOSPITAL (MO); ST. LUKES HOSPITAL (MO)                                                                                                                                                                                                                                                                   |
| Stanford Health Care                            | checked by hand   |           2 | STANFORD HEALTH CARE (CA); STANFORD HEALTH CARE TRI-VALLEY (CA)                                                                                                                                                                                                                                                              |
| State University of New York                    | checked by hand   |           3 | STONY BROOK UNIVERSITY HOSPITAL (NY); UNIVERSITY HOSPITAL AT DOWNSTATE (NY); UNIVERSITY HOSPITAL AT SYRACUSE (NY)                                                                                                                                                                                                            |
| T.J. Regional Health                            | checked by hand   |           2 | T.J. SAMSON COMMUNITY HOSPITAL (KY); TJ HEALTH COLUMBIA (KY)                                                                                                                                                                                                                                                                 |
| TENET HEALTHCARE CORPORATION                    | checked by hand   |           4 | AZ SPINE & JOINT HOSPITAL (AZ); SURGICAL INSTITUTE OF READING (PA); FOUNDATION SURGICAL OF SAN ANTONIO (TX); TOPS SURGICAL SPECIALTY HOSPITAL (TX)                                                                                                                                                                           |
| TERREBONNE PARISH HOSPITAL SERVICE DISTRICT #1  | checked by hand   |           1 | PHYSICIANS MEDICAL CENTER (LA)                                                                                                                                                                                                                                                                                               |
| TERREBONNE PARISH HOSPITAL SERVICE DISTRICT #1  | ownership records |           1 | TERREBONNE GENERAL HEALTH SYSTEM (LA)                                                                                                                                                                                                                                                                                        |
| TEXAS HEALTH RESOURCES                          | ownership records |           3 | TEXAS HEALTH HEART & VASCULAR HOSP (TX); TEXAS HEALTH HOSPITAL FRISCO (TX); USMD HOSPITAL OF ARLINGTON (TX)                                                                                                                                                                                                                  |
| THE EAST ALABAMA HEALTH CARE AUTHORITY          | ownership records |           2 | EAMC-LANIER (AL); EAST ALABAMA MEDICAL CENTER (AL)                                                                                                                                                                                                                                                                           |
| THE GUTHRIE CLINIC                              | checked by hand   |           1 | CORNING HOSPITAL (NY)                                                                                                                                                                                                                                                                                                        |
| THE UNIVERSITY OF CHICAGO MEDICAL CENTER        | checked by hand   |           1 | INGALLS MEMORIAL HOSPITAL (IL)                                                                                                                                                                                                                                                                                               |
| THE UNIVERSITY OF CHICAGO MEDICAL CENTER        | ownership records |           2 | UNIVERSITY OF CHICAGO HOSPITALS (IL); UCHICAGO MEDICINE NORTHWEST INDIANA (IN)                                                                                                                                                                                                                                               |
| TIFT REGIONAL HEALTH SYSTEM INC                 | ownership records |           2 | SOUTHWELL MEDICAL (GA); TIFT REGIONAL MEDICAL CENTER (GA)                                                                                                                                                                                                                                                                    |
| TRINITY HEALTH                                  | checked by hand   |           2 | FRESNO SURGICAL HOSPITAL (CA); SIOUXLAND SURGERY CENTER (SD)                                                                                                                                                                                                                                                                 |
| TRINITY HEALTH                                  | ownership records |           2 | MERCY MEDICAL CENTER - NEW HAMPTON (IA); ST JOSEPH MERCY HOSPITAL ANN ARBOR (MI)                                                                                                                                                                                                                                             |
| Tanner Health System                            | checked by hand   |           4 | TANNER MEDICAL CENTER ALABAMA  INC. (AL); HIGGINS GENERAL HOSPITAL (GA); TANNER MEDICAL CENTER (GA); TANNER MEDICAL CENTER-VILLA RICA (GA)                                                                                                                                                                                   |
| TidalHealth                                     | checked by hand   |           2 | NANTICOKE MEMORIAL HOSPITAL (DE); TIDALHEALTH PENINSULA REGIONAL INC (MD)                                                                                                                                                                                                                                                    |
| TriHealth                                       | checked by hand   |           1 | MCCULLOUGH-HYDE MEMORIAL HOSPITAL (OH)                                                                                                                                                                                                                                                                                       |
| UAB Health System                               | checked by hand   |           3 | CALLAHAN EYE FOUNDATION HOSP (AL); UAB MEDICAL WEST (AL); UNIVERSITY OF ALABAMA HOSPITAL (AL)                                                                                                                                                                                                                                |
| UF Health                                       | checked by hand   |           1 | SHANDS JACKSONVILLE MEDICAL CENTER (FL)                                                                                                                                                                                                                                                                                      |
| UF Health                                       | ownership records |           2 | FLAGLER HOSPITAL (FL); UF HEALTH SHANDS (FL)                                                                                                                                                                                                                                                                                 |
| UK HealthCare                                   | ownership records |           2 | KINGS DAUGHTERS MEDICAL CENTER (KY); KINGS DAUGHTERS MED CENTER OHIO (OH)                                                                                                                                                                                                                                                    |
| UMass Memorial Health                           | checked by hand   |           1 | UMASS MEMORIAL MEDICAL CENTER (MA)                                                                                                                                                                                                                                                                                           |
| UMass Memorial Health                           | ownership records |           4 | HARRINGTON MEMORIAL HOSPITAL (MA); HEALTHALLIANCE-CLINTON (MA); MARLBOROUGH HOSPITAL (MA); MILFORD REGIONAL MEDICAL CENTER  INC (MA)                                                                                                                                                                                         |
| UNC Health Appalachian                          | checked by hand   |           2 | CHARLES A. CANNON MEMORIAL HOSPITAL (NC); WATAUGA MEDICAL CENTER (NC)                                                                                                                                                                                                                                                        |
| UNIVERSITY OF KANSAS HEALTH SYSTEM              | ownership records |           1 | LIBERTY HOSPITAL (MO)                                                                                                                                                                                                                                                                                                        |
| UNIVERSITY OF VERMONT HEALTH NETWORK            | checked by hand   |           1 | CHAMPLAIN VALLEY PHYSICIANS HOSPITAL (NY)                                                                                                                                                                                                                                                                                    |
| UPMC                                            | checked by hand   |           1 | UPMC HORIZON HOSPITAL (PA)                                                                                                                                                                                                                                                                                                   |
| UPMC                                            | ownership records |           1 | UPMC-WESTERN MARYLAND CORP (MD)                                                                                                                                                                                                                                                                                              |
| UR MEDICINE                                     | checked by hand   |           6 | FREDRICK FERRIS THOMPSON HOSPITAL (NY); GENEVA GENERAL HOSPITAL (NY); HIGHLAND HOSPITAL (NY); JONES MEMORIAL HOSPITAL (NY); SOLDIERS & SAILORS MEMORIAL HOSPITAL (NY); STRONG MEMORIAL HOSPITAL (NY)                                                                                                                         |
| UW Health                                       | checked by hand   |           2 | SWEDISHAMERICAN HOSPITAL (IL); UNIVERSITY OF WI HOSPITALS & CLINICS (WI)                                                                                                                                                                                                                                                     |
| United Health Services                          | checked by hand   |           3 | CHENANGO MEMORIAL HOSPITAL (NY); DELAWARE VALLEY HOSPITAL (NY); UHS HOSPITALS (NY)                                                                                                                                                                                                                                           |
| UnityPoint Health                               | ownership records |           1 | THE FINLEY HOSPITAL (IA)                                                                                                                                                                                                                                                                                                     |
| University of California                        | checked by hand   |           2 | SAINT FRANCIS MEMORIAL HOSPITAL (CA); UCSF MEDICAL CENTER (CA)                                                                                                                                                                                                                                                               |
| University of Michigan Health                   | ownership records |           2 | METROPOLITAN HOSPITAL (MI); UNIV OF MI HOSPITALS & HLTH CTRS (MI)                                                                                                                                                                                                                                                            |
| University of Texas System                      | checked by hand   |           4 | THE UNIVERSITY OF TEXAS MEDICAL BR. (TX); UT HEALTH CENTER AT TYLER (TX); UT MD ANDERSON CANCER CENTER (TX); UT SOUTHWESTERN UNIVERSITY HOSP (TX)                                                                                                                                                                            |
| VALLEY MEDICAL FACILITIES, INC.                 | ownership records |           2 | HERITAGE VALLEY BEAVER (PA); HERITAGE VALLEY SEWICKLEY (PA)                                                                                                                                                                                                                                                                  |
| VIA CHRISTI HEALTH                              | ownership records |           2 | KANSAS SURGERY & RECOVERY CENTER (KS); WAMEGO HOSPITAL ASSOCIATION (KS)                                                                                                                                                                                                                                                      |
| Vandalia Health                                 | checked by hand   |           1 | DAVIS MEMORIAL HOSPITAL (WV)                                                                                                                                                                                                                                                                                                 |
| Vandalia Health                                 | ownership records |           1 | CHARLESTON SURGICAL HOSPITAL (WV)                                                                                                                                                                                                                                                                                            |
| WELLSTAR HEALTH SYSTEM                          | checked by hand   |           1 | AU MEDICAL CENTER  INC (GA)                                                                                                                                                                                                                                                                                                  |
| WMCHealth                                       | checked by hand   |           3 | HEALTHALLIANCE HOSPITAL MARYS AVE CA (NY); MARGARETVILLE HOSPITAL (NY); WESTCHESTER MEDICAL CENTER (NY)                                                                                                                                                                                                                      |
| WVUHS                                           | checked by hand   |           2 | JEFFERSON MEMORIAL HOSPITAL (WV); WHEELING HOSPITAL (WV)                                                                                                                                                                                                                                                                     |

## Home offices that are not a parent

Checked by hand: `systems.not_members` in config.yaml, which gives the sources.

| hospital                                  | home office filed                   | why it is not a parent                                                                                         | system now    |
|:------------------------------------------|:------------------------------------|:---------------------------------------------------------------------------------------------------------------|:--------------|
| SAN CARLOS APACHE HEALTHCARE CORP (AZ)    | PHOENIX AREA OFFICE                 | Owned and run by the San Carlos Apache Tribe, not the Indian Health Service                                    | (independent) |
| CHEROKEE REGIONAL MEDICAL CENTER (IA)     | ST LUKES HEALTH SYSTEM INC          | Owned by its community members, UnityPoint only manages it                                                     | (independent) |
| COMPASS MEMORIAL HEALTHCARE (IA)          | ST. LUKES HEALTHCARE                | A network affiliate of UnityPoint, not one of its own hospitals                                                | (independent) |
| VIRGINIA GAY HOSPITAL (IA)                | ST LUKES HEALTHCARE                 | Independent, a network affiliate of UnityPoint                                                                 | (independent) |
| FERRELL HOSPITAL (IL)                     | DEACONESS HEALTH SYSTEM             | Independent, Deaconess provides management services                                                            | (independent) |
| TOUCHETTE REGIONAL HOSPITAL (IL)          | SOUTHERN ILLINOIS HEALTHCARE        | Its parent is Southern Illinois Healthcare Foundation, a health center group, not Southern Illinois Healthcare | (independent) |
| ATCHISON HOSPITAL ASSOCIATION (KS)        | AMBERWELL HEALTH LLC                | Amberwell Health is an affiliation and owns neither hospital                                                   | (independent) |
| CLOUD COUNTY HEALTH CENTER (KS)           | SALINA REGIONAL                     | Salina Regional only manages it                                                                                | (independent) |
| HIAWATHA COMMUNITY HOSPITAL (KS)          | AMBERWELLHEALTH LLC                 | Amberwell Health is an affiliation and owns neither hospital                                                   | (independent) |
| LINDSBORG COMMUNITY HOSPITAL (KS)         | SALINA REGIONAL                     | Salina Regional only manages it                                                                                | (independent) |
| MEMORIAL HOSPITAL - ABILENE (KS)          | SALINA REGIONAL HEALTH CENTER  INC. | Salina Regional only manages it                                                                                | (independent) |
| SEDAN CITY HOSPITAL (KS)                  | ST JOHN HEALTH SYSTEM               | Owned by the City of Sedan, Jane Phillips Medical Center only manages it                                       | (independent) |
| LIVINGSTON HOSPITAL (KY)                  | DEACONESS HEALTH SYSTEM             | Independent, Deaconess provides management services                                                            | (independent) |
| SLIDELL MEMORIAL HOSPITAL (LA)            | OCHSNER HEALTH                      | Owned by a public hospital district, Ochsner has a joint operating agreement                                   | (independent) |
| CITIZENS MEMORIAL HOSPITAL DISTRICT (MO)  | CITIZENS MEMORIAL HOSPITAL DISTRICT | A public hospital district of its own, which only manages Ellett Memorial                                      | (independent) |
| ELLETT MEMORIAL HOSPITAL (MO)             | CITIZENS MEMORIAL HOSPITAL DISTRICT | Citizens Memorial only manages it                                                                              | (independent) |
| CENTRAL MONTANA MEDICAL CENTER (MT)       | BILLINGS CLINIC                     | Billings Clinic is paid to manage it and names a minority of the board                                         | (independent) |
| GLENDIVE MEDICAL CENTER INC (MT)          | BILLINGS CLINIC HOME OFFICE         | Billings Clinic is paid to manage it and names two board members                                               | (independent) |
| KIMBALL COUNTY HOSPITAL (NE)              | REGIONAL WEST HEALTH SERVICES       | Owned by the county, Regional West has a joint operating agreement                                             | (independent) |
| PAWNEE COUNTY MEMORIAL HOSPITAL (NE)      | CHI HEALTH                          | Owned by Pawnee County, CHI Health is a network partner                                                        | (independent) |
| THAYER COUNTY HEALTH SERVICES (NE)        | CHI HEALTH                          | Owned by Thayer County, CHI Health is a network partner                                                        | (independent) |
| CATHOLIC MEDICAL CENTER (NH)              | GRANITEONE HEALTH                   | GraniteOne Health ended before 2025 (HCA bought the hospital on February 1, 2025)                              | (independent) |
| HUGGINS HOSPITAL (NH)                     | GRANITEONE HEALTH                   | GraniteOne Health ended before 2025                                                                            | (independent) |
| MONADNOCK COMMUNITY HOSPITAL (NH)         | GRANITEONE HEALTH                   | GraniteOne Health ended before 2025                                                                            | (independent) |
| BEAVER COUNTY MEMORIAL HOSPITAL (OK)      | SSM HEALTH CARE OKLAHOMA            | A county authority, SSM Health only manages it                                                                 | (independent) |
| EASTERN OKLAHOMA MEDICAL CENTER (OK)      | NORTHEASTERN HEALTH SYSTEM          | Owned by Leflore County, Tahlequah Hospital Authority only manages it                                          | (independent) |
| HARPER COUNTY COMMUNITY HOSPITAL (OK)     | SSM HEALTH CARE OKLAHOMA            | Owned by Harper County, SSM Health only manages it                                                             | (independent) |
| SEQUOYAH COUNTY CITY OF SALLISAW HOS (OK) | NORTHEASTERN HEALTH SYSTEM          | A public trust whose board the city of Sallisaw appoints, Tahlequah Hospital Authority only manages it         | (independent) |
| COULEE MEDICAL CENTER (WA)                | GRAND COLUMBIA HEALTH ALLIANCE      | A public hospital district of its own, in a shared-services alliance                                           | (independent) |
| QUINCY VALLEY MEDICAL CENTER (WA)         | GRAND COLUMBIA HEALTH ALLIANCE      | A public hospital district of its own, in a shared-services alliance                                           | (independent) |

## Hospitals that filed the same balance sheet

Several large balance sheet figures agree, apart from rounding (see `metrics.shared_balance_sheet_is_missing` in config.yaml), so the figures cover all of them. Every line where any of them reports an amount is treated as missing, and the hospitals count as one system. Excluded facility types are compared too (PH psychiatric, CH children's, LTCH long-term care, RH rehabilitation); sharing with one of those alone does not make a hospital a system member.

| system_name                           |   hospitals | names                                                                                                                                                                                                                                          | also_filed_by_excluded_hospital          | system_known_only_from_this   |
|:--------------------------------------|------------:|:-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:-----------------------------------------|:------------------------------|
| ADVOCATE HEALTH CARE                  |           6 | ADVOCATE CHRIST HOSPITAL (IL); ADVOCATE GOOD SAMARITAN HOSPITAL (IL); ADVOCATE LUTHERAN GENERAL HOSPITAL (IL); ADVOCATE NORTH SIDE HEALTH NETWORK (IL); ADVOCATE SOUTHLAND HEALTH NETWORK (IL); CONDELL MEDICAL CENTER (IL)                    |                                          | no                            |
| ALAMEDA HEALTH SYSTEM                 |           2 | ALAMEDA HEALTH SYSTEM (CA); ALAMEDA HOSPITAL (CA)                                                                                                                                                                                              |                                          | no                            |
| ARKANSAS HEART HOSPITAL LLC           |           2 | ARKANSAS HEART HOSPITAL (AR); ENCORE MEDICAL CENTER (AR)                                                                                                                                                                                       |                                          | no                            |
| ASCENSION MICHIGAN HOME OFFICE        |           1 | ASCENSION BORGESS HOSPITAL (MI)                                                                                                                                                                                                                | BORGESS-PIPP HEALTH CENTER (LTCH)        | no                            |
| BAYHEALTH MEDICAL CENTER INC          |           2 | BAYHEALTH HOSPITAL  KENT CAMPUS (DE); BAYHEALTH HOSPITAL  SUSSEX CAMPUS (DE)                                                                                                                                                                   |                                          | no                            |
| BJC HealthCare                        |           2 | PARKLAND HEALTH CENTER - FARMINGTON (MO); PARKLAND HLTH CTR - BONNE TERRE (MO)                                                                                                                                                                 |                                          | no                            |
| GENERAL HEALTH SYSTEM                 |           2 | BATON ROUGE GENERAL (LA); THE GENERAL (LA)                                                                                                                                                                                                     |                                          | no                            |
| GREATER HUDSON VALLEY HEALTH SYSTEM   |           2 | GARNET HEALTH MEDICAL CENTER - CATSK (NY); GARNET HEALTH MEDICAL CENTER - CATSK (NY)                                                                                                                                                           |                                          | no                            |
| HACKENSACK MERIDIAN HEALTH INC        |           5 | BAYSHORE MEDICAL CENTER (NJ); HMH -OCEAN UNIVERSITY MEDICAL CENTER (NJ); JERSEY SHORE UNIVERSITY MED CTR (NJ); JFK UNIVERSITY MEDICAL CENTER (NJ); RIVERVIEW MEDICAL CENTER (NJ)                                                               |                                          | no                            |
| HENRY FORD HEALTH SYSTEM              |           2 | HENRY FORD HOSPITAL (MI); HENRY FORD WEST BLOOMFIELD HOSPITAL (MI)                                                                                                                                                                             |                                          | no                            |
| INSPIRA HEALTH NETWORK INC            |           2 | INSPIRA MEDICAL CENTER MULLICA HILL (NJ); INSPIRA MEDICAL CENTER VINELAND (NJ)                                                                                                                                                                 |                                          | no                            |
| MARSHFIELD CLINIC HEALTH SYSTEM       |           6 | MARSHFIELD MEDICAL CENTER (WI); MARSHFIELD MEDICAL CENTER - RIVER RE (WI); MARSHFIELD MEDICAL CENTER WESTON (WI); MARSHFIELD MEDICAL CENTER-EAU CLAIRE (WI); MARSHFIELD MEDICAL CENTER-LADYSMITH (WI); MARSHFIELD MEDICAL CENTER-MINOCQUA (WI) |                                          | no                            |
| MAUI HEALTH SYSTEM A KAISER FOUNDATI  |           3 | KULA HOSPITAL (HI); LANAI COMMUNITY HOSPITAL (HI); MAUI MEMORIAL MEDICAL CENTER (HI)                                                                                                                                                           |                                          | no                            |
| MERCY HOME OFFICE                     |           2 | MERCY HEALTH SYSTEM CORPORATION (WI); MERCY WALWORTH HOSPITAL (WI)                                                                                                                                                                             |                                          | no                            |
| NORTHEAST MONTANA HEALTH SERVICES INC |           2 | NORTHEAST MONTANA HEALTH SERVICES (MT); NORTHEAST MONTANA HEALTHCARE-POPLAR (MT)                                                                                                                                                               |                                          | no                            |
| SOUTH GEORGIA MEDICAL CENTER INC      |           3 | SGMC  LANIER CAMPUS (GA); SGMC BERRIEN CAMPUS (GA); SOUTH GEORGIA MEDICAL CENTER (GA)                                                                                                                                                          |                                          | no                            |
| SUTTER HEALTH                         |           3 | CALIFORNIA PACIFIC MEDICAL CENTER (CA); CPMC - MISSION BERNAL CAMPUS (CA); CPMC-R.K. DAVIES MEDICAL CENTER (CA)                                                                                                                                |                                          | no                            |
| SUTTER HEALTH                         |           2 | ALTA BATES MEDICAL CENTER (CA); SUMMIT MEDICAL CENTER (CA)                                                                                                                                                                                     |                                          | no                            |
| SUTTER HEALTH                         |           2 | MILLS PENINSULA MEDICAL CENTER (CA); SUTTER MATERNITY & SURGERY CENTER (CA)                                                                                                                                                                    |                                          | no                            |
| SUTTER HEALTH                         |           1 | SUTTER MEDICAL CENTER - SACRAMENTO (CA)                                                                                                                                                                                                        | SUTTER CENTER FOR PSYCHIATRY (PH)        | no                            |
| TRINITY REGIONAL HEALTH SYSTEM        |           2 | TRINITY BETTENDORF (IA); TRINITY ROCK ISLAND (IL)                                                                                                                                                                                              |                                          | no                            |
| UMMS                                  |           1 | UPPER CHESAPEAKE MEDICAL CENTER (MD)                                                                                                                                                                                                           | UPPER CHESAPEAKE BEHAVIORAL HEALTH (PH)  | no                            |
| UMass Memorial Health                 |           2 | HARRINGTON MEMORIAL HOSPITAL (MA); HEALTHALLIANCE-CLINTON (MA)                                                                                                                                                                                 |                                          | no                            |
| UNIVERSITY HOSPITALS HEALTH SYSTEM    |           1 | UH CLEVELAND MEDICAL CENTER (OH)                                                                                                                                                                                                               | RAINBOW BABIES & CHILDRENS HOSPITAL (CH) | no                            |
| WAKE COUNTY HOSPITAL SYSTEM           |           2 | WAKE MED CARY HOSPITAL (NC); WAKEMED RALEIGH CAMPUS (NC)                                                                                                                                                                                       |                                          | no                            |

## By state

| state   |   hospitals |   system_members |   interest assumed zero |   interest booked |   interest estimated |   interest missing |
|:--------|------------:|-----------------:|------------------------:|------------------:|---------------------:|-------------------:|
| AK      |          21 |               15 |                       5 |                 5 |                    4 |                  7 |
| AL      |          85 |               53 |                      11 |                48 |                   17 |                  9 |
| AR      |          75 |               42 |                      14 |                46 |                    9 |                  6 |
| AZ      |          79 |               61 |                      11 |                28 |                   27 |                 13 |
| CA      |         316 |              242 |                      48 |               149 |                   59 |                 60 |
| CO      |          83 |               47 |                       1 |                50 |                   25 |                  7 |
| CT      |          27 |               20 |                       2 |                13 |                    5 |                  7 |
| DC      |           6 |                4 |                       4 |                 1 |                    0 |                  1 |
| DE      |           6 |                5 |                       0 |                 5 |                    1 |                  0 |
| FL      |         181 |              157 |                      17 |                64 |                   43 |                 57 |
| GA      |         127 |               87 |                      22 |                74 |                   21 |                 10 |
| HI      |          20 |               19 |                       7 |                 8 |                    3 |                  2 |
| IA      |         112 |               77 |                      20 |                76 |                   12 |                  4 |
| ID      |          43 |               23 |                       8 |                32 |                    2 |                  1 |
| IL      |         170 |              119 |                      46 |                78 |                   30 |                 16 |
| IN      |         114 |               83 |                      28 |                41 |                   38 |                  7 |
| KS      |         130 |               40 |                      23 |                69 |                   26 |                 12 |
| KY      |          88 |               68 |                      37 |                24 |                   13 |                 14 |
| LA      |         110 |               49 |                      16 |                69 |                   16 |                  9 |
| MA      |          60 |               50 |                       4 |                44 |                    6 |                  6 |
| MD      |          43 |               37 |                       0 |                13 |                   22 |                  8 |
| ME      |          33 |               24 |                       1 |                24 |                    5 |                  3 |
| MI      |         127 |              101 |                      25 |                66 |                   16 |                 20 |
| MN      |         123 |               83 |                      18 |                70 |                   22 |                 13 |
| MO      |          99 |               60 |                      20 |                54 |                   16 |                  9 |
| MS      |          92 |               52 |                      11 |                40 |                   30 |                 11 |
| MT      |          61 |               28 |                       6 |                44 |                    5 |                  6 |
| NC      |         100 |               83 |                      29 |                38 |                   20 |                 13 |
| ND      |          44 |               22 |                       3 |                29 |                    4 |                  8 |
| NE      |          88 |               27 |                      12 |                59 |                   13 |                  4 |
| NH      |          26 |               20 |                       1 |                18 |                    4 |                  3 |
| NJ      |          61 |               47 |                       8 |                42 |                    9 |                  2 |
| NM      |          40 |               25 |                      12 |                13 |                    6 |                  9 |
| NV      |          35 |               24 |                       5 |                12 |                    7 |                 11 |
| NY      |         153 |              116 |                      17 |                99 |                   26 |                 11 |
| OH      |         149 |              112 |                      49 |                55 |                   26 |                 19 |
| OK      |         117 |               75 |                      35 |                65 |                    8 |                  9 |
| OR      |          57 |               40 |                       4 |                31 |                    9 |                 13 |
| PA      |         149 |              132 |                      27 |                56 |                   53 |                 13 |
| RI      |          10 |                9 |                       3 |                 6 |                    1 |                  0 |
| SC      |          53 |               46 |                      14 |                16 |                    7 |                 16 |
| SD      |          58 |               34 |                      13 |                31 |                    6 |                  8 |
| TN      |          93 |               81 |                      22 |                37 |                   23 |                 11 |
| TX      |         366 |              233 |                     100 |               152 |                   60 |                 54 |
| UT      |          45 |               34 |                       2 |                28 |                    5 |                 10 |
| VA      |          72 |               66 |                      22 |                14 |                   22 |                 14 |
| VT      |          14 |                5 |                       0 |                11 |                    3 |                  0 |
| WA      |          86 |               43 |                      12 |                53 |                   15 |                  6 |
| WI      |         123 |               97 |                      31 |                52 |                   24 |                 16 |
| WV      |          46 |               38 |                       6 |                22 |                   16 |                  2 |
| WY      |          26 |                8 |                       2 |                21 |                    1 |                  2 |

## Flags

| flag                                                                                            |   hospitals |
|:------------------------------------------------------------------------------------------------|------------:|
| non-operating income capped at its 3-year average in headroom                                   |        1842 |
| values taken from newer HCRIS version                                                           |        1529 |
| interest not reported                                                                           |        1368 |
| interest estimated from long-term debt (median reported rate)                                   |         841 |
| interest assumed zero (none reported, no debt on balance sheet)                                 |         834 |
| loan principal estimated from long-term debt (none reported)                                    |         660 |
| interest missing (headroom cannot be calculated)                                                |         572 |
| negative net assets                                                                             |         532 |
| loan principal estimated from booked interest (no usable debt figure)                           |         468 |
| negative cash                                                                                   |         378 |
| long-term debt unusable (negative component)                                                    |         212 |
| no balance sheet                                                                                |         113 |
| partial year scaled to 12 months                                                                |         108 |
| balance sheet is shared with other hospitals, treated as missing                                |          60 |
| no patient days reported                                                                        |          51 |
| interest negative, unusable                                                                     |          45 |
| short-term notes negative, unusable                                                             |          32 |
| non-operating income not capped (fewer than 3 years)                                            |          18 |
| net patient revenue zero or negative as filed, treated as missing (stress test cannot be run)   |           6 |
| revenue and expenses do not fit together, income treated as missing (stress test cannot be run) |           5 |
| other income not itemised (left out of operating revenue)                                       |           1 |

## Years whose revenue and expenses do not fit

Revenue / expenses is more than 2 times every other year's and above 1.5. That year's patient revenue and net income are treated as missing.

|    ccn | hospital_name                        | state   |   year |   revenue / expenses 2022 |   revenue / expenses 2023 |   revenue / expenses 2024 |
|-------:|:-------------------------------------|:--------|-------:|--------------------------:|--------------------------:|--------------------------:|
| 030088 | BANNER BAYWOOD MEDICAL CENTER        | AZ      |   2022 |                      4.78 |                      0.96 |                      1.1  |
| 030115 | BANNER ESTRELLA MEDICAL CENTER       | AZ      |   2022 |                      4.8  |                      1.15 |                      1.3  |
| 030147 | BANNER OCOTILLO MEDICAL CENTER       | AZ      |   2023 |                      0.85 |                      4.11 |                      1.11 |
| 030138 | WESTERN REGIONAL MEDICAL CENTER      | AZ      |   2023 |                           |                      6.94 |                      0.78 |
| 110233 | SOUTHEASTERN REGIONAL MEDICAL CENTER | GA      |   2023 |                           |                      7.17 |                      0.9  |
| 140100 | MIDWESTERN REGIONAL MEDICAL CENTER   | IL      |   2023 |                           |                      5.78 |                      0.92 |
| 200033 | EASTERN MAINE MEDICAL CENTER         | ME      |   2022 |                      2.03 |                      1.01 |                      0.92 |
| 230022 | INSIGHT HOSPITAL AND MEDICAL CENTER  | MI      |   2024 |                      1.04 |                      0.86 |                      3.32 |
| 240066 | LAKEVIEW MEMORIAL                    | MN      |   2022 |                      2.56 |                      1.05 |                      1.04 |
| 250780 | JEFFERSON COUNTY HOSPITAL            | MS      |   2023 |                      0.72 |                      1.85 |                           |
| 321313 | REHOBOTH MCKINLEY CHRISTIAN HOSPITAL | NM      |   2023 |                      0.76 |                      2.45 |                      0.85 |
| 330045 | HUNTINGTON HOSPITAL                  | NY      |   2024 |                      0.8  |                      0.8  |                      2.79 |
| 331317 | LEWIS COUNTY GENERAL HOSPITAL        | NY      |   2023 |                      0.91 |                      4    |                      0.99 |
| 330184 | MONTEFIORE NEW ROCHELLE HOSPITAL     | NY      |   2024 |                      0.79 |                      0.77 |                      2.53 |
| 330086 | THE MOUNT VERNON HOSPITAL            | NY      |   2024 |                      0.7  |                      0.66 |                      2.55 |
| 390003 | GEISINGER BLOOMSBURG HOSPITAL        | PA      |   2023 |                      1.09 |                      2.38 |                      1.12 |
| 390324 | PHYSICIANS CARE SURGICAL HOSPITAL    | PA      |   2024 |                      1.2  |                      1.07 |                      4.43 |
| 390049 | ST. LUKES HOSPITAL                   | PA      |   2022 |                      8.3  |                      1.15 |                      1.2  |
| 440111 | METRO NASHVILLE GENERAL HOSPITAL     | TN      |   2022 |                      1.96 |                      0.45 |                      0.36 |
| 520107 | HOLY FAMILY MEMORIAL INC             | WI      |   2023 |                      0.82 |                     21.14 |                      0.75 |
| 520063 | ST. JOSEPHS COMM. HOSPT.             | WI      |   2022 |                      3.01 |                      0.97 |                      0.97 |

### Sudden drops, left as filed

Revenue / expenses is under 1/2 of every other year's. Many are real, such as a hospital that is closing.

|    ccn | hospital_name                        | state   |   year |   revenue / expenses 2022 |   revenue / expenses 2023 |   revenue / expenses 2024 |
|-------:|:-------------------------------------|:--------|-------:|--------------------------:|--------------------------:|--------------------------:|
| 100029 | NORTH SHORE MEDICAL CENTER AND FMC   | FL      |   2024 |                      1.06 |                      0.83 |                      0.34 |
| 110779 | IRWIN COUNTY REH                     | GA      |   2024 |                      0.81 |                      1.42 |                      0.35 |
| 140125 | GATEWAY REGIONAL                     | IL      |   2023 |                      0.9  |                      0.18 |                      0.68 |
| 220126 | STEWARD NORWOOD HOSPITAL             | MA      |   2024 |                      2.32 |                      2.36 |                      0.45 |
| 250172 | HIGHLAND HILLS MEDICAL CENTER        | MS      |   2022 |                      0.5  |                           |                      1.05 |
| 251338 | SHARKEY-ISSAQUENA COMM HOSPITAL      | MS      |   2024 |                      1    |                      1.28 |                      0.37 |
| 441322 | HOUSTON COUNTY COMMUNITY HOSPITAL    | TN      |   2023 |                           |                      0.41 |                      0.83 |
| 670102 | AD HOSPITAL EAST LLC                 | TX      |   2022 |                      0.39 |                      0.95 |                      1.19 |
| 670109 | BAYTOWN MEDICAL CENTER OP            | TX      |   2023 |                      0.78 |                      0.34 |                      0.89 |
| 670259 | CAPROCK HOSPITAL                     | TX      |   2022 |                      0.16 |                      0.79 |                           |
| 670115 | CLEVELAND EMERGENCY HOSPITAL         | TX      |   2024 |                      1.1  |                      1.04 |                      0.41 |
| 500052 | KFH - WASHINGTON                     | WA      |   2023 |                           |                      0    |                      0.05 |
| 520033 | ASPIRUS WISCONSIN RAPIDS HOSPITAL    | WI      |   2024 |                      1.16 |                           |                      0.39 |
| 520041 | DIVINE SAVIOR HOSPITAL               | WI      |   2022 |                      0.24 |                           |                      0.89 |
| 520087 | GUNDERSEN LUTHERAN MEDICAL CENTER  I | WI      |   2024 |                           |                      1.28 |                      0.52 |

## Medicare numbers that have ended

From CMS's Provider of Services file (see `medicare_status` in config.yaml).

### Closed, merged or out of Medicare: no match

|    ccn | hospital_name                        | state   | number ended   |   now listed as |
|-------:|:-------------------------------------|:--------|:---------------|----------------:|
| 050435 | FALLBROOK DISTRICT HOSPITAL          | CA      | 2017-03-15     |                 |
| 510031 | ST FRANCIS HOSPITAL                  | WV      | 2024-05-01     |                 |
| 200019 | SOUTHERN MAINE HEALTH CARE           | ME      | 2024-05-31     |          200009 |
| 450271 | MEDICAL CITY DECATUR                 | TX      | 2024-06-01     |          450634 |
| 220017 | STEWARD CARNEY HOSPITAL  INC         | MA      | 2024-08-31     |                 |
| 220098 | NASHOBA VALLEY HOSPITAL              | MA      | 2024-08-31     |                 |
| 290061 | NORTHERN NEVADA SIERRA MEDICAL CNTR  | NV      | 2024-09-01     |          290032 |
| 050726 | STANISLAUS SURGICAL                  | CA      | 2024-09-15     |                 |
| 450200 | WADLEY REGIONAL MEDICAL CENTER       | TX      | 2024-10-31     |                 |
| 220126 | STEWARD NORWOOD HOSPITAL             | MA      | 2024-11-05     |                 |
| 230013 | PONTIAC GENERAL HOSPITAL             | MI      | 2024-11-24     |          234048 |
| 670259 | CAPROCK HOSPITAL                     | TX      | 2024-12-13     |                 |
| 050785 | DOCS SURGICAL HOSPITAL               | CA      | 2025-01-01     |                 |
| 250007 | BILOXI REGIONAL MEDICAL CENTER       | MS      | 2025-01-31     |          250175 |
| 440001 | UNICOI COUNTY HOSPITAL               | TN      | 2025-02-01     |                 |
| 100047 | BAYFRONT HEALTH PUNTA GORDA          | FL      | 2025-02-28     |                 |
| 050570 | UCI HEALTH - FOUNTAIN VALLEY         | CA      | 2025-04-01     |          050348 |
| 050589 | UCI HEALTH - PLACENTIA LINDA         | CA      | 2025-04-01     |          050348 |
| 090008 | NOT-FOR-PROFIT HOSPITAL CORPORATION  | DC      | 2025-04-15     |                 |
| 100092 | ROCKLEDGE REGIONAL MEDICAL CENTER    | FL      | 2025-04-22     |                 |
| 010059 | LAWRENCE MEDICAL CENTER              | AL      | 2025-05-23     |                 |
| 520215 | MARSHFIELD MEDICAL CENTER - RIVER RE | WI      | 2025-06-01     |                 |
| 200041 | INLAND HOSPITAL                      | ME      | 2025-06-11     |                 |
| 390180 | CROZER CHESTER MEDICAL CENTER        | PA      | 2025-06-21     |                 |
| 390326 | ST LUKE HOSPITAL ANDERSON CAMPUS     | PA      | 2025-06-27     |          390049 |
| 050551 | UCI HEALTH - LOS ALAMITOS            | CA      | 2025-07-01     |          050348 |
| 390116 | SUBURBAN COMMUNITY HOSPITAL          | PA      | 2025-07-01     |          390304 |
| 010018 | CALLAHAN EYE FOUNDATION HOSP         | AL      | 2025-07-31     |                 |
| 260176 | ST. LUKES DES PERES HOSPITAL         | MO      | 2025-07-31     |                 |
| 040132 | LEO N LEVI MEMORIAL HOSPITAL         | AR      | 2025-08-01     |                 |
| 100126 | HCA FLORIDA PASADENA HOSPITAL        | FL      | 2025-08-01     |          100180 |
| 140082 | LOUIS A. WEISS MEMORIAL HOSPITAL     | IL      | 2025-08-09     |                 |
| 160153 | MERCYONE SIOUXLAND MEDICAL CENTER    | IA      | 2025-08-31     |          160146 |
| 670010 | MAYHILL HOSPITAL                     | TX      | 2025-09-01     |                 |
| 370173 | CLAREMORE INDIAN HOSPITAL            | OK      | 2025-09-30     |                 |
| 070012 | ROCKVILLE GENERAL HOSPITAL  INC.     | CT      | 2025-10-01     |                 |
| 240052 | LAKE REGION HEALTHCARE               | MN      | 2025-10-01     |          241379 |
| 060030 | MCKEE MEDICAL CENTER                 | CO      | 2025-11-05     |                 |
| 450827 | KELL WEST REGIONAL HOSPITAL          | TX      | 2025-12-02     |                 |
| 150046 | TERRE HAUTE REGIONAL                 | IN      | 2025-12-13     |                 |
| 150158 | IU HEALTH WEST HOSPITAL              | IN      | 2025-12-28     |          150056 |
| 150161 | IU HEALTH NORTH HOSPITAL             | IN      | 2025-12-28     |          150056 |
| 220049 | MARLBOROUGH HOSPITAL                 | MA      | 2026-01-01     |                 |
| 170204 | ROCK REGIONAL HOSPITAL               | KS      | 2026-01-07     |                 |
| 150193 | FRANCISCAN HEALTH ORTHOPEDIC CARMEL  | IN      | 2026-01-31     |                 |
| 370246 | CARRUS LAKESIDE HOSPITAL             | OK      | 2026-02-15     |                 |
| 050581 | UCI  HEALTH - LAKEWOOD               | CA      | 2026-03-07     |                 |
| 420015 | PH BAPTIST EASLEY HOSPITAL           | SC      | 2026-04-01     |          420078 |
| 420106 | PH BAPTIST PARKRIDGE HOSPITAL        | SC      | 2026-04-01     |                 |
| 500025 | SWEDISH MEDICAL CENTER CHERRY HILL   | WA      | 2026-06-01     |                 |

### Changed number or status: match kept, with a note

|    ccn | hospital_name                        | state   | number ended   |   now listed as |
|-------:|:-------------------------------------|:--------|:---------------|----------------:|
| 251338 | SHARKEY-ISSAQUENA COMM HOSPITAL      | MS      | 2024-04-30     |          250784 |
| 200037 | FRANKLIN MEMORIAL HOSPITAL           | ME      | 2024-06-30     |          201316 |
| 331307 | CLIFTON-FINE HOSPITAL                | NY      | 2024-11-11     |          330799 |
| 040015 | MENA MEDICAL CENTER                  | AR      | 2024-11-12     |          041334 |
| 200052 | NORTHERN MAINE MEDICAL CENTER        | ME      | 2024-11-20     |          201317 |
| 010175 | EAMC-LANIER                          | AL      | 2024-11-30     |          010780 |
| 140310 | RUSH SPECIALTY HOSPITAL              | IL      | 2024-11-30     |          142015 |
| 530032 | EVANSTON REGIONAL                    | WY      | 2024-12-06     |          531319 |
| 330144 | IRA DAVENPORT MEMORIAL HOSPITAL  INC | NY      | 2025-01-01     |          330800 |
| 131308 | CASCADE MEDICAL CENTER               | ID      | 2025-01-10     |          130779 |
| 430099 | REHAB & CRITICAL CARE HOSPITAL OF BL | SD      | 2025-01-31     |          432003 |
| 010008 | CRENSHAW COMMUNITY HOSPITAL          | AL      | 2025-02-11     |          011308 |
| 010062 | WIREGRASS MEDICAL CENTER             | AL      | 2025-03-13     |          011309 |
| 330211 | CLAXTON HEPBURN MEDICAL CENTER       | NY      | 2025-03-26     |          334068 |
| 010102 | JOHN PAUL JONES HOSPITAL             | AL      | 2025-03-31     |          010781 |
| 450498 | STEPHENS MEMORIAL HOSPITAL           | TX      | 2025-04-07     |          671302 |
| 260070 | PEMISCOT COUNTY MEMORIAL HOSPITAL    | MO      | 2025-05-20     |          260780 |
| 110781 | TAYLOR REGIONAL HOSPITAL             | GA      | 2025-05-31     |          110256 |
| 181332 | FLEMING COUNTY HOSPITAL              | KY      | 2025-05-31     |          180780 |
| 110780 | FANNIN REGIONAL HOSPITAL             | GA      | 2025-06-15     |          111338 |
| 431317 | LANDMANN-JUNGMAN MEMORIAL HOSPITAL   | SD      | 2025-06-30     |          430779 |
| 440159 | DELTA MEDICAL CENTER MEMPHIS         | TN      | 2025-07-13     |                 |
| 040153 | SW ARKANSAS REGIONAL MEDICAL CENTER  | AR      | 2025-08-08     |          041335 |
| 450143 | ASCENSION SETON SMITHVILLE           | TX      | 2025-08-10     |          671304 |
| 010120 | MONROE COUNTY HOSPITAL               | AL      | 2025-09-12     |          011310 |
| 330166 | WESTFIELD MEMORIAL HOSPITAL          | NY      | 2025-09-17     |          330801 |
| 010125 | LAKELAND COMMUNITY HOSPITAL          | AL      | 2025-11-13     |          011311 |
| 010073 | CLAY COUNTY HOSPITAL                 | AL      | 2025-11-17     |          010782 |
| 040067 | MAGNOLIA REGIONAL HEALTH SYSTEM  INC | AR      | 2025-11-24     |          041336 |
| 450411 | EASTLAND MEMORIAL HOSPITAL           | TX      | 2025-12-01     |          671303 |
| 230055 | DICKINSON COUNTY HEALTHCARE SYSTEM   | MI      | 2025-12-17     |          231342 |
| 250043 | NESHOBA COUNTY GENERAL HOSPITAL      | MS      | 2025-12-31     |          251340 |
| 271310 | GARFIELD CO. HEALTH CENTER           | MT      | 2026-01-04     |          270779 |
| 390146 | WARREN GENERAL HOSPITAL              | PA      | 2026-01-13     |          391319 |
| 040072 | BHMC- STUTTGART                      | AR      | 2026-01-25     |          041337 |
| 281310 | GARDEN COUNTY HEALTH SERVICES        | NE      | 2026-01-31     |          280780 |
| 140001 | GRAHAM HOSPITAL ASSOCIATION          | IL      | 2026-02-09     |          141356 |
| 360148 | POMERENE HOSPITAL                    | OH      | 2026-02-20     |          361337 |
| 370178 | ADAIR COUNTY  HEALTH CENTER          | OK      | 2026-03-04     |          370785 |
| 501311 | EAST ADAMS RURAL HOSPITAL            | WA      | 2026-03-05     |          500779 |
| 110073 | DORMINY MEDICAL CENTER               | GA      | 2026-03-17     |          111339 |
| 010091 | GROVE HILL MEMORIAL HOSPITAL         | AL      | 2026-03-30     |          010783 |
| 351308 | NELSON COUNTY HEALTH SYSTEM-HOSPITAL | ND      | 2026-04-01     |          350779 |
| 291309 | BOULDER CITY HOSPITAL                | NV      | 2026-05-01     |          290779 |
| 451315 | NORTH RUNNELS HOSPITAL DISTRICT      | TX      | 2026-05-28     |          670784 |
| 380001 | MID-COLUMBIA MEDICAL CENTER          | OR      | 2026-06-10     |          381326 |
| 040050 | OUACHITA COUNTY MEDICAL CENTER       | AR      | 2026-07-01     |          040784 |
| 371305 | NOWATA HEALTH CENTER                 | OK      | 2026-07-31     |          370786 |
| 450658 | FREESTONE MEDICAL CENTER             | TX      | 2026-07-31     |          670785 |
| 451325 | CONCHO COUNTY HOSPITAL               | TX      | 2026-08-11     |          670786 |
| 360071 | VAN WERT COUNTY HOSPITAL             | OH      | 2026-08-20     |          361336 |
| 040164 | UNITY HEALTH - JACKSONVILLE          | AR      | 2026-09-23     |          044025 |

### Reports under both numbers: only the new one kept

|   old number |   kept | hospital_name                      |
|-------------:|-------:|:-----------------------------------|
|       251306 | 250783 | PERRY COUNTY GENERAL HOSPITAL      |
|       530037 | 531317 | NORTH PLATTE VALLEY MEDICAL CENTER |

### Earlier years filed under an old number

|    ccn | hospital_name                        |   old_number | years      |
|-------:|:-------------------------------------|-------------:|:-----------|
| 010779 | BULLOCK COUNTY HOSPITAL              |       010110 | 2022, 2023 |
| 011307 | MEDICAL CENTER BARBOUR               |       010069 | 2022, 2023 |
| 031320 | SAN CARLOS APACHE HEALTHCARE CORP    |       030077 | 2022       |
| 040780 | EUREKA SPRINGS HOSPITAL              |       041304 | 2022, 2023 |
| 040781 | HELENA REGIONAL MEDICAL CENTER       |       040085 | 2022, 2023 |
| 040782 | SMC MEDICAL CENTER                   |       041316 | 2022, 2023 |
| 040783 | DEWITT HOSPITAL & NURSING HOME  INC  |       041314 | 2022, 2023 |
| 041332 | UNITY HEALTH - NEWPORT               |       040163 | 2022       |
| 101314 | DOCTORS MEMORIAL                     |       100106 | 2022       |
| 101315 | JAY HOSPITAL                         |       100048 | 2022, 2023 |
| 110779 | IRWIN COUNTY REH                     |       110130 | 2022       |
| 110780 | FANNIN REGIONAL HOSPITAL             |       110189 | 2022       |
| 110781 | TAYLOR REGIONAL HOSPITAL             |       110135 | 2022, 2023 |
| 141352 | JACKSONVILLE MEMORIAL HOSPITAL       |       140058 | 2022       |
| 141353 | IROQUOIS MEMORIAL HOSPITAL           |       140167 | 2022, 2023 |
| 141354 | HSHS GOOD SHEPHERD HOSPITAL          |       140019 | 2022       |
| 141355 | RICHLAND MEMORIAL HOSPITAL           |       140147 | 2022, 2023 |
| 161382 | ST. ANTHONY REGIONAL HOSPITAL        |       160005 | 2022, 2023 |
| 170779 | SOUTH CENTRAL KS REGIONAL MEDICAL CT |       170150 | 2022, 2023 |
| 170780 | MERCY HOSPITAL  INC.                 |       170075 | 2022, 2023 |
| 170781 | RUSH COUNTY MEMORIAL HOSPITAL        |       171342 | 2022, 2023 |
| 171386 | MORTON COUNTY HEALTH SYSTEM          |       170166 | 2022, 2023 |
| 171387 | COFFEYVILLE REG MEDICAL CENTER  INC. |       170145 | 2022, 2023 |
| 171388 | BOB WILSON MEMORIAL HOSPITAL         |       170110 | 2022, 2023 |
| 180779 | CRITTENDEN COMMUNITY HOSPITAL LLC    |       180095 | 2022, 2023 |
| 181333 | THE MEDICAL CENTER OF ALBANY         |       180106 | 2022       |
| 190779 | OUR LADY OF THE LAKE ASSUMPTION COM  |       191303 | 2022       |
| 191327 | WEST CARROLL HEALTH SYSTEMS  LLC     |       190081 | 2022, 2023 |
| 230779 | STURGIS HOSPITAL  INC.               |       230096 | 2022, 2023 |
| 240779 | MAHNOMEN HEALTH CENTER               |       241300 | 2022, 2023 |
| 250780 | JEFFERSON COUNTY HOSPITAL            |       250060 | 2022, 2023 |
| 250781 | PANOLA MEDICAL CENTER                |       250128 | 2022, 2023 |
| 250782 | GREENE COUNTY HOSPITAL               |       251329 | 2022, 2023 |
| 250783 | PERRY COUNTY GENERAL HOSPITAL        |       251306 | 2022, 2023 |
| 250785 | PROGRESSIVE HEALTH GROUP OF HOUSTON  |       250017 | 2022, 2023 |
| 260779 | PARKLAND HLTH CTR - BONNE TERRE      |       261315 | 2022, 2023 |
| 261340 | MOSAIC MEDICAL CENTER - MARYVILLE    |       260050 | 2022, 2023 |
| 271348 | NORTHERN MONTANA HOSPITAL            |       270032 | 2022       |
| 280779 | WARREN MEMORIAL HOSPITAL             |       281330 | 2022, 2023 |
| 320779 | GUADALUPE COUNTY HOSPITAL            |       320067 | 2022       |
| 321312 | ALTA VISTA REGIONAL HOSPITAL         |       320003 | 2022       |
| 321313 | REHOBOTH MCKINLEY CHRISTIAN HOSPITAL |       320038 | 2022, 2023 |
| 331321 | ALICE HYDE MEDICAL CENTER            |       330084 | 2022, 2023 |
| 331322 | MASSENA MEMORIAL HOSPITAL            |       330223 | 2022, 2023 |
| 331323 | WYOMING COUNTY COMMUNITY HOSPITAL    |       330008 | 2022, 2023 |
| 361335 | WAYNE HOSPITAL COMPANY               |       360044 | 2022, 2023 |
| 370779 | PERRY MEMORIAL HOSPITAL              |       370139 | 2022       |
| 370780 | BLACKWELL REGIONAL HOSPITAL          |       370030 | 2022       |
| 370781 | HARPER COUNTY COMMUNITY HOSPITAL     |       371324 | 2022, 2023 |
| 370783 | ELKVIEW GENERAL HOSPITAL             |       370153 | 2022, 2023 |
| 440779 | TRISTAR ASHLAND CITY MEDICAL CENTER  |       441311 | 2022       |
| 451398 | PAMPA REGIONAL MEDICAL CENTER        |       450099 | 2022       |
| 451399 | BAYLOR COUNTY HOSPITAL DISTRICT      |       450586 | 2022       |
| 670779 | CROSBYTON CLINIC HOSPITAL            |       451345 | 2022       |
| 670781 | ANSON GENERAL HOSPITAL               |       450078 | 2022       |
| 670783 | ST LUKES HEALTH MEMORIAL SAN AUGUST  |       451360 | 2022       |
| 671300 | GRAHAM REGIONAL MEDICAL CENTER       |       450085 | 2022, 2023 |

## Multi-year figures (for HUD Section 242's 3-year test)

Each earlier CMS file is cleaned by the same rules as the latest. A year is usable when both its operating margin and its debt service coverage can be calculated. These figures feed only the HUD/bank rung, the cap on non-operating income (last section), the share that estimates loan principal and the check for years whose revenue and expenses do not fit; everything else uses the latest year.

Estimated interest rate, by file year:

- 2022: 4.00%, the median of booked interest / long-term debt across 1,574 hospitals
- 2023: 4.24%, the median of booked interest / long-term debt across 1,544 hospitals
- 2024: 4.29%, the median of booked interest / long-term debt across 1,483 hospitals

### By file year

|   file_year |   hospitals |   usable |   median_operating_margin |   median_coverage_with_debt |
|------------:|------------:|---------:|--------------------------:|----------------------------:|
|        2022 |        4399 |     3762 |                   -0.004  |                        2.85 |
|        2023 |        4415 |     3792 |                    0.0162 |                        4.11 |
|        2024 |        4442 |     3776 |                    0.0264 |                        4.9  |

### Usable years per hospital

Fewer than 3: the HUD/bank rung applies HUD's floors to the latest year alone.

|   usable years |   hospitals |
|---------------:|------------:|
|              3 |        3498 |
|              2 |         339 |
|              1 |         158 |
|              0 |         447 |

### Operating margin, 2022 vs. 2024

| operating margin   |   hospitals |
|:-------------------|------------:|
| improved           |        2346 |
| worsened           |        1214 |

## Non-operating income in headroom

Gifts, investments and similar income count toward headroom only up to the hospital's own 3-year average. EBIDA and HUD's tests are not affected.

|   file year |   $ billions, hospitals with every year |
|------------:|----------------------------------------:|
|        2022 |                                    14   |
|        2023 |                                    36.4 |
|        2024 |                                    41.2 |

- 1,842 hospitals are capped; $15.1B is left out.
- 57 have no 3-year average, so they are not capped.