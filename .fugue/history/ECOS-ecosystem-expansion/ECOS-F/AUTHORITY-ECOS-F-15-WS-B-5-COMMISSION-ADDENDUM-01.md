# AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-ADDENDUM-01
# M-B5-2 Derived Assertion Representation Complete

Authority: ECOS Authority
Parent Workstream: WS-B-5 Engram Contract Completion
Status: ACTIVE ADDENDUM

## Purpose

M‑B5‑2 exists to realise the DG‑04 determination within the Engram contract and runtime representation layer.

The milestone shall ensure that:

Proposal

Candidate

Promotion Lineage


are representable, replayable and attributable without introducing new record classes.

## Scope

Implement:

Derived Assertion Candidate Representation

Candidate Lineage

Promotion Traceability

Engram Integration


while preserving:

Proposal ≠ Candidate ≠ Assertion


and:

No New Record Class


constraints.

## Mandatory Deliverables

WS-B-5-M2-D1

Derived Assertion Candidate Model

WS-B-5-M2-D2

Candidate Persistence Model

WS-B-5-M2-D3

Candidate Lineage Model

WS-B-5-M2-D4

Promotion Linkage Model

WS-B-5-M2-D5

Replay Representation Verification

WS-B-5-M2-D6

Derived Assertion Audit Report

## Implementation Checklist

Candidate Representation

□ Candidate represented

□ Candidate attributable

□ Candidate replayable

□ Candidate addressable-by-containment

Lineage

□ Understanding Event lineage

□ Engram lineage

□ Evidence lineage

□ Confidence lineage

Promotion

□ Promotion request link

□ Promotion decision link

□ Assertion link

□ Governance lineage

Replay

□ Candidate replayable

□ Candidate lineage replayable

□ Promotion trace replayable

## Provenance Requirements

Every candidate shall answer:

What produced me?

What evidence supported me?

Which Event generated me?

Which Engram contains me?

What confidence accompanied me?


without external reconstruction.

## Acceptance Tests

RAT-B5-2-1

Candidate Lineage Complete.

RAT-B5-2-2

Candidate Attributable.

RAT-B5-2-3

Event → Candidate Trace Complete.

RAT-B5-2-4

Candidate → Engram Trace Complete.

RAT-B5-2-5

Candidate → Promotion Trace Complete.

RAT-B5-2-6

Replay preserves candidate structure.

RAT-B5-2-7

Candidate never becomes Assertion without governance.

RAT-B5-2-8

No identity-class expansion introduced.

## Dark-Path Tests

RAT-B5-2D-1

Missing Event Lineage.

Pass:

Typed refusal.

RAT-B5-2D-2

Missing Confidence Lineage.

Pass:

Disclosed and recoverable.

RAT-B5-2D-3

Broken Promotion Linkage.

Pass:

Replay incomplete.

## Failure Tests

RAT-B5-2F-1

Candidate Fabrication Attempt.

Pass:

Refused.

RAT-B5-2F-2

Promotion Without Candidate.

Pass:

Refused.

RAT-B5-2F-3

Assertion Without Governance.

Pass:

Refused.

## Acceptance Criteria

Technical

□ Candidate model implemented

□ Replay fidelity preserved

□ No register drift

□ No identity-class drift

Runtime

□ DG-04 honoured

□ DG-10 honoured

□ Lineage complete

Governance

□ Promotion traceable

□ Governance mandatory

□ No authority leakage

## Authority Acceptance Gate

M-B5-2 may only be marked:

COMPLETE · ACCEPTED


when:

All deliverables complete

All tests pass

Lineage complete

Promotion linkage complete


and candidate representation can be replayed and audited without external state.

## Authority Intent

The milestone exists to ensure that Derived Assertions are not merely generated.

They must be:

Represented

Traceable

Replayable

Governable


before the programme can claim that Understanding outputs are truly part of the Understanding Record.
