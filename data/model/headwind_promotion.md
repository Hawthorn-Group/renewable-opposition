# Headwind promotion rule (model program, stage three)

Built by `scripts/headwind_promotion.py`. Internal. Each candidate is added to the registered pool and fit, like the pool alone, on county-years before each test year, then scored on that year's first severe restrictions (severity 3 or 4). A candidate is promoted only when all four checks hold:

- Gain: AUC at least 0.01 above the pool alone on at least 3 of 4 test years.
- Calibration: the 12-month chance meets the pilot stage's ECE target on at least as many test years as the pool alone.
- Controls: the median AUC gain beats the best of 10 controls, each with the candidate's values shuffled across counties within every year.
- Signs: the candidate's coefficient keeps one sign in every test year, and no pool variable that kept its sign loses it.

A pass changes nothing by itself: the weekly job opens an issue, and the registration amendment comes in a pull request.

| Candidate | Years with gain | Median AUC gain | Best control gain | Years calibrated (pool, with candidate) | Sign stable | Pool signs lost | Promote |
|---|---:|---:|---:|---|---|---|---|
| in_cropland_share | 0 | 0.0073 | 0.002 | 4, 4 | yes | none | no |
| in_land_value_acre | 0 | -0.0002 | 0.0006 | 4, 4 | no | none | no |
| in_opp_conflicts | 0 | 0.0024 | 0.0025 | 4, 4 | yes | none | no |
| in_opp_strong_tactics | 0 | 0.0008 | 0.0033 | 4, 4 | yes | none | no |
| in_opp_groups_same_county | 0 | -0.0006 | 0.0014 | 4, 4 | no | none | no |
| in_opp_groups_next_door | 0 | -0.0004 | 0.0012 | 4, 4 | yes | none | no |
| in_noaa_temp_mean_f | 1 | 0.0054 | 0.001 | 4, 4 | yes | pct_bachelors_plus | no |
| in_noaa_heating_dd | 0 | 0.0042 | 0.0011 | 4, 4 | yes | pct_bachelors_plus | no |
| in_plg_acsm_built_pre1960 | 0 | 0.0069 | 0.0004 | 4, 4 | yes | none | no |
| in_plg_fec_small_share | 0 | 0.0054 | 0.0006 | 4, 4 | yes | none | no |
| in_bps_sf_units_per_1k | 1 | 0.006 | 0.0005 | 4, 4 | yes | margin, pct_bachelors_plus | no |
| in_bps_units_per_1k | 1 | 0.0066 | 0.0003 | 4, 4 | yes | pct_bachelors_plus | no |
| in_local_uncontested_share | 0 | 0.0008 | 0.0013 | 4, 4 | yes | none | no |
| in_board_new_winner_share | 0 | -0.0012 | 0.0014 | 4, 4 | no | none | no |
| in_stokes_wind_opposed | 0 | -0.0014 | 0.0004 | 4, 4 | yes | margin | no |
| in_localview_siting_share | 0 | -0.0001 | 0.0004 | 4, 4 | yes | none | no |
| in_eia860_canceled | 0 | -0.0005 | 0.0004 | 4, 4 | yes | none | no |

## Would more variables rank better?

The pool's model with every waiting candidate at once, beside the pool alone. The confirmation year (2026, partly observed: 60 first severe restrictions so far) is the year after the last test year; no selection step looks at it. A bundle is worth adopting only if it beats the pool alone on the test years and on the confirmation year.

| Variables | Count | 2022 | 2023 | 2024 | 2025 | Median | 2026 (confirmation) |
|---|---:|---:|---:|---:|---:|---:|---:|
| pool alone | 20 | 0.7415 | 0.7156 | 0.7247 | 0.7212 | 0.7229 | 0.7661 |
| pool + every candidate (L2) | 37 | 0.7624 | 0.7132 | 0.7567 | 0.7534 | 0.755 | 0.7469 |
| pool + every candidate (L1) | 37 (32 kept) | 0.7548 | 0.7195 | 0.7539 | 0.7531 | 0.7535 | 0.7458 |

Bundles above the pool alone on both: none.

## The pool's coefficients by test year

Standardized coefficients of the pool alone, one fit per test year. A variable whose sign changes between years is listed as unstable; the rule only asks that a candidate does not make a stable one unstable.

| Variable | 2022 | 2023 | 2024 | 2025 | Stable |
|---|---:|---:|---:|---:|---|
| log_population | 0.0766 | 0.1349 | 0.1177 | 0.1201 | yes |
| log_density | 0.1271 | 0.1335 | 0.0921 | 0.0732 | yes |
| log_income | -0.3404 | -0.3687 | -0.3983 | -0.3306 | yes |
| pct_bachelors_plus | 0.1834 | 0.0343 | 0.0228 | 0.0068 | yes |
| margin | -0.0073 | -0.1308 | -0.1259 | -0.0619 | yes |
| log1p_solar_mw | 0.0113 | -0.0613 | -0.0056 | -0.0239 | no |
| log1p_wind_mw | -0.1405 | -0.1056 | -0.0352 | -0.0256 | yes |
| neighbor_severe_share | 0.134 | 0.1358 | 0.139 | 0.0886 | yes |
| log1p_queue_mw | 0.5548 | 0.5317 | 0.4607 | 0.447 | yes |
| state_severe_share | 0.2294 | 0.2407 | 0.2223 | 0.2458 | yes |
| in_income_pc | -0.1102 | 0.1268 | 0.0518 | -0.0341 | no |
| in_pop_growth_5y | -0.1721 | -0.1085 | -0.1536 | -0.1941 | yes |
| in_hpi_growth_5y | 0.0419 | 0.1065 | 0.1872 | 0.192 | yes |
| in_poverty_pct | -0.3974 | -0.2636 | -0.3304 | -0.3829 | yes |
| in_median_hh_income_yr | -0.0359 | 0.1073 | 0.169 | 0.2719 | no |
| in_employment | 0.1568 | 0.1566 | 0.1824 | 0.1108 | yes |
| in_construction_est_share | 0.2435 | 0.2132 | 0.229 | 0.1868 | yes |
| in_utilities_est_share | -0.0782 | -0.0853 | -0.1328 | -0.1289 | yes |
| in_ag_support_est_share | -0.0717 | -0.0314 | 0.021 | 0.0003 | no |
| in_local_govts | 0.2233 | 0.2638 | 0.2631 | 0.2489 | yes |

Promoted: none.
