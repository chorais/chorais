# HITL-3 Batch I — Phase I.3: Runtime Validation

**Session:** `HITL-3-BATCH-I-RUNTIME-HYDRATION`
**Phase:** I.3 — Runtime Validation
**Date:** 2026-09-18
**Status:** 🟢 DESIGN COMPLETE — READY FOR IMPLEMENTATION
**Transformation:** `RuntimeScena + ExecutionEnvelope → RuntimeValidationReport`

---

## 1. RuntimeValidationReport Type Definition

`RuntimeValidationReport` is the immutable validation result that certifies the correctness, availability, compatibility, and determinism of a hydrated scena and its execution envelope before execution begins.

### 1.1 Identity

| Field | Source | Notes |
|---|---|---|
| `scena_name` | `RuntimeScena.scena_name` | Canonical scena name |
| `scena_version` | `RuntimeScena.scena_version` | Canonical scena version |
| `envelope_id` | `ExecutionEnvelope.envelope_id` | Execution envelope identity |
| `envelope_mode` | `ExecutionEnvelope.execution_mode` | `"new"` or `"replay"` |
| `validation_timestamp` | Runtime | When validation occurred |

### 1.2 Validation Results

Each validation step produces a structured result:

- **provider_validation** — dict with `status`, `issues`, `adapter_availability`
- **persona_validation** — dict with `status`, `issues`, `inheritance_compatibility`
- **safety_validation** — dict with `status`, `issues`, `posture_compatibility`
- **resource_validation** — dict with `status`, `issues`, `availability`
- **transition_validation** — dict with `status`, `issues`, `reachability`
- **determinism_validation** — dict with `status`, `issues`, `hash_verification`
- **governance_validation** — dict with `status`, `issues`, `posture_compatibility`

### 1.3 Validation Logs

Structured validation logs for each step:

- **provider_validation_log** — tuple of provider validation entries
- **persona_validation_log** — tuple of persona validation entries
- **safety_validation_log** — tuple of safety validation entries
- **resource_validation_log** — tuple of resource validation entries
- **transition_validation_log** — tuple of transition validation entries
- **determinism_validation_log** — tuple of determinism validation entries
- **governance_validation_log** — tuple of governance validation entries

### 1.4 Validation Status

| Field | Type | Notes |
|---|---|---|
| `status` | `"pass" \| "warning" \| "error"` | Overall validation status |
| `error_count` | `int` | Number of errors found |
| `warning_count` | `int` | Number of warnings found |
| `is_valid` | `bool` | `True` if status is "pass" or "warning"; `False` if "error" |

### 1.5 Provenance

- **origins** — carried from `RuntimeScena.origins`
- **conflicts** — carried from `RuntimeScena.conflicts`
- **inheritance_traces** — carried from `RuntimeScena.inheritance_traces`

---

## 2. Runtime Validation Pipeline

The pipeline validates a hydrated scena against runtime availability and compatibility:

```
RuntimeScena + ExecutionEnvelope
    ↓
ProviderValidation
    ↓
PersonaValidation
    ↓
SafetyValidation
    ↓
ResourceValidation
    ↓
TransitionValidation
    ↓
DeterminismValidation
    ↓
GovernanceValidation
    ↓
RuntimeValidationReport
```

Each step is deterministic, produces structured errors/warnings, generates validation logs, and preserves provenance.

---

## 3. Runtime Validation Sequence (MANDATORY)

### Detailed Validation Sequence

```
ValidationSequence:

1. Load RuntimeScena + ExecutionEnvelope
   1.1 Verify RuntimeScena is hydrated and complete
   1.2 Verify ExecutionEnvelope is hydrated and complete
   1.3 Verify scena identities match

2. Initialize RuntimeValidationReport
   2.1 Set validation_timestamp (deterministic)
   2.2 Prepare empty validation result dicts

3. Provider Validation
   3.1 For each provider in RuntimeScena.providers:
       3.1.1 Check provider.adapter is not None
       3.1.2 Check provider.config is non-empty
       3.1.3 Record provider_alias, provider_name in log
       3.1.4 Append to provider_validation_log
   3.2 Compute provider validation result (pass/warning/error)
   3.3 Record provider_validation_log

4. Persona Validation
   4.1 If persona is None:
       4.1.1 Record "no persona required" in log
   4.2 If persona is present:
       4.2.1 Check persona.name is non-empty
       4.2.2 Check persona.payload is non-empty
       4.2.3 Check persona.inheritance_chain is valid
       4.2.4 Record persona validation in log
   4.3 Compute persona validation result

5. Safety Validation
   5.1 For each safety guard in RuntimeScena.safety_guards:
       5.1.1 Check guard.adapter is not None
       5.1.2 Check guard.pipeline_name is non-empty
       5.1.3 Check guard.posture is compatible with RuntimeScena.safety_posture
       5.1.4 Record guard_name, pipeline_name in log
       5.1.5 Append to safety_validation_log
   5.2 Compute safety validation result

6. Resource Validation
   6.1 For each resource in RuntimeScena.resources:
       6.1.1 Check resource.descriptor is non-empty
       6.1.2 Check resource.category is valid
       6.1.3 Record resource_name, category in log
       6.1.4 Append to resource_validation_log
   6.2 Compute resource validation result

7. Transition Validation
   7.1 For each stage in RuntimeScena.stages:
       7.1.1 Collect all transitions from RuntimeScena.transition_graph[stage.id]
       7.1.2 For each transition:
             7.1.2.1 Check transition.target_stage is in RuntimeScena.stages
             7.1.2.2 Check transition.kind is valid ("goto"|"when"|"on_error")
             7.1.2.3 Record stage_id, target_stage in log
             7.1.2.4 Append to transition_validation_log
   7.2 Verify entry_stage is reachable and in stages
   7.3 Compute transition validation result

8. Determinism Validation
   8.1 If ExecutionEnvelope.execution_mode == "new":
       8.1.1 Verify provider_resolution_hash is non-empty and valid hex
       8.1.2 Verify persona_resolution_hash is non-empty and valid hex
       8.1.3 Verify safety_resolution_hash is non-empty and valid hex
       8.1.4 Verify resource_resolution_hash is non-empty and valid hex
       8.1.5 Verify transition_graph_hash is non-empty and valid hex
       8.1.6 Verify envelope_construction_hash is non-empty and valid hex
       8.1.7 Verify envelope_determinism_hash is non-empty and valid hex
       8.1.8 Record all hashes in determinism_validation_log
   8.2 If ExecutionEnvelope.execution_mode == "replay":
       8.2.1 Verify envelope_id is non-empty (from lineage)
       8.2.2 Verify all determinism hashes are identical to lineage envelope
       8.2.3 Do NOT recompute determinism hashes
       8.2.4 Record hash equality verification in log
   8.3 Compute determinism validation result

9. Governance Validation
   9.1 Check ExecutionEnvelope.governance_posture is non-empty
   9.2 Check ExecutionEnvelope.governance_requirements is a valid tuple
   9.3 Check ExecutionEnvelope.governance_forbids is a valid tuple
   9.4 Check ExecutionEnvelope.governance_compatibility is a valid tuple
   9.5 For replay mode:
       9.5.1 Verify governance_validation_log from lineage envelope
       9.5.2 Do NOT re-validate governance requirements/forbids
   9.6 Record governance validation results in log
   9.7 Compute governance validation result

10. Aggregate Validation Results
    10.1 Count errors and warnings from all steps
    10.2 Determine overall validation status:
         - "error" if error_count > 0
         - "warning" if warning_count > 0 and error_count == 0
         - "pass" if error_count == 0 and warning_count == 0
    10.3 Record timestamp, status, counts

11. Finalize RuntimeValidationReport
    11.1 Attach all validation results
    11.2 Attach all validation logs
    11.3 Attach validation status and counts
    11.4 Attach provenance (origins, conflicts, inheritance_traces)
    11.5 Mark as immutable (frozen dataclass)
```

---

## 4. Determinism Validation Rules

### New Execution Mode ("new")

When `ExecutionEnvelope.execution_mode == "new"`:

- ✅ All determinism hashes MUST be computed fresh (not reused).
- ✅ Hash values MUST be 64-character hex strings (SHA256).
- ✅ All hashes MUST be non-empty.
- ✅ Each hash MUST be deterministically reproducible.
- ✅ Validation MUST verify hash format and non-emptiness.
- ✅ Validation logs MUST record all hash values (truncated for readability).
- ✅ Do NOT compare against lineage (no prior lineage in new execution).

### Replay Mode ("replay")

When `ExecutionEnvelope.execution_mode == "replay"`:

- ✅ All determinism hashes MUST be reused from lineage envelope (NOT recomputed).
- ✅ Validation MUST verify hash equality: `envelope.hash == lineage_envelope.hash`.
- ✅ Do NOT recompute determinism hashes; verify only.
- ✅ Validation logs MUST NOT include new determinism computation logs.
- ✅ Validation logs MUST record hash equality verification only.
- ✅ If hash mismatch detected: error `DETERMINISM_REPLAY_MISMATCH`.
- ✅ Envelope_id MUST match lineage envelope_id exactly.

---

## 5. Replay-Aware Validation Rules (CRITICAL)

### Replay MUST NOT Validate

❌ Regenerate identity metadata  
❌ Regenerate determinism metadata  
❌ Regenerate lineage metadata  
❌ Regenerate governance metadata  
❌ Regenerate provenance/conflicts/inheritance_traces  
❌ Validate IR-level inheritance  
❌ Validate scena merging  
❌ Validate EffectiveIR structure  

### Replay MUST Validate

✅ Ephemeral runtime object hydration (providers, persona, safety, resources)  
✅ Envelope reconstruction correctness  
✅ Determinism hash equality (NOT computation)  
✅ Lineage chain integrity  
✅ Envelope_id matches lineage record  
✅ Scena identity matches lineage record  

### Replay Validation Scope

Replay validation operates ONLY on:

- Envelope lineage record (from persistence or cache)
- Ephemeral runtime objects (re-hydrated from hub)
- Envelope determinism metadata (verification only, not recomputation)
- ExecutionEnvelope reconstruction correctness

---

## 6. Validation Error Model

All validation errors are structured with:

- **error_code** — unique error identifier
- **message** — human-readable error description
- **location** — object name/identifier where error occurred
- **provenance** — where in IR/hydration the error originated
- **ordering_index** — deterministic ordering for reproducibility

### Error Categories

#### Provider Validation Errors

| Error Code | Condition |
|---|---|
| `PROVIDER_UNAVAILABLE` | Provider adapter is None |
| `PROVIDER_CONFIG_INCOMPLETE` | Provider config is empty |
| `PROVIDER_TYPE_MISMATCH` | Provider type incompatible with runtime |

#### Persona Validation Errors

| Error Code | Condition |
|---|---|
| `PERSONA_UNAVAILABLE` | Persona required but not found |
| `PERSONA_CONTEXT_INVALID` | Persona payload is empty |
| `PERSONA_INHERITANCE_CONFLICT` | Persona inheritance chain conflict |

#### Safety Validation Errors

| Error Code | Condition |
|---|---|
| `SAFETY_GUARD_UNAVAILABLE` | Safety adapter is None |
| `SAFETY_PIPELINE_INVALID` | Pipeline name is empty |
| `SAFETY_POSTURE_INCOMPATIBLE` | Posture incompatible with runtime |

#### Resource Validation Errors

| Error Code | Condition |
|---|---|
| `RESOURCE_UNAVAILABLE` | Resource descriptor is empty |
| `RESOURCE_CATEGORY_INVALID` | Resource category not recognized |

#### Transition Validation Errors

| Error Code | Condition |
|---|---|
| `TRANSITION_UNREACHABLE` | Transition target stage not in stages |
| `TRANSITION_INVALID` | Transition kind not valid ("goto"\|"when"\|"on_error") |
| `TRANSITION_ENTRY_UNREACHABLE` | Entry stage not in stages |

#### Determinism Validation Errors

| Error Code | Condition |
|---|---|
| `DETERMINISM_HASH_INVALID` | Determinism hash not a valid SHA256 hex |
| `DETERMINISM_HASH_EMPTY` | Determinism hash is empty |
| `DETERMINISM_REPLAY_MISMATCH` | Replay hash does not match lineage |

#### Governance Validation Errors

| Error Code | Condition |
|---|---|
| `GOVERNANCE_POSTURE_INVALID` | Governance posture is empty |
| `GOVERNANCE_POSTURE_UNSUPPORTED` | Posture not supported by runtime |
| `GOVERNANCE_REQUIREMENTS_VIOLATION` | Requirements cannot be satisfied |
| `GOVERNANCE_FORBIDS_VIOLATION` | Forbids constraint violated |
| `GOVERNANCE_COMPATIBILITY_VIOLATION` | Incompatible profile |

---

## 7. Validation Logs

Each validation step produces immutable, deterministic log entries:

### ValidationLogEntry Structure

```python
@dataclass(frozen=True)
class ValidationLogEntry:
    timestamp: str
    validation_step: str  # provider|persona|safety|resource|transition|determinism|governance
    result: str  # "pass"|"warning"|"error"
    object_name: str
    object_id: str
    message: str
    provenance: str
    ordering_index: int
```

### Log Categories

- **provider_validation_log** — entries for each provider check
- **persona_validation_log** — entry for persona check (if applicable)
- **safety_validation_log** — entries for each safety guard check
- **resource_validation_log** — entries for each resource check
- **transition_validation_log** — entries for each transition check
- **determinism_validation_log** — entries for each hash check
- **governance_validation_log** — entries for governance checks

---

## 8. Assembly Validation (Deviation Handling)

Deviation 2.2 (Batch H): Assembly inheritance is declared but unresolved.

Phase I.3 handles assemblies:

- ✅ **Validate assemblies as-is** (carried in `RuntimeScena`).
- ✅ **Validate assembly provider availability** — check each assembly's providers.
- ✅ **Validate assembly persona availability** — check assembly personas.
- ✅ **Validate assembly safety and resources** — check availability.
- ✅ **Validate assembly transitions** — check reachability.
- ❌ **Do NOT validate assembly inheritance resolution** — deferred (no `AssemblyMerger`).
- ✅ **Record assembly identity in validation logs** — preserve for debugging.

---

## 9. Output Requirements

Produce:

- **RuntimeValidationReport type definition** (frozen dataclass)
- **ValidationLogEntry type definition** (frozen dataclass)
- **ValidationError type** (structured error with error_code, message, location)
- **RuntimeValidationLayer class** with `validate()` method
- **Full validation pipeline** with deterministic ordering
- **Full validation sequence sketch** (above)
- **Determinism validation rules** explicitly documented
- **Replay-aware validation rules** fully specified
- **Validation error model** with all error codes
- **Validation logs specification** for all log types
- **Assembly validation constraints** documented
- **Replay semantics** enforced in validation logic

Store all outputs in:

- `chorais/runtime/validation.py` — RuntimeValidationReport + validation layer
- `tests/test_hitl_3_batch_i_runtime_validation.py` — validation tests

---

## 10. Inputs & Outputs of Phase I.3

### Inputs

- `RuntimeScena` (from Phase I.1)
- `ExecutionEnvelope` (from Phase I.2)
- `RuntimeRegistryHub` (optional, for governance lookups)

### Outputs

- `RuntimeValidationReport` — immutable validation result
- Validation logs — structured diagnostics
- Validation errors — structured with error codes
- Validation warnings — non-fatal issues

---

## 11. Phase I.3 Constraints

- Do not modify H-series semantics.
- Do not modify I.1 or I.2 semantics.
- Do not regenerate metadata during replay validation.
- Do not introduce concurrency (reserved for Batch J).
- Do not resolve assembly inheritance (deferred).
- Do not assume `MetadataEnvelope` exists; use `origins`.
- Preserve determinism in all validation steps.

---

## 12. Phase I.3 Success Criteria

- [x] RuntimeValidationReport type defined and stable.
- [x] ValidationLogEntry type defined and stable.
- [x] Validation pipeline complete (new + replay modes).
- [x] Determinism validation rules enforced.
- [x] Replay-aware validation rules enforced.
- [x] Validation error model complete.
- [x] Validation logs complete.
- [x] Assembly validation constraints documented.
- [x] Replay semantics enforced (do NOT regenerate metadata).
- [x] All validation hooks from I.1/I.2 fully wired.
- [x] Documentation complete (this document + code docstrings).

---

*Prepared by: Governance Compiler (GC), HITL-3 mega-tranche.*
*Next action: Phase I.3 — Implementation.*
