---
name: written-text
description: Written text passes. Use before sending, committing or publishing any prose a client, Price or the public could read (reports, briefs, end-of-pass reports, pull request bodies, commit messages, page copy, email and alert wording, analyst notes, chart captions, READMEs and docs, hand-drafted summaries in data rows). Runs price-humanizer, humanizer:humanizer, writing-clearly-and-concisely, the reader check and the brevity check in order, under guards that keep every fact, number, hedge and URL. The same file is in every Hawthorn Intelligence repository.
---

# Written text passes

Clients and the public rely on what Hawthorn publishes, and Price wants it in
his own voice. These passes make text read like his and keep it short, while
the guards keep every fact exactly as the draft had it. Each repository's
CLAUDE.md names which of its files count as client-facing and which extra
gates run after the passes.

## What it covers

- Reports: client reports, case studies, location reports, briefs, scorecards,
  updates, and written reports for Price.
- End-of-pass reports: the closing reply that ends a pass or a session's work
  (files changed, commands, PR links, decisions for Price).
- Pull request bodies and commit messages.
- Client-facing and public copy: page text, email templates and subjects, alert
  wording, analyst notes, chart titles and captions, and READMEs and docs that
  someone outside Hawthorn could read.
- Free-text fields a reader sees in hand-drafted data rows (summaries,
  descriptions, notes), including rows a helper agent drafted. Helper agents
  cannot run skills, so the session that commits the rows runs the passes.

Not covered: text a script writes at run time (pass the template it is filled
from instead), helper agent reports, other chat replies (answers, status lines,
questions), code itself (identifiers, developer comments), and data values
that are not prose. A headless scheduled run that cannot invoke skills follows
its own repository's rule instead.

## The order

1. `price-humanizer` (`/price-humanizer`), Price's own humanizer. Its Enrich
   step (step 4) is off. When the pricephillips/humanizer scripts are not in
   the session (the usual case in the cloud), skip its measuring step, say so
   in one line, and carry on.
2. `humanizer:humanizer` (`/humanizer:humanizer`), which removes the signs of
   AI writing.
3. `writing-clearly-and-concisely` (`.claude/skills/writing-clearly-and-concisely/`,
   with its `HOUSE.md`, which lists where its rules give way to the house rules).
4. The reader check (`.claude/skills/reader-check/SKILL.md`), for client-facing
   and public text and reports. Strings on a page are checked as the reader
   sees them, with each template's 0, 1, tie and missing variants written out.
5. The brevity check: the Vale Brevity style through `.vale.ini` (or the
   repository's gate that wraps it), for client-facing prose. Fix a hit by
   cutting words, never by dropping a caveat, hedge, source, date or number.

If a skill is missing in the session, tell Price in one line; never skip it
silently.

## Guards (every pass)

- Wording only. Leave tables, headings, quoted text (a client's own framework
  or rubric wording, quotes from sources), numbers, dates, FIPS codes, outcome
  codes and their display labels, defined labels and term names, and URLs
  untouched. In code, templates and config, change only the human-readable
  strings; tags, keys, ids and placeholders (`{{ name }}`, `${x}`, `%s`) stay
  exactly as they are.
- Nothing new: no new claims, opinions, first person or flourishes, and nothing
  causal. Keep the text's own register (plain third person in client reports)
  and every hedge, caveat and defined-term parenthetical. The repository's own
  copy rules win over any pass.
- New and changed text only. The passes are not a sweep of text already in the
  repository.
- Number, URL and outcome-code check. Before the passes, copy the text to the
  scratchpad as `before.md` (for strings in a file, copy the file). After them,
  run this on the pair, with `report.md` standing for the edited text or file.
  It must print nothing, and anything it prints goes back as it was
  (data-centers also has `python scripts/text_guard.py before.md report.md`):

  ```
  diff <(grep -oE 'https?://[^ )>]+|[0-9]+([.,][0-9]+)*|advanced_confirmed|restricted_conditional|blocked_confirmed|pending' before.md | sort) <(grep -oE 'https?://[^ )>]+|[0-9]+([.,][0-9]+)*|advanced_confirmed|restricted_conditional|blocked_confirmed|pending' report.md | sort)
  ```

## By kind of text

- End-of-pass reports: write the draft to the scratchpad as `report.md`, run
  the passes and the check, then send the result as the reply. Commands, code
  blocks, file paths and PR links stay exactly as written.
- Pull request bodies: write the body to the scratchpad as `report.md`, run the
  passes and the check, then open the pull request from that file
  (`gh api repos/{owner}/{repo}/pulls -f head=<branch> -f base=main -f title="<title>" -F body=@report.md`).
  The same goes for a body edited later.
- Commit messages: write the message to the scratchpad as `report.md`, run the
  passes and the check, then commit with `git commit -F report.md`. Keep the
  subject line short, and keep the trailer lines (`Co-Authored-By:`,
  `Claude-Session:`) exactly as written.
- Page copy, templates and data text: run the passes on the changed strings
  before the commit, then the repository's usual checks. If a test asserts the
  old wording, update the test in the same change.
- Client reports: then run the repository's wording checks on the passed text,
  and build any Word or PDF file from it.
