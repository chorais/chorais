#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_BIN="$ROOT_DIR/.venv/bin/python"

if [[ ! -x "$PYTHON_BIN" ]]; then
  echo "error: expected virtualenv python at $PYTHON_BIN" >&2
  exit 1
fi

cd "$ROOT_DIR"

# ---------------------------------------------------------------------------
# Governance gate: confidence delta check
# Compares live replay confidence scores against golden baselines.
# Fails if any scenario exceeds the rejection threshold (> 0.10 delta).
# Warns (but does not fail) when any scenario crosses the review threshold (> 0.05 delta).
# ---------------------------------------------------------------------------
check_confidence_deltas() {
  echo "[ci-checks] Running confidence delta governance gate..."
  "$PYTHON_BIN" scripts/ci_confidence_delta.py
}

bash scripts/check_x1_green_gate.sh
"$PYTHON_BIN" -m unittest discover -s tests -p "test_*.py"
check_confidence_deltas

echo "[ci-checks] all checks passed."
