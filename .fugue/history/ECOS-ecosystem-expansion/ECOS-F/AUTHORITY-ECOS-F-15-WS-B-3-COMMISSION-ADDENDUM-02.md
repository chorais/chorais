# AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01 · ADDENDUM-02
# M-B3-2 Role Assignment Records

Authority: ECOS Authority
 Parent Workstream: WS-B-3 Roles & Permissions Foundation Realisation
 Status: ACTIVE ADDENDUM

1. Purpose

M‑B3‑2 exists to transform:

Declared Governance Roles


into:

Attributed Governance Facts.


The milestone establishes:

Who holds a role

Who assigned it

Why it was assigned

When it was assigned


through replayable governance records.

2. Scope

Implement:

Role Assignment Records

Assignment Attribution

Assignment Replay

Assignment Lineage


This milestone does not implement:

Permission Evaluation

Authentication

Identity Providers

Delegation

Capability Grants


which remain out of scope.

3. Foundational Principles
BP-2

Role assignment is:

A Governance Fact.

BP-2A

Role assignment must be:

Attributed

Replayable

Auditable

BP-2B

Role assignment must answer:

Who assigned this?

Who received this?

Why was it assigned?

On what basis?


through persisted state alone.

4. Deliverables
M-B3-2-D1

Role Assignment Contract

M-B3-2-D2

Assignment Attribution Model

M-B3-2-D3

Assignment Persistence

M-B3-2-D4

Assignment Replay

M-B3-2-D5

Assignment Lineage Matrix

M-B3-2-D6

Role Assignment Audit Report

5. Acceptance Criteria
AC-B3-2-1

Assignments are attributable.

AC-B3-2-2

Assignments are replayable.

AC-B3-2-3

Assignments are auditable.

AC-B3-2-4

Assignments preserve identity consistency.

AC-B3-2-5

Assignments preserve role consistency.

AC-B3-2-6

Assignments never create authority automatically.

AC-B3-2-7

Assignments never authenticate users.

AC-B3-2-8

Assignments never issue identities.

AC-B3-2-9

Assignment lineage survives replay.

AC-B3-2-10

No requester-evaluated access path is introduced.

6. Golden Tests

Verify:

Role Declared

Role Assigned

Role Persisted

Role Replayed


with full attribution.

7. Dark Tests

Verify:

Role Missing

Role Retired

Duplicate Assignment

Unknown Role


behaviour remains explicit and attributable.

8. Failure Tests

Verify:

Authority Leakage

Identity Issuance

Authentication Behaviour

Role Fabrication


are all refused.

9. Authority Intent

M‑B3‑1 answered:

What roles exist?


M‑B3‑2 answers:

Who currently holds them?


The milestone succeeds when role assignment becomes a replayable governance fact without introducing authentication, identity issuance or authority side-effects.
