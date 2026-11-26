# AUTHORITY DETERMINATION
## AD-ADR-ADDR-01-SUBMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**ADR:** ADR-ADDR-01

**Title:** Registry Addressability Model Submission Review

**Authority Basis:**
- ADR-ADDR-01-COMMISSION-01
- ADR-ADDR-01 Addenda A–H
- CAND-0152-registry-addressability-model-discovery-package.md
- CAND-0152-registry-addressability-model-analysis-package.md
- CAND-0152-registry-addressability-model.md
- ADR-0151 Registry Identity Model
- AD-PRR-01-01
- AD-ADR-ID-01-SUBMISSION-01

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Purpose

This determination reviews:

```text
ADR-ADDR-01

Registry Addressability Model
```

and evaluates whether the ADR
satisfies its commission.

---

# 2. Artefacts Reviewed

The Authority reviewed:

```text
D-ADDR-1

Discovery Package
```

---

```text
D-ADDR-2

Analysis Package
```

---

```text
D-ADDR-3

Candidate ADR
```

---

together with adopted
Registry Architecture doctrine.

---

# 3. General Finding

The Authority determines that
ADR-ADDR-01 successfully closes:

```text
ED-30 Addressability Residue

RR-05 Locator Boundary Gap

IA-09 Locator Schema Debt

ID-OBS-01
```

without reopening identity
doctrine or authorising
implementation.

---

The Authority further determines
that the candidate remains
consistent with:

```text
ADR-0151

FED-1

FED-4

DIS-5

CON-2

TR-LAYER-1

FR-CAN-1

OC-01B
```

---

# 4. Acceptance Criteria Review

---

## AC-ADDR-1

Identifier / Locator Boundary Defined

```text
SATISFIED
```

---

## AC-ADDR-2

Addressability Model Defined

```text
SATISFIED
```

---

## AC-ADDR-3

Discovery Relationship Defined

```text
SATISFIED
```

---

## AC-ADDR-4

Canonical Rendering Determined

```text
SATISFIED
```

---

## AC-ADDR-5

Federated Addressability Defined

```text
SATISFIED
```

---

## AC-ADDR-6

ED-30 Residuals Addressed Or Routed

```text
SATISFIED
```

---

## AC-ADDR-7

ID-OBS-01 Dispositioned

```text
SATISFIED
```

---

## AC-ADDR-8

Cross-Language Neutrality Preserved

```text
SATISFIED
```

---

## AC-ADDR-9

URI Resolution Semantics Defined

```text
SATISFIED
```

---

## AC-ADDR-10

Locator Failure Model Defined

```text
SATISFIED
```

---

## AC-ADDR-11

Namespace Model Defined

```text
SATISFIED
```

---

## AC-ADDR-12

Local And Mesh Locator Models Defined

```text
SATISFIED
```

---

## AC-ADDR-13

Sub-Lattice Addressability Defined

```text
SATISFIED
```

---

## AC-ADDR-14

Addressability Layering Model Determined

```text
SATISFIED
```

---

# 5. Authority Adoption

The Authority adopts:

```text
O-4

Authority-Anchored
Layered Addressability
```

as standing architecture.

---

# 6. Addressability Layer Model

The Authority adopts the
four-layer structure.

---

## L1

Identity

```text
namespace/name@version
```

---

Governed by:

```text
ADR-0151
```

---

## L2

Reference

---

Including contextual reference
renderings over one identity.

---

## L3

Locator

---

Operational reachability through:

```text
Reference-Class Routing

Authority Designation

Identity Path

Optional Operational Context
```

---

## L4

Discovery Expression

---

Candidate-generation constructs
owned by the discovery layer.

---

# 7. Identifier And Locator

The Authority adopts the
boundary determined by ADR-ADDR-01.

---

```text
Identity

answers:

"What is the thing?"
```

---

```text
Locator

answers:

"Where and how is it
currently reachable?"
```

---

Identity and locator SHALL NOT
be conflated.

---

# 8. ID-OBS-01

The Authority adopts the
recommended determination.

---

### Determination

```text
ID-OBS-01

RESOLVED
```

---

The classified form:

```text
category:namespace/name@version
```

is a:

```text
Reference-Layer Rendering
```

and not:

```text
Identity
```

and not:

```text
Locator
```

---

Identity remains:

```text
namespace/name@version
```

---

Category remains:

```text
Classification

Selection

Reference Context
```

and never participates in the
identity tuple.

---

# 9. Canonical Forms

The Authority adopts the
following distinctions.

---

## Canonical Identity Rendering

```text
namespace/name@version
```

---

## Canonical Registry Reference Rendering

```text
category:namespace/name@version
```

---

## Locator

Architecture-constrained
operational construct.

---

No specific global locator
grammar is adopted by this act.

---

# 10. URI Resolution Semantics

The Authority adopts the
identity-first resolution model.

---

Resolution SHALL:

```text
Determine Routing

Determine Authority

Extract Identity

Consult Authority

Continue Under
Resolution Doctrine
```

---

A locator never grants authority.

A locator only designates it.

---

# 11. Namespace Model

The Authority adopts:

```text
Namespace

=

Identity Scope
```

---

Hierarchy within namespace
syntax SHALL be treated as:

```text
Key Convention
```

and not:

```text
Authority

Ownership

Delegation
```

---

Namespace delegation, if ever
required, remains a governance
activity requiring explicit
authority action.

---

# 12. Locator Failure Model

The Authority adopts the
locator failure classification
model.

---

All locator failures SHALL be
classified through:

```text
FR-CAN-1
```

---

No additional locator failure
classes are established.

---

All locator failures remain:

```text
Typed

Fail Closed
```

---

# 13. Federated Addressability

The Authority adopts the
candidate determination that:

```text
Authority Designation

is the canonical
locator anchor.
```

---

Addressing across authority
boundaries constitutes:

```text
Federation Boundary Crossing
```

under:

```text
FED-4
```

---

Addressing never transfers:

```text
Authority

Trust

Ownership
```

---

# 14. Fabric Scope Clarification

The Authority adopts the
candidate's sub-lattice model
with the following clarification.

---

### Clarification

```text
Fabric Scope

≠

Authority Designation
```

---

Fabric Scope may participate in
locator construction as:

```text
Locator Context

Locator Scope

Operational Boundary
```

---

Fabric Scope SHALL NOT be
interpreted as:

```text
Authority

Authority Source

Authority Grant
```

---

Authority continues to derive
from:

```text
Authority Domains
```

under:

```text
FED-1

FED-4
```

and not from fabric placement,
fabric identity, bridge
participation, lattice
membership or topology.

---

Where both are present:

```text
Fabric Scope
```

constrains context.

---

```text
Authority Designation
```

determines authority.

---

# 15. Discovery Boundary

The Authority adopts the
determination that:

```text
Discovery Expression

≠

Locator
```

---

Determinism of intent
distinguishes locator from
discovery construct.

---

Scheme-shaped syntax alone
does not make a construct
a locator.

---

# 16. Deliverable Disposition

---

## D-ADDR-1

```text
RECEIVED
```

---

## D-ADDR-2

```text
RECEIVED
```

---

## D-ADDR-3

```text
RECEIVED
```

---

### ADR Position

```text
ADR-ADDR-01

ACCEPTED
```

---

# 17. Architecture Position

The Authority determines that:

```text
Addressability

ESTABLISHED
```

---

Together with:

```text
ADR-0151
```

the programme now possesses
ratified doctrine for:

```text
Identity

Addressability
```

---

Wave 1 therefore advances to:

```text
Resolution
```

as the next architectural concern.

---

# 18. Final Position

```text
ADR-ADDR-01

ACCEPTED
```

---

```text
O-4

ADOPTED
```

---

```text
ID-OBS-01

RESOLVED
```

---

```text
Addressability Model

ESTABLISHED
```

---

```text
Fabric Scope Clarification

ADOPTED
```

---

**ADR STATUS:**
COMPLETE

**NEXT AUTHORITY EVENT:**
ADR-RES-01 Commission

---
END OF DETERMINATION
