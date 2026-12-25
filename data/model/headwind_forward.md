# Headwind forward backtests (model program, stage two)

Built by `scripts/headwind_forward.py`. Internal. Each challenger is fit only on years before the test year and scored on that year's first severe restrictions (severity 3 or 4). These are backtests: they choose the method, and only the frozen vintages (`data/model/model_scorecard.md`) open a stage.

Gate: Brier skill 0.05 or more on at least 3 of 4 test years, and a median AUC no more than 0.0 below window_annualized (0.7374).

The ceiling column is the Brier skill a perfectly calibrated version of the same ranking would reach on that year (isotonic regression fit on the test year itself). It is a diagnostic of what the ranking allows, not a result.

| Challenger | Test year | Counties | Events | AUC | Brier skill | Ceiling | ECE | Mean chance |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| window_annualized | 2022 | 2767 | 69 | 0.7449 | 0.0041 | 0.0313 | 0.0146 | 0.0111 |
| window_annualized | 2023 | 2698 | 69 | 0.7184 | -0.0017 | 0.0254 | 0.006 | 0.0212 |
| window_annualized | 2024 | 2629 | 65 | 0.7451 | -0.0129 | 0.0323 | 0.0087 | 0.0334 |
| window_annualized | 2025 | 2564 | 43 | 0.7299 | -0.1574 | 0.0165 | 0.0279 | 0.0447 |
| yearly | 2022 | 2767 | 69 | 0.7489 | 0.0046 | 0.0317 | 0.0143 | 0.0114 |
| yearly | 2023 | 2698 | 69 | 0.7088 | -0.0082 | 0.0249 | 0.0043 | 0.0244 |
| yearly | 2024 | 2629 | 65 | 0.7284 | -0.011 | 0.0298 | 0.0055 | 0.0303 |
| yearly | 2025 | 2564 | 43 | 0.7277 | -0.0546 | 0.0167 | 0.0139 | 0.0307 |
| yearly_recal | 2022 | 2767 | 69 | 0.7489 | 0.0082 | 0.0317 | 0.0065 | 0.0199 |
| yearly_recal | 2023 | 2698 | 69 | 0.7088 | -0.0323 | 0.0249 | 0.0193 | 0.0448 |
| yearly_recal | 2024 | 2629 | 65 | 0.7284 | 0.0143 | 0.0298 | 0.005 | 0.0297 |
| yearly_recal | 2025 | 2564 | 43 | 0.7277 | -0.0012 | 0.0167 | 0.0082 | 0.025 |
| yearly_level | 2022 | 2767 | 69 | 0.7489 | 0.0071 | 0.0317 | 0.0111 | 0.0143 |
| yearly_level | 2023 | 2698 | 69 | 0.7088 | -0.0092 | 0.0249 | 0.0038 | 0.0249 |
| yearly_level | 2024 | 2629 | 65 | 0.7284 | -0.0022 | 0.0298 | 0.0015 | 0.0256 |
| yearly_level | 2025 | 2564 | 43 | 0.7277 | -0.0274 | 0.0167 | 0.008 | 0.0247 |
| yearly_recent | 2022 | 2767 | 69 | 0.7559 | 0.0069 | 0.0316 | 0.0146 | 0.0109 |
| yearly_recent | 2023 | 2698 | 69 | 0.7064 | -0.0054 | 0.0235 | 0.0012 | 0.0267 |
| yearly_recent | 2024 | 2629 | 65 | 0.7315 | 0.0057 | 0.0308 | 0.0063 | 0.0311 |
| yearly_recent | 2025 | 2564 | 43 | 0.73 | -0.0217 | 0.0169 | 0.0109 | 0.0277 |
| yearly_sparse | 2022 | 2767 | 69 | 0.755 | 0.0058 | 0.0311 | 0.0139 | 0.0113 |
| yearly_sparse | 2023 | 2698 | 69 | 0.7139 | -0.0046 | 0.0239 | 0.0054 | 0.0218 |
| yearly_sparse | 2024 | 2629 | 65 | 0.7497 | 0.0042 | 0.029 | 0.0041 | 0.022 |
| yearly_sparse | 2025 | 2564 | 43 | 0.7386 | -0.016 | 0.019 | 0.0088 | 0.0255 |

| Challenger | Years at target | Median AUC | Median Brier skill | Passes |
|---|---:|---:|---:|---|
| window_annualized | 0 | 0.7374 | -0.0073 | no |
| yearly | 0 | 0.7281 | -0.0096 | no |
| yearly_recal | 0 | 0.7281 | 0.0035 | no |
| yearly_level | 0 | 0.7281 | -0.0057 | no |
| yearly_recent | 0 | 0.7308 | 0.0001 | no |
| yearly_sparse | 0 | 0.7442 | -0.0002 | no |

Variables yearly_sparse keeps, by test year:

- 2022 (16): log_population, log_density, log_income, pct_bachelors_plus, log1p_wind_mw, neighbor_severe_share, log1p_queue_mw, state_severe_share, in_pop_growth_5y, in_hpi_growth_5y, in_poverty_pct, in_employment, in_construction_est_share, in_utilities_est_share, in_ag_support_est_share, in_local_govts
- 2023 (16): log_population, log_density, log_income, margin, log1p_solar_mw, log1p_wind_mw, neighbor_severe_share, log1p_queue_mw, state_severe_share, in_income_pc, in_hpi_growth_5y, in_poverty_pct, in_employment, in_construction_est_share, in_utilities_est_share, in_local_govts
- 2024 (6): neighbor_severe_share, log1p_queue_mw, state_severe_share, in_hpi_growth_5y, in_median_hh_income_yr, in_local_govts
- 2025 (6): neighbor_severe_share, log1p_queue_mw, state_severe_share, in_hpi_growth_5y, in_median_hh_income_yr, in_local_govts

Chosen: none; the current forward score stays.
