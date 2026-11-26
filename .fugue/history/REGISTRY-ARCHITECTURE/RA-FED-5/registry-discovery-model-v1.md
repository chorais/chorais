# Registry Discovery Model — v1
## Artefact: D-15 — registry-discovery-model-v1.md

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
Advertisement

Discovery

Visibility

Resolution Relationships
```

and specifically answers:

```text
FQ-AV-1

Is visibility distinct from propagation?
```

```text
FQ-AV-2

Can authoritative state remain local
while discoverability becomes federated?
```

```text
FQ-AV-3

What relationship exists between:

Discovery

Visibility

Resolution
```

?

---

This artefact develops:

```text
FED-2

Visibility ≠ Propagation
```

and:

```text
FED-3

Visibility Hypothesis
```

from D-14.

---

# 2. Settled Inputs

Not reopened.

```text
AD-1
Advertisement = Declaration
```

---

```text
INV-4

Discover

↓

Bind

↓

Resolve

↓

Validate

↓

Invoke
```

---

```text
AP-M

Declarations Are Exercised
```

---

```text
FED-1

Authority Domain Federation
(Provisional)
```

---

```text
FED-2

Visibility And Propagation
Are Distinct Concepts
```

---

```text
FR-CRI-1

Locality interactions analysed
but not dispositioned.
```

---

# 3. Evidence Review

Three observations appear
architecturally significant.

---

## E-1

Discovery is already defined.

---

INV-4 established:

```text
Discovery

produces

Candidates
```

---

It does not produce:

```text
Authoritative State

Validation

Execution Rights
```

---

## E-2

Advertisements are declarations.

---

AD-1 established:

```text
Advertisement

=

Declaration
```

---

Advertisements therefore expose
information.

They do not establish authority.

---

## E-3

Resolution is authoritative.

---

Resolution returns:

```text
Authoritative Declared State
```

and occurs after discovery.

---

# 4. Candidate Discovery Models

---

## DM-A

Advertisement Creates Visibility

---

Model:

```text
Advertisement

↓

Visibility

↓

Discovery
```

---

Interpretation:

Advertisements make things visible.

Discovery consumes
that visibility.

---

Strengths:

```text
Strong AD-1 Alignment
```

---

Weaknesses:

Advertisements may describe
something already visible.

---

## DM-B

Discovery Creates Visibility

---

Model:

```text
Discovery

↓

Visibility
```

---

Interpretation:

A thing is not visible until
a discovery act occurs.

---

Strengths:

```text
Operational Simplicity
```

---

Weaknesses:

Creates observer-dependent
visibility.

Contradicts several candidate
federation readings.

---

## DM-C

Resolution Creates Visibility

---

Model:

```text
Resolve

↓

Visible
```

---

Interpretation:

Only authoritative state
is visible.

---

Strengths:

```text
Strong Authority Model
```

---

Weaknesses:

Collapses distinction between

```text
Discovery

Resolution
```

already established by INV-4.

---

## DM-D

Visibility Is Independent

---

Model:

```text
Visibility

↓

Advertisement

↓

Discovery

↓

Resolution
```

---

Interpretation:

Visibility exists before
all other acts.

---

Strengths:

Clean separation.

---

Weaknesses:

Visibility becomes difficult
to define architecturally.

---

# 5. Discovery Findings

---

## DIS-1

Visibility Exists Prior To Discovery

---

The evidence rejects:

```text
DM-B
```

as the primary model.

---

Reason:

```text
Discovery

selects

Candidates
```

per INV-4.

---

Selection requires something
already visible enough to
be selected.

---

Determination:

```text
Discovery

Consumes Visibility

It Does Not Create Visibility.
```

---

# 6. Advertisement Findings

---

## DIS-2

Advertisements Create Visibility

---

The strongest supported reading is:

```text
Advertisement

↓

Visibility
```

---

Reason:

Advertisements are already
defined as declarations whose
purpose is exposure.

---

Determination:

```text
Visibility

appears to be the architectural
effect of advertisement.
```

---

# 7. Resolution Findings

---

## DIS-3

Resolution Creates Authority Access

Not Visibility

---

The evidence rejects:

```text
DM-C
```

as the primary model.

---

Reason:

Resolution occurs after discovery.

---

Resolution returns:

```text
Authoritative State
```

where discovery returned:

```text
Candidates
```

---

Determination:

```text
Resolution

creates access to authority

not visibility of authority.
```

---

# 8. Relationship Model

A clearer relationship now emerges.

---

## DIS-4

Visibility Chain

---

```text
Advertisement
```

creates:

```text
Visibility
```

which permits:

```text
Discovery
```

which permits:

```text
Resolution
```

which permits:

```text
Validation
```

per INV-4.

---

Expressed as:

```text
Advertise

↓

Visible

↓

Discover

↓

Resolve

↓

Validate

↓

Invoke
```

---

# 9. Visibility Federation

D-14 introduced:

```text
FED-3
```

---

The present artefact develops it.

---

## DIS-5

Authority Visibility Model

---

A Domain may expose:

```text
Visibility
```

without exposing:

```text
Authority
```

and without transferring:

```text
Authoritative State.
```

---

Illustrative form:

```text
Authority Remains Local

↓

Visibility Federates

↓

Discovery Occurs

↓

Authority Consulted
```

---

This remains subject to
future review.

---

### Locality Implication

Recorded under:

```text
FR-CRI-1
```

No disposition adopted.

---

# 10. Discoverability Versus Visibility

A distinction appears necessary.

---

## DIS-6

Visibility And Discoverability

Are Distinct

---

A thing may be:

```text
Visible

but Not Discoverable
```

---

Example class:

```text
Visible

but filtered
```

---

Likewise:

```text
Discoverability
```

appears to depend upon:

```text
Visibility

plus

Discovery Rules.
```

---

Determination:

```text
Visibility

≠

Discoverability
```

---

# 11. Discoverability Versus Resolution

---

## DIS-7

Discoverability And Resolution

Are Distinct

---

Discovery produces:

```text
Candidates
```

---

Resolution produces:

```text
Authoritative State
```

---

Therefore:

```text
Discoverable

≠

Resolvable
```

---

A candidate may exist
without successful resolution.

---

# 12. Federation Discovery Model

A provisional discovery model
emerges.

---

## DIS-8

Federated Discovery

---

```text
Domain
```

advertises.

---

Advertisement creates:

```text
Visibility
```

---

Visibility permits:

```text
Discovery
```

---

Discovery returns:

```text
Candidates
```

---

Resolution consults:

```text
Authority
```

---

Authority returns:

```text
Authoritative Declared State
```

---

# 13. Cross-Language Evaluation

The discovery model was assessed
against:

```text
FED-Q1

CL-1 .. CL-8

MESH-1
```

---

Finding:

```text
Visibility
```

survives language boundaries.

---

Finding:

```text
Authority Consultation
```

survives language boundaries.

---

Finding:

```text
Runtime-specific discovery
```

fails federation neutrality.

---

# 14. Authority Hypothesis Review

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
STRONGLY SUPPORTED
```

---

## FH-4

Equivalent understanding
versus replica equality.

```text
OPEN
```

Destination:

```text
D-16
```

---

## FH-5

Language-neutral federation.

```text
SUPPORTED
```

---

# 15. Interim Determinations

---

## DIS-1

Discovery consumes visibility.

```text
SUPPORTED
```

---

## DIS-2

Advertisements create visibility.

```text
SUPPORTED
```

---

## DIS-3

Resolution creates authority access.

```text
SUPPORTED
```

---

## DIS-4

Visibility chain established.

```text
SUPPORTED
```

---

## DIS-5

Authority visibility model.

```text
SUPPORTED
AS WORKING MODEL
```

---

## DIS-6

Visibility and discoverability
are distinct.

```text
SUPPORTED
```

---

## DIS-7

Discoverability and resolution
are distinct.

```text
SUPPORTED
```

---

## DIS-8

Federated discovery model.

```text
SUPPORTED
```

---

# 16. Routed Matters

---

## CRI-1 Interaction

Recorded:

```text
Authority

Visibility

Resolution

Locality
```

interactions.

---

No disposition adopted.

---

Destination:

```text
CRI-1 Reconciliation
```

---

## D-16

Receives:

```text
Equivalent Understanding

Replica Equality

Convergence

Federation Outcomes
```

---

# 17. Acceptance Mapping

---

## AC-FED-3

Discovery Model Determined

```text
SUPPORTED
```

through DIS-1 .. DIS-8.

---

## AC-FED-4

Cross-Estate Resolution Model

```text
PARTIALLY SATISFIED
```

Boundary identified.

Further work routed.

---

## AC-FED-8

Consistency with prior doctrine

```text
SATISFIED
```

---

# 18. Authority Observation

The strongest finding of this
artefact is not a discovery model.

It is the separation of:

```text
Visibility

Discovery

Resolution

Authority
```

into distinct architectural acts.

If this separation survives D-16,
federation may ultimately be
understood not as:

```text
State Transfer
```

but as:

```text
Authority Visibility
```

with discovery and resolution
acting as successive approaches
toward authoritative meaning.

No position is adopted.

---

END OF ARTEFACT

Status: SUBMITTED

Companion Artefacts:

```text
D-14
registry-federation-model-v1.md

D-16
registry-convergence-model-v1.md
```
