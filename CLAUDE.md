# renewable-opposition: session rules

## Communicating clearly

Write every message for an intelligent reader who has little context. The same rule is in every Hawthorn Intelligence repository. It covers all text a session writes for a person to read: chat replies, status lines and questions, end-of-pass reports, pull request bodies, commit messages, comments on issues and pull requests, routine reports, and the reports helper agents hand back.

- The reader has not seen the tool calls, the reasoning or the files the session opened, and may be switching in from other work. Make each message self-contained: the reader should understand it without looking for other context.
- Put the key points in the first few sentences. Order the sentences so that each one makes sense from what came before it (progressive disclosure). Do not use a reference or an idea in line 1 that will not make sense until line 12.
- Use plain words and clear, full sentences. Do not use a term or abbreviation made up during the work; say what the thing is in words any reader would understand.
- Write mostly in the style of ASD-STE100 Simplified Technical English: short sentences, one idea per sentence, active voice, and the same word for the same thing every time.
- Use a paragraph of flowing prose where ideas connect. Keep bullets for lists of separate items.
- Be concise. Leave out details the reader does not need unless they ask, but keep the key context.

The other writing rules still apply to the text they cover, and they win where they differ: the written-text passes (Written text, below), the house style in `.claude/agents/copy-editor.md` and the review rules in `docs/AGENT_REVIEW.md`. Client-facing and public copy keeps its own rules, which already ask for plain language.

## Modularity and replicability

Design every change to keep two properties of the platform, without being asked. The same rule is in every Hawthorn Intelligence repository. Price asked for it on 2026-11-12. The staff admin page's "Modularity and replicability" tab (hawthorn-portal `web/public/js/admin.js`, `drawDesign`) describes both properties and lists the kinds of part.

- Modularity: one part is added or changed without editing the others. Before writing code, name the kind of part the change adds (an intake source: its entry in `config/sources.yaml` and its extractor in `scripts/extractors/`; a county or state variable: one manifest; a data layer: its entry in `config/layers.json`; a pipeline script with its test under `tests/`) and add it the way the existing ones of that kind were added.
- Keep each shared rule in one place, and import it from there: the shared helpers in `scripts/common.py`, the variable format in `scripts/variable_core.py`, the basemap in `basemap.js`, and the outcome ladder shared with data-centers. Never copy a module from another repository: share a format and pin it, as `config/variable_format.lock` pins `scripts/variable_core.py` with data-centers. The cost model (`scripts/cost_ledger.py`) runs on the shared cost core, `scripts/cost_core.py`, pinned by `config/cost_format.lock` (2026-11-30).
- Replicability: the work can be made again for another state, county or technology without new code, and the same inputs give the same output. Keep places and technologies in configuration, never in code paths, name no client, and stamp each output with what made it.
- When a change cannot follow its kind's path, say why in one sentence in the pull request body.
- When a change adds a new kind of part or a building block a client could use, the tab needs a row: open a hawthorn-portal pull request that edits `DESIGN_PARTS`, `DESIGN_BLOCKS` or `DESIGN_EXAMPLES` in `web/public/js/admin.js`, or, when the session cannot reach hawthorn-portal, say in this pull request's body which row the tab needs. One more instance of a kind already listed (one more source, one more variable) needs no row.

## Written text

Every piece of prose a client, Price or the public could read goes through the `written-text` skill (`.claude/skills/written-text/SKILL.md`, the same in every Hawthorn Intelligence repository) before it is sent, committed or published: `price-humanizer`, `humanizer:humanizer`, `writing-clearly-and-concisely`, the reader check, then the brevity check, under guards that keep every number, URL, hedge and outcome code. Price set these passes (2026-12-01 to 2026-12-18) because clients rely on the text and he wants it in his own voice. If a skill is missing in the session, tell Price in one line.

In this repository the client-facing and public text is `README.md`, `docs/` pages and the county-check pass notes in `docs/county_checks/`, briefs under `deliverables/`, the page strings in `index.html`, `dashboard.html`, `renewable-opposition-map.html`, `map-audit.html`, `national-dashboard.html` and `national-dashboard.js`, and the county report wording in `config/county_report.json`. The house style in `.claude/agents/copy-editor.md` and the review rules in `docs/AGENT_REVIEW.md` win over the passes: run the passes on a draft first, then hand it to `copy-editor` as usual. The gates after the passes are Vale (`.vale.ini`, with the Hawthorn and Brevity styles) and the em-dash pre-commit hook.

## Checks

A change is finished when `scripts/check.sh` passes. It runs the blocking checks of `.github/workflows/validate.yml` in the same order (ruff, the tests, the seed build, the layer, variable and surface audits, inline script syntax, gate selftests and Vale when it is installed). Run it before the push.

## Security review

Price asked on 2026-12-01 for Claude's security tools in every Hawthorn Intelligence repository. `.claude/settings.json` enables two Anthropic plugins from `claude-plugins-official`:

- `security-guidance` reviews code while a session writes it: a pattern check on each edit, a model review of each turn's changes (on Sonnet, through `SECURITY_REVIEW_MODEL`, to save usage) and a deeper review of each commit or push. Fix what it reports in the same session. Its rules for this repository are `.claude/claude-security-guidance.md` and `.claude/security-patterns.json`; add a rule there when a review misses something specific to this repository.
- `claude-security` runs only when asked: `/claude-security` scans the repository or a branch's changes and drafts patches for review.

Run `/security-review` (built into Claude Code) on every code change before the push. This repository has no pull request scan in Actions: it is public, so a scan's review would publish an unfixed flaw. For the same reason, never describe an unfixed flaw in a pull request body, issue or commit message. None of these replace the required checks.
