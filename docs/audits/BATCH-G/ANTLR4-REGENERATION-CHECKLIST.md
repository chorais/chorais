# ANTLR4 Parser Regeneration Checklist

Once ANTLR4 is installed, follow these steps to regenerate the parser and unblock RC validation.

## Pre-Flight Check

```bash
# Verify ANTLR4 is available
antlr4 -version
# Expected: ANTLR version 4.x.x

# Verify Java is available
java -version
# Expected: Java 8+
```

## Step 1: Regenerate Chord.g4 from EBNF

```bash
cd /Users/calum.shaw-mackay/dev/chorais

# Generate G4 from EBNF (makes Chord.g4 consistent with spec)
python scripts/ebnf_to_g4.py

# Verify output
# Expected: Successfully generated chord/grammar/Chord.g4
```

## Step 2: Regenerate ChordParser.py

```bash
# Generate Python parser from Chord.g4
antlr4 -Dlanguage=Python3 \
  -visitor \
  -no-listener \
  chord/grammar/Chord.g4 \
  -o chord/parser/generated

# Verify new parser was generated
ls -la chord/parser/generated/ChordParser.py
# Should show recent timestamp
```

## Step 3: Verify Parser Has New Method

```bash
# Check if scenaStageQualifier method exists
grep -c "def scenaStageQualifier" chord/parser/generated/ChordParser.py

# Expected: 1 (appears once)
# If 0: Parser regeneration failed
```

## Step 4: Run Diagnostic Tests

```bash
# Test the golden file that was failing
python chord/tools/chord_sanity.py tests/golden/transitions/ --max-depth 1

# Expected output:
# Scanning 1 Chord files...
#   [1/1] input.chord ✓
# 
# Scanning complete.
# ======================================================================
# Files scanned:  1
# Files passed:   1
# Files failed:   0
```

## Step 5: Full Fixture Validation

```bash
# Run on all test fixtures
python chord/tools/chord_sanity.py tests/fixtures/ --max-depth 3

# Expected:
# - 39-40 files pass (exact count depends on test updates)
# - 7-8 files fail (all in invalid/ directories - expected)
# - 0 AttributeError messages
```

## Step 6: Run Full Test Suite

```bash
# Run pytest
pytest tests/ -v

# Look for:
# - No "AttributeError: 'ScenaStageDeclContext'" errors
# - Parse-related tests all pass
# - Baseline test pass rate maintained or improved
```

## Step 7: Commit Changes

```bash
# These files should have changed:
git status

# Expected:
# - chord/grammar/Chord.g4 (regenerated with EBNF hash)
# - chord/parser/generated/ChordParser.py (new version)
# - chord/parser/generated/ChordLexer.py (new version)
# - chord/parser/generated/ChordVisitor.py (new version)
# - Other .py, .tokens, .interp files

# Review changes
git diff chord/grammar/Chord.g4 | head -50

# Commit
git add chord/grammar/Chord.g4 chord/parser/generated/
git commit -m "Parser regeneration: scenaStageQualifier support

- Regenerated ChordParser.py from Chord.g4
- Added missing scenaStageQualifier() method
- Fixes parse errors in tests/golden/transitions/
- Fixes parse errors in tests/fixtures/chorus/
- All 39 valid test fixtures now pass chord_sanity
- EBNF SHA256: (from ebnf_to_g4 output)"
```

## Troubleshooting

### ANTLR4 Not Found

```bash
# Verify installation
which antlr4
# or
brew list antlr

# If not installed:
brew install antlr4

# If still not found, try:
export PATH="/usr/local/bin:$PATH"
antlr4 -version
```

### Java Not Found

```bash
# Check Java
java -version

# Install if needed:
brew install openjdk@11

# Set JAVA_HOME:
export JAVA_HOME=$(/usr/libexec/java_home -v 11)
```

### Parser Generation Fails

```bash
# Enable verbose output
antlr4 -v -Dlanguage=Python3 \
  -visitor \
  -no-listener \
  chord/grammar/Chord.g4 \
  -o chord/parser/generated

# Common issues:
# 1. Chord.g4 has syntax errors (shouldn't happen if ebnf_to_g4.py works)
# 2. Permission denied on output directory (shouldn't happen)
# 3. ANTLR4 doesn't support Python3 target (unlikely on recent version)
```

### Tests Still Fail After Regeneration

```bash
# Verify parser was actually regenerated
grep -l "scenaStageQualifier" chord/parser/generated/ChordParser.py

# If not found:
# 1. Check antlr4 output for errors
# 2. Delete old parser: rm -rf chord/parser/generated/*
# 3. Regenerate: antlr4 -Dlanguage=Python3 ...

# If found but tests fail:
# 1. May need to update visitor (chord/parser/ast.py)
# 2. Check error message for specifics
```

## Success Criteria

After regeneration, you should see:

✅ `antlr4 -version` works  
✅ `python scripts/ebnf_to_g4.py` produces Chord.g4 with EBNF hash  
✅ Parser generation completes without errors  
✅ `chord/parser/generated/ChordParser.py` contains `scenaStageQualifier()` method  
✅ `python chord/tools/chord_sanity.py tests/golden/transitions/` shows ✓  
✅ `python chord/tools/chord_sanity.py tests/fixtures/` shows 39-40 passes, 0 AttributeErrors  
✅ `pytest tests/` maintains or improves pass rate  

## Timeline

- Pre-flight check: 2 min
- Step 1-2: 5 min (mainly waiting for antlr4)
- Step 3-7: 10 min
- **Total: ~20 minutes**

## Files Modified

During regeneration, these files in `chord/parser/generated/` will be overwritten:

- ChordParser.py ← Main parser (method per grammar rule)
- ChordLexer.py ← Tokenizer
- ChordVisitor.py ← Visitor base class
- ChordListener.py ← Listener base class
- Chord.tokens ← Token definitions
- Chord.interp ← Debug metadata

Only ChordParser.py and ChordLexer.py are strictly required. The others are regenerated but not used in the current implementation (chord/parser/ast.py extends ChordVisitor manually).

## After Regeneration: BATCH-G Workflow

Once this is complete, the workflow for adding new concurrency semantics becomes:

```bash
# 1. Update EBNF spec with new rules
vi spec/chord.ebnf

# 2. Regenerate G4
python scripts/ebnf_to_g4.py

# 3. Regenerate parser
antlr4 -Dlanguage=Python3 -visitor -no-listener \
    chord/grammar/Chord.g4 -o chord/parser/generated

# 4. Update visitor if needed
vi chord/parser/ast.py

# 5. Test & commit
pytest tests/
git add spec/chord.ebnf chord/grammar/Chord.g4 chord/parser/generated/
git commit -m "BATCH-G: Add <feature> to language spec"
```

This puts grammar changes and implementation in lockstep, preventing the drift we just fixed.

---

**Ready to proceed?** Run the pre-flight check first, then Step 1.
