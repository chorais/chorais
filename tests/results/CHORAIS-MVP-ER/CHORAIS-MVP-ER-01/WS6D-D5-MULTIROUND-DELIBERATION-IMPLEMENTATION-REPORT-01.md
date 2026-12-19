# WS6-D D5 — Multi-Round Deliberation, Chairman Procedure, Appointed Arbiter and Governed Conflict Resolution Implementation Report

| | |
| --- | --- |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Phase / Milestone | WS6-D / D5 |
| Governing plan | AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D5-MULTIROUND-DELIBERATION-IMPLEMENTATION-PLAN-AND-ACCEPTANCE-01 (recorded verbatim in this directory) |
| Predecessor evidence | WS6D-D4B-CCE-INTEGRATION-IMPLEMENTATION-REPORT-01.md (D4b accepted GREEN with six qualifications); D4b Authority Checkpoint Disposition (CONTINUE TO D5) |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Authority | figurativelycthulhu |
| Status | COMPLETE — GREEN recommendation; STOP before D6 (D6 NOT RELEASED) |
| Rollback anchor | `5fd43c4d` (post-D4b accepted baseline; complete hash verified; intact at D5 close) |

**Headline:** bounded multi-round deliberation, procedural-only Chairman authority,
explicitly appointed and governance-admitted Arbiter adjudication, authored
conflict-resolution strategies and valid non-convergence were implemented ADDITIVELY
inside the single canonical cluster executor (`chorais/runtime/stage_executor.py` —
the only implementation surface changed, ledger D5-1). The CCE engine remains
byte-identical; the XM8 manifest is untouched (399 members, LOCKED); all eighteen
acceptance fixtures and all eighteen acceptance gates PASS; the complete targeted
regression population is green with zero new non-lockdown failures and zero
unexplained drift.

---

## D5-D01 — Opening and Risk Checklist

D5-RISK01..RISK16 were completed before the first behavioural edit.

| Gate | Requirement | Result | Evidence |
| --- | --- | --- | --- |
| RISK01 | D4b acceptance recorded | PASS | Authority Checkpoint Disposition recorded verbatim at commit `b189cc1f` (records-only) |
| RISK02 | Current HEAD and working tree attributed | PASS | HEAD `b189cc1f` (parent = rollback anchor `5fd43c4d`); working tree carries the D5 `stage_executor.py` edit set |
| RISK03 | XM8 manifest and membership verified | PASS | File-bytes SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, 399 members, LOCKED, untouched |
| RISK04 | Existing 13 XM8 discrepancies reconciled | PASS | 1:1 against ledger-attributed members; zero unexplained |
| RISK05 | Exact D5 certified surfaces identified | PASS | Implementation: `chorais/runtime/stage_executor.py` ONLY. New: the D5 acceptance suite (non-member). No new runtime files |
| RISK06 | Current stage executor digest verified | PASS | Pre-edit digest `c8885e13832a18597dfe09e9251f59779475b58b15414ff33352a024b1b187cd` = the accepted D4B-1 value (verified against `HEAD:chorais/runtime/stage_executor.py` and the D4b milestone commit `ee6050b2`) |
| RISK07 | Existing three-mode behaviour baselined | PASS | D4b suite 36 + D4a 29+4 + D1 41 = canary population 106 passed, 4 subtests — green pre-edit |
| RISK08 | Round-ceiling contract specified | PASS | `max_rounds` must be a positive bounded integer under `bounded_deliberation`; ceiling checked BEFORE every continuation round (~L1888) |
| RISK09 | Governance revalidation point specified | PASS | Governance is revalidated before EVERY round's member dispatch (DS-03 wire-call evidence) |
| RISK10 | Chairman permission vocabulary closed | PASS | `WS6D_CHAIRMAN_PERMISSIONS = {"manage_rounds"}` (~L238) |
| RISK11 | Arbiter permission vocabulary closed | PASS | `WS6D_ARBITER_PERMISSIONS` (~L239) with conflict-class → permission map `WS6D_DELIBERATION_ARBITER_PERMISSION_BY_CLASS` (~L251) |
| RISK12 | Conflict-resolution precedence confirmed | PASS | Governance refusal > binding veto > decided outcome > model conflict > deadlock/insufficient agreement > authorised deliberation > authorised adjudication > authorised escalation > final unresolved outcome (plan §8; verified by DS-06/DS-10/DS-14) |
| RISK13 | Round identity and journal boundary confirmed | PASS | Zero-based round indices; journal invocation seed `index + 1 + round * len(persona_rows)` degenerating to the accepted D4b value `index + 1` at round 0 (byte-identity) |
| RISK14 | Rollback anchor identified | PASS | `5fd43c4d` verified; accepted D4b digests recorded (D4B-1/2/3 values) |
| RISK15 | Targeted regression baseline recorded | PASS | Pre-edit baselines: canaries 106+4; D4b 36; D2/D3 277+10; WS-3 249+46; M7 exempt 22+1 attributed; lockdown 13F/3P/392 |
| RISK16 | No excluded certified surface requires modification | PASS | Zero excluded-surface edits (below) |

**Changed-surface inventory** (complete; every path checked against the XM8 manifest):

| Path | XM8 status | Change |
| --- | --- | --- |
| `chorais/runtime/stage_executor.py` | Member, PINNED-AND-DRIFTED (ledger D5-1) | Additive D5 implementation (§D5-D02..D08); superseded digest `c8885e13…` → `bb13090fc6ca38c4b7bbc1e240a56ef211243361ef495ff4e91a004bf89309b9` |
| `tests/unit/test_ws6d_d5_multiround_deliberation.py` | Non-member (NEW) | D5 acceptance suite: 17 e2e fixtures (DS-01..DS-16, DS-18) + 13 institutional-validation component tests + 4 strategy supplements + 1 preservation pin (35 tests) |
| `tests/results/.../WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` | Non-member | Additive D5 addendum (entry D5-1) |
| This report; session log; Working State | Non-member | Additive records |

**Excluded surfaces — ZERO modified.** `cognition/consensus/engine.py` verified
byte-identical (`e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f`,
executable pin `test_ds17_cce_engine_byte_identical`); grammar and generated parser,
Registry implementations, provider transports, `chorais/runtime/parallel_coordinator.py`,
WS-4 coordinator and unrelated EMR record contracts untouched.
`chorais/runtime/cce_adapter.py` re-verified at its D4B-2 value `17bb0f12…` and
`chorais/runtime/accepted_output_journal.py` at its D4B-3 value `f20b64a2…` — both
UNCHANGED at D5. No stop condition triggered at any point.

## D5-D02 — Round Contract and Validation

All D5 configuration validation is PRE-DISPATCH (zero provider calls on any invalid
configuration; DS-07, all validation component tests):

- **Deliberation contract** (`_ws6d_deliberation_contract`, ~L1641): derived from the
  authored `conflict_resolution` block. `fail_explicit` (the safe default, including
  every non-WS6-D pathway and legacy mode-absent clusters) yields contract `None` and
  deliberates NOT. `bounded_deliberation` requires a positive bounded integer
  `max_rounds` (carried as `round_ceiling`). `appointed_arbiter` and `escalation` are
  single-evaluation strategies — an authored `max_rounds` under them is INERT (no
  `round_ceiling` evidence key, exactly one round; supplement test).
- **Closed strategy vocabulary** `WS6D_DELIBERATION_STRATEGIES = {fail_explicit,
  bounded_deliberation, appointed_arbiter, escalation}` (~L188); unknown strategies fail
  before dispatch.
- **Institutional validation** (inside `_ws6d_validate_collective_decision`, ~L4148, and
  `_ws6d_validate_authority_permissions`, ~L4685): dual-form Chairman/Arbiter
  appointments (mapping form `member_alias` + `authority`; legacy string form for the
  arbiter = appointment WITHOUT authority). Closed permission vocabularies; duplicate
  authority entries, unknown permissions, unknown appointment keys, missing member
  alias and unresolvable member alias (`collective_decision_authority_unresolvable`)
  all fail validation. A legacy string arbiter validates to authority `()` — it names
  the arbiter but grants NOTHING (component-verified; e2e supplement shows the
  unresolved outcome stands VERBATIM with `authority == []` evidence).
- **No appointment is inferred from a persona name** — the alias must resolve to a
  declared cluster member alias and the permission must be explicitly authored.

## D5-D03 — Multi-Round Execution

- The accepted single-evaluation pathway is WRAPPED (`_ws6d_deliberation_step`, ~L1773)
  in a bounded round loop inside the canonical cluster executor (~L6945). The wrap is
  re-indentation only — zero `def`/contract lines removed in the diff — and round 0 is
  byte-identical to the accepted D4b behaviour (`round_base_counter == base_counter`;
  journal invocation seed degenerates to `index + 1`; `__tool_call_count__` seed
  unchanged). DS-16 and the full thirteen-suite regression confirm byte-compatible
  legacy behaviour.
- Each round receives an explicit, immutable view of prior-round evidence; no implicit
  mutable shared state (R-D5-09 control). Member revisions are attributed to the same
  logical member with distinct round attribution; earlier round evidence is never
  mutated (DS-04).
- Governance is revalidated BEFORE every round's member dispatch: a member refused
  after round 0 makes ZERO round-1 provider calls (DS-03 wire-call assertions) and its
  refusal is attributable in provenance.
- Continuation requires: an authored `bounded_deliberation` contract, a remaining round
  allowance (checked before every continuation, ~L1888), a continuable unresolved
  conflict class, no binding veto / governance refusal / terminal prohibition, and
  (where appointed) Chairman convening (§D5-D04).
- Ceiling exhaustion produces `CEILING_EXCEEDED` / `deliberation_ceiling_exhausted` —
  exactly `max_rounds` rounds execute, never one more (DS-01: rounds 0,1,2 under a
  three-round ceiling; DS-12: rounds 0,1 under a two-round ceiling, consumed
  downstream via the accepted WS-3 resolver as a VALID outcome).
- A successful bounded deliberation reaches DECIDED with the deciding round correctly
  identified and no unnecessary additional round (DS-11: round 0 disagreement → round 1
  agreement, exactly two rounds).

## D5-D04 — Chairman Procedural Contract

- The Chairman is OPTIONAL and procedural ONLY. An appointed Chairman with
  `manage_rounds` convenes continuation rounds; the outcome's round records carry
  `convened_by` attribution (DS-05: appointment resolves through PPRST, canonical
  persona identity preserved, no privilege from the persona name).
- `WS6D_CHAIRMAN_PERMISSIONS = {"manage_rounds"}` is CLOSED. A Chairman has no casting
  vote, no veto, no adjudication authority, cannot appoint an Arbiter, cannot change
  weights, mode, or ceiling (DS-06: an attempted unauthorised action is rejected, the
  existing collective decision stands unchanged, failure attributable to the attempted
  permission).
- DS-10: an Equal-Voice 50/50 DEADLOCK with a Chairman present REMAINS DEADLOCK — no
  implicit deciding vote, no Arbiter invoked without appointment and authority.

## D5-D05 — Arbiter Appointment and Adjudication

- An Arbiter MUST be explicitly appointed (mapping form) AND governance-admitted AND
  hold a declared authority covering the presented conflict class
  (`WS6D_DELIBERATION_ARBITER_PERMISSION_BY_CLASS`: MODEL_CONFLICT →
  `resolve_model_conflict`, DEADLOCK → `resolve_deadlock`).
- DS-08: a Both-mode MODEL_CONFLICT with an authorised, admitted Arbiter is resolved
  with typed adjudicated value, recorded rationale, governance admission evidence and
  final-outcome identification of the adjudicating authority
  (`arbiter_adjudication` outcome evidence: `attempted`/`authorised`/`authority`/
  `conflict_class`/`permission`/`rationale`/`governance_admitted`/member identity).
  Exactly one round executes; no unnecessary continuation.
- A conflict class OUTSIDE the declared authority keeps the unresolved outcome VERBATIM
  with explicit not-authorised evidence naming the required permission
  (`arbiter_class_not_authorised`; supplement: a `resolve_deadlock`-only Arbiter cannot
  resolve MODEL_CONFLICT).
- DS-09: a governance-refused or absent Arbiter is NEVER substituted and never
  implicitly replaced — the outcome is `AUTHORITY_UNAVAILABLE` / `arbiter_unavailable`
  (the evaluation itself completed correctly), with zero unauthorised provider calls.
  Actual execution/integrity failures retain their existing classifications.

## D5-D06 — Conflict-Resolution and Escalation

- The four authorised strategies behave exactly as planned:
  `fail_explicit` returns the unresolved collective outcome with NO deliberation
  evidence (legacy default; DS-10/DS-16);
  `bounded_deliberation` continues within the authored ceiling (DS-01/DS-11/DS-12);
  `appointed_arbiter` invokes the explicitly appointed and admitted Arbiter (DS-08/DS-09);
  `escalation` (the authored realisation of the plan's `escalate`; see §D5-D13) produces
  the attributable `ESCALATED` / `unresolved_conflict_escalated` outcome with
  `resolution.result == "escalated"`.
- No silent fallback exists between strategies. Precedence: a later step never
  overrides a terminal restriction from an earlier step (governance refusal and binding
  veto always win; DS-14).
- Valid non-convergence is preserved everywhere: `DEADLOCK`, `NO_AGREEMENT`,
  `VETOED`, `MODEL_CONFLICT`, `CEILING_EXCEEDED`, `AUTHORITY_UNAVAILABLE`, `ESCALATED`
  are completed collective execution outcomes — never runtime failures; `decision.value`
  is omitted and `value_present` false whenever no decision is reached; the calling
  Scena can inspect status and reason through the accepted WS-3 single resolver
  (DS-12 downstream consumption of BOTH `decision_status` and `reason.code`).

## D5-D07 — Round Identity and Provenance

- Round indices are ZERO-BASED, monotonic and unique within the stage execution
  (plan §5 recommended convention): the initial evaluation is round 0; a three-round
  ceiling permits rounds 0, 1 and 2 — never four evaluations (DS-01).
- Every round record carries: `round_index`, `decision_mode`, `decision_status`,
  `reason_code`, `member_statuses`, `eligible_member_count`, `convened_by`,
  `termination` — plus deliberation-level `strategy`, `round_ceiling` (where authored
  under bounded_deliberation), `rounds_executed`, `final_round_index` and terminal
  `termination` classification.
- Journal round identity: per-round invocation indices are distinct and deterministically
  interleaved (seed `index + 1 + round * len(persona_rows)`; round 0 byte-identical to
  the accepted D4b seed). DS-15 verifies distinct monotonic invocation indices, stable
  per-persona identity, reproducible per-round evidence and no evidence collision across
  three rounds.
- Repeated execution produces identical ordering and outcome evidence (DS-02:
  two-run trace comparison).

## D5-D08 — Governance and Refusal

- Governance refusal is binding EVERYWHERE: a refused member is absent from CCE ranking
  candidates and eligible member output keys, absent from the Equal-Voice eligible
  population and dissent/veto participation, attributable in
  `provenance["arbitration"]["refused_members"]`, and can NEVER be overridden by an
  Arbiter — DS-14: with Explorer refused, the appointed Arbiter decides only over the
  admitted population and the majority stands.
- Revalidation is per-round (DS-03): a previously admitted member refused before round 1
  makes zero round-1 provider calls; no unauthorised contribution influences any
  decision.
- A refused Arbiter exercises no adjudication authority (DS-09; AUTHORITY_UNAVAILABLE).

## D5-D09 — DS-01..DS-18 Fixture Evidence

All fixtures executed with executable assertions in
`tests/unit/test_ws6d_d5_multiround_deliberation.py` — **35 passed** (17 e2e authored
Chord fixtures DS-01..DS-16 + DS-18, 13 institutional-validation component tests, 4
strategy supplements, 1 preservation pin). Evidence classification: **A** = authored
end-to-end Chord execution, **C** = component-level, **S** = static/digest pin.

| Fixture | Subject | Test | Result | Class |
| --- | --- | --- | --- | --- |
| DS-01 | Round ceiling enforcement | `test_ds01_round_ceiling_enforcement` | PASS | A |
| DS-02 | Deterministic round ordering | `test_ds02_deterministic_round_ordering` | PASS | A |
| DS-03 | Governance revalidation per round | `test_ds03_governance_revalidation_per_round` | PASS | A |
| DS-04 | Member revision attribution | `test_ds04_member_revision_attribution` | PASS | A |
| DS-05 | Chairman appointment and convening | `test_ds05_chairman_appointment_and_convening` | PASS | A |
| DS-06 | Chairman has no casting vote or veto | `test_ds06_chairman_has_no_casting_vote_or_veto` | PASS | A |
| DS-07 | Arbiter appointment (+ negative: invalid appointment fails pre-dispatch) | `test_ds07_invalid_appointment_fails_before_dispatch` (negative, A) + `test_arbiter_mapping_appointment_valid` / `test_chairman_mapping_appointment_valid` / list-authority forms (positive validation, C) | PASS | A + C |
| DS-08 | Bounded arbiter adjudication | `test_ds08_bounded_arbiter_adjudication` | PASS | A |
| DS-09 | Missing or refused Arbiter | `test_ds09_missing_or_refused_arbiter` | PASS | A |
| DS-10 | No implicit casting vote | `test_ds10_no_implicit_casting_vote` | PASS | A |
| DS-11 | Bounded deliberation reaches agreement | `test_ds11_bounded_deliberation_reaches_agreement` | PASS | A |
| DS-12 | Ceiling exhaustion consumed downstream | `test_ds12_ceiling_exhaustion_consumed_downstream` | PASS | A |
| DS-13 | Model-conflict preserved across rounds | `test_ds13_model_conflict_preserved_across_rounds` | PASS | A |
| DS-14 | Governance refusal cannot be overridden | `test_ds14_governance_refusal_cannot_be_overridden` | PASS | A |
| DS-15 | Round identity and provenance | `test_ds15_round_identity_and_provenance` | PASS | A |
| DS-16 | Legacy three-mode compatibility | `test_ds16_legacy_three_mode_compatibility` | PASS | A |
| DS-17 | Tight blast-radius regression (engine-immutability pin + §D5-D11 population) | `test_ds17_cce_engine_byte_identical` (S) + §D5-D11 | PASS | S + run |
| DS-18 | XM8 preservation and milestone boundary | `test_ds18_xm8_manifest_unchanged` (S) + ledger D5-1 + close verification | PASS | S + records |

Component supplements (institutional validation, 13 tests): chairman/arbiter mapping
appointments, list-form authority (programmatic route), closed permission vocabulary
failure, unknown appointment keys, missing member alias, undeclared authority,
duplicate authority entries, legacy string arbiter (no authority). Strategy
supplements (4 tests): escalation outcome; legacy string arbiter exercises no
adjudication; `appointed_arbiter` `max_rounds` inert; arbiter class not authorised for
MODEL_CONFLICT.

## D5-D10 — D5-01..D5-18 Acceptance Matrix

**18/18 PASS.**

| Gate | Fixture | Subject | Result |
| --- | --- | --- | --- |
| D5-01 | DS-01 | Round ceiling (exactly 3 rounds, no fourth) | PASS |
| D5-02 | DS-02 | Deterministic ordering | PASS |
| D5-03 | DS-03 | Governance revalidated each round | PASS |
| D5-04 | DS-04 | Member revisions attributable | PASS |
| D5-05 | DS-05 | Chairman appointment validated | PASS |
| D5-06 | DS-06 | Chairman procedural authority bounded | PASS |
| D5-07 | DS-07 | Arbiter appointment validated | PASS |
| D5-08 | DS-08 | Arbiter authority limited to authorised conflicts | PASS |
| D5-09 | DS-09 | Missing/refused Arbiter handled explicitly | PASS |
| D5-10 | DS-06 + DS-10 | No implicit casting vote or veto | PASS |
| D5-11 | DS-11 | Successful bounded deliberation reaches agreement | PASS |
| D5-12 | DS-12 | Ceiling exhaustion produces valid non-convergence | PASS |
| D5-13 | DS-13 | Model-conflict evidence preserved across rounds | PASS |
| D5-14 | DS-14 | Governance refusal cannot be overridden | PASS |
| D5-15 | DS-15 | Round identity and decision evidence attributable | PASS |
| D5-16 | DS-16 | Legacy three-mode execution remains compatible | PASS |
| D5-17 | DS-17 | Targeted regression passes (§D5-D11); engine unchanged | PASS |
| D5-18 | DS-18 | XM8 drift fully attributed; preservation verified | PASS |

## D5-D11 — Targeted Regression and XM8 Drift

**Targeted regression (plan §16 population; all numbers re-verified at close):**

| Population | Result |
| --- | --- |
| D5 suite (`test_ws6d_d5_multiround_deliberation.py`) | 35 passed |
| Thirteen-suite WS6-B/C/D/WS5A batch (incl. D4a, D1, D4b suites) | 399 passed, 8 subtests passed (364 baseline + 35 D5) |
| D2 L1–L5 + D3 CSP batch | 277 passed, 10 subtests passed |
| WS-3 binding/replay batch | 249 passed, 46 subtests passed |
| EMR replay-reuse (`test_emr_replay_reuse.py`) | 17 passed |
| M7 exempt surfaces (`test_ws6c_m7_fix_native_format_correction.py`) | 22 passed, **1 FAILED** — the same stale post-M7 digest pin for `stage_executor.py` (`test_exempt_surfaces_byte_identical_to_post_m7_baseline`), attributed to the supersession chain D4B-1 → D5-1 (expected stale-pin consequence of the authorised supersession, not a product regression) |
| XM8 lockdown suite (`tests/mvp/test_xm8_lockdown.py`) | 13 failed / 3 passed / 392 subtests — identical attributed population as D4b (with `stage_executor.py` now held at the D5-1 superseded digest `bb13090f…`) |
| **New non-lockdown failures** | **Zero** |

**XM8 preservation:**

- Manifest recomputed at close: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399, LOCKED, file untouched (DS-18 pin).
- Interim drift ledger: one new entry **D5-1** (`stage_executor.py`, `c8885e13…` → `bb13090f…`); `cce_adapter.py` and `accepted_output_journal.py` re-verified unchanged at their D4B values. Zero unexplained drift.
- The 13 attributed lockdown subfailures remain recorded FAILURES pending the Authority-reserved (D7) re-freeze; no failure relabelled PASS; no manifest modification or re-freeze performed.
- `cognition/consensus/engine.py` byte-identical at `e0ce4ec9…` (executable pin).

## D5-D12 — Risk Register and Rollback Readiness

**R-D5-01..R-D5-14 disposition** (plan §10 rubric):

| Risk | Disposition | Control evidence |
| --- | --- | --- |
| R-D5-01 Unbounded rounds | CONTROL VERIFIED | Hard ceiling checked before every continuation (~L1888); DS-01/DS-12 exact round counts |
| R-D5-02 Duplicate invocation | CONTROL VERIFIED | Explicit round identity + journal invocation attribution (DS-15); repeated execution deterministic (DS-02) |
| R-D5-03 Governance drift | CONTROL VERIFIED | Per-round revalidation; refused member makes zero round-1 provider calls (DS-03) |
| R-D5-04 Implicit authority | CONTROL VERIFIED | Closed permission vocabularies; unknown/duplicate/missing authority fail pre-dispatch (component tests; DS-06/DS-07) |
| R-D5-05 Veto bypass | CONTROL VERIFIED | Terminal veto precedence preserved; DS-14 |
| R-D5-06 Member identity loss | CONTROL VERIFIED | PPRST member IDs stable across rounds; revisions linked to one logical member (DS-04/DS-15) |
| R-D5-07 Non-deterministic ordering | CONTROL VERIFIED | DS-02 two-run identical ordering evidence |
| R-D5-08 Incorrect convergence | CONTROL VERIFIED | Typed decision evaluation; no fabricated decision value on any unresolved path (DS-01/DS-09/DS-12) |
| R-D5-09 Shared mutable state | CONTROL VERIFIED | Immutable prior-round evidence snapshots; earlier rounds never mutated (DS-04) |
| R-D5-10 Journal identity collision | CONTROL VERIFIED | Round-shifted invocation seed with round-0 byte-identity; distinct per-round attribution (DS-15) |
| R-D5-11 Legacy regression | CONTROL VERIFIED | DS-16 byte-compatible; canaries 106+4; thirteen-suite batch 399+8 green |
| R-D5-12 Preservation drift | CONTROL VERIFIED | Ledger D5-1; DS-18 manifest pin; zero unexplained drift |
| R-D5-13 Scope expansion | CONTROL VERIFIED | No mesh/recovery/scheduler code; excluded surfaces byte-verified unchanged |
| R-D5-14 Error conflation | CONTROL VERIFIED | Separate `execution_status` / `decision_status` throughout; ceiling exhaustion and AUTHORITY_UNAVAILABLE are completed outcomes consumed downstream (DS-12) |

No risk OPEN WITH MITIGATION, BLOCKING or silently omitted.

**Rollback readiness (D5-RB01..RB12):** the anchor `5fd43c4d` and the accepted D4b
digests (D4B-1/2/3) are recorded; additive governance records are separable from the
implementation surface (single-file implementation change makes Level-2 restoration a
one-file revert to `c8885e13…`); Registry/CCE-engine/journal invariance is executable-
pinned; D4b compatibility regression is defined (thirteen-suite batch). **No rollback
was triggered during D5** — RB01..RB12 were not exercised and remain documented
procedure. No destructive reset or historical rewrite performed.

## D5-D13 — Residual Qualifications and D6 Dependencies

The following qualifications are recorded; none blocks D5 acceptance:

| # | Qualification |
| --- | --- |
| Q-D5-1 | The authored Chord mapValue carriage carries ONE permission value per appointment; list-form authority (`authority: ["a","b"]`) is validated and exercised through the PROGRAMMATIC contract route only (component tests). Authored multi-permission appointments are not expressible in the current grammar carriage; the mapping form with a single permission is the authored surface |
| Q-D5-2 | The authored strategy key is `escalation`, realising the plan's conceptual `escalate` strategy (naming divergence recorded; semantics identical: attributable ESCALATED outcome) |
| Q-D5-3 | `appointed_arbiter` is a single-evaluation strategy: an authored `max_rounds` is INERT (no `round_ceiling` evidence key, exactly one round) |
| Q-D5-4 | The legacy D1 string arbiter appointment remains valid but declares NO authority: it never adjudicates and the unresolved outcome stands VERBATIM with `authority == []` evidence |
| Q-D5-5 | Duplicate authored weight keys collapse during AST/IR normalisation before validation (carried from Q-D4A-1; diagnostic limitation unchanged) |
| Q-D5-6 | The deciding round's record is appended at outcome finalisation (FINALE append); earlier round records are immutable — round attribution for the deciding round is carried by the finalisation append rather than an in-loop append |
| Q-D5-7 | **D6 dependency (Q-D4B-1 carried):** collective-outcome replay is verified at the journal boundary only; replay-harness consumption is NOT wired. Per the D4b checkpoint disposition, D6 institutional provenance and replay MUST explicitly assess whether replay-harness consumption is necessary for final WS6-D acceptance; journal-boundary evidence alone SHALL NOT be represented as completed replay-harness integration |

No frozen contract required incompatible modification; no standing pause was engaged;
no stop condition (plan §17) occurred at any point.

## D5-D14 — Final Milestone Recommendation

**GREEN.** D5 satisfied its authorised scope: bounded multi-round deliberation with
deterministic round identity, governance revalidation per round, procedural-only
Chairman authority, explicitly appointed and governance-admitted Arbiter adjudication,
authored conflict-resolution strategies, valid non-convergence, full calling-Scena
addressability, journalled decision evidence and legacy byte-compatibility — with the
CCE engine byte-identical, the XM8 manifest untouched, all 35 acceptance tests, all 18
gates and the complete targeted regression population green, and zero new
non-lockdown failures.

**Recommendation: D5 ACCEPTED; request Authority checkpoint. D6 (replay-harness
integration and institutional provenance) SHALL NOT commence without an explicit
Authority CONTINUE direction. D5 stops here.**

No remote push, XM8 re-freeze or historical rewriting has been performed.
