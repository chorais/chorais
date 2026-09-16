# Persona/Cluster to Runtime Mapping

## Runtime Implementation Status
- CCE is not yet implemented.
- This mapping is authoritative for implementation.

## Scope
This document maps all fields from:
- `docs/personas/persona-field-taxonomy.md`
- `docs/personas/cluster-field-taxonomy.md`

Each field maps to:
- runtime subsystem,
- runtime behavior,
- runtime data structure,
- determinism rule,
- error condition.

## Persona Cognition Field Mapping

| Field | Runtime Subsystem | Runtime Behavior | Data Structure | Determinism Rule | Error Condition |
| --- | --- | --- | --- | --- | --- |
| `description` | Persona Prompt Builder | Render persona intent and role preamble in system prompt | `PromptSection(role="persona_description")` | Rendered before modality/priorities sections | `PromptBuildError` |
| `reasoning_modality` | Persona Prompt Builder, Epistemic Operation Engine | Select modality directives and operation style | `ModalityDirective` | Modality resolution by fixed priority list | `SchemaViolation` |
| `cognitive_priorities` | Weight Composition Engine, Persona Prompt Builder | Build priority vector for scoring and argument ordering | `PriorityVector` | Preserve declared list order exactly | `SchemaViolation` |
| `weighting_preferences` | Weight Composition Engine | Apply directional bias deltas to scoring dimensions | `WeightPreferenceMap` | Keys sorted before merge with effective weights | `WeightCompositionError` |
| `temperament` | Persona Prompt Builder | Control assertiveness/neutrality/ambiguity posture | `TemperamentProfile` | Subfield application order: neutrality, assertiveness, ambiguity, structure | `SchemaViolation` |
| `signature_hierarchy` | Consensus Engine | Apply signature multiplier in vote weighting | `SignatureHierarchy` | Rank order preserved exactly as declared | `ConsensusComputationError` |
| `composability` | Dynamic Cluster Assembly Engine (future), engine planner | Validate persona role compatibility in ensemble | `ComposabilitySpec` | Primary role evaluated before secondary roles | `ClusterAssemblyError` |
| `weights` | Weight Composition Engine | Compose base weights with context deltas | `EffectiveWeightSet`, `WeightAuditTrail` | Composition sequence: base -> user_intent -> cluster_type -> risk_level | `WeightCompositionError` |
| `inheritance_rules` | Contract Loader | Resolve inherited cognition defaults before execution | `InheritanceResolutionPlan` | Parent chain traversal in deterministic topological order | `SchemaViolation` |
| `governance_boundaries` | Governance & Authority Arbiter | Enforce argument generation and override permissions | `GovernanceBoundarySpec` | Checks applied boundary key order sorted lexicographically | `GovernanceViolation` |
| `interaction_rights` | Governance & Authority Arbiter | Enforce clarification/challenge/escalation/filter rights | `InteractionRightsSpec` | Rights evaluated in fixed sequence: clarification, challenge, escalation, filter | `AuthorityViolation` |
| `epistemic_operations` | Epistemic Operation Engine | Enforce operation allowlist and constraints | `OperationConstraintSet` | Constraint checks before invocation in declared operation order | `EpistemicOperationViolation` |
| `consensus_behaviour` | Consensus Engine | Determine voting eligibility, weight rules, thresholds | `ConsensusContract`, `VoteWeightFactors` | Vote aggregation order by ranked candidate then persona ID | `ConsensusComputationError` |
| `aggregation_modes` | Consensus Engine | Choose/validate aggregation mode | `AggregationModeSpec` | Mode selection deterministic: explicit requested mode else default | `ConsensusComputationError` |
| `quantitative_capabilities` | Epistemic Operation Engine | Enable quant/scoring methods during reasoning | `QuantCapabilitySpec` | Capabilities evaluated in sorted key order | `EpistemicOperationViolation` |
| `transformation_rules` | Epistemic Operation Engine, output normalizer | Enforce allowed transforms and preservation constraints | `TransformationRuleSet` | Transform execution in declared list order | `EpistemicOperationViolation` |
| `authority_model` | Governance & Authority Arbiter | Apply authority semantics (adjudication/pass-through/etc.) | `AuthorityModelSpec` | Authority checks after boundaries and rights | `AuthorityViolation` |
| `behaviour_modes` | Behaviour Mode Trigger Engine | Evaluate triggers, execute actions, enforce output requirements | `BehaviourModeState`, `ActionDirective` | Mode evaluation by sorted mode key, actions in declared order | `BehaviourTriggerError` |
| `signals` | Signal Bus | Emit declared cognition lifecycle signals | `SignalEvent` | Signal emission sequence follows declared list and stage index | `SignalDispatchError` |
| `hooks` | Hook Orchestration Runtime | Run before/after reasoning hooks | `HookCall`, `HookExecutionReport` | Hook order exactly as declared | `HookExecutionError` |
| `memory` | Ephemeral Memory Manager | Allocate node-scoped ephemeral memory fields | `MemoryScopeHandle(node)` | Field allocation in declared order; cleanup at Stage 6 | `MemoryScopeError` |

## Persona Config Field Mapping

| Field | Runtime Subsystem | Runtime Behavior | Data Structure | Determinism Rule | Error Condition |
| --- | --- | --- | --- | --- | --- |
| `io_multiplicity` | IO Constraint Validator | Enforce min/max input/output counts | `IOConstraintSpec` | Cardinality checks before field checks | `MultiplicityViolation` |
| `metadata_requirements` | IO Constraint Validator, Governance & Authority Arbiter | Require metadata flags (confidence/dissent/contradiction/weights/risk) | `MetadataRequirementSpec` | Validate fields in sorted key order | `MetadataPropagationError` |
| `io_schema` | IO Constraint Validator | Validate required/optional fields and payload types | `SchemaFieldSpec` | Required fields checked in declaration order | `SchemaViolation` |

## Cluster Cognition Field Mapping

| Field | Runtime Subsystem | Runtime Behavior | Data Structure | Determinism Rule | Error Condition |
| --- | --- | --- | --- | --- | --- |
| `description` | Cluster Prompt Builder | Render cluster role and processing objective | `ClusterPromptSection` | Render before cluster modality section | `ClusterPromptBuildError` |
| `reasoning_modality` | Cluster Prompt Builder | Select cluster processing style (evaluative/integrative/etc.) | `ClusterModalityDirective` | Stable modality mapping table | `SchemaViolation` |
| `cognitive_priorities` | Cluster execution planner | Drive cluster ranking/merge priority dimensions | `PriorityVector` | Preserve declared list order | `SchemaViolation` |
| `weighting_preferences` | Weight Composition Engine | Apply cluster-level scoring biases | `WeightPreferenceMap` | Lexicographic key merge | `WeightCompositionError` |
| `temperament` | Cluster Prompt Builder | Shape cluster adjudication/synthesis style | `TemperamentProfile` | Fixed subfield processing order | `SchemaViolation` |
| `signature_hierarchy` | Consensus Engine (inactive for voting), trace annotations | Retain signature ordering for diagnostics | `SignatureHierarchy` | Preserve declaration order for trace reporting | `ConsensusComputationError` |
| `composability` | Dynamic Cluster Assembly Engine (future) | Cluster compatibility and composition policy | `ComposabilitySpec` | Primary first, secondaries sorted stable | `ClusterAssemblyError` |
| `weights` | Weight Composition Engine | Base + dynamic cluster context composition | `EffectiveWeightSet` | Base then dynamic categories deterministic sequence | `WeightCompositionError` |
| `inheritance_rules` | Contract Loader | Resolve inherited cluster defaults | `InheritanceResolutionPlan` | Deterministic parent-resolution traversal | `SchemaViolation` |
| `governance_boundaries` | Governance & Authority Arbiter | Enforce cluster governance contract (meta-only etc.) | `GovernanceBoundarySpec` | Evaluate in sorted boundary key order | `GovernanceViolation` |
| `interaction_rights` | Governance & Authority Arbiter | Enforce cluster interaction rights if configured | `InteractionRightsSpec` | Deterministic rights evaluation sequence | `AuthorityViolation` |
| `epistemic_operations` | Epistemic Operation Engine | Enforce cluster operation allowlist/constraints | `OperationConstraintSet` | Check constraints before op run in plan order | `EpistemicOperationViolation` |
| `consensus_behaviour` | Consensus Engine | Respect `vote_type=none` and disable cluster voting | `ConsensusContract` | Disablement check before any voting path | `ConsensusComputationError` |
| `aggregation_modes` | Consensus Engine, cluster executor | Determine cluster-level aggregation behavior | `AggregationModeSpec` | Deterministic explicit/default mode selection | `ConsensusComputationError` |
| `quantitative_capabilities` | Epistemic Operation Engine | Enable cluster quantitative scoring paths | `QuantCapabilitySpec` | Sorted key application order | `EpistemicOperationViolation` |
| `transformation_rules` | Cluster executor | Apply allowed transformations and constraints | `TransformationRuleSet` | Declared rule order, deterministic conflict resolution | `EpistemicOperationViolation` |
| `authority_model` | Governance & Authority Arbiter | Enforce adjudication/pass_through semantics | `AuthorityModelSpec` | Authority evaluated in Stage 5 after cluster result generation | `AuthorityViolation` |
| `behaviour_modes` | Behaviour Mode Trigger Engine | Trigger cluster-specific adaptive behaviors | `BehaviourModeState` | Sorted mode order + declared action order | `BehaviourTriggerError` |
| `signals` | Signal Bus | Emit cluster lifecycle signals | `SignalEvent` | Emit in declared order with monotonic trace index | `SignalDispatchError` |
| `hooks` | Hook Orchestration Runtime | Run before_cluster/after_cluster hooks | `HookExecutionReport` | Hook order exactly as declared | `HookExecutionError` |
| `memory` | Ephemeral Memory Manager | Allocate cluster-scoped ephemeral memory fields | `MemoryScopeHandle(cluster)` | Allocation and cleanup deterministic order | `MemoryScopeError` |

## Cluster Config Field Mapping

| Field | Runtime Subsystem | Runtime Behavior | Data Structure | Determinism Rule | Error Condition |
| --- | --- | --- | --- | --- | --- |
| `io_multiplicity` | IO Constraint Validator | Enforce cluster input/output min/max constraints | `IOConstraintSpec` | Cardinality checks before schema checks | `MultiplicityViolation` |
| `metadata_requirements` | IO Constraint Validator | Require cluster metadata contract fields | `MetadataRequirementSpec` | Field checks sorted by key | `MetadataPropagationError` |
| `metadata_propagation` | Metadata Propagation Engine | Preserve/drop/merge metadata between persona and cluster outputs | `MetadataPropagationSpec`, `MetadataDiff` | Canonical application sequence: preserve -> drop -> merge | `MetadataPropagationError` |
| `io_schema` | IO Constraint Validator | Validate `persona_output_list`, adjudication, and other output contracts | `SchemaFieldSpec` | Required fields first, optional fields second | `SchemaViolation` |

## Requested Cluster Extraction Mapping
These conceptual fields from taxonomy extraction are mapped explicitly.

| Conceptual Field | Runtime Subsystem | Runtime Behavior | Data Structure | Determinism Rule | Error Condition |
| --- | --- | --- | --- | --- | --- |
| `cluster_type` (`weights.dynamic_rules.cluster_type`) | Intent & Risk Binding Layer, Weight Composition Engine | Bind cluster context key and apply matching dynamic deltas | `IntentRiskContext.cluster_type` | Cluster type resolution before weight composition | `WeightCompositionError` |
| `persona_members` (implicit) | IO Constraint Validator, cluster executor | Infer membership from input list, multiplicity, and `source_persona` metadata | `PersonaMembershipInference` | Candidate sort by consensus rank then persona ID | `SchemaViolation` |
| `cluster_governance` (via `governance_boundaries`) | Governance & Authority Arbiter | Enforce meta-only and no override semantics | `GovernanceBoundarySpec` | Governance checks in fixed order | `GovernanceViolation` |
| `consensus rules` (cluster vote disabled) | Consensus Engine | Enforce disabled voting while preserving consensus structure for schema compatibility | `ConsensusContract` | Disablement gate always evaluated first | `ConsensusComputationError` |

## Determinism and Error Mapping Notes
- If multiple error conditions apply, precedence order is:
1. `SchemaViolation`
2. `IOConstraintViolation`/`MultiplicityViolation`
3. domain subsystem errors (`WeightCompositionError`, `BehaviourTriggerError`, etc.)
4. `GovernanceViolation`
5. `DeterminismViolation`
- All errors include stage, subsystem, and stable code.

## Coverage Assertion
All persona and cluster fields listed in the two taxonomy source documents are explicitly mapped above, including shared cognition fields, config fields, and conceptual extraction fields.
