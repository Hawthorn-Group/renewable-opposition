# Queued Up matches

Written by `scripts/queue_matches.py`. Do not edit by hand.

- Contested projects: 583, of which 566 are solar, wind or storage.
- Queue requests: 31008, of which 9941 carry a project name and can be matched.
- Strong matches: 119 projects (154 requests).
- Possible matches only: 24 projects.
- No match: 423 solar, wind or storage projects.
- Conflicts with the published outcome (strong matches only): 6.
- Agreed readings in data/review/queue_match_resolutions.csv: 9 (8 the same project); waiting for a reading: 24.

| Outcome | Strong matches | With a request date | With a withdrawal date | With an operation date |
|---|---:|---:|---:|---:|
| advanced_confirmed | 36 | 36 | 7 | 14 |
| advanced_unverified | 7 | 7 | 1 | 2 |
| blocked_confirmed | 26 | 26 | 20 | 0 |
| blocked_unverified | 17 | 17 | 6 | 0 |
| pending | 33 | 33 | 3 | 1 |

A match never changes an outcome; a conflict is a prompt to review the project, not a correction.
