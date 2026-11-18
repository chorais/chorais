# ECOS-F Platform Shared Understanding

# PSU-006

## Persistence, Runtime Registries And Storage Boundaries

### Status

```text
Agreed Working Position
```

This document records the current shared understanding of:

```text
Persistence

Storage Categories

Runtime Registries

Collections

Recovery

Replication

Backup

Cross-Store References

Storage Abstraction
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

No Technology Selection

No Implementation Mandate
```

It records the current platform understanding only.

---

# Purpose

This document establishes a shared position regarding:

```text
How Lattice persists information

How runtime registries relate to persistence

How storage categories operate

How recovery and replication operate

How collections participate in persistence

How cross-store references behave
```

while remaining independent of:

```text
Storage Technology

Deployment Topology

Database Selection

Replication Technology

Backup Technology
```

---

# Foundational Principle

Lattice Core is the authoritative persistence platform for ECOS-F.

Lattice Core provides:

```text
Persistence

Lifecycle

Recovery

Backup

Replication
```

over multiple logical storage categories.

---

# Storage Category Model

Lattice shall support multiple logical storage categories.

A storage category represents:

```text
Purpose

Schema

Storage Characteristics

Recovery Characteristics
```

rather than implementation.

---

## PSU-006.1

```text
Knowledge, Registry and Governance
represent logical persistence categories.

They are not independent Core
subsystems.
```

---

## PSU-006.2

```text
Lattice Core exposes unified
Persistence, Lifecycle, Backup and
Replication capabilities across all
storage categories.
```

---

# Required Storage Categories

The following categories are considered mandatory.

---

## Knowledge Store

Responsible for:

```text
Assertions

Relationships

Engrams
```

and related knowledge artefacts.

---

## Registry Store

Responsible for:

```text
Contracts

Perspectives

Lenses

Collections

Registry Artefacts
```

and related definitions.

---

## Governance Store

Responsible for:

```text
Policies

Delegations

Authority Records

Governance Artefacts
```

and related governance information.

---

## PSU-006.11

```text
Knowledge, Registry and Governance
represent the minimum logical storage
categories required by Lattice Core.
```

---

# Storage Category Extension

Additional categories may be introduced in future.

Examples include:

```text
Analytics

Telemetry

Cache

Archive
```

or future platform-specific categories.

---

## Storage Category Requirement

Every storage category shall define:

```text
Purpose

Schema Contract

Permitted Artefacts
```

before use.

---

# Storage Abstraction

Persistence implementation remains independent
of Core semantics.

---

## PSU-006.3

```text
Storage technology is an
implementation concern.

Core semantics remain independent
from persistence technology.
```

---

Potential implementations include:

```text
SQLite

PostgreSQL

Filesystem

Memory Storage

Blob Storage

Distributed Stores
```

or equivalent future technologies.

---

# Storage Adapters

Persistence is performed through:

```text
Storage Adapters
```

Storage adapters determine:

```text
Persistence Behaviour

Read Behaviour

Write Behaviour

Storage Technology Integration
```

---

# Recovery Adapters

Recovery is performed through:

```text
Recovery Adapters
```

Recovery adapters determine:

```text
Backup

Restore

Snapshot

Export

Journal Replay

Replication
```

behaviour.

---

## PSU-006.9

```text
Persistence and Recovery are
independent concerns.

Storage adapters determine
persistence behaviour.

Recovery adapters determine
backup, replication and
restoration behaviour.
```

---

# Lifecycle Influence

Lifecycle shall influence:

```text
Persistence

Recovery

Retention

Replication
```

behaviour where appropriate.

Lifecycle is not merely descriptive metadata.

---

# Collections

Collections participate in persistence
but do not own persisted knowledge.

---

## PSU-006.4

```text
Collections are logical organisation
structures rather than storage
partitions.
```

---

## PSU-006.5

```text
Knowledge may exist independently
of Collection membership.
```

---

Collection membership remains optional.

An artefact does not require
Collection membership to exist.

---

## Collection Principle

Collections provide:

```text
Organisation

Discovery

Navigation

Visibility Context

Governance Context
```

through references.

Collections do not host knowledge.

Collections do not own knowledge.

Collections maintain references to knowledge.

---

# Registry Persistence

Registry artefacts are persisted within
the Registry Store.

Examples include:

```text
Contracts

Perspectives

Lenses

Collections
```

---

## Registry Principle

Registry artefacts are persisted records.

Runtime registries are execution projections.

---

## PSU-006.6

```text
Registry artefacts are persisted
records from which runtime
registry projections may be
constructed.
```

---

## Runtime Registry Pattern

```text
Registry Record
        ↓
Load
        ↓
Runtime Projection
        ↓
Execution
```

---

# Assertions

Assertions remain the canonical
knowledge artefact.

---

## PSU-006.7

```text
Assertions remain canonical and
contain associated perspective
interpretations.
```

---

Candidate conceptual form:

```text
Assertion

├─ Canonical Fact
├─ Perspective Interpretation
├─ Perspective Interpretation
└─ Perspective Interpretation
```

---

# Identity Before Persistence

Object identity must exist before
storage occurs.

---

## PSU-006.19

```text
Object identity is established
prior to persistence and remains
stable throughout the object
lifecycle.
```

---

# Sharding

Sharding must operate deterministically.

Given:

```text
Object Identifier
```

the same shard selection result
must always be produced.

---

## Sharding Principle

```text
Identifier
        ↓
Shard Function
        ↓
Shard Selection
```

Identifier mutation shall not occur as
a consequence of persistence.

---

## PSU-006.20

```text
Sharding shall be deterministic and
identity-preserving.

Persistence implementations shall
not require storage-generated
identifiers.
```

---

# Recovery And Journalling

Different storage categories may
exhibit different mutation profiles.

---

## PSU-006.10

```text
Knowledge, Registry and Governance
may exhibit different mutation and
recovery characteristics.
```

---

Examples:

```text
Knowledge
    High Mutation

Registry
    Moderate Mutation

Governance
    Lower Mutation
```

---

## PSU-006.8

```text
Recovery behaviour is determined by
storage-category requirements rather
than by a single platform-wide
recovery strategy.
```

---

# Knowledge Journalling

Knowledge stores may benefit from:

```text
Journal Replay

Incremental Backup

High Frequency Replication
```

due to mutation volume.

---

# Registry Recovery

Registry stores may benefit from:

```text
Version Preservation

Configuration Backup

Export-Based Recovery
```

due to lower mutation frequency.

---

# Governance Recovery

Governance stores may utilise:

```text
Audit-Aware Recovery

Policy Recovery

Controlled Restoration
```

where appropriate.

---

# Knowledge Authority

Knowledge authority resides within
the active store.

---

## PSU-006.12

```text
The active store remains the
authoritative representation of
persisted knowledge.

Journals, backups, snapshots and
replicas exist to recover or
reconstruct that authoritative
state.
```

---

Journals are recovery artefacts.

Journals are not authoritative knowledge.

---

# Recovery Authority

Recovery may represent a governance event.

---

## PSU-006.13

```text
Recovery execution may require
governance approval.

Recovery should support
non-destructive evaluation and
reporting prior to execution.
```

---

## Recovery Workflow

Candidate example:

```text
Recovery Plan
        ↓
Dry Run
        ↓
Impact Report
        ↓
Approval
        ↓
Execution
```

---

# Import And Export

Import and export behaviour shall be
policy-driven.

---

## PSU-006.14

```text
Identity preservation is determined
by import policy rather than import
mechanics.
```

---

Different import modes may exist.

Examples:

```text
Restore

Replica

Merge
```

---

## Restore

Typically preserves:

```text
Identity

Authority

Lineage
```

---

## Replica

May preserve:

```text
Identity

Lineage

Cross-Lattice Relationship
```

between source and destination.

---

## Merge

May introduce:

```text
Collision Detection

Remapping

Lineage Preservation

Provenance Preservation
```

requirements.

---

# Cross-Store References

Cross-store references are permitted.

Examples include:

```text
Knowledge → Registry

Knowledge → Governance

Governance → Knowledge

Registry → Governance
```

relationships.

---

## Cross-Store Principle

Store ownership remains independent.

References do not transfer ownership.

---

## PSU-006.15

```text
Cross-store references are
resolvable relationships rather
than hard persistence dependencies.
```

---

## PSU-006.16

```text
Failure to resolve a referenced
artefact does not automatically
invalidate the referring artefact.
```

---

## PSU-006.17

```text
Referenced artefact absence may
influence relevance, visibility,
confidence or lifecycle but shall
not necessarily invalidate
knowledge.
```

---

## PSU-006.18

```text
Cross-store references may resolve
through local, federated or future
authorised discovery mechanisms.
```

---

# Perspective References

Examples:

```text
perspective://finance

perspective://stocks
```

may be referenced by assertions.

Illustrative form:

```yaml
Assertion:
  fact: "Revenue increased"

  perspectives:
    finance:
      confidence: 0.8

    stocks:
      confidence: 0.6
```

Perspective resolution remains
independent from assertion authority.

---

# Reference Absence

Referenced artefact removal does not
automatically invalidate knowledge.

Examples include:

```text
Perspective Removal

Temporary Unavailability

Federation Failure

Remote Resolution Failure
```

The platform may instead rely upon:

```text
Decay

Reduced Relevance

Recommendation

Restoration Suggestion
```

behaviour where appropriate.

---

# Summary

The Persistence, Runtime Registries
And Storage Boundaries position is:

```text
Lattice Core provides persistence
through logical storage categories.

Knowledge, Registry and Governance
are the minimum required categories.

Additional categories are permitted.

Storage and recovery are independent
concerns.

Collections organise knowledge but
do not store or own knowledge.

Registry artefacts are persisted
records projected into runtime
registries.

Assertions remain canonical.

Identity exists before persistence.

Sharding is deterministic.

The active store is authoritative.

Recovery may require governance
approval.

Import behaviour is policy-driven.

Cross-store references are allowed.

Cross-store references do not
transfer ownership.

Missing references degrade behaviour
rather than automatically invalidating
knowledge.
```

These principles establish the current
shared understanding of persistence,
runtime registries and storage
boundaries within ECOS-F.

---

# Authority Reconciliation Annotations

*Appended under ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination), closing ACA-08 condition AC-08-2. Addendum-only: the body of this PSU above is preserved unaltered as historical record.*

## ACA-10 Scoping Annotation — Resolution Doctrine Boundary (ADR-C11 / AR-02 closed; ACA-08 AC-08-2 closed)

PSU-006.16, PSU-006.17 and PSU-006.18 (L870–898) record resolution-degradation behaviour: failure to resolve a referenced artefact does not automatically invalidate the referring artefact; referenced-artefact absence may influence relevance, visibility, confidence or lifecycle without necessarily invalidating knowledge; cross-store references may resolve through local, federated or future authorised discovery mechanisms.

ECOS-F ACA-10 (Resolution Failure Doctrine & AR-02 Authority Determination) establishes the Lattice Resolution Failure Doctrine and resolves the prior finding AR-02 / ADR-C11 recorded by the ACA-08 review — the tension between these degradation postures and the fail-closed doctrine of ADR-0126/0129/0133. The determination scopes, and does not amend, the PSU posture:

- Resolution — reference resolution, address resolution, locator resolution, knowledge resolution and knowledge materialisation — is an availability discipline and MAY degrade according to policy (ACA-10 D-4). PSU-006.16–.18, with PSU-007.15, are affirmed as the recorded expression of that degradation posture.
- The fail-closed side (Discovery, Visibility, Governance — ACA-10 D-1, D-2, D-3) is a distinct protection plane. The two are complementary, not contradictory (ACA-10 D-6): fail-closed governs Authority, Visibility, Discovery Scope, Governance, Access Control and Authorisation; graceful degradation governs Resolution, Retrieval, Location, Materialisation and Availability. Resolution degradation never grants visibility, access or governance approval, and never relaxes a fail-closed discipline.
- Degradation discipline (ACA-10 D-5): implementations must preserve metadata identifying Partial / Fallback / Incomplete / Unresolved / Stale resolution conditions; degraded resolution outcomes remain explicitly identifiable.

### Provenance

Executed 2026-11-18; Authority ECOS-F ACA-10 (D-4, D-5, D-6, D-7); Review basis ACA-08 execution record §3 (ADR-C11; prior finding AR-02; cited locators PSU-006.16–.18 L870–898 re-verified), ACA-09 execution record §10 (AC-08-2 not discharged); Mutation type: addendum only, zero body-text changes.
