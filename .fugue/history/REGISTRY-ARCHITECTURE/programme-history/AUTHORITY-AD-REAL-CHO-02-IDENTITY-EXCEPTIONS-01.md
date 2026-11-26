```text
# AUTHORITY DETERMINATION
## AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01

Programme: REGISTRY-ARCHITECTURE

Phase: Implementation Realisation

Track: Chorais

Title: Identity Exceptions Disposition Review

Authority Basis:

- AD-REAL-CHO-02-SUBMISSION-01
- D-REAL-CHO-9 Identity Exceptions
  Disposition Package
- D-CON-1 Registry Conformance Model
- D-CON-3 Chorais Conformance Pathway
- ADR-0151 Registry Identity Model
- ADR-0002 Register Contract
- REAL-CHO-02 Deliverables

Status: EFFECTUAL UPON ISSUE

---

# 1. Purpose

Review the remaining
identity-surface exceptions
identified during:

REAL-CHO-02

Identity Fail-Closed And
De-Aliasing

and determine their final
architectural disposition.

---

# 2. Matters Before Authority

A2

Workspace Namespace Default

---

A3

Pack-Level Implied Versions

---

SF

Stdlib Loader Version
Fabrication

---

A1 and A4 were previously
routed from PC-2 and are not
before this review.

---

# 3. Governing Principle

The Authority reaffirms:

ADR-0151

Identity must not be fabricated
through silent defaulting,
implicit version invention, or
ungoverned aliasing.

---

However:

Execution Context

and

Operational Metadata

are not automatically
equivalent to:

Canonical Identity.

---

# 4. A2 Disposition

## Matter

Workspace Namespace Default

---

The Authority finds that the
workspace value functions as
ambient execution context.

---

The Authority does not find
evidence that the workspace
default fabricates distinct
registry identities.

---

## Determination

A2

CODIFIED

---

The workspace namespace
behaviour shall be treated as:

Execution Context

and not

Canonical Identity Creation.

---

## Direction

The behaviour shall be
represented as a named and
governed implementation
construct.

---

The fallback sites identified
by the review shall remain
fail-closed.

---

# 5. A3 Disposition

## Matter

Pack-Level Implied Versions

---

The Authority finds that the
reported surfaces represent
multiple concerns.

---

The Authority therefore
determines that a single
disposition is inappropriate.

---

### A3-A

Discovery Fabrication

The Authority determines that
identity version fabrication
during discovery is not
conformant with ADR-0151.

---

Disposition:

REMOVED

---

### A3-B

Built-In Pack Behaviour

The Authority determines that
estate-supplied built-in packs
may carry declared version
behaviour where no external
version carrier exists.

---

Disposition:

CODIFIED

---

### A3-C

Bundle Propagation

The Authority determines that
bundle propagation is not
currently acting as canonical
identity.

---

Disposition:

RECLASSIFIED

---

The concern is classified as
implementation metadata until
a future version-carrying
mechanism exists.

---

# 6. Stdlib Loader Disposition

## Matter

Stdlib Loader Version
Fabrication

---

The Authority distinguishes:

Canonical Identity

from

Diagnostics

Provenance

and

Operational Metadata.

---

### SF-2

The Authority determines that
live identity fabrication is
not conformant.

---

Disposition:

REMOVED

---

### SF-7

Disposition:

CODIFIED

---

### SF-8

Disposition:

CODIFIED

---

### Provenance and Diagnostic
### Literals

Disposition:

RECLASSIFIED

---

The Authority determines these
values do not participate in
canonical identity formation.

---

### SF-1

Disposition:

HYGIENE

APPROVED

---

# 7. Authority Findings

F-IE-1

No remaining approved identity
behaviour silently fabricates
canonical registry identity.

---

F-IE-2

All retained behaviours are
now classified as:

Execution Context

Implementation Metadata

or

Declared Built-In Behaviour.

---

F-IE-3

Identity fabrication and
identity context are now
explicitly separated.

---

# 8. Final Disposition

A2

CODIFIED

---

A3

PARTIAL

REMOVED
+
CODIFIED
+
RECLASSIFIED

---

Stdlib Loader Concern

PARTIAL

REMOVED
+
CODIFIED
+
RECLASSIFIED

---

Identity Exceptions Review

COMPLETE

---

END OF DETERMINATION
```
