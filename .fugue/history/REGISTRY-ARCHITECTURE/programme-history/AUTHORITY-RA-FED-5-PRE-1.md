# FEDERATION FRAMING PAPER
## RA-FED:5-PRE-1

**Programme:** REGISTRY-ARCHITECTURE

**Status:** Pre-Commission Exploration

**Purpose:**
To identify the two primary unanswered architecture questions that appear to govern the shape of RA-FED:5.

---

# Context

The programme now possesses:

```text
Registry Core

Registry Taxonomy

Registry Relationships

Registry API Architecture
```

and has adopted:

```text
FC-NEUTRAL-1

FH-1

FH-2

FR-1

FR-2

FG-1..FG-4
```

together with the
cross-language federation
conformance framework.

The remaining federation problem
is therefore no longer:

```text
How do systems communicate?
```

but rather:

```text
How does authoritative
declared state
become discoverable
beyond ownership boundaries?
```

---

# Federation Question 1

## FQ-1

### What Actually Propagates?

---

# The Question

When federation occurs,
what is the thing which moves?

Not:

```text
How it moves.
```

Not:

```text
Over what transport.
```

But:

```text
What is propagated?
```

---

# Why This Matters

Everything which follows in
federation is downstream of this
decision.

The architecture cannot determine:

```text
Discovery

Convergence

Resolution

Advertisement

Propagation
```

until it knows what is actually
being propagated.

---

# Candidate A

## Advertisement Propagation

Only:

```text
Family Advertisements
```

move across federation boundaries.

---

Other state remains local.

Discovery uses propagated
advertisements to locate authority.

---

Advantages:

```text
Minimal Exchange

Strong Ownership Isolation

Simple Convergence
```

---

Problem:

```text
Cross-Estate Discovery

may require continual authority
consultation.
```

---

# Candidate B

## Declaration Propagation

All relevant:

```text
Declared State
```

may propagate.

Including:

```text
Capabilities

References

Compatibility Policies

Metadata
```

---

Advantages:

```text
Rich Discovery

Reduced Remote Resolution
```

---

Problem:

```text
Convergence Complexity

Freshness Questions

Authority Drift Risk
```

---

# Candidate C

## Reference Propagation

Only identities and references
propagate.

---

Federation exchanges:

```text
Identity

Contract

Reference Structure
```

while authoritative details
remain local.

---

Advantages:

```text
Very Small Surface

Strong Authority Boundary
```

---

Problem:

```text
Potentially Weak Discovery
```

---

# Candidate D

## Hybrid Propagation

Different declaration classes
propagate differently.

Example:

```text
Advertisements
    propagate globally

Capabilities
    propagate selectively

Policies
    resolve on demand
```

---

Advantages:

```text
Potential Balance
```

---

Problem:

```text
Greater Complexity
```

---

# Governing Observation

The programme has repeatedly
favoured:

```text
Meaning

over

Mechanism
```

and therefore:

```text
What propagates?
```

appears to be a more important
question than:

```text
How propagation occurs?
```

at this stage.

---

# Federation Question 2

## FQ-2

### What Is The Unit Of Federation?

---

# The Question

Between what things does
federation actually occur?

---

This appears deceptively obvious.

It may not be.

---

# Candidate A

## Node Federation

Federation occurs between:

```text
Nodes
```

---

This is the most conventional model.

---

Advantages:

```text
Straightforward

Common Industry Pattern
```

---

Problem:

```text
Nodes are implementation
constructs.

Not currently architectural
constructs.
```

---

# Candidate B

## Domain Federation

Federation occurs between:

```text
Domains
```

---

The ownership boundary becomes
the federation boundary.

---

Advantages:

```text
Strong Consistency With TM-1

Authority Boundaries Preserved
```

---

Potential implication:

```text
Federation

becomes

Authority Interaction
```

---

# Candidate C

## Advertisement Federation

Federation occurs between:

```text
Advertisements
```

---

Advertisements become the
discoverability mechanism
through which authority
boundaries become visible.

---

Advantages:

```text
Consistent With AD-1

Discoverability First
```

---

Problem:

```text
May Reduce Domains To
Advertisement Collections
```

---

# Candidate D

## Authority Federation

Federation occurs between:

```text
Authoritative Declared States
```

regardless of where they reside.

---

This represents a more radical model.

The federation unit becomes:

```text
Authority
```

rather than:

```text
Infrastructure
```

---

Advantages:

```text
Strong Alignment With
Object-Carried Meaning
```

---

Problem:

```text
Potentially Harder To Implement
```

---

# Candidate E

## Hybrid Federation

Different federation acts occur
at different levels.

Example:

```text
Advertisements
    discover

Domains
    authorise

Declared State
    propagates
```

---

Advantages:

```text
Potentially Most Expressive
```

---

Problem:

```text
Highest Initial Complexity
```

---

# Why This Question Matters

The answer determines:

```text
Discovery

Authority

Convergence

Resolution

Mesh Participation
```

before any protocol is considered.

---

# Relationship To Existing Doctrine

The programme has now established:

```text
Registry Meaning
Lives On Objects
```

and:

```text
Declarations Are Exchanged
Implementations Are Not
```

The federation unit should ideally
respect both constraints.

---

# Suggested Opening Position

No candidate should be assumed.

RA-FED:5 should treat:

```text
FQ-1

What Propagates?
```

and:

```text
FQ-2

What Federates?
```

as first-order tranche questions.

The resulting answers should then
drive:

```text
Advertisement

Discovery

Resolution

Convergence

Mesh Participation
```

rather than the reverse.

---

# Authority Observation

It is possible that:

```text
The Unit Of Federation
```

and:

```text
The Propagated Thing
```

are the same concept.

It is equally possible that they
are not.

Determining whether those two
questions converge or diverge
appears to be the first major
architectural challenge of
RA-FED:5.

---
END OF PAPER
