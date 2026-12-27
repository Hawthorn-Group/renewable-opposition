# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 0 | 0 | 32 |
| contested_projects | 0 | 0 | 0 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

No changes to outcome, status, case_status, finality_evidence, severity_score.

## Detail

### restrictions

| @@ | id | state | jurisdiction | currency | ends_on | ends_on_basis | extensions | last_extended_on | months_in_force |
|---|---|---|---|---|---|---|---|---|---|
| -> | res_c71cadf8a3 | IL | Sterling | in_force | ->2027-03-07 | ->term | 0 |  | 3.6 |
| -> | res_0a3624cb01 | MI | Fayette Township (Hillsdale County) | pending | 2027-07 | term | 0 |  | 5.9-> |
| -> | res_eabd8ef980 | MI | Fayette Township (Hillsdale County) | pending | 2027-07 | term | 0 |  | 5.9-> |
| -> | res_1ac7711660 | MO | Jackson County | in_force->lapsed_unconfirmed | ->2026-12-19 | ->term | 0 |  | 6.2->5.9 |
| -> | res_d926683703 | NY | Chester (Orange County) | in_force |  |  | 2->1 | 2026-08-26->2025-07-23 |  |
| -> | res_89a27e52ab | NY | Islip | in_force->lapsed_unconfirmed | ->2026-09-30 | ->text | 1 |  | 33.3->30.4 |
| -> | res_8a9ca78001 | NY | Mentz | in_force->lapsed_unconfirmed | ->2026-09-30 | ->text | 0 |  | 18.9->16.0 |
| -> | res_d2f7cc44db | NY | Milton (Saratoga County) | in_force->lapsed_unconfirmed | ->2026-07-29 | ->text | 1 |  | 24.9->19.9 |
| -> | res_9ef0c42509 | NY | Milton (Saratoga County) | in_force->lapsed_unconfirmed | ->2026-07-29 | ->text | 1 |  | 24.9->19.9 |
| -> | res_8d6bce7db5 | NY | Oyster Bay | in_force | ->2027-04-30 | ->text | 1 |  | 32.9 |
| -> | res_79f9e5b0eb | NY | Rose | in_force->lapsed_unconfirmed | ->2026-07-03 | ->text | 0 |  |  |
| -> | res_2757b344b6 | NY | Rose | in_force->lapsed_unconfirmed | ->2026-07-03 | ->text | 0 |  |  |
| -> | res_53ad076814 | NY | Town of Dunkirk (Chautauqua County) | in_force->lapsed_unconfirmed | ->2026-09 | ->term | 1 |  | 15.9->13.0 |
| -> | res_6dcb5d629d | AZ | Mohave County | lapsed_unconfirmed | 2024-02->2024-06 | term | 0 |  | 4.9->9.0 |
| -> | res_2664c17668 | CA | City of Escondido | in_force->lapsed_unconfirmed | ->2024-12 | ->term | 0 |  | ->3.0 |
| -> | res_ec49ac6c1c | CO | Montrose County | in_force->lapsed_unconfirmed | ->2025-06 | ->term | 1 |  | ->33.0 |
| -> | res_c719b6987c | CO | Montrose County | in_force->lapsed_unconfirmed | ->2025-06 | ->term | 1 |  | ->33.0 |
| -> | res_770f894a32 | IL | Tazewell County | in_force->lapsed_unconfirmed | ->2023-01 | ->term | 0 |  | ->7.0 |
| -> | res_d5a397855b | IN | Kosciusko County | in_force->lapsed_unconfirmed | ->2019-10 | ->term | 1 |  | ->10.0 |
| -> | res_8d1fe5890b | IN | Kosciusko County | in_force->lapsed_unconfirmed | ->2019-10 | ->term | 1 |  | ->10.0 |
| -> | res_1763d8603c | ME | Dexter | in_force->lapsed_unconfirmed | ->2024-11 | ->term | 0 |  | ->7.0 |
| -> | res_4f803fd80e | MN | Traverse County | in_force->lapsed_unconfirmed | ->2025-02 | ->term | 1 |  | ->12.9 |
| -> | res_6afa58c33d | MN | Traverse County | in_force->lapsed_unconfirmed | ->2025-02 | ->term | 1 |  | ->12.9 |
| -> | res_fd7a5036d8 | ND | Grand Forks County | in_force->lapsed_unconfirmed | ->2023-08-15 | ->text | 1 |  |  |
| -> | res_bf2650c977 | NY | Broome County | in_force->lapsed_unconfirmed | ->2024-05 | ->term | 1 |  | ->33.0 |
| -> | res_4a5e5e4312 | NY | Preble | in_force->lapsed_unconfirmed | ->2025-11 | ->term | 0 |  | ->10.0 |
| -> | res_a830ee38a5 | NY | Town of Clifton Park | in_force->lapsed_unconfirmed | ->2026-04 | ->term | 1 |  | ->13.0 |
| -> | res_84f6ab3894 | NY | Town of Glenville | lapsed_unconfirmed | 2026-04->2024-04 | term | 0 |  | 25.0 |
| -> | res_b53ecfef95 | NY | Town of Southampton | in_force->lapsed_unconfirmed | ->2025-01 | ->term | 1 |  | ->24.0 |
| -> | res_514a7eba39 | KS | Crawford County | pending |  |  |  |  | 5.6-> |
| -> | res_c30c5a7b7d | IL | Shelby County | pending |  |  | 0 |  | 20.6-> |
| -> | res_e8848a908a | IL | Shelby County | pending |  |  | 0 |  | 20.6-> |
