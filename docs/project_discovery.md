# Project discovery

Project discovery finds contested solar, wind and battery storage projects without relying on the Sabin Center's report. On December 16, 2026, 574 of the 579 contested projects in the record (`data/processed/contested_projects.csv`) came from that report. Project discovery lists the projects that open datasets name and the record does not hold. Two agents then each read, on their own, the acting body's own documents or a local news report of the fight, and a project enters the record only when both readings agree. It serves Build-Out goal R3 (the full list of projects and their decision dates).

## 1. What it reads

Each source is one entry under `sources` in `config/project_discovery.json`: a file in `data/reference/`, the rows to keep, and the columns that hold the name, state, county, year and status. A new source is one more entry, with no new code.

- `stokes_opposed_wind`: the wind projects that Stokes, Franzblau, Lovering and Miljanich coded as opposed (PNAS 2023, replication data CC0, https://doi.org/10.7910/DVN/LE2V0R; `data/reference/stokes_wind_projects.csv`). The authors coded every project from news coverage, with one rule for every place.
- `eia860_canceled`: planned plants the owner reported to EIA as canceled (Form EIA-860, public domain; `data/reference/eia860_plant_history.csv`). The report gives no reason, so a canceled plant is only a candidate (a cancellation is not a fight).

A row of a source is a lead about a project, never a record: the dataset says who coded it, not what a public body did.

## 2. Sorting

`python scripts/project_discovery.py` sorts every candidate:

- `known`: the record or the review queue already holds a project in the same state whose name shares a distinctive word with it. Common words such as "wind", "farm" and "LLC" are listed in `name_stopwords` and never count.
- `resolved`: two readings agreed on it (`data/review/project_discovery_resolutions.csv`).
- `open`: neither.

`batch` lists the next open candidates: opposed before canceled, canceled before operating, recent years first. It skips any candidate logged in the last 14 days. `card <id>` writes the card both readers get. The card holds the dataset's facts and the contested projects already on record in that county, so a reader can tell when a project is already held under another name.

## 3. Reading

1. `python scripts/project_discovery.py card <id> > .packets/<run>/discovery/<id>.card.json`.
2. The `project-reader` agent (`.claude/agents/project-reader.md`) looks for the acting body's own record first: a permit decision, minutes, a siting docket or a court record. Then it looks for local news. It never cites a tracker or a dataset. It drafts a verdict: `contested_new`, `same_as_record`, `not_contested` or `not_a_project`. For `contested_new`, it also drafts the fields a contested project needs.
3. A `blind-reviewer` reads the same card on its own.
4. The session runs `python scripts/project_discovery.py apply <draft> <review> >> data/review/verification_log.csv`. The script writes only when both readings agree on the verdict, the matched record, the state, the county and the technology. For `contested_new`, the two statuses must also give the same outcome: approved and operating both count as advanced. It appends a resolution row for each agreed candidate. For `contested_new`, it also appends a `contested_project` row to `data/review/queue.csv` with `review_status` `confirmed`. `promote_reviewed.py` publishes that row on the next build, with the document both readers opened as its source. A disputed candidate gets only its log line and goes to a fresh pair of readings later.

The swarm job `project-discovery` (`config/swarm_jobs.json`) runs the same steps one candidate per unit.

## 4. First run (December 16, 2026)

Of 197 projects the Stokes file codes as opposed, 80 matched a project already held and 117 were open. Of 527 canceled EIA-860 plants, 82 matched and 445 were open. Eight of the open Stokes candidates were read:

- 4 are contested projects the record did not hold. Each now has a confirmed queue row with a source both readers opened: the Invenergy wind farm in Vermilion County, Illinois (county board hearing, 2011); Jericho Mountain Wind Phase II in Coos County, New Hampshire (objections at the state bond vote, 2014); Kingfisher Wind in Kingfisher County, Oklahoma (a federal nuisance suit by landowners and a group, 2014); and Latigo Wind Park in San Juan County, Utah (a landowner group's appeal of the county permit, 2012 onward).
- 1 is a project already on record under another name (Monticello Hills Wind Project, Otsego County, New York).
- 2 showed no opposition in any document either reader found (O'Brien, Iowa; Beethoven, South Dakota).
- 1 is disputed (Jericho Rise, Franklin County, New York): one reader counted a critical comment letter at the towns' hearing as opposition, and the other did not.

The cloud session could not reach web.archive.org, and some court sites showed bot checks. Those reads were logged as failed attempts and were never forced.
