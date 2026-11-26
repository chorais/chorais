# COMMISSION AGENDA PREPARATION
## RA-FED:5-AGENDA-01

**Programme:** REGISTRY-ARCHITECTURE

**Status:** Pre-Commission Planning

**Purpose:**
To map the currently recorded pre-commission exploration papers and standing constraints into a proposed opening agenda for RA-FED:5.

Creates no doctrine.
Creates no tranche authority.
Provides commission planning guidance only.

---

# 1. Inputs

The following artefacts are proposed
as required opening inputs.

---

## Architectural Baseline

```text
RA-CORE:1

RA-TAX:2

RA-REL:3

RA-API:4
```

---

## Federation Constraints

```text
OC-01

OC-01A

OC-01B
```

---

## Exploratory Papers

```text
PRE-1

PRE-2

PRE-3
```

---

## Recorded CRIs

```text
CRI-1

Registry Locality & Resolution
```

---

```text
CRI-2

Lattice Validation
```

---

```text
CRI-LT-1

Chorais / Lattice Litmus Test
```

---

# 2. Proposed Agenda Structure

---

## Agenda Group A

### Federation Unit

Derived from:

```text
PRE-1

PRE-2
```

---

Questions:

```text
FQ-2

FQ-AU-1
```

---

Determine whether federation occurs
between:

```text
Domains

Nodes

Advertisements

Authorities
```

or another unit.

---

# 3. Mapping To CRI-1

Potential Locality Impact:

```text
High
```

---

Reason:

```text
The federation unit influences
what authority remains local.
```

---

# 4. Agenda Group B

### Propagation Model

Derived from:

```text
PRE-1

PRE-2

PRE-3
```

---

Questions:

```text
FQ-1

FQ-AU-2

FQ-AV-1
```

---

Determine:

```text
What propagates?
```

---

Candidates include:

```text
Advertisements

References

Declarations

Visibility
```

---

# 5. Mapping To CRI-1

Potential Locality Impact:

```text
Very High
```

---

Reason:

```text
Propagation determines what
may remain authoritative at source.
```

---

# 6. Agenda Group C

### Locality And Resolution

Derived from:

```text
PRE-2

PRE-3

CRI-1
```

---

Questions:

```text
FQ-AU-3

FQ-AV-2

FQ-AV-3
```

---

Determine:

```text
Local State

Federated State

Resolution Boundary

Authority Boundary
```

---

# 7. Mapping To CRI-1

Potential Locality Impact:

```text
Direct
```

---

Reason:

```text
This group may determine whether
CRI-1 remains deferred or becomes
active within the tranche.
```

---

# 8. Agenda Group D

### Convergence

Derived from:

```text
PRE-2

PRE-3
```

---

Questions:

```text
FQ-AU-4

FQ-AV-4
```

---

Determine:

```text
Replica Equality

vs

Equivalent Understanding
```

---

# 9. Mapping To CRI-1

Potential Locality Impact:

```text
High
```

---

Reason:

```text
Convergence semantics influence
federated resolution expectations.
```

---

# 10. Agenda Group E

### Conformance Evaluation

Derived from:

```text
OC-01

OC-01A

OC-01B
```

---

Mandatory Gates:

```text
FED-Q1

CL-1 .. CL-8

MESH-1

CRI-LT-1
```

---

No candidate model may be adopted
without passing these evaluations.

---

# 11. Recommended Opening Sequence

Phase 1

```text
Federation Unit
```

---

Phase 2

```text
Propagation Model
```

---

Phase 3

```text
Locality & Resolution
```

---

Phase 4

```text
Convergence
```

---

Phase 5

```text
Cross-Language Validation
```

---

# 12. Authority Observation

The current exploration papers appear
to converge on one central question:

```text
What relationship exists between

Authority

Visibility

Locality
```

?

It is possible that:

```text
FQ-1
```

```text
FQ-2
```

and:

```text
CRI-1
```

are different perspectives on the
same underlying architectural problem.

Determining whether that is true may
be the first substantial task of
RA-FED:5.

---

END OF PAPER
