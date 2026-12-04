# AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-01
Identity & Attribution Realisation

Authority: ECOS Authority
 Act ID: AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-01
 Parent Tranche: ECOS-F:15 Understanding Realisation
 Workstream: WS-B-2
 Status: COMMISSIONED
 Classification: Foundational Identity Implementation Workstream

## 1. Purpose

WS-B-2 exists to realise the identity and attribution foundations defined by:

DG-08
Identity & Attribution


and consumed throughout:

DG-03 Understanding Events

DG-06 Perspective Execution

DG-07 Lens Execution

DG-10 Understanding Runtime


The objective is:

No anonymous interpretation.

No anonymous execution.

No anonymous governance interaction.


The workstream shall establish attribution, provenance and execution identity throughout the Understanding Layer.

## 2. Dependency Gates
### DG-08
Identity & Attribution

Status:

CLOSED


Authority Reference:

AUTHORITY-ECOS-F-15-DG-08-DISPOSITION-01


Binding outputs:

DP-ID-A through DP-ID-H

### DG-03
Understanding Event

Status:

CLOSED


Authority Reference:

AUTHORITY-ECOS-F-15-DG-03-DISPOSITION-01


Binding outputs:

DP-UE-A through DP-UE-G

### DG-10
Understanding Runtime

Status:

CLOSED


Authority Reference:

AUTHORITY-ECOS-F-15-DG-10-DISPOSITION-01


Binding outputs:

RS-1 through RS-16

G-R1 through G-R12

## 3. Scope

Implement:

Identity by Declaration

Execution Identity

Attribution

Provider Provenance

Perspective Attribution

Lens Attribution

Runtime Attribution

Governance Attribution


This workstream does not implement:

Identity Issuance

External Identity Providers

Federated Identity

Authority Evaluation

Governance Policy


Those remain outside scope.

## 4. Mandatory Deliverables
### WS-B-2-D1
Identity Model Realisation

Implement:

Understanding Event Identity

Engram Identity

Perspective Identity Consumption

Lens Identity Consumption


consistent with DG-08.

### WS-B-2-D2
Attribution Subsystem

Implement:

Requested By

Executed By

Reviewed By

Approved By

Provider Identity

Determinism Profile


capture and persistence.

### WS-B-2-D3
Provenance Model

Implement:

Execution Provenance

Replay Provenance

Promotion Provenance

Engram Provenance


with immutability guarantees.

### WS-B-2-D4
Runtime Attribution Enforcement

Implement:

No anonymous runtime execution.


The runtime shall refuse:

Missing attribution

Ambiguous attribution


with typed failures.

### WS-B-2-D5
Provider Identity Integration

Implement:

Provider Identity

Execution Identity

Determinism Profile


as provenance only.

No provider authority surface is authorised.

### WS-B-2-D6
Attribution Verification Estate

Produce:

Identity tests

Attribution tests

Replay attribution tests

Negative tests

Provider provenance tests

## 5. Implementation Checklist
### Identity
□ Understanding Event identity operational

□ Engram identity operational

□ Runtime identity propagation operational

□ Replay identity preservation operational

### Attribution
□ Requested By persisted

□ Executed By persisted

□ Reviewed By persisted

□ Approved By persisted

□ Provider Identity persisted

□ Determinism Profile persisted

### Runtime Enforcement
□ Anonymous execution refused

□ Ambiguous execution refused

□ Replay attribution preserved

□ Promotion attribution preserved

### Provenance
□ Perspective provenance preserved

□ Lens provenance preserved

□ Signal provenance preserved

□ Runtime provenance preserved

□ Governance provenance preserved

## 6. Acceptance Tests
### RAT-B2-1
Identity Creation

Create:

Understanding Event

Engram Candidate


Verify:

Identity exists


Pass:

Identity stable.

### RAT-B2-2
Attribution Capture

Execute runtime.

Verify:

Requested By

Executed By

Provider Identity


persisted.

### RAT-B2-3
Anonymous Refusal

Attempt:

Execution without attribution.


Pass:

Typed refusal.

### RAT-B2-4
Replay Attribution

Replay an Event.

Verify:

Original attribution preserved.

### RAT-B2-5
Provider Provenance

Verify:

Provider recorded.

Provider never becomes authority.

### RAT-B2-6
Determinism Profile

Verify:

Determinism Profile carried

Persisted

Replayable

### RAT-B2-7
Provenance Continuity

Verify:

Perspective

Lens

Signals

Runtime

Governance


retain provenance across lifecycle.

### RAT-B2-8
Promotion Attribution

Verify:

Promotion decisions remain attributable.

## 7. Risks
### R-B2-1
Attribution Drift

Risk:

Events created without complete attribution.


Mitigation:

Mandatory runtime enforcement.

### R-B2-2
Identity Ambiguity

Risk:

Multiple identities competing for ownership.


Mitigation:

DG-08 path only.

### R-B2-3
Provider Authority Leakage

Risk:

Providers treated as authority.


Mitigation:

Provider provenance only.

### R-B2-4
Replay Identity Corruption

Risk:

Replay rewrites attribution.


Mitigation:

Replay invariants.

## 8. Milestone Plan
### M-B2-1

Identity Infrastructure Complete

### M-B2-2

Attribution Capture Complete

### M-B2-3

Runtime Enforcement Complete

### M-B2-4

Provider Integration Complete

### M-B2-5

Replay Attribution Complete

### M-B2-6

Identity & Attribution Acceptance

## 9. Sign-Off Criteria
### Technical
□ Identity implemented

□ Attribution implemented

□ Runtime enforcement implemented

□ Replay attribution implemented

### Runtime
□ DG-03 honoured

□ DG-08 honoured

□ DG-10 honoured

### Governance
□ No anonymous execution

□ Provenance complete

□ No authority leakage

## 10. Success Criteria

WS-B-2 succeeds when:

Every Understanding execution
can answer:

Who requested this?

Who executed this?

Which provider participated?

Which runtime executed?

Which governance decision occurred?


through persisted, replayable evidence.

## 11. Authority Intent

The Understanding Layer cannot become operational without accountability.

WS-B-2 therefore exists to ensure:

Every Event

Every Engram

Every Replay

Every Promotion


remains attributable, auditable and explainable.

The Authority expects identity and attribution to become permanent runtime guarantees upon completion of this workstream.

---

# AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-01
ADDENDUM-01
Implementation Milestones and Formal Acceptance

Authority: ECOS Authority
 Parent Act: AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-01
 Status: ACTIVE ADDENDUM

## 1. Purpose

The Authority requires WS‑B‑2 implementation to progress through explicit milestone gates.

The objective is:

Identity

→ Attribution

→ Enforcement

→ Provenance

→ Replay

→ Acceptance


with a reviewable artefact and acceptance decision at each stage.

## 2. Milestone Structure
### M-B2-1
Identity Infrastructure Complete
Scope
WS-B-2-D1

Deliverables
Identity Model Implementation

Identity Construction

Identity Validation

Identity Persistence

Acceptance Tests
RAT-B2-1
Identity Creation

RAT-B2-1A
Identity Resolution

RAT-B2-1B
Identity Stability

Exit Criteria
Identity records persist.

Identity survives replay.

Identity remains stable.

### M-B2-2
Attribution Capture Complete
Scope
WS-B-2-D2

Deliverables
RequestedBy

ExecutedBy

ReviewedBy

ApprovedBy

ProviderIdentity

DeterminismProfile


capture implemented.

Acceptance Tests
RAT-B2-2
Attribution Capture

RAT-B2-2A
Provider Attribution

RAT-B2-2B
Determinism Attribution

Exit Criteria
No anonymous execution path exists.

### M-B2-3
Runtime Enforcement Complete
Scope
WS-B-2-D4

Deliverables
Anonymous Refusal

Ambiguous Identity Refusal

Missing Attribution Refusal

Acceptance Tests
RAT-B2-3
Anonymous Refusal

RAT-B2-3A
Ambiguous Identity Refusal

RAT-B2-3B
Missing Attribution Refusal

Exit Criteria
Every execution is attributable.

### M-B2-4
Provider Integration Complete
Scope
WS-B-2-D5

Deliverables
Provider Identity

Provider Provenance

Provider Determinism

Acceptance Tests
RAT-B2-4
Provider Provenance

RAT-B2-4A
Provider Replay

Exit Criteria
Provider provenance preserved.
Provider never becomes authority.

### M-B2-5
Replay Attribution Complete
Scope
WS-B-2-D3

Deliverables
Execution Provenance

Replay Provenance

Engram Provenance

Promotion Provenance

Acceptance Tests
RAT-B2-5
Replay Attribution

RAT-B2-5A
Perspective Provenance

RAT-B2-5B
Lens Provenance

RAT-B2-5C
Promotion Provenance

Exit Criteria
Replay preserves attribution exactly.

### M-B2-6
Identity & Attribution Acceptance
Scope
Entire WS-B-2 Estate

Acceptance Tests
RAT-B2-E2E-1
Normal Runtime Flow

RAT-B2-E2E-2
Replay Flow

RAT-B2-E2E-3
Engram Candidate Flow

RAT-B2-E2E-4
Promotion Flow

Exit Criteria
WS-B-2
COMPLETE · REVIEW-READY

## 3. Formal Acceptance Checklist
### Identity
□ Understanding Event identity operational

□ Engram identity operational

□ Derived Assertion identity posture honoured

□ Identity survives persistence

□ Identity survives replay

### Attribution
□ RequestedBy implemented

□ ExecutedBy implemented

□ ReviewedBy implemented

□ ApprovedBy implemented

□ ProviderIdentity implemented

□ DeterminismProfile implemented

### Runtime Enforcement
□ Anonymous execution impossible

□ Ambiguous execution refused

□ Missing attribution refused

□ Typed error paths implemented

### Provenance
□ Perspective provenance preserved

□ Lens provenance preserved

□ Runtime provenance preserved

□ Provider provenance preserved

□ Governance provenance preserved

### Replay
□ Replay attribution preserved

□ Replay identities preserved

□ Replay determinism profile preserved

□ Replay provenance preserved

### DG Compliance
□ DG-03 honoured

□ DG-08 honoured

□ DG-10 honoured

□ No authority leakage

□ No semantic drift

## 4. Sign-Off Criteria
### Technical Sign-Off
□ All RAT-B2-* tests pass

□ All milestone exit criteria pass

□ go test ./... passes

□ registergen -verify passes

### Runtime Sign-Off
□ Identity correct

□ Attribution complete

□ Runtime refusals correct

□ Replay fidelity correct

### Governance Sign-Off
□ Attribution complete

□ Auditability complete

□ Authority separation preserved

□ Provider not treated as authority

### Authority Acceptance Gate

WS-B-2 may only be marked:

COMPLETE · ACCEPTED


when:

M-B2-1
M-B2-2
M-B2-3
M-B2-4
M-B2-5
M-B2-6


and:

All RAT-B2-* tests

All checklist items

All sign-offs


are satisfied.

## 5. Authority Intent

Identity and Attribution are not implementation details.

They are the answer to:

Who requested this?

Who executed this?

What provider participated?

What runtime participated?

What governance decision occurred?


This workstream succeeds when every Understanding Layer artefact can answer those questions through persisted, replayable evidence with no ambiguity and no anonymous execution path.
