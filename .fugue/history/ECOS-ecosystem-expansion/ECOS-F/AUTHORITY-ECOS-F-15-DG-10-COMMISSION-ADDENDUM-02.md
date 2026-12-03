AUTHORITY-ECOS-F-15-DG-10-COMMISSION-01
ADDENDUM-02
Canonical Runtime Sequence Diagrams

Authority: ECOS Authority
 Parent Act: AUTHORITY-ECOS-F-15-DG-10-COMMISSION-01
 Status: ACTIVE ADDENDUM

Purpose

The runtime determination shall produce executable architecture-grade sequence diagrams.

These diagrams must be detailed enough to:

Implement

Review

Replay

Audit


the Understanding Runtime.

Additional Deliverable

Produce:

DG10-D12
Canonical Runtime Sequence Diagrams

Required Diagrams
SD-1
Nominal Understanding Flow
Invocation
→ Understanding Event
→ Perspective
→ Lens Chain
→ IES
→ Provider
→ Result
→ Candidate
→ Engram
→ Governance

SD-2
Derived Assertion Production
Understanding Result
→ Proposal
→ Candidate
→ Governed Promotion
→ Assertion

SD-3
Engram Construction Flow
Understanding Event
→ Provenance
→ Inputs
→ Derived Assertions
→ Confidence
→ Engram

SD-4
Replay Flow
Replay Request
→ Historical Event
→ Runtime Reconstruction
→ Result Comparison
→ Replay Outcome

SD-5
Re-Evaluation Flow
Trigger
→ Candidate
→ Re-Evaluation Event
→ New Understanding
→ New Engram

SD-6
Confidence-Aware Runtime Flow
Input
→ Perspective Confidence
→ Lens Constraints
→ Understanding Confidence
→ Candidate Selection

SD-7
Failure and Escalation Flow
Abort
Escalate
Protected Conflict
Governance Review

Required Properties

Every sequence diagram shall identify:

Actors

Artefacts

Persisted Records

Transient State

Governance Boundaries

Promotion Boundaries


explicitly.

Runtime Invariants

The sequence diagrams shall visually demonstrate:

Understanding may propose.

Governance may decide.

Lattice may persist.


and shall never depict:

Understanding directly promoting knowledge.

Confidence directly authorising change.

Lens execution bypassing visibility.

Runtime bypassing governance.

Authority Intent

DG-10 is intended to become the definitive execution model for the Understanding Layer.

The combination of:

DG10-D11
Runtime Stage Ownership Matrix

+

DG10-D12
Runtime Sequence Diagrams


shall be considered mandatory outputs and shall form part of the authoritative implementation baseline for:

WS-C

WS-D

WS-E

WS-F


once DG-10 is dispositioned.
