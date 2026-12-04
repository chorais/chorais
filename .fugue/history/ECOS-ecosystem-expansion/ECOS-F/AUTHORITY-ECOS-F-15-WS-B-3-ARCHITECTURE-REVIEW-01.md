# AUTHORITY-ECOS-F-15-WS-B-3-ARCHITECTURE-REVIEW-01
# Identity, Authentication, Authorisation and Trust Architecture Review

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-15-WS-B-3-ARCHITECTURE-REVIEW-01
Tranche: ECOS-F:15 Understanding Realisation
Status: COMMISSIONED
Classification: Architecture Review and Scope Determination

## 1. Purpose

The Authority determines that:

WS-B-3
Roles & Permissions


can no longer be treated as an isolated implementation workstream.

Completion of:

DG-08
Identity & Attribution

DG-10
Understanding Runtime

WS-B-2
Identity & Attribution Realisation


has exposed wider architectural concerns:

Identity Providers

Authentication

Authorisation

Delegation

Trust Relationships

Service Identity

System Identity

Encryption Boundaries


The purpose of this review is to determine:

What belongs in WS-B-3?

What belongs in later workstreams?

What foundational capability
must exist now to avoid
future retrofitting?

## 2. Scope

Review:

DG-08

WS-B-2

DG-10

Foundation Validation

Current Chorais integration model

Current Lattice runtime model


and produce a recommended architecture.

## 3. Core Questions

AR-1
Identity Provider Model

Determine:

Where do identities originate?


Evaluate:

Local User Store

Chorais User Store

External Provider

Federated Providers

Pluggable Provider Architecture

AR-2
Authentication Model

Determine:

How does an identity
prove itself?


Evaluate:

Password

Token

API Key

Certificate

Mutual TLS

Provider-Supplied Identity

Future Mechanisms

AR-3
Delegation Model

Determine:

How does:

User
→ Chorais
→ Lattice


work?

Questions:

Requester

Executor

Acting-As

Acting-Through

Chain-of-Custody

AR-4
System Identity

Determine:

How does one system
authenticate to another?


Evaluate:

API Keys

Mutual TLS

Trust Exchange

Capability Tokens

Delegated Identity

AR-5
Authorisation Model

Determine:

What is permissioned?


Evaluate:

Operations

Resources

Perspectives

Engrams

Understanding Events

Administrative Actions

AR-6
Role Model

Determine:

What is a Role?


Evaluate:

Static Roles

Dynamic Roles

Capability-Based Models

Role Composition

AR-7
Trust Model

Determine:

What establishes trust?


between:

Users

Systems

Providers

Lattices

AR-8
Encryption Boundaries

Determine:

What must be encrypted?


for:

Identity

Authentication Material

Provider Credentials

Delegation Tokens

Runtime Metadata

Stored Records

## 4. Critical Architectural Question

The Authority requires explicit evaluation of:

Can Roles and Permissions
be implemented now
as a stable foundation,

while authentication,
user providers,
system providers
and trust models

remain pluggable and deferred?


This is the central review question.

## 5. Deliverables

AR-D1

Identity Architecture Review

AR-D2

Authentication Architecture Review

AR-D3

Delegation Model Review

AR-D4

Service Identity Review

AR-D5

Roles & Permissions Foundation Review

AR-D6

Trust & Encryption Review

AR-D7

Future Workstream Boundary Matrix

AR-D8

Recommended WS-B-3 Scope

AR-D9

Recommended Architecture Roadmap

## 6. Required Outcomes

For each topic identify:

Foundation

Deferred

Optional

Future Concern


classification.

## 7. Decision Matrix

The review shall explicitly answer:

Could WS-B-3 be:
A
Full original implementation

B
Reduced implementation

C
Foundation-only implementation

D
Merged into later workstreams


?


with evidence.

## 8. Acceptance Criteria

The review succeeds when it can answer:

What should WS-B-3 implement now?

What should remain pluggable?

What should be deferred?

How do we avoid future retrofitting?


without ambiguity.

## 9. Authority Intent

The Authority does not want:

A user system.

An authentication system.

A security framework.


designed prematurely.

The Authority wants to know whether:

Roles

Permissions

Authorisation Boundaries


can be built as a stable foundation now while:

Identity Providers

Authentication Providers

Delegation Schemes

Trust Models

Encryption Strategies


remain replaceable and evolvable.

The desired outcome is architectural clarity before commissioning WS‑B‑3 implementation.
