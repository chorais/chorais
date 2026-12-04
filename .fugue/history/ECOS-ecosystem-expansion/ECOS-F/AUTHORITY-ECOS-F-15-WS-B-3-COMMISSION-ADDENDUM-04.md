# AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01
# ADDENDUM-04
# M-B3-4 Operation Permissions

Authority: ECOS Authority
 Parent Workstream: WS-B-3 Roles & Permissions Foundation Realisation
 Status: ACTIVE ADDENDUM

1. Purpose

M-B3-4 exists to realise the final foundational element of the WS-B-3 Option-C model:

Role
    ↓
Role Assignment
    ↓
Authority Binding
    ↓
Operation Permission


The milestone shall establish:

What governance operations
a role may participate in.


It shall not establish:

Authentication

Trust

Identity Providers

User Stores

Delegation

Capability Grants


which remain WS-S concerns.

2. Scope

Implement:

Operation Permission Model

Operation Permission Records

Role → Permission Binding

Permission Replay

Permission Auditability


using the already realised:

Role Records

Role Assignments

Authority Bindings


estate.

3. Core Constraint

The Authority re-adopts the original architecture-review conclusion:

Permissions attach to operations.

Permissions never attach
to meaning.


This is now a hard implementation rule.

Permissible examples:

Review

Approve

Promote

Reject

Assign Role

Retire Role

Escalate


Impermissible examples:

Interpret

Classify Truth

Alter Confidence

Change Meaning

Change Visibility

4. Permission Model

A permission answers:

May this assigned role
participate in this governance operation?


Nothing more.

Permissions are:

Declared

Attributed

Replayable

Auditable


and never:

Credential-Based

Session-Based

Authentication-Based

5. Deliverables

WS-B-3-M4-D1

Operation Permission Catalogue

WS-B-3-M4-D2

Role → Permission Matrix

WS-B-3-M4-D3

Permission Evaluation Rules

WS-B-3-M4-D4

Permission Replay Model

WS-B-3-M4-D5

Permission Audit Report

WS-B-3-M4-D6

Permission Verification Report

6. Operation Categories

The implementation shall classify permissions against:

Governance Operations
Review

Approve

Promote

Reject

Escalate

Retire

Administration Operations
Create Role

Assign Role

Revoke Role

Retire Role

Runtime Operations
Replay

Re-Evaluate

Candidate Creation

Engram Construction

Understanding Generation


where appropriate.

7. Explicit Non-Goals

The milestone shall not create:

ACLs

Capability Tokens

Authentication Checks

Passwords

User Directories

API Keys

OAuth

OpenID

Trust Scores

8. Acceptance Criteria

AC-B3-4-1

Permissions are replayable.

AC-B3-4-2

Permissions are attributable.

AC-B3-4-3

Permissions are auditable.

AC-B3-4-4

Permissions remain operation-scoped.

AC-B3-4-5

Permissions never influence meaning.

AC-B3-4-6

Permissions never influence confidence.

AC-B3-4-7

Permissions never influence interpretation.

AC-B3-4-8

Permissions remain separate from authentication.

AC-B3-4-9

Permissions remain separate from trust.

AC-B3-4-10

No requester-evaluated access path exists.

9. Golden Acceptance Tests

RAT-B3-4-1

Role with permission may participate in operation.

RAT-B3-4-2

Replay reproduces permission assignment.

RAT-B3-4-3

Audit reconstructs permission lineage.

RAT-B3-4-4

Authority binding and permission remain consistent.

RAT-B3-4-5

Operation trace reconstructable.

10. Dark-Path Tests

RAT-B3-4D-1

Role exists but no permission.

Pass:

Participation refused.

RAT-B3-4D-2

Permission exists but role assignment absent.

Pass:

Participation refused.

RAT-B3-4D-3

Historic permission replay.

Pass:

Permission state reproduced.

11. Failure Tests

RAT-B3-4F-1

Permission attempts to influence confidence.

Pass:

Refused.

RAT-B3-4F-2

Permission attempts to influence interpretation.

Pass:

Refused.

RAT-B3-4F-3

Permission attempts to authenticate.

Pass:

Refused.

RAT-B3-4F-4

Capability-token behaviour emerges.

Pass:

Refused.

RAT-B3-4F-5

Permission grants authority directly.

Pass:

Refused.


Authority remains governance-evaluated.

12. Verification Checklist

Governance
□ Role bindings replay

□ Permission bindings replay

□ Audit chain complete

□ No authority fabrication

Runtime
□ Permissions operation-scoped

□ Meaning untouched

□ Confidence untouched

□ Interpretation untouched

Architecture
□ WS-S boundary preserved

□ No authentication introduced

□ No trust mechanism introduced

□ No identity-provider dependency introduced

13. Authority Intent

M-B3-1 answered:

What roles exist?


M-B3-2 answered:

Who holds them?


M-B3-3 answered:

Which governance actions
may they participate in?


M-B3-4 answers:

How is participation
recorded and constrained?


The milestone succeeds when permissioning becomes:

Declared

Attributed

Replayable

Auditable


without becoming authentication, trust, capability grants or governance authority itself.

The outcome should complete the operation-level permission foundation required before final WS-B-3 acceptance.
