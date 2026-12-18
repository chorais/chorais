# WS6D-D3-CANDIDATE-SELECTION-PROCESS-IMPLEMENTATION-REPORT-01

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream/Phase:** WS-6 / WS6-D
**Milestone:** D3 — Candidate Selection Process (CSP)
**Controlling instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D3-CANDIDATE-SELECTION-PROCESS-IMPLEMENTATION-AND-ACCEPTANCE-COMMISSION-01
**Executor:** Zed
**Execution model:** FM-M7 Fugue-Fast
**Date:** 2026-12-18
**Milestone classification:** GREEN
**Milestone recommendation:** CONTINUE — STOP before D4a (D4a commencement requires separate Authority approval)

---

## 1. Implementation summary

D3 establishes the consumer-side Candidate Selection Process exactly as commissioned: a deterministic, policy-referenced selection operation that consumes an eligible Candidate Set, applies an explicitly referenced and Registry-stewarded versioned selection policy, and produces either exactly one attributable selected identity or an explicit typed non-success. The implementation is an extension of the accepted D2 resolution architecture, not a replacement.

Two implementation surfaces were touched, one of them new:

1. **`chorais/runtime/candidate_selection.py` (NEW, 557 lines)** — the pure CSP core. Closed, fail-closed policy vocabulary:
   - `SUPPORTED_ORDERINGS`: `canonical_identity`, `payload_attribute`
   - `SUPPORTED_ORDERING_DIRECTIONS`: `ascending`, `descending`
   - `SUPPORTED_TIE_RULES`: `ambiguous`, `lowest_canonical_identity`
   - `CSP_OUTCOMES`: `selected`, `no_candidate`, `ambiguous`, `policy_unavailable`, `policy_invalid`, `refused`
   - Public entry point `apply_candidate_selection(...)` with `resolution_symbol`, `object_type`, `eligible_candidates`, `selection_policy`, `policy_definition`, and optional `governance_context`.
   - Policy-definition validation is fail-closed: unknown ordering, unknown direction, unknown tie rule, non-deterministic declarations, and object-type mismatches all produce `policy_invalid` with a machine-readable `policy_failure_reason`. A `payload_attribute` ordering REQUIRES an explicit ordering direction; `canonical_identity` defaults to ascending but validates any declared direction.
   - Ranking derives ordering from declared policy semantics only — candidate discovery or insertion order never determines the winner (proven by F06 permutation identity of digests).
   - Governance exclusions are removed from eligibility BEFORE ranking and recorded verbatim in the evidence (`governance_exclusions`); an all-refused population with a declared governed-refusal surface produces the explicit `refused` outcome (F14).
   - Evidence carries: selection policy identity, full policy definition, ordering applied (with direction), ordered candidates, tied candidates, tie rule applied, selected candidate, outcome, candidate-set digest, and selection-result digest. Digests use the accepted canonical serialisation (`chorais/runtime/canonical.py::canonical_digest`).

2. **`chorais/runtime/uses_resolution.py` (MODIFIED)** — D3 routing inside the existing single WS-3 resolver:
   - Three new typed errors: `UsesPolicyUnavailableError` (`uses_policy_unavailable`), `UsesPolicyInvalidError` (`uses_policy_invalid`), `UsesGovernanceRefusalError` (`uses_governance_refused`) — all subclasses of the existing `UsesResolutionError` family with machine-readable `details`.
   - Resolution requests carrying a selection-policy reference (with or without a predicate) route through `apply_candidate_selection` when a non-empty matching set exists. Policy lookup is via the existing generic Registry interface under the `selection_policies` category (exact `name@version` key match; no version-equivalent loosening for policy references — F09).
   - Empty predicate-matching sets still raise the pre-existing D2 stage-`"predicate"` not-found failure BEFORE any CSP execution (F05) — filtering and ranking remain distinct.
   - Governance seam: a `PermissionError` raised by the typed payload accessor (RuntimeRegistryHub admission gate) is mapped to `UsesGovernanceRefusalError` with stage `"governance"` and the refused candidate key, and is caught BEFORE the generic input-error mapping.
   - Outcome mapping: `selected` → resolution record with `resolution_basis="policy_selected"`; `ambiguous` → the existing `UsesAmbiguousCandidateError` augmented with `csp_outcome`/`csp_evidence` details; policy unavailability/invalidity/refusal → the new typed errors; `no_candidate` is defensively unreachable via the runtime wiring (component-only coverage, F03).
   - `UsesResolutionRecord` extended with keyword-defaulted optional fields appended after the original 13 fields: `policy_definition`, `ordered_candidates`, `candidate_set_digest`, `selection_digest`, `selection_basis`, `governance_exclusions`, and `selection_evidence` (the full canonical CSP evidence dict). **Recorded implementation decision (beyond the original plan):** the `selection_evidence` field was added so that replay digest verification has all its inputs carried on the record itself. `to_canonical_dict()` serialises the new keys only when present — D2-era records remain byte-identical (verified by the untouched D2-L2 suite).
   - Module docstring and `resolve_uses_dependency` docstring updated for D3; stale D2-L2-era messages corrected.

**Authority-note on the CSP core:** during test-driven development one real defect was found and fixed in `candidate_selection.py`: `canonical_identity` ordering ignored a declared `ordering_direction` (descending behaved as ascending). The fix honours the declared direction, validates the direction fail-closed whenever present, requires it for `payload_attribute`, and reports the direction in `ordering_applied` evidence for both orderings. F17 (ascending vs descending select different keys) proves the corrected behaviour. No other product defect was encountered; the remaining remediation during suite bring-up was fixture/expectation correction only.

## 2. Deliverable register (WS6D-D3-D01..D12)

| Deliverable | Content | Location / section |
|---|---|---|
| WS6D-D3-D01 | Opening and certified-surface compliance | §3, §11 |
| WS6D-D3-D02 | Candidate Selection Contract | §1, §4 |
| WS6D-D3-D03 | Policy resolution and versioning | §5 |
| WS6D-D3-D04 | Predicate/ranking separation | §6 |
| WS6D-D3-D05 | PPRST selected-binding integration | §7 |
| WS6D-D3-D06 | Candidate Set and selection evidence | §8 |
| WS6D-D3-D07 | Governance and refusal conformance | §9 |
| WS6D-D3-D08 | Replay and integrity conformance | §10 |
| WS6D-D3-D09 | D3-AC01..AC20 acceptance matrix | §12 |
| WS6D-D3-D10 | D3-F01..F24 fixture evidence | §13 |
| WS6D-D3-D11 | Targeted regression and XM8 drift | §14, §15 |
| WS6D-D3-D12 | Final milestone recommendation | §17 |

## 3. D3-IMP01..IMP16 pre-implementation checklist

| Gate | Required result | Result | Evidence |
|---|---|---|---|
| IMP01 | D2 closure recorded | PASS | Final D2 disposition recorded verbatim (session log + `WS6D-D2-FINAL-AUTHORITY-ACCEPTANCE-AND-D3-PROGRESSION-DISPOSITION-01.md`); D2 CLOSED WITH QUALIFICATIONS |
| IMP02 | D2 local completion commit reconciled | PASS | `53984efd` on the accepted lineage `1919440b → … → cecf2896 → 53984efd`; D3 commission recorded at `141f60b3` |
| IMP03 | Repository HEAD and working tree attributed | PASS | HEAD `141f60b3`; working tree at implementation entry contained only the authorised D2-lineage records |
| IMP04 | XM8 manifest and membership verified | PASS | `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, 399 members, `status: locked` — recomputed independently at D3 open AND at D3 close |
| IMP05 | Thirteen existing XM8 discrepancies reconciled | PASS | All 13 members re-verified against the D2 drift ledger at close (§15); zero new, zero disappeared |
| IMP06 | Exact D3 certified surfaces identified | PASS | §11 inventory — 2 product surfaces + 2 test suites, all unpinned |
| IMP07 | Existing Candidate Set contract inventoried | PASS | D2 matching-candidate tuples and canonical record fields reused verbatim; no new frozen schema introduced |
| IMP08 | Referenced policy contract verified | PASS | **Recorded finding:** no pre-existing policy-definition schema existed in the codebase; a minimal declared-field schema (`object_types`, `ordering`, optional `ordering_attribute`/`ordering_direction`, `tie_rule`, `deterministic`, `provenance`) was established through the EXISTING generic Registry interface (`get_registry("selection_policies")` + exact-key `get`) — no Registry API change. Closed vocabulary, fail-closed on anything else |
| IMP09 | D2 filtering semantics preserved | PASS | Predicate evaluation path untouched; empty matching sets raise the pre-existing D2 stage-`"predicate"` failure before CSP; D2-L2 suite 49/49 PASS |
| IMP10 | PPRST identity contract preserved | PASS | F15/F16/F17 — alias authoritative, logical member identity stable, no re-keying, no canonical-name fallback |
| IMP11 | Governance admission boundary confirmed | PASS | Hub admission-gate `PermissionError` → typed `UsesGovernanceRefusalError` (F13); component-level exclusions before ranking (F13/F14) |
| IMP12 | Selection and non-success classifications specified | PASS | Six closed `CSP_OUTCOMES`; all failures machine-readable with `csp_outcome`/`policy_failure_reason` details |
| IMP13 | Resolution evidence schema specified | PASS | §8 evidence contract; digests via accepted `canonical_digest`; carried on the record via `selection_evidence` |
| IMP14 | Replay integration boundary confirmed | PASS | Historical replay = record-only digest verification + identity cross-check; zero hub/registry/provider consultation (F20–F22) |
| IMP15 | Targeted regression baseline established | PASS | §14 population identified before behavioural implementation; baseline suites all green except the 13 attributed lockdown subfailures |
| IMP16 | No excluded surface requires modification | PASS | Verified by digest: `cognition/consensus/engine.py` `e0ce4ec9…` and `chorais/runtime/stage_executor.py`/`chord/ir/effective_builder.py` unchanged from their recorded values; no stop condition triggered |

**D3-IMP01..IMP16: 16/16 PASS.**

## 4. Candidate Selection Contract (D02)

The logical contract fields of commission §4.1 are realised through EXISTING accepted representations, as the commission directs:

- `resolution_symbol` → authored alias (DependencyIR `alias`).
- `resolver_identity` → the existing single WS-3 resolver (`RESOLVER_IDENTITY = "chorais.runtime.uses_resolution"`); no second resolver.
- `object_type` → `dependency_type` mapped to the registered object category (persona/cluster supported; fail-closed otherwise).
- `query` / `version` → the authored `name@version` request with the existing exact + version-equivalent candidate discovery.
- `predicates` → the accepted D2 typed predicate contract, evaluated unchanged.
- `candidate_set` → the predicate-matching candidate mapping (key → payload).
- `selection_policy` → the authored `name@version` policy reference.
- `governance_context` → `refused_candidates` exclusions and the declared `all_refused_is_refusal` governed-refusal surface.
- `execution_scope` → carried by the existing resolution-record identity fields.

Output classifications reconcile with the frozen error/result contracts: `SELECTED` → success record; `NO_CANDIDATE`/`AMBIGUOUS`/`POLICY_UNAVAILABLE`/`POLICY_INVALID`/`REFUSED` → typed `UsesResolutionError` subclasses (`csp_outcome` recorded in `details`) or the pre-existing candidate-not-found/ambiguous errors with CSP augmentation. A failed resolution is never represented as a successfully selected member.

## 5. Policy resolution and versioning (D03)

- Policies are Registry-stewarded under the `selection_policies` category via the existing generic Registry interface; no Registry API or implementation change.
- Policy references are exact `name@version` keys — no version-equivalent loosening (F09 proves `highest_compatible@2.0` against `highest_compatible@1.0` fails `policy_unavailable`).
- Registry category unavailable → `policy_unavailable` with `policy_failure_reason="policy_registry_unavailable"`; registry present but key absent → `policy_unavailable` with `policy_failure_reason="policy_reference_unresolved"` (F08).
- Definitions are validated fail-closed against the closed vocabulary before any ranking: unsupported ordering (`policy_ordering_unsupported`, F10), unsupported direction, unsupported tie rule, missing direction for `payload_attribute`, `deterministic: false` declarations, and object-type mismatches (`policy_object_type_mismatch`, F10) all produce `policy_invalid`.
- Policy identity, the FULL definition, and the applied ordering (with direction) are carried verbatim into the selection evidence and covered by the selection-result digest.

## 6. Predicate/ranking separation (D04)

Execution sequence (unchanged D2 stages + D3 CSP):

1. Validate the resolution request (existing).
2. Resolve the Registry object population (existing discovery; exact + version-equivalent matching preserved).
3. Apply authorised predicates (existing D2 typed predicate evaluation).
4. Record the eligible Candidate Set (predicate-matching keys; empty → stage-`"predicate"` not-found BEFORE CSP, F05).
5. Resolve the referenced selection policy (§5).
6. Apply the policy (deterministic ranking over the eligible set only).
7. Validate the selected identity (selected key must be an eligible candidate).
8. Establish the binding (existing PPRST/typed-accessor path).
9. Record resolution evidence (§8).

Invariants proven by fixtures: filtering excludes candidates and never resurrects them (`test_ranking_never_resurrects_filtered_candidates`); ranking orders the eligible set only; a policy reference alone does not execute ranking without a policy definition (carriage-≠-execution tests in the D2-L2 suite); governance may refuse at either seam.

## 7. PPRST selected-binding integration (D05)

- The authored alias remains authoritative for WS-3 references (F16: `context.resolution_evidence["alias"] == "Rev"` through authored end-to-end hydration).
- The logical member identity (authored name@version request) is stable across independent resolution events (F17: same `name`/`version`/`alias`, different policies, different selected keys, different selection digests, identical candidate-set digests).
- Candidate selection never re-keys the logical member; the selected Registry-object identity is separately attributable via `resolved_key` and `selection_evidence["selected_candidate"]` (F14/F15/F17).
- No canonical-name fallback: selected keys are always exact Registry keys (F07; assertion `record.resolved_key == min(record.matching_candidates)` under ascending canonical ordering).
- No second PPRST or binding resolver introduced.

## 8. Candidate Set and selection evidence (D06)

Every exercised CSP operation records (canonical serialisation, `canonical_digest` digests):

`selection_policy`, `policy_definition`, `ordering_applied` (ordering + direction), `ordered_candidates`, `tied_candidates`, `tie_rule_applied`, `selected_candidate`, `outcome`, `candidate_set`, `candidates_considered` (record level), `candidate_set_digest`, `selection_result_digest`, `non_success_classification` (on non-success), `governance_exclusions` (when applicable), `policy_failure_reason` (on policy failure).

Integrity properties proven: no candidate disappears from the evidence merely because it was not selected (`candidates_considered` vs `candidate_set` — F04/F24); candidate-set digest is input-order-independent and reproducible (F18, permutation); selection-result digest is reproducible and covers ALL ranking inputs (F19, F06); digests are JSON-safe canonical mappings only.

## 9. Governance and refusal conformance (D07)

- Component seam: `governance_context.refused_candidates` removes candidates from eligibility BEFORE ranking and records them verbatim in `governance_exclusions` (F13: the refused candidate ranks highest and is still excluded).
- All-refused with a declared governed-refusal surface → explicit `refused` outcome, never `no_candidate`, never a selection (F14).
- Runtime seam: the RuntimeRegistryHub admission-gate `PermissionError` from the typed payload accessor maps to `UsesGovernanceRefusalError` (stage `"governance"`, refused candidate recorded) BEFORE any CSP execution — refused candidates cannot be selected through the runtime path (F13).
- Governance-refused candidates are never eligible; no governance bypass path exists in the new code.

## 10. Replay and integrity conformance (D08)

- Historical replay consumes ONLY the canonical resolution record: digest integrity verification over the recorded CSP evidence inputs (policy identity, full policy definition, ordering applied, ordered candidates, tied candidates, tie rule, selected candidate, outcome, candidate-set digest) plus a cross-check of the recorded resolved identity. ZERO Registry discovery calls, ZERO provider calls, ZERO resolver invocation (F20).
- Tampered evidence fails closed with machine-readable classifications: `selection_evidence_missing`, `selection_evidence_incomplete:<keys>`, `selection_evidence_tampered`, `resolved_identity_mismatch` (F21 tampers ordered candidates, selected identity, candidate-set digest; F22 removes evidence and the digest field).
- Replay-without-rediscovery preserves the accepted D3 replay/recovery distinction: a new candidate search after failure is a NEW resolution event (F17), never replay.

## 11. Changed-surface inventory (D01)

| Surface | Status | SHA-256 (post-change) | XM8 member? | Commission basis |
|---|---|---|---|---|
| `chorais/runtime/candidate_selection.py` | NEW (untracked → committed this milestone) | `28228fcafe2ebb705f28c06f4389bd6831a4bc044269a86dd6606f5104f56d81` | NO | Commission §3.1 consumer-side CSP; D7 certified-surface candidate |
| `chorais/runtime/uses_resolution.py` | MODIFIED (+392/−63 region incl. context) | `387b563e89ff533df0f97fadb872593fbe0b9ae3dfddf2cb32e123a68dde7a09` | NO (D7 candidate recorded at final D2) | Commission §3.1 CSP wiring; single-resolver extension |
| `tests/unit/test_ws6d_d2l2_uses.py` | MODIFIED (+134 region) | `f0412188c57bc72a863c0c1313e62aba3c910dac9c68607a40180607209819b9` | NO | Commission §13 F01-support: policy-carrying single-candidate and carriage-≠-execution coverage |
| `tests/unit/test_ws6d_d3_csp.py` | NEW (untracked → committed this milestone) | `e4e713a5fac5468ea87910eb2ea7121882db6cbe0f17b85404187ceb51298893` | NO | Commission §12–§13 acceptance evidence |

**Unchanged protected surfaces (digest-verified):** `cognition/consensus/engine.py` (`e0ce4ec9…` = ledger pre-D1 value), `chorais/runtime/stage_executor.py` (`2d4385db…` = recorded D2-attributed value, unchanged by D3), `chord/ir/effective_builder.py` (`6caa0aec…` = recorded D2-attributed value, unchanged by D3), XM8 manifest (`88747390…`, 399, locked). Registry implementations, provider transports, grammar/parser, WS-4 coordinator, EMR record contracts, and mesh machinery: untouched. **No stop condition triggered; no excluded surface modified.**

## 12. D3-AC01..AC20 acceptance matrix (D09)

| Gate | Requirement | Result | Primary evidence |
|---|---|---|---|
| AC01 | One eligible candidate resolves correctly | PASS | F01 |
| AC02 | Multiple eligible candidates form an attributable Candidate Set | PASS | F02, F24 |
| AC03 | Zero eligible candidates fail explicitly | PASS | F03, F05 |
| AC04 | Deterministic policy selects the correct candidate | PASS | F02 (3 repeats), F18/F19 digests |
| AC05 | Candidate input-order permutation does not change selection | PASS | F06 (identical ordered candidates AND digests under reversal) |
| AC06 | Missing policy fails explicitly | PASS | F08 (`policy_unavailable`, `policy_reference_unresolved`) |
| AC07 | Invalid policy version fails explicitly | PASS | F09 (exact key match, no version-equivalent loosening) |
| AC08 | Unsupported policy/object-type combination fails | PASS | F10 (`policy_ordering_unsupported`, `policy_object_type_mismatch`) |
| AC09 | Ambiguous ranking produces explicit non-success | PASS | F11 (tied group recorded, `csp_outcome: ambiguous`) |
| AC10 | No implicit first-match selection occurs | PASS | F11, F12, carriage-≠-execution D2-L2 tests |
| AC11 | Predicate filtering and ranking remain separate | PASS | F04, F05, `test_ranking_never_resurrects_filtered_candidates` |
| AC12 | Governance-refused candidates cannot be selected | PASS | F13, F14 |
| AC13 | PPRST logical identity remains stable | PASS | F16, F17 |
| AC14 | Selected Registry-object identity is attributable | PASS | F15, F16, F17 (`resolved_key` + evidence `selected_candidate`) |
| AC15 | Candidate-set digest is reproducible | PASS | F18 |
| AC16 | Selection-result digest is reproducible | PASS | F19, F06 |
| AC17 | Historical replay makes zero Registry discovery calls | PASS | F20 (record-only replay; hub never consulted) |
| AC18 | Missing or tampered selection evidence fails closed | PASS | F21, F22 |
| AC19 | Legacy exact-reference resolution remains compatible | PASS | F23 (byte-identical hydration shape, no resolution evidence) |
| AC20 | Targeted regression and XM8 attribution pass | PASS | §14: 887 passed / 13 failed, all 13 attributed lockdown subfailures; zero new drift |

**D3-AC01..AC20: 20/20 PASS.**

## 13. D3-F01..F24 fixture matrix (D10)

All 24 fixtures PASS in `tests/unit/test_ws6d_d3_csp.py` (28 tests total: 24 fixtures + 4 support). Classifications per commission §13.

| Fixture | Scenario | Expected | Actual | Classification |
|---|---|---|---|---|
| F01 | Exact reference, one eligible object | SELECTED (policy still validated) | PASS — `policy_selected`, CSP evidence present | Runtime resolution + component CSP |
| F02 | Multiple candidates, valid policy | Deterministic selection | PASS — highest tier wins, 3 repeats identical | Runtime resolution |
| F03 | Empty Candidate Set | NO_CANDIDATE | PASS — `no_candidate`, full evidence | Component CSP |
| F04 | Predicate excludes one candidate | Remaining eligible selected | PASS — excluded candidate never enters Candidate Set | Runtime resolution |
| F05 | Predicate excludes all candidates | NO_CANDIDATE | PASS — pre-existing stage-`"predicate"` failure BEFORE CSP | Runtime resolution |
| F06 | Candidate input order reversed | Same selected identity | PASS — same ordering, same digests | Component CSP |
| F07 | Equivalent Registry-object spellings | Canonical identity preserved | PASS — exact Registry key, no rewriting | Runtime resolution |
| F08 | Missing policy | POLICY_UNAVAILABLE | PASS — `policy_reference_unresolved` | Runtime resolution |
| F09 | Unknown policy version | Explicit failure | PASS — exact `name@version`, no loosening | Runtime resolution |
| F10 | Unsupported policy type | POLICY_INVALID | PASS — ordering + object-type mismatch reasons | Runtime resolution + component CSP |
| F11 | Two equally ranked candidates | AMBIGUOUS | PASS — tied group recorded | Runtime resolution + component CSP |
| F12 | Ambiguous candidates without policy | No implicit first-match | PASS — explicit ambiguity, no policy | Runtime resolution |
| F13 | Governance-refused candidate | Excluded | PASS — component exclusion before ranking; runtime PermissionError → typed refusal | Component CSP + runtime admission seam |
| F14 | All candidates refused | REFUSED / explicit governed non-success | PASS — `refused`, `governance_exclusions` verbatim | Component CSP |
| F15 | Multiple outputs from one member | No unintended extra participation | PASS — both spellings recorded, exactly one selected, each participates once | Runtime resolution |
| F16 | PPRST alias-to-binding resolution | Stable logical member ID | PASS — alias authoritative through authored hydration | Authored end-to-end |
| F17 | Selected object changes under a new authorised resolution | New event, same logical member | PASS — same request identity, different keys/digests, same candidate-set digest | Runtime resolution |
| F18 | Candidate Set digest | Deterministic | PASS — order-independent reproduction | Component CSP |
| F19 | Selection-result digest | Deterministic | PASS — covers all ranking inputs | Component CSP |
| F20 | Recorded selection replay | Zero rediscovery | PASS — record-only reconstruction, no hub consultation | Recorded replay |
| F21 | Tampered selection evidence | Integrity failure | PASS — ordered candidates / selected identity / candidate-set digest tampers all detected | Recorded replay |
| F22 | Missing selection evidence | Explicit failure | PASS — `selection_evidence_missing` / `selection_evidence_incomplete:*` | Recorded replay |
| F23 | Legacy exact-reference uses | Unchanged | PASS — byte-identical hydration, no resolution evidence emitted | Authored end-to-end |
| F24 | End-to-end authored filtered uses with policy | Correct binding and provenance | PASS — predicate + policy through authored Chord to hydration; full evidence; replays with zero rediscovery; triage persona excluded by filtering yet present in `candidates_considered` | Authored end-to-end |

**D3-F01..F24: 24/24 PASS.** Every fixture has executable assertions; no fixture passes merely because its input parses.

## 14. Targeted regression (D11)

Population per commission §14 (tight blast-radius; **no full-suite run** — not required for D3 completion, scheduled for D7):

| Population | Suites | Result |
|---|---|---|
| D3 CSP | `test_ws6d_d3_csp.py` | 28/28 PASS |
| D2-L2 predicate filtering | `test_ws6d_d2l2_uses.py` | 49/49 PASS |
| D2 language (D1/L1/L3/L4/L5) | `test_ws6d_d1_institutional_identity.py`, `test_ws6d_d2l1_grammar.py`, `test_ws6d_d2l3_expressions.py` (70), `test_ws6d_d2l4_conditionals.py`, `test_ws6d_d2l5_indexing.py` (44) | ALL PASS |
| WS-3 binding | `test_ws3a_binding_realisation.py` (27), `test_ws3a_fixture_corpus_fa.py`, `test_ws3b_join_result_binding.py` (29), `test_ws3b_fixture_corpus_fb.py`, `test_ws3c_interpolator_realisation.py`, `test_ws3c_fixture_corpus_fc.py`, `test_ws3d_fixture_corpus_fd.py` | ALL PASS |
| WS6-C compatibility | `test_ws6c_alias_binding.py` (21), `test_ws6c_member_resolution_table.py`, `test_ws6c_r28_multiple_outputs.py` (28), `test_ws6c_governed_agreement.py`, `test_ws6c_emr_collective_replay.py`, `test_ws6c_m7_fix_native_format_correction.py` | ALL PASS |
| Effective IR / PPRST | `test_chorus_effective_ir.py`, `test_scena_effective_ir.py`, `test_ir_effective_builder.py`, `test_ir_effective_builder_e2e.py`, `test_effective_ir_governance_merge_x573.py` | ALL PASS |
| Replay / journal / governance | `test_runtime_replay_engine_x8133.py` (12), `test_runtime_replay_semantics_x838.py`, `test_replay_sealing_evaluator_x82h.py`, `test_emr_replay_reuse.py` (17), `test_emr_accepted_output_journal.py`, `test_chorus_replay_governance_semantics_x55c201.py`, `test_security_replay_enforcement_x849.py` | ALL PASS |
| Hydration | `test_cli_hydration_x5b.py`, `test_persona_effective_envelope.py` | ALL PASS |
| XM8 lockdown | `tests/mvp/test_xm8_lockdown.py` | 13 subfailures — ALL ATTRIBUTED (§15) |

**Aggregate: 887 passed / 13 failed (all 13 = attributed XM8 lockdown subfailures) / 446 subtests passed. Zero new non-lockdown failures.**

## 15. XM8 interim drift reconciliation (D11)

- Manifest `tests/fixtures/mvp/lockdown_manifest.json`: SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, membership 399, `status: locked` — recomputed at D3 open and D3 close: UNTOUCHED.
- The 13 lockdown subfailures re-verified at close match the 13 drifted members recorded in the D2 ledger EXACTLY (1:1, no new, no disappeared): `chorais/runtime/runtime_classes.py`, `chorais/runtime/stage_executor.py`, `chorais/scena/ast.py`, `chord/emitter/common.py`, `chord/ir/builder.py`, `chord/ir/effective_builder.py`, `chord/ir/types.py`, `chord/ir/validator.py`, `chord/parser/ast.py`, `chord/parser/generated/ChordLexer.py`, `chord/parser/generated/ChordParser.py`, `chord/parser/generated/ChordVisitor.py`, `tests/fixtures/mvp/golden_artifact_fingerprints.json`.
- **New D3 drift: ZERO.** Both D3 product surfaces (`candidate_selection.py`, `uses_resolution.py`) and both test suites are NON-members of XM8; no manifest member was modified by D3.
- Drift ledger updated additively with a D3 addendum (no new entries); the 13 discrepancies remain recorded FAILURES carried into the D7 re-freeze assessment. No re-freeze authorised or performed.

## 16. Remaining concerns and qualifications

1. **`selection_evidence` record field** (recorded implementation decision): added beyond the original D3 plan so replay digest verification carries all inputs on the record. Optional + defaulted; D2 records remain byte-identical. Flagged for the D7 certified-surface assessment.
2. **`canonical_identity` direction fix** (recorded implementation decision): the ordering-direction defect found during TDD was fixed in `candidate_selection.py` before any acceptance fixture was recorded; F17 proves the corrected semantics.
3. **`no_candidate` via runtime wiring is defensively unreachable** (empty predicate-matching raises the pre-D3 stage-`"predicate"` failure first). It remains covered at component level (F03) so the classification is fully specified.
4. **Policy-definition schema is newly established** (IMP08 finding): minimal declared-field schema through the existing generic Registry interface; no Registry API change; no frozen public schema introduced. The schema vocabulary is closed and fail-closed.
5. **Standing qualifications carried unchanged:** the 13 XM8 lockdown subfailures; the two smoke-fixture diagnostic qualifications (unversioned selection-policy reference, hyphenated provider key — Authority-reserved, NOT corrected here per directive); Q-D2-01..Q-D2-06 language qualifications.
6. **D7 certified-surface candidates now number three:** `chorais/runtime/expression_evaluator.py`, `chorais/runtime/uses_resolution.py`, `chorais/runtime/candidate_selection.py`.

## 17. Final milestone recommendation (D12)

**Classification: GREEN. Recommendation: CONTINUE — STOP before D4a.**

- D3-IMP01..IMP16: 16/16 PASS. D3-AC01..AC20: 20/20 PASS. D3-F01..F24: 24/24 PASS.
- Zero new non-lockdown regression failures; zero new XM8 drift; XM8 manifest untouched (verified by digest twice).
- Registry stewardship, discovery, predicate filtering and CSP execution remain four distinct responsibilities; the Registry and CCE consensus engine are digest-verified untouched; a single WS-3 resolver and single execution scheduler remain.
- Selection determinism is proven independently of policy existence (F06 permutation digest identity; F17 policy-variation determinism; F02 repeated-execution stability), and the exact-reference pathway is preserved as the compatibility baseline (F23).
- Historical replay is record-only with fail-closed integrity (F20–F22).

**STOP:** D4a (weighted agreement and veto) commencement requires separate Authority approval. No remote push, no manifest re-freeze, no historical rewriting performed.
