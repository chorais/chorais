# ECOS-F Shared Understanding

# IA-01 - Persistence Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define the persistence contract for Lattice implementations.

This contract establishes:

- Authoritative persistence behaviour
- Record identity
- Record storage structure
- Query semantics
- Concurrency behaviour
- Historical preservation requirements
- Recovery requirements
- Backend capability declarations

This contract does not:

- Select a database technology
- Select a storage engine
- Select a vendor or framework
- Define a deployment model
- Define sharding implementation details
- Define reference semantics

The purpose is to establish a stable persistence contract that all future storage implementations must satisfy.

---

# 1. Foundational Principles

## 1.1 Record Authority

Lattice is Record Authoritative.

The authoritative representation of knowledge is persisted records.

Relationships are records.

Derived structures are not authoritative.

Examples of derived structures include:

- Graphs
- Indexes
- Materialised Views
- Traversal Caches
- Search Structures
- Aggregates

---

## 1.2 Reconstructability Principle

Loss of a derived structure must never result in loss of authoritative knowledge.

All derived structures must be reconstructible from authoritative records.

---

## 1.3 Derived Never Governs

Derived structures must not be used as authority sources.

Derived structures must not participate in authority evaluation paths.

Derived structures must not participate in visibility evaluation paths.

---

## 1.4 Backend Neutrality

This contract defines behaviour.

It does not define implementation.

Compliant backends may include:

- Filesystem
- SQLite
- PostgreSQL
- Distributed Stores
- Future implementations

---

# 2. Record Identity

## 2.1 Identity Model

Every authoritative record possesses a unique identity.

Identity is independent from:

- Content
- Storage Location
- Shard Placement
- Version
- Lifecycle

Identity remains stable throughout the life of a record.

---

## 2.2 Identifier Type

Record identifiers shall be ULIDs.

Properties:

- Globally unique in practice
- Time sortable
- Decentralised generation
- Distributed safe
- Stable throughout record lifespan

---

## 2.3 Version Independence

Record identity and record version are separate concerns.

Changes to a record do not change its identity.

Version changes do not imply identity changes.

---

# 3. Shard Placement

## 3.1 Placement Principle

Identity and placement are separate concerns.

Storage systems may relocate records without changing identity.

---

## 3.2 Default Placement

The current preferred placement model is:

```text
Shard = Hash(RecordId) % N
```

Where:

```text
RecordId
```

is the ULID assigned to the record.

---

## 3.3 Future Placement Policies

Alternative placement policies may be introduced without modifying identity semantics.

Examples:

- Collection-affinity placement
- Perspective-affinity placement
- Governance-affinity placement
- Manual placement

---

# 4. Record Envelope

## 4.1 Universal Envelope

All authoritative persistence occurs through the Record Envelope.

```text
Record<TPayload>

├─ RecordId
├─ RecordType
├─ SchemaVersion
├─ RecordVersion
├─ LifecycleState
├─ StorageClass
├─ CreatedAt
├─ LastModifiedAt
├─ Metadata
└─ Payload
```

---

## 4.2 Envelope Responsibilities

The envelope provides:

- Identity
- Versioning
- Lifecycle
- Storage Behaviour
- Operational Metadata

The payload provides domain-specific meaning.

---

# 5. Typed Payloads

## 5.1 Strong Typing

Payloads remain strongly typed.

Examples include:

- Assertion
- Relationship
- Collection
- Perspective
- Lens
- Engram
- Governance Artefact

Additional payload types may be introduced in future implementations.

---

## 5.2 Contract Enforcement

Payloads must conform to their published schema contracts.

Schema violations must fail explicitly.

Silent adaptation is prohibited.

---

# 6. Storage Classes

## 6.1 Purpose

StorageClass determines storage behaviour.

StorageClass does not alter authority.

---

## 6.2 StorageClass Values

### Inline

Payload stored with the Record Envelope.

Preferred for:

- Assertions
- Relationships
- Membership Records
- Perspectives
- Lens Definitions

---

### Externalised

Payload stored separately from the envelope.

The envelope remains authoritative.

Typical uses:

- Large Engrams
- Large Governance Artefacts
- Large Understanding Structures

---

### Archive

Record data has been moved to archival storage.

The record remains authoritative.

Archive status must not imply deletion.

---

### Rehydratable

The payload may be restored or reconstructed on demand.

The record identity remains stable.

---

# 7. Large Object Dereferencing

## 7.1 Inline Retrieval

Inline records shall return their complete payload during normal retrieval.

---

## 7.2 Externalised Retrieval

Externalised records may return:

- Envelope metadata
- Payload location metadata

without automatically loading payload content.

---

## 7.3 Explicit Payload Resolution

Payload loading must be explicitly requested.

Conceptually:

```text
LoadRecord()
ResolvePayload()
```

or equivalent implementation behaviour.

---

## 7.4 Authority Preservation

Externalisation changes storage location only.

Externalisation does not change authority.

---

# 8. Query Contract

## 8.1 Universal Query Principle

Persistence provides universal queries only.

Queries operate against envelope metadata.

Queries must not depend upon payload internals.

---

## 8.2 Required Queries

Required query capabilities include:

```text
FindById
FindByType
FindByLifecycle
FindByStorageClass
FindByCreatedDate
FindByModifiedDate
```

---

## 8.3 Ordering

Persistence shall support ordering by:

```text
CreatedAt
LastModifiedAt
```

where practical.

---

## 8.4 Pagination

Persistence providers may implement:

- Pagination
- Continuation Tokens
- Cursor-Based Retrieval

as implementation concerns.

---

# 9. Concurrency Model

## 9.1 Optimistic Concurrency

The persistence contract adopts optimistic concurrency.

---

## 9.2 Version Validation

Updates require:

```text
ExpectedVersion
```

to match

```text
CurrentVersion
```

before modification.

---

## 9.3 Version Conflict

Version mismatch shall fail the update operation.

Automatic merging is not required.

---

# 10. Transaction Model

## 10.1 Atomic Record Operations

Persistence providers must support atomic:

- Create
- Update
- Delete

operations for individual records.

---

## 10.2 Multi-Record Transactions

Multi-record transaction support is optional.

Support is backend dependent.

Implementations shall declare this capability.

---

# 11. Historical Preservation

## 11.1 Preservation Principle

Historical information is authoritative.

Historical information must not be destroyed by storage optimisation.

---

## 11.2 Iceberging Principle

Historical information may be:

- Externalised
- Archived
- Snapshotted
- Compacted

provided it remains:

- Recoverable
- Rehydratable
- Auditable

---

## 11.3 Historical Temperature Classes

Historical information may be organised into:

```text
Hot
Warm
Cold
Archive
```

tiers.

Temperature affects accessibility.

Temperature does not affect authority.

---

## 11.4 Version Retention

Implementations may relocate historical versions from hot storage.

Implementations must not permanently destroy historical versions through optimisation processes.

---

# 12. Index Contract

## 12.1 Derived Index Principle

Indexes are derived artefacts.

Indexes are never authoritative.

---

## 12.2 Rebuildability

Indexes must be rebuildable from authoritative records.

---

## 12.3 Secondary Indexes

Implementations may create secondary indexes.

Typical examples include:

- RecordType
- LifecycleState
- CreatedAt
- LastModifiedAt
- StorageClass

Such indexes remain derived artefacts.

---

# 13. Recovery Contract

## 13.1 Recovery Requirement

Persistence providers must support recovery of authoritative records.

---

## 13.2 Recovery Sources

Recovery mechanisms may include:

- Snapshot
- Backup
- Restore
- Replay
- Replication

depending upon backend capability.

---

## 13.3 Derived Reconstruction

Recovery of authoritative records must permit reconstruction of:

- Indexes
- Graphs
- Materialised Views
- Derived Structures

without loss of authoritative meaning.

---

# 14. Backend Capability Declaration

## 14.1 Capability Model

Every backend shall expose its supported capabilities.

---

## 14.2 Candidate Capabilities

Examples include:

```text
SupportsTransactions
SupportsSnapshots
SupportsBackup
SupportsRestore
SupportsReplication
SupportsExternalisedStorage
SupportsSharding
SupportsCompression
SupportsEncryption
SupportsOptimisticConcurrency
```

---

## 14.3 Runtime Adaptation

The runtime may alter behaviour based upon declared backend capabilities.

---

# 15. Explicit Non-Goals

This contract does not define:

- Reference semantics
- Cross-lattice persistence
- Federation storage
- Distributed consensus
- Identity issuance
- Encryption policy
- Placement affinity policy
- Query language
- Storage engine selection
- Vendor selection

These remain separate architecture concerns.

---

# Current Position Summary

```text
Authoritative State
        =
Records

Identity
        =
ULID

Placement
        =
Hash(RecordId) % N

Persistence
        =
Record Envelope + Typed Payload

Concurrency
        =
Optimistic

Indexes
        =
Derived

History
        =
Preserved

Optimisation
        =
Iceberging / Rehydration

Recovery
        =
Contract Requirement

Backend
        =
Capability Driven
```

## IA-01 Findings

### IA-01.1

Lattice persistence is Record Authoritative.

### IA-01.2

All authoritative artefacts are persisted through a common Record Envelope.

### IA-01.3

Identity, placement, storage and authority are separate concerns.

### IA-01.4

Derived structures are rebuildable and non-authoritative.

### IA-01.5

Historical information is preserved through rehydratable storage rather than deletion.

### IA-01.6

Persistence implementations are selected against this contract rather than defining the contract themselves.
