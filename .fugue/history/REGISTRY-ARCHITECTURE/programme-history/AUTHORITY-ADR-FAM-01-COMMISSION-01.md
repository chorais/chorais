```text
# ADR COMMISSION
## ADR-FAM-01-COMMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**Wave:** 2

**ADR:** ADR-FAM-01

**Title:** Family Governance Model

**Status:** APPROVED TO COMMENCE

---

# 1. Authority Basis

This commission is issued under:

```text
ADR-0151
Registry Identity Model
```

---

```text
ADR-0152
Registry Addressability Model
```

---

```text
ADR-0153
Registry Resolution Model
```

---

```text
ADR-0154
Declaration Admission Governance
```

---

```text
ADR-0155
Federation Architecture Model
```

---

```text
ADR-0156
Registry Discovery Model
```

---

```text
ADR-0157
Registry Trust And
Provenance Model
```

---

```text
FED-1

FED-4

CON-2

TR-LAYER-1
```

---

```text
AD-ADR-FED-01-SUBMISSION-01

AD-ADR-DISC-01-SUBMISSION-01

AD-ADR-TRUST-01-SUBMISSION-01
```

---

# 2. Authority Observation

The programme has established
ratified doctrine for:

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

The remaining architectural
question is not:

```text
How Independent Authorities
Interact
```

---

but:

```text
How Related Authorities
Are Governed
```

---

The programme currently defines:

```text
Authority Domains
```

and:

```text
Authority Boundaries
```

---

but has not yet defined:

```text
Family Membership

Family Governance

Family Boundaries
```

---

ADR-FAM-01 is therefore the next
Wave 2 concern.

---

# 3. Purpose

The purpose of ADR-FAM-01 is to
define:

```text
Family Governance
```

as an architectural concern.

---

Specifically:

```text
Family Membership

Family Relationships

Family Governance

Family Boundaries

Family Authority Model
```

---

without reopening:

```text
Identity

Addressability

Resolution

Federation

Discovery

Trust
```

---

# 4. Governing Question

The governing question is:

```text
How are related authority
domains governed as a family?
```

---

while preserving:

```text
Authority Locality

Trust Locality

Equivalent Understanding

Fail-Closed Behaviour

Federation Independence
```

---

# 5. Binding Inputs

---

## Identity

```text
ADR-0151
```

---

## Addressability

```text
ADR-0152
```

---

Including:

```text
Authority Designation

Federation Boundary Crossing
```

---

## Resolution

```text
ADR-0153
```

---

Including:

```text
Authority Consultation

Scope Non-Widening

RG-5
```

---

## Federation

```text
ADR-0155
```

---

Including:

```text
Authority Domains

Participation

Authority Trust

Federation Boundaries
```

---

## Discovery

```text
ADR-0156
```

---

Including:

```text
Per-Relationship Visibility

Discovery Surfaces

Candidate Construction
```

---

## Trust

```text
ADR-0157
```

---

Including:

```text
Authority Trust

Provenance Carriage

Trust Remains Local
```

---

# 6. Mandatory Questions

---

## FQ-1

Family Definition

---

What constitutes:

```text
A Family?
```

---

What does not?

---

## FQ-2

Family Membership

---

What constitutes:

```text
Membership
```

?

---

How is membership established?

---

How is membership removed?

---

Is membership declared,
inferred, governed, or both?

---

## FQ-3

Family Boundaries

---

What constitutes a:

```text
Family Boundary
```

?

---

How does a family boundary
relate to:

```text
Authority Boundaries

Federation Boundaries
```

?

---

## FQ-4

Family Relationships

---

What relationships may exist
between family members?

---

Evaluate:

```text
Parent

Child

Peer

Steward

Affiliate
```

---

and determine whether these are
architectural concepts or
implementation concerns.

---

## FQ-5

Family Governance

---

What governance authority exists
at family scope?

---

What governance remains local?

---

What governance may never
transfer?

---

## FQ-6

Family Authority

---

What authority claims may exist
at family scope?

---

Can family membership modify:

```text
Authority

Trust

Resolution

Visibility
```

?

---

If not, why not?

---

## FQ-7

Membership And Trust

---

What relationship exists between:

```text
Family Membership

Authority Trust

Use Trust
```

?

---

Does membership imply trust?

---

Does trust imply membership?

---

## FQ-8

Membership And Federation

---

How does family membership
interact with:

```text
Federation Participation
```

?

---

Can authorities federate without
family membership?

---

Can family members refuse
federation?

---

## FQ-9

Failure Semantics

---

How do family-governance failures
classify through:

```text
FR-CAN-1
```

?

---

No new failure classes without
explicit justification.

---

## FQ-10

Equivalent Understanding

---

How does:

```text
CON-2
```

apply to family governance?

---

## FQ-11

Family Surface Model

---

Evaluate:

```text
Membership

Governance

Boundary

Relationship

Delegation
```

---

Determine what is architectural
and what is implementation-class.

---

# 7. Required Outputs

---

## D-FAM-1

```text
adr-fam-01-discovery.md
```

---

Containing:

```text
Family Doctrine Summary

Family Evidence Matrix

Governance Review

Membership Inventory
```

---

## D-FAM-2

```text
adr-fam-01-analysis.md
```

---

Containing:

```text
Family Analysis

Membership Analysis

Boundary Analysis

Governance Analysis

Failure Analysis
```

---

## D-FAM-3

```text
adr-fam-01-draft.md
```

---

# 8. Explicit Review Items

---

```text
Authority Domains
```

---

```text
Federation Boundaries
```

---

```text
Authority Trust
```

---

```text
Per-Relationship Visibility
```

---

```text
CON-2
```

---

```text
Family Membership
```

---

```text
Family Governance
```

---

```text
Family Boundaries
```

---

# 9. ADR Constraints

The ADR SHALL NOT:

```text
Redefine Identity
```

---

The ADR SHALL NOT:

```text
Redefine Addressability
```

---

The ADR SHALL NOT:

```text
Redefine Resolution
```

---

The ADR SHALL NOT:

```text
Redefine Federation
```

---

The ADR SHALL NOT:

```text
Redefine Discovery
```

---

The ADR SHALL NOT:

```text
Redefine Trust
```

---

The ADR SHALL NOT:

```text
Authorise Implementation
```

---

# 10. Family Membership Principles

The Authority observes that a
family model may require an
explicit distinction between:

```text
Authority Membership
```

and:

```text
Operational Participation
```

---

ADR-FAM-01 SHALL determine:

```text
What Membership Means
```

---

ADR-FAM-01 SHALL determine:

```text
What Membership Does Not Mean
```

---

including whether membership
implies:

```text
Trust

Authority

Visibility

Federation
```

---

# 11. Family Boundary Principles

The Authority observes that:

```text
Family Boundary

Authority Boundary

Federation Boundary
```

may not be equivalent concepts.

---

ADR-FAM-01 SHALL determine:

```text
How Those Boundaries Relate
```

---

and whether any relationship is:

```text
Required

Optional

Prohibited
```

---

# 12. Acceptance Criteria

---

## AC-FAM-1

Family definition determined.

---

## AC-FAM-2

Family-membership model
defined.

---

## AC-FAM-3

Family-boundary model
defined.

---

## AC-FAM-4

Family-relationship model
defined.

---

## AC-FAM-5

Family-governance model
defined.

---

## AC-FAM-6

Family-authority model
defined.

---

## AC-FAM-7

Membership/trust relationship
defined.

---

## AC-FAM-8

Membership/federation
relationship defined.

---

## AC-FAM-9

Family-failure semantics
defined.

---

## AC-FAM-10

Equivalent-understanding model
defined for family scope.

---

## AC-FAM-11

Family-surface model defined.

---

## AC-FAM-12

No doctrine reopened.

---

# 13. Authority Observation

ADR-0155 established:

```text
How Independent Authorities
Interact
```

---

ADR-0157 established:

```text
How Authority Claims
Are Trusted
```

---

ADR-FAM-01 shall determine:

```text
How Related Authorities
Are Governed
```

---

The central concern is therefore:

```text
Governance Relationship
```

---

rather than:

```text
Technical Interoperability
```

---

# 14. Authority Direction

The Authority determines:

```text
ADR-FAM-01

COMMENCED
```

---

The authorised sequence is:

```text
Discover

↓

Analyse

↓

Draft
```

---

**ADR STATUS:**
ACTIVE

**WAVE:**
2

**PRIMARY QUESTION:**
How are related authority domains governed as a family?

**NEXT AUTHORITY EVENT:**
ADR-FAM-01 Submission Review

---
END OF COMMISSION
```
