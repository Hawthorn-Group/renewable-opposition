# Renewable Headwind Model: county part

Written by `scripts/county_restriction_model.py` under `config/county_model_registration.json` (registered 2026-10-16). Do not edit by hand.

**What the scores are.** A resemblance to counties that enacted a severe restriction on renewable energy (severity 3 or 4), from county attributes. Not a probability that a county will restrict, and not a cause. Internal: no page, county report or headline figure reads them.

**The main threat.** Most counties have never been examined, so a county without a recorded restriction may simply be one no source looked at. The NREL-only refit below is the check on that.

## Results

| Label | Run | Counties | Positives | Selected variables | C | Median AUC (p10 to p90) | State-grouped AUC | Brier skill | ECE | Gate |
|---|---|---:|---:|---|---:|---|---:|---:|---:|---|
| `new_severe_2022_2025` | facilities | 2779 | 231 | `log_population`, `log_density`, `log1p_wind_mw`, `neighbor_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_utilities_est_share`, `in_ag_support_est_share`, `in_local_govts` | 1.0 | 0.7318 (0.6769 to 0.7762) | 0.721 | 0.0449 | 0.0059 | HOLD: NO_SKILL: Brier skill 0.045 < 0.05 |
| `new_severe_2022_2025` | queue | 2779 | 231 | `log_population`, `neighbor_severe_share`, `log1p_queue_mw`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_utilities_est_share`, `in_local_govts` | 1.0 | 0.7408 (0.6831 to 0.7853) | 0.7304 | 0.0526 | 0.0064 | PROMOTE |
| `has_severe` | facilities | 3144 | 656 | `log_population`, `log_density`, `log1p_solar_mw`, `log1p_wind_mw`, `neighbor_severe_share`, `state_severe_share`, `in_income_pc`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_local_govts` | 0.3 | 0.8029 (0.7831 to 0.8126) | 0.7975 | 0.227 | 0.0104 | PROMOTE |
| `has_severe` | queue | 3144 | 656 | `log_population`, `log_density`, `log_income`, `margin`, `neighbor_severe_share`, `log1p_queue_mw`, `state_severe_share`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_construction_est_share`, `in_ag_support_est_share`, `in_local_govts` | 0.1 | 0.8084 (0.7815 to 0.8144) | 0.7999 | 0.2304 | 0.0127 | PROMOTE |
| `has_severity_4` | facilities | 3144 | 396 | `log_population`, `log_density`, `log1p_wind_mw`, `neighbor_severe_share`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_poverty_pct`, `in_local_govts` | 1.0 | 0.8031 (0.781 to 0.8294) | 0.7984 | 0.1995 | 0.01 | PROMOTE |
| `has_severity_4` | queue | 3144 | 396 | `log_population`, `neighbor_severe_share`, `log1p_queue_mw`, `state_severe_share`, `in_income_pc`, `in_pop_growth_5y`, `in_hpi_growth_5y`, `in_poverty_pct`, `in_employment`, `in_construction_est_share`, `in_utilities_est_share`, `in_local_govts` | 0.03 | 0.8104 (0.783 to 0.8353) | 0.8033 | 0.2088 | 0.0057 | PROMOTE |

## Coefficients (standardized variables)

Full-sample fit, with the range over the 25 cross-validation folds. Every selected variable keeps its sign in all 25 by construction.

**`new_severe_2022_2025`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `in_poverty_pct` | -0.7476 | -0.9073 | -0.574 |
| `log_population` | 0.3733 | 0.2107 | 0.5883 |
| `in_local_govts` | 0.358 | 0.3008 | 0.4031 |
| `in_pop_growth_5y` | -0.3017 | -0.3939 | -0.1756 |
| `in_income_pc` | -0.234 | -0.3209 | -0.12 |
| `neighbor_severe_share` | 0.2044 | 0.1416 | 0.2511 |
| `log_density` | -0.1986 | -0.3519 | -0.0899 |
| `in_hpi_growth_5y` | 0.1886 | 0.1278 | 0.2615 |
| `log1p_wind_mw` | 0.1234 | 0.077 | 0.1753 |
| `in_utilities_est_share` | -0.1202 | -0.3119 | -0.0529 |
| `in_ag_support_est_share` | -0.0476 | -0.1409 | -0.0032 |

**`new_severe_2022_2025`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `in_poverty_pct` | -0.7425 | -0.8888 | -0.5714 |
| `in_local_govts` | 0.3449 | 0.2807 | 0.3957 |
| `log1p_queue_mw` | 0.3405 | 0.2727 | 0.496 |
| `in_pop_growth_5y` | -0.2873 | -0.3814 | -0.1644 |
| `in_income_pc` | -0.2166 | -0.2899 | -0.1045 |
| `in_hpi_growth_5y` | 0.1988 | 0.1294 | 0.2709 |
| `neighbor_severe_share` | 0.1908 | 0.1236 | 0.2368 |
| `log_population` | 0.1346 | 0.0349 | 0.2299 |
| `in_utilities_est_share` | -0.1293 | -0.3209 | -0.0508 |

**`has_severe`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.5743 | 0.5303 | 0.6352 |
| `log_population` | 0.5082 | 0.4055 | 0.5867 |
| `neighbor_severe_share` | 0.3982 | 0.3531 | 0.4476 |
| `in_poverty_pct` | -0.325 | -0.4129 | -0.2314 |
| `log_density` | -0.2992 | -0.3786 | -0.1952 |
| `in_local_govts` | 0.1952 | 0.1295 | 0.2645 |
| `in_income_pc` | -0.1099 | -0.168 | -0.0482 |
| `log1p_wind_mw` | 0.097 | 0.0381 | 0.1434 |
| `in_hpi_growth_5y` | 0.0696 | 0.0056 | 0.1194 |
| `log1p_solar_mw` | 0.0615 | 0.0074 | 0.1213 |

**`has_severe`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.5586 | 0.5107 | 0.6195 |
| `neighbor_severe_share` | 0.3876 | 0.3479 | 0.4354 |
| `log_population` | 0.3548 | 0.2713 | 0.4316 |
| `in_poverty_pct` | -0.3468 | -0.4101 | -0.213 |
| `log1p_queue_mw` | 0.2829 | 0.2103 | 0.3417 |
| `log_density` | -0.1957 | -0.275 | -0.0965 |
| `in_local_govts` | 0.1869 | 0.1198 | 0.2498 |
| `log_income` | -0.1408 | -0.1876 | -0.0714 |
| `in_hpi_growth_5y` | 0.0952 | 0.0403 | 0.1495 |
| `in_ag_support_est_share` | -0.0869 | -0.1413 | -0.0169 |
| `margin` | 0.0737 | 0.0162 | 0.1109 |
| `in_construction_est_share` | 0.0701 | 0.0117 | 0.1472 |

**`has_severity_4`, facilities run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `log_population` | 0.6015 | 0.4386 | 0.6864 |
| `state_severe_share` | 0.4775 | 0.4122 | 0.5609 |
| `neighbor_severe_share` | 0.4032 | 0.3198 | 0.4894 |
| `in_poverty_pct` | -0.3586 | -0.4368 | -0.2633 |
| `in_income_pc` | -0.2754 | -0.363 | -0.2061 |
| `log_density` | -0.2423 | -0.3795 | -0.1123 |
| `in_local_govts` | 0.2094 | 0.1173 | 0.2894 |
| `in_pop_growth_5y` | -0.0971 | -0.1606 | -0.0024 |
| `log1p_wind_mw` | 0.0801 | 0.0287 | 0.1364 |

**`has_severity_4`, queue run**

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| `state_severe_share` | 0.4287 | 0.3751 | 0.4846 |
| `neighbor_severe_share` | 0.3781 | 0.3122 | 0.4439 |
| `log1p_queue_mw` | 0.3331 | 0.2663 | 0.3691 |
| `in_local_govts` | 0.2172 | 0.1498 | 0.2784 |
| `in_poverty_pct` | -0.2108 | -0.276 | -0.1346 |
| `log_population` | 0.1748 | 0.1408 | 0.2195 |
| `in_income_pc` | -0.1365 | -0.1728 | -0.0818 |
| `in_employment` | 0.1331 | 0.1119 | 0.1622 |
| `in_construction_est_share` | 0.1011 | 0.019 | 0.1688 |
| `in_pop_growth_5y` | -0.1006 | -0.1365 | -0.0309 |
| `in_hpi_growth_5y` | 0.0794 | 0.0276 | 0.1242 |
| `in_utilities_est_share` | -0.06 | -0.1453 | -0.01 |

## Diagnostics

| Label | Run | Stability cost | Recalibration slope before, after | Moran's I on residual (p) |
|---|---|---:|---|---|
| `new_severe_2022_2025` | facilities | 0.0 | 0.9226, 0.9846 | 0.0674 (0.001) |
| `new_severe_2022_2025` | queue | 0.0013 | 0.9328, 0.9882 | 0.0647 (0.001) |
| `has_severe` | facilities | 0.0 | 0.9873, 0.9974 | -0.0515 (1.0) |
| `has_severe` | queue | 0.0 | 0.9983, 0.9975 | -0.0523 (1.0) |
| `has_severity_4` | facilities | 0.0 | 0.9813, 0.9958 | 0.0011 (0.436) |
| `has_severity_4` | queue | 0.0 | 1.0458, 0.9962 | -0.0035 (0.617) |

A Moran's I well above zero means the errors cluster in space: neighbouring counties are mis-scored together, so the model misses something regional, such as state law or a regional campaign. The snapshot labels' negative values come from `neighbor_severe_share`, which there is built from the same labels the model predicts, so the neighbours' outcomes are already in the score; the primary label's variable uses only restrictions before 2022 and does not have this.

## Primary label checks, facilities run

- **NREL-only labels** (2920 counties, 65 positive): median AUC 0.7187; sign changes: `in_hpi_growth_5y`, `in_ag_support_est_share`; Spearman with the all-source score 0.8298. The registered reading applies: the all-source result partly reflects where sources looked.
- **Without positives that rest only on an NREL year** (2737 counties, 189 positive): median AUC 0.7253; sign changes: none.
- **Held-back 2026** (2548 counties still without a severe restriction at the end of 2025, 60 enacted one in 2026): AUC 0.734. 2026 is a partial year; restrictions enacted in it are still being recorded.

## Primary label checks, queue run

- **NREL-only labels** (2920 counties, 65 positive): median AUC 0.7365; sign changes: `log_population`, `in_hpi_growth_5y`; Spearman with the all-source score 0.8471. The registered reading applies: the all-source result partly reflects where sources looked.
- **Without positives that rest only on an NREL year** (2737 counties, 189 positive): median AUC 0.7479; sign changes: none.
- **Held-back 2026** (2548 counties still without a severe restriction at the end of 2025, 60 enacted one in 2026): AUC 0.7205. 2026 is a partial year; restrictions enacted in it are still being recorded.

## Registration amendments

- 2026-10-16 (after the first fit): log1p_solar_mw and log1p_wind_mw as of 2021: a retired plant counts when it retired after 2021, not when its year is 2021 or earlier. For a retired plant, facilities.csv's year is EIA's retirement year, not its operating year, so the registered wording counted plants already closed by the cut (104) and missed plants still running then (80). Found while checking the first fit; 184 plants, 2.5 GW in all. The snapshot definition (operating or retired, any year) is unchanged.
- 2026-11-20 (after the first fit): Adds ten variables to the pool, in both runs: state_severe_share (the share of the other counties in the same state with a severe restriction dated before 2022) and the nine plug-in inputs configured in config/headwind_inputs.json (BEA per capita income and five-year population change, the FHFA five-year house price change, the SAIPE poverty rate and median household income, and the County Business Patterns employment and construction, utilities and agriculture support establishment shares), each read for 2021 for the primary label and for its latest year for the snapshot labels. Every configured input enters, not a chosen few; the selection rule, the folds and the gate are unchanged. Plug-in variables are named in_<id> and read through scripts/headwind_inputs.py. Price, 2026-11-20: keep improving the model's algorithm and inputs. The residual Moran's I of 0.10 (p 0.001) showed errors clustered by region, which a state-level share addresses, and the inputs are the first county measures that can be read as of 2021 rather than from the 2020 to 2024 ACS. Before the pool was settled, an exploratory run added candidates one at a time and printed the held-back 2026 AUC beside the cross-validated result, so the 2026 check is no longer wholly unseen; the report says so.
- 2026-11-21 (after the first fit): Adds in_local_govts to the pool, in both runs: the log of the general purpose local governments in the county (incorporated places and town or township governments), counted from data/census_governments_2024.csv by scripts/build_headwind_local_govts.py and read as a static plug-in input. Price, 2026-11-20: try the data center model's variables. About 150 county variables from data-centers (data/county_features_expanded.csv) were each added on their own to the selected primary model of the amendment of 2026-11-20. Four kept their sign on every fold and added at least 0.01 AUC in both runs and some AUC on 2026: cropland share, local governments, incorporated places and the non-Hispanic white share. The best of ten shuffled screens of the same variables gained at most 0.005. Local governments is the one built here: the source is already in this repository and any of these governments can enact a rule the labels count. Incorporated places is part of the same count. Cropland share needs a USDA NASS key this repository does not have yet. The white share is left out: a score sold to clients does not rank counties by race.
- 2026-12-18 (after the first fit): The labels and the dated severe rules behind every Headwind variable and yearly backtest also read data/processed/ended_restrictions.csv: severe local instruments that were enacted and are no longer in force (lifted, expired, replaced or rescinded), each scored as it stood while in force by its source's own severity rule. scripts/ended_restrictions.py builds them from the Sabin Center entries build_sabin_seeds.py holds back as expired or lifted and the Moratorium Nation instruments fetch_moratorium_nation.py leaves out as expired, replaced or rescinded; scripts/build_seed_outputs.py adds every instrument a status reading found lifted or expired. county_labels.label_restrictions() is the one reading. restrictions.csv is unchanged, the pool, the selection rule, the folds and the gate are unchanged. The labels ask when a county first enacted a severe rule, but read only rules in force today, so a county whose moratorium has ended was labelled as never having restricted, and its yearly backtest event was missing (Linn County, IA, whose 2022 to 2023 solar moratorium the Sabin Center lists as expired, is the case Price raised on 2026-12-18). 155 ended instruments were added; five undated ones that kept a county out of the at-risk frame were dated from primary records by a drafter and an independent second reader (data/review/date_resolutions.csv). has_severe rose from 655 to 677 counties and new_severe_2022_2025 from 223 to 248. Every Headwind score moves once. No record score weight changed.

## Not built

- Score intervals (data-center-map's Venn-Abers intervals). The scores are internal for now.
- State siting law as a variable: it cannot be measured as of 2021 (see the registration).

