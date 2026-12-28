# Finding sources a plain search misses

For every agent and session that searches the web. The first search often
misses a county's own records and small local sites. Try these steps before you
write that nothing was found, and stop when one works.

The detection audit is the one exception. Its searches are fixed
(`docs/detection_audit.md`) so that every county gets the same search, and
`detection-auditor` does not use this page.

## Steps

- Change the words. Use the words the document would
  use: "solar energy system", "wind energy conversion system", "temporary
  moratorium", "text amendment", "special use". Take new terms from the hits
  you do get. Drop words when there are few hits; add a quoted phrase or a
  `-word` when there are too many.
- Search a short exact quote. One unusual phrase or number from a news story
  (an ordinance number, a setback, a case caption) often finds the minutes or
  the ordinance itself. Try the start and the end of a long quote separately.
- Search one site, with `site:` or the search tool's allowed domains on the
  county, the newspaper or the code library. Try a PDF search too
  (`filetype:pdf`).
- Search around the date. Add the month and year, then the weeks on each
  side: a vote is often reported, and minutes are posted, weeks later.
- Repair a dead link. Search the page's title in quotes. Strip tracking
  text after `?`, try the address without `www.` or `m.`, and search the last
  part of the address. Then look for an archived copy.
- For a paper, search the title without its subtitle, then the author with the
  year. Look for the author's own copy, a preprint or the agency's copy.
- Follow links outward. Search engines show a small part of the web. Read
  the links, "resources" and "news" pages of a local group, a town or a local
  reporter: they often link to the next group, the petition, the hearing
  notice or the ordinance.
- Ask a second index. Mwmbl is an independent search engine with a free
  address that needs no key: `curl -sS "https://api.mwmbl.org/api/v1/search/?s=<words joined by +>"`.
  Its index is small, so an empty answer means nothing. Use it for local groups
  and small sites, after the main search.

## Where the steps come from

These steps come from two pages Price chose (2026-12-28). Open the first when
the steps above are not enough:

- Gwern, "Internet Search Tips": https://gwern.net/search. Read "Searching",
  "Drilling Down", "By Quote or Description" and "Web Pages". Do **not** follow
  "Dealing With Paywalls" or any advice there to use pirate libraries, shared
  passwords or paywall tools: each agent's "Web access rules" section forbids it.
- Benjamin Hollon, "A Secret Web": https://blog.clew.se/posts/secret-web/, on
  finding small sites through links and independent search engines.

Of the engines the second page lists, use only Mwmbl. Tested from a cloud
session on 2026-12-28 with searches on our subjects: Clew and Marginalia bar
automated searches in `robots.txt`, and Marginalia's API refused the session;
Mojeek did not connect; Wiby and Search My Site answered with almost nothing on
our subjects. Mwmbl returned results for 6 of 8 searches, among them local
news on moratoria and a county group opposed to solar.

A search result is a lead, whichever engine gave it. Never put a client's
name, or a county tied to a client, in a search.
