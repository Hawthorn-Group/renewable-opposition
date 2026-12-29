# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 0 | 0 | 0 |
| contested_projects | 0 | 0 | 1 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| contested_projects | con_baccea70da (Monticello Hills Wind Project, NY) | outcome | blocked_confirmed | advanced_confirmed |
| contested_projects | con_baccea70da (Monticello Hills Wind Project, NY) | finality_evidence | resolution: https://www.nyiso.com/documents/20142/1407078/NYISO-Interconnection-Queue.xlsx | resolution: https://nycourts.gov/REPORTER/3dseries/2015/2015_04355.htm |
| contested_projects | con_baccea70da (Monticello Hills Wind Project, NY) | severity_score | 4 | 3 |

## Detail

### contested_projects

| @@ | id | state | project_name | severity_score | outcome | finality_evidence | resolution_url | resolution_date |
|---|---|---|---|---|---|---|---|---|
| -> | con_baccea70da | NY | Monticello Hills Wind Project | 4->3 | blocked_confirmed->advanced_confirmed | resolution: https://www.nyiso.com/documents/20142/1407078/NYISO-Interconnection-Queue.xlsx->resolution: https://nycourts.gov/REPORTER/3dseries/2015/2015_04355.htm | https://www.nyiso.com/documents/20142/1407078/NYISO-Interconnection-Queue.xlsx->https://nycourts.gov/REPORTER/3dseries/2015/2015_04355.htm | 2024-11->2015-05-21 |
