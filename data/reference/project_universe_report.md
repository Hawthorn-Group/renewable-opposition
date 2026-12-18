# Project universe

Written by `scripts/project_universe.py`. Do not edit by hand. Method: `docs/project_universe.md`.

- Rows: 39536 (contested_only 383, plant 9682, queue_request 29471).
- Contested projects matched to the interconnection queue (strong match): 128 of 583 (22%).
- Contested projects matched to an EIA plant only: 72 of 583 (12%).
- Contested projects matched to neither (their own row): 383 of 583 (66%).
- Rows with a proposal date: 29246.

| Kind | Status | Rows | Marked contested |
|---|---|---:|---:|
| contested_only | (none) | 383 | 383 |
| plant | canceled_or_postponed | 431 | 12 |
| plant | operating | 8318 | 42 |
| plant | planned | 258 | 14 |
| plant | retired | 222 | 0 |
| plant | under_construction | 453 | 6 |
| queue_request | active | 7437 | 55 |
| queue_request | operational | 2420 | 31 |
| queue_request | suspended | 615 | 23 |
| queue_request | unknown | 6 | 0 |
| queue_request | withdrawn | 18993 | 59 |

A row no contested project marks has no recorded opposition; it is not known to be unopposed, because most counties are unexamined. Several queue requests can be one project.
