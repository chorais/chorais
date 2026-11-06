# VR-1 — REAL-PATH-VERIFICATION (ECOS-CORE)

Programme: ECOS-CORE. Posture: ASSUME BROKEN — FAIL until execution is demonstrated.
Validator run date: 2026-11-05. Repo root: `/Users/calum.shaw-mackay/dev/chorais`.
All paths below are repo-root-relative; production package lives under `chorais/execution/`.

## Observed execution (mandatory evidence)

| Run | Command | Result |
|---|---|---|
| Unit suite | `.venv/bin/python -m pytest tests/unit/test_ecoscore_plugin_substrate.py tests/unit/test_ecoscore_capability_resource.py tests/unit/test_ecoscore_resolution_pipeline.py tests/unit/test_ecoscore_provenance_trust.py tests/unit/test_ecoscore_query_collection.py -q` | `246 passed in 0.22s` |
| Dark suite | `PYTHONPATH=. .venv/bin/python -m pytest tests/dark/test_ecoscore_{plugin_substrate,capability_resource,resolution_pipeline,provenance_trust,query_collection}_dark.py -q` | `79 passed in 0.21s` |
| Per-file collection | `pytest <file> -q --co` | substrate 28, capability/resource 38, pipeline 80, provenance/trust 57, query/collection 43, dark: 7/14/9/34/15 |
| Named single runs | `pytest tests/unit/test_ecoscore_resolution_pipeline.py::TestSelection::test_intent_selects_highest_ranked_admissible …::TestAdmission::test_end_to_end_pipeline tests/dark/test_ecoscore_resolution_pipeline_dark.py::test_dt_0104_01_intent_fails_fallback_succeeds_governance_preserved -v` | `4 passed in 0.18s`, each shown `PASSED` |

Mock audit: `grep -rn "mock|Mock|monkeypatch|patch(" tests/unit/test_ecoscore_*.py tests/dark/test_ecoscore_*_dark.py` → **zero matches**. No production internal is replaced by any ECOS-CORE test.

Real-function probes (python -c, observed output):
- `admit_plugin(PluginManifest(...qdrant...), InMemoryPluginRegistrySink())` → `AdmissionOutcome(plugin_identity="qdrant@2.1.0", addresses=("plugins.qdrant.qdrant-db@2.1.0", "plugins.qdrant.qdrant-client@2.1.0"))`, sink holds 2 entries with `plugin_origin` metadata.
- `CapabilityMatchingEngine().match(CapabilityRequirement("vector-storage", trait_filters=(TraitFilter(property_tests={"engine":"local"}),)), providers)` → `candidates: [('registry.a@1.0.0', ('embedded',))]` (registry.b without the trait excluded).
- `ResourceFilter().filter(ResourceRequirement("vram_free_bytes", ">=", 2**30), ...)` → pass case `remaining=('registry.a@1.0.0',)`, failing case `remaining=()`, exclusion reason `"...does not satisfy >=1073741824 (§12.2)"`.

---

## 1. `tests/unit/test_ecoscore_plugin_substrate.py` — **REAL-PATH EXECUTED**

| Test group (test side) | Production path traversed (production side) | Observed by |
|---|---|---|
| L74–L101 identity format (`test_identity_serialises_name_at_version`, `test_parse_plugin_identity_roundtrip`, `test_composed_registry_object_address_renders_namespace_qualified_form`) | `chorais/execution/plugin_identity_contract.py` L92–L126 `PluginIdentity.qualified()/__post_init__`, L128–L148 `parse_plugin_identity` (raise at L143), L150–L168 `composed_registry_object_address` | All 5 tests PASSED in `-v` run; probe `parse_plugin_identity("chorais-memory@5.0.2")` round-trips |
| L109–L115 immutability | `plugin_identity_contract.py` L91–L92 `@dataclass(frozen=True)` | PASSED; probe `identity.version = "x"` raises `FrozenInstanceError` |
| L123–L135, L245–L275 admission lifecycle | `chorais/execution/plugin_admission.py` L317–L358 `admit_plugin` (admissibility L330–L334, derivation L344–L345, commit L354), L214–L246 `InMemoryPluginRegistrySink` | Probe printed both composed addresses; sink state observed |
| L143–L158 shorthand | `plugin_identity_contract.py` L171–L205 `is_shorthand_reference`/`resolve_shorthand` (raises L194, L200); probe traced raise to `plugin_identity_contract.py L194` | Probe output: `SHORTHAND … ShorthandResolutionError … ('execution/plugin_identity_contract.py', 194)` |
| L166–L195 version inheritance | `plugin_admission.py` L276–L315 `build_registration_entries` | PASSED |
| L203–L211 manifest authority | `chorais/execution/plugin_manifest_contract.py` L123–L147 `assert_manifest_authoritative` (raise L147) | PASSED |
| L219–L237 namespace admissibility | `plugin_manifest_contract.py` L98–L120 `validate_manifest_admissibility`; `plugin_admission.py` L332 raise | Probe: `ManifestAdmissibilityError … ('execution/plugin_admission.py', 332)` |
| L283–L299 provenance preservation | `plugin_admission.py` L94–L144 `PluginOrigin.from_metadata_dict`/`plugin_origin_from_metadata` (raise L139), L146–L149 `assert_plugin_origin_preserved` | PASSED; probe confirmed `dist:qdrant` origin on both entries |
| L307–L339 freeze/replay facts | `plugin_identity_contract.py` L207–L292 `FrozenPluginIdentityFacts`, `validate_replay_identity_facts` (raises L278/L283/L288) | PASSED |
| L347–L363 fabrication | `plugin_admission.py` L82 `FABRICATED_SOURCE_MARKERS`, L151–L167 `is_fabricated_source`/`assert_fabrication_distinguishable` (raise L163) | Probe: `AtomicAdmissionError … ('execution/plugin_admission.py', 163)` |

## 2. `tests/unit/test_ecoscore_capability_resource.py` — **REAL-PATH EXECUTED**

| Test group (test side) | Production path traversed (production side) | Observed by |
|---|---|---|
| L101–L124, L127–L141 vocabulary/NR-1 | `chorais/execution/capability_contract.py` L89 `CORE_CAPABILITY_VOCABULARY`, L242–L274 `validate_capability_name`/`assert_not_implementation_reference` (raise L253), L170–L192 `CapabilityDeclaration` (raise L190) | PASSED; probes: `IMPL-NAMED-CAPABILITY → CapabilityVocabularyError @ capability_contract.py L190/L253`, `FREEFORM-VOCAB → CapabilityVocabularyError @ L253` |
| L149–L156, L230–L258 declarations/dependencies | `capability_contract.py` L291–L382 `parse_manifest_capability_declarations`, L343–L382 `parse_manifest_capability_dependencies`, L384+ `parse_registry_object_capability_dependencies` | PASSED |
| L164–L222, L185–L215 hydration | `capability_contract.py` L423–L473 `hydrate_capability_declarations`, L475+ `assert_no_implicit_capabilities` | PASSED |
| L285–L326 matching | `chorais/execution/capability_matching.py` L180–L281 `CapabilityMatchingEngine.match` (malformed-input raise L210), L306+ `satisfaction_from_possibilities` | Probe reproduced trait narrowing: registry.a retained, registry.b excluded |
| L329–L374 trait filter/NR-2 | `capability_matching.py` L73–L89 `TraitFilter`, L90–L106 `CapabilityRequirement`, L153–L178 trait extraction | Probe output `(p.registry_object_identity, p.traits)` shows real narrowing |
| L377–L399 structural separation | `inspect.getsource` of `capability_contract`/`capability_matching` — falsifiable structural assertion | PASSED |
| L410–L542 resource states/freshness/federation | `chorais/execution/resource_contract.py` L213–L331 `Observation`/`Resource.__post_init__` (raise L284 observed) /`observed_value` L321, L461–L483 `evaluate_freshness`/`freshness_label`, L378–L412 `ObservationExchange.conflicting_values` (L406) | PASSED |
| L565–L638 resource filtering | `resource_contract.py` L556–L645 `ResourceFilter.filter`, L333–L357 `ResourceRequirement` (raise L353 observed) | Probe: pass/exclude both observed with real §12.2 exclusion string |
| L649–L686 guards/extensibility | `resource_contract.py` L534–L554 `assert_identities_unchanged`, L440–L451 `register_resource_category`, `capability_matching.py` L123–L133 `CandidatePossibility` (raise L131) | PASSED |

## 3. `tests/unit/test_ecoscore_resolution_pipeline.py` — **REAL-PATH EXECUTED**

| Test group (test side) | Production path traversed (production side) | Observed by |
|---|---|---|
| L131–L193 policy constants/carrier | `chorais/execution/resolution_policy_contract.py` L156–L258 constants, L301–L340 `ResolutionPolicyContract.__post_init__` | PASSED |
| L196–L281 constraint classification + layer guards | `resolution_policy_contract.py` L342–L458 `classify_constraint`, `assert_mandatory_constraints_binding` (L385), `assert_node_defaults_activation` (L413), `assert_fallback_activation` (L443) | PASSED |
| L289–L383 candidate-set lifecycle/identity | `chorais/execution/candidate_set_contract.py` L91–L182 `Candidate`/`CandidateSet.__post_init__`/`validate_candidate_reference`/`assert_candidate_reference_not_fabricated`, L184+ `realise_candidate_set` | Probe: `FABRICATED-CANDIDATE-REF → CandidateIdentityError @ candidate_set_contract.py L107/L163/L175` |
| L391–L538 selection | `chorais/execution/selection_stage.py` L196–L396 `select_candidate` (policy gate L222, unrealised L230, governance filter L254–L296, intent L298–L331, node defaults L333–L380), L151–L193 `SelectionResult.__post_init__` (governance-preservation raise L182) | PASSED + mutation probe M1 (below) proves live dispatch; probe `GOV-PRESERVATION-SELECTION → SelectionStageError @ selection_stage.py L182` |
| L546–L790 resolution | `chorais/execution/resolution_stage.py` L194–L439 `resolve_candidates` (frozen-ordering raise L244, execution-stopped record L291–L307, progression/fallback assert L347–L356, exhaustion record L392–L407), L442–L501 `verify_resolution_record` | PASSED; probe `FROZEN-ORDERING-VIOLATION → FrozenOrderingViolation @ resolution_stage.py L244` |
| L805–L918 admission + end-to-end | `chorais/execution/admission_stage.py` L134–L214 `admit_candidate` (follows-resolution raise L151, gap raise L175, order raise L182, short-circuit L191–L201), L118–L131 `AdmissionResult.__post_init__` | PASSED; probe `ADMISSION-FOLLOWS-RESOLUTION → ResolutionStageError @ admission_stage.py L151` |
| L890–L918 `test_end_to_end_pipeline` | Traverses `capability_matching.CandidatePossibility` → `resource_contract.FilterResult` → `realise_candidate_set` → `select_candidate` → `resolve_candidates` → `admit_candidate` in one call chain | PASSED (named `-v` run) |

Note: `candidate_failures` (e.g. L578, L610) is injected **evidence** at the stage boundary sanctioned by `resolve_candidates`'s docstring (`resolution_stage.py` L201–L215: "candidate materialisation is executor territory"). It is not a mock of production internals; the progression/exhaustion/record logic itself executes for real.

## 4. `tests/unit/test_ecoscore_provenance_trust.py` — **REAL-PATH EXECUTED**

| Test group (test side) | Production path traversed (production side) | Observed by |
|---|---|---|
| L80–L120 provenance chain | `chorais/execution/provenance_evaluation.py` L253–L295 `evaluate_provenance_chain`, L113–L171 `ProvenanceLink`/`ProvenanceChainEvaluation` | PASSED |
| L128–L160 plugin-of-origin | `provenance_evaluation.py` L297–L334 `evaluate_plugin_of_origin`; `plugin_admission.py` L94–L144 `PluginOrigin` | PASSED |
| L168–L182 publisher identity | `provenance_evaluation.py` L336–L371 `record_publisher_identity`/`assert_publisher_identity_preserved` | PASSED |
| L190–L207 replay under current trust | `provenance_evaluation.py` L412+ `evaluate_replay_under_current_trust` | PASSED |
| L215–L246 integrity/trust independence | `integrity_evaluation.py` L221+ `evaluate_integrity` (§8.3 rejection), `trust_evaluation.py` L261+ `evaluate_trust` | PASSED (but see VR-2: L236–L246 group is weak) |
| L254–L290 integrity consumption/hash events | `integrity_evaluation.py` L221–L303 `evaluate_integrity`, L305–L355 `integrity_event_from_hash_comparison` | PASSED |
| L298–L307 audit coverage | `evaluation_records.py` L63–L102 `EvaluationAuditRecord`; flows from `provenance_evaluation`/`trust_evaluation`/`integrity_evaluation`/`governance_consequence.py` L177+ `determine_operational_consequence` | PASSED |
| L315–L342 transport posture | `integrity_evaluation.py` L357+ `assess_observation_transport_posture`; `resource_contract.py` L495–L516 `assert_observation_transport_governed` (raise L511 observed) | Probe: `TRANSPORT-POSTURE-GATE → ObservationTransportIntegrityError @ resource_contract.py L511` |
| L350–L375 declaration-as-evidence | `trust_evaluation.py` L351–L376 `declaration_as_evidence`, L261+ `evaluate_trust` | PASSED |
| L383–L446 change-tolerance chain | `governance_consequence.py` L106–L158 `GovernanceDecision`/`OperationalConsequence`, L177–L259 `determine_operational_consequence` | PASSED |
| L454–L481 frozen inputs | `evaluation_records.py` L104–L171 `FrozenEvaluationInput`/`freeze_evaluation_inputs`/`verify_frozen_input_equality` | PASSED |
| L489–L533 participation carriers | `trust_evaluation.py` L232–L258 `TrustParticipationCarrier`, L378–L425 `resolution_time_participation`/`admission_time_participation`/`assert_participation_surface` | PASSED |

## 5. `tests/unit/test_ecoscore_query_collection.py` — **REAL-PATH EXECUTED**

| Test group (test side) | Production path traversed (production side) | Observed by |
|---|---|---|
| L106–L131 query surface ownership | `chorais/execution/query_surface_contract.py` L74–L118 family/ownership constants, L181–L243 `QuerySurface` (raises L196+), L245+ `assert_query_surface_is_expression_only` | PASSED |
| L134–L158 collection formation/fabrication guard | `chorais/execution/collection_semantics.py` L301–L397 `collection_over_candidate_set`/`collection_containing_candidate_set`/`collection_over_findings`, L291–L299 `member_from_reference` (raise observed in dark file too), L249+ `Collection.__post_init__` | PASSED |
| L164–L251 traversal/ordering | `collection_semantics.py` L440–L547 `runtime_ordering_key`/`explicit_ordering_key`/`traverse_unordered`/`traverse_ordered`/`TraversalResult` | PASSED |
| L257–L342 aggregation/projection/single-member | `collection_semantics.py` L561–L684 `aggregate`/`project`/`single_member` (fabrication raise L661 observed) | Probe: `EMPTY-FABRICATION-REFUSAL → EmptyCollectionFabricationError @ collection_semantics.py L661` |
| L345–L358 candidate-set separation guard | `collection_semantics.py` L687–L706 `assert_collection_is_not_candidate_set`, `candidate_set_contract.py` L111+ | PASSED |
| L364–L400 language gate | `query_surface_contract.py` L263–L306 `classify_language_capability` (raise L290 observed), `assert_no_chord_syntax_adopted` (L297), `QUERY_SYNTAX_ADOPTED` L120 | Probe: `QUERY-SYNTAX-GATE → LanguageClassificationError @ query_surface_contract.py L290` |
| L406–L490 operator semantics/vocabulary | `query_surface_contract.py` L308–L415 `QueryOperator`/`interpret_operator`/`operator_interpretation_stable`, L358–L371 `register_query_operator`, L417–L441 `vocabulary_term_owner`, L435+ `assert_no_parallel_vocabulary` | PASSED |
| L516–L593 read-through + §19D records | `collection_semantics.py` L362–L397 `collection_over_findings`, L632+ `project`, L708–L796 `QueryEvaluationRecord`/`record_query_evaluation`, L798+ `replay_query_evaluation` | PASSED |

---

## Classification summary

| File | Classification | Basis |
|---|---|---|
| test_ecoscore_plugin_substrate.py | **REAL-PATH EXECUTED** | No mocks; every AC group traced to production lines; probes + mutation runs dispatched real functions |
| test_ecoscore_capability_resource.py | **REAL-PATH EXECUTED** | Real matching/filtering observed producing/excluding candidates |
| test_ecoscore_resolution_pipeline.py | **REAL-PATH EXECUTED** | Real selection→resolution→admission chain; injected `candidate_failures` is sanctioned boundary evidence, not a mock |
| test_ecoscore_provenance_trust.py | **REAL-PATH EXECUTED** | All five evaluation modules executed; one weak test flagged in VR-2 |
| test_ecoscore_query_collection.py | **REAL-PATH EXECUTED** | Real collection/query/query-record machinery executed |

Caveats (must not be overstated): (1) unit tests drive the resolution pipeline via the sanctioned `candidate_failures` evidence mapping — real candidate-materialisation failures are not exercised at unit level (executor territory by design). (2) `hub.py` is only touched structurally (see VR-3/VR-7). (3) No coverage tooling (pytest-cov absent), so line-level execution is proven by probes/mutations for representative paths plus traceback-derived frame citations, not by a coverage report.

GATE: PASS