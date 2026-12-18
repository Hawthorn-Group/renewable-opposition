# Project universe

Written by `scripts/project_universe.py`. Do not edit by hand. Method: `docs/project_universe.md`.

- Rows: 39553 (contested_only 393, plant 9689, queue_request 29471).
- Contested projects matched to the interconnection queue (strong match): 125 of 599 (21%).
- Contested projects matched to an EIA plant only: 81 of 599 (14%).
- Contested projects matched to neither (their own row): 393 of 599 (66%).
- Rows with a proposal date: 29246.

| Kind | Status | Rows | Marked contested |
|---|---|---:|---:|
| contested_only | (none) | 393 | 393 |
| plant | canceled_or_postponed | 434 | 15 |
| plant | operating | 8321 | 46 |
| plant | planned | 258 | 15 |
| plant | retired | 222 | 0 |
| plant | under_construction | 454 | 7 |
| queue_request | active | 7437 | 57 |
| queue_request | operational | 2420 | 30 |
| queue_request | suspended | 615 | 23 |
| queue_request | unknown | 6 | 0 |
| queue_request | withdrawn | 18993 | 58 |

A row no contested project marks has no recorded opposition; it is not known to be unopposed, because most counties are unexamined. Several queue requests can be one project.
