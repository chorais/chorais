# Release v1.0 C.language.contract-definition Language Contract

Category: Lane C Macro-Tranche Design
Tranche: C.language.contract-definition - Scena Language Definition + IR v2 Specification
Status: Authoritative Draft (Design Complete)
Date: 2026-05-31
Authority Order:
- Release v1.0 Governance Charter
- Release v1.0 Lane C Persona Definition
- Release v1.0 Architecture Diagram
- Release v1.0 SIDAS-C
- spec/chord.ebnf (authoritative syntax contract)

## 1. Scope and Constraints

This contract defines the Release v1.0 scena language and IR v2 contract surfaces for Lane C.

Mandatory constraints:
- EBNF is authoritative and immutable for this tranche.
- AST is generated from EBNF productions only.
- No parser patching, no AST patching, and no inferred constructs outside grammar.
- IR v2 is a deterministic semantic graph contract only.
- IR v2 contains no runtime evaluator/provider implementation logic.
- All outputs are designed to be consumed by C.compiler.contract-alignment and C.C.

## 2. Scena Syntax Contract (EBNF Anchoring)

Authoritative syntax source: spec/chord.ebnf.

Top-level declaration set is fixed to:
- PersonaCognitionDecl
- PersonaConfigDecl
- ClusterCognitionDecl
- ClusterConfigDecl
- ChorusDecl
- ScenaDecl
- ExpansionDecl
- AssemblyDecl
- ProfileDecl
- PostureDecl

Scena grammar authority highlights:
- ScenaDecl -> scena > NameWithVersion ScenaBody.
- Stage model -> ScenaStageDecl with optional ScenaStageGovernance annotation.
- Invocation model -> tool|memory invocations with optional args list.
- Transition model -> goto, when value -> stage, on_error stage.
- Operational blocks -> resources, providers, memory, safety, ingress, allow, deny, registry, run, uses, metadata, governance, compatibility.
- Chorus binding is explicit via ScenaRunBlock requiring run { chorus: NameWithVersion }.

## 3. AST Model (EBNF -> AST, No Patching)

### 3.1 Generation Rule

Generation rule is strict:
- One AST node type per EBNF production.
- Node name format: <ProductionName>Ast.
- Optionality/listing in fields follows [] and {} operators exactly.
- Alternatives remain tagged unions and are not collapsed unless the grammar itself collapses them.

### 3.2 Core Root and Declaration Node Shapes

- ChordFileAst
  - top_level_decls: list[TopLevelDeclAst]

- TopLevelDeclAst (sum type)
  - persona_cognition: PersonaCognitionDeclAst | null
  - persona_config: PersonaConfigDeclAst | null
  - cluster_cognition: ClusterCognitionDeclAst | null
  - cluster_config: ClusterConfigDeclAst | null
  - chorus: ChorusDeclAst | null
  - scena: ScenaDeclAst | null
  - expansion: ExpansionDeclAst | null
  - assembly: AssemblyDeclAst | null
  - profile: ProfileDeclAst | null
  - posture: PostureDeclAst | null

- PersonaCognitionDeclAst
  - name_with_version: NameWithVersionAst
  - body: PersonaCognitionBodyAst

- PersonaConfigDeclAst
  - name_with_version: NameWithVersionAst
  - body: PersonaConfigBodyAst

- ClusterCognitionDeclAst
  - name_with_version: NameWithVersionAst
  - body: ClusterCognitionBodyAst

- ClusterConfigDeclAst
  - name_with_version: NameWithVersionAst
  - body: ClusterConfigBodyAst

- ChorusDeclAst
  - name_with_version: NameWithVersionAst
  - body: ChorusBodyAst

- ScenaDeclAst
  - name_with_version: NameWithVersionAst
  - body: ScenaBodyAst

- ExpansionDeclAst
  - category: ExpansionCategoryAst
  - name_with_version: NameWithVersionAst
  - body: ExpansionBodyAst

- AssemblyDeclAst
  - name_with_version: NameWithVersionAst
  - body: AssemblyBodyAst

- ProfileDeclAst
  - name_with_version: NameWithVersionAst
  - body: ProfileBodyAst

- PostureDeclAst
  - name_with_version: NameWithVersionAst
  - body: PostureBodyAst

### 3.3 Scena AST Structural Contract

- ScenaBodyAst
  - sections: list[ScenaSectionAst]

- ScenaSectionAst (sum type)
  - resources_block: ScenaResourcesBlockAst | null
  - providers_block: ScenaProvidersBlockAst | null
  - memory_block: ScenaMemoryBlockAst | null
  - safety_block: ScenaSafetyBlockAst | null
  - ingress_block: ScenaIngressBlockAst | null
  - allow_block: ScenaAllowBlockAst | null
  - deny_block: ScenaDenyBlockAst | null
  - registry_block: ScenaRegistryBlockAst | null
  - run_block: ScenaRunBlockAst | null
  - stage_decl: ScenaStageDeclAst | null
  - uses_field: ScenaUsesFieldAst | null
  - metadata_block: ScenaMetadataBlockAst | null
  - governance_block: ScenaGovernanceBlockAst | null
  - compatibility_block: ScenaCompatibilityBlockAst | null

- ScenaStageDeclAst
  - stage_name: IdentifierAst
  - stage_governance: ScenaStageGovernanceAst | null
  - body: ScenaStageBodyAst

- ScenaStageGovernanceAst
  - marker: IdentifierAst
  - value: IdentifierAst

- ScenaStageBodyAst
  - items: list[ScenaStageItemAst]

- ScenaStageItemAst (sum type)
  - invocation: ScenaInvocationStmtAst | null
  - transition: ScenaTransitionStmtAst | null

- ScenaInvocationStmtAst
  - invocation_kind: tool|memory
  - target: IdentifierAst
  - args: ScenaInvocationArgsAst | null

- ScenaInvocationArgsAst
  - values: list[ScenaInvocationArgAst]

- ScenaInvocationArgAst (sum type)
  - keyed: { key: ReferencePartAst, value: ValueAst } | null
  - positional: { value: ValueAst } | null

- ScenaTransitionStmtAst (sum type)
  - goto: { target: IdentifierAst } | null
  - when: { predicate: ValueAst, target: IdentifierAst } | null
  - on_error: { target: IdentifierAst } | null

- ScenaResourcesBlockAst
  - categories: list[ScenaResourceCategoryAst]

- ScenaResourceCategoryAst
  - name: ScenaResourceCategoryNameAst
  - entries: list[ScenaResourceEntryAst]

- ScenaResourceCategoryNameAst
  - parts: list[ReferencePartAst]

- ScenaResourceEntryAst
  - key: ReferencePartAst
  - value: PrimitiveValueAst

- ScenaProvidersBlockAst
  - entries: list[ScenaProviderEntryAst]

- ScenaProviderEntryAst
  - key: ReferencePartAst
  - value: MapAst

- ScenaMemoryBlockAst
  - entries: list[ScenaMemoryEntryAst]

- ScenaMemoryEntryAst
  - key: ReferencePartAst
  - value: MapAst

- ScenaSafetyBlockAst
  - entries: list[ScenaSafetyEntryAst]

- ScenaSafetyEntryAst
  - key: ReferencePartAst
  - value: MapAst

- ScenaIngressBlockAst
  - entries: list[ScenaIngressEntryAst]

- ScenaIngressEntryAst
  - key: ReferencePartAst
  - fields: list[ScenaIngressFieldAst]

- ScenaIngressFieldAst
  - key: ReferencePartAst
  - value: PrimitiveValueAst

- ScenaAllowBlockAst
  - patterns: list[ScenaArtifactPatternAst]

- ScenaDenyBlockAst
  - patterns: list[ScenaArtifactPatternAst]

- ScenaArtifactPatternAst
  - key: ReferencePartAst
  - value: ScenaPatternValueAst

- ScenaPatternValueAst (sum type)
  - string_literal: StringLiteralAst | null
  - list_literal: ListAst | null

- ScenaRegistryBlockAst
  - entries: list[ScenaRegistryEntryAst]

- ScenaRegistryEntryAst
  - key: ReferencePartAst
  - value: PrimitiveValueAst

- ScenaRunBlockAst
  - chorus: NameWithVersionAst

- ScenaUsesFieldAst
  - uses: UsesBlockAst

- ScenaMetadataBlockAst
  - metadata: MapAst

- ScenaGovernanceBlockAst
  - governance: MapAst

- ScenaCompatibilityBlockAst
  - compatibility: MapAst

### 3.4 Chorus, Expansion, Assembly, Profile, Posture Node Anchors

- ChorusDeclAst/ChorusSectionAst cover: assemblies, routing, providers, memory, safety, execution, uses, metadata, governance, compatibility, use profile.
- ExpansionDeclAst/ExpansionFieldAst cover: category-qualified expansion maps and uses references.
- AssemblyDeclAst covers: inputs, outputs, uses, graph, nodes, overrides, metadata and signal/hooks/memory.
- ProfileDeclAst covers: posture and identity/governance/behavioral/lifecycle/forensics/ethics/compatibility/metadata.
- PostureDeclAst covers: requires/forbids/defaults/compatibility/metadata.

### 3.5 Value and Reference Node Contract

- ValueAst = PrimitiveValueAst | ListAst | MapAst | ReferenceValueAst | StringValueAst.
- PrimitiveValueAst = StringLiteralAst | NumberLiteralAst | BooleanLiteralAst | NullLiteralAst.
- StringValueAst = StringLiteralAst | InterpolatedStringAst | HeredocAst.
- ReferenceAst is dotted ReferencePartAst sequence.
- MapAst retains the full MapEntryAst alternatives exactly as grammar expresses them.

### 3.6 Complete Production -> AST Node Coverage (No Omissions)

- ChordFile -> ChordFileAst
- TopLevelDecl -> TopLevelDeclAst
- Identifier -> IdentifierAst
- Letter -> LetterAst
- Digit -> DigitAst
- Name -> NameAst
- Version -> VersionAst
- NameWithVersion -> NameWithVersionAst
- ReservedKeyword -> ReservedKeywordAst
- ReferencePart -> ReferencePartAst
- Reference -> ReferenceAst
- StringLiteral -> StringLiteralAst
- StringChar -> StringCharAst
- NumberLiteral -> NumberLiteralAst
- Sign -> SignAst
- IntegerLiteral -> IntegerLiteralAst
- FloatLiteral -> FloatLiteralAst
- Exponent -> ExponentAst
- BooleanLiteral -> BooleanLiteralAst
- NullLiteral -> NullLiteralAst
- Comment -> CommentAst
- Whitespace -> WhitespaceAst
- Value -> ValueAst
- PrimitiveValue -> PrimitiveValueAst
- ReferenceValue -> ReferenceValueAst
- StringValue -> StringValueAst
- InterpolatedString -> InterpolatedStringAst
- Interpolation -> InterpolationAst
- FormatSpec -> FormatSpecAst
- List -> ListAst
- Map -> MapAst
- MapEntry -> MapEntryAst
- Heredoc -> HeredocAst
- HeredocHeader -> HeredocHeaderAst
- RawPrefix -> RawPrefixAst
- Tag -> TagAst
- TerminatorId -> TerminatorIdAst
- UpperLetter -> UpperLetterAst
- HeredocBody -> HeredocBodyAst
- HeredocLine -> HeredocLineAst
- HeredocTerminator -> HeredocTerminatorAst
- PersonaCognitionDecl -> PersonaCognitionDeclAst
- PersonaCognitionBody -> PersonaCognitionBodyAst
- PersonaCognitionFieldList -> PersonaCognitionFieldListAst
- PersonaCognitionField -> PersonaCognitionFieldAst
- DescriptionField -> DescriptionFieldAst
- ProfileField -> ProfileFieldAst
- UseProfileField -> UseProfileFieldAst
- IdentityField -> IdentityFieldAst
- GovernanceField -> GovernanceFieldAst
- BehavioralField -> BehavioralFieldAst
- LifecycleField -> LifecycleFieldAst
- ForensicsField -> ForensicsFieldAst
- EthicsField -> EthicsFieldAst
- CompatibilityField -> CompatibilityFieldAst
- ReasoningModalityField -> ReasoningModalityFieldAst
- CognitivePrioritiesField -> CognitivePrioritiesFieldAst
- WeightingPreferencesField -> WeightingPreferencesFieldAst
- TemperamentField -> TemperamentFieldAst
- SignatureHierarchyField -> SignatureHierarchyFieldAst
- ComposabilityField -> ComposabilityFieldAst
- WeightsField -> WeightsFieldAst
- InheritanceRulesField -> InheritanceRulesFieldAst
- GovernanceBoundariesField -> GovernanceBoundariesFieldAst
- InteractionRightsField -> InteractionRightsFieldAst
- EpistemicOperationsField -> EpistemicOperationsFieldAst
- ConsensusBehaviourField -> ConsensusBehaviourFieldAst
- AggregationModesField -> AggregationModesFieldAst
- QuantitativeCapabilitiesField -> QuantitativeCapabilitiesFieldAst
- TransformationRulesField -> TransformationRulesFieldAst
- AuthorityModelField -> AuthorityModelFieldAst
- BehaviourModesField -> BehaviourModesFieldAst
- SignalsField -> SignalsFieldAst
- HooksField -> HooksFieldAst
- MemoryField -> MemoryFieldAst
- MetadataRequirementsField -> MetadataRequirementsFieldAst
- MetadataPropagationField -> MetadataPropagationFieldAst
- IoSchemaField -> IoSchemaFieldAst
- IoMultiplicityField -> IoMultiplicityFieldAst
- MetadataField -> MetadataFieldAst
- PersonaConfigDecl -> PersonaConfigDeclAst
- PersonaConfigBody -> PersonaConfigBodyAst
- PersonaConfigFieldList -> PersonaConfigFieldListAst
- PersonaConfigField -> PersonaConfigFieldAst
- ClusterCognitionDecl -> ClusterCognitionDeclAst
- ClusterConfigDecl -> ClusterConfigDeclAst
- ClusterCognitionBody -> ClusterCognitionBodyAst
- ClusterConfigBody -> ClusterConfigBodyAst
- ClusterFieldList -> ClusterFieldListAst
- ClusterField -> ClusterFieldAst
- ChorusDecl -> ChorusDeclAst
- ChorusBody -> ChorusBodyAst
- ChorusSection -> ChorusSectionAst
- ChorusAssembliesBlock -> ChorusAssembliesBlockAst
- ChorusAssembliesList -> ChorusAssembliesListAst
- ChorusAssemblyEntry -> ChorusAssemblyEntryAst
- ChorusRoutingBlock -> ChorusRoutingBlockAst
- ChorusProvidersBlock -> ChorusProvidersBlockAst
- ChorusMemoryBlock -> ChorusMemoryBlockAst
- ChorusSafetyBlock -> ChorusSafetyBlockAst
- ChorusExecutionBlock -> ChorusExecutionBlockAst
- ChorusUsesField -> ChorusUsesFieldAst
- ChorusUseProfileField -> ChorusUseProfileFieldAst
- ChorusMetadataBlock -> ChorusMetadataBlockAst
- ChorusGovernanceBlock -> ChorusGovernanceBlockAst
- ChorusCompatibilityBlock -> ChorusCompatibilityBlockAst
- ScenaDecl -> ScenaDeclAst
- ScenaBody -> ScenaBodyAst
- ScenaSection -> ScenaSectionAst
- ScenaStageDecl -> ScenaStageDeclAst
- ScenaStageGovernance -> ScenaStageGovernanceAst
- ScenaStageBody -> ScenaStageBodyAst
- ScenaStageItem -> ScenaStageItemAst
- ScenaInvocationStmt -> ScenaInvocationStmtAst
- ScenaInvocationArgs -> ScenaInvocationArgsAst
- ScenaInvocationArg -> ScenaInvocationArgAst
- ScenaTransitionStmt -> ScenaTransitionStmtAst
- ScenaResourcesBlock -> ScenaResourcesBlockAst
- ScenaResourceCategory -> ScenaResourceCategoryAst
- ScenaResourceCategoryName -> ScenaResourceCategoryNameAst
- ScenaResourceEntry -> ScenaResourceEntryAst
- ScenaProvidersBlock -> ScenaProvidersBlockAst
- ScenaProviderEntry -> ScenaProviderEntryAst
- ScenaMemoryBlock -> ScenaMemoryBlockAst
- ScenaMemoryEntry -> ScenaMemoryEntryAst
- ScenaSafetyBlock -> ScenaSafetyBlockAst
- ScenaSafetyEntry -> ScenaSafetyEntryAst
- ScenaIngressBlock -> ScenaIngressBlockAst
- ScenaIngressEntry -> ScenaIngressEntryAst
- ScenaIngressField -> ScenaIngressFieldAst
- ScenaAllowBlock -> ScenaAllowBlockAst
- ScenaDenyBlock -> ScenaDenyBlockAst
- ScenaArtifactPattern -> ScenaArtifactPatternAst
- ScenaPatternValue -> ScenaPatternValueAst
- ScenaRegistryBlock -> ScenaRegistryBlockAst
- ScenaRegistryEntry -> ScenaRegistryEntryAst
- ScenaRunBlock -> ScenaRunBlockAst
- ScenaUsesField -> ScenaUsesFieldAst
- ScenaMetadataBlock -> ScenaMetadataBlockAst
- ScenaGovernanceBlock -> ScenaGovernanceBlockAst
- ScenaCompatibilityBlock -> ScenaCompatibilityBlockAst
- ExpansionDecl -> ExpansionDeclAst
- ExpansionCategory -> ExpansionCategoryAst
- ExpansionBody -> ExpansionBodyAst
- ExpansionFieldList -> ExpansionFieldListAst
- ExpansionField -> ExpansionFieldAst
- ExpansionMapField -> ExpansionMapFieldAst
- ExpansionUsesField -> ExpansionUsesFieldAst
- ExpansionUsesBlock -> ExpansionUsesBlockAst
- ExpansionUseEntry -> ExpansionUseEntryAst
- AssemblyDecl -> AssemblyDeclAst
- AssemblyBody -> AssemblyBodyAst
- AssemblyFieldList -> AssemblyFieldListAst
- AssemblyField -> AssemblyFieldAst
- ProfileDecl -> ProfileDeclAst
- ProfileBody -> ProfileBodyAst
- ProfileFieldList -> ProfileFieldListAst
- ProfileFieldDecl -> ProfileFieldDeclAst
- ProfilePostureField -> ProfilePostureFieldAst
- PostureDecl -> PostureDeclAst
- PostureBody -> PostureBodyAst
- PostureFieldList -> PostureFieldListAst
- PostureFieldDecl -> PostureFieldDeclAst
- PostureRequiresField -> PostureRequiresFieldAst
- PostureForbidsField -> PostureForbidsFieldAst
- PostureDefaultsField -> PostureDefaultsFieldAst
- PostureCompatibilityField -> PostureCompatibilityFieldAst
- AssemblyInputsField -> AssemblyInputsFieldAst
- AssemblyOutputsField -> AssemblyOutputsFieldAst
- AssemblyUsesField -> AssemblyUsesFieldAst
- UsesBlock -> UsesBlockAst
- UsesEntry -> UsesEntryAst
- AssemblyGraphField -> AssemblyGraphFieldAst
- GraphBlock -> GraphBlockAst
- GraphEdge -> GraphEdgeAst
- GraphDirective -> GraphDirectiveAst
- AssemblyNodesField -> AssemblyNodesFieldAst
- NodesBlock -> NodesBlockAst
- NodeDecl -> NodeDeclAst
- NodeBody -> NodeBodyAst
- NodeFieldList -> NodeFieldListAst
- NodeField -> NodeFieldAst
- GenericBlockField -> GenericBlockFieldAst
- NodeArgsField -> NodeArgsFieldAst
- NodeRoutingField -> NodeRoutingFieldAst
- NodeProvidersField -> NodeProvidersFieldAst
- NodeModelsField -> NodeModelsFieldAst
- NodeExecutionField -> NodeExecutionFieldAst
- NodeMemoryField -> NodeMemoryFieldAst
- AssemblyOverridesField -> AssemblyOverridesFieldAst
- OverridesBlock -> OverridesBlockAst
- OverrideEntry -> OverrideEntryAst

## 4. Scena Semantics (Authoritative)

### 4.1 Deterministic Stage Execution Model

- Stage graph is formed only from ScenaStageDeclAst nodes plus explicit transition statements.
- Entry stage is the first stage by source order unless a later Lane C tranche introduces explicit entry syntax in EBNF.
- Within a stage, ScenaInvocationStmtAst nodes execute in source order.
- Stage termination occurs on first transition statement whose condition resolves true, with priority:
  1. when predicates in source order
  2. goto fallback
  3. on_error target for failure path
- No implicit transitions are created by compiler stages.

### 4.2 Transition Semantics

- goto target must resolve to a declared stage identifier in same scena.
- when predicate consumes ValueAst and lowers to canonical predicate representation before IR emission.
- on_error target must resolve statically and must not alias an undefined stage.
- Transition selection is deterministic for equivalent inputs and equivalent normalized predicate values.

### 4.3 Invocation Semantics (tool and memory)

- invocation_kind is constrained to tool or memory by grammar.
- target is an IdentifierAst and must bind to compile-time registry metadata for static validation where available.
- args are deterministic argument vectors:
  - keyed args preserve source order then key lexical tiebreak.
  - positional args preserve source order.
- argument values evaluate as pure language values during lowering; no runtime provider behavior is embedded into IR.

### 4.4 Block Semantics

- resources/providers/memory/safety/ingress blocks are declarative data surfaces in this tranche.
- allow/deny blocks define static artifact pattern policies.
- registry block defines static registry declarations.
- run block binds scena to exactly one chorus NameWithVersion.
- metadata/governance/compatibility blocks are canonical metadata sources for propagation.

### 4.5 Persona and Capability Semantics

- Persona usage enters through uses block aliases and profile/governance metadata surfaces.
- Capability constraints enter through policy/governance metadata and invocation targeting.
- Persona and capability claims are compile-time declarations requiring static consistency checks.
- Forbidden combinations are compile-time errors (see Section 7).

### 4.6 Metadata Propagation Semantics

- Metadata propagation boundary chain:
  1. declaration-level metadata maps
  2. scena-level block metadata
  3. stage-level governance annotation
  4. invocation-level argument metadata
  5. IR node metadata envelopes
- Canonical key ordering is required before digest or projection surfaces.

### 4.7 Governance and Compatibility Semantics

- governance and compatibility maps are first-class, immutable semantic inputs.
- compatibility constraints are enforced as static preconditions before C.compiler.contract-alignment projection.
- governance profile references must resolve to known profile declarations or supported defaults.

### 4.8 Registry and Run Semantics

- registry entries are static contracts for resolver/evaluator integration surfaces.
- run { chorus: NameWithVersion } is required for scena -> chorus binding when execution intent is declared.
- unresolved chorus references are static errors.

### 4.9 Scena -> Chorus Binding Semantics

- Binding is declarative and compile-time checkable.
- Bound chorus must satisfy compatibility/governance constraints propagated from scena.
- Binding metadata participates in deterministic digest surfaces.

## 5. IR v2 Specification (Authoritative)

### 5.1 IR v2 Design Goal

IR v2 is a deterministic execution graph contract derived fully from AST and semantic normalization, with no runtime-only or evaluator/provider implementation logic.

### 5.2 IR v2 Node Types

- IrFileV2Node
  - declarations: list[IrDeclV2Node]
  - metadata: IrMetadataEnvelopeNode

- IrScenaV2Node
  - scena_id
  - name_with_version
  - stages: list[IrStageV2Node]
  - resources/providers/memory/safety/ingress policies
  - allow/deny policy surfaces
  - registry entries
  - run_binding
  - metadata/governance/compatibility

- IrStageV2Node
  - stage_id
  - stage_name
  - governance_annotation
  - invocations: list[IrInvocationV2Node]
  - transitions: list[IrTransitionV2Node]
  - metadata

- IrInvocationV2Node
  - invocation_id
  - invocation_kind (tool|memory)
  - target
  - args
  - capability_surface
  - persona_surface
  - metadata

- IrTransitionV2Node
  - transition_id
  - from_stage_id
  - transition_kind (goto|when|on_error)
  - predicate_normalized (when only)
  - to_stage_id
  - metadata

- IrPolicyV2Node
  - allow_patterns
  - deny_patterns
  - safety/memory/provider/ingress policies

- IrRegistryV2Node
  - entries

- IrRunBindingV2Node
  - chorus_name_with_version

- IrMetadataEnvelopeNode
  - schema_version
  - determinism_profile
  - lineage_surface
  - persona_surface
  - capability_surface
  - governance_surface
  - compatibility_surface
  - diagnostics_surface

### 5.3 IR v2 Edges

- Control-flow edges
  - StageControlEdge: IrStageV2Node -> IrStageV2Node for goto/when/on_error.
- Data-flow edges
  - InvocationDataEdge: IrInvocationV2Node -> IrInvocationV2Node for ordered stage-internal dependency sequence.
  - ResourceBindingEdge: IrScenaV2Node -> IrInvocationV2Node for resources/providers/memory/ingress/safety declarations.
- Metadata-flow edges
  - MetadataPropagationEdge: declaration/scena/stage/invocation -> destination node.
  - GovernanceCompatibilityEdge: governance/compatibility surfaces -> validation surfaces.

### 5.4 IR v2 Metadata Fields

Mandatory IR metadata fields:
- ir_schema_version
- source_digest
- canonicalization_version
- determinism_profile_id
- governance_profile_id
- compatibility_profile_id
- persona_ids_in_scope
- capability_ids_in_scope
- lineage_partition_key (optional, deterministic)
- lineage_reconcile_key (optional, deterministic)
- error_surface_tags

### 5.5 IR v2 Determinism Surfaces

- canonical source-order vectors for declarations/stages/invocations/transitions
- canonical key-ordering for maps
- normalized predicate serialization for when
- stable node-id derivation from canonical tuples
- deterministic metadata merge order

### 5.6 IR v2 Distributed Lineage Surfaces

- lineage_partition_key
- lineage_commit_chain_anchor
- lineage_reconcile_key
- lineage_origin_node
- distributed_equivalence_group

All lineage fields are declarative and deterministic.

### 5.7 Persona/Capability Surfaces in IR

- persona_surface
  - declared aliases
  - inherited scopes
  - effective persona constraints
- capability_surface
  - required capabilities
  - forbidden capabilities
  - allowed providers (declarative only)

### 5.8 Error Surfaces in IR

Canonical error families for C.language.contract-definition output:
- E-CA-SYNTAX-* (EBNF conformance and parse shape)
- E-CA-AST-* (AST completeness and production coverage)
- E-CA-SEM-* (semantic validity)
- E-CA-IR-* (IR construction and graph integrity)
- E-CA-META-* (metadata and propagation failures)
- E-CA-PER-* (persona enforcement violations)
- E-CA-CAP-* (capability enforcement violations)
- E-CA-DET-* (determinism violations)

## 6. Distributed Metadata Surfaces

### 6.1 Propagation Rules

- Distributed metadata originates from scena metadata/governance/compatibility and optional declaration-level maps.
- Propagation is monotonic and append-only by boundary, never mutating previously-sealed keys.
- Boundary precedence is fixed: declaration < scena < stage < invocation.

### 6.2 Lineage Surfaces

- lineage_partition_key: deterministic partition hint.
- lineage_commit_chain_anchor: deterministic parent chain anchor.
- lineage_reconcile_key: deterministic reconcile identity.
- lineage_origin_node: source declaration identity.

### 6.3 Distributed Safety Surfaces

- safety block entries propagate to every invocation in scope.
- allow/deny policies produce deterministic artifact admission surfaces.
- safety metadata cannot be erased by lower scopes.

### 6.4 Cross-Node Metadata Invariants

- equivalent source inputs must emit equal metadata envelopes.
- all propagated metadata keys must be present or explicitly null with stable semantics.
- no metadata edge may depend on runtime clock, random, or external service state.

### 6.5 Distributed Determinism Surfaces

- deterministic partition/reconcile keys from canonical values only.
- deterministic metadata envelope hashes.
- deterministic lineage edge ordering by source order plus lexical tiebreak.

## 7. Persona and Capability Enforcement Surfaces

### 7.1 Persona Usage Rules

- Every persona alias used in semantic surfaces must be declared in uses or inherited declarations.
- Stage-level persona governance annotations must bind to known persona scope markers.
- Persona references are compile-time resolvable symbols.

### 7.2 Capability Binding Rules

- Capability requirements must be representable in metadata/governance surfaces.
- Invocation targets requiring capabilities must resolve to compatible capability declarations.
- Unresolvable capability requirements are compile-time errors.

### 7.3 Capability Scoping Rules

- Declaration-level capability defaults may be narrowed by scena and stage scope.
- Narrowing is permitted; widening beyond parent constraints is forbidden.
- Invocation-level claims cannot exceed stage or scena capability envelopes.

### 7.4 Forbidden Persona/Capability Combinations

Compile-time forbidden patterns include:
- persona alias unresolved + capability required.
- capability forbidden by posture/governance map but required by invocation.
- multiple persona scopes with contradictory hard constraints for same invocation.
- missing compatibility contract where persona-capability mapping requires it.

### 7.5 Persona Inheritance Semantics

- Inheritance order: declaration defaults -> scena uses/governance -> stage governance annotation -> invocation metadata.
- Child scope may constrain parent scope but not violate parent hard constraints.
- Inheritance resolution must be deterministic and acyclic.

### 7.6 Persona Metadata Surfaces

Required persona metadata fields:
- persona_alias
- persona_id (resolved)
- persona_scope_level
- persona_constraints_digest
- persona_governance_profile

## 8. Lowering Preconditions for C.compiler.contract-alignment

C.compiler.contract-alignment may only lower C.language.contract-definition outputs when all preconditions hold:
- Full one-production-per-node AST coverage is satisfied.
- All stage/transition targets resolve.
- Metadata envelope keys are canonicalized.
- Persona/capability constraints are statically resolved.
- Determinism profile fields are fully populated.
- No C.language.contract-definition hard error families remain.

## 9. Projection Preconditions for C.compiler.contract-alignment (IR v2 -> EffectiveIR v2)

Projection is permitted only when:
- IrScenaV2Node graph is connected for declared execution paths.
- Every transition edge has a valid target stage.
- Metadata propagation edges are complete.
- Persona/capability surfaces are non-contradictory.
- Distributed lineage fields satisfy invariant schema.

## 10. Static Analysis Preconditions for C.C

C.C static analysis must assume:
- AST and IR schema completeness from C.language.contract-definition.
- deterministic ordering vectors available.
- canonical diagnostics schema available.
- persona/capability enforcement surfaces are explicit and machine-checkable.
- governance/compatibility metadata are normalized and stable.

## 11. Determinism and Integrity Invariants

- D1: Equivalent EBNF-conformant source yields equivalent AST and IR v2 artifacts.
- D2: All node IDs and ordering vectors are stable under repeated compilation.
- D3: Metadata propagation is deterministic and monotonic by boundary order.
- D4: Persona/capability enforcement never depends on runtime-only data.
- D5: Error code family and envelope shape are deterministic for equivalent failures.

## 12. Compliance Statement for C.language.contract-definition

This document is the authoritative C.language.contract-definition language contract for:
- Scena language definition anchored on spec/chord.ebnf.
- EBNF-derived complete AST model.
- Scena semantics contract.
- IR v2 node/edge/metadata/determinism specification.
- Distributed metadata and persona/capability compile-time enforcement surfaces.
- Preconditions for C.compiler.contract-alignment and C.C.

No EBNF mutation, parser patching, AST patching, or non-EBNF construct introduction is authorized by this tranche.
