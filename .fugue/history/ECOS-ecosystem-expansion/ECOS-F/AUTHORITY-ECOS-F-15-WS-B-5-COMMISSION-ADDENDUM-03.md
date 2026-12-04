# AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-03
# M-B5-4 Engram Provenance Completion

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-03
Parent Workstream: WS-B-5 Engram Contract Completion
Parent Act: AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-01
Milestone: M-B5-4
Status: ACTIVE ADDENDUM

## 1. Purpose

M-B5-4 exists to complete Engram provenance within the Engram contract.

The milestone shall ensure that an Engram can explain:

Why it exists

How it was produced

What evidence contributed

Which interpretation path existed

What governance occurred

without consulting external state.

This addendum is issued before implementation begins.

## 2. Milestone Scope

Implement and verify:

Event Lineage

Perspective Lineage

Lens Lineage

Provider Lineage

Promotion Provenance

Signal Provenance Carriage

Confidence Lineage

The milestone is intentionally:

Verify

Trace

Prove

Do Not Duplicate

focused. Existing, already-governed carriage from M-B5-1, M-B5-2, M-B5-3 and WS-B-2 shall be verified against the mandatory chain, not re-implemented.

This milestone does not:

Execute promotion

Interpret replay

Surface conflicts

Introduce new record classes

Introduce new attribution classes

Introduce new governance surfaces

Promotion execution remains WS-E scope. Replay interpretation and conflict surfacing remain WS-D scope.

## 3. Milestone Deliverables

M4-D1
Engram Provenance Contract

M4-D2
Perspective Lineage Verification

M4-D3
Lens Lineage Verification

M4-D4
Provider Lineage Verification

M4-D5
Promotion Provenance Verification

M4-D6
Engram Provenance Matrix

M4-D7
Engram Provenance Audit Report

## 4. Provenance Trace Matrix

Produce:

WS-B-5-M4-D6
Engram Provenance Matrix

Mandatory chain:

Understanding Event
        ↓
Perspective
        ↓
Lens Chain
        ↓
Signals
        ↓
Derived Assertion Candidates
        ↓
Understanding Confidence
        ↓
Engram Candidate
        ↓
Promotion Boundary
        ↓
Replay

Every hop must be reconstructable.

## 5. Core Invariants

PI-E1
No Provenance Fabrication

PI-E2
No Provenance Loss

PI-E3
No Provenance Rewrite

PI-E4
No Promotion Without Provenance

PI-E5
Replay Uses Provenance
Not Reconstruction

PI-E6
Governance Provenance Preserved

## 6. Golden Paths

RAT-B5-4-1
Event → Engram

RAT-B5-4-2
Event → Candidate → Engram

RAT-B5-4-3
Perspective → Event → Engram

RAT-B5-4-4
Lens Chain → Event → Engram

RAT-B5-4-5
Promotion → Engram → Replay

## 7. Dark Paths

RAT-B5-4D-1
Missing Perspective

Pass:

Typed refusal or disclosed absence.

No provenance fabrication.

RAT-B5-4D-2
Missing Lens Lineage

Pass:

Replay incomplete.

No silent repair.

RAT-B5-4D-3
Missing Event Lineage

Pass:

Typed refusal.

RAT-B5-4D-4
Broken Promotion Chain

Pass:

Audit failure.

RAT-B5-4D-5
Missing Signal Provenance

Pass:

Disclosed absence.

No fabrication.

## 8. Failure Paths

RAT-B5-4F-1
Fabricated Provenance

Pass:

Refused or neutralised.

Never silent.

RAT-B5-4F-2
Conflicting Provenance

Pass:

Conflict disclosed.

No silent reconciliation.

RAT-B5-4F-3
Mutated Provenance

Pass:

Mutation refused or detected.

RAT-B5-4F-4
Provider Authority Leakage

Pass:

Refused.

Provider remains provenance only.

RAT-B5-4F-5
Governance Provenance Loss

Pass:

Detected and surfaced.

## 9. Acceptance Question

The Authority requires the workstream to answer explicitly:

Can an Engram explain:

Why it exists?

How it was produced?

What evidence contributed?

Which interpretation path existed?

What governance occurred?

Without consulting
external state?

If the answer is:

Yes

then M-B5-4 passes.

## 10. Authority Acceptance Gate

M-B5-4 may only be marked:

COMPLETE · ACCEPTED

when:

All deliverables complete

The mandatory chain is reconstructable at every hop

All golden paths pass

All dark paths pass

All failure paths pass

All invariants PI-E1 through PI-E6 hold

simultaneously.

## 11. Authority Intent

The Understanding Layer can only be trusted if every Engram can stand alone as an auditable historical record.

M-B5-4 exists to prove that provenance continuity — Event → Perspective → Lens Chain → Signals → Candidates → Confidence → Engram Candidate → Promotion Boundary → Replay — survives persistence, replay and the promotion boundary without loss, rewrite or reconstruction from external state.

The Authority expects this milestone to complete the provenance carriage obligations of the Engram contract and to establish the full provenance chain required by M-B5-6 Contract Fidelity Review.
