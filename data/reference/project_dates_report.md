# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 423 of 599 (71%). Basis: queue_request 142, reading 281.
- Decided projects with a decision date (month or day): 339 of 400 (85%). Basis: reading 35, record 304.
- Confirmed decided projects with both dates in order: 232 of 322 (72%).
- Projects flagged for a fresh reading: 20.
- Agreed readings in data/review/project_date_resolutions.csv: 399; projects still missing a date: 206.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 139 | 101 | 134 | 98 |
| advanced_unverified | 25 | 18 | 12 | 11 |
| blocked_confirmed | 181 | 135 | 180 | 134 |
| blocked_unverified | 53 | 26 | 11 | 7 |
| needs_review | 22 | 16 | 0 | 0 |
| pending | 177 | 126 | 0 | 0 |
| restricted_conditional | 2 | 1 | 2 | 1 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
