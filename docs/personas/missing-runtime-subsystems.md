# Missing Runtime Subsystems

## Summary
The standard_library cognition definitions imply runtime features that are not fully encoded as explicit executable subsystems in the .chord assets themselves.

## Critical Missing Subsystems

### 1. Dynamic Cluster Assembly Engine
Why needed:
- Cluster selection/chaining policy is not declared explicitly in cluster config.
Required capabilities:
- Select cluster pipeline based on intent, risk, and output cardinality.
- Support deterministic sequencing (for example divergent -> reviewer -> mediator/arbiter -> synthesiser).

### 2. Intent and Risk Binding Layer
Why needed:
- weights.dynamic_rules depends on user_intent and risk_level.
Required capabilities:
- Parse intent from request context.
- Compute risk_level from inputs/signals.
- Inject both into persona and cluster evaluation contexts.

### 3. Weight Composition Engine
Why needed:
- Base and dynamic rules require deterministic composition semantics.
Required capabilities:
- Resolve multiple matching deltas.
- Define additive vs multiplicative policy.
- Provide traceable weight audit logs.

### 4. Consensus Execution Engine
Why needed:
- Personas define weighted voting and threshold rules.
Required capabilities:
- Implement vote weighting multipliers.
- Compute dissent/veto outcomes.
- Enforce aggregation mode selection.

### 5. Governance and Authority Arbiter
Why needed:
- governance_boundaries + interaction_rights + authority_model imply policy checks.
Required capabilities:
- Enforce domain/meta argument rights.
- Evaluate conditional veto and escalation paths.
- Resolve conflicts between safety/ethics/adversarial outputs.

### 6. Metadata Propagation/Normalization Engine
Why needed:
- Cluster config defines preserve/drop/merge strategies.
Required capabilities:
- Validate incoming persona payloads.
- Apply preserve/drop transforms.
- Execute merge_strategy contracts (none, quality_matrix, conflict_matrix, decision_matrix, compatibility_map).

### 7. Signal Bus and Subscription Layer
Why needed:
- Signals are declared and emitted, but listens_to is empty in all assets.
Required capabilities:
- Central signal routing.
- Optional subscriber registration and filtering.
- Observability integration for emitted cognition events.

### 8. Hook Orchestration Runtime
Why needed:
- before/after hook lists are first-class lifecycle contracts.
Required capabilities:
- Deterministic hook ordering.
- Hook failure handling policy.
- Hook output integration with memory and metadata.

### 9. Ephemeral Memory Manager
Why needed:
- All personas/clusters declare scoped ephemeral memory fields.
Required capabilities:
- Scope isolation (node vs cluster).
- Automatic allocation/cleanup per execution.
- Validation of declared memory field shapes.

### 10. Behaviour Mode Trigger Engine
Why needed:
- behaviour_modes are conditional finite control rules.
Required capabilities:
- Trigger evaluation framework.
- Action executor with idempotence guards.
- Prevention of trigger/action feedback loops.

### 11. IO Constraint Validator
Why needed:
- io_multiplicity and io_schema constraints are explicit and numerous.
Required capabilities:
- Cardinality enforcement.
- Required/optional field validation.
- Type and multiplicity diagnostics for persona_output_list and adjudication outputs.

## Secondary Missing Subsystems
- Cluster recursion/nesting guardrails.
- Cross-persona shared context cache (optional) for coordinated cognition.
- Runtime schema version compatibility checks for cognition/config contracts.
- Debug trace model for per-step cognition decisions (weights, triggers, votes, transforms).

## Suggested Implementation Priority
1. IO Constraint Validator
2. Intent and Risk Binding Layer
3. Weight Composition Engine
4. Governance and Authority Arbiter
5. Consensus Execution Engine
6. Metadata Propagation/Normalization Engine
7. Hook Orchestration Runtime
8. Ephemeral Memory Manager
9. Behaviour Mode Trigger Engine
10. Signal Bus and Subscription Layer
11. Dynamic Cluster Assembly Engine

## Minimum Viable Compliance Set
To execute all declared cognition semantics safely and deterministically, runtime must at minimum ship:
- IO validation
- weight composition
- governance enforcement
- behaviour trigger execution
- metadata propagation
- hook execution
- scoped memory cleanup

## Runtime Implementation Status
- CCE is not yet implemented.
- The authoritative implementation blueprint is `docs/design/chorais/persona-cognition-engine.md`.

## Design Cross-References
- Architecture: `docs/design/chorais/persona-cognition-engine.md`
- Folder structure: `docs/design/chorais/cognition-engine-folder-structure.md`
- API surface: `docs/design/chorais/cognition-engine-api.md`
- Integration contracts: `docs/design/chorais/cognition-engine-integration.md`
