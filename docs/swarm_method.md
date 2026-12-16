# The swarm method for sourcing

The swarm method splits one sourcing job into many small tasks, one per state, county, project or bill. Workers take tasks in parallel. A task's output counts only when it passes the job's validator (a script that checks the output). A progress board (the board) shows the status of every task. Price asked on 2026-12-15 that renewables use the method as data centers do. The method copies the way the SAGE election dataset is collected.

## The harness

`scripts/swarm.py` runs every job, and `config/swarm_jobs.json` lists the jobs. The harness is the same file as `scripts/swarm.py` in data-centers. `config/swarm_format.lock` pins it by its SHA-256 and the data-centers commit it came from, so a change goes into data-centers first, and this repository then moves the pin. `tests/test_swarm_format.py` fails when the file and the lock differ.

A job names its units, its worker, its validator and an optional merge step. The worker is a script that `swarm.py run` starts in parallel, or a helper agent that takes a unit with `swarm.py claim` and returns it with `swarm.py report`. A unit (one task) ends as `done`, `partial`, `failed`, `blocked` or `not_published`. A refusal (a 403, a captcha or a bot wall) is recorded as `blocked`, and no worker tries to get past it. The job's status file, log and board are in `work/swarm/<job>/`, which git ignores. Only a job's merged output is committed.

To add a job, add one entry to `config/swarm_jobs.json` and, if the worker is new code, one script with `--selftest`.

```
python3 scripts/swarm.py plan  <job>
python3 scripts/swarm.py run   <job>            # script jobs
python3 scripts/swarm.py claim <job> --worker <name>    # agent jobs
python3 scripts/swarm.py report <job> <unit> --status done --note "..."
python3 scripts/swarm.py board <job>
python3 scripts/swarm.py merge <job>
```

## Cost rules

Run swarms in a session or on Price's Mac, never in GitHub Actions: a swarm of downloads can use a month of Actions minutes in a day. Keep `max_workers` low for one host (3 for a single file server). No worker uses a metered API unless Price asks for that run.

## Jobs

### lsage-county-coverage

This job reads each state's file in (L)SAGE, the local election part of the SAGE dataset, once (51 units). The worker is `scripts/lsage_coverage.py`, the same file as in data-centers and pinned by the same lock. `config/lsage.json` pins the release (2026-12-15) and names this repository's county set and outputs. The job writes two tables:

- `data/reference/lsage_county_coverage.csv`: per county, the years covered, the number of contests, local contests and county governing-body contests, and the number of local general-election contests with one candidate.
- `data/reference/lsage_county_years.csv`: the same measures for each general-election year a county holds. Each row counts only elections held in or before its year.

`scripts/build_headwind_lsage.py` turns the yearly table into two proposed inputs for the Renewable Headwind Model (`docs/headwind_model.md`, section 6): the share of local contests with one candidate on the ballot, and the share of county board contests won by someone who had not won a seat on that board before (a new face). Neither has been tested yet. The data center model uses the same two measures, counted through 2022. The renewables model uses the yearly table instead, because its history starts in 2000. The plug-in input reads each value with a one-year lag.

The validator checks that every county code is in the county set, that the counts agree with each other, and that, for each county, the yearly row for its last year up to 2022 matches the pre-2023 columns of `lsage_county_coverage.csv` exactly. A state whose file holds another state's county codes, or retired codes, ends as `partial` and keeps its rows.

The data is CC0 on Harvard Dataverse. The author asks for credit, so every table and page that shows these figures cites the source: Dasanaike, Noah. The Small-Area Global Elections (SAGE) Dataset. Harvard Dataverse, doi:10.7910/DVN/YGJR1L (2026); and Scientific Data (2026).

### county-sweep

This is an agent job for the county checks (goal R2). Each unit is one county in `data/review/examination_worklist.csv`, and the worker is the `county-examiner` agent. Write the batch first with `python3 scripts/examination_batch.py --counties 30 --csv > work/swarm/county-sweep/batch.csv`, then `plan`. Drafts still go through the `blind-reviewer` and the `record-editor` as `/sweep-counties` describes, and the validator is `scripts/review_lint.py --lane review`. The harness adds three things: the board, a lease that returns a unit to the queue when a worker stops, and counts of `blocked` units by county. Those counts show where Price's Mac should take over.

### localview-meeting-mentions

This job reads LocalView, a database of about 309,000 local government meetings posted to YouTube from 2008 to 2026, each with an auto-generated transcript. It has one unit for each of the three transcript archives (about 5.5 GB in all). The worker is `scripts/localview_mentions.py`. It streams each archive and saves only the meetings whose transcript names utility-scale solar, wind or battery storage. A meeting is a siting meeting when a word such as moratorium, ordinance, setback, special use permit or rezoning falls near the technology word. `config/localview.json` pins the release and holds the search terms. The merge step places each meeting in its county and writes three tables:

- `data/reference/localview_county_years.csv`: per county and year, the meetings, the meetings with a transcript, and the meetings that name each technology or a siting topic.
- `data/reference/localview_siting_meetings.csv`: every siting meeting, with its date, body, county, video link and one snippet. Auto-captions make errors, so each row is a lead to read, never a finding. Each count is a floor: a meeting counts only when it was posted with a transcript and the captions caught the search words.
- `data/reference/headwind_inputs/localview_meetings.csv`: a proposed Headwind input, the share of a county's transcribed meetings through each year that were siting meetings. The share is blank when the county has fewer than 20 transcribed meetings through that year.

The validator checks that each archive was read whole, that no meeting appears twice and that the counts are whole numbers. LocalView covers about 990 places, mostly cities and suburbs, so most rural counties have no value. The data is CC0 on Harvard Dataverse, and the authors ask for credit: Barari, Soubhik, and Tyler Simko, Scientific Data 10 (2023): 135; and the LocalView Public Meetings Database, doi:10.7910/DVN/NJTBEM.

`docs/swarm_sources.md` ranks the other sources screened for the swarm.

### eia860-history

This job reads the Form EIA-860 annual files from the U.S. Energy Information Administration. Each year's file lists every generator that is operable, proposed, retired or canceled at the end of that year. The job has one unit per report year, from 2011 to 2024, and the worker is `scripts/eia860_history.py`. It keeps the solar, wind and battery storage generators. The merge step reads the years in order and writes two files:

- `data/reference/eia860_plant_history.csv`: every plant the report listed as proposed, with its county, the first and last year it was proposed, how its status moved, and its outcome. A plant is operating once a generator is reported operable. It is canceled when the report marks it canceled (code CN, or in the earlier years code IP: canceled, indefinitely postponed or no longer in the resource plan) and it never operated. It is dropped when it left the report while still proposed. A drop is not a confirmed cancellation: an owner can stop reporting a plant or renumber it. Each outcome has the year it was first reported.
- `data/reference/headwind_inputs/eia860_cancellations.csv`: a proposed Headwind input. For each county and year, it gives the plants proposed to date and the plants canceled or dropped to date.

The first run found 6,982 plants that were ever proposed: 4,786 have operated, 527 canceled, 65 dropped and 1,604 still proposed in the 2024 file. The report gives no reason for a cancellation. A plant already proposed in the 2011 file has 2011 as its first year, even when it was proposed earlier. 313 plants have 2011 as their first year. The files for 2001 to 2010 are in .dbf and .xls formats, which need a reader this repository does not pin yet. The validator checks that every sheet was found, that every plant code is a whole number and that every proposed status is a known code. The data is public domain.

### state-siting-dockets

This is an agent job for decided outcomes and decision dates (Build-Out goal R3, the project universe and decision dates, in `docs/swarm_sources.md`). It covers states where a state body decides large projects. Each unit is one contested project from `data/review/outcome_worklist.csv`, and the worker is the `outcome-reader` agent. It reads the state's siting docket first, then any other document its agent file allows. `config/state_dockets.json` holds one entry per state: the siting body, its public status list, its case portal, and what each portal returned to a cloud session. A new state is one more entry. Write the batch with `mkdir -p work/swarm/state-siting-dockets && python3 scripts/docket_batch.py --states NY,OH --per-state 4 --csv > work/swarm/state-siting-dockets/batch.csv`, then run `python3 scripts/swarm.py plan state-siting-dockets`. The batch takes each state's projects in worklist priority order and skips any project that the verification log shows was tried in the last 14 days. The job's validator runs `review_packets.py check` on the unit's newest draft packet. Drafts then go through the `blind-reviewer`, `review_packets.py reconcile` and the `record-editor`, as in the daily verification routine (`docs/VERIFICATION_ROUTINE.md`). `review_lint.py` runs after the `record-editor` writes the rows.

The first run (2026-12-16) took the first four projects on the worklist in New York and in Ohio, the two states `config/state_dockets.json` lists. They have the most contested projects among states where a state siting board decides most large projects. Virginia and Michigan have more contested projects, but most projects there are permitted by local governments (Michigan's state route has been open only since late 2024). Each project had two readings (the `outcome-reader` and the `blind-reviewer`), and they agreed on the outcome for 7 of the 8 projects. Those 7 now have a `blocked_confirmed` resolution with an evidence date in `data/review/outcome_resolutions.csv` (two dates are to the month only); the worklist had them as `blocked_unverified`. On 2026-12-16, `data/processed/contested_projects.csv` still shows `blocked_unverified` for them. The eighth, a solar array in the Town of Madrid, New York (S26P-4181), is logged as disputed in `data/review/verification_log.csv`. Both readers found a plant that matches it operating in the federal plant inventory (EIA-860M), while the record labels it `blocked_unverified`. They differed on whether its capacity matches the record.

For three of the 7, the last decision on record is local: a town planning board denial (Mount Pleasant, New York), a city planning commission rejection (Findlay, Ohio) and a county referendum that kept a wind ban (Crawford County, Ohio). In the other four, the developer withdrew from the state process. One of those (Mad River Wind Farm) rests on the New York Siting Board's closure notice and the developer's withdrawal letter, both read in the docket. For two Ohio projects, readers found the board's case number in newspaper reports, but the docket refused the read, so the withdrawal filings themselves were not read. Access differs by state:

- New York: the status list at dps.ny.gov opens. It covers only cases since 2021. Case pages and their PDFs on documents.dps.ny.gov opened to a plain request, while the search page answered 403 once.
- Ohio: the Ohio Power Siting Board's docket (dis.puc.state.oh.us) shows an image check (a bot check) to cloud sessions. A unit that only the docket would settle ends as `blocked` and goes to Price's Mac. Never try to get past a bot check.

The second run (also 2026-12-16) added Michigan, Minnesota, Wisconsin, Illinois and California, three projects each. Price approved the five states. Both readings agreed on 6 of the 15 projects, and each now has a resolution row. Three of the 6 change the published record. Two projects labeled blocked were approved: S26P-3962 in Illinois, by the Winnebago County Board, and S26P-4076 in Michigan, by a consent judgment in St. Clair County Circuit Court after a township denial. One Minnesota project labeled pending received its state site permit (S26P-4367). The other three confirm the record's label with a dated document. Eight are logged as disputed. In seven of them the readers read the same outcome but marked differently whether a field matched the record, so the blind-reviewer's instructions now state the same rule for the `outcome` and `event_date_text` fields as the outcome-reader's. In the eighth (S26P-4358, a Wisconsin wind farm), the readers differ on the outcome itself. One project (S26P-3886, a pumped storage plan under the federal energy regulator) could not be read a second time.

Few of these 15 projects went through a state docket: most were decided by a township, city or county, and none of the Michigan or California projects used the newer state routes. Access in this run:

- Michigan: the MPSC portal is a script-driven page.
- Minnesota: eDockets answers 403, but the PUC's project pages (puc.eip.mn.gov) open and give docket numbers. The filings they link answer 403.
- Wisconsin: the PSC records system answers 403.
- Illinois: no state body sites generation, so the readers used county minutes and news.
- California: the Energy Commission's docket log opens.
