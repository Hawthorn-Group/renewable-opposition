# Column coverage

Each published CSV against the previous commit. A column with at least 20 values fails when its fill rate drops by more than 20 percent.

Every declared floor holds (7 checked).

Declared drops (config/coverage_exceptions.json):

- sources.csv `archived_url`: 62 -> 62. No archived copy was lost: 62 before and 62 after. The correction of Sabin 2026 ban codes (from 2026-12-27) publishes rules read from the ordinances themselves, so the first batch raised the cited sources from 115 to 148, and the new ones wait for the weekly archive run (source-archive.yml). Delete this entry when the last batch has been built.

No column collapsed (4 files compared).
