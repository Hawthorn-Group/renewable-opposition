# Headwind wide screen (model program, stage three)

Built by `scripts/headwind_screen.py` on 2026-12-15. Internal. Table: `dc_county_features` (pricephillips/data-centers, data/county_features_expanded.csv and its catalog (a local checkout beside this repository; never copied here)), 442 columns: 316 screened, 96 left out by rule, 28 dropped for missing values.

Each variable is added on its own to the registered pool and fit, like the pool alone, on county-years before each test year (2022, 2023, 2024, 2025), then scored on that year's first severe restrictions. The values are measured once (mostly recently) and stand in for every year, as the pool's ACS attributes do, so a variable shaped by the restrictions themselves can look better than it is. The full promotion rule and the confirmation year guard against that.

Shortlist rule: median AUC gain at least 0.005, a gain above zero in at least 3 test years, one coefficient sign in every year; at most 25 go on to the full rule.

## Would more variables rank better?

AUC of the pool's model with each set of variables. The confirmation year (2026) is the next year after the last test year, partly observed so far; no step of this screen looked at it.

| Variables | Count | 2022 | 2023 | 2024 | 2025 | Median | Confirmation year |
|---|---:|---:|---:|---:|---:|---:|---:|
| pool alone | 20 | 0.7606 | 0.7109 | 0.7324 | 0.7356 | 0.734 | 0.7486 |
| pool + shortlist | 26 | 0.7834 | 0.7332 | 0.7625 | 0.7495 | 0.756 | 0.7345 |
| pool + every eligible variable (L2) | 336 | 0.7354 | 0.7344 | 0.7109 | 0.5994 | 0.7226 | 0.6648 |
| pool + every eligible variable (L1) | 336 (16 kept) | 0.7654 | 0.7315 | 0.7416 | 0.7054 | 0.7365 | 0.727 |

## The full promotion rule on the shortlist

| Candidate | Label | Years with gain | Median AUC gain | Best control gain | Sign stable | Pool signs lost | Promote |
|---|---|---:|---:|---:|---|---|---|
| noaa_temp_mean_f | average temperature, 1991-2020, F | 2 | 0.0082 | 0.0018 | yes | none | no |
| noaa_heating_dd | yearly heating degree days, 1991-2020 average | 2 | 0.0074 | 0.0019 | yes | in_ag_support_est_share | no |
| plg_acsm_built_pre1960 | share of housing units built before 1960 | 2 | 0.0071 | 0.0005 | yes | in_ag_support_est_share, in_pop_growth_5y | no |
| plg_fec_small_share | share of federal giving in gifts of $200 or less, 2019-2020 | 1 | 0.0058 | 0.0007 | yes | none | no |
| bps_sf_units_per_1k | single-family homes authorized per year per 1,000 residents, 2017-2021 | 1 | 0.0053 | 0.0002 | yes | margin | no |
| bps_units_per_1k | housing units authorized per year per 1,000 residents, 2017-2021 | 1 | 0.005 | 0.0011 | yes | margin | no |

Passed the full rule: none.

## Top of the screen

The 30 variables with the largest median gain on their own.

| Variable | Label | Gain by test year | Median | Sign stable |
|---|---|---|---:|---|
| noaa_temp_mean_f | average temperature, 1991-2020, F | 0.0011, 0.0055, 0.0136, 0.0108 | 0.0082 | yes |
| noaa_heating_dd | yearly heating degree days, 1991-2020 average | 0.0015, 0.0031, 0.0117, 0.0118 | 0.0074 | yes |
| plg_acsm_built_pre1960 | share of housing units built before 1960 | 0.0039, 0.0185, 0.0103, -0.0074 | 0.0071 | yes |
| plg_fec_small_share | share of federal giving in gifts of $200 or less, 2019-2020 | 0.0064, 0.0052, 0.012, -0.0015 | 0.0058 | yes |
| bps_sf_units_per_1k | single-family homes authorized per year per 1,000 residents, 2017-2021 | 0.0097, -0.0021, 0.0008, 0.0106 | 0.0053 | yes |
| bps_units_per_1k | housing units authorized per year per 1,000 residents, 2017-2021 | 0.0077, -0.0028, 0.0022, 0.0121 | 0.005 | yes |
| plg_cropland_share | cropland, share of county land | 0.0079, 0.006, 0.0038, 0.0032 | 0.0049 | yes |
| plg_fd_departments | registered fire departments | 0.009, 0.0037, -0.0011, 0.0057 | 0.0047 | yes |
| plg_lgf_sewerage_pc | sewer and wastewater spending per resident | 0.0065, 0.0039, -0.0047, 0.0056 | 0.0047 | yes |
| plg_acsm_built_1980_99 | share of housing units built 1980 to 1999 | -0.0027, 0.008, 0.0082, 0.0003 | 0.0042 | yes |
| plg_ers_low_education | low postsecondary education (USDA typology), 0/1 | 0.0048, -0.0047, 0.008, 0.0036 | 0.0042 | yes |
| plg_nri_resilience_score | community resilience score, national percentile (0 to 100) | 0.0039, 0.0053, -0.0085, 0.0037 | 0.0038 | yes |
| plg_qcew_agriculture_estabs | private agriculture, forestry, fishing and hunting establishments | 0.0021, 0.0044, 0.003, 0.0042 | 0.0036 | yes |
| noaa_july_tmax_f | average daily high in July, 1991-2020, F | -0.0026, 0.0033, 0.0036, 0.0069 | 0.0034 | yes |
| plg_svi_socioeconomic | social vulnerability, socioeconomic status percentile rank | 0.0059, 0.0034, 0.0033, -0.0049 | 0.0033 | yes |
| plg_nri_heat_wave_damage_score | expected yearly damage from heat wave, national percentile (0 to 100) | 0.0046, 0.0005, 0.0017, 0.0044 | 0.0031 | yes |
| plg_acs_poverty_share | share of residents below the poverty line | 0.0034, 0.0031, 0.0029, -0.0059 | 0.003 | yes |
| plg_fd_firefighters_per_10k | active firefighters per 10,000 residents | 0.0015, 0.0037, -0.0009, 0.0058 | 0.0026 | yes |
| plg_ers_mining_dependent | mining-dependent economy (USDA typology), 0/1 | 0.005, 0.002, 0.0027, -0.0184 | 0.0024 | yes |
| oz_rural_tracts | rural census tracts designated Opportunity Zones, 2018 | 0.0029, 0.0044, -0.0005, 0.0019 | 0.0024 | yes |
| plg_acsm_units_mobile | share of housing units that are mobile homes | 0.0025, 0.0066, -0.0061, 0.0021 | 0.0023 | yes |
| plg_pres_dem_share_chg_2012_2016 | change in Democratic share of the two-party vote, 2012 to 2016 | 0.0033, 0.0013, 0.0059, -0.0061 | 0.0023 | yes |
| plg_nri_winter_weather_damage_score | expected yearly damage from winter weather, national percentile (0 to 100) | 0.0076, 0.0018, -0.0005, 0.0028 | 0.0023 | yes |
| plg_cbp_manufacturing_share | manufacturing share of business establishments | 0.0033, 0.0024, 0.0019, -0.0036 | 0.0022 | yes |
| st_union_represented_pct | workers a union contract covers, share of the state's wage and salary workers, 2024 | 0.0047, -0.0066, 0.0024, 0.0019 | 0.0022 | yes |
| plg_cbp_mining_share | mining, oil and gas share of business establishments | 0.0092, -0.0039, 0.008, -0.0196 | 0.0021 | yes |
| plg_acs_long_commute_share | share of commuters travelling 45 minutes or more | 0.0024, 0.0072, 0.0015, -0.0034 | 0.0019 | yes |
| plg_acsm_ind_professional | share of employed residents working in professional, scientific, management and administrative services | 0.0023, -0.0061, 0.0028, 0.0013 | 0.0018 | yes |
| plg_farmland_share | land in farms, share of county land | 0.0046, 0.0039, -0.0005, -0.0002 | 0.0018 | yes |
| plg_acs_median_year_built | median year homes were built | -0.005, 0.0099, 0.0079, -0.0076 | 0.0015 | yes |

## Left out by rule

- data center only (data center counts, projects, bills and labels): 62 (has_enacted_restrictive, has_enacted_moratorium, in_conversion_frame, window_defined, first_enacted_date, has_enacted_restrictive_county, existing_dc_count, n_projects_tracked, state_legislation_events, dc_per_100k, dc_per_1k_sqmi, dc_sqft_total, ...)
- already in the pool, or counted later than the test years (plants built since): 11 (margin_2024, median_hh_income, pop_density_sqmi, pct_bachelors_plus, population, usgs_solar_facilities, usgs_solar_area_m2, usgs_solar_capacity_mw_ac, usgs_wind_turbines, usgs_wind_capacity_kw, usgs_wind_tip_height_m)
- policy: a client score does not rank counties by race or ethnicity: 5 (plg_acsm_lang_spanish, plg_acs_nh_white_share, plg_acs_nh_black_share, plg_acs_hispanic_share, plg_svi_minority)
- outcome: the renewables restrictions or contests themselves, or projects cancelled: 18 (nrel_wind_rule_groups, nrel_solar_rule_groups, nrel_energy_sound_limit, nrel_wind_ban, plg_pwrcan_all, plg_pwrcan_fossil, plg_pwrcan_wind, plg_pwrcan_solar, plg_pwrcan_storage, plg_pwrcan_mw, plg_renhist_restrictions, plg_renhist_moratoria_bans, ...)
- dropped: values for 2339 of 2925 counties: 1 (bps_multi5_share)
- dropped: values for 2001 of 2925 counties: 2 (plg_gen_fossil_share, plg_gen_renewable_share)
- dropped: values for 2218 of 2925 counties: 1 (plg_nri_hurricane_damage_score)
- dropped: values for 2463 of 2925 counties: 1 (plg_hpi_change_5y)
- dropped: values for 1727 of 2925 counties: 2 (plg_qcew_datacenter_share, plg_qcew_datacenter_lq)
- dropped: values for 1562 of 2925 counties: 2 (plg_qcew_utilities_share, plg_qcew_utilities_lq)
- dropped: values for 2558 of 2925 counties: 2 (plg_qcew_construction_share, plg_qcew_construction_lq)
- dropped: values for 2564 of 2925 counties: 2 (plg_qcew_manufacturing_share, plg_qcew_manufacturing_lq)
- dropped: values for 1475 of 2925 counties: 2 (plg_qcew_agriculture_share, plg_qcew_agriculture_lq)
- dropped: values for 1559 of 2925 counties: 2 (plg_qcew_mining_share, plg_qcew_mining_lq)
- dropped: values for 2184 of 2925 counties: 2 (plg_qcew_information_share, plg_qcew_information_lq)
- dropped: values for 1974 of 2925 counties: 2 (plg_qcew_professional_share, plg_qcew_professional_lq)
- dropped: values for 1691 of 2925 counties: 2 (plg_qcew_health_share, plg_qcew_health_lq)
- dropped: values for 2088 of 2925 counties: 2 (plg_qcew_hospitality_share, plg_qcew_hospitality_lq)
- dropped: values for 1929 of 2925 counties: 2 (plg_qcew_transport_share, plg_qcew_transport_lq)
- dropped: values for 2631 of 2925 counties: 1 (st_county_zoning_everywhere)
