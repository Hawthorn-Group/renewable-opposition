# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 0 | 10 | 9 |
| contested_projects | 0 | 0 | 4 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| contested_projects | con_bbd76e2b0f (Rough Hat Nye County Solar Project, NV) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_bbd76e2b0f (Rough Hat Nye County Solar Project, NV) | finality_evidence | outcome_label_only | resolution: https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx |
| contested_projects | con_baccea70da (Monticello Hills Wind Project, NY) | outcome | advanced_confirmed | blocked_confirmed |
| contested_projects | con_baccea70da (Monticello Hills Wind Project, NY) | finality_evidence | resolution: https://nycourts.gov/REPORTER/3dseries/2015/2015_04355.htm | resolution: https://www.nyiso.com/documents/20142/1407078/NYISO-Interconnection-Queue.xlsx |
| contested_projects | con_baccea70da (Monticello Hills Wind Project, NY) | severity_score | 3 | 4 |
| contested_projects | con_0ce698e51e (Lily Pond Solar, VA) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_0ce698e51e (Lily Pond Solar, VA) | finality_evidence | outcome_label_only | resolution: https://www.dinwiddieva.us/AgendaCenter/ViewFile/Minutes/_10192021-546 |
| contested_projects | con_67b865d0e8 (Laramie Range Wind Project, WY) | finality_evidence | none | resolution: https://cowboystatedaily.com/2026/10/27/laramie-wind-project-gets-state-permit-right-after-pulling-county-applications/ |

## Detail

### restrictions

| @@ | id | state | jurisdiction | date_enacted_iso | notes | primary_source_verdict | primary_source_access | primary_source_url | status_as_of | months_in_force | evidence_level | verification | primary_source_checked_on | date_checked_on | date_evidence_url |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -> | res_9949166272 | ID | Cassia County | ->2023-11-27 | Sabin 2026 entry 6181; rules: Ban / Moratorium (solar); county FIPS 16031 | confirmed | opened | https://www.cassia.gov/media/County%20Code/CountyCode_2023/Title9_Chapter9.pdf | 2026-12-27 | ->37.1 | primary_source | verified | 2026-12-27 | ->2026-12-28 | ->https://www.cassia.gov/media/Commissioners/Minutes/2023/2023_11_27_1%20BoCC%20Recorded%20Minutes.pdf |
| -> | res_7d087d650b | OH | Henry County | ->2023-12-21 | Sabin 2026 entry 5618; rules: Ban / Moratorium (wind) \| Ban / Moratorium (solar); last event 2023; county FIPS 39069 | confirmed | opened | https://henrycountyohio.gov/AgendaCenter/ViewFile/Minutes/_02272025-508 | 2026-12-27 | ->36.3 | primary_source | verified | 2026-12-27 | ->2026-12-28 | ->https://henrycountyohio.gov/AgendaCenter/ViewFile/Minutes/_02272025-508 |
| -> | res_fb9ac28b7f | OH | Henry County | ->2023-12-21 | Sabin 2026 entry 5618; rules: Ban / Moratorium (wind) \| Ban / Moratorium (solar); last event 2023; county FIPS 39069 | confirmed | opened | https://henrycountyohio.gov/AgendaCenter/ViewFile/Minutes/_02272025-508 | 2026-12-27 | ->36.3 | primary_source | verified | 2026-12-27 | ->2026-12-28 | ->https://henrycountyohio.gov/AgendaCenter/ViewFile/Minutes/_02272025-508 |
| -> | res_c7643088bb | ID | Cassia County |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force.->NREL compiled this with large language models; a reviewer checked it against the ordinance on 2026-12-28. NREL does not record whether it is in force. | ->confirmed | ->opened | ->https://www.cassia.gov/media/County%20Code/CountyCode_2023/Title9_Chapter9.pdf | ->2026-12-28 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-28 |  |  |
| --- | res_425b6bd952 | MA | Methuen Town City |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| -> | res_255d66374b | NV | Lander County |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force.->NREL compiled this with large language models; a reviewer checked it against the ordinance on 2026-12-28. NREL does not record whether it is in force. | ->confirmed | ->opened | ->https://www.landercountynv.org/document_center/Commission/Packets/08_25_11.pdf | ->2026-12-28 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-28 |  |  |
| -> | res_f23fd1c1b1 | NY | Ashland Town |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force.->NREL compiled this with large language models; a reviewer checked it against the ordinance on 2026-12-28. NREL does not record whether it is in force. | ->confirmed | ->opened | ->https://cms5.revize.com/revize/chemungcounty/Town%20of%20Ashland%20Zoning%20Ordinance.pdf | ->2026-12-28 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-28 |  |  |
| --- | res_2cb3b6e21a | NY | Catlin Town |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_1c522df1e9 | NY | Wilmington Town |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_61c3945ed8 | NY | Fremont Town |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| -> | res_f8fc3d3390 | NY | Fremont Town |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force.->NREL compiled this with large language models; a reviewer checked it against the ordinance on 2026-12-28. NREL does not record whether it is in force. | ->confirmed | ->opened | ->https://www.fremontny.org/Section%20100%20Town%20Zoning%20Law%20(2016).pdf | ->2026-12-28 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-28 |  |  |
| --- | res_31a8b331d4 | NY | Benton Town |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_dd3454ab3c | PA | South Fayette Township |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_b7883c453a | PA | Bethel Township |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| --- | res_9dd38b14c7 | PA | Warrington Township |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| -> | res_537766e011 | PA | Upper Yoder Township |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force.->NREL compiled this with large language models; a reviewer checked it against the ordinance on 2026-12-28. NREL does not record whether it is in force. | ->confirmed | ->opened | ->https://cambriaplanning.org/wp-content/uploads/2020/10/upperyoderzoning2020.pdf | ->2026-12-28 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-28 |  |  |
| --- | res_f993144447 | PA | West Sadsbury Township |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |
| -> | res_1b104e571c | PA | Union Township |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force.->NREL compiled this with large language models; a reviewer checked it against the ordinance on 2026-12-28. NREL does not record whether it is in force. | ->confirmed | ->opened | ->https://unioncitypa.us/pdf/ordinances/union_township_zoning_amended_2025-09-25.pdf | ->2026-12-28 |  | compiled_flagged->primary_source | unverified->verified | ->2026-12-28 |  |  |
| --- | res_dc4690e455 | PA | West Penn Township |  | NREL compiled this with large language models and asks that it be validated; not verified against the ordinance. NREL does not record whether it is in force. |  |  |  |  |  | compiled_flagged | unverified |  |  |  |

### contested_projects

| @@ | id | state | project_name | severity_score | outcome | finality_evidence | evidence_level | verification | resolution_url | resolution_access | resolution_date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -> | con_bbd76e2b0f | NV | Rough Hat Nye County Solar Project | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx | report_citation->confirmed | unverified->verified | ->https://www.eia.gov/electricity/data/eia860m/xls/november_generator2026.xlsx | ->opened | ->2026-11 |
| -> | con_baccea70da | NY | Monticello Hills Wind Project | 3->4 | advanced_confirmed->blocked_confirmed | resolution: https://nycourts.gov/REPORTER/3dseries/2015/2015_04355.htm->resolution: https://www.nyiso.com/documents/20142/1407078/NYISO-Interconnection-Queue.xlsx | confirmed | verified | https://nycourts.gov/REPORTER/3dseries/2015/2015_04355.htm->https://www.nyiso.com/documents/20142/1407078/NYISO-Interconnection-Queue.xlsx | opened | 2015-05-21->2024-11 |
| -> | con_0ce698e51e | VA | Lily Pond Solar | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.dinwiddieva.us/AgendaCenter/ViewFile/Minutes/_10192021-546 | report_citation->confirmed | unverified->verified | ->https://www.dinwiddieva.us/AgendaCenter/ViewFile/Minutes/_10192021-546 | ->opened | ->2021-10-19 |
| -> | con_67b865d0e8 | WY | Laramie Range Wind Project | 3 | pending | none->resolution: https://cowboystatedaily.com/2026/10/27/laramie-wind-project-gets-state-permit-right-after-pulling-county-applications/ | report_citation | unverified->verified | ->https://cowboystatedaily.com/2026/10/27/laramie-wind-project-gets-state-permit-right-after-pulling-county-applications/ | ->opened | ->2026-10-26 |
