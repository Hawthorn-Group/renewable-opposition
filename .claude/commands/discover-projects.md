---
description: Find contested solar, wind and storage projects from open datasets and primary records, not from a tracker - project-reader drafts, blind-reviewer reads again, apply writes only what both agree on
argument-hint: "[number of candidates, default per_run in config/project_discovery.json]"
---

Find contested projects the record does not hold (docs/project_discovery.md, Build-Out goal R3). Scope: $ARGUMENTS candidates (blank: `per_run`).

Before starting, read `docs/project_discovery.md`, `docs/AGENTS.md` and `.claude/agents/project-reader.md`. Name the run `<today>-discovery`; packets go in `.packets/<run>/discovery/`.

1. **List.** `python scripts/project_discovery.py batch $ARGUMENTS`. Stop when it prints nothing.
2. **Cards.** For each id: `python scripts/project_discovery.py card <id> > .packets/<run>/discovery/<id>.card.json`.
3. **Draft.** Start a `project-reader` per card (or two cards per agent), signature `agent:project-reader-<n> (Claude Code, <today>)`, packet `<id>.draft.json`. Send them in one message. Give each reader the search seed of its item (`python scripts/search_seed.py <id> ...`), and give the second reader the one from `--second` (`docs/web_searching.md`, section 9).
4. **Second reading.** For each card, a `blind-reviewer` with the card only, a different signature, and `<id>.review.json`.
5. **Apply.** For each id: `python scripts/project_discovery.py apply <id>.draft.json <id>.review.json >> data/review/verification_log.csv`. It writes the resolution row and, for an agreed `contested_new`, a confirmed `contested_project` row in `data/review/queue.csv`; a disputed candidate gets only its log line and goes to a fresh pair of readings in a later run, never to a person.
6. **Check.** `python scripts/review_lint.py`, `python -m pytest -q tests/test_project_discovery.py tests/test_promote_queue.py`, `python scripts/promote_reviewed.py --dry-run` (an agreed project promotes on the next build).
7. **QC and PR.** Commit the review files, run the `qc-auditor` (lane `review`), push, and open a PR listing each candidate's verdict, its document and how it was read.

Rules: never guess a value, never cite a tracker or a dataset as the source, never name a private person, never try to get past a bot check (note it and move on; Price's Mac can take blocked sites), and no em dashes.
