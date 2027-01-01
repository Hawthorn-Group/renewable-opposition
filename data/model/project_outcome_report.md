# Project outcome model (internal)

Which recorded traits of past contested projects go with a confirmed block rather than a confirmed advance. This is an association on decided cases. It is not a forecast for any project, it says nothing about cause, and it is never multiplied into a cost. Registration: `config/project_outcome_registration.json` (registered 2026-12-08).

- Projects: 338 decided (186 blocked, 152 advanced).
- AUC over 50 folds (5-fold, 10 repeats): p10 0.422, median 0.512, p90 0.586.
- AUC with whole states held out: 0.457.
- Out-of-fold Brier skill against the base rate: -0.037; ECE (5 bins): 0.047.
- Gate (data-centers' outcome model floors): **HOLD** (median AUC 0.512 < 0.7; Brier skill -0.037 < 0.05).

## Inputs, by size of association

Coefficients are on standardized inputs; a positive one goes with a block. Same-sign share is the share of the 50 fits in which the coefficient kept the sign of its majority.

| Input | Median coefficient | p10 to p90 | Same-sign share |
|---|---|---|---|
| `named_group` | -0.235 | -0.338 to -0.162 | 1.00 |
| `capacity_missing` | +0.194 | +0.131 to +0.304 | 1.00 |
| `log_pop_density` | +0.180 | +0.099 to +0.287 | 0.98 |
| `tech_storage` | -0.150 | -0.244 to -0.010 | 0.92 |
| `pct_bachelors_plus` | +0.139 | +0.029 to +0.265 | 0.92 |
| `log_capacity_mw` | +0.119 | +0.050 to +0.179 | 0.94 |
| `log_median_hh_income` | -0.104 | -0.162 to -0.034 | 0.96 |
| `dem_share_2p_2020` | -0.094 | -0.270 to +0.003 | 0.86 |
| `event_year` | -0.072 | -0.185 to -0.018 | 0.94 |
| `tech_wind` | -0.045 | -0.284 to +0.111 | 0.64 |
| `tech_solar` | +0.034 | -0.177 to +0.187 | 0.58 |

## Limits

- The decided cases are those a source reported and an agent confirmed, not a sample of all projects.
- Dates are mostly years, so no input is cut at the decision date; inputs that can follow the decision (litigation, state law, the county score) were left out at registration.
- Nothing here reaches a page or a client.
