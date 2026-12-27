---
description: Bring data-centers changes into renewables - dc-change-scanner lists what is new, dc-change-translator restates one item for solar, wind and storage, dc-change-integrator builds it, one pull request per item
argument-hint: "[scan | an item id | number of items to build, default 1]"
---

Bring changes from the data-centers repository into this one (docs/DATA_CENTER_PORTS.md). Scope: $ARGUMENTS (blank: scan, then build one item; `scan`: stop after step 2).

Before starting, read `docs/DATA_CENTER_PORTS.md`. Name the run `<today>-dc-ports`; packets go in `.packets/<run>/`. Attach `Hawthorn-Group/data-centers` (read) and clone it with its history: `git clone --filter=blob:none`.

1. **Pace.** List the open pull requests (`gh api`, REST only). If one has a title starting `Data center port:`, finish that one (green checks, merge) before starting another. Note the files every other open pull request changes.
2. **Scan.** Start one `dc-change-scanner` with the checkout, `.packets/<run>/scan.json` and a signature. Read its packet, drop what you disagree with, add its items to `config/data_center_ports.json`, and run `python scripts/dc_ports.py scanned --through <commit> --on <today>`, which also checks the ledger.
3. **Pick.** `python scripts/dc_ports.py next`. Take the first item whose files no open pull request changes. A `shared_first` item is not taken here.
4. **Translate.** Start one `dc-change-translator` for that item, packet `.packets/<run>/<id>.brief.md`. If the brief says the port adds nothing, set the item to `not_ported` with the reason and go back to step 3, at most twice.
5. **Build.** Start one `dc-change-integrator` with the item, the brief and today's date. Do what its report leaves to you: workflow steps, `docs/`, regenerated files.
6. **Review.** Read the whole diff yourself against the brief. Run `/security-review` and `scripts/check.sh`. Give the docs page, commit message and pull request body the `written-text` passes.
7. **Pull request.** Open one `Data center port: <short title> (<goal ids>)`, with what it adds, the data-centers pull requests it comes from, what was translated, and what is still queued. Put its number in the ledger's `ported_in` before the push when you know it, or in the next run's scan. Wait for the checks in the same turn.

Rules: one item per pull request, never copy a module, never name a client, never describe an unfixed flaw, never change a schedule, and no em dashes.
