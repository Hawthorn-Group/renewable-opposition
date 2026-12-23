# Project universe

Build-Out goal R3. Price, 2026-12-18: "We also need the projects that went through without a fight, not just the contested ones. Otherwise every project in the data looks opposed."

`scripts/project_universe.py` writes `data/reference/project_universe.csv`: every solar, wind and storage project that sought to be built, with the contested ones marked. It is internal and reaches no page. Its counts are in `data/reference/project_universe_report.md`, rewritten on every data build.

## Rows

| Kind | From | Proposal date | What became of it |
|---|---|---|---|
| `queue_request` | every interconnection request in LBNL Queued Up with a county (`data/reference/queue_projects.csv`) | the request date | the queue status, with its withdrawal or operation date |
| `plant` | every EIA-860M plant (`data/reference/facilities.csv`) that no queue request already stands for | none | the plant's status and operating year |
| `contested_only` | a contested project matched to neither | from `data/reference/project_dates.csv` | the published outcome |

A queue request stands for a plant when both lie in the same county, share a technology, agree on size within 20%, are at the same stage (an operating plant and an operational request, a planned plant and an active request, a canceled plant and a withdrawn request), and, for an operating plant, began operating within a year of each other. Only EIA-860M is used for plants, so a plant that USPVDB and USWTDB also list is counted once.

## Marking the contested projects

A contested project marks the requests of its strong queue match (`data/reference/queue_matches.csv`), or else the EIA plant of its strong plant match (`data/review/facility_matches.csv`). When a queue request stands for that plant, the request carries the mark instead, and the plant has no row. A contested project matched to neither keeps a row of its own.

Two thirds of the queue's requests carry no project name, and the matcher never matched an unnamed request before 2026-12-18. Now, when no named request matches a project, up to three unnamed requests in its county that share its technology and agree on its size become possible matches (`unnamed_candidates_max` in `config/queue_matches.json`). An unnamed request is never a strong match by itself: a queue-match-reader and a blind-reviewer settle each one in a document (`docs/VERIFICATION_ROUTINE.md`, section 5e), and only an agreed reading makes it strong.

## What a row without a mark means

It means no opposition is recorded, not that the project was unopposed: most counties have not been examined. Several queue requests can also be one project (a re-filing, a later phase, the storage part filed apart). So the universe supports a model that compares contested projects with the queue they came from, with those limits stated, but never a published rate of opposition per proposed project.
