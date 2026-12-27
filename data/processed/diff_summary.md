# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 38 | 60 | 13 |
| contested_projects | 0 | 0 | 4 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| restrictions | res_7eaaaa6f5c (Town of New Castle, NY) | status | active | extended |

## Detail

### restrictions

| @@ | id | state | status | jurisdiction | primary_source_verdict | primary_source_access | primary_source_url | status_as_of | term | extensions | evidence_level | verification | primary_source_checked_on | status_checked_on | status_evidence_url | status_note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| --- | res_e197e57da4 | MN | active | Aitkin County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_21b2861125 | MN | active | Aitkin County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_e860b482b1 | MN | active | Beltrami County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_7873f93051 | MN | active | Carlton County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_f4900fb980 | MN | active | Cook County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_2169260bbd | MN | active | Crow Wing County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_20f0aa6796 | MN | active | Crow Wing County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_2575588708 | MN | active | Le Sueur County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_5b541e38f4 | MN | active | Le Sueur County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_d31047b952 | MN | active | Nicollet County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_7190f49951 | MN | active | Olmsted County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_a31002c3ce | MN | active | Pine County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_5e0049fc81 | MN | active | Pope County |  |  |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_d33ca1adad | MN | active | Pope County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| -> | res_3643f96935 | MN | active | Pope County | ->confirmed | ->opened | ->https://www.popecountymn.gov/wp-content/uploads/2026/07/LUCO-MASTER_Amended-21-July-2026-r.pdf | ->2026-12-27 |  |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_f626d0d3c7 | MN | active | St. Louis County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_5d760d4249 | MN | active | St. Louis County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_ebe2d6e2b0 | MN | active | Stevens County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_fd605ce144 | MN | active | Stevens County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_55cea6c381 | MN | active | Wabasha County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_005868e676 | MN | active | Wadena County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_a8ae2805c8 | MN | active | Yellow Medicine County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_8607319da2 | NY | active | Ashland |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_9cacc8f6b5 | NY | active | Benton |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| -> | res_47a26e7659 | NY | active | Catlin | ->confirmed | ->opened | ->https://itswebny.widen.net/content/fm7g9vbkl3/pdf/09021343800ee296.pdf?u=ocgj46&x.share=t | ->2026-12-27 | unclear |  | report_citation->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_a3020560d0 | NY | active | Chautauqua County |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_016d2de11c | NY | active | Denmark |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_161f205d31 | NY | active | Fremont |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_d0e5ecaa92 | NY | active | Greig |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_98da8d46d6 | NY | active | Harrisburg |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_ab1bed87bc | NY | active | Lowville |  |  |  |  |  |  | report_citation | unverified |  |  |  |  |
| --- | res_646087fef4 | NY | active | Lowville |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_5a2a1cf604 | NY | active | Pompey |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_ebd5b17c2c | NY | active | Town of Ballston |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| -> | res_7eaaaa6f5c | NY | active->extended | Town of New Castle | ->confirmed | ->opened | ->https://itswebny.widen.net/content/pkobwgrbjy/pdf/09021343803a8377.pdf?u=ocgj46&x.share=t | ->2026-12-27 | unclear->temporary | ->1 | report_citation->primary_source | unverified->verified | ->2026-12-27 | ->2026-12-27 | ->https://www.mynewcastleny.gov/DocumentCenter/View/5872/ | ->Local Law No. 5 of 2026 (Solar Collectors & Installation - Moratorium Extension) was passed by the Town Board on 2026-09-22 and certified by the clerk on 2026-09-30. Section 5 sets a term of six months from the effective date, and Section 11 makes the law effective on filing with the Secretary of State. The posted copy has no filing stamp, and no end date is given here because the filing date is not known. The term cannot end before 2027-03-22. The first moratorium, Local Law No. 8 of 2025, was filed on 2025-11-12 for six months, and no law covering the months between the two terms was found. Quoted: "hereby declares a six-month moratorium on the review and approval of new as of yet unfiled and all pending applications for any and all land use approvals". The first reader found notices of extension hearings but not the extension law. The second reader found the law, and it was then opened a third time and confirmed. |
| --- | res_60be2d0dda | NY | active | West Turin |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_66beee0d78 | NY | active | West Turin |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_1b54e8bcc1 | NY | active | Wilmington |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_ea07673f5e | PA | active | Bethel |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_fef7ebdb8e | PA | active | Cass |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_8243bd04d2 | PA | active | Cherrytree |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_eb6fbc8b64 | PA | active | Coopersburg |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_c67ab6ce04 | PA | active | Coopersburg |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_0e600fab46 | PA | active | Curwensville |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_9a55c2f276 | PA | active | Findlay |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_a4eed4d29c | PA | active | Franklin |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_26c09d69c1 | PA | active | Halfmoon |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_1abc1ea0fc | PA | active | Jackson |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_11d3180a1b | PA | active | Kiskiminetas Township |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_fc487a60be | PA | active | Middle Paxton |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_3b03d3bcdc | PA | active | South Fayette |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_3316e9c5e6 | PA | active | Union |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_6f0cee32c4 | PA | active | Upper Paxton |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_8f901af457 | PA | active | Upper Yoder |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_685a972ed8 | PA | active | Warrington |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_7ed72069bc | PA | active | West Deer |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_89455b46c9 | PA | active | West Penn |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_0eb78ed63d | PA | active | West Sadsbury |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| --- | res_d66d38b0fb | PA | active | Westtown |  |  |  |  | unclear |  | report_citation | unverified |  |  |  |  |
| -> | res_9f30ac9ebd | MN | unknown | Aitkin County | ->confirmed | ->opened | ->https://www.co.aitkin.mn.us/ordinances/pdf/zoning-ordinance.pdf | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_5dd0259a36 | MN | unknown | Olmsted County | ->confirmed | ->opened | ->https://www.olmstedcounty.gov/sites/default/files/2024-05/Chapter%201400%20Zoning%20Ordinance_2023_0.pdf | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_0762e2806a | MN | unknown | Pope County | ->confirmed | ->opened | ->https://www.popecountymn.gov/wp-content/uploads/2023/06/LUCO-MASTER_Amended-20-June-2023-r.pdf | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_a7945a96cc | MN | unknown | Stevens County |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| -> | res_55f527459b | MN | unknown | Wadena County | ->confirmed | ->opened | ->https://www.co.wadena.mn.us/DocumentCenter/View/3047/Proposed-2020-Zoning-Ordinance---Draft-for-Public-Hearing- | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_65ac087df4 | MN | unknown | Aitkin County | ->confirmed | ->opened | ->https://www.aitkincountymn.gov/ordinances/pdf/celltowerord.pdf | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_12eb158fb7 | MN | unknown | Beltrami County | ->confirmed | ->opened | ->https://www.co.beltrami.mn.us/media/rtxf2pbf/ordinance-35-tower.pdf | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_2e091758ff | MN | unknown | Carlton County | ->confirmed | ->opened | ->https://www.carltoncountymn.gov/DocumentCenter/View/931/Renewable-Energy-Ordinance-PDF | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_78ccddeef4 | MN | unknown | Cook County | ->confirmed | ->opened | ->https://cms7files1.revize.com/cookcountymn/WECS%20As%20Adopted%202.25.25.pdf | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_ab2ccc9b7e | MN | unknown | Crow Wing County |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| --- | res_0de4616c19 | MN | unknown | Le Sueur County |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| -> | res_936db7e005 | MN | unknown | Nicollet County | ->confirmed | ->opened | ->https://www.co.nicollet.mn.us/DocumentCenter/Home/View/440 | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| -> | res_21accf7fce | MN | unknown | Pine County | ->confirmed | ->opened | ->https://cms7files.revize.com/pinecountymn/document_center/Departments/planning%20and%20zoning/2022%20County%20Zoning%20Ordinance.pdf | ->2026-12-27 |  |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |  |  |  |
| --- | res_1d57dbbb31 | MN | unknown | Stevens County |  |  |  |  |  |  | compiled_flagged | unverified |  |  |  |  |
| +++ | res_2353c1aa98 | PA | active | Bethel Township | confirmed | opened | http://betheltwp.org/wp-content/uploads/2023/02/2011-04-Zoning-Amend.pdf | 2011-05-16 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_d64c0bd424 | PA | active | Cass Township | confirmed | opened | https://www.casstownship.org/images/ordinances/Cass_Zoning_-_Adopted_July_2013.pdf | 2013-07-25 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_d6fe69a5d9 | PA | active | Halfmoon Township | confirmed | opened | https://ecode360.com/HA1360/laws/LF1147364.pdf | 2020-02-13 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_f3ea1831f6 | PA | active | Jackson Township | confirmed | opened | https://cambriaplanning.org/wp-content/uploads/2013/04/ordinance-168-final-zoning-ordinance-coalition.pdf | 2011-06-09 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_92309fbf99 | PA | active | Middle Paxton Township | confirmed | opened | https://www.middlepaxtontwp.org/wp-content/uploads/2022/05/Zoning-Ordinance-orientation-fixed.pdf | 2008-08-04 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_a82984ed64 | PA | active | South Fayette Township | confirmed | opened | https://southfayettepa.com/DocumentCenter/View/7347/Ordinance-2025-02-Renewable-Energy-Systems | 2025-10-08 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_38d7488925 | PA | active | Union Township | confirmed | opened | https://ecode360.com/UN1916/laws/LF1652913.pdf | 2022-10-17 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_cda0598034 | PA | active | Upper Paxton Township | confirmed | opened | https://www.upperpaxtontwp.org/gencode/Chapter%2027%20-%20Zoning.pdf | 2019-06-11 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_c029332bb2 | PA | active | Upper Yoder Township | confirmed | opened | https://cambriaplanning.org/wp-content/uploads/2020/10/upperyoderzoning2020.pdf | 2020-08-20 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_861b386015 | PA | active | Warrington Township | confirmed | opened | https://ecode360.com/WA0807/laws/LF1411093.pdf |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_58081d4731 | PA | active | West Penn Township | confirmed | opened | https://westpenntownship.org/wp-content/uploads/2019/10/doc04358820180128140816.pdf | 2017-12-04 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_21bc19cad0 | PA | active | West Sadsbury Township | confirmed | opened | https://www.westsadsburytwp.org/wp-content/uploads/2014/05/Zoning-Ordinance-August-2018.pdf |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_d57db99f74 | PA | active | Cherrytree Township | confirmed | opened | https://www.cherrytreetwp.com/Zoning/08112021-Ord01-2021EntireOrdinanceWEB.pdf | 2021-08-02 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_f09051cc32 | PA | active | Curwensville Borough | confirmed | opened | https://img1.wsimg.com/blobby/go/2ebf1aa9-0e08-4d1a-8fa4-78639a7a6791/downloads/471feea2-5878-4809-bb4a-cd12ba4bb7b9/Ord%20504%20Solar%20and%20Wind%20Energy.pdf?ver=1734631997649 | 2024-11-25 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_5b1653c29e | PA | active | Findlay Township | confirmed | opened | https://www.findlay.pa.us/DocumentCenter/View/2840/424---Solar-Energy-Facility-041019pdf | 2019-04-10 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_adefd2dcc3 | PA | active | Franklin Township | confirmed | opened | https://franklintwpbeavercopa.gov/wp-content/uploads/2025/04/Ordinance-1-2025-Solar-Energy-Ordinance.pdf | 2025-04-10 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_68b16a09c8 | PA | active | Kiskiminetas Township | confirmed | opened | https://kiskitownship-pa.gov/wp-content/uploads/2025/11/03-2025Commercial-Solar-Energy-Sydyrm.pdf | 2025-07-09 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_aa8a8861cb | PA | active | West Deer Township | confirmed | opened | https://cms2.revize.com/revize/westdeer/Document%20Center/Agenda%20&%20Minutes/Board%20Of%20Supervisors/2025/Agenda/Public%20Hearing%20-%20Zoning%20Amendments%20July%2016,%202025.pdf | 2025-08-20 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_c8ac9dda97 | PA | active | Coopersburg Borough | confirmed | opened | http://www.coopersburgborough.org/wp-content/uploads/2020/01/FINAL-Zoning-Update-12-2019.pdf | 2019-12-17 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_ff7476271b | PA | active | Coopersburg Borough | confirmed | opened | http://www.coopersburgborough.org/wp-content/uploads/2020/01/FINAL-Zoning-Update-12-2019.pdf | 2019-12-17 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_222056ca49 | NY | active | Town of Ashland | confirmed | opened | https://cms5.revize.com/revize/chemungcounty/Town%20of%20Ashland%20Zoning%20Ordinance.pdf |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_d2a4abebe8 | NY | active | Town of Benton | confirmed | opened | https://townofbenton.us/wp-content/uploads/2021/05/Zoning-Codes.pdf | 2007-03-14 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_e02fdec585 | NY | active | Town of Denmark | confirmed | opened | https://lewiscountyny.gov/wp-content/uploads/2022/10/Town-of-Denmark-Zoning-Law-December-2019.pdf | 2003-06-09 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_4dccf551b7 | NY | active | Town of Fremont | confirmed | opened | https://www.townoffremontny.com/wp-content/uploads/2023/06/Local-Law-2-of-2018-Rescinding-Local-Law-1-of-2008-2017-Wind-Facilitites.pdf | 2018-09-20 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_c5848f045d | NY | active | Town of Greig | confirmed | opened | https://lewiscountyny.gov/wp-content/uploads/2025/09/Town-of-Greig-Zoning-Law-Sep-2025-Final.pdf | 2024-12-18 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_2861221f38 | NY | active | Town of Harrisburg | confirmed | opened | https://lewiscountyny.gov/wp-content/uploads/2022/10/Town-of-Harrisburg-Zoning-Law.pdf | 1988-04-12 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_3de805d489 | NY | active | Town of Lowville | confirmed | opened | https://lewiscountyny.gov/wp-content/uploads/2022/10/Town-of-Lowville-Alternative-Energy-Law.pdf | 2009-02-19 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_70161a8651 | NY | active | Town of Ballston | confirmed | opened | https://www.townofballstonny.org/DocumentCenter/View/610/Local-Law-3-of-2021---Solar-PDF |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_61f5df1237 | NY | active | Town of West Turin | confirmed | opened | https://lewiscountyny.gov/wp-content/uploads/2025/10/T-West-Turin-Zoning-25.pdf | 2025-10-13 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_54ff4d2f02 | NY | active | Town of West Turin | confirmed | opened | https://lewiscountyny.gov/wp-content/uploads/2025/10/T-West-Turin-Zoning-25.pdf | 2025-10-13 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_a82a110f9b | NY | active | Town of Wilmington | confirmed | opened | https://www.townofwilmington.org/wp-content/uploads/2021/08/Zoning-Code.pdf |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_3ac31f47cc | MN | active | Crow Wing County | confirmed | opened | https://www.crowwing.gov/DocumentCenter/View/5397/Crow-Wing-County-Land-Use-Ordinance---06-23-2026?bidId= | 2026-06-23 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_72423c9456 | MN | active | Crow Wing County | confirmed | opened | https://www.crowwing.gov/DocumentCenter/View/5397/Crow-Wing-County-Land-Use-Ordinance---06-23-2026?bidId= | 2026-06-23 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_eab719728e | MN | active | Le Sueur County | confirmed | opened | https://www.lesueurcounty.gov/DocumentCenter/View/3256/Sec-19-Land-Use-Performance-Standards?bidId= |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_4f1af1059f | MN | active | Le Sueur County | confirmed | opened | https://www.lesueurcounty.gov/DocumentCenter/View/3256/Sec-19-Land-Use-Performance-Standards?bidId= |  |  |  | primary_source | verified |  |  |  |  |
| +++ | res_9d40b24522 | MN | active | St. Louis County | confirmed | opened | https://www.stlouiscountymn.gov/Portals/0/Library/Dept/Auditor/County-Board/Zoning%20Ordinance%2062.pdf | 2026-05-05 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_06bb3ace44 | MN | active | Stevens County | confirmed | opened | https://www.stevenscountymn.gov/DocumentCenter/View/4577/Stevens-County-Renewable-Energy-Ordinance-PDF?bidId= | 2024-10-01 |  |  | primary_source | verified |  |  |  |  |
| +++ | res_781debdc8b | MN | active | Stevens County | confirmed | opened | https://www.stevenscountymn.gov/DocumentCenter/View/4577/Stevens-County-Renewable-Energy-Ordinance-PDF?bidId= | 2024-10-01 |  |  | primary_source | verified |  |  |  |  |

### contested_projects

| @@ | id | state | project_name | county_severe_restriction_ids |
|---|---|---|---|---|
| -> | con_3fb3ffabd3 | MN | Lemon Hill Solar | sabin:S26R-5839-> |
| -> | con_47a240f156 | NY | Cassadaga Wind Project | mn:ny-town-of-chautauqua-2023;nrel:wind:3601302605;nrel:wind:3601313860;nrel:wind:3601316595;nrel:wind:3601321116;nrel:wind:3601324053;nrel:wind:3601328838;nrel:wind:3601332050;nrel:wind:3601347592;nrel:wind:3601358926;nrel:wind:3601358981;nrel:wind:3601359421;nrel:wind:3601371476;nrel:wind:3601377530;nrel:wind:3601379950;sabin:REC-0293;sabin:S26R-5749->mn:ny-town-of-chautauqua-2023;nrel:wind:3601302605;nrel:wind:3601313860;nrel:wind:3601316595;nrel:wind:3601321116;nrel:wind:3601324053;nrel:wind:3601328838;nrel:wind:3601332050;nrel:wind:3601347592;nrel:wind:3601358926;nrel:wind:3601358981;nrel:wind:3601359421;nrel:wind:3601371476;nrel:wind:3601377530;nrel:wind:3601379950;sabin:S26R-5749 |
| -> | con_d8953793d3 | NY | EWT Portland Community Wind | mn:ny-town-of-chautauqua-2023;nrel:wind:3601302605;nrel:wind:3601313860;nrel:wind:3601316595;nrel:wind:3601321116;nrel:wind:3601324053;nrel:wind:3601328838;nrel:wind:3601332050;nrel:wind:3601347592;nrel:wind:3601358926;nrel:wind:3601358981;nrel:wind:3601359421;nrel:wind:3601371476;nrel:wind:3601377530;nrel:wind:3601379950;sabin:REC-0293;sabin:S26R-5749->mn:ny-town-of-chautauqua-2023;nrel:wind:3601302605;nrel:wind:3601313860;nrel:wind:3601316595;nrel:wind:3601321116;nrel:wind:3601324053;nrel:wind:3601328838;nrel:wind:3601332050;nrel:wind:3601347592;nrel:wind:3601358926;nrel:wind:3601358981;nrel:wind:3601359421;nrel:wind:3601371476;nrel:wind:3601377530;nrel:wind:3601379950;sabin:S26R-5749 |
| -> | con_cbd49ae0b3 | NY | Kirkville Solar | nrel:solar:3606720478;sabin:S26R-5714;sabin:S26R-5715;sabin:S26R-5717->nrel:solar:3606720478;sabin:S26R-5715;sabin:S26R-5717 |
