# Phase 3 stress test summary

99 hospitals in scope; 89 have every input needed.

## Headroom (extra annual payment the hospital could carry)

| measure      |   hospitals with a value |   negative |   median ($M) |   25th pct ($M) |   75th pct ($M) |
|:-------------|-------------------------:|-----------:|--------------:|----------------:|----------------:|
| baseline     |                       89 |         29 |          4.02 |           -0.98 |           16.47 |
| medicaid_cut |                       89 |         32 |          3.26 |           -1.24 |           15.09 |
| volume_drop  |                       89 |         45 |         -0.59 |           -4.3  |            8.44 |
| labor_shock  |                       89 |         35 |          2.36 |           -1.89 |           14.68 |
| combined     |                       89 |         51 |         -1.34 |           -7.53 |            4.27 |
| stressed     |                       89 |         51 |         -1.34 |           -7.53 |            4.27 |

## Which case sets stressed headroom

| lowest-headroom case   |   hospitals |
|:-----------------------|------------:|
| combined               |          89 |

## Affordable principal at stressed headroom

Rates and terms are PLACEHOLDERS from config.yaml, not official program terms.

| capital type                                        |   rate |   term (years) |   median principal, hospitals with positive stressed headroom ($M) |
|:----------------------------------------------------|-------:|---------------:|-------------------------------------------------------------------:|
| USDA Community Facilities loan                      |  0.04  |             35 |                                                              109.3 |
| CDFI / New Markets Tax Credit loan                  |  0.05  |             20 |                                                               73   |
| HUD Section 242 insured mortgage                    |  0.055 |             25 |                                                               78.6 |
| Bank loan                                           |  0.07  |             10 |                                                               41.1 |
| Tax-exempt municipal bonds                          |  0.045 |             30 |                                                               95.4 |
| Sale-leaseback / REIT (rent treated as the payment) |  0.075 |             20 |                                                               59.7 |