# Phase 2 metrics summary

99 hospitals in scope.

## Coverage and spread

|                        |   hospitals with a value |          min |       25% |              50% |          75% |           max |
|:-----------------------|-------------------------:|-------------:|----------:|-----------------:|-------------:|--------------:|
| operating_margin       |                       99 | -0.511       |    -0.125 |     -0.047       |  0.049       |   0.713       |
| ebida                  |                       90 | -3.08617e+07 | 78471.5   |      6.00387e+06 |  2.81544e+07 |   3.87246e+08 |
| days_cash_on_hand      |                       99 | -9.05        |     0.094 |      9.179       | 28.801       | 283.398       |
| avg_age_of_plant       |                       99 |  0.392       |    11.521 |     14.555       | 20.862       | 346.04        |
| debt_to_capitalization |                       91 |  0           |     0     |      0.008       |  0.264       |  25.794       |
| existing_debt_service  |                       89 |  0           |  2468     | 661707           |  2.82413e+06 |   3.57103e+07 |
| medicaid_share_days    |                       98 |  0.001       |     0.033 |      0.058       |  0.093       |   0.329       |
| medicare_share_days    |                       98 |  0.075       |     0.22  |      0.281       |  0.398       |   0.781       |

## Where interest expense came from

| interest source   |   hospitals |
|:------------------|------------:|
| booked            |          54 |
| assumed zero      |          20 |
| estimated         |          16 |
| missing           |           9 |

## Health systems (home office named on Worksheet S-2)

Independents include hospitals whose home office is only their own holding company.

| system                       |   hospitals |   debt_service_zero |   interest_estimated |   interest_missing |
|:-----------------------------|------------:|--------------------:|---------------------:|-------------------:|
| (independent)                |          40 |                   3 |                    6 |                  1 |
| Mercy                        |          15 |                  12 |                    0 |                  1 |
| BJC HealthCare               |          14 |                   3 |                    0 |                  0 |
| SSM Health                   |           7 |                   0 |                    0 |                  4 |
| HCA Healthcare               |           5 |                   0 |                    3 |                  2 |
| CoxHealth                    |           4 |                   0 |                    0 |                  0 |
| Mosaic Health System         |           3 |                   0 |                    2 |                  1 |
| Community Health Systems     |           3 |                   0 |                    3 |                  0 |
| Citizens Memorial Healthcare |           2 |                   0 |                    0 |                  0 |
| Freeman Health System        |           2 |                   0 |                    0 |                  0 |
| Prime Healthcare             |           2 |                   2 |                    0 |                  0 |
| University Health            |           2 |                   0 |                    2 |                  0 |

## Flags

| flag                                                            |   hospitals |
|:----------------------------------------------------------------|------------:|
| values taken from newer HCRIS version                           |          37 |
| interest assumed zero (none reported, no debt on balance sheet) |          20 |
| interest not reported                                           |          19 |
| interest estimated from long-term debt (placeholder rate)       |          16 |
| negative net assets                                             |          10 |
| interest missing (headroom cannot be calculated)                |           9 |
| negative cash                                                   |           7 |
| interest negative, unusable                                     |           6 |
| long-term debt unusable (negative component)                    |           4 |
| short-term notes negative, unusable                             |           2 |
| partial year scaled to 12 months                                |           2 |
| no patient days reported                                        |           1 |