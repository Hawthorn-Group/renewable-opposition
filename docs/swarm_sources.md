# Sources for the swarm: what was screened and what comes next

**Status:** December 16, 2026. Price asked for more datasets and methods like (L)SAGE (the local election part of the SAGE dataset) that the swarm harness can take in and break down into county inputs. The swarm harness (`docs/swarm_method.md`) splits one sourcing job into many small tasks that workers run in parallel. This page ranks what was screened. It serves Build-Out goals R3 (project universe and decision dates), R4 (inputs to the Renewable Headwind Model, `docs/headwind_model.md`; Headwind inputs for short) and R5 (intake).

## What counts as a good source

A source fits the swarm when it meets five tests:

1. It is public, and its license allows reuse in a public repository (CC0, public domain or CC BY).
2. It places each record in a county, or in a place or point that maps to a county.
3. Each record has a date, so a backtest never reads a year it is tested on.
4. It splits into units (states, years or archive files) that a worker can fetch and check alone.
5. It covers places the same way whether or not this repository's own sources looked there.

No new Headwind input goes straight into the model. Each input below is a plug-in in `config/headwind_inputs.json`, and the weekly promotion rule (`scripts/headwind_promotion.py`, the check that decides whether an input enters the model) trials it. Race and ethnicity variables stay out by policy.

## Built on December 16, 2026

| Source | License | What it adds | How it runs |
|---|---|---|---|
| LocalView Public Meetings Database (Barari, Simko and Reece; Harvard Dataverse, doi:10.7910/DVN/NJTBEM) | CC0 1.0 | About 309,000 local government meetings posted to YouTube, 2008 to 2026, each with its auto-generated transcript. The job finds the siting meetings (meetings where solar, wind or battery storage came up near a moratorium, ordinance, setback, permit or rezoning). | Swarm job `localview-meeting-mentions`: one unit per transcript archive (three, about 5.5 GB in all), streamed and never saved. `config/localview.json` pins the release and the search terms. |
| Stokes, Franzblau, Lovering and Miljanich, "Prevalence and predictors of wind energy opposition in North America", PNAS 2023 (replication data, doi:10.7910/DVN/LE2V0R) | CC0 1.0 | 1,184 U.S. wind projects from 2000 to 2016, each coded for opposition from news articles. The authors code 197 as opposed. They applied one coding rule in every place, so the file records opposition in places this repository has not looked. | One small file, so no swarm: `scripts/build_headwind_stokes.py`. |

Outputs:

- `data/reference/localview_county_years.csv`: per county and year, the meetings, the meetings with a transcript, and the meetings that name each technology or a siting topic.
- `data/reference/localview_siting_meetings.csv`: every siting meeting, with its date, body, county, video link and one short snippet. Each row is a lead to read. Auto-captions make errors, so a row is never a finding.
- `data/reference/stokes_wind_projects.csv`: the projects, without the file's tract demographic columns.
- Two proposed Headwind inputs: `localview_siting_share` (the county's share of transcribed meetings with a siting mention, through the year before the request) and `stokes_wind_opposed` (opposed wind projects through the year before the request).

First run (December 16, 2026): of the about 309,000 meetings, the merge step placed the 253,508 that carry a date and a known place in 589 counties, and 1,313 of them are siting meetings. 499 counties have at least 20 transcribed meetings, the minimum for a share. In a sample of 15 siting meetings read by hand, about 9 held siting business (special use permits for solar farms, wind setbacks, storage permits) and the rest were noise (a backyard array, a power line). Each count is a floor: a meeting counts only when it was posted with a transcript and the captions caught the search words. LocalView covers about 990 places, most of them cities and suburbs, so most rural counties have no value. The promotion rule decides whether the input adds anything where it exists. The Stokes file ends in 2016, so later requests read the 2016 count.

The Stokes file also checks county coverage (goal R2). In 29 counties it codes a wind project as opposed, while this repository records no conflict and no enacted restriction and has not examined the county (examined: the county has a published record or a reviewed negative check, a search of its codes, minutes and news that found no restriction). Those counties are a short list for the next county sweep.

## Built later on December 16, 2026

The Form EIA-860 annual files for 2011 to 2024 (public domain; https://www.eia.gov/electricity/data/eia860/) now run as the swarm job `eia860-history`, one unit per report year. The job writes `data/reference/eia860_plant_history.csv`, which gives each solar, wind or battery storage plant the report ever listed as proposed, with how its status moved, its outcome and the year of that outcome. It also writes a proposed Headwind input, `eia860_canceled` (plants canceled or dropped in the county through the year before the request). The first run found 6,982 plants that were ever proposed: 4,786 have operated, 1,604 are still proposed in the 2024 file, 527 are canceled and 65 dropped out of the report. A drop is not a confirmed cancellation, because an owner can stop reporting or renumber a plant. The report gives no reason for a cancellation, so these counts are not opposition outcomes. `docs/swarm_method.md` describes the job. The files for 2001 to 2010 are in .dbf and .xls formats, which need a reader this repository does not pin yet.

## Next, in order

| Rank | Source | License | Goal | Why it is next | Effort |
|---|---|---|---|---|---|
| 1 | State siting dockets (for example the Ohio Power Siting Board, Minnesota eDockets, Illinois and Virginia commission dockets) | Public records | R3, R5 | Dated applications, decisions and public comment counts for large projects, in the states that site them. | Built 2026-12-16 as the agent job `state-siting-dockets`, one unit per project, for New York and Ohio, then Michigan, Minnesota, Wisconsin, Illinois and California (`docs/swarm_method.md`). A new state is one entry in `config/state_dockets.json`. Ohio's docket shows cloud sessions an image check (a bot check), so units that only it would settle end as `blocked` and go to Price's Mac. |
| 2 | NEPATEC 3.0 (PNNL; https://huggingface.co/datasets/PNNL/NEPATEC3.0) | CC0 | R3 | Federal environmental review (NEPA) documents for 81,347 federal projects, with dated decisions, for projects on federal land or with federal permits. | Hugging Face asks each user to accept terms and share contact details first, so Price accepts them once and adds a token. |
| 3 | Lerner, "Local power" (Review of Policy Research 2022; doi:10.7910/DVN/ZXHGVG) | CC0 | R1, R2 | 1,603 counties in 23 states with each county's wind ordinance status, setback and the source read, about 2020. It has no adoption years, so it cannot date rules. It can list rules to read and counties checked about 2020. | One file. |
| 4 | LBNL state renewable portfolio standard data and the RAP and CATF state siting inventory | Public | R4 (`state_policy`) | Dated state policy, to separate policy from grid in the state withdrawal share. | Small files; no swarm. |
| 5 | BLS county unemployment and Census population estimates, by year | Public domain | R4 (`local_economy`) | Yearly values instead of 2020 to 2024 values. | Small files; no swarm. |
| 6 | LayerCake, OpenStreetMap US's weekly Parquet files of buildings, roads and settlements (https://openstreetmap.us/our-work/layercake/) | ODbL | R3, R4 (project part) | Homes and roads near each contested project or queue request. Each file shows the map as it is today, and buildings rarely carry a date, so the value is static and counts homes built after a request; it must be marked static and pass the promotion rule. It has no power layers, and it is not a basemap, so it does not change the maps (they already draw OSM through `basemap.js`). | DuckDB reads one box per project from the remote Parquet; no swarm needed. |
| 7 | LBNL interconnection cost studies (https://emp.lbl.gov/interconnection_costs) | Check the license first | R4 (`grid_cost`) | Grid cost by request. | License first. |

Screened and set aside:

- DistrictView (school board meetings, the LocalView team, CC0): school boards do not site energy projects.
- Yale Climate Opinion Maps (county estimates): downloads come under Yale's own terms of use, and the values are model estimates. Not before Price reads the terms.
- Cooperative Election Study: too few respondents in most counties.
- GeoLibre and the OSINT tools list were screened earlier; they are not data.

## Method note

Both new sources follow the (L)SAGE pattern: one config file pins the release, a worker with `--selftest` reads it, and a merge step writes the committed tables with their citation. The LocalView worker is in this repository, not shared with data-centers, because only this repository runs it today. It reads its topic words from `config/localview.json`, so data-centers can share it later with its own terms, through the same lock as `scripts/swarm.py`.

Citations:

- Barari, Soubhik, and Tyler Simko. "LocalView, a database of public meetings for the study of local politics and policy-making in the United States." Scientific Data 10 (2023): 135. Barari, Soubhik; Simko, Tyler; Reece, Mason. "LocalView Public Meetings Database." Harvard Dataverse, https://doi.org/10.7910/DVN/NJTBEM.
- Stokes, Leah C., Emma Franzblau, Jessica R. Lovering, and Chris Miljanich. "Prevalence and predictors of wind energy opposition in North America." PNAS 120 (2023): e2302313120. Replication data: https://doi.org/10.7910/DVN/LE2V0R.
