# Registry Federation Model — v1
## Artefact: D-14 — registry-federation-model-v1.md

**Programme:** REGISTRY-ARCHITECTURE  
**Tranche:** RA-FED:5 — Registry Federation  
**Status:** SUBMITTED  
**Date:** 2026-11-25  
**Executor:** ZED  
**Tech Lead:** Authority  

---

# 1. Purpose

This artefact addresses:

```text
FQ-1
What Propagates?
```

and:

```text
FQ-2
What Federates?
```

together with:

```text
FQ-AU-1
Authority Domain As Federation Unit?

FQ-AU-2
Authoritative Declared State As Payload?
```

and establishes an initial federation model for Authority review.

This artefact does not define:

```text
Discovery

Resolution

Convergence
```

except where necessary to define
federation boundaries.

Those concerns remain the focus of:

```text
D-15

D-16
```

---

# 2. Settled Inputs

Not reopened.

```text
TM-1
Domains Own
```

```text
FM-7
Families Hold
```

```text
TY-8
Type Is Declared
```

```text
RL-M
Relationships From References
```

```text
AD-1
Advertisement Is Declaration
```

```text
AP-M
Declarations Are Exercised
```

---

Federation constraints:

```text
OC-01

OC-01A

OC-01B
```

---

Cross-language gates:

```text
FED-Q1

CL-1 .. CL-8

MESH-1

CRI-LT-1
```

---

# 3. Evidence Review

Three observations dominate the
current programme.

---

## E-1

Meaning resides in declarations.

Evidence:

```text
Type

Relationship

Capability

Compatibility

Advertisement
```

all resolved as declarations.

---

## E-2

Authority resides in Domains.

Evidence:

```text
TM-1

Ownership Axis
```

---

## E-3

Federation constraints prohibit
language, runtime and transport
dependence.

Evidence:

```text
OC-01

OC-01A

OC-01B
```

---

# 4. Federation Candidate Models

---

## FM-A

Node Federation

---

Federation occurs between:

```text
Nodes
```

---

### Strengths

```text
Operational Familiarity
```

---

### Weaknesses

```text
Node
```

is not presently an adopted
Registry architecture concept.

A node is implementation-facing.

---

### Evaluation

```text
SUPPORTED
```

as an implementation possibility.

```text
NOT SUPPORTED
```

as a governing architectural model.

---

## FM-B

Advertisement Federation

---

Federation occurs between:

```text
Advertisements
```

---

### Strengths

Compatible with:

```text
AD-1
```

---

### Weaknesses

Advertisements already describe
something else.

Advertisements themselves do not
appear to be authority carriers.

---

### Evaluation

```text
PARTIALLY SUPPORTED
```

as a discovery mechanism.

```text
NOT SUPPORTED
```

as the federation unit.

---

## FM-C

Authority Domain Federation

---

Federation occurs between:

```text
Authority Domains
```

---

### Strengths

Domains already possess:

```text
Ownership

Authority

Advertisement Responsibility
```

and are first-class architectural
concepts.

---

### Weaknesses

Requires further examination of:

```text
Locality

Resolution

Visibility
```

implications.

---

### Evaluation

```text
STRONGLY SUPPORTED
```

by existing doctrine.

---

## FM-D

Object Federation

---

Federation occurs directly between:

```text
Objects
```

---

### Strengths

Consistent with object-carried
meaning.

---

### Weaknesses

Objects possess no ownership
authority independent of Domains.

---

### Evaluation

```text
PARTIALLY SUPPORTED
```

but appears subordinate to
Domain authority.

---

# 5. FQ-2 Determination

## What Federates?

---

The evidence currently supports:

```text
Authority Domain Federation
```

as the most coherent model.

---

## FED-1

Provisional Federation Unit

```text
Authority Domain
```

---

Rationale:

```text
Meaning
    carried by Objects

Authority
    carried by Domains
```

---

Federation appears primarily
concerned with
authority
interaction.

---

### Locality Implication

Recorded under:

```text
FR-CRI-1
```

and routed.

No disposition adopted.

---

# 6. Propagation Models

---

## PM-A

Advertisement Propagation

---

Propagated:

```text
Advertisements
```

only.

---

Strength:

```text
Small Surface
```

---

Weakness:

```text
Frequent Authority Consultation
```

---

## PM-B

Declared State Propagation

---

Propagated:

```text
Authoritative Declared State
```

---

Including:

```text
Contracts

Capabilities

Policies

Metadata

References
```

---

Strength:

```text
Rich Discovery
```

---

Weakness:

```text
Convergence Burden
```

---

## PM-C

Reference Propagation

---

Propagated:

```text
Identity

Reference Structure
```

only.

---

Strength:

```text
Minimal Federation Surface
```

---

Weakness:

```text
Weak Discoverability
```

---

## PM-D

Visibility Model

---

Propagated:

```text
Visibility
```

rather than state.

---

Authority remains local.

---

Strength:

```text
Strong Alignment
with AP-M
```

---

Weakness:

Requires further examination
through discovery and resolution.

---

# 7. FQ-1 Determination

## What Propagates?

Evidence is presently insufficient
to select:

```text
Advertisement

Declared State

References
```

as the sole propagated element.

---

However a stronger finding emerges.

---

## FED-2

Visibility And Propagation Are
Distinct Concepts

---

The tranche determines:

```text
Visibility
```

and:

```text
Propagation
```

cannot presently be treated as
equivalent.

---

This finding survives:

```text
PRE-1
PRE-2
PRE-3
```

review.

---

# 8. Authority Visibility Reading

A candidate reading appears
consistent with current doctrine.

---

## FED-3

Visibility Hypothesis

---

A federation participant may:

```text
Expose Visibility
```

without:

```text
Transferring Authority.
```

---

Possible interpretation:

```text
Authoritative State
remains local

↓

Visibility
becomes federated
```

---

This remains a hypothesis.

No disposition adopted.

---

### Locality Implication

Recorded.

Routed under:

```text
FR-CRI-1
```

---

# 9. Federation Payload

The Authority asked:

```text
Is Authoritative Declared State
the federation payload?
```

---

Current finding:

```text
PARTIALLY SUPPORTED
```

---

Authoritative declared state
appears to be the only payload
currently consistent with:

```text
OC-01

AP-M

FED-Q1

CL-1..CL-8
```

---

However:

```text
Visibility

Transfer

Convergence
```

have not yet been sufficiently
defined to adopt the conclusion.

---

# 10. Federation Boundary Model

The following relationship
appears throughout the evidence.

---

```text
Object

carries Meaning
```

---

```text
Domain

carries Authority
```

---

Federation therefore appears to
occur across:

```text
Authority Boundaries
```

and not:

```text
Runtime Boundaries.
```

---

## FED-4

Provisional Boundary Model

```text
Authority Boundary

=

Federation Boundary
```

---

Status:

```text
SUPPORTED
```

Pending D-15 and D-16 review.

---

# 11. Cross-Language Review

All leading candidates were
examined against:

```text
FED-Q1
```

and:

```text
CL-1 .. CL-8
```

---

Finding:

```text
Node Federation
```

introduces unnecessary language
and runtime pressure.

---

Finding:

```text
Authority Domain Federation
```

naturally survives all mandatory
cross-language tests.

---

# 12. Authority Hypothesis Review

---

## FH-1

Declarations exchanged rather
than implementations.

```text
SUPPORTED
```

---

## FH-2

Authority Domains are federation
participants.

```text
SUPPORTED
```

---

## FH-3

Visibility may exceed transfer
in importance.

```text
SUPPORTED
```

pending further work.

---

## FH-4

Equivalent understanding may
matter more than replica equality.

```text
OPEN
```

Destination:

```text
D-16
```

---

# 13. Interim Determinations

---

## FED-1

Authority Domain identified as the
leading federation-unit candidate.

```text
SUPPORTED
```

---

## FED-2

Visibility and propagation are
architecturally distinct concepts.

```text
SUPPORTED
```

---

## FED-3

Authority visibility hypothesis.

```text
SUPPORTED
AS HYPOTHESIS
```

---

## FED-4

Authority boundary appears to be
the natural federation boundary.

```text
SUPPORTED
```

---

# 14. Routed Matters

The following are recorded and
routed.

---

## CRI-1 Interaction

Recorded:

```text
Authority Boundary

Visibility

Locality

Resolution
```

interactions.

No disposition made.

---

Destination:

```text
CRI-1 Reconciliation
```

per:

```text
FR-CRI-1
```

---

## D-15

Receives:

```text
Discovery

Advertisement

Visibility

Resolution Relationships
```

---

## D-16

Receives:

```text
Convergence

Equivalent Understanding

Replica Equality
```

---

# 15. Acceptance Mapping

---

## AC-FED-1

Federation Unit Determined

```text
SUPPORTED
```

through FED-1.

---

## AC-FED-2

Federation Payload Evaluated

```text
PARTIALLY SATISFIED
```

Further refinement routed to
D-15 and D-16.

---

## AC-FED-8

Consistency with prior doctrine

```text
SATISFIED
```

---

# 16. Authority Observation

A recurring pattern appears.

```text
Objects
carry meaning.
```

```text
Domains
carry authority.
```

If the pattern survives further
review, federation may ultimately
be understood as:

```text
Authority Domains

making authoritative
declared state

visible beyond
ownership boundaries.
```

No position is adopted.

---

END OF ARTEFACT

Status: SUBMITTED
Next Authority Event:
RA-FED:5 D-14 Review
