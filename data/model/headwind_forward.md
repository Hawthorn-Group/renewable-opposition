# Headwind forward backtests (model program, stage two)

Built by `scripts/headwind_forward.py`. Internal. Each challenger is fit only on years before the test year and scored on that year's first severe restrictions (severity 3 or 4). These are backtests: they choose the method, and only the frozen vintages (`data/model/model_scorecard.md`) open a stage.

Gate: Brier skill 0.05 or more on at least 3 of 4 test years, and a median AUC no more than 0.0 below window_annualized (0.7388).

The ceiling column is the Brier skill a perfectly calibrated version of the same ranking would reach on that year (isotonic regression fit on the test year itself). It is a diagnostic of what the ranking allows, not a result.

| Challenger | Test year | Counties | Events | AUC | Brier skill | Ceiling | ECE | Mean chance |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| window_annualized | 2022 | 2766 | 69 | 0.7424 | 0.0044 | 0.0303 | 0.0138 | 0.0114 |
| window_annualized | 2023 | 2697 | 69 | 0.7168 | -0.0037 | 0.0248 | 0.0055 | 0.022 |
| window_annualized | 2024 | 2628 | 66 | 0.7442 | -0.0113 | 0.0338 | 0.0084 | 0.0335 |
| window_annualized | 2025 | 2562 | 44 | 0.7351 | -0.149 | 0.0191 | 0.0283 | 0.0455 |
| yearly | 2022 | 2766 | 69 | 0.7499 | 0.0049 | 0.0332 | 0.0144 | 0.0113 |
| yearly | 2023 | 2697 | 69 | 0.708 | -0.009 | 0.0248 | 0.0042 | 0.0245 |
| yearly | 2024 | 2628 | 66 | 0.727 | -0.0091 | 0.0292 | 0.0052 | 0.0303 |
| yearly | 2025 | 2562 | 44 | 0.7319 | -0.0486 | 0.0179 | 0.0137 | 0.0309 |
| yearly_recal | 2022 | 2766 | 69 | 0.7499 | 0.0091 | 0.0332 | 0.0064 | 0.0199 |
| yearly_recal | 2023 | 2697 | 69 | 0.708 | -0.0345 | 0.0248 | 0.0197 | 0.0453 |
| yearly_recal | 2024 | 2628 | 66 | 0.727 | 0.0148 | 0.0292 | 0.0046 | 0.0297 |
| yearly_recal | 2025 | 2562 | 44 | 0.7319 | 0.0007 | 0.0179 | 0.0082 | 0.0254 |
| yearly_level | 2022 | 2766 | 69 | 0.7499 | 0.0075 | 0.0332 | 0.011 | 0.0143 |
| yearly_level | 2023 | 2697 | 69 | 0.708 | -0.0098 | 0.0248 | 0.004 | 0.0249 |
| yearly_level | 2024 | 2628 | 66 | 0.727 | -0.0006 | 0.0292 | 0.0019 | 0.0256 |
| yearly_level | 2025 | 2562 | 44 | 0.7319 | -0.024 | 0.0179 | 0.0079 | 0.0251 |
| yearly_recent | 2022 | 2766 | 69 | 0.7563 | 0.0067 | 0.0312 | 0.0146 | 0.0109 |
| yearly_recent | 2023 | 2697 | 69 | 0.7057 | -0.0057 | 0.0223 | 0.0013 | 0.0269 |
| yearly_recent | 2024 | 2628 | 66 | 0.7282 | 0.0075 | 0.0304 | 0.0059 | 0.031 |
| yearly_recent | 2025 | 2562 | 44 | 0.7343 | -0.0179 | 0.0185 | 0.0106 | 0.0278 |
| yearly_sparse | 2022 | 2766 | 69 | 0.757 | 0.0049 | 0.0328 | 0.0142 | 0.0108 |
| yearly_sparse | 2023 | 2697 | 69 | 0.7132 | -0.0053 | 0.0231 | 0.0053 | 0.0219 |
| yearly_sparse | 2024 | 2628 | 66 | 0.7483 | 0.0047 | 0.0286 | 0.0045 | 0.022 |
| yearly_sparse | 2025 | 2562 | 44 | 0.7422 | -0.0139 | 0.0207 | 0.0086 | 0.0257 |

| Challenger | Years at target | Median AUC | Median Brier skill | Passes |
|---|---:|---:|---:|---|
| window_annualized | 0 | 0.7388 | -0.0075 | no |
| yearly | 0 | 0.7294 | -0.009 | no |
| yearly_recal | 0 | 0.7294 | 0.0049 | no |
| yearly_level | 0 | 0.7294 | -0.0052 | no |
| yearly_recent | 0 | 0.7312 | 0.0005 | no |
| yearly_sparse | 0 | 0.7452 | -0.0003 | no |

Variables yearly_sparse keeps, by test year:

- 2022 (11): log_density, log1p_wind_mw, neighbor_severe_share, log1p_queue_mw, state_severe_share, in_hpi_growth_5y, in_poverty_pct, in_employment, in_construction_est_share, in_utilities_est_share, in_local_govts
- 2023 (16): log_population, log_density, log_income, margin, log1p_solar_mw, log1p_wind_mw, neighbor_severe_share, log1p_queue_mw, state_severe_share, in_income_pc, in_hpi_growth_5y, in_poverty_pct, in_employment, in_construction_est_share, in_utilities_est_share, in_local_govts
- 2024 (6): neighbor_severe_share, log1p_queue_mw, state_severe_share, in_hpi_growth_5y, in_median_hh_income_yr, in_local_govts
- 2025 (6): neighbor_severe_share, log1p_queue_mw, state_severe_share, in_hpi_growth_5y, in_median_hh_income_yr, in_local_govts

Chosen: none; the current forward score stays.
