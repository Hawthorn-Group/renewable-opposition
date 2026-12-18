# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 225 of 599 (38%). Basis: queue_request 133, reading 92.
- Decided projects with a decision date (month or day): 234 of 369 (63%). Basis: reading 11, record 223.
- Confirmed decided projects with both dates in order: 156 of 239 (65%).
- Projects flagged for a fresh reading: 10.
- Agreed readings in data/review/project_date_resolutions.csv: 135; projects still missing a date: 408.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 105 | 69 | 101 | 67 |
| advanced_unverified | 34 | 13 | 0 | 0 |
| blocked_confirmed | 132 | 90 | 131 | 89 |
| blocked_unverified | 96 | 18 | 0 | 0 |
| needs_review | 27 | 0 | 0 | 0 |
| pending | 203 | 34 | 0 | 0 |
| restricted_conditional | 2 | 1 | 2 | 1 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
