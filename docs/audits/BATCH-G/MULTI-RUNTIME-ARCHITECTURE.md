# Multi-Runtime Parser Generation Architecture

## Current State Analysis

### Three Sources of Truth (Problem)

1. **spec/chord.ebnf** — Language semantics (EBNF notation)
   - Human-readable, platform-agnostic
   - Describes *what* is valid Chord syntax
   - Used for documentation, spec evolution
   - Updated during BATCH-G

2. **scripts/generate_chord_g4_from_spec.py** — Embedded G4 grammar
   - ANTLR4-specific syntax (Python embedded in docstring)
   - Source for Python parser generation
   - Manually maintained alongside EBNF
   - **Diverges during rapid language changes** ← Current BATCH-G problem

3. **chord/grammar/Chord.g4** — Generated ANTLR4 grammar
   - Artifacts of Python generator
   - Input to `antlr4` CLI for parser generation
   - Not the source of truth (auto-generated)
   - Temporary intermediate artifact

### Multi-Runtime Requirements

For supporting other runtimes (Go, Rust, TypeScript, Java, etc.), you'd need:

```
EBNF (spec)
    ↓
    ├── G4 generator (Python) → Chord.g4 → antlr4 CLI → ChordParser.py ✅ Python
    ├── G4 generator (Go)     → Chord.g4 → antlr4 CLI → chord_parser.go
    ├── G4 generator (Rust)   → Chord.g4 → antlr4 CLI → chord_parser.rs
    ├── G4 generator (TS)     → Chord.g4 → antlr4 CLI → ChordParser.ts
    └── G4 generator (Java)   → Chord.g4 → antlr4 CLI → ChordParser.java
```

**Problem:** Each language would need its own embedded G4 grammar in its generator script, creating **5 sources of truth** that drift independently.

---

## Recommended Architecture: EBNF as Single Source of Truth

### Option A: EBNF → G4 → All Runtimes (RECOMMENDED)

```
┌─────────────────────────────────────────────────────────┐
│  spec/chord.ebnf (SINGLE SOURCE OF TRUTH)               │
│  - Platform-agnostic language definition                │
│  - Updated during language evolution (BATCH-G)          │
│  - Machine-parseable EBNF format                        │
└─────────────────────────────────────────────────────────┘
                            ↓
    ┌───────────────────────────────────────────────────┐
    │ ebnf_to_g4.py (EBNF → ANTLR4 converter)           │
    │ - Dynamic parser (not embedded grammar)           │
    │ - Single implementation, all runtimes use it      │
    │ - Generates: chord/grammar/Chord.g4              │
    │ - Deterministic output (hash verification)        │
    └───────────────────────────────────────────────────┘
                            ↓
    ┌───────────────────────────────────────────────────┐
    │  chord/grammar/Chord.g4 (Generated artifact)      │
    │  - ANTLR4 grammar (universal format)              │
    │  - Can be used by any ANTLR4 target language      │
    │  - Checked into version control for traceability  │
    └───────────────────────────────────────────────────┘
                            ↓
        ┌─────────────────────────────────────────┐
        │ antlr4 CLI (single invocation)          │
        │ Supports: Python, Go, Rust, TS, Java   │
        ├─────────────────────────────────────────┤
        │ -Dlanguage=Python3  → ChordParser.py    │
        │ -Dlanguage=Go       → ChordParser.go    │
        │ -Dlanguage=Rust     → ChordParser.rs    │
        │ -Dlanguage=TypeScript → ChordParser.ts  │
        │ -Dlanguage=Java     → ChordParser.java  │
        └─────────────────────────────────────────┘
```

### Implementation: Dynamic EBNF to G4 Converter

Replace the embedded grammar approach with a **proper EBNF parser**:

```python
# scripts/ebnf_to_g4.py (NEW - authoritative converter)

def parse_ebnf(ebnf_text: str) -> dict[str, Rule]:
    """Parse EBNF into structured rules."""
    # Extract rules, handle EBNF syntax properly
    # Return structured representation
    
def convert_rule_to_g4(rule: Rule) -> str:
    """Convert single EBNF rule to ANTLR4 syntax."""
    # EBNF:  Name ::= expr1 | expr2 ;
    # G4:    name : expr1 | expr2 ;
    # Handle:
    #   - { ... } → ( ... )*
    #   - [ ... ] → ( ... )?
    #   - "string" → 'string'
    #   - Identifier references
    
def generate_g4(ebnf_path: Path, g4_path: Path) -> None:
    """Generate Chord.g4 from spec/chord.ebnf."""
    ebnf_text = ebnf_path.read_text()
    ebnf_hash = sha256(ebnf_text)
    
    rules = parse_ebnf(ebnf_text)
    g4_rules = [convert_rule_to_g4(r) for r in rules]
    
    g4_output = f"""/**
 * Chord ANTLR Grammar (auto-generated)
 * Source: spec/chord.ebnf
 * SHA256: {ebnf_hash}
 */
grammar Chord;

{chr(10).join(g4_rules)}
"""
    
    g4_path.write_text(g4_output)
    print(f"Generated {g4_path} from {ebnf_path}")
```

### Workflow for Multi-Runtime Support

```bash
# 1. Update language spec (EBNF only)
# vi spec/chord.ebnf
# Add new concurrency rules for BATCH-G

# 2. Regenerate G4 (ONCE, all runtimes use same G4)
python scripts/ebnf_to_g4.py

# 3. Generate all parser versions
./scripts/regenerate_all_parsers.sh

# ─── This script does: ───
# antlr4 -Dlanguage=Python3 -o chord/parser/generated/python ...
# antlr4 -Dlanguage=Go -o chord/parser/generated/go ...
# antlr4 -Dlanguage=Rust -o chord/parser/generated/rust ...
# antlr4 -Dlanguage=TypeScript -o chord/parser/generated/typescript ...
# (etc for all supported runtimes)
```

---

## Why EBNF Should Be Single Source of Truth

### For Language Definition

| Aspect | EBNF | G4 | Both? |
|--------|------|-----|-------|
| **Human readability** | ✅ Standard notation | ⚠️ ANTLR-specific syntax | → EBNF |
| **Platform independence** | ✅ Any tool can parse | ❌ ANTLR4-specific | → EBNF |
| **Documentation value** | ✅ Describes language | ⚠️ Describes parser | → EBNF |
| **Tool ecosystem** | ✅ Many EBNF parsers | ⚠️ ANTLR4 only | → EBNF |
| **Language evolution** | ✅ Easy to update | ⚠️ Requires regeneration | → EBNF |
| **Version control** | ✅ Compact, meaningful diffs | ❌ Large, cryptic diffs | → EBNF |

### For Parser Generation

| Aspect | G4 | EBNF | Recommendation |
|--------|----|----|---|
| **Parser generation** | ✅ Direct ANTLR4 input | ❌ Needs conversion | Use G4 *generated from* EBNF |
| **Traceability** | ⚠️ No source link | ✅ Can embed EBNF hash | G4 includes EBNF SHA256 |
| **Multi-runtime** | ✅ One G4 for all | ❌ Need language-specific versions | Generate one G4, target all languages |

---

## Recommended Implementation Plan

### Phase 1: Consolidate to EBNF (BATCH-G)

**Current state (broken):**
- spec/chord.ebnf ← source
- scripts/generate_chord_g4_from_spec.py ← embedded G4 (diverges!)
- chord/grammar/Chord.g4 ← generated (out of sync with embedded G4)

**Target state (correct):**
- spec/chord.ebnf ← **single source of truth**
- scripts/ebnf_to_g4.py ← **proper parser, not embedded grammar**
- chord/grammar/Chord.g4 ← auto-generated, includes EBNF hash
- chord/parser/generated/ChordParser.py ← generated from G4

### Phase 2: Multi-Runtime Support (v1.1+)

```python
# scripts/regenerate_all_parsers.sh (NEW)
#!/bin/bash

# Regenerate G4 from EBNF (once)
python scripts/ebnf_to_g4.py

# Generate parsers for all supported runtimes
for lang in Python3 Go Rust TypeScript Java; do
    echo "Generating $lang parser..."
    antlr4 -Dlanguage=$lang \
      -visitor \
      -no-listener \
      chord/grammar/Chord.g4 \
      -o chord/parser/generated/${lang,,}
done
```

### Phase 3: Validate Multi-Runtime Equivalence

```bash
# Verify all generated parsers accept same input
python scripts/validate_parser_equivalence.py \
    --test-fixtures tests/fixtures/ \
    --parsers python go rust typescript
```

---

## Files to Update NOW (BATCH-G)

### Keep (source of truth):
- `spec/chord.ebnf` ← Update with concurrency rules

### Replace (embedded grammar → proper converter):
- `scripts/generate_chord_g4_from_spec.py` 
  - Remove embedded grammar docstring
  - Replace with `ebnf_to_g4.py` (proper EBNF parser)

### Auto-generate (commit for traceability):
- `chord/grammar/Chord.g4` ← Delete/regenerate with EBNF hash
- `chord/parser/generated/ChordParser.py` ← Regenerate with antlr4

### New files:
- `scripts/ebnf_to_g4.py` ← Proper EBNF → G4 converter
- `scripts/regenerate_all_parsers.sh` ← Multi-runtime build script
- `scripts/validate_parser_equivalence.py` ← Cross-runtime tests

---

## Benefits of EBNF-as-Truth Architecture

1. **Single source of truth** — One file to update, all parsers generated from it
2. **Language-agnostic** — EBNF can be parsed by tools in any language
3. **Documentation** — EBNF is the spec, G4 is implementation detail
4. **Traceability** — G4 includes EBNF SHA256, proving provenance
5. **Scalability** — Add new runtimes without editing grammar again
6. **Auditability** — BATCH-G changes visible in single EBNF file
7. **Versionability** — EBNF diffs are meaningful; G4 diffs are noise

---

## Migration Path (Low Risk)

```bash
# Week 1: Implement proper EBNF parser
# Week 2: Replace embedded grammar with ebnf_to_g4.py
# Week 3: Regenerate ChordParser.py
# Week 4: Test, validate equivalence
# Week 5: Remove old generate_chord_g4_from_spec.py
```

**Before:**
```
BATCH-G change → Update EBNF → Update embedded G4 → Regenerate parser → Sync visitor
                  (3 files to change!)
```

**After:**
```
BATCH-G change → Update EBNF → Regenerate all parsers automatically
                  (1 file to change!)
```

---

## Long-Term Vision: Multi-Language Chorais Ecosystem

### Year 1 (v1.0)
- Python parser ✅ (current)
- Single EBNF source of truth

### Year 2 (v1.1)
- Go runtime (Go parser)
- Rust runtime (Rust parser)
- TypeScript/Node.js runtime (TS parser)
- **All generated from same Chord.g4, which is generated from spec/chord.ebnf**

### Year 3 (v2.0)
- Java/JVM runtime
- .NET/C# runtime
- WebAssembly runtime
- **Still using same EBNF, just target different languages**

---

## Recommendation Summary

**Answer:** EBNF should be the single source of language truth, not G4.

**Why:**
- EBNF is platform-agnostic and future-proof
- G4 is implementation detail (ANTLR-specific)
- Multiple runtimes need to parse same language → need one canonical grammar
- Easy to evolve language during BATCH-G → just update EBNF
- Easy to add new runtimes → reuse same G4 → antlr4 CLI generates for new target

**Action:**
1. Immediately: Replace embedded G4 in Python generator with proper EBNF parser
2. BATCH-G: Update only spec/chord.ebnf, regenerate G4 and parsers automatically
3. v1.1+: Support multiple runtimes (Go, Rust, TS, Java) from same EBNF

This architecture scales cleanly and maintains semantic consistency across all implementations.
