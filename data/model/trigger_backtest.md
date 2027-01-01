# Trigger backtest (internal)

Registration: `config/trigger_backtest_registration.json` (2026-12-09). Script: `scripts/trigger_backtest.py`. The design is data-centers' `trigger_backtest.py`, with a county-year unit.

Frame: 30988 at-risk county-years from 2015 to 2025, with 311 first severe rules. Each trigger reads only records dated before the year it is tested on.

Every rate here is a past association: it says what tended to follow, never what caused it. The record grew sharply in 2025 and 2026, so a recent trigger partly marks a county the sources now reach. Records dated before a year may have been found later.

| Trigger | Grade | Hits / triggered | Hit rate | Base rate | Rate ratio (90%) | Early, late, covered | Recall | Lead (years) |
|---|---|---:|---:|---:|---|---|---:|---:|
| A local siting standard (severity 2) enacted in the county in the last two years | C | 23 / 837 | 0.0275 | 0.0096 | 1.27 (0.86 to 1.736) | 1.388, 1.254, 0.98 | 0.074 | 1.0 |
| A bordering county had a severe rule enacted in the last year | B | 64 / 1606 | 0.0399 | 0.0084 | 1.479 (1.119 to 1.899) | 1.954, 1.383, 0.901 | 0.2058 | 1.0 |
| Another county in the state had a severe rule enacted in the last year | A | 230 / 12809 | 0.018 | 0.0045 | 3.178 (2.517 to 4.037) | 5.108, 2.76, 2.204 | 0.7395 | 1.0 |
| A contested project on record in the county in the last year | C | 8 / 236 | 0.0339 | 0.0099 | 1.768 (0.833 to 3.156) | None, 1.97, 1.581 | 0.0257 | 1.0 |
| A lawsuit, petition or referendum drive, or protest over a project in the county in the last two years | C | 6 / 173 | 0.0347 | 0.0099 | 1.871 (0.696 to 3.244) | 2.56, 1.776, 1.558 | 0.0193 | 2.0 |
| A named local opposition group in the county known by the origin | D | 3 / 107 | 0.028 | 0.01 | 2.64 (0.865 to 6.355) | None, 3.467, 1.294 | 0.0096 | 2.0 |
| A solar, wind or storage interconnection request in the county in the last year | A | 130 / 7378 | 0.0176 | 0.0077 | 1.951 (1.56 to 2.375) | 2.703, 1.781, 1.552 | 0.418 | 1.0 |
| A request of 300 MW or more in the county in the last year | C | 26 / 1411 | 0.0184 | 0.0096 | 1.468 (0.954 to 2.099) | 2.456, 1.349, 2.231 | 0.0836 | 1.0 |

Grades (registered): A, a strong record; B, some record; C, weak; D, no sign. The early half is before 2020. A state-level trigger is stratified by year only.

## Not tested

- A state siting law enacted in the last year: data/processed/state_policies.csv carries no effective date yet (model program, stage four).
- A moratorium proposed at the county: the record keeps a restriction's current status only, so a proposal later enacted is not on file as a proposal.
