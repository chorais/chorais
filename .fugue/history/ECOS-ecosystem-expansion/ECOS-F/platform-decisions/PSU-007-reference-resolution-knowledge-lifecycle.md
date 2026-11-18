# ECOS-F Platform Shared Understanding

# PSU-007

## Reference Resolution And Knowledge Lifecycle

### Status

```text
Agreed Working Position
```

This document records the current shared understanding regarding:

```text
Reference Characteristics

Reference Resolution

Knowledge Lineage

Knowledge Evolution

Relationship Lifecycle

Weak References

Cross-Lattice Resolution

Knowledge Lifecycle Participation
```

within the ECOS-F platform.

This document is:

```text
Advisory

Technology Neutral

Implementation Facing

Non-Authoritative
```

This document creates:

```text
No ADR

No Authority

No Implementation Selection

No Technology Selection
```

It records the current platform understanding only.

---

# Purpose

This document establishes a shared position regarding:

```text
What references are

How references resolve

How knowledge evolves

How lineage is represented

How relationship lifecycle operates

How lifecycle affects resolution
```

while remaining independent of:

```text
Storage Technology

Registry Federation

Addressability Standards

Resolution Technology
```

---

# Foundational Principle

References are knowledge artefacts.

References are not merely storage pointers.

Reference resolution is therefore:

```text
Knowledge Activity

Lifecycle Activity

Traversal Activity
```

rather than a simple persistence lookup.

---

# Reference Characteristics

References should not be treated as a single
fixed class of object.

A reference may exhibit multiple
characteristics simultaneously.

---

## PSU-007.1

```text
References are not a single
concept within Lattice.

Identity references, locator
references, registry references
and discovery references represent
distinct reference classes with
different resolution semantics.
```

---

## PSU-007.5

```text
Reference characteristics are not
necessarily mutually exclusive.

A reference may simultaneously
exhibit multiple characteristics
depending upon the context in which
it is evaluated.
```

---

Examples:

```text
assertion://uuid

    Strong
    Typed
```

```text
assertion://a/x/uuid

    Strong
    Typed
    Located
```

```text
perspective://finance

    Weak
    Typed
    Resolvable
```

---

# Strong References

Strong references identify a specific artefact.

Examples:

```text
assertion://uuid

relationship://uuid

engram://uuid
```

Strong references are identity-oriented.

Resolution is expected to produce a specific
target artefact or a lifecycle-aware result.

---

# Weak References

Weak references identify:

```text
Concepts

Semantic Groups

Equivalence Groups

Candidate Classes
```

rather than a single artefact.

---

## PSU-007.2

```text
Weak references identify a
candidate class or semantic
equivalence group rather than a
specific artefact.
```

---

## PSU-007.11

```text
Weak references may represent
semantic equivalence groups rather
than individual artefacts.
```

---

Illustrative example:

```text
perspective://finance
```

may resolve to:

```text
Finance Perspective A

Finance Perspective B

Finance Perspective C
```

without requiring a globally unique
perspective object.

---

# Weak Reference Resolution

Weak references participate in discovery
before they participate in selection.

---

## PSU-007.3

```text
Resolution of weak references
utilises candidate discovery and
selection processes rather than
direct identity lookup.
```

---

## PSU-007.12

```text
Resolution of weak references
may produce candidate sets
rather than deterministic
targets.
```

---

Illustrative pattern:

```text
Weak Reference
        ↓
Candidate Discovery
        ↓
Candidate Set
        ↓
Selection
        ↓
Resolved Target
```

---

# Candidate Selection

Current discussion suggests significant
conceptual overlap between:

```text
Weak Reference Resolution
```

and:

```text
Candidate Selection
```

already discussed within Scena execution.

---

## PSU-007.4

```text
Reference resolution should
reuse candidate selection
principles rather than introducing
a separate resolution architecture.
```

---

## PSU-007.13

```text
Weak reference resolution appears
conceptually similar to candidate
selection already identified
within Scena execution.
```

---

No implementation dependency is implied.

The observation is recorded as a potential
implementation starting point only.

---

# Resolution Lifecycle

Reference resolution is lifecycle-aware.

Resolution is not limited to:

```text
Found

Not Found
```

responses.

---

## PSU-007.6

```text
Reference resolution is lifecycle-aware.

Reference resolution may return
a lifecycle state rather than
simply success or failure.
```

---

Illustrative outcomes include:

```text
Resolved Record

Retirement Record

Archive Record

Migration Record

Unresolved
```

---

# Retired Artefacts

---

## PSU-007.7

```text
Retired artefacts remain
resolvable.
```

---

Resolution of retired targets should
return retirement records rather than
behaving as though the artefact never
existed.

Retirement therefore represents:

```text
Lifecycle Change
```

rather than:

```text
Deletion
```

---

# Archived Artefacts

---

## PSU-007.8

```text
Archived artefacts remain
resolvable through archival
records.
```

---

Archived artefacts remain potentially:

```text
Discoverable

Recoverable

Rehydratable
```

subject to platform policy.

---

# Missing References

---

## PSU-007.9

```text
Missing references do not
invalidate the referring
artefact.
```

---

Where a target cannot be resolved:

```text
The relationship becomes
non-traversable.
```

The referring artefact remains valid.

A missing reference therefore represents:

```text
Loss Of Traversal
```

rather than:

```text
Loss Of Validity
```

---

# Federated Resolution

Resolution may occur beyond a single
Lattice instance.

---

## PSU-007.10

```text
Federated resolution should be
transparent to identity-based
references.
```

---

Where globally unique identifiers exist:

```text
Identity should remain independent
of location.
```

Location therefore acts as:

```text
Locator Information

Search Optimisation

Traversal Assistance
```

rather than becoming part of identity.

---

## PSU-007.14

```text
Cross-mesh weak references may
resolve through local, federated
or future authorised discovery
mechanisms.
```

---

# Resolution Philosophy

Lattice prefers graceful degradation
over invalidation.

---

## PSU-007.15

```text
Reference resolution should favour
degradation over invalidation.
```

---

Examples include:

```text
Unavailable Artefacts

Retired Artefacts

Archived Artefacts

Federation Failures

Temporary Resolution Failures
```

which may result in:

```text
Reduced Relevance

Reduced Confidence

Loss Of Traversability

Lifecycle Adjustment
```

rather than destruction of knowledge.

---

# Knowledge Evolution

Knowledge evolves through:

```text
New Artefacts

New Relationships

Relationship Evolution
```

rather than exclusively through
replacement of existing artefacts.

---

## PSU-007.16

```text
Knowledge evolution should prefer
creation of new knowledge artefacts
and explicit relationships between
artefacts over destructive replacement
of existing knowledge.
```

---

Knowledge evolution therefore supports:

```text
Historical Context

Alternative Interpretation

Competing Understanding

Lineage
```

without requiring deletion of
previous knowledge.

---

# Lineage

Lineage is represented through relationships.

---

## PSU-007.17

```text
Mutable knowledge and lineage
preservation are complementary
concerns.

Knowledge may evolve while
retaining traces of previous
states, interpretations and
relationships.
```

---

## PSU-007.18

```text
Knowledge lineage is primarily
expressed through relationship
artefacts rather than specialised
lifecycle mechanisms.
```

---

Relationship verbs naturally provide
lineage information.

Examples may include:

```text
supports

clarifies

contradicts

extends

supersedes

derived_from
```

The platform does not require separate
lineage mechanisms where normal
relationship semantics are sufficient.

---

# Relationship Lifecycle

Relationships possess independent lifecycle.

Relationships are not immutable.

Relationship evolution does not require
mutation of the underlying assertions.

Relationship state may:

```text
Strengthen

Weaken

Decay

Contradict

Merge

Split

Be Superseded

Be Archived
```

while the underlying assertions remain unchanged.

---

## Principle

Assertions and Relationships are
independent knowledge artefacts.

An assertion may remain valid while
its relationships evolve.

---

# Deferred Areas

The following areas remain recognised
but unresolved within the current body
of evidence.

---

## Understanding Maturity

Current material establishes:

```text
Engram Lifecycle

Engram Decay

Engram Archive

Engram Rehydration
```

but does not currently establish a
distinct model for:

```text
Understanding Maturity

Understanding Stage Progression
```

---

## Weak Reference Semantics

Current findings establish candidate
selection behaviour and semantic
equivalence groups.

A complete weak-reference model remains
an area for future development.

---

## Migration And Identity Continuity

Knowledge-artefact migration and identity
continuity remain owned by existing
open questions and future concerns.

Relevant artefacts include:

```text
F11-OQ3
Shared Reference Lifecycle

ED-30
Registry Identity, Addressability
And Resolution Semantics
```

PSU-007 acknowledges these concerns
without attempting to resolve them.

---

# Summary

The Reference Resolution And
Knowledge Lifecycle position is:

```text
References possess characteristics.

Characteristics are composable.

Weak references resolve candidate
sets rather than deterministic
targets.

Candidate selection concepts may
apply to weak reference resolution.

Resolution is lifecycle-aware.

Retired and archived artefacts
remain resolvable.

Missing references degrade
traversability rather than
invalidating knowledge.

Identity should remain independent
of location.

Knowledge evolves through new
artefacts and evolving relationships.

Lineage emerges naturally from
relationship semantics.

Relationships possess independent
lifecycle.

Relationship evolution does not
require assertion mutation.

Understanding maturity and
identity continuity remain
deferred concerns.
```

These principles establish the current
shared understanding for reference
resolution and knowledge lifecycle
within ECOS-F.

---

# Authority Reconciliation Annotations

*Appended under ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination), closing ACA-08 condition AC-08-2. Addendum-only: the body of this PSU above is preserved unaltered as historical record.*

## ACA-10 Scoping Annotation — Resolution Doctrine Boundary (ADR-C11 / AR-02 closed; ACA-08 AC-08-2 closed)

The Resolution Philosophy (L545–548: "Lattice prefers graceful degradation over invalidation") and PSU-007.15 (L552–557: "Reference resolution should favour degradation over invalidation") record resolution-degradation behaviour for reference resolution.

ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination) establishes the Lattice Resolution Failure Doctrine and resolves the prior finding AR-02 / ADR-C11 recorded by the ACA-08 review — the tension between this degradation posture and the fail-closed doctrine of ADR-0126/0129/0133. The determination scopes, and does not amend, the PSU posture:

- Resolution — reference resolution, address resolution, locator resolution, knowledge resolution and knowledge materialisation — is an availability discipline and MAY degrade according to policy (ACA-10 D-4). The Resolution Philosophy and PSU-007.15, with PSU-006.16–.18, are affirmed as the recorded expression of that degradation posture.
- The fail-closed side (Discovery, Visibility, Governance — ACA-10 D-1, D-2, D-3) is a distinct protection plane. The two are complementary, not contradictory (ACA-10 D-6): fail-closed governs Authority, Visibility, Discovery Scope, Governance, Access Control and Authorisation; graceful degradation governs Resolution, Retrieval, Location, Materialisation and Availability. Resolution degradation never grants visibility, access or governance approval, and never relaxes a fail-closed discipline.
- Degradation discipline (ACA-10 D-5): implementations must preserve metadata identifying Partial / Fallback / Incomplete / Unresolved / Stale resolution conditions — including the Unavailable Artefacts, Retired Artefacts, Archived Artefacts, Federation Failures and Temporary Resolution Failures examples this PSU already enumerates (L561–573); degraded resolution outcomes remain explicitly identifiable.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-10 (D-4, D-5, D-6, D-7); Review basis ACA-08 execution record §3 (ADR-C11; prior finding AR-02; cited locators PSU-007.15 L552–557 re-verified), ACA-09 execution record §10 (AC-08-2 not discharged); Mutation type: addendum only, zero body-text changes.
