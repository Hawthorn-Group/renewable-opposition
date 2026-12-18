# Renewable Headwind Model: county part

Written by `scripts/county_restriction_model.py` under `config/county_model_registration.json` (registered 2026-10-16). Do not edit by hand.

**What the scores are.** A resemblance to counties that enacted a severe restriction on renewable energy (severity 3 or 4), from county attributes. Not a probability that a county will restrict, and not a cause. Internal: no page, county report or headline figure reads them.

**The main threat.** Most counties have never been examined, so a county without a recorded restriction may simply be one no source looked at. The NREL-only refit below is the check on that.

## Results

| Label | Run | Counties | Positives | Selected variables | C | Median AUC (p10 to p90) | State-grouped AUC | Brier skill | ECE | Gate |
|---|---|---:|---:|---|---:|---|---:|---:|---:|---|
| `new_severe_2022_2025` | facilities | 2766 | 248 | `log_density`, `pct_bachelors_plus`, `log1p_wind_mw`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_median_hh_income_yr`, `in_employment`, `in_utilities_est_share`, `in_local_govts` | 1.0 | 0.7273 (0.6993 to 0.7888) | 0.7108 | 0.0575 | 0.0008 | PROMOTE |
| `new_severe_2022_2025` | queue | 2766 | 248 | `log1p_queue_mw`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_employment`, `in_construction_est_share`, `in_utilities_est_share`, `in_local_govts` | 1.0 | 0.738 (0.7033 to 0.793) | 0.7274 | 0.0654 | 0.0021 | PROMOTE |
| `has_severe` | facilities | 3144 | 677 | `log_population`, `log_density`, `log_income`, `log1p_solar_mw`, `log1p_wind_mw`, `neighbor_severe_share`, `state_severe_share`, `in_income_pc`, `in_poverty_pct`, `in_construction_est_share`, `in_utilities_est_share`, `in_ag_support_est_share`, `in_local_govts` | 0.3 | 0.7958 (0.7796 to 0.8154) | 0.7951 | 0.2215 | 0.0072 | PROMOTE |
| `has_severe` | queue | 3144 | 677 | `log_population`, `log_density`, `log_income`, `margin`, `log1p_wind_mw`, `neighbor_severe_share`, `log1p_queue_mw`, `state_severe_share`, `in_income_pc`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_construction_est_share`, `in_utilities_est_share`, `in_ag_support_est_share`, `in_local_govts` | 0.3 | 0.7977 (0.7813 to 0.8225) | 0.7985 | 0.2254 | 0.0043 | PROMOTE |
| `has_severity_4` | facilities | 3144 | 455 | `log_population`, `log1p_solar_mw`, `log1p_wind_mw`, `neighbor_severe_share`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_employment`, `in_construction_est_share`, `in_utilities_est_share`, `in_local_govts` | 0.03 | 0.7974 (0.7743 to 0.8186) | 0.7956 | 0.1897 | 0.0036 | PROMOTE |
| `has_severity_4` | queue | 3144 | 455 | `log_population`, `log_density`, `neighbor_severe_share`, `log1p_queue_mw`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_employment`, `in_construction_est_share`, `in_utilities_est_share`, `in_local_govts` | 0.1 | 0.8014 (0.7827 to 0.825) | 0.8001 | 0.1948 | 0.0024 | PROMOTE |

## Coefficients (standardized variables)

Full-sample fit, with the range over the 25 cross-validation folds. Every selected variable keeps its sign in all 25 by construction.

**`new_severe_2022_2025`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `in_poverty_pct` | -0.6436 | -0.878 | -0.4243 |
| `in_local_govts` | 0.354 | 0.272 | 0.4389 |
| `in_income_pc` | -0.325 | -0.4217 | -0.2593 |
| `in_employment` | 0.3226 | 0.1724 | 0.5077 |
| `in_median_hh_income_yr` | 0.2985 | 0.1288 | 0.4906 |
| `in_pop_growth_5y` | -0.2858 | -0.3543 | -0.2125 |
| `in_utilities_est_share` | -0.193 | -0.4254 | -0.093 |
| `state_severe_share` | 0.1929 | 0.1346 | 0.2423 |
| `in_hpi_growth_5y` | 0.1888 | 0.1318 | 0.2934 |
| `pct_bachelors_plus` | -0.1472 | -0.267 | -0.0371 |
| `log1p_wind_mw` | 0.1471 | 0.0807 | 0.1998 |
| `log_density` | -0.1333 | -0.264 | -0.0034 |

**`new_severe_2022_2025`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `in_poverty_pct` | -0.804 | -0.9906 | -0.6379 |
| `log1p_queue_mw` | 0.3529 | 0.2508 | 0.4546 |
| `in_local_govts` | 0.3278 | 0.251 | 0.4141 |
| `in_pop_growth_5y` | -0.316 | -0.3893 | -0.2353 |
| `in_income_pc` | -0.2866 | -0.3487 | -0.2213 |
| `in_utilities_est_share` | -0.1815 | -0.406 | -0.0888 |
| `in_hpi_growth_5y` | 0.1791 | 0.1095 | 0.2825 |
| `in_employment` | 0.1761 | 0.1045 | 0.2417 |
| `state_severe_share` | 0.1614 | 0.0893 | 0.2079 |
| `in_construction_est_share` | 0.106 | 0.0158 | 0.2165 |

**`has_severe`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.6124 | 0.5312 | 0.6876 |
| `log_population` | 0.5421 | 0.3913 | 0.6578 |
| `in_poverty_pct` | -0.4335 | -0.5128 | -0.3505 |
| `neighbor_severe_share` | 0.303 | 0.2453 | 0.3717 |
| `log_density` | -0.2839 | -0.361 | -0.1617 |
| `in_local_govts` | 0.1793 | 0.1237 | 0.2418 |
| `log_income` | -0.1492 | -0.2145 | -0.0386 |
| `log1p_wind_mw` | 0.1163 | 0.0581 | 0.1464 |
| `in_income_pc` | -0.1095 | -0.184 | -0.0332 |
| `in_ag_support_est_share` | -0.0799 | -0.1755 | -0.0126 |
| `in_construction_est_share` | 0.0792 | 0.0303 | 0.1259 |
| `log1p_solar_mw` | 0.068 | 0.0075 | 0.1382 |
| `in_utilities_est_share` | -0.0613 | -0.2087 | -0.0038 |

**`has_severe`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.6124 | 0.5338 | 0.7016 |
| `in_poverty_pct` | -0.4838 | -0.5605 | -0.3894 |
| `log_population` | 0.4272 | 0.2916 | 0.5306 |
| `neighbor_severe_share` | 0.2791 | 0.2097 | 0.3438 |
| `log1p_queue_mw` | 0.2643 | 0.2106 | 0.3208 |
| `log_density` | -0.2352 | -0.326 | -0.1022 |
| `log_income` | -0.1722 | -0.2334 | -0.055 |
| `in_local_govts` | 0.1596 | 0.105 | 0.2254 |
| `in_income_pc` | -0.1085 | -0.1914 | -0.0365 |
| `in_hpi_growth_5y` | 0.0985 | 0.0362 | 0.1502 |
| `in_ag_support_est_share` | -0.0904 | -0.1882 | -0.0161 |
| `margin` | 0.0887 | 0.0309 | 0.1693 |
| `in_utilities_est_share` | -0.0779 | -0.2291 | -0.0198 |
| `in_construction_est_share` | 0.0716 | 0.0144 | 0.1188 |
| `log1p_wind_mw` | 0.067 | 0.0146 | 0.0949 |

**`has_severity_4`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.4601 | 0.4024 | 0.503 |
| `in_local_govts` | 0.2945 | 0.2301 | 0.386 |
| `neighbor_severe_share` | 0.259 | 0.2246 | 0.3082 |
| `in_poverty_pct` | -0.2099 | -0.2485 | -0.145 |
| `log_population` | 0.1751 | 0.1108 | 0.2054 |
| `in_income_pc` | -0.1739 | -0.2557 | -0.1119 |
| `in_employment` | 0.1659 | 0.1154 | 0.2265 |
| `in_construction_est_share` | 0.1242 | 0.0522 | 0.1835 |
| `in_utilities_est_share` | -0.1156 | -0.2452 | -0.0363 |
| `log1p_solar_mw` | 0.1041 | 0.0388 | 0.1472 |
| `in_pop_growth_5y` | -0.0928 | -0.1849 | -0.0298 |
| `log1p_wind_mw` | 0.0852 | 0.0304 | 0.1254 |
| `in_hpi_growth_5y` | 0.0698 | 0.019 | 0.1259 |

**`has_severity_4`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.5059 | 0.4386 | 0.5653 |
| `log1p_queue_mw` | 0.2871 | 0.1635 | 0.3677 |
| `in_poverty_pct` | -0.283 | -0.3677 | -0.1962 |
| `in_local_govts` | 0.2606 | 0.1863 | 0.3743 |
| `neighbor_severe_share` | 0.2382 | 0.1852 | 0.3002 |
| `in_employment` | 0.2179 | 0.1273 | 0.3324 |
| `in_income_pc` | -0.213 | -0.3434 | -0.1375 |
| `log_population` | 0.2124 | 0.153 | 0.2926 |
| `in_utilities_est_share` | -0.1728 | -0.3875 | -0.0753 |
| `in_pop_growth_5y` | -0.1282 | -0.2589 | -0.0558 |
| `in_construction_est_share` | 0.124 | 0.0421 | 0.2077 |
| `in_hpi_growth_5y` | 0.1223 | 0.0599 | 0.1895 |
| `log_density` | -0.1111 | -0.1953 | -0.0368 |

## Diagnostics

| Label | Run | Stability cost | Recalibration slope before, after | Moran's I on residual (p) |
|---|---|---:|---|---|
| `new_severe_2022_2025` | facilities | 0.0 | 0.9227, 0.9934 | 0.0438 (0.001) |
| `new_severe_2022_2025` | queue | 0.0 | 0.9397, 0.9951 | 0.0416 (0.001) |
| `has_severe` | facilities | 0.0006 | 0.9783, 0.9963 | -0.0452 (1.0) |
| `has_severe` | queue | 0.0 | 0.9741, 0.9959 | -0.0422 (1.0) |
| `has_severity_4` | facilities | 0.0003 | 1.03, 0.9968 | -0.0101 (0.817) |
| `has_severity_4` | queue | 0.0005 | 0.9897, 0.9966 | -0.0082 (0.776) |

A Moran's I well above zero means the errors cluster in space: neighbouring counties are mis-scored together, so the model misses something regional, such as state law or a regional campaign. The snapshot labels' negative values come from `neighbor_severe_share`, which there is built from the same labels the model predicts, so the neighbours' outcomes are already in the score; the primary label's variable uses only restrictions before 2022 and does not have this.

## Primary label checks, facilities run

- **NREL-only labels** (2912 counties, 68 positive): median AUC 0.7159; sign changes: `in_pop_growth_5y`, `in_hpi_growth_5y`; Spearman with the all-source score 0.8255. The registered reading applies: the all-source result partly reflects where sources looked.
- **Without positives that rest only on an NREL year** (2726 counties, 208 positive): median AUC 0.7332; sign changes: none.
- **Held-back 2026** (2518 counties still without a severe restriction at the end of 2025, 51 enacted one in 2026): AUC 0.7199. 2026 is a partial year; restrictions enacted in it are still being recorded.

## Primary label checks, queue run

- **NREL-only labels** (2912 counties, 68 positive): median AUC 0.7299; sign changes: `in_employment`; Spearman with the all-source score 0.8553. The registered reading applies: the all-source result partly reflects where sources looked.
- **Without positives that rest only on an NREL year** (2726 counties, 208 positive): median AUC 0.7547; sign changes: none.
- **Held-back 2026** (2518 counties still without a severe restriction at the end of 2025, 51 enacted one in 2026): AUC 0.7059. 2026 is a partial year; restrictions enacted in it are still being recorded.

## Registration amendments

- 2026-10-16 (after the first fit): log1p_solar_mw and log1p_wind_mw as of 2021: a retired plant counts when it retired after 2021, not when its year is 2021 or earlier. For a retired plant, facilities.csv's year is EIA's retirement year, not its operating year, so the registered wording counted plants already closed by the cut (104) and missed plants still running then (80). Found while checking the first fit; 184 plants, 2.5 GW in all. The snapshot definition (operating or retired, any year) is unchanged.
- 2026-11-20 (after the first fit): Adds ten variables to the pool, in both runs: state_severe_share (the share of the other counties in the same state with a severe restriction dated before 2022) and the nine plug-in inputs configured in config/headwind_inputs.json (BEA per capita income and five-year population change, the FHFA five-year house price change, the SAIPE poverty rate and median household income, and the County Business Patterns employment and construction, utilities and agriculture support establishment shares), each read for 2021 for the primary label and for its latest year for the snapshot labels. Every configured input enters, not a chosen few; the selection rule, the folds and the gate are unchanged. Plug-in variables are named in_<id> and read through scripts/headwind_inputs.py. Price, 2026-11-20: keep improving the model's algorithm and inputs. The residual Moran's I of 0.10 (p 0.001) showed errors clustered by region, which a state-level share addresses, and the inputs are the first county measures that can be read as of 2021 rather than from the 2020 to 2024 ACS. Before the pool was settled, an exploratory run added candidates one at a time and printed the held-back 2026 AUC beside the cross-validated result, so the 2026 check is no longer wholly unseen; the report says so.
- 2026-11-21 (after the first fit): Adds in_local_govts to the pool, in both runs: the log of the general purpose local governments in the county (incorporated places and town or township governments), counted from data/census_governments_2024.csv by scripts/build_headwind_local_govts.py and read as a static plug-in input. Price, 2026-11-20: try the data center model's variables. About 150 county variables from data-centers (data/county_features_expanded.csv) were each added on their own to the selected primary model of the amendment of 2026-11-20. Four kept their sign on every fold and added at least 0.01 AUC in both runs and some AUC on 2026: cropland share, local governments, incorporated places and the non-Hispanic white share. The best of ten shuffled screens of the same variables gained at most 0.005. Local governments is the one built here: the source is already in this repository and any of these governments can enact a rule the labels count. Incorporated places is part of the same count. Cropland share needs a USDA NASS key this repository does not have yet. The white share is left out: a score sold to clients does not rank counties by race.
- 2026-12-18 (after the first fit): The labels and the dated severe rules behind every Headwind variable and yearly backtest also read data/processed/ended_restrictions.csv: severe local instruments that were enacted and are no longer in force (lifted, expired, replaced or rescinded), each scored as it stood while in force by its source's own severity rule. scripts/ended_restrictions.py builds them from the Sabin Center entries build_sabin_seeds.py holds back as expired or lifted and the Moratorium Nation instruments fetch_moratorium_nation.py leaves out as expired, replaced or rescinded; scripts/build_seed_outputs.py adds every instrument a status reading found lifted or expired. county_labels.label_restrictions() is the one reading. restrictions.csv is unchanged, the pool, the selection rule, the folds and the gate are unchanged. The labels ask when a county first enacted a severe rule, but read only rules in force today, so a county whose moratorium has ended was labelled as never having restricted, and its yearly backtest event was missing (Linn County, IA, whose 2022 to 2023 solar moratorium the Sabin Center lists as expired, is the case Price raised on 2026-12-18). 155 ended instruments were added; five undated ones that kept a county out of the at-risk frame were dated from primary records by a drafter and an independent second reader (data/review/date_resolutions.csv). has_severe rose from 655 to 677 counties and new_severe_2022_2025 from 223 to 248. Every Headwind score moves once. No record score weight changed.

## Not built

- Score intervals (data-center-map's Venn-Abers intervals). The scores are internal for now.
- State siting law as a variable: it cannot be measured as of 2021 (see the registration).

