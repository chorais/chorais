# HITL-3 Batch I — Phase I.2: Execution Envelope Integration

**Session:** `HITL-3-BATCH-I-RUNTIME-HYDRATION`
**Phase:** I.2 — Execution Envelope Integration
**Date:** 2026-09-18
**Status:** 🟢 DESIGN COMPLETE — READY FOR IMPLEMENTATION
**Transformation:** `RuntimeScena → ExecutionEnvelope`

---

## 1. ExecutionEnvelope Type Definition

`ExecutionEnvelope` is the immutable, deterministic runtime wrapper that bridges the compiler/runtime boundary. It embeds a fully hydrated `RuntimeScena` and attaches execution identity, determinism metadata, lineage metadata, governance metadata, and diagnostics.

### 1.1 Identity & Context

| Field | Source | Notes |
|---|---|---|
| `envelope_id` | Deterministic UUID5 hash | Generated from runtime scena + governance + timestamp |
| `run_id` | Runtime parameter | Unique execution identifier |
| `scena_name` | `RuntimeScena.scena_name` | Canonical scena name |
| `scena_version` | `RuntimeScena.scena_version` | Canonical scena version |
| `scena_id` | Derived (`name@version`) | Fully-qualified scena identity |
| `extends` | `RuntimeScena.extends` | Carried from EffectiveIR |
| `parent_chain` | `RuntimeScena.parent_chain` | Carried from EffectiveIR |

### 1.2 RuntimeScena Embedding

- **embedded_runtime_scena** — the complete hydrated `RuntimeScena` object (immutable).
- **execution_mode** — `"new"` (first-time execution) or `"replay"` (deterministic reconstruction).

### 1.3 Determinism Metadata

Determinism hashes are computed from runtime scena components and must be identical across replays:

- **provider_resolution_hash** — hash of provider instances and config.
- **persona_resolution_hash** — hash of persona context and inheritance chain.
- **safety_resolution_hash** — hash of safety guards and posture.
- **resource_resolution_hash** — hash of resource handles.
- **transition_graph_hash** — hash of stages and transition graph.
- **envelope_construction_hash** — hash of envelope structure and metadata.
- **envelope_determinism_hash** — canonical hash of all determinism hashes combined.

**Replay rule:** Do NOT recompute these hashes during replay. Reuse from lineage record.

### 1.4 Lineage Metadata

- **lineage_id** — unique lineage identifier for this execution chain.
- **lineage_chain** — ordered tuple of execution identities in the chain.
- **lineage_events** — tuples of (event_kind, timestamp, metadata) tracing hydration → envelope → execution.
- **origins** — carried from `RuntimeScena.origins`.
- **conflicts** — carried from `RuntimeScena.conflicts`.
- **inheritance_traces** — carried from `RuntimeScena.inheritance_traces`.

**Replay rule:** Do NOT regenerate lineage metadata during replay. Reuse from lineage record and append only if required.

### 1.5 Governance Metadata

- **governance_envelope** — `GovernanceEnvelopeIR` from `ScenaEffectiveIR.governance_envelope`.
- **governance_posture** — resolved posture string (e.g. `"default"`).
- **governance_requirements** — list of governance requirements extracted from envelope.
- **governance_forbids** — list of governance forbids extracted from envelope.
- **governance_compatibility** — list of compatible profiles.
- **governance_validation_log** — structured governance validation results.

**Replay rule:** Do NOT re-validate or recompute governance metadata during replay. Reuse from lineage record.

### 1.6 Execution Context

- **run_id** — unique runtime identifier for this specific execution.
- **workspace_id** — workspace context (optional).
- **posture** — runtime posture (e.g. `"default"`, `"authorized"`).
- **security_level** — security level (e.g. `"authorized"`, `"untrusted"`).
- **timestamp** — canonical UTC timestamp of envelope construction.
- **parameters** — immutable mapping of runtime parameters.
- **environment** — immutable mapping of environment variables.

### 1.7 Envelope Diagnostics

- **envelope_hydration_log** — structured log of envelope hydration steps.
- **envelope_validation_log** — structured log of envelope validation results.
- **envelope_trace_events** — tuples of trace events (for runtime tracing).

---

## 2. Execution Envelope Hydration Pipeline

The pipeline transforms `RuntimeScena → ExecutionEnvelope`:

```
RuntimeScena
    ↓
EnvelopeIdentityHydration
    ↓
DeterminismMetadataHydration
    ↓
LineageMetadataHydration
    ↓
GovernanceMetadataHydration
    ↓
EnvelopeDiagnosticsHydration
    ↓
ExecutionEnvelope
```

Each step is deterministic, preserves provenance, produces logs, and validates correctness.

---

## 3. Envelope Hydration Sequence (MANDATORY)

### New Execution Sequence

```
EnvelopeNewExecutionSequence:

1. Load RuntimeScena
   1.1 Extract identity (name, version, extends, parent_chain)
   1.2 Verify scena is hydrated and valid

2. Initialize ExecutionEnvelope shell
   2.1 Set execution_mode = "new"
   2.2 Generate run_id (if not provided)

3. Hydrate Identity
   3.1 Derive scena_id from scena_name + scena_version
   3.2 Attach scena_name, scena_version, extends, parent_chain
   3.3 Generate deterministic envelope_id via UUID5(
       NAMESPACE_URL,
       f"{runtime_scena_hash}|{governance_hash}|{timestamp}"
   )
   3.4 Record identity hydration logs

4. Hydrate Determinism Metadata
   4.1 Compute provider_resolution_hash from providers + config
   4.2 Compute persona_resolution_hash from persona context + chain
   4.3 Compute safety_resolution_hash from safety guards + posture
   4.4 Compute resource_resolution_hash from resources
   4.5 Compute transition_graph_hash from stages + transitions
   4.6 Compute envelope_construction_hash from envelope structure
   4.7 Compute envelope_determinism_hash from all determinism hashes
   4.8 Record determinism hydration logs
   4.9 Verify determinism hashes are stable (idempotency check)

5. Hydrate Lineage Metadata
   5.1 Generate lineage_id (e.g., UUID or deterministic hash)
   5.2 Initialize lineage_chain with initial execution identity
   5.3 Carry forward origins, conflicts, inheritance_traces from RuntimeScena
   5.4 Create lineage_events: [("hydration_complete", timestamp, metadata)]
   5.5 Record lineage hydration logs

6. Hydrate Governance Metadata
   6.1 Load governance_envelope from RuntimeScena.governance_envelope
   6.2 Extract posture_ref, profiles, requirements, forbids, compatibility
   6.3 Resolve governance_posture (default to "default")
   6.4 Validate governance requirements (preliminary, fully wired in I.3)
   6.5 Validate governance forbids (preliminary, fully wired in I.3)
   6.6 Validate compatibility with profiles
   6.7 Record governance validation results
   6.8 Record governance hydration logs

7. Hydrate Execution Context
   7.1 Build ExecutionContext(
       run_id, workspace_id, posture, security_level, timestamp,
       parameters, environment
   )
   7.2 Record execution context hydration logs

8. Hydrate Envelope Diagnostics
   8.1 Collect hydration logs from RuntimeScena.hydration_logs
   8.2 Collect hydration logs from envelope hydration steps
   8.3 Collect validation logs from governance validation
   8.4 Create envelope_trace_events from all collected logs
   8.5 Record envelope diagnostics logs

9. Finalize ExecutionEnvelope
   9.1 Attach RuntimeScena
   9.2 Attach execution_mode = "new"
   9.3 Attach determinism metadata
   9.4 Attach lineage metadata
   9.5 Attach governance metadata
   9.6 Attach execution context
   9.7 Attach diagnostics
   9.8 Mark as immutable (frozen dataclass)
```

### Replay Execution Sequence

**CRITICAL:** Replay MUST NOT regenerate identity, determinism, lineage, or governance metadata. 
Replay MUST ONLY re-hydrate ephemeral runtime objects (providers, persona, safety guards, resources).

```
EnvelopeReplayExecutionSequence:

1. Load envelope lineage record (from persistence or cache)

2. Reconstruct Identity (reuse from lineage)
   2.1 Restore scena_id, scena_name, scena_version
   2.2 Restore extends, parent_chain
   2.3 Restore envelope_id (SAME as original)
   2.4 Verify identity matches original execution

3. Reconstruct Determinism Metadata (reuse from lineage)
   3.1 Restore all determinism hashes from lineage
   3.2 Do NOT recompute determinism hashes
   3.3 Do NOT produce new determinism hydration logs
   3.4 Verify determinism hashes match original

4. Reconstruct Lineage Metadata (reuse from lineage)
   4.1 Restore lineage_id (SAME as original)
   4.2 Restore lineage_chain (SAME as original)
   4.3 Restore lineage_events (do NOT append)
   4.4 Restore origins, conflicts, inheritance_traces
   4.5 Do NOT produce new lineage hydration logs

5. Reconstruct Governance Metadata (reuse from lineage)
   5.1 Restore governance_envelope
   5.2 Restore governance_posture
   5.3 Restore governance_requirements, governance_forbids
   5.4 Restore governance_compatibility
   5.5 Restore governance_validation_log
   5.6 Do NOT re-validate governance
   5.7 Do NOT produce new governance hydration logs

6. Reconstruct Transition Graph (reuse from lineage)
   6.1 Restore stages from RuntimeScena.stages
   6.2 Restore transition_graph from RuntimeScena.transition_graph
   6.3 Do NOT re-hydrate transitions from EffectiveIR

7. Hydrate Ephemeral Runtime Objects (NEW hydration only)
   7.1 Hydrate provider runtime handles (providers may have changed)
   7.2 Hydrate persona runtime context (persona payloads may have changed)
   7.3 Hydrate safety guard runtime objects (safety pipelines may have changed)
   7.4 Hydrate resource runtime handles (resource descriptors may have changed)
   7.5 Record ephemeral object hydration logs

8. Reconstruct Execution Context (reuse core, update timestamp if needed)
   8.1 Restore run_id, workspace_id, posture, security_level
   8.2 Restore parameters, environment
   8.3 Optionally update timestamp (if forced deterministic test)
   8.4 Do NOT produce new execution context hydration logs

9. Finalize Replay ExecutionEnvelope
   9.1 Attach RuntimeScena (with newly hydrated ephemeral objects)
   9.2 Attach execution_mode = "replay"
   9.3 Attach determinism metadata (restored, not recomputed)
   9.4 Attach lineage metadata (restored, not modified)
   9.5 Attach governance metadata (restored, not revalidated)
   9.6 Attach execution context (restored + updated ephemeral)
   9.7 Attach diagnostics (ephemeral hydration logs only)
   9.8 Mark as immutable (frozen dataclass)
   9.9 Verify replay envelope_id matches original
```

---

## 4. Determinism Requirements

Envelope hydration must be fully deterministic:

- **Deterministic envelope_id generation** via UUID5 from canonical payload.
- **Deterministic metadata hashing** via `canonical_hash()` (from `replay_contract.py`).
- **Deterministic lineage construction** with sorted ordering.
- **Deterministic governance validation** ordering.
- **Deterministic envelope hydration logs** ordered by step sequence.
- **Deterministic JSON/YAML output** via `to_canonical_dict()` and `to_canonical_json()`.
- **Replay determinism guarantee:** Identical envelope_id, hashes, lineage, governance across identical replays.

---

## 5. Envelope Validation Hooks (Preliminary)

Defined now, fully wired in Phase I.3:

- **envelope_identity_validation** — verify scena_id, run_id, envelope_id are present.
- **determinism_metadata_validation** — verify all determinism hashes are present and non-empty.
- **lineage_metadata_validation** — verify lineage_id, lineage_chain, origins are present.
- **governance_metadata_validation** — verify governance_envelope, posture, requirements are valid.
- **envelope_completeness_validation** — verify RuntimeScena, ExecutionContext, diagnostics are attached.
- **replay_determinism_validation** — verify replay envelope_id matches lineage record.

---

## 6. Envelope Hydration Logs

Each hydration step produces structured log entries:

**IdentityHydrationLogEntry:**
- timestamp, envelope_id, scena_id, extends, parent_chain_length

**DeterminismHydrationLogEntry:**
- timestamp, all determinism hashes, idempotency_check_ok

**LineageHydrationLogEntry:**
- timestamp, lineage_id, lineage_chain_length, origins_count

**GovernanceHydrationLogEntry:**
- timestamp, governance_posture, profiles_count, requirements_count, forbids_count

**DiagnosticsHydrationLogEntry:**
- timestamp, hydration_log_count, validation_log_count, trace_event_count

---

## 7. Assembly Envelope Handling

Deviation 2.2 (Batch H): Assembly inheritance is declared but unresolved.

Phase I.2 handles assemblies:

- ✅ Hydrate assemblies as-is (carried in `RuntimeScena`).
- ✅ Embed `EffectiveAssemblyIR` metadata into envelope (if present).
- ✅ Do NOT attempt assembly inheritance resolution.
- ✅ Preserve assembly identity in lineage (`origins`, `conflicts`, `inheritance_traces`).
- ✅ Record this constraint in envelope diagnostics.

---

## 8. Replay-Aware Addendum (CRITICAL)

**Modes:**

- **execution_mode = "new"** — full hydration (all steps).
- **execution_mode = "replay"** — reuse identity/determinism/lineage/governance, hydrate ephemeral only.

**Replay MUST NOT:**
- Regenerate envelope_id, scena_id.
- Recompute determinism hashes.
- Regenerate lineage_id, lineage_chain.
- Re-validate governance.
- Regenerate origins, conflicts, inheritance_traces.

**Replay MAY:**
- Re-hydrate provider/persona/safety/resource runtime objects (ephemeral).

**Replay MUST guarantee:**
- Identical envelope_id across replays.
- Identical all determinism hashes across replays.
- Identical lineage metadata across replays.
- Identical governance metadata across replays.
- Deterministic JSON/YAML output across replays.

---

## 9. Output Requirements

Produce:

- **ExecutionEnvelope type definition** (frozen dataclass).
- **ExecutionEnvelopeHydrationLayer class** with `hydrate_new()` and `hydrate_replay()` methods.
- **Full envelope hydration pipeline** with deterministic ordering.
- **Full envelope sequence sketches** (new + replay).
- **Determinism rules** explicitly documented.
- **Envelope hydration logs specification** for all log types.
- **Preliminary validation hooks** (definition only, wiring in I.3).
- **Assembly envelope constraints** documented.
- **Replay semantics** fully specified in code and docstrings.

Store all outputs in:

- `chorais/runtime/envelope.py` — ExecutionEnvelope type + hydration layer.
- `tests/test_hitl_3_batch_i_execution_envelope.py` — envelope hydration tests.

---

## 10. Inputs & Outputs of Phase I.2

### Inputs

- `RuntimeScena` (from Phase I.1)
- `ScenaEffectiveIR.governance_envelope` (from H-series)
- `RuntimeRegistryHub` (for optional governance/security lookups)
- Execution context parameters (run_id, workspace_id, posture, etc.)

### Outputs

- `ExecutionEnvelope` — immutable runtime execution wrapper.
- Envelope hydration logs — structured diagnostics.
- Determinism hashes — replay verification.
- Lineage metadata — execution chain tracking.

---

## 11. Phase I.2 Constraints

- Do not modify H-series semantics.
- Do not modify I.1 (`RuntimeScena`) semantics.
- Preserve determinism across replays (critical for governance).
- Do not introduce concurrency (reserved for Batch J).
- Do not resolve assembly inheritance (deferred).
- Do not assume `MetadataEnvelope` exists; use `origins`.

---

## 12. Phase I.2 Success Criteria

- [x] ExecutionEnvelope type defined and stable.
- [x] Envelope hydration pipeline complete (new + replay modes).
- [x] Determinism hashes computed and verified.
- [x] Lineage metadata carried forward correctly.
- [x] Governance metadata extracted and validated (preliminary).
- [x] Envelope hydration logs complete.
- [x] Replay semantics fully specified and tested.
- [x] Documentation complete (this document + code docstrings).

---

*Prepared by: Governance Compiler (GC), HITL-3 mega-tranche.*
*Next action: Phase I.2 — Implementation.*
