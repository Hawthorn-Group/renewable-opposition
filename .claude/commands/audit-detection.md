---
description: Measure how many local rules the record misses - detection-auditor searches a random sample of counties without seeing the record, blind-reviewer checks every rule found, and the script compares them with the record
argument-hint: "[number of counties to search, default 100]"
---

Run the detection audit (docs/detection_audit.md). Scope: $ARGUMENTS counties (blank: 100).

The design is registered in `config/detection_audit.json`. Do not change it, redraw the sample or refresh `data/review/detection_audit_record.csv`. Name the run `<today>-detection-audit`; packets go in `.packets/<run>/`.

1. **Batches.** For each auditor, `python scripts/detection_audit.py batch --size 10 --skip <10 x n> > .packets/<run>/audit-<n>.batch.json`.
2. **Search.** Start one `detection-auditor` per batch, a few at a time, with its batch file, a signature and `.packets/<run>/audit-<n>.json`. Tell it nothing about what the record holds.
3. **Record.** `python scripts/detection_audit.py add <packet>` for each, one after another.
4. **Second reading.** `python scripts/detection_audit.py cards --out .packets/<run>` writes the cards. Start one `blind-reviewer` per card, then `python scripts/detection_audit.py review <packet>` for each.
5. **Report.** `python scripts/detection_audit.py report`. Read it against the limits in `docs/detection_audit.md`.
6. **Missed rules.** They are findings to add to the record, not rows of it. Add them through `data/review/queue.csv` in their own pull request (docs/COUNTY_CHECK.md, section 4), never in the one that reports the audit.

Rules: only confirmed findings count, no em dashes, and no agent sees the comparison before its packet is in.
