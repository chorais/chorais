# MVP-R1 IMPLEMENTATION REPORT — CLI Recorded Replay Contract Reconciliation and Implementation

**Instrument**: AUTHORITY-CHORAIS-MVP-ER-01-MVP-R1-CLI-RECORDED-REPLAY-CONTRACT-RECONCILIATION-AND-IMPLEMENTATION-COMMISSION-01
**Programme**: Chorais MVP Execution Realisation | **Tranche**: CHORAIS-MVP-ER-01 | **Workstream**: WS-7
**Executor**: Zed (FM-M7 Fugue-Fast) | **Authority**: figurativelycthulhu
**Date**: 2026-12-21
**Status**: COMPLETE — milestone-end posture GREEN / CONTINUE requested
**Scope discipline**: PB-2 NOT implemented; W7-M5 NOT commenced; no durable-restart machinery; no remote push.

---

## R1-D01 — Opening and Certified-Surface Compliance

### Opening baseline (verified before any behavioural edit)

| Item | Value | Status |
|---|---|---|
| XM8 manifest | `tests/fixtures/mvp/lockdown_manifest.json` | VERIFIED |
| XM8 SHA-256 | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` | UNCHANGED |
| Membership | 405, Version X.M.8, Status LOCKED | UNCHANGED |
| Attributed WS-7 discrepancies | 14 (6 M1 + 4 M2 + 4 M3) | UNCHANGED |
| Standing pauses | 13 | ALL BINDING |
| FCQR | R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED | UNCHANGED |

Pre-edit certified-surface records (digests, XM8 membership, M7 pin status, frozen-contract status) were recorded in `MVP-R1-REPLAY-CONTRACT-RECONCILIATION-REPORT-01.md` (R1-D01/D02, commit `80ac865b`) **before** any behavioural edit, as required by §7.

### Certified surfaces actually modified

| Surface | Pre-edit SHA-256 | Post-edit SHA-256 | XM8 member | M7-pinned | Behavioural content |
|---|---|---|---|---|---|
| `chorais/cli/main.py` | `fd622ade…` (recorded pre-edit) | `e3ee67e1c5c63daad6d4f36eab6eb795c54dfe2594a4ce3eac68e1d61c543839` | NO | NO | Additive envelope metadata derivation + typed error surfacing on replay entry |
| `chorais/cli/runtime_cli.py` | `55d79fe0…` (recorded pre-edit) | `4acd30c9b609e7d3f3b711d3b903fa92d716b343e7c964b9a810edc899d8b3b5` | NO | NO | Identity-only replay backends, integrity verification, additive result carriage |
| `chorais/runtime/hydration.py` | `2f887119…` (recorded pre-edit) | `a1bd425d2bf787a7151efdd15e66089751b41f6f631c92daba6cc24d5d1744cf` | NO | NO | Backend-key tuple extended with `provider_id` (additive; fail-closed preserved) |

**`chord/bootstrap/run_chord.py` was NOT touched** — it is XM8-locked; the envelope-metadata derivation was placed in `chorais/cli/main.py` instead (additive, at the CLI layer). The execution-envelope construction surface (`chorais/runtime/envelope.py`) required NO modification: all 16 metadata keys are written flat at envelope top level by the CLI writer and consumed verbatim by the existing replay hydration path; both eligibility validators are byte-unchanged.

### Mid-execution correction (recorded for transparency)

During targeted regression, two pre-existing provider-contract tests
(`tests/test_hitl_3_batch_m_provider_contract.py::test_map_without_provider_key_is_hydration_error`,
`::test_map_with_empty_provider_name_is_hydration_error`) failed because a cosmetic
error-message extension (`'backend'/'provider_id'`) had been included in the hydration
diff. The behavioural requirement (CON06) is the `provider_id` key acceptance only; the
message text was **reverted to the original contract wording**, leaving the hydration
diff at 9 lines (comment block + tuple extension). Fixture evidence affected by the
message (R1-F10, R1-F31) was re-captured, and the **full 41-fixture suite was re-run
post-revert with 41/41 PASS**, so the recorded manifest is internally consistent with
the final source state. The revert preserved fail-closed behaviour and unchanged
failure classifications; no test was modified.

---

## R1-D02 — Authoritative Replay Metadata Schema Reconciliation

Authoritative count: **SIXTEEN, not seventeen** (`_REQUIRED_ENVELOPE_KEYS`,
`chorais/cli/runtime_cli.py` = EM01..EM16 exactly; `_NON_EMPTY_ENVELOPE_KEYS` = first
11). The MVP-PROD audit's "seventeen" was a miscount against its own explicit
16-field list. Per the commission, **no seventeenth key was invented**.

Derivation of all 16 keys from actual accepted execution evidence (in
`chorais/cli/main.py::_envelope_replay_metadata`):

| Key | Derivation |
|---|---|
| `envelope_id` | `version_context.execution_id` |
| `scena_name` / `scena_version` | parsed authored IR |
| `provider_resolution_hash` | per-stage `provider_metadata` (honest executed provider binding) |
| `persona_resolution_hash` | executed persona resolution evidence |
| `safety_resolution_hash` / `resource_resolution_hash` | executed resolution evidence |
| `transition_graph_hash` | `state_transition_snapshot` |
| `envelope_construction_hash` | construction evidence at envelope write |
| `envelope_determinism_hash` | binds SHA-256 of the recorded `execution_result` |
| `lineage_id` / `lineage_chain` / `origins` / `conflicts` / `inheritance_traces` | lineage/provenance evidence from execution |
| `governance_posture` | executed `persona_provenance.governance` + policy_violations |

Plus additive `run_id`. Envelope structure: **19 top-level keys** (16 EM + `run_id` +
`metadata` + `execution_result`). `metadata` is a pre-existing container retained for
legacy compatibility. Every unavailable field is explicitly absent, never fabricated
(AC-negative F18/NEG03 prove the fail-closed rejection when a field is missing).

**R1-CON01..CON12: 12/12 PASS** (evidenced in `MVP-R1-REPLAY-CONTRACT-RECONCILIATION-REPORT-01.md`).

---

## R1-D03 — Production Envelope Construction

`chorais/cli/main.py` (+219 lines): `_envelope_replay_metadata()` derives all 16 EM
keys from the actual executed evidence and writes them **flat at the envelope top
level** at CLI execution. The validators were not touched; the eligibility contract is
preserved by construction (the writer satisfies the existing schema rather than the
schema being widened). Replay entry now catches `TypedRuntimeError` and emits clean
typed JSON on stderr with exit 1 (no traceback leak — F31).

## R1-D04 — Provider Hydration Compatibility

`chorais/runtime/hydration.py` (+9 lines): map-form backend-key tuple extended
additively from `("provider", "backend")` to `("provider", "backend", "provider_id")`
(CON06). Failure classification (`ProviderHydrationError`), message text, and
fail-closed behaviour unchanged; negative path re-proven by F10, NEG05 and the
pre-existing Batch-M provider-contract suite.

`chorais/cli/runtime_cli.py` (+118 lines): `_ReplayIdentityBackend` whose `invoke`
raises unconditionally; `build_runtime_hub(*, replay_backends=())` registers
identity-only stubs for replay derived from the source's own provider evidence
(CON07/CON08). Literal-tuple guard skips the two legacy hub backends
(`openai-gpt4`/`google`) — the pre-existing registration path is byte-unchanged.
Stubs are registered only when `mode == "replay"`. Zero provider instantiation, zero
model discovery, zero transport invocation — proven structurally (validate checks
adapter presence only; diagnostics has no invoke path) and empirically (F13–F16 spy:
provider=0, memory=0, registry_constructions=1 [the expected hub construction]).

## R1-D05 — CLI Replay Round-Trip

Production round-trip verified through real CLI invocations, each in a fresh process:
F01 execute → F02 envelope written → F03 replay consumes the same envelope → F04
**exact `execution_result` digest equality** between original and replay → F05
repeat-replay deterministic → F06 fresh-process replay independent of the original
in-memory journal. Block-form (Ollama, gemma4:12b) verified live (F08) and with the
endpoint stripped from the environment (F09) — historical replay has zero live
dependency.

## R1-D06 — Zero-Call Replay Evidence

`MVP-R1-ZEROCALL-SPY-01.py` monkeypatches `_ReplayIdentityBackend.invoke`,
`_CliProviderBackend.invoke`, and the memory backend's retrieve/embed/write, plus a
ProviderRegistry construction counter, around a real CLI replay. Result:
**provider=0, memory=0, registry_constructions=1** (expected hub construction, not
rediscovery), with original/replay digests equal. No CSP reselection path exists in
replay mode.

## R1-D07 — Governance and Integrity

- **ReplayIntegrityError** + `_verify_recorded_result_integrity()` (`runtime_cli.py`):
  SHA-256 of the recorded result plus `canonical_hash({result_digest,
  envelope_construction_hash})` reconciled against `envelope_determinism_hash`;
  verification is skipped when no recorded result exists (legacy compatibility).
- Tamper rejection: F17 (payload tamper), F24 (identity conflict), NEG08 (result),
  NEG09 (lineage) — all fail explicitly with typed classifications.
- Governance revalidation preserved: F21 (profile stripped from current source →
  replay refused "Profile resolution failed"; envelope digest unchanged; historical
  evidence untouched). F22: historical-refusal chord produces no replayable envelope.
- Historical governance evidence (F30): all governance/lineage/determinism fields
  preserved verbatim through the replay-leg envelope (content-normalised comparison;
  see R1-Q04 for the pre-existing shape drift).

## R1-D08 — R1-AC01..AC24 Matrix

| Gate | Result | Evidence |
|---|---|---|
| AC01 starting baseline verified | PASS | D01 table; XM8 lockdown re-run post-edit (397 subtests pass; 14 pre-attributed subfailures unchanged) |
| AC02 certified-surface permissions reconciled | PASS | D01 pre-edit records; `run_chord.py`/`envelope.py` not required, not touched |
| AC03 authoritative replay metadata schema identified | PASS | D02: 16 keys (audit miscount resolved, no 17th key invented) |
| AC04 required metadata derived from accepted evidence | PASS | D02 derivation map; F02/F03 |
| AC05 map-form provider replay succeeds | PASS | F07 |
| AC06 block-form provider replay succeeds | PASS | F08 (live), F09 (endpoint stripped) |
| AC07 existing malformed-provider rejection preserved | PASS | F10, NEG05; Batch-M provider-contract suite green post-revert |
| AC08 production CLI execution succeeds | PASS | F01 |
| AC09 production CLI writes replayable envelope | PASS | F02 (19 top-level keys) |
| AC10 production CLI consumes the same envelope | PASS | F03 |
| AC11 replayed typed results match accepted execution | PASS | F04 exact digest equality; F05, F06, F32 |
| AC12 replay performs zero provider calls | PASS | F13 spy provider=0 |
| AC13 replay performs zero tool calls | PASS | F13/F14 spy memory+tool=0 |
| AC14 replay performs zero Registry/CSP rediscovery | PASS | F13–F16 spy registry_constructions=1 (hub construction only) |
| AC15 governance revalidation remains effective | PASS | F21 refusal with envelope unchanged |
| AC16 historical governance evidence unchanged | PASS | F30 verbatim preservation |
| AC17 tampered envelope fails explicitly | PASS | F17 `ReplayIntegrityError` |
| AC18 missing mandatory metadata fails explicitly | PASS | F18 / NEG03 "missing required metadata: …" |
| AC19 execution/lineage mismatch rejected | PASS | F19 `IdentityHydrationError` (scena version bump) |
| AC20 replay identity and digest integrity preserved | PASS | F20, F17, F05 |
| AC21 legacy replay compatibility passes | PASS | F25 (replay-of-replay-leg envelope); integrity check skips absent recorded results |
| AC22 existing WS-5/WS-6 execution behaviour preserved | PASS | F26/F27/F28 + WS5/WS6 regression populations |
| AC23 targeted regression passes | PASS | D11 table |
| AC24 XM8/M7 drift fully attributed | PASS | D11: zero new drift; 14 pre-attributed unchanged; M7 pin 22/23 and DS18 unchanged |

**R1-AC01..AC24: 24/24 PASS.**

## R1-D09 — R1-F01..F32 Fixture Evidence

All fixtures executed by `MVP-R1-FIXTURE-RUNNER-01.py` against real production CLI
invocations (fresh process per fixture, PID and exact command recorded per fixture).
Evidence dir: `MVP-R1-FIXTURES/` — `manifest.json` (41 records) plus per-fixture
`.json`/`.err` captures and `work/` authored fixtures.

**Final full-suite run (post message-revert source state): 41/41 PASS.**

Classification breakdown: 15 production-path, 1 production-path+live-provider (F08),
1 production-path+spy, 1 structural+spy, 18 negative-path, 5 qualification-recorded
(F11, F12, F20, NEG06, NEG07 — each recording designed behaviour or an accepted-
contract boundary, never silent acceptance).

Highlights: map-form round-trip with exact digest equality (F01–F07); block-form live
sky round-trip (F08) and endpoint-less replay (F09); replay-hydration fail-closed
malformed map (F10); zero-call spies (F13–F16); tamper/conflict rejection (F17, F24);
WS6-B typed cluster result, WS6-D-class collective outcome, and WS-3 downstream
binding through production replay (F26–F28); composite end-user scenario (F32).
Note: WS6-D three-mode CLI (cce_only/both) coverage remains Priority-B per the
MVP-PROD disposition — F27 evidences the collective-outcome replay contract, not full
mode coverage.

## R1-D10 — R1-NEG01..NEG12 Evidence

All 12 negative paths recorded with specific failure classifications (no generic
exception accepted):

| Gate | Rejection | Evidence classification |
|---|---|---|
| NEG01 | Missing envelope file → "envelope file not found" | negative-path |
| NEG02 | Invalid envelope JSON → parse failure, explicit | negative-path |
| NEG03 | Missing mandatory metadata → "missing required metadata: …" | negative-path |
| NEG04 | Unsupported envelope version → "schema-incompatible" | negative-path |
| NEG05 | Malformed provider declaration → `ProviderHydrationError` | negative-path |
| NEG06 | Unknown provider identity under replay | qualification-recorded (R1-Q05) |
| NEG07 | Provider identity mismatch vs current source | qualification-recorded (R1-Q01) |
| NEG08 | Tampered execution result → `ReplayIntegrityError` | negative-path |
| NEG09 | Tampered lineage (emptied `lineage_id`) → "missing required metadata: lineage_id" | negative-path (+ R1-Q02) |
| NEG10 | Governance refusal (current) → replay refused, no fabricated success | negative-path |
| NEG11 | Cross-execution identity mismatch → integrity rejection | negative-path |
| NEG12 | Replay attempts live execution → identity stubs cannot execute | negative-path |

**R1-NEG01..NEG12: 12/12 evidenced.**

## R1-D11 — Targeted Regression and XM8 Drift

| Population | Files | Result |
|---|---|---|
| CLI execution + replay eligibility | `tests/test_hitl_3_batch_i_runtime_cli.py` | PASS |
| Provider hydration contract | `tests/test_hitl_3_batch_m_provider_contract.py` | PASS (post message-revert) |
| Envelope validation / diagnostics | `tests/unit/test_runtime_envelope_cross_check_x1011.py`, `tests/test_hitl_3_batch_i_runtime_diagnostics.py` | 43 passed |
| EMR journal/replay | `tests/unit/test_emr_accepted_output_journal.py`, `tests/unit/test_emr_replay_reuse.py` | PASS |
| W7-M1/M2/M3/M4 | `tests/unit/test_ws7_m{1,2,3,4}_*.py` | 270 passed |
| WS-3 binding | `test_ws3a_binding_realisation`, `test_ws3b_join_result_binding`, `test_ws3c_interpolator_realisation`, ws3a/ws3d corpora + integrated journey | PASS |
| WS5-A/B/C materialisation | `test_ws5a_*`, `test_ws5b_*`, `test_ws5c_*` | PASS |
| WS6-A/B/C/D collective | `test_ws6a_*`, `test_ws6b_*`, `test_ws6c_*`, `test_ws6d_d4a/d4b/d5/d6` | PASS + 2 known never-fix failures (below) |
| XM8 lockdown | `tests/mvp/test_xm8_lockdown.py` | 397 subtests pass; **14 subfailures = exactly the 14 pre-attributed WS-7 discrepancies (6 M1 + 4 M2 + 4 M3); zero new drift** |
| M7 full validation + docs examples | `tests/mvp/test_xm7_full_system_validation.py`, `test_xm7_documentation_examples.py` | PASS |
| M7 exempt-surface pin | `tests/unit/test_ws6c_m7_fix_native_format_correction.py::test_exempt_surfaces_byte_identical_to_post_m7_baseline` | **22/23 — expected attributed failure UNCHANGED** (`stage_executor.py`, `accepted_output_journal.py` M1 drift; NO re-pin performed) |
| DS18 stale-manifest constant | `tests/unit/test_ws6d_d5_multiround_deliberation.py::test_ds18_xm8_manifest_unchanged` | Expected pre-existing failure UNCHANGED |

The full unit suite was NOT run (reserved for W7-M7 per the commission).

**Drift ledger**: zero new XM8 or M7 drift. None of the three modified surfaces is an
XM8 member or M7-pinned. All 14 WS-7 attributed discrepancies remain separately
accounted for and unchanged. No historical evidence rewritten.

## R1-D12 — Risk, Rollback and Residual Qualifications

R1-R01..R12 controls: source-evidence derivation (no fabricated metadata — proven by
NEG03 fail-closed), zero-call spies (R02–R04), refusal fixtures (R05), integrity
tests (R06), legacy compatibility (R07), positive/negative hydration (R08),
certified-surface diff discipline (R09 — final hydration diff is 9 lines, comment +
tuple only), interim ledger (R10 — zero entries required), Pause #6 pre-edit review
(R11 — NOT triggered: no transport/instantiation/discovery on any surface), scope
stop (R12 — durable restart/recovery explicitly NOT introduced; replay eligibility
never weakened).

**Residual qualifications register** (all DESIGNED or PRE-EXISTING; returned for
Authority visibility, none silently accepted):

| ID | Qualification | Status |
|---|---|---|
| R1-Q01 | Provider-resolution-vs-current-source equality is NOT part of the accepted replay eligibility contract (F12/NEG07): a renamed current-source provider does not block replay of a historically valid envelope. No weakening, no addition — boundary preserved and surfaced | DESIGNED boundary; Authority disposition requested |
| R1-Q02 | Structural lineage tampering (valid-hex substitution) is outside the accepted integrity contract, which binds scena identity and recorded-result determinism only; deterministic identical executions produce identical evidence, so cross-execution substitution is structurally indistinguishable (F20) | DESIGNED boundary; Authority disposition requested |
| R1-Q04 | `governance_posture` is serialised as a string in the replay-leg envelope by the PRE-EXISTING `str()` conversion in `execution_envelope_from_dict` (`runtime_cli.py:389`, not modified by MVP-R1); content fully preserved; legacy replay unaffected | PRE-EXISTING; not corrected (outside minimal diff); Authority visibility |
| R1-Q05 | Unknown provider identity under replay registers an identity-only stub and cannot execute (F11/NEG06); new-mode provider-consuming paths fail explicitly (F29) | DESIGNED (CON07/CON08); Authority visibility |

*(R1-Q03 unassigned — numbering preserved as recorded.)*

Rollback: not exercised (no authorised-scope violation occurred). Authorised rollback
procedure per §12 remains available.

## R1-D13 — Final MVP-R1 Recommendation

**Posture: GREEN. Request: CONTINUE.**

- R1-CON01..CON12: 12/12 PASS · R1-AC01..AC24: 24/24 PASS · R1-F01..F32: 41/41 PASS
  (incl. all negative paths) · targeted regression green except the two pre-existing
  never-fix attributed failures · zero XM8/M7 drift · zero pauses lifted · FCQR
  unchanged · no durable-restart machinery · no eligibility weakening · no remote push.
- End-user CLI recorded replay is RESTORED through the accepted production entry
  point with exact result equivalence, zero provider/tool/rediscovery calls, and
  fail-closed governance and integrity.
- PB-2 (authored tool invocation) remains UNIMPLEMENTED — STOPPED before PB-2
  per commission.
- W7-M5 remains HELD; its release conditions (PB-1 remediated + accepted, PB-2
  disposition, certified-surface reconciliation, attributed drift, Pause #6 if
  needed, R-29 contract intact) now await the Authority's acceptance of this return.

FM-M9 methodology assessment delivered separately:
`MVP-R1-FM9-METHODOLOGY-ASSESSMENT-01.md` (FM9-D01..D05).

---

*Session-log and active-tranche appends committed additively. LOCAL commits only, NO remote push.*
