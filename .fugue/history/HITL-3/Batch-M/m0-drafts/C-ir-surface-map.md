# C — IR Surface Map (Batch M, Phase M.0.C — DRAFT)

- Author: read-only analysis agent (M.0.C)
- Date: 2026-09-25
- Scope: IR/dataclass surface inventory across `chord/ir`, `chord/pipeline_v2`, `chorais/natos`, `chorais/runtime`, `chorais/scena`, `cognition`, provenance machinery, round-trip/golden test surfaces.
- Governance bindings applied: M-R3 (no IR/grammar duplication), C-Q1 (conceptual ProviderIR/RuntimeIR/ProvenanceIR/CognitionIR must map onto existing classes unless a proven gap exists).
- Excluded per instructions: `.wt-prek/` (stale, non-authoritative — its `chord/ir/types.py` shows a shorter AssemblyIR/PersonaIR and must NOT be cited as current state), `.venv*`, `__pycache__`, `graphify-out/`.
- No tests were run; no files modified other than this draft. All line refs are `file:line` relative to repo root, prefixed `chorais/`.

---

## 1. Template D — IR Surface Map

### 1.1 `chorais/chord/ir/types.py` — authoritative compile-time IR (L1–1101, 78 classes + 1 alias)

Provenance preamble: `PROVENANCE_AUTHORED/_DERIVED/_INJECTED` constants at `chorais/chord/ir/types.py:69-71`; helper functions `is_injected` L183-185, `tag_derived` L188-196, `tag_derived_mapping` L199-201, `strip_injected_values` L204-212. `__all__` at L1025-1101.

| # | IR Surface | Location | Semantics | Overlaps | Gaps | Recommended Action |
|---|---|---|---|---|---|---|
| 1 | `ValueIR` | types.py:74-78 | Base class for all authored/derived/injected values; carries `provenance: str` (kw_only, compare=False, repr=False) | — | provenance is a bare `str`, not a `Literal` | Amend to `Literal["authored","derived","injected"]` (existing-class amendment, no new type) |
| 2 | `ScalarIR` | types.py:81-82 | Marker base for scalar values | — | — | Keep |
| 3 | `StringIR` | types.py:85-87 | `value: str` | — | — | Keep |
| 4 | `NumberIR` | types.py:90-92 | `value: float \| int` | — | — | Keep |
| 5 | `BooleanIR` | types.py:95-97 | `value: bool` | — | — | Keep |
| 6 | `NullIR` | types.py:100-102 | Empty scalar | — | — | Keep |
| 7 | `ListIR` | types.py:105-107 | `items: list[ValueIR]`; empty ListIR = explicit-remove in inheritance (inheritance.py:80-81) | — | — | Keep |
| 8 | `MapIR` | types.py:110-112 | `entries: dict[str, ValueIR]`; also carries `_conflicts` conflict records (K.2) | overlaps pipeline_v2 raw dicts | — | Keep |
| 9 | `ReferenceIR` | types.py:115-117 | `path: list[str]` dotted reference | — | — | Keep |
| 10 | `FilterCallIR` | types.py:120-125 | Interpolation filter invocation: `name`, `args: list[ValueIR]` | `PipeCallIR` alias types.py:129 | dual naming (filters/pipes) | Keep; retire `PipeCallIR` alias in M.2 (R10) |
| 11 | `InterpolationIR` | types.py:132-162 | `reference: ReferenceIR`, `format`, `filters: list[FilterCallIR]`; custom `__init__` accepts legacy `pipes=` | `pipes` property alias L157-162 | — | Keep |
| 12 | `InterpolatedStringIR` | types.py:165-167 | `parts: list[str \| InterpolationIR]`, ValueIR subclass | — | — | Keep |
| 13 | `HeredocIR` | types.py:170-176 | `tag`, `raw`, `terminator`, `content`, `interpolations` | — | — | Keep |
| 14 | `NameVersionRef` | types.py:215-228 | `name@version` reference (EBNF NameWithVersion); `from_string` L225-228 | overlaps `UseIR`, `DependencyIR`, `NameVersionRef`-shaped dicts | — | Keep |
| 15 | `UseIR` | types.py:231-236 | `kind: Literal["persona","cluster","assembly"]`, name/version/alias — persona/cluster/assembly uses block | overlaps `DependencyIR` (scena/chorus form) | two uses-block shapes | Unify or document the persona-vs-scena split in M.1 grammar inventory |
| 16 | `EdgeIR` | types.py:239-242 | `source`, `target` — graph edge | overlaps `DependencyEdgeIR` (stage wait edges) | distinct semantics — keep both | Keep |
| 17 | `GraphDirectiveIR` | types.py:245-249 | graph directive: `name`, `reference`, `params` | — | — | Keep |
| 18 | `EventRouteIR` | types.py:252-256 | `event`, `target`, `source="any"` | — | — | Keep |
| 19 | `ErrorRouteIR` | types.py:259-262 | `source`, `target` | — | — | Keep |
| 20 | `HookIR` | types.py:265-268 | `name`, `body: dict[str, ValueIR]` | — | — | Keep |
| 21 | `SignalIR` | types.py:271-274 | `name`, `description` | — | — | Keep |
| 22 | `NodeIR` | types.py:277-289 | Graph node: `id`, `using`, args/routing/providers/models/execution/memory, generic_blocks, hooks, signals | — | — | Keep |
| 23 | `GraphIR` | types.py:292-298 | nodes/edges/directives/event_routes/error_routes | overlaps `NormalizedGraph` (L565-572, effective form) | — | Keep both (authored vs normalized) |
| 24 | `OverrideIR` | types.py:301-306 | `target_kind`, `target_name`, `target_version`, `fields` — assembly override | — | — | Keep |
| 25 | `ExpansionDependencyIR` | types.py:309-314 | category/name/version/alias for expansion deps | overlaps `DependencyIR` | near-shape duplicate | M.1: consider converging on DependencyIR (needs grammar check) |
| 26 | `ExpansionIR` | types.py:317-324 | expansion decl: name/version/category/fields/uses/profile | — | — | Keep |
| 27 | `ProfileDefinitionIR` | types.py:327-348 | profile: identity/governance/compatibility/metadata + `pretty()` | overlaps `GovernanceEnvelopeIR` keys | — | Keep |
| 28 | `PostureDefinitionIR` | types.py:351-372 | posture: requires/forbids/defaults/compatibility/metadata + `pretty()` | — | — | Keep |
| 29 | `GovernanceEnvelopeIR` | types.py:375-411 | Shared governance envelope: posture_ref, profiles, 9 dict surfaces + `pretty()` | embedded in all 5 Effective entities | — | Keep — this is the governance-envelope carrier |
| 30 | `AssemblyIR` | types.py:414-440 | **Authored assembly IR** (grammar-facing): 23 fields incl. inputs/outputs/uses/graph/nodes/overrides/hooks/signals/memory/metadata + H.3.3 merge_report/conflicts/inheritance_traces | **DUPLICATE NAME** with pipeline_v2/assembly_lowering.py:84-102 | — | M.2 R1: rename the pipeline_v2 twin |
| 31 | `PersonaIR` | types.py:443-466 | **Authored persona IR** (Batch K contract, 7 canonical surfaces: cognition/config/overrides/imports/inheritance/visibility/capabilities + K.1 identity/governance/compatibility/profile). Comment L445-452: no `uses` field — uses merges resolve into cognition/config | **DUPLICATE NAME** with pipeline_v2/assembly_lowering.py:31-53 | — | Authoritative; M.2 R1 renames the twin |
| 32 | `ClusterIR` | types.py:469-484 | Cluster authored IR — identical surface shape to PersonaIR (cognition/config/...) | mirrors PersonaIR 1:1 | — | Keep; candidate for shared-base refactor (low priority) |
| 33 | `PersonaEffectiveIR` | types.py:487-514 | Resolved persona: `fields` (merged cognition+config) + 7 `persona_*` mirrors + governance_envelope + `pretty_governance()` | overlaps `GovernanceEnvelopeIR`; naming uses **suffix** convention | — | Keep (naming ruling R4) |
| 34 | `ClusterEffectiveIR` | types.py:517-533 | Resolved cluster — same shape as PersonaEffectiveIR minus persona_* mirrors | — | — | Keep |
| 35 | `EffectiveAssemblyIR` | types.py:536-562 | Resolved assembly: uses→`dict[str, NameVersionRef]`, graph `GraphIR \| NormalizedGraph`, H.3.3 merge reporting. **Prefix** convention | naming inconsistency vs #33/#34 | — | M.2 R4: rename → `AssemblyEffectiveIR` |
| 36 | `NormalizedGraph` | types.py:565-572 | adjacency + reverse_adjacency effective graph | overlaps GraphIR | — | Keep |
| 37 | `AssemblyRefIR` | types.py:575-581 | alias/name/version ref in chorus | overlaps UseIR/NameVersionRef | third name-shape variant | M.1 grammar inventory: document aliasing rules |
| 38 | `RoutingIR` | types.py:584-586 | `values: dict[str, ValueIR]` wrapper | thin wrapper family (#39-43) | — | Keep (grammar-anchored) |
| 39 | `ProviderConfigIR` | types.py:589-591 | `values: dict[str, ValueIR]` — provider config is a **bare value map**, no provider identity/version/capability fields | "ProviderIR" concept — see §4 | identity lives elsewhere (runtime ProviderRef, provider_binding_v1) | Map-and-extend (C-Q1): extend here or amend `ProviderRegistryRecordV1`; do NOT create ProviderIR |
| 40 | `MemoryConfigIR` | types.py:594-596 | `values` wrapper | — | — | Keep |
| 41 | `SafetyConfigIR` | types.py:599-601 | `values` wrapper | — | — | Keep |
| 42 | `ExecutionFlagsIR` | types.py:604-606 | `values` wrapper | — | — | Keep |
| 43 | `MetadataIR` | types.py:609-611 | `values` wrapper | overlaps 6 other metadata surfaces (see §6) | — | Keep |
| 44 | `ResourceCategoryIR` | types.py:614-617 | `name`, `entries: dict[str, ScalarIR]` | — | — | Keep |
| 45 | `ResourcesIR` | types.py:620-622 | `categories: dict[str, ResourceCategoryIR]` | — | — | Keep |
| 46 | `IngressEntryIR` | types.py:625-628 | `name`, `fields: dict[str, ScalarIR]` | — | — | Keep |
| 47 | `IngressIR` | types.py:631-633 | `entries` | — | — | Keep |
| 48 | `ArtifactPatternIR` | types.py:636-639 | `kind`, `pattern` | — | — | Keep |
| 49 | `AllowIR` | types.py:642-644 | `patterns: dict[str, ArtifactPatternIR \| list[...]]` | AllowIR/DenyIR twins | — | Keep |
| 50 | `DenyIR` | types.py:647-649 | same shape as AllowIR | — | — | Keep |
| 51 | `RegistryOverlayIR` | types.py:652-654 | `entries: dict[str, ScalarIR]` | — | — | Keep |
| 52 | `RunChorusIR` | types.py:657-660 | name/version run target | — | — | Keep |
| 53 | `InvocationIR` | types.py:663-676 | kind/target/arguments/source_order + J.3 `dsl_name` + J.2 `seq`/`logical_tick` | near-dup `InvocationIRv2` (pipeline_v2/types.py:57-61) | — | Authoritative; V2 is a projection (M.2 R2) |
| 54 | `TransitionIR` | types.py:679-685 | `kind: Literal["goto","when","on_error"]`, target_stage, predicate, source_order, origin | field-identical to `RuntimeTransition` (hydration.py:358-369); 3 predicate vocabularies exist (see §6) | — | Keep; unify predicate vocabulary (M.2 R6) |
| 55 | `WithBlockIR` | types.py:688-693 | aggregate with-blocks scoped to personas | — | — | Keep |
| 56 | `AsBlockIR` | types.py:696-707 | `as tool { ... }` typing anchor, flattened at lowering | — | — | Keep |
| 57 | `StageGovernanceIR` | types.py:710-712 | `metadata` wrapper | — | — | Keep |
| 58 | `DependencyEdgeIR` | types.py:715-726 | typed wait edge: target_stage/seq/barrier/source_order | overlaps `wait_for` list on StageIR (L757) | dual representation by design (docstring L717-721) | Keep |
| 59 | `ConcurrencyDeterminismIR` | types.py:729-736 | SC-1…SC-7 determinism scoring | — | — | Keep |
| 60 | `StageIR` | types.py:739-776 | Stage: invocations/transitions/governance + G.2 raising flags + G.3/G.4/G.5 semantics + J.2/J.3 determinism + replay_metadata | near-dups: `StageIRv2`, `RuntimeStage`, `ExecutableStage`, `CanonicalStage`, `ExecutionStage`, `StageAST`, `ExpandedStage`, `SemanticStageV2` | — | Authoritative authored form; lifecycle documented in M.2 R6 |
| 61 | `DependencyIR` | types.py:779-813 | scena/chorus uses ref: dependency_type/name/version/alias; legacy `kind=` alias accepted (L793-813) | overlaps `UseIR`, `ExpansionDependencyIR`, `NameVersionRef` | legacy alias in constructor | Keep; grammar contract test in M.1/M.6 |
| 62 | `ChorusIR` | types.py:816-835 | Top-level chorus decl: assemblies/routing/providers/memory/safety/execution/uses/metadata + K.1 governance keys + concurrency_determinism | — | — | Keep |
| 63 | `ChorusEffectiveIR` | types.py:838-862 | Resolved chorus (suffix convention) | — | — | Keep |
| 64–74 | `ResourceCategoryEffectiveIR`, `ResourcesEffectiveIR`, `ProviderConfigEffectiveIR`, `MemoryConfigEffectiveIR`, `SafetyEffectiveIR`, `IngressEntryEffectiveIR`, `IngressEffectiveIR`, `AllowEffectiveIR`, `DenyEffectiveIR`, `RegistryOverlayEffectiveIR`, `RunChorusEffectiveIR` | types.py:865-920 | Effective mirrors of #44-52 — field-identical to authored twins except `SafetyEffectiveIR` drops "Config" from the name | suffix naming inconsistency (Safety drops Config, Provider/Memory keep it) | — | Keep; naming note in §6 |
| 75 | `ScenaArtifactGraphEffectiveIR` | types.py:923-928 | personas/clusters/assemblies/choruses lists | — | — | Keep |
| 76 | `ScenaEffectiveIR` | types.py:931-963 | Resolved scena: resources/providers/memory/safety/ingress/allow/deny/registry/run/stages/entry_stage/uses/artifact_graph/metadata/governance_envelope + H.3.3 + ORD/SC/RPL fields | umbrella of the Effective family | — | Keep |
| 77 | `ScenaIR` | types.py:966-1005 | Authored scena decl (mirrors ChorusIR shape + stage semantics + G.2 raising flags block_presence) | overlaps `ScenaIRv2`, `ScenaIRWithPersonaMetadata` | — | Authoritative |
| 78 | `ChordFileIR` | types.py:1008-1022 | Root container: personas/clusters/assemblies/profiles/postures/expansions/choruses/scenas | — | — | Keep |
| — | `PipeCallIR` | types.py:129 | Legacy alias `= FilterCallIR` | alias, not a class | — | Retire in M.2 (R10) |

**Companions in `chord/ir/`** (machinery, not new entities):

| Module | Contribution | Ref |
|---|---|---|
| `builder.py` | `IRBuilder` — AST→IR orchestrator (`build_file_ir`, `build_persona_ir`, `build_cluster_ir`, `build_assembly_ir`); J.3 DSL-name mapping helpers `_is_capitalcase_dsl_name` L92-99, `_dsl_name_to_provider_id` L102-112 | chord/ir/builder.py:117-127 |
| `effective_builder.py` | `EffectiveIRBuilder` — validated IR → Effective IR (L287-297); `build_effective_persona` L2188, `build_effective_cluster` L2268, `build_effective_assembly` L2328, `build_chorus_effective_ir` L2441, `build_scena_effective_ir` L3074; `ResolutionContext` L249-253; `ScenaRegistry` protocol L256-265; `GovernanceDiagnostic` L160-170 + `GovernanceDiagnosticCode` L141-151 + 15 error classes L117-221. This is where `tag_derived_mapping` provenance tagging is applied at profile/posture resolution | chord/ir/effective_builder.py |
| `raising.py` | IR→Chord raising: `raise_chord_file` L60-70, `raise_persona_to_chord` L87-97 (**provenance enforcement**: strips INJECTED via `strip_injected_values`, L105-109; Addendum 7 §4 no-uses-reconstruction), `raise_scena_to_chord` L198-208, stage/invocation/transition/value/resources raisers L316-566. L-Q1 retrofit applied here (stage-key asymmetry fix, see §5) | chord/ir/raising.py |
| `inheritance.py` | Persona inheritance: `InheritanceRegistry` L58-68, `PersonaEntry` L44-47, `InheritanceResult` L51-54, `_merge_values` L84-94, `build_effective_persona_with_inheritance` L154-164; 5 error classes L23-40; explicit-remove = empty ListIR L80-81 | chord/ir/inheritance.py |
| `normalizer.py` | `GraphNormalizer` L67-77 for `EffectiveAssemblyIR` → `NormalizedGraph`; 10 error classes L19-64 | chord/ir/normalizer.py |
| `audit_consistency.py` | `ConsistencyAuditor` L53-63 (`audit_scena`), `ConsistencyIssue` L25-30, `StageGraphAnalysis` L34-44, `audit_ir_equivalence` L447-457 (IR1↔IR2 equivalence used by round-trip verification) | chord/ir/audit_consistency.py |
| `validator.py` | `IRValidationIssue` L61-65, `IRValidationError` L68-72 + 20+ typed subclasses (chorus/scena trees L103-144) | chord/ir/validator.py |
| `interpolation_validator.py` | `InterpolationValidator` L83-93, `InterpolationValidationError` L71-80 | chord/ir/interpolation_validator.py |
| `filter_evaluator.py`, `filter_registry.py`, `pipe_registry.py` | Filter/pipe execution + registries (support machinery; not IR entity holders — not deeply inventoried, marked UNKNOWN-detail) | chord/ir/ |

### 1.2 `chord/pipeline_v2/` — shadow V2 IR family + assembly lowering

| IR Surface | Location | Semantics | Overlaps | Gaps | Recommended Action |
|---|---|---|---|---|---|
| `PersonaIR` | chord/pipeline_v2/assembly_lowering.py:31-53 | H.1/H.2 normalized persona **metadata record**: `name`, `extends`, `metadata: Dict[str,Any]`, `injected_keys: Set[str]`, `to_dict()`; frozen | **DUPLICATE NAME** with types.py:443-466 — different semantics | predates Batch K 7-surface contract | M.2 R1: rename (e.g. `PersonaResolutionRecord`) — M-R3/C-Q1 |
| `ScenaIRWithPersonaMetadata` | assembly_lowering.py:56-81 | Intermediate: name/version/stages/persona_metadata/personas | name-collision-ish with `ScenaIR` but distinct name | — | Rename in R1 for clarity (lower risk) |
| `AssemblyIR` | assembly_lowering.py:84-102 | Lowered-assembly **container**: personas + scenas + defaults_applied; frozen | **DUPLICATE NAME** with types.py:414-440 — different semantics | holds no graph/nodes/uses | M.2 R1: rename (e.g. `AssemblyLoweringResult`) |
| `AssemblyLoweringError`, `PersonaResolutionError`, `ScenaNormalizationError` | assembly_lowering.py:109-121 | error types (subclass `ChordParseError`) | — | — | Keep |
| `PersonaMetadataValidator` | assembly_lowering.py:157-266 | whitelist validation, type-conflict detection, registry defaults | — | — | Keep |
| `ErrorEnvelopeV2` | chord/pipeline_v2/types.py:6-13 | code/family/message/semantic_boundary/determinism_profile_id | overlaps `CanonicalError` (scena + runtime TypedDict) | — | Keep; note in §6 |
| `DistributedLineageV2` | types.py:16-23 | partition/lease/commit/reconcile/replay keys + vector | — | — | Keep |
| `DeterminismMetadataV2` | types.py:26-31 | profile_id/ordering_profile/canonicalization_version/replay_mode | — | — | Keep |
| `PersonaMetadataV2` | types.py:34-38 | persona_id/policy_version/scope | — | — | Keep |
| `CapabilityMetadataV2` | types.py:40-44 | capability_id + `provider_candidates: tuple[str,...]` | provider-binding concept (see §1.6) | — | Keep |
| `MetadataV2` | types.py:46-53 | schema_version + governance/replay/diagnostics/extra | overlaps 7 metadata surfaces | — | Keep |
| `InvocationIRv2` | types.py:56-61 | kind/target/arguments/source_order — **frozen projection of `InvocationIR`** that drops `dsl_name`, `seq`, `logical_tick` | near-duplicate of types.py:663-676 | fidelity loss vs authoritative IR | M.2 R2: make V2 a projection/regenerate from one definition |
| `TransitionIRv2` | types.py:64-69 | kind/target_stage_id/predicate/source_order | near-dup of `TransitionIR` (renames target_stage→target_stage_id) | — | R2 |
| `StageIRv2` | types.py:72-79 | id/name/source_order + tuple invocations/transitions + governance dict | near-dup of `StageIR` (loses all G.2/G.3/J.x metadata) | — | R2 |
| `ScenaIRv2` | types.py:82-94 | name/version/entry_stage_id/run_target/stages + MetadataV2/Persona/Capability/Distributed/Determinism + errors | near-dup of `ScenaIR` | — | R2 |
| `EffectiveInvocationIRv2` / `EffectiveTransitionIRv2` / `EffectiveStageIRv2` | types.py:97-120 | field-identical to the non-Effective V2 twins (identity copy) | **intra-file duplication** — Effective* is structurally identical to base V2 | — | R2: collapse unless a real effective-phase divergence exists |
| `EffectiveScenaIRv2` | types.py:123-135 | field-identical to `ScenaIRv2` | near-dup of `ScenaEffectiveIR` (concept) | — | R2 |
| `SemanticInvocationV2` / `SemanticTransitionV2` / `SemanticStageV2` / `SemanticScenaV2` | types.py:138-168 | third projection of the same stage family (semantic layer) | three parallel representations of stage semantics in one package | — | R2 |
| `CompilerPipelineV2Result` | types.py:171-177 | ir_v2 + effective_ir_v2 + semantic_scena_v2 + 2 envelopes | — | — | Keep |
| `SemanticDiagnosticV2`, `SemanticEnforcementReportV2` | chord/pipeline_v2/semantic_enforcement.py:13-28 | diagnostics + grouped report | — | — | Keep |
| `CompilerPipelineV2Error` | chord/pipeline_v2/errors.py:31-34 | wraps `ErrorEnvelopeV2` | — | — | Keep |
| lowering/projection/handoff/pipeline/ordering | assembly-lowering-free modules: `lower_scena_ir_to_ir_v2` (lowering.py:162-172), `project_ir_v2_to_effective_ir_v2` (projection.py), `project_effective_ir_v2_to_semantic_scena` (semantic_projection.py), `build_scena_evaluator_envelope`/`build_evaluator_runtime_envelope` (handoff.py:7-59), `compile_scena_ir_v2`/`compile_scena_ast_v2` (pipeline.py:11-40), canonical json/digest (ordering.py:19-28) | functions, no new entities | — | — | Keep |

Package exports (chord/pipeline_v2/__init__.py:1-48) expose the V2 family publicly — renames in R2 are API-visible.

### 1.3 Envelope IR surfaces — `chorais/chorais/natos/`

| IR Surface | Location | Semantics | Overlaps | Gaps | Recommended Action |
|---|---|---|---|---|---|
| `NatosEnvelopeKind` | chorais/natos/natos_envelope.py:24-33 | 8 top-level families | — | — | Keep |
| `NatosEnvelopeType` **(v1)** | natos_envelope.py:36-99 | ~40 subtype members | **DUPLICATE NAME** with v2 (below) | — | M.2 R3: single-source the enum |
| `HydrationMode`, `HydrationPolicy` | natos_envelope.py:102-106, 145-151 | reference resolution strategy | — | — | Keep |
| `NatosFragment` | natos_envelope.py:113-138 | composable fragment: `fragment_kind` ("governance"/"provenance"/...), `data` | fragment kinds overlap GovernanceEnvelopeIR surface names | — | Keep (transport) |
| `NatosEnvelope` | natos_envelope.py:158-404 | **transport container**: envelope_kind/type, deterministic `id`, `trace_hash`, `natos_version="1.0.0"`, `envelope_version`, metadata/payload dicts, fragments, `abyss_ref`; canonical hash L230-236; versioning methods L297-404 | carries name-bearing/version fields (`envelope_version`, `fragment_versions`) but NOT IR semantics | — | Classify: **transport container, not IR** (verdict below) |
| `NatosEnvelopeType` **(v2)** | chorais/natos/natos_envelope_v2.py:32-43 | re-declared enum, only 10 members (runtime.success/error/replay, language.explain/trace, governance.report, abyss.store/get/list) | **same name, divergent member set** vs v1 | silent divergence risk | M.2 R3 |
| `LLMProvider` | natos_envelope_v2.py:49-56 | provider/model pair | overlaps provider identity surfaces | — | Keep (transport) |
| `MeshMetadata`, `SystemMetadata`, `GovernanceMetadata` | natos_envelope_v2.py:63-130 | mesh/system/compliance metadata | `GovernanceMetadata` name overlaps governance envelope semantics | — | Keep |
| `NatosEnvelopeV2` | natos_envelope_v2.py:137-371 | canonical v2 envelope: execution_id/trace_id/namespace/engine_id/llm_providers/fragment_versions(scena, ir, effective_ir, runtime, governance)/abyss_refs/governance/runtime_result/source_file | embeds `runtime_result` + `governance` — serialized shadows of runtime/governance surfaces | — | Keep as transport; do NOT treat as IR |

**Classification verdict:** natos envelopes are **transport containers, not IR surfaces**. They carry identity/versioning fields (`envelope_version`, `fragment_versions`, `trace_hash`/`trace_id`, `natos_version`) and governance status blocks, but they do not restate IR semantics structurally — `payload`/`runtime_result` are opaque `Dict[str, Any]`. The one true duplication is the `NatosEnvelopeType` enum re-declaration. Fragment kinds (`"provenance"`, `"governance"`, `"safety"`, `"ingress"`, `"cluster"` at natos_envelope.py:120) mirror IR surface *names* but as untyped data.

### 1.4 Runtime structures — `chorais/chorais/runtime/`

| IR Surface | Location | Semantics | Overlaps | Gaps | Recommended Action |
|---|---|---|---|---|---|
| `PredicateIR` | runtime/executable_plan.py:24-34 | Runtime predicate normal form: `kind: PredicateKind` (`always\|conditional\|error\|never`, L21), `expression`, `raw`; validated in `__post_init__`; built by `_normalise_predicate` L130-139 from `CanonicalTransition` | "RuntimeIR" concept — see §3; `TransitionIR.predicate: str` (types.py:683) is the authored predicate; `CanonicalTransition.type/condition` (scena/canonical.py:350-361) is the canonical one | — | Keep; this is the amendable runtime carrier |
| `ExecutableTransition` | executable_plan.py:42-56 | transition_id/from/to/predicate_ir/priority | overlaps `Transition` (runtime_classes.py:424-435, condition_id form) | two runtime transition types | Keep; document the split (policy vs graph) |
| `StagePolicy` | executable_plan.py:68-86 | timeout/retries/tool-calls/circuit-breaker per stage | — | — | Keep |
| `ToolPolicy` | executable_plan.py:89-105 | allowed/rate-limit/constraints/sensitivity | — | — | Keep |
| `ExecutablePlanBuilder` | executable_plan.py:147-193 | CanonicalScena + PersonaRuntimeContext → ExecutablePlan (deterministic) | — | — | Keep |
| `ExecutablePlan`, `ExecutableStage`, `Transition`, `PersonaRuntimeContext`, `CapabilityProfile`, `RuntimeClock`, `RuntimeState`, `ToolInvocationRequest`, `ToolInvocationResult`, `StageResult`, `NextStep`, `ProviderResponse`, `RuntimeGovernanceMetadata`, `ProviderRef`, `PipeRef`, `PersonaContext`, `ClusterContext`, `RuntimeStep` | runtime/runtime_classes.py:151-609 (outline) | canonical runtime plan/state/tool/provider structures; `ProviderRef` L325-332 (name/namespace/metadata); `RuntimeGovernanceMetadata` L296-305 (governanceId/schema_version/namespace/policySet) | `ProviderRef` + `ProviderResponse` = runtime provider identity surfaces (see §1.6) | — | Keep |
| `RuntimeLoopV2Request` | runtime/runtime_loop_v2.py:77-87 | execution_intent/effective_ir/runtime_context/determinism_profile/persona_context/route_candidates/invocation_budget/replay_mode/replay_reference | consumes dicts, not typed IR | — | Keep |
| `RuntimeLoopV2Result` | runtime_loop_v2.py:90-98 | state/run_id/phase_timeline/errors/**result_envelope/replay_envelope/debug_envelope** (Mapping envelopes) | envelope-as-dict, not typed | — | Keep |
| `RuntimeLoopV2Error` | runtime_loop_v2.py:69-74 | code/message/phase/metadata | — | — | Keep |
| `IntakeContractErrorV2`, `ReplayModeErrorV2` | runtime_loop_v2.py:764-781 | typed loop errors | — | — | Keep |
| `HydrationLogEntry` | runtime/hydration.py:154-165 | step/resolved_object/**provenance**/ordering_index | — | — | Keep |
| `RuntimeProviderInstance` | hydration.py:177-188 | hydrated provider (alias, provider_name, config, adapter) — "not an IR descriptor" per docstring | runtime counterpart of ProviderConfigIR | — | Keep |
| `RuntimePersona` | hydration.py:196-292 | K.4 hydrated persona from PersonaIR/PersonaEffectiveIR; `overrides["_conflicts"]` never hydrated (docstring L203-207) | hydrated mirror of PersonaIR/PersonaEffectiveIR | — | Keep |
| `RuntimePersonaContext`, `RuntimeSafetyGuard`, `RuntimeResourceHandle` | hydration.py:294-351 | hydrated persona/safety/resource | — | — | Keep |
| `RuntimeTransition` | hydration.py:358-369 | kind/target_stage/predicate/source_order/origin — **field-identical re-declaration of `TransitionIR`** (types.py:679-685) | identical-fields duplicate | — | M.2 R7: import TransitionIR or record why a re-declaration is required |
| `RuntimeStage` | hydration.py:378-389 | id/name/invocations/transitions/source_order/origin | reduced StageIR | — | Keep |
| `RuntimeScena` | hydration.py:400-498 | hydrated scena: providers/persona/safety/resources/stages/transition_graph + parent_chain/origins/conflicts/inheritance_traces/hydration_logs; `to_canonical_dict` L465-498 | runtime counterpart of ScenaEffectiveIR (hydration pipeline `ScenaEffectiveIR → RuntimeScena`, RuntimeHydrationLayer L628-638) | — | Keep |
| `RuntimeTraceEvent` (TypedDict) | runtime/runtime_classes.py:151-156 | event_id/event_kind/source/logical_time/metadata | — | — | Keep |
| `runtime_trace_schema.json` | runtime/runtime_trace_schema.json:1-86 | JSON schema: 5 required fields; `event_kind` enum of **39** values (L21-62); `source` enum of 9 values (L66-76) | RuntimeTraceEvent TypedDict is the code-side twin | — | Keep; Batch L relocated it here (canonical `chorais/runtime/runtime_trace_schema.json` + docs mirror — Batch-L log §9 criterion 5) |
| `ExecutionEnvelope` + `EnvelopeHydrationLogEntry` | runtime/envelope.py:79-90, 56-67 | RuntimeScena → ExecutionEnvelope wrapper (identity/determinism/lineage/governance/diagnostics; new vs replay modes) | overlaps natos envelopes conceptually (different layer) | — | Keep |
| `ProviderRegistryRecordV1`, `ProviderBindingEnvelopeV1`, `ProviderBindingResultV1`, `DefaultProviderBindingV1`, `ProviderBindingErrorV1` | runtime/provider_binding_v1.py:28-59, 100-111, 62-72 | **capability/provider binding authority**: registry record (provider_id/name/version/capabilities/enabled/params), binding envelope (provider_name/version/capability/params), binding result | the "ProviderIR"-adjacent surfaces (see §1.6) | — | Keep; candidate amend-target for provider semantics (C-Q1) |
| `CertificationProvenanceEntry`, `CertificationProvenanceChain`, `ProvenanceEnricher` | runtime/provenance_certification.py:13-94, 154-164 | certified provenance chain (entry_id/operation_id/timestamp/operator/certificate binding; chain hash) | runtime provenance domain (see §1.7) | — | Keep |
| `provenance_chain.py` | runtime/provenance_chain.py:43-591 | builds/compares `ProvenanceBundle` (IdentityChain, GovernanceDecisionChain, OperationalEventChain, RestartEventChain, LoweringEventChain, ProviderSelectionChain) from `RuntimeAuditRecord`; replay equivalence checks | see §1.7 | — | Keep |

### 1.5 Semantic pipeline structures — `chorais/chorais/scena/` (IR-adjacent)

Bridge: `chord/bootstrap/chord_to_scena.py` — `chord_to_scena(source)` (L165-175): parse → IRBuilder → ScenaEffectiveIR (via `EffectiveIRBuilder.build_scena_effective_ir`) → `ScenaAST.from_effective_ir` (scena/ast.py:208-218) → validate → canonicalise → `CanonicalScena`. Reverse direction: `ScenaEffectiveIR` is built from `ScenaIR` by effective_builder.py:3074-3078.

| IR Surface | Location | Semantics | Relationship to chord/ir |
|---|---|---|---|
| `ScenaAST`, `StageAST`, `TransitionAST`, `OverlayAST`, `ExpansionAST`, `MetadataAST`, `VersionAST` | scena/ast.py:36-176 | parse-tree-level scena with frozen mappings; `ScenaAST.from_effective_ir` (L208-218) reconstructs AST **from ScenaEffectiveIR** — the Effective→semantic bridge | semantic-side counterpart of ScenaIR/ScenaEffectiveIR |
| `ExpandedScena`, `ExpandedStage`, `ExpandedTransition`, `ExpandedMetadata`, `ExpansionOrigin`, `ExpansionTraceEntry` | scena/expanded.py:18-170 | post-macro-expansion form | parallel lifecycle, no ValueIR typing (plain mappings) |
| `CanonicalScena`, `CanonicalStage`, `CanonicalTransition`, `CanonicalMetadata`, `CanonicalVersion`, `CanonicalOrigin`, `CanonicalIO`, `CanonicalTraceEvent`, `CanonicalError` | scena/canonical.py:121-394 | "Canonical Internal Representation (CIR) — the semantic normal form of a scena" (L383-394); CanonicalStage has typed IO ports (L205-216) and CanonicalOrigin provenance ("ast/overlay/expansion/inheritance", L150-161) | **this is the de-facto "RuntimeIR"-adjacent semantic surface consumed by `ExecutablePlanBuilder`** (executable_plan.py:7,155) |
| `ExecutionPlan`, `ExecutionStage`, `ExecutionTransition`, `ExecutionVersion`, `ExecutionOrigin`, `ExecutionMetadata`, `ExecutionMetadataContract`, `HaltingRule` | scena/compiled.py:29-258 | "Fully compiled scena — the only scena structure consumed by the runtime" (L247-258) | runtime-facing compiled form |
| `ExecutionContext`, `ExecutionProvenance`, `ExecutionEnvelopeSeal`, `EnvelopeSealingMetadata`, `EvaluatorEnvelopeResult`, `ScenaExecutionEnvelope`, `RuntimeBindingContext`, `BindingTrustClass/Action/Assessment` | scena/execution_envelope.py:71-290 | X.8 execution envelope: immutable context (run_id/workspace/posture/security_level/timestamp/parameters/environment, L82-88), deterministic provenance bundle (scena_hash/registry_hash/bound_asset_hashes/envelope_hash, L106-117), replay seal (L126-137) | provenance carrier (see §1.7); trust assessment enums L265-290 |
| canonicalisation passes (`StageNormalisationPass`, `TransitionNormalisationPass`, `MetadataNormalisationPass`, `TraceNormalisationPass`, `ErrorNormalisationPass`, `HashingPass`, `SerialisationPass`) + `CanonicalisationEngine`/`CanonicalisationPass`/`NoOpCanonicalisationPass`/`CanonicalisationContext` | scena/canonicalisation/: engine.py:28-70, context.py:22-33, passes/*.py | deterministic pass pipeline ExpandedScena→CanonicalScena | — |
| `ErrorOrigin`, `CanonicalisationError`(+2 subtypes), `ExpansionError` family, `ScenaCompilationError` | scena/errors.py:23-34, scena/canonicalisation/errors.py:47-104, expansion/errors.py | diagnostics | `CanonicalError` (canonical.py:267-278) vs `CanonicalError` TypedDict (runtime_classes.py:159-164) — duplicate name |
| `GovernanceContext` (scena/ingestion.py:37-48) | scena/ingestion.py | scena creation/ingestion context | **name collision** with cognition/engine/contracts.py:60-68 |
| `ScenaExecutionEnvelopeError`, `GovernanceValidationError` (scena) | execution_envelope.py:63-68 | envelope errors | name-collision with effective_builder `GovernanceValidationError` (effective_builder.py:193-201) — different exception hierarchies |

### 1.6 Provider semantics

| Surface | Location | Role |
|---|---|---|
| `ProviderConfigIR` / `ProviderConfigEffectiveIR` | chord/ir/types.py:589-591, 876-878 | authored/effective provider **config value-maps** on ChorusIR (L824) / ScenaIR (L975) / NodeIR.providers (L283) |
| `ProviderRef` | runtime/runtime_classes.py:325-332 | runtime canonical provider identity (name/namespace/metadata) |
| `ProviderRegistryRecordV1` / `ProviderBindingEnvelopeV1` / `ProviderBindingResultV1` / `DefaultProviderBindingV1` | runtime/provider_binding_v1.py:28-59, 100-111 | capability→provider binding (registry record: provider_id/name/version/capabilities/enabled/params); `capability_for_tool_id` L203-207 |
| `ProviderResponse` | runtime/runtime_classes.py:599-609 | provider call result (capability_id/payload/metadata) |
| `ProviderRegistry` (ABC) | chorais/execution/registry.py:125-135 | "Registry is the ONLY coupling point between the ExecutionEngine and the outside world" |
| `ProviderRegistry` (category) | chorais/providers/registry.py:57-67 | runtime registry for provider backends + capabilities; required metadata domains incl. `provenance_contract` |
| `ProviderRegistry` (capabilities/versions) | chorais/providers/version_negotiation.py:205-215 | **third same-named registry** — capabilities/versions/compatibility matrix |
| `RuntimeRegistryHub` / `RuntimeRegistryHubBuilder` | chorais/execution/hub.py:190-200, discovery.py:851-861 | unified registry facade (providers/memory/safety/...) |
| cognition `LLMClient` + provider/* dispatchers | cognition/provider/base.py:17-27 + openai/claude/gemini/ollama/vllm/local/azure | prompt-execution provider clients (cognition engine layer) |
| `LLMProvider` | chorais/natos/natos_envelope_v2.py:49-56 | envelope-level provider+model record |
| `ProviderConfigEffectiveIR` consumers | chord/ir/types.py:877; effective_builder.py | resolution into `dict[str, ValueIR]` |

Verdict for C-Q1 "ProviderIR": provider semantics are **distributed but stage-coherent** (config-map → identity-ref → capability-binding → response). No single amendable class covers all four stages, but creating ProviderIR would collapse distinct lifecycle roles; see §4 verdict.

### 1.7 Cognition state & provenance machinery

**Cognition config travel (C-Q1 "CognitionIR" concept):**
1. Authored: `PersonaIR.cognition: dict[str, ValueIR]` (types.py:455), `ClusterIR.cognition` (types.py:473).
2. Resolved: merged into `PersonaEffectiveIR.fields` / `ClusterEffectiveIR.fields` by `EffectiveIRBuilder.build_effective_persona` (effective_builder.py:2188-2192) / `build_effective_cluster` (L2268-2272); `merge_cognition_and_config`.
3. Inheritance: `build_effective_persona_with_inheritance` (inheritance.py:154-164) — `_persona_fields` merges cognition+config (L144-151).
4. Cognition-engine boundary: `cognition/registry/chord_adapter.py` — `_map_fields` (L24-25) flattens ValueIR→primitives; `_persona_model_payload` / `_persona_model_payload_from_ir` (L28-38, 103-113) produce `PersonaModel` payloads; `materialize_persona_ir`/`materialize_cluster_ir` (L179-184).
5. Engine contracts: `PersonaModel` (cognition/engine/contracts.py:19-30: persona_id/version/cognition: Mapping/config: Mapping/weights/behaviour_config), `ClusterModel` (L37-48: cluster_id/version/cognition/config/persona_ids/weights...), loaded by `ClusterDefinition.load_from_dict` (cognition/cluster/model.py:26-70, required keys `cluster_id, version, cognition, config` L37).
6. Runtime persona hydration: `RuntimePersona` (hydration.py:196-292).

**Provenance representation (C-Q1 "ProvenanceIR" concept):**
- Compile-time tag: `ValueIR.provenance: str` field (types.py:76-78) with constants `PROVENANCE_AUTHORED/_DERIVED/_INJECTED` (types.py:69-71). Excluded from equality/repr (comment L63-67). Semantics documented L51-67: authored (default) / derived (lowering composition) / injected (system overlays; never raised, never enveloped at persona exit, never hydrated).
- Helpers: `is_injected` (L183-185), `tag_derived`/`tag_derived_mapping` (L188-201), `strip_injected_values` (L204-212).
- Enforcement at exactly three persona exits: `EffectiveIRBuilder.build_effective_persona` (effective_builder.py:2188), `raise_persona_to_chord` (raising.py:87-109 — strips INJECTED entry-level), `RuntimeHydrationLayer` (hydration.py:628+). Assembly/cluster/scena envelopes receive tags but are ECOS-scoped (types.py:67 comment; raising.py:100-104).
- Tests: `tests/unit/test_persona_provenance_k5.py` (tagging, determinism, enforcement; e.g. L212-319).
- Runtime provenance is a **different concept**: audit-derived chains — `ProvenanceBundle` machinery in runtime/provenance_chain.py:43-591 (`build_provenance_bundle_from_audit` L43-53, `compare_provenance_bundles` L71-81); certified entries `CertificationProvenanceEntry`/`CertificationProvenanceChain`/`ProvenanceEnricher` (runtime/provenance_certification.py:13-164); execution-side `ExecutionProvenance` (scena/execution_envelope.py:106-117) + `EnvelopeSealingMetadata` (L140-151) + `BindingTrustAssessment.provenance_chain/provenance_hash` (L279-290).
- **No `ProvenanceIR` class exists anywhere** (grep: only `PROVENANCE_*` string constants). The existing carrier of value-level provenance is the `provenance` field on `ValueIR`; the existing carrier of runtime provenance is the chain/bundle types above.

---

## 2. Duplication register (exact / near duplicates)

### 2.1 Ruled duplicate pairs (activation-known, verified)

**Pair 1 — `PersonaIR` ×2 — verdict: DISTINCT-SEMANTICS-SAME-NAME**

| Field | `chord/ir/types.py:443-466` (grammar-facing, mutable, slots) | `chord/pipeline_v2/assembly_lowering.py:31-53` (frozen, slots) |
|---|---|---|
| name | `name: str` (L453) | `name: str` (L41) |
| version | `version: str` (L454) | — |
| extends | — | `extends: Optional[str] = None` (L42) |
| metadata | — | `metadata: Dict[str, Any]` (L43) |
| injected_keys | — | `injected_keys: Set[str]` (L44, H.2 injected-default tracking) |
| cognition | `cognition: dict[str, ValueIR]` (L455) | — |
| config | `config: dict[str, ValueIR]` (L456) | — |
| profile | `profile: str \| None` (L457) | — |
| profile_refs | `profile_refs: list[str]` (L458) | — |
| identity/governance/compatibility | dict[str, ValueIR] (L459-461) | — |
| inheritance/visibility/imports/overrides/capabilities | dict[str, ValueIR] (L462-466) | — |
| mutability | mutable dataclass | `frozen=True`; `to_dict()` L46-53 |

Only shared field: `name`. The pipeline_v2 twin is an H.1-era "normalized persona metadata" record (whitelist metadata keys + injected-key tracking); the types.py twin is the Batch K seven-surface authored IR whose docstring (L445-452) explicitly states "There is deliberately no `uses` field". **Classification: distinct-semantics-same-name** (worst class: not even overlapping field sets). The `extends`/`injected_keys` semantics of the twin have no home in types.py PersonaIR — but per C-Q1 they map to PersonaIR inheritance/overrides surfaces, not to a new type.

**Pair 2 — `AssemblyIR` ×2 — verdict: DISTINCT-SEMANTICS-SAME-NAME**

| Field | `chord/ir/types.py:414-440` (authored grammar IR) | `chord/pipeline_v2/assembly_lowering.py:84-102` (frozen) |
|---|---|---|
| name | `name: str` (L416) | `name: str` (L87) |
| version | `version: str` (L417) | `version: str` (L88) |
| description | `description: str \| None` (L418) | — |
| inputs/outputs | `dict[str, ValueIR]` (L419-420) | — |
| uses | `uses: list[UseIR]` (L421) | — |
| graph | `graph: GraphIR` (L422) | — |
| nodes | `nodes: dict[str, NodeIR]` (L423) | — |
| overrides | `overrides: list[OverrideIR]` (L424) | — |
| hooks/signals | dict/list (L425-426) | — |
| memory/metadata | `dict[str, ValueIR]` (L427-428) | — |
| profile/profile_refs/identity/governance/compatibility | L429-433 | — |
| extends/origins | L434-435 | — |
| merge_report/conflicts/inheritance_traces | H.3.3 fields (L437-440) | — |
| personas | — | `personas: Dict[str, PersonaIR]` (L89) — the *lowered* persona record dict |
| scenas | — | `scenas: Dict[str, ScenaIRWithPersonaMetadata]` (L90) |
| defaults_applied | — | `defaults_applied: Dict[str, Any]` (L92) |

Shared fields: `name`, `version` only. The pipeline_v2 twin is a lowering-pipeline bundle (personas+scenas+defaults), not an assembly IR. **Classification: distinct-semantics-same-name.**

### 2.2 Additional same-name duplicates found by scan

| Pair | Locations | Diff | Classification |
|---|---|---|---|
| `NatosEnvelopeType` | chorais/natos/natos_envelope.py:36-99 (~40 members) vs chorais/natos/natos_envelope_v2.py:32-43 (10 members) | v2 re-declares the enum with a divergent subset + new members (governance.report, abyss.store/get/list) | **overlapping** — same concept, divergent member sets; importing either silently changes validation |
| `GovernanceContext` | cognition/engine/contracts.py:60-68 (`profile_id, policy_version, rights`) vs scena/ingestion.py:37-48 (`register_scena, attach_diagnostic, source_type, source_id, source_uri, trust_level, posture, allow_scena_creation`) | entirely different fields | **distinct-semantics-same-name** |
| `ExecutionContext` | cognition/engine/contracts.py:76-87 (`execution_id, request_id, input_payload, user_intent, risk_level, cluster_type`) vs scena/execution_envelope.py:71-92 (`run_id, workspace_id, posture, security_level, timestamp, parameters, environment`) | different lifecycles (cognition engine vs scena run) | **distinct-semantics-same-name** |
| `CanonicalError` | scena/canonical.py:267-289 (dataclass: severity/code/message/origin: CanonicalErrorOrigin/metadata) vs runtime/runtime_classes.py:159-164 (TypedDict: severity/code/message/origin/metadata) | same 5-field concept, different type system (dataclass vs TypedDict) | **overlapping** |
| `GovernanceValidationError` | chord/ir/effective_builder.py:193-201 vs scena/execution_envelope.py:67-68 | two unrelated exception types (structured diagnostics vs envelope error) | **overlapping (name only)** |
| `TransitionIR` ≡ `RuntimeTransition` | chord/ir/types.py:679-685 (`kind, target_stage, predicate, source_order, origin`) vs runtime/hydration.py:358-369 (`kind, target_stage, predicate, source_order, origin`) | **field-identical re-declaration** (hydration mirror) | **identical (re-declared)** — import would suffice |
| `InvocationIR` family vs `InvocationIRv2` etc. | types.py:663-676 vs pipeline_v2/types.py:57-61 | V2 drops `dsl_name`, `seq`, `logical_tick` | **overlapping (projection)** |
| `StageIR` vs `StageIRv2` | types.py:739-776 vs pipeline_v2/types.py:72-79 | V2 = frozen tuple projection, drops G.2/G.3/G.5/J.x/dependency/replay metadata | **overlapping (projection)** |
| `ScenaIR` vs `ScenaIRv2` | types.py:966-1005 vs pipeline_v2/types.py:82-94 | V2 drops resources/providers/memory/safety/ingress/allow/deny/registry/raises metadata; adds run_target + V2 metadata bundle | **overlapping (projection)** |
| `ScenaEffectiveIR` vs `EffectiveScenaIRv2` | types.py:931-963 vs pipeline_v2/types.py:123-136 | V2 = primitive projection | **overlapping (projection)** |
| `EffectiveStageIRv2` ≡ `StageIRv2` (fields), `EffectiveInvocationIRv2` ≡ `InvocationIRv2`, `EffectiveTransitionIRv2` ≡ `TransitionIRv2` | pipeline_v2/types.py:97-120 vs 56-79 | field-identical within the same file (effective = base copy) | **identical (intra-file)** |
| `PersonaModel` (cognition/engine/contracts.py:19-30) vs `PersonaIR` | cognition vs chord | Model is the engine-side contract (persona_id/cognition/config/weights/behaviour_config) populated from PersonaIR/PersonaEffectiveIR via chord_adapter | **overlapping, intentional boundary** — not a defect, but the typing seam (Mapping[str, Any]) is where ValueIR typing is lost |
| `ProviderRegistry` ×3 | chorais/execution/registry.py:125, chorais/providers/registry.py:57, chorais/providers/version_negotiation.py:205 | three provider registries with different roles (ABC coupling point / backend registry / capability+version registry) | **overlapping (same name, three roles)** |
| `NatosEnvelopeType` member drift | (above) | — | covered |

No other duplicate dataclass names were found across `pipeline_v2` vs `chord/ir` or `cognition` vs `chorais` beyond those listed (scan: `^class (PersonaIR|AssemblyIR|ScenaIR|StageIR|InvocationIR|TransitionIR|ClusterIR|PredicateIR)\b` over the authoritative tree).

---

## 3. Overlap register (different-name-same-concept)

| # | Concept | Surfaces |
|---|---|---|
| O1 | **"ProviderIR" concept** | `ProviderConfigIR`/`ProviderConfigEffectiveIR` (types.py:589-591, 876-878) + `NodeIR.providers` (types.py:283) + `ProviderRef` (runtime_classes.py:325-332) + `ProviderRegistryRecordV1`/`ProviderBindingEnvelopeV1` (provider_binding_v1.py:28-49) + `ProviderResponse` (runtime_classes.py:599-609) + `LLMProvider` (natos_envelope_v2.py:49-56) + cognition `LLMClient` dispatchers (cognition/provider/base.py:17-27). No single carrier; semantics split config-map / identity / binding / response. |
| O2 | **"RuntimeIR" concept** | `StageIR`/`InvocationIR`/`TransitionIR` (types.py) → `CanonicalScena`/`CanonicalStage`/`CanonicalTransition` (scena/canonical.py:303-394) → `PredicateIR`/`ExecutableTransition`/`ExecutablePlan` (executable_plan.py:24-56) → `RuntimeScena`/`RuntimeStage`/`RuntimeTransition` (hydration.py:400-432) → `RuntimeLoopV2Request/Result` (runtime_loop_v2.py:77-98) → `ExecutionPlan` (scena/compiled.py:247-258). Predicate string carries three vocabularies (see O7). |
| O3 | **"ProvenanceIR" concept** | value-tag: `ValueIR.provenance` (types.py:76-78); runtime chains: `ProvenanceBundle` family (provenance_chain.py); certified chains (provenance_certification.py:13-94); execution provenance (execution_envelope.py:106-151); envelope fragment kind `"provenance"` (natos_envelope.py:120); `HydrationLogEntry.provenance` (hydration.py:154-165). |
| O4 | **"CognitionIR" concept** | `cognition: dict[str, ValueIR]` on `PersonaIR` (types.py:455) / `ClusterIR` (types.py:473); merged into `PersonaEffectiveIR.fields` (types.py:491); flattened by `chord_adapter._map_fields` (chord_adapter.py:24-25) into `PersonaModel.cognition: Mapping[str, Any]` (engine/contracts.py:24). |
| O5 | **"EffectiveIR" umbrella** | `PersonaEffectiveIR`, `ClusterEffectiveIR`, `ChorusEffectiveIR`, `ScenaEffectiveIR` (suffix) vs `EffectiveAssemblyIR` (prefix, types.py:536) vs `EffectiveScenaIRv2` family (pipeline_v2) — same concept, three naming conventions, plus 11 field-identical `*EffectiveIR` wrappers (types.py:865-920). |
| O6 | **Stage lifecycle** | `StageAST` → `ExpandedStage` → `CanonicalStage` → `ExecutionStage` → `StageIR` (authored) → `EffectiveAssemblyIR.nodes`/`ScenaEffectiveIR.stages` → `StageIRv2`/`EffectiveStageIRv2`/`SemanticStageV2` → `RuntimeStage` → `ExecutableStage` — 9 representations of "stage". |
| O7 | **Predicate vocabulary** | `TransitionIR.kind`: goto/when/on_error (types.py:681) · `CanonicalTransition.type`: default/conditional/error/always (scena/canonical.py:353) · `PredicateIR.kind`: always/conditional/error/never (executable_plan.py:21-28). |
| O8 | **Metadata surfaces** | `MetadataIR` (types.py:609-611) · `MetadataV2` (pipeline_v2/types.py:47-53) · `MetadataAST` (scena/ast.py:135-145) · `ExpandedMetadata` (expanded.py:39-50) · `CanonicalMetadata` (canonical.py:171-182) · `ExecutionMetadata` (compiled.py:79-90) · `StageGovernanceIR` (types.py:710-712). |
| O9 | **Envelope concept** | `NatosEnvelope`/`NatosEnvelopeV2` (natos), `ExecutionEnvelope` (runtime/envelope.py:79), `ScenaExecutionEnvelope` (scena/execution_envelope.py:188), `GovernanceEnvelopeIR` (types.py:375-411), `ProviderBindingEnvelopeV1` — "envelope" names 5 different things. |
| O10 | **Uses/dependency refs** | `UseIR` (persona/cluster/assembly, types.py:231-236) · `NameVersionRef` (types.py:215-228) · `DependencyIR` (scena/chorus, types.py:779-813) · `ExpansionDependencyIR` (types.py:309-314) · `AssemblyRefIR` (types.py:575-581) · `ParsedReference` (cognition/registry/resolve.py:24-29). |
| O11 | **Error-envelope concept** | `ErrorEnvelopeV2` (pipeline_v2/types.py:6-13) · `CanonicalError` ×2 (scena/canonical.py:267, runtime_classes.py:159) · `ConsistencyIssue`/`IRValidationIssue`/`GovernanceDiagnostic`/`InterpolationValidationError`/`SemanticDiagnosticV2` — diagnostic shapes proliferate. |

---

## 4. Gap analysis (C-Q1 gate)

### 4.1 `CognitionIR`
- **Existing carriers:** `PersonaIR.cognition` / `ClusterIR.cognition` (`dict[str, ValueIR]`, types.py:455/473) → `PersonaEffectiveIR.fields`/`ClusterEffectiveIR.fields` (types.py:491/521) → `PersonaModel.cognition`/`ClusterModel.cognition` (engine/contracts.py:24/43, `Mapping[str, Any]`) via `cognition/registry/chord_adapter.py:24-129`; engine-side loading via `cognition/cluster/model.py:26-70`.
- **Amendable?** Yes. The charter semantics (typed cognition configuration traveling authored→effective→engine) are already carried end-to-end by the `dict[str, ValueIR]` surface with provenance tags. The only weak point is the `Mapping[str, Any]` typing loss at the engine boundary — amendable by tightening `PersonaModel`/`ClusterModel` typing or a chord_adapter contract, not by a new IR class.
- **Real gap?** No proven gap. No evidence of cognition semantics that cannot live on the existing surfaces.
- **Verdict: MAP-AND-EXTEND** — carrier: `PersonaIR.cognition` / `ClusterIR.cognition` + `PersonaModel`/`ClusterModel` at the engine boundary. Do NOT create CognitionIR.

### 4.2 `RuntimeIR`
- **Existing carriers:** compile-time `StageIR`/`InvocationIR`/`TransitionIR` (types.py); semantic normal form `CanonicalScena` family (scena/canonical.py:303-394, explicitly "the semantic normal form"); runtime plan `PredicateIR`/`ExecutableTransition`/`ExecutablePlan` (executable_plan.py:24-56); hydrated `RuntimeScena` family (hydration.py:400-498); loop contract `RuntimeLoopV2Request/Result` (runtime_loop_v2.py:77-98); compiled `ExecutionPlan` (scena/compiled.py:247-258).
- **Amendable?** Yes. Each lifecycle stage already has a governed, deterministic carrier; the hop contracts are codified (ExecutablePlanBuilder validates CanonicalScena invariants, executable_plan.py:205-215).
- **Real gap?** No proven gap. The gap-feeling comes from *multiplicity* (9 stage representations, O6) and *predicate vocabulary drift* (O7) — both are unification problems, not missing-carrier problems. A new RuntimeIR would add a 10th.
- **Verdict: MAP-AND-EXTEND** — carriers: `CanonicalScena` (semantic) + `PredicateIR`/`ExecutablePlan` (runtime). Do NOT create RuntimeIR.

### 4.3 `ProviderIR`
- **Existing carriers:** config `ProviderConfigIR`/`ProviderConfigEffectiveIR` (types.py:589-591/876-878); identity `ProviderRef` (runtime_classes.py:325-332); capability binding `ProviderRegistryRecordV1` + `ProviderBindingEnvelopeV1` + `DefaultProviderBindingV1` (provider_binding_v1.py:28-111); response `ProviderResponse` (runtime_classes.py:599-609); registries `RuntimeRegistryHub` (execution/hub.py:190), `ProviderRegistry` ×3 (execution/registry.py:125, providers/registry.py:57, providers/version_negotiation.py:205); envelope record `LLMProvider` (natos_envelope_v2.py:49-56).
- **Amendable?** Yes — closest single candidate: `ProviderRegistryRecordV1` already carries provider_id/name/version/capabilities/enabled/parameters (provider_binding_v1.py:28-35). If M.2 wants one provider descriptor, extend this (or add identity fields to `ProviderConfigIR`) rather than minting ProviderIR.
- **Real gap?** Arguable *scattering* (O1), but each stage's surface is load-bearing (config resolution, binding, response). Conservative C-Q1 reading: no proven gap that "no existing IR class can be amended to cover" — binding authority exists.
- **Verdict: MAP-AND-EXTEND** — carriers: `ProviderConfigIR` (config) + `ProviderRegistryRecordV1`/`ProviderBindingEnvelopeV1` (binding) + `ProviderRef` (identity). Do NOT create ProviderIR. If provider versioning/identity must enter IR, amend `ProviderConfigIR` (hydration.py:119-129 already notes the provider-versioning seam).

### 4.4 `ProvenanceIR`
- **Existing carriers:** value-level tag `ValueIR.provenance` + `PROVENANCE_*` constants + helpers (types.py:69-212); enforcement exits (effective_builder.py:2188, raising.py:87-109, hydration.py RuntimeHydrationLayer:628); runtime audit chains `ProvenanceBundle`/`IdentityChain`/`GovernanceDecisionChain`/... (provenance_chain.py:43-591); certified `CertificationProvenanceChain` (provenance_certification.py:13-94); execution `ExecutionProvenance`/`EnvelopeSealingMetadata` (execution_envelope.py:106-151); `BindingTrustAssessment.provenance_chain` (execution_envelope.py:279-290).
- **Amendable?** Yes for the value domain: make `ValueIR.provenance` a `Literal` (types.py:76-78). Runtime chains already have dedicated governed types.
- **Real gap?** No. "Provenance" names two different domains (value-tag vs audit-chain); forcing one ProvenanceIR would conflate them — the opposite of the C-Q1 intent.
- **Verdict: MAP-AND-EXTEND** — carriers: `ValueIR.provenance` field (compile-time) + `ProvenanceBundle`/`CertificationProvenanceChain`/`ExecutionProvenance` (runtime). Do NOT create ProvenanceIR.

**C-Q1 summary: 0 of 4 conceptual names are GAP-JUSTIFIED. All four MAP-AND-EXTEND.**

---

## 5. Round-trip surfaces

### 5.1 `tests/test_roundtrip_g2b.py`
- Contract: Chord → AST → IR → Chord → AST → IR; verify semantic equivalence each layer (docstring L1-7). Pipeline: `parse_chord_file` → `IRBuilder.build_file_ir` → `raise_chord_file` → re-parse → re-lower → compare (L20-124).
- Checks: scena count, stage count, invocation count, transition count, `implicit_next`, `original_transitions_count`, `implicit_entry` (L48-106).
- Corpus: 10 chorus fixtures (`tests/fixtures/chorus/*.chord`, L129-140); pytest-parametrized L199-202.
- Covers **scenas only** (no personas/clusters/assemblies/choruses identity checks).

### 5.2 `tests/test_roundtrip_validation_g26.py`
- Full corpus: every `tests/**/*.chord` (L187-194). Adds checks: `entry_stage`, `implicit_entry`, `block_presence` (G.2-C), `implicit_when_true`/`implicit_error_fallback`/`implicit_self_loop`, `source_order` (L82-109).
- **Current state of the L-Q1 residual (verified against Batch-L log):** §7.9.3 (conversation_history/HITL-3/Batch-L/HITL-3-BATCH-L-SESSION-LOG.md:431-472): roundtrip g26 identity was fixed (part 1) and the residual — `test_roundtrip[...test_inheritance.chord]` stage-key asymmetry `escalate__1` vs `escalate__2`, caused by raising emitting merged (inherited) stages inside the `extends` header (raising.py:276-279), so re-parse assigns fresh source_order — was ruled L-Q1 option (a): one-shot retrofit of `chord/ir/raising.py`. §7.10.1 (same file:525-528): "identity modernization + L-Q1 raising fix confirmed suite-validated... zero regressions from either". Batch-L closure (§9, L1401-1409): full-suite 0 failed. Batch-M session log §8.5 (conversation_history/HITL-3/Batch-M/session-log.md:273-281) records the residual as "pending — verify status during M.0": per the L6 closure evidence above, the g26 failure is resolved as of the L6 baseline (`tests/results/HITL-3/Batch-L/testsuite-L6.json` — 17435 passed / 0 failed). No post-L6 regression evidence found; status: **resolved at L6 baseline; no new failure observed**.
- **Latent residual (recorded, still open):** assembly raising gap — "raised output lacks `assembly BaseAssembly@1.0` / `ChildAssembly@1.0` (g26 compares scenas only, so this is latent)" (Batch-L log L468-472). Assembly round-trip is not a test surface today.
- Also latent per §7.9.3: uses/overrides raising asymmetries noted in the same record (assemblies entirely absent from raised output).

### 5.2 Golden surfaces
- `tests/test_golden_ingestion.py` (L59-84): 7 fixtures — simple, multi_stage, transitions, invocations, governance, expansions, host_style; asserts `chord_to_scena(source).to_dict()` == `tests/golden/<fixture>/canonical_scena.json` (sorted JSON), reproducibility across two runs, and a nondeterminism scan (UUID regex + forbidden keys `created_at/updated_at/request_id/execution_id`, L31-56).
- `tests/golden/invocations/canonical_scena.json` exists; its content includes canonical **errors** — `SCENA_METADATA_SCHEMA_NOT_FOUND` for `scena.metadata`, `stages.End.metadata`, `stages.Work.metadata`, `transitions.Work->End.metadata` (severity "error", lines 1-40 shown; full file continues). I.e., the golden captures the current governed behavior where metadata blocks fail schema lookup — a behavioral snapshot worth re-checking when M.1 touches the metadata grammar.
- **`tests/test_golden_runtime.py`: NOT FOUND** in the repo (find_path over `tests/**/test_golden*.py` returns no match; grep for `test_golden_runtime` finds only `tests/verification/test_providers_golden.py:31-57` — `test_golden_runtime_with_ollama_provider` / `test_golden_runtime_with_vllm_provider`, provider-verification goldens, not a canonical runtime golden suite). Marked **NOT FOUND/UNKNOWN** — if Batch-M expects such a file, it must be created or located under a different name (candidates: `tests/replay_golden/scenarios.py`, used by concurrency tests).
- No `tests/golden/**` fixture beyond the 7 canonical_scena.json files was found (find_path). Runtime-side goldens live in `tests/replay_golden/` (replay scenarios) and `tests/verification/test_providers_golden.py`.

---

## 6. Misaligned naming register

| # | Misalignment | Evidence |
|---|---|---|
| N1 | `PersonaIR` name means two things; only the types.py one is grammar-facing; pipeline_v2 one has no `version`, no `cognition` | types.py:443-466 vs assembly_lowering.py:31-53 (§2.1) |
| N2 | `AssemblyIR` likewise | types.py:414-440 vs assembly_lowering.py:84-102 (§2.1) |
| N3 | EffectiveIR prefix/suffix split: `EffectiveAssemblyIR` (prefix) vs `PersonaEffectiveIR`/`ClusterEffectiveIR`/`ScenaEffectiveIR`/`ChorusEffectiveIR` (suffix); pipeline_v2 uses prefix again (`EffectiveScenaIRv2`) | types.py:536 vs 487/517/931/838; pipeline_v2/types.py:123 |
| N4 | Effective twin naming drops "Config" inconsistently: `SafetyConfigIR → SafetyEffectiveIR` (Config dropped) but `ProviderConfigIR → ProviderConfigEffectiveIR`, `MemoryConfigIR → MemoryConfigEffectiveIR` (kept) | types.py:599/886 vs 589/876, 594/881 |
| N5 | `NatosEnvelopeType` declared in two modules with different member sets | natos_envelope.py:36 vs natos_envelope_v2.py:32 |
| N6 | `CanonicalError` = dataclass (scena) and TypedDict (runtime) | scena/canonical.py:267 vs runtime_classes.py:159 |
| N7 | `GovernanceContext` / `ExecutionContext` reused across cognition-engine and scena domains with unrelated fields | engine/contracts.py:60/76 vs scena/ingestion.py:37 / execution_envelope.py:71 |
| N8 | Three predicate vocabularies for the same transition predicate concept | types.py:681 / canonical.py:353 / executable_plan.py:21 (O7) |
| N9 | `ScenaIRWithPersonaMetadata` embeds "ScenaIR" in its name but is a metadata carrier (stages typed `Dict[str, Any]`) | assembly_lowering.py:56-81 |
| N10 | `PipeCallIR` alias + `InterpolationIR.pipes` property vs `FilterCallIR`/`filters` — dual DSL-era naming retained for compat | types.py:129, 157-162 |
| N11 | `InvocationIR.dsl_name` vs `target` (documented dual identity, J.3) | types.py:669-673 |
| N12 | `RuntimeTransition` re-declares `TransitionIR` field-for-field instead of importing | hydration.py:358-369 vs types.py:679-685 |
| N13 | `ProviderRegistry` name used by three unrelated registry classes | execution/registry.py:125 / providers/registry.py:57 / providers/version_negotiation.py:205 |
| N14 | `StageIR.id`+`name` vs `CanonicalStage.id` (canonical stable) vs `ExpandedStage.name` only vs `ExecutableStage.stage_id` vs `RuntimeStage.id` — stage identity key naming drifts per layer | types.py:740-742 / canonical.py:303-314 / expanded.py:99-110 / runtime_classes.py:402-413 / hydration.py:378-389 |
| N15 | types.py `PersonaIR`/`ClusterIR` docstring says config "MUST NOT carry extracted keys" while raising re-extracts into config (Addendum 7 §2) — naming of "config" as both authored surface and extraction home is load-bearing but undocumented in the class name | types.py:445-452 + raising.py:100-104 |

---

## 7. Required unification / refactor recommendations for M.2 (ranked)

| # | Action | Target files | Risk | ADR? |
|---|---|---|---|---|
| **R1 (P0)** | Eliminate the two shadow IR names: rename pipeline_v2 `PersonaIR` → e.g. `PersonaResolutionRecord` and `AssemblyIR` → e.g. `AssemblyLoweringBundle` (H.1 lowering artifacts, not grammar IR). Do not merge their fields into types.py classes (distinct semantics — merging would violate M-R3 in the other direction). Optionally have lowering consume `types.PersonaIR` where the 7-surface data is actually needed. | chord/pipeline_v2/assembly_lowering.py (+ callers in chord/pipeline_v2/*.py, tests referencing H.1 lowering) | Medium — H.1 pipeline + test fixtures; name-only change keeps behavior | **Yes** (naming/semantics ruling, M-R3 alignment) |
| **R2 (P0)** | De-duplicate the V2 stage family: make `InvocationIRv2/TransitionIRv2/StageIRv2/ScenaIRv2/EffectiveScenaIRv2` projections derived from the authoritative types.py classes (or a single source-of-truth definition), preserving the frozen/tuple envelope contract; collapse `Effective*IRv2` ≡ base V2 identity copies. Must re-baseline `scena_evaluator_envelope`/`evaluator_runtime_envelope` hashes. | chord/pipeline_v2/types.py, lowering.py, projection.py, semantic_projection.py, handoff.py, pipeline.py, __init__.py | Medium — golden/envelope hash churn, public API (pipeline_v2 exports) | **Yes** (V2 schema freeze ruling) |
| **R3 (P1)** | Single-source `NatosEnvelopeType` (v2 imports from v1, or version-scoped enums renamed `NatosEnvelopeTypeV2`). | chorais/natos/natos_envelope_v2.py, natos_envelope.py, callers | Low | No |
| **R4 (P1)** | EffectiveIR naming convention ruling: adopt suffix `XEffectiveIR`; rename `EffectiveAssemblyIR` → `AssemblyEffectiveIR` (and decide `EffectiveScenaIRv2` → `ScenaEffectiveIRV2` at R2 time). | chord/ir/types.py, effective_builder.py, normalizer.py, pipeline_v2, callers/tests | Medium (rename ripple across builder/callers) | **Yes** (naming ruling for the whole Effective family) |
| **R5 (P1)** | Disambiguate cross-package name collisions: `GovernanceContext` (cognition vs scena/ingestion) and `ExecutionContext` (cognition vs scena/execution_envelope) — rename one side (suggest keeping cognition-engine names, renaming scena side to `ScenaIngestionContext` / `ScenaExecutionContext`). | cognition/engine/contracts.py, scena/ingestion.py, scena/execution_envelope.py + callers | Low-medium | No (record in domain model) |
| **R6 (P1)** | Predicate-vocabulary unification (O7): single documented mapping goto/when/on_error ↔ default/conditional/error/always ↔ always/conditional/error/never; consider deriving `PredicateIR.kind` from `CanonicalTransition.type` via one named function (already `_normalise_predicate`, executable_plan.py:130-139) and codify the vocabulary in the grammar contract tests (M.1/M.6). | chord/ir/types.py (doc), scena/canonical.py, runtime/executable_plan.py, tests | Medium — round-trip identity depends on exact vocab | **Yes** |
| **R7 (P2)** | Import `TransitionIR` in hydration.py instead of re-declaring `RuntimeTransition` (field-identical), or record an explicit freeze reason. | chorais/runtime/hydration.py | Low (serialization unchanged) | No |
| **R8 (P2)** | Converge `CanonicalError`: make runtime TypedDict mirror the scena dataclass (or rename runtime one `RuntimeCanonicalError`). | runtime/runtime_classes.py, scena/canonical.py | Low | No |
| **R9 (P2)** | Provider semantics: amend `ProviderRegistryRecordV1` (or `ProviderConfigIR`) as the single provider-descriptor authority per C-Q1 map-and-extend; deduplicate the three `ProviderRegistry` classes or rename the version-negotiation one (`ProviderCapabilityRegistry`). | runtime/provider_binding_v1.py, chord/ir/types.py, chorais/providers/registry.py, version_negotiation.py, execution/registry.py | Medium (registry refactor) | **Yes** if fields are added |
| **R10 (P3)** | Retire `PipeCallIR` alias + `InterpolationIR.pipes` setter once callers migrate; add `Literal` typing to `ValueIR.provenance`; consider assembly-raising residual (raise `assembly X@v` declarations) as the follow-up to the L-Q1 latent gap. | chord/ir/types.py, raising.py, callers | Low-medium; raising change touches round-trip identity | No (raising change → note in session log like L-Q1) |

---

## Top 10 IR findings for M.2 (priority-ordered)

1. **`PersonaIR` duplicate is distinct-semantics-same-name** — pipeline_v2 twin (assembly_lowering.py:31-53) is an H.1 metadata record; types.py:443-466 is the Batch K seven-surface grammar IR. Rename required (M-R3); do not merge.
2. **`AssemblyIR` duplicate, same verdict** — types.py:414-440 (23-field authored IR) vs assembly_lowering.py:84-102 (5-field lowering container). Shared fields: name/version only.
3. **The entire V2 shadow family** (19 dataclasses, pipeline_v2/types.py) projects the authoritative stage/invocation/transition/scena shapes with fidelity loss (drops `dsl_name`, `seq`, `logical_tick`, G.2/G.3/J.x metadata) and intra-file Effective≡base copies — the largest unification surface in M.2.
4. **`NatosEnvelopeType` declared twice with divergent member sets** (natos_envelope.py:36 vs natos_envelope_v2.py:32) — silent validation divergence risk.
5. **Cross-package name collisions:** `GovernanceContext` and `ExecutionContext` each defined twice with unrelated fields (cognition/engine/contracts.py vs scena/ingestion.py / execution_envelope.py); `CanonicalError` twice (dataclass vs TypedDict).
6. **C-Q1: all four conceptual names MAP-AND-EXTEND** — CognitionIR→`PersonaIR.cognition`+`PersonaModel`; RuntimeIR→`CanonicalScena`+`PredicateIR`/`ExecutablePlan`; ProviderIR→`ProviderConfigIR`+`ProviderRegistryRecordV1`; ProvenanceIR→`ValueIR.provenance`+`ProvenanceBundle`. Zero gap-justified cases.
7. **Provenance is a field, not an entity** — one `str` field on `ValueIR` (types.py:76-78) with three enforcement exits; weakly typed (`str`, not `Literal`); runtime provenance is a separate governed chain domain (provenance_chain.py) — keep the domains distinct.
8. **Nine stage representations across the lifecycle** (StageAST→ExpandedStage→CanonicalStage→ExecutionStage→StageIR→StageIRv2/Effective/Semantic→RuntimeStage→ExecutableStage) with drifting identity-key naming (`id`/`name`/`stage_id`); predicate vocabulary drift ×3.
9. **Round-trip status:** g26 residual (L-Q1, raising.py stage-key asymmetry) resolved and suite-validated at L6 baseline (17435 passed / 0 failed); **latent** assembly-raising gap remains (assemblies absent from raised output; g26 compares scenas only). Golden ingestion covers 7 fixtures incl. `invocations`, whose golden bakes in `SCENA_METADATA_SCHEMA_NOT_FOUND` errors. `tests/test_golden_runtime.py` does not exist (closest: tests/verification/test_providers_golden.py).
10. **Provider semantics scattered across ≥7 surfaces** (config-map → identity-ref → capability-binding → response → envelope record → 3 registries) with `ProviderRegistry` reused as a name by three classes — the seam to govern in M.2 R9 rather than a new ProviderIR.

---

## Count summary (classes inventoried per module)

| Module | Dataclasses/classes | Notes |
|---|---|---|
| `chord/ir/types.py` | **78 classes** (+1 alias `PipeCallIR`, +4 provenance constants, +4 provenance helper functions), L1-1101 | ValueIR family 13, structure 22, entity-authored 8 (Assembly/Persona/Cluster/Chorus/Scena/Profile/Posture/ChordFile), Effective family 20, stage-family 8, misc 7 |
| `chord/ir/` companions (8 files) | ~45 classes/functions: IRBuilder, EffectiveIRBuilder + 7 error classes + GovernanceDiagnostic(Code) + ResolutionContext + ScenaRegistry; raising (3 public + 8 helpers); inheritance (6 + 5 errors); normalizer (1 + 10 errors); audit_consistency (3); validator (1 + 20 error subclasses); interpolation_validator (2); filter/pipe registries (not class-deep, UNKNOWN detail) | machinery, no new IR entities |
| `chord/pipeline_v2/` (12 files) | **25 surfaces**: 22 dataclasses (19 in types.py, 3 in assembly_lowering.py incl. ScenaIRWithPersonaMetadata) + 4 error/validator/report classes (assembly_lowering errors ×3, semantic_enforcement ×2, errors ×1) | includes the 2 ruled duplicates + V2 shadow family |
| `chorais/chorais/natos/` | **12** (v1: 6 incl. NatosEnvelopeType; v2: 6 incl. duplicate NatosEnvelopeType) | transport containers, not IR |
| `chorais/chorais/runtime/` (7 key files inventoried) | **~55 structures**: executable_plan 5+1 builder+3 errors; runtime_classes ~19; runtime_loop_v2 3+2 errors; hydration 9 structures + RuntimeHydrationLayer + 6 errors; envelope 2 + 6 errors; provider_binding_v1 5; provenance_certification 3; provenance_chain (bundle builders, types from replay_contract — UNKNOWN detail) | + runtime_trace_schema.json (5 required fields, 39 event kinds, 9 sources) |
| `chorais/chorais/scena/` | **~40 classes**: ast 7, expanded 6, canonical 9, compiled 8, execution_envelope 10, canonicalisation (engine/pass/context/errors/_MetadataDecision) 7, errors 1, ingestion 1 | IR-adjacent semantic surfaces |
| `cognition/` (4 key files) | **16**: engine/contracts 8, cluster/model 1 (ClusterDefinition wrapping ClusterModel), registry/resolve 4 (ParsedReference + 3 errors), registry/chord_adapter 1 error, provider/base 2 (LLMClient, ProviderError) | engine contracts, no IR entities |
| **Total** | **~215 named surfaces** across 6 domains | duplicates: 2 ruled pairs + 4 additional same-name collisions + V2 projection family |

UNKNOWN / not verified in depth: `filter_evaluator.py`, `filter_registry.py`, `pipe_registry.py` internals; `tests/replay_golden/` scenario coverage; any `tests/test_golden_runtime.py` (absent); golden fixture drift vs current pipeline (tests not run per instructions).