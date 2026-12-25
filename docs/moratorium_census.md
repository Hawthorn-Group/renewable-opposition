# Local governments with a solar, wind or storage moratorium or ban on record

This page explains two files that `scripts/moratorium_census.py` writes on every build. `data/processed/moratorium_census.csv` counts the local governments with a moratorium or ban on solar, wind or battery storage on record, at any status, by technology and state. `data/processed/moratorium_census_jurisdictions.csv` lists those governments, each with the ids of the records behind it.

The headline figures elsewhere in this repository count instruments (one ordinance or moratorium each, however many technologies it covers). This census counts the same record by local government. The design comes from `scripts/moratorium_census.py` in the data-centers repository (added there on December 15, 2026). The status names, their order and the names of the shared columns are the same in both repositories' `moratorium_census.csv`, so either repository can read the other's file.

## What is counted

A local government is a county (or parish), city, town, township or village. It counts once, however many moratoria, bans, renewals or technologies it has on record. The script reads the restrictions in `restrictions.csv` and the rules that no longer apply in `ended_restrictions.csv`, and keeps those whose `restriction_type` is `moratorium`, `ban` or `ban_or_moratorium`. Rules on data centers alone are left out, and so are state laws. So are setbacks and height limits, even strict ones.

Each government takes the first status in this table that fits its records:

| Column | What it means |
|---|---|
| `adopted` | at least one rule has the status active or extended. This includes the `lapsed_unconfirmed` governments below, whose rules may no longer be in force |
| `expired` | at least one rule has ended (expired, lifted, replaced or rescinded), and none is active or extended |
| `proposed` | a rule is pending, and none is recorded as adopted or ended |
| `not_adopted` | every proposal with a recorded status was voted down or withdrawn |
| `unknown` | no one has settled from a source whether the rule still applies |

Three more columns qualify the count:

| Column | What it means |
|---|---|
| `lapsed_unconfirmed` | adopted governments whose every adopted rule has passed its own end date, with no extension read. Subtract these from `adopted` before quoting what is in force today |
| `multi_sector` | governments whose every rule here also covers data centers. Subtract these for a renewables-only figure |
| `unmatched` | governments with no single match in the Census list of governments |

The `technology` column is `all` when a government is counted once across technologies. The solar, wind and storage rows can add up to more than the `all` row, because one government can restrict two or three of them. The row with the state `US` is the national total.

On December 22, 2026 the record held 647 local governments with a moratorium or ban at any status: 471 adopted, 114 expired, 13 proposed, and 49 unknown. The 647 is not a count of rules in force today. Of the 471, 34 are `lapsed_unconfirmed`. In 77 of the 647, every rule also covers data centers. Of the 647, New York has the most (150), followed by Michigan (51) and Pennsylvania (42).

## How one government is told from another

Two towns in a state can share a name, and one town can appear in the record under two names (for example, "Birch" and "Town of Birch"). The script matches each name to its Census code with `scripts/geoid_match.py`, the rule the database already uses. That rule uses the name, the kind of government and the county, and it leaves the code blank when no single government fits. On December 22, 2026 it matched 634 of the 647. A name that it cannot match is counted by its state, name, kind and county. If exactly one matched government in the same county has that name and a compatible kind, the two are counted as one.

## Limits of the count

- Every count is a floor on the governments that have acted, not a count of rules in force today. It covers what the sources recorded and what a reader found, so a state with few governments may have been searched less.
- `not_adopted` is 0 because the published record holds no proposal recorded as voted down or withdrawn. It does not mean that there were none.
- One record can name several governments (eleven Ohio townships are named together). They count as one government, which lowers the count. If two records name the same group differently, the group counts twice: Caledonia, Essex and Orleans counties in Vermont do.
- Most records behind the count have not been checked against the ordinance or the minutes that adopted it. The `verification` column in `restrictions.csv` and `ended_restrictions.csv` says which have.
- The count is not a rating of any place, and it does not enter the Renewables Record Score or the Renewable Headwind Score.

The data-centers file has one column that this one leaves out, `town_unrecorded`. It counts records that do not name their town, and every record here names its jurisdiction.
