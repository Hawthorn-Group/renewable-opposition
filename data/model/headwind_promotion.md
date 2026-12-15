# Headwind promotion rule (model program, stage three)

Built by `scripts/headwind_promotion.py`. Internal. Each candidate is added to the registered pool and fit, like the pool alone, on county-years before each test year, then scored on that year's first severe restrictions (severity 3 or 4). A candidate is promoted only when all four checks hold:

- Gain: AUC at least 0.01 above the pool alone on at least 3 of 4 test years.
- Calibration: the 12-month chance meets the pilot stage's ECE target on at least as many test years as the pool alone.
- Controls: the median AUC gain beats the best of 10 controls, each with the candidate's values shuffled across counties within every year.
- Signs: the candidate's coefficient keeps one sign in every test year, and no pool variable that kept its sign loses it.

A pass changes nothing by itself: the weekly job opens an issue, and the registration amendment comes in a pull request.

| Candidate | Years with gain | Median AUC gain | Best control gain | Years calibrated (pool, with candidate) | Sign stable | Pool signs lost | Promote |
|---|---:|---:|---:|---|---|---|---|
| in_cropland_share | 0 | 0.0049 | 0.0007 | 4, 4 | yes | in_ag_support_est_share | no |
| in_land_value_acre | 0 | 0.0002 | 0.0004 | 4, 4 | no | none | no |
| in_opp_conflicts | 0 | 0.0037 | 0.0004 | 4, 4 | yes | none | no |
| in_opp_strong_tactics | 0 | 0.0014 | 0.0005 | 4, 4 | yes | none | no |
| in_opp_groups_same_county | 0 | -0.0003 | 0.0005 | 4, 4 | no | none | no |
| in_opp_groups_next_door | 0 | -0.001 | 0.0007 | 4, 4 | yes | none | no |
| in_noaa_temp_mean_f | 2 | 0.0082 | 0.0018 | 4, 4 | yes | none | no |
| in_noaa_heating_dd | 2 | 0.0074 | 0.0019 | 4, 4 | yes | in_ag_support_est_share | no |
| in_plg_acsm_built_pre1960 | 2 | 0.0071 | 0.0005 | 4, 4 | yes | in_ag_support_est_share, in_pop_growth_5y | no |
| in_plg_fec_small_share | 1 | 0.0058 | 0.0007 | 4, 4 | yes | none | no |
| in_bps_sf_units_per_1k | 1 | 0.0053 | 0.0002 | 4, 4 | yes | margin | no |
| in_bps_units_per_1k | 1 | 0.005 | 0.0011 | 4, 4 | yes | margin | no |

## Would more variables rank better?

The pool's model with every waiting candidate at once, beside the pool alone. The confirmation year (2026, partly observed: 53 first severe restrictions so far) is the year after the last test year; no selection step looks at it. A bundle is worth adopting only if it beats the pool alone on the test years and on the confirmation year.

| Variables | Count | 2022 | 2023 | 2024 | 2025 | Median | 2026 (confirmation) |
|---|---:|---:|---:|---:|---:|---:|---:|
| pool alone | 20 | 0.7606 | 0.7109 | 0.7324 | 0.7356 | 0.734 | 0.7486 |
| pool + every candidate (L2) | 32 | 0.7899 | 0.7195 | 0.7668 | 0.7569 | 0.7619 | 0.7364 |
| pool + every candidate (L1) | 32 (28 kept) | 0.7932 | 0.7261 | 0.7607 | 0.7529 | 0.7568 | 0.7377 |

## The pool's coefficients by test year

Standardized coefficients of the pool alone, one fit per test year. A variable whose sign changes between years is listed as unstable; the rule only asks that a candidate does not make a stable one unstable.

| Variable | 2022 | 2023 | 2024 | 2025 | Stable |
|---|---:|---:|---:|---:|---|
| log_population | 0.1214 | 0.1276 | 0.0823 | 0.0807 | yes |
| log_density | 0.1452 | 0.1627 | 0.1928 | 0.1476 | yes |
| log_income | -0.2066 | -0.2469 | -0.3194 | -0.225 | yes |
| pct_bachelors_plus | 0.0234 | -0.1072 | -0.092 | -0.0861 | no |
| margin | -0.0043 | -0.1099 | -0.09 | -0.0543 | yes |
| log1p_solar_mw | 0.0205 | -0.0514 | 0.0148 | 0.0281 | no |
| log1p_wind_mw | -0.1109 | -0.0812 | 0.0174 | 0.0097 | no |
| neighbor_severe_share | 0.1344 | 0.1419 | 0.1291 | 0.0809 | yes |
| log1p_queue_mw | 0.4753 | 0.471 | 0.395 | 0.3947 | yes |
| state_severe_share | 0.1967 | 0.2216 | 0.2041 | 0.233 | yes |
| in_income_pc | 0.0386 | 0.2121 | 0.1137 | -0.0006 | no |
| in_pop_growth_5y | -0.1794 | -0.0936 | -0.1506 | -0.1934 | yes |
| in_hpi_growth_5y | 0.0271 | 0.1002 | 0.1574 | 0.1805 | yes |
| in_poverty_pct | -0.296 | -0.2407 | -0.3103 | -0.4139 | yes |
| in_median_hh_income_yr | -0.106 | 0.0481 | 0.1472 | 0.171 | no |
| in_employment | 0.1365 | 0.1279 | 0.1148 | 0.0725 | yes |
| in_construction_est_share | 0.2326 | 0.1731 | 0.227 | 0.1703 | yes |
| in_utilities_est_share | -0.0414 | -0.0839 | -0.1231 | -0.2182 | yes |
| in_ag_support_est_share | -0.0841 | -0.0167 | -0.0132 | -0.0483 | yes |
| in_local_govts | 0.2419 | 0.2974 | 0.3048 | 0.2582 | yes |

Promoted: none.
