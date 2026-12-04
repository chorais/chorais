# AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01
# Roles & Permissions Foundation Realisation

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01
Status: COMMISSIONED
Classification: Foundation Implementation Workstream

## 1. Purpose

WS-B-3 exists to realise:

Declared Governance Roles

Attributed Role Assignment

Governance-Action Authority Binding

Operation-Level Permissions


and nothing more.

This commission adopts:

Option C

Foundation-Only Implementation


from the completed architecture review.

## 2. Scope

Implement:

Role Definitions

Role Records

Role Assignment Records

Role Attribution

Authority Bindings

Governance Operation Permissions

Replayable Role Lineage

## 3. Explicit Non-Goals

WS-B-3 shall not implement:

User Stores

Authentication

Passwords

Tokens

API Keys

Certificates

Mutual TLS

Delegation

Capability Tokens

Encryption

Trust Exchange

Provider Discovery


All such concerns belong to:

WS-S


per the scoping declaration.

## 4. Foundational Principles

BP-1
Roles are declared.


Not issued.

Not authenticated.

Not credential-bearing.

BP-2
Role Assignment
=
Governance Fact.


Assignments must be:

Attributed

Replayable

Auditable

BP-3
Permissions attach to operations.


They shall not attach to:

Meaning

Interpretation

Confidence

Truth

Visibility


This is now a hard workstream boundary.

BP-4
Roles never decide meaning.


Roles may:

Permit

Deny

Review

Approve


but may never:

Interpret

Classify

Promote Truth

Modify Confidence

## 5. Deliverables

WS-B-3-D1

Declared Role Model

WS-B-3-D2

Role Assignment Model

WS-B-3-D3

Authority Binding Model

WS-B-3-D4

Operation Permission Model

WS-B-3-D5

Role Replay Model

WS-B-3-D6

Role Audit Report

## 6. Required Acceptance Criteria

AC-B3-1

Roles are:

Declared

Addressable

Replayable

AC-B3-2

Assignments are:

Attributed

Auditable

Replayable

AC-B3-3

Governance operations consult role standing.

AC-B3-4

No requester-evaluated ACL model is introduced.

AC-B3-5

No role identifier appears inside the DM-9 protected access-path package set.

AC-B3-6

No authentication surface exists.

AC-B3-7

No user store exists.

AC-B3-8

Roles never influence:

Confidence

Interpretation

Visibility

Meaning

AC-B3-9

Authority and attribution remain separable.

AC-B3-10

All role information survives replay.

## 7. Milestone Structure

M-B3-1

Declared Role Records

M-B3-2

Role Assignment Records

M-B3-3

Authority Bindings

M-B3-4

Operation Permissions

M-B3-5

Replay & Audit Verification

M-B3-6

Roles & Permissions Acceptance

## 8. Authority Intent

WS-B-3 exists to create:

Role Vocabulary

Role Attribution

Role Governance


before WS‑C and WS‑D begin generating large volumes of attributed interpretive activity.

It intentionally avoids:

Authentication

Identity Providers

Trust

Encryption


so that those concerns remain future-pluggable through WS‑S.

The Authority determines that completing WS‑B‑3 now minimises future retrofit risk while preserving maximum flexibility for future security architecture.
