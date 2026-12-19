# Writing Clearly and Concisely: house rules

Price's rule (2026-12-18): no text goes on the portal unless it went through
the `humanizer:humanizer` skill and this skill. The `price-humanizer` rule
(2026-12-17) still holds. The same rule is in every Hawthorn Intelligence
repository.

## Where it sits

Every piece of prose a client, Price or the public could read goes through
these passes in this order:

1. `price-humanizer` (Price's own voice, Enrich step off).
2. `humanizer:humanizer` (removes the signs of AI writing).
3. `writing-clearly-and-concisely` (this skill: Strunk's rules 10 to 18,
   and the puffery and AI-vocabulary list).
4. `reader-check` (a cold reading by a busy non-expert, which may add a
   definition or a direction).
5. The Vale Brevity style and, on the portal, the copy gate
   (`ingest/copy_gate.py`, whose `ai_vocab` check is the part of this skill
   a machine can check).

The two humanizers set the voice. This skill then tightens the text, so
the reader check sees the short version and the brevity check comes last.

## Where the house rules win

All passes change wording only. Where this skill and a house rule differ,
the house rule wins:

- Keep every hedge and caveat ("may reflect", "likely", "an estimated").
  The README's "Removing Hedging" example does not apply to findings: a
  hedge on a forecast or an unverified fact is a fact about the evidence.
- "Positive form" (rule 11) never turns an absence into a claim. "No
  restriction is in force" stays as it is.
- Numbers, dates, URLs, quotes from sources, defined terms, outcome codes and
  their display labels stay exactly as they are. The text guard
  (`scripts/text_guard.py` in data-centers, or the `diff` in the `written-text` skill) must
  print nothing after the pass.
- Nothing new: no new claims, opinions, first person or causal wording.
- Oxford commas (Strunk's rule 2 agrees), no em dashes, no semicolons or
  colon set-ups in client copy, plain third person in client reports.

## Upstream

See `UPSTREAM.md` for the source, the pinned commit and the licenses.
