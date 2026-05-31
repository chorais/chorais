#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_BIN="$ROOT_DIR/.venv/bin/python"

if [[ ! -x "$PYTHON_BIN" ]]; then
  echo "error: expected virtualenv python at $PYTHON_BIN" >&2
  exit 1
fi

cd "$ROOT_DIR"

echo "[x1-gate] enforcing Task X.1 regression gate before any X.2+ completion"

bash scripts/check_namespace_integrity.sh
bash scripts/run_execution_regression_suite.sh
bash scripts/run_expansion_regression_suite.sh

"$PYTHON_BIN" -m unittest \
  tests.unit.test_chord_emitter \
  tests.unit.test_minor_to_major_upgrade \
  tests.unit.test_minor_profile_semantics \
  tests.unit.test_stdlib_regression_suite \
  tests.unit.test_runtime_errors_diagnostics \
  tests.unit.test_runtime_execution_engine \
  tests.unit.test_execution_persona \
  tests.unit.test_execution_cluster \
  tests.unit.test_execution_assembly \
  tests.unit.test_execution_engine \
  -v

echo "[x1-gate] Task X.1 gate passed."
