# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 401 of 599 (67%). Basis: queue_request 134, reading 267.
- Decided projects with a decision date (month or day): 303 of 368 (82%). Basis: reading 76, record 227.
- Confirmed decided projects with both dates in order: 166 of 243 (68%).
- Projects flagged for a fresh reading: 11.
- Agreed readings in data/review/project_date_resolutions.csv: 379; projects still missing a date: 230.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 105 | 73 | 101 | 71 |
| advanced_unverified | 34 | 25 | 21 | 18 |
| blocked_confirmed | 136 | 96 | 135 | 95 |
| blocked_unverified | 91 | 55 | 44 | 33 |
| needs_review | 27 | 18 | 0 | 0 |
| pending | 204 | 133 | 0 | 0 |
| restricted_conditional | 2 | 1 | 2 | 1 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
