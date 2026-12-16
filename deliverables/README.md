# Deliverables

Reports meant for a client live here so that the prose rules apply to them:
Vale (`.vale.ini`, the Hawthorn style) and the em-dash pre-commit hook cover
`deliverables/**/*.md`. The layout follows `pricephillips/data-center-map`'s
`deliverables/` folder.

- `county_reports/` holds county reports written by `scripts/site_profile.py`
  with `--out`. Re-run rather than edit: every figure comes from the
  repository's data files at run time, and each report's "Sources and method"
  section names the files it read, their hashes and the commit.
- Hand-written briefs can sit in their own subfolder.
- `case_study_templates/` holds example case studies kept as templates:
  finished reports that show a format and serve as models for new ones, not
  live county reports. `case_study_templates/renewables_2026-10-16/` has four
  in the Coweta form (Nicholas KY, Linn IA, Cherokee KS, Harris TX). Unlike
  the generated county reports, they carry a provisional restriction score;
  see that folder's README.

A report is final only when Vale and the em-dash check pass. A county report
never carries a score or a prediction, and it never names the local-knowledge
file: what local contacts report prints inside the section it concerns,
labelled "reported, not verified", and is not committed anywhere.

Whether a report is committed is a decision for each engagement. Nothing here
is needed by the build or the dashboard.

## What the client sees

Price set these rules on December 15, 2026 for every client report and for
the text that feeds client pages (county reports, case studies, county briefs
and the portal's renewables sections). The data center reports follow the
same rules (data-centers `deliverables/README.md`). They cover client copy
only: this repository's public pages and docs stay descriptive, and the
evidence rules in `docs/AGENT_REVIEW.md` do not change.

1. Footnotes are welcome for technical detail: a definition, a likely range
   and the baseline it is compared with. The sentence keeps the finding.
2. Next steps never include "confirm X" items. Open checks go on Price's
   to-do list or to an agent, never into the report.
3. Present what was found, as one full report. Leave out sentences about what
   could not be found, read or confirmed ("we found no vote", "we could not
   confirm whether it reached the ballot"). A claim no source supports still
   stays out.
4. No self-critique and no hedges on Hawthorn's own data, such as "on
   Hawthorn's record" or "the sources do not cover every county". State the
   finding directly.
5. Say "median" or "mean", whichever the figure is, never "middle county".
6. Every risk or opportunity says why it is one. A comparison (more
   generating capacity, more acres of cropland) is not an opportunity or a
   risk until the data gives a reason.
7. Oxford commas. No "X, so we do Y" set-up before a colon.
8. Outcome labels read "Blocked" and "Advanced", with no "(confirmed)"; the
   data keeps the code (`blocked_confirmed`). An outcome that is not verified
   is left empty in client text, never shown under a plain Blocked or
   Advanced. The same goes for a cell that would say "Not recorded" or "Not
   on file": leave it empty.

Before delivery, this grep should print nothing:

    grep -niE "middle (county|u\.s\.)|hawthorn's record|\(confirmed\)|could not (find|confirm|be confirmed)|we found no|we did not confirm|not yet (checked|confirmed|read)|confirm (whether|that|the)" REPORT.md
