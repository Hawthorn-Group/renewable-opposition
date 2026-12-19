# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 421 of 599 (70%). Basis: queue_request 139, reading 282.
- Decided projects with a decision date (month or day): 304 of 368 (83%). Basis: reading 77, record 227.
- Confirmed decided projects with both dates in order: 167 of 243 (69%).
- Projects flagged for a fresh reading: 11.
- Agreed readings in data/review/project_date_resolutions.csv: 399; projects still missing a date: 210.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 105 | 73 | 101 | 71 |
| advanced_unverified | 34 | 25 | 21 | 18 |
| blocked_confirmed | 136 | 97 | 135 | 96 |
| blocked_unverified | 91 | 56 | 45 | 34 |
| needs_review | 27 | 20 | 0 | 0 |
| pending | 204 | 149 | 0 | 0 |
| restricted_conditional | 2 | 1 | 2 | 1 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
