# AUTHORITY COMMISSION
## RA-TAX-2-COMMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Tranche:** RA-TAX:2

**Title:** Registry Taxonomy

**Authority Basis:**
- AD-REGISTRY-ARCHITECTURE-OPEN-01
- AD-REGISTRY-ARCHITECTURE-A1
- AD-RA-CORE-1-REVIEW-01
- RA-CORE:1 Ratified Outputs
- programme-charter.md
- programme-completion-model.md (CC-6)
- REGISTRY-ARCHITECTURE programme-map.md

**Status:** APPROVED TO OPEN

---

# 1. Purpose

The Authority commissions:

```text
RA-TAX:2

Registry Taxonomy
```

the second tranche of REGISTRY-ARCHITECTURE.

The purpose of this tranche is to define the taxonomy of the Registry:

```text
Families

Types

Instances

Allocation Rules

Classification Semantics
```

as implementation-neutral architectural concepts.

The resulting taxonomy shall support:

```text
One Registry Model

Many Implementations

One Logical Registry Surface

Across Many Nodes
```

without implementation-specific behaviour.

---

# 2. Mission

RA-TAX:2 shall answer:

```text
What is a Registry Family?

What is a Registry Type?

What is a Registry Instance?

How do Families,
Types,
and Instances relate?

Which Families exist
at the top level
and why?

How are objects allocated
to Families?

How do Families preserve
meaning and authority?

How can different
implementations classify
equivalent objects
consistently?
```

---

# 3. Governing Principle

Registry Taxonomy exists to organise:

```text
Meaning
```

not:

```text
Files

Storage

Implementation Structures
```

The tranche shall optimise for:

```text
Semantic Organisation
```

rather than implementation convenience.

---

# 4. Governing Inputs

The following are authoritative inputs.

---

## Registry Core

```text
registry-core-v1.md

registry-object-v1.md

registry-identity-v1.md
```

These artefacts shall not be re-derived.

---

## Corpus Review

```text
registry-architecture-corpus-review-v1.md
```

remains the Authoritative Input Set.

Recover Once.

Reuse Many Times.

---

## Governing Findings

```text
WF-6
The Registry is a semantic surface.

WF-7
Identity precedes persistence
and discovery.

WF-8
Authority, Evidence and Lineage
are CORE concepts.
```

---

## Architectural Findings

```text
AF-1

AF-2

AF-3

AF-4
```

are binding programme context.

---

# 5. Authority Questions

---

## Q-A1

```text
What is a Registry Family?
```

---

## Q-A2

```text
What is a Registry Type?
```

---

## Q-A2A

```text
What is the relationship between:

Family

Type

Instance

and how do Registry Objects
participate within that hierarchy?
```

---

## Q-A3

```text
How are objects allocated
to Families?
```

---

## Q-A4

```text
How do Families preserve
meaning,
authority,
and classification?
```

---

## Q-A5

```text
How should cross-family
references behave?
```

---

## Q-A6

```text
Can independently implemented
registries classify equivalent
objects identically?
```

---

## Q-A7

```text
Which Families should exist
at the top level and why?
```

---

# 6. Required Resolution Set

The tranche shall resolve the taxonomy aspects of:

```text
G-7

G-8

G-10

T-7

T-8

T-10
```

where those items fall within taxonomy scope.

Items outside taxonomy scope shall be routed.

---

# 7. Candidate Family Inventory

The Authority directs that the tranche produce
and evaluate an explicit candidate inventory.

At minimum evaluate:

```text
Runtime

Authority

Evidence

Knowledge

Observation

Execution

Extension

Cognition
```

The inventory is a review input.

It is not a pre-approved outcome.

The tranche may:

```text
Accept

Modify

Split

Merge

Reject
```

candidates with rationale.

---

# 8. Deliverables

---

## D-5

```text
registry-taxonomy-v1.md
```

Authoritative taxonomy specification.

---

## D-6

```text
registry-family-v1.md
```

Authoritative family specification.

---

## D-7

```text
registry-type-v1.md
```

Authoritative type specification.

---

# 9. Acceptance Framework

---

## AC-T1

Families are:

```text
Defined

Justified

Related

Ratified
```

and family-allocation rules exist.

Satisfies:

```text
CC-6
```

at tranche level.

---

## AC-T2

The distinction between:

```text
Family

Type

Instance
```

is explicitly defined and internally consistent.

---

## AC-T3

The taxonomy is implementation-neutral.

No taxonomy element requires:

```text
Python

Go

RegistryHub

Lattice
```

or any specific implementation.

---

## AC-T4

Equivalent objects can be classified consistently
across multiple implementations.

Supports:

```text
One Logical Registry Surface
```

objective.

---

## AC-T5

Cross-family references are defined.

Reference rules do not create
architecture contradictions.

---

## AC-T6

Candidate families are reviewed and dispositioned.

Each candidate receives:

```text
Accepted

Modified

Merged

Split

Rejected
```

with rationale.

---

## AC-T7

Outputs are sufficient to enable:

```text
RA-REL:3
```

without additional recovery work.

---

# 10. Explicit Non-Goals

RA-TAX:2 shall not:

```text
Implement Go code

Modify RegistryHub

Implement Lattice

Define APIs

Define Federation

Define Convergence

Define Runtime Behaviour

Define Issuance Protocols

Define Identity Retirement

Repair ADR Status Drift
```

---

Additionally the tranche shall not:

```text
Produce a naming catalogue

without ownership,
allocation,
authority,
and classification semantics.
```

---

# 11. Standing Constraints

The following remain in force:

```text
RA-P1 .. RA-P5

B1 .. B9

A6

R-4

R-7

R-8
```

FCQR concerns remain FCQR concerns.

No inherited debt is adopted.

---

# 12. Opening Transition Preparation

Upon filing of this authority act:

```text
RA-TAX:2

APPROVED TO OPEN
```

The executor shall prepare:

```text
Phase 1
Startup Validation

Phase 2
Transition Preconditions

Phase 3
Opening Interview

Phase 3A
Authority Context Review

Phase 4-8
Tranche Activation
```

under standard Fugue tranche-open procedure.

---

# 13. Opening Interview Focus

The opening interview shall specifically examine:

```text
Family vs Type

Type vs Instance

Ownership of Meaning

Classification Stability

Cross-Implementation Consistency

Candidate Family Inventory
```

before activation.

---

# 14. Success Condition

The Authority can answer:

```text
How is meaning organised
within the Registry?
```

without reference to:

```text
Implementation

Storage

Runtime

Federation

APIs
```

and can demonstrate a stable taxonomy
capable of supporting:

```text
Relationships

APIs

Federation
```

in later tranches.

---

# 15. Expected Successor

Successful completion is expected
to commission:

```text
RA-REL:3

Registry Relationships
```

though no successor tranche is
authorised by this act.

---

# 16. Authority Direction

The Authority determines:

```text
RA-TAX:2

APPROVED TO OPEN
```

and directs execution of the tranche-open
transition process.

The resulting tranche shall inherit:

```text
TIER-1 provenance
```

from the ratified outputs of RA-CORE:1.

---

**TRANCHE STATUS:**
APPROVED TO OPEN

**PROGRAMME STATUS:**
OPEN · INTER-TRANCHE

**NEXT AUTHORITY EVENT:**
RA-TAX:2 Opening Transition

---
END OF COMMISSION
