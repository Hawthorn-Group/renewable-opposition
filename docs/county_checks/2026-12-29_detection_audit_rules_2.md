# More rules the detection audit found, added to the record (2026-12-29)

The second stage of the detection audit (`docs/detection_audit_report.md`) confirmed 26 local rules that the record lacked. This pass went back to their sources to add them. A `county-examiner` drafted each row from the document, a `blind-reviewer` that had not drafted it checked every value, and the session wrote the rows to `data/review/queue.csv` under the source `detection_audit_2026-12-29`.

Of the 26 rules, 22 are now recorded. The other four have no adopted text or minutes that could be read, and they are listed below. Four more rules came out of the same documents, so the pass wrote 26 rows. Of these, 23 are in force and will be published on the next build, and three pauses have ended.

## Rows written

| State | Government | Technology | Mechanisms | Adopted | Result |
|---|---|---|---|---|---|
| IL | Cumberland County | battery storage | height limit | 2025-07-08 | in force, will be published |
| IL | Cumberland County | solar | setback, height limit | 2026-11-10 | in force, will be published |
| IL | Cumberland County | wind | setback, shadow flicker limit | 2026-11-10 | in force, will be published |
| IN | Benton County | wind | setback, noise limit, zoning restriction | 2007-03-20 | in force, will be published |
| IN | Jefferson County | wind | setback, noise limit, shadow flicker limit | 2023-04-06 | in force, will be published |
| IN | Jefferson County | solar, battery storage | moratorium | 2024-09-19 | ended, recorded and not published (2025-09-18) |
| KS | Geary County | wind, solar, battery storage | moratorium | 2026-06-22 | in force to 2027-06-22, will be published |
| KS | Halstead city, Harvey County | battery storage | ban | 2025-11-04 | in force, will be published |
| MA | Pittsfield city, Berkshire County | battery storage | zoning restriction, cap on area, height limit | not stated | in force, will be published |
| MA | Savoy town, Berkshire County | solar | setback, cap on project size, height limit, noise limit | 2017-06-30 | in force, will be published |
| MA | Savoy town, Berkshire County | wind | ban | not stated | in force, will be published |
| MI | Clayton Township, Arenac County | solar, wind | setback, height limit, noise limit, cap on project size (wind) | not stated | in force, will be published |
| MN | Lake County | wind | setback, height limit, zoning restriction | 2008-12-17 | in force, will be published |
| NC | Anson County | solar, wind | zoning restriction (wind), setback (solar), noise limit (wind), shadow flicker limit (wind) | 2024-05-07 | in force, will be published |
| NC | Orange County | solar | zoning restriction, height limit | 2012-11-08 | in force, will be published |
| NC | Carrboro town, Orange County | solar | zoning restriction | 2017-06-27 | in force, will be published |
| ND | Williams County | solar, battery storage | moratorium | 2026-01-20 | in force to 2027-06-15, will be published |
| ND | Williams County | wind | setback | 2026-07-21 | in force, will be published |
| NE | Nance County | wind | setback, noise limit | 2023-11-28 | in force, will be published |
| NY | Thurston town, Steuben County | solar | moratorium | 2024-05-15 | ended, recorded and not published (2025-02-14) |
| NY | Thurston town, Steuben County | solar, battery storage | ban (battery storage), setback (solar), noise limit (solar), cap on area (solar) | 2025-01-22 | in force, will be published |
| NY | Putnam town, Washington County | battery storage | moratorium | 2026-03-12 | ended, recorded and not published (2026-10-02) |
| PA | Susquehanna County | wind | setback, noise limit | 2008 | in force, will be published |
| PA | Susquehanna County | battery storage | setback, height limit, noise limit | 2026-04-08 | in force, will be published |
| TN | Fayette County | solar | setback, height limit, zoning restriction | not stated | in force, will be published |
| TX | Tyler city, Smith County | battery storage | zoning restriction | 2023-12-13 | in force, will be published |

The Cumberland County solar and wind ordinances and the Williams County wind rule were adopted after 2026-06-30, so the audit does not count them. The Thurston solar and storage law was not an audit finding. It is the law that ended the town's pause.

## Correction to a published record

Williams County, North Dakota, changed its wind setback on 2026-07-21, from 1,400 feet to one mile from an occupied or seasonally occupied residence. The older rule (`nrel:wind:38105`) is now marked as lifted on that date, and the one-mile rule takes its place. Two readers agreed on the date from the county's zoning page.

## Points on the rows

- Geary County, Kansas: the minutes show the vote and the 12-month term. The technologies covered come from the unsigned draft in the same meeting's agenda packet. The end date is worked out from the term.
- Williams County, North Dakota: the pause on solar and battery storage is read from the county's web pages, not from the resolution.
- Putnam, New York: the end date is six months from the state filing date of 2026-04-02. The state's filings show no extension. The town filed permanent battery storage rules on 2026-09-18 (Local Law 6 of 2026), which are still a lead (`q_4d63b1d7a1`).
- Pittsfield, Massachusetts: the city's battery storage guidelines say they are part of the zoning ordinance but show no vote or date. The zoning section itself (4.331) was not read.
- Savoy, Massachusetts: the bylaws do not date the wind ban. The date of the solar rule may be the state's approval and not the town vote. The posted copy was printed in March 2024.
- Tyler, Texas: the copy read was last amended in September 2024.
- Benton County, Indiana: the date is that of the whole code. The posted edition runs to 2009-05-19.
- Clayton Township, Michigan: the posted ordinance leaves its number and adoption date blank.
- Susquehanna County, Pennsylvania: both rules sit in the county subdivision and land development ordinance. Which municipalities it covers was not checked.

## Confirmed rules that could not be added

| State | Government | Technology | What is missing | Address |
|---|---|---|---|---|
| KS | Harvey County | solar, wind | The 2023 pause and the November 2023 ban rest on news reports. The county's site bars automated readers. | https://www.harveycounty.gov/ |
| OH | Van Wert County | solar | The county posts notices of Senate Bill 52 meetings for its townships, but not the resolutions. | https://www.vanwertcountyohio.gov/government/county_commissioners/index.php |
| LA | Vernon Parish | solar | Only a draft shows the 2025 ordinance. The minutes of 2026-10-23, when a stricter version was on the agenda, are not posted. | http://www.vppjla.com/?page_id=92 |

## Leads

- Harvey County, Kansas, was reported to have paused battery storage in 2025. This was seen only in search results.
- Vernon Parish, Louisiana, paused solar farms from 2026-08-10 to 2026-10-23, by news reports. The minutes are not posted.
- Westtown Township, Pennsylvania (a 10-acre limit on solar), and Clarksburg, Peru, and Cheshire, Massachusetts (a solar setback, a wind ban, and a wind setback), are known only from news reports or a press release.
- Ward County, North Dakota, approved a battery storage ordinance (2026-2) on 2026-12-01. Its text was not found.
- Marlboro County, South Carolina, amended its solar and wind ordinance in 2023 (818A), and that text was not found.
- Raymond, Maine, voted on a commercial solar ban on 2024-08-13, and Birmingham Township, Pennsylvania, is reported to bar principal-use wind and solar. The sites that hold both rules bar automated readers.
- Oswego City, New York: the length of the August 2026 extension of its pause is still not known. The city's site bars automated readers, and the state's filings show no extension. The filed law allows at most six more months, which would run to about 2027-02-21, ten days after the end date now on record.

## Access

No row rests on a page that refused a request or that bars automated readers. A few readers asked a site for a second page after a missing-page answer, or fetched several pages in one command, which this project's reading rules do not allow. Nothing in the rows depends on those requests.
