# Renewable Headwind Model: wide search over variables and combinations

Written by `scripts/headwind_search.py`. Do not edit by hand. Internal, staff only. Read `docs/headwind_model.md` first.

**What it tests.** Whether some combination of the county variables, searched widely, predicts which interconnection requests withdrew better than the request alone (year, size, technology, grid region), on later years the search never saw. Two searches: a sparse (lasso) logistic regression over the variables, their squares, every pair multiplied and each times each technology, and gradient-boosted trees over the variables. Each picks its settings and variables on earlier years only.

**The bar.** A search holds up only if it adds at least 0.01 AUC over the request-only model on average, adds something on every later period, and beats the same search run on shuffled county data in nearly all of 99 shuffles (p of 0.0125 or less: 0.05 divided by the 4 searches run). AUC is the chance that a withdrawn request, picked at random, scores above one that did not; 0.5 is a coin toss.

| Label | Search | Candidates | Gain by later period | Mean gain | Best shuffled gain (95th percentile) | p | Holds up |
|---|---|---:|---|---:|---:|---:|---|
| `withdrawn` | sparse logistic | 1071 | 2015 to 2016: 0.041; 2017 to 2019: 0.090 | 0.066 | 0.014 | 0.01 | yes |
| `withdrawn` | boosted trees | 42 | 2015 to 2016: 0.002; 2017 to 2019: -0.029 | -0.014 | -0.057 | 0.01 | no |
| `withdrawn_3y` | sparse logistic | 1071 | 2017 to 2018: -0.016; 2019 to 2022: 0.014 | -0.001 | 0.019 | 0.35 | no |
| `withdrawn_3y` | boosted trees | 42 | 2017 to 2018: 0.007; 2019 to 2022: 0.063 | 0.035 | -0.014 | 0.01 | yes |

## Variables and combinations chosen in every later period, with the same sign

**`withdrawn`, sparse logistic** (holds up):

- none

**`withdrawn`, boosted trees** (does not hold up):

- cropland share of the county's land, from the latest Census of Agriculture published before the request year
- share of housing units built before 1960 (static; as transformed in the data-centers county feature table)
- log of county median household income, the year before the request (SAIPE)
- log of farm land and buildings value per acre (dollars, nominal), from the latest Census of Agriculture published before the request year
- neighbouring counties' earlier requests: share withdrawn (smoothed)
- presidential margin before the request (Democratic minus Republican)
- share with a bachelor's degree
- share of county establishments in construction, the year before the request (County Business Patterns)
- share of county establishments in agriculture support, the year before the request (County Business Patterns)
- the county's earlier requests: share withdrawn (smoothed)
- share of federal giving in gifts of $200 or less, 2019-2020 (static; as transformed in the data-centers county feature table)
- average temperature, 1991-2020, F (static; as transformed in the data-centers county feature table)
- the state's earlier requests: share withdrawn (smoothed)
- county house price change over five years, as of the year before the request (FHFA)
- population density (log)
- and 3 more

**`withdrawn_3y`, sparse logistic** (does not hold up):

- none

**`withdrawn_3y`, boosted trees** (holds up):

- yearly heating degree days, 1991-2020 average (static; as transformed in the data-centers county feature table)
- share of the county's local general-election contests with one candidate on the ballot, through the last election before the request ((L)SAGE)
- share of housing units built before 1960 (static; as transformed in the data-centers county feature table)
- log of farm land and buildings value per acre (dollars, nominal), from the latest Census of Agriculture published before the request year
- presidential margin before the request (Democratic minus Republican)
- share with a bachelor's degree
- share of county establishments in construction, the year before the request (County Business Patterns)
- the county's earlier requests: how many (log)
- the county's earlier requests: share withdrawn (smoothed)
- population density (log)
- log of per capita personal income in the county, the year before the request (BEA)

## Limits

- Withdrawal is the outcome, and most withdrawals have market or grid reasons. A variable that holds up describes requests that withdrew, not opposition.
- Only two later periods per label are scored, so a gain that holds up rests on few periods.
- With 99 shuffles the smallest p possible is 0.01, so a pass means the real search beat every shuffle or all but one.
