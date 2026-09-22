# H.3.4 CLI Integration — Visual Architecture

## Current State (Pre-H.3.4)

```
chord CLI (Language Layer)
├── run                    (execute source)
├── test                   (validation pipeline)
├── visualise              (Mermaid diagrams)
├── explain                (diagnostics summary)
├── inspect
│   ├── scena              (show structure)
│   ├── ir                 (show IR)
│   └── effective-ir       (show EffectiveIR)
└── config
    ├── list               (show defaults)
    ├── validate
    ├── edit
    └── reset

chorais CLI (Runtime Layer)
├── run                    (execute & save envelope)
├── debug                  (interactive debugger)
├── trace
│   ├── timeline
│   ├── stream
│   ├── inspect
│   └── filter
├── profile
├── governance
│   ├── analyze
│   ├── summary
│   ├── defaults
│   ├── inspect
│   ├── compliance
│   ├── drift
│   ├── slo
│   └── dashboard
├── registry
└── abyss
```

---

## Proposed State (Post-H.3.4)

### Primary Extension: `chord inspect` + New Assembly Target

```
chord CLI (Language Layer)
├── run
├── test
├── visualise
├── explain
├── inspect                                          ← EXTENDED
│   ├── scena
│   │   ├── (default)    scena structure
│   │   ├── --origins    ← NEW: Show origin map
│   │   ├── --inheritance ← NEW: Parent chain + merge
│   │   ├── --conflicts  ← NEW: Conflicts
│   │   ├── --traces     ← NEW: InheritanceTrace events
│   │   ├── --round-trip ← NEW: Determinism check
│   │   └── (combined)   --origins --conflicts --traces
│   │
│   ├── ir                (unchanged)
│   │
│   ├── effective-ir      (unchanged)
│   │
│   └── assembly          ← NEW TARGET
│       ├── (default)     assembly structure
│       ├── --origins
│       ├── --inheritance
│       ├── --conflicts
│       ├── --traces
│       ├── --round-trip
│       └── (combined)    flags as above
│
├── inheritance           ← NEW ALIAS (optional)
│   ├── scena             shorthand: all diagnostics
│   ├── assembly          shorthand: all diagnostics
│   └── --json|--quiet    options
│
└── config               (unchanged)
```

### Runtime Layer: Optional Future Enhancements (Batch I/J)

```
chorais CLI (Runtime Layer)
├── ...existing commands...
│
├── governance
│   ├── ...existing commands...
│   └── inspect
│       └── --inheritance-audit    ← FUTURE (Batch I/J)
│
└── lineage
    └── --trace-inheritance        ← FUTURE (Batch I/J)
```

---

## Command Invocation Examples

### Language Layer (`chord`) — H.3.4 Utilities

```bash
# ============= ORIGIN INSPECTION =============
$ chord inspect scena program.chord --origins
$ chord inspect assembly program.chord --origins

# ============= INHERITANCE CHAIN =============
$ chord inspect scena program.chord --inheritance
$ chord inspect assembly program.chord --inheritance

# ============= CONFLICT DETECTION =============
$ chord inspect scena program.chord --conflicts
$ chord inspect assembly program.chord --conflicts

# ============= INHERITANCE TRACES =============
$ chord inspect scena program.chord --traces
$ chord inspect assembly program.chord --traces

# ============= ROUND-TRIP DETERMINISM =============
$ chord inspect scena program.chord --round-trip
$ chord inspect assembly program.chord --round-trip

# ============= COMBINED INSPECTION =============
$ chord inspect scena program.chord --origins --conflicts --traces
$ chord inspect scena program.chord --inheritance --output json

# ============= OUTPUT FORMATS =============
$ chord inspect scena program.chord --origins --output json
$ chord inspect scena program.chord --origins --output yaml
$ chord inspect scena program.chord --origins --output text  # default

# ============= FLAGS =============
$ chord inspect scena program.chord --origins --no-color
$ chord inspect scena program.chord --origins --encoding utf-8

# ============= SHORTHAND ALIAS =============
$ chord inheritance scena program.chord              # All diagnostics
$ chord inheritance assembly program.chord          # All diagnostics
$ chord inheritance scena program.chord --json      # Machine-readable
$ chord inheritance scena program.chord --quiet     # Conflicts only
```

### Runtime Layer (`chorais`) — Existing Patterns (Unchanged)

```bash
# These remain unchanged in H.3.4
$ chorais run program.chord --envelope-out /tmp/env.json
$ chorais debug program.chord --cmd "step-to-error"
$ chorais trace timeline --envelope-file /tmp/env.json
$ chorais governance analyze
$ chorais registry inspect
```

---

## Data Flow: Inheritance Info Through Pipeline

```
Source .chord File
         ↓
   [Parser]
         ↓
AST (with extends field)
         ↓
   [IRBuilder]
         ↓
ScenaIR (with extends field)
         ↓
   [ScenaMerger] ← Merge fragments, resolve inheritance
         ↓
ScenaIR (merged, with origins + conflicts + traces)
         ↓
   [EffectiveIRBuilder]
         ↓
ScenaEffectiveIR (with extends, origins, conflicts, inheritance_traces)
         ↓
   [Expansion Passes]
         ↓
ExecutableScena
         ↓
         ┌─────────────────────┬──────────────────┐
         ↓                     ↓                  ↓
    [CLI] ← ← ←        [Runtime] ← ←        [Governance] ← ←
   chord inspect    chorais run        chorais governance
  --origins                           (future Batch I/J)
  --inheritance
  --conflicts
  --traces
  --round-trip
```

### CLI Accesses (Arrows Show Data Access)

```
chord inspect scena --origins
  └─ reads: ScenaEffectiveIR.origins
  └─ reads: StageEffectiveIR.origin
  └─ reads: TransitionEffectiveIR.origin

chord inspect scena --inheritance
  └─ reads: ScenaEffectiveIR.extends
  └─ reads: ScenaEffectiveIR.parent_chain
  └─ reads: ScenaEffectiveIR.fragment_order
  └─ reads: ScenaEffectiveIR.merge_report

chord inspect scena --conflicts
  └─ reads: ScenaEffectiveIR.conflicts[]

chord inspect scena --traces
  └─ reads: ScenaEffectiveIR.inheritance_traces[]

chord inspect scena --round-trip
  └─ executes: chord → IR → EffectiveIR → chord
  └─ compares: original vs. reconstructed
```

---

## Flag Combinations (Legal & Sensible)

```
✅ SENSIBLE COMBINATIONS:
  --origins --conflicts
  --inheritance --traces
  --origins --inheritance --conflicts --traces  (all)
  --round-trip --output json
  
❌ REDUNDANT (but allowed):
  --origins --origins  (same flag twice)
  --inheritance --inheritance
  
ℹ️ SPECIAL:
  --round-trip  (runs full pipeline; other flags may be ignored)
  chord inheritance scena  (alias for --inheritance --traces)
```

---

## Output Format Examples

### Text (Default)

```
Scena: MyFlow@1.0 (extends BaseFlow@1.0)

Origins:
  metadata.owner            → fragment:0 (MyFlow@1.0)
  providers.llm             → extends:BaseFlow@1.0
  stages.Start              → extends:BaseFlow@1.0 [inherited]
  stages.Escalate           → fragment:0 (MyFlow@1.0) [override]

Inheritance Chain:
  1. BaseFlow@1.0 (root)
  2. MyFlow@1.0 (current)

Conflicts:
  [ERROR] SCENA_INHERITANCE_METADATA_TYPE_MISMATCH
    metadata.timeout: str vs int

Round-Trip: PASS ✓
```

### JSON

```json
{
  "scena": "MyFlow@1.0",
  "extends": "BaseFlow@1.0",
  "origins": {
    "metadata.owner": {"source": "fragment", "fragment_idx": 0},
    "providers.llm": {"source": "extends", "parent": "BaseFlow@1.0"}
  },
  "inheritance_chain": ["BaseFlow@1.0", "MyFlow@1.0"],
  "conflicts": [
    {
      "error_type": "SCENA_INHERITANCE_METADATA_TYPE_MISMATCH",
      "location": "metadata.timeout",
      "parent_type": "str",
      "child_type": "int"
    }
  ],
  "round_trip_status": "pass"
}
```

---

## Responsibility Map: Which Tool for Which Question

```
USER QUESTION                           → TOOL
────────────────────────────────────────────────────────────────
"Where did this metadata come from?"    → chord inspect scena --origins
"What's the full inheritance chain?"    → chord inspect scena --inheritance
"Are there any conflicts?"              → chord inspect scena --conflicts
"How did MyFlow inherit from BaseFlow?" → chord inspect scena --traces
"Is this deterministic?"                → chord inspect scena --round-trip
"Show me everything about inheritance"  → chord inheritance scena
"What policies apply to this?"          → chorais governance inspect (future)
"Show data flow through stages"         → chorais lineage (future)
```

---

## Implementation Phases

### Phase 1: Extend `chord inspect` (Core)
```
File Changes:
  chord/cli.py
    ├── Add flags to inspect_parser
    └── Handle new flags in main()

  chord/cli_helpers/inspector.py
    ├── Add: inspect_scena_origins()
    ├── Add: inspect_scena_inheritance()
    ├── Add: inspect_scena_conflicts()
    ├── Add: inspect_scena_traces()
    ├── Add: inspect_scena_round_trip()
    └── Add: inspect_assembly_*() equivalents
```

### Phase 2: Add `chord inheritance` Alias
```
File Changes:
  chord/cli.py
    ├── Add inheritance_parser subcommand
    └── Wire to inspect --inheritance --traces
```

### Phase 3: Testing
```
Files:
  tests/unit/cli/test_chord_inspect_inheritance.py
  tests/integration/cli/test_inheritance_cli_flow.py
```

### Phase 4: Documentation
```
Files:
  chord/README.md (update examples)
  docs/user/inheritance-diagnostics.md (new user guide)
  chord/lowering/README.md (architectural docs)
```

---

## Backward Compatibility Proof

| Existing Command | Behavior | Impact |
|---|---|---|
| `chord run program.chord` | Unchanged | ✅ Works |
| `chord test program.chord` | Unchanged | ✅ Works |
| `chord visualise program.chord` | Unchanged | ✅ Works |
| `chord explain program.chord` | Unchanged | ✅ Works |
| `chord inspect scena program.chord` | Unchanged (no flags) | ✅ Works |
| `chord inspect ir program.chord` | Unchanged | ✅ Works |
| `chord inspect effective-ir program.chord` | Unchanged | ✅ Works |
| `chord config list` | Unchanged | ✅ Works |

**Result:** Golden files will pass unchanged.

---

## Final Architecture: H.3.4 Integration Complete

```
                    CHORD DSL
                        ↓
            ┌───────────────────────┐
            │   Parser (H.3.0)      │
            │   AST with extends    │
            └───────────────────────┘
                        ↓
            ┌───────────────────────┐
            │   IRBuilder           │
            │   ScenaIR (fragments) │
            └───────────────────────┘
                        ↓
            ┌───────────────────────┐
            │ ScenaMerger (H.3.1)   │ ← Merge, resolve inheritance
            │ Track origins         │
            └───────────────────────┘
                        ↓
            ┌───────────────────────┐
            │ EffectiveIRBuilder    │ ← Populate extends, origins,
            │ (H.3.2)               │   conflicts, traces
            └───────────────────────┘
                        ↓
            ┌───────────────────────┐
            │ Expansion Passes      │ ← Stage-level inheritance
            └───────────────────────┘
                        ↓
            ┌───────────────────────┐
            │ ExecutableScena       │
            └───────────────────────┘
                        ↓
         ┌──────────────┴──────────────┐
         ↓                             ↓
    CHORD CLI                    CHORAIS CLI
    (Language Layer)             (Runtime Layer)
         ↓                             ↓
   inspect                        governance
   --origins        (future)      --inheritance-audit
   --inheritance                  (Batch I/J)
   --conflicts
   --traces
   --round-trip
```

---

Document: H.3.4 CLI Integration Visual Architecture
Generated: 2026-09-18 | HITL-3 Mode
