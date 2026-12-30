# Processed data diff

What the last build changed in `data/processed/`, compared with the previous commit. Rows are matched on `id`.

## Row counts

| Entity | Added | Removed | Modified |
|---|---|---|---|
| restrictions | 7 | 0 | 102 |
| contested_projects | 0 | 0 | 0 |
| cases | 0 | 0 | 0 |
| state_policies | 0 | 0 | 0 |

## Tracked field changes

No changes to outcome, status, case_status, finality_evidence, severity_score.

## Detail

### restrictions

| @@ | id | state | jurisdiction | currency | months_in_force |
|---|---|---|---|---|---|
| -> | res_773d6222c2 | CA | Morro Bay | in_force | 23.0->23.1 |
| -> | res_695eb1b7c2 | CT | Morris | in_force | 7.9->8.0 |
| -> | res_c0d909e774 | IL | Lee County | in_force | 9.9->10.0 |
| -> | res_95e862cde6 | IA | Buchanan County | in_force | 11.9->12.0 |
| -> | res_04f17fbf13 | IA | Emmet County | in_force | 23.0->23.1 |
| -> | res_dbb0169a99 | IA | Emmet County | in_force | 23.0->23.1 |
| -> | res_8760f2ed84 | IA | Floyd County | in_force->lapsed_unconfirmed | 37.9 |
| -> | res_724be7d2ef | IA | Palo Alto County | in_force | 19.5->19.6 |
| -> | res_1549faef18 | IA | Plymouth County | in_force | 6.4->6.5 |
| -> | res_d81d000eb7 | IA | Sioux County | in_force | 6.4->6.5 |
| -> | res_da8d7392d2 | IA | Taylor County | in_force | 7.7->7.8 |
| -> | res_ab4f6055cb | IA | Taylor County | in_force | 7.7->7.8 |
| -> | res_80626f807b | KS | Neosho County | in_force | 7.3->7.4 |
| -> | res_53467fb306 | MA | Gill | in_force | 7.8->7.9 |
| -> | res_18eeb625cc | MI | Comstock Charter Township | in_force | 9.4->9.5 |
| -> | res_13b2c28c4d | MI | Comstock Charter Township | in_force | 9.4->9.5 |
| -> | res_56fcf2fc81 | MI | Huron County (solar and battery storage) | in_force->lapsed_unconfirmed | 7.6 |
| -> | res_2a180b4ea5 | MI | Huron County (solar and battery storage) | in_force->lapsed_unconfirmed | 7.6 |
| -> | res_c4c80a20c4 | MI | Zeeland Charter Township | in_force | 3.9->4.0 |
| -> | res_66ae09c41d | MI | Zeeland Charter Township | in_force | 3.9->4.0 |
| -> | res_b32fa63fd5 | MI | Zeeland Charter Township | in_force | 3.9->4.0 |
| -> | res_f5525d524f | MN | Freeborn County | in_force | 16.3->16.4 |
| -> | res_c0e713e505 | MO | Stone County | in_force | 6.8->6.9 |
| -> | res_06095f1a6a | MO | Stone County | in_force | 6.8->6.9 |
| -> | res_fb095cb6d9 | MO | Stone County | in_force | 6.8->6.9 |
| -> | res_1464729221 | MO | Webster County | in_force | 6.4->6.5 |
| -> | res_f7ec40763c | MO | Webster County | in_force | 6.4->6.5 |
| -> | res_90075f68f1 | MO | Webster County | in_force | 6.4->6.5 |
| -> | res_d94d5862e5 | NE | McPherson County | in_force | 6.6->6.7 |
| -> | res_67731ac7c4 | NE | McPherson County | in_force | 6.6->6.7 |
| -> | res_844a301e31 | NE | McPherson County | in_force | 6.6->6.7 |
| -> | res_4f04d73fe8 | NY | Athens | in_force | 9.9->10.0 |
| -> | res_25f533c224 | NY | Bedford | in_force | 28.5->28.6 |
| -> | res_ac4e90f582 | NY | Benson | in_force | 7.9->8.0 |
| -> | res_f13f600cdc | NY | Boston (Erie County) | in_force | 24.8->24.9 |
| -> | res_4dceb69d13 | NY | Camillus | in_force | 9.6->9.7 |
| -> | res_2e66e33e75 | NY | Campbell | in_force | 37.5->37.6 |
| -> | res_37c3bfed00 | NY | Concord | in_force | 29.2->29.3 |
| -> | res_b9c1c9eff7 | NY | Eden | in_force | 23.2->23.3 |
| -> | res_b4d9483faa | NY | Gainesville | in_force | 8.5->8.6 |
| -> | res_810c008942 | NY | Glen Cove | in_force | 19.5->19.6 |
| -> | res_3592f44a5f | NY | Schroeppel | in_force | 10.6->10.7 |
| -> | res_7c75cd47b3 | NY | Southold | in_force | 46.9->47.0 |
| -> | res_32ee6ac456 | NY | Syracuse | in_force | 10.9->11.0 |
| -> | res_53ad076814 | NY | Town of Dunkirk (Chautauqua County) | in_force | 15.4->15.5 |
| -> | res_af396eff30 | NY | Town of Lewis (Lewis County) | in_force | 9.4->9.5 |
| -> | res_1a18216e69 | NY | Town of Lewis (Lewis County) | in_force | 9.4->9.5 |
| -> | res_9f3308cab1 | NY | Town of Lewis (Lewis County) | in_force | 9.4->9.5 |
| -> | res_35efeb1fb2 | NY | Town of Northampton | in_force | 9.3->9.4 |
| -> | res_98610a30d4 | NY | Town of Orangetown | in_force | 4.1->4.2 |
| -> | res_215875f89d | NY | Village of Mayville | in_force | 18.6->18.7 |
| -> | res_430b703492 | NY | Wilton | in_force | 6.9->7.0 |
| -> | res_a7fa2b30f4 | OH | Shawnee Township | in_force | 8.5->8.6 |
| -> | res_a4760c6fff | OH | Shawnee Township | in_force | 8.5->8.6 |
| -> | res_02f577b0a1 | UT | Milford | in_force | 6.4->6.5 |
| -> | res_93ca4a5f53 | WA | Lincoln County | in_force | 3.9->4.0 |
| -> | res_8a23ab8b48 | WA | North Bend | in_force | 7.3->7.4 |
| -> | res_5c7bab9e31 | WA | Puyallup | in_force | 6.9->7.0 |
| -> | res_b87383a66e | KS | Cherokee County | in_force | 12.2->12.3 |
| -> | res_87d3ae709d | KS | Cherokee County | in_force | 12.2->12.3 |
| -> | res_ef13884340 | KS | Cherokee County | in_force | 12.2->12.3 |
| -> | res_06983fc527 | IA | Clarke County | in_force | 24.4->24.5 |
| -> | res_bdff8bd6ce | AR | Carroll County | in_force | 19.9->20.0 |
| -> | res_83371d0298 | AR | Carroll County | in_force | 19.9->20.0 |
| -> | res_fef7abd18a | KS | Wabaunsee County | in_force | 43.9->44.0 |
| -> | res_978e990261 | NE | Greeley County | in_force | 32.9->33.0 |
| -> | res_21b64ad370 | NE | Greeley County | in_force | 32.9->33.0 |
| -> | res_00d7467877 | NY | Broome County | in_force | 12.9->13.0 |
| -> | res_71a0eb71ef | OH | Allen County | in_force | 56.8->56.9 |
| -> | res_70a9395801 | OH | Allen County | in_force | 56.8->56.9 |
| -> | res_b79a811f9e | UT | Delta | in_force | 72.4->72.5 |
| -> | res_5fa622c192 | IL | Assumption | in_force | 32.8->32.9 |
| -> | res_d11b77c189 | IN | Henry County | in_force | 72.4->72.5 |
| -> | res_b4d856d2b4 | MI | Dallas Township | unknown | 63.5->63.6 |
| -> | res_56b9f11ed2 | NY | Newfane Town | unknown | 218.2->218.3 |
| -> | res_4ec5fa9fa2 | NC | Warren County | unknown | 26.4->26.5 |
| -> | res_9f7bf166b3 | CA | City of Tehama | in_force | 133.6->133.7 |
| -> | res_2ad63cd7b3 | NY | Hempstead | in_force | 22.1->22.2 |
| -> | res_3de35160bc | NY | Town of Chautauqua | in_force | 36.5->36.6 |
| -> | res_789bd65f87 | NY | Town of Chautauqua | in_force | 46.2->46.3 |
| -> | res_5b61694fb0 | NY | North Elba | in_force | 2.5->2.6 |
| -> | res_e1bf4ca4a6 | NY | Tioga | in_force | 1.6->1.7 |
| -> | res_fb8610ed48 | NY | City of Oneida | in_force | 1.8->1.9 |
| -> | res_eb102c219b | NY | City of Oneida | in_force | 1.8->1.9 |
| -> | res_8a005f4026 | NY | Carroll | in_force | 1.8->1.9 |
| -> | res_8020fa9166 | NY | Dover | in_force | 2.0->2.1 |
| -> | res_c535647f21 | NY | Town of Homer | in_force | 1.6->1.7 |
| -> | res_6f1c4eb77e | NY | Town of Homer | in_force | 1.6->1.7 |
| -> | res_f458de3258 | NY | Village of Richburg | in_force | 2.5->2.6 |
| -> | res_1d43864db6 | NY | Village of Richburg | in_force | 2.5->2.6 |
| -> | res_3f2169e957 | NY | Clifton Park | in_force | 7.3->7.4 |
| -> | res_297c7fe766 | NY | Little Falls | in_force | 9.6->9.7 |
| -> | res_9e08d3f016 | IA | Tama County | in_force | 19.3->19.4 |
| -> | res_8eeb3467df | OH | Ashtabula Township | in_force | 193.6->193.7 |
| -> | res_7cf72a85ef | GA | Putnam County | in_force | 4.7->4.8 |
| -> | res_32eba0de5a | GA | Putnam County | in_force | 4.7->4.8 |
| -> | res_9b805175ee | NC | Archdale | in_force | 41.1->41.2 |
| -> | res_269dd1c227 | KS | Geary County | in_force | 6.2->6.3 |
| -> | res_949e3cedbe | KS | Geary County | in_force | 6.2->6.3 |
| -> | res_e9c575db43 | KS | Geary County | in_force | 6.2->6.3 |
| -> | res_7ebe2d2b49 | KS | Halstead | in_force | 13.8->13.9 |
| -> | res_33a938012c | NY | Thurston | in_force | 23.2->23.3 |
| +++ | res_073f84a9b7 | NC | Wilkes County | in_force |  |
| +++ | res_2523436650 | NC | Wilkes County | in_force |  |
| +++ | res_9fcc06e055 | NC | North Wilkesboro | in_force |  |
| +++ | res_95e0661233 | NC | Kinston | in_force |  |
| +++ | res_aff52fc9ee | NC | Kinston | in_force |  |
| +++ | res_aa21521fc4 | NC | Person County | in_force |  |
| +++ | res_9e9d07ac33 | NC | Hoke County | in_force |  |
