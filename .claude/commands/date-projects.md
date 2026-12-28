---
description: Read when contested projects were proposed and decided (R3) - outcome-reader drafts, blind-reviewer reads again, apply writes only the dates both agree on
argument-hint: "[number of projects, default per_run in config/project_dates.json]"
---

Date contested projects (docs/project_dates.md, Build-Out goal R3). Scope: $ARGUMENTS projects (blank: `per_run`).

Before starting, read `docs/project_dates.md` (its "Reading rules" are the agents' brief), `docs/AGENTS.md` and `.claude/agents/outcome-reader.md`. Name the run `<today>-dates`; packets go in `.packets/<run>/project_date/`.

1. **List.** `python scripts/project_dates.py` (rebuilds the worklist), then `python scripts/project_dates.py batch $ARGUMENTS`. Stop when it prints nothing.
2. **Cards.** For each id: `python scripts/project_dates.py card <id> > .packets/<run>/project_date/<id>.card.json`.
3. **Draft.** Start an `outcome-reader` per batch of cards, signature `agent:outcome-reader-<n> (Claude Code, <today>)`, packets `<id>.draft.json`, with the instruction to follow docs/project_dates.md "Reading rules". Send them in one message. Give each reader the search seed of its item (`python scripts/search_seed.py <id> ...`), and give the second reader the one from `--second` (`docs/web_searching.md`, section 9).
4. **Second reading.** For each card, a `blind-reviewer` with the cards only, a different signature, and `<id>.review.json`. Never give it a draft.
5. **Apply.** For each id: `python scripts/project_dates.py apply <id>.draft.json <id>.review.json >> data/review/verification_log.csv`.
6. **Check.** `python scripts/project_dates.py`, `python scripts/review_lint.py`, `python -m pytest -q tests/test_project_dates.py`.
7. **QC and PR.** Commit `data/review/project_date_resolutions.csv` and `data/review/verification_log.csv`, run the `qc-auditor` (lane `review`), push, and open a PR giving the coverage lines of `data/reference/project_dates_report.md` before and after.

Rules: never guess a date, never cite a tracker as the source of a date, never try to get past a bot check (note it and move on; Price's Mac can take blocked sites), and no em dashes.
