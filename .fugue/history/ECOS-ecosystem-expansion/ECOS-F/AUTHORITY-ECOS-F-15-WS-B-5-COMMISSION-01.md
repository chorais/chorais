# AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-01
# Engram Contract Completion

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-15-WS-B-5-COMMISSION-01
Parent Tranche: ECOS-F:15 Understanding Realisation
Workstream: WS-B-5
Status: COMMISSIONED
Classification: Foundation Contract Completion Workstream

## 1. Purpose

WS-B-5 exists to complete the Engram contract and align the realised implementation with the accepted Understanding architecture.

The Authority determines that the Engram is no longer a conceptual artefact.

It is now a:

Persisted

Addressable

Attributed

Replayable

Governed

runtime artefact.

This workstream exists to ensure that the Engram contract completely supports:

Understanding Events

Derived Assertion Candidates

Lens Chains

Evidence References

Understanding Confidence

Replay

Promotion Provenance

without ambiguity.

## 2. Dependency Gates

DG-03
Understanding Event

Status:

CLOSED

Binding outputs:

DP-UE-A through DP-UE-G

DG-04
Derived Assertions

Status:

CLOSED

Binding outputs:

DP-DA-A through DP-DA-H

DG-08
Identity & Attribution

Status:

CLOSED

Binding outputs:

DP-ID-A through DP-ID-H

DG-10
Understanding Runtime

Status:

CLOSED

Binding outputs:

RS-1 through RS-16

DP-R1 through DP-R10

## 3. Workstream Objective

Resolve the final contract-level gap between:

Understanding Runtime

and

Engram Representation.

The intended outcome is:

Every Engram can fully represent:

How understanding occurred,

What was proposed,

What was accepted,

What evidence existed,

What visibility applied,

What confidence existed.

## 4. Mandatory Deliverables

WS-B-5-D1
Lens Reference Contract Completion

Determine and implement:

Lens Chain References

Lens Versions

Lens Ordering

Composition Modes

Flow Types

inside the Engram contract.

WS-B-5-D2
Evidence Reference Contract Completion

Implement:

Evidence References

Supporting Artefacts

Input Provenance

Source Lineage

requirements.

WS-B-5-D3
Derived Assertion Candidate Representation

Implement the DG-04 model.

Support:

Proposal

Candidate

Promotion Lineage

without introducing new record classes.

WS-B-5-D4
Understanding Confidence Completion

Implement:

Understanding Confidence

Event Copy
(authoritative)

Engram Copy
(consumptive)

support.

WS-B-5-D5
Engram Provenance Completion

Implement:

Event Lineage

Perspective Lineage

Lens Lineage

Provider Lineage

Governance Lineage

requirements.

WS-B-5-D6
Contract Fidelity Review

Produce:

Engram Contract Completion Report

and identify any remaining contract gaps.

## 5. F-MB25-A Review

This workstream owns review of:

F-MB25-A

Question

Should:

Provenance Defaults

fa-perspective-000

fa-assertion-000

remain lawful placeholder behaviour?

or

should provenance become:

Refuse-And-Require

only?

Required Output
WS-B-5-FMB25A-Review

with explicit recommendation.

No silent behavioural change is authorised.

## 6. Implementation Checklist

Event Lineage
□ Understanding Event Reference

□ Event Identity

□ Event Replay Linkage

Perspective Lineage
□ Driving Perspective

□ Perspective Contributors

□ Perspective Versions

Lens Lineage
□ Lens References

□ Lens Versions

□ Lens Ordering

□ Flow Types

□ Composition Modes

Derived Assertion Lineage
□ Candidate Representation

□ Promotion Trace

□ Assertion Linkage

Confidence
□ Event Confidence

□ Engram Confidence

□ Confidence Replay

□ Confidence Attribution

Provenance
□ Provider Provenance

□ Determinism Provenance

□ Governance Provenance

□ Promotion Provenance

## 7. Acceptance Tests

RAT-B5-1

Event lineage recoverable.

RAT-B5-2

Perspective lineage recoverable.

RAT-B5-3

Lens lineage recoverable.

RAT-B5-4

Derived Assertion candidate recoverable.

RAT-B5-5

Promotion lineage reconstructable.

RAT-B5-6

Understanding Confidence replayable.

RAT-B5-7

Provider provenance replayable.

RAT-B5-8

Governance provenance replayable.

RAT-B5-9

No contract-information loss during:

Persist

Reload

Replay

RAT-B5-10

Engram fully reconstructs:

Why

How

What Happened

from persisted contract data.

## 8. Dark-Path Tests

RAT-B5-D1

Missing Event Lineage

Pass:

Typed refusal.

RAT-B5-D2

Missing Perspective Lineage

Pass:

Refusal or disclosed absence.

RAT-B5-D3

Missing Lens Provenance

Pass:

Replay incomplete.

RAT-B5-D4

Broken Promotion Chain

Pass:

Audit failure.

## 9. Failure Tests

RAT-B5-F1

Lineage corruption.

Pass:

Replay refuses.

RAT-B5-F2

Provider provenance corruption.

Pass:

Audit failure.

RAT-B5-F3

Confidence mismatch.

Pass:

Detected and surfaced.

RAT-B5-F4

F-MB25-A provenance-default violation.

Pass:

Behaviour explicit.

Never silent.

## 10. Milestones

M-B5-1

Lens & Evidence References Complete

M-B5-2

Derived Assertion Representation Complete

M-B5-3

Understanding Confidence Completion

M-B5-4

Engram Provenance Completion

M-B5-5

F-MB25-A Determination

M-B5-6

Contract Fidelity Review

M-B5-7

Engram Contract Acceptance

## 11. Acceptance Criteria

Technical
□ All RAT-B5-* tests pass

□ Replay fidelity preserved

□ Contract fidelity preserved

□ No register drift introduced

Runtime
□ DG-03 honoured

□ DG-04 honoured

□ DG-08 honoured

□ DG-10 honoured

Governance
□ Promotion traceable

□ Provenance complete

□ No authority leakage

## 12. Authority Acceptance Gate

WS-B-5 may only be marked:

COMPLETE · ACCEPTED

when:

All milestones completed

All acceptance tests pass

F-MB25-A dispositioned

Contract review completed

No unresolved Engram contract gaps remain

## 13. Authority Intent

The Understanding Runtime now exists.

The Understanding Event now exists.

The remaining question is:

Can an Engram completely explain
how understanding occurred?

WS-B-5 exists to ensure the answer becomes:

Yes.

through a complete, replayable, attributable and auditable contract representation of understanding.
