```text
# ADR COMMISSION
## ADR-DISC-01-COMMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**Wave:** 2

**ADR:** ADR-DISC-01

**Title:** Registry Discovery Model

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
Resolution Overlay Reconciliation
```

---

```text
ADR-0155
Federation Architecture Model
```

---

```text
ADR-0126
Discovery Model
```

---

```text
DIS-6

DIS-7

DIS-8

INV-4

CON-2
```

---

```text
AD-ADR-FED-01-SUBMISSION-01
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
```

---

ADR-0155 further established:

```text
Visibility Federates
```

while explicitly routing:

```text
Per-Relationship Visibility

Discovery Policy

Discovery Surfaces
```

to:

```text
ADR-DISC-01
```

---

Discovery is therefore the next
Wave 2 concern.

---

# 3. Purpose

The purpose of ADR-DISC-01 is to
define:

```text
Discovery
```

as a distinct architectural
concern.

---

Specifically:

```text
Candidate Construction

Visibility Consumption

Discovery Boundaries

Discovery Semantics

Federated Discovery
```

---

without reopening:

```text
Identity

Addressability

Resolution

Federation
```

---

# 4. Governing Question

The governing question is:

```text
How do visible declarations
become discoverable candidates?
```

---

while preserving:

```text
Fail-Closed Behaviour

Equivalent Understanding

Authority Locality

Discovery Independence
```

---

# 5. Binding Inputs

---

## Identity

```text
ADR-0151
```

---

Identity doctrine is fixed.

---

## Addressability

```text
ADR-0152
```

---

Including:

```text
Discovery Expression

Addressability Layers

Authority Designation
```

---

## Resolution

```text
ADR-0153
```

---

Including:

```text
Resolution Context

RG-1 .. RG-5

Discovery / Resolution Boundary
```

---

## Declaration Admission Governance

```text
ADR-0154
```

---

Including:

```text
Pre-Resolution Admission

Declaration Governance
```

---

## Federation

```text
ADR-0155
```

---

Including:

```text
Visibility Federates

Participation Model

Federated Candidate Exchange

Authority Boundary Rules
```

---

## Discovery Doctrine

```text
ADR-0126
```

---

Including:

```text
Candidate Knowledge Construction

Candidate Sets

Governance Filter

Collection Filter

Discovery Pipeline
```

---

# 6. Mandatory Questions

---

## DQ-1

Discovery Definition

---

What constitutes discovery?

---

What does not?

---

## DQ-2

Visibility And Discovery

---

What relationship exists
between:

```text
Visibility

Discoverability
```

?

---

Can something be:

```text
Visible
But Not Discoverable?
```

---

Can something be:

```text
Discoverable
But Not Visible?
```

---

## DQ-3

Candidate Construction

---

How are candidate sets formed?

---

What transforms visible
information into:

```text
Candidates
```

?

---

## DQ-4

Federated Discovery

---

How do candidate sets behave
across authority boundaries?

---

What does federated discovery
exchange?

---

What remains local?

---

## DQ-5

Discovery Expressions

---

What architectural role is
performed by:

```text
Discovery Expressions
```

?

---

How do they relate to:

```text
References

Locators

Resolution
```

?

---

## DQ-6

Filters

---

Evaluate the architectural role
of:

```text
Governance Filters

Collection Filters

Visibility Constraints

Participation Constraints
```

---

## DQ-7

Discovery Failure Semantics

---

How do discovery failures map to:

```text
FR-CAN-1
```

?

---

No new failure classes without
explicit justification.

---

## DQ-8

Equivalent Understanding

---

How is:

```text
CON-2
```

maintained across discovery
surfaces?

---

## DQ-9

Discovery Surface Model

---

What constitutes a discovery
surface?

---

Evaluate:

```text
Local Discovery

Federated Discovery

Aggregated Discovery

Projected Discovery
```

---

Determine what is architectural
and what is implementation-class.

---

## DQ-10

Per-Relationship Visibility

---

ADR-0155 explicitly routed:

```text
Per-Relationship Visibility
Policy
```

to ADR-DISC-01.

---

Determine:

```text
Whether visibility participation
can vary by relationship.

Whether discoverability can vary
by relationship.

How such differences interact
with federation doctrine.
```

---

# 7. Required Outputs

---

## D-DISC-1

```text
adr-disc-01-discovery.md
```

---

Containing:

```text
Discovery Doctrine Summary

Discovery Evidence Matrix

Visibility Review

Discovery Surface Inventory
```

---

## D-DISC-2

```text
adr-disc-01-analysis.md
```

---

Containing:

```text
Discovery Analysis

Candidate Construction Analysis

Federated Discovery Analysis

Visibility Policy Analysis

Failure Analysis
```

---

## D-DISC-3

```text
adr-disc-01-draft.md
```

---

# 8. Explicit Review Items

---

```text
ADR-0126
```

---

```text
DIS-6
```

---

```text
DIS-7
```

---

```text
DIS-8
```

---

```text
CON-2
```

---

```text
Visibility Federates
```

---

```text
Candidate Knowledge Construction
```

---

```text
Per-Relationship Visibility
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
Authorise Implementation
```

---

# 10. Acceptance Criteria

---

## AC-DISC-1

Discovery definition determined.

---

## AC-DISC-2

Visibility/discoverability
relationship defined.

---

## AC-DISC-3

Candidate-construction model
defined.

---

## AC-DISC-4

Federated-discovery model
defined.

---

## AC-DISC-5

Discovery-expression role
defined.

---

## AC-DISC-6

Discovery-filter model
defined.

---

## AC-DISC-7

Discovery-failure semantics
defined.

---

## AC-DISC-8

Discovery-surface model
defined.

---

## AC-DISC-9

Per-relationship visibility
policy determined or explicitly
routed.

---

## AC-DISC-10

No doctrine reopened.

---

# 11. Authority Observation

ADR-0155 established:

```text
What Federation Is.
```

---

ADR-DISC-01 shall determine:

```text
How Federated Visibility
Becomes Discoverable
Knowledge.
```

---

The central concern of this ADR is
therefore not:

```text
Authority
```

but:

```text
Candidate Construction
```

---

# 12. Authority Direction

The Authority determines:

```text
ADR-DISC-01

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
How do visible declarations become discoverable candidates?

**NEXT AUTHORITY EVENT:**
ADR-DISC-01 Submission Review

---
END OF COMMISSION
```
