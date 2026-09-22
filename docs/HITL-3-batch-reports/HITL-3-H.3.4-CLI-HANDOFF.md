# HITL-3 Batch H.3.4: CLI Analysis Handoff

**Date:** 2026-09-18  
**Status:** Analysis Complete ✅ — Ready for Implementation  
**Deliverable:** `chord/HITL-3-BATCH-H.3.4-CLI-ANALYSIS.md`

---

## Quick Reference: Recommended CLI Structure

### Primary: Extended `chord inspect` (Backward Compatible)

```bash
# Scena inheritance diagnostics
chord inspect scena program.chord --origins              # Where elements came from
chord inspect scena program.chord --inheritance         # Parent chain + merge report
chord inspect scena program.chord --conflicts           # Inheritance conflicts
chord inspect scena program.chord --traces              # InheritanceTrace events
chord inspect scena program.chord --round-trip          # Deterministic round-trip check

# Assembly equivalents
chord inspect assembly program.chord --origins
chord inspect assembly program.chord --inheritance
# ... etc

# Composable flags
chord inspect scena program.chord --origins --conflicts  # Combine inspections
chord inspect scena program.chord --output json          # Machine-readable output
chord inspect scena program.chord --no-color             # No ANSI colors
```

### Secondary: `chord inheritance` Alias (Explicit Intent)

```bash
# Shorthand for "show all inheritance diagnostics"
chord inheritance scena program.chord                    # All inheritance info
chord inheritance assembly program.chord                # Same for assemblies

# Equivalent to: inspect scena --inheritance --traces --origins --conflicts
```

---

## Key Architecture Decisions

### 1. CLI Layering
| CLI | Layer | Purpose |
|-----|---|---|
| `chord` | **Language** | DSL validation, compilation, diagnostics |
| `chorais` | **Runtime** | Execution, observability, governance |

**Decision:** Inheritance utilities → `chord` (language semantics, not runtime operations)

### 2. Command Hierarchy
✅ **Extend existing `chord inspect` command** — reuses existing pattern, backward compatible  
❌ **Don't create new `chord scena-heritage` command** — fragments CLI, hard to discover  
✅ **Add optional `chord inheritance` alias** — explicit intent, sugar for frequent users

### 3. Flag Design
- `--origins` — Show origin map (where elements came from)
- `--inheritance` — Show parent chain + merge report
- `--conflicts` — Show inheritance conflicts
- `--traces` — Show InheritanceTrace events
- `--round-trip` — Verify deterministic round-trip stability

**All use existing flags:** `--output {json|yaml|text}`, `--no-color`, `--encoding`

### 4. Output Formats
- **Text (default):** Human-readable tables, colored conflicts, clear hierarchy
- **JSON:** Structured, sorted by key for deterministic diffing
- **YAML:** Alternative structured format

### 5. Assembly Support
- `chord inspect assembly program.chord` — New target (parallel to scena/ir/effective-ir)
- All inheritance flags apply: `--origins`, `--inheritance`, `--conflicts`, `--traces`

### 6. Future Extensibility (Batch K+)
- Same CLI structure extends to persona inspection: `chord inspect persona --origins`
- Governance layer (Batch I/J) can add: `chorais governance inspect --inheritance-audit`
- Lineage can add: `chorais lineage --trace-inheritance`

---

## Responsibility Matrix: Which Utility Goes Where?

| Utility | Layer | CLI | Command | Rationale |
|---|---|---|---|---|
| Scena origin inspection | Language | `chord` | `inspect scena --origins` | Language semantics |
| Scena inheritance chain | Language | `chord` | `inspect scena --inheritance` | Merge resolution is compilation step |
| Scena merge report | Language | `chord` | `inspect scena --inheritance` | IR artifact |
| Scena conflict inspection | Language | `chord` | `inspect scena --conflicts` | Validation during compilation |
| Scena inheritance traces | Language | `chord` | `inspect scena --traces` | InheritanceTrace is IR metadata |
| Scena round-trip check | Language | `chord` | `inspect scena --round-trip` | Language correctness verification |
| **Assembly equivalents** | Language | `chord` | `inspect assembly ...` | Same as scena (assembly is language construct) |
| **Governance compliance (inheritance-aware)** | Runtime | `chorais` | `governance inspect` | *Future Batch I/J* — post-compilation policy checks |
| **Lineage (inheritance-aware)** | Runtime | `chorais` | `lineage` | *Future Batch I/J* — data flow through inherited stages |

---

## Implementation Checklist (H.3.4)

### Phase 1: Core Extensions
- [ ] Extend `chord inspect scena` to accept `--origins`, `--inheritance`, `--conflicts`, `--traces`, `--round-trip`
- [ ] Update `chord/cli_helpers/inspector.py` to generate payloads for each flag
- [ ] Add assembly target: `chord inspect assembly program.chord`
- [ ] Update flag documentation in `chord/cli.py`

### Phase 2: Alias & Convenience
- [ ] Implement `chord inheritance scena|assembly` as wrapper
- [ ] Add `--json`, `--quiet` convenience flags
- [ ] Update help text

### Phase 3: Testing
- [ ] Unit tests for flag parsing and output generation
- [ ] Integration tests for end-to-end flows
- [ ] Golden file tests for determinism

### Phase 4: Documentation
- [ ] Update `chord --help` text
- [ ] User guide: `docs/user/inheritance-diagnostics.md`
- [ ] Architectural docs: `chord/lowering/README.md`

---

## What Changed vs. What Stayed

### ✅ Backward Compatible
- Existing `chord inspect scena` command still works (no changes to default behavior)
- All new flags are optional and additive
- `--output`, `--no-color`, `--encoding` unchanged
- Assembly target is new; doesn't break scena/ir/effective-ir

### ✅ Aligned with Existing Patterns
- Uses `--output` like other chord commands (chorais uses `--output-format` for runtime layer)
- Envelope formatting consistent: `--no-color`, format choices
- Output deterministic: JSON sorted, text formatted consistently
- Consistent with existing `chord inspect`, `chord explain` patterns

### ❌ NOT Creating
- New CLI namespaces that fragment the surface
- Breaking changes to existing commands
- NatosEnvelope wrapping at language layer
- Persona-specific utilities (deferred to Batch K)
- Runtime-layer governance utilities (deferred to Batch I/J)

---

## Example Outputs (Text Format)

### `chord inspect scena program.chord --origins`
```
Scena: MyFlow@1.0 (extends BaseFlow@1.0)

Origins:
  metadata.owner            → fragment:0 (MyFlow@1.0)
  metadata.description      → extends:BaseFlow@1.0
  providers.llm             → extends:BaseFlow@1.0 (type: llm)
  
  Stages (6):
    Start                   → extends:BaseFlow@1.0 [inherited]
    Process                 → fragment:0 (MyFlow@1.0) [override]
    ...
```

### `chord inspect scena program.chord --inheritance`
```
Scena: MyFlow@1.0

Inheritance Chain:
  1. BaseFlow@1.0 (root)
  2. IntermediateFlow@1.0
  3. MyFlow@1.0 (current)

Fragment Merge Order (2 fragments):
  [0] fragment:0 in program.chord line 10-50
  [1] fragment:1 in program.chord line 52-100

Merge Report:
  Total merged: 23 elements
  Overrides: 3
  New elements: 2
  Inherited unchanged: 18
```

### `chord inspect scena program.chord --conflicts`
```
Scena: MyFlow@1.0

Conflicts Detected: 2

[ERROR] SCENA_INHERITANCE_METADATA_TYPE_MISMATCH
  Location: metadata.timeout
  Parent: str "30s" (BaseFlow@1.0)
  Child:  int 30 (MyFlow@1.0)
  
[WARNING] SCENA_INHERITANCE_PROVIDER_CONFLICT
  Location: providers.llm
  Parent: GPTProvider (BaseFlow@1.0)
  Child:  ClaudeProvider (MyFlow@1.0)
```

---

## Deviations from H.3 Brief (Intentional)

### Why This Placement?

The H.3 brief suggested a more generic "inheritance CLI" namespace, but after analyzing the existing CLI:

1. **`chord` is for language operations** — parsing, IR building, diagnostics
2. **`chorais` is for runtime operations** — execution, traces, governance enforcement
3. **Inheritance resolution happens at compile time** — belongs in language layer
4. **No reason to split across two CLIs** — would confuse users and duplicate logic

✅ **Conclusion:** Keep everything in `chord` (language layer), add optional governance surface in `chorais` later (Batch I/J).

### Why Extend `inspect` Instead of Creating New Command?

The brief asked whether to create a separate namespace like `chord inheritance`. Analysis showed:

1. **`chord inspect` already covers language diagnostics** — scena/ir/effective-ir inspection
2. **Adding a separate `chord scena-heritage` command would fragment the CLI** — users wouldn't know to look there
3. **Existing `chord config`, `chord inspect`, `chord explain` pattern is clear** — extend existing, don't create new

✅ **Conclusion:** Extend `chord inspect` with optional flags; add `chord inheritance` alias for users who prefer explicit intent.

---

## Compatibility with Future Batches

### Batch I (Runtime Hydration)
- ✅ CLI structure doesn't change
- ✅ Can add runtime-level inheritance inspection if needed
- ✅ Lineage + inheritance tracing in `chorais lineage`

### Batch J (Concurrency)
- ✅ Same utilities apply to concurrent scenas
- ✅ Inheritance traces show across concurrent paths
- ✅ Conflicts/origins still applicable

### Batch K (Persona Grammar Unification)
- ✅ Extend `chord inspect persona --origins`, `chord inspect persona --inheritance`
- ✅ Same CLI structure, same flags
- ✅ No changes needed to existing scena/assembly commands

---

## Full Specification Document

📄 **Complete specification:** `chord/HITL-3-BATCH-H.3.4-CLI-ANALYSIS.md`

Includes:
- Detailed output format examples (text, JSON, YAML)
- All flag combinations and options
- Exit codes and error handling
- Test coverage requirements
- Architectural rationale
- Implementation roadmap

---

## Ready for Implementation ✅

This analysis is **complete and ready for implementation by the next agent**.

**Next Steps:**
1. Implement Phase 1 (extend `chord inspect` with flags)
2. Implement Phase 2 (`chord inheritance` alias)
3. Add test coverage (Phase 3)
4. Update documentation (Phase 4)

**No further analysis needed.** Proceed with coding.
