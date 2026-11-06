# STAGE-FAILURE-VALIDATION — ECOS-CORE / CORE-D6 / D6-D2 (+ Addendum B)

- **Programme**: ECOS-CORE
- **Deliverable**: D6-D2 — Stage Failure Validation (Integration-Dark Suite)
- **Date**: 2026-11-05
- **Suite**: `tests/integration/test_ecoscore_d6_stage_failures.py` (29 tests, all `@pytest.mark.integration`)
- **Validation command**: `.venv/bin/python -m pytest tests/integration/test_ecoscore_d6_stage_failures.py -v` → **29 passed** (0.08 s)
- **Lint**: `uvx ruff check tests/integration/test_ecoscore_d6_stage_failures.py` → **All checks passed**
- **Trace-ID prefix**: `D6-T…` (scenarios), `D6-SW…` (sweep runs)

## 1. Method

Each mandated scenario is a **pipeline-level dark-path scenario**: a valid upstream
prefix is built from **real platform objects** (a manifest admitted by the real
`admit_plugin` into a real `InMemoryPluginRegistrySink`, hydrated capability
metadata, real `CapabilityMatchingEngine` possibilities, real `ResourceFilter`
survivors, a real realised candidate set resolved by the real
`resolve_candidates`), and the failure is then injected by feeding a **real
invalid input to the real production API** of the failing stage. There are **no
mocks and no monkeypatching anywhere in the suite**; downstream stages are
guarded so they are only reachable past the failure point (sentinel bindings,
registry-emptiness assertions, and downstream-refusal probes).

**Production raise sites (file + line) are probed, not assumed.** The suite's
`production_raise_site()` helper walks the exception traceback and returns the
deepest frame inside the `chorais/execution` production package; every
`assert_stop_point()` call asserts the expected production module and the
violated-contract message fragments, and returns the verified `(file, line)`.
All sites quoted below were additionally captured at runtime by a throwaway
probe that replayed every injection of the suite and dumped
`type / message / production site`; the probe was deleted after capture.
Non-raising typed outcomes (typed results/records that carry the failure rather
than raising) cite the production entry point's definition line, verified via
`inspect.getsourcelines`.

**Path convention**: production sites are quoted package-relative as
`<module>.py:<line>` inside `chorais/chorais/execution/`. Test identifiers
quote `tests/integration/test_ecoscore_d6_stage_failures.py:<line>`.

## 2. Per-gate dispositions (Addendum A)

Gate criteria applied per stage: (a) a controlled dark-path scenario exists at
pipeline level on a real upstream prefix; (b) failure injected through a real
invalid input to the real API (no mocks/monkeypatching); (c) the failure is
typed and names the violated contract (raising) or is a typed first-class
outcome/record (non-raising, where the contract mandates that posture, e.g.
RA-9 for integrity); (d) the production raise/emission site is verified with
file + line; (e) nothing downstream executes past the failure point; (f) the
failure is replayable (deterministic re-run / frozen-input verification where
supported).

### D6-S1 — ADR-0101 (plugin admission) — **PASS**

| Criterion | Evidence |
| --- | --- |
| (a) pipeline-level scenario | `test_dt_d6_01_*` (5 tests) all build real manifests / real sinks; `…fabricated_manifest_source…` starts from a valid substrate |
| (b) real invalid input → real API | malformed identity strings to `parse_plugin_identity`; namespace-forged manifests to `admit_plugin`; origin-stripped metadata to `plugin_origin_from_metadata` |
| (c) typed + names contract | `PluginIdentityError`, `ShorthandResolutionError`, `ManifestAdmissibilityError`, `AtomicAdmissionError`, `PluginOriginLossError` — messages name §6.6, §11, §13.4, §9 |
| (d) production site verified | `plugin_identity_contract.py:108/139/144`, `plugin_admission.py:118/139/169/338/346` (probe-captured) |
| (e) no downstream execution | registry stays empty after every admission refusal (`sink.objects() == ()`); stage-2 input sentinel never bound; `…malformed_identity…` proves stage 2 unreachable |
| (f) replayable | every injection is a pure function of its inputs; re-run identical (parametrised sweep re-runs confirm for the stage-1 injector) |

### D6-S2 — ADR-0102 (capability matching) — **PASS**

| Criterion | Evidence |
| --- | --- |
| (a) pipeline-level scenario | valid stage-1 substrate (`_stage1_prefix`) with real hydrated metadata feeds stage 2 |
| (b) real invalid input → real API | implementation-name declaration `"qdrant"` to `parse_manifest_capability_declarations`/`hydrate_capability_declarations`; undeclared capability injected into metadata for `assert_no_implicit_capabilities`; unprovided-but-vocabulary-valid requirement `"text-embedding"` to the real engine |
| (c) typed + names contract | `CapabilityVocabularyError` (§7.2), `CapabilityHydrationError` (NR-7); unprovided capability → typed `MatchingResult` with **0 possibilities** and per-provider recorded exclusions |
| (d) production site verified | `capability_contract.py:253` (vocabulary, ×3 injectors), `capability_contract.py:488` (hydration), `capability_matching.py:201` (engine entry, non-raising) |
| (e) no downstream execution | no provider object can carry hydrated capability metadata after the vocabulary failure (`…fails_vocabulary_no_candidate`); empty possibility set realises as `REALISED_EMPTY` and the resolution pipeline selects nothing (`selection_layer == governance`, `fallback_eligible is False`) |
| (f) replayable | matching and hydration are pure; exclusion reasons deterministic |

### D6-S3 — ADR-0103 (resource/observation) — **PASS**

| Criterion | Evidence |
| --- | --- |
| (a) pipeline-level scenario | valid 0101+0102 prefix (`_stage3_prefix`) of real matched possibilities |
| (b) real invalid input → real API | malformed `ResourceRequirement` (unsupported operator `~>`, non-numeric threshold `"24GB"`); real deficient/failed observations through `ResourceFilter().filter`; ungoverned transport configs through `assess_observation_transport_posture` |
| (c) typed + names contract | `ResourceObservationError` (malformed requirement); typed `FilterResult` exclusions for deficiency (§12.2), unknown observation (§12.1), missing observation, and implausible availability (§12.4); `ObservationTransportIntegrityError` (§11.6/§10.1) |
| (d) production site verified | `resource_contract.py:349/353` (malformed requirement), `resource_contract.py:511` (estate gate raise), `integrity_evaluation.py:423` (silent-inherit raise), `resource_contract.py:575` (filter entry, non-raising) |
| (e) no downstream execution | the filter is never reached past a malformed requirement (sentinel); population reduction is real downstream — realised set carries only survivors |
| (f) replayable | filtering deterministic on frozen observations; sweep stage-3 injector re-runs identically |

### D6-S4 — ADR-0104 (selection/resolution) — **PASS**

| Criterion | Evidence |
| --- | --- |
| (a) pipeline-level scenario | valid 0101–0103 prefix realised and resolved (`_stage4_prefix`); failures injected at selection/resolution over real candidate references |
| (b) real invalid input → real API | empty governance admissible set with real exclusion reasons to `select_candidate`; per-candidate real failure classes to `resolve_candidates`; duplicate ranked refs to `IntentDirective`; post-stop outcome to `admit_candidate` |
| (c) typed + names contract | governance stop → `TERMINAL_OUTCOME_EXECUTION_STOPPED` with replayable reason invoking the Governance Preservation Rule ("MUST NOT, CANNOT and SHALL NOT"); exhaustion → `TERMINAL_OUTCOME_NO_VALID_CANDIDATE` ("candidate set exhausted (§11.4)… 3 attempts recorded, in frozen ordering"); `IntentAmbiguityError` (NR-6, §8.4); `ResolutionStageError` ("Admission follows Resolution (NR-4)") |
| (d) production site verified | `selection_stage.py:143` (intent contradiction), `admission_stage.py:151` (post-stop admission refusal); typed outcomes from `selection_stage.py:196` / `resolution_stage.py:194` entries |
| (e) no downstream execution | zero attempts recorded under governance stop (`record.attempts == ()`); admission refuses the stopped outcome — nothing exists to admit |
| (f) replayable | `verify_resolution_record(record) == ()` for both terminal outcomes; double-run outcomes dataclass-equal (deterministic audit records) |

### D6-S5 — ADR-0105 (trust/integrity/provenance/governance consequence) — **PASS**

| Criterion | Evidence |
| --- | --- |
| (a) pipeline-level scenario | valid 0101–0104 prefix supplies the real resolved candidate as evaluation subject; real admitted-plugin origin record reused for provenance contradiction |
| (b) real invalid input → real API | real hash mismatch through `integrity_event_from_hash_comparison`; contradictory evidence class through `evaluate_trust`; a real `TrustFinding` fed into `evaluate_integrity`; contradictory origination flags through `evaluate_plugin_of_origin`; rewritten publisher identity through `assert_publisher_identity_preserved`; `OUTCOME_RESTRICT`/`DENY` decisions through `determine_operational_consequence` |
| (c) typed + names contract | `IntegrityFinding(status=FAIL)`, `TrustEvaluationError` ("classes must match"), `IntegrityEvaluationError` (§8.3/NR-3), `ProvenanceEvaluationError` (§9 contradictions), `ProvenanceImmutabilityError` (§6B), typed `OperationalConsequence` with `execution_affected=True` and `recovery_action_ref == ESTATE_FAIL_STOP_REFERENCE` under DENY |
| (d) production site verified | `trust_evaluation.py:296`, `integrity_evaluation.py:249` (+ `integrity_evaluation.py:305` hash-comparison entry), `provenance_evaluation.py:317/329/364` (probe-captured) |
| (e) no downstream execution | evaluation failures are raised before any governance input is produced; §8.3 refusal precedes any integrity finding emission |
| (f) replayable | trust evaluation double-run dataclass-equal; audit flow deterministic (`trust_participation`, `governance_consequence`); `freeze_evaluation_inputs` + `verify_frozen_input_equality` → True on original findings, **False** on a tampered PASS finding |

### D6-S6 — ADR-0106 (query/collection surfaces) — **PASS**

| Criterion | Evidence |
| --- | --- |
| (a) pipeline-level scenario | empty collection queried over a valid 0101–0104 prefix (`_stage4_prefix`); replay test records evaluation over the real realised candidate set |
| (b) real invalid input → real API | empty collection into `single_member` / `assert_no_fabrication_from_empty`; mutation-verb purpose into `Collection`; ownership-forged / unknown-family `QuerySurface`; class-C capability into `classify_language_capability`; changed collection into `replay_query_evaluation` |
| (c) typed + names contract | `EmptyCollectionFabricationError` (ADR-0106 empty-set rule), typed `EMPTY_RESULT`/`NO_RESOLUTION` record with no frozen input, `QuerySurfaceOwnershipError` (§6.3/NR-1), `QuerySurfaceContractError` (§6.2 families), `CollectionMutationError` (§13.2), `QuerySurfaceMutationError`, `LanguageClassificationError` with `NO_SYNTAX_ADOPTED_NOTE` (§6A) |
| (d) production site verified | `collection_semantics.py:275/661/681`, `query_surface_contract.py:202/223/290` (probe-captured); `collection_semantics.py:744/798` (record/replay entries, non-raising) |
| (e) no downstream execution | no synthetic member or fabricated candidate is produced from the empty collection; evaluation leaves `membership_signature(collection)` unchanged |
| (f) replayable | `replay_query_evaluation` over identical inputs → `matches is True` and equal `evaluation_digest`; changed collection → `matches is False`, digest differs |

## 3. Scenario evidence (Addendum C fields)

### DT-D6-01 — fail at ADR-0101

| Field | Value |
| --- | --- |
| Trace IDs / tests | `D6-T01a` `…malformed_identity_fails_stage1_and_stage2_is_unreachable` (`:439`); `D6-T01b` `…shorthand_reference_never_reaches_execution` (`:471`); `D6-T01c` `…invalid_namespace_fails_admission_before_write` (`:482`); `D6-T01d` `…plugin_origin_loss_is_architecturally_loud` (`:501`); `D6-T01e` `…fabricated_manifest_source_is_atomic_admission_failure` (`:522`) |
| ADR scope | ADR-0101 (identity, admissibility, origin); stage 2 proven unreachable |
| Dark classification | integration-dark; real APIs; no mocks/monkeypatching |
| Consumer / provider | suite → `plugin_identity_contract.py:139/108/144` (`parse_plugin_identity`); `plugin_admission.py:338/346/169` (`admit_plugin`), `:139/118` (`plugin_origin_from_metadata`, `PluginOrigin.from_metadata_dict`) |
| Exceptions (type · message · production line) | `PluginIdentityError` · "must be exactly one 'name@version' (got 'vector-plugin')" · `plugin_identity_contract.py:139`; `PluginIdentityError` · "name must be a non-empty string" · `:108`; `ShorthandResolutionError` · "'vector-plugin@latest' is a shorthand reference… (§6.6)" · `:144`; `ManifestAdmissibilityError` · "namespace 'unknown-family' is outside the adopted namespace-family model ('stdlib','plugins','workspace','scena') (§11)" · `plugin_admission.py:338` (same site for empty namespace); `AtomicAdmissionError` · "plugin identity invalid at admission: name must not contain '@'…" · `:346`; `AtomicAdmissionError` · "fabricated identity source 'runtime_hub_fallback:acme.tools@1.2.0' must remain explicitly distinguishable… (§13.4)" · `:169`; `PluginOriginLossError` · "metadata carries no 'plugin_origin' record… architecturally invalid (§9)" · `:139` and "record is incomplete; missing fields: ['namespace','plugin_identity','plugin_name','plugin_version'] (§9)" · `:118` |
| Observed vs expected | Expected: typed failure naming the violated contract, stage 2 never executes. Observed: all failures typed with contract citations; `sink.objects()` empty after every refusal; stage-2 sentinel never bound. **Match** |
| Pass/Fail | PASS (5/5 tests) |
| Replay evidence | Injections are pure input→exception functions; fabricated-source admission leaves no partial registry state; verified by registry-emptiness assertions |

### DT-D6-02 — fail at ADR-0102

| Field | Value |
| --- | --- |
| Trace IDs / tests | `D6-T02a` `…implementation_named_declaration_fails_vocabulary_no_candidate` (`:547`); `D6-T02b` `…unknown_capability_requirement_produces_no_candidate` (`:570`); `D6-T02c` `…hydration_violation_rejects_implicit_capability` (`:604`) |
| ADR scope | ADR-0102 on a real, admitted ADR-0101 substrate |
| Dark classification | integration-dark; no mocks/monkeypatching |
| Consumer / provider | `capability_contract.py:253` (`parse_manifest_capability_declarations`, `hydrate_capability_declarations`, `CapabilityRequirement.__post_init__`), `:488` (`assert_no_implicit_capabilities`); `capability_matching.py:201` (`CapabilityMatchingEngine.match`) |
| Exceptions / outcomes | `CapabilityVocabularyError` · "capability name 'qdrant' is outside the controlled vocabulary (§7.2)…" · `capability_contract.py:253` (same site for `'totally-made-up-capability'` requirement and hydration); `CapabilityHydrationError` · "implicit capability 'memory-persistence' detected in hydrated metadata (NR-7)…" · `capability_contract.py:488`; unprovided capability → typed non-raising `MatchingResult`: **0 possibilities**, exclusions e.g. "…provides ['vector-storage'], does not provide 'text-embedding'" (`capability_matching.py:201`) |
| Observed vs expected | Expected: no candidate produced. Observed: zero possibilities with recorded per-provider exclusion reasons; empty set realises `REALISED_EMPTY`; downstream selection yields governance layer, `fallback_eligible=False`. **Match** |
| Pass/Fail | PASS (3/3 tests) |
| Replay evidence | Matching/hydration deterministic over frozen inputs; exclusion text stable across re-runs |

### DT-D6-03 — fail at ADR-0103

| Field | Value |
| --- | --- |
| Trace IDs / tests | `D6-T03a` `…resource_deficiency_reduces_candidate_population` (`:628`); `D6-T03b` `…observation_failure_excludes_unobserved_and_unavailable` (`:662`); `D6-T03c` `…transport_posture_rejection_is_loud` (`:681`); `D6-T03d` `…malformed_requirement_stops_resource_stage` (`:700`) |
| ADR scope | ADR-0103 (resource observation/filtering; §11.6/§10.1 transport posture) on a real 0101+0102 prefix |
| Dark classification | integration-dark; no mocks/monkeypatching |
| Consumer / provider | `resource_contract.py:349`/`:353` (`ResourceRequirement.__post_init__`), `:511` (`assert_observation_transport_governed`), `:575` (`ResourceFilter.filter`); `integrity_evaluation.py:423` (`assess_observation_transport_posture`) |
| Exceptions / outcomes | `ResourceObservationError` · "unsupported resource requirement operator '~>'" · `resource_contract.py:349`; · "ordering operator '>=' requires a numeric threshold" · `:353`; `ObservationTransportIntegrityError` · "…verify_signatures=False without an explicit ADR-0105 governance record (§11.6)…" · `:511` (raise site inside the estate gate consumed by reference from `integrity_evaluation.py:399`); `ObservationTransportIntegrityError` · "…would silently inherit the estate's verify_signatures=False sync-engine posture (§10.1…)…" · `integrity_evaluation.py:423`; deficiency → typed `FilterResult`: 3 → 2 survivors, exclusion "…observed 'vram_free_bytes'=17179869184 does not satisfy >=25769803776 (§12.2)"; observation failure → 3 → 1 survivor, exclusions "'vram_free_bytes' is unknown; filtering evaluates observations only (§12.1)" / "no Resource observation for 'vram_free_bytes'" |
| Observed vs expected | Expected: candidate population reduced or execution stops. Observed: malformed requirement halts before any `FilterResult` exists (sentinel); real deficiency/observation failures reduce population with recorded exclusion reasons; ungoverned transport is loud, governed posture admitted (`hazard_recorded=True`). **Match** |
| Pass/Fail | PASS (4/4 tests) |
| Replay evidence | Filter deterministic on frozen observation tuples; realised set frozen ordering equals the survivor ordering |

### DT-D6-04 — fail at ADR-0104

| Field | Value |
| --- | --- |
| Trace IDs / tests | `D6-T04a` `…governance_exclusion_stops_execution_replayably` (`:727`); `D6-T04b` `…candidate_exhaustion_declares_no_valid_candidate` (`:766`); `D6-T04c` `…selection_contradiction_fails_loudly` (`:796`) |
| ADR scope | ADR-0104 (selection/resolution) on a real 0101–0103 prefix |
| Dark classification | integration-dark; no mocks/monkeypatching |
| Consumer / provider | `selection_stage.py:143` (`IntentDirective.__post_init__`), `:196` (`select_candidate`); `resolution_stage.py:194` (`resolve_candidates`), `:442` (`verify_resolution_record`); `admission_stage.py:151` (`admit_candidate`) |
| Exceptions / outcomes | `IntentAmbiguityError` · "Expressed intent carries duplicate ranked references […] an ambiguous intent cannot be interpreted deterministically (NR-6, §8.4)." · `selection_stage.py:143`; governance exclusion → `TERMINAL_OUTCOME_EXECUTION_STOPPED`, `resolved_candidate is None`, **0 attempts**, replayable reason "governance eliminated every candidate… fallback could only succeed by violating governance, which MUST NOT, CANNOT and SHALL NOT occur (Governance Preservation Rule)…"; exhaustion → `TERMINAL_OUTCOME_NO_VALID_CANDIDATE`, replayable reason "candidate set exhausted (§11.4): every governance-compliant candidate failed candidate-level resolution (3 attempts recorded, in frozen ordering)…"; post-stop `admit_candidate` → `ResolutionStageError` · "Admission follows Resolution (NR-4): only a resolved candidate… can be admitted; got outcome 'EXECUTION_STOPPED'…" · `admission_stage.py:151` |
| Observed vs expected | Expected (DT-0104-03 pattern): Candidate exhausted → No Candidate + Replayable Reason + deterministic audit record. Observed exactly; selection layer `governance`, `fallback_eligible=False` under exclusion. **Match** |
| Pass/Fail | PASS (3/3 tests) |
| Replay evidence | `verify_resolution_record(record) == ()` for both terminal outcomes; double-run resolution outcomes dataclass-equal (deterministic audit records) |

### DT-D6-05 — fail at ADR-0105

| Field | Value |
| --- | --- |
| Trace IDs / tests | `D6-T05a` `…integrity_hash_mismatch_failures_flow_through_trust_chain` (`:822`); `D6-T05b` `…provenance_contradictions_fail_loudly` (`:879`); `D6-T05c` `…contradictory_evidence_classes_are_rejected` (`:908`) |
| ADR scope | ADR-0105 (trust §7, integrity §8/§8A, provenance §9/§6B, governance consequence) on a real 0101–0104 prefix |
| Dark classification | integration-dark; no mocks/monkeypatching |
| Consumer / provider | `integrity_evaluation.py:305` (`integrity_event_from_hash_comparison`), `:249` (`evaluate_integrity` refusal), `:357` (`assess…` entry); `trust_evaluation.py:296` (`evaluate_trust` class check); `provenance_evaluation.py:329`/`:317` (`evaluate_plugin_of_origin`), `:364` (`assert_publisher_identity_preserved`); `governance_consequence.py` (`determine_operational_consequence`); `evaluation_records.py` (`freeze_evaluation_inputs` / `verify_frozen_input_equality`) |
| Exceptions / outcomes | `IntegrityFinding(status=FAIL)` + typed event · "current hash differs from recorded original hash (§8A…)" · `integrity_evaluation.py:305` (non-raising emission); `TrustEvaluationError` · "evidence record class 'identity_evidence' supplied under class 'provenance_evidence'; classes must match" · `trust_evaluation.py:296`; `IntegrityEvaluationError` · "input class 'observation_records' carries a trust finding (§8.3, NR-3): trust findings are not §8.2 integrity inputs" · `integrity_evaluation.py:249`; `ProvenanceEvaluationError` · "a non-Plugin-originated object carries a PluginOrigin record; origin carriage and origination flag contradict each other (§9)" · `provenance_evaluation.py:329`, and "Plugin-originated registry object carries no PluginOrigin… architecturally invalid (§9)" · `:317`; `ProvenanceImmutabilityError` · "subsequent state carries publisher identity 'someone-else'… but the historically preserved record holds 'example'… (§6B)" · `provenance_evaluation.py:364`; governance consequence: `OUTCOME_RESTRICT` → `execution_affected=True`, audit flow `governance_consequence`; literal `DENY` → `recovery_action_ref == ESTATE_FAIL_STOP_REFERENCE` |
| Observed vs expected | Expected: recorded outcome, typed result, deterministic consequence, replayable evaluation. Observed: all failures typed with contract citations; unchanged publisher identity passes the guard quietly, only a rewrite fails. **Match** |
| Pass/Fail | PASS (3/3 tests) |
| Replay evidence | Trust evaluation double-run dataclass-equal; audit flows deterministic (`trust_participation`, `governance_consequence`); `verify_frozen_input_equality(frozen, findings) is True` and **False** against a tampered `status="PASS"` finding — frozen-input equality detects any mutation |

### DT-D6-06 — fail at ADR-0106

| Field | Value |
| --- | --- |
| Trace IDs / tests | `D6-T06a` `…empty_collection_is_first_class_and_never_fabricates` (`:940`); `D6-T06b` `…query_surface_owner_tampering_is_refused` (`:961`); `D6-T06c` `…syntax_adoption_gate_refuses_new_chord_syntax` (`:996`); `D6-T06d` `…query_evaluation_replay_evidence_over_real_pipeline_output` (`:1013`) |
| ADR scope | ADR-0106 (collection semantics, query surfaces, syntax-adoption gate) on a real 0101–0104 prefix |
| Dark classification | integration-dark; no mocks/monkeypatching |
| Consumer / provider | `collection_semantics.py:661` (`single_member`), `:681` (`assert_no_fabrication_from_empty`), `:275` (`Collection` purpose guard), `:744` (`record_query_evaluation`), `:798` (`replay_query_evaluation`); `query_surface_contract.py:223` (ownership), `:202` (families), `:290` (`classify_language_capability`) |
| Exceptions / outcomes | `EmptyCollectionFabricationError` · "single-result extraction over an empty collection is refused: …an empty result is never converted into a synthetic result or a fabricated candidate (ADR-0106 empty-set rule…)" · `collection_semantics.py:661`; same type from the derivation guard · "derivation over an empty collection cannot produce a member…" · `:681`; typed empty record: `result_semantics=EMPTY_RESULT`, `resolution_outcome=NO_RESOLUTION`, `frozen_input=None`, note "empty collection: no inputs consumed, none frozen…"; `QuerySurfaceOwnershipError` · "query surface 'grabby' records owner 'ADR-0106' for family 'TRUST'; ownership remains with 'ADR-0105' (§6.3, NR-1)…" · `query_surface_contract.py:223`; `QuerySurfaceContractError` · "concept family 'PLUGIN' is not one of the §6.2 expressible families […]" · `:202`; `CollectionMutationError` · "collection purpose declares a mutation verb; collections express, traverse and aggregate — they never create, mutate or own (§13.2)" · `collection_semantics.py:275`; `LanguageClassificationError` · "capability 'query grammar' classified C (New Chord Syntax): ADOPTION REFUSED… future syntax adoption requires a separate authority disposition…" + `NO_SYNTAX_ADOPTED_NOTE` · `query_surface_contract.py:290` |
| Observed vs expected | Expected: no fabrication, typed outcome, replayable evidence. Observed: empty collection is first-class (`EMPTY_RESULT`/`NO_RESOLUTION`, no frozen input, no fabricated member); partial expectation over a non-empty real collection yields typed `PARTIAL_RESOLUTION`; replay over identical inputs matches. **Match** |
| Pass/Fail | PASS (4/4 tests) |
| Replay evidence | `replay_query_evaluation(record, collection)` → `matches is True`, equal `evaluation_digest`; changed consumed inputs (different realised set) → `matches is False`, digest differs; `membership_signature(collection)` unchanged by evaluation |

## 4. DT-D6-07 — progressive failure sweep

Six runs (`test_dt_d6_07_progressive_sweep_run[1..6]`, sweep helper at `:1067`,
assertions at `:1156`; distinct-stop-points test at `:1172`). Each run builds
the valid prefix for stages 1..N−1 from real platform objects, then injects the
stage-N failure through a real invalid input to the real API. Trace ID prefix
`D6-SW`. The sweep asserts, per run: exact stop point, last successful stage,
first failing stage, typed error, and the production raise site (file + line);
and proves replayability by re-running each injector and requiring the
identical trace (`production_site`, error type, message, stop point all equal).

| Run | Last successful stage | First failing stage | Stop point (typed error) | Production raise site | Failure injected |
| --- | --- | --- | --- | --- | --- |
| `D6-SW1` | 0 (none) | 1 | `ManifestAdmissibilityError at plugin_admission.py:338` | `plugin_admission.py:338` | manifest with namespace `unknown-family` (outside the §11 namespace-family model) → `admit_plugin` |
| `D6-SW2` | 1 | 2 | `CapabilityVocabularyError at capability_contract.py:253` | `capability_contract.py:253` | declaration `["qdrant"]` (implementation name, §7.2) → `parse_manifest_capability_declarations` |
| `D6-SW3` | 2 | 3 | `ResourceObservationError at resource_contract.py:349` | `resource_contract.py:349` | `ResourceRequirement(operator="~>")` (unsupported operator) |
| `D6-SW4` | 3 | 4 | `IntentAmbiguityError at selection_stage.py:143` | `selection_stage.py:143` | expressed intent with duplicate ranked refs (NR-6, §8.4) → `IntentDirective` |
| `D6-SW5` | 4 | 5 | `TrustEvaluationError at trust_evaluation.py:296` | `trust_evaluation.py:296` | `EvidenceRecord(EVIDENCE_IDENTITY)` supplied under `EVIDENCE_PROVENANCE` → `evaluate_trust` |
| `D6-SW6` | 5 | 6 | `EmptyCollectionFabricationError at collection_semantics.py:661` | `collection_semantics.py:661` | `single_member(empty_collection(...))` (empty-set rule) |

Sweep proof obligations, all asserted in-suite:

- **Every stage may fail** — six distinct stages each stopped the pipeline when fed a real invalid input.
- **Every failure is attributable** — each stop point sits in exactly one expected stage module (`_SWEEP_STOP_MODULES`, `:1048`) with the expected typed error (`_SWEEP_ERROR_TYPES`, `:1057`), and no downstream stage input ever materialised past the failure (registry emptiness, sentinel bindings, prefix assertions per run).
- **Every failure is replayable** — an identical re-run of each injector produces the identical trace: same typed error, same message, same production site (`test_dt_d6_07_progressive_sweep_run` replay block).
- **Stop points are distinct** — `test_dt_d6_07_sweep_covers_all_six_stages_with_distinct_stop_points` asserts six distinct (module, error-type) stop points with non-empty messages.

## 5. Honesty notes

1. **Typed non-raising failure paths (not gaps).** Four mandated scenarios fail
   through typed *outcomes/records* rather than exceptions, because that is the
   production contract's mandated posture: resource deficiency and observation
   failure (typed `FilterResult` exclusions), unprovided-capability matching
   (typed zero-possibility `MatchingResult` with recorded exclusions), the
   governance stop / candidate exhaustion (typed terminal outcomes with
   replayable reasons, per ADR-0104 first-class terminal-outcome posture), and
   the integrity hash mismatch (typed `IntegrityFinding(status=FAIL)` + event;
   RA-9 — integrity evaluation never aborts execution). Each is recorded with
   its production entry-point line; none is fabricated.
2. **Transport-posture raise site.** For `verify_signatures=False`, the raise
   originates inside the estate gate `assert_observation_transport_governed`
   (`resource_contract.py:511`), which `assess_observation_transport_posture`
   (defined at `integrity_evaluation.py:357`) consumes by reference at
   `integrity_evaluation.py:399`. Both lines are probed and recorded; the
   silent-inheritance case raises directly at `integrity_evaluation.py:423`.
3. **Audit-flow vocabulary.** Evaluation audit-flow identifiers are lowercase
   strings (`trust_participation`, `governance_consequence` —
   `evaluation_records.py:42-45`). An initial uppercase assumption was
   corrected against production; recorded here so the evidence is
   reproducible. Not a defect.
4. **No mandated scenario lacks a real failure path.** All six gates have
   verified typed failure/stop paths at pipeline level.
5. **No platform defects found** during this validation. The production raise
   sites, typed outcomes, and determinism guarantees behaved consistently
   across probes, suite runs, and replays.

## 6. Gate summary

| Gate | Stage | Disposition |
| --- | --- | --- |
| D6-S1 | ADR-0101 admission | PASS |
| D6-S2 | ADR-0102 capability | PASS |
| D6-S3 | ADR-0103 resource/observation | PASS |
| D6-S4 | ADR-0104 selection/resolution | PASS |
| D6-S5 | ADR-0105 trust/integrity/provenance | PASS |
| D6-S6 | ADR-0106 query/collection | PASS |

All six gates PASS; every scenario evidenced with probed production file+line;
suite green (29/29); no mocks or monkeypatching anywhere.

GATE: PASS