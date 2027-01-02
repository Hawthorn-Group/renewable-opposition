# Operations summary

Generated 2027-01-02 by `scripts/operations_summary.py`. Every number counts rows another module wrote; check it against the file named in the key.

## Published

3158 renewables-only restriction instruments (1123 severe, 638 verified, 31 past their end date with no confirmed extension, 778 severe ones in states whose siting law limits local reach); 599 contested projects (342 confirmed); 45 cases.

Decided projects (events older than 90 days): 394, of which 233 blocked; confirmed outcomes only: 337, 190 blocked. Conditional on opposition being tracked; see headline_metrics.md.

## Held back

531 rows quarantined by the QC gate (`data/processed/qc_report.md` lists each with what releases it): 523 PRIMARY_SOURCE_CONTRADICTS, 8 SCOPE_DATA_CENTER_ONLY.

## Worklists

| Worklist | Rows | Notes |
|---|---:|---|
| outcome_worklist.csv | 246 | 130 overdue, 6 with decision language in their text, 21 with a located source |
| restriction_worklist.csv | 2599 | 40 lapsed, 185 sole severe in a county, 9 with a located source |
| negative_check_worklist.csv | 71 | 71 no check on record |
| adjacency_worklist.csv | 296 | neighbours of blocked projects not yet examined |
| fips_misses.csv | 61 | 49 several_counties, 9 not_a_2024_county, 3 not_in_lookup |

## Review and promotion

Queue: 331 promoted, 62 rejected, 54 confirmed, 5 pending, 24 awaiting_review, 216 lead. Case candidates: 233 (46 promoted, 8 started by a reviewer).

Promotion trail: 543 decisions from 2026-10-13 to 2027-01-02 (new or changed decisions only): 381 promoted, 67 held, 62 rejected, 32 awaiting_review, 1 unpublished.

| Date | File | Action | What | Reason |
|---|---|---|---|---|
| 2027-01-02 | queue.csv | promoted | SC Greenville |  |
| 2027-01-02 | queue.csv | promoted | SC Fountain Inn |  |
| 2027-01-02 | queue.csv | promoted | NC Hayesville |  |
| 2027-01-02 | queue.csv | held | NC Clay County | status lifted: the instrument is no longer in force, so it is not published |
| 2027-01-02 | queue.csv | promoted | NC Clay County |  |
| 2027-01-01 | queue.csv | promoted | SC Chesterfield County |  |
| 2027-01-01 | queue.csv | promoted | NC Alleghany County |  |
| 2027-01-01 | queue.csv | promoted | KS Marion County |  |

## What checking found

Reviewers' verdicts on primary sources, by the source family of the instrument checked (`data/review/restriction_sources.csv`). A reliability measured on what was checked, never extrapolated to the rows nobody has read.

| Source family | Instruments checked | Confirmed | Contradicted | Opened | Archived | Snippet |
|---|---:|---:|---:|---:|---:|---:|
| Moratorium Nation | 122 | 69 | 53 | 119 | 3 | 0 |
| NREL | 448 | 242 | 206 | 445 | 3 | 0 |
| Sabin | 243 | 58 | 185 | 238 | 5 | 0 |
| review queue | 12 | 5 | 7 | 10 | 2 | 0 |

Outcome resolutions: 366 (186 blocked_confirmed, 149 advanced_confirmed, 29 pending, 2 restricted_conditional; by access 7 archived, 359 opened).

## Live intake and fetched sources

Per source in `data/raw/manifest.csv`: requests made, new content stored, unchanged and failed; when the content last changed; leads parse.py queued (`data/raw/parse_state.csv`) and what review made of them in the queue. A lead is never published until a reviewer triages it.

| Source | Requests | Stored | Unchanged | Failed | Last fetch | Last changed | Leads queued | Queue now |
|---|---:|---:|---:|---:|---|---|---:|---|
| courtlistener_renewables | 11 | 11 | 0 | 0 | 2026-12-30 | 2026-12-30 | 16 | 5 lead, 3 pending, 8 rejected |
| gdelt_article_list | 1 | 1 | 0 | 0 | 2026-12-30 | 2026-12-30 | 61 | 61 lead |
| gdelt_renewable_news | 50 | 27 | 0 | 23 | 2026-12-30 | 2026-12-30 | 23 | 2 confirmed, 6 lead, 8 promoted, 7 rejected |
| legistar_renewable_matters | 121 | 14 | 61 | 46 | 2026-12-30 | 2026-12-02 | 50 | 1 awaiting_review, 20 confirmed, 8 promoted, 21 rejected |
| moratorium_nation_upstream | 11 | 3 | 7 | 1 | 2026-12-30 | 2026-11-17 |  |  |
| nrel_solar_ordinances_2025 | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| nrel_wind_ordinances_2025 | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| ny_dos_local_laws | 8 | 8 | 0 | 0 | 2026-12-30 | 2026-12-30 | 177 | 7 awaiting_review, 121 lead, 35 promoted, 14 rejected |
| ny_ores_permit_applications | 11 | 10 | 1 | 0 | 2026-12-30 | 2026-12-30 | 9 | 1 lead, 8 rejected |
| sabin_2026_09_landing_html | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_projects_csv | 2 | 1 | 1 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_report_html | 2 | 2 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_report_pdf | 2 | 0 | 0 | 2 | 2026-10-09 |  |  |  |
| sabin_2026_09_restrictions_csv | 2 | 1 | 1 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_web_database_projects | 11 | 2 | 9 | 0 | 2026-12-30 | 2026-12-30 |  |  |
| sabin_web_database_restrictions | 11 | 3 | 8 | 0 | 2026-12-30 | 2026-12-30 |  |  |

Last error by source: gdelt_renewable_news (2026-12-30: 429 Client Error: Too Many Requests for url: https://api.gdeltproject.org/api/v2/doc/doc?query=%28%22solar+farm%22+OR+%22solar+project%22+OR+%22wind+farm%22+OR+); legistar_renewable_matters (2026-12-30: 403 Client Error: Forbidden for url: https://webapi.legistar.com/v1/dane/matters?%24filter=substringof%28%27solar%27%2CMatterTitle%29+or+substringof%28%27photov); moratorium_nation_upstream (2026-10-13: 403 Client Error: Forbidden for url: https://api.github.com/repos/mjbommar/moratorium-data-2026/commits?path=data/moratorium_inventory.csv&per_page=1); sabin_2026_09_report_pdf (2026-10-09: 403 Client Error: Forbidden for url: https://scholarship.law.columbia.edu/cgi/viewcontent.cgi?article=1281&context=sabin_climate_change).

## History and archive

415 snapshot rows over 5 published files; 43 headline changes recorded (2026-09-29 to 2027-01-02). Sources: 346, of which 64 have an Internet Archive snapshot.
