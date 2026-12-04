# AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01
# ADDENDUM-03
# M-B3-3 Authority Bindings

Authority: ECOS Authority
 Parent Workstream: WS-B-3 Roles & Permissions Foundation Realisation
 Status: ACTIVE ADDENDUM

1. Purpose

M‑B3‑3 exists to bind:

Declared Governance Roles


and:

Attributed Role Assignment Records


to governing operational authority.

This milestone answers:

What may a role do?


without answering:

Who authenticated?

Who logged in?

How was identity verified?


Those remain WS‑S concerns and are explicitly out of scope.

2. Scope

Implement:

Authority Bindings

Governance Operation Bindings

Role Standing Evaluation

Replayable Authority Decisions


This milestone does not implement:

Authentication

Authorisation Tokens

User Stores

Credentials

Session Management

Delegation

Capability Grants

3. Core Principle

The Authority adopts:

Authority
=
Governance Constraint


not

Credential Possession


The implementation shall continue the established pattern:

Provider
≠ Authority

Confidence
≠ Authority

Identity
≠ Authority

Role
≠ Authority


Authority exists only after:

Governance Evaluation.

4. Authority Binding Model

A binding answers:

Which role
may perform which operation?


and nothing more.

It shall not answer:

Who may see information?

Who is authenticated?

Who is trusted?

Who owns identity?

5. Deliverables
WS-B-3-M3-D1

Governance Operation Catalogue

WS-B-3-M3-D2

Role Authority Binding Matrix

WS-B-3-M3-D3

Authority Evaluation Rules

WS-B-3-M3-D4

Replayable Authority Decision Model

WS-B-3-M3-D5

Authority Audit Report

WS-B-3-M3-D6

Authority Binding Verification Report

6. Operation Categories

The review shall explicitly classify:

Governance Operations
Review

Approve

Promote

Reject

Retire

Escalate

Runtime Operations
Create Event

Create Candidate

Create Engram Candidate

Replay

Re-Evaluate

Administrative Operations
Role Assignment

Role Revocation

Role Retirement

7. Explicit Non-Goals

The milestone shall not create:

Permission Grants

Access Tokens

Capability Tokens

ACL Models

Requester-Evaluated Access

Authentication Decisions

8. Acceptance Criteria
AC-B3-3-1

Authority bindings replay correctly.

AC-B3-3-2

Authority bindings are attributable.

AC-B3-3-3

Authority bindings are auditable.

AC-B3-3-4

Role assignment remains distinct from authority.

AC-B3-3-5

Authority remains distinct from authentication.

AC-B3-3-6

Authority remains distinct from trust.

AC-B3-3-7

Provider identity never becomes authority.

AC-B3-3-8

Confidence never becomes authority.

AC-B3-3-9

Authority decisions are reconstructable from persisted records.

AC-B3-3-10

No requester-evaluated access path is introduced.

9. Golden Acceptance Tests
RAT-B3-3-1

Valid Governance Operation

RAT-B3-3-2

Valid Review Decision

RAT-B3-3-3

Valid Promotion Decision

RAT-B3-3-4

Authority Replay

RAT-B3-3-5

Audit Reconstruction

10. Dark-Path Tests
RAT-B3-3D-1

Role Exists, No Binding

Pass:

Operation refused.

RAT-B3-3D-2

Binding Exists, Assignment Missing

Pass:

Operation refused.

RAT-B3-3D-3

Historic Authority Replay

Pass:

Decision replayed.

11. Failure Tests
RAT-B3-3F-1

Provider Authority Leakage

Pass:

Refused.

RAT-B3-3F-2

Confidence Authority Leakage

Pass:

Refused.

RAT-B3-3F-3

Authentication Leakage

Pass:

Refused.

RAT-B3-3F-4

Capability-Grant Behaviour

Pass:

Not implemented.

12. Verification Checklist
Governance
□ Role bindings exist

□ Bindings attributed

□ Bindings replayable

□ Bindings auditable

Runtime
□ Provider never decides

□ Confidence never decides

□ Identity never decides

□ Role assignment never decides

Authority
□ Governance decides

□ Authority traceable

□ Authority replayable

13. Authority Intent

M‑B3‑1 answered:

What roles exist?


M‑B3‑2 answered:

Who holds them?


M‑B3‑3 answers:

Which governance actions
may those roles participate in?


The milestone succeeds when governance authority becomes:

Declared

Attributed

Replayable

Auditable


without allowing roles, authentication, trust, confidence or provider identity to collapse into one another.

This preserves the core architecture-review conclusion that:

Roles & Permissions


may be realised now,

while:

Authentication

Identity Providers

Delegation

Trust

Encryption


remain deferred to the future WS‑S programme.
