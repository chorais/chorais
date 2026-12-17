# EMRI-IMPLEMENTATION-EVIDENCE-01

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-DETERMINATION-01`
(recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-DETERMINATION-01.md`)

**Executor:** Zed · **Authority:** figurativelycthulhu · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01 · **Work unit:** EMR-I, Accepted-Output Journal Write-Side · **Date:** 2026-12-16 · **HEAD:** `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged; no commits made)

**Classification:** Bounded behavioural implementation under the narrow §5.2 certified-surface exception. EMR-I completion and acceptance remain AUTHORITY-RESERVED (determination D-14). EMR-II (read-side replay) NOT commenced. ADR-0162 recovery NOT implemented.

**Predecessor evidence:** `EMJ-OPENING-EVIDENCE-01.md` (EMR-O01..O10, ACCEPTED).

---

## EMRI-D1: Opening and Pre-Edit Verification

All ten opening gates were previously evidenced and ACCEPTED (`EMJ-OPENING-EVIDENCE-01.md`). Pre-edit controls reconfirmed before the first behavioural edit:

| Control | Result |
|---|---|
| Determination instrument formally recorded verbatim in programme history | PASS (verified present at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-DETERMINATION-01.md`) |
| Repository HEAD | `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged throughout; no commits performed) |
| Working-tree attribution | All pre-existing modifications attributed to the accepted WS5-A/B/C implementation estate; no unrelated tree changes made |
| XM8 manifest verified | `d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`, membership **398** (re-verified post-implementation) |
| Pre-edit `stage_executor.py` digest | Matched the manifest pin `64f047e6…` exactly (per EMR-O04); drift ledgered on edit as row EMRI-1 |
| New module did not already exist | PASS — `chorais/runtime/accepted_output_journal.py` absent before this work unit |
| No intervening certified-surface modification | PASS |
| Journal identity and duplicate-record contracts established | PASS — before integration (see D2/D3) |
| Interim XM8 drift ledger established | PASS — `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-EMR-I-JOURNAL-01.md` (established before protected-file modification, per §16) |
| Thirteen standing pauses | IN FORCE throughout; none contravened |

## EMRI-D2: S-1 Journal Storage Contract

`chorais/runtime/accepted_output_journal.py` implements exactly the adopted S-1 contract:

- **Execution scoping (§3.1).** One `AcceptedOutputJournal` instance belongs to exactly one execution identity. Journals live in a module-level registry keyed `(execution_id, owner-instance)`. `record()` enforces an **execution-scope guard**: a record whose `execution_id` does not match the journal's scope raises `ValueError` — a journal is never silently shared between unrelated executions (see D3 deviation note for the registry key).
- **Lifetime (§3.1).** Created on first record for an execution; process-lifetime in-memory storage until explicit `release_execution(execution_id)`, which drops the journal entries and their strong owner references for that execution identity. No implicit sharing, no timer-based expiry, no silent cross-execution reuse.
- **Duplicate contract (§3.2, explicitly specified before implementation).** An identical record — same identity tuple AND same `output_digest` — is an idempotent no-op returning the existing record. A conflicting record — same identity tuple, different digest — raises `JournalConflictError`. No silent overwrite exists in any code path (EMJ-S03/S04).
- **Mutable-value protection (§3.3).** The accepted value is deep-copied on store (via `dataclasses.replace` on the frozen slots record) and deep-copied again on retrieval (`_isolated`); a downstream caller cannot mutate the authoritative recorded value through any returned reference (EMJ-S05).
- **Integrity (§10).** `record()` verifies the recorded digest against the value before storage; `verify_integrity()` recomputes the canonical-JSON SHA-256 digest of the stored value (EMJ-W09/S06). Digest convention: `json.dumps(sort_keys=True, separators=(",",":"), ensure_ascii=False)`.
- **Concurrency.** All mutating/reading operations are lock-guarded: Level-I parallel persona participants record concurrently through the same dispatch boundary (WS5-B); concurrent identical-duplicate recording is race-free (dedicated test `test_concurrent_participants_record_race_free`).
- **Not a persistence backend.** No file, database, socket or durable side effect of any kind (EMJ-S08). S-2 durable file-backed storage remains RESERVED, separately commissionable (determination §4). S-3 provider conversation memory remains REJECTED as the journal substrate (determination §4); the journal has no dependency on `chorais/memory/` (EMJ-S09).
- **Not a checkpoint or recovery facility.** No recovery, rehydration or checkpoint semantics exist (determination §5.2; ADR-0162 recovery boundary preserved).

## EMRI-D3: Journal Identity and Record Specification

Record fields (determination §9 field groups), as implemented in `AcceptedOutputRecord`:

| Group | Fields |
|---|---|
| Identity (lookup) | `execution_id`, `stage_id`, `invocation_index`, `persona_name`, `persona_version`, `input_hash`, `schema_identity` |
| Integrity | `output_digest` (canonical-JSON SHA-256 of the value), `materialisation` (`opaque_text` / `structured`) |
| Provenance | `provider`, `model`, `governance`, `governance_schema_version`, `acceptance` |
| Value | `value` — the accepted typed value; opaque-text records carry the raw output string, structured records carry the parsed document (`materialised["content"]`) with types preserved |

Lookup key = the full identity tuple; `schema_identity` is `None` for opaque-text outputs and the digest of the normalised schema plan (rules + type tokens) for structured outputs, so a future EMR-II consumer can detect schema incompatibility explicitly. `input_hash` reuses the existing `chorais/natos/execution_identity.compute_input_hash` machinery unchanged (no new frozen identity model; determination §9/§6).

### RECORDED DEVIATION — registry scope anchor (returned for Authority review under D-14)

The determination §3.1 requires the journal to be scoped to one execution identity. The implementation keeps `execution_id` as the logical scope (scope guard in `record()`; `release_execution` drops by `execution_id`) but the module-level registry is keyed by the **two-part anchor `(execution_id, id(executor-instance))` with a strong reference to the owner instance**. Rationale, recorded for Authority adjudication:

1. The canonical execution identity is DETERMINISTICALLY derived: `context.trace_id` = `trace:{scena_id}` (`chord/bootstrap/run_chord.py` :541; the accepted P-D7 precedent at `stage_executor.py` :1202). Keying the facility by `trace_id`/`execution_id` alone silently conflates two executions of the same authored scena within one process — precisely the cross-execution collision the determination §9 prohibits. Keying by execution_id alone broke eight existing tests before the anchor was corrected.
2. `RuntimeState` cannot serve as the anchor: it is a slotted runtime class (unhashable, no weakref support), and the EMR-O04 finding established that all 55 `chorais/runtime/` modules are XM8-pinned, so adding a `RuntimeState` field was not authorised.
3. The plan digest cannot serve as the anchor: provider identities live in the execution context, not the plan.
4. The canonical runtime constructs exactly one stage executor per execution (`run_chord.py` :833), and each fork's parallel participants share that executor, so `(execution_id, executor-instance)` disambiguates execution instances exactly. The registry holds the owner STRONGLY, so `id(owner)` cannot be reused by an unrelated object while registered and no scope can alias a different execution.
5. Where a host reuses one executor across executions, the duplicate/conflict contract still holds within the shared scope and conflicting accepted outputs fail explicitly (fail-explicit, never silent).

Impact: none on lookup determinism within one execution; the deviation affects only how journal instances are keyed when the same deterministic execution identity recurs in-process. Returned for Authority determination as part of EMR-I acceptance.

### Additional recorded notes

- Digest conventions differ by design: `compute_input_hash` (input identity) and the journal's `_digest` (value integrity) both use canonical JSON but are distinct fields computed over distinct payloads; no conflation.
- W06 model attribution qualification: on the canonical authored path, `model` is recorded as `None` when no model identity is available — the persona-carriage `model_id` is the only accepted model source in the current conformance estate, and no accepted fixture declares one (providers-block `model:` keys do not feed provenance; see R-30's family for provider-identity representation). The E2E evidence asserts `model is None` when absent; a component-level test covers the model-set case. This limitation is preserved exactly, per determination §12.

## EMRI-D4: Certified-Surface Implementation Record

Exactly the two §5.2-authorised surfaces were behaviourally modified. All other surfaces untouched.

### Surface 1 — `chorais/runtime/stage_executor.py` (PINNED; ledger row EMRI-1)

Additive journal-write integration, restricted to the existing persona acceptance pathway, inside `_execute_persona_stage` (def at :598):

| Locator | Change |
|---|---|
| :32 | Additive import of `accepted_output_journal` symbols (`AcceptedOutputJournal`, `AcceptedOutputRecord`, `build_accepted_output_record`, `journal_for_execution`) |
| ~:894–:905 | Additive journal-write call for **opaque-text** acceptance: `self._emr_journal_accepted_output(...)` with `materialisation="opaque_text"` and the raw output string as value. Placed at the single point where a non-error materialisation result is in scope together with every required identity field — the instrument's candidate acceptance regions (`_execute_persona_stage` :869; `_ws5a_materialise_persona_result` :1112/:1260–1266) converge here, so one additive write site covers all acceptance regions without a second helper |
| ~:945–:960 | Additive journal-write call for **structured** acceptance: `materialisation="structured"` with `value=materialised["content"]` (the parsed typed document), downstream of WS5-A materialisation classification |
| :961 | New private helper `_emr_journal_accepted_output(...)`: builds the record via `build_accepted_output_record` (derives `output_digest` from the value, `input_hash` from the invocation arguments, `schema_identity` from the normalised plan where applicable) and records it via `journal_for_execution(execution_id, self)`; swallows nothing — record construction/contract violations propagate |

No existing stage-result, WS-3-binding, governance, provider-invocation or materialisation behaviour was altered; no replay behaviour introduced. Post-edit digest `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` (ledgered). `git diff --numstat`: 132 additions / 1 deletion — the single deletion is pre-existing WS-5 estate, not part of this work unit.

### Surface 2 — `chorais/runtime/accepted_output_journal.py` (NEW, unpinned; ledger row EMRI-2)

Implements only the S-1 journal contract (D2/D3): `AcceptedOutputRecord` (frozen, slots), `AcceptedOutputJournal` (`record`/`lookup`/`records`/`verify_integrity`), `JournalConflictError`, registry functions (`journal_for_execution`, `release_execution`, `journals_for_execution_id`, `journal_record_count`), and `build_accepted_output_record`. Digest `7ec23744359226ca5b63dc183259ca4c936b2289f5f5f1b6d3ba25499d0b221a`. The module introduces **no** second stage executor, no second WS-3 binding resolver, no durable storage backend, no replay engine, no checkpoint facility and no recovery mechanism (determination §5.2 prohibitions).

### Excluded surfaces (determination §6) — verified unmodified

`replay_harness.py`, `replay_contract.py`, `runtime_loop.py`, `runtime_classes.py`, `natos/execution_identity.py` (consumed via import only), `persona_executor.py`, all provider adapters, all CIET validation, Chord grammar/parser, the XM8 manifest. Grep verification: **zero** `accepted_output` references in all four replay/runtime-protected modules. The `lookup` API exists for write-side acceptance evidence only and is deliberately NOT wired into any replay surface (EMR-II boundary, module docstring records this).

## EMRI-D5: EMJ-W01..W12 Acceptance Matrix

Suite: `tests/unit/test_emr_accepted_output_journal.py` (24 tests). **12/12 PASS.**

| ID | Requirement | Test | Result |
|---|---|---|---|
| EMJ-W01 | Successful persona output journalled | `test_emj_w01_e2e_i1_accepted_output_journalled` | PASS |
| EMJ-W02 | Typed JSON-compatible values preserved | `test_emj_w02_e2e_i2_typed_values_preserved` | PASS |
| EMJ-W03 | Execution identity recorded | `test_emj_w03_execution_identity_recorded` | PASS |
| EMJ-W04 | Stage and invocation identity recorded | `test_emj_w04_stage_and_invocation_identity_recorded` | PASS |
| EMJ-W05 | Persona identity and version preserved | `test_emj_w05_persona_identity_version_preserved` | PASS |
| EMJ-W06 | Provider/model attribution preserved **where available** | `test_emj_w06_provider_model_attribution_preserved` | PASS with recorded qualification (D3: canonical path records `model=None` when no model identity exists; component test covers model-set) |
| EMJ-W07 | Schema identity preserved where available | `test_emj_w07_schema_identity_preserved` | PASS |
| EMJ-W08 | Governance acceptance recorded | `test_emj_w08_governance_acceptance_recorded` | PASS |
| EMJ-W09 | Output integrity verified | `test_emj_w09_output_integrity_verified` | PASS |
| EMJ-W10 | Failed output excluded | `test_emj_w10_e2e_i3_failed_output_excluded` | PASS |
| EMJ-W11 | Governance refusal excluded | `test_emj_w11_e2e_i4_governance_refusal_excluded` | PASS |
| EMJ-W12 | No second binding resolver introduced | `test_emj_w12_no_second_binding_resolver_and_no_replay_wiring` | PASS (asserts exact module `__all__`, that the journal module defines no binding/resolver surface, and that all four protected replay/runtime modules contain zero `accepted_output` references) |

## EMRI-D6: EMJ-S01..S10 Acceptance Matrix

**10/10 PASS.**

| ID | Requirement | Test | Result |
|---|---|---|---|
| EMJ-S01 | Two executions cannot share records accidentally | `test_emj_s01_execution_isolation` | PASS |
| EMJ-S02 | Stable record identity | `test_emj_s02_stable_record_identity` | PASS |
| EMJ-S03 | Identical duplicate behaviour explicitly enforced (idempotent) | `test_emj_s03_identical_duplicate_is_idempotent` | PASS |
| EMJ-S04 | Conflicting duplicate rejected (`JournalConflictError`) | `test_emj_s04_conflicting_duplicate_rejected` | PASS |
| EMJ-S05 | Stored typed value protected against caller mutation | `test_emj_s05_stored_value_protected_against_mutation` | PASS (deep copy on store and retrieval) |
| EMJ-S06 | Record integrity check detects corruption | `test_emj_s06_corruption_detection` | PASS |
| EMJ-S07 | Journal lifetime and cleanup verified (`release_execution`) | `test_emj_s07_lifetime_and_cleanup` | PASS |
| EMJ-S08 | No durable storage side effect | `test_emj_s08_no_durable_side_effect` | PASS |
| EMJ-S09 | No provider conversation-memory dependency | `test_emj_s09_no_provider_conversation_memory_dependency` | PASS |
| EMJ-S10 | Existing persona execution remains compatible | `test_e2e_i6_s10_existing_persona_execution_and_ws3_binding_unchanged` | PASS |

Additional conformance evidence beyond the mandated matrices: `test_concurrent_participants_record_race_free` (concurrent identical-duplicate recording from parallel participants is race-free under the WS5-B dispatch boundary).

## EMRI-D7: E2E-I1..I6 Execution Evidence

**6/6 PASS.** Evidence standard (determination §14): the E2E scenarios exercise **actual Chord-authored persona execution through the accepted canonical runtime**, reusing the established WS5-A conformance harness (`run_mirror`/`_spy_for`/`_provenances`/`_first_error`/`_narrow_allowlist` from `tests/unit/test_ws5a_persona_e2e.py`, the same pattern accepted as the WS5-A/B/C E2E evidence standard). Component-only tests are supplementary, not substitutes.

| ID | Scenario | Test | Result |
|---|---|---|---|
| E2E-I1 | Successful structured output: a persona executes through the canonical authored runtime, produces a validated structured result, and creates an accepted-output journal record | `test_emj_w01_e2e_i1_accepted_output_journalled` | PASS |
| E2E-I2 | Typed-value preservation: the journal preserves strings, numbers, lists and mappings without losing types | `test_emj_w02_e2e_i2_typed_values_preserved` | PASS |
| E2E-I3 | Failure exclusion: a failed persona execution produces no successful journal entry | `test_emj_w10_e2e_i3_failed_output_excluded` | PASS |
| E2E-I4 | Governance refusal: a refused persona produces no accepted-output entry | `test_emj_w11_e2e_i4_governance_refusal_excluded` | PASS |
| E2E-I5 | Execution isolation: two distinct executions cannot retrieve one another's records | `test_e2e_i5_same_scena_executions_are_isolated` (deliberately runs the SAME authored scena twice to prove executor-instance isolation under the two-part anchor) + `test_emj_s01_execution_isolation` | PASS |
| E2E-I6 | Existing execution compatibility: the same persona execution remains consumable through the existing WS-3 binding model | `test_e2e_i6_s10_existing_persona_execution_and_ws3_binding_unchanged` | PASS |

## EMRI-D8: Governance and Failure-Exclusion Report

- **Acceptance-boundary placement (§8.1).** Journal writes occur only after the full acceptance chain — governance admission, provider execution, parsing, schema validation, WS5-A materialisation classification, and successful execution-result classification — has succeeded for the persona result. The raw provider response never reaches the journal (§8.3).
- **Failure exclusion (§8.2).** Failed, refused, timed-out, malformed, schema-invalid and unsupported executions exit through the pre-existing error path upstream of both write sites (`_result_from_error`, previously verified at the opening); E2E-I3 and E2E-I4 demonstrate zero successful journal entries for failed and governance-refused executions respectively. Governance admission is untouched — the journal records governance attribution after acceptance and confers no admission authority.
- **ADR-0113 C-1..C-4.** C-1 (deterministic identity-based selection): the identity tuple and `lookup` API exist, with retrieval exercised in acceptance evidence. C-2 (execution-private facility under P2): execution-scope guard + two-part registry anchor; no cross-execution sharing (EMJ-S01, E2E-I5). C-3 (no checkpoint or recovery source): no recovery semantics exist anywhere in the module; EMJ-S08/S09 verified. C-4 (governance revalidation on replay re-entry): an EMR-II obligation — no replay re-entry exists under EMR-I; the journal confers no execution authority and bypasses nothing. P3's private-state-resume prohibition remains binding and untouched: the journal records accepted outputs, it does not resume private execution state.
- **ADR-0162 boundary.** No checkpointing, rehydration, recovery identity, recovery budget or recovery-tranche surface was touched. Replay and recovery remain separately governed.

## EMRI-D9: Existing Persona and WS-3 Compatibility Report

- No second binding resolver: EMJ-W12 asserts the journal module's exact public API and the absence of any binding/resolver surface; WS-3 remains solely responsible for downstream binding (determination §5.2).
- WS-3 binding semantics unchanged: E2E-I6/EMJ-S10 verifies the same persona execution remains consumable through the existing WS-3 binding model, within the accepted WS5-A conformance harness.
- Persona execution and materialisation unchanged: `persona_executor.py` unmodified; the WS5-A/B/C conformance batteries (D10) are fully green, confirming existing stage results, provenance and materialisation behaviour are preserved.
- Replay unchanged: zero `accepted_output` references in `replay_harness.py`, `replay_contract.py`, `runtime_loop.py`, `runtime_classes.py`; the existing deterministic simulation pathway remains available and separately identified (EMR-II prerequisite preserved, not implemented).

## EMRI-D10: Regression and XM8 Interim Preservation Report

### Targeted regression battery (re-run in full against the FINAL implementation state, 2026-12-16)

| Battery | Files | Result |
|---|---|---|
| A — WS5-A persona dispatch / E2E / SF3B CLI conformance | `test_ws5a_persona_dispatch.py`, `test_ws5a_persona_e2e.py`, `test_ws5a_sf3b_cli_conformance.py` | **56 passed + 4 subtests** |
| B — WS-3/WS-4/WS-5B/WS-5C conformance | `test_ws3{a,b,c,d}_fixture_corpus_f{a,b,c,d}.py`, `test_ws3a_binding_realisation.py`, `test_ws3b_join_result_binding.py`, `test_ws3c_interpolator_realisation.py`, `test_ws3d_scena_output_realisation.py`, `test_ws4_stage_executor_parallel.py`, `test_ws4_runtime_loop_parallel.py`, `test_ws4_parallel_coordinator.py`, `test_ws5b_p4_e2e.py`, `test_ws5c_schema_carriage.py`, `test_ws5c_nso_native_structured_output.py`, `test_ws5c_pmr_persona_materialisation.py` | **357 passed + 44 subtests** |
| C — persona execution / provenance / natos | `test_execution_persona.py`, `test_persona_provenance_k5.py`, `test_natos_phase4.py`, `test_natos_system_x55f.py`, `test_hitl_3_batch_m_s2_natos_unit.py` | **128 passed** |
| D — EMR journal acceptance suite | `tests/unit/test_emr_accepted_output_journal.py` | **24 passed** |

### Integration gates (re-run in full, 2026-12-16)

| Gate | Result |
|---|---|
| Chord sanity (`python scripts/chord-sanity tests`) | **163/163 files passed, 0 errors** |
| XM8 lockdown (`pytest tests/mvp/test_xm8_lockdown.py`) | **3 passed, 403 subtests passed, 1 SUBFAIL** — the single SUBFAIL is `chorais/runtime/stage_executor.py` (`3d98ec99…` vs pinned `64f047e6…`), exactly the EMRI-1 ledgered drift with both digest strings matching the ledger. **Zero unexplained drift.** |

### Full unit suite

Per determination §15, the complete unit suite runs ONCE at the final EMR closure review, after Authority acceptance of the write-side evidence and any read-side sequencing decision. Not run at this stage; the tiered discipline is honoured.

### XM8 interim preservation (§16)

- Accepted baseline unchanged: manifest recomputed `d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`, membership **398** — verified UNCHANGED post-implementation.
- Interim drift ledger: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-EMR-I-JOURNAL-01.md`, rows EMRI-1 (pinned `stage_executor.py`, AUTHORISED PENDING CONSOLIDATED EMR-I RE-FREEZE) and EMRI-2 (new unpinned module, no manifest action required).
- Membership finding (§16): the lockdown machinery verifies manifest **entry** digests only and asserts no `chorais/runtime/` population invariant; the new module therefore changes neither the manifest digest nor membership. No membership expansion required or requested.
- **Re-freeze NOT performed.** A consolidated re-freeze (single re-pin of `stage_executor.py` `64f047e6…` → `3d98ec99…`, membership unchanged) is PREPARED and remains a SEPARATE Authority act (determination D-13).

## EMRI-D11: Residual Concerns and EMR-II Dependencies

1. **Scope-anchor deviation (D3)** — the `(execution_id, executor-instance)` two-part registry key with a strong owner reference is a recorded deviation from a pure execution-identity scope, returned for Authority adjudication under D-14. Not resolvable by the Executor alone.
2. **W06 model-attribution qualification (D3)** — canonical authored path records `model=None` when no model identity is available; related to the R-29 (stage-level model provenance) and R-30 (provider-identity representation) concern families but distinct from both. Preserved exactly per determination §12.
3. **S-2 durable storage dependency** — the in-memory journal does not establish replay across process restarts. Durable replay reuse (including the EMR-II read-side contract's full scope) requires S-2, separately commissionable per determination §4. S-1 satisfies write-side acceptance and same-execution reuse evidence only.
4. **EMR-II preconditions** — read-side replay consumption requires (a) EMR-I acceptance by Authority, (b) a separate EMR-II certified-surface determination for `replay_harness.py`/`replay_contract.py`, (c) the C-4 governance-revalidation contract design, and (d) the explicit missing/corrupted/incompatible-record failure contract. None commenced.
5. **Consolidated re-freeze** — single-entry re-pin prepared (D10); requires separate Authority. Until then the lockdown carries exactly one expected, ledgered SUBFAIL.
6. **Existing replay tests** — remain green and compatible (D10 battery A/B); EMR-12's replay-compatibility requirement stays SATISFIED without modification.

## EMRI-D12: Authority Completion Recommendation

The Executor returns the EMR-I completion package with the recommendation:

**EMR-I (write-side accepted-output journal) is COMPLETE against all mandated gates and is RECOMMENDED FOR AUTHORITY ACCEPTANCE, subject to Authority adjudication of the two recorded qualifications (scope-anchor deviation; W06 model-attribution limitation) — determination D-14 reserves acceptance.**

| Completion gate | Result |
|---|---|
| EMJ-W01..W12 | **12/12 PASS** (1 recorded qualification, EMJ-W06) |
| EMJ-S01..S10 | **10/10 PASS** |
| E2E-I1..I6 | **6/6 PASS** (canonical authored-runtime evidence standard met) |
| §5.2 certified surfaces | Exactly two surfaces modified; all excluded surfaces verified untouched |
| ADR-0113 C-1..C-4 | Reconciled; no conflict; P3 prohibition binding and untouched |
| ADR-0162 recovery boundary | Preserved; nothing implemented |
| WS-3 / persona / replay compatibility | Preserved and evidenced (357+56+128 targeted, sanity 163/163, lockdown zero unexplained drift) |
| XM8 | Manifest digest and membership unchanged; interim drift fully ledgered; re-freeze prepared, NOT executed |
| EMR-II | NOT commenced; replay surfaces verified free of journal wiring |
| WS-5 | CLOSED; WS-6/WS-7 NOT OPENED |
| Standing pauses | All thirteen IN FORCE |
| Commits / remote push | NONE; NONE authorised |

**Recommended next Authority instruments (proposals only, unissued):**
1. EMR-I acceptance disposition (D-14), adjudicating the scope-anchor deviation and the W06 qualification, and either directing the prepared single-entry XM8 re-freeze or holding it pending EMR-II.
2. EMR-II read-side commission (gated on EMR-I acceptance): replay-journal lookup, explicit failure contract, C-4 governance revalidation — with a separate certified-surface determination for the pinned replay surfaces.

---

*Executor: Zed. This package is additive and attributable; no historical record was rewritten; no runtime surface outside the two authorised ones was modified; no commit was made; no remote push was performed.*
