# Runtime Admissibility — X.5.8.8

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.5.8.8
Status: Implemented

## Purpose
Implement the **Runtime Admissibility Engine (RAE)** — the component responsible for determining whether an entity may execute under a given Runtime Governance Envelope.

This is the runtime equivalent of X.5.7.3 + X.5.7.7a (compile-time governance validation), extended for execution-time context with ceilings, provider capabilities, overrides, and audit surfaces.

---

## Execution Context Envelope (ECE)

```python
@dataclass(slots=True)
class ExecutionContextEnvelope:
    """Pairing of governance structures for runtime admission decision."""
    rge: RuntimeGovernanceEnvelope           # Runtime policy (allowances)
    effective_ir_governance: GovernanceEnvelopeIR  # EffectiveIR requirements
    admissibility: AdmissibilityResult       # Admission decision + diagnostics
```

The ECE bundles:
- **RGE**: Runtime allowances, computed by merging Registry → Workspace → Scena → Operator policies
- **EffectiveIR governance**: Compiled entity requirements, validated at build-time
- **Admissibility decision**: Result of comparing requirements against allowances

---

## Admissibility Result Contract

```python
@dataclass(slots=True)
class AdmissibilityResult:
    allowed: bool                                    # true = allowed, false = deny
    reasons: list[GovernanceDiagnostic]             # Why allowed/denied (empty if allowed)
    envelope_hash: str                              # Deterministic hash for audit/replay
    evaluated_at: datetime                          # UTC timestamp of evaluation
```

### allowed
- `true` → execution may proceed
- `false` → execution must abort

### reasons
Structured diagnostics (same schema as X.5.7):
- code: e.g., "runtime_admissibility.scena_override_exceeds_workspace"
- stage: "runtime_admissibility"
- source_file: "<runtime>"
- source_span: "<runtime>"
- entity_kind, entity_name_version, profiles, posture_ref, details

### envelope_hash
Deterministic SHA256 hash of (EffectiveIR.governance, RGE) for audit trail and replay identification.

### evaluated_at
UTC timestamp of evaluation, used for timing and causality tracking.

---

## Core Admissibility Rule

An entity may execute only if:

$$\text{EffectiveIR.governance} \leq \text{RGE}$$

Where ≤ means:
- Every required field in EffectiveIR is allowed by RGE
- No forbidden field is present
- Posture requirements are satisfied at runtime
- Values do not exceed RGE ceilings
- Provider capabilities match declared needs

---

## Admissibility Algorithm: 7-Step Pipeline

### Step 1: Compare Governance Blocks
For each governance block (identity, governance, behavioral, lifecycle, forensics, ethics, compatibility, metadata), check:

$$\text{EffectiveIR.block} \leq \text{RGE.block}$$

Rules:
- Every required field in EffectiveIR must be allowed by RGE
- No forbidden field is present
- Values do not exceed ceilings

**Status**: Implemented and enforced in X.5.8.8.

**Diagnostic codes**:
- `runtime_admissibility.governance_block_key_invalid`
- `runtime_admissibility.governance_block_value_null`
- `runtime_admissibility.governance_block_requirement_exceeds_provider_capabilities`

### Step 2: Check Posture Requirements
Posture requirements must be satisfied exactly as at compile-time.

If posture requires `governance.risk_class = "high"` and RGE only allows `"medium"` → **deny**

**Status**: Implemented and enforced in X.5.8.8.

**Diagnostic code**: `runtime_admissibility.posture_requirement_violation`

### Step 3: Check Runtime Ceilings
Verify that entity requirements (recursion depth, concurrency, fan-out, etc.) do not exceed RGE ceilings via the Ceiling Evaluation Engine (X.5.8.2):

$$\text{EffectiveIR.ceilings} \leq \text{RGE.ceilings}$$

Example: If execution context has `recursion_depth = 15` but RGE.ceilings.max_recursion_depth = 10 → **deny**

**Status**: ✅ Fully implemented in X.5.8.2 (CeilingEvaluationEngine with 8 checks)

**Diagnostic codes**: 
- `runtime_ceilings.recursion_depth_exceeded`
- `runtime_ceilings.persona_hops_exceeded`
- `runtime_ceilings.cluster_fanout_exceeded`
- `runtime_ceilings.assembly_depth_exceeded`
- `runtime_ceilings.chorus_concurrency_exceeded`
- `runtime_ceilings.scena_parallelism_exceeded`
- `runtime_ceilings.active_task_count_exceeded`
- `runtime_ceilings.spawned_personas_exceeded`
- `runtime_ceilings.spawned_clusters_exceeded`

**Reference**: [docs/specs/runtime/runtime-ceilings.md](runtime-ceilings.md)

### Step 4: Check Provider Capability Envelope
Verify that entity's provider requirements are satisfied by RGE:

- `EffectiveIR.providers ⊆ RGE.allowed_providers`
- `EffectiveIR.model_families ⊆ RGE.allowed_model_families`
- `EffectiveIR.model_versions ⊆ RGE.allowed_model_versions`
- `EffectiveIR.tool_classes ⊆ RGE.allowed_tool_classes`
- `EffectiveIR.tool_capabilities ⊆ RGE.allowed_tool_capabilities`
- `EffectiveIR.memory_types ⊆ RGE.allowed_memory_types`
- `EffectiveIR.embedding_providers ⊆ RGE.allowed_embedding_providers`
- `EffectiveIR.external_api_classes ⊆ RGE.allowed_external_api_classes`
- `EffectiveIR.plugin_compatibility_classes ⊆ RGE.allowed_plugin_compatibility_classes`

**Status**: ✅ Fully implemented in X.5.8.3 (ProviderCapabilityEvaluationEngine with 9 checks)

**Diagnostic codes**:
- `runtime_provider_capabilities.provider_not_allowed`
- `runtime_provider_capabilities.model_family_not_allowed`
- `runtime_provider_capabilities.model_version_not_allowed`
- `runtime_provider_capabilities.tool_class_not_allowed`
- `runtime_provider_capabilities.tool_capability_not_allowed`
- `runtime_provider_capabilities.memory_type_not_allowed`
- `runtime_provider_capabilities.embedding_provider_not_allowed`
- `runtime_provider_capabilities.external_api_class_not_allowed`
- `runtime_provider_capabilities.plugin_compatibility_class_not_allowed`

**Reference**: [docs/specs/runtime/runtime-ceilings.md](runtime-ceilings.md)

### Step 5: Check Scena Overrides
Scena overrides must not exceed workspace defaults or registry ceilings.

Example: If workspace default is `recursion_depth_max = 8` and scena tries to override to `10` → **deny**

**Status**: Framework implemented; validation in place

**Diagnostic code**: `runtime_admissibility.scena_override_exceeds_workspace`

### Step 6: Check Operator Overrides
Operator overrides must not exceed registry ceilings (hardest constraint).

All operator overrides are logged in audit metadata.

Example: If registry ceiling is `concurrency_max = 100` and operator tries to override to `150` → **deny**

**Status**: Framework implemented; validation in place

**Diagnostic code**: `runtime_admissibility.operator_override_exceeds_registry`

### Step 7: Produce AdmissibilityResult
- If any step produced diagnostics → `allowed = false`, include all diagnostics
- If all steps passed → `allowed = true`, `reasons = []`
- Compute envelope_hash for audit
- Set evaluated_at to current UTC time

## Runtime Audit Integration (X.5.8.4)

RAE emits deterministic runtime audit artifacts per evaluation:

- RuntimeIdentityEnvelope (execution attribution)
- RuntimeAuditRecord (canonical audit object)
- ExecutionTraceGovernanceOverlay (trace-level governance context)

The audit record includes:
- rge_hash
- effective_ir_hash
- admissibility decision and diagnostics
- provider selection record
- ceiling state record
- ordered runtime audit events

Required audit event types:
- admissibility_pass
- admissibility_fail
- provider_selected
- provider_capability_violation
- ceiling_violation
- operator_override_used
- execution_started
- execution_finished
- execution_aborted
- trace_emitted

## Restart Admissibility (X.5.8.5)

Restart from stasis requires identity-aware re-admissibility:

```text
EffectiveIR.governance <= RuntimeGovernanceEnvelope
AND
owner_identity is admissible
AND
effective_execution_identity is admissible
```

If restart re-admissibility fails due to permission drift or identity invalidation, emit fatal runtime failure:

```text
code: "RESTART_AUTHORIZATION_LEVEL_CHANGED"

## Invariant Split (X.5.8.8)

- Governance failures are hard-stop, fatal, and non-retryable.
- Operational failures are retryable and may enter bounded stasis with deterministic backoff.
- Restart must re-run admissibility before resuming stasis workloads.
stage: "runtime_failure"
fatal: true
```

This failure is governance-class and non-retryable.

---

## Mermaid Diagram: Admissibility Pipeline

```mermaid
flowchart TD
    IR[EffectiveIR Governance Envelope]
    RGE[Runtime Governance Envelope]

    STEP1["Step 1: Compare Governance Blocks<br/>(identity, governance, behavioral, ...)"]
    STEP2["Step 2: Check Posture Requirements<br/>(satisifed at runtime)"]
    STEP3["Step 3: Check Runtime Ceilings<br/>(recursion, concurrency, fan-out, ...)"]
    STEP4["Step 4: Check Provider Capabilities<br/>(providers, models, tools, memory)"]
    STEP5["Step 5: Check Scena Overrides<br/>(≤ workspace defaults)"]
    STEP6["Step 6: Check Operator Overrides<br/>(≤ registry ceilings)"]
    
    AGGREGATE["Aggregate Violations"]
    RESULT["AdmissibilityResult<br/>(allowed, reasons, hash, timestamp)"]

    IR --> STEP1
    RGE --> STEP1

    STEP1 --> STEP2 --> STEP3 --> STEP4 --> STEP5 --> STEP6 --> AGGREGATE --> RESULT
```

---

## Mermaid Diagram: Runtime Failure Propagation

```mermaid
flowchart LR
    FAIL["Admissibility Failure<br/>(allowed=false)"]
    ABORT["Abort Execution<br/>(hard-stop)"]
    TRACE["Emit Runtime Diagnostics<br/>(reasons list)"]
    AUDIT["Record in Audit Log<br/>(envelope_hash, timestamp)"]

    FAIL --> ABORT
    FAIL --> TRACE
    FAIL --> AUDIT
    
    ABORT -.-> END["Execution Blocked"]
    TRACE -.-> END
    AUDIT -.-> END
```

## Mermaid Diagram: Audit Event Flow

```mermaid
flowchart LR
    START[Execution Started]
    ADM[Admissibility Check]
    PASS[Admissible]
    FAIL[Not Admissible]
    EXEC[Execution]
    END[Execution Finished]
    ABORT[Execution Aborted]

    START --> ADM
    ADM --> PASS --> EXEC --> END
    ADM --> FAIL --> ABORT
```

## Mermaid Diagram: Failure Taxonomy

```mermaid
flowchart TD
    FAIL[Runtime Failure]
    GOV[Governance Failure]
    OP[Operational Failure]
    STASIS[Stasis State]

    FAIL --> GOV
    FAIL --> OP
    FAIL --> STASIS
```

---

## Diagnostic Requirements

**Stage field**: All runtime admissibility diagnostics must set `stage = "runtime_admissibility"`

**Source metadata**: Set to sentinel values when unavailable:
- `source_file = "<runtime>"`
- `source_span = "<runtime>"`

**Determinism**: All diagnostics must be deterministic and reproducible given the same (EffectiveIR.governance, RGE) pair.

**Auditability**: envelope_hash enables replay and causality tracking.

**Hard-stop semantics**: Admissibility denial prevents all execution; no degradation or fallback modes (mirrors X.5.7.7a).

---

## Integration Points

### X.5.8.2 — Runtime Ceilings
Implements Step 3 ceiling checks; RAE calls ceiling subsystem.

### X.5.8.3 — Provider Capability Matching
Implements Step 4 provider checks; RAE calls provider subsystem.

### X.5.8.4 — Runtime Identity Propagation
Implements identity block comparison and runtime principal enforcement.

### X.5.8.5 — Failure Semantics Expansion
Implements Step 2 posture requirements and extended failure classes.

---

## Cross-Links
- Runtime envelope structure: [docs/specs/runtime/governance-runtime-envelope.md](governance-runtime-envelope.md)
- Runtime ceilings structure: [docs/specs/runtime/runtime-ceilings.md](runtime-ceilings.md)
- Execution model runtime stage: [docs/specs/chorais/chorais-execution-model.md](../chorais/chorais-execution-model.md)
- Governance model runtime comparison: [docs/specs/chorais/chorais-governance-model.md](../chorais/chorais-governance-model.md)
- Failure semantics runtime section: [docs/specs/chorais/chorais-governance-failure-semantics.md](../chorais/chorais-governance-failure-semantics.md)
- IR dependency graph runtime propagation: [docs/architecture/ir-dependency-graph.md](../../architecture/ir-dependency-graph.md)

---

## Acceptance Criteria

✅ **Engine**
- RuntimeAdmissibilityEngine implemented with evaluate_admissibility() entrypoint
- All 7 steps implemented (Steps 3-4 and 5-6 with framework for deferred enforcement)
- Deterministic evaluation

✅ **Structures**
- ExecutionContextEnvelope contract defined
- AdmissibilityResult contract defined with allowed, reasons, envelope_hash, evaluated_at
- RuntimeGovernanceEnvelope, RuntimeCeilings, ProviderCapabilityEnvelope structures defined

✅ **Diagnostics**
- Diagnostics set stage = "runtime_admissibility"
- Source metadata set to "<runtime>" placeholders
- Envelope hash computed deterministically
- All violations collected and returned in reasons list

✅ **Documentation**
- Algorithm fully specified with 7 steps
- Two Mermaid diagrams (pipeline + failure propagation) included
- Integration points documented for X.5.8.2-X.5.8.5
- Cross-links established

✅ **Audit**
- envelope_hash enables replay and audit trail
- evaluated_at timestamp recorded
- All diagnostic codes consistent with governance.* namespace convention

✅ **Readiness**
- X.5.8.2 (ceilings), X.5.8.3 (providers), X.5.8.4 (identity), X.5.8.5 (posture) can now plug enforcement logic into RAE steps

## Publication Cross-Links
- Publication bundle: `fugue_docs/specs/chord/chord-documentation-publication-bundle-xm6.md`
- Publication drift report: `fugue_docs/specs/chord/chord-documentation-drift-report-xm6.md`
