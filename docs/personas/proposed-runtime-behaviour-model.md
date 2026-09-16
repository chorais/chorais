# Proposed Runtime Behaviour Model

## Design Goal
Provide a deterministic runtime execution model that faithfully implements persona and cluster cognition declarations from standard_library.

## End-to-End Pipeline

### Stage 0: Load Contracts
- Load persona cognition/config and cluster cognition/config assets.
- Validate schema completeness for all required fields.

### Stage 1: Input Binding
- Normalize input into cluster_input/persona_output_list forms.
- Resolve user_intent and compute risk_level.
- Build execution context with cluster_type and governance context.

### Stage 2: Persona Execution
For each selected persona:
1. Allocate node-scoped ephemeral memory fields.
2. Execute before_reasoning hooks.
3. Compute effective weights (base + dynamic_rules).
4. Evaluate behaviour_mode triggers and apply actions.
5. Execute allowed epistemic operations under constraints.
6. Apply transformation rules and constraints.
7. Enforce authority_model and metadata_requirements.
8. Emit signals.
9. Execute after_reasoning hooks.
10. Produce persona_output payload.

### Stage 3: Persona Consensus Layer
- Include only personas with can_cast_vote true.
- Execute weighted vote aggregation using vote_weight_rules.
- Apply threshold_rules (veto/dissent).
- Produce ordered candidate set for cluster stage.

### Stage 4: Cluster Execution
For each selected cluster in pipeline order:
1. Allocate cluster-scoped ephemeral memory.
2. Execute before_cluster hooks.
3. Validate io_multiplicity and io_schema inputs.
4. Apply metadata_propagation preserve/drop/merge rules.
5. Execute cluster-specific cognitive operation model.
6. Emit cluster signals.
7. Execute after_cluster hooks.
8. Produce configured cluster output type.

### Stage 5: Governance Finalization
- Apply governance_boundaries and interaction_rights checks.
- Apply conditional veto/escalation policies.
- If required, route unresolved conflicts to arbiter adjudication.

### Stage 6: Output Finalization
- Normalize final output to declared schema type.
- Attach required metadata and deterministic trace envelope.
- Clear ephemeral memory scopes.

## Recommended Cluster Sequencing Strategy
Default sequence when multiple personas emit candidate outputs:
1. divergent_explorer (optional expansion)
2. outcome_reviewer (filter/rank)
3. mediator (when contradictions detected)
4. arbiter (single decision) or synthesiser (unified merge)

Routing conditions:
- High contradiction density -> mediator before arbiter.
- Need single winner -> arbiter.
- Need integrated final narrative -> synthesiser.

## Determinism and Safety Rules
- Stable sort keys for candidate ordering.
- Deterministic trigger evaluation order.
- Deterministic vote tie-break rules.
- Deterministic merge_strategy application order.
- Hard enforcement of governance and IO constraints.

## Error Handling Model
- SchemaViolation: missing required cognition/config fields.
- ConstraintViolation: operation/multiplicity/threshold constraint failure.
- GovernanceViolation: unauthorized action by persona/cluster.
- MetadataViolation: preserve/drop/merge inconsistencies.
- DeterminismViolation: non-stable ordering or non-repeatable output.

## Observability Model
Capture per execution:
- effective weights by persona and trigger deltas
- activated behaviour modes and actions
- operation invocations and constraint checks
- vote vectors and threshold outcomes
- metadata propagation diffs
- signal emissions and hook traces

## Runtime State Machine (Conceptual)
- INIT -> BIND_CONTEXT -> PERSONA_PRE -> PERSONA_REASON -> PERSONA_POST -> CONSENSUS -> CLUSTER_PRE -> CLUSTER_REASON -> CLUSTER_POST -> GOVERNANCE_FINALIZE -> EMIT_OUTPUT -> CLEANUP -> DONE

## Compatibility with Current Standard Library
This model explicitly supports:
- persona modalities and adversarial variants
- cluster modalities and disabled cluster voting
- conditional veto/escalation semantics
- node and cluster ephemeral memory scopes
- metadata propagation contracts in cluster configs

## Runtime Implementation Status
- CCE is not yet implemented.
- The authoritative implementation blueprint is `docs/design/chorais/persona-cognition-engine.md`.

## Design Cross-References
- Architecture: `docs/design/chorais/persona-cognition-engine.md`
- Architecture diagram: `docs/design/chorais/diagrams/persona-cognition-engine.mmd`
- Integration contracts: `docs/design/chorais/cognition-engine-integration.md`
- MVP plan: `docs/design/chorais/cognition-engine-mvp-plan.md`
