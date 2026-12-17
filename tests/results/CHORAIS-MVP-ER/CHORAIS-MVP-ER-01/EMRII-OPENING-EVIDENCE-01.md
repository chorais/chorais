# EMR-II READ-SIDE OPENING EVIDENCE — 01

**Instrument executed:** AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-XM8-AND-EMR-II-OPENING-01 (Part B)
**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Work unit:** EMR-II, Accepted-Output Replay Read-Side — OPENING ASSESSMENT ONLY
**Executor:** Zed
**Authority:** figurativelycthulhu
**Date:** 2026-12-16
**Repository HEAD (uncommitted working tree):** `6217047b1753cb224bf1e887cace9e41903f4dbe`

**Classification of this document:** read-only opening assessment. No behavioural implementation was performed. No replay, runtime, journal, identity, provider, grammar or XM8 surface was modified during this assessment. All findings are verified against the current repository source at the locators cited.

**Sequencing conditions (instrument §7):** EMR-I implementation acceptance recorded (EMRI-IMPLEMENTATION-EVIDENCE-01.md, accepted with two qualifications by the same instrument, Part A §1); EMR-I re-freeze executed and verified (EMRI-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md, XM8-EMRI01..12 = 12/12 PASS); preservation record returned. Both Part B sequencing conditions are satisfied. EMR-II opening assessment therefore commenced under the authority of the recorded instrument.

**Preservation baseline:** XM8 manifest SHA-256 `7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035`, membership 398, lockdown 3 passed / 404 subtests / zero failures (post-refreeze state, verified in the EMR-I preservation execution record).

---

## EMRII-D1: Opening Baseline and Preservation Verification

Requirement (gate EMRII-O01, EMRII-O02): EMR-I acceptance recorded; EMR-I preservation verified.

| Item | Value | Evidence |
|---|---|---|
| EMR-I implementation acceptance | ACCEPTED with qualifications Q1, Q2 | AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-XM8-AND-EMR-II-OPENING-01 Part A §1–§4 |
| EMR-I preservation | Re-freeze EXECUTED AND VERIFIED | EMRI-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md (XM8-EMRI01..12 12/12 PASS) |
| Current manifest SHA-256 | `7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035` | post-refreeze verification, preservation record §5 |
| Manifest membership | 398 | preservation record |
| Stage_executor.py accepted pin | `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` | manifest files entry (verified this session) |
| Ledger state | EMRI-1 discharged (re-pinned); EMRI-2 preserved (journal module UNPINNED, digest `7ec23744…`) | preservation record |
| Working-tree modifications during this assessment | ZERO | this assessment is read-only; no file outside `tests/results/`, the tranche session log and the active-tranche Working State was written |

**Determination:** OPENING BASELINE AND PRESERVATION VERIFIED. Gates EMRII-O01 and EMRII-O02 PASS.

---

## EMRII-D2: Current Replay Architecture and Contract Inventory

All locators verified against the current source.

### D2.1 `chorais/runtime/replay_harness.py` (780 lines, XM8-pinned `c9d33b09…`)

| Surface | Locator | Role |
|---|---|---|
| `ReplayOrchestrator.run()` | :166–503 | Replay flow: resolve effective IR / RGE from the artifact registry, re-evaluate governance, simulate provider outcomes, derive outcome, compare provenance, emit equivalence report |
| `ReplayArtifactRegistry` | :61–127 | In-memory dict keyed by `canonical_hash`; holds effective IR and RGE for replay |
| Governance re-entry | GovernanceInvoker :143–157 → `RuntimeAdmissibilityEngine.evaluate_admissibility` :183–188 | Governance is re-evaluated on EVERY replay. **This is the existing C-4-compatible re-entry point.** |
| Explicit schema-incompatibility failure precedent | :200–257 | Emits `ReplayFailureType.REPLAY_ADMISSIBILITY_FAILURE`, diagnostic code `replay.admissibility.schema_version_incompatible`; replay fails explicitly on schema incompatibility |
| Restart / lowering lifecycle simulation | :259–328 | Provenance-level reconstruction of restart and lowering chains |
| Provider outcome simulation | `ProviderSimulator.next_outcome(attempt)` :335–439 | Outcome-only simulation; providers are never touched. `ProviderSimulationMissingAttemptError` → explicit failure precedent :340–352 |
| Equivalence | `compare_provenance_bundles` :497; canon confidence :498 | Equivalence is PROVENANCE-LEVEL (chains compared), never value-level |
| Outcome derivation | `_derive_outcome` :640–656 | Outcome derived from governance allowance, terminal failure, simulated provider diagnostics and stasis windows |
| Identity synthesis | `_reconstruct_identity` :565–637 | Synthesises an UNLINKED replay identity: `execution_id = f"replay:{scena_id}:{effective_ir_hash[:8]}"`, `workspace_id = "workspace.replay"`, `persona_id = "PersonaReplay@1.0"`, `cluster/assembly/chorus = …Replay@1.0` |
| Runtime context from snapshot | `_runtime_context_from_snapshot` :534–562 | Ceiling-snapshot → RuntimeContext; provider selection fields set to `None` |
| Provider attribution defaults | `_provider_defaults` :660–684 | Taken from the ORIGINAL provenance bundle's `provider_chain.events[0]` (provider, model_family, model_name, tools, memory), else from the last governance audit record |
| Entry point | `replay_scena()` :506–517 | Public replay entry |

### D2.2 `chorais/runtime/replay_contract.py` (924 lines, XM8-pinned `0903ab46…`)

| Surface | Locator | Role |
|---|---|---|
| `ReplayContext` | :192–199 | Fields: `effective_ir_hash`, `rge_hash`, `identity_chain`, `ceiling_snapshot`, `scena_snapshot`, `simulation_plan`, `schema_version`. **Carries NO stage identity, invocation index, persona name/version, input digest or schema identity at journal-record granularity. ReplayContext is scena-level.** |
| `ReplaySimulationPlan` / `ProviderSimulationPlan` | :183–188, :179 | Retry/backoff/stasis/provider simulation schedules |
| `ReplayResult` | :216–222 | Governance decisions, diagnostics, audit record, trace overlay, final outcome, schema version — no persona output value |
| `ReplayFailureType` / `ReplayFailure` | :275–287 | Failure taxonomy: admissibility, provenance mismatch, determinism violation, equivalence failure, simulation failure |
| `is_replay_schema_compatible` | :302–327 | Semver compatibility rule (major-version strictness; 1.1.x → 1.0.x tolerant) |
| Canonical machinery | `canonical_json` / `canonical_hash` / `hash_effective_ir` / `hash_runtime_governance_envelope` / `hash_provenance_bundle` :330–356 | Deterministic hashing; canon confidence excluded from provenance identity hashing |
| `ReplayEquivalenceReport` | :266–273 | Equivalence, mismatches, confidence, provenance hash comparison |

### D2.3 Cross-cutting verified facts

1. **Replay never produces persona output values.** Equivalence is provenance-level (chains compared); the replay outcome is derived from governance plus simulation (:640–656). **No value-level consumption site for accepted structured content exists anywhere in the replay surfaces.**
2. Replay does not import or invoke `stage_executor` or `persona_executor` (imports verified, replay_harness.py :18–32).
3. Replay surfaces contain ZERO references to `accepted_output` (grep-verified this session over `chorais/runtime/replay_harness.py` and `chorais/runtime/replay_contract.py`).
4. `ReplayContext` carries no journal-record-granularity identity (stage, invocation index, persona name/version, input hash, schema identity).

**Architectural conclusion (binding for EMR-II design):** EMR-II journal reuse requires a NEW value-level consumption/reconciliation surface. It is NOT a matter of wiring journal lookup into an existing output path, because no output path exists in replay. Any EMR-II implementation proposal must be honest about this: it introduces a new capability into the replay surfaces, and therefore requires a narrow certified-surface determination for pinned replay files.

**Gate EMRII-O03 PASS** (replay architecture inventoried).

---

## EMRII-D3: Journal Identity and Selection Assessment

### D3.1 The EMR-I identity record (verified, accepted_output_journal.py)

- `AcceptedOutputRecord` identity fields (:113–154): `execution_id`, `stage_id`, `invocation_index`, `persona_name`, `persona_version`, `input_hash`, `schema_identity`.
- Duplicate/conflict identity tuple (:157–172): the seven fields above; value-independent; same identity + different digest = CONFLICT.
- Registry anchor (EMR-I Q1): `(execution_id, executor-instance)` — accepted WITH CONDITIONS; the instrument explicitly rules that the two-part anchor "SHALL NOT automatically become the durable replay identity" and that EMR-II "must separately establish how an accepted output is selected across execution instances without relying on a process-local object identity".
- Facility functions: `journal_for_execution` (:328–341), `release_execution` (:344–352), `journals_for_execution_id(execution_id)` (:355–363) — the last permits lookup by execution_id alone, but only within the live process registry.

### D3.2 The replay identity mismatch — the central S-1 limitation

- The original execution's journal records carry the ORIGINAL execution identity (deterministically derived from Scena identity per the EMR-I Q1 finding; deterministic Scena-derived execution identifiers can RECUR across distinct executions within one process — which is precisely why the executor-instance anchor exists).
- Replay synthesises a DIFFERENT execution_id: `replay:{scena_id}:{effective_ir_hash[:8]}` (:611). It never matches the original execution identity. Replay identity is deliberately unlinked.
- Therefore `journals_for_execution_id(...)` can never be satisfied from replay's synthesised identity. **A replay process cannot reach the original execution's journal records by reconstructing identity alone.**

### D3.3 Recommended replay-selection identity

Under ADR-0113 P10, Replay selection is governed by **Replay-Deterministic Identity**, not execution-unique identity. The recommended deterministic selection dimensions are the EMR-I identity tuple MINUS execution_id:

> `(scena_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity)`

`stage_id`, `invocation_index`, `persona_name`, `persona_version`, `input_hash` and `schema_identity` are already recorded in every accepted-output record. `scena_id` is carried by `ReplayContext.scena_snapshot.scena_id` and is present in the synthesised replay execution_id prefix. **No new digest algorithm and no new frozen identity model are required** — all dimensions exist in current machinery.

### D3.4 Feasibility options (assessment only; none implemented)

| Option | Mechanism | S-1 sufficiency | Certified-surface impact | Assessment |
|---|---|---|---|---|
| **R-A: explicit journal handle** | Pass a journal handle (or the original execution's journal reference) into the replay entry (`replay_scena(...)` parameter or a `ReplayContext` extension field) so replay can consume the SAME execution's journal within the live process | YES for same-process, same-execution-context reuse | `replay_contract.py` (frozen dataclass, pinned) and/or `replay_harness.py` (pinned); additive fields only | **Recommended first implementation stage (EMR-II-A).** Smallest change that satisfies C-1 selection and the Q1 condition that selection not rely on `id(executor)` — the handle carries the journal instance, not the executor instance |
| **R-B: identity-chain derivation** | Derive the ORIGINAL execution_id from `ReplayContext.identity_chain.execution_identity_events` (which `_reconstruct_identity` already consumes, :599–602) and look up via `journals_for_execution_id` | CONDITIONAL — depends on whether authored execution snapshots carry the original execution identity in their execution-identity events; verified feasible at assessment level for the machinery, unverified against concrete authored snapshots | No identity-model modification required (the synthesised `replay:` execution_id remains untouched) | **Recommended as the primary investigation item for the EMR-II implementation opening.** Preserves the frozen synthesised-identity model; requires no new handle plumbing if events carry the original identity |
| **R-C: deterministic re-keying (ADR-0113 P10)** | Additively key accepted-output records on the replay-deterministic dimensions (D3.3) so any replay instance can select by deterministic identity | NO for cross-process: the S-1 in-memory registry dies with the process | Journal module (UNPINNED — additive fields feasible without certified-surface exception, but record-shape changes touch the accepted S-1 contract and the W12 `__all__` assertion) | **Requires S-2 durable storage to be meaningful across restarts.** Reserved for EMR-II-B / S-2 commission. NOT authorisable now |
| **R-D: do nothing** | Replay remains provenance-level | n/a | none | Leaves the execution-memory gap (EMR-04/06) unresolved; not a disposition, listed for completeness |

### D3.5 Determination

- The recommended replay-selection identity is `(scena_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity)` — deterministic, existing-machinery-derived, no frozen-identity change.
- S-1 can support journal-backed replay ONLY where the replay occurs in the same live process as the journalled execution AND the journal is reachable either explicitly (R-A) or via identity-chain derivation (R-B). **No cross-execution, cross-instance or post-restart journal reuse is possible under S-1.** This is a structural consequence of the executor-instance anchor and the synthesised replay identity, not an implementation deficiency.
- Restart-survivable replay requires S-2 (durable, separately commissionable). ADR-0113 P9 supports this: the S-1 journal is Execution-Only continuity and may make no Replay-Survivable claim.
- The synthesised `replay:{scena_id}:{hash}` identity model is treated as FROZEN. No option above modifies it.

**Gate EMRII-O04 PASS** (stable replay identity assessed); **Gate EMRII-O05 PASS** (S-1/S-2 boundary established, see D6).

---

## EMRII-D4: Governance Re-entry and Revalidation Contract

Binding conditions C-1..C-4 (instrument §10). The contract below specifies the re-entry boundary for a FUTURE journal-backed replay implementation; no governance implementation is authorised by this opening.

1. **Re-entry point already exists.** Replay re-evaluates governance on every replay via `GovernanceInvoker` → `RuntimeAdmissibilityEngine.evaluate_admissibility` (replay_harness.py :143–157, :183–188). Journal-backed consumption MUST be sequenced AFTER this admissibility evaluation, exactly as provider outcome simulation is.
2. **Decisions re-evaluated.** The full admissibility evaluation (the same decision set the original execution passed) is re-evaluated against the CURRENT policy state. A previously accepted output confers no present execution authority (instrument §10 mandatory rule).
3. **Governance context supplied.** The replay context already supplies the identity chain, ceiling snapshot and simulation plan to the governance engine; journal-backed consumption adds no new governance input and bypasses no admission decision.
4. **Changed policy.** If current policy refuses what the original execution admitted, the replay fails through the EXISTING admissibility-failure pathway (`ReplayFailureType.REPLAY_ADMISSIBILITY_FAILURE`, precedent :200–257). The journal record is not consulted after refusal — refusal prevents output publication.
5. **Refusal → no publication.** A governance refusal during replay SHALL prevent the recorded output from being surfaced as replay evidence, identically to the existing behaviour for simulated outcomes under refusal.
6. **Provenance of revalidation.** The replay provenance bundle already records the governance decision chain for the replay event. Journal-backed reuse SHALL be recorded as reuse provenance (EMR-II reuse event), NOT as a fabricated new generation event (instrument §9). The reuse event must reference the original execution identity and the record digest.

**Gate EMRII-O06 PASS** (governance re-entry contract specified).

---

## EMRII-D5: Missing, Corrupted and Incompatible Record Semantics

Explicit-failure precedents already in the replay surfaces: `ProviderSimulationMissingAttemptError` (:340–352) — a missing simulated attempt fails explicitly, never silently regenerates; schema incompatibility → `ReplayFailureType.REPLAY_ADMISSIBILITY_FAILURE` (:200–257).

Proposed semantics matrix (specification for a future commission; failure type assignments reuse the existing taxonomy):

| Condition | Required behaviour | Proposed failure vehicle |
|---|---|---|
| Missing accepted-output record | Replay fails explicitly at the consumption point; NO provider invocation occurs to substitute | New failure type or explicit reuse-failure diagnostic (to be fixed in the implementation commission); precedent: ProviderSimulationMissingAttemptError |
| Corrupted record (integrity verification failure) | Fail explicitly; never consume | Same vehicle; journal `verify_integrity` already exists (accepted_output_journal.py :287–293) |
| Output-digest mismatch | Fail explicitly (conflict between recorded digest and recomputed digest) | Same vehicle |
| Schema mismatch (`schema_identity` incompatible with the replay's schema plan) | Fail explicitly | `ReplayFailureType.REPLAY_ADMISSIBILITY_FAILURE` family; `is_replay_schema_compatible` precedent |
| Execution-plan mismatch | Fail explicitly | Same family |
| Persona-version mismatch | Fail explicitly (record persona_version ≠ replay persona identity) | Same family |
| Governance incompatibility (policy changed since original acceptance) | Governed by D4: refusal → explicit admissibility failure; journal value never published | Existing pathway |
| Duplicate/conflicting records surfaced at consumption | Fail explicitly (consumption treats a conflict as unrecoverable; recording-time conflict handling already fails per EMR-I S-1 contract) | Same vehicle |
| Record belonging to another execution | Unreachable by construction (scope guard); any attempted cross-execution consumption fails explicitly | Journal scope guard (EMR-I Q1 conditions) |
| Previously failed or refused output | Cannot exist in the journal (structural exclusion, EMJ-W10/W11); no consumption pathway can arise | Structural — nothing to specify |

**Binding principle (instrument §11):** replay SHALL NOT silently invoke the provider to replace a missing accepted output and present that invocation as replay of the original execution. Existing deterministic simulation remains distinguishable from journal-backed replay (see D8/EMJ-R11).

**Gate EMRII-O07 PASS** (missing-record failure semantics specified).

---

## EMRII-D6: S-1/S-2 Storage and Durability Assessment

| Property | S-1 (accepted, in-memory) | S-2 (reserved, durable) |
|---|---|---|
| Substrate | Process-local registry + strong-referenced journal instances | Not designed; must be assessed against ADR-0113 P2 (execution-private namespaces persisting THROUGH Provider Memory), P4 (Provider Memory as sole authoritative RECOVERY source — S-2 is a REPLAY facility, not a recovery source), P10 (Replay-Deterministic Identity for replay selection) |
| Same-process reuse | YES (options R-A / R-B) | YES |
| Cross-execution-instance reuse, same process | NO under S-1 (executor-instance anchor); R-B identity-chain derivation may bridge specific cases — implementation-opening item | YES (re-keyed on replay-deterministic identity, R-C) |
| Replay across process restart | NO — structurally impossible | YES |
| ADR-0113 P9 continuity class | Execution-Only; NOT Replay-Survivable; no claim may be made | Potentially Replay-Survivable IF substrate durability + ADR-0111 identity carriage + retention declaration are established — never by fiat (P9 verbatim: continuity "derives from substrate durability + identity carriage + retention declaration — never assigned by fiat") |
| ADR-0162 boundary | Untouched; journal is not a checkpoint or recovery source (C-3) | Must be re-assessed: a durable journal adjacent to ADR-0162's execution-private Provider-Memory persistence requires explicit Authority reconciliation to avoid conflation with recovery |

**Determinations:**
- Which accepted replay guarantees require durability: E2E reuse across process restarts and any cross-process replay equivalence claim. Everything else (same-process, same-context selection; explicit failure semantics; governance re-entry; provenance distinction) is satisfiable under S-1.
- S-1 is sufficient for an initial read-side implementation (EMR-II-A) whose acceptance scope is bounded to same-process reuse with explicitly recorded limitations.
- S-2 need not precede EMR-II-A acceptance, but no durability or Replay-Survivable claim may be recorded on S-1 evidence.
- A durable journal WOULD implicate the ADR-0113/ADR-0162 boundary and requires a separate storage commission (instrument §14). S-3 (provider conversation memory) remains rejected.

**Gate EMRII-O05 PASS.**

---

## EMRII-D7: Certified-Surface and XM8 Impact Matrix

Investigation targets ONLY. No modification was performed. All candidate behavioural surfaces are XM8-pinned; every future modification requires a narrow certified-surface determination, an attributable drift-ledger entry, and eventually a separately authorised re-freeze.

| Surface | Current SHA-256 (manifest pin) | XM8 status | Frozen API status | Governing authority | Intended behaviour (future EMR-II) | Required tests | Preservation implications |
|---|---|---|---|---|---|---|---|
| `chorais/runtime/replay_harness.py` | `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` | PINNED | Public entry `replay_scena`; orchestrator flow | Narrow certified-surface determination required (EMR-II reserved by EMR-I disposition §6) | Journal-handle carriage (R-A) and/or identity-chain derivation (R-B); value-level consumption after admissibility; reuse provenance | EMJ-R01..R12; concurrency x5910 regression; replay golden | Drift ledger; re-freeze requires separate Authority |
| `chorais/runtime/replay_contract.py` | `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010` | PINNED | `ReplayContext` frozen slots dataclass — additive field only, default-valued, to preserve construction compatibility | Narrow certified-surface determination required | Optional journal-carriage field on `ReplayContext` (additive, default `None`); possible new `ReplayFailureType` member | Context-construction compatibility tests; failure-taxonomy tests | Drift ledger; additive-only constraint |
| `chorais/runtime/runtime_loop.py` | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` | PINNED | Execution loop contracts | NOT assessed as required for EMR-II-A | None proposed | n/a | No modification proposed |
| `chorais/runtime/runtime_classes.py` | `050f1b1c64d2ca554fff16e9272fa0f45b94a5be18c47e89a6d8398d559042f6` | PINNED | Runtime class contracts | NOT assessed as required for EMR-II-A | None proposed | n/a | No modification proposed |
| `chorais/runtime/stage_executor.py` | `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` | PINNED (EMR-I-accepted pin) | EMR-I write sites | No further modification proposed for EMR-II-A | None (write side complete) | Existing EMR-I suite remains | Pin already at accepted value |
| `chorais/runtime/accepted_output_journal.py` | unpinned; digest `7ec23744…` at EMRI-2 | UNPINNED (ledger-preserved) | `AcceptedOutputRecord` frozen+slots; `__all__` asserted exact by W12 | Journal contract changes require Authority (accepted S-1 contract) | Possible additive deterministic-identity accessors (R-C groundwork) | Journal suite 24 tests | W12 `__all__` assertion; record-shape changes touch the accepted S-1 contract |
| `chorais/natos/execution_identity.py` | unpinned | UNPINNED | Identity helpers consumed by EMR-I (`compute_input_hash` etc.) | Consumable as-is; no modification authorised (EMR-I disposition §6) | None | Existing identity tests | No modification proposed |

Additional implementation-opening item (not a certified-surface change): verify whether authored execution snapshots populate `identity_chain.execution_identity_events` with the ORIGINAL execution identity id, which would make option R-B viable without any handle plumbing.

**Gate EMRII-O08 PASS** (certified-surface schedule prepared); **Gate EMRII-O09 PASS** (existing replay tests inventoried, see D10); **Gate EMRII-O10 PASS** (ADR-0162 boundary preserved, see D11).

---

## EMRII-D8: EMJ-R01..R12 Test Specification (feasibility assessment)

Proposed future implementation tests (instrument §13: "proposed future implementation tests, not claims of current conformance"):

| ID | Requirement | Feasibility under S-1 (EMR-II-A scope) | Notes |
|---|---|---|---|
| EMJ-R01 | Accepted record retrieved by identity | FEASIBLE — via explicit handle (R-A) or identity-chain derivation (R-B) | Selection identity per D3.3 |
| EMJ-R02 | Recorded typed output reused | FEASIBLE (same-process) | Deep-copy isolation inherited from journal (EMJ-S05 machinery) |
| EMJ-R03 | Provider not reinvoked | FEASIBLE | Mirrors outcome-only simulation discipline; assert zero provider invocations on the reuse path |
| EMJ-R04 | Missing record fails explicitly | FEASIBLE | Precedent: ProviderSimulationMissingAttemptError |
| EMJ-R05 | Corrupted record fails explicitly | FEASIBLE | `verify_integrity` exists |
| EMJ-R06 | Schema mismatch fails explicitly | FEASIBLE | `schema_identity` comparison; `is_replay_schema_compatible` precedent |
| EMJ-R07 | Execution-plan mismatch fails explicitly | FEASIBLE | Plan-identity comparison at consumption point |
| EMJ-R08 | Governance revalidation enforced | FEASIBLE | Reuse existing per-replay admissibility evaluation (D4); assert reuse never bypasses it |
| EMJ-R09 | Original provenance preserved | FEASIBLE | `_provider_defaults` already attributes from original provenance; reuse event adds journal record reference |
| EMJ-R10 | Replay reuse event attributable | FEASIBLE | Reuse provenance record citing original execution identity + record digest |
| EMJ-R11 | Existing simulation distinguished | FEASIBLE | Journal-backed consumption must be a separately identified mode from outcome-only simulation; no silent substitution in either direction |
| EMJ-R12 | Replay regression compatibility | FEASIBLE | All D10 populations must remain green; zero behaviour change when no journal is supplied |

**Gate EMRII-O11 PASS** (no unauthorised implementation — these are specifications only).

---

## EMRII-D9: E2E-J1..J6 Evidence Plan

| Scenario | Plan | S-1 constraint |
|---|---|---|
| E2E-J1: Accepted output reused | Execute a Chord-authored persona through the canonical runtime (journal written by EMR-I), then replay the same scena in the SAME process with the journal reachable (R-A or R-B); assert the recorded value is consumed and the provider is not reinvoked | Same-process only under S-1; the scenario SHALL state this limitation |
| E2E-J2: Typed structured output preserved | Structured persona result (strings, numbers, lists, mappings) journalled then consumed by replay; deep-copy isolation asserted | Feasible |
| E2E-J3: Missing record rejected | Replay with no journal (or an empty journal for the selection identity); assert explicit failure | Feasible |
| E2E-J4: Corrupted record rejected | Tamper a journal record post-write; assert integrity failure at consumption | Feasible |
| E2E-J5: Governance revalidation | Replay under changed/refusing policy; assert admissibility failure and no output publication | Feasible |
| E2E-J6: Existing replay compatibility | Replay WITHOUT journal access behaves exactly as today (provenance-level equivalence, outcome simulation); golden digests unchanged | Feasible; this is the primary regression guarantee |

A cross-restart reuse scenario is NOT plan-able under S-1 and is deferred to S-2 (EMRII-D6).

---

## EMRII-D10: Existing Replay Regression Inventory

Populations that must remain green under any future EMR-II implementation (verified to exercise the replay surfaces):

| Population | Exercised surfaces |
|---|---|
| `tests/concurrency/test_concurrent_replay_x5910.py`, `test_concurrent_execution_x5910.py`, `test_concurrent_governance_x5910.py`, `test_concurrent_identity_x5910.py`, `test_concurrent_provenance_x5910.py`, `test_concurrent_restart_lowering_x5910.py`, `test_concurrency_stress_x5910.py` | `replay_scena`, `hash_provenance_bundle`, `canonical_json` — replay determinism under concurrency |
| `tests/replay_golden/scenarios.py` positive cases | Replay golden scenario corpus (consumed by the concurrency suites and security replay) |
| `tests/unit/test_security_replay_enforcement_x849.py` | `replay_scena_execution` integration, trust-chain validation, sealing-hash divergence blocks |
| `tests/admission/` replay oracle populations (`test_admission_conformance_report.py`, `test_x9_enforcement_stability_sweep.py`, `suite/_admission_suite_helpers.py`) | `validate_admission_replay_oracle`, `canonical_hash` |
| `tests/unit/runtime/test_distributed_replay_confidence_x27.py`; `tests/dark/test_distributed_replay_dark_x27.py`, `test_distributed_governance_dark_x27.py` | Distributed replay confidence, provenance bundle comparison |
| `tests/unit/observability/test_replay_inspector_v1_golden.py`, `test_replay_inspector_v1_dark.py` | Replay drift inspector determinism |

**Gate EMRII-O09 PASS.**

---

## EMRII-D11: ADR-0113 / ADR-0162 Compatibility Report

### ADR-0113 (verbatim provisions verified this session, docs/adr/ADR-0113-memory-lifecycle-persistence-recovery-model.md)

| Provision | Verbatim gist | EMR-II reconciliation |
|---|---|---|
| P2 | Execution Memory facilities persist through Provider Memory; execution-private namespaces key on execution-unique identity; restored state re-enters through governance re-validation | The S-1 journal is execution-private and consumption re-enters through governance re-validation (D4). C-2 satisfied. S-2 design must address the Provider-Memory persistence clause |
| P3 | "Replay = Deterministic Reconstruction by Selection. Replay SHALL NOT be interpreted as Private-State Resume, Checkpoint Resurrection, or Execution Continuation. Replay reconstructs memory visibility through deterministic identity selection and does not inherit private execution memory state." | Journal-backed replay is SELECTION (selecting a previously accepted value by deterministic identity), which is exactly P3's model — not resumption, resurrection, continuation or inheritance of private state. The verified interpretation (AR-EMR-FC-REVIEW-EVIDENCE-01.md, AR-D2) is reconfirmed against the verbatim text. C-1 satisfied |
| P4 | Provider Memory is the sole authoritative RECOVERY source; trace artefacts, replay envelopes, execution buffers and transient runtime state are not authoritative for recovery | The journal is never a recovery source (C-3). No ADR-0162 or recovery behaviour may be built on it. S-2 assessment must keep this separation explicit |
| P9 | Continuity lattice; "No recognised memory surface is currently Replay-Survivable until ADR-0111 carriage is populated during promotion"; continuity "derives from substrate durability + identity carriage + retention declaration — never assigned by fiat" | S-1 may claim Execution-Only continuity only. Any Replay-Survivable claim requires S-2 plus ADR-0111 carriage — never inferred from the existence of the journal |
| P10 | Execution-Unique Identity governs Restore, Attribution and Execution Isolation; Replay-Deterministic Identity governs Replay and Equivalent-Run Selection | The recommended selection identity (D3.3) is the replay-deterministic subset of the record identity. The executor-instance anchor remains an execution-isolation (execution-unique) concern only and is not proposed as the replay identity — consistent with Q1's binding condition |

**No ADR-0113 binding provision prohibits the adopted interpretation.** Conditions C-1..C-4 are satisfiable under the proposed architecture. No conflict requiring a stop under instrument §18 was found.

### ADR-0162

Execution-memory replay and Runtime Resilience recovery remain separately governed (review instrument §6; ratification lineage). The journal is not a checkpoint, rehydration source or recovery identity; EMR-II proposes no checkpointing, rehydration, recovery-budget or WS-5 reopening. Boundary preserved.

**Gate EMRII-O10 PASS.**

---

## EMRII-D12: Authority Implementation Recommendation and Draft Commission

### Recommendation

1. **EMR-II read-side implementation should proceed as a separately gated commission**, staged:
   - **EMR-II-A (recommended first stage):** same-process journal-backed replay via option R-A (explicit journal carriage) with R-B (identity-chain derivation) as the implementation-opening verification item; certified-surface request limited to `replay_contract.py` (additive `ReplayContext` field) and `replay_harness.py` (post-admissibility consumption point + reuse provenance); acceptance scope EMJ-R01..R12 + E2E-J1..J6 with explicitly recorded same-process limitation.
   - **EMR-II-B (separately commissioned):** S-2 durable storage for cross-process/restart replay, assessed against ADR-0113 P2/P4/P9/P10 before any Replay-Survivable claim.
2. **The synthesised replay identity model is frozen.** No proposal touches `replay:{scena_id}:{hash}` identity synthesis.
3. **No durability claim** may accompany EMR-II-A acceptance.
4. The first implementation-opening task must verify whether authored execution snapshots carry the original execution identity in `identity_chain.execution_identity_events` (R-B viability).

### Draft commission (PROPOSAL ONLY — UNISSUED, requires Authority issue)

**AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-REPLAY-IMPLEMENTATION-01** — a bounded, certified-surface-gated commission covering: acceptance of this opening assessment; authorisation of the two EMR-II-A surfaces; the R-A/R-B sequencing; the D4 governance re-entry contract; the D5 failure-semantics matrix; EMJ-R01..R12 and E2E-J1..J6 as mandatory; the D10 regression populations as integration gates; XM8 drift-ledger and separate re-freeze obligations; EMR-II-B/S-2 reserved; ADR-0113 C-1..C-4 and ADR-0162 exclusions restated; all thirteen standing pauses; no remote push.

---

## Opening Acceptance Gates — Summary

| Gate | Requirement | Result |
|---|---|---|
| EMRII-O01 | EMR-I acceptance recorded | PASS (instrument Part A; EMRI-IMPLEMENTATION-EVIDENCE-01.md) |
| EMRII-O02 | EMR-I preservation verified | PASS (EMRI-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md, 12/12) |
| EMRII-O03 | Current replay architecture inventoried | PASS (EMRII-D2) |
| EMRII-O04 | Stable replay identity assessed | PASS (EMRII-D3) |
| EMRII-O05 | S-1/S-2 boundary established | PASS (EMRII-D6) |
| EMRII-O06 | Governance re-entry contract specified | PASS (EMRII-D4) |
| EMRII-O07 | Missing-record failure semantics specified | PASS (EMRII-D5) |
| EMRII-O08 | Certified-surface schedule prepared | PASS (EMRII-D7) |
| EMRII-O09 | Existing replay tests inventoried | PASS (EMRII-D10) |
| EMRII-O10 | ADR-0162 boundary preserved | PASS (EMRII-D11) |
| EMRII-O11 | No unauthorised implementation | PASS (read-only assessment; zero behavioural modification; zero replay-surface modification) |
| EMRII-O12 | Decision-ready implementation recommendation returned | PASS (EMRII-D12 + draft commission proposal) |

**EMR-II OPENING ASSESSMENT: 12/12 GATES PASS.**

## Final Posture

- EMR-II opening: COMPLETE, decision-ready recommendation returned.
- EMR-II behavioural implementation: NOT PERFORMED, remains Authority-reserved.
- Replay surfaces: UNTOUCHED (pins `c9d33b09…` / `0903ab46…` unchanged; no edit of any pinned file this assessment).
- Journal module: UNTOUCHED since EMR-I acceptance (`7ec23744…`, EMRI-2 preserved).
- EMR-I: implementation accepted; preservation executed and recorded; final preservation acceptance remains Authority-reserved per D-8.
- S-2: RESERVED. S-3: REJECTED. ADR-0113: authoritative, unamended. ADR-0162: boundary preserved.
- WS-5: CLOSED. WS-6 / WS-7: NOT OPENED. Thirteen standing pauses: IN FORCE.
- Remote push: NOT PERFORMED, NOT AUTHORISED.

End of EMR-II Opening Evidence — 01.
