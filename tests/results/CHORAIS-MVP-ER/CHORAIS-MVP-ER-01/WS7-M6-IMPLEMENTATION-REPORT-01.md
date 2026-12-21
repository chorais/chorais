# WS7-M6-IMPLEMENTATION-REPORT-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS7-M6-EVIDENCE-INTEGRITY-AND-REPLAY-IMPLEMENTATION-COMMISSION-01
**Workstream/Milestone:** WS-7 / W7-M6 — canonical error and termination replay, governance evidence, journal integrity, RQ-5 compatibility, W7-M7 readiness
**Authority:** figurativelycthulhu — **Executor:** Zed (FM-M7 Fugue-Fast)
**Programme/Tranche:** Chorais MVP Execution Realisation / CHORAIS-MVP-ER-01
**Starting HEAD:** `acdef99a10aa85cfc6eecb288f95d2313a87b982`
**Status:** IMPLEMENTATION COMPLETE — GREEN requested
**Production-conformance methodology:** FM-M9 (production-surface classification recorded per deliverable)

---

## D01 — Opening and Certified-Surface Compliance

Entry verification is recorded in `WS7-M6-ENTRY-VERIFICATION-REPORT-01.md` (IMP01..IMP16, **16/16 PASS**; committed alongside this report at the W7-M6 implementation commit). Recap of binding positions:

* Starting HEAD `acdef99a` attributed; tracked tree clean at entry.
* XM8 manifest `tests/fixtures/mvp/lockdown_manifest.json` independently verified: SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, X.M.8, LOCKED. No re-freeze, no membership change, no M7 re-pin.
* Sixteen pre-attributed discrepancies reconciled at entry (14 WS-7 + `persona_executor.py` + `institutional_provenance.py` W7-M5-attributed); zero unexplained.
* M7 and DS18 preservation failures attributed at entry (never-fix / W7-M5-attributed); x7t fixture correction already executed under Instrument 2.
* Pause #6: NOT triggered. No provider-transport, provider-adapter or admission-path edit was made or required.

**Certified surfaces — post-edit position (only two surfaces required edits; all edits additive):**

| Surface | Pre-edit digest (head) | Post-edit SHA-256 | Modifications |
|---|---|---|---|
| chorais/runtime/replay_contract.py | `7dfacc7d9b26…` | `4ed52378d0fad8ef68cb37ae080e479538ed3444321d6f0c9e10832e53f41da7` | Additive `ErrorTerminationSelection` frozen dataclass; additive `error_termination_selection` carriage field; `__post_init__` extended to at-least-one-of-three (existing two-selection constructions unchanged) |
| chorais/runtime/replay_harness.py | `20583ffe61de…` | `0a38fbc49a962fb594f143f8e801bc4496f5e85e9226ed8781be92c990167780` | Additive third carriage dispatch branch in `run()` (before accepted-output path); new `_run_error_termination_replay` reusing `_journal_failure_exit` |
| chorais/runtime/accepted_output_journal.py | — | `0f26bf159976…` (unchanged, W7-M5 digest) | None — existing `lookup_error_termination` / `verify_error_termination_integrity` / `reconstruct_error_termination` / `error_termination_sequence` APIs were sufficient |
| chorais/runtime/trace_governance.py | — | `7dc3013aa5aa…` (unchanged) | None — governance correlation satisfied by existing revalidation + payload governance evidence |
| chorais/runtime/institutional_provenance.py | — | `8f4dbe69c353…` (unchanged, W7-M5 digest) | None — no provenance-chain object on error-termination records (integrity is payload-digest based) |
| chorais/runtime/stage_executor.py | — | `46c21b2e48df…` (unchanged, W7-M5 digest) | None — **assessment-only confirmed**: no modification required; the recorded production-side stage-identity sourcing inconsistency remains a documented qualification per CQ-5 |

Zero restricted-surface edits (provider transports, registry stewardship, grammar/parser, tool machinery, retry/recovery, routing selection, CCE, unrelated EMR records). Zero product-source files beyond the two granted surfaces.

## D02 — ErrorTerminationRecord Replay Contract

The accepted schema `ws7-error-termination:1.0` is consumed through the **actual accepted replay-harness entry point**: `replay_scena(...)` → `ReplayOrchestrator.run()` → carriage dispatch → `_run_error_termination_replay` (`replay_harness.py:1342`). The mandatory consumption sequence is implemented in order: refusal check → selection lookup → execution-isolation verification → record-integrity verification → schema-version verification → verbatim reuse. Journal lookup alone does not satisfy the path: lookup, isolation, integrity, schema verification and reconstruction all execute inside the harness before the result is published.

## D03 — Replay-Harness Integration

`AcceptedOutputCarriage` gains `error_termination_selection: ErrorTerminationSelection | None`. The selection mirrors the journal identity tuple minus `execution_id` (fixed by the carriage handle — same convention as `AcceptedOutputSelection` and `CollectiveOutcomeSelection`). `__post_init__` enforces at-least-one-of-three selections (fail-explicit; all-None construction raises `ValueError` — verified by fixture). Dispatch precedence in `run()`: error-termination branch (new) before collective-outcome and accepted-output branches; existing two branches and their tests are byte-for-byte unaffected (98 legacy replay/EMR tests verified passing immediately post-edit).

## D04 — Governance Replay Separation

Historical and current governance remain distinct. Current governance revalidation (admissibility + restart + lowering) executes in `run()` BEFORE carriage dispatch; a current refusal exits with `replay.journal.governance_refused`, `admissibility_allowed=False`, `final_outcome=FAILED`, and the recorded evidence is neither consumed nor published (F08, NEG09). The record's own `governance_disposition` is preserved verbatim as historical evidence; current revalidation is evidenced separately by payload flags (`governance_revalidated=true`). No historical decision is rewritten (F07, F28, NEG09). The `GovernanceEvidenceRecord` (W7-M1) contract remains compatible (F28).

## D05 — Error and Causal Reconstruction

Canonical runtime error code, original diagnostic code, origin subsystem, severity, execution/stage/invocation identity and causal-chain reference are carried **verbatim** from the stored record into the reuse payload — never re-resolved, re-classified or fabricated (F01–F06, F10, F11). Absence of optional evidence is carried as explicitly absent: `original_code_absent_reason` semantics preserved with the XOR guard intact (F07/F28-style payloads constructable only with an explicit absence reason — NEG07/NEG08 builders enforce). Nested causal chains are represented by multiple records under one `(stage, invocation)` scope distinguished by `event_kind` + `event_sequence`; exact causal references verified (F04). Unavailable mandatory evidence fails closed: missing stage identity is rejected (F19, NEG06) — the M3 non-fabrication guard is preserved and remains executable (X7T-AC07 safeguard test still passing).

## D06 — Transition and Termination Evidence

Termination kind and reason are preserved verbatim (`terminate_error` / `terminate_success` / `next_stage`); the closed vocabulary guard remains binding (NEG08: `termination_kind="restart"` → typed `ValueError`). Transition-selection evidence (`transition_reference`, `effective_priority`, `selection_reason`) is reconstructed identically (F09, F25, F26 — same selection reason and same effective priority). M4 priority evidence preserved (F26). Valid collective deadlock is NOT converted into an execution error (F12: DEADLOCK outcome maps to SUCCESS with `replay.journal.collective_outcome_reuse`).

## D07 — Journal Identity and Integrity

Journal identity tuple `(execution_id, stage_id, invocation_index, event_kind, event_sequence)`; deterministic addressing via `event_sequence`. Integrity verification recomputes the stored payload digest against the stored `record_digest` inside the harness. Same-record idempotency preserved (F14: replayed twice, identical evidence). Conflicting record identity rejected (`JournalConflictError`, F15/NEG03). Tampered payload rejected (integrity failure, F16/NEG02). Missing record rejected with explicit typed absence ladder (F17/NEG04: `…_sequence_mismatch` / `…_kind_mismatch` / `…_invocation_mismatch` / `…_stage_present` / `…_missing_record`). Cross-execution mismatch rejected by defence-in-depth isolation verification (`replay.journal.execution_isolation_mismatch`, F18/NEG05). Record digests are recorded per-fixture in `WS7-M6-FIXTURES/manifest.json`.

## D08 — RQ-5 Compatibility Assessment

**Verdict: RETAIN AS LEGACY CONTRACT** (fixture F31, evidence `F31-rq5-verdict.json`).

* Consumers inventoried: definition + storage in `accepted_output_journal.py`; write-side journaling at `stage_executor.py`; replay populations `tests/unit/test_ws6c_emr_collective_replay.py`, `test_ws6d_d4a_weighted_agreement.py`, `test_emr_accepted_output_journal.py` — all pass in targeted regression.
* Accepted WS6-C replay promises remain active and untouched by W7-M6 (no `CollectiveResultRecord` surface modified).
* Journal round-trip with verified integrity demonstrated (F31: `integrity=True; roundtrip_decision='ship'`).
* `RETAIN AND IMPLEMENT` was not selected because the commission authorised assessment, not implementation; `RETIRE` was not selected because retirement would risk invalidating accepted WS6-C contracts with no evidenced consumer demand.
* No legacy replay capability was retired by W7-M6.

## D09 — W7-M6-AC01..AC24 Acceptance Matrix — 24/24 PASS

| Gate | Requirement | Evidence | Result |
|---|---|---|---|
| AC01 | ErrorTerminationRecord consumed by actual replay harness | `_run_error_termination_replay` via `replay_scena` → `run()`; F01–F06, F09–F11, F13, F25–F26 | PASS |
| AC02 | Record schema version verified | F13 (versioned schema valid); NEG01 (unsupported version → schema mismatch) | PASS |
| AC03 | Canonical error identity preserved | F01 (same canonical identity) | PASS |
| AC04 | Original diagnostic identity preserved | F02 (same original diagnostic identity) | PASS |
| AC05 | Origin subsystem preserved | F03 (stage attribution + origin) | PASS |
| AC06 | Causal chain reconstructed | F04 (exact causal references) | PASS |
| AC07 | Severity preserved | F11 (critical governance error terminal classification) | PASS |
| AC08 | Handling disposition preserved | F05 (handled), F06 (unhandled) | PASS |
| AC09 | Termination kind and reason preserved | F06, F10, F12; NEG08 (closed vocabulary) | PASS |
| AC10 | Transition-selection evidence preserved | F09, F25, F26 | PASS |
| AC11 | Historical governance evidence preserved | F07, F28 | PASS |
| AC12 | Current governance revalidation enforced | F08, NEG09 (reuse blocked) | PASS |
| AC13 | Journal digest verified | Per-fixture `journal_digest` recorded; F16/NEG02 tamper rejected | PASS |
| AC14 | Same-record idempotency preserved | F14 | PASS |
| AC15 | Conflicting record rejected | F15, NEG03 | PASS |
| AC16 | Tampered record rejected | F16, NEG02 | PASS |
| AC17 | Missing record rejected | F17, NEG04 | PASS |
| AC18 | Cross-execution identity mismatch rejected | F18, NEG05 | PASS |
| AC19 | Zero provider/tool calls | F21 (provider spy), F22 (tool spy) | PASS |
| AC20 | Zero Registry/CSP rediscovery | F23 (registry spy), F24 (CSP spy) | PASS |
| AC21 | Legacy EMR and collective-outcome replay compatible | F29 (legacy accepted-output), F30 (WS6-D collective-outcome); `test_ws6c_emr_collective_replay` + `test_emr_*` populations pass | PASS |
| AC22 | RQ-5 compatibility assessment complete | F31; D08 verdict RETAIN AS LEGACY CONTRACT | PASS |
| AC23 | Targeted regression and governance compatibility pass | 2,451P/3F attributed + 235P/18F attributed + fixture runners 41/41, 16/16, 16/16 (D13) | PASS |
| AC24 | XM8/M7 drift fully attributed | 18/18 members attributed (D13); zero unexplained | PASS |

## D10 — W7-M6-F01..F32 Fixture Evidence — 32/32 PASS

Executed by `WS7-M6-FIXTURES/WS7-M6-FIXTURE-RUNNER-01.py`; full per-fixture records (test function, evidence class, expected/actual, execution refs, governance disposition, provider identity, journal digest, provider-call count, exit status, typed result, error classification, production-conformance classification, PASS/FAIL) are in `WS7-M6-FIXTURES/manifest.json` with per-fixture evidence JSON files.

Highlights: F01–F06 identity/handling/termination preservation; F07/F08 historical-vs-current governance separation; F12 deadlock-not-error; F13 schema validation; F14 idempotency; F15/F16/F17 conflict/tamper/absence; F18 execution isolation; F19/F20 fail-closed absence semantics; F21–F24 spy-enforced zero-call/zero-rediscovery replay (artifact registry resolutions exactly 1 effective_ir + 1 rge — lookup only); F25/F26 transition/priority evidence; F27 W7-M5 model-attribution carriage verbatim (`gpt-5.3` preserved, zero resolution); F28 M1 governance-evidence separation; F29/F30 legacy compatibility; F31 RQ-5 verdict; F32 fresh-process production CLI run + recorded replay, exit 0/0, identical digests.

All 32 fixtures contain executable assertions. F31 records an assessment verdict, not an implemented pathway claim.

## D11 — W7-M6-NEG01..NEG12 Negative-Path Evidence — 12/12 PASS

Each negative path asserts a specific typed failure: NEG01 unsupported record version → `…_schema_mismatch`; NEG02 tampered digest → integrity failure; NEG03 conflicting identity → `JournalConflictError`; NEG04 missing record → typed absence classification; NEG05 cross-execution mismatch → `replay.journal.execution_isolation_mismatch`; NEG06–NEG08 builder `ValueError`s (missing stage identity, invalid canonical error identity, invalid termination classification); NEG09 governance-refusal bypass → reuse blocked; NEG10 provider reinvocation attempt → blocked by design (spy); NEG11 Registry rediscovery attempt → blocked by design (spy); NEG12 historical evidence substitution → impossible (isolation + idempotency).

## D12 — Legacy Compatibility

Legacy EMR accepted-output replay (F29), WS6-D collective-outcome replay (F30), RQ-5 collective-result contract (F31) and production CLI recorded replay (F32) all verified compatible with zero behavioural change to existing replay pathways. Existing replay unit populations (`test_emr_replay_reuse.py`, `test_emr_accepted_output_journal.py`, `test_ws6c_*`, `test_ws6d_*` — 98 tests verified immediately post-edit) confirm no regression to accepted contracts.

## D13 — Targeted Regression and XM8 Drift

* **W7-M6 fixture runner:** 44/44 PASS (F01..F32 + NEG01..NEG12).
* **Targeted unit selection** (accepted_output / provenance / institutional / ws7 / ws5a|ws5b|ws5c / ws3 / ws6 / persona_provenance / governance / replay_hub / emr / x7t / replay_harness / replay_contract): **2,451 passed, 3 failed, 1 skipped, 97 subtests passed** in 196.10s. The 3 failures are the exact attributed set expected at entry: (1) M7 `test_exempt_surfaces_byte_identical_to_post_m7_baseline` (never-fix; reports `stage_executor.py` post-W7-M5 digest `46c21b2e…` vs M7 baseline — W7-M6 made NO stage_executor edit); (2) `test_persona_executor_amendment_recorded` M7 pin (`12490bbe…` vs `f07bb2e6…` — W7-M5-attributed, NO re-pin); (3) DS18 stale-manifest constant (never-fix). No other failures.
* **`tests/mvp` full:** **235 passed, 18 failed** — all 18 are XM8 lockdown digest subfailures: the 16 previously attributed members + **2 new members attributed to W7-M6** (`chorais/runtime/replay_contract.py`, `chorais/runtime/replay_harness.py`). Zero unexplained drift.
* **MVP-R1 fixture runner:** run 1: 40/41 — `R1-NEG11` FAIL **attributed**: the adapter's shared concurrent `invocation_count` ordinal in `provider_metadata` is nondeterministic across processes (rotated assignment among concurrently dispatched members); when two deterministic CLI runs happen to produce identical ordinals, the substituted execution_result is structurally indistinguishable and replay legitimately succeeds — F20 itself records this exact qualification ("deterministic identical executions produce identical evidence — substitution structurally indistinguishable, not a gap"). Attribution evidence: NEG11 flipped to PASS on an identical-code rerun (41/41) and on a pristine-HEAD throwaway worktree (41/41); run-1 evidence preserved. No W7-M6 behavioural change is implicated (W7-M6 edited only the error-termination replay dispatch). Run 2: **41/41 PASS**. MVP-R2 runner: **16/16 PASS**. R29 runner: **16/16 PASS** (including F16 governed live gemma4:12b).
* Full unit suite NOT run — next mandatory full suite remains W7-M7 per §12.

**XM8/M7 position: LOCKED at 405 members; drift ledger 16 prior + 2 new W7-M6 members = 18 attributed, zero unexplained; no re-freeze; no M7 re-pin; no manifest change.**

## CQ-4 — Tool-Stage Journal/Replay Compatibility Assessment

**Verdict: COMPATIBLE WITH ADDITIVE EXTENSION.** The W7-M6 replay architecture (selection-typed carriage → journal lookup → integrity/isolation/schema verification → verbatim reuse → zero-call assertion) accommodates tool-stage records without changing accepted tool-execution semantics. The outstanding gaps are journalling-side (tool-stage accepted-output journalling absent; tool-stage provider evidence absent from the CLI envelope's provider-resolution hash) and remain **successor-owned per CQ-4/D-8 of the commission** — no tool-stage journalling behaviour was implemented or authorised by W7-M6. A separate EMR implementation commission can reuse the additive `*_Selection` + `_run_*_replay` pattern established here.

## D14 — Residual Qualifications and W7-M7 Dependencies

| Qualification | Disposition | Owner |
|---|---|---|
| Prompt-seam model attribution (`request_resolved`/`effective_wire` unavailable) | Recorded evidence limitation; closing requires provider-path change + Pause #6 exception | Separate authority |
| Production-side stage-identity sourcing inconsistency (`stage_executor.py` positional vs `request.stage_id`) | Recorded evidence-carriage qualification; non-fabrication guard CORRECT | Separate certified-surface grant |
| RC-WS5A-TOOL-BINDING-01 (plain-CLI dotted provider binding) | Outside W7-M6; grammar boundary preserved | Separate commission |
| Tool-stage journal/replay (C10) | COMPATIBLE WITH ADDITIVE EXTENSION; gaps successor-owned | EMR successor commission |
| Model-level authorisation | Separate governance obligation; attribution ≠ authorisation preserved | Governance design authority |
| MVP-R1 NEG11 adapter-ordinal nondeterminism | Attributed (fixture/environmental); `invocation_count` concurrency variance already recorded by MVP-R2 F14; no code change made | Recorded for successor assessment |
| R-29 | Implementation evidence preserved (F27); concern closure RESERVED per CQ-1 | Separate Authority closure determination |

**W7-M7 dependencies:** the next mandatory full-unit suite run is W7-M7; no parser-regeneration cycle was required by W7-M6. All W7-M1..M5 populations verified compatible.

## D15 — Final Milestone Recommendation

**GREEN / CONTINUE.** W7-M6 delivered the commissioned evidence-integrity and replay architecture within its certified-surface grant: actual replay-harness consumption of `ErrorTerminationRecord` (AC01..AC24: 24/24), fixtures F01..F32 (32/32), negative paths NEG01..NEG12 (12/12), governance replay separation, journal integrity, RQ-5 verdict (RETAIN AS LEGACY CONTRACT), CQ-4 verdict (COMPATIBLE WITH ADDITIVE EXTENSION), zero restricted-surface edits, zero unexplained XM8 drift, all thirteen standing pauses binding, Pause #6 not triggered, FCQR unchanged (R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED).

**STOPPED before W7-M7.** W7-M7 requires separate Authority progression.
