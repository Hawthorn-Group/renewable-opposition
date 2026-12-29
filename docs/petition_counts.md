# Petition signature counts

`scripts/petition_counts.py` reads how many people have signed petitions about solar, wind and battery storage, at the petitions themselves. It writes one row per petition per reading date to `data/reference/petition_readings.csv`. `scripts/opposition_intensity.py` then puts the newest reading of each opposing petition in `data/processed/opposition_intensity.csv`, beside the counts it finds in the text of the published records of contested projects and local restrictions ([opposition intensity](opposition_intensity.md)). No score or model reads these counts.

The idea comes from the data-centers repository, which added petition counts on December 29, 2026 (its pull request 1093). The code, the word lists and the place finder are this repository's own.

## What a count means

A count is the number of signatures the petition showed on the day it was read. It is not the number of residents who oppose a project.

- People choose to sign, so a count cannot be turned into a share of a county.
- An online petition usually accepts anyone, so signers may live elsewhere.
- A county with no count may still have a petition. It may be on a site that is not read, or its place or position may not be settled.
- One petition can also appear in a record's text, with an earlier count. Do not add counts together.

## Which petitions are counted

A petition is kept when its title, or the body it addresses, names solar, wind or battery storage. Each row then says three things about it.

| Column | Meaning |
|---|---|
| `position` | `oppose` for a petition against a project, or for a stricter rule or a pause. `support` for one that backs a project or asks to lift a ban. `neither` for one that asks for something else, such as a hearing. |
| `state`, `county_fips` | The place the petition is about. The county is given by its federal FIPS code, and is blank when the petition covers more than one, or names none. |
| `basis` | `read` when an AI agent read the petition and its answer is in `readings` in `config/petition_sites.json`. `words` when the script's own rules decided. |

The script's rules settle the position only when the title is plain, such as "Stop the wind farm". When the position or the state is not settled, the field stays blank and the run's log names the petition. Only petitions that oppose and have a state reach `opposition_intensity.csv`.

The file never holds the name of a signer or an organizer, or a comment.

## Which sites are read

`config/petition_sites.json` holds a dated decision for each petition site and the reason for it. Only GoPetition is read. The other sites on the list, Change.org among them, are never requested: most have terms that bar automated reading or commercial use of their content. The script follows GoPetition's `robots.txt` (the file that tells automated readers where they may go) and asks for one page every 20 seconds.

Most petitions about energy projects are probably on Change.org, so the petitions read here are a small part of them. A Change.org count still enters `opposition_intensity.csv` when a record's text reports it.

## When it runs

The weekly source archive job (`.github/workflows/source-archive.yml`) runs the script. It searches GoPetition for solar, wind and battery storage petitions in the United States. New petitions are read the week they appear in the search results, and known ones again after 28 days. When a site refuses or its pages change, its rows stay as they were and the job reports the failure.

## To settle a petition or add a site

1. For a petition the log names, read it and add its id to `readings` with the technology, position, state and county. If it is not about an energy project or rule, add its id to `off_topic`.
2. For a new site, read its `robots.txt` and terms first, and add an entry to `sites` with the decision, the date and the reason. Write a reader only when the decision is `read`, add it to `READERS` in the script, and add a test.
