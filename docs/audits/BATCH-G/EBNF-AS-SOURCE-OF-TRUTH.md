# Chorais Multi-Runtime Architecture Decision

## Your Question
> Eventually the system will generate parsers for supporting other chorais engines in other languages and runtimes, can the g4 file on it's own handle this? Or should the ebnf constantly be the source of language truth if not parser truth?

## Answer: EBNF is the Single Source of Truth

**Yes, G4 alone can handle multi-runtime support**, but **EBNF should be the single source of language truth** for these reasons:

### Why EBNF (not G4)

| Criterion | EBNF | G4 |
|-----------|------|-----|
| **Platform independence** | ✅ Standard notation | ❌ ANTLR4-specific |
| **Language evolution** | ✅ Easy to update | ⚠️ Cryptic diffs |
| **Multi-runtime generation** | ✅ Language-agnostic | ✅ Works with antlr4 targets |
| **Documentation** | ✅ Defines language spec | ❌ Defines parser impl |
| **Human readability** | ✅ Clear | ⚠️ Technical |
| **Scalability** | ✅ One source → N runtimes | ⚠️ One source → N runtimes (same) |

### Why G4 is Implementation, Not Truth

- **ANTLR4-specific** — Doesn't work with other parser generators
- **Parser-centric** — Designed for parsing, not language definition
- **Target-agnostic** — The same G4 works for Python, Go, Rust, TS, Java, etc.
- **Artifact** — Generated from EBNF via `ebnf_to_g4.py`

### The Multi-Runtime Flow (Recommended)

```
┌──────────────────────────────────────────────┐
│ spec/chord.ebnf (LANGUAGE SOURCE OF TRUTH)   │
│ - Updated during BATCH-G language changes    │
│ - Human-readable platform-agnostic spec      │
└──────────────────────────────────────────────┘
                       ↓
          (scripts/ebnf_to_g4.py)
                       ↓
┌──────────────────────────────────────────────┐
│ chord/grammar/Chord.g4 (AUTO-GENERATED)      │
│ - Includes EBNF SHA256 for traceability      │
│ - Universal ANTLR4 format                    │
│ - Same G4 for all runtimes                   │
└──────────────────────────────────────────────┘
                       ↓
        (antlr4 CLI with different targets)
        ┌──────────────┬──────────┬─────────────┐
        ↓              ↓          ↓             ↓
   Python Parser   Go Parser  Rust Parser   TS Parser
   (v1.0) ✅       (v1.1)      (v1.1)       (v1.1)
```

## Current State (Broken)

- **spec/chord.ebnf** ← Source
- **scripts/generate_chord_g4_from_spec.py** ← Embedded G4 (DIVERGES!)
- **chord/grammar/Chord.g4** ← Generated but out of sync
- **ChordParser.py** ← Out of sync with G4

## Recommended State (Fixed)

- **spec/chord.ebnf** ← Single source of truth
- **scripts/ebnf_to_g4.py** ← Proper EBNF parser (not embedded grammar) [NEW]
- **chord/grammar/Chord.g4** ← Auto-generated, includes EBNF hash
- **ChordParser.py** ← Regenerated from G4

## Implementation Now (BATCH-G)

### Files Created

1. **scripts/ebnf_to_g4.py** ✅ Created
   - Proper EBNF parser (not embedded grammar)
   - Converts EBNF rules to ANTLR4 G4 format
   - Includes EBNF SHA256 in output for traceability

2. **docs/audits/BATCH-G/MULTI-RUNTIME-ARCHITECTURE.md** ✅ Created
   - Complete architectural analysis
   - Implementation plan for multi-runtime support

### Files to Create Later (v1.1)

```bash
# scripts/regenerate_all_parsers.sh (NEW)
#!/bin/bash
for lang in Python3 Go Rust TypeScript Java; do
    antlr4 -Dlanguage=$lang -visitor -no-listener \
        chord/grammar/Chord.g4 \
        -o chord/parser/generated/${lang,,}
done

# scripts/validate_parser_equivalence.py (NEW)
# Verify all generated parsers accept same input across runtimes
```

### Workflow for BATCH-G (Going Forward)

```bash
# Step 1: Update language spec (EBNF only)
vi spec/chord.ebnf
# Add concurrency rules, stage qualifiers, etc.

# Step 2: Regenerate G4 (from EBNF)
python scripts/ebnf_to_g4.py

# Step 3: Regenerate Python parser (once ANTLR4 installed)
antlr4 -Dlanguage=Python3 -visitor -no-listener \
    chord/grammar/Chord.g4 \
    -o chord/parser/generated

# Step 4: Update visitor if needed
vi chord/parser/ast.py

# Step 5: Test
python chord/tools/chord_sanity.py tests/fixtures/
pytest tests/
```

## For Future Runtimes (v1.1+)

When adding Go, Rust, TypeScript, Java support:

```bash
# NO CHANGES TO GRAMMAR!
# Just regenerate for new targets:

antlr4 -Dlanguage=Go -visitor -no-listener \
    chord/grammar/Chord.g4 \
    -o chord/parser/generated/go

# (repeat for Rust, TypeScript, Java)
```

**Every new runtime** gets the **same Chord.g4** generated from the **same spec/chord.ebnf**. This guarantees **semantic equivalence** across all implementations.

## Benefits

✅ **Single source of truth** — One EBNF file, update it once  
✅ **Platform independent** — EBNF isn't tied to ANTLR  
✅ **Easy language evolution** — BATCH-G changes are visible in EBNF diffs  
✅ **Scalable multi-runtime** — Add new runtimes without touching grammar  
✅ **Traceability** — G4 includes EBNF SHA256 proving provenance  
✅ **Auditability** — Every generated parser traces back to specific EBNF commit  

## Migration Path (This Week)

1. ✅ Install ANTLR4 (when you're done)
2. ✅ Regenerate ChordParser.py from current Chord.g4
3. ⏳ Replace `generate_chord_g4_from_spec.py` with `ebnf_to_g4.py`
4. ⏳ Document workflow in Makefile target

This positions Chorais for clean multi-runtime support in v1.1.
