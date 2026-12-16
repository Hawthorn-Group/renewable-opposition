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
| contested_projects | con_852d6e000e (Bundleflower Solar LLC, IL) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_852d6e000e (Bundleflower Solar LLC, IL) | finality_evidence | outcome_label_only | resolution: https://www.cfact.org/2023/03/11/illinois-town-nixes-solar-desert/ |
| contested_projects | con_a8c1372695 (SolarStone Partners Solar Farm, IL) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_a8c1372695 (SolarStone Partners Solar Farm, IL) | finality_evidence | outcome_label_only | resolution: https://wgfaradio.com/local-news/tazewell-county-rejects-wind-farm-10971 |
| contested_projects | con_80e6d4a4a8 (Goodland Township Solar Project, MI) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_80e6d4a4a8 (Goodland Township Solar Project, MI) | finality_evidence | outcome_label_only | resolution: https://tri-citytimes.com/2022/06/16/solar-permit-denied/ |
| contested_projects | con_8d6adfd92c (Summit Lake Wind Project, MI) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_8d6adfd92c (Summit Lake Wind Project, MI) | finality_evidence | outcome_label_only | resolution: https://www.wnmufm.org/2019-04-22/developer-backs-down-from-lanse-township-wind-farm-project |
| contested_projects | con_b42fc58d44 (Morristown Solar, MN) | outcome | pending | advanced_confirmed |
| contested_projects | con_b42fc58d44 (Morristown Solar, MN) | finality_evidence | none | resolution: https://www.southernminn.com/faribault_daily_news/news/commissioners-approve-solar-project-split-on-zoning-amendments/article_a8af8690-9785-49a5-985d-86e21de2bae3.html |
| contested_projects | con_b42fc58d44 (Morristown Solar, MN) | severity_score | 2 | 1 |
| contested_projects | con_2a93313d10 (Vista Sands Solar, WI) | finality_evidence | none | resolution: https://www.wpr.org/news/doral-vista-sands-solar-project-agreement-protect-prairie-chickens |

## Detail

### contested_projects

| @@ | id | state | project_name | severity_score | outcome | finality_evidence | evidence_level | verification | resolution_url | resolution_access | resolution_date |
|---|---|---|---|---|---|---|---|---|---|---|---|
| -> | con_852d6e000e | IL | Bundleflower Solar LLC | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.cfact.org/2023/03/11/illinois-town-nixes-solar-desert/ | report_citation->confirmed | unverified->verified | ->https://www.cfact.org/2023/03/11/illinois-town-nixes-solar-desert/ | ->opened | ->2023-02 |
| -> | con_a8c1372695 | IL | SolarStone Partners Solar Farm | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://wgfaradio.com/local-news/tazewell-county-rejects-wind-farm-10971 | report_citation->confirmed | unverified->verified | ->https://wgfaradio.com/local-news/tazewell-county-rejects-wind-farm-10971 | ->opened | ->2023-02-22 |
| -> | con_80e6d4a4a8 | MI | Goodland Township Solar Project | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://tri-citytimes.com/2022/06/16/solar-permit-denied/ | report_citation->confirmed | unverified->verified | ->https://tri-citytimes.com/2022/06/16/solar-permit-denied/ | ->opened | ->2022-06-11 |
| -> | con_8d6adfd92c | MI | Summit Lake Wind Project | 4 | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.wnmufm.org/2019-04-22/developer-backs-down-from-lanse-township-wind-farm-project | report_citation->confirmed | unverified->verified | ->https://www.wnmufm.org/2019-04-22/developer-backs-down-from-lanse-township-wind-farm-project | ->opened | ->2019-04 |
| -> | con_b42fc58d44 | MN | Morristown Solar | 2->1 | pending->advanced_confirmed | none->resolution: https://www.southernminn.com/faribault_daily_news/news/commissioners-approve-solar-project-split-on-zoning-amendments/article_a8af8690-9785-49a5-985d-86e21de2bae3.html | report_citation->confirmed | unverified->verified | ->https://www.southernminn.com/faribault_daily_news/news/commissioners-approve-solar-project-split-on-zoning-amendments/article_a8af8690-9785-49a5-985d-86e21de2bae3.html | ->opened | ->2026-01-27 |
| -> | con_2a93313d10 | WI | Vista Sands Solar | 3 | pending | none->resolution: https://www.wpr.org/news/doral-vista-sands-solar-project-agreement-protect-prairie-chickens | report_citation | unverified->verified | ->https://www.wpr.org/news/doral-vista-sands-solar-project-agreement-protect-prairie-chickens | ->opened | ->2025-06-30 |
