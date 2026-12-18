# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 284 of 599 (47%). Basis: queue_request 133, reading 151.
- Decided projects with a decision date (month or day): 288 of 369 (78%). Basis: reading 65, record 223.
- Confirmed decided projects with both dates in order: 162 of 239 (68%).
- Projects flagged for a fresh reading: 11.
- Agreed readings in data/review/project_date_resolutions.csv: 217; projects still missing a date: 362.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 105 | 73 | 101 | 71 |
| advanced_unverified | 34 | 25 | 16 | 13 |
| blocked_confirmed | 132 | 92 | 131 | 91 |
| blocked_unverified | 96 | 59 | 38 | 27 |
| needs_review | 27 | 0 | 0 | 0 |
| pending | 203 | 34 | 0 | 0 |
| restricted_conditional | 2 | 1 | 2 | 1 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
