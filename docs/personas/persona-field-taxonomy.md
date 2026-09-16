# Persona Field Taxonomy

## Scope
This taxonomy is derived from all persona definitions in standard_library:
- standard_library/personas/core/strategist/1.0.0/strategist.chord
- standard_library/personas/core/ethicist/1.0.0/ethicist.chord
- standard_library/personas/core/researcher/1.0.0/researcher.chord
- standard_library/personas/core/safety_officer/1.0.0/safety_officer.chord
- standard_library/personas/core/analyst/1.0.0/analyst.chord
- standard_library/personas/core/creative/1.0.0/creative.chord
- standard_library/personas/specialists/engineer/1.0.0/engineer.chord
- standard_library/personas/specialists/linguist/1.0.0/linguist.chord
- standard_library/personas/specialists/optimiser/1.0.0/optimiser.chord
- standard_library/personas/specialists/librarian/1.0.0/librarian.chord
- standard_library/personas/specialists/critic/1.0.0/critic.chord
- standard_library/personas/specialists/historian/1.0.0/historian.chord
- standard_library/personas/adversarial/devils_advocate/1.0.0/devils_advocate.chord
- standard_library/personas/adversarial/adversarial_critic/1.0.0/adversarial_critic.chord
- standard_library/personas/adversarial/chaos_monkey/1.0.0/chaos_monkey.chord
- standard_library/personas/adversarial/red_team_operator/1.0.0/red_team_operator.chord

## Persona Block Structure
Every persona file has two blocks:
- persona > cognition Name@1.0
- persona > config Name@1.0

### Top-level cognition fields (union)
- description
- reasoning_modality
- cognitive_priorities
- weighting_preferences
- temperament
- signature_hierarchy
- composability
- weights
- inheritance_rules
- governance_boundaries
- interaction_rights
- epistemic_operations
- consensus_behaviour
- aggregation_modes
- quantitative_capabilities
- transformation_rules
- authority_model
- behaviour_modes
- signals
- hooks
- memory

### Top-level config fields (union)
- io_multiplicity
- metadata_requirements
- io_schema

## Requested Cognition Field Taxonomy

### 1) reasoning_modality
Unique values across personas:
- consequentialist
- normative
- empirical
- risk_averse
- deductive
- associative
- mechanistic
- semantic
- optimisation
- organisational
- analogical
- adversarial
- structural_adversarial
- stochastic_adversarial
- threat_modeling

### 2) cognitive_priorities
Type: ordered list of strings.
Semantics:
- Defines the primary cognitive objective dimensions per persona.
- Ordering encodes importance precedence.
Pattern:
- Typically 4 to 5 priorities.
Examples by family:
- Core: scenario_evaluation, ethical_consistency, evidence_quality, risk_detection, logical_structure, novelty
- Specialist: feasibility, meaning_precision, efficiency, classification, weakness_detection, precedent_analysis
- Adversarial: assumption_flipping, logical_attack, perturbation, misuse_pathway_detection

### 3) weighting_preferences
Type: object of boolean preference toggles.
Semantics:
- Encodes hard directional biases for tradeoff decisions.
Patterns:
- Core/specialist personas use constructive tradeoff toggles.
- Adversarial personas explicitly bias contradiction/perturbation/threat exposure over consensus.
Examples:
- feasibility_over_novelty
- evidence_over_speculation
- novelty_over_coherence
- contradiction_over_consensus
- perturbation_over_consensus
- threat_over_consensus

### 4) temperament
Type: object.
Subfields:
- neutrality
- assertiveness
- tolerance_for_ambiguity
- structure_preference
Semantics:
- Runtime style control for confidence posture, aggressiveness, ambiguity tolerance, and structure rigidity.

### 5) signature_hierarchy
Type: ordered list of strings.
Semantics:
- Canonical identity of each persona's strongest reasoning signatures.
- Used together with weights/base and vote multipliers.

### 6) composability
Type: object.
Subfields:
- primary: string
- secondary: list[string]
Semantics:
- Declares persona role composition in ensembles.
- primary is dominant mode; secondary indicates compatible adjunct modes.

### 7) epistemic_operations
Type: object.
Subfields:
- allowed: list[string]
- constraints: object (operation-specific)
Semantics:
- Hard allowlist of executable cognitive operations.
- Constraint object defines operation guardrails (for example max_sources/max_options/max_components).

### 8) consensus_behaviour
Type: object.
Subfields:
- can_cast_vote
- can_cast_dissent
- vote_type
- vote_weight_rules { base_weight, signature_weight_multiplier, user_intent_multiplier }
- threshold_rules { veto_threshold, dissent_threshold }
Semantics:
- Governs participation in consensus aggregation.
Pattern:
- Non-adversarial personas: weighted voting enabled.
- Adversarial personas: vote_type none, voting disabled.

### 9) transformation_rules
Type: object.
Subfields:
- allowed: list[string]
- constraints: object
Semantics:
- Defines allowed output transforms (normalise/summarise/compress/etc.) and preservation constraints.

### 10) behaviour_modes
Type: object keyed by mode name.
Per mode:
- description
- triggers
- actions.on_trigger
- output_requirements
Semantics:
- Conditional runtime adaptation profile.
- Triggered by risk, contradiction, low-feasibility, or argument-received events.

### 11) signals
Type: object.
Subfields:
- emits: list[string]
- listens_to: list[string]
Semantics:
- Signal emission for orchestration/observability.
Observed pattern:
- All personas emit domain-specific signals.
- listens_to is empty in all persona files.

### 12) hooks
Type: object.
Subfields:
- before_reasoning: list[string]
- after_reasoning: list[string]
Semantics:
- Lifecycle hook contracts around persona reasoning execution.

### 13) memory
Type: object.
Subfields:
- scope
- retention
- fields
Semantics:
- Persona-local working memory declaration.
Observed values:
- scope: node
- retention: ephemeral

## Persona Config Taxonomy

### io_multiplicity
Subfields:
- inputs
- outputs
- constraints { min/max inputs/outputs }
Pattern:
- Most personas: single input and single output.

### metadata_requirements
Subfields:
- include_confidence
- include_dissent
- include_contradiction_map
- include_argument_weights
- include_risk_score
Pattern:
- Core/specialist personas mostly include confidence and dissent.
- Adversarial personas mostly disable confidence/dissent/weights/risk metadata.

### io_schema
Subfields:
- inputs { type, multiplicity, required_fields, optional_fields }
- outputs { type, multiplicity, fields, metadata }
Patterns:
- Most non-adversarial personas input type: cluster_input.
- Adversarial personas use persona_output input/output flow.
- Standard output type: persona_output.

## Exceptions and High-Impact Variants
- creative sets confidence_weighting false in weighting_preferences.
- safety_officer has elevated voting base_weight and lower veto/dissent thresholds than most personas.
- ethicist and safety_officer define conditional veto semantics.
- adversarial personas disable voting and mostly disable metadata confidence surfaces.
- devils_advocate/adversarial_critic/chaos_monkey/red_team_operator define cluster_type {} and risk_level {} as empty dynamic rule blocks.

## Notes on Semantics
- No explicit persona config field named persona_members exists.
- Membership semantics are implicit through io_schema inputs/outputs and multiplicity constraints.

## Runtime Implementation Status
- CCE is not yet implemented.
- The authoritative implementation blueprint is `docs/design/chorais/persona-cognition-engine.md`.

## Design Cross-References
- Architecture: `docs/design/chorais/persona-cognition-engine.md`
- Architecture diagram: `docs/design/chorais/diagrams/persona-cognition-engine.mmd`
- Field mapping: `docs/design/chorais/persona-cluster-runtime-mapping.md`
