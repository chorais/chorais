# AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01
# ADDENDUM-05
# M-B3-5 Replay & Audit Verification

Authority: ECOS Authority
 Parent Workstream: WS-B-3 Roles & Permissions Foundation Realisation
 Status: ACTIVE ADDENDUM

1. Purpose

M‑B3‑5 is the final technical verification milestone of WS‑B‑3.

The purpose is not to introduce new capability.

The purpose is to prove that the complete:

Role

Assignment

Authority Binding

Operation Permission


estate is:

Replayable

Auditable

Attributable

Deterministic

Governable


using persisted records alone.

2. Scope

Review and verify:

M-B3-1
Declared Role Records

M-B3-2
Role Assignment Records

M-B3-3
Authority Bindings

M-B3-4
Operation Permissions


collectively.

This milestone introduces:

No New Contract

No New Runtime Behaviour

No New Governance Mechanism

3. Core Questions

B35-Q1
Can role lineage be replayed?

B35-Q2
Can assignment lineage be replayed?

B35-Q3
Can authority lineage be replayed?

B35-Q4
Can permission lineage be replayed?

B35-Q5
Can governance participation decisions
be reconstructed from persisted records
alone?

B35-Q6
Can the entire governance chain
be audited without external state?

4. Mandatory Deliverables

WS-B-3-M5-D1

Role Replay Verification Report

WS-B-3-M5-D2

Role Assignment Replay Verification Report

WS-B-3-M5-D3

Authority Binding Replay Verification Report

WS-B-3-M5-D4

Permission Replay Verification Report

WS-B-3-M5-D5

Governance Chain Audit Matrix

WS-B-3-M5-D6

WS-B-3 Replay & Audit Report

5. Governance Trace Matrix

Produce:

Role
    ↓
Assignment
    ↓
Authority Binding
    ↓
Operation Permission
    ↓
Participation Decision


for every replay example.

Each hop must identify:

Identity

Attribution

Timestamp

Lineage

Source Determination


where available.

6. Mandatory Acceptance Tests

RAT-B3-5-1

Role replay.

RAT-B3-5-2

Assignment replay.

RAT-B3-5-3

Authority Binding replay.

RAT-B3-5-4

Operation Permission replay.

RAT-B3-5-5

Participation Decision replay.

RAT-B3-5-6

Governance chain replay.

RAT-B3-5-7

Cross-provider replay equivalence.

RAT-B3-5-8

Governance lineage reconstruction.

7. Dark-Path Tests

RAT-B3-5D-1

Retired Role replay.

RAT-B3-5D-2

Retired Assignment replay.

RAT-B3-5D-3

Refused Participation replay.

RAT-B3-5D-4

Missing Governance Link replay.

8. Failure Tests

RAT-B3-5F-1

Lineage corruption.

Pass:

Replay refuses.

RAT-B3-5F-2

Authority fabrication.

Pass:

Detected.

RAT-B3-5F-3

Permission mutation.

Pass:

Detected.

RAT-B3-5F-4

Role assignment mutation.

Pass:

Detected.

RAT-B3-5F-5

Authentication semantics appear.

Pass:

Refused.

9. Acceptance Criteria

AC-B3-5-1

Role replay complete.

AC-B3-5-2

Assignment replay complete.

AC-B3-5-3

Authority replay complete.

AC-B3-5-4

Permission replay complete.

AC-B3-5-5

Participation decisions replayable.

AC-B3-5-6

Governance chain auditable.

AC-B3-5-7

No lineage gaps.

AC-B3-5-8

No authority fabrication.

AC-B3-5-9

No requester-evaluated access path.

AC-B3-5-10

WS-S boundary remains intact.

10. Role & Permission Reference Catalogue

The Authority directs production of:

WS-B-3-M5-D7
Role & Permission Reference Catalogue


This is mandatory input to future workstreams.

Required Section A
Governance Roles

For every realised role provide:

Role	Purpose	Governing Determination	Typical Use

Examples:

Knowledge Curator

Reviewer

Approver

Collection Owner

Governance Officer

Administrator


plus any additional realised roles.

Required Section B
Operation Permissions

For every permission provide:

Permission	Operation	Description	Governance Impact

Include every operation in the realised catalogue.

Required Section C
Role → Permission Matrix

For every role provide:

Granted Permissions

Denied Permissions

Conditional Permissions


if applicable.

Required Section D
New Role Creation Guide

This section is specifically required for future extensibility.

The report shall answer:

How is a new role defined?

How is a role assigned?

How is a role bound to authority?

How are permissions attached?

What must be replayable?

What must be auditable?


The objective is that future programme work can introduce new governance roles without modifying foundational contracts.

11. Acceptance Gate

M‑B3‑5 may only be marked:

COMPLETE · ACCEPTED


when:

All deliverables complete

All RAT-B3-5-* tests pass

All Dark tests pass

All Failure tests pass

Role & Permission Reference Catalogue complete

Role Creation Guide complete


and:

The governance chain
is fully replayable and auditable.

12. Authority Intent

WS‑B‑3 is creating the governance foundation of the Understanding Layer.

The Authority expects that when M‑B3‑5 completes, the programme can answer:

What roles exist?

Who holds them?

What may they do?

Why may they do it?

How can their actions be audited?


and can define future governance roles without revisiting foundational architecture.

The resulting catalogue should become the canonical reference for all later WS‑C, WS‑D, WS‑E and WS‑S work.
