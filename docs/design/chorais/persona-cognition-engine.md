# Chorais Persona Cognition Engine (CCE) Architecture

## Runtime Implementation Status
- CCE is not yet implemented in runtime code.
- This document and its linked design set are the authoritative implementation blueprint for CCE.

## Overview and Purpose
The Chorais Cognition Engine (CCE) is the runtime execution layer that converts declarative cognition contracts (persona and cluster cognition/config blocks) into deterministic, governable reasoning behavior. CCE is responsible for:
- prompt shaping for personas and clusters,
- epistemic operation enforcement,
- weighted scoring and consensus,
- lifecycle hooks and signals,
- metadata propagation,
- ephemeral memory handling,
- governance and authority enforcement,
- deterministic trace generation for replay and audits.

CCE consumes model contracts derived from .chord assets and emits execution envelopes and metadata that integrate with Sutarti execution, Chord pipelines, and Chorais governance gates.

## High-Level Architecture Summary
CCE is organized into contract loading, deterministic execution stages, and post-execution finalization:
1. Contract ingestion and schema validation.
2. Context binding (intent, risk, cluster type, governance context).
3. Persona reasoning execution with hooks, behavior modes, epistemic operations, and transformations.
4. Persona-level consensus (MVP: persona-only; future: richer coalition models).
5. Cluster execution with metadata propagation and output normalization.
6. Governance finalization and authority checks.
7. Output finalization into Sutarti-compatible envelopes with deterministic traces.

## Core Runtime Data Structures
These structures are canonical across all subsystems.

### Contract Models
- `PersonaModel`
  - `persona_id: str`
  - `version: str`
  - `cognition: PersonaCognitionSpec`
  - `config: PersonaConfigSpec`
- `ClusterModel`
  - `cluster_id: str`
  - `version: str`
  - `cognition: ClusterCognitionSpec`
  - `config: ClusterConfigSpec`
- `ContractRegistry`
  - `personas: dict[str, PersonaModel]`
  - `clusters: dict[str, ClusterModel]`
  - `schema_version: str`

### Execution Models
- `ExecutionContext`
  - `execution_id: str`
  - `request_id: str`
  - `user_intent: str`
  - `risk_level: str`
  - `cluster_type: str | None`
  - `governance_context: GovernanceContext`
  - `input_payload: dict`
  - `routing_metadata: dict[str, str]`
  - `determinism_seed: str`
- `PersonaExecutionResult`
  - `persona_id: str`
  - `output_payload: dict`
  - `confidence: float | None`
  - `dissent: bool | None`
  - `metadata: dict`
  - `trace_refs: list[str]`
- `ClusterExecutionResult`
  - `cluster_id: str`
  - `output_type: str`
  - `output_payload: dict`
  - `metadata: dict`
  - `trace_refs: list[str]`

### Deterministic Trace Models
- `TraceEvent`
  - `event_index: int`
  - `stage: str`
  - `subsystem: str`
  - `event_type: str`
  - `payload: dict`
  - `determinism_hash: str`
- `Trace`
  - `execution_id: str`
  - `events: list[TraceEvent]`
  - `canonical_hash: str`

## Subsystems
Each subsystem section defines purpose, IO, structures, determinism, errors, integration points, and MVP/future boundaries.

### 1) IO Constraint Validator
- Purpose:
  - Validate `io_multiplicity`, `io_schema`, required fields, optional fields, type contracts, and min/max constraints.
- Inputs:
  - `ExecutionContext.input_payload`
  - `PersonaConfigSpec` or `ClusterConfigSpec`
- Outputs:
  - `ValidatedInputPayload`
  - `ValidationDiagnostics`
- Data structures:
  - `IOConstraintSpec`, `SchemaFieldSpec`, `ValidationIssue`
- Determinism rules:
  - Validate fields in stable lexicographic order.
  - Emit diagnostics sorted by `(path, issue_code)`.
- Error conditions:
  - `IOConstraintViolation`, `SchemaViolation`, `MultiplicityViolation`
- Integration points:
  - Stage 1 input binding, Stage 4 cluster input checks, Chord pipeline adapters.
- MVP vs future:
  - MVP: strict schema/multiplicity checks.
  - Future: schema version negotiation and coercion policies.

### 2) Intent & Risk Binding Layer
- Purpose:
  - Bind `user_intent` and compute `risk_level` for dynamic rules and behavior triggers.
- Inputs:
  - request payload, prior governance tags, input metadata, optional external risk signals.
- Outputs:
  - `IntentRiskContext` with normalized `user_intent`, `risk_level`, and confidence scores.
- Data structures:
  - `IntentRiskContext`, `RiskEvidence`, `IntentBindingRule`
- Determinism rules:
  - Ordered classifier/rule execution with first-match or weighted-max policy fixed by contract.
- Error conditions:
  - `IntentBindingError`, `RiskComputationError`
- Integration points:
  - Weight Composition Engine, Behaviour Mode Trigger Engine, Governance Arbiter.
- MVP vs future:
  - MVP: rule-based intent/risk mapping.
  - Future: pluggable statistical classifiers with deterministic fallback.

### 3) Weight Composition Engine
- Purpose:
  - Compose `weights.base` with `weights.dynamic_rules` (`user_intent`, `cluster_type`, `risk_level`).
- Inputs:
  - `PersonaModel.cognition.weights` or `ClusterModel.cognition.weights`
  - `IntentRiskContext`
  - cluster context
- Outputs:
  - `EffectiveWeightSet` and `WeightAuditTrail`
- Data structures:
  - `WeightRuleMatch`, `WeightDelta`, `EffectiveWeightSet`, `WeightAuditEntry`
- Determinism rules:
  - Stable rule matching order: `user_intent`, `cluster_type`, `risk_level`, then lexical key order.
  - Composition policy fixed: additive deltas over base (MVP contract).
- Error conditions:
  - `WeightCompositionError`, `UnknownWeightKeyError`
- Integration points:
  - Persona execution scoring, consensus weighting, cluster routing score.
- MVP vs future:
  - MVP: additive composition only.
  - Future: additive/multiplicative mode as explicit contract field.

### 4) Behaviour Mode Trigger Engine
- Purpose:
  - Evaluate `behaviour_modes.*.triggers`, apply `actions.on_trigger`, enforce `output_requirements`.
- Inputs:
  - `ExecutionContext`, `EffectiveWeightSet`, intermediate reasoning state.
- Outputs:
  - `ActivatedBehaviourModes`, `ActionPlan`, augmented output requirements.
- Data structures:
  - `BehaviourModeState`, `TriggerEvaluation`, `ActionDirective`
- Determinism rules:
  - Evaluate modes in sorted mode-name order.
  - Execute actions in declared list order.
  - Prevent re-entry loops using deterministic idempotence token `(mode, trigger_hash)`.
- Error conditions:
  - `BehaviourTriggerError`, `BehaviourActionError`, `OutputRequirementViolation`
- Integration points:
  - Persona Prompt Builder, Epistemic Operation Engine, metadata requirements.
- MVP vs future:
  - MVP: synchronous trigger/action execution.
  - Future: conditional multi-pass trigger graphs.

### 5) Epistemic Operation Engine
- Purpose:
  - Enforce `epistemic_operations.allowed` and constraints for reasoning operations.
- Inputs:
  - `PersonaModel.cognition.epistemic_operations`
  - operation plan requested by prompt builder or behavior mode actions.
- Outputs:
  - operation execution results and constraint diagnostics.
- Data structures:
  - `EpistemicOperation`, `OperationConstraintSet`, `OperationResult`
- Determinism rules:
  - Operation queue sorted by plan index then operation name.
  - Constraint checks before execution in fixed order.
- Error conditions:
  - `UnsupportedEpistemicOperationError`, `OperationConstraintViolation`
- Integration points:
  - Persona execution stage, deterministic trace, governance boundary checks.
- MVP vs future:
  - MVP: contract-listed operations with static constraints.
  - Future: provider/tool-bound epistemic plugins.

### 6) Governance & Authority Arbiter
- Purpose:
  - Enforce `governance_boundaries`, `interaction_rights`, `authority_model`, and conditional veto/escalation.
- Inputs:
  - persona/cluster output candidates, governance context, role metadata.
- Outputs:
  - `GovernanceDecision`, accepted/rejected outputs, escalation directives.
- Data structures:
  - `GovernanceBoundarySpec`, `InteractionRightsSpec`, `AuthorityDecision`, `EscalationEvent`
- Determinism rules:
  - Evaluate checks in strict order: boundaries -> rights -> authority -> conditional veto/escalation.
- Error conditions:
  - `GovernanceViolation`, `AuthorityViolation`, `EscalationRequired`
- Integration points:
  - Chorais governor, Sutarti envelope metadata, Stage 5 finalization.
- MVP vs future:
  - MVP: static policy checks with deterministic outcomes.
  - Future: policy DSL and dynamic governance profiles.

### 7) Consensus Engine
- Purpose:
  - Execute persona weighted voting and dissent thresholds; respect cluster vote disablement.
- Inputs:
  - `PersonaExecutionResult[]`, consensus behavior contracts, aggregation mode.
- Outputs:
  - `ConsensusResult` with ranked candidates, veto/dissent state, rationale map.
- Data structures:
  - `VoteRecord`, `VoteWeightFactors`, `ConsensusResult`, `ThresholdOutcome`
- Determinism rules:
  - Candidate ordering key: `(score desc, dissent asc, persona_id asc)`.
  - Tie-break with stable persona order from contract registry.
- Error conditions:
  - `ConsensusComputationError`, `ThresholdRuleViolation`
- Integration points:
  - Stage 3 persona consensus, Stage 4 cluster input selection.
- MVP vs future:
  - MVP: persona-only weighted consensus; clusters keep `vote_type=none` semantics.
  - Future: coalition consensus, adaptive thresholds, inter-cluster voting.

### 8) Metadata Propagation Engine
- Purpose:
  - Apply cluster `metadata_propagation` preserve/drop/merge strategy rules.
- Inputs:
  - persona outputs with metadata, cluster propagation contract.
- Outputs:
  - merged cluster metadata, propagation diff summary.
- Data structures:
  - `MetadataPropagationSpec`, `MetadataDiff`, `MergeStrategyResult`
- Determinism rules:
  - Preserve/drop lists normalized and applied in sorted key order.
  - Merge strategies use canonical ordering over source persona IDs.
- Error conditions:
  - `MetadataPropagationError`, `MetadataViolation`
- Integration points:
  - Cluster Prompt Builder, integration envelopes, trace engine.
- MVP vs future:
  - MVP: `none`, `quality_matrix`, `conflict_matrix`, `decision_matrix`, `compatibility_map`.
  - Future: custom merge plugins.

### 9) Hook Orchestration Runtime
- Purpose:
  - Execute hooks around persona and cluster reasoning lifecycle.
- Inputs:
  - hook declarations (`before_reasoning`, `after_reasoning`, `before_cluster`, `after_cluster`) and runtime context.
- Outputs:
  - `HookExecutionReport`, mutated context/memory payload.
- Data structures:
  - `HookCall`, `HookResult`, `HookExecutionReport`
- Determinism rules:
  - Run hooks exactly in declaration order.
  - Hook side effects serialized and recorded with monotonic event index.
- Error conditions:
  - `HookExecutionError`, `HookContractViolation`
- Integration points:
  - Memory manager, signal bus, trace engine.
- MVP vs future:
  - MVP: in-process hooks.
  - Future: isolated sandbox hooks with resource limits.

### 10) Ephemeral Memory Manager
- Purpose:
  - Allocate, validate, and clear `memory` fields for persona `scope=node` and cluster `scope=cluster` with `retention=ephemeral`.
- Inputs:
  - declared memory specs, execution context, hook/operation updates.
- Outputs:
  - scoped memory handles and cleanup reports.
- Data structures:
  - `MemoryScopeHandle`, `MemoryFieldSpec`, `MemoryStateSnapshot`
- Determinism rules:
  - Allocate fields in declared order.
  - Cleanup guaranteed at Stage 6 with deterministic final snapshot hash.
- Error conditions:
  - `MemoryAllocationError`, `MemoryShapeViolation`, `MemoryCleanupError`
- Integration points:
  - Persona and cluster executors, hooks, trace engine.
- MVP vs future:
  - MVP: ephemeral in-memory storage only.
  - Future: optional replayable transient snapshots.

### 11) Signal Bus
- Purpose:
  - Route cognition lifecycle signals and publish to observability sinks.
- Inputs:
  - declared `signals.emits`, optional listeners, execution state events.
- Outputs:
  - `SignalEvent[]`, sink dispatch results.
- Data structures:
  - `SignalEvent`, `SignalSubscription`, `SignalDispatchResult`
- Determinism rules:
  - Emit in stage-local deterministic order.
  - Canonical payload key ordering for hash stability.
- Error conditions:
  - `SignalDispatchError`, `SignalContractViolation`
- Integration points:
  - Trace engine, Sutarti telemetry adapters.
- MVP vs future:
  - MVP: emit-only support (`listens_to` may be empty).
  - Future: active subscriptions and feedback-driven control loops.

### 12) Dynamic Cluster Assembly Engine (Future)
- Purpose:
  - Select and sequence clusters dynamically by intent/risk/contradiction/output needs.
- Inputs:
  - consensus result, governance posture, contradiction density, output contract target.
- Outputs:
  - `ClusterExecutionPlan`
- Data structures:
  - `ClusterSelectionRule`, `ClusterExecutionPlan`, `ClusterRoutingDecision`
- Determinism rules:
  - Fixed deterministic routing matrix and stable tie-break.
- Error conditions:
  - `ClusterAssemblyError`, `ClusterSelectionAmbiguityError`
- Integration points:
  - Stage 4 cluster execution planner, Chord orchestration.
- MVP vs future:
  - MVP: static configured cluster pipeline.
  - Future: dynamic assembly engine enabled.

### 13) Persona Prompt Builder
- Purpose:
  - Build provider-ready prompts from persona contracts, weights, behavior mode state, and context.
- Inputs:
  - `PersonaModel`, `ExecutionContext`, `EffectiveWeightSet`, memory snapshot, governance constraints.
- Outputs:
  - `PromptPackage` (system/user/context parts + prompt metadata).
- Data structures:
  - `PromptPackage`, `PromptSection`, `PromptConstraintBlock`
- Determinism rules:
  - Section rendering order fixed by template contract.
  - Stable interpolation for map/list values.
- Error conditions:
  - `PromptBuildError`, `PromptConstraintViolation`
- Integration points:
  - LLM provider adapter, trace engine.
- MVP vs future:
  - MVP: template-based prompt generation.
  - Future: policy-aware adaptive prompt synthesis.

### 14) Cluster Prompt Builder
- Purpose:
  - Build cluster-level prompts from persona candidate sets and propagated metadata.
- Inputs:
  - `ClusterModel`, selected persona outputs, propagated metadata, governance directives.
- Outputs:
  - cluster `PromptPackage`.
- Data structures:
  - `ClusterPromptPackage`, `CandidateProjection`, `ClusterPromptConstraintBlock`
- Determinism rules:
  - Candidate list sorted by consensus rank before rendering.
- Error conditions:
  - `ClusterPromptBuildError`
- Integration points:
  - Cluster executor, metadata propagation engine, Sutarti envelope metadata.
- MVP vs future:
  - MVP: static templates by cluster type.
  - Future: dynamic template specialization by contradiction topology.

### 15) Deterministic Trace Engine
- Purpose:
  - Capture canonical execution events and produce replay/audit trace envelope.
- Inputs:
  - subsystem events, payload projections, stage transitions.
- Outputs:
  - `Trace` + trace hash + envelope embedding payload.
- Data structures:
  - `TraceEvent`, `Trace`, `TraceProjection`
- Determinism rules:
  - Monotonic event index.
  - Canonical JSON serialization.
  - SHA-256 hash over canonical event stream.
- Error conditions:
  - `TraceIntegrityError`, `DeterminismViolation`
- Integration points:
  - Sutarti envelopes, Chorais observability/audit reports.
- MVP vs future:
  - MVP: full event capture and hash.
  - Future: compressed trace segments and selective trace levels.

## End-to-End Execution Pipeline

### Stage 0: Load Contracts
- Load persona cognition/config and cluster cognition/config.
- Validate schema coverage and required fields.
- Build `ContractRegistry` and deterministic contract index.

### Stage 1: Input Binding
- Normalize input payload to required schema.
- Resolve `user_intent`, compute `risk_level`.
- Bind governance context and routing metadata.
- Validate incoming IO constraints.

### Stage 2: Persona Execution
For each selected persona (deterministic persona order):
1. Allocate node memory scope.
2. Run `before_reasoning` hooks.
3. Compose effective weights.
4. Evaluate behaviour mode triggers and actions.
5. Execute epistemic operations with constraint checks.
6. Apply transformation rules.
7. Enforce metadata requirements and authority boundaries.
8. Build prompt and invoke LLM/provider adapter.
9. Emit persona signals.
10. Run `after_reasoning` hooks.
11. Validate persona output schema and collect result.

### Stage 3: Persona Consensus
- Include only personas where `can_cast_vote=true` and `vote_type != none`.
- Compute weighted votes and thresholds (veto/dissent).
- Produce ranked persona candidate set and consensus metadata.

### Stage 4: Cluster Execution
For each cluster in deterministic pipeline order:
1. Allocate cluster memory scope.
2. Run `before_cluster` hooks.
3. Validate cluster input multiplicity/schema.
4. Apply metadata propagation preserve/drop/merge.
5. Build cluster prompt and execute cluster reasoning model.
6. Emit cluster signals.
7. Run `after_cluster` hooks.
8. Validate and emit configured cluster output type.

### Stage 5: Governance Finalisation
- Apply governance boundaries and interaction rights checks on final candidates.
- Execute conditional veto and escalation semantics.
- Route unresolved conflicts to arbiter path when policy requires.

### Stage 6: Output Finalisation
- Normalize final output contract.
- Attach metadata requirements, governance outcomes, and deterministic trace envelope.
- Clear all ephemeral memory scopes and finalize trace hash.

## Integration Model

### Sutarti Execution Engine Integration
- CCE input is a Sutarti execution envelope projection plus route metadata.
- CCE output is returned as envelope-compatible payload:
  - `payload`: final argument/adjudication/unified result.
  - `metadata.cognition`: weights, consensus, governance, and propagation summaries.
  - `metadata.trace_ref`: deterministic trace hash/id.
  - `routing`: pipeline and cluster path used.
- Envelope determinism:
  - metadata keys and trace refs serialized canonically.

### Chord Pipeline Integration
- Chord pipeline nodes can invoke CCE via persona-aware stage adapters.
- CCE supports:
  - persona invocation mode,
  - persona-ensemble mode,
  - cluster-mode post-processing.
- Pipeline contracts:
  - CCE receives already validated input artifacts or runs validation if requested.
  - Returns structured outputs that satisfy node-level schema declarations.

### Chorais Governance Integration
- Governance components consume `metadata.cognition.governance` with:
  - boundary checks performed,
  - authority decision,
  - veto/escalation status,
  - policy identifiers used.
- Governance veto can terminate output finalization before envelope emission.

## Determinism Guarantees
CCE guarantees deterministic behavior for identical contracts, context, and provider response projections:
- fixed stage ordering (0 through 6),
- stable persona and cluster iteration order,
- stable rule evaluation order,
- canonical metadata merge ordering,
- canonical trace serialization and hashing,
- deterministic error code taxonomy.

Determinism boundary:
- Provider raw token streams may be non-deterministic unless provider deterministic mode is enabled.
- CCE enforces deterministic projection of provider outputs into canonical output contracts.

## Observability Guarantees
CCE emits a complete deterministic audit trail including:
- input binding decisions (intent/risk),
- weight deltas and effective weights,
- activated behavior modes,
- operation checks and violations,
- hook and signal execution events,
- consensus vote vectors and thresholds,
- metadata propagation diffs,
- governance decisions and escalation outcomes,
- output normalization and cleanup events.

## Explicit Persona/Cluster Field-to-Behavior Mapping (Summary)
This section provides an explicit summary; full mapping table is maintained in `docs/design/chorais/persona-cluster-runtime-mapping.md`.
- `reasoning_modality`: prompt builder mode directives.
- `cognitive_priorities`: scoring/ranking priority vector.
- `weighting_preferences`: conflict and trade-off bias modifiers in Weight Composition Engine.
- `temperament`: style and assertiveness constraints in prompt build and output policy.
- `signature_hierarchy`: vote weighting and signature multiplier application.
- `composability`: persona/cluster compatibility and role assignment.
- `weights`: base + dynamic rule composition.
- `inheritance_rules`: contract inheritance resolution at load stage.
- `governance_boundaries`: rights and authority enforcement.
- `interaction_rights`: challenge/escalation/clarification permissions.
- `epistemic_operations`: operation allowlist and constraints.
- `consensus_behaviour`: voting eligibility and threshold semantics.
- `aggregation_modes`: consensus and result aggregation method controls.
- `quantitative_capabilities`: scoring/metric operation enablement.
- `transformation_rules`: allowed transforms and preservation constraints.
- `authority_model`: adjudication and pass-through authority semantics.
- `behaviour_modes`: trigger-driven execution profile adaptations.
- `signals`: emitted cognition lifecycle events.
- `hooks`: before/after lifecycle callbacks.
- `memory`: scope/retention/allocation policy.
- `io_multiplicity`: min/max input and output counts.
- `metadata_requirements`: required metadata inclusion policy.
- `io_schema`: required/optional field and type constraints.
- `metadata_propagation` (clusters): preserve/drop/merge strategy.

## Requirements Coverage Matrix
Every requirement in `docs/personas/cognition-requirements-specification.md` maps to at least one subsystem:
- R1: IO Constraint Validator, Contract Loader.
- R2: Contract Loader.
- R3: Weight Composition Engine.
- R4: Behaviour Mode Trigger Engine.
- R5: Epistemic Operation Engine.
- R6: Consensus Engine.
- R7: Governance & Authority Arbiter.
- R8: Governance & Authority Arbiter.
- R9: Epistemic Operation Engine + transformation enforcement in persona/cluster executors.
- R10: Hook Orchestration Runtime.
- R11: Signal Bus.
- R12: Ephemeral Memory Manager.
- R13: IO Constraint Validator + Metadata Propagation Engine.
- C1: IO Constraint Validator + cluster member inference in cluster executor.
- C2: Intent & Risk Binding Layer + Weight Composition Engine.
- C3: Cluster executor output adapters + IO Constraint Validator.

## Missing Subsystem Coverage
All critical missing subsystems from `docs/personas/missing-runtime-subsystems.md` are represented:
- Dynamic Cluster Assembly Engine (future subsystem).
- Intent & Risk Binding Layer.
- Weight Composition Engine.
- Consensus Engine.
- Governance & Authority Arbiter.
- Metadata Propagation Engine.
- Signal Bus.
- Hook Orchestration Runtime.
- Ephemeral Memory Manager.
- Behaviour Mode Trigger Engine.
- IO Constraint Validator.

## Pipeline Stage Coverage Check
All stages from `docs/personas/proposed-runtime-behaviour-model.md` are preserved exactly:
- Stage 0 Load Contracts
- Stage 1 Input Binding
- Stage 2 Persona Execution
- Stage 3 Persona Consensus
- Stage 4 Cluster Execution
- Stage 5 Governance Finalisation
- Stage 6 Output Finalisation

## Linked Design Documents
- Architecture diagram: `docs/design/chorais/diagrams/persona-cognition-engine.mmd`
- Folder structure: `docs/design/chorais/cognition-engine-folder-structure.md`
- API surface: `docs/design/chorais/cognition-engine-api.md`
- Integration contracts: `docs/design/chorais/cognition-engine-integration.md`
- Field mapping: `docs/design/chorais/persona-cluster-runtime-mapping.md`
- MVP plan: `docs/design/chorais/cognition-engine-mvp-plan.md`
