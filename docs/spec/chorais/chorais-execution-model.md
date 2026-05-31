# Chorais Execution Model

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Architecture](../../design/architecture/README.md)
Version: X.5.8.8
Status: Implemented

## Purpose
Define execution-stage model boundaries and where governance-admissible artifacts enter runtime planning.

## Mermaid Diagram: Posture Validation Pipeline
```mermaid
flowchart TD
    A[Resolved merged blocks] --> B[Apply defaults]
    B --> C[Check requires]
    C --> D[Check forbids]
    D --> E[Check compatibility]
    E --> F[Admissible entity]
```

## Governance Validation Gate Boundaries

**Gate-1 (Load-Time Preflight):**
- Scope: Persona and Cluster only (registry-loadable entities)
- Validates: Profile/posture reference existence; default profile availability
- Entry: Registry loader (chord.stdlib.loader)
- Failure: Hard-stop with rollback; no partial registry entries

**Gate-2 (EffectiveIR Construction):**
- Scope: All entities including Assembly, Chorus, Scena
- Validates: Form/shape validation; posture constraint checks (requires/forbids); compatibility checks
- Entry: EffectiveIR builder (chord.ir.effective_builder)
- Failure: Hard-stop with no partial EffectiveIR output

This two-gate design ensures:
1. Load-time validation is minimal (reference existence only)
2. EffectiveIR construction validates deterministic merge and constraint satisfaction
3. Runtime governance enforcement can assume valid EffectiveIR governance envelopes

## Runtime Governance Section (X.5.8.0)

Runtime execution consumes an Execution Context Envelope (ECE) at scena entry:

1. Resolve Runtime Governance Envelope from runtime merge hierarchy.
2. Pair resolved RGE with EffectiveIR governance envelope.
3. Evaluate admissibility (EffectiveIR.governance <= RGE).
4. If admissible, continue to execution planning.
5. If denied, hard-stop before execution.

## Runtime Ceiling Enforcement (X.5.8.2)

During Step 3 (admissibility evaluation), the Runtime Admissibility Engine calls the **Ceiling Evaluation Engine** to enforce all 8 safety limits:
- Recursion depth (personality call chains)
- Persona hop count (persona→persona transitions)
- Cluster fan-out (personas/clusters spawned)
- Assembly depth (assembly nesting)
- Chorus concurrency (parallel assemblies)
- Scena parallelism (parallel choruses)
- Active task count (simultaneous tasks)
- Spawned persona/cluster counts (cumulative)

Violation of any ceiling results in hard-stop denial before execution commences.

**Reference**: [docs/specs/runtime/runtime-ceilings.md](../runtime/runtime-ceilings.md)

## Provider Selection Gating (X.5.8.3)

During Step 4 (admissibility evaluation), the Runtime Admissibility Engine calls the **Provider Capability Evaluation Engine** to enforce provider selection constraints:
- Selected provider must be allowed
- Selected model family/version must be allowed
- Selected tool classes/capabilities must be allowed
- Selected memory type must be allowed
- Selected embedding provider must be allowed
- Selected external API class must be allowed
- Selected plugin compatibility class must be allowed

Any provider capability violation results in hard-stop denial before execution.

**Reference**: [docs/specs/runtime/runtime-ceilings.md](../runtime/runtime-ceilings.md)

## Runtime Identity Model (X.5.8.4)

Each execution attempt binds to RuntimeIdentityEnvelope:
- execution_id (deterministic UUIDv5)
- scena_id, workspace_id
- operator_id when override is used
- persona_id, cluster_id, assembly_id, chorus_id via propagation
- timestamp_started (UTC)

Identity metadata is attached before admission and reused through runtime traces and audit logs.

## Runtime Audit Flow (X.5.8.4)

RAE emits RuntimeAuditRecord and ordered RuntimeAuditEvent sequence for each execution attempt.
Provider and ceiling subsystems emit their violation events into the same stream.

## Runtime Failure and Stasis Semantics (X.5.8.5)

Runtime outcomes are classified into:
- Governance failures: fatal, non-recoverable, hard-stop
- Operational failures: retryable with deterministic backoff
- Stasis states: paused, not failed, resume only after restart admissibility

Invariant split (X.5.8.8):
- Governance failures are always hard-stop and non-retryable.
- Operational failures may enter bounded stasis and retry.

Operational events must not force full scena replay when restartable state is available.

## Restart Pipeline (X.5.8.5)

Restart from stasis executes deterministic pipeline:
1. identity re-validation
2. permission drift detection
3. restart admissibility check
4. resume or fatal abort

## Mermaid Diagram: Identity-Aware Restart Flow

```mermaid
flowchart TD
    STASIS[Scena in Stasis]
    RESTART[Restart Triggered]
    IDCHECK[Identity Re-Validation]
    PERM[Permission Drift Check]
    ADM[Re-Admissibility Check]
    OK[Resume Execution]
    FAIL[restart_authorisation_level_changed]

    STASIS --> RESTART --> IDCHECK --> PERM --> ADM
    ADM -->|Admissible| OK
    ADM -->|Not Admissible| FAIL
```

## Mermaid Diagram: Runtime Entry Gate
```mermaid
flowchart TD
    A[Scena EffectiveIR] --> B[Resolve Runtime Governance Envelope]
    B --> C[Construct Execution Context Envelope]
    C --> D[Run Admissibility Check]
    D -->|allowed| E[Proceed to Runtime Planning]
    D -->|denied| F[Hard-stop with Governance Diagnostics]
```

## Implementation Reference (X.5.8.1)

**Python Module**: `chorais.runtime.admissibility`
- `RuntimeAdmissibilityEngine`: Main engine class with `evaluate_admissibility()` method
- `ExecutionContextEnvelope`: Bundles RGE + EffectiveIR governance + admissibility result
- `AdmissibilityResult`: Result contract with allowed, reasons, envelope_hash, evaluated_at

## Cross-Links
- IR dependency graph: [docs/architecture/ir-dependency-graph.md](../../architecture/ir-dependency-graph.md)
- Governance model: [docs/specs/chorais/chorais-governance-model.md](chorais-governance-model.md)
- Runtime governance envelope: [docs/specs/runtime/governance-runtime-envelope.md](../runtime/governance-runtime-envelope.md)
- Runtime admissibility contract: [docs/specs/runtime/runtime-admissibility.md](../runtime/runtime-admissibility.md)

## Acceptance Criteria

- Runtime governance entry gate is defined.
- ECE handoff contract is documented.
- Denied admission path is explicitly hard-stop.
- Runtime entry diagram is present.
