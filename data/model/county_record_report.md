# County record score

Written by `scripts/county_record_score.py` from `config/county_record_score.json` (version 2026-11-20). Do not edit by hand.

**What the score is.** How restrictive a county is for wind, solar and battery storage, on one rubric, read from its own record: the restriction instruments placed in it, a listed move from no zoning to zoning, and the outcomes of its contested projects. A county with no record is scored on its Renewable Headwind Score (`data/model/county_restriction_scores.csv`) as a prior. Internal: no page, county report or headline figure reads it.

## Counties by tier

| Tier | Counties | Meaning |
|---|---:|---|
| closed | 64 | Closed: a moratorium or ban in force, or rules that act as one, county-wide |
| severe | 241 | Severe: rules likely to block most projects |
| restrictive | 336 | Restrictive: material rules, or blocked projects |
| regulated | 698 | Regulated but open: rules in force, projects approved under them |
| open | 560 | Open: nothing restrictive on record |
| no_record | 1245 | No record and no negative check: scored on the profile prior alone |

## Reference counties

| County | Tier | Combined (U.S. percentile) | Record points | Instruments | Zoning | Blocked | Approval credit | Headwind score (decile) | Top instrument |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| Nicholas, KY | closed | 43.31 (98.6) | 43.31 | 43.31 | 0.0 | 0 | 0.0 | 0.0317 (1) | queue:q_ef439d5e2f (setback, severity 3, in_force, Nicholas County) |
| Cherokee, KS | closed | 55.36 (99.8) | 55.36 | 46.36 | 9.0 | 0 | 0.0 | 0.2385 (7) | queue:q_011039b3ee (moratorium, severity 4, in_force, Cherokee County) |
| Harris, TX | restrictive | 21.5 (88.0) | 21.5 | 15.0 | 0.0 | 10 | 7.5 | 0.2735 (8) | queue:q_bbb012a590-2 (setback, severity 3, in_force, Pasadena) |
| Linn, IA | restrictive | 16.0 (83.4) | 16.0 | 18.0 | 0.0 | 0 | 9.0 | 0.6705 (10) | queue:q_67a202417a (setback, severity 2, in_force, Linn County) |

## State preemption

Each rule in `state_preemption` caps the severity a local instrument counts at (1 where a state permit replaces local approval, 2 where statute caps local rules or a state body may set them aside), for the governments it binds. A size threshold is read against the median of the state's recent plants of that technology, or 100 MW where the state has fewer than 5. `tier_local` and `combined_local` are the score with no cap.

| Rule | Mechanism | Ceiling | Binds | Technology: threshold, state reference size | Counties capped | Points removed |
|---|---|---:|---|---|---:|---:|
| IL-local_preemption-1 | statutory_ceiling | 2 | county | solar: any size, 100.0 MW; wind: any size, 192.5 MW | 14 | 288.92 |
| IL-local_preemption-2 | statutory_ceiling | 2 | county | battery_storage: any size, 100 (fallback) MW | 2 | 49.17 |
| IL-local_preemption-3 | discretionary_override | 2 | county | solar: 50 MW, 100.0 MW; wind: 50 MW, 192.5 MW; battery_storage: 50 MW, 100 (fallback) MW | 15 | 312.95 |
| MD-local_preemption-1 | statutory_ceiling | 2 | all_local | solar: 1 MW, 45.0 MW | 3 | 63.9 |
| MD-local_preemption-2 | statutory_ceiling | 2 | all_local | battery_storage: any size, 100 (fallback) MW | 0 | 0 |
| WI-local_preemption-1 | replaces_local | 1 | all_local | solar: 100 MW, 100.0 MW; wind: 100 MW, 100 (fallback) MW | 27 | 320.23 |
| WI-local_preemption-2 | statutory_ceiling | 2 | all_local | solar: any size, 100.0 MW; wind: any size, 100 (fallback) MW | 0 | 0 |
| MA-local_preemption-1 | statutory_ceiling | 2 | all_local | solar: any size, 100 (fallback) MW | 0 | 0 |
| MA-local_preemption-2:large | replaces_local | 1 | all_local | solar: 25 MW, 100 (fallback) MW; wind: 25 MW, 100 (fallback) MW; battery_storage: 100 MWh, 100 (fallback) MW | 13 | 265.74 |
| MA-local_preemption-2:small | statutory_ceiling | 2 | all_local | solar: any size, 100 (fallback) MW; wind: any size, 100 (fallback) MW; battery_storage: any size, 100 (fallback) MW | 0 | 0 |
| FL-local_preemption-1 | replaces_local | 1 | all_local | solar: 75 MW, 74.5 MW | 0 | 0 |
| FL-local_preemption-2 | statutory_ceiling | 2 | county | solar: any size, 74.5 MW | 0 | 0 |
| MN-local_preemption-1 | replaces_local | 1 | all_local | solar: 50 MW, 50.0 MW; wind: 5 MW, 155.0 MW; battery_storage: 10 MW, 100 (fallback) MW | 58 | 912.19 |
| IA-local_preemption-1 | discretionary_override | 2 | all_local | solar: 25 MW, 100.0 MW; battery_storage: 25 MWh, 100 (fallback) MW | 23 | 357.56 |
| MI-local_preemption-1 | replaces_local | 1 | all_local | solar: 50 MW, 100.0 MW; wind: 100 MW, 159.3 MW; battery_storage: 50 MW, 118.45 MW | 65 | 953.79 |
| OH-local_preemption-1 | replaces_local | 1 | non_county | solar: 50 MW, 120.0 MW; wind: 5 MW, 100 (fallback) MW | 4 | 58.23 |
| RI-local_preemption-1 | replaces_local | 1 | all_local | solar: 40 MW, 100 (fallback) MW; wind: 40 MW, 100 (fallback) MW | 4 | 39.58 |
| CT-local_preemption-1 | replaces_local | 1 | all_local | solar: 1 MW, 100 (fallback) MW; wind: 1 MW, 100 (fallback) MW; battery_storage: any size, 100 (fallback) MW | 6 | 100.14 |
| VT-local_preemption-1 | replaces_local | 1 | all_local | solar: any size, 100 (fallback) MW; wind: any size, 100 (fallback) MW; battery_storage: any size, 100 (fallback) MW | 11 | 180.62 |
| CA-local_preemption-1 | replaces_local | 1 | all_local | solar: 50 MW, 156.75 MW; wind: 50 MW, 58.85 MW; battery_storage: 200 MWh, 122.3 MW | 31 | 548.89 |
| WA-local_preemption-1 | discretionary_override | 2 | all_local | solar: any size, 100 (fallback) MW; wind: any size, 100 (fallback) MW; battery_storage: any size, 100 (fallback) MW | 8 | 166.17 |
| NY-local_preemption-1 | discretionary_override | 2 | all_local | solar: 25 MW, 20.0 MW; wind: 25 MW, 118.6 MW | 45 | 140.48 |
| NM-local_preemption-1 | discretionary_override | 2 | all_local | solar: 300 MW, 193.0 MW; wind: 300 MW, 315.6 MW | 2 | 19.8 |
| SC-local_preemption-1 | discretionary_override | 2 | all_local | solar: 75 MW, 74.95 MW; wind: 75 MW, 100 (fallback) MW | 3 | 48.6 |
| OR-local_preemption-1 | replaces_local | 1 | all_local | wind: 300 MW, 100 (fallback) MW | 0 | 0 |

340 counties have record points removed and 67 without a record have their prior lowered by the cap; 253 change tier.

| Tier with no cap | closed | severe | restrictive | regulated | open | no_record |
|---|---:|---:|---:|---:|---:|---:|
| closed | 64 | 11 | 10 | 6 | 1 | 0 |
| severe | 0 | 230 | 42 | 54 | 3 | 0 |
| restrictive | 0 | 0 | 284 | 60 | 21 | 0 |
| regulated | 0 | 0 | 0 | 578 | 45 | 0 |
| open | 0 | 0 | 0 | 0 | 490 | 0 |
| no_record | 0 | 0 | 0 | 0 | 0 | 1245 |

Rows are the tier with no cap, columns the tier scored.

### Largest reductions

| County | Tier (no cap to scored) | Combined (no cap to scored) | Record points removed | Rules |
|---|---|---|---:|---|
| Yolo, CA | closed to regulated | 47.35 to 4.5 | 54.52 | CA-local_preemption-1 |
| Freeborn, MN | closed to regulated | 45.35 to 4.5 | 50.36 | MN-local_preemption-1 |
| Genesee, MI | closed to regulated | 47.42 to 7.92 | 39.5 | MI-local_preemption-1 |
| Chisago, MN | closed to open | 41.72 to 2.85 | 47.72 | MN-local_preemption-1 |
| Marathon, WI | closed to regulated | 48.16 to 9.54 | 51.5 | WI-local_preemption-1 |
| Kalamazoo, MI | closed to regulated | 41.3 to 4.18 | 44.19 | MI-local_preemption-1 |
| Anoka, MN | severe to regulated | 39.06 to 4.2 | 42.38 | MN-local_preemption-1 |
| Berrien, MI | closed to regulated | 41.38 to 6.62 | 34.76 | MI-local_preemption-1 |
| Morrison, MN | severe to regulated | 39.19 to 4.5 | 42.15 | MN-local_preemption-1 |
| Ramsey, MN | severe to regulated | 38.82 to 4.2 | 44.5 | MN-local_preemption-1 |
| Allegan, MI | severe to regulated | 37.1 to 3.2 | 33.9 | MI-local_preemption-1 |
| Santa Clara, CA | severe to regulated | 36.39 to 3.04 | 41.85 | CA-local_preemption-1 |
| El Dorado, CA | severe to regulated | 37.23 to 4.2 | 42.38 | CA-local_preemption-1 |
| Butte, CA | severe to regulated | 36.27 to 4.5 | 40.7 | CA-local_preemption-1 |
| Yakima, WA | severe to regulated | 38.0 to 7.28 | 30.72 | WA-local_preemption-1 |
| Shasta, CA | severe to regulated | 34.0 to 3.4 | 30.6 | CA-local_preemption-1 |
| Merced, CA | severe to open | 33.16 to 2.7 | 38.0 | CA-local_preemption-1 |
| Effingham, IL | closed to restrictive | 41.85 to 12.34 | 39.35 | IL-local_preemption-1;IL-local_preemption-3 |
| Iosco, MI | severe to regulated | 33.6 to 4.76 | 36.8 | MI-local_preemption-1 |
| Crow Wing, MN | severe to regulated | 33.0 to 4.4 | 28.6 | MN-local_preemption-1 |

### Partial exemptions

The cap still applies in these counties; a site inside the exempt area is not covered by it.

- Lee, IL: 55 ILCS 5/5-12020(u)(3) exempts land in a certified enterprise zone, classified industrial by 2023-01-27, within 4 miles of the I-88/I-39 interchange.
- Ogle, IL: the same carve-out as Lee (55 ILCS 5/5-12020(u)(3)); the interchange is in Ogle County.
- Madison, IL: 55 ILCS 5/5-12020(u)(4) exempts the area bounded by Drexelius, Fosterburg and Wolf Roads.

### Read and not applied

- CO-local_preemption-1: Covers only facilities proposed by a public utility or power authority; independent developers do not get it.
- KY-local_preemption-1: A Court of Appeals ruling (May 29, 2026), not a statute, and not final while the county's motion for Supreme Court review is pending. It holds that only a county with a planning and zoning commission can adopt rules that take priority over a siting board certificate; it does not address moratoriums. Recorded as context and not applied, so Kentucky county instruments keep their full severity until the ruling is final.
- IN-local_preemption-1: Limits a local moratorium to one year with no renewal; it shortens the instrument, which its currency already records, but does not cap its severity while in force.
- MS-local_preemption-1: Limits only local decommissioning and financial assurance terms.
- NJ-local_preemption-1: Makes these facilities a permitted use only in industrial and commercial districts and on rooftops, landfills, brownfields and similar sites; a rule on agricultural land, where most projects go, is not reached.
- NV-local_preemption-1: Protects an owner's own solar or wind system on the owner's property, not utility-scale projects.
- OH-local_opt_out-1: Gives county commissioners power to bar projects, the reverse of preemption; it is why OH-local_preemption-1 does not reach county instruments.
- VA-local_preemption-1: Reaches only storage added inside a parcel whose solar facility already holds a local special exception or similar permit, and only up to the solar facility's capacity. Stand-alone storage and the solar approval itself still go through the locality.

## Combined score by decile

Deciles of U.S. counties ranked by combined score, ties broken by Headwind score. `combined_normal` is the same rank as a standard normal score.

| Decile | Counties | Combined score (lowest to highest) | Normal score (lowest to highest) |
|---:|---:|---|---|
| 1 | 315 | 0.0 to 0.69 | -3.542 to -1.281 |
| 2 | 314 | 0.69 to 1.7 | -1.279 to -0.842 |
| 3 | 315 | 1.7 to 2.69 | -0.841 to -0.524 |
| 4 | 314 | 2.69 to 3.9 | -0.523 to -0.253 |
| 5 | 314 | 3.9 to 5.18 | -0.253 to 0.0 |
| 6 | 315 | 5.31 to 6.75 | 0.0 to 0.253 |
| 7 | 314 | 6.81 to 10.0 | 0.254 to 0.524 |
| 8 | 315 | 10.0 to 12.82 | 0.525 to 0.842 |
| 9 | 314 | 12.83 to 24.55 | 0.843 to 1.281 |
| 10 | 314 | 24.59 to 62.55 | 1.283 to 3.542 |

## Highest combined scores

| County | Tier | Combined | Top instrument |
|---|---|---:|---|
| Henry, IN | closed | 62.55 | nrel:solar:18065 (ban, severity 4, in_force, Henry County) |
| Crawford, OH | closed | 57.0 | sabin:REC-0346 (ban, severity 4, in_force, Crawford County) |
| Columbiana, OH | closed | 56.55 | sabin:REC-0345 (ban, severity 4, in_force, Columbiana County) |
| Fulton, NY | closed | 56.34 | sabin:S26R-5738 (ban, severity 4, in_force, Fulton County) |
| Rush, IN | closed | 55.88 | nrel:solar:18139 (setback, severity 3, in_force, Rush County) |
| Cherokee, KS | closed | 55.36 | queue:q_011039b3ee (moratorium, severity 4, in_force, Cherokee County) |
| Allen, OH | closed | 54.0 | sabin:REC-0340 (ban, severity 4, in_force, Allen County) |
| Auglaize, OH | closed | 54.0 | sabin:REC-0341 (ban_or_moratorium, severity 4, in_force, Auglaize County) |
| Adams, NE | closed | 53.88 | sabin:S26R-5809 (ban, severity 4, in_force, Adams County) |
| Brown, KS | closed | 53.13 | mn:ks-brown-county-2026 (moratorium, severity 4, in_force, Brown County) |
| Mason, KY | closed | 53.0 | nrel:wind:21161 (setback, severity 3, in_force, Mason County) |
| Lancaster, PA | closed | 53.0 | nrel:wind:4207121344 (moratorium, severity 4, in_force, East Lampeter Township) |
| Marion, OH | closed | 51.0 | sabin:S26R-5612 (ban_or_moratorium, severity 4, in_force, Marion County) |
| Lackawanna, PA | closed | 50.0 | nrel:wind:4206911240 (setback, severity 3, unknown, Carbondale Township) |
| Crawford, KS | closed | 49.1 | queue:q_c0783bb26d (moratorium, severity 4, in_force, Crawford County) |
## Build-out

755 counties have at least one uncontested plant counted as an approval (1767 plants); for 377 of them it is the only evidence on record.


## Record against Headwind score

1379 counties have a record. Of those in the top three Headwind deciles, 343 are open or regulated on their record; of those in the bottom three, 19 are closed or severe. These are the counties where the two scores disagree most.

