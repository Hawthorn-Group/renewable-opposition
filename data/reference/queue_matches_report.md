# Queued Up matches

Written by `scripts/queue_matches.py`. Do not edit by hand.

- Contested projects: 583, of which 566 are solar, wind or storage.
- Queue requests: 31008, of which 9941 carry a project name and can be matched.
- Strong matches: 122 projects (164 requests).
- Possible matches only: 132 projects.
- No match: 312 solar, wind or storage projects.
- Conflicts with the published outcome (strong matches only): 6.
- Agreed readings in data/review/queue_match_resolutions.csv: 12 (11 the same project); waiting for a reading: 132.

| Outcome | Strong matches | With a request date | With a withdrawal date | With an operation date |
|---|---:|---:|---:|---:|
| advanced_confirmed | 37 | 37 | 7 | 14 |
| advanced_unverified | 8 | 8 | 1 | 2 |
| blocked_confirmed | 26 | 26 | 20 | 0 |
| blocked_unverified | 18 | 18 | 7 | 0 |
| pending | 33 | 33 | 3 | 1 |

A match never changes an outcome; a conflict is a prompt to review the project, not a correction.
