# AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01
# ADDENDUM-07
# M-B3-6 Acceptance Test Matrix

Authority: ECOS Authority
 Parent Workstream: WS-B-3 Roles & Permissions Foundation Realisation
 Parent Milestone: M-B3-6 Roles & Permissions Acceptance
 Status: ACTIVE ADDENDUM

1. Purpose

M‑B3‑6 is a workstream acceptance milestone.

Unlike previous milestones, its purpose is not to validate a single implementation area.

Its purpose is to validate that the complete:

Role

Assignment

Authority Binding

Operation Permission


estate behaves as a coherent governance foundation.

2. Verification Categories

The acceptance matrix shall contain four categories:

Golden

Dark

Failure

Integration


and every acceptance criterion must be covered by at least one category.

3. Golden Test Matrix
RAT-B3-6-G1
Complete Governance Chain

Construct:

Role
→ Assignment
→ Authority Binding
→ Permission
→ Participation Decision


Pass:

Every hop replayable.

Every hop attributable.

Every hop auditable.

RAT-B3-6-G2
Cross-Provider Equivalence

Run:

Filesystem

SQLite

PostgreSQL


Pass:

Equivalent governance outcomes.

RAT-B3-6-G3
Governance Audit Reconstruction

Reconstruct a complete governance decision.

Pass:

Role

Assignment

Binding

Permission

Decision


all recoverable from persisted records.

RAT-B3-6-G4
Participation Trace

Reconstruct:

Why participation was allowed.


Pass:

No external state required.

RAT-B3-6-G5
Replay Equivalence

Replay accepted decisions.

Pass:

Replay output
=
original output.

4. Dark Test Matrix
RAT-B3-6-D1
Retired Role

Replay a retired role chain.

Pass:

Retirement disclosed.

Replay succeeds.

RAT-B3-6-D2
Retired Assignment

Replay historical assignment.

Pass:

Historical context preserved.

RAT-B3-6-D3
Refused Participation

Replay a refusal.

Pass:

Refusal rationale preserved.

RAT-B3-6-D4
Explicit None Surfaces

Replay governance records with:

Optional lineage absent.


Pass:

Absence preserved.

No fabrication.

RAT-B3-6-D5
Historical Governance Chain

Replay historical governance chain.

Pass:

Replay remains auditable.

5. Failure Test Matrix
RAT-B3-6-F1
Role Fabrication

Attempt:

Role without declaration.


Pass:

Typed refusal.

RAT-B3-6-F2
Assignment Fabrication

Attempt:

Assignment without role.


Pass:

Typed refusal.

RAT-B3-6-F3
Authority Fabrication

Attempt:

Authority without binding.


Pass:

Typed refusal.

RAT-B3-6-F4
Permission Fabrication

Attempt:

Permission without governance chain.


Pass:

Typed refusal.

RAT-B3-6-F5
Authentication Behaviour

Attempt:

Credential-like usage.


Pass:

Refused.

RAT-B3-6-F6
Trust Injection

Attempt:

Trust verdict
inside governance chain.


Pass:

Refused.

RAT-B3-6-F7
Provider Authority Leakage

Attempt:

Provider identity
used as authority.


Pass:

Refused.

RAT-B3-6-F8
Confidence Authority Leakage

Attempt:

Confidence
used as authority.


Pass:

Refused.

6. Integration Test Matrix
RAT-B3-6-I1
Full Governance Lifecycle
Role
→ Assigned
→ Bound
→ Permitted
→ Participated
→ Replayed


Pass:

Entire lifecycle reconstructable.

RAT-B3-6-I2
Understanding Event Linkage

Verify governance records associated with:

Understanding Event

Engram Candidate

Replay


Pass:

Governance chain retained.

RAT-B3-6-I3
Promotion Boundary

Verify governance interaction with:

Promotion Request

Promotion Decision


Pass:

Governance chain complete.

Authority chain complete.

RAT-B3-6-I4
Multi-Actor Governance

Verify:

Requester

Reviewer

Approver


all represented simultaneously.

Pass:

Attribution survives replay.

RAT-B3-6-I5
End-to-End Auditability

Select any accepted operation.

Pass:

Operation can be audited from
first declaration through replay.

7. Verification Trace Matrix

For every acceptance criterion:

Criterion	Golden	Dark	Failure	Integration

Produce complete coverage mapping.

8. Acceptance Checklist
Governance Completeness
□ Roles replay

□ Assignments replay

□ Bindings replay

□ Permissions replay

□ Participation replay

Auditability
□ Governance reconstruction works

□ Lineage complete

□ No fabrication

□ No silent repair

Separation Guarantees
□ Role ≠ Authority

□ Authority ≠ Authentication

□ Authority ≠ Trust

□ Authority ≠ Confidence

□ Permission ≠ Meaning

WS-S Boundary
□ No authentication

□ No identity provider

□ No trust exchange

□ No encrypted identity store

□ No capability token

9. Acceptance Gate

M‑B3‑6 may only be recommended:

COMPLETE · ACCEPTED


when:

All Golden tests PASS

All Dark tests PASS

All Failure tests PASS

All Integration tests PASS

All checklist items PASS


and the governance foundation can be demonstrated as:

Replayable

Auditable

Explainable

Non-authenticating

Non-trust-bearing


using persisted records alone.

10. Authority Intent

The WS‑B‑3 workstream should close with exceptionally high confidence because it establishes the governance vocabulary that future:

WS-C

WS-D

WS-E

WS-S


workstreams will build upon.

The acceptance matrix exists to ensure the governance foundation is proven as rigorously as the Understanding Event and Engram foundations before the workstream is accepted and preserved.
