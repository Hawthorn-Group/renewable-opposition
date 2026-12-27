# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 1 | 0 | 1 |
| contested_projects | 0 | 0 | 0 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

| Entity | Row | Column | Before | After |
|---|---|---|---|---|
| restrictions | res_37f75edc9b (Mower County, MN) | severity_score | 3 | 2 |

## Detail

### restrictions

| @@ | id | state | restriction_type | severity_score | description | jurisdiction | date_text | mechanisms | severity_basis | primary_source_verdict | primary_source_access | primary_source_url | ordinance_url | status_as_of | evidence_level | verification | primary_source_checked_on |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| +++ | res_bf75974b05 | MN | setback | 2 | Dodge County wind siting ordinance, as compiled by NREL: setback from property line (non-participating) 5 rotor diameters on the north-south axis and 3 on the east-west axis, for commercial turbines under 5 MW; setback from structures (non-participating) 1000 feet for commercial turbines under 5 MW | Dodge County |  | setback | restricting mechanism (default) | confirmed | opened | https://www.co.dodge.mn.us/Chapter%2016%20%20Performance%20Standards_10_13_26.pdf | https://www.co.dodge.mn.us/Chapter%2016%20%20Performance%20Standards_10_13_26.pdf | 2026-12-27 | primary_source | verified | 2026-12-27 |
| -> | res_37f75edc9b | MN | height_limit->setback | 3->2 | Mower County wind siting ordinance, as compiled by NREL: height limit 100 (in meters); maximum project size 17400 kW; setback from property line (non-participating) 5 rotor diameters; setback from structures (non-participating) 1000 feet->Mower County wind siting ordinance, as compiled by NREL: setback from property line (non-participating) 1 times tip height, at least 400 feet for turbines under 5 MW; setback from structures (non-participating) 750 feet for turbines under 5 MW | Mower County | 2024->2008 | height limit, cap on project size, setback->setback | wind height limit->restricting mechanism (default) | ->confirmed | ->opened | ->https://www.co.mower.mn.us/DocumentCenter/View/5257/Mower-County-Zoning-Ordinance-updated-10092026- | https://puc.eip.mn.gov/sites/default/files/2024-01/pdfs/07da134f-2ed3-4a09-8981-ba957a6bb6ee.pdf->https://www.co.mower.mn.us/DocumentCenter/View/5257/Mower-County-Zoning-Ordinance-updated-10092026- | ->2026-12-27 | compiled_flagged->primary_source | unverified->verified | ->2026-12-27 |
