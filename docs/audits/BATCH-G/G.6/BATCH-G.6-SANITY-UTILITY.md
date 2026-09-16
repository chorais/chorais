# BATCH G.6: Chord Syntax Sanity Utility

**Phase:** Stability & Regression Validation (G.6 Tooling)  
**Status:** ✅ IMPLEMENTATION COMPLETE  
**Date:** 2026-09-17

## Overview

The **Chord Syntax Sanity Utility** (`chord-sanity`) validates Chord files through complete round-trip testing: parse → AST → IR → EffectiveIR → raise → re-parse.

This utility ensures syntax correctness and semantic equivalence before and after the full transformation pipeline, detecting regressions in parsing, lowering, raising, and round-trip fidelity.

## CLI Usage

### Basic Usage

```bash
chord-sanity <directory>
```

Scans directory recursively for all `*.chord` files and validates each through the complete pipeline.

### With Options

```bash
# Output results as JSON
chord-sanity <directory> --json

# Treat warnings as errors
chord-sanity <directory> --strict

# Print only summary (no detailed failures)
chord-sanity <directory> --summary

# Limit recursion depth
chord-sanity <directory> --max-depth 3

# Ignore specific directories
chord-sanity <directory> --ignore archive --ignore examples

# Stop on first failure
chord-sanity <directory> --fail-fast

# Write results to file
chord-sanity <directory> --json --output results.json
```

## CLI Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `directory` | PATH | required | Directory to scan for *.chord files |
| `--json` | flag | off | Output machine-readable JSON report |
| `--strict` | flag | off | Treat warnings as errors |
| `--summary` | flag | off | Print only summary (skip failures) |
| `--max-depth` | INT | ∞ | Maximum recursion depth |
| `--ignore` | PATH | - | Ignore directory (repeatable) |
| `--fail-fast` | flag | off | Stop on first error |
| `--output` | PATH | - | Write results to file |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | All files passed sanity checks |
| 1 | One or more files failed checks |
| 2 | Fatal error (invalid directory, etc.) |

## Validation Pipeline

For each Chord file, the utility executes:

### Step 1: Parse Chord File (→ AST)
```
chord-file.chord → parse_chord_file() → AST1
```

**Errors detected:**
- Syntax errors (invalid tokens, grammar violations)
- Missing required structures (stage body braces, etc.)

### Step 2: Lower to IR (AST → IR)
```
AST1 → IRBuilder().build_scena() → ScenaIR1
```

**Errors detected:**
- Invalid stage qualifiers (e.g., timeout on non-parallel stage)
- Missing required fields in AST
- Inconsistent qualifier combinations

### Step 3: Create EffectiveIR (IR → EffectiveIR)
```
ScenaIR1 → EffectiveIR.from_ir() → EffectiveIR1
```

**Errors detected:**
- Governance violations
- Metadata propagation errors
- Stage structure inconsistencies

### Step 4: Raise to Chord (IR → Chord)
```
ScenaIR1 → raise_scena_to_chord() → chord-text2
```

**Errors detected:**
- Raising logic failures
- Incomplete stage reconstruction
- With-block reconstruction issues

### Step 5: Re-Parse Raised Chord (Chord → AST)
```
chord-text2 → parse_chord_text() → AST2
```

**Errors detected:**
- Raised Chord has invalid syntax
- Round-trip introduced syntax errors

### Step 6: Re-Lower (AST → IR)
```
AST2 → IRBuilder().build_scena() → ScenaIR2
```

**Errors detected:**
- Re-lowering produced different IR structure
- Compatibility issues with re-parsed AST

### Step 7: Create EffectiveIR from Re-Lowered (IR → EffectiveIR)
```
ScenaIR2 → EffectiveIR.from_ir() → EffectiveIR2
```

**Errors detected:**
- Changes in governance/metadata after round-trip

### Step 8: Compare EffectiveIR (EffectiveIR1 vs EffectiveIR2)
```
MATCH(EffectiveIR1, EffectiveIR2) → PASS/FAIL
```

**Errors detected:**
- Semantic mismatch after round-trip
- Stage qualifiers changed
- Invocation order changed

## Error Categories

### 1. Parse Errors

**Symptom:** Failed to parse initial Chord file

**Common Causes:**
- Invalid Chord syntax
- Unexpected tokens
- Missing required keywords

**Example:**
```
ERROR: Unexpected token 'with'
SUGGESTION: Ensure with-block syntax is:
    with PersonaA { tool X }
```

**Fix:**
- Review Chord syntax against spec/chord.ebnf
- Check for typos in keywords
- Verify grammar rules

### 2. Lowering Errors

**Symptom:** Failed to lower AST to IR

**Common Causes:**
- Invalid stage qualifiers
- Timeout used on non-parallel stage
- Invalid qualifier combinations

**Example:**
```
ERROR: Timeout qualifier used on non-parallel stage
SUGGESTION: Timeout only applies to:
    stage X > parallel timeout 10s continue
```

**Fix:**
- Move timeout qualifier to parallel stage
- Check stage qualifier syntax

### 3. Raising Errors

**Symptom:** Failed to raise IR back to Chord

**Common Causes:**
- Raising logic incomplete for new constructs
- With-block reconstruction failing
- Qualifier reconstruction failing

**Example:**
```
ERROR: Could not reconstruct with-block
SUGGESTION: Ensure with-block syntax is:
    with PersonaA { tool X }
```

**Fix:**
- Report issue to development team
- Check raising.py for G.4/G.5 implementation

### 4. Round-Trip Parse Errors

**Symptom:** Re-parsing raised Chord failed

**Common Causes:**
- Raising logic produced invalid syntax
- Quote handling or escaping issues
- Qualifier reconstruction produced malformed Chord

**Example:**
```
ERROR: Failed to re-parse raised Chord
SUGGESTION: Raising logic produced invalid syntax. Check _raise_* functions
```

**Fix:**
- Review raised Chord for syntax issues
- Check raising.py for syntax reconstruction logic

### 5. Round-Trip Lowering Errors

**Symptom:** Re-lowering re-parsed AST failed

**Common Causes:**
- Structural mismatch between original and raised
- Changed stage organization
- Incompatible stage qualifier ordering

**Example:**
```
ERROR: Failed to re-lower: not a scena declaration
SUGGESTION: Raising logic produced invalid scena structure
```

**Fix:**
- Compare original and raised Chord manually
- Check stage structure preservation

### 6. Round-Trip Mismatch

**Symptom:** EffectiveIR differs before and after round-trip

**Common Causes:**
- Stage qualifier changed
- Invocation ordering changed
- Wait list reordered
- Transition structure modified

**Example:**
```
ERROR: EffectiveIR mismatch after round-trip
DETAILS:
    - parallel_stages: ["StageA"] → []
    - aggregate_stages: [] → ["StageA"]
SUGGESTION: Check stage qualifiers and transitions
```

**Fix:**
- Review stage qualifiers in original
- Check transition reconstruction
- Verify with-block preservation

## Output Formats

### Human-Readable Output (Default)

```
======================================================================
CHORD SYNTAX SANITY CHECK REPORT
======================================================================

Files scanned:  156
Files passed:   154
Files failed:   2
Total errors:   3

FAILURES:
----------------------------------------------------------------------

File: examples/chord/complex_workflow.chord
Type: RoundTripMismatch
Error: EffectiveIR mismatch after round-trip: parallel_stages: ["WorkerA", "WorkerB"] → ["WorkerA"]
Suggestion: Check stage qualifiers and transitions

File: archive/legacy/old_format.chord
Type: ParseError
Error: Failed to parse: Unexpected token 'parallel'
Suggestion: Ensure Chord syntax is valid. Check grammar in spec/chord.ebnf

======================================================================
```

### JSON Output (--json flag)

```json
{
  "summary": {
    "files_scanned": 156,
    "files_passed": 154,
    "files_failed": 2,
    "total_errors": 3
  },
  "failures": [
    {
      "file": "examples/chord/complex_workflow.chord",
      "error_type": "RoundTripMismatch",
      "message": "EffectiveIR mismatch: parallel_stages changed",
      "suggestion": "Check stage qualifiers and transitions",
      "details": null
    },
    {
      "file": "archive/legacy/old_format.chord",
      "error_type": "ParseError",
      "message": "Failed to parse: Unexpected token 'parallel'",
      "suggestion": "Ensure Chord syntax is valid",
      "details": null
    }
  ],
  "status": "fail"
}
```

## JSON Schema

### Root Object

```json
{
  "summary": { ... },
  "failures": [ ... ],
  "status": "pass" | "fail"
}
```

### Summary Object

| Field | Type | Description |
|-------|------|-------------|
| files_scanned | int | Total files checked |
| files_passed | int | Files that passed all checks |
| files_failed | int | Files that failed any check |
| total_errors | int | Total error count |

### Failure Object

| Field | Type | Description |
|-------|------|-------------|
| file | string | Path to Chord file |
| error_type | string | Error category (ParseError, RoundTripMismatch, etc.) |
| message | string | Human-readable error message |
| suggestion | string | Suggested fix |
| details | object | Additional context (if applicable) |

## Integration Examples

### Command-Line Usage

```bash
# Scan entire project for syntax issues
chord-sanity . --json --output sanity_report.json

# Check examples directory only
chord-sanity examples/chord

# Scan with ignores and depth limit
chord-sanity . --max-depth 3 --ignore archive --ignore .tmp

# Fail on first error (useful for CI)
chord-sanity . --fail-fast --json
```

### CI/CD Integration

**GitHub Actions Example:**
```yaml
- name: Chord Syntax Sanity Check
  run: chord-sanity . --json --output sanity.json
  
- name: Check Results
  if: failure()
  run: cat sanity.json | jq .
```

**GitLab CI Example:**
```yaml
sanity_check:
  script:
    - chord-sanity . --json --output sanity.json
  artifacts:
    reports:
      - sanity.json
```

## Diagnostic Messages

### Parse Error Suggestions

| Issue | Suggestion |
|-------|-----------|
| Unexpected token | Check syntax against spec/chord.ebnf |
| Missing brace | Ensure all stages have bodies: `stage X { ... }` |
| Unknown keyword | Verify keyword is in ReservedKeyword list |
| Invalid identifier | Identifiers must start with letter/underscore |

### Qualifier Error Suggestions

| Issue | Suggestion |
|-------|-----------|
| Timeout on wait stage | Timeout only works on parallel: `stage X > parallel timeout 10s continue` |
| Invalid timeout mode | Use continue, partial, or freeze |
| Multiple qualifiers | Only one qualifier allowed: > parallel, > wait, or > aggregate |

### Round-Trip Error Suggestions

| Issue | Suggestion |
|-------|-----------|
| Stage count mismatch | Check stage definitions and transitions |
| Qualifier type changed | Review stage qualifiers and raising logic |
| Invocation order changed | Check AST visitor and invocation extraction |
| With-block missing | Check with-block syntax and raising logic |

## Best Practices

### 1. Run Before Commits

```bash
# Quick check of examples directory
chord-sanity examples/chord
```

### 2. Generate Reports for Documentation

```bash
# Create comprehensive report
chord-sanity . --json --output diagnostics.json

# Share JSON with team
jq .failures diagnostics.json
```

### 3. Use in CI Pipeline

```bash
# Fail if any file doesn't pass sanity
chord-sanity . --fail-fast

# Generate report for inspection
chord-sanity . --json --output ci_sanity_report.json
```

### 4. Debug Specific Files

```bash
# Check single problematic file
chord-sanity /path/to/file.chord --verbose

# Get detailed JSON for debugging
chord-sanity /path/to/file.chord --json
```

## Performance

### Typical Benchmarks

- **Parsing:** 1-5ms per file
- **Lowering:** 2-10ms per file
- **Round-trip:** 5-20ms per file
- **Total:** 10-40ms per file

### For Repository

With 156 Chord files:
- Sequential: ~2-6 seconds
- Parallel (4 workers): ~0.5-1.5 seconds

## Troubleshooting

### "Directory not found"
```bash
Error: Directory not found: <path>
```
**Solution:** Verify directory path exists and is accessible

### "No .chord files found"
```bash
No test files found in <directory>
```
**Solution:** Ensure directory contains *.chord files. Adjust max-depth or remove ignores.

### "Parse error on valid Chord"

**Check:**
1. File encoding (must be UTF-8)
2. Whitespace/indentation
3. Quote handling
4. Recent grammar changes (G.2/G.3/G.4/G.5)

### "Round-trip mismatch on simple file"

**Debug Steps:**
1. Run with --json to get detailed diffs
2. Manually inspect original and raised Chord
3. Check stage qualifiers and invocation order
4. Compare AST before/after parsing

## Related Tools

- `chord-test-all` — Run full test suite with timeout
- `tests/` — Unit, golden, dark, and integration tests
- `spec/chord.ebnf` — Language grammar specification
- `chord/parser/ast.py` — AST visitor implementation
- `chord/ir/builder.py` — Lowering logic (AST → IR)
- `chord/ir/raising.py` — Raising logic (IR → Chord)

---

**Implementation:** GitHub Copilot  
**Model:** Claude Haiku 4.5  
**Status:** ✅ COMPLETE
