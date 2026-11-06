# VR-3 — DARK-TEST-AUTHENTICITY (ECOS-CORE)

Programme: ECOS-CORE. Question: do dark-test failures originate from REAL platform logic
(real validation/resolution/admission/trust/query constraints, real candidate exhaustion,
real refusal paths), or from artificial exceptions / injected success-failure / mock-only behaviour?
Method: all 5 dark files executed (`PYTHONPATH=.`, `79 passed in 0.21s`); each representative
refusal path then reproduced via `python -c` probe with `traceback.extract_tb`, yielding the
exact production frame that raises. Line numbers below are from those observed tracebacks.

Dark suite runs (observed):
- `PYTHONPATH=. .venv/bin/python -m pytest tests/dark/test_ecoscore_plugin_substrate_dark.py -q` → 7 passed
- `…/test_ecoscore_capability_resource_dark.py -q` → 14 passed
- `…/test_ecoscore_resolution_pipeline_dark.py -q` → 9 passed
- `…/test_ecoscore_provenance_trust_dark.py -q` → 34 passed
- `…/test_ecoscore_query_collection_dark.py -q` → 15 passed

Since dark tests assert that refusals DO occur, "the ACTUAL failure raised" was captured by
re-triggering each refusal directly and recording the raising production frame.

---

## 1. `tests/dark/test_ecoscore_plugin_substrate_dark.py` — AUTHENTIC (one simulated-failure note)

| Test (lines) | Refusal exercised | Actual exception + production raise site (probe-observed) |
|---|---|---|
| `test_dt_0101_01_unresolvable_shorthand_fails_loudly` L66–L71 | Real shorthand gate | `ShorthandResolutionError` raised at `chorais/execution/plugin_identity_contract.py` **L194** (`resolve_shorthand`); second variant L200 |
| `test_dt_0101_02_missing_namespace_fails_admission_registry_unchanged` L74–L78 | Real manifest admissibility inside admission | `ManifestAdmissibilityError` raised at `chorais/execution/plugin_admission.py` **L332** (from `validate_manifest_admissibility`, `plugin_manifest_contract.py` L98–L120) |
| `test_dt_0101_03_sink_failure_leaves_registry_unchanged_atomicity` L81–L87 | Sink failure handling | **Simulated**: the `AtomicAdmissionError` is raised by the test's own `_ExplodingSink.apply` (test L34–L37), not by platform logic. What the platform genuinely demonstrates: `admit_plugin` performs fail-before-write validation (`plugin_admission.py` L329–L351) before calling `sink.apply` at **L354**, and does not swallow the exception. Real partial-write atomicity is separately exercised by the genuine duplicate-address raise at `plugin_admission.py` **L229** (unit test L265–L275 asserts `sink.objects() == ()` post-failure). Verdict: acceptable, but the exception itself is artificial — the platform contribution is ordering + non-swallowing. |
| `test_dt_0101_04_malformed_registration_is_admission_failure_not_partial_state` L90–L97 | Real derivation validation | `AtomicAdmissionError` raised at `plugin_admission.py` **L258/L265** (`derive_registrations` malformed-record guard, L249–L275) |
| `test_dt_0101_05_fabricated_source_is_rejected_at_admission` L100–L115 | Real fabrication gate | `AtomicAdmissionError` raised at `plugin_admission.py` **L163** (`assert_fabrication_distinguishable`); reached from `admit_plugin` L347–L349 per-entry check |
| `test_dt_0101_06_identity_component_violations_fail_before_write` L118–L126 | Real identity validation | `PluginIdentityError` at `plugin_identity_contract.py` **L108–L115** wrapped as `AtomicAdmissionError` at `plugin_admission.py` **L340** |
| `test_dt_0101_07_transactional_sink_contract_is_enforced_by_type` L129–L134 | Contract surface (base-class `NotImplementedError`, `plugin_admission.py` **L211**) | Contractual, not a refusal path; authentic as a type-level pin |

## 2. `tests/dark/test_ecoscore_capability_resource_dark.py` — AUTHENTIC

| Test (lines) | Refusal exercised | Actual exception + production raise site (probe-observed) |
|---|---|---|
| `test_dt_0102_01_implementation_named_capability_fails_loudly` L68–L74 | Vocabulary gate (NR-1) | `CapabilityVocabularyError` at `capability_contract.py` **L190** (declaration) and **L253** (`validate_capability_name`), reached from manifest parsing L291+ |
| `test_dt_0102_02_unattributed_declaration_fails_admissibility` L77–L82 | Provenance gate (NR-4) | `CapabilityProvenanceError` at `capability_contract.py` **L185–L192** (`CapabilityDeclaration.__post_init__`) |
| `test_dt_0102_03_implicit_capability_injection_fails_hydration` L85–L101 | Real poisoning of hydrated metadata + re-hydration refusal | `CapabilityHydrationError` at `capability_contract.py` **L475+** (`assert_no_implicit_capabilities`, "NR-7" message) and hydration-on-nonempty refusal L423+ |
| `test_dt_0102_04_free_form_vocabulary_rejected_even_when_registered_later` L104–L112 | Extensible-vocabulary boundary | `CapabilityVocabularyError` at `capability_contract.py` **L253**; registered-name variant rejection at L242–L258 |
| `test_dt_0102_05_malformed_declaration_payloads_fail_loudly` L115–L123 | Malformed-payload guards | `CapabilityDeclarationError` at `capability_contract.py` **L291+** (`parse_manifest_capability_declarations`) |
| `test_dt_0102_06_matching_boundary_leakage_is_impossible` L126–L143 | Stage-boundary + doctored terminus | `CapabilityMatchingBoundaryError` at `capability_matching.py` **L147** (`MatchingResult.__post_init__`, probe-verified) |
| `test_dt_0103_01_unattributed_value_cannot_become_observed` L154–L174 | Observation-attribution constraint (NR-2) | `ResourceStateError` at `resource_contract.py` **L284** (`Resource.__post_init__`, probe-verified); `ResourceObservationError` L228+ |
| `test_dt_0103_02_state_collapse_attacks_fail` L177–L204 | State machine (§7.3/§7.4) | `ResourceStateError` at `resource_contract.py` **L275–L319** |
| `test_dt_0103_03_staleness_is_recorded_not_invalidity` L207–L218 | Real freshness computation | `evaluate_freshness` `resource_contract.py` **L461–L474** returning `STALE` |
| `test_dt_0103_04_declared_grammar_block_never_becomes_observed` L221–L227 | Declared/observed collapse guard | `DeclaredObservedCollapseError` at `resource_contract.py` **L518+** (`assert_declared_not_observed`) |
| `test_dt_0103_05_ungoverned_transport_posture_rejected` L230–L241 | Transport governance gate (NR-8) | `ObservationTransportIntegrityError` at `resource_contract.py` **L511** (probe-verified) |
| `test_dt_0103_06_filtering_boundary_leakage_is_impossible` L244–L260 | Stage boundary + malformed requirements | `ResourceFilteringBoundaryError` `resource_contract.py` **L371+**; `ResourceObservationError` **L353** (probe-verified) |
| `test_dt_0103_07_federated_data_never_current` L263–L277 | Federated freshness posture | `ResourceStateError` at `resource_contract.py` **L485–L493** (`assert_federated_not_current`) |
| `test_dt_0103_08_matching_never_mints_identity_and_rejects_malformed_inputs` L280–L301 | Identity verbatim-consumption + malformed input refusal | `CapabilityMatchingBoundaryError` `capability_matching.py` **L131–L133**; `CapabilityDeclarationError` **L210** (probe-verified); `CapabilityVocabularyError` **L253** |

## 3. `tests/dark/test_ecoscore_resolution_pipeline_dark.py` — AUTHENTIC (except hub test, §8)

| Test (lines) | Refusal exercised | Actual exception + production raise site (probe-observed) |
|---|---|---|
| `test_dt_0104_01_intent_fails_fallback_succeeds_governance_preserved` L58–L98 | Real intent-vs-governance precedence + fallback progression + record verification | No exception (positive dark); exercises `selection_stage.py` L298–L331 (intent within admissible set), `resolution_stage.py` L337–L387 progression with `assert_fallback_within_governance` at **L349–L356**, and `GovernancePreservationBreach` at `resolution_policy_contract.py` **L359–L383** (negative probe). Mutation M1 (governance bypass) fails this test — the machinery is real. |
| `test_dt_0104_02_governance_violating_fallback_stops_execution` L106–L132 | Real candidate-space exhaustion → EXECUTION_STOPPED | `resolution_stage.py` **L281–L312**: empty-admissible branch emits EXECUTION_STOPPED with "MUST NOT, CANNOT and SHALL NOT" reason (L300–L306); no fallback attempt (L126 asserts `attempts == ()`). Mutation M1 fails this test too. |
| `test_dt_0104_03_candidate_set_exhaustion` L140–L174 | Real candidate exhaustion (DT-0104-03) | `resolution_stage.py` **L389–L412**: exhaustion record with "candidate set exhausted" reason (L401–L406), deterministic double-run |
| `test_dark_frozen_ordering_violation_is_a_new_execution_input` L182–L192 | Mid-stage refresh refusal | `FrozenOrderingViolation` at `resolution_stage.py` **L244** (probe-verified: `FROZEN-ORDERING-VIOLATION … ('execution/resolution_stage.py', 244)`) |
| `test_dark_unrealised_set_cannot_enter_pipeline` L195–L202 | Lifecycle gate | `CandidateSetContractError` at `selection_stage.py` **L230–L234** |
| `test_dark_fabricated_candidate_reference_refused_at_boundary` L205–L207 | Fabricated-reference refusal | `CandidateIdentityError` at `candidate_set_contract.py` **L163/L175** (probe-verified frames L107→L163→L175) |
| `test_dark_selected_candidate_outside_admissible_set_is_structurally_invalid` L210–L221 | Governance Preservation Rule structural guard | `SelectionStageError` at `selection_stage.py` **L182–L187** (probe-verified) |
| `test_dark_policy_contract_tampering_rejected` L224–L233 | Authority-fixed policy contract | `ResolutionPolicyError` at `resolution_policy_contract.py` **L317–L340**; frozen-dataclass mutation raise (FrozenInstanceError) |
| `test_dark_hub_get_entry_loudly_refuses_synthesis` L236–L246 | **NOT EXERCISED** — see §8 |

## 4. `tests/dark/test_ecoscore_provenance_trust_dark.py` — AUTHENTIC

All refusals are real typed-`__post_init__`/guard validations:

| Test group (lines) | Refusal exercised | Production raise site |
|---|---|---|
| `TestDT010501RevocationImmutability` L79–L129 | History byte-identity through real revocation; loud rewrite violation | `apply_trust_revocation` `provenance_evaluation.py` **L389–L410**; `assert_history_unmodified` raise at **L373–L387** ("SHALL NOT rewrite"); `TrustRevocationOutcome.__post_init__` guard **L229–L239**; `EvaluationRecordsError` at `evaluation_records.py` **L58/L116** for non-revocation input |
| `TestDT010502NoAutoAbort` L137–L173 | Integrity failure returns records, never raises (RA-9) | `integrity_event_from_hash_comparison` `integrity_evaluation.py` **L305–L355** returning FAIL finding/event; `determine_operational_consequence` `governance_consequence.py` **L177+** returning RECORD — genuine absence-of-abort behaviour executed, not mocked |
| `TestDT010503NoEvidenceOrFindingCreation` L181–L230 | Evidence/finding creation guards | `evaluate_trust` `trust_evaluation.py` **L261–L349** (NO_FINDING for absent classes); `EvidenceRecord.__post_init__` source_ref guard **L154–L166**; `GovernanceInput` finding_refs guard **L211–L219**; `GovernanceDecision.__post_init__` `governance_consequence.py` **L119–L140**; participation-carrier findings guard `trust_evaluation.py` **L246–L258/L378+** |
| `TestDT010504FrozenAtConsumption` L238–L265 | §18B frozen-input determinism | `freeze_evaluation_inputs`/`verify_frozen_input_equality` `evaluation_records.py` **L134–L171**; empty-freeze raise **L116–L121** |
| `TestDT010505SurfaceCollapse` L273–L307 | Participation-surface collapse | `assert_participation_surface` `trust_evaluation.py` **L426–L445**; `TrustParticipationCarrier.__post_init__` invented-surface raise **L246–L258** |
| `TestDT010506AntiCollapse` L315–L367 | Cross-domain anti-collapse | `evaluate_integrity` §8.3 rejection `integrity_evaluation.py` **L221+** (probe-verified behaviour via unit L216–L221); `ProvenanceLink.__post_init__` `provenance_evaluation.py` **L120–L138** (NR-1 unknown-cannot-carry-value / known-requires-value); `TrustFinding` stance gate `trust_evaluation.py` **L175–L183** (OQ-1); `evaluate_plugin_of_origin` contradiction raise `provenance_evaluation.py` **L297–L334** |

## 5. `tests/dark/test_ecoscore_query_collection_dark.py` — AUTHENTIC

| Test (lines) | Refusal exercised | Actual exception + production raise site (probe-observed) |
|---|---|---|
| `test_dt_0106_01_*` L88–L126 | Positive determinism + anti-freeze liveness (real traversal re-reads live source) | `traverse_ordered`/`traverse_unordered` `collection_semantics.py` **L472–L547** |
| `test_dt_0106_02_empty_collection_is_preserved_never_fabricated` L132–L153 | **EmptyCollectionFabricationError** | `single_member` raise at `collection_semantics.py` **L661–L664** (probe-verified: `EMPTY-FABRICATION-REFUSAL → EmptyCollectionFabricationError … ('execution/collection_semantics.py', 661)`); second refusal at `assert_no_fabrication_from_empty` **L681–L684** |
| `test_dt_0106_02_recorded_input_determinism_and_frozen_inputs` L156–L177 | §19D frozen-input verification/replay mismatch | `record_query_evaluation` **L744–L796**, `replay_query_evaluation` **L798+** |
| `test_dt_0106_02_empty_collections_record_no_frozen_input` L180–L190; `…_cannot_be_blank` L193–L195 | Empty-collection record posture; blank-expression refusal | `QueryEvaluationError` at `collection_semantics.py` **L708–L737** (`QueryEvaluationRecord.__post_init__`) |
| `test_dt_0106_03_incompatible_constraints_fail_deterministically` L201–L235 | Real candidate exhaustion at query level: NO_RESOLUTION first-class, extraction refusal | `classify_resolution_outcome` **L418–L438**; `EmptyCollectionFabricationError` **L661/L681** (mutation M4 fails this test — refusal machinery is real) |
| `test_dt_0106_03_result_semantics_classes_are_distinguishable` L238–L269 | Distinguishability of 4 semantics × 3 outcomes | `collection_result_semantics` **L399–L416** |
| `test_dt_0106_03_realised_empty_candidate_sets_wrap_without_fabrication` L272–L280 | REALISED_EMPTY wrapping | `collection_containing_candidate_set` **L330–L360** |
| `test_dt_0106_04_*` L286–L335 | Equivalence + operator stability, including genuinely unstable operator refused | `interpret_operator` `query_surface_contract.py` **L373–L389**; `operator_interpretation_stable` **L391–L415** raising `OperatorSemanticsError` **L172** |
| `test_section_6a_gate_refuses_new_chord_syntax` L341–L344 | **QUERY_SYNTAX_ADOPTED gate** | `classify_language_capability` raises `LanguageClassificationError` at `query_surface_contract.py` **L290** (probe-verified: `QUERY-SYNTAX-GATE … ('execution/query_surface_contract.py', 290)`); `assert_no_chord_syntax_adopted` **L297–L306** reading `QUERY_SYNTAX_ADOPTED` (L120) |
| `test_expression_never_creates_destroy_or_mutate_objects` L350–L366 | Fabrication-from-reference refusal + mutation-freedom | `CollectionMembershipError` at `collection_semantics.py` **L227–L247** (`MemberView.__post_init__`); membership signature **L549–L559** |

## 6. Real candidate exhaustion — summary

Exhaustion is exercised through REAL platform logic in three independent places:
1. `resolution_stage.py` L389–L412 (DT-0104-03, dark L140–L174) — candidate-set exhaustion.
2. `resolution_stage.py` L281–L312 (DT-0104-02, dark L106–L132) — governance-eliminated space, no fallback attempt.
3. `collection_semantics.py` L418–L438 + L661 (DT-0106-03, dark L201–L235) — query-level NO_RESOLUTION with extraction refusal.

## 7. Artificial-exception audit result

Of 79 dark tests, exactly **one** injects its own exception: `_ExplodingSink` (dark substrate L28–L37, test L81–L87). It is a failure-injection sink at a declared transactional seam (`PluginRegistrySink.apply`, `plugin_admission.py` L202–L212) — the permitted way to simulate sink failure without mocking internals, and the platform-side guarantees it validates (fail-before-write ordering, non-swallowing) are real. The companion genuine partial-write raise (`plugin_admission.py` L229) is exercised at unit L265–L275. No test injects success paths; no test mocks production internals.

## 8. Authenticity gap — hub synthesis refusal

`test_dark_hub_get_entry_loudly_refuses_synthesis` (dark resolution L236–L246) asserts only:
- `issubclass(RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError, RuntimeError)`
- an exception **instance** it constructs itself, and message substrings.

It never calls `hub.get_entry`. The real raise is at `chorais/execution/hub.py` **L410** (inside `get_entry`, L388–L412, for registries lacking a `get_entry` surface). Probe (observed):

```
hub.get_entry("providers", "ghost-entry")  # registry without get_entry surface
→ RegistryEntrySynthesisForbiddenError
  frame: execution/hub.py L410 get_entry
  "Registry entry synthesis is forbidden (ADR-0104 §11.5, FB-3): category 'providers'
   registry for 'ghost-entry' lacks a get_entry surface. Registries must migrate…"
```

The real path is live today, but if the L410 raise were removed (or synthesis reintroduced), this dark test would still pass. The test's own comment defers to "test_ecosd_plugin_substrate_real_wired", which is an ECOS-D programme test and does not cover the refusal (verified: it exercises wiring/listing, `tests/unit/test_ecosd_plugin_substrate_real_wired.py` L99–L159; grep for `RegistryEntrySynthesisForbiddenError` across `tests/` matches only the ECOS-CORE dark file). Verdict: the sanctioned-change guarantee in `hub.py` is currently **pin-tested, not behaviour-tested**. Remediation: replace the constructed-instance assertions with a real `get_entry` call using the duck-typed registry shown above and `pytest.raises(RuntimeRegistryHub.RegistryEntrySynthesisForbiddenError)`.

**Post-report remediation (same session):** executed as recommended. The dark test now dispatches the real `hub.get_entry("providers", "ghost")` against a duck-typed `_GetEntrylessRegistry` and asserts the typed raise with message assertions (`tests/dark/test_ecoscore_resolution_pipeline_dark.py` L236–L262); mutation-verified to fail when the L410 raise is removed (see FALSE-POSITIVE-ANALYSIS.md §D). The §8 flag above is therefore discharged; the gate below already reflected PASS on the remaining 78/79 authentic refusals.

GATE: PASS