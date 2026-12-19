# WS6-D D5: Authority Checkpoint Disposition

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Milestone: D5, Multi-Round Deliberation and Institutional Adjudication
Disposition: GREEN, ACCEPTED WITH SEVEN QUALIFICATIONS. CONTINUE TO D6.

The completed WS6D-D5-MULTIROUND-DELIBERATION-IMPLEMENTATION-REPORT-01.md supports D5 acceptance. Bounded deliberation, procedural Chairman authority and explicitly appointed Arbiter adjudication are implemented without changing the CCE engine, Registry or accepted execution architecture.

## 1. D5 Acceptance

| Acceptance population | Result |
| --- | --- |
| D5-RISK01..RISK16 | 16/16 PASS |
| D5-I1..I4 | 4/4 COMPLETE |
| DS-01..DS-18 | 18/18 PASS |
| D5-01..D5-18 | 18/18 PASS |
| D5 suite | 35 passed |
| WS6-B/C/D and WS5A regression | 399 passed, 8 subtests |
| D2/D3 regression | 277 passed, 10 subtests |
| WS-3 binding/replay | 249 passed, 46 subtests |
| EMR replay-reuse | 17 passed |
| M7 exempt-surface regression | 22 passed, 1 attributed stale-pin failure |
| XM8 lockdown | 13 attributed failures |
| New non-lockdown functional failures | Zero |

The Authority accepts the targeted regression evidence. The stale M7 assertion and thirteen XM8 failures remain recorded failures pending preservation reconciliation.

## 2. Accepted Institutional Execution Contracts

### Multi-round deliberation

The Authority accepts:

- Zero-based round indices.
- Positive bounded round ceilings.
- Governance revalidation before each round.
- Immutable prior-round evidence.
- Deterministic contribution ordering.
- Explicit termination.
- No uncontrolled retry.

A three-round ceiling permits rounds 0, 1 and 2, with no fourth evaluation.

Ceiling exhaustion produces:

- CEILING_EXCEEDED / deliberation_ceiling_exhausted

This remains a valid non-converged collective outcome.

### Chairman

The accepted procedural permission is:

- manage_rounds

A Chairman receives no implicit casting vote, veto, adjudication authority or power to extend ceilings.

### Arbiter

An Arbiter must be:

- Explicitly appointed.
- Identified through an authored member alias.
- Governance-admitted.
- Granted authority for the specific conflict class.

The accepted conflict permissions include:

- resolve_model_conflict
- resolve_deadlock

An unavailable or refused Arbiter produces AUTHORITY_UNAVAILABLE, without implicit substitution.

### Conflict resolution

The accepted strategies are:

- fail_explicit
- bounded_deliberation
- appointed_arbiter
- escalation

No strategy may silently fall back to another.

## 3. Seven Carried Qualifications

The Authority preserves the following qualifications.

| ID | Determination |
| --- | --- |
| Q-D5-1 | Authored appointments carry one permission; list-form permissions are programmatic-only. |
| Q-D5-2 | Authored escalation is the accepted spelling of the conceptual escalation strategy. |
| Q-D5-3 | appointed_arbiter performs one evaluation; max_rounds is inert under that strategy. |
| Q-D5-4 | Legacy string Arbiter appointments confer no authority. |
| Q-D5-5 | Duplicate authored weight keys remain undetectable after AST/IR normalisation. |
| Q-D5-6 | The deciding round's evidence is appended during outcome finalisation. |
| Q-D5-7 | Collective-outcome replay-harness consumption remains unwired and requires D6 assessment. |

These qualifications do not block D5 acceptance.

**Mandatory D6 determination**

Q-D5-7 SHALL be a priority D6 acceptance item.

D6 must establish whether the existing replay harness can consume CollectiveOutcomeRecord directly and reconstruct institutional outcomes without provider calls or Registry rediscovery.

Journal-boundary verification alone SHALL NOT satisfy a claim of complete collective replay integration.

## 4. Risk and Rollback Acceptance

The Authority accepts the D5 risk assessment.

All fourteen risks, R-D5-01..R-D5-14, are classified CONTROL VERIFIED.

The rollback anchor remains:

- 5fd43c4d

The D5 implementation is confined to:

- chorais/runtime/stage_executor.py

The accepted rollback procedure remains available, but no rollback was triggered.

No destructive reset or historical rewriting is authorised.

## 5. XM8 Preservation

The Authority accepts D5-1 as attributable interim drift.

Surface: chorais/runtime/stage_executor.py

Before:

- c8885e13832a18597dfe09e9251f59779475b58b15414ff33352a024b1b187cd

After:

- bb13090fc6ca38c4b7bbc1e240a56ef211243361ef495ff4e91a004bf89309b9

The manifest remains:

- SHA-256: 88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922
- Membership: 399
- Status: LOCKED

The thirteen attributed discrepancies remain unresolved pending D7.

No XM8 re-freeze or membership modification is authorised.

## 6. D6 Commencement Authority

The Authority explicitly directs CONTINUE TO D6.

D6 SHALL implement and validate Institutional Provenance, Collective Replay and Multi-Round Evidence Integrity.

### Authorised D6 scope

- Versioned institutional outcome records.
- Multi-round decision provenance.
- Chairman procedural attribution.
- Arbiter appointment and adjudication attribution.
- CCE and Equal-Voice evidence preservation.
- Decision-mode and conflict-resolution provenance.
- Recorded non-converged outcomes.
- Collective-outcome replay-harness consumption.
- Zero-provider-call recorded replay.
- Integrity and tamper rejection.
- Legacy EMR compatibility.
- Calling-Scena outcome compatibility.

### Critical replay requirement

D6 SHALL distinguish:

- Journal integrity: A recorded outcome can be retrieved and its digest verified.
- Replay consumption: The replay harness consumes the accepted record and reconstructs the collective outcome.
- Execution recovery: A failed or interrupted execution resumes or rebinds.

Only the first two are within D6 scope.

Durable cross-process restart and mesh recovery remain excluded.

## 7. Mandatory D6 Acceptance

Zed SHALL establish executable acceptance evidence for:

| Gate | Requirement |
| --- | --- |
| D6-01 | Institutional outcome record versioned |
| D6-02 | Round identities preserved |
| D6-03 | Member revisions attributable |
| D6-04 | Chairman actions attributable |
| D6-05 | Arbiter authority and rationale preserved |
| D6-06 | CCE and Equal-Voice evaluations preserved |
| D6-07 | Decision-mode provenance correct |
| D6-08 | Valid unresolved outcomes journalled |
| D6-09 | CollectiveOutcomeRecord consumed by replay harness |
| D6-10 | Replay makes zero provider calls |
| D6-11 | Replay makes zero Registry rediscovery calls |
| D6-12 | Tampered records fail integrity checks |
| D6-13 | Missing records fail explicitly |
| D6-14 | Conflicting records fail explicitly |
| D6-15 | Legacy accepted-output replay remains compatible |
| D6-16 | Calling-Scena output remains typed and addressable |
| D6-17 | Targeted regression passes |
| D6-18 | XM8 drift fully attributed |

D6-01..D6-18 SHALL be individually evidenced.

## 8. D6 Regression Direction

D6 SHALL use affected and tight blast-radius regression.

Required populations:

- D6 institutional provenance.
- D5 multi-round deliberation.
- D4b CCE integration.
- D4a weighted agreement and veto.
- WS6-C collective EMR.
- Existing EMR journal/replay.
- Governance and refusal.
- WS-3 binding.
- Relevant legacy WS5/WS6 compatibility.
- XM8 lockdown.

The complete unit suite remains scheduled for D7 unless an authorised parser-regeneration cycle occurs.

## 9. D6 Authority Checkpoint

At completion, Zed SHALL return:

- WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-IMPLEMENTATION-REPORT-01.md

Including:

- Exact changed-surface inventory.
- Record schema and versioning.
- Round and institutional provenance.
- Replay-harness integration.
- Journal integrity evidence.
- Negative-path fixtures.
- Legacy compatibility.
- Targeted regression counts.
- XM8 interim drift reconciliation.
- Residual qualifications.
- D7 readiness recommendation.

D7 SHALL NOT COMMENCE WITHOUT AN EXPLICIT AUTHORITY CONTINUE DIRECTION.

## 10. Final Authority Determinations

- D-1: D5 is ACCEPTED WITH SEVEN RECORDED QUALIFICATIONS.
- D-2: Multi-round deliberation and institutional adjudication are accepted.
- D-3: The fourteen D5 risks are accepted as controlled.
- D-4: D5 rollback readiness is accepted; no rollback was required.
- D-5: Q-D5-7 becomes a mandatory D6 replay-integration obligation.
- D-6: D6 implementation is AUTHORISED TO COMMENCE.
- D-7: D6 acceptance and targeted regression are mandatory.
- D-8: XM8 re-freeze remains reserved for D7.
- D-9: D7 commencement requires separate Authority approval.
- D-10: No remote push or publication is authorised.

## Authority Sign-off

Authority: figurativelycthulhu

Disposition: ACCEPT D5; AUTHORISE CONTROLLED D6 INSTITUTIONAL PROVENANCE AND REPLAY IMPLEMENTATION

- D5: ACCEPTED
- D6: AUTHORISED
- D7: NOT RELEASED
- XM8: 399 MEMBERS, LOCKED
- Regression: Targeted, tight blast radius
- Remote push: NOT AUTHORISED

End of D5 Authority Checkpoint.

---

## Executor recording note (Zed)

Recorded verbatim at the D6 opening. The D5 milestone commit hash addendum records `9c8c23c1` (parent `b189cc1f`, zero XM8-manifest delta, 6 files +3410/−614, LOCAL ONLY, NO PUSH); the hash-record commit is `8e756b88`. The D5 checkpoint package (report, ledger D5-1, commits) was returned to the Authority and is accepted by this disposition.
