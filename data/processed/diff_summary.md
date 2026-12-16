# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 0 | 0 | 0 |
| contested_projects | 0 | 0 | 6 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| contested_projects | con_e59748fa98 (North Sky River Project, CA) | outcome | advanced_unverified | advanced_confirmed |
| contested_projects | con_e59748fa98 (North Sky River Project, CA) | finality_evidence | outcome_label_only | resolution: https://www.eia.gov/electricity/data/eia860m/xls/october_generator2026.xlsx |
| contested_projects | con_f5e8bbd668 (Walker Ridge Wind Energy Project, CA) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_f5e8bbd668 (Walker Ridge Wind Energy Project, CA) | finality_evidence | outcome_label_only | resolution: https://www.lakeconews.com/news/71836-blm-denies-permit-for-walker-ridge-wind-energy-project |
| contested_projects | con_b88853886c (Indigo Solar Project, IL) | outcome | blocked_unverified | advanced_confirmed |
| contested_projects | con_b88853886c (Indigo Solar Project, IL) | finality_evidence | outcome_label_only | resolution: https://wincoil.gov/images/government/meeting-agendas-minutes/minutes/2024_Minutes/County_Board_Minutes_9-5-24.pdf |
| contested_projects | con_b88853886c (Indigo Solar Project, IL) | severity_score | 4 | 1 |
| contested_projects | con_40013b21d0 (Portside Solar, MI) | outcome | blocked_unverified | advanced_confirmed |
| contested_projects | con_40013b21d0 (Portside Solar, MI) | finality_evidence | outcome_label_only | resolution: https://www.fortgratiot.us/download/13087/portside-solar-judgement-2024-l5771-p163.pdf |
| contested_projects | con_40013b21d0 (Portside Solar, MI) | severity_score | 4 | 1 |
| contested_projects | con_a70a73ed1c (Gopher State Solar Project, MN) | outcome | pending | advanced_confirmed |
| contested_projects | con_a70a73ed1c (Gopher State Solar Project, MN) | finality_evidence | none | resolution: https://www.grandforksherald.com/business/minnesota-puc-approves-two-solar-energy-projects-in-western-minnesota |
| contested_projects | con_a70a73ed1c (Gopher State Solar Project, MN) | severity_score | 2 | 1 |
| contested_projects | con_058276bc0b (Cardinal-Hickory Creek Transmission Line, WI) | outcome | advanced_unverified | advanced_confirmed |
| contested_projects | con_058276bc0b (Cardinal-Hickory Creek Transmission Line, WI) | finality_evidence | outcome_label_only | resolution: https://pbswisconsin.org/news-item/three-utility-companies-complete-cardinal-hickory-creek-transmission-line/ |

## Detail

### contested_projects

| @@ | id | state | project_name | severity_score | outcome | finality_evidence | evidence_level | verification | resolution_url | resolution_access | resolution_date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -> | con_e59748fa98 | CA | North Sky River Project | 3 | advanced_unverified->advanced_confirmed | outcome_label_only->resolution: https://www.eia.gov/electricity/data/eia860m/xls/october_generator2026.xlsx | report_citation->confirmed | unverified->verified | ->https://www.eia.gov/electricity/data/eia860m/xls/october_generator2026.xlsx | ->opened | ->2012-12 |
| -> | con_f5e8bbd668 | CA | Walker Ridge Wind Energy Project | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.lakeconews.com/news/71836-blm-denies-permit-for-walker-ridge-wind-energy-project | report_citation->confirmed | unverified->verified | ->https://www.lakeconews.com/news/71836-blm-denies-permit-for-walker-ridge-wind-energy-project | ->opened | ->2022-02-25 |
| -> | con_b88853886c | IL | Indigo Solar Project | 4->1 | blocked_unverified->advanced_confirmed | outcome_label_only->resolution: https://wincoil.gov/images/government/meeting-agendas-minutes/minutes/2024_Minutes/County_Board_Minutes_9-5-24.pdf | report_citation->confirmed | unverified->verified | ->https://wincoil.gov/images/government/meeting-agendas-minutes/minutes/2024_Minutes/County_Board_Minutes_9-5-24.pdf | ->opened | ->2024-09-05 |
| -> | con_40013b21d0 | MI | Portside Solar | 4->1 | blocked_unverified->advanced_confirmed | outcome_label_only->resolution: https://www.fortgratiot.us/download/13087/portside-solar-judgement-2024-l5771-p163.pdf | report_citation->confirmed | unverified->verified | ->https://www.fortgratiot.us/download/13087/portside-solar-judgement-2024-l5771-p163.pdf | ->opened | ->2024-11-19 |
| -> | con_a70a73ed1c | MN | Gopher State Solar Project | 2->1 | pending->advanced_confirmed | none->resolution: https://www.grandforksherald.com/business/minnesota-puc-approves-two-solar-energy-projects-in-western-minnesota | report_citation->confirmed | unverified->verified | ->https://www.grandforksherald.com/business/minnesota-puc-approves-two-solar-energy-projects-in-western-minnesota | ->opened | ->2025-08-07 |
| -> | con_058276bc0b | WI | Cardinal-Hickory Creek Transmission Line | 3 | advanced_unverified->advanced_confirmed | outcome_label_only->resolution: https://pbswisconsin.org/news-item/three-utility-companies-complete-cardinal-hickory-creek-transmission-line/ | report_citation->confirmed | unverified->verified | ->https://pbswisconsin.org/news-item/three-utility-companies-complete-cardinal-hickory-creek-transmission-line/ | ->opened | ->2024-09-26 |
