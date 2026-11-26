```text
# AUTHORITY DETERMINATION
## AD-ADR-TRUST-01-SUBMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**Wave:** 2

**ADR:** ADR-TRUST-01

**Title:** Registry Trust And Provenance Model Submission Review

**Authority Basis:**
- ADR-TRUST-01-COMMISSION-01
- CAND-0157-registry-trust-and-provenance-model-discovery-package.md
- CAND-0157-registry-trust-and-provenance-model-analysis-package.md
- CAND-0157-registry-trust-and-provenance-model.md
- ADR-0151 Registry Identity Model
- ADR-0152 Registry Addressability Model
- ADR-0153 Registry Resolution Model
- ADR-0154 Resolution Overlay Reconciliation
- ADR-0155 Federation Architecture Model
- ADR-0156 Registry Discovery Model
- TR-1 .. TR-5
- PR-1 .. PR-6
- TR-LAYER-1
- CL-9 .. CL-11
- FR-CAN-1
- AD-ADR-FED-01-SUBMISSION-01
- AD-ADR-DISC-01-SUBMISSION-01

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Purpose

This determination reviews:

```text
ADR-TRUST-01

Registry Trust And
Provenance Model
```

and evaluates whether the ADR
satisfies its commission.

---

# 2. Artefacts Reviewed

The Authority reviewed:

```text
D-TRUST-1

Discovery Package
```

---

```text
D-TRUST-2

Analysis Package
```

---

```text
D-TRUST-3

Candidate ADR
```

---

together with adopted
Registry Architecture doctrine.

---

# 3. General Finding

The Authority determines that
ADR-TRUST-01 successfully
ratifies the Registry Trust
corpus into a single
registry-scoped trust and
provenance model.

---

The Authority further determines
that the candidate:

```text
Does Not Reopen Identity

Does Not Reopen Addressability

Does Not Reopen Resolution

Does Not Reopen Federation

Does Not Reopen Discovery
```

---

and authorises no
implementation.

---

The candidate remains
consistent with:

```text
TR-1 .. TR-5

PR-1 .. PR-6

TR-LAYER-1

CL-9 .. CL-11

FR-CAN-1

ADR-0151 .. ADR-0156
```

---

# 4. Acceptance Criteria Review

---

## AC-TRUST-1

Trust Definition Determined

```text
SATISFIED
```

---

## AC-TRUST-2

Authority-Trust Model Defined

```text
SATISFIED
```

---

## AC-TRUST-3

Use-Trust Model Defined

```text
SATISFIED
```

---

## AC-TRUST-4

Provenance Model Defined

```text
SATISFIED
```

---

## AC-TRUST-5

Provenance-Carriage Model
Defined

```text
SATISFIED
```

---

## AC-TRUST-6

Cross-Domain Trust Model
Defined

```text
SATISFIED
```

---

## AC-TRUST-7

Trust Failure Semantics
Defined

```text
SATISFIED
```

---

## AC-TRUST-8

Equivalent-Trust-Evaluation
Model Defined

```text
SATISFIED
```

---

## AC-TRUST-9

Trust-Surface Model Defined

```text
SATISFIED
```

---

## AC-TRUST-10

Envelope-Format And Transport
Selection Explicitly Deferred

```text
SATISFIED
```

---

## AC-TRUST-11

No Doctrine Reopened

```text
SATISFIED
```

---

# 5. Authority Adoption

The Authority adopts:

```text
O-TRUST-1

Ratification And
Reconciliation ADR
```

as standing architecture.

---

# 6. Trust Definition

The Authority adopts the
candidate determination.

---

```text
Trust

=

Local Evaluation Posture
```

---

Trust determines:

```text
Layer A

Whether An Authority Claim
May Be Accepted
```

---

and:

```text
Layer B

Whether A Capability
May Be Exercised
```

---

Trust is:

```text
Evaluated

Never Propagated
```

---

Trust is not:

```text
Visibility

Resolution

Participation

Authority

Provenance

Topology
```

---

# 7. Authority Trust

The Authority adopts the
candidate determination.

---

Authority Trust remains the
Layer A gate:

```text
May This Authority
Be Accepted?
```

---

Inputs are determined by the
canonical provenance chain.

---

Outputs are:

```text
Authority Accepted

Authority Rejected
```

---

No new Authority Trust
mechanism is established.

---

# 8. Use Trust

The Authority adopts the
candidate determination.

---

Use Trust remains the
Layer B gate:

```text
May This Capability
Be Used?
```

---

Use Trust remains:

```text
Local

Sovereign

Independent
```

---

Federation neither transports
nor harmonises Use Trust.

---

# 9. Provenance Model

The Authority adopts the
candidate determination.

---

The canonical provenance chain
comprises:

```text
PR-1  Authority Origin

PR-2  Authority Domain

PR-3  Lineage

PR-4  Evidence

PR-5  Delegation

PR-6  Integrity Context
```

---

# 10. Provenance Chain Reconciliation

The Authority adopts the
candidate reconciliation.

---

The canonical architectural
chain is:

```text
Six Elements
```

---

The original TR-2
enumeration is retained as:

```text
Claim-Explanation Projection
```

---

Integrity Context remains:

```text
Requirement

Not Mechanism
```

---

No source record is amended.

---

# 11. Provenance Carriage

The Authority adopts the
candidate determination.

---

The provenance-carriage model
is established at registry
scope.

---

```text
MUST Travel
```

The six-element provenance
chain shall be answerable at
the receiving domain.

---

Failure to satisfy the floor
constitutes:

```text
FF-9
```

---

```text
MAY Travel
```

Advisory enrichment beyond the
carriage floor.

---

```text
MUST NOT Travel As Provenance
```

```text
Trust Verdicts

Authority Grants

Interpretations

Acceptance Decisions
```

---

# 12. Provenance Sufficiency Clarification

The Authority adopts the
candidate determination with
the following clarification.

---

### Clarification

```text
Carried Provenance

≠

Trusted Provenance
```

---

The carriage floor establishes:

```text
Evaluability
```

---

It does not establish:

```text
Acceptance

Authority

Trust
```

---

A provenance set may satisfy
the complete carriage floor and
still result in:

```text
Authority Rejected
```

---

This clarification reinforces:

```text
TR-3

Trust Is Evaluated
Not Propagated
```

---

# 13. Trust Evaluation

The Authority adopts the
candidate determination.

---

Trust evaluation is:

```text
Local

Read Only

Evidence Based
```

---

Provenance is:

```text
Evidence

Never Obedience
```

---

No quantity of favourable
provenance automatically
creates trust.

---

No registry-scope Trust
Posture Record is required.

---

The ADR-0134 trust taxonomy is:

```text
Consumed By Reference

Not Adopted
```

---

# 14. Cross-Domain Trust

The Authority adopts the
candidate determination.

---

The governing principle is:

```text
Provenance Federates

Trust Remains Local
```

---

Federates:

```text
Provenance

Visibility

Candidate References
With Provenance

Authoritative Declared State
On Consultation
```

---

Remains Local:

```text
Authority Evaluation

Use Trust

Trust Refusal

Policy Sovereignty
```

---

RG-5 remains complete and
unchanged.

---

# 15. Trust Failure Semantics

The Authority adopts the
candidate determination.

---

Trust and provenance failures
classify through:

```text
FR-CAN-1
```

---

No new failure classes are
established.

---

Relevant classes:

```text
FF-3

Authority Failure
```

---

```text
FF-8

Governance Failure
```

---

```text
FF-9

Provenance Failure
```

---

```text
FF-10

Trust Failure
```

---

ADR-0153 ownership precedence
remains unchanged.

---

ADR-0155 Boundary-Constructs
Clarification remains binding.

---

# 16. Equivalent Trust Evaluation

The Authority adopts the
candidate determination.

---

Equivalent understanding at
trust scope is:

```text
Equivalent Trust Evaluation
```

---

The governing relationship is:

```text
Equivalent Declared State

+

Equivalent Provenance Context

+

Equivalent Evaluation
Capability

↓

Equivalent Authority
Evaluation Outcomes

+

Equivalent Failure
Classification
```

---

Equivalent trust outcomes are:

```text
NOT REQUIRED
```

---

Equivalent use decisions are:

```text
NOT REQUIRED
```

---

# 17. Trust Surface Model

The Authority adopts the
candidate determination.

---

Architectural trust surfaces:

```text
Authority Evaluation

Provenance Evaluation

Use Evaluation
```

---

Cross-Domain Evaluation is:

```text
Not A Fourth Surface
```

---

It is the Layer A gate
exercised at an authority
boundary.

---

# 18. Evaluation Surface Clarification

The Authority adopts the
candidate determination with
the following clarification.

---

### Clarification

```text
Evaluation Surface

=

Evaluation Concern
```

---

and not:

```text
Security Product

Security Protocol

Persistence Mechanism

Deployment Construct
```

---

Therefore:

```text
TLS

Certificates

JWT

OAuth

Identity Providers
```

remain:

```text
Implementation-Class
```

---

regardless of whether they
participate in:

```text
Authority Evaluation

Provenance Evaluation

Use Evaluation
```

---

# 19. Format Boundary

The Authority adopts the
candidate determination.

---

No serialization format is
selected.

---

No envelope format is selected.

---

No transport is selected.

---

The following remain explicitly
deferred:

```text
NATOS Envelopes

JSON Encodings

Protocol Bindings

Message Containers

Transport Bindings
```

---

ADR-TRUST-01 determines:

```text
What Must Travel
```

---

and not:

```text
How It Travels
```

---

# 20. Deliverable Disposition

---

## D-TRUST-1

```text
RECEIVED
```

---

## D-TRUST-2

```text
RECEIVED
```

---

## D-TRUST-3

```text
RECEIVED
```

---

### ADR Position

```text
ADR-TRUST-01

ACCEPTED
```

---

# 21. Architecture Position

The Authority determines that:

```text
Trust

ESTABLISHED
```

---

```text
Provenance Carriage

DETERMINED
```

---

Registry Architecture now
possesses ratified doctrine for:

```text
Identity

Addressability

Resolution

Declaration Admission
Governance

Federation

Discovery

Trust
```

---

# 22. Routing Determination

The Authority determines:

```text
ADR-0155 Provenance-Carriage
Routing

DISCHARGED
```

---

The following remain future
concerns:

```text
ADR-FAM-01

Family Governance
```

---

```text
ADR-FAM-02

Family Federation
```

---

```text
ADR-MESH-01

Mesh Participation
```

---

```text
Future Exchange Agreement Act

F11-OQ2 Boundary Classes
```

---

```text
Future Interchange / Envelope ADR

Serialization

Envelope Selection

Transport Selection
```

---

```text
CRI-LT-1

Empirical Validation
```

---

# 23. Final Position

```text
ADR-TRUST-01

ACCEPTED
```

---

```text
O-TRUST-1

ADOPTED
```

---

```text
Trust

ESTABLISHED
```

---

```text
Provenance Carriage

DETERMINED
```

---

```text
Five/Six Element
Reconciliation

ADOPTED
```

---

```text
Provenance Sufficiency
Clarification

ADOPTED
```

---

```text
Evaluation Surface
Clarification

ADOPTED
```

---

```text
Serialization Selection

DEFERRED
```

---

```text
Envelope Selection

DEFERRED
```

---

```text
Transport Selection

DEFERRED
```

---

```text
No New Failure Classes

CONFIRMED
```

---

**ADR STATUS:**
COMPLETE

**WAVE 2 STATUS:**
IN PROGRESS

**NEXT AUTHORITY EVENT:**
ADR-FAM-01 Commission

---
END OF DETERMINATION
```
