# Project universe

Written by `scripts/project_universe.py`. Do not edit by hand. Method: `docs/project_universe.md`.

- Rows: 39542 (contested_only 385, plant 9686, queue_request 29471).
- Contested projects matched to the interconnection queue (strong match): 121 of 583 (21%).
- Contested projects matched to an EIA plant only: 77 of 583 (13%).
- Contested projects matched to neither (their own row): 385 of 583 (66%).
- Rows with a proposal date: 29230.

| Kind | Status | Rows | Marked contested |
|---|---|---:|---:|
| contested_only | (none) | 385 | 385 |
| plant | canceled_or_postponed | 432 | 13 |
| plant | operating | 8321 | 46 |
| plant | planned | 258 | 14 |
| plant | retired | 222 | 0 |
| plant | under_construction | 453 | 6 |
| queue_request | active | 7437 | 53 |
| queue_request | operational | 2420 | 28 |
| queue_request | suspended | 615 | 23 |
| queue_request | unknown | 6 | 0 |
| queue_request | withdrawn | 18993 | 57 |

A row no contested project marks has no recorded opposition; it is not known to be unopposed, because most counties are unexamined. Several queue requests can be one project.
