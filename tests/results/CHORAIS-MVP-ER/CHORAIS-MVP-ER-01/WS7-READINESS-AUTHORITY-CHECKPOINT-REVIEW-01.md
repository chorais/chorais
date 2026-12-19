# WS-7 Readiness: Authority Checkpoint Review

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01

Recommended disposition: PASS WITH CONDITIONS. ACCEPT READINESS ASSESSMENT. RETURN WS-7 TO ITS ORIGINAL SCOPE.

The assessment has identified an important architectural boundary that should be resolved before any WS-7 implementation commission.

WS-7 is Governance, Provenance and Execution Evidence, not a general Runtime Resilience workstream.

The Executor was correct to report this conflict rather than silently adopt the broader recovery scope.

## 1. Readiness Assessment

The Authority should accept the completed evidence-only assessment.

| Acceptance area | Result |
|---|---|
| WS7-AP01..AP24 | 24/24 PASS |
| WS7-AP-D01..D17 | 17/17 delivered |
| Assessment classification | PASS WITH CONDITIONS |
| XM8 membership | 405 |
| XM8 integrity | PASS |
| Unexplained drift | Zero |
| Behavioural modifications | None |
| Standing-pause changes | None |
| FCQR mutations | None |
| Remote push | None |

Assessment: ACCEPTABLE.

However, design readiness does not establish implementation readiness.

## 2. AD-1: WS-7 Scope Reconciliation
Recommended determination: UPHOLD ORIGINAL SCOPE

The Authority should reaffirm:

WS-7 owns Governance, Provenance and Execution Evidence.

Runtime Resilience, durable restart, checkpoint recovery and mesh rebinding remain governed by their separately adopted successor scope.

WS-7 may establish the error, governance and evidence contracts required by those capabilities without implementing the recovery machinery itself.

### Proposed WS-7 responsibilities
- Canonical governance evidence.
- Execution evidence integrity.
- Error classification and provenance.
- Deterministic error propagation.
- Governance decision attribution.
- Existing ON_ERROR transition reconciliation.
- Execution termination evidence.
- Replay and provenance compatibility.
- Provider/model attribution.
- WS-LE prerequisite contracts.

### Explicit exclusions
- Durable restart implementation.
- Checkpoint recovery.
- Mesh recovery.
- Execution rebinding.
- General automatic retry.
- Registry rediscovery.
- New recovery scheduler.

This is the most important decision needed before D0 design.

## 3. AD-2 and AD-3: Recovery and Registry Ownership

I recommend preserving the existing ownership boundaries.

**AD-2: Runtime Resilience**

Retain recovery and restart under the adopted Runtime Resilience successor.

WS-7 may define:

- Error classifications.
- Recovery eligibility.
- Governance requirements.
- Evidence obligations.
- Transition interfaces.

It must not implement recovery itself.

**AD-3: Registry re-resolution**

Retain Registry stewardship and the accepted consumer-side CSP boundary.

WS-7 should not introduce a new Registry-selection mechanism.

Future re-resolution must create a new attributable resolution event, not silently modify historical replay.

## 4. AD-4: Automatic Retry Governance

The finding that three automatic retry mechanisms already exist deserves particular scrutiny.

More importantly, the reported backoff is calculated but never slept.

I recommend:

**AD-4: DESIGN RECONCILIATION REQUIRED BEFORE ANY RETRY BEHAVIOURAL CHANGE.**

Zed should determine:

- Which mechanisms currently retry.
- Which failures trigger each mechanism.
- Whether retries are bounded.
- Whether governance is revalidated.
- Whether repeated tool/provider calls are idempotent.
- Whether backoff is required or merely recorded.
- Whether retries are visible in execution evidence.
- Whether existing retries conflict with standing pauses.

No new retry mechanism should be authorised until this is resolved.

## 5. AD-5: Certified Surfaces and XM8

The accepted preservation baseline remains:

XM8 SHA-256:

43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b

Membership: 405
Status: LOCKED

Zed should return a revised certified-surface schedule aligned to the original WS-7 scope.

Priority surfaces should include:

- Error Registry.
- Orchestration error classifications.
- Governance evidence.
- Execution-event contracts.
- ON_ERROR transition representation.
- Provider/model attribution.
- Relevant provenance and replay interfaces.

No protected-surface modification is authorised at readiness acceptance.

## 6. AD-6: ON_ERROR Contract

This is the second major architectural decision.

The assessment identifies:

- An executed stage-level ON_ERROR transition.
- A graph-level ErrorRouteIR without a runtime consumer.
- A dead getattr(transition, "on_error") branch.
- Divergent canonicalisation and first-transition behaviour.

These are distinct findings.

### Recommended determination

WS-7 SHALL reconcile the existing ON_ERROR execution and evidence contracts.

The design should determine whether:

- Stage-level transitions remain authoritative.
- Graph-level routes become executable.
- The unused branch should be removed or superseded.
- Transition ordering requires correction.
- Error routing needs additional governance.
- Existing replay evidence remains compatible.

However:

WS-7 SHALL NOT implement Chord's future on error language statement.

That remains WS-LE scope.

## 7. AD-7: FCQR Concern Destinations

The reported concern position remains:

| Concern | Status | Recommended treatment |
|---|---|---|
| R-17 | OPEN | Retain existing ownership |
| R-27 | OPEN | Dependency only |
| R-28 | CLOSED | Preserve closure |
| R-29 | OPEN | Assess for WS-7 implementation |
| R-30 | OPEN | Retain provider-binding successor |

I recommend provisionally allocating R-29 to WS-7 design, subject to reconciliation of its exact original closure requirement.

No concern status or destination should be mutated merely by accepting the readiness assessment.

## 8. Standing-Pause Determination

All thirteen standing pauses should remain in force.

The assessment identifies potential relevance for:

- Pause #6: Provider-path changes.
- Pause #12: Recovery implementation.

### Recommended posture

Neither exception is currently justified for the evidence-only design phase.

WS-7 should first determine whether its original governance/provenance scope can be implemented without lifting either pause.

No pause exception is granted now.

The previous WS6-D pause #1/#5 exceptions remain expired.

## 9. WS-LE Prerequisites

The assessment confirms that WS-LE should remain unified and scheduled after WS-7.

WS-7 must deliver two accepted contracts before WS-LE opens.

**A. Canonical error taxonomy**

Including:

- Error identities.
- Classification.
- Propagation.
- Handler eligibility.
- Governance restrictions.
- Terminal versus recoverable errors.

**B. ON_ERROR transition contract**

Including:

- Trigger semantics.
- Handler selection.
- Execution scope.
- Transition precedence.
- Termination behaviour.
- Replay evidence.

WS-LE can then implement the authored on error construct without inventing a second error-routing system.

## 10. Recommended Next Authority Commission

I recommend issuing:

AUTHORITY-CHORAIS-MVP-ER-01-WS7-D0-GOVERNANCE-PROVENANCE-AND-EXECUTION-EVIDENCE-DESIGN-COMMISSION-01

Its mandatory design populations should be:

| Population | Objective |
|---|---|
| GOV-01..08 | Governance evidence and admission contracts |
| ERR-01..12 | Canonical error taxonomy |
| ROUTE-01..10 | ON_ERROR transition reconciliation |
| PROV-01..08 | Execution and source provenance |
| REPLAY-01..08 | Replay/evidence compatibility |
| FCQR-01..07 | Concern ownership and destinations |
| PAUSE-01..13 | Standing-pause compliance |
| WSLE-01..06 | WS-LE prerequisite handover |

The D0 commission should remain evidence-only.

It should return an exact certified-surface implementation schedule and a revised WS-7 milestone runbook.

## Final Recommended Authority Determination

- D-1: WS-7 readiness assessment ACCEPTED WITH CONDITIONS.
- D-2: Original WS-7 scope REAFFIRMED.
- D-3: Runtime Resilience remains a SEPARATE SUCCESSOR.
- D-4: Recovery and restart implementation EXCLUDED FROM WS-7.
- D-5: Existing automatic retries require GOVERNANCE RECONCILIATION.
- D-6: ON_ERROR transition reconciliation is IN WS-7 DESIGN SCOPE.
- D-7: Chord on error syntax remains WS-LE SCOPE.
- D-8: R-29 is a PROVISIONAL WS-7 DESIGN CANDIDATE.
- D-9: All thirteen standing pauses remain BINDING.
- D-10: XM8 remains 405 MEMBERS, LOCKED.
- D-11: WS-7 behavioural implementation remains NOT AUTHORISED.
- D-12: WS-LE remains UNIFIED, POST-WS-7, UNOPENED.
- D-13: No remote push or publication authority granted.

## Authority Sign-off

Authority: figurativelycthulhu

Recommended disposition: ACCEPT WS-7 READINESS; RATIFY ORIGINAL SCOPE; COMMISSION GOVERNANCE, PROVENANCE AND EXECUTION-EVIDENCE DESIGN

WS-6: CLOSED
WS-7: DESIGN ENTRY READY
Runtime Resilience: SEPARATE SUCCESSOR
WS-LE: POST-WS-7
XM8: 405 MEMBERS, LOCKED
Remote push: NOT AUTHORISED
