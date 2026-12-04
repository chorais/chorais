# AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-01 · ADDENDUM-03
## M-B2-5 Replay Attribution Complete

**Authority:** ECOS Authority
**Parent Workstream:** WS-B-2 Identity & Attribution Realisation
**Milestone:** M-B2-5 Replay Attribution Complete
**Status:** ACTIVE ADDENDUM

---

## 1. Purpose

M-B2-5 exists to prove that attribution survives the complete Understanding chain:

Event
↓
Replay
↓
Candidate
↓
Engram Candidate
↓
Promotion Boundary

without loss, corruption, reassignment or fabrication.

The milestone is intentionally:

Verify
Trace
Prove
Do Not Duplicate

focused.

The objective is provenance continuity rather than new attribution mechanisms.

## 2. Scope

Implement and verify:

- Execution Provenance
- Replay Provenance
- Engram Provenance
- Promotion Provenance

as defined by:

- DG-03
- DG-08
- DG-10

No new identity classes are authorised.

No new attribution classes are authorised.

No new governance surfaces are authorised.

## 3. Provenance Trace Matrix

Produce:

WS-B-2-M5-D1
Provenance Trace Matrix

Required Structure

Artefact · Requested By · Executed By · Reviewed By · Approved By · Provider Identity · Determinism Profile

Mandatory Rows

- PT-1 Understanding Event
- PT-2 Replay Context
- PT-3 Derived Assertion Candidate
- PT-4 Engram Candidate
- PT-5 Promotion Request
- PT-6 Promotion Decision

## 4. Implementation Checklist

### Event Provenance

- Event attribution survives persistence
- Event attribution survives replay
- Event attribution survives reconstruction

### Perspective Provenance

- Driving Perspective preserved
- Perspective Contributors preserved
- Replay retains perspective lineage

### Lens Provenance

- Lens Chain preserved
- Lens Versions preserved
- Lens Ordering preserved
- Flow Type preserved

### Provider Provenance

- Provider Identity preserved
- Provider Identity replayable
- Provider Identity never becomes authority

### Determinism Provenance

- Determinism Profile preserved
- Determinism Profile replayable
- Determinism Profile auditable

### Promotion Provenance

- Promotion requests attributable
- Promotion decisions attributable
- Promotion lineage reconstructable

## 5. Deliverables

- WS-B-2-M5-D1 Provenance Trace Matrix
- WS-B-2-M5-D2 Replay Provenance Audit
- WS-B-2-M5-D3 Perspective Provenance Verification
- WS-B-2-M5-D4 Lens Provenance Verification
- WS-B-2-M5-D5 Promotion Provenance Verification
- WS-B-2-M5-D6 Replay Attribution Verification Report

## 6. Evidence Requirements

ER-P1
Understanding Event attribution survives:

- Persist
- Reload
- ReplayPrepare

ER-P2
Perspective provenance survives:

- Event → Replay

without loss.

ER-P3
Lens provenance survives:

- Event → Replay

without loss.

ER-P4
Provider provenance survives:

- Persist
- Reload
- Replay

without mutation.

ER-P5
Determinism provenance survives:

- Persist
- Reload
- Replay

without mutation.

ER-P6
Promotion lineage reconstructable from persisted records.

## 7. Acceptance Tests

### Golden Path Tests

RAT-B2-5
Event Attribution Replay

Pass:

Event attribution
equals
Replay attribution.

RAT-B2-5A
Perspective Provenance

Pass:

Driving Perspective
Perspective Contributors

replay exactly.

RAT-B2-5B
Lens Provenance

Pass:

Lens Chain
Ordering
Versions
Flow Type

replay exactly.

RAT-B2-5C
Promotion Provenance

Pass:

Promotion request
Promotion decision
Promotion lineage

reconstructable.

RAT-B2-5D
Engram Candidate Provenance

Pass:

Engram lineage complete.
Provider lineage complete.
Confidence lineage complete.

### Dark-Path Tests

RAT-B2-5D-1
Missing Perspective

Pass:

Typed refusal
No provenance fabrication.

RAT-B2-5D-2
Missing Lens Chain

Pass:

Replay fails honestly.

RAT-B2-5D-3
Missing Provider Identity

Pass:

Attribution validation fails.

RAT-B2-5D-4
Missing Determinism Profile

Pass:

Replay preparation refused.

### Failure Tests

RAT-B2-5F-1
Conflicting Attribution

Pass:

Conflict disclosed.
No silent reconciliation.

RAT-B2-5F-2
Corrupt Provenance

Pass:

Replay aborted.
No fabricated value.

RAT-B2-5F-3
Promotion Without Provenance

Pass:

Promotion blocked.

RAT-B2-5F-4
Identity Mismatch

Pass:

Typed refusal.
Replay halted.

## 8. Sign-Off Criteria

### Technical

- All RAT-B2-5-* tests pass
- Replay provenance preserved
- Provenance matrix complete

### Runtime

- Perspective provenance preserved
- Lens provenance preserved
- Provider provenance preserved
- Determinism provenance preserved

### Governance

- Promotion traceable
- No provenance fabrication
- No provenance loss
- No authority leakage

## 9. Authority Acceptance Gate

M-B2-5 may only be marked:

COMPLETE · ACCEPTED

when:

- All deliverables complete
- All evidence gathered
- All Golden tests pass
- All Dark-path tests pass
- All Failure tests pass
- All sign-offs complete

and provenance continuity has been demonstrated across the full:

Event → Replay → Candidate → Engram → Promotion

chain.

## 10. Authority Intent

The Understanding Layer can only be trusted if every interpretation can be traced back to:

- Who requested it
- Who executed it
- Which Perspective drove it
- Which Lens Chain shaped it
- Which Provider generated it
- Which Governance Decision accepted it

M-B2-5 exists to prove that those answers survive persistence, replay and promotion without loss or reconstruction from external state.

The Authority expects this milestone to complete the provenance chain for the Understanding Layer and establish the auditability foundation required by all later behaviour-realisation work.
