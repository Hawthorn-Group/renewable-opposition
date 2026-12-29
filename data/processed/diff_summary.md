# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 48 | 2 | 80 |
| contested_projects | 0 | 0 | 2 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

No changes to outcome, status, case_status, finality_evidence, severity_score.

## Detail

### restrictions

| @@ | id | state | jurisdiction | months_in_force |
|---|---|---|---|---|
| -> | res_683dbf36c2 | CA | Imperial | 6.8->6.9 |
| -> | res_d15e0601e4 | CA | San Juan Capistrano | 21.3->21.4 |
| -> | res_e9f1af5f5d | CO | Grand County | 18.1->18.2 |
| -> | res_1ba648b44c | CO | Grand County | 18.1->18.2 |
| -> | res_b0a803b9a1 | CO | Grand County | 18.1->18.2 |
| -> | res_aa0244cd30 | IL | Utica | 8.6->8.7 |
| -> | res_2e44b5dd8f | IL | Utica | 8.6->8.7 |
| -> | res_3b1b9e57c3 | IN | Dearborn County | 10.1->10.2 |
| -> | res_7f59df981c | IN | Dearborn County | 10.1->10.2 |
| -> | res_fb7e366860 | IN | Elkhart | 4.0->4.1 |
| -> | res_5ed8f61ebb | IA | Adair County | 9.3->9.4 |
| -> | res_eb3be1294e | IA | Audubon County | 16.5->16.6 |
| -> | res_4386dd0d91 | KS | Dickinson County | 4.9->5.0 |
| -> | res_faab116695 | KS | Dickinson County | 4.9->5.0 |
| -> | res_e4af898e31 | KS | Dickinson County | 4.9->5.0 |
| -> | res_5c78669185 | KS | Riley County | 7.3->7.4 |
| -> | res_83d055e0a7 | LA | Iberville Parish | 5.4->5.5 |
| -> | res_c2a43ef06b | MI | Hillsdale Township (Hillsdale County) | 6.6->6.7 |
| -> | res_17332b412a | MI | Hillsdale Township (Hillsdale County) | 6.6->6.7 |
| -> | res_47f6518d82 | MI | Hillsdale Township (Hillsdale County) | 6.6->6.7 |
| -> | res_56fcf2fc81 | MI | Huron County (solar and battery storage) | 7.5->7.6 |
| -> | res_2a180b4ea5 | MI | Huron County (solar and battery storage) | 7.5->7.6 |
| -> | res_20b5316c49 | MI | Kalamazoo Township | 5.0->5.1 |
| -> | res_bc38ac7804 | MI | Portage | 10.1->10.2 |
| -> | res_7c97b89755 | MI | Webster Township | 8.2->8.3 |
| -> | res_d9e7cf22f1 | MO | City of Independence | 5.7->5.8 |
| -> | res_f2fbb7f97d | NY | Arietta | 6.4->6.5 |
| -> | res_337e1aa287 | NY | Berne | 19.7->19.8 |
| -> | res_db4c9ecfa0 | NY | Berne | 19.7->19.8 |
| -> | res_b0e70bce37 | NY | Byron | 8.6->8.7 |
| -> | res_8d6bce7db5 | NY | Oyster Bay | 32.6->32.7 |
| -> | res_253610cf32 | NY | Town of Marcellus | 7.7->7.8 |
| -> | res_75251bd006 | NC | City of Wilson | 7.2->7.3 |
| -> | res_a75112e36b | ND | Dunn County | 9.3->9.4 |
| -> | res_f75f6d74fe | ND | Dunn County | 9.3->9.4 |
| -> | res_f56ae22ddd | OH | Village of Lordstown | 5.7->5.8 |
| -> | res_dfb0e7fab7 | PA | West Mahanoy Township | 3.4->3.5 |
| -> | res_ffe719f142 | TN | Anderson County | 6.4->6.5 |
| -> | res_fbd8b99662 | TN | Cocke County | 6.4->6.5 |
| -> | res_238bbaf8f5 | WA | Black Diamond | 9.8->9.9 |
| -> | res_2b9a846f42 | WA | Enumclaw | 22.1->22.2 |
| -> | res_14d759540f | WI | Monroe County | 5.2->5.3 |
| -> | res_3eafc600af | IL | Effingham County, Village of Teutopolis | 42.2->42.3 |
| --- | res_a13c605b79 | NE | Red Willow County |  |
| -> | res_96ea8a1174 | KY | Nicholas County | 3.3->3.4 |
| -> | res_41dacebc09 | KS | Bourbon County | 6.4->6.5 |
| -> | res_fdbf3b9e3d | KS | Bourbon County | 6.4->6.5 |
| -> | res_6cf52bebf8 | NY | Elba | 5.6->5.7 |
| -> | res_533ec0969c | NY | Elba | 5.6->5.7 |
| -> | res_b4bc4c55f3 | NY | Elba | 5.6->5.7 |
| -> | res_f7d31163a7 | CA | Shasta County | 53.5->53.6 |
| -> | res_cde1d38773 | KS | Jefferson County | 23.0->23.1 |
| -> | res_0cf94c07b9 | ME | Cutler Town | 34.4->34.5 |
| -> | res_aea227b6ca | MA | Peru Town | 261.6->261.7 |
| -> | res_97a42c1183 | NY | Chemung Town | 41.5->41.6 |
| -> | res_b4e7540e53 | OH | Wayne County | 41.5->41.6 |
| -> | res_77f3e42af2 | PA | North Cornwall Township | 116.3->116.4 |
| -> | res_15cfa53d80 | RI | Charlestown Town | 183.5->183.6 |
| --- | res_96bcfabb45 | SD | Union County |  |
| -> | res_4d8bde38b4 | OH | Albany | 25.7->25.8 |
| -> | res_ed7d87043d | NY | Salem | 4.5->4.6 |
| -> | res_644b866907 | NY | Essex | 1.5->1.6 |
| -> | res_57c9d5f41f | NY | Essex | 1.5->1.6 |
| -> | res_dbb3d5aa58 | NY | Virgil | 1.5->1.6 |
| -> | res_5a602e0bb7 | NY | Virgil | 1.5->1.6 |
| -> | res_f4c3f2e061 | NY | Denmark | 11.2->11.3 |
| -> | res_856ff7985d | NY | Denmark | 11.2->11.3 |
| -> | res_4057ac91dc | NY | Freedom | 26.2->26.3 |
| -> | res_cc1a85c5ca | NY | Freedom | 26.2->26.3 |
| -> | res_c13367e193 | NY | Mina | 8.6->8.7 |
| -> | res_869e0cb0dd | NY | Cuyler | 8.6->8.7 |
| -> | res_84b58a43a0 | NY | Cuyler | 8.6->8.7 |
| -> | res_9c3fc8d950 | NY | Freedom | 33.3->33.4 |
| -> | res_24297978f5 | NY | Cambria | 10.5->10.6 |
| -> | res_6c35ce9720 | NY | Town of Tupper Lake | 1.6->1.7 |
| -> | res_a450cdc53e | NY | Village of Delhi | 3.4->3.5 |
| -> | res_0e12ebf68b | NY | LaGrange | 7.7->7.8 |
| -> | res_89ad523441 | NY | Sempronius | 3.2->3.3 |
| -> | res_14697cf769 | NY | Hague | 6.6->6.7 |
| -> | res_834862d4de | NY | Lenox | 1.6->1.7 |
| -> | res_06569ad8d7 | NY | Butternuts | 3.6->3.7 |
| -> | res_ebed74a068 | NY | Busti | 45.7->45.8 |
| +++ | res_297c7fe766 | NY | Little Falls | 9.6 |
| +++ | res_2e216a24ed | NY | Winfield |  |
| +++ | res_ad6a1f8949 | NY | Winfield |  |
| +++ | res_d056b0e4e0 | IA | Tama County | 23.8 |
| +++ | res_fe3ab93cdf | IA | Tama County | 23.8 |
| +++ | res_9e08d3f016 | IA | Tama County | 19.3 |
| +++ | res_7706cedf6a | NC | Scotland County |  |
| +++ | res_f69699bc43 | NC | Laurinburg |  |
| +++ | res_d07e7530ba | NC | Laurinburg |  |
| +++ | res_1741f91394 | IA | Lamoni |  |
| +++ | res_beb27bd8f3 | IA | Lamoni |  |
| +++ | res_f86f7b44f5 | IA | O'Brien County |  |
| +++ | res_9ea5a9347d | IA | O'Brien County |  |
| +++ | res_1a2b433348 | IA | O'Brien County |  |
| +++ | res_469d25812b | IA | Paullina |  |
| +++ | res_3ec9895f18 | IA | Paullina |  |
| +++ | res_9ec918fa45 | TN | Maury County |  |
| +++ | res_bb3b658b77 | TN | Maury County |  |
| +++ | res_0619468bb6 | TN | Spring Hill |  |
| +++ | res_802a1c2ce5 | TN | Spring Hill |  |
| +++ | res_e50a890c75 | OH | Plymouth Township |  |
| +++ | res_a3d186936a | OH | Plymouth Township |  |
| +++ | res_8eeb3467df | OH | Ashtabula Township | 193.6 |
| +++ | res_b54991c8c4 | NE | Franklin |  |
| +++ | res_c3d349e0ce | PA | Delaware Township |  |
| +++ | res_579e337116 | PA | Delaware Township |  |
| +++ | res_d1c70ac9c9 | PA | Paupack Township |  |
| +++ | res_14d56ac59e | IL | Peoria County |  |
| +++ | res_d7b87e5418 | PA | Monroe Township |  |
| +++ | res_0a0f9b9f28 | PA | Monroe Township |  |
| +++ | res_ec8b83eb5c | VA | Surry County |  |
| +++ | res_aef4507ec6 | SD | Union County |  |
| +++ | res_0937b0fe56 | GA | Chattahoochee Hills |  |
| +++ | res_7d74ef242b | GA | Chattahoochee Hills |  |
| +++ | res_1b3f5b84cf | ID | Jefferson County |  |
| +++ | res_d391aede94 | GA | Commerce |  |
| +++ | res_9b7758f7f8 | CA | Mono County |  |
| +++ | res_6bb7a237bb | CA | Mono County |  |
| +++ | res_62c84a70e7 | CO | Fremont County |  |
| +++ | res_59a11b6480 | CO | Fremont County |  |
| +++ | res_0077858f51 | IL | Warren County |  |
| +++ | res_3081a53b24 | IL | Warren County |  |
| +++ | res_a3c8c25979 | AZ | Maricopa County |  |
| +++ | res_7cf72a85ef | GA | Putnam County | 4.7 |
| +++ | res_32eba0de5a | GA | Putnam County | 4.7 |
| +++ | res_0e3a9c0747 | GA | Putnam County |  |
| +++ | res_9274e62fdb | AL | Mobile |  |
| +++ | res_20452e4813 | AL | Mobile |  |

### contested_projects

| @@ | id | state | project_name | county_severe_restriction_ids |
|---|---|---|---|---|
| -> | con_8b55fa65cb | IA | Salt Creek Wind | ->queue:q_6c639e72ce |
| -> | con_fd8ac5329d | NY | Columbia Solar | ->queue:q_91a45c9b10 |
