# AUTHORITY DISPOSITION
## AD-REGISTRY-ARCHITECTURE-A1

**Programme:**
REGISTRY-ARCHITECTURE

**Purpose:**
Apply authority amendments to the opening programme estate prior to
record creation.

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Authority Determination

The Authority approves Phase 7 with amendments.

The programme shall be created using the approved structure together
with the amendments described herein.

---

# 2. Amendment A1
## Logical Registry Surface Completion Condition

### Action

Replace the current CC-3 text.

### New CC-3

```text
CC-3

The specification explicitly defines:

Identity

Discovery

Query

Authority

Lineage

Federation

Convergence

such that multiple implementations
can participate in a single logical
registry surface without requiring
implementation-specific behaviour.
```

### Rationale

```text
One Logical Registry Surface
```

is the governing architectural objective.

---

# 3. Amendment A2
## Registry Families Completion Condition

### Add

```text
CC-6
```

### Definition

```text
Top-level registry families
are defined,
justified,
and ratified.

Family allocation rules exist.

Cross-family relationship rules exist.
```

### Rationale

Registry families are considered a
first-class architecture output.

---

# 4. Amendment A3
## Compliance Completion Condition

### Add

```text
CC-7
```

### Definition

```text
A compliance model exists
sufficient to determine whether
an implementation conforms to
Registry Architecture v1.
```

### Rationale

The architecture must be independently
implementable and testable.

---

# 5. Amendment A4
## Successor Expectations

Replace:

```text
may enable
```

with:

```text
The outputs of this programme
are expected to become
authoritative inputs to:
```

and retain:

```text
ECOS-F

Registry Fabric

Lattice Runtime

Multi-Lattice

Future Registry Implementations
```

---

# 6. Amendment A5
## RA:1 Deliverable Expansion

### Add Deliverable

```text
registry-architecture-corpus-review-v1.md
```

to RA:1.

### RA:1 Outputs

```text
registry-core-v1.md

registry-object-v1.md

registry-identity-v1.md

registry-architecture-corpus-review-v1.md
```

---

# 7. Amendment A6
## Debt Register Clarification

Add to programme debt register:

```text
FCQR concerns are not
inherited debt.

FCQR concerns remain
FCQR concerns.

Disposition authority
remains with FCQR
and successor authorities.
```

---

# 8. Required File Updates

Apply amendments to:

```text
programme-charter.md

programme-completion-model.md

programme-debt-register.md

programme-map.md

programme-open-report.md
```

before programme activation.

---

# 9. Success Condition

The created programme estate shall
reflect this disposition in full.

---

**STATUS:** APPROVED

**NEXT AUTHORITY EVENT:**
RA-1 COMMISSION

---
END OF DISPOSITION

---

*Filed verbatim 2026-11-25 at
`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REGISTRY-ARCHITECTURE-A1.md`
by `programme-open` (Phase 8) as the amendment disposition record. Presented
verbatim by the Authority in the opening session; content unedited. The
disposition's accompanying authority material — REVISED COMPLETION MODEL,
TRANCHE DESIGNATORS, TRANCHE ARTEFACTS, PROGRAMME GUIDING STATEMENT — is
reproduced verbatim below and is incorporated into the programme records.*

---

# REVISED COMPLETION MODEL
# REGISTRY-ARCHITECTURE
## Completion Conditions

CC-1
Corpus Review Complete

The architecture corpus review exists,
has been reviewed,
and has been accepted as the single
authoritative input set.

---

CC-2
Tranche Outputs Complete

All tranche output artefacts have been
produced and ratified.

Required artefact count:

```text
registry-core-v1

registry-object-v1

registry-identity-v1

registry-architecture-corpus-review-v1

registry-taxonomy-v1

registry-family-v1

registry-type-v1

registry-relationships-v1

registry-api-v1

registry-federation-v1

registry-convergence-v1

registry-compliance-v1
```

---

CC-3
Logical Registry Surface

The specification defines:

```text
Identity

Discovery

Query

Authority

Lineage

Federation

Convergence
```

sufficient to support:

```text
One Registry Model

Many Implementations

One Logical Registry Surface

Across Many Nodes
```

---

CC-4
No Undispositioned Obligations

No obligation attributable to
REGISTRY-ARCHITECTURE remains
undispositioned.

---

CC-5
Self-Contained Authority Record

The programme may be reviewed,
understood,
and determined without requiring
historical reconstruction.

---

CC-6
Registry Families Defined

Top-level families are:

```text
Defined

Justified

Related

Ratified
```

and family-allocation rules exist.

---

CC-7
Compliance Model Exists

An implementation-neutral compliance
model exists and can determine whether
an implementation conforms to
Registry Architecture v1.

---

# TRANCHE DESIGNATORS

I would recommend giving them architecture-centric identifiers rather than generic RA:1 etc.

RA-CORE:1
Registry Core

RA-TAX:2
Registry Taxonomy

RA-REL:3
Registry Relationships

RA-API:4
Registry APIs

RA-FED:5
Registry Federation


These remain sequentially compatible but make programme history easier to navigate.

---

# TRANCHE ARTEFACTS
## RA-CORE:1

Outputs:

registry-core-v1.md

registry-object-v1.md

registry-identity-v1.md

registry-architecture-corpus-review-v1.md


Acceptance Focus:

Registry exists independent
of any implementation.

## RA-TAX:2

Outputs:

registry-taxonomy-v1.md

registry-family-v1.md

registry-type-v1.md


Acceptance Focus:

Registry families,
types and allocation rules
fully defined.

## RA-REL:3

Outputs:

registry-relationships-v1.md


Acceptance Focus:

Relationship model
stable and internally coherent.

## RA-API:4

Outputs:

registry-api-v1.md


Acceptance Focus:

Implementation-neutral
contract established.

## RA-FED:5

Outputs:

registry-federation-v1.md

registry-convergence-v1.md

registry-compliance-v1.md


Acceptance Focus:

One Logical Registry Surface

Across Many Nodes

Across Many Implementations

---

# PROGRAMME GUIDING STATEMENT

This should appear in the charter:

REGISTRY-ARCHITECTURE defines:

The Registry

not

A Registry.

The programme's purpose is to
specify a registry architecture
capable of presenting a single
logical registry surface across
many implementations and
many nodes while preserving
authority, lineage, evidence,
discovery and federation.


That statement is likely to become the north star for every tranche that follows.
