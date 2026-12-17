# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 0 | 0 | 63 |
| contested_projects | 4 | 0 | 1 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Column changes

- contested_projects: added `placement_url`, `placement_access`

## Tracked field changes

No changes to outcome, status, case_status, finality_evidence, severity_score.

## Detail

### restrictions

| @@ | id | state | jurisdiction | months_in_force |
|---|---|---|---|---|
| -> | res_683dbf36c2 | CA | Imperial | 6.4->6.5 |
| -> | res_d15e0601e4 | CA | San Juan Capistrano | 20.9->21.0 |
| -> | res_e9f1af5f5d | CO | Grand County | 17.7->17.8 |
| -> | res_1ba648b44c | CO | Grand County | 17.7->17.8 |
| -> | res_b0a803b9a1 | CO | Grand County | 17.7->17.8 |
| -> | res_aa0244cd30 | IL | Utica | 8.2->8.3 |
| -> | res_2e44b5dd8f | IL | Utica | 8.2->8.3 |
| -> | res_3b1b9e57c3 | IN | Dearborn County | 9.7->9.8 |
| -> | res_7f59df981c | IN | Dearborn County | 9.7->9.8 |
| -> | res_fb7e366860 | IN | Elkhart | 3.6->3.7 |
| -> | res_5ed8f61ebb | IA | Adair County | 8.9->9.0 |
| -> | res_eb3be1294e | IA | Audubon County | 16.1->16.2 |
| -> | res_4386dd0d91 | KS | Dickinson County | 4.5->4.6 |
| -> | res_faab116695 | KS | Dickinson County | 4.5->4.6 |
| -> | res_e4af898e31 | KS | Dickinson County | 4.5->4.6 |
| -> | res_5c78669185 | KS | Riley County | 6.9->7.0 |
| -> | res_83d055e0a7 | LA | Iberville Parish | 5.0->5.1 |
| -> | res_afc4608b28 | MI | Gun Plain Charter Township | 4.3->4.4 |
| -> | res_c2a43ef06b | MI | Hillsdale Township (Hillsdale County) | 6.2->6.3 |
| -> | res_17332b412a | MI | Hillsdale Township (Hillsdale County) | 6.2->6.3 |
| -> | res_47f6518d82 | MI | Hillsdale Township (Hillsdale County) | 6.2->6.3 |
| -> | res_56fcf2fc81 | MI | Huron County (solar and battery storage) | 7.1->7.2 |
| -> | res_2a180b4ea5 | MI | Huron County (solar and battery storage) | 7.1->7.2 |
| -> | res_20b5316c49 | MI | Kalamazoo Township | 4.6->4.7 |
| -> | res_bc38ac7804 | MI | Portage | 9.7->9.8 |
| -> | res_7c97b89755 | MI | Webster Township | 7.8->7.9 |
| -> | res_d9e7cf22f1 | MO | City of Independence | 5.3->5.4 |
| -> | res_f2fbb7f97d | NY | Arietta | 6.0->6.1 |
| -> | res_337e1aa287 | NY | Berne | 19.3->19.4 |
| -> | res_db4c9ecfa0 | NY | Berne | 19.3->19.4 |
| -> | res_2c3ebcd3e6 | NY | Byron | 8.2->8.3 |
| -> | res_b0e70bce37 | NY | Byron | 8.2->8.3 |
| -> | res_018eb34b3d | NY | Denmark (Lewis County) | 10.4->10.5 |
| -> | res_cb60d4b791 | NY | Denmark (Lewis County) | 10.4->10.5 |
| -> | res_beaaa41e63 | NY | Hurley | 14.5->14.6 |
| -> | res_d70061dcc7 | NY | Lysander (Onondaga County) | 38.8->38.9 |
| -> | res_253610cf32 | NY | Town of Marcellus | 7.3->7.4 |
| -> | res_75251bd006 | NC | City of Wilson | 6.8->6.9 |
| -> | res_a75112e36b | ND | Dunn County | 8.9->9.0 |
| -> | res_f75f6d74fe | ND | Dunn County | 8.9->9.0 |
| -> | res_f56ae22ddd | OH | Village of Lordstown | 5.3->5.4 |
| -> | res_dfb0e7fab7 | PA | West Mahanoy Township | 3.0->3.1 |
| -> | res_ffe719f142 | TN | Anderson County | 6.0->6.1 |
| -> | res_fbd8b99662 | TN | Cocke County | 6.0->6.1 |
| -> | res_238bbaf8f5 | WA | Black Diamond | 9.4->9.5 |
| -> | res_2b9a846f42 | WA | Enumclaw | 21.7->21.8 |
| -> | res_14d759540f | WI | Monroe County | 4.8->4.9 |
| -> | res_3eafc600af | IL | Effingham County, Village of Teutopolis | 41.8->41.9 |
| -> | res_96ea8a1174 | KY | Nicholas County | 2.9->3.0 |
| -> | res_41dacebc09 | KS | Bourbon County | 6.0->6.1 |
| -> | res_fdbf3b9e3d | KS | Bourbon County | 6.0->6.1 |
| -> | res_ea5a10d01b | KS | Crawford County | 12.1->12.2 |
| -> | res_bcee17309a | KS | Crawford County | 12.1->12.2 |
| -> | res_f7d31163a7 | CA | Shasta County | 53.1->53.2 |
| -> | res_cde1d38773 | KS | Jefferson County | 22.6->22.7 |
| -> | res_0cf94c07b9 | ME | Cutler Town | 34.0->34.1 |
| -> | res_aea227b6ca | MA | Peru Town | 261.2->261.3 |
| -> | res_97a42c1183 | NY | Chemung Town | 41.1->41.2 |
| -> | res_b4e7540e53 | OH | Wayne County | 41.1->41.2 |
| -> | res_77f3e42af2 | PA | North Cornwall Township | 115.9->116.0 |
| -> | res_6cf52bebf8 | NY | Elba | 5.2->5.3 |
| -> | res_533ec0969c | NY | Elba | 5.2->5.3 |
| -> | res_b4bc4c55f3 | NY | Elba | 5.2->5.3 |

### contested_projects

| @@ | id | state | project_name | county_fips_all | county_fips_method |
|---|---|---|---|---|---|
| -> | con_fe6a4f2a28 | NY | Quiogue Solar Project | 36003->36103 | name->override |
| +++ | con_0c7a6292cc | IL | Invenergy wind farm (Vermilion and Champaign counties) | 17183 | name |
| +++ | con_bd52357a27 | NH | Jericho Mountain Wind Phase II (Jericho Power LLC) | 33007 | name |
| +++ | con_6e199bde90 | OK | Kingfisher Wind | 40073 | name |
| +++ | con_3100e56dc7 | UT | Latigo Wind Park | 49037 | name |
