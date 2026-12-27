# Detection audit: how many local rules does the record miss?

The record finds local solar, wind and storage rules through national trackers, news and county sweeps. None of those can say what they all miss, and `docs/coverage_audit.md` only compares two trackers with each other. This audit measures the gap directly. It draws counties at random, searches each one by the same fixed steps without looking at the record, and then checks how many of the rules it found the record already held.

The latest result is in `docs/detection_audit_report.md`. The design was committed before the first county was searched (`config/detection_audit.json`), so the question and the counting rules could not be fitted to the answer.

## How it works

1. **Sample.** Every county is placed in one of five equal groups by population, and 40 counties are drawn from each. The order alternates between the groups, so a run that stops early is still balanced. The first stage searches the first 100.
2. **Search.** A `detection-auditor` agent runs the same web searches, code searches and minutes searches in every county. It also searches up to four of the county's towns, cities and zoning townships, picked at random, because many rules are made below the county.
3. **No view of the record.** The agent's lane refuses the record's files, and the agent is told to avoid the trackers the record is built from.
4. **Second reading.** A `blind-reviewer` opens the source of every rule found. Only rules it confirms are counted.
5. **Comparison.** `scripts/detection_audit.py report` compares the confirmed rules with a copy of the record frozen on the day the audit was registered. Rules added to the record later do not change the result.

`/audit-detection` runs all five steps.

## What counts as a rule the record held

The same government must have a rule on record for at least one of the same technologies, and of the same family: a moratorium or ban, or a siting limit (a setback, a height, size or noise limit, or districts where the use is prohibited). When both moratoria are dated, the dates must fit as well.

A rule counts when it was in force on 2026-06-30, however old it is, or was enacted from 2023 on and has since ended. Newer rules are logged and left out, because the record has not had time to find them.

## What changed from the data center audit

The design comes from the data center platform, which ran the same kind of audit on 400 counties. Three of its rules would have given wrong numbers here.

| Data center audit | Here | Why |
|---|---|---|
| A rule matches only within 90 days of its date | Dates decide only between two dated moratoria | About nine in ten rules on this record carry no date |
| Only rules enacted since 2023 count | Rules in force count, whatever their age | Wind and solar rules go back to the 2000s |
| Governments of 5,000 people or more are searched | Governments are drawn at random | Renewables rules are often made by small townships |

The tests of the forecasting model on the audit's findings were not brought over. They need a larger sample.

## Limits

- The audit misses rules too. Many code publishers refuse automated readers, and small places often post nothing online. The share the record held is therefore a share of the rules this search could find, not of all rules.
- Rules that are easy to find are easy for both. The estimate of how many counties have a rule assumes the two lists are independent, so the true number is probably higher.
- A match says the record knew of that government's rule. It does not say the record has the right numbers or the right date.
- The result describes the record. It says nothing about why a county makes rules.
