# AUTHORITY-ECOS-F-15-WS-B-3-M-B3-1-DISPOSITION-01
# Declared Role Records

Authority: ECOS Authority
 Act ID: AUTHORITY-ECOS-F-15-WS-B-3-M-B3-1-DISPOSITION-01
 Parent Workstream: AUTHORITY-ECOS-F-15-WS-B-3-COMMISSION-01
 Milestone: M-B3-1 Declared Role Records
 Status: DISPOSITION ISSUED

1. Disposition
PASS


The Authority accepts the submitted milestone evidence and determines:

M-B3-1
COMPLETE · ACCEPTED

2. Acceptance Assessment
WS-B3-D1
Declared Role Model

Disposition:

PASS


The Authority accepts implementation of:

FB-GOVERNANCE-ROLE


as a declared governance vocabulary record.

The implementation successfully establishes:

Role

Role Identity

Role Declaration

Role Basis

Role Replayability


without introducing:

Authentication

Authorisation

User Identity

Identity Issuance

Credential Surfaces


into the runtime.

3. Acceptance Criteria
AC-B3-1

Disposition:

SATISFIED


Declared role records are:

Declared

Addressable

Replayable


and persist correctly.

AC-B3-4

Disposition:

SATISFIED


No requester-evaluated ACL model exists.

AC-B3-5

Disposition:

SATISFIED


No role identifiers enter the DM‑9 protected access-path package set.

AC-B3-6

Disposition:

SATISFIED


No authentication surface exists.

AC-B3-7

Disposition:

SATISFIED


No user store exists.

AC-B3-8

Disposition:

SATISFIED


Roles have no influence over:

Confidence

Interpretation

Visibility

Meaning


surfaces.

AC-B3-9

Disposition:

SATISFIED


Authority and attribution remain separable.

AC-B3-10

Disposition:

SATISFIED


Declared role records survive persistence and replay.

4. Strong Acceptance Caveats

The Authority specifically records the following caveats as binding.

C-B3-1
Roles Are Not Credentials

A governance role record:

Is not authentication.

Is not a credential.

Is not a capability token.

Is not a grant.


Future implementations that treat role records as credentials violate:

WS-B-3 Scope

WS-S Boundary

DG-08


and require new Authority review.

C-B3-2
Roles Never Decide Meaning

Roles may govern:

Operations

Review

Approval

Governance Actions


They may never govern:

Confidence

Interpretation

Truth

Meaning

Visibility


This is now a hard workstream boundary.

C-B3-3
Roles May Be Attributed, Never Authenticated

The runtime may answer:

Who held this role?


The runtime may not answer:

Did this principal authenticate?


Authentication remains outside WS‑B‑3 scope and inside the future WS‑S estate.

C-B3-4
No Issuance Authority

Role declarations do not introduce:

Identity Issuance

Identity Verification

Identity Ownership Expansion


Any future provider may only:

Attest

Never Mint


identity.

5. Workstream Position

The Authority records:

M-B3-1
COMPLETE · ACCEPTED


within:

WS-B-3
Roles & Permissions Foundation Realisation.

6. Authority Observation

The most important outcome of M‑B3‑1 is not the creation of role records.

It is the formal separation of:

Role

Identity

Authentication

Authority


into independent concerns.

This separation is architecturally valuable because it allows:

WS-B-3


to proceed today while:

WS-S
Security, Identity & Trust


remains future-pluggable.

7. Authorisation

The Authority authorises progression to:

M-B3-2
Role Assignment Records


which will establish:

Attributed Governance Facts


rather than:

Declared Governance Vocabulary.

8. Preservation Alignment

This disposition shall be included in the future:

WS-B-3 Preservation Package


together with:

M-B3-1

Role Model

Verification Estate

Replay Evidence


and associated propagation records.

The Authority therefore determines:

M-B3-1
Declared Role Records

COMPLETE · ACCEPTED.
