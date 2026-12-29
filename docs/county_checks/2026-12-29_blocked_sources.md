# Records rebuilt from open copies: first pass (2026-12-29)

Fifty-five published restrictions rested on pages whose sites tell automated readers to stay out (`2026-12-29_open_copies.md`). This pass searched Common Crawl, a public archive of the web, for copies of those pages. Two of the 55 now have an open copy that two readers (AI agents, the second working without the first one's reading) checked, which leaves 53. `docs/blocked_sources.md` explains the method.

The search covered the archive's 17 releases from CC-MAIN-2025-33 to CC-MAIN-2026-51. Older releases are not searched yet, because the archive refused further requests that day. The weekly job (`.github/workflows/source-archive.yml`) goes on from there.

## Records with an open copy

| State | Government | Rule | Copy collected | What the copy shows |
|---|---|---|---|---|
| MN | Wilkin County | wind, height limit | 2026-07-19 | The whole October 2025 land use ordinance. Section 19.07 matches the record. |
| AZ | City of Coolidge | solar, height limit | 2026-06-09 | The zoning code, cut short by the archive. Section 906 (Ordinance 22-02, effective 2022-06-09) is whole and matches the record. |

## A record the copy does not support

The archive also holds the Aitkin County, MN tower and wind ordinance, adopted February 12, 2002 (copy collected October 12, 2025). The published wind record, `nrel:wind:27001`, gives a turbine height limit of 130 feet. The ordinance sets 130 feet as a limit on the lowest point of the blade, not on the turbine's height. Both readers saw this, and so did the reading of December 27, 2026. The correction from that reading is in `config/nrel_corrections.json`, but the published table was not rebuilt from that file and still shows 130 feet. The record is logged as disputed in `data/review/verification_log.csv`.

## Held rows with an open source

A held row is a drafted rule that waits in the review queue (`data/review/queue.csv`) and is not published. Two held rows have open sources. No change to them is made here, because another open pull request is editing the queue. They change in a later one:

- Page, AZ (solar, `q_a85d51f2f2`): the city posts its own zoning code at https://cityofpage.org/wp-content/uploads/2023/05/Zoning_Code_FINAL_DRAFT_-_Finished_Copy_1-23-23_BC-ZPM.pdf. The second reader confirmed every field of a version of the row redrafted to cite this copy. That version gives the adoption date as 2023, because the copy prints an effective date (April 22, 2023) but no passage date.
- Jefferson County, OR (wind, `q_7fdaae6f20`): the notice the county filed with the state holds the signed ordinance, O-037-10: https://scholarsbank.uoregon.edu/server/api/core/bitstreams/5d3f0901-e2c5-4020-adde-9ec24c18f8d3/content. The rules in the row agree with it. The quoted text in the row differs from the filed wording, so the quote needs a correction and the row a new second reading.

Neither document can show whether the rule has changed since.

## Not found

This pass also searched for open copies behind the held rows of Halfmoon and Warrington, PA; Lancaster and Montgomery, VA; and Titusville, FL, and found none.

The published moratorium records of Oswego City and Concord, NY stay as they were. A search of the state's filed local laws on December 29, 2026 found no later filing for either. This pass did not find the amended solar text of Guilford County, NC, so that record keeps the older text.
