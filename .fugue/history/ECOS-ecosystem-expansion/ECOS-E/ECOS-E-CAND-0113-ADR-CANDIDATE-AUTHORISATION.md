# ECOS-E CAND-0113 ADR Candidate Authorisation

ADR Candidate Commission
ADR CANDIDATE AUTHORISATION

ID:
CAND-0113

Proposed ADR:
ADR-0113

Title:
Memory Lifecycle,
Persistence &
Recovery Model

Authority:
figurativelycthulhu

Status:
AUTHORISED FOR
CANDIDATE GENERATION

Origin:
ECOS-E:8D

Successor:
ECOS-E:8E

## Candidate Purpose

ADR‑0113 shall codify the lifecycle model established by ECOS‑E:8D.

The candidate shall ratify:

Lifecycle States

Retention

Execution Persistence

Replay

Recovery

Revocation

Deletion

Expiration

Reclamation

Continuity Classes


as a single unified lifecycle architecture.

## Dependency Chain

ADR‑0113 depends upon:

APS-MEM-001

ADR-0107
Memory Layer Separation

ADR-0108
Execution Memory Contract

ADR-0109
Provider Memory Contract

ADR-0110
Memory Boundary Layer

ADR-0111
Identity Carriage Model

ADR-0112
Memory Space Topology


and shall not reopen any ratified decision.

## Problem Statement

The programme currently possesses:

Memory Architecture

Memory Topology

Memory Ownership

Memory Sharing

Memory Namespaces


but lacks a ratified lifecycle model governing:

Persistence

Recovery

Replay

Deletion

Expiration

Retention


The lifecycle model exists within ECOS‑E:8D findings but is not yet governed by a dedicated ADR.

## Decision

The platform adopts a unified lifecycle model for all recognised memory surfaces.

Lifecycle behaviour SHALL be governed by:

ADR-0113


rather than by individual tranche reports.

## Ratified Principles
### Principle 1
Lifecycle Taxonomy

The canonical record lifecycle states are:

Ephemeral

Persistent

Archived

Deleted


Additionally:

Hibernated


is recognised exclusively as an Execution Memory facility state.

The following are transitions:

Recovered

Restored

Promoted

Reclaimed


and SHALL NOT be treated as lifecycle states.

### Principle 2
Persistent Execution Memory

The platform adopts:

Execution Snapshots

Execution Recovery

Execution Restoration

Execution Hibernation

PersistentExecutionMemory


as valid Execution Memory facilities.

These facilities:

Persist Through
Provider Memory


and SHALL NOT become Provider Memory.

### Principle 3
Replay Model

Replay is defined as:

Deterministic Reconstruction
by Selection


Replay SHALL NOT be interpreted as:

Private-State Resume

Checkpoint Resurrection

Execution Continuation


Replay reconstructs memory visibility through deterministic identity selection.

### Principle 4
Recovery Authority

Provider Memory is the sole authoritative recovery source.

Recovery SHALL be:

Boundary-Owned


and SHALL require:

Attribution

Governance Validation

Valid Space

Reachable Substrate

### Principle 5
Retention Authority

Retention SHALL be:

Owner-Declared


Space ownership determines retention authority.

Write permission SHALL NOT imply retention authority.

### Principle 6
Revocation, Deletion and Expiration

The platform adopts:

Revocation

≠

Deletion

≠

Expiration


Definitions:

Revocation
=
Withdraw Access

Deletion
=
Destroy Record

Expiration
=
Policy Maturation


These concepts SHALL remain distinct.

### Principle 7
Deletion Provenance

Deleted data remains deleted.

However:

Deletion-Fact Provenance


SHALL survive.

The platform records:

A record existed.

A deletion occurred.

Who initiated deletion.

When deletion occurred.


without retaining deleted content.

### Principle 8
Policy / Mechanics Separation

Lifecycle semantics belong to the Memory Boundary.

Lifecycle mechanics belong to Providers.

Therefore:

Retention

Recovery

Replay

Deletion Meaning

Expiration Meaning


are:

Boundary-Owned


while:

TTL

Purge

Eviction

Archive Storage

Physical Deletion


are:

Provider-Owned

### Principle 9
Continuity Classes

The platform adopts:

Execution-Only

Restart-Survivable

Deployment-Survivable

Permanent


with:

Replay-Survivable


defined as a distinct identity-carriage property.

### Principle 10
Identity Allocation

Per ADR‑0111:

Execution-Unique Identity


governs:

Restore

Attribution

Execution Isolation


while:

Replay-Deterministic Identity


governs:

Replay

Equivalent-Run Selection

## Findings Accepted

ADR‑0113 shall record the following programme findings:

PF-MEM-003

Memory Semantics
are Boundary-Owned.

Memory Mechanics
are Provider-Owned.


and:

PF-MEM-004

Deletion is a
first-class lifecycle
operation but not yet
a first-class provider
capability.

## Consequences

Acceptance of ADR‑0113 means:

Lifecycle Semantics
are Ratified.


ECOS‑E:8E SHALL implement against:

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111
ADR-0112
ADR-0113


as normative authority.

## Non-Goals

ADR‑0113 SHALL NOT:

Implement snapshots

Implement replay

Implement recovery

Implement retention

Implement deletion

Modify protocols

Repair F-8A-1


Those concerns remain implementation work.

## Success Criteria

ADR‑0113 is successful if the platform can answer:

What survives?

What recovers?

What replays?

What expires?

What is deleted?

What can be restored?

How lifecycle policy
is enforced?


using a single authoritative lifecycle model.
