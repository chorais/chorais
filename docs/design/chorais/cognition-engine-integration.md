# CCE Integration Contracts

## Runtime Implementation Status
- CCE is not yet implemented.
- This document defines authoritative integration contracts for Sutarti, Chord, and Chorais governance.

## Integration Overview
CCE sits between declarative cognition contracts and executable runtime flows. It receives normalized invocation context, produces deterministic cognition outputs, and returns envelope-ready payloads with governance and trace metadata.

Integration surfaces:
1. Sutarti execution engine invokes CCE as reasoning runtime component.
2. Chord pipelines invoke CCE as persona-aware or ensemble-aware stage.
3. Chorais governance consumes CCE metadata for gate decisions and audits.

## Sutarti -> CCE Invocation Contract

### Invocation Function (logical)
`run_cognition(context, persona_ids, cluster_ids, mode)`

### Required Inputs
- `context.execution_id`: stable ID for deterministic trace linking.
- `context.request_id`: request correlation ID.
- `context.input_payload`: normalized execution payload.
- `context.governance.profile_id`: governance profile required for policy checks.
- `persona_ids`: ordered persona IDs.
- `cluster_ids`: ordered clusters (optional in persona-only mode).
- `mode`: `persona_only`, `ensemble`, or `cluster_pipeline`.

### Optional Inputs
- `context.user_intent` (or binder resolves it)
- `context.risk_level` (or binder computes it)
- `context.cluster_type`
- `routing_metadata`

### Sutarti Adapter Responsibilities
- Project incoming execution envelope payload into CCE `ExecutionContext`.
- Ensure governance metadata contains at least `profile_id`.
- Forward deterministic seed and routing metadata unchanged.
- Convert CCE exceptions into Sutarti canonical error envelope.

## CCE -> Sutarti Response Contract
CCE returns envelope-safe payload and metadata.

### Result Envelope Projection

```json
{
  "kind": "cognition.result",
  "execution_id": "<execution-id>",
  "request_id": "<request-id>",
  "output": {
    "type": "persona_output|filtered_output|adjudication|cluster_unified_output|persona_output_list",
    "payload": {"...": "..."}
  },
  "metadata": {
    "cognition": {
      "personas_executed": ["..."],
      "clusters_executed": ["..."],
      "effective_weights": {"persona_id": {"weight_key": 0.0}},
      "behaviour_modes": {"persona_id": ["mode_a", "mode_b"]},
      "consensus": {
        "applied": true,
        "aggregation_mode": "weighted_majority",
        "veto_triggered": false,
        "dissent_ratio": 0.0
      },
      "metadata_propagation": {
        "strategy": "quality_matrix",
        "preserved_fields": ["..."],
        "dropped_fields": ["..."]
      },
      "governance": {
        "profile_id": "default",
        "authority_decision": "allow|deny|escalate",
        "veto": false,
        "escalation": null
      },
      "trace_ref": "sha256:<hash>",
      "trace_event_count": 0
    }
  },
  "routing": {
    "mode": "ensemble",
    "cluster_path": ["outcome_reviewer", "synthesiser"]
  }
}
```

## Chord Pipeline -> CCE Contract

### Invocation Modes
1. Persona node invocation:
   - Single persona execution.
2. Ensemble invocation:
   - Multiple persona execution + consensus.
3. Cluster pipeline invocation:
   - Persona outputs fed into cluster stages.

### Chord Adapter Responsibilities
- Validate required node fields before CCE call.
- Pass explicit persona/cluster IDs in deterministic order.
- Preserve node-level routing metadata and attach to `ExecutionContext.routing_metadata`.
- Accept CCE structured outputs without lossy coercion.

### CCE Guarantees to Chord
- Returns output matching declared cluster/persona output contracts.
- Emits deterministic metadata for downstream deterministic passes.
- Emits structured error envelopes for deterministic failure branches.

## Chorais Governance Read Contract
Governance systems read CCE metadata at:
`metadata.cognition.governance`

### Required Governance Metadata Fields
- `profile_id: str`
- `authority_decision: allow|deny|escalate`
- `boundary_checks: list[str]`
- `interaction_rights_checks: list[str]`
- `conditional_veto_applied: bool`
- `escalation_target: str | null`
- `governance_rule_ids: list[str]`

### Governance Consumption Rules
- `deny` must block final output emission.
- `escalate` must route to configured escalation handler.
- `allow` permits output finalization.

## Metadata Propagation Rules

### Persona Output Metadata
- Must include required fields dictated by persona config `metadata_requirements`.
- Missing required metadata yields `MetadataPropagationError`.

### Cluster Propagation
- Apply in this exact sequence:
1. normalize metadata keys
2. preserve declared fields
3. drop declared fields
4. merge remaining fields using strategy

### Merge Strategy Contracts
- `none`: no merge; metadata remains per-candidate only.
- `quality_matrix`: matrix keyed by candidate persona ID and quality score dimensions.
- `conflict_matrix`: contradiction pair matrix.
- `decision_matrix`: vote/decision table for arbitration outputs.
- `compatibility_map`: compatibility graph for synthesis.

## Trace Embedding Rules

### Trace Capture
- Every stage transition and subsystem decision emits a `TraceEvent`.
- Event indices must be monotonically increasing from 0.

### Trace Embedding in Envelopes
- Embed compact refs in metadata:
  - `trace_ref` (hash)
  - `trace_event_count`
  - `trace_stage_sequence`
- Full trace payload may be embedded if route requests `include_full_trace=true`.

### Canonical Hashing
- Canonical JSON serialization.
- Hash algorithm: SHA-256.
- Hash input: ordered event list only (no process-local IDs).

## Error Propagation Rules

### CCE Internal Error -> Integration Error Code Mapping
- `SchemaViolation` -> `cognition.schema_violation`
- `IOConstraintViolation` -> `cognition.io_constraint_violation`
- `MultiplicityViolation` -> `cognition.multiplicity_violation`
- `IntentBindingError` -> `cognition.intent_binding_error`
- `RiskComputationError` -> `cognition.risk_computation_error`
- `WeightCompositionError` -> `cognition.weight_composition_error`
- `BehaviourTriggerError` -> `cognition.behaviour_trigger_error`
- `EpistemicOperationViolation` -> `cognition.epistemic_operation_violation`
- `ConsensusComputationError` -> `cognition.consensus_computation_error`
- `GovernanceViolation` -> `cognition.governance_violation`
- `MetadataPropagationError` -> `cognition.metadata_propagation_error`
- `HookExecutionError` -> `cognition.hook_execution_error`
- `MemoryScopeError` -> `cognition.memory_scope_error`
- `SignalDispatchError` -> `cognition.signal_dispatch_error`
- `PromptBuildError` -> `cognition.prompt_build_error`
- `TraceIntegrityError` -> `cognition.trace_integrity_error`
- `DeterminismViolation` -> `cognition.determinism_violation`

### Error Envelope Shape

```json
{
  "kind": "cognition.error",
  "execution_id": "<execution-id>",
  "request_id": "<request-id>",
  "error": {
    "code": "cognition.governance_violation",
    "message": "...",
    "stage": "stage_5_governance_finalisation",
    "subsystem": "governance_arbiter",
    "details": {"...": "..."}
  },
  "metadata": {
    "trace_ref": "sha256:<hash>",
    "deterministic": true
  }
}
```

### Error Determinism Rules
- Error codes must be stable constants.
- Error detail maps sorted by key before serialization.
- Diagnostic lists sorted by deterministic comparator.

## Versioning and Compatibility
- Integration contract version: `cce.integration.v1`.
- Backward-compatible additions must be additive only.
- Any field removal or semantic change requires version bump.

## Integration Compliance Checklist
- Sutarti adapter passes governance profile metadata.
- Chord adapter preserves deterministic order for persona/cluster IDs.
- CCE returns deterministic trace refs and governance metadata.
- Error envelopes map from CCE exceptions using canonical codes.
- Metadata propagation strategies are applied in canonical sequence.
