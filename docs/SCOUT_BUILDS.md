# Scout builds for the renewables tracker

This page says how open-source tools and open data reach this repository.
The scouts are shared with Hawthorn's data center platform. The building is
separate. Price set this on 2026-11-19.

- **Finding (shared).** Three scouts in the private `Hawthorn-Group/data-centers`
  repository look for tools and data for both products. Repo Scout
  (`docs/repo_scout_routine.md` there) searches open-source code and open data
  three times a week, and gives three runs in every twelve to this tracker and
  one to security tools for both repositories. It starts each run from GitHub's
  trending and topic pages for its category. Gov Data Scout searches
  government data, including wind, solar and storage data. Once a month,
  Competitor Scout reads rival and complementary products (SitePath
  Intelligence among them). Every verdict goes into one registry there
  (`configs/integrations.json`), so no run judges the same thing twice.
- **Testing (shared).** An agent that did not find the item, `tool-tester` in
  data-centers, checks its security, license and running cost, and tries it on
  a small real job. Only an item that passes is built. Until 2026-12-26 each
  item waited for Price's Yes in a weekly issue. That day he said approval is
  only needed for things that greatly raise Claude usage, so only those items
  still ask him.
- **Building (this repository).** Each Tuesday the "Renewables scout: build
  approved picks" routine follows this page. The `renewables-integrator`
  agent (`.claude/agents/renewables-integrator.md`) builds each item that passed,
  when it is marked `build_in: "renewable-opposition"`, through this repository's
  own paths, and records it in `config/adopted_tools.json`. The data center
  build run never builds these items, and this run never builds theirs.

- **Model inputs.** `config/headwind_inputs.json` lists the inputs the
  Renewable Headwind Model lacks (its `wanted` list). In the renewables lane
  the scouts look for sources that fill it first. The integrator plugs one
  that passed its test in by its "Headwind Model input" path, and the next refit
  reports whether it helps (`docs/headwind_model.md`, section 6).

- **Research papers.** Five research scouts in data-centers
  (`docs/research_scout_routine.md` there) read journals, preprints, working
  papers, national laboratory reports and industry reports. A paper that could
  help the Headwind Model is marked `build_in: "renewable-opposition"` in
  `docs/paper_digest/papers.json` there. The "Paper trials" routine
  (`docs/paper_trials_routine.md` there) brings it here and dispatches
  `renewables-integrator`, by the "Headwind Model method" path. The method is
  kept only if the proof run shows that it passes the model's forward test on
  later years. The Tuesday run below does not take papers.

Nothing here names a client: this repository is public, and the registry
and the picks issue that might hold client context stay in the private
repository.

## 1. Setup

1. Work in this repository's checkout under its `CLAUDE.md`. Attach
   `Hawthorn-Group/data-centers` with the `add_repo` tool (access `read`) and
   clone it shallow, as the tool says. GitHub GraphQL is blocked: use
   `gh api` (REST).
2. Check GitHub access and what is open:

   ```bash
   W=$(mktemp -d)
   git fetch origin main
   gh api 'repos/Hawthorn-Group/renewable-opposition/pulls?state=open&per_page=100' \
     --jq '.[] | select(.title | startswith("Renewables scout: builds")) | "\(.number) \(.html_url)"'
   ```

   If a call fails, stop and reply "Renewables scout build did not run:
   <the error>". A run without access must never read like a run that found
   nothing to do.

## 2. Pace

- When a `Renewables scout: builds` pull request is still open, finish that one
  first: make its checks green and merge it.
- In the data-centers checkout, run
  `python scripts/improvement_flow.py --next to_build --repo renewable-opposition`.
  It lists the items that passed their test and that nothing holds. Leave out
  any already in this repository's `config/adopted_tools.json`, and take at
  most 3. When none is left, stop with one line and open nothing.

## 3. Build

1. `git checkout -B <session branch> origin/main`.
2. For each item: save its registry entry to
   `.packets/scout-builds/<id>.json` (`.packets/` is never committed), then
   dispatch `renewables-integrator` with that path, the tester's note from
   data-centers `docs/improvement_log.csv` and today's date. Take its report back and do not redo its work. One
   item that fails does not stop the others.
3. Review: `git status --short` and `git diff --stat` show only the files the
   report names, and nothing under `data/`, `docs/`, `.github/` or
   `.claude/`. If the report says a workflow file must change, make that
   change yourself and say why in the pull request. Commit each item on its
   own, so Price can revert one and keep the rest. Each commit message gets
   the humanizer pass (`CLAUDE.md`, "Written text").
4. Push once, when every item is committed.
5. Prove it live. Start each proof workflow the reports name, once, on the
   branch (`gh workflow run <file> --ref <branch>`), and wait for it in the
   same turn (`gh run watch <id> --exit-status`). A run of `intake.yml` or
   `build-data.yml` on the branch commits its outputs to the branch. That is
   expected, and main rebuilds them after the merge. If the new item makes a
   run fail, revert that item's commit, say so, and keep the others.
   For a paper, read the refit's race or search report from the run
   (`data/model/headwind_compare.md` or `headwind_search.md`). When the
   method did not pass, revert its code commit, keep its
   `config/adopted_tools.json` entry with `outcome: "tested, not kept"`, and
   say what it scored. When it passed, set `outcome: "kept"`. Either way,
   the pull request body gives its forward AUC and calibration beside the
   current model's.

## 4. Pull request

Open one pull request, titled `Renewables scout: builds for the week of
<YYYY-MM-DD>`, with the attribution lines the session context gives. Its
body (after the humanizer pass, then the copy-editor agent as usual) starts
with a short table (item, registry id, what it adds, proof run), and then,
for each item, says in plain words:

- what the test checked and found;
- what was built, by which path, its license and any notice the license
  requires;
- the URL of the green proof run, or why there is none;
- the license page and the source, linked.

The registry ids must appear in the body: the next Repo Scout run in
data-centers reads them from the merged pull request and records that the
item was built here. Run `/security-review` before the push, wait for
`validate.yml`, make it green, and merge once the branch is up to date with
main (Price's standing authority, 2026-12-11). No reminders or wakeups.

## 5. Reply

One short reply: what was built, the proof run URLs and the pull request link,
or the one line saying why the run stopped. Send the same to the orchestrating
Claude with `message_coordinator` when that tool is available, so that it can
tell Price what works and what does not.
