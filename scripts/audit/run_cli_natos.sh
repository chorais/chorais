#!/usr/bin/env bash

# ============================================================
# Chorais / Sutarti CLI NatosEnvelope Compliance Audit Harness
# ============================================================
#
# Phase 1: Run all CLI commands and spool outputs
# Phase 2: Scan outputs for NatosEnvelope compliance
#
# Usage:
#   ./run_cli_natos_audit.sh capture   # Phase 1
#   ./run_cli_natos_audit.sh scan      # Phase 2
#
# Output directory:
#   cli_outputs/<command>.out
#
# ============================================================

OUTPUT_DIR="cli_outputs"
mkdir -p "$OUTPUT_DIR"

# -----------------------------------------
# List of CLI commands to test
# -----------------------------------------
COMMANDS=(
  "chord run tests/fixtures/breakthrough/sky_blue.chord"
  "chord run tests/fixtures/major/reference_persona_major.chord"
  "chord explain tests/fixtures/breakthrough/sky_blue.chord"
  "chord inspect effective-ir tests/fixtures/breakthrough/sky_blue.chord"
  "chorais registry query --type persona Ressearcher"
  "chorais registry query --type provider ollama"
  "chorais registry inspect"
  "chorais trace inspect tests/fixtures/breakthrough/sky_blue.chord"
  "chorais trace timeline tests/fixtures/breakthrough/sky_blue.chord"
  "chorais ir dump tests/fixtures/breakthrough/sky_blue.chord"
  "chorais ir effective tests/fixtures/breakthrough/sky_blue.chord"
  "chorais memory list"
  "chorais memory inspect sky_answer"
  "chorais registry sync"
  "chorais cluster status"
  "sutarti scena run tests/fixtures/breakthrough/sky_blue.chord"
  "sutarti stage run tests/fixtures/breakthrough/sky_blue.chord"
)

# -----------------------------------------
# Phase 1 — Capture CLI outputs
# -----------------------------------------
capture_outputs() {
  echo "=== Phase 1: Capturing CLI outputs ==="
  for CMD in "${COMMANDS[@]}"; do
    SAFE_NAME=$(echo "$CMD" | tr ' /' '__')
    OUTFILE="$OUTPUT_DIR/${SAFE_NAME}.txt"

    echo "[RUN] $CMD"
    $CMD > "$OUTFILE" 2>&1

    echo "  -> Output saved to $OUTFILE"
  done
}

# -----------------------------------------
# Phase 2 — Scan for Natos compliance
# -----------------------------------------
scan_outputs() {
  echo "=== Phase 2: Scanning for NatosEnvelope compliance ==="
  printf "%-70s %-10s\n" "COMMAND" "NATOS?"

  for CMD in "${COMMANDS[@]}"; do
    SAFE_NAME=$(echo "$CMD" | tr ' /' '__')
    OUTFILE="$OUTPUT_DIR/${SAFE_NAME}.txt"

    if grep -qiE "natos_version|natos" "$OUTFILE"; then
      printf "%-70s %-10s\n" "$CMD" "YES"
    else
      printf "%-70s %-10s\n" "$CMD" "NO"
    fi
  done
}

# -----------------------------------------
# Main dispatch
# -----------------------------------------
case "$1" in
  capture)
    capture_outputs
    ;;
  scan)
    scan_outputs
    ;;
  *)
    echo "Usage: $0 {capture|scan}"
    exit 1
    ;;
esac
