# Finding pages: the search guide every research agent follows

This guide covers how to find a page. Each agent's own file covers how to read
it, what counts as evidence, and which sites it may open ("Web access rules").
It applies the parts of two search guides Price chose on 2026-12-28 that fit
our work and our access rules:

- Gwern Branwen, "Internet Search Tips": https://gwern.net/search
- Benjamin Hollon, "A Secret Web": https://blog.clew.se/posts/secret-web/

There is no need to open either page during a task. A fixed search protocol
takes priority over this guide: the detection audit (`docs/detection_audit.md`) compares
counties searched the same way, so its searches do not change, and
`docs/COUNTY_CHECK.md` still decides what a county check must open.

## 1. Write the query

- Search the way the page would be written, not the way the question was
  asked. Officials write "zoning text amendment", "special use permit",
  "wind energy conversion system", "solar energy facility", "battery energy
  storage system" or "Local Law 4", where a headline writes "solar ban".
- Use three or four telling words: the place with its state, the body, the
  instrument and one odd detail (an ordinance number, a parcel, the
  applicant's shell company, a road name, an acreage).
- Put a short exact phrase in quotation marks. One sentence of an ordinance
  or a quote is usually enough. For a long quote, search two short pieces
  of it, one from the start and one from the end.
- `WebSearch` treats quotation marks and `site:` as hints, not rules (tested
  2026-12-28). To hold a search to a site, pass `allowed_domains`, which also
  covers subdomains. `["legistar.com", "granicus.com", "civicplus.com"]`
  reaches many governments at once. To drop noise, pass `blocked_domains`
  instead of a minus sign.

## 2. When the first search misses

Change one thing at a time, so you can tell what helped.

| What you see | What to change |
|---|---|
| Too few results | Drop words from the end of the query, then the date, then the place's suffix ("Township", "County"). Remove the quotation marks. |
| Too many results | Add the body or the instrument, hold the search to one site, or add the month and year. |
| Results about something else | Swap the term. Read the results for the words local officials use, and search those. |
| News only | Take the date and the body from the story, then look for that meeting's own record on its website. |
| A name that finds nothing | Try other spellings, the parent company, the project's code name, the parcel owner, or two halves of a title split at its colon. |
| A date that finds nothing | Suspect an error. Try the days and months on either side, the publication date in place of the meeting date, and swapped digits. |

An odd result that ranks high is worth opening, because the match may sit deep
in a long agenda packet. Many records are filed inside a larger document: look
for the packet, the meeting or the journal issue when the item has no page of
its own.

## 3. Follow the links

A search engine shows only part of the web, and many engines share one index.
Once you have one good page, use it to find the next:

- Open what it links to: the staff report behind a story, the docket behind a
  statement, the exhibit behind an agenda item.
- Look for pages that point to it. Search its title, or its file name without
  the date and domain.
- Look at its neighbors: the same meeting's other files, the same reporter's
  earlier stories, the body's page for that year.
- Small local sites often hold what search engines rank low: a residents'
  group, a township newsletter, a local blog, a weekly paper. Their links
  pages and feeds lead to others like them. They are leads. The acting
  body's own record is the evidence.
- For a paper, follow the citations both ways: what it cites, and what cites
  it (OpenAlex and Semantic Scholar pages). Later papers show whether a
  finding held up.

## 4. When a page has moved or gone

1. Search its exact title.
2. Clean the address: remove everything from `?utm_`, `?rss` or `/amp`, and
   try it with and without `www`.
3. Search the last part of the address on the same site. Governments often
   move files when they change web vendors.
4. Try the Internet Archive copy where your own file allows it. An archived
   error page or redirect is not a copy, so look for an earlier one.

## 5. When to stop

Stay inside your own file's limit on searches. Before you report that nothing
was found, make at least three different kinds of change from section 2 and
follow the links from the best page you have. If your limit ends first, say
so. Write the queries you ran in your packet's note, so the next run starts
from new ones.

## 6. What we leave out of the two guides

- Gwern's guide also covers ways around paywalls, shared library passwords,
  pirate libraries (Sci-Hub, Library Genesis) and removing copy protection.
  Never use them. Look for a free copy the author, the publisher or an agency
  posted, or list the page for a person to open by hand.
- Google Scholar and PACER, the federal courts' paid document system, are not
  used by agents.
- "A Secret Web" lists small independent search engines. No agent queries them,
  because none of the six checked on 2026-12-28 worked for us. Marginalia and
  Clew bar automated readers from their search pages in `robots.txt`. Stract
  and Search My Site bar them from their search interfaces for programs. Mojeek refused the connection. Wiby allows it,
  but its results for "data center moratorium" were off topic. A person can
  use any of them in a browser.
