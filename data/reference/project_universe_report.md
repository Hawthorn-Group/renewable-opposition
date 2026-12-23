# Project universe

Written by `scripts/project_universe.py`. Do not edit by hand. Method: `docs/project_universe.md`.

- Rows: 39548 (contested_only 381, plant 9696, queue_request 29471).
- Contested projects with an interconnection request (a strong match, or the request that stands for their EIA plant): 176 of 599 (29%).
- Contested projects matched to an EIA plant only: 42 of 599 (7%).
- Contested projects matched to neither (their own row): 381 of 599 (64%).
- Rows with a proposal date: 29432.

| Kind | Status | Rows | Marked contested |
|---|---|---:|---:|
| contested_only | (none) | 381 | 381 |
| plant | canceled_or_postponed | 435 | 5 |
| plant | operating | 8325 | 29 |
| plant | planned | 255 | 5 |
| plant | retired | 228 | 0 |
| plant | under_construction | 453 | 4 |
| queue_request | active | 7437 | 79 |
| queue_request | operational | 2420 | 49 |
| queue_request | suspended | 615 | 24 |
| queue_request | unknown | 6 | 0 |
| queue_request | withdrawn | 18993 | 74 |

A row no contested project marks has no recorded opposition; it is not known to be unopposed, because most counties are unexamined. Several queue requests can be one project.
