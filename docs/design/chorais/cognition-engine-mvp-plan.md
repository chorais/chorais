# CCE MVP Implementation Plan

## Runtime Implementation Status
- CCE is not yet implemented.
- This MVP plan defines the implementation sequence and test strategy for first delivery.

## MVP Scope
MVP includes deterministic implementation of:
1. Stage 0 through Stage 6 execution pipeline.
2. Contract loading for persona/cluster cognition and config blocks.
3. IO constraint validation (`io_multiplicity`, `io_schema`, `metadata_requirements`).
4. Intent/risk binding (rule-based).
5. Weight composition (base + dynamic rules).
6. Behaviour mode trigger evaluation and action execution.
7. Epistemic operation allowlist + constraints enforcement.
8. Persona consensus engine (weighted voting for eligible personas only).
9. Cluster execution with metadata propagation rules.
10. Governance and authority enforcement including conditional veto/escalation.
11. Hook orchestration runtime.
12. Ephemeral memory manager with guaranteed cleanup.
13. Signal emission bus (emit-only in MVP).
14. Persona and cluster prompt builders.
15. Deterministic trace engine and hash embedding.

## Non-MVP Deferred Features
Deferred to future tranches:
1. Dynamic Cluster Assembly Engine (runtime dynamic routing/selection).
2. Active signal subscriptions and filtering feedback loops.
3. Pluggable policy DSL for governance authoring.
4. Additive+multiplicative weight composition mode switch.
5. Hook sandbox isolation and resource governance.
6. Trace compression and selective trace levels.
7. Statistical/ML intent and risk binders.
8. Cluster-level voting features beyond current disabled contract semantics.

## Implementation Order
Implementation must follow dependency-safe order:
1. Base contracts and error taxonomy
   - data models (`PersonaModel`, `ClusterModel`, `ExecutionContext`, `Trace`)
   - exception hierarchy and canonical error codes
2. Determinism primitives
   - canonical serializer
   - stable ordering helpers
   - trace hash utility
3. Contract loading and schema validation
   - load cognition/config blocks
   - validate schema unions
4. IO Constraint Validator
5. Intent & Risk Binding Layer
6. Weight Composition Engine
7. Behaviour Mode Trigger Engine
8. Epistemic Operation Engine
9. Hook Orchestration Runtime
10. Ephemeral Memory Manager
11. Signal Bus
12. Persona Prompt Builder and persona executor
13. Consensus Engine (persona-only)
14. Metadata Propagation Engine
15. Cluster Prompt Builder and cluster executor
16. Governance & Authority Arbiter (full Stage 5 path)
17. Engine orchestrator (Stage 0 to Stage 6 integration)
18. Sutarti and Chord adapters

## Test Plan

### Unit Tests (Subsystem Level)
- One test module per subsystem.
- Validate positive and negative paths.
- Assert deterministic ordering and stable diagnostics.

### Contract Tests
- Persona and cluster field coverage tests ensure all declared fields are parsed and bound.
- Missing field tests assert `SchemaViolation`.

### Determinism Tests
- Re-run identical executions and assert identical:
  - output payload canonical projection,
  - metadata canonical projection,
  - trace event sequence and hash,
  - error envelope content for failing scenarios.

### Governance Tests
- Validate boundary and rights checks.
- Validate conditional veto and escalation flows.

### Metadata Propagation Tests
- Strategy tests for `none`, `quality_matrix`, `conflict_matrix`, `decision_matrix`, `compatibility_map`.

### Hook and Memory Tests
- Hook order and failure behavior.
- Memory scope allocation and guaranteed cleanup.

## Golden Test Strategy
Golden tests provide stable canonical fixtures for end-to-end cognition outputs.

### Golden Fixture Coverage
1. Persona-only run per modality family (core, specialist, adversarial).
2. Ensemble with consensus enabled and disabled personas mixed.
3. Cluster pipelines:
   - divergent -> reviewer -> synthesiser
   - reviewer -> mediator -> arbiter
4. Governance veto and escalation scenarios.
5. Metadata propagation per merge strategy.

### Golden Assertions
- Canonical output payload JSON equality.
- Canonical metadata equality.
- Trace hash equality.
- Stable ordered diagnostics for failures.

### Golden Regeneration Rule
- Regeneration requires explicit flag and review.
- Any golden change must include a determinism-impact note.

## Fastlane Test Strategy
Fastlane is the default developer iteration suite.

### Fastlane Contents
- Schema and IO validator unit tests.
- Intent/risk + weight composition smoke tests.
- Behaviour mode trigger smoke tests.
- Consensus and governance smoke tests.
- Minimal end-to-end pipeline smoke (single persona + single cluster).

### Runtime Target
- Fastlane should complete within short deterministic budget (project-specific CI threshold).

### Failure Policy
- Fastlane failures block merge for CCE-related changes.

## Runtime_Failure Test Strategy
`runtime_failure` tests validate deterministic fail-closed behavior.

### Failure Classes Covered
1. Contract/schema failures.
2. IO/multiplicity violations.
3. Unsupported epistemic operations.
4. Behavior mode output requirement violations.
5. Metadata propagation violations.
6. Governance denial/escalation errors.
7. Trace integrity and determinism violations.

### Assertions
- Canonical error code.
- Correct stage and subsystem attribution.
- Deterministic `details` ordering.
- Trace reference present even on failure.

## Integration Test Strategy

### Sutarti Integration Tests
- Adapter invocation and envelope projection.
- Governance metadata pass-through validation.
- CCE error -> Sutarti error envelope mapping.

### Chord Integration Tests
- Persona node invocation contract.
- Ensemble invocation with consensus outputs.
- Cluster pipeline invocation with output contract validation.

### Governance Reader Integration Tests
- Metadata consumption by governance checker.
- Veto and escalation route behavior.

### End-to-End Replay Tests
- Full pipeline run replay with same input and deterministic outputs.

## Validation Matrix Against Normative Inputs

### Requirements Spec Coverage
- Every requirement in `docs/personas/cognition-requirements-specification.md` maps to one or more MVP subsystems or tests.

### Missing Subsystems Coverage
- Every critical missing subsystem in `docs/personas/missing-runtime-subsystems.md` is either included in MVP or explicitly deferred with rationale.

### Runtime Behavior Model Stage Coverage
- All stages from `docs/personas/proposed-runtime-behaviour-model.md` are implemented in MVP orchestration.

## Exit Criteria for MVP Completion
1. All MVP subsystems implemented and integrated.
2. Golden tests passing and trace hashes stable.
3. Fastlane suite passing in CI.
4. Runtime_failure suite passing with deterministic error contracts.
5. Sutarti and Chord integration tests passing.
6. Governance metadata and trace embedding validated end-to-end.
