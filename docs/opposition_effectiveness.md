# Blocked share by decision year

This page describes `data/processed/opposition_effectiveness.csv` and its summary, `data/processed/opposition_effectiveness_summary.json`. `scripts/opposition_effectiveness.py` writes both on every build. Together they show, for the contested projects decided in each year, the share that ended blocked. The design comes from `opposition_effectiveness.py` in the data-centers repository. The file keeps that module's column names, table names and summary keys, so either repository can read the other's file.

## What is counted

Every contested project in this repository is a project that drew local opposition, so each one counts as opposed. A project counts as decided when its outcome is `blocked_confirmed` or `advanced_confirmed`. Unverified outcomes, pending projects and `restricted_conditional` projects are left out, so the blocked share compares only `blocked_confirmed` projects with `advanced_confirmed` projects.

For each year, a row gives the number of decided projects (`opposed_decided`), how many ended `blocked_confirmed` (`blocked`) and `advanced_confirmed` (`advanced`), and the blocked share (`blocked_share`, a fraction from 0 to 1). It also gives a range the true share likely falls in (`ci_low`, `ci_high`). This range is the 95% Wilson interval, a confidence interval for a share. The file holds two tables:

| Table | The year a project is counted in |
|---|---|
| `dated` | the year of its `resolution_date`, the date of the event recorded in the document read to settle the outcome |
| `proxy_year` | the same, or, for a decided project with no `resolution_date`, the first year in its `event_date_text` |

For a project with no `resolution_date`, the proxy year is the year opposition was reported. It can come before the decision. Each table starts at the first year with at least 5 decided projects.

The summary counts how many decided projects carry a decision date (`resolution_date`), by outcome. It also compares each year with the one before. It gives the change in the blocked share, with a range for that change (a 95% Newcombe interval). A change is reported only when, in both tables, its whole range sits above zero or below zero, and both tables agree on its direction. The current year (2026) is flagged as partial.

On December 15, 2026 the record held 109 `blocked_confirmed` and 98 `advanced_confirmed` projects. Of these, 103 and 95 carry a decision date. The `dated` table runs from 2012 to 2026. Two changes passed the test: a rise from 2012 to 2013 and a fall from 2025 to 2026, the second in a partial year.

## What the file does not say

The share describes recorded outcomes, and it is conditional on opposition being recorded. Every count is a floor: the records are what was visible enough to compile. The share is not evidence that opposition caused a decision, and it is not a forecast. Later years hold more records because the sources found more, and a decision date is missing more often for some outcomes than others. A year with few decisions has a wide interval. These figures do not enter the county record score or the Renewable Headwind Score.

## Parts of the data-centers version left out

Two parts of the data-centers module were left out. Its review list of blocked projects with no opposition linked does not apply here, because every contested project has opposition on record. Its yearly frozen copy of the project table is not built yet: `data/snapshots/manifest.csv` keeps a hash of `contested_projects.csv` on each build day, but not the rows.
