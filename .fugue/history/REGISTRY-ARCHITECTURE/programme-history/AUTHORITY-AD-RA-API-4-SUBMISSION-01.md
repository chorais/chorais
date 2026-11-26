# AUTHORITY DETERMINATION
## AD-RA-API-4-SUBMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Tranche:** RA-API:4

**Title:** Registry API Architecture Submission Review

**Authority Basis:**
- TRANCHE COMMISSION RA-API:4
- AD-RA-CORE-1-CLOSURE-01
- AD-RA-TAX-2-CLOSURE-01
- AD-RA-REL-3-CLOSURE-01
- TM-1 Two-Axis Model (ADOPTED)
- FM-7 Registry Family Model (ADOPTED)
- TY-8 Declared-Type Model (ADOPTED)
- RL-M Declared-Reference Model (ADOPTED)
- RF-2 Version-Pinned RecordId (ADOPTED)
- AD-1 Advertisement As Declaration (ADOPTED)

**Status:** EFFECTUAL UPON ISSUE

---

# 1. Purpose

This determination reviews the
submitted deliverables:

```text
D-11
registry-capability-model-v1.md

D-12
registry-compatibility-model-v1.md

D-13
registry-invocation-model-v1.md
```

and determines whether:

```text
RA-API:4
```

has satisfied its commission.

---

# 2. Artefacts Reviewed

The Authority has reviewed:

```text
registry-capability-model-v1.md

registry-compatibility-model-v1.md

registry-invocation-model-v1.md
```

together with:

```text
RA-API-4-EXEC-01

Session Log

Execution Report
```

The Authority confirms review was
performed against the submitted
artefacts themselves.

---

# 3. General Finding

The Authority determines that:

```text
RA-API:4
```

successfully answers the tranche's
governing question:

```text
What declarations must every
Registry implementation be able
to understand, validate,
honour and exercise?
```

The resulting architecture remains
consistent with:

```text
RA-CORE:1

RA-TAX:2

RA-REL:3
```

and introduces no contradiction
with adopted doctrine.

---

# 4. Shape-C Evaluation

---

## WF-API1

### Candidate API Models

The Authority has reviewed:

```text
AM-A
Transport Contract

AM-B
Behaviour Contract

AM-C
Declaration Contract

AM-D
Hybrid Models
```

---

### Determination

The Authority determines:

```text
Shape C

VALIDATED
```

and adopts:

```text
AP-M

Declaration Contract Model
```

as the governing Registry API
architecture model.

---

### Settled Position

The Registry API is:

```text
The Set Of Declarations
Every Conformant Implementation

Must

Understand

Validate

Honour

Exercise
```

---

The Authority rejects:

```text
Transport Contract
```

as the governing architecture.

The Authority further rejects:

```text
Operation Catalogue
```

as the governing architecture.

Transport remains:

```text
Implementation-Class
```

concern.

---

# 5. Capability Findings

---

## WF-CAP1

### What Is A Capability?

```text
CONFIRMED
```

The Authority accepts:

```text
Capability

=

Declared Property
```

advertised by a Registry Object.

---

### Dual-Layer Position

The Authority accepts:

```text
Capability Declaration

and

Capability Record
```

as distinct concepts.

---

Capability declaration:

```text
Object-Carried

Non-Participating

Non-Entity
```

---

Capability record:

```text
Registry Object

Participating

Family-Held
```

where declared.

---

## WF-CAP2

### Provider Architecture

```text
CONFIRMED
```

The Authority accepts:

```text
Provider

=

Registry Object
```

The Authority rejects any separate:

```text
Provider Layer

Provider Channel

Provider Authority Surface
```

---

## WF-CAP3

### Capability Declaration Model

```text
CONFIRMED
```

The Authority accepts:

```text
Object-Carried

SUPPORTED
```

---

```text
Provider-Carried

SUPPORTED
(as special case)
```

---

```text
Contract-Carried

REJECTED
```

---

```text
Advertisement-Carried

REJECTED
```

---

# 6. Compatibility Findings

---

## WF-CMP1

### Compatibility Rule Framework

```text
CONFIRMED
```

The Authority adopts:

```text
CMP-2

Declared-Policy Model
```

as the governing compatibility model.

---

### Settled Position

The architecture determines:

```text
Evaluation Framework
```

not:

```text
Rule Authorship
```

Compatibility remains:

```text
Declared

Interpreted

Evaluated
```

per previously adopted doctrine.

---

## WF-CMP2

### T-8 Resolution

```text
CONFIRMED
```

The Authority determines:

```text
T-8

RESOLVED
```

The observed divergence represents:

```text
Declaration Divergence
```

and not:

```text
Architecture Divergence
```

---

## WF-CMP3

### G-11 Resolution

```text
CONFIRMED
```

The Authority determines:

```text
G-11

RESOLVED
```

Capability compatibility,
plugin compatibility and
compatibility policy now
share a single compatibility
framework.

No secondary compatibility
doctrine exists.

---

# 7. Invocation Findings

---

## WF-INV1

### Invocation Definition

```text
CONFIRMED
```

The Authority accepts:

```text
Invocation

=

Exercised Use

Of

Resolved
Validated
Declared State
```

through a declared capability.

Execution remains
implementation-class.

---

## WF-INV2

### Validation Chain

```text
CONFIRMED
```

The Authority adopts:

```text
Participation
```

↓

```text
Resolution
```

↓

```text
Type Match
```

↓

```text
Capability Declaration
```

↓

```text
Compatibility
```

↓

```text
Trust At Use
```

↓

```text
Access
```

as the governing validation
sequence for invocation.

---

## WF-INV3

### Failure Taxonomy

```text
CONFIRMED
```

The Authority accepts the
typed failure classes:

```text
Resolution

Contract

Capability

Compatibility

Access

Governance
```

as the complete invocation
failure taxonomy.

---

## WF-INV4

### G-9 Resolution

```text
CONFIRMED
```

The Authority determines:

```text
G-9

RESOLVED
```

---

### Discovery Boundary

The Authority accepts:

```text
Discover
```

↓

```text
Bind
```

↓

```text
Resolve
```

↓

```text
Validate
```

↓

```text
Invoke
```

as the governing boundary model.

Discovery produces:

```text
Candidates
```

and never:

```text
References

Authoritative State

Execution Rights
```

---

# 8. Authority Hypothesis Review

---

## AH-1

Capabilities are declarations.

```text
SUPPORTED
```

---

## AH-2

Providers are Registry Objects.

```text
SUPPORTED
```

---

## AH-3

Compatibility is a contract concern.

```text
SUPPORTED
```

---

## AH-4

Invocation follows validation.

```text
SUPPORTED
```

---

## AH-5

Discovery and invocation are separate.

```text
SUPPORTED
```

---

## AH-6

Transport is implementation detail.

```text
SUPPORTED
```

---

# 9. Architectural Assessment

The Authority observes that
RA-API:4 continues the architectural
pattern established by earlier
tranches.

The following remain object-carried
declarations:

```text
Identity

Authority

Evidence

Lineage

Type

Relationship

Capability

Compatibility
```

Validation occurs at use and
interpretation remains context-bound.

This observation introduces no
additional doctrine.

---

# 10. Acceptance Criteria Review

---

## AC-API-1

Capability formally defined.

```text
SATISFIED
```

---

## AC-API-2

Compatibility framework determined.

```text
SATISFIED
```

---

## AC-API-3

Invocation contract determined.

```text
SATISFIED
```

---

## AC-API-4

Validation model determined.

```text
SATISFIED
```

---

## AC-API-5

Failure semantics determined.

```text
SATISFIED
```

---

## AC-API-6

Discovery boundary determined.

```text
SATISFIED
```

---

## AC-API-7

Consistency with prior doctrine.

```text
SATISFIED
```

---

## AC-API-8

Discover → Validate → Resolve →
Exercise achievable through adopted
architecture.

```text
SATISFIED
```

---

# 11. Deliverable Disposition

---

## D-11

```text
registry-capability-model-v1.md
```

```text
ACCEPTED
```

---

## D-12

```text
registry-compatibility-model-v1.md
```

```text
ACCEPTED
```

---

## D-13

```text
registry-invocation-model-v1.md
```

```text
ACCEPTED
```

---

# 12. Adopted Outputs

The Authority adopts:

```text
AP-M

Declaration Contract Model
```

---

The Authority adopts:

```text
CAP-1

Capability Definition
```

---

The Authority adopts:

```text
CMP-2

Declared-Policy Compatibility Model
```

---

The Authority adopts:

```text
INV-2

Seven-Gate Validation Chain
```

---

The Authority adopts:

```text
INV-4

Discovery Boundary Model
```

---

# 13. Routed Matters

The following remain intentionally
outside tranche scope:

```text
RA-FED:5

Advertisement Propagation

Cross-Estate Resolution

Convergence

Federation Discovery

Inter-Domain Exercise
```

---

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

All routes remain unchanged.

---

# 14. Authority Position

The Authority determines that:

```text
RA-API:4
```

has completed its commissioned
purpose.

Specifically:

```text
Capability

Defined
```

```text
Compatibility

Determined
```

```text
Invocation

Defined
```

```text
Validation

Defined
```

```text
Failure Semantics

Defined
```

```text
Discovery Boundary

Resolved
```

No unresolved foundational API
question remains within tranche
scope.

---

# 15. Final Determination

```text
registry-capability-model-v1.md

ACCEPTED
```

```text
registry-compatibility-model-v1.md

ACCEPTED
```

```text
registry-invocation-model-v1.md

ACCEPTED
```

```text
AP-M

ADOPTED
```

```text
RA-API:4

COMPLETE
```

---

**TRANCHE STATUS:**
COMPLETE

**AUTHORITY POSITION:**
DECLARATION CONTRACT MODEL ADOPTED

**PROGRAMME EFFECT:**
REGISTRY API ARCHITECTURE ESTABLISHED

**NEXT AUTHORITY EVENT:**
RA-API:4 Closure Determination

---
END OF DETERMINATION
