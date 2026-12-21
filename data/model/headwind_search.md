# Renewable Headwind Model: wide search over variables and combinations

Written by `scripts/headwind_search.py`. Do not edit by hand. Internal, staff only. Read `docs/headwind_model.md` first.

**What it tests.** Whether some combination of the county variables, searched widely, predicts which interconnection requests withdrew better than the request alone (year, size, technology, grid region), on later years the search never saw. Two searches: a sparse (lasso) logistic regression over the variables, their squares, every pair multiplied and each times each technology, and gradient-boosted trees over the variables. Each picks its settings and variables on earlier years only.

**The bar.** A search holds up only if it adds at least 0.01 AUC over the request-only model on average, adds something on every later period, and beats the same search run on shuffled county data in nearly all of 99 shuffles (p of 0.0125 or less: 0.05 divided by the 4 searches run). AUC is the chance that a withdrawn request, picked at random, scores above one that did not; 0.5 is a coin toss.

| Label | Search | Candidates | Gain by later period | Mean gain | Best shuffled gain (95th percentile) | p | Holds up |
|---|---|---:|---|---:|---:|---:|---|
| `withdrawn` | sparse logistic | 1071 | 2015 to 2016: 0.042; 2017 to 2019: 0.118 | 0.080 | 0.014 | 0.01 | yes |
| `withdrawn` | boosted trees | 42 | 2015 to 2016: -0.003; 2017 to 2019: -0.030 | -0.016 | -0.055 | 0.01 | no |
| `withdrawn_3y` | sparse logistic | 1071 | 2017 to 2018: -0.016; 2019 to 2022: 0.017 | 0.000 | 0.018 | 0.31 | no |
| `withdrawn_3y` | boosted trees | 42 | 2017 to 2018: -0.013; 2019 to 2022: 0.052 | 0.019 | -0.014 | 0.01 | no |

## Variables and combinations chosen in every later period, with the same sign

**`withdrawn`, sparse logistic** (holds up):

- the state's earlier requests: share withdrawn (smoothed) (more often withdrew)

**`withdrawn`, boosted trees** (does not hold up):

- share with a bachelor's degree
- log of county employment, the year before the request (County Business Patterns)
- presidential margin before the request (Democratic minus Republican)
- log of county median household income, the year before the request (SAIPE)
- cropland share of the county's land, from the latest Census of Agriculture published before the request year
- the county's earlier requests: share withdrawn (smoothed)
- the state's earlier requests: share withdrawn (smoothed)
- share of county establishments in agriculture support, the year before the request (County Business Patterns)
- population density (log)
- share of housing units built before 1960 (static; as transformed in the data-centers county feature table)
- neighbouring counties' earlier requests: share withdrawn (smoothed)
- county house price change over five years, as of the year before the request (FHFA)
- log of farm land and buildings value per acre (dollars, nominal), from the latest Census of Agriculture published before the request year
- a local rule on the technology with no year

**`withdrawn_3y`, sparse logistic** (does not hold up):

- none

**`withdrawn_3y`, boosted trees** (does not hold up):

- yearly heating degree days, 1991-2020 average (static; as transformed in the data-centers county feature table)
- log of the local governments in the county (incorporated places and town or township governments, 2024)
- average temperature, 1991-2020, F (static; as transformed in the data-centers county feature table)
- the county's earlier requests: how many (log)
- log of per capita personal income in the county, the year before the request (BEA)
- share of federal giving in gifts of $200 or less, 2019-2020 (static; as transformed in the data-centers county feature table)
- the county's earlier requests: share withdrawn (smoothed)
- share of housing units built before 1960 (static; as transformed in the data-centers county feature table)
- share of the county's local general-election contests with one candidate on the ballot, through the last election before the request ((L)SAGE)
- share of county establishments in construction, the year before the request (County Business Patterns)

## Limits

- Withdrawal is the outcome, and most withdrawals have market or grid reasons. A variable that holds up describes requests that withdrew, not opposition.
- Only two later periods per label are scored, so a gain that holds up rests on few periods.
- With 99 shuffles the smallest p possible is 0.01, so a pass means the real search beat every shuffle or all but one.
