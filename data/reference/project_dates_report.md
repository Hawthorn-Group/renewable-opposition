# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 423 of 599 (71%). Basis: queue_request 142, reading 281.
- Decided projects with a decision date (month or day): 309 of 373 (83%). Basis: reading 67, record 242.
- Confirmed decided projects with both dates in order: 180 of 260 (69%).
- Projects flagged for a fresh reading: 13.
- Agreed readings in data/review/project_date_resolutions.csv: 399; projects still missing a date: 208.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 109 | 76 | 104 | 73 |
| advanced_unverified | 34 | 25 | 21 | 18 |
| blocked_confirmed | 149 | 108 | 148 | 107 |
| blocked_unverified | 79 | 46 | 34 | 25 |
| needs_review | 25 | 18 | 0 | 0 |
| pending | 201 | 149 | 0 | 0 |
| restricted_conditional | 2 | 1 | 2 | 1 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
