# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 5 | 2 | 2 |
| contested_projects | 0 | 0 | 0 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

No changes to outcome, status, case_status, finality_evidence, severity_score.

## Detail

### restrictions

| @@ | id | state | jurisdiction | date_enacted_iso | current_end_date_iso | term | ends_on | ends_on_basis | extensions | months_in_force | status_checked_on | status_evidence_url | status_note | date_checked_on | date_evidence_url |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -> | res_b83c506dfe | OH | Fayette County | ->2023-01-17 | ->2027-12-31 | permanent->temporary | ->2027-12-31 | ->record | ->0 | ->47.4 | ->2026-12-29 | ->https://www.fayette-co-oh.com/AgendaCenter/ViewFile/Minutes/_01172023-136 | ->First adopted: 2023-01-17. Extensions: none found. Runs to: 2027-12-31. The county commissioners' minutes for January 17, 2023 (pages 350 and 351) print the resolution. The one end date applies to wind and solar alike. Parcels zoned industrial (I-1, I-2) are excepted. Later minutes are mostly scans and were not read, so a later repeal is not ruled out. Quoted: "such prohibition to be effective immediately from and after the adoption of this resolution through December 31, 2027." The document was opened again on 2026-12-29 before this row was written. | ->2026-12-29 | ->https://www.fayette-co-oh.com/AgendaCenter/ViewFile/Minutes/_01172023-136 |
| -> | res_8c4f3d791c | OH | Fayette County | ->2023-01-17 | ->2027-12-31 | permanent->temporary | ->2027-12-31 | ->record | ->0 | ->47.4 | ->2026-12-29 | ->https://www.fayette-co-oh.com/AgendaCenter/ViewFile/Minutes/_01172023-136 | ->First adopted: 2023-01-17. Extensions: none found. Runs to: 2027-12-31. The county commissioners' minutes for January 17, 2023 (pages 350 and 351) print the resolution. The one end date applies to wind and solar alike. Parcels zoned industrial (I-1, I-2) are excepted. Later minutes are mostly scans and were not read, so a later repeal is not ruled out. Quoted: "such prohibition to be effective immediately from and after the adoption of this resolution through December 31, 2027." The document was opened again on 2026-12-29 before this row was written. | ->2026-12-29 | ->https://www.fayette-co-oh.com/AgendaCenter/ViewFile/Minutes/_01172023-136 |
| +++ | res_3f8e3af85c | NY | Chautauqua Town | 2024-04-10 |  |  |  |  |  |  |  |  |  | 2026-12-29 | https://itswebny.widen.net/content/pt7lxbnpm7/pdf/0902134380345988.pdf |
| +++ | res_07d2776759 | NY | Little Falls Town | 2020-02-27 |  |  |  |  |  |  |  |  |  | 2026-12-29 | https://townoflittlefallsny.com/wp-content/uploads/2023/12/1-2020-1-Solar-Energy-Regulations-Law-AMENDMENT-TO-LAW-2017-2-2.pdf |
| +++ | res_2e774ec42b | NY | West Turin Town | 2023-12-11 |  |  |  |  |  |  |  |  |  | 2026-12-29 | https://lewiscountyny.gov/wp-content/uploads/2024/01/Town-of-West-Turin-Zoning-Law-2023-Final-1.pdf |
| --- | res_e50a890c75 | OH | Plymouth Township |  |  | permanent |  |  |  |  |  |  |  |  |  |
| --- | res_a3d186936a | OH | Plymouth Township |  |  |  |  |  |  |  |  |  |  |  |  |
| +++ | res_df1afaa208 | OH | Plymouth Township |  |  |  |  |  |  |  |  |  |  |  |  |
| +++ | res_1c7627ff38 | OH | Plymouth Township |  |  |  |  |  |  |  |  |  |  |  |  |
