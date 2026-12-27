# Operations summary

Generated 2026-12-27 by `scripts/operations_summary.py`. Every number counts rows another module wrote; check it against the file named in the key.

## Published

3103 renewables-only restriction instruments (1173 severe, 339 verified, 28 past their end date with no confirmed extension, 805 severe ones in states whose siting law limits local reach); 599 contested projects (258 confirmed); 39 cases.

Decided projects (events older than 90 days): 369, of which 227 blocked; confirmed outcomes only: 256, 149 blocked. Conditional on opposition being tracked; see headline_metrics.md.

## Held back

324 rows quarantined by the QC gate (`data/processed/qc_report.md` lists each with what releases it): 316 PRIMARY_SOURCE_CONTRADICTS, 8 SCOPE_DATA_CENTER_ONLY.

## Worklists

| Worklist | Rows | Notes |
|---|---:|---|
| outcome_worklist.csv | 318 | 118 overdue, 8 with decision language in their text, 2 with a located source |
| restriction_worklist.csv | 2846 | 34 lapsed, 223 sole severe in a county, 5 with a located source |
| negative_check_worklist.csv | 25 | 25 no check on record |
| adjacency_worklist.csv | 245 | neighbours of blocked projects not yet examined |
| fips_misses.csv | 62 | 50 several_counties, 9 not_a_2024_county, 3 not_in_lookup |

## Review and promotion

Queue: 85 promoted, 48 rejected, 29 confirmed, 5 pending, 12 awaiting_review, 168 lead. Case candidates: 230 (40 promoted, 8 started by a reviewer).

Promotion trail: 234 decisions from 2026-10-13 to 2026-12-25 (new or changed decisions only): 126 promoted, 48 rejected, 42 held, 17 awaiting_review, 1 unpublished.

| Date | File | Action | What | Reason |
|---|---|---|---|---|
| 2026-12-25 | queue.csv | awaiting_review | NY Town of Riga | awaiting review by someone other than its drafter |
| 2026-12-25 | queue.csv | awaiting_review | NY Town of Hampton | awaiting review by someone other than its drafter |
| 2026-12-25 | queue.csv | awaiting_review | NY Town of Hope | awaiting review by someone other than its drafter |
| 2026-12-25 | queue.csv | awaiting_review | NY Town of Germantown | awaiting review by someone other than its drafter |
| 2026-12-25 | queue.csv | awaiting_review | NY Town of Granger | awaiting review by someone other than its drafter |
| 2026-12-25 | queue.csv | awaiting_review | NY Town of Potsdam | awaiting review by someone other than its drafter |
| 2026-12-25 | queue.csv | awaiting_review | NY Town of Freedom | awaiting review by someone other than its drafter |
| 2026-12-25 | queue.csv | rejected |  |  |

## What checking found

Reviewers' verdicts on primary sources, by the source family of the instrument checked (`data/review/restriction_sources.csv`). A reliability measured on what was checked, never extrapolated to the rows nobody has read.

| Source family | Instruments checked | Confirmed | Contradicted | Opened | Archived | Snippet |
|---|---:|---:|---:|---:|---:|---:|
| Moratorium Nation | 89 | 50 | 39 | 86 | 3 | 0 |
| NREL | 377 | 210 | 167 | 374 | 3 | 0 |
| Sabin | 107 | 42 | 65 | 102 | 5 | 0 |
| review queue | 5 | 1 | 4 | 5 | 0 | 0 |

Outcome resolutions: 271 (145 blocked_confirmed, 106 advanced_confirmed, 18 pending, 2 restricted_conditional; by access 7 archived, 264 opened).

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
| ny_dos_local_laws | 7 | 7 | 0 | 0 | 2026-12-22 | 2026-12-22 | 165 | 7 awaiting_review, 158 lead |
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

301 snapshot rows over 5 published files; 37 headline changes recorded (2026-09-29 to 2026-12-27). Sources: 114, of which 62 have an Internet Archive snapshot.
