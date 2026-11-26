# AUTHORITY COMMISSION
## RA-1-COMMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Tranche:** RA-CORE:1

**Title:** Registry Core

**Authority Basis:**
- AD-REGISTRY-ARCHITECTURE-OPEN-01
- AD-REGISTRY-ARCHITECTURE-A1
- REGISTRY-ARCHITECTURE programme-charter.md
- REGISTRY-ARCHITECTURE programme-completion-model.md
- REGISTRY-ARCHITECTURE programme-map.md

**Status:** APPROVED TO OPEN

---

# 1. Purpose

The Authority commissions:

```text
RA-CORE:1
Registry Core
```

the first tranche of REGISTRY-ARCHITECTURE.

The purpose of this tranche is:

```text
Recover

Extract

Formalise

Specify
```

the irreducible registry model currently embodied within Chorais and
related architecture records.

RA-CORE:1 establishes the architectural foundation for the remainder
of the programme.

---

# 2. Mission

RA-CORE:1 shall answer:

```text
What is a Registry?

What is a RegistryHub?

What is a Registry Object?

What is Identity?

What is Authority?

What is Evidence?

What is Lineage?

What is the minimum
Registry Architecture?
```

The tranche shall focus on architecture and concepts rather than
implementation.

---

# 3. Scope

The tranche shall analyse:

```text
Current RegistryHub

Registry Objects

Identity Models

Authority Models

Evidence Models

Lineage Models

Registry Boundaries
```

The tranche shall determine:

```text
What is Architectural

What is Implementation

What is Accidental
```

within the current RegistryHub estate.

---

# 4. Supporting Architecture Corpus

RA-CORE:1 shall execute SAC-1 through SAC-5 as established by
AD-REGISTRY-ARCHITECTURE-OPEN-01.

Particular attention shall be given to:

```text
Historical Fugue Records

ADR Corpus

ECOS-F Platform Decisions

Lattice Foundation Analysis

Registry Design Discussions
```

including:

```text
.fugue/history/
ECOS-ecosystem-expansion/
ECOS-F/
platform-decisions/
```

as a primary architecture source.

---

# 5. Explicit Principle

The tranche shall operate under:

```text
RA-P1

RegistryHub is the
reference implementation.

RegistryHub is not
the specification.
```

The objective is not to preserve implementation details.

The objective is to discover the architecture behind them.

---

# 6. Architecture Questions

The tranche shall explicitly answer:

## Q-1

```text
What constitutes a Registry?
```

---

## Q-2

```text
What constitutes a Registry Object?
```

---

## Q-3

```text
What is the minimum object
contract required for participation
in the registry?
```

---

## Q-4

```text
What constitutes identity
within the registry?
```

---

## Q-5

```text
What constitutes authority?
```

---

## Q-6

```text
What constitutes evidence?
```

---

## Q-7

```text
What constitutes lineage?
```

---

## Q-8

```text
What must be present for separate
implementations to participate
in a common logical registry
surface?
```

---

# 7. Required Analysis

The tranche shall assess the current model:

```text
RegistryHub

    Registry<Type>

        RegistryObject
```

and determine:

```text
Essential Concepts

Optional Concepts

Implementation Concepts
```

The resulting architecture shall be implementation-neutral.

---

# 8. Deliverables

RA-CORE:1 shall produce:

## D-1

```text
registry-core-v1.md
```

Authoritative definition of the registry.

---

## D-2

```text
registry-object-v1.md
```

Authoritative definition of the registry object.

---

## D-3

```text
registry-identity-v1.md
```

Authoritative identity model.

---

## D-4

```text
registry-architecture-corpus-review-v1.md
```

Recovered architecture corpus and disposition review.

This artefact shall establish a single authoritative architecture
input set for the remainder of the programme.

---

# 9. Corpus Review Requirements

For each recovered source the tranche shall classify:

```text
Accepted

Modified

Rejected

Deferred
```

and record rationale.

The purpose is not historical inventory.

The purpose is architecture extraction.

---

# 10. Explicit Non-Goals

RA-CORE:1 shall not:

```text
Develop Go code

Modify RegistryHub

Implement Lattice

Define Federation

Define Replication

Open Runtime Work

Design APIs
```

Those activities are outside tranche scope.

---

# 11. Acceptance Criteria

## AC-1

All architecture corpus sources reviewed.

---

## AC-2

Registry definition established.

---

## AC-3

Registry Object definition established.

---

## AC-4

Identity model established.

---

## AC-5

Architecture corpus reconciled.

---

## AC-6

Architectural concepts clearly separated
from implementation details.

---

## AC-7

Outputs sufficient to enable
RA-TAX:2 chartering without
additional historical deep dives.

---

# 12. Success Condition

The Authority can answer:

```text
What is the Registry?
```

without reference to:

```text
Python

Go

Lattice

RegistryHub implementation details
```

and can demonstrate a stable conceptual architecture upon which the
remaining programme may build.

---

# 13. Expected Successor

Successful completion of RA-CORE:1 is expected to commission:

```text
RA-TAX:2

Registry Taxonomy
```

which shall build upon the authoritative outputs of this tranche.

---

**TRANCHE STATUS:** APPROVED TO OPEN

**PROGRAMME STATUS:** ACTIVE

**NEXT AUTHORITY EVENT:**
RA-CORE:1 Review Determination

---
END OF COMMISSION

---

*Filed verbatim 2026-11-25 at
`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-1-COMMISSION-01.md`
by `fugue-tranche-open` (Phase 6) as the RA-CORE:1 opening-authority
record (A2 grant source). Presented verbatim by the Authority; content
unedited.*
