# BATCH-G Grammar Synchronization Plan

## Problem Statement

During BATCH-G (adding concurrency semantics), the grammar pipeline has diverged:

1. **spec/chord.ebnf** — Canonical language specification (maintained)
2. **scripts/generate_chord_g4_from_spec.py** — Embedded G4 grammar (maintained, working)
3. **chord/grammar/Chord.g4** — Generated ANTLR grammar (generated from script, has scenaStageQualifier)
4. **chord/parser/generated/ChordParser.py** — ANTLR-generated parser (OUT OF SYNC — missing scenaStageQualifier method)

## Root Cause

The ANTLR parser (ChordParser.py) was generated from an **older version of Chord.g4** that didn't include the `scenaStageQualifier` rule. The rule is now in the grammar, but the parser hasn't been regenerated.

## Evidence

**Current state:**
- `spec/chord.ebnf` line 393-397: Defines `ScenaStageQualifier` ✅
- `scripts/generate_chord_g4_from_spec.py` line 438-443: Defines `scenaStageQualifier` ✅
- `chord/grammar/Chord.g4` line 411-415: Defines `scenaStageQualifier` ✅
- `chord/parser/generated/ChordParser.py`: Missing `scenaStageQualifier()` method ❌

**Error discovered:**
```
AttributeError: 'ScenaStageDeclContext' object has no attribute 'scenaStageQualifier'
```

This is raised in `chord/parser/ast.py` line 1203 when the visitor tries to call a method that doesn't exist in the generated parser.

## Solution

### Phase 1: Verify Grammar Alignment ✅
The generator script DOES have the correct grammar. No changes needed to the generator.

### Phase 2: Regenerate Chord.g4
Already done by running `scripts/generate_chord_g4_from_spec.py`:
```bash
python scripts/generate_chord_g4_from_spec.py
```
This updates `chord/grammar/Chord.g4` with spec hash for traceability.

### Phase 3: Regenerate ChordParser.py (BLOCKED)
**Requires ANTLR4 installation** (not available in current environment):

```bash
# Install ANTLR4 (macOS)
brew install antlr

# Generate Python parser from Chord.g4
antlr4 -Dlanguage=Python3 -visitor -no-listener \
  chord/grammar/Chord.g4 \
  -o chord/parser/generated
```

Alternatively, use Docker:
```bash
docker run -v $(pwd):/work antlr/antlr4:latest \
  -Dlanguage=Python3 -visitor -no-listener \
  /work/chord/grammar/Chord.g4 \
  -o /work/chord/parser/generated
```

## BATCH-G Workflow for Adding Concurrency Semantics

When adding new concurrency grammar rules during BATCH-G:

1. **Update spec/chord.ebnf** — Add/modify rules in EBNF
2. **Update scripts/generate_chord_g4_from_spec.py** — Update embedded G4 grammar to match EBNF
3. **Run generator** — `python scripts/generate_chord_g4_from_spec.py`
4. **Regenerate parser** — `antlr4 -Dlanguage=Python3 ...` (requires ANTLR4)
5. **Update visitor** — `chord/parser/ast.py` if new visitor methods needed
6. **Add tests** — Test fixtures and round-trip validation

## Files Involved

| File | Purpose | Maintainability |
|------|---------|-----------------|
| spec/chord.ebnf | Canonical spec (EBNF format) | Manual edits |
| scripts/generate_chord_g4_from_spec.py | G4 generator with embedded grammar | Manual edits |
| chord/grammar/Chord.g4 | Generated ANTLR grammar | AUTO-GENERATED |
| chord/parser/generated/ChordParser.py | Generated Python parser | AUTO-GENERATED |
| chord/parser/ast.py | AST visitor (bridges parser → IR) | Manual edits |

## Immediate Actions

1. ✅ **Document the issue** — This plan
2. ⏳ **Install ANTLR4** — Needed for parser regeneration
3. ❌ **Regenerate ChordParser.py** — Blocked on ANTLR4 availability
4. ⏳ **Add validation** — Test to verify grammar/parser sync

## Testing After Regeneration

Once ChordParser.py is regenerated, verify with:

```bash
# Parse test files that currently fail
python chord/tools/chord_sanity.py tests/golden/transitions/ --max-depth 1

# Should output:
# tests/golden/transitions/input.chord ✓

# Run full test suite
pytest tests/ -v
```

## Risk Assessment

**Risk Level:** LOW (mechanical regeneration, no logic changes)

**Blocked By:** ANTLR4 not installed in development environment

**Mitigation:** Use Docker container to regenerate if ANTLR4 installation fails

## References

- [ANTLR4 Python Target](https://github.com/antlr/antlr4/blob/master/doc/python-target.md)
- [Chord Language Spec](../../../spec/chord.ebnf)
- [Related Issue: Parse Errors](../rc-reconciliation/EXECUTIVE_SUMMARY.md)
