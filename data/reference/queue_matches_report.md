# Queued Up matches

Written by `scripts/queue_matches.py`. Do not edit by hand.

- Contested projects: 583, of which 566 are solar, wind or storage.
- Queue requests: 31008, of which 9941 carry a project name and can be matched.
- Strong matches: 129 projects (171 requests).
- Possible matches only: 118 projects.
- No match: 319 solar, wind or storage projects.
- Conflicts with the published outcome (strong matches only): 6.
- Agreed readings in data/review/queue_match_resolutions.csv: 26 (18 the same project); waiting for a reading: 118.

| Outcome | Strong matches | With a request date | With a withdrawal date | With an operation date |
|---|---:|---:|---:|---:|
| advanced_confirmed | 40 | 40 | 7 | 15 |
| advanced_unverified | 10 | 10 | 1 | 4 |
| blocked_confirmed | 28 | 28 | 22 | 0 |
| blocked_unverified | 18 | 18 | 7 | 0 |
| pending | 33 | 33 | 3 | 1 |

A match never changes an outcome; a conflict is a prompt to review the project, not a correction.
