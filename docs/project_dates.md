# Project dates

Build-Out goal R3. Price, 2026-12-18: "To test it honestly, the model has to see each project as it looked when it was proposed, before anyone knew how it would end."

A project model needs two dates for each contested project:

1. **When the project was proposed.** The model may then use only conditions from before that date. If a county passed its ban in 2024 because of a 2023 project, an undated record lets the ban "predict" the project that led to it.
2. **When the outcome was decided.** The model can then be tested on later years it has not seen, the way the county score is tested now.

`scripts/project_dates.py` builds both dates for every contested project and writes them to `data/reference/project_dates.csv`, with the coverage in `data/reference/project_dates_report.md`. The file is internal. It changes no published record and no page.

## Where each date comes from

| Date | Source, in order | Rule |
|---|---|---|
| `proposed_date` | the first request date of the project's agreed Queued Up requests (a strong match in `data/reference/queue_matches.csv`); a date two readings agreed on (`data/review/project_date_resolutions.csv`) | the earliest of the two. Each is a date by which the project was public, so the earlier one is the better bound. |
| `decision_date` | the published `resolution_date` (the date of the event the outcome review read); a date two readings agreed on | the published date when it gives a month or a day; otherwise the agreed reading. The agreed reading also replaces a published date more than 62 days away from it (see "When the two decision dates differ"). A reading counts only when its decision has the published outcome's direction (blocked, advanced, restricted). |

Only a month or a day counts as a date. A bare year cannot place a project before or after a ban passed in the same year. A queue withdrawal or operation date is kept beside the project as a bound (`queue_last_withdrawn_date`, `queue_first_operational_date`), never as a decision date. No date is ever inferred.

A project is flagged (`flag`) when its decision date falls before its proposal date, when a reading found a decision in the other direction from the published outcome, or when the switch described below is off and the two decision dates differ by more than 62 days. A project whose decision date falls before its proposal date is left out of the models; the other flags are prompts for a fresh reading.

### When the two decision dates differ

Two readers opened a document that gives the decision, so their agreed date replaces a published date more than 62 days away from it. Of the first 18 dates replaced (2026-12-30), six came from the federal plant inventory and two from a later state supreme court ruling, and every new date is earlier. The change is made only in `project_dates.csv`, and the published record keeps its own date.

- `record_decision_date` and `record_decision_url` keep the published date and its source. `decision_note` says why it was replaced.
- A reading of construction or operation that is later than the published date replaces nothing, because the project was approved before then.
- A reading in the other direction (blocked against advanced, for example) replaces nothing, and the project stays flagged.
- To put every published date back, set `reading_replaces_record` to `false` in `config/project_dates.json` and run the script again.

## The reading

`data/review/project_date_worklist.csv` lists every project still missing a date: decided projects first (confirmed before unverified), then pending ones, which need only a proposal date. Each project is read twice, as `docs/AGENT_REVIEW.md` requires:

1. `python scripts/project_dates.py card <id>` writes the card: the project as published, which dates it needs (`needs`), and any queue dates already known. It never holds a reading.
2. An `outcome-reader` drafts from the card and a `blind-reviewer` reads the same card on its own. Neither sees the other.
3. `python scripts/project_dates.py apply <draft> <review> >> data/review/verification_log.csv` writes a resolution row for the parts both agree on and logs the run. A disputed part goes to a fresh pair of readings in a later run, never to a person.

The slash command `/date-projects` runs these steps.

A reading here never changes a project's outcome. When both readings agree on a decision that the record lists as undecided or unverified, `scripts/verification_worklist.py` puts the document they opened in the outcome worklist's `located_url`. The next outcome reading starts there and asks a different question: does the decision still stand? The first run of that check (2026-12-29) covered 78 projects. A lawsuit, a later permit or a page that could not be read left about one in five without a settled outcome.

### Agreement

- **Proposal dates** agree when they lie within 365 days of each other (`proposed_tolerance_days`). Readers may find different early documents (a lease campaign in one, the application in the other), and both dates are true bounds, so the earlier is written. Further apart, the two readings may describe two proposals, and the part stays open.
- **Decisions** agree when both readings give the same `decision_status`. For a decided project the dates must also lie within 31 days (`decision_tolerance_days`): a vote and the written order of the same decision. The earlier is written, or the more precise when the two share a month. Both readings saying `pending` settles that the project has no decision yet.

### Reading rules (for the outcome-reader and the blind-reviewer)

The card's `queue` is `project_date`. Write a packet in the card's `expect` shape and run `python scripts/project_dates.py check <packet>` until it prints nothing.

- **Find documents yourself.** Look for the acting body's own record first: the county or township minutes, the zoning or planning file, the state siting docket (for example a public utility commission or siting board case with its filing date), a court record. Local news and the developer's own announcements come next. Never cite a tracker (the Sabin Center report, a database, a list) for a date; the card's `source_url` is often one, and it is where to start looking, not a source.
- **`proposed_date`** is the earliest date a document you opened shows the project in public: an application filed, a hearing notice, a developer's announcement, a news story about the proposal, a lease campaign reported in the press, a state siting filing, or an interconnection request the document names. Give the date the document states, as `YYYY-MM-DD` or `YYYY-MM`. If the earliest document says only "in 2019", look for a more precise one; a bare year is not a date here, so leave the part blank and say why in `note`. Do not use the card's queue dates as your answer: they are already counted.
- **`decision_status` and `decision_date`**: the event that settled what became of the project, and its date. `blocked` is a denial, a withdrawal or cancellation, a lost appeal or a court ruling that ended it. `advanced` is an approval, a permit, construction or operation. `restricted` is an approval with conditions the project could not meet as proposed. `pending` means the documents show no decision yet (give no date). `unclear` means the documents conflict. Use the date of the decision itself (the vote, the order, the withdrawal letter), not the date of a later story about it. Never judge the outcome against the record; say in `note` what the document states.
- Each date needs its own `url`, `access` (`opened` or `archived`; search-result text is not a reading), `source_kind`, `event` from the card's lists, and the verbatim `quote` that states it. One document may serve both dates.
- `result` is `read` when you read a document for at least one part. If nothing opens, `not_read` with every attempt; if nothing is found, `nothing_found` with what you searched.
- No em dash anywhere. Never try to get past a bot check: list it in `attempts` and move on.

## What this unlocks

- The landmark model (`scripts/landmark_model.py`) reads its announcement and decision dates from `project_dates.csv` (amendment of 2026-12-18 in `config/landmark_registration.json`).
- The project universe (the contested projects beside every interconnection request) takes each contested project's proposal date from here.

## Coverage

See `data/reference/project_dates_report.md`, rewritten on every data build.
