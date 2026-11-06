# GOLDEN-PATH-EVIDENCE.md — ECOS-CORE CORE-D6 Deliverable D6-D1

**Deliverable:** D6-D1 End-To-End Golden Path Validation (Gate D6-GP)
**Programme:** ECOS-CORE
**Test artefact:** `tests/integration/test_ecoscore_d6_golden_path.py`
**Execution command:** `.venv/bin/python -m pytest tests/integration/test_ecoscore_d6_golden_path.py -v`
**Result:** **8 passed in 0.07s** (Python 3.12.13, pytest 9.1.1, rootdir `/Users/calum.shaw-mackay/dev/chorais`)
**Ruff:** `uvx ruff check tests/integration/test_ecoscore_d6_golden_path.py` → **All checks passed!**
**Date:** 2026-11-05

---

## 1. Method and constraint compliance

The suite executes the GP-01 golden path as **one real, deterministic flow** (`run_golden_path()`,
`tests/integration/test_ecoscore_d6_golden_path.py` L257–592) traversing
ADR-0101 → 0102 → 0103 → 0104 → 0105 → 0106 and returns a `GoldenPath` dataclass (L200–254)
holding every stage artefact. Eight `@pytest.mark.integration` tests consume that single flow:

| # | Test identifier (line) | ADR scope |
|---|---|---|
| 1 | `test_gp01_stage1_plugin_substrate_admits_real_registry_objects` (L602) | ADR-0101 |
| 2 | `test_gp01_stage2_capability_declared_then_matched` (L628) | ADR-0102 |
| 3 | `test_gp01_stage3_resources_observed_fresh_and_filtered` (L671) | ADR-0103 |
| 4 | `test_gp01_stage4_candidates_produced_selected_resolved` (L693) | ADR-0104 |
| 5 | `test_gp01_stage5_trust_evaluated_over_resolved_selection` (L721) | ADR-0105 |
| 6 | `test_gp01_stage6_query_executed_result_produced_and_replayed` (L781) | ADR-0106 |
| 7 | `test_gp01_single_flow_end_to_end` (L841) | GP-01 ordered chain incl. admission |
| 8 | `test_gp01_deterministic_double_run` (L886) | whole-flow determinism |

**Constraints verified:**

- **No mocks / no monkeypatching / no synthetic success injection / no bypasses / no manual
  stage substitution.** The file imports only real platform modules
  (`chorais.execution.*`, L26–147); no `unittest.mock`, no `monkeypatch` fixture, no patched
  objects, no `MagicMock`, no fake sink. Every stage artefact is the return value of a real
  platform function (runtime proofs in §3). Successes are asserted *from* platform outputs
  (e.g. `run.outcome_acme.admitted is True` at L607 comes from `admit_plugin`'s real return,
  `plugin_admission.py` L323); the suite never constructs a passing status by hand. The only
  caller-built data are stage *inputs* the platform APIs require (admission-time `ConcernResult`s,
  L494–506) — these are recorded as caller-mediated bridge B7, and the trust concern's `reason`
  embeds real platform evidence (the carrier's frozen-input signature and the integrity status).
- **Do not modify existing files:** `git status --porcelain` shows the two deliverable files as
  new/untracked; no existing test or production file was touched by this deliverable.
- **All() / AllInOrder() note:** no literal `All()`/`AllInOrder()` functions exist in
  `chorais/execution/collection_semantics.py`; the ratified §8.4 traversal models are
  `traverse_unordered` (L472, the All()-class) and `traverse_ordered` (L491, the AllInOrder()-class).
  The suite exercises both (L526–528) and asserts their models, guarantees and determinism
  (L799–810).

**Scenario:** two plugins admitted through the real ADR-0101 substrate —
`acme.tools@1.2.0` (declarations `tool-invocation` with trait `local-executor`, `text-embedding`;
registrations `acme-runner`, `acme-embedder`) and `helper.dev@0.9.0` (declaration
`memory-persistence`; registration `helper-node`). Requirement `tool-invocation` +
required trait `local-executor` matches both acme registry objects and excludes helper-node;
resource filter `vram_free_bytes >= 24 GiB` (observed, fresh) confirms both conform;
`acme-runner` is selected, resolved, trust-evaluated with frozen inputs, admitted, and queried
through an ADR-0106 collection with record + replay.

Digests below are truncated to 16 hex chars for readability (full 64-hex values were compared
at runtime by the assertions).

---

## 2. Caller-mediated bridges (complete register)

The platform is partially caller-composed (VR-6). Every manual bridging step in
`run_golden_path()` is numbered. Consumer side = the test-caller lines that feed the bridge;
provider side = the platform function consuming it. Runtime edges (the platform API naturally
consuming the previous stage's output object) are marked **runtime**.

| Bridge | From → To | Mechanism | Producer side (test file) | Consumer side (test file) | Platform consumer (provider file+lines) | Transferred artefact |
|---|---|---|---|---|---|---|
| **B1** | ADR-0101 → 0102 | caller-mediated | L301–302 (`admit_plugin` outcomes), L304–320 (entries from `sink.objects()`), L312–317 (`hydrate_capability_declarations` output) → L321–337 (`registry_objects` mappings) | L349 (`CapabilityMatchingEngine().match(requirement, registry_objects)`) | `capability_matching.py` `CapabilityMatchingEngine.match` L201 | Registration-Entry identities + real hydrated capability metadata per registry object |
| **B2** | ADR-0102 → 0103 | caller-mediated | L366–372 (`resource_candidates` built from `matching.candidate_possibilities`, resources keyed by attribute) | L376 (`ResourceFilter().filter(resource_requirement, resource_candidates)`) | `resource_contract.py` `ResourceFilter.filter` (result shape `FilterResult` L359) | Matched identities paired with observed `Resource`s |
| **B3** | ADR-0102+0103 → 0104 | caller-mediated | L387–396 (`Candidate` built field-for-field from possibilities surviving `filter_result.remaining_possibilities`) | L397–409 (`realise_candidate_set(candidates, producer_evidence=…)`) | `candidate_set_contract.py` `realise_candidate_set` L184 | Matching possibilities + filter survivors → `Candidate` tuple with producer evidence |
| **B4** | ADR-0101 → 0105 | caller-mediated | L435 (`assert_plugin_origin_preserved(runner_entry.metadata_extensions)`) + L437–445 (chain question values from `runner_origin` fields) | L436 (`evaluate_plugin_of_origin`), L437–445 (`evaluate_provenance_chain`) | `provenance_evaluation.py` `evaluate_plugin_of_origin` L297, `evaluate_provenance_chain` L253 | `PluginOrigin` record → §6B provenance chain question values |
| **B5** | ADR-0101 → 0105 | caller-mediated | L447–449 (`original_hash`/`current_hash` recomputed from `runner_entry.payload` via `_canonical_hash` L194–197) | L448–453 (`integrity_event_from_hash_comparison`, `evaluate_integrity`) | `integrity_evaluation.py` `integrity_event_from_hash_comparison` L305, `evaluate_integrity` L221 | Admitted Registration Entry payload → SHA-256 hash comparison |
| **B6** | ADR-0101 → 0105 | caller-mediated | L455–459 (`declaration_as_evidence(subject, manifest_acme.metadata, source_ref=RUNNER)`) + L460–474 evidence map (provenance/integrity records reference real B4/B5 outputs) | L475 (`evaluate_trust(subject, trust_evidence)`) | `trust_evaluation.py` `declaration_as_evidence` L353, `evaluate_trust` L263 | Manifest metadata → §7A identity evidence record; B4/B5 outputs as by-reference evidence |
| **B7** | ADR-0105 → 0104 | caller-mediated | L494–506 (concern map; trust `ConcernResult.reason` embeds `participation_inputs_signature(admission_carrier)` from L479 and `integrity_event[0].status`) | L507 (`admit_candidate(resolution, concerns)`) | `admission_stage.py` `admit_candidate` L134, `ConcernResult` L88, `ADMISSION_CONCERN_ORDER` L72–77 | §11A admission-time carrier's frozen-input signature → recorded trust concern evidence |
| **B8** | ADR-0104 → 0106 | **runtime** | L397 (`realised` CandidateSet) | L525 (`collection_over_candidate_set(realised)`) | `collection_semantics.py` `collection_over_candidate_set` L301 | `CandidateSet` handed directly to the collection constructor |
| **B9** | ADR-0105 → 0106 | **runtime** | L475 (`trust.trust_findings`) | L531–536 (`collection_over_findings("TRUST", trust.trust_findings, ref_of=…)`, `project(trust_collection, "stance")`) | `collection_semantics.py` `collection_over_findings` L362, `project` L632 | Trust findings read through without alteration |

Other intra-stage runtime edges (no bridging needed): requirement/possibility objects flow
`CapabilityMatchingEngine.match` → `matching.candidate_possibilities` (B2 input);
`realise_candidate_set` → `select_candidate(realised, …)` L418 (`selection_stage.py` L196) →
`resolve_candidates(realised, selection)` L419 (`resolution_stage.py` L194) →
`admit_candidate(resolution, concerns)` L507; `resolution.resolved_candidate` → all ADR-0105
subjects (L434, L436–480); `realised`/`trust.trust_findings` → ADR-0106 (B8/B9).

---

## 3. Stage-by-stage trace records (Addendum C fields)

Notation: consumer file = `tests/integration/test_ecoscore_d6_golden_path.py` (flow lines from
`run_golden_path()`, "test" lines from the stage test); provider file = `chorais/execution/<module>.py`.

### GP-S1 — Plugin Substrate (ADR-0101)

- **Test identifier:** `test_gp01_stage1_plugin_substrate_admits_real_registry_objects` (L602–624)
- **ADR scope:** ADR-0101 (golden)
- **Consumer (flow):** L263–297 (manifests), L299 (`parse_plugin_identity`), L300–302 (sink + `admit_plugin` ×2), L304–306 (entry lookup), L435 (origin preservation)
- **Consumer (test):** L606–624
- **Provider:** `plugin_manifest_contract.py` `PluginManifest` L73; `plugin_identity_contract.py` `parse_plugin_identity` L128; `plugin_admission.py` `admit_plugin` L323, `InMemoryPluginRegistrySink` L220, `PluginOrigin` L94, `assert_plugin_origin_preserved` L146, `build_registration_entries` L282
- **Runtime proof:** `parse_plugin_identity("acme.tools@1.2.0")` called → `identity.qualified() == "acme.tools@1.2.0"`; `admit_plugin(manifest_acme, sink)` returned `admitted=True`, `registry_object_addresses == (RUNNER, EMBEDDER)`; `admit_plugin(manifest_helper, sink)` returned `admitted=True`, `(HELPER_NODE,)`; sink holds exactly `{RUNNER, EMBEDDER, HELPER_NODE}`; `runner_entry.version == "1.2.0"` (§6.7 inherited); `runner_origin` = `{distribution: 'dist:acme-tools', namespace: 'plugins', plugin_identity: 'acme.tools@1.2.0', plugin_name: 'acme.tools', plugin_version: '1.2.0'}`; `runner_entry.metadata_extensions[PLUGIN_ORIGIN_METADATA_KEY] == runner_origin.to_metadata_dict()`
- **Transferred artefact:** `PluginIdentity`, 3 admitted Registration Entries, `PluginOrigin`
- **Transfer mechanism:** runtime edge (manifest/sink passed directly into `admit_plugin`); B4/B5 later consume the Entry/Origin (caller-mediated, §2)
- **Expected vs observed:** expected atomic admission of both manifests into the real sink with preserved origin — observed exactly; **PASS**

### GP-S2 — Capability Declared → Matched (ADR-0102)

- **Test identifier:** `test_gp01_stage2_capability_declared_then_matched` (L628–667)
- **ADR scope:** ADR-0102 (golden; NR-5 match, NR-4 attribution)
- **Consumer (flow):** L312–317 (hydration), L321–337 (B1), L343 (`parse_manifest_capability_declarations`), L344 (`assert_no_implicit_capabilities`), L345–348 (requirement), L349 (match)
- **Consumer (test):** L634–667
- **Provider:** `capability_contract.py` `hydrate_capability_declarations` L423, `parse_manifest_capability_declarations` L291, `assert_no_implicit_capabilities` L475, `CAPABILITY_METADATA_KEY`/`MANIFEST_CAPABILITY_DECLARATIONS_KEY`/`MANIFEST_DEPENDENCY_DECLARATIONS_KEY` L101–106; `capability_matching.py` `CapabilityMatchingEngine.match` L201, `MatchingResult` L136, `CandidatePossibility` L109, `satisfaction_from_possibilities` L307
- **Runtime proof:** declarations parsed → `[('tool-invocation', 'acme.tools@1.2.0'), ('text-embedding', 'acme.tools@1.2.0')]` (source-attributed); hydration emitted capability metadata incl. `declared_traits == [{'name': 'local-executor', 'properties': {'execution': 'in-process'}}]`; `match()` returned possibilities `[RUNNER, EMBEDDER]`, all `provided_capability == 'tool-invocation'`, all `plugin_origin == 'acme.tools@1.2.0'`, all carrying `local-executor`; exclusion recorded verbatim: `"plugins.helper.dev.helper-node@0.9.0: provides ['memory-persistence'], does not provide 'tool-invocation'"`; `stage_terminus == 'candidate-production'`; `satisfaction_from_possibilities(...) is True`
- **Transferred artefact:** `MatchingResult` with 2 `CandidatePossibility` objects + exclusion record
- **Transfer mechanism:** runtime edge (requirement + B1 registry-object mappings into `match`); B1 recorded
- **Expected vs observed:** expected NR-5 match of both acme objects, helper excluded with recorded reason — observed exactly; **PASS**

### GP-S3 — Resource Evaluated (ADR-0103)

- **Test identifier:** `test_gp01_stage3_resources_observed_fresh_and_filtered` (L671–689)
- **ADR scope:** ADR-0103 (golden; observed state, freshness, filtering)
- **Consumer (flow):** L358–361 (observed `Resource`s via `_vram_resource` L179–191), L362–365 (`evaluate_freshness`), L366–372 (B2), L373–376 (filter)
- **Consumer (test):** L676–689
- **Provider:** `resource_contract.py` `Resource` L249, `Observation` L213, `evaluate_freshness` L461, `ResourceRequirement` L333, `ResourceFilter.filter` (result shape `FilterResult` L359)
- **Runtime proof:** both resources `ObservationState.OBSERVED`, `observed_value() >= _VRAM_FLOOR` (24 GiB runner / 32 GiB embedder), `observation.source.node == 'node-a'`, `evaluate_freshness(...) == FreshnessStatus.CURRENT` for both (obs time 1000.0, now 1100.0, max age 500.0); `ResourceFilter().filter()` returned `remaining_possibilities == (RUNNER, EMBEDDER)`, `exclusions == ()`, `stage == 'resource-filtering'`; result payload carries no selection/resolution/admission/schedule/scores keys (stage isolation asserted L688–689)
- **Transferred artefact:** `FilterResult` with both matched identities remaining
- **Transfer mechanism:** runtime edge into `filter`; B2 recorded
- **Expected vs observed:** expected both matched possibilities conform under observed, fresh resources — observed exactly; **PASS**

### GP-S4 — Candidate Produced → Selected → Resolved (ADR-0104)

- **Test identifier:** `test_gp01_stage4_candidates_produced_selected_resolved` (L693–717)
- **ADR scope:** ADR-0104 (golden; realisation, selection, resolution terminal outcome)
- **Consumer (flow):** L387–396 (B3), L397–409 (`realise_candidate_set`), L410–417 (`GovernanceAdmissibility` L97, `IntentDirective` L118), L418 (`select_candidate`), L419 (`resolve_candidates`), L420 (`verify_resolution_record`)
- **Consumer (test):** L699–717
- **Provider:** `candidate_set_contract.py` `Candidate` L90, `realise_candidate_set` L184; `selection_stage.py` `select_candidate` L196; `resolution_stage.py` `resolve_candidates` L194, `verify_resolution_record` L442; `resolution_policy_contract.py` `TERMINAL_OUTCOME_CANDIDATE_SELECTED`
- **Runtime proof:** `realise_candidate_set` returned lifecycle `REALISED`, `frozen_ordering == (RUNNER, EMBEDDER)`, producer evidence carried verbatim: `("matching: 2 possibilities; exclusions: (\"plugins.helper.dev.helper-node@0.9.0: provides ['memory-persistence'], does not provide 'tool-invocation'\",)", "resource-filter: remaining ('plugins.acme.tools.acme-runner@1.2.0', 'plugins.acme.tools.acme-embedder@1.2.0'); exclusions: ()")`; `select_candidate` returned `selected_ref == RUNNER`, `selection_layer == SELECTION_LAYER_INTENT`, `fallback_eligible is False`; `resolve_candidates` returned `outcome == 'CANDIDATE_SELECTED'`, `resolved_candidate == RUNNER`, record `frozen_ordering == (RUNNER, EMBEDDER)`, `admissible_set == (RUNNER, EMBEDDER)`, attempts `[('plugins.acme.tools.acme-runner@1.2.0', 'RESOLVED')]`; `verify_resolution_record(record) == ()` (replayable, no violations)
- **Transferred artefact:** `CandidateSet` → `SelectionOutcome` → `ResolutionOutcome` with verifiable record
- **Transfer mechanism:** runtime edges (`realised` → `select_candidate` → `resolve_candidates`); B3 recorded
- **Expected vs observed:** expected intent-ranked selection of `acme-runner` with terminal `CANDIDATE_SELECTED` and a verifiable record — observed exactly; **PASS**

### GP-S4b — Admission (ADR-0104 §10, NR-4; consumes ADR-0105 via B7)

- **Test identifier:** `test_gp01_single_flow_end_to_end` (L841–882, admission assertions L861–870)
- **ADR scope:** ADR-0104 admission stage (golden) + ADR-0105 evidence (B7)
- **Consumer (flow):** L494–506 (B7 concern map), L507 (`admit_candidate`)
- **Provider:** `admission_stage.py` `admit_candidate` L134, `ConcernResult` L88, `ADMISSION_CONCERN_ORDER` L72–77; `trust_evaluation.py` `admission_time_participation` L404, `participation_inputs_signature` L449
- **Runtime proof:** `admit_candidate(resolution, concerns)` returned `admitted is True`, `short_circuited_at is None`, concern results in order `['reachability', 'existence', 'resource_availability', 'trust', 'governance']` (== `ADMISSION_CONCERN_ORDER`); the trust concern reason recorded: `"external trust evidence: admission-time carrier frozen inputs ('FrozenEvaluationInput',); integrity PASS"` — real carrier signature and real integrity status embedded, not invented
- **Transferred artefact:** `AdmissionOutcome` (admitted, no short-circuit)
- **Transfer mechanism:** runtime edge (`resolution` + concerns into `admit_candidate`); B7 recorded
- **Expected vs observed:** expected admission over all five concerns with trust evidence carried by reference — observed exactly; **PASS**

### GP-S5 — Trust Evaluated (ADR-0105)

- **Test identifier:** `test_gp01_stage5_trust_evaluated_over_resolved_selection` (L721–777)
- **ADR scope:** ADR-0105 (golden; §6B provenance, §8A integrity, §7 trust, §11A carriers, consequence, replay)
- **Consumer (flow):** L434 (subject from resolution — runtime edge), L435–445 (B4), L447–453 (B5), L455–475 (B6 + evidence map), L476–477 (`freeze_evaluation_inputs`/`verify_frozen_input_equality`), L478–479 (§11A carriers), L480 (`determine_operational_consequence`), L481–485 (`evaluate_replay_under_current_trust`)
- **Consumer (test):** L726–777
- **Provider:** `provenance_evaluation.py` `evaluate_plugin_of_origin` L297, `evaluate_provenance_chain` L253, `evaluate_replay_under_current_trust` L412, `PROVENANCE_UNKNOWN` L79; `integrity_evaluation.py` `integrity_event_from_hash_comparison` L305, `evaluate_integrity` L221, `INTEGRITY_STATUS_PASS`; `trust_evaluation.py` `evaluate_trust` L263, `declaration_as_evidence` L353, `resolution_time_participation` L380, `admission_time_participation` L404, `assert_participation_surface` L428, `EvidenceRecord` L143, `TrustFinding` L170; `evaluation_records.py` `freeze_evaluation_inputs` L134, `verify_frozen_input_equality` L154, `AUDIT_FLOW_*` constants L42; `governance_consequence.py` `determine_operational_consequence` L177, `OUTCOME_RECORD`
- **Runtime proof:**
  - Provenance: `evaluate_plugin_of_origin(True, runner_origin)` → `known=True`, `value='dist:acme-tools'`; `evaluate_provenance_chain` produced links `[('user_account_role', None, False), ('assembly', None, False), ('scena', None, False), ('registry_object', RUNNER, True), ('plugin_distribution', 'dist:acme-tools', True), ('plugin_version', '1.2.0', True), ('namespace', 'plugins', True)]`, unknown links carrying `PROVENANCE_UNKNOWN` represented value; audit flow `provenance_evaluation`.
  - Integrity: `integrity_event_from_hash_comparison` returned finding `(RUNNER, PASS)` and event with `original_hash == current_hash == e7b451a5653a0251…` (== SHA-256 of the real admitted `runner_entry.payload`, recomputed at L447/L449); `evaluate_integrity` audit flow `integrity_evaluation` (the evaluator itself never computes hashes — it passes only because real hash comparison evidence is supplied, §8A).
  - Trust: `evaluate_trust` over three supplied evidence classes → 5 findings (one per §7.2 class): identity `UNKNOWN`, provenance `UNKNOWN`, observation `NO_FINDING` (absent), federation `NO_FINDING` (absent), integrity `UNKNOWN`; subjects all `RUNNER`; confidence LOW ×5; audit flow `trust_participation`. No POSITIVE finding is synthesised — absent evidence stays absent (NR-6). Correct platform behaviour, not a defect.
  - Frozen inputs (§18B): `freeze_evaluation_inputs(trust.trust_findings)` → `input_hash = 3906b95a5180b833…`; `verify_frozen_input_equality(frozen_inputs, trust.trust_findings) is True`; re-freeze digest equality asserted at L762–764.
  - Carriers (§11A): resolution carrier `surface == 'resolution'`, admission carrier `surface == 'admission'`; `assert_participation_surface` passed both (surfaces not collapsed); admission carrier `frozen_inputs` carries the real `FrozenEvaluationInput` with `input_hash 3906b95a5180b833…`.
  - Consequence: `determine_operational_consequence(None, trust.trust_findings)` → `outcome == RECORD`, `execution_affected is False` (no negative findings + no decision → record only; correct platform behaviour).
  - Replay eligibility: `evaluate_replay_under_current_trust(...) → replayable is True`.
- **Transferred artefact:** provenance chain, integrity event, `TrustEvaluationResult`, `FrozenEvaluationInput`, §11A carriers, governance consequence, replay eligibility
- **Transfer mechanism:** runtime edges (subject from resolution); B4/B5/B6 recorded
- **Replay evidence (ADR-0105):** frozen-input digest `3906b95a5180b833…` verified equal by `verify_frozen_input_equality` (L477, L761) and identical across an independent re-freeze (L762–764) and across two independent flow executions (`test_gp01_deterministic_double_run` L897). Integrity original/current hash equality asserted at L751–752. **PASS**

### GP-S6 — Query Executed → Result Produced (ADR-0106)

- **Test identifier:** `test_gp01_stage6_query_executed_result_produced_and_replayed` (L781–837)
- **ADR scope:** ADR-0106 (golden; §6 surface, §8.4 traversal, §13 semantics, §record/replay)
- **Consumer (flow):** L518–523 (`QuerySurface` + `assert_query_surface_is_expression_only`), L525 (B8), L526–530 (traversals, aggregate, project), L531–536 (B9), L538–543 (`record_query_evaluation` + `replay_query_evaluation`), L545 (`membership_signature`)
- **Consumer (test):** L788–837
- **Provider:** `query_surface_contract.py` `QuerySurface` L181, `assert_query_surface_is_expression_only` (§6); `collection_semantics.py` `collection_over_candidate_set` L301, `collection_over_findings` L362, `collection_result_semantics` L399, `classify_resolution_outcome` L418, `traverse_unordered` L472 (All()-class), `traverse_ordered` L491 (AllInOrder()-class), `membership_signature` L549, `aggregate` L588, `project` L632, `record_query_evaluation` L744, `replay_query_evaluation` L798, `MemberView` L212, `Collection` L249, `RUNTIME_ORDERING_POLICY_NAME` L147
- **Runtime proof:**
  - Surface: `exposes == (('CANDIDATE', 'ADR-0104'),)`; `describe()['exposes'] == 'CANDIDATE:ADR-0104'` with ownership note preserved; expression-only assert passed.
  - Collection (B8): members `[RUNNER, EMBEDDER]` in frozen order, all family `CANDIDATE`; `MemberView.member.reference` confirms real `Candidate` objects carried by reference; `collection_result_semantics(collection) == 'COLLECTION_RESULT'`.
  - All()-class: `TraversalModel.UNORDERED`, `ordering_guaranteed is False`, visit set `{RUNNER, EMBEDDER}`. AllInOrder()-class: `TraversalModel.ORDERED`, `ordering_guaranteed is True`, visit order `('plugins.acme.tools.acme-embedder@1.2.0', 'plugins.acme.tools.acme-runner@1.2.0')` (stable-identity sort), repeat traversal identical (L810), note includes "not frozen results".
  - Aggregation `count == 2` without membership change; projection length 2.
  - B9 read-through: `trust_projection == ('UNKNOWN', 'UNKNOWN', 'NO_FINDING', 'NO_FINDING', 'UNKNOWN')` == tuple of real finding stances.
  - Result produced: `record_query_evaluation` returned record with `expression == "golden-path: all resolved candidates for tool-invocation"`, `result_semantics == 'COLLECTION_RESULT'`, `resolution_outcome == SUCCESSFUL_RESOLUTION`, `ordering_policy_name == 'runtime-stable-identity'`, `frozen_input` a real `FrozenEvaluationInput`.
  - Replay: `replay_query_evaluation(query_record, collection)` returned a NEW record (`query_replay is not query_record`) with `evaluation_digest == 9a528f8cf15c24df… == query_record.evaluation_digest`, `query_replay_matches is True`.
  - No mutation: `classify_resolution_outcome(2) is SUCCESSFUL_RESOLUTION`; `membership_signature_after == 9ca36c1136be563e…` == signature of a fresh collection over the same realised set (L835–837).
- **Transferred artefact:** `Collection`, traversal results, aggregation, projections, query record + replay record
- **Transfer mechanism:** runtime edges (B8, B9)
- **Replay evidence (ADR-0106):** record digest `9a528f8cf15c24df…` == replay digest (L831), replay-matches flag True (L829), digest stable across two independent flow executions (`test_gp01_deterministic_double_run` L896). **PASS**

### GP-FLOW — Single ordered flow (GP-01 canonical)

- **Test identifier:** `test_gp01_single_flow_end_to_end` (L841–882)
- **ADR scope:** all six ADRs, in GP-01 order: Declared → Matched → Resource Evaluated → Candidate Produced → Selected → Resolved → Trust Evaluated → Admitted → Query Executed → Result Produced
- **Runtime proof:** ordered chain asserted L849–877 — declared[0] `tool-invocation`; matched `[RUNNER, EMBEDDER]`; evaluated == matched; produced == evaluated; frozen ordering == produced; `selected_ref == RUNNER`; `resolved_candidate == selected_ref`; `trust.subject == resolved_candidate`; `admission.admitted is True`, no short-circuit, five concerns in `ADMISSION_CONCERN_ORDER`, trust reason carries real external evidence + `PASS`; collection members == frozen ordering; `query_replay_matches is True`, record outcome `SUCCESSFUL_RESOLUTION`; anti-synthesis checks L880–882 (`realised.candidates == candidates` real platform output, `frozen_verified is True`).
- **Result:** **PASS**

### GP-DET — Whole-flow determinism

- **Test identifier:** `test_gp01_deterministic_double_run` (L886–899)
- **Runtime proof:** two independent `run_golden_path()` executions produced equal `selection`, equal `resolution`, equal admission outcome, equal ordered visit order, equal query record evaluation digest, equal frozen-input hash, equal integrity original hash, equal membership signature (L892–899).
- **Result:** **PASS**

---

## 4. Full pytest -v execution trace

```
======================================= test session starts ========================================
platform darwin -- Python 3.12.13, pytest-9.1.1, pluggy-1.6.0 -- /Users/calum.shaw-mackay/dev/chorais/.venv/bin/python
cachedir: .pytest_cache
rootdir: /Users/calum.shaw-mackay/dev/chorais
configfile: pyproject.toml
plugins: asyncio-1.4.0, anyio-4.15.1
asyncio: mode=Mode.STRICT, debug=False, asyncio_default_fixture_loop_scope=None, asyncio_default_test_loop_scope=function
collected 8 items

tests/integration/test_ecoscore_d6_golden_path.py::test_gp01_stage1_plugin_substrate_admits_real_registry_objects PASSED [ 12%]
tests/integration/test_ecoscore_d6_golden_path.py::test_gp01_stage2_capability_declared_then_matched PASSED [ 25%]
tests/integration/test_ecoscore_d6_golden_path.py::test_gp01_stage3_resources_observed_fresh_and_filtered PASSED [ 37%]
tests/integration/test_ecoscore_d6_golden_path.py::test_gp01_stage4_candidates_produced_selected_resolved PASSED [ 50%]
tests/integration/test_ecoscore_d6_golden_path.py::test_gp01_stage5_trust_evaluated_over_resolved_selection PASSED [ 62%]
tests/integration/test_ecoscore_d6_golden_path.py::test_gp01_stage6_query_executed_result_produced_and_replayed PASSED [ 75%]
tests/integration/test_ecoscore_d6_golden_path.py::test_gp01_single_flow_end_to_end PASSED [ 87%]
tests/integration/test_ecoscore_d6_golden_path.py::test_gp01_deterministic_double_run PASSED [100%]

======================================== 8 passed in 0.07s =========================================
```

Ruff: `uvx ruff check tests/integration/test_ecoscore_d6_golden_path.py` → `All checks passed!`

---

## 5. Execution-trace narrative (which lines ran, in order)

Each of the 8 tests calls `run_golden_path()` (L257), so the canonical flow below runs 8 times
per suite run; every run is independent and deterministic (GP-DET).

1. **L263–297** — two real `PluginManifest` objects constructed (`plugin_manifest_contract.py` L73).
2. **L299** — `parse_plugin_identity("acme.tools@1.2.0")` (`plugin_identity_contract.py` L128).
3. **L300–302** — real `InMemoryPluginRegistrySink()` created; `admit_plugin` called twice
   (`plugin_admission.py` L323) → both admitted; three Registration Entries materialise in the sink.
4. **L304–306, L318–320** — `acme-runner` and `helper-node` entries retrieved from `sink.objects()`.
5. **L312–337 (B1)** — real `hydrate_capability_declarations` output (L423) per manifest assembled
   with admitted identities into `registry_objects` metadata mappings.
6. **L343–344** — `parse_manifest_capability_declarations` (L291) + `assert_no_implicit_capabilities` (L475).
7. **L345–349** — `CapabilityRequirement` built; `CapabilityMatchingEngine().match()` (L201) →
   2 possibilities, helper excluded with reason; `stage_terminus = candidate-production`.
8. **L358–365** — observed `Resource`s built (`resource_contract.py` L249/L213); `evaluate_freshness` (L461) → `CURRENT` ×2.
9. **L366–376 (B2)** — matched identities paired with resources; `ResourceFilter().filter()` →
   both remain, no exclusions, `stage = resource-filtering`.
10. **L387–396 (B3)** — surviving possibilities mapped to `Candidate`s (`candidate_set_contract.py` L90).
11. **L397–409** — `realise_candidate_set` (L184) → `REALISED`, frozen ordering `(RUNNER, EMBEDDER)`,
    producer evidence carried verbatim.
12. **L410–417** — `GovernanceAdmissibility` (L97) over the whole frozen set; expressed-intent
    `IntentDirective` (L118) ranking `(RUNNER, EMBEDDER)`.
13. **L418–420** — `select_candidate` (L196) → RUNNER via intent layer; `resolve_candidates` (L194) →
    `CANDIDATE_SELECTED`, resolved RUNNER, attempts `[(RUNNER, RESOLVED)]`;
    `verify_resolution_record` (L442) → no violations.
14. **L434–445 (B4)** — subject taken from resolution; `assert_plugin_origin_preserved` (L146) recovers
    the real `PluginOrigin` from entry metadata; `evaluate_plugin_of_origin` (L297) and
    `evaluate_provenance_chain` (L253) → 4 known links from origin, 3 unknown with `PROVENANCE_UNKNOWN`.
15. **L447–453 (B5)** — SHA-256 over the real `runner_entry.payload` (twice, `_canonical_hash` L194–197);
    `integrity_event_from_hash_comparison` (L305) → PASS event, hashes equal
    (`e7b451a5653a0251…`); `evaluate_integrity` (L221) → audit record, flow `integrity_evaluation`.
16. **L455–475 (B6)** — `declaration_as_evidence` (L353) from real manifest metadata; evidence map
    completed with by-reference provenance/integrity records pointing at the real B4/B5 outputs;
    `evaluate_trust` (L263) → 5 findings (UNKNOWN/UNKNOWN/NO_FINDING/NO_FINDING/UNKNOWN), LOW confidence.
17. **L476–485** — `freeze_evaluation_inputs` (L134) → `input_hash 3906b95a5180b833…`;
    `verify_frozen_input_equality` (L154) → True; §11A carriers built
    (`resolution_time_participation` L380, `admission_time_participation` L404);
    `determine_operational_consequence` (L177) → `RECORD`, `execution_affected False`;
    `evaluate_replay_under_current_trust` (L412) → replayable.
18. **L494–507 (B7)** — five `ConcernResult`s; trust concern carries the carrier's frozen-input
    signature (`participation_inputs_signature` L449) and the real integrity status;
    `admit_candidate` (`admission_stage.py` L134) → admitted, no short-circuit.
19. **L518–523** — `QuerySurface` (`query_surface_contract.py` L181) exposing `CANDIDATE:ADR-0104`;
    expression-only assert passed.
20. **L525–530 (B8)** — `collection_over_candidate_set(realised)` (`collection_semantics.py` L301);
    `traverse_unordered` (L472, All()-class) and `traverse_ordered` ×2 (L491, AllInOrder()-class);
    `aggregate` (L588) count 2; `project` (L632) 2 bases.
21. **L531–536 (B9)** — `collection_over_findings("TRUST", …)` (L362) reads the real trust findings;
    `project(trust_collection, "stance")` mirrors the finding stances unaltered.
22. **L538–545** — `record_query_evaluation` (L744) → record with frozen consumed inputs, digest
    `9a528f8cf15c24df…`; `replay_query_evaluation` (L798) → NEW record, equal digest, matches;
    `membership_signature` (L549) → `9ca36c1136be563e…`, unchanged by any evaluation path.
23. **L547–592** — `GoldenPath` artefact bundle returned.
24. **Stage tests L602–899** assert the above per stage; the ordered-flow test (L841) re-asserts the
    chain as connected artefacts; the determinism test (L886) re-runs the flow twice and compares
    digests. All 8 passed.

---

## 6. Defects found

**None.** No platform defect blocked the golden path; no production code was modified. Two
behaviours verified as correct-by-design (not defects): (a) `evaluate_trust` never emits POSITIVE
stances for consumed evidence classes in this composition — stances are UNKNOWN/NO_FINDING per
NR-6/OQ-1, and governance consequence with a `None` decision records without affecting execution;
(b) `evaluate_integrity` never computes hashes itself and only reaches PASS via the caller-supplied
§8A hash-comparison evidence — which the golden path supplies from the real admitted payload (B5).

---

## 7. Gate evaluation — D6-GP

Gate condition: PASS only when all six ADRs participate through a single executable flow that
starts, executes and completes without mocks/synthetic injection/manual stage substitution, with
every manual bridge recorded explicitly.

- All six ADRs participate: ADR-0101 (GP-S1), 0102 (GP-S2), 0103 (GP-S3), 0104 (GP-S4 + GP-S4b),
  0105 (GP-S5), 0106 (GP-S6) — all through `run_golden_path()`, one executable flow, 8/8 tests green.
- No mocks/monkeypatching/synthetic success injection/bypasses/manual stage substitution (§1).
- Every manual bridge recorded explicitly: B1–B7 caller-mediated (§2, both-side file+lines);
  B8–B9 runtime edges (no mediation required).
- Replay evidence recorded for ADR-0105 (frozen-input digest verify-equality) and ADR-0106
  (record + replay digest equality), including cross-run determinism (GP-DET).

GATE: PASS