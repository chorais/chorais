# Cluster Field Taxonomy

## Scope
Derived from all cluster definitions:
- standard_library/clusters/divergent_explorer/1.0.0/divergent_explorer.chord
- standard_library/clusters/outcome_reviewer/1.0.0/outcome_reviewer.chord
- standard_library/clusters/mediator/1.0.0/mediator.chord
- standard_library/clusters/arbiter/1.0.0/arbiter.chord
- standard_library/clusters/synthesiser/1.0.0/synthesiser.chord

## Cluster Block Structure
Every cluster file has two blocks:
- cluster > cognition Name@1.0
- cluster > config Name@1.0

## Cluster Cognition Fields (union)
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

## Cluster Config Fields (union)
- io_multiplicity
- metadata_requirements
- metadata_propagation
- io_schema

## Requested Cluster Field Extraction

### 1) cluster_type
Location:
- weights.dynamic_rules.cluster_type in cluster cognition blocks.
Observed cluster_type keys (union):
- exploration
- synthesis
- strategy
Semantics:
- Context-sensitive weight deltas based on cluster context type.

### 2) persona_members
Explicit field status:
- No literal field persona_members exists in cluster files.
Implicit encoding:
- io_schema.inputs.type: persona_output_list
- io_multiplicity.constraints.min_inputs/max_inputs
- io_schema.inputs.optional_fields includes source_persona in most clusters

### 3) cluster_governance
Explicit field status:
- No literal field cluster_governance exists.
Equivalent governance structure:
- governance_boundaries
Key governance fields:
- can_generate_domain_arguments
- can_generate_meta_arguments
- can_override_cluster_identity
- can_override_arbiter
Observed pattern:
- All clusters are meta-only (can_generate_meta_arguments true, domain false).
- All clusters cannot override cluster identity or arbiter.

### 4) consensus rules
Location:
- consensus_behaviour
Observed pattern in all clusters:
- can_cast_vote: false
- can_cast_dissent: false
- vote_type: none
- vote_weight_rules and threshold_rules are structurally present but operationally inactive for voting.

## Cluster Reasoning Modalities
- divergent_multi_source (DivergentExplorer)
- evaluative (OutcomeReviewer)
- conflict_mapping (Mediator)
- adjudicative (Arbiter)
- integrative (Synthesiser)

## Cluster IO Taxonomy

### io_multiplicity
Common pattern:
- inputs: multiple
- outputs: single
- constraints: min_inputs 2, max_inputs 12, min_outputs 1, max_outputs 1

### io_schema.inputs
Common pattern:
- type: persona_output_list
- multiplicity: multiple
- required_fields: argument
- optional_fields: confidence/source_persona/quality_score depending on cluster

### io_schema.outputs by cluster
- DivergentExplorer: persona_output_list (multiple branches)
- OutcomeReviewer: filtered_output
- Mediator: adjudication
- Arbiter: adjudication
- Synthesiser: cluster_unified_output

### metadata_propagation
Subfields:
- preserve_fields
- drop_fields
- merge_strategy
Merge strategy values:
- none
- quality_matrix
- conflict_matrix
- decision_matrix
- compatibility_map

## Hooks, Signals, and Memory

### hooks
Cluster-specific lifecycle keys:
- before_cluster
- after_cluster
Pattern:
- before_cluster initializes maps/matrices and normalizes input metadata.
- after_cluster validates output structures and emits summaries.

### signals
Pattern:
- emits populated for each cluster lifecycle.
- listens_to empty in all cluster files.

### memory
Pattern:
- scope: cluster
- retention: ephemeral
- fields: cluster-specific matrices/tables/notes

## Cross-Cluster Overlap and Specialization
- DivergentExplorer: expansion and branch generation.
- OutcomeReviewer: scoring/filtering/ranking.
- Mediator: contradiction mapping and compatibility assessment.
- Arbiter: final winner selection and rationale.
- Synthesiser: convergence/unification and source-trace aggregation.

## Contradictions or Ambiguities (Cluster-Specific)
- Voting is disabled in all clusters despite explicit consensus_behaviour structure.
- Arbiter has authority_model adjudication + pass_through modes but still has consensus voting disabled.
- No explicit cluster chaining order contract is encoded in cluster files.

## Runtime Implementation Status
- CCE is not yet implemented.
- The authoritative implementation blueprint is `docs/design/chorais/persona-cognition-engine.md`.

## Design Cross-References
- Architecture: `docs/design/chorais/persona-cognition-engine.md`
- Architecture diagram: `docs/design/chorais/diagrams/persona-cognition-engine.mmd`
- Field mapping: `docs/design/chorais/persona-cluster-runtime-mapping.md`
