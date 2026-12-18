# Operations summary

Generated 2026-12-18 by `scripts/operations_summary.py`. Every number counts rows another module wrote; check it against the file named in the key.

## Published

3129 renewables-only restriction instruments (1189 severe, 289 verified, 32 past their end date with no confirmed extension, 817 severe ones in states whose siting law limits local reach); 599 contested projects (237 confirmed); 39 cases.

Decided projects (events older than 90 days): 366, of which 227 blocked; confirmed outcomes only: 236, 132 blocked. Conditional on opposition being tracked; see headline_metrics.md.

## Held back

293 rows quarantined by the QC gate (`data/processed/qc_report.md` lists each with what releases it): 285 PRIMARY_SOURCE_CONTRADICTS, 8 SCOPE_DATA_CENTER_ONLY.

## Worklists

| Worklist | Rows | Notes |
|---|---:|---|
| outcome_worklist.csv | 319 | 120 overdue, 8 with decision language in their text, 0 with a located source |
| restriction_worklist.csv | 2921 | 39 lapsed, 240 sole severe in a county, 5 with a located source |
| negative_check_worklist.csv | 17 | 17 no check on record |
| adjacency_worklist.csv | 253 | neighbours of blocked projects not yet examined |
| fips_misses.csv | 62 | 50 several_counties, 9 not_a_2024_county, 3 not_in_lookup |

## Review and promotion

Queue: 85 promoted, 36 rejected, 19 confirmed, 5 pending, 4 awaiting_review, 184 lead. Case candidates: 230 (40 promoted, 8 started by a reviewer).

Promotion trail: 204 decisions from 2026-10-13 to 2026-12-18 (new or changed decisions only): 126 promoted, 36 rejected, 32 held, 9 awaiting_review, 1 unpublished.

| Date | File | Action | What | Reason |
|---|---|---|---|---|
| 2026-12-18 | queue.csv | promoted | IN Vigo County |  |
| 2026-12-18 | queue.csv | held | IL Montgomery County | missing description |
| 2026-12-18 | queue.csv | held | MS Hinds County | access is snippet (only search-index text was seen); the source has to be opened or archived first, then set access to opened or archived |
| 2026-12-18 | queue.csv | held | WY Wyoming Board of Land Commissioners v. Stephens Land and Livestock, LLC and Michael Stephens | access is snippet (only search-index text was seen); the source has to be opened or archived first, then set access to opened or archived |
| 2026-12-18 | queue.csv | rejected |  |  |
| 2026-12-18 | queue.csv | promoted | IL Peoria County |  |
| 2026-12-18 | queue.csv | promoted | NY Herkimer County |  |
| 2026-12-18 | queue.csv | rejected |  |  |

## What checking found

Reviewers' verdicts on primary sources, by the source family of the instrument checked (`data/review/restriction_sources.csv`). A reliability measured on what was checked, never extrapolated to the rows nobody has read.

| Source family | Instruments checked | Confirmed | Contradicted | Opened | Archived | Snippet |
|---|---:|---:|---:|---:|---:|---:|
| Moratorium Nation | 84 | 49 | 35 | 81 | 3 | 0 |
| NREL | 322 | 170 | 152 | 319 | 3 | 0 |
| Sabin | 92 | 32 | 60 | 87 | 5 | 0 |
| review queue | 5 | 3 | 2 | 5 | 0 | 0 |

Outcome resolutions: 249 (128 blocked_confirmed, 102 advanced_confirmed, 17 pending, 2 restricted_conditional; by access 7 archived, 242 opened).

## Live intake and fetched sources

Per source in `data/raw/manifest.csv`: requests made, new content stored, unchanged and failed; when the content last changed; leads parse.py queued (`data/raw/parse_state.csv`) and what review made of them in the queue. A lead is never published until a reviewer triages it.

| Source | Requests | Stored | Unchanged | Failed | Last fetch | Last changed | Leads queued | Queue now |
|---|---:|---:|---:|---:|---|---|---:|---|
| courtlistener_renewables | 9 | 9 | 0 | 0 | 2026-12-15 | 2026-12-15 | 11 | 3 pending, 8 rejected |
| gdelt_renewable_news | 40 | 19 | 0 | 21 | 2026-12-15 | 2026-12-15 | 23 | 2 confirmed, 7 lead, 8 promoted, 6 rejected |
| legistar_renewable_matters | 99 | 14 | 61 | 24 | 2026-12-15 | 2026-12-02 | 50 | 10 confirmed, 22 lead, 8 promoted, 10 rejected |
| moratorium_nation_upstream | 9 | 3 | 5 | 1 | 2026-12-15 | 2026-11-17 |  |  |
| nrel_solar_ordinances_2025 | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| nrel_wind_ordinances_2025 | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| ny_dos_local_laws | 6 | 6 | 0 | 0 | 2026-12-15 | 2026-12-15 | 155 | 155 lead |
| ny_ores_permit_applications | 9 | 8 | 1 | 0 | 2026-12-15 | 2026-12-15 | 8 | 8 rejected |
| sabin_2026_09_landing_html | 1 | 1 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_projects_csv | 2 | 1 | 1 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_report_html | 2 | 2 | 0 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_2026_09_report_pdf | 2 | 0 | 0 | 2 | 2026-10-09 |  |  |  |
| sabin_2026_09_restrictions_csv | 2 | 1 | 1 | 0 | 2026-10-09 | 2026-10-09 |  |  |
| sabin_web_database_projects | 9 | 1 | 8 | 0 | 2026-12-15 | 2026-10-13 |  |  |
| sabin_web_database_restrictions | 9 | 2 | 7 | 0 | 2026-12-15 | 2026-11-03 |  |  |

Last error by source: gdelt_renewable_news (2026-12-08: 429 Client Error: Too Many Requests for url: https://api.gdeltproject.org/api/v2/doc/doc?query=%28%22solar+farm%22+OR+%22solar+project%22+OR+%22wind+farm%22+OR+); legistar_renewable_matters (2026-12-15: 403 Client Error: Forbidden for url: https://webapi.legistar.com/v1/dane/matters?%24filter=substringof%28%27solar%27%2CMatterTitle%29+or+substringof%28%27photov); moratorium_nation_upstream (2026-10-13: 403 Client Error: Forbidden for url: https://api.github.com/repos/mjbommar/moratorium-data-2026/commits?path=data/moratorium_inventory.csv&per_page=1); sabin_2026_09_report_pdf (2026-10-09: 403 Client Error: Forbidden for url: https://scholarship.law.columbia.edu/cgi/viewcontent.cgi?article=1281&context=sabin_climate_change).

## History and archive

271 snapshot rows over 5 published files; 34 headline changes recorded (2026-09-29 to 2026-12-18). Sources: 116, of which 58 have an Internet Archive snapshot.
