#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "[namespace-integrity] checking for stale package references..."

if rg -n "\bfrom chorus\.|\bimport chorus\.|\bchorus\.execution\b|\bchord\.runtime\b|\bchord\.providers\b|\bchord\.execution\b|\bchorais\.runtime\.memory\b|\bchorais\.runtime\.safety\b" \
  chord chorais tests scripts standard_library --glob "*.py"; then
  echo "[namespace-integrity] failed: stale namespace references detected" >&2
  exit 1
fi

echo "[namespace-integrity] verifying language/runtime dependency direction..."
if rg -n "^from chorais\.|^import chorais\." chord --glob "*.py"; then
  echo "[namespace-integrity] failed: chord package depends on chorais" >&2
  exit 1
fi

echo "[namespace-integrity] passed."
