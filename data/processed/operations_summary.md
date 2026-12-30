# Operations summary

Generated 2026-12-30 by `scripts/operations_summary.py`. Every number counts rows another module wrote; check it against the file named in the key.

## Published

3159 renewables-only restriction instruments (1131 severe, 622 verified, 42 past their end date with no confirmed extension, 786 severe ones in states whose siting law limits local reach); 599 contested projects (338 confirmed); 45 cases.

Decided projects (events older than 90 days): 393, of which 232 blocked; confirmed outcomes only: 333, 186 blocked. Conditional on opposition being tracked; see headline_metrics.md.

## Held back

507 rows quarantined by the QC gate (`data/processed/qc_report.md` lists each with what releases it): 499 PRIMARY_SOURCE_CONTRADICTS, 8 SCOPE_DATA_CENTER_ONLY.

## Worklists

| Worklist | Rows | Notes |
|---|---:|---|
| outcome_worklist.csv | 250 | 95 overdue, 6 with decision language in their text, 21 with a located source |
| restriction_worklist.csv | 2621 | 49 lapsed, 191 sole severe in a county, 13 with a located source |
| negative_check_worklist.csv | 57 | 57 no check on record |
| adjacency_worklist.csv | 289 | neighbours of blocked projects not yet examined |
| fips_misses.csv | 61 | 49 several_counties, 9 not_a_2024_county, 3 not_in_lookup |

## Review and promotion

Queue: 313 promoted, 62 rejected, 53 confirmed, 5 pending, 23 awaiting_review, 137 lead. Case candidates: 233 (46 promoted, 8 started by a reviewer).

Promotion trail: 523 decisions from 2026-10-13 to 2026-12-30 (new or changed decisions only): 363 promoted, 66 held, 62 rejected, 31 awaiting_review, 1 unpublished.

| Date | File | Action | What | Reason |
|---|---|---|---|---|
| 2026-12-30 | queue.csv | promoted | IA Woodbury County |  |
| 2026-12-30 | queue.csv | promoted | NC Hoke County |  |
| 2026-12-30 | queue.csv | promoted | NC Person County |  |
| 2026-12-30 | queue.csv | promoted | NC Kinston |  |
| 2026-12-30 | queue.csv | promoted | NC North Wilkesboro |  |
| 2026-12-30 | queue.csv | promoted | NC Wilkes County |  |
| 2026-12-29 | queue.csv | promoted | OH Plymouth Township |  |
| 2026-12-29 | queue.csv | promoted | MO Holden |  |

## What checking found

Reviewers' verdicts on primary sources, by the source family of the instrument checked (`data/review/restriction_sources.csv`). A reliability measured on what was checked, never extrapolated to the rows nobody has read.

| Source family | Instruments checked | Confirmed | Contradicted | Opened | Archived | Snippet |
|---|---:|---:|---:|---:|---:|---:|
| Moratorium Nation | 121 | 72 | 49 | 118 | 3 | 0 |
| NREL | 443 | 241 | 202 | 440 | 3 | 0 |
| Sabin | 231 | 55 | 176 | 226 | 5 | 0 |
| review queue | 8 | 4 | 4 | 6 | 2 | 0 |

Outcome resolutions: 362 (182 blocked_confirmed, 149 advanced_confirmed, 29 pending, 2 restricted_conditional; by access 7 archived, 355 opened).

## Live intake and fetched sources

Per source in `data/raw/manifest.csv`: requests made, new content stored, unchanged and failed; when the content last changed; leads parse.py queued (`data/raw/parse_state.csv`) and what review made of them in the queue. A lead is never published until a reviewer triages it.

| Source | Requests | Stored | Unchanged | Failed | Last fetch | Last changed | Leads queued | Queue now |
|---|---:|---:|---:|---:|---|---|---:|---|
| courtlistener_renewables | 10 | 10 | 0 | 0 | 2026-12-22 | 2026-12-22 | 14 | 3 lead, 3 pending, 8 rejected |
| gdelt_renewable_news | 45 | 23 | 0 | 22 | 2026-12-22 | 2026-12-22 | 23 | 2 confirmed, 6 lead, 8 promoted, 7 rejected |
| legistar_renewable_matters | 110 | 14 | 61 | 35 | 2026-12-22 | 2026-12-02 | 50 | 1 awaiting_review, 20 confirmed, 8 promoted, 21 rejected |
| moratorium_nation_upstream | 10 | 3 | 6 | 1 | 2026-12-22 | 2026-11-17 |  |  |
| nrel_solar_ordinances_2025 | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| nrel_wind_ordinances_2025 | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| ny_dos_local_laws | 7 | 7 | 0 | 0 | 2026-12-22 | 2026-12-22 | 165 | 7 awaiting_review, 109 lead, 35 promoted, 14 rejected |
| ny_ores_permit_applications | 10 | 9 | 1 | 0 | 2026-12-22 | 2026-12-22 | 9 | 1 lead, 8 rejected |
| sabin_2026_09_landing_html | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_projects_csv | 2 | 1 | 1 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_report_html | 2 | 2 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_report_pdf | 2 | 0 | 0 | 2 | 2026-10-09 |  |  |  |
| sabin_2026_09_restrictions_csv | 2 | 1 | 1 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_web_database_projects | 10 | 1 | 9 | 0 | 2026-12-22 | 2026-10-13 |  |  |
| sabin_web_database_restrictions | 10 | 2 | 8 | 0 | 2026-12-22 | 2026-11-03 |  |  |

Last error by source: gdelt_renewable_news (2026-12-22: 429 Client Error: Too Many Requests for url: https://api.gdeltproject.org/api/v2/doc/doc?query=%28%22solar+farm%22+OR+%22solar+project%22+OR+%22solar+facility%2); legistar_renewable_matters (2026-12-22: 403 Client Error: Forbidden for url: https://webapi.legistar.com/v1/dane/matters?%24filter=substringof%28%27solar%27%2CMatterTitle%29+or+substringof%28%27photov); moratorium_nation_upstream (2026-10-13: 403 Client Error: Forbidden for url: https://api.github.com/repos/mjbommar/moratorium-data-2026/commits?path=data/moratorium_inventory.csv&per_page=1); sabin_2026_09_report_pdf (2026-10-09: 403 Client Error: Forbidden for url: https://scholarship.law.columbia.edu/cgi/viewcontent.cgi?article=1281&context=sabin_climate_change).

## History and archive

392 snapshot rows over 5 published files; 40 headline changes recorded (2026-09-29 to 2026-12-30). Sources: 332, of which 64 have an Internet Archive snapshot.
