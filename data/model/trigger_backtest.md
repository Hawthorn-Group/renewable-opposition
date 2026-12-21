# Trigger backtest (internal)

Registration: `config/trigger_backtest_registration.json` (2026-12-09). Script: `scripts/trigger_backtest.py`. The design is data-centers' `trigger_backtest.py`, with a county-year unit.

Frame: 30881 at-risk county-years from 2015 to 2025, with 336 first severe rules. Each trigger reads only records dated before the year it is tested on.

Every rate here is a past association: it says what tended to follow, never what caused it. The record grew sharply in 2025 and 2026, so a recent trigger partly marks a county the sources now reach. Records dated before a year may have been found later.

| Trigger | Grade | Hits / triggered | Hit rate | Base rate | Rate ratio (90%) | Early, late, covered | Recall | Lead (years) |
|---|---|---:|---:|---:|---|---|---:|---:|
| A local siting standard (severity 2) enacted in the county in the last two years | C | 22 / 739 | 0.0298 | 0.0104 | 1.17 (0.755 to 1.649) | 1.129, 1.175, 0.991 | 0.0655 | 1.0 |
| A bordering county had a severe rule enacted in the last year | B | 71 / 1739 | 0.0408 | 0.0091 | 1.438 (1.1 to 1.774) | 2.055, 1.317, 0.741 | 0.2113 | 1.0 |
| Another county in the state had a severe rule enacted in the last year | A | 249 / 12843 | 0.0194 | 0.0048 | 3.026 (2.493 to 3.781) | 4.616, 2.665, 2.245 | 0.7411 | 1.0 |
| A contested project on record in the county in the last year | B | 10 / 232 | 0.0431 | 0.0106 | 2.042 (1.006 to 3.418) | None, 2.201, 1.666 | 0.0298 | 1.0 |
| A lawsuit, petition or referendum drive, or protest over a project in the county in the last two years | B | 8 / 168 | 0.0476 | 0.0107 | 2.284 (1.042 to 3.448) | 3.702, 2.168, 1.605 | 0.0238 | 2.0 |
| A named local opposition group in the county known by the origin | D | 2 / 101 | 0.0198 | 0.0109 | 1.616 (0.606 to 4.884) | None, 2.097, 0.672 | 0.006 | 6.5 |
| A solar, wind or storage interconnection request in the county in the last year | A | 136 / 7332 | 0.0185 | 0.0085 | 1.744 (1.431 to 2.152) | 2.057, 1.666, 1.672 | 0.4048 | 1.0 |
| A request of 300 MW or more in the county in the last year | C | 28 / 1396 | 0.0201 | 0.0104 | 1.399 (0.966 to 1.998) | 1.52, 1.383, 1.787 | 0.0833 | 1.0 |

Grades (registered): A, a strong record; B, some record; C, weak; D, no sign. The early half is before 2020. A state-level trigger is stratified by year only.

## Not tested

- A state siting law enacted in the last year: data/processed/state_policies.csv carries no effective date yet (model program, stage four).
- A moratorium proposed at the county: the record keeps a restriction's current status only, so a proposal later enacted is not on file as a proposal.
