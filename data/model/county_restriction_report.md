# Renewable Headwind Model: county part

Written by `scripts/county_restriction_model.py` under `config/county_model_registration.json` (registered 2026-10-16). Do not edit by hand.

**What the scores are.** A resemblance to counties that enacted a severe restriction on renewable energy (severity 3 or 4), from county attributes. Not a probability that a county will restrict, and not a cause. Internal: no page, county report or headline figure reads them.

**The main threat.** Most counties have never been examined, so a county without a recorded restriction may simply be one no source looked at. The NREL-only refit below is the check on that.

## Results

| Label | Run | Counties | Positives | Selected variables | C | Median AUC (p10 to p90) | State-grouped AUC | Brier skill | ECE | Gate |
|---|---|---:|---:|---|---:|---|---:|---:|---:|---|
| `new_severe_2022_2025` | facilities | 2767 | 246 | `log_population`, `pct_bachelors_plus`, `log1p_wind_mw`, `neighbor_severe_share`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_median_hh_income_yr`, `in_employment`, `in_construction_est_share`, `in_utilities_est_share`, `in_ag_support_est_share`, `in_local_govts` | 0.03 | 0.7336 (0.6832 to 0.7879) | 0.7186 | 0.0561 | 0.0052 | PROMOTE |
| `new_severe_2022_2025` | queue | 2767 | 246 | `neighbor_severe_share`, `log1p_queue_mw`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_employment`, `in_construction_est_share`, `in_utilities_est_share`, `in_local_govts` | 0.3 | 0.7374 (0.7051 to 0.7971) | 0.7305 | 0.0649 | 0.0051 | PROMOTE |
| `has_severe` | facilities | 3144 | 674 | `log_population`, `log_density`, `pct_bachelors_plus`, `margin`, `log1p_wind_mw`, `neighbor_severe_share`, `state_severe_share`, `in_income_pc`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_construction_est_share`, `in_utilities_est_share`, `in_ag_support_est_share`, `in_local_govts` | 1.0 | 0.7966 (0.7837 to 0.8143) | 0.7942 | 0.2225 | 0.0071 | PROMOTE |
| `has_severe` | queue | 3144 | 674 | `log_population`, `log_density`, `log_income`, `margin`, `log1p_wind_mw`, `neighbor_severe_share`, `log1p_queue_mw`, `state_severe_share`, `in_income_pc`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_employment`, `in_construction_est_share`, `in_utilities_est_share`, `in_ag_support_est_share`, `in_local_govts` | 0.1 | 0.8004 (0.7852 to 0.8175) | 0.7982 | 0.2271 | 0.0102 | PROMOTE |
| `has_severity_4` | facilities | 3144 | 453 | `log_population`, `log_density`, `log_income`, `log1p_solar_mw`, `log1p_wind_mw`, `neighbor_severe_share`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_construction_est_share`, `in_utilities_est_share`, `in_local_govts` | 1.0 | 0.7957 (0.7729 to 0.8233) | 0.7951 | 0.1887 | 0.0061 | PROMOTE |
| `has_severity_4` | queue | 3144 | 453 | `log_population`, `log_density`, `log_income`, `pct_bachelors_plus`, `neighbor_severe_share`, `log1p_queue_mw`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_construction_est_share`, `in_utilities_est_share`, `in_local_govts` | 1.0 | 0.8017 (0.7794 to 0.8283) | 0.7994 | 0.1945 | 0.0033 | PROMOTE |

## Coefficients (standardized variables)

Full-sample fit, with the range over the 25 cross-validation folds. Every selected variable keeps its sign in all 25 by construction.

**`new_severe_2022_2025`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `in_poverty_pct` | -0.3775 | -0.4224 | -0.2918 |
| `in_local_govts` | 0.3416 | 0.2704 | 0.378 |
| `in_median_hh_income_yr` | 0.2073 | 0.1434 | 0.2623 |
| `in_pop_growth_5y` | -0.1686 | -0.2076 | -0.0974 |
| `log1p_wind_mw` | 0.1427 | 0.0652 | 0.1895 |
| `pct_bachelors_plus` | -0.1257 | -0.1969 | -0.0478 |
| `in_hpi_growth_5y` | 0.1236 | 0.0507 | 0.1898 |
| `state_severe_share` | 0.1213 | 0.0878 | 0.1537 |
| `in_income_pc` | -0.1201 | -0.1673 | -0.0423 |
| `neighbor_severe_share` | 0.1158 | 0.0591 | 0.1766 |
| `in_utilities_est_share` | -0.1148 | -0.2192 | -0.0454 |
| `in_employment` | 0.1072 | 0.0391 | 0.1599 |
| `in_construction_est_share` | 0.0939 | 0.0295 | 0.1494 |
| `log_population` | 0.0767 | 0.0366 | 0.1183 |
| `in_ag_support_est_share` | -0.0591 | -0.1053 | -0.0238 |

**`new_severe_2022_2025`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `in_poverty_pct` | -0.7463 | -0.9045 | -0.5878 |
| `log1p_queue_mw` | 0.3398 | 0.2601 | 0.4239 |
| `in_local_govts` | 0.334 | 0.2646 | 0.3976 |
| `in_pop_growth_5y` | -0.2858 | -0.3756 | -0.1874 |
| `in_income_pc` | -0.2462 | -0.3339 | -0.1476 |
| `in_hpi_growth_5y` | 0.171 | 0.0967 | 0.2716 |
| `in_utilities_est_share` | -0.1665 | -0.3705 | -0.0536 |
| `in_employment` | 0.1591 | 0.0822 | 0.2022 |
| `state_severe_share` | 0.1058 | 0.0557 | 0.1474 |
| `neighbor_severe_share` | 0.1036 | 0.0323 | 0.1873 |
| `in_construction_est_share` | 0.1018 | 0.0197 | 0.1686 |

**`has_severe`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.608 | 0.5276 | 0.6981 |
| `log_population` | 0.5778 | 0.4584 | 0.6694 |
| `in_poverty_pct` | -0.3892 | -0.455 | -0.298 |
| `log_density` | -0.3416 | -0.4408 | -0.2381 |
| `neighbor_severe_share` | 0.2949 | 0.2188 | 0.3765 |
| `in_local_govts` | 0.187 | 0.1449 | 0.2202 |
| `log1p_wind_mw` | 0.1259 | 0.0832 | 0.1757 |
| `in_income_pc` | -0.1164 | -0.1754 | -0.0432 |
| `pct_bachelors_plus` | -0.1156 | -0.1945 | -0.0398 |
| `in_ag_support_est_share` | -0.0977 | -0.1781 | -0.0403 |
| `margin` | 0.0877 | 0.0113 | 0.1612 |
| `in_hpi_growth_5y` | 0.0801 | 0.0208 | 0.1193 |
| `in_utilities_est_share` | -0.0594 | -0.1815 | -0.0017 |
| `in_construction_est_share` | 0.0452 | 0.0057 | 0.0961 |

**`has_severe`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.5917 | 0.5168 | 0.676 |
| `in_poverty_pct` | -0.4189 | -0.4777 | -0.3262 |
| `log_population` | 0.2858 | 0.1743 | 0.3544 |
| `neighbor_severe_share` | 0.285 | 0.2121 | 0.3666 |
| `log1p_queue_mw` | 0.2565 | 0.2153 | 0.3172 |
| `log_density` | -0.1998 | -0.2942 | -0.1169 |
| `in_local_govts` | 0.1775 | 0.1301 | 0.2176 |
| `log_income` | -0.1249 | -0.2037 | -0.0127 |
| `in_income_pc` | -0.1064 | -0.1816 | -0.0363 |
| `in_employment` | 0.1059 | 0.0294 | 0.2443 |
| `in_hpi_growth_5y` | 0.0976 | 0.0403 | 0.1321 |
| `in_ag_support_est_share` | -0.0829 | -0.1542 | -0.0251 |
| `margin` | 0.0801 | 0.0219 | 0.1281 |
| `in_construction_est_share` | 0.0782 | 0.0332 | 0.1299 |
| `in_utilities_est_share` | -0.0718 | -0.1803 | -0.0175 |
| `log1p_wind_mw` | 0.0685 | 0.0327 | 0.1247 |

**`has_severity_4`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `log_population` | 0.5786 | 0.4362 | 0.76 |
| `state_severe_share` | 0.5103 | 0.4374 | 0.575 |
| `in_poverty_pct` | -0.4093 | -0.5334 | -0.332 |
| `in_local_govts` | 0.2713 | 0.2107 | 0.3568 |
| `neighbor_severe_share` | 0.2507 | 0.1497 | 0.3178 |
| `log_density` | -0.2136 | -0.3673 | -0.0763 |
| `in_income_pc` | -0.2036 | -0.2857 | -0.1385 |
| `in_utilities_est_share` | -0.1766 | -0.3721 | -0.0627 |
| `log_income` | -0.1446 | -0.2396 | -0.0375 |
| `in_pop_growth_5y` | -0.1242 | -0.2117 | -0.0532 |
| `in_construction_est_share` | 0.112 | 0.0472 | 0.1841 |
| `log1p_solar_mw` | 0.0936 | 0.0339 | 0.1476 |
| `log1p_wind_mw` | 0.0808 | 0.019 | 0.1443 |
| `in_hpi_growth_5y` | 0.0748 | 0.0283 | 0.1318 |

**`has_severity_4`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.5105 | 0.4415 | 0.5787 |
| `log_population` | 0.4591 | 0.2997 | 0.5988 |
| `in_poverty_pct` | -0.4533 | -0.6049 | -0.3734 |
| `log1p_queue_mw` | 0.3147 | 0.2581 | 0.3748 |
| `in_local_govts` | 0.2522 | 0.1872 | 0.333 |
| `in_income_pc` | -0.2504 | -0.3896 | -0.1597 |
| `neighbor_severe_share` | 0.242 | 0.1341 | 0.3113 |
| `log_income` | -0.2156 | -0.3356 | -0.0909 |
| `in_utilities_est_share` | -0.1869 | -0.3671 | -0.0763 |
| `log_density` | -0.1511 | -0.2869 | -0.0104 |
| `in_pop_growth_5y` | -0.149 | -0.2379 | -0.0796 |
| `pct_bachelors_plus` | 0.1443 | 0.0347 | 0.2406 |
| `in_construction_est_share` | 0.1259 | 0.0691 | 0.1927 |
| `in_hpi_growth_5y` | 0.1149 | 0.0585 | 0.1708 |

## Diagnostics

| Label | Run | Stability cost | Recalibration slope before, after | Moran's I on residual (p) |
|---|---|---:|---|---|
| `new_severe_2022_2025` | facilities | 0.0008 | 1.0675, 0.9905 | 0.0473 (0.002) |
| `new_severe_2022_2025` | queue | 0.0009 | 0.9531, 0.9958 | 0.0458 (0.002) |
| `has_severe` | facilities | 0.0 | 0.9758, 0.9953 | -0.0435 (1.0) |
| `has_severe` | queue | 0.0005 | 0.9934, 0.9955 | -0.0451 (1.0) |
| `has_severity_4` | facilities | 0.0 | 0.9669, 0.9928 | -0.0069 (0.735) |
| `has_severity_4` | queue | 0.0 | 0.9668, 0.9946 | -0.0073 (0.741) |

A Moran's I well above zero means the errors cluster in space: neighbouring counties are mis-scored together, so the model misses something regional, such as state law or a regional campaign. The snapshot labels' negative values come from `neighbor_severe_share`, which there is built from the same labels the model predicts, so the neighbours' outcomes are already in the score; the primary label's variable uses only restrictions before 2022 and does not have this.

## Primary label checks, facilities run

- **NREL-only labels** (2913 counties, 67 positive): median AUC 0.7188; sign changes: `log_population`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_employment`, `in_ag_support_est_share`; Spearman with the all-source score 0.8397. The registered reading applies: the all-source result partly reflects where sources looked.
- **Without positives that rest only on an NREL year** (2727 counties, 206 positive): median AUC 0.7276; sign changes: none.
- **Held-back 2026** (2521 counties still without a severe restriction at the end of 2025, 51 enacted one in 2026): AUC 0.7274. 2026 is a partial year; restrictions enacted in it are still being recorded.

## Primary label checks, queue run

- **NREL-only labels** (2913 counties, 67 positive): median AUC 0.7112; sign changes: `in_hpi_growth_5y`, `in_employment`; Spearman with the all-source score 0.862. The registered reading applies: the all-source result partly reflects where sources looked.
- **Without positives that rest only on an NREL year** (2727 counties, 206 positive): median AUC 0.7513; sign changes: none.
- **Held-back 2026** (2521 counties still without a severe restriction at the end of 2025, 51 enacted one in 2026): AUC 0.7053. 2026 is a partial year; restrictions enacted in it are still being recorded.

## Registration amendments

- 2026-10-16 (after the first fit): log1p_solar_mw and log1p_wind_mw as of 2021: a retired plant counts when it retired after 2021, not when its year is 2021 or earlier. For a retired plant, facilities.csv's year is EIA's retirement year, not its operating year, so the registered wording counted plants already closed by the cut (104) and missed plants still running then (80). Found while checking the first fit; 184 plants, 2.5 GW in all. The snapshot definition (operating or retired, any year) is unchanged.
- 2026-11-20 (after the first fit): Adds ten variables to the pool, in both runs: state_severe_share (the share of the other counties in the same state with a severe restriction dated before 2022) and the nine plug-in inputs configured in config/headwind_inputs.json (BEA per capita income and five-year population change, the FHFA five-year house price change, the SAIPE poverty rate and median household income, and the County Business Patterns employment and construction, utilities and agriculture support establishment shares), each read for 2021 for the primary label and for its latest year for the snapshot labels. Every configured input enters, not a chosen few; the selection rule, the folds and the gate are unchanged. Plug-in variables are named in_<id> and read through scripts/headwind_inputs.py. Price, 2026-11-20: keep improving the model's algorithm and inputs. The residual Moran's I of 0.10 (p 0.001) showed errors clustered by region, which a state-level share addresses, and the inputs are the first county measures that can be read as of 2021 rather than from the 2020 to 2024 ACS. Before the pool was settled, an exploratory run added candidates one at a time and printed the held-back 2026 AUC beside the cross-validated result, so the 2026 check is no longer wholly unseen; the report says so.
- 2026-11-21 (after the first fit): Adds in_local_govts to the pool, in both runs: the log of the general purpose local governments in the county (incorporated places and town or township governments), counted from data/census_governments_2024.csv by scripts/build_headwind_local_govts.py and read as a static plug-in input. Price, 2026-11-20: try the data center model's variables. About 150 county variables from data-centers (data/county_features_expanded.csv) were each added on their own to the selected primary model of the amendment of 2026-11-20. Four kept their sign on every fold and added at least 0.01 AUC in both runs and some AUC on 2026: cropland share, local governments, incorporated places and the non-Hispanic white share. The best of ten shuffled screens of the same variables gained at most 0.005. Local governments is the one built here: the source is already in this repository and any of these governments can enact a rule the labels count. Incorporated places is part of the same count. Cropland share needs a USDA NASS key this repository does not have yet. The white share is left out: a score sold to clients does not rank counties by race.
- 2026-12-18 (after the first fit): The labels and the dated severe rules behind every Headwind variable and yearly backtest also read data/processed/ended_restrictions.csv: severe local instruments that were enacted and are no longer in force (lifted, expired, replaced or rescinded), each scored as it stood while in force by its source's own severity rule. scripts/ended_restrictions.py builds them from the Sabin Center entries build_sabin_seeds.py holds back as expired or lifted and the Moratorium Nation instruments fetch_moratorium_nation.py leaves out as expired, replaced or rescinded; scripts/build_seed_outputs.py adds every instrument a status reading found lifted or expired. county_labels.label_restrictions() is the one reading. restrictions.csv is unchanged, the pool, the selection rule, the folds and the gate are unchanged. The labels ask when a county first enacted a severe rule, but read only rules in force today, so a county whose moratorium has ended was labelled as never having restricted, and its yearly backtest event was missing (Linn County, IA, whose 2022 to 2023 solar moratorium the Sabin Center lists as expired, is the case Price raised on 2026-12-18). 155 ended instruments were added; five undated ones that kept a county out of the at-risk frame were dated from primary records by a drafter and an independent second reader (data/review/date_resolutions.csv). has_severe rose from 655 to 677 counties and new_severe_2022_2025 from 223 to 248. Every Headwind score moves once. No record score weight changed.

## Not built

- Score intervals (data-center-map's Venn-Abers intervals). The scores are internal for now.
- State siting law as a variable: it cannot be measured as of 2021 (see the registration).

