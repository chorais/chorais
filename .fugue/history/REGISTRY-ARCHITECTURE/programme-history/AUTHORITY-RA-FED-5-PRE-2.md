# FEDERATION FRAMING PAPER
## RA-FED:5-PRE-2

**Programme:** REGISTRY-ARCHITECTURE

**Status:** Pre-Commission Exploration

**Title:** Authority Domain As Federation Unit

**Purpose:**
To examine whether the Registry Architecture's natural federation boundary is the Authority Domain and whether the propagated federation payload is Authoritative Declared State.

**Authority Position:**
Exploratory only.
Creates no doctrine.
Adopts no position.
Tests a candidate explanation against currently ratified architecture.

---

# 1. Context

The Registry Architecture currently establishes:

```text
TM-1

Domains Own
```

---

```text
FM-7

Families Hold
```

---

```text
TY-8

Types Differentiate
```

---

```text
RL-M

References Connect
```

---

```text
AP-M

Declarations Are Exercised
```

---

Additionally the federation opening
constraints establish:

```text
Declarations Are Exchanged

Implementations Are Not
```

and:

```text
Language Neutral

Runtime Neutral

Transport Neutral
```

federation requirements.

---

# 2. The Candidate Hypothesis

## FH-AU-1

The natural federation unit is:

```text
Authority Domain
```

rather than:

```text
Node

Service

Runtime

Process

Endpoint
```

---

## FH-AU-2

The natural federation payload is:

```text
Authoritative Declared State
```

rather than:

```text
Implementations

Behaviours

Runtime Structures
```

---

# 3. Why This Question Exists

The programme repeatedly encountered
the same pattern:

```text
Identity
```

belongs to the Object.

---

```text
Type
```

belongs to the Object.

---

```text
Relationship
```

belongs to the Object.

---

```text
Capability
```

belongs to the Object.

---

```text
Compatibility
```

belongs to the Object.

---

At no point has meaning migrated
into infrastructure.

This creates a federation question:

```text
What is the largest thing
that possesses meaning?
```

---

Current evidence suggests:

```text
Domain
```

is the largest currently-ratified
architectural authority construct.

---

# 4. Domain Versus Node

## Candidate Comparison

### Node Federation

Federation occurs between:

```text
Nodes
```

---

Strength:

```text
Operationally Familiar
```

---

Weakness:

```text
Node
```

is not presently a Registry
architecture concept.

It is implementation vocabulary.

---

### Domain Federation

Federation occurs between:

```text
Domains
```

---

Strength:

```text
Domains already own.

Domains already advertise.

Domains already define authority.
```

---

Potential Consequence:

```text
Federation

becomes

Authority Interaction.
```

---

# 5. Reading Existing Doctrine

## TM-1

The ownership model is already:

```text
Domain → Owns
```

not:

```text
Node → Owns
```

---

## AD-1

Advertisement originates from:

```text
Owning Domain
```

not:

```text
Runtime
```

---

## AP-M

The API is:

```text
Declared State
```

rather than:

```text
Operations
```

---

## FH-1

Federation exchanges:

```text
Declarations
```

not:

```text
Implementations.
```

---

Taken together these facts place
architectural weight behind:

```text
Domain
```

rather than:

```text
Node.
```

---

# 6. Authority As Federation Boundary

A possible reading emerges.

---

Instead of:

```text
Node A
↔
Node B
```

the architecture may describe:

```text
Domain A
↔
Domain B
```

---

Implementations become merely
realisations of the authority domain.

---

Consequences:

```text
Rust Domain
↔
Python Domain
```

and:

```text
Go Domain
↔
JVM Domain
```

become identical federation acts.

---

This satisfies:

```text
FED-Q1

CL-1..CL-8

MESH-1
```

without introducing new primitives.

---

# 7. What Would Propagate?

Assuming Domain Federation,
what moves between Domains?

---

## Candidate A

Advertisement Only

---

Advantages:

```text
Minimal Surface
```

---

Weakness:

```text
Heavy Authority Consultation
```

---

## Candidate B

Authoritative Declared State

---

Examples:

```text
Identity

Contract

References

Capabilities

Compatibility Policies

Advertisements
```

---

Advantages:

```text
Consistent With AP-M

Consistent With FH-1

Consistent With FH-2
```

---

Weakness:

```text
Convergence Complexity
```

---

## Candidate Reading

A Domain may federate by making
authoritative declared state visible
beyond its ownership boundary.

---

# 8. Propagation As Visibility

An alternative interpretation.

---

Federation may not move state at all.

---

Instead:

```text
Federation

=

Visibility Of State
```

---

The distinction matters.

In this model:

```text
State Remains Authoritative
```

while:

```text
Visibility Propagates.
```

---

This reading appears compatible with:

```text
AD-1

AP-M

FH-1
```

and deserves evaluation.

---

# 9. Relationship To Convergence

A key question emerges.

---

If federation exchanges:

```text
Authoritative Declared State
```

then:

```text
Convergence
```

means:

```text
Equivalent Understanding
```

rather than:

```text
Replica Equality.
```

---

This distinction may prove important.

---

Equivalent understanding might be:

```text
Semantically Consistent
```

while allowing:

```text
Different Encodings

Different Runtimes

Different Storage Systems
```

---

# 10. Relationship To CRI-1

This candidate interacts directly with:

```text
CRI-1

Registry Locality
&
Resolution
```

---

Because the answer to:

```text
What propagates?
```

changes the answer to:

```text
What must remain local?
```

---

The candidate therefore does not
attempt to disposition CRI-1.

It merely identifies a coupling.

---

# 11. Candidate Risks

The hypothesis would be weakened if
evidence demonstrates:

```text
Node-Level Authority
```

or:

```text
Node-Level Federation
```

as a primary architectural concern.

---

The hypothesis would also be weakened
if federation requires exchanging:

```text
Runtime State

Execution State

Implementation Artifacts
```

rather than declarations.

---

# 12. Questions For RA-FED:5

RA-FED:5 should explicitly evaluate:

---

## FQ-AU-1

Is:

```text
Domain
```

the federation unit?

---

## FQ-AU-2

Is:

```text
Authoritative Declared State
```

the propagated federation payload?

---

## FQ-AU-3

Is federation:

```text
State Transfer
```

or:

```text
State Visibility
```

?

---

## FQ-AU-4

Is convergence:

```text
Replica Equality
```

or:

```text
Equivalent Understanding
```

?

---

# 13. Authority Observation

A recurring pattern now appears
throughout the programme:

```text
Meaning Lives On Objects

Ownership Lives In Domains

Declarations Carry Meaning
```

If this pattern remains true,
then a plausible federation reading
is:

```text
Domains Federate

By Exposing

Authoritative Declared State.
```

Whether this is ultimately correct
remains a question for RA-FED:5.

No position is adopted.

---

END OF PAPER
