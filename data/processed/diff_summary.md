# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 19 | 82 | 9 |
| contested_projects | 0 | 0 | 12 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| restrictions | res_2ee3e093cc (Lander County, NV) | status | active | extended |
| restrictions | res_dc4e6bde33 (Lander County, NV) | status | active | extended |

## Detail

### restrictions

| @@ | id | state | status | jurisdiction | current_end_date_iso | primary_source_verdict | primary_source_access | primary_source_url | status_as_of | term | ends_on | ends_on_basis | extensions | last_extended_on | evidence_level | verification | primary_source_checked_on | status_checked_on | status_evidence_url | status_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| --- | res_8d00325b8b | AZ | active | Coolidge City |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_00f526ba73 | CA | active | Glenn County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_6d42599e04 | CA | active | Tehama County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_3abcad32ef | CT | active | Goshen |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_ed5aac821a | CT | active | Ledyard |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_8381472cd6 | GA | active | Crisp County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_18cf366297 | IA | active | Ida County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_01e17b238f | IA | active | Webster County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_0fc228bc67 | IA | active | Woodbury County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| -> | res_9949166272 | ID | active | Cassia County |  | ->confirmed | ->opened | ->https://www.cassia.gov/media/County%20Code/CountyCode_2023/Title9_Chapter9.pdf | ->2026-12-27 | unclear |  |  |  |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_105df9a533 | ID | active | Elmore County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_61767e0d02 | ID | active | Elmore County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_e88bb9b2cc | IL | active | Bond County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_2f53e931b2 | IL | active | Iroquois County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_fcf7371efe | IL | active | Iroquois County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_67a25cc8b7 | IL | active | McHenry County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_47286448ab | IL | active | McHenry County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_507d2220a4 | IL | active | Moultrie County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_887927dab1 | IL | active | Moultrie County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_1e882c83d8 | IL | active | Randolph County |  |  |  |  |  |  |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_0b4ade857e | IL | active | Randolph County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_ceb3f8cf9e | IL | active | Sangamon County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_8c28e3d4a3 | IL | active | Vermilion County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_7d7e0f65e7 | IN | active | Blackford County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_6bc3727b6b | IN | active | Blackford County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_98648f17ab | KY | active | McCracken County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_cc8e3e105c | LA | active | Iberia Parish |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| -> | res_4bc18e9dbe | MA | active | Methuen Town |  | ->confirmed | ->opened | ->https://www.cityofmethuen.net/DocumentCenter/View/4654/Final-Zoning-Ordinance---May-2025-PDF | ->2026-12-27 | unclear |  |  |  |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_6a96c06018 | MA | active | West Tisbury |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_751b08a24e | MA | active | Wilbraham |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_550e5adbac | MD | active | Harford County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_f4c056e1c6 | MD | active | Harford County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_5555bea294 | MI | active | Frenchtown Township |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_3e34367324 | MI | active | Keene |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_bd86945e35 | MI | active | Lincoln charter township |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_902cb2ee4a | MI | active | Monroe Charter Township |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_ffa22ac8eb | MI | active | Monroe County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_e610f35d58 | MI | active | Monroe County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_acaf801cac | MI | active | Monroe County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_30a94902f4 | MI | active | Monterey |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_e0086e4283 | MI | active | Richmond |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_d7f539181b | MI | active | Sands Township |  |  |  |  |  | permanent |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_2febdfab02 | MI | active | South Lyon |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_2751e6b3c2 | MI | active | St. Clair County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_46c8b04bc8 | MI | active | Summerfield Township |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_7f808a7482 | MI | active | Tyrone Township |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_8416a115f9 | MI | active | Tyrone Township |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_48de1475fc | MI | active | Tyrone Township |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| -> | res_1a55153c72 | MO | active | Caldwell County |  | ->confirmed | ->opened | ->https://www.caldwellco.missouri.org/wp-content/uploads/2024/05/Solar-and-Wind-Energy-Ordinance-Amendment-04-23-2024.pdf | ->2026-12-27 | unclear |  |  |  |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_d19370cd1c | MO | active | Ralls County |  |  |  |  | 2026-12-08 | temporary | 2027-09-01 | text | 5 | 2026-08-27 | report_citation | unverified |  | 2026-12-08 | https://rallscountymo.gov/wp-content/uploads/2026/01/PZ-ORDINANCE-AS-OF-JANUARY-12TH-2026.pdf | The record's 2024 solar ban and size cap match the county's own amended Planning and Zoning Order, which the commission readopted on 2024-12-19 (cover page and the 2024-12-19 commission minutes) and which took effect on 2025-01-15, not 2025-01-01. So the 2025 order did not replace the instrument: it is the instrument. The ban is a standing zoning prohibition, not a time-limited pause: solar farms are allowed only in Agricultural districts inside an approved Solar Overlay District, concentrated solar power is prohibited, and total fenced solar acreage is capped at 6,500 acres countywide. The cap was first voted by the commission on 2024-08-01 (commission minutes, August 2024). Extensions or renewals: not stated; none found, since this is not a term-limited moratorium. Date it now runs to: not stated; the order has no end date. Rules the pause waits for: not applicable; the county adopted its solar ordinance (Chapter 29) on 2024-12-19. The posted copy is labelled as of 2026-01-12 and still holds Chapter 29 and Appendix D, so no later repeal of these provisions was found. This is a county-posted scan, not a code publisher copy with a currency statement. I OCR'd the county commission minutes from November 2023 through January 2025 and found no solar moratorium resolution; the word moratorium does not appear. The commission minutes for 2025 and 2026 are scans with no text layer and were not OCR'd, except December 2025, which has text and shows only solar project memoranda. The only moratorium the county site posts is a 2026-08-23 resolution on economic development projects and data centers, listed as a lead; approved Planning and Zoning minutes of 2026-09-30 say it also delayed a solar project. Quoted: "Solar Farms are permitted uses within Agricultural Zoning Districts which have been included within the permitted areas for Solar Overlay District. [...] The acreage used for Solar Panels within an approved Solar Overlay District shall be limited to sixty-five hundred (6,500) fenced solar acres within Ralls County, Missouri. Unless the acreage limitation is reevaluated and adjusted, additional Solar Farms seeking a permitted use above the sixty-five hundred (6,500) fenced solar acres of the county area shall not be permitted until the decommissioning of an existing Solar Farm is complete. [...] "Prohibition" No Solar Facility shall be constructed or operated unless it is within an Agricultural Zoning District which has an approved Solar Overlay District, and then only if in conformity with these Regulations." Second reading (agent:blind-reviewer-25 (Claude Code, 2026-12-08), opened): The county's posted zoning order (as of January 12, 2026) still carries Chapter 29 Solar Ordinance: solar farms only in Agricultural districts with an approved Solar Overlay District, a countywide cap of 6,500 fenced solar acres, and a ban on concentrating solar power. The order was amended and adopted December 19, 2024, effective January 15, 2025. The provisions have no end date. The code holds no time-limited solar moratorium; the ban part of the record matches the overlay-district prohibition and the acreage cap. The county planning and zoning page (https://rallscountymo.gov/planning-zoning/, opened) also posts a separate moratorium resolution (https://rallscountymo.gov/wp-content/uploads/2026/09/MORATORIUM.pdf, opened): adopted August 23, 2026 and readopted August 27, 2026, it stops applications for economic development projects and data centers of at least 50 acres and $3 million until September 1, 2027. It does not name solar and is a different instrument, so it does not change this status; it is a lead. The PDF is a scan; the quote is from OCR with two OCR misreadings corrected (aores to acres, Uniess to Unless). |
| --- | res_8bcf7ba34a | NC | active | Alexander County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_b8a93180b6 | NC | active | Brunswick County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_e0e7101a1a | NC | active | Cleveland County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_89dee5a206 | NC | active | Cleveland County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_5c17c63f13 | NC | active | Henderson County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_8df7070b1b | NC | active | Hertford County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_ca1fbba848 | NC | active | Hertford County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_604d849ab4 | NC | active | Pasquotank County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_82a4c0dad1 | NC | active | Perquimans County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_e34c1156f7 | NE | active | Colfax County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_7a5d5a8d01 | NE | active | Cuming County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_8e41120cfe | NE | active | Dodge County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_739ce502e5 | NE | active | Phelps County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_678c547143 | NE | active | Phelps County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_6139a06696 | NH | active | Town of Fitzwilliam |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| -> | res_2ee3e093cc | NV | active->extended | Lander County | ->2026-11-12 | ->confirmed | ->opened | ->https://www.landercountynv.org/document_center/Commission/Packets/February%2012,%202026%20Packet.pdf | ->2026-12-27 | unclear->temporary | ->2026-11-12 | ->record | ->1 | ->2025-07-24 | report_citation->primary_source | unverified->verified | ->2026-12-27 | ->2026-12-27 | ->https://www.landercountynv.org/document_center/Commission/Packets/February%2012,%202026%20Packet.pdf | ->First adopted: 2024-11-14 (Resolution No. 2024-09). The Board extended the pause on 2025-07-24 (No. 2025-11) and 2026-02-12 (No. 2026-01), each time for up to nine months. The last confirmed term ends about 2026-11-12. A later extension (No. 2026-17) could not be confirmed, so the pause may have ended. |
| -> | res_dc4e6bde33 | NV | active->extended | Lander County | ->2026-11-12 | ->confirmed | ->opened | ->https://www.landercountynv.org/document_center/Commission/Packets/February%2012,%202026%20Packet.pdf | ->2026-12-27 | unclear->temporary | ->2026-11-12 | ->record | ->1 | ->2025-07-24 | report_citation->primary_source | unverified->verified | ->2026-12-27 | ->2026-12-27 | ->https://www.landercountynv.org/document_center/Commission/Packets/February%2012,%202026%20Packet.pdf | ->First adopted: 2024-11-14 (Resolution No. 2024-09). The Board extended the pause on 2025-07-24 (No. 2025-11) and 2026-02-12 (No. 2026-01), each time for up to nine months. The last confirmed term ends about 2026-11-12. A later extension (No. 2026-17) could not be confirmed, so the pause may have ended. |
| -> | res_7d087d650b | OH | active | Henry County |  | ->confirmed | ->opened | ->https://henrycountyohio.gov/AgendaCenter/ViewFile/Minutes/_02272025-508 | ->2026-12-27 | unclear |  |  |  |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_fb9ac28b7f | OH | active | Henry County |  | ->confirmed | ->opened | ->https://henrycountyohio.gov/AgendaCenter/ViewFile/Minutes/_02272025-508 | ->2026-12-27 | unclear |  |  |  |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_1c9ae8c5e6 | OH | active | Marion County |  | ->confirmed | ->opened | ->https://www.co.marion.oh.us/Documents/Agencies/Regional%20Planning/SolarWind/Resolutions%20excluding%20twps.pdf?t=202608040659560 | ->2026-12-27 | unclear |  |  |  |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_286b388378 | OH | active | Marion County |  | ->confirmed | ->opened | ->https://www.co.marion.oh.us/Documents/Agencies/Regional%20Planning/SolarWind/Resolutions%20excluding%20twps.pdf?t=202608040659560 | ->2026-12-27 | unclear |  |  |  |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_e7e2b82ca0 | OR | active | Wallowa County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_518c358211 | RI | active | City of Cranston |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_4514b6fb3f | VA | active | Giles County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_0c383d2f20 | VA | active | James City County |  |  |  |  |  | temporary |  |  | 0 |  | report_citation | unverified |  |  |  |  |
| --- | res_3e4fcdffc6 | VA | active | King William County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_9798220fbf | VA | active | King William County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_ff9c673588 | VA | active | Stafford County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_f749f7a0be | VT | active | Caledonia County; Essex County; Orleans County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_a7cebac1d7 | VT | active | Stockbridge |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_9dd806d766 | WI | active | Sawyer County |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_e9185a1856 | WI | active | Town of Springfield |  |  |  |  |  | unclear |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_4b4a1c0e00 | WI | active | Town of Westport |  |  |  |  |  | permanent |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_b8af971d6a | WY | active | Sheridan County |  |  |  |  | 2026-12-15 | temporary |  |  | 0 |  | report_citation | unverified |  | 2026-12-15 | https://www.sheridancountywy.gov/Document%20Center/Departments/Public%20Works'/Building%20In%20the%20County/Solar-Energy-Permit-Rules-Filed-Copy.pdf?t=202305220813320 | The only 2022 solar instrument found for Sheridan County, Wyoming is the March 2022 amendment to the county's Rules and Regulations for Permitting Commercial Solar Energy Facilities, so this packet reads it as the record's instrument; the Sabin report text that names the record could not be opened (see attempts), so that match rests on jurisdiction, technology and year. The document is a permit regime, not a ban or a time-limited moratorium: it sets setbacks, a 15 foot height cap and allowed zoning districts, and states no end date. The rules were first adopted on 2021-07-07. They were amended on 2022-03-15 by Resolution 22-03-005, effective 2022-03-16; the amendment only added steps that let an applicant revise an application after the planning commission and board hearings. Extensions or renewals: none, since it is not a moratorium. It now runs to: no end date stated. Rules being drafted: not stated; no solar notice of intent appears in the county public notices page (2023 to 2026). The '2023 solar permit rules' the reviewer asked about are this same March 2022 filed copy, which the county website posted in May 2023 (file timestamp 202305220813); no separate 2023 instrument was found, so nothing replaced it. The county page read on 2026-12-15 still lists it as the current commercial solar permit rules. I OCR-searched all 200 commissioners' minutes and staff minutes posted on the county agenda page (2023-03-14 to 2026-11-02) for solar, moratorium, wind energy and renewable: the only hits were a 2025-05-20 airport height zoning notice (Resolution 25-05-009) that mentions solar panel glare, a 2024 staff mention of a solar storm and an insurance line item, none of which amends these rules. This is an ordinance-style PDF on the body's own site with no publisher currency date, which is weaker than a code publisher's current version; evidence_date is the latest minutes searched. Minutes for 2022 are not posted on the agenda page. Web searches (four, varying 'moratorium', 'notice of intent', 'commercial solar energy' and a site search) found only 2020 to 2022 news on the original rules, the 2021 Sheridan Solar permit denial and a 2022 notice of intent for the amendment, and no Sheridan County, Wyoming solar moratorium. Quoted: "This rule supersedes all other rules previously filed. ... The attached amendment was adopted on March 15, 2022, through Resolution 22-03-005 of the Board of County Commissioners, Sheridan County, Wyoming. ... EFFECTIVE March 16, 2022 Adopted: July 7, 2021 Amended: March 15, 2022 ... Section 6. Minimum Standards. (a) Setback distances. (i) Three hundred (300) feet from an occupied structure or residence unless waived in writing by the owner of the structure or residence. ... (c) Height. (i) No solar array shall exceed fifteen (15) feet in height above adjacent grade. ... (i) Zoning Districts. Commercial Solar Energy Facilities shall only be located in the Agricultural, Heavy Industrial and Light Industrial zoning districts." Second reading (agent:blind-reviewer-34 (Claude Code, 2026-12-15), opened): The document is Sheridan County's commercial solar permitting rules, the county's only solar instrument dated 2022 that I found. It is a permit regime with setbacks, a 15 foot height limit and allowed zoning districts, not a ban or moratorium, so the record's ban_or_moratorium type does not match the document. The rules have no end date and state that they supersede earlier filed rules. The county's Building in the County page (https://www.sheridancountywy.gov/departments/public_works/building_in_the_county.php, read 2026-12-15) still links this filed copy as the current solar rules; this is an ordinance PDF on the body's site with no code publisher currency date, which is weaker evidence. A web search found no Sheridan County solar moratorium. Moratorium questions: first adopted, not stated (no moratorium found); extensions, not stated; runs to, not stated; rules adopted 2021-07-07 and amended 2022-03-15. If the record's instrument is a separate ban or moratorium, this document would instead be a different instrument of the same body. |
| --- | res_86af09f224 | IL | unknown | Bond County |  |  |  |  |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| --- | res_014b7b007f | NC | unknown | Pasquotank County |  |  |  |  |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| --- | res_222f94b78f | CA | unknown | Tehama County |  |  |  |  |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| --- | res_2e2b597e5c | IL | unknown | McHenry County |  |  |  |  |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| --- | res_36ea1d8f46 | IL | unknown | Randolph County |  |  |  |  |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| --- | res_ad81b29b40 | IL | unknown | Sangamon County |  |  |  |  |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| --- | res_2f8b669f99 | VT | unknown | Stockbridge Town |  |  |  |  |  | permanent |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| +++ | res_381ba9ba0f | MI | active | Frenchtown Charter Township |  | confirmed | opened | https://www.frenchtownmi.gov/DocumentCenter/View/763 | 2023-05-23 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_abb6f0d8e8 | MI | active | Monroe Charter Township |  | confirmed | opened | https://www.monroechartertownship.org/_files/ugd/10bf2b_aa3bed2a67604b5c995ce5a189495ca0.docx | 2022-04-19 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_46b36805ed | MI | active | Ida Township |  | confirmed | opened | https://idatownshipmi.gov/wp-content/uploads/2024/12/PA-233-Solar-Ida200686023.1-002.pdf | 2024-12-03 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_1b5bdf10f7 | MI | active | Ida Township |  | confirmed | opened | https://idatownshipmi.gov/wp-content/uploads/2024/12/PA-233-Wind-Ida200686026.1-002.pdf | 2024-12-03 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_2285ce8544 | MI | active | Sands Township |  | confirmed | opened | https://www.sandstownshipmi.gov/download/14334/zoning-ordinance-september-2024.pdf | 2024-09-20 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_d19161c191 | MI | active | Summerfield Township |  | confirmed | opened | https://summerfieldtwpmonroemi.gov/wp-content/uploads/2023/11/Summerfield-Twp-Zoning-Ordinance-Amend-Thru-7-4-2023-1.pdf |  |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_7cf3047f10 | MI | active | Tyrone Township |  | confirmed | opened | https://www.tyronetownship.us/wp-content/uploads/2026/10/ZONING-ORDINANCE-NO.-36D.27.pdf | 2024-11-19 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_09f7038243 | MI | active | Tyrone Township |  | confirmed | opened | https://www.tyronetownship.us/wp-content/uploads/2026/10/ZONING-ORDINANCE-NO.-36D.27.pdf | 2024-11-19 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_9713292405 | IL | active | Bond County |  | confirmed | opened | https://bondcountyil.gov/wp-content/uploads/Zoning-Ordiance-JUNE-2025-1.pdf | 2025-06-17 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_0ea52f0a44 | IL | active | McHenry County |  | confirmed | opened | https://files.amlegal.com/pdffiles/McHenryCounty/O-202304-12-016.pdf | 2023-04-18 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_9f4899759f | IL | active | Randolph County |  | confirmed | opened | https://randolphcountyil.gov/wp-content/uploads/CountyOrdinances2026.pdf | 2026-05-08 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_239e991013 | IL | active | Randolph County |  | confirmed | opened | https://randolphcountyil.gov/wp-content/uploads/CountyOrdinances2026.pdf | 2026-05-08 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_041f1990d2 | IL | active | Sangamon County |  | confirmed | opened | https://sangamon.municipalcodeonline.com/book?type=ordinances#name=Title_17_ZONING | 2023-05-09 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_732eeac768 | NC | active | Brunswick County |  | confirmed | opened | https://www.brunswickcountync.gov/DocumentCenter/View/5460 |  |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_7b84a4b3f1 | NC | active | Pasquotank County |  | confirmed | opened | https://link.co.pasquotank.nc.us/PasquotankCountyUDO.pdf | 2026-11-16 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_9f7bf166b3 | CA | active | City of Tehama |  | confirmed | opened | https://mcclibraryfunctions.azurewebsites.us/api/ordinanceDownload/16653/836361/pdf?forceDownload=true | 2015-11-10 | permanent |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_1428fda5a1 | WI | active | Town of Westport |  | confirmed | opened | https://www.townofwestport.org/DocumentCenter/View/343/Title-7-Chapter-13 |  |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_08dd6c65d1 | ID | active | Elmore County |  | confirmed | opened | https://adacounty.id.gov/developmentservices/wp-content/uploads/sites/37/Elmore-County-Ordinance-solar-specific-use.pdf | 2018-05-18 |  |  |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_e29d4e94bf | AZ | active | City of Coolidge |  | confirmed | opened | https://www.coolidgeaz.com/vertical/sites/%7BAE188E70-DD7F-47BE-99EF-B58B70641DF9%7D/uploads/Coolidge_Zoning_Code(1).pdf |  |  |  |  |  |  | primary_source | verified |  |  |  |  |

### contested_projects

| @@ | id | state | project_name | county_severe_restriction_ids |
|---|---|---|---|---|
| -> | con_565506a120 | AZ | Silver King Energy Center | sabin:REC-0009-> |
| -> | con_5d3358ac47 | MI | Iosco Solar | sabin:S26R-5912;sabin:S26R-5914->sabin:S26R-5912 |
| -> | con_40013b21d0 | MI | Portside Solar | sabin:S26R-5875-> |
| -> | con_1acecfc2d0 | RI | Green Development’s Town of Johnston Solar Farm | sabin:REC-0391-> |
| -> | con_0dac4ddabf | RI | Hope Farm Solar Array | sabin:REC-0391-> |
| -> | con_a8f0c0b16e | RI | Natick Avenue Solar Farm | sabin:REC-0391-> |
| -> | con_3e0f8bb68f | VA | James City County Solar Project | sabin:REC-0460-> |
| -> | con_44a7ecb6f3 | VT | Dairy Air Wind Farm | nrel:wind:5001903550;nrel:wind:5001946450;sabin:S26R-5478->nrel:wind:5001903550;nrel:wind:5001946450 |
| -> | con_a6ade9969c | VT | Kidder Hill Wind | nrel:wind:5001903550;nrel:wind:5001946450;sabin:S26R-5478->nrel:wind:5001903550;nrel:wind:5001946450 |
| -> | con_cdd04634b3 | VT | Kingdom Community Wind Project | nrel:wind:5001903550;nrel:wind:5001946450;sabin:S26R-5478->nrel:wind:5001903550;nrel:wind:5001946450 |
| -> | con_0c7a6292cc | IL | Invenergy wind farm (Vermilion and Champaign counties) | sabin:S26R-6156-> |
| -> | con_50a6a29320 | WI | Koshkonong Solar | sabin:REC-0489;sabin:REC-0491-> |
