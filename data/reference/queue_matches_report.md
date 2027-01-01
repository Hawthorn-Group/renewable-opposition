# Queued Up matches

Written by `scripts/queue_matches.py`. Do not edit by hand.

- Contested projects: 599, of which 582 are solar, wind or storage.
- Queue requests: 31008, of which 9941 carry a project name and can be matched.
- Strong matches: 144 projects (195 requests).
- Possible matches only: 91 projects.
- No match: 347 solar, wind or storage projects.
- Conflicts with the published outcome (strong matches only): 7.
- Agreed readings in data/review/queue_match_resolutions.csv: 53 (29 the same project); waiting for a reading: 91.

| Outcome | Strong matches | With a request date | With a withdrawal date | With an operation date |
|---|---:|---:|---:|---:|
| advanced_confirmed | 53 | 53 | 9 | 20 |
| advanced_unverified | 4 | 4 | 1 | 2 |
| blocked_confirmed | 44 | 44 | 30 | 0 |
| blocked_unverified | 5 | 5 | 1 | 0 |
| pending | 38 | 38 | 3 | 1 |

A match never changes an outcome; a conflict is a prompt to review the project, not a correction.
