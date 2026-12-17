# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 0 | 9 | 7 |
| contested_projects | 0 | 0 | 2 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| contested_projects | con_1dfcd20b4c (Scandia Wind, MI) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_1dfcd20b4c (Scandia Wind, MI) | finality_evidence | outcome_label_only | resolution: https://cleantechnica.com/2012/04/24/great-lakes-could-be-home-to-floating-wind-turbines/ |
| contested_projects | con_e6955e15ff (Juhl Energy’s Letcher Township Wind Project, SD) | outcome | blocked_unverified | pending |
| contested_projects | con_e6955e15ff (Juhl Energy’s Letcher Township Wind Project, SD) | finality_evidence | outcome_label_only | resolution: https://www.wind-watch.org/news/2016/06/10/letcher-township-establishes-one-mile-wind-tower-setback/ |
| contested_projects | con_e6955e15ff (Juhl Energy’s Letcher Township Wind Project, SD) | severity_score | 4 | 2 |

## Detail

### restrictions

| @@ | id | state | jurisdiction | date_enacted_iso | primary_source_verdict | primary_source_access | primary_source_url | status_as_of | evidence_level | verification | primary_source_checked_on | date_checked_on | date_evidence_url |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| --- | res_0110318ca3 | KS | Lyon County | 2026-07-23 |  |  |  | 2026-07-31 | compiled_record | unverified |  |  |  |
| --- | res_ec2bb89645 | NC | Currituck County |  |  |  |  |  | report_citation | unverified |  |  |  |
| --- | res_2ad90ef6ce | NC | Currituck County |  |  |  |  |  | report_citation | unverified |  |  |  |
| -> | res_978e990261 | NE | Greeley County |  | ->confirmed | ->opened | ->https://greeleycounty.ne.gov/wp-content/uploads/sites/34/2026/04/boc-2024-minutes.pdf | ->2026-12-17 | report_citation->primary_source | unverified->verified | ->2026-12-17 |  |  |
| -> | res_21b64ad370 | NE | Greeley County |  | ->confirmed | ->opened | ->https://greeleycounty.ne.gov/wp-content/uploads/sites/34/2026/04/boc-2024-minutes.pdf | ->2026-12-17 | report_citation->primary_source | unverified->verified | ->2026-12-17 |  |  |
| -> | res_fd69cd23be | MD | Dorchester County |  | ->confirmed | ->opened | ->https://mgaleg.maryland.gov/pubs/LegisLegal/County-Legislation/2025-Dorchester-County-2024-8.pdf | ->2026-12-17 | compiled_flagged->primary_source | unverified->verified | ->2026-12-17 |  |  |
| -> | res_673dca0b65 | MD | Frederick County |  | ->confirmed | ->opened | ->https://mgaleg.maryland.gov/pubs/LegisLegal/County-Legislation/2025-Frederick-County-24-10.pdf | ->2026-12-17 | compiled_flagged->primary_source | unverified->verified | ->2026-12-17 |  |  |
| --- | res_2acbfbd434 | MD | Howard County |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_c1fd839e61 | MD | Kent County |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_16ab35422c | ND | Mercer County |  | confirmed | opened | https://mercercountynd.com/image/cache/7-15-2026_Mercer_Co_Solar_Energy_Ordinance.pdf | 2026-11-06 | primary_source | verified | 2026-11-06 |  |  |
| -> | res_87a8b19b81 | VA | Amelia County | ->2019-09-18 |  |  |  | ->2019-09-18 | compiled_flagged | unverified |  | ->2026-12-17 | ->https://ameliacova.com/Board%20of%20Supervisors/BOS%20Meetings/Minutes/BOS%20MINUTES%202019_001.pdf |
| --- | res_a4010616a0 | OH | Madison County |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_3fefe070f3 | OH | Ottawa County |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| -> | res_f95f5717ff | TN | Cumberland County | ->2019-10-21 |  |  |  | ->2019-10-21 | compiled_flagged | unverified |  | ->2026-12-17 | ->https://www.tn.gov/content/dam/tn/environment/energy/archive/archive-statutes/tdec-oep_cumberland-county-wind-regulations_archive.pdf |
| -> | res_77b60dc315 | TX | Rockport City | ->2009-09-08 |  |  |  | ->2009-09-08 | compiled_flagged | unverified |  | ->2026-12-17 | ->https://www.rockporttx.gov/DocumentView.aspx?DID=1472 |
| --- | res_d0356f4845 | VA | Smyth County |  |  |  |  |  | compiled_flagged | unverified |  |  |  |

### contested_projects

| @@ | id | state | project_name | severity_score | outcome | finality_evidence | evidence_level | verification | resolution_url | resolution_access | resolution_date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -> | con_1dfcd20b4c | MI | Scandia Wind | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://cleantechnica.com/2012/04/24/great-lakes-could-be-home-to-floating-wind-turbines/ | report_citation->confirmed | unverified->verified | ->https://cleantechnica.com/2012/04/24/great-lakes-could-be-home-to-floating-wind-turbines/ | ->opened | ->2012-04-24 |
| -> | con_e6955e15ff | SD | Juhl Energy’s Letcher Township Wind Project | 4->2 | blocked_unverified->pending | outcome_label_only->resolution: https://www.wind-watch.org/news/2016/06/10/letcher-township-establishes-one-mile-wind-tower-setback/ | report_citation | unverified->verified | ->https://www.wind-watch.org/news/2016/06/10/letcher-township-establishes-one-mile-wind-tower-setback/ | ->opened | ->2016-06 |
