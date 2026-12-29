# Opposition intensity: how many people take part

This page explains `data/processed/opposition_intensity.csv`, which `scripts/opposition_intensity.py` writes on every build. Each row is one count of people taking part in local opposition to solar, wind or storage. Price asked on December 8, 2026 for more forms of opposition that can be counted. The design comes from data-centers' `opposition_intensity.py`, and the kinds of count keep its names, so either repository can read the other's file.

## What is counted

The published records already report the size of opposition in their own text. The script reads the description and long description of every contested project and local restriction, and the petition signature column of the group activity file. It writes one row per count, with the phrase quoted word for word and the record's source URL. Since December 29, 2026 it also takes the newest signature count of each opposing petition with a known state, read at the petition site itself ([petition counts](petition_counts.md)). On those rows `record_kind` is `petition`, the phrase is the petition's title, and the date is the day it was read.

| Kind | What it counts |
|---|---|
| `turnout` | people at a meeting, hearing or town hall |
| `rally` | people at a protest, march or rally |
| `speakers` | people who spoke or signed up to speak |
| `comments` | written or public comments, letters or emails |
| `petition_signatures` | signatures gathered against a project, never the number a petition needed |
| `group_members` | members or followers of an opposition group |

The `bound` column says how exact a count is: `exact`, `at_least` ("over 150"), `at_most`, `about` ("approximately 50") or `vague`. A vague count ("dozens", "hundreds") gets a fixed stand-in value (24 or 200), so leave it out when you need exact counts. A count repeated in the long description is kept once. A count of a public body's own members, and the number of signatures a petition needed, are not counted. Neither are signatures in support of a project, on a petition to undo a ban, or on a letter, a lease or a court appeal.

On December 29, 2026 the file held 77 counts, one per row. Of these, 54 were counts of petition signatures: 37 from the records' text and 17 from GoPetition.

## What the file does not say

A count is only what the record's text says, and that text comes from the record's source. A project with no count may still have drawn a crowd that no source reported. A large turnout does not make a body restrict or block anything. Nothing here enters a score.
