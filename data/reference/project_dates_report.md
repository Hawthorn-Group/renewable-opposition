# Project dates

Written by `scripts/project_dates.py`. Do not edit by hand. Method: `docs/project_dates.md`.

- Contested projects with a proposal date (month or day): 423 of 599 (71%). Basis: queue_request 142, reading 281.
- Decided projects with a decision date (month or day): 340 of 400 (85%). Basis: reading 45, record 295.
- Confirmed decided projects with both dates in order: 245 of 336 (73%).
- Published decision dates replaced by a date two readings agreed on: 18 (the published date is kept in `record_decision_date`).
- Projects flagged for a fresh reading: 2.
- Agreed readings in data/review/project_date_resolutions.csv: 399; projects still missing a date: 205.

| Outcome | Projects | Proposal date | Decision date | Both |
|---|---:|---:|---:|---:|
| advanced_confirmed | 150 | 111 | 145 | 108 |
| advanced_unverified | 13 | 7 | 1 | 1 |
| blocked_confirmed | 184 | 138 | 183 | 137 |
| blocked_unverified | 51 | 24 | 9 | 5 |
| needs_review | 20 | 14 | 0 | 0 |
| pending | 179 | 128 | 0 | 0 |
| restricted_conditional | 2 | 1 | 2 | 1 |

A proposal date is a date by which the project was public; a model reads only conditions known before it. A queue withdrawal or operation date is a bound, never a decision date.
