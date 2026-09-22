# Governance Runtime Envelope

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Scena Runtime Pipeline](../../scena/runtime_pipeline.md)
Version: X.5.8.8
Status: Implemented

## Purpose
Define the Runtime Governance Envelope (RGE), Runtime Identity Envelope (RIE), and Runtime Audit Record (RAR) as the canonical execution-time governance contract.

## Runtime Governance Envelope (RGE)

```text
RuntimeGovernanceEnvelope {
	runtime_version: str
	ceilings: RuntimeCeilings
	provider_capabilities: ProviderCapabilityEnvelope
	workspace_defaults: WorkspaceRuntimeDefaults
	scena_overrides: ScenaRuntimeOverrides
	operator_overrides: OperatorRuntimeOverrides
	audit: RuntimeAuditMetadata
}
```

## Runtime Identity Envelope (RIE)

```text
RuntimeIdentityEnvelope {
	execution_id: str
	scena_id: str
	workspace_id: str
	operator_id: str | None
	persona_id: str | None
	cluster_id: str | None
	assembly_id: str | None
	chorus_id: str | None
	timestamp_started: datetime
}
```

Identity invariants:
- execution_id is deterministic UUIDv5 derived from scena_id + effective_ir_hash only. It must NOT depend on timestamp_started (a per-execution wall-clock value), because a deterministic execution_id must be reproducible across executions. (Corrected in Batch J.0-REMEDIATION: the former `scena_id + timestamp_started + effective_ir_hash` derivation was contradictory — a UUIDv5 derived from a per-execution timestamp cannot be deterministic.)
- initiator_identity is immutable across execution lifecycle.
- owner_identity is mutable through ownership transfer events.
- effective_execution_identity is configurable but always acts on behalf of owner_identity.
- operator_id is present only when operator override is used.
- persona/cluster/assembly/chorus IDs align to IR dependency graph propagation.
- timestamp_started is UTC and is reused by audit surfaces.

## Scena Restart, Lowering, and Identity Continuity (X.5.8.5)

- Restart requires re-validation of owner_identity and effective_execution_identity.
- initiator_identity remains unchanged during restart and ownership transfer.
- Permission drift checks run at restart for:
	- owner/effective identity permissions
	- workspace governance envelope version
	- provider capability envelope version
	- scena override version
- Scena lowering is detected when runtime governance envelope tightens after stasis.
- If lowered envelope cannot satisfy EffectiveIR requirements, execution fails with fatal runtime failure.

## Runtime Audit Record (RAR)

```text
RuntimeAuditRecord {
	execution_id: str
	rge_hash: str
	effective_ir_hash: str
	admissibility: AdmissibilityResult
	provider_selection: ProviderSelectionRecord
	ceiling_state: CeilingStateRecord
	identity: RuntimeIdentityEnvelope
	events: List[RuntimeAuditEvent]
}
```

RAR is the canonical audit object for each execution attempt.

## Mermaid Diagram: Runtime Audit Record Structure
```mermaid
flowchart TD
    RAR[Runtime Audit Record]
    ID[Runtime Identity Envelope]
    RGE[Runtime Governance Envelope Hash]
    IRH[EffectiveIR Hash]
    ADM[Admissibility Result]
    PROV[Provider Selection]
    CEIL[Ceiling State]
    EV[Events]

    RAR --> ID
    RAR --> RGE
    RAR --> IRH
    RAR --> ADM
    RAR --> PROV
    RAR --> CEIL
    RAR --> EV
```

## Runtime Merge Hierarchy

```text
Registry ceilings (global max)
	↓
Workspace defaults (org-level)
	↓
Scena overrides (execution-level)
	↓
Operator overrides (emergency only)
```

## Provider Capability Envelope Definition

```text
ProviderCapabilityEnvelope {
	allowed_providers: List[str]
	allowed_model_families: List[str]
	allowed_model_versions: List[str]
	allowed_tool_classes: List[str]
	allowed_tool_capabilities: List[str]
	allowed_memory_types: List[str]
	allowed_embedding_providers: List[str]
	allowed_external_api_classes: List[str]
	allowed_plugin_compatibility_classes: List[str]
}
```

Provider capability invariants:
- All fields are required.
- Empty list means no capability allowed for that category.
- Values are deterministic and sorted after merge.
- Effective runtime capabilities must satisfy scena overrides <= workspace defaults <= registry envelope.

## Identity Propagation and Audit Surfaces

- Identity propagates from persona/cluster through assembly to chorus and scena.
- Operator identity is attached only for operator override executions.
- RGE hash and EffectiveIR hash are emitted in all trace overlays.
- Audit events are deterministic and JSON serializable.

## Cross-Links
- Runtime admissibility contract: [docs/specs/runtime/runtime-admissibility.md](runtime-admissibility.md)
- Runtime ceilings structure: [docs/specs/runtime/runtime-ceilings.md](runtime-ceilings.md)
- Execution model runtime section: [docs/specs/chorais/chorais-execution-model.md](../chorais/chorais-execution-model.md)
- Governance model runtime section: [docs/specs/chorais/chorais-governance-model.md](../chorais/chorais-governance-model.md)

## Acceptance Criteria

- RGE, RIE, and RAR structures are defined.
- Runtime audit record structure diagram is present.
- Identity and audit propagation contract is documented.
- Contract is compatible with runtime admissibility and trace overlays.

## X.5.8.8 Reconciliation Notes

- Runtime admissibility Step 1 and Step 2 are now implemented in code, not placeholders.
- Runtime behavior is now validated by execution-driven golden tests, not fixture parity alone.
- Determinism under concurrent execution is covered by dedicated runtime validation tests.
