#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_BIN="$ROOT_DIR/.venv/bin/python"

if [[ ! -x "$PYTHON_BIN" ]]; then
  echo "error: expected virtualenv python at $PYTHON_BIN" >&2
  exit 1
fi

cd "$ROOT_DIR"

echo "[execution-regression] Running runtime execution regression suite..."
"$PYTHON_BIN" -m unittest \
  tests.unit.test_execution_persona \
  tests.unit.test_execution_cluster \
  tests.unit.test_execution_assembly \
  tests.unit.test_execution_engine \
  tests.unit.test_runtime_context \
  tests.unit.test_provider_adapter_layer \
  tests.unit.test_runtime_safety_memory_hooks \
  tests.unit.test_runtime_execution_engine \
  tests.unit.test_runtime_errors_diagnostics \
  -v

echo "[execution-regression] Suite passed."
