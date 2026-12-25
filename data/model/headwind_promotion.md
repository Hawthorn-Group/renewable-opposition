# Headwind promotion rule (model program, stage three)

Built by `scripts/headwind_promotion.py`. Internal. Each candidate is added to the registered pool and fit, like the pool alone, on county-years before each test year, then scored on that year's first severe restrictions (severity 3 or 4). A candidate is promoted only when all four checks hold:

- Gain: AUC at least 0.01 above the pool alone on at least 3 of 4 test years.
- Calibration: the 12-month chance meets the pilot stage's ECE target on at least as many test years as the pool alone.
- Controls: the median AUC gain beats the best of 10 controls, each with the candidate's values shuffled across counties within every year.
- Signs: the candidate's coefficient keeps one sign in every test year, and no pool variable that kept its sign loses it.

A pass changes nothing by itself: the weekly job opens an issue, and the registration amendment comes in a pull request.

| Candidate | Years with gain | Median AUC gain | Best control gain | Years calibrated (pool, with candidate) | Sign stable | Pool signs lost | Promote |
|---|---:|---:|---:|---|---|---|---|
| in_cropland_share | 2 | 0.0097 | 0.0005 | 4, 4 | yes | log1p_solar_mw | no |
| in_land_value_acre | 0 | 0.001 | 0.0009 | 4, 4 | no | log1p_solar_mw | no |
| in_opp_conflicts | 0 | 0.0037 | 0.002 | 4, 4 | yes | none | no |
| in_opp_strong_tactics | 0 | 0.0009 | 0.0034 | 4, 4 | yes | none | no |
| in_opp_groups_same_county | 0 | -0.0006 | 0.0006 | 4, 4 | no | none | no |
| in_opp_groups_next_door | 0 | -0.0007 | 0.0003 | 4, 4 | yes | log1p_wind_mw | no |
| in_noaa_temp_mean_f | 2 | 0.0081 | 0.0012 | 4, 4 | yes | log1p_solar_mw | no |
| in_noaa_heating_dd | 1 | 0.0073 | 0.0005 | 4, 4 | yes | log1p_solar_mw | no |
| in_plg_acsm_built_pre1960 | 1 | 0.0067 | 0.0012 | 4, 4 | yes | log1p_solar_mw | no |
| in_plg_fec_small_share | 0 | 0.0044 | 0.0002 | 4, 4 | yes | log1p_wind_mw | no |
| in_bps_sf_units_per_1k | 1 | 0.006 | 0.0007 | 4, 4 | yes | log1p_wind_mw | no |
| in_bps_units_per_1k | 1 | 0.0071 | 0.0014 | 4, 4 | yes | log1p_wind_mw | no |
| in_local_uncontested_share | 0 | 0.0009 | 0.0016 | 4, 4 | yes | log1p_solar_mw | no |
| in_board_new_winner_share | 0 | -0.0004 | 0.0004 | 4, 4 | no | log1p_wind_mw | no |
| in_stokes_wind_opposed | 0 | 0.0007 | 0.0004 | 4, 4 | yes | log1p_solar_mw | no |
| in_localview_siting_share | 0 | -0.0003 | -0.0001 | 4, 4 | no | log1p_wind_mw | no |
| in_eia860_canceled | 0 | -0.0003 | 0.0008 | 4, 4 | no | none | no |

## Would more variables rank better?

The pool's model with every waiting candidate at once, beside the pool alone. The confirmation year (2026, partly observed: 51 first severe restrictions so far) is the year after the last test year; no selection step looks at it. A bundle is worth adopting only if it beats the pool alone on the test years and on the confirmation year.

| Variables | Count | 2022 | 2023 | 2024 | 2025 | Median | 2026 (confirmation) |
|---|---:|---:|---:|---:|---:|---:|---:|
| pool alone | 20 | 0.7489 | 0.7088 | 0.7284 | 0.7277 | 0.7281 | 0.7514 |
| pool + every candidate (L2) | 37 | 0.7661 | 0.7211 | 0.7553 | 0.7555 | 0.7554 | 0.7325 |
| pool + every candidate (L1) | 37 (31 kept) | 0.7606 | 0.7208 | 0.7577 | 0.7571 | 0.7574 | 0.7314 |

Bundles above the pool alone on both: none.

## The pool's coefficients by test year

Standardized coefficients of the pool alone, one fit per test year. A variable whose sign changes between years is listed as unstable; the rule only asks that a candidate does not make a stable one unstable.

| Variable | 2022 | 2023 | 2024 | 2025 | Stable |
|---|---:|---:|---:|---:|---|
| log_population | 0.1205 | 0.1627 | 0.118 | 0.1138 | yes |
| log_density | 0.156 | 0.1464 | 0.1198 | 0.1136 | yes |
| log_income | -0.3066 | -0.3829 | -0.3957 | -0.3447 | yes |
| pct_bachelors_plus | 0.1161 | -0.0123 | -0.0384 | -0.0544 | no |
| margin | 0.003 | -0.1183 | -0.0997 | -0.0516 | no |
| log1p_solar_mw | -0.0053 | -0.0763 | -0.0119 | -0.0241 | yes |
| log1p_wind_mw | -0.1015 | -0.0857 | -0.0026 | -0.0015 | yes |
| neighbor_severe_share | 0.1262 | 0.1252 | 0.1163 | 0.0756 | yes |
| log1p_queue_mw | 0.5277 | 0.5081 | 0.4279 | 0.4101 | yes |
| state_severe_share | 0.1978 | 0.2262 | 0.2178 | 0.2466 | yes |
| in_income_pc | -0.009 | 0.1722 | 0.1079 | 0.0021 | no |
| in_pop_growth_5y | -0.1719 | -0.0931 | -0.1401 | -0.1952 | yes |
| in_hpi_growth_5y | 0.0561 | 0.125 | 0.1693 | 0.1739 | yes |
| in_poverty_pct | -0.3205 | -0.2776 | -0.3144 | -0.4445 | yes |
| in_median_hh_income_yr | -0.0739 | 0.0872 | 0.1734 | 0.2591 | no |
| in_employment | 0.1469 | 0.1467 | 0.1785 | 0.1315 | yes |
| in_construction_est_share | 0.2631 | 0.2007 | 0.2373 | 0.1866 | yes |
| in_utilities_est_share | -0.1104 | -0.1011 | -0.1729 | -0.1818 | yes |
| in_ag_support_est_share | -0.0568 | -0.0127 | 0.0297 | 0.007 | no |
| in_local_govts | 0.2184 | 0.2778 | 0.2686 | 0.2216 | yes |

Promoted: none.
