# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 0 | 12 | 72 |
| contested_projects | 0 | 0 | 8 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| contested_projects | con_b8b2bb4b41 (Halus Power Wind Turbine, CA) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_b8b2bb4b41 (Halus Power Wind Turbine, CA) | finality_evidence | outcome_label_only | resolution: https://www.courts.ca.gov/opinions/archive/A143985.PDF |
| contested_projects | con_1b472147af (BrightNight Solar Project, IN) | outcome | blocked_unverified | pending |
| contested_projects | con_1b472147af (BrightNight Solar Project, IN) | finality_evidence | outcome_label_only | resolution: https://now.solar/2025/12/21/solar-company-sues-clark-county-board-of-zoning-appeals-after-rejecting-proposed-commercial-farm-whas11-com/ |
| contested_projects | con_1b472147af (BrightNight Solar Project, IN) | severity_score | 4 | 2 |
| contested_projects | con_6207202382 (Cold Spring Solar Farm, IN) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_6207202382 (Cold Spring Solar Farm, IN) | finality_evidence | outcome_label_only | resolution: https://www.giant.fm/putnam-county/news/local-news/update-putnam-county-commissioners-vote-against-cold-spring-reaction-from-berry-woodall |
| contested_projects | con_a482f89fc0 (Bower’s Mountain Wind Farm, ME) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_a482f89fc0 (Bower’s Mountain Wind Farm, ME) | finality_evidence | outcome_label_only | resolution: https://cases.justia.com/maine/supreme-court/2015-2015-me-156.pdf |
| contested_projects | con_1263c96f66 (Grandpa’s Knob Wind Project, VT) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_1263c96f66 (Grandpa’s Knob Wind Project, VT) | finality_evidence | outcome_label_only | resolution: https://www.timesargus.com/news/grandpas-knob-wind-project-not-moving-forward/article_e9ac6c73-98d4-5cc8-baf7-cb7fa12068ea.html |

## Detail

### restrictions

| @@ | id | state | jurisdiction | date_enacted_iso | primary_source_verdict | primary_source_access | primary_source_url | currency | status_as_of | months_in_force | evidence_level | verification | primary_source_checked_on | date_checked_on | date_evidence_url |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -> | res_d800b671a0 | CA | Morgan Hill | 2026-08-26 |  |  |  | in_force | 2026-09-23 | 3.7->3.8 | compiled_record | unverified |  |  |  |
| -> | res_5003f748a1 | IL | City of West Chicago | 2026-07-20 |  |  |  | in_force | 2026-07-20 | 4.9->5.0 | compiled_record | unverified |  |  |  |
| -> | res_c71cadf8a3 | IL | Sterling | 2026-09-08 |  |  |  | in_force | 2026-09-23 | 3.3->3.4 | compiled_record | unverified |  |  |  |
| -> | res_55a77dd03c | IA | Henry County | 2026-05-14 |  |  |  | in_force | 2026-09-23 | 7.1->7.2 | compiled_record | unverified |  |  |  |
| -> | res_3d9daa14e1 | IA | Jackson County | 2024-01-02 |  |  |  | in_force | 2026-09-23 | 35.5->35.6 | compiled_record | unverified |  |  |  |
| -> | res_f2c9ca8cc1 | IA | Madison County | 2026-05-26 |  |  |  | in_force | 2026-09-23 | 6.7->6.8 | compiled_flagged | unverified |  |  |  |
| -> | res_2e86541afe | IA | Shelby County | 2026-03-17 | confirmed | opened | https://shelbycounty.iowa.gov/files/meetings/2026-03-17_minutes_2701.pdf | in_force | 2026-12-14 | 9.0->9.1 | primary_source | verified | 2026-12-14 |  |  |
| -> | res_652e45dcbf | IA | Shelby County | 2026-03-17 | confirmed | archived | https://shelbycounty.iowa.gov/files/meetings/2026-03-17_minutes_2701.pdf | in_force | 2026-10-08 | 9.0->9.1 | primary_source | verified | 2026-10-08 |  |  |
| -> | res_2ba4ec788f | IA | Shelby County | 2026-03-17 | confirmed | archived | https://shelbycounty.iowa.gov/files/meetings/2026-03-17_minutes_2701.pdf | in_force | 2026-10-08 | 9.0->9.1 | primary_source | verified | 2026-10-08 |  |  |
| -> | res_527a1dc866 | IA | Story County | 2025-06-17 |  |  |  | in_force | 2026-09-23 | 18.0->18.1 | compiled_record | unverified |  |  |  |
| -> | res_af963b1c8d | KS | Brown County | 2026-03-02 | confirmed | opened | https://www.brcoks.org/AgendaCenter/ViewFile/Minutes/_03022026-94 | in_force | 2026-11-22 | 9.5->9.6 | primary_source | verified | 2026-10-31 |  |  |
| -> | res_0d2122ecfe | KS | Brown County | 2026-03-02 | confirmed | opened | https://www.brcoks.org/AgendaCenter/ViewFile/Minutes/_03022026-94 | in_force | 2026-11-22 | 9.5->9.6 | primary_source | verified | 2026-10-31 |  |  |
| -> | res_ac1d7084ff | KS | Marion County | 2026-03-02 |  |  |  | in_force | 2026-09-23 | 9.5->9.6 | compiled_record | unverified |  |  |  |
| -> | res_6a34b6143a | KS | Sedgwick County | 2026-03-11 |  |  |  | in_force | 2026-09-23 | 9.2->9.3 | compiled_record | unverified |  |  |  |
| -> | res_f9da48d14b | KS | South Hutchinson | 2026-05-26 |  |  |  | in_force | 2026-09-23 | 6.7->6.8 | compiled_record | unverified |  |  |  |
| -> | res_357bbf6c40 | KY | Henderson County | 2025-10-28 | confirmed | opened | https://www.hendersoncountyky.gov/AgendaCenter/ViewFile/Minutes/_10282025-502 | lapsed_unconfirmed | 2026-11-20->2026-12-18 | 12.0 | primary_source | verified | 2026-11-20->2026-12-18 |  |  |
| -> | res_8c04d9587b | ME | Warren | 2026-07-08 |  |  |  | in_force | 2026-09-23 | 5.3->5.4 | compiled_record | unverified |  |  |  |
| -> | res_4a0069a5be | MI | Allendale Township | 2026-06-08 |  |  |  | in_force | 2026-07-31 | 6.3->6.4 | compiled_record | unverified |  |  |  |
| -> | res_a83d69672e | MI | Allendale Township | 2026-06-08 |  |  |  | in_force | 2026-07-31 | 6.3->6.4 | compiled_record | unverified |  |  |  |
| -> | res_27db754062 | MI | Allendale Township | 2026-06-08 |  |  |  | in_force | 2026-07-31 | 6.3->6.4 | compiled_record | unverified |  |  |  |
| -> | res_daead303c0 | MI | Kalamazoo | 2026-08-17 |  |  |  | in_force | 2026-09-23 | 4.0->4.1 | compiled_record | unverified |  |  |  |
| -> | res_78310c4fca | MI | Oshtemo Charter Township | 2026-08-11 |  |  |  | in_force | 2026-09-23 | 4.2->4.3 | compiled_record | unverified |  |  |  |
| -> | res_937d40a25c | MO | Cedar County | 2026-09-08 |  |  |  | in_force | 2026-09-23 | 3.3->3.4 | compiled_record | unverified |  |  |  |
| -> | res_a986d9d2c2 | MO | Cedar County | 2026-09-08 |  |  |  | in_force | 2026-09-23 | 3.3->3.4 | compiled_record | unverified |  |  |  |
| -> | res_79b5d401a8 | MO | Cedar County | 2026-09-08 |  |  |  | in_force | 2026-09-23 | 3.3->3.4 | compiled_record | unverified |  |  |  |
| -> | res_e843ecae6e | NE | Fillmore County | 2026-06-23 |  |  |  | in_force | 2026-09-23 | 5.8->5.9 | compiled_record | unverified |  |  |  |
| -> | res_339b87c3bc | NY | Babylon | 2024-06-05 |  |  |  | in_force | 2026-09-23 | 30.4->30.5 | compiled_record | unverified |  |  |  |
| --- | res_a6f75f7572 | NY | Brasher | 2024 |  |  |  | lapsed_unconfirmed | 2026-09-23 |  | compiled_flagged | unverified |  |  |  |
| --- | res_e00a7ea432 | NY | Cameron | 2024-10 | confirmed | opened | https://www.townofcameron.us/s/CTB_Meeting-Mins_October-9-2024.pdf | lapsed_unconfirmed | 2026-11-20 | 23.0 | primary_source | verified | 2026-11-20 |  |  |
| --- | res_b43a199a42 | NY | Cameron | 2024-10 | confirmed | opened | https://www.townofcameron.us/s/CTB_Meeting-Mins_October-9-2024.pdf | lapsed_unconfirmed | 2026-11-20 | 23.0 | primary_source | verified | 2026-11-20 |  |  |
| -> | res_718ec32d7b | NY | Corning | 2025-05-20 |  |  |  | in_force | 2026-09-23 | 18.9->19.0 | compiled_flagged | unverified |  | 2026-12-13 | https://townofcorningny.gov/wp-content/uploads/2025/06/Town-of-Corning-Town-Council-Minutes-May-20-2025.pdf |
| -> | res_b4d9483faa | NY | Gainesville | 2026-04-13 | confirmed | opened | https://townofgainesvilleny.gov/api/blob/viewBlob?rf=t&i=JDOz0ozy0Uyf8kWioCW1t8q40LRM20dqmPmQibKSdfot0fXJ8gLVX4mUQTvFZfP5 | lapsed_unconfirmed | 2026-11-20->2026-12-18 | 6.2 | primary_source | verified | 2026-11-20->2026-12-18 | 2026-12-02 | https://townofgainesvilleny.gov/api/blob/viewBlob?rf=t&i=JDOz0ozy0Uyf8kWioCW1t8q40LRM20dqmPmQibKSdfot0fXJ8gLVX4mUQTvFZfP5 |
| -> | res_d70061dcc7 | NY | Lysander (Onondaga County) | 2023-09-21 | confirmed | opened | https://ecode360.com/35892349 | in_force->lapsed_unconfirmed | 2026-10-08 | 38.9 | primary_source | verified | 2026-10-08 |  |  |
| -> | res_415c0abafe | NY | Mina | 2025-05-02 |  |  |  | in_force | 2026-09-23 | 19.5->19.6 | compiled_record | unverified |  |  |  |
| -> | res_ec8c140b2a | NY | Oswego City | 2025-08-11 | confirmed | opened | https://oswegony.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=1952,plainText=false) | in_force | 2026-10-08 | 16.2->16.3 | primary_source | verified | 2026-10-08 |  |  |
| -> | res_c7a491e45b | NY | Oswego City | 2025-08-11 | confirmed | opened | https://oswegony.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=1952,plainText=false) | in_force | 2026-10-08 | 16.2->16.3 | primary_source | verified | 2026-10-08 |  |  |
| -> | res_2048a509c2 | NY | Oswego City | 2025-08-11 | confirmed | opened | https://oswegony.api.civicclerk.com/v1/Meetings/GetMeetingFileStream(fileId=1952,plainText=false) | in_force | 2026-10-08 | 16.2->16.3 | primary_source | verified | 2026-10-08 |  |  |
| --- | res_0bb5121b24 | NY | Peekskill | 2025-03-24 |  |  |  | lapsed_unconfirmed | 2026-09-23 | 14.0 | compiled_record | unverified |  |  |  |
| -> | res_6d03ba619a | NY | Salem | 2025-10-08 |  |  |  | in_force | 2025-10-08 | 14.3->14.4 | compiled_record | unverified |  |  |  |
| -> | res_d6a569c01f | NY | Southport | 2025-02-11 | confirmed | opened | https://townofsouthportny.gov/post/_docs/MinutesTownBoard2026_11_10.pdf | lapsed_unconfirmed | 2026-11-20->2026-12-18 | 14.1 | primary_source | verified | 2026-11-20->2026-12-18 |  |  |
| -> | res_468d6495cc | NY | Southport | 2025-02-11 | confirmed | opened | https://townofsouthportny.gov/post/_docs/MinutesTownBoard2026_11_10.pdf | lapsed_unconfirmed | 2026-11-20->2026-12-18 | 14.1 | primary_source | verified | 2026-11-20->2026-12-18 |  |  |
| -> | res_df5a8f6e89 | NY | Spafford | 2026-05-14 |  |  |  | in_force | 2026-09-23 | 7.1->7.2 | compiled_record | unverified |  |  |  |
| -> | res_827ab8c445 | NY | Stanford | 2024-11-14 | confirmed | opened | https://stanfordny.gov/wp-content/uploads/2024/11/Resolution-of-Adoption-for-LL-2-of-2024-Moratorium.pdf | in_force | 2026-10-08 | 25.1->25.2 | primary_source | verified | 2026-10-08 |  |  |
| -> | res_301b6660ab | NY | Stanford | 2024-11-14 | confirmed | opened | https://stanfordny.gov/wp-content/uploads/2024/11/Resolution-of-Adoption-for-LL-2-of-2024-Moratorium.pdf | in_force | 2026-10-08 | 25.1->25.2 | primary_source | verified | 2026-10-08 |  |  |
| -> | res_13585c4d9b | NY | Town of Sherburne | 2026-01-14 |  |  |  | in_force | 2026-01-14 | 11.1->11.2 | compiled_record | unverified |  |  |  |
| -> | res_72227f0bb2 | NY | Victory | 2024-10-14 |  |  |  | in_force | 2024-10-14 | 26.1->26.2 | compiled_record | unverified |  |  |  |
| -> | res_121f280a3c | NC | Pasquotank County (solar) | 2026-07-20 |  |  |  | in_force | 2026-09-23 | 4.9->5.0 | compiled_record | unverified |  |  |  |
| -> | res_243cf763f3 | PA | Bensalem Township | 2026-06-08 |  |  |  | in_force | 2026-07-31 | 6.3->6.4 | compiled_record | unverified |  |  |  |
| -> | res_91dd06320d | PA | Bensalem Township | 2026-06-08 |  |  |  | in_force | 2026-07-31 | 6.3->6.4 | compiled_record | unverified |  |  |  |
| -> | res_5e4ee7185f | SC | Clarendon County | 2026-09-14 |  |  |  | in_force | 2026-09-23 | 3.1->3.2 | compiled_record | unverified |  |  |  |
| -> | res_efd77e0084 | SC | Sumter County | 2026-08-11 |  |  |  | in_force | 2026-09-23 | 4.2->4.3 | compiled_record | unverified |  |  |  |
| -> | res_a433db3007 | SC | Sumter County | 2026-08-11 |  |  |  | in_force | 2026-09-23 | 4.2->4.3 | compiled_record | unverified |  |  |  |
| -> | res_feb8d9a2ca | SD | Turner County | 2025-08-26 |  |  |  | in_force | 2026-09-23 | 15.7->15.8 | compiled_record | unverified |  |  |  |
| -> | res_c54aa497ff | SD | Turner County | 2025-08-26 |  |  |  | in_force | 2026-09-23 | 15.7->15.8 | compiled_record | unverified |  |  |  |
| -> | res_feaccae59d | UT | Iron County | 2026-05-26 |  |  |  | in_force | 2026-07-31 | 6.7->6.8 | compiled_record | unverified |  |  |  |
| -> | res_31ac77819c | WA | Duvall | 2026-06-02 |  |  |  | in_force | 2026-09-23 | 6.5->6.6 | compiled_record | unverified |  |  |  |
| -> | res_ea436715ca | WA | Snoqualmie | 2026-05-26 |  |  |  | in_force | 2026-09-23 | 6.7->6.8 | compiled_record | unverified |  |  |  |
| -> | res_fbc32b9a1a | WI | Door County | 2026-05-26 |  |  |  | in_force | 2026-09-23 | 6.7->6.8 | compiled_record | unverified |  |  |  |
| -> | res_fde1d506e4 | OH | Brown County |  | ->confirmed | ->opened | ->https://browncountyohio.gov/index.php/2022-minutes/doc_download/1528-august-29-2022 | in_force | ->2026-12-18 |  | report_citation->primary_source | unverified->verified | ->2026-12-18 |  |  |
| -> | res_478c794426 | OH | Brown County |  | ->confirmed | ->opened | ->https://browncountyohio.gov/index.php/2022-minutes/doc_download/1528-august-29-2022 | in_force | ->2026-12-18 |  | report_citation->primary_source | unverified->verified | ->2026-12-18 |  |  |
| -> | res_605dc5b9a4 | OH | Butler County |  | ->confirmed | ->opened | ->https://butlercountyoh.iqm2.com/Citizens/Detail_LegiFile.aspx?Frame=&MeetingID=2223&MediaPosition=&ID=15455&CssClass= | in_force | ->2026-12-18 |  | report_citation->primary_source | unverified->verified | ->2026-12-18 |  |  |
| -> | res_9464dbb7e3 | OH | Butler County |  | ->confirmed | ->opened | ->https://butlercountyoh.iqm2.com/Citizens/Detail_LegiFile.aspx?Frame=&MeetingID=2223&MediaPosition=&ID=15455&CssClass= | in_force | ->2026-12-18 |  | report_citation->primary_source | unverified->verified | ->2026-12-18 |  |  |
| --- | res_047cb8a864 | OH | Clark County |  |  |  |  | in_force |  |  | report_citation | unverified |  |  |  |
| --- | res_bea468d589 | OH | Clark County |  |  |  |  | in_force |  |  | report_citation | unverified |  |  |  |
| --- | res_3699061d7c | VA | Amherst County |  |  |  |  | in_force |  |  | report_citation | unverified |  |  |  |
| -> | res_6c30dff453 | KY | Nicholas County | 2026-08-14 | confirmed | opened | https://kynewsgroup.com/TCM-08-26-26.pdf | in_force | 2026-10-16 | 4.1->4.2 | primary_source | verified |  |  |  |
| -> | res_72ef3a10d7 | IA | Mitchell County | 2026-09-29 | confirmed | opened | https://mitchellcounty.iowa.gov/wp-content/uploads/Board-Proceedings-09-29-26.pdf | in_force | 2026-09-29 | 2.6->2.7 | primary_source | verified |  |  |  |
| -> | res_2ec4bd8184 | IL | Assumption | 2019-10-02 | confirmed | opened | https://www.cityofassumption.org/documents/397/Assumption_Complete_Code_S-8.pdf | in_force | 2019-10-02 | 86.5->86.6 | primary_source | verified |  |  |  |
| -> | res_b9d79a84ed | IA | Jackson County | 2024-01-02 |  |  |  | unknown | 2024-01-02 | 35.5->35.6 | compiled_flagged | unverified |  | 2026-12-04 | https://jacksoncounty.iowa.gov/files/resolutions/100301022024_49691.pdf |
| --- | res_ebaaca73b6 | ME | Saco City |  |  |  |  | unknown |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_0794945224 | MD | Montgomery County |  |  |  |  | unknown |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_387acaddbc | MD | Washington County |  |  |  |  | unknown |  |  | compiled_flagged | unverified |  |  |  |
| -> | res_30bffe60ed | MD | Wicomico County |  | ->confirmed | ->opened | ->https://mgaleg.maryland.gov/pubs/LegisLegal/County-Legislation/2024-Wicomico-County-2023-03.pdf | unknown | ->2026-12-18 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-18 |  |  |
| -> | res_11d8e64c79 | MI | Almena Township |  | ->confirmed | ->opened | ->https://almenatownship.gov/documents/Almena%20Twp%20Zoning%20Ord%208-1-24.pdf | unknown | ->2026-12-18 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-18 |  |  |
| -> | res_dac3865dec | CT | Harwinton Town | 2009-09-14 |  |  |  | unknown | 2009-09-14 | 207.1->207.2 | compiled_flagged | unverified |  | 2026-12-04 | https://www.harwinton.gov/DocumentCenter/View/137/Zoning-Regulations-11-20-17-PDF |
| -> | res_1321979d78 | IA | Floyd County | 2023-11-20 |  |  |  | unknown | 2023-11-20 | 36.9->37.0 | compiled_flagged | unverified |  | 2026-12-04 | https://www.floydcoia.org/AgendaCenter/ViewFile/Minutes/_11202023-1343 |
| -> | res_7693c7045f | MA | Russell Town | ->2009-04-23 |  |  |  | in_force | 2026-10-21 |  | compiled_flagged | unverified |  | ->2026-12-18 | ->https://www.townofrussell.us/DocumentCenter/View/296/Zoning-By-Laws-Book-Sept-2023 |
| --- | res_f385bf20cd | MI | Cheboygan County |  |  |  |  | unknown |  |  | compiled_flagged | unverified |  |  |  |
| -> | res_5f3d3ae1c3 | NE | Greeley County |  | ->confirmed | ->opened | ->https://greeleycounty.ne.gov/wp-content/uploads/sites/34/2025/06/zoning_regulations.pdf | unknown | ->2026-12-18 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-18 |  |  |
| -> | res_260cbb68d7 | NH | Canaan Town | ->2018-03-13 |  |  |  | in_force | 2026-10-21 |  | compiled_flagged | unverified |  | ->2026-12-18 | ->https://www.canaannh.gov/DocumentCenter/View/954/Ordinance-for-Large-Wind-Energy-Systems-PDF |
| -> | res_3b53718f61 | NY | Easton Town | 2024-01-08 |  |  |  | unknown | 2024-01-08 | 35.3->35.4 | compiled_flagged | unverified |  | 2026-12-09 | https://www.eastonny.gov/Draft%20Easton%20Town%20Board%20Meeting%20Minutes%20January%202024.pdf |
| -> | res_19cca7416d | NY | Whitehall Town | 2024-01-17 |  |  |  | unknown | 2024-01-17 | 35.0->35.1 | compiled_flagged | unverified |  | 2026-12-10 | https://www.whitehallny.org/app/download/17401119/Meeting+Minutes+2024-01-14+Local+Law+1.pdf |
| --- | res_81a741e237 | NC | Currituck County |  |  |  |  | unknown |  |  | compiled_flagged | unverified |  |  |  |
| -> | res_96e7179174 | PA | Cummings Township | 2020-11-11 |  |  |  | unknown | 2020-11-11 | 73.2->73.3 | compiled_flagged | unverified |  | 2026-12-10 | https://cummingstownship-pa.com/wp-content/uploads/2020/12/cummings-zoning-nov2020.pdf |

### contested_projects

| @@ | id | state | project_name | severity_score | outcome | finality_evidence | evidence_level | verification | county_severe_restriction_ids | resolution_url | resolution_access | resolution_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -> | con_b8b2bb4b41 | CA | Halus Power Wind Turbine | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.courts.ca.gov/opinions/archive/A143985.PDF | report_citation->confirmed | unverified->verified |  | ->https://www.courts.ca.gov/opinions/archive/A143985.PDF | ->opened | ->2018-01-12 |
| -> | con_1b472147af | IN | BrightNight Solar Project | 4->2 | blocked_unverified->pending | outcome_label_only->resolution: https://now.solar/2025/12/21/solar-company-sues-clark-county-board-of-zoning-appeals-after-rejecting-proposed-commercial-farm-whas11-com/ | report_citation | unverified->verified | sabin:REC-0088 | ->https://now.solar/2025/12/21/solar-company-sues-clark-county-board-of-zoning-appeals-after-rejecting-proposed-commercial-farm-whas11-com/ | ->opened | ->2025-12 |
| -> | con_6207202382 | IN | Cold Spring Solar Farm | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.giant.fm/putnam-county/news/local-news/update-putnam-county-commissioners-vote-against-cold-spring-reaction-from-berry-woodall | report_citation->confirmed | unverified->verified |  | ->https://www.giant.fm/putnam-county/news/local-news/update-putnam-county-commissioners-vote-against-cold-spring-reaction-from-berry-woodall | ->opened | ->2024-04-01 |
| -> | con_a482f89fc0 | ME | Bower’s Mountain Wind Farm | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://cases.justia.com/maine/supreme-court/2015-2015-me-156.pdf | report_citation->confirmed | unverified->verified | nrel:wind:2301910670;nrel:wind:2301913365;nrel:wind:2301917950 | ->https://cases.justia.com/maine/supreme-court/2015-2015-me-156.pdf | ->opened | ->2015-12-03 |
| -> | con_d2a328bf85 | NY | Harrison Project | 2 | pending | none | report_citation | unverified | mn:ny-bedford-2024;mn:ny-cortlandt-2024;mn:ny-peekskill-2025;sabin:S26R-5674->mn:ny-bedford-2024;mn:ny-cortlandt-2024;sabin:S26R-5674 |  |  |  |
| -> | con_7baa688164 | NY | Rich Road Solar Project | 2 | pending | none | report_citation | unverified | mn:ny-brasher-2024;mn:ny-oswegatchie-2023->mn:ny-oswegatchie-2023 |  |  |  |
| -> | con_3a306e5ee0 | VA | Piney River Solar Project | 4 | blocked_unverified | outcome_label_only | report_citation | unverified | sabin:REC-0448-> |  |  |  |
| -> | con_1263c96f66 | VT | Grandpa’s Knob Wind Project | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.timesargus.com/news/grandpas-knob-wind-project-not-moving-forward/article_e9ac6c73-98d4-5cc8-baf7-cb7fa12068ea.html | report_citation->confirmed | unverified->verified | nrel:wind:5002157250;nrel:wind:5002165275;nrel:wind:5002182300 | ->https://www.timesargus.com/news/grandpas-knob-wind-project-not-moving-forward/article_e9ac6c73-98d4-5cc8-baf7-cb7fa12068ea.html | ->opened | ->2022-08 |
