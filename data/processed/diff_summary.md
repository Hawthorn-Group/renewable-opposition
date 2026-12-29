# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 3 | 3 | 0 |
| contested_projects | 0 | 0 | 3 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

No changes to outcome, status, case_status, finality_evidence, severity_score.

## Detail

### restrictions

| @@ | id | state | jurisdiction |
|---|---|---|---|
| --- | res_d6fe69a5d9 | PA | Halfmoon Township |
| --- | res_38d7488925 | PA | Union Township |
| --- | res_861b386015 | PA | Warrington Township |
| +++ | res_22f498f16f | NY | Little Falls |
| +++ | res_cfbdae6739 | NY | Little Falls |
| +++ | res_622e741350 | NY | Winfield |

### contested_projects

| @@ | id | state | project_name | county_severe_restriction_ids |
|---|---|---|---|---|
| -> | con_fd8ac5329d | NY | Columbia Solar | queue:q_91a45c9b10->queue:q_91a45c9b10;queue:q_f258c6b0cd-4 |
| -> | con_2f72288132 | NY | Hardscrabble Wind Power LLC | nrel:wind:3604342664;nrel:wind:3604370794->nrel:wind:3604342664;nrel:wind:3604370794;queue:q_396b983e63 |
| -> | con_d76bd5a24d | NY | Rolling Hills Wind Project | nrel:wind:3604342664;nrel:wind:3604370794->nrel:wind:3604342664;nrel:wind:3604370794;queue:q_396b983e63 |
