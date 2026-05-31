# X.8.2.I — Evaluator Integration with Runtime Registry Hub

Category: [Governance](README.md)
Related: [ADRs](../adr/README.md) | [Specifications](../spec/README.md)
Status: Accepted
Date: 2026-04-15
Depends on: X.8.2.0, X.8.2.A, X.8.2.B, X.8.2.C, X.8.2.D, X.8.2.E, X.8.2.F, X.8.2.G, X.8.2.H, X.8.1.K, X.8.1.L, X.8.1.M, X.8.1.N, ADR-0058

## Objective
Make the X.8.2 evaluator pipeline authoritative at runtime by integrating it into the RuntimeRegistryHub and the scena lifecycle boundaries that depend on hub-mediated registry state.

This ticket codifies where evaluator execution occurs, what deterministic inputs are constructed, how blocking semantics propagate, and how evaluator traces and diagnostics are recorded.

## GC Implementation Requirement
GC must actively implement this ticket in code by delivering:
- authoritative evaluator invocation on `RuntimeRegistryHub.get_entry(...)`
- hub-owned evaluator orchestration helpers for all canonical invocation contexts
- deterministic metadata synthesis for governance, security, precedence, federation, compatibility, and replay sealing domains when callers do not provide the full contract shape
- propagation of evaluator diagnostics into hub-visible diagnostics surfaces
- propagation of pipeline traces into hub-visible trace surfaces
- integration of hub evaluator calls into scena creation, ingestion/materialization, persistence/retrieval, and execution-envelope construction
- blocking behavior that fails closed when any evaluator returns `allowed=False` or emits a `BLOCK` diagnostic
- focused unit and integration tests proving end-to-end runtime invocation

Reference implementation:
- [chorais/execution/hub.py](../../chorais/execution/hub.py)
- [tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py](../../tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py)

## Scope
In scope:
- registry-entry-resolution evaluator integration
- scena lifecycle evaluator integration through hub-mediated helpers
- deterministic subject and metadata construction for invocation contexts
- evaluator trace recording
- evaluator diagnostic propagation
- fail-closed hub blocking semantics

Out of scope:
- new evaluator policy authoring
- caching/performance specialization
- distributed routing semantics beyond canonical federation inputs
- redefining X.8.1 creation/persistence/execution-envelope substrate behavior

## Canonical Integration Points
The runtime hub is authoritative for these invocation contexts:
1. `registry_entry_resolution`
2. `scena_creation`
3. `scena_ingestion_materialization`
4. `scena_persistence_retrieval`
5. `scena_execution_envelope`

Each integration point must:
- construct immutable evaluator metadata
- synthesize missing canonical contract fields deterministically
- invoke evaluators in the X.8.2.B-locked order for that context
- stop immediately on block
- surface traces and diagnostics without mutating evaluator inputs

## Subject Construction Rules
### Registry entry resolution
Subject must include:
- `category`
- `operation=registry_resolution`
- canonical asset identity
- workspace/trust/provenance inputs
- a precedence candidate set sufficient for deterministic single-winner evaluation

### Scena lifecycle contexts
Subjects must include the canonical scena identity plus context-specific artifact payloads:
- scena creation: config identity and creation metadata
- ingestion/materialization: scena payload plus materialization metadata
- persistence/retrieval: serialized scena artifact payloads
- execution envelope: scena payload, registry payload, and execution envelope payload

## Metadata Construction Rules
Hub integration must preserve caller-supplied metadata where valid and deterministically fill required contract fields when absent.

Minimum synthesized domains:
- `governance_contract`
- `security_contract`
- `provenance_contract`
- `precedence_contract`
- `federation_contract`
- `compatibility_contract`
- `replay_sealing_contract`

Synthesis rules:
- caller-supplied fields win over defaults
- defaults must be deterministic from category, entry id, workspace, posture, trust level, and canonical payload hashes
- replay sealing hashes must align to actual provided scena/registry/envelope payloads when those payloads are available

## Blocking and Error Model
Hub integration must fail closed.

When pipeline execution blocks:
- runtime hub raises an authoritative blocking exception
- the exception includes invocation context, category, entry id, evaluator result, and trace
- diagnostics emitted before the block remain visible in hub diagnostic surfaces

Canonical blocking exception:
- `RuntimeRegistryHub.EvaluatorPipelineBlockedError`

## Trace and Diagnostic Recording Rules
Hub integration records:
- `evaluator_traces[invocation_context]` for the most recent execution in that context
- aggregated diagnostics on `boundary_diagnostics`
- per-entry metadata summary for registry-resolution evaluation results

Trace payload must include:
- invocation context
- executed evaluator names in canonical order

Diagnostic payload must preserve:
- evaluator code
- severity
- evaluator provenance
- invocation context
- category and entry id

## Determinism Requirements
Integration is complete only if:
- identical inputs produce identical synthesized contracts
- identical payloads produce identical replay-sealing hashes
- precedence transformed subject handling is preserved where the pipeline context includes precedence
- non-precedence contexts never require illegal transformed-subject emitters

## Test Requirements
Unit and integration tests must cover:
- registry-resolution invocation and trace recording
- authoritative blocking propagation from the runtime hub
- scena creation integration
- scena persistence/retrieval integration
- scena execution-envelope integration
- no regression in X.8.1.L / X.8.1.M / X.8.1.N focused suites

Reference tests:
- [tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py](../../tests/unit/test_runtime_registry_hub_evaluator_integration_x82i.py)
- [tests/unit/test_scena_ingestion_x81l.py](../../tests/unit/test_scena_ingestion_x81l.py)
- [tests/unit/test_scena_persistence_x81m.py](../../tests/unit/test_scena_persistence_x81m.py)
- [tests/unit/test_scena_execution_envelope_x81n.py](../../tests/unit/test_scena_execution_envelope_x81n.py)

## Acceptance Criteria
X.8.2.I is complete when:
1. `RuntimeRegistryHub.get_entry(...)` runs the authoritative evaluator pipeline.
2. Hub-owned helpers exist for all runtime invocation contexts in scope.
3. Scena creation, ingestion/materialization, persistence/retrieval, and execution-envelope paths invoke those helpers.
4. Blocking semantics fail closed through an authoritative hub exception.
5. Evaluator traces and diagnostics are preserved on hub-visible surfaces.
6. Replay-sealing contract synthesis uses actual artifact payload hashes when present.
7. Focused unit and integration regression passes.

## References
- [docs/governance/x8-2-0-evaluator-framework-tranche-framing-mandate.md](x8-2-0-evaluator-framework-tranche-framing-mandate.md)
- [docs/governance/x8-2-a-evaluator-canonical-interface-contract.md](x8-2-a-evaluator-canonical-interface-contract.md)
- [docs/governance/x8-2-b-evaluator-invocation-pipeline-ordering-contract.md](x8-2-b-evaluator-invocation-pipeline-ordering-contract.md)
- [docs/governance/x8-2-c-governance-evaluator-canonicalization.md](x8-2-c-governance-evaluator-canonicalization.md)
- [docs/governance/x8-2-d-security-evaluator-canonicalization.md](x8-2-d-security-evaluator-canonicalization.md)
- [docs/governance/x8-2-e-precedence-evaluator-canonicalization.md](x8-2-e-precedence-evaluator-canonicalization.md)
- [docs/governance/x8-2-f-federation-evaluator-canonicalization.md](x8-2-f-federation-evaluator-canonicalization.md)
- [docs/governance/x8-2-g-compatibility-evaluator-canonicalization.md](x8-2-g-compatibility-evaluator-canonicalization.md)
- [docs/governance/x8-2-h-replay-sealing-evaluator-canonicalization.md](x8-2-h-replay-sealing-evaluator-canonicalization.md)
- [chorais/execution/hub.py](../../chorais/execution/hub.py)
- [chorais/scena/ingestion.py](../../chorais/scena/ingestion.py)
- [chorais/scena/persistence.py](../../chorais/scena/persistence.py)
- [chorais/scena/execution_envelope.py](../../chorais/scena/execution_envelope.py)
