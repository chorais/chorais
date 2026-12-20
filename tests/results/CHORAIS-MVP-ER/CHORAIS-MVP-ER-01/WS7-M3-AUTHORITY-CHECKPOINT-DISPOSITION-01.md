# WS-7 W7-M3: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Milestone: W7-M3, Error Propagation and Termination Evidence

Disposition: GREEN. ACCEPT W7-M3 WITH RECORDED QUALIFICATIONS. CONTINUE TO W7-M4 SUBJECT TO SEPARATE IMPLEMENTATION COMMISSION.

The completed WS7-M3-IMPLEMENTATION-REPORT-01.md demonstrates that W7-M3 has delivered digest-protected error and termination evidence without changing existing routing, governance or retry behaviour.

## 1. Milestone Acceptance

| Acceptance population | Result |
|---|---|
| W7-M3-IMP01..IMP16 | 16/16 PASS |
| W7-M3-AC01..AC24 | 24/24 PASS |
| W7-M3-F01..F36 | 36/36 PASS |
| W7-M3-NEG01..NEG16 | 16/16 PASS |
| Executable M3 suite | 52 passed |
| GOV1-01..10 | PASS |
| New functional regressions | Zero reported |
| Unexplained XM8 drift | Zero |

The Authority accepts ErrorTerminationRecord schema ws7-error-termination:1.0, including deterministic identity, canonical-JSON SHA-256 integrity, conflict detection, tamper rejection and journal-backed reconstruction.

This acceptance covers journal reconstruction, not replay-harness consumption. The latter remains reserved for W7-M6.

## 2. R-5: Legacy Error Vocabulary

Determination: RATIFIED WITH EXPLICIT COVERAGE LIMITATION.

The Authority accepts the current rule:

An ErrorTerminationRecord is created only when the error has an accepted runtime.* canonical identity.

Errors carrying only legacy diagnostic identities, such as binding.*, SHALL NOT be assigned invented canonical codes.

### Binding conditions

- Original diagnostic identity remains preserved through existing error carriage.
- Missing canonical identity is treated as an explicit evidence limitation.
- No fabricated runtime.* code is permitted.
- No unrelated generic code may be substituted.
- No governance refusal may become handler-eligible through conversion.
- Future canonical mappings require separately authorised taxonomy reconciliation.

R-5 does not establish complete error-record coverage across all legacy vocabularies.

That limitation SHALL remain visible in W7-M7 acceptance evidence.

## 3. R-6: Causal-Chain Derivation

Determination: RATIFIED.

The Authority accepts the deterministic causal-reference rule.

For downstream records of kinds:

- error_classified
- transition_selected
- termination

the implementation MAY derive the causal reference from the latest preceding error_raised record within the same execution and stage.

### Required precedence

1. Explicit accepted upstream causal reference, where supplied.
2. Latest applicable same-stage error_raised reference.
3. Existing deterministic error-origin fallback where no prior evidence exists.

### Restrictions

- Never cross execution boundaries.
- Never infer a causal relationship solely from matching error text.
- Never reference a future event.
- Never rewrite earlier evidence.
- Preserve the selected causal reference in the journal.
- Reject missing mandatory causal identity where no authorised fallback applies.

This rule is accepted for the current sequential execution contract.

Future parallel or interleaved error-event handling SHALL demonstrate that causal attribution remains unambiguous.

## 4. R-7: Residual Implementation Qualifications

Determination: ACCEPT AND RETAIN.

The Authority acknowledges three implementation boundaries.

| Qualification | Accepted treatment |
|---|---|
| Projection carriage | Tool-error origin metadata may arrive under upstream_metadata; the current fallback remains recorded. |
| EMJ-W12 import constraint | The journal retains its exact permitted import set. No Error Registry import is authorised. |
| F17 refusal shape | The existing empty placeholder output remains unchanged after dispatch refusal. |

These qualifications do not block M3 acceptance.

No additional source modification is authorised solely to remove them.

## 5. Preservation and Regression

The Authority accepts the interim drift accounting.

### XM8 baseline

Manifest SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Version: X.M.8
Status: LOCKED

### Attributed lockdown discrepancies

| Milestone | Distinct drifted members |
|---|---|
| W7-M1 | 6 |
| W7-M2 | 4 additional |
| W7-M3 | 4 additional |
| Total | 14 |

The M3 changes to stage_executor.py and accepted_output_journal.py supersede their earlier M1 digests rather than creating additional distinct manifest discrepancies.

### Known regression qualifications

- M7 byte-identity test: 22/23.
- DS18 stale-manifest assertion: unresolved.
- XM8 lockdown: 14 attributed subfailures.
- No unexplained drift.

The historical failing tests SHALL remain recorded as failures until separately authorised preservation reconciliation.

No XM8 re-freeze or M7 pin correction is authorised.

## 6. W7-M4 Progression

The Authority directs CONTINUE TO W7-M4, subject to a separate implementation commission.

The next milestone is:

W7-M4: ON_ERROR Transition Reconciliation and Deterministic Routing

Its implementation scope SHALL address:

- Stage-level ON_ERROR selection.
- Authored-order precedence.
- Explicit priority handling.
- Multiple-match ambiguity.
- Governance-refusal precedence.
- Transition identity and provenance.
- Existing graph-level ErrorRouteIR compatibility.
- Dormant on_error attribute branches.
- Replay-compatible routing evidence.
- Legacy transition compatibility.

### Critical architectural restriction

The existing stage-level and graph-level routers remain separate until the AD-5 compatibility gate is satisfied.

No graph-to-stage lowering may occur merely because W7-M4 begins.

## 7. Mandatory W7-M4 Entry Gates

The next commission SHALL require:

| Gate | Requirement |
|---|---|
| M4-G01 | Existing stage routing behaviour baselined |
| M4-G02 | Existing graph routing behaviour baselined |
| M4-G03 | AD-5 graph-to-stage compatibility demonstrated |
| M4-G04 | Authored-order precedence contract finalised |
| M4-G05 | Multiple-match ambiguity rule finalised |
| M4-G06 | Governance refusal precedence preserved |
| M4-G07 | Dormant-branch removal scope and re-pin authority established |
| M4-G08 | Replay and trace compatibility assessed |
| M4-G09 | Certified surfaces and standing pauses reconciled |
| M4-G10 | No excluded recovery or retry implementation required |

### AD-5 gate

The PIE compatibility assessment identified material differences:

- Graph wildcard any.
- Graph fan-out to all matches.
- Graph fail_fast.
- Different identity spaces.
- Different trace and replay contracts.

If these cannot be reconciled without semantic loss, Zed SHALL return for Authority adjudication rather than implement an approximation.

## 8. W7-M4 Acceptance Preparation

The W7-M4 commission SHALL include executable tests for:

- Authored-order routing.
- Priority ordering.
- Same-priority ambiguity.
- Multiple matching error transitions.
- Governance refusal bypass prevention.
- Missing handler.
- Unknown target stage.
- Graph wildcard compatibility.
- Graph fan-out preservation.
- fail_fast preservation.
- Dormant-branch removal.
- Routing evidence integrity.
- Recorded replay.
- Existing golden transition compatibility.
- No second routing engine.
- XM8/M7 drift attribution.

The complete unit suite remains reserved for W7-M7 unless parser regeneration is separately authorised.

## 9. Continuing Programme Restrictions

The following remain binding:

- RQ-5 compatibility assessment before W7-M6.
- Pause #6 provider-path authority before affected W7-M5 implementation.
- Retry INV-1/3/5/6 remediation under separate Authority.
- XM8 membership and re-freeze under separate preservation authority.
- All thirteen standing pauses.
- FCQR statuses unchanged.
- WS-LE unified, post-WS-7 and unopened.
- No remote push or publication.

## 10. Final Authority Determinations

- D-1: W7-M3 is ACCEPTED AS GREEN.
- D-2: W7-M3-IMP01..IMP16 and AC01..AC24 are accepted.
- D-3: W7-M3-F01..F36 and NEG01..NEG16 are accepted.
- D-4: R-5 legacy-vocabulary evidence limitation is RATIFIED.
- D-5: R-6 causal-chain derivation is RATIFIED.
- D-6: R-7 residual qualifications are ACCEPTED AND RETAINED.
- D-7: Fourteen XM8 discrepancies remain attributed and unresolved.
- D-8: W7-M4 progression is APPROVED SUBJECT TO SEPARATE IMPLEMENTATION COMMISSION.
- D-9: W7-M5..M7 remain checkpoint-controlled.
- D-10: No recovery, retry expansion, re-freeze or remote push is authorised.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT W7-M3; RATIFY R-5/R-6; RETAIN R-7; DIRECT CONTROLLED W7-M4 PROGRESSION

W7-M3: ACCEPTED
W7-M4: NEXT MILESTONE, COMMISSION REQUIRED
ErrorTerminationRecord: ACCEPTED
XM8: 405 MEMBERS, LOCKED
Regression: TARGETED
Remote push: NOT AUTHORISED

End of W7-M3 Authority Checkpoint.
