# WS6-D D6 — Institutional Provenance, Source-of-Origin Chains and Collective Replay-Harness Integration Implementation Report

| | |
| --- | --- |
| Programme | Chorais MVP Execution Realisation |
| Tranche | CHORAIS-MVP-ER-01 |
| Phase / Milestone | WS6-D / D6 |
| Governing plan | AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-PLAN-01 (recorded verbatim in this directory) |
| Predecessor evidence | WS6D-D5-MULTIROUND-DELIBERATION-IMPLEMENTATION-REPORT-01.md (D5 accepted GREEN with seven qualifications); D5 Authority Checkpoint Disposition (CONTINUE TO D6) |
| Executor | Zed (FM-M7 Fugue-Fast) |
| Authority | figurativelycthulhu |
| Status | COMPLETE — GREEN recommendation; STOP before D7 (D7 NOT RELEASED) |
| Rollback anchor | `5fd43c4d` (post-D4b accepted baseline; complete hash verified; intact at D6 close) |
| Working HEAD at D6 close | `24241391` (D6 opening records commit; parent `8e756b88`; D5 milestone commit `9c8c23c1`) — implementation surfaces UNCOMMITTED pending the D6 milestone commit |

**Headline:** versioned institutional collective-outcome records, source-of-origin
provenance chains and — the mandatory principal gate — ACTUAL replay-harness
consumption of the journalled `CollectiveOutcomeRecord` (the Q-D5-7 resolution)
were implemented ADDITIVELY across five ledgered surfaces
(`stage_executor.py` D6-1, `replay_contract.py` D6-2, `replay_harness.py` D6-3,
`institutional_provenance.py` NEW D6-4, `accepted_output_journal.py` D6-5). The
CCE engine remains byte-identical; the XM8 manifest is untouched (399 members,
LOCKED); the lockdown population grows 13 → 15 with two NEWLY DRIFTED members
(`replay_contract.py`, `replay_harness.py`) attributable 1:1 to the mandated
D6-09 integration; the complete targeted regression population is green with
zero new non-lockdown failures and zero unexplained drift. One found-and-
corrected defect (A06 write-boundary isolation) is recorded as D6 work, not
hidden.

---

## D6-D01 — Opening and Certified-Surface Compliance

D6-IMP01..IMP16 were completed before the first behavioural edit.

| Gate | Requirement | Result | Evidence |
| --- | --- | --- | --- |
| IMP01 | D5 acceptance recorded | PASS | D5 Authority Checkpoint Disposition recorded verbatim at opening commit `24241391` (records only, zero product delta) |
| IMP02 | Current HEAD and working tree attributed | PASS | HEAD `24241391` (parent `8e756b88`); pre-edit implementation surfaces carried the D5-accepted digests (below) |
| IMP03 | XM8 baseline verified | PASS | File-bytes SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, 399 members, LOCKED, untouched (re-verified at close; `git diff HEAD` on manifest and fingerprints EMPTY) |
| IMP04 | Thirteen existing XM8 discrepancies reconciled | PASS | 1:1 against the ledger-attributed members at open; zero unexplained |
| IMP05 | Exact D6 certified surfaces identified | PASS | Plan §18 candidates ALL authorised: `accepted_output_journal.py`, `replay_contract.py`, `replay_harness.py`, collective-provenance integration in `stage_executor.py`; NEW file `institutional_provenance.py` (plan §§3–7 mandate). No excluded surface touched |
| IMP06 | Existing journal record contracts inventoried | PASS | `AcceptedOutputRecord` (v1/v2), `CollectiveResultRecord`, `CollectiveOutcomeRecord` (D4B-3); integrity/idempotency/conflict conventions confirmed before extension |
| IMP07 | Existing replay-harness entry point identified | PASS | `ReplayOrchestrator` carriage routing (`_run_journal_backed_replay` boundary, ~L344) — the collective pathway hangs off the SAME orchestrator, no second replay engine |
| IMP08 | CollectiveOutcomeRecord identity verified | PASS | Identity `(execution_id, stage_id, decision_mode)`; carriage handle fixes the execution scope (same convention as `AcceptedOutputSelection`) |
| IMP09 | Record versioning and legacy compatibility specified | PASS | `record_version=1` unchanged; provenance fields DEFAULTED (`None`) — every existing construction valid and byte-identical in shape (A08) |
| IMP10 | Source-origin schema specified | PASS | Origin categories per plan §3.2 (authored, calling-Scena, prior-stage, persona, tool, provider, registry, replay, collective-derived); node kinds and evidence classes fixed before construction (B01) |
| IMP11 | Provenance-chain integrity specified | PASS | `chain_digest` convention: digest covers the chain payload WITHOUT its self-describing `integrity` block; validation rejects duplicate ids, unknown kinds/relations/evidence classes, dangling edges, cycles, absence over-claims (B02 ×8) |
| IMP12 | Institutional authority provenance specified | PASS | Chairman procedural and Arbiter adjudication nodes carry appointment, permission, governance admission and rationale (OR-F09/OR-F10) |
| IMP13 | Zero-provider-call replay plan prepared | PASS | Structural-token reuse evidence only; no provider/tool invocation anywhere in `_run_collective_outcome_replay` (RP-01/02/05 wire assertions) |
| IMP14 | Zero-Registry-rediscovery replay plan prepared | PASS | Selection is journal-lookup only; no CSP/Registry call (RP-01/05) |
| IMP15 | Targeted regression baseline recorded | PASS | Pre-edit canary: D5 suite 35 + D4b 36 + D4a 29+4 green; WS6 legacy 144 green; EMR/binding/WS5A 108 green |
| IMP16 | No excluded certified surface requires modification | PASS | CCE engine, Registry, grammar/parser, `parallel_coordinator.py`, `provenance_chain.py`, `provenance_lifecycle.py`, `replay_observability.py` all verified unmodified (digests at close) |

### Pre-edit digest baseline (working tree at D6 open, verified against `HEAD:`)

| Surface | Pre-edit digest | Status |
| --- | --- | --- |
| `chorais/runtime/stage_executor.py` | `bb13090fc6ca38c4b7bbc1e240a56ef211243361ef495ff4e91a004bf89309b9` | = D5-1 value |
| `chorais/runtime/replay_contract.py` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` | = XM8 manifest pin (conformant through D5) |
| `chorais/runtime/replay_harness.py` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` | = XM8 manifest pin (conformant through D5) |
| `chorais/runtime/accepted_output_journal.py` | `f20b64a2ca4a63b0a76db991021a42cecbebc1553faf0491f261915a81841baa` | = D4B-3 value |
| `chorais/runtime/institutional_provenance.py` | — (did not exist) | NEW at D6 |

### Changed-surface inventory (complete)

| Path | XM8 status | Change |
| --- | --- | --- |
| `chorais/runtime/stage_executor.py` | Member, PINNED-AND-DRIFTED (ledger D6-1; chain D4A-1 → D4B-1 → D5-1 → D6-1) | Provenance carriage at the collective journalling boundary; `bb13090f…` → `a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65` |
| `chorais/runtime/replay_contract.py` | Member, NEWLY DRIFTED at D6 (ledger D6-2) | Additive `CollectiveOutcomeSelection` + optional carriage field; pin `6ae005a0…` → `7dfacc7d9b260a4a15e814542d8b1f9981fbe5bd142e8d49a51f6b45deb5ba17` |
| `chorais/runtime/replay_harness.py` | Member, NEWLY DRIFTED at D6 (ledger D6-3) | `_run_collective_outcome_replay` (D6-09); pin `a73b397d…` → `20583ffe61de055196ce760aee4a533dba64632eda82c4b285222799a7896578` |
| `chorais/runtime/institutional_provenance.py` | NEW — NOT a member (ledger D6-4; D7 membership candidate) | Source-of-origin provenance builder/validator/trace; `1a6f7c5412f39073ddd487f12fa9e49b9242ccd8328ec7d5d97dc27a0faac48c` |
| `chorais/runtime/accepted_output_journal.py` | NOT a member (ledger D6-5; M7-pinned stale `d3f6394a…`) | Provenance carriage + write-time verification + integrity helper + A06 write-boundary isolation correction; `f20b64a2…` → `0269b66be35c789a7f2999b40b52cd36845538d306536838b29d538bd2ab532b` |
| `tests/unit/test_ws6d_d6_institutional_provenance_and_replay.py` | Non-member | NEW acceptance suite (34 tests, 8 subtests) |
| `tests/results/.../WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md` | Non-member | Additive D6 addendum (entries D6-1..D6-5) |

### Risk register (plan §12)

| Risk | Classification | Control and evidence |
| --- | --- | --- |
| R-D6-01 Provenance source fabricated | CONTROL VERIFIED | Evidence-backed construction only — journal records, cluster provenance, outcome/round evidence, stage events; explicit absence classification (B04, OR-F12, OR-F02 absence-asserting authored half) |
| R-D6-02 Origin identity lost | CONTROL VERIFIED | Stable `origin:`/`contribution:`/`provider-response:` identities with digests (B01, OR-F01) |
| R-D6-03 Round records collide | CONTROL VERIFIED | Record identity `(execution_id, stage_id, decision_mode)` + round provenance inside the payload; round-count assertion (RP-03) |
| R-D6-04 Historical evidence overwritten | CONTROL VERIFIED | Append-only journal; duplicate/conflict contract extended to provenance digests (A04) — same identity + differing digest raises `JournalConflictError` |
| R-D6-05 Arbiter authority misattributed | CONTROL VERIFIED | Appointment, permission and governance admission recorded on the adjudication provenance (OR-F10); replay reproduces evidence without reinvocation (RP-04) |
| R-D6-06 CCE ranking confused with decision | CONTROL VERIFIED | Evaluation nodes are separate; the outcome node attributes the ranking strategy AS the decision procedure while ranking evidence stays distinct (OR-F07) |
| R-D6-07 Replay invokes provider | CONTROL VERIFIED | Zero provider/tool calls asserted on the replay pathway (RP-01, RP-02, RP-05) |
| R-D6-08 Replay rediscovers candidates | CONTROL VERIFIED | Zero Registry/CSP rediscovery asserted (RP-01, RP-05) |
| R-D6-09 Tampered evidence accepted | CONTROL VERIFIED | Outcome tamper, provenance tamper, integrity-block tamper and digest-consistent schema swap all rejected (A05, RP-06) |
| R-D6-10 Legacy replay broken | CONTROL VERIFIED | Legacy pathway untouched (RP-08); carriage with neither selection rejected at construction; legacy suites green (144 + RP-08 + A08) |
| R-D6-11 Missing source substituted | CONTROL VERIFIED | Explicit missing/mode-mismatch/stage-mismatch classifications, no substitution (A07, RP-05) |
| R-D6-12 Frozen EMR contract weakened | CONTROL VERIFIED | All journal/contract changes additive and defaulted; legacy record shape byte-identical (A08); EMR journal suite 24 passed |
| R-D6-13 XM8 drift unexplained | CONTROL VERIFIED | Ledger D6-1..D6-5; lockdown 15/15 subfailures attributed 1:1; zero unexplained |
| R-D6-14 Durable restart falsely claimed | NOT APPLICABLE | Same-process replay only; no persistence or restart capability claimed anywhere in D6 evidence |

Rollback readiness: anchor `5fd43c4d` verified intact; D5 milestone commit
`9c8c23c1` and post-D4b baseline digests available; the plan §13 RB01..RB12
procedure remained UNTRIGGERED (no rollback was required).

---

## D6-D02 — Institutional Outcome Record Contract

`CollectiveOutcomeRecord` (D4B-3) is extended ADDITIVELY with two defaulted
fields:

* `provenance` — the institutional source-of-origin chain
  (`ws6d-institutional-provenance` schema), `None` on all pre-D6 records;
  absent provenance is classified explicitly at replay, never fabricated.
* `provenance_digest` — canonical-JSON digest of the chain payload WITHOUT its
  self-describing `integrity` block (the `chain_digest` convention), MANDATORY
  whenever `provenance` is carried.

Write-time contract (`record_collective_outcome`): provenance-digest
verification extends the existing EMJ integrity rule; the duplicate-conflict
rule extends to the provenance digest (same identity + differing provenance =
`JournalConflictError`, never a silent overwrite). `record_version` remains 1
— no version bump was required because every change is defaulted and
shape-identical for existing constructions (A08). New read/verify helpers:
`verify_collective_outcome_integrity` (recomputes outcome AND provenance
digests; missing records fail `False`) and `_provenance_chain_digest` (the
payload convention, identical to `chain_digest`). Evidence: A01, A02, A03,
A04, A05, A07, A08, A09.

**Found-and-corrected defect (A06).** During D6 gate development the write
boundary `record_collective_outcome` was found returning the STORED record
itself on both the new and duplicate paths (and `lookup_collective_outcome`'s
neighbour had the same exposure), violating the journal's own EMJ-S05
deep-copy isolation contract: a caller mutating the returned record could
mutate journal storage. Corrected: the write boundary now returns
`self._isolated_outcome(...)` on BOTH paths. Recorded as D6 work with the
failing-then-passing gate as evidence; never hidden or reclassified.

---

## D6-D03 — Source-of-Origin Provenance Schema

New surface `chorais/runtime/institutional_provenance.py` (D6-4):

* **Node kinds** cover the plan §3.2 origin vocabulary: authored cluster input,
  calling-Scena input, prior-stage output (`binding_resolved` event),
  tool result, provider response, member contribution (`member_output`),
  registry-resolved DEFINITION identity (`registry_object`), governance
  decision, evaluation (CCE / Equal-Voice) and the collective outcome.
* **Evidence classes** distinguish `observed` (directly evidenced),
  `inherited` (carried from an upstream record) and `unavailable`
  (explicitly classified absence, with reason) — provenance NEVER claims more
  than its evidence establishes (plan §2, §5).
* **Registry distinction (§3.2)**: a registry node establishes persona
  DEFINITION identity downstream of the contribution (`resolved_from` edges
  point contribution → registry). It is never claim origin: backward tracing
  from the outcome never reaches registry nodes, and a registry node is
  terminal in forward tracing (B03, OR-F11).
* **Identity**: every node has a stable id
  (`origin:*`, `contribution:{member}:{invocation}:{output}`,
  `provider-response:{i}:{o}`, `evaluation:{mode}`, `outcome:{stage}:{mode}`);
  transformations are recorded in execution order; cyclic or invalid
  references fail `validate_chain` (B02).
* **Digest**: `chain_digest` digests the payload without the `integrity`
  block; `verify_chain_digest` recomputes it — the same convention the
  journal mirrors, so record-level and chain-level verification agree
  (B01, A01).

---

## D6-D04 — Provenance Chain Construction

`build_institutional_provenance_chain(execution_id, stage_id, decision_mode,
outcome, round_provenance, cluster_provenance, member_records, stage_events)`
constructs the append-only directed chain from EVIDENCED surfaces only:

1. Authored/origin nodes from the cluster provenance (authored cluster input,
   calling-Scena input).
2. Governance admission nodes from member eligibility evidence.
3. Provider-response and contribution nodes from the execution journal's
   accepted-output records for the stage (member/output identity, digests,
   provider where evidenced).
4. Prior-stage and tool-origin nodes from `binding_resolved` / tool events
   where such events are actually delivered to the collective boundary.
5. Evaluation nodes for each performed decision evaluation (CCE ranking,
   Equal-Voice procedure, weights, dissent ratio, veto status).
6. The outcome node with decision status and procedure attribution.

Edges carry explicit relations (`produced`, `evaluated`, `contributed_to`,
`resolved_from`, …). At the runtime boundary
(`stage_executor._emr_journal_collective_outcome`, D6-1) the chain is built
ONLY when the stage cluster provenance is carried, journalled on the record
with its digest, and NEVER placed in the published `ws6d-collective-outcome`
payload — calling-Scena compatibility is byte-identical (D6-16). Evidence:
B01 (exact shape), B02 (validation ×8 subtests), B03 (traces/participation),
OR-F01..F12.

---

## D6-D05 — Chairman and Arbiter Authority Evidence

* **Chairman (OR-F09)**: a convened round under `manage_rounds` provenance
  records the appointed member identity, authored alias, appointment
  authority, the procedural action and its round attribution. The Chairman's
  procedural action is recorded as PROCEDURAL evidence — it is never recorded
  as adjudication unless separately authorised (plan §6.1).
* **Arbiter (OR-F10)**: adjudication provenance carries the appointed member
  identity, appointment contract, authorised conflict class, exercised
  permission, governance admission, the evidence presented, the typed
  adjudication result and the recorded rationale. No authority is inferred
  from the persona name; the D5 legacy string-appointment non-authority
  carries forward unchanged.
* **Replay (RP-04)**: an Arbiter-adjudicated record replays with the typed
  decision and its institutional evidence reconstructed — no Arbiter
  reinvocation, and the raw rationale does not leak into governance
  diagnostics (structural tokens only).

---

## D6-D06 — Multi-Round Provenance

* Zero-based round identity and per-round attribution carry through the
  provenance payload and the journalled record (OR-F06).
* Revisions create NEW attributable records linked to the same logical member
  and round; earlier evidence is immutable (OR-F06 — both versions preserved
  with distinct digests and round attribution).
* `expected_round_count` replay assertion: a two-round record replays with
  the exact recorded count; a wrong expected count and a record without round
  provenance both fail explicitly with the recorded round count attributed
  (RP-03). No new round is ever executed during replay.

---

## D6-D07 — CCE and Equal-Voice Evidence

* **OR-F07 (CCE-Only)**: the `cce` evaluation node is evaluated, contributions
  link to it, the `equal_voice` node is explicitly NOT evaluated, and the
  outcome node attributes the ranking strategy as the decision procedure —
  ranking evidence remains distinct from decision authority (R-D6-06).
* **OR-F08 (Equal-Voice non-convergence)**: a DEADLOCK outcome journalls with
  full decision-procedure, weighting, dissent-ratio and veto-status evidence
  — valid non-convergence is a completed collective outcome (D6-08).
* **B03 (Both mode)**: both evaluation nodes present with procedure
  (`weighted_majority`), weighting policy (`explicit_member_weights`), dissent
  ratio and veto status; participation attributable per member/output
  (ORIGIN08/09).
* **RP-01**: a Both-mode DECIDED record replays with BOTH evaluations
  reconstructed identically.

---

## D6-D08 — Collective Replay-Harness Integration (the Q-D5-7 resolution)

D6-09 is implemented as ACTUAL harness consumption, not journal lookup
(plan §9.1). `ReplayOrchestrator._run_collective_outcome_replay` (~L849,
483 added lines; dispatch point ~L344):

1. Governance refusal short-circuit: the recorded outcome is NOT consumed and
   NOT published when current governance refuses (C-4;
   `replay.journal.governance_refused`, `collective_outcome_reuse=false;
   governance_revalidated=true`).
2. Selection `(stage_id, decision_mode)` in the carried journal's execution
   scope; absence / mode mismatch / stage mismatch are classified explicitly —
   never substituted (RP-05).
3. Execution-isolation guard (RP-07), record integrity (outcome + provenance
   digests, RP-06), provenance-chain validation and outcome-schema checks.
4. Optional `expected_round_count` assertion (RP-03).
5. Reuse: the typed recorded outcome is reconstructed by the CALLING surface
   from the returned record boundary; the harness itself evidences reuse with
   STRUCTURAL TOKENS ONLY (decision status tokens, digests, counts) and never
   leaks raw decision values into governance diagnostics.
6. ZERO provider/tool calls and ZERO Registry/CSP rediscovery calls on every
   pathway (RP-01, RP-02, RP-05). Result/bundle/report shapes unchanged.

The legacy journal-backed accepted-output pathway
(`_run_journal_backed_replay`) is untouched and remains authoritative for
pre-WS6-D records (RP-08). `AcceptedOutputCarriage` now requires AT LEAST ONE
of the two selections, enforced at construction (fail-explicit).

---

## D6-D09 — RP-01..RP-08 Replay Acceptance Matrix

| Fixture | Requirement | Test | Result |
| --- | --- | --- | --- |
| RP-01 | Decided Both-mode outcome replayed: same typed decision, same evidence, zero provider calls, zero Registry rediscovery | `test_rp01_decided_outcome_replayed` | PASS |
| RP-02 | Non-converged outcome (DEADLOCK) replayed: same unresolved status, no fabricated value, zero provider calls | `test_rp02_non_converged_outcome_replayed` | PASS |
| RP-03 | Multi-round outcome replayed with exact round sequence; wrong expected count and missing round provenance fail explicitly | `test_rp03_multiround_replay_and_round_mismatch` | PASS |
| RP-04 | Arbiter adjudication replayed: appointment/authority/governance evidence preserved, no reinvocation, no rationale leak | `test_rp04_arbiter_outcome_replayed` | PASS |
| RP-05 | Missing record, mode mismatch, stage mismatch: explicit classification, no provider fallback, no Registry rediscovery | `test_rp05_missing_mode_and_stage_mismatch` | PASS |
| RP-06 | Payload tamper, chain tamper, integrity-block-only tamper, digest-consistent schema swap: every corruption path rejected, no silent repair | `test_rp06_tampered_records_rejected` | PASS |
| RP-07 | Execution-identity mismatch fails explicitly as isolation mismatch — never silently adopted | `test_rp07_execution_isolation` | PASS |
| RP-08 | Legacy pre-WS6-D record replays through the EXISTING pathway unchanged; neither-selection carriage rejected at construction | `test_rp08_legacy_replay_compatible` | PASS |
| Governance binding | Identity drift makes current governance REFUSE collective replay; record not consumed, no reuse published | `test_governance_refusal_collective_replay` | PASS |

All RP fixtures exercise the ACTUAL replay-harness entry point via the
journal-carriage pathway — no fixture passes through a bare journal-lookup
helper (plan §9.1 prohibition).

---

## D6-D10 — ORIGIN01..ORIGIN12 Acceptance Matrix

| Gate | Requirement | Primary evidence | Result |
| --- | --- | --- | --- |
| ORIGIN01 | Original source reference preserved | OR-F01, OR-F02, OR-F03 | PASS |
| ORIGIN02 | Source category recorded | B01, OR-F02, OR-F03 | PASS |
| ORIGIN03 | Source integrity digest preserved where available | A01, B01 | PASS |
| ORIGIN04 | Authored member and canonical identity preserved | OR-F01, B01 | PASS |
| ORIGIN05 | Execution/stage/round identity preserved | B01, OR-F06, RP-03 | PASS |
| ORIGIN06 | Provider/model identity recorded where evidenced | B03 (component: both carried where the record evidences), OR-F04 (authored spy-path records carry `provider="mock-llm"`; `model` NOT carried and NOT fabricated — see Q-D6-4) | PASS |
| ORIGIN07 | Output-index identity preserved | OR-F05 | PASS |
| ORIGIN08 | Transformation chain reconstructable | OR-F07, B03 | PASS |
| ORIGIN09 | Decision participation attributable | OR-F07, OR-F08, B03 | PASS |
| ORIGIN10 | Forward source-to-outcome trace works | B03, OR-F11 | PASS |
| ORIGIN11 | Backward outcome-to-source trace works | B03, OR-F11 (registry nodes excluded as downstream definition identity) | PASS |
| ORIGIN12 | Missing origin evidence explicit, never fabricated | B04, OR-F12, OR-F02 (authored half asserts explicit ABSENCE) | PASS |

---

## D6-D11 — OR-F01..OR-F12 Fixture Evidence

| Fixture | Scenario | Test | Result | Mode |
| --- | --- | --- | --- | --- |
| OR-F01 | Authored input produces member output; origin linked to contribution; full Both-mode DECIDED chain through the canonical executor | `test_or_f01_both_decided_full_chain` | PASS | e2e (authored scena, spy executor) |
| OR-F02 | Prior-stage output consumed | `test_or_f02_prior_stage_origin` | PASS | e2e ABSENCE-asserting + component (Q-D6-1) |
| OR-F03 | Tool result consumed | `test_or_f03_tool_origin` | PASS | component (Q-D6-2) |
| OR-F04 | Provider-generated contribution attribution | `test_or_f04_provider_attribution` | PASS | e2e |
| OR-F05 | Multi-output member; distinct output indices and digests | `test_or_f05_multi_output_member` | PASS | e2e |
| OR-F06 | Member revises contribution in later round; revision chain preserved | `test_or_f06_round_identity_and_revision` | PASS | e2e |
| OR-F07 | CCE ranks candidate; ranking transformation recorded, distinct from decision | `test_or_f07_cce_ranking_transformation` | PASS | e2e |
| OR-F08 | Equal-Voice DEADLOCK; non-convergence provenance journalled | `test_or_f08_deadlock_non_convergence_provenance` | PASS | e2e |
| OR-F09 | Chairman convenes round; procedural source and authority recorded | `test_or_f09_chairman_procedural_provenance` | PASS | e2e |
| OR-F10 | Arbiter adjudicates conflict; appointment, evidence and rationale linked | `test_or_f10_arbiter_adjudication_provenance` | PASS | e2e |
| OR-F11 | Outcome traced backward AND forward; registry terminality | `test_or_f11_backward_source_trace` | PASS | e2e |
| OR-F12 | Source evidence unavailable; explicit absence, no fabricated source | `test_or_f12_refusal_absence_explicit` | PASS | e2e |

Where the plan requires canonical execution (OR-F01, F04–F12), the fixture
runs the AUTHORED scena through the canonical cluster executor with a spy
persona executor; component-level construction evidence supplements and never
replaces it, per plan §14.

---

## D6-D12 — D6-01..D6-18 Acceptance Matrix

| Gate | Requirement | Primary evidence | Result |
| --- | --- | --- | --- |
| D6-01 | Institutional outcome record versioned | A01, A08 (record_version=1 preserved; additive defaulted carriage) | PASS |
| D6-02 | Round identities preserved | OR-F06, RP-03 | PASS |
| D6-03 | Member revisions attributable | OR-F06 | PASS |
| D6-04 | Chairman actions attributable | OR-F09 | PASS |
| D6-05 | Arbiter authority and rationale preserved | OR-F10, RP-04 | PASS |
| D6-06 | CCE and Equal-Voice evaluations preserved | OR-F07, OR-F08, B03, RP-01 | PASS |
| D6-07 | Decision-mode provenance correct | OR-F01, OR-F07, B03 | PASS |
| D6-08 | Valid unresolved outcomes journalled | OR-F08, OR-F12, RP-02 | PASS |
| D6-09 | Replay harness CONSUMES CollectiveOutcomeRecord; RP-01..RP-08 PASS | D6-D08 + D6-D09 (all through the harness entry point) | PASS |
| D6-10 | Replay makes zero provider/tool calls | RP-01, RP-02, RP-05 | PASS |
| D6-11 | Replay makes zero Registry/CSP rediscovery calls | RP-01, RP-05 | PASS |
| D6-12 | Tampered records rejected | A02, A03, A05, RP-06 | PASS |
| D6-13 | Missing records fail explicitly | A07, RP-05 | PASS |
| D6-14 | Conflicting records fail explicitly | A04 (outcome AND provenance-digest conflicts) | PASS |
| D6-15 | Legacy accepted-output replay compatible | RP-08, A08, A09, WS6 legacy regression (144 passed) | PASS |
| D6-16 | Calling-Scena outcome typed and addressable | OR-F01, D6-1 diff (published payload unchanged), D4b/D5 three-mode suites green | PASS |
| D6-17 | Targeted regression green | D6-D13 population below | PASS |
| D6-18 | XM8 drift fully attributed | Ledger D6-1..D6-5; lockdown 15/15 attributed | PASS |

D6-01..D6-18: **18/18 PASS.** ORIGIN01..ORIGIN12: **12/12 PASS.**
RP-01..RP-08 (+ governance binding): **9/9 PASS.** OR-F01..F12: **12/12 PASS.**
A01..A09 + B01..B04: **13/13 PASS.** Suite total: **34 passed, 8 subtests**
(all 8 subtests are B02's validation-rejection cases: duplicate node id,
unknown kind, unknown evidence class, unknown relation, dangling edge, cyclic
reference, absence over-claim, schema_version).

---

## D6-D13 — Targeted Regression and XM8 Drift

### Targeted regression (plan §17 population)

| Population | Command surface | Result |
| --- | --- | --- |
| D6 suite (`test_ws6d_d6_institutional_provenance_and_replay.py`) | 34 tests | **34 passed, 8 subtests** |
| D5 multi-round (`test_ws6d_d5_multiround_deliberation.py`, incl. DS-18 manifest) | 35 tests | **35 passed** |
| D4b CCE integration (`test_ws6d_d4b_cce_integration.py`) | 36 tests | **36 passed** |
| D4a weighted agreement (`test_ws6d_d4a_weighted_agreement.py`) | 29 tests | **29 passed, 4 subtests** |
| WS6 legacy batch (`test_ws6a_cluster_dispatch.py`, `test_ws6b_collective_results.py`, `test_ws6c_governed_agreement.py`, `test_ws6c_emr_collective_replay.py`, `test_ws6c_alias_binding.py`) | 5 files | **144 passed** |
| EMR journal (`test_emr_accepted_output_journal.py`) | journal surface re-verified after A06 + docstring correction | **24 passed** |
| EMR replay-reuse (`test_emr_replay_reuse.py`) | — | **17 passed** (within the batch below) |
| WS-3 binding (`test_ws3a_binding_realisation.py`, `test_ws3b_join_result_binding.py`) + WS5A (`test_ws5a_persona_e2e.py`) | combined EMR+binding+WS5A batch | **108 passed** (EMR journal + replay-reuse + binding ×2 + WS5A) |
| M7 exempt surface (`test_ws6c_m7_fix_native_format_correction.py`) | stale-pin test | **22 passed, 1 attributed stale-pin failure** (below) |
| XM8 lockdown (`tests/mvp/test_xm8_lockdown.py`) | manifest conformance | **15 subfailures / 3 passed / 390 subtests** — all 15 attributed 1:1 (below) |

**Zero new non-lockdown failures. The complete unit suite was NOT run** (D7
reserved; no parser-regeneration cycle occurred).

### M7 stale-pin reconciliation (masking mechanism)

`test_exempt_surfaces_byte_identical_to_post_m7_baseline` iterates
`_BASELINE_DIGESTS` and asserts with `assertEqual` per surface; the FIRST
failing assert aborts the test method, masking any subsequent stale pins. The
observed failure is the first pin, `stage_executor.py`. ALL FOUR stale pins
are reconciled here (no test pin was ever edited):

| Surface | M7 pin (stale) | Current working-tree digest | Attribution |
| --- | --- | --- | --- |
| `chorais/runtime/stage_executor.py` | `2d4385db99c81c095ce2a8668bfa19173f263f399699722317fb6786a8265477` | `a283bce4…` | Supersession chain D4A-1 → D4B-1 → D5-1 → D6-1 (authorised additive WS6-D implementation) |
| `chorais/runtime/accepted_output_journal.py` | `d3f6394adc89530bc991815216a1a3ccbedd5a546a38c7d0a40c451a84bdebe2` | `0269b66b…` | D4B-3 (CollectiveOutcomeRecord) → D6-5 (provenance carriage, A06 correction, docstring correction) |
| `chorais/runtime/replay_contract.py` | `6ae005a01321a6a42b212925323b72e3db009db979a398f3c9690bb1118c7c9e` | `7dfacc7d…` | D6-2 (CollectiveOutcomeSelection) — also newly drifted against the XM8 manifest |
| `chorais/runtime/replay_harness.py` | `a73b397d4ecd5404cd9e647a100840ba312390d7b17bace1e1d9cc5ec8838a46` | `20583ffe…` | D6-3 (`_run_collective_outcome_replay`) — also newly drifted against the XM8 manifest |

The single M7 failure is therefore fully attributed to authorised WS6-D
supersessions of these four surfaces; it is a stale-pin artefact, not a
product regression, and remains a RECORDED FAILURE pending the D7
preservation reconciliation.

### XM8 preservation

* Manifest recomputed: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922` (exact), membership **399**, status **LOCKED**, file untouched (`git diff HEAD` on the manifest and on `golden_artifact_fingerprints.json` EMPTY).
* **Lockdown population 13 → 15**: the two NEW subfailures are `chorais/runtime/replay_contract.py` (manifest pin `6ae005a0…` → actual `7dfacc7d…`) and `chorais/runtime/replay_harness.py` (pin `a73b397d…` → actual `20583ffe…`) — both were manifest-CONFORMANT through D5 and were drifted exclusively by the mandatory D6-09 replay-harness integration (ledger D6-2, D6-3). The remaining 13 are the previously ledger-attributed members, unchanged in attribution.
* Interim drift ledger: D6 addendum appended with entries **D6-1..D6-5** (see `WS6D-D2-COMM02-L1-XM8-DRIFT-LEDGER-01.md`). `cce_adapter.py` re-verified at its D4B-2 value `17bb0f12…` — UNCHANGED at D6.
* **CCE engine byte-identical**: `cognition/consensus/engine.py` = `e0ce4ec98128bff9a734b0b7ef1618c6f0823654f2796b39fdc698acdf31738f`. Grammar, generated parser, Registry, `parallel_coordinator.py`, `provenance_chain.py`, `provenance_lifecycle.py`, `replay_observability.py` unmodified.
* The 15 attributed subfailures remain recorded FAILURES pending the Authority-reserved (D7) re-freeze disposition; no failure relabelled PASS; **no XM8 re-freeze, no membership change**.
* D7 candidate list grows to six: `expression_evaluator.py`, `uses_resolution.py`, `candidate_selection.py`, `cce_adapter.py`, `accepted_output_journal.py`, **`institutional_provenance.py`** (new).

---

## D6-D14 — Residual Qualifications and D7 Dependencies

| # | Qualification |
| --- | --- |
| Q-D6-1 | OR-F02's authored half ASSERTS THE EXPLICIT ABSENCE of prior-stage nodes: the authored pathway never delivers `binding_resolved` events to the collective boundary (probe evidence: `stage_events` empty, `n_events=0`), so prior-stage origin construction is evidenced at component level with a synthetic event only. Prior-stage origin linkage must not be represented as authored-end-to-end demonstrated |
| Q-D6-2 | OR-F03 (tool-origin provenance) is COMPONENT-ONLY evidence: a synthetic `tool_result` event drives the construction. No authored tool-invocation fixture exists in the D6 population |
| Q-D6-3 | The A06 write-boundary deep-copy defect in `record_collective_outcome` was FOUND AND CORRECTED during D6 (return-by-isolated-copy on both new and duplicate paths). It is recorded as D6 work; pre-D6 callers were exposed to journal-storage mutation through the write boundary's return value |
| Q-D6-4 | Model identity is NOT carried on authored spy-path records: `stage_executor` takes `model_name` from persona carriage configuration (`model_id`), which the spy executor does not populate, so accepted-output records carry `model=None` and the provenance `_node` helper strips `None` attributes. `provider` IS carried (`"mock-llm"`). ORIGIN06 is evidenced component-side (B03: provider AND model carried where the record evidences both) and the authored half asserts model ABSENCE rather than fabrication — consistent with plan §3.2's "record where evidenced" rule, but provider/model attribution on the authored pathway is not end-to-end demonstrated |
| Q-D6-5 | Test-helper contract: `_docs_text` consumes RAW document dicts; `_doc()`/`_sdoc()` return already-serialized strings. Passing `_doc()` output inside `_docs_text` double-encodes and fails materialisation (`document_not_object`). This is a fixture-convention note, not a product behaviour |
| Q-D6-6 | The stale `lookup_collective_outcome` docstring ("replay consumption is not wired") was corrected during D6 to reflect the now-wired D6-09 pathway (the lookup itself remains the write-side evidence API). The sibling `lookup_collective_result` docstring remains accurate — collective RESULT (WS6-C) replay consumption is still NOT wired and remains outside D6 scope |

**D7 dependencies carried forward:**

* The 13 previously attributed + 2 newly drifted (D6-2/D6-3) lockdown
  subfailures, plus the four stale M7 pins, await the Authority-reserved D7
  re-freeze disposition.
* The D7 certified-surface membership candidate list is now SIX surfaces.
* Collective RESULT (WS6-C) replay-harness consumption remains unwired
  (out of D6 scope; not an accepted claim).
* Durable cross-process restart and mesh recovery remain excluded (R-D6-14
  NOT APPLICABLE — same-process replay only).

No frozen contract required incompatible modification; no standing pause was
engaged; no stop condition (plan §18) occurred at any point.

---

## D6-D15 — Final Milestone Recommendation

**GREEN.** D6 satisfied its authorised scope: versioned institutional outcome
records, source-of-origin provenance chains with observed/inherited/unavailable
evidence discipline, forward and backward tracing, Chairman and Arbiter
authority provenance, multi-round provenance, CCE/Equal-Voice evidence
preservation, ACTUAL replay-harness consumption of the journalled
`CollectiveOutcomeRecord` with zero provider calls and zero Registry
rediscovery, tamper/missing/conflict explicit failures, legacy compatibility
and byte-identical calling-Scena publication — with the CCE engine
byte-identical, the XM8 manifest untouched (399 members, LOCKED), the lockdown
growth 13 → 15 fully attributed to the mandated D6-09 surfaces, all 18
acceptance gates, all 12 ORIGIN gates, all 8 RP fixtures and the complete
targeted regression population green, and zero new non-lockdown failures. One
found-and-corrected defect (A06) and six qualifications are recorded openly.

**Recommendation: D6 ACCEPTED; request Authority checkpoint. D7 (live
conformance and preservation reconciliation) SHALL NOT commence without an
explicit Authority CONTINUE direction. D6 stops here.**

No remote push, XM8 re-freeze or historical rewriting has been performed.
