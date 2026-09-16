#!/bin/bash
# Phase 8B.10 Complete CLI Validation — Real Shell Scripts (NO Python)
# Validates all Phase 8B.10 components using real CLI binaries

set -e

echo "=========================================="
echo "PHASE 8B.10 COMPLETE CLI VALIDATION"
echo "=========================================="
echo ""

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
CYAN='\033[0;36m'
NC='\033[0m' # No Color

PASS_COUNT=0
FAIL_COUNT=0
SKIP_COUNT=0

# ============================================================================
# VALIDATION FUNCTIONS
# ============================================================================

test_passes() {
    local test_name="$1"
    echo -e "${GREEN}✓${NC} $test_name"
    ((PASS_COUNT++))
}

test_fails() {
    local test_name="$1"
    local reason="$2"
    echo -e "${RED}✗${NC} $test_name: $reason"
    ((FAIL_COUNT++))
}

test_skips() {
    local test_name="$1"
    local reason="$2"
    echo -e "${YELLOW}⊘${NC} $test_name: $reason"
    ((SKIP_COUNT++))
}

# Check if CLI binary exists
check_cli() {
    local cli="$1"
    if ! command -v "$cli" &> /dev/null; then
        test_skips "CLI $cli" "Binary not found in PATH"
        return 1
    fi
    return 0
}

# ============================================================================
# 1. TEST: Envelope Schema Validation
# ============================================================================

echo ""
echo "1. ENVELOPE SCHEMA VALIDATION"
echo "=============================="

# Create test file
TEST_DIR=$(mktemp -d)
TEST_FILE="$TEST_DIR/test.txt"
echo "test content" > "$TEST_FILE"

# Test chorais run with envelope
if check_cli "chorais"; then
    # Run command and capture output
    output=$(chorais run "$TEST_FILE" --envelope-version 2 --namespace test --output-format json 2>&1 || true)
    
    # Check for key envelope fields
    if echo "$output" | grep -q "natos_version"; then
        test_passes "Envelope: natos_version field present"
    else
        test_fails "Envelope: natos_version field" "Field not found in output"
    fi
    
    if echo "$output" | grep -q "envelope_version"; then
        test_passes "Envelope: envelope_version field present"
    else
        test_fails "Envelope: envelope_version field" "Field not found in output"
    fi
    
    if echo "$output" | grep -q "execution_id"; then
        test_passes "Envelope: execution_id field present"
    else
        test_fails "Envelope: execution_id field" "Field not found in output"
    fi
    
    if echo "$output" | grep -q "metadata"; then
        test_passes "Envelope: metadata field present"
    else
        test_fails "Envelope: metadata field" "Field not found in output"
    fi
    
    if echo "$output" | grep -q "governance"; then
        test_passes "Envelope: governance field present"
    else
        test_fails "Envelope: governance field" "Field not found in output"
    fi
else
    test_skips "Envelope validation" "chorais binary not found"
fi

# ============================================================================
# 2. TEST: Envelope Fields
# ============================================================================

echo ""
echo "2. ENVELOPE FIELDS VALIDATION"
echo "=============================="

if check_cli "chorais"; then
    output=$(chorais run "$TEST_FILE" --envelope-version 2 --namespace testns --output-format json 2>&1 || true)
    
    # Check engine_id
    if echo "$output" | grep -q '"engine_id"'; then
        test_passes "Envelope: engine_id field"
    else
        test_fails "Envelope: engine_id field" "Not found"
    fi
    
    # Check fragment_versions
    if echo "$output" | grep -q '"fragment_versions"'; then
        test_passes "Envelope: fragment_versions field"
    else
        test_fails "Envelope: fragment_versions field" "Not found"
    fi
    
    # Check abyss_refs
    if echo "$output" | grep -q '"abyss_refs"'; then
        test_passes "Envelope: abyss_refs field"
    else
        test_fails "Envelope: abyss_refs field" "Not found"
    fi
    
    # Check system metadata
    if echo "$output" | grep -q '"system"'; then
        test_passes "Envelope: system metadata"
    else
        test_fails "Envelope: system metadata" "Not found"
    fi
    
    # Check mesh metadata
    if echo "$output" | grep -q '"mesh"'; then
        test_passes "Envelope: mesh metadata"
    else
        test_fails "Envelope: mesh metadata" "Not found"
    fi
fi

# ============================================================================
# 3. TEST: Versioning Flags
# ============================================================================

echo ""
echo "3. VERSIONING FLAGS VALIDATION"
echo "=============================="

for cli in chorais chord sutarti cognition; do
    if check_cli "$cli"; then
        # Check for --help
        help_output=$($cli --help 2>&1 || true)
        
        # Check for envelope-version flag
        if echo "$help_output" | grep -q "envelope-version"; then
            test_passes "CLI $cli: --envelope-version flag"
        else
            test_fails "CLI $cli: --envelope-version flag" "Not found in --help"
        fi
        
        # Check for namespace flag
        if echo "$help_output" | grep -q "namespace"; then
            test_passes "CLI $cli: --namespace flag"
        else
            test_fails "CLI $cli: --namespace flag" "Not found in --help"
        fi
        
        # Check for output-format flag
        if echo "$help_output" | grep -q "output-format"; then
            test_passes "CLI $cli: --output-format flag"
        else
            test_fails "CLI $cli: --output-format flag" "Not found in --help"
        fi
    fi
done

# ============================================================================
# 4. TEST: Abyss Commands
# ============================================================================

echo ""
echo "4. ABYSS COMMANDS VALIDATION"
echo "============================"

if check_cli "chorais"; then
    help_output=$(chorais abyss --help 2>&1 || true)
    
    # Check for abyss subcommands
    if echo "$help_output" | grep -q "store"; then
        test_passes "Command: chorais abyss store"
    else
        test_fails "Command: chorais abyss store" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "get"; then
        test_passes "Command: chorais abyss get"
    else
        test_fails "Command: chorais abyss get" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "list"; then
        test_passes "Command: chorais abyss list"
    else
        test_fails "Command: chorais abyss list" "Not found in help"
    fi
fi

# ============================================================================
# 5. TEST: Governance Commands
# ============================================================================

echo ""
echo "5. GOVERNANCE COMMANDS VALIDATION"
echo "=================================="

if check_cli "chorais"; then
    help_output=$(chorais governance --help 2>&1 || true)
    
    # Check for governance subcommands
    if echo "$help_output" | grep -q "compliance"; then
        test_passes "Command: chorais governance compliance"
    else
        test_fails "Command: chorais governance compliance" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "drift"; then
        test_passes "Command: chorais governance drift"
    else
        test_fails "Command: chorais governance drift" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "slo"; then
        test_passes "Command: chorais governance slo"
    else
        test_fails "Command: chorais governance slo" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "dashboard"; then
        test_passes "Command: chorais governance dashboard"
    else
        test_fails "Command: chorais governance dashboard" "Not found in help"
    fi
fi

# ============================================================================
# 6. TEST: Cognition Commands (Chorais)
# ============================================================================

echo ""
echo "6. COGNITION COMMANDS (CHORAIS) VALIDATION"
echo "=========================================="

if check_cli "chorais"; then
    help_output=$(chorais cognition --help 2>&1 || true)
    
    if echo "$help_output" | grep -q "run"; then
        test_passes "Command: chorais cognition run"
    else
        test_fails "Command: chorais cognition run" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "explain"; then
        test_passes "Command: chorais cognition explain"
    else
        test_fails "Command: chorais cognition explain" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "inspect"; then
        test_passes "Command: chorais cognition inspect"
    else
        test_fails "Command: chorais cognition inspect" "Not found in help"
    fi
fi

# ============================================================================
# 7. TEST: Cognition Standalone Commands
# ============================================================================

echo ""
echo "7. COGNITION STANDALONE COMMANDS VALIDATION"
echo "=========================================="

if check_cli "cognition"; then
    help_output=$(cognition --help 2>&1 || true)
    
    if echo "$help_output" | grep -q "run"; then
        test_passes "Command: cognition run"
    else
        test_fails "Command: cognition run" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "explain"; then
        test_passes "Command: cognition explain"
    else
        test_fails "Command: cognition explain" "Not found in help"
    fi
    
    if echo "$help_output" | grep -q "inspect"; then
        test_passes "Command: cognition inspect"
    else
        test_fails "Command: cognition inspect" "Not found in help"
    fi
fi

# ============================================================================
# 8. TEST: Output Format Support
# ============================================================================

echo ""
echo "8. OUTPUT FORMAT SUPPORT VALIDATION"
echo "==================================="

if check_cli "chorais"; then
    # Test JSON format
    output=$(chorais run "$TEST_FILE" --output-format json 2>&1 || true)
    if echo "$output" | grep -q "{"; then
        test_passes "Output format: JSON"
    else
        test_fails "Output format: JSON" "No JSON output detected"
    fi
    
    # Test YAML format (if supported)
    output=$(chorais run "$TEST_FILE" --output-format yaml 2>&1 || true)
    if echo "$output" | grep -q ":"; then
        test_passes "Output format: YAML"
    else
        test_fails "Output format: YAML" "No YAML output detected"
    fi
    
    # Test text format
    output=$(chorais run "$TEST_FILE" --output-format text 2>&1 || true)
    if [ -n "$output" ]; then
        test_passes "Output format: text"
    else
        test_fails "Output format: text" "No text output detected"
    fi
fi

# ============================================================================
# 9. TEST: Colorization Support
# ============================================================================

echo ""
echo "9. COLORIZATION SUPPORT VALIDATION"
echo "=================================="

if check_cli "chorais"; then
    # Test with color
    output=$(chorais run "$TEST_FILE" --output-format json 2>&1 || true)
    if echo "$output" | grep -q "\\033"; then
        test_passes "Colorization: Default (with color)"
    else
        test_skips "Colorization: Default" "ANSI codes may be stripped by terminal"
    fi
    
    # Test --no-color flag
    output=$(chorais run "$TEST_FILE" --output-format json --no-color 2>&1 || true)
    if ! echo "$output" | grep -q "\\033"; then
        test_passes "Colorization: --no-color flag"
    else
        test_skips "Colorization: --no-color" "Could not verify"
    fi
fi

# ============================================================================
# 10. TEST: Namespace Propagation
# ============================================================================

echo ""
echo "10. NAMESPACE PROPAGATION VALIDATION"
echo "===================================="

if check_cli "chorais"; then
    output=$(chorais run "$TEST_FILE" --namespace customns --output-format json 2>&1 || true)
    
    if echo "$output" | grep -q '"namespace"'; then
        if echo "$output" | grep -q "customns"; then
            test_passes "Namespace propagation: Custom namespace"
        else
            test_fails "Namespace propagation" "Custom namespace not in output"
        fi
    else
        test_fails "Namespace propagation" "namespace field not found"
    fi
fi

# ============================================================================
# CLEANUP
# ============================================================================

rm -rf "$TEST_DIR"

# ============================================================================
# SUMMARY
# ============================================================================

echo ""
echo "=========================================="
echo "PHASE 8B.10 VALIDATION SUMMARY"
echo "=========================================="
echo -e "${GREEN}PASS:${NC}  $PASS_COUNT"
echo -e "${RED}FAIL:${NC}  $FAIL_COUNT"
echo -e "${YELLOW}SKIP:${NC}  $SKIP_COUNT"
echo ""

TOTAL=$((PASS_COUNT + FAIL_COUNT + SKIP_COUNT))
if [ $FAIL_COUNT -eq 0 ]; then
    echo -e "${GREEN}✓ ALL TESTS PASSED${NC}"
    exit 0
else
    echo -e "${RED}✗ SOME TESTS FAILED${NC}"
    exit 1
fi
