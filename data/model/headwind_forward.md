# Headwind forward backtests (model program, stage two)

Built by `scripts/headwind_forward.py`. Internal. Each challenger is fit only on years before the test year and scored on that year's first severe restrictions (severity 3 or 4). These are backtests: they choose the method, and only the frozen vintages (`data/model/model_scorecard.md`) open a stage.

Gate: Brier skill 0.05 or more on at least 3 of 4 test years, and a median AUC no more than 0.0 below window_annualized (0.7328).

The ceiling column is the Brier skill a perfectly calibrated version of the same ranking would reach on that year (isotonic regression fit on the test year itself). It is a diagnostic of what the ranking allows, not a result.

| Challenger | Test year | Counties | Events | AUC | Brier skill | Ceiling | ECE | Mean chance |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| window_annualized | 2022 | 2779 | 64 | 0.738 | 0.0027 | 0.0272 | 0.0125 | 0.0106 |
| window_annualized | 2023 | 2715 | 66 | 0.7276 | -0.0097 | 0.0262 | 0.0073 | 0.0199 |
| window_annualized | 2024 | 2649 | 62 | 0.7433 | -0.0247 | 0.0288 | 0.0072 | 0.0306 |
| window_annualized | 2025 | 2587 | 39 | 0.7211 | -0.1765 | 0.0133 | 0.0255 | 0.0406 |
| yearly | 2022 | 2779 | 64 | 0.7415 | 0.0029 | 0.0292 | 0.0132 | 0.0101 |
| yearly | 2023 | 2715 | 66 | 0.7156 | -0.0118 | 0.0257 | 0.0058 | 0.0222 |
| yearly | 2024 | 2649 | 62 | 0.7247 | -0.018 | 0.0271 | 0.005 | 0.0284 |
| yearly | 2025 | 2587 | 39 | 0.7212 | -0.0675 | 0.0128 | 0.0138 | 0.0289 |
| yearly_recal | 2022 | 2779 | 64 | 0.7415 | -0.0022 | 0.0292 | 0.0111 | 0.0141 |
| yearly_recal | 2023 | 2715 | 66 | 0.7156 | -0.0159 | 0.0257 | 0.0157 | 0.04 |
| yearly_recal | 2024 | 2649 | 62 | 0.7247 | 0.0108 | 0.0271 | 0.0054 | 0.0288 |
| yearly_recal | 2025 | 2587 | 39 | 0.7212 | -0.0057 | 0.0128 | 0.0087 | 0.0238 |
| yearly_level | 2022 | 2779 | 64 | 0.7415 | 0.0035 | 0.0292 | 0.012 | 0.0114 |
| yearly_level | 2023 | 2715 | 66 | 0.7156 | -0.0134 | 0.0257 | 0.0052 | 0.023 |
| yearly_level | 2024 | 2649 | 62 | 0.7247 | -0.0087 | 0.0271 | 0.0018 | 0.0243 |
| yearly_level | 2025 | 2587 | 39 | 0.7212 | -0.0386 | 0.0128 | 0.0083 | 0.0234 |
| yearly_recent | 2022 | 2779 | 64 | 0.7436 | 0.0042 | 0.025 | 0.0137 | 0.0097 |
| yearly_recent | 2023 | 2715 | 66 | 0.7163 | -0.0076 | 0.0234 | 0.002 | 0.0242 |
| yearly_recent | 2024 | 2649 | 62 | 0.7236 | -0.0025 | 0.0266 | 0.0057 | 0.0291 |
| yearly_recent | 2025 | 2587 | 39 | 0.7185 | -0.0317 | 0.0134 | 0.0111 | 0.0261 |
| yearly_sparse | 2022 | 2779 | 64 | 0.7387 | 0.0034 | 0.0285 | 0.0129 | 0.0101 |
| yearly_sparse | 2023 | 2715 | 66 | 0.7234 | -0.0082 | 0.0246 | 0.007 | 0.0197 |
| yearly_sparse | 2024 | 2649 | 62 | 0.7539 | 0.0009 | 0.0276 | 0.0042 | 0.0204 |
| yearly_sparse | 2025 | 2587 | 39 | 0.7343 | -0.02 | 0.0153 | 0.0087 | 0.0238 |

| Challenger | Years at target | Median AUC | Median Brier skill | Passes |
|---|---:|---:|---:|---|
| window_annualized | 0 | 0.7328 | -0.0172 | no |
| yearly | 0 | 0.7229 | -0.0149 | no |
| yearly_recal | 0 | 0.7229 | -0.004 | no |
| yearly_level | 0 | 0.7229 | -0.0111 | no |
| yearly_recent | 0 | 0.721 | -0.005 | no |
| yearly_sparse | 0 | 0.7365 | -0.0037 | no |

Variables yearly_sparse keeps, by test year:

- 2022 (20): log_population, log_density, log_income, pct_bachelors_plus, margin, log1p_solar_mw, log1p_wind_mw, neighbor_severe_share, log1p_queue_mw, state_severe_share, in_income_pc, in_pop_growth_5y, in_hpi_growth_5y, in_poverty_pct, in_median_hh_income_yr, in_employment, in_construction_est_share, in_utilities_est_share, in_ag_support_est_share, in_local_govts
- 2023 (15): log_density, log_income, margin, log1p_solar_mw, log1p_wind_mw, neighbor_severe_share, log1p_queue_mw, state_severe_share, in_income_pc, in_hpi_growth_5y, in_poverty_pct, in_employment, in_construction_est_share, in_utilities_est_share, in_local_govts
- 2024 (6): neighbor_severe_share, log1p_queue_mw, state_severe_share, in_hpi_growth_5y, in_median_hh_income_yr, in_local_govts
- 2025 (6): neighbor_severe_share, log1p_queue_mw, state_severe_share, in_hpi_growth_5y, in_median_hh_income_yr, in_local_govts

Chosen: none; the current forward score stays.
