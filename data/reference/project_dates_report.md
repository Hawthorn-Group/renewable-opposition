# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 122 of 583 (21%). Basis: queue_request 122.
- Decided projects with a decision date (month or day): 223 of 360 (62%). Basis: record 223.
- Confirmed decided projects with both dates in order: 58 of 239 (24%).
- Projects flagged for a fresh reading: 1.
- Agreed readings in data/review/project_date_resolutions.csv: 0; projects still missing a date: 491.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 105 | 37 | 98 | 35 |
| advanced_unverified | 27 | 8 | 0 | 0 |
| blocked_confirmed | 132 | 26 | 123 | 24 |
| blocked_unverified | 94 | 18 | 0 | 0 |
| needs_review | 24 | 0 | 0 | 0 |
| pending | 199 | 33 | 0 | 0 |
| restricted_conditional | 2 | 0 | 2 | 0 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
