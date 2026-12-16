# Operations summary

Generated 2026-12-16 by `scripts/operations_summary.py`. Every number counts rows another module wrote; check it against the file named in the key.

## Published

3173 renewables-only restriction instruments (1200 severe, 236 verified, 33 past their end date with no confirmed extension, 827 severe ones in states whose siting law limits local reach); 579 contested projects (220 confirmed); 39 cases.

Decided projects (events older than 90 days): 354, of which 228 blocked; confirmed outcomes only: 219, 117 blocked. Conditional on opposition being tracked; see headline_metrics.md.

## Held back

247 rows quarantined by the QC gate (`data/processed/qc_report.md` lists each with what releases it): 239 PRIMARY_SOURCE_CONTRADICTS, 8 SCOPE_DATA_CENTER_ONLY.

## Worklists

| Worklist | Rows | Notes |
|---|---:|---|
| outcome_worklist.csv | 339 | 121 overdue, 8 with decision language in their text, 0 with a located source |
| restriction_worklist.csv | 3020 | 40 lapsed, 246 sole severe in a county, 8 with a located source |
| negative_check_worklist.csv | 17 | 17 no check on record |
| adjacency_worklist.csv | 251 | neighbours of blocked projects not yet examined |
| fips_misses.csv | 62 | 50 several_counties, 9 not_a_2024_county, 3 not_in_lookup |

## Review and promotion

Queue: 63 promoted, 4 rejected, 6 confirmed, 2 pending, 4 awaiting_review, 248 lead. Case candidates: 230 (40 promoted, 8 started by a reviewer).

Promotion trail: 134 decisions from 2026-10-13 to 2026-12-04 (new or changed decisions only): 104 promoted, 16 held, 9 awaiting_review, 4 rejected, 1 unpublished.

| Date | File | Action | What | Reason |
|---|---|---|---|---|
| 2026-12-04 | queue.csv | promoted | NY Ellery |  |
| 2026-12-04 | queue.csv | promoted | NY Ellery |  |
| 2026-12-04 | queue.csv | promoted | NY Ellery |  |
| 2026-12-04 | queue.csv | promoted | NY Huntington |  |
| 2026-12-04 | queue.csv | promoted | NY Elba |  |
| 2026-12-03 | queue.csv | promoted | VA City of Chesapeake |  |
| 2026-12-03 | queue.csv | promoted | VA City of Chesapeake |  |
| 2026-12-03 | queue.csv | promoted | UT Emery County |  |

## What checking found

Reviewers' verdicts on primary sources, by the source family of the instrument checked (`data/review/restriction_sources.csv`). A reliability measured on what was checked, never extrapolated to the rows nobody has read.

| Source family | Instruments checked | Confirmed | Contradicted | Opened | Archived | Snippet |
|---|---:|---:|---:|---:|---:|---:|
| Moratorium Nation | 81 | 48 | 33 | 77 | 4 | 0 |
| NREL | 238 | 120 | 118 | 235 | 3 | 0 |
| Sabin | 83 | 29 | 54 | 78 | 5 | 0 |
| review queue | 5 | 3 | 2 | 5 | 0 | 0 |

Outcome resolutions: 229 (113 blocked_confirmed, 100 advanced_confirmed, 14 pending, 2 restricted_conditional; by access 7 archived, 222 opened).

## Live intake and fetched sources

Per source in `data/raw/manifest.csv`: requests made, new content stored, unchanged and failed; when the content last changed; leads parse.py queued (`data/raw/parse_state.csv`) and what review made of them in the queue. A lead is never published until a reviewer triages it.

| Source | Requests | Stored | Unchanged | Failed | Last fetch | Last changed | Leads queued | Queue now |
|---|---:|---:|---:|---:|---|---|---:|---|
| courtlistener_renewables | 9 | 9 | 0 | 0 | 2026-12-15 | 2026-12-15 | 11 | 11 lead |
| gdelt_renewable_news | 40 | 19 | 0 | 21 | 2026-12-15 | 2026-12-15 | 23 | 23 lead |
| legistar_renewable_matters | 99 | 14 | 61 | 24 | 2026-12-15 | 2026-12-02 | 50 | 50 lead |
| moratorium_nation_upstream | 9 | 3 | 5 | 1 | 2026-12-15 | 2026-11-17 |  |  |
| nrel_solar_ordinances_2025 | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| nrel_wind_ordinances_2025 | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| ny_dos_local_laws | 6 | 6 | 0 | 0 | 2026-12-15 | 2026-12-15 | 155 | 155 lead |
| ny_ores_permit_applications | 9 | 8 | 1 | 0 | 2026-12-15 | 2026-12-15 | 8 | 8 lead |
| sabin_2026_09_landing_html | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_projects_csv | 2 | 1 | 1 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_report_html | 2 | 2 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_report_pdf | 2 | 0 | 0 | 2 | 2026-10-09 |  |  |  |
| sabin_2026_09_restrictions_csv | 2 | 1 | 1 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_web_database_projects | 9 | 1 | 8 | 0 | 2026-12-15 | 2026-10-13 |  |  |
| sabin_web_database_restrictions | 9 | 2 | 7 | 0 | 2026-12-15 | 2026-11-03 |  |  |

Last error by source: gdelt_renewable_news (2026-12-08: 429 Client Error: Too Many Requests for url: https://api.gdeltproject.org/api/v2/doc/doc?query=%28%22solar+farm%22+OR+%22solar+project%22+OR+%22wind+farm%22+OR+); legistar_renewable_matters (2026-12-15: 403 Client Error: Forbidden for url: https://webapi.legistar.com/v1/dane/matters?%24filter=substringof%28%27solar%27%2CMatterTitle%29+or+substringof%28%27photov); moratorium_nation_upstream (2026-10-13: 403 Client Error: Forbidden for url: https://api.github.com/repos/mjbommar/moratorium-data-2026/commits?path=data/moratorium_inventory.csv&per_page=1); sabin_2026_09_report_pdf (2026-10-09: 403 Client Error: Forbidden for url: https://scholarship.law.columbia.edu/cgi/viewcontent.cgi?article=1281&context=sabin_climate_change).

## History and archive

247 snapshot rows over 5 published files; 32 headline changes recorded (2026-09-29 to 2026-12-16). Sources: 95, of which 58 have an Internet Archive snapshot.
