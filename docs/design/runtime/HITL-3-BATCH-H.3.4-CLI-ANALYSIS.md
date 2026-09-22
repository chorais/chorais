# HITL-3 Batch H.3.4: CLI Surface Analysis
## Inheritance Diagnostics & Utilities Placement

**Date:** 2026-09-18  
**Phase:** H.3.4 (Pre-Implementation Analysis)  
**Status:** ANALYSIS ONLY — No code changes at this stage

---

## Executive Summary

We have two distinct CLI surfaces with complementary responsibilities:

| CLI | Responsibility | Scope | Key Commands |
|-----|---|---|---|
| **`chord`** | Language-level validation, inspection, visualization | Source-to-IR-to-EffectiveIR | `run`, `test`, `visualise`, `explain`, `inspect`, `config` |
| **`chorais`** | Runtime-level observability, execution, governance | Execution envelopes, traces, lineage, compliance | `run`, `debug`, `trace`, `profile`, `governance`, `registry` |

**H.3.3 Inheritance Utilities** are language-level semantics (scena/assembly merge, extends resolution, origin tracking), so they belong **primarily in `chord`** with a complementary **governance inspection surface in `chorais`**.

---

## 1. CLI RESPONSIBILITY MATRIX

### 1.1 `chord` CLI — Language Layer
**Purpose:** Chord DSL compilation, validation, and inspection  
**Operates on:** Source files (.chord), IR artifacts, EffectiveIR structures  
**Ownership:** Language semantics, defaults, configuration

**Current Commands:**
- `run` — Execute source through unified pipeline, produce canonical JSON
- `test` — Validation pipeline with golden file comparison
- `visualise` — Generate Mermaid diagrams from artifacts
- `explain` — Show stage-by-stage diagnostics
- `inspect scena|ir|effective-ir` — Detailed artifact inspection
- `config list|validate|edit|reset` — Manage defaults and configuration

**Output Format Support:** `--output {text|json|yaml}`, `--no-color`, `CHORAIS_OUTPUT_FORMAT` env var

---

### 1.2 `chorais` CLI — Runtime Layer
**Purpose:** Execution orchestration, observability, governance, storage  
**Operates on:** Runtime envelopes, execution traces, lineage, compliance policies  
**Ownership:** Runtime behavior, execution inspection, governance audits

**Current Commands:**
- `run` — Execute source and save execution envelope
- `debug` — Interactive debugger for execution traces
- `trace {timeline|stream|inspect|filter}` — Execution trace analysis
- `profile` / `distributed` / `replay` / `determinism` / `lineage` — Observability tools
- `validate` — Chord file runtime compatibility
- `abyss {store|get|list}` — Versioned storage operations
- `registry {inspect|query|dependencies|check-consistency}` — Registry state
- `governance {analyze|summary|defaults|inspect|compliance|drift|slo|dashboard}` — Governance audits
- `workspace-*` — Workspace asset discovery and management

**Output Format Support:** `--output-format {json|yaml|text}`, `--no-color`, `--envelope-version {1|2}`, `--namespace`

---

## 2. H.3.3 INHERITANCE UTILITIES — RESPONSIBILITY ANALYSIS

### Utilities to Integrate:

1. **Scena Inheritance Inspection** — Where did this stage come from? Who defined it?
2. **Scena Origin Inspection** — Full origin trace for merged elements
3. **Scena Merge Report** — Parent chain, fragment order, overrides
4. **Scena Conflict Inspection** — Type mismatches, unknown parents, cycles
5. **Scena Inheritance Traces** — Deterministic inheritance edge events
6. **Scena Round-Trip Determinism** — Verify chord → IR → EffectiveIR → chord stability
7. **Assembly Inheritance Inspection** — (Same as scena, for assemblies)
8. **Assembly Origin Inspection**
9. **Assembly Merge Report**
10. **Assembly Conflict Inspection**
11. **Assembly Inheritance Traces**

### Classification by Layer:

| Utility | Layer | CLI Home | Rationale |
|---|---|---|---|
| Scena inheritance inspection | Language | `chord` | Expose inherited vs. defined stages in source |
| Scena origin inspection | Language | `chord` | Language semantics — where elements came from |
| Scena merge report | Language | `chord` | Language compilation pipeline artifact |
| Scena conflict inspection | Language | `chord` | Language-level validation errors |
| Scena inheritance traces | Language | `chord` | Language IR artifacts (InheritanceTrace) |
| Scena round-trip determinism | Language | `chord` | Language correctness verification |
| **Same for Assembly** | Language | `chord` | Assembly is language construct |
| **Governance compliance** (inheritance-aware) | Runtime | `chorais` | Policy enforcement on merged/inherited scenas |
| **Lineage tracing** (inheritance-aware) | Runtime | `chorais` | Data flow through inherited stages |

**Conclusion:** H.3.3 utilities are **language layer** → **`chord` CLI** primary home, with optional **governance/lineage surface in `chorais`** for post-execution inspection.

---

## 3. PROPOSED CLI COMMAND STRUCTURE

### 3.1 Option A: Extend `chord inspect`

**Most Consistent with Existing Design**

```bash
# Current structure
chord inspect scena program.chord
chord inspect ir program.chord
chord inspect effective-ir program.chord

# Proposed H.3.3 extensions
chord inspect scena program.chord --origins        # Show where each element came from
chord inspect scena program.chord --inheritance   # Show parent chain + merge report
chord inspect scena program.chord --conflicts     # Show inheritance conflicts
chord inspect scena program.chord --traces        # Show InheritanceTrace events
chord inspect scena program.chord --round-trip    # Verify deterministic round-trip

# Assembly equivalents
chord inspect assembly program.chord --origins
chord inspect assembly program.chord --inheritance
```

**Advantages:**
- Reuses existing `chord inspect` subcommand hierarchy
- Consistent flag naming with existing infrastructure (`--output`, `--encoding`)
- Minimal CLI surface expansion
- Gradual augmentation of existing commands

**Disadvantages:**
- Multiple flags can be confusing; unclear precedence when combined
- Inspection targets expand (currently just scena/ir/effective-ir)

---

### 3.2 Option B: New Nested `chord inheritance` Namespace

**More Explicit Separation**

```bash
# New inheritance namespace
chord inheritance scena program.chord               # Alias for: show origin + merge report
chord inheritance scena program.chord --origins    # Origin inspection only
chord inheritance scena program.chord --merge      # Merge report only
chord inheritance scena program.chord --conflicts  # Conflict inspection
chord inheritance scena program.chord --traces     # Inheritance traces
chord inheritance scena program.chord --round-trip # Deterministic round-trip

# Assembly equivalents
chord inheritance assembly program.chord
```

**Advantages:**
- Explicit namespace for inheritance-focused operations
- Clear intent: "I want to inspect inheritance semantics"
- Can grow independently (e.g., future persona inheritance in Batch K)
- Aligns with `chord config` and other nested commands

**Disadvantages:**
- New namespace — slightly more discovery friction
- Duplication with `chord inspect` (both can show origins)

---

### 3.3 Option C: Hybrid — Extend `inspect` + Add `inheritance` Alias

**Best Compromise**

```bash
# Primary: extend chord inspect (discoverable)
chord inspect scena program.chord --origins
chord inspect scena program.chord --inheritance

# Secondary: add chord inheritance alias (explicit intent)
chord inheritance scena program.chord              # Shorthand: show all inheritance info
chord inheritance scena program.chord --origins    # Just origins
chord inheritance scena program.chord --merge      # Just merge report
```

**Advantages:**
- Backward compatible with existing `chord inspect`
- Explicit `chord inheritance` for users who know what they want
- Discoverable: `chord inspect --help` shows new flags
- Clear: `chord inheritance` is unambiguous intent

**Disadvantages:**
- Two paths to same data (minor UX confusion)
- Slightly more code to maintain

---

## 4. RECOMMENDED COMMAND STRUCTURE (Option C Hybrid)

### 4.1 Primary: Extended `chord inspect` (Backward Compatible)

```bash
# For scenas
chord inspect scena program.chord                           # Default: show structure
chord inspect scena program.chord --origins                 # Show origin map
chord inspect scena program.chord --inheritance             # Show parent chain + merge report
chord inspect scena program.chord --conflicts               # Show inheritance conflicts
chord inspect scena program.chord --traces                  # Show InheritanceTrace events
chord inspect scena program.chord --round-trip              # Verify round-trip stability

# Composable flags (can be combined)
chord inspect scena program.chord --origins --conflicts     # Origins + conflicts
chord inspect scena program.chord --inheritance --traces    # Full inheritance audit

# For IR/EffectiveIR (extend existing)
chord inspect ir program.chord
chord inspect effective-ir program.chord

# For assemblies (new target)
chord inspect assembly program.chord
chord inspect assembly program.chord --origins
chord inspect assembly program.chord --inheritance
```

**Shared Flags Across All Targets:**
```
--origins               Show origin map (where each element came from)
--inheritance          Show parent chain + merge report + conflicts
--conflicts            Show inheritance conflicts only
--traces               Show InheritanceTrace events
--round-trip           Verify chord → IR → EffectiveIR → chord stability

Global flags (already supported):
--output {text|json|yaml}   Output format
--no-color                  Disable colors
--encoding                  File encoding (default: utf-8)
```

### 4.2 Secondary: `chord inheritance` (Explicit Intent)

```bash
# Shorthand for "show all inheritance diagnostics"
chord inheritance scena program.chord              # Equivalent to: inspect scena --inheritance --traces
chord inheritance assembly program.chord          # Same for assemblies

# With options
chord inheritance scena program.chord --json       # Machine-readable output
chord inheritance scena program.chord --quiet      # Minimal output (conflicts only)

# This is sugar; implemented as wrapper around `inspect --inheritance --traces --output json`
```

---

## 5. INTEGRATION WITH EXISTING CLI PATTERNS

### 5.1 Envelope Formatting Consistency

**Current Pattern (chorais):**
```bash
chorais governance analyze --output-format json --no-color
chorais trace timeline --format json --error --domain my_domain
```

**For chord (simpler, language-level):**
```bash
chord inspect scena program.chord --output json --no-color
```

**Alignment:**
- `chord` uses `--output` (simpler, language-level tool)
- `chorais` uses `--output-format` (runtime tool with more complex envelope wrapping)
- Both support `--no-color` and format choices `{json|yaml|text}`
- **Decision:** Keep `chord` as `--output` (existing pattern); don't change to match chorais

### 5.2 Default Output Format

**Current behavior:**
- `chord` → `text` (human-readable)
- `chorais` → `json` (machine-readable, for runtime operations)

**For inheritance utilities:**
- `chord inspect scena --origins` → `text` (default, human-readable table)
- `chord inspect scena --origins --output json` → JSON (structured)
- Consistent with existing `chord explain`, `chord inspect` behavior

### 5.3 Color & Formatting

**Current support:**
- Both CLIs have `--no-color` flag
- Both respect `CHORAIS_OUTPUT_FORMAT` environment variable (inherited from chord bootstrap)

**For inheritance utilities:**
- Use same color/formatting infrastructure as existing `chord inspect`
- Origin paths highlighted in color (e.g., inherited elements in yellow, local in green)
- Conflicts in red

---

## 6. DETAILED COMMAND SPECIFICATIONS

### 6.1 `chord inspect scena --origins`

**Purpose:** Show where each element in a scena came from

**Usage:**
```bash
chord inspect scena program.chord --origins
```

**Text Output (Default):**
```
Scena: MyFlow@1.0 (extends BaseFlow@1.0)

Origins:
  metadata.owner            → fragment:0 (MyFlow@1.0)
  metadata.description      → extends:BaseFlow@1.0
  providers.llm             → extends:BaseFlow@1.0 (type: llm)
  providers.vector_db       → fragment:0 (MyFlow@1.0)
  safety                    → fragment:0 (MyFlow@1.0)
  persona                   → extends:BaseFlow@1.0 (PersonaRef)
  
Stages (6):
  Start                     → fragment:0 (MyFlow@1.0) [inherited]
  Process                   → extends:BaseFlow@1.0 [inherited]
  Escalate                  → fragment:0 (MyFlow@1.0) [override]
  ...

Transitions (8):
  Start → Process           → fragment:0 (MyFlow@1.0)
  Process → Escalate        → extends:BaseFlow@1.0 [inherited]
  ...
```

**JSON Output (`--output json`):**
```json
{
  "scena": {
    "name": "MyFlow",
    "version": "1.0",
    "extends": "BaseFlow@1.0"
  },
  "origins": {
    "metadata.owner": {"source": "fragment", "fragment_idx": 0, "scena": "MyFlow@1.0"},
    "metadata.description": {"source": "extends", "parent": "BaseFlow@1.0"},
    "providers.llm": {"source": "extends", "parent": "BaseFlow@1.0", "type": "llm"},
    "stages.Start": {"source": "fragment", "fragment_idx": 0, "inherited": true},
    "stages.Escalate": {"source": "fragment", "fragment_idx": 0, "override": true, "parent_origin": {"source": "extends", "parent": "BaseFlow@1.0"}},
    "transitions.Start->Process": {"source": "fragment", "fragment_idx": 0}
  }
}
```

**Flags:**
- `--output {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI colors
- `--encoding utf-8` — File encoding

---

### 6.2 `chord inspect scena --inheritance`

**Purpose:** Show parent chain, fragment merge order, and override map

**Usage:**
```bash
chord inspect scena program.chord --inheritance
```

**Text Output (Default):**
```
Scena: MyFlow@1.0

Inheritance Chain:
  1. BaseFlow@1.0 (root)
  2. IntermediateFlow@1.0
  3. MyFlow@1.0 (current)

Fragment Merge Order (2 fragments):
  [0] fragment:0 in file program.chord line 10-50
  [1] fragment:1 in file program.chord line 52-100

Override Map:
  metadata.owner              overridden by fragment:1
  stages.Escalate             overridden by fragment:1
  providers.vector_db         added by fragment:1

Merge Report:
  Total elements merged: 23
  Overrides applied: 3
  New elements: 2
  Inherited unchanged: 18
```

**JSON Output (`--output json`):**
```json
{
  "scena": "MyFlow@1.0",
  "extends": "BaseFlow@1.0",
  "inheritance_chain": [
    "BaseFlow@1.0",
    "IntermediateFlow@1.0",
    "MyFlow@1.0"
  ],
  "fragment_order": [
    {
      "index": 0,
      "scena": "MyFlow@1.0",
      "location": "program.chord:10-50"
    },
    {
      "index": 1,
      "scena": "MyFlow@1.0",
      "location": "program.chord:52-100"
    }
  ],
  "merge_report": {
    "total_merged": 23,
    "overrides": 3,
    "new_elements": 2,
    "inherited": 18
  },
  "override_map": {
    "metadata.owner": {
      "original_source": "BaseFlow@1.0",
      "overridden_by": "fragment:1"
    },
    "stages.Escalate": {
      "original_source": "BaseFlow@1.0",
      "overridden_by": "fragment:1"
    },
    "providers.vector_db": {
      "original_source": null,
      "added_by": "fragment:1"
    }
  }
}
```

**Flags:**
- `--output {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI colors

---

### 6.3 `chord inspect scena --conflicts`

**Purpose:** Show inheritance conflicts (type mismatches, unknown parents, cycles)

**Usage:**
```bash
chord inspect scena program.chord --conflicts
```

**Text Output (Default):**
```
Scena: MyFlow@1.0 (extends BaseFlow@1.0)

Conflicts Detected: 2

[ERROR] SCENA_INHERITANCE_METADATA_TYPE_MISMATCH
  Location: metadata.timeout
  Parent (BaseFlow@1.0): type str (value: "30s")
  Child (MyFlow@1.0):  type int (value: 30)
  Resolution: Type mismatch — child override ignored; parent value retained

[WARNING] SCENA_INHERITANCE_PROVIDER_CONFLICT
  Location: providers.llm
  Parent (BaseFlow@1.0): type GPTProvider
  Child (MyFlow@1.0):  type ClaudeProvider
  Resolution: Provider type incompatibility detected; using parent provider
```

**JSON Output (`--output json`):**
```json
{
  "scena": "MyFlow@1.0",
  "conflicts": [
    {
      "error_type": "SCENA_INHERITANCE_METADATA_TYPE_MISMATCH",
      "location": "metadata.timeout",
      "severity": "error",
      "parent": {
        "scena": "BaseFlow@1.0",
        "type": "str",
        "value": "30s"
      },
      "child": {
        "scena": "MyFlow@1.0",
        "type": "int",
        "value": 30
      },
      "resolution": "Type mismatch — child override ignored; parent value retained"
    },
    {
      "error_type": "SCENA_INHERITANCE_PROVIDER_CONFLICT",
      "location": "providers.llm",
      "severity": "warning",
      "parent": {
        "scena": "BaseFlow@1.0",
        "type": "GPTProvider"
      },
      "child": {
        "scena": "MyFlow@1.0",
        "type": "ClaudeProvider"
      },
      "resolution": "Provider type incompatibility detected; using parent provider"
    }
  ]
}
```

**Exit Code:**
- `0` — No conflicts
- `1` — Warnings only
- `2` — Errors

**Flags:**
- `--output {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI colors
- `--error-only` — Show errors only (skip warnings)

---

### 6.4 `chord inspect scena --traces`

**Purpose:** Show InheritanceTrace events in order

**Usage:**
```bash
chord inspect scena program.chord --traces
```

**Text Output (Default):**
```
Scena: MyFlow@1.0

Inheritance Traces (5 events):

[1] INHERIT
    From:     BaseFlow@1.0.stages.Start
    To:       MyFlow@1.0.stages.Start
    Reason:   Inherited from parent
    
[2] OVERRIDE
    From:     BaseFlow@1.0.stages.Escalate
    To:       MyFlow@1.0.stages.Escalate
    Reason:   Overridden in child scena
    
[3] MERGE
    From:     fragment:0.metadata
    To:       fragment:1.metadata
    Reason:   Deep merge of metadata dictionaries
```

**JSON Output (`--output json`):**
```json
{
  "scena": "MyFlow@1.0",
  "inheritance_traces": [
    {
      "index": 1,
      "kind": "INHERIT",
      "from": {
        "scena": "BaseFlow@1.0",
        "element": "stages.Start"
      },
      "to": {
        "scena": "MyFlow@1.0",
        "element": "stages.Start"
      },
      "reason": "Inherited from parent"
    },
    {
      "index": 2,
      "kind": "OVERRIDE",
      "from": {
        "scena": "BaseFlow@1.0",
        "element": "stages.Escalate"
      },
      "to": {
        "scena": "MyFlow@1.0",
        "element": "stages.Escalate"
      },
      "reason": "Overridden in child scena"
    }
  ]
}
```

**Flags:**
- `--output {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI colors
- `--kind {INHERIT|OVERRIDE|MERGE}` — Filter by trace kind
- `--element-filter` — Filter by element path (e.g., `stages.*`)

---

### 6.5 `chord inspect scena --round-trip`

**Purpose:** Verify deterministic round-trip: chord → IR → EffectiveIR → chord

**Usage:**
```bash
chord inspect scena program.chord --round-trip
```

**Text Output (Default):**
```
Round-Trip Determinism Check: program.chord

Stage 1: Parse & Build IR
  ✓ Source parsed successfully
  ✓ IR built (15 stages, 23 transitions, 5 providers)

Stage 2: Build EffectiveIR
  ✓ EffectiveIR generated (inheritance applied, origins tracked)

Stage 3: Raise EffectiveIR to Chord
  ✓ Chord reconstructed successfully (program.chord.reconstructed)

Stage 4: Parse Reconstructed Chord
  ✓ Reconstructed source parsed successfully

Stage 5: Compare Semantic Equivalence
  ✓ IR → EffectiveIR hashes match
  ✓ EffectiveIR → Chord → IR produces identical IR
  ✓ All metadata preserved
  ✓ All stages and transitions preserved
  
Status: PASS ✓ (Deterministic round-trip confirmed)
```

**JSON Output (`--output json`):**
```json
{
  "scena": "MyFlow@1.0",
  "round_trip_status": "pass",
  "stages": {
    "parse": {"status": "pass", "ir_nodes": 15, "ir_edges": 23},
    "effective_ir": {"status": "pass", "origins_tracked": true},
    "raise": {"status": "pass", "file": "program.chord.reconstructed"},
    "reparse": {"status": "pass"},
    "semantic_equivalence": {
      "status": "pass",
      "ir_hash_match": true,
      "effective_ir_hash_match": true,
      "metadata_preserved": true,
      "stages_preserved": true,
      "transitions_preserved": true
    }
  },
  "message": "Deterministic round-trip confirmed"
}
```

**Exit Code:**
- `0` — Round-trip deterministic
- `1` — Non-deterministic behavior detected

**Flags:**
- `--output {text|json|yaml}` — Output format
- `--no-color` — Disable ANSI colors
- `--verbose` — Show detailed diff on mismatch

---

### 6.6 `chord inheritance scena` (Shorthand)

**Purpose:** Combined inheritance inspection (all diagnostics)

**Usage:**
```bash
chord inheritance scena program.chord              # Show everything
chord inheritance scena program.chord --json       # Machine-readable
chord inheritance scena program.chord --quiet      # Conflicts only
```

**Equivalent To:**
```bash
chord inspect scena program.chord --inheritance --origins --traces --conflicts
```

**Output:**
- Combines all sections: parent chain, fragment order, origins, conflicts, traces
- Default: human-readable text with sections
- `--json` / `--yaml` / `--quiet` options

---

## 7. ASSEMBLY EQUIVALENTS

**All commands also support `assembly` target:**

```bash
# Same flags, assembly instead of scena
chord inspect assembly program.chord --origins
chord inspect assembly program.chord --inheritance
chord inspect assembly program.chord --conflicts
chord inspect assembly program.chord --traces
chord inspect assembly program.chord --round-trip

# Shorthand
chord inheritance assembly program.chord
```

**Differences from scena:**
- Assembly origins show graph binding sources
- Assembly conflicts include missing scena references, incompatible persona bindings
- Assembly merge report shows merged graph entries, persona bindings

---

## 8. INTEGRATION WITH `chorais` (Governance/Runtime Layer)

### 8.1 Optional: `chorais governance` Enhancements

While inheritance utilities are primarily in `chord`, we may optionally add governance-level inspection in `chorais`:

```bash
# Future (post-H.3): Inheritance-aware governance
chorais governance inspect --scena-inheritance program.chord
chorais governance compliance --inheritance-audit      # Check inheritance policy compliance
```

**Rationale:** Governance layer operates on EffectiveIR after compilation; it can leverage inheritance metadata for policy checks (e.g., "ensure all inherited providers are approved").

**Status:** Out of scope for H.3.4; deferred to Batch I/J.

### 8.2 Lineage & Trace Enhancements

```bash
# Future: inheritance-aware lineage
chorais lineage program.chord --trace-inheritance    # Show data flow through inherited stages
```

**Status:** Out of scope for H.3.4; mentioned for context.

---

## 9. COMPATIBILITY & BACKWARD COMPATIBILITY

### 9.1 Backward Compatibility

✅ **All changes are backward compatible:**

- Existing `chord inspect scena` still works (no changes to default behavior)
- New flags are optional (`--origins`, `--inheritance`, etc.)
- Existing `--output`, `--no-color` flags unchanged
- Assembly target is new; doesn't break scena/ir/effective-ir

### 9.2 Future Persona Grammar (Batch K)

When persona grammar is unified and inheritable:

```bash
# H.3.4 (current): scena/assembly only
chord inspect scena program.chord --origins

# Batch K: can also inspect persona
chord inspect persona program.chord --origins
```

All utilities are generic enough to extend to persona inheritance without changes to CLI structure.

---

## 10. ENVELOPE FORMATTING & DETERMINISM

### 10.1 Output Determinism

All output is deterministic:
- JSON output is sorted by key (for diffing)
- Text output uses consistent formatting (Unicode, colors standard)
- Origins, conflicts, traces are sorted by location/source for reproducibility

### 10.2 NatosEnvelope Integration (chorais)

`chord` output is NOT wrapped in NatosEnvelope (language-level tool).

`chorais` governance tools MAY wrap inheritance inspection in envelope (future):

```bash
chorais governance inspect --inheritance-audit program.chord \
  --envelope-version 2 \
  --namespace governance/inheritance-audit
```

**Status:** Out of scope for H.3.4; mentioned for Batch I/J planning.

---

## 11. TEST COVERAGE FOR CLI

### 11.1 New Tests Required

```python
# tests/unit/cli/test_chord_inspect_inheritance.py

def test_inspect_scena_origins_text():
    """Verify origins output format"""
    
def test_inspect_scena_origins_json():
    """Verify origins JSON structure"""
    
def test_inspect_scena_inheritance_chain():
    """Verify parent chain reconstruction"""
    
def test_inspect_scena_conflicts_detection():
    """Verify conflict surface in output"""
    
def test_inspect_scena_traces_ordering():
    """Verify inheritance traces are deterministically ordered"""
    
def test_inspect_scena_round_trip_pass():
    """Verify round-trip determinism pass case"""
    
def test_inspect_scena_round_trip_fail():
    """Verify round-trip determinism fail case"""
    
def test_inspect_assembly_origins():
    """Verify assembly origins (same as scena)"""
    
def test_inheritance_shorthand_scena():
    """Verify 'chord inheritance scena' works"""
    
def test_chord_inspect_combined_flags():
    """Verify --origins --conflicts can be combined"""
```

### 11.2 Integration Tests

```python
# tests/integration/cli/test_inheritance_cli_flow.py

def test_golden_file_round_trip_determinism():
    """End-to-end: golden → IR → EffectiveIR → chord → golden"""
    
def test_conflicts_are_surfaced_in_cli():
    """Verify conflicts from ScenaMerger appear in CLI output"""
    
def test_origins_traced_from_merger_to_cli():
    """Verify origin paths survive from ScenaMerger → EffectiveIR → CLI"""
```

---

## 12. DEVIATIONS FROM IDEAL (Architecture Decisions)

### 12.1 Why Not in `chorais`?

❌ **Against:** Add inheritance utilities to `chorais` CLI

**Reasons:**
1. Inheritance is **language-level construct**, not runtime operation
2. `chorais` operates on runtime envelopes, execution traces — not language source
3. Duplicating in both CLIs creates confusion about where semantics live
4. `chord` is natural home for DSL inspection; `chorais` for runtime observability

✅ **Decision:** Primary home is `chord`; optional governance surface in `chorais` later

### 12.2 Why Extend `inspect` Instead of New `scena-heritage` Command?

❌ **Against:** Create new top-level `chord scena-heritage` command

**Reasons:**
1. Breaks existing CLI hierarchy (`inspect` already handles scena/ir/effective-ir)
2. Hard to discover (doesn't appear in `chord inspect --help`)
3. Unused namespace; we already have `chord inspect`

✅ **Decision:** Extend `chord inspect` with flags; add `chord inheritance` as optional alias

### 12.3 Why Not Merge `describe` Into `inspect`?

**Current state:** `chord inspect` exists; no separate `describe` command.

✅ **Consistency:** All diagnostic info lives under `chord inspect` or `chord explain`.

---

## 13. IMPLEMENTATION ROADMAP (H.3.4)

### Phase 1: Core `chord inspect` Extensions
- [ ] Add `--origins`, `--inheritance`, `--conflicts`, `--traces` flags to existing `chord inspect scena`
- [ ] Update `chord/cli_helpers/inspector.py` to generate origin/conflict/trace payloads
- [ ] Update chord/cli.py to handle new flags
- [ ] Add assembly target: `chord inspect assembly`

### Phase 2: `chord inheritance` Alias
- [ ] Implement `chord inheritance scena|assembly` as wrapper around `chord inspect --inheritance --traces`
- [ ] Add `--json`, `--quiet` convenience flags
- [ ] Update help text

### Phase 3: Test Coverage
- [ ] Unit tests for CLI flag parsing (11.1)
- [ ] Integration tests for end-to-end flows (11.2)
- [ ] Golden file tests for determinism

### Phase 4: Documentation
- [ ] Update `chord --help` with new flags
- [ ] Add examples to `chord inspect --help`
- [ ] Create `docs/user/inheritance-diagnostics.md` user guide
- [ ] Update architectural docs (chord/lowering/README.md)

---

## 14. FINAL RECOMMENDATION

### CLI Placement Summary

| Utility | CLI | Command | Flags |
|---|---|---|---|
| Scena/Assembly origins | `chord` | `inspect {scena\|assembly}` | `--origins` |
| Scena/Assembly parent chain + merge | `chord` | `inspect {scena\|assembly}` | `--inheritance` |
| Scena/Assembly conflicts | `chord` | `inspect {scena\|assembly}` | `--conflicts` |
| Scena/Assembly inheritance traces | `chord` | `inspect {scena\|assembly}` | `--traces` |
| Scena/Assembly round-trip determinism | `chord` | `inspect {scena\|assembly}` | `--round-trip` |
| Combined inspection (shorthand) | `chord` | `inheritance {scena\|assembly}` | (all combined) |
| Governance inheritance audit | `chorais` | `governance inspect` | (future Batch I/J) |
| Lineage with inheritance | `chorais` | `lineage` | (future Batch I/J) |

### CLI Design Principles Upheld

1. **Layering:** Language (chord) vs. Runtime (chorais) separation
2. **Discoverability:** Extend existing commands; don't fragment surface
3. **Consistency:** Same flags, formats, output patterns as existing tools
4. **Backward Compatibility:** No breaking changes; additive only
5. **Determinism:** All output is reproducible and sortable
6. **Envelope Integration:** Optional; doesn't force NatosEnvelope on language layer

---

## 15. HITL-3 SESSION LOG UPDATE

### Completion Record

- **Batch H.3.0:** Grammar + AST (scena/assembly extends) ✅
- **Batch H.3.1:** ScenaMerger + AssemblyMerger ✅
- **Batch H.3.2:** EffectiveIR Integration ✅
- **Batch H.3.3:** Inheritance Visibility & Traces ✅
- **Batch H.3.4:** CLI Surface Analysis (THIS DOCUMENT) ✅

### Key Decisions Locked

1. **Inheritance utilities live in `chord` CLI** (language layer, not runtime)
2. **Extend `chord inspect` with `--origins`, `--inheritance`, `--conflicts`, `--traces`** (consistent with existing hierarchy)
3. **Add optional `chord inheritance` alias** (explicit intent for users who know what they want)
4. **Support assembly inspection** (same utilities as scena)
5. **Defer governance/lineage enhancements to Batch I/J**
6. **No breaking changes to existing CLI**

### Next Steps (Implementation)

1. **Update chord/cli.py:** Add new flags to inspect subparser
2. **Update chord/cli_helpers/inspector.py:** Implement origin/conflict/trace formatting
3. **Add assembly support:** Extend inspect targets from [scena, ir, effective-ir] to [..., assembly]
4. **Implement chord inheritance alias:** New subcommand that calls inspect --inheritance --traces
5. **Add test coverage:** Unit + integration tests for all new CLI surfaces
6. **Update help text:** Reflect new commands and flags in --help output
7. **Document:** User guide + architectural docs

### Known Constraints & Guard Rails

- ✅ Don't create unused CLI namespaces (reuse existing ones)
- ✅ Preserve backward compatibility (extend, don't replace)
- ✅ Keep determinism guarantees (sort output, stable formatting)
- ✅ Maintain envelope formatting consistency (chord uses --output, chorais uses --output-format)
- ✅ Defer persona grammar changes to Batch K

---

**Status:** ANALYSIS COMPLETE — READY FOR IMPLEMENTATION PHASE

**Next Agent Action:** Proceed with H.3.4 Implementation (CLI integration in chord/cli.py and helpers)
