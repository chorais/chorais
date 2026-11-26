# AUTHORITY DETERMINATION
## AD-RA-REL-3-SUBMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Tranche:** RA-REL:3

**Title:** Registry Relationships Submission Review

**Authority Basis:**
- TRANCHE COMMISSION RA-REL:3
- AD-RA-CORE-1-CLOSURE-01
- AD-RA-TAX-2-CLOSURE-01
- TM-1 Two-Axis Model (ADOPTED)
- FM-7 Registry Family Model (ADOPTED)
- TY-8 Declared-Type Model (ADOPTED)

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Purpose

This determination reviews the submitted
deliverables:

```text
D-8
registry-relationship-model-v1.md

D-9
registry-reference-model-v1.md

D-10
registry-advertisement-model-v1.md
```

and determines whether:

```text
RA-REL:3
```

has satisfied its commission.

---

# 2. Artefacts Reviewed

The Authority has reviewed:

```text
registry-relationship-model-v1.md
```

```text
registry-reference-model-v1.md
```

```text
registry-advertisement-model-v1.md
```

together with the recorded execution
summary and tranche session record.

The Authority confirms review was
performed against the submitted
artefacts themselves.

---

# 3. General Finding

The Authority determines that:

```text
RA-REL:3
```

successfully answers the tranche's
governing question:

```text
How participation connects.
```

The resulting architecture remains
consistent with:

```text
RA-CORE:1

RA-TAX:2
```

and introduces no contradiction
with:

```text
TM-1

FM-7

TY-8
```

---

# 4. Major Findings

---

## WF-RL1

### Relationship Definition

```text
CONFIRMED
```

The Authority accepts:

```text
Relationship

=

Interpreted Connection Fact
```

arising from a declared Reference
read within the declaring Contract's
context.

The Authority further accepts:

```text
Relationship

≠

Registry Object
```

and

```text
Relationship

≠

Independent Entity
```

---

## WF-RL2

### Declared-Reference Model

```text
CONFIRMED
```

The Authority adopts:

```text
RL-M

Declared-Reference Model
```

as the governing relationship model.

The Registry connection primitive is:

```text
Declared Reference
```

and not:

```text
Relationship Record

Relationship Entity

Relationship Registry
```

---

## WF-RL3

### Relationship Topology

```text
CONFIRMED
```

The following dispositions are accepted:

```text
Object → Object
SUPPORTED
```

```text
Object → Family
SUPPORTED
(as registry addressing)
```

```text
Object → Domain
PARTIALLY SUPPORTED
AND ROUTED
```

```text
Family → Family
REJECTED
```

```text
Domain → Domain
ROUTED
```

---

## WF-RL4

### Cross-Family References

```text
CONFIRMED
```

The Authority determines that:

```text
G-7

RESOLVED
```

Cross-family references are permitted
by default.

References carry:

```text
ContractType

RecordId
```

and never Family membership.

Classification and connection remain
orthogonal concerns.

---

## WF-RL5

### Compatibility Evaluation

```text
CONFIRMED
```

The Authority accepts:

```text
Compatibility Evaluation

=
Use-Time
Reference-Context
Act
```

Compatibility rule selection remains:

```text
RA-API:4
```

as previously routed.

---

# 5. Reference Findings

---

## WF-RF1

Reference Structure

```text
CONFIRMED
```

The Authority accepts:

```text
{ContractType, RecordId}
```

as the governing identity reference form.

---

## WF-RF2

RecordId Semantics

```text
CONFIRMED
```

The Authority accepts the determination:

```text
RecordId

IS

Version-Pinned
```

derived from:

```text
I-3

O-6

IP-2
```

No separate doctrine has been created.

---

## WF-RF3

Identity Boundaries

```text
CONFIRMED
```

The Authority accepts:

```text
Object Identity
YES
```

```text
Relationship Identity
NO
```

```text
Resolution Identity
NO
```

Only Registry Identity remains an
identity concept.

---

## WF-RF4

Resolution Position

```text
CONFIRMED
```

Resolution is accepted as:

```text
Use-Time Substrate Act
```

and remains:

```text
Locality Neutral
```

pending future evaluation of:

```text
CRI-1
```

---

# 6. Advertisement Findings

---

## WF-AD1

Advertisement Status

```text
CONFIRMED
```

The Authority determines:

```text
Advertisement

=

Declaration
```

and not:

```text
Registry Object
```

---

## WF-AD2

Participation Model

```text
CONFIRMED
```

The Authority accepts:

```text
Record Participation

and

Declaration Participation
```

as distinct modes.

---

## WF-AD3

Advertisement Identity

```text
CONFIRMED
```

Advertisement identity is derived:

```text
(Domain, Family)
```

and not independently minted.

---

## WF-AD4

G-8 Resolution

```text
CONFIRMED
```

The Authority determines:

```text
G-8

RESOLVED
```

The advertisement record-class
question is now closed.

---

# 7. Authority Hypothesis Review

---

## RH-1

```text
SUPPORTED
```

with refinement.

---

## RH-2

```text
SUPPORTED
```

---

## RH-3

```text
SUPPORTED
```

---

## RH-4

```text
SUPPORTED
```

Resolution and locality remain
distinct.

---

## RH-5

```text
PARTIALLY CONFIRMED
```

The advertisement requirement
remains taxonomy doctrine.

The advertisement model is
relationship doctrine.

---

# 8. Architectural Assessment

The Authority finds that a recurring
architectural pattern has now emerged:

```text
Identity

Authority

Evidence

Lineage

Type

Relationship
```

are all carried by:

```text
Registry Objects
```

rather than by separate structural
layers.

This pattern is accepted as an
observed architectural characteristic
of the Registry.

No additional doctrine is created by
this observation.

---

# 9. Acceptance Criteria Review

---

## AC-REL-1

Formal relationship definition.

```text
SATISFIED
```

---

## AC-REL-2

Reference semantics determined.

```text
SATISFIED
```

---

## AC-REL-3

Resolution semantics determined.

```text
SATISFIED
```

---

## AC-REL-4

Cross-family semantics dispositioned.

```text
SATISFIED
```

---

## AC-REL-5

Advertisement position determined.

```text
SATISFIED
```

---

## AC-REL-6

Compatibility evaluation posture allocated.

```text
SATISFIED
```

---

## AC-REL-7

Consistency with:

```text
RA-CORE:1

TM-1

FM-7

TY-8
```

```text
SATISFIED
```

---

## AC-REL-8

Foundation established for:

```text
RA-API:4
```

```text
SATISFIED
```

---

# 10. Deliverable Disposition

---

## D-8

```text
registry-relationship-model-v1.md
```

```text
ACCEPTED
```

---

## D-9

```text
registry-reference-model-v1.md
```

```text
ACCEPTED
```

---

## D-10

```text
registry-advertisement-model-v1.md
```

```text
ACCEPTED
```

---

# 11. Adopted Outputs

The Authority adopts:

```text
RL-M

Declared-Reference Model
```

as the governing relationship model.

The Authority further adopts:

```text
RF-2

Version-Pinned RecordId
```

and

```text
AD-1

Advertisement As Declaration
```

as standing doctrine.

---

# 12. Open And Routed Matters

The following remain
intentionally unresolved:

```text
RA-API:4

Compatibility Rule Content

Validation Mechanics

Resolution Protocol Mechanics
```

```text
RA-FED:5

Inter-Domain Semantics

Advertisement Protocol

Propagation

Convergence

Cross-Estate Resolution
```

```text
CRI-1

Registry Locality & Resolution
```

```text
CRI-2

Lattice Validation
```

All routes remain unchanged.

---

# 13. Authority Position

The Authority determines that:

```text
RA-REL:3
```

has completed its commissioned purpose.

Specifically:

```text
Relationship

defined
```

```text
Reference

defined
```

```text
Resolution

positioned
```

```text
Advertisement

determined
```

```text
Cross-Family References

resolved
```

No unresolved foundational
relationship question remains
within tranche scope.

---

# 14. Final Determination

```text
registry-relationship-model-v1.md

ACCEPTED
```

```text
registry-reference-model-v1.md

ACCEPTED
```

```text
registry-advertisement-model-v1.md

ACCEPTED
```

```text
RL-M

ADOPTED
```

```text
RA-REL:3

COMPLETE
```

---

**TRANCHE STATUS:**
COMPLETE

**AUTHORITY POSITION:**
DECLARED-REFERENCE MODEL ADOPTED

**PROGRAMME EFFECT:**
REGISTRY RELATIONSHIPS ESTABLISHED

**NEXT AUTHORITY EVENT:**
RA-REL:3 Closure Determination

---
END OF DETERMINATION
```
