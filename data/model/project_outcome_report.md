# Project outcome model (internal)

Which recorded traits of past contested projects go with a confirmed block rather than a confirmed advance. This is an association on decided cases. It is not a forecast for any project, it says nothing about cause, and it is never multiplied into a cost. Registration: `config/project_outcome_registration.json` (registered 2026-12-08).

- Projects: 241 decided (136 blocked, 105 advanced).
- AUC over 50 folds (5-fold, 10 repeats): p10 0.518, median 0.585, p90 0.659.
- AUC with whole states held out: 0.588.
- Out-of-fold Brier skill against the base rate: -0.005; ECE (5 bins): 0.047.
- Gate (data-centers' outcome model floors): **HOLD** (median AUC 0.585 < 0.7; Brier skill -0.005 < 0.05).

## Inputs, by size of association

Coefficients are on standardized inputs; a positive one goes with a block. Same-sign share is the share of the 50 fits in which the coefficient kept the sign of its majority.

| Input | Median coefficient | p10 to p90 | Same-sign share |
|---|---|---|---|
| `capacity_missing` | +0.411 | +0.318 to +0.508 | 1.00 |
| `named_group` | -0.311 | -0.398 to -0.227 | 1.00 |
| `tech_storage` | -0.277 | -0.380 to -0.181 | 1.00 |
| `log_capacity_mw` | +0.246 | +0.153 to +0.326 | 1.00 |
| `tech_solar` | +0.236 | +0.060 to +0.349 | 0.94 |
| `tech_wind` | +0.206 | -0.009 to +0.352 | 0.88 |
| `log_pop_density` | +0.100 | -0.025 to +0.218 | 0.84 |
| `pct_bachelors_plus` | +0.075 | -0.042 to +0.274 | 0.76 |
| `log_median_hh_income` | -0.044 | -0.189 to +0.057 | 0.74 |
| `event_year` | -0.026 | -0.131 to +0.102 | 0.62 |
| `dem_share_2p_2020` | -0.015 | -0.186 to +0.085 | 0.58 |

## Limits

- The decided cases are those a source reported and an agent confirmed, not a sample of all projects.
- Dates are mostly years, so no input is cut at the decision date; inputs that can follow the decision (litigation, state law, the county score) were left out at registration.
- Nothing here reaches a page or a client.
