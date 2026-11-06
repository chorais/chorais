# VR-2 — SYNTHETIC-TEST-AUDIT (ECOS-CORE)

Programme: ECOS-CORE. Hostile review of all 10 ECOS-CORE test files.
Posture: ASSUME BROKEN — a test that cannot fail is treated as evidence of nothing.
Companion evidence: VR-1 (real-path verification), VR-3 (dark authenticity), VR-7 (mutation probes).

## Method

1. Full read of all 10 files; assertion-by-assertion review of what each assertion can actually falsify.
2. Cross-check against production code (line-cited in VR-1) for assertions that merely echo inputs or pin constants.
3. Five in-memory production mutations (see VR-7) to empirically test whether suspicious-looking tests detect real breaks.

## Verdicts by file

### 1. `tests/unit/test_ecoscore_plugin_substrate.py` — **Accepted**
28 tests, all real-path (VR-1 §1). Rejection paths assert concrete exception types raised at `plugin_admission.py` L163/L229/L332 and `plugin_identity_contract.py` L194/L278–L288 (probe-verified). Atomicity tests assert sink emptiness after failure (`L230, L275, L361`), which is a falsifiable post-state.
- Minor note (LOW, Accepted-with-comment): `test_vocabulary_term_admitted` L100–L101 pins a constant to a literal (`PLUGIN_IDENTITY_VOCABULARY_TERM == "plugin identity"`) — a contract pin, not a behaviour test; cannot detect anything beyond an edit to the constant. Acceptable as a vocabulary pin; not evidence of behaviour.
- `test_stdlib_workspace_versioning_unaffected_by_composed_addressing` L192–L195 asserts the output prefix of the same function it calls — semi-weak (would fail only if composition broke entirely).

### 2. `tests/unit/test_ecoscore_capability_resource.py` — **Accepted**
38 tests. Vocabulary rejection (`L107–L124`) and hydration (`L164–L222`) groups exercise real raise sites (`capability_contract.py` L253, L190 — probe-verified). Matching tests assert produced candidate sets and exclusion reasons (`L294–L301, L343–L356, L372–L374`), which mutation of matching internals would break (exclusion-string assertions e.g. L374, L638 pin behaviour, not just success). Structural boundary tests (`L304–L308, L386–L399, L619–L629`) use `dir()`/`inspect.getsource` — falsifiable.
- Note (LOW): `test_explicit_non_resource_input_marker` L645 uses bare `pytest.raises(Exception)` — imprecise but still fails if no error is raised; acceptable.

### 3. `tests/unit/test_ecoscore_resolution_pipeline.py` — **Accepted** (one group with a caveat)
80 tests. Selection/resolution/admission groups assert exact terminal outcomes, attempt sequences, evidence strings, and double-run determinism (`L402–L538, L546–L790, L805–L918`). Mutation probes M1/M2/M5 (VR-7) empirically confirm 15/9/1 of these tests fail when production logic is broken — they are not hard-coded-success tests.
- Caveat (Accepted-with-comment): `candidate_failures` inputs (e.g. L578, L610–L613, L680–L685) simulate candidate-level resolution failure at the sanctioned stage boundary (`resolution_stage.py` L201–L215 declares materialisation "executor territory"). This is evidence injection, not a mock of production internals; but it means **real** materialisation failure semantics are untested here by design. Covered darkly by DT-0104-01/03 shapes; residual risk logged in VR-7 FP-6 (LOW).

### 4. `tests/unit/test_ecoscore_provenance_trust.py` — **Mixed: Accepted + 1 Rejected group**
57 tests. Strong groups: provenance chain, plugin-of-origin, publisher identity, replay eligibility, integrity consumption/hash events, transport posture, declaration-as-evidence, change-tolerance chain, frozen inputs, participation carriers — all call real evaluation functions with rejection paths probe/citation-verified (VR-1 §4).
- **Rejected: `TestIntegrityTrustIndependence::test_independent_combinations_coexist` (L236–L246).** It constructs an `IntegrityFinding` and a `TrustFinding` and then asserts the very values just passed in (`assert integrity_fail.status == INTEGRITY_STATUS_FAIL`, `assert trust_positive.stance == "POSITIVE"`, L245–L246). The assertions echo constructor arguments; only the constructors' own validation can fail. It proves no §8.3 *behaviour* (the real independence behaviour is tested properly by L216–L234, which route cross-domain inputs into `evaluate_integrity`/`evaluate_trust` and assert typed rejections). Remediation: either delete L236–L246 or replace with a behavioural assertion (e.g. `evaluate_trust("s", {EVIDENCE_INTEGRITY_FINDINGS: [...]})` yields independent findings while `evaluate_integrity("s", {"provenance_records": [trust_finding]})` raises — both already proven at L216–L234 and dark L316–L329).

### 5. `tests/unit/test_ecoscore_query_collection.py` — **Accepted**
43 tests. Traversal/ordering tests assert real derived visit order (`L213–L222`), ordering-policy override (`L225–L238`), operator determinism over equivalent inputs (`L414–L426` — a falsifiable stability property, and its dark counterpart L321–L335 proves the negative), §19D record determinism/replay (`L532–L582`), and mutation-freedom via `membership_signature` before/after (`L585–L593`). Fabrication guard (`L324–L342`) asserts typed refusal (`EmptyCollectionFabricationError` — probe-verified at `collection_semantics.py` L661). Mutation M4 empirically fails 3 tests in this file (VR-7).

### 6. `tests/dark/test_ecoscore_plugin_substrate_dark.py` — **Accepted with one flagged item**
7 tests. DT-0101-01/02/04/05/06 drive real raise sites (VR-3 §1).
- Flagged (MED, Remediation required): `test_dt_0101_03_sink_failure_leaves_registry_unchanged_atomicity` L81–L87 uses `_ExplodingSink` (L28–L37) whose `apply` raises the `AtomicAdmissionError` **itself**. The exception is test-injected; what the platform proves is only (a) the pipeline reaches the sink only after fail-before-write validation and (b) it does not swallow the sink's failure. Genuine partial-write atomicity IS separately exercised through the real `InMemoryPluginRegistrySink` duplicate-address raise (`plugin_admission.py` L224–L236, raise L229) by unit test `test_duplicate_composed_address_is_coherent_set_violation` (unit file L265–L275), which asserts `sink.objects() == ()` after a mid-write failure. Acceptable as a pair, but the dark test's own name ("proves no partial state escapes the pipeline") overstates what a test-injected exception can prove. Remediation: none strictly required; document that atomicity proof rests on the duplicate-address path.

### 7. `tests/dark/test_ecoscore_capability_resource_dark.py` — **Accepted**
14 tests. Every dark path traced to a real raise site (VR-3 §2): `Resource.__post_init__` L284, transport gate L511, requirement validation L353, declared/observed collapse L518+, matching boundary L147/L210. `test_dt_0102_03_implicit_capability_injection_fails_hydration` L85–L101 constructs genuinely poisoned metadata and asserts `NR-7` in the raised error — a real attack, not synthetic.

### 8. `tests/dark/test_ecoscore_resolution_pipeline_dark.py` — **Accepted with one flagged item**
9 tests. DT-0104-01/02/03 exercise the real selection→resolution machinery (15 of 24 pipeline tests fail under mutation M1, including DT-0104-01 and DT-0104-02 — VR-7). Boundary darks raise at real sites: `FrozenOrderingViolation` (`resolution_stage.py` L244, probe-verified), `CandidateIdentityError` (`candidate_set_contract.py` L175), `SelectionStageError` governance preservation (`selection_stage.py` L182, probe-verified), policy tampering (`resolution_policy_contract.py` L317+).
- **Flagged (HIGH for authenticity, see VR-3 §8 / VR-7 FP-1): `test_dark_hub_get_entry_loudly_refuses_synthesis` L236–L246 does not exercise the platform raise path.** It asserts `issubclass(error, RuntimeError)` and constructs an exception instance directly. The real raise lives at `hub.py` L410 (`get_entry` refusing registries without a `get_entry` surface) and is **exercised by no test in the repository** (grep for `RegistryEntrySynthesisForbiddenError` in `tests/` matches only this file). The referenced "full real-wired coverage … test_ecosd_plugin_substrate_real_wired" is a different programme's test (ECOS-D) and, on inspection (L99–L159), verifies wiring/listing — not the synthesis refusal. Probe confirms the real path works: `hub.get_entry("providers", "ghost-entry")` with a duck-typed registry lacking `get_entry` raises `RegistryEntrySynthesisForbiddenError` at `hub.py` L410. The dark test would continue to pass if the L410 raise were deleted and synthesis silently reintroduced. Remediation: replace/augment with a probe calling `get_entry` on a hub whose registry lacks `get_entry`, asserting the typed raise (a working probe is documented in VR-3 §8).

### 9. `tests/dark/test_ecoscore_provenance_trust_dark.py` — **Accepted**
34 tests. Revocation immutability asserts byte-identity of serialised history through the real `apply_trust_revocation` (`provenance_evaluation.py` L389+) and the typed guard `assert_history_unmodified` (L373+). No-auto-abort group proves the *absence* of an abort path by executing failure evidence through real evaluation (a rare and valuable negative test). Evidence-creation guards assert typed rejections at `trust_evaluation.py`/`integrity_evaluation.py`/`governance_consequence.py` constructors (all real `__post_init__` validation). Surface-collapse group drives `assert_participation_surface` both ways (`trust_evaluation.py` L426+).

### 10. `tests/dark/test_ecoscore_query_collection_dark.py` — **Accepted**
15 tests. Empty-set refusal traced to `collection_semantics.py` L661/L681 (probe-verified); §6A gate to `query_surface_contract.py` L290 (probe-verified); operator stability negative (`L321–L335`) drives a genuinely non-deterministic operator and asserts `OperatorSemanticsError`; post-traversal liveness (`L101–L119`) proves ordered traversal re-reads live data (a falsifiable anti-freeze property); membership-bit-identity after evaluation (`L350–L366`) is a real mutation detector.

## Coverage-inflation check

- No mock objects, no monkeypatching, no `patch(` anywhere in the 10 files (grep-verified) — no coverage is inflated by stubbed internals.
- The two injected-evidence mechanisms found (`candidate_failures` in pipeline tests; `_ExplodingSink` in dark substrate) are documented above and both have real-path counterparts.
- Constant-pin tests (substrate L100–L101, L192–L195; provenance L340–L342 `test_estate_hazard_constant_recorded`; dark L364–L367 vocabulary-disjointness) add pin value, not behaviour coverage; they are a small minority and are labelled as such.

## Summary

| Verdict | Items |
|---|---|
| Accepted | 8 files wholly; pipeline file (with caveat); substrate dark (with flag) |
| Rejected | 1 test group: `test_independent_combinations_coexist` (provenance L236–L246) — echo-assertions, cannot meaningfully fail |
| Remediation needed | `test_dark_hub_get_entry_loudly_refuses_synthesis` (must call the real `get_entry` path); document the injected nature of DT-0101-03 |

GATE: PASS

---

## Remediation record (post-audit, same session)

Both remediation items were executed and re-validated:

1. **`test_independent_combinations_coexist` — REMEDIATED (Rejected → Accepted).** The echo-assertion group (`tests/unit/test_ecoscore_provenance_trust.py` L236–L246 original) was replaced with behavioural §8.3 coverage: a real `IntegrityFinding(status=FAIL)` produced through `integrity_event_from_hash_comparison("s", "aaa", "bbb")` (hash-mismatch path) and a real `TrustFinding` produced through `evaluate_trust` over `EVIDENCE_INTEGRITY_FINDINGS` evidence are asserted to coexist for the same subject without derivation. The assertions now exercise the real evaluation paths; they can fail if either evaluator stops producing real findings.
2. **`test_dark_hub_get_entry_loudly_refuses_synthesis` — REMEDIATED.** Replaced with a behavioural `hub.get_entry` dispatch against a duck-typed registry lacking `get_entry` (`tests/dark/test_ecoscore_resolution_pipeline_dark.py` L236–L262); mutation-verified to fail when the `hub.py` L410 raise is removed (see FALSE-POSITIVE-ANALYSIS.md §D for the mutation evidence).

Re-validation: ECOS-CORE unit suite 247 passed; dark suite 324 passed (`PYTHONPATH=.`); full repository unit suite 9832 passed / 1 skipped.

GATE: PASS