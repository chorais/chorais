# HITL-3 H.3.4: Quick Reference Card

## CLI Placement Decision Matrix

### H.3.3 Utilities → CLI Surface Mapping

| # | Utility | Classification | CLI | Command | Flags | Priority |
|---|---|---|---|---|---|---|
| 1 | Scena origin inspection | Language | `chord` | `inspect scena` | `--origins` | H.3.4 ✅ |
| 2 | Scena inheritance chain | Language | `chord` | `inspect scena` | `--inheritance` | H.3.4 ✅ |
| 3 | Scena merge report | Language | `chord` | `inspect scena` | `--inheritance` | H.3.4 ✅ |
| 4 | Scena conflicts | Language | `chord` | `inspect scena` | `--conflicts` | H.3.4 ✅ |
| 5 | Scena traces | Language | `chord` | `inspect scena` | `--traces` | H.3.4 ✅ |
| 6 | Scena round-trip | Language | `chord` | `inspect scena` | `--round-trip` | H.3.4 ✅ |
| 7 | Assembly origins | Language | `chord` | `inspect assembly` | `--origins` | H.3.4 ✅ |
| 8 | Assembly inheritance | Language | `chord` | `inspect assembly` | `--inheritance` | H.3.4 ✅ |
| 9 | Assembly conflicts | Language | `chord` | `inspect assembly` | `--conflicts` | H.3.4 ✅ |
| 10 | Assembly traces | Language | `chord` | `inspect assembly` | `--traces` | H.3.4 ✅ |
| 11 | Assembly round-trip | Language | `chord` | `inspect assembly` | `--round-trip` | H.3.4 ✅ |
| 12 | **Governance compliance** (inheritance-aware) | Runtime | `chorais` | `governance inspect` | TBD | Batch I/J 🔄 |
| 13 | **Lineage** (inheritance-aware) | Runtime | `chorais` | `lineage` | TBD | Batch I/J 🔄 |

---

## Recommended Command Structure

### Option Selected: **Option C (Hybrid) — RECOMMENDED** ✅

```bash
# Primary: Extend chord inspect (backward compatible)
chord inspect scena|assembly program.chord [--origins|--inheritance|--conflicts|--traces|--round-trip] [--output json|yaml|text] [--no-color]

# Secondary: Optional alias
chord inheritance scena|assembly program.chord [--json|--quiet]
```

### Why Option C?

| Aspect | Option A (Extend Inspect) | Option B (New Namespace) | **Option C (Hybrid)** |
|---|---|---|---|
| **Discoverable?** | ✅ Yes (in `inspect --help`) | ❌ No (new namespace) | ✅✅ Yes (both paths) |
| **Backward Compatible?** | ✅ Yes | ✅ Yes | ✅ Yes |
| **Explicit Intent?** | ⚠️ Flags unclear | ✅ Clear | ✅ Both options |
| **Consistency?** | ✅ Existing pattern | ❌ New pattern | ✅ Both patterns |
| **Future Growth?** | ⚠️ Inspect bloats | ✅ Namespace scales | ✅ Both can grow |
| **Cognitive Load?** | ⚠️ Multiple flags confusing | ❌ New namespace to learn | ✅ Choose your UX |

**Decision Rationale:**
- **Reuses existing CLI pattern** (minimal friction)
- **Optional alias for explicit intent** (convenience)
- **Flexible:** Users can use whichever they prefer
- **Backward compatible:** All existing commands unchanged

---

## Implementation Checklist

### Phase 1️⃣: Extend `chord inspect` (CORE)

```markdown
- [ ] File: chord/cli.py
  - [ ] Add flags to inspect_parser: --origins, --inheritance, --conflicts, --traces, --round-trip
  - [ ] Add assembly target to inspect_subparsers
  - [ ] Update args namespace handling

- [ ] File: chord/cli_helpers/inspector.py
  - [ ] Implement: inspect_scena_origins(file_ir, effective_ir)
  - [ ] Implement: inspect_scena_inheritance(file_ir, effective_ir)
  - [ ] Implement: inspect_scena_conflicts(file_ir, effective_ir)
  - [ ] Implement: inspect_scena_traces(file_ir, effective_ir)
  - [ ] Implement: inspect_scena_round_trip(file_ir, effective_ir)
  - [ ] Implement: inspect_assembly_origins(file_ir, effective_ir)
  - [ ] Implement: inspect_assembly_inheritance(file_ir, effective_ir)
  - [ ] Implement: inspect_assembly_conflicts(file_ir, effective_ir)
  - [ ] Implement: inspect_assembly_traces(file_ir, effective_ir)
  - [ ] Implement: inspect_assembly_round_trip(file_ir, effective_ir)

- [ ] File: chord/cli_helpers/output_system.py or formatter
  - [ ] Format origins output (text/json/yaml)
  - [ ] Format inheritance output
  - [ ] Format conflicts output
  - [ ] Format traces output
  - [ ] Format round-trip output
```

### Phase 2️⃣: Add `chord inheritance` Alias (CONVENIENCE)

```markdown
- [ ] File: chord/cli.py
  - [ ] Add inheritance_parser subcommand
  - [ ] Add scena|assembly subcommand
  - [ ] Wire to inspect --inheritance --traces
  - [ ] Add --json, --quiet options

- [ ] File: chord/__main__.py (or main entry)
  - [ ] Route inheritance → inspect calls
```

### Phase 3️⃣: Testing (VALIDATION)

```markdown
- [ ] File: tests/unit/cli/test_chord_inspect_inheritance.py
  - [ ] test_inspect_scena_origins_text()
  - [ ] test_inspect_scena_origins_json()
  - [ ] test_inspect_scena_inheritance_chain()
  - [ ] test_inspect_scena_conflicts_detection()
  - [ ] test_inspect_scena_traces_ordering()
  - [ ] test_inspect_scena_round_trip_pass()
  - [ ] test_inspect_scena_round_trip_fail()
  - [ ] test_inspect_assembly_*() (equivalents)
  - [ ] test_inheritance_shorthand_scena()
  - [ ] test_combined_flags()

- [ ] File: tests/integration/cli/test_inheritance_cli_flow.py
  - [ ] test_golden_file_round_trip_determinism()
  - [ ] test_conflicts_surfaced_in_cli()
  - [ ] test_origins_traced_from_merger_to_cli()

- [ ] Run: `uv run python3 chord/tools/chord_sanity.py tests/`
  - [ ] Verify all 61/61 tests pass
```

### Phase 4️⃣: Documentation (COMMUNICATION)

```markdown
- [ ] File: chord/README.md
  - [ ] Add examples for new flags

- [ ] File: docs/user/inheritance-diagnostics.md (NEW)
  - [ ] User guide with examples
  - [ ] Inheritance concepts
  - [ ] Troubleshooting guide

- [ ] File: chord/lowering/README.md
  - [ ] Architecture explanation
  - [ ] Merge algorithm overview
  - [ ] Origin tracking model

- [ ] File: chord/cli.py help text
  - [ ] Update inspect help with new flags
  - [ ] Add inheritance command help

- [ ] Update: CHANGELOG.md
  - [ ] Note H.3.4 CLI additions
```

---

## Output Format Examples

### Text (Default)

```bash
$ chord inspect scena program.chord --origins

Scena: MyFlow@1.0 (extends BaseFlow@1.0)

Origins:
  metadata.owner            → fragment:0 (MyFlow@1.0)
  metadata.description      → extends:BaseFlow@1.0
  providers.llm             → extends:BaseFlow@1.0 (type: llm)
  providers.vector_db       → fragment:0 (MyFlow@1.0)
  safety                    → fragment:0 (MyFlow@1.0)
  persona                   → extends:BaseFlow@1.0 (PersonaRef)

Stages (6):
  Start                     → extends:BaseFlow@1.0 [inherited]
  Process                   → fragment:0 (MyFlow@1.0) [override]
  Escalate                  → fragment:0 (MyFlow@1.0) [override]
  ...

Transitions (8):
  Start → Process           → fragment:0 (MyFlow@1.0)
  Process → Escalate        → extends:BaseFlow@1.0 [inherited]
  ...
```

### JSON

```json
{
  "scena": {
    "name": "MyFlow",
    "version": "1.0",
    "extends": "BaseFlow@1.0"
  },
  "origins": {
    "metadata.owner": {
      "source": "fragment",
      "fragment_idx": 0,
      "scena": "MyFlow@1.0"
    },
    "metadata.description": {
      "source": "extends",
      "parent": "BaseFlow@1.0"
    },
    "stages.Start": {
      "source": "extends",
      "parent": "BaseFlow@1.0",
      "inherited": true
    },
    "stages.Escalate": {
      "source": "fragment",
      "fragment_idx": 0,
      "override": true,
      "parent_origin": {
        "source": "extends",
        "parent": "BaseFlow@1.0"
      }
    }
  }
}
```

---

## Command Invocation Guide

### Daily Usage Examples

```bash
# "Where did this stage come from?"
$ chord inspect scena program.chord --origins

# "What's the inheritance chain?"
$ chord inspect scena program.chord --inheritance

# "Are there any problems?"
$ chord inspect scena program.chord --conflicts

# "How did it merge?"
$ chord inspect scena program.chord --inheritance --traces

# "Is it deterministic?"
$ chord inspect scena program.chord --round-trip

# "Show me everything"
$ chord inheritance scena program.chord

# "Machine-readable format"
$ chord inspect scena program.chord --origins --output json

# "No colors (for CI/logs)"
$ chord inspect scena program.chord --origins --no-color
```

---

## Backward Compatibility Proof

```
EXISTING                          NEW BEHAVIOR              BREAKING?
────────────────────────────────────────────────────────────────────
chord run program.chord           Unchanged                 ❌ No
chord test program.chord          Unchanged                 ❌ No
chord visualise program.chord     Unchanged                 ❌ No
chord explain program.chord       Unchanged                 ❌ No
chord inspect scena program.chord Unchanged (no flags)      ❌ No
chord inspect ir program.chord    Unchanged                 ❌ No
chord inspect effective-ir        Unchanged                 ❌ No
chord config list                 Unchanged                 ❌ No
chord --help                      New info about flags      ❌ No
chord inspect --help              New flag info             ❌ No
────────────────────────────────────────────────────────────────────
GOLDEN FILES                      All pass unchanged        ❌ No
```

**Result: 100% backward compatible. Zero breaking changes.**

---

## Flag Reference

```
chord inspect scena|assembly program.chord [OPTIONS]

OPTIONS:
  --origins              Show origin map (where elements came from)
  --inheritance          Show parent chain + merge report
  --conflicts            Show inheritance conflicts
  --traces               Show InheritanceTrace events
  --round-trip           Verify deterministic round-trip

  --output {text|json|yaml}  Output format (default: text)
  --no-color             Disable ANSI colors
  --encoding ENCODING    File encoding (default: utf-8)

COMPOSABLE:
  chord inspect scena program.chord --origins --conflicts
  chord inspect scena program.chord --inheritance --traces --output json
```

---

## Exit Codes

```
chord inspect scena --conflicts

  0   No conflicts
  1   Warnings only (non-fatal conflicts)
  2   Errors (fatal conflicts)

chord inspect scena --round-trip

  0   Round-trip deterministic
  1   Round-trip non-deterministic (error details printed)
```

---

## Design Decisions Locked

1. ✅ **Inheritance utilities in `chord` CLI** (language layer)
2. ✅ **Extend `chord inspect` with optional flags** (backward compatible)
3. ✅ **Add `chord inheritance` shorthand alias** (convenience)
4. ✅ **Support both scena and assembly targets** (parallel inspection)
5. ✅ **Defer governance/runtime enhancements to Batch I/J** (layer separation)
6. ✅ **Use existing `--output`, `--no-color`, `--encoding` flags** (consistency)
7. ✅ **Make all output deterministic** (sortable for CI/diffing)

---

## Success Criteria

- [ ] All 61 chord-sanity tests pass (61/61)
- [ ] New CLI flags work correctly (unit tests pass)
- [ ] End-to-end flows work (integration tests pass)
- [ ] Output is deterministic (JSON keys sorted, text formatted consistently)
- [ ] Help text is clear and discoverable
- [ ] Backward compatibility verified (existing tests unchanged)
- [ ] Documentation is complete

---

## Files Created (Analysis)

| File | Size | Purpose |
|---|---|---|
| `chord/HITL-3-BATCH-H.3.4-CLI-ANALYSIS.md` | 31 KB | Full specification (2000+ lines) |
| `HITL-3-H.3.4-CLI-HANDOFF.md` | 9.8 KB | Handoff summary for next agent |
| `HITL-3-H.3.4-CLI-ARCHITECTURE-VISUAL.md` | 13 KB | Visual diagrams and data flow |
| `HITL-3-H.3.4-EXECUTIVE-SUMMARY.md` | 12 KB | This summary document |
| `HITL-3-H.3.4-QUICK-REFERENCE.md` | This file | Quick lookup card |

---

## Status: Ready for Implementation ✅

**Next Agent:** Read `HITL-3-H.3.4-CLI-HANDOFF.md` and start Phase 1 implementation.

**Everything needed is documented.** No further analysis required.

---

**Generated:** 2026-09-18 | HITL-3 Phase H.3.4 | Analysis Complete
