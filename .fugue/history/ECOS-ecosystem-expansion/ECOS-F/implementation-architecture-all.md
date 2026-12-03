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
# ECOS-F Shared Understanding

# IA-02 - Reference Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define the canonical reference model used throughout Lattice.

This contract establishes:

- Reference structure
- Reference identity semantics
- Locator semantics
- Resolution behaviour
- Resolution state handling
- Decay interactions
- Canonical serialisation
- Reference lifecycle requirements

This contract does not:

- Define discovery expressions
- Define candidate selection
- Define mesh routing
- Define federation protocols
- Define locator implementations
- Define storage implementations
- Define query semantics

The purpose of this contract is to establish a stable and implementation-independent reference model that all ECOS-F implementations must support.

---

# 1. Foundational Principles

## 1.1 Reference Principle

A Reference identifies an artefact.

A Reference does not:

- Discover artefacts
- Query artefacts
- Select artefacts
- Execute retrieval strategies

The purpose of a Reference is identification.

---

## 1.2 Separation Principle

The following concepts are distinct:

```text
Identity
≠
Locator
≠
Discovery Expression
```

References identify.

Locators locate.

Discovery Expressions discover.

These concepts must not be conflated.

---

## 1.3 Persistence Independence

References remain valid regardless of:

- Storage technology
- Storage location
- Storage backend
- Shard placement

References identify artefacts independently of their physical storage representation.

---

## 1.4 Availability Independence

Availability and existence are separate concerns.

Failure to resolve a Reference does not imply that the referenced artefact does not exist.

Examples include:

- Archive storage
- Mesh unavailability
- Network partition
- Authorisation failure
- Temporary operational issues

---

# 2. Reference Structure

## 2.1 Canonical Structure

Every Reference shall conform to the following structure:

```text
Reference

├─ Id
├─ Type
└─ Locator
```

---

## 2.2 Id

Id identifies the referenced artefact.

The identifier shall correspond to the artefact's RecordId.

Current preferred identity model:

```text
ULID
```

Identity remains stable throughout the artefact lifecycle.

---

## 2.3 Type

Type identifies the referenced artefact class.

Examples:

```text
assertion
relationship
engram
collection
perspective
lens
governance-act
```

Type values shall always be represented using canonical lower-case identifiers.

---

## 2.4 Locator

Locator is optional.

Locator provides location information used to locate the referenced artefact.

Examples may include:

- Local lattice location
- Registry location
- Remote lattice location
- Mesh location

Locator does not define identity.

Locator may change without affecting the validity of the Reference.

---

# 3. Reference Behaviour

## 3.1 Stable Identity

References shall remain stable.

Changes to:

- Governance state
- Lifecycle state
- Visibility state
- Confidence state
- Storage location

shall not invalidate an existing Reference.

---

## 3.2 Historical Correctness

References preserve historical correctness.

Example:

An Engram created using:

```text
Perspective V1
```

continues to reference that Perspective after:

```text
Perspective V7
```

becomes available.

The meaning of the Engram remains historically correct.

---

## 3.3 Traversability Independence

Reference validity and reference traversability are separate concerns.

A Reference may remain valid when:

- The target is archived
- The target is retired
- The target is unavailable

---

# 4. Canonical Reference JSON Representation

## 4.1 Canonical Reference Schema

```json
{
  "id": "01KABC123XYZ456DEF789GHIJK",
  "type": "perspective",
  "locator": null
}
```

---

## 4.2 Required Fields

Required:

```json
{
  "id": "...",
  "type": "..."
}
```

---

## 4.3 Optional Fields

Optional:

```json
{
  "locator": null
}
```

Locator may contain implementation-specific location information.

---

## 4.4 Canonical Type Rules

All reference type identifiers:

- MUST be lower case
- MUST be stable
- MUST be serialisable
- MUST be language independent

Examples:

```json
{
  "type": "assertion"
}
```

```json
{
  "type": "engram"
}
```

```json
{
  "type": "perspective"
}
```

---

# 5. Canonical Record JSON Structure

## 5.1 Canonical Envelope

Payload is intentionally represented as a composable schema component.

```json
{
  "id": "01KABC123XYZ456DEF789GHIJK",
  "type": "assertion",
  "schemaVersion": 1,
  "recordVersion": 42,
  "lifecycleState": "active",
  "storageClass": "inline",
  "createdAt": "2026-11-17T10:00:00Z",
  "lastModifiedAt": "2026-11-17T11:00:00Z",
  "metadata": {},
  "payload": {}
}
```

---

## 5.2 Payload Composition

Payload contracts are defined by the artefact-specific model.

Examples:

```text
Assertion Model
Perspective Model
Collection Model
Engram Model
Governance Model
```

The payload schema is intentionally external to the Record Envelope contract.

---

# 6. Resolution Contract

## 6.1 Resolution Principle

Resolution attempts to locate and retrieve the artefact identified by a Reference.

Resolution does not modify the Reference.

---

## 6.2 Resolution Outcomes

Resolution shall produce one of the following states:

```text
Resolved
ResolvedArchived
ResolvedRetired
Unavailable
AccessDenied
Broken
```

---

## 6.3 Resolved

Definition:

The target artefact was located and is currently active.

Traversal permitted.

Payload retrieval permitted.

---

## 6.4 ResolvedArchived

Definition:

The target artefact was located and is archived.

Reference remains valid.

Traversal permitted subject to policy.

Historical retrieval permitted.

---

## 6.5 ResolvedRetired

Definition:

The target artefact was located and is retired.

Reference remains valid.

Traversal permitted subject to policy.

Historical retrieval permitted.

---

## 6.6 Unavailable

Definition:

The target artefact may exist, but is currently unreachable.

Examples:

- Network outage
- Mesh partition
- Archive delay
- Temporary backend failure

Existence cannot be disproven.

Reference remains valid.

---

## 6.7 AccessDenied

Definition:

The target artefact was identified but access is prohibited.

Reference remains valid.

The target may continue to exist.

---

## 6.8 Broken

Definition:

The target artefact cannot be resolved.

Examples:

- Identifier corruption
- Unrecoverable deletion
- Invalid locator

Broken indicates resolution failure.

Broken shall not be used as evidence that the artefact never existed.

---

# 7. Resolution And Decay

## 7.1 Decay Principle

Resolution state contributes to decay evaluation.

Resolution state does not modify artefact authority.

---

## 7.2 Resolved

```text
Decay Impact:
None
```

Reference remains healthy.

---

## 7.3 ResolvedArchived

```text
Decay Impact:
Archive Awareness
```

Reference remains healthy.

Implementations may reduce traversal frequency.

---

## 7.4 ResolvedRetired

```text
Decay Impact:
Historical Awareness
```

Reference remains healthy.

Implementations may downgrade retrieval priority.

---

## 7.5 Unavailable

```text
Decay Impact:
Transient Decay
```

Implementations should treat this as temporary.

Unavailability alone must not cause reference retirement.

---

## 7.6 AccessDenied

```text
Decay Impact:
Protected
```

No decay action required.

Access restrictions do not imply degradation.

---

## 7.7 Broken

```text
Decay Impact:
Candidate For Decay
```

Broken references may enter review workflows.

Implementations may:

- Flag
- Challenge
- Review
- Reconcile

before further action.

---

# 8. Reference Lifecycle

## 8.1 Lifecycle Principle

References have independent lifecycles.

Target lifecycle changes do not automatically retire References.

---

## 8.2 Historical Preservation

Historical References must be preserved.

Historical artefacts must remain capable of referring to historical dependencies.

This supports:

- Governance
- Audit
- Replay
- Reconstruction
- Understanding Provenance

---

## 8.3 Engram Preservation Rule

Engrams preserve References to the artefacts that contributed to the Understanding Event.

Subsequent evolution of those artefacts does not alter the historical correctness of the Engram.

---

# 9. Explicit Non-Goals

This contract does not define:

- Discovery Expressions
- Candidate Selection
- Fuzzy Matching
- Retrieval Strategies
- Mesh Routing
- Federation Protocols
- Locator Formats
- Resolver Implementations

These concerns belong to future implementation contracts.

---

# Current Position Summary

```text
Reference
        =
Identity
+
Type
+
Optional Locator

Identity
        ≠
Locator

Reference
        ≠
Discovery

Validity
        ≠
Traversability

Availability
        ≠
Existence

Archived
        ≠
Broken

Retired
        ≠
Broken

References
        Preserve History

Resolution States
        Influence Decay
        Do Not Define Authority
```

## IA-02 Findings

### IA-02.1

A Reference is an identity-carrying artefact.

### IA-02.2

Identity, Locator and Discovery Expression are separate concepts.

### IA-02.3

Reference validity is independent of target lifecycle state.

### IA-02.4

Reference availability is independent of artefact existence.

### IA-02.5

References preserve historical correctness and support replay, audit and reconstruction.

### IA-02.6

Resolution outcomes influence decay evaluation but do not alter artefact authority.

### IA-02.7

The canonical serialised form of a Reference consists of Id, Type and optional Locator.
# ECOS-F Shared Understanding

# IA-03 - Addressability & Resolution Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how artefacts are addressed, resolved and discovered throughout ECOS-F.

This contract establishes:

- Address semantics
- Reference semantics
- Resolution boundaries
- RegistryHub responsibilities
- Local versus distributed resolution
- Registry ownership boundaries
- Address resolution outcomes
- Registry namespace behaviour

This contract intentionally does not define:

- Query Grammar
- Discovery Language Syntax
- Wildcard Semantics
- Mesh Routing
- Federation Protocols
- Locator Formats
- Candidate Selection
- Registry Family Federation

These remain later architecture concerns.

---

# 1. Foundational Principles

## 1.1 Four Distinct Concepts

ECOS-F distinguishes four separate concepts:

```text
Record
    ↓
Reference
    ↓
Address
    ↓
Discovery Expression
```

They are not interchangeable.

---

## 1.2 Record

A Record is the authoritative persisted artefact.

Examples:

```text
Assertion
Relationship
Perspective
Collection
Engram
Lens
Governance Artefact
```

Records are governed by IA-01.

---

## 1.3 Reference

A Reference is a fully-qualified identifier of a specific intended artefact.

A Reference is deterministic.

A Reference may be persisted.

A Reference must resolve to zero or one artefact.

References are governed by IA-02.

---

## 1.4 Address

An Address is a human-readable lookup expression.

An Address is not authoritative.

An Address requires resolution before becoming a Reference.

Addresses must not be persisted where deterministic references are required.

---

## 1.5 Discovery Expression

A Discovery Expression is an expansion expression.

Discovery Expressions are evaluated rather than resolved.

Discovery Expressions may return:

```text
0..n
```

results.

A Discovery Expression is neither a Reference nor an Address.

---

# 2. Addressability Principles

## 2.1 Reference Principle

A Reference identifies a thing.

---

## 2.2 Address Principle

An Address identifies a lookup path.

---

## 2.3 Discovery Principle

A Discovery Expression identifies a search space.

---

## 2.4 Resolution Principle

The canonical resolution chain is:

```text
Address
    ↓
Reference
    ↓
Record
```

---

## 2.5 Determinism Principle

Stored References must always be deterministic.

Discovery behaviour must never be embedded into persisted References.

---

# 3. Canonical Address Forms

## 3.1 Address Examples

Examples:

```text
perspective://finance

perspective://customer/finance

engram://security-review

lens://risk-analysis
```

Addresses remain human-readable.

---

## 3.2 Address Characteristics

Addresses:

- are registry-facing
- are human-friendly
- are context-sensitive
- require resolution

Addresses are not authoritative identities.

---

## 3.3 Reference Characteristics

Examples:

```text
local/perspective/finance

local/perspective/customer/finance

lattice-a/perspective/customer/finance
```

References:

- are fully-qualified
- are deterministic
- are persistent
- identify a single intended artefact

---

## 3.4 Conversion Rules

A Reference may always be converted into an Address.

An Address may not always be convertible into a unique Reference.

Address resolution may fail.

---

# 4. Registry Resolution Boundary

## 4.1 Boundary Principle

Address resolution occurs in two phases:

```text
Distributed Resolution

↓

RegistryHub

↓

Object Registry Resolution
```

---

## 4.2 Distributed Resolution Space

Distributed resolution is responsible for locating:

```text
Application Type
Node
Sub Node
Registry Boundary
RegistryHub
```

Distributed resolution is hierarchical.

Examples:

```text
chorais

lattice

lattice/a

lattice/a/x
```

Distributed resolution ends once a RegistryHub boundary is located.

---

## 4.3 RegistryHub Resolution Boundary

RegistryHub represents the transition point between:

```text
Topology Resolution
```

and

```text
Object Resolution
```

RegistryHub is therefore the Addressability Boundary.

---

## 4.4 Architectural Consequence

Hierarchy exists only until a RegistryHub is reached.

Hierarchy does not extend into object registries.

---

## 4.5 RegistryHub Evolution Rule

Lattice shall not create an independent registry implementation model.

Lattice shall consume and extend the RegistryHub pattern already established within Chorais.

RegistryHub shall therefore become an ecosystem capability rather than a Chorais-specific implementation concern.

Implementations may refactor RegistryHub to support:

- Multi-topology resolution
- Registry Family ownership
- Distributed registry routing
- Cross-system consumption

provided existing RegistryHub obligations remain satisfied.

---

# 5. Object Registry Model

## 5.1 Flat Registry Principle

Object registries are flat keyed collections.

Examples:

```text
Perspective Registry
Lens Registry
Collection Registry
Persona Registry
```

---

## 5.2 No Internal Tree Requirement

Object registries shall not require hierarchical storage structures.

Example:

```text
customer/finance
```

is a key.

Not a tree.

---

## 5.3 Namespace Interpretation

Namespace separators are part of the key.

Examples:

```text
finance

customer/finance

customer/europe/finance
```

The registry stores all entries as keys.

The registry is not required to understand namespace semantics.

---

## 5.4 Discovery Responsibility

Namespace traversal belongs to discovery.

Namespace traversal does not belong to registry storage.

---

# 6. Registry Key Contract

## 6.1 Key Principle

Registry entries are registered against keys.

Example:

```text
customer/finance
```

---

## 6.2 Uniqueness

The full key must be unique.

Examples:

Valid:

```text
customer/finance

consumer/finance
```

Invalid:

```text
customer/finance

customer/finance
```

---

## 6.3 Unnamespaced Entries

Registries may contain unnamespaced entries.

Example:

```text
finance
```

This remains a valid key.

---

## 6.4 Namespace Depth

Namespace depth is unrestricted.

Examples:

```text
finance

customer/finance

customer/europe/finance

customer/europe/uk/finance
```

All remain valid registry keys.

---

# 7. Address Resolution

## 7.1 Resolution Input

Resolution accepts:

```text
Address
```

and attempts to produce:

```text
Reference
```

---

## 7.2 Resolution Output

Resolution produces one of:

```text
Resolved
NotFound
Unavailable
AccessDenied
Ambiguous
```

---

## 7.3 Resolved

The Address resolved to a single deterministic Reference.

---

## 7.4 NotFound

No matching key exists.

---

## 7.5 Unavailable

The target registry or node cannot currently be reached.

---

## 7.6 AccessDenied

Resolution is prohibited by policy.

---

## 7.7 Ambiguous

Multiple candidate References were identified.

Resolution cannot continue safely.

Implementations must fail closed.

---

# 8. Registry Resolution Strategy

## 8.1 Strategy Principle

Resolution strategy is Registry configuration.

Resolution strategy is not embedded into the Address.

---

## 8.2 Candidate Examples

Possible strategies include:

```text
LocalOnly

LocalPreferred

MeshPreferred

MeshRequired
```

These are implementation policies.

The strategy contract remains intentionally open.

---

# 9. Relationship To Discovery

## 9.1 Discovery Separation

Address resolution and Discovery evaluation are separate operations.

---

## 9.2 Address Cardinality

Addresses expect:

```text
0..1
```

results.

---

## 9.3 Discovery Cardinality

Discovery Expressions expect:

```text
0..n
```

results.

---

## 9.4 Storage Rule

Discovery Expressions shall not be persisted where deterministic References are required.

References remain the canonical persisted form.

---

# 10. Open Decisions Deferred From IA-03

The following decisions are intentionally deferred.

---

## IA-03-O1 Query Grammar

The formal syntax for:

```text
*
**
@
[]
()
```

and other operators.

Future Contract:

```text
IA-04 Query & Discovery Language
```

---

## IA-03-O2 Discovery Evaluation Rules

Formal interpretation of:

```text
Wildcards
Version Selectors
Namespace Traversal
Predicate Filters
```

Future Contract:

```text
IA-04 Query & Discovery Language
```

---

## IA-03-O3 Candidate Selection

Behaviour when discovery returns multiple valid candidates.

Future Contract:

```text
IA-04 Discovery
```

---

## IA-03-O4 Registry Family Federation

Cross-family routing.

Cross-family ownership.

Cross-family visibility.

Future Contract:

```text
IA-05 Registry Federation
```

> **Reconciliation note (ACA-07 D-6, 2026-11-18).** The "Future Contract: IA-05 Registry Federation"
> reference above is stale — the actual IA-05 is Understanding & Evaluation, and registry federation
> was delivered as **IA-09 Registry Federation & Mesh Resolution**. The deferred decision IA-03-O4 is
> owned by IA-09.

---

## IA-03-O5 Locator Schemas

The canonical representation of:

```text
Node
Sub-Node
Mesh
Remote Registry
```

Future Contract:

```text
IA-05 Registry Federation
```

> **Reconciliation note (ACA-07 D-6, 2026-11-18).** The "Future Contract: IA-05 Registry Federation"
> reference above is stale — the actual IA-05 is Understanding & Evaluation. Per Authority Determination
> ACA-07 D-6, ownership of **Locator Schemas, Locator Resolution Boundaries and Mesh Location Semantics**
> is assigned to **IA-09 Registry Federation & Mesh Resolution**. This assignment does not modify the
> ownership boundaries of IA-02 (Reference Semantics), IA-03 (Addressability) or IA-04 (Discovery).

---

# Current Position Summary

```text
Record
    =
    Authoritative State

Reference
    =
    Fully Qualified Identity

Address
    =
    Human Readable Lookup

Discovery Expression
    =
    Search Space Expansion

Hierarchy
    =
    Ends At RegistryHub

RegistryHub
    =
    Addressability Boundary

Object Registries
    =
    Flat Keyed Collections

Namespaces
    =
    Key Convention

Resolution
    =
    Address → Reference → Record
```

## IA-03 Findings

### IA-03.1

Records, References, Addresses and Discovery Expressions are distinct architectural concepts.

### IA-03.2

References are canonical, deterministic and persistent.

### IA-03.3

Addresses are human-readable lookup constructs requiring resolution.

### IA-03.4

Discovery Expressions are evaluated rather than resolved.

### IA-03.5

RegistryHub forms the architectural boundary between distributed topology resolution and local object resolution.

### IA-03.6

Hierarchy exists only until a RegistryHub boundary is reached.

### IA-03.7

Object registries are flat keyed collections and do not require internal tree structures.

### IA-03.8

Namespace semantics belong to discovery and query evaluation rather than registry storage.

### IA-03.9

Lattice shall consume and evolve the RegistryHub model rather than create an independent registry architecture.

### IA-03.10

Future registry federation concerns consume IA-03 addressability semantics rather than define them.
# ECOS-F Shared Understanding

# IA-04 - Query & Discovery Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define the query and discovery contract used throughout ECOS-F.

This contract establishes:

- Query semantics
- Discovery semantics
- Query document structure
- Output scopes
- Evaluation contexts
- Filter semantics
- Registry discovery behaviour
- Knowledge query behaviour
- Intrinsic fields
- Computed fields
- Shadow fields

This contract does not define:

- Query pipelines
- Query variables
- Query joins
- Query scripting
- Query workflow orchestration
- Registry federation
- Mesh routing
- Candidate selection heuristics

These remain separate concerns.

---

# 1. Foundational Principles

## 1.1 Query Principle

Queries describe:

```text
Search Space
+
Evaluation Rules
+
Output Expectations
```

Queries do not describe execution workflows.

---

## 1.2 Discovery Principle

Discovery is Query.

Discovery and Query share the same document structure.

The distinction is the target provider and result cardinality.

---

## 1.3 Non-Procedural Principle

Queries are declarative.

Queries must not contain:

- Variables
- Assignments
- Pipelines
- Control flow
- Sequential execution blocks

---

## 1.4 No Query Chaining

Queries execute independently.

Query outputs shall not be named and reused within subsequent query sections.

Examples explicitly excluded:

```text
INTO
LET
VAR
WITH
PIPELINE
```

---

# 2. Query Document

## 2.1 Canonical Structure

```yaml
from:
  - perspective://customer/*

using:
  - perspective://finance

where:
  - lifecycle=active

sort:
  - created desc

limit: 100

as: references
```

---

## 2.2 Query Sections

Supported sections:

```text
FROM
USING
WHERE
SORT
LIMIT
AS
```

Additional sections require explicit architecture approval.

---

# 3. FROM

## 3.1 Purpose

FROM defines the query search space.

---

## 3.2 Registry Discovery Examples

```yaml
from:
  - chorais://personas/core/*
```

```yaml
from:
  - plugins://com.somewhere/*
```

---

## 3.3 Knowledge Query Examples

```yaml
from:
  - assertion://**
```

```yaml
from:
  - engram://**
```

---

# 4. USING

## 4.1 Purpose

USING defines evaluation context.

---

## 4.2 Evaluation Context

Some fields are not directly stored properties.

Their values depend upon:

- Perspective
- Lens
- Time
- Viewer
- Context

---

## 4.3 Example

```yaml
using:
  - perspective://finance
```

This context may influence:

```text
Confidence
Trust
Maturity
Importance
Priority
```

and other computed fields.

---

## 4.4 Optionality

Queries that operate only on intrinsic fields do not require a USING context.

---

# 5. WHERE

## 5.1 Purpose

WHERE defines filter criteria.

---

## 5.2 Conjunctive Semantics

All filters are conjunctive.

Each filter further narrows the candidate set.

Conceptually:

```text
Candidate Set

↓

Filter 1

↓

Filter 2

↓

Filter 3

↓

Result
```

---

## 5.3 Boolean Operators

Explicit AND and OR operators are not part of Version 1.

Boolean expression parsing is intentionally excluded.

---

# 6. Filter Operators

## 6.1 Equality

```text
=
!=
```

Examples:

```text
lifecycle=active
```

```text
owner!=finance
```

---

## 6.2 Numeric Comparison

```text
>
>=

<
<=
```

Examples:

```text
confidence>0.7
```

```text
maturity>=0.8
```

---

## 6.3 String Operators

### Contains

```text
~=
```

Example:

```text
name~=finance
```

---

### Starts With

```text
^=
```

Example:

```text
namespace^=customer/
```

---

### Ends With

```text
$=
```

Example:

```text
name$=/finance
```

---

## 6.4 Set Membership

```text
in
```

Example:

```text
id in [id1,id2,id3]
```

---

# 7. Field Types

## 7.1 Purpose

Queries operate against four field classes.

- Intrinsic Fields
- Computed Fields
- Canonical Query Fields
- Query Projections

---

# 8. Intrinsic Fields

## 8.1 Definition

Intrinsic Fields are authoritative properties owned directly by the Record Envelope.

Examples:

```text
id
type
created
modified
version
lifecycle
storageClass
```

---

## 8.2 Characteristics

Intrinsic Fields:

- require no payload hydration
- require no evaluation context
- are directly queryable

---

# 9. Computed Fields

## 9.1 Definition

Computed Fields require evaluation.

Their values are context-sensitive.

---

## 9.2 Examples

Examples include:

```text
confidence
trust
maturity
importance
priority
```

---

## 9.3 Evaluation Context Requirement

Computed Fields may require:

```text
Perspective
Lens
Viewer
Time
```

to evaluate.

---

## 9.4 Query Rule

Queries against Computed Fields must provide an Evaluation Context when required.

Example:

```yaml
using:
  - perspective://finance
```

---

# 10. Canonical Query Fields

## 10.1 Purpose

Canonical Query Fields expose domain-relevant
knowledge concepts in a uniform query surface.

Canonical Query Fields bridge knowledge semantics
and efficient query execution.

---

## 10.2 Characteristics

Canonical Query Fields:

- are provider independent
- are queryable
- are derived from authoritative payloads
- may be projected by implementations
- do not replace payload authority

---

## 10.3 Assertion Examples

Assertion Query Fields may include:

subject
verb
object
source

---

## 10.4 Relationship Examples

Relationship Query Fields may include:

sourceReference
relationshipType
targetReference

---

## 10.5 Perspective Examples

Perspective Query Fields may include:

name
owner
scope

---

## 10.6 Query Behaviour

Canonical Query Fields shall be queryable
without requiring full payload hydration
where practical.

Implementations remain free to determine
how this capability is realised.


# 11. Query Projections

## 11.1 Purpose

Query Projections provide efficient access to
Canonical Query Fields and other query-relevant
data without requiring full payload hydration.

---

## 11.2 Architectural Rule

Query Projections are implementation-specific.

The Query Contract defines what may be queried.

Providers define how querying is realised.

---

## 11.3 Authority Rule

Query Projections are not authoritative.

Payload remains authoritative.

Query Projections must be regenerated whenever
their source data changes.

---

## 11.4 Use Cases

Examples:

```text
author
namespace
category
owner

subject
verb
object
source

sourceReference
targetReference
relationshipType
```

where:

- frequent filtering is expected
- full payload hydration is expensive

---

## 11.5 Architectural Role

Shadow Fields are:

```text
Projection
```

not:

```text
Index
```

---

# Optional Lightweight Projection Representation

### Important

The following representation is advisory.

Providers may instead use:

- Database Columns
- Generated Columns
- Projection Tables
- Secondary Indexes
- Dedicated Projection Stores

where appropriate.

For example, a PostgreSQL implementation
may expose Canonical Query Fields directly
through table structures and therefore
require no serialised projection format.

## 11.6 Purpose

Shadow Fields must remain lightweight.

Implementations must avoid payload duplication.

---

## 11.7 Preferred Representation

Recommended format:

```text
author=Bob Smith;
namespace=customer;
category=finance;
```

---

## 11.8 Characteristics

This representation:

- is language agnostic
- is serialisable
- is compact
- is easy to parse
- avoids full JSON overhead

---

# 12. Shadow Field Escaping

## 12.1 Escape Character

The backslash (`\`) is the canonical escape character.

---

## 12.2 Escaped Characters

Examples:

```text
\;
\=
\\
```

---

## 12.3 Example

Value:

```text
Smith; Jones
```

Stored as:

```text
author=Smith\; Jones;
```

---

Value:

```text
name=value
```

Stored as:

```text
text=name\=value;
```

---

## 12.4 Parsing Rule

Implementations must process escapes prior to key-value extraction.

---

# 13. SORT

## 13.1 Purpose

Defines result ordering.

---

## 13.2 Example

```yaml
sort:
  - created desc
  - confidence asc
```

---

## 13.3 Multi-Level Sorting

Multiple sort statements are applied in sequence.

---

# 14. LIMIT

## 14.1 Purpose

Constrains result size.

---

## 14.2 Example

```yaml
limit: 100
```

---

## 14.3 Implementation Independence

Implementations may use:

- cursor paging
- offset paging
- continuation tokens
- streaming

internally.

---

# 15. Output Scopes

## 15.1 Purpose

AS controls query materialisation.

---

## 15.2 Count

```yaml
as: count
```

Returns:

```text
Integer
```

only.

---

## 15.3 Ids

```yaml
as: ids
```

Returns:

```text
RecordId collection
```

---

## 15.4 References

```yaml
as: references
```

Returns:

```text
Reference collection
```

---

## 15.5 Headers

```yaml
as: headers
```

Returns:

```text
Envelope info
without payload
```

---

## 15.6 Records

```yaml
as: records
```

Returns:

```text
Full record structures
```

---

## 15.7 Payloads

```yaml
as: payloads
```

Returns:

```text
Payload content only
```

---

## 15.8 Hydrated

```yaml
as: hydrated
```

Returns:

```text
Runtime-hydrated object models
```

---

# 16. Registry Discovery

## 16.1 Query Model

Registry queries use the same Query Document model.

---

## 16.2 Registry Filters

Registry providers evaluate:

```text
Key
Namespace
Version
Author
Category
```

and other metadata they expose.

---

## 16.3 Registry Semantics

Registry queries do not evaluate payload semantics.

---

# 17. Knowledge Queries

## 17.1 Query Model

Knowledge queries use the same Query Document structure.

---

## 17.2 Knowledge Semantics

Knowledge queries may evaluate:

- Intrinsic Fields
- Computed Fields
- Canonical Query Fields
- Payload Data

with Query Projections used by providers
where appropriate to avoid unnecessary
payload hydration.

(subject to provider capabilities.)

---

# 18. Query Capability Advertisement

## 18.1 Purpose

Providers expose supported query capabilities.

---

## 18.2 Examples

Registry Provider:

```text
author
version
namespace
```

---

Perspective Provider:

```text
owner
scope
tags
```

---

Assertion Provider:

```text
confidence
evidence
lifecycle
```

---

## 18.3 Validation

Queries using unsupported fields shall fail validation.

---

# 19. Explicit Non-Goals

Version 1 intentionally excludes:

```text
JOIN
UNION
LET
INTO
PIPELINE
SCRIPTING
VARIABLES
SUBQUERIES
WORKFLOWS
QUERY REUSE
```

These are outside the scope of ECOS-F query semantics.

---

# Current Position Summary

```text
Discovery
    =
    Query

Query
    =
    Document

Filters
    =
    Conjunctive

Intrinsic Fields
    =
    Native Record Properties

Computed Fields
    =
    Evaluation Dependent

Canonical Query Fields
    =
    Knowledge Query Surface

Query Projections
    =
    Provider Optimisation Surface

Payload
    =
    Authoritative

Queries
    =
    Declarative

Query Chaining
    =
    Prohibited
```

## IA-04 Findings

### IA-04.1

Discovery and Query share a common document model.

### IA-04.2

Queries are declarative and non-procedural.

### IA-04.3

Queries execute independently and do not support pipeline construction.

### IA-04.4

Queryable fields are categorised as:

- Intrinsic Fields
- Computed Fields
- Canonical Query Fields

### IA-04.5

Computed Fields may require Perspective-based evaluation contexts.

### IA-04.6

Canonical Query Fields expose domain-level knowledge concepts for efficient querying.

### IA-04.7

Query Projections are implementation-specific optimisation surfaces and do not form part of canonical record authority.

### IA-04.8

Providers may realise Query Projections through columns, indexes, generated metadata, lightweight serialisations or projection stores.


### IA-04.9

Registry discovery and knowledge querying use the same Query Document Contract while exposing different field capabilities.

### IA-04.10

Output scopes explicitly control result materialisation and retrieval cost.
# ECOS-F Shared Understanding

# IA-05 - Understanding & Evaluation Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define the runtime execution model used to transform Knowledge into Understanding.

This contract establishes:

- Understanding execution flow
- Understanding Working Sets
- Perspective participation
- Lens participation
- Knowledge reattribution
- Understanding Provider responsibilities
- Understanding Result contracts
- Engram construction boundaries
- Multi-result understanding
- Understanding Signals
- Non-mutation rules

This contract does not define:

- Perspective definitions
- Lens definitions
- Assertion structure
- Engram structure
- Registry storage
- Persistence
- Governance disposition
- Stimulus policy evaluation

These remain owned by existing Shared Understanding documents and later implementation contracts.

---

# 1. Foundational Principles

## 1.1 Understanding Principle

Understanding is a process.

Understanding is not:

- Knowledge
- A Record
- An Assertion
- A Relationship
- An Engram

Understanding is a governed execution process operating over existing Knowledge.

---

## 1.2 Architectural Triad

The architecture distinguishes:

```text
Assertions
    =
    What is known

Perspective
    =
    Why understanding occurs

Lens
    =
    How understanding occurs

Engram
    =
    What is understood
```

---

## 1.3 Understanding Output Principle

Understanding never produces Knowledge directly.

Understanding produces:

```text
Understanding Results
Understanding Candidates
Understanding Signals
```

from which Engrams may subsequently be constructed.

---

# 2. Understanding Runtime Model

## 2.1 Understanding Flow

```text
Knowledge Inputs

↓

Perspective

↓

Initial Working Set

↓

Lens Chain

↓

Reattribution

↓

Selection Strategy

↓

Provider Input Package

↓

Understanding Provider

↓

Understanding Result

↓

Engram Construction

↓

Engram Candidate

↓

Lattice Core

↓

Persistence / Governance
```

---

## 2.2 Understanding Event

An Understanding Event represents a specific execution instance of Understanding.

It combines:

```text
Inputs
Perspective
Lens Chain
Reasoning Goal
Strategy
Provider
```

and produces:

```text
Understanding Results
Understanding Candidates
Understanding Signals
```

---

## 2.3 Understanding Event Identity

An Understanding Event is an execution artefact.

It is not:

```text
Registry Artefact
Knowledge Artefact
Governance Artefact
```

---

# 3. Perspective Participation

## 3.1 Perspective Role

Perspective defines:

```text
Why understanding occurs.
```

---

## 3.2 Selection Role

Perspective primarily influences:

```text
Knowledge Selection
```

rather than Understanding execution itself.

---

## 3.3 Perspective Behaviour

A Perspective may:

- Include knowledge
- Exclude knowledge
- Prioritise domains
- Establish understanding intent

A Perspective does not directly modify Assertions, Relationships or Engrams.

---

# 4. Lens Participation

## 4.1 Lens Role

Lenses define:

```text
How understanding occurs.
```

---

## 4.2 Lens Chain

A Perspective assembles one or more Lenses into an ordered Lens Chain.

Order forms part of understanding behaviour.

Examples:

```text
Family → Travel
```

and

```text
Travel → Family
```

are valid but distinct understandings.

---

## 4.3 Lens Behaviour

A Lens receives:

```text
Understanding Working Set
```

and emits:

```text
Reattributed Understanding Working Set
```

---

## 4.4 Lens Output

Lenses may adjust:

```text
Relevance
Visibility
Priority
Interpretive Weight
Narrative Importance
Relationship Interest
```

within the Understanding Working Set.

---

# 5. Knowledge Reattribution Principle

## 5.1 Core Principle

Lenses do not mutate Knowledge.

Lenses create a temporary interpretive context.

---

## 5.2 Interpretive Context Principle

Understanding operates by creating a temporary viewpoint over Knowledge Artefacts.

Knowledge Artefacts remain unchanged.

Perspective and Lens Chains affect:

```text
How Knowledge is viewed
```

not:

```text
What Knowledge is
```

---

## 5.3 Lens Analogy

A Lens behaves similarly to:

```text
Colour Filters
Prisms
Fish-Eye Lenses
```

which alter observation without altering reality.

---

# 6. Understanding Working Set

## 6.1 Purpose

The Understanding Working Set is the execution surface over which Lenses operate.

---

## 6.2 Working Set Characteristics

The Understanding Working Set:

```text
is temporary
is execution-scoped
is non-authoritative
is reconstructable
```

---

## 6.3 Working Set Contents

The Working Set contains references to:

```text
Assertions
Relationships
Engrams
Relationship Assertions
```

alongside Understanding attribution state.

---

## 6.4 Working Set State

Examples include:

```text
Relevance
Priority
Visibility
Interpretive Weight
Narrative Importance
Selection Eligibility
```

---

## 6.5 Non-Knowledge Rule

The Understanding Working Set shall not modify:

```text
Assertions
Relationships
Engrams
Confidence
Trust
```

directly.

---

# 7. Selection Strategy

## 7.1 Purpose

Selection Strategy determines which knowledge enters Provider execution.

---

## 7.2 Runtime Ownership

Selection Strategy is owned by the runtime.

Selection Strategy is not owned by the Understanding Provider.

---

## 7.3 Selection Behaviour

Selection may use:

```text
Top N
Weighted Selection
Priority Selection
Window Selection
```

or other future strategies.

---

## 7.4 Provider Boundary

The Understanding Provider receives only the selected subset.

It does not determine selection.

---

# 8. Understanding Provider Contract

## 8.1 Purpose

The Understanding Provider performs synthesis.

---

## 8.2 Provider Input Package

The Provider receives:

```text
Reasoning Goal
Understanding Strategy
Perspective
Lens Chain Identity
Selected Knowledge
Understanding Context
System Prompt
```

---

## 8.3 Provider Scope

The Provider may:

```text
Interpret
Explain
Connect
Summarise
Synthesize
```

knowledge.

---

## 8.4 Provider Restrictions

The Provider shall not:

```text
Persist Knowledge
Persist Engrams
Mutate Lattice
Mutate Assertions
Mutate Relationships
```

---

# 9. Understanding Result

## 9.1 Purpose

The Understanding Result is the output of Provider execution.

---

## 9.2 Structured Result Requirement

Understanding Results must be structured.

Narrative-only results are insufficient.

The result must be ingestible by the Understanding Runtime.

---

## 9.3 Understanding Result Structure

```text
Understanding Result

├─ Interpretation
├─ Explanation

├─ Understanding Candidates
│    ├─ Assertion Candidates
│    ├─ Relationship Candidates
│    └─ Metadata Candidates

├─ Understanding Signals

├─ Attribution References

└─ Provider Metadata
```

---

## 9.4 Interpretation

Interpretation contains the Understanding narrative produced by synthesis.

---

## 9.5 Explanation

Explanation contains supporting reasoning and explanatory context.

---

## 9.6 Attribution References

Understanding Results should identify:

```text
Supporting Assertions
Supporting Relationships
Supporting Engrams
```

used during synthesis.

---

# 10. Understanding Candidates

## 10.1 Purpose

Candidates represent possible future knowledge.

---

## 10.2 Candidate Types

Examples include:

```text
Assertion Candidates
Relationship Candidates
Metadata Candidates
Classification Candidates
```

---

## 10.3 Candidate Behaviour

Candidates are proposals.

Candidates do not automatically become Knowledge.

---

# 11. Understanding Signals

## 11.1 Purpose

Signals describe observations about understanding execution.

---

## 11.2 Signal Principle

Signals describe utilisation.

Signals do not directly modify Knowledge.

---

## 11.3 Example Signals

Examples include:

```text
AssertionSelected
AssertionUsed
AssertionCentralToInterpretation

RelationshipUsed
RelationshipCentralToInterpretation

EngramReferenced
EngramExpanded

CoOccurrenceObserved

InterpretationSupport
```

---

## 11.4 Signal Semantics

Signals express:

```text
Usage
Prominence
Reference
Co-occurrence
Attribution
```

not:

```text
Mutation
```

---

# 12. Understanding Non-Mutation Principle

## 12.1 Core Principle

Understanding never directly mutates:

```text
Assertions
Relationships
Engrams
Confidence
Trust
Decay
Relationship Strength
Preference Values
```

---

## 12.2 Signal Boundary

Understanding emits Signals.

Signals may subsequently be evaluated by external policy systems.

---

## 12.3 Stimulus Boundary

Interpretation of Signals belongs to:

```text
Stimulus surfaces
Policy engines
Governance processes
```

not Understanding.

---

# 13. Engram Construction

## 13.1 Purpose

Engram Construction transforms Understanding Results into Engram Candidates.

---

## 13.2 Engram Inputs

Engram construction consumes:

```text
Understanding Results
Understanding Event
Source Knowledge
Perspective Information
Lens Information
```

---

## 13.3 Engram Construction Responsibilities

Examples include:

```text
Provenance Generation
Attribution Generation
Lineage Generation
Source Knowledge Recording
Provider Recording
```

---

## 13.4 Ownership

Engram construction is distinct from Understanding synthesis.

---

# 14. Understanding Result Is Not Engram

## 14.1 Core Principle

An Understanding Result is not an Engram.

---

## 14.2 Distinction

Understanding Result:

```text
Transient
Execution Scoped
Synthesis Output
```

Engram:

```text
Persistent
Understanding Artefact
Knowledge Referencing
```

---

# 15. Multi-Result Understanding

## 15.1 Future Compatibility Principle

The architecture explicitly permits Engrams constructed from multiple Understanding Results.

---

## 15.2 Example

```text
Understanding Result A
    Family Perspective

+

Understanding Result B
    Finance Perspective

+

Understanding Result C
    Governance Perspective

↓

Single Engram
```

---

## 15.3 Architectural Consequence

Understanding synthesis remains unchanged.

Aggregation occurs during Engram construction.

---

# 16. Provider Provenance

## 16.1 Provider Recording

Provider metadata should be captured.

Examples include:

```text
Provider
Model
Version
Timestamp
Execution Characteristics
```

---

## 16.2 Purpose

Provider provenance supports:

```text
Audit
Explanation
Historical Reconstruction
```

---

## 16.3 Non-Dependency Principle

Provider availability is not required for future reconstruction.

Provider metadata is informative rather than authoritative.

---

# 17. Relationship To Lattice Core

## 17.1 Ownership Boundary

Understanding creates:

```text
Understanding Results
Candidates
Signals
Engram Candidates
```

---

## 17.2 Lattice Core Responsibilities

Lattice Core owns:

```text
Validation
Persistence
Governance
Materialisation
Lifecycle
Reference Resolution
```

---

## 17.3 Persistence Principle

Understanding generates.

Lattice persists.

---

# Current Position Summary

```text
Perspective
    =
    Why Understanding Occurs

Lens
    =
    How Understanding Occurs

Working Set
    =
    Temporary Interpretive Context

Understanding
    =
    Synthesis Process

Understanding Result
    =
    Structured Synthesis Output

Engram
    =
    Persistent Understanding Artefact

Signals
    =
    Observations

Candidates
    =
    Proposed Knowledge

Understanding
    =
    Non-Mutating
```

# IA-05 Findings

### IA-05.1

Understanding operates on an Understanding Working Set rather than directly modifying Knowledge Artefacts.

### IA-05.2

Perspective influences Knowledge selection.

### IA-05.3

Lens Chains perform temporary Knowledge reattribution.

### IA-05.4

Knowledge remains unchanged throughout Understanding execution.

### IA-05.5

The Understanding Provider consumes selected knowledge and context supplied by the runtime.

### IA-05.6

Understanding Results are structured execution artefacts.

### IA-05.7

Understanding Results and Engrams are distinct architectural concepts.

### IA-05.8

Understanding may generate Candidates and Signals but does not directly mutate Knowledge.

### IA-05.9

Signals describe utilisation and attribution rather than mutations.

### IA-05.10

Engram construction is an architectural stage separate from Understanding synthesis.

### IA-05.11

The architecture explicitly permits future multi-result Understanding and Engram aggregation.

### IA-05-O1

Formal Understanding Result schema remains implementation-defined.

### IA-05-O2

The full Understanding Signal catalogue remains open.

### IA-05-O3

Engram Builder implementation structure remains open.

### IA-05-O4

Provider-specific execution characteristics remain implementation-defined.


# Acceptance Criteria

## IA-05-AC1 - Understanding Working Set

The implementation shall provide an Understanding Working Set capable of:

- Referencing Assertions
- Referencing Relationships
- Referencing Relationship Assertions
- Referencing Engrams
- Storing temporary understanding attribution state

The Working Set shall be execution-scoped and non-persistent.

---

## IA-05-AC2 - Knowledge Reattribution

A Lens Chain shall operate over the Understanding Working Set rather than directly modifying Knowledge Artefacts.

A Lens shall be capable of adjusting:

- Relevance
- Priority
- Visibility
- Interpretive Weight
- Narrative Importance

without mutating underlying Assertions, Relationships or Engrams.

---

## IA-05-AC3 - Perspective Driven Selection

A Perspective shall influence initial Knowledge selection.

Implementations shall demonstrate that different Perspectives may legitimately produce different Working Sets from the same underlying Knowledge Fabric.

---

## IA-05-AC4 - Runtime Owned Selection

The runtime shall determine the final Provider Input Package.

The Understanding Provider shall not determine:

- Working Set membership
- Knowledge selection
- Lens execution
- Knowledge prioritisation

---

## IA-05-AC5 - Provider Contract

An Understanding Provider shall accept:

- Selected Knowledge
- Understanding Context
- Perspective
- Reasoning Goal
- Understanding Strategy

and return a structured Understanding Result.

---

## IA-05-AC6 - Structured Understanding Result

Understanding Results shall be machine-readable and suitable for ingestion by Engram Construction.

Narrative-only outputs shall not satisfy this requirement.

The Understanding Result shall support:

- Interpretation
- Explanation
- Understanding Candidates
- Understanding Signals
- Attribution References
- Provider Metadata

---

## IA-05-AC7 - Attribution Preservation

Understanding Results shall preserve references to supporting Knowledge Artefacts.

Implementations shall be able to identify:

- Supporting Assertions
- Supporting Relationships
- Supporting Engrams

for generated interpretations and candidates.

---

## IA-05-AC8 - Engram Construction Boundary

Understanding Results and Engrams shall remain distinct architectural concepts.

Implementations shall demonstrate a separate Engram Construction stage.

The Understanding Provider shall not directly create persisted Engrams.

---

## IA-05-AC9 - Non-Mutation Principle

Understanding execution shall not directly mutate:

- Assertions
- Relationships
- Engrams
- Confidence values
- Trust values
- Relationship strengths
- Decay values
- Preference values

during Understanding execution.

---

## IA-05-AC10 - Signal Generation

An Understanding Event shall emit Understanding Signals describing execution behaviour.

Implementations shall demonstrate emission of signals for:

- Knowledge usage
- Knowledge prominence
- Relationship usage
- Attribution
- Co-occurrence

or equivalent categories.

---

## IA-05-AC11 - Signal Isolation

Understanding Signals shall not directly modify Knowledge Artefacts.

Signal interpretation and mutation decisions shall occur outside the Understanding subsystem.

---

## IA-05-AC12 - Multi-Result Compatibility

The architecture shall support future aggregation of multiple Understanding Results into a single Engram.

Implementations need not provide aggregation initially, but the Understanding Result and Engram Construction contracts shall not prevent this capability.

---

## IA-05-AC13 - Provider Provenance

Provider execution metadata shall be recorded as part of Understanding Result provenance.

Metadata should include:

- Provider identity
- Model identity
- Version information where available
- Execution timestamp

where such information can reasonably be obtained.

---

## IA-05-AC14 - Reconstructability

An Understanding Event shall retain sufficient information to allow:

- Understanding review
- Attribution review
- Provenance inspection
- Engram lineage analysis

without requiring direct mutation of source Knowledge Artefacts.

---

## IA-05-AC15 - Separation of Responsibilities

Implementations shall demonstrate the following responsibility boundaries:

Understanding:
    Creates Understanding Results,
    Candidates and Signals

Engram Construction:
    Creates Engram Candidates

Lattice Core:
    Validates, governs and persists artefacts

No subsystem shall assume responsibilities allocated to another subsystem by this contract.


## IA-05-AC16 - Interpretive Context Principle

Implementations shall demonstrate that Perspectives and Lens Chains alter interpretation rather than underlying Knowledge.

Given the same set of Knowledge Artefacts:

- Different Perspectives may produce different valid Understanding Results.
- Different Lens Chains may produce different valid Understanding Results.
- Source Knowledge shall remain unchanged throughout execution.

This behaviour is considered a fundamental characteristic of Understanding within ECOS-F.lets
# ECOS-F Shared Understanding

# IA-06 - Stimulus Surface Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how observations enter, traverse and are exposed within the Lattice ecosystem.

This contract establishes:

- Stimulus Events
- Stimulus Event hierarchy
- Stimulus emission
- Stimulus observation
- Stimulus sources
- Stimulus categories
- Stimulus delivery expectations

This contract explicitly excludes:

- Aggregation
- Evolution State
- Evolution Evidence
- Evolution Candidates
- Pattern Analysis

This contract intentionally does not define:

- Knowledge Evolution
- Confidence mutation
- Trust mutation
- Relationship strengthening policies
- Decay policies
- Maturity policies
- Governance decisions
- Knowledge mutation

These concerns belong to IA-07 Knowledge Evolution.

---

# 1. Foundational Principles

## 1.1 Observation Principle

Stimulus records that something occurred.

Stimulus does not determine what that occurrence means.

---

## 1.2 Observation Before Meaning

Stimulus owns:

```text
What happened
```

Stimulus does not own:

```text
Why it matters
```

---

## 1.3 Lattice Scope Principle

This contract defines Stimulus behaviour for Lattice only.

It does not define:

```text
Chorais Event Models
Scena Event Models
Platform Event Convergence
```

Future convergence remains an explicit future concern.

---

# 2. Stimulus Surface

## 2.1 Purpose

The Stimulus Surface provides an observation layer over Lattice activity.

---

## 2.2 Responsibilities

The Stimulus Surface is responsible for:

```text
Event Acceptance
Event Observation
Event Publication
Event Exposure
```


Aggregation and evolution-oriented state
management belong to Knowledge Evolution
(IA-07) and are explicitly outside the
scope of the Stimulus Surface. 

---

## 2.3 Non-Responsibilities

The Stimulus Surface does not perform:

```text
Knowledge Mutation
Confidence Evaluation
Trust Evaluation
Decay Evaluation
Governance Evaluation
```

---

# 3. Stimulus Event Principles

## 3.1 Stimulus Event

A Stimulus Event is an immutable observation.

---

## 3.2 Immutability Principle

Stimulus Events shall not be modified after emission.

Additional information shall be represented as:

```text
New Stimulus Events
Derived Stimulus Events
```

rather than mutation of existing events.

---

## 3.3 Observation Principle

Stimulus Events record:

```text
The occurrence of an observation
```

They do not represent:

```text
Knowledge
Truth
Authority
Governance
```

---

# 4. Stimulus Event Contract

## 4.1 Canonical Structure

```text
Stimulus Event

├─ Event Id
├─ Event Type
├─ Event Category
├─ Source
├─ Subjects[]
├─ Timestamp
├─ Context
├─ Magnitude (Optional)
├─ Metadata
└─ Provenance
```

---

## 4.2 Subjects

Stimulus Events may reference one or more subjects.

Examples:

```text
Assertion

Relationship

Relationship Assertion

Engram
```

---

## 4.3 Multiple Subject Support

Multiple subjects are first-class behaviour.

Example:

```text
CoOccurrenceObserved

Subjects:
    Assertion A
    Assertion B
```

---

## 4.4 Magnitude

Stimulus Events may optionally carry:

```text
Magnitude
```

representing:

```text
Contribution
Prominence
Intensity
Weight
```

as observed by the emitter.

Magnitude shall not be interpreted by the Stimulus Surface.

---

# 5. Stimulus Categories

## 5.1 Purpose

Stimulus Categories group related event families.

---

## 5.2 Usage Category

Examples:

```text
AssertionUsed
AssertionRetrieved
RelationshipReferenced
EngramReferenced
```

---

## 5.3 Interpretation Category

Examples:

```text
AssertionSelected
AssertionCentralToInterpretation
RelationshipCentralToInterpretation
InterpretationSupport
CoOccurrenceObserved
```

---

## 5.4 Lifecycle Category

Examples:

```text
EngramMaterialised
EngramRehydrated
EngramArchived
KnowledgeReviewed
```

---

## 5.5 Review Category

Examples:

```text
Challenged
Corroborated
Reviewed
```

---

## 5.6 Evolution Category

Reserved for future Knowledge Evolution integration.

Ownership remains IA-07.

---

# 6. Stimulus Event Hierarchy

## 6.1 Base Event

All stimulus events derive from:

```text
StimulusEvent
```

---

## 6.2 Derived Event Families

Examples:

```text
UsageStimulusEvent

InterpretationStimulusEvent

LifecycleStimulusEvent

ReviewStimulusEvent
```

---

## 6.3 Extensibility

Additional event families may be introduced without modification of the base contract.

---

# 7. Stimulus Sources

## 7.1 Source Principle

Stimulus Sources emit observations.

Stimulus Sources should not depend upon the existence of the Stimulus Surface.

---

## 7.2 Decoupling Principle

Emitters describe observations.

The Stimulus Surface consumes observations.

Neither side shall require intimate knowledge of the other.

---

## 7.3 Typical Sources

Examples include:

```text
Understanding Runtime

Query Runtime

Discovery Runtime

Lifecycle Runtime

Relationship Runtime

Engram Runtime
```

---

# 8. Understanding Runtime Integration

## 8.1 Purpose

Understanding is a major producer of Stimulus Events.

---

## 8.2 Understanding Emitters

Examples:

```text
AssertionSelected

AssertionCentralToInterpretation

RelationshipUsed

RelationshipCentralToInterpretation

InterpretationSupport

CoOccurrenceObserved
```

---

## 8.3 IA-05 Connection

Understanding Signals defined in IA-05 are emitted through the Stimulus Surface.

---

# 9. Event Delivery Model

## 9.1 Advisory Observation Principle

Stimulus Events represent observations.

They do not represent authoritative state transitions.

---

## 9.2 Reliability Principle

The architecture shall not assume guaranteed delivery of Stimulus Events.

---

## 9.3 Loss Tolerance Principle

Stimulus processing shall tolerate:

```text
Missed Events
Delayed Events
Duplicated Events
```

without compromising Knowledge correctness.

---

## 9.4 Knowledge Independence

Knowledge validity shall never depend upon successful Stimulus delivery.


---

## 9.5 Durability Principle

The Stimulus Surface provides no architectural guarantee regarding retention or persistence of Stimulus Events.

Stimulus Events may be transient.

Consumers requiring durability are responsible for their own persistence strategies.

Examples include:

```text
Evolution State
Evolution Evidence
Evolution Candidates
```

which remain outside the ownership of the Stimulus Surface.

---

# 10. Evolution Boundary

## 10.1 Purpose

Stimulus Events may be consumed by Knowledge Evolution.

The Stimulus Surface does not perform aggregation, persistence or pattern evaluation.

---

## 10.2 Consumption Principle

Consumers may observe, retain, aggregate or discard Stimulus Events according to their own requirements.

The Stimulus Surface remains agnostic to these behaviours.

---

## 10.3 Ownership Boundary

Examples of concerns owned by Knowledge Evolution include:

```text
Aggregation
Usage Tracking
Challenge Tracking
Corroboration Tracking
Evolution State
Evolution Evidence
Evolution Candidates
```

---

## 10.4 Separation Principle

The Stimulus Surface records observations.

Knowledge Evolution interprets observations.

---

# 11. Observation vs Evolution Boundary

## 11.1 Core Principle

The Stimulus Surface stops at observation.

---

## 11.2 Ownership Boundary

Stimulus owns:

```text
Observation
Publication
Exposure
```

Knowledge Evolution owns:

Aggregation
Interpretation
Reinforcement
Decay
Maturity
Confidence Evolution
Trust Evolution
Evolution State
Evolution Evidence
Evolution Candidates

> **Reconciliation note (ACA-07 D-2, 2026-11-18).** Maturity appears in the list above under
> Knowledge Evolution, but per Authority Determination ACA-07 D-2, Maturity is owned by Engram
> Lifecycle & Maturity (IA-08), which is authoritative for Maturity and Dissonance. Knowledge
> Evolution may provide Evidence, Signals and Inputs to Maturity evaluation only, and shall not own
> Maturity. IA-07 has been reconciled accordingly; this note records the correction here.

---

## 11.3 Explicit Separation

Stimulus Events shall not directly modify:

```text
Assertions
Relationships
Engrams
Confidence
Trust
Maturity
```

---

# 12. Future Compatibility

## 12.1 Extensibility Principle

Additional Stimulus Categories and Event Families may be introduced without revising the base event contract.

---

## 12.2 Cross-System Considerations

Potential future platform-wide event convergence remains explicitly outside the scope of IA-06.

---

# Current Position Summary

```text
Stimulus
    =
    Observation

Stimulus Event
    =
    Immutable Observation

Stimulus Source
    =
    Observation Producer

Stimulus Surface
    =
    Observation Layer

Aggregation
    =
    Evolution Concern

Stimulus Surface
    =
    Observation Only
    
Meaning
    =
    Not Owned By Stimulus

Knowledge Evolution
    =
    Separate Concern
```

# IA-06 Findings

### IA-06.1

Stimulus Events are immutable observations.

### IA-06.2

Stimulus Events may reference one or more subjects.

### IA-06.3

Stimulus Events may optionally contain Magnitude information.

### IA-06.4

Stimulus Categories organise event families without affecting event semantics.

### IA-06.5

Understanding Runtime is a first-class Stimulus emitter.

### IA-06.6

Stimulus delivery is advisory and loss tolerant.

### IA-06.7

Aggregation, correlation and pattern analysis are owned by Knowledge Evolution and not the Stimulus Surface.

### IA-06.8

Knowledge correctness does not depend upon Stimulus delivery.

### IA-06.9

Stimulus ownership ends at observation.

### IA-06.10

Interpretation of Stimulus Events belongs to Knowledge Evolution and not the Stimulus Surface.

### IA-06.11

The Stimulus Surface makes no durability guarantees regarding Stimulus Events.

### IA-06.12

Consumers requiring durable behavioural state are responsible for their own persistence.


### IA-06.13

Stimulus Events are transient observations and are not intended to function as durable behavioural history.

### IA-06.14

Persistence of behavioural history, aggregates or evolution evidence is the responsibility of Knowledge Evolution consumers.

# Open Questions

### IA-06-O1

Formal event family schemas remain implementation-defined.

### IA-06-O2

Stimulus source registration and discovery mechanisms remain implementation-defined.


### IA-06-O3

Stimulus persistence and retention strategies remain implementation-defined.

### IA-06-FC1

Potential future convergence of Lattice Stimulus Events with Chorais and Scena event systems remains an explicit future concern.

# Acceptance Criteria

## IA-06-AC1 - Stimulus Surface Availability

The implementation shall provide a Stimulus Surface capable of accepting and exposing Stimulus Events emitted by Lattice subsystems.

---

## IA-06-AC2 - Immutable Event Contract

Stimulus Events shall be immutable after emission.

Implementations shall demonstrate that additional information is represented through:

- New Events
- Derived Events
- Aggregated Events

rather than mutation of existing events.

---

## IA-06-AC3 - Canonical Event Structure

All Stimulus Events shall expose:

```text
Event Id
Event Type
Event Category
Source
Subjects
Timestamp
```

Optional fields may include:

```text
Magnitude
Context
Metadata
Provenance
```

---

## IA-06-AC4 - Multiple Subject Support

Stimulus Events shall support one or more subjects.

Implementations shall demonstrate support for observations involving:

- Single artefacts
- Multiple Assertions
- Multiple Relationships
- Mixed Knowledge Artefact references

within a single Stimulus Event.

---

## IA-06-AC5 - Event Family Hierarchy

Implementations shall support inheritance or equivalent composition from the base:

```text
StimulusEvent
```

contract.

Event families shall be independently extensible.

---

## IA-06-AC6 - Source Decoupling

Stimulus emitters shall not require direct knowledge of:

- Stimulus storage
- Stimulus aggregation
- Evolution policies
- Stimulus consumers

to emit events.

---

## IA-06-AC7 - Understanding Runtime Integration

The Understanding Runtime shall be capable of emitting Stimulus Events.

Implementations shall demonstrate emission of events equivalent to:

```text
AssertionSelected
InterpretationSupport
RelationshipUsed
CoOccurrenceObserved
```

or functionally equivalent observations.

---

## IA-06-AC8 - Advisory Delivery Model

The architecture shall not depend upon guaranteed Stimulus Event delivery.

Implementations shall tolerate:

- Missed events
- Delayed events
- Replayed events
- Duplicate events

without compromising Knowledge correctness.

---

## IA-06-AC9 - Knowledge Independence

Loss of Stimulus Events shall not:

- Corrupt Knowledge
- Corrupt Assertions
- Corrupt Relationships
- Corrupt Engrams

The Knowledge Fabric shall remain valid independently of Stimulus processing.

---

## IA-06-AC10 - Evolution Separation

Implementations shall demonstrate that aggregation, correlation and pattern analysis occur outside the Stimulus Surface.

---

## IA-06-AC11 - Consumer Autonomy

Stimulus consumers shall be able to persist, aggregate or ignore Stimulus Events according to their own requirements.

---

## IA-06-AC12 - Durability Independence

The Stimulus Surface shall operate correctly without any requirement to persist Stimulus Events.

Consumers requiring durable state shall provide their own persistence mechanisms.

---

## IA-06-AC13 - Magnitude Support

The Stimulus Event contract shall support optional Magnitude values.

Implementations shall demonstrate that Magnitude:

- May be provided by emitters
- May be omitted entirely
- Does not alter the immutability of the event

---

## IA-06-AC14 - Observation Boundary

The Stimulus Surface shall stop at observation.

Implementations shall demonstrate that Stimulus processing does not directly:

- Change confidence
- Change trust
- Change maturity
- Change decay state
- Change relationship strength

---

## IA-06-AC15 - IA-07 Separation

Knowledge Evolution behaviour shall not be implemented within the Stimulus Surface.

The Stimulus Surface shall emit observations.

Knowledge Evolution shall consume observations.

---

## IA-06-AC16 - Subject Correlation

Implementations shall support events involving multiple artefacts and their correlation.

Examples include:

```text
CoOccurrenceObserved

Assertion A
Assertion B
```

and

```text
RelationshipUsed

Relationship X
Assertion A
Assertion B
```

---

## IA-06-AC17 - Extensibility

New Stimulus Event Families shall be introducible without modification to the base Stimulus Event contract.

---

## IA-06-AC18 - Stimulus Surface Scope

Implementations shall demonstrate that the Stimulus Surface operates solely as a Lattice concern.

No dependency shall exist on:

```text
Chorais Runtime Events
Scena Execution Events
Cross-System Event Convergence
```

as part of IA-06 implementation.

Future event-model convergence remains outside the scope of this contract.

---

## IA-06-AC19 - Observation Traceability

Every Stimulus Event shall identify:

- The emitting source
- The observed subject(s)
- The observation type
- The observation timestamp

sufficient to support:

- Observation Review
- Traceability
- Consumer Processing

---

## IA-06-AC20 - Observation-Only Principle

Implementations shall demonstrate the architectural distinction:

```text
Stimulus
    = Observation

Knowledge Evolution
    = Interpretation Of Observation
```

No Stimulus Event shall inherently convey meaning, policy or mutation intent.

---

## IA-06-AC21

The Stimulus Surface shall not create, persist or manage Evolution State.

## IA-06-AC22

The Stimulus Surface shall not create, persist or manage Evolution Evidence.

## IA-06-AC23

The Stimulus Surface shall not create, persist or manage Evolution Candidates.

---


# Appendix A - Stimulus Event Schema Examples

## A.1 Base Stimulus Event

Conceptual schema:

```text
StimulusEvent

├─ EventId
├─ EventType
├─ EventCategory
├─ Source
├─ Subjects[]
├─ Timestamp
├─ Magnitude?
├─ Context?
├─ Metadata?
└─ Provenance?
```

Example:

```yaml
eventId: stm-001

eventType: AssertionUsed

eventCategory: Usage

source: UnderstandingRuntime

subjects:
  - assertion://customer/alice

timestamp: 2026-11-17T09:30:42Z

magnitude: 0.75
```

---

## A.2 Interpretation Stimulus Event

Generated during Understanding execution.

```yaml
eventId: stm-002

eventType: AssertionCentralToInterpretation

eventCategory: Interpretation

source: UnderstandingRuntime

subjects:
  - assertion://family/alice-present
  - assertion://family/holiday-spain

timestamp: 2026-11-17T09:31:01Z

magnitude: 0.93

context:
  understandingEvent: ue-1024
  perspective: family
```

Interpretation:

```text
These assertions were highly influential in the Understanding Result.
```

---

## A.3 Co-Occurrence Event

Demonstrates multi-subject support.

```yaml
eventId: stm-003

eventType: CoOccurrenceObserved

eventCategory: Interpretation

source: UnderstandingRuntime

subjects:
  - assertion://family/alice
  - assertion://family/bob
  - assertion://location/spain

timestamp: 2026-11-17T09:31:05Z

magnitude: 0.81
```

Interpretation:

```text
These artefacts repeatedly appeared together
during understanding execution.
```

---

## A.4 Relationship Usage Event

```yaml
eventId: stm-004

eventType: RelationshipReferenced

eventCategory: Usage

source: QueryRuntime

subjects:
  - relationship://family/parent-of

timestamp: 2026-11-17T10:00:00Z
```

---

## A.5 Review Event

```yaml
eventId: stm-005

eventType: Challenged

eventCategory: Review

source: GovernanceRuntime

subjects:
  - assertion://security/platform-approved

timestamp: 2026-11-17T11:15:00Z

metadata:
  reason: ContradictoryEvidence
```

---

## A.6 Lifecycle Event

```yaml
eventId: stm-006

eventType: EngramRehydrated

eventCategory: Lifecycle

source: LifecycleRuntime

subjects:
  - engram://family/holiday-2026

timestamp: 2026-11-17T14:15:45Z
```

---

### A.7 Consumer Responsibility Example

A Stimulus Event may be consumed by
any number of downstream subsystems.

Example:

```text
AssertionUsed

↓

Knowledge Evolution Consumer

↓

Evolution State
```

The Stimulus Surface neither stores nor
aggregates the event.

Any persistence remains the
responsibility of the consuming subsystem.

---

## A.8 Derived Event Chain Example - Removed



---

## A.9 Magnitude Guidance

Magnitude is optional.

Valid:

```yaml
eventType: AssertionUsed
```

---

Valid:

```yaml
eventType: AssertionUsed

magnitude: 0.82
```

---

Magnitude represents:

```text
Contribution
Prominence
Intensity
Weight
```

as reported by the emitter.

Magnitude does not imply:

```text
Importance
Trust
Confidence
Truth
```

Those interpretations remain outside the scope of IA-06.

---

## A.10 Event Family Examples

```text
StimulusEvent
│
├── UsageStimulusEvent
│    ├── AssertionUsed
│    ├── AssertionRetrieved
│    └── RelationshipReferenced
│
├── InterpretationStimulusEvent
│    ├── AssertionSelected
│    ├── InterpretationSupport
│    └── CoOccurrenceObserved
│
├── LifecycleStimulusEvent
│    ├── EngramArchived
│    ├── EngramMaterialised
│    └── EngramRehydrated
│
└── ReviewStimulusEvent
     ├── Challenged
     ├── Corroborated
     └── Reviewed
```

These examples are illustrative and do not restrict future event families.
# ECOS-F Shared Understanding

# IA-07 - Knowledge Evolution Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how Knowledge characteristics evolve over time as a consequence of observed behaviour, review activity, reinforcement patterns, challenge patterns and lifecycle activity.

This contract establishes:

- Knowledge Evolution
- Evolution State
- Evolution Evidence
- Evolution Candidates
- Evolution Handlers
- Evolution Policies
- Mutation Boundaries
- Confidence Evolution
- Maturity Evolution
- Lifecycle Evolution
- Materialisation Evolution

This contract does not define:

- Stimulus Event emission
- Stimulus Event observation
- Stimulus Event transport
- Understanding execution
- Governance acceptance of Knowledge
- Assertion structure
- Relationship structure
- Engram structure

These concerns remain owned by IA-06, IA-05 and existing Shared Understanding documents.

---

# 1. Foundational Principles

## 1.1 Evolution Principle

Knowledge Evolution exists to determine whether observed behavioural patterns justify changes to Knowledge characteristics.

Evolution does not determine Knowledge truth.

Evolution determines whether characteristics surrounding Knowledge should evolve.

---

## 1.2 Observation Separation Principle

Evolution does not consume activity directly.

Evolution consumes observations produced by IA-06.

```text
Stimulus

↓

Aggregation

↓

Evolution
```

---

## 1.3 Candidate Driven Principle

Observation alone shall not cause mutation.

Pattern recognition alone shall not cause mutation.

Evolution produces:

```text
Evolution Candidates
```

which are subsequently evaluated.

---

## 1.4 Correlation Principle

Recognition of a pattern does not imply acceptance of a conclusion.

Recognition of correlation does not mandate a particular action.

Evolution identifies candidate changes.

Policy determines whether those changes should occur.

---

# 2. Evolution Flow

## 2.1 Canonical Flow

```text
Stimulus Event

↓

Evolution State

↓

Evolution Handler

↓

Evolution Evidence

↓

Evolution Candidate

↓

Policy Evaluation

↓

Evolution Decision

↓

Mutation

↓

Knowledge Metadata
```

---

## 2.2 Separation Of Responsibilities

Observation belongs to:

```text
IA-06
```

Evolution begins at:

```text
Evolution State
```

---

# 3. Evolvable Characteristics

## 3.1 Purpose

Knowledge Statements remain stable.

Knowledge Characteristics may evolve.

---

## 3.2 Examples

Examples include:

```text
Canonical Confidence
Perspective Confidence
Relationship Strength
Relationship Confidence
Priority
Importance
Materialisation State
Lifecycle State
Maturity
Trust Metadata
Review Metadata
```

> **Reconciliation note (ACA-07 D-2, 2026-11-18).** Maturity appears in this list as an evolvable
> characteristic, but ownership of Maturity is assigned to Engram Lifecycle & Maturity (IA-08).
> Knowledge Evolution may provide Evidence, Signals and Inputs to Maturity evaluation; Maturity
> mutation itself is owned and applied by IA-08.

---

## 3.3 Non-Evolvable Knowledge

Evolution shall not modify:

```text
Assertion Statements

Subject

Verb

Object

Evidence Sources

References
```

except through separate Knowledge governance processes.

---

# 4. Evolution Space

## 4.1 Purpose

Evolution operates within its own persistence space.

---

## 4.2 Architectural Separation

Evolution artefacts are not:

```text
Knowledge Artefacts
Stimulus Artefacts
Governance Artefacts
```

although they may reference all three.

---

## 4.3 Evolution Artefact Types

Examples:

```text
Evolution State
Evolution Evidence
Evolution Candidate
```

---

# 5. Evolution State

## 5.1 Purpose

Evolution State maintains rolling behavioural information derived from observations.

---

## 5.2 Characteristics

Evolution State is:

```text
Mutable
Derived
Reconstructable
Implementation Defined
```

---

## 5.3 Example Structure

```yaml
evolutionStateId: state-001

subject:
  assertion://finance/q4-capex

usageCount: 1243

uniqueUsers: 12

firstObserved:
  2026-11-01

lastObserved:
  2026-11-17

challengeCount: 2

corroborationCount: 16
```

---

## 5.4 Ownership

Evolution State exists solely to support Evolution analysis.

It is not authoritative Knowledge.

---

# 6. Aggregation

## 6.1 Purpose

Aggregation transforms large observation streams into meaningful Evolution State.

---

## 6.2 Aggregation Ownership

Aggregation belongs to Evolution.

Aggregation is not part of the Stimulus Surface.

---

## 6.3 Aggregation Strategies

Examples include:

```text
Time Windows
Count Windows
Threshold Windows
User Windows
Perspective Windows
```

---

## 6.4 Aggregation Inputs

Examples:

```text
Usage Events

Interpretation Events

Challenge Events

Corroboration Events

Review Events
```

---

# 7. Evolution Evidence

## 7.1 Purpose

Evolution Evidence explains why an Evolution Candidate exists.

---

## 7.2 Characteristics

Evolution Evidence is:

```text
Durable
Reviewable
Queryable
Persistable
```

---

## 7.3 Example Structure

```yaml
evidenceId: evd-001

subject:
  assertion://finance/q4-capex

reason:
  FrequentUsage

summary:
  Frequently referenced by six
  unique users over a 30 day period.

supportingState:
  state-001

createdAt:
  2026-11-17
```

---

## 7.4 Audit Principle

Every Evolution Candidate should be explainable through Evolution Evidence.

---

# 8. Evolution Handlers

## 8.1 Purpose

Evolution Handlers identify patterns within Evolution State.

---

## 8.2 Responsibilities

Handlers:

```text
Observe
Analyse
Recognise
Suggest
```

---

## 8.3 Non-Responsibilities

Handlers shall not:

```text
Mutate Knowledge
Approve Mutation
Apply Mutation
```

---

## 8.4 Example

```yaml
when:

  subject:
    assertion

  challenges:
    > 5

within:
    21d

suggest:

  perspective-confidence:
    -0.005
```

---

## 8.5 Pattern Recognition Principle

Pattern recognition identifies a recommendation.

It does not create a decision.

---

# 9. Evolution Candidates

## 9.1 Purpose

Evolution Candidates represent proposed changes.

---

## 9.2 Characteristics

Candidates are:

```text
Durable
Reviewable
Persistable
Governable
```

---

## 9.3 Example Structure

```yaml
candidateId: evo-001

subject:
  assertion://finance/q4-capex

type:
  PerspectiveConfidenceReduction

evidence:
  evd-001

suggestedChange:
  value: -0.005

generatedAt:
  2026-11-17
```

---

## 9.4 Candidate Independence

Multiple candidates may exist simultaneously for a single subject.

---

# 10. Policy Evaluation

## 10.1 Purpose

Policies determine whether Evolution Candidates should result in mutation.

---

## 10.2 Policy Outcomes

Examples include:

```text
Accepted

Rejected

Modified

Deferred

Escalated
```

---

## 10.3 Policy Authority

Policies own:

```text
Decision
```

Handlers own:

```text
Recommendation
```

---

# 11. Mutation

## 11.1 Purpose

Mutation applies accepted Evolution outcomes.

---

## 11.2 Mutation Targets

Examples include:

```text
Canonical Confidence

Perspective Confidence

Relationship Strength

Priority

Maturity

Materialisation State

Lifecycle State

Review Metadata

Trust Metadata
```

> **Reconciliation note (ACA-07 D-2, 2026-11-18).** Maturity is listed above as a mutation target,
> but per ACA-07 D-2 the mutation of Maturity is owned by Engram Lifecycle & Maturity (IA-08).
> Knowledge Evolution may propose or supply inputs affecting Maturity; it shall not own or apply
> Maturity mutation directly.

---

## 11.3 Knowledge Preservation Principle

Mutation modifies characteristics.

Mutation does not directly modify Knowledge statements.

---

# 12. Confidence Evolution

## 12.1 Purpose

Confidence may evolve over time.

---

## 12.2 Canonical Confidence

Canonical Confidence represents confidence in the assertion itself.

---

## 12.3 Perspective Confidence

Perspective Confidence represents perspective-specific confidence overlays.

---

## 12.4 Evolution Principle

Canonical and Perspective Confidence may evolve.

Such evolution must be evidence-backed and policy-approved.

---

## 12.5 Usage Principle

Usage alone shall not imply confidence increase.

Additional evidence may be required.

---

# 13. Maturity Evolution

## 13.1 Ownership

Maturity is owned by Knowledge Evolution.

> **Superseded (ACA-07 D-2, 2026-11-18).** The statement above is superseded by Authority
> Determination ACA-07 D-2: **Maturity is owned by Engram Lifecycle & Maturity (IA-08)**, which is
> authoritative for Maturity and Dissonance. Knowledge Evolution owns Evolution State, Evolution
> Evidence, Evolution Candidate, Evolution Policies and Evolution Mutation, and may provide
> Evidence, Signals and Inputs to Maturity evaluation. Knowledge Evolution shall not own Maturity.
> See IA-08 §7.1 (authoritative) and the ACA-07 execution record.

---

## 13.2 Purpose

Maturity represents observed stability of Knowledge over time.

> **Superseded (ACA-07 D-2, 2026-11-18).** The subject of Maturity is reconciled to the IA-08
> definition: Maturity represents the stability of an **Understanding** (IA-08 §1.2, §2.2), not of
> Knowledge. IA-08 is authoritative for Maturity and Dissonance.

---

## 13.3 Candidate Influences

Examples include:

```text
Longevity

Usage

Corroboration

Review

Challenge Stability

Agreement

Reuse
```

---

## 13.4 Maturity Principle

Maturity represents observed behavioural confidence in stability.

Maturity does not imply truth.

---

# 14. Lifecycle Evolution

## 14.1 Purpose

Evolution may influence Knowledge lifecycle behaviour.

---

## 14.2 Candidate Outcomes

Examples:

```text
Retain

Materialise

Rehydrate

Archive

Prune Recommendation
```

---

## 14.3 Separation Principle

Lifecycle recommendations shall remain subject to policy review.

---

# 15. Conditional Persistence

## 15.1 Purpose

Not all observations require persistence.

---

## 15.2 State Retention Principle

Evolution State may be retained, compacted, refreshed or discarded according to policy.

---

## 15.3 Example

Instead of storing:

```text
AssertionUsed

x10000
```

Evolution may maintain:

```text
Usage Count

Unique Users

Last Observed
```

only.

---

## 15.4 Compression Principle

Evolution should persist meaningful state rather than raw observation streams where practical.

---

# 16. Expiry And Refresh

## 16.1 Principle

Expiry shall not be time-only.

---

## 16.2 Candidate Inputs

Examples:

```text
Age

Usage

Unique Users

Challenge Rate

Corroboration Rate

Review Activity

Importance

Materialisation State
```

---

## 16.3 Refresh Principle

Ongoing activity may refresh Evolution State.

---

## 16.4 Expiry Principle

Inactive Evolution State may be:

```text
Compacted

Archived

Removed
```

subject to policy.

---

# 17. Reviewability

## 17.1 Explainability Principle

Every accepted mutation should be reviewable.

---

## 17.2 Traceability Chain

```text
Mutation

↓

Policy Decision

↓

Evolution Candidate

↓

Evolution Evidence

↓

Evolution State
```

---

## 17.3 Audit Principle

The rationale for change should remain inspectable.

---

# Current Position Summary

```text
Stimulus
    =
    Observation

Evolution State
    =
    Rolling Behavioural State

Evolution Evidence
    =
    Durable Justification

Evolution Handler
    =
    Pattern Recognition

Evolution Candidate
    =
    Proposed Change

Policy
    =
    Decision

Mutation
    =
    Characteristic Evolution

Knowledge
    =
    Preserved
```

# IA-07 Findings

### IA-07.1

Knowledge Evolution operates on observations rather than direct Knowledge mutation.

### IA-07.2

Evolution State provides rolling behavioural context.

### IA-07.3

Evolution Evidence provides durable justification for change.

### IA-07.4

Evolution Handlers recognise patterns and produce recommendations.

### IA-07.5

Pattern recognition alone shall not cause mutation.

### IA-07.6

Evolution Candidates are reviewable proposed changes.

### IA-07.7

Policy evaluation determines whether mutation occurs.

### IA-07.8

Mutation targets Knowledge characteristics rather than Knowledge statements.

### IA-07.9

Canonical Confidence and Perspective Confidence may evolve subject to evidence and policy.

### IA-07.10

Maturity is owned by the Knowledge Evolution subsystem.

> **Superseded (ACA-07 D-2, 2026-11-18).** Reversed by Authority Determination ACA-07 D-2:
> Maturity is owned by the Engram Lifecycle & Maturity subsystem (IA-08); Knowledge Evolution
> provides Evidence, Signals and Inputs only.

### IA-07.11

Evolution persistence shall favour meaningful state over raw event retention.

### IA-07.12

Every mutation should be explainable through Evolution Evidence.

# Open Questions

### IA-07-O1

Formal maturity calculation remains implementation-defined.

### IA-07-O2

Confidence adjustment algorithms remain implementation-defined.

### IA-07-O3

Evolution policy language remains implementation-defined.

### IA-07-O4

Evolution State persistence strategies remain implementation-defined.

### IA-07-O5

Future cross-node Evolution semantics remain unresolved.
# ECOS-F Shared Understanding

# IA-08 - Engram Lifecycle & Maturity Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how Understanding matures, regresses, stabilises, becomes contested and evolves throughout its lifecycle.

This contract establishes:

- Engram Maturity
- Engram Dissonance
- Maturity Evaluation
- Dissonance Evaluation
- Engram Status Alignment
- Engram Lifecycle Behaviour
- Maturity Evidence
- Maturity Transitions
- Dissonance Behaviour
- Relationship to Knowledge Evolution

This contract intentionally does not define:

- Assertion Confidence
- Relationship Confidence
- Knowledge Evolution mechanics
- Stimulus Event mechanics
- Governance authority
- Knowledge acceptance

These concerns remain owned by IA-06, IA-07 and Governance contracts.

---

# 1. Foundational Principles

## 1.1 Understanding Maturity Principle

Maturity is a characteristic of Understanding rather than Knowledge.

Maturity applies primarily to:

```text
Engrams
```

and other Understanding artefacts.

Maturity does not directly apply to:

```text
Assertions
Relationships
Relationship Assertions
```

which possess separate confidence, trust and lifecycle characteristics.

---

## 1.2 Stability Principle

Maturity represents the observed stability of an Understanding over time.

Maturity is not:

```text
Truth
Authority
Correctness
Acceptance
```

An Understanding may be highly mature and still be:

```text
Incorrect
Contested
Deprecated
Superseded
```

---

## 1.3 Independent Dimension Principle

Maturity, Dissonance, Status and Lifecycle are independent dimensions.

No dimension may be inferred solely from another.

---

## 1.4 Reversibility Principle

Maturity may increase or decrease.

Maturity is not a one-way progression.

Engrams may:

```text
Mature
Stabilise
Regress
Become Dormant
Be Revisited
```

throughout their lifecycle.

---

# 2. Terminology

## 2.1 Status

Status represents governance and admissibility posture.

Status answers:

```text
What is the official position
regarding this Understanding?
```

Examples include:

```text
Candidate
Accepted
Rejected
Deprecated
Superseded
```

---

## 2.2 Maturity

Maturity represents the observed stability of an Understanding.

Maturity answers:

```text
How established is this Understanding?
```

---

## 2.3 Dissonance

Dissonance represents observed conflict surrounding an Understanding.

Dissonance answers:

```text
How disputed is this Understanding?
```

---

## 2.4 Lifecycle

Lifecycle represents operational activity.

Lifecycle answers:

```text
How operationally active is
this Understanding?
```

Examples include:

```text
Active
Dormant
Archived
Rehydrated
```

---

# 3. Engram Status Alignment

## 3.1 Alignment Principle

Engrams shall adopt the same governance status concepts used by other Knowledge Artefacts where practical.

---

## 3.2 Example

```text
Status:
    Accepted

Maturity:
    High

Dissonance:
    Low

Lifecycle:
    Active
```

---

## 3.3 Separation Principle

Status is independent from Maturity.

An Engram may be:

```text
Accepted but Immature

Immature but Low Dissonance

Highly Mature but Deprecated

Accepted and Highly Contested
```

---

# 4. Maturity Model

## 4.1 Purpose

Maturity provides an assessment of Understanding stability.

---

## 4.2 Maturity Inputs

Examples include:

```text
Stability

Reuse

Longevity

Reinforcement

Corroboration

Review Activity

Consistency

Reference Behaviour
```

---

## 4.3 Maturity Evidence

Maturity shall be derived from evaluation evidence rather than direct observation.

Examples include:

```text
Maturity Evidence

Reuse Evidence

Longevity Evidence

Corroboration Evidence

Review Evidence
```

---

## 4.4 Maturity Axis

The architecture defines a continuous maturity axis.

```text
Low Maturity

↑

|

|

|

↓

High Maturity
```

Implementation-specific scoring remains undefined.

---

## 4.5 Maturity Assessment

Implementations may expose maturity assessments such as:

```text
Immature

Developing

Mature
```

or equivalent interpretations.

These assessments represent evaluations rather than permanent ranks.

---

# 5. Dissonance Model

## 5.1 Purpose

Dissonance measures conflict surrounding an Understanding.

---

## 5.2 Dissonance Inputs

Examples include:

```text
Challenge

Contradiction

Competing Engrams

Perspective Divergence

Review Conflict

Corroboration Disagreement
```

---

## 5.3 Dissonance Evidence

Dissonance shall be derived from evaluation evidence.

Examples include:

```text
Challenge Evidence

Contradiction Evidence

Perspective Conflict Evidence

Engram Competition Evidence
```

---

## 5.4 Dissonance Axis

```text
Low Dissonance

↑

|

|

|

↓

High Dissonance
```

---

## 5.5 Independence Principle

Dissonance is independent from Maturity.

An Understanding may simultaneously be:

```text
Highly Mature
Highly Contested
```

or:

```text
Immature
Highly Contested
```

---

# 6. Maturity-Dissonance Matrix

## 6.1 Purpose

Understanding should be evaluated across two orthogonal dimensions.

---

## 6.2 Matrix

```text
                    Dissonance

                Low ------------ High

Maturity

High        Established       Established
             Consensus          Conflict

Low         Emerging          Emerging
            Consensus         Conflict
```

---

## 6.3 Interpretation

The matrix enables distinction between:

```text
Well understood and agreed

Well understood but contested

Poorly understood but agreed

Poorly understood and contested
```

---

# 7. Maturity Evaluation

## 7.1 Ownership

Maturity evaluation is owned by the Engram Lifecycle subsystem.

---

## 7.2 Inputs

Maturity evaluators consume:

```text
Evolution Evidence

Status History

Review History

Usage Behaviour

Corroboration Behaviour
```

---

## 7.3 Output

Maturity evaluation produces:

```text
Maturity Assessment

Maturity Evidence

Maturity Transition Candidates
```

---

## 7.4 Evaluation Principle

Observed behaviour informs maturity.

Observed behaviour does not automatically change maturity.

---

# 8. Dissonance Evaluation

## 8.1 Inputs

Examples include:

```text
Challenge Evidence

Contradiction Evidence

Perspective Conflict Evidence

Competing Engram Evidence
```

---

## 8.2 Output

Dissonance evaluation produces:

```text
Dissonance Assessment

Dissonance Evidence

Dissonance Transition Candidates
```

---

# 9. Maturity Transitions

## 9.1 Purpose

Maturity transitions describe movement along the maturity axis.

---

## 9.2 Positive Transition Examples

Examples include:

```text
Increased Reuse

Long-Term Stability

Corroboration

Governed Review

Successful Reuse Across Perspectives
```

---

## 9.3 Negative Transition Examples

Examples include:

```text
Loss of Relevance

Reduction in Reuse

Lack of Reinforcement

Instability

Persistent Challenges
```

---

## 9.4 Transition Principle

Maturity may improve or regress based upon new evidence.

---

# 10. Dissonance Transitions

## 10.1 Positive Dissonance Movement

Examples include:

```text
Challenge

Contradiction

Competing Understandings

Perspective Disagreement
```

---

## 10.2 Negative Dissonance Movement

Examples include:

```text
Resolution

Review

Alignment

Corroboration

Consensus
```

---

# 11. Lifecycle Relationship

## 11.1 Lifecycle Independence

Lifecycle and Maturity are separate concerns.

---

## 11.2 Dormancy Principle

Dormancy is a Lifecycle State.

Dormancy is not a Maturity State.

---

## 11.3 Examples

Valid states include:

```text
High Maturity
+
Dormant
```

and

```text
Low Maturity
+
Dormant
```

---

# 12. Branching Behaviour

## 12.1 Branch Independence Principle

When:

```text
Engram A

↓

Engram B
```

is created,

Engram A becomes source material for Engram B.

---

## 12.2 Inherited Elements

Examples include:

```text
Provenance

Lineage

Source References
```

---

## 12.3 Non-Inherited Elements

Examples include:

```text
Status

Maturity

Dissonance

Acceptance

Trust
```

---

## 12.4 Reason

Each Understanding must establish its own maturity and dissonance characteristics.

---

# 13. Maturity Evidence

## 13.1 Purpose

Maturity changes should be explainable.

---

## 13.2 Characteristics

Maturity Evidence is:

```text
Durable
Queryable
Reviewable
Governable
```

---

## 13.3 Example Structure

```yaml
evidenceId: mat-001

engram:
  engram://sales-definition

reason:
  RepeatedCrossDepartmentUsage

supportingEvidence:
  reuseCount: 720
  corroborations: 14
  longevity: 18_months

createdAt:
  2026-11-17
```

---
# 13A. Maturity Evidence Contract

## 13A.1 Purpose

Maturity Evidence records the observations and rationale supporting a maturity assessment or maturity transition.

---

## 13A.2 Characteristics

Maturity Evidence is:

```text
Durable
Queryable
Reviewable
Immutable
Persistable
```

---

## 13A.3 Schema

```yaml
maturityEvidenceId:

subject:

evidenceType:

reason:

supportingEvolutionEvidence:

supportingAggregates:

evaluationWindow:

observedCharacteristics:

generatedAt:

generatedBy:
```

---

## 13A.4 Example

```yaml
maturityEvidenceId: mat-001

subject:
  engram://sales-definition

evidenceType:
  Reinforcement

reason:
  RepeatedCrossDepartmentUsage

supportingEvolutionEvidence:
  - evd-001
  - evd-002
  - evd-003

evaluationWindow:
  start: 2026-01-01
  end: 2026-11-01

observedCharacteristics:

  reuse:
    high

  corroboration:
    high

  stability:
    high

  longevity:
    18_months

generatedAt:
  2026-11-17

generatedBy:
  maturity-evaluator
```


---

# 14. Dissonance Evidence

## 14.1 Purpose

Dissonance changes should be explainable.

---

## 14.2 Example Structure

```yaml
evidenceId: dis-001

engram:
  engram://sales-definition

reason:
  CompetingUnderstandings

supportingEvidence:
  challenges: 12
  conflictingEngrams: 3
  departmentsInConflict: 2

createdAt:
  2026-11-17
```

---

# 14A. Dissonance Evidence Contract

## 14A.1 Purpose

Dissonance Evidence records supporting observations relating to conflict, contradiction and competing understandings.

---

## 14A.2 Characteristics

Dissonance Evidence is:

```text
Durable
Queryable
Reviewable
Immutable
Persistable
```

---

## 14A.3 Schema

```yaml
dissonanceEvidenceId:

subject:

evidenceType:

reason:

supportingEvolutionEvidence:

supportingEngrams:

evaluationWindow:

observedConflict:

generatedAt:

generatedBy:
```

---

## 14A.4 Example

```yaml
dissonanceEvidenceId: dis-001

subject:
  engram://sales-definition

evidenceType:
  CompetingUnderstanding

reason:
  MultipleContradictoryInterpretations

supportingEngrams:
  - engram://sales-finance
  - engram://sales-commercial

evaluationWindow:
  start: 2026-08-01
  end: 2026-11-01

observedConflict:

  challengeCount: 12

  conflictingEngrams: 3

  conflictingPerspectives: 2

generatedAt:
  2026-11-17

generatedBy:
  dissonance-evaluator
```

---

# 15. Reviewability

## 15.1 Explainability Principle

Every maturity or dissonance transition should be reviewable.

---

## 15.2 Traceability Chain

```text
Transition

↓

Transition Candidate

↓

Maturity/Dissonance Evidence

↓

Evolution Evidence

↓

Evolution State
```

---

## 15.3 Audit Principle

The rationale for any change should remain inspectable.

---

# 15A. Maturity Candidate

## 15A.1 Purpose

A Maturity Candidate represents a proposed maturity transition.

---

## 15A.2 Schema

```yaml
candidateId:

subject:

currentAssessment:

proposedAssessment:

supportingEvidence:

confidence:

generatedAt:
```

---

## Example

```yaml
candidateId: mat-cand-001

subject:
  engram://sales-definition

currentAssessment:
  Developing

proposedAssessment:
  Mature

supportingEvidence:
  - mat-001

confidence:
  0.92

generatedAt:
  2026-11-17
```

---

# 15B. Dissonance Candidate

## Purpose

Represents a proposed dissonance transition.

---

## Example

```yaml
candidateId: dis-cand-001

subject:
  engram://sales-definition

currentAssessment:
  Low

proposedAssessment:
  Medium

supportingEvidence:
  - dis-001

confidence:
  0.88
```

---

# Current Position Summary

```text
Status
    =
    Governance Position

Maturity
    =
    Stability Of Understanding

Dissonance
    =
    Conflict Around Understanding

Lifecycle
    =
    Operational Activity State
```

---

# IA-08 Findings

### IA-08.1

Maturity is a characteristic of Understanding rather than Knowledge.

### IA-08.2

Maturity and Dissonance are independent dimensions.

### IA-08.3

Maturity may increase or decrease over time.

### IA-08.4

Status, Maturity, Dissonance and Lifecycle are independent concerns.

### IA-08.5

Engrams adopt governance status concepts.

### IA-08.6

Dormancy is a lifecycle characteristic rather than a maturity characteristic.

### IA-08.7

Maturity shall be derived from evaluation evidence.

### IA-08.8

Dissonance shall be derived from conflict-based evaluation evidence.

### IA-08.9

An Understanding may be simultaneously mature and contested.

### IA-08.10

Branching shall not inherit maturity, dissonance or status.

### IA-08.11

Maturity and Dissonance transitions must be explainable and reviewable.

### IA-08.12

The Maturity-Dissonance matrix provides the canonical model for evaluating Understanding stability and contestation.

### IA-08.13

Maturity and Dissonance assessments shall not directly modify governance status.

## IA-08.14 Evidence Derived Principle

Maturity and Dissonance assessments shall be derived exclusively from supporting evidence.

No assessment may occur without traceable supporting evidence.

All maturity and dissonance transitions shall remain explainable through reviewable evidence artefacts.

---

# Open Questions

### IA-08-O1

Formal maturity scoring algorithms remain implementation-defined.

### IA-08-O2

Formal dissonance scoring algorithms remain implementation-defined.

### IA-08-O3

Transition thresholds remain implementation-defined.

### IA-08-O4

Cross-node maturity and dissonance evaluation semantics remain unresolved.

### IA-08-O5

Future interactions between maturity and materialisation policies remain implementation-defined.

# Open Findings Register

## IA-08-O1

### Maturity Scoring Model

The architecture defines a maturity axis but does not define a canonical scoring model.

Examples include:

```text
Numeric Scores
Weighted Scores
Banding Models
Probability Models
```

The maturity computation algorithm remains implementation-defined.

---

## IA-08-O2

### Dissonance Scoring Model

The architecture defines a dissonance axis but does not define a canonical scoring model.

Examples include:

```text
Numeric Scores
Weighted Scores
Banding Models
Conflict Density Models
```

The dissonance computation algorithm remains implementation-defined.

---

## IA-08-O3

### Transition Thresholds

The conditions under which maturity or dissonance transitions occur remain implementation-defined.

Examples include:

```text
Magnitude Thresholds

Confidence Thresholds

Evidence Thresholds

Governance Thresholds
```

---

## IA-08-O4

### Cross-Node Evaluation

The interaction between Maturity and Dissonance assessments across federated nodes remains unresolved.

Questions include:

```text
Node Local Assessments

Mesh Assessments

Federated Aggregation

Ownership Boundaries
```

---

## IA-08-O5

### Materialisation Integration

The relationship between:

```text
Maturity

Materialisation

Lifecycle
```

remains implementation-defined.

Maturity may influence materialisation policies but shall not directly determine them.

---

## IA-08-O6

### Assessment Vocabulary

The architecture does not prescribe a canonical assessment vocabulary.

Examples include:

```text
Immature

Developing

Mature
```

or alternative terminology.

Assessment presentation remains implementation-defined.

---

## IA-08-O7

### Evaluation Domains

Whether Maturity should be represented as:

```text
Single Assessment
```

or:

```text
Multiple Independent Assessments
```

remains unresolved.

The current contract assumes a singular Maturity assessment derived from multiple evidence domains.

---

## IA-08-O8

### Evaluation Triggers

Maturity and Dissonance evaluations may be initiated through:

```text
Event Driven

Periodic

Review Driven

Manual
```

The architecture permits all approaches.

Trigger selection remains implementation-defined.

Event-driven evaluation should be interpreted as scheduling evaluation rather than immediate mandatory reassessment.

# Acceptance Criteria

## IA-08-AC1 - Engram Scope

Implementations shall demonstrate that Maturity and Dissonance apply to Understanding artefacts rather than individual Knowledge artefacts.

Engrams shall be first-class Maturity participants.

---

## IA-08-AC2 - Dimension Separation

Implementations shall maintain independent representations of:

```text
Status
Maturity
Dissonance
Lifecycle
```

No dimension shall be derived solely from another.

---

## IA-08-AC3 - Status Alignment

Engrams shall support the same governance-oriented status concepts used throughout the Knowledge Fabric.

Examples include:

```text
Candidate
Accepted
Rejected
Deprecated
Superseded
```

or equivalent status models.

---

## IA-08-AC4 - Maturity Axis

Implementations shall provide a Maturity assessment capability derived from supporting evidence.

The implementation shall support both increasing and decreasing Maturity outcomes.

---

## IA-08-AC5 - Dissonance Axis

Implementations shall provide a Dissonance assessment capability derived from supporting evidence.

The implementation shall support both increasing and decreasing Dissonance outcomes.

---

## IA-08-AC6 - Evidence Derived Assessment

No Maturity assessment shall exist without supporting Maturity Evidence.

No Dissonance assessment shall exist without supporting Dissonance Evidence.

---

## IA-08-AC7 - Maturity Evidence

Implementations shall support durable, queryable and reviewable Maturity Evidence records.

Each record shall reference:

```text
Subject

Supporting Evidence

Reason

Evaluation Window
```

at minimum.

---

## IA-08-AC8 - Dissonance Evidence

Implementations shall support durable, queryable and reviewable Dissonance Evidence records.

Each record shall reference:

```text
Subject

Supporting Evidence

Reason

Evaluation Window
```

at minimum.

---

## IA-08-AC9 - Transition Candidates

Implementations shall support:

```text
Maturity Transition Candidates

Dissonance Transition Candidates
```

prior to application of any assessment changes.

---

## IA-08-AC10 - Reviewability

All assessment changes shall be traceable through:

```text
Transition

↓

Transition Candidate

↓

Assessment Evidence

↓

Evolution Evidence
```

or equivalent review chain.

---

## IA-08-AC11 - Reversibility

Implementations shall demonstrate that Maturity may:

```text
Increase

Decrease

Stabilise
```

over time.

---

## IA-08-AC12 - Dissonance Independence

Implementations shall demonstrate that:

```text
High Maturity
```

does not imply:

```text
Low Dissonance
```

and vice versa.

---

## IA-08-AC13 - Lifecycle Independence

Implementations shall demonstrate that Dormancy remains a Lifecycle concept rather than a Maturity concept.

Valid examples include:

```text
High Maturity
+
Dormant
```

and

```text
Low Maturity
+
Dormant
```

---

## IA-08-AC14 - Branch Independence

When a new Engram is created from another Engram:

```text
Engram A

↓

Engram B
```

the implementation shall demonstrate that:

```text
Maturity

Dissonance

Status

Trust
```

are not inherited automatically.

---

## IA-08-AC15 - Maturity-Dissonance Matrix

Implementations shall support evaluation of Understanding across both:

```text
Maturity
```

and:

```text
Dissonance
```

dimensions.

---

## IA-08-AC16 - Governance Separation

Maturity and Dissonance evaluations shall not directly alter:

```text
Governance Status
```

without separate governance processes.

---

## IA-08-AC17 - Explainability

Every Maturity or Dissonance assessment shall be explainable through persisted evidence and reviewable reasoning.

Opaque transitions shall not satisfy this contract.

---

## IA-08-AC18 - Confidence Separation

Implementations shall demonstrate that:

```text
Assertion Confidence

Relationship Confidence

Engram Maturity
```

remain distinct concepts and are not treated as interchangeable measures.

---

## IA-08-AC19 - Dissonance Evidence Sources

Implementations shall support generation of Dissonance Evidence from:

```text
Challenge

Contradiction

Perspective Divergence

Competing Engrams
```

or equivalent conflict signals.

---

## IA-08-AC20 - Maturity Evidence Sources

Implementations shall support generation of Maturity Evidence from:

```text
Reinforcement

Reuse

Longevity

Corroboration

Review

Stability
```

or equivalent stability signals.
# ECOS-F Shared Understanding

# IA-09 - Registry Federation & Mesh Resolution Contract

## Version 1

### Status

Implementation Architecture Candidate

### Purpose

Define how Registry Artefacts, Knowledge Artefacts and Evolution Artefacts participate within a distributed Lattice Fabric.

This contract establishes:

- Mesh Consistency Principles
- Registry Federation
- Registry Stewardship
- Mesh Authority
- Distributed Stewardship
- Mesh Re-Evaluation
- Re-Evaluation Sessions
- Impact Analysis
- Degree-Based Traversal
- Re-Evaluation Guardrails
- Evolution Artefacts As Mesh Artefacts
- Fabric Consistency Rules

This contract intentionally does not define:

- Identity Semantics
- Reference Semantics
- Address Semantics
- Address Resolution
- Query Semantics
- Discovery Semantics
- Discovery Expressions
- Registry Key Structures
- Federation Protocol Implementations
- Network Topologies

These concerns remain owned by:

```text
IA-02 Reference Contract
IA-03 Addressability & Resolution
IA-04 Query & Discovery
```

---

# 1. Foundational Principles

## 1.1 Single Fabric Principle

The Lattice Fabric shall behave as a single logical system regardless of physical deployment topology.

Examples:

```text
Single Node

Multi-Node

Single Database

Partitioned Storage

Geo-Distributed Deployment
```

shall remain semantically equivalent.

---

## 1.2 Logical Unity Principle

Consumers interact with:

```text
One Logical Fabric
```

rather than:

```text
Individual Nodes
```

Physical placement remains an operational concern.

---

## 1.3 Topology Neutrality Principle

Topology shall not alter:

```text
Knowledge Semantics

Understanding Semantics

Evolution Semantics

Governance Semantics

Registry Semantics
```

---

## 1.4 Mesh Authority Principle

Authority belongs to the Fabric.

Authority does not belong to individual nodes.

Nodes participate in stewardship.

The Mesh remains authoritative.

---

# 2. Mesh Artefacts

## 2.1 Purpose

Multiple categories of artefacts participate within the Mesh.

---

## 2.2 Knowledge Artefacts

Examples:

```text
Assertions

Relationships

Engrams

Collections
```

---

## 2.3 Registry Artefacts

Examples:

```text
Perspectives

Lenses

Goals

Strategies

Policies

Capabilities
```

---

## 2.4 Evolution Artefacts

Examples:

```text
Evolution State

Evolution Evidence

Evolution Candidates

Maturity Evidence

Maturity Candidates

Dissonance Evidence

Dissonance Candidates
```

---

## 2.5 First-Class Artefact Principle

Knowledge Artefacts, Registry Artefacts and Evolution Artefacts are first-class Mesh Artefacts.

---

## 2.6 Distribution Principle

Mesh Artefacts may be:

```text
Hydrated

Replicated

Cached

Relocated

Stewarded
```

according to policy.

---

# 3. Registry Federation

## 3.1 Purpose

Registry Federation enables Registry Families to operate as a unified ecosystem capability.

---

## 3.2 Ownership Principle

Registry ownership remains explicit.

Registry Federation does not alter ownership.

> **Ownership assignment (ACA-07 D-6, 2026-11-18).** Authority Determination ACA-07 D-6 assigns ownership of
> **Locator Schemas, Locator Resolution Boundaries and Mesh Location Semantics** to IA-09 (this contract).
> This assignment does not modify the ownership boundaries of IA-02 (Reference Semantics), IA-03
> (Addressability) or IA-04 (Discovery). The deferred IA-03 decisions IA-03-O4 and IA-03-O5 are therefore
> owned here.

---

## 3.3 Meaning Principle

Registry Federation does not alter meaning.

Registry ownership remains authoritative for the semantics of registry entries.

---

## 3.4 Distribution Principle

Registry Artefacts participate in:

```text
Hydration

Caching

Replication

Placement
```

using the same fabric disciplines as other mesh artefacts.

---

# 4. Stewardship

## 4.1 Purpose

Stewardship and authority are separate concerns.

---

## 4.2 Authority

Authority belongs to:

```text
The Mesh
```

---

## 4.3 Stewardship

Stewardship may be performed by:

```text
Nodes

Services

Capabilities

Replication Groups
```

acting on behalf of the Mesh.

---

## 4.4 Stewardship Principle

Stewardship does not imply ownership.

Stewardship does not imply authority.

---

# 5. Mesh Re-Evaluation

## 5.1 Purpose

Mesh Re-Evaluation evaluates the impact of fabric changes upon Mesh Artefacts.

---

## 5.2 Scope

Mesh Re-Evaluation may operate on:

```text
Knowledge

Understanding

Evolution

Governance

Relationships
```

---

## 5.3 Re-Evaluation Principle

Mesh Re-Evaluation performs impact assessment.

Mesh Re-Evaluation may initiate one or more specialised re-evaluations.

---

# 6. Re-Evaluation Modes

## 6.1 Assertion Re-Evaluation

Examples:

```text
Confidence Review

Evidence Review

Contradiction Review

Status Review
```

---

## 6.2 Relationship Re-Evaluation

Examples:

```text
Strength Review

Confidence Review

Decay Review

Relationship Lifecycle Review
```

---

## 6.3 Evolution Re-Evaluation

Examples:

```text
Evolution State Review

Evolution Evidence Review

Candidate Review
```

---

## 6.4 Maturity Re-Evaluation

Examples:

```text
Maturity Assessment Review

Maturity Evidence Review

Maturity Transition Review
```

---

## 6.5 Dissonance Re-Evaluation

Examples:

```text
Conflict Review

Contradiction Review

Competing Understanding Review
```

---

## 6.6 Engram Re-Evaluation

Examples:

```text
Understanding Review

Status Review

Maturity Review

Dissonance Review

Lifecycle Review
```

---

# Re-Evaluation Outcomes

## Purpose

Re-Evaluation identifies impact and may propose change.

---

## Permitted Outcomes

Examples include:

```text
No Action

New Evidence

New Candidate

Status Review

Maturity Review

Dissonance Review

Governance Escalation

Relationship Review

Engram Review

Lifecycle Review
```

---

## Non-Permitted Outcome

Re-Evaluation shall not directly mutate authoritative artefacts.

All mutations shall occur through
existing governance and lifecycle
processes.

---

# 7. Mesh Re-Evaluation Triggers

## 7.1 Examples

Examples include:

```text
Assertion Creation

Assertion Mutation

Relationship Creation

Relationship Mutation

Knowledge Import

Knowledge Exchange

Engram Challenge

Governance Decision

Evolution Candidate Acceptance

Maturity Candidate Acceptance

Dissonance Candidate Acceptance
```

---

## 7.2 Trigger Principle

A trigger does not imply immediate re-evaluation.

Triggers may schedule future re-evaluation activity.

---

# 8. Re-Evaluation Sessions

## 8.1 Purpose

Mesh Re-Evaluation operates using Re-Evaluation Sessions.

---

## 8.2 Purpose Of Session State

Session State exists to provide:

```text
Auditability

Repeatability

Cycle Prevention

Impact Tracking
```

---

## 8.3 Example Structure

```yaml
sessionId:

triggerArtefact:

startedAt:

maxDegree:

visitedArtefacts:

impactedArtefacts:

generatedCandidates:

completedAt:
```

---

# 9. Impact Analysis

## 9.1 Purpose

Mesh Re-Evaluation determines the impact of changes throughout the Fabric.

---

## 9.2 Impact Principle

Changes may affect:

```text
Knowledge

Relationships

Engrams

Evolution Artefacts
```

---

## 9.3 Separation Principle

Impact identification does not imply re-evaluation.

Impacted artefacts may be:

```text
Scheduled

Queued

Deferred

Ignored
```

according to policy.

---

# 10. Degrees Of Separation

## 10.1 Purpose

Impact propagation is measured through Degrees Of Separation.

---

## 10.2 Degree 0

The initiating artefact.

Example:

```text
Assertion A
```

---

## 10.3 Degree 1

Directly connected artefacts.

Examples:

```text
Relationships

Engrams

Evolution Artefacts
```

referencing the initiating artefact.

---

## 10.4 Degree N

Artefacts reachable through N relationship traversals.

---

## 10.5 Degree Principle

Impact propagation shall be measured using Degrees Of Separation.

---

## 10.6 Bounded Traversal Principle

Implementations shall enforce maximum traversal degrees.

Traversal shall not continue indefinitely.

---

## 10.7 Configurability Principle

Maximum degree policies remain implementation-defined.

---

# 11. Relationship Traversal Policy

## 11.1 Purpose

Not every relationship participates equally in impact analysis.

---

## 11.2 Traversable Relationships

Examples may include:

```text
DerivedFrom

Refines

Supersedes

Supports

Contradicts
```

---

## 11.3 Non-Traversable Relationships

Implementations may define relationships which do not participate in Mesh Re-Evaluation.

---

## 11.4 Policy Principle

Traversal behaviour is determined by policy.

Relationship definitions remain authoritative.

---

# 12. Cycle Detection

## 12.1 Purpose

Cycles are valid relationship structures.

Cycles must not create infinite re-evaluation.

---

## 12.2 Example

```text
Engram A

↓

Refines

↓

Engram B

↓

Supports

↓

Engram A
```

---

## 12.3 Detection Principle

Re-Evaluation Sessions shall track previously visited artefacts.

---

## 12.4 Prevention Principle

Previously visited artefacts shall not be re-processed within the same session.

---

## 12.5 Cycle Outcome

Cycle identification shall terminate the traversal branch while preserving audit information.

---

# 13. Evolution Artefacts In The Mesh

## 13.1 Principle

Evolution Artefacts are Mesh Artefacts.

---

## 13.2 Examples

Examples include:

```text
Evolution State

Evolution Evidence

Evolution Candidates

Maturity Evidence

Maturity Candidates

Dissonance Evidence

Dissonance Candidates
```

---

## 13.3 Visibility Principle

Evolution Artefacts shall be globally addressable within the Fabric.

---

## 13.4 Stewardship Principle

Evolution Artefacts participate in replication, hydration and stewardship in the same manner as other Mesh Artefacts.

---

# 14. Understanding Independence

## 14.1 Principle

Derived Understandings remain independent.

---

## 14.2 Example

```text
Engram A

↓

Source Material

↓

Engram B
```

---

## 14.3 Non-Cascading Principle

Changes to:

```text
Status

Maturity

Dissonance
```

shall not automatically propagate to derived Engrams.

---

## 14.4 Inherited Characteristics

Lineage may transfer:

```text
Source References

Provenance

Lineage Metadata
```

Only.

---

# 15. Placement Independence

## 15.1 Principle

Placement shall not influence meaning.

---

## 15.2 Valid Placements

Examples:

```text
Local Storage

Hydrated Replica

Cache

Distributed Storage
```

---

## 15.3 Consistency Principle

Artefact semantics remain identical regardless of placement.

---

# 16. Fabric Consistency

## 16.1 Purpose

The Fabric should remain logically consistent regardless of deployment model.

---

## 16.2 Consistency Principle

A single-node deployment and a distributed deployment shall expose equivalent behaviour.

---

## 16.3 Examples

Equivalent deployments include:

```text
Single Machine

Single Cluster

Multi-Cluster

Multi-Region
```

---

## 16.4 Behaviour Principle

Consumers should observe:

```text
One Fabric

One Knowledge Estate

One Registry Estate

One Evolution Estate
```

regardless of topology.

---

# Current Position Summary

```text
Authority
    =
    Mesh

Stewardship
    =
    Distributed

Knowledge Artefacts
    =
    Mesh Artefacts

Registry Artefacts
    =
    Mesh Artefacts

Evolution Artefacts
    =
    Mesh Artefacts

Mesh Re-Evaluation
    =
    Fabric-Wide Impact Assessment

Engram Re-Evaluation
    =
    Understanding-Specific Review

Topology
    =
    Operational Concern

Fabric
    =
    Logical Unity
```

# IA-09 Findings

### IA-09.1

The Lattice Fabric operates as a single logical system regardless of deployment topology.

### IA-09.2

Authority belongs to the Mesh rather than individual nodes.

### IA-09.3

Knowledge Artefacts, Registry Artefacts and Evolution Artefacts are first-class Mesh Artefacts.

### IA-09.4

Registry Federation preserves ownership while enabling distributed participation.

### IA-09.5

Stewardship and authority are independent concerns.

### IA-09.6

Mesh Re-Evaluation evaluates fabric-wide impact rather than individual artefacts.

### IA-09.7

Engram Re-Evaluation is a specialised form of Mesh Re-Evaluation.

### IA-09.8

Impact propagation is measured through Degrees Of Separation.

### IA-09.9

Mesh Re-Evaluation shall remain bounded through traversal limits.

### IA-09.10

Cycles are valid structures but shall not produce recursive re-evaluation loops.

### IA-09.11

Relationship traversal behaviour is policy-controlled.

### IA-09.12

Evolution State, Evidence and Candidates participate within the Mesh as stewarded artefacts.

### IA-09.13

Changes to Engram Status, Maturity and Dissonance do not automatically cascade through Engram lineage.

### IA-09.14

Placement, replication and hydration influence availability but not semantics.

### IA-09.15

Consumers interact with one logical Fabric regardless of how the Fabric is physically deployed.

### IA-09.16

Mesh Re-Evaluation is an impact assessment capability rather than a mutation capability.

Mesh Re-Evaluation produces:

```text
Evidence
Candidates
Impact Assessments
Review Recommendations
```

and does not directly mutate authoritative artefacts.

Authoritative changes continue through existing Governance, Evolution and Lifecycle processes.

# Open Questions

### IA-09-O1

Canonical Relationship Traversal Policies remain implementation-defined.

### IA-09-O2

Default Degree Of Separation limits remain implementation-defined.

### IA-09-O3

Re-Evaluation scheduling and prioritisation policies remain implementation-defined.

### IA-09-O4

Cross-Lattice Mesh Re-Evaluation behaviour remains outside the scope of IA-09.

### IA-09-O5

Future autonomous re-evaluation optimisation strategies remain implementation-defined.

# IA-09 Addendum A - Normative Requirements

## IA-09-N1 Fabric Consistency Requirement

Implementations SHALL expose a single logical Lattice Fabric regardless of physical deployment topology.

Consumers MUST NOT be required to understand:

```text
Node Placement

Replica Placement

Hydration Boundaries

Storage Partitioning

Replication Topology
```

to interact with the Fabric.

---

## IA-09-N2 Authority Requirement

Authority SHALL belong to the Mesh.

Individual nodes MUST NOT be treated as authoritative sources of knowledge solely due to placement or stewardship responsibilities.

---

## IA-09-N3 Mesh Artefact Requirement

Knowledge Artefacts, Registry Artefacts and Evolution Artefacts SHALL be treated as first-class Mesh Artefacts.

Implementations MUST support these artefacts participating in:

```text
Placement

Hydration

Replication

Stewardship

Re-Evaluation
```

according to policy.

---

## IA-09-N4 Evolution Artefact Requirement

Evolution State, Evolution Evidence and Evolution Candidates SHALL be globally addressable within the Fabric.

Implementations MUST permit these artefacts to participate in Fabric-wide evolution workflows.

---

## IA-09-N5 Re-Evaluation Requirement

Mesh Re-Evaluation SHALL occur through a Re-Evaluation Session.

All Re-Evaluation activities MUST be traceable to a session origin.

---

## IA-09-N6 Explainability Requirement

Re-Evaluation outcomes SHALL remain reviewable.

Implementations MUST preserve sufficient state to explain:

```text
Why an artefact was reviewed

Why an artefact was impacted

Why a candidate was generated

Why a traversal path was followed
```

---

## IA-09-N7 Bounded Traversal Requirement

Mesh Re-Evaluation SHALL operate within a bounded impact scope.

Implementations MUST enforce configurable maximum Degrees Of Separation.

Traversal MUST terminate when the configured limit is reached.

---

## IA-09-N8 Cycle Protection Requirement

Implementations SHALL detect cyclical traversal.

Previously visited artefacts MUST NOT be processed more than once within the same Re-Evaluation Session.

---

## IA-09-N9 Placement Neutrality Requirement

Hydration, caching, replication and placement MUST NOT alter:

```text
Knowledge Meaning

Registry Meaning

Understanding Meaning

Evolution Meaning
```

---

## IA-09-N10 Understanding Independence Requirement

Status, Maturity and Dissonance changes SHALL NOT automatically cascade through Engram lineage.

Only:

```text
Lineage

Provenance

Source References
```

may transfer automatically.

# IA-09 Addendum B - Re-Evaluation Mode Transitions

## Purpose

Mesh Re-Evaluation may initiate one or more specialised re-evaluation modes.

Specialised modes may generate additional review activity.

---

## Assertion Re-Evaluation

```text
Trigger

↓

Assertion Review

↓

Confidence Review
Governance Review
Evidence Review

↓

Candidate Generation
```

### Possible Outcomes

```text
No Action

Confidence Candidate

Governance Review Candidate

Relationship Re-Evaluation
```

---

## Relationship Re-Evaluation

```text
Trigger

↓

Relationship Review

↓

Strength Review
Confidence Review
Decay Review

↓

Candidate Generation
```

### Possible Outcomes

```text
No Action

Strength Change Candidate

Decay Candidate

Engram Impact Review
```

---

## Evolution Re-Evaluation

```text
Trigger

↓

Evolution Review

↓

State Review
Evidence Review
Candidate Review

↓

Candidate Generation
```

### Possible Outcomes

```text
New Evolution Evidence

New Evolution Candidate

Maturity Review

Dissonance Review
```

---

## Maturity Re-Evaluation

```text
Trigger

↓

Maturity Review

↓

Evidence Review

↓

Assessment Change Candidate
```

### Possible Outcomes

```text
Increase

Decrease

No Change
```

---

## Dissonance Re-Evaluation

```text
Trigger

↓

Dissonance Review

↓

Conflict Analysis

↓

Assessment Change Candidate
```

### Possible Outcomes

```text
Increase

Decrease

No Change
```

---

## Engram Re-Evaluation

```text
Trigger

↓

Engram Review

↓

Status Review
Maturity Review
Dissonance Review
Lifecycle Review

↓

Candidate Generation
```

### Possible Outcomes

```text
Status Candidate

Maturity Candidate

Dissonance Candidate

Lifecycle Candidate

No Action
```

---

## Mesh Re-Evaluation Principle

Mesh Re-Evaluation may initiate:

```text
One Re-Evaluation

Many Re-Evaluations

No Re-Evaluation
```

depending upon observed impact.

Specialised re-evaluations do not automatically trigger unlimited further propagation.

# IA-09 Addendum C - Relationship Traversal Policy Examples

## Purpose

Relationship traversal determines how impact propagates through the Fabric.

Traversal behaviour is policy controlled.

The following examples are illustrative.

---

## Example Policy A - Direct Understanding Impact

Traversable:

```text
DerivedFrom

Refines

Supersedes
```

Non-Traversable:

```text
RelatedTo

MentionedWith
```

Maximum Degree:

```text
2
```

Purpose:

```text
Localised Understanding Review
```

---

## Example Policy B - Governance Impact

Traversable:

```text
Supports

Challenges

Contradicts

Corroborates
```

Maximum Degree:

```text
3
```

Purpose:

```text
Governance Assessment
```

---

## Example Policy C - Evolution Impact

Traversable:

```text
DerivedFrom

Refines

Supports
```

Maximum Degree:

```text
5
```

Purpose:

```text
Evolution Candidate Analysis
```

---

## Example Policy D - Mesh Import Review

Traversable:

```text
DerivedFrom

Refines

Challenges

Contradicts

Corroborates

Supersedes
```

Maximum Degree:

```text
Policy Defined
```

Purpose:

```text
Knowledge Import Assessment
```

---

## Policy Selection Principle

Implementations MAY maintain multiple traversal policies.

Selection may depend upon:

```text
Trigger Type

Artefact Type

Governance Rules

Operational Policies
```

---

## Traversal Cost Principle

Traversal cost increases with:

```text
Degree

Relationship Density

Candidate Volume
```

Implementations SHOULD favour narrowly scoped traversal whenever practical.

---

## Fail-Safe Principle

If traversal budgets, resource limits or policy constraints are exceeded:

```text
Traversal MUST Stop

Impact MAY Be Deferred

Review MAY Be Scheduled
```

rather than continuing indefinitely.


# IA-09 Acceptance Criteria

## IA-09-AC1 - Single Fabric Behaviour

Implementations shall demonstrate equivalent semantics across:

```text
Single Node

Multi Node

Distributed Deployments
```

---

## IA-09-AC2 - Mesh Authority

Implementations shall demonstrate that authority belongs to the Fabric rather than individual nodes.

---

## IA-09-AC3 - Registry Federation

Registry Artefacts shall participate within the Fabric without altering ownership semantics.

---

## IA-09-AC4 - Evolution Artefacts

Implementations shall support:

```text
Evolution State

Evolution Evidence

Evolution Candidates
```

as Mesh Artefacts.

---

## IA-09-AC5 - Re-Evaluation Sessions

All Mesh Re-Evaluation activity shall occur within a Re-Evaluation Session.

---

## IA-09-AC6 - Impact Analysis

Implementations shall support impact analysis across connected artefacts.

---

## IA-09-AC7 - Degrees Of Separation

Impact propagation shall support bounded Degrees Of Separation.

---

## IA-09-AC8 - Traversal Limits

Implementations shall demonstrate traversal termination when degree limits are reached.

---

## IA-09-AC9 - Cycle Detection

Implementations shall demonstrate identification and termination of cyclical traversal paths.

---

## IA-09-AC10 - Explainability

All Re-Evaluation outcomes shall be explainable through audit information and traversal history.

---

## IA-09-AC11 - Relationship Policies

Relationship traversal behaviour shall be policy controlled.

---

## IA-09-AC12 - Understanding Independence

Status, Maturity and Dissonance changes shall not automatically cascade through Engram lineage.

---

## IA-09-AC13 - Placement Neutrality

Hydration, placement and replication shall not alter artefact semantics.

---

## IA-09-AC14 - Re-Evaluation Specialisation

Mesh Re-Evaluation shall support specialised review modes including:

```text
Assertion

Relationship

Evolution

Maturity

Dissonance

Engram
```

re-evaluation activities.

---

## IA-09-AC15 - Deferred Impact Handling

Implementations shall support scheduling and deferring impact reviews rather than requiring immediate execution.


# IA-09 Open Questions Register

## IA-09-O1

Formal Relationship Traversal Policy representation remains implementation-defined.

---

## IA-09-O2

Default Degrees Of Separation for each Re-Evaluation Mode remain implementation-defined.

---

## IA-09-O3

Traversal weighting and relationship weighting models remain implementation-defined.

---

## IA-09-O4

Scheduling, prioritisation and throttling of Re-Evaluation Sessions remain implementation-defined.

---

## IA-09-O5

Cross-Lattice Re-Evaluation semantics remain outside the scope of IA-09.

---

## IA-09-O6

Distributed stewardship allocation and reassignment strategies remain implementation-defined.

---

## IA-09-O7

Evolution Artefact replication policies remain implementation-defined.

---

## IA-09-O8

Mesh-wide optimisation strategies for large-scale Re-Evaluation remain implementation-defined.

---

## IA-09-O9

The interaction between Mesh Re-Evaluation and future autonomous fabric capabilities remains undefined.

---

## IA-09-O10

Cross-Registry Family re-evaluation behaviour remains implementation-defined and may require future Registry Federation guidance.


---

### IA-09-O11

### Re-Evaluation Session Persistence

Mesh Re-Evaluation has been established as a first-class Fabric capability operating through Re-Evaluation Sessions.

The persistence characteristics of Re-Evaluation Sessions remain unresolved.

Open questions include:

```text
Transient Session State
Persisted Session State
Recoverable Session State
Replayable Session State
Audit Retention Requirements
```

Additional questions include:

```text
Should a Re-Evaluation Session itself
become a first-class Mesh Artefact?

Should sessions participate in
Governance and Audit workflows?

Should incomplete sessions survive
Node failure and Fabric recovery?

Should completed sessions remain
queryable for historical analysis
and explainability purposes?
```

Current observations suggest that:

```text
Mesh Re-Evaluation already relies upon:

Impact Tracking
Cycle Detection
Degree Accounting
Candidate Generation
Explainability
```

which may benefit from durable session records.

However the architectural responsibility,
lifecycle and persistence model for
Re-Evaluation Sessions remains undefined.

Current Status:

Open
