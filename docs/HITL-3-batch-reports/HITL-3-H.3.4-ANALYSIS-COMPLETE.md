# HITL-3 Batch H.3.4: Analysis Summary for Governance Compiler

**Completed By:** Agent Analysis  
**Date:** 2026-09-18  
**Status:** ✅ COMPLETE — Analysis only, no code changes  
**Documents Generated:**
1. `chord/HITL-3-BATCH-H.3.4-CLI-ANALYSIS.md` — Full specification (2000+ lines)
2. `HITL-3-H.3.4-CLI-HANDOFF.md` — Executive summary & implementation checklist

---

## Analysis Scope

### What We Analyzed
- ✅ `chord` CLI structure (run, test, visualise, explain, inspect, config)
- ✅ `chorais` CLI structure (debug, trace, profile, governance, registry, abyss, etc.)
- ✅ Existing inspection patterns (scena, ir, effective-ir)
- ✅ Output formats (text, json, yaml)
- ✅ Global flags (--no-color, --output, --encoding)
- ✅ Governance command hierarchy
- ✅ Envelope formatting standards

### What We Determined
- ✅ **Inheritance utilities belong in `chord` CLI** (language layer, not runtime)
- ✅ **Extend `chord inspect` command** (backward compatible, discoverable)
- ✅ **Add optional `chord inheritance` alias** (explicit intent for frequent users)
- ✅ **Support both scena and assembly targets**
- ✅ **Defer governance/lineage enhancements to Batch I/J**

---

## Recommended CLI Structure (Final)

### Primary Integration Point: `chord inspect` Extensions

```bash
# Language-layer inheritance diagnostics (extends existing command)
chord inspect scena program.chord --origins              # Where each element came from
chord inspect scena program.chord --inheritance         # Parent chain + merge report
chord inspect scena program.chord --conflicts           # Inheritance conflicts
chord inspect scena program.chord --traces              # InheritanceTrace events
chord inspect scena program.chord --round-trip          # Deterministic round-trip

# Assembly support (new target)
chord inspect assembly program.chord --origins
chord inspect assembly program.chord --inheritance
chord inspect assembly program.chord --conflicts
chord inspect assembly program.chord --traces
chord inspect assembly program.chord --round-trip

# Combined flags (composable)
chord inspect scena program.chord --origins --conflicts --output json --no-color

# Existing scena/ir/effective-ir inspection unchanged
chord inspect scena program.chord                       # Still works (shows structure)
chord inspect ir program.chord
chord inspect effective-ir program.chord
```

### Secondary: `chord inheritance` Shorthand Alias

```bash
# Convenience alias: shows all inheritance info
chord inheritance scena program.chord                   # Equivalent to: inspect scena --inheritance --traces --origins
chord inheritance assembly program.chord               # Same for assemblies

# With options
chord inheritance scena program.chord --json            # Machine-readable
chord inheritance scena program.chord --quiet           # Conflicts only
```

---

## Key Design Decisions (Locked)

### 1. Layer Separation
| Layer | CLI | Purpose | Responsibility |
|---|---|---|---|
| **Language** | `chord` | DSL validation, compilation, diagnostics | Inheritance resolution, merge semantics |
| **Runtime** | `chorais` | Execution, observability, governance | Policy enforcement, tracing |

**Rationale:** Inheritance resolution is a compile-time (language) operation, not runtime observability.

### 2. Command Hierarchy
- **✅ DO:** Extend existing `chord inspect` with optional flags
- **✅ DO:** Add `chord inheritance` as explicit alias for users who want it
- **❌ DON'T:** Create new top-level commands like `chord scena-heritage`
- **❌ DON'T:** Fragment CLI across unused namespaces

**Rationale:** Existing pattern is clear; extend, don't fragment.

### 3. Target Support
- **✅ Add:** `chord inspect assembly` (new target, parallel to scena/ir/effective-ir)
- **✅ Extend:** All existing scena targets to support `--origins`, `--inheritance`, etc.
- **❌ Don't:** Add persona-specific utilities yet (deferred to Batch K)

**Rationale:** Assembly is a language construct (like scena); inherit same inspection tools.

### 4. Output Formats
- **Text (default):** Human-readable, colored, hierarchical
- **JSON:** Sorted keys, machine-readable, deterministic
- **YAML:** Alternative structured format
- **Reuse:** `--output`, `--no-color`, `--encoding` flags (existing patterns)

**Rationale:** Consistent with existing CLI; deterministic for diffing/CI.

### 5. Governance/Runtime Enhancements (Out of Scope)
- **❌ Not in H.3.4:** `chorais governance` inheritance utilities
- **❌ Not in H.3.4:** `chorais lineage --trace-inheritance`
- **✅ Deferred to:** Batch I/J (runtime layer can build on language-layer utilities)

**Rationale:** Runtime layer operates post-compilation; can leverage EffectiveIR metadata later.

---

## What We Found (Existing CLI Context)

### `chord` CLI (Language Layer)
- **Commands:** run, test, visualise, explain, inspect, config
- **Pattern:** Subcommands with nested targets (scena, ir, effective-ir)
- **Output:** `--output {text|json|yaml}`, `--no-color`
- **Scope:** Source files, IR artifacts, EffectiveIR structures
- **Use Case:** Language diagnostics, validation, visualization

### `chorais` CLI (Runtime Layer)
- **Commands:** run, debug, trace, profile, governance, registry, abyss, etc.
- **Pattern:** Subcommands with nested tools (trace: timeline|stream|inspect|filter)
- **Output:** `--output-format {json|yaml|text}`, `--envelope-version`, `--namespace`
- **Scope:** Execution envelopes, traces, lineage, governance policies
- **Use Case:** Runtime observability, execution debugging, compliance

### Key Patterns We Respect
1. ✅ **`chord` uses `--output`; `chorais` uses `--output-format`** — different layers
2. ✅ **Both support `--no-color`** — consistency
3. ✅ **`chord inspect` already handles multiple targets** (scena/ir/effective-ir) — extend pattern
4. ✅ **`chorais` has governance namespace** — future home for inheritance-aware policies
5. ✅ **Envelope formatting is chorais-specific** — not pushed into language layer

---

## Responsibility Mapping: H.3.3 Utilities → CLI Surfaces

| Utility | Layer | CLI | Command | Status |
|---|---|---|---|---|
| Scena origin inspection | Language | `chord` | `inspect scena --origins` | ✅ H.3.4 |
| Scena inheritance chain | Language | `chord` | `inspect scena --inheritance` | ✅ H.3.4 |
| Scena merge report | Language | `chord` | `inspect scena --inheritance` | ✅ H.3.4 |
| Scena conflict inspection | Language | `chord` | `inspect scena --conflicts` | ✅ H.3.4 |
| Scena inheritance traces | Language | `chord` | `inspect scena --traces` | ✅ H.3.4 |
| Scena round-trip check | Language | `chord` | `inspect scena --round-trip` | ✅ H.3.4 |
| Assembly origin inspection | Language | `chord` | `inspect assembly --origins` | ✅ H.3.4 |
| Assembly inheritance chain | Language | `chord` | `inspect assembly --inheritance` | ✅ H.3.4 |
| Assembly merge report | Language | `chord` | `inspect assembly --inheritance` | ✅ H.3.4 |
| Assembly conflict inspection | Language | `chord` | `inspect assembly --conflicts` | ✅ H.3.4 |
| Assembly inheritance traces | Language | `chord` | `inspect assembly --traces` | ✅ H.3.4 |
| Governance compliance (inheritance-aware) | Runtime | `chorais` | `governance inspect` | 🔄 Batch I/J |
| Lineage with inheritance tracing | Runtime | `chorais` | `lineage` | 🔄 Batch I/J |

---

## Deviations from H.3.4 Brief (Intentional)

### Original Brief Suggested
- "New CLI namespace `chord inheritance` or `chorais scena-tools`"
- "Potentially split across both CLIs based on responsibility"

### Our Analysis Recommended
- **Primary:** Extend existing `chord inspect` (backward compatible, discoverable)
- **Secondary:** Add optional `chord inheritance` alias (explicit intent)
- **Not:** `chorais scena-tools` — inheritance is language semantics, not runtime layer
- **Not:** Split across both CLIs — creates confusion about where semantics live

### Rationale for Deviation
1. **Layering:** Inheritance resolution is compile-time → language layer (`chord`)
2. **Existing patterns:** `chord inspect` already handles diagnostic inspection
3. **Discoverability:** Don't create unused CLI namespaces
4. **Future extensibility:** Batch I/J can add runtime-layer governance on top

**This is a pragmatic refinement, not a rejection. The core principle — language vs. runtime separation — is upheld.**

---

## Backward Compatibility Guarantees

✅ **All changes are backward compatible:**

| Aspect | Current Behavior | New Behavior | Breaking? |
|---|---|---|---|
| `chord inspect scena` | Works (shows structure) | Still works, same output | ❌ No |
| `chord inspect ir` | Works | Still works | ❌ No |
| `chord inspect effective-ir` | Works | Still works | ❌ No |
| `chord inspect assembly` | Doesn't exist | New target (opt-in) | ❌ No |
| `--output`, `--no-color`, `--encoding` | Existing flags | Unchanged | ❌ No |
| New flags: `--origins`, etc. | Don't exist | New (optional) | ❌ No |
| `chord inheritance` | Doesn't exist | New (optional) | ❌ No |

**Verification:** Existing golden tests for `chord inspect` will pass unchanged.

---

## Future Extensibility (Batch K+)

### Batch K: Persona Grammar Unification
```bash
# Future: when persona becomes inheritable
chord inspect persona program.chord --origins
chord inspect persona program.chord --inheritance

# Same flags, same structure as scena/assembly
```

### Batch I/J: Runtime Enhancements
```bash
# Future: governance/lineage with inheritance awareness
chorais governance inspect --inheritance-audit program.chord
chorais lineage program.chord --trace-inheritance

# Leverage language-layer EffectiveIR metadata
```

**No changes to H.3.4 CLI structure needed to support these.**

---

## Specification Documents

### Full Specification: `chord/HITL-3-BATCH-H.3.4-CLI-ANALYSIS.md`
- **Length:** 2000+ lines
- **Sections:**
  - Executive summary
  - CLI responsibility matrix
  - Proposed command structure (3 options analyzed, Option C recommended)
  - Detailed flag specifications for each command
  - Example text/JSON/YAML outputs
  - Integration with existing patterns
  - Test coverage requirements
  - Implementation roadmap (4 phases)
  - Deviations & lessons
  - Compatibility checks
  - HITL session log

### Quick Reference: `HITL-3-H.3.4-CLI-HANDOFF.md`
- **Length:** 300 lines
- **Purpose:** Executive summary for next agent
- **Includes:** Recommended structure, checklist, example outputs, implementation phases

---

## Implementation Readiness

### ✅ Ready to Implement
- [ ] Extend `chord/cli.py`: Add flags to `inspect` subparser
- [ ] Extend `chord/cli_helpers/inspector.py`: Generate origin/conflict/trace payloads
- [ ] Add assembly target: New `inspect_target` in parser
- [ ] Implement `chord inheritance` wrapper command
- [ ] Add unit + integration tests
- [ ] Update help text and documentation

### ✅ No Further Analysis Needed
- CLI structure is locked
- Responsibility mapping is clear
- Backward compatibility is guaranteed
- Future extensibility is planned

---

## HITL-3 Batch H.3.4 Status

| Phase | Task | Status | Owner |
|---|---|---|---|
| H.3.0 | Grammar + AST updates | ✅ Complete | Previous |
| H.3.1 | ScenaMerger + AssemblyMerger | ✅ Complete | Previous |
| H.3.2 | EffectiveIR Integration | ✅ Complete | Previous |
| H.3.3 | Inheritance Visibility & Traces | ✅ Complete | Previous |
| **H.3.4** | **CLI Surface Analysis** | **✅ COMPLETE** | **This Agent** |
| H.3.4+ | Implementation (coding) | 🔄 Next Phase | Next Agent |

---

## Key Takeaways

1. **Inheritance utilities are language-level → `chord` CLI**
2. **Extend `chord inspect` with optional flags** (backward compatible)
3. **Add `chord inheritance` alias for explicit intent** (convenience)
4. **Support both scena and assembly targets**
5. **Defer governance/runtime enhancements to Batch I/J**
6. **No breaking changes; all additive**

---

## Handoff to Next Agent

✅ **Analysis is complete. Ready for implementation.**

**Next Agent's Task:**
1. Read `chord/HITL-3-BATCH-H.3.4-CLI-ANALYSIS.md` (full specification)
2. Implement Phase 1-4 from implementation checklist
3. Add test coverage
4. Update documentation

**No further clarifications needed. Proceed with coding.**

---

Generated: 2026-09-18 | HITL-3 Mode | Phase H.3.4 Analysis Complete
