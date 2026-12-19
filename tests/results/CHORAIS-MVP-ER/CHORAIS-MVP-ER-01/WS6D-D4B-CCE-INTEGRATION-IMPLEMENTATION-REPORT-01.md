# WS6-D D4b — CCE Integration and Three-Mode Collective Decisions Implementation Report

- **Report ID:** WS6D-D4B-CCE-INTEGRATION-IMPLEMENTATION-REPORT-01
- **Programme:** Chorais MVP Execution Realisation
- **Tranche:** CHORAIS-MVP-ER-01
- **Phase:** WS6-D
- **Milestone:** D4b, CCE Integration and Three-Mode Execution
- **Governing instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01 (recorded verbatim at `AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4B-CCE-INTEGRATION-AND-THREE-MODE-ACCEPTANCE-COMMISSION-01.md`)
- **Predecessor acceptance:** WS6-D D4a Authority Checkpoint Disposition (GREEN, accepted with six recorded qualifications, D4b authorised); D3 Acceptance and D4a Progression Instruments 1+2
- **Executor:** Zed
- **Authority:** figurativelycthulhu
- **Date:** 2026-12-19
- **Milestone classification:** GREEN
- **Recommendation:** CONTINUE — stop at the D4b/D5 checkpoint; D5 (multi-round deliberation, institutional adjudication) requires separate Authority release.

---

## D4B-D01 — Opening and Certified-Surface Compliance

D4b opened under the D4b commission with the D4a Authority Checkpoint Disposition recorded
verbatim in `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6D-D4A-AUTHORITY-CHECKPOINT-DISPOSITION-01.md`.

Pre-implementation checklist D4B-IMP01..IMP16 completed before any behavioural edit:

| Gate | Result | Evidence |
| --- | --- | --- |
| IMP01 D4a Authority acceptance recorded | PASS | D4a checkpoint disposition file recorded verbatim at open (commit `a9391ba3`) |
| IMP02 Current HEAD and working tree attributed | PASS | HEAD `a9391ba3` (D4b opening commit); working tree clean at open |
| IMP03 XM8 baseline independently verified | PASS | Manifest SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, membership 399, LOCKED, file untouched |
| IMP04 Thirteen existing XM8 discrepancies reconciled | PASS | 1:1 against the ledger-attributed members (drift ledger, D2/D4A entries) |
| IMP05 `stage_executor.py` current digest verified | PASS | `5a4258ba…` (= D4A-1 value, verified equal to `git show HEAD:chorais/runtime/stage_executor.py`) |
| IMP06 CCE engine digest verified | PASS | `cognition/consensus/engine.py` `e0ce4ec9…` (= pre-D1 ledger value) |
| IMP07 CCE input/output contract inventoried | PASS | Engine persona-oriented input contract mapped in `cce_adapter.py` (`build_cce_candidates`, `invoke_cce`) |
| IMP08 Adapter identity mapping specified | PASS | Identity by `(participant_key, output_index)`; logical member ID / authored alias / canonical persona identity / output index preserved per candidate |
| IMP09 Candidate/member multiplicity rules confirmed | PASS | INV-M1..INV-M5; `eligible_member_count <= candidate_count`; excluded members explicitly classified |
| IMP10 Typed decision projection specified | PASS | `project_decision` + `typed_compare` (`equal` / `value_mismatch` / `type_incompatible`; no coercion) |
| IMP11 Ranking-tie contract specified | PASS | `detect_top_group` + `reproduce_ranking`; tie → `NO_AGREEMENT` / `cce_ranking_tie` |
| IMP12 Engine/member dissent separation confirmed | PASS | `engine_dissent_ratio` vs member-level ratio; `veto_basis` recorded per veto evaluation |
| IMP13 Governance and veto precedence confirmed | PASS | Refused members excluded from candidates, agreement and veto authority |
| IMP14 Journal/replay integration boundary confirmed | PASS | `CollectiveOutcomeRecord` with identity `(execution_id, stage_id, decision_mode)` |
| IMP15 Targeted regression baseline established | PASS | Pre-edit baselines captured (D4a suite, WS6-B/C batch, EMJ, M7 exempt, lockdown) |
| IMP16 No excluded certified surface requires modification | PASS | Zero excluded-surface edits (below) |

**Changed-surface inventory** (complete; every path verified against the XM8 manifest):

| Path | XM8 status | Change |
| --- | --- | --- |
| `chorais/runtime/stage_executor.py` | Member, PINNED-AND-DRIFTED (ledger D4B-1) | Additive D4b implementation (below); superseded digest `5a4258ba…` → `c8885e13…` |
| `chorais/runtime/cce_adapter.py` | Non-member (NEW) | Bounded adapter (§D4B-D02); D7 pin candidate |
| `chorais/runtime/accepted_output_journal.py` | Non-member, DRIFTED (ledger D4B-3) | Additive `CollectiveOutcomeRecord` (§D4B-D11); digest `d3f6394a…` → `f20b64a2…`; D7 pin candidate |
| `tests/unit/test_ws6d_d4b_cce_integration.py` | Non-member (NEW) | D4b acceptance suite: 32 e2e fixtures + 4 component tests (36 tests) |
| `tests/unit/test_emr_accepted_output_journal.py` | Non-member | Additive `CollectiveOutcomeRecord` coverage (7 lines) |
| `tests/unit/test_ws6d_d1_institutional_identity.py` | Non-member | Rewritten as D4b supersession evidence for the retired D1 interim gate (docstring + supersession tests + `_AUTHORISED_CCE_BLOCK`) |
| `tests/results/.../WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` | Non-member | Additive D4B addendum (entries D4B-1/2/3) |
| This report; session log; Working State | Non-member | Additive records |

**Excluded surfaces — ZERO modified.** `cognition/consensus/engine.py` verified byte-identical
to the pre-D1 ledger value (`e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f`,
asserted by an executable digest pin in the D4b suite, AC01); grammar and generated parser,
Registry implementations, provider transports, `chorais/runtime/parallel_coordinator.py`,
WS-4 coordinator and unrelated EMR record contracts untouched. No stop condition triggered.

### stage_executor.py implementation detail (D4b surfaces)

All changes are additive to the existing single scheduler / single WS-3 resolver architecture:

1. **Interim-gate retirement (~L6162)** — the D1-era `collective_decision_not_active`
   fail-closed gate is RETIRED for the authorised modes (Q-D4A-4 superseded): a validated
   contract now activates and dispatches. Fail-closed behaviour is preserved at the
   authorised boundaries only: an unauthorised ranking policy fails before any engine
   invocation (`cce_ranking_policy_unavailable`), and a zero-valid-candidate population
   fails explicitly (`cce_insufficient_candidates`).
2. **Pre-dispatch contract validation (~L3724–3869)** — mode-scoped authoring rules:
   `equal_voice` agreement carriage required for `equal_voice`/`both` and forbidden as inert
   under `cce_only`; `cce` ranking carriage (with authorised `ranking_policy`) and
   `decision_projection` required for `cce_only`/`both` and forbidden under `equal_voice`;
   authoring BOTH the WS6-C agreement and the WS6-D `collective_decision` is
   decision-authority ambiguity and fails closed; `equal_voice` carriage under `cce_only`
   is rejected; unknown mode → `collective_decision_mode_unsupported` over the closed
   three-mode vocabulary (`WS6D_DECISION_MODES = {"cce_only", "equal_voice", "both"}`).
3. **`WS6D_CCE_RANKING_POLICIES = frozenset({"highest_rank_to_typed_decision"})` (~L227)** —
   D4b-authorised ranking-policy vocabulary, enforced at dispatch BEFORE engine invocation.
   D1 validation still accepts any non-empty policy string; authorisation is enforced here
   (fail-closed, zero dispatches on rejection).
4. **`_ws6d_evaluate_cce_mode` (~L5319)** — the CCE-Only / Both evaluator: adapter-only
   invocation of the UNCHANGED engine as a pure RANKING operation; ranking evidence never
   silently confers decision authority (a DECIDED outcome requires an authorised ranking
   policy AND an unambiguous top group AND a present typed decision projection);
   Equal-Voice is evaluated independently for `both`.
5. **`_ws6d_collective_outcome_cce` (~L5765)** — CCE-integrated outcome constructor, schema
   `ws6d-collective-outcome:1.0`: optional-null fields are OMITTED rather than emitted;
   carries `decision_mode` and independently addressable `evaluations.cce` /
   `evaluations.equal_voice` evidence blocks.
6. **Both-mode precedence (~L5858)** — deterministic projection order: EV `VETOED` →
   `VETOED`; EV non-DECIDED → verbatim EV outcome; EV DECIDED + CCE unresolved →
   `NO_AGREEMENT` with the CCE reason code; both DECIDED → typed comparison → equal values
   bind the Equal-Voice agreed value, mismatch → `MODEL_CONFLICT`. No implicit arbitration.
7. **Dispatch site (~L6652) and publication (~L7102)** — `cce_only`/`both` results flow
   through the collective-outcome publication path; a DECIDED cce/both outcome publishes
   the typed decision for downstream WS-3 binding.
8. **Round provenance (~L1597)** — the journal round-provenance record records
   `evaluations` honestly: `{cce: {evaluated: true}, equal_voice: {evaluated: false}}` for
   `cce_only`; both `evaluated: true` for `both`; `equal_voice` unchanged.
9. **`_emr_journal_collective_outcome` (~L1615)** — EMR collective-outcome journalling on
   ALL decision paths (DECIDED and non-converged) under identity
   `(execution_id, stage_id, decision_mode)` — one journalled outcome per identity;
   idempotent identical re-record; loud `JournalConflictError` on digest change.

### cce_adapter.py implementation detail

`chorais/runtime/cce_adapter.py` (NEW, non-member, D7 pin candidate, digest
`17bb0f12453bb4f78804ea7c039ab04b479041223bd172f71ea9c3e888dcdae3`):

- `build_cce_candidates` — identity-preserving candidate construction from the succeeded
  member population; each candidate retains logical member ID, authored alias, canonical
  persona identity, output index, candidate identity (`(participant_key, output_index)`),
  governance eligibility, typed contribution and scoring evidence.
- `invoke_cce` — lazy engine import (cycle-safe) and invocation of the UNCHANGED engine;
  raises `AdapterContractError` on contract violation (including a zero-candidate
  population); zero engine modification.
- `detect_top_group` / `reproduce_ranking` — the adapter independently establishes ranking
  semantics: candidates are re-sorted by a reproduced deterministic stable sort
  `(-effective_score, dissent, persona_id)`; the engine's incidental ordering NEVER becomes
  an unapproved tie-break (commission §7). Equal top-group scores are an explicit tie.
- `project_decision` / `typed_compare` — typed decision projection and comparison:
  `equal` / `value_mismatch` / `type_incompatible`; deterministic typed equality with NO
  natural-language similarity and NO implicit numeric/string coercion (`1 != 1.0`,
  `bool != int`).

### accepted_output_journal.py implementation detail

Additive `CollectiveOutcomeRecord` dataclass (`record_version=1` for the WS6-D collective
outcome shape; integrity field `outcome_digest` — canonical-JSON digest of `outcome`;
`decision_mode` carriage; `round_provenance`). Lookup/record helpers with idempotent
identical re-record and loud conflict on digest change. Existing `AcceptedOutputRecord`
shapes and legacy `record_version` semantics untouched (EMJ-W12 source-window and `__all__`
assertions preserved via the additive-comment precedent route).

---

## D4B-D02 — CCE Adapter Contract and Implementation

- The adapter maps accepted WS6-C identities into the engine's persona-oriented input
  contract WITHOUT re-keying: authored alias, canonical persona identity, output index and
  governance eligibility are preserved per candidate (F23 evidence).
- The engine is invoked purely as a ranking operation; `selected_persona_id` is RANKING
  evidence and never automatically establishes `decision_status = DECIDED` (F03).
- Contract violations raise `AdapterContractError` → explicit runtime non-success with a
  reason code; the engine is never handed an invalid population.
- Engine result mapping preserves: ranked candidates, selected ranked candidate identity,
  scores/weights where provided, engine dissent ratio, engine veto flag, ranking rationale —
  no CCE result field silently acquires a different meaning (F01, F05).

## D4B-D03 — CCE-Only Mode Conformance

- F01: valid ranking produces complete ranked evidence (ranked candidates, selected
  candidate identity, engine dissent evidence, ranking rationale) without fabricating a
  decision.
- F02: under the authorised ranking policy `highest_rank_to_typed_decision`, an unambiguous
  top group plus a present typed projection yields DECIDED.
- F03: ranking WITHOUT decision authority (no authorised policy) produces no fabricated
  decision — `cce_ranking_policy_unavailable` before any engine invocation.
- F04: equal highest-ranked scores → explicit `NO_AGREEMENT` / `cce_ranking_tie`; the
  engine's incidental ordering is not used as a tie-break.
- F07: zero valid candidates → explicit non-success (`cce_insufficient_candidates`).
- F08: invalid CCE configuration fails pre-dispatch with zero member dispatches.

## D4B-D04 — Equal-Voice Compatibility

- F09: legacy majority agreement unchanged; F10: D4a weighted majority unchanged;
  F32: legacy mode-absent cluster byte-compatible (no CCE code path touched, alias-count
  computation performed only when a collective-decision source exists).
- F11: Equal-Voice 50/50 remains `DEADLOCK` / `equal_voice_tie` — explicitly distinct from
  the CCE ranking tie (`NO_AGREEMENT` / `cce_ranking_tie`).
- F12: governed veto under an authored member-level policy unchanged (below threshold →
  no veto).

## D4B-D05 — Both-Mode Evaluation and Conflict Detection

- F13: compatible CCE and Equal-Voice outcomes → DECIDED (Equal-Voice agreed value binds).
- F14: CCE and Equal-Voice disagree → `MODEL_CONFLICT`; valid non-convergence, not a
  runtime failure.
- F15: EV DEADLOCK with CCE ranking available → verbatim EV non-convergence (no implicit
  rescue by ranking).
- F16: CCE ranking tie with an EV decision available → `NO_AGREEMENT` / `cce_ranking_tie`
  (EV DECIDED + CCE unresolved precedence).
- F17: authorised member-level veto conflicts with a CCE-informed majority → `VETOED`
  (governed veto outranks ranking evidence).
- F20: no implicit conflict-resolution fallback — unresolved conflicts return valid
  non-converged outcomes; no Arbiter, Chairman, extra round or escalation (D5-reserved).

## D4B-D06 — Typed Decision Projection

- Authored `decision_projection` identifies the typed field compared (e.g. `verdict`);
  the CCE candidate identity resolves to its originating output document, the field is
  extracted with its Chord type preserved, and comparison uses deterministic typed equality.
- F19 (component + e2e): missing projection → explicit non-success; incompatible typed
  projections → `type_incompatible` explicit non-success. No coercion: `1 != 1.0`,
  `bool != int`.
- F18: missing decision projection in both mode → explicit non-success.
- Multiple-output reconciliation: ranked output document, originating member and the
  member's single Equal-Voice decision value remain distinct identities (F21/F22).

## D4B-D07 — Candidate Multiplicity and Member Participation

- F21: one member with three outputs contributes THREE ranking candidates but exactly ONE
  Equal-Voice participation unit (INV-M1/INV-M4).
- F22: multiple outputs with conflicting decision values → the member is excluded from
  Equal-Voice agreement with an attributable reason (INV-M3); ranking candidacy unaffected.
- F01/F21: `candidate_count` and `eligible_member_count` recorded as distinct fields
  (INV-M5); invariant `eligible_member_count <= candidate_count` holds where every eligible
  member has a valid candidate; members excluded for missing/invalid output are explicitly
  classified, never silently treated as eligible (F07).

## D4B-D08 — Dissent and Veto Evidence

- Two distinct dissent measures are preserved and separately attributable: the engine's
  document-level `dissent_ratio` (F05) and the D4a member-level dissent ratio (F25).
- F25: document-level and member-level ratios differ → member-level is authoritative for
  governed veto.
- F17/F26: veto authority requires an authored, valid `member_dissent_threshold` policy AND
  governance admissibility; a refused member exercises no veto (F26).
- Outcome evidence records `engine_dissent_ratio`, the member-level ratio, the applied
  veto-policy identity, threshold, veto result and `veto_basis` — distinguishing
  `engine_dissent_ratio` (mode-level, informational/consequential at mode level only) from
  `member_dissent_threshold_met` (binding institutional veto). The engine's
  `veto_triggered` NEVER silently becomes the binding veto.

## D4B-D09 — Valid Non-Convergence and Calling-Scena Binding

- F03, F04, F07, F15, F16, F27: `NO_AGREEMENT`, `DEADLOCK`, `MODEL_CONFLICT` and
  `VETOED` are typed StageResults, never runtime errors; `result.status` remains
  `terminated` at the stage boundary (accepted D4a normalisation).
- Unresolved outcomes carry `decision.reached: false`, `decision.value_present: false`,
  `decision.value` OMITTED (no fabricated value, no fabricated selected member) and an
  explicit `reason.code`.
- F27: a calling Scena consumes an unresolved outcome downstream via the single WS-3
  resolver (`collective_outcome.decision_status`, `decision.reached`, `reason.code`).
- F28: both evaluations are independently addressable downstream
  (`evaluations.cce`, `evaluations.equal_voice`); the outcome does NOT replace the existing
  per-member output addressability (`stages.Deliberate.members.<alias>.outputs.<n>.<field>`).

## D4B-D10 — Governance and Refusal Conformance

- F06: governance-refused candidates are excluded from ranking candidates.
- F26: a refused member exercises no veto.
- F22/F26: refused/failed members are excluded from agreement participation and weighting
  (D4a semantics preserved through the CCE-integrated paths).
- No refused member contributes to eligible agreement, exercises veto, becomes the selected
  decision-maker or bypasses admission through CCE ranking.

## D4B-D11 — Journal and Replay Evidence

- F29: a CCE-Only DECIDED outcome is journalled under its ACTUAL `decision_mode` with a
  write-verified, reproducible `outcome_digest`; lookups are idempotent; a digest conflict
  fails loudly (`JournalConflictError`).
- F30: both-mode evidence is journalled under its ACTUAL mode — a `MODEL_CONFLICT`
  non-convergence AND a `NO_AGREEMENT` tie each carry complete typed outcome payloads
  (valid non-convergence is journalled, not erased); round provenance records both
  evaluations.
- F31: recorded-replay evidence at the journal boundary — the journalled record IS the
  complete recorded evidence; retrieval and digest reconstruction perform ZERO provider
  calls and ZERO registry/candidate rediscovery; tampering is detected by digest
  recomputation and mutation of a retrieved copy cannot corrupt the stored record.
  Replay consumption is not wired into the EMR replay harness under this commission —
  see Qualification Q-D4B-1.

## D4B-D12 — D4B-AC01..AC24 Acceptance Matrix

All twenty-four gates PASS, each with individually recorded evidence
(`tests/unit/test_ws6d_d4b_cce_integration.py`, 36 tests — 32 e2e fixtures + 4 component
tests; all e2e fixtures execute authored Chord through the real stage executor, real
member dispatch and the real EMR journal):

| Gate | Result | Evidence |
| --- | --- | --- |
| AC01 CCE engine remains byte-identical | PASS | Component digest pin `test_ac01_cce_engine_byte_identical` (`e0ce4ec9…` = pre-D1 ledger value) + manifest verification |
| AC02 CCE-Only mode executes | PASS | F01, F02 |
| AC03 Equal-Voice mode remains compatible | PASS | F09, F10, F32 |
| AC04 Both mode executes independent evaluations | PASS | F13, F28 (+ F30 round provenance: both `evaluated: true`) |
| AC05 CCE input identity mapping is correct | PASS | F21, F23 |
| AC06 Ranked output indices remain attributable | PASS | F23 (`(participant_key, output_index)` identity; selected-candidate evidence carries `output_index` and `document_digest`) |
| AC07 Candidate multiplicity does not multiply member participation | PASS | F21, F22 |
| AC08 Candidate/member counts remain distinct | PASS | F01, F21 (`candidate_count` vs `eligible_member_count`) |
| AC09 Typed decision projection is correct | PASS | F02, F13, F19 (component + e2e) |
| AC10 Ranking ties produce explicit non-convergence | PASS | F04, F16, F30b |
| AC11 Equal-Voice deadlock remains distinct | PASS | F11 (`equal_voice_tie` vs `cce_ranking_tie`) |
| AC12 Engine dissent and member dissent remain separate | PASS | F05, F25 |
| AC13 Governed veto uses authorised member-level policy | PASS | F12, F17, F26 |
| AC14 Governance refusal excludes prohibited participation | PASS | F06, F26 |
| AC15 Compatible Both-mode results produce an authorised decision | PASS | F13 |
| AC16 Incompatible Both-mode results produce MODEL_CONFLICT | PASS | F14, F30a |
| AC17 No implicit Arbiter or Chairman | PASS | F03, F20 |
| AC18 No silent conflict-resolution fallback | PASS | F20 |
| AC19 Non-convergence is a valid collective outcome | PASS | F03, F07, F15, F16, F27, F30 |
| AC20 Calling Scena can inspect both evaluations | PASS | F28 |
| AC21 Collective journal preserves actual mode and result | PASS | F29, F30 |
| AC22 Recorded replay requires zero provider calls | PASS | F31 (journal-boundary; Q-D4B-1) |
| AC23 Legacy WS6-C/D4a behaviour remains compatible | PASS | F32, F09, F10 |
| AC24 Targeted regression and XM8 drift attribution pass | PASS | §D4B-D14; ledger D4B-1/2/3 |

## D4B-D13 — D4B-F01..F32 Fixture Evidence

All 32 fixtures executed with executable assertions and individually recorded outcomes in
`tests/unit/test_ws6d_d4b_cce_integration.py` (32 e2e FixtureMatrix tests + 4 component
tests: F19 ×2 component, F24 component, AC01 pin). **36 passed.** Parser-only success is
not claimed; every fixture asserts outcome, evidence or failure classification.

Evidence classification per commission §13 — **A** = authoritative authored Chord execution
(e2e, real dispatch + journal), **C** = component-level, **S** = static contract inspection:

| Fixture | Scenario | Result | Class | Notes |
| --- | --- | --- | --- | --- |
| F01 | Valid CCE ranking | PASS | A | Complete ranked evidence; no fabricated decision |
| F02 | Authorised ranking-to-decision policy | PASS | A | DECIDED under `highest_rank_to_typed_decision` |
| F03 | Ranking without decision authority | PASS | A | No fabricated decision; `cce_ranking_policy_unavailable` pre-engine |
| F04 | Equal highest-ranked scores | PASS | A | `NO_AGREEMENT` / `cce_ranking_tie` |
| F05 | CCE dissent-ratio veto | PASS | A | Engine veto evidence preserved; mode-level only |
| F06 | Governance-refused candidate | PASS | A | Excluded from candidates |
| F07 | Missing ranking evidence (zero valid candidates) | PASS | A | Explicit non-success (`cce_insufficient_candidates`) |
| F08 | Invalid CCE configuration | PASS | A | Pre-dispatch failure; zero dispatches |
| F09 | Legacy majority agreement | PASS | A | Unchanged |
| F10 | Weighted majority | PASS | A | Unchanged |
| F11 | Equal-Voice 50/50 | PASS | A | DEADLOCK, distinct from CCE tie |
| F12 | Dissent below authorised veto threshold | PASS | A | No veto |
| F13 | Compatible CCE and Equal-Voice decisions | PASS | A | DECIDED |
| F14 | CCE and Equal-Voice disagree | PASS | A | MODEL_CONFLICT |
| F15 | Equal-Voice deadlock, CCE ranking available | PASS | A | Valid unresolved outcome (EV verbatim) |
| F16 | CCE ranking tie, Equal-Voice decision available | PASS | A | Explicit unresolved classification (`cce_ranking_tie`) |
| F17 | Authorised veto conflicts with majority | PASS | A | VETOED (weighted both-mode config) |
| F18 | Missing decision projection | PASS | A | Explicit non-success |
| F19 | Incompatible typed projections | PASS | A + C | Component `typed_compare` (`type_incompatible`, absence) + e2e realisation |
| F20 | Both mode without conflict-resolution authority | PASS | A | No implicit arbitration |
| F21 | One member, three outputs | PASS | A | Three ranking candidates, one participation |
| F22 | Multiple outputs with conflicting decision values | PASS | A | Member excluded from Equal-Voice (INV-M3, weighted evaluator) |
| F23 | Alias/member/output identity mapping | PASS | A | Exact attribution |
| F24 | Candidate ordering permutation | PASS | A + C | Component permutation invariance + authored e2e half |
| F25 | Document/member dissent ratios differ | PASS | A | Member-level veto authoritative |
| F26 | Refused member attempts veto | PASS | A | No veto authority |
| F27 | Valid unresolved outcome consumed downstream | PASS | A | Typed status and reason |
| F28 | Both evaluations consumed downstream | PASS | A | Independent addressability |
| F29 | Journalled CCE-Only outcome | PASS | A | Correct mode and evidence; digest-verified; conflict fails loudly |
| F30 | Journalled Both-mode conflict | PASS | A | MODEL_CONFLICT + tie subcase, complete payloads |
| F31 | Recorded selection replay | PASS | C | Journal-boundary recorded-replay evidence; zero provider calls and zero rediscovery; tamper detection — see Q-D4B-1 |
| F32 | Legacy mode-absent cluster | PASS | A | Byte-compatible accepted behaviour |

No component-only evidence substitutes for a mandatory authored end-to-end requirement:
F19 and F24 each carry an authored e2e realisation in addition to their component halves.

## D4B-D14 — Targeted Regression and XM8 Drift

**Targeted regression (commission §14 population; Authority override — no full-suite run;
all numbers re-verified at close):**

| Population | Result |
| --- | --- |
| D4b suite (`test_ws6d_d4b_cce_integration.py`) | 36 passed |
| Thirteen-suite WS6-B/C/D/WS5A batch (D4a suite, D1 identity, D4b suite, WS6-B collective results, WS6-C governed agreement / R-28 multiple outputs / alias binding / EMR collective replay / member resolution table, WS6-A cluster dispatch, EMJ journal, WS5A dispatch + e2e) | 364 passed, 8 subtests passed (includes the D4b suite) |
| D2 L1–L5 + D3 CSP batch (grammar, uses, expressions, conditionals, indexing, CSP) | 277 passed, 10 subtests passed |
| WS-3 binding/replay batch (ws3a binding/probe + corpus FA, ws3b join/probe + corpus FB, ws3c interpolator + corpus FC, ws3d journey/scena-output/h4-probe/memory-absence + corpus FD, ws5a e2e) | 249 passed, 46 subtests passed |
| M7 exempt surfaces (`test_ws6c_m7_fix_native_format_correction.py`) | 22 passed, **1 FAILED** — stale post-M7 digest pin for `stage_executor.py` (`test_exempt_surfaces_byte_identical_to_post_m7_baseline`), attributed to D4B-1 |
| XM8 lockdown suite (`tests/mvp/test_xm8_lockdown.py`) | 13 failed / 3 passed / 392 subtests — identical attributed population as D4a |
| **New non-lockdown failures** | **Zero** |

**XM8 preservation:**

- Manifest `tests/fixtures/mvp/lockdown_manifest.json`: SHA-256
  `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399,
  status X.M.8 LOCKED, file untouched (verified at IMP03/IMP05 and at close).
- Drift ledger D4B addendum appended: **D4B-1** `stage_executor.py`
  `5a4258ba…` → `c8885e13…` (authorised); **D4B-2** NEW non-member `cce_adapter.py`
  `17bb0f12…` (D7 pin candidate); **D4B-3** non-member `accepted_output_journal.py`
  `d3f6394a…` → `f20b64a2…` (D7 pin candidate).
- **13 attributed lockdown subfailures remain recorded FAILURES** pending the
  Authority-reserved D7 re-freeze; no failure relabelled PASS; **zero unexplained drift**.
- CCE engine: `cognition/consensus/engine.py` `e0ce4ec9…` — byte-identical, behaviourally
  unchanged, adapter-only integration (AC01).

## D4B-D15 — Residual Concerns and Qualifications

1. **Q-D4B-1 (F31, journal-boundary replay):** recorded-replay evidence is exercised at the
   journal boundary (record retrieval, digest reconstruction, tamper detection, zero
   provider/rediscovery calls); the EMR replay harness itself does not yet consume
   `CollectiveOutcomeRecord`. Wiring collective-outcome consumption into the replay harness
   remains a recorded successor item.
2. **Q-D4B-2 (component halves, F19/F24):** F19 and F24 additionally carry component-level
   halves (projection/absence semantics; ranking permutation invariance). Both also carry
   authored e2e realisations, so no mandatory authored requirement rests on component-only
   evidence.
3. **Q-D4B-3 (engine score dict collapse):** the engine's `scores` mapping collapses
   duplicate `persona_id`s; equal or missing scores fall back to the engine_fallback 0.0,
   producing a top-group tie → `NO_AGREEMENT` / `cce_ranking_tie`. DECIDED fixtures
   therefore require distinct authored scores. Recorded as accepted adapter-level
   determinism behaviour: the reproduced stable sort (never the engine's incidental
   ordering) defines the ranking, and ties are explicit non-convergence.
4. **Q-D4B-4 (engine veto mode-level only):** the engine's `veto_triggered` is consequential
   at mode level only and is evidenced separately (`veto_basis: engine_dissent_ratio`) from
   the binding member-level governed veto (`veto_basis: member_dissent_threshold_met`).
   The engine dissent ratio never silently substitutes the institutional veto.
5. **Q-D4B-5 (preservation):** the M7 exempt-surface static test carries a stale digest pin
   for `stage_executor.py` (attributed to D4B-1), and the 13 XM8 lockdown subfailures remain
   recorded failures pending D7. Both are expected, attributed preservation consequences,
   not product regressions.
6. **Q-D4B-6 (optional-null omission):** in the `ws6d-collective-outcome:1.0` schema,
   optional-null fields (e.g. `decision.value` on non-converged outcomes) are OMITTED rather
   than emitted as nulls; downstream addressability of an absent value fails explicitly
   (accepted WS-3 absence semantics, unchanged).

## D4B-D16 — Final Milestone Recommendation

**Classification: GREEN. Recommendation: CONTINUE — STOP at the D4b/D5 checkpoint.**

D4b has satisfied its authorised implementation, conformance, governance, replay and interim
preservation obligations: all 16 IMP gates, all 24 AC gates and all 32 fixtures pass; the CCE
engine is byte-identical and behaviourally unchanged with adapter-only integration; CCE
ranking, Equal-Voice agreement and institutional adjudication remain distinct; ranking ties
and model conflicts produce explicit non-convergence; member-level participation and veto
remain authoritative; legacy WS6-C/D4a behaviour is byte-compatible; the XM8 manifest is
untouched with additive, attributed drift only.

**D5 (multi-round deliberation, Chairman procedure, Arbiter adjudication) is NOT authorised
and requires a separate Authority CONTINUE direction. No remote push, no XM8 re-freeze, no
historical rewriting.**
