# EMRII-A IMPLEMENTATION EVIDENCE 01

## EMR-II-A Same-Process Accepted-Output Replay — Consolidated Implementation Package (EMRII-A-D1..D12)

Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Work unit: EMR-II-A (read-side, same-process journal-backed replay)
Executor: Zed
Date: 2026-12-16
Execution model: FM-M7 Fugue-Fast (one consolidated implementation cycle, governance-bounded)

Governing instruments:

- AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-OPENING-ACCEPTANCE-01
- AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-READ-SIDE-REPLAY-IMPLEMENTATION-01
- AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-IMPLEMENTATION-CONTINUATION-01

All three instruments are recorded verbatim in `.fugue/history/CHORAIS-MVP-ER/programme-history/`.

Fugue-Fast note: per the commission §11 discipline, opening verification, implementation, tests, preservation checks and recording were consolidated into one bounded cycle. No Authority-reserved decision was self-granted. Intermediate reports are consolidated here.

---

## D1 — Opening Baseline and R-B/R-A Selection Record

### D1.1 Opening verification (commission §2)

| Item | Result |
|---|---|
| Repository HEAD | `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged through the cycle; no commits made) |
| Working-tree state | Dirty estate fully attributed: pre-existing uncommitted changes are the accepted WS/EMR implementation baselines; the ONLY new behavioural changes this cycle are the two authorised surfaces (D2). No unrelated working-tree changes introduced. |
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035`, membership 398 — recomputed before editing, unchanged after (§D9) |
| Commission surface pins | `replay_contract.py` `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010`; `replay_harness.py` `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` — both recomputed and verified pre-edit |
| EMR-I journal integrity | `chorais/runtime/accepted_output_journal.py` (unpinned) `7ec23744…` untouched; EMR-I suite 24/24 PASS pre- and post-cycle |
| Permitted surfaces confirmed | Exactly `replay_contract.py` + `replay_harness.py` + additive tests/fixtures; all excluded surfaces confirmed unmodified (§D2.4) |

### D1.2 R-B verification (mandatory first step)

R-B required the original execution identity to be recoverable from `identity_chain.execution_identity_events` such that journal selection is unambiguous. Verified against current source:

- **Journal side**: the EMR-I acceptance boundary (`stage_executor.py`, `_emr_journal_accepted_output`, ~:1000) records the journal `execution_id` as `str(context.trace_id)` — the canonical authored execution identifier of the original execution.
- **Identity-chain side**: `admissibility.py` `_build_runtime_identity` (:2312) sets the runtime identity to the CONSTANT `effective_execution_identity="runtime.service.default"`. There are zero `transfer_ownership` / `set_effective_execution_identity` call sites outside `admissibility.py` in the runtime — no authored execution identity is ever written into the runtime identity chain.
- **Provenance side**: `provenance_chain.py` `_build_identity_chain` (:337–347) derives `execution_identity_events[0].identity.id` from that same constant.

**Conclusion**: the identity chain carries a constant, not the original execution identity. It therefore FAILS two R-B acceptance conditions (commission §2): (a) "Identity is attributable to the correct execution" — the chain cannot attribute any record to the execution that produced it; (b) "Multiple same-Scena executions remain distinguishable" — a constant cannot distinguish repeated executions of the same Scena.

**Determination**: R-B DISQUALIFIED on verified identity evidence. R-A (explicit journal carriage) ADOPTED, per the opening acceptance §4 fallback rule. The continuation direction (§1) subsequently confirmed this disposition: R-B rejected, R-A adopted. No frozen identity model was modified.

### D1.3 R-A selection compliance

R-A was selected without further Authority round-trip, as permitted by commission §2 ("A compliant R-A implementation does not require another Authority round-trip"). The continuation direction confirmed this selection before implementation.

---

## D2 — Certified-Surface Implementation Report

### D2.1 Permitted surfaces modified

Exactly two behavioural surfaces were modified, per commission §3:

| Surface | Pre-change pin | Post-change digest | Authorised work performed |
|---|---|---|---|
| `chorais/runtime/replay_contract.py` | `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010` | `cf42c3856e2bcea32637cbb7c75f2e4bc06d069523d95ff8edada69c71d2332d` | Additive journal carriage + compatible failure representation |
| `chorais/runtime/replay_harness.py` | `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` | `21e5a3afdabd95c6790bd0dad678463ec7b85f0a5b87c00a2006ba534d399d05` | Post-admissibility journal consumption and reuse provenance |

### D2.2 `replay_contract.py` changes

- `AcceptedOutputJournal` import is **TYPE_CHECKING-only** — no runtime dependency of the replay contract on the journal module; the import line is the contract's ONLY journal-module reference.
- New frozen + slots dataclasses added after `ReplayContext`: `AcceptedOutputSelection` (deterministic selection dimensions, §D3) and `AcceptedOutputCarriage` (journal handle + selection + isolation guard).
- `ReplayFailureType.JOURNAL_REUSE_FAILURE` enum member added (narrow, backward-compatible; failure classification §D5).
- **NO fields added to `ReplayContext` or `ReplayResult`** — the canonical-JSON replay-context hash and the replay golden corpus are untouched.

### D2.3 `replay_harness.py` changes

- Trailing `accepted_output_carriage` field on `ReplayOrchestrator` (default `None`) and keyword-only `accepted_output_carriage=None` parameter on `replay_scena(...)` — journal-backed replay is an explicitly selected mode (commission §4).
- Journal-mode branch positioned **after the restart/lowering phases and after governance admissibility evaluation**, before `_provider_defaults`.
- New helpers: `_run_journal_backed_replay` (consumption contract), `_journal_failure_exit` (explicit failure exit using existing `ReplayFailure`/diagnostic conventions), `_classify_journal_absence` (absence classification using ONLY the journal's public `records()` accessor — the replay surface never touches journal internals), `_type_tokens` (structure evidence without leaking payload values into diagnostics).
- One import addition: `OperationalEvent` added to the existing `replay_contract` import block — required for reuse-event construction (~:747) and imported from `replay_contract`, not from the journal module. Harness contains ZERO references to `accepted_output_journal` (enforced by the amended EMJ-W12 invariant (ii)).
- Reuse provenance (EMJ-R09/R10): a distinct `OperationalEvent(kind="accepted_output_reuse", ...)` is appended to the operational chain, carrying identity/integrity/provenance payloads and explicit flags (`reuse=true`, `governance_revalidated=true`, `provider_reinvocation=false`); the provider chain retains the ORIGINAL events — nothing was invoked.

### D2.4 Excluded surfaces — zero modification confirmed

`runtime_loop.py`, `runtime_classes.py`, `stage_executor.py`, `persona_executor.py`, `accepted_output_journal.py`, `natos/execution_identity.py`, provider adapters/transports, Chord grammar/parser and the XM8 manifest: all untouched. No stop condition was triggered (commission §13).

### D2.5 EMJ-W12 clause (c) amendment (FLAGGED FOR AUTHORITY RATIFICATION)

The continuation direction §2 permitted amendment of the EMJ-W12 clause (c) only as a test-contract clarification consistent with the accepted EMR-I interface, without weakening the assertion or expanding the journal's public API. Executed in `tests/unit/test_emr_accepted_output_journal.py` (~:500–600) with an explicit supersession comment naming the EMR-II-A commission. New invariants:

1. `replay_contract.py`'s ONLY journal-module reference is the exact `if TYPE_CHECKING:` guarded import line (verified by backward scan; a fixed-window check was insufficient because comment lines intervene).
2. `replay_harness.py` contains ZERO journal-module references.

The EMR-I suite passes 24/24 post-amendment. This amendment is a test-contract clarification: it narrows how the interface constraint is asserted (import-surface containment), it does not weaken the original prohibition or expand the journal API. Recorded here and flagged for Authority ratification in D12.

---

## D3 — Replay Identity and Journal-Selection Contract

- **Selection dimensions**: the accepted deterministic dimensions from the opening acceptance §3, reconciled with the EMR-I identity tuple: `(scena_id, stage_id, invocation_index, persona_name, persona_version, input_hash, schema_identity)`. Scena identity is contributed by the replay context; the remaining six dimensions are carried in `AcceptedOutputSelection`.
- **Excluded from selection**: the EMR-I `execution_id` and the process-local `executor-instance` anchor are NOT replay-selection identity (opening acceptance §3: the process-local executor-instance anchor SHALL NOT become the replay identity). The record's original `execution_id` is used solely as an isolation cross-check (`record.execution_id != carriage.journal.execution_id` → `replay.journal.execution_isolation_mismatch`) and as provenance evidence.
- **Frozen replay identity unchanged**: `replay:{scena_id}:{effective_ir_hash[:8]}` (`_reconstruct_identity`, ~:611) is untouched and is NEVER used as a journal lookup key. No new frozen identity model was introduced.
- **Deterministic lookup**: selection is a pure tuple match against the journal's records via the public accessor; ambiguous outcomes are classified, never resolved silently (§D5).

---

## D4 — Governance Re-entry Evidence

- **Consumption point**: journal consumption occurs strictly AFTER the existing per-replay `evaluate_admissibility` evaluation (RuntimeAdmissibilityEngine pathway remains authoritative; no new governance engine).
- **Refusal path**: current-governance refusal produces the `replay.journal.governance_refused` diagnostic with `admissibility_decision: false` / `failure_type: JOURNAL_REUSE_FAILURE` mismatch evidence, exits through `_journal_failure_exit`, and publishes NO accepted output.
- **Refusal scenario verified end-to-end** (EMJ-R08 / E2E-J5): an identity-drift chain (ownership reason `owner_inactive`, execution reason `identity_invalid`, restart_count=0, lowered=false) causes `evaluate_admissibility` to return `allowed=False` with code `RESTART_AUTHORIZATION_LEVEL_CHANGED`; the journal refusal path is taken — a previously accepted output does not confer present execution authority.
- **ADR-0113 conditions C-1..C-4**: C-1 deterministic identity-based selection (§D3); C-2 execution-private facility (EMR-I journal unchanged); C-3 no checkpoint or recovery use (none introduced; ADR-0162 excluded); C-4 governance revalidation on replay re-entry (this section). ADR-0113 remains authoritative and unamended.

---

## D5 — Failure and Compatibility Matrix

All journal-mode failures use existing failure conventions (`ReplayFailure`, provider-diagnostic codes) plus the single new backward-compatible `ReplayFailureType.JOURNAL_REUSE_FAILURE`. Absence classification (`_classify_journal_absence`) orders partial matches by identity dimension: stage/invocation/persona/input → persona-version → schema → execution-plan (input identity) → fully missing.

| Condition (commission §7) | Required behaviour | Implemented code |
|---|---|---|
| Missing record | Explicit journal-reuse failure | `replay.journal.missing_record` |
| Conflicting records | Explicit failure | `replay.journal.conflicting_records` |
| Persona-version mismatch | Explicit incompatibility failure | `replay.journal.persona_version_mismatch` |
| Schema mismatch | Explicit incompatibility failure | `replay.journal.schema_mismatch` |
| Execution-plan (input identity) mismatch | Explicit incompatibility failure | `replay.journal.execution_plan_mismatch` |
| Corrupted record / integrity failure | Explicit integrity failure | `replay.journal.integrity_mismatch` |
| Record belonging to another execution | Explicit isolation failure | `replay.journal.execution_isolation_mismatch` |
| Governance refusal | Existing admissibility failure surfaced in journal mode | `replay.journal.governance_refused` |
| Failed/refused original output | Structurally absent from the journal (EMJ-W10/W11 write-side exclusion) — never eligible for reuse | (write-side, unchanged) |

- **No silent fallback**: journal-backed replay never falls back to outcome simulation or provider regeneration when a required record is missing; it fails explicitly.
- **Simulation remains distinct**: outcome-only simulation remains a separate, explicitly selected behaviour; with carriage `None` the historical replay path is unchanged (EMJ-R11/R12).

---

## D6 — EMJ-R01..R12 Acceptance Matrix (12/12 PASS)

Suite: `tests/unit/test_emr_replay_reuse.py` — 17 tests; re-verified at evidence-writing time (combined EMR-II + EMR-I run: 41 passed).

| ID | Requirement | Result | Evidence |
|---|---|---|---|
| EMJ-R01 | Accepted record retrieved by identity | PASS | `test_emj_r01_accepted_record_retrieved_by_identity` |
| EMJ-R02 | Typed output reused | PASS | `test_emj_r02_typed_output_reused` |
| EMJ-R03 | Provider not reinvoked | PASS | `test_emj_r03_provider_not_reinvoked` (provider chain retains original events; no new provider events) |
| EMJ-R04 | Missing record fails explicitly | PASS | `test_emj_r04_missing_record_fails_explicitly` (`replay.journal.missing_record`) |
| EMJ-R05 | Corrupted record fails explicitly | PASS | `test_emj_r05_corrupted_record_fails_explicitly` (test-side `_records` tampering preserving the digest → `replay.journal.integrity_mismatch`) |
| EMJ-R06 | Schema mismatch fails explicitly | PASS | `test_emj_r06_schema_mismatch_fails_explicitly` (`replay.journal.schema_mismatch`) |
| EMJ-R07 | Execution-plan mismatch fails explicitly | PASS | `test_emj_r07_execution_plan_mismatch_fails_explicitly` (`replay.journal.execution_plan_mismatch`) |
| EMJ-R08 | Governance revalidation enforced | PASS | `test_emj_r08_governance_revalidation_refuses_reuse` (drift chain → `RESTART_AUTHORIZATION_LEVEL_CHANGED` → refusal, no publication) |
| EMJ-R09 | Original provenance preserved | PASS | `test_emj_r09_original_provenance_preserved` (reuse payload carries original execution/stage/invocation/persona/input/schema identity + provider/model/governance/acceptance attribution) |
| EMJ-R10 | Reuse event attributable | PASS | `test_emj_r10_reuse_event_attributable` (`accepted_output_reuse` OperationalEvent appended to the replay operational chain with the full identity payload) |
| EMJ-R11 | Existing simulation distinguished | PASS | `test_emj_r11_existing_simulation_distinguished` (simulation-plan context with carriage None follows the historical simulation path) |
| EMJ-R12 | Existing replay regression preserved | PASS | `test_emj_r12_existing_replay_regression_preserved` (carriage None → equivalent replay, SUCCESS outcome, byte-identical historical behaviour) |

No test is recorded as PASS merely because the intended implementation exists; each demonstrates the required behaviour through observable outcomes (diagnostic codes, mismatch payloads, provenance chains).

---

## D7 — E2E-J1..J6 Execution Evidence (6/6 PASS)

Same suite, `EMRReplayReuseEndToEnd` class. At least E2E-J1 exercises actual Chord-authored persona execution through the accepted canonical runtime (`run_chord` pipeline mirror, `run_mirror` + `_spy_for` imported from `tests.unit.test_ws5a_persona_e2e`), writing a real EMR-I record before replay. Journals are obtained through `journals_for_execution_id`; teardown releases executions (`release_execution(f"trace:{scena_id}")`). Component-only coverage is NOT relied upon for acceptance.

| ID | Scenario | Result |
|---|---|---|
| E2E-J1 | Accepted Chord-authored persona output reused through journal-backed replay | PASS (`test_e2e_j1_j2_accepted_structured_output_reused`) |
| E2E-J2 | Structured typed output preserved (dict/list/str types intact through journal round-trip) | PASS (same test) |
| E2E-J3 | Missing record rejected (execution without a matching accepted record fails explicitly) | PASS (`test_e2e_j3_missing_record_rejected`) |
| E2E-J4 | Corrupted record rejected | PASS |
| E2E-J5 | Changed governance refuses reuse (drift chain → refusal, no publication) | PASS |
| E2E-J6 | Existing replay without journal carriage remains compatible | PASS |

---

## D8 — Existing Replay Regression Report

Targeted populations executed this cycle (commission §9):

| Population | Result |
|---|---|
| EMR-II-A suite (`test_emr_replay_reuse.py`) | 17/17 PASS |
| EMR-I journal suite (`test_emr_accepted_output_journal.py`) | 24/24 PASS |
| Replay harness failure suites (x593 identifiers) | 5 PASS |
| Replay golden scenarios | 5 PASS + 25 subtests |
| Concurrent replay + admission replay + replay inspectors | 48 PASS |
| WS5 compatibility (dispatch, e2e, ws5b_p4, ws5c_schema, ws5c_pmr, ws5a_sf3b_cli) | 99 PASS + 4 subtests |
| WS-3 binding + persona/provenance + NATOS + execution-identity | 180 PASS + 2 subtests |
| Runtime replay engine + runtime validation | 135 PASS + 17 subtests |
| Chord sanity (`python scripts/chord-sanity tests`) | 164/164 PASS (163 baseline + the new EMR-II test file; delta attributed) |
| XM8 lockdown | 3 passed / 402 subtests; exactly 2 failed subtests = ledger rows EMRII-A-1/EMRII-A-2; **zero unexplained drift** (§D9) |

**Full unit suite deferral**: per commission §9, the complete unit suite ordinarily runs once at final EMR closure review. No unexplained regression and no broad shared-contract change occurred this cycle (the two modified surfaces are additive and the failure enum member is backward-compatible), so the deferral rule stands. An earlier full run remains available to the Authority if desired at EMR-II acceptance review.

---

## D9 — XM8 Interim Preservation Report

- **Manifest**: `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035`, membership 398 — verified unchanged. No manifest modification or automatic re-freeze executed (continuation §5).
- **Drift ledger**: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-EMR-II-REPLAY-01.md` — attributable interim rows EMRII-A-1 (`replay_contract.py`) and EMRII-A-2 (`replay_harness.py`) established before protected-file modification and reconciled after.
- **XM8 lockdown**: 3 passed / 402 subtests. The exactly-two failing subtests correspond 1:1 to ledger rows EMRII-A-1 and EMRII-A-2 (authorised drift). Unexplained drift: ZERO.
- **Untouched/unpinned**: `accepted_output_journal.py` (`7ec23744…`) and `natos/execution_identity.py` (`542c40a8…`) — no drift.

### Prepared (NOT executed) consolidated re-freeze request

Proposed instrument: `AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-XM8-REFREEZE-01` — **PREPARED ONLY; SEPARATE AUTHORITY REQUIRED; NOT EXECUTED.**

| File | Pre-change (commission pin) | Proposed re-pin (resulting digest) |
|---|---|---|
| `chorais/runtime/replay_contract.py` | `0903ab4602a4112ad00f9fc25229e94133427a813616fd05abfbd3136bee0010` | `cf42c3856e2bcea32637cbb7c75f2e4bc06d069523d95ff8edada69c71d2332d` |
| `chorais/runtime/replay_harness.py` | `c9d33b09e785439ebfc5757d715577a611fc2ebbb3f2405bac8a116fdfed1e09` | `21e5a3afdabd95c6790bd0dad678463ec7b85f0a5b87c00a2006ba534d399d05` |

Conditions for the future execution: exactly these two entries re-pinned; membership preserved at 398; recoverable pre-edit manifest copy; no intervening behavioural change; XM8 lockdown fully green post-edit; resulting manifest SHA-256 recorded; ledger rows EMRII-A-1/EMRII-A-2 reconciled and closed.

---

## D10 — S-1/S-2 Durability Boundary

- **S-1 (adopted, EMR-I)**: execution-scoped in-memory journal. This commission realises SAME-PROCESS journal-backed replay only. No Replay-Survivable or cross-restart claim is made or implied (ADR-0113 P9: Execution-Only continuity, not Replay-Survivable).
- **S-2 (durable journal)**: RESERVED, separately commissionable. Any Replay-Survivable claim requires prior assessment against ADR-0113 P2 (Provider-Memory persistence), P4 (recovery-authority separation), P9 (continuity derivation) and P10 (replay identity). Cross-execution-instance and post-restart replay remain structurally unavailable under S-1.
- **S-3 (provider conversation memory)**: remains REJECTED as the accepted-output journal substrate.
- **ADR-0162**: recovery and checkpointing remain excluded; nothing in this implementation touches recovery identity, budgets, checkpoints or rehydration. R-24/RC-WS3D-1 untouched.

---

## D11 — Residual Concerns and Successor Dependencies

1. **S-1 durability limitation**: journal-backed reuse does not survive process restarts and does not span execution instances. Durable replay is deferred to S-2 / a future EMR-II-B commission.
2. **Cross-execution-instance replay**: deferred with S-2; requires a replay-selection identity independent of process-local state (already specified in D3 — the accepted dimensions are already instance-independent; only the journal carriage mechanism is same-process).
3. **Known-stale journal docstring**: `accepted_output_journal.py`'s module docstring states EMR-II is "not wired". The module is an EXCLUDED certified surface under this commission and could not be edited; the statement is now historically stale (EMR-II-A consumes the journal through carriage, with zero import references from the harness). Recorded as known-stale; correction requires separate Authority since the module is outside the permitted surfaces.
4. **W06 model attribution qualification preserved**: the journal records `model=None` where the canonical authored execution pathway supplies no model identity; no model identifier is fabricated. Distinct from R-29 (stage-level model provenance) and R-30 (provider-identity representation); no new concern identifier allocated.
5. **EMJ-W12 clause (c) amendment** awaits Authority ratification (D2.5/D12).
6. **Full unit suite** deferred to final EMR closure review per §9 (D8 rationale).
7. **XM8 re-freeze** prepared, not executed; requires separate Authority (D9).

---

## D12 — Authority Completion Recommendation

**EMR-II-A IS RECOMMENDED FOR ACCEPTANCE**, subject to Authority reservation:

- EMJ-R01..R12: 12/12 PASS. E2E-J1..J6: 6/6 PASS (Chord-authored E2E coverage included). Targeted regression: green across all mandated populations. XM8 drift: fully ledgered, zero unexplained drift.
- Implementation confined to the two authorised surfaces; all excluded surfaces verified untouched; frozen replay identity unchanged; ADR-0113 C-1..C-4 upheld; ADR-0162 boundary untouched; governance revalidation precedes consumption; no silent regeneration anywhere in journal mode.
- **Annexed**: the prepared two-entry XM8 re-freeze request (`AUTHORITY-CHORAIS-MVP-ER-01-EMR-II-A-XM8-REFREEZE-01`, D9) — requires separate Authority issue and execution; no manifest change has been made.
- **Flagged**: the EMJ-W12 clause (c) test-contract clarification (D2.5) for Authority ratification with the acceptance disposition.
- **EMR-II acceptance remains AUTHORITY-RESERVED**; this package is the completion recommendation only.
- **Posture**: WS-5 remains CLOSED; WS-6 and WS-7 remain NOT OPENED; all thirteen standing pauses remain IN FORCE; S-2 RESERVED; S-3 REJECTED; no remote Git push; no commits (HEAD `6217047b…`); all records additive and attributable; no new `.fugue/work/` population.

End of EMRII-A Implementation Evidence.
