# Cognition Requirements Specification

## Purpose
This specification defines runtime requirements implied by the Chorais standard_library persona and cluster cognition declarations.

## Source Basis
- 16 persona .chord definitions under standard_library/personas
- 5 cluster .chord definitions under standard_library/clusters
- Both cognition and config blocks are normative inputs.

## Functional Requirements

### R1. Schema Coverage
Runtime must parse and validate all declared cognition/config top-level fields:
- description, reasoning_modality, cognitive_priorities, weighting_preferences, temperament, signature_hierarchy, composability, weights, inheritance_rules, governance_boundaries, interaction_rights, epistemic_operations, consensus_behaviour, aggregation_modes, quantitative_capabilities, transformation_rules, authority_model, behaviour_modes, signals, hooks, memory.
- io_multiplicity, metadata_requirements, io_schema, metadata_propagation (clusters).

### R2. Persona and Cluster Block Loading
Runtime must load:
- persona > cognition and persona > config for all persona assets.
- cluster > cognition and cluster > config for all cluster assets.

### R3. Cognition Weight Engine
Runtime must:
- Apply weights.base as baseline.
- Apply dynamic_rules for user_intent, cluster_type, and risk_level.
- Support empty dynamic blocks (for adversarial personas).
- Enforce deterministic weight composition semantics.

### R4. Behaviour Mode Engine
Runtime must:
- Evaluate behaviour_modes triggers against runtime context.
- Execute mode actions.on_trigger deterministically.
- Enforce mode output_requirements in emitted payloads.

### R5. Epistemic Operation Enforcement
Runtime must:
- Allow only operations listed in epistemic_operations.allowed.
- Enforce operation constraints (for example max_sources/max_options/max_components).
- Reject unsupported operations with structured diagnostic output.

### R6. Consensus and Aggregation
Runtime must:
- Implement weighted voting for eligible personas.
- Respect can_cast_vote/can_cast_dissent and vote_type.
- Apply vote_weight_rules and threshold_rules deterministically.
- Support aggregation_modes defaults and allowed_modes.
- Respect cluster consensus disablement (vote_type none).

### R7. Governance Boundaries
Runtime must enforce:
- can_generate_domain_arguments
- can_generate_meta_arguments
- can_override_cluster_identity
- can_override_arbiter

Cluster governance requirements:
- Treat governance_boundaries as cluster governance contract.
- Enforce no override for cluster identity/arbiter.

### R8. Interaction Rights
Runtime must enforce:
- clarification/challenge/escalation/filter rights.
- conditional veto semantics (ethics/safety personas).

### R9. Transformation Rule Compliance
Runtime must:
- Allow only listed transformation operations.
- Honor preservation constraints (for example preserve_decision_path, preserve_factual_accuracy).

### R10. Hook Lifecycle Contract
Runtime must execute hooks in order:
- Personas: before_reasoning then after_reasoning.
- Clusters: before_cluster then after_cluster.

### R11. Signal Contract
Runtime must:
- Emit all declared signals.
- Preserve deterministic signal payload ordering.
- Accept empty listens_to sets without failure.

### R12. Memory Contract
Runtime must:
- Support scope node for personas and cluster for clusters.
- Enforce retention ephemeral semantics.
- Allocate declared field containers.

### R13. IO and Metadata Contract
Runtime must enforce:
- io_multiplicity constraints (including min/max).
- io_schema required and optional fields.
- metadata_requirements include flags.
- cluster metadata_propagation preserve/drop/merge rules.

## Cluster-Specific Requirements

### C1. Persona Membership Inference
Because persona_members is not explicit, runtime must infer membership from:
- io_schema.inputs.type == persona_output_list
- io_multiplicity.constraints
- source_persona metadata when present

### C2. Cluster Type Dynamic Context
Runtime must pass cluster_type context keys into dynamic weighting.
Observed keys include:
- exploration, synthesis, strategy, governance, safety, creative, analyst, researcher, engineer, strategist.

### C3. Cluster Outputs
Runtime must support distinct output contracts:
- persona_output_list (branching)
- filtered_output
- adjudication
- cluster_unified_output

## Contradictions and Overlaps to Resolve in Runtime Semantics
- Structured consensus_behaviour exists for clusters while cluster voting is disabled.
- Arbiter supports adjudication/pass_through modes but consensus voting remains disabled.
- Some personas depend on confidence metadata while adversarial personas disable it.
- persona_members and cluster_governance are conceptual requirements but not literal schema fields.

## Determinism Requirements
Runtime behavior must be deterministic for:
- weight composition
- trigger evaluation and action execution order
- operation constraint enforcement
- signal emission sequence
- hook execution sequence
- metadata propagation and merge strategy application

## Compliance Checklist
- Parse complete schema union for persona/cluster blocks.
- Execute hooks and behaviour modes.
- Enforce operation, transformation, governance, and IO constraints.
- Support weighted consensus where enabled.
- Disable consensus where vote_type none.
- Apply metadata propagation for clusters.
- Preserve deterministic outputs and diagnostics.

## Runtime Implementation Status
- CCE is not yet implemented.
- The authoritative implementation blueprint is `docs/design/chorais/persona-cognition-engine.md`.

## Design Cross-References
- Architecture: `docs/design/chorais/persona-cognition-engine.md`
- API surface: `docs/design/chorais/cognition-engine-api.md`
- Integration contracts: `docs/design/chorais/cognition-engine-integration.md`
- MVP plan: `docs/design/chorais/cognition-engine-mvp-plan.md`
