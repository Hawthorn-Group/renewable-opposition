# Rules the detection audit found, added to the record (2026-12-28)

The detection audit (`docs/detection_audit_report.md`) confirmed 82 local rules that the record lacked. This pass went back to their sources to add them. One `county-examiner` drafted each row from the source, a `blind-reviewer` that had not drafted it checked every value, and the session wrote the rows to `data/review/queue.csv` under the source `detection_audit_2026-12-27`.

| What became of the 82 rules | Rules |
|---|---:|
| In force, confirmed, and published on the next build | 30 |
| Ended, recorded, and not published | 13 |
| Drafted but held, because no posted document shows whether the pause has run out | 3 |
| The site bars or refuses automated readers | 21 |
| Only a news report supports the rule | 7 |
| The documents name a rule but not its limits, its vote, or its status today | 6 |
| Already published or already in the queue | 2 |

The pass wrote 49 rows, because three extensions of moratoria needed their own.

Two published records were also corrected. The Union County, South Dakota, wind setback came from a compiled database. The ordinance applies that setback only to non-commercial turbines and bars commercial ones, so the setback is held back and the ban takes its place. The Red Willow County, Nebraska, solar record showed a 2023 moratorium as in force. It ended on 2023-12-12, when the county board approved solar farm rules. A second reader opened both sources and agreed.

## Rows written

| State | Government | Technology | Mechanisms | Adopted | Result |
|---|---|---|---|---|---|
| AZ | Maricopa County | battery storage | setback | not stated | in force, will be published |
| CA | Mono County | solar, wind | zoning restriction | not stated | in force, will be published |
| CO | Fremont County | wind, battery storage | noise limit (wind), zoning restriction (battery storage) | 2024-12-10 | in force, will be published |
| GA | Chattahoochee Hills city, Fulton County | solar, wind | setback, cap on project area | 2021-10-05 | in force, will be published |
| GA | Commerce city, Jackson County | solar | zoning restriction, setback, height limit | 2026-06-15 | in force, will be published |
| IA | Lamoni city, Decatur County | solar, wind | zoning restriction | 2018-01-25 | in force, will be published |
| IA | O'Brien County | wind | setback | 2010-05-25 | in force, will be published |
| IA | O'Brien County | solar, wind | zoning restriction | 2016-04-26 | in force, will be published |
| IA | Paullina city, O'Brien County | solar, wind | zoning restriction | 2016-04-18 | in force, will be published |
| IA | Tama County | wind | moratorium | 2025-01-06 | in force, will be published |
| IA | Tama County | solar | moratorium | 2025-01-06 | in force, will be published |
| IA | Tama County | solar | moratorium | 2025-05-19 | in force, will be published |
| ID | Custer County | solar, wind, battery storage | moratorium | 2026-03-09 | ended, recorded and not published (2026-09-05) |
| ID | Jefferson County | solar | setback, height limit, zoning restriction | 2024-10-15 | in force, will be published |
| IL | Peoria County | wind | zoning restriction, setback, shadow flicker limit | not stated | in force, will be published |
| IL | Peoria County | battery storage | setback, height limit | not stated | ended, recorded and not published (2026-08-13) |
| IL | Warren County | solar, wind | setback, height limit, noise limit (solar), shadow flicker limit (wind), zoning restriction (wind) | not stated | in force, will be published |
| IN | Portland city, Jay County | battery storage | moratorium | 2025-05-19 | ended, recorded and not published (2026-09-21) |
| NC | Scotland County | solar | moratorium | 2024-02-05 | ended, recorded and not published (2024-04-05) |
| NC | Scotland County | solar | zoning restriction, setback, height limit | 2024-04-01 | in force, will be published |
| NC | Laurinburg city, Scotland County | solar, wind | zoning restriction, setback, height limit, noise limit (wind), shadow flicker limit (wind) | 2015-04-21 | in force, will be published |
| NE | Franklin city, Franklin County | wind | zoning restriction, setback, noise limit | 2019-05-07 | in force, will be published |
| NE | Red Willow County | solar, wind | moratorium | 2023-01-09 | ended, recorded and not published (2023-07-09) |
| NE | Red Willow County | solar, wind | extension | 2023-06-26 | ended, recorded and not published (2023-12-12) |
| NY | German Flatts town, Herkimer County | solar | moratorium | 2023-05-31 | ended, recorded and not published |
| NY | German Flatts town, Herkimer County | solar | moratorium | 2023-12-12 | ended, recorded and not published |
| NY | German Flatts town, Herkimer County | solar | moratorium | 2024-07-24 | ended, recorded and not published |
| NY | German Flatts town, Herkimer County | solar, wind | moratorium | 2024-09-25 | ended, recorded and not published |
| NY | German Flatts town, Herkimer County | solar, wind | moratorium | 2025-03-26 | ended, recorded and not published |
| NY | Little Falls town, Herkimer County | solar | moratorium | 2024-01-09 | ended, recorded and not published (2024-07-17) |
| NY | Little Falls town, Herkimer County | solar | moratorium | 2024-07-30 | ended, recorded and not published |
| NY | Little Falls town, Herkimer County | solar | moratorium | 2025-04-08 | ended, recorded and not published |
| NY | Little Falls town, Herkimer County | battery storage | moratorium | 2025-04-08 | ended, recorded and not published |
| NY | Little Falls town, Herkimer County | solar | moratorium | 2025-12-09 | held |
| NY | Little Falls town, Herkimer County | wind | moratorium | 2025-12-09 | held |
| NY | Little Falls town, Herkimer County | battery storage | moratorium | 2026-03-10 | in force, will be published |
| NY | Winfield town, Herkimer County | battery storage | setback, height limit, noise limit | 2022-07-13 | in force, will be published |
| NY | Winfield town, Herkimer County | solar | setback, height limit, cap on acreage | 2025-02-12 | in force, will be published |
| NY | Winfield town, Herkimer County | battery storage | moratorium | 2026-06-09 | held |
| OH | Ashtabula Township, Ashtabula County | solar | ban | 2010-11-10 | in force, will be published |
| OH | Plymouth Township, Ashtabula County | solar, wind | ban (solar), setback (wind) | not stated | in force, will be published |
| PA | Delaware Township, Northumberland County | solar, wind | setback, height limit (solar), noise limit | 2020-11-02 | in force, will be published |
| PA | Paupack Township, Wayne County | solar | zoning restriction, setback, height limit, cap on area | 2025-05-22 | in force, will be published |
| PA | Monroe Township, Wyoming County | solar, wind | setback, zoning restriction (wind), height limit (wind) | 2022-07-11 | in force, will be published |
| SD | Union County | wind | ban/prohibition | not stated | in force, will be published |
| TN | Maury County | solar, wind | zoning restriction, height limit (solar), cap on area (solar), setback (wind), noise limit (wind) | 2025-11-17 | in force, will be published |
| TN | Spring Hill city, Maury County | solar, wind | zoning restriction, setback (wind), shadow flicker limit (wind) | 2018-08-20 | in force, will be published |
| VA | Surry County | battery storage | setback, noise limit, height limit | 2025-04-03 | in force, will be published |
| WI | Yorkville village, Racine County | solar | setback, height limit | 2023-11-13 | ended, recorded and not published (2025-02-10) |

## Points on the rows

- Warren County, Illinois, still posts the wind setback recorded here, but a 2023 state law (55 ILCS 5/5-12020) probably makes it unenforceable.
- Surry County, Virginia, posts a marked-up copy of its battery storage rule under the name "Approved". No county minutes of the vote were found.
- The dates for Commerce, Georgia, and Laurinburg, North Carolina, are those of the whole code. Parts were adopted earlier or amended later.
- Two Little Falls, New York, pauses and one in Winfield, New York, run from a filing date that the towns have not posted. They need a second look once the November and December 2026 minutes are up.

## Rules a person would have to open by hand

These sites bar or refuse automated readers, or the only source is a news report. None of these rules was added.

| State | Government | Technology | Why | Address |
|---|---|---|---|---|
| IA | City of Albia, Monroe County | wind | the site bars automated readers | https://albiaiowa.org/wp-content/uploads/2024/07/City-of-Albia-Zoning-updated-2023.pdf |
| IN | Jay County | solar | news only | https://www.thecr.com/news/rules-approved-for-data-centers-and-battery-storage/article_d1e08843-27f1-4d1a-8ef3-742607be0bad.html |
| IN | Jay County | battery storage | news only | https://www.thecr.com/news/rules-approved-for-data-centers-and-battery-storage/article_d1e08843-27f1-4d1a-8ef3-742607be0bad.html |
| IN | Jay County | wind | news only | https://www.thecr.com/news/rules-approved-for-data-centers-and-battery-storage/article_d1e08843-27f1-4d1a-8ef3-742607be0bad.html |
| GA | Irwin County | solar | news only | https://www.thegeorgiavirtue.com/georgia-local-government/smother-them-into-submission-irwin-county-couple-sues-over-2000-acre-solar-project/ |
| GA | Irwin County | solar | the site bars automated readers | https://www.wwals.net/pictures/2026-08-31--irwin-county-commission-minutes-2025/2025-12-01--Minutes-December-01-2025-0002.pdf |
| GA | Irwin County | solar | the site bars automated readers | https://www.wwals.net/pictures/2026-08-18--irwin-county-commission-minutes-2025-2026/2026-06-01--Minutes-June-1-2026-0001.pdf |
| IA | City of Hartley, O'Brien County | wind | the site bars automated readers | https://www.hartleyiowa.com/pdfs/30/ord_zoningordinance2013.pdf |
| NJ | Franklin Lakes, Bergen County | solar | the site bars automated readers | https://ecode360.com/FR0465/document/198557657.pdf |
| IL | Village of Gurnee, Lake County | wind | news only | https://www.cbsnews.com/chicago/news/wind-turbine-prohibition-continues-in-libertyville |
| IL | Village of Grayslake, Lake County | wind | news only | https://www.cbsnews.com/chicago/news/wind-turbine-prohibition-continues-in-libertyville |
| IN | Washington County | solar | the site bars automated readers | https://www.washingtoncounty.in.gov/May%202025%20Commissioner%20Minutes.pdf |
| NC | Bladen County | solar | the site bars automated readers | https://www.farmflip.com/photos/394652/large-farm-recreational-tract-kelly-bladen-county-north-carolina-394652-file-el6ac1.pdf |
| NY | Columbia town, Herkimer County | battery storage | the site bars automated readers | https://townofcolumbiany.gov/vertical/sites/%7B24861145-D94D-4C05-9EA4-8E0A9CA2F226%7D/uploads/Local_Law_2022-01_BESS.pdf |
| NY | Columbia town, Herkimer County | solar | the site bars automated readers | https://townofcolumbiany.gov/vertical/sites/%7B24861145-D94D-4C05-9EA4-8E0A9CA2F226%7D/uploads/July_2024_Meeting_Minutes(1).pdf |
| NY | Columbia town, Herkimer County | wind | the site bars automated readers | https://townofcolumbiany.gov/vertical/sites/%7B24861145-D94D-4C05-9EA4-8E0A9CA2F226%7D/uploads/Town_Board_Minutes_June_2026.pdf |
| PA | Northumberland County | solar, wind | the site bars automated readers | https://northumberlandcountypa.gov/htdocs/wp-content/uploads/documents/planning/SALDOTotalOrdinance2026-08-06.pdf |
| PA | Damascus Township, Wayne County | solar | news only | https://news.yahoo.com/wayne-county-solar-farms-permit-092058533.html |
| AZ | Mesa, Maricopa County | battery storage | the site bars automated readers | https://public.destinyhosted.com/goodydocs/2026/CC/20260309_2188/2985_Attachment_B_-_BESS_Draft_Regulations_and_Comparison_Handout.pdf |
| AZ | Buckeye, Maricopa County | battery storage | the site bars automated readers | https://public.destinyhosted.com/goodydocs/2026/CC/20260309_2188/2985_Attachment_B_-_BESS_Draft_Regulations_and_Comparison_Handout.pdf |
| IA | Franklin County | wind (rules and a 2023 pause), solar and battery storage (rules), solar (2023 pause), battery storage (2023 pause) | the site refuses automated readers | https://www.franklincountyia.gov/ |
| NM | Chaves County, and the Roswell-Chaves zone | wind (two rules), solar and battery storage | the site refuses automated readers | https://chavescounty.gov/ |

The Franklin County, Iowa, rows were drafted and then dropped. That site refuses plain requests, and the reader had got in by sending a browser's name, which the web access rules forbid.

The audit's 27% result does not change. It compares the audit with the record as it stood on 2026-12-27, and it still counts the Franklin County, Iowa, rules.

## Leads

- The documents name a rule but give no limit for Franklin County, Nebraska (wind, 2020), or for Oregon, Preston, and Mount Pleasant townships in Wayne County, Pennsylvania (solar, 2023 and 2024).
- Irwin County, Georgia, listed a solar moratorium on its 2023 agendas, but no vote was found.
- Stark County, Illinois, approved new wind and solar ordinances on 2026-11-10. Their text was not found, so the 2023 limits were not drafted.
- Rules seen along the way and not yet drafted: German Flatts, New York (Local Law 3 of 2025, solar, storage, and wind), Portland, Indiana (Ordinance 2026-10, battery storage), and Custer County, Idaho (Ordinance 2026-04, large energy projects).

## Follow-up (2026-12-29)

The three pauses held above now have their dates. The copies filed with the New York Department of State carry a filing stamp, and each law takes effect on filing. By their own terms, the two Little Falls pauses (solar and wind) ended on 2026-12-15 and the Winfield battery storage pause ended on 2026-12-18. The towns have not posted their November and December 2026 minutes, so an extension is not ruled out. The three rows publish as lapsed and not confirmed.

Four rules that an earlier pass published on 2026-12-27 are now held. Halfmoon, Union, and Warrington townships in Pennsylvania were read on ecode360.com, and McHenry County, Illinois, on files.amlegal.com. Both sites bar automated readers. The townships' own sites point to the same code host, and the McHenry County site refuses automated requests. A person has to open these:

| State | Government | Technology | Address |
|---|---|---|---|
| PA | Halfmoon Township, Centre County | wind | https://ecode360.com/HA1360/laws/LF1147364.pdf |
| PA | Union Township, Berks County | wind | https://ecode360.com/UN1916/laws/LF1652913.pdf |
| PA | Warrington Township, Bucks County | wind | https://ecode360.com/WA0807/laws/LF1411093.pdf |
| IL | McHenry County | wind | https://files.amlegal.com/pdffiles/McHenryCounty/O-202304-12-016.pdf |
