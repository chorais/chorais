#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTHON_BIN="${ROOT_DIR}/.venv/bin/python"

if [[ ! -x "${PYTHON_BIN}" ]]; then
  echo "Missing virtualenv python at ${PYTHON_BIN}" >&2
  exit 1
fi

cd "${ROOT_DIR}"

"${PYTHON_BIN}" -m unittest \
  tests.unit.test_expansion_regression_suite \
  tests.unit.test_expansion_engine \
  tests.unit.test_stdlib_plugin_loader \
  tests.unit.test_stdlib_import_graph \
  tests.unit.test_minor_profile_semantics \
  tests.unit.test_minor_to_major_upgrade \
  tests.unit.test_chord_emitter \
  -v