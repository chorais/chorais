# Chorais Governance Model

Category: [Specifications](../README.md)
Related: [Runtime Overview](../../runtime/overview.md) | [Architecture](../../design/architecture/README.md)
Version: X.5.8.8
Status: Implemented

## Purpose
Define canonical governance merge and validation semantics for profiles, postures, governance blocks, and runtime admissibility handoff.

## Mermaid Diagram: Governance Merge Pipeline
```mermaid
flowchart TD
    A[Entity IR + profile refs] --> B[Resolve profile definitions]
    B --> C[Merge profile blocks in order]
    C --> D[Apply inline overrides]
    D --> E[Resolve posture]
    E --> F[Apply posture defaults]
    F --> G[Validate requires]
    G --> H[Validate forbids]
    H --> I[Validate compatibility]
    I --> J[Emit governance envelope]
```

## Gate-1 Preflight Validation (Load-Time)

Gate-1 validates only registry-loadable entities: persona and cluster.

Validation scope:
- Profile and posture reference existence
- Default profile availability
- Deterministic overlay merge precedence (scena > workspace > stdlib)

Entry points: chord.stdlib.loader.register_persona() and chord.stdlib.loader.merge_registry_overlay()

Failure semantics: Hard-stop with no partial registry entries; rollback on governance admission failure.

Assemblies, choruses, and scena are validated at EffectiveIR build time (Gate-2).

## Runtime Governance Handoff (X.5.8.0)

X.5.7 governance envelope remains authoritative for declared requirements.
X.5.8 runtime envelope becomes authoritative for execution allowances.

Handoff contract:
- Input: EffectiveIR governance envelope
- Runtime counterpart: Runtime Governance Envelope
- Admission rule: EffectiveIR.governance <= RuntimeGovernanceEnvelope
- Output: AdmissibilityResult (allowed + diagnostics)

## Runtime Ceilings vs Compile-Time Governance (X.5.8.2)

| Aspect | Compile-Time (X.5.7) | Runtime (X.5.8.2) |
|--------|----------------------|-------------------|
| **Constraint Type** | Governance blocks (identity, governance, behavioral, ethics, etc.) | Execution topology limits (recursion, concurrency, fan-out) |
| **Declaration** | Static governance fields in entity IR | RuntimeCeilings in RGE |
| **Enforcement** | At EffectiveIR build-time via posture requires/forbids | At scena entry via ceiling evaluation |
| **Examples** | risk_class, allow_unsafe, require_audit_logging | max_recursion_depth, max_persona_hops, max_active_tasks |
| **Failure Mode** | Hard-stop with GovernanceDiagnostic | Hard-stop with CeilingDiagnostic (stage="runtime_ceilings") |

The two layers work together:
- X.5.7 declares *what policies apply*
- X.5.8.2 enforces *how much resource execution may consume*

## Provider Capability Governance (X.5.8.3)

Runtime provider governance enforces compatibility at execution time:

| Surface | Runtime Field | Enforcement Stage |
|--------|---------------|-------------------|
| Provider | selected_provider | runtime_provider_capabilities |
| Model family/version | selected_model_family / selected_model_version | runtime_provider_capabilities |
| Tools | selected_tool_classes / selected_tool_capabilities | runtime_provider_capabilities |
| Memory | selected_memory_type | runtime_provider_capabilities |
| Embeddings | selected_embedding_provider | runtime_provider_capabilities |
| External APIs | selected_external_api_class | runtime_provider_capabilities |
| Plugin compatibility | selected_plugin_compatibility_class | runtime_provider_capabilities |

Override governance for provider capabilities follows runtime hierarchy:

Registry envelope ≥ Workspace defaults ≥ Scena overrides ≥ Operator overrides

Any runtime selection outside the effective envelope is a hard-stop violation.

## Runtime Governance Audit Surfaces (X.5.8.4)

Runtime governance now exposes first-class audit surfaces:
- RuntimeIdentityEnvelope: attribution boundary for each execution
- RuntimeAuditRecord: canonical admissibility + provider + ceiling + event payload
- ExecutionTraceGovernanceOverlay: trace-level governance context

Audit coverage requirements:
- all runtime diagnostics included in audit record events
- admissibility decisions are hash-linked to RGE and EffectiveIR
- operator overrides are explicitly attributed and evented
- provider selections are always logged when evaluation runs

## Ownership Transfer and Identity Model (X.5.8.5)

Authoritative runtime identity model:
- initiator_identity (immutable): who caused scena creation
- owner_identity (mutable): accountable owner; transferable via governance event
- effective_execution_identity (configurable): identity performing actions on behalf of owner

Ownership transfer semantics:
- ownership transfer is governance event (not operational)
- owner_identity is updated and audited
- admissibility is re-run after transfer
- if new owner is non-admissible, execution fails as fatal governance failure

## Mermaid Diagram: Ownership & Execution Identity Audit

```mermaid
flowchart LR
    OWNER[Owner Identity]
    EXEC[Execution Identity]
    ACT[Runtime Action]
    AUDIT[Audit Record]

    OWNER --> ACT
    EXEC --> ACT
    ACT --> AUDIT
```

## Implementation Reference (X.5.8.1-X.5.8.3)

**Python Module**: `chorais.runtime.admissibility`
- `RuntimeAdmissibilityEngine.evaluate_admissibility()`: Core evaluation entrypoint
- 7-step algorithm implemented: governance blocks → posture → ceilings → providers → overrides
- All diagnostics scoped to stage "runtime_admissibility"

## Cross-Links
- Chord governance blocks: [docs/specs/chord/chord-governance-blocks.md](../chord/chord-governance-blocks.md)
- Chord profiles and postures: [docs/specs/chord/chord-profiles-and-postures.md](../chord/chord-profiles-and-postures.md)
- Runtime governance envelope: [docs/specs/runtime/governance-runtime-envelope.md](../runtime/governance-runtime-envelope.md)
- Runtime admissibility: [docs/specs/runtime/runtime-admissibility.md](../runtime/runtime-admissibility.md)
- Failure semantics: [docs/specs/chorais/chorais-governance-failure-semantics.md](chorais-governance-failure-semantics.md)

## Acceptance Criteria

- Runtime handoff contract from EffectiveIR to runtime governance is explicit.
- Admission relation is documented in this model.
- Gate boundaries remain clear and unchanged from X.5.7.9 tightening.

## X.5.8.8 Reconciliation Notes

- Runtime governance closure is anchored to execution-driven behavior tests and not only fixture parity checks.
- Step 1 governance-block checks and Step 2 posture checks are implemented in `RuntimeAdmissibilityEngine`.
