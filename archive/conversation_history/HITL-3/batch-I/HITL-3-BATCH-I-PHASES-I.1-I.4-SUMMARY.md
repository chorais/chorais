# HITL-3 Batch I: Phases I.1–I.4 Summary

## Overview

**Batch I** is the **Runtime Hydration & Execution Envelope Integration** tranche of HITL-3.  
It transforms compiler IR into runtime-executable structures and envelopes:

```
ScenaEffectiveIR 
  → RuntimeScena (I.1) 
  → ExecutionEnvelope (I.2) 
  → RuntimeValidationReport (I.3) 
  → RuntimeDiagnosticsBundle (I.4)
```

**Status: ✅ Phases I.1–I.4 COMPLETE (66/66 tests passing)**

---

## Phase I.1: Runtime Hydration Layer

**Purpose:** Hydrate EffectiveIR into runtime-executable RuntimeScena.

### Delivered

- `HITL-3-BATCH-I-I.1-RUNTIME-HYDRATION.md` — design doc
- `chorais/runtime/hydration.py` — `RuntimeScena` (frozen), `RuntimeHydrationLayer.hydrate()`
- `tests/test_hitl_3_batch_i_runtime_hydration.py` — **11 tests passing**

### Key Types

- **RuntimeScena** — frozen dataclass with:
  - scena_name (bare, no version), scena_version
  - Derived scena_id = "name@version"
  - providers, persona, safety_guards, resources, stages, transition_graph
  - hydration_logs dict
  - origins, conflicts, inheritance_traces

### Pipeline

Providers → Persona → Safety → Resources → Transitions → RuntimeScena

### Key Decisions

- **Scena ID derivation:** scena_name is bare (e.g., "Flow"), scena_version is "1.0", scena_id derived as "Flow@1.0"
- **Deterministic provider ordering:** providers sorted by name
- **Payload validation:** persona must have payload payload (not None)
- **Provider versioning noted as future concern** (no version in provider spec yet)
- **Assembly inheritance unresolved** (collected as-is, no merging)

---

## Phase I.2: Execution Envelope Integration

**Purpose:** Hydrate RuntimeScena into ExecutionEnvelope with determinism/lineage/governance metadata.

### Delivered

- `HITL-3-BATCH-I-I.2-EXECUTION-ENVELOPE.md` — design doc (includes replay semantics)
- `chorais/runtime/envelope.py` — `ExecutionEnvelope` (frozen), envelope hydration layer
- `tests/test_hitl_3_batch_i_execution_envelope.py` — **18 tests passing**

### Key Types

- **ExecutionEnvelope** — frozen dataclass with:
  - Embedded RuntimeScena
  - envelope_id (deterministic hash)
  - Determinism metadata (7 hashes: provider/persona/safety/resource/transition/envelope/hash)
  - Lineage metadata (lineage_id, lineage_chain)
  - Governance metadata (governance_envelope, posture, requirements, forbids, compatibility, validation_log)
  - execution_mode ("new" | "replay")
  - envelope_hydration_logs dict

### Pipeline (New Execution)

Identity → Determinism → Lineage → Governance → Diagnostics → ExecutionEnvelope

### Pipeline (Replay Execution)

Load lineage → Reuse identity/determinism/lineage/governance → Hydrate ephemeral objects → ExecutionEnvelope

### Key Decisions

- **Replay semantics:** Do NOT regenerate identity/determinism/lineage/governance during replay
- **Determinism hashing:** SHA256 hex (64-char lowercase) for all 7 hashes
- **Envelope ID:** Deterministic UUID/hash based on scena + determinism metadata
- **Execution mode flag:** Critical for branching replay vs. new logic
- **Assembly inheritance:** Passed through as-is (not resolved)

---

## Phase I.3: Runtime Validation

**Purpose:** Validate hydrated scena for correctness, availability, compatibility, determinism.

### Delivered

- `HITL-3-BATCH-I-I.3-RUNTIME-VALIDATION.md` — design doc
- `chorais/runtime/validation.py` — `RuntimeValidationReport`, `RuntimeValidationLayer.validate()`
- `tests/test_hitl_3_batch_i_runtime_validation.py` — **20 tests passing**

### Key Types

- **RuntimeValidationReport** — frozen dataclass with:
  - Identity (scena_name, scena_version, envelope_id, envelope_mode)
  - 7 validation result dicts (provider/persona/safety/resource/transition/determinism/governance)
    - Each with: total, passed, failed, warnings, errors list
  - 7 validation log tuples (immutable, deterministic)
  - status ("pass" | "warning" | "error"), error_count, warning_count, is_valid

### Validation Sequence

Providers → Persona → Safety → Resources → Transitions → Determinism → Governance

### Key Decisions

- **New execution mode:** validate all 7 hashes are present and valid SHA256 format (do NOT compute)
- **Replay execution mode:** verify hash equality without recomputation
- **Immutable validation report:** frozen dataclass, hashable, cacheable
- **Structured error model:** 7 error types + 20+ error codes (PROVIDER_UNAVAILABLE, etc.)
- **Assembly validation as-is:** no inheritance resolution
- **Replay validation:** only checks envelope correctness, does NOT regenerate metadata

---

## Phase I.4: Runtime Diagnostics

**Purpose:** Capture, structure, expose all runtime diagnostic information from I.1–I.3.

### Delivered

- `HITL-3-BATCH-I-I.4-RUNTIME-DIAGNOSTICS.md` — design doc (15 sections)
- `chorais/runtime/diagnostics.py` — diagnostic bundle, collection, event emission
- `tests/test_hitl_3_batch_i_runtime_diagnostics.py` — **17 tests passing**

### Key Types

- **DiagnosticLogEntry** — frozen dataclass with:
  - timestamp, log_step, object_name, object_id, status, message, details, provenance, ordering_index

- **DiagnosticEvent** — frozen dataclass with:
  - event_type (one of 14 types), timestamp, step_name, resolved_object, status, message, provenance, ordering_index

- **RuntimeDiagnosticsBundle** — frozen dataclass with:
  - Identity (scena_name, scena_version, envelope_id, envelope_mode)
  - 5 hydration logs (provider/persona/safety/resource/transition)
  - 7 validation logs (provider/persona/safety/resource/transition/determinism/governance)
  - 5 envelope logs (identity/determinism/lineage/governance/diagnostics)
  - 5 replay logs (if replay mode)
  - 4 event tuples (hydration/validation/envelope/replay)
  - Provenance (origins, conflicts, inheritance_traces)

### Collection Sequence (New Execution)

Load RuntimeScena/ExecutionEnvelope/ValidationReport → Collect hydration logs → Collect validation logs → Collect envelope logs → Emit diagnostic events → RuntimeDiagnosticsBundle

### Collection Sequence (Replay Execution)

Load lineage → Reuse hydration/envelope logs → Re-validate → Regenerate ephemeral logs → Emit replay events → RuntimeDiagnosticsBundle

### Diagnostic Event Types (14 total)

- **Hydration (5):** HYDRATION_PROVIDER_EVENT, HYDRATION_PERSONA_EVENT, HYDRATION_SAFETY_EVENT, HYDRATION_RESOURCE_EVENT, HYDRATION_TRANSITION_EVENT
- **Validation (7):** VALIDATION_PROVIDER_EVENT, VALIDATION_PERSONA_EVENT, VALIDATION_SAFETY_EVENT, VALIDATION_RESOURCE_EVENT, VALIDATION_TRANSITION_EVENT, VALIDATION_DETERMINISM_EVENT, VALIDATION_GOVERNANCE_EVENT
- **Envelope (4):** ENVELOPE_IDENTITY_EVENT, ENVELOPE_DETERMINISM_EVENT, ENVELOPE_LINEAGE_EVENT, ENVELOPE_GOVERNANCE_EVENT, ENVELOPE_DIAGNOSTIC_EVENT
- **Replay (5):** REPLAY_IDENTITY_EVENT, REPLAY_DETERMINISM_EVENT, REPLAY_LINEAGE_EVENT, REPLAY_GOVERNANCE_EVENT, REPLAY_EPHEMERAL_HYDRATION_EVENT

### Key Decisions

- **Immutable diagnostics:** all logs/events frozen, deterministic
- **New vs. Replay:** distinct collection paths, different events
- **Deterministic collection:** same output structure across runs
- **Assembly diagnostics:** collected as-is (no inheritance resolution)
- **Backward compatibility:** `capture_error()`, `format_error()` utilities for existing code

---

## Cross-Phase Constraints (Preserved)

1. **Do NOT modify H-series semantics** — all H-series (I.1–I.4) decisions preserved
2. **Assembly inheritance unresolved** — collected/validated as-is, no merging
3. **MetadataEnvelope deferred** — use `origins` dict for provenance
4. **Determinism preserved** — all phases deterministic, reproducible
5. **Immutability enforced** — all types frozen dataclasses
6. **Replay semantics enforced** — do NOT regenerate identity/determinism/lineage/governance during replay

---

## Test Summary

| Phase | File | Tests | Status |
|-------|------|-------|--------|
| I.1 | `test_hitl_3_batch_i_runtime_hydration.py` | 11 | ✅ PASS |
| I.2 | `test_hitl_3_batch_i_execution_envelope.py` | 18 | ✅ PASS |
| I.3 | `test_hitl_3_batch_i_runtime_validation.py` | 20 | ✅ PASS |
| I.4 | `test_hitl_3_batch_i_runtime_diagnostics.py` | 17 | ✅ PASS |
| **TOTAL** | — | **66** | **✅ PASS** |

---

## Next Steps (Phase I.5)

**Phase I.5: Runtime CLI Integration**

Integrate I.1–I.4 into runtime CLI commands:

- `chorais exec-scena` — hydrate scena, validate, collect diagnostics, execute
- `chorais debug` — display hydration/validation/envelope diagnostics
- `chorais trace` — display diagnostic events
- `chorais governance` — display governance metadata and provenance
- `chorais profile` — display diagnostic durations and performance

---

## Architecture Summary

```
┌─────────────────────────────────────────────────────────────────┐
│ Batch I: Runtime Hydration & Execution Envelope Integration     │
└─────────────────────────────────────────────────────────────────┘

ScenaEffectiveIR
    │
    ├─── Phase I.1: Runtime Hydration Layer ─────┐
    │                                              │
    │    Providers → Persona → Safety →            │
    │    Resources → Transitions → RuntimeScena    │
    │                                              │
    │    ✅ RuntimeScena (frozen)                  │
    │    ✅ Deterministic provider ordering       │
    │    ✅ 11 tests passing                       │
    │                                              │
    └──────────────────────────────────────────────┘
                        │
                        ↓
    ┌─────────────────────────────────────────────────────────────┐
    │ Phase I.2: Execution Envelope Integration                    │
    │                                                               │
    │    Identity → Determinism → Lineage →                       │
    │    Governance → Diagnostics → ExecutionEnvelope             │
    │                                                               │
    │    ✅ ExecutionEnvelope (frozen)                            │
    │    ✅ 7 determinism hashes (SHA256)                         │
    │    ✅ Replay mode (reuse lineage)                           │
    │    ✅ 18 tests passing                                      │
    │                                                               │
    └─────────────────────────────────────────────────────────────┘
                        │
                        ↓
    ┌─────────────────────────────────────────────────────────────┐
    │ Phase I.3: Runtime Validation                                │
    │                                                               │
    │    Providers → Persona → Safety →                           │
    │    Resources → Transitions → Determinism →                  │
    │    Governance → RuntimeValidationReport                     │
    │                                                               │
    │    ✅ RuntimeValidationReport (frozen)                      │
    │    ✅ 7 validation result dicts                             │
    │    ✅ Replay-aware determinism validation                   │
    │    ✅ 20 tests passing                                      │
    │                                                               │
    └─────────────────────────────────────────────────────────────┘
                        │
                        ↓
    ┌─────────────────────────────────────────────────────────────┐
    │ Phase I.4: Runtime Diagnostics                               │
    │                                                               │
    │    Collect hydration/validation/envelope logs →             │
    │    Emit 14+ diagnostic events →                             │
    │    RuntimeDiagnosticsBundle                                 │
    │                                                               │
    │    ✅ RuntimeDiagnosticsBundle (frozen)                     │
    │    ✅ 14 diagnostic event types                             │
    │    ✅ New vs. Replay execution modes                        │
    │    ✅ 17 tests passing                                      │
    │                                                               │
    └─────────────────────────────────────────────────────────────┘
                        │
                        ↓
            Runtime CLI Tools (Phase I.5)
            - chorais exec-scena
            - chorais debug
            - chorais trace
            - chorais governance
            - chorais profile
```

---

## Design Files

- `HITL-3-BATCH-I-SESSION-LOG.md` — session preamble, all phases
- `HITL-3-BATCH-I-ARCHITECTURE-OVERVIEW.md` — high-level Batch I architecture
- `HITL-3-BATCH-I-TICKET-MAP.md` — ticket map (phases I.1–I.6)
- `docs/design/runtime/HITL-3-BATCH-I-ARCHITECTURE-OVERVIEW.md` — runtime architecture
- `HITL-3-BATCH-I-I.1-RUNTIME-HYDRATION.md` — Phase I.1 design
- `HITL-3-BATCH-I-I.2-EXECUTION-ENVELOPE.md` — Phase I.2 design (+ replay semantics)
- `HITL-3-BATCH-I-I.3-RUNTIME-VALIDATION.md` — Phase I.3 design
- `HITL-3-BATCH-I-I.4-RUNTIME-DIAGNOSTICS.md` — Phase I.4 design

---

## Implementation Files

- `chorais/runtime/hydration.py` — I.1 implementation
- `chorais/runtime/envelope.py` — I.2 implementation
- `chorais/runtime/validation.py` — I.3 implementation
- `chorais/runtime/diagnostics.py` — I.4 implementation

---

**End of Batch I Phases I.1–I.4 Summary**
