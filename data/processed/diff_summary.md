# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 29 | 1 | 0 |
| contested_projects | 0 | 0 | 1 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

No changes to outcome, status, case_status, finality_evidence, severity_score.

## Detail

### restrictions

| @@ | id | state | jurisdiction |
|---|---|---|---|
| --- | res_59a7fec45a | ND | Williams County |
| +++ | res_5ce216b88d | IL | Cumberland County |
| +++ | res_4e516eee68 | IL | Cumberland County |
| +++ | res_0d25c5fcef | IL | Cumberland County |
| +++ | res_790397ae7c | IN | Benton County |
| +++ | res_bd9f3d303b | IN | Jefferson County |
| +++ | res_269dd1c227 | KS | Geary County |
| +++ | res_949e3cedbe | KS | Geary County |
| +++ | res_e9c575db43 | KS | Geary County |
| +++ | res_7ebe2d2b49 | KS | Halstead |
| +++ | res_b34127d7ea | MA | Savoy |
| +++ | res_abae002dc8 | MA | Savoy |
| +++ | res_a9a517561c | MA | Pittsfield |
| +++ | res_a6d9f40513 | MI | Clayton Township |
| +++ | res_e1809ae8d0 | MI | Clayton Township |
| +++ | res_5013253a99 | MN | Lake County |
| +++ | res_0e891a0ba1 | NE | Nance County |
| +++ | res_3b7591b84a | NY | Thurston |
| +++ | res_33a938012c | NY | Thurston |
| +++ | res_a118f5fbde | NC | Anson County |
| +++ | res_53a2603d62 | NC | Anson County |
| +++ | res_313ceac41e | NC | Orange County |
| +++ | res_e41a6ffea0 | NC | Carrboro |
| +++ | res_d81f368c45 | ND | Williams County |
| +++ | res_ad8d746d92 | ND | Williams County |
| +++ | res_13509d58ce | ND | Williams County |
| +++ | res_6e92e1485c | PA | Susquehanna County |
| +++ | res_1b2218eecc | PA | Susquehanna County |
| +++ | res_3b25a86af2 | TN | Fayette County |
| +++ | res_cb1de2c1af | TX | Tyler |

### contested_projects

| @@ | id | state | project_name | county_severe_restriction_ids |
|---|---|---|---|---|
| -> | con_4d5f0855f7 | MA | West Hill Turbines | nrel:wind:2500304545;nrel:wind:2500313345;nrel:wind:2500334655;nrel:wind:2500344385;nrel:wind:2500353050->nrel:wind:2500304545;nrel:wind:2500313345;nrel:wind:2500334655;nrel:wind:2500344385;nrel:wind:2500353050;queue:q_431e43a9aa |
