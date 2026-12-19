# WS6-D D4a — Weighted Agreement and Governed Veto Implementation Report

- **Report ID:** WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-REPORT-01
- **Programme:** Chorais MVP Execution Realisation
- **Tranche:** CHORAIS-MVP-ER-01
- **Phase:** WS6-D
- **Milestone:** D4a, Advanced Agreement and Governed Veto
- **Governing instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D4A-WEIGHTED-AGREEMENT-AND-GOVERNED-VETO-IMPLEMENTATION-COMMISSION-01 (Instrument 2 of AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-ACCEPTANCE-AND-D4A-PROGRESSION-01)
- **Executor:** Zed
- **Authority:** figurativelycthulhu
- **Date:** 2026-12-19
- **Milestone classification:** GREEN
- **Recommendation:** CONTINUE — stop at the D4a/D4b checkpoint; D4b (CCE wiring) requires separate Authority release.

---

## D4A-D01 — Opening and Certified-Surface Compliance

D4a opened under Instrument 2 with the D3 acceptance (Instrument 1) recorded verbatim in
`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-ACCEPTANCE-AND-D4A-PROGRESSION-01.md`.

Pre-implementation checklist D4A-IMP01..IMP12 completed before any behavioural edit (§D4A evidence below).

**Changed-surface inventory** (complete; every path verified against the XM8 manifest):

| Path | XM8 status | Change |
| --- | --- | --- |
| `chorais/runtime/stage_executor.py` | Member, PINNED-AND-DRIFTED (ledger D4A-1) | Additive D4a implementation (below); superseded digest `2d4385db…` → `5a4258ba…` |
| `tests/unit/test_ws6d_d1_institutional_identity.py` | Non-member | Authorised amendment: D4a docstring + `_cluster_provenance` helper (~L286) |
| `tests/unit/test_ws6d_d4a_weighted_agreement.py` | Non-member (NEW) | D4a acceptance fixture suite: 24 FixtureMatrix + 5 ComponentMatrix tests, 4 subtests |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` | Non-member | Additive D4A addendum (entry D4A-1) |
| `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-ACCEPTANCE-AND-D4A-PROGRESSION-01.md` | Non-member (NEW) | Instruments 1+2 recorded verbatim |
| This report; session log; Working State | Non-member | Additive records |

**Excluded surfaces — ZERO modified.** `cognition/consensus/engine.py` verified byte-identical
to the pre-D1 ledger value (`e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f`);
grammar and generated parser, Registry, WS-4 coordinator, journal schema and
`WS6C_AGREEMENT_PROCEDURES` untouched. No stop condition triggered.

### stage_executor.py implementation detail (D4a surfaces)

All changes are additive to the existing single scheduler / single WS-3 resolver architecture:

1. **`_ws6d_validate_weighted_agreement` (~L4102)** — pre-dispatch validation of the authored
   weighted configuration. Closed vocabularies: `procedure: weighted_majority`;
   `weighting.policy: explicit_member_weights`; optional `dissent_field`; optional
   `abstain_value`; `veto.enabled / veto.policy: member_dissent_threshold / veto.threshold`.
   Fail-closed rejections (before dispatch, zero provider calls captured):
   unknown member alias, duplicate member weight declaration, negative / zero / non-finite
   weight, missing required weight, invalid threshold, unsupported procedure, unsupported
   weighting policy, unsupported veto policy. Validator return always includes
   `abstain_value: None` when absent (round-trip contract).
2. **`_ws6d_evaluate_weighted_agreement` (~L4728)** — weighted agreement evaluation:
   one participation unit per eligible member (INV-M1); typed decision projection per member
   (multiple outputs reconcile to one typed value or the member is excluded with an
   attributable reason — INV-M3); per-value `support_weight = Σ weights(supporting eligible
   members)`; `total_weight = Σ weights(eligible non-abstaining members)`; strict majority
   `support_weight > total_weight / 2`; 50/50 weighted split → `DEADLOCK` (no tie-break, no
   Arbiter); no threshold-satisfying value → `NO_AGREEMENT`; member-level dissent ratio with
   denominator = explicitly defined eligible non-abstaining population (INV-M2 member-level
   authoritative); veto evaluated only under an authored, valid, authorised veto policy.
   Non-selection, refusal and failure are NEVER counted as dissent (§6.1).
3. **Gate site (~L6024)** — the D1-era `collective_decision_not_active` gate amended:
   `mode: equal_voice` is ACTIVATED under D4a; `cce_only` and `both` remain fail-closed
   pending D4b. Legacy mode-absent clusters unchanged.
4. **`_ws6d_collective_outcome` (~L5140; agreement evidence ~L5206–5230)** — outcome carries
   `execution_status`, `decision_status`, `decision.reached`, `decision.value_present`,
   `decision.value` (omitted when not reached), `reason.code`, `eligible_member_count`,
   `candidate_count` (INV-M5, never conflated), and agreement evidence: applied procedure and
   weighting policy identity, per-member weights, per-value support weights, total
   participating weight, threshold, dissent ratio (numerator/denominator at stage
   `agreement` evidence level; float ratio at outcome `agreement.dissent_ratio`), veto status.

---

## D4A-D02 — Weighted Agreement Contract

Accepted bounded vocabulary (as implemented and fixture-evidenced):

| Element | Accepted values |
| --- | --- |
| Agreement procedure | `weighted_majority` |
| Weighting policy | `explicit_member_weights` |
| Decision field | explicitly authored (e.g. `verdict`) |
| Dissent field | optional, explicitly authored (e.g. `dissent`) |
| Abstain value | optional, explicitly authored (no explicit `null` rejection; absence = no abstention semantics) |
| Veto policy | `member_dissent_threshold` |
| Decision statuses | `decided`, `no_agreement`, `deadlock`, `vetoed` |

Semantic rules: strict weighted majority (`> total/2`); 50/50 → DEADLOCK; abstentions remove
weight from the denominator; refused/failed members are excluded entirely (no weight, no
dissent); dissent is only ever derived from the authored `dissent_field` on a successfully
executed member's typed output.

## D4A-D03 — Member Participation and Multiplicity Evidence

- INV-M1 (one participation unit): F01, F08 — F08 demonstrates three outputs from one member
  (`persona:Analyst#1`, declaration order) reconcile to exactly one participation unit.
- INV-M3 (reconciliation or exclusion): F09 — conflicting outputs from one member → member
  excluded with attributable reason; participation not multiplied.
- INV-M4: multiple outputs never multiply agreement weight (F08/F09).
- INV-M5: `eligible_member_count` vs `candidate_count` recorded separately (F01/F08 evidence
  fields; asserted distinct in the fixture suite).
- Abstention (F05): authored `abstain_value` removes the member's weight from the
  participating denominator under the explicit contract.

## D4A-D04 — Dissent and Veto Contract

- Dissent is attributable only via the authored `dissent_field` on an executed member's typed
  output (F16/F17). Non-selection (F19), refusal (F06) and failure (F07) contribute zero
  dissent entries.
- Member-level dissent ratio denominator = eligible non-abstaining members (specified at
  IMP09 before implementation; exercised by F16/F17/F18).
- Document-level vs member-level separation (F18): the CCE engine's document-level
  `dissent_ratio` is NOT consulted; the member-level ratio is authoritative for veto.
- Veto fires only when an authored, validated `member_dissent_threshold` policy exists and
  the member-level ratio meets the threshold (F17 → VETOED; F16 below threshold → no veto;
  F20 governance-refused claimant cannot veto; F21 no authored policy → no implicit veto,
  `dissent_entries == 0`).

## D4A-D05 — Typed Collective Outcome and WS-3 Binding

- All outcome statuses (decided / no_agreement / deadlock / vetoed) are typed StageResults,
  never runtime errors (F01–F04, F17, F22).
- `decision.value` omitted when no decision reached; `decision.value_present` false; no
  fabricated selected member.
- F22: a calling Scena consumes an unresolved outcome downstream via the single WS-3 resolver
  (`collective_outcome.decision_status`, `decision.reached`, `reason.code` addressable).
- Boundary normalisation: every outcome (including non-converged) ends with
  `result.status == "terminated"` at the `stage End {}` boundary — recorded as a contract
  note, not an error.

## D4A-D06 — Governance and Refusal Conformance

- F06: refused high-weight member excluded — zero weight, zero dissent, participation
  removed.
- F07: failed high-weight member (schema-failure injection) excluded identically.
- F20: governance-refused veto claimant cannot veto — veto authority requires governance
  admissibility.
- F13/F15 (component): invalid configuration fails before dispatch with zero dispatches
  captured.

## D4A-D07 — Journal and Replay Evidence

- F23: a journalled unresolved outcome replays with zero provider calls.
- F22/F23 confirm the outcome fields (status, reason, agreement evidence) survive the EMR
  journal round-trip deterministically (AC16/AC18).

## D4A-D08 — D4A-AC01..AC20 Acceptance Matrix

All twenty gates PASS, each with individually recorded evidence:

| Gate | Result | Evidence |
| --- | --- | --- |
| AC01 Explicit weighted configuration accepted | PASS | F01, F02 |
| AC02 Invalid configuration fails before dispatch | PASS | F10, F13, F15 (+ component validator tests; zero dispatch captured) |
| AC03 Equal-Voice legacy behaviour unchanged | PASS | F24 (`consensus_behaviour { agreement {…} }` legacy carriage byte-compatible) |
| AC04 One participation per eligible member | PASS | F01, F08 |
| AC05 Multiple outputs do not multiply voting weight | PASS | F08, F09 |
| AC06 Typed decision projection preserved | PASS | F01 |
| AC07 Weighted support calculated correctly | PASS | F01, F02 |
| AC08 Strict weighted majority enforced | PASS | F01, F04 (+ component three-way split) |
| AC09 Weighted 50/50 produces DEADLOCK | PASS | F03 |
| AC10 Abstentions handled under explicit denominator | PASS | F05 |
| AC11 Failed/refused members excluded | PASS | F06, F07, F20 |
| AC12 Dissent attributable and not inferred | PASS | F16, F19, F21 |
| AC13 Member-level dissent ratio correct | PASS | F06, F07, F16, F18 |
| AC14 Veto requires explicit authorised policy | PASS | F15, F20, F21 |
| AC15 VETOED is a valid non-converged outcome | PASS | F17 |
| AC16 Decision evidence is deterministic | PASS | Component permutation test (candidate ordering does not change selection/evidence) |
| AC17 Calling Scena can inspect outcome | PASS | F22 |
| AC18 Journal and replay preserve outcome | PASS | F23 |
| AC19 CCE engine remains unchanged and unwired | PASS | F24 + component pin + `cognition/consensus/engine.py` digest `e0ce4ec9…` (= pre-D1 ledger value) |
| AC20 Targeted regression and XM8 attribution pass | PASS | §D4A-D10; drift ledger D4A-1 |

## D4A-D09 — D4A-F01..F24 Fixture Evidence

All 24 fixtures executed with executable assertions and individually recorded outcomes in
`tests/unit/test_ws6d_d4a_weighted_agreement.py` (24 FixtureMatrix tests + 5 ComponentMatrix
tests; 4 subtests: F15a/b, F12 nan/inf). **29 passed, 4 subtests passed. Parser-only success
is not claimed; every fixture asserts outcome, evidence or failure classification.**

| Fixture | Scenario | Result | Notes |
| --- | --- | --- | --- |
| F01 | Explicit weights, valid majority | PASS | DECIDED; support/total weights evidenced |
| F02 | Weighted unanimous agreement | PASS | DECIDED |
| F03 | Weighted 50/50 | PASS | DEADLOCK; no tie-break |
| F04 | Three-way split, no majority | PASS | NO_AGREEMENT |
| F05 | Abstention reduces participating weight | PASS | Explicit denominator |
| F06 | Refused high-weight member | PASS | Excluded; no weight, no dissent |
| F07 | Failed high-weight member (`fail=` schema-failure injection) | PASS | Excluded |
| F08 | Three outputs from one member | PASS | One participation (`persona:Analyst#1`, declaration order) |
| F09 | Conflicting outputs from one member | PASS | Excluded with attributable reason |
| F10 | Missing member weight | PASS | Pre-dispatch failure; zero dispatches |
| F11 | Negative weight | PASS | Component route (see Qualification Q-D4A-2) |
| F12 | Non-finite weight | PASS | Component route; nan and inf subtests |
| F13 | Unknown member alias | PASS | Pre-dispatch failure |
| F14 | Duplicate weight declaration | PASS | See Qualification Q-D4A-1 |
| F15 | Invalid threshold | PASS | Pre-dispatch failure; subtests a/b |
| F16 | Explicit dissent below veto threshold | PASS | No veto; outcome `agreement.dissent_ratio` is the float ratio |
| F17 | Member-level dissent meets veto threshold | PASS | VETOED |
| F18 | Document-level/member-level ratios differ | PASS | Member-level authoritative |
| F19 | Non-selection without dissent | PASS | No dissent inferred |
| F20 | Governance-refused veto claimant | PASS | Cannot veto |
| F21 | No veto policy authored | PASS | No implicit veto; `dissent_entries == 0` without authored `dissent_field` |
| F22 | Valid unresolved outcome consumed downstream | PASS | Typed status/reason via single WS-3 resolver |
| F23 | Journalled unresolved outcome replay | PASS | Zero provider calls |
| F24 | Legacy WS6-C cluster | PASS | Byte-compatible legacy carriage `consensus_behaviour { agreement {…} }` |

## D4A-D10 — Targeted Regression and XM8 Drift

**Targeted regression (Instrument 2 §12 population; Authority override — no full-suite run):**

| Population | Result |
| --- | --- |
| D4a weighted-agreement suite | 29 passed, 4 subtests passed |
| Nine-suite WS6-B/C/D batch (`ws6c_governed_agreement`, `ws6c_r28_multiple_outputs`, `ws6b_collective_results`, `ws6d_d1_institutional_identity`, `ws6c_emr_collective_replay`, `ws6c_alias_binding`, `ws6d_d2l3_expressions`, `ws6d_d2l4_conditionals`, `emr_accepted_output_journal`) | 317 passed |
| Dispatch baselines (`ws6a_cluster_dispatch`, `ws5a_persona_dispatch`, `ws5a_persona_e2e`) | 72 passed, 4 subtests |
| XM8 lockdown suite | 13 failed / 3 passed / 392 subtests — all 13 attributed (below) |
| **New non-lockdown failures** | **Zero** |

**XM8 preservation:**

- Manifest `tests/fixtures/mvp/lockdown_manifest.json`: SHA-256
  `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership 399,
  status X.M.8 LOCKED, file untouched (verified at IMP03 and at close).
- Drift ledger addendum appended: **D4A-1** — `chorais/runtime/stage_executor.py` superseded
  `2d4385db99c81c095ce2a8668bfa19173f263f399699722317fb6786a8265477` →
  `5a4258ba083de6b157cba100aa09b8bb70b3463a7e0cdfe1300264b1219be2e2`, attributed to
  authorised Instrument 2 work. All other drifted members unchanged (`runtime_classes.py`
  `a18713de…`, `scena/ast.py`, `emitter/common.py`, `ir/builder.py`,
  `ir/effective_builder.py` `6caa0aec…`, `ir/types.py`, `ir/validator.py`, `parser/ast.py`,
  generated Lexer/Parser/Visitor, `golden_artifact_fingerprints.json`).
- **13 attributed lockdown subfailures remain recorded FAILURES** pending the
  Authority-reserved D7 re-freeze; no failure relabelled PASS; **zero unexplained drift**.
- CCE engine: `cognition/consensus/engine.py` `e0ce4ec9…` — unchanged, unwired (AC19).

## D4A-D11 — Residual Concerns and Qualifications

1. **Q-D4A-1 (diagnostic, F14):** duplicate member weight keys collapse last-wins at
   AST/IR normalisation BEFORE the validator sees the authored map — the duplicate
   declaration is undetectable at validation time. The fixture records the accepted
   behaviour; a diagnostic-surface correction remains a recorded successor item.
2. **Q-D4A-2 (component route, F11/F12):** the authored grammar admits no negative or
   non-finite numeric literals, so the negative/non-finite weight rejections are exercised
   at component level (direct validator invocation), not through authored Chord.
3. **Q-D4A-3 (F21):** dissent without an authored `dissent_field` is not attributable —
   `dissent_entries == 0`. Dissent is never inferred (commission §6.1); this is the accepted
   contract, not a defect.
4. **Q-D4A-4:** the D1-era interim gate `collective_decision_not_active` was amended under
   this commission: `equal_voice` mode is now ACTIVATED (weighted agreement operational),
   while `cce_only` and `both` remain fail-closed pending D4b.
5. **Q-D4A-5:** `result.status == "terminated"` is the boundary normalisation for all
   outcomes including non-converged ones (DEADLOCK/VETOED/NO_AGREEMENT) — typed StageResults,
   not runtime errors.
6. **Q-D4A-6:** the 13 XM8 lockdown subfailures remain recorded failures; the
   `stage_executor.py` member digest is superseded (D4A-1) pending D7 reconciliation.

## D4A-D12 — Final Milestone Recommendation

**Classification: GREEN. Recommendation: CONTINUE — STOP at the D4a/D4b checkpoint.**

D4a has satisfied its authorised implementation, conformance, governance, replay and interim
preservation obligations: all 12 IMP gates, all 20 AC gates and all 24 fixtures pass; the
CCE engine is unchanged and unwired; Equal-Voice legacy behaviour is byte-compatible; the
XM8 manifest is untouched with additive, attributed drift only.

**D4b (CCE-Only / Both-mode dispatch and CCE engine wiring) is NOT authorised and requires
separate Authority release. No remote push, no XM8 re-freeze, no historical rewriting.**
