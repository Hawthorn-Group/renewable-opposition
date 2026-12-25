# Renewable Headwind Model: project part

Written by `scripts/headwind_model.py` under `config/headwind_model_registration.json` (registered 2026-11-20). Do not edit by hand. Internal, staff only. Read `docs/headwind_model.md` first.

**What it measures.** Among interconnection requests for solar, wind and storage, how far the county's record before the request (its local rules, its neighbours' rules, its own earlier requests and its attributes) sets the requests that withdrew apart from the others, beyond what the request itself says (year, size, technology, grid region). A withdrawal is not opposition: most have market or grid reasons. Associations only, never cause.

**Promotion rule.** The calibration gate says PROMOTE, and the county variables add at least 0.01 AUC over the request-only model, both in cross-validation and out of time. AUC is the chance that a withdrawn request, picked at random, scores above one that did not withdraw; 0.5 is a coin toss.

## Label: withdrawn, among resolved requests made 2010 to 2019 (registered, primary)

**Verdict: PROMOTE.** Requests: 6742 (5576 withdrew, 1166 reached operation).

| Measure | Request only | Request and county | Gain |
|---|---:|---:|---:|
| Cross-validated AUC (median of 25 folds) | 0.626 | 0.658 (p10 0.640, p90 0.669) | 0.032 |
| State-grouped AUC (5 folds by state) | 0.501 | 0.573 | 0.072 |
| Out of time: fit 2010 to 2016 (3656 requests), score 2017 to 2019 (3086) | 0.531 | 0.541 | 0.010 |

Calibration gate on the recalibrated score: PROMOTE. Brier skill 0.075, ECE 0.007. Regularization C = 1.0.

County variables kept (each keeps its sign on all 25 folds; standardized coefficients, positive means more often withdrew):

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| the state's earlier requests: share withdrawn (smoothed) | 0.277 | 0.242 | 0.331 |
| median household income (log) | -0.190 | -0.241 | -0.111 |
| neighbouring counties' earlier requests: share withdrawn (smoothed) | 0.177 | 0.147 | 0.214 |
| share with a bachelor's degree | 0.129 | 0.078 | 0.168 |
| the county's earlier requests: share withdrawn (smoothed) | 0.100 | 0.069 | 0.142 |
| contested renewables projects in the county before the request (log) | -0.073 | -0.106 | -0.035 |
| a local rule on the technology with no year | 0.052 | 0.014 | 0.106 |
| the county's earlier requests: how many (log) | 0.051 | 0.017 | 0.086 |
| presidential margin before the request (Democratic minus Republican) | 0.048 | 0.006 | 0.077 |
| solar and wind MW already operating (log) | -0.045 | -0.086 | -0.015 |

Dropped for changing sign across folds: a severe local rule (severity 3 or 4) on the technology, dated before the request; siting standards (severity 1 or 2) on the technology, dated before the request; share of neighbouring counties with a dated severe rule; population density (log); data center opposition events in the county before the request (log).

| Local rule in the county before the request | Requests with it | Share withdrew, with it | Share without it |
|---|---:|---:|---:|
| a severe local rule (severity 3 or 4) on the technology, dated before the request | 130 | 0.846 | 0.827 |
| siting standards (severity 1 or 2) on the technology, dated before the request | 166 | 0.898 | 0.825 |
| a local rule on the technology with no year | 1098 | 0.871 | 0.819 |

Check on contested projects: the county part of this score, applied to 209 contested projects with a confirmed outcome (119 blocked), ranks blocked above advanced projects with AUC 0.503.

Plug-in inputs (config/headwind_inputs.json, every one configured, registered or not), each added on its own to the model selected from the core county variables without plug-ins (AUC 0.658 in cross-validation, 0.541 out of time; C = 1.0). An input counts only if it keeps its sign on all 25 folds and adds at least 0.01 AUC both ways.

| Input | Requests with a value | Coefficient (median) | Same sign on every fold | Cross-validated AUC gain | Out-of-time AUC gain |
|---|---:|---:|---|---:|---:|
| log of per capita personal income in the county, the year before the request (BEA) | 100% | 0.013 | no | -0.000 | -0.000 |
| county population change over the five years before the year preceding the request (BEA) | 100% | -0.042 | no | 0.000 | -0.000 |
| county house price change over five years, as of the year before the request (FHFA) | 94% | 0.059 | yes | -0.002 | 0.006 |
| county poverty rate, the year before the request (SAIPE) | 100% | -0.007 | no | -0.000 | -0.000 |
| log of county median household income, the year before the request (SAIPE) | 100% | 0.323 | yes | 0.001 | 0.003 |
| log of county employment, the year before the request (County Business Patterns) | 100% | -0.073 | yes | -0.003 | -0.001 |
| share of county establishments in construction, the year before the request (County Business Patterns) | 100% | -0.054 | yes | 0.001 | -0.000 |
| share of county establishments in utilities, the year before the request (County Business Patterns) | 100% | 0.020 | no | -0.001 | -0.001 |
| share of county establishments in agriculture support, the year before the request (County Business Patterns) | 100% | 0.107 | yes | 0.000 | -0.001 |
| log of the local governments in the county (incorporated places and town or township governments, 2024) | 100% | 0.046 | no | -0.001 | 0.000 |
| cropland share of the county's land, from the latest Census of Agriculture published before the request year | 100% | 0.011 | no | -0.003 | 0.000 |
| log of farm land and buildings value per acre (dollars, nominal), from the latest Census of Agriculture published before the request year | 100% | -0.159 | yes | -0.001 | 0.002 |
| log of contested solar, wind or storage projects on record in the county, dated by the end of the year before the request (this repository's own records) | 100% | 0.097 | yes | 0.000 | 0.000 |
| log of those contested projects whose record reports a lawsuit, a petition or referendum drive, or a protest or rally, by the end of the year before the request | 100% | 0.026 | no | -0.000 | -0.001 |
| log of named local opposition groups in the county known by the end of the year before the request (tier 1 of opposition_groups_county.csv) | 100% | 0.063 | yes | 0.000 | -0.000 |
| log of named local opposition groups in a bordering county known by the end of the year before the request (tier 3) | 100% | -0.035 | yes | 0.001 | -0.001 |
| average temperature, 1991-2020, F (static; as transformed in the data-centers county feature table) | 100% | -0.425 | yes | 0.013 | 0.009 |
| yearly heating degree days, 1991-2020 average (static; as transformed in the data-centers county feature table) | 100% | 0.378 | yes | 0.011 | 0.006 |
| share of housing units built before 1960 (static; as transformed in the data-centers county feature table) | 100% | 0.125 | yes | 0.001 | -0.001 |
| share of federal giving in gifts of $200 or less, 2019-2020 (static; as transformed in the data-centers county feature table) | 100% | 0.023 | no | 0.000 | -0.001 |
| single-family homes authorized per year per 1,000 residents, 2017-2021 (static; as transformed in the data-centers county feature table) | 98% | -0.157 | yes | 0.004 | 0.000 |
| housing units authorized per year per 1,000 residents, 2017-2021 (static; as transformed in the data-centers county feature table) | 98% | -0.175 | yes | 0.005 | -0.000 |
| share of the county's local general-election contests with one candidate on the ballot, through the last election before the request ((L)SAGE) | 26% | 0.219 | yes | 0.006 | -0.000 |
| share of the county governing body's general-election contests won by a new face, through the last election before the request ((L)SAGE) | 8% | -0.106 | yes | 0.000 | -0.005 |
| log of wind projects in the county that the news coded as opposed (protests, letters, courts or legislation), by the project's year, through the year before the request; the file ends in 2016 (Stokes et al., PNAS 2023) | 100% | -0.039 | no | -0.001 | -0.000 |
| share of the county's local government meetings on LocalView with a transcript, through the year before the request, where solar, wind or battery storage came up within a few sentences of a moratorium, ordinance, setback, permit or rezoning; blank under 20 meetings (LocalView) | 14% | -0.046 | no | -0.003 | 0.001 |
| log of solar, wind or storage plants in the county that Form EIA-860 reported as proposed and that were later canceled or dropped from the report without operating, counted by the year of that outcome, through the year before the request (EIA-860 annual files from 2011) | 90% | -0.059 | yes | -0.000 | -0.000 |

## Label: withdrawn within three years, requests made 2010 to 2022 in CAISO, ISO-NE, MISO and PJM (added after the first fit)

**Verdict: HOLD.** Requests: 9694 (4547 withdrew within three years, 5147 did not).

| Measure | Request only | Request and county | Gain |
|---|---:|---:|---:|
| Cross-validated AUC (median of 25 folds) | 0.670 | 0.677 (p10 0.665, p90 0.689) | 0.007 |
| State-grouped AUC (5 folds by state) | 0.647 | 0.654 | 0.006 |
| Out of time: fit 2010 to 2018 (4069 requests), score 2019 to 2022 (5625) | 0.547 | 0.557 | 0.010 |

Calibration gate on the recalibrated score: PROMOTE. Brier skill 0.087, ECE 0.030. Regularization C = 0.01.

County variables kept (each keeps its sign on all 25 folds; standardized coefficients, positive means more often withdrew within three years):

| Variable | Coefficient | Fold min | Fold max |
|---|---:|---:|---:|
| the county's earlier requests: how many (log) | 0.131 | 0.096 | 0.159 |
| presidential margin before the request (Democratic minus Republican) | 0.127 | 0.107 | 0.147 |
| median household income (log) | -0.101 | -0.116 | -0.077 |
| solar and wind MW already operating (log) | -0.098 | -0.118 | -0.068 |
| siting standards (severity 1 or 2) on the technology, dated before the request | -0.070 | -0.088 | -0.052 |
| the state's earlier requests: share withdrawn (smoothed) | 0.028 | 0.012 | 0.050 |

Dropped for changing sign across folds: a severe local rule (severity 3 or 4) on the technology, dated before the request; a local rule on the technology with no year; share of neighbouring counties with a dated severe rule; the county's earlier requests: share withdrawn (smoothed); population density (log); share with a bachelor's degree; contested renewables projects in the county before the request (log); data center opposition events in the county before the request (log); neighbouring counties' earlier requests: share withdrawn (smoothed).

| Local rule in the county before the request | Requests with it | Share withdrew within three years, with it | Share without it |
|---|---:|---:|---:|
| a severe local rule (severity 3 or 4) on the technology, dated before the request | 264 | 0.428 | 0.470 |
| siting standards (severity 1 or 2) on the technology, dated before the request | 483 | 0.335 | 0.476 |
| a local rule on the technology with no year | 1811 | 0.442 | 0.475 |

Check on contested projects: the county part of this score, applied to 209 contested projects with a confirmed outcome (119 blocked), ranks blocked above advanced projects with AUC 0.477.

Plug-in inputs (config/headwind_inputs.json, every one configured, registered or not), each added on its own to the model selected from the core county variables without plug-ins (AUC 0.677 in cross-validation, 0.557 out of time; C = 0.01). An input counts only if it keeps its sign on all 25 folds and adds at least 0.01 AUC both ways.

| Input | Requests with a value | Coefficient (median) | Same sign on every fold | Cross-validated AUC gain | Out-of-time AUC gain |
|---|---:|---:|---|---:|---:|
| log of per capita personal income in the county, the year before the request (BEA) | 100% | -0.029 | no | -0.001 | -0.001 |
| county population change over the five years before the year preceding the request (BEA) | 100% | 0.031 | yes | -0.001 | -0.006 |
| county house price change over five years, as of the year before the request (FHFA) | 98% | 0.009 | no | 0.000 | 0.000 |
| county poverty rate, the year before the request (SAIPE) | 100% | 0.187 | yes | 0.003 | 0.002 |
| log of county median household income, the year before the request (SAIPE) | 100% | -0.127 | yes | -0.000 | -0.000 |
| log of county employment, the year before the request (County Business Patterns) | 100% | 0.023 | no | -0.001 | 0.001 |
| share of county establishments in construction, the year before the request (County Business Patterns) | 100% | -0.010 | no | -0.000 | -0.000 |
| share of county establishments in utilities, the year before the request (County Business Patterns) | 100% | 0.031 | yes | 0.000 | -0.000 |
| share of county establishments in agriculture support, the year before the request (County Business Patterns) | 100% | 0.108 | yes | 0.003 | 0.006 |
| log of the local governments in the county (incorporated places and town or township governments, 2024) | 100% | -0.054 | yes | -0.001 | -0.000 |
| cropland share of the county's land, from the latest Census of Agriculture published before the request year | 100% | -0.165 | yes | 0.002 | 0.013 |
| log of farm land and buildings value per acre (dollars, nominal), from the latest Census of Agriculture published before the request year | 100% | -0.097 | yes | 0.001 | 0.002 |
| log of contested solar, wind or storage projects on record in the county, dated by the end of the year before the request (this repository's own records) | 100% | 0.005 | no | -0.000 | 0.000 |
| log of those contested projects whose record reports a lawsuit, a petition or referendum drive, or a protest or rally, by the end of the year before the request | 100% | 0.013 | no | -0.000 | -0.000 |
| log of named local opposition groups in the county known by the end of the year before the request (tier 1 of opposition_groups_county.csv) | 100% | 0.011 | no | -0.001 | 0.001 |
| log of named local opposition groups in a bordering county known by the end of the year before the request (tier 3) | 100% | 0.022 | no | -0.000 | -0.005 |
| average temperature, 1991-2020, F (static; as transformed in the data-centers county feature table) | 100% | 0.182 | yes | -0.000 | 0.012 |
| yearly heating degree days, 1991-2020 average (static; as transformed in the data-centers county feature table) | 100% | -0.197 | yes | -0.001 | 0.013 |
| share of housing units built before 1960 (static; as transformed in the data-centers county feature table) | 100% | -0.153 | yes | 0.000 | 0.010 |
| share of federal giving in gifts of $200 or less, 2019-2020 (static; as transformed in the data-centers county feature table) | 100% | -0.042 | yes | 0.001 | 0.001 |
| single-family homes authorized per year per 1,000 residents, 2017-2021 (static; as transformed in the data-centers county feature table) | 99% | 0.080 | yes | 0.000 | 0.004 |
| housing units authorized per year per 1,000 residents, 2017-2021 (static; as transformed in the data-centers county feature table) | 99% | 0.085 | yes | 0.001 | 0.004 |
| share of the county's local general-election contests with one candidate on the ballot, through the last election before the request ((L)SAGE) | 34% | -0.114 | yes | 0.002 | 0.017 |
| share of the county governing body's general-election contests won by a new face, through the last election before the request ((L)SAGE) | 16% | 0.065 | yes | 0.000 | 0.008 |
| log of wind projects in the county that the news coded as opposed (protests, letters, courts or legislation), by the project's year, through the year before the request; the file ends in 2016 (Stokes et al., PNAS 2023) | 100% | -0.001 | no | -0.000 | -0.000 |
| share of the county's local government meetings on LocalView with a transcript, through the year before the request, where solar, wind or battery storage came up within a few sentences of a moratorium, ordinance, setback, permit or rezoning; blank under 20 meetings (LocalView) | 20% | 0.009 | no | -0.001 | -0.001 |
| log of solar, wind or storage plants in the county that Form EIA-860 reported as proposed and that were later canceled or dropped from the report without operating, counted by the year of that outcome, through the year before the request (EIA-860 annual files from 2011) | 93% | 0.008 | no | -0.000 | -0.001 |

## Limits

- Withdrawal is the outcome, and most withdrawals have market or grid reasons. The model cannot separate a withdrawal forced by local opposition from one forced by an interconnection cost.
- A county's record is only as complete as its examination: most counties have not been examined, so "no rule before the request" can mean no source looked.
- Many local rules have no year and cannot be placed before or after a request; they are flagged, not counted.
- The census covariates are 2020 to 2024 values for requests made 2010 to 2022; the election margin is the one before each request.
- The registered label leaves out requests still active, so it leans toward requests that resolved quickly. The three-year label keeps them, but only in the four regions that date their withdrawals.
