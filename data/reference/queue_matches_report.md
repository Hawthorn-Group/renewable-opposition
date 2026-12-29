# Queued Up matches

Written by `scripts/queue_matches.py`. Do not edit by hand.

- Contested projects: 599, of which 582 are solar, wind or storage.
- Queue requests: 31008, of which 9941 carry a project name and can be matched.
- Strong matches: 144 projects (195 requests).
- Possible matches only: 92 projects.
- No match: 346 solar, wind or storage projects.
- Conflicts with the published outcome (strong matches only): 7.
- Agreed readings in data/review/queue_match_resolutions.csv: 52 (29 the same project); waiting for a reading: 92.

| Outcome | Strong matches | With a request date | With a withdrawal date | With an operation date |
|---|---:|---:|---:|---:|
| advanced_confirmed | 48 | 48 | 8 | 19 |
| advanced_unverified | 10 | 10 | 2 | 3 |
| blocked_confirmed | 41 | 41 | 30 | 0 |
| blocked_unverified | 8 | 8 | 1 | 0 |
| pending | 37 | 37 | 3 | 1 |

A match never changes an outcome; a conflict is a prompt to review the project, not a correction.
