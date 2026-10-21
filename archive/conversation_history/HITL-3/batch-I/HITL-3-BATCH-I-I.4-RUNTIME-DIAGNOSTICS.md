# HITL-3 Batch I Phase I.4: Runtime Diagnostics Layer

## Overview

**Phase I.4** extends the Batch I runtime pipeline with comprehensive diagnostic capabilities. It transforms:

```
ScenaEffectiveIR → RuntimeScena (I.1) → ExecutionEnvelope (I.2) 
  → RuntimeValidationReport (I.3) → RuntimeDiagnosticsBundle (I.4)
```

The **Runtime Diagnostics Layer** captures, structures, and exposes all runtime-level diagnostic information produced during:
- Hydration (I.1: providers, persona, safety, resources, transitions)
- Validation (I.3: pass/fail/warning/error per category)
- Envelope construction (I.2: identity, determinism, lineage, governance)
- Replay reconstruction (I.2: ephemeral object regeneration)

Diagnostics are consumed by Batch I's runtime CLI tools (Phase I.5):
- `chorais debug` — show hydration steps and resolution logs
- `chorais trace` — show diagnostic events
- `chorais governance` — show governance metadata and provenance
- `chorais profile` — show performance data (durations)

**Constraints (from Batch I):**
- Do NOT modify H-series or I.1/I.2/I.3 semantics
- Do NOT introduce concurrency (reserved for Batch J)
- Preserve determinism of diagnostics output
- Assembly inheritance unresolved (collect as-is)
- MetadataEnvelope deferred (use `origins` dict)
- Replay diagnostics are distinct from new execution diagnostics

---

## 1. Define the RuntimeDiagnosticsBundle Type

```
RuntimeDiagnosticsBundle (frozen dataclass)
```

### 1.1 Identity
- `scena_name` (str)
- `scena_version` (str)
- `envelope_id` (str)
- `envelope_mode` ("new" | "replay")

### 1.2 Hydration Diagnostics (from Phase I.1)
- `provider_hydration_log` (tuple[DiagnosticLogEntry, ...])
- `persona_hydration_log` (tuple[DiagnosticLogEntry, ...])
- `safety_hydration_log` (tuple[DiagnosticLogEntry, ...])
- `resource_hydration_log` (tuple[DiagnosticLogEntry, ...])
- `transition_hydration_log` (tuple[DiagnosticLogEntry, ...])

### 1.3 Validation Diagnostics (from Phase I.3)
- `provider_validation_log` (tuple[DiagnosticLogEntry, ...])
- `persona_validation_log` (tuple[DiagnosticLogEntry, ...])
- `safety_validation_log` (tuple[DiagnosticLogEntry, ...])
- `resource_validation_log` (tuple[DiagnosticLogEntry, ...])
- `transition_validation_log` (tuple[DiagnosticLogEntry, ...])
- `determinism_validation_log` (tuple[DiagnosticLogEntry, ...])
- `governance_validation_log` (tuple[DiagnosticLogEntry, ...])

### 1.4 Envelope Diagnostics (from Phase I.2)
- `identity_hydration_log` (tuple[DiagnosticLogEntry, ...])
- `determinism_hydration_log` (tuple[DiagnosticLogEntry, ...])
- `lineage_hydration_log` (tuple[DiagnosticLogEntry, ...])
- `governance_hydration_log` (tuple[DiagnosticLogEntry, ...])
- `envelope_diagnostics_log` (tuple[DiagnosticLogEntry, ...])

### 1.5 Replay Diagnostics (if envelope_mode = "replay")
- `replay_identity_reconstruction_log` (tuple[DiagnosticLogEntry, ...])
- `replay_determinism_reconstruction_log` (tuple[DiagnosticLogEntry, ...])
- `replay_lineage_reconstruction_log` (tuple[DiagnosticLogEntry, ...])
- `replay_governance_reconstruction_log` (tuple[DiagnosticLogEntry, ...])
- `replay_ephemeral_hydration_log` (tuple[DiagnosticLogEntry, ...])

### 1.6 Diagnostic Events
- `hydration_events` (tuple[DiagnosticEvent, ...])
- `validation_events` (tuple[DiagnosticEvent, ...])
- `envelope_events` (tuple[DiagnosticEvent, ...])
- `replay_events` (tuple[DiagnosticEvent, ...])  — present only if replay mode

### 1.7 Provenance
- `origins` (dict[str, list[str]])
- `conflicts` (tuple[ConflictRecord, ...])
- `inheritance_traces` (tuple[InheritanceTrace, ...])

---

## 2. Define DiagnosticLogEntry Type

```
DiagnosticLogEntry (frozen dataclass)
```

### 2.1 Fields
- `timestamp` (float)
- `log_step` (str)  — e.g., "provider_hydration", "persona_validation", "determinism_check"
- `object_name` (str)  — e.g., "GroqProvider", "Analyst", "DeterministicSafety"
- `object_id` (str)  — unique identifier (canonical key or runtime handle ID)
- `status` (str)  — "start", "progress", "complete", "warning", "error"
- `message` (str)  — human-readable description
- `details` (dict)  — context-specific details (e.g., config keys, resolved values)
- `provenance` (dict)  — origins/conflicts/inheritance_traces
- `ordering_index` (int)  — deterministic position in sequence

### 2.2 JSON Schema
```json
{
  "timestamp": 1234567890.123,
  "log_step": "provider_hydration",
  "object_name": "GroqProvider",
  "object_id": "GroqProvider@1.0",
  "status": "complete",
  "message": "Provider hydrated successfully",
  "details": {
    "adapter_name": "GroqAdapter",
    "config_keys": ["model", "temperature"]
  },
  "provenance": {
    "origins": ["scena:Flow@1.0"],
    "conflicts": [],
    "inheritance_traces": []
  },
  "ordering_index": 1
}
```

---

## 3. Define DiagnosticEvent Type

```
DiagnosticEvent (frozen dataclass)
```

### 3.1 Fields
- `event_type` (str)  — one of the diagnostic event types (see section 4)
- `timestamp` (float)
- `step_name` (str)
- `resolved_object` (str)  — name/id of resolved object
- `status` (str)  — "success", "warning", "error"
- `message` (str)
- `provenance` (dict)
- `ordering_index` (int)

---

## 4. Diagnostic Event Model

GC must define and emit the following structured diagnostic event types:

### 4.1 Hydration Events
- `HYDRATION_PROVIDER_EVENT` — provider hydrated
- `HYDRATION_PERSONA_EVENT` — persona resolved
- `HYDRATION_SAFETY_EVENT` — safety guard created
- `HYDRATION_RESOURCE_EVENT` — resource acquired
- `HYDRATION_TRANSITION_EVENT` — transition resolved

### 4.2 Validation Events
- `VALIDATION_PROVIDER_EVENT` — provider validation result
- `VALIDATION_PERSONA_EVENT` — persona validation result
- `VALIDATION_SAFETY_EVENT` — safety validation result
- `VALIDATION_RESOURCE_EVENT` — resource validation result
- `VALIDATION_TRANSITION_EVENT` — transition validation result
- `VALIDATION_DETERMINISM_EVENT` — determinism validation result
- `VALIDATION_GOVERNANCE_EVENT` — governance validation result

### 4.3 Envelope Events
- `ENVELOPE_IDENTITY_EVENT` — envelope identity hydrated
- `ENVELOPE_DETERMINISM_EVENT` — determinism metadata hydrated
- `ENVELOPE_LINEAGE_EVENT` — lineage metadata hydrated
- `ENVELOPE_GOVERNANCE_EVENT` — governance metadata hydrated
- `ENVELOPE_DIAGNOSTIC_EVENT` — envelope diagnostics collected

### 4.4 Replay Events (envelope_mode = "replay" only)
- `REPLAY_IDENTITY_EVENT` — identity reconstructed (reused)
- `REPLAY_DETERMINISM_EVENT` — determinism metadata reconstructed (reused, verified)
- `REPLAY_LINEAGE_EVENT` — lineage metadata reconstructed (reused)
- `REPLAY_GOVERNANCE_EVENT` — governance metadata reconstructed (reused)
- `REPLAY_EPHEMERAL_HYDRATION_EVENT` — ephemeral runtime objects regenerated

---

## 5. Runtime Diagnostics Pipeline

```
RuntimeScena + ExecutionEnvelope + RuntimeValidationReport
    ↓
HydrationDiagnosticsCollector
    ↓ (collect provider/persona/safety/resource/transition logs)
ValidationDiagnosticsCollector
    ↓ (collect validation logs + emit validation events)
EnvelopeDiagnosticsCollector
    ↓ (collect envelope logs + emit envelope events)
ReplayDiagnosticsCollector (if envelope_mode = "replay")
    ↓ (collect replay logs + emit replay events)
RuntimeDiagnosticsBundle
```

Each collector must:
- be deterministic
- preserve provenance
- produce structured diagnostic events
- integrate with envelope lineage (for replay)
- support JSON/YAML/text output

---

## 6. Runtime Diagnostics Sequence (MANDATORY)

```
DiagnosticsSequence:

1. Load RuntimeScena
2. Load ExecutionEnvelope
3. Load RuntimeValidationReport
4. Determine envelope_mode (new | replay)
5. Initialize RuntimeDiagnosticsBundle shell
6. Record identity
   6.1 scena_name, scena_version, envelope_id, envelope_mode

7. COLLECT HYDRATION DIAGNOSTICS
   7.1 Extract provider_hydration_log from RuntimeScena.hydration_logs
       - Emit HYDRATION_PROVIDER_EVENT for each entry
   7.2 Extract persona_hydration_log from RuntimeScena.hydration_logs
       - Emit HYDRATION_PERSONA_EVENT for each entry
   7.3 Extract safety_hydration_log from RuntimeScena.hydration_logs
       - Emit HYDRATION_SAFETY_EVENT for each entry
   7.4 Extract resource_hydration_log from RuntimeScena.hydration_logs
       - Emit HYDRATION_RESOURCE_EVENT for each entry
   7.5 Extract transition_hydration_log from RuntimeScena.hydration_logs
       - Emit HYDRATION_TRANSITION_EVENT for each entry

8. COLLECT VALIDATION DIAGNOSTICS
   8.1 Extract provider_validation_log from RuntimeValidationReport.validation_logs['provider']
       - Emit VALIDATION_PROVIDER_EVENT for each entry
   8.2 Extract persona_validation_log from RuntimeValidationReport.validation_logs['persona']
       - Emit VALIDATION_PERSONA_EVENT for each entry
   8.3 Extract safety_validation_log from RuntimeValidationReport.validation_logs['safety']
       - Emit VALIDATION_SAFETY_EVENT for each entry
   8.4 Extract resource_validation_log from RuntimeValidationReport.validation_logs['resource']
       - Emit VALIDATION_RESOURCE_EVENT for each entry
   8.5 Extract transition_validation_log from RuntimeValidationReport.validation_logs['transition']
       - Emit VALIDATION_TRANSITION_EVENT for each entry
   8.6 Extract determinism_validation_log from RuntimeValidationReport.validation_logs['determinism']
       - Emit VALIDATION_DETERMINISM_EVENT for each entry
   8.7 Extract governance_validation_log from RuntimeValidationReport.validation_logs['governance']
       - Emit VALIDATION_GOVERNANCE_EVENT for each entry

9. COLLECT ENVELOPE DIAGNOSTICS
   9.1 Extract identity_hydration_log from ExecutionEnvelope.envelope_hydration_logs['identity']
       - Emit ENVELOPE_IDENTITY_EVENT for each entry
   9.2 Extract determinism_hydration_log from ExecutionEnvelope.envelope_hydration_logs['determinism']
       - Emit ENVELOPE_DETERMINISM_EVENT for each entry
   9.3 Extract lineage_hydration_log from ExecutionEnvelope.envelope_hydration_logs['lineage']
       - Emit ENVELOPE_LINEAGE_EVENT for each entry
   9.4 Extract governance_hydration_log from ExecutionEnvelope.envelope_hydration_logs['governance']
       - Emit ENVELOPE_GOVERNANCE_EVENT for each entry
   9.5 Extract envelope_diagnostics_log from ExecutionEnvelope.envelope_hydration_logs['diagnostics']
       - Emit ENVELOPE_DIAGNOSTIC_EVENT for each entry

10. IF envelope_mode = "replay": COLLECT REPLAY DIAGNOSTICS
    10.1 Reconstruct identity from lineage
         - Emit REPLAY_IDENTITY_EVENT (reused from lineage)
    10.2 Reconstruct determinism from lineage
         - Verify determinism hashes (do NOT recompute)
         - Emit REPLAY_DETERMINISM_EVENT (verified, not regenerated)
    10.3 Reconstruct lineage
         - Reuse lineage_id and lineage_chain
         - Emit REPLAY_LINEAGE_EVENT (reused)
    10.4 Reconstruct governance from lineage
         - Reuse governance metadata
         - Emit REPLAY_GOVERNANCE_EVENT (reused)
    10.5 Hydrate ephemeral objects
         - Regenerate provider runtime handles
         - Regenerate persona runtime contexts
         - Regenerate safety guard runtime objects
         - Regenerate resource runtime handles
         - Emit REPLAY_EPHEMERAL_HYDRATION_EVENT for each

11. AGGREGATE ALL DIAGNOSTIC LOGS
    11.1 Collect all hydration logs → hydration_events
    11.2 Collect all validation logs → validation_events
    11.3 Collect all envelope logs → envelope_events
    11.4 Collect all replay logs (if replay) → replay_events
    11.5 Sort all events by timestamp (deterministic)
    11.6 Assign deterministic ordering_index to all events

12. ATTACH PROVENANCE & LINEAGE
    12.1 Attach origins (from RuntimeScena)
    12.2 Attach conflicts (from RuntimeScena)
    12.3 Attach inheritance_traces (from RuntimeScena)

13. FINALIZE RuntimeDiagnosticsBundle
    13.1 Freeze dataclass (ensure immutability)
    13.2 Validate all fields present
    13.3 Return RuntimeDiagnosticsBundle
```

---

## 7. Determinism Requirements

Diagnostics must be deterministic:

- **Deterministic log ordering** — logs collected in exact same order across runs
- **Deterministic event ordering** — events sorted by (timestamp, ordering_index)
- **Deterministic JSON/YAML output** — all keys sorted alphabetically
- **Deterministic text formatting** — consistent formatting rules
- **Deterministic replay reconstruction** — replay produces same diagnostic output structure (different timestamps allowed)

---

## 8. Replay Diagnostics (MANDATORY)

Replay diagnostics differ fundamentally from new execution diagnostics:

### 8.1 New Execution Mode (envelope_mode = "new")
All diagnostics are collected fresh:
- Hydration logs collected from RuntimeScena
- Validation logs collected from RuntimeValidationReport
- Envelope logs collected from ExecutionEnvelope
- No replay logs generated

### 8.2 Replay Execution Mode (envelope_mode = "replay")
Diagnostics are reconstructed with reuse + regeneration:

**REUSE (do NOT regenerate):**
- identity_hydration_log (reuse from lineage)
- determinism_hydration_log (reuse from lineage, but VERIFY hashes)
- lineage_hydration_log (reuse from lineage)
- governance_hydration_log (reuse from lineage)
- provider_hydration_log (reuse from lineage)
- persona_hydration_log (reuse from lineage)
- safety_hydration_log (reuse from lineage)
- resource_hydration_log (reuse from lineage)
- transition_hydration_log (reuse from lineage)

**REGENERATE (new instances only):**
- replay_ephemeral_hydration_log (new provider/persona/safety/resource runtime objects)

**RE-VALIDATE (fresh validation):**
- provider_validation_log (new validation result)
- persona_validation_log (new validation result)
- safety_validation_log (new validation result)
- resource_validation_log (new validation result)
- transition_validation_log (new validation result)
- determinism_validation_log (new validation result, verify hashes)
- governance_validation_log (new validation result)

### 8.3 Replay Diagnostics MUST NOT:
- Regenerate identity hydration logs
- Regenerate determinism hydration logs (only verify)
- Regenerate lineage hydration logs
- Regenerate governance hydration logs
- Validate IR or EffectiveIR
- Validate scena inheritance
- Regenerate provider/persona/safety/resource/transition hydration logs

### 8.4 Replay Diagnostics Sequence
```
ReplayDiagnosticsSequence:

1. Load envelope lineage
2. Initialize replay logs (empty tuples)
3. Reconstruct identity logs (reuse)
   3.1 Emit REPLAY_IDENTITY_EVENT (lineage reference)
   3.2 Attach identity_hydration_log (reused)
4. Reconstruct determinism logs (verify, not regenerate)
   4.1 Extract determinism hashes from lineage
   4.2 Verify hashes are valid SHA256 format
   4.3 Emit REPLAY_DETERMINISM_EVENT (verification only)
   4.4 Attach determinism_hydration_log (reused)
5. Reconstruct lineage logs (reuse)
   5.1 Emit REPLAY_LINEAGE_EVENT (lineage reference)
   5.2 Attach lineage_hydration_log (reused)
6. Reconstruct governance logs (reuse)
   6.1 Emit REPLAY_GOVERNANCE_EVENT (lineage reference)
   6.2 Attach governance_hydration_log (reused)
7. Regenerate ephemeral runtime objects
   7.1 Instantiate provider runtime handles
   7.2 Instantiate persona runtime contexts
   7.3 Instantiate safety guard runtime objects
   7.4 Instantiate resource runtime handles
   7.5 Emit REPLAY_EPHEMERAL_HYDRATION_EVENT
   7.6 Attach replay_ephemeral_hydration_log
8. Re-validate all components
   8.1 Run provider validation (fresh)
   8.2 Run persona validation (fresh)
   8.3 Run safety validation (fresh)
   8.4 Run resource validation (fresh)
   8.5 Run transition validation (fresh)
   8.6 Run determinism validation (fresh, verify hashes)
   8.7 Run governance validation (fresh)
   8.8 Attach all _validation_log fields (fresh results)
```

### 8.5 Replay Diagnostics Immutability
Replay diagnostics **differ** from new execution diagnostics in:
- Timestamps (wall-clock time differences)
- Validation results (re-validation may catch new issues)
- Ephemeral object trace details (new runtime instances)

Replay diagnostics **preserve**:
- Hydration event structure (reused)
- Determinism hash values (reused, verified)
- Lineage metadata (reused)
- Governance metadata (reused)
- Envelope ID (reused)
- Origins/conflicts/inheritance_traces (reused)

---

## 9. Assembly Diagnostics (Deviation Handling)

Per Batch H deviation 2.2:
- Assembly inheritance is declared but unresolved
- No AssemblyMerger exists

Assembly diagnostics:
- Collect assembly hydration logs as-is
- Collect assembly validation logs as-is
- Collect assembly envelope logs as-is
- DO NOT attempt assembly inheritance diagnostics
- DO NOT record assembly merge conflicts (none exist)
- DO carry forward assembly origins/conflicts/inheritance_traces as-is

---

## 10. Deterministic Output Formats

### 10.1 JSON Output
- All object keys sorted alphabetically
- All timestamps in ISO 8601 format (with millisecond precision)
- All durations in milliseconds
- All diagnostic logs in deterministic order
- All diagnostic events ordered by (timestamp, ordering_index)

### 10.2 YAML Output
- Same structure as JSON (via JSON serialization)
- Human-readable indentation

### 10.3 Text Output (for CLI)
```
=== HYDRATION DIAGNOSTICS ===
Provider Hydration (5 entries):
  [1] GroqProvider@1.0 — COMPLETE — "Provider hydrated successfully"
  [2] GroqProvider@1.0 — COMPLETE — "Provider attached to runtime"
  ...

Persona Hydration (2 entries):
  [1] Analyst@1.0 — COMPLETE — "Persona resolved"
  ...

=== VALIDATION DIAGNOSTICS ===
Provider Validation (5 entries):
  [1] PASS — GroqProvider@1.0 — "Available"
  ...

=== ENVELOPE DIAGNOSTICS ===
Identity Hydration (1 entry):
  [1] envelope_abc123 — COMPLETE — "Envelope ID generated"
  ...

=== REPLAY DIAGNOSTICS (if applicable) ===
Replay Identity Reconstruction (1 entry):
  [1] REUSED — envelope_abc123 — "Identity reused from lineage"
  ...
```

---

## 11. Error Handling in Diagnostics

If diagnostics collection fails:

```python
class RuntimeDiagnosticsError(Exception):
    pass

class DiagnosticsCollectionError(RuntimeDiagnosticsError):
    pass

class DiagnosticEventError(RuntimeDiagnosticsError):
    pass
```

Diagnostics layer MUST NOT crash if logs are incomplete. Instead:
- Record partial diagnostics
- Add error messages to diagnostic events
- Continue with available data
- Record errors in final RuntimeDiagnosticsBundle

---

## 12. Output Requirements

Produce:

- `RuntimeDiagnosticsBundle` type definition (frozen dataclass)
- `DiagnosticLogEntry` type definition (frozen dataclass)
- `DiagnosticEvent` type definition (frozen dataclass)
- Full diagnostics pipeline specification
- Full diagnostics sequence sketch (deterministic ordering)
- Determinism rules
- Replay diagnostics rules and sequence sketch
- Diagnostic event model (14 event types)
- Error handling model
- Deterministic output formats (JSON/YAML/text)
- Assembly diagnostics constraints

Store all outputs in:

    HITL-3-BATCH-I-I.4-RUNTIME-DIAGNOSTICS.md

---

## 13. Success Criteria

- `RuntimeDiagnosticsBundle` type fully defined and frozen
- `DiagnosticLogEntry` and `DiagnosticEvent` types fully defined
- Diagnostics pipeline implemented in `chorais/runtime/diagnostics.py`
- Diagnostics sequence deterministic (same output across runs)
- All 14 diagnostic event types emitted correctly
- Replay diagnostics correctly reconstructed (reuse lineage, regenerate ephemeral, re-validate)
- Assembly diagnostics collected as-is (no inheritance resolution)
- Deterministic output formats (JSON/YAML/text) implemented
- Tests: 20+ tests for diagnostics collection, events, replay, output formats
- No regressions in I.1/I.2/I.3 tests

---

## 14. Batch I.4 Constraints (Do Not Violate)

1. Do NOT modify H-series semantics
2. Do NOT introduce concurrency (Batch J)
3. Do NOT resolve assembly inheritance
4. Do NOT assume MetadataEnvelope framework
5. Preserve determinism of diagnostics
6. Preserve immutability (frozen dataclasses)
7. Do NOT regenerate identity/determinism/lineage/governance during replay
8. Replay diagnostics are distinct from new execution diagnostics
9. All diagnostic logs/events must be immutable tuples

---

## 15. Next Action (Phase I.5)

Integrate Phase I.4 diagnostics into runtime CLI:
- `chorais exec-scena` — hydrate, validate, execute, collect diagnostics, display bundle
- `chorais debug` — display hydration/validation/envelope diagnostics
- `chorais trace` — display diagnostic events (filtered by type)
- `chorais governance` — display governance metadata and provenance
- `chorais profile` — display diagnostic durations and performance metrics

---
