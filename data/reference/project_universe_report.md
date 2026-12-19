# Project universe

Written by `scripts/project_universe.py`. Do not edit by hand. Method: `docs/project_universe.md`.

- Rows: 39547 (contested_only 391, plant 9685, queue_request 29471).
- Contested projects matched to the interconnection queue (strong match): 133 of 599 (22%).
- Contested projects matched to an EIA plant only: 75 of 599 (13%).
- Contested projects matched to neither (their own row): 391 of 599 (65%).
- Rows with a proposal date: 29397.

| Kind | Status | Rows | Marked contested |
|---|---|---:|---:|
| contested_only | (none) | 391 | 391 |
| plant | canceled_or_postponed | 433 | 14 |
| plant | operating | 8318 | 41 |
| plant | planned | 258 | 15 |
| plant | retired | 222 | 0 |
| plant | under_construction | 454 | 7 |
| queue_request | active | 7437 | 59 |
| queue_request | operational | 2420 | 34 |
| queue_request | suspended | 615 | 23 |
| queue_request | unknown | 6 | 0 |
| queue_request | withdrawn | 18993 | 60 |

A row no contested project marks has no recorded opposition; it is not known to be unopposed, because most counties are unexamined. Several queue requests can be one project.
