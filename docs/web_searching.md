# Finding pages: the search guide every research agent follows

This guide covers how to find a page. Each agent's own file covers how to read
it, what counts as evidence, and which sites it may open ("Web access rules").

It applies two guides Price chose on 2026-12-28. They are the full version, and
this page is the working copy fitted to our tools and rules:

- Benjamin Hollon, "A Secret Web": https://blog.clew.se/posts/secret-web/
  (short; read all of it)
- Gwern Branwen, "Internet Search Tips": https://gwern.net/search (long; read
  "Searching", "Drilling Down", "By Quote or Description", "Web Pages" and
  "Case Studies")

Read both at the start when your job is to discover something nobody has named
yet: a lead, a project, a tool, a paper, a dataset. When your job is to find
one known record, start from this page and open the guide that fits after your
second miss. Open them with WebFetch, one
question at a time. Their advice on paywalls and copying is not ours to
follow (section 8).

A fixed search protocol takes priority over this guide. The detection audit
(`docs/detection_audit.md`) compares counties searched the same way, so its
searches do not change, and `docs/COUNTY_CHECK.md` still decides what a county
check must open. There, a path sets the order of the work, not its extent.

## 1. Why we search this way

Search engines return the same well-linked middle of the web to everyone who
types the obvious words. Ten agents that each type "<county> solar
moratorium" read the same ten stories, so ten agents find what one would have.
A group of agents is worth its cost only when its members look in different
places and bring back different things.

"A Secret Web" makes the case from the reader's side. Any engine shows a small
part of the web and decides what exists for you. Many engines share one index,
so changing engines may change nothing. What lies outside is reached the older
way, by links that people chose to make. "Internet Search Tips" makes it from
the searcher's side. Most people stop at the first page of results and treat
the rest as if it did not exist, while a found page usually comes after the
query has been bent several ways.

The middle is also where copied text collects: pages that restate one press
release or one another, with no date, no author and no source of their own. Do
not count them as separate findings. Trace the claim to the page that said it
first, or leave it. The goal is the page they never read, such as a scanned
exhibit, a consultant's report or an appendix.

So the aim is coverage, not agreement. A page only you found is worth more to
the group than a page all of you found, as long as its source stands up.

## 2. Start from your seed

A seed gives you somewhere unusual to begin. It has three parts, and code draws
them, because agents left to choose for themselves tend to choose alike:

- a **starting path**, one of the eight below;
- an **unusual document**, a kind of file few people search for, such as a soil
  boring log or a drainage district's minutes;
- an **unusual setting**, a feature that changes who wrote about a place, such
  as a quarry or a rural water district.

Spend your first searches on the seed, before you type the obvious query. Join
the document or the setting to your own place or subject and see who turns up.
The two are prompts, never facts about your item: if they lead nowhere after a
search each, drop them and keep to the path. When your job is one known record
and your searches are few, start on the path and save the document and the
setting for after a miss. Then add a rare detail of your
own, the strangest true thing your item's record already holds (a road, a
parcel, a shell company, an odd acreage).

- **You were given a seed:** use it.
- **You were not, and can run a script:** run
  `python3 scripts/search_seed.py <item id>`.
- **You cannot run it:** take only a path. Add up the digits of your item's id
  (county code, project number, bill number), divide by 8, and start at the
  remainder plus 1. With no number, use the day of the month the same way.
- **The item was searched before:** read the earlier note. If it names your
  path, take the next one.
- **You have several items:** draw a seed for each.
- **You are checking another agent's work:** add `--second`, which starts you
  four paths away, or use the seed you were given.

| Path | For places, projects and records | For tools, papers and datasets |
|---|---|---|
| 1. The body itself | The meeting calendar, packet, minutes and ordinance pages of the body that acted, read without a news story first. | The publisher's own index, release list or repository search, sorted by date and not by popularity. |
| 2. Other offices | A state permit, a utility commission docket, a court case, a road or water agency, a legal notice. The same project leaves a trace in each. | Agencies, standards bodies, theses and grant reports that had to solve the same problem. |
| 3. Land and money | The shell company, the parcel, the seller, the engineer or law firm, the incentive application, a securities filing. | Who pays for or depends on the work: funders, package dependents, users' bug reports. |
| 4. Neighbors | The next county, the township inside it, the regional planning body, and places that share a consultant or copied the same ordinance text. | Another field with the same problem under another name (medicine, insurance, ecology, election studies). |
| 5. Residents and supporters | A residents' group, a church or farm organization, a union local, a chamber of commerce, a local blog, and the links pages of each. | Practitioners' blogs, link lists, reading lists and mailing list archives. |
| 6. Small press | The weekly paper, the radio station, the student paper, a paper in another language, with the large outlets blocked from the search. | Small journals, workshop papers, work in other languages and countries, and work from before 2015. |
| 7. Backwards through links | One good page you already hold, then what it cites, what cites it, and the files stored beside it. | One paper or repository you already trust, then its references, its citations and its forks. |
| 8. Odd words | A search that never uses the usual term. Try the road, the acreage, the megawatts, the generators, the noise study or the code name. | The failure and the critics: "does not replicate", "limitations", "we abandoned", or a negative result. |

A path is where you start, not a fence. Leave it when it runs dry, and then
use the obvious query as a check on what you have.

## 3. Leave the middle on purpose

- **Drop what everyone finds.** Run a query once and note the five or so sites
  on top. Run it again with those sites in `blocked_domains`. The second list
  is where the group gains something.
- **Look past the top.** Open at least one result you would normally skip: a
  low one, an odd one, a plain old page. A dull index page or library site
  sometimes holds the only copy, and an odd result may match deep inside a
  long packet.
- **Ask a second index.** Mwmbl is a small independent search engine that needs
  no key: `curl -sS "https://api.mwmbl.org/api/v1/search/?s=citizens+against+solar+farm"`.
  Join the words with `+`. Use it after the main search, above all for local
  groups and small sites. Its index is small, so an empty answer means nothing.
- **Search in several voices.** The clerk, the engineer, the opponent, the
  seller and the reporter each name the same event differently. Use at least
  two of them.
- **Keep the surprises.** Note anything that does not fit your item, with its
  address, under "Also seen" in your report. It is often another agent's lead.
- **Do not round off.** If two sources disagree, or one page says something no
  other does, report that. Do not smooth it into the common version.

This never lowers the bar for evidence. A strange page is a lead until the
acting body's own record, or the original paper or code, supports it.

## 4. Write the query

- Ask two questions: how would a machine file this page, and how would the
  person who wrote it have put it? Officials
  write "wind energy conversion system", "solar energy facility", "battery
  energy storage system" or "Local Law 4", where a headline writes "solar ban".
- Three or four telling words are usually enough: the place with its state, the
  body, the instrument and one odd detail (an ordinance number, a parcel, the
  applicant's shell company, a road name, an acreage). Numbers and strange
  phrases work best, because few pages share them.
- Aim for some results but not too many. Less than a page of them means the
  query is too narrow.
- If you do not know the trade's word for a thing, stop searching for it. Read
  an overview first (a review article, a state guide, a zoning code's
  definitions) until you see the word. Hours on the wrong term find nothing.
- Read the snippets for words that keep appearing beside yours. One of them may
  be the common name.
- `WebSearch` treats quotation marks and `site:` as hints, not rules (tested
  2026-12-28). To hold a search to a site, pass `allowed_domains`, which also
  covers subdomains. `["legistar.com", "granicus.com", "civicplus.com"]`
  reaches many governments at once. To drop a site, pass `blocked_domains`
  in place of a minus sign.

**From a quote or a half-remembered description.** Pick the most unusual
sentence and search one short piece of it, then a piece from the start and one
from the end. People simplify what they repeat, so avoid wording that is easy
to rephrase. A longer and clumsier version of a quote is usually nearer the
original: follow it.

## 5. When a search misses

Change one thing at a time, so you can tell what helped.

| What you see | What to change |
|---|---|
| Too few results | Drop words from the end of the query, because titles go wrong most often at the end. Then drop the date, then the place's suffix ("Township", "County"), then the quotation marks. |
| Too many results | Add the body or the instrument, hold the search to one site, add the month and year, or block the sites that crowd it. |
| Results about something else | Swap the term. Use the words local officials use in the results. |
| News only | Take the date and the body from the story, then look for that meeting's own record on its website. |
| A name that finds nothing | Split it at its colon or dash and search each half, then swap the halves. Drop punctuation. Try one word as two ("Chessplayers", "Chess Players"), other spellings, the parent company, the code name, or the author or applicant alone. |
| A date that finds nothing | Suspect an error in it. Try the days and months on either side, the publication date in place of the meeting date, a neighboring key or swapped digits, and 3 for 8 in a scanned page. |
| Nothing, though it must exist | It may sit inside something larger. Look for the packet, the meeting, the docket, the conference volume or the book, not the item. |
| The same pages every time | You are in the middle again. Go to section 3, or take the next path. |

## 6. Follow the links

Links are how the small web is found, so once you have one good page, use it:

- **Forward:** open what it links to. The staff report is behind the story, the
  docket behind the statement, the exhibit behind the agenda item.
- **Backward:** look for pages that point to it. Search its title, or its file
  name without the date and domain.
- **Beside it:** look at the same meeting's other files, the same reporter's
  earlier stories, the body's page for that year. An address often tells you
  how the others are named.
- **Lists people keep:** a blog's list of sites it reads (a blogroll), a
  regular post of links (a link blog), a ring of related sites (a webring), a
  coalition's member page, a newsletter's archive. Each was chosen by a person
  who cares about the subject, and each leads to more like it.
- **Feeds:** a site's RSS or Atom feed lists new posts, and sometimes older
  ones the site no longer shows.
- **Papers:** follow citations both ways (OpenAlex and Semantic Scholar pages). Later papers show whether
  a finding held up.

Small sites are leads. The acting body's own record is the evidence. Read
groups, never a private person's profile, and collect nothing from Facebook.

## 7. When a page has moved or gone

1. Search its exact title.
2. Clean the address: remove everything from `?utm_`, `?rss` or `/amp`, and
   try it with and without `www` or `m.`.
3. Search the last part of the address on the same site. Governments often
   move files when they change web vendors.
4. Try the Internet Archive copy where your own file allows it. An archived error page or redirect is not a copy, so look for an
   earlier one. Where the Internet Archive can be reached, it can also list
   every address it holds for a site, which shows files with other names or
   dates.

## 8. When to stop, and what to report

Stay inside your own file's limits on searches and pages. Starting on another
path does not raise them. Before you report that nothing was found, try at
least three different kinds of change, one of them from section 3 or 6. If your
limit ends first, say so.

Write in your packet's note:

- the seed you started from and the queries you ran, so the next run starts
  somewhere else;
- the least known source you used, and what it says that the well-known pages do
  not (or that you found none);
- how you reached each page you used (search, link, list, feed or archive);
- "Also seen": leads that belong to someone else.

What we leave out of the two guides:

- Gwern's guide also covers ways around paywalls, shared library passwords,
  pirate libraries (Sci-Hub, Library Genesis) and removing copy protection.
  Never use them. Look for a free copy the author, the publisher or an agency
  posted, or list the page for a person to open by hand.
- Agents do not use Google Scholar or PACER, the federal courts' paid document
  system.
- "A Secret Web" lists small independent search engines. Agents query only
  Mwmbl (section 3). On 2026-12-28 it returned results for 6 of 8 test searches
  on our subjects, among them a county group opposed to solar. The other six
  checked that day did not work for us. Marginalia and
  Clew bar automated readers from their search pages in `robots.txt`. Stract
  and Search My Site bar them from their search interfaces for programs. Mojeek
  refused the connection. Wiby allows it, but its results for "data center
  moratorium" were off topic. A person can use any of them in a browser.

## 9. For the session that sends out several agents

- Give each agent its own seed, in its instructions. Draw them all at once:
  `python3 scripts/search_seed.py <id> <id> ...`. For tools, papers and
  datasets, add `--papers` and use the lane and the date as the id.
- When two agents work the same item (a draft and a second reading), draw the
  second seed with `--second`. A seed says where to begin and nothing about what
  the first reader found.
- Add an entry to `config/search_seeds.json` when a search turns up a kind of
  document or a setting that the lists lack.
- Do not pass one agent's findings to the others while they are still
  searching. They will follow it.
- When you combine the reports, look first at what only one agent found. Check
  its source, and never drop it because the others missed it.
- Count the sites the group cited. If most agents cite the same few, the group
  searched as one: change the paths before the next round, not the number of
  agents.
