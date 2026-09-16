#!/usr/bin/env bash

# run_cli_natos_audit.sh — CLI NatosEnvelope Compliance Audit Harness
# 
# Usage:
#   ./run_cli_natos_audit.sh capture   # Capture all CLI outputs
#   ./run_cli_natos_audit.sh scan      # Scan outputs for compliance
#   ./run_cli_natos_audit.sh report    # Generate compliance report

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$SCRIPT_DIR"
AUDIT_DIR="$PROJECT_ROOT/.audit"
OUTPUTS_DIR="$AUDIT_DIR/outputs"
REPORT_FILE="$AUDIT_DIR/cli-compliance-report.md"

# Create audit directories
mkdir -p "$OUTPUTS_DIR"

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[0;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ============================================================================
# CAPTURE PHASE — Run all CLI commands and capture outputs
# ============================================================================

capture_outputs() {
    echo -e "${BLUE}=== CAPTURING CLI OUTPUTS ===${NC}"
    echo "Output directory: $OUTPUTS_DIR"
    echo ""
    
    # Chorais CLI commands
    echo -e "${YELLOW}Chorais CLI:${NC}"
    
    # chorais run (with sample file if available)
    if [ -f "tests/fixtures/breakthrough/sky_blue.chord" ]; then
        echo "  chorais run..." && \
        timeout 10 python -m chorais.cli.main run tests/fixtures/breakthrough/sky_blue.chord > "$OUTPUTS_DIR/chorais_run.json" 2>&1 || true
    fi
    
    # chorais registry
    echo "  chorais registry..." && \
    timeout 10 python -m chorais.cli.main registry list --type persona > "$OUTPUTS_DIR/chorais_registry.json" 2>&1 || true
    
    # chorais workspace-list
    echo "  chorais workspace-list..." && \
    timeout 10 python -m chorais.cli.main workspace-list > "$OUTPUTS_DIR/chorais_workspace.json" 2>&1 || true
    
    # Chord CLI commands
    echo -e "${YELLOW}Chord CLI:${NC}"
    
    # chord run
    if [ -f "tests/fixtures/breakthrough/sky_blue.chord" ]; then
        echo "  chord run..." && \
        timeout 10 python -m chord.cli run tests/fixtures/breakthrough/sky_blue.chord > "$OUTPUTS_DIR/chord_run.json" 2>&1 || true
    fi
    
    # chord test
    if [ -f "tests/fixtures/breakthrough/sky_blue.chord" ]; then
        echo "  chord test..." && \
        timeout 10 python -m chord.cli test tests/fixtures/breakthrough/sky_blue.chord > "$OUTPUTS_DIR/chord_test.json" 2>&1 || true
    fi
    
    # Sutarti CLI commands
    echo -e "${YELLOW}Sutarti CLI:${NC}"
    
    # sutarti status (may require running server, so wrapped in timeout)
    echo "  sutarti status..." && \
    timeout 5 python -m sutarti.cli.main status > "$OUTPUTS_DIR/sutarti_status.json" 2>&1 || true
    
    echo -e "${GREEN}✓ Output capture complete${NC}"
    echo "Outputs saved to: $OUTPUTS_DIR"
    ls -lh "$OUTPUTS_DIR" || true
}

# ============================================================================
# SCAN PHASE — Scan captured outputs for NatosEnvelope compliance
# ============================================================================

scan_outputs() {
    echo -e "${BLUE}=== SCANNING FOR NATOS COMPLIANCE ===${NC}"
    echo ""
    
    local total_scanned=0
    local compliant=0
    local non_compliant=0
    
    # Scan each output file
    for output_file in "$OUTPUTS_DIR"/*.json; do
        if [ ! -f "$output_file" ]; then
            continue
        fi
        
        filename=$(basename "$output_file")
        total_scanned=$((total_scanned + 1))
        
        # Check if file is valid JSON
        if ! json_valid=$(python3 -c "import json; json.load(open('$output_file'))" 2>&1); then
            echo -e "${RED}✗ $filename${NC} — Invalid JSON"
            non_compliant=$((non_compliant + 1))
            continue
        fi
        
        # Check if it has natos_version field (basic compliance check)
        if grep -q '"natos_version"' "$output_file" 2>/dev/null; then
            echo -e "${GREEN}✓ $filename${NC} — NatosEnvelope compliant"
            compliant=$((compliant + 1))
        else
            echo -e "${YELLOW}⚠ $filename${NC} — Not NatosEnvelope (legacy format)"
            non_compliant=$((non_compliant + 1))
        fi
    done
    
    echo ""
    echo "Scan Results:"
    echo "  Total outputs scanned: $total_scanned"
    echo -e "  ${GREEN}Compliant: $compliant${NC}"
    echo -e "  ${YELLOW}Non-compliant: $non_compliant${NC}"
    
    if [ $total_scanned -eq 0 ]; then
        echo -e "${YELLOW}⚠ No outputs captured. Run 'capture' phase first.${NC}"
        return 1
    fi
}

# ============================================================================
# REPORT PHASE — Generate compliance report
# ============================================================================

generate_report() {
    echo -e "${BLUE}=== GENERATING COMPLIANCE REPORT ===${NC}"
    
    cat > "$REPORT_FILE" << 'EOF'
# HITL-3 Batch F Phase 2 — CLI Compliance Audit Report

**Generated:** 2026-09-08  
**Status:** Initial Audit (Pre-Integration)

## Summary

This report captures the current state of CLI outputs before NatosEnvelope integration.

## Output Files Scanned

EOF
    
    # Add file listings
    if [ -d "$OUTPUTS_DIR" ]; then
        echo "| File | Status | Notes |" >> "$REPORT_FILE"
        echo "|------|--------|-------|" >> "$REPORT_FILE"
        
        for output_file in "$OUTPUTS_DIR"/*.json; do
            if [ ! -f "$output_file" ]; then
                continue
            fi
            
            filename=$(basename "$output_file")
            file_size=$(wc -c < "$output_file")
            
            if grep -q '"natos_version"' "$output_file" 2>/dev/null; then
                status="✓ Compliant"
                envelope_type=$(grep -o '"envelope_type":"[^"]*"' "$output_file" | head -1 | cut -d'"' -f4)
                notes="NatosEnvelope ($envelope_type)"
            else
                status="⚠ Legacy"
                notes="Requires wrapping"
            fi
            
            echo "| \`$filename\` | $status | $notes ($file_size bytes) |" >> "$REPORT_FILE"
        done
    fi
    
    cat >> "$REPORT_FILE" << 'EOF'

## Next Steps

1. Integrate CLIOutputWrapper into all CLIs
2. Wrap command outputs in NatosEnvelope
3. Implement CHORAIS_OUTPUT_FORMAT support
4. Re-run audit after integration

## Files

- Audit outputs: `.audit/outputs/`
- Report file: `.audit/cli-compliance-report.md`

---

**End of Audit Report**
EOF
    
    echo -e "${GREEN}✓ Report generated: $REPORT_FILE${NC}"
    cat "$REPORT_FILE"
}

# ============================================================================
# MAIN
# ============================================================================

case "${1:-help}" in
    capture)
        capture_outputs
        ;;
    scan)
        scan_outputs
        ;;
    report)
        generate_report
        ;;
    clean)
        rm -rf "$AUDIT_DIR"
        echo "Cleaned up audit directory"
        ;;
    *)
        cat << 'EOF'
CLI NatosEnvelope Compliance Audit Harness

Usage:
  ./run_cli_natos_audit.sh capture   # Capture all CLI outputs
  ./run_cli_natos_audit.sh scan      # Scan outputs for compliance
  ./run_cli_natos_audit.sh report    # Generate compliance report
  ./run_cli_natos_audit.sh clean     # Clean audit directory

Workflow:
  1. capture — Run all CLI commands and save outputs
  2. scan    — Check outputs for NatosEnvelope compliance
  3. report  — Generate detailed report

Output Directory: .audit/outputs/
Report File: .audit/cli-compliance-report.md

EOF
        exit 1
        ;;
esac
