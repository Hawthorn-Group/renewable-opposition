#!/usr/bin/env bash
# The definition of done for a change here: the blocking checks of
# .github/workflows/validate.yml, in the same order, run locally.
# Usage: scripts/check.sh        Exits nonzero if any check fails.
set -uo pipefail
cd "$(dirname "$0")/.."
fail=0
# Run tests in parallel when pytest-xdist is installed, as CI does.
XDIST=""; python -c "import xdist" 2>/dev/null && XDIST="-n 2 --dist loadfile"
step() { echo "== $1"; shift; if "$@"; then echo "PASS"; else echo "FAIL"; fail=1; fi; }
step "Ruff" ruff check .
step "Tests" python -m pytest -q $XDIST
step "Seeds and build outputs" python scripts/build_seed_outputs.py
step "Layer audit" python scripts/layer_audit.py
step "Registered variables" python scripts/variable_registry.py --check
step "Surface audit" python scripts/surface_audit.py --check
step "Inline script syntax" python scripts/check_inline_js.py
step "Gate selftests" python scripts/precommit_gates.py --selftest
if command -v vale >/dev/null; then
  step "Vale" vale --no-wrap README.md docs/coverage_audit.md
else
  echo "== Vale: not installed here, skipped (CI runs it)"
fi
echo "Note: the seed build rewrites data/processed/. Restore it with"
echo "'git checkout -- data/processed' unless the change meant to update it."
[ "$fail" -eq 0 ] && echo "All checks passed." || echo "Some checks failed."
exit "$fail"
