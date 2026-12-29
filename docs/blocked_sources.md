# Sources our reader may not open

Some published rules rest on a page whose site tells automated readers to stay out. Our reader (the scripts and AI agents that read source pages for this project) obeys. This page says how the project looks for open sources to replace those pages.

Price set the rule on December 28, 2026: where a site bars our reader, trace its records to the original public sources and build our own feed (a regular collection of those records) from them. The project never works around the block itself.

## The list of blocked sites

`config/blocked_sources.json` lists each site whose `robots.txt` (the file that tells automated readers where they may go) closes a page that a record cites. For each site it says who publishes there, whether every automated reader is barred or only named ones, and where the same information first comes from. It also gives a rebuild decision (whether we collect the same records from open sources ourselves): `built`, `planned` or `no`. `built` means that a script already looks for the site's records, not that every record was found. The decision uses the format of `configs/integrations.json` in the data-centers repository. Add a site when a cited page turns out to be closed, and remove it when its `robots.txt` opens.

## Where the open copies come from

- The public body that passed the rule: its own site, its minutes, or its clerk.
- The state's filed copy. New York publishes filed local laws, which `scripts/extractors/ny_dos_local_laws.py` reads each week. The University of Oregon's Scholars' Bank holds the notices of adopted zoning changes that Oregon counties and cities filed with the state from 2006 to 2016.
- Common Crawl (https://commoncrawl.org), a public archive of the web. It obeys each site's `robots.txt` for its own reader, so it holds only pages it was allowed to collect.

## How the archive search works

`python scripts/open_copies.py search` looks in Common Crawl for each address on a blocked site that a published restriction, or a restriction held for review, cites. On a listed local government's own site it also looks for other documents whose address names solar, wind, battery storage, a moratorium, or a zoning code. It requests nothing from the blocked sites. The results are in `data/open_copies.csv`, and `data/open_copies_manifest.json` records which archive releases were searched for which addresses.

The search runs each week in `.github/workflows/source-archive.yml`. Common Crawl refuses readers that ask too often, so the search pauses between requests, stops at the first refusal, and goes on the next week.

`python scripts/open_copies.py worklist` lists the copies that no review row (an entry in the files under `data/review/`) cites yet. `python scripts/open_copies.py fetch <copy address> <file>` saves one. Open a copy only that way: its address names one document inside a very large file, and a browser would download the whole file. The archive keeps only the first 5 MB of a long file; for a PDF cut that way, `fetch` saves the pages that arrived whole and says how many there are.

## From copy to record

A copy is a place to read, not a finding. One AI agent reads it against the record, and a second reads it without seeing the first reading. When both agree, the review row carries access `archived` and the copy's address in `archived_url`. The copy shows what the document said on the day the archive collected it, so it cannot show later changes.
