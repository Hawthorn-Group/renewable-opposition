# Detection audit: how many local rules does the record miss?

The record finds local solar, wind, and storage rules through national trackers, news, and county sweeps. None of those can say what all of them miss, and `docs/coverage_audit.md` only compares two trackers with each other. This audit measures the gap directly. It draws counties at random, searches each one by the same fixed steps without looking at the record, and then checks how many of the rules it found the record already held.

The latest result is in `docs/detection_audit_report.md`. The design was committed before the first county was searched (`config/detection_audit.json`), so the question and the counting rules could not be fitted to the answer.

## How it works

1. **Sample.** Every county is placed in one of five equal groups by population, and 40 counties are drawn from each. The order alternates between the groups, so a run that stops early is still balanced. The first stage searches the first 100.
2. **Search.** A `detection-auditor` agent runs the same searches of the web, local codes, and meeting minutes in every county. It also searches up to four of the county's towns, cities, and zoning townships, picked at random, because many rules are made below the county.
3. **No view of the record.** The agent's lane refuses the record's files, and the agent is told to avoid the trackers the record is built from.
4. **Second reading.** A `blind-reviewer` opens the source of every rule found. Only rules it confirms are counted.
5. **Comparison.** `scripts/detection_audit.py report` compares the confirmed rules with a copy of the record frozen on the day the audit was registered. Rules added to the record later do not change the result.

`/audit-detection` runs all five steps.

## What counts as a rule the record held

A rule the audit found counts as held only if the record has a rule from the same government, for at least one of the same technologies, and of the same family: a moratorium or ban, or a siting limit (a setback, a height, size, or noise limit, or districts where the use is prohibited). When both moratoria are dated, the dates must fit as well.

A rule counts when it was in force on 2026-06-30, however old it is, or was enacted from 2023 on and has since ended. Newer rules are logged and left out, because the record has not had time to find them.

## What changed from the data center audit

The design comes from the data center platform, which ran the same kind of audit on 400 counties. Three of its rules would have given wrong numbers here.

| Data center audit | Here | Why |
|---|---|---|
| A rule matches only within 90 days of its date | Dates decide only between two dated moratoria | About nine in ten rules on this record carry no date |
| Only rules enacted since 2023 count | Rules in force count, whatever their age | Wind and solar rules go back to the 2000s |
| Governments of 5,000 people or more are searched | Towns, cities, and zoning townships are drawn at random, whatever their size | Renewables rules are often made by small townships |

The tests of the forecasting model on the audit's findings were not brought over. They need a larger sample.

## Limits

- The audit misses rules too. Many code publishers refuse automated readers, and small places often post nothing online. The share the record held is therefore a share of the rules this search could find, not of all rules.
- Rules that are easy to find are easy for both. The estimate of how many counties have a rule assumes the two lists are independent, so the true number is probably higher.
- A match says the record knew of that government's rule. It does not say the record has the right numbers or the right date.
- The result describes the record. It says nothing about why a county makes rules.
- Rules cluster. One county, Herkimer in New York, holds 16 of the 82 missed rules, most of them short moratoria that three small towns renewed. The interval for the weighted share allows for this, because it is worked out by redrawing whole counties and so keeps each county's rules together. The intervals in the report's tables treat each rule as separate, so they are too narrow (the figures are less certain than they look).
- A rule the record holds under the other family counts as missed. In Traverse County, Minnesota, for example, the record has a wind ban and the audit found a wind zoning restriction.

## The first stage

The first stage ran on 2026-12-27. The auditors for the last 19 counties ran out of web searches (a session allows 1,000), so new auditors finished those counties later the same day, starting from the earlier notes.

Before the comparison was run, one confirmed rule (St. Croix County, Wisconsin) was marked `unknown` and left out, because its source takes effect on 2026-09-01 and does not show what applied on 2026-06-30.

One auditor read a Maury County, Tennessee, file with a second tool after the first got a bot check. The instructions now forbid this. The agent's rule on `robots.txt` was also added after the first stage, so its auditors did not check that file.

The rules for Franklin County, Iowa, were read by sending a browser's name to a site that refuses automated readers. That is not allowed either. The first-stage result still counts those rules, but none of them was added to the record.

What became of the missed rules is in `docs/county_checks/2026-12-28_detection_audit_rules.md`. Adding them does not change the result, which compares the audit with the record as it stood on 2026-12-27.
