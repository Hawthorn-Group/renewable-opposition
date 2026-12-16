# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 0 | 0 | 0 |
| contested_projects | 0 | 0 | 7 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| contested_projects | con_d633396f06 (Galloo Island Wind Project, NY) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_d633396f06 (Galloo Island Wind Project, NY) | finality_evidence | outcome_label_only | resolution: https://www.nny360.com/news/developer-pulls-plug-on-wind-farm-plan/article_4f0b7186-184a-5a57-aa7a-33283b872c41.html |
| contested_projects | con_4560096e95 (Gate of Heaven Solar Farm, NY) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_4560096e95 (Gate of Heaven Solar Farm, NY) | finality_evidence | outcome_label_only | resolution: https://www.theexaminernews.com/mount-pleasant-planning-board-rejects-gate-of-heaven-solar-farm/ |
| contested_projects | con_89fccd94e4 (Mad River Wind Farm, NY) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_89fccd94e4 (Mad River Wind Farm, NY) | finality_evidence | outcome_label_only | resolution: https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BA47C247E-0FB5-4E47-8E49-1356FF2F406B%7D |
| contested_projects | con_1cad258a1f (Chipmunk Solar, OH) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_1cad258a1f (Chipmunk Solar, OH) | finality_evidence | outcome_label_only | resolution: https://www.sciotopost.com/pickaway-opposition-wins-against-solar-as-largest-solar-farm-pulls-out-of-williamsport/ |
| contested_projects | con_2f3d272ef3 (Honey Creek Wind, OH) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_2f3d272ef3 (Honey Creek Wind, OH) | finality_evidence | outcome_label_only | resolution: https://www.yahoo.com/news/crawford-county-voters-uphold-ban-154128535.html |
| contested_projects | con_c5f6fa0044 (One Energy Wind, OH) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_c5f6fa0044 (One Energy Wind, OH) | finality_evidence | outcome_label_only | resolution: https://www.wind-watch.org/news/2019/03/15/city-planning-commission-rejects-wind-turbine-plans/ |
| contested_projects | con_b6bed8d991 (Seneca Wind, OH) | outcome | blocked_unverified | blocked_confirmed |
| contested_projects | con_b6bed8d991 (Seneca Wind, OH) | finality_evidence | outcome_label_only | resolution: https://www.windpowerengineering.com/spower-suspends-planning-of-200-mw-seneca-wind-project-in-ohio/ |

## Detail

### contested_projects

| @@ | id | state | project_name | outcome | finality_evidence | evidence_level | verification | resolution_url | resolution_access | resolution_date |
|---|---|---|---|---|---|---|---|---|---|---|
| -> | con_d633396f06 | NY | Galloo Island Wind Project | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.nny360.com/news/developer-pulls-plug-on-wind-farm-plan/article_4f0b7186-184a-5a57-aa7a-33283b872c41.html | report_citation->confirmed | unverified->verified | ->https://www.nny360.com/news/developer-pulls-plug-on-wind-farm-plan/article_4f0b7186-184a-5a57-aa7a-33283b872c41.html | ->opened | ->2019-02 |
| -> | con_4560096e95 | NY | Gate of Heaven Solar Farm | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.theexaminernews.com/mount-pleasant-planning-board-rejects-gate-of-heaven-solar-farm/ | report_citation->confirmed | unverified->verified | ->https://www.theexaminernews.com/mount-pleasant-planning-board-rejects-gate-of-heaven-solar-farm/ | ->opened | ->2021-09-02 |
| -> | con_89fccd94e4 | NY | Mad River Wind Farm | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BA47C247E-0FB5-4E47-8E49-1356FF2F406B%7D | report_citation->confirmed | unverified->verified | ->https://documents.dps.ny.gov/public/Common/ViewDoc.aspx?DocRefId=%7BA47C247E-0FB5-4E47-8E49-1356FF2F406B%7D | ->opened | ->2020-12-07 |
| -> | con_1cad258a1f | OH | Chipmunk Solar | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.sciotopost.com/pickaway-opposition-wins-against-solar-as-largest-solar-farm-pulls-out-of-williamsport/ | report_citation->confirmed | unverified->verified | ->https://www.sciotopost.com/pickaway-opposition-wins-against-solar-as-largest-solar-farm-pulls-out-of-williamsport/ | ->opened | ->2022-12-22 |
| -> | con_2f3d272ef3 | OH | Honey Creek Wind | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.yahoo.com/news/crawford-county-voters-uphold-ban-154128535.html | report_citation->confirmed | unverified->verified | ->https://www.yahoo.com/news/crawford-county-voters-uphold-ban-154128535.html | ->opened | ->2022-11-08 |
| -> | con_c5f6fa0044 | OH | One Energy Wind | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.wind-watch.org/news/2019/03/15/city-planning-commission-rejects-wind-turbine-plans/ | report_citation->confirmed | unverified->verified | ->https://www.wind-watch.org/news/2019/03/15/city-planning-commission-rejects-wind-turbine-plans/ | ->opened | ->2019-03-14 |
| -> | con_b6bed8d991 | OH | Seneca Wind | blocked_unverified->blocked_confirmed | outcome_label_only->resolution: https://www.windpowerengineering.com/spower-suspends-planning-of-200-mw-seneca-wind-project-in-ohio/ | report_citation->confirmed | unverified->verified | ->https://www.windpowerengineering.com/spower-suspends-planning-of-200-mw-seneca-wind-project-in-ohio/ | ->opened | ->2020-01 |
