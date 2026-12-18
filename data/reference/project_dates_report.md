# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 170 of 583 (29%). Basis: queue_request 122, reading 48.
- Decided projects with a decision date (month or day): 233 of 360 (65%). Basis: reading 10, record 223.
- Confirmed decided projects with both dates in order: 106 of 239 (44%).
- Projects flagged for a fresh reading: 5.
- Agreed readings in data/review/project_date_resolutions.csv: 73; projects still missing a date: 443.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 105 | 53 | 101 | 51 |
| advanced_unverified | 27 | 8 | 0 | 0 |
| blocked_confirmed | 132 | 58 | 130 | 56 |
| blocked_unverified | 94 | 18 | 0 | 0 |
| needs_review | 24 | 0 | 0 | 0 |
| pending | 199 | 33 | 0 | 0 |
| restricted_conditional | 2 | 0 | 2 | 0 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
