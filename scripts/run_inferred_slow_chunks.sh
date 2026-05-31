#!/usr/bin/env bash

set -uo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PYTEST_BIN="${PYTEST_BIN:-$ROOT_DIR/.venv/bin/python}"
RUN_TS="$(date +%Y%m%d_%H%M%S)"
OUT_DIR="${OUT_DIR:-$ROOT_DIR/test_logs/inferred_slow_chunks_$RUN_TS}"
TIMEOUT_SECONDS="${TIMEOUT_SECONDS:-60}"

mkdir -p "$OUT_DIR"

COMMANDS=(
  "$PYTEST_BIN -m pytest -q tests/unit/test_capability_and_authority_semantics_x55c23.py tests/unit/test_principal_identity_and_role_binding_x55c24.py tests/unit/test_security_classes_and_governance_band_x55c25.py"
  "$PYTEST_BIN -m pytest -q tests/unit/test_provider_access_control_and_registry_enforcement_x55c26.py tests/unit/test_registry_loader_governance_and_plugin_security_semantics_x55c27.py tests/unit/test_memory_context_trace_governance_integration_x55c28.py"
  "$PYTEST_BIN -m pytest -q tests/unit/test_metadata_override_governance_x55c29.py tests/unit/test_chorus_termination_semantics_x55c21.py tests/unit/test_chorus_error_propagation_semantics_x55c22.py"
  "$PYTEST_BIN -m pytest -q tests/unit/test_chorus_replay_governance_semantics_x55c201.py tests/unit/test_chorus_retry_semantics_x55c202.py"
  "$PYTEST_BIN -m pytest -q tests/concurrency/test_concurrent_execution_x5910.py"
  "$PYTEST_BIN -m pytest -q tests/concurrency/test_concurrent_governance_x5910.py"
  "$PYTEST_BIN -m pytest -q tests/concurrency/test_concurrent_identity_x5910.py"
  "$PYTEST_BIN -m pytest -q tests/concurrency/test_concurrent_provenance_x5910.py"
  "$PYTEST_BIN -m pytest -q tests/concurrency/test_concurrent_replay_x5910.py"
  "$PYTEST_BIN -m pytest -q tests/concurrency/test_concurrent_restart_lowering_x5910.py"
  "$PYTEST_BIN -m pytest -q tests/concurrency/test_concurrency_stress_x5910.py"
)

SUMMARY_FILE="$OUT_DIR/summary.tsv"
printf "chunk\tstatus\texit_code\telapsed_seconds\tlog_file\tcommand\n" > "$SUMMARY_FILE"

total_chunks="${#COMMANDS[@]}"

echo "Starting inferred slow chunk runner"
echo "Root: $ROOT_DIR"
echo "Logs: $OUT_DIR"
echo "Per-chunk timeout: ${TIMEOUT_SECONDS}s"
echo

for i in "${!COMMANDS[@]}"; do
  chunk_num=$((i + 1))
  chunk_id="$(printf "%02d" "$chunk_num")"
  cmd="${COMMANDS[$i]}"
  log_file="$OUT_DIR/chunk_${chunk_id}.log"

  start_epoch="$(date +%s)"

  {
    echo "=== Chunk $chunk_id/$total_chunks ==="
    echo "Started: $(date -Is)"
    echo "Command: $cmd"
    echo

    timeout --signal=TERM --kill-after=10s "${TIMEOUT_SECONDS}s" \
      bash -lc "cd \"$ROOT_DIR\" && source \"$ROOT_DIR/.venv/bin/activate\" && $cmd"

    exit_code=$?
    echo
    echo "Exit code: $exit_code"
    echo "Finished: $(date -Is)"
    echo "=== End Chunk $chunk_id ==="
    exit "$exit_code"
  } >"$log_file" 2>&1

  exit_code=$?
  end_epoch="$(date +%s)"
  elapsed="$((end_epoch - start_epoch))"

  status="failed"
  if [[ "$exit_code" -eq 0 ]]; then
    status="passed"
  elif [[ "$exit_code" -eq 124 || "$exit_code" -eq 137 ]]; then
    status="timeout"
  fi

  printf "%s\t%s\t%s\t%s\t%s\t%s\n" \
    "$chunk_id" "$status" "$exit_code" "$elapsed" "$log_file" "$cmd" >> "$SUMMARY_FILE"

  echo "Chunk $chunk_id: $status (exit=$exit_code, ${elapsed}s)"
  echo "  Log: $log_file"
done

echo
echo "All chunks complete."
echo "Summary: $SUMMARY_FILE"

awk -F'\t' '
  NR > 1 {
    count[$2]++
  }
  END {
    printf "Passed: %d\n", count["passed"] + 0
    printf "Timeout: %d\n", count["timeout"] + 0
    printf "Failed: %d\n", count["failed"] + 0
  }
' "$SUMMARY_FILE"
