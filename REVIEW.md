# Review instructions

This repository is public. Report a security finding in the session only, never as a pull request comment, issue or commit message, because a comment would publish an unfixed flaw.

Failure here means a published record or brief says more than its source supports (a pending case counted as decided, a scorekeeping word, a causal claim), a client is named, or a place or technology is written into a code path instead of configuration. Each of these is always Important.

- A claim about behavior needs a file and a line as evidence.
- If a bug is part of a pattern, say so, so every case gets fixed.
- Skip lockfiles, generated output and anything CI already checks.
- Style and naming are a Nit. Report five Nits at most.
- On a second review, look only at what changed since the first. One round of fixes is enough.
- When `scripts/variable_core.py` or `scripts/cost_core.py` changes, check that the lock file and data-centers changed with it; a change made here alone is a bug.
- When a source or extractor is added, check its `config/sources.yaml` entry and its test under `tests/`.
