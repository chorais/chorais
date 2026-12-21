# WS7-M6 Entry Verification Report — IMP01..IMP16

**Commission**: AUTHORITY-CHORAIS-MVP-ER-01-WS7-M6-EVIDENCE-INTEGRITY-AND-REPLAY-IMPLEMENTATION-COMMISSION-01
**Executor**: Zed (FM-M7 Fugue-Fast)
**Authority**: figurativelycthulhu
**Programme**: Chorais MVP Execution Realisation
**Tranche**: CHORAIS-MVP-ER-01
**Report**: WS7-M6-ENTRY-VERIFICATION-REPORT-01
**Date**: 2026-12-21
**Baseline HEAD**: `acdef99a10aa85cfc6eecb288f95d2313a87b982`
**Working tree**: tracked tree clean at verification time (scratch exclusions `tmp_r2_probe_*`, `MVP-R2-FIXTURES/work/` only)

---

## Gate Matrix — 16/16 PASS

| Gate | Required evidence | Result | Evidence |
|------|-------------------|--------|----------|
| IMP01 | W7-M5 and MVP-R2 acceptance recorded | PASS | AUTHORITY-WS7-PRE-M6-REGRESSION-CHECKPOINT-ACCEPTANCE-01 (commit `acdef99a`): both milestones ACCEPTED WITH QUALIFICATIONS; qualifications recorded |
| IMP02 | Pre-M6 regression acceptance recorded | PASS | Commits `4f1e24f0` + `f74e5b1e`: WS7-PRE-M6-FULL-UNIT-REGRESSION-AND-BASELINE-RECONCILIATION-REPORT-01.md GREEN/CONTINUE; checkpoint acceptance GREEN |
| IMP03 | Current HEAD and working tree attributed | PASS | HEAD `acdef99a10aa…`; `git status --porcelain` = 0 tracked-tree entries (scratch exclusions only) |
| IMP04 | XM8 baseline independently verified | PASS | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; 405 file members; version X.M.8; status LOCKED (recomputed this session) |
| IMP05 | Sixteen attributed XM8 discrepancies reconciled | PASS | Drift ledger: 14 WS-7-attributed members + `persona_executor.py` + `institutional_provenance.py` (W7-M5-attributed). All previously attributed; zero unexplained |
| IMP06 | M7 and DS18 preservation failures attributed | PASS | M7 exempt-surface digest = never-fix attribution; persona M7 pin = W7-M5-attributed; DS18 stale-manifest constant = never-fix. No re-pin authorised or performed |
| IMP07 | x7t fixture disposition recorded | PASS | Instrument 2 executed under commit `acdef99a`: fixture `stage_id="s1"` correction applied; X7T-AC01..AC08 8/8 PASS; production-side stage-identity sourcing inconsistency remains RECORDED qualification (no production change without separate certified-surface grant) |
| IMP08 | Existing ErrorTerminationRecord contract verified | PASS | Journal inspection: schema `ws7-error-termination:1.0` (`accepted_output_journal.py:148`); frozen-slots dataclass record (`:368`) with fields `execution_id, stage_id, invocation_index, event_kind, event_sequence, record_digest, payload, record_version=1`; builder `error_termination_record(...)` (`:413`) keyword-only with closed vocabularies (event kinds `error_raised\|error_classified\|transition_selected\|termination`; handling `handled\|unhandled\|refused\|unavailable`; governance `admitted\|refused\|unavailable`; termination kinds `next_stage\|terminate_success\|terminate_error`; severities `info\|warning\|error\|critical`); canonical_error_code MUST start `runtime.`; original_error_code XOR original_code_absent_reason; termination_kind/reason only on `termination`; transition_reference only on `transition_selected`; effective_priority/selection_reason only on `transition_selected`. Payload carries `event_reference` composite identity string. Non-fabrication guard `_require_error_termination_string` (`:406`) rejects empty mandatory strings |
| IMP09 | Replay-harness entry point identified | PASS | Production replay entry `replay_scena(...)` (`replay_harness.py:1548`) → `ReplayOrchestrator.run()` (`:176`). Carriage dispatch at `:346`: currently `collective_outcome_selection` → `_run_collective_outcome_replay` (`:852`), else `selection` → `_run_journal_backed_replay` (`:549`). Verified ZERO references to `error_termination` in the harness (1832 lines) — this is the confirmed integration gap the commission closes additively |
| IMP10 | Governance replay boundary specified | PASS | Governance revalidation (admissibility + restart + lowering) executes in `run()` BEFORE carriage dispatch (ADR-0113 C-4 precedent, `:340-368`). Refusal exit: diagnostic `replay.journal.governance_refused` via `_journal_failure_exit` (`:1329`) with `admissibility_allowed=False` and `final_outcome=ScenaOutcome.FAILED`. Historical/current separation: recorded evidence carries the RECORD's `governance_disposition` verbatim (historical), while payload `flags.governance_revalidated=true` evidences current revalidation; no historical decision is rewritten |
| IMP11 | Journal identity and integrity specified | PASS | `lookup_error_termination(stage_id, invocation_index, event_kind, event_sequence)` (`:1300`) returns isolated copy or None (explicit absence); identity tuple is `(execution_id, stage_id, invocation_index, event_kind, event_sequence)` — execution_id from journal scope, so the selection carries identity MINUS execution_id (same convention as `CollectiveOutcomeSelection`, `replay_contract.py:237`). Integrity: `verify_error_termination_integrity(record)` (`:1353`) recomputes stored payload digest vs stored record_digest, False on missing. Write-side protections: scope guard, idempotent duplicate, `JournalConflictError` on conflicting payload (`record_error_termination` `:1243`). `error_termination_sequence(...)` (`:1333`) deterministic next-sequence. `reconstruct_error_termination(record)` (`:1377`) journal-side fail-explicit reconstruction (schema/digest/identity verified, deep-copied payload) |
| IMP12 | Causal-chain reconstruction specified | PASS | `causal_chain_reference` is a mandatory non-empty payload field (builder `:523`). Harness consumption SHALL carry it verbatim in the reuse-evidence payload (no fabrication, no rewriting). Nested chains are represented by multiple records under the same (stage, invocation) scope distinguished by `event_kind` + `event_sequence`; the selection's deterministic identity makes each record independently addressable; causal references remain resolved at journal level |
| IMP13 | RQ-5 compatibility assessment prepared | PASS (assessment finalised at D08) | Consumers inventoried: definition + storage in `accepted_output_journal.py` (docstring `:63-81`); write-side journaling at `stage_executor.py:1669`; test populations `tests/unit/test_ws6c_emr_collective_replay.py`, `tests/unit/test_ws6d_d4a_weighted_agreement.py`, `tests/unit/test_emr_accepted_output_journal.py`. WS6-D D6 separately introduced `CollectiveOutcomeRecord` with its own replay path. Full verdict recorded as deliverable M6-D08 |
| IMP14 | Exact certified-surface digests verified | PASS | Per-edit digests recorded at entry (SHA-256, current HEAD): `replay_harness.py` `20583ffe61de…`; `replay_contract.py` `7dfacc7d9b26…`; `accepted_output_journal.py` `0f26bf159976…` (existing W7-M5-attributed drift member); `trace_governance.py` `7dc3013aa5aa…`; `institutional_provenance.py` `8f4dbe69c353…` (existing W7-M5-attributed drift member); `stage_executor.py` `46c21b2e48df…` (assessment-only). All six confirmed XM8 members via direct key lookup in the 405-file manifest. Per-edit digest re-verification will precede each actual edit; XM8 membership + frozen-contract status recorded per surface below |
| IMP15 | Targeted regression baseline recorded | PASS | Accepted pre-M6 full-unit baseline: 11,575 passed / 4 failed (all attributed; the x7t failure is since FIXED under Instrument 2, so 3 attributed preservation failures remain expected: M7 exempt, persona M7 pin, DS18) / 12 skipped / 373 subtests / 503.58s. Targeted post-implementation populations (commission §12): W7-M1 governance evidence, W7-M2 taxonomy, W7-M3 error termination, W7-M4 routing, W7-M5 model attribution, MVP-R1 CLI replay, MVP-R2 production conformance, WS-3 binding, WS5-A/B/C, WS6-C/D, EMR journal + replay, governance/refusal, XM8 lockdown + M7 pins. Full suite NOT run for W7-M6 (next mandatory full suite = W7-M7) |
| IMP16 | No excluded implementation required | PASS | Design requires ONLY: (a) `replay_contract.py` — additive `ErrorTerminationSelection` + additive `error_termination_selection` carriage field with extended at-least-one check (existing two-selection constructions byte-identical); (b) `replay_harness.py` — additive third carriage dispatch + `_run_error_termination_replay` reusing `_journal_failure_exit`. NO journal API changes needed (lookup/integrity/reconstruct sufficient); NO `stage_executor.py` modification (assessment-only confirmed — the recorded production-side stage-identity sourcing inconsistency remains a documented qualification per CQ-5); NO `trace_governance.py` modification (governance correlation satisfied by existing `_governance_chain_from_diagnostics` + payload governance evidence); NO `institutional_provenance.py` modification (no provenance-chain object on error-termination records — integrity is payload-digest based). Zero restricted-surface edits (provider transports, registry stewardship, grammar/parser, tool machinery, retry/recovery, routing selection, CCE, unrelated EMR records): none required |

---

## Certified-Surface Schedule (pre-edit declaration)

| Surface | XM8 member | Permitted purpose (commission §7) | Planned edit class |
|---------|-----------|-----------------------------------|--------------------|
| `chorais/runtime/replay_harness.py` | YES | Error/termination replay consumption | Additive: third carriage dispatch in `run()`; new `_run_error_termination_replay` |
| `chorais/runtime/replay_contract.py` | YES | Additive replay contract integration | Additive: `ErrorTerminationSelection`; `error_termination_selection` field + extended `__post_init__` |
| `chorais/runtime/accepted_output_journal.py` | YES (already drifted, W7-M5-attributed) | Existing record retrieval and integrity compatibility | None planned (APIs sufficient); additive docstring note only if a verification gap requires it |
| `chorais/runtime/trace_governance.py` | YES | Governance evidence correlation | None planned |
| `chorais/runtime/institutional_provenance.py` | YES (already drifted, W7-M5-attributed) | Existing provenance compatibility | None planned |
| `chorais/runtime/stage_executor.py` | YES | Assessment only | None (assessment confirms no modification required) |

**Drift expectation**: edits to `replay_harness.py` and `replay_contract.py` (both XM8 members, currently NOT drifted) will produce NEW attributed XM8 drift, to be attributed to W7-M6 in the drift ledger per commission AC24 ("XM8/M7 drift fully attributed"). No re-freeze, no re-pin.

## Standing-pause check

All thirteen standing pauses reviewed against the planned edit class: none is triggered. Pause #6 (provider-path) is NOT triggered — the planned implementation touches no provider transport, no provider adapter, and no admission path; provider reinvocation is structurally impossible on the new path (no provider simulation executed; provider chain preserved verbatim) and fixtures assert this via spies.

## Verdict

**IMP01..IMP16: 16/16 PASS.** Behavioural implementation (replay_contract.py + replay_harness.py additive edits) is authorised to commence under the commission's certified-surface authority.
