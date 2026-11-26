# FEDERATION FRAMING PAPER
## RA-FED:5-PRE-3

**Programme:** REGISTRY-ARCHITECTURE

**Status:** Pre-Commission Exploration

**Title:** Authority Visibility

**Purpose:**
To explore whether federation is best understood as propagation of state, visibility of state, or a combination of both, and to identify the implications for discovery, resolution, locality and authority.

**Authority Position:**
Exploratory only.
Creates no doctrine.
Adopts no position.

---

# 1. Context

PRE-1 established two primary
federation questions:

```text
FQ-1

What Propagates?
```

and:

```text
FQ-2

What Is The Unit Of Federation?
```

---

PRE-2 proposed a candidate reading:

```text
Authority Domain

as

Federation Unit
```

and introduced an alternative
possibility:

```text
Federation
=
Visibility Of State
```

rather than:

```text
Transfer Of State
```

---

This paper examines that possibility.

---

# 2. The Core Question

The architecture presently contains:

```text
Identity

Authority

Type

Reference

Capability

Compatibility

Advertisement
```

all expressed through declaration.

---

The resulting question is:

```text
Must declarations move

to become visible?
```

---

or:

```text
May declarations remain
authoritative in place

while visibility propagates?
```

---

# 3. Candidate Readings

## AV-1

### Transfer Model

Federation occurs by moving
declared state.

---

Example:

```text
Domain A

exports declaration

↓

Domain B

stores declaration
```

---

Key property:

```text
Visibility
follows
transfer.
```

---

## AV-2

### Visibility Model

Federation occurs by exposing
authoritative state.

---

Example:

```text
Domain A

remains authoritative

↓

Domain B

obtains visibility
```

---

Key property:

```text
Visibility
does not imply
replication.
```

---

## AV-3

### Hybrid Model

Certain declarations transfer.

Certain declarations remain
authoritative-at-source.

---

Example:

```text
Advertisements

propagate

↓

Authoritative State

resolved on demand.
```

---

# 4. Relationship To Existing Doctrine

The architecture presently establishes:

```text
Advertisement

=

Declaration
```

---

```text
Reference

=

Connection Fact
```

---

```text
Capability

=

Declaration
```

---

None of these doctrines currently
imply replication.

---

This observation neither supports
nor rejects any candidate model.

---

# 5. Visibility As A Distinct Concept

An alternative reading emerges.

---

Visibility may be:

```text
Discoverability
```

without requiring:

```text
Ownership Transfer
```

---

or:

```text
Authority Transfer.
```

---

Under this reading:

```text
Domain A
```

remains authoritative.

---

Federation merely makes the
existence and accessibility of
its authoritative state visible.

---

# 6. Potential Consequences

If visibility and propagation
are distinct concepts then:

```text
Advertisement

Discovery

Resolution

Convergence
```

may not be equivalent acts.

---

Discovery may answer:

```text
What exists?
```

---

Resolution may answer:

```text
What is authoritative?
```

---

Convergence may answer:

```text
What is consistently understood?
```

---

These distinctions remain
unresolved.

---

# 7. Convergence Considerations

A visibility-oriented federation
may permit:

```text
Equivalent Understanding
```

without requiring:

```text
Replica Equality.
```

---

Whether this is desirable remains
an open question.

---

# 8. Relationship To CRI-1

This paper identifies a possible
coupling with:

```text
CRI-1

Registry Locality
&
Resolution
```

---

Specifically:

```text
What propagates?
```

appears related to:

```text
What remains local?
```

---

No position is adopted.

The coupling is recorded only.

---

# 9. Questions For RA-FED:5

## FQ-AV-1

Is visibility distinct from
propagation?

---

## FQ-AV-2

Can authoritative state remain
local while discoverability
becomes federated?

---

## FQ-AV-3

What relationship exists between:

```text
Discovery

Visibility

Resolution
```

?

---

## FQ-AV-4

Must convergence imply:

```text
Replica Equality
```

or only:

```text
Equivalent Understanding
```

?

---

# 10. Authority Observation

The programme has repeatedly
separated:

```text
Meaning

from

Mechanism.
```

A similar separation may exist
between:

```text
Authority

and

Visibility.
```

Whether that separation is
architecturally useful remains a
question for RA-FED:5.

No position is adopted.

---

END OF PAPER
